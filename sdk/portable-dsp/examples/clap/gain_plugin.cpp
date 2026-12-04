// SPDX-License-Identifier: MIT
#include <clap/clap.h>
#include <portable_dsp/gain.hpp>

#include <array>
#include <atomic>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <limits>
#include <new>
#include <vector>

namespace {

constexpr clap_id gain_id = 0;
constexpr double max_gain = 2.0;
constexpr const char* features[]{CLAP_PLUGIN_FEATURE_AUDIO_EFFECT, CLAP_PLUGIN_FEATURE_STEREO, nullptr};
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, "org.ostf.portable-dsp.gain-preview", "Portable DSP Gain Preview", "OSTF contributors",
    "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", "", "0.1.0-dev", "Stereo gain", features,
};

static_assert(sizeof(float) == sizeof(uint32_t) && std::numeric_limits<float>::is_iec559,
              "The gain state format requires IEEE binary32");

uint32_t gain_bits(float gain) noexcept {
    uint32_t bits;
    std::memcpy(&bits, &gain, sizeof(bits));
    return bits;
}

float gain_value(uint32_t bits) noexcept {
    float value;
    std::memcpy(&value, &bits, sizeof(value));
    return value;
}

struct GainPlugin {
    clap_plugin_t api{};
    const clap_host_t* host{};
    const clap_host_params_t* host_params{};
    // High bits change on host recall so an in-flight block cannot overwrite it.
    static_assert(std::atomic<uint64_t>::is_always_lock_free, "Expected lock-free parameter storage");
    std::atomic<uint64_t> gain{gain_bits(1.0f)};
    std::vector<portable_dsp::GainRampEvent> scratch;
    uint32_t min_frames{};
};

GainPlugin& instance(const clap_plugin_t* plugin) noexcept {
    return *static_cast<GainPlugin*>(plugin->plugin_data);
}

bool valid_gain(double gain) noexcept { return gain >= 0.0 && gain <= max_gain; }

const clap_event_param_value_t* gain_event(const clap_event_header_t* header) noexcept {
    if (!header || header->space_id != CLAP_CORE_EVENT_SPACE_ID || header->type != CLAP_EVENT_PARAM_VALUE ||
        header->size < sizeof(clap_event_param_value_t)) {
        return nullptr;
    }
    const auto* value = reinterpret_cast<const clap_event_param_value_t*>(header);
    if (value->param_id != gain_id || value->note_id != -1 || value->port_index != -1 ||
        value->channel != -1 || value->key != -1) {
        return nullptr;
    }
    return value;
}

void commit_automation(GainPlugin& self, uint64_t before, float value) noexcept {
    constexpr auto epoch_mask = uint64_t{0xffffffff} << 32;
    const auto after = (before & epoch_mask) | gain_bits(value);
    self.gain.compare_exchange_strong(before, after, std::memory_order_relaxed);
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
    if (!std::isfinite(rate) || rate <= 0 || min_frames == 0 || max_frames < min_frames ||
        max_frames > std::numeric_limits<int32_t>::max()) {
        return false;
    }
    auto& self = instance(plugin);
    try {
        self.scratch.resize(max_frames);
    } catch (...) {
        return false;
    }
    self.min_frames = min_frames;
    return true;
}

void CLAP_ABI deactivate(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    self.min_frames = 0;
    std::vector<portable_dsp::GainRampEvent>{}.swap(self.scratch);
}

bool CLAP_ABI start_processing(const clap_plugin_t* plugin) noexcept { return instance(plugin).min_frames != 0; }
void CLAP_ABI stop_processing(const clap_plugin_t*) noexcept {}
void CLAP_ABI reset(const clap_plugin_t*) noexcept {}

clap_process_status CLAP_ABI process(const clap_plugin_t* plugin, const clap_process_t* block) noexcept {
    auto& self = instance(plugin);
    if (!block || self.min_frames == 0 || block->frames_count < self.min_frames ||
        block->frames_count > self.scratch.size() || block->audio_inputs_count != 1 ||
        block->audio_outputs_count != 1 || !block->audio_inputs || !block->audio_outputs) {
        return CLAP_PROCESS_ERROR;
    }
    const auto& input = block->audio_inputs[0];
    auto& output = block->audio_outputs[0];
    if (input.channel_count != 2 || output.channel_count != 2 || !input.data32 || !output.data32) {
        return CLAP_PROCESS_ERROR;
    }
    const auto before = self.gain.load(std::memory_order_relaxed);
    std::size_t count = 0;
    if (const auto* events = block->in_events) {
        const auto size = events->size(events);
        for (uint32_t index = 0; index < size; ++index) {
            const auto* value = gain_event(events->get(events, index));
            if (!value) continue;
            const auto time = value->header.time;
            if (time >= block->frames_count || !valid_gain(value->value) ||
                (count && time < self.scratch[count - 1].frame_offset)) {
                return CLAP_PROCESS_ERROR;
            }
            if (count && time == self.scratch[count - 1].frame_offset) {
                self.scratch[count - 1].linear_gain = static_cast<float>(value->value);
            } else {
                self.scratch[count++] = {time, static_cast<float>(value->value), 0};
            }
        }
    }
    portable_dsp::GainSmoother processor;
    processor.reset(gain_value(static_cast<uint32_t>(before)));
    if (!processor.process_planar(input.data32, output.data32, block->frames_count, 2, self.scratch.data(), count)) {
        return CLAP_PROCESS_ERROR;
    }
    if (count) commit_automation(self, before, self.scratch[count - 1].linear_gain);
    output.constant_mask = 0;
    return CLAP_PROCESS_CONTINUE;
}

