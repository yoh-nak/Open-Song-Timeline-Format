// SPDX-License-Identifier: MIT
#include <portable_dsp/sine_voice.hpp>
#include <portable_dsp/sine_voice_pool.hpp>

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>

namespace {

constexpr double rate = 48000;
constexpr std::size_t channels = 2;
constexpr std::size_t frames = 128;
constexpr std::size_t attack = 8;
constexpr std::size_t release = 16;
constexpr float voice_level = .25f;
using Mix = std::array<float, frames * channels>;
using portable_dsp::SineVoiceEvent;
using portable_dsp::SineVoiceEventKind;

struct Note {
    uint32_t id;
    int midi_key;
    std::size_t on;
    std::size_t off;

    double frequency() const { return 440.0 * std::exp2((midi_key - 69.0) / 12.0); }
};

constexpr std::array<Note, 3> chord{{
    {1, 60, 0, 64},
    {2, 64, 8, 40},
    {3, 67, 16, 88},
}};

bool render(std::size_t block_frames, Mix& mix) {
    std::array<portable_dsp::SineVoice, chord.size()> voices;
    std::array<double, chord.size()> frequencies{};
    for (std::size_t index = 0; index < voices.size(); ++index) {
        frequencies[index] = chord[index].frequency();
        if (!voices[index].prepare({rate, block_frames, channels}, {attack, release})) return false;
    }
    mix.fill(0);
    Mix scratch{};
    for (std::size_t start = 0; start < frames; start += block_frames) {
        const auto length = std::min(block_frames, frames - start);
        for (std::size_t index = 0; index < voices.size(); ++index) {
            const auto& note = chord[index];
            std::array<SineVoiceEvent, 2> events{};
            std::size_t count = 0;
            if (start <= note.on && note.on < start + length) {
                events[count++] = {note.on - start, SineVoiceEventKind::note_on, note.id, frequencies[index], voice_level};
            }
            if (start <= note.off && note.off < start + length) {
                events[count++] = {note.off - start, SineVoiceEventKind::note_off, note.id};
            }
            if (!voices[index].process(scratch.data(), length, events.data(), count)) return false;
            for (std::size_t sample = 0; sample < length * channels; ++sample) {
                mix[start * channels + sample] += scratch[sample];
            }
        }
    }
    return true;
}

bool check_mix(const Mix& mix) {
    constexpr double tau = 6.2831853071795864769;
    for (std::size_t frame = 0; frame < frames; ++frame) {
        double expected = 0;
        for (const auto& note : chord) {
            if (frame < note.on || frame >= note.off + release) continue;
            const double envelope = frame < note.off
                ? std::min(1.0, static_cast<double>(frame - note.on + 1) / attack)
                : static_cast<double>(note.off + release - frame - 1) / release;
            expected += voice_level * envelope * std::sin(tau * note.frequency() * (frame - note.on) / rate);
        }
        if (std::abs(mix[frame * channels] - expected) > 1e-6 ||
            mix[frame * channels] != mix[frame * channels + 1]) return false;
    }
    return true;
}

bool render_pool(std::size_t block_frames, Mix& mix) {
    portable_dsp::SineVoicePool pool;
    if (!pool.prepare({rate, block_frames, channels}, {{attack, release}, chord.size(), chord.size() * 2, 4096})) {
        return false;
    }
    std::array<SineVoiceEvent, chord.size() * 2> events{};
    for (std::size_t i = 0; i < chord.size(); ++i) {
        const auto& note = chord[i];
        events[2 * i] = {note.on, SineVoiceEventKind::note_on, note.id, note.frequency(), voice_level};
        events[2 * i + 1] = {note.off, SineVoiceEventKind::note_off, note.id};
    }
    std::stable_sort(events.begin(), events.end(), [](const auto& left, const auto& right) {
        return left.frame_offset < right.frame_offset;
    });
    std::array<SineVoiceEvent, events.size()> block_events{};
    std::size_t next_event = 0;
    for (std::size_t start = 0; start < frames; start += block_frames) {
        const auto length = std::min(block_frames, frames - start);
        std::size_t count = 0;
        // An event on the end boundary belongs to the next block at offset zero.
        while (next_event < events.size() && events[next_event].frame_offset < start + length) {
            auto event = events[next_event++];
            event.frame_offset -= start;
            block_events[count++] = event;
        }
        if (!pool.process(mix.data() + start * channels, length, block_events.data(), count)) return false;
    }
    return true;
}

}  // namespace

int main() {
    Mix single{};
    Mix partitioned{};
    Mix pooled{};
    if (!render(frames, single) || !render(17, partitioned) || !render_pool(frames, pooled) ||
        single != partitioned || single != pooled || !check_mix(single)) return 1;
    for (const auto block_frames : {8u, 17u}) {
        if (!render_pool(block_frames, pooled) || single != pooled) return 1;
    }
    for (const auto frame : {24, 56, 80, 104}) {
        std::printf("%d  %.6f  %.6f\n", frame, single[frame * channels], single[frame * channels + 1]);
    }
    return 0;
}
