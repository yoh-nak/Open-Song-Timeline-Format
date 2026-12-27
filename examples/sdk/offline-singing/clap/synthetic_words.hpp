// SPDX-License-Identifier: MIT
#pragma once
#include "isolated_line.hpp"
#include "live_score.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/word_pronunciation.hpp"

namespace ostf_example {

// Worker-owned. Render one English syllable per gate without inserting
// support vowels. Hold this object until LiveRecall has consumed its slot.
class SyntheticWords {
    using Reading=ostf::singing::WordPronunciation;
    using Phone=ostf::singing::JapaneseConsonant;
    using Event=LiveTempo::Event;
public:
    struct Approval { unsigned index; std::string source,target; };
    struct Accent { uint64_t start,end; double intensity; bool scale=false; };
    struct Gain { uint64_t tick; double gain; };
    struct Gate {
        uint64_t start,end;
        unsigned key,velocity,seed;
        std::vector<uint64_t> cuts{}; // absolute interior ticks or automatic
        std::vector<Approval> approvals{};
        // Explicit host override wins, including unspecified to suppress a mark.
        std::optional<ostf::singing::LexicalStress> stress{};
        LiveScore::Curve pitch{}; // absolute score ticks, no accent
        std::optional<Accent> accent{};
        std::vector<Gain> levels{};
        // preparePolyMidi only. Omission preserves the channel selection.
        std::optional<unsigned> program{};
    };
    struct Word {
        ostf::singing::FormantLyric lyric;
        ostf::singing::LexiconKey dictionary;
        std::vector<Gate> notes;
        bool applyStress=false;
    };
    enum class Issue { ok, limit, lookup, assignment, timing, phone, proposal, stale, stress, pitch, accent, level, program };
    struct Result {
        Issue issue;
        unsigned word=0,syllable=0,index=0;
        Reading::Issue lookup=Reading::Issue::ok;
        std::string target{};
    };
    struct Position { unsigned word,syllable,index; uint64_t start,end; };
    SyntheticWords()=default;
    SyntheticWords(const SyntheticWords&)=delete;
    SyntheticWords& operator=(const SyntheticWords&)=delete;
    SyntheticWords(SyntheticWords&&)=default;
    SyntheticWords& operator=(SyntheticWords&&)=default;
    const auto& readings() const noexcept { return sources; }
    const auto& positions() const noexcept { return locations; }
    const auto& slot() const noexcept { return output; }
    // With preparePolyMidi, events() is only the row binding order for
    // LiveRecall. Playback must use the chronological midiGates().
    const auto& events() const noexcept { return score; }
    const auto& midiGates() const noexcept { return midi; }

