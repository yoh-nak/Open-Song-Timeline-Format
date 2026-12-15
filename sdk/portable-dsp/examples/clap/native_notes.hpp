// SPDX-License-Identifier: MIT
#pragma once

#include <clap/clap.h>
#include <portable_dsp/sine_voice.hpp>

#include <algorithm>
#include <array>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <optional>

namespace portable_dsp_clap {

// Tracks the host's note addresses separately from the pool's private slot IDs.
template <std::size_t Voices, std::size_t Inputs>
struct NativeNotes {
    struct Slot {
        clap_event_note_t address{};
        std::uint64_t release_end{};
        bool active{};
        bool started_in_frame{};
    };

    std::array<Slot, Voices> slots{};
    std::array<clap_event_note_t, Inputs + Voices> ends{};
    std::size_t end_count{};

    void begin_frame() noexcept {
        for (auto& slot : slots) slot.started_in_frame = false;
    }

    bool end(clap_event_note_t note, uint32_t frame) noexcept {
        if (end_count == ends.size()) return false;
        note.header = {sizeof(note), frame, CLAP_CORE_EVENT_SPACE_ID, CLAP_EVENT_NOTE_END, 0};
        note.velocity = 0;
        auto position = end_count++;
        while (position && ends[position - 1].header.time > frame) {
            ends[position] = ends[position - 1];
            --position;
        }
        ends[position] = note;
        return true;
    }

    bool expire(uint32_t before) noexcept {
        for (auto& slot : slots) {
            if (!slot.active || !slot.release_end || slot.release_end > before) continue;
            if (!end(slot.address, static_cast<uint32_t>(slot.release_end))) return false;
            slot = {};
        }
        return true;
    }

    bool finish(uint32_t frames) noexcept {
        if (!expire(frames - 1)) return false;
        for (auto& slot : slots) {
            // At the exact block boundary, the next block reports NOTE_END at frame zero.
            if (slot.active && slot.release_end == frames) {
                if (!end(slot.address, frames)) return false;
                slot = {};
            } else if (slot.release_end) {
                slot.release_end -= frames;
            }
        }
        return true;
    }

    void defer_ends() noexcept {
        for (std::size_t i = 0; i < end_count; ++i) ends[i].header.time = 0;
    }

    bool publish(const clap_output_events_t* output, uint32_t frames) noexcept {
        std::size_t accepted = 0;
        if (output && output->try_push) {
            while (accepted < end_count && ends[accepted].header.time < frames &&
                   output->try_push(output, &ends[accepted].header)) ++accepted;
        }
        if (accepted) std::move(ends.begin() + accepted, ends.begin() + end_count, ends.begin());
        end_count -= accepted;
        defer_ends();
        return end_count == 0;
    }

    template <typename Address>
    static bool matches(const clap_event_note_t& note, const Address& target) noexcept {
        return (target.port_index == -1 || target.port_index == note.port_index) &&
               (target.channel == -1 || target.channel == note.channel) &&
               (target.key == -1 || target.key == note.key) &&
               (target.note_id == -1 || target.note_id == note.note_id);
    }

    static std::optional<portable_dsp::SineVoiceEvent> resolve_expression(
        const clap_event_note_expression_t& input, const clap_event_note_t& address, uint32_t slot_id,
        double frequency, double nyquist, float level) noexcept {
        using portable_dsp::SineVoiceEvent;
        using portable_dsp::SineVoiceEventKind;
        if (!matches(address, input)) return {};
        const auto frame = input.header.time;
        const bool volume = input.expression_id == CLAP_NOTE_EXPRESSION_VOLUME && input.value > 0 && input.value <= 4;
        const bool pressure = input.expression_id == CLAP_NOTE_EXPRESSION_PRESSURE && input.value >= 0 && input.value <= 1;
        // The reference sine voice uses the latest volume or pressure as its linear gain ratio.
        if (volume || pressure) {
            const float gain = level * static_cast<float>(address.velocity) * static_cast<float>(input.value);
            return SineVoiceEvent{frame, SineVoiceEventKind::note_gain, slot_id, 0, gain};
        }
        if (input.expression_id == CLAP_NOTE_EXPRESSION_TUNING && input.value >= -120 && input.value <= 120) {
            const double hz = frequency * std::exp2(input.value / 12);
            if (hz < nyquist) return SineVoiceEvent{frame, SineVoiceEventKind::note_frequency, slot_id, hz};
        }
        return {};
    }

    template <typename Emit, typename Frequencies, typename Initialize>
    bool note(clap_event_note_t input, const Frequencies& frequencies, double nyquist,
              float level, std::size_t release_frames, const Emit& emit, const Initialize& initialize) noexcept {
        using portable_dsp::SineVoiceEventKind;
        const auto frame = input.header.time;
        if (!expire(frame)) return false;
        if (input.header.type == CLAP_EVENT_NOTE_ON) {
            if (input.port_index != 0 || input.channel < 0 || input.channel >= 16 ||
                input.key < 0 || input.key >= 128 || input.note_id < -1 ||
                !(input.velocity >= 0 && input.velocity <= 1)) return true;
            std::size_t free = Voices;
            for (std::size_t i = 0; i < Voices; ++i) {
                const auto& slot = slots[i];
                if (!slot.active && free == Voices) free = i;
                if (slot.active && input.note_id >= 0 && matches(slot.address, input)) {
                    free = i;
                    break;
                }
            }
            if (free == Voices) return end(input, frame);
            portable_dsp::SineVoiceEvent start{frame, SineVoiceEventKind::note_on, static_cast<uint32_t>(free),
                                               frequencies[input.key], level * static_cast<float>(input.velocity)};
            initialize(input, start);
            if (start.frequency_hz >= nyquist) return end(input, frame);
            slots[free] = {input, 0, true, true};
            return emit(start);
        }

        const bool choke = input.header.type == CLAP_EVENT_NOTE_CHOKE;
        for (std::size_t i = 0; i < Voices; ++i) {
            auto& slot = slots[i];
            if (!slot.active || !matches(slot.address, input) || (!choke && slot.release_end)) continue;
            if (!emit({frame, choke ? SineVoiceEventKind::note_choke : SineVoiceEventKind::note_off,
                       static_cast<uint32_t>(i)})) return false;
            if (choke) {
                if (!end(slot.address, frame)) return false;
                slot = {};
            } else {
                slot.release_end = static_cast<std::uint64_t>(frame) + release_frames;
            }
        }
        return true;
    }

    template <typename Emit, typename Frequencies>
    bool expression(const clap_event_note_expression_t& input, const Frequencies& frequencies, double nyquist,
                    float level, const Emit& emit) noexcept {
        const auto frame = input.header.time;
        if (!expire(frame)) return false;
        for (std::size_t i = 0; i < Voices; ++i) {
            const auto& slot = slots[i];
            if (!slot.active || slot.release_end || slot.started_in_frame) continue;
            const auto event = resolve_expression(input, slot.address, static_cast<uint32_t>(i),
                                                  frequencies[slot.address.key], nyquist, level);
            if (event && !emit(*event)) return false;
        }
        return true;
    }
};

}  // namespace portable_dsp_clap
