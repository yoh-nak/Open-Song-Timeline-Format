#pragma once
#include <clap/clap.h>
#include <algorithm>
#include <charconv>
#include <cmath>
#include <cstdio>
#include <cstring>
#include "synth.h"

// The field order follows the six-byte setup record. IDs do not depend on
// enumeration order, and leave two unused IDs per channel.
namespace controls {
constexpr unsigned fields=6, count=16*fields;
constexpr uint8_t cc[fields]={0,7,10,11,74,72};
constexpr unsigned initial[fields]={0,100,64,127,64,64};
constexpr const char *names[fields]={"Program","Volume","Pan","Expression","Brightness","Release"};
constexpr const char *programs[]={"Saw","FM","Wavetable","String"};
constexpr clap_id id(unsigned channel,unsigned field) { return 0x1000u+8*channel+field; }
inline bool valid(clap_id key) {
    return key>=id(0,0) && key<id(16,0) && key%8<fields;
}
inline unsigned index(clap_id key) { return ((key-0x1000u)/8)*fields+key%8; }
inline unsigned maximum(clap_id key) { return key%8 ? 127 : 3; }

inline bool CLAP_ABI info(const clap_plugin_t*,uint32_t n,clap_param_info_t *out) {
    if (!out || n>=count) return false;
    unsigned field=n%fields;
    *out={};
    out->id=id(n/fields,field);
    out->flags=CLAP_PARAM_IS_AUTOMATABLE|CLAP_PARAM_IS_STEPPED;
    if (!field) out->flags|=CLAP_PARAM_IS_ENUM;
    std::snprintf(out->name,sizeof out->name,"%s",names[field]);
    std::snprintf(out->module,sizeof out->module,"Channel %02u",n/fields+1);
    out->default_value=initial[field];
    out->max_value=maximum(out->id);
    return true;
}

inline bool CLAP_ABI format(const clap_plugin_t*,clap_id key,double v,char *text,uint32_t size) {
    if (!valid(key) || !text || !size || !(v>=0 && v<=maximum(key))) return false;
    int n=key%8 ? std::snprintf(text,size,"%u",unsigned(v))
                : std::snprintf(text,size,"%s",programs[unsigned(v)]);
    return n>=0 && unsigned(n)<size;
}
inline bool CLAP_ABI parse(const clap_plugin_t*,clap_id key,const char *text,double *value) {
    if (!valid(key) || !text || !value) return false;
    if (!(key%8)) for (unsigned i=0;i<4;i++)
        if (!std::strcmp(text,programs[i])) { *value=i; return true; }
    unsigned n=0;
    auto end=text+std::strlen(text);
    auto result=std::from_chars(text,end,n);
    if (result.ec!=std::errc{} || result.ptr!=end || n>maximum(key)) return false;
    *value=n;
    return true;
}

// Return false for invalid or unaddressed automation. No per-note parameters.
inline bool translate(const clap_event_header_t *h,synth_event &out) {
    if (h->size<sizeof(clap_event_param_value_t)) return false;
    const auto &e=*reinterpret_cast<const clap_event_param_value_t*>(h);
    if (!valid(e.param_id) || !std::isfinite(e.value) || e.note_id!=-1 ||
        e.port_index!=-1 || e.channel!=-1 || e.key!=-1) return false;
    unsigned field=e.param_id%8, channel=index(e.param_id)/fields;
    auto v=uint8_t(std::clamp(e.value,0.,double(maximum(e.param_id))));
    out={h->time,uint8_t((field ? 0xb0 : 0xc0)+channel),
         field ? cc[field] : v,uint8_t(field ? v : 0),0};
    return true;
}
inline clap_id mapped(const synth_event &e) {
    unsigned channel=e.status&15;
    if ((e.status>>4)==12) return id(channel,0);
    if ((e.status>>4)==11)
        for (unsigned j=1;j<fields;j++) if (e.a==cc[j]) return id(channel,j);
    return CLAP_INVALID_ID;
}
inline bool notify(const clap_output_events_t *out,const synth_event &e) {
    auto key=mapped(e);
    if (key==CLAP_INVALID_ID) return true;
    if (!out || !out->try_push) return false;
    clap_event_param_value_t value{};
    value.header={sizeof(value),e.frame,CLAP_CORE_EVENT_SPACE_ID,CLAP_EVENT_PARAM_VALUE,
                  CLAP_EVENT_DONT_RECORD};
    value.param_id=key;
    value.note_id=value.port_index=value.channel=value.key=-1;
    value.value=key%8 ? e.b : e.a;
    return out->try_push(out,&value.header);
}
} // namespace controls
