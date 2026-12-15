// SPDX-License-Identifier: MIT
#pragma once

#ifndef NOMINMAX
#define NOMINMAX
#endif
#include <windows.h>
#include <array>
#include <cstddef>

#if defined(_DEBUG) && defined(_DLL)
#include <crtdbg.h>
#endif

namespace portable_dsp_example {

struct HeapCounts {
    size_t allocations{};
    size_t frees{};
};

struct HeapObservation {
    HeapCounts control;
    HeapCounts processing;
    bool enabled{};

#if defined(_DEBUG) && defined(_DLL)
    static inline thread_local HeapCounts* active{};
    _CRT_ALLOC_HOOK previous{};

    static int __cdecl observe(int operation, void*, size_t, int, long, const unsigned char*, int) {
        if (active) {
            if (operation == _HOOK_ALLOC || operation == _HOOK_REALLOC) ++active->allocations;
            if (operation == _HOOK_FREE) ++active->frees;
        }
        return 1;
    }

    ~HeapObservation() {
        if (enabled) _CrtSetAllocHook(previous);
    }

    template<class Control>
    bool install(Control calibrate) {
        previous = _CrtSetAllocHook(observe);
        enabled = true;
        active = &control;
        const bool passed = calibrate();
        active = nullptr;
        return passed && control.allocations > 0 && control.frees > 0;
    }

    void begin() { if (enabled) active = &processing; }
    void end() { active = nullptr; }
#else
    template<class Control>
    bool install(Control) { return false; }
    void begin() {}
    void end() {}
#endif
};

struct IoObservation {
    using Counters = std::array<ULONGLONG, 3>;
    Counters before{};
    Counters control{};
    Counters processing{};
    bool enabled{};

    static bool snapshot(Counters& counters) {
        IO_COUNTERS io{};
        if (!GetProcessIoCounters(GetCurrentProcess(), &io)) return false;
        counters = {io.ReadOperationCount, io.WriteOperationCount, io.OtherOperationCount};
        return true;
    }

    bool begin() { return !enabled || snapshot(before); }

    bool end(Counters& total) {
        if (!enabled) return true;
        Counters after{};
        if (!snapshot(after)) return false;
        for (std::size_t index = 0; index < total.size(); ++index) {
            if (after[index] < before[index]) return false;
            total[index] += after[index] - before[index];
        }
        return true;
    }

    bool calibrate(const wchar_t* library) {
        enabled = true;
        // A synchronous read of this invocation's own DLL. The endpoint is still closed.
        const auto file = CreateFileW(library, GENERIC_READ, FILE_SHARE_READ, nullptr, OPEN_EXISTING,
                                      FILE_ATTRIBUTE_NORMAL, nullptr);
        if (file == INVALID_HANDLE_VALUE) return false;
        BYTE byte{};
        DWORD bytes{};
        const bool measured = begin() && ReadFile(file, &byte, sizeof(byte), &bytes, nullptr) &&
            bytes == sizeof(byte) && end(control);
        CloseHandle(file);
        return measured && control[0] > 0;
    }
};

} // namespace portable_dsp_example
