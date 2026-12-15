// SPDX-License-Identifier: MIT
#include <clap/clap.h>
#include <portable_dsp/gain.hpp>
#include <portable_dsp/sine_voice.hpp>

#ifdef PORTABLE_DSP_CLAP_SINE_POLY
#include <portable_dsp/sine_voice_pool.hpp>
#endif
#ifdef PORTABLE_DSP_CLAP_NATIVE_NOTES
#include "native_notes.hpp"
#endif
#if defined(PORTABLE_DSP_CLAP_MPE) || defined(PORTABLE_DSP_CLAP_DUAL_UMP)
#include "../common/mpe_member_notes.hpp"
#endif
#ifdef PORTABLE_DSP_CLAP_UMP
#include "../common/ump_indexed_notes.hpp"
#endif

#include "clap_gain_state.hpp"
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
#include "note_trace.hpp"
#endif

#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <new>

namespace {

constexpr clap_id output_gain_id = 0;
constexpr float default_output_gain = 1;
#ifdef PORTABLE_DSP_CLAP_NATIVE_NOTES
constexpr std::size_t note_input_capacity = 2048;
#else
constexpr std::size_t note_input_capacity = 256;
#endif
constexpr std::size_t keys_per_channel = 128;
using portable_dsp_clap::GainParameter;
constexpr const char* features[]{CLAP_PLUGIN_FEATURE_INSTRUMENT, CLAP_PLUGIN_FEATURE_SYNTHESIZER,
                                 CLAP_PLUGIN_FEATURE_STEREO, nullptr};

#ifdef PORTABLE_DSP_CLAP_SINE_POLY
using SineInstrument = portable_dsp::SineVoicePool;
constexpr std::size_t voice_count = 8;
#ifdef PORTABLE_DSP_CLAP_NATIVE_NOTES
constexpr std::size_t note_event_capacity = note_input_capacity * voice_count;
#elif defined(PORTABLE_DSP_CLAP_MPE) || defined(PORTABLE_DSP_CLAP_UMP)
constexpr std::size_t note_event_capacity = note_input_capacity;
#else
// One accepted bend can expand to every held key on its MIDI channel.
constexpr std::size_t note_event_capacity = note_input_capacity * keys_per_channel;
#endif
constexpr std::size_t pool_storage_bytes = 16384 + note_event_capacity * sizeof(std::size_t);
constexpr float note_gain = 1.0f / voice_count;
constexpr char state_kind = 'P';
#ifdef PORTABLE_DSP_CLAP_NATIVE_NOTES
constexpr uint32_t note_dialect = CLAP_NOTE_DIALECT_CLAP;
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, "org.ostf.portable-dsp.sine-clap-notes-preview", "Portable DSP Native Note Sine Preview",
    "OSTF contributors", "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", "",
    "0.1.0-dev", "Eight-voice sine instrument with CLAP note IDs and per-note expression", features,
};
#elif defined(PORTABLE_DSP_CLAP_UMP)
constexpr uint32_t note_dialect = CLAP_NOTE_DIALECT_MIDI2;
#ifdef PORTABLE_DSP_CLAP_DUAL_UMP
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, "org.ostf.portable-dsp.sine-ump-mpe-reference", "Portable DSP MIDI 2.0 and MPE Sine Reference",
    "OSTF contributors", "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", "",
    "0.1.0-dev", "Scoped two-note MIDI 2.0 and MPE routes", features,
};
#else
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, "org.ostf.portable-dsp.sine-ump-reference", "Portable DSP MIDI 2.0 Sine Reference",
    "OSTF contributors", "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", "",
    "0.1.0-dev", "Two overlapping notes using scoped MIDI 2.0 Note Indexes", features,
};
#endif
#elif defined(PORTABLE_DSP_CLAP_MPE)
constexpr uint32_t note_dialect = CLAP_NOTE_DIALECT_MIDI;
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, "org.ostf.portable-dsp.sine-mpe-reference", "Portable DSP MPE Sine Reference",
    "OSTF contributors", "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", "",
    "0.1.0-dev", "Scoped MPE reference for Manager 1 and Members 2 and 3", features,
};
#else
constexpr uint32_t note_dialect = CLAP_NOTE_DIALECT_MIDI;
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, "org.ostf.portable-dsp.sine-poly-preview", "Portable DSP Polyphonic Sine Preview",
    "OSTF contributors", "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", "",
    "0.1.0-dev", "Eight-voice sine instrument with MIDI notes, pitch bend and addressed note expression", features,
};
#endif
#else
using SineInstrument = portable_dsp::SineVoice;
constexpr auto note_event_capacity = note_input_capacity;
constexpr float note_gain = .25f;
constexpr char state_kind = 'S';
constexpr uint32_t note_dialect = CLAP_NOTE_DIALECT_MIDI;
constexpr clap_plugin_descriptor_t descriptor{
    CLAP_VERSION, "org.ostf.portable-dsp.sine-preview", "Portable DSP Sine Instrument Preview",
    "OSTF contributors", "https://github.com/yoh-nak/Open-Song-Timeline-Format", "", "",
    "0.1.0-dev", "Monophonic sine instrument with MIDI notes, pitch bend and addressed note expression", features,
};
#endif

