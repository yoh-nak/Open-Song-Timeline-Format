// SPDX-License-Identifier: MIT
#include <clap/clap.h>
#include <portable_dsp/compressor.hpp>
#include <portable_dsp/sine_voice_pool.hpp>
#include "../common/gain_session.hpp"

#include <algorithm>
#include <array>
#include <charconv>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <cstring>
#include <future>
#include <iomanip>
#include <initializer_list>
#include <iostream>
#include <limits>
#include <memory>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

#if defined(__x86_64__) || defined(_M_X64)
#include <xmmintrin.h>
#endif

#ifdef _WIN32
#ifndef NOMINMAX
#define NOMINMAX
#endif
#include <windows.h>
#else
#include <dlfcn.h>
#endif

namespace {

using EventList = std::array<clap_event_param_value_t, 3>;

clap_event_param_value_t event(uint32_t frame, double value) {
    clap_event_param_value_t result{};
    result.header = {sizeof(result), frame, CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_PARAM_VALUE, 0};
    result.param_id = 0;
    result.note_id = result.port_index = result.channel = result.key = -1;
    result.value = value;
    return result;
}

uint32_t CLAP_ABI event_count(const clap_input_events_t*) { return 3; }
const clap_event_header_t* CLAP_ABI get_event(const clap_input_events_t* list, uint32_t index) {
    return &(*static_cast<const EventList*>(list->ctx))[index].header;
}

bool check_audio(const clap_plugin_t* plugin, const clap_plugin_params_t& params) {
    const auto* ports = static_cast<const clap_plugin_audio_ports_t*>(plugin->get_extension(plugin, CLAP_EXT_AUDIO_PORTS));
    clap_audio_port_info_t in_port{}, out_port{};
    clap_param_info_t info{};
    if (!ports || ports->count(plugin, true) != 1 || ports->count(plugin, false) != 1 ||
        !ports->get(plugin, 0, true, &in_port) || !ports->get(plugin, 0, false, &out_port) ||
        in_port.channel_count != 2 || out_port.channel_count != 2 || in_port.in_place_pair != out_port.id ||
        params.count(plugin) != 1 || !params.get_info(plugin, 0, &info) || info.default_value != 1.0) {
        return false;
    }

    auto events = EventList{event(1, .25), event(1, .5), event(3, 0)};
    const clap_input_events_t changes{&events, event_count, get_event};
    std::array<float, 4> left{1, 1, 1, 1}, right{-1, -1, -1, -1};
    std::array<float, 4> out_left{}, out_right{};
    float* inputs[]{left.data(), right.data()};
    float* outputs[]{out_left.data(), out_right.data()};
    const clap_audio_buffer_t in{inputs, nullptr, 2, 0, 3};
    clap_audio_buffer_t out{outputs, nullptr, 2, 0, 3};
    clap_process_t block{};
    block.frames_count = 4;
    block.audio_inputs = &in;
    block.audio_outputs = &out;
    block.audio_inputs_count = block.audio_outputs_count = 1;
    block.in_events = &changes;
    double carried = -1;
    if (plugin->process(plugin, &block) != CLAP_PROCESS_CONTINUE || out.constant_mask != 0 ||
        left != std::array<float, 4>{1, 1, 1, 1} || right != std::array<float, 4>{-1, -1, -1, -1} ||
        out_left != std::array<float, 4>{1, .5f, .5f, 0} || out_right != std::array<float, 4>{-1, -.5f, -.5f, 0} ||
        !params.get_value(plugin, info.id, &carried) || carried != 0) {
        return false;
    }

    events = {event(0, .25), event(0, 1), event(4, 1)};
    const auto unchanged = out_left;
    if (plugin->process(plugin, &block) != CLAP_PROCESS_ERROR || out_left != unchanged ||
        !params.get_value(plugin, info.id, &carried) || carried != 0) {
        return false;
    }

    events = {event(0, 0), event(0, 1), event(0, .5)};
    params.flush(plugin, &changes, nullptr);
    block.in_events = nullptr;
    out.data32 = inputs;
    return plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE &&
        left == std::array<float, 4>{.5f, .5f, .5f, .5f} && right == std::array<float, 4>{-.5f, -.5f, -.5f, -.5f};
}

struct StateStream {
    std::array<unsigned char, 16> bytes{};
    std::size_t size{};
    std::size_t offset{};
    std::size_t fail_at{16};
};

int64_t CLAP_ABI read_state(const clap_istream_t* stream, void* output, uint64_t request) {
    auto& context = *static_cast<StateStream*>(stream->ctx);
    if (context.offset >= context.fail_at) return -1;
    const auto count = std::min<uint64_t>({request, 2, context.size - context.offset});
    std::memcpy(output, context.bytes.data() + context.offset, count);
    context.offset += count;
    return static_cast<int64_t>(count);
}

int64_t CLAP_ABI write_state(const clap_ostream_t* stream, const void* input, uint64_t request) {
    auto& context = *static_cast<StateStream*>(stream->ctx);
    if (context.size >= context.fail_at) return -1;
    const auto count = std::min<uint64_t>({request, 3, context.bytes.size() - context.size});
    std::memcpy(context.bytes.data() + context.size, input, count);
    context.size += count;
    return static_cast<int64_t>(count);
}

struct ParameterNotices { unsigned values{}; unsigned info{}; };

void CLAP_ABI rescan(const clap_host_t* host, clap_param_rescan_flags flags) {
    auto& notices = *static_cast<ParameterNotices*>(host->host_data);
    if (flags & CLAP_PARAM_RESCAN_VALUES) ++notices.values;
    if (flags & CLAP_PARAM_RESCAN_INFO) ++notices.info;
}
void CLAP_ABI clear(const clap_host_t*, clap_id, clap_param_clear_flags) {}
void CLAP_ABI host_request(const clap_host_t*) {}

const void* CLAP_ABI host_extension(const clap_host_t*, const char* id) {
    static constexpr clap_host_params_t host_params{rescan, clear, host_request};
    return std::strcmp(id, CLAP_EXT_PARAMS) == 0 ? &host_params : nullptr;
}

bool check_loaded_audio(const clap_plugin_t* plugin) {
    if (!plugin->activate(plugin, 48000, 1, 4)) return false;
    bool passed = false;
    if (plugin->start_processing(plugin)) {
        float left = 1.0f, right = -1.0f;
        float* channels[]{&left, &right};
        clap_audio_buffer_t stereo{channels, nullptr, 2, 0, 0};
        clap_process_t block{};
        block.frames_count = 1;
        block.audio_inputs = block.audio_outputs = &stereo;
        block.audio_inputs_count = block.audio_outputs_count = 1;
        passed = plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE && left == .5f && right == -.5f;
        plugin->stop_processing(plugin);
    }
    plugin->deactivate(plugin);
    return passed;
}

struct PausedAutomation {
    clap_event_param_value_t change{event(0, 0)};
    std::promise<void> entered;
    std::future<void> resume;
};

uint32_t CLAP_ABI pause_at_events(const clap_input_events_t* events) {
    auto& context = *static_cast<PausedAutomation*>(events->ctx);
    context.entered.set_value();
    context.resume.wait();
    return 1;
}

const clap_event_header_t* CLAP_ABI pending_event(const clap_input_events_t* events, uint32_t) {
    return &static_cast<const PausedAutomation*>(events->ctx)->change.header;
}

bool check_recall_during_automation(const clap_plugin_t* plugin, const clap_plugin_state_t& state,
                                    const clap_plugin_params_t& params, StateStream saved, bool instrument) {
    if (!plugin->activate(plugin, 48000, 1, 4)) return false;
    std::promise<void> resume;
    PausedAutomation automation;
    automation.resume = resume.get_future();
    auto entered = automation.entered.get_future();
    const clap_input_events_t changes{&automation, pause_at_events, pending_event};
    float left = 1, right = -1;
    float* channels[]{&left, &right};
    clap_audio_buffer_t stereo{channels, nullptr, 2, 0, 0};
    clap_process_t block{};
    block.frames_count = 1;
    block.audio_outputs = &stereo;
    block.audio_outputs_count = 1;
    if (!instrument) {
        block.audio_inputs = &stereo;
        block.audio_inputs_count = 1;
    }
    block.in_events = &changes;
    std::promise<bool> started;
    auto processing_started = started.get_future();
    auto audio = std::async(std::launch::async, [&] {
        const bool active = plugin->start_processing(plugin);
        started.set_value(active);
        if (!active) return false;
        const auto result = plugin->process(plugin, &block);
        plugin->stop_processing(plugin);
        return result == CLAP_PROCESS_CONTINUE;
    });
    bool loaded = false;
    if (processing_started.get() && entered.wait_for(std::chrono::seconds(5)) == std::future_status::ready) {
        // Recall the same value to exercise revision checking independently of the gain bits.
        saved.offset = 0;
        const clap_istream_t input{&saved, read_state};
        loaded = state.load(plugin, &input);
    }
    resume.set_value();
    const bool rendered = audio.get();
    plugin->deactivate(plugin);
    double current = -1;
    return loaded && rendered && left == 0 && right == 0 && params.get_value(plugin, 0, &current) && current == .5;
}

bool check_state(const clap_plugin_factory_t& factory, const clap_host_t& host, const clap_plugin_t* original,
                 char module_code, bool (*check_restored)(const clap_plugin_t*)) {
    const bool instrument = module_code != 'G';
    const auto* state = static_cast<const clap_plugin_state_t*>(original->get_extension(original, CLAP_EXT_STATE));
    if (!state) return false;
    StateStream saved;
    const clap_ostream_t output{&saved, write_state};
    const std::array<unsigned char, 12> expected{
        'P', 'D', 'S', static_cast<unsigned char>(module_code), 1, 0, 0, 0, 0, 0, 0, 0x3f,
    };
    if (!state->save(original, &output) || saved.size != expected.size() ||
        !std::equal(expected.begin(), expected.end(), saved.bytes.begin())) {
        return false;
    }
    StateStream interrupted;
    interrupted.fail_at = 3;
    const clap_ostream_t error_output{&interrupted, write_state};
    if (state->save(original, &error_output) || interrupted.size != 3) return false;

    const auto destroy = [](const clap_plugin_t* p) { p->destroy(p); };
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> restored(
        factory.create_plugin(&factory, &host, original->desc->id), destroy);
    if (!restored || !restored->init(restored.get())) return false;
    const auto* restored_state = static_cast<const clap_plugin_state_t*>(restored->get_extension(restored.get(), CLAP_EXT_STATE));
    const auto* params = static_cast<const clap_plugin_params_t*>(restored->get_extension(restored.get(), CLAP_EXT_PARAMS));
    const clap_istream_t input{&saved, read_state};
    double gain = 0;
    if (!restored_state || !params || !restored_state->load(restored.get(), &input) ||
        !params->get_value(restored.get(), 0, &gain) || gain != .5 ||
        static_cast<ParameterNotices*>(host.host_data)->values != 1) {
        return false;
    }

    auto bad_version = saved, bad_gain = saved, short_record = saved, trailing = saved, broken_read = saved;
    auto wrong_module = saved;
    wrong_module.bytes[3] = instrument ? 'G' : 'S';
    bad_version.bytes[4] = 2;
    bad_gain.bytes[10] = 0x80;
    bad_gain.bytes[11] = 0x7f; // Positive infinity.
    --short_record.size;
    ++trailing.size;
    broken_read.fail_at = 4;
    for (auto bad : {bad_version, bad_gain, short_record, trailing, broken_read, wrong_module}) {
        bad.offset = 0;
        const clap_istream_t malformed{&bad, read_state};
        if (restored_state->load(restored.get(), &malformed) || !params->get_value(restored.get(), 0, &gain) || gain != .5) {
            return false;
        }
    }
    return static_cast<ParameterNotices*>(host.host_data)->values == 1 && check_restored(restored.get()) &&
        check_recall_during_automation(restored.get(), *restored_state, *params, saved, instrument) &&
        static_cast<ParameterNotices*>(host.host_data)->values == 2 && check_restored(restored.get());
}

enum class GainSession { off, gain, metadata, signal_switch, level_choice, automation, automation_seek };

bool render_automation_block(const clap_plugin_t* plugin, const clap_plugin_params_t& params,
                             const clap_param_info_t& info, const gain_session::BlockPlan& input_plan,
                             int64_t block_start) {
    double current{};
    if (!params.get_value(plugin, info.id, &current) || current * 100 != input_plan.before) return false;
    std::vector<clap_event_param_value_t> plan;
    for (unsigned index = 0; index < input_plan.count; ++index) {
        const auto [offset, percent] = input_plan.points[index];
        const auto ratio = static_cast<float>(percent / 100);
        if (static_cast<double>(ratio) * 100 != percent) return false;
        auto change = event(offset, ratio);
        change.param_id = info.id;
        change.cookie = info.cookie;
        plan.push_back(change);
    }
    const clap_input_events_t events{
        &plan,
        [](const clap_input_events_t* list) -> uint32_t {
            return static_cast<uint32_t>(static_cast<const std::vector<clap_event_param_value_t>*>(list->ctx)->size());
        },
        [](const clap_input_events_t* list, uint32_t index) -> const clap_event_header_t* {
            const auto& points = *static_cast<const std::vector<clap_event_param_value_t>*>(list->ctx);
            return index < points.size() ? &points[index].header : nullptr;
        },
    };
    std::array<float, 4> left{1, 1, 1, 1}, right{-1, -1, -1, -1};
    std::array<float, 4> out_left{}, out_right{};
    float* inputs[]{left.data(), right.data()};
    float* outputs[]{out_left.data(), out_right.data()};
    const clap_audio_buffer_t input{inputs, nullptr, 2, 0, 3};
    clap_audio_buffer_t output{outputs, nullptr, 2, 0, 0};
    clap_process_t block{};
    block.steady_time = block_start;
    block.frames_count = 4;
    block.audio_inputs_count = block.audio_outputs_count = 1;
    block.audio_inputs = &input;
    block.audio_outputs = &output;
    block.in_events = plan.empty() ? nullptr : &events;
    const auto expected = plan.empty() ? current : plan.back().value;
    if (plugin->process(plugin, &block) != CLAP_PROCESS_CONTINUE ||
        !params.get_value(plugin, info.id, &current) || current != expected) return false;
    std::cout << std::setprecision(std::numeric_limits<double>::max_digits10);
    for (const auto sample : out_left) std::cout << sample << ' ';
    for (const auto sample : out_right) std::cout << sample << ' ';
    std::cout << current * 100 << '\n';
    return true;
}

bool check_automation_sequence(const clap_plugin_t* plugin, const clap_plugin_params_t& params, int64_t start) {
    clap_param_info_t info{};
    std::array<gain_session::BlockPlan, 16> plans{};
    unsigned count{};
    if (std::strcmp(plugin->desc->id, "org.ostf.portable-dsp.gain-preview") != 0 ||
        !params.get_info(plugin, 0, &info) || !(info.flags & CLAP_PARAM_IS_AUTOMATABLE) ||
        !gain_session::read_block_sequence(std::cin, plans, count)) return false;
    for (unsigned index = 0; index < count; ++index) {
        if (!render_automation_block(plugin, params, info, plans[index], start + index * 4)) return false;
    }
    return true;
}

bool restore_automation_seek(const clap_plugin_t* plugin, int64_t& start) {
    const auto data = gain_session::read_seek_state(std::cin, start);
    const auto* state = static_cast<const clap_plugin_state_t*>(plugin->get_extension(plugin, CLAP_EXT_STATE));
    StateStream bytes;
    if (!state || data.empty() || data.size() > bytes.bytes.size()) return false;
    std::copy(data.begin(), data.end(), bytes.bytes.begin());
    bytes.size = data.size();
    const clap_istream_t input{&bytes, read_state};
    return state->load(plugin, &input);
}

bool check_gain_session(const clap_plugin_t* plugin, const clap_plugin_params_t& params, GainSession mode,
                        const ParameterNotices& notices) {
    const bool signal_switch = mode == GainSession::signal_switch;
    const bool level_choice = mode == GainSession::level_choice;
    clap_param_info_t info{};
    const auto* ports = static_cast<const clap_plugin_audio_ports_t*>(plugin->get_extension(plugin, CLAP_EXT_AUDIO_PORTS));
    const auto* state = static_cast<const clap_plugin_state_t*>(plugin->get_extension(plugin, CLAP_EXT_STATE));
    clap_audio_port_info_t input_port{}, output_port{};
    const auto* expected_id = signal_switch ? "org.ostf.portable-dsp.signal-switch-fixture" :
        level_choice ? "org.ostf.portable-dsp.level-choice-fixture" :
        mode == GainSession::metadata ? "org.ostf.portable-dsp.gain-metadata-fixture" : "org.ostf.portable-dsp.gain-preview";
    if (std::strcmp(plugin->desc->id, expected_id) != 0 ||
        params.count(plugin) != 1 || !params.get_info(plugin, 0, &info) ||
        (info.flags & CLAP_PARAM_IS_READONLY) || bool(info.flags & CLAP_PARAM_IS_STEPPED) != (signal_switch || level_choice) ||
        bool(info.flags & CLAP_PARAM_IS_ENUM) != level_choice ||
        info.min_value != 0 || info.max_value != (signal_switch ? 1 : 2) || !ports || !state ||
        ports->count(plugin, true) != 1 || ports->count(plugin, false) != 1 ||
        !ports->get(plugin, 0, true, &input_port) || !ports->get(plugin, 0, false, &output_port) ||
        input_port.channel_count != 2 || output_port.channel_count != 2) return false;
    if (level_choice) {
        const char* labels[]{"Muted", "Unity", "Double"};
        for (unsigned index = 0; index < 3; ++index) {
            char text[32]{};
            double value{};
            if (!params.value_to_text(plugin, info.id, index, text, sizeof(text)) ||
                std::strcmp(text, labels[index]) != 0 ||
                !params.text_to_value(plugin, info.id, text, &value) || value != index) return false;
        }
    }

    const auto process = [&](const clap_input_events_t* events, double expected,
                             gain_session::PcmChannels samples = {{{1, -.5f, .25f, 0}, {-1, .5f, -.25f, 0}}})
                             -> std::optional<gain_session::Reading> {
        auto& [left, right] = samples;
        std::array<float, 4> out_left{}, out_right{};
        float* inputs[]{left.data(), right.data()};
        float* outputs[]{out_left.data(), out_right.data()};
        const clap_audio_buffer_t input{inputs, nullptr, 2, 0, 0};
        clap_audio_buffer_t output{outputs, nullptr, 2, 0, 0};
        clap_process_t block{};
        block.frames_count = static_cast<uint32_t>(left.size());
        block.audio_inputs = &input;
        block.audio_outputs = &output;
        block.audio_inputs_count = block.audio_outputs_count = 1;
        block.in_events = events;
        double actual{};
        if (plugin->process(plugin, &block) != CLAP_PROCESS_CONTINUE ||
            !params.get_value(plugin, info.id, &actual) || actual != expected) return std::nullopt;
        for (std::size_t frame = 0; frame < left.size(); ++frame) {
            if (out_left[frame] != left[frame] * static_cast<float>(actual) ||
                out_right[frame] != right[frame] * static_cast<float>(actual)) return std::nullopt;
        }
        return gain_session::Reading{actual * 100, out_left, out_right, 2};
    };
    const auto read = [&]() -> std::optional<gain_session::Reading> {
        double current{};
        if (!params.get_value(plugin, info.id, &current)) return std::nullopt;
        return process(nullptr, current);
    };
    const auto can_set = [signal_switch, level_choice](double percent) {
        if (level_choice) return percent == 0 || percent == 100 || percent == 200;
        if (signal_switch) return percent == 0 || percent == 100;
        return static_cast<double>(static_cast<float>(percent / 100)) * 100 == percent;
    };
    const auto set = [&](double percent) {
        auto change = event(0, percent / 100);
        change.param_id = info.id;
        change.cookie = info.cookie;
        const clap_input_events_t inputs{
            &change,
            [](const clap_input_events_t*) -> uint32_t { return 1; },
            [](const clap_input_events_t* list, uint32_t index) -> const clap_event_header_t* {
                return index == 0 ? &static_cast<const clap_event_param_value_t*>(list->ctx)->header : nullptr;
            },
        };
        return process(&inputs, change.value);
    };
    const auto capture = [&] {
        StateStream bytes;
        const clap_ostream_t output{&bytes, write_state};
        if (!state->save(plugin, &output)) return std::string{};
        return std::string(bytes.bytes.begin(), bytes.bytes.begin() + bytes.size);
    };
    const auto restore = [&](const std::string& data) {
        StateStream bytes;
        if (data.size() > bytes.bytes.size()) return false;
        std::copy(data.begin(), data.end(), bytes.bytes.begin());
        bytes.size = data.size();
        const clap_istream_t input{&bytes, read_state};
        return state->load(plugin, &input);
    };
    const auto read_info = [&]() -> std::string {
        clap_param_info_t current{};
        if (!params.get_info(plugin, 0, &current) || current.id != info.id || current.name[0] == '\0') return {};
        return std::to_string(notices.info) + " " + gain_session::to_hex(current.name);
    };
    if (const auto error = gain_session::run(std::cin, std::cout, info.id, "clap", plugin->desc->id,
                                             read, can_set, set, capture, restore, level_choice ? 200 : 100,
                                             &notices.values, read_info,
                                             [&](const gain_session::PcmChannels& input, unsigned channels)
                                                 -> std::optional<gain_session::Reading> {
                                                 double gain{};
                                                 if (channels != 2 || !params.get_value(plugin, info.id, &gain))
                                                     return std::nullopt;
                                                 return process(nullptr, gain, input);
                                             })) {
        std::fprintf(stderr, "CLAP gain session failed: %s\n", error);
        return false;
    }
    return true;
}

bool test_plugin(const clap_plugin_entry_t& entry, GainSession session) {
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    if (!factory || factory->get_plugin_count(factory) != 1) return false;
    const auto* descriptor = factory->get_plugin_descriptor(factory, 0);
    ParameterNotices notices;
    const clap_host_t host{CLAP_VERSION, &notices, "Portable DSP test", "OSTF contributors", "", "0.1",
                           host_extension, host_request, host_request, host_request};
    const auto* plugin = descriptor ? factory->create_plugin(factory, &host, descriptor->id) : nullptr;
    if (!plugin) return false;
    bool passed = false;
    const bool seek = session == GainSession::automation_seek;
    int64_t start = 0;
    if (plugin->init(plugin) && (!seek || restore_automation_seek(plugin, start)) &&
        plugin->activate(plugin, 48000, 1, 4)) {
        if (plugin->start_processing(plugin)) {
            const auto* params = static_cast<const clap_plugin_params_t*>(plugin->get_extension(plugin, CLAP_EXT_PARAMS));
            if (params) {
                if (session == GainSession::automation || seek) passed = check_automation_sequence(plugin, *params, start);
                else if (session != GainSession::off) passed = check_gain_session(plugin, *params, session, notices);
                else passed = check_audio(plugin, *params);
            }
            plugin->stop_processing(plugin);
        }
        plugin->deactivate(plugin);
    }
    if (passed && session == GainSession::off) passed = check_state(*factory, host, plugin, 'G', check_loaded_audio);
    plugin->destroy(plugin);
    return passed;
}

struct LatencyProbe {
    const clap_plugin_t* plugin{};
    const clap_plugin_latency_t* latency{};
    unsigned notices{};
    uint32_t during_activation{};
};

void CLAP_ABI latency_changed(const clap_host_t* host) {
    auto& context = *static_cast<LatencyProbe*>(host->host_data);
    ++context.notices;
    context.during_activation = context.latency->get(context.plugin);
}

const void* CLAP_ABI limiter_host_extension(const clap_host_t*, const char* id) {
    static constexpr clap_host_latency_t latency{latency_changed};
    return std::strcmp(id, CLAP_EXT_LATENCY) == 0 ? &latency : nullptr;
}

bool check_limiter_audio(const clap_plugin_t* plugin, uint32_t latency) {
    const auto* ports = static_cast<const clap_plugin_audio_ports_t*>(plugin->get_extension(plugin, CLAP_EXT_AUDIO_PORTS));
    clap_audio_port_info_t in_port{}, out_port{};
    if (!ports || ports->count(plugin, true) != 1 || ports->count(plugin, false) != 1 ||
        !ports->get(plugin, 0, true, &in_port) || !ports->get(plugin, 0, false, &out_port) ||
        in_port.channel_count != 2 || out_port.channel_count != 2 || in_port.in_place_pair != out_port.id) return false;

    constexpr uint32_t frames = 192;
    std::array<float, frames> left{.5f, .5f, 4}, right{.25f, -.25f, 2}, out_left{}, out_right{};
    auto run = [&](uint32_t offset, uint32_t frames, bool in_place = false) {
        float* input[]{left.data() + offset, right.data() + offset};
        float* output[]{out_left.data() + offset, out_right.data() + offset};
        const clap_audio_buffer_t in{input, nullptr, 2, 0, 0};
        clap_audio_buffer_t out{in_place ? input : output, nullptr, 2, 0, 3};
        clap_process_t block{};
        block.frames_count = frames;
        block.audio_inputs = &in;
        block.audio_outputs = &out;
        block.audio_inputs_count = block.audio_outputs_count = 1;
        return plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE && out.constant_mask == 0;
    };
    if (!run(0, 2)) return false;
    left[3] = std::numeric_limits<float>::infinity();
    out_left[2] = 99;
    if (run(2, 2) || out_left[2] != 99) return false;
    left[3] = 0;
    if (!run(2, latency + 2) || left[2] != 4 || right[2] != 2 ||
        !std::all_of(out_left.begin(), out_left.begin() + latency, [](float sample) { return sample == 0; }) ||
        !std::all_of(out_right.begin(), out_right.begin() + latency, [](float sample) { return sample == 0; }) ||
        out_left[latency] != .125f || out_right[latency] != .0625f ||
        out_left[latency + 1] != .125f || out_right[latency + 1] != -.0625f ||
        out_left[latency + 2] != 1 || out_right[latency + 2] != .5f) return false;
    plugin->reset(plugin);
    if (!run(0, 1, true) || left[0] != 0 || right[0] != 0) return false;

    // The same stereo peaks cross different host block boundaries and traverse the look-ahead history.
    left.fill(.125f);
    right.fill(-.25f);
    for (uint32_t frame : {2u, 20u, 63u, 64u, 104u, 127u}) left[frame] = 4;
    for (uint32_t frame : {3u, 21u, 65u, 75u, 128u}) right[frame] = -2;
    const auto source_left = left, source_right = right;
    const auto run_partition = [&](std::initializer_list<uint32_t> partition, bool in_place) {
        plugin->reset(plugin);
        uint32_t offset = 0;
        for (auto length : partition) {
            if (!run(offset, length, in_place)) return false;
            offset += length;
        }
        return offset == frames;
    };
    if (!run_partition({64, 64, 64}, false) || left != source_left || right != source_right ||
        out_left[latency + 2] != 1 || out_right[latency + 3] >= 0) return false;
    const auto expected_left = out_left, expected_right = out_right;
    const auto irregular = {3u, 17u, 1u, 43u, 11u, 29u, 24u, 61u, 3u};
    if (!run_partition(irregular, false) || out_left != expected_left || out_right != expected_right ||
        left != source_left || right != source_right) return false;
    if (!run_partition(irregular, true) || left != expected_left || right != expected_right) return false;

#if defined(__x86_64__) || defined(_M_X64)
    plugin->reset(plugin);
    left.fill(std::numeric_limits<float>::denorm_min());
    right.fill(-std::numeric_limits<float>::denorm_min());
    constexpr unsigned flush_mask = 0x8040;  // FTZ and DAZ in MXCSR.
    const auto saved_mode = _mm_getcsr();
    const auto host_mode = saved_mode & ~flush_mask;
    _mm_setcsr(host_mode);
    const bool processed = run(0, latency + 1);
    const bool restored_on_success = _mm_getcsr() == host_mode;
    left[0] = std::numeric_limits<float>::infinity();
    const bool rejected = !run(0, 1);
    const bool restored_on_error = _mm_getcsr() == host_mode;
    _mm_setcsr(host_mode);
    const bool flushed = out_left[latency] == 0 && out_right[latency] == 0;
    _mm_setcsr(saved_mode);
    return processed && restored_on_success && rejected && restored_on_error && flushed;
#else
    return true;
#endif
}

bool test_limiter_plugin(const clap_plugin_entry_t& entry) {
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    if (!factory || factory->get_plugin_count(factory) != 1) return false;
    const auto* descriptor = factory->get_plugin_descriptor(factory, 0);
    LatencyProbe setup;
    const clap_host_t host{CLAP_VERSION, &setup, "Portable DSP latency test", "OSTF contributors", "", "0.1",
                           limiter_host_extension, host_request, host_request, host_request};
    const auto destroy = [](const clap_plugin_t* p) { p->destroy(p); };
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> plugin(
        descriptor ? factory->create_plugin(factory, &host, descriptor->id) : nullptr, destroy);
    if (!plugin || !plugin->init(plugin.get())) return false;
    setup.plugin = plugin.get();
    setup.latency = static_cast<const clap_plugin_latency_t*>(plugin->get_extension(plugin.get(), CLAP_EXT_LATENCY));
    if (!setup.latency || plugin->activate(plugin.get(), 0, 1, 64) || setup.notices != 0) return false;

    struct Activation { double rate; uint32_t latency; unsigned notices; };
    for (const auto& cycle : {Activation{48000, 48, 1}, Activation{48000, 48, 1}, Activation{44100, 45, 2}}) {
        if (!plugin->activate(plugin.get(), cycle.rate, 1, 64)) return false;
        bool passed = setup.notices == cycle.notices && setup.during_activation == cycle.latency &&
            setup.latency->get(plugin.get()) == cycle.latency;
        if (passed && plugin->start_processing(plugin.get())) {
            passed = check_limiter_audio(plugin.get(), cycle.latency);
            plugin->stop_processing(plugin.get());
        } else {
            passed = false;
        }
        plugin->deactivate(plugin.get());
        if (!passed) return false;
    }
    return true;
}

bool check_sidechain_audio(const clap_plugin_t* plugin, double threshold = -18, double ratio = 4) {
    const std::array<float, 8> dry_left{0.5f, 0.25f, 0.5f, 0.25f, 0.5f, 0.25f, 0.5f, 0.25f};
    const std::array<float, 8> dry_right{-0.25f, -0.5f, 0.25f, 0.5f, -0.25f, -0.5f, 0.25f, 0.5f};
    auto key = std::array<float, 8>{0, 0, -0.75f, 0.75f, 0, 0, 0, 0};
    const auto original_key = key;
    auto left = dry_left, right = dry_right;
    std::array<float, 8> out_left{}, out_right{};
    const float* ref_inputs[]{dry_left.data(), dry_right.data()}, *ref_key[]{key.data()};
    std::array<float, 8> expected_left{}, expected_right{};
    float* ref_outputs[]{expected_left.data(), expected_right.data()};
    portable_dsp::Compressor reference;
    if (!reference.prepare({48000, 8, 2}, {threshold, ratio, 0, 0, 2400, 0}) ||
        !reference.process_sidechain_planar(ref_inputs, ref_outputs, 8, 2, ref_key, 1)) return false;
    const double gain = std::pow(10.0, -(1 - 1 / ratio) * (20 * std::log10(0.75) - threshold) / 20.0);
    if (expected_left[0] != dry_left[0] || expected_right[1] != dry_right[1] ||
        std::abs(expected_left[2] - dry_left[2] * gain) > 1e-7 ||
        std::abs(expected_right[2] - dry_right[2] * gain) > 1e-7 ||
        !(std::abs(expected_right[5]) < std::abs(dry_right[5]))) return false;

    auto run = [&](uint32_t offset, uint32_t frames, float* right_output, bool bad_port_count = false) {
        float* program_planes[]{left.data() + offset, right.data() + offset};
        float* key_planes[]{key.data() + offset};
        float* output_planes[]{out_left.data() + offset, right_output};
        clap_audio_buffer_t inputs[]{{program_planes, nullptr, 2, 0, 0}, {key_planes, nullptr, 1, 0, 0}};
        clap_audio_buffer_t output{output_planes, nullptr, 2, 0, 3};
        clap_process_t block{};
        block.steady_time = -1;
        block.frames_count = frames;
        block.audio_inputs = inputs;
        block.audio_outputs = &output;
        block.audio_inputs_count = bad_port_count ? 1 : 2;
        block.audio_outputs_count = 1;
        const auto result = plugin->process(plugin, &block);
        return result == CLAP_PROCESS_CONTINUE ? (output.constant_mask == 0 ? result : CLAP_PROCESS_ERROR) : result;
    };
    if (run(0, 8, out_right.data()) != CLAP_PROCESS_CONTINUE || out_left != expected_left || out_right != expected_right ||
        left != dry_left || right != dry_right || key != original_key) return false;

    plugin->reset(plugin);
    out_left.fill(9);
    if (run(0, 3, right.data()) != CLAP_PROCESS_CONTINUE) return false;
    const auto left_before = out_left, right_before = right;
    if (run(3, 2, right.data() + 3, true) != CLAP_PROCESS_ERROR ||
        run(3, 2, key.data() + 3) != CLAP_PROCESS_ERROR || out_left != left_before || right != right_before) return false;
    key[4] = std::numeric_limits<float>::quiet_NaN();
    if (run(3, 2, right.data() + 3) != CLAP_PROCESS_ERROR || out_left != left_before || right != right_before) return false;
    key[4] = original_key[4];
    return run(3, 2, right.data() + 3) == CLAP_PROCESS_CONTINUE &&
        run(5, 3, right.data() + 5) == CLAP_PROCESS_CONTINUE &&
        out_left == expected_left && right == expected_right && left == dry_left && key == original_key;
}

bool check_dense_sidechain_automation(const clap_plugin_t* plugin) {
    constexpr uint32_t frames = 8;
    constexpr std::array<portable_dsp::CompressorCurveEvent, frames> curve{{
        {0, -18, 4}, {1, -24, 6}, {2, -12, 2}, {3, -30, 5},
        {4, -9, 3}, {5, -21, 6}, {6, -6, 2}, {7, -18, 4},
    }};
    const std::array<float, frames> dry_left{0.5f, -0.25f, 0.25f, -0.5f, 0.5f, -0.25f, 0.25f, -0.5f};
    const std::array<float, frames> dry_right{-0.25f, 0.5f, -0.5f, 0.25f, -0.25f, 0.5f, -0.5f, 0.25f};
    const std::array<float, frames> dry_key{0.75f, 1, 0.25f, 0.75f, 0, 0.5f, 0, 0.75f};
    auto left = dry_left, right = dry_right, key = dry_key;
    std::array<float, frames> expected_left{}, expected_right{}, actual_left{}, actual_right{};
    const float* ref_inputs[]{left.data(), right.data()}, *ref_key[]{key.data()};
    float* ref_outputs[]{expected_left.data(), expected_right.data()};
    portable_dsp::Compressor reference;
    if (!reference.prepare({48000, frames, 2}, {-18, 4, 0, 0, 2400, 0}) ||
        !reference.process_sidechain_planar(ref_inputs, ref_outputs, frames, 2, ref_key, 1, curve.data(), curve.size()))
        return false;

    struct Parameters {
        std::array<clap_event_param_value_t, 2 * frames> events{};
        uint32_t count{};
    };
    const auto render = [&](uint32_t offset, uint32_t length) {
        Parameters values;
        for (uint32_t frame = 0; frame < length; ++frame) {
            const auto& point = curve[offset + frame];
            values.events[values.count++] = event(frame, point.threshold_db);
            auto ratio = event(frame, point.ratio);
            ratio.param_id = 1;
            values.events[values.count++] = ratio;
        }
        const clap_input_events_t automation{
            &values,
            [](const clap_input_events_t* list) { return static_cast<const Parameters*>(list->ctx)->count; },
            [](const clap_input_events_t* list, uint32_t index) -> const clap_event_header_t* {
                return &static_cast<const Parameters*>(list->ctx)->events[index].header;
            },
        };
        float* program[]{left.data() + offset, right.data() + offset}, *detector[]{key.data() + offset};
        float* destination[]{actual_left.data() + offset, actual_right.data() + offset};
        const clap_audio_buffer_t inputs[]{{program, nullptr, 2, 0, 0}, {detector, nullptr, 1, 0, 0}};
        clap_audio_buffer_t output{destination, nullptr, 2, 0, 0};
        clap_process_t block{};
        block.steady_time = -1;
        block.frames_count = length;
        block.audio_inputs = inputs;
        block.audio_outputs = &output;
        block.audio_inputs_count = 2;
        block.audio_outputs_count = 1;
        block.in_events = &automation;
        return plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE;
    };
    const auto matches = [&] {
        return actual_left == expected_left && actual_right == expected_right &&
               left == dry_left && right == dry_right && key == dry_key;
    };
    plugin->reset(plugin);
    if (!render(0, frames) || !matches()) return false;
    plugin->reset(plugin);
    actual_left.fill(0);
    actual_right.fill(0);
    return render(0, 3) && render(3, 1) && render(4, 4) && matches();
}

bool check_sidechain_parameters(const clap_plugin_t* plugin, const ParameterNotices& notices, StateStream& saved) {
    const auto* params = static_cast<const clap_plugin_params_t*>(plugin->get_extension(plugin, CLAP_EXT_PARAMS));
    const auto* state = static_cast<const clap_plugin_state_t*>(plugin->get_extension(plugin, CLAP_EXT_STATE));
    clap_param_info_t threshold{}, ratio{};
    char display[32]{};
    double parsed{};
    if (!params || !state || params->count(plugin) != 2 || !params->get_info(plugin, 0, &threshold) ||
        !params->get_info(plugin, 1, &ratio) || threshold.id != 0 || ratio.id != 1 ||
        threshold.default_value != -18 || ratio.default_value != 4 ||
        !params->value_to_text(plugin, threshold.id, -6, display, sizeof(display)) || std::strcmp(display, "-6 dBFS") != 0 ||
        !params->text_to_value(plugin, threshold.id, display, &parsed) || parsed != -6 ||
        !params->value_to_text(plugin, ratio.id, 2, display, sizeof(display)) || std::strcmp(display, "2:1") != 0) return false;
    const auto make = [](uint32_t frame, clap_id id, double value) {
        auto result = event(frame, value);
        result.param_id = id;
        return result;
    };
    EventList events{make(0, threshold.id, -12), make(2, ratio.id, 4), make(2, ratio.id, 2)};
    const clap_input_events_t changes{&events, event_count, get_event};
    float left[]{0.5f, 0.5f, 0.5f, 0.5f}, right[]{-0.25f, -0.25f, -0.25f, -0.25f};
    float key[]{1, 1, 1, 1};
    std::array<float, 4> out_left{}, out_right{};
    float* program[]{left, right}, *detector[]{key}, *out[]{out_left.data(), out_right.data()};
    const clap_audio_buffer_t inputs[]{{program, nullptr, 2, 0, 0}, {detector, nullptr, 1, 0, 0}};
    clap_audio_buffer_t output{out, nullptr, 2, 0, 0};
    clap_process_t block{};
    block.steady_time = -1;
    block.frames_count = 4;
    block.audio_inputs = inputs;
    block.audio_outputs = &output;
    block.audio_inputs_count = 2;
    block.audio_outputs_count = 1;
    block.in_events = &changes;
    const auto values = [&](double expected_threshold, double expected_ratio) {
        double threshold_value = 0, ratio_value = 0;
        return params->get_value(plugin, threshold.id, &threshold_value) &&
            params->get_value(plugin, ratio.id, &ratio_value) && threshold_value == expected_threshold && ratio_value == expected_ratio;
    };
    plugin->reset(plugin);
    if (plugin->process(plugin, &block) != CLAP_PROCESS_CONTINUE || !values(-12, 2) ||
        std::abs(out_left[1] - 0.5 * std::pow(10.0, -9.0 / 20)) > 1e-7 ||
        std::abs(out_left[2] - 0.5 * std::pow(10.0, -6.0 / 20)) > 1e-7 ||
        out_right[2] != -0.5f * out_left[2]) return false;

    const clap_ostream_t writer{&saved, write_state};
    if (!state->save(plugin, &writer) || saved.size != 12) return false;
    const auto saved_left = out_left, saved_right = out_right;
    events = {make(0, threshold.id, -6), make(1, ratio.id, 3), make(2, ratio.id, 4)};
    key[3] = std::numeric_limits<float>::quiet_NaN();
    if (plugin->process(plugin, &block) != CLAP_PROCESS_ERROR || !values(-12, 2) ||
        out_left != saved_left || out_right != saved_right) return false;
    key[3] = 1;
    params->flush(plugin, &changes, nullptr);
    if (!values(-6, 4)) return false;
    const auto notice_count = notices.values;
    StateStream truncated = saved;
    --truncated.size;
    const clap_istream_t invalid{&truncated, read_state};
    const clap_istream_t reader{&saved, read_state};
    if (state->load(plugin, &invalid) || notices.values != notice_count || !values(-6, 4) ||
        !state->load(plugin, &reader) || notices.values != notice_count + 1 || !values(-12, 2)) return false;
    block.in_events = nullptr;
    return plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE &&
        out_left == std::array<float, 4>{saved_left[2], saved_left[2], saved_left[2], saved_left[2]};
}

bool check_sidechain_replay(const clap_plugin_t* plugin, const clap_plugin_state_t& state,
                            const clap_plugin_params_t& params, StateStream saved) {
    double threshold{}, ratio{};
    if (!params.get_value(plugin, 0, &threshold) || threshold != -18 ||
        !params.get_value(plugin, 1, &ratio) || ratio != 4) return false;
    saved.offset = 0;
    const clap_istream_t reader{&saved, read_state};
    if (!state.load(plugin, &reader) ||
        !params.get_value(plugin, 0, &threshold) || threshold != -12 ||
        !params.get_value(plugin, 1, &ratio) || ratio != 2 ||
        !plugin->activate(plugin, 48000, 1, 8)) return false;
    bool passed = false;
    if (plugin->start_processing(plugin)) {
        passed = check_sidechain_audio(plugin, threshold, ratio);
        plugin->stop_processing(plugin);
    }
    plugin->deactivate(plugin);
    return passed;
}

bool check_sidechain_recall_during_automation(const clap_plugin_t* plugin, const clap_plugin_state_t& state,
                                              const clap_plugin_params_t& params, StateStream saved) {
    if (!plugin->activate(plugin, 48000, 1, 8)) return false;
    std::promise<void> resume;
    PausedAutomation automation;
    automation.change = event(0, -6);
    automation.resume = resume.get_future();
    auto entered = automation.entered.get_future();
    const clap_input_events_t changes{&automation, pause_at_events, pending_event};
    float left = 0.5f, right = -0.25f, key = 1;
    float out_left{}, out_right{};
    float* program[]{&left, &right}, *detector[]{&key}, *output[]{&out_left, &out_right};
    const clap_audio_buffer_t inputs[]{{program, nullptr, 2, 0, 0}, {detector, nullptr, 1, 0, 0}};
    clap_audio_buffer_t stereo{output, nullptr, 2, 0, 0};
    clap_process_t block{};
    block.steady_time = -1;
    block.frames_count = 1;
    block.audio_inputs = inputs;
    block.audio_inputs_count = 2;
    block.audio_outputs = &stereo;
    block.audio_outputs_count = 1;
    block.in_events = &changes;
    const auto matches = [&](double gain_db) {
        const double gain = std::pow(10.0, gain_db / 20);
        return std::abs(out_left - left * gain) < 1e-7 && std::abs(out_right - right * gain) < 1e-7;
    };
    std::promise<bool> started;
    auto processing_started = started.get_future();
    auto audio = std::async(std::launch::async, [&] {
        const bool active = plugin->start_processing(plugin);
        started.set_value(active);
        if (!active) return false;
        const bool first = plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE && matches(-3);
        block.in_events = nullptr;
        const bool second = plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE && matches(-6);
        plugin->stop_processing(plugin);
        return first && second;
    });
    bool loaded = false;
    if (processing_started.get() && entered.wait_for(std::chrono::seconds(5)) == std::future_status::ready) {
        // Recall the same settings already in use so the change is visible only in the generation.
        saved.offset = 0;
        const clap_istream_t reader{&saved, read_state};
        loaded = state.load(plugin, &reader);
    }
    resume.set_value();
    const bool rendered = audio.get();
    plugin->deactivate(plugin);
    double threshold{}, ratio{};
    return loaded && rendered && params.get_value(plugin, 0, &threshold) && threshold == -12 &&
        params.get_value(plugin, 1, &ratio) && ratio == 2;
}

uint32_t CLAP_ABI single_parameter_count(const clap_input_events_t*) { return 1; }

const clap_event_header_t* CLAP_ABI single_parameter(const clap_input_events_t* events, uint32_t index) {
    return index == 0 ? &static_cast<const clap_event_param_value_t*>(events->ctx)->header : nullptr;
}

constexpr uint32_t sidechain_session_max_frames = 8192;

bool run_sidechain_parameter_session(const clap_plugin_t* plugin, double sample_rate) {
    const auto* params = static_cast<const clap_plugin_params_t*>(plugin->get_extension(plugin, CLAP_EXT_PARAMS));
    const auto* state = static_cast<const clap_plugin_state_t*>(plugin->get_extension(plugin, CLAP_EXT_STATE));
    const auto* ports = static_cast<const clap_plugin_audio_ports_t*>(plugin->get_extension(plugin, CLAP_EXT_AUDIO_PORTS));
    clap_audio_port_info_t detector{};
    if (!state || !params || params->count(plugin) != 2 || !ports || !ports->get(plugin, 1, true, &detector)) return false;
    std::cout << "ready " << plugin->desc->id << '\n';
    for (uint32_t index = 0; index < 2; ++index) {
        clap_param_info_t info{};
        if (!params->get_info(plugin, index, &info) || info.id != index || (info.flags & CLAP_PARAM_IS_READONLY)) return false;
        std::cout << "info " << info.id << ' ' << info.min_value << ' ' << info.max_value << ' '
                  << gain_session::to_hex(info.name) << '\n';
    }
    std::cout << "detector " << detector.id << ' ' << detector.channel_count << '\n'
              << std::setprecision(std::numeric_limits<double>::max_digits10) << std::flush;

    portable_dsp::Compressor reference;
    bool reference_ready = false;
    for (std::string line; std::getline(std::cin, line);) {
        std::istringstream input(line);
        std::string command;
        input >> command;
        if (command == "quit") return true;
        if (command == "read") {
            double threshold{}, ratio{};
            if (!params->get_value(plugin, 0, &threshold) || !params->get_value(plugin, 1, &ratio)) return false;
            std::cout << "values " << threshold << ' ' << ratio << std::endl;
        } else if (command == "set") {
            clap_id id{};
            double before{}, after{}, current{};
            if (!(input >> id >> before >> after) || !params->get_value(plugin, id, &current)) return false;
            if (current != before) {
                std::cout << "stale" << std::endl;
                continue;
            }
            auto change = event(0, after);
            change.param_id = id;
            const clap_input_events_t changes{&change, single_parameter_count, single_parameter};
            params->flush(plugin, &changes, nullptr);
            if (!params->get_value(plugin, id, &current)) return false;
            std::cout << "value " << current << std::endl;
        } else if (command == "state") {
            StateStream stream;
            const clap_ostream_t writer{&stream, write_state};
            if (!state->save(plugin, &writer)) return false;
            const std::string data(reinterpret_cast<const char*>(stream.bytes.data()), stream.size);
            std::cout << "state " << gain_session::to_hex(data) << std::endl;
        } else if (command == "restore") {
            std::string hex, extra;
            StateStream stream;
            const auto data = (input >> hex) && !(input >> extra) && hex.size() <= stream.bytes.size() * 2 ?
                gain_session::from_hex(hex) : std::string{};
            stream.size = data.size();
            std::memcpy(stream.bytes.data(), data.data(), stream.size);
            const clap_istream_t reader{&stream, read_state};
            std::cout << (state->load(plugin, &reader) ? "restored" : "invalid") << std::endl;
        } else if (command == "reset") {
            plugin->reset(plugin);
            reference_ready = false;
            std::cout << "reset" << std::endl;
        } else if (command == "render" || command == "render-block" || command == "render-curve") {
            const bool mono_probe = command == "render";
            const bool compare_curve = command == "render-curve";
            uint32_t frames = 1;
            if (!mono_probe && (!(input >> frames) || !frames || frames > sidechain_session_max_frames)) return false;
            std::vector<float> key(frames), left(frames, 0.5f), right(frames, -0.25f), out_left(frames), out_right(frames);
            for (uint32_t frame = 0; frame < frames; ++frame) {
                if (!mono_probe && (!(input >> left[frame] >> right[frame]) ||
                    !std::isfinite(left[frame]) || !std::isfinite(right[frame]))) return false;
                if (!(input >> key[frame]) || !std::isfinite(key[frame]) || std::abs(key[frame]) > 1) return false;
            }
            std::vector<portable_dsp::CompressorCurveEvent> curve;
            std::vector<clap_event_param_value_t> values;
            const clap_input_events_t automation{
                &values,
                [](const clap_input_events_t* list) {
                    return static_cast<uint32_t>(static_cast<decltype(values)*>(list->ctx)->size());
                },
                [](const clap_input_events_t* list, uint32_t index) -> const clap_event_header_t* {
                    return &(*static_cast<decltype(values)*>(list->ctx))[index].header;
                },
            };
            if (compare_curve) {
                uint32_t count{};
                if (!(input >> count) || count > frames) return false;
                curve.reserve(count);
                values.reserve(2 * count);
                for (uint32_t index = 0; index < count; ++index) {
                    uint32_t offset{};
                    double threshold{}, ratio{};
                    if (!(input >> offset >> threshold >> ratio) || offset >= frames ||
                        (index != 0 && offset <= curve.back().frame_offset)) return false;
                    curve.push_back({offset, threshold, ratio});
                    values.push_back(event(offset, threshold));
                    auto ratio_event = event(offset, ratio);
                    ratio_event.param_id = 1;
                    values.push_back(ratio_event);
                }
                std::string extra;
                if (input >> extra) return false;
                if (!reference_ready) {
                    if (curve.empty() || curve.front().frame_offset != 0 ||
                        !reference.prepare({sample_rate, sidechain_session_max_frames, 2},
                            {curve.front().threshold_db, curve.front().ratio, 0, 0,
                             static_cast<std::size_t>(std::ceil(sample_rate / 20.0)), 0})) return false;
                    reference_ready = true;
                }
            }
            float* program[]{left.data(), right.data()}, *detector[]{key.data()}, *output[]{out_left.data(), out_right.data()};
            const clap_audio_buffer_t inputs[]{{program, nullptr, 2, 0, 0}, {detector, nullptr, 1, 0, 0}};
            clap_audio_buffer_t stereo{output, nullptr, 2, 0, 0};
            clap_process_t block{};
            block.steady_time = -1;
            block.frames_count = frames;
            block.audio_inputs = inputs;
            block.audio_inputs_count = 2;
            block.audio_outputs = &stereo;
            block.audio_outputs_count = 1;
            if (mono_probe) plugin->reset(plugin);
            if (compare_curve) {
                block.in_events = &automation;
                std::vector<float> ref_left(frames), ref_right(frames);
                const float* ref_program[]{left.data(), right.data()}, *ref_detector[]{key.data()};
                float* ref_output[]{ref_left.data(), ref_right.data()};
                if (!reference.process_sidechain_planar(ref_program, ref_output, frames, 2, ref_detector, 1,
                                                        curve.data(), curve.size()) ||
                    plugin->process(plugin, &block) != CLAP_PROCESS_CONTINUE ||
                    ref_left != out_left || ref_right != out_right) return false;
            } else {
                reference_ready = false;
                if (plugin->process(plugin, &block) != CLAP_PROCESS_CONTINUE) return false;
            }
            std::cout << "pcm";
            for (uint32_t frame = 0; frame < frames; ++frame) std::cout << ' ' << out_left[frame] << ' ' << out_right[frame];
            std::cout << std::endl;
        } else {
            return false;
        }
    }
    return false;
}

constexpr uint32_t sidechain_benchmark_frames = 256;
bool benchmark_sidechain(const clap_plugin_t* plugin, double rate, uint32_t frames, bool automate);

bool test_sidechain_plugin(const clap_plugin_entry_t& entry, bool parameter_session, double sample_rate,
                           uint32_t benchmark_frames, bool automate) {
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    if (!factory || factory->get_plugin_count(factory) != 1) return false;
    const auto* descriptor = factory->get_plugin_descriptor(factory, 0);
    ParameterNotices notices;
    const clap_host_t host{CLAP_VERSION, &notices, "Portable DSP sidechain test", "OSTF contributors", "", "0.1",
                           host_extension, host_request, host_request, host_request};
    const auto destroy = [](const clap_plugin_t* p) { p->destroy(p); };
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> plugin(
        descriptor ? factory->create_plugin(factory, &host, descriptor->id) : nullptr, destroy);
    if (!plugin || !plugin->init(plugin.get())) return false;
    const auto* ports = static_cast<const clap_plugin_audio_ports_t*>(plugin->get_extension(plugin.get(), CLAP_EXT_AUDIO_PORTS));
    clap_audio_port_info_t program{}, detector{}, output{};
    if (!ports || ports->count(plugin.get(), true) != 2 || ports->count(plugin.get(), false) != 1 ||
        !ports->get(plugin.get(), 0, true, &program) || !ports->get(plugin.get(), 1, true, &detector) ||
        !ports->get(plugin.get(), 0, false, &output) || ports->get(plugin.get(), 1, false, &output) ||
        program.channel_count != 2 || output.channel_count != 2 || detector.channel_count != 1 ||
        program.flags != CLAP_AUDIO_PORT_IS_MAIN || output.flags != CLAP_AUDIO_PORT_IS_MAIN || detector.flags != 0 ||
        detector.id == program.id || detector.in_place_pair != CLAP_INVALID_ID ||
        program.in_place_pair != output.id || output.in_place_pair != program.id ||
        !detector.port_type || std::strcmp(detector.port_type, CLAP_PORT_MONO) != 0 ||
        plugin->activate(plugin.get(), 0, 1, 8) ||
        !plugin->activate(plugin.get(), sample_rate, 1, parameter_session ? sidechain_session_max_frames :
                          benchmark_frames ? benchmark_frames : 8)) return false;
    bool passed = false;
    StateStream saved;
    if (plugin->start_processing(plugin.get())) {
        passed = benchmark_frames ? benchmark_sidechain(plugin.get(), sample_rate, benchmark_frames, automate) :
            parameter_session ? run_sidechain_parameter_session(plugin.get(), sample_rate) :
            check_sidechain_audio(plugin.get()) && check_dense_sidechain_automation(plugin.get()) &&
            check_sidechain_parameters(plugin.get(), notices, saved);
        if (passed && !parameter_session && !benchmark_frames) {
            plugin->reset(plugin.get());
            passed = check_sidechain_audio(plugin.get(), -12, 2);
        }
        plugin->stop_processing(plugin.get());
    }
    plugin->deactivate(plugin.get());
    if (benchmark_frames || parameter_session || !passed) return passed;

    ParameterNotices fresh_notices;
    auto fresh_host = host;
    fresh_host.host_data = &fresh_notices;
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> restored(
        factory->create_plugin(factory, &fresh_host, descriptor->id), destroy);
    if (!restored || !restored->init(restored.get())) return false;
    const auto* state = static_cast<const clap_plugin_state_t*>(restored->get_extension(restored.get(), CLAP_EXT_STATE));
    const auto* params = static_cast<const clap_plugin_params_t*>(restored->get_extension(restored.get(), CLAP_EXT_PARAMS));
    return state && params && check_sidechain_replay(restored.get(), *state, *params, saved) && fresh_notices.values == 1 &&
        check_sidechain_recall_during_automation(restored.get(), *state, *params, saved) && fresh_notices.values == 2;
}

clap_event_midi_t midi_event(uint32_t frame, uint8_t status, uint8_t key, uint8_t velocity) {
    return {{sizeof(clap_event_midi_t), frame, CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_MIDI, 0},
            0, {status, key, velocity}};
}

clap_event_note_expression_t note_volume_event(uint32_t frame, double ratio, int16_t channel, int16_t key) {
    return {{sizeof(clap_event_note_expression_t), frame, CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_NOTE_EXPRESSION, 0},
            CLAP_NOTE_EXPRESSION_VOLUME, -1, 0, channel, key, ratio};
}

struct MidiEvents {
    const clap_event_midi_t* events{};
    uint32_t count{};
};

uint32_t CLAP_ABI midi_event_count(const clap_input_events_t* events) {
    return static_cast<const MidiEvents*>(events->ctx)->count;
}
const clap_event_header_t* CLAP_ABI midi_event_at(const clap_input_events_t* events, uint32_t index) {
    return &static_cast<const MidiEvents*>(events->ctx)->events[index].header;
}

bool check_sine_audio(const clap_plugin_t* plugin) {
    std::array<float, 640> left{}, right{};
    auto run = [&](uint32_t offset, uint32_t frames, const clap_input_events_t* events) {
        float* buffers[]{left.data() + offset, right.data() + offset};
        clap_audio_buffer_t stereo{buffers, nullptr, 2, 0, 3};
        clap_process_t block{};
        block.frames_count = frames;
        block.audio_outputs = &stereo;
        block.audio_outputs_count = 1;
        block.in_events = events;
        return plugin->process(plugin, &block);
    };
    const std::array<clap_event_midi_t, 3> events{midi_event(2, 0x90, 69, 127), midi_event(8, 0x81, 69, 0),
                                               midi_event(98, 0x90, 69, 0)};
    auto bad = events;
    bad[2].data[1] = 128;
    MidiEvents invalid{bad.data(), static_cast<uint32_t>(bad.size())};
    const clap_input_events_t invalid_input{&invalid, midi_event_count, midi_event_at};
    left[0] = right[0] = 99;
    if (run(0, 128, &invalid_input) != CLAP_PROCESS_ERROR || left[0] != 99 || right[0] != 99) return false;
    MidiEvents values{events.data(), static_cast<uint32_t>(events.size())};
    const clap_input_events_t input{&values, midi_event_count, midi_event_at};
    if (run(0, 128, &input) != CLAP_PROCESS_CONTINUE || run(128, 256, nullptr) != CLAP_PROCESS_CONTINUE ||
        run(384, 256, nullptr) != CLAP_PROCESS_CONTINUE || left != right) return false;
    constexpr double tau = 6.2831853071795864769;
    for (std::size_t i = 0; i < left.size(); ++i) {
        double expected = 0;
        if (i >= 2 && i < 577) {
            const double attack = std::min(1.0, static_cast<double>(i - 1) / 48);
            const double release = i < 98 ? 1 : static_cast<double>(577 - i) / 480;
            expected = 0.25 * attack * release * std::sin(tau * 440.0 * static_cast<double>(i - 2) / 48000.0);
        }
        if (std::abs(left[i] - expected) > 1e-6) return false;
    }
    plugin->reset(plugin);
    return run(0, 2, nullptr) == CLAP_PROCESS_CONTINUE && left[0] == 0 && right[1] == 0;
}

bool check_sine_low_rate(const clap_plugin_t* plugin) {
    const std::array<clap_event_midi_t, 2> events{midi_event(0, 0x90, 127, 127), midi_event(2, 0x90, 69, 127)};
    MidiEvents values{events.data(), static_cast<uint32_t>(events.size())};
    const clap_input_events_t input{&values, midi_event_count, midi_event_at};
    std::array<float, 8> left{}, right{};
    float* buffers[]{left.data(), right.data()};
    clap_audio_buffer_t stereo{buffers, nullptr, 2, 0, 0};
    clap_process_t block{};
    block.frames_count = static_cast<uint32_t>(left.size());
    block.audio_outputs = &stereo;
    block.audio_outputs_count = 1;
    block.in_events = &input;
    return plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE && left == right &&
        left[0] == 0 && left[1] == 0 && left[2] == 0 && left[3] > 0;
}

bool check_sine_pitch_bend(const clap_plugin_t* plugin, bool polyphonic) {
    using portable_dsp::SineVoiceEvent;
    using portable_dsp::SineVoiceEventKind;
    constexpr std::size_t frames = 128;
    constexpr uint32_t split = 64;
    const float level = polyphonic ? .125f : .25f;
    const double raised = 440.0 * std::exp2(2.0 / 12);
    const double lowered = 440.0 * std::exp2(-2.0 / 12);
    std::array<float, frames> left{}, right{}, first{}, second{};
    const auto render = [&](std::size_t start, const clap_event_midi_t* events, uint32_t count) {
        MidiEvents values{events, count};
        const clap_input_events_t input{&values, midi_event_count, midi_event_at};
        float* outputs[]{left.data() + start, right.data() + start};
        clap_audio_buffer_t stereo{outputs, nullptr, 2, 0, 0};
        clap_process_t block{};
        block.frames_count = split;
        block.audio_outputs_count = 1;
        block.audio_outputs = &stereo;
        block.in_events = &input;
        return plugin->process(plugin, &block);
    };
    plugin->reset(plugin);
    const clap_event_midi_t onset[]{
        midi_event(0, 0xe0, 127, 127), midi_event(0, 0x90, 69, 127),
        polyphonic ? midi_event(0, 0x91, 69, 127) : midi_event(0, 0xe2, 0, 64),
        midi_event(32, 0xe2, 0, 0),
    };
    if (render(0, onset, static_cast<uint32_t>(std::size(onset))) != CLAP_PROCESS_CONTINUE) return false;
    left[split] = right[split] = 99;
    const clap_event_midi_t malformed[]{midi_event(0, 0xe0, 0, 0), midi_event(1, 0xe0, 128, 0)};
    if (render(split, malformed, 2) != CLAP_PROCESS_ERROR || left[split] != 99 || right[split] != 99) return false;
    const clap_event_midi_t continuation[]{
        midi_event(0, 0x90, 69, 127), midi_event(8, 0xe0, 0, 64), midi_event(24, 0xe0, 0, 0),
        midi_event(32, 0x80, 69, 0),
    };
    if (render(split, continuation, static_cast<uint32_t>(std::size(continuation))) != CLAP_PROCESS_CONTINUE ||
        left != right) return false;
    portable_dsp::SineVoice bent, untouched;
    const portable_dsp::ProcessSpec spec{48000, frames, 1};
    const SineVoiceEvent expected[]{
        {0, SineVoiceEventKind::note_on, 69, raised, level},
        {split, SineVoiceEventKind::note_on, 69, raised, level},
        {split + 8, SineVoiceEventKind::note_frequency, 69, 440},
        {split + 24, SineVoiceEventKind::note_frequency, 69, lowered},
        {split + 32, SineVoiceEventKind::note_off, 69},
    };
    const SineVoiceEvent steady{0, SineVoiceEventKind::note_on, 197, 440, level};
    if (!bent.prepare(spec, {48, 480}) || !untouched.prepare(spec, {48, 480}) ||
        !bent.process(first.data(), frames, expected, std::size(expected)) ||
        (polyphonic && !untouched.process(second.data(), frames, &steady, 1))) return false;
    for (std::size_t i = 0; i < frames; ++i) {
        if (left[i] != first[i] + second[i]) return false;
    }
    plugin->reset(plugin);
    untouched.reset();
    const auto plain = midi_event(0, 0x90, 69, 127);
    const bool reset_tuning = render(0, &plain, 1) == CLAP_PROCESS_CONTINUE &&
        untouched.process(second.data(), split, &steady, 1) &&
        std::equal(second.begin(), second.begin() + split, left.begin());
    if (!reset_tuning || !polyphonic) return reset_tuning;

    plugin->reset(plugin);
    std::array<clap_event_midi_t, 256> dense{};
    for (uint32_t key = 0; key < 128; ++key) {
        dense[key] = midi_event(0, 0x90, static_cast<uint8_t>(key), 127);
        dense[128 + key] = midi_event(1 + key % 63, 0xe0, 0, key % 2 ? 127 : 0);
    }
    std::stable_sort(dense.begin() + 128, dense.end(), [](const auto& a, const auto& b) {
        return a.header.time < b.header.time;
    });
    return render(0, dense.data(), static_cast<uint32_t>(dense.size())) == CLAP_PROCESS_CONTINUE &&
        std::equal(left.begin(), left.begin() + split, right.begin()) &&
        std::all_of(left.begin(), left.begin() + split, [](float value) { return std::isfinite(value); });
}

bool check_sine_note_expression(const clap_plugin_t* plugin, bool polyphonic) {
    using portable_dsp::SineVoiceEvent;
    using portable_dsp::SineVoiceEventKind;
    constexpr uint32_t frames = 128;
    constexpr uint32_t split = 64;
    const float level = polyphonic ? .125f : .25f;
    const float velocity_level = level * 95.0f / 127.0f;
    const auto note = midi_event(0, 0x90, 69, 95);
    const auto other = midi_event(0, polyphonic ? 0x91 : 0x81, 69, 127);
    const auto volume = [](uint32_t frame, double ratio, int16_t key = 69) {
        return note_volume_event(frame, ratio, 0, key);
    };
    const auto tuning = [](uint32_t frame, double semitones) {
        auto event = note_volume_event(frame, semitones, 0, 69);
        event.expression_id = CLAP_NOTE_EXPRESSION_TUNING;
        return event;
    };
    const auto half = volume(56, .5);
    const auto raise = tuning(60, .5);
    const auto double_gain = volume(64, 2);
    const auto bend = midi_event(64, 0xe0, 127, 127);
    const auto lower = tuning(72, -1);
    const auto half_again = volume(80, .5);
    const auto other_key = volume(81, .25, 68);
    const auto release = midi_event(88, 0x80, 69, 0);
    const auto after_release = volume(96, 4);
    const auto released_tuning = tuning(97, 10);
    const auto retrigger = midi_event(112, 0x90, 69, 95);

    std::array<float, frames> left{}, right{}, combined{}, target{}, steady{};
    using Events = std::initializer_list<const clap_event_header_t*>;
    const auto render = [&](uint32_t offset, uint32_t length, Events events) {
        const clap_input_events_t input{
            &events,
            [](const clap_input_events_t* list) { return static_cast<uint32_t>(static_cast<const Events*>(list->ctx)->size()); },
            [](const clap_input_events_t* list, uint32_t index) { return static_cast<const Events*>(list->ctx)->begin()[index]; },
        };
        float* outputs[]{left.data() + offset, right.data() + offset};
        clap_audio_buffer_t stereo{outputs, nullptr, 2, 0, 0};
        clap_process_t block{};
        block.frames_count = length;
        block.audio_outputs_count = 1;
        block.audio_outputs = &stereo;
        block.in_events = &input;
        return plugin->process(plugin, &block);
    };
    plugin->reset(plugin);
    if (render(0, frames, {&note.header, &other.header, &half.header, &raise.header, &double_gain.header,
                          &bend.header, &lower.header, &half_again.header, &other_key.header, &release.header,
                          &after_release.header, &released_tuning.header, &retrigger.header}) != CLAP_PROCESS_CONTINUE ||
        left != right) return false;
    combined = left;

    plugin->reset(plugin);
    if (render(0, split, {&note.header, &other.header, &half.header, &raise.header}) != CLAP_PROCESS_CONTINUE) return false;
    const auto bad = volume(1, 5);
    const auto discarded_tuning = tuning(0, 3);
    const auto bad_tuning = tuning(1, -121);
    const auto above_nyquist = tuning(1, 120);
    const auto early_release = midi_event(0, 0x80, 69, 0);
    left[split] = right[split] = 99;
    if (render(split, split, {&early_release.header, &bad.header}) != CLAP_PROCESS_ERROR ||
        render(split, split, {&discarded_tuning.header, &bad_tuning.header}) != CLAP_PROCESS_ERROR ||
        render(split, split, {&above_nyquist.header}) != CLAP_PROCESS_ERROR ||
        left[split] != 99 || right[split] != 99) return false;
    auto double_gain_split = double_gain;
    auto bend_split = bend;
    auto lower_split = lower;
    auto half_again_split = half_again;
    auto other_key_split = other_key;
    auto release_split = release;
    auto after_release_split = after_release;
    auto released_tuning_split = released_tuning;
    auto retrigger_split = retrigger;
    for (auto* header : {&double_gain_split.header, &bend_split.header, &lower_split.header, &half_again_split.header,
                         &other_key_split.header, &release_split.header, &after_release_split.header,
                         &released_tuning_split.header, &retrigger_split.header}) header->time -= split;
    if (render(split, split, {&double_gain_split.header, &bend_split.header, &lower_split.header,
                             &half_again_split.header, &other_key_split.header, &release_split.header,
                             &after_release_split.header, &released_tuning_split.header,
                             &retrigger_split.header}) != CLAP_PROCESS_CONTINUE ||
        left != combined || right != combined) return false;

    portable_dsp::SineVoice addressed, unaffected;
    const portable_dsp::ProcessSpec spec{48000, frames, 1};
    const double bent = 440 * std::exp2(2.0 / 12);
    const SineVoiceEvent expected[]{
        {0, SineVoiceEventKind::note_on, 69, 440, velocity_level},
        {56, SineVoiceEventKind::note_gain, 69, 0, velocity_level * .5f},
        {60, SineVoiceEventKind::note_frequency, 69, 440 * std::exp2(.5 / 12)},
        {64, SineVoiceEventKind::note_gain, 69, 0, velocity_level * 2},
        {64, SineVoiceEventKind::note_frequency, 69, bent * std::exp2(.5 / 12)},
        {72, SineVoiceEventKind::note_frequency, 69, bent * std::exp2(-1.0 / 12)},
        {80, SineVoiceEventKind::note_gain, 69, 0, velocity_level * .5f},
        {88, SineVoiceEventKind::note_off, 69},
        {112, SineVoiceEventKind::note_on, 69, bent, velocity_level},
    };
    const SineVoiceEvent extra{0, SineVoiceEventKind::note_on, 197, 440, level};
    if (!addressed.prepare(spec, {48, 480}) || !unaffected.prepare(spec, {48, 480}) ||
        !addressed.process(target.data(), frames, expected, std::size(expected)) ||
        (polyphonic && !unaffected.process(steady.data(), frames, &extra, 1))) return false;
    for (std::size_t i = 0; i < frames; ++i) {
        if (combined[i] != target[i] + steady[i]) return false;
    }
    return true;
}

bool check_sine_output_gain(const clap_plugin_t* plugin) {
    const auto* params = static_cast<const clap_plugin_params_t*>(plugin->get_extension(plugin, CLAP_EXT_PARAMS));
    clap_param_info_t info{};
    double value = -1;
    char text[16]{};
    if (!params || params->count(plugin) != 1 || !params->get_info(plugin, 0, &info) || info.id != 0 ||
        info.default_value != 1 || info.min_value != 0 || info.max_value != 1 ||
        !params->get_value(plugin, info.id, &value) || value != 1 ||
        !params->value_to_text(plugin, info.id, .5, text, sizeof(text)) ||
        !params->text_to_value(plugin, info.id, text, &value) || value != .5 ||
        params->text_to_value(plugin, info.id, "nan", &value)) return false;
    auto flush_values = EventList{event(0, 0), event(0, 1), event(0, .5)};
    const clap_input_events_t flush_input{&flush_values, event_count, get_event};
    params->flush(plugin, &flush_input, nullptr);

    const auto note = midi_event(0, 0x90, 69, 127);
    auto controls = EventList{event(2, .75), event(2, .25), event(5, 0)};
    using BlockEvents = std::array<const clap_event_header_t*, 4>;
    BlockEvents events{&note.header, &controls[0].header, &controls[1].header, &controls[2].header};
    const clap_input_events_t input{&events,
        [](const clap_input_events_t*) -> uint32_t { return 4; },
        [](const clap_input_events_t* list, uint32_t i) { return (*static_cast<const BlockEvents*>(list->ctx))[i]; }};
    std::array<float, 8> left{}, right{};
    float* buffers[]{left.data(), right.data()};
    clap_audio_buffer_t stereo{buffers, nullptr, 2, 0, 0};
    clap_process_t block{};
    block.frames_count = static_cast<uint32_t>(left.size());
    block.audio_outputs = &stereo;
    block.audio_outputs_count = 1;
    block.in_events = &input;
    if (plugin->process(plugin, &block) != CLAP_PROCESS_CONTINUE || left != right ||
        !params->get_value(plugin, info.id, &value) || value != 0) return false;

    constexpr double phase_step = 6.2831853071795864769 * 440.0 / 48000.0;
    for (std::size_t i = 0; i < left.size(); ++i) {
        const auto multiplier = i < 2 ? .5 : (i < 5 ? .25 : 0);
        const double expected = .25 * std::sin(phase_step * i) * (i + 1) / 48 * multiplier;
        if (std::abs(left[i] - expected) > 1e-6) return false;
    }
    controls[2] = event(8, 1);
    const auto previous = left;
    if (plugin->process(plugin, &block) != CLAP_PROCESS_ERROR || left != previous || right != previous ||
        !params->get_value(plugin, info.id, &value) || value != 0) return false;
    block.in_events = nullptr;
    if (plugin->process(plugin, &block) != CLAP_PROCESS_CONTINUE ||
        left != std::array<float, 8>{} || right != left) return false;

    flush_values[2] = event(0, 1);
    params->flush(plugin, &flush_input, nullptr);
    return plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE && left == right &&
        std::abs(left[0] - .25 * std::sin(phase_step * 16) * 17 / 48) < 1e-6;
}

template <bool Polyphonic>
bool check_recalled_sine(const clap_plugin_t* plugin) {
    if (!plugin->activate(plugin, 48000, 1, 64)) return false;
    bool passed = false;
    if (plugin->start_processing(plugin)) {
        const auto on = midi_event(0, 0x90, 69, 127);
        MidiEvents note{&on, 1};
        const clap_input_events_t input{&note, midi_event_count, midi_event_at};
        std::array<float, 64> left{}, right{};
        float* channels[]{left.data(), right.data()};
        clap_audio_buffer_t stereo{channels, nullptr, 2, 0, 0};
        clap_process_t block{};
        block.frames_count = static_cast<uint32_t>(left.size());
        block.audio_outputs = &stereo;
        block.audio_outputs_count = 1;
        passed = plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE && left == std::array<float, 64>{};
        block.in_events = &input;
        constexpr double phase = 6.2831853071795864769 * 440.0 * 55 / 48000.0;
        passed = passed && plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE && left == right &&
            std::abs(left[55] - (Polyphonic ? .0625 : .125) * std::sin(phase)) < 1e-6;
        plugin->stop_processing(plugin);
    }
    plugin->deactivate(plugin);
    return passed;
}

bool check_polyphonic_audio(const clap_plugin_t* plugin) {
    std::array<float, 640> left{}, right{};
    auto run = [&](uint32_t offset, uint32_t frames, const clap_input_events_t* events) {
        float* buffers[]{left.data() + offset, right.data() + offset};
        clap_audio_buffer_t stereo{buffers, nullptr, 2, 0, 0};
        clap_process_t block{};
        block.frames_count = frames;
        block.audio_outputs = &stereo;
        block.audio_outputs_count = 1;
        block.in_events = events;
        return plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE;
    };
    const std::array<clap_event_midi_t, 3> events{
        midi_event(0, 0x90, 69, 127), midi_event(8, 0x90, 76, 127), midi_event(96, 0x80, 76, 0),
    };
    MidiEvents notes{events.data(), static_cast<uint32_t>(events.size())};
    const clap_input_events_t input{&notes, midi_event_count, midi_event_at};
    if (!run(0, 128, &input) || !run(128, 256, nullptr) || !run(384, 256, nullptr) || left != right) return false;
    constexpr double phase = 6.2831853071795864769 * 440.0 / 48000.0;
    const double second_phase = phase * std::exp2(7.0 / 12.0);
    for (std::size_t frame = 0; frame < left.size(); ++frame) {
        const auto attack = std::min(1.0, static_cast<double>(frame + 1) / 48);
        double expected = .125 * attack * std::sin(phase * frame);
        if (frame >= 8 && frame < 575) {
            const auto envelope = frame < 96 ? std::min(1.0, static_cast<double>(frame - 7) / 48)
                                            : static_cast<double>(575 - frame) / 480;
            expected += .125 * envelope * std::sin(second_phase * (frame - 8));
        }
        if (std::abs(left[frame] - expected) > 1e-6) return false;
    }

    plugin->reset(plugin);
    std::array<clap_event_midi_t, 10> at_capacity{};
    for (uint8_t channel = 0; channel < 9; ++channel) {
        at_capacity[channel] = midi_event(0, static_cast<uint8_t>(0x90 | channel), 69, 127);
    }
    at_capacity.back() = midi_event(2, 0x88, 69, 0);
    notes = {at_capacity.data(), static_cast<uint32_t>(at_capacity.size())};
    if (!run(0, 8, &input)) return false;
    for (std::size_t frame = 0; frame < 8; ++frame) {
        const auto expected = std::sin(phase * frame) * (frame + 1) / 48;
        if (std::abs(left[frame] - expected) > 1e-6 || left[frame] != right[frame]) return false;
    }
    return true;
}

bool check_native_note_lifecycle(const clap_plugin_t* plugin) {
    using portable_dsp::SineVoiceEvent;
    using portable_dsp::SineVoiceEventKind;
    using Events = std::initializer_list<const clap_event_header_t*>;
    constexpr uint32_t frames = 64;
    const auto note = [](uint32_t frame, uint16_t type, int32_t id, int16_t channel = 0, int16_t key = 69) {
        return clap_event_note_t{{sizeof(clap_event_note_t), frame, CLAP_CORE_EVENT_SPACE_ID, type, 0},
                                id, 0, channel, key, type == CLAP_EVENT_NOTE_ON ? 1.0 : 0.0};
    };
    const auto first = note(0, CLAP_EVENT_NOTE_ON, 7);
    const auto second = note(0, CLAP_EVENT_NOTE_ON, 9);
    auto tune = note_volume_event(12, 1, -1, -1);
    tune.note_id = 7;
    tune.expression_id = CLAP_NOTE_EXPRESSION_TUNING;
    auto volume = note_volume_event(12, .5, 0, 69);
    volume.note_id = 9;
    auto inaudible = tune;
    inaudible.header.time = 20;
    inaudible.value = 120;
    const auto off = note(32, CLAP_EVENT_NOTE_OFF, 7, -1, -1);
    const auto choke = note(16, CLAP_EVENT_NOTE_CHOKE, 9);

    struct Received {
        std::array<clap_event_note_t, 16> events{};
        std::size_t count{};
        bool blocked{};
    } received;
    const clap_output_events_t output{
        &received, [](const clap_output_events_t* list, const clap_event_header_t* header) {
            auto& sink = *static_cast<Received*>(list->ctx);
            if (sink.blocked || sink.count == sink.events.size() || header->type != CLAP_EVENT_NOTE_END ||
                header->size != sizeof(clap_event_note_t)) return false;
            sink.events[sink.count++] = *reinterpret_cast<const clap_event_note_t*>(header);
            return true;
        },
    };
    std::array<float, frames> left{}, right{};
    const auto render_block = [&](Events events, uint32_t length, uint32_t offset) {
        const clap_input_events_t input{
            &events,
            [](const clap_input_events_t* list) { return static_cast<uint32_t>(static_cast<const Events*>(list->ctx)->size()); },
            [](const clap_input_events_t* list, uint32_t index) { return static_cast<const Events*>(list->ctx)->begin()[index]; },
        };
        float* buffers[]{left.data() + offset, right.data() + offset};
        clap_audio_buffer_t stereo{buffers, nullptr, 2, 0, 0};
        clap_process_t block{};
        block.frames_count = length;
        block.audio_outputs = &stereo;
        block.audio_outputs_count = 1;
        block.in_events = &input;
        block.out_events = &output;
        return plugin->process(plugin, &block);
    };
    const auto render = [&](Events events) { return render_block(events, frames, 0); };
    const auto ended = [&](std::size_t index, int32_t id, uint32_t frame) {
        const auto& event = received.events[index];
        return event.note_id == id && event.header.time == frame &&
               event.port_index == 0 && event.channel == 0 && event.key == 69;
    };
    plugin->reset(plugin);
    auto invalid = tune;
    invalid.value = 121;
    auto truncated = tune;
    truncated.header.size = sizeof(clap_event_header_t);
    left[0] = right[0] = 99;
    if (render({&first.header, &truncated.header}) != CLAP_PROCESS_ERROR ||
        left[0] != 99 || right[0] != 99 || received.count != 0) return false;
    if (render({&first.header, &second.header, &tune.header, &volume.header, &invalid.header, &inaudible.header, &off.header})
            != CLAP_PROCESS_CONTINUE ||
        received.count != 0 || left != right) return false;

    portable_dsp::SineVoice first_voice, second_voice;
    const portable_dsp::ProcessSpec spec{48000, frames, 1};
    if (!first_voice.prepare(spec, {48, 480}) || !second_voice.prepare(spec, {48, 480})) return false;
    const SineVoiceEvent first_expected[]{
        {0, SineVoiceEventKind::note_on, 7, 440, .125f},
        {12, SineVoiceEventKind::note_frequency, 7, 440 * std::exp2(1.0 / 12)},
        {32, SineVoiceEventKind::note_off, 7},
    };
    const SineVoiceEvent second_expected[]{
        {0, SineVoiceEventKind::note_on, 9, 440, .125f},
        {12, SineVoiceEventKind::note_gain, 9, 0, .0625f},
    };
    std::array<float, frames> a{}, b{};
    const auto matches_mix = [&] {
        for (std::size_t i = 0; i < frames; ++i) if (left[i] != a[i] + b[i]) return false;
        return left == right;
    };
    if (!first_voice.process(a.data(), frames, first_expected, std::size(first_expected)) ||
        !second_voice.process(b.data(), frames, second_expected, std::size(second_expected)) || !matches_mix()) {
        return false;
    }
    const SineVoiceEvent kill{16, SineVoiceEventKind::note_choke, 9};
    received.blocked = true;
    if (render({&choke.header}) != CLAP_PROCESS_CONTINUE || received.count != 0 ||
        !first_voice.process(a.data(), frames, nullptr, 0) || !second_voice.process(b.data(), frames, &kill, 1) ||
        !matches_mix()) return false;
    received.blocked = false;
    if (render({}) != CLAP_PROCESS_CONTINUE || received.count != 1 || !ended(0, 9, 0)) return false;
    for (int i = 3; i < 8; ++i) {
        if (render({}) != CLAP_PROCESS_CONTINUE || received.count != 1) return false;
    }
    if (render({}) != CLAP_PROCESS_CONTINUE || received.count != 2 || !ended(1, 7, 0) ||
        std::any_of(left.begin(), left.end(), [](float sample) { return sample != 0; })) return false;

    std::array<clap_event_note_t, 9> stacked{};
    for (std::size_t i = 0; i < stacked.size(); ++i) stacked[i] = note(0, CLAP_EVENT_NOTE_ON, 10 + i);
    stacked[0].velocity = 0;
    if (render({&stacked[0].header, &stacked[1].header, &stacked[2].header, &stacked[3].header, &stacked[4].header,
                &stacked[5].header, &stacked[6].header, &stacked[7].header, &stacked[8].header}) != CLAP_PROCESS_CONTINUE ||
        received.count != 3 || !ended(2, 18, 0)) return false;
    const auto all = note(0, CLAP_EVENT_NOTE_CHOKE, -1, -1, -1);
    if (render({&all.header}) != CLAP_PROCESS_CONTINUE || received.count != 11) return false;
    for (std::size_t i = 0; i < 8; ++i) if (!ended(i + 3, 10 + i, 0)) return false;
    if (std::any_of(left.begin(), left.end(), [](float sample) { return sample != 0; })) return false;

    // Start the second voice with the frame's last valid gain and tuning, keeping its attack.
    // The wildcard gain also reaches the already-held first voice at this frame.
    auto start_second = note(16, CLAP_EVENT_NOTE_ON, 9);
    auto initial_tune = tune;
    initial_tune.header.time = 16;
    initial_tune.note_id = 9;
    auto shared_gain = note_volume_event(16, .5, -1, -1);
    auto initial_gain = volume;
    initial_gain.header.time = 16;
    initial_gain.value = .25;
    auto invalid_initial = initial_gain;
    invalid_initial.value = 5;
    plugin->reset(plugin);
    if (render({&first.header, &initial_tune.header, &shared_gain.header, &start_second.header,
                &initial_gain.header, &invalid_initial.header}) != CLAP_PROCESS_CONTINUE) return false;
    const auto whole = left;
    first_voice.reset();
    second_voice.reset();
    const SineVoiceEvent first_with_gain[]{
        {0, SineVoiceEventKind::note_on, 7, 440, .125f},
        {16, SineVoiceEventKind::note_gain, 7, 0, .0625f},
    };
    const SineVoiceEvent second_with_expression{
        16, SineVoiceEventKind::note_on, 9, 440 * std::exp2(1.0 / 12), .03125f,
    };
    if (!first_voice.process(a.data(), frames, first_with_gain, std::size(first_with_gain)) ||
        !second_voice.process(b.data(), frames, &second_with_expression, 1) || !matches_mix()) return false;

    plugin->reset(plugin);
    if (render_block({&first.header}, 16, 0) != CLAP_PROCESS_CONTINUE) return false;
    for (auto* header : {&start_second.header, &initial_tune.header, &shared_gain.header,
                         &initial_gain.header, &invalid_initial.header}) header->time = 0;
    if (render_block({&start_second.header, &initial_tune.header, &shared_gain.header, &initial_gain.header,
                      &invalid_initial.header}, frames - 16, 16) != CLAP_PROCESS_CONTINUE ||
        left != whole || right != whole || received.count != 11) return false;
    const auto stop_both = note(63, CLAP_EVENT_NOTE_CHOKE, -1, -1, -1);
    return render({&stop_both.header}) == CLAP_PROCESS_CONTINUE && left.back() == 0 && right.back() == 0 &&
           received.count == 13 && ended(11, 7, 63) && ended(12, 9, 63);
}

enum class NativeRender { check, pcm, audition };

bool check_native_note_stream(const clap_plugin_t* plugin, NativeRender render) {
    using portable_dsp::SineVoiceEvent;
    using portable_dsp::SineVoiceEventKind;
    const bool audition = render == NativeRender::audition;
    const uint32_t stretch = audition ? 384 : 1;
    const auto at = [stretch](uint32_t frame) { return frame * stretch; };
    const uint32_t final_on = audition ? at(96) : 544;
    const uint32_t final_choke = audition ? at(160) : 608;
    const uint32_t frames = audition ? at(176) : 640;
    constexpr auto rate = 48000.0;
    constexpr float level = .125f;
    const auto gate = [](uint32_t frame, uint16_t type, int32_t id, int16_t channel = 0, int16_t key = 69) {
        return clap_event_note_t{{sizeof(clap_event_note_t), frame, CLAP_CORE_EVENT_SPACE_ID, type, 0},
                                id, 0, channel, key, type == CLAP_EVENT_NOTE_ON ? 1.0 : 0.0};
    };
    const auto a = gate(0, CLAP_EVENT_NOTE_ON, 10);
    const auto b = gate(at(16), CLAP_EVENT_NOTE_ON, 11);
    const auto c = gate(at(32), CLAP_EVENT_NOTE_ON, 12, 1, 76);
    const auto d = gate(at(32), CLAP_EVENT_NOTE_ON, 14);
    const auto e = gate(final_on, CLAP_EVENT_NOTE_ON, 13);
    const auto off_a = gate(at(64), CLAP_EVENT_NOTE_OFF, 10);
    const auto off_b = gate(at(64), CLAP_EVENT_NOTE_OFF, 11);
    const auto choke_c = gate(at(80), CLAP_EVENT_NOTE_CHOKE, 12, 1, 76);
    const auto choke_d = gate(at(80), CLAP_EVENT_NOTE_CHOKE, 14);
    const auto choke_e = gate(final_choke, CLAP_EVENT_NOTE_CHOKE, 13);
    auto gain_a = note_volume_event(at(16), .5, 0, 69);
    gain_a.note_id = 10;
    auto tune_b = note_volume_event(at(16), 1, 0, 69);
    tune_b.expression_id = CLAP_NOTE_EXPRESSION_TUNING;
    tune_b.note_id = 11;
    auto retune_b = tune_b;
    retune_b.header.time = at(48);
    retune_b.value = .5;
    auto gain_e = note_volume_event(final_on, .5, 0, 69);
    gain_e.note_id = 13;
    constexpr std::size_t stream_size = 14;
    const std::array<const clap_event_header_t*, stream_size> stream{
        &a.header, &tune_b.header, &b.header, &gain_a.header, &c.header, &d.header,
        &retune_b.header, &off_a.header, &off_b.header, &choke_c.header, &choke_d.header,
        &e.header, &gain_e.header, &choke_e.header,
    };

    const SineVoiceEvent voice_a[]{
        {0, SineVoiceEventKind::note_on, 10, 440, level},
        {at(16), SineVoiceEventKind::note_gain, 10, 0, level * .5f},
        {at(64), SineVoiceEventKind::note_off, 10},
    };
    const SineVoiceEvent voice_b[]{
        {at(16), SineVoiceEventKind::note_on, 11, 440 * std::exp2(1.0 / 12), level},
        {at(48), SineVoiceEventKind::note_frequency, 11, 440 * std::exp2(.5 / 12)},
        {at(64), SineVoiceEventKind::note_off, 11},
    };
    const SineVoiceEvent voice_c[]{
        {at(32), SineVoiceEventKind::note_on, 12, 440 * std::exp2(7.0 / 12), level},
        {at(80), SineVoiceEventKind::note_choke, 12},
    };
    const SineVoiceEvent voice_d[]{
        {at(32), SineVoiceEventKind::note_on, 14, 440, level},
        {at(80), SineVoiceEventKind::note_choke, 14},
    };
    const SineVoiceEvent voice_e[]{
        {final_on, SineVoiceEventKind::note_on, 13, 440, level * .5f},
        {final_choke, SineVoiceEventKind::note_choke, 13},
    };
    std::vector<float> expected(frames), scratch(frames);
    const auto mix = [&](const auto& events) {
        portable_dsp::SineVoice voice;
        if (!voice.prepare({rate, frames, 1}, {48, 480}) ||
            !voice.process(scratch.data(), frames, events, std::size(events))) return false;
        for (std::size_t i = 0; i < frames; ++i) expected[i] += scratch[i];
        return true;
    };
    if (!mix(voice_a) || !mix(voice_b) || !mix(voice_c) || !mix(voice_d) || !mix(voice_e)) return false;

    struct Capture {
        std::array<clap_event_note_t, 5> ends{};
        std::size_t count{};
        uint32_t start{};
        uint32_t block_frames{};
        bool reject_second_at_choke{};
        bool refused{};
    };
    struct Input {
        // Each CLAP event receives a timestamp relative to its current callback.
        std::array<clap_event_note_t, stream_size> gates{};
        std::array<clap_event_note_expression_t, stream_size> expressions{};
        std::array<const clap_event_header_t*, stream_size> headers{};
        uint32_t count{};
    };
    const auto compare = [&](const std::vector<uint32_t>& sizes, bool backpressure, bool report = false) {
        std::vector<float> left(frames), right(frames);
        Capture capture{};
        capture.reject_second_at_choke = backpressure;
        const clap_output_events_t output{
            &capture, [](const clap_output_events_t* list, const clap_event_header_t* header) {
                auto& sink = *static_cast<Capture*>(list->ctx);
                if (header->type != CLAP_EVENT_NOTE_END || header->size != sizeof(clap_event_note_t) ||
                    header->time >= sink.block_frames || sink.count == sink.ends.size()) return false;
                if (sink.reject_second_at_choke && sink.start == 80 && sink.count == 1) {
                    sink.refused = true;
                    return false;
                }
                auto& event = sink.ends[sink.count++];
                event = *reinterpret_cast<const clap_event_note_t*>(header);
                event.header.time += sink.start;
                return true;
            },
        };
        plugin->reset(plugin);
        std::size_t next = 0;
        for (const auto length : sizes) {
            if (length > frames - capture.start) return false;
            Input staged;
            while (next < stream.size() && stream[next]->time < capture.start + length) {
                const auto* header = stream[next++];
                const auto i = staged.count++;
                if (header->type == CLAP_EVENT_NOTE_EXPRESSION) {
                    auto& event = staged.expressions[i];
                    event = *reinterpret_cast<const clap_event_note_expression_t*>(header);
                    event.header.time -= capture.start;
                    staged.headers[i] = &event.header;
                } else {
                    auto& event = staged.gates[i];
                    event = *reinterpret_cast<const clap_event_note_t*>(header);
                    event.header.time -= capture.start;
                    staged.headers[i] = &event.header;
                }
            }
            const clap_input_events_t input{
                &staged,
                [](const clap_input_events_t* list) { return static_cast<const Input*>(list->ctx)->count; },
                [](const clap_input_events_t* list, uint32_t i) { return static_cast<const Input*>(list->ctx)->headers[i]; },
            };
            float* buffers[]{left.data() + capture.start, right.data() + capture.start};
            clap_audio_buffer_t stereo{buffers, nullptr, 2, 0, 0};
            clap_process_t block{};
            block.frames_count = length;
            block.audio_outputs_count = 1;
            block.audio_outputs = &stereo;
            block.in_events = &input;
            block.out_events = &output;
            capture.block_frames = length;
            if (plugin->process(plugin, &block) != CLAP_PROCESS_CONTINUE) return false;
            capture.start += length;
        }
        const auto release_end = at(64) + 480;
        const auto times = audition ? std::array{release_end, release_end, at(80), at(80), final_choke} :
            std::array{at(80), backpressure ? 96u : at(80), release_end, release_end, final_choke};
        const auto originals = audition ? std::array{a, b, c, d, e} : std::array{c, d, a, b, e};
        if (capture.start != frames || next != stream.size() || capture.count != originals.size() ||
            capture.refused != backpressure || left != expected || right != expected) return false;
        for (std::size_t i = 0; i < originals.size(); ++i) {
            const auto& actual = capture.ends[i];
            const auto& original = originals[i];
            if (actual.header.time != times[i] || actual.note_id != original.note_id ||
                actual.port_index != original.port_index || actual.channel != original.channel ||
                actual.key != original.key) return false;
        }
        if (report) {
            std::printf("{\"sampleRateHz\":48000,\"channels\":2,\"frames\":%u", frames);
            for (const auto bits : {16, 24}) {
                std::printf(",\"pcm%d\":[", bits);
                const long scale = 1L << (bits - 1);
                const auto pcm = [scale](float sample) {
                    return std::clamp(std::lround(static_cast<double>(sample) * scale), -scale, scale - 1);
                };
                for (std::size_t i = 0; i < left.size(); ++i) {
                    std::printf("%s%ld,%ld", i == 0 ? "" : ",", pcm(left[i]), pcm(right[i]));
                }
                std::printf("]");
            }
            std::puts("}");
        }
        return true;
    };
    if (audition) {
        constexpr std::array<uint32_t, 3> pattern{257, 509, 127};
        std::vector<uint32_t> sizes;
        for (uint32_t left = frames; left != 0;) {
            const auto length = std::min(left, pattern[sizes.size() % pattern.size()]);
            sizes.push_back(length);
            left -= length;
        }
        return compare(sizes, false, true);
    }
    return compare({640}, false) &&
           compare({16, 16, 32, 16, 16, 128, 256, 64, 64, 32}, false) &&
           compare({16, 16, 32, 16, 16, 128, 256, 64, 64, 32}, true) &&
           compare({77, 173, 240, 53, 2, 33, 62}, false, render == NativeRender::pcm);
}

bool test_sine_plugin(const clap_plugin_entry_t& entry, bool polyphonic, bool native = false,
                      NativeRender render = NativeRender::check) {
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    if (!factory || factory->get_plugin_count(factory) != 1) return false;
    const auto* descriptor = factory->get_plugin_descriptor(factory, 0);
    ParameterNotices notices;
    const clap_host_t host{CLAP_VERSION, &notices, "Portable DSP instrument test", "OSTF contributors", "", "0.1",
                           host_extension, host_request, host_request, host_request};
    const auto destroy = [](const clap_plugin_t* p) { p->destroy(p); };
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> plugin(
        descriptor ? factory->create_plugin(factory, &host, descriptor->id) : nullptr, destroy);
    const auto* expected_id = native ? "org.ostf.portable-dsp.sine-clap-notes-preview" :
        polyphonic ? "org.ostf.portable-dsp.sine-poly-preview" : "org.ostf.portable-dsp.sine-preview";
    if (!plugin || std::strcmp(descriptor->id, expected_id) != 0 || !plugin->init(plugin.get())) return false;
    const auto* audio = static_cast<const clap_plugin_audio_ports_t*>(plugin->get_extension(plugin.get(), CLAP_EXT_AUDIO_PORTS));
    const auto* notes = static_cast<const clap_plugin_note_ports_t*>(plugin->get_extension(plugin.get(), CLAP_EXT_NOTE_PORTS));
    clap_audio_port_info_t output{};
    clap_note_port_info_t input{};
    if (!audio || !notes || audio->count(plugin.get(), true) != 0 || audio->count(plugin.get(), false) != 1 ||
        !audio->get(plugin.get(), 0, false, &output) || output.channel_count != 2 || output.in_place_pair != CLAP_INVALID_ID ||
        notes->count(plugin.get(), true) != 1 || notes->count(plugin.get(), false) != 0 ||
        !notes->get(plugin.get(), 0, true, &input) ||
        input.preferred_dialect != (native ? CLAP_NOTE_DIALECT_CLAP : CLAP_NOTE_DIALECT_MIDI) ||
        input.supported_dialects != input.preferred_dialect) return false;
    if (native) {
        if (!plugin->activate(plugin.get(), 48000, 1, 640)) return false;
        const bool passed = plugin->start_processing(plugin.get()) &&
                            check_native_note_lifecycle(plugin.get()) && check_native_note_stream(plugin.get(), render);
        plugin->stop_processing(plugin.get());
        plugin->deactivate(plugin.get());
        return passed;
    }
    for (double rate : {48000.0, 8000.0}) {
        if (!plugin->activate(plugin.get(), rate, 1, 256)) return false;
        bool passed = false;
        if (plugin->start_processing(plugin.get())) {
            if (rate == 8000.0) {
                passed = check_sine_low_rate(plugin.get());
            } else if (polyphonic) {
                passed = check_polyphonic_audio(plugin.get());
            } else {
                passed = check_sine_audio(plugin.get()) && check_sine_output_gain(plugin.get());
            }
            if (rate == 48000.0 && passed) {
                passed = check_sine_pitch_bend(plugin.get(), polyphonic) &&
                         check_sine_note_expression(plugin.get(), polyphonic);
            }
            plugin->stop_processing(plugin.get());
        }
        plugin->deactivate(plugin.get());
        if (!passed) return false;
    }
    const auto* params = static_cast<const clap_plugin_params_t*>(plugin->get_extension(plugin.get(), CLAP_EXT_PARAMS));
    if (!params) return false;
    EventList changes{event(0, 0), event(0, 1), event(0, .5)};
    const clap_input_events_t flush_input{&changes, event_count, get_event};
    params->flush(plugin.get(), &flush_input, nullptr);
    return check_state(*factory, host, plugin.get(), polyphonic ? 'P' : 'S',
                       polyphonic ? check_recalled_sine<true> : check_recalled_sine<false>);
}

struct BlockTiming {
    double median;
    double p95;
    double p99;
    double maximum;
    std::size_t over_period;
};

void report_block_timing(const char* name, const BlockTiming& timing) {
    std::printf("%s,%.3f,%.3f,%.3f,%.3f,%zu\n",
                name, timing.median, timing.p95, timing.p99, timing.maximum, timing.over_period);
}

template <typename Call>
bool measure_blocks(Call process, double period_us, BlockTiming& result) {
    constexpr std::size_t count = 20000;
    for (std::size_t i = 0; i < 128; ++i) if (!process()) return false;
    std::vector<double> elapsed(count);
    for (auto& duration : elapsed) {
        const auto start = std::chrono::steady_clock::now();
        if (!process()) return false;
        duration = std::chrono::duration<double, std::micro>(std::chrono::steady_clock::now() - start).count();
    }
    std::sort(elapsed.begin(), elapsed.end());
    result = {(elapsed[count / 2 - 1] + elapsed[count / 2]) / 2, elapsed[count * 95 / 100 - 1],
              elapsed[count * 99 / 100 - 1], elapsed.back(),
              static_cast<std::size_t>(elapsed.end() - std::upper_bound(elapsed.begin(), elapsed.end(), period_us))};
    return true;
}

bool benchmark_sidechain(const clap_plugin_t* plugin, double rate, uint32_t frames, bool automate) {
    portable_dsp::Compressor reference;
    const auto release_frames = static_cast<std::size_t>(std::ceil(rate / 20.0));
    if (!reference.prepare({rate, frames, 2}, {-18, 4, 0, 0, release_frames, 0})) return false;
    std::vector<float> left(frames), right(frames), detector(frames);
    std::vector<float> direct_left(frames), direct_right(frames), clap_left(frames), clap_right(frames);
    for (uint32_t frame = 0; frame < frames; ++frame) {
        left[frame] = frame % 2 == 0 ? 0.5f : -0.25f;
        right[frame] = -left[frame] * 0.5f;
        detector[frame] = frame < (frames + 1) / 2 ? 0.75f : 0.0f;
    }
    const auto original_left = left, original_right = right, original_detector = detector;
    const float* ref_inputs[]{left.data(), right.data()};
    const float* ref_detector[]{detector.data()};
    float* ref_outputs[]{direct_left.data(), direct_right.data()};
    float* clap_program[]{left.data(), right.data()}, *clap_detector[]{detector.data()};
    float* clap_outputs[]{clap_left.data(), clap_right.data()};
    clap_audio_buffer_t inputs[]{{clap_program, nullptr, 2, 0, 0}, {clap_detector, nullptr, 1, 0, 0}};
    clap_audio_buffer_t output{clap_outputs, nullptr, 2, 0, 0};
    clap_process_t block{};
    block.steady_time = -1;
    block.frames_count = frames;
    block.audio_inputs = inputs;
    block.audio_outputs = &output;
    block.audio_inputs_count = 2;
    block.audio_outputs_count = 1;
    const auto change_frame = frames / 4;
    const std::array<portable_dsp::CompressorCurveEvent, 2> curve{{{0, -18, 4}, {change_frame, -24, 6}}};
    using CurveParameters = std::array<clap_event_param_value_t, 4>;
    CurveParameters parameters{event(0, -18), event(0, 4), event(change_frame, -24), event(change_frame, 6)};
    parameters[1].param_id = parameters[3].param_id = 1;
    const clap_input_events_t automation{
        &parameters,
        [](const clap_input_events_t*) -> uint32_t { return 4; },
        [](const clap_input_events_t* list, uint32_t index) -> const clap_event_header_t* {
            return &(*static_cast<const CurveParameters*>(list->ctx))[index].header;
        },
    };
    if (automate) block.in_events = &automation;
    const auto run_direct = [&] {
        return reference.process_sidechain_planar(ref_inputs, ref_outputs, frames, 2, ref_detector, 1,
                                                 automate ? curve.data() : nullptr, automate ? curve.size() : 0);
    };
    const auto run_clap = [&] { return plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE; };
    const auto matches = [&] { return direct_left == clap_left && direct_right == clap_right; };
    if (!run_direct() || !run_clap() || !matches() || std::abs(direct_left[0]) >= std::abs(left[0])) return false;
    if (automate) {
        const double key_db = 20 * std::log10(0.75);
        const auto gain = [&](const portable_dsp::CompressorCurveEvent& value) {
            return std::pow(10.0, -(1 - 1 / value.ratio) * (key_db - value.threshold_db) / 20);
        };
        if (std::abs(direct_left[change_frame - 1] - left[change_frame - 1] * gain(curve[0])) > 1e-7 ||
            std::abs(direct_left[change_frame] - left[change_frame] * gain(curve[1])) > 1e-7) return false;
    }
    for (int block_index = 0; block_index < 32; ++block_index) {
        if (!run_direct() || !run_clap() || !matches()) return false;
    }

    const double period_us = frames * 1000000.0 / rate;
    BlockTiming direct{}, module{};
    if (!measure_blocks(run_direct, period_us, direct) || !measure_blocks(run_clap, period_us, module) ||
        !matches() || left != original_left || right != original_right || detector != original_detector) return false;
    std::puts("case,median_us,p95_us,p99_us,max_us,over_period");
    report_block_timing(automate ? "direct-sidechain-automation" : "direct-sidechain", direct);
    report_block_timing(automate ? "clap-sidechain-automation" : "clap-sidechain", module);
    return true;
}

enum class SineBenchmark { active, bends, note_volume };

bool benchmark_sine_pool(const clap_plugin_entry_t& entry, SineBenchmark scenario) {
    constexpr uint32_t frames = 256;
    constexpr std::size_t voices = 8;
    constexpr double rate = 48000;
    constexpr double period_us = frames * 1000000.0 / rate;
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    const auto* descriptor = factory ? factory->get_plugin_descriptor(factory, 0) : nullptr;
    if (!descriptor || std::strcmp(descriptor->id, "org.ostf.portable-dsp.sine-poly-preview") != 0) return false;
    const clap_host_t host{CLAP_VERSION, nullptr, "Portable DSP timing probe", "OSTF contributors", "", "0.1",
                           nullptr, host_request, host_request, host_request};
    const auto destroy = [](const clap_plugin_t* p) { p->destroy(p); };
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> plugin(
        factory->create_plugin(factory, &host, descriptor->id), destroy);
    if (!plugin || !plugin->init(plugin.get()) || !plugin->activate(plugin.get(), rate, frames, frames)) return false;
    if (!plugin->start_processing(plugin.get())) {
        plugin->deactivate(plugin.get());
        return false;
    }

    portable_dsp::SineVoicePool pool;
    bool passed = pool.prepare({rate, frames, 2}, {{48, 480}, voices, 256, 16384,
                               portable_dsp::SineVoiceLimitBehavior::drop_note_on});
    std::array<float, frames> left{}, right{}, direct_left{}, direct_right{};
    float* outputs[]{left.data(), right.data()};
    float* direct_outputs[]{direct_left.data(), direct_right.data()};
    clap_audio_buffer_t stereo{outputs, nullptr, 2, 0, 0};
    clap_process_t block{};
    block.frames_count = frames;
    block.audio_outputs = &stereo;
    block.audio_outputs_count = 1;
    const auto run_plugin = [&] { return plugin->process(plugin.get(), &block) == CLAP_PROCESS_CONTINUE; };
    const auto run_direct = [&] { return pool.process_planar(direct_outputs, frames, 2); };
    BlockTiming idle_direct{}, idle_module{}, active_direct{}, active_module{};
    passed = passed && measure_blocks(run_direct, period_us, idle_direct) && measure_blocks(run_plugin, period_us, idle_module) &&
        left == direct_left && right == direct_right;

    std::array<clap_event_midi_t, voices> midi{};
    std::array<portable_dsp::SineVoiceEvent, voices> native{};
    std::array<uint8_t, voices> keys{};
    for (uint8_t channel = 0; channel < voices; ++channel) {
        keys[channel] = scenario == SineBenchmark::note_volume ? static_cast<uint8_t>(69 + channel) : 69;
        midi[channel] = midi_event(0, static_cast<uint8_t>(0x90 | channel), keys[channel], 127);
        const auto frequency = 440.0 * std::exp2((static_cast<double>(keys[channel]) - 69.0) / 12.0);
        native[channel] = {0, portable_dsp::SineVoiceEventKind::note_on,
                           static_cast<uint32_t>(channel) * 128 + keys[channel], frequency, .125f};
    }
    MidiEvents notes{midi.data(), static_cast<uint32_t>(midi.size())};
    const clap_input_events_t onset{&notes, midi_event_count, midi_event_at};
    block.in_events = &onset;
    passed = passed && pool.process_planar(direct_outputs, frames, 2, native.data(), native.size()) &&
        run_plugin() && left == direct_left && right == direct_right;
    block.in_events = nullptr;
    passed = passed && measure_blocks(run_direct, period_us, active_direct) && measure_blocks(run_plugin, period_us, active_module) &&
        left == direct_left && right == direct_right;
    BlockTiming event_direct{}, event_module{};
    const auto compare_and_measure = [&](const clap_input_events_t& event_input, const auto& expected) {
        block.in_events = &event_input;
        const auto run_direct_events = [&] {
            return pool.process_planar(direct_outputs, frames, 2, expected.data(), expected.size());
        };
        bool matches = true;
        for (uint32_t i = 0; i < 128 && matches; ++i) {
            matches = run_direct_events() && run_plugin() && left == direct_left && right == direct_right;
        }
        const bool measured = matches && measure_blocks(run_direct_events, period_us, event_direct) &&
            measure_blocks(run_plugin, period_us, event_module) && left == direct_left && right == direct_right;
        block.in_events = nullptr;
        return measured;
    };
    if (passed && scenario == SineBenchmark::bends) {
        constexpr uint32_t bend_interval = 16;
        constexpr auto bend_count = (frames / bend_interval) * voices;
        std::array<clap_event_midi_t, bend_count> pitch_bends{};
        std::array<portable_dsp::SineVoiceEvent, bend_count> retune{};
        std::size_t index = 0;
        for (uint32_t frame = 0; frame < frames; frame += bend_interval) {
            const bool raised = frame % (2 * bend_interval) == 0;
            const double hz = 440 * std::exp2((raised ? 2.0 : -2.0) / 12);
            const uint8_t wire = raised ? 127 : 0;
            for (uint32_t channel = 0; channel < voices; ++channel) {
                pitch_bends[index] = midi_event(frame, static_cast<uint8_t>(0xe0 | channel), wire, wire);
                retune[index++] = {frame, portable_dsp::SineVoiceEventKind::note_frequency, channel * 128 + 69, hz};
            }
        }
        MidiEvents bends{pitch_bends.data(), static_cast<uint32_t>(pitch_bends.size())};
        const clap_input_events_t bend_input{&bends, midi_event_count, midi_event_at};
        passed = compare_and_measure(bend_input, retune);
    }
    if (passed && scenario == SineBenchmark::note_volume) {
        constexpr uint32_t volume_interval = 16;
        constexpr auto volume_count = (frames / volume_interval) * voices;
        using VolumeEvents = std::array<clap_event_note_expression_t, volume_count>;
        VolumeEvents volume{};
        std::array<portable_dsp::SineVoiceEvent, volume_count> gain{};
        std::size_t index = 0;
        for (uint32_t frame = 0; frame < frames; frame += volume_interval) {
            for (uint32_t channel = 0; channel < voices; ++channel) {
                const float ratio = (frame / volume_interval + channel) % 2 == 0 ? .5f : 2.0f;
                volume[index] = note_volume_event(frame, ratio, static_cast<int16_t>(channel), keys[channel]);
                gain[index++] = {frame, portable_dsp::SineVoiceEventKind::note_gain, channel * 128 + keys[channel],
                                 0, .125f * ratio};
            }
        }
        const clap_input_events_t volume_input{
            &volume,
            [](const clap_input_events_t* list) -> uint32_t {
                return static_cast<uint32_t>(static_cast<const VolumeEvents*>(list->ctx)->size());
            },
            [](const clap_input_events_t* list, uint32_t i) -> const clap_event_header_t* {
                return &(*static_cast<const VolumeEvents*>(list->ctx))[i].header;
            },
        };
        passed = compare_and_measure(volume_input, gain);
    }
    plugin->stop_processing(plugin.get());
    plugin->deactivate(plugin.get());
    if (!passed) return false;

    std::puts("case,median_us,p95_us,p99_us,max_us,over_period");
    report_block_timing("direct-idle", idle_direct);
    report_block_timing("clap-idle", idle_module);
    report_block_timing("direct-eight-voices", active_direct);
    report_block_timing("clap-eight-voices", active_module);
    if (scenario == SineBenchmark::bends) {
        report_block_timing("direct-eight-voices-128-bends", event_direct);
        report_block_timing("clap-eight-voices-128-bends", event_module);
    } else if (scenario == SineBenchmark::note_volume) {
        report_block_timing("direct-eight-voices-128-volumes", event_direct);
        report_block_timing("clap-eight-voices-128-volumes", event_module);
    }
    return true;
}

}  // namespace

