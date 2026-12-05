// SPDX-License-Identifier: MIT
#include <portable_dsp/sine_voice_pool.hpp>

#include "audio_block.hpp"

#include <algorithm>
#include <limits>

namespace portable_dsp {

bool SineVoicePool::prepare(ProcessSpec spec, SineVoicePoolSettings settings) {
    SineVoice initial;
    if (!initial.prepare(spec, settings.envelope)) return false;

    constexpr auto voice_bytes = sizeof(SineVoice) + 2 * sizeof(Binding);
    const auto budget = std::min(settings.max_storage_bytes,
                                 static_cast<std::size_t>(std::numeric_limits<std::ptrdiff_t>::max()));
    if (settings.max_voices == 0 || settings.max_voices > budget / voice_bytes ||
        settings.max_events_per_block > (budget - settings.max_voices * voice_bytes) / sizeof(std::size_t)) {
        return false;
    }
    std::vector<SineVoice> voices(settings.max_voices, initial);
    std::vector<Binding> bindings(settings.max_voices);
    std::vector<Binding> staged(settings.max_voices);
    std::vector<std::size_t> event_voices(settings.max_events_per_block);
    voices_.swap(voices);
    bindings_.swap(bindings);
    staged_.swap(staged);
    event_voices_.swap(event_voices);
    spec_ = spec;
    release_frames_ = settings.envelope.release_frames;
    return true;
}

void SineVoicePool::reset() noexcept {
    for (auto& voice : voices_) voice.reset();
    std::fill(bindings_.begin(), bindings_.end(), Binding{});
}

bool SineVoicePool::route(std::size_t frames, const SineVoiceEvent* events, std::size_t count) noexcept {
    if (voices_.empty() || count > event_voices_.size() || !voices_.front().valid_block(frames, events, count)) {
        return false;
    }
    std::copy(bindings_.begin(), bindings_.end(), staged_.begin());
    const auto none = voices_.size();
    for (std::size_t i = 0; i < count; ++i) {
        const auto& event = events[i];
        auto voice = none;
        auto free = none;
        for (std::size_t j = 0; j < staged_.size(); ++j) {
            const auto& binding = staged_[j];
            if (!binding.occupied(event.frame_offset)) {
                if (free == none) free = j;
            } else if (binding.note_id == event.note_id) {
                voice = j;
                break;
            }
        }
        if (event.kind == SineVoiceEventKind::note_on) {
            if (voice == none) voice = free;
            if (voice == none) return false;
            staged_[voice] = {event.note_id, Phase::held, 0};
        } else if (voice != none && staged_[voice].phase == Phase::held) {
            staged_[voice] = {event.note_id, Phase::release, event.frame_offset + release_frames_};
        } else {
            voice = none;
        }
        event_voices_[i] = voice;
    }
    for (auto& binding : staged_) {
        if (binding.phase != Phase::release) continue;
        if (binding.release_end <= frames) {
            binding = {};
        } else {
            binding.release_end -= frames;
        }
    }
    return true;
}

template <typename Block>
void SineVoicePool::render(Block block, std::size_t frames, const SineVoiceEvent* events, std::size_t count) noexcept {
    std::size_t next_event = 0;
    for (std::size_t frame = 0; frame < frames; ++frame) {
        while (next_event < count && events[next_event].frame_offset == frame) {
            const auto voice = event_voices_[next_event];
            if (voice < voices_.size()) voices_[voice].apply_event(events[next_event]);
            ++next_event;
        }
        float sum = 0;
        for (auto& voice : voices_) sum += voice.next_sample();
        for (std::size_t channel = 0; channel < spec_.channels; ++channel) block.sample(frame, channel) = sum;
    }
    bindings_.swap(staged_);
}

bool SineVoicePool::process(float* output, std::size_t frames, const SineVoiceEvent* events,
                            std::size_t event_count) noexcept {
    if ((!output && frames != 0) || !route(frames, events, event_count)) return false;
    render(detail::InterleavedBlock{output, spec_.channels}, frames, events, event_count);
    return true;
}

bool SineVoicePool::process_planar(float* const* outputs, std::size_t frames, std::size_t channels,
                                   const SineVoiceEvent* events, std::size_t event_count) noexcept {
    const detail::PlanarBlock block{outputs, outputs, channels};
    if (channels != spec_.channels || !route(frames, events, event_count) || !block.valid_routes(frames)) return false;
    render(block, frames, events, event_count);
    return true;
}

}  // namespace portable_dsp
