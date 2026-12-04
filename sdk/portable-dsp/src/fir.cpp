// SPDX-License-Identifier: MIT
#include <portable_dsp/fir.hpp>

#include "audio_block.hpp"

#include <algorithm>
#include <cmath>
#include <limits>

namespace {

double normalized(double value) noexcept {
    return std::abs(value) < std::numeric_limits<double>::min() ? 0.0 : value;
}

}  // namespace

namespace portable_dsp {

bool Fir::prepare(ProcessSpec spec, const double* coefficients, std::size_t tap_count) {
    if (!std::isfinite(spec.sample_rate_hz) || spec.sample_rate_hz <= 0 ||
        spec.channels == 0 || spec.max_block_frames == 0 || coefficients == nullptr ||
        tap_count == 0 || tap_count > history_.max_size() / spec.channels ||
        spec.max_block_frames > output_.max_size() / spec.channels) {
        return false;
    }
    if (!std::all_of(coefficients, coefficients + tap_count, [](double value) { return std::isfinite(value); })) {
        return false;
    }
    std::vector<double> kernel(coefficients, coefficients + tap_count);
    std::vector<double> history(tap_count * spec.channels);
    std::vector<double> next_history(history.size());
    std::vector<float> output(spec.max_block_frames * spec.channels);
    coefficients_.swap(kernel);
    history_.swap(history);
    next_history_.swap(next_history);
    output_.swap(output);
    channels_ = spec.channels;
    max_block_frames_ = spec.max_block_frames;
    cursor_ = 0;
    return true;
}

void Fir::reset() noexcept {
    std::fill(history_.begin(), history_.end(), 0.0);
    cursor_ = 0;
}

bool Fir::process(float* interleaved, std::size_t frames) noexcept {
    if (channels_ == 0 || frames > max_block_frames_ || (interleaved == nullptr && frames != 0)) {
        return false;
    }
    return process_block(detail::InterleavedBlock{interleaved, channels_}, frames);
}

bool Fir::process_planar(float* const* buffers, std::size_t frames, std::size_t channels) noexcept {
    return process_planar(buffers, buffers, frames, channels);
}

bool Fir::process_planar(const float* const* inputs, float* const* outputs,
                         std::size_t frames, std::size_t channels) noexcept {
    const detail::PlanarBlock block{inputs, outputs, channels};
    if (channels_ == 0 || channels != channels_ || frames > max_block_frames_ || !block.valid_routes(frames)) {
        return false;
    }
    return process_block(block, frames);
}

template <typename Block>
bool Fir::process_block(Block block, std::size_t frames) noexcept {
    if (frames == 0) {
        return true;
    }
    std::copy(history_.begin(), history_.end(), next_history_.begin());
    auto cursor = cursor_;
    const auto ring_size = next_history_.size();
    constexpr auto max_sample = std::numeric_limits<float>::max();
    for (std::size_t frame = 0; frame < frames; ++frame) {
        for (std::size_t channel = 0; channel < channels_; ++channel) {
            const double input = block.input(frame, channel);
            if (!std::isfinite(input)) {
                return false;
            }
            auto lag = cursor + channel;
            next_history_[lag] = input;
            double result = 0.0;
            for (const double coefficient : coefficients_) {
                result = normalized(result + normalized(coefficient * next_history_[lag]));
                lag = lag < channels_ ? ring_size - channels_ + lag : lag - channels_;
            }
            if (!(std::abs(result) <= max_sample)) {
                return false;
            }
            output_[frame * channels_ + channel] = static_cast<float>(result);
        }
        cursor += channels_;
        if (cursor == ring_size) {
            cursor = 0;
        }
    }
    for (std::size_t frame = 0; frame < frames; ++frame) {
        for (std::size_t channel = 0; channel < channels_; ++channel) {
            block.sample(frame, channel) = output_[frame * channels_ + channel];
        }
    }
    cursor_ = cursor;
    history_.swap(next_history_);
    return true;
}

}  // namespace portable_dsp
