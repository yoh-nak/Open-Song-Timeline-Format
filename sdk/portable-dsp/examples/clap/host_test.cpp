// SPDX-License-Identifier: MIT
#include <clap/clap.h>
#include <portable_dsp/compressor.hpp>
#include <portable_dsp/delay.hpp>
#include <portable_dsp/one_pole_low_pass.hpp>
#include <portable_dsp/sine_voice_pool.hpp>
#include "../common/gain_session.hpp"
#include "../common/prepared_chain_fixture.h"

#include <algorithm>
#include <array>
#include <charconv>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <future>
#include <functional>
#include <iomanip>
#include <initializer_list>
#include <iostream>
#include <limits>
#include <memory>
#include <optional>
#include <sstream>
#include <string>
#include <thread>
#include <vector>

#if defined(__x86_64__) || defined(_M_X64)
#include <xmmintrin.h>
#endif

#include "../common/transport_event_admission.hpp"
#include "../common/loop_boundary_source.hpp"
#include "../common/preset_audition_input.hpp"
#include "../common/score_tuning_state.hpp"

#ifdef _WIN32
#ifndef NOMINMAX
#define NOMINMAX
#endif
#include <windows.h>
#include "../common/windows_process_observation.hpp"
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
    if (plugin->process(plugin, &block) != CLAP_PROCESS_CONTINUE ||
        left != std::array<float, 4>{.5f, .5f, .5f, .5f} || right != std::array<float, 4>{-.5f, -.5f, -.5f, -.5f}) return false;

#if defined(__x86_64__) || defined(_M_X64)
    constexpr float subnormal = 8 * std::numeric_limits<float>::denorm_min();
    left.fill(subnormal);
    right.fill(-subnormal);
    out.data32 = outputs;
    const auto saved_mode = _mm_getcsr();
    const auto host_mode = saved_mode & ~0x8040u;
    _mm_setcsr(host_mode);
    const bool processed = plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE;
    const bool restored_on_success = _mm_getcsr() == host_mode;
    const bool flushed = out_left == std::array<float, 4>{} && out_right == std::array<float, 4>{};
    outputs[0] = nullptr;
    const bool rejected = plugin->process(plugin, &block) == CLAP_PROCESS_ERROR;
    const bool restored_on_error = _mm_getcsr() == host_mode;
    _mm_setcsr(saved_mode);
    return processed && restored_on_success && flushed && rejected && restored_on_error;
#else
    return true;
#endif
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

// Borrowed for the duration of a synchronous host operation only.
struct GainAccess {
    const clap_plugin_t* plugin;
    std::function<std::optional<gain_session::Reading>()> read;
    std::function<std::optional<gain_session::Reading>(double)> set;
    std::function<std::string()> capture;
    std::function<bool(const std::string&)> restore;
};
using GainOperation = std::function<bool(const GainAccess&)>;

