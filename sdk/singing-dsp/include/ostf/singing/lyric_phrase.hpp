// SPDX-License-Identifier: MIT
#pragma once
#include "kana_word.hpp"

namespace ostf::singing {

struct LyricPhrase {
    enum class Issue { ok, limit, spelling, language, lookup, count, reading, manual, kana, phones };
    enum class Mark { none, length, closure };
    struct Unit {
        WordPronunciation render{};
        KanaWord kana{KanaWord::Issue::input};
        KatakanaWord alignment{KatakanaWord::Issue::input};
        Mark mark=Mark::none;
    };
    struct Word {
        unsigned offset,bytes,first,count; // UTF-8 phrase span, then source unit range
        Issue issue;
        unsigned unit; // first affected unit on failure
        WordPronunciation dictionary{};
    };
    Issue issue=Issue::ok;
    std::vector<Unit> units{};
    std::vector<Word> words{};
};

namespace phrase_detail {
inline std::string spelling(std::string_view s) {
    constexpr std::string_view marks[]={".",",","!","?",";",":","\"","(",")",
        "…","“","”","、","。","「","」","『","』","！","？","（","）"," ","\t","\r","\n"};
    while (!s.empty()) {
        auto n=s.size();
        for (auto m:marks) {
            if (s.substr(0,m.size())==m) s.remove_prefix(m.size());
            if (s.size()>=m.size() && s.substr(s.size()-m.size())==m) s.remove_suffix(m.size());
        }
        if (s.size()==n) break;
    }
    std::string result;
    while (!s.empty()) {
        if (s.substr(0,3)=="’") { result+='\''; s.remove_prefix(3); }
        else {
            const char c=s.front();
            result+=c>='A' && c<='Z'?char(c+32):c;
            s.remove_prefix(1);
        }
    }
    return result;
}
} // namespace phrase_detail

// Worker. One written word may cover several units in score order. The
// projection never modifies source bytes or publishes half of a failed word.
namespace phrase_detail {
inline bool latin(std::string_view s) {
    return !s.empty() && s.find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'-")==s.npos;
}

inline LyricPhrase align(std::string_view phrase,const std::vector<FormantLyric>& units,
                                   const LexiconKey& key,const std::vector<LexiconEntry>& candidates,bool marks) {
    using P=LyricPhrase;
    using I=P::Issue;
    using W=WordPronunciation;
    using phrase_detail::spelling;
    if (phrase.size()>65536 || units.size()>4096 || candidates.size()>4096) return {I::limit};
    for (const auto& u:units)
        if (u.text.size()>768 || (u.pronunciation && u.pronunciation->size()>768)) return {I::limit};
    P out;
    out.units.resize(units.size());
    auto project=[&](P::Word& w,const std::string& token) {
        const auto& lang=units[w.first].language;
        std::vector<P::Unit> rows(w.count);
        for (unsigned j=0;j<w.count;++j) {
            w.unit=w.first+j;
            const auto& u=units[w.unit];
            if (u.language!=lang) return I::language;
            if (u.alphabet.empty() && u.symbols.empty()) continue;
            if (w.count!=1) return I::manual;
            auto& r=out.units[w.unit].render;
            r=resolveWordPronunciation(u,key,{});
            return r.issue==W::Issue::ok?I::ok:I::phones;
        }
        w.unit=w.first;
        // Only an explicitly undetermined language opts into dictionary
        // precedence. A conflicting version or variant is never a miss.
        auto target=lang;
        const auto& input=units[w.first];
        const auto& value=input.pronunciation?*input.pronunciation:input.text;
        if (lang=="und") {
            if (w.count!=1) return I::language;
            target="ja";
            if (latin(value)) {
                auto& d=w.dictionary;
                const auto lookup=spelling(value);
                d=resolveWordPronunciation({lookup,{},"en"},key,candidates);
                if (d.issue==W::Issue::missing && !key.variant.empty())
                    for (const auto& entry:candidates)
                        if (entry.language=="en" && entry.key.id==key.id && entry.spelling==lookup)
                            return I::lookup;
                if (d.issue==W::Issue::ok) target="en";
                else if (d.issue!=W::Issue::missing) return I::lookup;
            }
        }
        if (target=="ja" || target=="ja-JP") {
            for (unsigned j=0;j<w.count;++j) {
                w.unit=w.first+j;
                auto& row=rows[j];
                auto src=units[w.unit];
                src.language=target;
                const auto& written=src.pronunciation?*src.pronunciation:src.text;
                if (latin(written)) {
                    const auto name=spelling(written);
                    if (marks && (name=="cl" || name=="xtsu")) {
                        row.mark=P::Mark::closure;
                        continue;
                    }
                    row.kana=kana_detail::roman(src,name);
                    if (row.kana.issue!=KanaWord::Issue::ok)
                        return lang=="und"?I::lookup:I::kana;
                    row.render=row.kana.render;
                    continue;
                }
                const auto head=std::string_view(written).substr(0,3);
                if (marks && (head=="ー" || head=="っ" || head=="ッ")) {
                    row.mark=head=="ー"?P::Mark::length:P::Mark::closure;
                    if (written.size()==3) continue;
                    auto rest=src;
                    if (src.pronunciation) rest.pronunciation=written.substr(3);
                    else rest.text=written.substr(3);
                    row.kana=readKanaWord(rest,true);
                    for (auto& m:row.kana.units) m.byteOffset+=3;
                    for (auto& s:row.kana.render.syllables) {
                        s.text=src.text;
                        s.pronunciation=src.pronunciation;
                    }
                } else row.kana=readKanaWord(src,true);
                if (row.kana.issue!=KanaWord::Issue::ok) return I::kana;
                row.render=row.kana.render;
            }
        } else {
            if (target!="en" && target!="en-US" && target!="en-GB") return I::language;
            auto query=token;
            const auto& reading=units[w.first].pronunciation;
            const bool overrideWord=w.count==1 && reading &&
                reading->find_first_not_of("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'-")==std::string::npos;
            if (overrideWord) query=spelling(*reading);
            auto& dict=w.dictionary;
            if (lang!="und") dict=resolveWordPronunciation({query,{},target},key,candidates);
            if (dict.issue!=W::Issue::ok) return I::lookup;
            if (w.count>1 && dict.syllables.size()!=w.count) return I::count;
            for (unsigned j=0;j<w.count;++j) {
                w.unit=w.first+j;
                const auto& u=units[w.unit];
                auto& row=rows[j];
                auto& r=row.render;
                r.issue=W::Issue::ok;
                r.source=u.pronunciation?W::Source::reading:W::Source::display;
                r.selected=dict.selected;
                LexiconEntry part{dict.selected,target,query,"arpabet",{}};
                const unsigned end=w.count==1?unsigned(dict.syllables.size()):j+1;
                for (unsigned k=j;k<end;++k) {
                    auto syllable=dict.syllables[k];
                    if (syllable.alphabet!="arpabet") return I::phones;
                    const auto check=splitEnglishWord(dict.selected,target,query,syllable.symbols);
                    if (check.issue!=EnglishWord::Issue::ok || check.spans.size()!=1 ||
                        check.entry.syllables.front()!=syllable.symbols) return I::phones;
                    syllable.text=u.text;
                    syllable.pronunciation=u.pronunciation;
                    part.syllables.push_back(syllable.symbols);
                    r.syllables.push_back(std::move(syllable));
                    if (!dict.stress.empty()) r.stress.push_back(dict.stress[k]);
                }
                if (u.pronunciation && !overrideWord) {
                    part.stress=r.stress;
                    row.alignment=alignKatakanaWord({query,u.pronunciation,target},dict.selected,{part});
                    if (row.alignment.issue!=KatakanaWord::Issue::ok) return I::reading;
                    r=row.alignment.render;
                    for (auto& s:r.syllables) s.text=u.text;
                }
            }
        }
        std::move(rows.begin(),rows.end(),out.units.begin()+w.first);
        return I::ok;
    };
    constexpr auto separators=" \t\r\n,.;:!?";
    unsigned pos=0;
    for (auto start=phrase.find_first_not_of(separators);start!=phrase.npos;) {
        const auto end=std::min(phrase.find_first_of(separators,start),phrase.size());
        const auto token=spelling(phrase.substr(start,end-start));
        const unsigned offset=unsigned(start),bytes=unsigned(end-start);
        start=phrase.find_first_not_of(separators,end);
        if (token.empty()) continue;
        const unsigned first=pos;
        std::string joined;
        while (pos<units.size() && joined.size()<token.size()) joined+=spelling(units[pos++].text);
        P::Word word{offset,bytes,first,pos-first,I::spelling,first};
        if (joined==token) word.issue=project(word,token);
        if (out.issue==I::ok) out.issue=word.issue;
        out.words.push_back(std::move(word));
        if (joined!=token) return out;
    }
    if (pos!=units.size() || !pos) {
        if (out.issue==I::ok) out.issue=I::spelling;
        out.words.push_back({unsigned(phrase.size()),0,pos,unsigned(units.size()-pos),I::spelling,pos});
    }
    return out;
}
} // namespace phrase_detail

inline LyricPhrase alignLyricPhrase(std::string_view phrase,const std::vector<FormantLyric>& units,
                                   const LexiconKey& key,const std::vector<LexiconEntry>& candidates) {
    return phrase_detail::align(phrase,units,key,candidates,false);
}
} // namespace ostf::singing
