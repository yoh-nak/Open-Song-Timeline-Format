// SPDX-License-Identifier: MIT
#pragma once
#include "word_pronunciation.hpp"
#include <set>

namespace ostf::singing {

// Worker-side rendering projection. The complete lyric and its original
// token indices remain available even when a note uses only an opening.
struct MelismaPlan {
    struct Note { std::string id; std::int64_t tick; };
    struct Row {
        Note note;
        unsigned begin,nucleus,end; // half-open span in source.symbols
        std::vector<std::string> symbols;
    };
    enum class Issue { none, sequence, note, ambiguous, limit };
    Issue issue=Issue::sequence;
    FormantLyric source{};
    std::vector<Row> rows{};
    LexicalStress stress=LexicalStress::unspecified;
};

// The host supplies one monophonic lane and an explicit nucleus. Pass an
// approved opening in the same alphabet to defer an internal offglide.
inline MelismaPlan planMelisma(const FormantLyric& lyric,unsigned nucleus,
                              std::vector<MelismaPlan::Note> notes,
                              std::optional<std::string> opening=std::nullopt) {
    using Issue=MelismaPlan::Issue;
    auto valid=[](const std::string& s){return !s.empty() && s.find('\0')==std::string::npos;};
    if (notes.size()>4096 || lyric.symbols.size()>64*33) return {Issue::limit};
    if (nucleus>=lyric.symbols.size() || !valid(lyric.alphabet) ||
        (opening && !valid(*opening)) || !std::all_of(lyric.symbols.begin(),lyric.symbols.end(),valid))
        return {Issue::sequence};
    if (notes.empty()) return {Issue::note};
    std::set<std::string> ids;
    for (const auto& n:notes)
        if (!valid(n.id) || !ids.insert(n.id).second) return {Issue::note};
    std::sort(notes.begin(),notes.end(),[](const auto& a,const auto& b){return a.tick<b.tick;});
    for (std::size_t i=1;i<notes.size();++i)
        if (notes[i-1].tick==notes[i].tick) return {Issue::ambiguous};
    MelismaPlan result{Issue::none,lyric};
    for (unsigned i=0;i<notes.size();++i) {
        const bool final=i+1==notes.size();
        const unsigned begin=i?nucleus:0,end=final?unsigned(lyric.symbols.size()):nucleus+1;
        const auto& symbols=lyric.symbols;
        MelismaPlan::Row row{std::move(notes[i]),begin,nucleus,end,
            std::vector<std::string>(symbols.begin()+begin,symbols.begin()+end)};
        if (!final && opening) row.symbols[nucleus-begin]=*opening;
        result.rows.push_back(std::move(row));
    }
    return result;
}

namespace melisma_detail {
inline std::string opening(const std::string& v) {
    if (v=="AY" || v=="AW") return "AA";
    if (v=="EY") return "EH";
    if (v=="OW" || v=="OY") return "AO";
    return v;
}
} // namespace melisma_detail

// Use an already validated dictionary syllable. Stress is independent
// of the rendered ARPAbet token. The mapping is a rendering proposal only.
inline MelismaPlan planEnglishMelisma(const EnglishWord& word,unsigned syllable,
        std::vector<MelismaPlan::Note> notes,const std::optional<std::string>& reading=std::nullopt) {
    using Issue=MelismaPlan::Issue;
    const auto& e=word.entry;
    if (word.issue!=EnglishWord::Issue::ok || e.alphabet!="arpabet" ||
        syllable>=word.spans.size() || syllable>=e.syllables.size() || syllable>=e.stress.size())
        return {Issue::sequence};
    if (e.stress[syllable]<LexicalStress::unspecified || e.stress[syllable]>LexicalStress::secondary)
        return {Issue::sequence};
    const auto span=word.spans[syllable];
    const auto& unit=e.syllables[syllable];
    if (span.begin>span.nucleus || span.nucleus>=span.end || span.end-span.begin!=unit.size())
        return {Issue::sequence};
    const unsigned nucleus=span.nucleus-span.begin;
    const auto checked=splitEnglishWord(e.key,e.language,e.spelling,unit);
    if (checked.issue!=EnglishWord::Issue::ok || checked.spans.size()!=1 ||
        checked.spans[0].nucleus!=nucleus || checked.entry.syllables[0]!=unit)
        return {Issue::sequence};
    const auto held=melisma_detail::opening(unit[nucleus]);
    auto plan=planMelisma({e.spelling,reading,e.language,e.alphabet,unit},nucleus,std::move(notes),held);
    if (plan.issue==Issue::none) plan.stress=e.stress[syllable];
    return plan;
}

// Worker-side timing from the exact gate duration after tempo conversion.
// One entry per rendered phone. Explicit boundaries are all-or-nothing.
struct PhoneAllocation {
    enum class Kind { vowel, stressed, support, offglide, closure, nasal, stop, noisy, consonant };
    struct Part { Kind kind; unsigned morae=1; };
    enum class Issue { none, clock, sequence, timing, tooShort };
    Issue issue=Issue::sequence;
    std::vector<unsigned> edges{};
};

inline PhoneAllocation planPhoneFrames(unsigned rate,unsigned frames,
        const std::vector<PhoneAllocation::Part>& parts,const std::vector<unsigned>& written={}) {
    using K=PhoneAllocation::Kind;
    using I=PhoneAllocation::Issue;
    if (rate!=44100 && rate!=48000 && rate!=96000) return {I::clock};
    if (parts.empty() || parts.size()>2112) return {I::sequence};
    unsigned total=0;
    for (auto p:parts) {
        if (p.kind<K::vowel || p.kind>K::consonant || !p.morae || p.morae>255) return {I::sequence};
        total+=p.morae;
    }
    if (!written.empty()) {
        if (written.size()!=parts.size()+1 || written.front()!=0 || written.back()!=frames)
            return {I::timing};
        for (unsigned i=1;i<written.size();++i)
            if (written[i]<=written[i-1]) return {I::timing};
        return {I::none,written};
    }
    if (frames<parts.size()) return {I::tooShort};
    const double ms=1000.*frames/rate;
    const double support=.4+.6*std::clamp((ms/total-45.)/70.,0.,1.);
    double fixed=0,weighted=0;
    std::vector<double> weights;
    for (auto p:parts) {
        double value=p.morae;
        switch(p.kind) {
            case K::vowel: break;
            case K::stressed: value*=1.35; break;
            case K::support: value*=support; break;
            case K::offglide: value*=.5; break;
            case K::closure: value*=.48; break;
            case K::nasal: value*=.72; break;
            case K::stop: value=-32; break;
            case K::noisy: value=-69; break;
            case K::consonant: value=-49; break;
        }
        if (value<0) fixed-=value;
        else weighted+=value;
        weights.push_back(value);
    }
    const double share=weighted?std::min(.55,fixed/std::max(1.,ms)):1.;
    PhoneAllocation out{I::none,{0}};
    double fraction=0;
    for (auto weight:weights) {
        fraction+=weight<0 ? -weight*share/fixed : weight*(1-share)/weighted;
        const auto edge=out.edges.size()==parts.size()?frames:
            unsigned(std::round(std::min(1.,fraction)*frames));
        if (edge<=out.edges.back()) return {I::tooShort};
        out.edges.push_back(edge);
    }
    return out;
}

namespace melisma_detail {
inline PhoneAllocation::Kind consonant(const std::string& s) {
    using K=PhoneAllocation::Kind;
    if (s=="B" || s=="D" || s=="G" || s=="K" || s=="P" || s=="T") return K::stop;
    if (s=="CH" || s=="F" || s=="JH" || s=="S" || s=="SH" ||
        s=="TH" || s=="Z" || s=="ZH") return K::noisy;
    return K::consonant;
}
} // namespace melisma_detail

// Render a projected dictionary row. Reject unknown phones rather than
// assigning the generic consonant duration to a spelling or IPA token.
inline PhoneAllocation planEnglishPhoneFrames(unsigned rate,unsigned frames,
        const MelismaPlan& plan,unsigned row,const std::vector<unsigned>& written={}) {
    using K=PhoneAllocation::Kind;
    using I=PhoneAllocation::Issue;
    if (plan.issue!=MelismaPlan::Issue::none || plan.source.alphabet!="arpabet" ||
        row>=plan.rows.size()) return {I::sequence};
    const auto& r=plan.rows[row];
    const auto checked=splitEnglishWord({"timing","1","row"},plan.source.language,"row",r.symbols);
    if (checked.issue!=EnglishWord::Issue::ok || checked.spans.size()!=1 ||
        r.nucleus<r.begin || checked.spans[0].nucleus!=r.nucleus-r.begin ||
        checked.entry.syllables[0]!=r.symbols) return {I::sequence};
    std::vector<PhoneAllocation::Part> parts;
    for (unsigned i=0;i<r.symbols.size();++i) {
        const auto& s=r.symbols[i];
        K kind=K::consonant;
        if (i==r.nucleus-r.begin)
            kind=plan.stress==LexicalStress::primary || plan.stress==LexicalStress::secondary ?
                K::stressed : K::vowel;
        else kind=melisma_detail::consonant(s);
        parts.push_back({kind});
    }
    return planPhoneFrames(rate,frames,parts,written);
}
} // namespace ostf::singing
