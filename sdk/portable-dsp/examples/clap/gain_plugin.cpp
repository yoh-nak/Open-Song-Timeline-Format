// SPDX-License-Identifier: MIT
#include <clap/clap.h>
#include <portable_dsp/gain.hpp>

#include "clap_gain_state.hpp"
#include "scoped_denormal_flush.hpp"
#include "../common/stereo_source_selection.hpp"
#ifdef PORTABLE_DSP_CLAP_SIDECHAIN_HANDOFF_FIXTURE
#include "../common/sidechain_source_handoff.hpp"
#endif
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
#include "note_trace.hpp"
#endif

#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <limits>
#include <new>
#include <vector>

namespace {

constexpr clap_id gain_id = 0;
#if defined(PORTABLE_DSP_CLAP_CHOICE_FIXTURE)
constexpr char fixture_kind = 'E';
constexpr const char* plugin_id = "org.ostf.portable-dsp.level-choice-fixture";
constexpr const char* plugin_name = "Portable DSP Level Choice Fixture";
#elif defined(PORTABLE_DSP_CLAP_SWITCH_FIXTURE)
constexpr char fixture_kind = 'B';
constexpr const char* plugin_id = "org.ostf.portable-dsp.signal-switch-fixture";
constexpr const char* plugin_name = "Portable DSP Signal Switch Fixture";
#elif defined(PORTABLE_DSP_CLAP_SOURCE_SELECTOR_FIXTURE)
constexpr char fixture_kind = 'S';
constexpr const char* plugin_id = "org.ostf.portable-dsp.source-selector-fixture";
constexpr const char* plugin_name = "Portable DSP Source Selector Fixture";
#elif defined(PORTABLE_DSP_CLAP_SIDECHAIN_HANDOFF_FIXTURE)
constexpr char fixture_kind = 'H';
constexpr const char* plugin_id = "org.ostf.portable-dsp.sidechain-handoff-fixture";
constexpr const char* plugin_name = "Portable DSP Sidechain Handoff Fixture";
#elif defined(PORTABLE_DSP_CLAP_METADATA_FIXTURE)
constexpr char fixture_kind = 'M';
constexpr const char* plugin_id = "org.ostf.portable-dsp.gain-metadata-fixture";
constexpr const char* plugin_name = "Portable DSP Gain Metadata Fixture";
#else
constexpr char fixture_kind = 'G';
constexpr const char* plugin_id = "org.ostf.portable-dsp.gain-preview";
constexpr const char* plugin_name = "Portable DSP Gain Preview";
#endif
constexpr bool switch_fixture = fixture_kind == 'B';
constexpr bool handoff_fixture = fixture_kind == 'H';
constexpr bool selector_fixture = fixture_kind == 'S' || handoff_fixture;
constexpr bool choice_fixture = fixture_kind == 'E';
constexpr bool metadata_fixture = fixture_kind == 'M';
constexpr double max_gain = handoff_fixture ? 480000.0 : switch_fixture || selector_fixture ? 1.0 : 2.0;
constexpr const char* choices[]{"Muted", "Unity", "Double"};
using portable_dsp_clap::GainParameter;
constexpr const char* features[]{CLAP_PLUGIN_FEATURE_AUDIO_EFFECT, CLAP_PLUGIN_FEATURE_STEREO, nullptr};
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, plugin_id, plugin_name, "OSTF contributors",
    "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", "", "0.1.0-dev",
    handoff_fixture ? "Frame-boundary selection between prepared stereo inputs"
        : selector_fixture ? "Whole-block selection between two stereo inputs"
        : switch_fixture ? "Stereo signal switch" : choice_fixture ? "Stereo level choice" : "Stereo gain", features,
};

struct GainPlugin {
    clap_plugin_t api{};
    const clap_host_t* host{};
    const clap_host_params_t* host_params{};
    GainParameter gain{handoff_fixture ? 0.0f : 1.0f};
    std::vector<portable_dsp::GainRampEvent> scratch;
    uint32_t min_frames{};
    bool recalled_name{};
#ifdef PORTABLE_DSP_CLAP_SIDECHAIN_HANDOFF_FIXTURE
    using Handoff = portable_dsp_example::SidechainSourceHandoff;
    Handoff handoff;
    std::vector<Handoff::Frame> retained, live, selected;
    uint64_t generation{}, next_frame{}, seen{};
    double rate{};
    bool playing{};
#endif
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    portable_dsp_clap::NoteTrace trace{handoff_fixture ? "sidechain-handoff" : selector_fixture ? "source-select" : "mix"};
#endif
};

