// SPDX-License-Identifier: MIT
#define NOMINMAX
#include <windows.h>
#include <mmdeviceapi.h>
#include <audioclient.h>
#include <avrt.h>
#include "ping_insert.h"
#include "duck_insert.h"
#include "duck_display.h"
#include "peak_display.h"
#include "peak_insert.h"
#include "peak_queue.h"
#include <atomic>
#include <thread>
#include <algorithm>
#include <chrono>
#include <cmath>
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
bool wet_change(unsigned frame,Change& event) {
    const unsigned phase=frame%32;
    if (!phase) event={frame,1.f,16};
    else if (phase==8) event={frame,.25f,8};
    else if (phase>=16) event={frame,(phase-15)/32.f,0};
    else return false;
    return true;
}

struct Fixture {
    unsigned hz,lag,length,pos=0;
    std::vector<float> source,expected,rendered;
    // The endpoint is interleaved. Only this host boundary packs planar output.
    bool planar,packet,bypass_test;
    std::vector<float> left,right,out_l,out_r;
    std::unique_ptr<duck_insert,decltype(&duck_destroy)> duck{nullptr,duck_destroy};
    std::unique_ptr<peak_insert,decltype(&peak_destroy)> limiter{nullptr,peak_destroy};
    unsigned ahead=0, drained=0;
    bool switch_peak=false, guard=false, ramp=false, batch=false, tail_events=false;
    peak_display *cap_bridge=nullptr;
    std::vector<peak_output_meter> cap_log;
    size_t cap_count=0;
    bool measure_caps=false;
    peak_output_meter observed{0,0,0,0,1}, reference{0,0,0,0,1};
    bool collect_caps(size_t frames) noexcept {
        if (!measure_caps || !frames) return true;
        peak_output_meter m;
        if (peak_read_output_meter(limiter.get(),&m) || m.frames!=frames) return false;
        if (cap_bridge) {
            if (cap_count>=cap_log.size() || peak_display_publish(cap_bridge,&m)) return false;
            cap_log[cap_count++]=m;
        }
        observed.frames+=m.frames;
        observed.limited_frames+=m.limited_frames;
        observed.before_peak=std::max(observed.before_peak,m.before_peak);
        observed.after_peak=std::max(observed.after_peak,m.after_peak);
        observed.min_gain=std::min(observed.min_gain,m.min_gain);
        return true;
    }
    void check_caps() const {
        if (!measure_caps) return;
        CHECK(observed.frames==length-17 && observed.limited_frames>0);
        CHECK(observed.limited_frames==reference.limited_frames);
        CHECK(observed.before_peak==reference.before_peak && observed.after_peak==reference.after_peak);
        CHECK(observed.min_gain==reference.min_gain);
    }
    peak_queue *requests=nullptr;
    unsigned applied=0;
    bool scheduled=false, segments=false, cut=false;
    unsigned cuts=0;
    std::vector<float> preroll, history_trim;
    std::vector<peak_trim_pair> pairs, replay_pairs;
    bool sparse_trim=false;
    unsigned release_frames=0;
    bool live_recall=false;
    uint8_t presets[2][PEAK_SETTINGS_BYTES]{};
    void prepare_recall() {
        for (unsigned i=0;i<2;++i) {
            peak_insert *stage=nullptr;
            CHECK(!peak_create_bypassable(hz,64,0,release_frames,ahead,65536,i ? 2.f : 4.f,&stage));
            CHECK(!peak_set_bypass(stage,i==0) && !peak_set_output_limit(stage,.25f));
            CHECK(!peak_save_settings(stage,presets[i],sizeof presets[i]));
            peak_destroy(stage);
        }
        live_recall=true;
    }
    bool snapshot=false;
    uint8_t saved[DUCK_SETTINGS_BYTES]{};
    std::vector<float> key;
    std::vector<portable_dsp_c_compressor_curve_event> curves;
    Change changes[2];
    std::vector<Change> automation;
    unsigned last_count=0;
    std::unique_ptr<ping_insert,decltype(&ping_destroy)> insert{nullptr,ping_destroy};

