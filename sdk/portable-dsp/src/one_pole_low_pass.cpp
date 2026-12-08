// SPDX-License-Identifier: MIT
#include <portable_dsp/one_pole_low_pass.hpp>

#include "audio_block.hpp"

#include <algorithm>
#include <cmath>
#include <limits>

namespace portable_dsp {

namespace {

double filter_alpha(double sample_rate_hz, double cutoff_hz) noexcept {
    const auto cutoff = OnePoleLowPass::cutoff_parameter(sample_rate_hz);
    if (!cutoff || !cutoff->contains(cutoff_hz)) {
        return 0;
    }
    constexpr double pi = 3.14159265358979323846;
    const double sine = std::sin(pi * (cutoff_hz / sample_rate_hz));
    // Rationalized form of sqrt((1-cos(w)) * (3-cos(w))) - (1-cos(w)).
    return 2 * sine / (std::sqrt(1 + sine * sine) + sine);
}

}  // namespace

bool OnePoleLowPass::prepare(ProcessSpec spec, double cutoff_hz) {
    if (spec.channels == 0 || spec.channels > history_.max_size() || spec.max_block_frames == 0 ||
        spec.max_block_frames > std::numeric_limits<std::size_t>::max() / spec.channels) {
        return false;
    }
    const auto alpha = filter_alpha(spec.sample_rate_hz, cutoff_hz);
    if (alpha == 0) {
        return false;
    }

    std::vector<double> history(spec.channels, 0.0);
    history_.swap(history);
    max_block_frames_ = spec.max_block_frames;
    alpha_ = alpha;
    sample_rate_hz_ = spec.sample_rate_hz;
    return true;
}

bool OnePoleLowPass::set_cutoff(double cutoff_hz) noexcept {
    const auto alpha = filter_alpha(sample_rate_hz_, cutoff_hz);
    if (alpha == 0) {
        return false;
    }
    alpha_ = alpha;
    return true;
}

void OnePoleLowPass::reset() noexcept {
    std::fill(history_.begin(), history_.end(), 0.0);
}

bool OnePoleLowPass::process(float* interleaved, std::size_t frames) noexcept {
    if (history_.empty() || frames > max_block_frames_ || (interleaved == nullptr && frames != 0)) {
        return false;
    }
    process_block(detail::InterleavedBlock{interleaved, history_.size()}, frames);
    return true;
}

bool OnePoleLowPass::process_planar(float* const* buffers, std::size_t frames,
                                   std::size_t channels) noexcept {
    return process_planar(buffers, buffers, frames, channels);
}

bool OnePoleLowPass::process_planar(const float* const* inputs, float* const* outputs,
                                   std::size_t frames, std::size_t channels) noexcept {
    const detail::PlanarBlock block{inputs, outputs, channels};
    if (history_.empty() || frames > max_block_frames_ || channels != history_.size() ||
        !block.valid_routes(frames)) {
        return false;
    }
    process_block(block, frames);
    return true;
}

template <typename Block>
void OnePoleLowPass::process_block(Block block, std::size_t frames) noexcept {
    for (std::size_t frame = 0; frame < frames; ++frame) {
        for (std::size_t channel = 0; channel < history_.size(); ++channel) {
            double& previous = history_[channel];
            previous += alpha_ * (block.input(frame, channel) - previous);
            block.sample(frame, channel) = static_cast<float>(previous);
        }
    }
}

}  // namespace portable_dsp
