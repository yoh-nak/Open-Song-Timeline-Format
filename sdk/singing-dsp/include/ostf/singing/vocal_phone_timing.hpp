// SPDX-License-Identifier: MIT
#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>

namespace ostf::singing {

// Callback-local clock for one scored note with up to three prepared sounds.
// All rates are host samples/second. Durations are whole milliseconds.
class VocalPhoneTiming {
public:
    enum class Kind { vowel, sonorant, consonant, fricative };
    struct Segment { Kind kind=Kind::vowel; unsigned ms=0; };
private:
    std::array<Segment,3> parts{};
    unsigned hz=0,size=0,index=0;
    std::uint64_t age=0;
    unsigned ticks=0;
    static unsigned rounded(double ms) noexcept {
        return unsigned(std::lround(std::clamp(ms,1.,16383.)));
    }
public:
    bool set(unsigned rate,const Segment* input,unsigned count) noexcept {
        if (!input || !count || count>3 || (rate!=44100 && rate!=48000 && rate!=96000)) return false;
        for (unsigned i=0;i<count;++i)
            if (input[i].kind>Kind::fricative || !input[i].ms || input[i].ms>16383) return false;
        std::copy_n(input,count,parts.begin());
        hz=rate;
        size=count;
        index=ticks=0;
        age=0;
        return true;
    }
    // A vowel onset means no separate consonant. Request only a distinct
    // medial glide. A standalone nasal uses set with one sonorant.
    bool mora(unsigned rate,unsigned ms,Kind onset,bool glide) noexcept {
        if (ms>16383 || onset>Kind::fricative) return false;
        unsigned left=ms?ms:195,count=0;
        Segment plan[3];
        if (onset!=Kind::vowel) {
            const auto attack=std::min(onset==Kind::fricative?65u:42u,std::max(1u,left/4));
            plan[count++]={onset,attack};
            left-=attack;
        }
        if (glide && left>=12) {
            const auto span=std::min(32u,left/3);
            plan[count++]={Kind::consonant,span};
            left-=span;
        }
        plan[count++]={Kind::vowel,std::max(1u,left)};
        return set(rate,plan,count);
    }
    unsigned count() const noexcept { return size; }
    unsigned stage() const noexcept { return index; }
    Segment segment(unsigned i) const noexcept { return i<size?parts[i]:Segment{}; }
    unsigned spliceFrames() const noexcept {
        if (!size) return 0;
        const auto p=parts[index];
        const unsigned cap=p.kind==Kind::vowel?6:p.kind==Kind::sonorant?5:3;
        return std::max(1u,unsigned(std::uint64_t(hz)*std::min(20u*cap,7u*p.ms)/20000));
    }
    // Call immediately before each output sample. A true result selects
    // a new segment on this sample without another MIDI note-on.
    bool advance() noexcept {
        if (!size) return false;
        if (index+1<size && ++ticks*1000ULL>=std::uint64_t(parts[index].ms)*hz) {
            ++index;
            ticks=0;
            age=1;
            return true;
        }
        ++age;
        return false;
    }
    bool followTempo(double remainingMs,double ratio) noexcept {
        if (!size || !std::isfinite(remainingMs) || remainingMs<0 ||
            !std::isfinite(ratio) || ratio<=0) return false;
        for (unsigned i=index+1;i<size;++i) {
            parts[i].ms=rounded(parts[i].ms*ratio);
            remainingMs-=parts[i].ms;
        }
        parts[index].ms=rounded(1000.*age/hz+std::max(0.,remainingMs));
        return true;
    }
    void stop() noexcept { size=index=0; }
};

// One envelope per dry vocal lane, before summing breaths or other voices.
// Hold the source through release. The host owns note identity and pedal.
class VocalNoteEnvelope {
    friend class LiveFormantVoice;
    bool canLink() const noexcept { return playing && level>.01; }
    unsigned rate=0,span=0,ramp=0,tail=0,remaining=0;
    std::uint64_t age=0,local=0;
    double level=0,velocity=0,target=0,step=0,released=0;
    bool playing=false;
public:
    bool reset(unsigned hz) noexcept {
        if (hz!=44100 && hz!=48000 && hz!=96000) return false;
        *this={};
        rate=hz;
        return true;
    }
    bool start(double gain,unsigned ms,bool connected=false) noexcept {
        if (!rate || !std::isfinite(gain) || gain<=0 || gain>1 || ms>16383) return false;
        const bool link=connected && canLink();
        if (!link) level=0;
        target=gain;
        ramp=link && gain!=velocity ?
            std::max(1u,unsigned(std::lround(rate*.001*(ms?std::min(5.,ms*.25):5.)))) : 0;
        if (ramp) step=(target-velocity)/ramp;
        else velocity=target;
        playing=true;
        tail=remaining=0;
        age=local=0;
        span=ms;
        return true;
    }
    bool setDuration(unsigned ms,bool newPhone=false) noexcept {
        if (!playing || remaining || ms>16383) return false;
        span=ms;
        if (newPhone) local=0;
        return true;
    }
    unsigned release(bool voiced) noexcept {
        if (!playing || remaining) return remaining;
        released=level;
        const auto seconds=voiced?std::clamp(.12*age/rate,1./36.,.044):1./36.;
        return remaining=tail=unsigned(std::lround(rate*seconds));
    }
    bool active() const noexcept { return playing; }
    double next() noexcept {
        if (!playing) return 0;
        if (remaining) {
            --remaining;
            const double t=double(tail-remaining)/tail;
            level=released*(1-t*t*(3-2*t));
            if (!remaining) { playing=false; return 0; }
        } else level=std::min(1.,level+110./rate);
        const double held=double(age++)/rate;
        const double time=double(local++)/rate;
        if (ramp) velocity=--ramp?velocity+step:target;
        double arc=1;
        if (span>=120) {
            const double u=std::min(1.,time*1000/span);
            arc+=.065*std::sin(3.141592653589793*u)-.12*u*u*u;
        }
        const double sustain=std::clamp((held-.15)/.28,0.,1.);
        return velocity*level*arc*(1-sustain*(.035+.025*std::sin(6.3*held)));
    }
};
} // namespace ostf::singing
