// SPDX-License-Identifier: MIT
#include <portable_dsp/delay.hpp>
#include <portable_dsp/gain.hpp>
#include <portable_dsp/sine_voice.hpp>

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <iterator>

namespace {

constexpr std::size_t channels = 2;
constexpr std::size_t frame_count = 8;
using Stereo = std::array<float, frame_count * channels>;
using portable_dsp::SineVoiceEvent;
using portable_dsp::SineVoiceEventKind;

bool render(std::size_t block_size, Stereo& mix) {
    const portable_dsp::ProcessSpec spec{48000, block_size, channels};
    portable_dsp::SineVoice source;
    portable_dsp::Delay send;
    if (!source.prepare(spec, {4, 4}) || !send.prepare(spec, 2)) return false;

    constexpr SineVoiceEvent program[]{
        {0, SineVoiceEventKind::note_on, 1, 12000, 1},
        {4, SineVoiceEventKind::note_off, 1},
    };
    Stereo dry{};
    Stereo wet{};
    for (std::size_t start = 0; start < frame_count; start += block_size) {
        const auto frames = std::min(block_size, frame_count - start);
        std::array<SineVoiceEvent, std::size(program)> events{};
        std::size_t event_count = 0;
        for (const auto& event : program) {
            if (start <= event.frame_offset && event.frame_offset < start + frames) {
                auto& mapped = events[event_count++];
                mapped = event;
                mapped.frame_offset -= start;
            }
        }

        if (!source.process(dry.data(), frames, events.data(), event_count)) return false;
        const auto samples = frames * channels;
        std::copy_n(dry.begin(), samples, wet.begin());
        if (!send.process(wet.data(), frames) ||
            !portable_dsp::process_gain(dry.data(), samples, .5f) ||
            !portable_dsp::process_gain(wet.data(), samples, .25f)) return false;

        auto output = mix.begin() + start * channels;
        for (std::size_t sample = 0; sample < samples; ++sample) {
            output[sample] = dry[sample] + wet[sample];
        }
    }
    return true;
}

}  // namespace

int main() {
    Stereo single_block{};
    Stereo split_blocks{};
    if (!render(8, single_block) || !render(3, split_blocks) || single_block != split_blocks) return 1;
    constexpr std::array<float, frame_count> expected{0, .25f, 0, -.375f, 0, 0, 0, .125f};
    for (std::size_t frame = 0; frame < frame_count; ++frame) {
        const auto left = single_block[frame * channels];
        const auto right = single_block[frame * channels + 1];
        if (std::abs(left - expected[frame]) > 1e-6f || left != right) return 1;
        std::printf("%zu  %.3f  %.3f\n", frame, left, right);
    }
    return 0;
}
