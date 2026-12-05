// SPDX-License-Identifier: MIT
#include <portable_dsp/sine_voice.hpp>

#include <array>
#include <cmath>
#include <cstdio>

int main() {
    using portable_dsp::SineVoiceEventKind;
    portable_dsp::SineVoice voice;
    constexpr portable_dsp::SineVoiceEvent events[]{
        {0, SineVoiceEventKind::note_on, 1, 12000, 1},
        {4, SineVoiceEventKind::note_off, 1},
    };
    std::array<float, 16> stereo{};
    if (!voice.prepare({48000, 8, 2}, {4, 4}) ||
        !voice.process(stereo.data(), 8, events, 2)) return 1;
    constexpr std::array<float, 8> expected{0, .5f, 0, -1, 0, .5f, 0, 0};
    for (std::size_t frame = 0; frame < expected.size(); ++frame) {
        const auto left = stereo[2 * frame];
        const auto right = stereo[2 * frame + 1];
        if (std::abs(left - expected[frame]) > 1e-6f || left != right) return 1;
        std::printf("%zu  %.3f  %.3f\n", frame, left, right);
    }
    return 0;
}
