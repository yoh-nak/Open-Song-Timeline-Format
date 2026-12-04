// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/gain.hpp>

#include <cstdint>
#include <vector>

namespace portable_dsp {

struct GainPoint {
    std::uint64_t frame;
    float linear_gain;
    std::size_t ramp_frames;
};

enum class GainBlockStatus { ok, insufficient_capacity, invalid_argument };

struct GainBlockResult {
    GainBlockStatus status;
    // Number written on success, required capacity if insufficient, zero otherwise.
    std::size_t event_count;
};

// Maps scheduled points in one host frame clock. Block queries are read-only.
// The host must synchronize replacement of the schedule with queries.
class GainTimeline final {
public:
    // Copies strictly increasing points with finite gains. Call off the audio
    // callback. Invalid input and allocation failure preserve the old schedule.
    // Allocation errors propagate. An empty input clears the schedule.
    bool set_points(const GainPoint* points, std::size_t count);

    // Maps [block_start, block_start + frames) into caller-owned storage without
    // allocation. The last included frame must fit in uint64_t. A boundary point is
    // mapped only in the next block. Null output requires zero capacity.
    // An error leaves the output untouched and the same block can be retried.
    GainBlockResult events_for_block(std::uint64_t block_start, std::size_t frames,
                                     GainRampEvent* output, std::size_t capacity) const noexcept;

    // Restore the state immediately before frame using initial_gain at frame
    // zero. Events at frame itself are left for the next block query. Work is
    // proportional to the number of earlier points. Call outside the audio
    // callback. A non-finite initial gain leaves smoother unchanged.
    bool restore_before(std::uint64_t frame, float initial_gain, GainSmoother& smoother) const noexcept;

private:
    std::vector<GainPoint> points_;
};

}  // namespace portable_dsp
