// SPDX-License-Identifier: MIT
#pragma once
#include "live_recall.hpp"
#include "recorded_nasal_link.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/japanese_cv.hpp"
#include <cstring>

namespace ostf_example {

// One isolated English consonant per MIDI attack. Host-selected Japanese
// packets remain borrowed until preparation. Never infer a source token from
// the display text or convert a missing recording to a generated release.
class IsolatedLine {
public:
    using Link=RecordedNasalLink;
    using Plan=ostf::singing::JapaneseConsonant;
    struct Approval { std::string sourceIpa,target; };
    struct Row {
        ostf::singing::FormantLyric lyric;
        unsigned index,key;
        std::string context;
        uint32_t frames48,seed;
        uint32_t begin48=0,end48=0;
        Approval approved{};
        uint32_t prefix48=0;
    };
    enum class Issue { ok, argument, mapping, nasal, proposal, stale, packet, timing, identity, join, limit };
    struct Result {
        Issue issue;
        unsigned row=0;
        Plan plan{Plan::Issue::sequence,0};
        Link::Result detail{Link::Issue::ok};
    };
    IsolatedLine()=default;
    IsolatedLine(const IsolatedLine&)=delete;
    IsolatedLine& operator=(const IsolatedLine&)=delete;
    IsolatedLine(IsolatedLine&&)=default;
    IsolatedLine& operator=(IsolatedLine&&)=default;
    const auto& slot() const noexcept { return output; }
    const auto& rows() const noexcept { return original; }
    const auto& bindings() const noexcept { return mapped; }

    Result prepare(const std::vector<Row>& rows,bool generated,
                   const std::vector<ostf_live_recording_t>& recordings) {
        return build(rows,generated,recordings,nullptr,nullptr,0);
    }

    // Opt in to synthesized nasals and isolated voiced consonants. No recorded approximation.
    Result prepareSynthetic(const std::vector<Row>& rows) {
        return build(rows,true,{},nullptr,nullptr,0,true);
    }

