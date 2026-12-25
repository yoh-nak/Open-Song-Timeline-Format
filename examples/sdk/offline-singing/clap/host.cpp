// SPDX-License-Identifier: MIT
// Windows dynamic host for the offline singing PCM example.
#define NOMINMAX
#include <windows.h>
#include "offline_render.h"
#include <iostream>
#include <memory>
#include <string>
#include <cstring>
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <fstream>
#include <iterator>
#include <vector>
#include <cstdlib>
#define CHECK(x) do {if (!(x)) {std::fprintf(stderr, "failure at %d: %s\n",__LINE__,#x);std::exit(1);}} while(0)
#include "group_handoff.hpp"
#include "group_sequence.hpp"
#include "group_bus.hpp"
#include <thread>
using ostf_example::Bytes;
using ostf_example::load;
using ostf_example::Group;
using ostf_example::replace_group;
Bytes save(const clap_plugin_t *p,const clap_plugin_state_t *state) {
    Bytes b;
    clap_ostream_t stream{&b, [](const clap_ostream_t *s,const void *src,uint64_t n)->int64_t {
        auto &v=*static_cast<Bytes *>(s->ctx);
        auto data=static_cast<const unsigned char *>(src);
        n=std::min<uint64_t>(n,113);
        v.insert(v.end(),data,data+n);
        return n;
    }};
    CHECK(state->save(p,&stream));
    return b;
}
clap_event_transport_t clock_at(int64_t frame,int rate) {
    clap_event_transport_t t{};
    t.header={sizeof(t),0,CLAP_CORE_EVENT_SPACE_ID,CLAP_EVENT_TRANSPORT,0};
    t.flags=CLAP_TRANSPORT_HAS_SECONDS_TIMELINE|CLAP_TRANSPORT_IS_PLAYING;
    t.song_pos_seconds=std::llround(double(frame)*CLAP_SECTIME_FACTOR/rate);
    return t;
}
// Minimal control-thread test queue. One service per plugin instance.
struct Job {
    uint64_t ticket=0, snapshot=0, start=0;
    uint32_t frames=0;
    std::string voice, route;
    uint64_t max_snapshot=1;
};
const ostf_host_render_t service = {
    [](const clap_host_t *host,uint64_t ticket,const ostf_voice_request_t *r) {
        auto *job=static_cast<Job *>(host->host_data);
        if (r->snapshot>job->max_snapshot) return false;
        try {
            *static_cast<Job *>(host->host_data) = Job{ticket,r->snapshot,r->start_frame,
                                                       r->frame_count,r->voice_id,r->route,job->max_snapshot};
            return true;
        } catch (...) { return false; }
    }
};
Bytes exercise(const clap_plugin_t *p, const clap_plugin_state_t *state, Job &job,
               const char *path, const char *key) {
    const auto *api=static_cast<const ostf_plugin_render_t *>(p->get_extension(p,OSTF_CLAP_RENDER_V1));
    CHECK(api);
    ostf_voice_request_t r{1,12000,240480,"voice.lead","alto"};
    auto stale=api->request(p,&r);
    CHECK(stale);
    if (!std::strcmp(key,"voice.lower")) {
        r.voice_id="voice.lower";
        r.route="full";
    }
    auto current=api->request(p,&r);
    CHECK(current && current!=stale && current==job.ticket);
    r.snapshot=2;
    CHECK(!api->request(p,&r) && current==job.ticket);
    r.snapshot=1;
    // Fixed ASCII fixture IDs only. This line protocol is private to the probe.
    std::cout << job.ticket << ' ' << job.snapshot << ' ' << job.start << ' '
              << job.frames << ' ' << job.voice << ' ' << job.route << std::endl;
    uint64_t received=0;
    CHECK((std::cin >> received) && received==current);
    std::ifstream file(path,std::ios::binary);
    Bytes bytes{std::istreambuf_iterator<char>(file),{}};
    CHECK(bytes.size()==24+2*job.frames);
    auto deliver=[&](uint64_t id,const Bytes &b){
        return api->complete(p,id,b.data(),uint32_t(b.size()));
    };
    const auto before=save(p,state);
    auto bad=bytes;
    bad[16]^=1;
    CHECK(!deliver(stale,bytes) && !deliver(current,bad));
    CHECK(p->activate(p,48000,1,512));
    CHECK(!deliver(current,bytes));
    p->deactivate(p);
    CHECK(save(p,state)==before);
    CHECK(deliver(current,bytes) && !deliver(current,bytes));
    CHECK(save(p,state)==bytes);
    const auto old_key=r.voice_id;
    r.voice_id=std::strcmp(old_key,"voice.lower") ? "voice.lower" : "voice.lead";
    r.route=std::strcmp(old_key,"voice.lower") ? "full" : "alto";
    auto canceled=api->request(p,&r);
    CHECK(canceled && api->cancel(p,canceled) && !deliver(canceled,bytes));
    CHECK(save(p,state)==bytes);
    auto replaced=api->request(p,&r);
    CHECK(replaced && load(p,state,bytes) && !deliver(replaced,bytes));
    CHECK(save(p,state)==bytes);
    return bytes;
}
// A persistent instance for five successive host snapshots. The private pipe
// synchronizes this probe only. A production host dispatches work asynchronously.
Bytes edits(const clap_plugin_t *p,const clap_plugin_state_t *state,Job &job,
            const char *path,const char *key) {
    const auto *api=static_cast<const ostf_plugin_render_t *>(p->get_extension(p,OSTF_CLAP_RENDER_V1));
    CHECK(api);
    const bool lower=!std::strcmp(key,"voice.lower");
    ostf_voice_request_t r{1,12000,240480,key,lower ? "full" : "alto"};
    Bytes last=save(p,state);
    uint64_t previous=0;
    for (;r.snapshot<=5;++r.snapshot) {
        const auto ticket=api->request(p,&r);
        CHECK(ticket && ticket==job.ticket && ticket>previous);
        std::cout << ticket << ' ' << job.snapshot << ' ' << job.start << ' '
                  << job.frames << ' ' << job.voice << ' ' << job.route << std::endl;
        uint64_t received=0;
        CHECK((std::cin >> received) && received==ticket);
        std::ifstream file(path,std::ios::binary);
        Bytes bytes{std::istreambuf_iterator<char>(file),{}};
        CHECK(bytes.size()==24+2*r.frame_count);
        if (previous) CHECK(!api->complete(p,previous,last.data(),uint32_t(last.size())));
        CHECK(save(p,state)==last);
        CHECK(api->complete(p,ticket,bytes.data(),uint32_t(bytes.size())));
        CHECK(save(p,state)==bytes);
        // Exercise the actual audio callback on each revision, before any reload.
        CHECK(p->activate(p,48000,1,512) && p->start_processing(p));
        float samples[512], *channel=samples;
        clap_audio_buffer_t bus{};
        bus.channel_count=1; bus.data32=&channel;
        clap_process_t block{};
        block.steady_time=-1; block.audio_outputs=&bus; block.audio_outputs_count=1;
        for (uint32_t pos=0;pos<r.frame_count;pos+=block.frames_count) {
            auto t=clock_at(r.start_frame+pos,48000);
            block.transport=&t;
            block.frames_count=std::min<uint32_t>(512,r.frame_count-pos);
            std::fill_n(samples,block.frames_count,42.f);
            CHECK(p->process(p,&block)==CLAP_PROCESS_CONTINUE);
            for (uint32_t i=0;i<block.frames_count;++i) {
                const auto off=24+2*(pos+i);
                int x=bytes[off]+256*bytes[off+1];
                if (x>=32768) x-=65536;
                CHECK(samples[i]==x/32768.f);
            }
        }
        p->stop_processing(p);
        p->deactivate(p);
        last=bytes;
        previous=ticket;
    }
    return last;
}
// Independent callback comparison for the 48 kHz group fixture.
static void check_group(const Group& active,const std::vector<Bytes>& packets) {
    CHECK(active.size()==packets.size());
    for (size_t v=0;v<active.size();++v) {
        const auto& bytes=packets[v];
        uint64_t origin=0;
        for (int i=7;i>=0;--i) origin=origin*256+bytes[16+i];
        const auto count=uint32_t((bytes.size()-24)/2);
        float samples[512], *channel=samples;
        clap_audio_buffer_t bus{};
        bus.channel_count=1;
        bus.data32=&channel;
        clap_process_t block{};
        block.steady_time=-1;
        block.audio_outputs=&bus;
        block.audio_outputs_count=1;
        auto p=active[v]->plugin;
        for (uint32_t pos=0;pos<count;pos+=block.frames_count) {
            auto t=clock_at(origin+pos,48000);
            block.transport=&t;
            block.frames_count=std::min<uint32_t>(512,count-pos);
            std::fill_n(samples,block.frames_count,42.f);
            CHECK(p->process(p,&block)==CLAP_PROCESS_CONTINUE);
            for (uint32_t i=0;i<block.frames_count;++i) {
                const auto off=24+2*(pos+i);
                int x=bytes[off]+256*bytes[off+1];
                if (x>=32768) x-=65536;
                CHECK(samples[i]==x/32768.f);
            }
        }
    }
}

void check_fade(const Group& a,const Group& b,const std::vector<Bytes>& old,
                const std::vector<Bytes>& next,const char *dir) {
    constexpr int64_t origin=21000, cut=87001;
    constexpr uint32_t length=480;
    ostf_example::GroupFade fade{a,b,cut,length};
    CHECK(!fade.render(cut,513) && !fade.render(-1,1));
    auto sample=[](const Bytes& bytes,int64_t frame) {
        auto i=24+2*(frame-origin);
        CHECK(i+1<int64_t(bytes.size()));
        int x=bytes[i]+256*bytes[i+1];
        return (x>=32768 ? x-65536 : x)/32768.f;
    };
    for (auto& group:{&old,&next}) for (auto& bytes:*group) {
        CHECK(bytes.size()==24+2*231480);
        for (int i=0;i<8;++i) CHECK(bytes[16+i]==((origin>>(8*i))&255));
    }
    for (uint32_t size:{512,257,1}) {
        for (int64_t pos=cut-611;pos<cut+1111;) {
            auto n=std::min<uint32_t>(size,uint32_t(cut+1111-pos));
            CHECK(fade.render(pos,n));
            for (int v=0;v<2;++v) for (uint32_t i=0;i<n;++i) {
                double t=std::clamp(double(pos+i-cut)/(length-1),0.,1.);
                double w=3*t*t-2*t*t*t;
                double expected=(1-w)*sample(old[v],pos+i)+w*sample(next[v],pos+i);
                CHECK(std::abs(fade.output[v][i]-expected)<0.0000001);
            }
            pos+=n;
        }
    }
    // Interleaved stereo audition pairs, one stem per channel at original gain.
    std::ofstream file(std::string(dir)+"/comparison.f32",std::ios::binary);
    for (int64_t pos=cut-48000;pos<cut+48000;) {
        auto n=std::min<uint32_t>(257,uint32_t(cut+48000-pos));
        CHECK(fade.render(pos,n));
        for (uint32_t i=0;i<n;++i) {
            const auto& hard=pos+i<cut ? old : next;
            float frame[]={sample(hard[0],pos+i),sample(hard[1],pos+i),
                           fade.output[0][i],fade.output[1][i]};
            file.write(reinterpret_cast<const char*>(frame),sizeof(frame));
        }
        pos+=n;
    }
    CHECK(file.flush());
    CHECK(fade.render(cut-1,482));
    for (int v=0;v<2;++v) {
        double step=std::abs(sample(next[v],cut)-sample(old[v],cut-1));
        double smooth=std::abs(fade.output[v][1]-fade.output[v][0]);
        std::cout<<"voice "<<v<<" abrupt "<<step<<" fade "<<smooth<<"\n";
    }
    std::cout<<"PASS dual CLAP fade, 1/257/512 frames, repeated seeks\n";
}

