// SPDX-License-Identifier: MIT
#include <portable_dsp/sine_voice.hpp>

#include <array>
#include <cmath>
#include <cstdio>
#include <cstring>
#include <iterator>

int main(int argc, char** argv) {
    const bool planar = argc == 2 && std::strcmp(argv[1], "--planar") == 0;
    const bool note_gain = argc == 2 && std::strcmp(argv[1], "--note-gain") == 0;
    if (argc != 1 && !planar && !note_gain) return 1;
    using portable_dsp::SineVoiceEventKind;
    portable_dsp::SineVoice voice;
    constexpr portable_dsp::SineVoiceEvent events[]{
        {0, SineVoiceEventKind::note_on, 1, 12000, 1},
        {4, SineVoiceEventKind::note_off, 1},
    };
    constexpr portable_dsp::SineVoiceEvent gain_events[]{
        events[0], {1, SineVoiceEventKind::note_gain, 1, 0, .25f}, events[1],
    };
    std::array<float, 16> stereo{};
    float* channels[]{stereo.data(), stereo.data() + 8};
    if (!voice.prepare({48000, 8, 2}, {4, 4})) return 1;
    const auto* program = note_gain ? gain_events : events;
    const auto event_count = note_gain ? std::size(gain_events) : std::size(events);
    if (!(planar ? voice.process_planar(channels, 8, 2, program, event_count)
                 : voice.process(stereo.data(), 8, program, event_count))) return 1;
    const auto expected = note_gain ? std::array<float, 8>{0, .25f, 0, -.25f, 0, .125f, 0, 0}
                                    : std::array<float, 8>{0, .5f, 0, -1, 0, .5f, 0, 0};
    for (std::size_t frame = 0; frame < expected.size(); ++frame) {
        const auto left = planar ? channels[0][frame] : stereo[2 * frame];
        const auto right = planar ? channels[1][frame] : stereo[2 * frame + 1];
        if (std::abs(left - expected[frame]) > 1e-6f || left != right) return 1;
        std::printf("%zu  %.3f  %.3f\n", frame, left, right);
    }
    return 0;
}