GainPlugin& instance(const clap_plugin_t* plugin) noexcept {
    return *static_cast<GainPlugin*>(plugin->plugin_data);
}

bool valid_gain(double gain) noexcept {
    if (handoff_fixture) return gain >= 0.0 && gain <= max_gain && gain == std::floor(gain);
    if (choice_fixture) return gain == 0.0 || gain == 1.0 || gain == 2.0;
    if (switch_fixture || selector_fixture) return gain == 0.0 || gain == 1.0;
    return gain >= 0.0 && gain <= max_gain;
}

bool in_display_range(double value) noexcept { return value >= 0.0 && value <= max_gain; }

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
#ifdef PORTABLE_DSP_CLAP_SIDECHAIN_HANDOFF_FIXTURE
        self.retained.resize(max_frames);
        self.live.resize(max_frames);
        self.selected.resize(max_frames);
        self.rate = rate;
        self.playing = false;
        self.seen = self.gain.snapshot();
#endif
    } catch (...) {
        return false;
    }
    self.min_frames = min_frames;
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    self.trace.begin(rate);
#endif
    return true;
}

void CLAP_ABI deactivate(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    self.trace.finish();
#endif
    self.min_frames = 0;
    std::vector<portable_dsp::GainRampEvent>{}.swap(self.scratch);
}

bool CLAP_ABI start_processing(const clap_plugin_t* plugin) noexcept { return instance(plugin).min_frames != 0; }
void CLAP_ABI stop_processing(const clap_plugin_t*) noexcept {}
void CLAP_ABI reset(const clap_plugin_t* plugin) noexcept {
#ifdef PORTABLE_DSP_CLAP_SIDECHAIN_HANDOFF_FIXTURE
    instance(plugin).playing = false;
#else
    (void)plugin;
#endif
}

#ifdef PORTABLE_DSP_CLAP_SIDECHAIN_HANDOFF_FIXTURE
bool render_handoff(GainPlugin& self, const clap_process_t& block, std::size_t count) noexcept {
    const auto& live = block.audio_inputs[0];
    const auto& retained = block.audio_inputs[1];
    auto& output = block.audio_outputs[0];
    if (retained.channel_count != 2 || !retained.data32 || !live.data32[0] || !live.data32[1] ||
        !retained.data32[0] || !retained.data32[1] || !output.data32[0] || !output.data32[1]) return false;
    const auto* transport = block.transport;
    const auto flags = transport ? transport->flags : 0;
    const bool has_clock = (flags & CLAP_TRANSPORT_HAS_SECONDS_TIMELINE) != 0;
    const auto frame = has_clock ? static_cast<double>(transport->song_pos_seconds) * self.rate / CLAP_SECTIME_FACTOR : -1;
    auto request = self.gain.snapshot();
    if (count) {
        self.gain.apply_automation(request, self.scratch[count - 1].linear_gain);
        if (self.scratch[count - 1].frame_offset == 0) request = self.gain.snapshot();
    }
    if (!(flags & CLAP_TRANSPORT_IS_PLAYING) || !has_clock ||
        !std::isfinite(frame) || frame < 0 || frame >= static_cast<double>(uint64_t{1} << 53)) {
        self.playing = false;
        self.seen = self.gain.snapshot();
        for (unsigned channel = 0; channel < 2; ++channel)
            std::memmove(output.data32[channel], retained.data32[channel], block.frames_count * sizeof(float));
        self.trace.observe_handoff(0, self.generation, block.frames_count, block.frames_count, 0, flags, 0);
        return true;
    }
    const auto start = static_cast<uint64_t>(std::llround(frame));
    if (!self.playing || start != self.next_frame) {
        ++self.generation;
        self.playing = true;
        // A queued parameter write from before this transport change cannot arm the new generation.
        self.seen = request = self.gain.snapshot();
    }
    self.next_frame = start + block.frames_count;
    if (request != self.seen) {
        const auto boundary = GainParameter::value(request);
        const portable_dsp_example::TransportStamp stamp{1, self.generation};
        const bool accepted = boundary == 0 ? self.handoff.cancel(stamp)
                                            : self.handoff.publish(stamp, static_cast<uint64_t>(boundary), start);
        if (!accepted) return false;
        self.seen = request;
    }
    for (uint32_t i = 0; i < block.frames_count; ++i) {
        self.live[i] = {live.data32[0][i], live.data32[1][i]};
        self.retained[i] = {retained.data32[0][i], retained.data32[1][i]};
    }
    const auto result = self.handoff.render({1, self.generation}, start, self.retained.data(),
                                             self.live.data(), self.selected.data(), block.frames_count);
    if (!result.rendered) return false;
    for (uint32_t i = 0; i < block.frames_count; ++i) {
        output.data32[0][i] = self.selected[i][0];
        output.data32[1][i] = self.selected[i][1];
    }
    self.trace.observe_handoff(start, self.generation, block.frames_count,
                               static_cast<uint32_t>(result.retained_frames), static_cast<unsigned>(result.admission),
                               flags, 1);
    return true;
}
#endif

