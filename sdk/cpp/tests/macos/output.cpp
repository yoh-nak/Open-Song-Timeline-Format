// SPDX-License-Identifier: MIT
#include "audition.hpp"
#include <AudioToolbox/AudioToolbox.h>
#include <CoreAudio/CoreAudio.h>
#include <atomic>
#include <chrono>
#include <thread>
#include <vector>

namespace {
using namespace Steinberg;
using namespace Steinberg::Vst;
constexpr int block = audition::maxFrames;
static_assert(std::atomic<int>::is_always_lock_free);

// All ownership, scheduling and storage allocation happen before AudioOutputUnitStart.
struct Preview {
    IAudioProcessor& processor;
    bool mute;
    Event schedule[128]{};
    int count = 0, next = 0, frames = 0, cursor = 0, calls = 0;
    std::vector<float> capture;
    std::atomic<int> status{0};

    bool prepare(int rate) {
        if (!(std::cin >> frames >> count) || frames < 1 || frames > 10 * rate ||
            count < 2 || count > 128) return false;
        int active[65]{};
        for (int i = 0; i < count; ++i) {
            auto& e = schedule[i];
            int key, pitch, velocity;
            if (!(std::cin >> e.sampleOffset >> key >> pitch >> velocity) ||
                e.sampleOffset < 0 || e.sampleOffset >= frames ||
                (i && e.sampleOffset < schedule[i-1].sampleOffset) ||
                key < 1 || key > 64 || pitch < 0 || pitch > 127 || velocity < 0 || velocity > 127)
                return false;
            if (velocity) {
                if (active[key]) return false;
                active[key] = pitch + 1;
                e.type = Event::kNoteOnEvent;
                e.noteOn.noteId = key;
                e.noteOn.pitch = pitch;
                e.noteOn.velocity = velocity / 127.f;
            } else {
                if (active[key] != pitch + 1) return false;
                active[key] = 0;
                e.type = Event::kNoteOffEvent;
                e.noteOff.noteId = key;
                e.noteOff.pitch = pitch;
            }
        }
        for (auto key : active) if (key) return false;
        if (frames - schedule[count-1].sampleOffset < rate / 100) return false;
        capture.resize(2 * frames);
        return true;
    }

