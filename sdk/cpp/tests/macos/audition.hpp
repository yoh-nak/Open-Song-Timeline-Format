// SPDX-License-Identifier: MIT
#pragma once
#include "../../../portable-dsp/examples/vst3/input_events.hpp"
#include "tools_vst3_parameter_probe.hpp"
#include <iostream>

// Offline reference pipe. Each request renders one block on the same processor.
namespace audition {
using namespace Steinberg;
using namespace Steinberg::Vst;
constexpr int32 maxFrames = 512;

inline bool render(IAudioProcessor& processor, int rate) {
    std::cout << "ready " << rate << ' ' << maxFrames << ' ' << processor.getTailSamples() << std::endl;
    int32 frames, count;
    while (std::cin >> frames >> count) {
        if (!frames && !count) return true;
        if (frames < 1 || frames > maxFrames || count < 0 || count > 128) return false;
        Event events[128]{};
        for (int32 i = 0; i < count; ++i) {
            auto& e = events[i];
            int32 id, pitch, velocity;
            if (!(std::cin >> e.sampleOffset >> id >> pitch >> velocity) ||
                e.sampleOffset < 0 || e.sampleOffset >= frames ||
                (i && e.sampleOffset < events[i-1].sampleOffset) ||
                id < 1 || pitch < 0 || pitch > 127 || velocity < 0 || velocity > 127) return false;
            if (velocity) {
                e.type = Event::kNoteOnEvent;
                e.noteOn.noteId = id;
                e.noteOn.pitch = static_cast<int16>(pitch);
                e.noteOn.velocity = velocity / 127.f;
            } else {
                e.type = Event::kNoteOffEvent;
                e.noteOff.noteId = id;
                e.noteOff.pitch = static_cast<int16>(pitch);
            }
        }
        portable_dsp_vst3::InputEvents input(events, count);
        Sample32 left[maxFrames]{}, right[maxFrames]{};
        Sample32* channels[]{left, right};
        AudioBusBuffers bus{};
        bus.numChannels = 2;
        bus.channelBuffers32 = channels;
        ProcessData data{};
        data.processMode = kOffline;
        data.symbolicSampleSize = kSample32;
        data.numSamples = frames;
        data.inputEvents = &input;
        data.numOutputs = 1;
        data.outputs = &bus;
        if (processor.process(data) != kResultOk) return false;
        for (auto* samples : channels)
            std::cout.write(reinterpret_cast<const char*>(samples), frames * sizeof(Sample32));
        if (!std::cout.flush()) return false;
    }
    return false;
}

template<class Render>
inline bool withProcessor(IComponent& device, int rate, int32 mode, Render renderBlocks) {
    auto processor = parameter_probe::query<IAudioProcessor>(device, INLINE_UID_OF(IAudioProcessor));
    ProcessSetup setup{mode, kSample32, maxFrames, static_cast<double>(rate)};
    SpeakerArrangement stereo = SpeakerArr::kStereo;
    if (!processor || processor->setBusArrangements(nullptr, 0, &stereo, 1) != kResultOk ||
        processor->setupProcessing(setup) != kResultOk ||
        device.activateBus(kEvent, kInput, 0, true) != kResultOk ||
        device.activateBus(kAudio, kOutput, 0, true) != kResultOk ||
        device.setActive(true) != kResultOk) return false;
    bool ok = processor->setProcessing(true) == kResultOk;
    if (ok) {
        ok = renderBlocks(*processor, rate);
        ok = processor->setProcessing(false) == kResultOk && ok;
    }
    return device.setActive(false) == kResultOk && ok;
}

inline bool run(IComponent& device, int rate) {
    return withProcessor(device, rate, kOffline, render);
}
} // namespace audition