void check_fade_rate(const Group& a,const Group& b,const std::vector<Bytes>& old,
                     const std::vector<Bytes>& next,int hz) {
    constexpr int64_t cut=87001;
    const auto base=cut*hz/48000-611;
    ostf_example::GroupFade fade{a,b,cut,480};
    auto sample=[hz](const Bytes& bytes,int64_t frame) {
        const auto index=frame*48000/hz-21000, rem=frame*48000%hz;
        auto read=[&](int64_t i) {
            CHECK(i>=0 && 25+2*i<int64_t(bytes.size()));
            int x=bytes[24+2*i]+256*bytes[25+2*i];
            return x>=32768 ? x-65536 : x;
        };
        return (double(read(index))*(hz-rem)+double(read(index+1))*rem)/(32768.*hz);
    };
    float continuous[2][2200];
    double peak=0;
    for (uint32_t size:{512,257,1}) {
        for (uint32_t pos=0;pos<2200;) {
            auto n=std::min(size,2200u-pos);
            CHECK(fade.render(base+pos,n));
            for (uint32_t i=0;i<n;++i) {
                const auto frame=base+pos+i;
                double t=std::clamp((frame*48000./hz-cut)/479.,0.,1.);
                double w=3*t*t-2*t*t*t;
                for (int v=0;v<2;++v) {
                    const auto value=fade.output[v][i];
                    double expected=(1-w)*sample(old[v],frame)+w*sample(next[v],frame);
                    CHECK(std::abs(value-expected)<1e-7);
                    peak=std::max(peak,std::abs(value-expected));
                    if (size==512) continuous[v][pos+i]=value;
                    else CHECK(continuous[v][pos+i]==value);
                }
            }
            pos+=n;
        }
    }
    for (int pos:{900,612,750,610,1200}) {
        CHECK(fade.render(base+pos,257));
        for (int v=0;v<2;++v)
            CHECK(std::equal(fade.output[v],fade.output[v]+257,continuous[v]+pos));
    }
    std::cout<<"PASS fade rate "<<hz<<" peak "<<peak<<" 5 seeks, 3 block sizes\n";
}

template<size_t N=2,class Create>
void check_handoff(const std::vector<Bytes>& before,const std::vector<Bytes>& after,
                   Create create,int hz,bool late,int64_t origin=21000,int64_t cut=87001,bool cancel=false) {
    Group players;
    CHECK(replace_group(players,before,create,hz,true));
    const auto center=cut*hz/48000;
    ostf_example::VoiceHandoff<N> swap(players,cut,480);
    if (cancel) {
        ostf_example::VoiceHandoff<N> early(players,cut,480);
        CHECK(early.cancel() && !early.publish(after,create));
        ostf_example::VoiceHandoff<N> loading(players,cut,480);
        int loaded=0;
        CHECK(!loading.publish(after,[&] {
            if (++loaded==N) CHECK(loading.cancel());
            return create();
        }));
        CHECK(loaded==N);
    }
    std::atomic<int> phase{0};
    auto wait=[&](int target) { while (phase.load()<target) std::this_thread::yield(); };
    auto read=[hz,origin](const Bytes& bytes,int64_t frame) {
        auto i=frame*48000/hz-origin, rem=frame*48000%hz;
        auto x=[&](int64_t k) {
            CHECK(k>=0 && 25+2*k<int64_t(bytes.size()));
            int s=bytes[24+2*k]+256*bytes[25+2*k];
            return s<32768 ? s : s-65536;
        };
        return (double(x(i))*(hz-rem)+double(x(i+1))*rem)/(32768.*hz);
    };
    std::thread audio([&] {
        for (auto& voice:players) CHECK(voice->start());
        auto check=[&](int64_t first,bool switched) {
            CHECK(swap.render(first,257) && swap.switching()==switched);
            for (size_t v=0;v<N;++v) for (int i=0;i<257;++i) {
                double u=switched ? std::clamp(((first+i)*48000./hz-cut)/479.,0.,1.) : 0.;
                double w=u*u*(3-2*u);
                double expected=(1-w)*read(before[v],first+i)+w*read(after[v],first+i);
                CHECK(std::abs(swap.channel(v)[i]-expected)<1e-7);
            }
        };
        check(center-700,false);
        phase=1;
        wait(2);
        check(center-443,false); // last instance still under construction
        if (late) check(center-186,false); // missed the deadline
        phase=3;
        wait(4);
        if (cancel) {
            check(center-443,true); // B started, but no B sample mixed yet
            phase=5;
            wait(6);
        }
        for (int i=0;i<6;++i) check(center-186+257*i,!late && !cancel);
        check(center-443,!late && !cancel); // seek back after the decision
        swap.stop();
        for (auto& voice:players) {
            voice->plugin->stop_processing(voice->plugin);
            voice->started=false;
        }
    });
    wait(1);
    auto broken=after;
    broken.back().pop_back();
    CHECK(!swap.publish(broken,create));
    broken=after;
    for (auto& packet:broken) packet[16]^=1;
    CHECK(!swap.publish(broken,create));
    int created=0;
    CHECK(swap.publish(after,[&] {
        if (++created==N) { phase=2; wait(3); }
        return create();
    }));
    CHECK(!swap.publish(after,create));
    phase=4;
    if (cancel) {
        wait(5);
        CHECK(swap.cancel() && !swap.cancel() && !swap.publish(after,create));
        phase=6;
    }
    audio.join();
    if (!late && !cancel) CHECK(!swap.cancel());
    std::cout<<"PASS CLAP two-thread handoff "<<hz<<(cancel ? " cancelled" : late ? " late kept old" : " on time")<<"\n";
}

// Host-only fault injection for this sample plugin, whose callbacks use
// plugin_data. Keep the original instance alive until control-thread teardown.
struct StartProbe : clap_plugin_t {
    const clap_plugin_t* original=nullptr;
    bool fail=false;
    mutable int fault=0;
    mutable unsigned pass_before_fault=0;
    mutable unsigned starts=0, stops=0, destroys=0;
    mutable std::thread::id audio_thread;
    std::atomic<int>* start_gate=nullptr;
    const clap_plugin_t* wrap(const clap_plugin_t* p,bool reject,bool playable=false) {
        CHECK(p && !original);
        static_cast<clap_plugin_t&>(*this)=*p;
        original=p;
        fail=reject;
        start_processing=[](const clap_plugin_t* plugin) {
            const auto& self=*static_cast<const StartProbe*>(plugin);
            ++self.starts;
            self.audio_thread=std::this_thread::get_id();
            const bool ok=!self.fail && self.original->start_processing(self.original);
            if (self.start_gate) {
                // Deterministic test barrier, never installed in the player.
                self.start_gate->store(1);
                while (self.start_gate->load()<2) std::this_thread::yield();
            }
            return ok;
        };
        stop_processing=[](const clap_plugin_t* plugin) {
            const auto& self=*static_cast<const StartProbe*>(plugin);
            CHECK(self.audio_thread==std::this_thread::get_id());
            ++self.stops;
            self.original->stop_processing(self.original);
        };
        if (playable) process=[](const clap_plugin_t* plugin,const clap_process_t* block) {
            auto& self=*static_cast<const StartProbe*>(plugin);
            auto p=self.original;
            if (self.pass_before_fault) {
                --self.pass_before_fault;
                return p->process(p,block);
            }
            const int fault=self.fault;
            auto request=*block;
            if (fault==3) --request.frames_count;
            const auto result=p->process(p,&request);
            self.fault=0;
            if (fault==1) return clap_process_status(CLAP_PROCESS_ERROR);
            if (fault==2) block->audio_outputs[0].data32[0][block->frames_count-1]=NAN;
            return result;
        };
        else process=[](const clap_plugin_t*,const clap_process_t*) -> clap_process_status {
            CHECK(false); // No member of a rejected group may reach process().
            return CLAP_PROCESS_ERROR;
        };
        destroy=[](const clap_plugin_t* plugin) {
            const auto& self=*static_cast<const StartProbe*>(plugin);
            ++self.destroys;
            self.original->destroy(self.original);
        };
        return this;
    }
};

// Cancel during the last start, after the last old-only block, or with
// no further render before stop. Neither publication nor cancel owns teardown.
template<size_t N,class Create>
void check_cancel_cleanup(const std::vector<Bytes>& a,const std::vector<Bytes>& b,
                          Create create,int hz,int mode) {
    std::array<StartProbe,N> probes{};
    std::atomic<int> phase{0};
    if (mode==0) probes.back().start_gate=&phase;
    {
        Group initial;
        CHECK(replace_group(initial,a,create,hz,true));
        constexpr int64_t cut=36001;
        ostf_example::VoiceHandoff<N> swap(initial,cut,480);
        size_t built=0;
        CHECK(swap.publish(b,[&] {return probes.at(built++).wrap(create(),false);}));
        CHECK(built==N);
        auto verify=[&](unsigned stops) {
            for (const auto& p:probes)
                CHECK(p.starts==1 && p.stops==stops && !p.destroys);
        };
        std::thread audio([&] {
            CHECK(start_group(initial));
            ostf_example::VoiceFade<N> baseline{initial,initial,0,2};
            const auto last=cut*hz/48000;
            auto block=[&](int64_t first) {
                CHECK(swap.render(first,257) && baseline.render(first,257));
                for (unsigned i=0;i<N;++i)
                    CHECK(std::equal(swap.channel(i),swap.channel(i)+257,baseline.output[i]));
            };
            block(last-256);
            if (mode!=0) {
                CHECK(swap.switching());
                phase=1;
                while (phase.load()<2) std::this_thread::yield();
            } else verify(1);
            if (mode!=2) {
                block(last+1);
                CHECK(!swap.switching());
                verify(1);
                block(last-256);
                block(last+500);
            }
            swap.stop();
            swap.stop();
            verify(1);
            for (auto& v:initial) {
                CHECK(v->started);
                v->plugin->stop_processing(v->plugin);
                v->started=false;
            }
        });
        while (phase.load()<1) std::this_thread::yield();
        verify(0);
        CHECK(swap.cancel() && !swap.cancel());
        verify(0);
        phase=2;
        audio.join();
        verify(1);
    }
    for (const auto& p:probes) CHECK(p.destroys==1 && p.stops==1);
}

template<class Create>
void check_trio_failure(const std::vector<Bytes>& a,const std::vector<Bytes>& b,
                        const Bytes& singer,Create create,int hz,unsigned failed,bool handoff) {
    using namespace ostf_example;
    std::array<StartProbe,3> probe{};
    unsigned built=0;
    const bool single=failed==3;
    auto inject=[&] {
        const auto i=built++;
        CHECK(i<probe.size());
        return probe[i].wrap(create(),single || failed==i);
    };
    auto verify=[&](bool closed) {
        CHECK(built==(single ? 1u : 3u));
        for (unsigned i=0;i<built;++i) {
            CHECK(probe[i].starts==unsigned(single || i<=failed));
            CHECK(probe[i].stops==unsigned(!single && i<failed));
            CHECK(probe[i].destroys==unsigned(closed));
        }
    };
    {
        Group initial,reference;
        CHECK(replace_group(initial,a,create,hz,true));
        CHECK(replace_group(reference,b,create,hz,true));
        TrioHandoff swap(initial,36000,480);
        TrioSequence seq(initial);
        if (handoff) CHECK(swap.publish(b,inject));
        else {
            for (int i=0;i<3;++i) CHECK(seq.schedule(36000+480*i,480));
            if (single) CHECK(seq.publish_voice(0,2,singer,inject));
            else CHECK(seq.publish(0,b,inject));
            CHECK(seq.reuse(1,0) && seq.publish(2,b,create));
        }
        std::thread audio([&] {
            CHECK(start_group(initial) && start_group(reference));
            auto check=[&](int64_t frame,bool recovered) {
                const auto first=frame*hz/48000;
                constexpr uint32_t n=257;
                CHECK(handoff ? swap.render(first,n) : seq.render(first,n));
                auto& expected=recovered ? reference : initial;
                VoiceFade<3> baseline{expected,expected,0,2};
                CHECK(baseline.render(first,n));
                for (unsigned v=0;v<3;++v) {
                    const auto* pcm=handoff ? swap.channel(v) : seq.channel(v);
                    CHECK(std::equal(pcm,pcm+n,baseline.output[v]));
                }
                verify(false);
            };
            check(36000,false);
            check(36500,false);
            check(37600,!handoff);
            check(36000,false); // rewind must not restart or stop any candidate twice
            if (handoff) {
                CHECK(!swap.switching());
                swap.stop();
            } else {
                CHECK(seq.status(0)==SequenceStatus::start_failed);
                CHECK(seq.status(1)==SequenceStatus::dependency_skipped && seq.accepted(2));
                seq.stop();
            }
            verify(false);
            for (auto* group:{&initial,&reference}) for (auto& voice:*group) {
                voice->plugin->stop_processing(voice->plugin);
                voice->started=false;
            }
        });
        audio.join();
    }
    verify(true);
}

