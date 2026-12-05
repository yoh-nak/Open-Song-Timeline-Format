// SPDX-License-Identifier: MIT
#include <portable_dsp/sine_voice.hpp>

#include "audio_block.hpp"

#include <cmath>
#include <limits>

namespace portable_dsp {

namespace {
constexpr double tau = 6.283185307179586476925286766559;
constexpr std::size_t max_ramp_frames = 16777216;
}

bool SineVoice::prepare(ProcessSpec spec, SineVoiceSettings settings) noexcept {
    constexpr auto max_samples = static_cast<std::size_t>(std::numeric_limits<std::ptrdiff_t>::max()) / sizeof(float);
    if (!std::isfinite(spec.sample_rate_hz) || spec.sample_rate_hz <= 0 ||
        spec.channels == 0 || spec.max_block_frames == 0 || spec.max_block_frames > max_samples / spec.channels ||
        settings.attack_frames > max_ramp_frames || settings.release_frames > max_ramp_frames) {
        return false;
    }
    spec_ = spec;
    settings_ = settings;
    reset();
    return true;
}

void SineVoice::reset() noexcept {
    envelope_.reset(0);
    phase_ = 0;
    increment_ = 0;
    note_id_ = 0;
    gate_ = false;
}

bool SineVoice::valid_event(const SineVoiceEvent& event) const noexcept {
    switch (event.kind) {
    case SineVoiceEventKind::note_on:
        return event.frequency_hz > 0 && event.frequency_hz < spec_.sample_rate_hz * 0.5 &&
            event.linear_gain >= 0 && event.linear_gain <= 1;
    case SineVoiceEventKind::note_off:
    case SineVoiceEventKind::note_choke:
        return event.frequency_hz == 0 && event.linear_gain == 0;
    case SineVoiceEventKind::note_gain:
        return event.frequency_hz == 0 && event.linear_gain >= 0 && event.linear_gain <= 1;
    case SineVoiceEventKind::note_frequency:
        return event.frequency_hz > 0 && event.frequency_hz < spec_.sample_rate_hz * 0.5 &&
            event.linear_gain == 0;
    }
    return false;
}

void SineVoice::apply_event(const SineVoiceEvent& event) noexcept {
    if (event.kind == SineVoiceEventKind::note_on) {
        if (!gate_ && envelope_.current_ == 0) phase_ = 0;
        increment_ = (event.frequency_hz / spec_.sample_rate_hz) * tau;
        note_id_ = event.note_id;
        gate_ = true;
        envelope_.start_ramp(event.linear_gain, settings_.attack_frames);
        return;
    }
    if (note_id_ != event.note_id) return;
    if (event.kind == SineVoiceEventKind::note_choke) {
        reset();
        return;
    }
    if (!gate_) return;

    switch (event.kind) {
    case SineVoiceEventKind::note_off:
        gate_ = false;
        envelope_.start_ramp(0, settings_.release_frames);
        break;
    case SineVoiceEventKind::note_gain:
        envelope_.start_ramp(event.linear_gain, 0);
        break;
    case SineVoiceEventKind::note_frequency:
        increment_ = (event.frequency_hz / spec_.sample_rate_hz) * tau;
        break;
    case SineVoiceEventKind::note_on:
    case SineVoiceEventKind::note_choke:
        break;
    }
}

float SineVoice::next_sample() noexcept {
    envelope_.advance(1);
    const float level = envelope_.current_;
    if (!gate_ && level == 0) return 0;
    const auto value = static_cast<float>(std::sin(phase_) * level);
    phase_ += increment_;
    if (phase_ >= tau) phase_ -= tau;
    return value;
}

bool SineVoice::valid_block(std::size_t frames, const SineVoiceEvent* events, std::size_t event_count) const noexcept {
    constexpr auto max_events = static_cast<std::size_t>(std::numeric_limits<std::ptrdiff_t>::max()) / sizeof(SineVoiceEvent);
    if (spec_.channels == 0 || frames > spec_.max_block_frames ||
        (event_count != 0 && (!events || frames == 0)) || event_count > max_events) {
        return false;
    }
    for (std::size_t i = 0; i < event_count; ++i) {
        if (events[i].frame_offset >= frames || (i != 0 && events[i].frame_offset < events[i - 1].frame_offset) ||
            !valid_event(events[i])) {
            return false;
        }
    }
    return true;
}

template <typename Block>
void SineVoice::render(Block block, std::size_t frames, const SineVoiceEvent* events, std::size_t event_count) noexcept {
    std::size_t event_index = 0;
    for (std::size_t frame = 0; frame < frames; ++frame) {
        while (event_index < event_count && events[event_index].frame_offset == frame) {
            apply_event(events[event_index++]);
        }
        const auto value = next_sample();
        for (std::size_t channel = 0; channel < spec_.channels; ++channel) {
            block.sample(frame, channel) = value;
        }
    }
}

bool SineVoice::process(float* output, std::size_t frames, const SineVoiceEvent* events,
                        std::size_t event_count) noexcept {
    if ((!output && frames != 0) || !valid_block(frames, events, event_count)) return false;
    render(detail::InterleavedBlock{output, spec_.channels}, frames, events, event_count);
    return true;
}

bool SineVoice::process_planar(float* const* outputs, std::size_t frames, std::size_t channels,
                               const SineVoiceEvent* events, std::size_t event_count) noexcept {
    const detail::PlanarBlock block{outputs, outputs, channels};
    if (channels != spec_.channels || !valid_block(frames, events, event_count) || !block.valid_routes(frames)) return false;
    render(block, frames, events, event_count);
    return true;
}

}  // namespace portable_dsp
