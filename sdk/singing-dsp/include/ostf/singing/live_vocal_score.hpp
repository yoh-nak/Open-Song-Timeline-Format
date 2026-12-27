// SPDX-License-Identifier: MIT
#pragma once
#include "live_vocal_mixer.hpp"
#include <set>
#include <map>
#include <optional>
#include <deque>

namespace ostf::singing {

// One score part follows the host transport. Ticks may be fractional at
// authored phonetic edges. Each nonzero note id identifies one attack.
class LiveVocalScore {
    friend class LiveVocalPart;
public:
    using Voice=LiveFormantVoice;
    struct Phone {
        double first,end;
        std::uint64_t note;
        int key;
        float velocity;
        LiveVocalMixer::Source source;
        Voice::Delivery delivery{};
        bool replaceDelivery=false; // keep note age on a tied change
    };
    struct Breath {
        double first,end,strength;
        bool inhale;
        std::uint64_t seed;
    };
    struct Tempo { double tick,bpm; };
    struct Block {
        double quarter,bpm;
        bool playing=true,seek=false;
        float depth=1;
    };
    enum class Issue { ok, clock, empty, limit, phone, source, breath, tempo, missing, gesture };
    struct Result { Issue issue; unsigned index=0,part=0; };
private:
    struct Row {
        Phone input;
        std::string onset;
        VocalLine::Sound recording{};
        double attack;
        bool continuation;
    };
    struct Mark { double tick,bpm,seconds; };
    struct Plan {
        unsigned rate,ppq;
        std::vector<Row> phones;
        std::vector<Breath> breaths;
        std::vector<Mark> clock;
    };
    std::shared_ptr<const Plan> plan;
    Voice voice;
    VocalBreath air;
    static constexpr unsigned none=UINT32_MAX;
    unsigned active=none,breathing=none,next=0,nextAir=0;
    std::uint64_t samples=0,local=0;
    double origin=0,step=0;
    float depth=1,target=1,increment=0;
    unsigned ramp=0,chaseMs=0;
    static bool span(double a,double b) noexcept {
        return a>=0 && a<b && b<=1.e12;
    }
    static bool tempo(double bpm) noexcept { return bpm>0 && std::isfinite(bpm); }
    static unsigned durationMs(double ms) noexcept {
        return unsigned(std::lround(std::clamp(ms,1.,16383.)));
    }
    static Result buildClock(unsigned ppq,const std::vector<Tempo>& tempos,std::vector<Mark>& clock) {
        double seconds=0;
        for (unsigned i=0;i<tempos.size();++i) {
            const auto& t=tempos[i];
            if (!tempo(t.bpm) || (!i && t.tick!=0) || (i && !span(tempos[i-1].tick,t.tick)))
                return {Issue::tempo,i};
            if (i) seconds+=(t.tick-tempos[i-1].tick)*60./(ppq*tempos[i-1].bpm);
            if (!std::isfinite(seconds) || (i && seconds<=clock.back().seconds)) return {Issue::tempo,i};
            clock.push_back({t.tick,t.bpm,seconds});
        }
        return {Issue::ok};
    }
    static double secondsAt(const std::vector<Mark>& clock,unsigned ppq,double tick) {
        auto it=std::upper_bound(clock.begin(),clock.end(),tick,
            [](double t,const Mark& m){return t<m.tick;});
        const auto& m=*(it-1);
        return m.seconds+(tick-m.tick)*60./(ppq*m.bpm);
    }
    static double tickAt(const std::vector<Mark>& clock,unsigned ppq,double t) {
        const auto it=std::upper_bound(clock.begin(),clock.end(),t,
            [](double sec,const Mark& m){return sec<m.seconds;});
        const auto& m=*(it-1);
        return m.tick+(t-m.seconds)*ppq*m.bpm/60.;
    }
    const Mark* mark(double tick) const noexcept {
        const auto& clock=plan->clock;
        auto it=std::upper_bound(clock.begin(),clock.end(),tick,
            [](double t,const Mark& m){return t<m.tick;});
        return it==clock.begin()?nullptr:&*(it-1);
    }
    double elapsed(double first,double tick,double bpm) const noexcept {
        const auto* a=mark(first);
        const auto* b=mark(tick);
        if (a && b && a!=b && std::abs(b->bpm-bpm)<1.e-5)
            return b->seconds-a->seconds+60./plan->ppq*((tick-b->tick)/b->bpm-(first-a->tick)/a->bpm);
        return (tick-first)*60./(plan->ppq*bpm);
    }
    void clear() noexcept {
        voice.reset(plan->rate);
        air.reset(plan->rate);
        active=breathing=none;
        next=nextAir=0;
        origin=step=0;
        samples=local=0;
        ramp=0;
    }
    template<class Rows>
    static unsigned upper(const Rows& rows,double tick) noexcept {
        return unsigned(std::upper_bound(rows.begin(),rows.end(),tick,
            [](double t,const auto& r){return t<r.first;})-rows.begin());
    }
    unsigned frames(double ticks) const noexcept {
        return unsigned(std::ceil(std::clamp(ticks/step-1.e-8,1.,std::floor(plan->rate*16.383))));
    }
    bool enter(unsigned index,double tick,double bpm) noexcept {
        const auto& row=plan->phones[index];
        const auto& p=row.input;
        const bool tie=row.continuation && active!=none && active+1==index;
        bool ok;
        if (p.source.recording) {
            const auto length=frames(p.end-tick);
            ok=tie?voice.articulateRecorded(row.recording,length):
                voice.startRecorded(p.key,p.velocity,row.recording,length,voice.active());
        } else {
            auto phone=p.source.phone;
            phone.ms=durationMs(1000*(p.end-p.first)/(step*plan->rate));
            ok=tie?voice.articulate(phone):voice.start(p.key,p.velocity,phone,voice.active());
        }
        if (!ok) return false;
        if (!tie || p.replaceDelivery) {
            auto d=p.delivery;
            if (!tie) chaseMs=0;
            if (!tie && tick-row.attack>step) {
                const auto ms=1000*elapsed(row.attack,tick,bpm);
                chaseMs=unsigned(std::lround(std::clamp(ms,0.,double(Voice::maxGestureMs))));
            }
            d.elapsedMs=std::min(Voice::maxGestureMs,d.elapsedMs+chaseMs);
            if (!voice.setDelivery(d)) return false;
        }
        local=0;
        return true;
    }
public:
    // Worker. Copy phone descriptors and IPA, borrow immutable PCM, spectra
    // and pitch curves until all playback cursors using this plan are gone.
    Result prepare(unsigned rate,unsigned ppq,const std::vector<Phone>& phones,
                   const std::vector<Breath>& breaths={},const std::vector<Tempo>& tempos={}) {
        Voice probe;
        if (!ppq || !probe.reset(rate)) return {Issue::clock};
        if (phones.empty() && breaths.empty()) return {Issue::empty};
        if (phones.size()>65536 || breaths.size()>65536 || tempos.size()>65536) return {Issue::limit};
        auto data=std::make_shared<Plan>();
        data->rate=rate;
        data->ppq=ppq;
        data->phones.reserve(phones.size());
        std::set<std::uint64_t> notes;
        for (unsigned i=0;i<phones.size();++i) {
            const auto& p=phones[i];
            if (!span(p.first,p.end) || !p.note || (i && phones[i-1].first>=p.first))
                return {Issue::phone,i};
            const bool tie=i && p.note==phones[i-1].note;
            if (tie?(p.key!=phones[i-1].key || p.first!=phones[i-1].end || p.velocity!=phones[i-1].velocity):
                    !notes.insert(p.note).second) return {Issue::phone,i};
            const auto attack=tie?data->phones.back().attack:p.first;
            data->phones.push_back({p,{},{},attack,tie});
            auto& row=data->phones.back();
            if (p.source.recording) {
                row.recording=*p.source.recording;
                row.input.source.recording=&row.recording;
                row.input.source.phone={};
                if (row.recording.splice || (tie && row.recording.curve) ||
                    !probe.startRecorded(p.key,p.velocity,row.recording,rate)) return {Issue::source,i};
            } else {
                if (!probe.start(p.key,p.velocity,p.source.phone) || p.source.frames) return {Issue::source,i};
                row.onset=p.source.phone.onset;
                row.input.source.phone.onset=row.onset;
            }
            if (!probe.setDelivery(p.delivery)) return {Issue::source,i};
            if (tie && !p.replaceDelivery) row.input.delivery=data->phones[i-1].input.delivery;
        }
        for (unsigned i=0;i<breaths.size();++i) {
            const auto& b=breaths[i];
            if (!span(b.first,b.end) || !(b.strength>=0 && b.strength<=1) ||
                (i && breaths[i-1].first>=b.first)) return {Issue::breath,i};
        }
        data->breaths=breaths;
        auto checked=buildClock(ppq,tempos,data->clock);
        if (checked.issue!=Issue::ok) return checked;
        plan=std::move(data);
        clear();
        return {Issue::ok};
    }
    enum class Technique { scoop, vibrato, fall, accent };
    struct Range { double first,end; };
    struct Gesture {
        std::uint64_t note;
        Technique kind;
        double intensity=.5;
        std::optional<Range> range{};
    };
    // Worker. Project absolute score ticks onto the note's expression
    // clock. A later gesture replaces the same kind on that note.
    static Result planDelivery(unsigned ppq,const std::vector<Tempo>& tempos,
                               std::vector<Phone>& phones,const std::vector<Gesture>& gestures) {
        if (!ppq) return {Issue::clock};
        if (tempos.empty()) return {Issue::tempo};
        if (tempos.size()>65536 || phones.size()>65536 || gestures.size()>65536) return {Issue::limit};
        std::vector<Mark> clock;
        auto checked=buildClock(ppq,tempos,clock);
        if (checked.issue!=Issue::ok) return checked;
        struct Group {
            unsigned first,last;
            std::array<std::optional<Voice::Window>,4> windows{};
        };
        std::map<std::uint64_t,Group> groups;
        for (unsigned i=0;i<phones.size();++i) {
            const auto& p=phones[i];
            if (!p.note || !span(p.first,p.end) || (i && p.first<=phones[i-1].first))
                return {Issue::phone,i};
            if (i && p.note==phones[i-1].note) {
                const auto& prev=phones[i-1];
                if (p.first!=prev.end || p.key!=prev.key || p.velocity!=prev.velocity)
                    return {Issue::phone,i};
                groups.at(p.note).last=i;
            } else if (!groups.emplace(p.note,Group{i,i}).second) return {Issue::phone,i};
        }
        for (unsigned i=0;i<gestures.size();++i) {
            const auto& g=gestures[i];
            const auto found=groups.find(g.note);
            if (found==groups.end() || g.kind<Technique::scoop || g.kind>Technique::accent ||
                !(g.intensity>=0 && g.intensity<=1)) return {Issue::gesture,i};
            auto& group=found->second;
            const double start=phones[group.first].first,end=phones[group.last].end;
            Voice::Window w{g.intensity};
            if (g.range) {
                const auto& r=*g.range;
                if (!span(r.first,r.end)) return {Issue::gesture,i};
                if (r.end<=start || r.first>=end) w={};
                else if (r.first>start || r.end<end) {
                    // Subtract ticks before converting when both endpoints
                    // share a tempo. Subtracting two rounded absolute times
                    // can put a half-millisecond tie on the wrong side.
                    const auto segment=[&](double tick)->const Mark& {
                        auto it=std::upper_bound(clock.begin(),clock.end(),tick,
                            [](double t,const Mark& m){return t<m.tick;});
                        return *(it-1);
                    };
                    const auto& from=segment(start);
                    const auto ms=[&](double tick) {
                        const auto& to=segment(tick);
                        if (&from==&to) return (tick-start)*60000./(ppq*from.bpm);
                        return (to.seconds-from.seconds)*1000. + 60000./ppq*
                            ((tick-to.tick)/to.bpm-(start-from.tick)/from.bpm);
                    };
                    const double a=ms(std::max(start,r.first));
                    const double b=ms(std::min(end,r.end));
                    if (!(a>=0 && b>=a && b<Voice::maxGestureMs+.5)) return {Issue::gesture,i};
                    w.beginMs=unsigned(std::lround(a));
                    w.endMs=unsigned(std::lround(b));
                    if (w.beginMs==w.endMs) w={};
                    else w.throughEnd=r.end>=end && g.kind!=Technique::vibrato;
                }
            }
            group.windows[unsigned(g.kind)]=w;
        }
        // Commit after every ID and interval validates. Preserve inherited
        // settings of other kinds when replacing a tied phone's delivery.
        for (const auto& entry:groups) {
            const auto& group=entry.second;
            const auto& w=group.windows;
            if (!w[0] && !w[1] && !w[2] && !w[3]) continue;
            auto base=phones[group.first].delivery;
            for (unsigned i=group.first;i<=group.last;++i) {
                auto& p=phones[i];
                if (p.replaceDelivery) base=p.delivery;
                auto d=base;
                if (w[0]) d.scoop=*w[0];
                if (w[1]) d.vibrato=*w[1];
                if (w[2]) d.fall=(i==group.last || w[2]->endMs)?*w[2]:Voice::Window{};
                if (w[3]) d.accent=*w[3];
                p.delivery=d;
                p.replaceDelivery=i!=group.first;
            }
        }
        return {Issue::ok};
    }
    // Worker. Supply all notes of a lane, including ineligible neighbours.
    // An authored pair uses absolute ticks. An invalid or mismatched pair
    // suppresses automatic anticipation and is reported per note.
    enum class Lead { none, automatic, authored, suppressed };
    struct Entry {
        double first,end;
        Lead lead=Lead::none;
        double consonant=0,vowel=0;
    };
    enum class Placement { unchanged, early, inside, blocked, mismatch };
    struct Split { double first,vowel; Placement placement; };
    static Result planOnsets(unsigned ppq,const std::vector<Tempo>& tempos,
                             const std::vector<Entry>& entries,std::vector<Split>& output) {
        if (!ppq) return {Issue::clock};
        if (tempos.empty()) return {Issue::tempo};
        if (entries.size()>65536 || tempos.size()>65536) return {Issue::limit};
        std::vector<Mark> clock;
        auto checked=buildClock(ppq,tempos,clock);
        if (checked.issue!=Issue::ok) return checked;
        auto seconds=[&](double tick) { return secondsAt(clock,ppq,tick); };
        std::vector<Split> result;
        result.reserve(entries.size());
        double occupied=0;
        for (unsigned i=0;i<entries.size();++i) {
            const auto& e=entries[i];
            if (!span(e.first,e.end) || (i && entries[i-1].first>e.first) ||
                e.lead>Lead::suppressed || e.lead<Lead::none ||
                !std::isfinite(seconds(e.end))) return {Issue::phone,i};
            Split s{e.first,e.first,Placement::unchanged};
            const bool chord=(i && entries[i-1].first==e.first) ||
                (i+1<entries.size() && entries[i+1].first==e.first);
            if (e.lead==Lead::suppressed) s.placement=Placement::mismatch;
            if (e.lead==Lead::automatic) {
                const auto beat=seconds(e.first);
                const auto begin=std::max(beat-.065,occupied?seconds(occupied)+.044:0.);
                if (!chord && beat-begin>=.030-1.e-12)
                    s={tickAt(clock,ppq,begin),e.first,Placement::early};
                else s.placement=Placement::blocked;
            } else if (e.lead==Lead::authored) {
                if (e.consonant==e.first && e.first<e.vowel && e.vowel<e.end)
                    s={e.first,e.vowel,Placement::inside};
                else if (e.consonant>=0 && e.consonant<e.first && e.vowel==e.first) {
                    if (!chord && e.consonant>=occupied &&
                        seconds(e.first)-seconds(e.consonant)>=.001-1.e-12)
                        s={e.consonant,e.first,Placement::early};
                    else s.placement=Placement::blocked;
                } else s.placement=Placement::mismatch;
            }
            result.push_back(s);
            occupied=std::max(occupied,e.end);
        }
        output.swap(result);
        return {Issue::ok};
    }
    // Worker. Convert absolute PCM frames through the supplied tempo map.
    // Gate order defines 1-based note handles. Breath positions remain ticks.
    template<class Resolver>
    Result prepareGates(unsigned rate,unsigned ppq,const std::vector<VocalLine::Gate>& gates,
                        Resolver&& resolve,const std::vector<Tempo>& tempos,
                        const std::vector<Breath>& breaths={},
                        const std::vector<Voice::Delivery>& deliveries={}) {
        Voice probe;
        if (!ppq || !probe.reset(rate)) return {Issue::clock};
        if (tempos.empty()) return {Issue::tempo};
        if (gates.size()>65536 || tempos.size()>65536 || breaths.size()>65536) return {Issue::limit};
        if (!deliveries.empty() && deliveries.size()!=gates.size()) return {Issue::source};
        std::vector<Mark> clock;
        auto checked=buildClock(ppq,tempos,clock);
        if (checked.issue!=Issue::ok) return checked;
        auto tick=[&](std::uint64_t frame) { return tickAt(clock,ppq,double(frame)/rate); };
        std::vector<Phone> phones;
        std::deque<VocalLine::Sound> sounds;
        std::set<std::string> ids;
        for (unsigned i=0;i<gates.size();++i) {
            const auto& g=gates[i];
            const auto& edges=g.timing.edges;
            if (!g.plan || g.plan->issue!=MelismaPlan::Issue::none || g.row>=g.plan->rows.size() ||
                (g.rate && g.rate!=rate) || g.first>=g.end || g.timing.issue!=PhoneAllocation::Issue::none ||
                edges.size()<2 || edges.front() || edges.back()!=g.end-g.first) return {Issue::phone,i};
            const auto& row=g.plan->rows[g.row];
            if (row.note.id.empty() || !ids.insert(row.note.id).second || edges.size()!=row.symbols.size()+1)
                return {Issue::phone,i};
            if (g.accent.rate || g.scaleGestures) return {Issue::source,i};
            if (row.symbols.size()>65536-phones.size()) return {Issue::limit,i};
            const auto delivery=deliveries.empty()?Voice::Delivery{}:deliveries[i];
            for (unsigned j=0;j<row.symbols.size();++j) {
                if (edges[j]>=edges[j+1]) return {Issue::phone,i,j};
                sounds.emplace_back();
                if (!resolve(i,g,j,sounds.back())) return {Issue::missing,i,j};
                phones.push_back({tick(g.first+edges[j]),tick(g.first+edges[j+1]),i+1,
                                  g.key,g.velocity,{{},&sounds.back()},delivery});
            }
        }
        auto result=prepare(rate,ppq,phones,breaths,tempos);
        if (result.issue==Issue::phone || result.issue==Issue::source) {
            const auto id=phones[result.index].note;
            while (result.index && phones[result.index-1].note==id) {
                --result.index;
                ++result.part;
            }
            result.index=unsigned(id-1);
        }
        return result;
    }
    std::uint64_t note() const noexcept { return active==none?0:plan->phones[active].input.note; }
    std::uint64_t attack() const noexcept { return voice.attack(); }
    bool render(float* out,unsigned count,const Block& block) noexcept {
        if (!plan || !out || !count) return false;
        if (!block.playing) {
            clear();
            std::fill_n(out,count,0.f);
            return true;
        }
        const auto hz=plan->rate;
        const double at=block.quarter*plan->ppq;
        const double delta=block.bpm*plan->ppq/(60.*hz);
        if (!tempo(delta) || !tempo(block.bpm) || !(std::abs(at)<=1.e12) || !(block.depth>=0 && block.depth<=1) ||
            !(std::abs(at+count*delta)<=1.e12)) return false;
        const auto expected=origin+samples*step;
        const bool jump=block.seek || !step || std::abs(at-expected)>2*delta;
        const bool changed=!jump && step!=delta;
        if (jump) {
            clear();
            depth=target=block.depth;
            const auto pos=std::upper_bound(plan->phones.begin(),plan->phones.end(),at,
                [](double t,const Row& row){return t<row.input.first;});
            next=unsigned(pos-plan->phones.begin());
            nextAir=upper(plan->breaths,at);
        }
        if (jump || changed) {
            origin=at;
            samples=0;
            step=delta;
        }
        if (block.depth!=target) {
            target=block.depth;
            ramp=hz*15/1000;
            increment=(target-depth)/ramp;
        }
        for (unsigned j=0;j<count;++j,++samples) {
            // Snap sub-frame floating point error at a tempo boundary.
            const double tick=origin+samples*step;
            const double edge=tick+1.e-8*step;
            while (next<plan->phones.size() && plan->phones[next].input.first<=edge) ++next;
            const unsigned index=next && edge<plan->phones[next-1].input.end?next-1:none;
            if (index!=active) {
                if (index==none) voice.release();
                else if (!enter(index,tick,block.bpm)) return false;
                active=index;
            } else if (changed && !j && active!=none) {
                const auto& p=plan->phones[active].input;
                if (p.source.recording) {
                    if (!voice.retimeRecorded(frames(p.end-tick))) return false;
                } else if (!voice.retime(durationMs(1000.*(local+(p.end-tick)/step)/hz))) return false;
            }
            while (nextAir<plan->breaths.size() && plan->breaths[nextAir].first<=edge) ++nextAir;
            const unsigned event=nextAir && edge<plan->breaths[nextAir-1].end?nextAir-1:none;
            float noise=0;
            if (event!=none) {
                const auto& b=plan->breaths[event];
                if (breathing!=event) air.start(b.strength,b.inhale,2,b.seed);
                noise=air.sampleAt(std::max(0.,tick-b.first)/(b.end-b.first));
            } else if (breathing!=none) air.stop();
            breathing=event;
            if (ramp) depth=--ramp?depth+increment:target;
            float x=0;
            if (!voice.render(&x,1,0,1,std::clamp(depth,0.f,1.f))) return false;
            if (active!=none) ++local;
            const float sum=x+noise,magnitude=std::abs(sum);
            out[j]=magnitude>.9f?std::copysign(.9f+.1f*std::tanh(10.f*(magnitude-.9f)),sum):sum;
        }
        return true;
    }
};
} // namespace ostf::singing
