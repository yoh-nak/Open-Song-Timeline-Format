// SPDX-License-Identifier: MIT
#include <clap/clap.h>
#include <portable_dsp/sine_voice.hpp>

#include <array>
#include <cmath>
#include <cstdio>
#include <cstring>
#include <new>

namespace {

constexpr const char* features[]{CLAP_PLUGIN_FEATURE_INSTRUMENT, CLAP_PLUGIN_FEATURE_SYNTHESIZER,
                                 CLAP_PLUGIN_FEATURE_STEREO, nullptr};
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, "org.ostf.portable-dsp.sine-preview", "Portable DSP Sine Instrument Preview",
    "OSTF contributors", "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", "",
    "0.1.0-dev", "Monophonic sine instrument with MIDI 1.0 note input", features,
};

struct SinePlugin {
    clap_plugin_t api{};
    portable_dsp::SineVoice voice;
    std::array<portable_dsp::SineVoiceEvent, 256> events{};
    std::array<double, 128> frequencies{};
    double nyquist{};
    uint32_t min_frames{};
    bool processing{};
};

SinePlugin& instance(const clap_plugin_t* plugin) noexcept {
    return *static_cast<SinePlugin*>(plugin->plugin_data);
}

bool CLAP_ABI init(const clap_plugin_t*) noexcept { return true; }
void CLAP_ABI destroy(const clap_plugin_t* plugin) noexcept { delete &instance(plugin); }

bool CLAP_ABI activate(const clap_plugin_t* plugin, double rate, uint32_t min_frames, uint32_t max_frames) noexcept {
    if (!std::isfinite(rate) || rate < 1 || rate > 768000 || min_frames == 0 || max_frames < min_frames) return false;
    auto& self = instance(plugin);
    const auto attack = static_cast<std::size_t>(std::ceil(rate / 1000.0));
    const auto release = static_cast<std::size_t>(std::ceil(rate / 100.0));
    if (!self.voice.prepare({rate, max_frames, 2}, {attack, release})) return false;
    for (std::size_t key = 0; key < self.frequencies.size(); ++key) {
        self.frequencies[key] = 440.0 * std::exp2((static_cast<double>(key) - 69.0) / 12.0);
    }
    self.min_frames = min_frames;
    self.nyquist = rate * 0.5;
    return true;
}

void CLAP_ABI deactivate(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    self.voice = portable_dsp::SineVoice{};
    self.min_frames = 0;
    self.processing = false;
}
bool CLAP_ABI start_processing(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    if (self.min_frames == 0) return false;
    self.processing = true;
    return true;
}
void CLAP_ABI stop_processing(const clap_plugin_t* plugin) noexcept { instance(plugin).processing = false; }
void CLAP_ABI reset(const clap_plugin_t* plugin) noexcept { instance(plugin).voice.reset(); }

bool collect_events(SinePlugin& self, const clap_input_events_t* input, uint32_t frames, std::size_t& count) noexcept {
    if (!input) return true;
    if (!input->size || !input->get) return false;
    const auto size = input->size(input);
    for (uint32_t i = 0; i < size; ++i) {
        const auto* header = input->get(input, i);
        if (!header) return false;
        if (header->space_id != CLAP_CORE_EVENT_SPACE_ID || header->type != CLAP_EVENT_MIDI) continue;
        if (header->size < sizeof(clap_event_midi_t)) return false;
        const auto& midi = *reinterpret_cast<const clap_event_midi_t*>(header);
        const auto status = midi.data[0] & 0xf0;
        if (status != 0x80 && status != 0x90) continue;
        const auto key = midi.data[1];
        const auto velocity = midi.data[2];
        if (midi.port_index != 0 || key >= self.frequencies.size() || velocity > 127 || header->time >= frames) {
            return false;
        }
        const auto channel = static_cast<std::uint32_t>(midi.data[0] & 0x0f);
        const auto note_id = channel * 128 + key;
        const bool on = status == 0x90 && velocity != 0;
        // Keep the requested MIDI pitch or omit it. At lower sample rates
        // a note at or above Nyquist cannot be rendered without aliasing.
        if (on && self.frequencies[key] >= self.nyquist) continue;
        if (count == self.events.size()) return false;
        self.events[count++] = on
            ? portable_dsp::SineVoiceEvent{header->time, portable_dsp::SineVoiceEventKind::note_on, note_id,
                                           self.frequencies[key], 0.25f * static_cast<float>(velocity) / 127.0f}
            : portable_dsp::SineVoiceEvent{header->time, portable_dsp::SineVoiceEventKind::note_off, note_id};
    }
    return true;
}