// The Node receiver verifies the archive and routes by stable voice ID.
// The host separately checks every packet against the reviewed audition.
template<size_t N,class Create>
void check_stored_recovery(const std::vector<Bytes>& a,const std::vector<Bytes>& reviewed,
                           const std::vector<Bytes>& saved,Create create,int hz,bool keep_live) {
    using namespace ostf_example;
    CHECK(saved==reviewed && saved.size()==N);
    Group initial,before,after;
    CHECK(replace_group(initial,a,create,hz,true));
    CHECK(replace_group(before,a,create,hz,true));
    CHECK(replace_group(after,reviewed,create,hz,true));
    VoiceFade<N> reference{before,after,keep_live ? 37000 : 38000,480};
    std::array<StartProbe,N+2> probes{};
    unsigned built=0, restored=0;
    auto factory=[&] {
        unsigned i=built++;
        CHECK(i<probes.size());
        return probes[i].wrap(create(),i==0,keep_live && i!=0 && i!=N-1);
    };
    {
        VoiceSequence<N> seq(initial);
        CHECK(seq.schedule(36000,480) && seq.schedule(37000,480) && seq.reserve_replacement());
        CHECK(seq.schedule(38000,480) && seq.publish(0,reviewed,factory));
        std::atomic<int> phase{0};
        auto wait=[&](int n){while (phase.load()<n) std::this_thread::yield();};
        std::thread audio([&] {
            CHECK(start_group(initial) && start_group(before) && start_group(after));
            auto range=[&](int64_t pos,int64_t end,int step) {
                for (;pos<end;pos+=step) {
                    auto n=uint32_t(std::min<int64_t>(step,end-pos));
                    CHECK(seq.render(pos,n) && reference.render(pos,n));
                    for (size_t v=0;v<N;++v)
                        CHECK(std::equal(seq.channel(v),seq.channel(v)+n,reference.output[v]));
                }
            };
            const auto first=int64_t(35000)*hz/48000, cut=int64_t(37000)*hz/48000;
            const auto recovery=int64_t(38000)*hz/48000, end=int64_t(39000)*hz/48000;
            range(first,cut,257);
            phase=1; wait(2);
            range(cut,recovery,512);
            phase=3; wait(4);
            range(recovery,end,257);
            range(first,end,1);
            CHECK(seq.accepted(2)==keep_live && seq.accepted(3)==!keep_live);
            seq.stop();
            for (auto group:{&initial,&before,&after}) for (auto& v:*group) {
                v->plugin->stop_processing(v->plugin);
                v->started=false;
            }
        });
        wait(1);
        CHECK(seq.failed_voice(0)==0 && seq.retry_failed_voice(0,1,0,reviewed[0],factory));
        CHECK(seq.replace_pending_voice(1,N-1,reviewed.back(),factory));
        CHECK(!seq.reschedule_retry(1,3));
        if (!keep_live) CHECK(seq.cancel(2));
        phase=2; wait(3);
        CHECK(!seq.reschedule_retry(1,3));
        auto recover=[&](const std::vector<Bytes>& packets) {
            if (seq.status(2)!=SequenceStatus::cancelled || packets!=reviewed) return false;
            return seq.publish(3,packets,[&](){++restored; return create();});
        };
        auto wrong=saved;
        wrong.back().back()^=1;
        CHECK(!recover(wrong) && restored==0);
        CHECK(recover(saved)==!keep_live && restored==(keep_live ? 0u : N));
        phase=4;
        audio.join();
    }
    CHECK(built==N+2);
    for (unsigned i=0;i<built;++i) {
        const unsigned active=keep_live && i!=0 && i!=N-1;
        CHECK(probes[i].starts==active+unsigned(i==0) && probes[i].stops==active &&
              probes[i].destroys==1);
    }
    std::cout<<"PASS stored recovery "<<hz<<" voices="<<N<<" live="<<keep_live
             <<" restored="<<restored<<" exact PCM, rewind, cleanup\n";
}

// Fail a retained or newly prepared voice, then replace only that player.
template<size_t N,class Create>
void check_retry(const std::vector<Bytes>& a,const std::vector<Bytes>& b,
                 const Bytes& singer,Create create,int hz,unsigned failed,int mode=0) {
    using namespace ostf_example;
    const bool late=mode==1, cancelled=mode==2, twice=mode==3;
    std::array<StartProbe,N+3> probes{};
    unsigned built=0;
    auto factory=[&] {
        auto i=built++;
        CHECK(i<probes.size());
        const bool reject=i==(failed==N-1 ? N : failed) || (twice && i==N);
        return probes[i].wrap(create(),reject,!reject && i!=N-1);
    };
    {
        Group initial,before,after;
        auto c=b;
        c.back()=singer;
        CHECK(replace_group(initial,a,create,hz,true));
        CHECK(replace_group(before,a,create,hz,true));
        CHECK(replace_group(after,c,create,hz,true));
        VoiceFade<N> reference{before,after,mode ? 38000 : 37000,480};
        VoiceSequence<N> seq(initial);
        CHECK(seq.schedule(36000,480) && seq.reserve_replacement());
        CHECK(seq.schedule(36500,480) && seq.schedule(37000,480) && seq.schedule(38000,480));
        CHECK(seq.schedule(38500,480) && !seq.reschedule_retry(size_t(-1),4));
        CHECK(seq.publish(0,b,factory) && seq.replace_pending_voice(0,N-1,singer,factory));
        CHECK(seq.reuse(2,1) && !seq.failed_voice(1) && !seq.failed_voice(size_t(-1)));
        CHECK(!seq.retry_failed_voice(1,3,failed,c[failed],factory));
        std::atomic<int> phase{0};
        std::thread audio([&] {
            CHECK(start_group(initial) && start_group(before) && start_group(after));
            auto range=[&](int64_t first,int64_t end,int step) {
                for (auto pos=first;pos<end;pos+=step) {
                    auto n=uint32_t(std::min<int64_t>(step,end-pos));
                    CHECK(seq.render(pos,n) && reference.render(pos,n));
                    for (size_t v=0;v<N;++v)
                        CHECK(std::equal(seq.channel(v),seq.channel(v)+n,reference.output[v]));
                }
            };
            auto first=int64_t(35000)*hz/48000, cut=int64_t(37000)*hz/48000;
            auto end=int64_t(39000)*hz/48000;
            range(first,cut,257);
            phase=1;
            while (phase.load()!=2) std::this_thread::yield();
            auto recovery=int64_t(38000)*hz/48000;
            range(cut,recovery,512);
            phase=3;
            while (phase.load()!=4) std::this_thread::yield();
            range(recovery,end,512);
            range(first,end,1);
            CHECK(seq.accepted(mode ? 4 : 3) && seq.failed_voice(1)==failed);
            CHECK(seq.status(3)==(late ? SequenceStatus::late : cancelled ? SequenceStatus::cancelled :
                                 twice ? SequenceStatus::start_failed : SequenceStatus::accepted));
            seq.stop();
            for (auto group:{&initial,&before,&after}) for (auto& v:*group) {
                v->plugin->stop_processing(v->plugin);
                v->started=false;
            }
        });
        while (phase.load()!=1) std::this_thread::yield();
        CHECK(seq.failed_voice(1)==failed && !seq.failed_voice(0) && !seq.failed_voice(2));
        CHECK(seq.status(2)==SequenceStatus::dependency_skipped);
        CHECK(!seq.retry_failed_voice(1,2,failed,c[failed],factory));
        CHECK(!seq.retry_failed_voice(1,3,(failed+1)%N,c[failed],factory));
        CHECK(!seq.retry_failed_voice(1,3,failed,Bytes{},factory));
        CHECK(!seq.retry_failed_voice(1,3,failed,c[failed],[](){return static_cast<const clap_plugin_t*>(nullptr);}));
        auto delayed=[&] {
            if (late) {
                phase=2;
                while (phase.load()!=3) std::this_thread::yield();
            }
            return factory();
        };
        CHECK(seq.retry_failed_voice(1,3,failed,c[failed],delayed));
        CHECK(!seq.retry_failed_voice(1,4,failed,c[failed],factory));
        CHECK(!seq.reschedule_retry(0,4) && !seq.reschedule_retry(1,4));
        if (!late) {
            CHECK(!seq.reschedule_retry(3,4));
            if (cancelled) CHECK(seq.cancel(3));
            phase=2;
            while (phase.load()!=3) std::this_thread::yield();
        }
        if (twice) {
            CHECK(seq.failed_voice(3)==N-1 && !seq.reschedule_retry(3,4));
            CHECK(seq.retry_failed_voice(3,4,N-1,c.back(),factory));
        } else if (mode) {
            CHECK(!seq.reschedule_retry(3,2) && !seq.reschedule_retry(3,3));
            CHECK(seq.reschedule_retry(3,4) && !seq.reschedule_retry(3,5));
        } else CHECK(!seq.reschedule_retry(3,4));
        CHECK(built==N+2+unsigned(twice));
        phase=4;
        audio.join();
    }
    for (unsigned i=0;i<built;++i) {
        auto& p=probes[i];
        const unsigned starts=i==N-1 ? 0 : i<failed ||
            (twice && ((i>0 && i<N-1) || i==N+1)) ? 2 : 1;
        CHECK(p.starts==starts && p.stops==starts-unsigned(p.fail) && p.destroys==1);
    }
    std::cout<<"PASS retry "<<N<<" "<<hz<<" failed voice "<<failed<<" mode "<<mode<<" exact PCM, rewind, cleanup\n";
}

// Two successive single edits borrow a scheduled base. A cancelled base
// must invalidate the result, even after replacing every staged player.
template<size_t N,class Create>
void check_voice_dependency(const std::vector<Bytes>& a,const std::vector<Bytes>& b,
                            const Bytes& singer,Create create,int hz,bool cancel) {
    using namespace ostf_example;
    Group initial, expected;
    auto c=b;
    c.back()=singer;
    CHECK(replace_group(initial,a,create,hz,true));
    CHECK(replace_group(expected,cancel ? a : c,create,hz,true));
    VoiceSequence<N> seq(initial);
    CHECK(seq.schedule(35000,480) && seq.schedule(36000,480));
    CHECK(seq.reserve_replacement() && seq.reserve_replacement() && seq.schedule(37000,480));
    CHECK(seq.publish(0,b,create) && seq.reuse(1,0) && seq.reuse(4,1));
    CHECK(seq.replace_pending_voice(1,N-1,singer,create));
    CHECK(seq.replace_pending_voice(2,N-2,b[N-2],create));
    if (cancel) CHECK(seq.cancel(0));
    std::thread audio([&] {
        CHECK(start_group(initial) && start_group(expected));
        VoiceFade<N> ref{expected,expected,0,2};
        for (int frame:{37800,36500,37800}) {
            auto first=int64_t(frame)*hz/48000;
            CHECK(seq.render(first,257) && ref.render(first,257));
            for (size_t v=0;v<N;++v)
                CHECK(std::equal(seq.channel(v),seq.channel(v)+257,ref.output[v]));
        }
        CHECK(seq.status(3)==(cancel ? SequenceStatus::dependency_skipped : SequenceStatus::accepted));
        CHECK(seq.status(4)==SequenceStatus::dependency_skipped);
        seq.stop();
        for (auto group:{&initial,&expected}) for (auto& v:*group) {
            v->plugin->stop_processing(v->plugin);
            v->started=false;
        }
    });
    audio.join();
    std::cout<<"PASS voice dependency "<<N<<" "<<hz<<" cancelled="<<cancel<<"\n";
}

