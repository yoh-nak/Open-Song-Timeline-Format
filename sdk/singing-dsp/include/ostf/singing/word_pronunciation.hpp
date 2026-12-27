// SPDX-License-Identifier: MIT
#pragma once
#include "formant_lyric.hpp"
#include "vocal_player.hpp"
#include <algorithm>
#include <iterator>
#include <string_view>

namespace ostf::singing {

// The host supplies candidate readings from its trusted dictionary on a
// worker. These are rendering inputs, not additional score fields.
struct LexiconKey {
    std::string id,version,variant{};
};
struct LexiconEntry {
    LexiconKey key;
    std::string language,spelling,alphabet;
    std::vector<std::vector<std::string>> syllables;
    std::vector<LexicalStress> stress{};
};
struct EnglishWord {
    enum class Issue { ok, invalid, language, unknown, stress, noNucleus, limit };
    Issue issue;
    unsigned token=0;
    LexiconEntry entry{};
    struct Span { unsigned begin,nucleus,end; };
    std::vector<Span> spans{};
};

namespace word_detail {
inline constexpr std::string_view vowels[]={"AA","AE","AH","AO","AW","AY","EH","ER",
                                         "EY","IH","IY","OW","OY","UH","UW"};
inline constexpr std::string_view consonants[]={"B","CH","D","DH","F","G","HH","JH","K","L","M","N",
                                            "NG","P","R","S","SH","T","TH","V","W","Y","Z","ZH"};
template<std::size_t N>
inline bool contains(const std::string_view (&set)[N],std::string_view token) noexcept {
    return std::find(std::begin(set),std::end(set),token)!=std::end(set);
}
} // namespace word_detail

// Worker. Keep original token positions. Between two vowel nuclei the
// last intervening consonant starts the next syllable. No marker is
// distinct from an explicit unstressed vowel.
inline EnglishWord splitEnglishWord(const LexiconKey& key,const std::string& language,
        const std::string& spelling,const std::vector<std::string>& tokens) {
    using I=EnglishWord::Issue;
    auto valid=[](const std::string& s){return !s.empty() && s.find('\0')==std::string::npos;};
    if (!valid(key.id) || !valid(key.version) || !valid(key.variant) || !valid(spelling))
        return {I::invalid};
    if (language!="en" && language!="en-US" && language!="en-GB") return {I::language};
    if (tokens.size()>64*33) return {I::limit,64*33};
    EnglishWord out{I::ok};
    out.entry={key,language,spelling,"arpabet",{}};
    for (unsigned i=0;i<tokens.size();++i) {
        std::string_view symbol=tokens[i];
        auto stress=LexicalStress::unspecified;
        if (!symbol.empty() && symbol.back()>='0' && symbol.back()<='9') {
            if (symbol.back()>'2') return {I::stress,i};
            stress=symbol.back()=='0'?LexicalStress::unstressed:
                   symbol.back()=='1'?LexicalStress::primary:LexicalStress::secondary;
            symbol.remove_suffix(1);
            if (!symbol.empty() && symbol.back()>='0' && symbol.back()<='9') return {I::stress,i};
        }
        if (!word_detail::contains(word_detail::vowels,symbol)) {
            if (!word_detail::contains(word_detail::consonants,symbol)) return {I::unknown,i};
            if (stress!=LexicalStress::unspecified) return {I::stress,i};
            continue;
        }
        if (out.spans.size()==64) return {I::limit,i};
        unsigned begin=0;
        if (!out.spans.empty()) {
            auto& previous=out.spans.back();
            begin=i-(i>previous.nucleus+1?1u:0u);
            previous.end=begin;
        }
        out.spans.push_back({begin,i,unsigned(tokens.size())});
        out.entry.stress.push_back(stress);
    }
    if (out.spans.empty()) return {I::noNucleus};
    for (const auto& span:out.spans) {
        if (span.end-span.begin>33) return {I::limit,span.begin+33};
        auto& unit=out.entry.syllables.emplace_back(tokens.begin()+span.begin,tokens.begin()+span.end);
        if (out.entry.stress[out.entry.syllables.size()-1]!=LexicalStress::unspecified)
            unit[span.nucleus-span.begin].pop_back();
    }
    return out;
}

struct WordPronunciation {
    enum class Issue { ok, invalid, missing, version, ambiguous, alphabet, phones, limit };
    enum class Source { display, reading, manual };
    Issue issue=Issue::invalid;
    Source source=Source::display;
    LexiconKey selected{};
    std::vector<FormantLyric> syllables{};
    std::vector<LexicalStress> stress{};
};

// Exact UTF-8 byte matches. Never fall back from an explicit reading to
// display text, from manual phones to a dictionary or across versions.
inline WordPronunciation resolveWordPronunciation(const FormantLyric& input,
        const LexiconKey& requested,const std::vector<LexiconEntry>& candidates) {
    using Issue=WordPronunciation::Issue;
    using Source=WordPronunciation::Source;
    auto valid=[](const std::string& s){return !s.empty() && s.find('\0')==std::string::npos;};
    if (!valid(input.text) || !valid(input.language) ||
        (input.pronunciation && input.pronunciation->find('\0')!=std::string::npos))
        return {Issue::invalid};
    WordPronunciation out;
    const auto append=[&](const std::string& alphabet,const std::vector<std::string>& symbols) {
        if (alphabet!="ipa" && alphabet!="arpabet") return Issue::alphabet;
        if (symbols.size()>33) return Issue::limit;
        if (symbols.empty() || !std::all_of(symbols.begin(),symbols.end(),valid)) return Issue::phones;
        out.syllables.push_back({input.text,input.pronunciation,input.language,alphabet,symbols});
        return Issue::ok;
    };
    if (!input.alphabet.empty() || !input.symbols.empty()) {
        out.source=Source::manual;
        out.issue=append(input.alphabet,input.symbols);
        return out;
    }
    const auto& query=input.pronunciation?*input.pronunciation:input.text;
    if (!valid(query) || !valid(requested.id) || !valid(requested.version) ||
        requested.variant.find('\0')!=std::string::npos) return {Issue::invalid};
    if (candidates.size()>4096) return {Issue::limit};
    const LexiconEntry* match=nullptr;
    bool wrongVersion=false;
    for (const auto& entry:candidates) {
        if (entry.language!=input.language || entry.spelling!=query || entry.key.id!=requested.id ||
            (!requested.variant.empty() && requested.variant!=entry.key.variant)) continue;
        if (entry.key.version!=requested.version) { wrongVersion=true; continue; }
        if (match) return {Issue::ambiguous};
        match=&entry;
    }
    if (!match) return {wrongVersion?Issue::version:Issue::missing};
    if (!valid(match->key.variant)) return {Issue::invalid};
    if (match->syllables.empty()) return {Issue::phones};
    if (match->syllables.size()>64) return {Issue::limit};
    if (!match->stress.empty() && match->stress.size()!=match->syllables.size()) return {Issue::invalid};
    for (auto value:match->stress)
        if (value<LexicalStress::unspecified || value>LexicalStress::secondary) return {Issue::invalid};
    for (const auto& syllable:match->syllables) {
        const auto issue=append(match->alphabet,syllable);
        if (issue!=Issue::ok) return {issue};
    }
    out.issue=Issue::ok;
    out.source=input.pronunciation?Source::reading:Source::display;
    out.selected=match->key;
    out.stress=match->stress;
    return out;
}
struct SyllableEdit {
    unsigned syllable;
    std::string alphabet;
    std::vector<std::string> symbols;
};
struct WordRevision {
    enum class Issue { ok, invalid, stale, range, duplicate, alphabet, phones, limit };
    Issue issue;
    unsigned syllable=0;
    std::vector<FormantLyric> effective{};
    std::vector<bool> manual{};
};

// Compare the host's saved base with a fresh resolution before applying edits.
// Keep the base separately so removing an edit restores the generated phones.
inline WordRevision reviseWordPronunciation(const WordPronunciation& current,
        const WordPronunciation& expected,const std::vector<SyllableEdit>& edits) {
    using I=WordRevision::Issue;
    using L=WordPronunciation::Issue;
    if (current.issue!=L::ok || expected.issue!=L::ok || current.syllables.empty())
        return {I::invalid};
    if (current.syllables.size()>64 || edits.size()>64) return {I::limit};
    if (current.stress!=expected.stress || current.source!=expected.source || current.selected.id!=expected.selected.id ||
        current.selected.version!=expected.selected.version ||
        current.selected.variant!=expected.selected.variant ||
        current.syllables.size()!=expected.syllables.size()) return {I::stale};
    for (unsigned i=0;i<current.syllables.size();++i) {
        const auto& a=current.syllables[i];
        const auto& b=expected.syllables[i];
        if (a.text!=b.text || a.pronunciation!=b.pronunciation || a.language!=b.language ||
            a.alphabet!=b.alphabet || a.symbols!=b.symbols) return {I::stale,i};
    }
    WordRevision out{I::ok};
    out.effective=current.syllables;
    out.manual.assign(out.effective.size(),current.source==WordPronunciation::Source::manual);
    bool seen[64]{};
    for (const auto& edit:edits) {
        const auto i=edit.syllable;
        if (i>=out.effective.size()) return {I::range,i};
        if (seen[i]) return {I::duplicate,i};
        seen[i]=true;
        if (edit.alphabet.empty()) return {I::alphabet,i};
        if (edit.symbols.size()>33) return {I::limit,i};
        auto& target=out.effective[i];
        target.alphabet=edit.alphabet;
        target.symbols=edit.symbols;
        const auto issue=resolveWordPronunciation(target,{},{}).issue;
        if (issue==L::alphabet) return {I::alphabet,i};
        if (issue==L::phones) return {I::phones,i};
        if (issue!=L::ok) return {I::invalid,i};
        out.manual[i]=true;
    }
    return out;
}
} // namespace ostf::singing
