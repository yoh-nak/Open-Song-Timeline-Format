// SPDX-License-Identifier: MIT
#include "note_events.hpp"
#include "input_events.hpp"
#include "../common/transport_event_admission.hpp"
#include "../common/transport_seek_handoff.hpp"

#include <cstdio>
#include <utility>
#include <vector>
#ifdef _WIN32
#define NOMINMAX
#include <windows.h>
#include <pluginterfaces/base/ibstream.h>
#include <pluginterfaces/vst/ivstaudioprocessor.h>
#include <pluginterfaces/vst/ivsteditcontroller.h>
#include <pluginterfaces/vst/ivstparameterchanges.h>
#include <chrono>
#include <condition_variable>
#include <cstring>
#include <filesystem>
#include <future>
#include <mutex>
#include "../common/windows_process_observation.hpp"
#endif

namespace {
using namespace Steinberg::Vst;
using namespace portable_dsp;
using namespace portable_dsp_vst3;
using portable_dsp_example::TransportEventAdmission;
using portable_dsp_example::TransportEventInbox;
using portable_dsp_example::TransportStamp;
using portable_dsp_example::append_transport_event;

constexpr bool verify_transport_admission() {
    const TransportStamp current{2, 9};
    std::array<int, 2> slots{0, 0};
    std::size_t count = 0;
    if (append_transport_event(current, {3, 9}, 7, slots, count) != TransportEventAdmission::wrong_route ||
        append_transport_event(current, {2, 8}, 7, slots, count) != TransportEventAdmission::stale_generation ||
        append_transport_event(current, {2, 10}, 7, slots, count) != TransportEventAdmission::future_generation ||
        count != 0 || slots[0] != 0 || slots[1] != 0) return false;
    return append_transport_event(current, current, 3, slots, count) == TransportEventAdmission::accepted &&
           append_transport_event(current, current, 5, slots, count) == TransportEventAdmission::accepted &&
           append_transport_event(current, current, 7, slots, count) == TransportEventAdmission::block_full &&
           count == 2 && slots[0] == 3 && slots[1] == 5;
}

static_assert(verify_transport_admission());

Event note(int frame, int id, bool on, float velocity = 0) {
    Event event{};
    event.sampleOffset = frame;
    if (on) {
        event.type = Event::kNoteOnEvent;
        event.noteOn = {0, 69, 0, velocity, 0, id};
    } else {
        event.type = Event::kNoteOffEvent;
        event.noteOff = {0, 69, 0, id, 0};
    }
    return event;
}

Event expression(double value) {
    Event event{};
    event.sampleOffset = 3600;
    event.type = Event::kNoteExpressionValueEvent;
    event.noteExpressionValue = {kVolumeTypeID, 17, value};
    return event;
}

Event poly_pressure(float value) {
    Event event{};
    event.sampleOffset = 3600;
    event.type = Event::kPolyPressureEvent;
    event.polyPressure = {0, 69, value, 17};
    return event;
}

constexpr std::size_t frames = 8000;
constexpr float first_gain = 0.5f / 8;
constexpr float second_gain = 0.75f / 8;

std::array<Event, 5> score_events(bool pressure = false) {
    return {note(0, 17, true, .5f), note(2400, 23, true, .75f),
            pressure ? poly_pressure(.5f) : expression(.125),
            note(4800, 17, false), note(7200, 23, false)};
}

template <std::size_t N, typename Process>
bool render_range(const std::array<Event, N>& source, Process process, int partition, int start,
                  std::vector<float>& left, std::vector<float>& right) {
    const auto end = start + static_cast<int>(left.size());
    std::size_t next = 0;
    while (next < source.size() && source[next].sampleOffset < start) ++next;
    for (int frame = start; frame < end;) {
        const auto length = std::min(partition, end - frame);
        std::array<Event, N> input{};
        std::size_t count = 0;
        while (next < source.size() && source[next].sampleOffset < frame + length) {
            input[count] = source[next++];
            input[count++].sampleOffset -= frame;
        }
        float* output[]{left.data() + (frame - start), right.data() + (frame - start)};
        if (!process(output, length, input.data(), count)) return false;
        frame += length;
    }
    return left == right;
}

template <typename Process>
bool verify(double rate, int partition, Process process, bool pressure = false) {
    const auto source = score_events(pressure);
    std::vector<float> left(frames), right(frames);
    if (!render_range(source, process, partition, 0, left, right)) return false;
    const SineVoiceSettings envelope{static_cast<std::size_t>(std::ceil(rate / 1000)),
                                     static_cast<std::size_t>(std::ceil(rate / 100))};
    SineVoice first, second;
    if (!first.prepare({rate, frames, 1}, envelope) || !second.prepare({rate, frames, 1}, envelope)) return false;
    const SineVoiceEvent first_events[]{
        {0, SineVoiceEventKind::note_on, 17, 440, first_gain},
        {3600, SineVoiceEventKind::note_gain, 17, 0, first_gain * .5f},
        {4800, SineVoiceEventKind::note_off, 17}};
    const SineVoiceEvent second_events[]{
        {2400, SineVoiceEventKind::note_on, 23, 440, second_gain},
        {7200, SineVoiceEventKind::note_off, 23}};
    std::vector<float> solo1(frames), solo2(frames);
    if (!first.process(solo1.data(), frames, first_events, std::size(first_events)) ||
        !second.process(solo2.data(), frames, second_events, std::size(second_events))) return false;
    for (std::size_t i = 0; i < frames; ++i)
        if (std::abs(left[i] - (solo1[i] + solo2[i])) > 1e-7f) return false;
    return true;
}

template <typename Process>
bool verify_tuning(double rate, int partition, Process process) {
    auto first_note = note(0, 17, true, .5f);
    first_note.noteOn.tuning = 50;
    auto up = expression(.55);
    up.noteExpressionValue.typeId = kTuningTypeID;
    auto down = up;
    down.sampleOffset = 4200;
    down.noteExpressionValue.value = .45;
    auto neutral = up;
    neutral.sampleOffset = 4600;
    neutral.noteExpressionValue.value = .5;
    const std::array source{first_note, note(2400, 23, true, .75f), up, down, neutral,
                            note(4800, 17, false), note(7200, 23, false)};
    std::vector<float> left(frames), right(frames);
    if (!render_range(source, process, partition, 0, left, right)) return false;

    const SineVoiceSettings envelope{static_cast<std::size_t>(std::ceil(rate / 1000)),
                                     static_cast<std::size_t>(std::ceil(rate / 100))};
    SineVoice first, second;
    if (!first.prepare({rate, frames, 1}, envelope) || !second.prepare({rate, frames, 1}, envelope)) return false;
    const auto base = 440 * std::exp2(1.0 / 24);
    const SineVoiceEvent first_events[]{
        {0, SineVoiceEventKind::note_on, 17, base, first_gain},
        {3600, SineVoiceEventKind::note_frequency, 17, 2 * base},
        {4200, SineVoiceEventKind::note_frequency, 17, base / 2},
        {4600, SineVoiceEventKind::note_frequency, 17, base},
        {4800, SineVoiceEventKind::note_off, 17}};
    const SineVoiceEvent second_events[]{
        {2400, SineVoiceEventKind::note_on, 23, 440, second_gain},
        {7200, SineVoiceEventKind::note_off, 23}};
    std::vector<float> solo1(frames), solo2(frames);
    if (!first.process(solo1.data(), frames, first_events, std::size(first_events)) ||
        !second.process(solo2.data(), frames, second_events, std::size(second_events))) return false;
    for (std::size_t i = 0; i < frames; ++i)
        if (std::abs(left[i] - (solo1[i] + solo2[i])) > 1e-7f) return false;
    return true;
}

template <typename Process, typename Reset>
bool verify_transport_restart(int partition, Process process, Reset reset) {
    // Both A4 voices are held at the target; note 17 has already received expression.
    constexpr int target = 4000, end = 7300;
    const auto source = score_events();
    std::vector<float> continuous_left(end), continuous_right(end);
    if (!reset() || !render_range(source, process, partition, 0, continuous_left, continuous_right)) return false;

    auto early_release = source[3];
    early_release.sampleOffset = target;
    auto old_expression = expression(.0625);
    old_expression.sampleOffset = target;
    const std::array stale_controls{early_release, old_expression};
    using Inbox = TransportEventInbox<Event, 1>;
    Inbox inbox;
    const auto restart = [&](uint32_t generation, Event queued, bool filter_stale) {
        const TransportStamp current{1, generation};
        const TransportStamp captured{current.route, generation - 1};
        std::vector<float> discarded_left(target), discarded_right(target);
        if (!reset() || !render_range(source, process, partition, 0, discarded_left, discarded_right)) return false;
        if (!inbox.try_push({captured, queued})) return false;
        Inbox::Entry delayed{};
        if (!inbox.try_pop(delayed)) return false;
        std::array<Event, 3> incoming{};
        std::size_t count = 0;
        const auto expected = filter_stale ? TransportEventAdmission::stale_generation : TransportEventAdmission::accepted;
        const auto delivered_stamp = filter_stale ? delayed.stamp : current;
        if (append_transport_event(current, delivered_stamp, delayed.event, incoming, count) != expected ||
            append_transport_event(current, current, source[3], incoming, count) != TransportEventAdmission::accepted ||
            append_transport_event(current, current, source[4], incoming, count) != TransportEventAdmission::accepted) return false;
        // Compare the first control block before the early Note Off can invalidate the scheduled one.
        const auto length = filter_stale ? end - target : partition;
        std::vector<float> left(length), right(length);
        // The final slot is only used by the deliberately unfiltered control.
        const bool rendered = count == 2
            ? render_range(std::array{incoming[0], incoming[1]}, process, partition, target, left, right)
            : render_range(incoming, process, partition, target, left, right);
        const bool exact = std::equal(left.begin(), left.end(), continuous_left.begin() + target) &&
                           std::equal(right.begin(), right.end(), continuous_right.begin() + target);
        return rendered && count == (filter_stale ? 2 : 3) && exact == filter_stale;
    };
    uint32_t generation = 1;
    for (const auto& event : stale_controls) {
        if (!restart(generation++, event, true) || !restart(generation++, event, false)) return false;
    }
    return true;
}

bool verify_direct(double rate, int partition) {
    Instrument instrument;
    const auto process = [&](float** output, int length, const Event* input, std::size_t count) {
        return static_cast<bool>(instrument.process(output, static_cast<std::size_t>(length), input, count));
    };
    if (!instrument.prepare(rate, static_cast<std::size_t>(partition)) ||
        !verify(rate, partition, process)) return false;
    instrument.reset();
    return verify_tuning(rate, partition, process);
}

bool verify_direct_transport_restart() {
    constexpr int partition = 257;
    Instrument instrument;
    return instrument.prepare(48000, partition) &&
           verify_transport_restart(partition, [&](float** output, int length, const Event* input, std::size_t count) {
               return static_cast<bool>(instrument.process(output, static_cast<std::size_t>(length), input, count));
           }, [&] {
               instrument.reset();
               return true;
           });
}

#ifdef _WIN32
using namespace Steinberg;

struct ProcessObservation {
    portable_dsp_example::HeapObservation heap;
    portable_dsp_example::IoObservation io;
    std::size_t calls{};

