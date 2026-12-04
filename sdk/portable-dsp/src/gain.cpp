// SPDX-License-Identifier: MIT
#include <portable_dsp/gain.hpp>

#include "audio_block.hpp"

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
bool valid_events(std::size_t frames, std::size_t channels, const Event* events, std::size_t event_count) noexcept {
    if (channels == 0 || frames > std::numeric_limits<std::size_t>::max() / channels ||
        (events == nullptr && event_count != 0) || event_count > frames) {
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

void scale(detail::InterleavedBlock block, std::size_t first, std::size_t frames, float gain) noexcept {
    apply_gain(block.samples + first * block.channels, frames * block.channels, gain);
}

void scale(detail::PlanarBlock block, std::size_t first, std::size_t frames, float gain) noexcept {
    for (std::size_t channel = 0; channel < block.channels; ++channel) {
        const auto* input = block.inputs[channel] + first;
        auto* output = block.outputs[channel] + first;
        for (std::size_t frame = 0; frame < frames; ++frame) {
            output[frame] = input[frame] * gain;
        }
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
    if (!std::isfinite(linear_gain) || (interleaved == nullptr && frames != 0) ||
        !valid_events(frames, channels, events, event_count)) {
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

template <typename Block>
void GainSmoother::apply(Block block, std::size_t first, std::size_t frames) noexcept {
    const auto end = first + frames;
    while (first < end && elapsed_ < length_) {
        advance(1);
        scale(block, first, 1, current_);
        ++first;
    }
    scale(block, first, end - first, current_);
}

template <typename Block>
void GainSmoother::process_block(Block block, std::size_t frames, const GainRampEvent* events,
                                 std::size_t event_count) noexcept {
    if (frames == 0) {
        return;
    }

    std::size_t position = 0;
    for (std::size_t index = 0; index < event_count; ++index) {
        const auto& event = events[index];
        apply(block, position, event.frame_offset - position);
        position = event.frame_offset;
        start_ramp(event.linear_gain, event.ramp_frames);
    }
    apply(block, position, frames - position);
}

bool GainSmoother::process(float* interleaved, std::size_t frames, std::size_t channels,
                           const GainRampEvent* events, std::size_t event_count) noexcept {
    if ((interleaved == nullptr && frames != 0) || !valid_events(frames, channels, events, event_count)) {
        return false;
    }
    process_block(detail::InterleavedBlock{interleaved, channels}, frames, events, event_count);
    return true;
}

bool GainSmoother::process_planar(float* const* channel_buffers, std::size_t frames, std::size_t channels,
                                  const GainRampEvent* events, std::size_t event_count) noexcept {
    const detail::PlanarBlock block{channel_buffers, channel_buffers, channels};
    if (!valid_events(frames, channels, events, event_count) || !block.has_buffers(frames)) {
        return false;
    }
    process_block(block, frames, events, event_count);
    return true;
}

bool GainSmoother::process_planar(const float* const* inputs, float* const* outputs, std::size_t frames,
                                  std::size_t channels, const GainRampEvent* events, std::size_t event_count) noexcept {
    const detail::PlanarBlock block{inputs, outputs, channels};
    if (!valid_events(frames, channels, events, event_count) || !block.valid_routes(frames)) {
        return false;
    }
    process_block(block, frames, events, event_count);
    return true;
}

}  // namespace portable_dsp
