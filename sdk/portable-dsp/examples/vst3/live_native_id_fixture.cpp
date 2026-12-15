// SPDX-License-Identifier: MIT
// A CLAP host-clock fixture that sends explicit native note IDs to a loaded VST3 instrument.
#define NOMINMAX
#include <windows.h>

#include "input_events.hpp"
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
#include "device_process_observation.hpp"
#include "host_seek_handoff.hpp"
#include "live_seek_handoff.hpp"
#endif
#ifdef PORTABLE_DSP_VST3_SCORE_TUNING
#include "../common/score_tuning_state.hpp"
#endif
#include <clap/clap.h>
#include <pluginterfaces/vst/ivstaudioprocessor.h>
#include <pluginterfaces/vst/ivstprocesscontext.h>

#include <algorithm>
#include <array>
#include <atomic>
#include <cmath>
#include <cstring>
#include <filesystem>
#include <new>
#include <thread>
#include <type_traits>

namespace {
using namespace Steinberg;
using namespace Steinberg::Vst;
using portable_dsp_vst3::InputEvents;

constexpr double rate = 48000;
constexpr int32 note_a = 17, note_b = 23;
constexpr const char* features[]{CLAP_PLUGIN_FEATURE_INSTRUMENT, CLAP_PLUGIN_FEATURE_STEREO, nullptr};
constexpr clap_plugin_descriptor_t descriptor{
#if defined(PORTABLE_DSP_VST3_SCORE_TUNING)
    CLAP_VERSION, "org.ostf.test.vst3-score-tuning", "OSTF VST3 Score Tuning",
#elif defined(PORTABLE_DSP_VST3_LIVE_TUNING)
    CLAP_VERSION, "org.ostf.test.vst3-live-tuning", "OSTF VST3 Live Note Tuning",
#elif defined(PORTABLE_DSP_VST3_DEVICE_IDS)
    CLAP_VERSION, "org.ostf.test.vst3-device-native-ids", "OSTF VST3 Device Native IDs",
#else
    CLAP_VERSION, "org.ostf.test.vst3-live-native-ids", "OSTF VST3 Live Native IDs",
#endif
    "OSTF contributors", "", "", "", "0.1.0-dev", "Native note address conformance fixture", features,
};

#ifndef PORTABLE_DSP_VST3_SCORE_TUNING
Event note(int32 frame, int32 id, bool on, float velocity = 0) {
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

Event expression(int32 frame, NoteExpressionTypeID type, double value) {
    Event event{};
    event.type = Event::kNoteExpressionValueEvent;
    event.sampleOffset = frame;
    event.noteExpressionValue = {type, note_a, value};
    return event;
}

auto fixture_events() {
#ifdef PORTABLE_DSP_VST3_LIVE_TUNING
    return std::array{note(0, note_a, true, .5f), note(2400, note_b, true, .75f),
                      expression(3600, kTuningTypeID, .55), expression(4200, kTuningTypeID, .45),
                      expression(4600, kTuningTypeID, .5), note(4800, note_a, false), note(7200, note_b, false)};
#else
    auto events = std::array{note(0, note_a, true, .5f), note(2400, note_b, true, .75f),
                             expression(3600, kVolumeTypeID, .125), note(4800, note_a, false), note(7200, note_b, false)};
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
    // Keep the authored note schedule beyond the host's transport-start ramp.
    for (auto& event : events) event.sampleOffset += 12000;
#endif
    return events;
#endif
}
#endif

struct Instance {
    using Lifecycle = bool (*)();
    using Factory = IPluginFactory* (PLUGIN_API*)();

    ~Instance() {
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
        close_handoff();
        standby_processor = {};
        if (standby_initialized) standby_component->terminate();
        standby_component = {};
#endif
        if (processor) processor->release();
        if (initialized) component->terminate();
        if (component) component->release();
        if (exit_module) exit_module();
        if (module) FreeLibrary(module);
    }

    bool open() {
        std::array<wchar_t, 32768> path{};
        const auto size = GetEnvironmentVariableW(L"OSTF_VST3_REFERENCE_MODULE", path.data(),
                                                   static_cast<DWORD>(path.size()));
        if (!size || size >= path.size() || !std::filesystem::path(path.data()).is_absolute()) return false;
        module = LoadLibraryExW(path.data(), nullptr, LOAD_LIBRARY_SEARCH_DLL_LOAD_DIR | LOAD_LIBRARY_SEARCH_DEFAULT_DIRS);
        if (!module) return false;
        const auto init = reinterpret_cast<Lifecycle>(GetProcAddress(module, "InitDll"));
        const auto exit = reinterpret_cast<Lifecycle>(GetProcAddress(module, "ExitDll"));
        const auto factory = reinterpret_cast<Factory>(GetProcAddress(module, "GetPluginFactory"));
        if (!init || !exit || !factory || !init()) return false;
        exit_module = exit;
        const IPtr<IPluginFactory> source(factory(), false);
        PClassInfo info{};
        void* created{};
        if (!source || source->countClasses() != 1 || source->getClassInfo(0, &info) != kResultOk ||
            source->createInstance(info.cid, INLINE_UID_OF(IComponent), &created) != kResultOk || !created)
            return false;
        component = static_cast<IComponent*>(created);
        initialized = component->initialize(nullptr) == kResultOk;
        void* audio{};
        if (!initialized || component->queryInterface(INLINE_UID_OF(IAudioProcessor), &audio) != kResultOk || !audio)
            return false;
        processor = static_cast<IAudioProcessor*>(audio);
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
        const auto* enable_handoff = std::getenv("OSTF_VST3_DEVICE_LIVE_HANDOFF");
        const auto* enable_host_seek = std::getenv("OSTF_VST3_DEVICE_HOST_SEEK");
        host_seek_enabled = enable_host_seek && std::strcmp(enable_host_seek, "1") == 0;
        if (host_seek_enabled || (enable_handoff && std::strcmp(enable_handoff, "1") == 0)) {
            void* standby{};
            if (source->createInstance(info.cid, INLINE_UID_OF(IComponent), &standby) != kResultOk || !standby)
                return false;
            standby_component = IPtr<IComponent>(static_cast<IComponent*>(standby), false);
            standby_initialized = standby_component->initialize(nullptr) == kResultOk;
            void* native_audio{};
            if (!standby_initialized ||
                standby_component->queryInterface(INLINE_UID_OF(IAudioProcessor), &native_audio) != kResultOk || !native_audio)
                return false;
            standby_processor = IPtr<IAudioProcessor>(static_cast<IAudioProcessor*>(native_audio), false);
        }
        observation.configure(path.data(), [&] {
            void* control{};
            if (source->createInstance(info.cid, INLINE_UID_OF(IComponent), &control) != kResultOk || !control)
                return false;
            static_cast<IComponent*>(control)->release();
            return true;
        });
#endif
        return true;
    }

    bool prepare(double sample_rate, uint32_t max_frames) {
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
        if ((sample_rate != 44100 && sample_rate != rate) || !max_frames || max_frames > 8192) return false;
        events = fixture_events();
        for (auto& event : events) {
            // Convert the authored absolute 48 kHz position once, rounding to the nearest frame.
            event.sampleOffset = static_cast<int32>(
                (static_cast<std::int64_t>(event.sampleOffset) * static_cast<std::int64_t>(sample_rate) + 24000) / 48000);
        }
#else
        if (sample_rate != rate || !max_frames || max_frames > 8192) return false;
#endif
        if (!activate_receiver(*component, *processor, sample_rate, max_frames)) return false;
        clock_rate = sample_rate;
        end_of_previous_block = 0;
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
        prepared_until = 0;
        if (standby_processor) {
            if (!activate_receiver(*standby_component, *standby_processor, sample_rate, max_frames)) {
                component->setActive(false);
                return false;
            }
            standby_active = true;
            const auto prepare_standby = [this, max_frames](unsigned slot, std::uint64_t target) {
                std::uint64_t prepared{};
                return prepare_slot(slot, target, max_frames, [](std::uint64_t) { return false; }, prepared);
            };
            if (host_seek_enabled) {
                host_seek = std::make_unique<portable_dsp_vst3::HostSeekHandoff>(static_cast<unsigned>(sample_rate));
                if (!host_seek->start([this, max_frames](unsigned slot, std::uint64_t target, auto cancel, std::uint64_t& prepared) {
                    return prepare_slot(slot, target, max_frames, cancel, prepared);
                })) {
                    host_seek.reset();
                    standby_component->setActive(false);
                    component->setActive(false);
                    standby_active = false;
                    return false;
                }
            } else {
                live_handoff = std::make_unique<portable_dsp_vst3::LiveSeekHandoff>(static_cast<unsigned>(sample_rate));
                live_handoff->start(prepare_standby);
            }
            return true;
        }
        const auto* seek = std::getenv("OSTF_VST3_DEVICE_PREPARED_SEEK");
        if (seek && std::strcmp(seek, "1") == 0) {
            if (processor->setProcessing(true) != kResultOk) return false;
            // The reference starts 83 1/3 ms into the audition. Advance the instrument
            // during activation, using fixed scratch and never publishing preroll audio.
            const auto target = static_cast<long long>((16000 * static_cast<std::int64_t>(sample_rate) + 24000) / 48000);
            std::array<float, 128> scratch_left{}, scratch_right{};
            float* scratch[]{scratch_left.data(), scratch_right.data()};
            const auto limit = static_cast<long long>(std::min<std::size_t>(max_frames, scratch_left.size()));
            for (long long frame = 0; frame < target;) {
                const auto size = static_cast<int32>(std::min(limit, target - frame));
                if (render(scratch, frame, size, false) != kResultOk) {
                    processor->setProcessing(false);
                    return false;
                }
                frame += size;
            }
            prepared_until = target;
        }
#endif
        return true;
    }

    static bool activate_receiver(IComponent& receiver, IAudioProcessor& audio, double sample_rate, uint32_t max_frames) {
        ProcessSetup setup{kRealtime, kSample32, static_cast<int32>(max_frames), sample_rate};
        SpeakerArrangement stereo = SpeakerArr::kStereo;
        return receiver.activateBus(kEvent, kInput, 0, true) == kResultOk
            && receiver.activateBus(kAudio, kOutput, 0, true) == kResultOk
            && audio.setBusArrangements(nullptr, 0, &stereo, 1) == kResultOk
            && audio.setupProcessing(setup) == kResultOk && receiver.setActive(true) == kResultOk;
    }

    clap_process_status process(const clap_process_t& block) {
        if (block.audio_outputs_count != 1 || !block.audio_outputs) return CLAP_PROCESS_ERROR;
        auto& output = block.audio_outputs[0];
        if (output.channel_count != 2 || !output.data32 || !output.data32[0] || !output.data32[1])
            return CLAP_PROCESS_ERROR;
        output.constant_mask = 0;
        const auto* time = block.transport;
        if (!time || !(time->flags & CLAP_TRANSPORT_IS_PLAYING)) {
            for (unsigned channel = 0; channel < 2; ++channel)
                std::fill_n(output.data32[channel], block.frames_count, 0.0f);
            if (end_of_previous_block && !restart()) return CLAP_PROCESS_ERROR;
            return CLAP_PROCESS_CONTINUE;
        }
        if (!(time->flags & CLAP_TRANSPORT_HAS_SECONDS_TIMELINE) || time->song_pos_seconds < 0)
            return CLAP_PROCESS_ERROR;
        const auto start = std::llround(time->song_pos_seconds * (clock_rate / CLAP_SECTIME_FACTOR));
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
        if (host_seek) {
            if (!block.frames_count) return CLAP_PROCESS_CONTINUE;
            const auto& next = host_seek->begin_block(start, block.frames_count, start != end_of_previous_block);
            end_of_previous_block = start + block.frames_count;
            auto& active = next.processor_slot == 1 ? *processor : *standby_processor;
            const auto result = render(output.data32, next.next_frame, static_cast<int32>(block.frames_count), true, &active);
            host_seek->end_block(block.frames_count);
            return result == kResultOk ? CLAP_PROCESS_CONTINUE : CLAP_PROCESS_ERROR;
        }
        if (prepared_until) {
            if (start != prepared_until) return CLAP_PROCESS_ERROR;
            end_of_previous_block = prepared_until;
            prepared_until = 0;
        }
#endif
        if (start != end_of_previous_block) return CLAP_PROCESS_ERROR;
#ifdef PORTABLE_DSP_VST3_SCORE_TUNING
        if (start == 0 && !begin_score()) return CLAP_PROCESS_ERROR;
#endif
        end_of_previous_block = start + block.frames_count;
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
        if (live_handoff) {
            const auto& next = live_handoff->begin_block(static_cast<std::uint64_t>(start));
            auto& active = next.processor_slot == 1 ? *processor : *standby_processor;
            const auto result = render(output.data32, next.next_frame, static_cast<int32>(block.frames_count), true, &active);
            live_handoff->end_block(block.frames_count);
            return result == kResultOk ? CLAP_PROCESS_CONTINUE : CLAP_PROCESS_ERROR;
        }
#endif
        const auto result = render(output.data32, start, static_cast<int32>(block.frames_count), true);
        return result == kResultOk ? CLAP_PROCESS_CONTINUE : CLAP_PROCESS_ERROR;
    }

    tresult render(float** channels, long long start, int32 frames, bool observe, IAudioProcessor* selected = nullptr) {
        auto& audio = selected ? *selected : *processor;
        std::remove_cv_t<decltype(events)> local{};
        int32 count = 0;
        for (std::size_t i = 0; i < event_count(); ++i) {
            auto event = events[i];
            if (event.sampleOffset < start || event.sampleOffset >= start + frames) continue;
            event.sampleOffset -= static_cast<int32>(start);
            local[count++] = event;
        }
        AudioBusBuffers bus{};
        bus.numChannels = 2;
        bus.channelBuffers32 = channels;
        InputEvents list(local.data(), count);
        ProcessContext context{};
        context.state = ProcessContext::kPlaying;
        context.sampleRate = clock_rate;
        context.projectTimeSamples = start;
        ProcessData data{};
        data.processMode = kRealtime;
        data.symbolicSampleSize = kSample32;
        data.numSamples = frames;
        data.numOutputs = 1;
        data.outputs = &bus;
        data.inputEvents = &list;
        data.processContext = &context;
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
        if (observe) return observation.process(audio, data);
#else
        (void)observe;
#endif
        return audio.process(data);
    }

    bool restart() {
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
        if (live_handoff || host_seek) return true;
        if (prepared_until && !end_of_previous_block) return true;
#endif
        const auto reset = [&] {
            end_of_previous_block = 0;
            const bool resume = processing;
            if (!stop()) return false;
            return !resume || start();
        };
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
        return observation.restart(end_of_previous_block, reset);
#else
        return reset();
#endif
    }

    bool start() {
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
        if (live_handoff && end_of_previous_block) return false;
        if (host_seek && end_of_previous_block) {
            processing = true;
            return true;
        }
        if (prepared_until) {
            processing = true;
            return true;
        }
#endif
        processing = processor->setProcessing(true) == kResultOk;
        return processing;
    }

    bool stop() {
        processing = false;
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
        if (live_handoff || host_seek) return true;
        if (prepared_until) return true;
#endif
        return processor->setProcessing(false) == kResultOk;
    }

    void deactivate() {
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
        close_handoff();
#endif
        component->setActive(false);
    }

#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
    template<class Cancel>
    bool prepare_slot(unsigned slot, std::uint64_t target, uint32_t max_frames, Cancel cancel, std::uint64_t& prepared) {
        if (cancel(0)) return true;
        auto& audio = slot == 1 ? *processor : *standby_processor;
        if (audio.setProcessing(false) != kResultOk || audio.setProcessing(true) != kResultOk) return false;
        std::array<float, 128> left{}, right{};
        float* scratch[]{left.data(), right.data()};
        const auto limit = std::min<std::uint64_t>(max_frames, left.size());
        while (prepared < target) {
            if (cancel(prepared)) return true;
            const auto size = static_cast<int32>(std::min(limit, target - prepared));
            if (render(scratch, prepared, size, false, &audio) != kResultOk) return false;
            prepared += size;
        }
        return true;
    }

    void close_handoff() noexcept {
        if (live_handoff || host_seek) {
            live_handoff.reset();
            host_seek.reset();
            processor->setProcessing(false);
        }
        if (standby_active) {
            standby_processor->setProcessing(false);
            standby_component->setActive(false);
            standby_active = false;
        }
    }
#endif

    std::size_t event_count() const noexcept {
#ifdef PORTABLE_DSP_VST3_SCORE_TUNING
        return playing_count;
#else
        return events.size();
#endif
    }

#ifdef PORTABLE_DSP_VST3_SCORE_TUNING
    bool load(const clap_istream_t* stream) noexcept {
        portable_dsp_example::ScoreTuningState candidate{};
        decltype(events) prepared{};
        if (!candidate.load(stream)) return false;
        for (uint32_t i = 0; i < candidate.count; ++i) {
            const auto& record = candidate.records[i];
            auto& event = prepared[i];
            event.sampleOffset = static_cast<int32>(record.frame);
            switch (record.kind) {
            case 0:
                event.type = Event::kNoteOnEvent;
                event.noteOn = {0, record.pitch, 0, static_cast<float>(record.value), 0, record.id};
                break;
            case 1:
                event.type = Event::kNoteOffEvent;
                event.noteOff = {0, record.pitch, 0, record.id, 0};
                break;
            case 2:
                event.type = Event::kNoteExpressionValueEvent;
                event.noteExpressionValue = {kTuningTypeID, record.id, record.value};
                break;
            }
        }
        while (handoff.test_and_set(std::memory_order_acquire)) std::this_thread::yield();
        pending = prepared;
        pending_count = candidate.count;
        handoff.clear(std::memory_order_release);
        state = candidate;
        return true;
    }

    bool begin_score() noexcept {
        // The audio callback never waits. Replace the schedule only before the first frame.
        if (handoff.test_and_set(std::memory_order_acquire)) return false;
        events = pending;
        playing_count = pending_count;
        handoff.clear(std::memory_order_release);
        return true;
    }

    portable_dsp_example::ScoreTuningState state{};
    std::array<Event, portable_dsp_example::ScoreTuningState::limit> events{};
    decltype(events) pending{};
    std::atomic_flag handoff = ATOMIC_FLAG_INIT;
    uint32_t pending_count{};
    uint32_t playing_count{};
#elif defined(PORTABLE_DSP_VST3_DEVICE_IDS)
    decltype(fixture_events()) events = fixture_events();
#else
    const decltype(fixture_events()) events = fixture_events();
#endif
    clap_plugin_t plugin{};
    HMODULE module{};
    Lifecycle exit_module{};
    IComponent* component{};
    IAudioProcessor* processor{};
    bool initialized{};
    bool processing{};
    double clock_rate{rate};
    long long end_of_previous_block{};
#ifdef PORTABLE_DSP_VST3_DEVICE_IDS
    portable_dsp_vst3::DeviceProcessObservation observation;
    long long prepared_until{};
    IPtr<IComponent> standby_component;
    IPtr<IAudioProcessor> standby_processor;
    bool standby_initialized{}, standby_active{}, host_seek_enabled{};
    std::unique_ptr<portable_dsp_vst3::LiveSeekHandoff> live_handoff;
    std::unique_ptr<portable_dsp_vst3::HostSeekHandoff> host_seek;
#endif
};

Instance& instance(const clap_plugin_t* plugin) { return *static_cast<Instance*>(plugin->plugin_data); }

#ifdef PORTABLE_DSP_VST3_SCORE_TUNING
constexpr clap_plugin_state_t score_state{
    [](const clap_plugin_t* plugin, const clap_ostream_t* stream) { return instance(plugin).state.save(stream); },
    [](const clap_plugin_t* plugin, const clap_istream_t* stream) { return instance(plugin).load(stream); },
};
#endif

constexpr clap_plugin_audio_ports_t ports{
    [](const clap_plugin_t*, bool input) -> uint32_t { return input ? 0 : 1; },
    [](const clap_plugin_t*, uint32_t index, bool input, clap_audio_port_info_t* port) {
        if (index || input || !port) return false;
        *port = {};
        std::memcpy(port->name, "Stereo", sizeof("Stereo"));
        port->flags = CLAP_AUDIO_PORT_IS_MAIN;
        port->channel_count = 2;
        port->port_type = CLAP_PORT_STEREO;
        port->in_place_pair = CLAP_INVALID_ID;
        return true;
    },
};

const clap_plugin_t* CLAP_ABI create(const clap_plugin_factory_t*, const clap_host_t* host, const char* id) {
    if (!host || !id || std::strcmp(id, descriptor.id) || !clap_version_is_compatible(host->clap_version)) return nullptr;
    auto* fixture = new (std::nothrow) Instance;
    if (!fixture) return nullptr;
    fixture->plugin = {
        &descriptor, fixture,
        [](const clap_plugin_t* plugin) { try { return instance(plugin).open(); } catch (...) { return false; } },
        [](const clap_plugin_t* plugin) { delete &instance(plugin); },
        [](const clap_plugin_t* plugin, double sample_rate, uint32_t, uint32_t frames) {
            try { return instance(plugin).prepare(sample_rate, frames); }
            catch (...) { instance(plugin).deactivate(); return false; }
        },
        [](const clap_plugin_t* plugin) { instance(plugin).deactivate(); },
        [](const clap_plugin_t* plugin) { return instance(plugin).start(); },
        [](const clap_plugin_t* plugin) { instance(plugin).stop(); },
        [](const clap_plugin_t* plugin) { instance(plugin).restart(); },
        [](const clap_plugin_t* plugin, const clap_process_t* block) -> clap_process_status {
            return block ? instance(plugin).process(*block) : CLAP_PROCESS_ERROR;
        },
        [](const clap_plugin_t*, const char* id) -> const void* {
#ifdef PORTABLE_DSP_VST3_SCORE_TUNING
            if (id && !std::strcmp(id, CLAP_EXT_STATE)) return &score_state;
#endif
            return id && !std::strcmp(id, CLAP_EXT_AUDIO_PORTS) ? &ports : nullptr;
        },
        [](const clap_plugin_t*) {},
    };
    return &fixture->plugin;
}

constexpr clap_plugin_factory_t factory{
    [](const clap_plugin_factory_t*) -> uint32_t { return 1; },
    [](const clap_plugin_factory_t*, uint32_t index) { return index ? nullptr : &descriptor; },
    create,
};
}

extern "C" CLAP_EXPORT const clap_plugin_entry_t clap_entry{
    CLAP_VERSION, [](const char*) { return true; }, [] {},
    [](const char* id) -> const void* { return id && !std::strcmp(id, CLAP_PLUGIN_FACTORY_ID) ? &factory : nullptr; },
};
