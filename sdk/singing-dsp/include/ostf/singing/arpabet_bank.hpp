// SPDX-License-Identifier: MIT
#pragma once
#include <map>
#include "kana_word.hpp"
#include "vocal_line.hpp"
#include "vocal_phone_timing.hpp"

namespace ostf::singing {

// A worker-side rendering proposal. The original reading is never replaced.
// Only approved proposals expose a playable projection and frame boundaries.
struct ArpabetMora {
    enum class Issue { ready, approval, language, alphabet, reading, onset, nucleus, timing, note };
    Issue issue;
    FormantLyric source{},ipa{};
    std::vector<std::string> tokens{};
    MelismaPlan plan{};
    PhoneAllocation timing{};
};

// Convert exactly one Japanese mora or an explicit IPA CV to a selected
// English inventory. Do not discard a distinct glide on a short gate.
inline ArpabetMora planArpabetMora(const FormantLyric& input,MelismaPlan::Note note,
        unsigned rate,unsigned frames,bool approve=false,const std::vector<unsigned>& written={}) {
    using I=ArpabetMora::Issue;
    using K=VocalPhoneTiming::Kind;
    ArpabetMora out{I::reading,input};
    if (input.language!="ja" && input.language!="ja-JP") { out.issue=I::language; return out; }
    if (input.alphabet.empty() && input.symbols.empty()) {
        const auto kana=kana_detail::reading(input);
        if (kana.issue!=KanaWord::Issue::ok || kana.units.size()!=1) return out;
        out.ipa=kana.render.syllables[0];
    } else {
        if (input.alphabet!="ipa") { out.issue=I::alphabet; return out; }
        out.ipa=input;
    }
    const auto& symbols=out.ipa.symbols;
    if (symbols.empty() || symbols.size()>3) return out;
    if ((rate!=44100 && rate!=48000 && rate!=96000) || !frames || frames>rate*60) {
        out.issue=I::timing; return out;
    }
    const bool nasal=symbols.size()==1 && symbols[0]=="ɴ";
    K onset=K::vowel;
    bool glide=false;
    if (nasal) out.tokens.push_back("NG");
    else {
        if (symbols.size()>1) {
            std::string head=symbols[0],medial;
            if (symbols.size()==3) {
                medial=symbols[1];
                if (medial!="j" && medial!="w") return out;
            } else if (head.size()>2) {
                const auto tail=head.substr(head.size()-2);
                if (tail=="ʲ" || tail=="ʷ") {
                    medial=tail=="ʲ"?"j":"w";
                    head.resize(head.size()-2);
                }
            }
            struct Pair { const char *ipa,*arpabet; };
            constexpr Pair consonants[]={{"s","S"},{"k","K"},{"ɡ","G"},{"z","Z"},{"t","T"},
                {"d","D"},{"n","N"},{"h","HH"},{"ç","HH"},{"b","B"},{"p","P"},{"m","M"},
                {"ɾ","R"},{"j","Y"},{"w","W"},{"ɕ","SH"},{"d͡ʑ","JH"},{"t͡ɕ","CH"},
                {"t͡s","T"},{"ɸ","F"},{"v","V"}};
            for (const auto& c:consonants) if (head==c.ipa) out.tokens.push_back(c.arpabet);
            if (out.tokens.empty()) { out.issue=I::onset; return out; }
            onset=head=="s" || head=="ɕ" || head=="h" || head=="ç" || head=="ɸ" ?
                K::fricative : head=="m" || head=="n" ? K::sonorant : K::consonant;
            glide=!medial.empty() && !(head=="w" && medial=="w");
            if (glide) out.tokens.push_back(medial=="j"?"Y":"W");
        }
        const auto& v=symbols.back();
        const char* body=v=="a"?"AA":v=="i"?"IY":v=="ɯ"?"UW":v=="e"?"EH":v=="o"?"AO":nullptr;
        if (!body) { out.issue=I::nucleus; return out; }
        out.tokens.push_back(body);
    }
    auto edges=written;
    if (edges.empty()) {
        edges.push_back(0);
        if (!nasal) {
            VocalPhoneTiming clock;
            const auto ms=std::min(16383u,std::max(1u,unsigned(std::lround(1000.*frames/rate))));
            if (!clock.mora(rate,ms,onset,glide) || clock.count()!=out.tokens.size()) {
                out.issue=I::timing; return out;
            }
            unsigned elapsed=0;
            for (unsigned i=1;i<clock.count();++i) {
                elapsed+=clock.segment(i-1).ms;
                edges.push_back(unsigned(std::lround(double(elapsed)*rate/1000)));
            }
        }
        edges.push_back(frames);
    }
    auto timing=planPhoneFrames(rate,frames,std::vector<PhoneAllocation::Part>(
        out.tokens.size(),{PhoneAllocation::Kind::vowel}),edges);
    if (timing.issue!=PhoneAllocation::Issue::none) { out.issue=I::timing; return out; }
    FormantLyric projection{input.text,input.pronunciation,"en","arpabet",out.tokens};
    auto plan=planMelisma(projection,unsigned(out.tokens.size()-1),{std::move(note)});
    if (plan.issue!=MelismaPlan::Issue::none) { out.issue=I::note; return out; }
    if (!approve) { out.issue=I::approval; return out; }
    out.plan=std::move(plan);
    out.timing=std::move(timing);
    out.issue=I::ready;
    return out;
}

// A single host-authorized singer. Entries own immutable copies of the
// packets and all worker-prepared analysis. No ambient default bank.
class ArpabetBank {
public:
    enum class Issue { added, duplicate, symbol, packet, tuning, spectrum };
private:
    struct Entry {
        std::vector<unsigned char> packet;
        std::unique_ptr<VowelSpectrum> spectrum;
        VocalLine::Sound sound;
    };
    std::map<std::string,std::unique_ptr<Entry>,std::less<>> entries;
    std::string identity,revision;
    static bool tracksPitch(const std::string& symbol,bool vowel) noexcept {
        return vowel || symbol=="L" || symbol=="M" || symbol=="N" || symbol=="NG";
    }
    static std::optional<double> measure(const std::vector<float>& x,int start,int hz) {
        const int stride=hz/8000,lo=10,hi=8000/65;
        const int n=std::min(416,(int(x.size())-start)/stride-hi-1);
        if (n<hi) return {};
        double corr[hi+1]{},energy=0,sum=0;
        for (int i=0;i<n;++i) {
            const double a=x[start+i*stride];
            energy+=a*a;
            sum+=a;
        }
        if (energy-sum*sum/n<=1e-12) return {};
        double best=0;
        for (int lag=lo;lag<=hi;++lag) {
            double cross=0,power=0;
            for (int i=0;i<n;++i) {
                const double b=x[start+(i+lag)*stride];
                cross+=x[start+i*stride]*b;
                power+=b*b;
            }
            corr[lag]=cross/std::sqrt(energy*power+1e-18);
            best=std::max(best,corr[lag]);
        }
        for (int lag=lo+1;lag<hi;++lag) {
            const double a=corr[lag-1],v=corr[lag],b=corr[lag+1];
            if (v<std::max(.62,.93*best) || v<=a || v<b) continue;
            const double period=(lag+.5*(a-b)/(a-2*v+b))*stride;
            return 69+12*std::log2((hz/period)/440.);
        }
        return {};
    }

public:
    ArpabetBank(std::string id,std::string version) : identity(std::move(id)),revision(std::move(version)) {
        if (identity.empty() || revision.empty() || identity.find('\0')!=std::string::npos ||
            revision.find('\0')!=std::string::npos) throw std::invalid_argument("invalid bank identity");
    }
    const std::string& id() const noexcept { return identity; }
    const std::string& version() const noexcept { return revision; }

