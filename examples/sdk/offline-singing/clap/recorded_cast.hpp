// SPDX-License-Identifier: MIT
#pragma once
#include "recorded_glide.hpp"

namespace ostf_example {

// Recorded singers on dedicated channels, in relay or simultaneous phrases.
// Each bank only needs the units actually assigned to that channel.
class RecordedCast {
public:
    using Issue=RecordedPhrase::Issue;
    struct Singer {
        unsigned channel;
        ostf_live_identity_t identity;
        const std::vector<ostf_live_recording_t>* samples;
    };
    struct Note { unsigned channel; RecordedPhrase::Note note; };
    struct Binding { unsigned channel,row,note,unit; bool approximation; };
    RecordedCast()=default;
    RecordedCast(const RecordedCast&)=delete;
    RecordedCast& operator=(const RecordedCast&)=delete;
    RecordedCast(RecordedCast&&)=default;
    RecordedCast& operator=(RecordedCast&&)=default;
    const auto& parts() const noexcept { return slots; }
    const auto& score() const noexcept { return midi; }
    const auto& bindings() const noexcept { return map; }
    const auto& source(unsigned index) const {
        if (locations.empty()) return lines.at(index).notes().front();
        const auto& pos=locations.at(index);
        return lines.at(pos.line).notes().at(pos.local);
    }

