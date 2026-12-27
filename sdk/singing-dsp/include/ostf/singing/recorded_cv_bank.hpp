// SPDX-License-Identifier: MIT
#pragma once
#include "recorded_mora.hpp"
#include <map>

namespace ostf::singing {

// Worker-owned inventory for a single singer and revision. Hosts authenticate
// and decode files. No lookup ever walks into another singer's inventory.
class RecordedCVBank {
public:
    enum class Issue { added, duplicate, reading, format, timing, silent, analysis, limit };
    struct Region {
        double offsetMs=0,consonantMs=0,cutoffMs=0;
    };
    struct Result {
        Issue issue;
        unsigned first=0,end=0; // selected source frames after leading trim
        unsigned protected48=0;
        bool capped=false;
        RecordedArticulation::Issue analysis=RecordedArticulation::Issue::packet;
    };
private:
    using Key=std::pair<std::string,std::string>;
    struct Clip {
        std::vector<unsigned char> data;
        RecordedArticulation markers;
    };
    std::map<Key,std::unique_ptr<Clip>> clips;
    std::string singer,revision;
    unsigned total=0;
    static bool loanword(const FormantLyric& alias) {
        if (!alias.alphabet.empty() || !alias.symbols.empty()) return false;
        const auto& text=alias.pronunciation?*alias.pronunciation:alias.text;
        return text=="うぉ" || text=="ウォ" || text=="うォ" || text=="ウぉ";
    }
    static bool keyFor(const FormantLyric& alias,Key& key) {
        if (alias.language!="ja" && alias.language!="ja-JP") return false;
        auto phones=alias.symbols;
        if (alias.alphabet.empty() && phones.empty()) {
            const auto word=kana_detail::reading(alias);
            if (word.issue!=KanaWord::Issue::ok || word.units.size()!=1 ||
                word.units.front().morae!=1 || word.units.front().closureAfter) return false;
            phones=word.render.syllables.front().symbols;
        } else if (alias.alphabet!="ipa") return false;
        if (phones.empty() || phones.size()>2) return false;
        for (const auto& token:phones)
            if (token.empty() || token.size()>64 || token.find('\0')!=std::string::npos) return false;
        key={phones.size()==2?phones[0]:"",phones.back()};
        if (loanword(alias)) key.first="wʷ";
        return true;
    }
    Result store(const Key& key,std::vector<unsigned char> packet,Result r) {
        auto entry=std::make_unique<Clip>();
        entry->data=std::move(packet);
        const auto& data=entry->data;
        const auto m=RecordedArticulation::analyze(data.data(),data.size(),r.protected48);
        r.analysis=m.issue;
        if (m.issue!=RecordedArticulation::Issue::none) {
            r.issue=m.issue==RecordedArticulation::Issue::silent?Issue::silent:Issue::analysis;
            return r;
        }
        if (m.sample.frames>16u*1024*1024-total) { r.issue=Issue::limit; return r; }
        entry->markers=m;
        clips.emplace(key,std::move(entry));
        total+=m.sample.frames;
        r.issue=Issue::added;
        return r;
    }
public:
    RecordedCVBank(std::string id,std::string version):singer(std::move(id)),revision(std::move(version)) {
        if (singer.empty() || revision.empty() || singer.find('\0')!=std::string::npos ||
            revision.find('\0')!=std::string::npos) throw std::invalid_argument("invalid CV bank identity");
    }
    const std::string& id() const noexcept { return singer; }
    const std::string& version() const noexcept { return revision; }
    std::size_t size() const noexcept { return clips.size(); }
    // Require this alias, without the ordinary loanword fallback.
    CVRecording exact(const FormantLyric& alias) const {
        Key key;
        if (!keyFor(alias,key)) return {};
        const auto found=clips.find(key);
        if (found==clips.end()) return {};
        const auto& clip=*found->second;
        return {clip.data.data(),clip.data.size(),clip.markers};
    }
    CVRecording operator()(const std::string& head,const std::string& vowel,const FormantLyric& alias) const {
        auto found=clips.end();
        if (head=="w" && vowel=="o" && loanword(alias)) found=clips.find({"wʷ","o"});
        if (found==clips.end()) found=clips.find({head,vowel});
        if (found==clips.end()) return {};
        const auto& clip=*found->second;
        return {clip.data.data(),clip.data.size(),clip.markers};
    }
    // Already bounded, local-origin OSTFPCM1. No trim or resampling.
    Result addPacket(const FormantLyric& alias,const unsigned char* packet,std::size_t bytes,
                     unsigned protected48=0) {
        Key key;
        if (!keyFor(alias,key)) return {Issue::reading};
        if (clips.count(key)) return {Issue::duplicate};
        const auto sample=VocalSample::prepare(packet,bytes,0,false);
        if (!sample.pcm || sample.origin || sample.frames<3600 || sample.frames>192000)
            return {Issue::format};
        return store(key,{packet,packet+bytes},{Issue::analysis,0,sample.frames,protected48});
    }
    // Decoded mono frames. A negative cutoff denotes length from offset.
    Result add(const FormantLyric& alias,const float* mono,unsigned frames,unsigned hz,Region region) {
        return addFrames(alias,frames,hz,region,[mono](unsigned start,unsigned) {
            return mono?mono+start:nullptr;
        },mono!=nullptr);
    }
private:
    friend class CVBankImport;
    template<class Read>
    Result addFrames(const FormantLyric& alias,unsigned frames,unsigned hz,Region region,
                     Read read,bool available=true) {
        Key key;
        if (!keyFor(alias,key)) return {Issue::reading};
        if (clips.count(key)) return {Issue::duplicate};
        if (!available || !frames || hz<8000 || hz>192000) return {Issue::format};
        const auto& r=region;
        if (!(r.offsetMs>=0 && r.offsetMs<=3600000 && r.consonantMs>=0 &&
              r.consonantMs<=3500 && std::abs(r.cutoffMs)<=3600000)) return {Issue::timing};
        const unsigned start=unsigned(hz*r.offsetMs/1000);
        const unsigned cut=unsigned(hz*std::abs(r.cutoffMs)/1000);
        if (start>=frames || (r.cutoffMs>=0 && cut>frames-start)) return {Issue::timing};
        const auto length=r.cutoffMs<0?std::min(cut,frames-start):frames-start-cut;
        if (length*1000ULL<75ULL*hz) return {Issue::timing};
        const auto count=std::min(length,4*hz);
        const auto* mono=read(start,count);
        float peak=0;
        for (unsigned i=0;i<count;++i) {
            const auto a=std::abs(mono[i]);
            if (!(a<=1)) return {Issue::format};
            peak=std::max(peak,a);
        }
        if (peak<.001f) return {Issue::silent};
        unsigned trim=0;
        while (trim+1<count && std::abs(mono[trim])<peak*.006f) ++trim;
        trim-=std::min(trim,3*hz/1000);
        const unsigned first=start+trim,n=count-trim;
        const auto boundary=unsigned(hz*r.consonantMs/1000);
        const unsigned lead=boundary-std::min(trim,boundary);
        if (lead+70*hz/1000+2>n) return {Issue::timing};
        const auto out=unsigned((48000ULL*n+hz/2)/hz);
        const auto protect=unsigned((48000ULL*lead+hz-1)/hz);
        std::vector<unsigned char> pcm(2*out);
        const double cutoff=std::min(1.,48000./hz);
        const int radius=int(std::ceil(12/cutoff));
        constexpr double pi=3.141592653589793;
        for (unsigned i=0;i<out;++i) {
            const double pos=double(i)*hz/48000;
            double x=0;
            if (hz==48000) x=mono[trim+i];
            else {
                double weight=0;
                for (int j=std::max(0,int(pos)-radius+1);j<=std::min(int(n)-1,int(pos)+radius);++j) {
                    const double t=pi*(pos-j),z=t*cutoff;
                    const double w=(z==0?1.:std::sin(z)/z)*(1+std::cos(t/radius));
                    x+=mono[trim+unsigned(j)]*w;
                    weight+=w;
                }
                x/=weight;
            }
            const auto word=std::uint16_t(std::clamp(std::lround(x*32768),-32768L,32767L));
            pcm[2*i]=std::uint8_t(word);
            pcm[2*i+1]=std::uint8_t(word>>8);
        }
        return store(key,VocalSample::packet48(pcm.data(),pcm.size(),48000),
                     {Issue::analysis,first,start+count,protect,length>count});
    }
};
} // namespace ostf::singing
