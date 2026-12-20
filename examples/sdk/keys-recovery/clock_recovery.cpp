#define NOMINMAX
#include <windows.h>
#include <mmdeviceapi.h>
#include <audioclient.h>
#include <wrl/client.h>
#include <ks.h>
#include <ksmedia.h>
#include <memory>
#include "fixture.hpp"
#pragma comment(lib,"ole32.lib")
#pragma comment(lib,"ksuser.lib")

using Microsoft::WRL::ComPtr;
constexpr UINT64 anchor=22000;
constexpr UINT32 rate=48000;
constexpr UINT32 block=480;

// Count only the interval observed with an empty queue. Never extrapolate Sleep.
static bool target(UINT64 first, UINT64 last, UINT64& resume) {
    if (last<=first || last-first>T::maxGap) return false;
    resume=anchor+(last-first);
    return true;
}

static int compareUntil(T& player, const std::vector<float>& reference, UINT64 end) {
    std::array<float,block> l{},r{};
    CHECK(player.position()<=end && end<=frames);
    while (player.position()<end) {
        const auto at=player.position();
        const auto n=std::min<UINT64>(block,end-at);
        CHECK(player.render(at,l.data(),r.data(),n)==R::ok);
        for (UINT64 i=0;i<n;++i)
            CHECK(l[i]==reference[2*(at+i)] && r[i]==reference[2*(at+i)+1]);
    }
    return 0;
}

// Only the timing probe goes to the endpoint. Audio comparisons stay in memory.
static int prime(IAudioRenderClient* sink, UINT32 capacity) {
    BYTE* data=nullptr;
    CHECK(sink->GetBuffer(capacity,&data)==S_OK);
    CHECK(sink->ReleaseBuffer(capacity,AUDCLNT_BUFFERFLAGS_SILENT)==S_OK);
    return 0;
}

using Clock=std::chrono::steady_clock;
using Time=Clock::time_point;
struct Playback {
    Time start,started,progress,lastPending,complete;
    UINT64 firstTicks=0;
    unsigned wakes=0;
};

static int drain(IAudioClient* client, IAudioClock* stream, UINT64 endTicks, Playback& sample,
                 HANDLE ready) {
    // A notification from before Stop must not count as a restart observation.
    if (ready) CHECK(ResetEvent(ready));
    sample.start=Clock::now();
    CHECK(client->Start()==S_OK);
    sample.started=Clock::now();
    sample.lastPending=sample.start;
    do {
        const auto poll=Clock::now();
        UINT32 queued=0;
        CHECK(client->GetCurrentPadding(&queued)==S_OK);
        UINT64 position=0;
        CHECK(stream->GetPosition(&position,nullptr)==S_OK && position<=endTicks);
        const auto observed=Clock::now();
        if (position && !sample.firstTicks) {
            sample.progress=observed;
            sample.firstTicks=position;
        }
        // Padding can reach zero while the final packet is still in flight.
        if (!queued && position==endTicks) {
            sample.complete=observed;
            return 0;
        }
        sample.lastPending=poll;
        if (ready) {
            CHECK(WaitForSingleObject(ready,1000)==WAIT_OBJECT_0);
            ++sample.wakes;
        } else Sleep(1);
    } while (Clock::now()-sample.start<std::chrono::seconds(1));
    return 1;
}

