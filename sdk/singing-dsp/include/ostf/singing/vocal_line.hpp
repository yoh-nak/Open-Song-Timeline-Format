// SPDX-License-Identifier: MIT
#pragma once
#include "melisma.hpp"
#include "vocal_breath.hpp"
#include <memory>
#include "vocal_phrase.hpp"

namespace ostf::singing {

// One host-selected voice, including consecutive lyric units and rests.
// Resolve on a worker. Playback borrows immutable packets, spectra and curves.
class VocalLine {
public:
    struct Breath {
        std::uint64_t first,end;
        double strength;
        bool inhale;
        std::uint64_t key;
    };
    struct Gate {
        const MelismaPlan* plan;
        unsigned row;
        std::uint64_t first,end; // absolute host frames
        int key;
        float velocity;
        PhoneAllocation timing;
        VocalAccent accent{};
        bool scaleGestures=false;
        unsigned rate=0; // optional binding for rate-specific preparation
    };
    enum class Mode { sustain, traversal, timed };
    enum class Join { standard, vowel, sonorant, consonant };
    struct Sound {
        VocalSample sample{};
        const VowelSpectrum* spectrum=nullptr;
        Mode mode=Mode::sustain;
        const VocalPitchCurve* curve=nullptr; // first phone only
        unsigned splice=0; // host frames, zero selects the join policy
        Join join=Join::standard;
        LexicalStress stress=LexicalStress::unspecified;
    };
    // Only a host-verified isolated render may be offered. The key binds
    // score revision, singer, assets and complete performance, not a filename.
    struct Verified {
        std::string binding;
        const unsigned char* packet;
        std::size_t bytes;
    };
    enum class Issue { ready, saved, clock, score, timing, missing, sound, binding, range, breath };
    struct Result {
        Issue issue;
        unsigned gate=0,phone=0;
        bool playable() const noexcept { return issue==Issue::ready || issue==Issue::saved; }
    };
private:
    struct Step {
        std::uint64_t at;
        VocalEvent event;
        Mode mode;
        unsigned splice,duration;
        bool attack;
    };
    std::vector<Step> steps;
    std::vector<Breath> air;
    VocalBreath breath;
    std::size_t airCursor=0;
    VocalPlayer player;
    std::unique_ptr<VocalPhrase> saved;
    unsigned rate=0;
    std::uint64_t start=0,position=0;
    std::size_t cursor=0;
    static bool apply(VocalPlayer& p,const Step& s) noexcept {
        const auto& e=s.event;
        if (e.action==VocalAction::off) return p.dispatch(e);
        if (s.mode==Mode::timed) return p.spliceTimedPhone(e,s.splice,s.duration,s.attack);
        if (e.stress.duration48 && e.accent.rate) {
            auto dry=e;
            dry.accent={};
            dry.scaleAccent=false;
            if (!p.splicePhone(dry,s.splice,s.attack) ||
                !p.setNoteAccent(e.channel,e.key,e.noteId,e.accent,0,e.scaleAccent)) return false;
        } else if (!p.splicePhone(e,s.splice,s.attack)) return false;
        return s.mode!=Mode::traversal || p.retimePhone(e.channel,e.key,s.duration,e.noteId);
    }
    static std::uint64_t toHost(std::uint64_t frame,unsigned hz) noexcept {
        const auto n=frame*hz,q=n/48000,r=n%48000;
        return q+(r>24000 || (r==24000 && (q&1)));
    }
public:
    // Resolver(gate index, gate, phone index, Sound&) returns false only
    // for an unavailable sound. Never mask invalid timing or bad assets.
    template<class Resolver>
    Result prepare(unsigned hz,const std::vector<Gate>& gates,Resolver&& resolve,
                   const std::string& binding={},const Verified* fallback=nullptr,
                   const std::vector<Breath>& breaths={}) {
        auto test=std::make_unique<VocalPlayer>();
        if (!test->reset(hz)) return {Issue::clock};
        if (gates.empty() || gates.size()>4096) return {Issue::score};
        if (breaths.size()>4096) return {Issue::breath};
        auto begin=gates.front().first,finish=gates.back().end;
        for (unsigned i=0;i<breaths.size();++i) {
            const auto& a=breaths[i];
            if (a.first>=a.end || a.end-a.first<2 || !(a.strength>=0 && a.strength<=1) ||
                (i && a.first<=breaths[i-1].first)) return {Issue::breath,i};
            begin=std::min(begin,a.first);
            finish=std::max(finish,a.end);
        }
        if (finish<begin || finish-begin>hz*60ULL) return {Issue::timing};
        std::vector<Step> next;
        Result result{Issue::ready};
        std::set<std::string> ids;
        unsigned total=0;
        for (unsigned i=0;i<gates.size();++i) {
            const auto& g=gates[i];
            if (!g.plan || g.plan->issue!=MelismaPlan::Issue::none || g.row>=g.plan->rows.size() ||
                g.key<0 || g.key>127 || !(g.velocity>0 && g.velocity<=1)) return {Issue::score,i};
            const auto& row=g.plan->rows[g.row];
            if (row.note.id.empty() || !ids.insert(row.note.id).second || row.symbols.empty() ||
                row.symbols.size()>2112) return {Issue::score,i};
            total+=unsigned(row.symbols.size());
            if (total>65536) return {Issue::score,i};
            const auto& edges=g.timing.edges;
            if ((g.rate && g.rate!=hz) || g.first>=g.end || (i && gates[i-1].end>g.first) ||
                g.end-gates.front().first>60ULL*hz || g.timing.issue!=PhoneAllocation::Issue::none ||
                edges.size()!=row.symbols.size()+1 || edges.front()!=0 || edges.back()!=g.end-g.first)
                return {Issue::timing,i};
            bool complete=true;
            for (unsigned j=0;j<row.symbols.size();++j) {
                if (edges[j]>=edges[j+1] || edges[j+1]>edges.back()) return {Issue::timing,i,j};
                Sound sound;
                if (!resolve(i,g,j,sound)) {
                    if (result.issue==Issue::ready) result={Issue::missing,i,j};
                    complete=false;
                    continue;
                }
                const auto duration=edges[j+1]-edges[j];
                if (sound.join<Join::standard || sound.join>Join::consonant)
                    return {Issue::sound,i,j};
                const unsigned cap=sound.join==Join::vowel?6:sound.join==Join::sonorant?5:3;
                const unsigned budget=sound.join==Join::standard?duration:std::max(1u,7*duration/20);
                const unsigned splice=sound.splice?sound.splice:std::min(budget,hz*cap/1000);
                if (splice>duration || sound.mode<Mode::sustain || sound.mode>Mode::timed ||
                    (sound.mode!=Mode::timed && !sound.sample.blend) || (j && sound.curve))
                    return {Issue::sound,i,j};
                VocalEvent e{0,1,VocalAction::on,g.key,g.velocity,sound.sample};
                e.noteId=std::int32_t(i);
                e.spectrum=sound.spectrum;
                if (sound.stress!=LexicalStress::unspecified)
                    e.stress={sound.stress,0,std::max(1440u,unsigned((48000ULL*duration+hz/2)/hz))};
                e.curve=sound.curve;
                if (e.curve) {
                    const auto& points=e.curve->points;
                    if (points.empty() || points.size()>4096 || points.front().frame!=e.curve->begin ||
                        e.curve->end>g.end-g.first) return {Issue::sound,i,j};
                    for (unsigned k=0;k<points.size();++k)
                        if (!(std::abs(points[k].cents)<=2400) || points[k].frame>e.curve->end ||
                            (k && points[k-1].frame>=points[k].frame)) return {Issue::sound,i,j};
                    e.scaleCurve=g.scaleGestures;
                }
                if (!j) {
                    e.accent=g.accent;
                    e.scaleAccent=g.scaleGestures && g.accent.rate;
                }
                Step step{g.first+edges[j],e,sound.mode,splice,duration,j==0};
                // A missing predecessor cannot be continued. Validate the
                // remaining packets as independent attacks before fallback.
                auto probe=step;
                if (!complete) probe.attack=true;
                if (!apply(*test,probe)) return {Issue::sound,i,j};
                next.push_back(step);
            }
            if (i+1==gates.size() || gates[i+1].first!=g.end) {
                VocalEvent off{0,1,VocalAction::off,g.key};
                off.noteId=std::int32_t(i);
                next.push_back({g.end,off,Mode::sustain,0,0,false});
            }
        }
        std::unique_ptr<VocalPhrase> audio;
        if (result.issue==Issue::missing) {
            if (!fallback) return result;
            if (binding.empty() || binding!=fallback->binding) return {Issue::binding,result.gate,result.phone};
            const auto sample=VocalSample::prepare(fallback->packet,fallback->bytes,0,true);
            if (!sample.pcm || toHost(sample.origin,hz)!=begin ||
                toHost(sample.origin+sample.frames,hz)!=finish)
                return {Issue::range,result.gate,result.phone};
            audio=std::make_unique<VocalPhrase>();
            audio->rate=hz;
            audio->recorded=sample;
            audio->position=audio->packetFirst=begin;
            audio->packetEnd=finish;
            result.issue=Issue::saved;
            next.clear();
        }
        auto preparedAir=audio?std::vector<Breath>{}:breaths;
        steps.swap(next);
        air.swap(preparedAir);
        breath.reset(hz);
        airCursor=0;
        saved=std::move(audio);
        player.reset(hz);
        rate=hz;
        cursor=0;
        start=position=begin;
        return result;
    }
    std::uint64_t frame() const noexcept { return position; }
    bool render(float* out,unsigned frames) noexcept {
        if (!rate || !out || !frames || position>UINT64_MAX-frames) return false;
        if (saved) {
            if (!saved->render(out,frames)) return false;
            position+=frames;
            return true;
        }
        const auto end=position+frames;
        while (position<end) {
            while (cursor<steps.size() && steps[cursor].at==position) {
                if (!apply(player,steps[cursor])) return false;
                ++cursor;
            }
            if (airCursor<air.size() && air[airCursor].first==position) {
                const auto& a=air[airCursor++];
                breath.start(a.strength,a.inhale,a.end-a.first,a.key);
            }
            auto stop=cursor<steps.size()?std::min(end,steps[cursor].at):end;
            if (airCursor<air.size()) stop=std::min(stop,air[airCursor].first);
            const auto n=unsigned(stop-position);
            if (breath.active()) {
                const auto& c=player.channels[0];
                if (c.voice.sample.pcm && c.voice.sample.includesAir) breath.stop();
            }
            if (!breath.active()) {
                if (!player.process(out,n,nullptr,0)) return false;
            } else {
                for (unsigned j=0;j<n;++j) {
                    const auto voice=player.renderFrame();
                    const auto gain=player.channels[0].expression;
                    out[j]=std::clamp(voice+gain*breath.sample(),-1.f,1.f);
                }
            }
            out+=n;
            position=stop;
        }
        return true;
    }
    // Worker replay only. Live controller moves are not recorded by seek.
    bool seek(std::uint64_t target) noexcept {
        if (!rate || (target>start && target-start>60ULL*rate)) return false;
        if (saved) {
            if (!saved->seek(target)) return false;
            position=target;
            return true;
        }
        player.reset(rate);
        breath.reset(rate);
        airCursor=cursor=0;
        position=std::min(start,target);
        std::array<float,512> discard{};
        while (position<target)
            if (!render(discard.data(),unsigned(std::min<std::uint64_t>(target-position,discard.size()))))
                return false;
        return true;
    }
    bool control(const VocalEvent& event) noexcept {
        if (!rate || saved || event.channel!=1 ||
            (event.action!=VocalAction::bend && event.action!=VocalAction::expression &&
             event.action!=VocalAction::gestureDepth)) return false;
        return player.dispatch(event);
    }
};
} // namespace ostf::singing
