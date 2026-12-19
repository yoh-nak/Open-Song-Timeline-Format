#include "host_score.hpp"
#include <iostream>

namespace {
using namespace playback;
// A pedal-held key must be identical to a physically held one until pedal up.
// An unpedalled control releases immediately. Use separate transport instances.
bool controls(int rate,std::size_t n) {
    Player pedalled,held,plain;
    for (auto* p : {&pedalled,&held,&plain})
        if (!p->host.prepare({rate,n,true})) return false;
    const auto off=n-1;
    bool differs=false;
    const auto blocks=static_cast<std::size_t>(rate)*8/100/n+3;
    for (std::size_t k=0;k<=2*blocks;++k) {
        Packet a,b,c;
        if (!k) {
            const auto on=E::midi(n/2,0,{0x90,69,95});
            a.add(E::midi(0,1,{0xb0,64,127}));
            a.add(on); b.add(on); c.add(on);
        }
        if (k==1) {
            const auto up=E::midi(off,0,{0x80,69,0});
            a.add(up); c.add(up);
        }
        if (k==blocks) {
            a.add(E::midi(0,1,{0xb0,64,0}));
            b.add(E::midi(0,0,{0x80,69,0}));
        }
        if (!pedalled.play(a,n) || !held.play(b,n) || !plain.play(c,n)) return false;
        for (std::size_t i=0;i<n;++i) {
            if (pedalled.l[i]!=held.l[i] || pedalled.r[i]!=held.r[i]) return false;
            if (!k && i<n/2 && pedalled.l[i]!=0) return false;
            if (k>1 && k<blocks && pedalled.l[i]!=plain.l[i]) differs=true;
        }
    }
    if (!differs) return false;
    // A restart from silence must reproduce the first simultaneous attacks.
    for (int voices : {8,32}) {
        Player p;
        if (!p.host.prepare({rate,n,true})) return false;
        const auto initial=score(0,n,voices,rate);
        if (!p.play(initial,n)) return false;
        const auto left=p.l,right=p.r;
        for (std::size_t i=1;i<=150;++i)
            if (!p.play(score(i,n,voices,rate),n) || !p.valid(i,n)) return false;
        if (left!=p.l || right!=p.r) return false;
        if (voices==32) {
            Player strict;
            if (!strict.host.prepare({rate,n,false}) || !strict.play(initial,n)) return false;
            Packet retrigger;
            retrigger.add(E::releaseTrack(n/2,1));
            retrigger.add(E::midi(n/2,1,{0x90,72,88}));
            if (strict.play(retrigger,n) || !p.play(retrigger,n)) return false;
            for (std::size_t i=0;i<n;++i)
                if (strict.l[i]!=0 || strict.r[i]!=0) return false;
        }
    }
    return true;
}
}
int main() {
    for (int rate : {48000,96000,192000})
        for (std::size_t n : {64,127,480,512}) {
            if (!controls(rate,n)) {
                std::cerr << "failed " << rate << ' ' << n << '\n';
                return 1;
            }
            std::cout << "host controls OK " << rate << ' ' << n << '\n';
        }
}
