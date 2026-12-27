// SPDX-License-Identifier: MIT
#pragma once
#include "live_phrase.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/japanese_cv.hpp"
#include "live_recall.hpp"
#include <cstring>

namespace ostf_example {

// Worker-side, single-note proposal. The source strings, identities and
// bank packets must remain valid through LiveRecall::restore.
struct RecordedGlide {
    enum class Issue { applied, proposed, argument, onset, nucleus, timing,
                       missing, ambiguous, packet };
    struct Result { Issue issue; unsigned unit=0; };
    LiveRecall::Slot slot;
    std::vector<LiveTempo::Event> score;

    Result prepare(const LiveTempo& clock,unsigned channel,unsigned key,unsigned velocity,
                   uint64_t start,uint64_t end,const ostf::singing::FormantLyric& lyric,
                   const ostf_live_identity_t& singer,
                   const std::vector<ostf_live_recording_t>& bank,bool accept) {
        if (!channel || channel>16 || key<36 || key>96 || !velocity || velocity>127 ||
            start>=end || bank.size()>4096 || lyric.text.empty() ||
            !valid(singer.singer) || !valid(singer.singer_version) ||
            !valid(singer.bank) || !valid(singer.bank_version)) return {Issue::argument};
        using CV=ostf::singing::JapaneseCV;
        if (lyric.text.find('\0')!=std::string::npos ||
            (lyric.pronunciation && lyric.pronunciation->find('\0')!=std::string::npos))
            return {Issue::argument};
        int64_t from,to;
        if (clock.sourceFrame(start,from)!=LiveTempo::Result::ok ||
            clock.sourceFrame(end,to)!=LiveTempo::Result::ok || to<=from) return {Issue::timing};
        const auto proposal=ostf::singing::planJapaneseCV(lyric,uint64_t(to-from));
        if (proposal.issue==CV::Issue::onset) return {Issue::onset};
        if (proposal.issue==CV::Issue::timing) return {Issue::timing};
        if (proposal.issue!=CV::Issue::approximation) return {Issue::nucleus};
        LivePhrase::Note note{start,end,velocity,{}};
        auto vowel=lyric;
        if (proposal.second) {
            vowel.symbols={lyric.symbols.back()};
            if (LivePhrase::addGlide(note,clock,key,vowel,true)!=LivePhrase::Glide::applied)
                return {Issue::timing};
        } else {
            note.units.push_back({start,start,end,{key,nullptr,nullptr,"ja",nullptr,proposal.first,-1,0,0}});
        }
        RecordedGlide candidate;
        for (unsigned i=0;i<note.units.size();++i) {
            const auto& unit=note.units[i];
            auto row=unit.lyric;
            row.text=lyric.text.c_str();
            row.reading=lyric.pronunciation?lyric.pronunciation->c_str():nullptr;
            row.onset=i?nullptr:proposal.onset;
            const ostf_live_recording_t* found=nullptr;
            const auto issue=lookup(row,singer,bank,found);
            if (issue!=Issue::applied) return {issue,i};
            int64_t origin,target;
            if (clock.sourceFrame(start,origin)!=LiveTempo::Result::ok ||
                clock.sourceFrame(unit.vowel,target)!=LiveTempo::Result::ok ||
                (i && target-origin<=int64_t(found->pre))) return {Issue::timing,i};
            row.pickup=int32_t(found->pre);
            candidate.slot.lyrics.push_back(row);
            candidate.slot.recordings.push_back(*found);
            candidate.score.push_back({unit.vowel,uint8_t((i?0xb0:0x90)+channel-1),
                                       uint8_t(i?22:key),uint8_t(i?key:velocity)});
        }
        if (!accept) return {Issue::proposed};
        candidate.score.push_back({end,uint8_t(0x80+channel-1),uint8_t(key),0});
        *this=std::move(candidate);
        return {Issue::applied};
    }
private:
    friend class RecordedPhrase;
    static Issue lookup(const ostf_live_unit_t& row,const ostf_live_identity_t& singer,
                        const std::vector<ostf_live_recording_t>& bank,
                        const ostf_live_recording_t*& found) {
        for (const auto& sample:bank) {
            const auto& id=sample.identity;
            if (sample.key!=row.key || !same(sample.language,"ja") ||
                !same(id.singer,singer.singer) || !same(id.singer_version,singer.singer_version) ||
                !same(id.bank,singer.bank) || !same(id.bank_version,singer.bank_version) ||
                !same(sample.nucleus,row.nucleus) ||
                (row.onset?!same(sample.onset,row.onset):sample.onset!=nullptr)) continue;
            if (found) return Issue::ambiguous;
            found=&sample;
        }
        if (!found) return Issue::missing;
        if (!found->packet || !found->end || found->end>192000 ||
            found->bytes!=24+2*found->end || found->pre>found->vowel ||
            found->vowel>=found->end) return Issue::packet;
        return Issue::applied;
    }
    static bool valid(const char* s) noexcept { return s && *s; }
    static bool same(const char* a,const char* b) noexcept { return a && b && !std::strcmp(a,b); }
};

// Host worker. Own the source lyrics so derived row pointers survive a
// temporary score. The host keeps verified packet buffers and metadata alive.
class RecordedPhrase {
public:
    using Issue=RecordedGlide::Issue;
    struct Group { uint64_t tick; unsigned count; std::string support{}; };
    struct Note {
        uint64_t start,end;
        unsigned key,velocity;
        ostf::singing::FormantLyric lyric;
        bool allowApproximation=false;
        std::vector<Group> groups{};
        std::string automaticSupport{};
    };
    struct Result {
        Issue issue;
        unsigned note=0,unit=0;
        ostf::singing::LyricIssue reading=ostf::singing::LyricIssue::none;
    };
    struct Binding { unsigned note,unit; bool approximation; unsigned firstPhone=0,count=0; bool support=false; };
    RecordedPhrase()=default;
    RecordedPhrase(const RecordedPhrase&)=delete;
    RecordedPhrase& operator=(const RecordedPhrase&)=delete;
    RecordedPhrase(RecordedPhrase&&)=default;
    RecordedPhrase& operator=(RecordedPhrase&&)=default;
    const auto& notes() const noexcept { return original; }
    const auto& bindings() const noexcept { return map; }
    const auto& slot() const noexcept { return output; }
    // Pass these rows to the synthetic program, never the recording pickups.
    const auto& synthesisRows() const noexcept { return synth; }
    const auto& score() const noexcept { return midi; }

