// SPDX-License-Identifier: MIT
#include <portable_dsp/sine_voice.hpp>

#include <array>
#include <cmath>
#include <iterator>
#include <limits>

namespace {

using portable_dsp::SineVoice;
using portable_dsp::SineVoiceEvent;
using portable_dsp::SineVoiceEventKind;
constexpr auto on = SineVoiceEventKind::note_on;
constexpr auto off = SineVoiceEventKind::note_off;
constexpr auto choke = SineVoiceEventKind::note_choke;
constexpr auto gain = SineVoiceEventKind::note_gain;
constexpr auto frequency = SineVoiceEventKind::note_frequency;

bool close(float actual, float expected) {
    return std::abs(actual - expected) < 1e-6f;
}

bool envelope_and_layout() {
    SineVoice continuous, split;
    if (!continuous.prepare({48000, 12, 2}, {4, 4}) || !split.prepare({48000, 4, 2}, {4, 4})) return false;
    constexpr std::array<SineVoiceEvent, 3> one_block{{
        {0, on, 7, 12000, 1}, {2, off, 8}, {4, off, 7},
    }};
    constexpr SineVoiceEvent release{0, off, 7};
    std::array<float, 24> whole{}, parts{};
    if (!continuous.process(whole.data(), 12, one_block.data(), one_block.size()) ||
        !split.process(parts.data(), 4, one_block.data(), 2) ||
        !split.process(parts.data() + 8, 4, &release, 1) ||
        !split.process(parts.data() + 16, 4) || parts != whole) return false;
    constexpr std::array<float, 12> expected{0, .5f, 0, -1, 0, .5f, 0, 0, 0, 0, 0, 0};
    for (std::size_t frame = 0; frame < expected.size(); ++frame) {
        if (!close(whole[2 * frame], expected[frame]) || whole[2 * frame] != whole[2 * frame + 1]) return false;
    }
    return true;
}

bool retrigger_keeps_audible_phase() {
    SineVoice voice;
    if (!voice.prepare({48000, 8, 1})) return false;
    constexpr std::array<SineVoiceEvent, 4> steps{{
        {0, on, 7, 12000, 1}, {1, on, 9, 6000, .5f}, {1, off, 7}, {3, off, 9},
    }};
    std::array<float, 5> output{};
    if (!voice.process(output.data(), output.size(), steps.data(), steps.size()) ||
        !close(output[0], 0) || !close(output[1], .5f) ||
        !close(output[2], .35355339f) || output[3] != 0 || output[4] != 0) return false;
    constexpr SineVoiceEvent again{0, on, 7, 12000, .5f};
    return voice.process(output.data(), 2, &again, 1) && close(output[0], 0) && close(output[1], .5f);
}

bool bad_call_keeps_audio_and_state() {
    SineVoice voice, control;
    std::array<float, 4> block{99, 99, 99, 99}, expected{};
    const auto untouched = block;
    if (voice.process(block.data(), 1) || block != untouched ||
        !voice.prepare({48000, 4, 1}) || !control.prepare({48000, 4, 1})) return false;
    constexpr SineVoiceEvent note{0, on, 3, 12000, .5f};
    if (!voice.process(block.data(), 1, &note, 1) || !control.process(expected.data(), 1, &note, 1)) return false;
    block = untouched;
    constexpr std::array<SineVoiceEvent, 2> invalid{{{0, off, 3}, {3, on, 2, 24000, 1}}};
    constexpr std::array<SineVoiceEvent, 2> reversed{{{2, off, 3}, {1, off, 3}}};
    const SineVoiceEvent nonfinite{0, on, 3, 12000, std::numeric_limits<float>::infinity()};
    constexpr SineVoiceEvent invalid_choke{0, choke, 3, 12000, 0};
    if (voice.process(block.data(), 4, invalid.data(), invalid.size()) ||
        voice.process(block.data(), 4, reversed.data(), reversed.size()) ||
        voice.process(block.data(), 4, &nonfinite, 1) || voice.process(block.data(), 4, &invalid_choke, 1) ||
        voice.process(block.data(), 0, &note, 1) ||
        voice.prepare({48000, 4, 1}, {16777217, 0}) || block != untouched ||
        !voice.process(nullptr, 0) || !voice.process(block.data(), 4) ||
        !control.process(expected.data(), 4) || block != expected) return false;
    voice.reset();
    return voice.process(block.data(), 4) && block == std::array<float, 4>{};
}

bool choke_ends_only_the_matching_release() {
    SineVoice voice;
    if (!voice.prepare({48000, 8, 1}, {0, 4})) return false;
    constexpr SineVoiceEvent events[]{
        {0, on, 7, 12000, .5f}, {1, choke, 8}, {4, off, 7}, {5, choke, 7}, {6, on, 9, 12000, .25f},
    };
    std::array<float, 8> output{};
    return voice.process(output.data(), output.size(), events, std::size(events)) &&
        close(output[1], .5f) && close(output[3], -.5f) && output[5] == 0 &&
        output[6] == 0 && close(output[7], .25f);
}

bool planar_shares_the_interleaved_clock() {
    SineVoice voice, control;
    if (!voice.prepare({48000, 8, 2}, {2, 4}) || !control.prepare({48000, 8, 2}, {2, 4})) return false;
    constexpr SineVoiceEvent note{1, on, 3, 12000, 1};
    constexpr SineVoiceEvent release{0, off, 3};
    constexpr std::array<SineVoiceEvent, 2> events{{note, {3, off, 3}}};
    std::array<float, 8> left{}, right{};
    left.fill(99);
    right.fill(99);
    float* channels[]{left.data(), right.data()};
    float* overlap[]{left.data(), left.data() + 1};
    float* missing[]{left.data(), nullptr};
    std::array<float, 16> expected{};
    std::array<float, 6> middle{};
    if (!control.process(expected.data(), 8, events.data(), events.size()) ||
        voice.process_planar(overlap, 3, 2, &note, 1) ||
        voice.process_planar(missing, 3, 2, &note, 1) ||
        voice.process_planar(channels, 3, 1, &note, 1) ||
        left[0] != 99 || left[1] != 99 || left[2] != 99 || right[0] != 99 ||
        !voice.process_planar(nullptr, 0, 2) ||
        !voice.process_planar(channels, 3, 2, &note, 1) ||
        !voice.process(middle.data(), 3, &release, 1)) return false;
    for (std::size_t i = 0; i < 3; ++i) {
        if (left[i] != expected[2 * i] || right[i] != expected[2 * i + 1] ||
            middle[2 * i] != expected[6 + 2 * i] || middle[2 * i + 1] != expected[7 + 2 * i]) return false;
    }
    float* tail[]{left.data() + 6, right.data() + 6};
    return voice.process_planar(tail, 2, 2) && left[6] == expected[12] && right[6] == expected[13] &&
        left[7] == expected[14] && right[7] == expected[15] && left[3] == 99 && right[3] == 99;
}

bool note_gain_keeps_phase_and_starts_release_from_the_new_level() {
    SineVoice whole, split;
    if (!whole.prepare({48000, 8, 1}, {4, 4}) || !split.prepare({48000, 4, 1}, {4, 4})) return false;
    constexpr SineVoiceEvent events[]{
        {0, on, 7, 12000, 1}, {1, gain, 7, 0, .25f}, {3, gain, 99, 0, 0},
        {4, off, 7}, {5, gain, 7, 0, 1},
    };
    constexpr SineVoiceEvent tail[]{{0, off, 7}, {1, gain, 7, 0, 1}};
    constexpr SineVoiceEvent invalid[]{tail[0], {1, gain, 7, 12000, 1}};
    std::array<float, 8> continuous{}, blocks{};
    if (!whole.process(continuous.data(), 8, events, std::size(events)) ||
        !split.process(blocks.data(), 4, events, 3) ||
        split.process(blocks.data() + 4, 4, invalid, std::size(invalid)) || blocks[5] != 0 ||
        !split.process(blocks.data() + 4, 4, tail, std::size(tail))) return false;
    return continuous == blocks && close(continuous[1], .25f) && close(continuous[3], -.25f) &&
        close(continuous[5], .125f) && close(continuous[7], 0);
}

bool frequency_change_preserves_phase_and_the_attack_ramp() {
    SineVoice whole, split;
    if (!whole.prepare({48000, 8, 1}, {4, 4}) || !split.prepare({48000, 8, 1}, {4, 4})) return false;
    constexpr SineVoiceEvent events[]{
        {0, on, 7, 12000, 1}, {1, frequency, 7, 6000, 0}, {2, frequency, 99, 12000, 0},
        {4, off, 7}, {5, frequency, 7, 16000, 0},
    };
    constexpr SineVoiceEvent tail[]{
        {0, frequency, 7, 6000, 0}, {1, frequency, 99, 12000, 0}, {3, off, 7}, {4, frequency, 7, 16000, 0},
    };
    constexpr SineVoiceEvent invalid[]{{0, off, 7}, {1, frequency, 7, 24000, 0}};
    constexpr SineVoiceEvent invalid_gain{0, frequency, 7, 6000, .25f};
    std::array<float, 8> continuous{}, blocks{};
    blocks.fill(99);
    if (!whole.process(continuous.data(), 8, events, std::size(events)) ||
        !split.process(blocks.data(), 1, events, 1) ||
        split.process(blocks.data() + 1, 7, invalid, std::size(invalid)) ||
        split.process(blocks.data() + 1, 7, &invalid_gain, 1) || blocks[1] != 99 || blocks[7] != 99 ||
        !split.process(blocks.data() + 1, 7, tail, std::size(tail))) return false;
    return continuous == blocks && close(continuous[1], .5f) && close(continuous[2], .5303301f) &&
        close(continuous[3], 0) && close(continuous[5], -.5f) && close(continuous[6], -.1767767f);
}

}  // namespace

int main() {
    return envelope_and_layout() && retrigger_keeps_audible_phase() && bad_call_keeps_audio_and_state() &&
        choke_ends_only_the_matching_release() && planar_shares_the_interleaved_clock() &&
        note_gain_keeps_phase_and_starts_release_from_the_new_level() &&
        frequency_change_preserves_phase_and_the_attack_ramp() ? 0 : 1;
}
