// SPDX-License-Identifier: MIT
#pragma once

#include <clap/clap.h>

#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cmath>
#include <cstdlib>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <limits>
#include <locale>
#include <string>
#include <vector>

#ifdef PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY
#include "../common/windows_process_observation.hpp"
#include <new>
#include <optional>
#if !defined(_DEBUG) || !defined(_DLL)
#error Gain callback activity requires the shared MSVC debug CRT.
#endif
#endif

namespace portable_dsp_clap {

// Optional reference fixture. The callback only copies bounded, preallocated data.
class NoteTrace {
public:
    explicit NoteTrace(const char* file_prefix = "notes") noexcept : file_prefix_(file_prefix) {}

    void begin(double rate, uint32_t min_frames = 0, uint32_t max_frames = 0) noexcept {
        directory_.clear();
        try {
            if (const auto* directory = std::getenv("OSTF_CLAP_NOTE_TRACE_DIR")) directory_ = directory;
        } catch (...) {
            // Tracing is optional and must not prevent activation.
        }
        rate_ = rate;
        plugin_dialects_ = 0;
        host_dialects_known_ = false;
        min_frames_ = min_frames;
        max_frames_ = max_frames;
        frame_ = omitted_ = used_ = 0;
        timing_used_ = timing_omitted_ = 0;
        timeline_used_ = timeline_omitted_ = 0;
        reset_used_ = reset_omitted_ = 0;
        transport_used_ = transport_omitted_ = 0;
#ifdef PORTABLE_DSP_CLAP_SIDECHAIN_HANDOFF_FIXTURE
        handoff_used_ = handoff_omitted_ = 0;
#endif
        const auto* loop = std::getenv("OSTF_CLAP_LOOP_TRACE");
        loop_enabled_ = !directory_.empty() && loop && std::strcmp(loop, "1") == 0;
        const auto* timing = std::getenv("OSTF_CLAP_CALLBACK_TIMING");
        timing_enabled_ = !directory_.empty() && timing && std::strcmp(timing, "1") == 0;
#ifdef PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY
        activity_.configure(timing_enabled_);
#endif
        const auto* parameters = std::getenv("OSTF_CLAP_PARAMETER_TRACE");
        parameters_enabled_ = !directory_.empty() && parameters && std::strcmp(parameters, "1") == 0;
        const auto* pcm = std::getenv("OSTF_CLAP_CALLBACK_PCM");
        pcm_.clear();
        pcm_frames_ = 0;
        pcm_enabled_ = !directory_.empty() && pcm && std::strcmp(pcm, "1") == 0;
        if (pcm_enabled_) {
            try {
                pcm_.resize(max_pcm_frames * 2);
            } catch (...) {
                // A failed preallocation leaves the observation incomplete.
            }
        }
    }

    void note_dialects(uint32_t plugin, const clap_host_t* host) noexcept {
        plugin_dialects_ = plugin;
        const auto* ports = host->get_extension ? static_cast<const clap_host_note_ports_t*>(
            host->get_extension(host, CLAP_EXT_NOTE_PORTS)) : nullptr;
        host_dialects_known_ = ports && ports->supported_dialects;
        if (host_dialects_known_) host_dialects_ = ports->supported_dialects(host);
    }

    template<class Process>
    clap_process_status measure(uint32_t frames, const Process& process) noexcept {
        if (!timing_enabled_) return process();
#ifdef PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY
        const bool io_started = activity_.io.begin();
        activity_.heap_begin();
        activity_.begin_span(timing_used_);
#endif
        const auto start = std::chrono::steady_clock::now();
        const auto status = process();
        const auto elapsed = std::chrono::steady_clock::now() - start;
        const auto nanos = std::chrono::duration_cast<std::chrono::nanoseconds>(elapsed).count();
#ifdef PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY
        activity_.end_span(timing_used_);
        activity_.record(timing_used_, io_started);
#endif
        if (timing_used_ < timings_.size()) timings_[timing_used_++] = {frames, nanos, status};
        else ++timing_omitted_;
        return status;
    }