    // Worker only. Keep sample bytes and metadata alive through restore.
    RecordedPhrase::Result prepare(const LiveTempo& clock,const std::vector<Singer>& singers,
                                   const std::vector<Note>& input) {
        if (singers.empty() || singers.size()>16 || input.empty() || input.size()>1024)
            return {Issue::argument};
        std::array<const Singer*,16> index{};
        for (const auto& s:singers) {
            if (!s.channel || s.channel>16 || index[s.channel-1] || !s.samples)
                return {Issue::argument};
            index[s.channel-1]=&s;
        }
        RecordedCast next;
        next.lines.reserve(input.size());
        int64_t lastTarget=INT64_MIN,lastRelease=0;
        for (unsigned i=0;i<input.size();++i) {
            const auto channel=input[i].channel;
            const auto& note=input[i].note;
            if (!channel || channel>16 || !index[channel-1]) return {Issue::argument,i};
            const auto& singer=*index[channel-1];
            auto& line=next.lines.emplace_back();
            auto result=line.prepare(clock,channel,{note},singer.identity,*singer.samples);
            if (result.issue!=Issue::applied) {
                result.note=i;
                return result;
            }
            const auto& rows=line.slot();
            const auto& events=line.score();
            if (next.map.size()+rows.lyrics.size()>1024) return {Issue::argument,i};
            const auto lead=rows.recordings.front().pre;
            int64_t first;
            if (clock.attackFrame(events.front().tick,lead,first)!=LiveTempo::Result::ok ||
                first<=lastTarget) return {Issue::timing,i};
            if (i) {
                const auto& previous=input[i-1];
                const bool joined=previous.note.end==note.start;
                if (previous.note.end>note.start || (!joined && first<lastRelease))
                    return {Issue::timing,i};
                if (!joined || previous.channel!=channel) {
                    auto off=next.lines[i-1].score().back();
                    // When changing singers, release exactly at the incoming
                    // pickup, before the attack even when both keys match.
                    if (joined) {
                        off.tick=events.front().tick;
                        off.advance48=lead;
                        off.pickupChannel=uint8_t(channel);
                        off.pickupKey=events.front().a;
                    }
                    next.midi.push_back(off);
                }
            }
            auto& dest=next.slots[channel-1][0];
            for (unsigned j=0;j<rows.lyrics.size();++j) {
                next.map.push_back({channel,unsigned(dest.lyrics.size()),i,j,
                                    line.bindings()[j].approximation});
                dest.lyrics.push_back(rows.lyrics[j]);
                dest.recordings.push_back(rows.recordings[j]);
                next.midi.push_back(events[j]);
            }
            if (clock.frame(next.midi.back().tick,lastTarget)!=LiveTempo::Result::ok ||
                clock.frame(note.end,lastRelease)!=LiveTempo::Result::ok)
                return {Issue::timing,i};
        }
        next.midi.push_back(next.lines.back().score().back());
        *this=std::move(next);
        return {Issue::applied};
    }
    // One independent monophonic phrase per MIDI channel. Input order is
    // significant within a channel only. Merge by audible pickup, not tick.
    RecordedPhrase::Result prepareEnsemble(const LiveTempo& clock,const std::vector<Singer>& singers,
                                           const std::vector<Note>& input) {
        if (singers.empty() || singers.size()>16 || input.empty() || input.size()>1024)
            return {Issue::argument};
        std::array<const Singer*,16> index{};
        std::array<std::vector<unsigned>,16> origins;
        for (const auto& s:singers) {
            if (!s.channel || s.channel>16 || index[s.channel-1] || !s.samples)
                return {Issue::argument};
            index[s.channel-1]=&s;
        }
        for (unsigned i=0;i<input.size();++i) {
            const auto ch=input[i].channel;
            if (!ch || ch>16 || !index[ch-1]) return {Issue::argument,i};
            origins[ch-1].push_back(i);
        }
        struct Dispatch { int64_t frame; LiveTempo::Event event; };
        std::vector<Dispatch> merged;
        RecordedCast next;
        next.lines.reserve(singers.size());
        next.locations.resize(input.size());
        for (unsigned ch=0;ch<16;++ch) {
            const auto& ids=origins[ch];
            if (ids.empty()) continue;
            std::vector<RecordedPhrase::Note> notes;
            for (auto id:ids) {
                next.locations[id]={unsigned(next.lines.size()),unsigned(notes.size())};
                notes.push_back(input[id].note);
            }
            auto& line=next.lines.emplace_back();
            auto result=line.prepare(clock,ch+1,notes,index[ch]->identity,*index[ch]->samples);
            if (result.issue!=Issue::applied) {
                result.note=result.note<ids.size()?ids[result.note]:ids.front();
                return result;
            }
            if (next.map.size()+line.bindings().size()>1024) return {Issue::argument,ids.front()};
            auto& slot=next.slots[ch][0];
            slot=line.slot();
            unsigned row=0;
            for (const auto& event:line.score()) {
                int64_t at;
                if ((event.status>>4)==8) {
                    if (clock.frame(event.tick,at)!=LiveTempo::Result::ok) return {Issue::timing,ids.back()};
                } else {
                    const auto& binding=line.bindings()[row];
                    const auto local=binding.note;
                    const auto id=ids[local];
                    const auto lead=slot.recordings[row].pre;
                    if (clock.attackFrame(event.tick,lead,at)!=LiveTempo::Result::ok)
                        return {Issue::timing,id};
                    // In chord mode a different key does not implicitly
                    // release its predecessor. Release at the pickup itself.
                    if ((event.status>>4)==9 && local && notes[local-1].end==notes[local].start &&
                        notes[local-1].key!=notes[local].key) {
                        LiveTempo::Event off{event.tick,uint8_t(0x80+ch),uint8_t(notes[local-1].key),0,lead};
                        off.pickupChannel=uint8_t(ch+1);
                        off.pickupKey=event.a;
                        merged.push_back({at,off});
                    }
                    next.map.push_back({ch+1,row,id,binding.unit,binding.approximation});
                    ++row;
                }
                merged.push_back({at,event});
            }
        }
        std::stable_sort(merged.begin(),merged.end(),[](const auto& a,const auto& b){return a.frame<b.frame;});
        for (const auto& dispatch:merged) next.midi.push_back(dispatch.event);
        std::stable_sort(next.map.begin(),next.map.end(),[](const auto& a,const auto& b){return a.note<b.note;});
        *this=std::move(next);
        return {Issue::applied};
    }
private:
    struct Location { unsigned line,local; };
    std::vector<Location> locations;
    std::vector<RecordedPhrase> lines;
    LiveRecall::Parts slots{};
    std::vector<LiveTempo::Event> midi;
    std::vector<Binding> map;
};
} // namespace ostf_example
