#include "host_example.hpp"
#include <iostream>
#include <limits>
#define CHECK(x) do { if (!(x)) { std::cerr<<"failed at "<<__LINE__<<": "<<#x<<'\n'; return 1; } } while(false)

using T=instrument::StateTransfer;
using S=instrument::SharedKeys;
using R=T::Result;
using E=S::Event;

int main() {
    S source,live;
    std::string bytes="untouched";
    CHECK(T::save(source,bytes)==R::unprepared && bytes=="untouched");
    const std::size_t routes[]={0,1};
    CHECK(source.prepare(48000,routes,2) && source.setMidiChannels(3,11));
    CHECK(source.setPortamento(0,true,80) && source.setReleaseReuse(1,true));
    CHECK(T::save(source,bytes)==R::ok);
    const auto original=bytes;
    CHECK(live.prepare(48000,routes,2));
    S::Block a,b;
    const E key=E::midi(0,0,{0x90,60,96});
    CHECK(live.render(a,128,&key,1)==S::Result::ok);
    const auto saved=live;
    auto reject=[&](R want,std::string_view input,const T::Identity* id,T::Confirm confirm=nullptr,double rate=48000) {
        auto expected=saved;
        auto target=live;
        if (T::restore(target,rate,input,id,confirm)!=want) return false;
        std::string before,after;
        return T::save(expected,before)==R::ok && T::save(target,after)==R::ok && before==after &&
            expected.render(a,512)==S::Result::ok && target.render(b,512)==S::Result::ok &&
            a.part==b.part && a.mix==b.mix;
    };
    CHECK(reject(R::pluginMissing,bytes,nullptr));
    auto wrong=T::keys;
    wrong.format="other";
    CHECK(reject(R::identityMismatch,bytes,&wrong));
    wrong=T::keys; wrong.nameSpace="unrelated";
    CHECK(reject(R::identityMismatch,bytes,&wrong));
    wrong=T::keys; wrong.pluginId="instrument.alt";
    CHECK(reject(R::identityMismatch,bytes,&wrong));
    wrong=T::keys; wrong.version="0.26.0";
    CHECK(reject(R::versionMismatch,bytes,&wrong));
    auto bad=bytes;
    bad[bad.find("80")]='9'; // Still a legal glide value, but no longer the saved bytes.
    CHECK(reject(R::corruptState,bad,&T::keys));
    CHECK(reject(R::corruptState,bytes.substr(0,bytes.size()-1),&T::keys));
    CHECK(reject(R::corruptState,bytes+"x",&T::keys));
    CHECK(reject(R::corruptState,std::string(T::maxBytes+1,'x'),&T::keys));
    CHECK(reject(R::invalidRate,bytes,&T::keys,nullptr,std::numeric_limits<double>::infinity()));
    CHECK(reject(R::verificationFailed,bytes,&T::keys,[](const S& rack) noexcept {
        return rack.midiChannelForTrack(0)==0; // This adapter expects the wrong channel.
    }));
    CHECK(bytes==original);
    CHECK(source.prepare(96000,routes,2) && source.setFilter(0,{instrument::FilterMode::lowPass,30000,.7}));
    CHECK(T::save(source,bad)==R::ok && reject(R::applyFailed,bad,&T::keys));

    KeysHost host;
    float l[512]{},r[512]{};
    CHECK(!host.start() && !host.process(l,r,64,nullptr,0));
    CHECK(host.prepareState(48000,0,bytes,&T::keys)==R::invalidBlock);
    CHECK(host.prepareState(48000,513,bytes,&T::keys)==R::invalidBlock);
    CHECK(host.prepareState(48000,128,bytes,&T::keys)==R::ok);
    CHECK(host.capture(bad)==R::ok && bytes==bad);
    const E note=E::midi(63,0,{0x93,69,114});
    CHECK(host.process(l,r,128,&note,1));
    CHECK(std::all_of(l,l+63,[](float x){return x==0;}));
    CHECK(std::any_of(l+64,l+128,[](float x){return x!=0;}));
    const auto running=host;
    CHECK(host.prepareState(48000,64,bytes,nullptr)==R::pluginMissing);
    auto ref=running;
    float x[128],y[128];
    CHECK(ref.process(x,y,128,nullptr,0) && host.process(l,r,128,nullptr,0));
    CHECK(std::equal(l,l+128,x) && std::equal(r,r+128,y));
    // Invalid offsets must fail silently. No stale output or lost state.
    const E outside=E::midi(128,0,{0x93,60,90});
    CHECK(!host.process(l,r,128,&outside,1));
    for (int i=0;i<128;++i) CHECK(l[i]==0 && r[i]==0);
    CHECK(host.process(l,r,128,nullptr,0) && ref.process(x,y,128,nullptr,0));
    CHECK(std::equal(l,l+128,x) && std::equal(r,r+128,y));
    host.stop();
    CHECK(host.process(l,r,128,&note,1));
    for (int i=0;i<128;++i) CHECK(l[i]==0 && r[i]==0);
    CHECK(host.start() && host.capture(bad)==R::ok && bytes==bad);
    CHECK(host.process(l,r,128,nullptr,0));
    for (int i=0;i<128;++i) CHECK(l[i]==0 && r[i]==0);
    std::cout<<"identity, integrity, verification, rollback and transport OK\n";
}
