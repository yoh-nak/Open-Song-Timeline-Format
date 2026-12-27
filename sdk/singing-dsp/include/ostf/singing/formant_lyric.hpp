// SPDX-License-Identifier: MIT
#pragma once
#include "formant_syllable.hpp"
#include <optional>
#include <utility>

namespace ostf::singing {

// One lyric unit, one host-selected variant. Preserve text and phonetics even
// when this bank cannot render them. UTF-8, no token splitting or guessing.
struct FormantLyric {
    std::string text;
    std::optional<std::string> pronunciation{};
    std::string language{};
    std::string alphabet{};
    std::vector<std::string> symbols{};
};

enum class LyricIssue {
    none, unsupportedAlphabet, unsupportedLanguage, unsupportedReading,
    invalidSequence, unsupportedOnset, unsupportedNucleus, missingBankPhone,
    invalidTiming, invalidNote
};

struct PreparedLyric {
    FormantLyric input;
    enum class Source { display, pronunciation, explicitPhones } source=Source::display;
    std::string onset{},nucleus{};
    LyricIssue issue=LyricIssue::none;
    unsigned vowelFrame=0; // source at 48 kHz
    VocalEvent on{};
    std::unique_ptr<FormantSyllable> cv{};

    // Only inferred nasal readings may assimilate before another syllable.
    std::string_view nasalReading() const noexcept {
        if (issue!=LyricIssue::none || nucleus!="\xc9\xb4") return {};
        if (source==Source::explicitPhones) return nucleus;
        return input.pronunciation ? *input.pronunciation : input.text;
    }
};

namespace lyric_detail {
// Shared by explicit mora timing and the live resonator.
inline bool liveOnset(std::string_view onset) noexcept {
    for (auto s:{"","m","n","ɴ","ɾ","k","ɡ","t","d","p","b","s","ɕ","z","d͡ʑ","t͡ɕ",
                 "t͡s","h","ç","ɸ","v","j","w","kʲ","ɡʲ","nʲ","mʲ","ɾʲ","bʲ","pʲ","hʲ","kʷ","ɡʷ","tʲ","dʲ"})
        if (onset==s) return true;
    return false;
}

inline bool manualMora(const FormantLyric& src) noexcept {
    if ((src.language!="ja" && src.language!="ja-JP") || src.alphabet!="ipa" ||
        src.symbols.empty() || src.symbols.size()>2) return false;
    const auto& v=src.symbols.back();
    if (v=="ɴ") return src.symbols.size()==1;
    if (v!="a" && v!="i" && v!="ɯ" && v!="u" && v!="e" && v!="o") return false;
    const auto& h=src.symbols.front();
    return src.symbols.size()==1 || (!h.empty() && h!="ɴ" && liveOnset(h));
}

// Single precomposed hiragana or katakana in the Python preview inventory.
// These two Unicode blocks differ by 0x60. Reject every other UTF-8 shape.
inline bool kana(std::string_view text,std::string& onset,std::string& nucleus) {
    if (text.size()!=3 || static_cast<unsigned char>(text[0])!=0xe3) return false;
    const unsigned b=static_cast<unsigned char>(text[1]),c=static_cast<unsigned char>(text[2]);
    if (b<0x81 || b>0x83 || c<0x80 || c>0xbf) return false;
    unsigned code=0x3000+64*(b-0x80)+c-0x80;
    if (code>=0x30a1 && code<=0x30f6) code-=0x60;
    if (code==0x3093) { nucleus="\xc9\xb4"; return true; }
    struct Row { const char* consonant; unsigned kana[5]; };
    // Columns a, i, ɯ, e, o. Zero cells have no such pronunciation.
    static constexpr Row rows[]={
        {"", {0x3042,0x3044,0x3046,0x3048,0x304a}}, // あ
        {"k",{0x304b,0x304d,0x304f,0x3051,0x3053}},
        {"\xc9\xa1",{0x304c,0x304e,0x3050,0x3052,0x3054}},
        {"s",{0x3055,0,0x3059,0x305b,0x305d}},
        {"\xc9\x95",{0,0x3057,0,0,0}}, // し
        {"t",{0x305f,0,0,0x3066,0x3068}},
        {"t\xcd\xa1\xc9\x95",{0,0x3061,0,0,0}}, // ち
        {"t\xcd\xa1s",{0,0,0x3064,0,0}}, // つ
        {"d",{0x3060,0,0,0x3067,0x3069}},
        {"n",{0x306a,0x306b,0x306c,0x306d,0x306e}},
        {"h",{0x306f,0,0,0x3078,0x307b}},
        {"\xc3\xa7",{0,0x3072,0,0,0}}, // ひ
        {"\xc9\xb8",{0,0,0x3075,0,0}}, // ふ
        {"b",{0x3070,0x3073,0x3076,0x3079,0x307c}},
        {"p",{0x3071,0x3074,0x3077,0x307a,0x307d}},
        {"m",{0x307e,0x307f,0x3080,0x3081,0x3082}},
        {"\xc9\xbe",{0x3089,0x308a,0x308b,0x308c,0x308d}}
    };
    static constexpr const char* vowels[]={"a","i","\xc9\xaf","e","o"};
    for (const auto& row:rows) for (unsigned i=0;i<5;++i)
        if (row.kana[i]==code) {
            onset=row.consonant;
            nucleus=vowels[i];
            return true;
        }
    return false;
}
// Match _onset_frames on its 24 kHz grid, expressed in 48 kHz frames.
inline unsigned pickup(std::string_view onset,unsigned gateFrames) noexcept {
    if (onset.empty()) return 0;
    unsigned cap=1680;
    if (onset=="\xc9\xbe") cap=1008; // ɾ
    else if (onset=="\xc9\x95") cap=2160; // ɕ
    else if (onset=="\xc3\xa7") cap=1728;
    else if (onset=="\xc9\xb8") cap=1536;
    else if (onset=="t\xcd\xa1s") cap=2400;
    else if (onset=="t\xcd\xa1\xc9\x95") cap=2592;
    return 2*std::min(cap,gateFrames/6);
}
} // namespace lyric_detail

// Shared worker resolution for synthetic and recorded notes. The caller
// checks the resolved tokens against the chosen bank before playback.
inline PreparedLyric resolveLyric(FormantLyric input) {
    PreparedLyric out{std::move(input)};
    const auto& unit=out.input;
    using Issue=LyricIssue;
    using Source=PreparedLyric::Source;
    if (!unit.alphabet.empty() || !unit.symbols.empty()) {
        out.source=Source::explicitPhones;
        if (unit.alphabet!="ipa") out.issue=Issue::unsupportedAlphabet;
        else if (unit.symbols.empty() || unit.symbols.size()>2 ||
                 unit.symbols.front().empty() || unit.symbols.back().empty())
            out.issue=Issue::invalidSequence;
        else {
            if (unit.symbols.size()==2) out.onset=unit.symbols.front();
            out.nucleus=unit.symbols.back();
            if (!out.onset.empty() && out.nucleus=="\xc9\xb4") out.issue=Issue::invalidSequence;
        }
    } else {
        if (unit.pronunciation) out.source=Source::pronunciation;
        const auto& reading=unit.pronunciation ? *unit.pronunciation : unit.text;
        if (!unit.language.empty() && unit.language!="ja" && unit.language!="ja-JP")
            out.issue=Issue::unsupportedLanguage;
        else if (!lyric_detail::kana(reading,out.onset,out.nucleus)) out.issue=Issue::unsupportedReading;
    }
    return out;
}

// Control thread. Keep bank and returned CV alive through playback and seek.
// On failure no playable event is published. MIDI channel is one-based.
inline PreparedLyric prepareLyric(const FormantInstrument& bank,FormantLyric input,
        unsigned channel,unsigned key,unsigned velocity,std::optional<unsigned> onsetFrames,
        std::uint32_t seed,unsigned gateFrames=0) {
    using Issue=LyricIssue;
    auto out=resolveLyric(std::move(input));
    if (out.issue!=Issue::none) return out;
    out.vowelFrame=onsetFrames.value_or(lyric_detail::pickup(out.onset,gateFrames));
    VocalEvent event{};
    if (!FormantInstrument::recognizesNucleus(out.nucleus)) out.issue=Issue::unsupportedNucleus;
    else if (channel<1 || channel>16 || key<36 || key>96 || velocity<1 || velocity>127)
        out.issue=Issue::invalidNote;
    else if (bank.midi(event,0,0x90+channel-1,key,velocity,out.nucleus)!=FormantInstrument::Result::ok)
        out.issue=Issue::missingBankPhone;
    else if (out.onset.empty() ? out.vowelFrame!=0 : out.vowelFrame<480 || out.vowelFrame>14400)
        out.issue=Issue::invalidTiming;
    else if (!out.onset.empty()) {
        try {
            out.cv=FormantSyllable::prepare(bank,key,out.onset,out.nucleus,out.vowelFrame,seed);
            event.sample=out.cv->sample();
        } catch (const std::invalid_argument&) {
            // Key, timing and nucleus were checked above.
            out.issue=Issue::unsupportedOnset;
        }
    }
    if (out.issue==Issue::none) out.on=event;
    return out;
}
} // namespace ostf::singing
