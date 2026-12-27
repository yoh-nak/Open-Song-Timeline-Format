// SPDX-License-Identifier: MIT
#pragma once
#include "vocal_player.hpp"
#include <memory>
#include <stdexcept>
#include <string>
#include <string_view>
#include <vector>

namespace ostf::singing {

// Structured host input, not a bank file parser. The host authenticates its
// own resources. Rows follow formant-bank/1, with explicit timbre controls.
struct FormantBank {
    std::string singer, singerVersion, bank, bankVersion;
    struct Row { std::string ipa; std::array<int,3> hz; };
    std::vector<Row> vowels;
    double scale=1, slope=1;
};

class FormantInstrument {
    friend class FormantSyllable;
    static constexpr unsigned first=36, last=96;
    static constexpr std::array<std::string_view,9> symbols{
        "a","i","u","e","o","\xc9\xaf","\xc9\x91","y","\xc9\x9b"};
    struct Tone {
        std::vector<unsigned char> pcm;
        unsigned period=0;
        double correction=0;
    };
    FormantBank identity;
    std::array<std::vector<Tone>,symbols.size()> tones;
    // Separate from formant-bank/1 vowel rows. IPA U+0274 is a nucleus.
    static constexpr std::string_view nasal="\xc9\xb4";
    std::vector<Tone> nasals;
    std::array<std::vector<Tone>,2> nasalTargets;
    FormantInstrument()=default;

    static bool validId(const std::string& id) {
        if (id.empty() || id.size()>96) return false;
        for (unsigned i=0;i<id.size();++i) {
            const char c=id[i];
            if ((c>='0' && c<='9') || (c>='A' && c<='Z') || (c>='a' && c<='z')) continue;
            if (!i || (c!='.' && c!='_' && c!='-')) return false;
        }
        return true;
    }

    struct Tract {
        std::array<int,3> closed;
        double center,width,depth;
        double level,hold;
    };
    // SDK _singing._spectrum, with optional closure and dip. Use an integral
    // cycle count per loop and compensate for the rounded length at playback.
    static Tone synthesize(const FormantBank::Row& row,int key,double scale,double slope,
                           const Tract* tract=nullptr,double opening=1.,double amplitude=1.) {
        if (tract && !tract->depth) slope+=.85*(1-opening);
        constexpr double tau=6.28318530717958647692;
        constexpr double widths[]={110,155,210}, levels[]={1,.67,.4};
        const double hz=440*std::exp2((key-69)/12.);
        const unsigned cycles=unsigned(std::ceil(hz*.04));
        Tone tone;
        tone.period=unsigned(std::round(48000.*cycles/hz));
        tone.correction=12*std::log2(48000.*cycles/(tone.period*hz));
        std::vector<double> wave(tone.period);
        double total=0;
        for (unsigned k=1;k<=48 && k*hz<=10000;++k) {
            double gain=.14;
            for (unsigned j=0;j<3;++j) {
                const double peak=tract
                    ? tract->closed[j]+opening*(row.hz[j]-tract->closed[j]) : row.hz[j];
                const double z=(k*hz-peak*scale)/widths[j];
                gain+=levels[j]*std::exp(-.5*z*z);
            }
            double w=gain/std::pow(double(k),slope);
            if (tract && tract->depth) {
                const double z=(k*hz-tract->center*scale)/tract->width;
                w*=1-tract->depth*(1-opening)*std::exp(-.5*z*z);
            }
            total+=w;
            const double angle=tau*k*cycles/tone.period;
            const double twice=2*std::cos(angle);
            double prev=0,cur=std::sin(angle);
            for (unsigned i=1;i<tone.period;++i) {
                wave[i]+=w*cur;
                const double next=twice*cur-prev;
                prev=cur;
                cur=next;
            }
        }
        constexpr unsigned blend=144, release=1440;
        tone.pcm.resize(2*(tone.period+blend+release));
        for (unsigned i=0;i<tone.pcm.size()/2;++i) {
            const double t=std::min(1.,double(tone.pcm.size()/2-1-i)/(release-1));
            const double level=t*t*(3-2*t);
            const auto value=std::uint16_t(std::lround(24576*amplitude*level*wave[i%tone.period]/total));
            tone.pcm[2*i]=value&255;
            tone.pcm[2*i+1]=value>>8;
        }
        return tone;
    }

public:
    enum class Result { ok, invalidMidi, unsupportedPhone, keyOutsideBank };
    FormantInstrument(const FormantInstrument&)=delete;
    FormantInstrument& operator=(const FormantInstrument&)=delete;

