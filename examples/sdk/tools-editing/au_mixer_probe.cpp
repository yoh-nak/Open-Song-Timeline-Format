// Host one Apple mixer through AudioToolbox, without opening an audio device.
#include <AudioToolbox/AudioToolbox.h>
#include <CoreFoundation/CoreFoundation.h>

#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <memory>
#include <sstream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace {
constexpr auto volume = kMultiChannelMixerParam_Volume;
constexpr UInt32 block_frames = 512;
constexpr UInt32 step_probe_blocks = 8;
constexpr std::array<float, 4> signal{0.5F, -0.25F, 0.125F, -0.5F};

void checked(OSStatus status, const char* operation) {
    if (status != noErr) {
        throw std::runtime_error(std::string(operation) + ": " + std::to_string(status));
    }
}

struct Release {
    void operator()(CFTypeRef value) const { CFRelease(value); }
};
using PropertyList = std::unique_ptr<const void, Release>;

class Mixer {
public:
    Mixer() {
        const AudioComponentDescription description{
            kAudioUnitType_Mixer, kAudioUnitSubType_MultiChannelMixer, kAudioUnitManufacturer_Apple, 0, 0,
        };
        const auto component = AudioComponentFindNext(nullptr, &description);
        if (!component) throw std::runtime_error("Apple Multichannel Mixer was not found");
        checked(AudioComponentInstanceNew(component, &unit_), "instantiate mixer");
        try {
            configure_render();
            select_volume();
            // Establish a known fixture value before comparing the original and restored instances.
            set(1.0F);
            if (read() != 1.0F) throw std::runtime_error("mixer did not accept the fixture volume");
        } catch (...) {
            if (initialized_) AudioUnitUninitialize(unit_);
            AudioComponentInstanceDispose(unit_);
            throw;
        }
    }

    Mixer(const Mixer&) = delete;
    Mixer& operator=(const Mixer&) = delete;
    ~Mixer() {
        AudioUnitUninitialize(unit_);
        AudioComponentInstanceDispose(unit_);
    }

    AudioUnitScope scope() const { return scope_; }

    float read() const {
        AudioUnitParameterValue value = 0;
        checked(AudioUnitGetParameter(unit_, volume, scope_, 0, &value), "read mixer volume");
        return value;
    }

    void set(float value) {
        checked(AudioUnitSetParameter(unit_, volume, scope_, 0, value, 0), "set mixer volume");
    }

    std::array<float, signal.size()> render() {
        // Measure the settled output after a short, fixed set of offline blocks.
        for (int block = 0; block < 3; ++block) render_block();
        const auto output = render_block();
        std::array<float, signal.size()> samples{};
        std::copy_n(output.end() - samples.size(), samples.size(), samples.begin());
        return samples;
    }

    void probe_step(UInt32 offset, float value) {
        AudioUnitParameterEvent event{};
        event.scope = scope_;
        event.element = 0;
        event.parameter = volume;
        event.eventType = kParameterEvent_Immediate;
        event.eventValues.immediate.bufferOffset = offset;
        event.eventValues.immediate.value = value;
        Schedule schedule{unit_, event};
        checked(AudioUnitAddRenderNotify(unit_, schedule_step, &schedule), "add step notification");
        std::array<float, block_frames> output{};
        try {
            output = render_block();
        } catch (...) {
            AudioUnitRemoveRenderNotify(unit_, schedule_step, &schedule);
            throw;
        }
        checked(AudioUnitRemoveRenderNotify(unit_, schedule_step, &schedule), "remove step notification");
        if (!schedule.called) throw std::runtime_error("pre-render notification did not run");
        std::cout << "{\"status\":\"step-probed\",\"scheduleStatus\":" << schedule.status
                  << ",\"value\":" << read() << ",\"samples\":[";
        for (UInt32 block = 0; block < step_probe_blocks; ++block) {
            if (block != 0) output = render_block();
            for (UInt32 frame = 0; frame < block_frames; ++frame) {
                if (block != 0 || frame != 0) std::cout << ',';
                if (!std::isfinite(output[frame])) throw std::runtime_error("non-finite mixer output");
                std::cout << output[frame];
            }
        }
        std::cout << "]}" << std::endl;
    }

    PropertyList capture() const {
        CFPropertyListRef state = nullptr;
        UInt32 size = sizeof(state);
        checked(AudioUnitGetProperty(unit_, kAudioUnitProperty_ClassInfo, kAudioUnitScope_Global, 0, &state, &size),
                "capture mixer state");
        PropertyList captured(state);
        if (!captured || CFGetTypeID(captured.get()) != CFDictionaryGetTypeID()) {
            throw std::runtime_error("mixer did not return a state dictionary");
        }
        return captured;
    }