// Force the consumer to cross the deadline inside the factory in the late case.
template<size_t N,class Create>
void check_replacement_chain(const std::vector<Bytes>& a,const std::vector<Bytes>& b,
                             const Bytes& singer,Create create,int hz,bool late,bool sparse=false) {
    using namespace ostf_example;
    auto c=b;
    c.back()=singer;
    Group initial, before, after;
    CHECK(replace_group(initial,a,create,hz,true));
    CHECK(replace_group(before,a,create,hz,true));
    CHECK(replace_group(after,late ? b : c,create,hz,true));
    VoiceFade<N> reference{before,after,36000,480};
    VoiceSequence<N> seq(initial);
    CHECK(seq.schedule(36000,480));
    for (int i=1;i<8;++i) CHECK(seq.reserve_replacement());
    CHECK(!seq.reserve_replacement() && !seq.schedule(36480,480));
    CHECK(!seq.replace_pending(0,c,create) && seq.publish(0,b,create));
    std::atomic<int> phase{0};
    auto wait=[&](int n){while (phase.load()<n) std::this_thread::yield();};
    std::thread audio([&] {
        CHECK(start_group(initial) && start_group(before) && start_group(after));
        const int64_t boundary=int64_t(36000)*hz/48000+1;
        const int64_t first=int64_t(35000)*hz/48000, end=int64_t(39000)*hz/48000;
        auto range=[&](int64_t pos,int64_t limit,int step) {
            for (;pos<limit;pos+=step) {
                auto n=uint32_t(std::min<int64_t>(step,limit-pos));
                CHECK(seq.render(pos,n) && reference.render(pos,n));
                for (size_t v=0;v<N;++v)
                    CHECK(std::equal(seq.channel(v),seq.channel(v)+n,reference.output[v]));
            }
        };
        range(first,boundary,257);
        phase=1; wait(2);
        range(boundary,boundary+1,1);
        phase=3; wait(4);
        range(boundary+1,end,512);
        range(first,end,1);
        CHECK(seq.accepted(late ? 6 : 7));
        if (late) CHECK(seq.status(7)==SequenceStatus::dependency_skipped);
        seq.stop();
        for (auto group:{&initial,&before,&after}) for (auto& v:*group) {
            v->plugin->stop_processing(v->plugin);
            v->started=false;
        }
    });
    wait(1);
    size_t built=0;
    auto one=[&](){++built; return create();};
    for (size_t i=0;i<6;++i) {
        if (sparse) {
            // Change two different positions, then restore both before edit 7.
            const unsigned v=(i==1 || i==2) ? N-2 : N-1;
            const auto& packet=i==1 ? a[v] : i==0 || i==4 ? c[v] : b[v];
            CHECK(seq.replace_pending_voice(i,v,packet,one) && built==i+1);
        } else CHECK(seq.replace_pending(i,i%2 ? b : c,create));
        CHECK(seq.status(i)==SequenceStatus::cancelled && !seq.replace_pending(i,c,create));
    }
    auto bad=c;
    bad.back()[8]^=1;
    CHECK(!seq.replace_pending(6,bad,create));
    CHECK(!seq.replace_pending_voice(6,N-1,bad.back(),one));
    CHECK(!seq.replace_pending_voice(6,N,singer,one));
    CHECK(!seq.replace_pending_voice(6,N-1,singer,[](){return static_cast<const clap_plugin_t*>(nullptr);}));
    CHECK(built==(sparse ? 6u : 0u));
    size_t calls=0;
    CHECK(!seq.replace_pending(6,c,[&](){return ++calls==N ? nullptr : create();}));
    CHECK(calls==N && seq.status(6)==SequenceStatus::pending);
    if (late) {
        auto delayed=[&](){if (++calls==N+1) {phase=2; wait(3);} return create();};
        if (sparse) CHECK(!seq.replace_pending_voice(6,N-1,singer,delayed) && calls==N+1);
        else CHECK(!seq.replace_pending(6,c,delayed));
    } else {
        if (sparse) CHECK(seq.replace_pending_voice(6,N-1,singer,one) && built==7);
        else CHECK(seq.replace_pending(6,c,create));
        auto counted=[&](){++calls; return create();};
        CHECK(!seq.replace_pending(7,b,counted) && !seq.replace_pending(size_t(-1),b,counted));
        CHECK(!seq.replace_pending_voice(7,N-1,singer,counted));
        CHECK(calls==N && seq.status(7)==SequenceStatus::pending);
        phase=2; wait(3);
    }
    phase=4;
    audio.join();
    std::cout<<"PASS CLAP "<<hz<<" voices="<<N<<" sparse="<<sparse<<" chain late="<<late<<" exact PCM + rewind\n";
}

// Slots 1 and 2 share a deadline, never an identity. A previously queued
// reuse of 1 must not pick up 2, even when PCM and timing otherwise match.
template<size_t N,class Create>
void check_replacement(const std::vector<Bytes>& a,const std::vector<Bytes>& b,
                       const Bytes& singer,Create create,int hz,int mode) {
    using namespace ostf_example;
    using Status=SequenceStatus;
    const bool replace=mode==1, keep=mode==0;
    Group initial;
    CHECK(replace_group(initial,a,create,hz,true));
    VoiceSequence<N> seq(initial);
    CHECK(!seq.reserve_replacement());
    CHECK(seq.schedule(36000,480) && seq.schedule(36480,480) && seq.reserve_replacement());
    CHECK(!seq.schedule(36959,480));
    for (int i=2;i<=5;++i) CHECK(seq.schedule(36000+480*i,480));
    CHECK(seq.publish(0,b,create) && seq.publish_voice(1,N-1,singer,create,0));
    CHECK(!seq.cancel(2) && !seq.publish(2,b,create) && !seq.return_to_initial(2));
    CHECK(!seq.publish_voice(2,N-1,a.back(),create,0) && !seq.reuse(2,0));
    CHECK(seq.return_to_initial(3) && seq.reuse(4,1) && seq.return_to_initial(6));
    std::atomic<int> phase{0};
    auto wait=[&](int n){while (phase.load()<n) std::this_thread::yield();};
    double peak=0;
    std::thread audio([&] {
        CHECK(start_group(initial));
        const auto boundary=int64_t(36480)*hz/48000+1;
        const auto start=int64_t(35000)*hz/48000, end=int64_t(39400)*hz/48000;
        auto range=[&](int64_t pos,int64_t limit,int step) {
            for (;pos<limit;pos+=step) {
                const auto count=uint32_t(std::min<int64_t>(step,limit-pos));
                CHECK(seq.render(pos,count));
                for (uint32_t i=0;i<count;++i) {
                    const int64_t tick=(pos+i)*48000;
                    auto ramp=[&](int k) {
                        const auto u=std::clamp((double(tick)/hz-36000-480*k)/479.,0.,1.);
                        return u*u*(3-2*u);
                    };
                    auto sample=[&](const Bytes& pcm) {
                        auto get=[&](int64_t j) {
                            const auto k=24+2*(j-34000);
                            CHECK(k>=24 && k+1<int64_t(pcm.size()));
                            const int x=pcm[k]+256*pcm[k+1];
                            return x<32768 ? x : x-65536;
                        };
                        const auto j=tick/hz,r=tick%hz;
                        return (get(j)*double(hz-r)+get(j+1)*double(r))/(32768.*hz);
                    };
                    for (size_t v=0;v<N;++v) {
                        const double original=sample(a[v]), edited=sample(b[v]);
                        const double chosen=v!=N-1 ? edited : keep ? sample(singer) : replace ? original : edited;
                        const double recall=keep ? ramp(3) : replace ? ramp(4) : 0.;
                        const double expected=original+(edited-original)*ramp(0)+(chosen-edited)*ramp(1)
                            +(original-chosen)*ramp(2)+(chosen-original)*(recall-(mode==2 ? 0. : ramp(5)));
                        const auto error=std::abs(seq.channel(unsigned(v))[i]-expected);
                        CHECK(error<1e-7);
                        peak=std::max(peak,error);
                    }
                }
            }
        };
        range(start,boundary,257);
        phase=1; wait(2);
        range(boundary,boundary+1,1);
        phase=3; wait(4);
        range(boundary+1,end,512);
        range(start,end,1);
        CHECK(seq.accepted(0) && seq.accepted(3) && seq.accepted(6));
        CHECK(seq.status(1)==(keep ? Status::accepted : Status::cancelled));
        CHECK(seq.status(2)==(keep ? Status::dependency_skipped : replace ? Status::accepted : Status::late));
        CHECK(seq.status(4)==(keep ? Status::accepted : Status::dependency_skipped));
        CHECK(seq.accepted(5)==replace);
        seq.stop();
        for (auto& voice:initial) {
            voice->plugin->stop_processing(voice->plugin);
            voice->started=false;
        }
    });
    wait(1);
    CHECK(seq.accepted(0) && seq.status(1)==Status::pending);
    if (!keep) {
        CHECK(seq.cancel(1) && !seq.reuse(5,1));
        if (replace) {
            CHECK(seq.publish_voice(2,N-1,a.back(),create,0));
            CHECK(!seq.publish(2,b,create) && seq.reuse(5,2));
        }
    }
    phase=2; wait(3);
    CHECK(!seq.cancel(1) && !seq.cancel(2) && !seq.publish(2,b,create));
    phase=4;
    audio.join();
    std::cout<<"PASS replacement "<<N<<" voices "<<hz<<" mode "<<mode<<" peak "<<peak<<"\n";
}

// Compare scheduled edits to independently sampled complete renders A, B and C.
template<class Create>
void check_trio_sequence(const std::vector<Bytes>& a,const std::vector<Bytes>& b,
                         const Bytes& singer,Create create,int hz,bool cancel,bool late=false) {
    using Status=ostf_example::SequenceStatus;
    const bool skip=cancel || late;
    std::atomic<int> phase{0};
    auto wait=[&](int n){while (phase.load()<n) std::this_thread::yield();};
    Group initial;
    CHECK(replace_group(initial,a,create,hz,true));
    ostf_example::TrioSequence seq(initial);
    for (int i=0;i<5;++i) CHECK(seq.schedule(36000+480*i,480));
    CHECK(!seq.publish(0,{b[0],b[1]},create));
    CHECK(seq.publish(0,b,create));
    CHECK(!seq.publish_voice(1,3,singer,create,0));
    auto shifted=singer;
    shifted[16]^=1;
    CHECK(!seq.publish_voice(1,2,shifted,create,0));
    CHECK(seq.status(5)==Status::unscheduled && seq.status(0)==Status::pending);
    CHECK(seq.reuse(2,0) && seq.return_to_initial(4));
    if (!late) CHECK(seq.publish_voice(1,2,singer,create,0) && seq.reuse(3,1));
    if (cancel) CHECK(seq.cancel(1));
    CHECK(!seq.channel(3));
    double peak=0;
    std::thread audio([&] {
        for (auto& voice:initial) CHECK(voice->start());
        auto at=[hz](int64_t frame){return frame*hz/48000;};
        // The barriers belong to this deterministic test, not the render path.
        if (late) wait(1);
        for (int step:{512,257,1}) {
            for (auto first=at(35000);first<at(39200);first+=step) {
                const auto count=uint32_t(std::min<int64_t>(step,at(39200)-first));
                CHECK(seq.render(first,count));
                if (late && phase.load()==1 && first+count>at(36480)+1) {
                    phase=2;
                    wait(3);
                }
                for (uint32_t i=0;i<count;++i) {
                    const auto tick=(first+i)*48000;
                    auto ramp=[&](int index) {
                        const double u=std::clamp((double(tick)/hz-36000-480*index)/479.,0.,1.);
                        return u*u*(3-2*u);
                    };
                    auto sample=[&](const Bytes& pcm) {
                        auto read=[&](int64_t frame) {
                            const auto k=24+2*(frame-34000);
                            CHECK(k>=24 && k+1<int64_t(pcm.size()));
                            const int x=pcm[k]+256*pcm[k+1];
                            return x<32768 ? x : x-65536;
                        };
                        const auto frame=tick/hz,rem=tick%hz;
                        return (read(frame)*double(hz-rem)+read(frame+1)*double(rem))/(32768.*hz);
                    };
                    const double edited=ramp(0)-ramp(4);
                    const double changed=skip ? 0. : ramp(1)-ramp(2)+ramp(3)-ramp(4);
                    for (int v=0;v<3;++v) {
                        const auto voice=v==2 ? changed : 0.;
                        const double expected=(1-edited)*sample(a[v])+(edited-voice)*sample(b[v])+voice*sample(singer);
                        const double error=std::abs(expected-seq.channel(v)[i]);
                        CHECK(error<1e-7);
                        peak=std::max(peak,error);
                    }
                }
            }
        }
        CHECK(seq.accepted(0) && seq.accepted(2) && seq.accepted(4));
        CHECK(seq.status(1)==(cancel ? Status::cancelled : late ? Status::late : Status::accepted));
        CHECK(seq.status(3)==(skip ? Status::dependency_skipped : Status::accepted));
        seq.stop();
        for (auto& voice:initial) {
            voice->plugin->stop_processing(voice->plugin);
            voice->started=false;
        }
    });
    if (late) {
        // Hold construction until the exact callback needing this singer has run.
        CHECK(seq.publish_voice(1,2,singer,[&] {
            phase=1;
            wait(2);
            CHECK(seq.accepted(0) && seq.status(1)==Status::late);
            return create();
        },0));
        CHECK(seq.status(1)==Status::late && !seq.cancel(1));
        CHECK(seq.reuse(3,1));
        phase=3;
    }
    audio.join();
    std::cout<<"PASS CLAP trio sequence "<<hz<<" cancel "<<cancel<<" late "<<late<<" peak "<<peak<<"\n";
}

