// Register and host a mono gain AUv3 fixture without an audio device.
#import <AudioToolbox/AudioToolbox.h>
#import <AVFoundation/AVFoundation.h>
#import <Foundation/Foundation.h>

#include <array>
#include <atomic>
#include <cmath>
#include <iostream>
#include <map>
#include <memory>
#include <sstream>
#include <stdexcept>
#include <string>

namespace {
constexpr AUParameterAddress lead_address = 0x0020000000000001ULL;
constexpr AUParameterAddress other_address = 1;
constexpr std::array<float, 4> signal{0.5F, -0.25F, 0.125F, -0.5F};
constexpr std::array<float, 4> detector_signal{0.0F, 0.5F, -1.0F, 0.0F};
constexpr AUAudioFrameCount timed_frames = 512;
constexpr std::size_t timed_point_limit = 2;
constexpr NSUInteger max_state_bytes = 64 * 1024;
struct ParameterValues {
    std::atomic<AUValue> lead{75};
    std::atomic<AUValue> other{50};
    std::atomic<bool> cancel_ramp{false};
};
struct GainRamp {
    AUValue start = 0;
    AUValue target = 0;
    AUAudioFrameCount length = 0;
    AUAudioFrameCount position = 0;
};
const AudioComponentDescription component{
    kAudioUnitType_Effect, 0x6f736770, 0x4f535446, 0, 0, // osgp, OSTF
};
const AudioComponentDescription sidechain_component{
    kAudioUnitType_Effect, 0x6f737364, 0x4f535446, 0, 0, // ossd, OSTF
};

AUParameter* gain_parameter(NSString* identifier, NSString* name, AUParameterAddress address) {
    const auto flags = kAudioUnitParameterFlag_IsReadable | kAudioUnitParameterFlag_IsWritable |
        (address == lead_address ? kAudioUnitParameterFlag_CanRamp : 0);
    return [AUParameterTree createParameterWithIdentifier:identifier name:name address:address min:0 max:100
        unit:kAudioUnitParameterUnit_Percent unitName:nil flags:flags
        valueStrings:nil dependentParameters:nil];
}
}

@interface OSTFParameterFixture : AUAudioUnit
@end

@implementation OSTFParameterFixture {
    AUParameterTree* _fixtureTree;
    AUAudioUnitBusArray* _inputs;
    AUAudioUnitBusArray* _outputs;
    AUInternalRenderBlock _process;
}

