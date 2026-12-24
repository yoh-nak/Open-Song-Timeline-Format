// Three stereo sources. Preserve L+R while moving the image toward either side.
#pragma once
struct PanEvent {
    unsigned frame,source;
    float position;
    unsigned duration;
};

struct StereoPan {
    struct Lane {
        float position=0,start=0,target=0;
        unsigned elapsed=0,length=0;
        void apply(const PanEvent &e) {
            start=position;
            target=e.position;
            elapsed=0;
            length=e.duration;
            if (!length) position=target;
        }
        void tick() {
            if (elapsed==length) return;
            ++elapsed;
            position=elapsed==length ? target : start+(target-start)*(float(elapsed)/length);
        }
        void add(float left,float right,float gain,float &outL,float &outR) const {
            if (position<0) {
                outL+=(left-position*right)*gain;
                outR+=right*(1+position)*gain;
            } else {
                outL+=left*(1-position)*gain;
                outR+=(right+position*left)*gain;
            }
        }
    } lanes[3];
    const PanEvent *events=nullptr;
    unsigned count=0,period=0,frame=0,next=0,changes=0;

    bool prepare(const PanEvent *list,unsigned size,unsigned length) {
        if (!list || !size || !length) return false;
        for (unsigned i=0;i<size;++i) {
            const auto &e=list[i];
            if (e.source>=3 || e.frame>=length || (i && e.frame<list[i-1].frame) ||
                !std::isfinite(e.position) || std::abs(e.position)>1) return false;
        }
        *this=StereoPan{};
        events=list; count=size; period=length;
        return true;
    }

    void tick() {
        while (next<count && events[next].frame==frame) {
            const auto &e=events[next++];
            lanes[e.source].apply(e);
            ++changes;
        }
        for (auto &lane:lanes) lane.tick();
        if (++frame==period) { frame=0; next=0; }
    }
};

constexpr PanEvent panEvents[]={
    {127,0,-1,128},{479,2,-1,128},{512,1,1,256},
    {3841,0,1,256},{6976,2,1,128},
    {8192,0,0,256},{8192,1,0,256},{8192,2,0,256}
};

// Closed form for this fixture. No use of the real-time event cursor.
static inline float reference_pan(unsigned source,size_t time) {
    const int t=int(time%15360);
    auto ramp=[t](int at,int duration) {
        return float(std::clamp(t-at+1,0,duration))/duration;
    };
    const float back=ramp(8192,256);
    if (source==0) return -ramp(127,128)+2*ramp(3841,256)-back;
    if (source==1) return ramp(512,256)-back;
    return -ramp(479,128)+2*ramp(6976,128)-back;
}
