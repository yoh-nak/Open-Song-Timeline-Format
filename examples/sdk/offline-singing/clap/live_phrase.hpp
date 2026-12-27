// SPDX-License-Identifier: MIT
#pragma once
#include "live_tempo.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/vowel_glide.hpp"

namespace ostf_example {

// Worker-side synthesis adapter for explicitly timed, monophonic IPA units.
// The caller resolves score IDs and retains the borrowed text through prepare.
struct LivePhrase {
    struct Unit {
        uint64_t start,vowel,end; // absolute ticks, end exclusive
        ostf_live_unit_t lyric;
    };
    struct Note {
        uint64_t start,end;
        unsigned velocity;
        std::vector<Unit> units;
    };
    // Worker, explicit opt-in only. Borrow the source text through lyric
    // preparation. No authored phone boundaries are replaced here.
    enum class Glide { proposed, applied, unavailable, timing };
    static Glide addGlide(Note& note,const LiveTempo& clock,unsigned key,
                          const ostf::singing::FormantLyric& source,bool acceptApproximation) {
        using namespace ostf::singing;
        if (!note.units.empty() || key<36 || key>96 || note.start>=note.end ||
            note.end-note.start<2 || source.text.find('\0')!=std::string::npos ||
            (source.pronunciation && source.pronunciation->find('\0')!=std::string::npos))
            return Glide::unavailable;
        int64_t a,b;
        if (clock.sourceFrame(note.start,a)!=LiveTempo::Result::ok ||
            clock.sourceFrame(note.end,b)!=LiveTempo::Result::ok || b<=a) return Glide::timing;
        const auto plan=planVowelGlide(source,uint64_t(b-a));
        if (plan.issue==VowelGlide::Issue::tooShort) return Glide::timing;
        if (plan.issue!=VowelGlide::Issue::approximation) return Glide::unavailable;
        // Choose the nearest interior tick by elapsed time, even across tempo changes.
        const auto target=a+int64_t(plan.split48);
        uint64_t lo=note.start,hi=note.end;
        int64_t left=a,right=b;
        while (hi-lo>1) {
            const auto mid=lo+(hi-lo)/2;
            int64_t frame;
            if (clock.sourceFrame(mid,frame)!=LiveTempo::Result::ok) return Glide::timing;
            if (frame<target) { lo=mid; left=frame; }
            else { hi=mid; right=frame; }
        }
        const bool earlier=target-left<=right-target;
        const auto tick=earlier?lo:hi;
        if (tick==note.start || tick==note.end || (earlier?left:right)<=a ||
            (earlier?left:right)>=b) return Glide::timing;
        if (!acceptApproximation) return Glide::proposed;
        ostf_live_unit_t row{key,source.text.c_str(),
            source.pronunciation?source.pronunciation->c_str():nullptr,
            "ja",nullptr,plan.first,-1,0,0};
        Unit head{note.start,note.start,tick,row};
        row.nucleus=plan.second;
        note.units={head,{tick,tick,note.end,row}};
        return Glide::applied;
    }

    static Glide addGlide(Note&,const LiveTempo&,unsigned,
                          const ostf::singing::FormantLyric&&,bool)=delete;
    enum class Issue { ok, channel, note, unit, clock, timing, limit };
    struct Result { Issue issue; unsigned note=0,unit=0; };
    std::vector<ostf_live_unit_t> rows;
    std::vector<LiveTempo::Event> events;

