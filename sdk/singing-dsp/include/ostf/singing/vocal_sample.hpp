// SPDX-License-Identifier: MIT
#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <cstring>
#include <vector>

namespace ostf::singing {

// Borrowed immutable OSTFPCM1. Keep the packet alive until reset or end of playback.
struct VocalSample {
    const unsigned char* pcm = nullptr;
    std::uint32_t frames = 0;
    std::uint64_t origin = 0;
    int root = 0;
    bool includesAir = false;
    unsigned loopStart=0, loopEnd=0, blend=0;
    double rootOffset=0; // semitones from root, including fractional recording tuning

    bool validLoop() const noexcept {
        if (!blend) return !loopStart && !loopEnd;
        return blend>=2 && loopStart<loopEnd && loopEnd<frames &&
               blend <= (loopEnd-loopStart)/2;
    }

    // Worker only. The caller supplies a vowel-only interval in source frames.
    // Move only the left edge inward to reduce waveform mismatch in the overlap.
    VocalSample sustain(unsigned first,unsigned end,unsigned overlap,unsigned search=0) const noexcept {
        auto result=*this;
        result.loopStart=first;
        result.loopEnd=end;
        result.blend=overlap;
        if (!pcm || !overlap || !result.validLoop() || search>2048 ||
            search>end-first-2*overlap || overlap>4096) return {};
        double best=1e30;
        for (unsigned shift=0;shift<=search;++shift) {
            double cost=0;
            for (unsigned i=0;i<overlap;++i) {
                const double d=at(first+shift+i)-at(end-overlap+i);
                cost+=d*d;
            }
            if (cost<best) {
                best=cost;
                result.loopStart=first+shift;
            }
        }
        return result;
    }

    // Worker only. Raw mono signed PCM16LE, already decoded by the host.
    // Centered Lanczos interpolation keeps source frame zero at packet zero.
    static std::vector<unsigned char> packet48(const unsigned char* pcm16,std::size_t bytes,unsigned hz) {
        if (!pcm16 || !bytes || bytes%2 || (hz!=16000 && hz!=24000 && hz!=48000) ||
            bytes>120u*hz) return {};
        const int count=int(bytes/2),factor=48000/int(hz);
        const unsigned frames=count*factor;
        std::vector<unsigned char> out(24+2*frames);
        std::memcpy(out.data(),"OSTFPCM1",8);
        for (unsigned i=0;i<4;++i) {
            out[8+i]=static_cast<unsigned char>(48000u>>(8*i));
            out[12+i]=static_cast<unsigned char>(frames>>(8*i));
        }
        constexpr int radius=8;
        double weights[3][2*radius]{};
        for (int phase=1;phase<factor;++phase) {
            double sum=0;
            for (int k=0;k<2*radius;++k) {
                const double x=3.141592653589793*(k+1-radius-double(phase)/factor);
                sum+=weights[phase][k]=std::sin(x)/x*std::sin(x/radius)/(x/radius);
            }
            for (auto& w:weights[phase]) w/=sum;
        }
        for (int i=0;i<count;++i) {
            auto dst=out.data()+24+2*i*factor;
            std::memcpy(dst,pcm16+2*i,2);
            for (int phase=1;phase<factor;++phase) {
                double value=0;
                for (int k=0;k<2*radius;++k) {
                    const auto p=pcm16+2*std::clamp(i+k+1-radius,0,count-1);
                    const int word=p[0]+256*p[1];
                    value+=weights[phase][k]*(word>=32768?word-65536:word);
                }
                const auto sample=std::uint16_t(std::clamp(std::lround(value),-32768L,32767L));
                dst[2*phase]=static_cast<unsigned char>(sample);
                dst[2*phase+1]=static_cast<unsigned char>(sample>>8);
            }
        }
        return out;
    }
    static VocalSample prepare(const unsigned char* p, std::size_t size, int key, bool baked) noexcept {
        if (!p || size < 26 || std::memcmp(p,"OSTFPCM1",8) || key<0 || key>127) return {};
        auto get = [p](int pos,int n) {
            std::uint64_t x=0;
            while (n) x=(x<<8)|p[pos+--n];
            return x;
        };
        const auto length=get(12,4), first=get(16,8);
        if (get(8,4)!=48000 || !length || length>2880000 || size!=24+2*length ||
            first>2147483647ULL*48000-length) return {};
        return {p+24,std::uint32_t(length),first,key,baked};
    }
    // Preserve the worker estimate without rounding the recording to a key.
    static VocalSample prepareTuned(const unsigned char* p,std::size_t size,double midi,bool baked) noexcept {
        if (!(midi>=0 && midi<=127)) return {};
        const int key=int(std::round(midi));
        auto sample=prepare(p,size,key,baked);
        if (sample.pcm) sample.rootOffset=midi-key;
        return sample;
    }
    // Worker only. Times come from the verified vocal-sustain/1 result.
    // Leave the onset, release and the packet's optional breaths outside the loop.
    VocalSample sustainVowel(std::uint64_t begin,std::uint64_t end) const noexcept {
        if (!pcm || begin<origin || end<=begin || end-origin>frames || end-begin<4800)
            return {};
        const auto n=unsigned(end-begin);
        const unsigned first=unsigned(begin-origin)+n/3;
        const unsigned last=unsigned(end-origin)-n/6;
        const unsigned overlap=std::min(480u,n/16);
        auto held=sustain(first,last,overlap,480);
        if (!held.pcm) return {};
        // Refuse silent spans, large energy jumps and inverted overlap phases.
        double x2=0, y2=0, xy=0;
        for (unsigned i=0;i<overlap;++i) {
            const double x=at(held.loopStart+i), y=at(last-overlap+i);
            x2+=x*x;
            y2+=y*y;
            xy+=x*y;
        }
        if (std::min(x2,y2)<overlap*1.e-8 || std::max(x2,y2)>4*std::min(x2,y2) ||
            xy<.5*std::sqrt(x2*y2)) return {};
        return held;
    }
    float at(double position) const noexcept {
        if (!pcm || position<0 || position>=frames) return 0;
        auto read = [this](unsigned i) {
            if (i>=frames) return 0;
            const int n=pcm[2*i]+256*pcm[2*i+1];
            return n>=32768 ? n-65536 : n;
        };
        const auto i=unsigned(position);
        const auto a=read(i);
        return float((a+(read(i+1)-a)*(position-i))/32768.);
    }
};

} // namespace ostf::singing
