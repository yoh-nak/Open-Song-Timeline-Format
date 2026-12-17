// SPDX-License-Identifier: MIT
// Sample one explicitly designated Windows process without touching its audio callback.
#ifndef NOMINMAX
#define NOMINMAX
#endif
#include <windows.h>
#include <tlhelp32.h>
#include <wct.h>

#include <array>
#include <atomic>
#include <charconv>
#include <cstdio>
#include <cstdlib>
#include <string_view>
#include <thread>

namespace {
struct Sample {
    DWORD thread;
    LONGLONG begin, end;
    const char* state;
};

bool inspect(HWCT session, DWORD thread, WAITCHAIN_NODE_INFO* nodes, DWORD& count, BOOL& cycle) {
    return GetThreadWaitChain(session, 0, 0, thread, &count, nodes, &cycle)
        && count > 0 && nodes[0].ObjectType == WctThreadType
        && nodes[0].ThreadObject.ThreadId == thread;
}

bool calibrate(HWCT session) {
    HANDLE mutex = CreateMutexW(nullptr, TRUE, nullptr);
    if (!mutex) return false;
    std::atomic<DWORD> worker_id{};
    std::thread worker;
    try {
        worker = std::thread([&] {
            worker_id.store(GetCurrentThreadId(), std::memory_order_release);
            if (WaitForSingleObject(mutex, 2000) == WAIT_OBJECT_0) ReleaseMutex(mutex);
        });
    } catch (...) {
        ReleaseMutex(mutex);
        CloseHandle(mutex);
        return false;
    }
    bool observed = false;
    const auto deadline = GetTickCount64() + 750;
    while (!observed && GetTickCount64() < deadline) {
        WAITCHAIN_NODE_INFO nodes[WCT_MAX_NODE_COUNT]{};
        DWORD count = WCT_MAX_NODE_COUNT;
        BOOL cycle = FALSE;
        DWORD thread = worker_id.load(std::memory_order_acquire);
        observed = thread && inspect(session, thread, nodes, count, cycle) && count >= 3
            && nodes[0].ObjectStatus == WctStatusBlocked && nodes[1].ObjectType == WctMutexType
            && nodes[2].ObjectType == WctThreadType && nodes[2].ThreadObject.ThreadId == GetCurrentThreadId();
        if (!observed) Sleep(1);
    }
    ReleaseMutex(mutex);
    worker.join();
    CloseHandle(mutex);
    return observed;
}

unsigned parse(const char* text) {
    const std::string_view value(text);
    unsigned parsed = 0;
    const auto [end, error] = std::from_chars(value.data(), value.data() + value.size(), parsed);
    return error == std::errc{} && end == value.data() + value.size() ? parsed : 0;
}

template <std::size_t capacity>
bool list_threads(DWORD pid, std::array<DWORD, capacity>& ids, std::size_t& count) {
    HANDLE snapshot = CreateToolhelp32Snapshot(TH32CS_SNAPTHREAD, 0);
    if (snapshot == INVALID_HANDLE_VALUE) return false;
    THREADENTRY32 entry{};
    entry.dwSize = sizeof(entry);
    count = 0;
    bool complete = true;
    if (Thread32First(snapshot, &entry)) {
        do {
            if (entry.th32OwnerProcessID == pid) {
                if (count == capacity) {
                    complete = false;
                    break;
                }
                ids[count++] = entry.th32ThreadID;
            }
            entry.dwSize = sizeof(entry);
        } while (Thread32Next(snapshot, &entry));
    }
    CloseHandle(snapshot);
    return complete && count > 0;
}
} // namespace

