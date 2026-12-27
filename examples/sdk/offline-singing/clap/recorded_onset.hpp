// SPDX-License-Identifier: MIT
#pragma once
#include "recorded_pitch_bank.hpp"
#include <optional>
#include "live_recall.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/recorded_cv.hpp"

namespace ostf_example {

// Worker only. Match the selected recording inventory before proposing a
// generated consonant. Preserve input lyrics and keep the source index.
class RecordedOnset {
    RecordedPitchBank output;
public:
    enum class Issue { exact, proposed, applied, invalid, missing, ambiguous, packet, synthesis };
    using Detail=ostf::singing::RecordedCV::Issue;
    struct Result { Issue issue; unsigned source=UINT32_MAX; std::optional<Detail> detail{}; };
    const auto& samples() const noexcept { return output.samples(); }

    Result prepare(const ostf::singing::FormantInstrument& front,const ostf_live_identity_t& selected,
                   const std::vector<ostf_live_recording_t>& inventory,const ostf_live_unit_t& row,
                   bool accept) {
        using namespace ostf::singing;
        auto same=[](const char* a,const char* b){return a && *a && b && !std::strcmp(a,b);};
        if ((row.onset && !*row.onset) || !row.nucleus || !*row.nucleus || !row.language ||
            !*row.language || row.key<36 || row.key>96 || inventory.size()>4096 ||
            !selected.singer || !*selected.singer || !selected.singer_version || !*selected.singer_version ||
            !selected.bank || !*selected.bank || !selected.bank_version || !*selected.bank_version)
            return {Issue::invalid};
        unsigned exact=UINT32_MAX,vowel=UINT32_MAX,cvCount=0,vCount=0;
        for (unsigned i=0;i<inventory.size();++i) {
            const auto& s=inventory[i];
            const auto& id=s.identity;
            if (s.key!=row.key || !same(s.language,row.language) || !same(s.nucleus,row.nucleus) ||
                !same(id.singer,selected.singer) || !same(id.singer_version,selected.singer_version) ||
                !same(id.bank,selected.bank) || !same(id.bank_version,selected.bank_version)) continue;
            if (!s.onset && row.onset) { ++vCount; vowel=i; }
            else if ((!s.onset && !row.onset) || same(s.onset,row.onset)) { ++cvCount; exact=i; }
        }
        if (cvCount>1 || (!cvCount && vCount>1)) return {Issue::ambiguous};
        if (!cvCount && !vCount) return {Issue::missing};
        const auto index=cvCount?exact:vowel;
        auto s=inventory[index];
        if (!s.packet || s.end>192000 || s.bytes!=24+2*s.end || s.pre>s.vowel ||
            s.overlap==1 || s.overlap>s.pre) return {Issue::packet,index};
        RecordedCV cv;
        if (!cvCount) {
            if (row.pickup<0) return {Issue::invalid,index};
            const auto status=cv.prepare(front,{s.packet,s.bytes,s.key,s.vowel,s.nucleus},
                row.key,row.onset,row.nucleus,unsigned(row.pickup),row.seed,accept);
            if (status==Detail::proposed) return {Issue::proposed,index,status};
            if (status!=Detail::applied) return {Issue::synthesis,index,status};
            s.onset=row.onset;
            s.pre=s.vowel=cv.vowel;
            s.end=cv.end;
            s.overlap=0;
            s.packet=cv.packet.data();
            s.bytes=uint32_t(cv.packet.size());
        } else if (row.pickup< -1 || (row.pickup>=0 && unsigned(row.pickup)!=s.pre))
            return {Issue::invalid,index};
        if (output.prepare({s},{{0,row.key}},s.bytes).issue!=RecordedPitchBank::Issue::ok)
            return {Issue::packet,index};
        return {cvCount?Issue::exact:Issue::applied,index};
    }
};

// Worker only. A slot borrows this object's storage until copied by the host.
// Each tick marks a vowel, including changes inside a held note.
class RecordedOnsetLine {
    struct Owned {
        std::string text,reading;
        RecordedOnset packet;
    };
    std::vector<Owned> storage;
    LiveRecall::Slot output;
    std::vector<LiveTempo::Event> events;
    std::vector<RecordedOnset::Result> sources;
public:
    struct Unit { uint64_t tick; ostf_live_unit_t lyric; bool accept=false; };
    struct Note { uint64_t end; unsigned velocity; std::vector<Unit> units; };
    enum class Issue { ok, argument, limit, timing, source };
    struct Result {
        Issue issue;
        unsigned note=0,unit=0;
        RecordedOnset::Result source{RecordedOnset::Issue::invalid};
    };
    RecordedOnsetLine()=default;
    RecordedOnsetLine(const RecordedOnsetLine&)=delete;
    RecordedOnsetLine& operator=(const RecordedOnsetLine&)=delete;
    RecordedOnsetLine(RecordedOnsetLine&&)=default;
    RecordedOnsetLine& operator=(RecordedOnsetLine&&)=default;
    const auto& slot() const noexcept { return output; }
    const auto& score() const noexcept { return events; }
    const auto& bindings() const noexcept { return sources; }