    void restore(CFPropertyListRef state) {
        auto status = AudioUnitSetProperty(unit_, kAudioUnitProperty_ClassInfoFromDocument,
                                          kAudioUnitScope_Global, 0, &state, sizeof(state));
        if (status != noErr) {
            status = AudioUnitSetProperty(unit_, kAudioUnitProperty_ClassInfo, kAudioUnitScope_Global, 0, &state, sizeof(state));
        }
        checked(status, "restore mixer state");
    }

private:
    struct Schedule {
        AudioUnit unit;
        AudioUnitParameterEvent event;
        bool called = false;
        OSStatus status = noErr;
    };

    static OSStatus schedule_step(void* context, AudioUnitRenderActionFlags* flags, const AudioTimeStamp*,
                                  UInt32, UInt32, AudioBufferList*) {
        auto& schedule = *static_cast<Schedule*>(context);
        if ((*flags & kAudioUnitRenderAction_PreRender) && !schedule.called) {
            schedule.called = true;
            schedule.status = AudioUnitScheduleParameters(schedule.unit, &schedule.event, 1);
        }
        return noErr;
    }

    std::array<float, block_frames> render_block() {
        std::array<float, block_frames> output{};
        AudioBufferList buffer{1, {{1, sizeof(output), output.data()}}};
        AudioUnitRenderActionFlags flags = 0;
        AudioTimeStamp time{};
        time.mSampleTime = sample_time_;
        time.mFlags = kAudioTimeStampSampleTimeValid;
        checked(AudioUnitRender(unit_, &flags, &time, 0, block_frames, &buffer), "render mixer output");
        sample_time_ += block_frames;
        return output;
    }

    static OSStatus provide_input(void* context, AudioUnitRenderActionFlags*, const AudioTimeStamp* time,
                                  UInt32 bus, UInt32 frames, AudioBufferList* data) {
        if (bus != 0 || !data || data->mNumberBuffers != 1 || frames > block_frames) return kAudio_ParamError;
        auto& buffer = data->mBuffers[0];
        const UInt32 bytes = frames * sizeof(float);
        if (buffer.mData && buffer.mDataByteSize < bytes) return kAudio_ParamError;
        if (!buffer.mData) buffer.mData = static_cast<Mixer*>(context)->input_.data();
        buffer.mNumberChannels = 1;
        buffer.mDataByteSize = bytes;
        auto* samples = static_cast<float*>(buffer.mData);
        const auto offset = time && (time->mFlags & kAudioTimeStampSampleTimeValid) && time->mSampleTime >= 0
            ? static_cast<UInt64>(time->mSampleTime) % signal.size() : 0;
        for (UInt32 frame = 0; frame < frames; ++frame) samples[frame] = signal[(offset + frame) % signal.size()];
        return noErr;
    }

    void configure_render() {
        const UInt32 inputs = 1;
        checked(AudioUnitSetProperty(unit_, kAudioUnitProperty_ElementCount, kAudioUnitScope_Input,
                                     0, &inputs, sizeof(inputs)), "configure mixer input count");

        AudioStreamBasicDescription format{};
        format.mSampleRate = 48000;
        format.mFormatID = kAudioFormatLinearPCM;
        format.mFormatFlags = kAudioFormatFlagsNativeFloatPacked | kAudioFormatFlagIsNonInterleaved;
        format.mBytesPerPacket = sizeof(float);
        format.mFramesPerPacket = 1;
        format.mBytesPerFrame = sizeof(float);
        format.mChannelsPerFrame = 1;
        format.mBitsPerChannel = 8 * sizeof(float);
        for (const auto scope : {kAudioUnitScope_Input, kAudioUnitScope_Output}) {
            checked(AudioUnitSetProperty(unit_, kAudioUnitProperty_StreamFormat, scope, 0, &format, sizeof(format)),
                    "configure mixer stream format");
        }

        const AURenderCallbackStruct callback{provide_input, this};
        checked(AudioUnitSetProperty(unit_, kAudioUnitProperty_SetRenderCallback, kAudioUnitScope_Input,
                                     0, &callback, sizeof(callback)), "connect mixer fixture input");
        checked(AudioUnitInitialize(unit_), "initialize mixer renderer");
        initialized_ = true;
        checked(AudioUnitSetParameter(unit_, volume, kAudioUnitScope_Input, 0, 1.0F, 0), "set mixer input gain");
    }