#ifdef PORTABLE_DSP_CLAP_NATIVE_NOTES
using NoteReceiver = portable_dsp_clap::NativeNotes<voice_count, note_input_capacity>;
#elif defined(PORTABLE_DSP_CLAP_UMP)
#ifdef PORTABLE_DSP_CLAP_DUAL_UMP
struct NoteReceiver {
    portable_dsp_example::UmpIndexedNotes ump;
    portable_dsp_example::MpeMemberNotes mpe;
    uint16_t dialect{};
};
#else
using NoteReceiver = portable_dsp_example::UmpIndexedNotes;
#endif
#elif defined(PORTABLE_DSP_CLAP_MPE)
using NoteReceiver = portable_dsp_example::MpeMemberNotes;
#else
struct MidiReceiverState {
    // A zero velocity means the MIDI channel/key is not held.
    std::array<std::array<uint8_t, keys_per_channel>, 16> held_velocity{};
    // Zero means the voice uses its unmodified tuning.
    std::array<std::array<double, keys_per_channel>, 16> tuning_ratios{};
    std::array<int, 16> bend_offsets{};
};
using NoteReceiver = MidiReceiverState;
#endif

#ifdef PORTABLE_DSP_CLAP_DUAL_UMP
constexpr uint32_t supported_note_dialects = note_dialect | CLAP_NOTE_DIALECT_MIDI;
#else
constexpr uint32_t supported_note_dialects = note_dialect;
#endif

struct SinePlugin {
    clap_plugin_t api{};
    const clap_host_t* host{};
    const clap_host_params_t* host_params{};
    SineInstrument voice;
    std::array<portable_dsp::SineVoiceEvent, note_event_capacity> events{};
    std::array<portable_dsp::GainRampEvent, 256> gain_events{};
    GainParameter output_gain{default_output_gain};
    std::array<double, keys_per_channel> frequencies{};
    NoteReceiver notes;
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    portable_dsp_clap::NoteTrace trace;
#endif
    std::size_t release_frames{};
    double nyquist{};
    uint32_t min_frames{};
    bool processing{};
};

SinePlugin& instance(const clap_plugin_t* plugin) noexcept {
    return *static_cast<SinePlugin*>(plugin->plugin_data);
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
#ifdef PORTABLE_DSP_CLAP_UMP
    constexpr std::size_t attack = 0, release = 0;
#else
    const auto attack = static_cast<std::size_t>(std::ceil(rate / 1000.0));
    const auto release = static_cast<std::size_t>(std::ceil(rate / 100.0));
#endif
#ifdef PORTABLE_DSP_CLAP_SINE_POLY
    try {
        if (!self.voice.prepare({rate, max_frames, 2}, {{attack, release}, voice_count, self.events.size(), pool_storage_bytes,
                                portable_dsp::SineVoiceLimitBehavior::drop_note_on})) return false;
    } catch (...) {
        return false;
    }
#else
    if (!self.voice.prepare({rate, max_frames, 2}, {attack, release})) return false;
#endif
    for (std::size_t key = 0; key < self.frequencies.size(); ++key) {
        self.frequencies[key] = 440.0 * std::exp2((static_cast<double>(key) - 69.0) / 12.0);
    }
    self.min_frames = min_frames;
    self.nyquist = rate * 0.5;
    self.release_frames = release;
    self.notes = {};
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    self.trace.begin(rate);
#ifdef PORTABLE_DSP_CLAP_UMP
    self.trace.note_dialects(supported_note_dialects, self.host);
#endif
#endif
    return true;
}