    Result prepare(const LiveTempo& clock,unsigned channel,
                   const ostf::singing::FormantInstrument& front,const ostf_live_identity_t& selected,
                   const std::vector<ostf_live_recording_t>& inventory,
                   const std::vector<Note>& notes,size_t byteBudget) {
        using Match=RecordedOnset::Issue;
        constexpr auto ok=LiveTempo::Result::ok;
        if (!channel || channel>16 || notes.empty()) return {Issue::argument};
        size_t count=0;
        for (unsigned i=0;i<notes.size();++i) {
            const auto& n=notes[i];
            if (n.units.empty() || !n.velocity || n.velocity>127) return {Issue::argument,i};
            if (n.units.size()>1024-count) return {Issue::limit,i};
            count+=n.units.size();
        }
        RecordedOnsetLine next;
        next.storage.resize(count);
        int64_t last=INT64_MIN,last48=INT64_MIN,end=0,end48=0;
        for (unsigned i=0;i<notes.size();++i) {
            const auto& n=notes[i];
            const auto key=n.units.front().lyric.key;
            const bool joined=i && notes[i-1].end==n.units.front().tick;
            if (i && notes[i-1].end>n.units.front().tick) return {Issue::timing,i};
            for (unsigned j=0;j<n.units.size();++j) {
                const auto& u=n.units[j];
                auto row=u.lyric;
                if (!row.text || !*row.text || (row.reading && !*row.reading) || row.key!=key)
                    return {Issue::argument,i,j};
                auto& item=next.storage[next.sources.size()];
                auto result=item.packet.prepare(front,selected,inventory,row,u.accept);
                if (result.issue!=Match::exact && result.issue!=Match::applied)
                    return {Issue::source,i,j,result};
                const auto& s=item.packet.samples().front();
                if (s.bytes>byteBudget) return {Issue::limit,i,j};
                byteBudget-=s.bytes;
                int64_t target,target48,attack;
                if (clock.frame(u.tick,target)!=ok || clock.sourceFrame(u.tick,target48)!=ok ||
                    clock.attackFrame(u.tick,s.pre,attack)!=ok || attack<=last ||
                    target48-s.pre<=last48 ||
                    (i && !j && !joined && (attack<end || target48-s.pre<end48)))
                    return {Issue::timing,i,j};
                last=target;
                last48=target48;
                item.text=row.text;
                row.text=item.text.c_str();
                if (row.reading) { item.reading=row.reading; row.reading=item.reading.c_str(); }
                row.language=s.language;
                row.onset=s.onset;
                row.nucleus=s.nucleus;
                row.pickup=int32_t(s.pre);
                next.output.lyrics.push_back(row);
                next.output.recordings.push_back(s);
                next.sources.push_back(result);
                if (j) next.events.push_back({u.tick,uint8_t(0xb0+channel-1),22,uint8_t(key)});
                else {
                    if (joined) {
                        auto& release=next.events.back();
                        release.pickupChannel=uint8_t(channel);
                        release.pickupKey=uint8_t(key);
                    }
                    next.events.push_back({u.tick,uint8_t(0x90+channel-1),uint8_t(key),uint8_t(n.velocity)});
                }
            }
            if (clock.frame(n.end,end)!=ok || clock.sourceFrame(n.end,end48)!=ok ||
                end<=last || end48<=last48) return {Issue::timing,i};
            next.events.push_back({n.end,uint8_t(0x80+channel-1),uint8_t(key),0});
        }
        *this=std::move(next);
        return {Issue::ok};
    }
};
} // namespace ostf_example
