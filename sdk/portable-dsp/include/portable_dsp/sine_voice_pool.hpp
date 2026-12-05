// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/sine_voice.hpp>

#include <vector>

namespace portable_dsp {

enum class SineVoiceLimitBehavior { reject_block, drop_note_on };

struct SineVoicePoolSettings {
    SineVoiceSettings envelope;
    std::size_t max_voices;
    std::size_t max_events_per_block;
    std::size_t max_storage_bytes;
    SineVoiceLimitBehavior on_voice_limit{SineVoiceLimitBehavior::reject_block};
};

// Fixed-capacity polyphonic sine instrument. Callers serialize operations.
class SineVoicePool final {
public:
    SineVoicePool() = default;
    SineVoicePool(const SineVoicePool&) = delete;
    SineVoicePool& operator=(const SineVoicePool&) = delete;

    // Allocate voices, note bindings and event routing off the audio thread.
    // The budget covers element storage. Invalid sizes return false; allocation
    // failure propagates. Both failures preserve the previous preparation.
    bool prepare(ProcessSpec spec, SineVoicePoolSettings settings);
    void reset() noexcept;

    // The first free voice receives a new ID. Retriggering an occupied ID uses
    // its same voice and a matching note-off starts its release. A release
    // reserves the voice for its full duration unless a matching note-choke
    // clears it immediately. Unknown note-offs and note-chokes are ignored.
    // Output is the Float32 sum of all voices on each channel, which may exceed
    // unity. Invalid events always reject the block before writing or advancing
    // any voice. At capacity, choose rejection or drop only new note-ons.
    // Neither choice replaces currently sounding voices.
    // SineVoice's event order and disjoint-storage rules also apply here.
    bool process(float* output, std::size_t frames, const SineVoiceEvent* events = nullptr,
                 std::size_t event_count = 0) noexcept;
    bool process_planar(float* const* outputs, std::size_t frames, std::size_t channels,
                        const SineVoiceEvent* events = nullptr, std::size_t event_count = 0) noexcept;

    // Counts dropped note-ons in the last accepted block. Reset clears it.
    std::size_t dropped_note_ons() const noexcept { return dropped_note_ons_; }

private:
    enum class Phase { idle, held, release };
    struct Binding {
        std::uint32_t note_id{};
        Phase phase{Phase::idle};
        std::size_t release_end{};

        bool occupied(std::size_t frame) const noexcept {
            return phase == Phase::held || (phase == Phase::release && frame < release_end);
        }
    };

    bool route(std::size_t frames, const SineVoiceEvent* events, std::size_t count, std::size_t& dropped) noexcept;
    template <typename Block>
    void render(Block block, std::size_t frames, const SineVoiceEvent* events, std::size_t count) noexcept;

    ProcessSpec spec_{};
    std::size_t release_frames_{};
    SineVoiceLimitBehavior on_voice_limit_{SineVoiceLimitBehavior::reject_block};
    std::size_t dropped_note_ons_{};
    std::vector<SineVoice> voices_;
    std::vector<Binding> bindings_;
    std::vector<Binding> staged_;
    std::vector<std::size_t> event_voices_;
};

}  // namespace portable_dsp
