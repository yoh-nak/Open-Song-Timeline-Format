// Instrument probe only. Shared render events, never capture or change endpoint settings.
#include "clap_mix_timeline.hpp"
#include <avrt.h>
#pragma comment(lib,"avrt.lib")
#include <mmdeviceapi.h>
#include <audioclient.h>
#include <wrl/client.h>
#pragma comment(lib,"ole32.lib")

#define DEVICE_OK(call) do { const HRESULT hr_=(call); if (FAILED(hr_)) { \
    std::cerr<<#call<<" failed 0x"<<std::hex<<hr_<<std::dec<<"\n"; return 1; } } while(0)

// Split one WASAPI packet without changing event order or the host buffer.
static clap_process_status process_slices(const clap_plugin_t *p,const clap_process_t &packet,
                                          const Queue &input,Queue &part,unsigned limit,Automation *batch,bool variable=false) {
    size_t next=0;
    unsigned index=variable ? unsigned(packet.steady_time/480%8) : 0;
    for (unsigned at=0;at<packet.frames_count;) {
        auto call=packet;
        call.frames_count=variable ? mix_width(index++,packet.frames_count-at,limit)
                                   : std::min(limit,packet.frames_count-at);
        if (call.steady_time>=0) call.steady_time+=at;
        auto bus=packet.audio_outputs[0];
        float *planes[]={bus.data32[0]+at,bus.data32[1]+at};
        bus.data32=planes;
        bus.constant_mask=0;
        call.audio_outputs=&bus;
        part.items.clear();
        while (next<input.items.size() && input.items[next].header.time<at+call.frames_count) {
            auto event=input.items[next++];
            event.header.time-=at;
            part.items.push_back(event);
        }
        call.in_events=&part.api;
        if (batch && at+call.frames_count==packet.frames_count) {
            // This fixture reserves the final slice exclusively for automation.
            if (!part.items.empty()) return CLAP_PROCESS_ERROR;
            for (auto &v:batch->values) v.header.time=call.frames_count-1;
            call.in_events=&batch->in;
        }
        const auto result=p->process(p,&call);
        if (result!=CLAP_PROCESS_CONTINUE) return result;
        at+=call.frames_count;
    }
    return next==input.items.size() ? CLAP_PROCESS_CONTINUE : CLAP_PROCESS_ERROR;
}

// Each 32-packet cycle uses two voices per channel. The offline reference
// emits only program and key events, delaying key-up until the last pedal lifts.
static void pedal_events(Queue &q,unsigned n,unsigned packet,bool reference) {
    q.items.clear();
    const unsigned phase=packet%32;
    const auto boundary=std::min(128u,n-1);
    for (int c=0;c<16;++c) {
        const int key=48+c;
        const int later=(c&1) ? key : key+12;
        const bool sustain=(c&2)!=0;
        switch (phase) {
        case 0:
            q.add(0,192+c,(c+packet/32)%4);
            q.add(0,144+c,key,100);
            break;
        case 1: if (!reference) q.add(boundary,176+c,66,64); break;
        case 2: if (!reference) q.add(n-1,128+c,key); break;
        case 3: q.add(0,144+c,later,85); break;
        case 4: if (!reference) q.add(n/2,176+c,66,127); break;
        case 5: if (!(c&1)) q.add(n-1,128+c,later); break;
        case 8: if (!reference && sustain) q.add(0,176+c,64,127); break;
        case 10:
            if (!reference) q.add(boundary,176+c,66,63);
            else if (!sustain) q.add(boundary,128+c,key);
            break;
        case 14:
            if (sustain) {
                if (reference) q.add(n-1,128+c,key);
                else q.add(n-1,176+c,64,0);
            }
            break;
        case 16: if (c&1) q.add(n/2,128+c,later); break;
        }
    }
}

#include "clap_tracks.hpp"
#include "clap_parallel.hpp"
#include "clap_mix.hpp"
enum class Workload { standard, pedals, tracks, reroute, automated, recover, recoveryFail, restartLoop, retained, parallel, mix, mixControls, mixFades, mixPan, mixBlocks, mixSeek };

