// SPDX-License-Identifier: MIT
#pragma once

#include "../common/windows_process_observation.hpp"

#include <atomic>
#include <filesystem>
#include <fstream>
#include <locale>
#include <memory>
#include <optional>
#include <pluginterfaces/vst/ivstaudioprocessor.h>
#include <pluginterfaces/vst/ivstprocesscontext.h>
#include <string>

namespace portable_dsp_vst3 {

// Opt-in reference instrumentation. Clock/counter reads and bounded storage are
// the only observation work during audio processing. The report is written on destruction.
class DeviceProcessObservation {
public:
    ~DeviceProcessObservation() {
        if (heap_) {
            const auto control = heap_->control;
            heap_.reset();
            observing_.clear(std::memory_order_release);
            write(control);
        }
    }

    template<class Control>
    void configure(const wchar_t* module, Control calibrate) {
        std::array<wchar_t, 32768> directory{};
        const auto length = GetEnvironmentVariableW(L"OSTF_VST3_DEVICE_PROCESS_TRACE_DIR", directory.data(),
                                                     static_cast<DWORD>(directory.size()));
        if (!length || length >= directory.size()) return;
        directory_ = directory.data();
        if (!directory_.is_absolute() || observing_.test_and_set(std::memory_order_acquire)) return;
        heap_.emplace();
        calibrated_ = QueryPerformanceFrequency(&frequency_) && frequency_.QuadPart > 0 &&
            heap_->install(calibrate) && io_.calibrate(module);
        pid_ = GetCurrentProcessId();
        wchar_t enable[2]{};
        if (calibrated_ && GetEnvironmentVariableW(L"OSTF_VST3_DEVICE_PROCESS_PCM", enable, 2) == 1
                && enable[0] == L'1')
            pcm_ = std::make_unique<Pcm>();
    }

    Steinberg::tresult process(Steinberg::Vst::IAudioProcessor& processor,
                               Steinberg::Vst::ProcessData& data) noexcept {
        if (!calibrated_) return processor.process(data);
        if (used_ == rows_.size()) {
            ++omitted_;
            return processor.process(data);
        }
        auto& row = rows_[used_++];
        row.frame = data.processContext->projectTimeSamples;
        row.frames = data.numSamples;
        const auto result = measure(row, [&] { return processor.process(data); }, Steinberg::kResultOk);
        if (pcm_ && result == Steinberg::kResultOk) capture_pcm(data);
        return result;
    }

    template<class Call>
    bool restart(long long stopped_frame, Call reset) noexcept {
        if (!calibrated_ || !stopped_frame) return reset();
        if (reset_count_ == resets_.size()) {
            ++omitted_;
            return reset();
        }
        auto& row = resets_[reset_count_++];
        row.frame = stopped_frame;
        return measure(row, reset, true);
    }

private:
    struct Row {
        long long frame{};
        int frames{};
        DWORD thread{};
        LARGE_INTEGER start{}, end{};
        portable_dsp_example::HeapCounts heap{};
        portable_dsp_example::IoObservation::Counters io{};
        bool ok{};
    };

    template<class Call, class Result>
    auto measure(Row& row, Call call, Result expected) noexcept {
        row.thread = GetCurrentThreadId();
        const bool before = io_.begin();
        heap_->processing = {};
        heap_->begin();
        const bool began = QueryPerformanceCounter(&row.start);
        const auto result = call();
        const bool ended = QueryPerformanceCounter(&row.end);
        heap_->end();
        row.heap = heap_->processing;
        row.ok = io_.end(row.io) && before && began && ended && result == expected;
        return result;
    }

    static void write_rows(std::ostream& out, const Row* rows, std::size_t count) {
        for (std::size_t i = 0; i < count; ++i) {
            const auto& row = rows[i];
            if (i) out << ',';
            out << '\n' << '[' << row.frame << ',' << row.frames << ',' << row.thread << ','
                << row.start.QuadPart << ',' << row.end.QuadPart << ',' << row.heap.allocations << ','
                << row.heap.frees << ',' << row.io[0] << ',' << row.io[1] << ',' << row.io[2] << ','
                << (row.ok ? "true" : "false") << ']';
        }
        out << "\n]";
    }

    void write(portable_dsp_example::HeapCounts control) const noexcept {
        try {
            const auto serial = next_id_.fetch_add(1, std::memory_order_relaxed);
            std::ofstream out(directory_ / ("device-process-" + std::to_string(serial) + ".json"));
            out.imbue(std::locale::classic());
            out << "{\"format\":\"OSTF-Vst3DeviceProcessActivity-1\",\"processId\":" << pid_
                << ",\"qpcFrequency\":" << frequency_.QuadPart << ",\"calibrated\":"
                << (calibrated_ ? "true" : "false") << ",\"omitted\":" << omitted_
                << ",\"controlAllocations\":" << control.allocations << ",\"controlFrees\":" << control.frees
                << ",\"controlReadOperations\":" << io_.control[0] << ",\"rows\":[";
            write_rows(out, rows_.data(), used_);
            out << ",\"resets\":[";
            write_rows(out, resets_.data(), reset_count_);
            if (pcm_) {
                const auto file = "device-process-" + std::to_string(serial) + ".f32le";
                std::ofstream samples(directory_ / file, std::ios::binary);
                samples.write(reinterpret_cast<const char*>(pcm_->samples.data()),
                              static_cast<std::streamsize>(pcm_->frames * 2 * sizeof(float)));
                samples.close();
                out << ",\"pcmFrameCount\":" << pcm_->frames << ",\"pcmOmitted\":" << pcm_->omitted;
            }
            out << "}\n";
        } catch (...) {
            // Replay treats unavailable observations as missing evidence.
        }
    }

    struct Pcm {
        std::array<float, 131072 * 2> samples{};
        std::size_t frames{}, omitted{};
    };

    void capture_pcm(const Steinberg::Vst::ProcessData& data) noexcept {
        const auto count = static_cast<std::size_t>(data.numSamples);
        if (pcm_->omitted || count > pcm_->samples.size() / 2 - pcm_->frames) {
            pcm_->omitted += count;
            return;
        }
        auto* destination = pcm_->samples.data() + pcm_->frames * 2;
        const auto* channels = data.outputs[0].channelBuffers32;
        for (std::size_t i = 0; i < count; ++i) {
            destination[2 * i] = channels[0][i];
            destination[2 * i + 1] = channels[1][i];
        }
        pcm_->frames += count;
    }

    inline static std::atomic_flag observing_ = ATOMIC_FLAG_INIT;
    inline static std::atomic<unsigned> next_id_{};
    std::filesystem::path directory_;
    std::optional<portable_dsp_example::HeapObservation> heap_;
    std::unique_ptr<Pcm> pcm_;
    portable_dsp_example::IoObservation io_;
    LARGE_INTEGER frequency_{};
    DWORD pid_{};
    bool calibrated_{};
    std::array<Row, 4096> rows_{};
    std::array<Row, 128> resets_{};
    std::size_t used_{}, omitted_{}, reset_count_{};
};

} // namespace portable_dsp_vst3
