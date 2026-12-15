// SPDX-License-Identifier: MIT
#pragma once

#include "../common/transport_seek_handoff.hpp"

#include <algorithm>
#include <charconv>
#include <chrono>
#include <cstdlib>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <string_view>
#include <thread>

namespace portable_dsp_vst3 {

// In this reference, an incoming DAW transport discontinuity schedules a
// source-aligned handoff at least 12 blocks ahead. A missed boundary is never adopted.
class HostSeekHandoff {
public:
    explicit HostSeekHandoff(unsigned rate) : playback_{{1, 1}, 0, 1, rate}, rate_(rate) {}

    ~HostSeekHandoff() { finish(); }

    template<class Prepare>
    bool start(Prepare prepare) {
        if (const auto* directory = std::getenv("OSTF_VST3_DEVICE_PROCESS_TRACE_DIR")) directory_ = directory;
        if (const auto* cancel = std::getenv("OSTF_VST3_HOST_SEEK_CANCEL_SUPERSEDED"))
            cancel_superseded_ = std::strcmp(cancel, "1") == 0;
        if (const auto* minimum = std::getenv("OSTF_VST3_HOST_SEEK_MIN_PREPARATION_MS")) {
            const std::string_view text(minimum);
            unsigned milliseconds{};
            const auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), milliseconds);
            if (error != std::errc{} || end != text.data() + text.size() || milliseconds > 500) return false;
            minimum_frames_ = (rate_ * std::uint64_t{milliseconds} + 999) / 1000;
        }
        worker_ = std::thread([this, prepare] {
            using namespace std::chrono;
            while (!stopping_.load(std::memory_order_acquire)) {
                portable_dsp_example::TransportEventInbox<portable_dsp_example::SeekRequest, 8>::Entry item{};
                if (!requests_.try_pop(item)) {
                    std::this_thread::sleep_for(milliseconds(1));
                    continue;
                }
                const auto slot = slots_.writable_slot();
                const auto superseded = [this, generation = item.stamp.generation] {
                    return cancel_superseded_ && published_generation_.load(std::memory_order_acquire) > generation;
                };
                const auto stopped = [this] { return stopping_.load(std::memory_order_acquire); };
                const auto hold_until = steady_clock::now() + milliseconds(85);
                if (!cancel_superseded_ && item.stamp.generation == 2)
                    std::this_thread::sleep_until(hold_until);
                const auto cancel = [&](std::uint64_t frame) {
                    // Pause after observable work to exercise cancellation of a partially primed slot.
                    if (cancel_superseded_ && item.stamp.generation == 2 && frame >= 12288)
                        while (!stopped() && !superseded() && steady_clock::now() < hold_until)
                            std::this_thread::sleep_for(milliseconds(1));
                    return stopped() || superseded();
                };
                std::uint64_t prepared{};
                if (stopped() || !slot || !prepare(slot, item.event.project_frame, cancel, prepared) || stopped()) return;
                const bool discarded = prepared < item.event.project_frame || superseded();
                if (cancel_superseded_)
                    record_preparation(item.event, slot, prepared, discarded ? "cancelled" : "published");
                if (discarded) continue;
                if (!slots_.publish({item.event, slot, rate_})) return;
                portable_dsp_example::SeekDisposition receipt{};
                while (!slots_.reclaim(receipt)) {
                    if (stopping_.load(std::memory_order_acquire)) return;
                    std::this_thread::sleep_for(milliseconds(1));
                }
                receipts_.fetch_add(1, std::memory_order_relaxed);
            }
        });
        return true;
    }

    void finish() noexcept {
        if (!worker_.joinable()) return;
        stopping_.store(true, std::memory_order_release);
        worker_.join();
        if (directory_.empty() || !used_) return;
        try {
            std::ofstream out(directory_ / "host-seek-handoff.json");
            out << "{\"format\":\"OSTF-Vst3HostSeekHandoff-1\",\"processId\":" << GetCurrentProcessId()
                << ",\"sampleRateHz\":" << rate_ << ",\"minimumPreparationFrames\":" << minimum_frames_
                << ",\"receipts\":" << receipts_.load()
                << ",\"omitted\":" << omitted_ << ",\"decisions\":[";
            for (std::size_t i = 0; i < used_; ++i) {
                const auto& row = rows_[i];
                if (i) out << ',';
                out << "{\"renderFrame\":" << row.output << ",\"hostFrame\":" << row.host
                    << ",\"targetFrame\":" << row.target << ",\"requestedGeneration\":" << row.requested
                    << ",\"activeGeneration\":" << row.active << ",\"sourceBefore\":" << row.before
                    << ",\"sourceAfter\":" << row.after << ",\"slot\":" << row.slot
                    << ",\"status\":\"" << row.status << "\"}";
            }
            out << ']';
            if (cancel_superseded_) {
                out << ",\"preparationOmitted\":" << preparation_omitted_ << ",\"preparations\":[";
                for (std::size_t i = 0; i < preparation_used_; ++i) {
                    const auto& row = preparations_[i];
                    if (i) out << ',';
                    out << "{\"generation\":" << row.request.stamp.generation
                        << ",\"targetFrame\":" << row.request.project_frame
                        << ",\"preparedFrames\":" << row.frames << ",\"slot\":" << row.slot
                        << ",\"status\":\"" << row.status << "\"}";
                }
                out << ']';
            }
            out << "}\n";
        } catch (...) {
            // The verifier treats an absent report as missing evidence.
        }
    }

    const portable_dsp_example::TransportPlayback& begin_block(std::uint64_t host, unsigned frames, bool discontinuity) noexcept {
        using portable_dsp_example::SeekAdmission;
        using Boundary = portable_dsp_example::SeekHandoff::Boundary;
        if (discontinuity) {
            ++latest_.stamp.generation;
            const auto block_count = std::max(std::uint64_t{12}, (minimum_frames_ + frames - 1) / frames);
            latest_.project_frame = host + block_count * frames;
            published_generation_.store(latest_.stamp.generation, std::memory_order_release);
            pending_ = true;
            sent_ = false;
            record(host, playback_.next_frame, "requested");
        }
        if (pending_) {
            if (!sent_) sent_ = requests_.try_push({latest_.stamp, latest_});
            const auto boundary = host < latest_.project_frame ? Boundary::waiting
                : (host == latest_.project_frame ? Boundary::current : Boundary::missed);
            const auto before = playback_.next_frame;
            const auto result = slots_.consume(playback_, latest_, boundary);
            if (result != SeekAdmission::not_ready) {
                record(host, before, portable_dsp_example::seek_admission_code(result));
                if (result == SeekAdmission::accepted || result == SeekAdmission::missed_boundary) pending_ = false;
            }
        }
        return playback_;
    }

    void end_block(unsigned frames) noexcept {
        output_ += frames;
        playback_.next_frame += frames;
    }

