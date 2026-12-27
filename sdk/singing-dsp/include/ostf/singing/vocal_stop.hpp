// SPDX-License-Identifier: MIT
#pragma once
#include "formant_syllable.hpp"
#include <string_view>
#include <optional>

namespace ostf::singing {

// Worker-only finite voiced stop or unvoiced consonant. The host confirms the isolated release
// window and the recording identity. There is no vowel or sustain loop.
class VocalStop {
    std::vector<unsigned char> pcm;
    unsigned root=0;
public:
    enum class Issue { applied, phone, key, duration, window, silent, context };
    struct Burst {
        VocalSample source;
        unsigned begin,end,boundary; // 48 kHz, end exclusive
        std::string_view onset;
        bool sustainNasal=false; // opt-in for a pitched M/N region, borrowed through playback
        std::optional<double> nasalRoot{};
    };
    VocalSample sample() const noexcept {
        if (pcm.empty()) return {};
        return {pcm.data(),uint32_t(pcm.size()/2),0,int(root),false};
    }

    // Worker only. Stops end on the requested boundary. Sustained noise
    // repeats only inside the approved interval with a short crossfade.
    Issue prepareUnvoiced(std::string_view phone,unsigned key,unsigned frames,const Burst& burst) {
        if (!unvoiced(phone) || burst.onset!=phone) return Issue::phone;
        if (key<36 || key>96) return Issue::key;
        if (frames<480 || frames>14400) return Issue::duration;
        const auto& s=burst.source;
        if (!s.pcm || s.origin || s.includesAir || s.frames>192000 ||
            burst.begin>=burst.end || burst.end>burst.boundary || burst.boundary>s.frames ||
            (s.blend && burst.boundary>s.loopStart)) return Issue::window;
        const auto n=burst.end-burst.begin;
        if (n<144 || n>14400) return Issue::window;
        const unsigned length=plosive(phone)?std::min(frames,n):frames;
        const unsigned fade=std::min(240u,n/4);
        std::vector<unsigned char> next(2*frames);
        double energy=0;
        const auto read=[&](unsigned i){return double(s.at(burst.begin+i));};
        for (unsigned i=0;i<length;++i) {
            double value;
            if (length<n) {
                // Low-pass the shortened interval and never sample the vowel.
                const double ratio=double(n)/length;
                const double pos=(i+.5)*ratio-.5;
                const double radius=8*ratio;
                double sum=0,weight=0;
                for (int j=std::max(0,int(std::ceil(pos-radius)));
                     j<=std::min(int(n)-1,int(pos+radius));++j) {
                    const double z=3.141592653589793*(j-pos)/ratio;
                    const double w=(z==0?1.:std::sin(z)/z)*(1+std::cos(z/8));
                    sum+=w*read(unsigned(j));weight+=w;
                }
                value=sum/weight;
            } else {
                const auto j=i<n?i:fade+(i-n)%(n-fade);
                value=read(j);
                if (length>n && j>=n-fade) {
                    const auto k=j-(n-fade);
                    const double mix=FormantSyllable::smooth(double(k)/(fade-1));
                    value+=mix*(read(k)-value);
                }
            }
            value*=FormantSyllable::smooth(double(i)/std::min(48u,length/4))*
                   FormantSyllable::smooth(double(length-1-i)/std::min(144u,length/4));
            energy+=value*value;
            const auto word=uint16_t(std::clamp(std::lround(value*32768),-32768L,32767L));
            const auto at=2*(frames-length+i);
            next[at]=uint8_t(word);next[at+1]=uint8_t(word>>8);
        }
        if (energy<length*1.e-8) return Issue::silent;
        pcm.swap(next);root=key;
        return Issue::applied;
    }

