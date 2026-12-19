#pragma once
#include "host_example.hpp"
#include <array>
#include <cmath>
#include <cstdint>

namespace playback {
using E=KeysHost::Event;
using S=KeysHost::Engine;
struct Packet {
    std::array<E,S::maxEvents> events{};
    std::size_t count{};
    bool stop{}, restart{};
    void add(E e) { events[count++]=e; }
};

// Four tracks share two parts. On each part, the second track owns the top chord.
inline Packet score(std::size_t k,std::size_t n,int voices,int rate) {
    Packet packet;
    const auto phase=k%150;
    packet.stop=phase==142;
    packet.restart=k && !phase;
    if (phase>=142) return packet;
    const auto spacing=std::max<std::size_t>(8,(static_cast<std::size_t>(rate)/100+n-1)/n);
    for (std::size_t p=0;p<2;++p) {
        const auto t=p*2;
        const auto cc=static_cast<std::uint8_t>(0xb0+p);
        const int half=voices/2, top=std::min(4,half/2);
        if (!phase) {
            packet.add(E::midi(0,t,{cc,1,80}));
            packet.add(E::midi(0,t,{cc,10,static_cast<std::uint8_t>(p ? 111 : 17)}));
            for (int j=0;j<half-top;++j)
                packet.add({0,t,S::Action::on,static_cast<std::uint16_t>(j),40+j+int(p),.18});
        }
        if (phase==1) packet.add(E::midi(n/2,t,{cc,64,127}));
        if (phase==2) packet.add(E::midi(n-1,t+1,{static_cast<std::uint8_t>(0x80+p),68,0}));
        if (phase==6) packet.add(E::midi(0,t,{cc,64,0}));
        if (phase%spacing==0) {
            const auto offset=phase ? (phase/spacing%3==1 ? n-1 : phase/spacing%3==2 ? n/2 : 0) : 0;
            if (phase) packet.add(E::releaseTrack(offset,t+1));
            for (int j=0;j<top;++j)
                packet.add(E::midi(offset,t+1,{static_cast<std::uint8_t>(0x90+p),
                    static_cast<std::uint8_t>(68+j),static_cast<std::uint8_t>(47+phase%23)}));
        }
    }
    return packet;
}

struct Player {
    KeysHost host;
    std::array<float,S::maxFrames> l{},r{};
    bool play(const Packet& q,std::size_t n) {
        if (q.stop) host.stop();
        if (q.restart && !host.start()) return false;
        return host.process(l.data(),r.data(),n,q.events.data(),q.count);
    }
    bool valid(std::size_t k,std::size_t n) const {
        double energy=0;
        for (std::size_t i=0;i<n;++i) energy+=double(l[i])*l[i]+double(r[i])*r[i];
        return std::isfinite(energy) && ((k%150>=142) ? energy==0 : energy>0);
    }
};

// Independent scheduling check: split at every event, preserving equal-frame order.
inline bool verify(int rate,std::size_t n,int voices) {
    Player main,ref;
    if (!main.host.prepare({rate,n,true}) || !ref.host.prepare({rate,n,true})) return false;
    for (std::size_t k=0;k<300;++k) {
        const auto q=score(k,n,voices,rate);
        if (!main.play(q,n) || !main.valid(k,n)) return false;
        if (q.stop) ref.host.stop();
        if (q.restart && !ref.host.start()) return false;
        for (std::size_t pos=0;pos<n;) {
            auto end=std::min(n,pos+37);
            Packet slice;
            for (std::size_t j=0;j<q.count;++j) {
                auto e=q.events[j];
                if (e.frame>pos) end=std::min(end,e.frame);
                if (e.frame==pos) { e.frame=0; slice.add(e); }
            }
            if (!ref.play(slice,end-pos)) return false;
            for (std::size_t i=pos;i<end;++i)
                if (main.l[i]!=ref.l[i-pos] || main.r[i]!=ref.r[i-pos]) return false;
            pos=end;
        }
    }
    return true;
}
}
