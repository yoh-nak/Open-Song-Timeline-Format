// Standalone C++17 host example. Lists and audio pointers are borrowed for one call.
#pragma once
#include <algorithm>
#include <cmath>
#include <cstddef>
#include <iterator>
#include "clap_mix_controls.hpp"
#include "clap_pan.hpp"

struct HostMix {
    struct Input { const float *left,*right; };
    MixAutomation::Lane levels[3]={{.25f,.25f},{.125f,.125f},{.0625f,.0625f}};
    StereoPan::Lane positions[3]{};
    unsigned muted=0;

    // Both lists use offsets in [0,n). Validate the whole block before changing
    // the lanes or touching output. Output may alias the first stereo input.
    bool process(unsigned n,const Input (&in)[3],float *left,float *right,
                 const MixControl *controls,unsigned count,const PanEvent *pan,unsigned pans) {
        if (!n || n>8192 || count>256 || pans>256 || !left || !right || left==right) return false;
        for (auto &bus:in) if (!bus.left || !bus.right) return false;
        MixAutomation gains;
        StereoPan stereo;
        if (count && !gains.prepare(controls,count,n,128)) return false;
        if (pans && !stereo.prepare(pan,pans,n)) return false;
        unsigned g=0,p=0;
        muted=0;
        for (unsigned j=0;j<n;++j) {
            while (g<count && controls[g].frame==j) {
                const auto &e=controls[g++];
                levels[e.source].apply(e,128);
            }
            while (p<pans && pan[p].frame==j) {
                const auto &e=pan[p++];
                positions[e.source].apply(e);
            }
            float l=0,r=0;
            for (unsigned k=0;k<3;++k) {
                positions[k].tick();
                positions[k].add(in[k].left[j],in[k].right[j],levels[k].tick(),l,r);
            }
            if (!levels[0].gate && !levels[1].gate && !levels[2].gate) ++muted;
            left[j]=l;
            right[j]=r;
        }
        return true;
    }
};

// The following schedule belongs to the probe, not to HostMix.
static inline unsigned mix_width(unsigned index,unsigned remaining,unsigned limit) {
    constexpr unsigned widths[]={1,63,64,127,128,97,255,256};
    return std::min({widths[index%std::size(widths)],remaining,limit});
}

template<class Event,size_t N>
static unsigned block_events_at(const Event (&sequence)[N],size_t start,unsigned n,Event (&out)[N]) {
    unsigned count=0;
    // A block is shorter than a period. Scan in time order even across wrap.
    for (size_t base=start-start%15360;base<start+n;base+=15360)
        for (const auto &e:sequence) {
            const size_t at=base+e.frame;
            if (at<start || at>=start+n) continue;
            out[count]=e;
            out[count++].frame=unsigned(at-start);
        }
    return count;
}
