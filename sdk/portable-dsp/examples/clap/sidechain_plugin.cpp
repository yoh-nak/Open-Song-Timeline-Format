// SPDX-License-Identifier: MIT
#include <clap/clap.h>
#include <portable_dsp/compressor.hpp>

#include "clap_gain_state.hpp"
#include "scoped_denormal_flush.hpp"
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
#include "note_trace.hpp"
#endif

#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <memory>
#include <new>
#include <utility>
#include <vector>

namespace {

constexpr clap_id threshold_id = 0;
constexpr clap_id ratio_id = 1;
struct Parameter {
    const char* name;
    const char* unit;
    double minimum, maximum, initial, steps_per_unit;
};
constexpr Parameter parameters[]{{"Threshold", " dBFS", -120, 24, -18, 256}, {"Ratio", ":1", 1, 1000, 4, 64}};
constexpr uint32_t initial_bits(const Parameter& parameter) noexcept {
    return static_cast<uint32_t>((parameter.initial - parameter.minimum) * parameter.steps_per_unit);
}
constexpr uint32_t default_curve = initial_bits(parameters[threshold_id]) | (initial_bits(parameters[ratio_id]) << 16);
constexpr portable_dsp_clap::GainStateHeader state_header{'P', 'D', 'S', 'C', 1, 0, 0, 0};

bool valid_value(clap_id id, double value) noexcept {
    return id <= ratio_id && value >= parameters[id].minimum && value <= parameters[id].maximum;
}

double read_value(uint32_t curve, clap_id id) noexcept {
    const auto bits = (curve >> (16 * id)) & 0xffffu;
    return parameters[id].minimum + bits / parameters[id].steps_per_unit;
}

uint32_t write_value(uint32_t curve, clap_id id, double value) noexcept {
    const auto shift = 16 * id;
    const auto bits = static_cast<uint32_t>(std::lround((value - parameters[id].minimum) * parameters[id].steps_per_unit));
    return (curve & ~(0xffffu << shift)) | (bits << shift);
}

portable_dsp::CompressorCurveEvent curve_event(uint32_t curve, uint32_t frame) noexcept {
    return {frame, read_value(curve, threshold_id), read_value(curve, ratio_id)};
}

const clap_event_param_value_t* parameter_event(const clap_event_header_t* header) noexcept {
    if (!header || header->space_id != CLAP_CORE_EVENT_SPACE_ID || header->type != CLAP_EVENT_PARAM_VALUE ||
        header->size < sizeof(clap_event_param_value_t)) return nullptr;
    const auto* value = reinterpret_cast<const clap_event_param_value_t*>(header);
    return value->param_id <= ratio_id && value->note_id == -1 && value->port_index == -1 &&
        value->channel == -1 && value->key == -1 ? value : nullptr;
}

constexpr const char* features[]{CLAP_PLUGIN_FEATURE_AUDIO_EFFECT, CLAP_PLUGIN_FEATURE_COMPRESSOR,
                                 CLAP_PLUGIN_FEATURE_STEREO, nullptr};
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, "org.ostf.portable-dsp.sidechain-preview", "Portable DSP Sidechain Compressor Preview",
    "OSTF contributors", "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", "",
    "0.1.0-dev", "Stereo program compression driven by a mono detector port", features,
};

struct SidechainPlugin {
    clap_plugin_t api{};
    const clap_host_t* host{};
    const clap_host_params_t* host_params{};
    portable_dsp_clap::ParameterWord curve{default_curve};
    std::unique_ptr<portable_dsp::Compressor> compressor;
    std::vector<portable_dsp::CompressorCurveEvent> events;
    uint32_t min_frames{};
    bool processing{};
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    portable_dsp_clap::NoteTrace trace{"sidechain"};
#endif
};

SidechainPlugin& instance(const clap_plugin_t* plugin) noexcept {
    return *static_cast<SidechainPlugin*>(plugin->plugin_data);
}

bool CLAP_ABI init(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    if (self.host->get_extension) {
        self.host_params = static_cast<const clap_host_params_t*>(self.host->get_extension(self.host, CLAP_EXT_PARAMS));
    }
    return true;
}
void CLAP_ABI destroy(const clap_plugin_t* plugin) noexcept { delete &instance(plugin); }

bool CLAP_ABI activate(const clap_plugin_t* plugin, double rate, uint32_t min_frames, uint32_t max_frames) noexcept {
    if (!std::isfinite(rate) || rate < 1 || rate > 768000 || min_frames == 0 || max_frames < min_frames) return false;
    auto& self = instance(plugin);
    const auto release_frames = static_cast<std::size_t>(std::ceil(rate / 20.0));
    try {
        auto compressor = std::make_unique<portable_dsp::Compressor>();
        const auto curve = curve_event(static_cast<uint32_t>(self.curve.snapshot()), 0);
        if (!compressor->prepare({rate, max_frames, 2}, {curve.threshold_db, curve.ratio, 0, 0, release_frames, 0})) return false;
        self.events.resize(max_frames);
        self.compressor = std::move(compressor);
    } catch (...) {
        return false;
    }
    self.min_frames = min_frames;
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    self.trace.begin(rate, min_frames, max_frames);
#endif
    return true;
}

