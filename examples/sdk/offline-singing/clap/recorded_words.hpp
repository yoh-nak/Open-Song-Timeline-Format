// SPDX-License-Identifier: MIT
#pragma once
#include <optional>
#include "recorded_glide.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/kana_word.hpp"

namespace ostf_example {

// Worker-only adapter. The caller chooses which syllables share an attack.
// Keep the phrase and the host bank alive until LiveRecall has copied them.
class RecordedWords {
public:
    using Kana=ostf::singing::KanaWord;
    using Alignment=ostf::singing::KatakanaWord;
    using Reading=ostf::singing::WordPronunciation;
    using Revision=ostf::singing::WordRevision;
    struct Gate {
        uint64_t start,end;
        unsigned key,velocity,count=1;
        std::vector<uint64_t> boundaries{};
        bool weightKatakana=false;
    };
    struct Word {
        ostf::singing::FormantLyric source;
        ostf::singing::LexiconKey dictionary;
        std::vector<Gate> gates;
        bool allowApproximation=false;
        std::string automaticSupport{};
        std::optional<Reading> base{};
        std::vector<ostf::singing::SyllableEdit> edits{};
        bool applyStress=false;
        bool alignKatakana=false;
        bool literalKana=false;
        bool allowClosures=false;
    };
    struct Position { unsigned word,gate,syllable; };
    enum class Issue { ok, limit, lookup, assignment, timing, phrase, revision, alignment, kana };
    struct Result {
        Issue issue;
        Position position{};
        Reading::Issue lookup=Reading::Issue::ok;
        RecordedPhrase::Issue phrase=RecordedPhrase::Issue::applied;
        unsigned unit=0;
        Revision::Issue revision=Revision::Issue::ok;
        Alignment::Issue alignment=Alignment::Issue::ok;
        unsigned byteOffset=0;
        Kana::Issue kana=Kana::Issue::ok;
    };
    const auto& kanaWords() const noexcept { return literals; }
    const auto& alignments() const noexcept { return matches; }
    const auto& revisions() const noexcept { return applied; }
    const auto& readings() const noexcept { return words; }
    const auto& positions() const noexcept { return positionsByNote; }
    const auto& bindings() const noexcept { return line.bindings(); }
    const auto& slot() const noexcept { return output; }
    const auto& score() const noexcept { return events; }

    // Worker only. Row identifies the next packet, not the closing vowel.
    // The caller verifies the unvoiced interval in this singer's recording.
    bool bindFricative(unsigned row,uint32_t begin48,uint32_t end48) {
        if (!row || row>=output.recordings.size()) return false;
        const auto& source=output.recordings[row];
        if (!source.onset || (std::string_view(source.onset)!="s" &&
            std::string_view(source.onset)!="ɕ") || begin48>=end48 ||
            end48>source.pre || end48-begin48<240) return false;
        unsigned cursor=0;
        bool closed=false;
        for (const auto& e:events) {
            const unsigned type=e.status>>4;
            if ((type==9 && e.b) || (type==11 && e.a==22)) {
                if (cursor++==row) {
                    if (!closed) return false;
                    if (output.fricatives.empty()) output.fricatives.resize(output.recordings.size());
                    output.fricatives[row]={begin48,end48};
                    return true;
                }
            }
            closed=type==11 && e.a==24;
        }
        return false;
    }