    void observe(const clap_process_t& block, bool record_timeline = false) noexcept {
        if (directory_.empty()) return;
        if (record_timeline) observe_block_transport(block);
        const auto* input = block.in_events;
        if (input && input->size && input->get) {
            const auto* transport = block.transport;
            uint32_t transport_offset = 0;
            const auto total = input->size(input);
            const auto count = std::min(total, uint32_t{4096});
            omitted_ += total - count;
            for (uint32_t i = 0; i < count; ++i) {
                const auto* header = input->get(input, i);
                if (!header || header->space_id != CLAP_CORE_EVENT_SPACE_ID) continue;
                if (header->type == CLAP_EVENT_TRANSPORT && header->size >= sizeof(clap_event_transport_t)) {
                    transport = reinterpret_cast<const clap_event_transport_t*>(header);
                    transport_offset = header->time;
                    continue;
                }
                Row row{frame_ + header->time, block.steady_time, header->time, header->type};
                if (transport) {
                    row.transport_flags = transport->flags;
                    row.transport_offset = transport_offset;
                    if (transport->flags & CLAP_TRANSPORT_HAS_SECONDS_TIMELINE) {
                        row.transport_seconds = transport->song_pos_seconds;
                    }
                }
                if (header->type <= CLAP_EVENT_NOTE_END && header->size >= sizeof(clap_event_note_t)) {
                    const auto& event = *reinterpret_cast<const clap_event_note_t*>(header);
                    row.note_id = event.note_id;
                    row.port = event.port_index;
                    row.channel = event.channel;
                    row.key = event.key;
                    row.value = event.velocity;
                } else if (header->type == CLAP_EVENT_NOTE_EXPRESSION &&
                           header->size >= sizeof(clap_event_note_expression_t)) {
                    const auto& event = *reinterpret_cast<const clap_event_note_expression_t*>(header);
                    row.note_id = event.note_id;
                    row.port = event.port_index;
                    row.channel = event.channel;
                    row.key = event.key;
                    row.expression = event.expression_id;
                    row.value = event.value;
                } else if (parameters_enabled_ && header->type == CLAP_EVENT_PARAM_VALUE &&
                           header->size >= sizeof(clap_event_param_value_t)) {
                    const auto& event = *reinterpret_cast<const clap_event_param_value_t*>(header);
                    row.param_id = event.param_id;
                    row.note_id = event.note_id;
                    row.port = event.port_index;
                    row.channel = event.channel;
                    row.key = event.key;
                    row.value = event.value;
                } else if (header->type == CLAP_EVENT_MIDI && header->size >= sizeof(clap_event_midi_t)) {
                    const auto& event = *reinterpret_cast<const clap_event_midi_t*>(header);
                    row.port = event.port_index;
                    std::copy_n(event.data, row.midi.size(), row.midi.begin());
                } else if (header->type == CLAP_EVENT_MIDI2 && header->size >= sizeof(clap_event_midi2_t)) {
                    const auto& event = *reinterpret_cast<const clap_event_midi2_t*>(header);
                    row.port = event.port_index;
                    std::copy_n(event.data, row.ump.size(), row.ump.begin());
                } else {
                    continue;
                }
                if (used_ < rows_.size()) rows_[used_++] = row;
                else ++omitted_;
            }
        }
        frame_ += block.frames_count;
    }

    void observe_stereo_output(const clap_audio_buffer_t& output, uint32_t frames) noexcept {
        if (pcm_.empty() || frame_ - frames != pcm_frames_) return;
        const auto count = std::min<std::size_t>(frames, max_pcm_frames - pcm_frames_);
        for (std::size_t i = 0; i < count; ++i) {
            pcm_[2 * (pcm_frames_ + i)] = output.data32[0][i];
            pcm_[2 * (pcm_frames_ + i) + 1] = output.data32[1][i];
        }
        pcm_frames_ += count;
    }

    void observe_stereo_block(const clap_process_t& block, bool capture_parameters = false) noexcept {
        if (directory_.empty()) return;
        if (capture_parameters && parameters_enabled_) {
            observe(block, true);
        } else {
            observe_block_transport(block);
            frame_ += block.frames_count;
        }
        observe_stereo_output(block.audio_outputs[0], block.frames_count);
    }

