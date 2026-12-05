// SPDX-License-Identifier: MIT
#pragma once

#include <cstddef>
#include <cstdint>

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

struct GainRampEvent {
    std::size_t frame_offset;
    float linear_gain;
    std::size_t ramp_frames;
};

// Linear-amplitude gain automation for one stream. Serialize all
// calls to an instance. A new instance starts at unity gain.
class GainSmoother final {
public:
    // Cancels a ramp and sets the gain used by the next frame. A non-finite
    // value returns false and preserves the current state.
    bool reset(float linear_gain = 1.0f) noexcept;

    // Events use the same strictly increasing, block-relative offsets as
    // process_gain_events. A zero-length ramp changes the gain immediately.
    // For N ramp frames, the event frame advances 1/N of the way and the
    // Nth frame applies the target. An event during a ramp starts from the
    // gain applied on the previous frame. Ramp state crosses block boundaries.
    // Invalid calls leave audio and state untouched. An empty block accepts
    // no events and does not advance the ramp. The event array must not overlap
    // audio. Supply finite samples and gains that keep output finite.
    bool process(float* interleaved, std::size_t frames, std::size_t channels,
                 const GainRampEvent* events, std::size_t event_count) noexcept;

    // Same event and state rules with one writable, nonoverlapping buffer per
    // channel. Each buffer has frames samples. Empty blocks permit null buffers.
    bool process_planar(float* const* channel_buffers, std::size_t frames, std::size_t channels,
                        const GainRampEvent* events, std::size_t event_count) noexcept;

    // Separate channel input and output arrays. Each buffer holds frames
    // samples. Outputs must not overlap each other. An output may exactly
    // match its own input. All other input/output overlaps are rejected before
    // writing or advancing state. Pointer arrays must stay valid and separate
    // from sample storage. Empty blocks permit null arrays.
    bool process_planar(const float* const* inputs, float* const* outputs, std::size_t frames,
                        std::size_t channels, const GainRampEvent* events, std::size_t event_count) noexcept;

private:
    friend class GainTimeline;
    friend class SineVoice;

    void start_ramp(float target, std::size_t frames) noexcept;
    void advance(std::uint64_t frames) noexcept;
    template <typename Block>
    void apply(Block block, std::size_t first_frame, std::size_t frames) noexcept;
    template <typename Block>
    void process_block(Block block, std::size_t frames, const GainRampEvent* events,
                       std::size_t event_count) noexcept;

    float current_{1.0f};
    float origin_{1.0f};
    float target_{1.0f};
    std::size_t length_{};
    std::size_t elapsed_{};
};

}  // namespace portable_dsp