    Issue synthesizeUnvoiced(const FormantInstrument& bank,std::string_view phone,
                             std::string_view nucleus,unsigned key,unsigned frames,uint32_t seed) {
        if (!unvoiced(phone)) return Issue::phone;
        if (key<36 || key>96) return Issue::key;
        if (frames<480 || frames>14400) return Issue::duration;
        const auto& spec=bank.bank();
        auto row=std::find_if(spec.vowels.begin(),spec.vowels.end(),
                              [&](const auto& v){return v.ipa==nucleus;});
        if (row==spec.vowels.end()) return Issue::context;
        FormantSyllable release;
        release.boundary=plosive(phone)?std::min(864u,frames):frames;
        release.pcm.resize(2*release.boundary);
        const unsigned closed=release.onset(phone,*row,spec.scale,seed);
        VocalSample source{release.pcm.data(),release.boundary,0,int(key),false};
        return prepareUnvoiced(phone,key,frames,
            {source,plosive(phone)?closed:0,release.boundary,release.boundary,phone});
    }
private:
    static bool plosive(std::string_view phone) noexcept {
        return phone=="p" || phone=="t" || phone=="k";
    }
    static bool unvoiced(std::string_view phone) noexcept {
        return plosive(phone) || phone=="s" || phone=="ɕ" || phone=="h" ||
               phone=="ç" || phone=="ɸ" || phone=="t͡s" || phone=="t͡ɕ";
    }
public:
    // Explicit generated release. The nucleus selects a tract response only.
    // No vowel samples or attack recording are consumed.
    Issue synthesize(const FormantInstrument& bank,std::string_view phone,
                     std::string_view nucleus,unsigned key,unsigned frames,uint32_t seed) {
        if (phone!="b" && phone!="d" && phone!="ɡ") return Issue::phone;
        if (key<36 || key>96) return Issue::key;
        if (frames<480 || frames>14400) return Issue::duration;
        const auto& spec=bank.bank();
        auto row=std::find_if(spec.vowels.begin(),spec.vowels.end(),
                              [&](const auto& v){return v.ipa==nucleus;});
        if (row==spec.vowels.end()) return Issue::context;
        FormantSyllable release;
        release.boundary=std::min(672u,frames/2);
        release.pcm.resize(2*release.boundary);
        const unsigned begin=release.onset(phone,*row,spec.scale,seed);
        const unsigned end=std::min(release.boundary,begin+frames/3);
        VocalSample sample{release.pcm.data(),release.boundary,0,int(key),false};
        return prepare(phone,key,frames,{sample,begin,end,release.boundary,phone});
    }

    Issue prepare(std::string_view phone,unsigned key,unsigned frames,const Burst& burst) {
        if ((phone!="b" && phone!="d" && phone!="ɡ") || burst.onset!=phone) return Issue::phone;
        if (key<36 || key>96) return Issue::key;
        if (frames<480 || frames>14400) return Issue::duration;
        const auto& s=burst.source;
        if (!s.pcm || s.origin || s.includesAir || s.frames>192000 ||
            burst.begin>=burst.end || burst.end>burst.boundary || burst.boundary>s.frames ||
            (s.blend && burst.boundary>s.loopStart)) return Issue::window;
        const auto count=burst.end-burst.begin;
        if (count<48 || count>std::min(480u,frames/3)) return Issue::window;
        const auto close=frames-count;
        std::vector<unsigned char> next(2*frames);
        auto put=[&](unsigned i,double value) {
            const auto word=uint16_t(std::lround(32767*value));
            next[2*i]=uint8_t(word);next[2*i+1]=uint8_t(word>>8);
        };
        auto envelope=[](unsigned i,unsigned length,unsigned edge) {
            const double t=std::min(1.,double(std::min(i,length-1-i))/edge);
            return t*t*(3-2*t);
        };
        const double step=6.283185307179586*440*std::exp2((int(key)-69)/12.)/48000;
        for (unsigned i=0;i<close;++i)
            put(i,.14*std::sin(i*step)*envelope(i,close,144));
        double energy=0;
        for (unsigned i=0;i<count;++i) {
            const double value=s.at(burst.begin+i)*envelope(i,count,std::min(48u,count/4));
            energy+=value*value;
            put(close+i,.75*value);
        }
        if (energy<count*1.e-8) return Issue::silent;
        pcm.swap(next);
        root=key;
        return Issue::applied;
    }
};
} // namespace ostf::singing
