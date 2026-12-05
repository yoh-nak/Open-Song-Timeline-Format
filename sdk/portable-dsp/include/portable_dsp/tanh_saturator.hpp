// SPDX-License-Identifier: MIT
#pragma once

#include <cstddef>

namespace portable_dsp {

struct TanhSaturatorSettings {
    float drive{1};
    float ceiling{1};
    float mix{1};
};

// The wet transfer is ceiling * tanh(drive * input / ceiling). Blend the
// wet signal with the original according to mix. Drive is 0..64, ceiling is
// in (0, 16], and mix is 0..1. The complete input block must be finite.
// Invalid calls leave all samples intact. A zero count accepts a null block.
// Processing allocates no memory and keeps no stream state.
bool process_tanh_saturation(float* samples, std::size_t sample_count,
                             TanhSaturatorSettings settings = {}) noexcept;

// Same transfer on planar Float32. Each output can equal its own input exactly.
// All other input/output overlaps and any overlap between outputs are rejected.
// Pointer arrays must be separate from sample storage.
bool process_tanh_saturation_planar(const float* const* inputs, float* const* outputs, std::size_t frames,
                                    std::size_t channels, TanhSaturatorSettings settings = {}) noexcept;

}  // namespace portable_dsp
