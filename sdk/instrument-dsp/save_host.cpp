#include "state_transfer.hpp"
#include <algorithm>
#include <fstream>
#include <iostream>
#include <limits>

using namespace instrument;
using E=SharedKeys::Event;

// The writer's local slot number is never serialized.
struct WriterAdapter {
    SharedKeys slot;
    SharedKeys* find(unsigned local) { return local==17 ? &slot : nullptr; }
};

int main() {
    static_assert(std::numeric_limits<float>::is_iec559 && sizeof(float)==4);
    WriterAdapter host;
    auto& rack=*host.find(17);
    const std::size_t routes[]={0,0,1};
    if (!rack.prepare(48000,routes,3) || !rack.setMidiChannels(3,11) ||
        !rack.setAdsr(0,{5,120,.72,140}) || !rack.setAdsr(1,{3,80,.63,90}) ||
        !rack.setFilter(1,{FilterMode::lowPass,620,.8}) || !rack.setVibrato(0,6.25,42) ||
        !rack.setPitchBendRange(0,3,50) || !rack.setPortamento(0,true,90) ||
        !rack.setReleaseReuse(0,true)) return 1;
    std::string state;
    if (StateTransfer::save(rack,state)!=StateTransfer::Result::ok) return 2;
    const E score[]={
        E::midi(0,0,{0xb3,10,30}), E::midi(0,2,{0xbb,10,95}),
        E::midi(63,0,{0x93,60,90}), E::midi(64,2,{0x9b,36,86}),
        E::midi(126,1,{0xb3,1,76}), E::midi(127,1,{0x93,67,74}),
        E::midi(511,1,{0xb3,64,127}), E::midi(512,1,{0x83,67,0}),
        E::midi(12001,0,{0x93,64,96}), E::midi(12200,0,{0x83,60,0}),
        E::midi(18017,1,{0xe3,0,80}), E::midi(22999,1,{0xb3,64,0}),
        E::midi(24000,2,{0x8b,36,0}), E::midi(24000,2,{0x9b,43,78}),
        E::midi(24119,0,{0xe3,0,64}), E::midi(30000,0,{0x83,64,0}),
        E::midi(36217,0,{0x93,72,83}), E::midi(42000,1,{0xb3,11,80}),
        E::midi(52000,0,{0x83,72,0}), E::midi(53000,2,{0x8b,43,0})};
    std::ofstream file("keys.state",std::ios::binary),events("keys.events",std::ios::binary);
    file<<state;
    events<<"KeysEvents 1 48000 72000\n";
    for (const auto& e : score)
        events<<e.frame<<' '<<e.track<<' '<<int(e.bytes[0])<<' '<<int(e.bytes[1])<<' '<<int(e.bytes[2])<<'\n';
    file.close(); events.close();
    if (!file || !events) return 3;
    std::ofstream audio("original.f32",std::ios::binary);
    SharedKeys::StereoBlock out;
    for (std::size_t pos=0;pos<72000;pos+=512) {
        const auto n=std::min<std::size_t>(512,72000-pos);
        E local[SharedKeys::maxEvents];
        std::size_t count=0;
        for (auto e : score) if (e.frame>=pos && e.frame<pos+n) {
            e.frame-=pos;
            local[count++]=e;
        }
        if (rack.renderStereo(out,n,local,count)!=SharedKeys::Result::ok) return 4;
        for (std::size_t i=0;i<n;++i) {
            const float pair[]={out.mix.left[i],out.mix.right[i]};
            audio.write(reinterpret_cast<const char*>(pair),sizeof pair);
        }
    }
    audio.close();
    return audio ? 0 : 5;
}