    void observe_reset() noexcept {
        if (directory_.empty()) return;
        if (reset_used_ && resets_[reset_used_ - 1] == frame_) return;
        if (reset_used_ < resets_.size()) resets_[reset_used_++] = frame_;
        else ++reset_omitted_;
    }

#ifdef PORTABLE_DSP_CLAP_SIDECHAIN_HANDOFF_FIXTURE
    void observe_handoff(uint64_t start, uint64_t generation, uint32_t frames, uint32_t retained,
                         unsigned admission, unsigned flags, unsigned clock_kind) noexcept {
        if (!timing_enabled_) return;
        if (handoff_used_ == handoff_.size()) {
            ++handoff_omitted_;
            return;
        }
        handoff_[handoff_used_++] = {start, generation, frames, retained, admission, flags, clock_kind};
    }
#endif

    void finish() noexcept {
#ifdef PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY
        activity_.release_hook();
#endif
        if (directory_.empty() || (!used_ && !omitted_ && !timing_used_ && !pcm_enabled_)) return;
        try {
            const auto id = next_id_.fetch_add(1, std::memory_order_relaxed);
            const auto stem = std::string(file_prefix_) + '-' + std::to_string(id);
            std::ofstream output(std::filesystem::path(directory_) / (stem + ".json"));
            output.imbue(std::locale::classic());
            output << std::setprecision(std::numeric_limits<double>::max_digits10);
            output << "{\"sampleRate\":" << rate_ << ",\"omitted\":" << omitted_;
#ifdef PORTABLE_DSP_CLAP_SIDECHAIN_HANDOFF_FIXTURE
            output << ",\"handoff\":{\"omitted\":" << handoff_omitted_ << ",\"blocks\":[";
            for (std::size_t index = 0; index < handoff_used_; ++index) {
                const auto& row = handoff_[index];
                if (index) output << ',';
                output << '[' << row.start << ',' << row.generation << ',' << row.frames << ',' << row.retained
                       << ',' << row.admission << ',' << row.flags << ',' << row.clock_kind << ']';
            }
            output << "]}";
#endif
            if (plugin_dialects_) {
                output << ",\"noteDialects\":{\"plugin\":" << plugin_dialects_ << ",\"host\":";
                if (host_dialects_known_) output << host_dialects_;
                else output << "null";
                output << '}';
            }
            output << ",\"events\":[";
            for (std::size_t i = 0; i < used_; ++i) {
                const auto& row = rows_[i];
                if (i) output << ',';
                output << "\n{\"frame\":" << row.frame << ",\"steadyTime\":" << row.steady_time
                       << ",\"offset\":" << row.offset << ",\"type\":" << row.type
                       << ",\"transportFlags\":" << row.transport_flags
                       << ",\"transportSecondsQ31\":" << row.transport_seconds
                       << ",\"transportOffset\":" << row.transport_offset
                       << ",\"noteId\":" << row.note_id << ",\"port\":" << row.port
                       << ",\"channel\":" << row.channel << ",\"key\":" << row.key
                       << ",\"expression\":" << row.expression << ",\"value\":";
                if (std::isfinite(row.value)) output << row.value;
                else output << "null";
                if (row.type == CLAP_EVENT_PARAM_VALUE) output << ",\"paramId\":" << row.param_id;
                if (row.type == CLAP_EVENT_MIDI2)
                    output << ",\"ump\":[" << row.ump[0] << ',' << row.ump[1] << ',' << row.ump[2] << ',' << row.ump[3] << ']';
                else
                    output << ",\"midi\":[" << row.midi[0] << ',' << row.midi[1] << ',' << row.midi[2] << ']';
                output << '}';
            }
            output << "\n]";
            if (max_frames_) {
                output << ",\"activationRange\":{\"minFrames\":" << min_frames_
                       << ",\"maxFrames\":" << max_frames_ << '}';
            }
            if (timing_enabled_) {
                output << ",\"callbackTiming\":{\"omitted\":" << timing_omitted_ << ",\"blocks\":[";
                for (std::size_t i = 0; i < timing_used_; ++i) {
                    const auto& row = timings_[i];
                    if (i) output << ',';
                    output << '[' << row.frames << ',' << row.elapsed_ns << ',' << row.status << ']';
                }
                output << "]}";
            }
#ifdef PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY
            activity_.write(output, timing_used_);
#endif
            if (timeline_used_ || timeline_omitted_) {
                output << ",\"playingTimeline\":{\"omitted\":" << timeline_omitted_ << ",\"blocks\":[";
                for (std::size_t i = 0; i < timeline_used_; ++i) {
                    if (i) output << ',';
                    output << '[' << timeline_[i].frame << ',' << timeline_[i].seconds << ']';
                }
                output << "]}";
            }
            if (timeline_used_ || reset_used_ || reset_omitted_) {
                output << ",\"resetTrace\":{\"omitted\":" << reset_omitted_ << ",\"frames\":[";
                for (std::size_t i = 0; i < reset_used_; ++i) {
                    if (i) output << ',';
                    output << resets_[i];
                }
                output << "]}";
            }
            if (loop_enabled_) {
                output << ",\"loopTimeline\":{\"omitted\":" << timeline_omitted_ << ",\"blocks\":[";
                for (std::size_t i = 0; i < timeline_used_; ++i) {
                    const auto& row = timeline_[i];
                    if (i) output << ',';
                    output << '[' << row.frame << ',' << row.flags << ',' << row.loop_start << ',' << row.loop_end << ']';
                }
                output << "]}";
                output << ",\"transportUpdates\":{\"omitted\":" << transport_omitted_ << ",\"events\":[";
                for (std::size_t i = 0; i < transport_used_; ++i) {
                    const auto& row = transports_[i];
                    if (i) output << ',';
                    output << '[' << row.frame << ',' << row.offset << ',' << row.flags << ',' << row.seconds << ']';
                }
                output << "]}";
            }
            if (pcm_enabled_) {
                const auto name = stem + ".f32";
                std::ofstream pcm_file(std::filesystem::path(directory_) / name, std::ios::binary);
                if (pcm_frames_) {
                    pcm_file.write(reinterpret_cast<const char*>(pcm_.data()),
                                   static_cast<std::streamsize>(pcm_frames_ * 2 * sizeof(float)));
                }
                pcm_file.close();
                const uint16_t byte_order_probe = 1;
                const auto* first_byte = reinterpret_cast<const unsigned char*>(&byte_order_probe);
                output << ",\"callbackPcm\":{\"file\":\"" << name
                       << "\",\"encoding\":\"float32-interleaved\",\"byteOrder\":\""
                       << (*first_byte == 1 ? "little" : "big")
                       << "\",\"channels\":2,\"frames\":" << pcm_frames_
                       << ",\"activationFrames\":" << frame_ << ",\"written\":" << (pcm_file ? "true" : "false") << '}';
            }
            output << "}\n";
        } catch (...) {
            // Missing or incomplete evidence is handled by the observer outside the host.
        }
        directory_.clear();
    }

private:
#ifdef PORTABLE_DSP_CLAP_SIDECHAIN_HANDOFF_FIXTURE
    struct HandoffRow {
        uint64_t start, generation;
        uint32_t frames, retained;
        unsigned admission, flags, clock_kind;
    };
    std::array<HandoffRow, 2048> handoff_;
    std::size_t handoff_used_{}, handoff_omitted_{};
#endif
    void observe_block_transport(const clap_process_t& block) noexcept {
        if (const auto* transport = block.transport) {
            constexpr auto required = CLAP_TRANSPORT_HAS_SECONDS_TIMELINE | CLAP_TRANSPORT_IS_PLAYING;
            if ((transport->flags & required) == required) {
                if (timeline_used_ < timeline_.size()) {
                    const bool has_loop = loop_enabled_ && (transport->flags & CLAP_TRANSPORT_IS_LOOP_ACTIVE);
                    timeline_[timeline_used_++] = {frame_, transport->song_pos_seconds, transport->flags,
                                                   has_loop ? transport->loop_start_seconds : 0,
                                                   has_loop ? transport->loop_end_seconds : 0};
                } else {
                    ++timeline_omitted_;
                }
            }
        }
        if (loop_enabled_) observe_transport_events(block);
    }

