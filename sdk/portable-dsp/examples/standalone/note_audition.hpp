// SPDX-License-Identifier: MIT
#pragma once
#include <portable_dsp/sine_voice_pool.hpp>

#include <array>
#include <vector>

namespace note_audition {

using portable_dsp::SineVoiceEvent;
using portable_dsp::SineVoiceEventKind;
using portable_dsp::SineVoicePool;

constexpr int sample_rate = 48000;
constexpr std::size_t frames = 2112;
constexpr std::size_t max_packets = 64;
// Boundaries include the exact stop and reuse frame (1024).
constexpr std::array<std::size_t, 5> rotation_endpoints{511, 768, 1024, 1693, frames};

template <std::size_t frame_count, std::size_t blocks>
bool render(const std::vector<SineVoiceEvent>& events, std::array<float, frame_count>& output,
            const std::array<std::size_t, blocks>& endpoints) {
    SineVoicePool pool;
    if (!pool.prepare({sample_rate, frame_count, 1}, {{0, 0}, 2, max_packets, 16384}) ||
        !pool.process(output.data(), frame_count, events.data(), events.size())) return false;
    pool.reset();
    std::array<SineVoiceEvent, max_packets> local{};
    std::array<float, frame_count> split{};
    std::size_t offset = 0;
    std::size_t next = 0;
    for (const auto until : endpoints) {
        std::size_t count = 0;
        while (next < events.size() && events[next].frame_offset < until) {
            local[count] = events[next++];
            local[count++].frame_offset -= offset;
        }
        if (!pool.process(split.data() + offset, until - offset, local.data(), count)) return false;
        offset = until;
    }
    if (offset != frame_count || output != split) return false;

    pool.reset();
    // Deliberately interrupt playback with at least one active note.
    std::array<float, 32> reset_probe{};
    if (!pool.process(reset_probe.data(), reset_probe.size(), events.data(), 1)) return false;
    pool.reset();
    if (!pool.process(reset_probe.data(), reset_probe.size(), nullptr, 0)) return false;
    for (const auto sample : reset_probe) if (sample != 0.0f) return false;
    return true;
}

inline bool render(const std::vector<SineVoiceEvent>& events, std::array<float, frames>& output) {
    return render(events, output, rotation_endpoints);
}

}  // namespace note_audition
