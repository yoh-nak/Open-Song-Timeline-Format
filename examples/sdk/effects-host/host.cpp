// SPDX-License-Identifier: MIT
// Reference host for Portable DSP rc.5. The endpoint receives silence only.
#define NOMINMAX
#include <windows.h>
#include <fcntl.h>
#include <io.h>
#include <mmdeviceapi.h>
#include <audioclient.h>
#include <portable_dsp/gain.hpp>
#include <portable_dsp/delay.hpp>
#include <portable_dsp/loudness_meter.hpp>
#include <algorithm>
#include <array>
#include <chrono>
#include <cstring>
#include <cmath>
#include <cstdio>
#include <memory>
#include <stdexcept>
#include <string_view>
#include <vector>

namespace {
using namespace portable_dsp;
using Clock = std::chrono::steady_clock;
using Reading = LoudnessMeter::Reading;
#define REQUIRE(x) do { if (!(x)) throw std::runtime_error(#x); } while (false)
#define HR(x) do { HRESULT status=(x); if (FAILED(status)) { \
    std::fprintf(stderr,"%s HRESULT %08lx\n",#x,(unsigned long)status); throw std::runtime_error("WASAPI"); } } while(false)

template<class T> struct Com {
    T* ptr{};
    ~Com() { if (ptr) ptr->Release(); }
    T* operator->() const { return ptr; }
};
struct Event {
    HANDLE handle = CreateEventW(nullptr,FALSE,FALSE,nullptr);
    ~Event() { if (handle) CloseHandle(handle); }
};
// Diagnostic only. Keep the OS queries outside Session::process and
// outside the elapsed DSP interval. Cycle counts are not a time source.
struct ThreadSample {
    ULONG64 cpu{}, cycles{};
    bool read() noexcept {
        FILETIME created, exited, kernel, user;
        const auto thread=GetCurrentThread();
        if (!GetThreadTimes(thread,&created,&exited,&kernel,&user) ||
            !QueryThreadCycleTime(thread,&cycles)) return false;
        auto ticks=[](FILETIME t) {
            return (ULONG64(t.dwHighDateTime)<<32) | t.dwLowDateTime;
        };
        cpu=ticks(kernel)+ticks(user);
        return true;
    }
};

struct Packet {
    unsigned start, frames, queued, parts;
    double dsp_us, service_us, gap_us;
    bool forced;
    UINT64 position, timestamp;
    Reading reading;
    float wet_peak{};
    bool discarded{};
    unsigned skipped{}, catchup_parts{};
    double catchup_us{};
    double wait_us{}, acquire_us{}, release_us{};
    ThreadSample enter{}, leave{};
};

// The cached return accounts for one frame of the requested delay.
// Keep both channels independent. No allocation inside process().
struct FrameFeedbackDelay {
    Delay line;
    std::array<float,2> returned{};
    bool prepare(unsigned hz,unsigned frames) {
        returned={};
        return frames>1 && line.prepare({double(hz),1,2},frames-1);
    }
    void reset() {
        returned={};
        line.reset();
    }
    bool process(float* audio,unsigned frames) noexcept {
        for (unsigned i=0;i<frames;++i) {
            float send[2];
            for (unsigned ch=0;ch<2;++ch) {
                const float dry=audio[2*i+ch];
                send[ch]=dry+.5f*returned[ch];
                audio[2*i+ch]=.5f*dry+.5f*returned[ch];
            }
            if (!line.process(send,1)) return false;
            returned={send[0],send[1]};
        }
        return true;
    }
};

// Keep 512 frames of the delay here. Each consumed return is replaced
// with the corresponding send. Only exchange complete batches with Delay,
// regardless of host packet boundaries. Partial batches survive callbacks.
struct FeedbackDelay {
    static constexpr unsigned batch=512;
    Delay line;
    std::array<float,2*batch> pending{};
    unsigned cursor{};
    bool prepare(unsigned hz,unsigned frames) {
        if (frames<=batch || !line.prepare({double(hz),batch,2},frames-batch)) return false;
        pending.fill(0);
        cursor=0;
        return true;
    }
    void reset() noexcept {
        pending.fill(0);
        cursor=0;
        line.reset();
    }
    template<bool cross=false>
    bool process(float* audio,unsigned frames,const float* mix=nullptr,
                 const float* feedback=nullptr) noexcept {
        // Reject a bad control block before touching either samples or history.
        if (mix) for (unsigned i=0;i<frames;++i)
            if (!(mix[i]>=0.f && mix[i]<=1.f)) return false;
        if (feedback) for (unsigned i=0;i<frames;++i)
            if (!(feedback[i]>=0.f && feedback[i]<1.f)) return false;
        while (frames) {
            const unsigned count=std::min(frames,batch-cursor);
            auto* slot=pending.data()+2*cursor;
            // Cross only the delayed returns. The dry signal stays in place.
            if constexpr (cross) {
                for (unsigned i=0;i<2*count;i+=2) std::swap(slot[i],slot[i+1]);
            }
            for (unsigned i=0;i<2*count;++i) {
                // Output automation never changes the feedback coefficient.
                const float dry=audio[i], delayed=slot[i];
                const float amount=feedback ? feedback[i/2] : .5f;
                slot[i]=dry+amount*delayed;
                const float wet=mix ? mix[i/2] : .5f;
                audio[i]=(1.f-wet)*dry+wet*delayed;
            }
            cursor+=count;
            if (cursor==batch) {
                if (!line.process(pending.data(),batch)) return false;
                cursor=0;
            }
            audio+=2*count;
            if (mix) mix+=count;
            if (feedback) feedback+=count;
            frames-=count;
        }
        return true;
    }
};

void compare_feedback(unsigned hz) {
    FrameFeedbackDelay frame;
    FeedbackDelay block;
    const unsigned lag=(hz+4)/8;
    REQUIRE(frame.prepare(hz,lag) && block.prepare(hz,lag));
    const unsigned length=5*hz;
    std::vector<float> input(2*length), a(input.size()), b(input.size());
    for (unsigned i=0;i<length-4*lag;++i) {
        input[2*i]=float(.4*std::sin(.13*i));
        input[2*i+1]=float(.3*std::cos(.19*i));
    }
    // Reset with a partial batch containing both pending sends and returns.
    a=input;
    REQUIRE(block.process(a.data(),lag+17));
    constexpr unsigned widths[]{1,7,64,127,257,512,511,513,1025};
    auto run=[&](auto& engine,auto& samples) {
        engine.reset();
        samples=input;
        const auto start=Clock::now();
        for (unsigned i=0,k=0;i<length;++k) {
            const unsigned n=std::min(length-i,widths[k%std::size(widths)]);
            REQUIRE(engine.process(samples.data()+2*i,n));
            i+=n;
        }
        return std::chrono::duration<double,std::micro>(Clock::now()-start).count();
    };
    // One warm-up, then alternate the order. Exclude setup and comparison.
    std::array<double,11> serial{}, batched{};
    for (unsigned trial=0;trial<=serial.size();++trial) {
        double x,y;
        if (trial%2) { x=run(frame,a); y=run(block,b); }
        else { y=run(block,b); x=run(frame,a); }
        REQUIRE(std::memcmp(a.data(),b.data(),a.size()*sizeof(float))==0);
        if (trial) { serial[trial-1]=x; batched[trial-1]=y; }
    }
    std::sort(serial.begin(),serial.end());
    std::sort(batched.begin(),batched.end());
    std::printf("feedback comparison hz=%u frames=%u identical median_us frame=%.3f batch=%.3f\n",
                hz,length,serial[5],batched[5]);
}

enum class Stage { chain, gainOnly, delayOnly, meterOnly, packetMeter, pushOnly };

enum class Source { tone, pingLeft, pingRight };

struct Session {
    unsigned rate, length;
    std::vector<float> audio, reference, dry;
    std::vector<Packet> packets;
    GainSmoother gain;
    Delay echo;
    FeedbackDelay loop;
    const unsigned lag;
    const bool feedback;
    const Source source;
    std::array<float,1024> wet{};
    LoudnessMeter meter;
    unsigned used{}, pos{}, cursor{};
    std::array<GainRampEvent,4> events;

    explicit Session(unsigned hz, bool withEcho=false, bool repeats=false, unsigned seconds=5,
                     Source fixture=Source::tone) : rate(hz), length(seconds*hz), audio(2*length),
        reference(2*length), packets(length/16+32), lag(withEcho ? (hz+4)/8 : 0), feedback(repeats), source(fixture),
        events{{{31,0,128},{hz/2,1,256},{hz+1,.25f,0},{4*hz+7,1,64}}} {
        for (unsigned i=0;i<length;++i) {
            // Independent linear reference, including the first step on the event frame.
            double g=1;
            if (i>=31) g=1-std::min(128u,i-30)/128.;
            if (i>=hz/2) g=std::min(256u,i-hz/2+1)/256.;
            if (i>=hz+1) g=.25;
            if (i>=4*hz+7) g=.25+.75*std::min(64u,i-4*hz-6)/64.;
            const float x=input(i);
            reference[2*i]=source==Source::pingRight ? 0.f : float(x*g);
            reference[2*i+1]=source==Source::tone ? float(-.5*x*g) :
                             source==Source::pingRight ? float(x*g) : 0.f;
        }
        REQUIRE(!feedback || lag);
        REQUIRE(source==Source::tone || feedback);
        if (lag) {
            dry=reference;
            if (feedback) REQUIRE(loop.prepare(hz,lag));
            else REQUIRE(echo.prepare({double(hz),512,2},lag));
            // Full-length reference indexed by absolute frames. No SDK delay,
            // callback boundaries or circular storage in this calculation.
            std::vector<float> sends(dry.size());
            for (unsigned i=0;i<dry.size();++i) {
                const float delayed=i>=2*lag ? sends[(i-2*lag)^(source==Source::tone ? 0u : 1u)] : 0.f;
                sends[i]=feedback ? dry[i]+.5f*delayed : dry[i];
                reference[i]=.5f*dry[i]+.5f*delayed;
            }
        }
    }
    float input(unsigned i) const {
        // The second impulse falls on step 32 of the 64-frame gain ramp.
        if (source!=Source::tone) return (i==rate-1 || i==4*rate+38) ? 1.f : 0.f;
        // The feedback fixture captures four delay periods, not infinite decay.
        if (lag ? (i>=length-(feedback ? 4 : 1)*lag) : (i>rate+128 && i<4*rate)) return 0;
        return float(.5*std::sin(6.283185307179586*997*i/rate));
    }
    void prepare() {
        if (feedback) loop.reset();
        else if (lag) echo.reset();
        REQUIRE(gain.reset() && meter.reset_selection(rate,2,0,length));
        REQUIRE(!meter.read_live());
        std::fill_n(packets.begin(),used,Packet{});
        pos=used=cursor=0;
        for (unsigned i=0;i<length;++i) {
            const float x=input(i);
            audio[2*i]=source==Source::pingRight ? 0.f : x;
            audio[2*i+1]=source==Source::tone ? -.5f*x : source==Source::pingRight ? x : 0.f;
        }
    }
    // No device access, wait, logging, allocation or state preparation here.
    template<Stage stage=Stage::chain>
    bool process(unsigned frames, Packet& packet, bool omit=false) noexcept {
        constexpr unsigned widths[]{1,7,64,127,257,512};
        if (!frames || frames>length-pos) return false;
        packet.start=pos;
        packet.frames=frames;
        packet.parts=0;
        const auto end=pos+frames;
        while (pos<end) {
            const unsigned n=std::min(end-pos,widths[cursor++%6]);
            float* block=audio.data()+2*pos;
            if constexpr (stage!=Stage::pushOnly && stage!=Stage::meterOnly && stage!=Stage::delayOnly) {
                GainRampEvent local[4]{};
                unsigned count=0;
                for (auto e:events) {
                    if (e.frame_offset<pos || e.frame_offset>=pos+n || (omit && e.frame_offset==31)) continue;
                    e.frame_offset-=pos;
                    local[count++]=e;
                }
                if (!gain.process(block,n,2,local,count)) return false;
            }
            if constexpr (stage!=Stage::pushOnly && stage!=Stage::meterOnly && stage!=Stage::gainOnly) {
                if (feedback) {
                    if (source==Source::tone) {
                        if (!loop.process(block,n)) return false;
                    } else if (!loop.process<true>(block,n)) return false;
                } else if (lag) {
                    std::copy_n(block,2*n,wet.data());
                    if (!echo.process(wet.data(),n)) return false;
                    for (unsigned i=0;i<2*n;++i) block[i]=.5f*block[i]+.5f*wet[i];
                }
            }
            if constexpr (stage==Stage::chain || stage==Stage::meterOnly || stage==Stage::pushOnly) {
                if (!meter.push(block,n)) return false;
            }
            pos+=n;
            ++packet.parts;
        }
        if constexpr (stage==Stage::gainOnly || stage==Stage::delayOnly || stage==Stage::pushOnly) return true;
        if constexpr (stage==Stage::packetMeter) {
            if (!meter.push(audio.data()+2*packet.start,frames)) return false;
        }
        auto live=meter.read_live();
        if (!live) return false;
        packet.reading=*live;
        return true;
    }
    // The transport supplies a known exclusive end. Replay only while this
    // stream is quiescent. The source and its full automation must be available.
    bool advance_to(unsigned target) {
        if (!lag || target<=pos || target>=length || used>=packets.size()) return false;
        auto& hidden=packets[used];
        if (!process(target-pos,hidden)) return false;
        hidden.discarded=true;
        ++used;
        return true;
    }
    // Offline only. Rebuild a backward seek from the immutable source.
    // A target is the first frame to emit, never part of the hidden interval.
    bool seek_to(unsigned target) {
        if (!lag || target>=length) return false;
        if (target<pos) prepare();
        return target==pos || advance_to(target);
    }
    bool verify() const {
        if (pos!=length || audio!=reference) return false;
        LoudnessMeter oracle;
        if (!oracle.reset(rate,2,length)) return false;
        unsigned end=0;
        for (unsigned i=0;i<used;++i) {
            const auto& p=packets[i];
            if (p.start!=end || !oracle.push(reference.data()+2*end,p.frames)) return false;
            end+=p.frames;
            const auto expected=oracle.read_live();
            const auto& r=p.reading;
            if (!expected || r.frames!=end || r.integrated_lufs || r.gated_blocks ||
                r.sample_peak!=expected->sample_peak || r.true_peak!=expected->true_peak ||
                r.momentary_lufs!=expected->momentary_lufs || r.short_term_lufs!=expected->short_term_lufs ||
                r.max_momentary_lufs!=expected->max_momentary_lufs ||
                r.max_short_term_lufs!=expected->max_short_term_lufs ||
                r.loudness_end_frame!=expected->loudness_end_frame) return false;
        }
        return end==length && meter.read()->integrated_lufs==oracle.read()->integrated_lufs &&
               meter.read_range().range_lu==oracle.read_range().range_lu;
    }
};

// Offline replay only. Retain the packet boundaries from a validated trace,
// rotating the stage order to balance cache and scheduling effects.
template<Stage stage>
void measure(Session& s, const std::vector<unsigned>& sizes, unsigned trial, const char* name) {
    s.prepare();
    if constexpr (stage==Stage::delayOnly) s.audio=s.dry;
    if constexpr (stage==Stage::meterOnly) s.audio=s.reference;
    ULONG64 first=0,last=0;
    REQUIRE(QueryThreadCycleTime(GetCurrentThread(),&first));
    const auto start=Clock::now();
    for (auto n:sizes) REQUIRE(s.process<stage>(n,s.packets[s.used++]));
    const auto stop=Clock::now();
    REQUIRE(QueryThreadCycleTime(GetCurrentThread(),&last) && last>first);
    REQUIRE(s.pos==s.length);
    if constexpr (stage==Stage::gainOnly) REQUIRE(s.audio==s.dry);
    else if constexpr (stage==Stage::delayOnly) REQUIRE(s.audio==s.reference);
    else REQUIRE(s.verify());
    if (trial) {
        const auto us=std::chrono::duration<double,std::micro>(stop-start).count();
        std::printf("%u,%s,%u,%u,%u,%u,%.3f,%llu\n",
                    trial,name,s.rate,s.length,s.used,s.cursor,us,last-first);
    }
}

bool same_reading(const Reading& a,const Reading& b) {
    return a.frames==b.frames && a.loudness_end_frame==b.loudness_end_frame &&
           a.blocks==b.blocks && a.gated_blocks==b.gated_blocks &&
           a.momentary_lufs==b.momentary_lufs && a.short_term_lufs==b.short_term_lufs &&
           a.integrated_lufs==b.integrated_lufs && a.sample_peak==b.sample_peak &&
           a.true_peak==b.true_peak && a.true_peak_dbtp==b.true_peak_dbtp &&
           a.max_momentary_lufs==b.max_momentary_lufs && a.max_short_term_lufs==b.max_short_term_lufs &&
           a.max_momentary_start_frame==b.max_momentary_start_frame &&
           a.max_short_term_start_frame==b.max_short_term_start_frame;
}

// Offline only. Preserve each distinct prefix outside the timing interval.
// Cap storage for arbitrary input schedules, including one-frame packets.
void meter_cost(Session& s,const std::vector<unsigned>& sizes) {
    REQUIRE(sizes.size()<=4096);
    LoudnessMeter oracle;
    REQUIRE(oracle.reset(s.rate,2,s.length));
    std::vector<LoudnessMeter> prefixes;
    prefixes.reserve(sizes.size());
    std::vector<Reading> expected;
    unsigned offset=0;
    for (auto n:sizes) {
        REQUIRE(oracle.push(s.reference.data()+2*offset,n));
        prefixes.push_back(oracle);
        expected.push_back(oracle.read_live().value());
        offset+=n;
    }
    const auto final=oracle.read().value();
    const auto range=oracle.read_range();
    constexpr const char* names[]{"push","read_live","push_live"};
    std::puts("trial,stage,hz,frames,packets,blocks,elapsed_us,cycles");
    for (unsigned trial=0;trial<=6;++trial) {
        for (unsigned i=0;i<3;++i) {
            const auto k=(trial+i)%3;
            s.prepare();
            s.audio=s.reference;
            ULONG64 first=0,last=0;
            REQUIRE(QueryThreadCycleTime(GetCurrentThread(),&first));
            const auto start=Clock::now();
            if (k==1) {
                for (const auto& prefix:prefixes) {
                    auto live=prefix.read_live();
                    REQUIRE(live);
                    s.packets[s.used++].reading=*live;
                }
            } else if (k==0) {
                for (auto n:sizes) REQUIRE(s.process<Stage::pushOnly>(n,s.packets[s.used++]));
            } else {
                for (auto n:sizes) REQUIRE(s.process<Stage::meterOnly>(n,s.packets[s.used++]));
            }
            const auto stop=Clock::now();
            REQUIRE(QueryThreadCycleTime(GetCurrentThread(),&last) && last>first);
            REQUIRE(s.used==sizes.size());
            if (k!=0) {
                for (unsigned j=0;j<s.used;++j)
                    REQUIRE(same_reading(s.packets[j].reading,expected[j]));
            }
            if (k!=1) {
                REQUIRE(s.pos==s.length && same_reading(s.meter.read().value(),final));
                const auto r=s.meter.read_range();
                REQUIRE(r.windows==range.windows && r.gated_windows==range.gated_windows &&
                        r.low_lufs==range.low_lufs && r.high_lufs==range.high_lufs &&
                        r.range_lu==range.range_lu);
            }
            if (trial) {
                const auto us=std::chrono::duration<double,std::micro>(stop-start).count();
                std::printf("%u,%s,%u,%u,%u,%u,%.3f,%llu\n",
                            trial,names[k],s.rate,s.length,s.used,s.cursor,us,last-first);
            }
        }
    }
}

void stages(bool meter) {
    unsigned hz=0;
    REQUIRE(std::scanf("%u",&hz)==1 && (hz==44100 || hz==48000));
    Session s(hz,true,true,30);
    std::vector<unsigned> sizes;
    unsigned n=0,total=0;
    while (std::scanf("%u",&n)==1) {
        REQUIRE(n && n<=s.length-total && sizes.size()<s.packets.size());
        sizes.push_back(n);
        total+=n;
    }
    REQUIRE(std::feof(stdin) && total==s.length);
    if (meter) return meter_cost(s,sizes);
    using Run=void (*)(Session&,const std::vector<unsigned>&,unsigned,const char*);
    constexpr Run runs[]{measure<Stage::gainOnly>,measure<Stage::delayOnly>,
                         measure<Stage::meterOnly>,measure<Stage::chain>,measure<Stage::packetMeter>};
    constexpr const char* names[]{"gain","delay","meter","chain","packet_meter"};
    std::puts("trial,stage,hz,frames,packets,blocks,elapsed_us,cycles");
    for (unsigned trial=0;trial<=5;++trial) {
        for (unsigned i=0;i<5;++i) {
            const auto k=(trial+i)%5;
            runs[k](s,sizes,trial,names[k]);
        }
    }
}

void replay(unsigned hz) {
    Session s(hz);
    for (unsigned pass=0;pass<3;++pass) {
        s.prepare();
        while (s.pos<s.length) {
            const unsigned n=std::min(s.length-s.pos,pass==1 ? 127u : 480u);
            REQUIRE(s.process(n,s.packets.at(s.used++),pass==2));
        }
        REQUIRE(s.verify()==(pass!=2));
    }
    std::printf("replay hz=%u frames=%u reset=ok omitted-event=detected\n",hz,s.length);
}

void echo_replay(unsigned hz) {
    Session s(hz,true);
    for (unsigned pass=0;pass<4;++pass) {
        s.prepare();
        const unsigned cut=pass==0 ? 0 : (pass==3 ? 4 : pass)*hz;
        while (s.pos<s.length) {
            // Model an erroneous history reset at each of the three source positions.
            if (cut && s.pos==cut) s.echo.reset();
            const unsigned end=s.pos<cut ? cut : s.length;
            REQUIRE(s.process(std::min(127u,end-s.pos),s.packets.at(s.used++)));
        }
        REQUIRE(s.verify()==(cut==0));
        if (cut) {
            const auto first=2*cut, last=2*(cut+s.lag);
            REQUIRE(std::equal(s.audio.begin(),s.audio.begin()+first,s.reference.begin()));
            REQUIRE(!std::equal(s.audio.begin()+first,s.audio.begin()+last,s.reference.begin()+first));
            REQUIRE(std::equal(s.audio.begin()+last,s.audio.end(),s.reference.begin()+last));
        }
    }
    std::printf("echo hz=%u lag=%u frames=%u cleared-history=3/3 detected\n",hz,s.lag,s.length);
}

unsigned skip_frames(unsigned hz, unsigned index) {
    // Round half up at 44.1 kHz, matching the delay convention.
    constexpr unsigned milliseconds[]{50,125,175};
    return (hz*milliseconds[index]+500)/1000;
}

void check_advance(unsigned hz) {
    Session s(hz,true);
    // The half-open gap can end on an event, cut a ramp or cross the
    // entire delay line. Exercise the gap at the start and near the tail too.
    const std::array<std::array<unsigned,2>,8> cases{{
        {0,31}, {31,32}, {hz/2-1,hz/2+33}, {hz,hz+1},
        {hz,hz+skip_frames(hz,0)}, {2*hz,2*hz+s.lag},
        {4*hz,4*hz+skip_frames(hz,2)}, {s.length-s.lag-1,s.length-1}
    }};
    for (auto gap:cases) {
        s.prepare();
        if (gap[0]) REQUIRE(s.process(gap[0],s.packets.at(s.used++)));
        REQUIRE(!s.advance_to(s.pos) && !s.advance_to(0) && !s.advance_to(s.length));
        REQUIRE(s.pos==gap[0] && s.advance_to(gap[1]));
        REQUIRE(s.pos==gap[1]);
        while (s.pos<s.length)
            REQUIRE(s.process(std::min(257u,s.length-s.pos),s.packets.at(s.used++)));
        REQUIRE(s.verify());
    }
    // Negative controls inspect the resumed output, not just the discarded PCM.
    for (unsigned fault=0;fault<2;++fault) {
        s.prepare();
        REQUIRE(s.process(hz,s.packets.at(s.used++)));
        const auto resume=hz+skip_frames(hz,0);
        if (fault==0) s.events[2].frame_offset=s.length; // miss the step inside the gap
        REQUIRE(s.advance_to(resume));
        s.events[2].frame_offset=hz+1;
        if (fault==1) s.echo.reset();
        REQUIRE(s.process(s.length-resume,s.packets.at(s.used++)));
        REQUIRE(!std::equal(s.audio.begin()+2*resume,s.audio.begin()+2*(resume+s.lag),
                            s.reference.begin()+2*resume));
    }
    std::printf("advance hz=%u boundaries=8/8 invalid-targets=rejected missed-step/reset=detected\n",hz);
}

void ping_seek(unsigned hz,unsigned side) {
    const auto source=side ? Source::pingRight : Source::pingLeft;
    Session s(hz,true,true,5,source);
    s.prepare();
    const unsigned hit=hz-1, second=4*hz+38, lag=s.lag;
    // Reference prefix meter advances on the uninterrupted absolute waveform.
    LoudnessMeter oracle;
    unsigned end=0;
    REQUIRE(oracle.reset(hz,2,s.length));
    const unsigned targets[]{hit+lag-1,hit+lag,hit+lag+1,hit+2*lag,hit+5*lag,
                             4*hz+7,second,second+lag,second+3*lag,hit+lag,0,second+2*lag};
    for (auto target:targets) {
        const auto from=s.pos;
        const unsigned begin=target<from ? 0 : from;
        REQUIRE(s.seek_to(target) && s.pos==target);
        if (target>begin) {
            const auto& hidden=s.packets[s.used-1];
            REQUIRE(hidden.discarded && hidden.start==begin && hidden.frames==target-begin);
        }
        // An unchanged target is a no-op, an invalid one cannot consume audio.
        const unsigned used=s.used;
        REQUIRE(s.seek_to(target) && !s.seek_to(s.length) && s.used==used && s.pos==target);
        if (target<end) {
            REQUIRE(oracle.reset(hz,2,s.length));
            end=0;
        }
        if (target>end) REQUIRE(oracle.push(s.reference.data()+2*end,target-end));
        if (target) REQUIRE(same_reading(s.meter.read_live().value(),oracle.read_live().value()));
        else REQUIRE(!s.meter.read_live());
        const unsigned n=std::min(257u,s.length-target);
        auto& packet=s.packets.at(s.used++);
        REQUIRE(s.process(n,packet) && !packet.discarded && packet.start==target);
        REQUIRE(std::equal(s.audio.begin()+2*target,s.audio.begin()+2*s.pos,s.reference.begin()+2*target));
        REQUIRE(oracle.push(s.reference.data()+2*target,n));
        end=s.pos;
        REQUIRE(same_reading(packet.reading,oracle.read_live().value()));
        std::printf("%u,%u,%u,%u,%u,%u,%.9g,%.9g,%u\n",hz,side,from,target,target-begin,n,
                    s.audio[2*target],s.audio[2*target+1],packet.reading.frames);
    }
    REQUIRE(s.process(s.length-s.pos,s.packets.at(s.used++)) && s.verify());
    // Resetting at the destination or dropping the ramp must change the echo.
    for (unsigned fault=0;fault<2;++fault) {
        s.prepare();
        if (fault) s.events[3].frame_offset=s.length;
        REQUIRE(s.seek_to(second+lag));
        if (!fault) s.loop.reset();
        REQUIRE(s.process(1,s.packets.at(s.used++)));
        const unsigned wet=2*(second+lag)+(1-side);
        REQUIRE(s.audio[wet]!=s.reference[wet]);
    }
}

void ping_tail(unsigned hz) {
    const unsigned lag=(hz+4)/8, length=5*hz;
    FeedbackDelay delay;
    REQUIRE(delay.prepare(hz,lag));
    std::vector<float> dry(2*length), reference(2*length);
    // Independent absolute-frame reference, with unequal stereo input.
    for (unsigned i=0;i<hz;++i) {
        dry[2*i]=float(.4*std::sin(6.283185307179586*311*i/hz));
        dry[2*i+1]=float(.2*std::sin(6.283185307179586*443*i/hz));
    }
    auto send=dry;
    for (unsigned i=0;i<length;++i) for (unsigned ch=0;ch<2;++ch) {
        const float wet=i<lag ? 0.f : .5f*send[2*(i-lag)+(1-ch)];
        send[2*i+ch]+=wet;
        reference[2*i+ch]=.5f*dry[2*i+ch]+wet;
    }
    auto tail=dry;
    REQUIRE(delay.process<true>(tail.data(),length) && tail==reference);
    delay.reset();
    tail=dry;
    constexpr unsigned widths[]{1,7,64,127,257,512,513};
    for (unsigned i=0,k=0;i<length;++k) {
        const auto n=std::min(length-i,widths[k%7]);
        REQUIRE(delay.process<true>(tail.data()+2*i,n));
        i+=n;
    }
    REQUIRE(tail==reference);
    for (unsigned channel=0;channel<2;++channel) {
        delay.reset();
        std::vector<float> hit(2*(6*lag+1));
        hit[channel]=1;
        REQUIRE(delay.process<true>(hit.data(),6*lag+1));
        for (unsigned j=0;j<=6;++j) {
            const unsigned side=channel^(j%2);
            REQUIRE(hit[2*j*lag+side]==std::ldexp(.5f,j ? 1-int(j) : 0));
            REQUIRE(hit[2*j*lag+1-side]==0);
        }
    }
    auto cut=tail;
    std::fill(cut.begin()+2*hz,cut.end(),0.f);
    const std::vector<float> silence(2*length);
    const std::vector<float>* inputs[]{&silence,&cut,&tail};
    constexpr const char* names[]{"silence","cut","tail"};
    for (unsigned trial=0;trial<=6;++trial) for (unsigned j=0;j<3;++j) {
        const auto k=(trial+j)%3;
        const auto& audio=*inputs[k];
        LoudnessMeter meter,oracle;
        REQUIRE(meter.reset(hz,2,length) && oracle.reset(hz,2,length));
        REQUIRE(meter.push(audio.data(),hz) && oracle.push(audio.data(),length));
        ULONG64 first=0,last=0;
        REQUIRE(QueryThreadCycleTime(GetCurrentThread(),&first));
        const auto begin=Clock::now();
        for (unsigned i=hz;i<length;i+=hz/100)
            REQUIRE(meter.push(audio.data()+2*i,hz/100));
        const auto end=Clock::now();
        REQUIRE(QueryThreadCycleTime(GetCurrentThread(),&last) && last>first);
        REQUIRE(same_reading(meter.read().value(),oracle.read().value()));
        REQUIRE(same_reading(meter.read_live().value(),oracle.read_live().value()));
        REQUIRE(meter.read_range().range_lu==oracle.read_range().range_lu);
        float peak=0;
        for (unsigned i=2*(length-lag);i<2*length;++i) peak=std::max(peak,std::abs(audio[i]));
        REQUIRE((peak>0)==(k==2));
        if (trial) std::printf("%u,%u,%s,%u,%u,%.9g,%.3f,%llu\n",hz,trial,names[k],lag,4*hz,
                               peak,std::chrono::duration<double,std::micro>(end-begin).count(),last-first);
    }
}

// Offline [begin,end) playback. Only the source wraps. The meter and delay
// follow the monotonic output clock, including the final zero-input tail.
struct LoopRender {
    std::vector<float> dry, cut, kept;
};

LoopRender render_loop(unsigned hz,const std::vector<float>& source,unsigned begin,
                       unsigned end,unsigned passes,unsigned tail,unsigned halfRamp=0,
                       int redirect=-1) {
    REQUIRE(begin<end && end<=source.size()/2 && passes>0);
    const unsigned span=end-begin, lag=(hz+4)/8;
    REQUIRE(halfRamp<span/2);
    REQUIRE(redirect==-1 || (redirect>=0 && halfRamp>=2 && unsigned(redirect)<halfRamp));
    const unsigned rise=halfRamp/2;
    // Each pass restores unity at its midpoint, then starts a fade to 1/4
    // half a ramp before the wrap. Only the source cursor rewinds.
    const GainRampEvent events[]{{span/2,1.f,0},{span-halfRamp,.25f,2*halfRamp}};
    GainSmoother gain;
    const auto total=UINT64(span)*passes+tail;
    REQUIRE(total<=30ull*hz);
    const unsigned length=static_cast<unsigned>(total), stop=length-tail;
    LoopRender out;
    out.dry.resize(2*length);
    out.cut.resize(2*length);
    out.kept.resize(2*length);
    // Expand the input independently of the packet reader. For the reference
    // use absolute frame indices instead of the SDK delay or batch cache.
    for (unsigned i=0;i<stop;++i) {
        const unsigned f=i%span;
        float g=1;
        if (halfRamp) {
            if (f>=span-halfRamp) g=1.f-.75f*(f-(span-halfRamp)+1)/(2*halfRamp);
            else if (i>=span && f<span/2) {
                if (redirect>=0 && f>=unsigned(redirect)) {
                    // Absolute reference: the replacement starts from the last
                    // applied gain and takes its first step on the event frame.
                    const float prior=1.f-.75f*(halfRamp+unsigned(redirect))/(2*halfRamp);
                    g=prior+(1.f-prior)*std::min(rise,f-unsigned(redirect)+1)/rise;
                } else g=1.f-.75f*std::min(2*halfRamp,halfRamp+f+1)/(2*halfRamp);
            }
        }
        for (unsigned ch=0;ch<2;++ch)
            out.dry[2*i+ch]=g*source[2*(begin+f)+ch];
    }
    auto sends=out.dry, expected=out.dry;
    for (unsigned i=0;i<2*length;++i) {
        const float wet=i<2*lag ? 0.f : .5f*sends[(i-2*lag)^1u];
        sends[i]+=wet;
        expected[i]=.5f*out.dry[i]+wet;
    }
    FeedbackDelay kept,cut;
    LoudnessMeter meter,oracle;
    REQUIRE(kept.prepare(hz,lag) && cut.prepare(hz,lag));
    REQUIRE(meter.reset(hz,2,length) && oracle.reset(hz,2,length));
    constexpr unsigned widths[]{1,7,64,127,257,512,1025};
    unsigned pos=0,read=begin,wraps=0;
    for (unsigned k=0;pos<length;++k) {
        const auto start=pos;
        const auto limit=pos+std::min(widths[k%7],length-pos);
        while (pos<limit) {
            if (pos<stop && read==end) {
                read=begin;
                ++wraps;
                cut.reset(); // Deliberately wrong comparison, never reset kept.
            }
            const auto n=pos<stop ? std::min(end-read,limit-pos) : limit-pos;
            auto* block=out.kept.data()+2*pos;
            auto* cleared=out.cut.data()+2*pos;
            if (pos<stop) {
                std::copy_n(source.data()+2*read,2*n,block);
                if (halfRamp) {
                    const unsigned f=read-begin;
                    GainRampEvent local[3]{};
                    unsigned count=0;
                    // No wrap on pass one. Half-open blocks deliver each event once.
                    if (wraps && redirect>=0 && unsigned(redirect)>=f && unsigned(redirect)<f+n)
                        local[count++]={unsigned(redirect)-f,1.f,rise};
                    for (auto event:events) {
                        if (event.frame_offset<f || event.frame_offset>=f+n) continue;
                        event.frame_offset-=f;
                        local[count++]=event;
                    }
                    REQUIRE(gain.process(block,n,2,local,count));
                    REQUIRE(std::equal(block,block+2*n,out.dry.data()+2*pos));
                }
                read+=n;
            }
            std::copy_n(block,2*n,cleared);
            REQUIRE(kept.process<true>(block,n) && cut.process<true>(cleared,n));
            REQUIRE(meter.push(block,n));
            pos+=n;
        }
        REQUIRE(oracle.push(expected.data()+2*start,pos-start));
        REQUIRE(same_reading(meter.read_live().value(),oracle.read_live().value()));
    }
    REQUIRE(wraps==passes-1 && out.kept==expected);
    REQUIRE(same_reading(meter.read().value(),oracle.read().value()));
    REQUIRE(meter.read_range().range_lu==oracle.read_range().range_lu);
    return out;
}

void ping_loop(unsigned hz) {
    const unsigned lag=(hz+4)/8, begin=37, passes=8;
    for (unsigned side:{0u,1u}) for (unsigned span:{lag-1,lag,lag+1,4*lag+37}) {
        const unsigned end=begin+span;
        std::vector<float> source(2*(end+1));
        source[2*begin-1]=source[2*end]=1; // Outside the selected region.
        source[2*(end-1)+side]=.5f;
        const auto out=render_loop(hz,source,begin,end,passes,4*lag);
        for (unsigned pass=1;pass<=passes;++pass) {
            const unsigned at=span*pass-1+lag;
            const auto ch=1-side;
            REQUIRE(out.kept[2*at+ch]>=.25f);
            if (pass<passes) REQUIRE(out.cut[2*at+ch]==0);
            std::printf("%u,%u,%u,%u,%u,%u,%.9g,%.9g,%.9g\n",hz,side,span,lag,pass,at,
                        out.kept[2*at],out.kept[2*at+1],out.cut[2*at+ch]);
        }
    }
}

void ping_automation(unsigned hz) {
    const unsigned lag=(hz+4)/8, begin=37, passes=8;
    for (unsigned side:{0u,1u}) for (unsigned span:{lag-1,lag,lag+1}) {
        std::vector<float> source(2*(begin+span+1));
        for (unsigned i=0;i<span;++i) source[2*(begin+i)+side]=.5f;
        auto out=render_loop(hz,source,begin,begin+span,passes,4*lag,32);
        for (unsigned lap=1;lap<passes;++lap) {
            for (unsigned f:{span-1,span,span+31,span+32,span+span/2}) {
                const auto at=(lap-1)*span+f;
                std::printf("%u,%u,%u,%u,%u,%.9g,%.9g,%.9g,%.9g\n",hz,side,span,lap,at,
                            out.dry[2*at+side],out.kept[2*at],out.kept[2*at+1],out.cut[2*at+1-side]);
            }
        }
    }
}

void ping_redirect(unsigned hz) {
    const unsigned lag=(hz+4)/8, begin=37, passes=4;
    for (unsigned side:{0u,1u}) for (unsigned offset:{0u,1u,31u}) {
        const unsigned span=lag+1;
        std::vector<float> source(2*(begin+span));
        for (unsigned i=0;i<span;++i) source[2*(begin+i)+side]=.5f;
        auto out=render_loop(hz,source,begin,begin+span,passes,4*lag,32,offset);
        for (unsigned lap=1;lap<passes;++lap) {
            const unsigned event=lap*span+offset;
            for (unsigned at:{event-1,event,event+1,event+14,event+15,event+16,event+lag}) {
                std::printf("%u,%u,%u,%u,%u,%.9g,%.9g,%.9g\n",hz,side,offset,lap,at,
                            out.dry[2*at+side],out.kept[2*at],out.kept[2*at+1]);
            }
        }
    }
}

void listen_loop(bool automate,bool redirect=false) {
    constexpr unsigned hz=48000;
    std::vector<float> source(2*hz);
    constexpr double notes[]{220,329.63,440};
    constexpr unsigned starts[]{6000,21000,43200};
    for (unsigned k=0;k<3;++k) for (unsigned n=0;n<4800;++n) {
        const double t=double(n)/hz, phase=6.283185307179586*notes[k]*t;
        source[2*(starts[k]+n)+k%2]=float(std::min(1.,n/40.)*std::exp(-50*t)*
            std::min(1.,(4799-n)/240.)*(.55*std::sin(phase)+.15*std::sin(3*phase)));
    }
    const auto out=render_loop(hz,source,0,hz,4,hz,automate ? 4096 : 0,redirect ? 0 : -1);
    REQUIRE(_setmode(_fileno(stdout),_O_BINARY)!=-1);
    for (const auto* clip:{&out.dry,&out.cut,&out.kept})
        REQUIRE(std::fwrite(clip->data(),sizeof(float),clip->size(),stdout)==clip->size());
    REQUIRE(std::fflush(stdout)==0);
}

enum class Automation { fixed, mix, feedback, both };

// A new event takes over from the last sample of the interrupted ramp.
struct ControlLane {
    GainSmoother gain;
    std::vector<GainRampEvent> events;
    std::array<float,1025> values{};
    float initial=.5f;

    float reference(unsigned frame) const {
        float value=initial;
        for (size_t i=0;i<events.size();++i) {
            const auto& e=events[i];
            if (frame<e.frame_offset) break;
            auto steps=frame-e.frame_offset+1;
            if (i+1<events.size())
                steps=std::min(steps,events[i+1].frame_offset-e.frame_offset);
            if (steps>=e.ramp_frames) value=e.linear_gain;
            else value+=(e.linear_gain-value)*float(steps)/float(e.ramp_frames);
        }
        return value;
    }
    const float* render(unsigned first,unsigned n) {
        if (events.empty()) return nullptr;
        GainRampEvent local[5]{};
        REQUIRE(events.size()<=5 && n<=values.size());
        unsigned count=0;
        for (auto event:events) {
            if (event.frame_offset<first || event.frame_offset>=first+n) continue;
            event.frame_offset-=first;
            local[count++]=event;
        }
        std::fill_n(values.data(),n,1.f);
        REQUIRE(gain.process(values.data(),n,1,local,count));
        for (unsigned j=0;j<n;++j) REQUIRE(values[j]==reference(first+j));
        return values.data();
    }
};

// Keep both feedback histories warm. Crossfade only their audible outputs.
enum class TimeMode { fixed, switchTime, reverseFade };

struct TimePair {
    FeedbackDelay shortLine,longLine;
    ControlLane mix;
    bool prepare(unsigned hz,unsigned lag,TimeMode mode) {
        const unsigned sw=hz+2*lag-32, drop=2*hz+lag-64;
        mix.initial=0.f;
        mix.events.clear();
        if (mode==TimeMode::switchTime)
            mix.events={{sw,1.f,64},{drop,0.f,64},{3*hz-64,1.f,64}};
        if (mode==TimeMode::reverseFade)
            mix.events={{sw,1.f,64},{sw+32,0.f,64},{sw+48,1.f,64},
                        {drop,0.f,64},{drop+16,1.f,64}};
        return shortLine.prepare(hz,lag) && (mix.events.empty() || longLine.prepare(hz,2*lag));
    }
    void reset() {
        shortLine.reset();
        if (!mix.events.empty()) {
            longLine.reset();
            REQUIRE(mix.gain.reset(mix.initial));
        }
    }
    bool render(unsigned pos,float* audio,unsigned n,const float* wet,const float* amount) {
        if (mix.events.empty()) return shortLine.process<true>(audio,n,wet,amount);
        std::array<float,2050> other;
        if (n>other.size()/2) return false;
        const auto* weights=mix.render(pos,n);
        std::copy_n(audio,2*n,other.data());
        if (!shortLine.process<true>(audio,n,wet,amount) ||
            !longLine.process<true>(other.data(),n,wet,amount)) return false;
        for (unsigned i=0;i<n;++i) {
            const float x=weights[i];
            for (unsigned j=2*i;j<2*i+2;++j) audio[j]=(1-x)*audio[j]+x*other[j];
        }
        return true;
    }
};

// Stopped transport only. Retain the source and both event lists across seeks.
void seek_controls(unsigned hz,const std::vector<float>& input,const std::vector<float>& expected,
                   ControlLane& balance,ControlLane& feedback,TimeMode change) {
    const unsigned lag=(hz+4)/8, length=5*hz;
    const unsigned down=hz-64, reveal=hz+2*lag-64, drop=2*hz+lag-64, back=3*hz-64;
    TimePair delay;
    REQUIRE(delay.prepare(hz,lag,change));
    LoudnessMeter meter,oracle;
    unsigned pos=0,k=0;
    auto reset=[&] {
        delay.reset();
        REQUIRE(balance.gain.reset(.5f) && feedback.gain.reset(.5f));
        REQUIRE(meter.reset(hz,2,length));
        pos=k=0;
    };
    reset();
    auto process=[&](float* block,unsigned n) {
        std::copy_n(input.data()+2*pos,2*n,block);
        REQUIRE(delay.render(pos,block,n,balance.render(pos,n),feedback.render(pos,n)));
        REQUIRE(std::equal(block,block+2*n,expected.data()+2*pos));
        REQUIRE(meter.push(block,n));
        pos+=n;
    };
    auto seek=[&](unsigned target) {
        if (target>=length) return false;
        if (target<pos) reset();
        constexpr unsigned widths[]{1,7,64,127,257,512,1025};
        float scratch[2050];
        while (pos<target) process(scratch,std::min(target-pos,widths[k++%7]));
        return true;
    };
    const unsigned sw=hz+2*lag-32;
    const std::vector<unsigned> targets=change==TimeMode::reverseFade ? std::vector<unsigned>{
        sw-1,sw,sw+31,sw+32,sw+33,sw+47,sw+48,sw+49,sw+110,sw+111,sw+112,
        hz+4*lag,drop-1,drop,drop+15,drop+16,drop+17,drop+78,drop+79,drop+80,
        sw+32,drop+16,0u,257u,length-1} : change==TimeMode::switchTime ? std::vector<unsigned>{
        sw-1,sw,sw+31,sw+32,sw+63,sw+64,hz+3*lag,hz+4*lag,
        drop-1,drop,drop+31,drop+32,drop+63,drop+64,back,back+31,back+63,3*hz,
        sw+32,0u,257u,length-1} : std::vector<unsigned>{down,down+31,hz,hz+lag,reveal+31,hz+2*lag,hz+3*lag,
                          drop+31,drop+32,drop+48,drop+63,drop+64,back+31,3*hz,
                          hz+2*lag,0u,257u,length-1};
    for (unsigned target:targets) {
        const unsigned from=pos, n=std::min(257u,length-target);
        REQUIRE(!seek(length) && pos==from);
        REQUIRE(seek(target) && pos==target);
        // Oracle always consumes the uninterrupted prefix in one call.
        REQUIRE(oracle.reset(hz,2,length));
        if (target) {
            REQUIRE(oracle.push(expected.data(),target));
            REQUIRE(same_reading(meter.read_live().value(),oracle.read_live().value()));
        }
        float resumed[514];
        process(resumed,n);
        REQUIRE(oracle.push(expected.data()+2*target,n));
        const auto reading=meter.read_live().value();
        REQUIRE(same_reading(reading,oracle.read_live().value()));
        REQUIRE(same_reading(meter.read().value(),oracle.read().value()));
        REQUIRE(meter.read_range().range_lu==oracle.read_range().range_lu);
        if (change!=TimeMode::fixed) std::printf("%.9g,",delay.mix.values[0]);
        std::printf("%u,%u,%u,%u,%u,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g,%u\n",hz,from,target,
                    target<from ? target : target-from,n,balance.values[0],feedback.values[0],
                    resumed[0],resumed[1],resumed[2*n-2],resumed[2*n-1],reading.frames);
    }
}

std::vector<float> control_replay(unsigned hz,const std::vector<float>& input,bool report,Automation mode,bool seek=false,TimeMode change=TimeMode::fixed) {
    const unsigned lag=(hz+4)/8, length=5*hz;
    REQUIRE(input.size()==2*length);
    ControlLane balance,feedback;
    const unsigned down=hz-64, up=hz+lag-32, back=3*hz-64;
    if (mode==Automation::mix)
        balance.events={{down,0.f,64},{up,1.f,64},{back,.5f,64}};
    if (mode==Automation::feedback)
        feedback.events={{down,0.f,64},{2*hz-32,.75f,64},{3*hz+4*lag-32,.25f,64}};
    const unsigned reveal=hz+2*lag-64, drop=2*hz+lag-64;
    if (mode==Automation::both) {
        balance.events={{down,0.f,64},{reveal,1.f,64},{drop+32,.25f,64},{back,.5f,64}};
        feedback.events={{down,.75f,64},{drop,0.f,64},{back,.5f,64}};
    }
    std::vector<float> expected(input.size()), send(input.size());
    for (unsigned i=0;i<length;++i) {
        const float wet=balance.reference(i), amount=feedback.reference(i);
        for (unsigned ch=0;ch<2;++ch) {
            const unsigned j=2*i+ch;
            const float delayed=i>=lag ? send[(j-2*lag)^1u] : 0.f;
            send[j]=input[j]+amount*delayed;
            expected[j]=(1.f-wet)*input[j]+wet*delayed;
        }
    }
    TimePair delay;
    REQUIRE(delay.prepare(hz,lag,change));
    if (change!=TimeMode::fixed) {
        std::fill(send.begin(),send.end(),0.f);
        for (unsigned i=0;i<length;++i) {
            const float wet=balance.reference(i), amount=feedback.reference(i), x=delay.mix.reference(i);
            for (unsigned ch=0;ch<2;++ch) {
                const unsigned j=2*i+ch;
                const float echo=i>=2*lag ? send[(j-4*lag)^1u] : 0.f;
                send[j]=input[j]+amount*echo;
                expected[j]=(1-x)*expected[j]+x*((1-wet)*input[j]+wet*echo);
            }
        }
    }
    auto output=input;
    constexpr unsigned widths[]{1,7,64,127,257,512,1025};
    for (unsigned pass=0;pass<2;++pass) {
        delay.reset();
        REQUIRE(balance.gain.reset(.5f) && feedback.gain.reset(.5f));
        output=input;
        LoudnessMeter meter,oracle;
        REQUIRE(meter.reset(hz,2,length) && oracle.reset(hz,2,length));
        for (unsigned i=0,k=0;i<length;++k) {
            const unsigned n=std::min(length-i,pass ? widths[k%7] : 64u);
            auto* block=output.data()+2*i;
            REQUIRE(delay.render(i,block,n,balance.render(i,n),feedback.render(i,n)));
            REQUIRE(meter.push(block,n) && oracle.push(expected.data()+2*i,n));
            REQUIRE(same_reading(meter.read_live().value(),oracle.read_live().value()));
            i+=n;
        }
        REQUIRE(output==expected && same_reading(meter.read().value(),oracle.read().value()));
        REQUIRE(meter.read_range().range_lu==oracle.read_range().range_lu);
    }
    if (seek) seek_controls(hz,input,output,balance,feedback,change);
    if (report && mode==Automation::both) {
        for (unsigned start:{down,hz+lag,reveal,drop,drop+32,back}) {
            for (unsigned i:{start-1,start,start+31,start+32,start+63,start+64}) {
                const auto next=i+lag;
                std::printf("%u,%u,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g\n",hz,i,balance.reference(i),
                            feedback.reference(i),output[2*i],output[2*i+1],
                            output[2*next],output[2*next+1]);
            }
        }
    } else if (report && mode==Automation::feedback) {
        for (unsigned start:{down,2*hz-32,3*hz+4*lag-32}) {
            for (unsigned i:{start-1,start,start+31,start+32,start+63,start+64}) {
                const unsigned next=i+lag;
                std::printf("%u,%u,%.9g,%.9g,%.9g,%.9g,%.9g\n",hz,i,feedback.reference(i),output[2*i],
                            output[2*i+1],output[2*next],output[2*next+1]);
            }
        }
    } else if (report) {
        for (unsigned i:{down-1,down,down+31,hz-1,hz,up-1,up,up+31,up+32,up+63,up+64,
                        hz+2*lag,2*hz,2*hz+lag,back-1,back,back+31,3*hz-1,3*hz})
            std::printf("%u,%u,%.9g,%.9g,%.9g,%.9g,%.9g\n",hz,i,balance.reference(i),input[2*i],input[2*i+1],
                        output[2*i],output[2*i+1]);
    }
    return output;
}

void check_both(unsigned hz,bool seek=false,TimeMode change=TimeMode::fixed) {
    const unsigned lag=(hz+4)/8;
    std::vector<float> input(10*hz);
    input[2*hz]=.5f;
    for (unsigned i=2*hz-64;i<3*hz;++i) input[2*i+1]=-.25f;
    const auto out=control_replay(hz,input,!seek,Automation::both,seek,change);
    REQUIRE(out[2*hz]==.5f && out[2*(hz+lag)+1]==0.f);
    if (change==TimeMode::reverseFade) {
        REQUIRE(out[2*(hz+2*lag)]==.375f*65/128 && out[2*(hz+2*lag)+1]==.5f*63/128);
        REQUIRE(out[2*(hz+4*lag)]==.375f);
        return;
    }
    if (change!=TimeMode::fixed) {
        REQUIRE(out[2*(hz+2*lag)]==.375f*31/64 && out[2*(hz+2*lag)+1]==.5f*33/64);
        REQUIRE(out[2*(hz+3*lag)+1]==0.f && out[2*(hz+4*lag)]==.375f);
        return;
    }
    REQUIRE(out[2*(hz+2*lag)]==.375f && out[2*(hz+3*lag)+1]==.28125f);
    FeedbackDelay delay;
    REQUIRE(delay.prepare(hz,lag));
    std::vector<float> impulse(2*(lag+1));
    impulse[0]=1;
    REQUIRE(delay.process<true>(impulse.data(),lag));
    for (float bad:{-.01f,1.01f,NAN,INFINITY}) {
        float guard[]{1,2,3,4};
        const float wet[]{1,bad}, amount[]{0,.5f};
        REQUIRE(!delay.process<true>(guard,2,wet,amount));
        REQUIRE(guard[0]==1 && guard[1]==2 && guard[2]==3 && guard[3]==4);
    }
    const float wet=1, amount=0;
    REQUIRE(delay.process<true>(impulse.data()+2*lag,1,&wet,&amount));
    REQUIRE(impulse[2*lag+1]==1.f);
}

void check_mix(unsigned hz) {
    const unsigned lag=(hz+4)/8;
    std::vector<float> input(10*hz);
    // Distinct source levels make a channel swap or an input-gain ramp observable.
    for (unsigned i=0;i<5*hz;++i) {
        input[2*i]=i<hz ? .25f : i==hz ? .5f : 0.f;
        input[2*i+1]=i>=2*hz ? -.125f : 0.f;
    }
    const auto output=control_replay(hz,input,true,Automation::mix);
    REQUIRE(output[2*hz]==.5f && output[2*hz+1]==0.f);
    REQUIRE(output[2*(hz+lag)+1]>.25f && output[2*(hz+2*lag)]>.25f);
}

void check_returns(unsigned hz) {
    const unsigned lag=(hz+4)/8;
    std::vector<float> input(10*hz);
    for (unsigned i=0;i<3*hz;++i) {
        input[2*i]=.25f;
        input[2*i+1]=-.125f;
    }
    const auto output=control_replay(hz,input,true,Automation::feedback);
    // A zero return coefficient stops recirculation, not the delayed signal.
    REQUIRE(output[2*(hz+lag)]==.0625f && output[2*(hz+lag)+1]==.0625f);
    FeedbackDelay delay;
    REQUIRE(delay.prepare(hz,lag));
    std::vector<float> hit(2*(3*lag+1));
    hit[0]=1;
    REQUIRE(delay.process<true>(hit.data(),lag));
    for (float bad:{-1.f,1.f,1.1f,NAN,INFINITY}) {
        const float control[]{0.f,bad};
        float guard[]{1,2,3,4};
        REQUIRE(!delay.process<true>(guard,2,nullptr,control));
        REQUIRE(guard[0]==1 && guard[1]==2 && guard[2]==3 && guard[3]==4);
    }
    const float zero=0;
    REQUIRE(delay.process<true>(hit.data()+2*lag,1,nullptr,&zero));
    REQUIRE(hit[2*lag+1]==.5f);
    REQUIRE(delay.process<true>(hit.data()+2*(lag+1),2*lag));
    REQUIRE(std::all_of(hit.begin()+2*(lag+1),hit.end(),[](float x){return x==0;}));
}

void listen(bool ping,Automation mode=Automation::fixed) {
    constexpr unsigned hz=48000, lag=6000;
    std::vector<float> dry(2*5*hz);
    constexpr double notes[]{220,329.63,293.66,440};
    for (unsigned k=0;k<4;++k) for (unsigned n=0;n<4800;++n) {
        const double t=double(n)/hz;
        const double phase=6.283185307179586*notes[k]*t;
        const float x=float(std::min(1.,n/40.)*std::exp(-60*t)*
                            std::min(1.,(4799-n)/240.)*(.55*std::sin(phase)+.15*std::sin(3*phase)));
        dry[2*(k*hz+n)]=x*(k%2 ? .55f : 1.f);
        dry[2*(k*hz+n)+1]=x*(k%2 ? 1.f : .55f);
    }
    if (ping) {
        for (unsigned i=0;i<5*hz;++i) dry[2*i+1-(i/hz)%2]=0;
    }
    Delay single;
    FeedbackDelay loop;
    REQUIRE(single.prepare({hz,512,2},lag) && loop.prepare(hz,lag));
    auto once=dry, repeated=dry;
    for (unsigned i=0;i<dry.size()/2;i+=257) {
        const auto n=std::min(257u,5*hz-i);
        REQUIRE(single.process(once.data()+2*i,n) && loop.process(repeated.data()+2*i,n));
    }
    if (ping) {
        once=repeated;
        repeated=dry;
        loop.reset();
        REQUIRE(loop.process<true>(repeated.data(),5*hz));
    } else for (unsigned i=0;i<dry.size();++i) once[i]=.5f*(once[i]+dry[i]);
    if (mode!=Automation::fixed) {
        once=repeated;
        repeated=control_replay(hz,dry,false,mode);
    }
    REQUIRE(_setmode(_fileno(stdout),_O_BINARY)!=-1);
    for (const auto* clip:{&dry,&once,&repeated})
        REQUIRE(std::fwrite(clip->data(),sizeof(float),clip->size(),stdout)==clip->size());
    REQUIRE(std::fflush(stdout)==0);
}

void check_feedback(unsigned hz) {
    Session s(hz,true,true);
    // An isolated impulse exposes an off-by-one delay, wrong feedback or crosstalk.
    std::vector<float> hit(2*(6*s.lag+1));
    hit[0]=.5f;
    REQUIRE(s.loop.process(hit.data(),6*s.lag+1));
    for (unsigned n=0;n<=6*s.lag;++n) {
        const auto tap=n/s.lag;
        const float expected=n%s.lag ? 0.f : std::ldexp(.25f,tap ? 1-int(tap) : 0);
        REQUIRE(hit[2*n]==expected && hit[2*n+1]==0);
    }
    for (unsigned fault=0;fault<3;++fault) {
        s.prepare();
        unsigned resume=0;
        for (unsigned j=0;j<3;++j) {
            const unsigned cut=(1u<<j)*hz;
            REQUIRE(s.process(cut-s.pos,s.packets.at(s.used++)));
            if (fault==1 && j==2) s.loop.reset();
            if (fault==2 && j==2) s.events[3].frame_offset=s.length;
            resume=cut+skip_frames(hz,j);
            REQUIRE(s.advance_to(resume));
            s.events[3].frame_offset=4*hz+7;
        }
        REQUIRE(s.process(s.length-resume,s.packets.at(s.used++)));
        if (!fault) {
            REQUIRE(s.verify());
        } else {
            // The 175 ms gap exceeds one echo. History before the gap still
            // affects a later repeat. Inspect only the resumed output here.
            REQUIRE(!std::equal(s.audio.begin()+2*resume,s.audio.begin()+2*(resume+s.lag),
                                s.reference.begin()+2*resume));
        }
    }
    std::printf("feedback hz=%u six taps, three advances, reset and omitted ramp detected\n",hz);
}

void device(unsigned stalls, bool advance, bool feedback, bool buffered, bool profile) {
    Event ready;
    REQUIRE(ready.handle);
    Com<IMMDeviceEnumerator> enumerator;
    Com<IMMDevice> endpoint;
    Com<IAudioClient> client;
    Com<IAudioRenderClient> sink;
    Com<IAudioClock> clock;

    HR(CoCreateInstance(__uuidof(MMDeviceEnumerator),nullptr,CLSCTX_ALL,IID_PPV_ARGS(&enumerator.ptr)));
    HR(enumerator->GetDefaultAudioEndpoint(eRender,eConsole,&endpoint.ptr));
    HR(endpoint->Activate(__uuidof(IAudioClient),CLSCTX_ALL,nullptr,(void**)&client.ptr));
    WAVEFORMATEX* raw=nullptr;
    HR(client->GetMixFormat(&raw));
    std::unique_ptr<WAVEFORMATEX,decltype(&CoTaskMemFree)> format(raw,CoTaskMemFree);
    const unsigned hz=raw->nSamplesPerSec;
    REQUIRE(hz==44100 || hz==48000);
    REFERENCE_TIME period=0;
    HR(client->GetDevicePeriod(&period,nullptr));
    HR(client->Initialize(AUDCLNT_SHAREMODE_SHARED,AUDCLNT_STREAMFLAGS_EVENTCALLBACK,(buffered ? 6 : 3)*period,0,raw,nullptr));
    UINT32 capacity=0;
    HR(client->GetBufferSize(&capacity));
    HR(client->SetEventHandle(ready.handle));
    HR(client->GetService(IID_PPV_ARGS(&sink.ptr)));
    HR(client->GetService(IID_PPV_ARGS(&clock.ptr)));
    UINT64 frequency=0;
    HR(clock->GetFrequency(&frequency));
    REQUIRE(frequency);
    const bool continuous=feedback && !stalls;
    Session s(hz,stalls==3 || continuous,feedback,continuous ? 30 : 5);
    s.prepare();
    BYTE* data=nullptr;
    HR(sink->GetBuffer(capacity,&data));
    HR(sink->ReleaseBuffer(capacity,AUDCLNT_BUFFERFLAGS_SILENT));
    HR(client->Start());
    const auto limit=Clock::now()+std::chrono::seconds(60);
    auto previous=Clock::now();
    constexpr unsigned at[]{1,2,4};
    unsigned injected=0;
    bool pending=false;
    unsigned skipped=0, catchup_parts=0;
    double catchup_us=0;
    Clock::duration waited{};
    while (s.pos<s.length) {
        // Deliberate host-side stall, never part of the timed DSP callback.
        if (!pending && injected<stalls && s.pos>=at[injected]*hz) {
            skipped=advance ? skip_frames(hz,injected) : 0;
            const auto pause_ms=advance ? (1000ull*skipped+hz/2)/hz : 100;
            Sleep(static_cast<DWORD>(1000ull*capacity/hz+pause_ms));
            if (advance) {
                // The requested position is independent of wake-up jitter.
                const auto start=Clock::now();
                REQUIRE(s.advance_to(s.pos+skipped));
                catchup_us=std::chrono::duration<double,std::micro>(Clock::now()-start).count();
                catchup_parts=s.packets[s.used-1].parts;
            }
            ++injected;
            pending=true;
        }
        const auto waiting=Clock::now();
        REQUIRE(waiting<limit && WaitForSingleObject(ready.handle,2000)==WAIT_OBJECT_0);
        const auto begin=Clock::now();
        // Full padding can cause multiple wakes before a writable packet.
        waited+=begin-waiting;
        // The endpoint clock has its own units. The associated QPC value
        // uses 100 ns ticks. Keep both raw, outside the timed DSP region.
        UINT64 position=0, timestamp=0;
        const HRESULT result=clock->GetPosition(&position,&timestamp);
        HR(result);
        REQUIRE(result==S_OK);
        UINT32 queued=0;
        HR(client->GetCurrentPadding(&queued));
        REQUIRE(queued<=capacity);
        const unsigned n=std::min(capacity-queued,s.length-s.pos);
        if (!n) continue;
        auto& p=s.packets.at(s.used++);
        p.position=position;
        p.timestamp=timestamp;
        p.queued=queued;
        p.gap_us=std::chrono::duration<double,std::micro>(begin-previous).count();
        p.wait_us=std::chrono::duration<double,std::micro>(waited).count();
        waited={};
        p.forced=pending;
        if (pending) {
            p.skipped=skipped;
            p.catchup_parts=catchup_parts;
            p.catchup_us=catchup_us;
        }
        pending=false;
        HR(sink->GetBuffer(n,&data));
        const bool sampled=!profile || p.enter.read();
        const auto before=Clock::now();
        bool ok=s.process(n,p);
        const auto after=Clock::now();
        const bool complete=!profile || p.leave.read();
        HR(sink->ReleaseBuffer(n,AUDCLNT_BUFFERFLAGS_SILENT));
        const auto done=Clock::now();
        previous=done;
        REQUIRE(ok && sampled && complete);
        p.dsp_us=std::chrono::duration<double,std::micro>(after-before).count();
        p.acquire_us=std::chrono::duration<double,std::micro>(before-begin).count();
        p.release_us=std::chrono::duration<double,std::micro>(done-after).count();
        p.service_us=std::chrono::duration<double,std::micro>(done-begin).count();
    }
    HR(client->Stop());
    REQUIRE(injected==stalls && !pending && s.verify());
    if (s.lag) {
        // Require actual wet energy across each resume, and during the final dry silence.
        for (unsigned i=0;i<s.used;++i) if (s.packets[i].forced) {
            const auto first=s.packets[i].start;
            REQUIRE(first>=s.lag && first+s.lag<=s.length);
            auto& peak=s.packets[i].wet_peak;
            for (unsigned j=2*first;j<2*(first+s.lag);++j)
                peak=std::max(peak,std::abs(s.audio[j]-.5f*s.dry[j]));
            REQUIRE(peak>.01f);
        }
        REQUIRE(std::any_of(s.audio.end()-2*s.lag,s.audio.end(),[](float x){return std::abs(x)>.01f;}));
    }
    if (feedback) {
        float previous_peak=0;
        for (unsigned i=0;i<4;++i) {
            const unsigned first=s.length-(4-i)*s.lag;
            float peak=0;
            for (unsigned j=2*first;j<2*(first+s.lag);++j)
                peak=std::max(peak,std::abs(s.audio[j]));
            REQUIRE(peak>0 && (!i || peak==.5f*previous_peak));
            previous_peak=peak;
            std::fprintf(stderr,"tail %u peak %.9g\n",i+1,peak);
        }
    }
    std::printf("hz,capacity,period_100ns,start,frames,queued,parts,dsp_us,service_us,gap_us,forced,clock_hz,position,qpc_100ns,echo_frames,resume_wet_peak,skipped,catchup_parts,catchup_us,feedback_permille,wait_us,acquire_us,release_us%s\n",
                profile ? ",cpu_begin_100ns,cpu_end_100ns,cycles_begin,cycles_end" : "");
    for (unsigned i=0;i<s.used;++i) {
        const auto& p=s.packets[i];
        if (p.discarded) continue;
        std::printf("%u,%u,%lld,%u,%u,%u,%u,%.3f,%.3f,%.3f,%d,%llu,%llu,%llu,%u,%.9g,%u,%u,%.3f,%u,%.3f,%.3f,%.3f",hz,capacity,(long long)period,
                    p.start,p.frames,p.queued,p.parts,p.dsp_us,p.service_us,p.gap_us,int(p.forced),
                    (unsigned long long)frequency,(unsigned long long)p.position,
                    (unsigned long long)p.timestamp,s.lag,p.wet_peak,p.skipped,p.catchup_parts,p.catchup_us,feedback ? 500u : 0u,
                    p.wait_us,p.acquire_us,p.release_us);
        if (profile) std::printf(",%llu,%llu,%llu,%llu",p.enter.cpu,p.leave.cpu,
                                 p.enter.cycles,p.leave.cycles);
        std::putchar('\n');
    }
}
}
int main(int argc,char** argv) try {
    if (argc==1) { compare_feedback(44100); compare_feedback(48000); replay(44100); replay(48000); echo_replay(44100); echo_replay(48000); check_advance(44100); check_advance(48000); check_feedback(44100); check_feedback(48000); return 0; }
    REQUIRE(argc==2);
    if (std::string_view(argv[1])=="--stages") { stages(false); return 0; }
    if (std::string_view(argv[1])=="--meter-cost") { stages(true); return 0; }
    if (std::string_view(argv[1])=="--listen-both") { listen(true,Automation::both); return 0; }
    const auto option=std::string_view(argv[1]);
    if (option=="--ping-time-seek" || option=="--ping-time-reverse") {
        const auto mode=option=="--ping-time-seek" ? TimeMode::switchTime : TimeMode::reverseFade;
        std::puts("long_mix,hz,from,target,replayed,frames,wet,feedback,left,right,last_left,last_right,meter_end");
        check_both(44100,true,mode);
        check_both(48000,true,mode);
        return 0;
    }
    if (std::string_view(argv[1])=="--ping-both-seek") {
        std::puts("hz,from,target,replayed,frames,wet,feedback,left,right,last_left,last_right,meter_end");
        check_both(44100,true);
        check_both(48000,true);
        return 0;
    }
    if (std::string_view(argv[1])=="--ping-both") {
        std::puts("hz,at,wet,feedback,left,right,next_left,next_right");
        check_both(44100);
        check_both(48000);
        return 0;
    }
    if (std::string_view(argv[1])=="--listen-mix") { listen(true,Automation::mix); return 0; }
    if (std::string_view(argv[1])=="--listen-returns") { listen(true,Automation::feedback); return 0; }
    if (std::string_view(argv[1])=="--ping-returns") {
        std::puts("hz,at,feedback,left,right,next_left,next_right");
        check_returns(44100);
        check_returns(48000);
        return 0;
    }
    if (std::string_view(argv[1])=="--ping-mix") {
        std::puts("hz,at,wet,in_left,in_right,left,right");
        check_mix(44100);
        check_mix(48000);
        return 0;
    }
    if (std::string_view(argv[1])=="--listen-loop") { listen_loop(false); return 0; }
    if (std::string_view(argv[1])=="--listen-automation") { listen_loop(true); return 0; }
    if (std::string_view(argv[1])=="--listen-redirect") { listen_loop(true,true); return 0; }
    if (std::string_view(argv[1])=="--ping-redirect") {
        std::puts("hz,side,offset,wrap,at,dry,left,right");
        ping_redirect(44100);
        ping_redirect(48000);
        return 0;
    }
    if (std::string_view(argv[1])=="--ping-automation") {
        std::puts("hz,side,span,wrap,at,dry,left,right,reset_wet");
        ping_automation(44100);
        ping_automation(48000);
        return 0;
    }
    if (std::string_view(argv[1])=="--ping-loop") {
        std::puts("hz,side,span,lag,pass,at,left,right,reset_wet");
        ping_loop(44100);
        ping_loop(48000);
        return 0;
    }
    if (std::string_view(argv[1])=="--ping-seek") {
        std::puts("hz,side,from,target,replayed,frames,left,right,meter_end");
        for (unsigned hz:{44100u,48000u}) for (unsigned side:{0u,1u}) ping_seek(hz,side);
        return 0;
    }
    if (std::string_view(argv[1])=="--ping-tail") {
        std::puts("hz,trial,signal,lag,frames,last_peak,elapsed_us,cycles");
        ping_tail(44100);
        ping_tail(48000);
        return 0;
    }
    if (std::string_view(argv[1])=="--listen") { listen(false); return 0; }
    if (std::string_view(argv[1])=="--listen-ping") { listen(true); return 0; }
    const bool delayed=std::string_view(argv[1])=="--delayed";
    const bool repeat=std::string_view(argv[1])=="--repeat";
    const auto mode=std::string_view(argv[1]);
    const bool profile=mode=="--cpu" || mode=="--cpu-buffered";
    const bool buffered=mode=="--buffered" || mode=="--cpu-buffered";
    const bool continuous=profile || buffered || std::string_view(argv[1])=="--continuous";
    const bool feedback=std::string_view(argv[1])=="--feedback";
    const bool advance=feedback || std::string_view(argv[1])=="--advance";
    REQUIRE(continuous || advance || repeat || delayed || std::string_view(argv[1])=="--wasapi");
    HR(CoInitializeEx(nullptr,COINIT_MULTITHREADED));
    struct Cleanup { ~Cleanup() { CoUninitialize(); } } cleanup;
    device((advance || repeat) ? 3 : delayed ? 1 : 0,advance,feedback || continuous,buffered,profile);
    return 0;
} catch (const std::exception& e) {
    std::fprintf(stderr,"%s\n",e.what());
    return 1;
}
