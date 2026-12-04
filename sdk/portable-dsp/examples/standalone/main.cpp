// SPDX-License-Identifier: MIT
#include <portable_dsp/gain.hpp>
#include <portable_dsp/delay.hpp>
#include <portable_dsp/gain_timeline.hpp>
#include <portable_dsp/fir.hpp>

#include <array>
#include <iostream>

int main() {
    // Two stereo frames in interleaved order, supplied by the application.
    std::array<float, 4> block{0.5f, -0.5f, 1.0f, -1.0f};
    if (!portable_dsp::process_gain(block.data(), block.size(), 0.5f)) {
        return 1;
    }
    for (const float sample : block) {
        std::cout << sample << '\n';
    }
    if (block != std::array<float, 4>{0.25f, -0.25f, 0.5f, -0.5f}) {
        return 2;
    }
    portable_dsp::Delay delay;
    if (!delay.prepare({48000.0, 2, 2}, 1) || !delay.process(block.data(), 2)) {
        return 3;
    }
    if (block != std::array<float, 4>{0.0f, 0.0f, 0.25f, -0.25f}) {
        return 4;
    }
    float gain = 1.0f;
    const portable_dsp::GainEvent change{1, 2.0f};
    if (!portable_dsp::process_gain_events(block.data(), 2, 2, &change, 1, gain) ||
        block != std::array<float, 4>{0.0f, 0.0f, 0.5f, -0.5f} || gain != 2.0f) {
        return 5;
    }
    portable_dsp::GainSmoother smoother;
    std::array<float, 4> fade{1.0f, -1.0f, 1.0f, -1.0f};
    const portable_dsp::GainPoint fade_out{48000, 0.0f, 4};
    portable_dsp::GainTimeline timeline;
    if (!timeline.set_points(&fade_out, 1)) {
        return 6;
    }
    portable_dsp::GainRampEvent event{};
    const auto mapped = timeline.events_for_block(48000, 2, &event, 1);
    if (mapped.status != portable_dsp::GainBlockStatus::ok || mapped.event_count != 1 ||
        !smoother.process(fade.data(), 2, 2, &event, mapped.event_count) ||
        fade != std::array<float, 4>{0.75f, -0.75f, 0.5f, -0.5f}) {
        return 7;
    }
    std::array<float, 4> after_seek{1.0f, -1.0f, 1.0f, -1.0f};
    if (!timeline.restore_before(48001, 1.0f, smoother) ||
        !smoother.process(after_seek.data(), 2, 2, nullptr, 0) ||
        after_seek != std::array<float, 4>{0.5f, -0.5f, 0.25f, -0.25f}) {
        return 8;
    }
    std::array<float, 2> left{1, 1};
    std::array<float, 2> right{-1, -1};
    std::array<float*, 2> channels{left.data(), right.data()};
    if (!timeline.restore_before(48001, 1.0f, smoother) ||
        !smoother.process_planar(channels.data(), 2, 2, nullptr, 0) ||
        left != std::array<float, 2>{0.5f, 0.25f} || right != std::array<float, 2>{-0.5f, -0.25f}) {
        return 9;
    }
    const std::array<const float*, 2> input{left.data(), right.data()};
    std::array<float, 2> out_left{};
    std::array<float, 2> out_right{};
    const std::array<float*, 2> output{out_left.data(), out_right.data()};
    if (!smoother.reset(0.5f) || !smoother.process_planar(input.data(), output.data(), 2, 2, nullptr, 0) ||
        out_left != std::array<float, 2>{.25f, .125f} || out_right != std::array<float, 2>{-.25f, -.125f} ||
        left != std::array<float, 2>{.5f, .25f} || right != std::array<float, 2>{-.5f, -.25f}) {
        return 10;
    }
    const std::array<double, 3> kernel{0.5, 0.25, -0.125};
    std::array<float, 3> impulse{1, 0, 0};
    portable_dsp::Fir fir;
    if (!fir.prepare({48000, impulse.size(), 1}, kernel.data(), kernel.size()) ||
        !fir.process(impulse.data(), impulse.size()) ||
        impulse != std::array<float, 3>{0.5f, 0.25f, -0.125f}) {
        return 11;
    }
    return 0;
}