    bool calibrate(IPluginFactory& factory, const wchar_t* path) {
        PClassInfo info{};
        if (factory.getClassInfo(0, &info) != kResultOk) return false;
        return heap.install([&] {
            void* instance{};
            if (factory.createInstance(info.cid, INLINE_UID_OF(IComponent), &instance) != kResultOk || !instance)
                return false;
            static_cast<IComponent*>(instance)->release();
            return true;
        }) && io.calibrate(path);
    }

    tresult process(IAudioProcessor& processor, ProcessData& data) {
        if (!io.begin()) return kInternalError;
        heap.begin();
        const auto result = processor.process(data);
        heap.end();
        ++calls;
        return io.end(io.processing) ? result : kInternalError;
    }

    bool report(const char* scope = nullptr) const {
        if (scope) std::printf("{\"scope\":\"%s\",", scope);
        else std::putchar('{');
        std::printf("\"callbackCount\":%zu,\"crtAllocations\":%zu,\"crtFrees\":%zu,"
                    "\"controlAllocations\":%zu,\"controlFrees\":%zu,"
                    "\"readOperations\":%llu,\"writeOperations\":%llu,\"otherOperations\":%llu,"
                    "\"controlReadOperations\":%llu}\n",
                    calls, heap.processing.allocations, heap.processing.frees,
                    heap.control.allocations, heap.control.frees,
                    io.processing[0], io.processing[1], io.processing[2], io.control[0]);
        return calls > 0 && heap.processing.allocations == 0 && heap.processing.frees == 0 &&
               io.processing == portable_dsp_example::IoObservation::Counters{};
    }

};

template <typename Check>
bool with_prepared_module(IPluginFactory& factory, double rate, int partition, int32 mode,
                          ProcessObservation* observation, Check check) {
    PClassInfo info{};
    if (factory.countClasses() != 1 || factory.getClassInfo(0, &info) != kResultOk) return false;
    void* instance{};
    if (factory.createInstance(info.cid, INLINE_UID_OF(IComponent), &instance) != kResultOk || !instance) return false;
    const IPtr<IComponent> component(static_cast<IComponent*>(instance), false);
    void* editor{};
    if (component->queryInterface(INLINE_UID_OF(IEditController), &editor) != kResultOk || !editor) return false;
    const IPtr<IEditController> controller(static_cast<IEditController*>(editor), false);
    if (controller->getParameterCount() != 0 || controller->createView(ViewType::kEditor) != nullptr)
        return false;
    void* audio{};
    if (component->queryInterface(INLINE_UID_OF(IAudioProcessor), &audio) != kResultOk || !audio) return false;
    const IPtr<IAudioProcessor> processor(static_cast<IAudioProcessor*>(audio), false);
    if (component->initialize(nullptr) != kResultOk) return false;
    const bool passed = [&] {
        BusInfo events{}, output{};
        SpeakerArrangement stereo = SpeakerArr::kStereo;
        ProcessSetup setup{mode, kSample32, partition, rate};
        if (component->getBusCount(kEvent, kInput) != 1 || component->getBusCount(kAudio, kInput) != 0 ||
            component->getBusInfo(kEvent, kInput, 0, events) != kResultOk || events.channelCount != 16 ||
            component->getBusInfo(kAudio, kOutput, 0, output) != kResultOk || output.channelCount != 2 ||
            component->activateBus(kEvent, kInput, 0, true) != kResultOk ||
            component->activateBus(kAudio, kOutput, 0, true) != kResultOk ||
            processor->setBusArrangements(nullptr, 0, &stereo, 1) != kResultOk ||
            processor->setupProcessing(setup) != kResultOk || component->setActive(true) != kResultOk)
            return false;
        const bool started = processor->setProcessing(true) == kResultOk;
        const auto process = [&](float** channels, int length, const Event* input, std::size_t count, bool measured = true) {
            InputEvents list(input, static_cast<int32>(count));
            AudioBusBuffers bus{};
            bus.numChannels = 2;
            bus.channelBuffers32 = channels;
            ProcessData data{};
            data.processMode = mode;
            data.symbolicSampleSize = kSample32;
            data.numSamples = length;
            data.numOutputs = 1;
            data.outputs = &bus;
            data.inputEvents = &list;
            return observation && measured ? observation->process(*processor, data) : processor->process(data);
        };
        const auto reset = [&] {
            return processor->setProcessing(false) == kResultOk && processor->setProcessing(true) == kResultOk;
        };
        const bool matched = started && check(process, reset);
        const bool stopped = !started || processor->setProcessing(false) == kResultOk;
        const bool deactivated = component->setActive(false) == kResultOk;
        return matched && stopped && deactivated;
    }();
    const bool terminated = component->terminate() == kResultOk;
    return passed && terminated;
}

bool verify_tuning_discovery(IPluginFactory& factory) {
    PClassInfo info{};
    void* instance{};
    if (factory.getClassInfo(0, &info) != kResultOk ||
        factory.createInstance(info.cid, INLINE_UID_OF(IComponent), &instance) != kResultOk || !instance)
        return false;
    const IPtr<IComponent> component(static_cast<IComponent*>(instance), false);
    void* extension{};
    if (component->queryInterface(INLINE_UID_OF(INoteExpressionController), &extension) != kResultOk || !extension)
        return false;
    const IPtr<INoteExpressionController> expressions(static_cast<INoteExpressionController*>(extension), false);
    NoteExpressionTypeInfo tuning{};
    String128 text{};
    constexpr TChar down[] = u"-12", invalid[] = u"120.1";
    NoteExpressionValue value{};
    return expressions->getNoteExpressionCount(0, 0) == 1 &&
           expressions->getNoteExpressionCount(0, 15) == 1 &&
           expressions->getNoteExpressionCount(1, 0) == 0 &&
           expressions->getNoteExpressionCount(0, 16) == 0 &&
           expressions->getNoteExpressionInfo(0, 15, 0, tuning) == kResultOk &&
           tuning.typeId == kTuningTypeID && tuning.valueDesc.defaultValue == .5 &&
           tuning.valueDesc.minimum == 0 && tuning.valueDesc.maximum == 1 &&
           tuning.flags == NoteExpressionTypeInfo::kIsBipolar &&
           expressions->getNoteExpressionStringByValue(0, 15, kTuningTypeID, .55, text) == kResultOk &&
           text[0] == '1' && text[1] == '2' && text[2] == 0 &&
           expressions->getNoteExpressionValueByString(0, 15, kTuningTypeID, down, value) == kResultOk &&
           std::abs(value - .45) < 1e-12 &&
           expressions->getNoteExpressionValueByString(0, 15, kTuningTypeID, invalid, value) == kInvalidArgument &&
           std::abs(value - .45) < 1e-12;
}

bool verify_module(IPluginFactory& factory, double rate, int partition, int32 mode,
                   ProcessObservation* observation) {
    return with_prepared_module(factory, rate, partition, mode, observation, [&](auto process, auto reset) {
        const auto process_block = [&](float** channels, int length, const Event* input, std::size_t count) {
            return process(channels, length, input, count) == kResultOk;
        };
        const auto render = [&] {
            return verify(rate, partition, process_block, mode == kRealtime) &&
                   reset() && verify_tuning(rate, partition, process_block);
        };
        bool matched = render();
        if (!observation && mode == kOffline && matched) {
            matched = verify_transport_restart(partition, process_block, reset);
        }
        if (observation) {
            for (unsigned repeat = 0; repeat < 32 && matched; ++repeat) {
                matched = reset() && render();
            }
        }
        const auto rejected = note(0, -1, true, .5f);
        float left = .25f, right = -.25f;
        float* channels[]{&left, &right};
        return matched && process(channels, 1, &rejected, 1) == kResultFalse && left == .25f && right == -.25f;
    });
}

bool verify_prepared_instance_switch(IPluginFactory& factory, int32 mode,
                                     ProcessObservation* observation = nullptr) {
    constexpr int partition = 257, boundary = 4000, end = 7300;
    const auto source = score_events();
    using Inbox = TransportEventInbox<Event, 1>;
    constexpr TransportStamp previous{1, 1}, current{1, 2};
    auto early_release = source[3];
    early_release.sampleOffset = boundary;
    const Inbox::Entry captured{previous, early_release};
    const auto as_renderer = [](auto process) {
        return [process](float** channels, int length, const Event* events, std::size_t count) {
            return process(channels, length, events, count) == kResultOk;
        };
    };
    return with_prepared_module(factory, 48000, partition, mode, observation, [&](auto live, auto reset_live) {
        return with_prepared_module(factory, 48000, partition, mode, observation, [&](auto standby, auto reset) {
            const auto render_live = as_renderer(live);
            const auto render_standby = as_renderer(standby);
            std::vector<float> discarded_left(boundary), discarded_right(boundary);
            if (!render_range(source, render_standby, 113, 0, discarded_left, discarded_right)) return false;
            std::vector<float> reference_left(end), reference_right(end);
            if (!render_range(source, render_live, partition, 0, reference_left, reference_right)) return false;

            std::vector<float> audible_left(boundary), audible_right(boundary);
            if (!reset_live() ||
                !render_range(source, render_live, partition, 0, audible_left, audible_right)) return false;
            Inbox inbox;
            Inbox::Entry delayed{};
            if (!inbox.try_push(captured) || !inbox.try_pop(delayed)) return false;
            std::array<Event, 3> output{};
            std::size_t count = 0;
            std::vector<float> suffix_left(end - boundary), suffix_right(end - boundary);
            if (append_transport_event(current, delayed.stamp, delayed.event, output, count) !=
                    TransportEventAdmission::stale_generation || count != 0 ||
                !render_range(std::array{source[3], source[4]}, render_standby, partition, boundary,
                              suffix_left, suffix_right)) return false;
            if (!std::equal(audible_left.begin(), audible_left.end(), reference_left.begin()) ||
                !std::equal(audible_right.begin(), audible_right.end(), reference_right.begin()) ||
                !std::equal(suffix_left.begin(), suffix_left.end(), reference_left.begin() + boundary) ||
                !std::equal(suffix_right.begin(), suffix_right.end(), reference_right.begin() + boundary)) return false;

            // The control discards provenance after delivery but uses the same rebuilt instrument state.
            if (!reset() || !render_range(source, render_standby, 113, 0, discarded_left, discarded_right) ||
                append_transport_event(current, current, delayed.event, output, count) !=
                    TransportEventAdmission::accepted) return false;
            output[1] = source[3];
            output[2] = source[4];
            std::vector<float> left(partition), right(partition);
            return render_range(output, render_standby, partition, boundary, left, right) &&
                   !std::equal(left.begin(), left.end(), reference_left.begin() + boundary) &&
                   !std::equal(right.begin(), right.end(), reference_right.begin() + boundary);
        });
    });
}

bool verify_ready_seek_handoff(IPluginFactory& factory, unsigned rate, int partition, ProcessObservation* observation) {
    using portable_dsp_example::SeekAdmission;
    using portable_dsp_example::SeekRequest;
    using portable_dsp_example::SeekTarget;
    using portable_dsp_example::TransportPlayback;
    using portable_dsp_example::adopt_seek;
    using portable_dsp_example::SeekDisposition;
    using portable_dsp_example::SeekHandoff;

    SeekHandoff boundary_slots(2);
    TransportPlayback boundary_playback{{1, 1}, 200, 1, rate};
    const SeekRequest early{{1, 2}, 1000}, latest{{1, 3}, 1500};
    SeekDisposition receipt{};
    if (!boundary_slots.publish({early, 2, rate}) ||
        boundary_slots.consume(boundary_playback, early, SeekHandoff::Boundary::waiting) != SeekAdmission::not_ready ||
        boundary_slots.reclaim(receipt) || boundary_playback.processor_slot != 1 ||
        boundary_slots.consume(boundary_playback, latest, SeekHandoff::Boundary::waiting) != SeekAdmission::stale ||
        !boundary_slots.reclaim(receipt) || receipt.returned_slot != 2 ||
        !boundary_slots.publish({latest, 2, rate}) ||
        boundary_slots.consume(boundary_playback, latest, SeekHandoff::Boundary::missed) != SeekAdmission::missed_boundary ||
        !boundary_slots.reclaim(receipt) || receipt.returned_slot != 2 ||
        boundary_playback.next_frame != 200 || boundary_playback.stamp.generation != 1 ||
        !boundary_slots.publish({latest, 2, rate}) ||
        boundary_slots.consume(boundary_playback, latest, SeekHandoff::Boundary::waiting) != SeekAdmission::not_ready ||
        boundary_slots.reclaim(receipt) ||
        boundary_slots.consume(boundary_playback, latest) != SeekAdmission::accepted ||
        !boundary_slots.reclaim(receipt) || receipt.returned_slot != 1 ||
        boundary_playback.next_frame != 1500 || boundary_playback.processor_slot != 2) return false;

    const auto at_rate = [=](int frame) { return static_cast<int>((frame * static_cast<int64>(rate) + 24000) / 48000); };
    const int from = at_rate(3000), target = at_rate(4000), end = at_rate(8000);
    const auto matches = [](const std::vector<float>& rendered, const std::vector<float>& reference, std::size_t offset) {
        return std::memcmp(rendered.data(), reference.data() + offset, rendered.size() * sizeof(float)) == 0;
    };
    auto source = score_events();
    for (auto& event : source) event.sampleOffset = at_rate(event.sampleOffset);
    constexpr TransportStamp active_stamp{1, 1}, requested_stamp{1, 3};
    const SeekRequest request{requested_stamp, static_cast<std::uint64_t>(target)};
    const SeekTarget prepared{request, 2, rate};

    return with_prepared_module(factory, rate, partition, kRealtime, observation, [&](auto live, auto reset_live) {
        return with_prepared_module(factory, rate, partition, kRealtime, observation, [&](auto standby, auto) {
            const auto render_live = [&](float** output, int size, const Event* events, std::size_t count) {
                return live(output, size, events, count) == kResultOk;
            };
            const auto render_standby = [&](float** output, int size, const Event* events, std::size_t count) {
                return standby(output, size, events, count) == kResultOk;
            };
            std::vector<float> reference_left(end), reference_right(end);
            if (!render_range(source, render_live, partition, 0, reference_left, reference_right) || !reset_live())
                return false;
            std::vector<float> lead_left(from), lead_right(from);
            if (!render_range(source, render_live, partition, 0, lead_left, lead_right)) return false;

            TransportPlayback active{active_stamp, static_cast<std::uint64_t>(from), 1, rate};
            const auto render_selected = [&](float** channels, int size, const Event* events, std::size_t count) {
                if (active.processor_slot == 1) return render_live(channels, size, events, count);
                return active.processor_slot == 2 && render_standby(channels, size, events, count);
            };
            TransportEventInbox<SeekTarget, 1> ready_queue;
            using Entry = TransportEventInbox<SeekTarget, 1>::Entry;
            const auto boundary = [&](SeekRequest requested) {
                constexpr unsigned registered_standby = 2;
                const auto status = adopt_seek(active, requested, registered_standby, nullptr);
                if (status != SeekAdmission::not_ready) return status;
                Entry offer{};
                return adopt_seek(active, requested, registered_standby, ready_queue.try_pop(offer) ? &offer.event : nullptr);
            };
            const auto publish = [&](SeekTarget offer) { return ready_queue.try_push({offer.seek.stamp, offer}); };
            constexpr int refusal_frames = 64;
            std::vector<float> left(refusal_frames), right(refusal_frames);
            const auto still_playing = [&](SeekAdmission admission, SeekAdmission expected, std::uint64_t before) {
                if (admission != expected || !portable_dsp_example::same_transport(active.stamp, active_stamp)
                        || active.processor_slot != 1 || active.next_frame != before || active.sample_rate != rate)
                    return false;
                if (!render_range(source, render_selected, refusal_frames, static_cast<int>(before), left, right)
                        || !matches(left, reference_left, before) || !matches(right, reference_right, before))
                    return false;
                active.next_frame += refusal_frames;
                return true;
            };
            if (!still_playing(boundary(request), SeekAdmission::not_ready, from)) return false;

            auto stale = prepared, future = prepared, wrong_route = prepared, wrong_frame = prepared;
            auto wrong_clock = prepared, current_slot = prepared, unknown_slot = prepared;
            stale.seek.stamp.generation = 2;
            future.seek.stamp.generation = 4;
            wrong_route.seek.stamp.route = 2;
            ++wrong_frame.seek.project_frame;
            wrong_clock.sample_rate = rate == 48000 ? 44100 : 48000;
            current_slot.processor_slot = 1;
            unknown_slot.processor_slot = 3;
            const std::array cases{
                std::pair{stale, SeekAdmission::stale}, std::pair{future, SeekAdmission::future},
                std::pair{wrong_route, SeekAdmission::wrong_route}, std::pair{wrong_frame, SeekAdmission::wrong_frame},
                std::pair{wrong_clock, SeekAdmission::incompatible_processor},
                std::pair{current_slot, SeekAdmission::incompatible_processor},
                std::pair{unknown_slot, SeekAdmission::incompatible_processor},
            };
            for (const auto& [offer, expected] : cases) {
                const auto before = active.next_frame;
                if (!publish(offer) || !still_playing(boundary(request), expected, before)) return false;
            }

            // Prepare the standby from the same score off the active render path.
            std::vector<float> discard_left(target), discard_right(target);
            const SeekRequest superseded{{requested_stamp.route, active_stamp.generation}, request.project_frame};
            const SeekRequest unrelated{{2, requested_stamp.generation}, request.project_frame};
            if (!render_range(source, render_standby, 113, 0, discard_left, discard_right)
                    || !publish(prepared) || boundary(superseded) != SeekAdmission::stale
                    || boundary(unrelated) != SeekAdmission::wrong_route
                    || boundary(request) != SeekAdmission::accepted
                    || active.processor_slot != 2 || active.next_frame != request.project_frame
                    || !portable_dsp_example::same_transport(active.stamp, requested_stamp)
                    || boundary(request) != SeekAdmission::stale) return false;

            // Deliver a queued old-generation Note Off at the new origin.
            TransportEventInbox<Event, 1> pending;
            auto release = source[3];
            release.sampleOffset = target;
            TransportEventInbox<Event, 1>::Entry delayed{};
            std::array<Event, 2> admitted{};
            std::size_t count = 0;
            if (!pending.try_push({active_stamp, release}) || !pending.try_pop(delayed)
                    || append_transport_event(active.stamp, delayed.stamp, delayed.event, admitted, count) !=
                       TransportEventAdmission::stale_generation || count != 0
                    || append_transport_event(active.stamp, requested_stamp, source[3], admitted, count) !=
                       TransportEventAdmission::accepted
                    || append_transport_event(active.stamp, requested_stamp, source[4], admitted, count) !=
                       TransportEventAdmission::accepted) return false;
            std::vector<float> suffix_left(end - target), suffix_right(end - target);
            return render_range(admitted, render_selected, partition, static_cast<int>(active.next_frame),
                                suffix_left, suffix_right)
                && matches(suffix_left, reference_left, target)
                && matches(suffix_right, reference_right, target);
        });
    });
}

// Gates control the test schedule. The audio-side offer, receipt and render
// functions execute outside these waits.
class SeekTestStages {
public:
    void advance(unsigned value) {
        {
            const std::lock_guard<std::mutex> guard(mutex_);
            value_ = value;
        }
        changed_.notify_all();
    }