int main(int argc, char** argv) {
    const bool target_thread = argc == 4;
    const DWORD pid = argc >= 3 ? parse(argv[1]) : 0;
    const unsigned milliseconds = argc >= 3 ? parse(argv[2]) : 0;
    const DWORD thread = target_thread ? parse(argv[3]) : 0;
    if ((argc != 3 && !target_thread) || !pid || !milliseconds || milliseconds > 10000
        || pid == GetCurrentProcessId() || (target_thread && !thread)) {
        std::fputs("Usage: callback-wct PROCESS_ID DURATION_MS (1..10000) [THREAD_ID]\n", stderr);
        return 2;
    }
    HANDLE process = OpenProcess(SYNCHRONIZE, FALSE, pid);
    HWCT session = OpenThreadWaitChainSession(0, nullptr);
    if (!process || !session) {
        if (process) CloseHandle(process);
        if (session) CloseThreadWaitChainSession(session);
        std::fputs("Could not open the target process or wait-chain session.\n", stderr);
        return 1;
    }
    HANDLE watched_thread = target_thread ? OpenThread(THREAD_QUERY_LIMITED_INFORMATION | SYNCHRONIZE,
                                                        FALSE, thread) : nullptr;
    if (target_thread && (!watched_thread || GetProcessIdOfThread(watched_thread) != pid
                         || WaitForSingleObject(watched_thread, 0) != WAIT_TIMEOUT)) {
        if (watched_thread) CloseHandle(watched_thread);
        CloseThreadWaitChainSession(session);
        CloseHandle(process);
        std::fputs("Expected a live thread from the target process.\n", stderr);
        return 1;
    }
    LARGE_INTEGER frequency{};
    const bool calibrated = QueryPerformanceFrequency(&frequency) && calibrate(session);
    std::array<Sample, 8192> samples{};
    std::array<DWORD, 512> threads{};
    std::size_t used = 0, omitted = 0, thread_count = 0;
    if (watched_thread) {
        threads[0] = thread;
        thread_count = 1;
    }
    const auto deadline = GetTickCount64() + milliseconds;
    HANDLE timer = CreateWaitableTimerExW(nullptr, nullptr, CREATE_WAITABLE_TIMER_HIGH_RESOLUTION,
                                         TIMER_MODIFY_STATE | SYNCHRONIZE);
    bool high_resolution = timer != nullptr;
    LARGE_INTEGER interval{};
    interval.QuadPart = -2500;
    auto refresh = GetTickCount64();
    while (calibrated && GetTickCount64() < deadline && WaitForSingleObject(process, 0) == WAIT_TIMEOUT) {
        if (!watched_thread && GetTickCount64() >= refresh) {
            if (!list_threads(pid, threads, thread_count)) {
                ++omitted;
                break;
            }
            refresh = GetTickCount64() + 50;
        }
        for (std::size_t i = 0; i < thread_count && GetTickCount64() < deadline; ++i) {
            if (watched_thread && WaitForSingleObject(watched_thread, 0) != WAIT_TIMEOUT) break;
            WAITCHAIN_NODE_INFO nodes[WCT_MAX_NODE_COUNT]{};
            DWORD count = WCT_MAX_NODE_COUNT;
            BOOL cycle = FALSE;
            LARGE_INTEGER begin{}, end{};
            if (!QueryPerformanceCounter(&begin)) { ++omitted; break; }
            const bool observed = inspect(session, threads[i], nodes, count, cycle);
            if (!QueryPerformanceCounter(&end) || begin.QuadPart >= end.QuadPart) { ++omitted; continue; }
            const char* state = "unknown";
            if (observed && nodes[0].ThreadObject.ProcessId == pid) {
                if (cycle || nodes[0].ObjectStatus == WctStatusBlocked) state = "blocked";
                else if (count == 1 && nodes[0].ObjectStatus == WctStatusRunning) state = "running";
            }
            samples[used++] = {threads[i], begin.QuadPart, end.QuadPart, state};
            if (used == samples.size()) break;
        }
        if (used == samples.size()) { ++omitted; break; }
        if (watched_thread && WaitForSingleObject(watched_thread, 0) != WAIT_TIMEOUT) break;
        if (timer && SetWaitableTimer(timer, &interval, 0, nullptr, nullptr, FALSE))
            WaitForSingleObject(timer, INFINITE);
        else { high_resolution = false; Sleep(1); }
    }
    const bool thread_lost = watched_thread && WaitForSingleObject(watched_thread, 0) != WAIT_TIMEOUT;
    if (thread_lost) ++omitted;
    if (watched_thread) CloseHandle(watched_thread);
    if (timer) CloseHandle(timer);
    CloseThreadWaitChainSession(session);
    CloseHandle(process);
    std::printf("{\"method\":\"windows-wct-sampled\",\"processId\":%lu,\"observerProcessId\":%lu,"
                "\"frequencyHz\":%lld,\"mutexControlObserved\":%s,\"highResolutionTimer\":%s,\"omitted\":%zu",
                pid, GetCurrentProcessId(), frequency.QuadPart, calibrated ? "true" : "false",
                high_resolution ? "true" : "false", omitted);
    if (target_thread) std::printf(",\"targetThreadId\":%lu", thread);
    std::fputs(",\"samples\":[", stdout);
    for (std::size_t i = 0; i < used; ++i) {
        const auto& row = samples[i];
        std::printf("%s[%lu,%lld,%lld,\"%s\"]", i ? "," : "", row.thread, row.begin, row.end, row.state);
    }
    std::puts("]}");
    return calibrated && used && !thread_lost ? 0 : 1;
}