    Result prepare(const LiveTempo& clock,unsigned channel,const std::vector<Note>& input,
                   const ostf_live_identity_t& singer,const std::vector<ostf_live_recording_t>& bank) {
        using namespace ostf::singing;
        if (!channel || channel>16 || input.empty() || input.size()>1024 || bank.size()>4096 ||
            !RecordedGlide::valid(singer.singer) || !RecordedGlide::valid(singer.singer_version) ||
            !RecordedGlide::valid(singer.bank) || !RecordedGlide::valid(singer.bank_version))
            return {Issue::argument};
        RecordedPhrase next;
        next.original=input;
        int64_t previousTarget=INT64_MIN,previousEnd=0;
        for (unsigned i=0;i<input.size();++i) {
            const auto& n=next.original[i];
            const auto& l=n.lyric;
            if (!n.velocity || n.velocity>127 || n.key<36 || n.key>96 ||
                l.text.empty() || l.text.find('\0')!=std::string::npos ||
                (l.pronunciation && l.pronunciation->find('\0')!=std::string::npos) ||
                std::any_of(l.symbols.begin(),l.symbols.end(),
                    [](const auto& s){return s.find('\0')!=std::string::npos;}))
                return {Issue::argument,i};
            if (n.start>=n.end || (i && input[i-1].end>n.start)) return {Issue::timing,i};
            const bool japanese=l.language=="ja" || l.language=="ja-JP";
            RecordedGlide item;
            std::vector<Binding> origins;
            std::vector<Group> inferred;
            if (!japanese && n.groups.empty() && !n.automaticSupport.empty()) {
                int64_t first,end;
                if (clock.sourceFrame(n.start,first)!=LiveTempo::Result::ok ||
                    clock.sourceFrame(n.end,end)!=LiveTempo::Result::ok || end<=first)
                    return {Issue::timing,i};
                auto layout=timeJapaneseSyllable(l,n.automaticSupport,uint64_t(end-first));
                if (layout.issue!=JapaneseCV::Issue::approximation) {
                    const auto issue=layout.issue==JapaneseCV::Issue::timing?Issue::timing:
                                     layout.issue==JapaneseCV::Issue::onset?Issue::onset:Issue::nucleus;
                    return {issue,i,layout.group};
                }
                if (!n.allowApproximation) return {Issue::proposed,i};
                std::vector<uint32_t> leads;
                unsigned main=0;
                for (const auto& part:layout.parts) {
                    if (!part.support) main=unsigned(leads.size());
                    const auto& cv=part.target;
                    ostf_live_unit_t row{n.key,nullptr,nullptr,"ja",cv.onset,cv.first,-1,0,0};
                    const ostf_live_recording_t* packet=nullptr;
                    const auto issue=RecordedGlide::lookup(row,singer,bank,packet);
                    if (issue!=Issue::applied) return {issue,i,unsigned(leads.size())};
                    leads.push_back(packet->pre);
                }
                layout=timeJapaneseSyllable(l,n.automaticSupport,uint64_t(end-first),leads);
                if (layout.issue!=JapaneseCV::Issue::approximation) return {Issue::timing,i,layout.group};
                const auto origin=layout.parts[main].start48;
                for (unsigned k=0;k<layout.parts.size();++k) {
                    const auto& part=layout.parts[k];
                    const auto target=first+(int64_t(part.start48)-int64_t(origin));
                    uint64_t tick=n.start;
                    if (part.support && clock.sourceTick(target,n.end,tick)!=LiveTempo::Result::ok)
                        return {Issue::timing,i,k};
                    inferred.push_back({tick,part.count,part.support?n.automaticSupport:std::string{}});
                }
            }
            const auto& groups=n.groups.empty()?inferred:n.groups;
            if (japanese) {
                if (!groups.empty()) return {Issue::argument,i};
                auto phone=resolveLyric(l);
                if (phone.issue!=LyricIssue::none) return {Issue::nucleus,i,0,phone.issue};
                ostf_live_unit_t row{n.key,l.text.c_str(),l.pronunciation?l.pronunciation->c_str():nullptr,
                    "ja",phone.onset.empty()?nullptr:phone.onset.c_str(),phone.nucleus.c_str(),-1,0,0};
                const ostf_live_recording_t* sample=nullptr;
                const auto issue=RecordedGlide::lookup(row,singer,bank,sample);
                if (issue!=Issue::applied) return {issue,i};
                row.onset=sample->onset;
                row.nucleus=sample->nucleus;
                row.pickup=int32_t(sample->pre);
                item.slot.lyrics.push_back(row);
                item.slot.recordings.push_back(*sample);
                item.score.push_back({n.start,uint8_t(0x90+channel-1),uint8_t(n.key),uint8_t(n.velocity)});
            } else if (!groups.empty()) {
                std::vector<SyllableGroup> spans;
                if (groups.size()>32) return {Issue::argument,i};
                for (unsigned k=0;k<groups.size();++k) {
                    const auto& g=groups[k];
                    const auto end=k+1<groups.size()?groups[k+1].tick:n.end;
                    int64_t a,b;
                    if ((g.support.empty() && g.tick!=n.start) || g.tick>=end ||
                        clock.sourceFrame(g.tick,a)!=LiveTempo::Result::ok ||
                        clock.sourceFrame(end,b)!=LiveTempo::Result::ok || b<=a)
                        return {Issue::timing,i,k};
                    spans.push_back({g.count,uint64_t(b-a),g.support});
                }
                const auto proposal=planJapaneseSyllable(l,spans);
                if (proposal.issue!=JapaneseCV::Issue::approximation) {
                    const auto issue=proposal.issue==JapaneseCV::Issue::timing?Issue::timing:
                                     proposal.issue==JapaneseCV::Issue::onset?Issue::onset:Issue::nucleus;
                    return {issue,i,proposal.group};
                }
                if (!n.allowApproximation) return {Issue::proposed,i};
                for (unsigned k=0;k<groups.size();++k) {
                    const auto& g=groups[k];
                    const auto& part=proposal.parts[k];
                    const auto end=k+1<groups.size()?groups[k+1].tick:n.end;
                    FormantLyric local{"unit",{},l.language,l.alphabet,{}};
                    const auto first=l.symbols.begin()+part.firstPhone;
                    local.symbols.assign(first,first+part.count);
                    if (part.support) local.symbols.push_back(g.support);
                    RecordedGlide block;
                    const auto status=block.prepare(clock,channel,n.key,n.velocity,g.tick,end,local,
                                                    singer,bank,true);
                    if (status.issue!=Issue::applied) return {status.issue,i,k};
                    for (unsigned m=0;m<block.slot.lyrics.size();++m) {
                        auto row=block.slot.lyrics[m];
                        row.text=l.text.c_str();
                        row.reading=l.pronunciation?l.pronunciation->c_str():nullptr;
                        const auto tick=block.score[m].tick;
                        if (item.score.empty()) item.score.push_back(block.score[m]);
                        else item.score.push_back({tick,uint8_t(0xb0+channel-1),22,uint8_t(n.key)});
                        item.slot.lyrics.push_back(row);
                        item.slot.recordings.push_back(block.slot.recordings[m]);
                        origins.push_back({i,unsigned(origins.size()),true,part.firstPhone,part.count,part.support});
                    }
                }
            } else {
                const auto status=item.prepare(clock,channel,n.key,n.velocity,n.start,n.end,l,
                                               singer,bank,n.allowApproximation);
                if (status.issue!=Issue::applied) return {status.issue,i,status.unit};
            }
            const bool joined=i && input[i-1].end==n.start;
            for (unsigned j=0;j<item.slot.lyrics.size();++j) {
                if (next.map.size()==1024) return {Issue::argument,i,j};
                const auto& event=item.score[j];
                const auto& packet=item.slot.recordings[j];
                int64_t target,attack;
                if (clock.frame(event.tick,target)!=LiveTempo::Result::ok ||
                    clock.attackFrame(event.tick,packet.pre,attack)!=LiveTempo::Result::ok ||
                    attack<=previousTarget || (i && !j && !joined && attack<previousEnd))
                    return {Issue::timing,i,j};
                previousTarget=target;
                auto synthetic=item.slot.lyrics[j];
                int64_t start48,end48;
                const auto endTick=j+1<item.slot.lyrics.size()?item.score[j+1].tick:n.end;
                if (clock.sourceFrame(event.tick,start48)!=LiveTempo::Result::ok ||
                    clock.sourceFrame(endTick,end48)!=LiveTempo::Result::ok ||
                    end48<=start48 || end48-start48>UINT32_MAX) return {Issue::timing,i,j};
                synthetic.pickup=-1;
                synthetic.gate_frames=uint32_t(end48-start48);
                next.synth.push_back(synthetic);
                next.output.lyrics.push_back(item.slot.lyrics[j]);
                next.output.recordings.push_back(packet);
                next.midi.push_back(event);
                next.map.push_back(origins.empty()?Binding{i,j,!japanese,0,unsigned(l.symbols.size()),false}:origins[j]);
            }
            if (clock.frame(n.end,previousEnd)!=LiveTempo::Result::ok || previousEnd<=previousTarget)
                return {Issue::timing,i};
            // A contiguous attack takes over the held key, possibly before
            // its nominal boundary. A late note-off would kill the new voice.
            if (i+1==input.size() || input[i+1].start!=n.end)
                next.midi.push_back({n.end,uint8_t(0x80+channel-1),uint8_t(n.key),0});
        }
        *this=std::move(next);
        return {Issue::applied};
    }
private:
    std::vector<Note> original;
    std::vector<Binding> map;
    LiveRecall::Slot output;
    std::vector<ostf_live_unit_t> synth;
    std::vector<LiveTempo::Event> midi;
};
} // namespace ostf_example
