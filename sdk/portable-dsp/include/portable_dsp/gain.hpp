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

struct GainEvent {
    std::size_t frame_offset;
    float linear_gain;
};

// Applies step changes before the named frame on all interleaved channels.
// Events must have strictly increasing offsets in [0, frames). The host passes
// an event at a block boundary as offset zero in the next block. On success,
// linear_gain is the value to carry to the next block. The sample buffer,
// event array and gain state must not overlap.
// Returns false on invalid arguments without changing samples or gain state.
// An empty block accepts no events and leaves the gain unchanged. Supply
// finite samples and gains that keep the output finite. Allocates no memory.
bool process_gain_events(float* interleaved, std::size_t frames, std::size_t channels,
                         const GainEvent* events, std::size_t event_count, float& linear_gain) noexcept;

}  // namespace portable_dsp
