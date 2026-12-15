// SPDX-License-Identifier: MIT
#pragma once

#include <pluginterfaces/vst/ivstevents.h>
#include <portable_dsp/sine_voice_pool.hpp>

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>

namespace portable_dsp_vst3 {

constexpr double tuning_semitones(double normalized) noexcept {
    return 240 * (normalized - .5);
}

enum class NoteError { none, invalid_frame, invalid_address, missing_note_id, duplicate_note_id,
                       unknown_note_id, invalid_value, unsupported_event, event_limit, voice_limit, render_rejected,
                       ambiguous_note_address };

struct NoteResult {
    NoteError error{};
    std::size_t event_index{};
    explicit operator bool() const noexcept { return error == NoteError::none; }
};

// One event bus, Float32 stereo, standard Volume and Tuning, and a fixture-specific pressure response.
class Instrument {
public:
    bool prepare(double rate, std::size_t max_frames, bool address_fallback = false) {
        if (!std::isfinite(rate) || rate < 1 || rate > 768000) return false;
        const auto attack = static_cast<std::size_t>(std::ceil(rate / 1000));
        const auto release = static_cast<std::size_t>(std::ceil(rate / 100));
        if (!pool_.prepare({rate, max_frames, 2}, {{attack, release}, voice_limit, event_limit, 65536})) return false;
        nyquist_ = rate / 2;
        release_ = release;
        address_fallback_ = address_fallback;
        reset();
        return true;
    }

    void reset() noexcept {
        pool_.reset();
        notes_ = {};
    }