    // Worker only. Edit a private copy of the score and prepare a new
    // instance for handoff. Never update the sounding lyric bank in place.
    Result resizeHeld(const LiveTempo& clock,unsigned channel,std::vector<Note>& notes,
                      unsigned index,uint64_t cut,uint64_t end) {
        using namespace ostf::singing;
        using Code=LiveTempo::Result;
        if (index>=notes.size()) return {Issue::note,index};
        LivePhrase original;
        const auto status=original.prepare(clock,channel,notes);
        if (status.issue!=Issue::ok) return status;
        auto candidate=notes;
        auto& note=candidate[index];
        int64_t at,old,last,hostCut;
        if (clock.sourceFrame(cut,at)!=Code::ok || clock.frame(cut,hostCut)!=Code::ok ||
            clock.sourceFrame(note.end,old)!=Code::ok || clock.sourceFrame(end,last)!=Code::ok)
            return {Issue::clock,index};
        std::vector<HeldTarget> targets;
        for (const auto& u:note.units) {
            int64_t start,vowel;
            if (clock.sourceFrame(u.start,start)!=Code::ok || clock.sourceFrame(u.vowel,vowel)!=Code::ok)
                return {Issue::clock,index};
            targets.push_back({uint64_t(vowel),uint32_t(vowel-start)});
        }
        if (retimeHeldTargets(targets.data(),targets.size(),at,old,last)!=HeldTiming::ok)
            return {Issue::timing,index};
        for (unsigned i=0;i<targets.size();++i) {
            auto& u=note.units[i];
            const auto& t=targets[i];
            int64_t before,arrival;
            if (clock.frame(u.start,before)!=Code::ok || clock.sourceFrame(u.vowel,arrival)!=Code::ok)
                return {Issue::clock,index,i};
            if (uint64_t(arrival)==t.vowel) continue;
            // Snap the vowel once, then require the original onset duration
            // to be representable exactly on this side of the tempo change.
            int64_t snapped,start,dispatch;
            if (clock.sourceTick(int64_t(t.vowel),end,u.vowel)!=Code::ok ||
                clock.sourceFrame(u.vowel,snapped)!=Code::ok ||
                clock.sourceTick(snapped-t.pickup,u.vowel,u.start)!=Code::ok ||
                clock.sourceFrame(u.start,start)!=Code::ok || clock.frame(u.start,dispatch)!=Code::ok ||
                snapped-start!=t.pickup || before<hostCut || dispatch<hostCut || !i)
                return {Issue::timing,index,i};
            note.units[i-1].end=u.start;
        }
        note.end=note.units.back().end=end;
        // Explicit pickup and gate constraints remain authoritative.
        LivePhrase rebuilt;
        const auto checked=rebuilt.prepare(clock,channel,candidate);
        if (checked.issue!=Issue::ok) return checked;
        LiveTimeline::Edit trial;
        if (clock.stage(trial,1,2,cut,rebuilt.events)!=Code::ok) return {Issue::timing,index};
        notes.swap(candidate);
        rows.swap(rebuilt.rows);
        events.swap(rebuilt.events);
        return {Issue::ok};
    }

    // Publish only a complete line. Exactly one note-on per note. A contiguous
    // successor replaces its predecessor without an intervening key release.
    Result prepare(const LiveTempo& clock,unsigned channel,const std::vector<Note>& notes) {
        if (!channel || channel>16) return {Issue::channel};
        if (notes.empty() || notes.size()>1024) return {Issue::limit};
        LivePhrase next;
        const auto ch=channel-1;
        for (unsigned i=0;i<notes.size();++i) {
            const auto& n=notes[i];
            if (!n.velocity || n.velocity>127 || n.start>=n.end || n.units.empty() ||
                (i && notes[i-1].end>n.start)) return {Issue::note,i};
            if (n.units.size()>1024-next.rows.size()) return {Issue::limit,i};
            const auto key=n.units.front().lyric.key;
            if (key<36 || key>96) return {Issue::note,i};
            for (unsigned k=0;k<n.units.size();++k) {
                const auto& u=n.units[k];
                auto row=u.lyric;
                if (row.key!=key || !row.nucleus || !*row.nucleus ||
                    (row.onset && !*row.onset) || bool(row.onset)!=(u.start<u.vowel))
                    return {Issue::unit,i,k};
                if (u.start>u.vowel || u.vowel>=u.end ||
                    (k ? u.start!=n.units[k-1].end : (u.start!=n.start && u.vowel!=n.start)) ||
                    (!k && i && u.start<notes[i-1].end) ||
                    (k+1==n.units.size() && u.end!=n.end)) return {Issue::timing,i,k};
                int64_t a,b,c;
                if (clock.sourceFrame(u.start,a)!=LiveTempo::Result::ok ||
                    clock.sourceFrame(u.vowel,b)!=LiveTempo::Result::ok ||
                    clock.sourceFrame(u.end,c)!=LiveTempo::Result::ok) return {Issue::clock,i,k};
                const auto onset=b-a,gate=c-b;
                if ((row.onset && (onset<480 || onset>14400)) || gate<=0 || gate>UINT32_MAX ||
                    (row.pickup!=-1 && row.pickup!=onset) || (row.gate_frames && row.gate_frames!=gate))
                    return {Issue::timing,i,k};
                row.pickup=int32_t(onset);
                row.gate_frames=uint32_t(gate);
                next.rows.push_back(row);
                LiveTempo::Event event{u.start,uint8_t((k?0xb0:0x90)+ch),
                                       uint8_t(k?22:key),uint8_t(k?key:n.velocity)};
                event.vowelTick=u.vowel;
                event.endTick=u.end;
                event.onset48=uint32_t(onset);
                event.gate48=row.gate_frames;
                next.events.push_back(event);
            }
            if (i+1==notes.size() || notes[i+1].start!=n.end)
                next.events.push_back({n.end,uint8_t(0x80+ch),uint8_t(key),0});
        }
        rows.swap(next.rows);
        events.swap(next.events);
        return {Issue::ok};
    }
};
} // namespace ostf_example