- (instancetype)initWithComponentDescription:(AudioComponentDescription)description
                                      options:(AudioComponentInstantiationOptions)options
                                        error:(NSError**)error {
    self = [super initWithComponentDescription:description options:options error:error];
    if (self) {
        const bool sidechain = description.componentSubType == sidechain_component.componentSubType;
        AVAudioFormat* format = [[AVAudioFormat alloc] initWithCommonFormat:AVAudioPCMFormatFloat32
            sampleRate:48000 channels:1 interleaved:NO];
        AUAudioUnitBus* input = [[AUAudioUnitBus alloc] initWithFormat:format error:error];
        if (!input) return nil;
        AUAudioUnitBus* output = [[AUAudioUnitBus alloc] initWithFormat:format error:error];
        if (!output) return nil;
        NSArray<AUAudioUnitBus*>* inputs = @[input];
        if (sidechain) {
            AUAudioUnitBus* detector = [[AUAudioUnitBus alloc] initWithFormat:format error:error];
            if (!detector) return nil;
            inputs = @[input, detector];
        }
        _inputs = [[AUAudioUnitBusArray alloc] initWithAudioUnit:self busType:AUAudioUnitBusTypeInput busses:inputs];
        _outputs = [[AUAudioUnitBusArray alloc] initWithAudioUnit:self busType:AUAudioUnitBusTypeOutput busses:@[output]];

        AUParameter* lead = gain_parameter(@"lead", @"Lead gain", lead_address);
        AUParameter* other = gain_parameter(@"other", @"Other gain", other_address);
        AUParameterGroup* group = [AUParameterTree createGroupWithIdentifier:@"mix" name:@"Mix"
            children:@[lead, other]];
        _fixtureTree = [AUParameterTree createTreeWithChildren:@[group]];
        lead.value = 75;
        other.value = 50;
        const auto values = std::make_shared<ParameterValues>();
        const auto ramp = std::make_shared<GainRamp>();
        _fixtureTree.implementorValueObserver = ^(AUParameter* parameter, AUValue value) {
            auto& current = parameter.address == lead_address ? values->lead : values->other;
            const auto before = current.exchange(value, std::memory_order_relaxed);
            if (parameter.address == lead_address && before != value) {
                values->cancel_ramp.store(true, std::memory_order_relaxed);
            }
        };
        _fixtureTree.implementorValueProvider = ^AUValue(AUParameter* parameter) {
            const auto& current = parameter.address == lead_address ? values->lead : values->other;
            return current.load(std::memory_order_relaxed);
        };
        _process = ^AUAudioUnitStatus(AudioUnitRenderActionFlags* flags, const AudioTimeStamp* time,
            AUAudioFrameCount frames, NSInteger bus, AudioBufferList* buffers,
            const AURenderEvent* events, AURenderPullInputBlock pull) {
            if (bus != 0 || !pull || buffers->mNumberBuffers != 1) return kAudio_ParamError;
            const auto status = pull(flags, time, frames, 0, buffers);
            if (status != noErr) return status;
            AudioBuffer& buffer = buffers->mBuffers[0];
            if (!buffer.mData || buffer.mNumberChannels != 1 || buffer.mDataByteSize < frames * sizeof(float)) {
                return kAudio_ParamError;
            }
            std::array<float, timed_frames> detector_storage;
            const float* detector_samples = nullptr;
            if (sidechain) {
                if (frames > timed_frames) return kAudio_ParamError;
                const UInt32 bytes = frames * sizeof(float);
                AudioBufferList key{1, {{1, bytes, detector_storage.data()}}};
                auto detector_flags = *flags;
                const auto detector_status = pull(&detector_flags, time, frames, 1, &key);
                if (detector_status != noErr) return detector_status;
                const auto& detector_buffer = key.mBuffers[0];
                if (key.mNumberBuffers != 1 || !detector_buffer.mData || detector_buffer.mNumberChannels != 1 ||
                    detector_buffer.mDataByteSize < bytes) return kAudio_ParamError;
                detector_samples = static_cast<const float*>(detector_buffer.mData);
            }
            AUValue gain = values->lead.load(std::memory_order_relaxed);
            if (values->cancel_ramp.exchange(false, std::memory_order_relaxed)) ramp->length = 0;
            auto* samples = static_cast<float*>(buffer.mData);
            const auto start = static_cast<AUEventSampleTime>(time->mSampleTime);
            for (AUAudioFrameCount index = 0; index < frames; ++index) {
                if (ramp->length != 0) {
                    const auto fraction = static_cast<AUValue>(ramp->position) / ramp->length;
                    gain = ramp->start + (ramp->target - ramp->start) * fraction;
                }
                while (events && events->head.eventSampleTime == start + index) {
                    if ((events->head.eventType != AURenderEventParameter &&
                         events->head.eventType != AURenderEventParameterRamp) ||
                        events->parameter.parameterAddress != lead_address) return kAudio_ParamError;
                    const auto value = events->parameter.value;
                    if (!std::isfinite(value) || value < 0 || value > 100) return kAudio_ParamError;
                    const auto duration = events->parameter.rampDurationSampleFrames;
                    if (events->head.eventType == AURenderEventParameterRamp && duration > 0) {
                        *ramp = GainRamp{gain, value, duration, 0};
                    } else {
                        ramp->length = 0;
                        gain = value;
                    }
                    events = events->head.next;
                }
                samples[index] *= gain / 100.0F;
                if (detector_samples) samples[index] *= 1.0F - std::fmin(std::fabs(detector_samples[index]), 1.0F);
                if (ramp->length != 0 && ramp->position++ == ramp->length) ramp->length = 0;
            }
            if (events) return kAudio_ParamError;
            values->lead.store(gain, std::memory_order_relaxed);
            return noErr;
        };
    }
    return self;
}

