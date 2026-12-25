// SPDX-License-Identifier: MIT
// Experimental offline playback instrument. One rendered OSTF stem per instance.
#include "offline_render.h"
#include <algorithm>
#include <cmath>
#include <cstring>
#include <new>
#include <vector>

namespace {
constexpr uint32_t rate = 48000, limit = 60 * rate;
constexpr char magic[] = "OSTFPCM1";
const char *features[] = {CLAP_PLUGIN_FEATURE_INSTRUMENT, CLAP_PLUGIN_FEATURE_MONO, nullptr};
const clap_plugin_descriptor_t descriptor = {
    CLAP_VERSION, "org.ostf.example.singing-pcm", "OSTF Singing PCM", "OSTF examples",
    "", "", "", "0.2.0", "Offline vocal stem and optional render requests", features
};
struct Voice {
    clap_plugin_t plugin{};
    std::vector<uint8_t> pcm;
    int64_t start = 0;
    double host_rate = rate;
    const clap_host_t *host = nullptr;
    const ostf_host_render_t *service = nullptr;
    uint64_t serial=0, pending=0, expected_start=0;
    uint32_t expected_count=0;
    bool submitting=false;
    bool active = false;
};
Voice &voice(const clap_plugin_t *p) { return *static_cast<Voice *>(p->plugin_data); }

uint64_t get(const uint8_t *p, unsigned n) {
    uint64_t x = 0;
    while (n) x = 256*x + p[--n];
    return x;
}
void put(uint8_t *p, uint64_t x, unsigned n) {
    for (unsigned i=0; i<n; ++i, x >>= 8) p[i] = uint8_t(x);
}
template<class F> bool transfer(size_t size, F op) {
    for (size_t pos=0; pos<size;) {
        auto done = op(pos, size-pos);
        if (done <= 0 || uint64_t(done) > size-pos) return false;
        pos += size_t(done);
    }
    return true;
}
bool CLAP_ABI save(const clap_plugin_t *p, const clap_ostream_t *s) {
    const auto &v = voice(p);
    uint8_t h[24]{};
    std::memcpy(h, magic, 8);
    put(h+8, rate, 4);
    put(h+12, v.pcm.size()/2, 4);
    put(h+16, v.start, 8);
    auto write = [s](const uint8_t *data, size_t n) {
        return transfer(n, [&](size_t i,size_t len){ return s->write(s,data+i,len); });
    };
    return write(h,sizeof h) && write(v.pcm.data(),v.pcm.size());
}
bool CLAP_ABI load(const clap_plugin_t *p, const clap_istream_t *s) {
    auto &v = voice(p);
    if (v.active || v.submitting) return false;
    uint8_t h[24], extra;
    auto read = [s](uint8_t *data, size_t n) {
        return transfer(n, [&](size_t i,size_t len){ return s->read(s,data+i,len); });
    };
    if (!read(h,sizeof h) || std::memcmp(h,magic,8) || get(h+8,4)!=rate) return false;
    const auto count = get(h+12,4), start = get(h+16,8);
    if (count>limit || start>uint64_t(INT32_MAX)*rate-count) return false;
    try {
        std::vector<uint8_t> next(2*count);
        if (!read(next.data(),next.size()) || s->read(s,&extra,1)!=0) return false;
        v.pcm.swap(next);
        v.start = int64_t(start);
        v.pending=0;
        return true;
    } catch (...) { return false; }
}
uint64_t CLAP_ABI request(const clap_plugin_t *p, const ostf_voice_request_t *r) {
    auto &v=voice(p);
    if (!v.service || !v.service->enqueue || !r || !r->snapshot || !r->voice_id ||
        !*r->voice_id || !r->route || !*r->route || !r->frame_count ||
        r->frame_count>limit || r->start_frame>uint64_t(INT32_MAX)*rate-r->frame_count ||
        v.serial==UINT64_MAX || v.submitting) return 0;
    const auto ticket=++v.serial;
    const auto start=r->start_frame;
    const auto count=r->frame_count;
    v.submitting=true;
    const bool accepted=v.service->enqueue(v.host,ticket,r);
    v.submitting=false;
    if (!accepted) return 0;
    v.pending=ticket;
    v.expected_start=start;
    v.expected_count=count;
    return ticket;
}
bool CLAP_ABI complete(const clap_plugin_t *p,uint64_t ticket,const uint8_t *data,uint32_t size) {
    auto &v=voice(p);
    if (!ticket || ticket!=v.pending || v.active || v.submitting || !data ||
        size!=24+2*v.expected_count || std::memcmp(data,magic,8) || get(data+8,4)!=rate ||
        get(data+12,4)!=v.expected_count || get(data+16,8)!=v.expected_start) return false;
    try {
        std::vector<uint8_t> next(data+24,data+size);
        v.pcm.swap(next);
        v.start=int64_t(v.expected_start);
        v.pending=0;
    } catch (...) { return false; }
    return true;
}
bool CLAP_ABI cancel(const clap_plugin_t *p,uint64_t ticket) {
    auto &v=voice(p);
    if (!ticket || ticket!=v.pending || v.submitting) return false;
    v.pending=0;
    return true;
}
const ostf_plugin_render_t renderer={request,complete,cancel};
const clap_plugin_state_t state = {save,load};
const clap_plugin_audio_ports_t ports = {
    [](const clap_plugin_t *,bool input)->uint32_t { return input ? 0 : 1; },
    [](const clap_plugin_t *,uint32_t index,bool input,clap_audio_port_info_t *info) {
        if (input || index) return false;
        *info = {};
        info->id = 0;
        std::strcpy(info->name,"Voice");
        info->flags = CLAP_AUDIO_PORT_IS_MAIN;
        info->channel_count = 1;
        info->port_type = CLAP_PORT_MONO;
        info->in_place_pair = CLAP_INVALID_ID;
        return true;
    }
};
clap_process_status CLAP_ABI process(const clap_plugin_t *p,const clap_process_t *block) {
    if (block->audio_outputs_count!=1) return CLAP_PROCESS_ERROR;
    auto &bus = block->audio_outputs[0];
    if (!bus.data32 || bus.channel_count!=1 || !bus.data32[0]) return CLAP_PROCESS_ERROR;
    const auto &v = voice(p);
    auto *out = bus.data32[0];
    bus.constant_mask = 0;
    uint32_t offset = 0;
    auto *clock = block->transport;
    auto segment = [&](uint32_t end) {
        const auto flags = CLAP_TRANSPORT_IS_PLAYING | CLAP_TRANSPORT_HAS_SECONDS_TIMELINE;
        if (!clock || (clock->flags & flags)!=flags) {
            std::fill(out+offset,out+end,0.f);
            offset=end;
            return;
        }
        // CLAP seconds are signed fixed point. Round once per transport segment.
        const double first = std::round(double(clock->song_pos_seconds)*v.host_rate/CLAP_SECTIME_FACTOR);
        const auto base = offset;
        auto sample = [&](size_t i) {
            if (i>=v.pcm.size()/2) return 0;
            const auto *b=v.pcm.data()+2*i;
            const int x=int(b[0])+256*int(b[1]);
            return x>=32768 ? x-65536 : x;
        };
        // Preserve fractional phase at late seeks. At these rates both the
        // fixed-point remainder product and reduced frame ticks fit int64.
        if (v.host_rate==44100 || v.host_rate==48000 || v.host_rate==96000) {
            const auto hz=int64_t(v.host_rate);
            const int64_t unit=CLAP_SECTIME_FACTOR, time=clock->song_pos_seconds;
            const auto partial=(time%unit)*hz;
            const auto frame=(time/unit)*hz+(partial+(partial<0?-unit/2:unit/2))/unit;
            constexpr int64_t step=rate/300;
            const auto denominator=hz/300;
            auto tick=frame*step-v.start*denominator;
            for (;offset<end;++offset,tick+=step) {
                if (tick<0 || tick>=int64_t(v.pcm.size()/2)*denominator) {
                    out[offset]=0.f;
                    continue;
                }
                const auto i=size_t(tick/denominator);
                const auto rem=tick%denominator;
                const auto value=sample(i)*(denominator-rem)+sample(i+1)*rem;
                out[offset]=float(double(value)/(32768.*denominator));
            }
            return;
        }
        for (;offset<end;++offset) {
            const double pos=(first+(offset-base))*rate/v.host_rate-v.start;
            if (pos<0 || pos>=v.pcm.size()/2) { out[offset]=0.f; continue; }
            const size_t i=size_t(pos);
            const double a=sample(i);
            out[offset]=float((a+(sample(i+1)-a)*(pos-i))/32768.);
        }
    };
    const auto *events=block->in_events;
    auto invalid_events=[&]() {
        // An invalid late event must not leave a partially rendered voice.
        std::fill_n(out,block->frames_count,0.f);
        return CLAP_PROCESS_ERROR;
    };
    if (events && (!events->size || !events->get)) return invalid_events();
    const uint32_t count=events ? events->size(events) : 0;
    for (uint32_t i=0;i<count;++i) {
        const auto *e=events->get(events,i);
        if (!e || e->size<sizeof(clap_event_header_t)) return invalid_events();
        if (e->space_id!=CLAP_CORE_EVENT_SPACE_ID || e->type!=CLAP_EVENT_TRANSPORT) continue;
        if (e->size<sizeof(clap_event_transport_t) || e->time<offset || e->time>=block->frames_count)
            return invalid_events();
        segment(e->time);
        clock=reinterpret_cast<const clap_event_transport_t *>(e);
    }
    segment(block->frames_count);
    return CLAP_PROCESS_CONTINUE;
}
const clap_plugin_factory_t factory = {
    [](const clap_plugin_factory_t *)->uint32_t { return 1; },
    [](const clap_plugin_factory_t *,uint32_t i){ return i ? nullptr : &descriptor; },
    [](const clap_plugin_factory_t *,const clap_host_t *host,const char *id)->const clap_plugin_t * {
        if (!clap_version_is_compatible(host->clap_version) || std::strcmp(id,descriptor.id)) return nullptr;
        auto *v = new(std::nothrow) Voice;
        if (!v) return nullptr;
        v->host=host;
        v->plugin = {&descriptor, v,
            [](const clap_plugin_t *p){
                auto &v=voice(p);
                v.service=static_cast<const ostf_host_render_t *>(v.host->get_extension(v.host,OSTF_CLAP_RENDER_V1));
                return true;
            },
            [](const clap_plugin_t *p){delete &voice(p);},
            [](const clap_plugin_t *p,double hz,uint32_t,uint32_t){
                if (!std::isfinite(hz) || hz<1000 || hz>1000000) return false;
                voice(p).host_rate=hz;
                voice(p).active=true;
                return true;
            },
            [](const clap_plugin_t *p){voice(p).active=false;},
            [](const clap_plugin_t *){return true;},
            [](const clap_plugin_t *){}, [](const clap_plugin_t *){}, process,
            [](const clap_plugin_t *,const char *id)->const void * {
                if (!std::strcmp(id,OSTF_CLAP_RENDER_V1)) return &renderer;
                if (!std::strcmp(id,CLAP_EXT_AUDIO_PORTS)) return &ports;
                if (!std::strcmp(id,CLAP_EXT_STATE)) return &state;
                return nullptr;
            },
            [](const clap_plugin_t *){}
        };
        return &v->plugin;
    }
};
}
extern "C" CLAP_EXPORT const clap_plugin_entry_t clap_entry = {
    CLAP_VERSION, [](const char *){return true;}, [](){},
    [](const char *id)->const void * {return std::strcmp(id,CLAP_PLUGIN_FACTORY_ID) ? nullptr : &factory;}
};