    NoteResult process(float* const* channels, std::size_t frames,
                       const Steinberg::Vst::Event* input, std::size_t count) noexcept {
        using Event = Steinberg::Vst::Event;
        using Kind = portable_dsp::SineVoiceEventKind;
        if (count > event_limit || (count && !input)) return {NoteError::event_limit};
        auto staged = notes_;
        const auto retire = [&](std::size_t frame) {
            for (auto& note : staged)
                if (note.release_end && note.release_end <= frame) note = {};
        };
        std::size_t previous = 0;
        for (std::size_t index = 0; index < count; ++index) {
            const auto& event = input[index];
            if (event.sampleOffset < 0) return {NoteError::invalid_frame, index};
            const auto frame = static_cast<std::size_t>(event.sampleOffset);
            if (frame < previous || frame >= frames) return {NoteError::invalid_frame, index};
            if (event.busIndex != 0) return {NoteError::invalid_address, index};
            previous = frame;
            retire(frame);
            const auto find = [&](std::uint32_t id) {
                return std::find_if(staged.begin(), staged.end(), [=](const auto& note) { return note.id == id; });
            };
            const auto at_address = [](const Note& note, int channel, int pitch) {
                return note.id != unused && !note.release_end && note.channel == channel && note.pitch == pitch;
            };
            if (event.type == Event::kNoteOnEvent) {
                const auto& note = event.noteOn;
                const bool fallback = address_fallback_ && note.noteId == -1;
                if (note.noteId < 0 && !fallback) return {NoteError::missing_note_id, index};
                if (!fallback && find(static_cast<std::uint32_t>(note.noteId)) != staged.end())
                    return {NoteError::duplicate_note_id, index};
                if (std::any_of(staged.begin(), staged.end(), [&](const auto& existing) {
                        return at_address(existing, note.channel, note.pitch) && (fallback || existing.id >= local_base);
                    })) return {NoteError::ambiguous_note_address, index};
                auto slot = find(unused);
                if (slot == staged.end()) return {NoteError::voice_limit, index};
                if (note.channel < 0 || note.channel >= 16 || note.pitch < 0 || note.pitch > 127)
                    return {NoteError::invalid_address, index};
                const auto frequency = 440.0 * std::exp2((note.pitch - 69 + note.tuning / 100.0) / 12.0);
                if (!(frequency > 0 && frequency < nyquist_) || !(note.velocity > 0 && note.velocity <= 1))
                    return {NoteError::invalid_value, index};
                const auto gain = note.velocity / static_cast<float>(voice_limit);
                const auto id = fallback ? local_base + static_cast<std::uint32_t>(slot - staged.begin())
                                         : static_cast<std::uint32_t>(note.noteId);
                *slot = {id, note.channel, note.pitch, gain, frequency, 0};
                events_[index] = {frame, Kind::note_on, id, frequency, gain};
            } else if (event.type == Event::kNoteOffEvent || event.type == Event::kNoteExpressionValueEvent ||
                       event.type == Event::kPolyPressureEvent) {
                const bool off = event.type == Event::kNoteOffEvent;
                const bool pressure = event.type == Event::kPolyPressureEvent;
                const bool tuning = !off && !pressure &&
                                    event.noteExpressionValue.typeId == Steinberg::Vst::kTuningTypeID;
                if (!off && !pressure && !tuning && event.noteExpressionValue.typeId != Steinberg::Vst::kVolumeTypeID)
                    return {NoteError::unsupported_event, index};
                const auto id = off ? event.noteOff.noteId :
                                pressure ? event.polyPressure.noteId : event.noteExpressionValue.noteId;
                const auto channel = off ? event.noteOff.channel : pressure ? event.polyPressure.channel : -1;
                const auto pitch = off ? event.noteOff.pitch : pressure ? event.polyPressure.pitch : -1;
                auto slot = staged.end();
                if (id < 0) {
                    if (!address_fallback_ || id != -1 || (!off && !pressure))
                        return {NoteError::missing_note_id, index};
                    if (channel < 0 || channel >= 16 || pitch < 0 || pitch > 127)
                        return {NoteError::invalid_address, index};
                    for (auto candidate = staged.begin(); candidate != staged.end(); ++candidate) {
                        if (!at_address(*candidate, channel, pitch)) continue;
                        if (slot != staged.end()) return {NoteError::ambiguous_note_address, index};
                        slot = candidate;
                    }
                } else {
                    slot = find(static_cast<std::uint32_t>(id));
                }
                if (slot == staged.end() || slot->release_end) return {NoteError::unknown_note_id, index};
                if ((off || pressure) && (slot->channel != channel || slot->pitch != pitch))
                    return {NoteError::invalid_address, index};
                if (off) {
                    slot->release_end = frame + release_;
                    events_[index] = {frame, Kind::note_off, slot->id};
                    continue;
                }
                const double value = pressure ? event.polyPressure.pressure : event.noteExpressionValue.value;
                if (!(value >= 0 && value <= 1)) return {NoteError::invalid_value, index};
                if (tuning) {
                    // The normalized range is ±120 semitones around the note-on frequency,
                    // including the note-on cents offset. Successive values replace one another.
                    const auto frequency = slot->base_frequency * std::exp2(tuning_semitones(value) / 12);
                    if (!(frequency > 0 && frequency < nyquist_)) return {NoteError::invalid_value, index};
                    events_[index] = {frame, Kind::note_frequency, slot->id, frequency};
                    continue;
                }
                // This sine instrument uses pressure as linear gain relative to note-on velocity.
                const float gain = slot->gain * static_cast<float>(pressure ? value : 4 * value);
                events_[index] = {frame, Kind::note_gain, slot->id, 0, gain};
            } else {
                return {NoteError::unsupported_event, index};
            }
        }
        if (!pool_.process_planar(channels, frames, 2, events_.data(), count))
            return {NoteError::render_rejected, count};
        retire(frames);
        for (auto& note : staged) if (note.release_end) note.release_end -= frames;
        notes_ = staged;
        return {};
    }

private:
    static constexpr std::size_t voice_limit = 8;
    static constexpr std::size_t event_limit = 128;
    // Native VST3 IDs are signed and nonnegative. Reserve the upper half for local voice IDs.
    static constexpr std::uint32_t local_base = 0x80000000u;
    static constexpr std::uint32_t unused = 0xffffffffu;
    struct Note {
        std::uint32_t id{unused};
        std::int16_t channel{};
        std::int16_t pitch{};
        float gain{};
        double base_frequency{};
        std::size_t release_end{};
    };
    portable_dsp::SineVoicePool pool_;
    std::array<Note, voice_limit> notes_{};
    std::array<portable_dsp::SineVoiceEvent, event_limit> events_{};
    double nyquist_{};
    std::size_t release_{};
    bool address_fallback_{};
};

} // namespace portable_dsp_vst3
