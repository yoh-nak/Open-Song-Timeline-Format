// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/compressor.hpp>

#include <cmath>

namespace portable_dsp::detail {

inline bool valid_compressor_db(double value) noexcept {
    return value >= -120.0 && value <= 24.0;
}

inline bool valid_compressor_ratio(double value) noexcept {
    return value >= 1.0 && value <= 1000.0;
}

enum class CompressorPreparationIssue { none, sample_rate, channels, block_frames, settings };

inline CompressorPreparationIssue compressor_preparation_issue(
    ProcessSpec spec, const CompressorSettings& settings, std::size_t max_output_samples) noexcept {
    constexpr std::size_t max_smoothing_frames = 16777216;
    if (!std::isfinite(spec.sample_rate_hz) || spec.sample_rate_hz <= 0)
        return CompressorPreparationIssue::sample_rate;
    if (spec.channels == 0) return CompressorPreparationIssue::channels;
    if (spec.max_block_frames == 0 || spec.max_block_frames > max_output_samples / spec.channels)
        return CompressorPreparationIssue::block_frames;
    if (!valid_compressor_db(settings.threshold_db) || !valid_compressor_db(settings.makeup_db) ||
        !valid_compressor_ratio(settings.ratio) || !(settings.knee_db >= 0.0 && settings.knee_db <= 48.0) ||
        settings.attack_frames > max_smoothing_frames || settings.release_frames > max_smoothing_frames)
        return CompressorPreparationIssue::settings;
    return CompressorPreparationIssue::none;
}

inline bool valid_compressor_curve(const CompressorCurveEvent* events, std::size_t count,
                                   std::size_t frames) noexcept {
    if (count > frames || (count != 0 && events == nullptr)) {
        return false;
    }
    for (std::size_t index = 0; index < count; ++index) {
        const auto& event = events[index];
        if (event.frame_offset >= frames || (index != 0 && event.frame_offset <= events[index - 1].frame_offset) ||
            !valid_compressor_db(event.threshold_db) || !valid_compressor_ratio(event.ratio)) {
            return false;
        }
    }
    return true;
}

}  // namespace portable_dsp::detail
