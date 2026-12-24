// Prepare off the audio thread. A snapshot describes the instant before
// the target frame, so events at that frame belong to the next process call.
#pragma once
#include "clap_mix_blocks.hpp"
#include <vector>
#include <utility>

class MixTimeline {
    struct Point {
        HostMix mix;
        unsigned control=0,pan=0;
    };
    static constexpr unsigned stride=128;
    unsigned length=0;
    std::vector<MixControl> controls;
    std::vector<PanEvent> pans;
    std::vector<Point> points;

    void advance(Point &point,unsigned t) const {
        auto &state=point.mix;
        while (point.control<controls.size() && controls[point.control].frame==t) {
            const auto &e=controls[point.control++];
            state.levels[e.source].apply(e,128);
        }
        while (point.pan<pans.size() && pans[point.pan].frame==t) {
            const auto &e=pans[point.pan++];
            state.positions[e.source].apply(e);
        }
        for (auto &lane:state.levels) lane.tick();
        for (auto &lane:state.positions) lane.tick();
    }

public:
    bool prepare(unsigned frames,const MixControl *events,unsigned count,
                 const PanEvent *positions,unsigned panCount) {
        MixAutomation gainCheck;
        StereoPan panCheck;
        if (!frames || frames>1048576 || count>256 || panCount>256 ||
            (count && !gainCheck.prepare(events,count,frames)) ||
            (panCount && !panCheck.prepare(positions,panCount,frames))) return false;
        MixTimeline candidate;
        candidate.length=frames;
        if (count) candidate.controls.assign(events,events+count);
        if (panCount) candidate.pans.assign(positions,positions+panCount);
        candidate.points.reserve((frames+stride-1)/stride);
        Point current;
        for (unsigned t=0;t<frames;++t) {
            if (t%stride==0) candidate.points.push_back(current);
            candidate.advance(current,t);
        }
        *this=std::move(candidate);
        return true;
    }

    bool restore(unsigned frame,HostMix &mix) const {
        if (frame>=length) return false;
        auto state=points[frame/stride];
        for (unsigned t=frame-frame%stride;t<frame;++t) advance(state,t);
        mix=state.mix;
        return true;
    }
};

// Eight 1920-frame regions. Repeat the second region, then jump into
// running mute, gain and pan transitions. Only the automation clock jumps.
static inline unsigned automation_frame(unsigned packet) {
    constexpr unsigned starts[]={0,530,530,3444,8250,6976,2690,3841};
    return starts[packet/4%8]+480*(packet%4);
}