void CLAP_ABI deactivate(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    self.trace.finish();
#endif
    self.compressor.reset();
    std::vector<portable_dsp::CompressorCurveEvent>{}.swap(self.events);
    self.processing = false;
}

bool CLAP_ABI start_processing(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    if (!self.compressor) return false;
    self.processing = true;
    return true;
}

void CLAP_ABI stop_processing(const clap_plugin_t* plugin) noexcept { instance(plugin).processing = false; }
void CLAP_ABI reset(const clap_plugin_t* plugin) noexcept {
    if (auto& compressor = instance(plugin).compressor) compressor->reset();
}

clap_process_status process_sidechain(SidechainPlugin& self, const clap_process_t* block) noexcept {
    if (!block || !self.processing || block->frames_count < self.min_frames || block->frames_count > self.events.size() ||
        block->audio_inputs_count != 2 || block->audio_outputs_count != 1 ||
        !block->audio_inputs || !block->audio_outputs) return CLAP_PROCESS_ERROR;
    const auto& program = block->audio_inputs[0];
    const auto& detector = block->audio_inputs[1];
    auto& output = block->audio_outputs[0];
    if (program.channel_count != 2 || detector.channel_count != 1 || output.channel_count != 2 ||
        !program.data32 || !detector.data32 || !output.data32) return CLAP_PROCESS_ERROR;
    const auto snapshot = self.curve.snapshot();
    auto curve = static_cast<uint32_t>(snapshot);
    self.events[0] = curve_event(curve, 0);
    std::size_t count = 1;
    if (const auto* events = block->in_events) {
        const auto size = events->size(events);
        for (uint32_t index = 0; index < size; ++index) {
            const auto* value = parameter_event(events->get(events, index));
            if (!value) continue;
            const auto frame = value->header.time;
            if (frame >= block->frames_count || frame < self.events[count - 1].frame_offset ||
                !valid_value(value->param_id, value->value)) return CLAP_PROCESS_ERROR;
            curve = write_value(curve, value->param_id, value->value);
            if (frame != self.events[count - 1].frame_offset) ++count;
            self.events[count - 1] = curve_event(curve, frame);
        }
    }
#if defined(__x86_64__) || defined(_M_X64)
    const portable_dsp_clap::ScopedDenormalFlush audio_mode;
#endif
    if (!self.compressor->process_sidechain_planar(program.data32, output.data32, block->frames_count, 2,
                                                 detector.data32, 1, self.events.data(), count)) return CLAP_PROCESS_ERROR;
    if (curve != static_cast<uint32_t>(snapshot)) self.curve.apply_automation(snapshot, curve);
    output.constant_mask = 0;
    return CLAP_PROCESS_CONTINUE;
}

clap_process_status CLAP_ABI process(const clap_plugin_t* plugin, const clap_process_t* block) noexcept {
    auto& self = instance(plugin);
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    if (block) {
        const auto status = self.trace.measure(block->frames_count, [&]() noexcept {
            return process_sidechain(self, block);
        });
        if (status == CLAP_PROCESS_CONTINUE) self.trace.observe_stereo_block(*block, true);
        return status;
    }
#endif
    return process_sidechain(self, block);
}

uint32_t CLAP_ABI port_count(const clap_plugin_t*, bool is_input) noexcept { return is_input ? 2 : 1; }
bool CLAP_ABI port_info(const clap_plugin_t*, uint32_t index, bool is_input, clap_audio_port_info_t* info) noexcept {
    if (index >= port_count(nullptr, is_input) || !info) return false;
    *info = {};
    if (is_input && index == 1) {
        std::snprintf(info->name, sizeof(info->name), "%s", "Sidechain");
        info->id = 2;
        info->channel_count = 1;
        info->port_type = CLAP_PORT_MONO;
        info->in_place_pair = CLAP_INVALID_ID;
        return true;
    }
    std::snprintf(info->name, sizeof(info->name), "%s", is_input ? "Stereo In" : "Stereo Out");
    info->id = is_input ? 0 : 1;
    info->flags = CLAP_AUDIO_PORT_IS_MAIN;
    info->channel_count = 2;
    info->port_type = CLAP_PORT_STEREO;
    info->in_place_pair = is_input ? 1 : 0;
    return true;
}
constexpr clap_plugin_audio_ports_t ports{port_count, port_info};

uint32_t CLAP_ABI parameter_count(const clap_plugin_t*) noexcept { return 2; }
bool CLAP_ABI parameter_info(const clap_plugin_t*, uint32_t index, clap_param_info_t* info) noexcept {
    if (index > ratio_id || !info) return false;
    *info = {};
    const auto& spec = parameters[index];
    info->id = index;
    info->flags = CLAP_PARAM_IS_AUTOMATABLE | CLAP_PARAM_REQUIRES_PROCESS;
    std::snprintf(info->name, sizeof(info->name), "%s", spec.name);
    info->min_value = spec.minimum;
    info->max_value = spec.maximum;
    info->default_value = spec.initial;
    return true;
}

