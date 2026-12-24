// C++17 consumer, no device or plug-in. Compare every seek against one
// uninterrupted mix, including the target sample and its continuation.
#include "clap_mix_timeline.hpp"
#include <iostream>
#define REQUIRE(expr) do { if (!(expr)) { std::cerr<<"failed at "<<__LINE__<<"\n"; return 1; } } while (0)

int main() {
    constexpr unsigned frames=15360,window=37;
    float a[window],b[window],c[window],zero[window]{};
    for (unsigned i=0;i<window;++i) {
        a[i]=.75f; b[i]=.5f; c[i]=.25f;
    }
    const HostMix::Input in[]={{a,zero},{zero,b},{c,a}};
    auto render=[&](HostMix &host,unsigned at,unsigned n,float *l,float *r) {
        MixControl moves[std::size(mixControls)];
        PanEvent pans[std::size(panEvents)];
        const unsigned g=block_events_at(mixControls,at,n,moves);
        const unsigned p=block_events_at(panEvents,at,n,pans);
        return host.process(n,in,l,r,moves,g,pans,p);
    };

    MixTimeline timeline;
    HostMix host,continuous;
    REQUIRE(!timeline.restore(0,host));
    REQUIRE(timeline.prepare(frames,mixControls,12,panEvents,8));
    REQUIRE(!timeline.prepare(frames,mixControls,257,nullptr,0));
    REQUIRE(!timeline.prepare(1048577,nullptr,0,nullptr,0));
    REQUIRE(!timeline.prepare(0,nullptr,0,nullptr,0));
    REQUIRE(!timeline.prepare(128,mixControls,1,nullptr,0));
    REQUIRE(!timeline.prepare(127,nullptr,0,panEvents,1));
    std::vector<float> left(frames),right(frames);
    for (unsigned at=0;at<frames;at+=window)
        REQUIRE(render(continuous,at,std::min(window,frames-at),left.data()+at,right.data()+at));
    float l[window],r[window];
    for (unsigned i=0;i<frames;++i) {
        const unsigned at=i*997%frames;
        const unsigned n=std::min(window,frames-at);
        REQUIRE(timeline.restore(at,host));
        REQUIRE(!timeline.restore(frames,host));
        REQUIRE(render(host,at,n,l,r));
        for (unsigned j=0;j<n;++j)
            REQUIRE(l[j]==left[at+j] && r[j]==right[at+j]);
    }

    // prepare owns its lists. A seek to frame 128 must not apply the
    // event there early, even when the caller omits it on the next block.
    MixControl custom[]={{0,0,MixControl::gain,1},{128,0,MixControl::gain,0}};
    REQUIRE(timeline.prepare(256,custom,2,nullptr,0));
    custom[0].value=0;
    REQUIRE(timeline.restore(128,host) && host.levels[0].level==1);
    REQUIRE(timeline.restore(129,host) && host.levels[0].level==0);
    REQUIRE(timeline.restore(0,host) && host.levels[0].level==.25f);
    REQUIRE(timeline.prepare(1,nullptr,0,nullptr,0) && timeline.restore(0,host));
    std::cout<<"15360 seek positions, continuation, reset, ownership and rejection OK\n";
}
