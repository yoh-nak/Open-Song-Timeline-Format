// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/compressor.hpp>

namespace portable_dsp::detail {

inline bool valid_compressor_db(double value) noexcept {
    return value >= -120.0 && value <= 24.0;
}

inline bool valid_compressor_ratio(double value) noexcept {
    return value >= 1.0 && value <= 1000.0;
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
