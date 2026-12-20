// SPDX-License-Identifier: MIT
#pragma once
#include <portable_dsp/offline_reverb.hpp>

namespace portable_dsp::detail {
// Bounded 48 kHz export horizon shared by the C sizing query and renderer.
inline std::size_t reverb_extension(const ReverbPlan& p) noexcept {
    return p.keep_length || !p.mix_permille ? 0 : p.decay_cs*480 + p.pre_ms*48 + 4830;
}
}
