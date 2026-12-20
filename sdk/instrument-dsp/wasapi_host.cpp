#define NOMINMAX
#include <windows.h>
#include <mmdeviceapi.h>
#include <audioclient.h>
#include <wrl/client.h>
#include <ks.h>
#include <ksmedia.h>
#include <chrono>
#include <iomanip>
#include <iostream>
#include "host_score.hpp"
#pragma comment(lib,"ole32.lib")
#pragma comment(lib,"ksuser.lib")

using Microsoft::WRL::ComPtr;
using namespace playback;
#define TRY(x) do { const HRESULT status=(x); if (FAILED(status)) { \
    std::cerr << #x << " HRESULT " << std::hex << status << '\n'; return 1; } } while(false)

int exercise(int voices,bool starve) {
    ComPtr<IMMDeviceEnumerator> devices;
    ComPtr<IMMDevice> endpoint;
    ComPtr<IAudioClient> client;
    ComPtr<IAudioRenderClient> sink;
    TRY(CoCreateInstance(__uuidof(MMDeviceEnumerator),nullptr,CLSCTX_ALL,IID_PPV_ARGS(&devices)));
    TRY(devices->GetDefaultAudioEndpoint(eRender,eConsole,&endpoint));
    TRY(endpoint->Activate(__uuidof(IAudioClient),CLSCTX_ALL,nullptr,&client));
    WAVEFORMATEX* format=nullptr;
    TRY(client->GetMixFormat(&format));
    const int rate=static_cast<int>(format->nSamplesPerSec);
    const auto channels=format->nChannels;
    const bool floats=format->wFormatTag==WAVE_FORMAT_IEEE_FLOAT ||
        (format->wFormatTag==WAVE_FORMAT_EXTENSIBLE && format->cbSize>=22 &&
         reinterpret_cast<WAVEFORMATEXTENSIBLE*>(format)->SubFormat==KSDATAFORMAT_SUBTYPE_IEEE_FLOAT);
    if (!floats || format->wBitsPerSample!=32 || channels<2) {
        CoTaskMemFree(format);
        std::cerr << "Need float32 output with at least two channels\n"; return 2;
    }
    REFERENCE_TIME period=0;
    TRY(client->GetDevicePeriod(&period,nullptr));
    const auto frames=static_cast<UINT32>((period*rate+5000000)/10000000);
    const auto hr=client->Initialize(AUDCLNT_SHAREMODE_SHARED,AUDCLNT_STREAMFLAGS_EVENTCALLBACK,
                                     3*period,0,format,nullptr);
    CoTaskMemFree(format);
    TRY(hr);
    UINT32 capacity=0;
    TRY(client->GetBufferSize(&capacity));
    std::cout << "rate=" << rate << " frames=" << frames << " capacity=" << capacity
              << " channels=" << channels << " voices=" << voices << std::endl;
    if (!frames || frames>S::maxFrames || capacity<frames || !verify(rate,frames,voices)) return 3;
    Player player;
    if (!player.host.prepare({rate,frames,true})) return 4;
    // State loading and readback finish before the endpoint is started.
    std::string snapshot;
    using Transfer=instrument::StateTransfer;
    if (player.host.capture(snapshot)!=Transfer::Result::ok ||
        player.host.prepareState(rate,frames,snapshot,&Transfer::keys)!=Transfer::Result::ok) return 8;
    TRY(client->GetService(IID_PPV_ARGS(&sink)));
    HANDLE ready=CreateEventW(nullptr,FALSE,FALSE,nullptr);
    if (!ready) return 5;
    TRY(client->SetEventHandle(ready));
    BYTE* data=nullptr;
    TRY(sink->GetBuffer(capacity,&data));
    TRY(sink->ReleaseBuffer(capacity,AUDCLNT_BUFFERFLAGS_SILENT));
    using Clock=std::chrono::steady_clock;
    std::array<double,300> elapsed{};
    std::size_t empty=0,skipped=0,refills=0;
    UINT32 available=0;
    bool valid=true;
    bool delayed=false,observedGap=false,recovered=false;
    TRY(client->Start());
    for (std::size_t k=0;k<elapsed.size();) {
        // Refill all complete periods available at notification time. Bound
        // the burst by that snapshot even if the device consumes more audio.
        if (available<frames) {
            // Optional negative control outside the timed DSP call. Do not
            // enable this deliberate device starvation in normal playback.
            if (starve && k>=100 && !delayed) {
                delayed=true;
                Sleep(static_cast<DWORD>(1000ull*capacity/rate+60));
            }
            if (WaitForSingleObject(ready,2000)!=WAIT_OBJECT_0 || skipped>600) return 6;
            UINT32 queued=0;
            TRY(client->GetCurrentPadding(&queued));
            available=capacity-queued;
            if (available<frames) { ++skipped; continue; }
            if (!queued) ++empty;
            if (delayed && !queued) observedGap=true;
            if (observedGap && queued) recovered=true;
        } else ++refills;
        available-=frames;
        TRY(sink->GetBuffer(frames,&data));
        const auto begin=Clock::now();
        const bool ok=player.play(score(k,frames,voices,rate),frames);
        auto* out=reinterpret_cast<float*>(data);
        for (UINT32 i=0;i<frames;++i) {
            *out++=player.l[i]; *out++=player.r[i];
            for (unsigned ch=2;ch<channels;++ch) *out++=0;
        }
        const auto end=Clock::now();
        // Never play a test signal through a user's speakers.
        TRY(sink->ReleaseBuffer(frames,AUDCLNT_BUFFERFLAGS_SILENT));
        elapsed[k]=std::chrono::duration<double,std::micro>(end-begin).count();
        valid=valid && ok && player.valid(k,frames);
        ++k;
    }
    TRY(client->Stop());
    CloseHandle(ready);
    std::sort(elapsed.begin(),elapsed.end());
    const double budget=1e6*frames/rate;
    std::cout << std::fixed << std::setprecision(2) << "valid=" << valid << " budget=" << budget
              << " median=" << (elapsed[149]+elapsed[150])/2 << " p99=" << elapsed[296]
              << " max=" << elapsed.back() << " over=" << std::count_if(elapsed.begin(),elapsed.end(),
                    [=](double t){return t>budget;}) << " empty=" << empty << " skipped=" << skipped
              << " refills=" << refills << " forced=" << starve
              << " gap=" << observedGap << " resumed=" << recovered << std::endl;
    return valid && (!starve || (observedGap && recovered)) ? 0 : 7;
}
int main(int argc,char** argv) {
    const bool starve=argc==2 && std::string_view(argv[1])=="--starve";
    if (!starve && argc!=1) return 9;
    TRY(CoInitializeEx(nullptr,COINIT_MULTITHREADED));
    int result=exercise(8,starve);
    if (!result) result=exercise(32,starve);
    CoUninitialize();
    return result;
}
