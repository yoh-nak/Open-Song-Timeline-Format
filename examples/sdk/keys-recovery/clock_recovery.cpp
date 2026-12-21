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
                 HANDLE ready, UINT64 origin=0, Time submitted={}) {
    // A notification from before Stop must not count as a restart observation.
    if (origin) {
        // The running stream retains its clock and may already have advanced.
        sample.start=sample.started=submitted;
    } else {
        if (ready) CHECK(ResetEvent(ready));
        sample.start=Clock::now();
        CHECK(client->Start()==S_OK);
        sample.started=Clock::now();
    }
    sample.lastPending=sample.start;
    do {
        const auto poll=Clock::now();
        UINT32 queued=0;
        CHECK(client->GetCurrentPadding(&queued)==S_OK);
        UINT64 position=0;
        CHECK(stream->GetPosition(&position,nullptr)==S_OK && position<=endTicks);
        const auto observed=Clock::now();
        CHECK(position>=origin);
        if (position>origin && !sample.firstTicks) {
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

enum class Refill { off, normal, delayed, startup, startupDelayed,
                    waitFirst, fillFirst, waitLate, fillLate,
                    wait480, fill480, wait960, fill960, release, releaseDelayed,
                    handoff, handoffDelayed, cycles, cyclesDelayed, scheduler, schedulerDelayed, restarts, restartStages, pairedStop, pairedRun, longGap };

static bool threadTime(UINT64& ticks) {
    FILETIME created,exited,kernel,user;
    if (!GetThreadTimes(GetCurrentThread(),&created,&exited,&kernel,&user)) return false;
    auto value=[](FILETIME t) { return (UINT64(t.dwHighDateTime)<<32)+t.dwLowDateTime; };
    ticks=value(kernel)+value(user);
    return true;
}

static long long elapsed(Time from,Time to) {
    return std::chrono::duration_cast<std::chrono::nanoseconds>(to-from).count();
}

// Preserve voices, controllers and tails across phrase boundaries. Generate the
// extended control off the device thread with a different block partition.
static int extendFixture(const KeysHost& prepared, std::vector<T::Message>& events,
                         std::vector<float>& reference) {
    constexpr std::size_t length=11*frames;
    const auto phrase=events;
    for (std::size_t offset=frames;offset<length;offset+=frames)
        for (auto item : phrase) {
            item.at+=offset;
            events.push_back(item);
        }
    T offline;
    CHECK(offline.prepare(prepared,127,length,events));
    std::vector<float> audio(length*2);
    std::array<float,127> l{},r{};
    while (offline.position()<length) {
        const auto at=offline.position();
        const auto n=std::min<std::size_t>(127,length-at);
        CHECK(offline.render(at,l.data(),r.data(),n)==R::ok);
        for (std::size_t i=0;i<n;++i) {
            CHECK(std::isfinite(l[i]) && std::isfinite(r[i]));
            audio[2*(at+i)]=l[i];
            audio[2*(at+i)+1]=r[i];
        }
    }
    CHECK(std::equal(reference.begin(),reference.end(),audio.begin()));
    reference.swap(audio);
    return 0;
}

// After the initial seek, preserve every song frame even if the queue empties again.
// No logging, comparison or allocation in the running stream.
static int continuous(T& player, const std::vector<float>& reference, IAudioClient* client,
                      IAudioRenderClient* sink, IAudioClock* stream, HANDLE ready,
                      UINT32 capacity, UINT64 frequency, DWORD waitMs, Refill mode, bool profile,
                      IAudioClock2* observer) {
    struct Snapshot { UINT64 device,ticks; UINT32 padding; };
    const bool startup=mode==Refill::startup || mode==Refill::startupDelayed;
    const UINT64 advance=mode==Refill::wait480 || mode==Refill::fill480 ? 480 :
                         mode==Refill::wait960 || mode==Refill::fill960 ? 960 : 0;
    const bool immediate=mode==Refill::fillFirst || mode==Refill::fillLate ||
                         mode==Refill::fill480 || mode==Refill::fill960;
    const bool paired=advance || immediate || mode==Refill::waitFirst || mode==Refill::waitLate;
    // Probe the device independently so the first WASAPI event remains pending.
    std::unique_ptr<void,decltype(&CloseHandle)> timer(
        advance ? CreateWaitableTimerExW(nullptr,nullptr,CREATE_WAITABLE_TIMER_HIGH_RESOLUTION,
                                        TIMER_MODIFY_STATE|SYNCHRONIZE) : nullptr,CloseHandle);
    CHECK(!advance || timer);
    UINT64 origin=0,confirmed=0;
    const DWORD hold=mode==Refill::startupDelayed ? 45 :
                     (mode==Refill::fillLate || mode==Refill::waitLate ? 15 : 0);
    Snapshot pre{},post{},decision{};
    struct Interval { UINT64 at; Snapshot before,after; long long ns; bool stall; };
    // Keep every wake, including those without a refill and the final drain.
    std::vector<Interval> intervals(observer ? 4096 : 0);
    std::size_t recorded=0;
    auto snapshot=[&](Snapshot& s) {
        CHECK(observer->GetDevicePosition(&s.device,nullptr)==S_OK);
        CHECK(stream->GetPosition(&s.ticks,nullptr)==S_OK);
        CHECK(client->GetCurrentPadding(&s.padding)==S_OK && s.padding<=capacity);
        return 0;
    };
    struct Packet {
        UINT64 at;
        UINT32 queued,count,delay;
        long long ns,waitNs,sleepNs,gapNs;
        UINT64 cycles;
        UINT32 remaining;
        long long renderNs;
    };
    struct Transfer {
        long long dsp,get,copy,release;
        UINT64 before,after;
        UINT32 padding;
    };
    const bool scheduler=mode==Refill::scheduler || mode==Refill::schedulerDelayed;
    struct Window { LARGE_INTEGER begin,end; };
    LARGE_INTEGER qpcRate{};
    if (scheduler) CHECK(QueryPerformanceFrequency(&qpcRate) && qpcRate.QuadPart>0);
    const bool renderCycles=scheduler || mode==Refill::cycles || mode==Refill::cyclesDelayed;
    const bool handoff=renderCycles || mode==Refill::handoff || mode==Refill::handoffDelayed;
    const bool control=mode==Refill::releaseDelayed || mode==Refill::handoffDelayed ||
                       mode==Refill::cyclesDelayed || mode==Refill::schedulerDelayed;
    const bool probe=handoff || mode==Refill::release || control;
    bool blocked=false;
    const auto resume=player.position();
    const auto length=reference.size()/2;
    std::vector<float> left(length),right(length);
    // A shorter packet cadence than this explicit trace limit fails before writing.
    const auto slots=std::min<std::size_t>(length-resume,65536);
    std::vector<Packet> packets(slots);
    std::vector<Window> windows(scheduler ? slots : 0);
    std::vector<Transfer> transfers(handoff ? slots : 0);
    std::size_t used=0;
    long long waitNs=0,sleepNs=0;
    Time previous{},firstRelease{},checked{};
    auto submit=[&](UINT32 queued,UINT32 delay) {
        UINT64 c0=0,c1=0;
        if (scheduler) CHECK(used<windows.size() && QueryPerformanceCounter(&windows[used].begin));
        if (profile || renderCycles) CHECK(QueryThreadCycleTime(GetCurrentThread(),&c0));
        const auto start=Clock::now();
        const auto at=player.position();
        const auto count=static_cast<UINT32>(std::min<UINT64>(capacity-queued,length-at));
        CHECK(count && used<packets.size());
        while (player.position()<at+count) {
            const auto pos=player.position();
            const auto n=std::min<UINT64>(block,at+count-pos);
            CHECK(player.render(pos,left.data()+pos,right.data()+pos,n)==R::ok);
        }
        if (handoff) transfers[used].dsp=elapsed(start,Clock::now());
        if (renderCycles) CHECK(QueryThreadCycleTime(GetCurrentThread(),&c1) && c1>=c0);
        if (scheduler) CHECK(QueryPerformanceCounter(&windows[used].end));
        UINT32 remaining=0;
        long long renderNs=0;
        if (probe && used) {
            // Delay only the control, after rendering and before acquiring a buffer.
            if (control && !blocked && at>=resume+9600 && queued) {
                delay=35;
                Sleep(delay);
                blocked=true;
            }
            CHECK(client->GetCurrentPadding(&remaining)==S_OK && remaining<=queued);
            renderNs=elapsed(start,Clock::now());
        }
        if (handoff) {
            auto& t=transfers[used];
            CHECK(stream->GetPosition(&t.before,nullptr)==S_OK);
            BYTE* buffer=nullptr;
            const auto begin=Clock::now();
            CHECK(sink->GetBuffer(count,&buffer)==S_OK);
            const auto acquired=Clock::now();
            auto* stereo=reinterpret_cast<float*>(buffer);
            for (UINT32 i=0;i<count;++i) {
                stereo[2*i]=left[at+i];
                stereo[2*i+1]=right[at+i];
            }
            const auto copied=Clock::now();
            CHECK(sink->ReleaseBuffer(count,AUDCLNT_BUFFERFLAGS_SILENT)==S_OK);
            const auto released=Clock::now();
            t.get=elapsed(begin,acquired);
            t.copy=elapsed(acquired,copied);
            t.release=elapsed(copied,released);
        } else CHECK(prime(sink,count)==0);
        const auto finish=Clock::now();
        if (handoff) {
            auto& t=transfers[used];
            CHECK(stream->GetPosition(&t.after,nullptr)==S_OK);
            CHECK(client->GetCurrentPadding(&t.padding)==S_OK);
        }
        if (paired && used==1) firstRelease=finish;
        if (profile) CHECK(QueryThreadCycleTime(GetCurrentThread(),&c1) && c1>=c0);
        const auto gap=used ? elapsed(previous,start) : 0;
        packets[used++]={at,queued,count,delay,elapsed(start,finish),waitNs,sleepNs,gap,c1-c0,
                         remaining,renderNs};
        previous=finish;
        waitNs=sleepNs=0;
        return 0;
    };
    CHECK(submit(0,0)==0);
    CHECK(ResetEvent(ready));
    if (startup || paired) {
        CHECK(observer && snapshot(pre)==0);
        CHECK(pre.padding==capacity && pre.ticks==0);
    }
    UINT64 cpu0=0,cpu1=0;
    if (profile) CHECK(threadTime(cpu0));
    const auto runStart=Clock::now();
    CHECK(client->Start()==S_OK);
    const auto started=Clock::now();
    Time waitStart{};
    if (startup) {
        CHECK(snapshot(post)==0);
        if (hold) Sleep(hold);
    }
    UINT32 earlyFrames=0;
    if (paired) {
        if (hold) Sleep(hold);
        if (advance) {
            CHECK(observer->GetDevicePosition(&origin,nullptr)==S_OK);
            UINT64 current=origin;
            LARGE_INTEGER due{};
            due.QuadPart=-5000; // 0.5 ms, relative
            while (current-origin<advance) {
                CHECK(Clock::now()-started<std::chrono::seconds(1));
                CHECK(SetWaitableTimer(timer.get(),&due,0,nullptr,nullptr,FALSE));
                CHECK(WaitForSingleObject(timer.get(),1000)==WAIT_OBJECT_0);
                const auto previousDevice=current;
                CHECK(observer->GetDevicePosition(&current,nullptr)==S_OK && current>=previousDevice);
            }
            CHECK(snapshot(decision)==0 && decision.device>=current);
            CHECK(observer->GetDevicePosition(&confirmed,nullptr)==S_OK && confirmed>=decision.device);
        } else CHECK(snapshot(decision)==0);
        checked=Clock::now();
        if (immediate && decision.padding<capacity) {
            CHECK(submit(decision.padding,0)==0);
            earlyFrames=packets[1].count;
        }
        // Keep any pending wake. The loop reads padding again before every write.
    }
    const auto deadline=Clock::now()+std::chrono::seconds(5+2*((length-resume)/rate));
    const UINT64 end=(length-resume)*(frequency/rate);
    bool injected=false;
    for (;;) {
        Snapshot before{},after{};
        if (observer) CHECK(recorded<intervals.size() && snapshot(before)==0);
        const auto waiting=Clock::now();
        if (startup && !recorded) waitStart=waiting;
        CHECK(Clock::now()<deadline && WaitForSingleObject(ready,1000)==WAIT_OBJECT_0);
        const auto wake=Clock::now();
        if (profile) waitNs+=elapsed(waiting,wake);
        if (observer) {
            CHECK(snapshot(after)==0);
            intervals[recorded++]={player.position(),before,after,elapsed(waiting,wake),false};
        }
        UINT32 delay=0;
        if (mode==Refill::delayed && !injected && player.position()>=resume+9600 &&
            player.position()<length) {
            delay=90;
            const auto pause=Clock::now();
            Sleep(delay);
            const auto resumed=Clock::now();
            if (profile) sleepNs=elapsed(pause,resumed);
            if (observer) {
                before=after;
                CHECK(recorded<intervals.size() && snapshot(after)==0);
                intervals[recorded++]={player.position(),before,after,elapsed(pause,resumed),true};
            }
            injected=true;
        }
        UINT32 queued=after.padding;
        if (!observer) CHECK(client->GetCurrentPadding(&queued)==S_OK && queued<=capacity);
        if (player.position()==length) {
            UINT64 position=after.ticks;
            if (!observer) CHECK(stream->GetPosition(&position,nullptr)==S_OK);
            CHECK(position<=end);
            if (!queued && position==end) break;
        } else if (queued<capacity) {
            CHECK(submit(queued,delay)==0);
        } else CHECK(!delay);
    }
    CHECK(client->Stop()==S_OK);
    const auto runNs=elapsed(runStart,Clock::now());
    if (profile) CHECK(threadTime(cpu1) && cpu1>=cpu0);
    CHECK(used>1 && injected==(mode==Refill::delayed));
    CHECK(blocked==control);
    for (auto i=resume;i<length;++i)
        CHECK(left[i]==reference[2*i] && right[i]==reference[2*i+1]);
    if (paired) {
        CHECK(recorded && intervals[0].at==resume+capacity+earlyFrames);
        CHECK(firstRelease>=checked && packets[1].at==resume+capacity);
        const auto& first=intervals[0];
        std::size_t empty=0;
        for (std::size_t i=1;i<used;++i) if (!packets[i].queued) ++empty;
        std::cout<<capacity<<'\t'<<frequency<<'\t'<<resume<<'\t'<<hold
                 <<'\t'<<(immediate ? "fill" : "wait")<<'\t'<<elapsed(runStart,started)
                 <<'\t'<<elapsed(started,checked)<<'\t'<<decision.padding<<'\t'<<decision.ticks
                 <<'\t'<<earlyFrames<<'\t'<<first.before.padding<<'\t'<<first.after.padding
                 <<'\t'<<first.ns<<'\t'<<packets[1].queued<<'\t'<<packets[1].count
                 <<'\t'<<elapsed(checked,firstRelease)<<'\t'<<used-1<<'\t'<<empty
                 <<'\t'<<intervals[recorded-1].after.ticks;
        if (advance)
            std::cout<<'\t'<<advance<<'\t'<<origin<<'\t'<<decision.device<<'\t'<<confirmed;
        std::cout<<'\n';
        return 0;
    }
    if (startup) {
        CHECK(recorded && intervals[0].at==resume+capacity);
        const auto& first=intervals[0];
        std::cout<<capacity<<'\t'<<frequency<<'\t'<<resume<<'\t'<<hold
                 <<'\t'<<elapsed(runStart,started)<<'\t'<<elapsed(started,waitStart)
                 <<'\t'<<first.ns;
        for (const auto& s : {pre,post,first.before,first.after})
            std::cout<<'\t'<<s.device<<'\t'<<s.ticks<<'\t'<<s.padding;
        std::cout<<'\t'<<used-1<<'\t'<<intervals[recorded-1].after.ticks<<'\n';
        return 0;
    }
    if (observer) {
        for (std::size_t i=0;i<recorded;++i) {
            const auto& r=intervals[i];
            std::cout<<waitMs<<'\t'<<(injected ? "delayed" : "normal")<<'\t'<<capacity
                     <<'\t'<<frequency<<'\t'<<resume<<'\t'<<i<<'\t'<<r.at<<'\t'
                     <<(r.stall ? "sleep" : "wait")<<'\t'<<r.ns;
            for (const auto& s : {r.before,r.after})
                std::cout<<'\t'<<s.device<<'\t'<<s.ticks<<'\t'<<s.padding;
            std::cout<<'\n';
        }
        return 0;
    }
    for (std::size_t i=0;i<used;++i) {
        const auto& p=packets[i];
        std::cout<<waitMs<<'\t'<<(blocked ? "blocked" : injected ? "delayed" : "normal")<<'\t'<<capacity
                 <<'\t'<<i<<'\t'<<p.at<<'\t'<<p.queued<<'\t'<<p.count<<'\t'<<p.delay
                 <<'\t'<<p.ns;
        if (probe) std::cout<<'\t'<<p.remaining<<'\t'<<p.renderNs;
        if (handoff) {
            const auto& t=transfers[i];
            std::cout<<'\t'<<t.dsp<<'\t'<<t.get<<'\t'<<t.copy<<'\t'<<t.release
                     <<'\t'<<frequency<<'\t'<<t.before<<'\t'<<t.after<<'\t'<<t.padding;
        }
        if (renderCycles) std::cout<<'\t'<<p.cycles;
        if (scheduler) std::cout<<'\t'<<GetCurrentThreadId()<<'\t'<<qpcRate.QuadPart
                                <<'\t'<<windows[i].begin.QuadPart<<'\t'<<windows[i].end.QuadPart;
        if (profile)
            std::cout<<'\t'<<p.waitNs<<'\t'<<p.sleepNs<<'\t'<<p.gapNs<<'\t'<<p.cycles
                     <<'\t'<<(i ? 0 : runNs)<<'\t'<<(i ? 0 : cpu1-cpu0);
        std::cout<<'\n';
    }
    return 0;
}

// One prepared instrument and one client. Advance the song only by the
// device frames observed while the stream is confirmed empty and stationary.
static int restarts(T& player, const std::vector<float>& reference,
                    IAudioClient* client, IAudioRenderClient* sink, IAudioClock* stream,
                    IAudioClock2* device, HANDLE ready, UINT32 capacity, UINT64 frequency,
                    DWORD round, Refill mode, DWORD holdMs) {
    const bool extended=mode==Refill::longGap;
    const bool running=mode==Refill::pairedRun;
    const bool paired=running || mode==Refill::pairedStop;
    const bool stages=mode==Refill::restartStages || extended;
    CHECK(capacity<=2880 && anchor+4*(T::maxGap+capacity)<=frames);
    const UINT64 ticks=capacity*(frequency/rate);
    std::vector<float> left(capacity),right(capacity);
    CHECK(compareUntil(player,reference,anchor-capacity)==0);
    Time rendered{},checked{},acquired{},copied{},released{};
    auto packet=[&]() {
        const auto at=player.position();
        CHECK(at+capacity<=frames);
        for (UINT32 i=0;i<capacity;i+=block) {
            const auto n=std::min(block,capacity-i);
            CHECK(player.render(at+i,left.data()+i,right.data()+i,n)==R::ok);
        }
        if (stages) rendered=Clock::now();
        for (UINT32 i=0;i<capacity;++i)
            CHECK(left[i]==reference[2*(at+i)] && right[i]==reference[2*(at+i)+1]);
        if (stages) checked=Clock::now();
        BYTE* data=nullptr;
        CHECK(sink->GetBuffer(capacity,&data)==S_OK);
        if (stages) acquired=Clock::now();
        auto* stereo=reinterpret_cast<float*>(data);
        for (UINT32 i=0;i<capacity;++i) {
            stereo[2*i]=left[i];
            stereo[2*i+1]=right[i];
        }
        if (stages) copied=Clock::now();
        CHECK(sink->ReleaseBuffer(capacity,AUDCLNT_BUFFERFLAGS_SILENT)==S_OK);
        if (stages || paired) released=Clock::now();
        return 0;
    };
    CHECK(packet()==0);
    Playback initial{};
    CHECK(drain(client,stream,ticks,initial,ready)==0);
    const auto limit=extended ? stoppedLimit : T::maxGap;
    for (unsigned i=0;i<(extended ? 1u : 4u);++i) {
        const auto at=player.position();
        const DWORD delay=extended ? holdMs : (i%2 ? 35 : 55);
        UINT64 first=0,last=0,position=0;
        UINT32 padding=0;
        CHECK(device->GetDevicePosition(&first,nullptr)==S_OK);
        Sleep(delay);
        CHECK(device->GetDevicePosition(&last,nullptr)==S_OK);
        const UINT64 prior=running ? (i+1)*ticks : ticks;
        CHECK(stream->GetPosition(&position,nullptr)==S_OK && position==prior);
        CHECK(client->GetCurrentPadding(&padding)==S_OK && !padding);
        const auto detected=paired ? Clock::now() : Time{};
        if (!running) CHECK(client->Stop()==S_OK);
        if (last<=first || last-first>limit || last-first>frames-at-capacity) {
            std::cerr<<"restart gap rejected: round="<<round<<" capacity="<<capacity
                     <<" gap="<<i<<" at="<<at<<" device="<<first<<".."<<last
                     <<" max_gap="<<limit<<" remaining="<<frames-at-capacity<<'\n';
            return 1;
        }
        const auto resume=at+(last-first);
        const auto begin=Clock::now();
        const auto status=extended ? recoverStopped(player,resume) : player.recover(resume);
        CHECK(status==R::ok && player.position()==resume);
        const auto recovered=Clock::now();
        const UINT64 origin=running ? prior : 0;
        if (running) { CHECK(ResetEvent(ready)); }
        else { CHECK(client->Reset()==S_OK); }
        const auto reset=stages ? Clock::now() : Time{};
        CHECK(stream->GetPosition(&position,nullptr)==S_OK && position==origin);
        const auto verified=stages ? Clock::now() : Time{};
        CHECK(packet()==0);
        Playback playback{};
        CHECK(drain(client,stream,origin+ticks,playback,ready,origin,released)==0);
        CHECK(stream->GetPosition(&position,nullptr)==S_OK && position==origin+ticks);
        std::cout<<round<<'\t'<<capacity<<'\t'<<i<<'\t'<<at<<'\t'<<delay
                 <<'\t'<<first<<'\t'<<last<<'\t'<<resume<<'\t'<<player.position()
                 <<'\t'<<frequency<<'\t'<<position<<'\t'<<elapsed(begin,recovered)
                 <<'\t'<<elapsed(begin,playback.started);
        if (paired) {
            CHECK(playback.firstTicks>origin);
            std::cout<<'\t'<<(running ? "running" : "restart")<<'\t'<<origin
                     <<'\t'<<playback.firstTicks<<'\t'<<elapsed(detected,begin)
                     <<'\t'<<elapsed(begin,released)<<'\t'<<elapsed(playback.started,playback.progress);
        }
        if (stages) {
            CHECK(playback.firstTicks>0);
            // Adjacent timestamps partition recovery through Start. The first
            // observed stream advance is a separate, post-Start measurement.
            Time previous=recovered;
            for (auto end : {reset,verified,rendered,checked,acquired,copied,released,
                             playback.start,playback.started}) {
                std::cout<<'\t'<<elapsed(previous,end);
                previous=end;
            }
            std::cout<<'\t'<<elapsed(playback.started,playback.progress)
                     <<'\t'<<playback.firstTicks;
        }
        std::cout<<'\n';
    }
    CHECK(client->Stop()==S_OK);
    CHECK(compareUntil(player,reference,frames)==0);
    return 0;
}

static int trial(IMMDevice* endpoint, const KeysHost& prepared,
                 const std::vector<T::Message>& events, const std::vector<float>& reference,
                 DWORD waitMs, bool timing, bool compare, bool eventDriven,
                 Refill refill=Refill::off, int periods=3, bool profile=false, bool observe=false,
                 DWORD restartRound=0) {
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
    CHECK(client->Initialize(AUDCLNT_SHAREMODE_SHARED,flags,periods*period,0,raw,nullptr)==S_OK);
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
    CHECK(player.prepare(prepared,block,reference.size()/2,events));
    if (refill==Refill::restarts || refill==Refill::restartStages ||
        refill==Refill::pairedStop || refill==Refill::pairedRun || refill==Refill::longGap)
        return restarts(player,reference,client.Get(),sink.Get(),stream.Get(),device.Get(),
                        ready.get(),capacity,frequency,restartRound,refill,waitMs);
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
    if (!target(first,last,resume)) {
        std::cerr<<"recovery rejected: wait_ms="<<waitMs<<" capacity="<<capacity
                 <<" device="<<first<<".."<<last<<" max_gap="<<T::maxGap<<'\n';
        return 1;
    }
    const auto begin=Clock::now();
    CHECK(player.recover(resume)==R::ok && player.position()==resume);
    const auto recovered=Clock::now();
    CHECK(client->Reset()==S_OK);
    UINT64 reset=0;
    CHECK(stream->GetPosition(&reset,nullptr)==S_OK && reset==0);
    if (refill!=Refill::off)
        return continuous(player,reference,client.Get(),sink.Get(),stream.Get(),ready.get(),
                          capacity,frequency,waitMs,refill,profile,observe ? device.Get() : nullptr);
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

// Rebuild the original 480-frame render boundaries after the recorded recovery.
// Copy the pre-block state outside the measurement and rotate the order each pass.
static int focus(const KeysHost& prepared, std::vector<T::Message>& events,
                 std::vector<float>& reference) {
    CHECK(extendFixture(prepared,events,reference)==0);
    constexpr UINT64 resume=23440, center=475120, first=center-4*block;
    static_assert((first-resume)%block==0);
    T player;
    CHECK(player.prepare(prepared,block,reference.size()/2,events));
    CHECK(compareUntil(player,reference,anchor)==0 && player.recover(resume)==R::ok);
    std::array<float,block> l{},r{};
    std::vector<T> states;
    while (player.position()<first+9*block) {
        const auto at=player.position();
        if (at>=first) states.push_back(player);
        CHECK(player.render(at,l.data(),r.data(),block)==R::ok);
        for (UINT32 i=0;i<block;++i)
            CHECK(l[i]==reference[2*(at+i)] && r[i]==reference[2*(at+i)+1]);
    }
    CHECK(states.size()==9);
    struct Sample { UINT64 pass,at,cycles; long long ns; };
    std::vector<Sample> samples;
    samples.reserve(225*9);
    for (UINT64 pass=0;pass<225;++pass) {
        for (UINT64 j=0;j<9;++j) {
            T copy=states[(pass+j)%9];
            const auto at=copy.position();
            UINT64 c0=0,c1=0;
            CHECK(QueryThreadCycleTime(GetCurrentThread(),&c0));
            const auto start=Clock::now();
            const auto status=copy.render(at,l.data(),r.data(),block);
            const auto finish=Clock::now();
            CHECK(QueryThreadCycleTime(GetCurrentThread(),&c1) && c1>=c0);
            CHECK(status==R::ok);
            for (UINT32 i=0;i<block;++i)
                CHECK(l[i]==reference[2*(at+i)] && r[i]==reference[2*(at+i)+1]);
            samples.push_back({pass,at,c1-c0,elapsed(start,finish)});
        }
    }
    std::cout<<"pass\tat\tcycles\tdsp_ns\n";
    for (const auto& s : samples)
        std::cout<<s.pass<<'\t'<<s.at<<'\t'<<s.cycles<<'\t'<<s.ns<<'\n';
    return 0;
}

// Offline replay of all six late scheduler.tsv refills. Keep copying, checking
// and logging outside each interval. Sleep is an explicit accounting control.
static int cpuBatch(const KeysHost& prepared, std::vector<T::Message>& events,
                    std::vector<float>& reference) {
    CHECK(extendFixture(prepared,events,reference)==0);
    struct Target { UINT64 resume,at; };
    constexpr Target targets[]={{23920,126160},{26800,129040},{26800,504880},
                                {23920,226000},{23920,675280},{23920,304720}};
    constexpr UINT32 blocks=224;
    std::vector<float> left(blocks*block),right(blocks*block);
    std::vector<T> states;
    for (auto target : targets) {
        T player;
        CHECK(player.prepare(prepared,block,reference.size()/2,events));
        CHECK(compareUntil(player,reference,anchor)==0 && player.recover(target.resume)==R::ok);
        CHECK((target.at-target.resume)%block==0 && target.at+left.size()<=reference.size()/2);
        while (player.position()<target.at)
            CHECK(player.render(player.position(),left.data(),right.data(),block)==R::ok);
        states.push_back(player);
    }
    std::cout<<"pass\tresume\tat\tblocks\tsleep_ms\tcpu_100ns\twall_ns\tsleep_ns\n";
    for (UINT32 pass=0;pass<40;++pass) {
        for (size_t j=0;j<states.size();++j) {
            const auto index=(pass+j)%states.size();
            const auto target=targets[index];
            for (UINT32 k=0;k<3;++k) {
                const auto mode=(pass+k)%3;
                const UINT32 count=mode ? blocks : 1;
                const DWORD delay=mode==2 ? 35 : 0;
                T copy=states[index];
                UINT64 before,after;
                const auto start=Clock::now();
                CHECK(threadTime(before));
                for (UINT32 n=0;n<count;++n)
                    CHECK(copy.render(copy.position(),left.data()+n*block,
                                      right.data()+n*block,block)==R::ok);
                const auto rendered=Clock::now();
                if (delay) Sleep(delay);
                const auto awake=delay ? Clock::now() : rendered;
                CHECK(threadTime(after) && after>=before);
                const auto end=Clock::now();
                for (UINT32 i=0;i<count*block;++i)
                    CHECK(left[i]==reference[2*(target.at+i)] &&
                          right[i]==reference[2*(target.at+i)+1]);
                std::cout<<pass<<'\t'<<target.resume<<'\t'<<target.at<<'\t'<<count
                         <<'\t'<<delay<<'\t'<<(after-before)<<'\t'<<elapsed(start,end)
                         <<'\t'<<elapsed(rendered,awake)<<'\n';
            }
        }
    }
    return 0;
}

static int run(bool timing, bool compare, int refillPeriods, bool profile, bool observe,
               bool startup, bool early, bool framePairs) {
    UINT64 pos=0;
    CHECK(!target(5,5,pos) && !target(5,4,pos) && !target(5,6+T::maxGap,pos) && pos==0);
    CHECK(target(5,5+T::maxGap,pos) && pos==anchor+T::maxGap);
    KeysHost prepared;
    std::vector<T::Message> events;
    std::vector<float> reference;
    CHECK(loadFixture(prepared,events,reference)==0);
    if (refillPeriods==-7) return cpuBatch(prepared,events,reference);
    if (refillPeriods==-5) return focus(prepared,events,reference);
    ComPtr<IMMDeviceEnumerator> devices;
    ComPtr<IMMDevice> endpoint;
    CHECK(CoCreateInstance(__uuidof(MMDeviceEnumerator),nullptr,CLSCTX_ALL,
                           IID_PPV_ARGS(&devices))==S_OK);
    CHECK(devices->GetDefaultAudioEndpoint(eRender,eConsole,&endpoint)==S_OK);
    if (refillPeriods==-10) {
        std::cout<<"round\tcapacity\tgap\tat\tdelay_ms\tfirst\tlast\tresume\tend"
                   "\tfrequency\tticks\trecover_ns\tready_ns\tmode\torigin\tfirst_ticks"
                   "\tbefore_ns\tsubmit_ns\tprogress_ns\n";
        for (DWORD round=0;round<4;++round)
            for (int q=0;q<2;++q)
                for (int j=0;j<2;++j)
                    CHECK(trial(endpoint.Get(),prepared,events,reference,0,false,false,true,
                                (round+j)%2 ? Refill::pairedRun : Refill::pairedStop,
                                (round+q)%2 ? 6 : 3,false,false,round)==0);
        return 0;
    }
    if (refillPeriods==-8 || refillPeriods==-9 || refillPeriods==-11) {
        const bool stages=refillPeriods!=-8;
        std::cout<<"round\tcapacity\tgap\tat\tdelay_ms\tfirst\tlast\tresume\tend"
                   "\tfrequency\tticks\trecover_ns\trestart_ns";
        if (stages) std::cout<<"\treset_ns\tclock_ns\trender_ns\tcompare_ns\tget_ns\tcopy_ns"
                               "\trelease_ns\tready_ns\tstart_ns\tprogress_ns\tfirst_ticks";
        std::cout<<'\n';
        if (refillPeriods==-11) {
            for (DWORD round=0;round<4;++round)
                for (DWORD hold : {200u,350u,550u})
                    for (int q=0;q<2;++q)
                        CHECK(trial(endpoint.Get(),prepared,events,reference,hold,false,false,true,
                                    Refill::longGap,(round+q)%2 ? 6 : 3,false,false,round)==0);
            return 0;
        }
        for (DWORD round=0;round<4;++round)
            for (int q=0;q<2;++q)
                CHECK(trial(endpoint.Get(),prepared,events,reference,0,false,false,true,
                            stages ? Refill::restartStages : Refill::restarts,(round+q)%2 ? 6 : 3,false,false,round)==0);
        return 0;
    }
    if (refillPeriods<0) {
        const bool scheduler=refillPeriods==-6;
        const bool renderCycles=scheduler || refillPeriods==-4;
        const bool sustained=refillPeriods==-3 || renderCycles;
        const bool handoff=refillPeriods!=-1;
        if (sustained) CHECK(extendFixture(prepared,events,reference)==0);
        std::cout<<"wait_ms\tmode\tcapacity\tpacket\tat\tqueued\tcount\tdelay_ms\tsubmit_ns"
                   "\tremaining\tprobe_ns";
        if (handoff)
            std::cout<<"\tdsp_ns\tget_ns\tcopy_ns\trelease_ns\tfrequency\tbefore_ticks"
                       "\tafter_ticks\tafter_padding";
        if (renderCycles) std::cout<<"\tdsp_cycles";
        if (scheduler) std::cout<<"\ttid\tqpc_hz\tbegin_qpc\tend_qpc";
        std::cout<<'\n';
        const auto normal=scheduler ? Refill::scheduler : renderCycles ? Refill::cycles : handoff ? Refill::handoff : Refill::release;
        const auto delayed=scheduler ? Refill::schedulerDelayed : renderCycles ? Refill::cyclesDelayed :
                           handoff ? Refill::handoffDelayed : Refill::releaseDelayed;
        for (int round=0;round<(sustained ? 2 : 3);++round)
            for (int q=0;q<2;++q)
                for (int j=0;j<2;++j)
                    CHECK(trial(endpoint.Get(),prepared,events,reference,30,false,false,true,
                                (round+j)%2 ? delayed : normal,
                                (round+q)%2 ? 6 : 3)==0);
        return 0;
    }
    if (early || framePairs) {
        std::cout<<"capacity\tfrequency\tresume\thold_ms\tpolicy\tstart_ns\tcheck_ns"
                   "\tpadding\tticks\tearly_frames\tbefore_wait\tafter_wait\twait_ns"
                   "\tfirst_padding\tfirst_count\trelease_ns\trefills\tempty\tend_ticks";
        if (framePairs) std::cout<<"\ttarget\torigin\tdevice\tconfirmed";
        std::cout<<'\n';
        for (int round=0;round<4;++round)
            for (int q=0;q<2;++q)
                for (int h=0;h<2;++h)
                    for (int j=0;j<2;++j) {
                        const bool fill=(round+j)%2!=0;
                        const bool late=(round+h)%2!=0;
                        auto mode=late ? (fill ? Refill::fillLate : Refill::waitLate)
                                       : (fill ? Refill::fillFirst : Refill::waitFirst);
                        if (framePairs)
                            mode=late ? (fill ? Refill::fill960 : Refill::wait960)
                                      : (fill ? Refill::fill480 : Refill::wait480);
                        CHECK(trial(endpoint.Get(),prepared,events,reference,30,false,false,true,
                                    mode,(round+q)%2 ? 6 : 3,false,true)==0);
                    }
        return 0;
    }
    if (startup) {
        std::cout<<"capacity\tfrequency\tresume\thold_ms\tstart_ns\tto_wait_ns\twait_ns";
        for (auto name : {"pre","post","before","after"})
            std::cout<<'\t'<<name<<"_device\t"<<name<<"_ticks\t"<<name<<"_padding";
        std::cout<<"\trefills\tend_ticks\n";
        // Alternate queue order and control order to spread startup effects.
        for (int round=0;round<6;++round)
            for (int q=0;q<2;++q)
                for (int j=0;j<2;++j) {
                    const auto mode=(round+j)%2 ? Refill::startupDelayed : Refill::startup;
                    const int periods=(round+q)%2 ? 6 : 3;
                    CHECK(trial(endpoint.Get(),prepared,events,reference,30,false,false,true,
                                mode,periods,false,true)==0);
                }
        return 0;
    }
    if (refillPeriods) {
        if (observe)
            std::cout<<"wait_ms\tmode\tcapacity\tfrequency\tresume\tindex\tat\tkind\tns"
                       "\tdevice0\tticks0\tpadding0\tdevice1\tticks1\tpadding1";
        else std::cout<<"wait_ms\tmode\tcapacity\tpacket\tat\tqueued\tcount\tdelay_ms\tsubmit_ns";
        if (profile)
            std::cout<<"\twait_ns\tsleep_ns\tgap_ns\tsubmit_cycles\trun_ns\tcpu_100ns";
        std::cout<<'\n';
        for (DWORD ms : {30,60,90})
            for (auto mode : {Refill::normal,Refill::delayed})
                CHECK(trial(endpoint.Get(),prepared,events,reference,ms,false,false,true,
                            mode,refillPeriods,profile,observe)==0);
        return 0;
    }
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

#ifdef KEYS_SWITCH_TRACE
int keysMain(int argc,char** argv) {
#else
int main(int argc,char** argv) {
#endif
    const bool compare=argc==2 && std::string(argv[1])=="--compare";
    const std::string option=argc==2 ? argv[1] : "";
    const bool profile=option=="--profile" || option=="--profile-wide";
    const bool observe=option=="--observe" || option=="--observe-wide";
    const int periods=option=="--long-gap" ? -11 : option=="--refill-pairs" ? -10 : option=="--restart-stages" ? -9 : option=="--restarts" ? -8 : option=="--cpu-batch" ? -7 : option=="--scheduler" ? -6 : option=="--focus" ? -5 : option=="--render-cycles" ? -4 :
                      option=="--sustained" ? -3 :
                      option=="--handoff" ? -2 : option=="--release-probe" ? -1 :
                      option=="--refill" || option=="--profile" || option=="--observe" ? 3 :
                      option=="--refill-wide" || option=="--profile-wide" ||
                      option=="--observe-wide" ? 6 : 0;
    const bool startup=option=="--startup";
    const bool early=option=="--early";
    const bool framePairs=option=="--frame-pairs";
    CHECK(argc==1 || compare || periods || startup || early || framePairs || option=="--timing");
    CHECK(SUCCEEDED(CoInitializeEx(nullptr,COINIT_MULTITHREADED)));
    const int result=run(argc==2,compare,periods,profile,observe,startup,early,framePairs);
    CoUninitialize();
    return result;
}
