// Host-side event routing. The plug-in sees only MIDI on CLAP port zero.
#include "track_merge.h"

static bool track_events(Queue &q,unsigned n,unsigned packet) {
    synth_event events[16][3]{};
    track_input routes[16];
    const unsigned phase=packet%32;
    for (unsigned t=0;t<16;++t) {
        auto &track=routes[t];
        track={15-t,events[t],0};
        auto add=[&](unsigned frame,uint8_t op,unsigned a,unsigned b) {
            events[t][track.count++]={frame,op,uint8_t(a),uint8_t(b),0};
        };
        // All input messages are on channel zero. CC66 catches the first key
        // only. CC64 holds the second key until this track stops.
        if (phase==0) {
            add(0,192,(t+packet/32)%4,0);
            add(0,176,10,8*t);
            add((15-t)%n,144,60,96);
        } else if (phase==1) add(std::min(128u,n-1),176,66,127);
        else if (phase==2) add(n-1,128,60,0);
        else if (phase==3) {
            add(0,176,64,127);
            add(n/2,144,72,80);
        } else if (phase==4) add(n-1,128,72,0);
        else if (phase==6+t) {
            const unsigned at=std::min(128u,n-1);
            add(at,176,64,0);
            add(at,176,66,0);
            add(at,176,123,0);
        }
    }
    track_block merged;
    if (merge_tracks(&merged,n,routes,16)!=SYN_OK) return false;
    q.items.clear();
    for (unsigned i=0;i<merged.count;++i) {
        const auto &e=merged.events[i];
        q.add(e.frame,e.status,e.a,e.b);
    }
    return true;
}

// Independent direct-channel reference. No merge, pedals, CC123 or slicing.
static void track_reference(Queue &q,unsigned n,unsigned packet) {
    q.items.clear();
    const unsigned phase=packet%32;
    if (phase==0) {
        // Frame zero includes setup and possibly key events in track order.
        for (int c=15;c>=0;--c) {
            q.add(0,192+c,(15-c+packet/32)%4);
            q.add(0,176+c,10,8*(15-c));
            if (unsigned(c)%n==0) q.add(0,144+c,60,96);
        }
        for (unsigned at=1;at<std::min(n,16u);++at)
            for (int c=15;c>=0;--c)
                if (unsigned(c)%n==at) q.add(at,144+c,60,96);
    } else if (phase==3) {
        for (int c=15;c>=0;--c) q.add(n/2,144+c,72,80);
    } else if (phase>=6 && phase<=21) {
        const unsigned channel=21-phase;
        q.add(std::min(128u,n-1),128+channel,60);
        q.add(std::min(128u,n-1),128+channel,72);
    }
}

// Main-thread state I/O with processing stopped. Fail closed on stale fixtures.
static bool load_route(const clap_plugin_t *p,const char *file) {
    auto state=static_cast<const clap_plugin_state_t*>(p->get_extension(p,CLAP_EXT_STATE));
    std::ifstream input(file,std::ios::binary);
    if (!state || !input) return false;
    clap_istream_t in{&input,[](const clap_istream_t *s,void *dst,uint64_t n)->int64_t {
        auto &stream=*static_cast<std::ifstream*>(s->ctx);
        stream.read(static_cast<char*>(dst),std::streamsize(n));
        return stream.bad() ? -1 : stream.gcount();
    }};
    if (!state->load(p,&in)) return false;
    input.clear();
    input.seekg(0);
    clap_ostream_t out{&input,[](const clap_ostream_t *s,const void *src,uint64_t n)->int64_t {
        auto &stream=*static_cast<std::ifstream*>(s->ctx);
        for (uint64_t i=0;i<n;++i)
            if (stream.get()!=static_cast<const unsigned char*>(src)[i]) return -1;
        return int64_t(n);
    }};
    return state->save(p,&out) && input.peek()==EOF && !input.bad();
}

// Check effective parameter values after reset accepts the pending setup.
// The old map is indexed by track, independent of destination channel order.
using RouteValues=std::array<double,96>;
static bool read_route(const clap_plugin_t *p,unsigned shift,RouteValues &values) {
    auto params=static_cast<const clap_plugin_params_t*>(p->get_extension(p,CLAP_EXT_PARAMS));
    if (!params || params->count(p)!=96) return false;
    for (unsigned t=0;t<16;++t) for (unsigned field=0;field<6;++field) {
        const unsigned key=0x1000+8*((t+shift)%16)+field;
        if (!params->get_value(p,key,&values[t*6+field])) return false;
    }
    return true;
}

// Same track order on both passes. The first packet of each pass is silent.
// Hold the last retrigger across the stop, including both pedals and pitch bend.
static void route_events(Queue &q,unsigned n,unsigned i,unsigned shift) {
    q.items.clear();
    for (unsigned t=0;t<16;++t) {
        const unsigned c=(t+shift)%16;
        switch (i%32) {
        case 1: q.add(0,144+c,48+t,90+t); break;
        case 3: q.add(n/2,128+c,48+t); break;
        case 10: q.add(0,144+c,60,96); break;
        case 11: q.add(n-1,176+c,66,127); break;
        case 12: q.add(0,128+c,60); break;
        case 13: q.add(n/2,176+c,64,127); break;
        case 14: q.add(0,144+c,72,88); break;
        case 15: q.add(n-1,128+c,72); break;
        case 16: q.add(0,224+c,0,80); break;
        case 18:
            if (i<480) {
                q.add(0,176+c,66,0);
                q.add(0,176+c,64,0);
                q.add(0,224+c,0,64);
            }
            break;
        }
    }
}

