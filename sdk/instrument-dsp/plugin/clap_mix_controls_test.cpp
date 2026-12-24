// Device-free test of gain timing, including frames with silent source PCM.
#include <algorithm>
#include <cmath>
#include <iostream>
#include <limits>
#include "clap_mix_controls.hpp"

#define REQUIRE(expr) do { if (!(expr)) { std::cerr<<"failed at "<<__LINE__<<"\n"; return 1; } } while (0)

int main() {
    MixAutomation mixer;
    float gain[3]{};
    REQUIRE(mixer.prepare(mixControls,12,15360));
    for (unsigned i=0;i<491520;++i) {
        mixer.tick(gain);
        for (unsigned source=0;source<3;++source)
            REQUIRE(gain[source]==reference_gain(source,i));
    }
    REQUIRE(mixer.changes==384 && mixer.mutedFrames==24608);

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
    std::cout<<"491520 gain frames, mute, ramp retarget, ordering and invalid controls OK\n";
}