clap_process_status process_gain(GainPlugin& self, const clap_process_t* block) noexcept {
    if (!block || self.min_frames == 0 || block->frames_count < self.min_frames ||
        block->frames_count > self.scratch.size() || block->audio_inputs_count != (selector_fixture ? 2u : 1u) ||
        block->audio_outputs_count != 1 || !block->audio_inputs || !block->audio_outputs) {
        return CLAP_PROCESS_ERROR;
    }
    const auto& input = block->audio_inputs[0];
    auto& output = block->audio_outputs[0];
    if (input.channel_count != 2 || output.channel_count != 2 || !input.data32 || !output.data32) {
        return CLAP_PROCESS_ERROR;
    }
    const auto before = self.gain.snapshot();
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
#ifdef PORTABLE_DSP_CLAP_SIDECHAIN_HANDOFF_FIXTURE
    if (!render_handoff(self, *block, count)) return CLAP_PROCESS_ERROR;
#else
    if constexpr (selector_fixture) {
        const auto& alternate = block->audio_inputs[1];
        if (alternate.channel_count != 2 || !alternate.data32 || !alternate.data32[0] || !alternate.data32[1] ||
            !input.data32[0] || !input.data32[1] || !output.data32[0] || !output.data32[1]) return CLAP_PROCESS_ERROR;
        portable_dsp_example::StereoSourceSelection selection(GainParameter::value(before) == 1.0f);
        for (std::size_t index = 0; index < count; ++index)
            if (!selection.add(self.scratch[index].frame_offset, self.scratch[index].linear_gain, block->frames_count))
                return CLAP_PROCESS_ERROR;
        if (!selection.copy(input.data32, alternate.data32, output.data32, block->frames_count))
            return CLAP_PROCESS_ERROR;
        if (selection.changed) self.gain.apply_automation(before, selection.next ? 1.0f : 0.0f);
    } else {
#if defined(__x86_64__) || defined(_M_X64)
        const portable_dsp_clap::ScopedDenormalFlush audio_mode;
#endif
        portable_dsp::GainSmoother processor;
        processor.reset(GainParameter::value(before));
        if (!processor.process_planar(input.data32, output.data32, block->frames_count, 2, self.scratch.data(), count)) {
            return CLAP_PROCESS_ERROR;
        }
        if (count) self.gain.apply_automation(before, self.scratch[count - 1].linear_gain);
    }
#endif
    output.constant_mask = 0;
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    self.trace.observe(*block, true);
    self.trace.observe_stereo_output(output, block->frames_count);
#endif
    return CLAP_PROCESS_CONTINUE;
}

clap_process_status CLAP_ABI process(const clap_plugin_t* plugin, const clap_process_t* block) noexcept {
    auto& self = instance(plugin);
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    if (block) {
        return self.trace.measure(block->frames_count, [&]() noexcept {
            return process_gain(self, block);
        });
    }
#endif
    return process_gain(self, block);
}

