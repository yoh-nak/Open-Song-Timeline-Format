// SPDX-License-Identifier: MIT
#pragma once
#include "word_pronunciation.hpp"
#include "japanese_cv.hpp"

namespace ostf::singing {

// Opt-in comparison only. Keep the authored kana and the dictionary phones
// separate. No prefix may be published on a failed comparison.
struct KatakanaWord {
    enum class Issue { ok, input, lookup, alphabet, kana, sequence, mismatch, limit };
    enum class Role { support, nucleus, offglide };
    struct Link {
        unsigned syllable,firstPhone,phoneCount,byteOffset,bytes;
        Role role;
    };
    Issue issue;
    unsigned syllable=0,byteOffset=0;
    WordPronunciation dictionary{},render{};
    std::vector<Link> links{};
};

inline KatakanaWord alignKatakanaWord(const FormantLyric& source,const LexiconKey& key,
                                      const std::vector<LexiconEntry>& candidates) {
    using I=KatakanaWord::Issue;
    using R=KatakanaWord::Role;
    using W=WordPronunciation;
    if (!source.pronunciation || source.pronunciation->empty() || !source.alphabet.empty() ||
        !source.symbols.empty() || (source.language!="en" && source.language!="en-US" &&
                                   source.language!="en-GB")) return {I::input};
    const auto& text=*source.pronunciation;
    if (text.size()>64*3) return {I::limit};
    auto base=resolveWordPronunciation({source.text,{},source.language},key,candidates);
    if (base.issue!=W::Issue::ok) return {I::lookup,0,0,std::move(base)};
    struct Unit { unsigned start,length; std::string onset,vowel; };
    std::vector<Unit> kana;
    for (unsigned i=0;i<text.size();i+=3) {
        const auto c=std::string_view(text).substr(i,3);
        if (c=="ー" && !kana.empty() && kana.back().vowel!="ɴ" && kana.back().vowel!="ッ") {
            kana.back().length+=3;
            continue;
        }
        Unit u{i,3,{},{}};
        if (c=="ッ") u.vowel="ッ";
        else if (c=="ズ") { u.onset="z"; u.vowel="ɯ"; }
        else if (c<"ァ" || c>"ヶ" || !lyric_detail::kana(c,u.onset,u.vowel)) return {I::kana,0,i};
        kana.push_back(std::move(u));
    }
    KatakanaWord result{I::ok};
    auto& render=result.render;
    render.source=W::Source::reading;
    render.selected=base.selected;
    unsigned at=0;
    const auto offset=[&](){return at<kana.size()?kana[at].start:unsigned(text.size());};
    for (unsigned s=0;s<base.syllables.size();++s) {
        const auto& syllable=base.syllables[s];
        if (syllable.alphabet!="arpabet") return {I::alphabet,s,offset()};
        const auto& phones=syllable.symbols;
        const auto check=splitEnglishWord(base.selected,source.language,source.text,phones);
        if (check.issue!=EnglishWord::Issue::ok || check.spans.size()!=1 ||
            check.entry.syllables[0]!=phones) return {I::sequence,s,offset()};
        const unsigned vowel=check.spans[0].nucleus,main=vowel?vowel-1:0;
        const auto stress=base.stress.empty()?LexicalStress::unspecified:base.stress[s];
        const auto append=[&](R role,unsigned first,unsigned count,unsigned start) {
            const auto& u=kana[at++];
            result.links.push_back({s,first,count,start,u.start+u.length-start,role});
            FormantLyric row{source.text,source.pronunciation,"ja","ipa",{u.vowel}};
            if (!u.onset.empty()) row.symbols.insert(row.symbols.begin(),u.onset);
            render.syllables.push_back(std::move(row));
            render.stress.push_back(role==R::nucleus?stress:LexicalStress::unspecified);
        };
        const auto support=[&](const std::string& phone) {
            if (at>=kana.size() || kana[at].length!=3) return false;
            const auto& u=kana[at];
            if (u.vowel=="ɴ") return phone=="M" || phone=="N" || phone=="NG";
            if (u.vowel!="ɯ" && !(u.vowel=="o" && (phone=="T" || phone=="D"))) return false;
            auto cv=planJapaneseCV({"",{},"en","arpabet",{phone,u.vowel=="o"?"AO":"UW"}},48000);
            return cv.issue==JapaneseCV::Issue::approximation && cv.onset && u.onset==cv.onset;
        };
        for (unsigned j=0;j<main;++j) {
            if (!support(phones[j])) return {I::mismatch,s,offset()};
            append(R::support,j,1,offset());
        }
        auto target=planJapaneseCV({"",{},"en","arpabet",
            std::vector<std::string>(phones.begin()+main,phones.begin()+vowel+1)},48000);
        if (target.issue!=JapaneseCV::Issue::approximation) return {I::sequence,s,offset()};
        if (at>=kana.size()) return {I::mismatch,s,offset()};
        const auto& u=kana[at];
        const bool writtenO=u.vowel=="o" && (phones[vowel]=="AA" ||
            (phones[vowel]=="AH" && stress==LexicalStress::unstressed && vowel &&
             phones[main]=="T" && phones.size()==vowel+2 && phones.back()=="L"));
        if (u.onset!=(target.onset?target.onset:"") || (!writtenO && u.vowel!=target.first))
            return {I::mismatch,s,offset()};
        append(R::nucleus,main,vowel-main+1,offset());
        if (target.second && at<kana.size() && kana[at].onset.empty() &&
            kana[at].vowel==(std::string_view(target.second)=="u"?"ɯ":target.second))
            append(R::offglide,vowel,1,offset());
        for (unsigned j=vowel+1;j<phones.size();++j) {
            const auto start=offset();
            const auto& p=phones[j];
            const bool stop=p=="B" || p=="D" || p=="G" || p=="K" || p=="P" || p=="T";
            if (stop && at<kana.size() && kana[at].vowel=="ッ") ++at;
            if (at>=kana.size()) return {I::mismatch,s,offset()};
            const bool ts=p=="T" && j+1<phones.size() && phones[j+1]=="S" &&
                kana[at].onset=="t͡s" && kana[at].vowel=="ɯ" && kana[at].length==3;
            const bool dz=p=="D" && phones[j-1]=="N" && j+2==phones.size() &&
                phones[j+1]=="Z" && support("Z");
            if (!ts && !dz && !support(p)) return {I::mismatch,s,offset()};
            append(R::support,j,ts||dz?2:1,start);
            if (ts || dz) ++j;
        }
    }
    if (at!=kana.size()) return {I::mismatch,unsigned(base.syllables.size()),offset()};
    result.dictionary=std::move(base);
    render.issue=W::Issue::ok;
    return result;
}
struct KatakanaTiming {
    enum class Issue { ok, alignment, range, duration };
    Issue issue;
    unsigned unit=0;
    std::vector<uint32_t> edges48{};
};

// One host gate, in elapsed 48 kHz frames. Round cumulative positions,
// never individual lengths. Every packet must retain a nonempty interval.
inline KatakanaTiming timeKatakanaWord(const KatakanaWord& word,unsigned first,
                                       unsigned count,uint32_t duration48) {
    using I=KatakanaTiming::Issue;
    using R=KatakanaWord::Role;
    const auto size=word.links.size();
    if (word.issue!=KatakanaWord::Issue::ok || !size || size>64 ||
        word.dictionary.issue!=WordPronunciation::Issue::ok ||
        word.render.issue!=WordPronunciation::Issue::ok ||
        word.render.syllables.size()!=size || word.render.stress.size()!=size)
        return {I::alignment,first};
    if (!count || first>=size || count>size-first) return {I::range,first};
    if (duration48<count) return {I::duration,first};
    struct Weight { uint64_t ms=0,vowel=0; };
    std::vector<Weight> weights(count);
    Weight sum;
    for (unsigned k=0;k<count;++k) {
        const unsigned i=first+k;
        const auto& link=word.links[i];
        const auto& kana=word.render.syllables[i].pronunciation;
        if (!kana || link.syllable>=word.dictionary.syllables.size() ||
            !link.bytes || link.bytes>192 || link.bytes%3 || link.byteOffset>kana->size() ||
            link.bytes>kana->size()-link.byteOffset) return {I::alignment,i};
        const auto& phones=word.dictionary.syllables[link.syllable].symbols;
        if (link.firstPhone>=phones.size() || !link.phoneCount || link.phoneCount>2 ||
            link.phoneCount>phones.size()-link.firstPhone) return {I::alignment,i};
        auto& w=weights[k];
        if (link.role==R::support) {
            for (unsigned j=0;j<link.phoneCount;++j) {
                const auto& p=phones[link.firstPhone+j];
                // Written ンズ joins N directly to Z. ツ represents both T and S.
                if (j==0 && link.phoneCount==2 && p=="D" && phones[link.firstPhone+1]=="Z") continue;
                if (p=="B" || p=="D" || p=="G" || p=="K" || p=="P" || p=="T") w.ms+=32;
                else if (p=="CH" || p=="JH" || p=="F" || p=="S" || p=="SH" ||
                         p=="TH" || p=="Z" || p=="ZH") w.ms+=69;
                else if (p=="HH" || p=="DH" || p=="L" || p=="M" || p=="N" ||
                         p=="NG" || p=="R" || p=="V" || p=="W" || p=="Y") w.ms+=49;
                else return {I::alignment,i};
            }
        } else if (link.role==R::nucleus || link.role==R::offglide) {
            const bool stressed=word.dictionary.syllables.size()>1 &&
                                  word.render.stress[i]==LexicalStress::primary;
            w.vowel=(link.bytes/3)*(link.role==R::offglide?50u:stressed?135u:100u);
        } else return {I::alignment,i};
        sum.ms+=w.ms;
        sum.vowel+=w.vowel;
    }
    // Keep at least 45 percent of a mixed gate for voiced nuclei.
    const uint64_t frames=duration48;
    const auto budget=sum.vowel?std::min(sum.ms*48,(frames*55+50)/100):frames;
    KatakanaTiming out{I::ok};
    out.edges48.push_back(0);
    Weight used;
    for (unsigned k=0;k<count;++k) {
        used.ms+=weights[k].ms;
        used.vowel+=weights[k].vowel;
        const auto consonants=sum.ms?(budget*used.ms+sum.ms/2)/sum.ms:0;
        const auto vowels=sum.vowel?((frames-budget)*used.vowel+sum.vowel/2)/sum.vowel:0;
        const auto end=uint32_t(consonants+vowels);
        if (end<=out.edges48.back()) return {I::duration,first+k};
        out.edges48.push_back(end);
    }
    return out;
}
} // namespace ostf::singing