static int trial(IMMDevice* endpoint, const KeysHost& prepared,
                 const std::vector<T::Message>& events, const std::vector<float>& reference,
                 DWORD waitMs, bool timing, bool compare, bool eventDriven) {
    std::unique_ptr<void,decltype(&CloseHandle)> ready(
        eventDriven ? CreateEventW(nullptr,FALSE,FALSE,nullptr) : nullptr,CloseHandle);
    CHECK(!eventDriven || ready);
    ComPtr<IAudioClient> client;
    ComPtr<IAudioRenderClient> sink;
    ComPtr<IAudioClock> stream;
    ComPtr<IAudioClock2> device;
    CHECK(endpoint->Activate(__uuidof(IAudioClient),CLSCTX_ALL,nullptr,&client)==S_OK);
    WAVEFORMATEX* raw=nullptr;
    CHECK(client->GetMixFormat(&raw)==S_OK);
    std::unique_ptr<WAVEFORMATEX,decltype(&CoTaskMemFree)> fmt(raw,CoTaskMemFree);
    CHECK(raw->nSamplesPerSec==rate && raw->nChannels==2 && raw->wBitsPerSample==32);
    CHECK(raw->wFormatTag==WAVE_FORMAT_IEEE_FLOAT ||
          (raw->wFormatTag==WAVE_FORMAT_EXTENSIBLE && raw->cbSize>=22 &&
           reinterpret_cast<WAVEFORMATEXTENSIBLE*>(raw)->SubFormat==KSDATAFORMAT_SUBTYPE_IEEE_FLOAT));
    REFERENCE_TIME period=0;
    CHECK(client->GetDevicePeriod(&period,nullptr)==S_OK);
    const DWORD flags=eventDriven ? AUDCLNT_STREAMFLAGS_EVENTCALLBACK : 0;
    CHECK(client->Initialize(AUDCLNT_SHAREMODE_SHARED,flags,3*period,0,raw,nullptr)==S_OK);
    if (ready) CHECK(client->SetEventHandle(ready.get())==S_OK);
    UINT32 capacity=0;
    UINT64 frequency=0;
    CHECK(client->GetBufferSize(&capacity)==S_OK && capacity && capacity<=anchor);
    CHECK(client->GetService(IID_PPV_ARGS(&sink))==S_OK);
    CHECK(client->GetService(IID_PPV_ARGS(&stream))==S_OK);
    CHECK(stream.As(&device)==S_OK);
    CHECK(stream->GetFrequency(&frequency)==S_OK && frequency>0 && frequency%rate==0);
    const UINT64 endTicks=capacity*(frequency/rate);
    T player;
    CHECK(player.prepare(prepared,block,frames,events));
    CHECK(compareUntil(player,reference,anchor)==0);
    Playback initial{},restart{};
    CHECK(prime(sink.Get(),capacity)==0);
    CHECK(drain(client.Get(),stream.Get(),endTicks,initial,ready.get())==0);

    UINT64 before=0,after=0,first=0,last=0;
    CHECK(stream->GetPosition(&before,nullptr)==S_OK);
    CHECK(device->GetDevicePosition(&first,nullptr)==S_OK);
    Sleep(waitMs);
    CHECK(device->GetDevicePosition(&last,nullptr)==S_OK);
    CHECK(stream->GetPosition(&after,nullptr)==S_OK);
    UINT32 queued=0;
    CHECK(client->GetCurrentPadding(&queued)==S_OK && queued==0);
    const auto detected=Clock::now();
    CHECK(client->Stop()==S_OK);
    CHECK(before==after && before==endTicks);
    UINT64 resume=0;
    CHECK(target(first,last,resume));
    const auto begin=Clock::now();
    CHECK(player.recover(resume)==R::ok && player.position()==resume);
    const auto recovered=Clock::now();
    CHECK(client->Reset()==S_OK);
    UINT64 reset=0;
    CHECK(stream->GetPosition(&reset,nullptr)==S_OK && reset==0);
    CHECK(compareUntil(player,reference,resume+capacity)==0);
    CHECK(prime(sink.Get(),capacity)==0);
    CHECK(drain(client.Get(),stream.Get(),endTicks,restart,ready.get())==0);
    CHECK(client->Stop()==S_OK);
    UINT64 restarted=0;
    CHECK(stream->GetPosition(&restarted,nullptr)==S_OK && restarted==before);
    CHECK(compareUntil(player,reference,frames)==0);
    if (timing) {
        std::cout<<waitMs<<'\t'<<capacity<<'\t'<<first<<'\t'<<last<<'\t'<<resume;
        for (auto t : {initial.complete,detected,begin,recovered,restart.start,
                       restart.started,restart.progress,restart.complete})
            std::cout<<'\t'<<std::chrono::duration_cast<std::chrono::microseconds>(
                t-initial.lastPending).count();
        if (compare)
            std::cout<<'\t'<<(eventDriven ? "event" : "poll")<<'\t'<<frequency
                     <<'\t'<<restart.firstTicks<<'\t'<<initial.wakes<<'\t'<<restart.wakes;
        std::cout<<'\n';
        return 0;
    }
    std::cout<<"wait_ms="<<waitMs<<" capacity="<<capacity<<" frequency="<<frequency
             <<" stream="<<before<<".."<<after<<" device="<<first<<".."<<last<<'\n';
    std::cout<<"gap="<<last-first<<" resume="<<resume<<" suffix="<<frames-resume
             <<" max_abs_error=0 restarted_ticks="<<restarted<<'\n';
    return 0;
}

static int run(bool timing, bool compare) {
    UINT64 pos=0;
    CHECK(!target(5,5,pos) && !target(5,4,pos) && !target(5,6+T::maxGap,pos) && pos==0);
    CHECK(target(5,5+T::maxGap,pos) && pos==anchor+T::maxGap);
    KeysHost prepared;
    std::vector<T::Message> events;
    std::vector<float> reference;
    CHECK(loadFixture(prepared,events,reference)==0);
    ComPtr<IMMDeviceEnumerator> devices;
    ComPtr<IMMDevice> endpoint;
    CHECK(CoCreateInstance(__uuidof(MMDeviceEnumerator),nullptr,CLSCTX_ALL,
                           IID_PPV_ARGS(&devices))==S_OK);
    CHECK(devices->GetDefaultAudioEndpoint(eRender,eConsole,&endpoint)==S_OK);
    if (timing) {
        std::cout<<"wait_ms\tcapacity\tfirst\tlast\tresume\tempty_us\tdetect_us\tbegin_us"
                   "\trecovered_us\tstart_us\tstarted_us\tprogress_us\tcomplete_us";
        if (compare) std::cout<<"\tmode\tfrequency\tfirst_ticks\tinitial_wakes\trestart_wakes";
        std::cout<<'\n';
    }
    for (int i=0;i<(timing ? 10 : 1);++i)
        for (DWORD ms : {30,60,90})
            for (int j=0;j<(compare ? 2 : 1);++j) {
                const bool eventDriven=compare && (i+j)%2;
                CHECK(trial(endpoint.Get(),prepared,events,reference,ms,timing,compare,eventDriven)==0);
            }
    return 0;
}

int main(int argc,char** argv) {
    const bool compare=argc==2 && std::string(argv[1])=="--compare";
    CHECK(argc==1 || compare || (argc==2 && std::string(argv[1])=="--timing"));
    CHECK(SUCCEEDED(CoInitializeEx(nullptr,COINIT_MULTITHREADED)));
    const int result=run(argc==2,compare);
    CoUninitialize();
    return result;
}
