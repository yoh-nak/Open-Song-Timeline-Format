// SPDX-License-Identifier: MIT
#include <portable_dsp/delay.hpp>

#include "audio_block.hpp"

#include <algorithm>
#include <cmath>
#include <limits>

namespace portable_dsp {

bool Delay::prepare(ProcessSpec spec, std::size_t delay_frames) {
    if (!std::isfinite(spec.sample_rate_hz) || spec.sample_rate_hz <= 0 || spec.channels == 0 ||
        spec.max_block_frames == 0 || delay_frames == 0 ||
        delay_frames > history_.max_size() / spec.channels ||
        spec.max_block_frames > std::numeric_limits<std::size_t>::max() / spec.channels) {
        return false;
    }

    std::vector<float> history(delay_frames * spec.channels, 0.0f);
    history_.swap(history);
    max_block_frames_ = spec.max_block_frames;
    channels_ = spec.channels;
    cursor_ = 0;
    return true;
}

void Delay::reset() noexcept {
    std::fill(history_.begin(), history_.end(), 0.0f);
    cursor_ = 0;
}

bool Delay::process(float* interleaved, std::size_t frames) noexcept {
    if (history_.empty() || frames > max_block_frames_ || (interleaved == nullptr && frames != 0)) {
        return false;
    }
    process_block(detail::InterleavedBlock{interleaved, channels_}, frames);
    return true;
}

bool Delay::process_planar(float* const* channel_buffers, std::size_t frames, std::size_t channels) noexcept {
    const detail::PlanarBlock block{channel_buffers, channel_buffers, channels};
    if (history_.empty() || frames > max_block_frames_ || channels != channels_ || !block.has_buffers(frames)) {
        return false;
    }
    process_block(block, frames);
    return true;
}

bool Delay::process_planar(const float* const* inputs, float* const* outputs,
                           std::size_t frames, std::size_t channels) noexcept {
    const detail::PlanarBlock block{inputs, outputs, channels};
    if (history_.empty() || frames > max_block_frames_ || channels != channels_ || !block.valid_routes(frames)) {
        return false;
    }
    process_block(block, frames);
    return true;
}

template <typename Block>
void Delay::process_block(Block block, std::size_t frames) noexcept {
    for (std::size_t frame = 0; frame < frames; ++frame) {
        for (std::size_t channel = 0; channel < channels_; ++channel) {
            const auto input = block.input(frame, channel);
            block.sample(frame, channel) = history_[cursor_ + channel];
            history_[cursor_ + channel] = input;
        }
        cursor_ += channels_;
        if (cursor_ == history_.size()) {
            cursor_ = 0;
        }
    }
}

}  // namespace portable_dsp
