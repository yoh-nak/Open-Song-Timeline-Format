// SPDX-License-Identifier: MIT
#pragma once
#include "lyric_phrase.hpp"
#include "melisma.hpp"
#include <map>

namespace ostf::singing {

namespace lyric_detail {
inline bool isolatedConsonant(const WordPronunciation& word,const FormantLyric& src) noexcept {
    return word.source==WordPronunciation::Source::manual && src.alphabet=="arpabet" &&
        (src.language=="en" || src.language=="en-US" || src.language=="en-GB") &&
        src.symbols.size()==1 && word_detail::contains(word_detail::consonants,src.symbols.front());
}
} // namespace lyric_detail

// Worker-side projection. Indexes always refer to the caller's original
// vectors. Labels, language and written readings stay in the source phrase.
struct LyricAssignment {
    struct Item { std::string id; std::optional<std::int64_t> tick{}; };
    struct Nucleus { unsigned syllable,token; };
    struct Link {
        std::vector<std::string> units,notes;
        std::optional<Nucleus> nucleus{};
    };
    enum class Release { none, s, sh };
    struct Part {
        unsigned unit,syllable;
        std::vector<std::string> symbols;
        LexicalStress stress;
        PhoneAllocation::Kind kind;
        unsigned morae;
        bool closureAfter;
        Release release=Release::none;
        LyricPhrase::Mark mark=LyricPhrase::Mark::none;
    };
    struct Row {
        std::vector<unsigned> labels{};
        std::vector<Part> parts{};
    };
    enum class Issue { ok, limit, unit, note, link, reading, nucleus };
    Issue issue;
    unsigned index=0;
    std::vector<Row> rows{};
};

inline LyricAssignment assignLyricNotes(const LyricPhrase& phrase,
        const std::vector<LyricAssignment::Item>& units,
        const std::vector<LyricAssignment::Item>& notes,
        const std::vector<LyricAssignment::Link>& links) {
    using A=LyricAssignment;
    using I=A::Issue;
    using K=PhoneAllocation::Kind;
    using Index=std::map<std::string,unsigned>;
    if (units.size()>4096 || notes.size()>65536 || links.size()>65536) return {I::limit};
    if (units.size()!=phrase.units.size()) return {I::unit};
    Index uid,nid;
    auto index=[](const auto& items,Index& ids) {
        for (unsigned i=0;i<items.size();++i) {
            const auto& id=items[i].id;
            if (id.empty() || id.find('\0')!=std::string::npos || !ids.emplace(id,i).second) return i;
        }
        return unsigned(items.size());
    };
    auto bad=index(units,uid);
    if (bad!=units.size()) return {I::unit,bad};
    bad=index(notes,nid);
    if (bad!=notes.size()) return {I::note,bad};
    auto lookup=[](const auto& ids,const Index& map,const auto& items,bool sort) {
        std::vector<unsigned> order;
        std::set<unsigned> seen;
        for (const auto& id:ids) {
            auto it=map.find(id);
            if (it==map.end() || !seen.insert(it->second).second) return std::vector<unsigned>{};
            order.push_back(it->second);
            if (!items[it->second].tick) sort=false;
        }
        if (sort) std::stable_sort(order.begin(),order.end(),[&](unsigned a,unsigned b){
            return *items[a].tick<*items[b].tick;
        });
        return order;
    };
    A out{I::ok};
    out.rows.resize(notes.size());
    unsigned remaining=65536;
    for (unsigned l=0;l<links.size();++l) {
        const auto& link=links[l];
        if (link.units.size()>units.size() || link.notes.size()>notes.size()) return {I::link,l};
        const bool pair=link.units.size()==link.notes.size();
        const bool extend=link.units.size()==1 && link.notes.size()>1;
        if (link.nucleus && !extend) return {I::link,l};
        const auto us=lookup(link.units,uid,units,pair);
        const auto ns=lookup(link.notes,nid,notes,pair || extend);
        if (us.empty() || ns.empty()) return {I::link,l};
        for (unsigned j=0;j<us.size();++j) {
            const auto u=us[j];
            const auto& unit=phrase.units[u];
            if (unit.mark!=LyricPhrase::Mark::none && unit.render.syllables.empty()) {
                if (link.nucleus) return {I::nucleus,u};
                const auto kind=unit.mark==LyricPhrase::Mark::closure?K::closure:K::vowel;
                for (unsigned i=pair?j:0;i<(pair?j+1:ns.size());++i) {
                    if (!remaining) return {I::limit,l};
                    --remaining;
                    auto& dest=out.rows[ns[i]];
                    dest.labels.push_back(u);
                    dest.parts.push_back({u,0,{},LexicalStress::unspecified,kind,1,false,A::Release::none,unit.mark});
                }
                continue;
            }
            const auto& r=unit.render;
            const auto count=r.syllables.size();
            const bool kana=unit.kana.issue==KanaWord::Issue::ok;
            const bool aligned=unit.alignment.issue==KatakanaWord::Issue::ok;
            if (r.issue!=WordPronunciation::Issue::ok || !count || count>64 ||
                (!r.stress.empty() && r.stress.size()!=count) ||
                (kana && unit.kana.units.size()!=count) ||
                (aligned && unit.alignment.links.size()!=count)) return {I::reading,u};
            std::vector<A::Part> parts;
            unsigned body=unsigned(count),nucleus=0;
            for (unsigned s=0;s<count;++s) {
                const auto& source=r.syllables[s];
                const auto& tokens=source.symbols;
                const auto stress=r.stress.empty()?LexicalStress::unspecified:r.stress[s];
                if (tokens.empty() || tokens.size()>33 || stress<LexicalStress::unspecified ||
                    stress>LexicalStress::secondary) return {I::reading,u};
                for (const auto& t:tokens)
                    if (t.empty() || t.size()>128 || t.find('\0')!=std::string::npos) return {I::reading,u};
                A::Part part{u,s,tokens,stress,K::vowel,1,false};
                if (kana) {
                    const auto& m=unit.kana.units[s];
                    part.morae=m.morae;
                    part.closureAfter=m.closureAfter;
                    if (m.support) part.kind=K::support;
                    if (m.nasal) part.kind=K::nasal;
                } else if (aligned) {
                    const auto& a=unit.alignment.links[s];
                    if (!a.bytes || a.bytes%3 || a.bytes>192) return {I::reading,u};
                    if (a.role!=KatakanaWord::Role::support) part.morae=a.bytes/3;
                    if (a.role==KatakanaWord::Role::support) part.kind=K::support;
                    if (a.role==KatakanaWord::Role::offglide) part.kind=K::offglide;
                }
                if (r.source==WordPronunciation::Source::manual && lyric_detail::manualMora(source) &&
                    tokens.front()=="ɴ") part.kind=K::nasal;
                if (lyric_detail::isolatedConsonant(r,source)) {
                    if (extend) return {I::nucleus,u};
                    part.kind=melisma_detail::consonant(tokens.front());
                }
                if (part.kind==K::vowel) {
                    if (stress==LexicalStress::primary || stress==LexicalStress::secondary)
                        part.kind=K::stressed;
                    if (source.alphabet=="arpabet") {
                        const auto w=splitEnglishWord({"projection","1","unit"},source.language,"unit",tokens);
                        if (w.issue!=EnglishWord::Issue::ok || w.spans.size()!=1 ||
                            w.entry.syllables[0]!=tokens) return {I::reading,u};
                        nucleus=w.spans.front().nucleus;
                        body=s;
                    } else if (extend && !link.nucleus) {
                        if (source.alphabet!="ipa" || (!kana && !aligned)) return {I::nucleus,u};
                        nucleus=unsigned(tokens.size()-1);
                        body=s;
                    }
                }
                parts.push_back(std::move(part));
            }
            if (link.nucleus) {
                body=link.nucleus->syllable;
                nucleus=link.nucleus->token;
                if (body>=count || nucleus>=parts[body].symbols.size() ||
                    r.syllables[body].alphabet!="ipa") return {I::nucleus,u};
            }
            for (unsigned i=pair?j:0;i<(pair?j+1:ns.size());++i) {
                auto& dest=out.rows[ns[i]];
                dest.labels.push_back(u);
                if (unit.mark!=LyricPhrase::Mark::none && (!extend || !i)) {
                    if (!remaining) return {I::limit,l};
                    --remaining;
                    const auto kind=unit.mark==LyricPhrase::Mark::closure?K::closure:K::vowel;
                    dest.parts.push_back({u,0,{},LexicalStress::unspecified,kind,1,false,A::Release::none,unit.mark});
                }
                const bool hold=extend && body<count;
                const bool last=i+1==ns.size();
                const unsigned first=hold && i?body:0;
                const unsigned end=hold && !last?body+1:unsigned(count);
                for (unsigned s=first;s<end;++s) {
                    if (!remaining) return {I::limit,l};
                    --remaining;
                    dest.parts.push_back(parts[s]);
                    if (!hold || s!=body) continue;
                    auto& part=dest.parts.back();
                    auto& tokens=part.symbols;
                    if (!last) {
                        tokens.resize(nucleus+1);
                        part.closureAfter=false;
                        if (r.syllables[s].alphabet=="arpabet")
                            tokens[nucleus]=melisma_detail::opening(tokens[nucleus]);
                    }
                    if (i) tokens.erase(tokens.begin(),tokens.begin()+nucleus);
                }
            }
        }
    }
    return out;
}

// A recorded or synthetic Japanese mora occupies one slot. English
// dictionary phones are separate. A closure has its own slot after a mora.
struct LyricFrames {
    struct Slot { unsigned part,first,count; bool closure; };
    PhoneAllocation timing;
    std::vector<Slot> slots{};
};

inline LyricFrames planLyricFrames(unsigned rate,unsigned frames,const LyricPhrase& phrase,
        const LyricAssignment::Row& row,const std::vector<unsigned>& written={}) {
    using K=PhoneAllocation::Kind;
    using I=PhoneAllocation::Issue;
    const LyricFrames invalid{{I::sequence}};
    LyricFrames result;
    std::vector<PhoneAllocation::Part> parts;
    for (unsigned i=0;i<row.parts.size();++i) {
        const auto& p=row.parts[i];
        if (p.unit>=phrase.units.size() || p.symbols.size()>33) return invalid;
        const auto& unit=phrase.units[p.unit];
        if (p.mark!=LyricPhrase::Mark::none) {
            if (unit.mark!=p.mark) return invalid;
            const bool closure=p.mark==LyricPhrase::Mark::closure;
            if (p.symbols.size()!=(closure?0u:1u) || closure!=(p.kind==K::closure)) return invalid;
            parts.push_back({p.kind});
            result.slots.push_back({i,0,unsigned(p.symbols.size()),closure});
            if (parts.size()>2112) return invalid;
            continue;
        }
        if (p.symbols.empty() || p.syllable>=unit.render.syllables.size()) return invalid;
        const auto& source=unit.render.syllables[p.syllable];
        if (lyric_detail::isolatedConsonant(unit.render,source)) {
            if (p.symbols!=source.symbols || p.closureAfter) return invalid;
            parts.push_back({melisma_detail::consonant(p.symbols.front())});
            result.slots.push_back({i,0,1,false});
        } else if (source.alphabet=="arpabet") {
            const auto w=splitEnglishWord({"timing","1","unit"},source.language,"unit",p.symbols);
            if (w.issue!=EnglishWord::Issue::ok || w.spans.size()!=1 ||
                w.entry.syllables.front()!=p.symbols || p.closureAfter) return invalid;
            for (unsigned j=0;j<p.symbols.size();++j) {
                parts.push_back({j==w.spans.front().nucleus?p.kind:
                                 melisma_detail::consonant(p.symbols[j])});
                result.slots.push_back({i,j,1,false});
            }
        } else if (source.alphabet=="ipa") {
            if (unit.kana.issue!=KanaWord::Issue::ok && unit.alignment.issue!=KatakanaWord::Issue::ok) {
                // Admit one explicit Japanese mora or its held nucleus. Do
                // not infer arbitrary syllable boundaries or drop a coda.
                if (unit.render.source!=WordPronunciation::Source::manual ||
                    !lyric_detail::manualMora(source) || p.closureAfter || p.morae!=1 ||
                    (p.symbols!=source.symbols &&
                     !(p.symbols.size()==1 && p.symbols.front()==source.symbols.back()))) return invalid;
            }
            parts.push_back({p.kind,p.morae});
            result.slots.push_back({i,0,unsigned(p.symbols.size()),false});
            if (p.closureAfter) {
                parts.push_back({K::closure});
                result.slots.push_back({i,0,0,true});
            }
        } else return invalid;
        if (parts.size()>2112) return invalid;
    }
    result.timing=planPhoneFrames(rate,frames,parts,written);
    if (result.timing.issue!=I::none) result.slots.clear();
    return result;
}
} // namespace ostf::singing
