// SPDX-License-Identifier: MIT
// Controlled user-provider ETW events for the wait and I/O attribution example.
#define NOMINMAX
#include <windows.h>
#include <evntrace.h>
#include <evntcons.h>
#include <evntprov.h>

#include <array>
#include <cstddef>
#include <cstdio>
#include <cwchar>
#include <thread>

namespace {
constexpr GUID provider{0x6ea739ea, 0x4011, 0x4a6c, {0x98, 0xdc, 0x20, 0x53, 0x5e, 0xf6, 0x1f, 0xa4}};
struct SessionProperties {
    EVENT_TRACE_PROPERTIES props{};
    wchar_t name[128]{};
    wchar_t output[1024]{};
};
struct Point {
    USHORT id;
    DWORD thread;
    LONGLONG tick;
};
struct Controls {
    LARGE_INTEGER wait_start{}, wait_end{}, read_start{}, read_end{};
    DWORD thread{};
};
struct Capture {
    std::array<Point, 12> points{};
    std::size_t used{};
    bool invalid{};
};

void WINAPI on_event(EVENT_RECORD* record) {
    const auto& header = record->EventHeader;
    if (!IsEqualGUID(header.ProviderId, provider) || header.ProcessId != GetCurrentProcessId()) return;
    auto& capture = *static_cast<Capture*>(record->UserContext);
    if (capture.used == capture.points.size() || header.EventDescriptor.Version != 0 || record->UserDataLength != 0) {
        capture.invalid = true;
        return;
    }
    capture.points[capture.used++] = {header.EventDescriptor.Id, header.ThreadId, header.TimeStamp.QuadPart};
}

bool mark(REGHANDLE writer, USHORT id) {
    EVENT_DESCRIPTOR descriptor{};
    descriptor.Id = id;
    return EventWrite(writer, &descriptor, 0, nullptr) == ERROR_SUCCESS;
}

bool wait_control(REGHANDLE writer, USHORT start) {
    HANDLE signal = CreateEventW(nullptr, TRUE, FALSE, nullptr);
    if (!signal) return false;
    const bool success = mark(writer, start) && WaitForSingleObject(signal, 2) == WAIT_TIMEOUT
        && mark(writer, static_cast<USHORT>(start + 1));
    CloseHandle(signal);
    return success;
}

bool read_control(REGHANDLE writer, USHORT start, const wchar_t* file) {
    HANDLE input = CreateFileW(file, GENERIC_READ, FILE_SHARE_READ, nullptr, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, nullptr);
    if (input == INVALID_HANDLE_VALUE) return false;
    char byte{};
    DWORD count{};
    const bool success = mark(writer, start) && ReadFile(input, &byte, 1, &count, nullptr)
        && count == 1 && mark(writer, static_cast<USHORT>(start + 1));
    CloseHandle(input);
    return success;
}

bool exercise(const wchar_t* file, Controls& controls) {
    REGHANDLE writer{};
    if (EventRegister(&provider, nullptr, nullptr, &writer) != ERROR_SUCCESS) return false;
    controls.thread = GetCurrentThreadId();
    bool ok = QueryPerformanceCounter(&controls.wait_start) && wait_control(writer, 1)
        && QueryPerformanceCounter(&controls.wait_end) && QueryPerformanceCounter(&controls.read_start)
        && read_control(writer, 3, file) && QueryPerformanceCounter(&controls.read_end)
        && mark(writer, 5) && wait_control(writer, 7) && read_control(writer, 9, file);
    if (ok) {
        bool read_on_worker{};
        try {
            std::thread worker([&] { read_on_worker = read_control(writer, 11, file); });
            worker.join();
        } catch (...) {
            read_on_worker = false;
        }
        ok = read_on_worker && mark(writer, 6);
    }
    return EventUnregister(writer) == ERROR_SUCCESS && ok;
}
}  // namespace

