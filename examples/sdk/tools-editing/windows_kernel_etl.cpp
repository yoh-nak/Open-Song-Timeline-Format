// SPDX-License-Identifier: MIT
// Export the kernel facts used by the bounded OSTF callback replay.
#define NOMINMAX
#include <windows.h>
#include <evntrace.h>
#include <tdh.h>

#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <limits>
#include <unordered_map>
#include <vector>

namespace {
constexpr GUID thread_provider{0x3d6fa8d1, 0xfe05, 0x11d0, {0x9d,0xda,0,0xc0,0x4f,0xd7,0xba,0x7c}};
constexpr GUID file_provider{0x90cbdc39, 0x4a3e, 0x11d1, {0x84,0xf4,0,0,0xf8,4,0x64,0xe3}};
constexpr auto max_file_bytes = 256ULL * 1024 * 1024;
constexpr auto max_facts = 100000U;

struct Fact {
    const char* kind{};
    std::int64_t qpc{};
    std::uint64_t thread{};
    std::uint64_t process{};
    std::uint64_t request{};
};

struct Capture {
    std::vector<Fact> facts;
    std::int64_t first{std::numeric_limits<std::int64_t>::max()};
    std::int64_t last{};
    bool invalid{};
    unsigned char bad_opcode{};
    unsigned char bad_version{};
};

bool number(EVENT_RECORD* record, const wchar_t* name, std::uint64_t& value) {
    PROPERTY_DATA_DESCRIPTOR descriptor{};
    descriptor.PropertyName = reinterpret_cast<ULONGLONG>(name);
    descriptor.ArrayIndex = ULONG_MAX;
    ULONG size{};
    if (TdhGetPropertySize(record, 0, nullptr, 1, &descriptor, &size) != ERROR_SUCCESS ||
        (size != 1 && size != 4 && size != 8)) {
        return false;
    }
    value = 0;
    return TdhGetProperty(record, 0, nullptr, 1, &descriptor, size,
                          reinterpret_cast<PBYTE>(&value)) == ERROR_SUCCESS;
}

bool decode_thread(EVENT_RECORD* record, Fact& fact) {
    switch (record->EventHeader.EventDescriptor.Opcode) {
    case 1: case 2: case 3: case 4: {
        constexpr std::array kinds{"thread-start", "thread-end", "thread-rundown-start", "thread-rundown-end"};
        fact.kind = kinds[record->EventHeader.EventDescriptor.Opcode - 1];
        return number(record, L"ProcessId", fact.process) && number(record, L"TThreadId", fact.thread);
    }
    case 36: {
        std::uint64_t state{};
        if (!number(record, L"OldThreadState", state)) return false;
        if (state != 5) return true;
        fact.kind = "thread-waiting";
        return number(record, L"OldThreadId", fact.thread);
    }
    case 50: {
        std::uint64_t flags{};
        if (!number(record, L"Flag", flags)) return false;
        if (flags & 0x06) return true;  // A later ready event follows when the thread is dispatchable.
        fact.kind = "thread-ready";
        return number(record, L"TThreadId", fact.thread);
    }
    default:
        return true;
    }
}

bool decode_file(EVENT_RECORD* record, Fact& fact) {
    switch (record->EventHeader.EventDescriptor.Opcode) {
    case 67:
        fact.kind = "read-start";
        // Classic FileIo V2 uses TTID. Later schemas may use IssuingThreadId.
        return number(record, L"IrpPtr", fact.request) &&
            (number(record, L"TTID", fact.thread) || number(record, L"IssuingThreadId", fact.thread));
    case 76:
        fact.kind = "read-complete";
        return number(record, L"IrpPtr", fact.request);
    default:
        return true;
    }
}

void WINAPI receive(EVENT_RECORD* record) noexcept {
    auto& capture = *static_cast<Capture*>(record->UserContext);
    if (capture.invalid) return;
    const auto& header = record->EventHeader;
    const auto tick = header.TimeStamp.QuadPart;
    if (tick > 0) {
        capture.first = std::min(capture.first, tick);
        capture.last = std::max(capture.last, tick);
    }

    Fact fact{};
    fact.qpc = tick;
    const bool decoded = IsEqualGUID(header.ProviderId, thread_provider) ? decode_thread(record, fact) :
        !IsEqualGUID(header.ProviderId, file_provider) || decode_file(record, fact);
    if (!decoded || (fact.kind && (tick <= 0 || capture.facts.size() == max_facts ||
                                    fact.thread >= (1ULL << 32) || fact.process >= (1ULL << 32)))) {
        capture.invalid = true;
        capture.bad_opcode = header.EventDescriptor.Opcode;
        capture.bad_version = header.EventDescriptor.Version;
        return;
    }
    if (fact.kind && (fact.thread || fact.request)) capture.facts.push_back(fact);
}

ULONG WINAPI keep_reading(EVENT_TRACE_LOGFILEW* log) noexcept {
    return !static_cast<Capture*>(log->Context)->invalid;
}

bool bounded_file(const wchar_t* path) {
    WIN32_FILE_ATTRIBUTE_DATA attributes{};
    if (!GetFileAttributesExW(path, GetFileExInfoStandard, &attributes) ||
        (attributes.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY)) return false;
    const auto size = (static_cast<std::uint64_t>(attributes.nFileSizeHigh) << 32) | attributes.nFileSizeLow;
    return size > 0 && size <= max_file_bytes;
}

void write_json(const Capture& capture, const TRACE_LOGFILE_HEADER& header) {
    std::printf("{\"format\":\"OSTF-Windows-Raw-Kernel-QPC-1\",\"clock\":\"windows-qpc\","
                "\"frequencyHz\":%lld,\"firstQpc\":%lld,\"lastQpc\":%lld,"
                "\"lostEvents\":0,\"lostBuffers\":0,\"events\":[",
                header.PerfFreq.QuadPart, capture.first, capture.last);
    const char* separator = "";
    std::unordered_map<std::uint64_t, std::size_t> request_ids;
    for (const auto& fact : capture.facts) {
        std::printf("%s\n{\"kind\":\"%s\",\"qpc\":%lld", separator, fact.kind, fact.qpc);
        if (fact.thread) std::printf(",\"threadId\":%llu", static_cast<unsigned long long>(fact.thread));
        if (fact.process) std::printf(",\"processId\":%llu", static_cast<unsigned long long>(fact.process));
        if (fact.request) {
            const auto token = request_ids.try_emplace(fact.request, request_ids.size() + 1).first->second;
            std::printf(",\"requestId\":%zu", token);
        }
        std::putchar('}');
        separator = ",";
    }
    std::puts("\n]}");
}
} // namespace

