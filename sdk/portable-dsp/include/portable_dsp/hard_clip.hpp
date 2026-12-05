// SPDX-License-Identifier: MIT
#pragma once

#include <cstddef>

namespace portable_dsp {

struct HardClipSettings {
    float drive{1};
    float ceiling{1};
    float mix{1};
};

// Multiply by drive, clip the wet signal symmetrically to the ceiling, and
// blend the wet and dry signals. Drive is 0..64, ceiling is greater than 0
// through 16, and mix is 0..1. MIX zero preserves every finite dry sample.
// A non-finite sample or invalid argument rejects the whole block before
// writing. Empty blocks permit null buffers. No allocation or retained state.
bool process_hard_clip(float* samples, std::size_t sample_count, HardClipSettings settings = {}) noexcept;

// The same transfer on planar Float32. Each output may match its own input
// exactly. Outputs must be disjoint, and all other input/output overlap is
// rejected. Pointer arrays must be separate from sample storage.
bool process_hard_clip_planar(const float* const* inputs, float* const* outputs,
                             std::size_t frames, std::size_t channels, HardClipSettings settings = {}) noexcept;

}  // namespace portable_dsp
