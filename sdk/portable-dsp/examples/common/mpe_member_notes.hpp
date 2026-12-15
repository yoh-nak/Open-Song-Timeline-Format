// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/sine_voice.hpp>

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>

namespace portable_dsp_example {

// Scoped audition with Manager 1 and Members 2 and 3. Each Note On follows a
// zero-pressure initialization. A reused member gets a new voice ID so that
// the previous voice can finish its release.
class MpeMemberNotes {
public:
    enum class Admission { accepted, outside_route, invalid };

    // An ordinary MIDI stream can share the host port with the configured
    // member channels. Only events addressed to initialized or sounding
    // members, and the initialization itself, belong to this audition.
    template <typename Emit>
    Admission receive_scoped(std::size_t frame, unsigned status, unsigned first, unsigned second,
                             float level, const Emit& emit) {
        if (status > 255 || first > 127 || second > 127) return Admission::invalid;
        const auto channel = status & 0x0f;
        if (channel < 1 || channel > members_.size()) return Admission::outside_route;
        auto& member = members_[channel - 1];
        const auto opcode = status >> 4;
        if (opcode == 0xb && (first == 120 || first == 123)) {
            if (!member.voice_id && !member.pressure_initialized) return Admission::outside_route;
            if (member.voice_id && !emit({frame, portable_dsp::SineVoiceEventKind::note_off, member.voice_id}))
                return Admission::invalid;
            member = {};
            return Admission::accepted;
        }
        if (opcode == 0x8 || (opcode == 0x9 && second == 0)) {
            if (!member.voice_id || member.key != first) return Admission::outside_route;
            status = 0x80 | channel;
            second = 0;
        } else if (opcode == 0x9) {
            if (!member.pressure_initialized || member.voice_id) return Admission::outside_route;
        } else if (opcode == 0xd) {
            if (!member.voice_id && first != 0) return Admission::outside_route;
        } else {
            return Admission::outside_route;
        }
        return receive(frame, status, first, second, level, emit) ? Admission::accepted : Admission::invalid;
    }

    template <typename Emit>
    bool receive(std::size_t frame, unsigned status, unsigned first, unsigned second,
                 float level, const Emit& emit) {
        using portable_dsp::SineVoiceEventKind;
        const auto channel = status & 0x0f;
        if (status > 255 || first > 127 || second > 127 || channel < 1 || channel > members_.size())
            return false;
        auto& member = members_[channel - 1];
        switch (status >> 4) {
        case 0xd:
            if (member.voice_id)
                return emit({frame, SineVoiceEventKind::note_gain, member.voice_id, 0,
                             member.velocity * (static_cast<float>(first) / 127.0f)});
            if (first != 0) return false;
            member.pressure_initialized = true;
            return true;
        case 0x9: {
            if (!member.pressure_initialized || member.voice_id || second == 0 || next_voice_id_ == 0) return false;
            const float velocity = level * static_cast<float>(second) / 127.0f;
            const double hz = 440.0 * std::exp2((static_cast<double>(first) - 69.0) / 12.0);
            if (!emit({frame, SineVoiceEventKind::note_on, next_voice_id_, hz, velocity})) return false;
            member = {next_voice_id_++, first, velocity, false};
            return true;
        }
        case 0x8:
            if (!member.voice_id || member.key != first || second != 0 ||
                !emit({frame, SineVoiceEventKind::note_off, member.voice_id})) return false;
            member = {};
            return true;
        default:
            return false;
        }
    }

    bool ended() const noexcept {
        return std::none_of(members_.begin(), members_.end(), [](const auto& member) {
            return member.voice_id || member.pressure_initialized;
        });
    }

private:
    struct Member {
        std::uint32_t voice_id{};
        unsigned key{};
        float velocity{};
        bool pressure_initialized{};
    };
    std::array<Member, 2> members_{};
    std::uint32_t next_voice_id_{1};
};

} // namespace portable_dsp_example