static int device_run(const clap_plugin_t *p,clap_process_t &b,Queue &q,bool mmcss,bool sustained,
                      bool periodic,bool sliced,Workload workload,unsigned requested,
                      const clap_plugin_factory_t *factory,const clap_host_t *host,const char *id) {
    const bool pedals=workload==Workload::pedals;
    const bool parallel=workload==Workload::parallel;
    const bool retained=parallel || workload==Workload::retained;
    const bool loop=retained || workload==Workload::restartLoop;
    const auto requestedFault=workload==Workload::recover ? RouteFault::partial :
        workload==Workload::recoveryFail ? RouteFault::rollback : RouteFault::none;
    const bool automated=loop || requestedFault!=RouteFault::none || workload==Workload::automated;
    const bool reroute=automated || workload==Workload::reroute;
    const bool seek=workload==Workload::mixSeek;
    const bool variable=seek || workload==Workload::mixBlocks;
    const bool panning=variable || workload==Workload::mixPan;
    const unsigned fade=panning || workload==Workload::mixFades ? 128u : 0u;
    const bool controlled=fade || workload==Workload::mixControls;
    const bool mixing=controlled || workload==Workload::mix;
    const bool measureThread=automated || mixing;
    const bool tracks=mixing || workload==Workload::tracks;
    using Microsoft::WRL::ComPtr;
    DEVICE_OK(CoInitializeEx(nullptr,COINIT_MULTITHREADED));
    struct Apartment { ~Apartment(){CoUninitialize();} } apartment;
    struct Signal {
        HANDLE value=CreateEventW(nullptr,FALSE,FALSE,nullptr);
        ~Signal(){if (value) CloseHandle(value);}
    } signal;
    CHECK(signal.value);
    ComPtr<IMMDeviceEnumerator> devices;
    ComPtr<IMMDevice> endpoint;
    ComPtr<IAudioClient> stream;
    ComPtr<IAudioRenderClient> render;
    DEVICE_OK(CoCreateInstance(__uuidof(MMDeviceEnumerator),nullptr,CLSCTX_ALL,IID_PPV_ARGS(&devices)));
    DEVICE_OK(devices->GetDefaultAudioEndpoint(eRender,eConsole,&endpoint));
    DEVICE_OK(endpoint->Activate(__uuidof(IAudioClient),CLSCTX_ALL,nullptr,
                                 reinterpret_cast<void**>(stream.GetAddressOf())));
    WAVEFORMATEX *mix=nullptr;
    DEVICE_OK(stream->GetMixFormat(&mix));
    std::cout<<"mix "<<mix->nSamplesPerSec<<" Hz "<<mix->nChannels<<" channels\n";
    CoTaskMemFree(mix);
    WAVEFORMATEX format{WAVE_FORMAT_IEEE_FLOAT,2,48000,48000*8,8,32,0};
    if (periodic) {
        ComPtr<IAudioClient3> client;
        DEVICE_OK(stream.As(&client));
        UINT32 normal=0,step=0,minimum=0,maximum=0;
        DEVICE_OK(client->GetSharedModeEnginePeriod(&format,&normal,&step,&minimum,&maximum));
        std::cout<<"48 kHz engine frames default/step/min/max "<<normal<<"/"<<step
                 <<"/"<<minimum<<"/"<<maximum<<"\n";
        CHECK(step && minimum && minimum<=maximum);
        if (!requested) requested=minimum;
        if (requested<minimum || requested>maximum || requested%step) {
            std::cerr<<"unsupported shared period "<<requested<<" frames\n";
            return 2;
        }
        DEVICE_OK(client->InitializeSharedAudioStream(AUDCLNT_STREAMFLAGS_EVENTCALLBACK,requested,&format,nullptr));
        UINT32 current=0;
        WAVEFORMATEX *actual=nullptr;
        DEVICE_OK(client->GetCurrentSharedModeEnginePeriod(&actual,&current));
        const auto rate=actual->nSamplesPerSec;
        CoTaskMemFree(actual);
        std::cout<<"active engine "<<rate<<" Hz "<<current<<" frames\n";
        CHECK(rate==48000 && current==requested);
    } else DEVICE_OK(stream->Initialize(AUDCLNT_SHAREMODE_SHARED,
        AUDCLNT_STREAMFLAGS_EVENTCALLBACK|AUDCLNT_STREAMFLAGS_AUTOCONVERTPCM|
        AUDCLNT_STREAMFLAGS_NOPERSIST,0,0,&format,nullptr));
    DEVICE_OK(stream->SetEventHandle(signal.value));
    DEVICE_OK(stream->GetService(IID_PPV_ARGS(&render)));
    UINT32 capacity=0;
    DEVICE_OK(stream->GetBufferSize(&capacity));
    CHECK(capacity && capacity<=8192);
    REFERENCE_TIME period=0;
    DEVICE_OK(stream->GetDevicePeriod(&period,nullptr));
    std::cout<<"capacity "<<capacity<<" default period us "<<period/10.<<"\n";
    // GetThreadTimes is sampled across a complete pass. Its accounting
    // granularity is unsuitable for individual sub-millisecond callbacks.
    auto cpu_time=[](ULONG64 &ticks) {
        FILETIME created,exited,kernel,user;
        if (!GetThreadTimes(GetCurrentThread(),&created,&exited,&kernel,&user)) return false;
        auto value=[](FILETIME t){return (ULONG64(t.dwHighDateTime)<<32) | t.dwLowDateTime;};
        ticks=value(kernel)+value(user);
        return true;
    };
    struct Row { UINT32 frames,padding; double interval,process,submit,peak,after_pad; ULONG64 cycles; size_t events; double wait_us,pass_cpu_us,restart_us,transfer_us; int64_t sampleTime; unsigned controls,muted,panChanges; float leftPeak,rightPeak; unsigned blocks,automationFrame; };
    const bool compare=sustained || sliced;
    const unsigned count=loop ? 32 : sustained ? 12000 : (sliced && !reroute ? 1024 : 512);
    const unsigned passes=loop ? 201 : compare && !reroute ? 1 : 2;
    const unsigned firstChange=loop ? 7 : 255;
    const unsigned lastChange=count-1;
    const unsigned eventOffset=loop ? 480 : 0;
    struct Route {
        unsigned shift=0;
        bool recovered=false;
        unsigned peerCycles[2]{};
        double stopReset=0,detach=0,prepare=0,start=0,revert=0,pluginStop=0;
    };
    std::vector<Route> routes(passes);
    std::vector<RoutePair> records(loop ? passes : 0);
    std::vector<Row> rows(passes*count);
    // Pre-touch the stereo capture before Start. Limit storage to 128 MiB.
    const size_t samples=compare ? rows.size()*capacity*2 : 0;
    CHECK(samples<=128u*1024*1024/sizeof(float));
    std::vector<float> captured(samples);
    size_t written=0;
    Queue part;
    part.items.reserve(48);
    q.items.reserve(48);
    LARGE_INTEGER hz;
    CHECK(QueryPerformanceFrequency(&hz));
    unsigned full=0;
    LARGE_INTEGER stopped{},transfer_begin{},transfer_end{},restarted{};
    LARGE_INTEGER resetDone{},starting{},revertBegin{},revertEnd{},pluginBegin{};
    unsigned shift=0;
    RouteValues original{};
    Automation changes[2];
    if (automated) {
        route_params(changes[0],automation_targets(1),0);
        route_params(changes[1],automation_targets(2),0);
    }
    HostMix hostMix;
    MixTimeline timeline;
    if (seek) CHECK(timeline.prepare(15360,mixControls,unsigned(std::size(mixControls)),
                                     panEvents,unsigned(std::size(panEvents))));
    unsigned blocks=0;
    StereoPan pan;
    if (panning && !variable) CHECK(pan.prepare(panEvents,unsigned(std::size(panEvents)),15360));
    MixAutomation mixer;
    if (controlled && !variable) CHECK(mixer.prepare(mixControls,unsigned(std::size(mixControls)),15360,fade));
    MixBus buses[2];
    if (mixing) {
        CHECK(buses[0].prepare(factory,host,id,capacity,requested,false));
        CHECK(buses[1].prepare(factory,host,id,capacity,requested,true));
    }
    std::vector<ParallelPeer> peers(parallel ? 2 : 0);
    if (parallel) {
        CHECK(peers[0].prepare(factory,host,id,"setup.bin"));
        CHECK(peers[1].prepare(factory,host,id,"rotated.bin"));
        CHECK(peers[0].initial.bytes!=peers[1].initial.bytes && peers[0].reference!=peers[1].reference);
        for (auto &peer:peers) peer.start();
    }
    // Registration belongs to this host thread only. Undo it even on probe errors.
    struct Registration {
        HANDLE task=nullptr;
        ~Registration(){ if (task) AvRevertMmThreadCharacteristics(task); }
    } registration;
    for (unsigned pass=0;pass<passes;++pass) {
        if (pass || reroute) {
            if (loop && pass) CHECK(QueryPerformanceCounter(&pluginBegin));
            p->stop_processing(p);
            bool loaded;
            if (automated && pass) {
                CHECK(QueryPerformanceCounter(&transfer_begin));
                const auto fault=loop && pass%2==0 ? RouteFault::partial : requestedFault;
                const auto result=move_route(p,original,fault,shift,loop ? &records[pass] : nullptr);
                CHECK(QueryPerformanceCounter(&transfer_end));
                const bool recovered=result==RouteResult::recovered;
                if (!recovered) shift=(shift+5)%16;
                routes[pass]={shift,recovered};
                loaded=result!=RouteResult::failed && ((fault==RouteFault::none && (!loop || !recovered)) ||
                    (fault==RouteFault::partial && recovered));
            } else loaded=!reroute || load_route(p,pass ? "rotated.bin" : "setup.bin");
            // Return to the caller's active processing state even on load failure.
            CHECK(p->start_processing(p));
            CHECK(loaded);
        }
        p->reset(p);
        if (reroute && !automated) {
            shift=pass*5;
            routes[pass].shift=shift;
        }
        if (reroute) {
            RouteValues actual{};
            CHECK(read_route(p,shift,actual));
            if (!pass) original=actual;
            else CHECK(actual==original);
        }
        BYTE *data=nullptr;
        DEVICE_OK(render->GetBuffer(capacity,&data));
        DEVICE_OK(render->ReleaseBuffer(capacity,AUDCLNT_BUFFERFLAGS_SILENT));
        CHECK(ResetEvent(signal.value));
        if (mmcss && !registration.task) {
            DWORD index=0;
            registration.task=AvSetMmThreadCharacteristicsW(L"Audio",&index);
            CHECK(registration.task);
        }
        if (loop && pass) CHECK(QueryPerformanceCounter(&starting));
        unsigned beforeCycles[2]{};
        if (parallel) for (unsigned k=0;k<2;++k) beforeCycles[k]=peers[k].cycles.load();
        DEVICE_OK(stream->Start());
        if (automated && pass) CHECK(QueryPerformanceCounter(&restarted));
        ULONG64 cpu_begin=0,cpu_end=0;
        if (measureThread) CHECK(cpu_time(cpu_begin));
        LARGE_INTEGER prev{},waiting{};
        LONGLONG wait_ticks=0;
        for (unsigned i=0;i<count;) {
            if (measureThread) CHECK(QueryPerformanceCounter(&waiting));
            CHECK(WaitForSingleObject(signal.value,2000)==WAIT_OBJECT_0);
            LARGE_INTEGER wake,start,end,sent;
            CHECK(QueryPerformanceCounter(&wake));
            if (measureThread) wait_ticks+=wake.QuadPart-waiting.QuadPart;
            UINT32 pad=0;
            DEVICE_OK(stream->GetCurrentPadding(&pad));
            CHECK(pad<=capacity);
            if (pad==capacity) { CHECK(++full<=2*count); continue; }
            LARGE_INTEGER sampled;
            CHECK(QueryPerformanceCounter(&sampled));
            const UINT32 n=capacity-pad;
            if (reroute) route_events(q,n,eventOffset+i,shift);
            else if (tracks) { CHECK(track_events(q,n,i)); }
            else if (pedals) pedal_events(q,n,i,false);
            else block_events(q,n,i+64);
            if (mixing) {
                pedal_events(buses[0].events,n,i,false);
                route_events(buses[1].events,n,i%32,0);
                b.steady_time=int64_t(written/2);
            }
            b.frames_count=n;
            ULONG64 before,after;
            CHECK(QueryThreadCycleTime(GetCurrentThread(),&before));
            CHECK(QueryPerformanceCounter(&start));
            Automation *batch=automated && !pass && (i==firstChange || i==lastChange) ? &changes[i==lastChange] : nullptr;
            const unsigned automationFrame=seek ? automation_frame(i) : unsigned(written/2);
            if (seek) {
                CHECK(n==480);
                if (i%4==0) CHECK(timeline.restore(automationFrame,hostMix));
            }
            auto result=sliced ? process_slices(p,b,q,part,requested,batch,variable) : p->process(p,&b);
            if (mixing && result==CLAP_PROCESS_CONTINUE)
                CHECK(mix_packet(buses,b,part,requested,controlled ? &mixer : nullptr,panning ? &pan : nullptr,
                                 variable ? &hostMix : nullptr,blocks,automationFrame));
            CHECK(QueryPerformanceCounter(&end));
            CHECK(QueryThreadCycleTime(GetCurrentThread(),&after) && after>=before);
            CHECK(result==CLAP_PROCESS_CONTINUE);
            DEVICE_OK(render->GetBuffer(n,&data));
            auto dst=reinterpret_cast<float*>(data);
            float peak=0,channelPeak[2]{};
            bool valid=true;
            for (UINT32 j=0;j<n;++j) for (unsigned c=0;c<2;++c) {
                float x=b.audio_outputs[0].data32[c][j];
                valid=valid && std::isfinite(x);
                dst[2*j+c]=x;
                if (compare) captured[written++]=x;
                peak=std::max(peak,std::abs(x));
                if (panning) channelPeak[c]=std::max(channelPeak[c],std::abs(x));
            }
            // Exercise the interleaving path without playing the stress chord.
            DEVICE_OK(render->ReleaseBuffer(n,AUDCLNT_BUFFERFLAGS_SILENT));
            CHECK(QueryPerformanceCounter(&sent) && valid);
            rows[pass*count+i]={n,pad,i ? (wake.QuadPart-prev.QuadPart)*1e6/hz.QuadPart : 0.,
                (end.QuadPart-start.QuadPart)*1e6/hz.QuadPart,
                (sent.QuadPart-wake.QuadPart)*1e6/hz.QuadPart,peak,
                (sent.QuadPart-sampled.QuadPart)*1e6/hz.QuadPart,after-before,batch ? batch->values.size() : q.items.size(),
                wait_ticks*1e6/hz.QuadPart,0,0,0,b.steady_time,mixer.changes,mixer.mutedFrames,
                pan.changes,channelPeak[0],channelPeak[1],blocks,automationFrame};
            wait_ticks=0;
            prev=wake;
            ++i;
        }
        if (measureThread) {
            CHECK(cpu_time(cpu_end) && cpu_end>=cpu_begin);
            rows[(pass+1)*count-1].pass_cpu_us=(cpu_end-cpu_begin)/10.;
            if (pass) {
                rows[pass*count].restart_us=(restarted.QuadPart-stopped.QuadPart)*1e6/hz.QuadPart;
                rows[pass*count].transfer_us=(transfer_end.QuadPart-transfer_begin.QuadPart)*1e6/hz.QuadPart;
            }
            if (loop && pass) {
                auto &route=routes[pass];
                route.stopReset=(resetDone.QuadPart-stopped.QuadPart)*1e6/hz.QuadPart;
                route.revert=retained ? 0. : (revertEnd.QuadPart-revertBegin.QuadPart)*1e6/hz.QuadPart;
                route.pluginStop=(transfer_begin.QuadPart-pluginBegin.QuadPart)*1e6/hz.QuadPart;
                route.detach=(transfer_begin.QuadPart-resetDone.QuadPart)*1e6/hz.QuadPart;
                route.prepare=(starting.QuadPart-transfer_end.QuadPart)*1e6/hz.QuadPart;
                route.start=(restarted.QuadPart-starting.QuadPart)*1e6/hz.QuadPart;
            }
            if (parallel) for (unsigned k=0;k<2;++k) {
                routes[pass].peerCycles[k]=peers[k].cycles.load()-beforeCycles[k];
                CHECK(routes[pass].peerCycles[k]>0);
            }
            if (pass+1<passes) CHECK(QueryPerformanceCounter(&stopped));
        }
        DEVICE_OK(stream->Stop());
        DEVICE_OK(stream->Reset());
        if (loop) CHECK(QueryPerformanceCounter(&resetDone));
        if (registration.task && (!retained || pass+1==passes)) {
            if (loop) CHECK(QueryPerformanceCounter(&revertBegin));
            CHECK(AvRevertMmThreadCharacteristics(registration.task));
            registration.task=nullptr;
            if (loop) CHECK(QueryPerformanceCounter(&revertEnd));
        }
    }
    for (auto &peer:peers) peer.stop();
    for (auto &peer:peers) {
        CHECK(peer.verify());
        std::cout<<peer.cycles.load()<<" parallel cycles matched serial PCM, state unchanged\n";
    }
    if (loop) {
        std::ofstream out("transitions.bin",std::ios::binary);
        for (unsigned i=1;i<passes;++i)
            CHECK(records[i].before.write(out) && records[i].after.write(out));
        out.close();
        CHECK(out && records.back().before.file("captured.bin") &&
              records.back().after.file("recovered.bin") && records[passes-2].after.file("moved.bin"));
        std::cout<<"final MMCSS revert us "<<(revertEnd.QuadPart-revertBegin.QuadPart)*1e6/hz.QuadPart<<"\n";
    }
    if (mixing) {
        CHECK(verify_mix(factory,host,id,rows,captured,written,controlled,fade,panning));
    } else if (compare) {
        // Replay after stopping WASAPI and reverting MMCSS. Use a new instance
        // because channel controls survive reset and reactivation.
        struct Replay {
            const clap_plugin_t *api;
            bool active=false,running=false;
            ~Replay() {
                if (running) api->stop_processing(api);
                if (active) api->deactivate(api);
                if (api) api->destroy(api);
            }
        } replay{factory->create_plugin(factory,host,id)};
        auto *ref=replay.api;
        CHECK(ref && ref->init(ref));
        if (reroute) CHECK(load_route(ref,"setup.bin"));
        replay.active=ref->activate(ref,48000,1,8192);
        CHECK(replay.active);
        replay.running=ref->start_processing(ref);
        CHECK(replay.running);
        ref->reset(ref);
        size_t read=0;
        for (unsigned i=0;i<rows.size();++i) {
            const auto n=rows[i].frames;
            if (reroute) {
                if (i && i%count==0) ref->reset(ref);
                route_events(q,n,eventOffset+i%count,0);
                if (automated && (i==firstChange || i==lastChange)) reference_changes(q,n-1,i==lastChange ? 2 : 1);
            }
            else if (tracks) track_reference(q,n,i);
            else if (pedals) pedal_events(q,n,i,true);
            else block_events(q,n,i+64);
            b.frames_count=n;
            CHECK(ref->process(ref,&b)==CLAP_PROCESS_CONTINUE);
            for (UINT32 j=0;j<n;++j) for (unsigned c=0;c<2;++c) {
                if (b.audio_outputs[0].data32[c][j]!=captured[read++]) {
                    std::cerr<<"replay mismatch at block "<<i<<" frame "<<j<<" channel "<<c<<"\n";
                    return 1;
                }
            }
        }
        CHECK(read==written);
        std::cout<<read/2<<" stereo frames matched offline replay\n";
    }
    const bool recoveryTrace=loop || routes.back().recovered;
    const std::string path=seek ? "wasapi-mix-seek-"+std::to_string(requested)+".csv"
                                    : variable ? "wasapi-mix-blocks-"+std::to_string(requested)+".csv"
                                    : panning ? "wasapi-mix-pan-"+std::to_string(requested)+".csv"
                                    : fade ? "wasapi-mix-fades-"+std::to_string(requested)+".csv"
                                    : controlled ? "wasapi-mix-controls-"+std::to_string(requested)+".csv"
                                    : mixing ? "wasapi-mix-"+std::to_string(requested)+".csv" : parallel ? "wasapi-parallel.csv" : retained ? "wasapi-restart-retained.csv" : loop ? "wasapi-restart-loop.csv"
                                    : recoveryTrace ? "wasapi-recovered.csv"
                                    : automated ? "wasapi-automation-restart.csv"
                                    : reroute ? "wasapi-reroute.csv"
                                    : tracks ? "wasapi-tracks.csv"
                                    : pedals ? "wasapi-pedals.csv"
                                    : sliced ? "wasapi-slice-"+std::to_string(requested)+".csv"
                                    : periodic ? "wasapi-period-"+std::to_string(requested)+".csv"
                                    : (sustained ? "wasapi-long.csv" : "wasapi.csv");
    std::ofstream out(path);
    out<<"pass,block,frames,padding,interval_us,process_us,submit_us,peak,pad_to_release_us,thread_cycles,mmcss";
    if (periodic) out<<",engine_frames";
    if (sliced) out<<",slice_limit";
    if (pedals) out<<",pedal_phase";
    if (tracks) out<<",track_events";
    if (mixing) out<<",mix_sources,mix_frame,mix_wait_us,mix_cpu_us";
    if (controlled) out<<",mix_controls,all_muted_frames";
    if (fade) out<<",mute_fade_frames";
    if (panning) out<<",pan_events,left_peak,right_peak";
    if (variable) out<<",mix_blocks";
    if (seek) out<<",automation_frame";
    if (reroute) out<<",route_shift";
    if (automated) out<<",param_events,wait_us,pass_cpu_us,restart_us,transfer_us";
    if (recoveryTrace) out<<",recovered";
    if (loop) out<<",restart_loop,stop_reset_us,detach_us,prepare_us,start_us,retained,revert_us,plugin_stop_us";
    if (parallel) out<<",peer_a_cycles,peer_b_cycles";
    out<<"\n"<<std::setprecision(17);
    unsigned empty=0,late=0,slow=0;
    for (unsigned i=0;i<rows.size();++i) {
        const auto &x=rows[i];
        out<<i/count<<','<<i%count<<','<<x.frames<<','<<x.padding<<','<<x.interval<<','
           <<x.process<<','<<x.submit<<','<<x.peak<<','<<x.after_pad<<','<<x.cycles<<','<<mmcss;
        if (periodic || sliced) out<<','<<requested;
        if (pedals) out<<','<<i%32;
        if (tracks) out<<','<<x.events;
        if (mixing) out<<",3,"<<x.sampleTime<<','<<x.wait_us<<','<<x.pass_cpu_us;
        if (controlled) out<<','<<x.controls<<','<<x.muted;
        if (fade) out<<','<<fade;
        if (panning) out<<','<<x.panChanges<<','<<x.leftPeak<<','<<x.rightPeak;
        if (variable) out<<','<<x.blocks;
        if (seek) out<<','<<x.automationFrame;
        if (reroute) out<<','<<routes[i/count].shift;
        if (automated) out<<','<<((i==firstChange || i==lastChange) ? x.events : 0)
            <<','<<x.wait_us<<','<<x.pass_cpu_us<<','<<x.restart_us<<','<<x.transfer_us;
        if (recoveryTrace) out<<','<<routes[i/count].recovered;
        if (loop) {
            const Route emptyRoute{};
            const auto &route=i%count ? emptyRoute : routes[i/count];
            out<<",1,"<<route.stopReset<<','<<route.detach<<','<<route.prepare<<','<<route.start
               <<','<<retained<<','<<route.revert<<','<<route.pluginStop;
        }
        if (parallel) for (auto cycles:routes[i/count].peerCycles)
            out<<','<<(i%count==count-1 ? cycles : 0);
        out<<'\n';
        empty+=x.padding==0;
        late+=x.process>x.frames*1e6/48000.;
        slow+=x.submit>x.frames*1e6/48000.;
        if (i%count==0) CHECK(reroute ? x.peak==0 : x.peak>0);
        if (reroute && i%count==count-1) CHECK(x.peak>0);
    }
    out.close();
    CHECK(out);
    std::cout<<rows.size()<<" blocks, full wakes "<<full<<", zero padding "<<empty
             <<", process over block "<<late<<", submit over block "<<slow<<"\n";
    return 0;
}
#undef DEVICE_OK
