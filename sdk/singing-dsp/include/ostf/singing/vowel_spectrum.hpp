// SPDX-License-Identifier: MIT
#pragma once
#include "vocal_sample.hpp"
#include <complex>
#include <stdexcept>
#include <utility>

namespace ostf::singing {
namespace detail {
struct VowelFrame {
    std::array<double,128> amplitude;
    double period,power,shape;
    unsigned limit=128;
};
struct VowelAnalysis {
    std::vector<VowelFrame> frames;
    std::array<std::complex<double>,128> phase;
};
inline VowelAnalysis analyzeVowel(const VocalSample& src,double sourceMidi,unsigned vowel,bool variable=false,unsigned evidenceEnd=0) {
    constexpr double tau=6.283185307179586;
    constexpr unsigned hop=480,bins=128;
    const unsigned length=src.frames-vowel;
    const double nominal=48000./(440.*std::exp2((sourceMidi-69.)/12.));
    using Complex=std::complex<double>;
    using Spectrum=std::array<double,bins>;
    std::array<Complex,bins> phase{};
    std::vector<VowelFrame> frames;
    double referencePower=0;
    unsigned voiced=0,examined=0;
    // Refine the known fundamental near each analysis frame by normalized
    // correlation. The contiguous search cannot jump to a subharmonic.
    for (unsigned at=0;at<length+hop;at+=hop) {
        const int maxLag=int(std::ceil(nominal*(variable?1.32:1.05)))+1;
        const bool inRange=!evidenceEnd || at<evidenceEnd-vowel;
        const unsigned limit=inRange && evidenceEnd ? evidenceEnd-vowel : length;
        const int center=std::clamp(int(at),2*maxLag,int(limit)-2*maxLag);
        auto correlation=[&](int lag) {
            double xy=0,xx=0,yy=0;
            for (int j=-maxLag;j<0;++j) {
                const double x=src.at(vowel+center+j),y=src.at(vowel+center+j+lag);
                xy+=x*y;xx+=x*x;yy+=y*y;
            }
            return xy/std::sqrt(std::max(1.e-18,xx*yy));
        };
        int lag=int(std::round(nominal));
        double best=-2;
        for (int i=int(nominal*(variable?.76:.95));i<maxLag;++i) {
            const double value=correlation(i);
            if (value>best) { best=value;lag=i; }
        }
        const double left=correlation(lag-1),right=correlation(lag+1);
        const double period=lag+std::clamp(.5*(right-left)/std::max(1.e-12,2*best-left-right),-.5,.5);
        const bool stable=best>.65 && (variable ? period>.76*nominal && period<1.32*nominal : std::abs(period/nominal-1)<.05);
        // Hann analysis over three local cycles. Project onto harmonics
        // below source Nyquist and retain a single coherent pulse phase.
        std::array<Complex,bins> coeff{};
        const unsigned count=std::min(bins,unsigned(std::ceil(period*.5)));
        double weight=0;
        for (int j=-int(1.5*period);j<=int(1.5*period);++j) {
            const double angle=tau*j/period;
            const double w=1+std::cos(angle/3);
            const Complex step=std::polar(1.,-angle);
            Complex signal=w*src.at(vowel+center+j);
            weight+=w;
            for (unsigned h=1;h<count;++h) {
                signal*=step;
                coeff[h]+=signal;
            }
        }
        Spectrum amplitude{};
        double power=0;
        for (unsigned h=1;h<count;++h) {
            amplitude[h]=2*std::abs(coeff[h])/weight;
            power+=amplitude[h]*amplitude[h];
        }
        // Keep the release spectra, but derive periodicity and phase only
        // from the requested voiced interval when one was supplied.
        if (inRange) ++examined;
        if (inRange && stable && power>1.e-8) {
            ++voiced;
            if (power>referencePower) {
                referencePower=power;
                for (unsigned h=1;h<bins;++h) {
                    const double mag=std::abs(coeff[h]);
                    phase[h]=mag>1.e-7 ? coeff[h]/mag*std::polar(1.,-tau*h*center/period)
                                       : Complex(0,-1);
                }
            }
        }
        const double shape=std::clamp(5*(1-amplitude[1]*amplitude[1]/std::max(power,1.e-12)),0.,1.);
        frames.push_back({amplitude,period,power,shape});
    }
    if (voiced*2<examined) throw std::invalid_argument("insufficient periodic vowel");
    return {std::move(frames),phase};
}
} // namespace detail

// Immutable after preparation. Borrow the original sample through player reset.
class VowelSpectrum {
public:
    enum class Entry { crossfade, splice, soft, stop, fricative };
private:
    Entry entry=Entry::crossfade;
    std::uint32_t seed=0;
    VocalSample source;
    unsigned onset;
    uint32_t scanEnd=0;
    double scanScale=1,progressLimit=1;
    bool traversal=false,smooth=false;
    uint32_t half=0;
    uint32_t stable=0,arrival=0,last=0;
    bool scanning(double age) const noexcept { return last || half || age<scanEnd; }
    double fundamental;
    detail::VowelAnalysis analysis;
    friend class VocalPlayer;
    friend class LiveFormantVoice;
    bool matches(const VocalSample& s) const noexcept {
        return source.pcm==s.pcm && source.frames==s.frames && source.origin==s.origin &&
            source.root==s.root && source.rootOffset==s.rootOffset && !s.includesAir &&
            source.loopStart==s.loopStart && source.loopEnd==s.loopEnd && source.blend==s.blend;
    }
    // Same envelope for the reference sum and the cached Fourier cycle.
    template<class Emit>
    double harmonics(double pos,double hz,double ceiling,Emit emit) const noexcept {
        const double index=(pos-onset)/480.;
        const auto i=std::min(size_t(index),analysis.frames.size()-2);
        const auto& a=analysis.frames[i];
        const auto& b=analysis.frames[i+1];
        const double t=std::min(1.,index-i);
        const auto mix=[t](double x,double y){return x+t*(y-x);};
        const double shape=mix(a.shape,b.shape);
        const double spacing=hz*mix(a.period,b.period)/48000.;
        const auto amplitude=[&](unsigned k){return mix(a.amplitude[k],b.amplitude[k]);};
        double power=0;
        const unsigned limit=std::max(a.limit,b.limit);
        for (unsigned h=1;h<128 && h*hz<ceiling;++h) {
            const double k=std::max(1.,h*spacing);
            if (k>=127 || (h>=limit && k>=limit)) break;
            const unsigned j=unsigned(k);
            const double lo=amplitude(j);
            const double fixed=lo+(amplitude(j+1)-lo)*(k-j);
            const double gain=(amplitude(h)*(1-shape)+fixed*shape)*
                std::min(1.,(ceiling-h*hz)/1000.);
            const auto& pulse=analysis.phase[h];
            emit(h,gain,pulse);
            power+=gain*gain;
        }
        return std::min(2.,std::sqrt(mix(a.power,b.power)/std::max(1.e-12,power)));
    }
    static constexpr unsigned size=512;
    using Wave=std::array<float,size>;
    using Bin=std::complex<float>;
    std::array<Bin,size/2> twiddle{};
    bool cycles,tracking;
    struct Cache {
        Wave table[2]{};
        double hz=0,base=0;
        unsigned steady=0,left=0;
        // Linear curve segment in host frames. Never advance the pitch
        // clock from these bounds. Only the envelope is interpolated.
        double target=0,endPos=0;
        unsigned stableTarget=0;
        uint32_t endAge=0;
        bool moving=false;
        static double at(const Wave& w,double phase) noexcept {
            const double p=phase*size;
            const unsigned i=unsigned(p);
            const double t=p-i;
            const double a=w[(i+size-1)%size],b=w[i%size],c=w[(i+1)%size],d=w[(i+2)%size];
            return b+.5*t*((c-a)+t*((2*a-5*b+4*c-d)+t*(3*(b-c)+d-a)));
        }
    };
    void build(Wave& wave,double pos,double hz,double ceiling) const noexcept {
        // Pack the even and odd samples into real and imaginary parts of
        // one unscaled inverse transform. The odd half has a one-sample
        // phase advance. There are no DC or Nyquist terms in the analysis.
        constexpr unsigned count=size/2;
        std::array<Bin,count> work{};
        auto reversed=[](unsigned h) {
            unsigned r=0;
            for (unsigned n=count;n>1;n/=2,h/=2) r=2*r+(h&1);
            return r;
        };
        const double scale=harmonics(pos,hz,ceiling,[&](unsigned h,double gain,const auto& pulse) {
            const Bin even(pulse*(.5*gain)),odd=even*twiddle[h];
            const Bin rotated(-odd.imag(),odd.real());
            work[reversed(h)]=even+rotated;
            work[reversed(count-h)]=std::conj(even-rotated);
        });
        for (unsigned half=1;half<count;half*=2) {
            const unsigned stride=size/(2*half);
            for (unsigned block=0;block<count;block+=2*half) {
                for (unsigned j=0;j<half;++j) {
                    const Bin a=work[block+j],b=work[block+j+half]*twiddle[j*stride];
                    work[block+j]=a+b;
                    work[block+j+half]=a-b;
                }
            }
        }
        for (unsigned i=0;i<count;++i) {
            wave[2*i]=float(work[i].real()*scale);
            wave[2*i+1]=float(work[i].imag()*scale);
        }
    }
    double render(double pos,double phase,double hz,double ceiling,Cache* cache=nullptr) const noexcept {
        if (pos<onset) return source.at(pos);
        double signal=0;
        // Repeated pitch only. Continuous curves and the first 8 samples
        // of each bend use the direct sum instead of rebuilding every sample.
        if (cycles && cache && !cache->moving && cache->hz!=hz) {
            cache->hz=hz;
            cache->steady=0;
        }
        if (cache && cache->moving) {
            const double a=Cache::at(cache->table[cache->left],phase);
            const double b=Cache::at(cache->table[1-cache->left],phase);
            signal=a+(b-a)*std::clamp((pos-cache->base)/(cache->endPos-cache->base),0.,1.);
        } else if (cycles && cache && cache->steady>=8) {
            constexpr unsigned hop=120;
            const double base=onset+hop*std::floor((pos-onset)/hop);
            if (cache->steady==8 || cache->base!=base) {
                if (cache->steady!=8 && cache->base+hop==base) cache->left^=1;
                else build(cache->table[cache->left],base,hz,ceiling);
                build(cache->table[1-cache->left],base+hop,hz,ceiling);
                cache->base=base;
                cache->steady=9;
            }
            const double a=Cache::at(cache->table[cache->left],phase);
            signal=a+(Cache::at(cache->table[1-cache->left],phase)-a)*(pos-base)/hop;
        } else {
            if (cycles && cache) ++cache->steady;
            const double angle=6.283185307179586*phase;
            const double x=std::cos(angle),y=std::sin(angle);
            double re=x,im=y;
            const double scale=harmonics(pos,hz,ceiling,[&](unsigned,double gain,const auto& pulse) {
                signal+=gain*(re*pulse.real()-im*pulse.imag());
                const double next=re*x-im*y;
                im=re*y+im*x;
                re=next;
            });
            signal*=scale;
        }
        if (entry==Entry::crossfade && onset && pos<onset+240) {
            const double f=(pos-onset)/240.,dry=source.at(pos);
            signal=dry+f*f*(3-2*f)*(signal-dry);
        }
        return signal;
    }
public:
    enum class Mode { direct, cached, tracking };
    Mode mode() const noexcept {
        return tracking ? Mode::tracking : cycles ? Mode::cached : Mode::direct;
    }
    enum class PeriodRange { fixed, variable };
    explicit VowelSpectrum(const VocalSample& sample,unsigned vowel,Mode mode=Mode::direct)
        : VowelSpectrum(PeriodRange::fixed,sample,vowel,mode) {}
    VowelSpectrum(PeriodRange range,const VocalSample& sample,unsigned vowel,Mode mode)
        : VowelSpectrum(range,sample,vowel,mode,Evidence{}) {}
private:
    struct Evidence { unsigned end=0; };
    VowelSpectrum(PeriodRange range,const VocalSample& sample,unsigned vowel,Mode mode,Evidence window)
        : source(sample),onset(vowel),fundamental(0),cycles(mode==Mode::cached || mode==Mode::tracking),tracking(mode==Mode::tracking) {
        if (range!=PeriodRange::fixed && range!=PeriodRange::variable)
            throw std::invalid_argument("spectrum period range");
        if (!cycles && mode!=Mode::direct) throw std::invalid_argument("spectrum mode");
        if (cycles) for (unsigned i=0;i<size/2;++i)
            twiddle[i]=Bin(std::polar(1.,6.283185307179586*i/size));
        const double midi=double(sample.root)+sample.rootOffset;
        if (!sample.pcm || !sample.blend || !sample.validLoop() || sample.includesAir ||
            vowel>=sample.loopStart || sample.frames>192000 || sample.frames-vowel<(range==PeriodRange::variable?2880u:4800u) ||
            !(std::abs(sample.rootOffset)<=.5 && midi>=36 && midi<=96))
            throw std::invalid_argument("recorded spectrum source");
        fundamental=440.*std::exp2((midi-69.)/12.);
        // A short isolated vowel still needs four complete search radii.
        if (range==PeriodRange::variable && sample.frames-vowel<4*(std::ceil(1.32*48000./fundamental)+1))
            throw std::invalid_argument("short vowel interval");
        if (window.end && (window.end>=sample.frames || window.end<vowel+2880 ||
                           window.end-vowel<4*(std::ceil(1.32*48000./fundamental)+1)))
            throw std::invalid_argument("invalid voiced evidence interval");
        analysis=detail::analyzeVowel(source,midi,vowel,range==PeriodRange::variable,window.end);
        // Only trim a contiguous high-frequency tail. Its total energy
        // must be at least 80 dB below the source frame. Keep a zero bin
        // at the edge for interpolation. Offline transposition stays exact.
        for (auto& f:analysis.frames) {
            double budget=f.power*1.e-8;
            while (f.limit>2) {
                double& value=f.amplitude[f.limit-1];
                if (value*value>budget) break;
                budget-=value*value;
                value=0;
                --f.limit;
            }
        }
    }
public:
    // Host-prepared duration from the attack, including the original prefix.
    // Slow the first spectral pass only. Subsequent loop and tail stay native.
    VowelSpectrum(const VocalSample& sample,unsigned vowel,Mode mode,uint32_t gate48)
        : VowelSpectrum(sample,vowel,mode) {
        const unsigned start=onset+240,edge=sample.loopEnd-sample.blend;
        if (gate48>edge && edge<=start) throw std::invalid_argument("no vowel sustain interval");
        if (gate48>edge) {
            scanEnd=gate48;
            scanScale=double(edge-start)/(gate48-start);
        }
    }
    // Open keyboard gate. The prefix and dry crossfade run at native
    // speed. Then move halfway to the loop blend in half48 source frames.
    struct Hold { uint32_t half48; };
    VowelSpectrum(const VocalSample& sample,unsigned vowel,Mode mode,Hold hold)
        : VowelSpectrum(sample,vowel,mode) {
        if (hold.half48<480 || sample.loopEnd-sample.blend<=onset+240)
            throw std::invalid_argument("invalid vowel hold");
        half=hold.half48;
    }
    // Absolute packet marker for the stable vowel, after the voiced
    // transition. A gate is measured from attack, half48 from arrival.
    // Optional last48 pins the envelope, independent of loop and tail.
    struct Opening {
        uint32_t stable48,gate48=0,half48=0,last48=0;
        Entry entry=Entry::crossfade;
        std::uint32_t seed=0;
    };
    VowelSpectrum(const VocalSample& sample,unsigned vowel,Mode mode,Opening timing)
        : VowelSpectrum(PeriodRange::fixed,sample,vowel,mode,timing) {}
    VowelSpectrum(PeriodRange range,const VocalSample& sample,unsigned vowel,Mode mode,Opening timing)
        : VowelSpectrum(range,sample,vowel,mode,Evidence{range==PeriodRange::variable?timing.last48:0}) {
        if (timing.entry<Entry::crossfade || timing.entry>Entry::fricative ||
            (timing.entry>=Entry::soft && onset))
            throw std::invalid_argument("invalid recorded entry");
        entry=timing.entry;
        seed=timing.seed;
        last=timing.last48;
        const unsigned edge=last ? last : source.loopEnd-source.blend;
        if (last>=source.frames) throw std::invalid_argument("vowel end outside packet");
        const auto gate=timing.gate48;
        stable=timing.stable48;
        half=timing.half48;
        if (stable<=onset+240 || stable>=edge || (half && (gate || half<480)) ||
            (gate && gate<onset+482))
            throw std::invalid_argument("invalid voiced transition");
        arrival=gate ? std::min(stable,onset+(gate-onset)/2) : stable;
        if (!half) {
            scanEnd=std::max(gate,arrival+(edge-stable));
            scanScale=double(edge-stable)/(scanEnd-arrival);
        }
    }
    // Worker-defined traversal of a fully voiced packet. Unlike Opening,
    // there is no unpitched prefix. The oscillator has an independent clock.
    struct Traversal {
        uint32_t first48,last48,duration48;
        bool ease=false;
        double stopAt=1;
    };
    VowelSpectrum(PeriodRange range,const VocalSample& sample,Mode mode,Traversal path)
        : VowelSpectrum(range,sample,0,mode) {
        if (path.first48>=path.last48 || path.last48>=sample.frames ||
            !path.duration48 || !(path.stopAt>0 && path.stopAt<=1))
            throw std::invalid_argument("invalid spectral traversal");
        traversal=true;
        smooth=path.ease;
        progressLimit=path.stopAt;
        stable=path.first48;
        last=path.last48;
        scanEnd=path.duration48;
    }
    uint32_t lastFrame48() const noexcept { return last; }
    uint32_t stableFrame48() const noexcept { return stable; }
    uint32_t arrivalFrame48() const noexcept { return arrival; }
    uint32_t holdHalf48() const noexcept { return half; }
    uint32_t sustainEnd48() const noexcept { return scanEnd; }
    // First-pass packet position in 48 kHz frames. Loop wrapping is separate.
    double sourceFrame(double elapsed48) const noexcept {
        if (traversal) {
            const double t=std::clamp(elapsed48/scanEnd,0.,progressLimit);
            return stable+(last-stable)*(smooth?t*t*(3.-2.*t):t);
        }
        if (elapsed48<=onset+240) return elapsed48;
        const double start=onset+240;
        if (stable && elapsed48<arrival)
            return start+(stable-start)*((elapsed48-start)/(arrival-start));
        const double anchor=stable ? stable : start;
        const double age=elapsed48-(stable ? arrival : start);
        if (half) {
            const double span=(last ? last : source.loopEnd-source.blend)-anchor;
            return anchor+span*(age/(age+half));
        }
        if (!scanEnd) return elapsed48;
        if (elapsed48>=scanEnd) {
            if (last) return last;
            return (elapsed48-scanEnd)+(source.loopEnd-source.blend);
        }
        return anchor+age*scanScale;
    }
    VowelSpectrum(const VowelSpectrum&)=delete;
    VowelSpectrum& operator=(const VowelSpectrum&)=delete;
};
} // namespace ostf::singing
