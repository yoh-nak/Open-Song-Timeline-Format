// SPDX-License-Identifier: MIT
#pragma once
#include "japanese_cv.hpp"
#include "kana_word.hpp"
#include "recorded_articulation.hpp"
#include "vocal_line.hpp"
#include <type_traits>

namespace ostf::singing {

// Worker input. The lookup is scoped to one host-selected singer/revision.
// A nonempty result must reference the approved analysis of the same bytes.
struct CVRecording {
    const unsigned char* packet=nullptr;
    std::size_t bytes=0;
    RecordedArticulation markers{};
};

class RecordedMora {
public:
    enum class Issue { ready, approval, reading, symbol, timing, missing, recording, onset, spectrum };
    struct Options {
        bool approveMapping=false,allowCompression=false,linked=false;
        const FormantInstrument* onsetModel=nullptr;
        std::uint32_t seed=0;
        bool shapeMissingOnset=false;
    };
    struct Result {
        Issue issue;
        std::string onset{},first{},second{};
        bool generatedOnset=false,compressed=false;
        unsigned failedPart=0;
        VowelSpectrum::Entry entry=VowelSpectrum::Entry::splice;
    };
private:
    static VowelSpectrum::Entry fallback(std::string_view head) noexcept {
        using E=VowelSpectrum::Entry;
        for (auto s:{"p","b","k","ɡ","t","d","kʲ","ɡʲ","bʲ","pʲ","kʷ","ɡʷ","tʲ","dʲ"})
            if (head==s) return E::stop;
        for (auto s:{"s","z","ɕ","ç","h","hʲ","ɸ","v","t͡ɕ","t͡s","d͡ʑ"})
            if (head==s) return E::fricative;
        for (auto s:{"n","m","ɾ","j","w","nʲ","mʲ","ɾʲ"})
            if (head==s) return E::soft;
        return E::crossfade; // unsupported, never silently play a bare vowel
    }
    struct Unit {
        BankNote::Pickup pickup;
        std::unique_ptr<VowelSpectrum> spectrum;
        VocalLine::Sound sound;
    };
    struct State {
        MelismaPlan plan;
        PhoneAllocation timing;
        FormantLyric source;
        std::array<Unit,3> units;
        std::unique_ptr<FormantSyllable> generated;
        unsigned count=0,frames=0,rate=0;
        int key=0;
    };
    std::unique_ptr<State> state;
public:
    const FormantLyric* source() const noexcept { return state?&state->source:nullptr; }
    // Lookup(onset, nucleus) returns CVRecording{} for an absent recording.
    // No search across singers. Reject corrupt recordings before substitution.
    template<class Lookup>
    Result prepare(const FormantLyric& input,MelismaPlan::Note note,unsigned hz,unsigned frames,
                   int key,Lookup&& lookup,const Options& options) {
        if ((hz!=44100 && hz!=48000 && hz!=96000) || !frames || frames>60*hz || key<0 || key>127)
            return {Issue::timing};
        const auto convert=[hz](unsigned n){return unsigned((48000ULL*n+hz/2)/hz);};
        const unsigned duration=convert(frames);
        Result result{Issue::ready};
        unsigned split=frames;
        if (input.language=="ja" || input.language=="ja-JP") {
            auto unit=input;
            if (unit.alphabet.empty() && unit.symbols.empty()) {
                const auto kana=kana_detail::reading(input);
                if (kana.issue!=KanaWord::Issue::ok || kana.units.size()!=1) return {Issue::reading};
                unit=kana.render.syllables[0];
            }
            if (unit.alphabet!="ipa" || unit.symbols.empty() || unit.symbols.size()>2 ||
                unit.symbols.front().empty() || unit.symbols.back().empty()) return {Issue::symbol};
            if (unit.symbols.size()==2) result.onset=unit.symbols[0];
            result.first=unit.symbols.back();
        } else {
            const auto mapped=planJapaneseCV(input,duration);
            if (mapped.issue==JapaneseCV::Issue::timing) return {Issue::timing};
            if (mapped.issue!=JapaneseCV::Issue::approximation) return {Issue::symbol};
            if (mapped.onset) result.onset=mapped.onset;
            result.first=mapped.first;
            if (mapped.second) {
                result.second=std::string_view(mapped.second)=="u"?"ɯ":mapped.second;
                split=unsigned((mapped.split48*hz+24000)/48000);
            }
            if (!options.approveMapping) { result.issue=Issue::approval; return result; }
        }
        auto fail=[&](Issue issue){result.issue=issue; return result;};
        auto next=std::make_unique<State>();
        next->source=input;
        next->key=key; next->rate=hz; next->frames=frames;
        FormantLyric projection{input.text,input.pronunciation,"ja","ipa",{}};
        std::vector<unsigned> edges{0};
        for (unsigned part=0;part<(result.second.empty()?1u:2u);++part) {
            result.failedPart=part;
            const std::string head=part?"":result.onset;
            const auto& vowel=part?result.second:result.first;
            const auto end=part?frames:split;
            if (end<=edges.back()) return fail(Issue::timing);
            auto resolve=[&](const std::string& onset) -> CVRecording {
                if constexpr (std::is_invocable_v<Lookup&,const std::string&,const std::string&>)
                    return lookup(onset,vowel);
                else return lookup(onset,vowel,input);
            };
            CVRecording rec=resolve(head);
            bool prefix=false;
            auto entry=VowelSpectrum::Entry::splice;
            if (!rec.packet) {
                if (rec.bytes || rec.markers.sample.pcm) return fail(Issue::recording);
                if (head.empty() || (!options.onsetModel && !options.shapeMissingOnset)) return fail(Issue::missing);
                rec=resolve(std::string{});
                if (!rec.packet) return fail(rec.bytes || rec.markers.sample.pcm?Issue::recording:Issue::missing);
                if (options.shapeMissingOnset) {
                    entry=fallback(head);
                    if (options.onsetModel || entry==VowelSpectrum::Entry::crossfade)
                        return fail(Issue::onset);
                    result.entry=entry;
                } else {
                    const auto length=lyric_detail::pickup(head,convert(end));
                    if (length<480) return fail(Issue::timing);
                    try {
                        next->generated=FormantSyllable::prepare(*options.onsetModel,unsigned(key),head,vowel,
                                                               length,options.seed);
                    } catch (const std::invalid_argument&) { return fail(Issue::onset); }
                    auto& sound=next->units[next->count++].sound;
                    sound.sample=next->generated->sample();
                    sound.sample.frames=length;
                    sound.sample.loopStart=sound.sample.loopEnd=sound.sample.blend=0;
                    sound.mode=VocalLine::Mode::timed;
                    sound.join=VocalLine::Join::consonant;
                    projection.symbols.push_back(head);
                    edges.push_back(unsigned((std::uint64_t(length)*hz+24000)/48000));
                    result.generatedOnset=prefix=true;
                }
            }
            const auto& m=rec.markers;
            const auto raw=VocalSample::prepare(rec.packet,rec.bytes,0,false);
            if (m.issue!=RecordedArticulation::Issue::none || !raw.pcm || raw.pcm!=m.sample.pcm ||
                raw.frames!=m.sample.frames || raw.origin) return fail(Issue::recording);
            auto& unit=next->units[next->count++];
            if (end<=edges.back() || convert(end-edges.back())<964) return fail(Issue::timing);
            const auto gate48=convert(end-edges.back());
            RecordedArticulation fit;
            try {
                // After a generated onset or on a connected pure vowel, start
                // at voiced entry. Do not replay the recording's intake.
                auto approved=m;
                const bool trim=entry!=VowelSpectrum::Entry::splice || prefix || part || (options.linked && head.empty());
                if (trim)
                    approved.attack48=approved.voiced48;
                fit=approved.fitGate(rec.packet,rec.bytes,trim?std::min(7200u,gate48):gate48,trim || options.linked,
                                     unit.pickup,options.allowCompression);
            } catch (const std::invalid_argument&) { return fail(Issue::timing); }
            try {
                unit.spectrum=std::make_unique<VowelSpectrum>(VowelSpectrum::PeriodRange::variable,
                    fit.sample,fit.voiced48,VowelSpectrum::Mode::tracking,
                    VowelSpectrum::Opening{fit.stable48,gate48,0,fit.last48,entry,options.seed});
            } catch (const std::invalid_argument&) { return fail(Issue::spectrum); }
            result.compressed|=unit.pickup.compressed;
            unit.sound={fit.sample,unit.spectrum.get(),VocalLine::Mode::sustain};
            unit.sound.join=head.empty() || prefix?VocalLine::Join::vowel:VocalLine::Join::consonant;
            projection.symbols.push_back(prefix?vowel:head+vowel);
            edges.push_back(end);
        }
        next->timing={PhoneAllocation::Issue::none,std::move(edges)};
        next->plan=planMelisma(projection,result.generatedOnset?1:0,{std::move(note)});
        if (next->plan.issue!=MelismaPlan::Issue::none) return fail(Issue::reading);
        state=std::move(next);
        result.failedPart=0;
        return result;
    }
    VocalLine::Gate gate(std::uint64_t first,float velocity) const {
        if (!state || first>UINT64_MAX-state->frames) throw std::invalid_argument("unprepared or overflowing gate");
        return {&state->plan,0,first,first+state->frames,state->key,velocity,state->timing,{},false,state->rate};
    }
    bool operator()(unsigned,const VocalLine::Gate& gate,unsigned phone,VocalLine::Sound& out) const noexcept {
        if (!state || gate.plan!=&state->plan || gate.row || gate.rate!=state->rate || gate.key!=state->key ||
            gate.end<=gate.first || gate.end-gate.first!=state->frames ||
            gate.timing.edges!=state->timing.edges || phone>=state->count) return false;
        out=state->units[phone].sound;
        return true;
    }
};
} // namespace ostf::singing
