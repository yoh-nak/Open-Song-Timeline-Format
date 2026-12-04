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

template <typename Event>
bool valid_events(const float* samples, std::size_t frames, std::size_t channels,
                  const Event* events, std::size_t event_count) noexcept {
    if (channels == 0 || frames > std::numeric_limits<std::size_t>::max() / channels ||
        (samples == nullptr && frames != 0) || (events == nullptr && event_count != 0) || event_count > frames) {
        return false;
    }
    for (std::size_t index = 0; index < event_count; ++index) {
        const auto& event = events[index];
        if (event.frame_offset >= frames || !std::isfinite(event.linear_gain) ||
            (index != 0 && event.frame_offset <= events[index - 1].frame_offset)) {
            return false;
        }
    }
    return true;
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
    if (!std::isfinite(linear_gain) || !valid_events(interleaved, frames, channels, events, event_count)) {
        return false;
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

bool GainSmoother::reset(float linear_gain) noexcept {
    if (!std::isfinite(linear_gain)) {
        return false;
    }
    current_ = linear_gain;
    length_ = 0;
    elapsed_ = 0;
    return true;
}

void GainSmoother::start_ramp(float target, std::size_t frames) noexcept {
    origin_ = current_;
    target_ = target;
    length_ = frames;
    elapsed_ = 0;
    if (frames == 0) {
        current_ = target;
    }
}

void GainSmoother::advance(std::uint64_t frames) noexcept {
    if (frames == 0 || elapsed_ == length_) {
        return;
    }
    if (frames >= length_ - elapsed_) {
        elapsed_ = length_;
        current_ = target_;
        return;
    }
    elapsed_ += static_cast<std::size_t>(frames);
    const auto ratio = static_cast<double>(elapsed_) / static_cast<double>(length_);
    const auto difference = static_cast<double>(target_) - origin_;
    current_ = static_cast<float>(origin_ + difference * ratio);
}

void GainSmoother::apply(float* interleaved, std::size_t frames, std::size_t channels) noexcept {
    std::size_t frame = 0;
    while (frame < frames && elapsed_ < length_) {
        advance(1);
        apply_gain(interleaved + frame * channels, channels, current_);
        ++frame;
    }
    apply_gain(interleaved + frame * channels, (frames - frame) * channels, current_);
}

bool GainSmoother::process(float* interleaved, std::size_t frames, std::size_t channels,
                           const GainRampEvent* events, std::size_t event_count) noexcept {
    if (!valid_events(interleaved, frames, channels, events, event_count)) {
        return false;
    }
    if (frames == 0) {
        return true;
    }

    std::size_t position = 0;
    for (std::size_t index = 0; index < event_count; ++index) {
        const auto& event = events[index];
        apply(interleaved + position * channels, event.frame_offset - position, channels);
        position = event.frame_offset;
        start_ramp(event.linear_gain, event.ramp_frames);
    }
    apply(interleaved + position * channels, frames - position, channels);
    return true;
}

}  // namespace portable_dsp
