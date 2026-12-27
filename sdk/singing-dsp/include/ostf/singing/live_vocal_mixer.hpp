// SPDX-License-Identifier: MIT
#pragma once
#include "live_formant_voice.hpp"
#include <bitset>

namespace ostf::singing {

// One fixed-size pool. The host resolves the selected singer and supplies
// one immutable source per note-on. Split the block at each event frame.
class LiveVocalMixer {
    friend class LiveVocalKeyboard;
public:
    using Voice=LiveFormantVoice;
    struct Source {
        Voice::Phone phone{};
        const VocalLine::Sound* recording=nullptr;
        unsigned frames=0;
    };
    // Worker-built internal phone sequence for one MIDI note. Bind the
    // individual edges to the host clock, independent of block boundaries.
    class Sequence {
        friend class LiveVocalMixer;
        friend class LiveVocalKeyboard;
        friend class LiveVocalPart;
        // Larger mixed sequences borrow immutable steps from the worker plan.
        // The original three-recording path retains its inline storage.
        struct Step {
            Source source;
            unsigned frames;
            Voice::Delivery delivery;
            bool replace;
        };
        const Step* steps=nullptr;
        Source initial() const noexcept {
            return steps?steps[0].source:Source{{},&sounds[0],lengths[0]};
        }
        unsigned firstLength() const noexcept { return steps?steps[0].frames:lengths[0]; }
        static unsigned milliseconds(unsigned frames,unsigned rate) noexcept {
            return std::max(1u,unsigned((1000ULL*frames+rate/2)/rate));
        }
        std::array<VocalLine::Sound,3> sounds{};
        std::array<unsigned,3> lengths{};
        unsigned count=0,rate=0;
        int key=0;
    public:
        template<class Resolver>
        bool prepare(unsigned hz,const VocalLine::Gate& gate,Resolver&& resolve,unsigned index=0) {
            const auto& edges=gate.timing.edges;
            if (!gate.plan || gate.plan->issue!=MelismaPlan::Issue::none ||
                gate.row>=gate.plan->rows.size() || (gate.rate && gate.rate!=hz) ||
                gate.timing.issue!=PhoneAllocation::Issue::none || gate.first>=gate.end ||
                edges.size()<2 || edges.size()>4 || edges.front() || edges.back()!=gate.end-gate.first ||
                edges.size()!=gate.plan->rows[gate.row].symbols.size()+1) return false;
            Voice probe;
            if (!probe.reset(hz)) return false;
            Sequence next;
            next.count=unsigned(edges.size()-1);
            next.key=gate.key;
            next.rate=hz;
            for (unsigned j=0;j<next.count;++j) {
                auto& sound=next.sounds[j];
                if (edges[j+1]<=edges[j] || !resolve(index,gate,j,sound)) return false;
                const auto duration=next.lengths[j]=edges[j+1]-edges[j];
                if (j?!probe.articulateRecorded(sound,duration):
                      !probe.startRecorded(gate.key,1,sound,duration)) return false;
            }
            *this=next;
            return true;
        }
    };
    struct Event {
        unsigned status,a,b;
        const Source* source=nullptr;
        const Voice::Delivery* delivery=nullptr;
        std::uint64_t owner=0; // optional note-off guard
        const Sequence* sequence=nullptr;
        std::uint64_t selection=0; // host stamps events when resolving this channel
    };
    enum class Overflow { reject, replaceFirst };
    enum class Issue { ok, clock, batch, midi, source, delivery, full, exhausted, stale };
    struct Result {
        Issue issue;
        unsigned index=0;
        unsigned replacements=0;
        std::uint64_t displaced=0; // last full-pool replacement
    };
private:
    struct Ramp {
        float value=1,target=1,step=0;
        unsigned left=0;
        void set(float x,unsigned frames) noexcept {
            if (frames && target==x) return;
            target=x;
            left=frames;
            if (left) step=(x-value)/left;
            else value=x;
        }
        float next() noexcept {
            if (left) value=--left?value+step:target;
            return std::clamp(value,0.f,1.f);
        }
    };
    struct Control {
        VocalBreath air;
        Ramp gain;
        double bend=0;
        std::uint64_t selection=0;
        float last=0,residual=0;
        unsigned fade=0;
    };
    struct Slot {
        Voice voice;
        unsigned channel=0,key=0;
        std::uint64_t owner=0;
        bool releasing=false,sounded=false;
        const Sequence* sequence=nullptr;
        std::array<unsigned,3> lengths{};
        unsigned part=0,remaining=0,offsetMs=0,elapsed=0;
        double scale=1;
        void bind(const Sequence* seq) noexcept {
            sequence=seq;
            scale=1;
            part=elapsed=0;
            if (seq) {
                lengths=seq->lengths;
                remaining=seq->firstLength();
            }
        }
        void off() noexcept {
            sequence=nullptr;
            if (!releasing) voice.release();
            releasing=true;
        }
    };
    std::array<Slot,16> slots{};
    std::array<Control,16> controls{};
    unsigned rate=0;
    Ramp depth;
    std::uint64_t serial=0;
    Overflow overflow=Overflow::reject;
    VocalWheel wheel{2,true};
    Slot* held(std::uint64_t owner) noexcept {
        if (owner) for (auto& s:slots)
            if (s.owner==owner && s.voice.active() && !s.releasing) return &s;
        return nullptr;
    }
    static bool on(const Event& e) noexcept { return (e.status>>4)==9 && e.b; }
    static bool off(const Event& e) noexcept {
        return (e.status>>4)==8 || ((e.status>>4)==9 && !e.b);
    }
    Issue apply(const Event& e,Result& result) noexcept {
        const unsigned ch=(e.status&15)+1;
        auto& ctrl=controls[ch-1];
        if ((on(e) || e.selection || (off(e) && !e.owner)) && e.selection!=ctrl.selection)
            return Issue::stale;
        if (on(e)) {
            if (bool(e.source)==bool(e.sequence) || e.owner ||
                (e.sequence && (e.sequence->rate!=rate || e.sequence->key!=int(e.a)))) return Issue::source;
            if (serial==UINT64_MAX) return Issue::exhausted;
            Slot *same=nullptr,*ending=nullptr,*empty=nullptr;
            for (auto& s:slots) {
                if (!s.voice.active()) {
                    if (!empty) empty=&s;
                } else if (s.channel==ch) {
                    if (s.key==e.a) same=&s;
                    if (!ending && s.releasing && s.sounded) ending=&s;
                }
            }
            Slot* dst=same?same:ending?ending:empty;
            if (!dst) {
                if (overflow==Overflow::reject) return Issue::full;
                dst=&slots.front();
                ++result.replacements;
                result.displaced=dst->owner;
            }
            dst->bind(e.sequence);
            const auto input=e.sequence?e.sequence->initial():*e.source;
            const bool link=dst->channel==ch && dst->voice.active();
            const auto velocity=e.b/127.f;
            if (input.recording) {
                if (!dst->voice.startRecorded(int(e.a),velocity,*input.recording,input.frames,link))
                    return Issue::source;
            } else if (input.frames || !dst->voice.start(int(e.a),velocity,input.phone,link))
                return Issue::source;
            if (e.delivery && !dst->voice.setDelivery(*e.delivery)) return Issue::delivery;
            dst->offsetMs=e.delivery?e.delivery->elapsedMs:0;
            dst->owner=++serial;
            dst->channel=ch;
            dst->key=e.a;
            dst->releasing=false;
            dst->sounded=link && dst->sounded;
            return Issue::ok;
        }
        if (e.source || e.sequence || e.delivery || (e.owner && !off(e))) return Issue::midi;
        if (off(e)) {
            for (auto& s:slots)
                if (s.channel==ch && s.key==e.a && s.voice.active() && (!e.owner || e.owner==s.owner))
                    s.off();
            return Issue::ok;
        }
        VocalEvent v{};
        if ((e.status>>4)==14) {
            if (!wheel.decode(v,0,e.status,e.a,e.b)) return Issue::midi;
            ctrl.bend=v.value;
        } else if ((e.status>>4)==11 && e.a==11) {
            bool sounding=false;
            for (const auto& s:slots)
                if (s.channel==ch && s.voice.active() && s.sounded) sounding=true;
            ctrl.gain.set(e.b/127.f,sounding?rate*4/1000:0);
        } else if ((e.status>>4)==11 && (e.a==120 || e.a==123) && !e.b) {
            ctrl.air.stop();
            for (auto& s:slots) if (s.channel==ch && s.voice.active()) s.off();
        } else return Issue::midi;
        return Issue::ok;
    }
public:
    bool reset(unsigned hz,Overflow policy=Overflow::reject,VocalWheel bend={2,true}) noexcept {
        if ((hz!=44100 && hz!=48000 && hz!=96000) || !(bend.range>=0 && bend.range<=24) ||
            (policy!=Overflow::reject && policy!=Overflow::replaceFirst)) return false;
        rate=hz;
        overflow=policy;
        wheel=bend;
        depth={};
        controls={};
        for (auto& c:controls) c.air.reset(hz);
        slots={};
        for (auto& s:slots) s.voice.reset(hz);
        return true;
    }
    // Called at a block boundary after a successful bank load. The old
    // channel no longer borrows audio. Only a short scalar release remains.
    std::uint64_t selectSinger(unsigned channel) noexcept {
        if (!rate || !channel || channel>16 || serial==UINT64_MAX) return 0;
        auto& c=controls[channel-1];
        c.selection=++serial;
        c.air.stop();
        c.residual=c.last;
        c.fade=rate*3/1000;
        for (auto& s:slots) if (s.channel==channel) {
            s={};
            s.voice.reset(rate);
        }
        return c.selection;
    }
private:
    template<class Read,class Apply>
    static Result route(unsigned count,Read get,Apply applyEvent) noexcept {
        std::array<std::bitset<128>,16> starts{};
        unsigned first=count;
        bool ordered=false;
        for (unsigned i=0;i<count;++i) {
            const auto& e=get(i);
            if (e.status>255 || e.a>127 || e.b>127) return {Issue::midi,i};
            if (on(e)) {
                first=std::min(first,i);
                starts[e.status&15].set(e.a);
            }
            if ((e.status>>4)==11 && (e.a==120 || e.a==123)) ordered=true;
        }
        Result result{Issue::ok};
        for (unsigned pass=0;pass<3;++pass) {
            for (unsigned i=0;i<count;++i) {
                const auto& e=get(i);
                const auto& keys=starts[e.status&15];
                const bool early=off(e) && keys.any() && !keys[e.a];
                if ((ordered || i<first?0u:early?1u:2u)!=pass) continue;
                const auto issue=applyEvent(i,result);
                if (issue!=Issue::ok) return {issue,i};
            }
        }
        return result;
    }
public:
    // All events at one frame commit together. Preserve same-key order.
    // Channel-wide releases form barriers, so keep host order in such batches.
    Result dispatchFrame(const Event* events,unsigned count) noexcept {
        if (!rate) return {Issue::clock};
        if (!events || !count || count>256) return {Issue::batch};
        auto next=*this;
        auto result=route(count,[&](unsigned i)->const Event& {return events[i];},
            [&](unsigned i,Result& r){return next.apply(events[i],r);});
        if (result.issue!=Issue::ok) return result;
        *this=next;
        return result;
    }
    std::uint64_t attack(unsigned channel,unsigned key) const noexcept {
        for (const auto& s:slots)
            if (s.channel==channel && s.key==key && !s.releasing && s.voice.active()) return s.owner;
        return 0;
    }
    bool articulate(std::uint64_t owner,const Source& input) noexcept {
        return articulate(owner,input,0);
    }
    bool articulate(std::uint64_t owner,const Source& input,std::uint64_t selection) noexcept {
        auto* s=held(owner);
        if (!s || controls[s->channel-1].selection!=selection) return false;
        const bool changed=input.recording?s->voice.articulateRecorded(*input.recording,input.frames):
            !input.frames && s->voice.articulate(input.phone);
        if (changed) s->sequence=nullptr;
        return changed;
    }
    bool setDelivery(std::uint64_t owner,const Voice::Delivery& d) noexcept {
        auto* s=held(owner);
        return s && s->voice.setDelivery(d);
    }
    bool retime(std::uint64_t owner,unsigned totalMs) noexcept {
        auto* s=held(owner);
        return s && s->voice.retime(totalMs);
    }
    bool retimeRecorded(std::uint64_t owner,unsigned remaining) noexcept {
        auto* s=held(owner);
        return s && !s->sequence && s->voice.retimeRecorded(remaining);
    }
    // remaining includes the rest of the current sound and all future
    // sounds. Scale future durations first, reserving the balance for now.
    bool followTempo(std::uint64_t owner,unsigned remaining,double ratio) noexcept {
        auto* s=held(owner);
        if (!s || !s->sequence || !remaining || remaining>rate*60 ||
            !(ratio>0 && std::isfinite(ratio))) return false;
        auto lengths=s->lengths;
        const auto& seq=*s->sequence;
        if (seq.steps) {
            const double scale=s->scale*ratio;
            if (!(scale>0 && std::isfinite(scale))) return false;
            for (unsigned i=s->part+1;i<seq.count;++i) {
                const double scaled=seq.steps[i].frames*scale;
                if (scaled>=remaining) return false;
                const auto n=std::max(1u,unsigned(std::lround(scaled)));
                if (n>=remaining || Sequence::milliseconds(n,rate)>16383) return false;
                remaining-=n;
            }
            const auto ms=Sequence::milliseconds(s->elapsed+remaining,rate);
            if (ms>16383 || (seq.steps[s->part].source.recording?
                !s->voice.retimeRecorded(remaining):!s->voice.retime(ms))) return false;
            s->remaining=remaining;
            s->scale=scale;
            return true;
        }
        for (unsigned i=s->part+1;i<seq.count;++i) {
            const auto scaled=lengths[i]*ratio;
            if (scaled>=remaining || !std::isfinite(scaled)) return false;
            const auto n=std::max(1u,unsigned(std::lround(scaled)));
            if (n>=remaining || n<seq.sounds[i].splice || (1000ULL*n+rate/2)/rate>16383)
                return false;
            lengths[i]=n;
            remaining-=n;
        }
        if (!s->voice.retimeRecorded(remaining)) return false;
        s->lengths=lengths;
        s->remaining=remaining;
        return true;
    }
    bool setDepth(float target) noexcept {
        if (!rate || !(target>=0 && target<=1)) return false;
        depth.set(target,rate*15/1000);
        return true;
    }
    bool breath(unsigned channel,double strength,bool inhale,std::uint64_t frames,
                std::uint64_t seed,std::uint64_t elapsed=0) noexcept {
        return rate && channel && channel<=16 &&
            controls[channel-1].air.start(strength,inhale,frames,seed,elapsed);
    }
    bool render(float* out,unsigned frames) noexcept {
        if (!rate || !out || !frames) return false;
        for (unsigned i=0;i<frames;++i) {
            const auto amount=depth.next();
            float sum=0;
            for (auto& c:controls) {
                c.last=c.gain.next()*c.air.sample();
                if (c.fade) {
                    const float t=float(c.fade--)/(rate*3/1000);
                    c.last+=c.residual*t*t*(3-2*t);
                }
                sum+=c.last;
            }
            for (auto& s:slots) if (s.voice.active()) {
                if (s.sequence && !s.remaining && s.part+1<s.sequence->count) {
                    const auto j=s.part+1;
                    if (s.sequence->steps) {
                        const auto& step=s.sequence->steps[j];
                        const auto n=std::max(1u,unsigned(std::lround(step.frames*s.scale)));
                        if (step.source.recording) {
                            if (!s.voice.articulateRecorded(*step.source.recording,n)) return false;
                        } else {
                            auto phone=step.source.phone;
                            phone.ms=Sequence::milliseconds(n,rate);
                            if (!s.voice.articulate(phone)) return false;
                        }
                        if (step.replace) {
                            auto d=step.delivery;
                            d.elapsedMs=s.offsetMs;
                            if (!s.voice.setDelivery(d)) return false;
                        }
                        s.remaining=n;
                        s.elapsed=0;
                    } else {
                        if (!s.voice.articulateRecorded(s.sequence->sounds[j],s.lengths[j])) return false;
                        s.remaining=s.lengths[j];
                    }
                    s.part=j;
                }
                if (s.sequence && s.remaining) {
                    --s.remaining;
                    ++s.elapsed;
                }
                auto& c=controls[s.channel-1];
                float x=0;
                if (!s.voice.render(&x,1,c.bend,std::clamp(c.gain.value,0.f,1.f),amount)) return false;
                sum+=x;
                c.last+=x;
                s.sounded=true;
            }
            const auto magnitude=std::abs(sum);
            out[i]=magnitude>.9f?std::copysign(.9f+.1f*std::tanh(10.f*(magnitude-.9f)),sum):sum;
        }
        return true;
    }
};
} // namespace ostf::singing
