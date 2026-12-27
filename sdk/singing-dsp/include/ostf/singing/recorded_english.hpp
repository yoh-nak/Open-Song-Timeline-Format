// SPDX-License-Identifier: MIT
#pragma once
#include "recorded_mora.hpp"
#include "vocal_stop.hpp"
#include "recorded_nasal.hpp"
#include <optional>

namespace ostf::singing {

// Explicit ARPAbet row -> Japanese bank performance. Keep original timing
// and spelling separate from the worker's expanded playback projection.
class RecordedEnglishSyllable {
public:
    enum class Issue { ready, approval, sequence, timing, missing, recording, model };
    enum class Route { vowel, release, nasalBody, nasalAttack, generated };
    struct Result {
        Issue issue;
        unsigned phone=0;
        std::vector<Route> routes{}; // one per completed source token
        RecordedMora::Issue detail=RecordedMora::Issue::ready;
    };
private:
    struct Part {
        RecordedMora mora;
        VocalStop stop;
        std::vector<unsigned char> tuned;
        std::unique_ptr<FormantSyllable> generated;
    };
    struct State {
        MelismaPlan projection;
        PhoneAllocation timing{PhoneAllocation::Issue::none,{0}};
        std::vector<Part> parts;
        std::vector<VocalLine::Sound> sounds;
        unsigned rate,frames;
        int key;
    };
    std::unique_ptr<State> state;
public:
    // release(index, IPA) -> optional<VocalStop::Burst>. Only host-confirmed
    // pre-vowel spans. Off-key nasal attacks require stable measured pitch.
    template<class Lookup,class Release>
    Result prepare(const MelismaPlan& plan,unsigned row,unsigned hz,unsigned frames,int key,
                   Lookup&& lookup,Release&& release,const RecordedMora::Options& options,
                   const std::vector<unsigned>& written={}) {
        using Mode=JapaneseConsonant::Mode;
        using Sound=VocalLine::Sound;
        using Join=VocalLine::Join;
        if (plan.stress<LexicalStress::unspecified || plan.stress>LexicalStress::secondary) return {Issue::sequence};
        if (!options.approveMapping) return {Issue::approval};
        if (key<36 || key>96 || (hz!=44100 && hz!=48000 && hz!=96000) || !frames || frames>60*hz)
            return {Issue::timing};
        // A single explicitly triggered consonant has its own gate. It is
        // not a word and must never acquire a synthetic vowel nucleus.
        const auto& src=plan.source;
        const bool isolated=plan.issue==MelismaPlan::Issue::none && row==0 && plan.rows.size()==1 &&
            src.alphabet=="arpabet" && (src.language=="en" || src.language=="en-US" || src.language=="en-GB") &&
            src.symbols.size()==1 && word_detail::contains(word_detail::consonants,src.symbols.front()) &&
            plan.rows[0].symbols==src.symbols && !plan.rows[0].begin && !plan.rows[0].nucleus &&
            plan.rows[0].end==1 && plan.stress==LexicalStress::unspecified;
        const auto allocation=isolated?
            planPhoneFrames(hz,frames,{{melisma_detail::consonant(src.symbols.front())}},written):
            planEnglishPhoneFrames(hz,frames,plan,row,written);
        if (allocation.issue!=PhoneAllocation::Issue::none)
            return {allocation.issue==PhoneAllocation::Issue::sequence?Issue::sequence:Issue::timing};
        const auto& r=plan.rows[row];
        const auto n=r.nucleus-r.begin;
        auto source=plan.source;
        source.symbols=r.symbols;
        FormantLyric projection{source.text,source.pronunciation,"ja","ipa",{}};
        auto next=std::make_unique<State>();
        next->rate=hz; next->frames=frames; next->key=key;
        next->parts.resize(r.symbols.size());
        auto& edges=next->timing.edges;
        auto append=[&](const std::string& symbol,unsigned end,Sound sound) {
            projection.symbols.push_back(symbol);
            edges.push_back(end);
            next->sounds.push_back(sound);
        };
        Result result{Issue::ready};
        auto fail=[&](Issue issue){result.issue=issue;return result;};
        unsigned nucleus=0;
        for (unsigned i=0;i<r.symbols.size();++i) {
            result.phone=i;
            auto& part=next->parts[i];
            const unsigned start=edges.back(),end=allocation.edges[i+1],length=end-start;
            const unsigned count=unsigned((48000ULL*length+hz/2)/hz);
            const auto c=planJapaneseConsonant(source,i);
            const bool nasal=c.mode==Mode::nasal;
            if ((!isolated && i==n) || nasal) {
                const bool head=nasal && r.symbols[i]!="NG";
                std::optional<VocalStop::Burst> prefix;
                if (head) prefix=release(i,c.target);
                const unsigned lead=prefix?std::min(hz*26/1000,length*35/100):0;
                auto settings=options;
                settings.linked|=i!=0 || nasal;
                auto vowel=source;
                vowel.symbols={r.symbols[i]};
                if (nasal) vowel={"ん",{},"ja","ipa",{"ɴ"}};
                const auto m=part.mora.prepare(vowel,r.note,hz,length-lead,key,lookup,settings);
                if (prefix && prefix->sustainNasal) {
                    const auto& p=*prefix;
                    auto sample=p.source;
                    if (!sample.pcm || sample.origin || sample.includesAir || sample.frames>192000 ||
                        p.onset!=c.target || p.begin>=p.end || p.end>p.boundary ||
                        p.boundary>sample.frames || (sample.blend && p.boundary>sample.loopStart) ||
                        p.end-p.begin<1440 || p.end-p.begin>14400 || sample.root<0 || sample.root>127 ||
                        !(std::abs(sample.rootOffset)<=.5) || !lead)
                        return fail(Issue::recording);
                    const bool alone=m.issue==RecordedMora::Issue::missing;
                    if (!alone && m.issue!=RecordedMora::Issue::ready) return fail(Issue::recording);
                    // Borrow only the approved closed-mouth interval. The live pitch
                    // clock follows the note, including bends, even without a body.
                    sample.pcm+=2*p.begin;
                    sample.frames=p.end-p.begin;
                    const unsigned overlap=std::min(240u,sample.frames/8);
                    sample=sample.sustain(sample.frames/3,sample.frames-1,overlap,
                        std::min(480u,sample.frames/4));
                    if (!sample.pcm) return fail(Issue::recording);
                    std::vector<double> region(sample.frames);
                    for (unsigned j=0;j<sample.frames;++j) region[j]=sample.at(j);
                    const auto levels=std::minmax_element(region.begin()+sample.loopStart,region.begin()+sample.loopEnd);
                    if (*levels.first==*levels.second) return fail(Issue::recording);
                    double root=0;
                    if (p.nasalRoot) {
                        root=*p.nasalRoot;
                        if (!(root>=36 && root<=96)) return fail(Issue::recording);
                    } else {
                        const auto pitch=RecordedNasalAttack::estimate(region.data(),sample.frames);
                        if (pitch.issue!=RecordedNasalAttack::Issue::applied) return fail(Issue::recording);
                        root=pitch.measured;
                    }
                    sample.root=int(std::lround(root));
                    sample.rootOffset=root-sample.root;
                    Sound sound{sample,nullptr,VocalLine::Mode::sustain};
                    sound.join=Join::sonorant;
                    append(c.target,alone?end:start+lead,sound);
                    if (alone) {
                        result.routes.push_back(Route::nasalAttack);
                        continue;
                    }
                }
                if (m.issue==RecordedMora::Issue::ready) {
                    if (prefix && !prefix->sustainNasal) {
                        const auto& p=*prefix;
                        auto s=p.source;
                        const auto size=unsigned((48000ULL*lead+hz/2)/hz);
                        if (!s.pcm || s.origin || s.includesAir || s.root<0 || s.root>127 || !(std::abs(s.rootOffset)<=1) ||
                            p.onset!=c.target ||
                            !size || p.begin>=p.end || p.end>p.boundary || p.boundary>s.frames ||
                            (s.blend && p.boundary>s.loopStart) || p.end-p.begin<size || s.frames>192000)
                            return fail(Issue::recording);
                        if (s.root==key && s.rootOffset==0) {
                            s.pcm+=2*p.begin; s.frames=size;
                            s.loopStart=s.loopEnd=s.blend=0;
                        } else {
                            const auto tuned=RecordedNasalAttack::retune(part.tuned,s,
                                {nullptr,0,p.begin,p.end},unsigned(key),size);
                            if (tuned.issue!=RecordedNasalAttack::Issue::applied)
                                return fail(Issue::recording);
                            s=VocalSample::prepare(part.tuned.data(),part.tuned.size(),key,false);
                            if (!s.pcm) return fail(Issue::recording);
                        }
                        Sound sound{s,nullptr,VocalLine::Mode::timed};
                        sound.join=Join::sonorant;
                        append(c.target,start+lead,sound);
                    }
                    if (!nasal) nucleus=unsigned(next->sounds.size());
                    const auto mid=part.mora.gate(0,1);
                    for (unsigned j=0;j+1<mid.timing.edges.size();++j) {
                        Sound sound;
                        if (!part.mora(0,mid,j,sound)) return fail(Issue::recording);
                        if (nasal) sound.join=Join::sonorant;
                        else if (!j) sound.stress=plan.stress;
                        append(mid.plan->rows[0].symbols[j],start+lead+mid.timing.edges[j+1],sound);
                    }
                    result.routes.push_back(!nasal?Route::vowel:prefix?Route::nasalAttack:Route::nasalBody);
                    continue;
                }
                if (!nasal || prefix || m.issue!=RecordedMora::Issue::missing || !options.onsetModel) {
                    result.detail=m.issue;
                    return fail(m.issue==RecordedMora::Issue::missing?Issue::missing:
                                m.issue==RecordedMora::Issue::timing?Issue::timing:Issue::recording);
                }
            }
            const auto synth=planSyntheticConsonant(source,i);
            if (synth.mode==Mode::none) return fail(Issue::sequence);
            Sound sound;
            Route route=Route::generated;
            const auto* model=options.onsetModel;
            if (nasal || synth.mode==Mode::voiced) {
                if (!model) return fail(Issue::missing);
                try {
                    part.generated=nasal?FormantSyllable::prepareNasal(*model,key,synth.target):
                        FormantSyllable::prepareVoiced(*model,key,synth.target,options.seed+i);
                } catch (const std::invalid_argument&) { return fail(Issue::model); }
                sound.sample=part.generated->sample();
                sound.join=Join::sonorant;
            } else {
                if (count<480 || count>14400) return fail(Issue::timing);
                const std::optional<VocalStop::Burst> burst=release(i,c.target);
                const bool noisy=c.mode==Mode::unvoiced;
                auto& stop=part.stop;
                if (burst) {
                    const auto check=noisy?stop.prepareUnvoiced(c.target,key,count,*burst):
                                           stop.prepare(c.target,key,count,*burst);
                    if (check!=VocalStop::Issue::applied) return fail(Issue::recording);
                    route=Route::release;
                } else {
                    if (!model) return fail(Issue::missing);
                    const auto check=noisy?stop.synthesizeUnvoiced(*model,c.target,"a",key,count,options.seed+i):
                                           stop.synthesize(*model,c.target,"a",key,count,options.seed+i);
                    if (check!=VocalStop::Issue::applied) return fail(Issue::model);
                }
                sound={stop.sample(),nullptr,VocalLine::Mode::timed};
                sound.join=Join::consonant;
            }
            append(synth.target,end,sound);
            result.routes.push_back(route);
        }
        next->projection=planMelisma(projection,nucleus,{r.note});
        if (next->projection.issue!=MelismaPlan::Issue::none) return fail(Issue::sequence);
        state=std::move(next);
        result.phone=0;
        return result;
    }
    VocalLine::Gate gate(std::uint64_t first,float velocity) const {
        if (!state || first>UINT64_MAX-state->frames) throw std::invalid_argument("unprepared or overflowing gate");
        return {&state->projection,0,first,first+state->frames,state->key,velocity,state->timing,{},false,state->rate};
    }
    bool operator()(unsigned,const VocalLine::Gate& g,unsigned j,VocalLine::Sound& out) const noexcept {
        if (!state || g.plan!=&state->projection || g.row || g.rate!=state->rate || g.key!=state->key ||
            g.end<=g.first || g.end-g.first!=state->frames || g.timing.edges!=state->timing.edges ||
            j>=state->sounds.size()) return false;
        out=state->sounds[j];
        return true;
    }
};
} // namespace ostf::singing
