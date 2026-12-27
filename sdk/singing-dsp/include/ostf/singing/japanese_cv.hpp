// SPDX-License-Identifier: MIT
#pragma once
#include "vowel_glide.hpp"
#include <string_view>

namespace ostf::singing {

// A rendering proposal for an explicit English V or CV. Never infer the
// source alphabet from spelling, or claim that the target bank has the row.
struct JapaneseCV {
    enum class Issue { approximation, language, alphabet, sequence, onset, nucleus, timing };
    Issue issue;
    const char* onset=nullptr;
    const char* first=nullptr;
    const char* second=nullptr;
    uint64_t split48=0;
    bool onsetChanged=false;
};

namespace japanese_detail {
struct Map { const char *arpa,*source,*target; };
inline constexpr Map consonants[]={
    {"B","b","b"},{"CH","t\xca\x83","t\xcd\xa1\xc9\x95"},{"D","d","d"},{"DH","\xc3\xb0","z"},
    {"F","f","\xc9\xb8"},{"G","\xc9\xa1","\xc9\xa1"},{"HH","h","h"},{"JH","d\xca\x92","d\xcd\xa1\xca\x91"},
    {"K","k","k"},{"L","l","\xc9\xbe"},{"M","m","m"},{"N","n","n"},
    {"P","p","p"},{"R","\xc9\xb9","\xc9\xbe"},{"S","s","s"},{"SH","\xca\x83","\xc9\x95"},
    {"T","t","t"},{"TH","\xce\xb8","s"},{"V","v","v"},{"W","w","w"},
    {"Y","j","j"},{"Z","z","z"},{"ZH","\xca\x92","d\xcd\xa1\xca\x91"}
};
} // namespace japanese_detail

// Isolated consonants use a separate MIDI gate. Do not invent a following
// vowel or apply CV coarticulation. Returned tokens point to static literals.
struct JapaneseConsonant {
    enum class Issue { exact, approximation, language, alphabet, sequence, unknown, unsupported };
    enum class Mode { none, voicedStop, unvoiced, nasal, voiced };
    Issue issue;
    unsigned index;
    const char* sourceIpa=nullptr;
    const char* target=nullptr;
    Mode mode=Mode::none;
};

inline JapaneseConsonant planJapaneseConsonant(const FormantLyric& lyric,unsigned index) noexcept {
    using Issue=JapaneseConsonant::Issue;
    using Mode=JapaneseConsonant::Mode;
    if (lyric.language!="en" && lyric.language!="en-US" && lyric.language!="en-GB")
        return {Issue::language,index};
    const bool ipa=lyric.alphabet=="ipa";
    if (!ipa && lyric.alphabet!="arpabet") return {Issue::alphabet,index};
    if (index>=lyric.symbols.size() || lyric.symbols[index].empty()) return {Issue::sequence,index};
    const auto& token=lyric.symbols[index];
    if (token==(ipa?"ŋ":"NG")) return {Issue::approximation,index,"ŋ","ɴ",Mode::nasal};
    for (const auto& c:japanese_detail::consonants) {
        if (token!=(ipa?c.source:c.arpa)) continue;
        const std::string_view target=c.target;
        Mode mode=Mode::none;
        if (target=="b" || target=="d" || target=="ɡ") mode=Mode::voicedStop;
        else if (target=="m" || target=="n") mode=Mode::nasal;
        else if (target=="p" || target=="t" || target=="k" || target=="s" ||
                 target=="ɕ" || target=="ɸ" || target=="h" || target=="t͡ɕ")
            mode=Mode::unvoiced;
        if (mode==Mode::none) return {Issue::unsupported,index,c.source};
        return {target==c.source?Issue::exact:Issue::approximation,index,c.source,c.target,mode};
    }
    return {Issue::unknown,index};
}

// Explicit opt-in. Synthetic routes do not authorize recording substitutions.
inline JapaneseConsonant planSyntheticConsonant(const FormantLyric& lyric,unsigned index) noexcept {
    using Plan=JapaneseConsonant;
    auto p=planJapaneseConsonant(lyric,index);
    if (p.issue==Plan::Issue::unsupported && p.sourceIpa) {
        for (auto token:{"ð","dʒ","l","ɹ","v","w","j","z","ʒ"})
            if (std::string_view(p.sourceIpa)==token) p.mode=Plan::Mode::voiced;
    }
    if (p.mode==Plan::Mode::voiced || p.mode==Plan::Mode::nasal) {
        p.issue=Plan::Issue::exact;
        p.target=p.sourceIpa;
    }
    return p;
}

inline JapaneseCV planJapaneseCV(const FormantLyric& lyric,uint64_t duration48) {
    using Issue=JapaneseCV::Issue;
    if (lyric.language!="en" && lyric.language!="en-US" && lyric.language!="en-GB")
        return {Issue::language};
    const bool ipa=lyric.alphabet=="ipa";
    if (!ipa && lyric.alphabet!="arpabet") return {Issue::alphabet};
    const auto& phones=lyric.symbols;
    if (phones.empty() || phones.size()>2 || phones.front().empty() || phones.back().empty())
        return {Issue::sequence};
    if (!duration48) return {Issue::timing};
    using japanese_detail::Map;
    constexpr Map vowels[]={
        {"AA","\xc9\x91","a"},{"AE","\xc3\xa6","a"},{"AH","\xca\x8c","a"},{"AO","\xc9\x94","o"},
        {"EH","\xc9\x9b","e"},{"ER","\xc9\x9d","a"},{"IH","\xc9\xaa","i"},{"IY","i","i"},
        {"UH","\xca\x8a","\xc9\xaf"},{"UW","u","\xc9\xaf"}
    };
    JapaneseCV result{Issue::approximation};
    const char* original=nullptr;
    if (phones.size()==2) {
        for (const auto& c:japanese_detail::consonants) {
            if (phones.front()!=(ipa?c.source:c.arpa)) continue;
            original=c.source;
            result.onset=c.target;
            break;
        }
        if (!original) return {Issue::onset};
    }
    for (const auto& v:vowels)
        if (phones.back()==(ipa?v.source:v.arpa)) { result.first=v.target; break; }
    if (!result.first) {
        FormantLyric nucleus{"",{},lyric.language,lyric.alphabet,{phones.back()}};
        const auto glide=planVowelGlide(nucleus,duration48);
        if (glide.issue==VowelGlide::Issue::tooShort) return {Issue::timing};
        if (glide.issue!=VowelGlide::Issue::approximation) return {Issue::nucleus};
        result.first=glide.first;
        result.second=glide.second;
        result.split48=glide.split48;
    }
    if (original) {
        const std::string_view onset=result.onset,vowel=result.first;
        if (vowel=="i") {
            if (onset=="s") result.onset="\xc9\x95";
            else if (onset=="t") result.onset="t\xcd\xa1\xc9\x95";
            else if (onset=="h") result.onset="\xc3\xa7";
        } else if (vowel=="\xc9\xaf") {
            if (onset=="h") result.onset="\xc9\xb8";
            else if (onset=="t") result.onset="t\xcd\xa1s";
        }
        result.onsetChanged=std::string_view(original)!=result.onset;
    }
    return result;
}

// Explicit one-syllable segmentation for CV banks. Extra consonants require
// host-specified support vowels in the source alphabet. No guessing or G2P.
struct SyllableGroup {
    unsigned count; // consecutive source tokens
    uint64_t duration48;
    std::string support{}; // empty only on the main V or CV
};

struct JapaneseSyllable {
    struct Part {
        unsigned firstPhone,count;
        bool support;
        uint64_t start48;
        JapaneseCV target;
    };
    JapaneseCV::Issue issue=JapaneseCV::Issue::sequence;
    unsigned group=0;
    std::vector<Part> parts{};
};

inline JapaneseSyllable planJapaneseSyllable(const FormantLyric& input,
                                             const std::vector<SyllableGroup>& groups) {
    using Issue=JapaneseCV::Issue;
    if (groups.empty() || groups.size()>32) return {};
    JapaneseSyllable result;
    unsigned cursor=0;
    uint64_t start=0;
    bool main=false;
    for (unsigned i=0;i<groups.size();++i) {
        const auto& g=groups[i];
        const bool extra=!g.support.empty();
        if (!g.count || g.count>(extra?1u:2u) || cursor+g.count>input.symbols.size() ||
            (!extra && main)) return {Issue::sequence,i};
        if (!g.duration48 || g.duration48>UINT64_MAX-start) return {Issue::timing,i};
        FormantLyric unit{"",{},input.language,input.alphabet,{}};
        unit.symbols.assign(input.symbols.begin()+cursor,input.symbols.begin()+cursor+g.count);
        if (extra) unit.symbols.push_back(g.support);
        const auto cv=planJapaneseCV(unit,g.duration48);
        if (cv.issue!=Issue::approximation) return {cv.issue,i};
        if (extra && cv.second) return {Issue::nucleus,i};
        result.parts.push_back({cursor,g.count,extra,start,cv});
        cursor+=g.count;
        start+=g.duration48;
        if (!extra) main=true;
    }
    if (!main || cursor!=input.symbols.size()) return {Issue::sequence,unsigned(groups.size())};
    result.issue=Issue::approximation;
    return result;
}

// Worker. One explicitly tokenized English syllable. The note starts at
// its main vowel. A preceding support group can therefore need preroll.
// Pickups are in derived group order, one per V/CV, excluding offglides.
inline JapaneseSyllable timeJapaneseSyllable(const FormantLyric& input,
        const std::string& support,uint64_t duration48,
        const std::vector<uint32_t>& pickups48={}) {
    using Issue=JapaneseCV::Issue;
    const auto size=input.symbols.size();
    if (!size || size>33) return {};
    unsigned vowel=unsigned(size);
    for (unsigned i=0;i<size;++i) {
        const auto probe=planJapaneseCV({"",{},input.language,input.alphabet,{input.symbols[i]}},1152);
        if (probe.issue==Issue::nucleus) continue;
        if (probe.issue!=Issue::approximation) return {probe.issue,i};
        if (vowel<size) return {Issue::sequence,i};
        vowel=i;
    }
    if (vowel==size) return {Issue::nucleus,0};
    const unsigned main=vowel?vowel-1:0;
    const unsigned count=unsigned(size)-(vowel?1u:0u);
    if (count>32 || (count>1 && support.empty()) ||
        (!pickups48.empty() && pickups48.size()!=count)) return {};
    auto pickup=[&](unsigned i)->uint64_t {return pickups48.empty()?0:pickups48[i];};
    // Leave 32 ms of voiced support after each pickup. Reserve at least
    // 45% of the note for the main vowel, including any offglide.
    constexpr uint64_t hold=1536;
    uint64_t tail=0;
    for (unsigned i=main+1;i<count;++i) tail+=hold+pickup(i);
    if (!duration48 || tail>duration48/100*55+duration48%100*55/100)
        return {Issue::timing,main};
    std::vector<SyllableGroup> groups;
    for (unsigned i=0;i<count;++i) {
        const auto lead=i+1<count?pickup(i+1):0;
        if (i==main) groups.push_back({vowel?2u:1u,duration48-tail+lead,{}});
        else groups.push_back({1,hold+lead,support});
    }
    auto result=planJapaneseSyllable(input,groups);
    if (result.issue!=Issue::approximation) return result;
    const auto split=result.parts[main].target.split48;
    if (split && duration48-tail<=split) return {Issue::timing,main};
    return result;
}
} // namespace ostf::singing