int main(int argc, char** argv) {
    const bool signal_switch = argc == 3 && std::strcmp(argv[2], "--switch-session") == 0;
    const bool level_choice = argc == 3 && std::strcmp(argv[2], "--choice-session") == 0;
    const bool automation = argc == 3 && std::strcmp(argv[2], "--automation-session") == 0;
    const bool automation_seek = argc == 3 && std::strcmp(argv[2], "--automation-seek") == 0;
    const auto session = signal_switch ? GainSession::signal_switch : level_choice ? GainSession::level_choice :
        automation_seek ? GainSession::automation_seek : automation ? GainSession::automation :
        argc == 3 && std::strcmp(argv[2], "--parameter-session") == 0 ? GainSession::gain :
        argc == 3 && std::strcmp(argv[2], "--metadata-session") == 0 ? GainSession::metadata : GainSession::off;
    const bool limiter = argc == 3 && std::strcmp(argv[2], "--limiter") == 0;
    const bool sidechain_44100 = argc == 4 && std::strcmp(argv[2], "--sidechain-parameter-session") == 0 &&
        std::strcmp(argv[3], "44100") == 0;
    const bool sidechain_session = sidechain_44100 || (argc == 3 && std::strcmp(argv[2], "--sidechain-parameter-session") == 0);
    const bool sidechain_automation_timing = argc >= 3 && std::strcmp(argv[2], "--sidechain-automation-benchmark") == 0;
    const bool sidechain_timing = sidechain_automation_timing ||
        (argc >= 3 && std::strcmp(argv[2], "--sidechain-benchmark") == 0);
    uint32_t sidechain_rate = sidechain_44100 ? 44100 : 48000;
    uint32_t benchmark_frames = sidechain_timing ? sidechain_benchmark_frames : 0;
    if (sidechain_timing && argc != 3) {
        const auto read_positive = [](const char* text, uint32_t maximum, uint32_t& value) {
            const auto* end = text + std::strlen(text);
            const auto parsed = std::from_chars(text, end, value);
            return parsed.ec == std::errc{} && parsed.ptr == end && value > 0 && value <= maximum;
        };
        if (argc != 5 || !read_positive(argv[3], 768000, sidechain_rate) ||
            !read_positive(argv[4], sidechain_session_max_frames, benchmark_frames)) {
            std::fprintf(stderr, "Use %s [RATE_HZ BLOCK_FRAMES] with 1 to 768000 Hz and 1 to 8192 frames.\n", argv[2]);
            return 1;
        }
    }
    if (sidechain_automation_timing && benchmark_frames < 4) {
        std::fputs("Sidechain automation timing requires at least 4 frames.\n", stderr);
        return 1;
    }
    const bool sidechain = sidechain_session || sidechain_timing || (argc == 3 && std::strcmp(argv[2], "--sidechain") == 0);
    const bool sine = argc == 3 && std::strcmp(argv[2], "--sine") == 0;
    const bool polyphonic = argc == 3 && std::strcmp(argv[2], "--sine-poly") == 0;
    const bool native_sine = argc == 3 && std::strcmp(argv[2], "--sine-native") == 0;
    const bool native_pcm = argc == 3 && std::strcmp(argv[2], "--sine-native-pcm") == 0;
    const bool native_audition = argc == 3 && std::strcmp(argv[2], "--sine-native-audition") == 0;
    const bool timing = argc == 3 && std::strcmp(argv[2], "--sine-poly-benchmark") == 0;
    const bool bend_timing = argc == 3 && std::strcmp(argv[2], "--sine-poly-bend-benchmark") == 0;
    const bool volume_timing = argc == 3 && std::strcmp(argv[2], "--sine-poly-volume-benchmark") == 0;
    if (argc != 2 && !limiter && !sidechain && !sine && !polyphonic && !native_sine && !native_pcm && !native_audition &&
        !timing && !bend_timing && !volume_timing &&
        session == GainSession::off) return 1;
#ifdef _WIN32
    const auto library = LoadLibraryA(argv[1]);
    if (!library) return 2;
    const auto* entry = reinterpret_cast<const clap_plugin_entry_t*>(GetProcAddress(library, "clap_entry"));
#else
    const auto library = dlopen(argv[1], RTLD_NOW | RTLD_LOCAL);
    if (!library) return 2;
    const auto* entry = static_cast<const clap_plugin_entry_t*>(dlsym(library, "clap_entry"));
#endif
    bool passed = false;
    if (entry && clap_version_is_compatible(entry->clap_version) && entry->init(argv[1])) {
        if (timing || bend_timing || volume_timing) {
            const auto scenario = volume_timing ? SineBenchmark::note_volume :
                bend_timing ? SineBenchmark::bends : SineBenchmark::active;
            passed = benchmark_sine_pool(*entry, scenario);
        }
        else if (sine || polyphonic) passed = test_sine_plugin(*entry, polyphonic);
        else if (native_sine || native_pcm || native_audition) {
            const auto render = native_audition ? NativeRender::audition :
                native_pcm ? NativeRender::pcm : NativeRender::check;
            passed = test_sine_plugin(*entry, true, true, render);
        }
        else if (limiter) passed = test_limiter_plugin(*entry);
        else if (sidechain) passed = test_sidechain_plugin(*entry, sidechain_session, sidechain_rate, benchmark_frames,
                                                         sidechain_automation_timing);
        else passed = test_plugin(*entry, session);
        entry->deinit();
    }
#ifdef _WIN32
    FreeLibrary(library);
#else
    dlclose(library);
#endif
    return passed ? 0 : 3;
}
