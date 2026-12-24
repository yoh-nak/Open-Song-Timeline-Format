// Synchronous host mix. Each bus owns its buffers and input queue.
// Allocate before WASAPI starts. The three sources share one sample clock.
#pragma once
#include "clap_mix_controls.hpp"
#include "clap_pan.hpp"
struct MixBus {
    const clap_plugin_t *api=nullptr;
    bool active=false,running=false;
    Queue events;
    std::vector<float> samples;
    float *planes[2]{};
    clap_audio_buffer_t output{planes,nullptr,2,0,0};

    MixBus()=default;
    MixBus(const MixBus &)=delete;
    MixBus &operator=(const MixBus &)=delete;
    ~MixBus() {
        if (running) api->stop_processing(api);
        if (active) api->deactivate(api);
        if (api) api->destroy(api);
    }

    bool prepare(const clap_plugin_factory_t *factory,const clap_host_t *host,const char *id,
                 unsigned capacity,unsigned limit,bool setup) {
        events.items.reserve(48);
        samples.resize(2*capacity);
        planes[0]=samples.data();
        planes[1]=samples.data()+capacity;
        api=factory->create_plugin(factory,host,id);
        if (!api || !api->init(api) || (setup && !load_route(api,"setup.bin"))) return false;
        active=api->activate(api,48000,1,limit);
        if (!active) return false;
        running=api->start_processing(api);
        if (running) api->reset(api);
        return running;
    }

    clap_process_t packet(unsigned n,int64_t time) {
        clap_process_t block{};
        block.frames_count=n;
        block.steady_time=time;
        block.in_events=&events.api;
        output.constant_mask=0;
        block.audio_outputs=&output;
        block.audio_outputs_count=1;
        return block;
    }
};

static bool mix_packet(MixBus (&buses)[2],const clap_process_t &main,Queue &part,unsigned limit,
                       MixAutomation *controls,StereoPan *pan,HostMix *hostMix,unsigned &blocks,unsigned automationFrame) {
    for (auto &bus:buses) {
        auto call=bus.packet(main.frames_count,main.steady_time);
        if (process_slices(bus.api,call,bus.events,part,limit,nullptr,hostMix!=nullptr)!=CLAP_PROCESS_CONTINUE)
            return false;
    }
    if (hostMix) {
        unsigned index=unsigned(main.steady_time/480%8);
        controls->changes=controls->mutedFrames=pan->changes=blocks=0;
        for (unsigned at=0;at<main.frames_count;) {
            const unsigned n=mix_width(index++,main.frames_count-at,limit);
            const size_t start=size_t(automationFrame)+at;
            MixControl moves[std::size(mixControls)];
            PanEvent pans[std::size(panEvents)];
            const auto count=block_events_at(mixControls,start,n,moves);
            const auto pcount=block_events_at(panEvents,start,n,pans);
            auto **dst=main.audio_outputs[0].data32;
            const HostMix::Input in[]={{dst[0]+at,dst[1]+at},
                {buses[0].planes[0]+at,buses[0].planes[1]+at},
                {buses[1].planes[0]+at,buses[1].planes[1]+at}};
            if (!hostMix->process(n,in,dst[0]+at,dst[1]+at,moves,count,pans,pcount)) return false;
            controls->changes+=count;
            controls->mutedFrames+=hostMix->muted;
            pan->changes+=pcount;
            ++blocks;
            at+=n;
        }
        return true;
    }
    if (controls) {
        if (pan) pan->changes=0;
        controls->changes=controls->mutedFrames=0;
        for (unsigned j=0;j<main.frames_count;++j) {
            float gains[3];
            controls->tick(gains);
            if (pan) {
                pan->tick();
                auto **dst=main.audio_outputs[0].data32;
                float l=0,r=0;
                pan->lanes[0].add(dst[0][j],dst[1][j],gains[0],l,r);
                for (unsigned k=0;k<2;++k)
                    pan->lanes[k+1].add(buses[k].planes[0][j],buses[k].planes[1][j],gains[k+1],l,r);
                dst[0][j]=l;
                dst[1][j]=r;
                continue;
            }
            for (unsigned c=0;c<2;++c) {
                float &out=main.audio_outputs[0].data32[c][j];
                out=out*gains[0]+buses[0].planes[c][j]*gains[1]+buses[1].planes[c][j]*gains[2];
            }
        }
        return true;
    }
    for (unsigned c=0;c<2;++c) {
        float *dst=main.audio_outputs[0].data32[c];
        for (unsigned j=0;j<main.frames_count;++j)
            dst[j]=dst[j]*0.25f+buses[0].planes[c][j]*0.125f+buses[1].planes[c][j]*0.0625f;
    }
    return true;
}