clap_process_status CLAP_ABI process(const clap_plugin_t* plugin, const clap_process_t* block) noexcept {
    auto& self = instance(plugin);
    if (!block || !self.processing || block->frames_count < self.min_frames ||
        block->audio_inputs_count != 0 || block->audio_outputs_count != 1 || !block->audio_outputs) {
        return CLAP_PROCESS_ERROR;
    }
    auto& audio = block->audio_outputs[0];
    std::size_t count = 0;
    if (audio.channel_count != 2 || !audio.data32 || !collect_events(self, block->in_events, block->frames_count, count) ||
        !self.voice.process_planar(audio.data32, block->frames_count, 2, self.events.data(), count)) {
        return CLAP_PROCESS_ERROR;
    }
    audio.constant_mask = 0;
    return CLAP_PROCESS_CONTINUE;
}

uint32_t CLAP_ABI audio_count(const clap_plugin_t*, bool input) noexcept { return input ? 0 : 1; }
bool CLAP_ABI audio_info(const clap_plugin_t*, uint32_t index, bool input, clap_audio_port_info_t* info) noexcept {
    if (input || index != 0 || !info) return false;
    *info = {};
    std::snprintf(info->name, sizeof(info->name), "%s", "Stereo Out");
    info->id = 0;
    info->flags = CLAP_AUDIO_PORT_IS_MAIN;
    info->channel_count = 2;
    info->port_type = CLAP_PORT_STEREO;
    info->in_place_pair = CLAP_INVALID_ID;
    return true;
}
constexpr clap_plugin_audio_ports_t audio_ports{audio_count, audio_info};

uint32_t CLAP_ABI note_count(const clap_plugin_t*, bool input) noexcept { return input ? 1 : 0; }
bool CLAP_ABI note_info(const clap_plugin_t*, uint32_t index, bool input, clap_note_port_info_t* info) noexcept {
    if (!input || index != 0 || !info) return false;
    *info = {};
    info->id = 0;
    info->supported_dialects = CLAP_NOTE_DIALECT_MIDI;
    info->preferred_dialect = CLAP_NOTE_DIALECT_MIDI;
    std::snprintf(info->name, sizeof(info->name), "%s", "MIDI In");
    return true;
}
constexpr clap_plugin_note_ports_t note_ports{note_count, note_info};

const void* CLAP_ABI extension(const clap_plugin_t*, const char* id) noexcept {
    if (!id) return nullptr;
    if (std::strcmp(id, CLAP_EXT_AUDIO_PORTS) == 0) return &audio_ports;
    if (std::strcmp(id, CLAP_EXT_NOTE_PORTS) == 0) return &note_ports;
    return nullptr;
}
void CLAP_ABI on_main_thread(const clap_plugin_t*) noexcept {}

uint32_t CLAP_ABI plugin_count(const clap_plugin_factory_t*) noexcept { return 1; }
const clap_plugin_descriptor_t* CLAP_ABI get_descriptor(const clap_plugin_factory_t*, uint32_t index) noexcept {
    return index == 0 ? &descriptor : nullptr;
}
const clap_plugin_t* CLAP_ABI create(const clap_plugin_factory_t*, const clap_host_t* host, const char* id) noexcept {
    if (!host || !id || !clap_version_is_compatible(host->clap_version) || std::strcmp(id, descriptor.id) != 0) return nullptr;
    auto* self = new (std::nothrow) SinePlugin;
    if (!self) return nullptr;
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