    void select_volume() {
        for (const auto scope : {kAudioUnitScope_Output, kAudioUnitScope_Global}) {
            UInt32 size = 0;
            if (AudioUnitGetPropertyInfo(unit_, kAudioUnitProperty_ParameterList, scope, 0, &size, nullptr) != noErr
                || size == 0 || size % sizeof(AudioUnitParameterID) != 0) continue;
            std::vector<AudioUnitParameterID> parameters(size / sizeof(AudioUnitParameterID));
            checked(AudioUnitGetProperty(unit_, kAudioUnitProperty_ParameterList, scope, 0, parameters.data(), &size),
                    "enumerate mixer parameters");
            if (std::find(parameters.begin(), parameters.end(), volume) == parameters.end()) continue;

            AudioUnitParameterInfo info{};
            size = sizeof(info);
            checked(AudioUnitGetProperty(unit_, kAudioUnitProperty_ParameterInfo, scope, volume, &info, &size),
                    "inspect mixer volume");
            if ((info.flags & kAudioUnitParameterFlag_CFNameRelease) && info.cfNameString) CFRelease(info.cfNameString);
            const auto access = kAudioUnitParameterFlag_IsReadable | kAudioUnitParameterFlag_IsWritable;
            if ((info.flags & access) != access || info.minValue != 0 || info.maxValue < 1) continue;
            AudioUnitParameterValue current = 0;
            if (AudioUnitGetParameter(unit_, volume, scope, 0, &current) != noErr) continue;
            scope_ = scope;
            return;
        }
        throw std::runtime_error("mixer does not expose a readable and writable 0-to-1 volume range");
    }

    AudioUnit unit_ = nullptr;
    AudioUnitScope scope_ = kAudioUnitScope_Global;
    bool initialized_ = false;
    std::array<float, block_frames> input_{};
    double sample_time_ = 0;
};

void publish(const char* status, float value) {
    std::cout << "{\"status\":\"" << status << "\",\"value\":" << value << "}" << std::endl;
}
} // namespace

int main() {
    try {
        auto mixer = std::make_unique<Mixer>();
        std::cout << "{\"status\":\"ready\",\"scope\":" << mixer->scope() << ",\"parameterId\":" << volume
                  << "}" << std::endl;
        for (std::string line; std::getline(std::cin, line);) {
            std::istringstream input(line);
            std::string operation;
            input >> operation;
            if (operation == "quit") break;
            if (operation == "read") {
                publish("value", mixer->read());
            } else if (operation == "render") {
                const auto samples = mixer->render();
                std::cout << "{\"status\":\"rendered\",\"samples\":[" << samples[0] << ',' << samples[1] << ','
                          << samples[2] << ',' << samples[3] << "]}" << std::endl;
            } else if (operation == "schedule-gain") {
                unsigned scope = 0;
                unsigned parameter = 0;
                UInt32 offset = 0;
                float value = 0;
                if (!(input >> scope >> parameter >> offset >> value) || scope != mixer->scope() || parameter != volume
                    || offset >= block_frames || !std::isfinite(value) || value < 0 || value > 1) {
                    std::cout << "{\"status\":\"invalid-value\"}" << std::endl;
                } else {
                    mixer->probe_step(offset, value);
                }
            } else if (operation == "set") {
                float before = 0;
                float after = 0;
                if (!(input >> before >> after) || !std::isfinite(before) || !std::isfinite(after) || after < 0 || after > 1) {
                    std::cout << "{\"status\":\"invalid-value\"}" << std::endl;
                } else if (mixer->read() != before) {
                    std::cout << "{\"status\":\"stale\"}" << std::endl;
                } else {
                    mixer->set(after);
                    publish("applied", mixer->read());
                }
            } else if (operation == "reopen") {
                const auto expected = mixer->read();
                const auto state = mixer->capture();
                PropertyList bytes(CFPropertyListCreateData(nullptr, state.get(), kCFPropertyListBinaryFormat_v1_0, 0, nullptr));
                if (!bytes) throw std::runtime_error("could not serialize the mixer state");
                PropertyList restored(CFPropertyListCreateWithData(nullptr, static_cast<CFDataRef>(bytes.get()),
                                                                 kCFPropertyListImmutable, nullptr, nullptr));
                if (!restored) throw std::runtime_error("could not decode the saved mixer state");
                auto fresh = std::make_unique<Mixer>();
                if (fresh->scope() != mixer->scope()) throw std::runtime_error("mixer scope changed on reopen");
                const auto fresh_value = fresh->read();
                fresh->restore(restored.get());
                const auto recalled = fresh->read();
                const bool matches = recalled == expected;
                std::cout << "{\"status\":\"" << (matches ? "restored" : "state-mismatch") << "\",\"fresh\":"
                          << fresh_value << ",\"value\":" << recalled << "}" << std::endl;
                if (matches) mixer = std::move(fresh);
            } else if (operation == "replay-volume") {
                unsigned scope = 0;
                unsigned parameter = 0;
                float value = 0;
                if (!(input >> scope >> parameter >> value) || scope != mixer->scope() || parameter != volume
                    || !std::isfinite(value) || value < 0 || value > 1) {
                    std::cout << "{\"status\":\"invalid-value\"}" << std::endl;
                    continue;
                }
                auto fresh = std::make_unique<Mixer>();
                if (fresh->scope() != scope) throw std::runtime_error("mixer scope changed on parameter replay");
                fresh->set(value);
                publish("replayed", fresh->read());
                mixer = std::move(fresh);
            } else {
                throw std::runtime_error("unknown mixer probe operation");
            }
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
