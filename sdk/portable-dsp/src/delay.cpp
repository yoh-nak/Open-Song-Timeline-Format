// SPDX-License-Identifier: MIT
#include <portable_dsp/delay.hpp>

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
    const auto samples = frames * channels_;
    for (std::size_t index = 0; index < samples; ++index) {
        const float input = interleaved[index];
        interleaved[index] = history_[cursor_];
        history_[cursor_] = input;
        if (++cursor_ == history_.size()) {
            cursor_ = 0;
        }
    }
    return true;
}

}  // namespace portable_dsp