    void observe_transport_events(const clap_process_t& block) noexcept {
        const auto* events = block.in_events;
        if (!events || !events->size || !events->get) return;
        const auto size = events->size(events);
        const auto count = std::min(size, uint32_t{4096});
        transport_omitted_ += size - count;
        for (uint32_t index = 0; index < count; ++index) {
            const auto* header = events->get(events, index);
            if (!header || header->space_id != CLAP_CORE_EVENT_SPACE_ID || header->type != CLAP_EVENT_TRANSPORT)
                continue;
            if (header->size < sizeof(clap_event_transport_t) || transport_used_ == transports_.size()) {
                ++transport_omitted_;
                continue;
            }
            const auto& event = *reinterpret_cast<const clap_event_transport_t*>(header);
            transports_[transport_used_++] = {frame_, event.song_pos_seconds, header->time, event.flags};
        }
    }

    struct Row {
        uint64_t frame;
        int64_t steady_time;
        uint32_t offset;
        uint16_t type;
        uint32_t transport_flags{};
        int64_t transport_seconds{};
        uint32_t transport_offset{};
        int note_id{-1};
        int port{-1};
        int channel{-1};
        int key{-1};
        int expression{-1};
        clap_id param_id{CLAP_INVALID_ID};
        double value{};
        std::array<unsigned int, 3> midi{};
        std::array<uint32_t, 4> ump{};
    };
    struct Timing {
        uint32_t frames;
        int64_t elapsed_ns;
        clap_process_status status;
    };
#ifdef PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY
    struct CallbackActivity {
        using Heap = portable_dsp_example::HeapObservation;
        using Io = portable_dsp_example::IoObservation;
        inline static std::atomic_flag observing{};
        std::optional<Heap> heap;
        portable_dsp_example::HeapCounts control;
        Io io;
        struct Row {
            portable_dsp_example::HeapCounts heap;
            Io::Counters io;
            LARGE_INTEGER start{};
            LARGE_INTEGER end{};
            DWORD thread{};
        };
        std::array<Row, 2048> rows;
        struct ControlSpan {
            LARGE_INTEGER start{};
            LARGE_INTEGER end{};
            DWORD thread{};
        };
        ControlSpan read_control;
        ControlSpan wait_control;
        LARGE_INTEGER frequency{};
        DWORD process_id{};
        bool span_requested{};
        bool span_valid{};
        bool requested{};
        bool valid{};