    // Worker thread only. Do not release a previous bank while its voices play.
    static std::unique_ptr<FormantInstrument> prepare(const FormantBank& bank) {
        if (!validId(bank.singer) || !validId(bank.singerVersion) ||
            !validId(bank.bank) || !validId(bank.bankVersion) ||
            !(bank.scale>=.8 && bank.scale<=1.2 && bank.slope>=.8 && bank.slope<=1.5) ||
            bank.vowels.size()<5 || bank.vowels.size()>symbols.size())
            throw std::invalid_argument("invalid formant bank");
        std::array<const FormantBank::Row*,symbols.size()> rows{};
        for (const auto& row:bank.vowels) {
            const auto it=std::find(symbols.begin(),symbols.end(),row.ipa);
            const auto& f=row.hz;
            if (it==symbols.end() || rows[it-symbols.begin()] ||
                f[0]<180 || f[0]>1100 || f[1]<550 || f[1]>3300 ||
                f[2]<1600 || f[2]>4500 || f[1]-f[0]<100 || f[2]-f[1]<100)
                throw std::invalid_argument("invalid or duplicate IPA formants");
            rows[it-symbols.begin()]=&row;
        }
        for (unsigned i=0;i<5;++i)
            if (!rows[i]) throw std::invalid_argument("missing required IPA vowel");
        std::unique_ptr<FormantInstrument> result(new FormantInstrument);
        result->identity=bank;
        for (unsigned i=0;i<rows.size();++i) if (rows[i]) {
            auto& lane=result->tones[i];
            lane.reserve(last-first+1);
            for (int key=int(first);key<=int(last);++key)
                lane.push_back(synthesize(*rows[i],key,bank.scale,bank.slope));
        }
        // SDK _NASAL_TARGETS neutral mora. No implied adjacent vowel.
        constexpr Tract closed{{285,1190,2310},830,260,.87,1,0};
        const FormantBank::Row nucleus{std::string(nasal),closed.closed};
        result->nasals.reserve(last-first+1);
        for (int key=int(first);key<=int(last);++key)
            result->nasals.push_back(synthesize(nucleus,key,bank.scale,bank.slope+.38,
                                                &closed,0.,.67));
        // Same clock, phase and gain as the neutral nasal.
        constexpr Tract targets[]={{{255,900,2180},760,260,.91,1,0},
                                   {{290,1580,2180},1050,240,.85,1,0}};
        for (unsigned i=0;i<2;++i) {
            auto& lane=result->nasalTargets[i];
            lane.reserve(last-first+1);
            for (int key=int(first);key<=int(last);++key)
                lane.push_back(synthesize(nucleus,key,bank.scale,bank.slope+.38,
                                          &targets[i],0.,.67));
        }
        return result;
    }
    const FormantBank& bank() const noexcept { return identity; }
    static bool recognizesNucleus(std::string_view ipa) noexcept {
        return ipa==nasal || std::find(symbols.begin(),symbols.end(),ipa)!=symbols.end();
    }

    // Audio thread. Only positive note-ons require an explicit IPA vowel or nasal.
    // No allocation or fallback. Failure leaves out unchanged.
    Result midi(VocalEvent& out,unsigned offset,unsigned status,unsigned a,unsigned b,
                std::string_view ipa={},float bendRange=2) const noexcept {
        if (status>255 || a>127 || b>127) return Result::invalidMidi;
        VocalSample sample{};
        if ((status>>4)==9 && b) {
            if (a<first || a>last) return Result::keyOutsideBank;
            const auto it=std::find(symbols.begin(),symbols.end(),ipa);
            if (ipa!=nasal && (it==symbols.end() || tones[it-symbols.begin()].empty()))
                return Result::unsupportedPhone;
            const auto& tone=(ipa==nasal ? nasals : tones[it-symbols.begin()])[a-first];
            sample={tone.pcm.data(),unsigned(tone.pcm.size()/2),0,int(a),false,
                    0,tone.period+144,144,tone.correction};
        }
        return vocalMidi(out,offset,status,a,b,sample,bendRange)
               ? Result::ok : Result::invalidMidi;
    }
};
} // namespace ostf::singing