- (AUParameterTree*)parameterTree {
    return _fixtureTree;
}
- (AUAudioUnitBusArray*)inputBusses { return _inputs; }
- (AUAudioUnitBusArray*)outputBusses { return _outputs; }
- (AUInternalRenderBlock)internalRenderBlock { return _process; }
@end

namespace {
void publish(NSDictionary* result) {
    NSError* error = nil;
    NSData* data = [NSJSONSerialization dataWithJSONObject:result options:0 error:&error];
    if (!data) throw std::runtime_error(error.localizedDescription.UTF8String);
    std::cout.write(static_cast<const char*>(data.bytes), static_cast<std::streamsize>(data.length));
    std::cout << std::endl;
}

void list(AUParameterTree* tree) {
    NSMutableArray* parameters = [NSMutableArray array];
    for (AUParameter* parameter in tree.allParameters) {
        if (parameter.unit != kAudioUnitParameterUnit_Percent ||
            !(parameter.flags & kAudioUnitParameterFlag_IsReadable)) continue;
        [parameters addObject:@{
            @"id": [@(parameter.address) stringValue], @"name": parameter.displayName,
            @"type": @"number", @"unit": @"percent", @"minimum": @(parameter.minValue),
            @"maximum": @(parameter.maxValue), @"value": @(parameter.value),
            @"writable": @((parameter.flags & kAudioUnitParameterFlag_IsWritable) != 0),
        }];
    }
    publish(@{@"status": @"catalog", @"parameters": parameters});
}

void set(AUParameterTree* tree, std::istringstream& input) {
    AUParameterAddress address = 0;
    AUValue before = 0;
    AUValue after = 0;
    std::string trailing;
    if (!(input >> address >> before >> after) || input >> trailing ||
        !std::isfinite(before) || !std::isfinite(after)) {
        publish(@{@"status": @"invalid-value"});
        return;
    }
    AUParameter* parameter = [tree parameterWithAddress:address];
    if (!parameter || !(parameter.flags & kAudioUnitParameterFlag_IsWritable)) {
        publish(@{@"status": @"unsupported"});
    } else if (parameter.value != before) {
        publish(@{@"status": @"stale"});
    } else if (after < parameter.minValue || after > parameter.maxValue) {
        publish(@{@"status": @"invalid-value"});
    } else {
        parameter.value = after;
        publish(@{@"status": @"applied", @"value": @(parameter.value)});
    }
}

void capture(AUAudioUnit* unit) {
    NSDictionary* state = unit.fullStateForDocument;
    if (!state) {
        publish(@{@"status": @"state-unavailable"});
        return;
    }
    NSData* data = [NSPropertyListSerialization dataWithPropertyList:state format:NSPropertyListBinaryFormat_v1_0
        options:0 error:nullptr];
    if (!data || data.length > max_state_bytes) {
        publish(@{@"status": @"invalid-state"});
        return;
    }
    publish(@{@"status": @"captured", @"data": [data base64EncodedStringWithOptions:0]});
}

void describe_inputs(AUAudioUnit* unit, bool layout = false) {
    const auto description = unit.componentDescription;
    AUAudioUnitBusArray* inputs = unit.inputBusses;
    NSMutableArray* buses = [NSMutableArray arrayWithCapacity:inputs.count];
    for (NSUInteger index = 0; index < inputs.count; ++index) {
        AUAudioUnitBus* input = [inputs objectAtIndexedSubscript:index];
        [buses addObject:@{ @"index": @(index), @"channels": @(input.format.channelCount) }];
    }
    NSDictionary* observation = @{ @"status": @"input-buses", @"type": @(description.componentType),
        @"subtype": @(description.componentSubType), @"manufacturer": @(description.componentManufacturer),
        @"buses": buses };
    if (!layout) {
        publish(observation);
        return;
    }
    NSMutableDictionary* checked = [observation mutableCopy];
    NSMutableArray* inputRates = [NSMutableArray arrayWithCapacity:inputs.count];
    for (NSUInteger index = 0; index < inputs.count; ++index) {
        AUAudioUnitBus* bus = [inputs objectAtIndexedSubscript:index];
        [inputRates addObject:@(bus.format.sampleRate)];
    }
    AUAudioUnitBusArray* outputs = unit.outputBusses;
    NSMutableArray* outputFormats = [NSMutableArray arrayWithCapacity:outputs.count];
    for (NSUInteger index = 0; index < outputs.count; ++index) {
        AVAudioFormat* format = [outputs objectAtIndexedSubscript:index].format;
        [outputFormats addObject:@{@"channels": @(format.channelCount), @"sampleRateHz": @(format.sampleRate)}];
    }
    checked[@"inputSampleRatesHz"] = inputRates;
    checked[@"outputs"] = outputFormats;
    publish(checked);
}

void restore(AUAudioUnit* unit, std::istringstream& input) {
    std::string encoded;
    std::string trailing;
    if (!(input >> encoded) || encoded.size() > 4 * ((max_state_bytes + 2) / 3) || input >> trailing) {
        publish(@{@"status": @"invalid-state"});
        return;
    }
    NSData* data = [[NSData alloc] initWithBase64EncodedString:[NSString stringWithUTF8String:encoded.c_str()] options:0];
    if (!data || data.length == 0 || data.length > max_state_bytes) {
        publish(@{@"status": @"invalid-state"});
        return;
    }
    NSPropertyListFormat format = NSPropertyListOpenStepFormat;
    id state = [NSPropertyListSerialization propertyListWithData:data options:NSPropertyListImmutable
        format:&format error:nullptr];
    if (format != NSPropertyListBinaryFormat_v1_0 || ![state isKindOfClass:NSDictionary.class]) {
        publish(@{@"status": @"invalid-state"});
        return;
    }
    unit.fullStateForDocument = state;
    publish(@{@"status": @"state-submitted"});
}

struct OfflineRender {
    AURenderBlock render;
    AUParameterTree* tree;
    Float64 sample_time = 0;
    // Preserve the scheduled interval across adjacent calls on the offline owner thread.
    Float64 reserved_ramp_end = 0;
    bool sidechain = false;

