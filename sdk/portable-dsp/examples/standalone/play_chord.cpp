// SPDX-License-Identifier: MIT
#include <portable_dsp/sine_voice.hpp>
#include <portable_dsp/sine_voice_pool.hpp>
#include "wave_output.hpp"

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <filesystem>
#include <vector>

namespace {

constexpr double rate = 48000;
constexpr std::size_t channels = 2;
constexpr std::size_t frames = 128;
constexpr std::size_t attack = 8;
constexpr std::size_t release = 16;
constexpr float voice_level = .25f;
constexpr std::size_t gain_frame = 8192;
constexpr std::size_t retune_frame = 8224;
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

bool render_pool(std::size_t block_frames, float* mix, std::size_t stretch = 1, bool expression = false) {
    constexpr auto note_events = chord.size() * 2;
    std::array<SineVoiceEvent, note_events + 2> events{};
    const auto event_count = expression ? events.size() : note_events;
    portable_dsp::SineVoicePool pool;
    if (!pool.prepare({rate, block_frames, channels},
                      {{attack * stretch, release * stretch}, chord.size(), event_count, 4096})) {
        return false;
    }
    for (std::size_t i = 0; i < chord.size(); ++i) {
        const auto& note = chord[i];
        events[2 * i] = {note.on * stretch, SineVoiceEventKind::note_on, note.id, note.frequency(), voice_level};
        events[2 * i + 1] = {note.off * stretch, SineVoiceEventKind::note_off, note.id};
    }
    if (expression) {
        const auto& middle = chord[1];
        const auto higher = Note{middle.id, middle.midi_key + 1, middle.on, middle.off};
        events[note_events] = {gain_frame, SineVoiceEventKind::note_gain, middle.id, 0, voice_level / 2};
        events[note_events + 1] = {retune_frame, SineVoiceEventKind::note_frequency, middle.id, higher.frequency()};
    }
    std::stable_sort(events.begin(), events.begin() + event_count, [](const auto& left, const auto& right) {
        return left.frame_offset < right.frame_offset;
    });
    std::array<SineVoiceEvent, events.size()> block_events{};
    std::size_t next_event = 0;
    const auto total_frames = frames * stretch;
    for (std::size_t start = 0; start < total_frames; start += block_frames) {
        const auto length = std::min(block_frames, total_frames - start);
        std::size_t count = 0;
        // An event on the end boundary belongs to the next block at offset zero.
        while (next_event < event_count && events[next_event].frame_offset < start + length) {
            auto event = events[next_event++];
            event.frame_offset -= start;
            block_events[count++] = event;
        }
        if (!pool.process(mix + start * channels, length, block_events.data(), count)) return false;
    }
    return true;
}

int write_chord(const std::filesystem::path& path, unsigned sample_bits, bool expression) {
    // Keep the test fixture short, but lengthen its note gates and envelope for listening.
    constexpr std::size_t stretch = 384;
    const auto sample_bytes = sample_bits / 8;
    const auto scale = 1L << (sample_bits - 1);
    std::vector<float> mix(frames * stretch * channels);
    if (!render_pool(256, mix.data(), stretch, expression)) {
        std::fputs("Portable DSP could not render the chord.\n", stderr);
        return 1;
    }
    std::vector<wave_output::Byte> pcm(mix.size() * sample_bytes);
    for (std::size_t i = 0; i < mix.size(); ++i) {
        const auto sample = std::clamp(std::lround(static_cast<double>(mix[i]) * scale), -scale, scale - 1);
        wave_output::write_le(pcm.data() + i * sample_bytes, sample_bytes, static_cast<std::uint32_t>(sample));
    }
    try {
        wave_output::write_new_wave(path, [&](std::FILE* output) {
            wave_output::write_wave_header(output, channels, static_cast<std::uint32_t>(rate), sample_bytes,
                                           static_cast<std::uint32_t>(pcm.size()));
            wave_output::write_exact(output, pcm.data(), pcm.size());
            return pcm.size();
        });
    } catch (const wave_output::WaveError& error) {
        std::fprintf(stderr, "%s\n", error.message);
        return 1;
    }
    return 0;
}

}  // namespace

#ifdef _WIN32
int wmain(int argc, wchar_t** argv) {
#else
int main(int argc, char** argv) {
#endif
    const bool expression = argc > 1 && std::filesystem::path(argv[1]) == "--expression";
    const auto output = expression ? 2 : 1;
    const auto remaining = argc - output;
    if ((remaining == 2 || remaining == 4) && std::filesystem::path(argv[output]) == "--output") {
        if (remaining == 2) return write_chord(argv[output + 1], 16, expression);
        if (std::filesystem::path(argv[output + 2]) == "--sample-bits") {
            const std::filesystem::path bits(argv[output + 3]);
            if (bits == "16") return write_chord(argv[output + 1], 16, expression);
            if (bits == "24") return write_chord(argv[output + 1], 24, expression);
        }
    }
    if (argc != 1) {
        std::fputs("Usage: portable_dsp_chord [[--expression] --output NEW.wav [--sample-bits 16|24]]\n", stderr);
        return 1;
    }
    Mix single{};
    Mix partitioned{};
    Mix pooled{};
    if (!render(frames, single) || !render(17, partitioned) || !render_pool(frames, pooled.data()) ||
        single != partitioned || single != pooled || !check_mix(single)) return 1;
    for (const auto block_frames : {8u, 17u}) {
        if (!render_pool(block_frames, pooled.data()) || single != pooled) return 1;
    }
    for (const auto frame : {24, 56, 80, 104}) {
        std::printf("%d  %.6f  %.6f\n", frame, single[frame * channels], single[frame * channels + 1]);
    }
    return 0;
}