bool CLAP_ABI get_value(const clap_plugin_t* plugin, clap_id id, double* value) noexcept {
    if (id > ratio_id || !value) return false;
    *value = read_value(static_cast<uint32_t>(instance(plugin).curve.snapshot()), id);
    return true;
}

bool CLAP_ABI value_to_text(const clap_plugin_t*, clap_id id, double value, char* text, uint32_t size) noexcept {
    if (!valid_value(id, value) || !text || size == 0) return false;
    const int count = std::snprintf(text, size, "%.9g%s", value, parameters[id].unit);
    return count >= 0 && static_cast<uint32_t>(count) < size;
}

bool CLAP_ABI text_to_value(const clap_plugin_t*, clap_id id, const char* text, double* value) noexcept {
    if (id > ratio_id || !text || !value) return false;
    char* end = nullptr;
    const double parsed = std::strtod(text, &end);
    if (end == text || (*end && std::strcmp(end, parameters[id].unit) != 0) || !valid_value(id, parsed)) return false;
    *value = parsed;
    return true;
}

void CLAP_ABI flush(const clap_plugin_t* plugin, const clap_input_events_t* events, const clap_output_events_t*) noexcept {
    if (!events) return;
    auto& curve = instance(plugin).curve;
    const auto snapshot = curve.snapshot();
    auto value = static_cast<uint32_t>(snapshot);
    const auto size = events->size(events);
    for (uint32_t index = 0; index < size; ++index) {
        const auto* event = parameter_event(events->get(events, index));
        if (event && valid_value(event->param_id, event->value)) value = write_value(value, event->param_id, event->value);
    }
    if (value != static_cast<uint32_t>(snapshot)) curve.apply_automation(snapshot, value);
}
constexpr clap_plugin_params_t params{parameter_count, parameter_info, get_value, value_to_text, text_to_value, flush};

bool CLAP_ABI save_state(const clap_plugin_t* plugin, const clap_ostream_t* stream) noexcept {
    return portable_dsp_clap::write_state_word(stream, state_header, static_cast<uint32_t>(instance(plugin).curve.snapshot()));
}

bool CLAP_ABI load_state(const clap_plugin_t* plugin, const clap_istream_t* stream) noexcept {
    uint32_t curve = 0;
    if (!portable_dsp_clap::read_state_word(stream, state_header, curve) ||
        !valid_value(threshold_id, read_value(curve, threshold_id)) || !valid_value(ratio_id, read_value(curve, ratio_id))) return false;
    auto& self = instance(plugin);
    self.curve.recall(curve);
    if (self.host_params && self.host_params->rescan) self.host_params->rescan(self.host, CLAP_PARAM_RESCAN_VALUES);
    return true;
}
constexpr clap_plugin_state_t state{save_state, load_state};

const void* CLAP_ABI extension(const clap_plugin_t*, const char* id) noexcept {
    if (!id) return nullptr;
    if (std::strcmp(id, CLAP_EXT_AUDIO_PORTS) == 0) return &ports;
    if (std::strcmp(id, CLAP_EXT_PARAMS) == 0) return &params;
    if (std::strcmp(id, CLAP_EXT_STATE) == 0) return &state;
    return nullptr;
}
void CLAP_ABI on_main_thread(const clap_plugin_t*) noexcept {}

uint32_t CLAP_ABI plugin_count(const clap_plugin_factory_t*) noexcept { return 1; }
const clap_plugin_descriptor_t* CLAP_ABI get_descriptor(const clap_plugin_factory_t*, uint32_t index) noexcept {
    return index == 0 ? &descriptor : nullptr;
}
const clap_plugin_t* CLAP_ABI create(const clap_plugin_factory_t*, const clap_host_t* host, const char* id) noexcept {
    if (!host || !id || !clap_version_is_compatible(host->clap_version) || std::strcmp(id, descriptor.id) != 0) return nullptr;
    auto* self = new (std::nothrow) SidechainPlugin;
    if (!self) return nullptr;
    self->host = host;
    self->api = {&descriptor, self, init, destroy, activate, deactivate, start_processing, stop_processing,
                 reset, process, extension, on_main_thread};
    return &self->api;
}
constexpr clap_plugin_factory_t factory{plugin_count, get_descriptor, create};

bool CLAP_ABI entry_init(const char*) noexcept { return true; }
void CLAP_ABI entry_deinit() noexcept {}
const void* CLAP_ABI get_factory(const char* id) noexcept {
    return id && std::strcmp(id, CLAP_PLUGIN_FACTORY_ID) == 0 ? &factory : nullptr;
}

}  // namespace

extern "C" CLAP_EXPORT const clap_plugin_entry_t clap_entry{CLAP_VERSION, entry_init, entry_deinit, get_factory};
