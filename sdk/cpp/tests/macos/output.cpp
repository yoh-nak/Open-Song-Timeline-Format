// SPDX-License-Identifier: MIT
#include "audition.hpp"
#include <AudioToolbox/AudioToolbox.h>
#include <CoreAudio/CoreAudio.h>
#include <atomic>
#include <chrono>
#include <thread>
#include <memory>
#include <poll.h>
#include <unistd.h>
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
    std::atomic<int> status{0}, progress{0}, stopRequested{0};
    int stoppedAt = -1, end = 0, releaseFrames = 0;

    int cut = -1;
    std::unique_ptr<Preview> following;
    Preview* playing = this; // Only the head owns the callback cursor.

    // Callback thread only. Reconstruct active IDs from the consumed prefix.
    // Preserve the schedule until every corresponding note-off has been built.
    void cancel() {
        int active[65]{};
        for (int i = 0; i < next; ++i) {
            const auto& e = schedule[i];
            if (e.type == Event::kNoteOnEvent) active[e.noteOn.noteId] = e.noteOn.pitch + 1;
            else active[e.noteOff.noteId] = 0;
        }
        stoppedAt = cursor;
        if (releaseFrames) end = std::min(frames, cursor + releaseFrames);
        count = next = 0;
        for (int id = 1; id <= 64; ++id) {
            if (!active[id]) continue;
            Event off{};
            off.type = Event::kNoteOffEvent;
            off.sampleOffset = cursor;
            off.noteOff.noteId = id;
            off.noteOff.pitch = active[id] - 1;
            schedule[count++] = off;
        }
    }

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
        end = frames;
        capture.resize(2 * frames);
        return true;
    }

    // The controller supplies a stop frame before each plan, -1 for the final plan.
    // Allocate and validate the whole sequence before opening the output.
    bool prepareChain(int rate) {
        int countPlans;
        if (!(std::cin >> countPlans) || countPlans < 2 || countPlans > 8) return false;
        int total = 0;
        auto* plan = this;
        for (int i = 0; i < countPlans; ++i) {
            if (!(std::cin >> plan->cut) || !plan->prepare(rate)) return false;
            if (i + 1 < countPlans) {
                const int tail = rate / 100 + 32;
                if (plan->cut <= 0 || plan->cut > plan->frames - tail) return false;
                plan->end = plan->cut + tail;
                plan->following.reset(new Preview{processor, mute});
            } else if (plan->cut != -1) return false;
            total += plan->end;
            if (total > 10 * rate) return false;
            plan = plan->following.get();
        }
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
        progress.store(cursor);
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
    for (int offset = 0; offset < static_cast<int>(n) && p.playing;) {
        auto& voice = *p.playing;
        if (voice.stoppedAt < 0 && (voice.cursor == voice.cut || voice.stopRequested.load()))
            voice.cancel();
        const int limit = voice.cursor < voice.cut ? voice.cut : voice.end;
        const int size = std::min({block, static_cast<int>(n) - offset, limit - voice.cursor});
        if (!voice.process(output[0] + offset, output[1] + offset, size)) {
            for (auto channel : output) std::fill_n(channel, n, 0.f);
            p.status.store(-1);
            return kAudio_ParamError;
        }
        offset += size;
        if (voice.cursor == voice.end) p.playing = voice.following.get();
    }
    if (!p.playing) p.status.store(1);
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

bool run(IAudioProcessor& processor, int rate, std::string_view mode, bool* restart = nullptr) {
    const bool chain = mode == "--pull-chain" || mode == "--device-chain" || mode == "--play-chain";
    const bool hardware = mode != "--pull" && mode != "--pull-stop" && mode != "--pull-chain";
    const bool control = mode == "--device-control" || mode == "--play-control";
    const bool muted = mode == "--device-chain" || mode == "--device-check" || mode == "--device-control";
    Preview p{processor, muted};
    if (!(chain ? p.prepareChain(rate) : p.prepare(rate))) return false;
    // The fixture has a 10 ms release. Drain it before reopening the output.
    if (restart) p.releaseFrames = rate / 100 + 32;
    if (hardware) {
        AudioObjectPropertyAddress address{kAudioHardwarePropertyDefaultOutputDevice,
                                           kAudioObjectPropertyScopeGlobal, kAudioObjectPropertyElementMain};
        AudioDeviceID device = kAudioObjectUnknown;
        UInt32 size = sizeof(device);
        if (AudioObjectGetPropertyData(kAudioObjectSystemObject, &address, 0, nullptr, &size, &device) != noErr)
            return false;
        if (device == kAudioObjectUnknown) {
            std::cerr << "No Core Audio default output device\n";
            if (muted) std::cout << "unavailable\n";
            return muted;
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
        bool announced = false;
        while (!p.status.load() && std::chrono::steady_clock::now() < until) {
            if (control && !p.stopRequested.load()) {
                if (!announced && p.progress.load() > 0) {
                    std::cout << "playing" << std::endl;
                    announced = true;
                }
                // The controller sends one byte after "playing". No pipe I/O
                // or waiting for the controller on the audio thread.
                pollfd input{STDIN_FILENO, POLLIN, 0};
                if (announced && poll(&input, 1, 0) > 0) {
                    char command;
                    const auto n = read(STDIN_FILENO, &command, 1);
                    if (n < 0 || (n && command != 'S')) return false;
                    if (restart && !n) return false; // Never replay on disconnect.
                    p.stopRequested.store(1); // EOF also disconnects the voice.
                }
            }
            std::this_thread::sleep_for(std::chrono::milliseconds(2));
        }
        if (!muted) std::this_thread::sleep_for(std::chrono::milliseconds(100));
        if (AudioOutputUnitStop(unit.handle) != noErr) return false;
        unit.started = false;
    } else {
        AudioTimeStamp stamp{};
        stamp.mFlags = kAudioTimeStampSampleTimeValid;
        constexpr UInt32 slice = 769;
        float left[slice], right[slice];
        struct Stereo { UInt32 count; AudioBuffer channels[2]; };
        auto* expected = &p;
        int index = 0;
        for (int start = 0; !p.status.load() && start < rate * 10; start += slice) {
            if (mode == "--pull-stop" && start == 5 * slice) p.stopRequested.store(1);
            Stereo data{2, {{1, sizeof(left), left}, {1, sizeof(right), right}}};
            AudioUnitRenderActionFlags flags = 0;
            stamp.mSampleTime = start;
            if (AudioUnitRender(unit.handle, &flags, &stamp, 0, slice,
                                reinterpret_cast<AudioBufferList*>(&data)) != noErr) return false;
            for (UInt32 i = 0; i < slice; ++i) {
                if (left[i] != (expected ? expected->capture[index] : 0.f) ||
                    right[i] != (expected ? expected->capture[index + expected->frames] : 0.f)) return false;
                if (expected && ++index == expected->end) {
                    expected = expected->following.get();
                    index = 0;
                }
            }
        }
    }
    if (p.status.load() != 1 || !p.calls) return false;
    int total = 0;
    for (auto* plan = &p; plan; plan = plan->following.get()) {
        if (plan->next != plan->count || plan->cursor != plan->end ||
            (chain && plan->cut != plan->stoppedAt)) return false;
        total += plan->end;
    }
    if (restart) {
        if (p.stoppedAt < 0 || p.end - p.stoppedAt != p.releaseFrames) return false;
        *restart = true;
    }
    if (control || mode == "--pull-stop") {
        std::cout << p.stoppedAt << '\n';
        std::cerr << mode << " stop frame " << p.stoppedAt << '\n';
    }
    std::cerr << mode << " " << rate << " Hz " << total << " frames " << p.calls << " callbacks\n";
    for (int ch = 0; ch < 2; ++ch) {
        for (auto* plan = &p; plan; plan = plan->following.get())
            std::cout.write(reinterpret_cast<const char*>(plan->capture.data() + ch * plan->frames),
                            plan->end * sizeof(float));
    }
    return bool(std::cout);
}
} // namespace

bool renderOutput(Steinberg::Vst::IComponent& device, int rate, std::string_view mode) {
    return audition::withProcessor(device, rate, Steinberg::Vst::kRealtime,
        [mode](auto& processor, int hz) {
            if (mode != "--pull-replay" && mode != "--device-replay") return run(processor, hz, mode);
            const bool hardware = mode == "--device-replay";
            bool restart = false;
            if (!run(processor, hz, hardware ? "--device-control" : "--pull-stop", &restart)) return false;
            if (!restart) return true; // Muted probe reported an unavailable device.
            // Both requests share this active processor, never the cancelled event queue.
            std::cerr << mode << " restarting same VST3 processor\n";
            return run(processor, hz, hardware ? "--device-check" : "--pull");
        });
}