uint32_t CLAP_ABI port_count(const clap_plugin_t*, bool is_input) noexcept {
    return selector_fixture && is_input ? 2 : 1;
}
bool CLAP_ABI port_info(const clap_plugin_t*, uint32_t index, bool is_input, clap_audio_port_info_t* info) noexcept {
    if (index >= port_count(nullptr, is_input) || !info) return false;
    *info = {};
    if (index == 1) {
        std::snprintf(info->name, sizeof(info->name), "%s", "Alternate Stereo In");
        info->id = 2;
        info->channel_count = 2;
        info->port_type = CLAP_PORT_STEREO;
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

uint32_t CLAP_ABI parameter_count(const clap_plugin_t*) noexcept { return 1; }
bool CLAP_ABI parameter_info(const clap_plugin_t* plugin, uint32_t index, clap_param_info_t* info) noexcept {
    if (index != 0 || !info) return false;
    *info = {};
    info->id = gain_id;
    info->flags = CLAP_PARAM_IS_AUTOMATABLE | CLAP_PARAM_REQUIRES_PROCESS;
    if (switch_fixture || choice_fixture || selector_fixture) info->flags |= CLAP_PARAM_IS_STEPPED;
    if (choice_fixture) info->flags |= CLAP_PARAM_IS_ENUM;
    std::snprintf(info->name, sizeof(info->name), "%s",
                  handoff_fixture ? "Armed project frame" : selector_fixture ? "Main input selected" : switch_fixture ? "Signal enabled" : choice_fixture ? "Output level" :
                  metadata_fixture && instance(plugin).recalled_name ? "Recalled gain" : "Gain");
    info->max_value = max_gain;
    info->default_value = handoff_fixture ? 0.0 : 1.0;
    return true;
}
bool CLAP_ABI get_value(const clap_plugin_t* plugin, clap_id id, double* value) noexcept {
    if (id != gain_id || !value) return false;
    *value = GainParameter::value(instance(plugin).gain.snapshot());
    return true;
}
bool CLAP_ABI value_to_text(const clap_plugin_t*, clap_id id, double value, char* text, uint32_t size) noexcept {
    if (id != gain_id || !in_display_range(value) || !text || !size) return false;
    const int count = choice_fixture && valid_gain(value)
        ? std::snprintf(text, size, "%s", choices[static_cast<unsigned>(value)])
        : std::snprintf(text, size, "%.9g", value);
    return count >= 0 && static_cast<uint32_t>(count) < size;
}
bool CLAP_ABI text_to_value(const clap_plugin_t*, clap_id id, const char* text, double* value) noexcept {
    if (id != gain_id || !text || !value) return false;
    if (choice_fixture) {
        for (unsigned index = 0; index < 3; ++index) {
            if (std::strcmp(text, choices[index]) == 0) {
                *value = index;
                return true;
            }
        }
    }
    char* end = nullptr;
    const double parsed = std::strtod(text, &end);
    if (end == text || *end || !in_display_range(parsed)) return false;
    *value = parsed;
    return true;
}
void CLAP_ABI flush(const clap_plugin_t* plugin, const clap_input_events_t* events,
                    const clap_output_events_t*) noexcept {
    if (!events) return;
    auto& self = instance(plugin);
    const auto before = self.gain.snapshot();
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
    if (changed) self.gain.apply_automation(before, next_gain);
}
constexpr clap_plugin_params_t params{parameter_count, parameter_info, get_value, value_to_text, text_to_value, flush};

constexpr portable_dsp_clap::GainStateHeader state_header{'P', 'D', 'S', fixture_kind, 1, 0, 0, 0};

bool CLAP_ABI save_state(const clap_plugin_t* plugin, const clap_ostream_t* stream) noexcept {
    return portable_dsp_clap::write_gain_state(stream, state_header, handoff_fixture ? 0.0f :
                                               GainParameter::value(instance(plugin).gain.snapshot()));
}

bool CLAP_ABI load_state(const clap_plugin_t* plugin, const clap_istream_t* stream) noexcept {
    float gain = 0;
    if (!portable_dsp_clap::read_gain_state(stream, state_header, gain) || !valid_gain(gain)) return false;
    auto& self = instance(plugin);
    self.gain.recall(handoff_fixture ? 0.0f : gain);
    clap_param_rescan_flags notices = CLAP_PARAM_RESCAN_VALUES;
    if (metadata_fixture && !self.recalled_name) {
        self.recalled_name = true;
        notices |= CLAP_PARAM_RESCAN_INFO;
    }
    if (self.host_params && self.host_params->rescan) {
        self.host_params->rescan(self.host, notices);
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