    enum class PitchPolicy { consistent, quarter };
    struct Measurement {
        Issue issue;
        std::optional<double> root{};
        unsigned measured=0,agreeing=0;
    };

    // Worker only. Measure before conversion so interpolation cannot change the chosen peak.
    Measurement addMeasured(const std::string& symbol,const unsigned char* pcm16,
                            std::size_t bytes,unsigned hz,PitchPolicy policy=PitchPolicy::consistent) {
        if (entries.count(symbol)) return {Issue::duplicate};
        const bool vowel=word_detail::contains(word_detail::vowels,symbol);
        if (!vowel && !word_detail::contains(word_detail::consonants,symbol)) return {Issue::symbol};
        if (policy!=PitchPolicy::consistent && policy!=PitchPolicy::quarter) return {Issue::tuning};
        if (!pcm16 || (hz!=16000 && hz!=24000 && hz!=48000) || !bytes || bytes%2 || bytes>8u*hz)
            return {Issue::packet};
        const int count=int(bytes/2);
        std::vector<float> x(count);
        for (int i=0;i<count;++i) {
            const int v=pcm16[2*i]+256*pcm16[2*i+1];
            x[i]=float(v>=32768?v-65536:v)/32768;
        }
        const auto bounds=std::minmax_element(x.begin(),x.end());
        if (*bounds.first==*bounds.second) return {Issue::packet};
        Measurement result{Issue::tuning};
        if (tracksPitch(symbol,vowel)) {
            if (count<int(hz*60/1000)) return {Issue::packet};
            result.root=measure(x,count/4,int(hz));
            if (!result.root) return result;
            result.measured=result.agreeing=1;
            for (int percent:{5,12,45,50,55}) {
                const auto other=measure(x,count*percent/100,int(hz));
                if (!other) continue;
                ++result.measured;
                if (std::abs(*other-*result.root)<=2) ++result.agreeing;
            }
            if (policy==PitchPolicy::consistent &&
                (result.agreeing<2 || result.agreeing!=result.measured)) return result;
        }
        const auto packet=VocalSample::packet48(pcm16,bytes,hz);
        result.issue=add(symbol,packet.data(),packet.size(),result.root);
        return result;
    }

