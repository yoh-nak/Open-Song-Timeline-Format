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
