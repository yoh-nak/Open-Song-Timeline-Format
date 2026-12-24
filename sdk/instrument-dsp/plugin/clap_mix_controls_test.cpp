// Device-free test of gain timing, including frames with silent source PCM.
#include <algorithm>
#include <cmath>
#include <iostream>
#include <limits>
#include "clap_mix_controls.hpp"
#include "clap_pan.hpp"

#define REQUIRE(expr) do { if (!(expr)) { std::cerr<<"failed at "<<__LINE__<<"\n"; return 1; } } while (0)

int main() {
    StereoPan pan;
    REQUIRE(pan.prepare(panEvents,8,15360));
    for (unsigned i=0;i<491520;++i) {
        pan.tick();
        for (unsigned k=0;k<3;++k) {
            const auto &lane=pan.lanes[k];
            const float position=reference_pan(k,i);
            REQUIRE(lane.position==position);
            float l=0,r=0;
            lane.add(.75f,.25f,1,l,r);
            REQUIRE(l+r==1);
            if (position==0) REQUIRE(l==.75f && r==.25f);
            if (position==-1) REQUIRE(l==1 && r==0);
            if (position==1) REQUIRE(l==0 && r==1);
        }
    }
    REQUIRE(pan.changes==256);
    const PanEvent reversePan[]={{0,1,-1,4},{2,1,1,2},{4,1,-1,0},{4,1,0,0}};
    REQUIRE(pan.prepare(reversePan,4,5));
    for (float expected:{-.25f,-.5f,.25f,1.f,0.f}) {
        pan.tick();
        REQUIRE(pan.lanes[1].position==expected);
    }
    const PanEvent badPan[]={{0,3,0,0},{5,0,0,0},{0,0,-1.1f,0},{0,0,1.1f,0},
                             {0,0,std::numeric_limits<float>::quiet_NaN(),0}};
    for (const auto &e:badPan) REQUIRE(!pan.prepare(&e,1,5));
    const PanEvent unordered[]={{1,0,0,0},{0,0,1,0}};
    REQUIRE(!pan.prepare(unordered,2,5));
    REQUIRE(!pan.prepare(nullptr,1,5));
    REQUIRE(!pan.prepare(reversePan,0,5));
    REQUIRE(!pan.prepare(reversePan,4,0));
    pan.tick();
    REQUIRE(pan.lanes[1].position==-.25f);
    std::cout<<"491520 pan frames, stereo sum, edges, reversal and invalid events OK\n";

    MixAutomation mixer;
    float gain[3]{};
    REQUIRE(mixer.prepare(mixControls,12,15360));
    for (unsigned i=0;i<491520;++i) {
        mixer.tick(gain);
        for (unsigned source=0;source<3;++source)
            REQUIRE(gain[source]==reference_gain(source,i));
    }
    REQUIRE(mixer.changes==384 && mixer.mutedFrames==24608);

    REQUIRE(mixer.prepare(mixControls,12,15360,128));
    for (unsigned i=0;i<491520;++i) {
        mixer.tick(gain);
        for (unsigned source=0;source<3;++source)
            REQUIRE(gain[source]==reference_gain(source,i,128));
    }
    REQUIRE(mixer.changes==384 && mixer.mutedFrames==20544);

    // Reverse a half-complete fade while a gain ramp is in flight.
    // Duplicate mute targets must not prolong an existing transition.
    const MixControl reverseFade[]={
        {0,0,MixControl::gain,1,4},
        {0,0,MixControl::mute,1},
        {1,0,MixControl::mute,1},
        {2,0,MixControl::mute,0}
    };
    REQUIRE(mixer.prepare(reverseFade,4,8,4));
    for (float expected:{.4375f*.75f,.625f*.5f,.8125f*.625f,.75f,.875f,1.f,1.f,1.f}) {
        mixer.tick(gain);
        REQUIRE(gain[0]==expected);
    }
    // A fade can straddle a sequence boundary without a reset.
    const MixControl wrap[]={{3,1,MixControl::mute,1}};
    REQUIRE(mixer.prepare(wrap,1,4,3));
    for (unsigned i=0;i<6;++i) {
        mixer.tick(gain);
        REQUIRE(i<5 ? gain[1]>0 : gain[1]==0);
    }
    REQUIRE(mixer.prepare(wrap,1,4,1));
    for (unsigned i=0;i<4;++i) mixer.tick(gain);
    REQUIRE(gain[1]==0);

    // Identical timestamps retain input order. Mute doesn't freeze the ramp.
    const MixControl controls[]={
        {0,0,MixControl::gain,0},
        {0,0,MixControl::gain,1,4},
        {1,0,MixControl::mute,1},
        {2,0,MixControl::mute,0},
        {3,0,MixControl::gain,.25f,2}
    };
    REQUIRE(mixer.prepare(controls,5,5));
    for (float expected:{.25f,0.f,.75f,.5f,.25f}) {
        mixer.tick(gain);
        REQUIRE(gain[0]==expected && gain[1]==.125f && gain[2]==.0625f);
    }
    MixControl invalid[]={
        {0,3,MixControl::gain,1}, {5,1,MixControl::gain,0},
        {0,1,MixControl::gain,-1}, {0,1,MixControl::gain,2},
        {0,1,MixControl::gain,std::numeric_limits<float>::quiet_NaN()},
        {0,1,MixControl::mute,.5f}, {0,1,MixControl::mute,1,1}
    };
    for (const auto &e:invalid) REQUIRE(!mixer.prepare(&e,1,5));
    const MixControl reverse[]={{2,0,MixControl::gain,0},{1,0,MixControl::gain,1}};
    REQUIRE(!mixer.prepare(reverse,2,5));
    REQUIRE(!mixer.prepare(nullptr,1,5));
    REQUIRE(!mixer.prepare(controls,0,5));
    REQUIRE(!mixer.prepare(controls,5,0));
    mixer.tick(gain);
    REQUIRE(gain[0]==.25f && mixer.changes==7);
    std::cout<<"491520 frames each immediate and faded, mute reversal, ramp retarget, ordering and invalid controls OK\n";
}