    template<std::size_t ProgramSize = signal.size(), std::size_t DetectorSize = detector_signal.size()>
    void publish_samples(AUAudioFrameCount frames = signal.size(),
                         const std::array<float, ProgramSize> program = signal,
                         const std::array<float, DetectorSize> detector = detector_signal) {
        std::array<float, timed_frames> output{};
        const UInt32 bytes = frames * sizeof(float);
        AudioBufferList buffers{1, {{1, bytes, output.data()}}};
        AudioTimeStamp time{};
        time.mSampleTime = sample_time;
        time.mFlags = kAudioTimeStampSampleTimeValid;
        AudioUnitRenderActionFlags flags = 0;
        const auto has_detector = sidechain;
        const auto status = render(&flags, &time, frames, 0, &buffers,
            ^AUAudioUnitStatus(AudioUnitRenderActionFlags*, const AudioTimeStamp*, AUAudioFrameCount frames,
                               NSInteger bus, AudioBufferList* input) {
                if ((bus != 0 && (!has_detector || bus != 1)) || frames > timed_frames ||
                    input->mNumberBuffers != 1) return kAudio_ParamError;
                AudioBuffer& buffer = input->mBuffers[0];
                if (!buffer.mData || buffer.mDataByteSize < frames * sizeof(float)) return kAudio_ParamError;
                auto* samples = static_cast<float*>(buffer.mData);
                for (AUAudioFrameCount index = 0; index < frames; ++index) {
                    samples[index] = bus == 0 ? program[index % program.size()] : detector[index % detector.size()];
                }
                return noErr;
            });
        if (status != noErr) throw std::runtime_error("AUv3 offline render returned " + std::to_string(status));
        sample_time += frames;
        // A block with no new events may finish an earlier ramp without invalidating the tree's cached value.
        // Refresh on the offline owner thread from the fixture's renderer state.
        AUParameter* lead = [tree parameterWithAddress:lead_address];
        const auto observed = tree.implementorValueProvider(lead);
        if (lead.value != observed) lead.value = observed;
        NSMutableArray* samples = [NSMutableArray arrayWithCapacity:frames];
        for (AUAudioFrameCount index = 0; index < frames; ++index) [samples addObject:@(output[index])];
        publish(@{@"status": @"rendered", @"samples": samples});
    }
};

void render_program(OfflineRender& renderer, std::istringstream& input) {
    AUAudioFrameCount frames = 0;
    std::array<float, timed_frames> program{};
    if (renderer.sidechain || !(input >> frames) || frames == 0 || frames > program.size()) {
        throw std::runtime_error("Invalid external program frame count");
    }
    for (AUAudioFrameCount index = 0; index < frames; ++index) {
        auto& sample = program[index];
        if (!(input >> sample) || !std::isfinite(sample)) throw std::runtime_error("Invalid external program sample");
    }
    std::string trailing;
    if (input >> trailing) throw std::runtime_error("Unexpected input after the external program");
    renderer.publish_samples(frames, program);
}

void render_inputs(OfflineRender& renderer, std::istringstream& input, bool counted = false) {
    if (!renderer.sidechain) throw std::runtime_error("Explicit detector input requires the sidechain fixture");
    AUAudioFrameCount frames = detector_signal.size();
    if (counted && (!(input >> frames) || frames == 0 || frames > timed_frames)) {
        throw std::runtime_error("Invalid frame count for the sidechain fixture");
    }
    std::array<float, timed_frames> program{}, detector{};
    for (auto* samples : {&program, &detector}) {
        for (AUAudioFrameCount index = 0; index < frames; ++index) {
            auto& sample = (*samples)[index];
            if (!(input >> sample) || !std::isfinite(sample)) {
                throw std::runtime_error("Invalid input sample for the sidechain fixture");
            }
        }
    }
    std::string trailing;
    if (input >> trailing) throw std::runtime_error("Unexpected input after the sidechain block");
    renderer.publish_samples(frames, program, detector);
}

void render_parameters(AUAudioUnit* unit, OfflineRender& renderer, std::istringstream& input, bool ramps) {
    struct Point {
        AUAudioFrameCount offset = 0;
        AUAudioFrameCount duration = 0;
        AUValue value = 0;
    };
    std::array<Point, timed_point_limit> points{};
    NSString* invalid = ramps ? @"invalid-ramp" : @"invalid-step";
    AUParameterAddress address = 0;
    std::size_t count = 0;
    if (!(input >> address >> count) || address != lead_address || count == 0 || count > points.size()) {
        publish(@{@"status": invalid});
        return;
    }
    for (std::size_t index = 0; index < count; ++index) {
        auto& point = points[index];
        if (!(input >> point.offset) || (ramps && !(input >> point.duration)) || !(input >> point.value) ||
            point.offset >= timed_frames || (ramps && (point.duration == 0 || point.duration > timed_frames)) ||
            renderer.sample_time + point.offset < renderer.reserved_ramp_end ||
            (index > 0 && points[index - 1].offset >= point.offset) ||
            (index > 0 && point.offset < points[index - 1].offset + points[index - 1].duration) ||
            !std::isfinite(point.value) || point.value < 0 || point.value > 100) {
            publish(@{@"status": invalid});
            return;
        }
    }
    std::string trailing;
    if (input >> trailing) {
        publish(@{@"status": invalid});
        return;
    }
    AUScheduleParameterBlock schedule = unit.scheduleParameterBlock;
    for (std::size_t index = 0; index < count; ++index) {
        const auto& point = points[index];
        schedule(AUEventSampleTimeImmediate + point.offset, point.duration, address, point.value);
    }
    if (ramps) {
        const auto& last = points[count - 1];
        renderer.reserved_ramp_end = renderer.sample_time + last.offset + last.duration;
    }
    renderer.publish_samples(timed_frames);
}

}