    Result prepare(const LiveTempo& clock,unsigned channel,const std::vector<Word>& input,
                   const std::vector<ostf::singing::LexiconEntry>& candidates,
                   const ostf_live_identity_t& singer,const std::vector<ostf_live_recording_t>& bank) {
        if (input.empty() || input.size()>1024) return {Issue::limit};
        RecordedWords next;
        std::vector<RecordedPhrase::Note> notes;
        std::vector<bool> continuation;
        std::vector<uint64_t> closures;
        for (unsigned i=0;i<input.size();++i) {
            const auto& word=input[i];
            Reading reading;
            auto& match=next.matches.emplace_back();
            auto& literal=next.literals.emplace_back();
            if (word.allowClosures && !word.literalKana) return {Issue::assignment,{i,0,0}};
            if (word.literalKana) {
                if (word.alignKatakana || !word.dictionary.id.empty() || !word.dictionary.version.empty() ||
                    !word.dictionary.variant.empty()) return {Issue::assignment,{i,0,0}};
                literal=ostf::singing::readKanaWord(word.source,word.allowClosures);
                if (literal->issue!=Kana::Issue::ok) {
                    Result failure{Issue::kana,{i,0,0}};
                    failure.kana=literal->issue;
                    failure.byteOffset=literal->byteOffset;
                    return failure;
                }
                reading=literal->render;
            } else if (word.alignKatakana) {
                match=ostf::singing::alignKatakanaWord(word.source,word.dictionary,candidates);
                if (match->issue!=Alignment::Issue::ok) {
                    Result failure{Issue::alignment,{i,0,match->syllable}};
                    failure.alignment=match->issue;
                    failure.byteOffset=match->byteOffset;
                    if (match->issue==Alignment::Issue::lookup) failure.lookup=match->dictionary.issue;
                    return failure;
                }
                reading=match->render;
            } else reading=ostf::singing::resolveWordPronunciation(word.source,word.dictionary,candidates);
            if (reading.issue!=Reading::Issue::ok) return {Issue::lookup,{i,0,0},reading.issue};
            if (notes.size()+reading.syllables.size()>1024) return {Issue::limit,{i,0,0}};
            if (!word.edits.empty() && !word.base)
                return {Issue::revision,{i,0,0},Reading::Issue::ok,RecordedPhrase::Issue::applied,
                        0,Revision::Issue::invalid};
            auto revision=ostf::singing::reviseWordPronunciation(
                reading,word.base?*word.base:reading,word.edits);
            if (revision.issue!=Revision::Issue::ok)
                return {Issue::revision,{i,0,revision.syllable},Reading::Issue::ok,
                        RecordedPhrase::Issue::applied,0,revision.issue};
            unsigned cursor=0;
            for (unsigned j=0;j<word.gates.size();++j) {
                const auto& g=word.gates[j];
                if (!g.count || g.count>reading.syllables.size()-cursor ||
                    (!g.boundaries.empty() && g.boundaries.size()!=g.count-1))
                    return {Issue::assignment,{i,j,cursor}};
                int64_t a,b;
                if (clock.sourceFrame(g.start,a)!=LiveTempo::Result::ok ||
                    clock.sourceFrame(g.end,b)!=LiveTempo::Result::ok || b<=a)
                    return {Issue::timing,{i,j,cursor}};
                std::vector<uint32_t> edges;
                if (g.weightKatakana && g.boundaries.empty()) {
                    if (!match && !literal) return {Issue::assignment,{i,j,cursor}};
                    if (b-a>UINT32_MAX) return {Issue::timing,{i,j,cursor}};
                    auto timing=literal?
                        ostf::singing::timeKanaWord(*literal,cursor,g.count,uint32_t(b-a)):
                        ostf::singing::timeKatakanaWord(*match,cursor,g.count,uint32_t(b-a));
                    if (timing.issue!=ostf::singing::KatakanaTiming::Issue::ok)
                        return {Issue::timing,{i,j,timing.unit}};
                    edges=std::move(timing.edges48);
                }
                uint64_t start=g.start;
                for (unsigned k=1;k<=g.count;++k,++cursor) {
                    uint64_t end=g.end;
                    const auto offset=edges.empty()?
                        (b-a)/g.count*k+((b-a)%g.count*k+g.count/2)/g.count:edges[k];
                    if (k<g.count) {
                        if (!g.boundaries.empty()) end=g.boundaries[k-1];
                        else if (clock.sourceTick(a+offset,g.end,end)!=LiveTempo::Result::ok)
                            return {Issue::timing,{i,j,cursor}};
                        if (end>=g.end) return {Issue::timing,{i,j,cursor}};
                    }
                    if (end<=start) return {Issue::timing,{i,j,cursor}};
                    uint64_t close=0;
                    if (literal && literal->units[cursor].closureAfter) {
                        int64_t left,right;
                        if (clock.sourceFrame(start,left)!=LiveTempo::Result::ok ||
                            clock.sourceFrame(end,right)!=LiveTempo::Result::ok ||
                            right<=left || right-left>UINT32_MAX) return {Issue::timing,{i,j,cursor}};
                        const auto voiced=ostf::singing::kanaVowelFrames(literal->units[cursor],uint32_t(right-left));
                        int64_t cut;
                        if (!voiced || clock.sourceTick(left+voiced,end,close)!=LiveTempo::Result::ok ||
                            close<=start || close>=end || clock.sourceFrame(close,cut)!=LiveTempo::Result::ok ||
                            right-cut<=192) return {Issue::timing,{i,j,cursor}};
                    }
                    closures.push_back(close);
                    notes.push_back({start,end,g.key,g.velocity,revision.effective[cursor],
                                     word.allowApproximation,{},word.automaticSupport});
                    next.positionsByNote.push_back({i,j,cursor});
                    continuation.push_back(k>1);
                    start=end;
                }
            }
            if (cursor!=reading.syllables.size())
                return {Issue::assignment,{i,unsigned(word.gates.size()),cursor}};
            next.applied.push_back(std::move(revision));
            next.words.push_back(std::move(reading));
        }
        const auto result=next.line.prepare(clock,channel,notes,singer,bank);
        if (result.issue!=RecordedPhrase::Issue::applied)
            return {Issue::phrase,next.positionsByNote.at(result.note),Reading::Issue::ok,
                    result.issue,result.unit};
        next.output=next.line.slot();
        unsigned last=unsigned(notes.size());
        for (unsigned j=0;j<next.line.bindings().size();++j) {
            const auto& binding=next.line.bindings()[j];
            if (binding.support || last==binding.note) continue;
            last=binding.note;
            const auto pos=next.positionsByNote[last];
            const auto& marks=next.words[pos.word].stress;
            if (!input[pos.word].applyStress || marks.empty() ||
                marks[pos.syllable]==ostf::singing::LexicalStress::unspecified) continue;
            const ostf::singing::VocalStress value{marks[pos.syllable],next.output.recordings[j].pre,
                                                   next.line.synthesisRows()[j].gate_frames};
            if (!value.valid()) return {Issue::timing,pos};
            if (next.output.stress.empty()) next.output.stress.resize(next.output.lyrics.size());
            next.output.stress[j]={uint32_t(value.kind),value.begin48,value.duration48};
        }
        unsigned attack=0,row=0;
        int64_t pending=-1;
        Position owner{};
        for (auto event:next.line.score()) {
            const bool on=(event.status>>4)==9;
            const bool packet=on || ((event.status>>4)==11 && event.a==22);
            if (pending>=0) {
                int64_t target;
                if (clock.sourceFrame(event.tick,target)!=LiveTempo::Result::ok ||
                    !ostf::singing::validClosureWindow(0,pending,target,
                        packet?next.output.recordings[row].pre:0,48000))
                    return {Issue::timing,owner};
                pending=-1;
            }
            if (on && continuation.at(attack++)) {
                event.status=uint8_t(0xb0+channel-1);
                event.b=event.a;
                event.a=22;
            }
            next.events.push_back(event);
            if (!packet) continue;
            const auto n=next.line.bindings()[row++].note;
            if (!closures[n]) continue;
            owner=next.positionsByNote[n];
            if (clock.sourceFrame(closures[n],pending)!=LiveTempo::Result::ok)
                return {Issue::timing,owner};
            next.events.push_back({closures[n],uint8_t(0xb0+channel-1),24,uint8_t(notes[n].key)});
            next.events.back().closure=true;
        }
        *this=std::move(next);
        return {Issue::ok};
    }
private:
    RecordedPhrase line;
    LiveRecall::Slot output;
    std::vector<std::optional<Kana>> literals;
    std::vector<std::optional<Alignment>> matches;
    std::vector<Reading> words;
    std::vector<Revision> applied;
    std::vector<Position> positionsByNote;
    std::vector<LiveTempo::Event> events;
};
} // namespace ostf_example