        ~CallbackActivity() { release_hook(); }

        void release_hook() noexcept {
            if (!heap) return;
            heap.reset();
            observing.clear();
        }

        void configure(bool timing) noexcept {
            release_hook();
            const auto* library = std::getenv("OSTF_CLAP_CALLBACK_ACTIVITY_MODULE");
            requested = timing && library;
            const auto* span = std::getenv("OSTF_CLAP_CALLBACK_QPC_SPANS");
            span_requested = requested && span && std::strcmp(span, "1") == 0;
            span_valid = false;
            valid = false;
            control = {};
            io = {};
            if (!requested || observing.test_and_set()) return;
            heap.emplace();
            try {
                if (span_requested) {
                    process_id = GetCurrentProcessId();
                    read_control.thread = wait_control.thread = GetCurrentThreadId();
                    span_valid = QueryPerformanceFrequency(&frequency) && frequency.QuadPart > 0 &&
                        QueryPerformanceCounter(&read_control.start);
                }
                const bool read_measured = io.calibrate(std::filesystem::path(library).c_str());
                if (span_valid) {
                    span_valid = QueryPerformanceCounter(&read_control.end) &&
                        QueryPerformanceCounter(&wait_control.start);
                    if (span_valid) {
                        Sleep(20);
                        span_valid = QueryPerformanceCounter(&wait_control.end);
                    }
                }
                valid = read_measured && heap->install([] {
                    auto* sample = new (std::nothrow) unsigned char[1024];
                    if (!sample) return false;
                    static_cast<volatile unsigned char*>(sample)[0] = 1;
                    delete[] sample;
                    return true;
                });
                control = heap->control;
            } catch (...) {
                valid = false;
            }
            if (!valid) {
                io.enabled = false;
                release_hook();
            }
        }