    Issue add(const std::string& symbol,const unsigned char* packet,std::size_t bytes,
              std::optional<double> root=std::nullopt) {
        if (entries.count(symbol)) return Issue::duplicate;
        const bool vowel=word_detail::contains(word_detail::vowels,symbol);
        if (!vowel && !word_detail::contains(word_detail::consonants,symbol)) return Issue::symbol;
        const bool pitched=tracksPitch(symbol,vowel);
        const auto raw=VocalSample::prepare(packet,bytes,0,false);
        if (!raw.pcm || raw.origin || raw.frames>192000) return Issue::packet;
        if (pitched && (!root || !(*root>=36 && *root<=96))) return Issue::tuning;
        if (!pitched && root) return Issue::tuning;
        auto entry=std::make_unique<Entry>();
        entry->packet.assign(packet,packet+bytes);
        auto& sound=entry->sound;
        sound.sample=VocalSample::prepareTuned(entry->packet.data(),bytes,root.value_or(0),false);
        sound.mode=VocalLine::Mode::timed;
        sound.join=vowel?VocalLine::Join::vowel:
            pitched?VocalLine::Join::sonorant:VocalLine::Join::consonant;
        if (pitched) {
            auto& sample=sound.sample;
            if (sample.frames<2880) return Issue::packet;
            sample.loopStart=sample.frames/3;
            sample.loopEnd=sample.frames-1;
            sample.blend=480;
            const auto start=unsigned(sample.frames*(vowel?.10:.13));
            const auto end=unsigned(sample.frames*(vowel?.86:.83));
            try {
                entry->spectrum=std::make_unique<VowelSpectrum>(VowelSpectrum::PeriodRange::variable,
                    sample,VowelSpectrum::Mode::tracking,
                    VowelSpectrum::Traversal{start,end,vowel?11520u:1200u,vowel});
            } catch (const std::invalid_argument&) { return Issue::spectrum; }
            sound.spectrum=entry->spectrum.get();
            sound.mode=VocalLine::Mode::traversal;
        }
        entries.emplace(symbol,std::move(entry));
        return Issue::added;
    }
    bool resolve(std::string_view symbol,VocalLine::Sound& out) const noexcept {
        const auto i=entries.find(symbol);
        if (i==entries.end()) return false;
        out=i->second->sound;
        return true;
    }
    bool operator()(unsigned,const VocalLine::Gate& gate,unsigned index,VocalLine::Sound& out) const noexcept {
        if (!gate.plan || gate.plan->issue!=MelismaPlan::Issue::none ||
            gate.row>=gate.plan->rows.size() || gate.plan->source.alphabet!="arpabet") return false;
        const auto& src=gate.plan->source;
        if (src.language!="en" && src.language!="en-US" && src.language!="en-GB") return false;
        const auto& tokens=gate.plan->rows[gate.row].symbols;
        if (index>=tokens.size() || !resolve(tokens[index],out)) return false;
        if (out.join==VocalLine::Join::vowel) out.stress=gate.plan->stress;
        return true;
    }
};
} // namespace ostf::singing
