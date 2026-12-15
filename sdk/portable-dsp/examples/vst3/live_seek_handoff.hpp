// SPDX-License-Identifier: MIT
#pragma once

#include "../common/transport_seek_handoff.hpp"

#include <chrono>
#include <cstdlib>
#include <filesystem>
#include <fstream>
#include <thread>

namespace portable_dsp_vst3 {

// A scripted reference for one activation, driven by the DAW's running clock.
// Only the worker prepares a standby, and only the callback adopts it.
class LiveSeekHandoff {
public:
    explicit LiveSeekHandoff(unsigned rate) : playback_{{1, 1}, 0, 1, rate}, rate_(rate) {}

    ~LiveSeekHandoff() { finish(); }

    template<class Prepare>
    void start(Prepare prepare) {
        if (const auto* directory = std::getenv("OSTF_VST3_DEVICE_PROCESS_TRACE_DIR")) directory_ = directory;
        worker_ = std::thread([this, prepare] {
            for (unsigned index = 0; index < targets_.size(); ++index) {
                const auto eligible = at_rate(eligible_[index]);
                while (position_.load(std::memory_order_acquire) < eligible) {
                    if (stopping_.load(std::memory_order_acquire)) return;
                    std::this_thread::sleep_for(std::chrono::milliseconds(1));
                }
                const auto slot = queue_.writable_slot();
                const auto target = request(index);
                if (!slot || !prepare(slot, target.project_frame)) return;
                if (!queue_.publish({target, slot, rate_})) return;
                portable_dsp_example::SeekDisposition receipt{};
                while (!queue_.reclaim(receipt)) {
                    if (stopping_.load(std::memory_order_acquire)) return;
                    std::this_thread::sleep_for(std::chrono::milliseconds(1));
                }
                if (receipt.result != portable_dsp_example::SeekAdmission::accepted) return;
                exchanged_.fetch_add(1, std::memory_order_relaxed);
            }
        });
    }

    void finish() noexcept {
        if (!worker_.joinable()) return;
        stopping_.store(true, std::memory_order_release);
        worker_.join();
        if (directory_.empty() || !used_) return;
        try {
            std::ofstream out(directory_ / "live-seek-handoff.json");
            out << "{\"format\":\"OSTF-Vst3LiveSeekHandoff-1\",\"processId\":" << GetCurrentProcessId()
                << ",\"sampleRateHz\":" << rate_ << ",\"receipts\":" << exchanged_.load()
                << ",\"decisions\":[";
            for (std::size_t i = 0; i < used_; ++i) {
                const auto& row = decisions_[i];
                if (i) out << ',';
                out << "{\"hostFrame\":" << row.host << ",\"sourceBefore\":" << row.before
                    << ",\"sourceAfter\":" << row.after << ",\"generation\":" << row.generation
                    << ",\"slot\":" << row.slot << ",\"status\":\""
                    << portable_dsp_example::seek_admission_code(row.status) << "\"}";
            }
            out << "]}\n";
        } catch (...) {
            // A missing report is refused by the reference checker.
        }
    }

    const portable_dsp_example::TransportPlayback& begin_block(std::uint64_t host_frame) noexcept {
        position_.store(host_frame, std::memory_order_release);
        if (next_ < targets_.size() && host_frame >= at_rate(requested_[next_])) {
            const auto before = playback_.next_frame;
            const auto status = queue_.consume(playback_, request(next_));
            const auto accepted = status == portable_dsp_example::SeekAdmission::accepted;
            if ((!observed_wait_ || accepted) && used_ < decisions_.size())
                decisions_[used_++] = {host_frame, before, playback_.next_frame,
                                       playback_.stamp.generation, playback_.processor_slot, status};
            observed_wait_ = !accepted;
            if (accepted) ++next_;
        }
        return playback_;
    }

    void end_block(unsigned frames) noexcept { playback_.next_frame += frames; }

private:
    std::uint64_t at_rate(std::uint64_t reference) const noexcept { return (reference * rate_ + 24000) / 48000; }

    portable_dsp_example::SeekRequest request(unsigned index) const noexcept {
        return {{1, 2 + index}, at_rate(targets_[index])};
    }

    struct Decision {
        std::uint64_t host{}, before{}, after{}, generation{};
        unsigned slot{};
        portable_dsp_example::SeekAdmission status{};
    };

    static constexpr std::array<unsigned, 2> requested_{14400, 21600};
    static constexpr std::array<unsigned, 2> eligible_{15360, 22560};
    static constexpr std::array<unsigned, 2> targets_{16000, 14400};
    portable_dsp_example::TransportPlayback playback_;
    portable_dsp_example::SeekHandoff queue_{2};
    const unsigned rate_;
    std::atomic<std::uint64_t> position_{};
    std::atomic<unsigned> exchanged_{};
    std::atomic<bool> stopping_{};
    std::thread worker_;
    std::filesystem::path directory_;
    std::array<Decision, 4> decisions_{};
    std::size_t used_{};
    unsigned next_{};
    bool observed_wait_{};
};

} // namespace portable_dsp_vst3
