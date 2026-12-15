// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/sine_voice_pool.hpp>

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>

namespace portable_dsp_example {

// The audition uses Group 4 / Channel 3 with Pitch 7.9 and Note Indexes.
class UmpIndexedNotes {
public:
    template <typename Emit>
    bool receive(std::size_t frame, std::uint32_t header, std::uint32_t value,
                 float gain_scale, double nyquist, Emit&& emit) noexcept {
        using portable_dsp::SineVoiceEventKind;
        if ((header >> 24) != 0x44 || ((header >> 16) & 0xf) != 2) return false;
        const auto index = (header >> 8) & 0xff;
        if (index >= voices_.size()) return false;
        const auto field = header & 0xff;
        auto& voice = voices_[index];
        switch ((header >> 20) & 0xf) {
        case 15:
            if (field != 3 || value != 0 || voice.id || voice.armed) return false;
            voice.armed = true;
            return true;
        case 9: {
            if (field != 3 || !voice.armed || voice.id || next_id_ == 0 || active_ == 2) return false;
            const double pitch = (value & 0xffff) / 512.0;
            const double hz = 440.0 * std::exp2((pitch - 69.0) / 12.0);
            const float gain = gain_scale * ((value >> 16) / 65535.0f);
            if (hz >= nyquist || !emit({frame, SineVoiceEventKind::note_on, next_id_, hz, gain})) return false;
            voice = {next_id_++, gain, false};
            ++active_;
            return true;
        }
        case 10:
            // This reference maps Poly Pressure to the addressed voice's gain.
            return field == 0 && voice.id &&
                emit({frame, SineVoiceEventKind::note_gain, voice.id, 0, voice.gain * (value / 4294967295.0f)});
        case 8:
            if (field != 0 || (value & 0xffff) != 0 || !voice.id ||
                !emit({frame, SineVoiceEventKind::note_off, voice.id})) return false;
            voice = {};
            --active_;
            return true;
        default:
            return false;
        }
    }

    bool idle() const noexcept {
        return std::none_of(voices_.begin(), voices_.end(), [](const auto& voice) { return voice.id || voice.armed; });
    }

private:
    struct Voice {
        std::uint32_t id{};
        float gain{};
        bool armed{};
    };
    std::array<Voice, 128> voices_{};
    std::uint32_t next_id_{1};
    std::size_t active_{};
};

}  // namespace portable_dsp_example
