// SPDX-License-Identifier: MIT
#pragma once

#include "note_events.hpp"
#include <pluginterfaces/vst/ivstaudioprocessor.h>

#include <atomic>
#include <cstdlib>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <limits>
#include <locale>
#include <string>

namespace portable_dsp_vst3 {

// The optional fixture copies events into bounded storage and writes on deactivation.
class NoteTrace {
public:
    explicit NoteTrace(const char* prefix = "notes-") noexcept : prefix_(prefix) {}

    void begin(double rate) noexcept {
        directory_.clear();
        try {
            if (const auto* directory = std::getenv("OSTF_VST3_NOTE_TRACE_DIR")) directory_ = directory;
        } catch (...) {
            // A missing trace cannot prevent activation.
        }
        rate_ = rate;
        frame_ = omitted_ = used_ = 0;
    }

    void observe(const Steinberg::Vst::ProcessData& block, const Steinberg::Vst::Event* events,
                 std::size_t count, NoteResult result) noexcept {
        if (directory_.empty()) return;
        using Steinberg::Vst::Event;
        for (std::size_t index = 0; index < count; ++index) {
            if (used_ == rows_.size()) {
                omitted_ += count - index;
                break;
            }
            const auto& event = events[index];
            auto& row = rows_[used_++];
            row = {};
            row.block_frame = frame_;
            row.offset = event.sampleOffset;
            row.type = event.type;
            row.bus = event.busIndex;
            row.mode = block.processMode;
            row.error = result.error;
            row.error_index = result.event_index;
            if (block.processContext) {
                row.has_context = true;
                row.project_frame = block.processContext->projectTimeSamples;
            }
            if (event.type == Event::kNoteOnEvent) {
                row.address(event.noteOn);
                row.value = event.noteOn.velocity;
            } else if (event.type == Event::kNoteOffEvent) {
                row.address(event.noteOff);
                row.value = event.noteOff.velocity;
            } else if (event.type == Event::kPolyPressureEvent) {
                row.address(event.polyPressure);
                row.value = event.polyPressure.pressure;
            } else if (event.type == Event::kNoteExpressionValueEvent) {
                row.note_id = event.noteExpressionValue.noteId;
                row.expression = event.noteExpressionValue.typeId;
                row.value = event.noteExpressionValue.value;
            }
        }
        frame_ += static_cast<std::uint64_t>(block.numSamples);
    }

    void finish() noexcept {
        if (directory_.empty() || (!used_ && !omitted_)) return;
        try {
            const auto id = next_id_.fetch_add(1, std::memory_order_relaxed);
            std::ofstream output(std::filesystem::path(directory_) / (prefix_ + std::to_string(id) + ".json"));
            output.imbue(std::locale::classic());
            output << std::setprecision(std::numeric_limits<double>::max_digits10)
                   << "{\"sampleRate\":" << rate_ << ",\"omitted\":" << omitted_ << ",\"events\":[";
            for (std::size_t index = 0; index < used_; ++index) {
                const auto& row = rows_[index];
                if (index) output << ',';
                output << "\n{\"blockFrame\":" << row.block_frame << ",\"offset\":" << row.offset
                       << ",\"type\":" << row.type << ",\"bus\":" << row.bus << ",\"channel\":" << row.channel
                       << ",\"key\":" << row.key << ",\"noteId\":" << row.note_id
                       << ",\"expressionTypeId\":" << row.expression << ",\"processMode\":" << row.mode
                       << ",\"blockError\":" << static_cast<int>(row.error)
                       << ",\"errorIndex\":" << row.error_index << ",\"projectBlockFrame\":";
                if (row.has_context) output << row.project_frame;
                else output << "null";
                output << ",\"value\":";
                if (std::isfinite(row.value)) output << row.value;
                else output << "null";
                output << '}';
            }
            output << "\n]}\n";
        } catch (...) {
            // The caller validates any missing or incomplete recording.
        }
        directory_.clear();
    }

private:
    struct Row {
        std::uint64_t block_frame{};
        std::int64_t project_frame{};
        std::int64_t expression{-1};
        std::int32_t offset{}, type{}, bus{}, mode{};
        std::int32_t channel{-1}, key{-1}, note_id{-1};
        NoteError error{};
        std::size_t error_index{};
        double value{};
        bool has_context{};

        template <typename Event>
        void address(const Event& event) noexcept {
            note_id = event.noteId;
            channel = event.channel;
            key = event.pitch;
        }
    };
    inline static std::atomic<unsigned> next_id_{};
    std::array<Row, 2048> rows_{};
    const char* prefix_;
    std::string directory_;
    double rate_{};
    std::uint64_t frame_{}, omitted_{};
    std::size_t used_{};
};
} // namespace portable_dsp_vst3
