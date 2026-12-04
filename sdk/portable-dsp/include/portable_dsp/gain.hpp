// SPDX-License-Identifier: MIT
#pragma once

#include <cstddef>

namespace portable_dsp {

// Applies a constant linear amplitude gain in place, using the caller's sample
// layout. Zero samples permit a null buffer. Returns false for a null nonempty
// buffer or a non-finite gain and leaves the buffer untouched on failure.
// Callers supply finite samples and choose a gain that keeps the result finite.
// The function performs no allocation, clipping, smoothing or format conversion.
bool process_gain(float* samples, std::size_t sample_count, float linear_gain) noexcept;

}  // namespace portable_dsp