// Host-side CLAP parameters only. Keep all allocation and state I/O outside playback.
static void route_params(Automation &batch,const RouteValues &values,unsigned shift) {
    for (unsigned t=0;t<16;++t) for (unsigned field=0;field<6;++field)
        batch.param(0,0x1000+8*((t+shift)%16)+field,values[6*t+field]);
    batch.prepare();
}

static RouteValues automation_targets(unsigned generation) {
    RouteValues values{};
    for (unsigned t=0;t<16;++t) {
        const unsigned row[]={(t+generation)%4,60+t+generation,127-8*t-generation,
                              70+t+generation,90-t+generation,40+t+generation};
        for (unsigned field=0;field<6;++field) values[6*t+field]=row[field];
    }
    return values;
}

static void reference_changes(Queue &q,unsigned frame,unsigned generation) {
    const auto values=automation_targets(generation);
    constexpr int controllers[]={7,10,11,74,72};
    for (unsigned c=0;c<16;++c) {
        q.add(frame,192+c,int(values[6*c]));
        for (unsigned j=0;j<5;++j)
            q.add(frame,176+c,controllers[j],int(values[6*c+j+1]));
    }
}

static bool save_route(const clap_plugin_t *p,const char *file) {
    auto state=static_cast<const clap_plugin_state_t*>(p->get_extension(p,CLAP_EXT_STATE));
    std::ofstream output(file,std::ios::binary);
    if (!state || !output) return false;
    clap_ostream_t out{&output,[](const clap_ostream_t *s,const void *src,uint64_t n)->int64_t {
        auto &stream=*static_cast<std::ofstream*>(s->ctx);
        stream.write(static_cast<const char*>(src),std::streamsize(n));
        return stream ? int64_t(n) : -1;
    }};
    const bool saved=state->save(p,&out);
    output.close();
    return saved && output.good();
}

// Probe 1 records have a fixed size. Defer all loop file writes until
// after the final MMCSS revert, retaining both sides of every transition.
struct RouteRecord {
    std::array<char,132> bytes{};
    size_t used=0;
    bool capture(const clap_plugin_t *p) {
        auto state=static_cast<const clap_plugin_state_t*>(p->get_extension(p,CLAP_EXT_STATE));
        clap_ostream_t out{this,[](const clap_ostream_t *s,const void *src,uint64_t n)->int64_t {
            auto &record=*static_cast<RouteRecord*>(s->ctx);
            if (n>record.bytes.size()-record.used) return -1;
            std::memcpy(record.bytes.data()+record.used,src,size_t(n));
            record.used+=size_t(n);
            return int64_t(n);
        }};
        return state && state->save(p,&out) && used==bytes.size();
    }
    bool write(std::ostream &out) const {
        return used==bytes.size() && bool(out.write(bytes.data(),std::streamsize(used)));
    }
    bool file(const char *name) const {
        std::ofstream out(name,std::ios::binary);
        if (!write(out)) return false;
        out.close();
        return out.good();
    }
};
struct RoutePair { RouteRecord before,after; };

// Audio processing is stopped. Read every source before writing any destination.
enum class RouteFault { none, partial, rollback };
enum class RouteResult { moved, recovered, failed };

static RouteResult move_route(const clap_plugin_t *p,RouteValues &captured,RouteFault fault,unsigned source,RoutePair *records) {
    const unsigned destination=(source+5)%16;
    auto params=static_cast<const clap_plugin_params_t*>(p->get_extension(p,CLAP_EXT_PARAMS));
    if (!params || !read_route(p,source,captured) || captured!=automation_targets(2) ||
        !(records ? records->before.capture(p) : save_route(p,"captured.bin"))) return RouteResult::failed;
    Automation batch,restore;
    route_params(batch,captured,destination);
    route_params(restore,captured,source);
    if (fault!=RouteFault::none) batch.ordered.resize(48);
    params->flush(p,&batch.in,&batch.out);
    RouteValues checked{};
    const bool matched=read_route(p,destination,checked) && checked==captured;
    if (matched && (records ? records->after.capture(p) : save_route(p,"moved.bin"))) return RouteResult::moved;

    // Verify that the fault actually changed the source before testing rollback.
    const bool partial=!matched && read_route(p,source,checked) && checked!=captured;
    if (fault==RouteFault::rollback) restore.ordered.resize(1);
    params->flush(p,&restore.in,&restore.out);
    if (!read_route(p,source,checked) || checked!=captured) {
        std::cerr<<"rollback mismatch before WASAPI restart\n";
        return RouteResult::failed;
    }
    if ((fault!=RouteFault::none && !partial) || !(records ? records->after.capture(p) : save_route(p,"recovered.bin")))
        return RouteResult::failed;
    return RouteResult::recovered;
}