// Separate, unsliced source passes with independent MIDI references for
// track merging and pedal holds. Preserve summation order for exact comparison.
template<class Rows>
static bool verify_mix(const clap_plugin_factory_t *factory,const clap_host_t *host,const char *id,
                       const Rows &rows,const std::vector<float> &captured,size_t written,bool controlled,unsigned fade,bool panning) {
    const bool measureMute=fade && !panning;
    std::vector<float> expected(written),immediate(measureMute ? written : 0);
    float hardControlMax=0,fadeControlMax=0;
    for (unsigned source=0;source<3;++source) {
        MixBus bus;
        if (!bus.prepare(factory,host,id,8192,8192,source==2)) return false;
        size_t pos=0;
        bool signal=false;
        for (unsigned i=0;i<rows.size();++i) {
            const unsigned n=rows[i].frames;
            if (source==0) track_reference(bus.events,n,i);
            else if (source==1) pedal_events(bus.events,n,i,true);
            else route_events(bus.events,n,i%32,0);
            auto call=bus.packet(n,int64_t(pos/2));
            if (bus.api->process(bus.api,&call)!=CLAP_PROCESS_CONTINUE) return false;
            if (pos+2*n>written) return false;
            for (unsigned j=0;j<n;++j) for (unsigned c=0;c<2;++c) {
                const float sample=bus.planes[c][j];
                signal=signal || sample!=0;
                const size_t controlTime=rows[i].automationFrame+j;
                const float gain=controlled ? reference_gain(source,controlTime,fade) : 1.f/float(4u<<source);
                if (measureMute) {
                    const size_t frame=pos/2;
                    const float hard=reference_gain(source,frame);
                    immediate[pos]+=sample*hard;
                    // x[n] * (g[n] - g[n-1]) isolates the gain-change term
                    // in the first difference of the weighted source.
                    if (frame) {
                        const float hardDelta=hard-reference_gain(source,frame-1);
                        const float fadeDelta=gain-reference_gain(source,frame-1,fade);
                        // Only the mute gate differs between the two envelopes.
                        if (hardDelta!=fadeDelta) {
                            hardControlMax=std::max(hardControlMax,std::abs(sample*hardDelta));
                            fadeControlMax=std::max(fadeControlMax,std::abs(sample*fadeDelta));
                        }
                    }
                }
                float routed=sample;
                if (panning) {
                    const float p=reference_pan(source,controlTime);
                    const float toward=c ? p : -p;
                    routed=sample*(1+std::min(toward,0.f))+bus.planes[1-c][j]*std::max(toward,0.f);
                }
                expected[pos++]+=routed*gain;
            }
        }
        if (!signal || pos!=written) return false;
    }
    for (size_t i=0;i<written;++i) if (captured[i]!=expected[i]) {
        std::cerr<<"mix mismatch frame "<<i/2<<" channel "<<i%2<<"\n";
        return false;
    }
    if (measureMute) {
        // Compare both channels of the same source renders over each transition.
        float hardMax=0,fadeMax=0;
        unsigned windows=0;
        for (size_t base=0;base<written/2;base+=15360) for (const auto &e:mixControls) {
            if (e.kind!=MixControl::mute || base+e.frame==0 || base+e.frame+fade>written/2) continue;
            ++windows;
            const size_t begin=2*(base+e.frame);
            for (size_t j=begin;j<begin+2*fade;++j) {
                hardMax=std::max(hardMax,std::abs(immediate[j]-immediate[j-2]));
                fadeMax=std::max(fadeMax,std::abs(captured[j]-captured[j-2]));
            }
        }
        std::cout<<"maximum mute gain-change term hard "<<hardControlMax
                 <<" faded "<<fadeControlMax<<"\n";
        std::cout<<windows<<" mute windows, maximum adjacent sample delta hard "<<hardMax
                 <<" faded "<<fadeMax<<"\n";
    }
    std::cout<<written/2<<" mixed stereo frames matched three separate renders\n";
    return true;
}
