// SPDX-License-Identifier: MIT
#include <portable_dsp/gain_timeline.hpp>

#include <algorithm>
#include <cmath>
#include <limits>

namespace portable_dsp {

bool GainTimeline::set_points(const GainPoint* points, std::size_t count) {
    if ((points == nullptr && count != 0) || count > points_.max_size()) {
        return false;
    }
    for (std::size_t index = 0; index < count; ++index) {
        const auto& point = points[index];
        if (!std::isfinite(point.linear_gain) ||
            (index != 0 && point.frame <= points[index - 1].frame)) {
            return false;
        }
    }
    if (count == 0) {
        points_.clear();
    } else {
        std::vector<GainPoint> replacement(points, points + count);
        points_.swap(replacement);
    }
    return true;
}

GainBlockResult GainTimeline::events_for_block(std::uint64_t block_start, std::size_t frames,
                                               GainRampEvent* output, std::size_t capacity) const noexcept {
    if (output == nullptr && capacity != 0) {
        return {GainBlockStatus::invalid_argument, 0};
    }
    if (frames == 0) {
        return {GainBlockStatus::ok, 0};
    }
    if (frames - 1 > std::numeric_limits<std::uint64_t>::max() - block_start) {
        return {GainBlockStatus::invalid_argument, 0};
    }
    const auto block_last = block_start + static_cast<std::uint64_t>(frames - 1);
    const auto first = std::lower_bound(points_.begin(), points_.end(), block_start,
        [](const GainPoint& point, std::uint64_t frame) { return point.frame < frame; });
    const auto last = std::upper_bound(first, points_.end(), block_last,
        [](std::uint64_t frame, const GainPoint& point) { return frame < point.frame; });
    const auto count = static_cast<std::size_t>(last - first);
    if (count > capacity) {
        return {GainBlockStatus::insufficient_capacity, count};
    }
    for (std::size_t index = 0; index < count; ++index) {
        const auto& point = first[index];
        output[index] = {static_cast<std::size_t>(point.frame - block_start), point.linear_gain, point.ramp_frames};
    }
    return {GainBlockStatus::ok, count};
}

bool GainTimeline::restore_before(std::uint64_t frame, float initial_gain, GainSmoother& smoother) const noexcept {
    if (!smoother.reset(initial_gain)) {
        return false;
    }
    std::uint64_t cursor = 0;
    for (const auto& point : points_) {
        if (point.frame >= frame) {
            break;
        }
        smoother.advance(point.frame - cursor);
        smoother.start_ramp(point.linear_gain, point.ramp_frames);
        cursor = point.frame;
    }
    smoother.advance(frame - cursor);
    return true;
}

}  // namespace portable_dsp
