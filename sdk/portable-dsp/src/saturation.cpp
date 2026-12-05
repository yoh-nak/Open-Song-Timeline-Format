// SPDX-License-Identifier: MIT
#include <portable_dsp/hard_clip.hpp>
#include <portable_dsp/tanh_saturator.hpp>

#include "audio_block.hpp"

#include <algorithm>
#include <cmath>
#include <limits>

namespace portable_dsp {
namespace {

constexpr auto max_samples = static_cast<std::size_t>(std::numeric_limits<std::ptrdiff_t>::max()) / sizeof(float);

template <typename Settings>
bool valid(Settings settings) noexcept {
    return settings.drive >= 0 && settings.drive <= 64 && settings.ceiling > 0 && settings.ceiling <= 16 &&
        settings.mix >= 0 && settings.mix <= 1;
}

template <typename Block, typename Settings, typename Transfer>
bool process(Block block, std::size_t frames, Settings settings, Transfer transfer) noexcept {
    for (std::size_t frame = 0; frame < frames; ++frame) {
        for (std::size_t channel = 0; channel < block.channels; ++channel) {
            if (!std::isfinite(block.input(frame, channel))) return false;
        }
    }
    const double drive = settings.drive;
    const double ceiling = settings.ceiling;
    const double mix = settings.mix;
    for (std::size_t frame = 0; frame < frames; ++frame) {
        for (std::size_t channel = 0; channel < block.channels; ++channel) {
            const auto dry = block.input(frame, channel);
            block.sample(frame, channel) =
                mix == 0 ? dry : static_cast<float>((1 - mix) * dry + mix * transfer(drive * dry, ceiling));
        }
    }
    return true;
}

template <typename Settings, typename Transfer>
bool process_interleaved(float* samples, std::size_t sample_count, Settings settings, Transfer transfer) noexcept {
    if (!valid(settings) || sample_count > max_samples || (!samples && sample_count != 0)) return false;
    return process(detail::InterleavedBlock{samples, 1}, sample_count, settings, transfer);
}

template <typename Settings, typename Transfer>
bool process_planar(const float* const* inputs, float* const* outputs, std::size_t frames,
                    std::size_t channels, Settings settings, Transfer transfer) noexcept {
    const detail::PlanarBlock block{inputs, outputs, channels};
    if (!valid(settings) || channels == 0 || frames > max_samples / channels || !block.valid_routes(frames)) return false;
    return process(block, frames, settings, transfer);
}

double hard_clip(double driven, double ceiling) noexcept {
    return std::clamp(driven, -ceiling, ceiling);
}

double tanh_transfer(double driven, double ceiling) noexcept {
    return ceiling * std::tanh(driven / ceiling);
}

}  // namespace

bool process_hard_clip(float* samples, std::size_t sample_count, HardClipSettings settings) noexcept {
    return process_interleaved(samples, sample_count, settings, hard_clip);
}

bool process_hard_clip_planar(const float* const* inputs, float* const* outputs,
                             std::size_t frames, std::size_t channels, HardClipSettings settings) noexcept {
    return process_planar(inputs, outputs, frames, channels, settings, hard_clip);
}

bool process_tanh_saturation(float* samples, std::size_t sample_count, TanhSaturatorSettings settings) noexcept {
    return process_interleaved(samples, sample_count, settings, tanh_transfer);
}

bool process_tanh_saturation_planar(const float* const* inputs, float* const* outputs, std::size_t frames,
                                    std::size_t channels, TanhSaturatorSettings settings) noexcept {
    return process_planar(inputs, outputs, frames, channels, settings, tanh_transfer);
}

}  // namespace portable_dsp