template<class Create>
void check_sequence(const std::vector<Bytes>& a,const std::vector<Bytes>& b,Create create,int hz,bool cancel=false) {
    Group initial;
    CHECK(replace_group(initial,a,create,hz,true));
    ostf_example::GroupSequence seq(initial);
    CHECK(!seq.schedule(-1,480) && !seq.schedule(87001,1));
    CHECK(seq.schedule(87001,480) && !seq.schedule(87480,480));
    CHECK(seq.schedule(88001,480)); // A deliberately arrives after this interval
    const size_t next=cancel ? 5 : 2;
    if (cancel) CHECK(seq.schedule(89001,64) && seq.schedule(89065,64) && seq.schedule(89129,64));
    CHECK(seq.schedule(90001,64) && seq.schedule(90065,64) && seq.schedule(90129,480));
    std::atomic<int> phase{0};
    auto wait=[&](int target){while (phase.load()<target) std::this_thread::yield();};
    auto at=[hz](int64_t frame){return frame*hz/48000;};
    double peak=0;
    std::thread audio([&] {
        for (auto& v:initial) CHECK(v->start());
        auto verify=[&](int64_t first,uint32_t n) {
            CHECK(seq.render(first,n));
            for (uint32_t i=0;i<n;++i) {
                const auto tick=(first+i)*48000;
                const double frame=double(tick)/hz;
                // The late slot has no contribution. Reference uses one
                // continuous gain for B and its complement for A.
                auto ramp=[frame](int start,int len) {
                    double u=std::clamp((frame-start)/(len-1),0.,1.);
                    return u*u*(3-2*u);
                };
                double gain=ramp(87001,480)-ramp(90001,64)+ramp(90065,64)-ramp(90129,480);
                for (int v=0;v<2;++v) {
                    auto ref=[&](const Bytes& bytes) {
                        auto read=[&](int64_t j) {
                            const auto offset=24+2*(j-21000);
                            CHECK(offset>=24 && offset+1<int64_t(bytes.size()));
                            int s=bytes[offset]+256*bytes[offset+1];
                            return s<32768 ? s : s-65536;
                        };
                        const auto j=tick/hz;
                        return (double(read(j))*(hz-tick%hz)+double(read(j+1))*(tick%hz))/(32768.*hz);
                    };
                    double expected=(1-gain)*ref(a[v])+gain*ref(b[v]);
                    double error=std::abs(seq.channel(v)[i]-expected);
                    CHECK(error<1e-7);
                    peak=std::max(peak,error);
                }
            }
        };
        auto range=[&](int64_t start,int64_t end,int step) {
            for (auto i=start;i<end;i+=step) verify(i,uint32_t(std::min<int64_t>(end-i,step)));
        };
        auto first=at(86000), middle=at(89000), end=at(92000);
        verify(first,257);
        phase=1; wait(2);
        range(first+257,middle,257);
        CHECK(seq.accepted(0) && !seq.accepted(1));
        phase=3; wait(4);
        range(middle,end,512);
        CHECK(!seq.accepted(1) && seq.accepted(next) && seq.accepted(next+1) && seq.accepted(next+2));
        if (cancel) CHECK(!seq.accepted(2) && !seq.accepted(3) && !seq.accepted(4));
        verify(at(90001)-7,512); // three boundaries in one callback
        range(first,end,1);
        range(first,end,257);
        seq.stop();
        CHECK(!seq.render(first,1));
        for (auto& v:initial) {
            v->plugin->stop_processing(v->plugin);
            v->started=false;
        }
    });
    wait(1);
    CHECK(!seq.publish(next+3,b,create) && !seq.cancel(next+3));
    CHECK(seq.publish(0,b,create) && !seq.publish(0,b,create));
    phase=2; wait(3);
    CHECK(seq.publish(1,a,create)); // staged but never adopted
    CHECK(!seq.cancel(0) && !seq.cancel(1));
    if (cancel) {
        CHECK(seq.publish(2,a,create));
        CHECK(seq.reuse(3,2) && seq.publish_voice(4,1,b[1],create,3));
        CHECK(seq.cancel(2) && !seq.cancel(2));
        CHECK(!seq.publish(2,a,create) && !seq.return_to_initial(2));
        CHECK(!seq.reuse(next,2) && !seq.publish_voice(next,1,b[1],create,2));
    }
    CHECK(seq.publish(next+2,a,create) && seq.publish(next+1,b,create));
    auto broken=a;
    broken[1].pop_back();
    CHECK(!seq.publish(next,broken,create) && seq.publish(next,a,create));
    phase=4;
    audio.join();
    std::cout<<"PASS sequence "<<hz<<(cancel ? " cancelled base + 2 dependent skips" : "")<<" 4 transitions, late skip, seek, 3 in one block, peak "<<peak<<"\n";
}

template<class Create>
void check_repeat(const std::vector<Bytes>& a,const std::vector<Bytes>& b,Create create,int hz) {
    // Compare with fully independent copies, including initial instances.
    int loads[2]={};
    Group first[2];
    auto prepare=[&](int mode,ostf_example::GroupSequence& seq) {
        auto make=[&]() { ++loads[mode]; return create(); };
        CHECK(replace_group(first[mode],a,make,hz,true));
        for (int i=0;i<8;++i) CHECK(seq.schedule(87001+12000*i,480));
        CHECK(!seq.schedule(183001,480));
        CHECK(!seq.reuse(1,0) && !seq.reuse(1,1) && !seq.reuse(0,1));
        CHECK(!seq.return_to_initial(8));
        for (int i=0;i<8;++i) {
            if (!mode || i==0) CHECK(seq.publish(i,i%2 ? a : b,make));
            else if (i%2) CHECK(seq.return_to_initial(i));
            else CHECK(seq.reuse(i,i-2)); // chain B -> B -> B -> B
        }
        CHECK(!seq.publish(1,a,make) && !seq.reuse(2,0) && !seq.return_to_initial(0));
        for (auto& v:first[mode]) CHECK(v->start());
    };
    ostf_example::GroupSequence full(first[0]), shared(first[1]);
    prepare(0,full);
    prepare(1,shared);
    CHECK(loads[0]==18 && loads[1]==4);
    int64_t checked=0;
    auto compare=[&](int64_t pos,uint32_t n) {
        CHECK(full.render(pos,n) && shared.render(pos,n));
        for (int v=0;v<2;++v)
            CHECK(!std::memcmp(full.channel(v),shared.channel(v),n*sizeof(float)));
        checked+=2*n;
    };
    const auto end=int64_t(173000)*hz/48000;
    for (auto pos=int64_t(85000)*hz/48000;pos<end;pos+=257)
        compare(pos,uint32_t(std::min<int64_t>(257,end-pos)));
    for (int i=7;i>=0;--i) {
        CHECK(full.accepted(i) && shared.accepted(i));
        compare(int64_t(87001+12000*i)*hz/48000-7,512);
        compare(int64_t(87241+12000*i)*hz/48000,1);
    }
    shared.stop();
    full.stop();
    // A late publication cannot be resurrected through a reference.
    ostf_example::GroupSequence missed(first[1]);
    CHECK(missed.schedule(87001,480) && missed.schedule(99001,480));
    CHECK(missed.render(int64_t(88000)*hz/48000,257));
    CHECK(missed.publish(0,b,create) && missed.reuse(1,0));
    CHECK(missed.render(int64_t(100000)*hz/48000,257));
    CHECK(!missed.accepted(0) && !missed.accepted(1));
    missed.stop();
    std::cout<<"PASS 8 switches "<<hz<<" players "<<loads[0]<<" -> "<<loads[1]
             <<" exact samples "<<checked<<" 16 seeks, missed source refused\n";
}

template<class Create>
void check_single_voice(const std::vector<Bytes>& a,const std::vector<Bytes>& b,Create create,int hz) {
    Group initial;
    CHECK(replace_group(initial,a,create,hz));
    ostf_example::GroupSequence full(initial),single(initial);
    constexpr int64_t firstCut=87001, step=12000;
    for (int i=0;i<5;++i) {
        CHECK(full.schedule(firstCut+i*step,480));
        CHECK(single.schedule(firstCut+i*step,480));
    }
    auto shifted=b[0];
    shifted[16]^=1;
    auto truncated=b[1];
    truncated.pop_back();
    CHECK(!single.publish_voice(0,2,b[0],create));
    CHECK(!single.publish_voice(0,0,shifted,create));
    CHECK(!single.publish_voice(0,1,truncated,create));
    CHECK(!single.publish_voice(1,1,b[1],create,0));
    CHECK(!single.publish_voice(1,1,b[1],create,1));
    int copies=0, replacements=0;
    auto both=[&] { ++copies; return create(); };
    auto one=[&] { ++replacements; return create(); };
    CHECK(full.publish(0,{b[0],a[1]},both) && single.publish_voice(0,0,b[0],one));
    CHECK(!single.publish_voice(0,1,b[1],one));
    CHECK(full.publish(1,b,both) && single.publish_voice(1,1,b[1],one,0));
    CHECK(full.publish(2,{a[0],b[1]},both) && single.publish_voice(2,0,a[0],one,1));
    CHECK(full.publish(3,a,both) && single.return_to_initial(3));
    CHECK(full.publish(4,{b[0],a[1]},both) && single.reuse(4,0));
    CHECK(copies==10 && replacements==3);
    int64_t samples=0, retained=0;
    auto check=[&](int64_t pos,uint32_t n,int fixed) {
        CHECK(full.render(pos,n) && single.render(pos,n));
        for (int v=0;v<2;++v) {
            CHECK(!std::memcmp(single.channel(v),full.channel(v),n*sizeof(float)));
            samples+=n;
        }
        if (fixed>=0) {
            ostf_example::GroupFade baseline{initial,initial,0,2};
            CHECK(baseline.render(pos,n));
            CHECK(!std::memcmp(single.channel(fixed),baseline.output[fixed],n*sizeof(float)));
            retained+=n;
        }
    };
    for (int i=0;i<5;++i) {
        auto center=(firstCut+i*step)*hz/48000;
        for (int j=-1;j<=4;++j) check(center+257*j,257,i==0 || i==4 ? 1 : i==3 ? 0 : -1);
        CHECK(single.accepted(i));
    }
    for (int i=4;i>=0;--i) check((firstCut+i*step)*hz/48000-7,512,-1);
    single.stop();
    full.stop();
    ostf_example::GroupSequence late(initial);
    CHECK(late.schedule(firstCut,480) && late.schedule(firstCut+step,480));
    CHECK(late.render((firstCut+500)*hz/48000,257));
    CHECK(late.publish_voice(0,0,b[0],create) && late.publish_voice(1,1,b[1],create,0));
    CHECK(late.render((firstCut+step+500)*hz/48000,257));
    CHECK(!late.accepted(0) && !late.accepted(1));
    late.stop();
    std::cout<<"PASS single voice "<<hz<<" exact "<<samples<<" retained "<<retained
             <<" new players "<<copies<<" -> "<<replacements<<"\n";
}

// Inject one failing player after it has written audio. This exercises a
// partial sequence prefix and the retained-player direct output path.
template<size_t N,class Create>
void check_failed_group(const std::vector<Bytes>& packets,Create create,int hz,
                        int64_t first,int64_t cut) {
    using namespace ostf_example;
    Group baseline;
    CHECK(replace_group(baseline,packets,create,hz));
    VoiceFade<N> ref{baseline,baseline,0,2};
    CHECK(ref.render(first+257,127));
    for (size_t bad=0;bad<N;++bad) {
        std::array<StartProbe,N> probes{};
        size_t built=0;
        auto wrap=[&]{return probes.at(built++).wrap(create(),false,true);};
        auto check=[&](auto& player,const StartProbe& probe) {
            PlaybackReport report;
            const bool retained=probe.fault==1;
            CHECK(!player.render_checked(first,257,report));
            CHECK(report.voice==int(bad) && report.rate_hz==hz);
            CHECK(report.issue==(retained ? PlaybackIssue::process_failed : PlaybackIssue::invalid_sample));
            CHECK(report.source==(retained ? PlaybackSource::retained : PlaybackSource::incoming));
            const auto boundary=(cut/48000)*hz+(cut%48000)*hz/48000+1;
            CHECK(report.first==(retained ? first : boundary));
            CHECK(report.first+report.frames==first+257);
            CHECK(report.sample==(retained ? -1 : first+256));
            for (size_t v=0;v<N;++v)
                CHECK(std::all_of(player.channel(v),player.channel(v)+512,[](float x){return x==0.f;}));
            CHECK(!probe.fault);
            CHECK(player.render_checked(first+257,127,report));
            CHECK(report.issue==PlaybackIssue::none && report.voice==-1 && report.sample==-1);
            for (size_t v=0;v<N;++v)
                CHECK(std::equal(player.channel(v),player.channel(v)+127,ref.output[v]));
            CHECK(!player.render_checked(first,513,report));
            CHECK(report.issue==PlaybackIssue::invalid_group_or_range && report.voice==-1 &&
                  report.first==first && report.frames==513 && report.sample==-1);
            for (size_t v=0;v<N;++v)
                CHECK(std::all_of(player.channel(v),player.channel(v)+512,[](float x){return x==0.f;}));
            player.stop();
        };
        {
            Group original;
            CHECK(replace_group(original,packets,wrap,hz));
            VoiceHandoff<N> handoff(original,cut,128);
            CHECK(handoff.render(first,257));
            probes[bad].fault=1;
            check(handoff,probes[bad]);
            VoiceFade<N> direct{original,original,0,2};
            probes[bad].fault=3;
            PlaybackReport report;
            CHECK(!direct.render_checked(first,257,report) && !probes[bad].fault);
            CHECK(report.issue==PlaybackIssue::invalid_sample && report.sample==first+256 &&
                  report.voice==int(bad) && report.source==PlaybackSource::retained);
            VoiceFade<N> outgoing{original,baseline,cut,128};
            probes[bad].fault=1;
            CHECK(!outgoing.render_checked(first,257,report));
            CHECK(report.issue==PlaybackIssue::process_failed && report.sample==-1 &&
                  report.voice==int(bad) && report.source==PlaybackSource::outgoing);
            for (const auto& channel:direct.output)
                CHECK(std::all_of(channel,channel+512,[](float x){return x==0.f;}));
            CHECK(direct.render(first+257,127));
            for (size_t v=0;v<N;++v)
                CHECK(std::equal(direct.output[v],direct.output[v]+127,ref.output[v]));
        }
        std::array<StartProbe,N> incoming{};
        VoiceSequence<N> sequence(baseline);
        CHECK(sequence.schedule(cut,128));
        built=0;
        CHECK(sequence.publish(0,packets,[&]{return incoming.at(built++).wrap(create(),false,true);}));
        incoming[bad].fault=2;
        check(sequence,incoming[bad]);
        CHECK(sequence.accepted(0));
    }
    std::cout<<"PASS "<<N<<" voices: process error, short write and NaN in each slot, silence and recovery @ "<<hz<<" Hz\n";
}

