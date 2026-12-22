// SPDX-License-Identifier: MIT
#define NOMINMAX
#include <windows.h>
#include <mmdeviceapi.h>
#include <audioclient.h>
#include <avrt.h>
#include "ping_insert.h"
#include <algorithm>
#include <chrono>
#include <cstdio>
#include <memory>
#include <stdexcept>
#include <string_view>
#include <vector>

namespace {
#define CHECK(x) do { if (!(x)) throw std::runtime_error(#x); } while(false)
#define HR(x) do { HRESULT hr=(x); if (FAILED(hr)) { std::fprintf(stderr,"%08lx ",(unsigned long)hr); CHECK(false && #x); } } while(false)
template<class T> struct Com {
    T* p{};
    ~Com() { if (p) p->Release(); }
    T* operator->() const { return p; }
};
struct Event {
    HANDLE h=CreateEventW(nullptr,FALSE,FALSE,nullptr);
    ~Event() { if (h) CloseHandle(h); }
};
using Clock=std::chrono::steady_clock;
using Change=portable_dsp_c_gain_event;
struct Fixture {
    unsigned hz,lag,length,pos=0;
    std::vector<float> source,expected,rendered;
    // The endpoint is interleaved. Only this host boundary packs planar output.
    bool planar;
    std::vector<float> left,right,out_l,out_r;
    Change changes[2];
    std::unique_ptr<ping_insert,decltype(&ping_destroy)> insert{nullptr,ping_destroy};

