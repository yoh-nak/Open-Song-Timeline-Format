// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/gain.hpp>
#include <portable_dsp/process_spec.hpp>

namespace portable_dsp {

struct SineVoiceSettings {
    std::size_t attack_frames{};
    std::size_t release_frames{};
};

enum class SineVoiceEventKind { note_on, note_off, note_choke, note_gain, note_frequency };

struct SineVoiceEvent {
    std::size_t frame_offset;
    SineVoiceEventKind kind;
    std::uint32_t note_id;
    double frequency_hz{};
    float linear_gain{};
};

// A monophonic instrument primitive that owns its phase, gate and envelope.
// Serialize calls on each instance. The caller owns routing and event timing.
class SineVoice final {
public:
    // Each ramp is bounded to 16777216 frames, including immediate changes
    // at zero. A rejected preparation leaves the previous stream intact.
    bool prepare(ProcessSpec spec, SineVoiceSettings settings = {}) noexcept;
    void reset() noexcept;

    // Overwrites interleaved Float32 output with the same sample on all channels.
    // Events are ordered by frame offset in [0, frames); equal offsets execute
    // in supplied order. A note-on requires a frequency between 0 and Nyquist
    // (exclusive) and gain in [0, 1]. Note-off and note-choke use zero frequency and gain.
    // Only a matching note-off releases the current note. If a new note starts
    // while audible, it retunes continuously from the current phase and gain.
    // A matching note-choke immediately clears the voice, including its release.
    // A matching note-gain sets the held amplitude in [0, 1] at its frame.
    // It uses zero frequency, preserves phase and ends any current attack ramp.
    // A matching note-frequency changes the held oscillator's frequency without
    // changing its phase or envelope. Use a frequency in (0, Nyquist) and zero gain.
    // Gain and frequency events during release or for a different note have no effect.
    // Audio and event storage must not overlap. Rejection leaves the complete
    // buffer and voice state intact. Processing performs no allocation.
    bool process(float* output, std::size_t frames, const SineVoiceEvent* events = nullptr,
                 std::size_t event_count = 0) noexcept;

    // Same event clock and voice state with one output buffer per channel.
    // Nonempty blocks require disjoint buffers. Empty blocks permit null output.
    bool process_planar(float* const* outputs, std::size_t frames, std::size_t channels,
                        const SineVoiceEvent* events = nullptr, std::size_t event_count = 0) noexcept;

private:
    friend class SineVoicePool;
    bool valid_block(std::size_t frames, const SineVoiceEvent* events, std::size_t event_count) const noexcept;
    bool valid_event(const SineVoiceEvent& event) const noexcept;
    void apply_event(const SineVoiceEvent& event) noexcept;
    float next_sample() noexcept;
    template <typename Block>
    void render(Block block, std::size_t frames, const SineVoiceEvent* events, std::size_t event_count) noexcept;

    ProcessSpec spec_{};
    SineVoiceSettings settings_{};
    GainSmoother envelope_;
    double phase_{};
    double increment_{};
    std::uint32_t note_id_{};
    bool gate_{};
};

}  // namespace portable_dsp
