// CLAP MIDI 1.0 instrument. No mutable module globals or audio-thread allocation.
#include <clap/clap.h>
#include "synth.h"
#include "clap_state.hpp"
#include <algorithm>
#include <cmath>
#include <cstring>
#include <new>

extern "C" ostf_synth *ostf_synth_create_clap(double, uint32_t);

extern "C" void ostf_synth_clap_setup(ostf_synth*,const uint8_t*);
extern "C" void ostf_synth_clap_read(const ostf_synth*,uint8_t*);

namespace {
constexpr const char *features[]={CLAP_PLUGIN_FEATURE_INSTRUMENT,CLAP_PLUGIN_FEATURE_SYNTHESIZER,
                                  CLAP_PLUGIN_FEATURE_STEREO,nullptr};
const clap_plugin_descriptor_t desc={CLAP_VERSION,"org.ostf.instrument.synth","OSTF Synth",
    "Open Song Timeline Format","https://github.com/yoh-nak/Open-Song-Timeline-Format",
    "","","0.28.0-rc.5","Four synthesis engines with MIDI 1.0 control",features};

struct Instance {
    clap_plugin_t api{};
    ostf_synth *s=nullptr;
    uint32_t limit=0;
    bool running=false;
    synth_event events[256]{};
    recall::Exchange state;
};
Instance &self(const clap_plugin_t *p) { return *static_cast<Instance*>(p->plugin_data); }

bool apply(Instance &i) {
    ostf_synth_clap_setup(i.s,i.state.current.data());
    recall::Setup check;
    ostf_synth_clap_read(i.s,check.data());
    if (check!=i.state.current) return false;
    i.state.completed.publish(check,i.state.applied);
    return true;
}

bool CLAP_ABI activate(const clap_plugin_t *p,double rate,uint32_t lo,uint32_t hi) {
    auto &i=self(p);
    if (i.s || !lo || lo>hi) return false;
    auto *s=ostf_synth_create_clap(rate,32);
    if (!s) return false;
    float wave[1024];
    for (int n=0;n<1024;n++) {
        double t=6.283185307179586*n/1024;
        wave[n]=static_cast<float>(0.7*std::sin(t)+0.3*std::sin(3*t));
    }
    if (ostf_synth_patch(s,0,1,SYN_FM,nullptr) || ostf_synth_patch(s,0,2,SYN_TABLE,wave) ||
        ostf_synth_patch(s,0,3,SYN_STRING,nullptr)) {
        ostf_synth_destroy(s);
        return false;
    }
    i.s=s;
    i.state.accept();
    if (!apply(i)) {
        ostf_synth_destroy(s);
        i.s=nullptr;
        return false;
    }
    i.limit=hi;
    return true;
}
void CLAP_ABI deactivate(const clap_plugin_t *p) {
    auto &i=self(p);
    ostf_synth_destroy(i.s);
    i.s=nullptr;
    i.running=false;
}
bool CLAP_ABI start(const clap_plugin_t *p) {
    auto &i=self(p);
    if (!i.s || i.running) return false;
    i.running=true;
    return true;
}
void CLAP_ABI stop(const clap_plugin_t *p) { self(p).running=false; }
void CLAP_ABI reset(const clap_plugin_t *p) {
    auto &i=self(p);
    if (i.s) {
        i.state.accept();
        apply(i);
    }
}

clap_process_status CLAP_ABI process(const clap_plugin_t *p,const clap_process_t *b) {
    auto &i=self(p);
    if (!b || !b->audio_outputs || b->audio_outputs_count!=1 || !b->frames_count ||
        b->frames_count>i.limit) return CLAP_PROCESS_ERROR;
    auto &out=b->audio_outputs[0];
    if (out.channel_count!=2 || !out.data32 || !out.data32[0] || !out.data32[1])
        return CLAP_PROCESS_ERROR;
    float *l=out.data32[0], *r=out.data32[1];
    const uint32_t n=b->frames_count;
    auto fail=[&]() {
        std::fill_n(l,n,0.f);
        std::fill_n(r,n,0.f);
        out.constant_mask=3;
        reset(p); // a discarded note-off must not leave a hanging voice
        return CLAP_PROCESS_ERROR;
    };
    if (!i.running || (i.state.accept() && !apply(i))) return fail();
    const auto *in=b->in_events;
    uint32_t count=0,prev=0;
    const uint32_t total=in ? in->size(in) : 0;
    if (total>4096) return fail();
    for (uint32_t k=0;k<total;k++) {
        const auto *h=in->get(in,k);
        if (!h || h->size<sizeof *h || h->time<prev || h->time>=n) return fail();
        prev=h->time;
        if (h->space_id!=CLAP_CORE_EVENT_SPACE_ID || h->type!=CLAP_EVENT_MIDI) continue;
        if (h->size<sizeof(clap_event_midi_t)) return fail();
        const auto &m=*reinterpret_cast<const clap_event_midi_t*>(h);
        if (m.port_index!=0) continue;
        const uint8_t status=m.data[0], a=m.data[1], op=status>>4;
        const uint8_t v=op==12 ? 0 : m.data[2];
        if (op!=8 && op!=9 && op!=11 && op!=12 && op!=14) continue;
        if (a>127 || v>127) return fail();
        // This wrapper has a single local bank. Ignore unrelated host controls.
        if (op==12 && a>3) continue;
        if (op==11 && a!=7 && a!=10 && a!=11 && a!=64 && a!=72 &&
            a!=74 && a!=120 && a!=123) continue;
        if (count==256) return fail();
        i.events[count++]={h->time,status,a,v,0};
    }
    out.constant_mask=0;
    uint32_t next=0;
    for (uint32_t at=0;at<n;) {
        const uint32_t size=std::min(4096u,n-at);
        uint32_t first=next;
        while (next<count && i.events[next].frame<at+size) i.events[next++].frame-=at;
        if (ostf_synth_process(i.s,l+at,r+at,size,i.events+first,next-first)) return fail();
        at+=size;
    }
    if (count) {
        recall::Setup updated;
        ostf_synth_clap_read(i.s,updated.data());
        if (updated!=i.state.current) {
            i.state.current=updated;
            i.state.completed.publish(updated,i.state.applied);
        }
    }
    return CLAP_PROCESS_CONTINUE;
}

const clap_plugin_audio_ports_t audio={
    [](const clap_plugin_t*,bool input)->uint32_t { return input ? 0 : 1; },
    [](const clap_plugin_t*,uint32_t index,bool input,clap_audio_port_info_t *info) {
        if (input || index || !info) return false;
        *info={0,"Stereo",CLAP_AUDIO_PORT_IS_MAIN,2,CLAP_PORT_STEREO,CLAP_INVALID_ID};
        return true;
    }
};
const clap_plugin_note_ports_t notes={
    [](const clap_plugin_t*,bool input)->uint32_t { return input ? 1 : 0; },
    [](const clap_plugin_t*,uint32_t index,bool input,clap_note_port_info_t *info) {
        if (!input || index || !info) return false;
        *info={0,CLAP_NOTE_DIALECT_MIDI,CLAP_NOTE_DIALECT_MIDI,"MIDI"};
        return true;
    }
};
const clap_plugin_state_t state={
    [](const clap_plugin_t *p,const clap_ostream_t *out){return recall::save(self(p).state,out);},
    [](const clap_plugin_t *p,const clap_istream_t *in){return recall::load(self(p).state,in);}
};
const void *CLAP_ABI extension(const clap_plugin_t*,const char *id) {
    if (!std::strcmp(id,CLAP_EXT_STATE)) return &state;
    if (!std::strcmp(id,CLAP_EXT_AUDIO_PORTS)) return &audio;
    if (!std::strcmp(id,CLAP_EXT_NOTE_PORTS)) return &notes;
    return nullptr;
}
const clap_plugin_factory_t factory={
    [](const clap_plugin_factory_t*)->uint32_t { return 1; },
    [](const clap_plugin_factory_t*,uint32_t index) { return index ? nullptr : &desc; },
    [](const clap_plugin_factory_t*,const clap_host_t *host,const char *id)->const clap_plugin_t* {
        if (!host || !clap_version_is_compatible(host->clap_version) || std::strcmp(id,desc.id))
            return nullptr;
        auto *i=new(std::nothrow) Instance;
        if (!i) return nullptr;
        i->api={&desc,i,[](const clap_plugin_t*){return true;},
            [](const clap_plugin_t *p){deactivate(p); delete &self(p);},
            activate,deactivate,start,stop,reset,process,extension,[](const clap_plugin_t*){}};
        return &i->api;
    }
};
}
extern "C" CLAP_EXPORT const clap_plugin_entry_t clap_entry={
    CLAP_VERSION,[](const char*){return true;},[](){},
    [](const char *id)->const void* {return !std::strcmp(id,CLAP_PLUGIN_FACTORY_ID) ? &factory : nullptr;}
};
