// Host-side automation for three buses. Frame offsets are zero-based.
// The sequence is validated once and must outlive playback.
#pragma once
struct MixControl {
    enum Kind { gain, mute };
    unsigned frame,source;
    Kind kind;
    float value;
    unsigned duration=0;
};

struct MixAutomation {
    struct Lane {
        float level,target,step=0;
        unsigned remaining=0;
        float gate=1,gateStart=1,gateTarget=1;
        unsigned fadeLength=0,elapsed=0;
        void apply(const MixControl &e,unsigned fade) {
            if (e.kind==MixControl::mute) {
                const float goal=1-e.value;
                if (goal==gateTarget) return;
                gateStart=gate;
                gateTarget=goal;
                elapsed=0;
                fadeLength=fade;
                if (!fade) gate=goal;
                return;
            }
            target=e.value;
            remaining=e.duration;
            if (remaining) step=(target-level)/remaining;
            else level=target;
        }
        float tick() {
            if (remaining) level=--remaining ? level+step : target;
            if (elapsed<fadeLength) {
                ++elapsed;
                gate=elapsed==fadeLength ? gateTarget :
                    gateStart+(gateTarget-gateStart)*(float(elapsed)/fadeLength);
            }
            return level*gate;
        }
    };
    Lane lanes[3]={{.25f,.25f},{.125f,.125f},{.0625f,.0625f}};
    const MixControl *events=nullptr;
    unsigned count=0,period=0,next=0,frame=0,muteFade=0;
    unsigned changes=0,mutedFrames=0;

    bool prepare(const MixControl *list,unsigned size,unsigned length,unsigned fade=0) {
        if (!list || !size || !length) return false;
        for (unsigned i=0;i<size;++i) {
            const auto &e=list[i];
            if (e.source>=3 || e.frame>=length || (i && e.frame<list[i-1].frame) ||
                !std::isfinite(e.value) || e.value<0 || e.value>1 ||
                (e.kind!=MixControl::gain && e.kind!=MixControl::mute) ||
                (e.kind==MixControl::mute && (e.duration || (e.value!=0 && e.value!=1))))
                return false;
        }
        *this=MixAutomation{};
        events=list; count=size; period=length; muteFade=fade;
        return true;
    }

    void tick(float (&gain)[3]) {
        while (next<count && events[next].frame==frame) {
            const auto &e=events[next++];
            lanes[e.source].apply(e,muteFade);
            ++changes;
        }
        for (unsigned k=0;k<3;++k) gain[k]=lanes[k].tick();
        if (lanes[0].gate==0 && lanes[1].gate==0 && lanes[2].gate==0) ++mutedFrames;
        if (++frame==period) { frame=0; next=0; }
    }
};

constexpr MixControl mixControls[]={
    {128,1,MixControl::mute,1},
    {479,0,MixControl::gain,.125f,256},
    {512,1,MixControl::gain,.25f},
    {1920,0,MixControl::mute,1},
    {2655,2,MixControl::mute,1},
    {3424,1,MixControl::mute,0},
    {3841,0,MixControl::mute,0},
    {3841,2,MixControl::gain,.125f},
    {6976,2,MixControl::mute,0},
    {8192,0,MixControl::gain,.25f,128},
    {8192,1,MixControl::gain,.125f,128},
    {8192,2,MixControl::gain,.0625f,128}
};

// Independent absolute-time oracle, without a cursor or accumulated ramp.
static inline float reference_gain(unsigned source,size_t time,unsigned fade=0) {
    const unsigned t=unsigned(time%15360);
    constexpr unsigned off[]={1920,128,2655},on[]={3841,3424,6976};
    float gate=1;
    if (t>=on[source]) {
        if (fade) gate=float(std::min(fade,t-on[source]+1))/fade;
    } else if (t>=off[source]) {
        gate=fade ? 1-float(std::min(fade,t-off[source]+1))/fade : 0;
    }
    const float back=float(std::clamp(int(t)-8191,0,128))/128;
    if (source==0) {
        const float down=float(std::clamp(int(t)-478,0,256))/256;
        return gate*(.25f-.125f*down+.125f*back);
    }
    if (source==1) return gate*(t<512 ? .125f : .25f-.125f*back);
    return gate*(t<3841 ? .0625f : .125f-.0625f*back);
}
