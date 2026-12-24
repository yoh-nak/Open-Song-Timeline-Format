// Host-only isolation probe. Each worker owns one activated CLAP instance.
// The host thread handles state and lifetime, never processing a running peer.
#pragma once
#include <atomic>
#include <thread>

struct ParallelPeer {
    const clap_plugin_t *api=nullptr;
    bool active=false;
    std::atomic<bool> done{false};
    std::atomic<unsigned> cycles{0};
    std::thread thread;
    bool valid=false;
    Queue events;
    RouteRecord initial;
    std::array<float,32*128*2> reference{};

    ~ParallelPeer() {
        stop();
        if (active) api->deactivate(api);
        if (api) api->destroy(api);
    }

    void stop() {
        done.store(true);
        if (thread.joinable()) thread.join();
    }

    bool render(bool baseline) {
        api->reset(api);
        float left[128]{},right[128]{};
        float *planes[]={left,right};
        clap_audio_buffer_t bus{planes,nullptr,2,0,0};
        clap_process_t block{};
        block.steady_time=-1;
        block.frames_count=128;
        block.audio_outputs=&bus;
        block.audio_outputs_count=1;
        block.in_events=&events.api;
        bool signal=false;
        for (unsigned i=0;i<32;++i) {
            route_events(events,128,i,0);
            bus.constant_mask=0;
            if (api->process(api,&block)!=CLAP_PROCESS_CONTINUE) return false;
            for (unsigned j=0;j<128;++j) for (unsigned c=0;c<2;++c) {
                const float x=planes[c][j];
                if (!std::isfinite(x)) return false;
                signal=signal || x!=0;
                auto &expected=reference[2*(128*i+j)+c];
                if (baseline) expected=x;
                else if (expected!=x) return false;
            }
        }
        return signal;
    }

    bool prepare(const clap_plugin_factory_t *factory,const clap_host_t *host,const char *id,
                 const char *file) {
        events.items.reserve(48);
        api=factory->create_plugin(factory,host,id);
        if (!api || !api->init(api) || !load_route(api,file) || !initial.capture(api)) return false;
        active=api->activate(api,48000,1,128);
        if (!active || !api->start_processing(api)) return false;
        const bool ok=render(true);
        api->stop_processing(api);
        return ok;
    }

    void start() {
        thread=std::thread([this] {
            if (!api->start_processing(api)) return;
            valid=true;
            while (!done.load()) {
                if (!render(false)) { valid=false; break; }
                cycles.fetch_add(1);
            }
            api->stop_processing(api);
        });
    }

    bool verify() {
        stop();
        RouteRecord finalState;
        return valid && finalState.capture(api) && finalState.bytes==initial.bytes;
    }
};