// One failed process call must not extend later deadlines within that block.
template<size_t N,class Create>
void check_singer_recovery(const std::vector<Bytes>& packets,const Bytes& singer,
                           Create create,int hz,bool late,int fault,unsigned slot=N-1,const char* run=nullptr,bool outgoing=false) {
    using namespace ostf_example;
    auto replacement=packets;
    replacement.at(slot)=singer;
    StartProbe prior{},probe{};
    Group initial,changed;
    unsigned built=0;
    CHECK(replace_group(initial,packets,[&]() -> const clap_plugin_t* {
        auto p=create();
        return outgoing && built++==slot ? prior.wrap(p,false,true) : p;
    },hz));
    CHECK(replace_group(changed,replacement,create,hz));
    VoiceSequence<N> seq(initial);
    for (int at:{36000,36064,36128,36384}) CHECK(seq.schedule(at,64));
    CHECK(seq.publish_voice(0,slot,singer,[&]{return probe.wrap(create(),false,true);}));
    CHECK(seq.return_to_initial(1));
    if (!late) CHECK(seq.reuse(2,0));
    CHECK(late ? seq.reuse(3,0) : seq.return_to_initial(3));
    auto frame=[hz](int64_t source){return source*hz/48000;};
    const auto start=frame(35984), resume=frame(36200);
    // The original player also renders the prefix before the fade.
    auto& failing=outgoing ? prior : probe;
    failing.pass_before_fault=outgoing ? 1 : 0;
    failing.fault=fault;
    PlaybackReport report;
    CHECK(!seq.render_checked(start,uint32_t(resume-start),report) && !failing.fault);
    CHECK(report.voice==int(slot) && report.source==(outgoing ? PlaybackSource::outgoing : PlaybackSource::incoming));
    CHECK(report.rate_hz==hz && report.first==frame(36000)+1 &&
          report.first+report.frames==frame(36064)+1);
    CHECK(report.issue==(fault==1 ? PlaybackIssue::process_failed : PlaybackIssue::invalid_sample));
    CHECK(report.sample==(fault==1 ? -1 : frame(36064)));
    for (size_t v=0;v<N;++v)
        CHECK(std::all_of(seq.channel(v),seq.channel(v)+512,[](float x){return x==0.f;}));
    const auto failed=report;
    CHECK(seq.accepted(0) && seq.accepted(1));
    CHECK(seq.status(2)==(late ? SequenceStatus::late : SequenceStatus::accepted));
    CHECK(seq.status(3)==SequenceStatus::pending);
    if (late) {
        // Even a control-side publication after the failed callback cannot revive it.
        seq.reuse(2,0);
        CHECK(seq.status(2)==SequenceStatus::late);
    }
    VoiceFade<N> before{initial,initial,0,2}, after{changed,changed,0,2};
    VoiceFade<N> scheduled{late?initial:changed,late?changed:initial,36384,64};
    VoiceFade<N> rewind{initial,changed,36000,64};
    auto verify=[&](int64_t pos,uint32_t n,VoiceFade<N>& reference) {
        CHECK(seq.render_checked(pos,n,report) && reference.render(pos,n));
        CHECK(report.issue==PlaybackIssue::none && report.voice==-1 && !report.frames &&
              report.source==PlaybackSource::unspecified && report.sample==-1);
        for (size_t v=0;v<N;++v)
            CHECK(std::equal(seq.channel(v),seq.channel(v)+n,reference.output[v]));
    };
    const auto n=uint32_t(frame(36360)-resume);
    CHECK(before.render(resume,n) && after.render(resume,n));
    CHECK(!std::equal(before.output[slot],before.output[slot]+n,after.output[slot]));
    verify(resume,n,late ? before : after);
    CHECK(seq.status(3)==SequenceStatus::pending);
    verify(resume+n,uint32_t(frame(36500)-frame(36360)),scheduled);
    CHECK(seq.accepted(3));
    verify(start,uint32_t(frame(36060)-start),rewind);
    verify(resume,n,late ? before : after);
    seq.stop();
    CHECK(probe.starts==1 && probe.stops==1);
    // Serialize the captured failure only after playback, on the probe thread.
    if (run) {
        std::cout<<"{\"format\":\"offline-playback-report/1\",\"runId\":\""<<run
                 <<"\",\"voiceCount\":"<<N<<",\"voice\":"<<failed.voice
                 <<",\"source\":\""<<(failed.source==PlaybackSource::outgoing?"outgoing":"incoming")
                 <<"\",\"issue\":\""
                 <<(failed.issue==PlaybackIssue::process_failed?"process_failed":"invalid_sample")
                 <<"\",\"rateHz\":"<<failed.rate_hz<<",\"first\":"<<failed.first
                 <<",\"frames\":"<<failed.frames<<",\"sample\":"<<failed.sample<<"}\n";
    }
}

// Offline host CLI. Parse the whole timeline before producing any samples.
template<size_t N,class Create>
void render_bus(const std::vector<Bytes>& packets,Create create,const char* dir,
                const char* rate,const char* destination,const Bytes* replacement) {
    using namespace ostf_example;
    const uint32_t hz=!std::strcmp(rate,"44100") ? 44100 : !std::strcmp(rate,"48000") ? 48000 :
                      !std::strcmp(rate,"96000") ? 96000 : 0;
    std::ifstream spec(std::string(dir)+"/gains.txt");
    int64_t first,count,step;
    CHECK(hz && (spec>>first>>count>>step) && first>=0 && count>0 && count<=60*hz &&
          first<=int64_t(INT32_MAX)*hz-count && step>0 && step<=512);
    std::array<std::vector<GainPoint>,N> lanes;
    for (auto& lane:lanes) {
        int n;
        CHECK((spec>>n) && n>0 && n<=4096);
        lane.resize(n);
        for (auto& p:lane) CHECK(spec>>p.frame>>p.value);
    }
    CHECK((spec>>std::ws).eof());
    GainPlan<N> plan;
    CHECK(plan.prepare(hz,lanes));
    Group group;
    CHECK(replace_group(group,packets,create,hz));
    const auto& header=packets.front();
    auto le=[&](int at,int length) {
        int64_t value=0;
        while (length) value=value*256+header[at+--length];
        return value;
    };
    const auto begin=le(16,8),end=begin+le(12,4);
    // Compare in reduced ticks, including the right interpolation neighbor.
    CHECK(first*160>=begin*(hz/300) && (first+count-1)*160<=(end-1)*(hz/300));
    auto before=VoiceFade<N>::view(group),after=before;
    Group incoming;
    int64_t start48=0,length48=2;
    if (replacement) {
        std::ifstream transition(std::string(dir)+"/transition.txt");
        int64_t slot;
        CHECK((transition>>slot>>start48>>length48) && (transition>>std::ws).eof());
        CHECK(slot>=0 && slot<int64_t(N) && start48>=begin && length48>=2 &&
              length48<=end-begin && start48<=end-length48);
        CHECK(replacement->size()==header.size() &&
              !std::memcmp(replacement->data()+8,header.data()+8,16));
        CHECK(replace_group(incoming,{*replacement},create,hz));
        after[size_t(slot)]=incoming.front().get();
    }
    VoiceBus<N> bus;
    PlaybackReport report;
    std::vector<float> result(static_cast<size_t>(count));
    for (int64_t pos=0;pos<count;pos+=step) {
        const auto n=uint32_t(std::min(step,count-pos));
        CHECK(bus.render_transition(before,after,start48,uint32_t(length48),plan,first+pos,n,report));
        std::copy_n(bus.output,n,result.data()+pos);
    }
    auto file=CreateFileA(destination,GENERIC_WRITE,0,nullptr,CREATE_NEW,FILE_ATTRIBUTE_NORMAL,nullptr);
    CHECK(file!=INVALID_HANDLE_VALUE);
    DWORD written=0;
    const auto size=DWORD(result.size()*sizeof(float));
    const bool ok=WriteFile(file,result.data(),size,&written,nullptr) && written==size;
    CHECK(CloseHandle(file) && ok);
}

// Exercise a real transition followed by a host-side mono monitor bus.
template<size_t N,class Create>
void check_mix_report(const std::vector<Bytes>& packets,const Bytes& singer,
                      Create create,int hz,unsigned slot,const char* run) {
    using namespace ostf_example;
    auto replacement=packets;
    replacement.at(slot)=singer;
    Group initial,changed;
    CHECK(replace_group(initial,packets,create,hz));
    CHECK(replace_group(changed,replacement,create,hz));
    VoiceFade<N> fade{initial,changed,36000,64};
    VoiceBus<N> bus;
    PlaybackReport report;
    const int64_t first=int64_t(36000)*hz/48000+1;
    const auto frames=uint32_t(int64_t(36064)*hz/48000+1-first);
    CHECK(fade.render_checked(first,frames,report));
    std::array<float,N> gains{};
    gains.fill(1.f);
    auto verify=[&] {
        CHECK(bus.mix_checked(fade.output,gains,first,frames,hz,report));
        CHECK(report.issue==PlaybackIssue::none && report.voice==-1 && report.sample==-1);
        for (uint32_t i=0;i<frames;++i) {
            double expected=0;
            for (size_t v=0;v<N;++v) expected+=fade.output[v][i];
            CHECK(bus.output[i]==float(expected));
        }
    };
    verify();
    const auto at=frames/2;
    const float limit=std::numeric_limits<float>::max();
    CHECK(VoiceFade<N>::interpolate(limit,-limit,0.5)==0.f);
    CHECK(VoiceFade<N>::interpolate(-limit,limit,0.25)==-limit/2);
    // Fault injection after successful player callbacks. The input samples
    // are individually finite but their sum is not representable in float32.
    fade.output[0][at]=limit;
    fade.output[1][at]=limit;
    CHECK(!bus.mix_checked(fade.output,gains,first,frames,hz,report));
    CHECK(report.issue==PlaybackIssue::invalid_sample && report.source==PlaybackSource::bus &&
          report.voice==-1 && report.sample==first+at);
    CHECK(std::all_of(bus.output,bus.output+512,[](float x){return x==0.f;}));
    const auto failure=report;
    CHECK(fade.output[0][at]==limit && fade.output[1][at]==limit);
    gains[0]=NAN;
    CHECK(!bus.mix_checked(fade.output,gains,first,frames,hz,report));
    CHECK(report.issue==PlaybackIssue::invalid_group_or_range);
    gains[0]=1.f;
    CHECK(fade.render_checked(first,frames,report));
    verify();
    std::cout<<"{\"format\":\"offline-playback-report/1\",\"runId\":\""<<run
             <<"\",\"voiceCount\":"<<N<<",\"voice\":"<<failure.voice
             <<",\"source\":\"bus\",\"issue\":\"invalid_sample\",\"rateHz\":"<<failure.rate_hz
             <<",\"first\":"<<failure.first<<",\"frames\":"<<failure.frames
             <<",\"sample\":"<<failure.sample<<"}\n";
}

