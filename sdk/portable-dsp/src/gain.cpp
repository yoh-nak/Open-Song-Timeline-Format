// SPDX-License-Identifier: MIT
#include <portable_dsp/gain.hpp>

#include <cmath>
#include <limits>

namespace portable_dsp {
namespace {

void apply_gain(float* samples, std::size_t sample_count, float linear_gain) noexcept {
    for (std::size_t index = 0; index < sample_count; ++index) {
        samples[index] *= linear_gain;
    }
}

}  // namespace

bool process_gain(float* samples, std::size_t sample_count, float linear_gain) noexcept {
    if ((samples == nullptr && sample_count != 0) || !std::isfinite(linear_gain)) {
        return false;
    }
    apply_gain(samples, sample_count, linear_gain);
    return true;
}

bool process_gain_events(float* interleaved, std::size_t frames, std::size_t channels,
                         const GainEvent* events, std::size_t event_count, float& linear_gain) noexcept {
    if (channels == 0 || frames > std::numeric_limits<std::size_t>::max() / channels ||
        (interleaved == nullptr && frames != 0) || (events == nullptr && event_count != 0) ||
        event_count > frames || !std::isfinite(linear_gain)) {
        return false;
    }
    for (std::size_t index = 0; index < event_count; ++index) {
        const auto& event = events[index];
        if (event.frame_offset >= frames || !std::isfinite(event.linear_gain) ||
            (index != 0 && event.frame_offset <= events[index - 1].frame_offset)) {
            return false;
        }
    }
    if (frames == 0) {
        return true;
    }

    std::size_t position = 0;
    for (std::size_t index = 0; index < event_count; ++index) {
        const auto& event = events[index];
        const auto next = event.frame_offset * channels;
        apply_gain(interleaved + position, next - position, linear_gain);
        position = next;
        linear_gain = event.linear_gain;
    }
    apply_gain(interleaved + position, frames * channels - position, linear_gain);
    return true;
}

}  // namespace portable_dsp
