// SPDX-License-Identifier: MIT
#pragma once

#include <windows.h>
#include <wct.h>

#include <array>
#include <atomic>
#include <cstdio>
#include <thread>

namespace ostf_adoption_example {

class CallbackWaitSampler {
    struct Snapshot {
        DWORD thread;
        LONGLONG begin, end;
        const char* state;
    };

    static constexpr std::size_t capacity = 8192;
    static_assert(std::atomic<unsigned long long>::is_always_lock_free,
                  "The callback's observation marker must be lock-free.");
    std::array<Snapshot, capacity> samples_{};
    std::size_t count_{}, dropped_{};
    unsigned serial_{};
    std::atomic<unsigned long long> marker_{0};
    std::atomic<bool> stopping_{false};
    HWCT session_{};
    std::thread observer_;
    bool calibrated_{};
    bool high_resolution_{};

    static bool inspect(HWCT session, DWORD thread, WAITCHAIN_NODE_INFO* nodes, DWORD& length, BOOL& cycle) {
        return GetThreadWaitChain(session, 0, 0, thread, &length, nodes, &cycle)
            && length > 0 && nodes[0].ObjectType == WctThreadType
            && nodes[0].ThreadObject.ThreadId == thread;
    }

    bool calibrate() {
        HANDLE mutex = CreateMutexW(nullptr, TRUE, nullptr);
        if (!mutex) return false;
        std::atomic<DWORD> worker_id{};
        std::thread worker;
        try {
            worker = std::thread([&] {
                worker_id.store(GetCurrentThreadId(), std::memory_order_release);
                if (WaitForSingleObject(mutex, 2500) == WAIT_OBJECT_0) ReleaseMutex(mutex);
            });
        } catch (...) {
            ReleaseMutex(mutex);
            CloseHandle(mutex);
            return false;
        }
        bool observed = false;
        const auto deadline = GetTickCount64() + 1000;
        while (!observed && GetTickCount64() < deadline) {
            WAITCHAIN_NODE_INFO nodes[WCT_MAX_NODE_COUNT]{};
            DWORD length = WCT_MAX_NODE_COUNT;
            BOOL cycle = FALSE;
            const auto thread = worker_id.load(std::memory_order_acquire);
            observed = thread && inspect(session_, thread, nodes, length, cycle) && length >= 3
                && nodes[0].ObjectStatus == WctStatusBlocked && nodes[1].ObjectType == WctMutexType
                && nodes[2].ObjectType == WctThreadType && nodes[2].ThreadObject.ThreadId == GetCurrentThreadId();
            if (!observed) Sleep(1);
        }
        ReleaseMutex(mutex);
        worker.join();
        CloseHandle(mutex);
        return observed;
    }

    void sample() {
        HANDLE timer = CreateWaitableTimerExW(nullptr, nullptr, CREATE_WAITABLE_TIMER_HIGH_RESOLUTION,
                                             TIMER_MODIFY_STATE | SYNCHRONIZE);
        high_resolution_ = timer != nullptr;
        while (!stopping_.load(std::memory_order_relaxed)) {
            const auto start_marker = marker_.load(std::memory_order_acquire);
            if (start_marker) {
                const auto thread = static_cast<DWORD>(start_marker);
                LARGE_INTEGER begin{}, end{};
                if (!QueryPerformanceCounter(&begin)) break;
                WAITCHAIN_NODE_INFO nodes[WCT_MAX_NODE_COUNT]{};
                DWORD length = WCT_MAX_NODE_COUNT;
                BOOL cycle = FALSE;
                const bool observed = inspect(session_, thread, nodes, length, cycle);
                if (!QueryPerformanceCounter(&end)) break;
                if (marker_.load(std::memory_order_acquire) == start_marker) {
                    const char* state = "unknown";
                    if (observed && (cycle || nodes[0].ObjectStatus == WctStatusBlocked)) state = "blocked";
                    else if (observed && length == 1 && nodes[0].ObjectStatus == WctStatusRunning) state = "running";
                    if (count_ < samples_.size()) samples_[count_++] = {thread, begin.QuadPart, end.QuadPart, state};
                    else ++dropped_;
                }
            }
            LARGE_INTEGER interval{};
            interval.QuadPart = -2500; // 250 microseconds, on the observer thread.
            if (timer && SetWaitableTimer(timer, &interval, 0, nullptr, nullptr, FALSE)) {
                WaitForSingleObject(timer, INFINITE);
            } else {
                high_resolution_ = false;
                Sleep(1);
            }
        }
        if (timer) CloseHandle(timer);
    }

public:
    ~CallbackWaitSampler() { stop(); }

    bool start() {
        try {
            observer_ = std::thread([this] {
                session_ = OpenThreadWaitChainSession(0, nullptr);
                if (!session_) return;
                calibrated_ = calibrate();
                if (calibrated_) sample();
            });
        } catch (...) {
            stop();
            return false;
        }
        return true;
    }

    void stop() {
        stopping_.store(true, std::memory_order_relaxed);
        if (observer_.joinable()) observer_.join();
        if (session_) CloseThreadWaitChainSession(session_);
        session_ = nullptr;
    }

    void begin_callback(DWORD thread) noexcept {
        marker_.store((static_cast<unsigned long long>(++serial_) << 32) | thread, std::memory_order_release);
    }

    void end_callback() noexcept { marker_.store(0, std::memory_order_release); }

    void write(std::FILE* file) const {
        std::fprintf(file, ",\"callbackWaitSamples\":{\"method\":\"windows-wct-sampled\","
                     "\"mutexControlObserved\":%s,\"highResolutionTimer\":%s,\"omitted\":%zu,\"samples\":[",
                     calibrated_ ? "true" : "false", high_resolution_ ? "true" : "false", dropped_);
        for (std::size_t i = 0; i < count_; ++i) {
            const auto& row = samples_[i];
            std::fprintf(file, "%s[%lu,%lld,%lld,\"%s\"]", i ? "," : "",
                         row.thread, row.begin, row.end, row.state);
        }
        std::fprintf(file, "]}");
    }
};

} // namespace ostf_adoption_example