// A host delivers the same timeline to every voice. The expected samples
// come from an independent linear render, indexed directly at each jump.
void check_transport_block(const clap_plugin_t *plugin,int hz,int64_t first,
                           const std::vector<float>& linear) {
    struct Change {uint32_t at; int source;};
    // -1 stopped, -2 playing without a seconds timeline.
    const Change changes[]={{0,0},{37,-1},{93,301},{127,3},{256,-2},
                            {257,171},{398,0},{511,511}};
    for (uint32_t size:{512u,127u,37u}) {
        for (uint32_t base=0;base<512;base+=size) {
            const auto n=std::min(size,512-base);
            auto clock=[&](Change c,uint32_t pos) {
                auto t=clock_at(first+std::max(c.source,0)+(pos-c.at),hz);
                if (c.source==-1) t.flags&=~CLAP_TRANSPORT_IS_PLAYING;
                if (c.source==-2) t.flags&=~CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
                return t;
            };
            auto initial=clock_at(first+11,hz);
            std::vector<clap_event_transport_t> list;
            for (auto c:changes) {
                if (c.at<base) initial=clock(c,base);
                else if (c.at<base+n) {
                    auto t=clock(c,c.at);
                    t.header.time=c.at-base;
                    list.push_back(t);
                }
            }
            using List=decltype(list);
            clap_input_events_t events{&list,
                [](const clap_input_events_t *e)->uint32_t {
                    return uint32_t(static_cast<const List*>(e->ctx)->size());
                },
                [](const clap_input_events_t *e,uint32_t i)->const clap_event_header_t* {
                    return &(*static_cast<const List*>(e->ctx))[i].header;
                }};
            float samples[512],*out=samples;
            std::fill_n(out,n,42.f);
            clap_audio_buffer_t bus{};
            bus.channel_count=1;
            bus.data32=&out;
            clap_process_t block{};
            block.steady_time=-1;
            block.transport=&initial;
            block.frames_count=n;
            block.audio_outputs=&bus;
            block.audio_outputs_count=1;
            block.in_events=&events;
            CHECK(plugin->process(plugin,&block)==CLAP_PROCESS_CONTINUE);
            for (uint32_t j=0;j<n;++j) {
                auto current=changes[0];
                for (auto c:changes) if (c.at<=base+j) current=c;
                const auto ref=current.source<0 ? 0.f : linear[current.source+base+j-current.at];
                CHECK(out[j]==ref);
            }
            if (size==512) {
                const auto good=list;
                for (int bad:{0,1,2}) {
                    list=good;
                    if (bad==0) list.back().header.time=n;
                    if (bad==1) list.back().header.time=1;
                    if (bad==2) list.back().header.size=sizeof(clap_event_header_t);
                    std::fill_n(out,n,42.f);
                    CHECK(plugin->process(plugin,&block)==CLAP_PROCESS_ERROR);
                    CHECK(std::all_of(out,out+n,[](float x){return x==0.f;}));
                }
            }
        }
    }
}

template<class Create>
// Check a host-clock interval against the full source and the minimal
// interpolation window. The extra source sample is never a transport frame.
void check_seek_rate(const char *dir,Create create,const std::vector<Bytes>& whole,
                     const std::vector<Bytes>& region,bool compare_float) {
    std::ifstream spec(std::string(dir)+"/window.txt");
    int64_t hz,first,count;
    CHECK(spec>>hz>>first>>count);
    CHECK((hz==44100 || hz==48000 || hz==96000) && first>=0 && count>0 &&
          count<=60*hz && first<=INT32_MAX*hz-count);
    Group active,isolated;
    CHECK(replace_group(active,whole,create,uint32_t(hz)));
    CHECK(replace_group(isolated,region,create,uint32_t(hz)));
    // Split seconds before multiplying to keep the test oracle independent.
    auto floor_frame=[hz](int64_t t){ return (t/hz)*48000+(t%hz)*48000/hz; };
    const auto begin=floor_frame(first);
    const auto last=first+count-1;
    const auto end=floor_frame(last)+((last%hz)*48000%hz!=0)+1;
    auto origin=[](const Bytes& b) {
        int64_t n=0;
        for (int i=7;i>=0;--i) n=n*256+b[16+i];
        return n;
    };
    const auto base=origin(whole.front());
    CHECK(origin(region.front())==begin && int64_t(region.front().size())==24+2*(end-begin));
    CHECK(begin>=base && end-base<=int64_t((whole.front().size()-24)/2));
    double peak=0;
    for (size_t v=0;v<whole.size();++v) {
        std::vector<float> expected;
        if (compare_float) {
            std::ifstream input(std::string(dir)+(v==0?"/lead.f32le":"/lower.f32le"),
                                std::ios::binary|std::ios::ate);
            CHECK(input && input.tellg()==count*4);
            expected.resize(size_t(count));
            input.seekg(0);
            CHECK(input.read(reinterpret_cast<char*>(expected.data()),count*4));
        }
        auto sample=[&](int64_t i) {
            const auto k=24+2*(i-base);
            const auto x=whole[v][k]+256*whole[v][k+1];
            return x>=32768 ? x-65536 : x;
        };
        for (int size:{257,512,1}) for (int64_t pos=0;pos<count;pos+=size) {
            const auto n=uint32_t(std::min<int64_t>(size,count-pos));
            float a[512],b[512];
            auto play=[&](Group& group,float *out,float poison) {
                std::fill_n(out,n,poison);
                auto t=clock_at(first+pos,int(hz));
                clap_audio_buffer_t bus{};
                bus.channel_count=1;
                bus.data32=&out;
                clap_process_t block{};
                block.steady_time=-1;
                block.transport=&t;
                block.frames_count=n;
                block.audio_outputs=&bus;
                block.audio_outputs_count=1;
                auto p=group[v]->plugin;
                CHECK(p->process(p,&block)==CLAP_PROCESS_CONTINUE);
            };
            play(active,a,42.f);
            play(isolated,b,-42.f);
            for (uint32_t j=0;j<n;++j) {
                const auto at=first+pos+j;
                const auto i=floor_frame(at),rem=(at%hz)*48000%hz;
                const double ref=(sample(i)*(hz-rem)+(rem ? sample(i+1)*rem : 0))/(32768.*hz);
                CHECK(a[j]==b[j]);
                if (compare_float) CHECK(a[j]==expected[size_t(pos+j)]);
                peak=std::max(peak,std::abs(ref-a[j]));
            }
        }
        if (compare_float && count>=512) {
            check_transport_block(active[v]->plugin,int(hz),first,expected);
            check_transport_block(isolated[v]->plugin,int(hz),first,expected);
        }
    }
    if (compare_float && count>=512)
        check_failed_group<2>(region,create,int(hz),first,begin+96);
    if (compare_float && count>=512)
        std::cout<<"PASS two-voice transport jumps, silence and invalid events @ "<<hz<<" Hz\n";
    CHECK(peak<3e-8);
    if (compare_float) std::cout<<"PASS external float32 comparison 2 x "<<count<<" @ "<<hz<<" Hz (257/512/1)\n";
    std::cout<<"PASS CLAP "<<hz<<" Hz "<<count<<" frames "<<end-begin
             <<" source frames, peak error "<<peak<<"\n";
}

template<class Create>
void exercise_group(const char *dir,Create create,bool recall,bool fade,bool seek,bool rate_seek,bool recall_rate,bool trio,bool trio_handoff,bool trio_sequence,bool stored_recovery,bool compare_float) {
    auto read=[dir](const char *name) {
        std::ifstream f(std::string(dir)+"/"+name,std::ios::binary|std::ios::ate);
        CHECK(f && f.tellg()>=26 && f.tellg()<=5760024);
        Bytes b(static_cast<size_t>(f.tellg()));
        f.seekg(0);
        CHECK(f.read(reinterpret_cast<char*>(b.data()),b.size()));
        return b;
    };
    if (trio_handoff || trio_sequence || stored_recovery) {
        const std::vector<Bytes> prior{read("prior-lead"),read("prior-lower"),read("prior-middle")};
        const std::vector<Bytes> next{read("region-lead"),read("region-lower"),read("region-middle")};
        CHECK(prior[0]==next[0] && prior[1]!=next[1] && prior[2]!=next[2]);
        if (stored_recovery) {
            const std::vector<Bytes> saved{read("saved-lead"),read("saved-lower"),read("saved-middle")};
            for (int hz:{44100,48000,96000}) for (bool live:{false,true}) {
                check_stored_recovery<3>(prior,next,saved,create,hz,live);
                check_stored_recovery<2>({prior.front(),prior.back()},{next.front(),next.back()},
                                         {saved.front(),saved.back()},create,hz,live);
            }
            return;
        }
        if (trio_sequence) {
            const auto singer=read("singer-middle");
            CHECK(singer!=next[2]);
            for (int hz:{44100,48000,96000}) {
                for (bool late:{false,true}) for (int fault:{1,2,3}) {
                    check_singer_recovery<3>(next,singer,create,hz,late,fault);
                    check_singer_recovery<2>({next.front(),next.back()},singer,create,hz,late,fault);
                }
                std::cout<<"PASS "<<hz<<" Hz 12 singer recoveries: voice, failed slice, deadlines, next fade, rewind\n";
                for (bool cancel:{false,true}) check_trio_sequence(prior,next,singer,create,hz,cancel);
                check_trio_sequence(prior,next,singer,create,hz,false,true);
                for (int mode=1;mode<=3;++mode) {
                    check_retry<3>(prior,next,singer,create,hz,0,mode);
                    check_retry<2>({prior.front(),prior.back()},{next.front(),next.back()},singer,create,hz,0,mode);
                }
                for (unsigned v=0;v<3;++v) check_retry<3>(prior,next,singer,create,hz,v);
                for (unsigned v=0;v<2;++v)
                    check_retry<2>({prior.front(),prior.back()},{next.front(),next.back()},singer,create,hz,v);
                for (bool late:{false,true}) {
                    check_voice_dependency<3>(prior,next,singer,create,hz,late);
                    check_voice_dependency<2>({prior.front(),prior.back()},{next.front(),next.back()},singer,create,hz,late);
                    check_replacement_chain<3>(prior,next,singer,create,hz,late,true);
                    check_replacement_chain<2>({prior.front(),prior.back()},{next.front(),next.back()},singer,create,hz,late,true);
                    check_replacement_chain<3>(prior,next,singer,create,hz,late);
                    check_replacement_chain<2>({prior.front(),prior.back()},{next.front(),next.back()},singer,create,hz,late);
                }
                for (int mode=0;mode<3;++mode) {
                    check_replacement<3>(prior,next,singer,create,hz,mode);
                    check_replacement<2>({prior.front(),prior.back()},{next.front(),next.back()},singer,create,hz,mode);
                }
                for (unsigned v=0;v<3;++v) for (bool handoff:{false,true})
                    check_trio_failure(prior,next,singer,create,hz,v,handoff);
                check_trio_failure(prior,next,singer,create,hz,3,false);
                std::cout<<"PASS CLAP "<<hz<<" 7 startup failures: rollback, PCM, rewind, destruction\n";
            }
            return;
        }
        for (int hz:{44100,48000,96000}) {
            check_failed_group<3>(next,create,hz,int64_t(36000)*hz/48000,36096);
            check_handoff<3>(prior,next,create,hz,false,34000,36000);
            check_handoff<3>(prior,next,create,hz,true,34000,36000);
            check_handoff<3>(prior,next,create,hz,false,34000,36000,true);
            for (int mode=0;mode<3;++mode) {
                check_cancel_cleanup<3>(prior,next,create,hz,mode);
                check_cancel_cleanup<2>({prior[0],prior[1]},{next[0],next[1]},create,hz,mode);
            }
            std::cout<<"PASS CLAP "<<hz<<" 6 cancellation cleanup cases: audio stop once, original PCM, destruction\n";
        }
        return;
    }
    if (seek || rate_seek || recall_rate) {
        std::vector<Bytes> whole{read("whole-lead"),read("whole-lower")};
        std::vector<Bytes> region{read("region-lead"),read("region-lower")};
        if (trio) {
            whole.push_back(read("whole-middle"));
            region.push_back(read("region-middle"));
        }
        if (rate_seek || recall_rate) {
            check_seek_rate(dir,create,whole,region,compare_float);
            if (!recall_rate) return;
            std::ifstream spec(std::string(dir)+"/window.txt");
            int hz;
            CHECK(spec>>hz);
            const std::vector<Bytes> prior{read("prior-lead"),read("prior-lower")};
            const std::vector<Bytes> live{read("live-lead"),read("live-lower")};
            CHECK(prior[0]==region[0] && prior[1]!=region[1] && live==region);
            // Same PCM across bank loss/recovery. Also switch from a different
            // host-selected lower voice so a stuck old player is observable.
            constexpr int64_t origin=103501,cut=105501;
            CHECK(region[0].size()>=24+2*5000);
            CHECK(std::equal(prior[1].begin(),prior[1].begin()+24,region[1].begin()));
            check_handoff(prior,region,create,hz,false,origin,cut,true);
            for (bool late:{false,true}) {
                check_handoff(prior,region,create,hz,late,origin,cut);
                check_handoff(live,region,create,hz,late,origin,cut);
            }
            return;
        }
        Group active,isolated;
        CHECK(replace_group(active,whole,create));
        CHECK(replace_group(isolated,region,create));
        auto origin=[](const Bytes& bytes) {
            uint64_t frame=0;
            for (int i=7;i>=0;--i) frame=frame*256+bytes[16+i];
            return frame;
        };
        for (size_t v=0;v<whole.size();++v) {
            CHECK(origin(region[v])>=origin(whole[v]));
            const auto offset=origin(region[v])-origin(whole[v]);
            CHECK(region[v].size()<=whole[v].size());
            CHECK(offset<=(whole[v].size()-region[v].size())/2);
            CHECK(std::equal(region[v].begin()+24,region[v].end(),whole[v].begin()+24+2*offset));
        }
        check_group(active,region);
        check_group(isolated,region);
        check_group(active,whole);
        check_group(active,region);
        std::cout<<"PASS CLAP seek, isolated region, rewind, repeat "
                 <<origin(region[0])<<" + "<<(region[0].size()-24)/2<<" frames\n";
        return;
    }
    if (recall) {
        Group active;
        std::vector<Bytes> whole{read("whole-lead"),read("whole-lower")};
        std::vector<Bytes> region{read("region-lead"),read("region-lower")};
        std::vector<Bytes> restored{read("restored-lead"),read("restored-lower")};
        CHECK(whole==restored);
        for (size_t v=0;v<whole.size();++v) {
            CHECK(whole[v].size()==24+231480*2 && region[v].size()==24+9600*2);
            CHECK(std::equal(region[v].begin()+24,region[v].end(),whole[v].begin()+24+14000*2));
        }
        CHECK(replace_group(active,whole,create));
        check_group(active,whole);
        // Seek directly on the existing instances before replacing with the slice.
        check_group(active,region);
        CHECK(replace_group(active,region,create));
        check_group(active,region);
        auto bad=restored;
        bad[1].pop_back();
        CHECK(!replace_group(active,bad,create));
        check_group(active,region);
        CHECK(replace_group(active,restored,create));
        check_group(active,restored);
        std::cout<<"PASS CLAP hybrid group, seek, isolated slice, failed and successful recovery\n";
        return;
    }
    std::vector<Bytes> before{read("old-lead"),read("old-lower")};
    std::vector<Bytes> after{read("new-lead"),read("new-lower")};
    CHECK(before[0]!=after[0] && before[1]!=after[1]);
    Group active;
    CHECK(replace_group(active,before,create));
    check_group(active,before);
    if (fade) {
        Group candidate;
        CHECK(replace_group(candidate,after,create));
        check_fade(active,candidate,before,after,dir);
        check_fade_rate(active,candidate,before,after,48000);
        for (int hz:{44100,96000}) {
            Group a,b;
            CHECK(replace_group(a,before,create,hz));
            CHECK(replace_group(b,after,create,hz));
            ostf_example::GroupFade mismatch{active,b,87001,480};
            CHECK(!mismatch.render(87001,257));
            check_fade_rate(a,b,before,after,hz);
        }
        CHECK(!replace_group(active,before,create,0));
        for (int hz:{44100,48000,96000}) for (bool late:{false,true})
            check_handoff(before,after,create,hz,late);
        for (int hz:{44100,48000,96000}) {
            check_sequence(before,after,create,hz);
            check_sequence(before,after,create,hz,true);
            check_repeat(before,after,create,hz);
            check_single_voice(before,after,create,hz);
        }
        return;
    }
    auto bad=after;
    bad[1].pop_back(); // First instance is ready before the second fails state.load.
    CHECK(!replace_group(active,bad,create));
    check_group(active,before);
    bad=after;
    bad[1][16]^=1;
    CHECK(!replace_group(active,bad,create));
    check_group(active,before);
    CHECK(replace_group(active,after,create));
    check_group(active,after);
    std::cout<<"PASS two CLAP instances: initial, truncated second, shifted second, replacement\n";
}

