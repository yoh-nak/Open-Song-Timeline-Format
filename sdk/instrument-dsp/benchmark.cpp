#include "shared_keys.hpp"
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <iomanip>
#include <iostream>

namespace {
using S = instrument::SharedKeys;
using E = S::Event;
using Clock = std::chrono::steady_clock;
constexpr std::size_t trials=300, warmups=20;

bool checkAudio(const S::CombinedBlock& out, std::size_t frames) {
    for (std::size_t p=0;p<2;++p) {
        double energy=0;
        for (std::size_t i=0;i<frames;++i) {
            const double x=out.mono.part[p][i];
            energy+=x*x;
            const auto& bus=out.stereo.part[p];
            const double power=double(bus.left[i])*bus.left[i]+double(bus.right[i])*bus.right[i];
            if (!std::isfinite(power) || std::abs(power-x*x)>1e-6) return false;
            if (out.mono.mix[i]!=out.mono.part[0][i]+out.mono.part[1][i] ||
                out.stereo.mix.left[i]!=out.stereo.part[0].left[i]+out.stereo.part[1].left[i] ||
                out.stereo.mix.right[i]!=out.stereo.part[0].right[i]+out.stereo.part[1].right[i])
                return false;
        }
        if (!(energy>0) || !std::isfinite(energy)) return false;
    }
    return true;
}

bool measure(int rate, std::size_t frames, bool retrigger) {
    const std::size_t routes[]={0,0,1,1};
    S initial;
    if (!initial.prepare(rate,routes,4)) return false;
    std::array<E,34> start;
    std::array<E,14> events;
    std::size_t n=0,count=0;
    for (std::size_t p=0;p<2;++p) {
        const auto track=2*p;
        const auto cc=static_cast<std::uint8_t>(0xb0+p);
        if (!initial.setAdsr(p,{2,120,.7,250}) ||
            !initial.setFilter(p,{instrument::FilterMode::lowPass,3500,.8})) return false;
        start[n++]=E::midi(0,track,{cc,1,88});
        for (std::uint16_t i=0;i<16;++i)
            start[n++]={0,track+(i>=12),S::Action::on,i,40+2*i+int(p),.3};
        events[count++]=E::midi(0,track,{cc,7,91});
        events[count++]=E::midi(0,track,{cc,10,static_cast<std::uint8_t>(p ? 103 : 25)});
        if (retrigger) {
            events[count++]=E::releaseTrack(0,track+1);
            for (std::uint16_t i=12;i<16;++i)
                events[count++]={0,track+1,S::Action::on,i,50+2*i+int(p),.3};
        }
    }
    S::CombinedBlock out;
    const auto lead=static_cast<std::size_t>(rate/250);
    const auto first=std::min(lead,S::maxFrames);
    if (initial.renderCombined(out,first,start.data(),n)!=S::Result::ok) return false;
    if (lead>first && initial.renderCombined(out,lead-first)!=S::Result::ok) return false;
    if (retrigger && initial.renderCombined(out,frames,events.data(),count)!=S::Result::noteRejected)
        return false;
    if (!initial.setReleaseReuse(0,true) || !initial.setReleaseReuse(1,true)) return false;
    const double budget=1e6*double(frames)/rate;
    std::array<double,trials> times{};
    std::size_t misses=0;
    for (std::size_t i=0;i<warmups+trials;++i) {
        // Repeat the same early, harmonically dense block. Exclude fixture setup and checks.
        S rack=initial;
        const auto begin=Clock::now();
        const auto result=rack.renderCombined(out,frames,events.data(),count);
        const auto end=Clock::now();
        if (result!=S::Result::ok || !checkAudio(out,frames)) return false;
        if (i<warmups) continue;
        const double us=std::chrono::duration<double,std::micro>(end-begin).count();
        times[i-warmups]=us;
        if (us>budget) ++misses;
    }
    std::sort(times.begin(),times.end());
    const double p99=times[(99*trials+99)/100-1];
    std::cout << rate << ' ' << frames << (retrigger ? " retrigger " : " held ")
              << budget << ' ' << (times[(trials-1)/2]+times[trials/2])/2 << ' ' << p99 << ' '
              << times.back() << ' ' << 100*p99/budget << ' ' << misses << std::endl;
    return true;
}
}

int main() {
    std::cout << std::fixed << std::setprecision(2)
              << "trials=" << trials << " warmups=" << warmups << '\n'
              << "Hz frames case budget_us median_us p99_us max_us p99_pct over_budget\n";
    for (int rate : {48000,96000,192000})
        for (std::size_t frames : {64,127,512})
            for (bool retrigger : {false,true})
                if (!measure(rate,frames,retrigger)) {
                    std::cerr << "Fixture or audio check failed: " << rate << ' ' << frames
                              << ' ' << retrigger << '\n';
                    return 1;
                }
}