    Fixture(unsigned rate,unsigned capacity,bool split,bool slice=false,unsigned dense_seconds=0,bool toggle=false,bool ducking=false,bool meter=false,bool limit_output=false,unsigned lookahead=0,bool alternate=false,bool protect=false,bool smooth=false,bool automate_tail=false,bool measure=false,bool discard=false,bool prime=false,bool historical=false,bool replay=false,unsigned release=0,bool independent=false,bool sparse=false) : hz(rate),lag((hz+4)/8),length((dense_seconds ? dense_seconds : 2)*hz),
        source(2*length),expected(2*length),rendered(2*length),
        planar(split),packet(slice),bypass_test(toggle),left(length),right(length),out_l(capacity),out_r(capacity),
        changes{{lag-32,1.f,64},{hz-16,.25f,64}} {
        if (dense_seconds) {
            CHECK(packet);
            automation.resize(capacity);
        }
        sparse_trim=sparse;
        if (independent && !sparse) pairs.resize(length);
        if (limit_output) {
            CHECK(ducking);
            peak_insert* stage=nullptr;
            switch_peak=alternate;
            guard=protect;
            tail_events=automate_tail;
            measure_caps=measure;
            cut=discard;
            release_frames=release;
            ramp=smooth;
            CHECK(!(alternate ? peak_create_bypassable : peak_create)(hz,capacity,0,release_frames,lookahead,65536,2,&stage));
            limiter.reset(stage);
            size_t latency=0;
            CHECK(!peak_latency(stage,&latency) && latency==lookahead);
            ahead=unsigned(latency);
        }
        if (ducking) {
            CHECK(dense_seconds && !toggle);
            duck_insert* compressor=nullptr;
            const portable_dsp_c_compressor_settings settings{0,1,0,0,0,0};
            CHECK(!(meter ? duck_create_metered : duck_create)(hz,capacity,&settings,.5f,&compressor));
            duck.reset(compressor);
            key.resize(length);
            curves.resize(capacity);
        }
        ping_insert* handle=nullptr;
        CHECK(!ping_create(hz,packet ? 64u : capacity,&handle));
        insert.reset(handle);
        std::vector<float> dry(alternate ? 2*length : 0);
        std::vector<float> send(2*length);
        for (unsigned i=0;i<length;++i) {
            if (dense_seconds ? i<length-lag : i<hz+128) {
                source[2*i]=i==0 ? .5f : (int(i%31)-15)/256.f;
                source[2*i+1]=(int(i%17)-8)/128.f;
            }
            if (limit_output && i<length-lag && i%97==0) {
                source[2*i]=1.f;
                source[2*i+1]=-.25f;
            }
            if (ahead && i==length-ahead-18) {
                source[2*i]=1.f;
                source[2*i+1]=-.25f;
            }
            left[i]=source[2*i];
            right[i]=source[2*i+1];
            auto ramp=[i](unsigned start) { return i<start ? 0.f : std::min(64u,i-start+1)/64.f; };
            float wet=.5f+.5f*ramp(lag-32)-.75f*ramp(hz-16);
            if (dense_seconds) {
                // Closed form, independent of event slicing and previous packets.
                const unsigned phase=i%32;
                wet=phase<8 ? .5f+(phase+1)/32.f :
                    phase<16 ? .75f-(phase-7)/16.f : (phase-15)/32.f;
            }
            if (ducking) {
                key[i]=(i/97)%2 ? 0.f : 1.f;
                // A unity key 12.0412 dB over threshold at 2:1 halves
                // amplitude. The parallel mix then returns 75% of dry.
                const unsigned phase=i%32;
                const bool compress=phase<8 || (phase>=16 && !(phase%2));
                const float gain=compress && key[i] ? .75f : 1.f;
                expected[2*i]=gain*left[i];
                expected[2*i+1]=gain*right[i];
                if (alternate) {
                    dry[2*i]=expected[2*i];
                    dry[2*i+1]=expected[2*i+1];
                }
                if (limit_output) {
                    // All non-impulse inputs stay below the ceiling even at 4x.
                    const float delta=std::min(64u,i%256+1)/32.f;
                    const float trim=(i/256)%2 ? 4-delta : 2+delta;
                    if (!ahead && left[i]>=.5f) {
                        expected[2*i]=1.f;
                        expected[2*i+1]=-.25f;
                    } else {
                        expected[2*i]*=trim;
                        if (!pairs.empty()) pairs[i]={trim,4.f-trim};
                        expected[2*i+1]*=independent ? 4.f-trim : trim;
                    }
                }
                continue;
            }
            if (toggle) {
                const unsigned phase=i%512;
                if (phase>=256) wet*=1.f-ramp(i-phase+256);
                else if (i>=512) wet*=ramp(i-phase);
            }
            for (unsigned j=2*i;j<2*i+2;++j) {
                const float echo=i<lag ? 0 : send[(j-2*lag)^1u];
                send[j]=source[j]+.5f*echo;
                expected[j]=(1-wet)*source[j]+wet*echo;
            }
        }
        if (ahead) {
            // Independent forward scan, outside the callback. Include the
            // current sample and the next 'ahead' samples on both channels.
            if (measure_caps) CHECK(!peak_enable_output_meter(limiter.get(),1));
            auto cap_at=[smooth,automate_tail,this](unsigned frame) {
                if (automate_tail && frame>=length-65) {
                    const unsigned k=frame-(length-65);
                    if (k<16) return .5;
                    if (k<47) return .5-(k-15)/128.;
                    return .125;
                }
                const double target=frame/128%2 ? .5 : .25;
                if (!smooth || frame<128) return target;
                const double previous=.75-target;
                return previous+(target-previous)*((frame%128+1)/128.);
            };
            const unsigned end=length-ahead-17;
            // Negate the pre-cut interval to detect stale wet and dry samples.
            const unsigned span=replay ? 2*ahead : ahead;
            if (historical) {
                history_trim.resize(span,1.f);
                for (unsigned k=0;k<ahead;++k) history_trim[span-ahead+k]=float(k)/16;
            }
            if (independent) {
                replay_pairs.resize(span);
                for (unsigned k=0;k<span;++k)
                    replay_pairs[k]={history_trim[k],k<ahead ? 1.f : 4.f-history_trim[k]};
            }
            if (prime) {
                preroll.resize(2*span*(end/8192));
                for (unsigned t=8192;t<=end;t+=8192)
                    for (unsigned j=0;j<2*span;++j)
                        preroll[2*span*(t/8192-1)+j]=-dry[2*(t-span)+j];
            }
            // Place a known peak immediately before the retained delay.
            // At the final replay frame it still dominates the inclusive
            // 49-frame detector window, fixing gain independently of the prefix.
            if (release) {
                CHECK(replay && span==2*ahead);
                for (unsigned t=8192;t<=end;t+=8192) {
                    float *history=preroll.data()+2*span*(t/8192-1);
                    history[2*(ahead-1)]=64.f;
                    for (unsigned j=0;j<2*span;++j)
                        CHECK(std::abs(history[j]*history_trim[j/2])<=64.f);
                }
            }
            auto input=expected;
            const double decay=release ? std::exp(-1./release) : 0.;
            double envelope=1.;
            // Silent delay output still advances the detector before frame 48.
            if (release) {
                double initial=1.;
                for (unsigned k=0;k<ahead;++k) {
                    for (unsigned c=0;c<2;++c)
                        initial=std::max(initial,std::abs(double(input[2*k+c])));
                    envelope=1./initial;
                }
            }
            unsigned recovered=0;
            std::fill(expected.begin(),expected.end(),0.f);
            for (unsigned i=0;i<end;++i) {
                // A cut removes every delayed pair crossing this boundary.
                const bool crossing=cut && i/8192!=(i+ahead)/8192;
                if (crossing && !prime) continue;
                // Reconstruct the historical wet window independently. Input
                // after the boundary still uses the normal live automation.
                const unsigned boundary=(i+ahead)/8192*8192;
                auto sample=[&](unsigned j) {
                    if (historical && crossing && j/2<boundary)
                        return dry[j]*(independent && j%2 ? float(boundary-j/2+16)/16.f
                                                          : float(j/2+ahead-boundary)/16.f);
                    return input[j];
                };
                double peak=1.;
                for (unsigned j=2*i;j<2*std::min(end,i+ahead+1);++j)
                    peak=std::max(peak,std::abs(double(sample(j))));
                const unsigned frame=i+ahead;
                if (release && frame%8192==0) envelope=1./64.;
                envelope=std::min(1./peak,1.+(envelope-1.)*decay);
                if (release && frame%8192==0 && envelope<1./peak) ++recovered;
                const double phase=std::min(64u,frame%256+1)/64.;
                const double mix=(frame/256)%2 ? 1-phase : phase;
                for (unsigned c=0;c<2;++c) {
                    const float wet=float(sample(2*i+c)*envelope);
                    const float value=alternate ? float((1-mix)*wet+mix*dry[2*i+c]) : wet;
                    expected[2*frame+c]=crossing ? -value : value;
                }
                if (protect) {
                    float *pair=&expected[2*frame];
                    const double cap=cap_at(frame);
                    const double level=std::max(std::abs(pair[0]),std::abs(pair[1]));
                    if (measure_caps) {
                        reference.before_peak=std::max(reference.before_peak,float(level));
                        reference.after_peak=std::max(reference.after_peak,float(std::min(level,cap)));
                        if (level>cap) {
                            ++reference.limited_frames;
                            reference.min_gain=std::min(reference.min_gain,cap/level);
                        }
                    }
                    if (level>cap) for (unsigned c=0;c<2;++c)
                        pair[c]=float(pair[c]*cap/level);
                }
            }
            if (release) CHECK(recovered==end/8192 && recovered>0);
            if (protect) CHECK(expected[2*(length-18)]==cap_at(length-18));
            else if (alternate) CHECK(expected[2*(length-18)]==dry[2*(end-1)] && dry[2*(end-1)]>0);
            else CHECK(expected[2*(length-18)]==1.f && expected[2*(length-18)+1]==-.25f);
        }
    }
    // No I/O, locks, dynamic storage, timers or device calls inside this path.
    bool process(float* dst,unsigned n) noexcept {
        if (ahead) {
            if (!n || n>length-pos) return false;
            const unsigned end=length-ahead-17;
            const unsigned take=pos<end ? std::min(n,end-pos) : 0;
            last_count=0;
            if (take && !slice(dst,take)) return false;
            if (take==n) return true;
            size_t written=0;
            const unsigned room=n-take;
            if (tail_events) {
                // Offsets relative to the first delayed frame. The final
                // event falls in padding and must not change the cap.
                const peak_limit_event schedule[]={{0,.5f,0},{16,.25f,32},{47,.125f,0},{48,1.f,0}};
                peak_limit_event local[4];
                size_t count=0;
                const unsigned start=pos-end;
                for (auto event:schedule) {
                    if (event.offset<start || event.offset>=start+room) continue;
                    event.offset-=start;
                    local[count++]=event;
                }
                if (peak_fill_tail_events_lr(limiter.get(),dst+2*take,room,2*room,&written,local,count))
                    return false;
            } else if (peak_fill_tail_lr(limiter.get(),dst+2*take,room,2*room,&written)) return false;
            if (written!=std::min(room,ahead-drained)) return false;
            if (!collect_caps(written)) return false;
            drained+=unsigned(written);
            std::copy_n(dst+2*take,2*room,rendered.data()+2*pos);
            pos+=room;
            return true;
        }
        if (!bypass_test) return slice(dst,n);
        unsigned total=0;
        while (n) {
            if (pos%256==0 && ping_set_bypass(insert.get(),(pos/256)%2)) return false;
            const auto width=std::min(n,256-pos%256);
            if (!slice(dst,width)) return false;
            total+=last_count;
            dst+=2*width;
            n-=width;
        }
        last_count=total;
        return true;
    }
    bool slice(float* dst,unsigned n) noexcept {
        if (!n || n>length-pos) return false;
        Change sparse[2];
        Change* local=automation.empty() ? sparse : automation.data();
        unsigned count=0;
        if (!automation.empty()) {
            if (n>automation.size()) return false;
            for (unsigned i=0;i<n;++i) {
                if (wet_change(pos+i,local[count])) local[count++].frame_offset=i;
            }
        } else for (auto ev:changes) if (ev.frame_offset>=pos && ev.frame_offset<pos+n) {
            ev.frame_offset-=pos;
            local[count++]=ev;
        }
        last_count=count;
        if (duck) for (unsigned j=0;j<count;++j) {
            const auto at=local[j].frame_offset;
            const bool on=((pos+at)%32)!=8 && !((pos+at)%2);
            curves[j]={at,on ? -12.041199826559248 : 0.,on ? 2. : 1.};
        }
        if (planar) {
            const float* inputs[]={left.data()+pos,right.data()+pos};
            float* outputs[]={out_l.data(),out_r.data()};
            const float* detector[]={duck ? key.data()+pos : nullptr};
            const auto rc=duck ? duck_process(duck.get(),inputs,outputs,n,detector,1,curves.data(),count)
                                 : packet ? ping_process_planar_packet(insert.get(),inputs,outputs,n,2,local,count)
                                 : ping_process_planar(insert.get(),inputs,outputs,n,2,local,count);
            if (rc) return false;
            for (unsigned i=0;i<n;++i) {
                dst[2*i]=out_l[i];
                dst[2*i+1]=out_r[i];
            }
        } else {
            std::copy_n(source.data()+2*pos,2*n,dst);
            const auto rc=duck ? duck_process_interleaved(duck.get(),dst,n,2*n,key.data()+pos,1,n,
                                                            curves.data(),count)
                                 : packet ? ping_process_packet(insert.get(),dst,n,2*n,local,count)
                                 : ping_process(insert.get(),dst,n,2*n,local,count);
            if (rc) return false;
        }
        if (limiter) {
            for (unsigned at=0;at<n;) {
                const unsigned frame=pos+at;
                if (cut && frame && frame%8192==0) {
                    if (preroll.empty()) {
                        if (peak_discard_history(limiter.get(),48)) return false;
                    } else if (history_trim.size()>ahead) {
                        const size_t span=history_trim.size();
                        const float* history=preroll.data()+2*span*(frame/8192-1);
                        if (replay_pairs.empty()
                            ? peak_replay_lr(limiter.get(),history,span,2*span,history_trim.data(),span,96)
                            : peak_replay_pairs_lr(limiter.get(),history,span,2*span,replay_pairs.data(),span,96))
                            return false;
                    } else if (!history_trim.empty()) {
                        if (peak_prime_trim_lr(limiter.get(),preroll.data()+2*ahead*(frame/8192-1),
                                               ahead,2*ahead,history_trim.data(),ahead)) return false;
                    } else if (peak_prime_history_lr(limiter.get(),
                               preroll.data()+2*ahead*(frame/8192-1),ahead,2*ahead)) return false;
                    ++cuts;
                }
                unsigned width=std::min(n-at,256-frame%256);
                if (scheduled) {
                    peak_queue_span span{};
                    const unsigned segment=segments ? frame/8192 : 0;
                    const auto rc=segments ? peak_queue_plan_segment(requests,limiter.get(),
                        segment,frame%8192,std::min(n-at,8192-frame%8192),&span)
                        : peak_queue_plan_span(requests,limiter.get(),frame,n-at,&span);
                    if (rc || span.expired || span.status || span.frames!=width ||
                        span.id!=(frame%256==0 ? frame/256+segment+1 : 0)) return false;
                    if (span.id) ++applied;
                    width=unsigned(span.frames);
                } else if (frame%256==0) {
                    const unsigned i=(frame/256)%2;
                    if (requests) {
                        uint64_t id=0;
                        if (peak_queue_apply_next(requests,limiter.get(),&id) || id!=frame/256+1)
                            return false;
                        ++applied;
                    } else if (live_recall) {
                        if (peak_apply_settings(limiter.get(),presets[i],sizeof presets[i],frame ? 128 : 0))
                            return false;
                    } else {
                        if (peak_set_trim(limiter.get(),i ? 2.f : 4.f)) return false;
                        if (switch_peak && peak_set_bypass(limiter.get(),i==0)) return false;
                    }
                }
                if (batch) {
                    peak_limit_event changes[2];
                    size_t count=0;
                    for (unsigned i=(128-frame%128)%128;i<width;i+=128) {
                        const unsigned t=frame+i;
                        if (live_recall && t%256==0) continue;
                        changes[count++]={i,t/128%2 ? .5f : .25f,t ? 128u : 0u};
                    }
                    if (sparse_trim) {
                        // Width already ends no later than the next preset boundary.
                        const peak_trim_pair target=frame/256%2 ? peak_trim_pair{2,2} : peak_trim_pair{4,0};
                        const peak_trim_event trim{0,target,64};
                        if (peak_process_trim_events_lr(limiter.get(),dst+2*at,width,2*width,
                                                        &trim,frame%256==0 ? 1 : 0,changes,count))
                            return false;
                    } else if (pairs.empty()
                               ? peak_process_events_lr(limiter.get(),dst+2*at,width,2*width,changes,count)
                               : peak_process_pairs_lr(limiter.get(),dst+2*at,width,2*width,pairs.data()+frame,width,changes,count))
                        return false;
                    if (!collect_caps(width)) return false;
                    at+=width;
                    continue;
                }
                if (guard && frame%128==0) {
                    const float target=frame/128%2 ? .5f : .25f;
                    if (ramp && frame ? peak_ramp_output_limit(limiter.get(),target,128)
                                      : peak_set_output_limit(limiter.get(),target)) return false;
                }
                const unsigned quantum=guard ? 128 : 256;
                width=std::min(n-at,quantum-frame%quantum);
                if (peak_process_lr(limiter.get(),dst+2*at,width,2*width)) return false;
                at+=width;
            }
        }
        if (snapshot && duck_save_settings(duck.get(),saved,sizeof saved)) return false;
        std::copy_n(dst,2*n,rendered.data()+2*pos);
        pos+=n;
        return true;
    }
    void seek(unsigned target,unsigned capacity) {
        CHECK(target<length && !ping_reset(insert.get()));
        if (duck) CHECK(!duck_reset(duck.get()));
        if (guard) CHECK(!peak_clear_output_limit(limiter.get()));
        if (switch_peak) CHECK(!peak_set_bypass(limiter.get(),0));
        if (limiter) CHECK(!peak_reset(limiter.get(),2));
        observed={0,0,0,0,1};
        cuts=0;
        drained=0;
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
struct Block {
    unsigned pos,n;
    long long elapsed;
};
struct Packet {
    unsigned first,n,padding;
    long long gap,service;
};
long long ns(Clock::duration d) {
    return std::chrono::duration_cast<std::chrono::nanoseconds>(d).count();
}

// Always rebase automation on the DSP cursor, including the final short slice.
bool render_packet(Fixture& f,float* dst,unsigned n,Block* trace,unsigned& used) noexcept {
    unsigned events=0;
    while (n) {
        const unsigned size=std::min(n,64u), pos=f.pos;
        const auto before=Clock::now();
        if (!f.process(dst,size)) return false;
        trace[used++]={pos,size,ns(Clock::now()-before)};
        events+=f.last_count;
        dst+=2*size;
        n-=size;
    }
    f.last_count=events;
    return true;
}

// Stopped-only replay uses the original absolute event timeline. The first
// packet after restart owns the event at the destination, if present.
struct Transport {
    std::unique_ptr<ping_insert,decltype(&ping_destroy)> spare{nullptr,ping_destroy};
    std::vector<Change> timeline;
    void prepare(const Fixture& f) {
        ping_insert* handle=nullptr;
        CHECK(!ping_create(f.hz,64,&handle));
        spare.reset(handle);
        for (unsigned i=0;i<f.length;++i) {
            Change ev{};
            if (wet_change(i,ev)) timeline.push_back(ev);
        }
    }
    void move(Fixture& f,unsigned target,bool reject=false) {
        const auto end=std::lower_bound(timeline.begin(),timeline.end(),target,
            [](const Change& ev,unsigned at){ return ev.frame_offset<at; });
        const size_t count=end-timeline.begin();
        if (reject) CHECK(end!=timeline.end());
        const float* in[]={f.left.data(),f.right.data()};
        // Negative control includes the first event outside the prefix.
        const auto rc=ping_seek_stopped(f.insert.get(),spare.get(),in,f.length,target,
                                       timeline.data(),count+unsigned(reject));
        if (reject) { CHECK(rc==PORTABLE_DSP_C_INVALID_ARGUMENT); return; }
        CHECK(!rc);
        f.pos=target;
    }
};

void dense_offline(unsigned hz,bool planar) {
    Fixture f(hz,1025,planar,true,2);
    constexpr unsigned widths[]={1,16,17,32,63,64,65,127,480,1025};
    float buffer[2050];
    Transport transport;
    transport.prepare(f);
    for (unsigned start:{0u,hz+5,f.lag+7,hz+8,f.length-f.lag,f.length-1,0u}) {
        transport.move(f,start);
        transport.move(f,hz+5,true);
        std::fill(f.rendered.begin(),f.rendered.end(),9.f);
        for (unsigned k=0;f.pos<f.length;++k)
            CHECK(f.process(buffer,std::min(widths[k%10],f.length-f.pos)));
        CHECK(std::equal(f.rendered.begin()+2*start,f.rendered.end(),f.expected.begin()+2*start));
    }
}

void short_offline(unsigned hz) {
    Fixture f(hz,64,true);
    std::vector<Block> trace(f.length);
    constexpr unsigned sizes[]={1,63,64,65,127,240,480,1025,1440};
    float buffer[2880];
    for (unsigned start:{0u,hz,f.lag}) {
        f.seek(start,64);
        unsigned used=0;
        for (unsigned k=0;f.pos<f.length;++k) {
            const auto n=std::min(sizes[k%9],f.length-f.pos);
            CHECK(render_packet(f,buffer,n,trace.data(),used));
        }
        CHECK(f.rendered==f.expected);
        unsigned at=start;
        for (unsigned i=0;i<used;++i) {
            CHECK(trace[i].pos==at && trace[i].n && trace[i].n<=64);
            at+=trace[i].n;
        }
        CHECK(at==f.length);
    }
}

// The simulated display owns all window storage. Neither sleeping nor
// recording windows happens in the audio callback.
template<class Bridge,class Window,auto Create,auto Destroy,auto Take>
struct DisplayReader {
    std::unique_ptr<Bridge,decltype(Destroy)> bridge{nullptr,Destroy};
    std::vector<Window> windows;
    std::atomic<bool> done{false};
    std::thread reader;

    void start() {
        Bridge* handle=nullptr;
        CHECK(!Create(&handle));
        bridge.reset(handle);
        windows.reserve(2048);
        reader=std::thread([this] {
            bool stalled=false;
            do {
                const bool stall=!stalled && windows.size()>=10;
                if (stall) stalled=true;
                std::this_thread::sleep_for(std::chrono::milliseconds(stall ? 250 : 33));
                Window w{};
                if (Take(bridge.get(),&w)) windows.push_back(w);
            } while (!done.load());
            Window tail{};
            if (Take(bridge.get(),&tail)) windows.push_back(tail);
        });
    }
    void stop() {
        done.store(true);
        if (reader.joinable()) reader.join();
    }
    ~DisplayReader() { stop(); }
};

struct DisplayTest : DisplayReader<duck_display,duck_window,duck_display_create,
                                   duck_display_destroy,duck_display_take> {
    void verify(const std::vector<duck_meter>& readings,unsigned calls) {
        stop();
        size_t offset=0;
        uint64_t longest=0, frames=0;
        for (const auto& w:windows) {
            CHECK(w.segment==1);
            if (!w.blocks) {
                CHECK(!offset && !w.frames && w.minimum_gain==1 && w.final_gain==1);
                continue;
            }
            CHECK(w.blocks<=calls-offset);
            longest=std::max(longest,w.blocks);
            uint64_t n=0;
            float minimum=1, in[2]={}, out[2]={};
            for (uint64_t i=0;i<w.blocks;++i) {
                const auto& r=readings[offset++];
                n+=r.frames;
                minimum=std::min(minimum,r.minimum_gain);
                for (unsigned c=0;c<2;++c) {
                    in[c]=std::max(in[c],r.input_peak[c]);
                    out[c]=std::max(out[c],r.output_peak[c]);
                }
            }
            CHECK(w.frames==n && w.minimum_gain==minimum && w.final_gain==readings[offset-1].final_gain);
            for (unsigned c=0;c<2;++c)
                CHECK(w.input_peak[c]==in[c] && w.output_peak[c]==out[c]);
            frames+=n;
        }
        CHECK(offset==calls && windows.size()>10 && longest>=10);
        std::fprintf(stderr,"windows=%zu blocks=%zu frames=%llu longest=%llu\n",windows.size(),
                     offset,(unsigned long long)frames,(unsigned long long)longest);
    }
};

struct PeakReader : DisplayReader<peak_display,peak_window,peak_display_create,
                                  peak_display_destroy,peak_display_take> {
    void verify(const Fixture& f) {
        stop();
        size_t offset=0;
        uint64_t longest=0, frames=0;
        for (const auto& w:windows) {
            CHECK(w.segment==1 && w.blocks<=f.cap_count-offset);
            peak_output_meter sum{0,0,0,0,1};
            for (uint64_t i=0;i<w.blocks;++i) {
                const auto& m=f.cap_log[offset++];
                sum.frames+=m.frames;
                sum.limited_frames+=m.limited_frames;
                sum.before_peak=std::max(sum.before_peak,m.before_peak);
                sum.after_peak=std::max(sum.after_peak,m.after_peak);
                sum.min_gain=std::min(sum.min_gain,m.min_gain);
            }
            CHECK(w.frames==sum.frames && w.limited_frames==sum.limited_frames);
            CHECK(w.before_peak==sum.before_peak && w.after_peak==sum.after_peak);
            CHECK(w.min_gain==sum.min_gain);
            longest=std::max(longest,w.blocks);
            frames+=w.frames;
        }
        CHECK(offset==f.cap_count && frames==f.length-17 && windows.size()>10 && longest>=10);
        std::fprintf(stderr,"cap windows=%zu blocks=%zu frames=%llu longest=%llu\n",
                     windows.size(),offset,(unsigned long long)frames,(unsigned long long)longest);
    }
};

// Simulated control thread. Only the producer retries on a full queue.
struct PresetSender {
    std::unique_ptr<peak_queue,decltype(&peak_queue_destroy)> queue{nullptr,peak_queue_destroy};
    std::atomic<bool> stop{false};
    std::thread worker;
    unsigned total=0, received=0, changes=0;
    bool segments=false;
    bool collect() {
        peak_queue_result result{};
        for (;;) {
            if (peak_queue_poll(queue.get(),&result)) return false;
            if (!result.id) return true;
            const auto expected=segments && result.id%33==0 ? PEAK_QUEUE_CANCELED : PORTABLE_DSP_C_OK;
            if (result.id!=received+1 || result.status!=expected) return false;
            ++received;
        }
    }
    static int32_t send(Fixture& f, unsigned i) {
        // Each loop has 32 changes plus a stale request at its end.
        if (f.segments)
            return peak_queue_submit_segment(f.requests,f.presets[(i%33)%2],PEAK_SETTINGS_BYTES,
                                             i ? 128 : 0,i+1,i/33,(i%33)*256);
        const auto* data=f.presets[i%2];
        if (f.scheduled)
            return peak_queue_submit_at(f.requests,data,PEAK_SETTINGS_BYTES,i ? 128 : 0,i+1,uint64_t(i)*256);
        return peak_queue_submit(f.requests,data,PEAK_SETTINGS_BYTES,i ? 128 : 0,i+1);
    }
    void start(Fixture& f,bool tracked) {
        peak_queue *q=nullptr;
        CHECK(!(f.scheduled ? peak_queue_create_scheduled : tracked ? peak_queue_create_tracked : peak_queue_create)(&q));
        queue.reset(q);
        f.requests=q;
        segments=f.segments;
        changes=(f.length-f.ahead-17+255)/256;
        total=changes+(segments ? (changes-1)/32 : 0);
        CHECK(total>PEAK_QUEUE_CAPACITY);
        for (unsigned i=0;i<PEAK_QUEUE_CAPACITY;++i)
            CHECK(!send(f,i));
        worker=std::thread([this,&f,tracked] {
            for (unsigned i=PEAK_QUEUE_CAPACITY;i<total && !stop.load();) {
                if (tracked && !collect()) return;
                const auto rc=send(f,i);
                if (!rc) ++i;
                else if (rc==PORTABLE_DSP_C_RESOURCE_LIMIT)
                    std::this_thread::sleep_for(std::chrono::milliseconds(2));
                else return;
            }
        });
    }
    void verify_results() {
        stop.store(true);
        worker.join();
        CHECK(received>0 && collect() && received==total);
        peak_queue_result last{};
        CHECK(!peak_queue_poll(queue.get(),&last) && !last.id);
    }
    ~PresetSender() {
        stop.store(true);
        if (worker.joinable()) worker.join();
    }
};

void device(bool planar,bool mmcss,bool small,bool minimum,bool packet,bool dense,bool restart,bool toggle,bool ducking,bool save,bool meter,bool display,bool limit_output,unsigned ahead,bool alternate,bool protect,bool smooth,bool batch,bool automate_tail,bool measure,bool show_caps,bool save_caps,bool recall,bool queued,bool tracked,bool scheduled,bool segments,bool discard,bool prime,bool historical,bool replay,unsigned release,bool independent,bool sparse) {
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
    UINT32 requested=0;
    if (minimum) {
        Com<IAudioClient3> low;
        HR(client->QueryInterface(IID_PPV_ARGS(&low.p)));
        UINT32 normal=0,step=0,maximum=0;
        HR(low->GetSharedModeEnginePeriod(&stereo,&normal,&step,&requested,&maximum));
        CHECK(requested && requested<=normal);
        std::fprintf(stderr,"engine default=%u min=%u max=%u step=%u\n",normal,requested,maximum,step);
        HR(low->InitializeSharedAudioStream(AUDCLNT_STREAMFLAGS_EVENTCALLBACK,requested,&stereo,nullptr));
    } else {
        HR(client->Initialize(AUDCLNT_SHAREMODE_SHARED,AUDCLNT_STREAMFLAGS_EVENTCALLBACK |
            AUDCLNT_STREAMFLAGS_AUTOCONVERTPCM,3*period,0,&stereo,nullptr));
    }
    UINT32 capacity=0;
    HR(client->GetBufferSize(&capacity));
    HR(client->SetEventHandle(ready.h));
    HR(client->GetService(IID_PPV_ARGS(&sink.p)));
    HR(client->GetService(IID_PPV_ARGS(&volume.p)));
    const float mute[2]={0,0};
    HR(volume->SetAllVolumes(2,mute));
    const unsigned limit=small ? 64 : capacity;
    Fixture f(hz,limit,planar,packet,restart ? 2 : dense ? 30 : 0,toggle,ducking,meter,limit_output,ahead,alternate,protect,smooth,automate_tail,measure,discard,prime,historical,replay,release,independent,sparse);
    f.batch=batch;
    if (recall) f.prepare_recall();
    PresetSender sender;
    f.scheduled=scheduled;
    f.segments=segments;
    if (queued) sender.start(f,tracked);
    Transport transport;
    f.snapshot=save;
    DisplayTest ui;
    uint8_t cap_settings[PEAK_SETTINGS_BYTES]{};
    PeakReader cap_ui;
    if (show_caps) {
        f.cap_log.resize(f.length);
        cap_ui.start();
        f.cap_bridge=cap_ui.bridge.get();
        peak_display_begin_segment(f.cap_bridge);
    }
    std::vector<duck_meter> readings(meter ? f.length : 0);
    if (restart) transport.prepare(f);
    // One frame per packet is the worst case. Never grow storage during playback.
    std::vector<Block> blocks(small ? f.length : 0);
    std::vector<Packet> packets(small ? f.length : 0);
    struct Timing { unsigned pos,n,events,padding; long long gap,dsp,service; };
    std::vector<Timing> timings(dense ? f.length : 0);
    if (restart) std::puts("hz,from,target,rejected,start,frames,calls,events,seek_ns,peak_dsp_ns,peak_service_ns,over,empty,late,left,right");
    else if (small && dense) std::puts("hz,capacity,pos,frames,events,padding,gap_ns,dsp_ns,service_ns,requested,block_pos,block_n,block_ns");
    else if (dense) std::puts("hz,capacity,pos,frames,events,padding,gap_ns,dsp_ns,service_ns");
    else if (small) std::puts("hz,requested,capacity,start,packet,frames,padding,gap_ns,service_ns,pos,n,dsp_ns");
    else std::puts("hz,capacity,start,frames,calls,min_n,max_n,peak_dsp_us,peak_service_us,block_overruns,empty_queue,padding_overruns");
    const std::vector<unsigned> targets=restart
        ? std::vector<unsigned>{0,hz+5,hz+5,f.lag+7,hz+8,hz+5,f.length-f.lag,0}
        : std::vector<unsigned>{0,hz,f.lag};
    for (unsigned run=0;run<targets.size();++run) {
        const unsigned from=f.pos,target=targets[run];
        const bool reject=restart && run==1;
        const auto prep=Clock::now();
        if (restart) transport.move(f,target,reject);
        else f.seek(target,limit);
        const auto seek_ns=ns(Clock::now()-prep);
        const unsigned start=f.pos;
        const unsigned stop=restart ? std::min(f.length,start+hz/4+13) : f.length;
        unsigned events=0;
        if (restart) std::fill(f.rendered.begin()+2*start,f.rendered.begin()+2*stop,9.f);
        unsigned used=0;
        BYTE* data=nullptr;
        HR(sink->GetBuffer(capacity,&data));
        HR(sink->ReleaseBuffer(capacity,AUDCLNT_BUFFERFLAGS_SILENT));
        unsigned calls=0,lo=capacity,hi=0,over=0,empty=0,late=0;
        double peak=0,service=0;
        if (display) {
            ui.start();
            duck_display_begin_segment(ui.bridge.get());
        }
        AudioTask task(mmcss);
        HR(client->Start());
        auto previous=Clock::now();
        while (f.pos<stop) {
            CHECK(WaitForSingleObject(ready.h,2000)==WAIT_OBJECT_0);
            UINT32 padding=0;
            HR(client->GetCurrentPadding(&padding));
            CHECK(padding<=capacity);
            const unsigned n=std::min(capacity-padding,stop-f.pos);
            if (!n) continue;
            const auto begin=Clock::now();
            HR(sink->GetBuffer(n,&data));
            const auto before=Clock::now();
            const auto first=used;
            auto* dst=reinterpret_cast<float*>(data);
            bool ok=small ? render_packet(f,dst,n,blocks.data(),used) : f.process(dst,n);
            if (ok && save_caps)
                ok=!peak_save_settings(f.limiter.get(),cap_settings,sizeof cap_settings);
            if (ok && meter) ok=!duck_read_meter(f.duck.get(),&readings[calls]);
            if (ok && display) ok=!duck_display_publish(ui.bridge.get(),&readings[calls]);
            const auto after=Clock::now();
            HR(sink->ReleaseBuffer(n,ok ? 0 : AUDCLNT_BUFFERFLAGS_SILENT));
            const auto released=Clock::now();
            if (dense) timings[calls]={f.pos-n,n,f.last_count,padding,ns(begin-previous),
                                       ns(after-before),ns(released-begin)};
            if (small) packets[calls]={first,n,padding,ns(begin-previous),ns(released-begin)};
            previous=released;
            const double us=std::chrono::duration<double,std::micro>(after-before).count();
            const double total=std::chrono::duration<double,std::micro>(released-begin).count();
            CHECK(ok);
            peak=std::max(peak,us);
            service=std::max(service,total);
            lo=std::min(lo,n);
            hi=std::max(hi,n);
            over+=us*hz>1e6*n;
            empty+=padding==0;
            late+=padding && total*hz>1e6*padding;
            events+=f.last_count;
            ++calls;
        }
        if (ahead) {
            CHECK(f.drained==ahead);
            f.check_caps();
            // Let the endpoint consume the last submitted packet before Stop.
            const auto deadline=Clock::now()+std::chrono::seconds(2);
            for (;;) {
                UINT32 pending=0;
                HR(client->GetCurrentPadding(&pending));
                if (!pending) break;
                CHECK(Clock::now()<deadline && WaitForSingleObject(ready.h,200)==WAIT_OBJECT_0);
            }
        }
        HR(client->Stop());
        task.finish();
        if (discard) CHECK(f.cuts==(f.length-f.ahead-18)/8192);
        if (queued) CHECK(f.applied==sender.changes);
        if (tracked) sender.verify_results();
        if (save_caps) {
            peak_insert *restored=nullptr;
            CHECK(!peak_create_from_settings(hz,64,65536,cap_settings,sizeof cap_settings,&restored));
            std::unique_ptr<peak_insert,decltype(&peak_destroy)> owner(restored,peak_destroy);
            uint8_t again[PEAK_SETTINGS_BYTES];
            CHECK(!peak_save_settings(restored,again,sizeof again));
            CHECK(std::equal(again,again+sizeof again,cap_settings));
            float probe[100]={.25f,-.125f,.015625f,-.03125f};
            CHECK(!peak_process_lr(restored,probe,50,100));
            for (unsigned i=0;i<96;++i) CHECK(probe[i]==0);
            CHECK(probe[96]==.125f && probe[97]==-.0625f);
            CHECK(probe[98]==.015625f && probe[99]==-.03125f);
        }
        if (show_caps) cap_ui.verify(f);
        if (display) ui.verify(readings,calls);
        if (save) CHECK(!duck_restore_stopped(f.duck.get(),f.saved,sizeof f.saved));
        HR(client->Reset());
        if (restart) {
            CHECK(f.pos==stop && std::equal(f.rendered.begin()+2*start,f.rendered.begin()+2*stop,
                                           f.expected.begin()+2*start));
            std::printf("%u,%u,%u,%u,%u,%u,%u,%u,%lld,%lld,%lld,%u,%u,%u,%.9g,%.9g\n",
                        hz,from,target,unsigned(reject),start,stop-start,calls,events,seek_ns,
                        std::llround(peak*1000),std::llround(service*1000),over,empty,late,
                        f.rendered[2*start],f.rendered[2*start+1]);
            continue;
        }
        CHECK(f.rendered==f.expected);
        if (dense) {
            for (unsigned k=0;k<calls;++k) {
                const auto& t=timings[k];
                if (meter) {
                    const auto& m=readings[k];
                    CHECK(m.frames==t.n);
                    float lowest=1, last=1, input[2]={}, output[2]={};
                    for (unsigned i=t.pos;i<t.pos+t.n;++i) {
                        const unsigned phase=i%32;
                        const bool active=phase<8 || (phase>=16 && !(phase%2));
                        last=active && f.key[i] ? .5f : 1.f;
                        lowest=std::min(lowest,last);
                        for (unsigned c=0;c<2;++c) {
                            input[c]=std::max(input[c],std::abs(f.source[2*i+c]));
                            output[c]=std::max(output[c],std::abs(f.expected[2*i+c]));
                        }
                    }
                    CHECK(m.minimum_gain==lowest && m.final_gain==last);
                    for (unsigned c=0;c<2;++c)
                        CHECK(m.input_peak[c]==input[c] && m.output_peak[c]==output[c]);
                }
                if (small) {
                    const unsigned end=k+1<calls ? packets[k+1].first : used;
                    for (unsigned j=packets[k].first;j<end;++j) {
                        const auto& b=blocks[j];
                        std::printf("%u,%u,%u,%u,%u,%u,%lld,%lld,%lld,%u,%u,%u,%lld\n",
                                    hz,capacity,t.pos,t.n,t.events,t.padding,t.gap,t.dsp,t.service,
                                    requested,b.pos,b.n,b.elapsed);
                    }
                    continue;
                }
                std::printf("%u,%u,%u,%u,%u,%u,%lld,%lld,%lld\n",hz,capacity,t.pos,t.n,t.events,
                            t.padding,t.gap,t.dsp,t.service);
            }
            break;
        }
        if (small) {
            for (unsigned k=0;k<calls;++k) {
                const auto& p=packets[k];
                const unsigned end=k+1<calls ? packets[k+1].first : used;
                for (unsigned j=p.first;j<end;++j) {
                    const auto& b=blocks[j];
                    std::printf("%u,%u,%u,%u,%u,%u,%u,%lld,%lld,%u,%u,%lld\n",
                                hz,requested,capacity,start,k,p.n,p.padding,p.gap,p.service,b.pos,b.n,b.elapsed);
                }
            }
            continue;
        }
        std::printf("%u,%u,%u,%u,%u,%u,%u,%.3f,%.3f,%u,%u,%u\n",hz,capacity,start,
                    f.length-start,calls,lo,hi,peak,service,over,empty,late);
    }
}
}
int main(int argc,char** argv) try {
    if (argc==1) {
        for (unsigned mode:{0u,1u,2u,3u,4u,5u,6u,7u,8u,9u,10u,11u,12u,13u,14u}) for (unsigned hz:{44100u,48000u}) {
            Fixture f(hz,509,false,true,2,false,true,false,true,48,mode!=0,mode>=2,mode>=3,mode>=5,mode>=6,mode>=8,mode>=9,mode>=10,mode>=11,mode>=12 ? 128u : 0u,mode>=13,mode==14);
            if (mode>=7) f.prepare_recall();
            f.batch=mode>=4;
            float block[1018];
            for (unsigned start:{0u,271u,hz+13,f.length-32}) {
                f.seek(start,509);
                while (f.pos<f.length) CHECK(f.process(block,std::min(37u,f.length-f.pos)));
                CHECK(f.drained==48 && f.rendered==f.expected);
                f.check_caps();
            }
            if (mode==12) {
                // Negative control: keep the final 48 frames intact but
                // remove the older peak. The rendered signal must change.
                f.preroll[2*(f.ahead-1)]=0.f;
                f.seek(0,509);
                while (f.pos<8192+48) CHECK(f.process(block,std::min(37u,8192+48-f.pos)));
                CHECK(!std::equal(f.rendered.begin()+2*8192,f.rendered.begin()+2*(8192+48),
                                  f.expected.begin()+2*8192));
            }
        }
        for (bool limit_output:{false,true}) for (bool planar:{false,true}) for (unsigned hz:{44100u,48000u}) {
            Fixture f(hz,1025,planar,true,2,false,true,false,limit_output);
            float block[2050];
            for (unsigned start:{0u,271u,hz+13,0u}) {
                f.seek(start,1025);
                while (f.pos<f.length) CHECK(f.process(block,std::min(509u,f.length-f.pos)));
                CHECK(f.rendered==f.expected);
            }
        }
        for (unsigned hz:{44100u,48000u}) { short_offline(hz); dense_offline(hz,true); dense_offline(hz,false); }
        for (bool planar:{false,true}) for (unsigned hz:{44100u,48000u}) {
            Fixture f(hz,1025,planar,true,2,true);
            float block[2050];
            for (unsigned start:{0u,271u,hz+13,0u}) {
                f.seek(start,1025);
                while (f.pos<f.length) CHECK(f.process(block,std::min(509u,f.length-f.pos)));
                CHECK(f.rendered==f.expected);
            }
        }
        for (bool planar:{false,true}) for (unsigned hz:{44100u,48000u}) offline(hz,planar);
        return 0;
    }
    const bool sparse=argc==2 && std::string_view(argv[1])=="--wasapi-peak-trim-events";
    const bool independent=sparse || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-pairs");
    const bool short_release=independent || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-release-64-min");
    const bool minimum=short_release || (argc==2 && std::string_view(argv[1])=="--wasapi-64-min");
    const bool small=minimum || (argc==2 && std::string_view(argv[1])=="--wasapi-64");
    const bool save=argc==2 && std::string_view(argv[1])=="--wasapi-duck-save";
    const bool display=argc==2 && std::string_view(argv[1])=="--wasapi-duck-display";
    const bool meter=display || (argc==2 && std::string_view(argv[1])=="--wasapi-duck-meter");
    const unsigned release=short_release || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-release") ? 128u : 0u;
    const bool replay=release || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-replay");
    const bool historical=replay || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-trim-history");
    const bool prime=historical || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-prime");
    const bool discard=prime || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-cut");
    const bool segments=discard || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-segments");
    const bool scheduled=segments || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-schedule");
    const bool tracked=scheduled || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-results");
    const bool queued=tracked || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-queue");
    const bool recall=queued || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-recall");
    const bool save_caps=argc==2 && std::string_view(argv[1])=="--wasapi-peak-save";
    const bool show_caps=argc==2 && std::string_view(argv[1])=="--wasapi-peak-display";
    const bool measure=recall || save_caps || show_caps || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-meter");
    const bool automate_tail=measure || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-tail-events");
    const bool batch=automate_tail || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-events");
    const bool smooth=batch || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-ramp");
    const bool protect=smooth || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-guard");
    const bool alternate=protect || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-bypass");
    const bool tail=alternate || (argc==2 && std::string_view(argv[1])=="--wasapi-peak-tail");
    const bool limit_output=tail || (argc==2 && std::string_view(argv[1])=="--wasapi-peak");
    const bool duck_lr=limit_output || meter || save || (argc==2 && std::string_view(argv[1])=="--wasapi-duck-lr");
    const bool interleaved=duck_lr || (argc==2 && std::string_view(argv[1])=="--wasapi-interleaved-dense");
    const bool toggle=argc==2 && std::string_view(argv[1])=="--wasapi-bypass";
    const bool ducking=duck_lr || (argc==2 && std::string_view(argv[1])=="--wasapi-duck");
    const bool dense=ducking || toggle || interleaved || (argc==2 && std::string_view(argv[1])=="--wasapi-dense");
    const bool restart=argc==2 && std::string_view(argv[1])=="--wasapi-restart";
    const bool packet=restart || dense || (argc==2 && std::string_view(argv[1])=="--wasapi-packet");
    const bool mmcss=packet || small || (argc==2 && std::string_view(argv[1])=="--wasapi-planar-mmcss");
    const bool planar=(mmcss && !interleaved) || (argc==2 && std::string_view(argv[1])=="--wasapi-planar");
    CHECK(argc==2 && (planar || interleaved || std::string_view(argv[1])=="--wasapi"));
    HR(CoInitializeEx(nullptr,COINIT_MULTITHREADED));
    struct Cleanup { ~Cleanup(){ CoUninitialize(); } } cleanup;
    device(planar,mmcss,small,minimum,packet,dense,restart,toggle,ducking,save,meter,display,limit_output,tail ? 48u : 0u,alternate,protect,smooth,batch,automate_tail,measure,show_caps,save_caps,recall,queued,tracked,scheduled,segments,discard,prime,historical,replay,release,independent,sparse);
    return 0;
} catch (const std::exception& e) {
    std::fprintf(stderr,"%s\n",e.what());
    return 1;
}
