// SPDX-License-Identifier: MIT
#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>

namespace ostf::singing {

// One explicit, copyable breath per lane. Streaming version of the SDK
// texture model: no packet allocation or whole-event RMS normalization.
class VocalBreath {
    struct Band { double pole=0,prev=0,older=0; };
    std::array<Band,3> bands{};
    unsigned rate=0,due=0,ramp=0,fade=0;
    std::uint64_t frame=0,length=0;
    std::uint32_t seed=0;
    double scale=0,crest=0,pressure=0,target=0,noise=0,level=0,smoothing=0;
    float previous=0,residual=0;
    bool inward=false;
    double random() noexcept {
        seed=1664525u*seed+1013904223u;
        return double(seed)/2147483648.-1.;
    }
    static double ease(double x) noexcept {
        x=std::clamp(x,0.,1.);
        return x*x*(3.-2.*x);
    }
    float render(double t) noexcept {
        if (!due) {
            target=random();
            due=unsigned((480+seed%1177)*double(rate)/48000.+.5);
        }
        --due;
        pressure+=smoothing*(target-pressure);
        const double opening=ease(t/crest),closing=ease((t-crest)/(1.-crest));
        const double white=random(),drive=white-.60*noise;
        noise=white;
        constexpr double center[]{640,1540,2680};
        const double gain[]{.88,.59,inward?.22:.12};
        double sum=0;
        for (unsigned k=0;k<3;++k) {
            auto& b=bands[k];
            const double shift=(.13-.035*k)*opening-(.07+.035*k)*closing+.025*pressure;
            const double angle=6.283185307179586*center[k]*scale*(1+shift)/rate;
            const auto r=b.pole;
            const auto y=2*r*std::cos(angle)*b.prev-r*r*b.older+std::sin(angle)*(1-r)*drive;
            b.older=b.prev;
            b.prev=y;
            sum+=gain[k]*y*(1-.21*k*closing);
        }
        const double signal=level*opening*(1-closing)*(1+.22*pressure)*sum;
        const double old=fade?ease(double(fade--)/ramp):0.;
        previous=float(std::clamp(signal*(1-old)+residual*old,-1.,1.));
        return previous;
    }
public:
    bool reset(unsigned hz) noexcept {
        if (hz<8000 || hz>384000) return false;
        *this=VocalBreath{};
        rate=hz;
        ramp=(3*rate+500)/1000;
        smoothing=1.-std::pow(.997,48000./rate);
        constexpr double widths[]{410,710,1080};
        for (unsigned k=0;k<3;++k) bands[k].pole=std::exp(-3.141592653589793*widths[k]/rate);
        return true;
    }
    bool active() const noexcept { return frame<length; }
    void stop() noexcept { length=frame=0; previous=residual=0; fade=0; }
    bool start(double strength,bool inhale,std::uint64_t frames,std::uint64_t key,
               std::uint64_t elapsed=0) noexcept {
        if (!rate || !(strength>=0 && strength<=1) || frames<2 || elapsed>=frames) return false;
        if (!strength) { stop(); return true; }
        residual=previous;
        fade=ramp;
        length=frames;
        frame=elapsed;
        inward=inhale;
        seed=std::uint32_t(key);
        scale=(.91+.18*std::uint16_t(key>>32)/65535.)*(inward?1.:.83);
        crest=(inward?.38:.19)+.12*std::uint16_t(key>>48)/65535.;
        level=.30*strength*std::sqrt(rate/48000.);
        pressure=target=noise=0;
        due=0;
        for (auto& b:bands) b.prev=b.older=0;
        return true;
    }
    float sample() noexcept {
        if (!active()) return 0;
        const auto t=double(frame++)/double(length-1);
        return render(t);
    }
    // External clock owns the endpoint. The filter continues across tempo
    // changes. Restore a saved instance for sample-identical seeking.
    float sampleAt(double progress) noexcept {
        if (!active() || !(progress>=0 && progress<1)) { stop(); return 0; }
        return render(progress);
    }
};
} // namespace ostf::singing