bool check_gain_session(const clap_plugin_t* plugin, const clap_plugin_params_t& params, GainSession mode,
                        const ParameterNotices& notices, const GainOperation& operation) {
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
    if (operation) return operation({plugin, read, set, capture, restore});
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

bool test_plugin(const clap_plugin_entry_t& entry, GainSession session,
                 const GainOperation& operation = {}) {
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
                else if (session != GainSession::off) passed = check_gain_session(plugin, *params, session, notices, operation);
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

bool check_gain_pair(const clap_plugin_entry_t& entry) {
    const auto matches = [](const GainAccess& device, double percent, const std::string& state) {
        const auto block = device.read();
        const auto gain = static_cast<float>(percent / 100);
        return !state.empty() && device.capture() == state && block && block->percent == percent &&
               block->channels == 2 && block->left == std::array<float, 4>{gain, -gain/2, gain/4, 0} &&
               block->right == std::array<float, 4>{-gain, gain/2, -gain/4, 0};
    };
    return test_plugin(entry, GainSession::gain, [&](const GainAccess& lead) {
        if (!lead.set(75)) return false;
        const auto original = lead.capture();
        const bool passed = test_plugin(entry, GainSession::gain, [&](const GainAccess& backing) {
            if (lead.plugin == backing.plugin || !matches(backing, 100, backing.capture()) ||
                !backing.set(50)) return false;
            const auto other = backing.capture();
            if (other == original || !matches(lead, 75, original) || !lead.set(25)) return false;
            const auto lowered = lead.capture();
            if (lowered == original || !matches(backing, 50, other) || !backing.set(25) ||
                !matches(lead, 25, lowered) || !matches(backing, 25, lowered)) return false;
            return backing.restore(other) && matches(backing, 50, other) && matches(lead, 25, lowered) &&
                   lead.restore(original) && matches(lead, 75, original) && matches(backing, 50, other);
        });
        // The surviving instance must also work after its sibling is destroyed.
        return passed && matches(lead, 75, original);
    });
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

bool test_planar_chain_transport(const clap_plugin_entry_t& entry) {
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    if (!factory || !std::getenv("OSTF_CLAP_PREPARED_GAIN_STEPS")) return false;
    const clap_host_t host{CLAP_VERSION, nullptr, "Portable DSP trace test", "OSTF contributors", "", "0.1",
                           [](const clap_host_t*, const char*) -> const void* { return nullptr; },
                           host_request, host_request, host_request};
    const auto destroy = [](const clap_plugin_t* p) { p->destroy(p); };
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> plugin(
        factory->create_plugin(factory, &host, "org.ostf.portable-dsp.planar-chain-fixture"), destroy);
    static constexpr uint32_t rate = 48000, block_frames = 144, blocks = 672;
    if (!plugin || !plugin->init(plugin.get()) || !plugin->activate(plugin.get(), rate, 1, block_frames))
        return false;

    const bool started = plugin->start_processing(plugin.get());
    const bool passed = started && [&] {
        float fixture[chain_channels][chain_frames]{};
        fill_prepared_chain_input(fixture);
        float left[block_frames]{}, right[block_frames]{}, out_left[block_frames]{}, out_right[block_frames]{};
        float* inputs[]{left, right};
        float* outputs[]{out_left, out_right};
        const clap_audio_buffer_t source{inputs, nullptr, chain_channels, 0, 0};
        clap_audio_buffer_t destination{outputs, nullptr, chain_channels, 0, 0};
        clap_event_transport_t transport{};
        transport.header = {sizeof(transport), 0, CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_TRANSPORT, 0};
        transport.flags = CLAP_TRANSPORT_HAS_SECONDS_TIMELINE | CLAP_TRANSPORT_IS_PLAYING;
        clap_process_t block{};
        block.frames_count = block_frames;
        block.transport = &transport;
        block.audio_inputs_count = block.audio_outputs_count = 1;
        block.audio_inputs = &source;
        block.audio_outputs = &destination;
        for (uint32_t n = 0; n < blocks; ++n) {
            const auto start = n * block_frames;
            block.steady_time = start;
            transport.song_pos_seconds = static_cast<int64_t>(start) * CLAP_SECTIME_FACTOR / rate;
            for (uint32_t offset = 0; offset < block_frames; ++offset) {
                const auto frame = start + offset;
                const auto phase = frame >= rate ? frame - rate : frame >= 140 ? frame - 140 : chain_frames;
                left[offset] = phase < chain_frames ? fixture[0][phase] : 0;
                right[offset] = phase < chain_frames ? fixture[1][phase] : 0;
            }
            if (plugin->process(plugin.get(), &block) != CLAP_PROCESS_CONTINUE)
                return false;
        }
        return true;
    }();
    if (started) plugin->stop_processing(plugin.get());
    plugin->deactivate(plugin.get());
    return passed;
}

bool test_planar_chain(const clap_plugin_entry_t& entry) {
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    if (!factory || factory->get_plugin_count(factory) != 1) return false;
    const auto* descriptor = factory->get_plugin_descriptor(factory, 0);
    if (!descriptor || std::strcmp(descriptor->id, "org.ostf.portable-dsp.gain-preview") != 0) return false;
    const clap_host_t host{CLAP_VERSION, nullptr, "Portable DSP chain test", "OSTF contributors", "", "0.1",
                           [](const clap_host_t*, const char*) -> const void* { return nullptr; },
                           host_request, host_request, host_request};
    const auto destroy = [](const clap_plugin_t* p) { p->destroy(p); };
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> plugin(
        factory->create_plugin(factory, &host, descriptor->id), destroy);
    if (!plugin || !plugin->init(plugin.get())) return false;
    const auto* params = static_cast<const clap_plugin_params_t*>(plugin->get_extension(plugin.get(), CLAP_EXT_PARAMS));
    clap_param_info_t gain_info{};
    if (!params || params->count(plugin.get()) != 1 || !params->get_info(plugin.get(), 0, &gain_info) ||
        !(gain_info.flags & CLAP_PARAM_IS_AUTOMATABLE) || gain_info.default_value != 1.0) return false;

    for (const auto rate : chain_rates) {
        for (const auto partition : chain_partitions) {
            portable_dsp::OnePoleLowPass filter;
            portable_dsp::Delay delay;
            const portable_dsp::ProcessSpec spec{static_cast<double>(rate), partition, chain_channels};
            if (!filter.prepare(spec, rate / 4.0) || !delay.prepare(spec, chain_delay_frames) ||
                !plugin->activate(plugin.get(), rate, 1, partition)) return false;
            const bool started = plugin->start_processing(plugin.get());
            const bool passed = started && [&] {
                float input[chain_channels][chain_frames], expected[chain_channels][chain_frames];
                float output[chain_channels][chain_frames]{};
                fill_prepared_chain_fixture(input, expected);
                struct ParameterEvents {
                    EventList values{};
                    uint32_t count{};
                } events;
                const clap_input_events_t changes{
                    &events,
                    [](const clap_input_events_t* list) { return static_cast<const ParameterEvents*>(list->ctx)->count; },
                    [](const clap_input_events_t* list, uint32_t i) -> const clap_event_header_t* {
                        const auto& e = *static_cast<const ParameterEvents*>(list->ctx);
                        return i < e.count ? &e.values[i].header : nullptr;
                    }};
                const auto run = [&](float** in, float** out, uint32_t frames) {
                    const clap_audio_buffer_t source{in, nullptr, chain_channels, 0, 0};
                    clap_audio_buffer_t destination{out, nullptr, chain_channels, 0, 0};
                    clap_process_t block{};
                    block.steady_time = -1;
                    block.frames_count = frames;
                    block.audio_inputs = &source;
                    block.audio_outputs = &destination;
                    block.audio_inputs_count = block.audio_outputs_count = 1;
                    block.in_events = &changes;
                    return plugin->process(plugin.get(), &block) == CLAP_PROCESS_CONTINUE &&
                        filter.process_planar(out, frames, chain_channels) &&
                        delay.process_planar(out, frames, chain_channels);
                };
                const auto push_gain = [&](uint32_t offset, float level) {
                    auto change = event(offset, level);
                    change.param_id = gain_info.id;
                    events.values[events.count++] = change;
                };
                for (uint32_t offset = 0; offset < chain_frames; offset += partition) {
                    const auto frames = std::min(partition, chain_frames - offset);
                    events.count = 0;
                    if (offset == 0) push_gain(0, 1.0f);
                    for (size_t step = 0; step < chain_step_count; ++step) {
                        const auto frame = chain_step_frames[step];
                        if (frame >= offset && frame < offset + frames)
                            push_gain(static_cast<uint32_t>(frame - offset), chain_step_gains[step]);
                    }
                    float* source[]{input[0] + offset, input[1] + offset};
                    float* destination[]{output[0] + offset, output[1] + offset};
                    if (!run(source, destination, frames)) return false;
                    for (size_t channel = 0; channel < chain_channels; ++channel)
                        for (size_t frame = offset; frame < offset + frames; ++frame)
                            if (!(std::abs(output[channel][frame] - expected[channel][frame]) <= chain_tolerance))
                                return false;
                }
                plugin->reset(plugin.get());
                filter.reset();
                delay.reset();
                events.count = 0;
                for (size_t frame = 0; frame <= chain_delay_frames; ++frame) {
                    float zero[]{0, 0}, actual[]{1, 1};
                    float* input_planes[]{&zero[0], &zero[1]};
                    float* output_planes[]{&actual[0], &actual[1]};
                    if (!run(input_planes, output_planes, 1) || actual[0] != 0 || actual[1] != 0)
                        return false;
                }
                return true;
            }();
            if (started) plugin->stop_processing(plugin.get());
            plugin->deactivate(plugin.get());
            if (!passed) {
                std::fprintf(stderr, "CLAP chain %u Hz block %u failed.\n", rate, partition);
                return false;
            }
        }
    }
    return true;
}

template<class Observe>
bool test_basic_graph(const clap_plugin_entry_t& entry, const Observe& observe, bool sustained = false) {
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    if (!factory || factory->get_plugin_count(factory) != 1) return false;
    const auto* descriptor = factory->get_plugin_descriptor(factory, 0);
    const clap_host_t host{CLAP_VERSION, nullptr, "Portable DSP graph test", "OSTF contributors", "", "0.1",
                           [](const clap_host_t*, const char*) -> const void* { return nullptr; },
                           host_request, host_request, host_request};
    const auto destroy = [](const clap_plugin_t* p) { p->destroy(p); };
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> plugin(
        descriptor ? factory->create_plugin(factory, &host, descriptor->id) : nullptr, destroy);
    if (!plugin || !plugin->init(plugin.get())) return false;
    const auto* tail = static_cast<const clap_plugin_tail_t*>(plugin->get_extension(plugin.get(), CLAP_EXT_TAIL));
    if (!tail || tail->get(plugin.get()) != 4 || plugin->get_extension(plugin.get(), CLAP_EXT_LATENCY) ||
        plugin->activate(plugin.get(), 48000, 1, 65537)) return false;

    const std::array<float, 9> expected_left{0, 0, 0, .125f, .125f, .0625f, .0625f, 0, 0};
    const std::array<float, 9> expected_right{0, 0, 0, -.125f, -.125f, 0, 0, 0, 0};
    constexpr uint32_t sustained_block = 144;
    for (const uint32_t rate : {44100u, 48000u}) {
        // Include short nonempty blocks below the advertised minimum.
        if (!plugin->activate(plugin.get(), rate, 9, sustained ? sustained_block : 9) ||
            !plugin->start_processing(plugin.get())) return false;
        const auto check = [&](std::initializer_list<uint32_t> sizes, bool in_place) {
            std::array<float, 9> left{.5f, 0, .25f}, right{-.5f}, out_left{}, out_right{};
            uint32_t offset = 0;
            for (const auto size : sizes) {
                float* inputs[]{left.data() + offset, right.data() + offset};
                float* outputs[]{out_left.data() + offset, out_right.data() + offset};
                const clap_audio_buffer_t in{inputs, nullptr, 2, 0, 0};
                clap_audio_buffer_t out{in_place ? inputs : outputs, nullptr, 2, 0, 3};
                clap_process_t block{};
                block.frames_count = size;
                block.audio_inputs = &in;
                block.audio_outputs = &out;
                block.audio_inputs_count = block.audio_outputs_count = 1;
                if (!observe(plugin.get(), block) || out.constant_mask != 0) return false;
                offset += size;
            }
            const bool matched = (in_place ? left : out_left) == expected_left &&
                                 (in_place ? right : out_right) == expected_right;
            // Leave a pending impulse so the subsequent reset must clear actual history.
            float sample_left = 1, sample_right = -1;
            float* samples[]{&sample_left, &sample_right};
            const clap_audio_buffer_t in{samples, nullptr, 2, 0, 0};
            clap_audio_buffer_t out{samples, nullptr, 2, 0, 0};
            clap_process_t block{};
            block.frames_count = 1;
            block.audio_inputs = &in;
            block.audio_outputs = &out;
            block.audio_inputs_count = block.audio_outputs_count = 1;
            return matched && observe(plugin.get(), block) &&
                   sample_left == 0 && sample_right == 0;
        };
        const bool whole = check({9}, false);
        plugin->reset(plugin.get());
        const bool split = check({1, 2, 1, 5}, true);
        bool continued = true;
        if (sustained && whole && split) {
            plugin->reset(plugin.get());
            std::array<float, sustained_block> silence_left{}, silence_right{}, left{}, right{};
            float* inputs[]{silence_left.data(), silence_right.data()};
            float* outputs[]{left.data(), right.data()};
            const clap_audio_buffer_t in{inputs, nullptr, 2, 0, 0};
            clap_audio_buffer_t out{outputs, nullptr, 2, 0, 0};
            clap_event_transport_t transport{};
            transport.header = {sizeof(transport), 0, CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_TRANSPORT, 0};
            transport.flags = CLAP_TRANSPORT_HAS_SECONDS_TIMELINE | CLAP_TRANSPORT_IS_PLAYING;
            clap_process_t block{};
            block.frames_count = sustained_block;
            block.transport = &transport;
            block.audio_inputs = &in;
            block.audio_outputs = &out;
            block.audio_inputs_count = block.audio_outputs_count = 1;
            for (int64_t frame = 0; frame < 512 * sustained_block; frame += sustained_block) {
                transport.song_pos_seconds = frame * CLAP_SECTIME_FACTOR / rate;
                block.steady_time = frame;
                if (!observe(plugin.get(), block) || left != silence_left || right != silence_right) {
                    continued = false;
                    break;
                }
            }
        }
        plugin->stop_processing(plugin.get());
        plugin->deactivate(plugin.get());
        if (!whole || !split || !continued) return false;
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
#if defined(__x86_64__) || defined(_M_X64)
    const auto saved_mode = _mm_getcsr();
    const auto host_mode = saved_mode & ~0x8040u;
    const float tiny = std::numeric_limits<float>::denorm_min();
    left.fill(tiny);
    right.fill(-tiny);
    key.fill(tiny);
    const auto tiny_left = left, tiny_right = right, tiny_key = key;
    const std::array<float, 8> silent{};
    _mm_setcsr(host_mode);
    bool flushed = true;
    for (unsigned block = 0; block < 16; ++block) {
        out_left.fill(9);
        out_right.fill(9);
        if (run(0, 8, out_right.data()) != CLAP_PROCESS_CONTINUE || _mm_getcsr() != host_mode ||
            out_left != silent || out_right != silent) {
            flushed = false;
            break;
        }
    }
    const bool inputs_unchanged = std::memcmp(left.data(), tiny_left.data(), sizeof(left)) == 0 &&
        std::memcmp(right.data(), tiny_right.data(), sizeof(right)) == 0 &&
        std::memcmp(key.data(), tiny_key.data(), sizeof(key)) == 0;
    key[7] = std::numeric_limits<float>::infinity();
    out_left.fill(9);
    out_right.fill(9);
    const auto sentinel = out_left;
    const bool rejected = run(0, 8, out_right.data()) == CLAP_PROCESS_ERROR && _mm_getcsr() == host_mode &&
        out_left == sentinel && out_right == sentinel;
    _mm_setcsr(saved_mode);
    if (!flushed || !inputs_unchanged || !rejected) return false;
    left = dry_left;
    right = dry_right;
    key = original_key;
    plugin->reset(plugin);
#endif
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
struct NativeProcessObservation;
bool benchmark_sidechain(const clap_plugin_t* plugin, double rate, uint32_t frames, bool automate,
                         NativeProcessObservation* observation = nullptr);
bool observe_sidechain(const clap_plugin_t* plugin, double rate, uint32_t frames, const char* module_path);
bool benchmark_sidechain_denormals(const clap_plugin_t* plugin, double rate, uint32_t frames);

bool test_sidechain_plugin(const clap_plugin_entry_t& entry, bool parameter_session, double sample_rate,
                           uint32_t benchmark_frames, bool automate, const char* observed_module, bool denormal_benchmark) {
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
        plugin->activate(plugin.get(), 0, 1, 8)) return false;
    if (observed_module) return observe_sidechain(plugin.get(), sample_rate, benchmark_frames, observed_module);
    if (!plugin->activate(plugin.get(), sample_rate, 1, parameter_session ? sidechain_session_max_frames :
                          benchmark_frames ? benchmark_frames : 8)) return false;
    bool passed = false;
    StateStream saved;
    if (plugin->start_processing(plugin.get())) {
        passed = denormal_benchmark ? benchmark_sidechain_denormals(plugin.get(), sample_rate, benchmark_frames) :
            benchmark_frames ? benchmark_sidechain(plugin.get(), sample_rate, benchmark_frames, automate) :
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

struct NativeProcessObservation {
#ifdef _WIN32
    portable_dsp_example::HeapObservation heap;
    portable_dsp_example::IoObservation io;
    std::size_t blocks{};

    template<class Callback>
    bool measure_callback(Callback callback) {
        if (!io.begin()) return false;
        heap.begin();
        const bool result = callback();
        heap.end();
        ++blocks;
        return io.end(io.processing) && result;
    }

    bool measure(const clap_plugin_t* plugin, const clap_process_t& block, clap_process_status& result) {
        if (!io.begin()) return false;
        heap.begin();
        result = plugin->process(plugin, &block);
        heap.end();
        ++blocks;
        return io.end(io.processing);
    }

    bool process(const clap_plugin_t* plugin, const clap_process_t& block) {
        clap_process_status result{};
        return measure(plugin, block, result) && result == CLAP_PROCESS_CONTINUE;
    }

    bool report(unsigned rate = 48000, uint32_t block = 0) const {
        if (rate) std::printf("{\"sampleRateHz\":%u,", rate);
        else std::fputs("{\"sampleRatesHz\":[44100,48000],", stdout);
        if (block) std::printf("\"blockFrames\":%u,\"frames\":%zu,", block, blocks * block);
        std::printf("\"callbackCount\":%zu,\"crtAllocations\":%zu,\"crtFrees\":%zu,"
                    "\"controlAllocations\":%zu,\"controlFrees\":%zu,"
                    "\"readOperations\":%llu,\"writeOperations\":%llu,\"otherOperations\":%llu,"
                    "\"controlReadOperations\":%llu}\n",
                    blocks, heap.processing.allocations, heap.processing.frees,
                    heap.control.allocations, heap.control.frees,
                    io.processing[0], io.processing[1], io.processing[2], io.control[0]);
        return blocks > 0 && heap.processing.allocations == 0 && heap.processing.frees == 0 &&
               io.processing == portable_dsp_example::IoObservation::Counters{};
    }
#else
    bool measure(const clap_plugin_t*, const clap_process_t&, clap_process_status&) { return false; }
    bool process(const clap_plugin_t*, const clap_process_t&) { return false; }
    bool report(unsigned = 48000, uint32_t = 0) const { return false; }
#endif
};

bool observe_sidechain(const clap_plugin_t* plugin, double rate, uint32_t frames, const char* module_path) {
#ifdef _WIN32
    NativeProcessObservation observation;
    if (!observation.heap.install([&] {
            // Calibration reaches allocations and frees in the actual plug-in module.
            if (!plugin->activate(plugin, rate, 1, frames)) return false;
            plugin->deactivate(plugin);
            return true;
        }) || !observation.io.calibrate(std::filesystem::path(module_path).c_str())) {
        std::fputs("Could not calibrate the sidechain module's Debug CRT and synchronous read controls.\n", stderr);
        return false;
    }
    if (!plugin->activate(plugin, rate, 1, frames)) return false;
    bool passed = false;
    if (plugin->start_processing(plugin)) {
        passed = benchmark_sidechain(plugin, rate, frames, true, &observation);
        plugin->stop_processing(plugin);
    }
    plugin->deactivate(plugin);
    return passed;
#else
    (void)plugin;
    (void)rate;
    (void)frames;
    (void)module_path;
    std::fputs("The sidechain process observation requires the Windows reference host.\n", stderr);
    return false;
#endif
}

bool test_dense_gain(const clap_plugin_entry_t& entry, const char* module_path, uint32_t rate, uint32_t block_size) {
#ifdef _WIN32
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    if (!factory) return false;
    const clap_host_t host{CLAP_VERSION, nullptr, "Portable DSP dense gain test", "OSTF contributors", "", "0.1",
                           [](const clap_host_t*, const char*) -> const void* { return nullptr; },
                           host_request, host_request, host_request};
    const auto destroy = [](const clap_plugin_t* plugin) { plugin->destroy(plugin); };
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> plugin(
        factory->create_plugin(factory, &host, "org.ostf.portable-dsp.gain-preview"), destroy);
    if (!plugin || !plugin->init(plugin.get())) return false;

    NativeProcessObservation observation;
    if (!observation.heap.install([&] {
            if (!plugin->activate(plugin.get(), rate, 1, block_size)) return false;
            plugin->deactivate(plugin.get());
            return true;
        }) || !observation.io.calibrate(std::filesystem::path(module_path).c_str())) {
        std::fputs("Could not calibrate the gain module's Debug CRT and synchronous read controls.\n", stderr);
        return false;
    }

    constexpr uint32_t frames = 30000;
    std::vector<clap_event_param_value_t> changes(block_size);
    const clap_input_events_t events{&changes,
        [](const clap_input_events_t* list) {
            return static_cast<uint32_t>(static_cast<const decltype(changes)*>(list->ctx)->size());
        },
        [](const clap_input_events_t* list, uint32_t index) -> const clap_event_header_t* {
            const auto& points = *static_cast<const decltype(changes)*>(list->ctx);
            return index < points.size() ? &points[index].header : nullptr;
        }};
    std::vector<float> dry_left(block_size, .5f), dry_right(block_size, -.25f);
    std::vector<float> left(block_size), right(block_size);
    float* inputs[]{dry_left.data(), dry_right.data()}, *outputs[]{left.data(), right.data()};
    const clap_audio_buffer_t input{inputs, nullptr, 2, 0, 0};
    clap_audio_buffer_t output{outputs, nullptr, 2, 0, 0};
    clap_process_t block{};
    block.audio_inputs_count = block.audio_outputs_count = 1;
    block.audio_inputs = &input;
    block.audio_outputs = &output;
    block.in_events = &events;
    if (!plugin->activate(plugin.get(), rate, 1, block_size)) return false;
    if (!plugin->start_processing(plugin.get())) {
        plugin->deactivate(plugin.get());
        return false;
    }

    // Integer gain numerators make each frame and its expected stereo output exact in Float32.
    constexpr std::array<uint32_t, 3> ends{12000, 18000, frames};
    constexpr std::array<int, 3> slopes{1, 2, -2};
    std::size_t segment = 0;
    int gain = 22384;
    uint32_t start = 0;
    bool passed = true;
    while (start < frames && passed) {
        block.steady_time = start;
        block.frames_count = std::min(block_size, frames - start);
        changes.resize(block.frames_count);
        for (uint32_t offset = 0; offset < block.frames_count; ++offset) {
            if (start + offset == ends[segment]) ++segment;
            changes[offset] = event(offset, gain / 65536.0);
            gain += slopes[segment];
        }
        passed = observation.process(plugin.get(), block);
        for (uint32_t offset = 0; passed && offset < block.frames_count; ++offset) {
            const auto value = static_cast<float>(changes[offset].value);
            passed = left[offset] == .5f * value && right[offset] == -.25f * value;
            if (!passed) std::fprintf(stderr, "Dense gain output differs at frame %u.\n", start + offset);
        }
        start += block.frames_count;
    }
    plugin->stop_processing(plugin.get());
    plugin->deactivate(plugin.get());
    std::printf("Dense gain: %u frames checked, %u frames per full callback.\n", start, block_size);
    return observation.report(rate) && passed;
#else
    (void)entry;
    (void)module_path;
    (void)rate;
    (void)block_size;
    return false;
#endif
}

bool test_basic_graph_saved_gain(const clap_plugin_entry_t& entry, NativeProcessObservation& observation,
                                 uint32_t rate) {
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    if (!factory || factory->get_plugin_count(factory) != 1) return false;
    const auto* descriptor = factory->get_plugin_descriptor(factory, 0);
    const clap_host_t host{CLAP_VERSION, nullptr, "Portable DSP saved gain test", "OSTF contributors", "", "0.1",
                           [](const clap_host_t*, const char*) -> const void* { return nullptr; },
                           host_request, host_request, host_request};
    const auto destroy = [](const clap_plugin_t* p) { p->destroy(p); };
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> plugin(
        descriptor ? factory->create_plugin(factory, &host, descriptor->id) : nullptr, destroy);
    constexpr uint32_t size = 8;
    if (!plugin || !plugin->init(plugin.get()) || !plugin->activate(plugin.get(), rate, 1, size)) return false;
    if (!plugin->start_processing(plugin.get())) {
        plugin->deactivate(plugin.get());
        return false;
    }

    using Plane = std::array<float, size>;
    Plane dry_left, dry_right, left{}, right{};
    dry_left.fill(.5f);
    dry_right.fill(-.25f);
    float* inputs[]{dry_left.data(), dry_right.data()}, *outputs[]{left.data(), right.data()};
    const clap_audio_buffer_t input{inputs, nullptr, 2, 0, 0};
    clap_audio_buffer_t output{outputs, nullptr, 2, 0, 0};
    clap_event_transport_t transport{};
    transport.header = {sizeof(transport), 0, CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_TRANSPORT, 0};
    transport.flags = CLAP_TRANSPORT_HAS_SECONDS_TIMELINE | CLAP_TRANSPORT_IS_PLAYING;
    clap_process_t block{};
    block.frames_count = size;
    block.transport = &transport;
    block.audio_inputs = &input;
    block.audio_outputs = &output;
    block.audio_inputs_count = block.audio_outputs_count = 1;
    const auto check = [&](int64_t position, const Plane& expected, const clap_input_events_t* events = nullptr,
                           bool in_place = false) {
        transport.song_pos_seconds = position * CLAP_SECTIME_FACTOR / rate;
        block.in_events = events;
        output.data32 = in_place ? inputs : outputs;
        dry_left.fill(.5f);
        dry_right.fill(-.25f);
        output.constant_mask = 3;
        if (!observation.process(plugin.get(), block) || output.constant_mask != 0 ||
            (in_place ? dry_left : left) != expected) return false;
        block.steady_time += size;
        for (std::size_t i = 0; i < size; ++i) {
            if ((in_place ? dry_right : right)[i] != -.5f * expected[i]) return false;
        }
        return true;
    };
    // The initial level is .25. Frame 4 changes to .5. The jump skips the
    // change at 62 to .75. The callback must use that level before 65 changes it back to .25.
    const Plane initial{0, 0, 0, .0625f, .125f, .125f, .125f, .1875f};
    const Plane sought{0, 0, 0, .1875f, .25f, .125f, .125f, .125f};
    Plane steady;
    steady.fill(.125f);
    bool passed = check(0, initial) && check(64, sought);
    for (int64_t frame = 72; passed && frame < 72 + 512 * size; frame += size) {
        passed = check(frame, steady);
    }
    if (passed) {
        plugin->reset(plugin.get());
        passed = check(64, sought) && check(0, initial);
    }
    struct TransportEvents {
        std::array<clap_event_transport_t, 2> entries{};
        uint32_t count{};
    } transport_events;
    const clap_input_events_t in_events{
        &transport_events,
        [](const clap_input_events_t* list) { return static_cast<const TransportEvents*>(list->ctx)->count; },
        [](const clap_input_events_t* list, uint32_t index) -> const clap_event_header_t* {
            return &static_cast<const TransportEvents*>(list->ctx)->entries[index].header;
        }
    };
    const auto position_event = [&](uint32_t offset, int64_t position) {
        auto event = transport;
        event.header.time = offset;
        event.song_pos_seconds = position * CLAP_SECTIME_FACTOR / rate;
        return event;
    };
    if (passed) {
        plugin->reset(plugin.get());
        transport_events.entries[0] = position_event(4, 64);
        transport_events.count = 1;
        const Plane forward_jump{0, 0, 0, .0625f, 0, 0, 0, .1875f};
        passed = check(0, forward_jump, &in_events, true);
    }
    if (passed) {
        // Refuse an invalid later event before the earlier valid event can touch output or DSP state.
        transport.song_pos_seconds = 68 * CLAP_SECTIME_FACTOR / rate;
        transport_events.entries = {position_event(2, 70), position_event(size, 0)};
        transport_events.count = 2;
        block.in_events = &in_events;
        output.data32 = outputs;
        left.fill(1);
        right.fill(-1);
        const auto prior_left = left, prior_right = right;
        clap_process_status status{};
        passed = observation.measure(plugin.get(), block, status) && status == CLAP_PROCESS_ERROR &&
                 left == prior_left && right == prior_right;
        transport_events.entries[1] = position_event(5, 0);
        const Plane backward_jump{.25f, .125f, .125f, .125f, .125f, 0, 0, 0};
        const Plane continued_loop{.0625f, .125f, .125f, .125f, .1875f, .25f, .25f, .25f};
        passed = passed && check(68, backward_jump, &in_events) && check(3, continued_loop);
    }
    plugin->stop_processing(plugin.get());
    plugin->deactivate(plugin.get());
    if (!passed) std::fputs("Saved gain or filter/delay history differs across the transport jump.\n", stderr);
    return passed;
}

bool test_basic_graph_observation(const clap_plugin_entry_t& entry, const char* module_path, uint32_t saved_rate = 0) {
#ifdef _WIN32
    NativeProcessObservation observation;
    if (!observation.heap.install([]() {
            // The calibration runs outside processing through the same shared Debug CRT.
            auto data = std::make_unique<std::vector<float>>(64);
            return data->size() == 64;
        }) || !observation.io.calibrate(std::filesystem::path(module_path).c_str())) {
        std::fputs("Expected calibrated heap and synchronous read controls using the shared Windows Debug CRT.\n", stderr);
        return false;
    }
    if (saved_rate) return test_basic_graph_saved_gain(entry, observation, saved_rate) && observation.report(saved_rate);
    const bool passed = test_basic_graph(entry, [&](const auto* plugin, const auto& block) {
        return observation.process(plugin, block);
    }, true);
    // This run exercises both fixed fixture rates. Zero denotes a mixed-rate observation.
    return passed && observation.report(0);
#else
    (void)entry;
    (void)module_path;
    (void)saved_rate;
    std::fputs("Heap and process I/O observation requires the Windows reference host.\n", stderr);
    return false;
#endif
}

bool check_mpe_audition(const clap_plugin_t* plugin, bool input_from_stdin,
                        NativeProcessObservation* observation = nullptr, const clap_plugin_t* standby = nullptr) {
    using portable_dsp::SineVoiceEvent;
    using Kind = portable_dsp::SineVoiceEventKind;
    constexpr uint32_t frames = 10240;
    const std::array events{
        midi_event(0, 0xd1, 0, 0), midi_event(0, 0x91, 69, 64),
        midi_event(2048, 0xd2, 0, 0), midi_event(2048, 0x92, 69, 96),
        midi_event(3072, 0xd1, 32, 0),
        midi_event(4096, 0x81, 69, 0), midi_event(4096, 0xd1, 0, 0), midi_event(4096, 0x91, 69, 70),
        midi_event(6144, 0x82, 69, 0), midi_event(8192, 0x81, 69, 0),
    };
    if (input_from_stdin) {
        constexpr std::streamsize max_input = 512;
        char buffer[max_input + 1]{};
        std::cin.read(buffer, max_input + 1);
        if (!std::cin.eof() || std::cin.gcount() > max_input) return false;
        std::istringstream plan(std::string(buffer, static_cast<std::size_t>(std::cin.gcount())));
        for (const auto& event : events) {
            unsigned frame{}, status{}, first{}, second{};
            if (!(plan >> frame >> status >> first >> second) || frame != event.header.time ||
                status != event.data[0] || first != event.data[1] || second != event.data[2]) return false;
        }
        if (!(plan >> std::ws).eof()) return false;
    }
    const auto run = [&](float* left, float* right, uint32_t length,
                         const clap_event_midi_t* input = nullptr, uint32_t count = 0,
                         const clap_plugin_t* receiver = nullptr) -> clap_process_status {
        const auto* target = receiver ? receiver : plugin;
        MidiEvents values{input, count};
        const clap_input_events_t incoming{&values, midi_event_count, midi_event_at};
        float* channels[]{left, right};
        clap_audio_buffer_t stereo{channels, nullptr, 2, 0, 0};
        clap_process_t block{};
        block.frames_count = length;
        block.audio_outputs = &stereo;
        block.audio_outputs_count = 1;
        block.in_events = &incoming;
        if (!observation) return target->process(target, &block);
        clap_process_status result{};
        // A measurement failure must not pass a negative plug-in status test.
        return observation->measure(target, block, result) ? result : CLAP_PROCESS_SLEEP;
    };
    const std::array rejected{events[0], midi_event(0, 0x90, 69, 64)};
    float invalid_left = .5f, invalid_right = -.5f;
    if (run(&invalid_left, &invalid_right, 1, rejected.data(), static_cast<uint32_t>(rejected.size()))
            != CLAP_PROCESS_ERROR || invalid_left != .5f || invalid_right != -.5f ||
        run(&invalid_left, &invalid_right, 1, &events[1], 1) != CLAP_PROCESS_ERROR) return false;

    std::vector<float> expected(frames), scratch(frames), previous;
    const auto velocity_gain = [](float velocity) { return .125f * velocity / 127.0f; };
    const SineVoiceEvent first[]{
        {0, Kind::note_on, 1, 440, velocity_gain(64)},
        {3072, Kind::note_gain, 1, 0, velocity_gain(64) * (32.0f / 127)},
        {4096, Kind::note_off, 1},
    };
    const SineVoiceEvent second[]{{2048, Kind::note_on, 2, 440, velocity_gain(96)}, {6144, Kind::note_off, 2}};
    const SineVoiceEvent reused[]{{4096, Kind::note_on, 3, 440, velocity_gain(70)}, {8192, Kind::note_off, 3}};
    const auto render_solo = [&](const auto& voice_events) {
        portable_dsp::SineVoice voice;
        if (!voice.prepare({48000, frames, 1}, {48, 480}) ||
            !voice.process(scratch.data(), frames, voice_events, std::size(voice_events))) return false;
        for (std::size_t i = 0; i < expected.size(); ++i) expected[i] += scratch[i];
        return true;
    };
    if (!render_solo(first) || !render_solo(second) || !render_solo(reused)) return false;
    const auto render_range = [&](uint32_t partition, uint32_t start,
                                  std::vector<float>& left, std::vector<float>& right, std::size_t& next,
                                  const clap_plugin_t* receiver = nullptr) {
        const auto end = start + static_cast<uint32_t>(left.size());
        for (uint32_t frame = start; frame < end;) {
            const auto length = std::min(partition, end - frame);
            auto input = events;
            uint32_t count = 0;
            while (next < events.size() && events[next].header.time < frame + length) {
                input[count] = events[next++];
                input[count++].header.time -= frame;
            }
            if (run(left.data() + (frame - start), right.data() + (frame - start), length, input.data(), count, receiver)
                != CLAP_PROCESS_CONTINUE) return false;
            frame += length;
        }
        return left == right && next == static_cast<std::size_t>(std::count_if(events.begin(), events.end(),
            [&](const auto& event) { return event.header.time < end; }));
    };
    const auto render = [&](uint32_t partition, uint32_t total) {
        std::vector<float> left(total), right(total);
        std::size_t next = 0;
        if (!render_range(partition, 0, left, right, next)) return false;
        for (std::size_t i = 0; i < left.size(); ++i)
            if (std::abs(left[i] - expected[i]) > 1e-7f) return false;
        if (total == frames) {
            if (!previous.empty() && left != previous) return false;
            previous = std::move(left);
        }
        return true;
    };
    const unsigned runs = observation ? 16u : 1u;
    for (unsigned run_index = 0; run_index < runs; ++run_index) {
        for (uint32_t partition : {257u, 509u}) {
            plugin->reset(plugin);
            if (!render(partition, frames)) return false;
        }
    }
    // The session withdrawal fixture stops after pressure on the first of two held notes.
    plugin->reset(plugin);
    if (!render(257, 3120)) return false;
    plugin->reset(plugin);
    const std::array stale_release{midi_event(0, 0x81, 69, 0), midi_event(0, 0x82, 69, 0)};
    for (const auto& event : stale_release)
        if (run(&invalid_left, &invalid_right, 1, &event, 1) != CLAP_PROCESS_ERROR ||
            invalid_left != .5f || invalid_right != -.5f) return false;
    std::array<float, 509> silent_left{}, silent_right{};
    silent_left.fill(.5f);
    silent_right.fill(-.5f);
    if (run(silent_left.data(), silent_right.data(), static_cast<uint32_t>(silent_left.size()))
            != CLAP_PROCESS_CONTINUE || silent_left != silent_right ||
        std::any_of(silent_left.begin(), silent_left.end(), [](float value) { return value != 0; }) ||
        !render(257, frames)) return false;

    // A seek first resets the instrument, then processes and discards the half-open prefix.
    // Frame 4096 belongs to the audible suffix and carries all three ordered packets.
    const auto rebuild_prefix = [&](uint32_t target, std::size_t& next, const clap_plugin_t* receiver = nullptr) {
        const auto* instrument = receiver ? receiver : plugin;
        instrument->reset(instrument);
        next = 0;
        std::vector<float> discarded_left(target), discarded_right(target);
        return render_range(257, 0, discarded_left, discarded_right, next, instrument);
    };
    for (const uint32_t target : {3120u, 4096u, 4301u}) {
        plugin->reset(plugin);
        if (!render(257, 4700)) return false; // Leave different active state before seeking backwards.
        std::size_t next = 0;
        if (!rebuild_prefix(target, next)) return false;
        std::vector<float> left(frames - target), right(frames - target);
        if (!render_range(509, target, left, right, next) ||
            !std::equal(left.begin(), left.end(), previous.begin() + target)) return false;
    }
    // Replaying only the held-note state cannot restore voice age, phase or envelopes.
    plugin->reset(plugin);
    const std::array chased{events[0], events[1], midi_event(0, 0xd2, 0, 0),
                            midi_event(0, 0x92, 69, 96), midi_event(0, 0xd1, 32, 0)};
    std::array<float, 64> chased_left{}, chased_right{};
    if (run(chased_left.data(), chased_right.data(), static_cast<uint32_t>(chased_left.size()),
            chased.data(), static_cast<uint32_t>(chased.size())) != CLAP_PROCESS_CONTINUE ||
        std::equal(chased_left.begin(), chased_left.end(), previous.begin() + 3120)) return false;

    // The MIDI wire bytes do not identify a transport generation. Check it before calling CLAP.
    static constexpr uint32_t loop_start = 4096, loop_end = 6500, first_block_frames = 509, repeats = 3;
    static constexpr auto first_block_capacity = std::tuple_size_v<decltype(events)> + 1;
    using portable_dsp_example::TransportEventAdmission;
    const auto render_loop_pass = [&](uint32_t generation, bool filter_stale, unsigned& stale_count) {
        std::size_t next = 0;
        if (!rebuild_prefix(loop_start, next)) return false;
        std::array<clap_event_midi_t, first_block_capacity> block{};
        std::size_t count = 0;
        const portable_dsp_example::TransportStamp current{1, generation};
        const auto enqueue = [&](clap_event_midi_t packet, uint32_t packet_generation) {
            const portable_dsp_example::TransportStamp queued{current.route, packet_generation};
            // The control deliberately strips the provenance that would have rejected the packet.
            return portable_dsp_example::append_transport_event(current, filter_stale ? queued : current,
                                                                 packet, block, count);
        };
        while (next < events.size() && events[next].header.time < loop_start + first_block_frames) {
            auto event = events[next++];
            event.header.time -= loop_start;
            if (enqueue(event, generation) != TransportEventAdmission::accepted) return false;
        }
        // Insert after the current boundary packets. Without filtering this release hits the held A4.
        if (count != 3) return false;
        const auto late_release = enqueue(stale_release[1], generation - 1);
        if (filter_stale) {
            if (late_release != TransportEventAdmission::stale_generation) return false;
            ++stale_count;
        } else if (late_release != TransportEventAdmission::accepted) return false;
        std::array<float, first_block_frames> first_left{}, first_right{};
        if (run(first_left.data(), first_right.data(), first_block_frames, block.data(),
                static_cast<uint32_t>(count)) != CLAP_PROCESS_CONTINUE ||
            first_left != first_right) return false;
        const bool expected_first = std::equal(first_left.begin(), first_left.end(), previous.begin() + loop_start);
        if (!filter_stale) return !expected_first;
        const auto continuation = loop_start + first_block_frames;
        std::vector<float> left(loop_end - continuation), right(loop_end - continuation);
        return expected_first && render_range(509, continuation, left, right, next) &&
            std::equal(left.begin(), left.end(), previous.begin() + continuation);
    };
    unsigned stale_count = 0;
    for (uint32_t generation = 1; generation <= repeats; ++generation) {
        if (!render_loop_pass(generation, true, stale_count)) return false;
    }
    if (stale_count != repeats || !render_loop_pass(repeats + 1, false, stale_count)) return false;
    std::uint64_t max_worker_prepare_ns = 0;
    if (standby) {
        // Prepare a second, separately activated instance before publishing it at a wrap.
        // The loop cuts two held notes at its start and a held note at its exclusive end.
        static constexpr uint32_t start = 3120, end = 6144, host_block = 509, cycles = 3;
        static constexpr uint32_t loop_length = end - start;
        const clap_plugin_t* active = plugin;
        const clap_plugin_t* prepared = standby;
        std::size_t active_next{};
        if (!rebuild_prefix(start, active_next, active)) return false;
        struct PreparedPass {
            portable_dsp_example::TransportStamp stamp{};
            std::size_t next{};
            std::uint64_t elapsed_ns{};
            bool rendered{};
        };
        const auto prepare_on_worker = [&](const clap_plugin_t* receiver, portable_dsp_example::TransportStamp stamp,
                                           std::future<void> permit = {},
                                           portable_dsp_example::PreparedLoopPublication* publication = nullptr,
                                           std::optional<uint32_t> prefix_frames = {}) {
            return std::async(std::launch::async, [&, receiver, stamp, permit = std::move(permit),
                                                  publication, prefix_frames] {
                if (permit.valid()) permit.wait();
                const auto begin = std::chrono::steady_clock::now();
                PreparedPass pass{stamp};
                pass.rendered = rebuild_prefix(prefix_frames.value_or(start), pass.next, receiver);
                pass.elapsed_ns = static_cast<std::uint64_t>(std::chrono::duration_cast<std::chrono::nanoseconds>(
                    std::chrono::steady_clock::now() - begin).count());
                if (pass.rendered && publication) publication->publish({stamp, pass.next});
                return pass;
            });
        };
        const auto take_ready = [](std::future<PreparedPass>& work) -> std::optional<PreparedPass> {
            if (!work.valid() || work.wait_for(std::chrono::seconds(0)) != std::future_status::ready)
                return std::nullopt;
            return work.get();
        };
        using portable_dsp_example::LoopBoundarySource;
        using portable_dsp_example::PreparedLoopPublication;
        using portable_dsp_example::TransportStamp;
        using portable_dsp_example::select_loop_boundary_source;
        // Only the offline test driver waits. Read the published payload itself
        // before joining the worker so the handoff uses the slot's acquire load.
        const auto await_publication = [](const PreparedLoopPublication& slot, std::future<PreparedPass>& worker) {
            const auto deadline = std::chrono::steady_clock::now() + std::chrono::seconds(2);
            while (std::chrono::steady_clock::now() < deadline) {
                if (const auto published = slot.ready()) return published;
                if (worker.wait_for(std::chrono::seconds(0)) == std::future_status::ready) break;
                std::this_thread::yield();
            }
            return slot.ready();
        };
        TransportStamp requested{1, 1};
        std::promise<void> release_worker;
        auto work = prepare_on_worker(prepared, requested, release_worker.get_future());
        const bool refused_early_swap = !take_ready(work);
        release_worker.set_value();
        if (!refused_early_swap) return false;
        unsigned splits = 0;
        for (uint32_t emitted = 0; emitted < cycles * loop_length;) {
            const auto project_frame = start + emitted % loop_length;
            const auto length = std::min(host_block - emitted % host_block, end - project_frame);
            const bool wraps = project_frame + length == end && emitted + length < cycles * loop_length;
            // Coordinate the offline test outside process(). At the handoff use only the ready result.
            if (wraps) work.wait();
            std::vector<float> left(length), right(length);
            if (!render_range(host_block, project_frame, left, right, active_next, active) ||
                !std::equal(left.begin(), left.end(), previous.begin() + project_frame)) return false;
            emitted += length;
            if (!wraps) continue;
            if (emitted % host_block != 0) ++splits;
            const auto next_pass = take_ready(work);
            if (!next_pass || !next_pass->rendered ||
                select_loop_boundary_source(requested, next_pass->stamp, {}) != LoopBoundarySource::prepared_instrument)
                return false;
            max_worker_prepare_ns = std::max(max_worker_prepare_ns, next_pass->elapsed_ns);
            std::swap(active, prepared);
            active_next = next_pass->next;
            if (emitted + loop_length < cycles * loop_length) {
                ++requested.generation;
                work = prepare_on_worker(prepared, requested);
            }
        }
        if (splits != cycles - 1) return false;

        // Hold the worker through the wrap. Use the verified continuous render as
        // already decoded, authorized PCM, then try a fresh instrument at the next wrap.
        const std::vector<float> retained(previous.begin() + start, previous.begin() + end);
        std::vector<float> fallback_left(loop_length), fallback_right(loop_length);
        const TransportStamp late_stamp{2, 1}, fresh_stamp{2, 2};
        PreparedLoopPublication late_publication, fresh_publication;
        std::promise<void> missed_boundary;
        auto late_work = prepare_on_worker(standby, late_stamp, missed_boundary.get_future(), &late_publication);
        const auto at_boundary = late_publication.ready();
        const auto selected = select_loop_boundary_source(late_stamp,
            at_boundary ? std::optional{at_boundary->stamp} : std::nullopt, late_stamp);
        if (at_boundary || selected != LoopBoundarySource::retained_pcm) {
            missed_boundary.set_value();
            return false;
        }
        const auto remainder = host_block - loop_length % host_block;
        std::copy_n(retained.begin(), remainder, fallback_left.begin());
        std::copy_n(retained.begin(), remainder, fallback_right.begin());
        missed_boundary.set_value();
        const auto outdated = await_publication(late_publication, late_work);
        if (!outdated || !same_transport(outdated->stamp, late_stamp)) return false;
        std::copy(retained.begin() + remainder, retained.end(), fallback_left.begin() + remainder);
        std::copy(retained.begin() + remainder, retained.end(), fallback_right.begin() + remainder);
        if (fallback_left != retained || fallback_right != retained ||
            select_loop_boundary_source(fresh_stamp, outdated->stamp, late_stamp) != LoopBoundarySource::silence)
            return false;

        // A changed loop has its own authorized waveform. A completed worker for
        // the old interval must lose to that PCM even while fresh work is pending.
        constexpr uint32_t changed_start = 4096, changed_end = 6500;
        const std::vector<float> changed(previous.begin() + changed_start, previous.begin() + changed_end);
        using Inbox = portable_dsp_example::TransportEventInbox<clap_event_midi_t, 1>;
        const Inbox::Entry previous_release{late_stamp, stale_release[1]};
        Inbox inbox;
        fallback_left.resize(changed.size());
        fallback_right.resize(changed.size());
        std::promise<void> allow_updated_work;
        auto fresh_work = prepare_on_worker(standby, fresh_stamp, allow_updated_work.get_future(),
                                            &fresh_publication, changed_start);
        const auto pending_route = select_loop_boundary_source(fresh_stamp, outdated->stamp, fresh_stamp);
        const bool updated_work_pending = !fresh_publication.ready();
        if (pending_route == LoopBoundarySource::retained_pcm) {
            std::copy(changed.begin(), changed.end(), fallback_left.begin());
            std::copy(changed.begin(), changed.end(), fallback_right.begin());
        }
        allow_updated_work.set_value();
        if (!updated_work_pending || pending_route != LoopBoundarySource::retained_pcm) return false;
        if (std::equal(fallback_left.begin(), fallback_left.end(), retained.begin()) ||
            fallback_left != changed || fallback_right != changed ||
            select_loop_boundary_source(fresh_stamp, TransportStamp{1, 2}, fresh_stamp) != LoopBoundarySource::retained_pcm)
            return false;
        const auto fresh = await_publication(fresh_publication, fresh_work);
        if (!fresh || select_loop_boundary_source(fresh_stamp, fresh->stamp, fresh_stamp) !=
                          LoopBoundarySource::prepared_instrument) return false;
        // Deliver the already stamped release from a separate producer after
        // publication. The offline test joins the producer outside rendering.
        auto producer = std::async(std::launch::async, [&] {
            return inbox.try_push(previous_release) && !inbox.try_push({fresh_stamp, stale_release[1]});
        });
        if (!producer.get()) return false;
        Inbox::Entry late{};
        if (!inbox.try_pop(late) || inbox.try_pop(late)) return false;

        const auto render_boundary = [&](bool filter, std::size_t& next, float* left, float* right) {
            std::array<clap_event_midi_t, first_block_capacity> block{};
            std::size_t count = 0;
            while (next < events.size() && events[next].header.time < changed_start + first_block_frames) {
                auto current = events[next++];
                current.header.time -= changed_start;
                if (portable_dsp_example::append_transport_event(fresh_stamp, fresh_stamp, current, block, count) !=
                    TransportEventAdmission::accepted) return false;
            }
            if (count != 3) return false;
            const auto admission = portable_dsp_example::append_transport_event(fresh_stamp, filter ? late.stamp : fresh_stamp,
                                                                                late.event, block, count);
            if (admission != (filter ? TransportEventAdmission::stale_generation : TransportEventAdmission::accepted))
                return false;
            return run(left, right, first_block_frames, block.data(), static_cast<uint32_t>(count), standby) == CLAP_PROCESS_CONTINUE;
        };
        auto fresh_next = fresh->next_event;
        if (!render_boundary(true, fresh_next, fallback_left.data(), fallback_right.data()) ||
            !std::equal(fallback_left.begin(), fallback_left.begin() + first_block_frames, changed.begin()) ||
            !std::equal(fallback_right.begin(), fallback_right.begin() + first_block_frames, changed.begin())) return false;
        // The legitimate release later in the same interval still belongs to the
        // current generation and must reproduce both channels of the reference.
        std::vector<float> suffix_left(changed.size() - first_block_frames), suffix_right(suffix_left.size());
        if (!render_range(host_block, changed_start + first_block_frames, suffix_left, suffix_right, fresh_next, standby) ||
            !std::equal(suffix_left.begin(), suffix_left.end(), changed.begin() + first_block_frames)) return false;
        std::array<float, first_block_frames> wrong_left{}, wrong_right{};
        if (!rebuild_prefix(changed_start, fresh_next, standby) ||
            !render_boundary(false, fresh_next, wrong_left.data(), wrong_right.data()) || wrong_left != wrong_right ||
            std::equal(wrong_left.begin(), wrong_left.end(), changed.begin())) return false;

        // A fresh replacement does not yet have the notes from before the loop start.
        standby->reset(standby);
        std::array<float, 32> cold_left{}, cold_right{};
        if (run(cold_left.data(), cold_right.data(), static_cast<uint32_t>(cold_left.size()),
                nullptr, 0, standby) != CLAP_PROCESS_CONTINUE ||
            cold_left != cold_right ||
            std::any_of(cold_left.begin(), cold_left.end(), [](float sample) { return sample != 0; }) ||
            std::equal(cold_left.begin(), cold_left.end(), previous.begin() + start)) return false;
    }
    if (input_from_stdin) {
        std::printf("{\"sampleRateHz\":48000,\"frames\":10240,\"blockFrames\":[257,509],"
                  "\"identicalPartitions\":true,\"referencePcmTolerance\":1e-7,"
                  "\"rejectedCollapsedChannel\":true,\"resetSilent\":true,"
                  "\"recovery\":{\"clearedHeldNotes\":2,\"rejectedOldRelease\":true,\"restartedPcmIdentical\":true},"
                  "\"seek\":{\"targetFrames\":[3120,4096,4301],\"prefixBlockFrames\":257,\"suffixBlockFrames\":509,"
                  "\"exactContinuousPcm\":true,\"heldNotesOnlyMatched\":false},"
                  "\"loopRestart\":{\"startFrame\":4096,\"endFrame\":6500,\"passes\":3,"
                  "\"stalePacketsDropped\":3,\"diagnostic\":{\"code\":\"mpe-stale-transport-event\","
                  "\"admissionCode\":\"%s\","
                  "\"targetId\":\"second-a\",\"arrivalFrame\":4096,\"scheduledFrame\":6144},"
                  "\"exactContinuousPcm\":true,\"unfilteredNoteOffChangedPcm\":true}",
                  portable_dsp_example::transport_admission_code(TransportEventAdmission::stale_generation));
        if (standby)
            std::printf(",\"preparedLoop\":{\"startFrame\":3120,\"endFrameExclusive\":6144,\"passes\":3,"
                        "\"hostBlockFrames\":509,\"midBlockWraps\":2,\"exactContinuousPcm\":true,"
                        "\"coldReplacementMatched\":false,\"earlySwapRefused\":true,"
                        "\"workerPreparedPasses\":2,\"maxWorkerPreparationNs\":%llu},"
                        "\"lateLoopFallback\":{\"frames\":3024,\"selected\":\"retained-pcm\","
                        "\"exactContinuousPcm\":true,\"stalePreparationRejected\":true,"
                        "\"staleFallbackSelectsSilence\":true,\"freshPreparationMatched\":true},"
                        "\"workerPublication\":{\"firstCycleKeptRetainedPcm\":true,"
                        "\"supersededPreparationLostToAuthorizedPcm\":true,"
                        "\"updatedRange\":[4096,6500],\"exactUpdatedPcm\":true},"
                        "\"preparedLoopAdmission\":{\"boundaryFrame\":4096,\"staleGeneration\":1,"
                        "\"activeGeneration\":2,\"admissionCode\":\"stale-transport-event\","
                        "\"fullInboxRefused\":true,\"currentReleaseFrame\":6144,"
                        "\"exactContinuousPcm\":true,\"unfilteredReleaseChangedPcm\":true}",
                        static_cast<unsigned long long>(max_worker_prepare_ns));
        std::puts("}");
    }
    return true;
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
        constexpr double phase_step = 6.2831853071795864769 * 440.0 / 48000.0;
        passed = passed && plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE && left == right;
        for (std::size_t frame = 0; frame < left.size() && passed; ++frame) {
            const double attack = std::min(1.0, static_cast<double>(frame + 1) / 48);
            const double expected = (Polyphonic ? .0625 : .125) * attack * std::sin(phase_step * frame);
            passed = std::abs(left[frame] - expected) < 1e-6;
        }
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
    auto invalid_pressure = volume;
    invalid_pressure.header.time = 18;
    invalid_pressure.expression_id = CLAP_NOTE_EXPRESSION_PRESSURE;
    invalid_pressure.value = -0.25;
    auto pressure = invalid_pressure;
    pressure.header.time = 24;
    pressure.value = 0.25;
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
    if (render({&first.header, &second.header, &tune.header, &volume.header, &invalid.header,
                &invalid_pressure.header, &inaudible.header, &pressure.header, &off.header})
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
        {24, SineVoiceEventKind::note_gain, 9, 0, .03125f},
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

// The foreign voice has the same pitch and channel, so a wildcard choke fails.
bool check_stacked_adoption(const clap_plugin_t* plugin, const char* path, float output_gain = 1,
                            std::vector<float>* observed = nullptr, NativeProcessObservation* observation = nullptr) {
    using portable_dsp::SineVoiceEvent;
    using Kind = portable_dsp::SineVoiceEventKind;
    std::ifstream input(path, std::ios::binary | std::ios::ate);
    if (!input || input.tellg() > 512) return false;
    input.seekg(0);
    struct Note { int32_t id; int16_t key; uint32_t velocity, start, end; };
    Note first{}, second{};
    std::string version;
    uint32_t pressure_frame{}, pressure_value{};
    if (!(input >> version >> first.id >> first.key >> first.velocity >> first.start >> first.end
                           >> second.id >> second.key >> second.velocity >> second.start >> second.end
                           >> pressure_frame >> pressure_value) || version != "OSTF-CLAP-STACKED-1") return false;
    input >> std::ws;
    constexpr uint32_t release = 480;
    constexpr uint32_t foreign_id = 99;
    if (!input.eof() || first.id <= 0 || second.id <= 0 || first.id == second.id ||
        first.id == foreign_id || second.id == foreign_id || first.key < 0 || first.key > 127 ||
        first.key != second.key || first.velocity == 0 || first.velocity > 127 ||
        second.velocity == 0 || second.velocity > 127 || pressure_value == 0 || pressure_value > 127 ||
        first.start != 0 || !(first.start < second.start && second.start < pressure_frame &&
                             pressure_frame < first.end && first.end < second.end) ||
        second.end > 16000 || second.end - first.end <= release + 1) return false;

    const uint32_t stop_frame = first.end + release + 1;
    const uint32_t foreign_end = second.end + 64;
    const uint32_t frames = second.end + release + 64;
    const Note foreign{foreign_id, first.key, 48, 0, foreign_end};
    const auto note_event = [](const Note& note, uint32_t time, uint16_t type) {
        return clap_event_note_t{{sizeof(clap_event_note_t), time, CLAP_CORE_EVENT_SPACE_ID, type, 0},
                                note.id, 0, 0, note.key,
                                type == CLAP_EVENT_NOTE_ON ? static_cast<double>(note.velocity) / 127 : 0.0};
    };
    const auto first_on = note_event(first, first.start, CLAP_EVENT_NOTE_ON);
    const auto foreign_on = note_event(foreign, foreign.start, CLAP_EVENT_NOTE_ON);
    const auto second_on = note_event(second, second.start, CLAP_EVENT_NOTE_ON);
    const auto first_off = note_event(first, first.end, CLAP_EVENT_NOTE_OFF);
    const auto foreign_choke = note_event(foreign, foreign.end, CLAP_EVENT_NOTE_CHOKE);
    const auto gain_ratio = static_cast<double>(pressure_value) / 127;
    auto gain = note_volume_event(pressure_frame, gain_ratio, 0, first.key);
    gain.note_id = first.id;
    const auto level = [](const Note& note) { return .125f * static_cast<float>(static_cast<double>(note.velocity) / 127); };
    const auto frequency = 440 * std::exp2((first.key - 69) / 12.0);

    float max_difference = 0;
    const auto render = [&](bool cancel, uint32_t step, std::vector<float>& left) {
        const auto second_end = note_event(second, cancel ? stop_frame : second.end,
                                           cancel ? CLAP_EVENT_NOTE_CHOKE : CLAP_EVENT_NOTE_OFF);
        constexpr std::size_t event_count = 7;
        const std::array<const clap_event_header_t*, event_count> stream{
            &first_on.header, &foreign_on.header, &second_on.header, &gain.header,
            &first_off.header, &second_end.header, &foreign_choke.header,
        };
        std::vector<float> right(frames), expected(frames), scratch(frames);
        const portable_dsp::ProcessSpec spec{48000, frames, 1};
        const auto mix = [&](const auto& events) {
            portable_dsp::SineVoice voice;
            if (!voice.prepare(spec, {48, release}) || !voice.process(scratch.data(), frames, events, std::size(events))) return false;
            for (std::size_t i = 0; i < frames; ++i) expected[i] += scratch[i];
            return true;
        };
        const SineVoiceEvent first_events[]{{first.start, Kind::note_on, static_cast<uint32_t>(first.id), frequency, level(first)},
            {pressure_frame, Kind::note_gain, static_cast<uint32_t>(first.id), 0, level(first) * static_cast<float>(gain_ratio)},
            {first.end, Kind::note_off, static_cast<uint32_t>(first.id)}};
        const SineVoiceEvent second_events[]{{second.start, Kind::note_on, static_cast<uint32_t>(second.id), frequency, level(second)},
            {second_end.header.time, cancel ? Kind::note_choke : Kind::note_off, static_cast<uint32_t>(second.id)}};
        const SineVoiceEvent foreign_events[]{{0, Kind::note_on, foreign_id, frequency, level(foreign)},
            {foreign.end, Kind::note_choke, foreign_id}};
        if (!mix(first_events) || !mix(foreign_events) || !mix(second_events)) return false;

        struct Capture {
            std::array<clap_event_note_t, 3> ends{};
            std::size_t count{};
            uint32_t offset{};
            uint32_t length{};
        } capture;
        const clap_output_events_t output{&capture, [](const clap_output_events_t* list, const clap_event_header_t* header) {
            auto& sink = *static_cast<Capture*>(list->ctx);
            if (header->type != CLAP_EVENT_NOTE_END || header->size != sizeof(clap_event_note_t) ||
                header->time >= sink.length || sink.count == sink.ends.size()) return false;
            auto& note = sink.ends[sink.count++];
            note = *reinterpret_cast<const clap_event_note_t*>(header);
            note.header.time += sink.offset;
            return true;
        }};
        plugin->reset(plugin);
        std::size_t next = 0;
        for (uint32_t offset = 0; offset < frames;) {
            capture.offset = offset;
            capture.length = std::min(step, frames - offset);
            std::array<clap_event_note_t, event_count> notes{};
            auto expression = gain;
            std::vector<const clap_event_header_t*> pending;
            while (next < stream.size() && stream[next]->time < offset + capture.length) {
                const auto index = next++;
                const auto* header = stream[index];
                if (header->type == CLAP_EVENT_NOTE_EXPRESSION) {
                    expression.header.time -= offset;
                    pending.push_back(&expression.header);
                } else {
                    notes[index] = *reinterpret_cast<const clap_event_note_t*>(header);
                    notes[index].header.time -= offset;
                    pending.push_back(&notes[index].header);
                }
            }
            const clap_input_events_t incoming{&pending,
                [](const clap_input_events_t* events) {
                    return static_cast<uint32_t>(static_cast<const std::vector<const clap_event_header_t*>*>(events->ctx)->size());
                },
                [](const clap_input_events_t* events, uint32_t index) {
                    return (*static_cast<const std::vector<const clap_event_header_t*>*>(events->ctx))[index];
                }};
            float* buffers[]{left.data() + offset, right.data() + offset};
            clap_audio_buffer_t stereo{buffers, nullptr, 2, 0, 0};
            clap_process_t block{};
            block.frames_count = capture.length;
            block.audio_outputs_count = 1;
            block.audio_outputs = &stereo;
            block.in_events = &incoming;
            block.out_events = &output;
            if (observation ? !observation->process(plugin, block)
                            : plugin->process(plugin, &block) != CLAP_PROCESS_CONTINUE) return false;
            offset += capture.length;
        }
        if (capture.count != 3 || left != right || next != stream.size()) return false;
        for (std::size_t i = 0; i < frames; ++i)
            max_difference = std::max(max_difference, std::abs(left[i] - expected[i] * output_gain));
        if (max_difference > 1e-7f) return false;
        const auto ended = [&](std::size_t index, const Note& note, uint32_t frame) {
            const auto& event = capture.ends[index];
            return event.note_id == note.id && event.header.time == frame && event.port_index == 0 &&
                   event.channel == 0 && event.key == note.key;
        };
        if (!ended(0, first, first.end + release)) return false;
        if (!cancel) return ended(1, foreign, foreign.end) && ended(2, second, second.end + release);
        if (!ended(1, second, stop_frame) || !ended(2, foreign, foreign.end)) return false;
        return std::any_of(left.begin() + stop_frame, left.begin() + foreign.end, [](float sample) { return sample != 0; }) &&
               std::all_of(left.begin() + foreign.end, left.end(), [](float sample) { return sample == 0; });
    };
    std::vector<float> ordinary(frames), cancelled(frames), partitioned(frames);
    if (!render(false, 257, ordinary) || !render(true, 257, cancelled) ||
        !render(true, 509, partitioned) || cancelled != partitioned ||
        !std::equal(ordinary.begin(), ordinary.begin() + stop_frame, cancelled.begin())) return false;
    if (observation) {
        for (unsigned repetition = 0; repetition < 64; ++repetition) {
            if (!render(true, 257, partitioned) || cancelled != partitioned) return false;
        }
        return true;
    }
    if (observed) {
        *observed = std::move(ordinary);
        return true;
    }
    std::printf("{\"sampleRateHz\":48000,\"frames\":%u,\"cancelFrame\":%u,\"endedBeforeCancel\":%d,"
                "\"cancelledNoteId\":%d,\"unaffectedNoteId\":%u,\"unaffectedEndFrame\":%u,"
                "\"blockFrames\":[257,509],\"partitionedPcmEqual\":true,\"directPcmTolerance\":1e-7,"
                "\"maxAbsolutePcmDifference\":%.9g}\n",
                frames, stop_frame, first.id, second.id, foreign_id, foreign.end, static_cast<double>(max_difference));
    return true;
}

enum class InstrumentStateMode { none, save, recall };

bool observe_isolated_instrument_gain(const clap_plugin_entry_t& entry, const char* module_path) {
#ifdef _WIN32
    constexpr uint32_t rate = 48000, frames = 12000, step_frame = 3600;
    constexpr double ratio = 32.0 / 127;
    constexpr float tolerance = 0x1p-22f;
    constexpr unsigned repeats = 8;
    constexpr std::array<uint32_t, 2> partitions{144, 1024};
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    const auto* descriptor = factory ? factory->get_plugin_descriptor(factory, 0) : nullptr;
    if (!descriptor || std::strcmp(descriptor->id, "org.ostf.portable-dsp.sine-clap-notes-preview") != 0) return false;
    const clap_host_t host{CLAP_VERSION, nullptr, "Portable DSP isolated gain probe", "OSTF contributors", "", "0.1",
                           nullptr, host_request, host_request, host_request};
    const auto destroy = [](const clap_plugin_t* plugin) { plugin->destroy(plugin); };
    using Plugin = std::unique_ptr<const clap_plugin_t, decltype(destroy)>;
    const Plugin first(factory->create_plugin(factory, &host, descriptor->id), destroy);
    const Plugin second(factory->create_plugin(factory, &host, descriptor->id), destroy);
    if (!first || !second || !first->init(first.get()) || !second->init(second.get())) return false;

    NativeProcessObservation observation;
    if (!observation.heap.install([&] {
            if (!first->activate(first.get(), rate, 1, partitions.back())) return false;
            first->deactivate(first.get());
            return true;
        }) || !observation.io.calibrate(std::filesystem::path(module_path).c_str())) {
        std::fputs("Could not calibrate the isolated gain module's Debug CRT and synchronous read controls.\n", stderr);
        return false;
    }

    using Audio = std::array<float, frames>;
    enum class Expression { clean, pressure, output_gain };
    const auto render = [&](const clap_plugin_t* plugin, uint32_t block_frames, bool target, Expression expression,
                            Audio& left) {
        // Serialized reference preset with gain .5. Restore outside the callback on every run.
        constexpr std::array<uint8_t, 12> preset{'P', 'D', 'S', 'P', 1, 0, 0, 0, 0, 0, 0, 63};
        StateStream supplied;
        supplied.size = preset.size();
        std::memcpy(supplied.bytes.data(), preset.data(), preset.size());
        const clap_istream_t stream{&supplied, read_state};
        const auto* state = static_cast<const clap_plugin_state_t*>(plugin->get_extension(plugin, CLAP_EXT_STATE));
        if (!state || !state->load(plugin, &stream) || !plugin->activate(plugin, rate, 1, block_frames)) return false;
        const bool started = plugin->start_processing(plugin);
        const uint32_t on = target ? 0 : 2400;
        const uint32_t off = target ? 4800 : 7200;
        const int32_t id = target ? 7 : 9;
        const auto note = [id](uint32_t type, uint32_t time, double velocity) {
            return clap_event_note_t{{sizeof(clap_event_note_t), time, CLAP_CORE_EVENT_SPACE_ID,
                                      static_cast<uint16_t>(type), 0}, id, 0, 0, 69, velocity};
        };
        Audio right{};
        bool passed = started;
        for (uint32_t offset = 0; passed && offset < frames;) {
            const auto length = std::min(block_frames, frames - offset);
            const auto contains = [&](uint32_t time) { return offset <= time && time < offset + length; };
            auto start = note(CLAP_EVENT_NOTE_ON, contains(on) ? on - offset : 0, (target ? 64.0 : 96.0) / 127);
            auto end = note(CLAP_EVENT_NOTE_OFF, contains(off) ? off - offset : 0, 0);
            auto gain = event(contains(step_frame) ? step_frame - offset : 0, .5 * ratio);
            auto pressure = note_volume_event(gain.header.time, ratio, 0, 69);
            pressure.expression_id = CLAP_NOTE_EXPRESSION_PRESSURE;
            pressure.note_id = id;
            struct Events {
                std::array<const clap_event_header_t*, 3> headers{};
                uint32_t count{};
            } events;
            if (contains(on)) events.headers[events.count++] = &start.header;
            if (expression != Expression::clean && contains(step_frame))
                events.headers[events.count++] = expression == Expression::output_gain ? &gain.header : &pressure.header;
            if (contains(off)) events.headers[events.count++] = &end.header;
            const clap_input_events_t input{&events,
                [](const clap_input_events_t* list) { return static_cast<const Events*>(list->ctx)->count; },
                [](const clap_input_events_t* list, uint32_t index) {
                    return static_cast<const Events*>(list->ctx)->headers[index];
                }};
            float* channels[]{left.data() + offset, right.data() + offset};
            clap_audio_buffer_t stereo{channels, nullptr, 2, 0, 0};
            clap_process_t block{};
            block.steady_time = offset;
            block.frames_count = length;
            block.in_events = &input;
            block.audio_outputs = &stereo;
            block.audio_outputs_count = 1;
            passed = observation.process(plugin, block);
            offset += length;
        }
        if (started) plugin->stop_processing(plugin);
        plugin->deactivate(plugin);
        return passed && left == right;
    };

    Audio clean{}, native{}, untouched{}, actual{}, peer{}, short_pcm{};
    if (!render(first.get(), partitions.front(), true, Expression::clean, clean) ||
        !render(first.get(), partitions.front(), true, Expression::pressure, native) ||
        !render(second.get(), partitions.front(), false, Expression::clean, untouched) ||
        std::none_of(clean.begin() + step_frame, clean.begin() + 4800, [](float sample) { return sample != 0; }) ||
        std::none_of(untouched.begin() + step_frame, untouched.begin() + 4800, [](float sample) { return sample != 0; }))
        return false;
    float max_error = 0;
    for (auto size : partitions) {
        for (unsigned run = 0; run < repeats; ++run) {
            if (!render(first.get(), size, true, Expression::output_gain, actual) ||
                !render(second.get(), size, false, Expression::clean, peer) || peer != untouched) return false;
            if (size == partitions.front() && run == 0) short_pcm = actual;
            if (actual != short_pcm) return false;
            for (std::size_t i = 0; i < frames; ++i) {
                const float expected = i < step_frame ? clean[i] : clean[i] * static_cast<float>(ratio);
                const float error = std::abs(actual[i] - native[i]);
                if (!std::isfinite(error) || error > tolerance || std::abs(actual[i] - expected) > tolerance ||
                    (i < step_frame && error != 0)) return false;
                max_error = std::max(max_error, error);
            }
        }
    }
    std::printf("{\"scope\":\"native-clap-isolated-output-gain-process-observation\","
                "\"framesPerAudition\":%u,\"gainStepFrame\":%u,\"blockFrames\":[%u,%u],\"repetitions\":%u,"
                "\"untargetedPcmEqual\":true,\"partitionedPcmEqual\":true,\"nativePressureMaxAbsoluteError\":%.9g}\n",
                frames, step_frame, partitions.front(), partitions.back(), repeats, static_cast<double>(max_error));
    return observation.report();
#else
    (void)entry;
    (void)module_path;
    std::fputs("CLAP Debug CRT and synchronous I/O observation requires the Windows reference host.\n", stderr);
    return false;
#endif
}

bool transfer_instrument_state(const clap_plugin_t* plugin, InstrumentStateMode mode, const char* adoption_path) {
    const auto* params = static_cast<const clap_plugin_params_t*>(plugin->get_extension(plugin, CLAP_EXT_PARAMS));
    const auto* state = static_cast<const clap_plugin_state_t*>(plugin->get_extension(plugin, CLAP_EXT_STATE));
    if (!params || !state) return false;
    double before{};
    if (!params->get_value(plugin, 0, &before) || before != 1) return false;
    if (mode == InstrumentStateMode::save) {
        EventList changes{event(0, 0), event(0, 1), event(0, .5)};
        const clap_input_events_t events{&changes, event_count, get_event};
        params->flush(plugin, &events, nullptr);
    } else {
        // Only consume the bounded, local state delivered by the reference caller.
        std::array<char, 33> line{};
        if (!std::cin.getline(line.data(), line.size())) return false;
        const auto data = gain_session::from_hex(line.data());
        if (data.empty()) return false;
        StateStream supplied;
        if (data.size() >= supplied.bytes.size()) return false;
        supplied.size = data.size();
        std::memcpy(supplied.bytes.data(), data.data(), data.size());
        const clap_istream_t input{&supplied, read_state};
        if (!state->load(plugin, &input)) {
            double after{};
            if (!params->get_value(plugin, 0, &after) || after != before) return false;
            std::puts("{\"status\":\"state-refused\",\"gain\":1}");
            return true;
        }
    }
    double gain{};
    if (!params->get_value(plugin, 0, &gain) || gain != .5) return false;
    std::vector<float> observed;
    if (adoption_path) {
        if (!plugin->activate(plugin, 48000, 1, 640)) return false;
        const bool started = plugin->start_processing(plugin);
        const bool rendered = started && check_stacked_adoption(plugin, adoption_path, .5f, &observed);
        if (started) plugin->stop_processing(plugin);
        plugin->deactivate(plugin);
        if (!rendered) return false;
    } else if (!check_recalled_sine<true>(plugin)) {
        return false;
    }
    StateStream saved;
    const clap_ostream_t output{&saved, write_state};
    if (!state->save(plugin, &output) || saved.size != 12) return false;
    const auto hex = gain_session::to_hex(
        std::string(reinterpret_cast<const char*>(saved.bytes.data()), saved.size));
    std::printf("{\"status\":\"render-matched\",\"gain\":0.5,\"stateHex\":\"%s\"", hex.c_str());
    if (adoption_path) {
        // The stack check also verifies that both channels carry the same samples.
        const auto pcm = gain_session::to_hex(std::string(reinterpret_cast<const char*>(observed.data()),
                                                          observed.size() * sizeof(float)));
        std::printf(",\"frames\":%zu,\"sampleRateHz\":48000,\"perChannelNativeFloat32Hex\":\"%s\"",
                    observed.size(), pcm.c_str());
    }
    std::puts("}");
    return true;
}

bool test_ump_plugin(const clap_plugin_entry_t& entry, const char* observation_module, bool capture_only,
                     bool with_transport) {
    static constexpr uint32_t frames = 8000;
    struct Packet { uint32_t frame, header, value; };
    std::vector<Packet> packets;
    for (std::cin >> std::ws; !std::cin.eof(); std::cin >> std::ws) {
        Packet packet{};
        if (packets.size() == 64 ||
            !(std::cin >> std::dec >> packet.frame >> std::hex >> packet.header >> packet.value) ||
            packet.frame >= frames || (!packets.empty() && packet.frame < packets.back().frame)) return false;
        packets.push_back(packet);
    }
    if (packets.empty()) return false;
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    if (!factory || factory->get_plugin_count(factory) != 1) return false;
    ParameterNotices notices;
    const clap_host_t host{CLAP_VERSION, &notices, "Portable DSP UMP test", "OSTF contributors", "", "0.1",
        [](const clap_host_t* self, const char* extension) -> const void* {
            static constexpr clap_host_note_ports_t ports{
                [](const clap_host_t*) -> uint32_t { return CLAP_NOTE_DIALECT_MIDI2; },
                [](const clap_host_t*, uint32_t) {},
            };
            return std::strcmp(extension, CLAP_EXT_NOTE_PORTS) == 0 ? &ports : host_extension(self, extension);
        }, host_request, host_request, host_request};
    const auto destroy = [](const clap_plugin_t* p) { p->destroy(p); };
    const auto* descriptor = factory->get_plugin_descriptor(factory, 0);
    if (!descriptor) return false;
    const bool dual = std::strcmp(descriptor->id, "org.ostf.portable-dsp.sine-ump-mpe-reference") == 0;
    if (!dual && std::strcmp(descriptor->id, "org.ostf.portable-dsp.sine-ump-reference") != 0) return false;
    const auto create = [&] { return factory->create_plugin(factory, &host, descriptor->id); };
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> plugin(create(), destroy);
    if (!plugin || !plugin->init(plugin.get())) return false;
    NativeProcessObservation observation;
    if (observation_module) {
#ifdef _WIN32
        if (!observation.heap.install([&] {
                const std::unique_ptr<const clap_plugin_t, decltype(destroy)> control(create(), destroy);
                return control && control->init(control.get());
            }) || !observation.io.calibrate(std::filesystem::path(observation_module).c_str())) {
            std::fputs("Could not calibrate CLAP allocation, free and synchronous read controls.\n", stderr);
            return false;
        }
#else
        std::fputs("CLAP heap and I/O observation requires the Windows reference host.\n", stderr);
        return false;
#endif
    }
    const auto* notes = static_cast<const clap_plugin_note_ports_t*>(plugin->get_extension(plugin.get(), CLAP_EXT_NOTE_PORTS));
    clap_note_port_info_t port{};
    if (!notes || notes->count(plugin.get(), true) != 1 || !notes->get(plugin.get(), 0, true, &port) ||
        port.preferred_dialect != CLAP_NOTE_DIALECT_MIDI2 ||
        port.supported_dialects != (CLAP_NOTE_DIALECT_MIDI2 | (dual ? CLAP_NOTE_DIALECT_MIDI : 0)) ||
        !plugin->activate(plugin.get(), 48000, 1, frames)) return false;
    const auto started = plugin->start_processing(plugin.get());
    enum class ExtraMidi { none, mixed_route, outside_route };
    const auto render = [&](uint32_t block_size, std::array<float, frames>& left,
                            ExtraMidi extra = ExtraMidi::none) {
        plugin->reset(plugin.get());
        std::array<float, frames> right{};
        std::size_t next = 0;
        for (uint32_t offset = 0; offset < frames;) {
            const uint32_t length = std::min(block_size, frames - offset);
            std::vector<clap_event_midi2_t> events;
            while (next < packets.size() && packets[next].frame < offset + length) {
                const auto& packet = packets[next++];
                events.push_back({{sizeof(clap_event_midi2_t), packet.frame - offset, CLAP_CORE_EVENT_SPACE_ID,
                                   CLAP_EVENT_MIDI2, 0}, 0, {packet.header, packet.value, 0, 0}});
            }
            constexpr uint32_t probe_frame = 3500;
            const bool has_probe = extra != ExtraMidi::none && offset <= probe_frame && probe_frame < offset + length;
            const auto probe_offset = has_probe ? probe_frame - offset : 0;
            const bool mix = extra == ExtraMidi::mixed_route;
            const clap_event_midi_t foreign{{sizeof(clap_event_midi_t), probe_offset, CLAP_CORE_EVENT_SPACE_ID,
                                            CLAP_EVENT_MIDI, 0}, 0,
                                           {static_cast<uint8_t>(mix ? 0xd1 : 0x98),
                                            static_cast<uint8_t>(mix ? 0 : 69),
                                            static_cast<uint8_t>(mix ? 0 : 100)}};
            const auto insertion = std::upper_bound(events.begin(), events.end(), probe_offset,
                [](uint32_t time, const clap_event_midi2_t& event) { return time < event.header.time; });
            struct Input {
                const std::vector<clap_event_midi2_t>& ump;
                const clap_event_midi_t& foreign;
                std::size_t foreign_index;
                uint32_t foreign_count;
            } event_list{events, foreign, static_cast<std::size_t>(insertion - events.begin()),
                         has_probe ? (mix ? 1u : 257u) : 0u};
            const clap_input_events_t input{
                &event_list,
                [](const clap_input_events_t* list) {
                    const auto& rows = *static_cast<const Input*>(list->ctx);
                    return static_cast<uint32_t>(rows.ump.size()) + rows.foreign_count;
                },
                [](const clap_input_events_t* list, uint32_t index) -> const clap_event_header_t* {
                    const auto& rows = *static_cast<const Input*>(list->ctx);
                    if (index >= rows.foreign_index) {
                        if (index - rows.foreign_index < rows.foreign_count) return &rows.foreign.header;
                        index -= rows.foreign_count;
                    }
                    if (index < rows.ump.size()) return &rows.ump[index].header;
                    return nullptr;
                },
            };
            float* channels[] = {left.data() + offset, right.data() + offset};
            clap_audio_buffer_t audio{};
            audio.channel_count = 2;
            audio.data32 = channels;
            clap_process_t process{};
            process.steady_time = offset;
            process.frames_count = length;
            process.audio_outputs = &audio;
            process.audio_outputs_count = 1;
            process.in_events = &input;
            clap_event_transport_t transport{};
            transport.header = {sizeof(transport), 0, CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_TRANSPORT, 0};
            transport.flags = CLAP_TRANSPORT_HAS_SECONDS_TIMELINE | CLAP_TRANSPORT_IS_PLAYING;
            transport.song_pos_seconds = (static_cast<int64_t>(offset) * CLAP_SECTIME_FACTOR) / 48000;
            if (with_transport) process.transport = &transport;
            if (mix) {
                left.fill(0.25f);
                right.fill(0.25f);
                return plugin->process(plugin.get(), &process) == CLAP_PROCESS_ERROR && left == right &&
                    std::all_of(left.begin(), left.end(), [](float sample) { return sample == 0.25f; });
            }
            if (observation_module ? !observation.process(plugin.get(), process)
                                   : plugin->process(plugin.get(), &process) != CLAP_PROCESS_CONTINUE) return false;
            offset += length;
        }
        return left == right;
    };
    std::array<float, frames> whole{}, split{};
    const bool probe_routes = dual && !capture_only && !observation_module;
    const bool checked_mix = !probe_routes || (started && render(frames, split, ExtraMidi::mixed_route));
    const auto observed_extra = dual && observation_module ? ExtraMidi::outside_route : ExtraMidi::none;
    const bool passed = started && checked_mix && (capture_only ? render(509, whole)
        : render(frames, whole) && render(509, split, observed_extra) && whole == split);
    const bool routed = passed && (!probe_routes || (render(509, split, ExtraMidi::outside_route) && whole == split));
    if (started) plugin->stop_processing(plugin.get());
    plugin->deactivate(plugin.get());
    if (!routed) return false;
    if (observation_module) return observation.report();
    std::cout << std::setprecision(std::numeric_limits<float>::max_digits10);
    for (float sample : whole) std::cout << sample << '\n';
    return true;
}

bool check_preset_fallback_audio(const clap_plugin_t* plugin, const char* input_path, const char* observation_module) {
    using portable_dsp_example::LoopBoundarySource;
    using portable_dsp_example::PreparedLoopPublication;
    using portable_dsp_example::TransportStamp;
    using portable_dsp_example::select_loop_boundary_source;
    using namespace portable_dsp_example::preset_audition;
    constexpr uint32_t max_block = 509;
    Input retained;
    if (!retained.read(input_path)) return false;
    StateStream saved{};
    saved.size = retained.state.size();
    std::copy(retained.state.begin(), retained.state.end(), saved.bytes.begin());
    const auto* state = static_cast<const clap_plugin_state_t*>(plugin->get_extension(plugin, CLAP_EXT_STATE));
    const auto* params = static_cast<const clap_plugin_params_t*>(plugin->get_extension(plugin, CLAP_EXT_PARAMS));
    const clap_istream_t stream{&saved, read_state};
    double gain{};
    if (!state || !params || !state->load(plugin, &stream) || !params->get_value(plugin, 0, &gain) || gain != .5)
        return false;

    const auto& retained_left = retained.left;
    const auto& retained_right = retained.right;
    std::array<float, frames> left{}, right{};
    if (std::none_of(retained_left.begin(), retained_left.end(), [](float value) { return value != 0; }))
        return false;

    NativeProcessObservation observation;
    if (observation_module) {
#ifdef _WIN32
        if (!observation.heap.install([] {
                auto control = std::make_unique<std::vector<float>>(64);
                return control->size() == 64;
            }) || !observation.io.calibrate(std::filesystem::path(observation_module).c_str())) {
            std::fputs("Expected calibrated heap and read controls using the shared Windows Debug CRT.\n", stderr);
            return false;
        }
#else
        std::fputs("The calibrated heap and process I/O check requires the Windows reference host.\n", stderr);
        return false;
#endif
    }
    if (!plugin->activate(plugin, rate, 1, max_block)) return false;
    if (!plugin->start_processing(plugin)) {
        plugin->deactivate(plugin);
        return false;
    }
    const auto simulate = [&](uint32_t partition, int& max_error, unsigned& split_count) {
        plugin->reset(plugin);
        constexpr TransportStamp late{7, 1}, stale{7, 2}, ready{7, 3};
        constexpr std::array stamps{late, stale, ready};
        constexpr std::array wanted{LoopBoundarySource::retained_pcm, LoopBoundarySource::silence,
                                    LoopBoundarySource::prepared_instrument};
        PreparedLoopPublication late_publication, ready_publication;
        unsigned native_blocks = 0;
        for (uint32_t pass = 0; pass < stamps.size(); ++pass) {
            const auto requested = stamps[pass];
            const auto* publication = pass == 2 ? &ready_publication : &late_publication;
            // Publication is on a worker. The test joins it outside the callback.
            if (pass == 2) std::async(std::launch::async, [&] { ready_publication.publish({ready, 0}); }).get();
            const std::optional<TransportStamp> authorized{pass == 2 ? ready : late};
            auto route = LoopBoundarySource::silence;
            for (uint32_t offset = 0; offset < frames;) {
                const auto absolute = pass * frames + offset;
                const auto length = std::min(partition - absolute % partition, frames - offset);
                const auto callback = [&] {
                    if (offset == 0) {
                        const auto prepared = publication->ready();
                        route = select_loop_boundary_source(requested, prepared ? std::optional{prepared->stamp} : std::nullopt,
                                                            authorized);
                    }
                    if (route == LoopBoundarySource::retained_pcm) {
                        std::copy_n(retained_left.data() + offset, length, left.data() + offset);
                        std::copy_n(retained_right.data() + offset, length, right.data() + offset);
                    } else if (route == LoopBoundarySource::silence) {
                        std::fill_n(left.data() + offset, length, 0.0f);
                        std::fill_n(right.data() + offset, length, 0.0f);
                    } else {
                        ++native_blocks;
                        std::array<clap_event_midi_t, 2> events{};
                        uint32_t count = 0;
                        if (offset <= note_on && note_on < offset + length) events[count++] = midi_event(note_on - offset, 0x90, 69, 80);
                        if (offset <= note_off && note_off < offset + length) events[count++] = midi_event(note_off - offset, 0x80, 69, 0);
                        MidiEvents midi{events.data(), count};
                        const clap_input_events_t queue{&midi, midi_event_count, midi_event_at};
                        float* channels[]{left.data() + offset, right.data() + offset};
                        clap_audio_buffer_t stereo{channels, nullptr, 2, 0, 0};
                        clap_process_t block{};
                        block.steady_time = absolute;
                        block.frames_count = length;
                        block.audio_outputs = &stereo;
                        block.audio_outputs_count = 1;
                        block.in_events = &queue;
                        return plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE;
                    }
                    return true;
                };
#ifdef _WIN32
                if (!(observation_module ? observation.measure_callback(callback) : callback())) return false;
#else
                if (!callback()) return false;
#endif
                if (route != wanted[pass]) return false;
                // The result that missed the boundary cannot replace the selected PCM mid-cycle.
                if (pass == 0 && offset == 0)
                    std::async(std::launch::async, [&] { late_publication.publish({late, 0}); }).get();
                offset += length;
            }
            if (pass + 1 < stamps.size() && ((pass + 1) * frames) % partition) ++split_count;
            if (pass == 0 && (left != retained_left || right != retained_right)) return false;
            if (pass < 2 && native_blocks != 0) return false;
            if (pass == 1 && (!std::all_of(left.begin(), left.end(), [](float v) { return v == 0; }) || left != right))
                return false;
        }
        if (native_blocks == 0) return false;
        for (std::size_t i = 0; i < frames; ++i) {
            for (const auto& [actual, reference] : {std::pair{left[i], retained_left[i]}, std::pair{right[i], retained_right[i]}}) {
                if (!std::isfinite(actual) || std::abs(actual) >= 1) return false;
                max_error = std::max(max_error, std::abs(static_cast<int>(std::lround(actual * pcm_scale)) -
                                                        static_cast<int>(reference * pcm_scale)));
            }
        }
        return max_error <= 1;
    };
    int max_error = 0;
    unsigned splits = 0;
    const bool passed = simulate(257, max_error, splits) && simulate(509, max_error, splits) && splits == 4;
    plugin->stop_processing(plugin);
    plugin->deactivate(plugin);
    if (!passed) return false;
    std::printf("{\"status\":\"verified\",\"framesPerCycle\":%u,\"blockFrames\":[257,509],"
                "\"routes\":[\"retained-pcm\",\"silence\",\"prepared-instrument\"],\"boundarySplits\":%u,"
                "\"retainedExact\":true,\"maxRestoredPcm24CodeError\":%d}\n", frames, splits, max_error);
    return !observation_module || observation.report();
}

bool check_score_tuning(const clap_plugin_t* plugin, const char* path) {
    using portable_dsp_example::ScoreTuningState;
    uint32_t frames = 10000;
    std::ifstream file(path, std::ios::binary);
    const clap_istream_t stream{&file, [](const clap_istream_t* input, void* data, uint64_t size) -> int64_t {
        auto& source = *static_cast<std::ifstream*>(input->ctx);
        source.read(static_cast<char*>(data), static_cast<std::streamsize>(size));
        return source.bad() ? -1 : source.gcount();
    }};
    ScoreTuningState score{};
    if (!file || !score.load(&stream) || !score.count) return false;

    struct Capture {
        std::array<clap_event_note_t, 8> ends{};
        uint32_t count{}, frame{}, length{};
    };
    struct Events {
        std::array<clap_event_note_t, ScoreTuningState::limit> notes{};
        std::array<clap_event_note_expression_t, ScoreTuningState::limit> tuning{};
        std::array<const clap_event_header_t*, ScoreTuningState::limit> headers{};
        uint32_t count{};
    };
    std::vector<std::array<uint32_t, 3>> expected_ends;
    for (uint32_t i = 0; i < score.count; ++i) {
        const auto& record = score.records[i];
        if (record.kind == 1) {
            frames = std::max(frames, record.frame + 481);
            expected_ends.push_back({record.frame + 480, record.id, record.pitch});
        }
    }
    if (frames > 96000) return false;
    // NOTE_END notifications that share a frame are compared independently of voice slot order.
    std::sort(expected_ends.begin(), expected_ends.end());

    int64_t steady_frame = 0;
    const auto render = [&](std::array<uint32_t, 2> partition, std::vector<float>& pcm) {
        plugin->reset(plugin);
        Capture capture{};
        const clap_output_events_t out{&capture, [](const clap_output_events_t* list, const clap_event_header_t* header) {
            auto& sink = *static_cast<Capture*>(list->ctx);
            if (header->space_id != CLAP_CORE_EVENT_SPACE_ID || header->type != CLAP_EVENT_NOTE_END ||
                header->size != sizeof(clap_event_note_t) || header->time >= sink.length ||
                sink.count >= sink.ends.size()) return false;
            auto& captured = sink.ends[sink.count++];
            captured = *reinterpret_cast<const clap_event_note_t*>(header);
            captured.header.time += sink.frame;
            return true;
        }};
        std::array<float, 640> left{}, right{};
        float* channels[]{left.data(), right.data()};
        uint32_t next = 0;
        for (std::size_t index = 0; capture.frame < frames; ++index) {
            capture.length = std::min(partition[index % partition.size()], frames - capture.frame);
            Events staged{};
            while (next < score.count && score.records[next].frame < capture.frame + capture.length) {
                const auto& e = score.records[next++];
                const auto i = staged.count++;
                const auto offset = e.frame - capture.frame;
                if (e.kind == 2) {
                    auto& target = staged.tuning[i];
                    target = {{sizeof(target), offset, CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_NOTE_EXPRESSION, 0},
                              CLAP_NOTE_EXPRESSION_TUNING, e.id, 0, 0, e.pitch, 240 * (e.value - .5)};
                    staged.headers[i] = &target.header;
                } else {
                    auto& target = staged.notes[i];
                    const auto kind = static_cast<uint16_t>(e.kind == 0 ? CLAP_EVENT_NOTE_ON : CLAP_EVENT_NOTE_OFF);
                    target = {{sizeof(target), offset, CLAP_CORE_EVENT_SPACE_ID, kind, 0}, e.id, 0, 0, e.pitch, e.value};
                    staged.headers[i] = &target.header;
                }
            }
            const clap_input_events_t input{
                &staged,
                [](const clap_input_events_t* list) { return static_cast<const Events*>(list->ctx)->count; },
                [](const clap_input_events_t* list, uint32_t i) { return static_cast<const Events*>(list->ctx)->headers[i]; }
            };
            clap_audio_buffer_t stereo{channels, nullptr, 2, 0, 0};
            clap_event_transport_t transport{};
            transport.header = {sizeof(transport), 0, CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_TRANSPORT, 0};
            transport.flags = CLAP_TRANSPORT_HAS_SECONDS_TIMELINE | CLAP_TRANSPORT_IS_PLAYING;
            transport.song_pos_seconds = (static_cast<int64_t>(capture.frame) * CLAP_SECTIME_FACTOR + 24000) / 48000;
            clap_process_t block{};
            block.steady_time = steady_frame;
            block.transport = &transport;
            block.frames_count = capture.length;
            block.audio_outputs_count = 1;
            block.audio_outputs = &stereo;
            block.in_events = &input;
            block.out_events = &out;
            if (plugin->process(plugin, &block) != CLAP_PROCESS_CONTINUE) return false;
            steady_frame += capture.length;
            for (uint32_t i = 0; i < capture.length; ++i) {
                if (!std::isfinite(left[i]) || !std::isfinite(right[i])) return false;
                pcm.push_back(left[i]);
                pcm.push_back(right[i]);
            }
            capture.frame += capture.length;
        }
        if (next != score.count || capture.count != expected_ends.size()) return false;
        std::vector<std::array<uint32_t, 3>> ends;
        for (uint32_t i = 0; i < capture.count; ++i) {
            const auto& e = capture.ends[i];
            if (e.note_id < 1 || e.note_id > 8 || e.port_index != 0 || e.channel != 0 ||
                e.key < 0 || e.key > 127) return false;
            ends.push_back({e.header.time, static_cast<uint32_t>(e.note_id), static_cast<uint32_t>(e.key)});
        }
        std::sort(ends.begin(), ends.end());
        return ends == expected_ends;
    };
    std::vector<float> first, second;
    if (!render({257, 509}, first) || !render({113, 113}, second) ||
        first.size() != second.size() ||
        std::memcmp(first.data(), second.data(), first.size() * sizeof(float)) != 0) return false;
    std::printf("{\"sampleRateHz\":48000,\"frames\":%u,\"blockPartitions\":[[257,509],[113]],\"endEvents\":[", frames);
    for (std::size_t i = 0; i < expected_ends.size(); ++i)
        std::printf("%s{\"frame\":%u,\"noteId\":%u,\"pitch\":%u}", i ? "," : "",
                    expected_ends[i][0], expected_ends[i][1], expected_ends[i][2]);
    std::printf("],\"pcm\":[");
    for (std::size_t i = 0; i < first.size(); ++i)
        std::printf("%s%.9g", i ? "," : "", static_cast<double>(first[i]));
    std::puts("]}");
    return true;
}

bool test_sine_plugin(const clap_plugin_entry_t& entry, bool polyphonic, bool native = false,
                      NativeRender render = NativeRender::check, const char* adoption_path = nullptr,
                      InstrumentStateMode transfer = InstrumentStateMode::none,
                      const char* observation_module = nullptr, bool mpe = false, bool mpe_input = false,
                      const char* preset_fallback = nullptr, const char* score_path = nullptr) {
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    if (!factory || factory->get_plugin_count(factory) != 1) return false;
    const auto* descriptor = factory->get_plugin_descriptor(factory, 0);
    ParameterNotices notices;
    const clap_host_t host{CLAP_VERSION, &notices, "Portable DSP instrument test", "OSTF contributors", "", "0.1",
                           host_extension, host_request, host_request, host_request};
    const auto destroy = [](const clap_plugin_t* p) { p->destroy(p); };
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> plugin(
        descriptor ? factory->create_plugin(factory, &host, descriptor->id) : nullptr, destroy);
    const auto* expected_id = mpe ? "org.ostf.portable-dsp.sine-mpe-reference" :
        native ? "org.ostf.portable-dsp.sine-clap-notes-preview" :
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
    if (transfer != InstrumentStateMode::none) return transfer_instrument_state(plugin.get(), transfer, adoption_path);
    if (preset_fallback) return check_preset_fallback_audio(plugin.get(), preset_fallback, observation_module);
    if (mpe || native) {
        NativeProcessObservation observation;
        if (observation_module) {
#ifdef _WIN32
            if (!observation.heap.install([&]() {
                    const auto* control = factory->create_plugin(factory, &host, expected_id);
                    if (!control) return false;
                    const bool initialized = control->init(control);
                    control->destroy(control);
                    return initialized;
                }) || !observation.io.calibrate(std::filesystem::path(observation_module).c_str())) {
                std::fputs("The CLAP allocation, free and synchronous read controls must be observed. "
                           "Build the host, module and Portable DSP with the shared dynamic Debug CRT.\n", stderr);
                return false;
            }
#else
            std::fputs("CLAP heap and process I/O observation requires the Windows reference host.\n", stderr);
            return false;
#endif
        }
        auto* probe = observation_module ? &observation : nullptr;
        if (!plugin->activate(plugin.get(), 48000, 1, mpe ? 509 : 640)) return false;
        const bool started = plugin->start_processing(plugin.get());
        bool passed = false;
        if (started) {
            if (mpe && probe)
                passed = check_mpe_audition(plugin.get(), mpe_input, probe);
            else if (mpe) {
                const std::unique_ptr<const clap_plugin_t, decltype(destroy)> standby(
                    factory->create_plugin(factory, &host, expected_id), destroy);
                if (standby && standby->init(standby.get()) && standby->activate(standby.get(), 48000, 1, 509)) {
                    const bool ready = standby->start_processing(standby.get());
                    passed = ready && check_mpe_audition(plugin.get(), mpe_input, nullptr, standby.get());
                    if (ready) standby->stop_processing(standby.get());
                    standby->deactivate(standby.get());
                }
            }
            else if (score_path)
                passed = check_score_tuning(plugin.get(), score_path);
            else if (adoption_path)
                passed = check_stacked_adoption(plugin.get(), adoption_path, 1, nullptr, probe);
            else
                passed = check_native_note_lifecycle(plugin.get()) && check_native_note_stream(plugin.get(), render);
            plugin->stop_processing(plugin.get());
        }
        plugin->deactivate(plugin.get());
        return passed && (!observation_module || observation.report());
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

bool benchmark_sidechain(const clap_plugin_t* plugin, double rate, uint32_t frames, bool automate,
                         NativeProcessObservation* observation) {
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
    const auto run_clap = [&] {
        return observation ? observation->process(plugin, block) : plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE;
    };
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
    const int repeats = observation ? 511 : 32;
    for (int block_index = 0; block_index < repeats; ++block_index) {
        if (!run_direct() || !run_clap() || !matches()) return false;
    }
    if (observation) {
        return left == original_left && right == original_right && detector == original_detector &&
               observation->report(static_cast<unsigned>(rate), frames);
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

// Prepare inputs outside the measurement and alternate the order across two passes.
bool benchmark_sidechain_denormals(const clap_plugin_t* plugin, double rate, uint32_t frames) {
#if defined(__x86_64__) || defined(_M_X64)
    constexpr float normal = 8 * std::numeric_limits<float>::min();
    constexpr float subnormal = 8 * std::numeric_limits<float>::denorm_min();
    std::vector<float> left(frames), right(frames), detector(frames), out_left(frames), out_right(frames);
    float* program[]{left.data(), right.data()}, *key[]{detector.data()}, *rendered[]{out_left.data(), out_right.data()};
    clap_audio_buffer_t inputs[]{{program, nullptr, 2, 0, 0}, {key, nullptr, 1, 0, 0}};
    clap_audio_buffer_t output{rendered, nullptr, 2, 0, 0};
    clap_process_t block{};
    block.steady_time = -1;
    block.frames_count = frames;
    block.audio_inputs = inputs;
    block.audio_inputs_count = 2;
    block.audio_outputs = &output;
    block.audio_outputs_count = 1;

    std::puts("case,median_us,p95_us,p99_us,max_us,over_period");
    const auto period_us = frames * 1000000.0 / rate;
    const auto run = [&](float level, float expected, const char* name) {
        plugin->reset(plugin);
        std::fill(left.begin(), left.end(), level);
        std::fill(right.begin(), right.end(), -level);
        std::fill(detector.begin(), detector.end(), level);
        std::fill(out_left.begin(), out_left.end(), 9.0f);
        std::fill(out_right.begin(), out_right.end(), 9.0f);
        const auto original_mode = _mm_getcsr();
        const auto host_mode = original_mode & ~0x8040u;
        _mm_setcsr(host_mode);
        BlockTiming timing{};
        const auto processed = measure_blocks([&] { return plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE; },
                                              period_us, timing);
        const auto restored_mode = _mm_getcsr();
        _mm_setcsr(host_mode);
        const auto all_equal = [](const std::vector<float>& plane, float value) {
            return std::all_of(plane.begin(), plane.end(), [=](float sample) { return sample == value; });
        };
        const auto matches = all_equal(left, level) && all_equal(right, -level) && all_equal(detector, level) &&
                             all_equal(out_left, expected) && all_equal(out_right, -expected);
        _mm_setcsr(original_mode);
        if (!processed || restored_mode != host_mode || !matches) return false;
        report_block_timing(name, timing);
        return true;
    };
    return run(normal, normal, "clap-normal-first") && run(subnormal, 0, "clap-subnormal-second") &&
           run(subnormal, 0, "clap-subnormal-first") && run(normal, normal, "clap-normal-second");
#else
    (void)plugin;
    (void)rate;
    (void)frames;
    std::fputs("This floating-point mode comparison requires an x86-64 host.\n", stderr);
    return false;
#endif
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

static bool render_saved_gain(const clap_plugin_t* plugin, const std::vector<float>& dry, uint32_t block_size,
                              uint32_t rate, std::vector<std::array<float, 2>>& rendered) {
    if (!plugin->activate(plugin, rate, 1, block_size)) return false;
    bool passed = plugin->start_processing(plugin);
    if (passed) {
        std::vector<float> in_left(block_size), in_right(block_size), left(block_size), right(block_size);
        float* inputs[]{in_left.data(), in_right.data()}, *outputs[]{left.data(), right.data()};
        const clap_audio_buffer_t input{inputs, nullptr, 2, 0, 0};
        clap_audio_buffer_t output{outputs, nullptr, 2, 0, 0};
        clap_process_t block{};
        block.audio_inputs = &input;
        block.audio_outputs = &output;
        block.audio_inputs_count = block.audio_outputs_count = 1;
        for (size_t offset = 0; offset < dry.size(); offset += block_size) {
            const auto frames = std::min<size_t>(block_size, dry.size() - offset);
            block.frames_count = static_cast<uint32_t>(frames);
            block.steady_time = static_cast<int64_t>(offset);
            std::copy_n(dry.begin() + offset, frames, in_left.begin());
            std::copy_n(dry.begin() + offset, frames, in_right.begin());
            if (plugin->process(plugin, &block) != CLAP_PROCESS_CONTINUE) {
                passed = false;
                break;
            }
            for (size_t i = 0; i < frames; ++i) rendered[offset + i] = {left[i], right[i]};
        }
        plugin->stop_processing(plugin);
    }
    plugin->deactivate(plugin);
    return passed;
}

static bool check_saved_gain_audio(const clap_plugin_t* plugin, const char* dry_path, const char* output_path,
                                   uint32_t rate) {
    std::ifstream input(dry_path, std::ios::binary);
    if (!input) return false;
    std::vector<float> dry(96001);
    input.read(reinterpret_cast<char*>(dry.data()), dry.size() * sizeof(float));
    const auto count = input.gcount();
    if (input.bad() || count <= 0 || count % sizeof(float) || count >= dry.size() * sizeof(float)) return false;
    dry.resize(static_cast<size_t>(count) / sizeof(float));
    if (!std::all_of(dry.begin(), dry.end(), [](float value) { return std::isfinite(value); })) return false;
    std::vector<std::array<float, 2>> first(dry.size()), second(dry.size());
    if (!render_saved_gain(plugin, dry, 127, rate, first) || !render_saved_gain(plugin, dry, 256, rate, second) ||
        first != second) return false;
    std::ofstream output(output_path, std::ios::binary);
    for (const auto& frame : first) output.write(reinterpret_cast<const char*>(frame.data()), 2 * sizeof(float));
    output.close();
    return bool(output);
}

static bool check_gain_state_file(const clap_plugin_entry_t& entry, const char* path, const char* dry = nullptr,
                                  const char* output = nullptr, uint32_t rate = 0) {
    std::ifstream file(path, std::ios::binary);
    if (!file) return false;
    std::array<char, 4097> bytes{};
    file.read(bytes.data(), bytes.size());
    if (file.bad() || file.gcount() <= 0 || file.gcount() > 4096) return false;
    std::istringstream input(std::string(bytes.data(), static_cast<std::size_t>(file.gcount())));
    const auto* factory = static_cast<const clap_plugin_factory_t*>(entry.get_factory(CLAP_PLUGIN_FACTORY_ID));
    if (!factory) return false;
    constexpr char id[] = "org.ostf.portable-dsp.gain-preview";
    ParameterNotices notices;
    const clap_host_t host{CLAP_VERSION, &notices, "Portable DSP restore check", "OSTF contributors", "", "0.1",
                           host_extension, host_request, host_request, host_request};
    const auto destroy = [](const clap_plugin_t* plugin) { plugin->destroy(plugin); };
    const std::unique_ptr<const clap_plugin_t, decltype(destroy)> plugin(
        factory->create_plugin(factory, &host, id), destroy);
    if (!plugin || std::strcmp(plugin->desc->id, id) != 0 || !plugin->init(plugin.get())) return false;
    const auto* state = static_cast<const clap_plugin_state_t*>(plugin->get_extension(plugin.get(), CLAP_EXT_STATE));
    if (!state || !state->load) return false;
    const clap_istream_t stream{&input, [](const clap_istream_t* source, void* data, uint64_t size) -> int64_t {
        auto& bytes = *static_cast<std::istringstream*>(source->ctx);
        bytes.read(static_cast<char*>(data), static_cast<std::streamsize>(std::min<uint64_t>(size, 4096)));
        return bytes.bad() ? -1 : bytes.gcount();
    }};
    const bool restored = state->load(plugin.get(), &stream);
    if (restored && dry) {
        std::puts(check_saved_gain_audio(plugin.get(), dry, output, rate) ?
                  "{\"status\":\"state-restored\",\"offline\":\"rendered\"}" :
                  "{\"status\":\"state-restored\",\"offline\":\"refused\"}");
    } else {
        std::puts(restored ? "{\"status\":\"state-restored\"}" : "{\"status\":\"state-refused\"}");
    }
    return true;
}

int main(int argc, char** argv) {
    const bool gain_state_file = argc == 4 && std::strcmp(argv[2], "--gain-state-check") == 0;
    const bool gain_offline_file = argc == 7 && std::strcmp(argv[2], "--gain-offline-check") == 0 &&
        (std::strcmp(argv[6], "48000") == 0 || std::strcmp(argv[6], "96000") == 0);
    const bool signal_switch = argc == 3 && std::strcmp(argv[2], "--switch-session") == 0;
    const bool level_choice = argc == 3 && std::strcmp(argv[2], "--choice-session") == 0;
    const bool automation = argc == 3 && std::strcmp(argv[2], "--automation-session") == 0;
    const bool automation_seek = argc == 3 && std::strcmp(argv[2], "--automation-seek") == 0;
    const bool gain_pair = argc == 3 && std::strcmp(argv[2], "--gain-pair") == 0;
    const auto session = signal_switch ? GainSession::signal_switch : level_choice ? GainSession::level_choice :
        automation_seek ? GainSession::automation_seek : automation ? GainSession::automation :
        argc == 3 && std::strcmp(argv[2], "--parameter-session") == 0 ? GainSession::gain :
        argc == 3 && std::strcmp(argv[2], "--metadata-session") == 0 ? GainSession::metadata : GainSession::off;
    const bool limiter = argc == 3 && std::strcmp(argv[2], "--limiter") == 0;
    const bool planar_chain_transport = argc == 3 && std::strcmp(argv[2], "--planar-chain-transport") == 0;
    const bool planar_chain = argc == 3 && std::strcmp(argv[2], "--planar-chain") == 0;
    const bool basic_graph = argc == 3 && std::strcmp(argv[2], "--basic-graph") == 0;
    const bool basic_graph_observed = argc == 3 && std::strcmp(argv[2], "--basic-graph-process-check") == 0;
    const bool basic_graph_saved = argc == 4 && std::strcmp(argv[2], "--basic-graph-saved-gain-check") == 0 &&
        (std::strcmp(argv[3], "44100") == 0 || std::strcmp(argv[3], "48000") == 0 || std::strcmp(argv[3], "96000") == 0);
    const bool dense_gain = argc == 5 && std::strcmp(argv[2], "--gain-dense-process-check") == 0 &&
        (std::strcmp(argv[3], "48000") == 0 || std::strcmp(argv[3], "96000") == 0) &&
        (std::strcmp(argv[4], "256") == 0 || std::strcmp(argv[4], "480") == 0);
    const bool sidechain_session = (argc == 3 || argc == 4) &&
        std::strcmp(argv[2], "--sidechain-parameter-session") == 0;
    const bool sidechain_observed = argc >= 3 && std::strcmp(argv[2], "--sidechain-process-check") == 0;
    const bool sidechain_automated = sidechain_observed ||
        (argc >= 3 && std::strcmp(argv[2], "--sidechain-automation-benchmark") == 0);
    const bool sidechain_denormals = argc >= 3 && std::strcmp(argv[2], "--sidechain-denormal-benchmark") == 0;
    const bool sidechain_block_test = sidechain_automated || sidechain_denormals ||
        (argc >= 3 && std::strcmp(argv[2], "--sidechain-benchmark") == 0);
    const auto read_positive = [](const char* text, uint32_t maximum, uint32_t& value) {
        const auto* end = text + std::strlen(text);
        const auto parsed = std::from_chars(text, end, value);
        return parsed.ec == std::errc{} && parsed.ptr == end && value > 0 && value <= maximum;
    };
    uint32_t sidechain_rate = 48000;
    if (sidechain_session && argc == 4 && !read_positive(argv[3], 768000, sidechain_rate)) {
        std::fputs("Use --sidechain-parameter-session [RATE_HZ] with 1 to 768000 Hz.\n", stderr);
        return 1;
    }
    uint32_t benchmark_frames = sidechain_block_test ? sidechain_benchmark_frames : 0;
    if (sidechain_block_test && argc != 3) {
        if (argc != 5 || !read_positive(argv[3], 768000, sidechain_rate) ||
            !read_positive(argv[4], sidechain_session_max_frames, benchmark_frames)) {
            std::fprintf(stderr, "Use %s [RATE_HZ BLOCK_FRAMES] with 1 to 768000 Hz and 1 to 8192 frames.\n", argv[2]);
            return 1;
        }
    }
    if (sidechain_automated && benchmark_frames < 4) {
        std::fputs("Sidechain automation requires at least 4 frames.\n", stderr);
        return 1;
    }
    const bool sidechain = sidechain_session || sidechain_block_test || (argc == 3 && std::strcmp(argv[2], "--sidechain") == 0);
    const bool sine = argc == 3 && std::strcmp(argv[2], "--sine") == 0;
    const bool polyphonic = argc == 3 && std::strcmp(argv[2], "--sine-poly") == 0;
    const bool mpe_observed = argc == 3 && std::strcmp(argv[2], "--sine-mpe-process-check") == 0;
    const bool mpe_input = mpe_observed || (argc == 3 && std::strcmp(argv[2], "--sine-mpe-adoption") == 0);
    const bool mpe = mpe_input || (argc == 3 && std::strcmp(argv[2], "--sine-mpe") == 0);
    const bool ump_observed = argc == 3 && std::strcmp(argv[2], "--sine-ump-process-check") == 0;
    const bool ump_callback_render = argc == 3 && std::strcmp(argv[2], "--sine-ump-callback-render") == 0;
    const bool ump_capture = ump_callback_render || (argc == 3 && std::strcmp(argv[2], "--sine-ump-capture") == 0);
    const bool ump = ump_observed || ump_capture || (argc == 3 && std::strcmp(argv[2], "--sine-ump-adoption") == 0);
    const bool instrument_save = argc == 3 && std::strcmp(argv[2], "--sine-state-save") == 0;
    const bool instrument_recall = argc == 3 && std::strcmp(argv[2], "--sine-state-recall") == 0;
    const bool native_save = argc == 4 && std::strcmp(argv[2], "--sine-native-adoption-save") == 0;
    const bool native_recall = argc == 4 && std::strcmp(argv[2], "--sine-native-adoption-recall") == 0;
    const bool fallback_observed = argc == 4 && std::strcmp(argv[2], "--sine-preset-fallback-process-check") == 0;
    const bool fallback = fallback_observed || (argc == 4 && std::strcmp(argv[2], "--sine-preset-fallback") == 0);
    const bool native_sine = argc == 3 && std::strcmp(argv[2], "--sine-native") == 0;
    const bool native_pcm = argc == 3 && std::strcmp(argv[2], "--sine-native-pcm") == 0;
    const bool native_audition = argc == 3 && std::strcmp(argv[2], "--sine-native-audition") == 0;
    const bool native_adoption = argc == 4 && std::strcmp(argv[2], "--sine-native-adoption") == 0;
    const bool native_score = argc == 4 && std::strcmp(argv[2], "--sine-native-score-tuning") == 0;
    const bool native_observed = argc == 4 && std::strcmp(argv[2], "--sine-native-process-check") == 0;
    const bool isolated_gain_observed = argc == 3 && std::strcmp(argv[2], "--sine-isolated-gain-process-check") == 0;
    const bool timing = argc == 3 && std::strcmp(argv[2], "--sine-poly-benchmark") == 0;
    const bool bend_timing = argc == 3 && std::strcmp(argv[2], "--sine-poly-bend-benchmark") == 0;
    const bool volume_timing = argc == 3 && std::strcmp(argv[2], "--sine-poly-volume-benchmark") == 0;
    if (argc != 2 && !gain_offline_file && !gain_state_file && !limiter && !planar_chain_transport && !planar_chain && !basic_graph && !basic_graph_observed && !basic_graph_saved && !dense_gain && !sidechain && !sine && !polyphonic && !native_sine && !native_pcm && !native_audition &&
        !native_adoption && !native_score && !native_observed && !timing && !bend_timing && !volume_timing && !instrument_save && !instrument_recall &&
        !native_save && !native_recall && !mpe && !ump && !fallback && !isolated_gain_observed &&
        !gain_pair && session == GainSession::off) return 1;
#ifdef _WIN32
    const auto library = LoadLibraryA(argv[1]);
    if (!library) return 2;
    const auto* entry = reinterpret_cast<const clap_plugin_entry_t*>(GetProcAddress(library, "clap_entry"));
#else
    std::filesystem::path executable(argv[1]);
#ifdef __APPLE__
    // Keep the bundle path for clap_entry.init; dlopen needs the inner Mach-O.
    if (std::filesystem::is_directory(executable)) {
        executable = executable / "Contents" / "MacOS" / executable.stem();
    }
#endif
    const auto library = dlopen(executable.c_str(), RTLD_NOW | RTLD_LOCAL);
    if (!library) return 2;
    const auto* entry = static_cast<const clap_plugin_entry_t*>(dlsym(library, "clap_entry"));
#endif
    bool passed = false;
    if (entry && clap_version_is_compatible(entry->clap_version) && entry->init(argv[1])) {
        if (gain_offline_file) passed = check_gain_state_file(*entry, argv[3], argv[4], argv[5],
                                                             static_cast<uint32_t>(std::atoi(argv[6])));
        else if (gain_state_file) passed = check_gain_state_file(*entry, argv[3]);
        else if (timing || bend_timing || volume_timing) {
            const auto scenario = volume_timing ? SineBenchmark::note_volume :
                bend_timing ? SineBenchmark::bends : SineBenchmark::active;
            passed = benchmark_sine_pool(*entry, scenario);
        }
        else if (instrument_save || instrument_recall || native_save || native_recall) {
            const bool native = native_save || native_recall;
            passed = test_sine_plugin(*entry, true, native, NativeRender::check, native ? argv[3] : nullptr,
                instrument_save || native_save ? InstrumentStateMode::save : InstrumentStateMode::recall);
        }
        else if (sine || polyphonic) passed = test_sine_plugin(*entry, polyphonic);
        else if (isolated_gain_observed) passed = observe_isolated_instrument_gain(*entry, argv[1]);
        else if (fallback) passed = test_sine_plugin(*entry, true, false, NativeRender::check, nullptr,
                                                    InstrumentStateMode::none, fallback_observed ? argv[1] : nullptr,
                                                    false, false, argv[3]);
        else if (ump) passed = test_ump_plugin(*entry, ump_observed ? argv[1] : nullptr, ump_capture,
                                              !ump_callback_render);
        else if (mpe) passed = test_sine_plugin(*entry, true, false, NativeRender::check, nullptr,
                                               InstrumentStateMode::none, mpe_observed ? argv[1] : nullptr, true, mpe_input);
        else if (native_score)
            passed = test_sine_plugin(*entry, true, true, NativeRender::check, nullptr, InstrumentStateMode::none,
                                      nullptr, false, false, nullptr, argv[3]);
        else if (native_sine || native_pcm || native_audition || native_adoption || native_observed) {
            const auto render = native_audition ? NativeRender::audition :
                native_pcm ? NativeRender::pcm : NativeRender::check;
            passed = test_sine_plugin(*entry, true, true, render, native_adoption || native_observed ? argv[3] : nullptr,
                                      InstrumentStateMode::none, native_observed ? argv[1] : nullptr);
        }
        else if (limiter) passed = test_limiter_plugin(*entry);
        else if (planar_chain_transport) passed = test_planar_chain_transport(*entry);
        else if (planar_chain) passed = test_planar_chain(*entry);
        else if (basic_graph_observed) passed = test_basic_graph_observation(*entry, argv[1]);
        else if (basic_graph_saved) passed = test_basic_graph_observation(*entry, argv[1],
                                                                         static_cast<uint32_t>(std::atoi(argv[3])));
        else if (dense_gain) passed = test_dense_gain(*entry, argv[1], argv[3][0] == '4' ? 48000 : 96000,
                                                      argv[4][0] == '2' ? 256 : 480);
        else if (basic_graph) passed = test_basic_graph(*entry, [](const auto* plugin, const auto& block) {
            return plugin->process(plugin, &block) == CLAP_PROCESS_CONTINUE;
        });
        else if (sidechain) passed = test_sidechain_plugin(*entry, sidechain_session, sidechain_rate, benchmark_frames,
                                                         sidechain_automated, sidechain_observed ? argv[1] : nullptr, sidechain_denormals);
        else if (gain_pair) {
            passed = check_gain_pair(*entry);
            if (passed) std::puts("CLAP pair: independent stereo PCM, state, undo and sibling teardown");
        }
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