private:
    static_assert(std::atomic<bool>::is_always_lock_free);
    static_assert(std::atomic<std::uint64_t>::is_always_lock_free);
    struct Decision {
        std::uint64_t output{}, host{}, target{}, requested{}, active{}, before{}, after{};
        unsigned slot{};
        const char* status{};
    };
    struct Preparation {
        portable_dsp_example::SeekRequest request;
        std::uint64_t frames{};
        unsigned slot{};
        const char* status{};
    };

    void record_preparation(portable_dsp_example::SeekRequest request, unsigned slot,
                            std::uint64_t frames, const char* status) noexcept {
        if (preparation_used_ == preparations_.size()) {
            ++preparation_omitted_;
            return;
        }
        preparations_[preparation_used_++] = {request, frames, slot, status};
    }

    void record(std::uint64_t host, std::uint64_t before, const char* status) noexcept {
        if (used_ == rows_.size()) {
            ++omitted_;
            return;
        }
        rows_[used_++] = {output_, host, latest_.project_frame, latest_.stamp.generation,
                          playback_.stamp.generation, before, playback_.next_frame, playback_.processor_slot, status};
    }

    portable_dsp_example::TransportPlayback playback_;
    portable_dsp_example::SeekRequest latest_{{1, 1}, 0};
    portable_dsp_example::SeekHandoff slots_{2};
    portable_dsp_example::TransportEventInbox<portable_dsp_example::SeekRequest, 8> requests_;
    const unsigned rate_;
    std::uint64_t minimum_frames_{};
    std::atomic<bool> stopping_{};
    std::atomic<std::uint64_t> published_generation_{1};
    std::atomic<unsigned> receipts_{};
    std::thread worker_;
    std::filesystem::path directory_;
    std::array<Decision, 32> rows_{};
    std::array<Preparation, 32> preparations_{};
    std::size_t used_{}, omitted_{};
    std::size_t preparation_used_{}, preparation_omitted_{};
    bool cancel_superseded_{};
    std::uint64_t output_{};
    bool pending_{}, sent_{};
};

} // namespace portable_dsp_vst3