    // One body or release recording per row. Only M/N require a voiced CV
    // prefix. Budget counts newly owned nasal PCM packets, not host storage.
    Result prepareRecorded(const ostf_live_identity_t& selected,const std::vector<Row>& rows,
                           const std::vector<ostf_live_recording_t>& recordings,
                           const std::vector<const ostf_live_recording_t*>& prefixes,size_t budget) {
        if (prefixes.size()!=rows.size()) return {Issue::argument};
        return build(rows,false,recordings,&selected,&prefixes,budget);
    }
private:
    Result build(const std::vector<Row>& rows,bool generated,
                 const std::vector<ostf_live_recording_t>& recordings,
                 const ostf_live_identity_t* selected,
                 const std::vector<const ostf_live_recording_t*>* prefixes,size_t budget,bool syntheticPhones=false) {
        using namespace ostf::singing;
        if (rows.empty() || rows.size()>1024 ||
            (generated?!recordings.empty():recordings.size()!=rows.size())) return {Issue::argument};
        IsolatedLine next;
        if (selected) next.nasals.resize(rows.size());
        if (syntheticPhones) next.output.nasals.resize(rows.size());
        next.original=rows;
        next.output.recordings=recordings;
        for (unsigned i=0;i<rows.size();++i) {
            const auto& r=next.original[i];
            const auto& src=r.lyric;
            auto p=syntheticPhones?planSyntheticConsonant(src,r.index):planJapaneseConsonant(src,r.index);
            if (p.mode==Plan::Mode::none) return {Issue::mapping,i,p};
            const bool nasal=p.mode==Plan::Mode::nasal;
            const bool voiced=p.mode==Plan::Mode::voiced;
            if (nasal && !syntheticPhones && !selected) return {Issue::nasal,i,p};
            if (selected) {
                const auto& id=recordings[i].identity;
                auto same=[](const char* a,const char* b){return a && *a && b && !std::strcmp(a,b);};
                if (!same(id.singer,selected->singer) || !same(id.singer_version,selected->singer_version) ||
                    !same(id.bank,selected->bank) || !same(id.bank_version,selected->bank_version))
                    return {Issue::identity,i,p};
            }
            if (r.key<36 || r.key>96 || (voiced?!r.context.empty():!FormantInstrument::recognizesNucleus(r.context)) ||
                nasal!=(r.context=="ɴ") || src.text.empty() || src.text.find('\0')!=std::string::npos ||
                (src.pronunciation && src.pronunciation->find('\0')!=std::string::npos))
                return {Issue::argument,i,p};
            const bool approved=!r.approved.sourceIpa.empty() || !r.approved.target.empty();
            if (approved && (r.approved.sourceIpa!=p.sourceIpa || r.approved.target!=p.target))
                return {Issue::stale,i,p};
            if (!approved && p.issue==Plan::Issue::approximation) return {Issue::proposal,i,p};
            if (nasal || voiced) {
                if (syntheticPhones) {
                    if (r.prefix48 || r.begin48 || r.end48 || !r.frames48) return {Issue::timing,i,p};
                    next.output.lyrics.push_back({r.key,src.text.c_str(),
                        src.pronunciation?src.pronunciation->c_str():nullptr,"ja",nullptr,"ɴ",0,r.seed,r.frames48});
                    if (voiced) {
                        if (next.output.voiced.empty()) next.output.voiced.resize(rows.size());
                        next.output.voiced[i]=p.target;
                    } else next.output.nasals[i]=p.target;
                    next.output.stops.push_back({});
                    next.mapped.push_back(p);
                    continue;
                }
                const auto& body=recordings[i];
                if (r.frames48<480 || r.frames48>192000 || r.prefix48>r.frames48)
                    return {Issue::timing,i,p};
                if (body.key!=r.key || body.onset || !body.language || std::strcmp(body.language,"ja") ||
                    !body.nucleus || std::strcmp(body.nucleus,"ɴ") || !body.packet ||
                    body.end>192000 || body.bytes!=24+2*body.end || body.vowel>=body.end ||
                    body.pre>body.vowel || body.overlap>body.pre || body.overlap==1)
                    return {Issue::packet,i,p};
                const auto* head=(*prefixes)[i];
                auto& link=next.nasals[i];
                const bool neutral=std::string_view(p.target)=="ɴ";
                if (neutral) {
                    if (head || r.begin48 || r.end48 || r.prefix48) return {Issue::argument,i,p};
                    const auto rc=link.sound.prepare({body.packet,body.bytes,body.key,body.vowel,body.end});
                    if (rc!=RecordedNasal::Issue::applied)
                        return {Issue::join,i,p,{Link::Issue::preparation,{Link::Attack::Issue::join,0,rc}}};
                } else {
                    if (!head) return {Issue::nasal,i,p};
                    if (!r.prefix48) return {Issue::timing,i,p};
                    const auto result=link.prepare(*selected,*head,body,p.target,r.begin48,r.end48,r.prefix48);
                    if (result.issue!=Link::Issue::ok) return {Issue::join,i,p,result};
                }
                const auto& sound=link.sound;
                if (sound.packet.size()>budget) return {Issue::limit,i,p};
                budget-=sound.packet.size();
                next.output.recordings[i]={body.identity,"ja",nullptr,"ɴ",r.key,sound.vowel,sound.end,
                    0,0,sound.packet.data(),uint32_t(sound.packet.size())};
                next.output.lyrics.push_back({r.key,src.text.c_str(),
                    src.pronunciation?src.pronunciation->c_str():nullptr,"ja",nullptr,"ɴ",0,r.seed,r.frames48});
                next.output.stops.push_back({});
                next.mapped.push_back(p);
                continue;
            }
            if (r.prefix48 || (prefixes && (*prefixes)[i])) return {Issue::argument,i,p};
            const bool noise=p.mode==Plan::Mode::unvoiced;
            if (r.frames48<480 || r.frames48>14400 || (generated && (r.begin48 || r.end48)))
                return {Issue::timing,i,p};
            if (!generated) {
                const auto& s=recordings[i];
                if (s.key!=r.key || !s.language || std::strcmp(s.language,"ja") ||
                    !s.onset || std::strcmp(s.onset,p.target) || !s.nucleus || r.context!=s.nucleus ||
                    !s.packet || s.end>192000 || s.bytes!=24+2*s.end ||
                    s.pre>s.vowel || s.vowel>=s.end) return {Issue::packet,i,p};
                if (r.begin48>=r.end48 || r.end48>s.pre || r.end48-r.begin48<(noise?144u:48u) ||
                    r.end48-r.begin48>(noise?14400u:std::min(480u,r.frames48/3)))
                    return {Issue::timing,i,p};
            }
            next.output.lyrics.push_back({r.key,src.text.c_str(),
                src.pronunciation?src.pronunciation->c_str():nullptr,"ja",p.target,r.context.c_str(),
                generated?480:-1,r.seed,r.frames48});
            next.output.stops.push_back({p.target,r.begin48,r.end48,r.frames48,generated,noise});
            next.mapped.push_back(p);
        }
        *this=std::move(next);
        return {Issue::ok};
    }
    std::vector<Link> nasals;
    std::vector<Row> original;
    std::vector<Plan> mapped;
    LiveRecall::Slot output;
};
} // namespace ostf_example