        void heap_begin() noexcept {
            if (!heap) return;
            heap->processing = {};
            heap->begin();
        }

        void begin_span(std::size_t slot) noexcept {
            if (!span_valid || slot >= rows.size()) return;
            auto& row = rows[slot];
            row.thread = GetCurrentThreadId();
            if (!QueryPerformanceCounter(&row.start)) span_valid = false;
        }

        void end_span(std::size_t slot) noexcept {
            if (!span_valid || slot >= rows.size()) return;
            if (!QueryPerformanceCounter(&rows[slot].end)) span_valid = false;
        }

        void record(std::size_t slot, bool io_started) noexcept {
            if (!heap) return;
            heap->end();
            Io::Counters counters{};
            if (!io_started || !io.end(counters)) valid = false;
            if (slot < rows.size()) {
                rows[slot].heap = heap->processing;
                rows[slot].io = counters;
            }
        }

        void write(std::ostream& output, std::size_t count) const {
            if (!requested) return;
            output << ",\"callbackResourceActivity\":{\"complete\":" << (valid ? "true" : "false")
                   << ",\"heapScope\":\"callback-thread-debug-crt\",\"ioScope\":\"host-process-during-callback\""
                   << ",\"control\":[" << control.allocations << ',' << control.frees << ','
                   << io.control[0] << ',' << io.control[1] << ',' << io.control[2] << "],\"blocks\":[";
            for (std::size_t i = 0; valid && i < count; ++i) {
                if (i) output << ',';
                const auto& row = rows[i];
                output << '[' << row.heap.allocations << ',' << row.heap.frees << ','
                       << row.io[0] << ',' << row.io[1] << ',' << row.io[2] << ']';
            }
            output << "]}";
            if (!span_requested) return;
            output << ",\"callbackQpcSpans\":{\"clock\":\"windows-qpc\",\"complete\":"
                   << (span_valid && valid ? "true" : "false")
                   << ",\"frequencyHz\":" << frequency.QuadPart << ",\"processId\":" << process_id;
            const auto write_span = [&output](const auto& span) {
                output << '[' << span.thread << ',' << span.start.QuadPart << ',' << span.end.QuadPart << ']';
            };
            output << ",\"readControl\":";
            write_span(read_control);
            output << ",\"waitControl\":";
            write_span(wait_control);
            output << ",\"blocks\":[";
            for (std::size_t i = 0; span_valid && valid && i < count; ++i) {
                if (i) output << ',';
                write_span(rows[i]);
            }
            output << "]}";
        }
    };
    CallbackActivity activity_;
#endif
    struct TimelineAnchor {
        uint64_t frame;
        int64_t seconds;
        uint32_t flags;
        int64_t loop_start;
        int64_t loop_end;
    };
    struct TransportUpdate {
        uint64_t frame;
        int64_t seconds;
        uint32_t offset;
        uint32_t flags;
    };

    static constexpr std::size_t max_pcm_frames = 524288;
    inline static std::atomic<unsigned int> next_id_{};
    std::array<Row, 2048> rows_{};
    std::array<Timing, 2048> timings_{};
    std::array<TimelineAnchor, 2048> timeline_{};
    std::array<uint64_t, 64> resets_{};
    std::array<TransportUpdate, 256> transports_{};
    const char* file_prefix_;
    std::string directory_;
    double rate_{};
    uint32_t plugin_dialects_{};
    uint32_t host_dialects_{};
    bool host_dialects_known_{};
    uint32_t min_frames_{};
    uint32_t max_frames_{};
    uint64_t frame_{};
    uint64_t omitted_{};
    std::size_t used_{};
    std::size_t timing_used_{};
    uint64_t timing_omitted_{};
    std::size_t timeline_used_{};
    uint64_t timeline_omitted_{};
    std::size_t reset_used_{};
    uint64_t reset_omitted_{};
    std::size_t transport_used_{};
    uint64_t transport_omitted_{};
    bool loop_enabled_{};
    bool timing_enabled_{};
    bool parameters_enabled_{};
    std::vector<float> pcm_;
    std::size_t pcm_frames_{};
    bool pcm_enabled_{};
};

} // namespace portable_dsp_clap