    // Fresh inactive candidate after LiveRecall::restore. On success send
    // only the original MIDI note gates, not the expanded phone events.
    uint32_t armMidi(const clap_plugin_t* plugin,unsigned program=0) const {
        if (!plugin || !plugin->get_extension || !rate || program>1) return OSTF_LIVE_ARGUMENT;
        if (polyInput && !LiveTimeline::polyphonic(plugin)) return OSTF_LIVE_ARGUMENT;
        const auto* api=static_cast<const ostf_live_midi_run_t*>(
            plugin->get_extension(plugin,OSTF_LIVE_MIDI_RUN_V1));
        if (!api || !api->arm) return OSTF_LIVE_MISSING;
        for (unsigned i=0;i<steps.size();) {
            unsigned j=i+1;
            while (j<steps.size() && steps[j].delay) ++j;
            if (j>i+1) {
                const auto status=api->arm(plugin,midiChannel,program,i,rate,steps.data()+i,j-i);
                if (status) return status;
            }
            i=j;
        }
        return OSTF_LIVE_OK;
    }
    Result prepare(const LiveTempo& clock,unsigned channel,const std::vector<Word>& words,
                   const std::vector<ostf::singing::LexiconEntry>& lexicon) {
        return build(clock,channel,words,lexicon,false);
    }
    Result preparePolyMidi(const LiveTempo& clock,unsigned channel,const std::vector<Word>& words,
                           const std::vector<ostf::singing::LexiconEntry>& lexicon) {
        return build(clock,channel,words,lexicon,true);
    }
private:
    bool polyInput=false;
    std::vector<LiveTimeline::Midi> midi;
    Result build(const LiveTempo& clock,unsigned channel,const std::vector<Word>& words,
                 const std::vector<ostf::singing::LexiconEntry>& lexicon,bool poly) {
        if (!channel || channel>16 || words.empty() || words.size()>1024) return {Issue::limit};
        SyntheticWords next;
        next.polyInput=poly;
        std::array<uint64_t,128> ends{};
        uint64_t last=0;
        next.rate=clock.sampleRate();next.midiChannel=channel;
        for (unsigned w=0;w<words.size();++w) {
            const auto& word=words[w];
            auto& reading=next.sources.emplace_back(ostf::singing::resolveWordPronunciation(
                word.lyric,word.dictionary,lexicon));
            if (reading.issue!=Reading::Issue::ok) return {Issue::lookup,w,0,0,reading.issue};
            if (reading.syllables.size()!=word.notes.size()) return {Issue::assignment,w};
            for (unsigned s=0;s<word.notes.size();++s) {
                const auto mark=word.notes[s].stress.value_or(word.applyStress && !reading.stress.empty()
                    ?reading.stress[s]:ostf::singing::LexicalStress::unspecified);
                const auto& gate=word.notes[s];
                if (gate.program) {
                    if (!poly || *gate.program>1) return {Issue::program,w,s};
                    next.score.push_back({gate.start,uint8_t(0xc0+channel-1),uint8_t(*gate.program),0});
                }
                const auto first=next.locations.size();
                auto status=next.append(clock,channel-1,w,s,word.notes[s],reading.syllables[s],mark);
                if (status.issue!=Issue::ok) return status;
                if (poly) {
                    if (gate.start<last || ends[gate.key]>gate.start) return {Issue::assignment,w,s};
                    if (std::count_if(ends.begin(),ends.end(),[&](auto end){return end>gate.start;})>=16)
                        return {Issue::limit,w,s};
                    last=gate.start;
                    ends[gate.key]=gate.end;
                    int64_t on,off;
                    if (clock.frame(gate.start,on)!=LiveTempo::Result::ok ||
                        clock.frame(gate.end,off)!=LiveTempo::Result::ok || off<=on)
                        return {Issue::timing,w,s};
                    if (gate.program)
                        next.midi.push_back({on,uint8_t(0xc0+channel-1),uint8_t(*gate.program),0});
                    next.midi.push_back({on,uint8_t(0x90+channel-1),uint8_t(gate.key),uint8_t(gate.velocity)});
                    next.midi.push_back({off,uint8_t(0x80+channel-1),uint8_t(gate.key),0});
                }
                if (word.notes[s].pitch.active() || word.notes[s].accent || !next.output.expression.empty())
                    next.output.expression.resize(next.locations.size());
                status=next.pitch(clock,w,s,word.notes[s],first);
                if (status.issue!=Issue::ok) return status;
                status=next.accent(clock,w,s,word.notes[s],first);
                if (status.issue!=Issue::ok) return status;
                status=next.level(clock,w,s,word.notes[s],first);
                if (status.issue!=Issue::ok) return status;
            }
        }
        if (poly) std::stable_sort(next.midi.begin(),next.midi.end(),[](const auto& a,const auto& b) {
            // Releases first. Keep each program immediately before its
            // own attack even when several keys start at the same frame.
            return a.frame<b.frame || (a.frame==b.frame && (a.status>>4)==8 && (b.status>>4)!=8);
        });
        *this=std::move(next);
        return {Issue::ok};
    }
private:
    std::vector<Reading> sources;
    std::vector<Position> locations;
    LiveRecall::Slot output;
    std::vector<Event> score;
    unsigned rate=0,midiChannel=0;
    std::vector<ostf_live_transition_t> steps;

    Result level(const LiveTempo& clock,unsigned w,unsigned s,const Gate& g,size_t first) {
        if (!g.levels.empty() || !output.levels.empty()) output.levels.resize(locations.size());
        if (g.levels.empty()) return {Issue::ok};
        int64_t origin;
        if (g.levels.size()<2 || g.levels.size()>4096 || g.levels.front().tick!=g.start ||
            g.levels.back().tick!=g.end || clock.frame(g.start,origin)!=LiveTempo::Result::ok)
            return {Issue::level,w,s};
        auto& head=output.levels[first];
        head.rate=clock.sampleRate();
        head.source=uint32_t(first);
        for (unsigned k=0;k<g.levels.size();++k) {
            const auto& p=g.levels[k];
            int64_t f;
            if (!(p.gain>=0 && p.gain<=1) || clock.frame(p.tick,f)!=LiveTempo::Result::ok ||
                f<origin || f-origin>UINT32_MAX || (k && f-origin<=head.points.back().frame))
                return {Issue::level,w,s,k};
            head.points.push_back({uint32_t(f-origin),p.gain});
        }
        for (size_t i=first+1;i<locations.size();++i) {
            if (!output.stops[i].frames48 && !output.stops[i-1].frames48) continue;
            int64_t f;
            if (clock.frame(locations[i].start,f)!=LiveTempo::Result::ok ||
                f<=origin || f-origin>=head.points.back().frame) return {Issue::timing,w,s,locations[i].index};
            output.levels[i]={head.rate,head.source,uint32_t(f-origin)};
        }
        return {Issue::ok};
    }