int main(int argc,char **argv) {
    const bool transition_reports=argc==7 && !std::strcmp(argv[2],"--report-transition");
    const bool bus_reports=argc==7 && !std::strcmp(argv[2],"--report-bus");
    const bool gain_transition=argc==7 && !std::strcmp(argv[2],"--gain-transition");
    const bool gain_bus=gain_transition || (argc==7 && !std::strcmp(argv[2],"--gain-bus"));
    const bool reports=gain_bus || bus_reports || transition_reports || (argc==7 && !std::strcmp(argv[2],"--report-singer"));
    CHECK(reports || argc==4 || argc==5 || (argc==6 && !std::strcmp(argv[5],"edits")));
    Job job;
    if (argc==6) job.max_snapshot=5;
    auto lib=LoadLibraryA(argv[1]);
    CHECK(lib);
    auto entry=reinterpret_cast<const clap_plugin_entry_t *>(GetProcAddress(lib,"clap_entry"));
    CHECK(entry && entry->init(argv[1]));
    auto factory=static_cast<const clap_plugin_factory_t *>(entry->get_factory(CLAP_PLUGIN_FACTORY_ID));
    CHECK(factory && factory->get_plugin_count(factory)==1);
    auto noop=[](const clap_host_t *){};
    clap_host_t host{CLAP_VERSION,!reports && argc>=5 ? &job : nullptr,"OSTF offline probe","OSTF","https://example.org","1",
        [](const clap_host_t *h,const char *id)->const void *{
            return h->host_data && !std::strcmp(id,OSTF_CLAP_RENDER_V1) ? &service : nullptr;
        },noop,noop,noop};
    auto create=[&](){
        auto p=factory->create_plugin(factory,&host,factory->get_plugin_descriptor(factory,0)->id);
        CHECK(p && p->init(p));
        return p;
    };
    if (reports) {
        // DIR contains numbered initial packets plus the replacement singer.
        CHECK(std::strlen(argv[4])==1 && (argv[4][0]=='2' || argv[4][0]=='3'));
        const unsigned count=argv[4][0]-'0';
        auto packet=[&](std::string name) {
            std::ifstream f(std::string(argv[3])+"/"+name+".pcm",std::ios::binary|std::ios::ate);
            CHECK(f && f.tellg()>=26 && f.tellg()<=5760024);
            Bytes bytes(static_cast<size_t>(f.tellg()));
            f.seekg(0);
            CHECK(f.read(reinterpret_cast<char*>(bytes.data()),bytes.size()));
            return bytes;
        };
        std::vector<Bytes> initial;
        for (unsigned i=0;i<count;++i) initial.push_back(packet(std::to_string(i)));
        auto make=[&]{return factory->create_plugin(factory,&host,factory->get_plugin_descriptor(factory,0)->id);};
        if (gain_bus) {
            const auto incoming=gain_transition ? packet("replacement") : Bytes{};
            const auto* replacement=gain_transition ? &incoming : nullptr;
            if (count==2) render_bus<2>(initial,make,argv[3],argv[5],argv[6],replacement);
            else render_bus<3>(initial,make,argv[3],argv[5],argv[6],replacement);
            entry->deinit();
            FreeLibrary(lib);
            return 0;
        }
        CHECK(std::strlen(argv[5])==1 && argv[5][0]>='0' && argv[5][0]<argv[4][0]);
        CHECK(std::strlen(argv[6])==32 && std::strspn(argv[6],"0123456789abcdef")==32);
        const unsigned slot=argv[5][0]-'0';
        const auto singer=packet("replacement");
        if (bus_reports) {
            for (int hz:{44100,48000,96000}) {
                if (count==2) check_mix_report<2>(initial,singer,make,hz,slot,argv[6]);
                else check_mix_report<3>(initial,singer,make,hz,slot,argv[6]);
            }
        } else for (int hz:{44100,48000,96000}) for (int fault:{1,2,3}) {
            for (bool outgoing:{false,true}) {
                if (outgoing && !transition_reports) continue;
                if (count==2) check_singer_recovery<2>(initial,singer,make,hz,false,fault,slot,argv[6],outgoing);
                else check_singer_recovery<3>(initial,singer,make,hz,false,fault,slot,argv[6],outgoing);
            }
        }
        entry->deinit();
        FreeLibrary(lib);
        return 0;
    }
    const bool recall=argc==4 && !std::strcmp(argv[2],"--recall");
    const bool fade=argc==4 && !std::strcmp(argv[2],"--fade");
    const bool seek_group=argc==4 && !std::strcmp(argv[2],"--seek");
    const bool trio=argc==4 && !std::strcmp(argv[2],"--trio-seek-rate");
    const bool compare_float=argc==4 && !std::strcmp(argv[2],"--compare-f32");
    const bool rate_seek=compare_float || trio || (argc==4 && !std::strcmp(argv[2],"--seek-rate"));
    const bool recall_rate=argc==4 && !std::strcmp(argv[2],"--recall-rate");
    const bool trio_handoff=argc==4 && !std::strcmp(argv[2],"--trio-handoff");
    const bool trio_sequence=argc==4 && !std::strcmp(argv[2],"--trio-sequence");
    const bool stored_recovery=argc==4 && !std::strcmp(argv[2],"--trio-stored-recovery");
    if (stored_recovery || trio_sequence || trio_handoff || recall || fade || recall_rate || rate_seek || seek_group || (argc==4 && !std::strcmp(argv[2],"--group"))) {
        exercise_group(argv[3],[&](){
            return factory->create_plugin(factory,&host,factory->get_plugin_descriptor(factory,0)->id);
        },recall,fade,seek_group,rate_seek,recall_rate,trio,trio_handoff,trio_sequence,stored_recovery,compare_float);
        entry->deinit();
        FreeLibrary(lib);
        return 0;
    }
    auto p=create();
    auto state=static_cast<const clap_plugin_state_t *>(p->get_extension(p,CLAP_EXT_STATE));
    CHECK(state);
    Bytes bytes;
    if (argc==6) bytes=edits(p,state,job,argv[2],argv[4]);
    else if (argc==5) bytes=exercise(p,state,job,argv[2],argv[4]);
    else {
        const auto *api=static_cast<const ostf_plugin_render_t *>(p->get_extension(p,OSTF_CLAP_RENDER_V1));
        ostf_voice_request_t r{1,12000,240480,"voice.lead","alto"};
        if (api) CHECK(!api->request(p,&r));
        std::ifstream file(argv[2],std::ios::binary);
        bytes.assign(std::istreambuf_iterator<char>(file),{});
        CHECK(bytes.size()>24 && load(p,state,bytes));
    }
    for (int k: {0,8,15,23,-1,-2}) {
        auto bad=bytes;
        if (k==-1) bad.pop_back();
        else if (k==-2) bad.push_back(0);
        else bad[k]^=128;
        CHECK(!load(p,state,bad) && save(p,state)==bytes);
    }
    auto saved=save(p,state);
    p->destroy(p);
    p=create();
    state=static_cast<const clap_plugin_state_t *>(p->get_extension(p,CLAP_EXT_STATE));
    CHECK(state && load(p,state,saved) && save(p,state)==bytes);
    std::ofstream result(argv[3],std::ios::binary);
    for (int rate:{48000,44100,96000}) {
        CHECK(p->activate(p,rate,1,1024));
        CHECK(!load(p,state,bytes));
        CHECK(p->start_processing(p));
        float samples[1024], *channel=samples;
        clap_audio_buffer_t bus{};
        bus.channel_count=1; bus.data32=&channel;
        clap_process_t block{};
        block.steady_time=-1; block.audio_outputs=&bus; block.audio_outputs_count=1;
        auto seek=clock_at(rate/2,rate);
        seek.header.time=17;
        clap_input_events_t events{&seek,
            [](const clap_input_events_t *)->uint32_t {return 1;},
            [](const clap_input_events_t *e,uint32_t)->const clap_event_header_t * {
                return &static_cast<const clap_event_transport_t *>(e->ctx)->header;
            }};
        auto run=[&](int64_t start,uint32_t n,int mode) {
            auto t=clock_at(start,rate);
            if(mode==1) t.flags=CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
            block.transport=mode==2 ? nullptr : &t;
            block.in_events=mode==3 ? &events : nullptr;
            block.frames_count=n;
            std::fill_n(samples,n,42.f);
            CHECK(p->process(p,&block)==CLAP_PROCESS_CONTINUE);
            result.write(reinterpret_cast<char *>(samples),4*n);
        };
        int64_t cursor=0;
        for (int i=0;cursor<6*rate;++i) {
            const int sizes[]={1,127,256,511,1024};
            auto n=std::min<int64_t>(sizes[i%5],6*rate-cursor);
            run(cursor,uint32_t(n),0);
            cursor+=n;
        }
        for(int mode:{0,1,2,3}) run(rate*2,257,mode);
        p->stop_processing(p);
        p->deactivate(p);
    }
    CHECK(result.good());
    p->destroy(p);
    entry->deinit();
    FreeLibrary(lib);
}