int wmain(int argc, wchar_t** argv) {
    if (argc != 2 || !bounded_file(argv[1])) {
        std::fputs("Usage: windows-kernel-etl EXISTING_TRACE.etl (maximum 256 MiB)\n", stderr);
        return 2;
    }
    Capture capture;
    capture.facts.reserve(max_facts);
    EVENT_TRACE_LOGFILEW log{};
    log.LogFileName = argv[1];
    log.ProcessTraceMode = PROCESS_TRACE_MODE_EVENT_RECORD | PROCESS_TRACE_MODE_RAW_TIMESTAMP;
    log.EventRecordCallback = receive;
    log.BufferCallback = keep_reading;
    log.Context = &capture;

    auto handle = OpenTraceW(&log);
    if (handle == INVALID_PROCESSTRACE_HANDLE) {
        std::fprintf(stderr, "OpenTraceW failed: %lu\n", GetLastError());
        return 1;
    }
    const auto status = ProcessTrace(&handle, 1, nullptr, nullptr);
    CloseTrace(handle);
    const auto& header = log.LogfileHeader;
    if (capture.invalid) {
        std::fprintf(stderr, "Unsupported or unbounded kernel event (opcode=%u version=%u).\n",
                     capture.bad_opcode, capture.bad_version);
        return 1;
    }
    if (status != ERROR_SUCCESS || log.EventsLost || header.EventsLost || header.BuffersLost ||
        header.ReservedFlags != 1 || header.PerfFreq.QuadPart <= 0 || capture.first >= capture.last) {
        std::fprintf(stderr, "Expected a complete nonempty QPC ETL (ProcessTrace=%lu).\n", status);
        return 1;
    }
    std::stable_sort(capture.facts.begin(), capture.facts.end(),
                     [](const Fact& a, const Fact& b) { return a.qpc < b.qpc; });
    write_json(capture, header);
    return std::fflush(stdout) == 0 ? 0 : 1;
}
