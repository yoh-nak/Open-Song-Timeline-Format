// SPDX-License-Identifier: MIT
#pragma once
#include "lyric_assignment.hpp"
#include "arpabet_bank.hpp"
#include <limits>

namespace ostf::singing {

struct ConnectedLyrics {
    struct Note { std::string id; std::int64_t first,end; };
    enum class Issue { ok, phrase, assignment, clock, missingVowel };
    Issue issue;
    unsigned note=0;
    LyricPhrase phrase{};
    LyricAssignment assignment{LyricAssignment::Issue::reading};
};

namespace phrase_detail {
inline bool sustainSymbol(std::string_view v) noexcept {
    return v=="a" || v=="i" || v=="ɯ" || v=="u" || v=="e" || v=="o" || v=="ɴ";
}
// Playback projection only. Never fabricate display text for phone-only
// input or reinterpret an empty/invalid reading as a dictionary request.
inline bool directUnit(const FormantLyric& src,LyricPhrase& phrase) {
    if (!src.text.empty() || src.pronunciation || src.symbols.empty() || src.symbols.size()>33)
        return false;
    if (src.alphabet=="arpabet") {
        if (src.language!="en" && src.language!="en-US" && src.language!="en-GB") return false;
        for (const auto& t:src.symbols)
            if (!word_detail::contains(word_detail::vowels,t) && !word_detail::contains(word_detail::consonants,t))
                return false;
    } else if (!lyric_detail::manualMora(src)) return false;
    auto& render=phrase.units.emplace_back().render;
    render.issue=WordPronunciation::Issue::ok;
    render.source=WordPronunciation::Source::manual;
    render.syllables.push_back(src);
    return true;
}
} // namespace phrase_detail

// Worker. One enabled track in score order. Maintain vowel memory across
// rests, but never carry an attack across silence, an overlap or a chord.
inline ConnectedLyrics planConnectedLyrics(std::string_view text,
        const std::vector<FormantLyric>& lyrics,const LexiconKey& key,
        const std::vector<LexiconEntry>& candidates,const std::vector<LyricAssignment::Item>& units,
        const std::vector<ConnectedLyrics::Note>& notes,const std::vector<LyricAssignment::Link>& links,
        std::string initial={}) {
    using C=ConnectedLyrics;
    using I=C::Issue;
    using A=LyricAssignment;
    using M=LyricPhrase::Mark;
    using K=PhoneAllocation::Kind;
    if (!initial.empty() && !phrase_detail::sustainSymbol(initial)) return {I::missingVowel};
    if (notes.size()>65536) return {I::assignment,0,{},{A::Issue::limit}};
    std::vector<A::Item> ids;
    std::vector<unsigned> order;
    for (unsigned i=0;i<notes.size();++i) {
        if (notes[i].end<=notes[i].first) return {I::clock,i};
        ids.push_back({notes[i].id,notes[i].first});
        order.push_back(i);
    }
    LyricPhrase phrase;
    if (text.empty() && !lyrics.empty() && lyrics.size()<=4096 && candidates.size()<=4096) {
        for (unsigned u=0;u<lyrics.size();++u) {
            if (!phrase_detail::directUnit(lyrics[u],phrase)) {
                phrase.issue=LyricPhrase::Issue::phones;
                return {I::phrase,0,std::move(phrase),{A::Issue::reading,u}};
            }
        }
    } else phrase=phrase_detail::align(text,lyrics,key,candidates,true);
    if (phrase.issue!=LyricPhrase::Issue::ok) return {I::phrase,0,std::move(phrase)};
    auto a=assignLyricNotes(phrase,units,ids,links);
    if (a.issue!=A::Issue::ok) return {I::assignment,0,std::move(phrase),std::move(a)};
    std::stable_sort(order.begin(),order.end(),[&](unsigned x,unsigned y){
        return notes[x].first<notes[y].first;
    });
    auto until=std::numeric_limits<std::int64_t>::min();
    A::Part* prior=nullptr;
    for (unsigned i=0;i<order.size();++i) {
        const auto n=order[i];
        const auto& note=notes[n];
        const bool isolated=note.first>=until &&
            (i+1==order.size() || notes[order[i+1]].first!=note.first);
        auto& parts=a.rows[n].parts;
        if (!isolated || note.first!=until || parts.empty()) prior=nullptr;
        until=std::max(until,note.end);
        for (auto& p:parts) {
            const auto& unit=phrase.units[p.unit];
            if (p.mark==M::length) {
                if (initial.empty()) return {I::missingVowel,n,std::move(phrase)};
                p.symbols={initial};
                p.kind=initial=="ɴ"?K::nasal:K::vowel;
            } else if (p.mark!=M::closure) {
                const auto& src=unit.render.syllables[p.syllable];
                if (src.alphabet=="ipa" && (src.language=="ja" || src.language=="ja-JP")) {
                    if (prior && p.symbols.size()>1) {
                        const auto& onset=p.symbols.front();
                        if (onset=="s") prior->release=A::Release::s;
                        if (onset=="ɕ" || onset=="ʃ") prior->release=A::Release::sh;
                    }
                    initial=phrase_detail::sustainSymbol(p.symbols.back())?p.symbols.back():"";
                } else initial.clear();
            }
            prior=p.closureAfter || p.kind==K::closure?&p:nullptr;
        }
        if (!isolated) prior=nullptr;
    }
    return {I::ok,0,std::move(phrase),std::move(a)};
}

// One lyric unit with several written tokens on the same note. Token
// offsets point into the exact selected reading, not the display string.
// Temporary local IDs are used only to join the projection on this worker.
inline ConnectedLyrics planSungTokens(const FormantLyric& input,const LexiconKey& key,
        const std::vector<LexiconEntry>& candidates,const ConnectedLyrics::Note& note,
        std::string initial={}) {
    using C=ConnectedLyrics;
    using P=LyricPhrase;
    using A=LyricAssignment;
    const auto& text=input.pronunciation?*input.pronunciation:input.text;
    if (input.text.size()>768 || text.size()>768 || candidates.size()>4096)
        return {C::Issue::phrase,0,{P::Issue::limit}};
    if (input.text.empty() || input.text.find('\0')!=std::string::npos ||
        text.empty() || text.find('\0')!=std::string::npos)
        return {C::Issue::phrase,0,{P::Issue::reading}};
    if (!input.alphabet.empty() || !input.symbols.empty()) {
        if (note.end<=note.first) return {C::Issue::clock};
        auto r=resolveWordPronunciation(input,key,{});
        if (r.issue!=WordPronunciation::Issue::ok) return {C::Issue::phrase,0,{P::Issue::phones}};
        P phrase;
        phrase.units.resize(1);
        phrase.units[0].render=std::move(r);
        phrase.words.push_back({0,unsigned(text.size()),0,1,P::Issue::ok,0});
        auto a=assignLyricNotes(phrase,{{"0"}},{{note.id,note.first}},{{{"0"},{note.id}}});
        return {a.issue==A::Issue::ok?C::Issue::ok:C::Issue::assignment,0,std::move(phrase),std::move(a)};
    }
    std::vector<FormantLyric> tokens;
    std::vector<A::Item> ids;
    A::Link link{{},{note.id}};
    constexpr auto separators=" \t\r\n,.;:!?";
    for (auto i=text.find_first_not_of(separators);i!=text.npos;) {
        const auto end=std::min(text.find_first_of(separators,i),text.size());
        const auto value=text.substr(i,end-i);
        if (!phrase_detail::spelling(value).empty()) {
            tokens.push_back({value,{},input.language});
            link.units.push_back(std::to_string(i));
            ids.push_back({link.units.back()});
        }
        i=text.find_first_not_of(separators,end);
    }
    auto result=planConnectedLyrics(text,tokens,key,candidates,ids,{note},{link},std::move(initial));
    if (result.issue!=C::Issue::ok) return result;
    for (auto& unit:result.phrase.units) {
        if (input.pronunciation) unit.render.source=WordPronunciation::Source::reading;
        for (auto& row:unit.render.syllables) {
            row.text=input.text;
            row.pronunciation=input.pronunciation;
        }
    }
    return result;
}

// Resolve just the closure slot. Never replace unavailable noise by a
// different recording. Keep the host-selected bank alive during playback.
enum class ClosureSound { silence, ready, missing, invalid };
inline ClosureSound resolveClosure(const LyricAssignment::Part& part,const ArpabetBank& bank,
                                   VocalLine::Sound& sound) noexcept {
    using R=LyricAssignment::Release;
    sound={};
    if (!part.closureAfter && part.kind!=PhoneAllocation::Kind::closure) return ClosureSound::invalid;
    if (part.release==R::none) return ClosureSound::silence;
    if (part.release!=R::s && part.release!=R::sh) return ClosureSound::invalid;
    return bank.resolve(part.release==R::s?"S":"SH",sound)?ClosureSound::ready:ClosureSound::missing;
}
} // namespace ostf::singing
