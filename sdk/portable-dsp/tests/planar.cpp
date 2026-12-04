// SPDX-License-Identifier: MIT
#include <portable_dsp/delay.hpp>
#include <portable_dsp/gain.hpp>

#include <array>

namespace {

struct Stereo {
    std::array<float, 6> left{1, 2, 3, 4, 5, 6};
    std::array<float, 6> right{-1, -2, -3, -4, -5, -6};

    std::array<float, 12> interleaved() const noexcept {
        std::array<float, 12> samples{};
        for (std::size_t frame = 0; frame < left.size(); ++frame) {
            samples[frame * 2] = left[frame];
            samples[frame * 2 + 1] = right[frame];
        }
        return samples;
    }
};

bool check_gain() {
    using portable_dsp::GainRampEvent;
    Stereo planar;
    auto expected = planar.interleaved();
    portable_dsp::GainSmoother interleaved;
    portable_dsp::GainSmoother separate;
    const std::array<GainRampEvent, 2> events{{{1, 0, 4}, {3, 2, 2}}};
    std::array<float*, 2> head{planar.left.data(), planar.right.data()};
    std::array<float*, 2> tail{head[0] + 2, head[1] + 2};
    if (!interleaved.process(expected.data(), 6, 2, events.data(), events.size()) ||
        !separate.process_planar(head.data(), 2, 2, events.data(), 1)) {
        return false;
    }

    const auto before = planar.interleaved();
    std::array<float*, 2> missing{tail[0], nullptr};
    const GainRampEvent next{1, 2, 2};
    const GainRampEvent out_of_range{4, 1, 1};
    if (separate.process_planar(missing.data(), 4, 2, &next, 1) ||
        separate.process_planar(tail.data(), 4, 2, &out_of_range, 1) || planar.interleaved() != before ||
        !separate.process_planar(nullptr, 0, 2, nullptr, 0) ||
        !separate.process_planar(tail.data(), 4, 2, &next, 1) || planar.interleaved() != expected) {
        return false;
    }
    std::array<float, 2> switched{1, -1};
    return separate.process(switched.data(), 1, 2, nullptr, 0) && switched == std::array<float, 2>{2, -2};
}

bool check_delay() {
    Stereo planar;
    auto expected = planar.interleaved();
    portable_dsp::Delay interleaved;
    portable_dsp::Delay separate;
    constexpr portable_dsp::ProcessSpec spec{48000, 6, 2};
    std::array<float*, 2> head{planar.left.data(), planar.right.data()};
    std::array<float*, 2> tail{head[0] + 1, head[1] + 1};
    if (!interleaved.prepare(spec, 2) || !separate.prepare(spec, 2) ||
        !interleaved.process(expected.data(), 6) || !separate.process_planar(head.data(), 1, 2)) {
        return false;
    }
    const auto before = planar.interleaved();
    std::array<float*, 2> missing{tail[0], nullptr};
    if (separate.process_planar(missing.data(), 5, 2) || separate.process_planar(tail.data(), 5, 1) ||
        separate.process_planar(tail.data(), 7, 2) || planar.interleaved() != before ||
        !separate.process_planar(nullptr, 0, 2) || !separate.process_planar(tail.data(), 5, 2) ||
        planar.interleaved() != expected) {
        return false;
    }
    std::array<float, 4> flushed{};
    return separate.process(flushed.data(), 2) && flushed == std::array<float, 4>{5, -5, 6, -6};
}

}  // namespace

int main() {
    if (!check_gain()) {
        return 1;
    }
    return check_delay() ? 0 : 2;
}
