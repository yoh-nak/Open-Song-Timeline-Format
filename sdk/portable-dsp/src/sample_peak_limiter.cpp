// SPDX-License-Identifier: MIT
#include <portable_dsp/sample_peak_limiter.hpp>

#include "audio_block.hpp"

#include <algorithm>
#include <cmath>
#include <limits>

namespace portable_dsp {

bool SamplePeakLimiter::prepare(ProcessSpec spec, SamplePeakLimiterSettings settings) noexcept {
    constexpr auto maximum_samples = static_cast<std::size_t>(std::numeric_limits<std::ptrdiff_t>::max()) / sizeof(float);
    if (!std::isfinite(spec.sample_rate_hz) || spec.sample_rate_hz <= 0 ||
        spec.channels == 0 || spec.max_block_frames == 0 ||
        spec.max_block_frames > maximum_samples / spec.channels ||
        !(settings.ceiling_db >= -120 && settings.ceiling_db <= 0) || settings.release_frames > 16777216) {
        return false;
    }
    channels_ = spec.channels;
    max_block_frames_ = spec.max_block_frames;
    ceiling_ = std::pow(10.0, settings.ceiling_db / 20.0);
    output_ceiling_ = static_cast<float>(ceiling_);
    if (output_ceiling_ > ceiling_) {
        output_ceiling_ = std::nextafter(output_ceiling_, 0.0F);
    }
    release_ = settings.release_frames == 0 ? 0.0 : std::exp(-1.0 / static_cast<double>(settings.release_frames));
    reset();
    return true;
}

void SamplePeakLimiter::reset() noexcept {
    gain_ = 1.0;
}

bool SamplePeakLimiter::process(float* interleaved, std::size_t frames) noexcept {
    if (channels_ == 0 || frames > max_block_frames_ || (interleaved == nullptr && frames != 0)) {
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
    if (channels_ == 0 || frames > max_block_frames_ || channels != channels_ || !block.valid_routes(frames)) {
        return false;
    }
    return process_block(block, frames);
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
    for (std::size_t frame = 0; frame < frames; ++frame) {
        double peak = 0.0;
        for (std::size_t channel = 0; channel < channels_; ++channel) {
            peak = std::max(peak, std::abs(static_cast<double>(block.input(frame, channel))));
        }
        const double target = peak > ceiling_ ? ceiling_ / peak : 1.0;
        gain_ = std::min(target, 1.0 + (gain_ - 1.0) * release_);
        for (std::size_t channel = 0; channel < channels_; ++channel) {
            const auto sample = static_cast<float>(block.input(frame, channel) * gain_);
            block.sample(frame, channel) = std::clamp(sample, -output_ceiling_, output_ceiling_);
        }
    }
    return true;
}

}  // namespace portable_dsp