    bool await(unsigned target) {
        std::unique_lock<std::mutex> guard(mutex_);
        return changed_.wait_for(guard, std::chrono::seconds(3), [&] { return value_ >= target; });
    }

private:
    std::mutex mutex_;
    std::condition_variable changed_;
    unsigned value_{};
};

bool verify_threaded_seek_handoff(IPluginFactory& factory, unsigned rate, int partition, ProcessObservation* observation) {
    using portable_dsp_example::SeekAdmission;
    using portable_dsp_example::SeekDisposition;
    using portable_dsp_example::SeekHandoff;
    using portable_dsp_example::SeekRequest;
    using portable_dsp_example::SeekTarget;
    using portable_dsp_example::TransportPlayback;

    const auto at_rate = [=](int frame) { return static_cast<int>((frame * static_cast<int64>(rate) + 24000) / 48000); };
    const int from = at_rate(2900), forward = at_rate(4000), backward = at_rate(3100), end = at_rate(8000);
    constexpr int block_frames = 128;
    auto source = score_events();
    for (auto& event : source) event.sampleOffset = at_rate(event.sampleOffset);
    const SeekRequest outdated{{1, 2}, static_cast<std::uint64_t>(forward)};
    const SeekRequest request{{1, 3}, static_cast<std::uint64_t>(forward)};
    const SeekRequest return_request{{1, 4}, static_cast<std::uint64_t>(backward)};
    const auto audio_thread = GetCurrentThreadId();

    return with_prepared_module(factory, rate, partition, kRealtime, observation, [&](auto slot1, auto reset1) {
        return with_prepared_module(factory, rate, partition, kRealtime, observation, [&](auto slot2, auto reset2) {
            const auto render = [](auto process, bool measure) {
                return [=](float** channels, int size, const Event* events, std::size_t count) {
                    return process(channels, size, events, count, measure) == kResultOk;
                };
            };
            std::vector<float> reference_left(end), reference_right(end);
            if (!render_range(source, render(slot1, false), partition, 0, reference_left, reference_right) || !reset1())
                return false;
            std::vector<float> initial_left(from), initial_right(from);
            if (!render_range(source, render(slot1, true), partition, 0, initial_left, initial_right)) return false;

            SeekHandoff handoff(2);
            SeekTestStages stages;
            auto worker = std::async(std::launch::async, [&] {
                if (GetCurrentThreadId() == audio_thread || handoff.writable_slot() != 2) return false;
                const auto prime = [&](auto process, int first, int last) {
                    std::vector<float> left(last - first), right(last - first);
                    return render_range(source, render(process, false), 113, first, left, right);
                };
                const int half = forward / 2;
                if (!prime(slot2, 0, half)) return false;
                stages.advance(1);
                if (!stages.await(2) || !prime(slot2, half, forward) || !handoff.publish({outdated, 2, rate}))
                    return false;
                stages.advance(3);
                SeekDisposition receipt{};
                const auto reclaim = [&](SeekRequest offered, SeekAdmission expected, unsigned returned_slot) {
                    // Even after consumption, a slot remains unavailable to the worker until the receipt is read.
                    return handoff.writable_slot() == 0 && !handoff.publish({offered, returned_slot, rate})
                           && handoff.reclaim(receipt) && receipt.result == expected
                           && portable_dsp_example::same_transport(receipt.offered.stamp, offered.stamp)
                           && receipt.offered.project_frame == offered.project_frame
                           && receipt.returned_slot == returned_slot && handoff.writable_slot() == returned_slot;
                };
                if (!stages.await(4) || !reclaim(outdated, SeekAdmission::stale, 2) || !reset2()
                        || !prime(slot2, 0, forward) || !handoff.publish({request, 2, rate})) return false;
                stages.advance(5);
                if (!stages.await(6) || !reclaim(request, SeekAdmission::accepted, 1) || !reset1()
                        || !prime(slot1, 0, backward / 2)) return false;
                stages.advance(7);
                if (!stages.await(8) || !prime(slot1, backward / 2, backward)
                        || !handoff.publish({return_request, 1, rate})) return false;
                stages.advance(9);
                return stages.await(10) && reclaim(return_request, SeekAdmission::accepted, 2);
            });

            TransportPlayback active{{1, 1}, static_cast<std::uint64_t>(from), 1, rate};
            const auto verify_block = [&](int count) {
                const auto start = static_cast<int>(active.next_frame);
                std::vector<float> left(count), right(count);
                const bool played = active.processor_slot == 1
                    ? render_range(source, render(slot1, true), partition, start, left, right)
                    : active.processor_slot == 2 && render_range(source, render(slot2, true), partition, start, left, right);
                active.next_frame += count;
                return played
                    && std::memcmp(left.data(), reference_left.data() + start, count * sizeof(float)) == 0
                    && std::memcmp(right.data(), reference_right.data() + start, count * sizeof(float)) == 0;
            };
            if (!stages.await(1) || handoff.consume(active, request) != SeekAdmission::not_ready
                    || active.processor_slot != 1 || active.next_frame != static_cast<unsigned>(from)
                    || !verify_block(block_frames)) return false;
            stages.advance(2);
            if (!stages.await(3) || handoff.consume(active, request) != SeekAdmission::stale
                    || active.processor_slot != 1 || active.next_frame != static_cast<unsigned>(from + block_frames)
                    || !verify_block(block_frames)) return false;
            stages.advance(4);
            if (!stages.await(5) || handoff.consume(active, request) != SeekAdmission::accepted
                    || active.processor_slot != 2 || active.next_frame != request.project_frame
                    || !verify_block(block_frames)) return false;
            stages.advance(6);
            if (!stages.await(7) || handoff.consume(active, return_request) != SeekAdmission::not_ready
                    || active.processor_slot != 2 || active.next_frame != request.project_frame + block_frames
                    || !verify_block(block_frames)) return false;
            stages.advance(8);
            if (!stages.await(9) || handoff.consume(active, return_request) != SeekAdmission::accepted
                    || active.processor_slot != 1 || active.next_frame != return_request.project_frame
                    || !verify_block(end - backward)) return false;
            stages.advance(10);
            return worker.get();
        });
    });
}

bool verify_pulse_module(IPluginFactory& factory, double rate, int partition, int channel) {
    return with_prepared_module(factory, rate, partition, kOffline, nullptr, [&](auto process, auto) {
        std::array<float, 16> audio[2]{};
        float* channels[]{audio[0].data(), audio[1].data()};
        auto events = std::array{note(0, -1, true, .5f), note(3, -1, true, .5f), note(7, -1, false)};
        events[1].noteOn.pitch = 60;
        if (process(channels, 16, events.data(), events.size()) != kResultOk) return false;
        std::array<float, 16> expected{};
        expected[0] = 69 / 128.0f;
        expected[3] = 60 / 128.0f;
        if (audio[channel] != expected || audio[1 - channel] != std::array<float, 16>{}) return false;
        const auto previous = audio[channel];
        events[0].sampleOffset = 16;
        return process(channels, 16, events.data(), 1) == kInvalidArgument && audio[channel] == previous &&
               process(channels, 16, nullptr, 0) == kResultOk && audio[channel] == std::array<float, 16>{};
    });
}

struct SelectorPoint { int32 offset; ParamValue value; };

struct SelectorAutomation final : IParameterChanges, IParamValueQueue {
    const SelectorPoint* points{};
    int32 point_count{};

