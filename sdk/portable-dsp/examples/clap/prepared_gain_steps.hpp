// SPDX-License-Identifier: MIT
#pragma once

#include <clap/clap.h>
#include <portable_dsp/gain.hpp>

#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <optional>
#include <sstream>
#include <string>

namespace portable_dsp_clap {

// Test-only handoff from the SDK's saved-lane compiler. The host never passes
// OSTF data to the audio callback, and this prepared plan has no live writer.
class PreparedGainSteps final {
public:
    bool load(double rate) {
        const char* path = std::getenv("OSTF_CLAP_PREPARED_GAIN_STEPS");
        if (!path) return true;
        std::array<char, 4096> bytes{};
        std::ifstream file(path, std::ios::binary);
        if (!file) return false;
        file.read(bytes.data(), bytes.size());
        if (!file.eof() || file.bad()) return false;
        std::istringstream plan(std::string(bytes.data(), static_cast<std::size_t>(file.gcount())));
        std::string format;
        unsigned authored_rate{};
        if (!(plan >> format >> authored_rate >> initial_ >> count_) || format != "OSTF-Gain-Steps-1" ||
            (authored_rate != 44100 && authored_rate != 48000 && authored_rate != 96000) || authored_rate != rate ||
            !valid_gain(initial_) || count_ > positions_.size()) return false;
        for (std::size_t i = 0; i < count_; ++i) {
            if (!(plan >> positions_[i] >> gains_[i]) || positions_[i] >= maximum_project_frame ||
                (i && positions_[i] <= positions_[i - 1]) || !valid_gain(gains_[i])) return false;
        }
        plan >> std::ws;
        if (!plan.eof()) return false;
        rate_ = rate;
        return true;
    }

    bool enabled() const noexcept { return rate_ > 0; }
    void invalidate() noexcept { continuous_ = false; }

    struct Block {
        bool reset{};
        float initial_gain{};
        const portable_dsp::GainRampEvent* events{};
        std::size_t event_count{};
    };

    struct Segment {
        uint32_t offset{};
        std::optional<std::uint64_t> project_frame;
    };

    using Segments = std::array<Segment, 65>;

    bool read_segments(const clap_process_t& process, Segments& segments, std::size_t& count) const noexcept {
        count = 1;
        if (!read_position(process.transport, segments[0].project_frame)) return false;
        const auto* events = process.in_events;
        if (!events) return true;
        if (!events->size || !events->get) return false;
        const auto size = events->size(events);
        if (size > 4096) return false;
        for (uint32_t index = 0; index < size; ++index) {
            const auto* header = events->get(events, index);
            if (!header || header->size < sizeof(clap_event_header_t)) return false;
            if (header->space_id != CLAP_CORE_EVENT_SPACE_ID || header->type != CLAP_EVENT_TRANSPORT) continue;
            if (header->size < sizeof(clap_event_transport_t) || header->time >= process.frames_count ||
                header->time < segments[count - 1].offset) return false;
            Segment segment{header->time, {}};
            if (!read_position(reinterpret_cast<const clap_event_transport_t*>(header), segment.project_frame)) return false;
            // Later updates at the same sample replace the previous position before any audio runs.
            if (header->time == segments[count - 1].offset) {
                segments[count - 1] = segment;
            } else {
                if (count == segments.size()) return false;
                segments[count++] = segment;
            }
        }
        return true;
    }

    void prepare_segment(const Segment& segment, uint32_t frames, Block& block) noexcept {
        if (!segment.project_frame) {
            invalidate();
            return;
        }
        const auto first = *segment.project_frame;
        const auto end = first + frames;
        block.reset = !continuous_ || first != next_frame_;
        block.initial_gain = initial_;
        for (std::size_t i = 0; i < count_; ++i) {
            if (positions_[i] < first) {
                block.initial_gain = gains_[i];
            } else if (positions_[i] < end) {
                outgoing_[block.event_count++] = {static_cast<std::size_t>(positions_[i] - first), gains_[i], 0};
            } else {
                break;
            }
        }
        block.events = outgoing_.data();
        continuous_ = true;
        next_frame_ = end;
    }

private:
    bool read_position(const clap_event_transport_t* time, std::optional<std::uint64_t>& position) const noexcept {
        if (!time || !(time->flags & CLAP_TRANSPORT_IS_PLAYING)) return true;
        if (!(time->flags & CLAP_TRANSPORT_HAS_SECONDS_TIMELINE)) return false;
        const auto exact = static_cast<double>(time->song_pos_seconds) * rate_ / CLAP_SECTIME_FACTOR;
        if (exact < 0 || exact >= maximum_project_frame) return false;
        position = static_cast<std::uint64_t>(std::llround(exact));
        return true;
    }

    static bool valid_gain(float value) noexcept { return std::isfinite(value) && value >= 0 && value <= 1; }
    static constexpr std::uint64_t maximum_project_frame = 10'000'000;
    std::array<std::uint64_t, 64> positions_{};
    std::array<float, 64> gains_{};
    std::array<portable_dsp::GainRampEvent, 64> outgoing_{};
    std::size_t count_{};
    double rate_{};
    float initial_{};
    std::uint64_t next_frame_{};
    bool continuous_{};
};

} // namespace portable_dsp_clap