int main(int argc, const char** argv) {
    @autoreleasepool {
        try {
            const bool sidechain = argc >= 2 && std::string(argv[1]) == "--sidechain";
            const bool alternate_rate = argc == 4 && sidechain && std::string(argv[2]) == "--rate" &&
                std::string(argv[3]) == "44100";
            if (argc != 1 && !(argc == 2 && sidechain) && !alternate_rate)
                throw std::runtime_error("usage: au-parameter-tree [--sidechain [--rate 44100]]");
            const auto description = sidechain ? sidechain_component : component;
            [AUAudioUnit registerSubclass:[OSTFParameterFixture class] asComponentDescription:description
                name:@"OSTF: Parameter Tree Fixture" version:1];
            NSMutableDictionary<NSString*, AUAudioUnit*>* units = [NSMutableDictionary dictionary];
            std::map<std::string, OfflineRender> renders;
            for (NSString* key in @[@"mix", @"copy"]) {
                NSError* error = nil;
                AUAudioUnit* unit = [[AUAudioUnit alloc] initWithComponentDescription:description
                    options:kAudioComponentInstantiation_LoadInProcess error:&error];
                if (unit.parameterTree.allParameters.count != 2) {
                    const char* detail = error.localizedDescription.UTF8String;
                    throw std::runtime_error(detail ? detail : "fixture parameter tree is incomplete");
                }
                if (alternate_rate) {
                    AVAudioFormat* format = [[AVAudioFormat alloc] initWithCommonFormat:AVAudioPCMFormatFloat32
                        sampleRate:44100 channels:1 interleaved:NO];
                    for (AUAudioUnitBusArray* buses in @[unit.inputBusses, unit.outputBusses]) {
                        for (NSUInteger index = 0; index < buses.count; ++index) {
                            if (![[buses objectAtIndexedSubscript:index] setFormat:format error:&error]) {
                                const char* detail = error.localizedDescription.UTF8String;
                                throw std::runtime_error(detail ? detail : "AU bus rejected 44.1 kHz");
                            }
                        }
                    }
                }
                if (![unit allocateRenderResourcesAndReturnError:&error]) {
                    throw std::runtime_error(error.localizedDescription.UTF8String);
                }
                units[key] = unit;
                auto renderer = OfflineRender{unit.renderBlock, unit.parameterTree};
                renderer.sidechain = sidechain;
                renders.emplace(key.UTF8String, renderer);
            }
            if (units[@"mix"].parameterTree == units[@"copy"].parameterTree) {
                throw std::runtime_error("fixture instances share the same parameter tree");
            }
            publish(@{@"status": @"ready"});
            for (std::string line; std::getline(std::cin, line);) {
                @autoreleasepool {
                    std::istringstream input(line);
                    std::string operation;
                    input >> operation;
                    if (operation == "quit") break;
                    std::string key;
                    input >> key;
                    AUAudioUnit* unit = units[[NSString stringWithUTF8String:key.c_str()]];
                    AUParameterTree* tree = unit.parameterTree;
                    if (!tree) throw std::runtime_error("unknown AUv3 fixture instance");
                    if (operation == "list") list(tree);
                    else if (operation == "inputs") describe_inputs(unit);
                    else if (operation == "sidechain-layout") describe_inputs(unit, true);
                    else if (operation == "set") set(tree, input);
                    else if (operation == "render") renders.at(key).publish_samples();
                    else if (operation == "render-block") renders.at(key).publish_samples(timed_frames);
                    else if (operation == "render-program") render_program(renders.at(key), input);
                    else if (operation == "render-inputs" || operation == "render-inputs-block")
                        render_inputs(renders.at(key), input, operation == "render-inputs-block");
                    else if (operation == "render-steps" || operation == "render-ramps") {
                        render_parameters(unit, renders.at(key), input, operation == "render-ramps");
                    }
                    else if (operation == "capture-state") capture(unit);
                    else if (operation == "restore-state") restore(unit, input);
                    else throw std::runtime_error("unknown parameter tree probe operation");
                }
            }
            for (AUAudioUnit* unit in units.allValues) [unit deallocateRenderResources];
        } catch (const std::exception& error) {
            std::cerr << error.what() << '\n';
            return 1;
        }
    }
}
