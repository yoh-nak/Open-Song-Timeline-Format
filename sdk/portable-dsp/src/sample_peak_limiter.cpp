// SPDX-License-Identifier: MIT
#include <portable_dsp/sample_peak_limiter.hpp>

#include "audio_block.hpp"

#include <algorithm>
#include <cmath>
#include <limits>
#include <utility>

namespace portable_dsp {
namespace {

bool valid_stream(ProcessSpec spec) noexcept {
    constexpr auto maximum_samples = static_cast<std::size_t>(std::numeric_limits<std::ptrdiff_t>::max()) / sizeof(float);
    return std::isfinite(spec.sample_rate_hz) && spec.sample_rate_hz > 0 &&
        spec.channels != 0 && spec.max_block_frames != 0 && spec.max_block_frames <= maximum_samples / spec.channels;
}

bool valid_settings(SamplePeakLimiterSettings settings) noexcept {
    return SamplePeakLimiter::ceiling_parameter().contains(settings.ceiling_db) &&
        SamplePeakLimiter::release_parameter().contains(settings.release_frames);
}

template <typename OutputBlock>
struct TailBlock {
    OutputBlock output;

    float input(std::size_t, std::size_t) const noexcept { return 0; }
    float& sample(std::size_t frame, std::size_t channel) const noexcept {
        return output.sample(frame, channel);
    }
};

}  // namespace

SamplePeakLimiter::SamplePeakLimiter(SamplePeakLimiter&& other) noexcept {
    swap(other);
}

SamplePeakLimiter& SamplePeakLimiter::operator=(SamplePeakLimiter other) noexcept {
    swap(other);
    return *this;
}

void SamplePeakLimiter::swap(SamplePeakLimiter& other) noexcept {
    std::swap(channels_, other.channels_);
    std::swap(max_block_frames_, other.max_block_frames_);
    std::swap(ceiling_, other.ceiling_);
    std::swap(output_ceiling_, other.output_ceiling_);
    std::swap(release_, other.release_);
    std::swap(gain_, other.gain_);
    std::swap(lookahead_, other.lookahead_);
    delay_.swap(other.delay_);
    peaks_.swap(other.peaks_);
    std::swap(delay_cursor_, other.delay_cursor_);
    std::swap(peak_head_, other.peak_head_);
    std::swap(peak_count_, other.peak_count_);
    std::swap(position_, other.position_);
    std::swap(tail_remaining_, other.tail_remaining_);
    std::swap(draining_, other.draining_);
}

bool SamplePeakLimiter::prepare(ProcessSpec spec, SamplePeakLimiterSettings settings) noexcept {
    if (!valid_stream(spec) || !valid_settings(settings)) {
        return false;
    }
    lookahead_ = 0;
    std::vector<float>().swap(delay_);
    std::vector<Peak>().swap(peaks_);
    configure(spec, settings);
    return true;
}

std::size_t SamplePeakLimiter::max_lookahead_frames(ProcessSpec spec, std::size_t max_history_bytes) noexcept {
    if (!valid_stream(spec) || max_history_bytes < sizeof(Peak)) {
        return 0;
    }
    const auto channel_bytes = spec.channels * sizeof(float);
    // The peak queue needs one extra entry, plus one entry per delayed frame.
    const auto frame_budget = max_history_bytes - sizeof(Peak);
    if (channel_bytes > frame_budget || sizeof(Peak) > frame_budget - channel_bytes) {
        return 0;
    }
    const auto peak_capacity = std::vector<Peak>().max_size();
    if (peak_capacity == 0) {
        return 0;
    }
    const auto bytes_per_frame = channel_bytes + sizeof(Peak);
    return std::min({lookahead_parameter().maximum, std::vector<float>().max_size() / spec.channels,
                     peak_capacity - 1, frame_budget / bytes_per_frame});
}

bool SamplePeakLimiter::prepare_lookahead(ProcessSpec spec, SamplePeakLimiterSettings settings,
                                         std::size_t lookahead_frames, std::size_t max_history_bytes) {
    if (!valid_settings(settings) || lookahead_frames < lookahead_parameter().minimum ||
        lookahead_frames > max_lookahead_frames(spec, max_history_bytes)) {
        return false;
    }
    const auto sample_count = lookahead_frames * spec.channels;
    std::vector<float> delay(sample_count);
    std::vector<Peak> peaks(lookahead_frames + 1);
    delay_.swap(delay);
    peaks_.swap(peaks);
    lookahead_ = lookahead_frames;
    configure(spec, settings);
    return true;
}

void SamplePeakLimiter::configure(ProcessSpec spec, SamplePeakLimiterSettings settings) noexcept {
    channels_ = spec.channels;
    max_block_frames_ = spec.max_block_frames;
    ceiling_ = std::pow(10.0, settings.ceiling_db / 20.0);
    output_ceiling_ = static_cast<float>(ceiling_);
    if (output_ceiling_ > ceiling_) {
        output_ceiling_ = std::nextafter(output_ceiling_, 0.0F);
    }
    release_ = settings.release_frames == 0 ? 0.0 : std::exp(-1.0 / static_cast<double>(settings.release_frames));
    reset();
}

void SamplePeakLimiter::reset() noexcept {
    gain_ = 1.0;
    std::fill(delay_.begin(), delay_.end(), 0.0F);
    delay_cursor_ = 0;
    peak_head_ = 0;
    peak_count_ = 0;
    position_ = 0;
    tail_remaining_ = 0;
    draining_ = false;
}

bool SamplePeakLimiter::process(float* interleaved, std::size_t frames) noexcept {
    if (channels_ == 0 || (draining_ && frames != 0) || frames > max_block_frames_ || (interleaved == nullptr && frames != 0)) {
        return false;
    }
    return process_block(detail::InterleavedBlock{interleaved, channels_}, frames);
}

bool SamplePeakLimiter::process_planar(float* const* buffers, std::size_t frames, std::size_t channels) noexcept {
    return process_planar(buffers, buffers, frames, channels);
}

bool SamplePeakLimiter::process_planar(const float* const* inputs, float* const* outputs,
                                       std::size_t frames, std::size_t channels) noexcept {
    const detail::PlanarBlock block{inputs, outputs, channels};
    if (channels_ == 0 || (draining_ && frames != 0) || frames > max_block_frames_ ||
        channels != channels_ || !block.valid_routes(frames)) {
        return false;
    }
    return process_block(block, frames);
}

bool SamplePeakLimiter::drain(float* interleaved, std::size_t capacity_frames, std::size_t& written) noexcept {
    if (channels_ == 0 || capacity_frames > max_block_frames_ || (interleaved == nullptr && capacity_frames != 0)) {
        return false;
    }
    drain_block(detail::InterleavedBlock{interleaved, channels_}, capacity_frames, written);
    return true;
}

bool SamplePeakLimiter::drain_planar(float* const* outputs, std::size_t capacity_frames,
                                     std::size_t channels, std::size_t& written) noexcept {
    const detail::PlanarBlock block{outputs, outputs, channels};
    if (channels_ == 0 || capacity_frames > max_block_frames_ || channels != channels_ ||
        !block.valid_routes(capacity_frames)) {
        return false;
    }
    drain_block(block, capacity_frames, written);
    return true;
}

template <typename Block>
void SamplePeakLimiter::drain_block(Block block, std::size_t capacity_frames, std::size_t& written) noexcept {
    written = std::min(tail_remaining_, capacity_frames);
    if (written != 0) {
        write_block(TailBlock<Block>{block}, written);
        tail_remaining_ -= written;
        draining_ = true;
    }
}

template <typename Block>
bool SamplePeakLimiter::process_block(Block block, std::size_t frames) noexcept {
    // Once the input is finite, a nonnegative gain at most one cannot overflow.
    for (std::size_t frame = 0; frame < frames; ++frame) {
        for (std::size_t channel = 0; channel < channels_; ++channel) {
            if (!std::isfinite(block.input(frame, channel))) {
                return false;
            }
        }
    }
    write_block(block, frames);
    if (frames != 0) {
        tail_remaining_ = lookahead_;
    }
    return true;
}

double SamplePeakLimiter::window_peak(double peak) noexcept {
    const auto capacity = peaks_.size();
    // The frame reusing this position is the next input after the entire window.
    if (peak_count_ != 0 && peaks_[peak_head_].position == position_) {
        peak_head_ = (peak_head_ + 1) % capacity;
        --peak_count_;
    }
    while (peak_count_ != 0 && peaks_[(peak_head_ + peak_count_ - 1) % capacity].amplitude <= peak) {
        --peak_count_;
    }
    peaks_[(peak_head_ + peak_count_) % capacity] = {peak, position_};
    ++peak_count_;
    position_ = (position_ + 1) % capacity;
    return peaks_[peak_head_].amplitude;
}

template <typename Block>
void SamplePeakLimiter::write_block(Block block, std::size_t frames) noexcept {
    for (std::size_t frame = 0; frame < frames; ++frame) {
        double peak = 0.0;
        for (std::size_t channel = 0; channel < channels_; ++channel) {
            peak = std::max(peak, std::abs(static_cast<double>(block.input(frame, channel))));
        }
        if (lookahead_ != 0) {
            peak = window_peak(peak);
        }
        const double target = peak > ceiling_ ? ceiling_ / peak : 1.0;
        gain_ = std::min(target, 1.0 + (gain_ - 1.0) * release_);
        for (std::size_t channel = 0; channel < channels_; ++channel) {
            float input = block.input(frame, channel);
            if (lookahead_ != 0) {
                std::swap(input, delay_[delay_cursor_ * channels_ + channel]);
            }
            const auto sample = static_cast<float>(input * gain_);
            block.sample(frame, channel) = std::clamp(sample, -output_ceiling_, output_ceiling_);
        }
        if (lookahead_ != 0) {
            delay_cursor_ = (delay_cursor_ + 1) % lookahead_;
        }
    }
}

}  // namespace portable_dsp
