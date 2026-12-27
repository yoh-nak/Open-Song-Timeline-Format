// SPDX-License-Identifier: MIT
#pragma once
#include "katakana_word.hpp"

namespace ostf::singing {

struct KanaWord {
    enum class Issue { ok, input, language, kana, closure, limit };
    struct Unit {
        unsigned byteOffset,bytes,morae;
        bool nasal,support;
        bool closureAfter=false;
    };
    Issue issue;
    unsigned byteOffset=0;
    WordPronunciation render{};
    std::vector<Unit> units{};
};

// Worker only. Decode the kana blocks explicitly and retain input byte ranges.
// Never guess an unknown character or rewrite an authored reading.
inline KanaWord readKanaWord(const FormantLyric& input,bool allowClosures) {
    using I=KanaWord::Issue;
    if (input.language!="ja" && input.language!="ja-JP") return {I::language};
    const auto& text=input.pronunciation?*input.pronunciation:input.text;
    if (input.text.empty() || input.text.find('\0')!=std::string::npos || text.empty() ||
        !input.alphabet.empty() || !input.symbols.empty()) return {I::input};
    if (text.size()>768) return {I::limit};
    auto code=[&](unsigned pos)->char32_t {
        if (pos+3>text.size()) return 0;
        const auto* p=reinterpret_cast<const unsigned char*>(text.data()+pos);
        if (p[0]!=0xe3 || p[1]<0x81 || p[1]>0x83 || p[2]<0x80 || p[2]>0xbf) return 0;
        return 0x3000+(p[1]-0x80)*64+p[2]-0x80;
    };
    auto folded=[](char32_t c){return c>=U'ァ' && c<=U'ヶ'?char32_t(c-0x60):c;};
    KanaWord out{I::ok};
    auto& reading=out.render;
    bool supports=input.text==text;
    unsigned extended=0;
    for (unsigned i=0;i<text.size();) {
        const auto start=i;
        const auto original=code(i);
        i+=3;
        if (original==U'ー') {
            if (out.units.empty() || out.units.back().closureAfter) return {I::kana,start};
            auto& unit=out.units.back();
            if (unit.morae++==1) ++extended;
            unit.bytes+=3;
            continue;
        }
        if (out.units.size()>=64) return {I::limit,start};
        supports=supports && original>=U'ァ' && original<=U'ヶ';
        auto c=folded(original);
        if (c==U'っ') {
            if (!allowClosures || out.units.empty() || out.units.back().closureAfter)
                return {I::closure,start};
            out.units.back().closureAfter=true;
            out.units.back().bytes+=3;
            supports=false;
            continue;
        }
        if (c<U'ぁ' || c>U'ゖ') return {I::kana,start};
        const auto mark=code(i);
        if (mark==0x3099 || mark==0x309a) {
            constexpr std::u32string_view voiced=U"かきくけこさしすせそたちつてとはひふへほ";
            constexpr std::u32string_view plosive=U"はひふへほ";
            if (mark==0x3099 && c==U'う') c=U'ゔ';
            else if (mark==0x3099 && voiced.find(c)!=voiced.npos) ++c;
            else if (mark==0x309a && plosive.find(c)!=plosive.npos) c+=2;
            else return {I::kana,i};
            i+=3;
        }
        const char bytes[]={char(0xe3),char(0x80+((c-0x3000)>>6)),char(0x80+(c&63))};
        std::string onset,vowel;
        if (!lyric_detail::kana(std::string_view(bytes,3),onset,vowel)) {
            struct Extra { char32_t kana; const char *onset,*vowel; };
            constexpr Extra extras[]={{U'ざ',"z","a"},{U'じ',"d͡ʑ","i"},{U'ず',"z","ɯ"},
                {U'ぜ',"z","e"},{U'ぞ',"z","o"},{U'ぢ',"d͡ʑ","i"},{U'づ',"z","ɯ"},
                {U'や',"j","a"},{U'ゆ',"j","ɯ"},{U'よ',"j","o"},{U'わ',"w","a"},
                {U'ゐ',"w","i"},{U'ゑ',"w","e"},{U'を',"w","o"},{U'ゔ',"v","ɯ"}};
            for (auto e:extras) if (e.kana==c) { onset=e.onset; vowel=e.vowel; break; }
            if (vowel.empty()) return {I::kana,start};
        }
        const auto small=folded(code(i));
        const bool palatal=small==U'ゃ' || small==U'ゅ' || small==U'ょ';
        constexpr std::u32string_view suffix=U"ぁぃぅぇぉゃゅょ";
        const auto n=suffix.find(small);
        if (n!=suffix.npos) {
            if (vowel=="ɴ") return {I::kana,i};
            if (palatal) {
                if ((vowel!="i" && c!=U'て' && c!=U'で') || onset.empty()) return {I::kana,i};
                if (onset!="ɕ" && onset!="t͡ɕ" && onset!="d͡ʑ") {
                    if (onset=="ç") onset="h";
                    onset+="ʲ";
                }
            } else if (c==U'う' && (n==1 || n==3 || n==4)) onset="w";
            else if (c==U'く' || c==U'ぐ') onset+="ʷ";
            else if (c==U'い' && n==3) onset="j";
            else if (vowel=="i" && n==3 && !onset.empty()) {
                if (onset=="ç") onset="h";
                if (onset!="ɕ" && onset!="t͡ɕ" && onset!="d͡ʑ") onset+="ʲ";
            } else if ((c==U'す' || c==U'ず') && n==1) {
                // Preserve /s/ and /z/ rather than palatalizing to し or じ.
            }
            else if (c!=U'ふ' && c!=U'ゔ' && c!=U'て' && c!=U'で' && c!=U'と' &&
                     c!=U'ど' && c!=U'し' && c!=U'じ' && c!=U'ち' && c!=U'つ')
                return {I::kana,i};
            constexpr const char* vowels[]={"a","i","ɯ","e","o","a","ɯ","o"};
            vowel=vowels[n];
            supports=false;
            i+=3;
        }
        const bool support=std::u32string_view(U"とどすふくぐぶぷむる").find(c)!=std::u32string_view::npos;
        out.units.push_back({start,i-start,1,vowel=="ɴ",support});
        FormantLyric row{input.text,input.pronunciation,input.language,"ipa",{}};
        if (!onset.empty()) row.symbols.push_back(onset);
        row.symbols.push_back(vowel);
        reading.syllables.push_back(std::move(row));
    }
    for (const auto& u:out.units) if (u.morae==1 && !u.support) supports=false;
    for (auto& u:out.units) u.support=supports && extended==1 && u.morae==1;
    reading.source=input.pronunciation?WordPronunciation::Source::reading:WordPronunciation::Source::display;
    reading.issue=WordPronunciation::Issue::ok;
    return out;
}

inline KanaWord readKanaWord(const FormantLyric& input) {
    return readKanaWord(input,false);
}

// Relative to a timed unit, including its following small tsu.
// Return zero for a collapsed vowel or closure. No extra recording needed.
inline uint32_t kanaVowelFrames(const KanaWord::Unit& unit,uint32_t frames48) noexcept {
    if (!unit.morae || unit.morae>256) return 0;
    if (!unit.closureAfter) return frames48;
    const uint64_t weight=unit.morae*(unit.nasal?72u:100u);
    const auto end=uint32_t((frames48*weight+(weight+48)/2)/(weight+48));
    return end<frames48?end:0;
}

inline KatakanaTiming timeKanaWord(const KanaWord& word,unsigned first,unsigned count,uint32_t duration48) {
    using I=KatakanaTiming::Issue;
    if (word.issue!=KanaWord::Issue::ok || word.units.empty() || word.units.size()>64 ||
        word.units.size()!=word.render.syllables.size()) return {I::alignment,first};
    if (!count || first>=word.units.size() || count>word.units.size()-first) return {I::range,first};
    if (duration48<count) return {I::duration,first};
    unsigned morae=0;
    for (unsigned i=first;i<first+count;++i) {
        const auto m=word.units[i].morae;
        if (!m || m>256-morae) return {I::alignment,i};
        morae+=m;
    }
    // Short notes reduce support weight from 100% at 115 ms to 40% at 45 ms.
    const uint64_t low=45*48*morae,span=70*48*morae;
    const auto delta=std::clamp<uint64_t>(duration48,low,low+span)-low;
    // Below the upper threshold duration48 <= 115*48*256, so the
    // weighted numerator fits uint64_t. Above it cancel the common span.
    const auto weight=[&](const KanaWord::Unit& u)->uint64_t {
        const uint64_t closure=u.closureAfter?48u:0u;
        if (delta==span) return u.morae*(u.nasal?72u:100u)+closure;
        return closure*span+u.morae*(u.support?40*span+60*delta:(u.nasal?72:100)*span);
    };
    uint64_t total=0,used=0;
    for (unsigned i=first;i<first+count;++i) total+=weight(word.units[i]);
    KatakanaTiming out{I::ok};
    out.edges48.push_back(0);
    for (unsigned i=first;i<first+count;++i) {
        used+=weight(word.units[i]);
        const auto end=uint32_t((duration48*used+total/2)/total);
        if (end<=out.edges48.back() || !kanaVowelFrames(word.units[i],end-out.edges48.back()))
            return {I::duration,i};
        out.edges48.push_back(end);
    }
    return out;
}
namespace kana_detail {
// A single Japanese mora, in the host's written reading. No segmentation
// of an unknown Latin word, vowel insertion or spelling repair.
inline KanaWord roman(const FormantLyric& source,std::string_view token) {
    struct Onset { std::string_view letters; const char* ipa; };
    static constexpr Onset table[]={
        {"",""},{"k","k"},{"g","ɡ"},{"s","s"},{"z","z"},{"t","t"},{"d","d"},
        {"n","n"},{"h","h"},{"b","b"},{"p","p"},{"m","m"},{"r","ɾ"},{"y","j"},
        {"w","w"},{"sh","ɕ"},{"j","d͡ʑ"},{"ch","t͡ɕ"},{"ts","t͡s"},{"f","ɸ"},{"v","v"},
        {"ky","kʲ"},{"gy","ɡʲ"},{"ny","nʲ"},{"hy","hʲ"},{"by","bʲ"},{"py","pʲ"},
        {"my","mʲ"},{"ry","ɾʲ"},{"sy","ɕ"},{"zy","d͡ʑ"},{"ty","t͡ɕ"},{"kw","kʷ"},{"gw","ɡʷ"}
    };
    const bool nasal=token=="n" || token=="nn";
    auto syllable=source;
    syllable.alphabet="ipa";
    if (nasal) syllable.symbols={"ɴ"};
    else {
        constexpr std::string_view vowels="aiueo";
        constexpr const char* symbols[]={"a","i","ɯ","e","o"};
        if (token.empty()) return {KanaWord::Issue::input};
        const auto n=vowels.find(token.back());
        if (n==vowels.npos) return {KanaWord::Issue::kana};
        const auto prefix=token.substr(0,token.size()-1);
        for (const auto& item:table) if (item.letters==prefix) {
            // Match the Japanese allophone already used by ひ and ヒ.
            if (!prefix.empty()) syllable.symbols.push_back(token=="hi"?"ç":item.ipa);
            syllable.symbols.push_back(symbols[n]);
            break;
        }
        if (syllable.symbols.empty()) return {KanaWord::Issue::kana};
    }
    KanaWord out{KanaWord::Issue::ok};
    out.units.push_back({0,unsigned(token.size()),1,nasal,false});
    out.render.issue=WordPronunciation::Issue::ok;
    out.render.source=source.pronunciation?WordPronunciation::Source::reading:WordPronunciation::Source::display;
    out.render.syllables.push_back(std::move(syllable));
    return out;
}

// Strict Japanese aliases and host-selected Japanese notes never consult
// an English dictionary. Keep readKanaWord itself kana-only.
inline KanaWord reading(const FormantLyric& source) {
    const auto& text=source.pronunciation?*source.pronunciation:source.text;
    if (text.size()>3 || text.empty() || text.find_first_not_of(
            "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")!=std::string::npos)
        return readKanaWord(source);
    if (source.language!="ja" && source.language!="ja-JP") return {KanaWord::Issue::language};
    if (source.text.empty() || source.text.find('\0')!=std::string::npos ||
        !source.alphabet.empty() || !source.symbols.empty()) return {KanaWord::Issue::input};
    auto token=text;
    for (auto& c:token) if (c>='A' && c<='Z') c=char(c+32);
    return roman(source,token);
}
} // namespace kana_detail
} // namespace ostf::singing