uint32_t CLAP_ABI port_count(const clap_plugin_t*, bool) noexcept { return 1; }
bool CLAP_ABI port_info(const clap_plugin_t*, uint32_t index, bool is_input, clap_audio_port_info_t* info) noexcept {
    if (index != 0 || !info) return false;
    *info = {};
    std::snprintf(info->name, sizeof(info->name), "%s", is_input ? "Stereo In" : "Stereo Out");
    info->id = is_input ? 0 : 1;
    info->flags = CLAP_AUDIO_PORT_IS_MAIN;
    info->channel_count = 2;
    info->port_type = CLAP_PORT_STEREO;
    info->in_place_pair = is_input ? 1 : 0;
    return true;
}
constexpr clap_plugin_audio_ports_t ports{port_count, port_info};

uint32_t CLAP_ABI parameter_count(const clap_plugin_t*) noexcept { return 1; }
bool CLAP_ABI parameter_info(const clap_plugin_t*, uint32_t index, clap_param_info_t* info) noexcept {
    if (index != 0 || !info) return false;
    *info = {};
    info->id = gain_id;
    info->flags = CLAP_PARAM_IS_AUTOMATABLE | CLAP_PARAM_REQUIRES_PROCESS;
    std::snprintf(info->name, sizeof(info->name), "Gain");
    info->max_value = max_gain;
    info->default_value = 1.0;
    return true;
}
bool CLAP_ABI get_value(const clap_plugin_t* plugin, clap_id id, double* value) noexcept {
    if (id != gain_id || !value) return false;
    *value = gain_value(static_cast<uint32_t>(instance(plugin).gain.load(std::memory_order_relaxed)));
    return true;
}
bool CLAP_ABI value_to_text(const clap_plugin_t*, clap_id id, double value, char* text, uint32_t size) noexcept {
    if (id != gain_id || !valid_gain(value) || !text || !size) return false;
    const int count = std::snprintf(text, size, "%.9g", value);
    return count >= 0 && static_cast<uint32_t>(count) < size;
}
bool CLAP_ABI text_to_value(const clap_plugin_t*, clap_id id, const char* text, double* value) noexcept {
    if (id != gain_id || !text || !value) return false;
    char* end = nullptr;
    const double parsed = std::strtod(text, &end);
    if (end == text || *end || !valid_gain(parsed)) return false;
    *value = parsed;
    return true;
}
void CLAP_ABI flush(const clap_plugin_t* plugin, const clap_input_events_t* events,
                    const clap_output_events_t*) noexcept {
    if (!events) return;
    auto& self = instance(plugin);
    const auto before = self.gain.load(std::memory_order_relaxed);
    bool changed = false;
    float next_gain = 0;
    const auto size = events->size(events);
    for (uint32_t index = 0; index < size; ++index) {
        const auto* value = gain_event(events->get(events, index));
        if (value && valid_gain(value->value)) {
            changed = true;
            next_gain = static_cast<float>(value->value);
        }
    }
    if (changed) commit_automation(self, before, next_gain);
}
constexpr clap_plugin_params_t params{parameter_count, parameter_info, get_value, value_to_text, text_to_value, flush};

constexpr std::array<unsigned char, 8> state_header{'P', 'D', 'S', 'G', 1, 0, 0, 0};

bool CLAP_ABI save_state(const clap_plugin_t* plugin, const clap_ostream_t* stream) noexcept {
    if (!stream || !stream->write) return false;
    std::array<unsigned char, 12> record{};
    for (std::size_t i = 0; i < state_header.size(); ++i) record[i] = state_header[i];
    const auto bits = static_cast<uint32_t>(instance(plugin).gain.load(std::memory_order_relaxed));
    for (std::size_t i = 0; i < 4; ++i) record[8 + i] = static_cast<unsigned char>(bits >> (i * 8));
    for (std::size_t offset = 0; offset < record.size();) {
        const auto requested = record.size() - offset;
        const auto written = stream->write(stream, record.data() + offset, requested);
        if (written <= 0 || static_cast<uint64_t>(written) > requested) return false;
        offset += static_cast<std::size_t>(written);
    }
    return true;
}

bool CLAP_ABI load_state(const clap_plugin_t* plugin, const clap_istream_t* stream) noexcept {
    if (!stream || !stream->read) return false;
    std::array<unsigned char, 12> record{};
    for (std::size_t offset = 0; offset < record.size();) {
        const auto requested = record.size() - offset;
        const auto read = stream->read(stream, record.data() + offset, requested);
        if (read <= 0 || static_cast<uint64_t>(read) > requested) return false;
        offset += static_cast<std::size_t>(read);
    }
    if (std::memcmp(record.data(), state_header.data(), state_header.size()) != 0) return false;
    unsigned char trailing{};
    if (stream->read(stream, &trailing, 1) != 0) return false;

    uint32_t bits = 0;
    for (std::size_t i = 0; i < 4; ++i) bits |= static_cast<uint32_t>(record[8 + i]) << (i * 8);
    if (!valid_gain(gain_value(bits))) return false;

    auto& self = instance(plugin);
    auto before = self.gain.load(std::memory_order_relaxed);
    while (!self.gain.compare_exchange_weak(before, (((before >> 32) + 1) << 32) | bits,
                                             std::memory_order_relaxed)) {}
    if (self.host_params && self.host_params->rescan) {
        self.host_params->rescan(self.host, CLAP_PARAM_RESCAN_VALUES);
    }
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
    if (!host || !id || !clap_version_is_compatible(host->clap_version) || std::strcmp(id, descriptor.id) != 0) {
        return nullptr;
    }
    auto* self = new (std::nothrow) GainPlugin;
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