    Fixture(unsigned rate,unsigned capacity,bool split) : hz(rate),lag((hz+4)/8),length(2*hz),
        source(2*length),expected(2*length),rendered(2*length),
        planar(split),left(length),right(length),out_l(capacity),out_r(capacity),
        changes{{lag-32,1.f,64},{hz-16,.25f,64}} {
        ping_insert* handle=nullptr;
        CHECK(!ping_create(hz,capacity,&handle));
        insert.reset(handle);
        std::vector<float> send(2*length);
        for (unsigned i=0;i<length;++i) {
            if (i<hz+128) {
                source[2*i]=i==0 ? .5f : (int(i%31)-15)/256.f;
                source[2*i+1]=(int(i%17)-8)/128.f;
            }
            left[i]=source[2*i];
            right[i]=source[2*i+1];
            auto ramp=[i](unsigned start) { return i<start ? 0.f : std::min(64u,i-start+1)/64.f; };
            float wet=.5f+.5f*ramp(lag-32)-.75f*ramp(hz-16);
            for (unsigned j=2*i;j<2*i+2;++j) {
                const float echo=i<lag ? 0 : send[(j-2*lag)^1u];
                send[j]=source[j]+.5f*echo;
                expected[j]=(1-wet)*source[j]+wet*echo;
            }
        }
    }
    // No I/O, locks, dynamic storage, timers or device calls inside this path.
    bool process(float* dst,unsigned n) noexcept {
        if (!n || n>length-pos) return false;
        Change local[2];
        unsigned count=0;
        for (auto ev:changes) if (ev.frame_offset>=pos && ev.frame_offset<pos+n) {
            ev.frame_offset-=pos;
            local[count++]=ev;
        }
        if (planar) {
            const float* inputs[]={left.data()+pos,right.data()+pos};
            float* outputs[]={out_l.data(),out_r.data()};
            if (ping_process_planar(insert.get(),inputs,outputs,n,2,local,count)) return false;
            for (unsigned i=0;i<n;++i) {
                dst[2*i]=out_l[i];
                dst[2*i+1]=out_r[i];
            }
        } else {
            std::copy_n(source.data()+2*pos,2*n,dst);
            if (ping_process(insert.get(),dst,n,2*n,local,count)) return false;
        }
        std::copy_n(dst,2*n,rendered.data()+2*pos);
        pos+=n;
        return true;
    }
    void seek(unsigned target,unsigned capacity) {
        CHECK(target<length && !ping_reset(insert.get()));
        pos=0;
        std::vector<float> scratch(2*capacity);
        while (pos<target) CHECK(process(scratch.data(),std::min(capacity,target-pos)));
    }
};
void offline(unsigned hz,bool planar) {
    Fixture f(hz,1025,planar);
    constexpr unsigned sizes[]={1,7,64,127,256,511,1025};
    float block[2050];
    for (unsigned start:{0u,hz,f.lag,0u}) {
        f.seek(start,1025);
        float sentinel[]={.25f,-.25f,.5f,-.5f};
        Change bad[]={{0,1,8},{0,0,8}};
        auto* s=f.insert.get();
        CHECK(!ping_process(s,nullptr,0,0,nullptr,0));
        CHECK(ping_process(s,sentinel,2,4,bad,2)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(ping_process(s,sentinel,2,3,nullptr,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(ping_process(s,block,1026,2052,nullptr,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        bad[0].linear_gain=1.1f;
        CHECK(ping_process(s,sentinel,2,4,bad,1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(sentinel[0]==.25f && sentinel[1]==-.25f && sentinel[2]==.5f && sentinel[3]==-.5f);
        for (unsigned k=0;f.pos<f.length;++k)
            CHECK(f.process(block,std::min(f.length-f.pos,sizes[k%7])));
        CHECK(f.rendered==f.expected);
    }
    std::printf("offline planar=%d hz=%u lag=%u variable=ok invalid=ok reset=ok seek=ok\n",int(planar),hz,f.lag);
}

// Registration applies only to the servicing thread, never to the device.
struct AudioTask {
    HANDLE handle=nullptr;
    explicit AudioTask(bool enable) {
        if (enable) {
            DWORD index=0;
            handle=AvSetMmThreadCharacteristicsW(L"Audio",&index);
            CHECK(handle);
        }
    }
    void finish() {
        if (handle) {
            CHECK(AvRevertMmThreadCharacteristics(handle));
            handle=nullptr;
        }
    }
    ~AudioTask() { if (handle) AvRevertMmThreadCharacteristics(handle); }
};
void device(bool planar,bool mmcss) {
    Event ready;
    CHECK(ready.h);
    Com<IMMDeviceEnumerator> devices;
    Com<IMMDevice> endpoint;
    Com<IAudioClient> client;
    Com<IAudioRenderClient> sink;
    Com<IAudioStreamVolume> volume;
    HR(CoCreateInstance(__uuidof(MMDeviceEnumerator),nullptr,CLSCTX_ALL,IID_PPV_ARGS(&devices.p)));
    HR(devices->GetDefaultAudioEndpoint(eRender,eConsole,&endpoint.p));
    HR(endpoint->Activate(__uuidof(IAudioClient),CLSCTX_ALL,nullptr,(void**)&client.p));
    WAVEFORMATEX* raw=nullptr;
    HR(client->GetMixFormat(&raw));
    std::unique_ptr<WAVEFORMATEX,decltype(&CoTaskMemFree)> fmt(raw,CoTaskMemFree);
    const unsigned hz=raw->nSamplesPerSec;
    CHECK(hz==44100 || hz==48000);
    WAVEFORMATEX stereo{WAVE_FORMAT_IEEE_FLOAT,2,hz,8*hz,8,32,0};
    REFERENCE_TIME period=0;
    HR(client->GetDevicePeriod(&period,nullptr));
    HR(client->Initialize(AUDCLNT_SHAREMODE_SHARED,AUDCLNT_STREAMFLAGS_EVENTCALLBACK |
        AUDCLNT_STREAMFLAGS_AUTOCONVERTPCM,3*period,0,&stereo,nullptr));
    UINT32 capacity=0;
    HR(client->GetBufferSize(&capacity));
    HR(client->SetEventHandle(ready.h));
    HR(client->GetService(IID_PPV_ARGS(&sink.p)));
    HR(client->GetService(IID_PPV_ARGS(&volume.p)));
    const float mute[2]={0,0};
    HR(volume->SetAllVolumes(2,mute));
    Fixture f(hz,capacity,planar);
    std::puts("hz,capacity,start,frames,calls,min_n,max_n,peak_dsp_us,peak_service_us,block_overruns,empty_queue,padding_overruns");
    for (unsigned start:{0u,hz,f.lag}) {
        f.seek(start,capacity);
        BYTE* data=nullptr;
        HR(sink->GetBuffer(capacity,&data));
        HR(sink->ReleaseBuffer(capacity,AUDCLNT_BUFFERFLAGS_SILENT));
        unsigned calls=0,lo=capacity,hi=0,over=0,empty=0,late=0;
        double peak=0,service=0;
        AudioTask task(mmcss);
        HR(client->Start());
        while (f.pos<f.length) {
            CHECK(WaitForSingleObject(ready.h,2000)==WAIT_OBJECT_0);
            UINT32 padding=0;
            HR(client->GetCurrentPadding(&padding));
            CHECK(padding<=capacity);
            const unsigned n=std::min(capacity-padding,f.length-f.pos);
            if (!n) continue;
            const auto begin=Clock::now();
            HR(sink->GetBuffer(n,&data));
            const auto before=Clock::now();
            const bool ok=f.process(reinterpret_cast<float*>(data),n);
            const auto after=Clock::now();
            HR(sink->ReleaseBuffer(n,ok ? 0 : AUDCLNT_BUFFERFLAGS_SILENT));
            const double us=std::chrono::duration<double,std::micro>(after-before).count();
            const double total=std::chrono::duration<double,std::micro>(Clock::now()-begin).count();
            CHECK(ok);
            peak=std::max(peak,us);
            service=std::max(service,total);
            lo=std::min(lo,n);
            hi=std::max(hi,n);
            over+=us*hz>1e6*n;
            empty+=padding==0;
            late+=padding && total*hz>1e6*padding;
            ++calls;
        }
        HR(client->Stop());
        task.finish();
        HR(client->Reset());
        CHECK(f.rendered==f.expected);
        std::printf("%u,%u,%u,%u,%u,%u,%u,%.3f,%.3f,%u,%u,%u\n",hz,capacity,start,
                    f.length-start,calls,lo,hi,peak,service,over,empty,late);
    }
}
}
int main(int argc,char** argv) try {
    if (argc==1) {
        for (bool planar:{false,true}) for (unsigned hz:{44100u,48000u}) offline(hz,planar);
        return 0;
    }
    const bool mmcss=argc==2 && std::string_view(argv[1])=="--wasapi-planar-mmcss";
    const bool planar=mmcss || (argc==2 && std::string_view(argv[1])=="--wasapi-planar");
    CHECK(argc==2 && (planar || std::string_view(argv[1])=="--wasapi"));
    HR(CoInitializeEx(nullptr,COINIT_MULTITHREADED));
    struct Cleanup { ~Cleanup(){ CoUninitialize(); } } cleanup;
    device(planar,mmcss);
    return 0;
} catch (const std::exception& e) {
    std::fprintf(stderr,"%s\n",e.what());
    return 1;
}