    tresult PLUGIN_API queryInterface(const TUID, void** out) override {
        if (out) *out = nullptr;
        return kNoInterface;
    }
    uint32 PLUGIN_API addRef() override { return 1; }
    uint32 PLUGIN_API release() override { return 1; }
    int32 PLUGIN_API getParameterCount() override { return point_count ? 1 : 0; }
    IParamValueQueue* PLUGIN_API getParameterData(int32 index) override { return index == 0 ? this : nullptr; }
    IParamValueQueue* PLUGIN_API addParameterData(const ParamID&, int32&) override { return nullptr; }
    ParamID PLUGIN_API getParameterId() override { return 0; }
    int32 PLUGIN_API getPointCount() override { return point_count; }
    tresult PLUGIN_API getPoint(int32 index, int32& offset, ParamValue& value) override {
        if (index < 0 || index >= point_count) return kInvalidArgument;
        offset = points[index].offset;
        value = points[index].value;
        return kResultOk;
    }
    tresult PLUGIN_API addPoint(int32, ParamValue, int32&) override { return kNotImplemented; }
};

struct SelectorStateStream final : IBStream {
    std::array<unsigned char, 12> bytes{};
    int32 position{};

    tresult PLUGIN_API queryInterface(const TUID, void** out) override {
        if (out) *out = nullptr;
        return kNoInterface;
    }
    uint32 PLUGIN_API addRef() override { return 1; }
    uint32 PLUGIN_API release() override { return 1; }
    tresult PLUGIN_API read(void* data, int32 size, int32* count) override {
        if (!data || !count || size < 0 || size > static_cast<int32>(bytes.size()) - position) return kInvalidArgument;
        std::memcpy(data, bytes.data() + position, size);
        position += size;
        *count = size;
        return kResultOk;
    }
    tresult PLUGIN_API write(void* data, int32 size, int32* count) override {
        if (!data || !count || size < 0 || size > static_cast<int32>(bytes.size()) - position) return kInvalidArgument;
        std::memcpy(bytes.data() + position, data, size);
        position += size;
        *count = size;
        return kResultOk;
    }
    tresult PLUGIN_API seek(int64, int32, int64*) override { return kNotImplemented; }
    tresult PLUGIN_API tell(int64* result) override {
        if (!result) return kInvalidArgument;
        *result = position;
        return kResultOk;
    }
};

bool verify_source_selector(IPluginFactory& factory, ProcessObservation* observation) {
    PClassInfo info{};
    void* instance{};
    if (factory.countClasses() != 1 || factory.getClassInfo(0, &info) != kResultOk ||
        factory.createInstance(info.cid, INLINE_UID_OF(IComponent), &instance) != kResultOk || !instance) return false;
    const IPtr<IComponent> component(static_cast<IComponent*>(instance), false);
    void* audio{};
    if (component->queryInterface(INLINE_UID_OF(IAudioProcessor), &audio) != kResultOk || !audio) return false;
    const IPtr<IAudioProcessor> processor(static_cast<IAudioProcessor*>(audio), false);
    if (component->initialize(nullptr) != kResultOk) return false;
    const bool passed = [&] {
        BusInfo aux{};
        if (component->getBusCount(kAudio, kInput) != 2 || component->getBusCount(kAudio, kOutput) != 1 ||
            component->getBusInfo(kAudio, kInput, 1, aux) != kResultOk || aux.busType != kAux || aux.channelCount != 2)
            return false;
        SpeakerArrangement inputs[]{SpeakerArr::kStereo, SpeakerArr::kStereo}, output = SpeakerArr::kStereo;
        if (processor->setBusArrangements(inputs, 2, &output, 1) != kResultOk) return false;
        for (const auto rate : {44100.0, 48000.0}) {
            for (const auto mode : {kRealtime, kOffline}) {
                ProcessSetup setup{mode, kSample32, 257, rate};
                if (processor->setupProcessing(setup) != kResultOk || component->setActive(true) != kResultOk ||
                    processor->setProcessing(true) != kResultOk) return false;
                std::array<float, 257> main_left{}, main_right{}, other_left{}, other_right{}, left{}, right{};
                for (std::size_t index = 0; index < left.size(); ++index) {
                    main_left[index] = .25f + static_cast<float>(index) / 2048;
                    main_right[index] = -.125f;
                    other_left[index] = -.5f + static_cast<float>(index) / 4096;
                    other_right[index] = .75f;
                }
                float* main[]{main_left.data(), main_right.data()};
                float* other[]{other_left.data(), other_right.data()};
                float* selected[]{left.data(), right.data()};
                AudioBusBuffers audio_inputs[2]{}, audio_output{};
                audio_inputs[0].numChannels = audio_inputs[1].numChannels = audio_output.numChannels = 2;
                audio_inputs[0].channelBuffers32 = main;
                audio_inputs[1].channelBuffers32 = other;
                audio_output.channelBuffers32 = selected;
                SelectorAutomation events;
                ProcessData block{};
                block.processMode = mode;
                block.symbolicSampleSize = kSample32;
                block.numInputs = 2;
                block.numOutputs = 1;
                block.inputs = audio_inputs;
                block.outputs = &audio_output;
                block.inputParameterChanges = &events;
                const auto process = [&](int frames, const SelectorPoint* points, int count) {
                    events.points = points;
                    events.point_count = count;
                    block.numSamples = frames;
                    return observation && mode == kRealtime ? observation->process(*processor, block)
                                                             : processor->process(block);
                };
                const auto matches = [&](int frames, float* const* source) {
                    return std::equal(left.begin(), left.begin() + frames, source[0]) &&
                           std::equal(right.begin(), right.begin() + frames, source[1]);
                };
                for (unsigned cycle = 0; cycle < 32; ++cycle) {
                    const SelectorPoint immediate{0, 1}, deferred{6, 0};
                    if (process(257, &immediate, 1) != kResultOk || !matches(257, main) ||
                        process(13, &deferred, 1) != kResultOk || !matches(13, main) ||
                        process(257, nullptr, 0) != kResultOk || !matches(257, other)) return false;
                }
                const SelectorPoint invalid[]{{0, 1}, {13, 0}};
                const auto previous_left = left, previous_right = right;
                if (process(13, invalid, 2) != kInvalidArgument || left != previous_left || right != previous_right ||
                    process(13, nullptr, 0) != kResultOk || !matches(13, other)) return false;
                const SelectorPoint flush{0, 1};
                if (process(0, &flush, 1) != kResultOk || process(13, nullptr, 0) != kResultOk || !matches(13, main))
                    return false;
                const SelectorPoint select_missing{0, 0};
                const auto main_snapshot_left = left, main_snapshot_right = right;
                if (component->activateBus(kAudio, kInput, 1, false) != kResultOk ||
                    process(13, &select_missing, 1) != kInvalidArgument ||
                    left != main_snapshot_left || right != main_snapshot_right ||
                    process(13, nullptr, 0) != kResultOk || !matches(13, main) ||
                    component->activateBus(kAudio, kInput, 1, true) != kResultOk) return false;
                constexpr std::array<unsigned char, 12> main_state{'P', 'D', 'S', 'S', 1, 0, 0, 0, 0, 0, 0x80, 0x3f};
                SelectorStateStream saved;
                if (component->getState(&saved) != kResultOk || saved.bytes != main_state) return false;
                saved.bytes[10] = saved.bytes[11] = 0;
                saved.position = 0;
                if (component->setState(&saved) != kResultOk || process(13, nullptr, 0) != kResultOk ||
                    !matches(13, other)) return false;
                saved.bytes[4] = 2;
                saved.position = 0;
                if (component->setState(&saved) != kInvalidArgument || process(13, nullptr, 0) != kResultOk ||
                    !matches(13, other)) return false;
                processor->setProcessing(false);
                component->setActive(false);
            }
        }
        return true;
    }();
    component->terminate();
    return passed;
}

enum class SeekProbe { disabled, sequential, threaded };

bool verify_loaded_module(const char* path, bool observe, bool observe_switch, int pulse_channel = -1,
                          bool selector = false, SeekProbe seek = SeekProbe::disabled) {
    const auto module = LoadLibraryA(path);
    if (!module) return false;
    using Lifecycle = bool (*)();
    using GetFactory = IPluginFactory* (PLUGIN_API*)();
    const auto init = reinterpret_cast<Lifecycle>(GetProcAddress(module, "InitDll"));
    const auto exit = reinterpret_cast<Lifecycle>(GetProcAddress(module, "ExitDll"));
    const auto get_factory = reinterpret_cast<GetFactory>(GetProcAddress(module, "GetPluginFactory"));
    bool passed = false;
    if (init && exit && get_factory && init()) {
        {
            const IPtr<IPluginFactory> factory(get_factory(), false);
            ProcessObservation observation;
            if (factory && (!observe || observation.calibrate(*factory, std::filesystem::path(path).c_str()))) {
                auto* probe = observe ? &observation : nullptr;
                if (seek == SeekProbe::threaded) {
                    passed = verify_threaded_seek_handoff(*factory, 44100, 509, probe) &&
                             verify_threaded_seek_handoff(*factory, 48000, 257, probe);
                    if (observe) passed = observation.report("threaded-seek-inner-vst3-process") && passed;
                } else if (seek == SeekProbe::sequential) {
                    passed = verify_ready_seek_handoff(*factory, 44100, 509, probe) &&
                             verify_ready_seek_handoff(*factory, 48000, 257, probe);
                    if (observe) passed = observation.report("ready-seek-inner-vst3-process") && passed;
                } else if (selector) {
                    passed = verify_source_selector(*factory, probe);
                    if (observe) passed = observation.report("stereo-source-selector-realtime") && passed;
                } else if (pulse_channel >= 0) {
                    passed = verify_pulse_module(*factory, 48000, 257, pulse_channel) &&
                             verify_pulse_module(*factory, 44100, 509, pulse_channel);
                } else if (observe_switch) {
                    passed = verify_prepared_instance_switch(*factory, kRealtime, probe);
                    passed = observation.report("prepared-instance-switch-realtime") && passed;
                } else {
                    passed = verify_tuning_discovery(*factory) &&
                             verify_module(*factory, 48000, 257, kOffline, probe) &&
                             verify_module(*factory, 44100, 509, kRealtime, probe);
                    if (observe) passed = observation.report() && passed;
                    else passed = passed && verify_prepared_instance_switch(*factory, kOffline);
                }
            } else if (observe) {
                std::fputs("The VST3 allocation, free and synchronous read controls must be observed. "
                           "Build the host, module and Portable DSP with the shared dynamic Debug CRT.\n", stderr);
            }
        }
        passed = exit() && passed;
    }
    FreeLibrary(module);
    return passed;
}
#endif

bool verify_failure_preserves_block() {
    Instrument instrument, control;
    if (!instrument.prepare(48000, 64) || !control.prepare(48000, 64)) return false;
    std::array<float, 64> left{}, right{}, expected_left{}, expected_right{};
    float* output[]{left.data(), right.data()};
    float* expected[]{expected_left.data(), expected_right.data()};
    const auto on = note(0, 17, true, .5f);
    if (!instrument.process(output, left.size(), &on, 1) ||
        !control.process(expected, left.size(), &on, 1)) return false;
    auto unsupported = expression(.125);
    unsupported.sampleOffset = 16;
    unsupported.noteExpressionValue.typeId = kPanTypeID;
    const std::array bad{note(8, 23, true, .75f), unsupported};
    const auto before = left;
    const auto result = instrument.process(output, left.size(), bad.data(), bad.size());
    if (result.error != NoteError::unsupported_event || result.event_index != 1 || left != before || right != before)
        return false;
    auto excessive = unsupported;
    excessive.noteExpressionValue = {kTuningTypeID, 17, 1.0};
    const std::array invalid_tuning{bad[0], excessive};
    const auto tuning_result = instrument.process(output, left.size(), invalid_tuning.data(), invalid_tuning.size());
    if (tuning_result.error != NoteError::invalid_value || tuning_result.event_index != 1 ||
        left != before || right != before) return false;
    const auto missing = note(0, -1, false);
    if (instrument.process(output, left.size(), &missing, 1).error != NoteError::missing_note_id) return false;
    const auto unknown = note(0, 23, false);
    if (instrument.process(output, left.size(), &unknown, 1).error != NoteError::unknown_note_id ||
        left != before || right != before) return false;
    auto ambiguous_pressure = poly_pressure(.5f);
    ambiguous_pressure.sampleOffset = 16;
    ambiguous_pressure.polyPressure.noteId = -1;
    if (instrument.process(output, left.size(), &ambiguous_pressure, 1).error != NoteError::missing_note_id)
        return false;
    ambiguous_pressure.polyPressure.noteId = 17;
    ambiguous_pressure.polyPressure.channel = 1;
    if (instrument.process(output, left.size(), &ambiguous_pressure, 1).error != NoteError::invalid_address)
        return false;
    if (instrument.process(output, left.size(), &on, 1).error != NoteError::duplicate_note_id) return false;
    const auto off = note(0, 17, false);
    if (!instrument.process(output, left.size(), &off, 1) ||
        !control.process(expected, left.size(), &off, 1) || left != expected_left || right != expected_right)
        return false;
    if (instrument.process(output, left.size(), &on, 1).error != NoteError::duplicate_note_id) return false;
    instrument.reset();
    return instrument.process(output, left.size(), nullptr, 0) &&
           std::all_of(left.begin(), left.end(), [](float value) { return value == 0; }) && left == right;
}

bool verify_address_fallback() {
    constexpr int partition = 257;
    Instrument native, compatible;
    if (!native.prepare(48000, partition) || !compatible.prepare(48000, partition, true)) return false;
    auto addressed = score_events(true);
    addressed[1].noteOn.channel = addressed[4].noteOff.channel = 1;
    auto implicit = addressed;
    implicit[0].noteOn.noteId = implicit[1].noteOn.noteId = -1;
    implicit[2].polyPressure.noteId = -1;
    implicit[3].noteOff.noteId = implicit[4].noteOff.noteId = -1;
    const auto use = [](Instrument& instrument) {
        return [&instrument](float** output, int length, const Event* events, std::size_t count) {
            return static_cast<bool>(instrument.process(output, length, events, count));
        };
    };
    std::vector<float> native_left(frames), native_right(frames), left(frames), right(frames);
    if (!render_range(addressed, use(native), partition, 0, native_left, native_right) ||
        !render_range(implicit, use(compatible), partition, 0, left, right) ||
        left != native_left || right != native_right)
        return false;

    native.reset();
    compatible.reset();
    float* output[]{left.data(), right.data()};
    float* control[]{native_left.data(), native_right.data()};
    if (!compatible.process(output, partition, implicit.data(), 1) ||
        !native.process(control, partition, addressed.data(), 1)) return false;
    const auto before_left = left;
    const auto before_right = right;
    auto overlap = implicit[1];
    overlap.sampleOffset = 16;
    overlap.noteOn.channel = 0;
    auto pressure = implicit[2];
    pressure.sampleOffset = 8;
    const std::array rejected{pressure, overlap};
    const auto outcome = compatible.process(output, partition, rejected.data(), rejected.size());
    if (outcome.error != NoteError::ambiguous_note_address || outcome.event_index != 1 ||
        left != before_left || right != before_right) return false;
    return compatible.process(output, partition, nullptr, 0) &&
           native.process(control, partition, nullptr, 0) &&
           std::equal(left.begin(), left.begin() + partition, native_left.begin()) &&
           std::equal(right.begin(), right.begin() + partition, native_right.begin());
}
} // namespace

