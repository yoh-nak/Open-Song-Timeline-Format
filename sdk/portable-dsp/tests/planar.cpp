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
    const std::array<float*, 2> duplicated{head[0], head[0]};
    const std::array<float*, 2> overlapping{head[0], head[0] + 1};
    const GainRampEvent next{1, 2, 2};
    const GainRampEvent out_of_range{4, 1, 1};
    if (separate.process_planar(missing.data(), 4, 2, &next, 1) ||
        separate.process_planar(duplicated.data(), 4, 2, &next, 1) ||
        separate.process_planar(overlapping.data(), 4, 2, &next, 1) ||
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
    const std::array<float*, 2> duplicated{head[0], head[0]};
    const std::array<float*, 2> overlapping{head[0], head[0] + 1};
    if (separate.process_planar(missing.data(), 5, 2) || separate.process_planar(tail.data(), 5, 1) ||
        separate.process_planar(duplicated.data(), 5, 2) || separate.process_planar(overlapping.data(), 5, 2) ||
        separate.process_planar(tail.data(), 7, 2) || planar.interleaved() != before ||
        !separate.process_planar(nullptr, 0, 2) || !separate.process_planar(tail.data(), 5, 2) ||
        planar.interleaved() != expected) {
        return false;
    }
    std::array<float, 4> flushed{};
    return separate.process(flushed.data(), 2) && flushed == std::array<float, 4>{5, -5, 6, -6};
}

bool check_separate_buffers() {
    constexpr std::size_t frames = 3;
    const std::array<float, 4> left{1, 2, 3, 4};
    const std::array<float, 4> right{-1, -2, -3, -4};
    auto source_left = left;
    auto source_right = right;
    std::array<float, 6> destination{};
    const std::array<const float*, 2> input{source_left.data(), source_right.data()};
    // Adjacent output slices are disjoint.
    const std::array<float*, 2> output{destination.data(), destination.data() + frames};
    const std::array<float*, 2> partial{source_left.data() + 1, output[1]};
    const std::array<float*, 2> cross{source_right.data(), output[1]};
    const std::array<float*, 2> duplicate{output[0], output[0]};
    const std::array<float*, 2> overlapping{output[0], output[0] + 1};
    portable_dsp::GainSmoother gain;
    portable_dsp::Delay delay;
    portable_dsp::GainSmoother reference_gain;
    portable_dsp::Delay reference_delay;
    std::array<float, 6> gain_reference{1, 2, 3, -1, -2, -3};
    auto delay_reference = gain_reference;
    const std::array<float*, 2> gain_channels{gain_reference.data(), gain_reference.data() + frames};
    const std::array<float*, 2> delay_channels{delay_reference.data(), delay_reference.data() + frames};
    const portable_dsp::GainRampEvent fade{0, 0, 2};
    if (!delay.prepare({48000, frames, 2}, 1) || !reference_delay.prepare({48000, frames, 2}, 1) ||
        !reference_gain.process_planar(gain_channels.data(), frames, 2, &fade, 1) ||
        !reference_delay.process_planar(delay_channels.data(), frames, 2)) {
        return false;
    }
    for (const auto& invalid : {partial, cross, duplicate, overlapping}) {
        if (gain.process_planar(input.data(), invalid.data(), frames, 2, &fade, 1) ||
            delay.process_planar(input.data(), invalid.data(), frames, 2) ||
            source_left != left || source_right != right || destination != std::array<float, 6>{}) {
            return false;
        }
    }
    if (!gain.process_planar(input.data(), output.data(), frames, 2, &fade, 1) ||
        destination != gain_reference ||
        !delay.process_planar(input.data(), output.data(), frames, 2) ||
        destination != delay_reference ||
        source_left != left || source_right != right) {
        return false;
    }

    // Match one channel exactly while writing the other to a separate buffer.
    auto mixed_left = left;
    const std::array<const float*, 2> mixed_input{mixed_left.data(), source_right.data()};
    const std::array<float*, 2> mixed_output{mixed_left.data(), output[1]};
    if (!gain.reset(0.5f) || !gain.process_planar(mixed_input.data(), mixed_output.data(), frames, 2, nullptr, 0) ||
        mixed_left != std::array<float, 4>{.5f, 1, 1.5f, 4} || source_right != right ||
        destination != std::array<float, 6>{0, 1, 2, -.5f, -1, -1.5f}) {
        return false;
    }
    std::array<float, 2> tail{};
    return delay.process(tail.data(), 1) && tail == std::array<float, 2>{3, -3};
}

}  // namespace

int main() {
    if (!check_gain()) {
        return 1;
    }
    if (!check_delay()) {
        return 2;
    }
    return check_separate_buffers() ? 0 : 3;
}