int wmain(int argc, wchar_t** argv) {
    if (argc != 3 || std::wcslen(argv[1]) >= 1024 || GetFileAttributesW(argv[1]) != INVALID_FILE_ATTRIBUTES) {
        std::fputs("Usage: windows-wait-etw NEW_OUTPUT.etl CONTROL_INPUT\n", stderr);
        return 2;
    }
    wchar_t session_name[128]{};
    std::swprintf(session_name, std::size(session_name), L"OSTF-Controlled-Wait-%lu-%llu",
                  GetCurrentProcessId(), GetTickCount64());
    SessionProperties buffer{};
    auto& props = buffer.props;
    props.Wnode.BufferSize = sizeof(buffer);
    props.Wnode.Flags = WNODE_FLAG_TRACED_GUID;
    props.Wnode.ClientContext = 1;
    props.BufferSize = 64;
    props.MinimumBuffers = 4;
    props.MaximumBuffers = 16;
    props.MaximumFileSize = 4;
    props.LogFileMode = EVENT_TRACE_FILE_MODE_SEQUENTIAL;
    props.LoggerNameOffset = offsetof(SessionProperties, name);
    props.LogFileNameOffset = offsetof(SessionProperties, output);
    wcscpy_s(buffer.output, argv[1]);
    TRACEHANDLE session{};
    ULONG status = StartTraceW(&session, session_name, &props);
    if (status != ERROR_SUCCESS) {
        std::fprintf(stderr, "StartTraceW: %lu\n", status);
        return 1;
    }
    const auto pid = GetCurrentProcessId();
    EVENT_FILTER_DESCRIPTOR filter{};
    filter.Ptr = reinterpret_cast<ULONGLONG>(&pid);
    filter.Size = sizeof(pid);
    filter.Type = EVENT_FILTER_TYPE_PID;
    ENABLE_TRACE_PARAMETERS parameters{};
    parameters.Version = ENABLE_TRACE_PARAMETERS_VERSION_2;
    parameters.EnableFilterDesc = &filter;
    parameters.FilterDescCount = 1;
    const ULONG enable = EnableTraceEx2(session, &provider, EVENT_CONTROL_CODE_ENABLE_PROVIDER,
                                        TRACE_LEVEL_VERBOSE, 0, 0, 1000, &parameters);
    LARGE_INTEGER start{}, end{}, frequency{};
    Controls controls{};
    const bool ok = enable == ERROR_SUCCESS && QueryPerformanceFrequency(&frequency)
        && QueryPerformanceCounter(&start) && exercise(argv[2], controls) && QueryPerformanceCounter(&end);
    status = ControlTraceW(session, session_name, &props, EVENT_TRACE_CONTROL_STOP);
    if (!ok || status || props.EventsLost || props.LogBuffersLost) {
        std::fprintf(stderr, "ETW control or collection failed (enable=%lu stop=%lu eventsLost=%lu buffersLost=%lu).\n",
                     enable, status, props.EventsLost, props.LogBuffersLost);
        return 1;
    }
    Capture capture{};
    EVENT_TRACE_LOGFILEW log{};
    log.LogFileName = argv[1];
    log.ProcessTraceMode = PROCESS_TRACE_MODE_EVENT_RECORD | PROCESS_TRACE_MODE_RAW_TIMESTAMP;
    log.EventRecordCallback = on_event;
    log.Context = &capture;
    auto handle = OpenTraceW(&log);
    if (handle == INVALID_PROCESSTRACE_HANDLE) {
        std::fprintf(stderr, "OpenTraceW: %lu\n", GetLastError());
        return 1;
    }
    status = ProcessTrace(&handle, 1, nullptr, nullptr);
    CloseTrace(handle);
    if (status || capture.invalid || capture.used != capture.points.size() || log.EventsLost
        || log.LogfileHeader.ReservedFlags != 1 || log.LogfileHeader.PerfFreq.QuadPart != frequency.QuadPart) {
        std::fprintf(stderr, "Unexpected ETW event count, loss or clock (status=%lu events=%zu).\n", status, capture.used);
        return 1;
    }
    std::printf("{\"clock\":\"windows-qpc\",\"frequencyHz\":%lld,\"processId\":%lu,"
                "\"startQpc\":%lld,\"endQpc\":%lld,\"lostEvents\":%lu,\"lostBuffers\":%lu,"
                "\"controls\":{\"threadId\":%lu,\"wait\":[%lld,%lld],\"file-io\":[%lld,%lld]},\"markers\":[",
                frequency.QuadPart, GetCurrentProcessId(), start.QuadPart, end.QuadPart,
                props.EventsLost, props.LogBuffersLost, controls.thread, controls.wait_start.QuadPart,
                controls.wait_end.QuadPart, controls.read_start.QuadPart, controls.read_end.QuadPart);
    for (std::size_t i = 0; i < capture.used; ++i) {
        const auto& point = capture.points[i];
        std::printf("%s[%u,%lu,%lld]", i != 0 ? "," : "", static_cast<unsigned>(point.id), point.thread, point.tick);
    }
    std::puts("]}");
}