int main(int argc, char** argv) {
#ifdef _WIN32
    if (argc == 3 && (std::strcmp(argv[2], "--threaded-seek-handoff") == 0 ||
                     std::strcmp(argv[2], "--observe-threaded-seek-handoff") == 0)) {
        const bool observe = std::strcmp(argv[2], "--observe-threaded-seek-handoff") == 0;
        if (!verify_loaded_module(argv[1], observe, false, -1, false, SeekProbe::threaded)) {
            std::fputs("The threaded VST3 seek handoff failed the ownership or PCM comparison.\n", stderr);
            return 1;
        }
        std::puts("{\"scope\":\"threaded-seek-two-rate-reference-host\",\"sampleRatesHz\":[44100,48000],"
                  "\"preparationPendingKeptActivePcm\":true,\"staleOfferKeptActivePcm\":true,"
                  "\"acceptedSwitchesPerRate\":2,\"reusedSlotsOnlyAfterReceipt\":true,"
                  "\"exactStereoPcmAfterEachSwitch\":true}");
        return 0;
    }
    if (argc == 3 && (std::strcmp(argv[2], "--seek-handoff") == 0 ||
                     std::strcmp(argv[2], "--observe-seek-handoff") == 0)) {
        const bool observe = std::strcmp(argv[2], "--observe-seek-handoff") == 0;
        if (!verify_loaded_module(argv[1], observe, false, -1, false, SeekProbe::sequential)) {
            std::fputs("A ready VST3 seek or refusal failed the continuous playback comparison.\n", stderr);
            return 1;
        }
        using portable_dsp_example::SeekAdmission;
        using portable_dsp_example::seek_admission_code;
        std::printf("{\"scope\":\"ready-seek-two-rate-reference-host\",\"sampleRatesHz\":[44100,48000],"
                    "\"refusedAudioFramesPerRate\":512,\"seekFrames\":[3675,4000],"
                    "\"noDiscontinuityBeforeAcceptance\":true,\"exactStereoPcmAfterAcceptance\":true,"
                    "\"staleRequestPreservedPublishedTarget\":true,\"staleNoteOffDropped\":true,"
                    "\"refusalCodes\":[\"%s\",\"%s\",\"%s\",\"%s\",\"%s\",\"%s\"]}\n",
                    seek_admission_code(SeekAdmission::not_ready), seek_admission_code(SeekAdmission::wrong_route),
                    seek_admission_code(SeekAdmission::stale), seek_admission_code(SeekAdmission::future),
                    seek_admission_code(SeekAdmission::wrong_frame),
                    seek_admission_code(SeekAdmission::incompatible_processor));
        return 0;
    }
    if (argc == 3 && (std::strcmp(argv[2], "--source-selector") == 0 ||
                     std::strcmp(argv[2], "--observe-source-selector") == 0)) {
        const bool observe = std::strcmp(argv[2], "--observe-source-selector") == 0;
        if (!verify_loaded_module(argv[1], observe, false, -1, true)) {
            std::fputs("VST3 stereo source selection failed the independent host comparison.\n", stderr);
            return 1;
        }
        if (!observe)
            std::puts("VST3 source selector matched both stereo inputs at 44.1 and 48 kHz in offline and realtime modes.");
        return 0;
    }
    if (argc == 3 && (std::strcmp(argv[2], "--pulse-left") == 0 || std::strcmp(argv[2], "--pulse-right") == 0)) {
        const int channel = std::strcmp(argv[2], "--pulse-right") == 0 ? 1 : 0;
        if (!verify_loaded_module(argv[1], false, false, channel)) {
            std::fputs("Loaded VST3 pulse module failed the onset comparison.\n", stderr);
            return 1;
        }
        std::puts("Loaded pulse module matched onset and silence at 48 and 44.1 kHz.");
        return 0;
    }
    const bool observe_switch = argc == 3 && std::strcmp(argv[2], "--observe-prepared-switch") == 0;
    const bool observe = observe_switch || (argc == 3 && std::strcmp(argv[2], "--observe-process") == 0);
    if (argc == 2 || observe) {
        if (!verify_loaded_module(argv[1], observe, observe_switch)) {
            std::fputs("Loaded VST3 module failed the host comparison.\n", stderr);
            return 1;
        }
        if (!observe) {
            std::puts("Loaded VST3 module matched the reference PCM in offline and realtime process modes.");
            std::printf("{\"sampleRateHz\":48000,\"targetFrame\":4000,\"endFrameExclusive\":7300,\"noteId\":17,"
                      "\"diagnosticCode\":\"vst3-stale-transport-event\",\"admissionCode\":\"%s\",\"staleNoteOffDropped\":true,"
                      "\"staleExpressionDropped\":true,\"exactContinuousPcm\":true,"
                      "\"unfilteredNoteOffChangedPcm\":true,\"unfilteredExpressionChangedPcm\":true,"
                      "\"preparedInstanceSwitch\":{\"prefixBlockFrames\":113,\"activeBlockFrames\":257,"
                      "\"currentReleaseFrames\":[4800,7200],\"exactStereoPcm\":true,"
                      "\"unfilteredReleaseChangedBothChannels\":true}}\n",
                      portable_dsp_example::transport_admission_code(TransportEventAdmission::stale_generation));
        }
        return 0;
    }
#else
    (void)argv;
#endif
    if (argc != 1 || !verify_direct(48000, 257) || !verify_direct(48000, 509) ||
        !verify_direct(44100, 257) || !verify_direct(44100, 509) ||
        !verify_failure_preserves_block() || !verify_direct_transport_restart() || !verify_address_fallback()) {
        std::fputs("VST3 note event reference failed.\n", stderr);
        return 1;
    }
    std::puts("VST3 note IDs, scoped Volume and Tuning, release, reset and transactional rejection verified.");
}