    Result accent(const LiveTempo& clock,unsigned w,unsigned s,const Gate& g,size_t first) {
        if (!g.accent) return {Issue::ok};
        const auto& mark=*g.accent;
        auto frame=[&](uint64_t tick,int64_t& f){return clock.frame(tick,f)==LiveTempo::Result::ok;};
        int64_t origin,left,right;
        if (mark.start<g.start || mark.end>g.end || mark.start>=mark.end ||
            !frame(g.start,origin) || !frame(mark.start,left) || !frame(mark.end,right) ||
            right-origin>UINT32_MAX) return {Issue::accent,w,s};
        const ostf::singing::VocalAccent envelope{clock.sampleRate(),uint32_t(left-origin),
                                                  uint32_t(right-origin),mark.intensity};
        if (!envelope.valid()) return {Issue::accent,w,s};
        for (size_t i=first;i<locations.size();++i) {
            int64_t at;
            if (!frame(locations[i].start,at)) return {Issue::timing,w,s,locations[i].index};
            if (at>=right) break;
            auto& x=output.expression[i];
            x.layered=true;
            if (i>first && !output.stops[i].frames48 && !output.stops[i-1].frames48) continue;
            x.rate=envelope.rate;
            x.accentBegin=envelope.begin;
            x.accentEnd=envelope.end;
            x.intensity=envelope.intensity;
            x.scaleAccent=mark.scale;
            x.elapsed=uint32_t(at-origin);
        }
        return {Issue::ok};
    }

    // Compile once for the whole syllable, including finite consonants.
    // Only looped attacks accept pitch. CC22 keeps the current clock.
    Result pitch(const LiveTempo& clock,unsigned w,unsigned s,const Gate& g,size_t first) {
        using namespace ostf::singing;
        if (!g.pitch.active()) return {Issue::ok};
        VocalPitchCurve full;
        if (LiveScore::compilePitch(full,clock,g.start,g.end,g.pitch)!=OSTF_LIVE_OK)
            return {Issue::pitch,w,s};
        int64_t origin;
        if (clock.frame(g.start,origin)!=LiveTempo::Result::ok) return {Issue::timing,w,s};
        for (size_t i=first;i<locations.size();) {
            if (output.stops[i].frames48) { ++i; continue; }
            auto j=i+1;
            while (j<locations.size() && !output.stops[j].frames48) ++j;
            int64_t a,b;
            if (clock.frame(locations[i].start,a)!=LiveTempo::Result::ok ||
                clock.frame(locations[j-1].end,b)!=LiveTempo::Result::ok ||
                a<origin || b<=a || b-origin>full.end) return {Issue::timing,w,s,locations[i].index};
            VocalPitchCurve cut;
            if (slicePitchCurve(cut,full,uint32_t(a-origin),uint32_t(b-origin))!=GestureIssue::ok)
                return {Issue::pitch,w,s,locations[i].index};
            auto& x=output.expression[i];
            x.rate=cut.rate;
            x.end=cut.end;
            x.linear=cut.linear;
            for (const auto& p:cut.points) x.points.push_back({p.frame,p.cents});
            i=j;
        }
        return {Issue::ok};
    }