void CLAP_ABI deactivate(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    self.trace.finish();
#endif
    self.voice.reset();
    self.notes = {};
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
void CLAP_ABI reset(const clap_plugin_t* plugin) noexcept {
    auto& self = instance(plugin);
    self.voice.reset();
    self.notes = {};
}

bool valid_gain(double value) noexcept { return value >= 0 && value <= 1; }

const clap_event_param_value_t* output_gain_event(const clap_event_header_t& header) noexcept {
    if (header.space_id != CLAP_CORE_EVENT_SPACE_ID || header.type != CLAP_EVENT_PARAM_VALUE ||
        header.size < sizeof(clap_event_param_value_t)) return nullptr;
    const auto& value = reinterpret_cast<const clap_event_param_value_t&>(header);
    if (value.param_id != output_gain_id || value.note_id != -1 || value.port_index != -1 ||
        value.channel != -1 || value.key != -1) return nullptr;
    return &value;
}

#if !defined(PORTABLE_DSP_CLAP_NATIVE_NOTES) && !defined(PORTABLE_DSP_CLAP_MPE) && !defined(PORTABLE_DSP_CLAP_UMP)
double bend_ratio(int offset) noexcept {
    constexpr double semitone_range = 2;
    const double normalized = static_cast<double>(offset) / (offset < 0 ? 8192 : 8191);
    return std::exp2(normalized * semitone_range / 12);
}
#endif

bool push_note_event(SinePlugin& self, std::size_t& count, portable_dsp::SineVoiceEvent event) noexcept {
    if (count == self.events.size()) return false;
    self.events[count++] = event;
    return true;
}

bool accept_note_input(uint32_t frame, uint32_t frames, uint32_t& last_frame, std::size_t& input_count) noexcept {
    if (input_count == note_input_capacity || frame < last_frame || frame >= frames) return false;
    ++input_count;
    last_frame = frame;
    return true;
}

#if !defined(PORTABLE_DSP_CLAP_NATIVE_NOTES) && !defined(PORTABLE_DSP_CLAP_MPE) && !defined(PORTABLE_DSP_CLAP_UMP)
float velocity_gain(uint8_t velocity) noexcept {
    return note_gain * static_cast<float>(velocity) / 127.0f;
}

bool stage_midi_event(SinePlugin& self, MidiReceiverState& state, const clap_event_midi_t& midi,
                      uint32_t frames, uint32_t& last_frame, std::size_t& input_count, std::size_t& count) noexcept {
    using portable_dsp::SineVoiceEventKind;
    const auto status = midi.data[0] & 0xf0;
    if (status != 0x80 && status != 0x90 && status != 0xe0) return true;
    const auto frame = midi.header.time;
    if (midi.port_index != 0 || midi.data[1] > 127 || midi.data[2] > 127 ||
        !accept_note_input(frame, frames, last_frame, input_count)) {
        return false;
    }
    const auto channel = static_cast<std::uint32_t>(midi.data[0] & 0x0f);
    auto& held = state.held_velocity[channel];
    auto& tuning = state.tuning_ratios[channel];
    auto& offset = state.bend_offsets[channel];
    if (status == 0xe0) {
        const int requested = (midi.data[1] | (midi.data[2] << 7)) - 8192;
        if (offset == requested) return true;
        offset = requested;
        const double ratio = bend_ratio(offset);
        for (uint32_t key = 0; key < self.frequencies.size(); ++key) {
            if (!held[key]) continue;
            const double hz = self.frequencies[key] * ratio * (tuning[key] == 0 ? 1 : tuning[key]);
            if (hz >= self.nyquist) continue;
            const auto id = channel * static_cast<uint32_t>(keys_per_channel) + key;
            if (!push_note_event(self, count, {frame, SineVoiceEventKind::note_frequency, id, hz})) {
                return false;
            }
        }
        return true;
    }
    const auto key = midi.data[1];
    const auto note_id = channel * static_cast<uint32_t>(keys_per_channel) + key;
    const auto velocity = midi.data[2];
    if (status == 0x80 || velocity == 0) {
        held[key] = 0;
        return push_note_event(self, count, {frame, SineVoiceEventKind::note_off, note_id});
    }
    const double hz = self.frequencies[key] * bend_ratio(offset);
    if (hz >= self.nyquist) return true;
#ifndef PORTABLE_DSP_CLAP_SINE_POLY
    state.held_velocity = {};
#endif
    held[key] = velocity;
    tuning[key] = 0;
    return push_note_event(self, count, {frame, SineVoiceEventKind::note_on, note_id, hz, velocity_gain(velocity)});
}

bool stage_note_expression(SinePlugin& self, MidiReceiverState& state, const clap_event_note_expression_t& event,
                           uint32_t frames, uint32_t& last_frame, std::size_t& input_count, std::size_t& count) noexcept {
    using portable_dsp::SineVoiceEventKind;
    // This MIDI port identifies a held note by its explicit port, channel and key.
    const bool volume = event.expression_id == CLAP_NOTE_EXPRESSION_VOLUME;
    if ((!volume && event.expression_id != CLAP_NOTE_EXPRESSION_TUNING) || event.note_id != -1 || event.port_index != 0 ||
        event.channel < 0 || event.channel >= 16 || event.key < 0 || event.key >= 128) return true;
    const bool valid = volume ? event.value > 0 && event.value <= 4 : event.value >= -120 && event.value <= 120;
    if (!valid || !accept_note_input(event.header.time, frames, last_frame, input_count)) return false;

    const auto channel = static_cast<uint32_t>(event.channel);
    const auto key = static_cast<uint32_t>(event.key);
    const auto velocity = state.held_velocity[channel][key];
    if (velocity == 0) return true;
    const auto id = channel * static_cast<uint32_t>(keys_per_channel) + key;
    if (volume) {
        const auto gain = velocity_gain(velocity) * static_cast<float>(event.value);
        return push_note_event(self, count, {event.header.time, SineVoiceEventKind::note_gain, id, 0, gain});
    }
    const double ratio = std::exp2(event.value / 12);
    const double hz = self.frequencies[key] * bend_ratio(state.bend_offsets[channel]) * ratio;
    if (hz >= self.nyquist) return false;
    state.tuning_ratios[channel][key] = ratio;
    return push_note_event(self, count, {event.header.time, SineVoiceEventKind::note_frequency, id, hz});
}
#endif

bool collect_events(SinePlugin& self, const clap_input_events_t* input, uint32_t frames,
                    NoteReceiver& notes, std::size_t& count, std::size_t& gain_count) noexcept {
    if (!input) return true;
    if (!input->size || !input->get) return false;
    const auto size = input->size(input);
    uint32_t last_note_frame = 0;
    std::size_t note_input_count = 0;
#ifdef PORTABLE_DSP_CLAP_NATIVE_NOTES
    uint32_t frame_start = 0;
    uint32_t frame_end = 0;
    uint32_t current_frame = 0;
    const auto emit = [&](portable_dsp::SineVoiceEvent event) { return push_note_event(self, count, event); };
#endif
    for (uint32_t i = 0; i < size; ++i) {
        const auto* header = input->get(input, i);
        if (!header) return false;
#ifdef PORTABLE_DSP_CLAP_NATIVE_NOTES
        if (i == 0 || header->time != current_frame) {
            current_frame = header->time;
            frame_start = i;
            notes.begin_frame();
        }
#endif
        if (header->space_id != CLAP_CORE_EVENT_SPACE_ID) continue;
        if (header->type == CLAP_EVENT_PARAM_VALUE) {
            if (header->size < sizeof(clap_event_param_value_t)) return false;
            const auto* value = output_gain_event(*header);
            if (!value) continue;
            if (!valid_gain(value->value) || header->time >= frames ||
                (gain_count && header->time < self.gain_events[gain_count - 1].frame_offset)) return false;
            const auto gain = static_cast<float>(value->value);
            if (gain_count && header->time == self.gain_events[gain_count - 1].frame_offset) {
                self.gain_events[gain_count - 1].linear_gain = gain;
            } else {
                if (gain_count == self.gain_events.size()) return false;
                self.gain_events[gain_count++] = {header->time, gain, 0};
            }
            continue;
        }
#ifdef PORTABLE_DSP_CLAP_NATIVE_NOTES
        if (header->type == CLAP_EVENT_NOTE_ON || header->type == CLAP_EVENT_NOTE_OFF ||
            header->type == CLAP_EVENT_NOTE_CHOKE) {
            // Read same-frame expression values before starting the oscillator and envelope.
            const auto initialize = [&](const clap_event_note_t& address, portable_dsp::SineVoiceEvent& start) {
                if (frame_end <= i) {
                    frame_end = i + 1;
                    for (; frame_end < size; ++frame_end) {
                        const auto* next = input->get(input, frame_end);
                        if (!next || next->time != current_frame) break;
                    }
                }
                bool gain_found = false;
                bool tuning_found = false;
                for (uint32_t index = frame_end; index > frame_start && !(gain_found && tuning_found);) {
                    const auto* candidate = input->get(input, --index);
                    if (!candidate || candidate->space_id != CLAP_CORE_EVENT_SPACE_ID ||
                        candidate->type != CLAP_EVENT_NOTE_EXPRESSION ||
                        candidate->size < sizeof(clap_event_note_expression_t)) continue;
                    const auto& expression = *reinterpret_cast<const clap_event_note_expression_t*>(candidate);
                    const auto adjustment = NoteReceiver::resolve_expression(expression, address, start.note_id,
                        self.frequencies[address.key], self.nyquist, note_gain);
                    if (!adjustment) continue;
                    if (adjustment->kind == portable_dsp::SineVoiceEventKind::note_gain) {
                        if (!gain_found) start.linear_gain = adjustment->linear_gain;
                        gain_found = true;
                    } else {
                        if (!tuning_found) start.frequency_hz = adjustment->frequency_hz;
                        tuning_found = true;
                    }
                }
            };
            if (header->size < sizeof(clap_event_note_t) ||
                !accept_note_input(header->time, frames, last_note_frame, note_input_count) ||
                !notes.note(*reinterpret_cast<const clap_event_note_t*>(header),
                            self.frequencies, self.nyquist, note_gain, self.release_frames, emit, initialize)) return false;
        } else if (header->type == CLAP_EVENT_NOTE_EXPRESSION) {
            if (header->size < sizeof(clap_event_note_expression_t) ||
                !accept_note_input(header->time, frames, last_note_frame, note_input_count) ||
                !notes.expression(*reinterpret_cast<const clap_event_note_expression_t*>(header),
                                  self.frequencies, self.nyquist, note_gain, emit)) return false;
        }
#elif defined(PORTABLE_DSP_CLAP_UMP)
#ifdef PORTABLE_DSP_CLAP_DUAL_UMP
        if (header->type != CLAP_EVENT_MIDI && header->type != CLAP_EVENT_MIDI2) continue;
        if (header->type == CLAP_EVENT_MIDI) {
            if (header->size < sizeof(clap_event_midi_t)) return false;
            const auto& midi = *reinterpret_cast<const clap_event_midi_t*>(header);
            if (midi.port_index != 0) return false;
            using Admission = portable_dsp_example::MpeMemberNotes::Admission;
            const auto admission = notes.mpe.receive_scoped(
                header->time, midi.data[0], midi.data[1], midi.data[2], note_gain,
                [&](portable_dsp::SineVoiceEvent event) { return push_note_event(self, count, event); });
            if (admission == Admission::outside_route) continue;
            if (admission == Admission::invalid || notes.dialect == CLAP_EVENT_MIDI2 ||
                !accept_note_input(header->time, frames, last_note_frame, note_input_count)) return false;
            notes.dialect = CLAP_EVENT_MIDI;
            continue;
        }
        // Only events belonging to one configured route may control the voice
        // state until reset. The block remains staged until all inputs pass.
        if (notes.dialect == CLAP_EVENT_MIDI) return false;
        notes.dialect = CLAP_EVENT_MIDI2;
        auto& ump = notes.ump;
#else
        if (header->type == CLAP_EVENT_MIDI) return false;
        if (header->type != CLAP_EVENT_MIDI2) continue;
        auto& ump = notes;
#endif
        if (header->size < sizeof(clap_event_midi2_t) ||
            !accept_note_input(header->time, frames, last_note_frame, note_input_count)) return false;
        const auto& midi = *reinterpret_cast<const clap_event_midi2_t*>(header);
        if (midi.port_index != 0 || midi.data[2] || midi.data[3] ||
            !ump.receive(header->time, midi.data[0], midi.data[1], note_gain, self.nyquist,
                           [&](portable_dsp::SineVoiceEvent event) { return push_note_event(self, count, event); }))
            return false;
#elif defined(PORTABLE_DSP_CLAP_MPE)
        if (header->type != CLAP_EVENT_MIDI) continue;
        if (header->size < sizeof(clap_event_midi_t) ||
            !accept_note_input(header->time, frames, last_note_frame, note_input_count)) return false;
        const auto& midi = *reinterpret_cast<const clap_event_midi_t*>(header);
        if (midi.port_index != 0 ||
            !notes.receive(header->time, midi.data[0], midi.data[1], midi.data[2], note_gain,
                           [&](portable_dsp::SineVoiceEvent event) { return push_note_event(self, count, event); }))
            return false;
#else
        if (header->type == CLAP_EVENT_MIDI) {
            if (header->size < sizeof(clap_event_midi_t)) return false;
            const auto& midi = *reinterpret_cast<const clap_event_midi_t*>(header);
            if (!stage_midi_event(self, notes, midi, frames, last_note_frame, note_input_count, count)) return false;
        } else if (header->type == CLAP_EVENT_NOTE_EXPRESSION) {
            if (header->size < sizeof(clap_event_note_expression_t)) return false;
            const auto& expression = *reinterpret_cast<const clap_event_note_expression_t*>(header);
            if (!stage_note_expression(self, notes, expression, frames, last_note_frame, note_input_count, count)) return false;
        }
#endif
    }
    return true;
}

clap_process_status process_audio(SinePlugin& self, const clap_process_t* block) noexcept {
    if (!block || !self.processing || block->frames_count < self.min_frames ||
        block->audio_inputs_count != 0 || block->audio_outputs_count != 1 || !block->audio_outputs) {
        return CLAP_PROCESS_ERROR;
    }
    auto& audio = block->audio_outputs[0];
    const auto before = self.output_gain.snapshot();
    std::size_t count = 0;
    std::size_t gain_count = 0;
    if (audio.channel_count != 2 || !audio.data32) return CLAP_PROCESS_ERROR;
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    self.trace.observe(*block);
#endif
#ifdef PORTABLE_DSP_CLAP_NATIVE_NOTES
    // These notifications already belong to successful earlier blocks.
    const bool output_blocked = !self.notes.publish(block->out_events, block->frames_count);
#endif
    auto staged_notes = self.notes;
    if (!collect_events(self, block->in_events, block->frames_count, staged_notes, count, gain_count)
#ifdef PORTABLE_DSP_CLAP_NATIVE_NOTES
        || !staged_notes.finish(block->frames_count)
#endif
        ||
        !self.voice.process_planar(audio.data32, block->frames_count, 2, self.events.data(), count)) {
        return CLAP_PROCESS_ERROR;
    }
    const auto current_gain = GainParameter::value(before);
    if (current_gain != default_output_gain || gain_count) {
        portable_dsp::GainSmoother gain;
        if (!gain.reset(current_gain) ||
            !gain.process_planar(audio.data32, block->frames_count, 2, self.gain_events.data(), gain_count)) {
            return CLAP_PROCESS_ERROR;
        }
    }
    self.notes = staged_notes;
#ifdef PORTABLE_DSP_CLAP_NATIVE_NOTES
    // A host that refused a previous notification gets one retry per callback.
    if (!output_blocked) {
        self.notes.publish(block->out_events, block->frames_count);
    } else {
        self.notes.defer_ends();
    }
#endif
    if (gain_count) self.output_gain.apply_automation(before, self.gain_events[gain_count - 1].linear_gain);
    audio.constant_mask = 0;
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    self.trace.observe_stereo_output(audio, block->frames_count);
#endif
    return CLAP_PROCESS_CONTINUE;
}

clap_process_status CLAP_ABI process(const clap_plugin_t* plugin, const clap_process_t* block) noexcept {
    auto& self = instance(plugin);
#ifdef PORTABLE_DSP_CLAP_NOTE_TRACE
    return self.trace.measure(block ? block->frames_count : 0, [&] { return process_audio(self, block); });
#else
    return process_audio(self, block);
#endif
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
    info->supported_dialects = supported_note_dialects;
    info->preferred_dialect = note_dialect;
    std::snprintf(info->name, sizeof(info->name), "%s", "MIDI In");
    return true;
}
constexpr clap_plugin_note_ports_t note_ports{note_count, note_info};

uint32_t CLAP_ABI parameter_count(const clap_plugin_t*) noexcept { return 1; }
bool CLAP_ABI parameter_info(const clap_plugin_t*, uint32_t index, clap_param_info_t* info) noexcept {
    if (index != 0 || !info) return false;
    *info = {};
    info->id = output_gain_id;
    info->flags = CLAP_PARAM_IS_AUTOMATABLE | CLAP_PARAM_REQUIRES_PROCESS;
    info->max_value = 1;
    info->default_value = default_output_gain;
    std::snprintf(info->name, sizeof(info->name), "Output Gain");
    return true;
}
bool CLAP_ABI get_value(const clap_plugin_t* plugin, clap_id id, double* value) noexcept {
    if (id != output_gain_id || !value) return false;
    *value = GainParameter::value(instance(plugin).output_gain.snapshot());
    return true;
}
bool CLAP_ABI value_to_text(const clap_plugin_t*, clap_id id, double value, char* text, uint32_t size) noexcept {
    if (id != output_gain_id || !valid_gain(value) || !text || !size) return false;
    const int written = std::snprintf(text, size, "%.9g", value);
    return written >= 0 && static_cast<uint32_t>(written) < size;
}
bool CLAP_ABI text_to_value(const clap_plugin_t*, clap_id id, const char* text, double* value) noexcept {
    if (id != output_gain_id || !text || !value) return false;
    char* end = nullptr;
    const double parsed = std::strtod(text, &end);
    if (end == text || *end || !valid_gain(parsed)) return false;
    *value = parsed;
    return true;
}
void CLAP_ABI flush(const clap_plugin_t* plugin, const clap_input_events_t* input,
                    const clap_output_events_t*) noexcept {
    if (!input || !input->size || !input->get) return;
    auto& gain = instance(plugin).output_gain;
    const auto before = gain.snapshot();
    auto value = GainParameter::value(before);
    const auto count = input->size(input);
    for (uint32_t i = 0; i < count; ++i) {
        const auto* header = input->get(input, i);
        const auto* event = header ? output_gain_event(*header) : nullptr;
        if (event && valid_gain(event->value)) value = static_cast<float>(event->value);
    }
    gain.apply_automation(before, value);
}
constexpr clap_plugin_params_t params{parameter_count, parameter_info, get_value, value_to_text, text_to_value, flush};

#ifdef PORTABLE_DSP_CLAP_SINE_CONTROL_STATE_V2
constexpr uint8_t state_revision = 2;
#else
constexpr uint8_t state_revision = 1;
#endif
constexpr portable_dsp_clap::GainStateHeader state_header{'P', 'D', 'S', state_kind, state_revision, 0, 0, 0};

bool CLAP_ABI save_state(const clap_plugin_t* plugin, const clap_ostream_t* stream) noexcept {
    const auto gain = GainParameter::value(instance(plugin).output_gain.snapshot());
    return portable_dsp_clap::write_gain_state(stream, state_header, gain);
}
bool CLAP_ABI load_state(const clap_plugin_t* plugin, const clap_istream_t* stream) noexcept {
    float gain = 0;
    if (!portable_dsp_clap::read_gain_state(stream, state_header, gain) || !valid_gain(gain)) return false;
    auto& self = instance(plugin);
    self.output_gain.recall(gain);
    if (self.host_params && self.host_params->rescan) {
        self.host_params->rescan(self.host, CLAP_PARAM_RESCAN_VALUES);
    }
    return true;
}
constexpr clap_plugin_state_t state{save_state, load_state};

const void* CLAP_ABI extension(const clap_plugin_t*, const char* id) noexcept {
    if (!id) return nullptr;
    if (std::strcmp(id, CLAP_EXT_AUDIO_PORTS) == 0) return &audio_ports;
    if (std::strcmp(id, CLAP_EXT_NOTE_PORTS) == 0) return &note_ports;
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
    auto* self = new (std::nothrow) SinePlugin;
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
