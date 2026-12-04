// SPDX-License-Identifier: MIT
#include <portable_dsp/gain_timeline.hpp>

#include <algorithm>
#include <array>
#include <limits>

namespace {

using namespace portable_dsp;

bool matches(const GainRampEvent& event, std::size_t offset, float gain, std::size_t ramp) {
    return event.frame_offset == offset && event.linear_gain == gain && event.ramp_frames == ramp;
}

bool render(const GainTimeline& timeline, GainSmoother& smoother, std::uint64_t start,
            float* samples, std::size_t frames) {
    std::array<GainRampEvent, 3> events{};
    const auto result = timeline.events_for_block(start, frames, events.data(), events.size());
    return result.status == GainBlockStatus::ok &&
        smoother.process(samples, frames, 2, events.data(), result.event_count);
}

int test_restore() {
    constexpr std::size_t frames = 14;
    constexpr float initial = .75f;
    const std::array<GainPoint, 3> points{{{2, 0, 6}, {5, 1, 3}, {10, .5f, 0}}};
    GainTimeline timeline;
    GainSmoother continuous;
    std::array<float, frames * 2> expected;
    expected.fill(1);
    if (!timeline.set_points(points.data(), points.size()) || !continuous.reset(initial) ||
        !render(timeline, continuous, 0, expected.data(), frames)) {
        return 8;
    }
    GainSmoother moved;
    for (std::size_t start = frames; start != 0;) {
        --start;
        std::array<float, frames * 2> output;
        output.fill(1);
        if (!timeline.restore_before(start, initial, moved) ||
            timeline.restore_before(start, std::numeric_limits<float>::infinity(), moved) ||
            !render(timeline, moved, start, output.data(), frames - start) ||
            !std::equal(expected.begin() + 2 * start, expected.end(), output.begin())) {
            return 9;
        }
    }

    constexpr auto limit = std::numeric_limits<std::uint64_t>::max();
    const std::array<GainPoint, 2> late{{{limit - 4, 0, 8}, {limit, .25f, 0}}};
    std::array<float, 4> output{1, -1, 1, -1};
    if (!timeline.set_points(late.data(), late.size()) || !timeline.restore_before(limit - 1, 1, moved) ||
        !render(timeline, moved, limit - 1, output.data(), 2) ||
        output != std::array<float, 4>{.5f, -.5f, .25f, -.25f}) {
        return 10;
    }
    return 0;
}

}  // namespace

int main() {
    using namespace portable_dsp;
    constexpr std::uint64_t start = (std::uint64_t{1} << 53) + 1;
    std::array<GainPoint, 3> points{{{start, .5f, 0}, {start + 2, 1.5f, 2}, {start + 3, 0, 0}}};
    GainTimeline timeline;
    if (!timeline.set_points(points.data(), points.size())) {
        return 1;
    }
    points[0].linear_gain = 2.0f;
    std::array<GainRampEvent, 2> events{{{99, 3, 99}, {98, 4, 98}}};
    const auto short_output = timeline.events_for_block(start + 2, 2, events.data(), 1);
    if (short_output.status != GainBlockStatus::insufficient_capacity || short_output.event_count != 2 ||
        !matches(events[0], 99, 3, 99) || !matches(events[1], 98, 4, 98)) {
        return 2;
    }
    const auto retry = timeline.events_for_block(start + 2, 2, events.data(), events.size());
    if (retry.status != GainBlockStatus::ok || retry.event_count != 2 ||
        !matches(events[0], 0, 1.5f, 2) || !matches(events[1], 1, 0, 0)) {
        return 3;
    }
    const auto earlier = timeline.events_for_block(start, 2, events.data(), events.size());
    const auto probe = timeline.events_for_block(start, 4, nullptr, 0);
    if (earlier.status != GainBlockStatus::ok || earlier.event_count != 1 ||
        !matches(events[0], 0, .5f, 0) || !matches(events[1], 1, 0, 0) ||
        probe.status != GainBlockStatus::insufficient_capacity || probe.event_count != 3) {
        return 4;
    }

    constexpr auto limit = std::numeric_limits<std::uint64_t>::max();
    const GainPoint near_limit{limit - 1, 1, 0};
    const std::array<GainPoint, 2> final_points{{near_limit, {limit, 0, 0}}};
    const std::array<GainPoint, 2> duplicate{{near_limit, near_limit}};
    const GainPoint infinite{0, std::numeric_limits<float>::infinity(), 0};
    GainTimeline far;
    if (!far.set_points(final_points.data(), final_points.size()) || far.set_points(duplicate.data(), duplicate.size()) ||
        far.set_points(&infinite, 1) || far.set_points(nullptr, 1) ||
        far.events_for_block(limit, 0, nullptr, 0).status != GainBlockStatus::ok ||
        far.events_for_block(limit - 1, 3, events.data(), events.size()).status != GainBlockStatus::invalid_argument ||
        far.events_for_block(limit - 1, 1, nullptr, 1).status != GainBlockStatus::invalid_argument ||
        !matches(events[0], 0, .5f, 0)) {
        return 5;
    }
    const auto last = far.events_for_block(limit - 1, 2, events.data(), events.size());
    if (last.status != GainBlockStatus::ok || last.event_count != 2 ||
        !matches(events[0], 0, 1, 0) || !matches(events[1], 1, 0, 0) ||
        !far.set_points(nullptr, 0) || far.events_for_block(limit - 1, 1, nullptr, 0).status != GainBlockStatus::ok) {
        return 6;
    }

    std::array<float, 8> whole{1, -1, 1, -1, 1, -1, 1, -1};
    auto split = whole;
    GainSmoother one_block;
    GainSmoother two_blocks;
    if (!render(timeline, one_block, start, whole.data(), 4) ||
        !render(timeline, two_blocks, start, split.data(), 2) ||
        !render(timeline, two_blocks, start + 2, split.data() + 4, 2) ||
        whole != std::array<float, 8>{.5f, -.5f, .5f, -.5f, 1.f, -1.f, 0, 0} || split != whole) {
        return 7;
    }
    return test_restore();
}