    bool process(float* left, float* right, int size) {
        const int begin = next;
        while (next < count && schedule[next].sampleOffset < cursor + size) {
            schedule[next++].sampleOffset -= cursor;
        }
        portable_dsp_vst3::InputEvents input(schedule + begin, next - begin);
        float* channels[]{left, right};
        AudioBusBuffers bus{};
        bus.numChannels = 2;
        bus.channelBuffers32 = channels;
        ProcessData data{};
        data.processMode = kRealtime;
        data.symbolicSampleSize = kSample32;
        data.numSamples = size;
        data.inputEvents = &input;
        data.numOutputs = 1;
        data.outputs = &bus;
        if (processor.process(data) != kResultOk) return false;
        for (int ch = 0; ch < 2; ++ch) {
            std::copy_n(channels[ch], size, capture.data() + frames * ch + cursor);
            if (mute) std::fill_n(channels[ch], size, 0.f);
        }
        cursor += size;
        return true;
    }
};

OSStatus pull(void* context, AudioUnitRenderActionFlags*, const AudioTimeStamp*, UInt32,
              UInt32 n, AudioBufferList* buffers) {
    auto& p = *static_cast<Preview*>(context);
    if (!buffers || buffers->mNumberBuffers != 2 || n > 65536) {
        p.status.store(-1);
        return kAudio_ParamError;
    }
    float* output[2];
    for (int ch = 0; ch < 2; ++ch) {
        auto& b = buffers->mBuffers[ch];
        if (!b.mData || b.mNumberChannels != 1 || b.mDataByteSize < n * sizeof(float)) {
            p.status.store(-1);
            return kAudio_ParamError;
        }
        output[ch] = static_cast<float*>(b.mData);
        std::fill_n(output[ch], n, 0.f);
    }
    if (p.status.load() != 0) return noErr;
    ++p.calls;
    for (int offset = 0; offset < static_cast<int>(n) && p.cursor < p.frames;) {
        const int size = std::min({block, static_cast<int>(n) - offset, p.frames - p.cursor});
        if (!p.process(output[0] + offset, output[1] + offset, size)) {
            for (auto channel : output) std::fill_n(channel, n, 0.f);
            p.status.store(-1);
            return kAudio_ParamError;
        }
        offset += size;
    }
    if (p.cursor == p.frames) p.status.store(1);
    return noErr;
}

struct Unit {
    AudioUnit handle{};
    bool initialized = false, started = false;
    ~Unit() {
        if (started) AudioOutputUnitStop(handle);
        if (initialized) AudioUnitUninitialize(handle);
        if (handle) AudioComponentInstanceDispose(handle);
    }
};

bool run(IAudioProcessor& processor, int rate, std::string_view mode) {
    const bool hardware = mode != "--pull";
    Preview p{processor, mode == "--device-check"};
    if (!p.prepare(rate)) return false;
    if (hardware) {
        AudioObjectPropertyAddress address{kAudioHardwarePropertyDefaultOutputDevice,
                                           kAudioObjectPropertyScopeGlobal, kAudioObjectPropertyElementMain};
        AudioDeviceID device = kAudioObjectUnknown;
        UInt32 size = sizeof(device);
        if (AudioObjectGetPropertyData(kAudioObjectSystemObject, &address, 0, nullptr, &size, &device) != noErr)
            return false;
        if (device == kAudioObjectUnknown) {
            std::cerr << "No Core Audio default output device\n";
            if (mode == "--device-check") std::cout << "unavailable\n";
            return mode == "--device-check";
        }
    }
    Unit unit;
    const OSType subtype = hardware ? kAudioUnitSubType_DefaultOutput : kAudioUnitSubType_GenericOutput;
    AudioComponentDescription desc{kAudioUnitType_Output, subtype, kAudioUnitManufacturer_Apple, 0, 0};
    const auto component = AudioComponentFindNext(nullptr, &desc);
    if (!component || AudioComponentInstanceNew(component, &unit.handle) != noErr) return false;
    AudioStreamBasicDescription format{};
    format.mSampleRate = rate;
    format.mFormatID = kAudioFormatLinearPCM;
    format.mFormatFlags = kAudioFormatFlagsNativeFloatPacked | kAudioFormatFlagIsNonInterleaved;
    format.mBytesPerPacket = format.mBytesPerFrame = sizeof(float);
    format.mFramesPerPacket = 1;
    format.mChannelsPerFrame = 2;
    format.mBitsPerChannel = 32;
    AURenderCallbackStruct callback{pull, &p};
    if (AudioUnitSetProperty(unit.handle, kAudioUnitProperty_StreamFormat, kAudioUnitScope_Input, 0,
                             &format, sizeof(format)) != noErr ||
        (!hardware && AudioUnitSetProperty(unit.handle, kAudioUnitProperty_StreamFormat, kAudioUnitScope_Output,
                                           0, &format, sizeof(format)) != noErr) ||
        AudioUnitSetProperty(unit.handle, kAudioUnitProperty_SetRenderCallback, kAudioUnitScope_Input, 0,
                             &callback, sizeof(callback)) != noErr ||
        AudioUnitInitialize(unit.handle) != noErr) return false;
    unit.initialized = true;
    if (hardware) {
        if (AudioOutputUnitStart(unit.handle) != noErr) return false;
        unit.started = true;
        const auto until = std::chrono::steady_clock::now() + std::chrono::seconds(15);
        while (!p.status.load() && std::chrono::steady_clock::now() < until)
            std::this_thread::sleep_for(std::chrono::milliseconds(5));
        if (mode == "--play") std::this_thread::sleep_for(std::chrono::milliseconds(100));
        if (AudioOutputUnitStop(unit.handle) != noErr) return false;
        unit.started = false;
    } else {
        AudioTimeStamp stamp{};
        stamp.mFlags = kAudioTimeStampSampleTimeValid;
        constexpr UInt32 slice = 769;
        float left[slice], right[slice];
        struct Stereo { UInt32 count; AudioBuffer channels[2]; };
        for (int start = 0; start < p.frames; start += slice) {
            Stereo data{2, {{1, sizeof(left), left}, {1, sizeof(right), right}}};
            AudioUnitRenderActionFlags flags = 0;
            stamp.mSampleTime = start;
            if (AudioUnitRender(unit.handle, &flags, &stamp, 0, slice,
                                reinterpret_cast<AudioBufferList*>(&data)) != noErr) return false;
            for (UInt32 i = 0; i < slice; ++i) {
                const int at = start + i;
                if (left[i] != (at < p.frames ? p.capture[at] : 0.f) ||
                    right[i] != (at < p.frames ? p.capture[at+p.frames] : 0.f)) return false;
            }
        }
    }
    if (p.status.load() != 1 || !p.calls || p.next != p.count) return false;
    std::cerr << mode << " " << rate << " Hz " << p.frames << " frames " << p.calls << " callbacks\n";
    std::cout.write(reinterpret_cast<const char*>(p.capture.data()), p.capture.size() * sizeof(float));
    return bool(std::cout);
}
} // namespace

bool renderOutput(Steinberg::Vst::IComponent& device, int rate, std::string_view mode) {
    return audition::withProcessor(device, rate, Steinberg::Vst::kRealtime,
        [mode](auto& processor, int hz) { return run(processor, hz, mode); });
}