    Result append(const LiveTempo& clock,unsigned ch,unsigned w,unsigned s,const Gate& g,
                  const ostf::singing::FormantLyric& src,ostf::singing::LexicalStress mark) {
        using namespace ostf::singing;
        const unsigned count=unsigned(src.symbols.size());
        if (locations.size()+count>1024 || g.approvals.size()>count) return {Issue::limit,w,s};
        if (g.key<36 || g.key>96 || !g.velocity || g.velocity>127 ||
            g.start>=g.end || (!polyInput && !locations.empty() && locations.back().end>g.start) ||
            (!g.cuts.empty() && g.cuts.size()!=count-1)) return {Issue::assignment,w,s};
        auto frame=[&](uint64_t tick,int64_t& f){return clock.sourceFrame(tick,f)==LiveTempo::Result::ok;};
        int64_t a,b;
        if (!frame(g.start,a) || !frame(g.end,b) || b<=a || b-a>UINT32_MAX) return {Issue::timing,w,s};
        unsigned vowel=count;
        std::vector<Phone> phones;
        for (unsigned i=0;i<count;++i) {
            auto p=planSyntheticConsonant(src,i);
            phones.push_back(p);
            if (p.mode!=Phone::Mode::none) continue;
            if (vowel!=count || planJapaneseCV({"",{},src.language,src.alphabet,{src.symbols[i]}},1152)
                .issue!=JapaneseCV::Issue::approximation) return {Issue::phone,w,s,i};
            vowel=i;
        }
        if (vowel==count) return {Issue::phone,w,s,count};
        std::vector<uint64_t> ticks{g.start};
        // Up to 60 ms per consonant, at least half the gate for the nucleus.
        const int64_t span=count>1?std::min<int64_t>(2880,(b-a)/(2*(count-1))):0;
        for (unsigned i=1;i<count;++i) {
            uint64_t tick;
            if (!g.cuts.empty()) tick=g.cuts[i-1];
            else if (clock.sourceTick(i<=vowel?a+span*i:b-span*(count-i),g.end,tick)!=LiveTempo::Result::ok)
                return {Issue::timing,w,s,i};
            if (tick<=ticks.back() || tick>=g.end) return {Issue::timing,w,s,i};
            ticks.push_back(tick);
        }
        ticks.push_back(g.end);
        bool previousFinite=false;
        unsigned consumed=0;
        for (unsigned i=0;i<count;++i) {
            const auto& p=phones[i];
            const auto begin=ticks[i],end=ticks[i+1];
            int64_t left,right;
            if (!frame(begin,left) || !frame(end,right) || right<=left) return {Issue::timing,w,s,i};
            const bool noise=p.mode==Phone::Mode::unvoiced;
            const bool finite=noise || p.mode==Phone::Mode::voicedStop;
            if (finite && (right-left<480 || right-left>14400)) return {Issue::timing,w,s,i};
            JapaneseCV cv{JapaneseCV::Issue::sequence};
            std::string target;
            if (i==vowel) {
                cv=planJapaneseCV({"",{},src.language,src.alphabet,{src.symbols[i]}},right-left);
                if (cv.issue!=JapaneseCV::Issue::approximation) return {Issue::timing,w,s,i};
                target=cv.first;
                if (cv.second) { target+=" "; target+=cv.second; }
            } else target=p.target;
            const bool loss=i==vowel || p.issue==Phone::Issue::approximation;
            bool approved=false;
            for (const auto& approval:g.approvals) if (approval.index==i) {
                if (!loss || approved || approval.source!=src.symbols[i] || approval.target!=target)
                    return {Issue::stale,w,s,i};
                approved=true;
                ++consumed;
            }
            if (loss && !approved) return {Issue::proposal,w,s,i,Reading::Issue::ok,target};
            uint64_t split=end;
            if (cv.second && (clock.sourceTick(left+int64_t(cv.split48),end,split)!=LiveTempo::Result::ok ||
                              split<=begin || split>=end)) return {Issue::timing,w,s,i};
            const bool stressed=i==vowel && mark!=LexicalStress::unspecified;
            if (stressed && !VocalStress{mark,0,uint32_t(right-left)}.valid()) return {Issue::stress,w,s,i};
            for (unsigned half=0;half<(cv.second?2u:1u);++half) {
                const auto start=half?split:begin,finish=half?end:split;
                int64_t x,y;
                if (!frame(start,x) || !frame(finish,y) || y<=x) return {Issue::timing,w,s,i};
                if (locations.size()==1024) return {Issue::limit,w,s,i};
                const auto length=uint32_t(y-x);
                const char* nucleus=i==vowel?(half?cv.second:cv.first):(finite?"a":"ɴ");
                output.lyrics.push_back({g.key,src.text.c_str(),
                    src.pronunciation?src.pronunciation->c_str():nullptr,"ja",finite?p.target:nullptr,
                    nucleus,finite?480:0,g.seed+i,length});
                if (stressed || !output.stress.empty()) output.stress.resize(output.lyrics.size());
                if (stressed) output.stress.back()={uint32_t(mark),0,uint32_t(right-left),half!=0};
                output.stops.push_back(finite?LiveRecall::Stop{p.target,0,0,length,true,noise}:LiveRecall::Stop{});
                output.nasals.emplace_back(p.mode==Phone::Mode::nasal?p.target:"");
                output.voiced.emplace_back(p.mode==Phone::Mode::voiced?p.target:"");
                const bool attack=(!i && !half) || previousFinite || finite;
                Event e{start,uint8_t((attack?0x90:0xb0)+ch),uint8_t(attack?g.key:22),
                        uint8_t(attack?g.velocity:g.key)};
                e.vowelTick=start;
                e.endTick=finish;
                e.gate48=length;
                uint32_t delay=0;
                if (i || half) {
                    int64_t prior,now;
                    if (clock.frame(locations.back().start,prior)!=LiveTempo::Result::ok ||
                        clock.frame(start,now)!=LiveTempo::Result::ok ||
                        now<=prior || now-prior>UINT32_MAX) return {Issue::timing,w,s,i};
                    delay=uint32_t(now-prior);
                }
                steps.push_back({delay,attack});
                score.push_back(e);
                locations.push_back({w,s,i,start,finish});
                previousFinite=finite;
            }
        }
        if (consumed!=g.approvals.size()) return {Issue::stale,w,s};
        score.push_back({g.end,uint8_t(0x80+ch),uint8_t(g.key),0});
        return {Issue::ok};
    }
};
} // namespace ostf_example
