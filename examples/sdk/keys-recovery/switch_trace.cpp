// Build with clock_recovery.cpp /DKEYS_SWITCH_TRACE. Keep only the host thread.
#define NOMINMAX
#include <windows.h>
#include <evntrace.h>
#include <evntcons.h>
#include <cstdio>
#include <cstring>
#include <thread>
#include <vector>
#pragma comment(lib,"advapi32.lib")
#pragma comment(lib,"ole32.lib")

int keysMain(int, char**);
namespace {
constexpr GUID threadProvider{0x3d6fa8d1,0xfe05,0x11d0,{0x9d,0xda,0,0xc0,0x4f,0xd7,0xba,0x7c}};
struct Edge { LONGLONG tick; bool enter; };
std::vector<Edge> edges;
DWORD target;
bool invalid=false;

void WINAPI receive(EVENT_RECORD* record) {
    const auto& h=record->EventHeader;
    if (h.ProviderId!=threadProvider || h.EventDescriptor.Opcode!=36) return;
    DWORD ids[2]; // CSwitch NewThreadId, OldThreadId
    if (record->UserDataLength<sizeof(ids)) { invalid=true; return; }
    std::memcpy(ids,record->UserData,sizeof(ids));
    if (ids[0]!=target && ids[1]!=target) return;
    if (edges.size()==edges.capacity() || ids[0]==ids[1]) { invalid=true; return; }
    edges.push_back({h.TimeStamp.QuadPart,ids[0]==target});
}
}

int main() {
    target=GetCurrentThreadId();
    edges.reserve(1000000);
    struct Properties { EVENT_TRACE_PROPERTIES props; wchar_t name[96]; } config{};
    auto& p=config.props;
    p.Wnode.BufferSize=sizeof(config);
    p.Wnode.Flags=WNODE_FLAG_TRACED_GUID;
    p.Wnode.ClientContext=1; // performance counter
    if (FAILED(CoCreateGuid(&p.Wnode.Guid))) return 1;
    p.LogFileMode=EVENT_TRACE_REAL_TIME_MODE | EVENT_TRACE_SYSTEM_LOGGER_MODE;
    p.EnableFlags=EVENT_TRACE_FLAG_CSWITCH;
    p.LoggerNameOffset=offsetof(Properties,name);
    p.BufferSize=256;
    p.MinimumBuffers=64;
    p.MaximumBuffers=256;
    p.FlushTimer=1;
    wchar_t name[96];
    swprintf_s(name,L"KeysSwitch_%lu",GetCurrentProcessId());
    TRACEHANDLE session{};
    ULONG error=StartTraceW(&session,name,&p);
    if (error) {
        std::fprintf(stderr,"StartTrace failed (%lu), no scheduler evidence\n",error);
        return 1;
    }
    EVENT_TRACE_LOGFILEW log{};
    log.LoggerName=name;
    log.ProcessTraceMode=PROCESS_TRACE_MODE_REAL_TIME | PROCESS_TRACE_MODE_EVENT_RECORD |
                         PROCESS_TRACE_MODE_RAW_TIMESTAMP;
    log.EventRecordCallback=receive;
    TRACEHANDLE reader=OpenTraceW(&log);
    ULONG result=ERROR_INVALID_HANDLE;
    int host=1;
    std::thread worker;
    LARGE_INTEGER hz{};
    try {
        if (reader!=INVALID_PROCESSTRACE_HANDLE && QueryPerformanceFrequency(&hz)) {
            worker=std::thread([&]{result=ProcessTrace(&reader,1,nullptr,nullptr);});
            Sleep(100);
            char app[]="clock_recovery", mode[]="--scheduler";
            char* args[]={app,mode,nullptr};
            host=keysMain(2,args);
            Sleep(100);
        }
    } catch (...) { host=1; }
    error=ControlTraceW(session,nullptr,&p,EVENT_TRACE_CONTROL_STOP);
    if (error && reader!=INVALID_PROCESSTRACE_HANDLE) CloseTrace(reader);
    if (worker.joinable()) worker.join();
    if (!error && reader!=INVALID_PROCESSTRACE_HANDLE) CloseTrace(reader);
    if (error || result || host || invalid || edges.empty() || p.EventsLost ||
        p.RealTimeBuffersLost || log.EventsLost) {
        std::fprintf(stderr,"incomplete capture: stop=%lu process=%lu host=%d edges=%zu\n",
                     error,result,host,edges.size());
        return 1;
    }
    FILE* file=nullptr;
    if (fopen_s(&file,"switches.tsv","w") || !file) return 1;
    std::fprintf(file,"tid\tqpc_hz\tqpc\tedge\n");
    for (auto edge : edges)
        std::fprintf(file,"%lu\t%lld\t%lld\t%s\n",target,hz.QuadPart,edge.tick,
                     edge.enter ? "in" : "out");
    const bool failed=std::ferror(file)!=0;
    return std::fclose(file) || failed;
}
