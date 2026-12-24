// Device-free host example. Arbitrary non-repeating automation, no CLAP linkage.
#include "clap_mix_blocks.hpp"
#include <iostream>
#define REQUIRE(x) do { if (!(x)) { std::cerr<<"failed at "<<__LINE__<<"\n"; return 1; } } while (0)

int main() {
    constexpr unsigned frames=1024;
    float a[frames]{},b[frames]{},c[frames]{},zero[frames]{};
    float l[frames]{},r[frames]{},expectedL[frames]{},expectedR[frames]{};
    for (unsigned i=0;i<frames;++i) {
        a[i]=.5f; b[i]=.25f; c[i]=float(i%16)/32;
    }
    const HostMix::Input in[]={{a,zero},{zero,b},{c,c}};
    const MixControl controls[]={{0,0,MixControl::gain,1,127},
        {63,1,MixControl::mute,1},{64,1,MixControl::mute,0},
        {127,0,MixControl::gain,0},{127,0,MixControl::gain,.75f},
        {128,2,MixControl::gain,.5f,333},{479,0,MixControl::mute,1},
        {480,1,MixControl::gain,.75f,37},{1023,0,MixControl::mute,0}};
    const PanEvent pans[]={{0,0,1,128},{64,0,-1,200},{127,1,-1,128},
                           {480,2,-1,44},{481,2,1,44},{1023,0,0,0}};
    HostMix reference,host;
    REQUIRE(reference.process(frames,in,expectedL,expectedR,controls,9,pans,6));
    unsigned start=0;
    for (unsigned n:{1u,63u,64u,127u,224u,1u,1u,255u,256u,31u,1u}) {
        MixControl block[9];
        PanEvent pan[6];
        const auto count=block_events_at(controls,start,n,block);
        const auto pc=block_events_at(pans,start,n,pan);
        const HostMix::Input inputs[]={{a+start,zero},{zero,b+start},{c+start,c+start}};
        REQUIRE(host.process(n,inputs,l+start,r+start,count ? block : nullptr,count,pc ? pan : nullptr,pc));
        start+=n;
    }
    REQUIRE(start==frames);
    for (unsigned i=0;i<frames;++i)
        REQUIRE(l[i]==expectedL[i] && r[i]==expectedR[i]);

    // Reject a late bad event before applying even a valid gain in the same block.
    const MixControl cut[]={{0,1,MixControl::gain,0}};
    const PanEvent bad[]={{0,1,1,1},{128,2,0,0}};
    l[0]=r[0]=-1;
    REQUIRE(!host.process(128,in,l,r,cut,1,bad,2));
    REQUIRE(!host.process(128,in,l,r,cut,257,nullptr,0));
    REQUIRE(!host.process(128,in,l,r,nullptr,1,nullptr,0));
    REQUIRE(!host.process(128,in,l,r,nullptr,0,nullptr,1));
    REQUIRE(!host.process(128,in,l,l,nullptr,0,nullptr,0));
    REQUIRE(!host.process(0,in,l,r,nullptr,0,nullptr,0));
    REQUIRE(!host.process(8193,in,l,r,nullptr,0,nullptr,0));
    REQUIRE(l[0]==-1 && r[0]==-1);
    REQUIRE(reference.process(128,in,expectedL,expectedR,nullptr,0,nullptr,0));
    REQUIRE(host.process(128,in,a,r,nullptr,0,nullptr,0));
    for (unsigned i=0;i<128;++i)
        REQUIRE(a[i]==expectedL[i] && r[i]==expectedR[i]);
    std::cout<<"variable blocks, rejected events, continuation and in-place output OK\n";
}
