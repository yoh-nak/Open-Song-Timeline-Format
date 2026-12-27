// SPDX-License-Identifier: MIT
#pragma once
#include "live_timeline.hpp"
#include "../../../../sdk/singing-dsp/include/ostf/singing/held_timing.hpp"
#include <numeric>
#include <atomic>

namespace ostf_example {

// Worker-side key ownership for saved lyrics and staged program edits.
// A released key may still occupy a voice until the pedal is lifted.
class LiveKeys {
    struct Key {
        unsigned held=0,owner=0;
        bool closed=false,friction=false,deferred=false,finite=false;
    };
    const bool poly;
    std::vector<Key> keys;
    std::array<bool,16> pedal{};
    unsigned occupied=0;
    const bool replace;
    std::array<uint16_t,16> lanes{};
    std::array<bool,2048> retired{};
public:
    uint8_t displacedProgram=0;
    uint16_t displaced=0; // one-based channel/key index, zero means no takeover
    explicit LiveKeys(bool enabled,bool takeover=false):poly(enabled),keys(enabled?2048:16),
        replace(enabled && takeover) {}
    Key& at(unsigned ch,unsigned key) { return keys[poly?128*ch+key:ch]; }
    bool update(unsigned ch,unsigned type,unsigned a,unsigned b) {
        displaced=0;
        displacedProgram=0;
        if (ch>=16 || a>=128 || b>=128) return false;
        auto& k=at(ch,a);
        const auto id=128*ch+a;
        if (replace) {
            // A retired key cannot be reused before its old off. MIDI 1
            // has no identity to distinguish the two releases.
            if (type==9 && b && retired[id]) return false;
            if (type==8 || (type==9 && !b)) retired[id]=false;
            if (type==11 && (a==120 || a==123) && !b)
                std::fill_n(retired.begin()+128*ch,128,false);
        }
        if (type==9 && b && poly && !k.held && !k.deferred) {
            if (replace) {
                auto lane=std::find(lanes.begin(),lanes.end(),0);
                if (lane==lanes.end()) {
                    lane=lanes.begin();
                    auto& victim=keys[*lane-1];
                    if (victim.closed || victim.friction) return false;
                    displaced=*lane;
                    displacedProgram=uint8_t(victim.owner);
                    retired[displaced-1]=victim.held!=0;
                    victim={};
                    --occupied;
                }
                *lane=uint16_t(id+1);
            }
            if (occupied>=16) return false;
            ++occupied;
        }
        if ((type==8 || (type==9 && !b)) && k.held==a && a) {
            if (poly && k.friction) return false;
            k.held=0;
            if (poly && !(k.deferred=pedal[ch])) --occupied;
        }
        if (type==11 && a==64 && poly) pedal[ch]=b>=64;
        const bool reset=type==11 && (a==120 || a==123) && !b;
        if (reset || (poly && type==11 && a==64 && b<64)) {
            if (!poly) { at(ch,0).held=0; return true; }
            if (a==120) pedal[ch]=false;
            for (unsigned n=0;n<128;++n) {
                auto& key=at(ch,n);
                if (!key.deferred && !(reset && key.held)) continue;
                if (key.friction) return false;
                key.held=0;
                key.deferred=pedal[ch];
                if (!key.deferred) --occupied;
            }
        }
        if (replace && (type==8 || (type==9 && !b) || type==11)) {
            for (auto& slot:lanes) if (slot && !keys[slot-1].held && !keys[slot-1].deferred)
                slot=0;
        }
        return true;
    }
};

// Worker-side exact clock for step tempo maps. Ticks are relative to the
// score origin. The host supplies the exact decimal BPM as a positive ratio.
class LiveTempo {
public:
    // The original default checks global dispatch order. In perChannel mode
    // the host may concatenate independent tracks, one per MIDI channel.
    enum class Order { timeline, perChannel };
    LiveTempo()=default;
    explicit LiveTempo(Order order):ordering(order) {}
    struct Change {
        uint64_t at;
        uint32_t numerator,denominator=1;
    };
    struct Event {
        uint64_t tick;
        uint8_t status,a,b;
        uint32_t advance48=0; // source frames BEFORE the musical target
        // Optional positive CC20/21 gate. Both fields zero keeps raw MIDI.
        uint64_t breathEnd=0; // exclusive score tick
        uint32_t packetFrames=0; // 48 kHz length, zero with breathEnd queries the binding
        // A timed synthesis row dispatches at tick itself. Validate its
        // prepared source spans again when staging a different tempo map.
        uint64_t vowelTick=0,endTick=0;
        uint32_t onset48=0,gate48=0;
        bool closure=false; // Negotiated CC24 only.
        bool polyphonic=false; // Uniform over the prepared score.
        // Only on a release immediately paired with the next vowel target.
        // Both zero preserves an independently timed MIDI release.
        uint8_t pickupChannel=0,pickupKey=0;
        bool finishBreath=false; // Scheduled breath may span a program change.
        bool capBreathAtPickup=false; // Limit an authored gate to the next attack on this channel.
        bool replace=false; // prepared by the worker, uniform across the plan
        uint16_t displaced=0;
        uint8_t displacedProgram=0; // slot at key-down, not the current program
        uint32_t sustain48=0; // bound by restoreTimed, attack to the next terminating event
        // Optional worker constraint. Nonzero displaced pins both the key
        // and its singer slot. Failed checks never overwrite the constraint.
        bool bindDisplaced(const LiveKeys& keys) noexcept {
            if (displaced ? (displaced!=keys.displaced || displacedProgram!=keys.displacedProgram)
                          : displacedProgram!=0) return false;
            displaced=keys.displaced;
            displacedProgram=keys.displacedProgram;
            return true;
        }
        bool linked() const noexcept { return pickupChannel || pickupKey; }
        bool follows(const Event& next) const noexcept {
            return pickupChannel && pickupChannel<=16 && pickupKey>=36 && pickupKey<=96 &&
                   (status>>4)==8 && !b && !closure && !endTick && !vowelTick &&
                   !onset48 && !gate48 && !breathEnd && !packetFrames &&
                   next.tick==tick && next.status==0x90+pickupChannel-1 &&
                   next.a==pickupKey && next.b && !next.endTick && !next.linked();
        }
    };
    enum class Result { ok, stale, invalidMap, overflow, order, limit, unavailable, busy,
                        invalidBreath, breathTooShort, packetTooShort, breathConflict,
                        noInventory, missingProgram, missingBreath, lengthMismatch, identity, selection, lyric, closureTooShort };
private:
    friend class LiveRecall;
    // Resolve on private staging copies only, after the destination singer
    // and its actual preutterance are known, before host-rate rounding.
    static bool bindReleases(std::vector<Event>& midi) noexcept {
        for (size_t j=0;j<midi.size();++j) if (midi[j].linked()) {
            if (j+1==midi.size() || !midi[j].follows(midi[j+1])) return false;
            midi[j].advance48=midi[j+1].advance48;
        }
        return true;
    }
    struct Ratio {
        uint64_t n=0,d=1;
        void reduce() noexcept {
            const auto g=std::gcd(n,d);
            n/=g; d/=g;
        }
        bool add(Ratio speed,uint64_t ticks) noexcept {
            if (!ticks) return true;
            const auto common=std::gcd(speed.d,ticks);
            speed.d/=common;
            ticks/=common;
            if (ticks>UINT64_MAX/speed.n) return false;
            speed.n*=ticks;
            const auto g=std::gcd(d,speed.d);
            const auto left=speed.d/g,right=d/g;
            if (d>UINT64_MAX/left || n>UINT64_MAX/left ||
                speed.n>(UINT64_MAX-n*left)/right) return false;
            n=n*left+speed.n*right;
            d*=left;
            reduce();
            return true;
        }
        uint64_t nearest() const noexcept {
            const auto q=n/d,r=n%d;
            return q+(r>d-r || (r==d-r && q%2));
        }
    };
    struct Segment { uint64_t at; Ratio elapsed,speed; };
    std::vector<Segment> segments;
    unsigned hz=0;
    Order ordering=Order::timeline;
public:
    // Existing times and input data are untouched on failure.
    Result prepare(unsigned rate,uint32_t ppq,const std::vector<Change>& changes) {
        if (!ppq || (rate!=44100 && rate!=48000 && rate!=96000) ||
            changes.empty() || changes.size()>256 || changes.front().at) return Result::invalidMap;
        std::vector<Segment> next;
        Ratio elapsed;
        for (const auto& c:changes) {
            if (!c.denominator || c.numerator<c.denominator ||
                c.numerator>1000ULL*c.denominator || c.at>9007199254740991ULL ||
                (!next.empty() && c.at<=next.back().at)) return Result::invalidMap;
            if (!next.empty() && !elapsed.add(next.back().speed,c.at-next.back().at))
                return Result::overflow;
            Ratio speed{60ULL*rate*c.denominator,uint64_t(ppq)*c.numerator};
            speed.reduce();
            next.push_back({c.at,elapsed,speed});
        }
        segments.swap(next);
        hz=rate;
        return Result::ok;
    }
private:
    Result scaledFrame(uint64_t tick,int64_t& out,unsigned rate) const noexcept {
        if (segments.empty() || tick>9007199254740991ULL) return Result::invalidMap;
        const auto it=std::upper_bound(segments.begin(),segments.end(),tick,
            [](uint64_t t,const Segment& s){return t<s.at;});
        const auto& segment=*(it-1);
        auto value=segment.elapsed;
        if (!value.add(segment.speed,tick-segment.at)) return Result::overflow;
        if (rate!=hz) {
            Ratio factor{rate,hz};
            factor.reduce();
            const auto a=std::gcd(value.n,factor.d),b=std::gcd(value.d,factor.n);
            if (value.n/a>UINT64_MAX/(factor.n/b) || value.d/b>UINT64_MAX/(factor.d/a))
                return Result::overflow;
            value={value.n/a*(factor.n/b),value.d/b*(factor.d/a)};
        }
        if (value.nearest()>INT64_MAX)
            return Result::overflow;
        out=int64_t(value.nearest());
        return Result::ok;
    }

public:
    unsigned sampleRate() const noexcept { return hz; }
    Result frame(uint64_t tick,int64_t& out) const noexcept {
        return scaledFrame(tick,out,hz);
    }
    // Invert the step-tempo clock within the note's search interval.
    // Exact half-way positions prefer the earlier tick.
    Result sourceTick(int64_t target,uint64_t end,uint64_t& out) const noexcept {
        int64_t left=0,right;
        const auto status=sourceFrame(end,right);
        if (status!=Result::ok) return status;
        if (target<0 || target>right) return Result::order;
        uint64_t lo=0,hi=end;
        while (hi-lo>1) {
            const auto mid=lo+(hi-lo)/2;
            int64_t value;
            const auto mapped=sourceFrame(mid,value);
            if (mapped!=Result::ok) return mapped;
            if (value<target) { lo=mid; left=value; }
            else { hi=mid; right=value; }
        }
        out=target-left<=right-target?lo:hi;
        return Result::ok;
    }
    Result attackFrame(uint64_t tick,uint32_t advance48,int64_t& out) const noexcept {
        const auto status=frame(tick,out);
        if (status==Result::ok) out-=int64_t(Ratio{uint64_t(advance48)*hz,48000}.nearest());
        return status;
    }
    Result sourceFrame(uint64_t tick,int64_t& out) const noexcept {
        return scaledFrame(tick,out,48000);
    }
    // Minimum whole 48 kHz frames covering the rounded host interval.
    // Keep the same tick endpoints when rebuilding a tempo revision.
    Result breathFrames(uint64_t begin,uint64_t end,uint32_t& required) const noexcept {
        if (end<=begin) return Result::invalidBreath;
        int64_t start,stop;
        auto status=frame(begin,start);
        if (status!=Result::ok) return status;
        status=frame(end,stop);
        if (status!=Result::ok) return status;
        const auto gate=ostf::singing::planBreathGate(hz,start,stop);
        if (gate.status==ostf::singing::BreathGate::Status::ok) required=gate.required48;
        return gateResult(gate.status);
    }
private:
    static Result gateResult(ostf::singing::BreathGate::Status status) noexcept {
        using Status=ostf::singing::BreathGate::Status;
        if (status==Status::ok) return Result::ok;
        if (status==Status::tooShort) return Result::breathTooShort;
        if (status==Status::limit) return Result::limit;
        return Result::invalidBreath;
    }

    // After pickup mapping, channel merge and held edits, the actual
    // dispatch order must displace the same keys as lyric preparation.
    static bool checkOwners(const std::vector<LiveTimeline::Midi>& events) {
        LiveKeys keys(true,true);
        std::array<unsigned,16> selected{};
        for (const auto& e:events) {
            const unsigned ch=e.status&15,type=e.status>>4;
            if (!keys.update(ch,type,e.a,e.b) || e.displaced!=keys.displaced ||
                e.displacedProgram!=keys.displacedProgram) return false;
            if (type==12) selected[ch]=e.a;
            if (type==9 && e.b) {
                auto& k=keys.at(ch,e.a);
                k.held=e.a;
                k.owner=selected[ch];
                k.deferred=k.closed=false;
            } else if (type==11 && (e.a==22 || e.a==24)) {
                auto& k=keys.at(ch,e.b);
                if (!k.held || (e.a==24 && k.closed)) return false;
                k.closed=e.a==24;
            }
        }
        return true;
    }

    Result measure(const std::vector<Event>& midi,std::vector<uint32_t>& lengths) const {
        std::vector<LiveTimeline::Midi> mapped;
        LiveTimeline::Requirements needs{};
        return mapEvents(midi,mapped,needs,nullptr,&lengths);
    }
    Result mapEvents(const std::vector<Event>& midi,std::vector<LiveTimeline::Midi>& events,
                     LiveTimeline::Requirements& needs,
                     const std::vector<int64_t>* revised=nullptr,
                     std::vector<uint32_t>* lengths=nullptr) const {
        if (lengths) lengths->assign(midi.size(),0);
        needs={};
        // A held edit supplies host dispatch frames, already including pickups.
        const auto dispatch=[&](size_t i,int64_t initial) {
            return revised && (*revised)[i]!=INT64_MIN ? (*revised)[i] : initial;
        };
        std::array<int64_t,16> priorPickup;
        priorPickup.fill(INT64_MIN);
        std::array<uint8_t,16> programs{};
        std::array<int64_t,16> occupied{},last{};
        std::array<bool,16> carry{};
        struct Gate {
            unsigned key=0;
            uint64_t vowel=0;
            int64_t close=-1,sourceClose=-1,startFrame=0;
            size_t timed=0;
        };
        const bool poly=!midi.empty() && midi.front().polyphonic;
        const bool replace=!midi.empty() && midi.front().replace;
        if (replace && !poly) return Result::unavailable;
        std::vector<Gate> gates(poly?2048:16);
        last.fill(INT64_MIN);
        bool merge=false;
        std::vector<LiveTimeline::Midi> releases;
        // Resolve after singer selection. Ignore unrelated channels even
        // when their pickups are earlier than the next local consonant.
        std::vector<size_t> following;
        if (std::any_of(midi.begin(),midi.end(),[](const auto& e){return e.capBreathAtPickup;})) {
            following.resize(midi.size());
            std::array<size_t,16> next;
            next.fill(midi.size());
            for (size_t j=midi.size();j--;) {
                const auto& e=midi[j];
                auto& target=next[e.status&15];
                following[j]=target;
                if (e.b && ((e.status>>4)==9 || ((e.status>>4)==11 && e.a==22))) target=j;
            }
        }
        for (size_t j=0;j<midi.size();++j) {
            const auto& event=midi[j];
            if (event.linked() && (j+1==midi.size() || !event.follows(midi[j+1]) ||
                event.advance48!=midi[j+1].advance48)) return Result::lyric;
            int64_t f;
            const auto status=attackFrame(event.tick,event.advance48,f);
            if (status!=Result::ok) return status;
            if (event.endTick || event.vowelTick || event.onset48 || event.gate48) {
                const bool attack=(event.status>>4)==9 && event.b;
                const bool change=(event.status>>4)==11 && event.a==22 && event.b;
                if ((!attack && !change) || event.advance48 || event.tick>event.vowelTick ||
                    event.vowelTick>=event.endTick) return Result::order;
                int64_t start,vowel,end,hostVowel,hostEnd;
                if (sourceFrame(event.tick,start)!=Result::ok ||
                    sourceFrame(event.vowelTick,vowel)!=Result::ok ||
                    sourceFrame(event.endTick,end)!=Result::ok ||
                    frame(event.vowelTick,hostVowel)!=Result::ok ||
                    frame(event.endTick,hostEnd)!=Result::ok) return Result::overflow;
                if (vowel-start!=event.onset48 || end-vowel!=event.gate48) return Result::stale;
                if (hostEnd<=hostVowel || (event.onset48 && hostVowel<=f)) return Result::order;
            }
            const auto channel=event.status&15;
            if (event.replace!=replace || (!replace && (event.displaced || event.displacedProgram))) return Result::unavailable;
            if (event.polyphonic!=poly || (poly && (event.a>127 || event.b>127))) return Result::unavailable;
            const unsigned type=event.status>>4;
            const bool attack=type==9 && event.b;
            const bool phone=type==11 && event.a==22 && event.b;
            if (attack || phone) priorPickup[channel]=dispatch(j,f);
            if (event.capBreathAtPickup && priorPickup[channel]>f) return Result::breathConflict;
            const bool all=type==11 && (event.a==120 || event.a==123) && !event.b;
            const unsigned key=phone || event.closure ? event.b : event.a;
            if (event.sustain48 && ((!attack && !phone) || event.endTick)) return Result::lyric;
            // Both endpoints use the same score-to-48 kHz rounding and the
            // actual resolved pickups. No host-frame round trip.
            const auto finish=[&](Gate& held) {
                if (!held.timed) return Result::ok;
                const auto index=held.timed-1;
                const auto& on=midi[index];
                int64_t a,b;
                if (sourceFrame(on.tick,a)!=Result::ok || sourceFrame(event.tick,b)!=Result::ok)
                    return Result::overflow;
                a-=on.advance48;
                b-=event.advance48;
                if (b<=a || f<=held.startFrame) return Result::order;
                const auto duration=uint64_t(b)-uint64_t(a);
                if (duration>UINT32_MAX) return Result::overflow;
                if (lengths) (*lengths)[index]=uint32_t(duration);
                else if (duration!=on.sustain48) return Result::stale;
                held.timed=0;
                return Result::ok;
            };
            if (event.displaced) {
                if (event.displaced>gates.size()) return Result::lyric;
                auto& victim=gates[event.displaced-1];
                const auto result=finish(victim);
                if (result!=Result::ok) return result;
                victim={};
            }
            const unsigned first=poly?128*channel+(all?0:key):channel;
            for (unsigned n=first;n<first+(poly && all?128:1);++n) {
                auto& gate=gates[n];
                const bool stop=((type==8 || (type==9 && !event.b)) && event.a==gate.key) ||
                                (type==11 && (event.a==120 || event.a==123) && !event.b);
                if (event.closure || attack || phone || stop) {
                    const auto result=finish(gate);
                    if (result!=Result::ok) return result;
                }
                if (event.linked()) {
                    if (!gate.key || gate.key!=event.a) return Result::lyric;
                    int64_t previous,source,target;
                    if (frame(gate.vowel,previous)!=Result::ok ||
                        sourceFrame(gate.vowel,source)!=Result::ok ||
                        sourceFrame(event.tick,target)!=Result::ok) return Result::overflow;
                    if (f<=previous || target-source<=event.advance48) return Result::order;
                }
                if (event.closure) {
                    if (type!=11 || event.a!=24 || !gate.key || gate.key!=event.b ||
                        event.advance48 || gate.close>=0) return Result::lyric;
                    gate.close=f;
                    if (sourceFrame(event.tick,gate.sourceClose)!=Result::ok) return Result::overflow;
                } else if (attack || phone || stop) {
                    if (gate.close>=0) {
                        if (phone && gate.key!=event.b) return Result::lyric;
                        int64_t vowel,source,target;
                        if (frame(gate.vowel,vowel)!=Result::ok ||
                            sourceFrame(gate.vowel,source)!=Result::ok ||
                            sourceFrame(event.tick,target)!=Result::ok) return Result::overflow;
                        if (f<0 || !ostf::singing::validClosureWindow(vowel,gate.close,f,0,hz) ||
                            !ostf::singing::validClosureWindow(source,gate.sourceClose,target,event.advance48,48000))
                            return Result::closureTooShort;
                    }
                    gate={};
                    if (!stop) {
                        gate.key=phone?event.b:event.a;
                        if (event.sustain48) {
                            gate.timed=j+1;
                            gate.startFrame=f;
                        }
                        gate.vowel=event.endTick?event.vowelTick:event.tick;
                    }
                }
            }
            if (ordering==Order::perChannel) {
                if (event.status<0x80 || event.status>=0xf0) return Result::unavailable;
                if (f<last[channel]) return Result::order;
                last[channel]=f;
            }
            if (!events.empty() && f<events.back().frame) {
                if (ordering==Order::timeline) return Result::order;
                merge=true;
            }
            if ((event.status>>4)==12) programs[channel]=event.a;
            const bool air=(event.status>>4)==11 && (event.a==20 || event.a==21);
            if ((event.finishBreath || event.capBreathAtPickup) && (!air || !event.breathEnd)) return Result::invalidBreath;
            if (occupied[channel] && f<occupied[channel]) {
                if (air || (type==11 && (event.a==120 || event.a==123))) return Result::breathConflict;
                if (type==12) {
                    if (!carry[channel]) return Result::breathConflict;
                    if (event.a>1) return Result::missingProgram;
                    if (event.a) needs.alternate|=uint16_t(1u<<channel);
                }
            }
            if (event.breathEnd || event.packetFrames) {
                if (!air || event.advance48 || !event.b || event.b>127 ||
                    event.packetFrames==1 || event.packetFrames>480000)
                    return Result::invalidBreath;
                if (event.breathEnd<=event.tick) return Result::invalidBreath;
                int64_t end;
                const auto mapped=frame(event.breathEnd,end);
                if (mapped!=Result::ok) return mapped;
                int64_t pickup=INT64_MAX;
                if (event.capBreathAtPickup && following[j]<midi.size()) {
                    const auto& target=midi[following[j]];
                    const auto rc=attackFrame(target.tick,target.advance48,pickup);
                    if (rc!=Result::ok) return rc;
                    pickup=dispatch(following[j],pickup);
                }
                const auto gate=ostf::singing::planBreathGate(hz,f,end,pickup);
                if (gate.status!=ostf::singing::BreathGate::Status::ok) return gateResult(gate.status);
                const auto required=gate.required48;
                if (event.packetFrames && event.packetFrames<required) return Result::packetTooShort;
                const auto program=programs[channel];
                if (program>1) return Result::missingProgram;
                auto& need=needs.slots[channel][program][event.a-20];
                if (event.packetFrames && need.declared && need.declared!=event.packetFrames)
                    return Result::lengthMismatch;
                needs.any=true;
                need.minimum=std::max(need.minimum,required);
                if (event.packetFrames) need.declared=event.packetFrames;
                else needs.automatic=true;
                if (midi.size()+releases.size()>=4096) return Result::limit;
                occupied[channel]=gate.end;
                carry[channel]=event.finishBreath;
                if (carry[channel]) needs.carry|=uint16_t(1u<<channel);
                releases.push_back({gate.fade,event.status,event.a,0});
            }
            events.push_back({f,event.status,event.a,event.b,event.displaced,event.displacedProgram});
        }
        for (const auto& gate:gates) if (gate.close>=0 || gate.timed) return Result::lyric;
        if (revised) {
            for (size_t j=0;j<events.size();++j) events[j].frame=dispatch(j,events[j].frame);
            merge=true;
        }
        if (merge || !releases.empty()) {
            // Stable ties preserve host order, including a program change
            // immediately followed by a note. Generated stops follow ties.
            events.insert(events.end(),releases.begin(),releases.end());
            std::stable_sort(events.begin(),events.end(),[](const auto& a,const auto& b) {
                return a.frame<b.frame;
            });
        }
        if (replace && !checkOwners(events)) return Result::lyric;
        return Result::ok;
    }
public:
    // Worker only. No access to the playing instance or its event storage.
    Result stage(LiveTimeline::Edit& out,uint64_t base,uint64_t next,uint64_t tick,
                 const std::vector<Event>& midi) const {
        out.rate=0;
        out.source.reset();
        if (next<=base) return Result::stale;
        if (midi.size()>4096) return Result::limit;
        const auto status=frame(tick,out.at);
        if (status!=Result::ok) return status;
        out.events.clear();
        const auto mapped=mapEvents(midi,out.events,out.needs);
        if (mapped!=Result::ok) return mapped;
        for (const auto& e:out.events)
            if (e.status<128 || e.a>127 || e.b>127) return Result::unavailable;
        out.replace=!midi.empty() && midi.front().replace;
        out.poly=!midi.empty() && midi.front().polyphonic;
        out.base=base;
        out.next=next;
        out.rate=hz;
        return Result::ok;
    }

    // Worker only. Use the full authored score, including the requested
    // program change at tick. Recompute pickups from the owning voice.
    Result stageSelection(LiveTimeline::Edit& out,uint64_t base,uint64_t next,uint64_t tick,
                          const std::vector<Event>& score,const LiveTimeline::Routes& routes,
                          unsigned channel,unsigned program,uint32_t kind,
                          const ostf_live_identity_t& expected) const {
        out.rate=0;
        if (!routes) return Result::noInventory;
        if (!channel || channel>16 || program>1) return Result::missingProgram;
        if (score.size()>4096) return Result::limit;
        const auto& target=routes->slots[channel-1][program];
        if (target.rows.empty()) return Result::missingProgram;
        const char* fields[]={expected.singer,expected.singer_version,expected.bank,expected.bank_version};
        if (kind!=target.kind) return Result::identity;
        for (unsigned i=0;i<4;++i)
            if (!fields[i] || !*fields[i] || target.id[i]!=fields[i]) return Result::identity;
        std::array<unsigned,16> selected{},cursor{};
        LiveKeys keys(routes->poly,routes->replace);
        bool found=false;
        auto midi=score;
        for (auto& e:midi) {
            if (e.sustain48) return Result::stale;
            const unsigned i=e.status&15,type=e.status>>4;
            if ((e.advance48 && !e.linked()) || e.a>127 || e.b>127 || e.status<128 || type==15)
                return Result::unavailable;
            if (e.finishBreath && !(routes->carry&(1u<<i))) return Result::noInventory;
            e.polyphonic=routes->poly;
            e.replace=routes->replace;
            const bool cut=i+1==channel && e.tick==tick;
            if (type==12) {
                if (e.displaced || e.displacedProgram) return Result::lyric;
                if (e.a>1 || routes->slots[i][e.a].rows.empty()) return Result::missingProgram;
                if (cut) {
                    if (found || e.a!=program) return Result::selection;
                    found=true;
                }
                selected[i]=e.a;
                continue;
            }
            if (e.linked() && (type!=8 || !e.a || keys.at(i,e.a).held!=e.a)) return Result::lyric;
            if (!keys.update(i,type,e.a,e.b)) return Result::lyric;
            if (!e.bindDisplaced(keys)) return Result::lyric;
            auto& note=keys.at(i,type==11?e.b:e.a);
            const bool air=type==11 && (e.a==20 || e.a==21) && e.b;
            const bool attack=type==9 && e.b;
            if (cut && !found && (attack || air)) return Result::selection;
            if (air && !(routes->slots[i][selected[i]].breaths & (1u<<(e.a-20))))
                return Result::missingBreath;
            if (type==11 && e.a==24) {
                const auto& lane=routes->slots[i][note.owner];
                if (!lane.closure) return Result::unavailable;
                if (note.closed || !note.held || e.b!=note.held || e.endTick) return Result::lyric;
                e.closure=true;
                note.closed=true;
                note.friction=cursor[i]<lane.fricatives.size() && lane.fricatives[cursor[i]];
                continue;
            }
            const bool continuation=type==11 && e.a==22;
            if (!attack && !continuation) continue;
            const auto& slot=routes->slots[i][continuation ? note.owner : selected[i]];
            const unsigned key=continuation ? e.b : e.a;
            if (cursor[i]>=slot.rows.size()) return Result::lyric;
            const auto current=continuation?note.owner:selected[i];
            if (slot.fricatives[cursor[i]]!=note.friction ||
                (note.friction && (!note.held || note.owner!=current))) return Result::lyric;
            note.closed=note.friction=false;
            const auto& row=slot.rows[cursor[i]++];
            if (row.key!=key || (continuation && (!row.continuation || note.held!=key)))
                return Result::lyric;
            if (attack) { note.held=key; note.owner=selected[i]; note.deferred=false; }
            if (e.endTick) {
                if (slot.kind!=OSTF_VOICE_SYNTH || e.onset48!=row.pickup48 || e.gate48!=row.gate48)
                    return Result::stale;
            } else e.advance48=row.pickup48;
        }
        if (!found) return Result::selection;
        if (!bindReleases(midi)) return Result::lyric;
        for (unsigned i=0;i<16;++i)
            if (cursor[i]!=routes->slots[i][0].rows.size()) return Result::lyric;
        const auto status=stage(out,base,next,tick,midi);
        if (status==Result::ok) out.source=routes;
        return status;
    }

    // Worker only. Replace the remaining duration of one already playing
    // raw note. Index the attack and release in the supplied host score.
    // Timed synthesis rows still need rebuilding against their tempo map.
    Result stageHeld(LiveTimeline::Edit& out,uint64_t base,uint64_t next,uint64_t tick,
                     const std::vector<Event>& midi,size_t first,size_t off,uint64_t endTick) const {
        out.rate=0;
        if (off>=midi.size() || first>=off) return Result::order;
        const auto& on=midi[first];
        const auto& release=midi[off];
        for (size_t i=first;i<off;++i)
            if (midi[i].sustain48 && (midi[i].status&15)==(on.status&15)) return Result::stale;
        const unsigned ch=on.status&15;
        if ((on.status>>4)!=9 || !on.b || release.status!=0x80+ch ||
            release.a!=on.a || release.advance48 || release.linked()) return Result::order;
        int64_t end,old;
        if (frame(endTick,end)!=Result::ok || frame(release.tick,old)!=Result::ok)
            return Result::invalidMap;
        const auto result=stage(out,base,next,tick,midi);
        if (result!=Result::ok) return result;
        out.rate=0;
        // Use a common clock for overlapping keys. Rounding the endpoints
        // independently at the host rate can shift the next pickup by one.
        const bool remap=std::any_of(midi.begin(),midi.end(),[ch](const Event& e) {
            return (e.status&15)==ch && e.capBreathAtPickup;
        });
        const unsigned clock=(on.polyphonic || remap)?std::lcm(48000u,hz):hz;
        const unsigned scale=clock/hz;
        int64_t cutTime,oldTime,newTime;
        if (scaledFrame(tick,cutTime,clock)!=Result::ok ||
            scaledFrame(release.tick,oldTime,clock)!=Result::ok ||
            scaledFrame(endTick,newTime,clock)!=Result::ok) return Result::overflow;
        std::vector<ostf::singing::HeldTarget> targets;
        std::vector<size_t> indices,cuts;
        size_t cursor=0;
        std::vector<size_t> sources;
        for (size_t i=first;i<midi.size();++i) {
            const auto& e=midi[i];
            if ((e.status&15)!=ch) continue;
            const bool phone=e.status==0xb0+ch && e.a==22;
            if (e.polyphonic && ((e.closure || phone) ? e.b!=on.a :
                ((e.status==0x90+ch || e.status==0x80+ch) && e.a!=on.a))) continue;
            const bool gate=e.closure || phone || e.status==0x90+ch || e.status==0x80+ch ||
                            (e.status==0xb0+ch && (e.a==120 || e.a==123));
            if (!gate) continue;
            int64_t vowel;
            if (frame(e.tick,vowel)!=Result::ok) return Result::invalidMap;
            const auto lead=Ratio{uint64_t(e.advance48)*hz,48000}.nearest();
            const auto at=vowel-int64_t(lead);
            if (i>off) {
                if (at<end) return Result::order;
                break;
            }
            if (at<0 || lead>UINT32_MAX || e.endTick ||
                (i!=first && i!=off && ((!phone && !e.closure) || e.b!=on.a))) return Result::order;
            while (cursor<out.events.size()) {
                const auto& m=out.events[cursor];
                if (m.frame==at && m.status==e.status && m.a==e.a && m.b==e.b) break;
                ++cursor;
            }
            if (cursor==out.events.size()) return Result::order;
            if (e.closure) cuts.push_back(targets.size());
            if (remap) sources.push_back(i);
            indices.push_back(cursor++);
            if (i!=off) {
                int64_t exact;
                const auto pickup=Ratio{uint64_t(e.advance48)*clock,48000}.nearest();
                if (pickup>UINT32_MAX || scaledFrame(e.tick,exact,clock)!=Result::ok)
                    return Result::overflow;
                if (exact<int64_t(pickup) || ((exact-int64_t(pickup)<cutTime)!=(at<out.at)))
                    return Result::order;
                targets.push_back({uint64_t(exact),uint32_t(pickup)});
            }
        }
        if (targets.size()>1024) return Result::limit;
        if (ostf::singing::retimeHeldTargets(targets.data(),targets.size(),cutTime,oldTime,newTime)
            !=ostf::singing::HeldTiming::ok) return Result::order;
        if (scale!=1) {
            for (size_t i=0;i<targets.size();++i) {
                auto& t=targets[i];
                t.vowel=Ratio{t.vowel,scale}.nearest();
                t.pickup=uint32_t(Ratio{t.pickup,scale}.nearest());
                if (t.vowel<t.pickup || t.vowel>=uint64_t(end) ||
                    (i && t.vowel-t.pickup<=targets[i-1].vowel)) return Result::order;
                const auto at=int64_t(t.vowel-t.pickup),prior=out.events[indices[i]].frame;
                if (prior<out.at ? at!=prior : at<out.at) return Result::order;
            }
        }
        for (auto k:cuts) {
            const auto nextTarget=k+1<targets.size()?targets[k+1]:ostf::singing::HeldTarget{uint64_t(end),0};
            if (!k || !ostf::singing::validClosureWindow(targets[k-1].vowel,targets[k].vowel,
                    nextTarget.vowel,nextTarget.pickup,hz)) return Result::closureTooShort;
        }
        for (size_t i=0;i<targets.size();++i)
            out.events[indices[i]].frame=int64_t(targets[i].vowel-targets[i].pickup);
        out.events[indices.back()].frame=end;
        if (on.polyphonic) {
            // A shared lyric cursor forbids crossing another attack or
            // articulation, even when that row belongs to a different key.
            int64_t previous=INT64_MIN;
            for (const auto& m:out.events) {
                if ((m.status&15)!=ch || !((m.status==0x90+ch && m.b) ||
                    (m.status==0xb0+ch && (m.a==22 || m.a==24)))) continue;
                if (m.frame<previous) return Result::order;
                previous=m.frame;
            }
        }
        if (remap && end!=old) {
            // Regenerate stops and inventory from the same score, never
            // retain a fade or length requirement from the previous plan.
            std::vector<int64_t> revised(midi.size(),INT64_MIN);
            for (size_t i=0;i<indices.size();++i) revised[sources[i]]=out.events[indices[i]].frame;
            out.events.clear();
            const auto mapped=mapEvents(midi,out.events,out.needs,&revised);
            if (mapped!=Result::ok) return mapped;
        } else std::stable_sort(out.events.begin(),out.events.end(),[](const auto& a,const auto& b) {
            return a.frame<b.frame;
        });
        if (on.replace && !checkOwners(out.events)) return Result::lyric;
        out.rate=hz;
        return Result::ok;
    }

    // Same lifecycle as LiveTimeline::prime. A tempo edit needs a fresh
    // revision. Validate order after applying the pickup at the target rate.
    Result prime(LiveTimeline& host,uint64_t revision,const std::vector<Event>& midi,
                 const std::vector<uint64_t>& checkpoints) const {
        if (segments.empty()) return Result::invalidMap;
        if (host.hasPlan() && revision<=host.planRevision()) return Result::stale;
        if (midi.size()>4096 || checkpoints.empty() || checkpoints.size()>OSTF_LIVE_SEEK_SLOTS)
            return Result::limit;
        std::vector<int64_t> anchors;
        for (auto tick:checkpoints) {
            int64_t f;
            const auto status=frame(tick,f);
            if (status!=Result::ok) return status;
            if (!anchors.empty() && f<=anchors.back()) return Result::order;
            anchors.push_back(f);
        }
        std::vector<LiveTimeline::Midi> events;
        LiveTimeline::Requirements needs;
        if (!midi.empty() && (midi.front().polyphonic!=host.poly || midi.front().replace!=host.replace)) return Result::unavailable;
        const auto mapped=mapEvents(midi,events,needs);
        if (mapped!=Result::ok) return mapped;
        if (!events.empty() && events.front().frame<anchors.front()) {
            // A consonant preceding score zero needs a negative host origin.
            if (anchors.front()!=0) return Result::order;
            if (anchors.size()==OSTF_LIVE_SEEK_SLOTS) return Result::limit;
            anchors.insert(anchors.begin(),events.front().frame);
        }
        using Switch=LiveTimeline::Switch;
        switch (host.checkBreaths(needs,hz)) {
        case Switch::ok: break;
        case Switch::noInventory: return Result::noInventory;
        case Switch::missingProgram: return Result::missingProgram;
        case Switch::missingBreath: return Result::missingBreath;
        case Switch::packetTooShort: return Result::packetTooShort;
        case Switch::lengthMismatch: return Result::lengthMismatch;
        default: return Result::unavailable;
        }
        return host.prime(hz,revision,events,anchors)?Result::ok:Result::unavailable;
    }
};

// One producer, one audio consumer, one activation. No external Edit lifetime.
// The worker owns the slot while empty or complete, audio only while claimed.
class LiveTempoQueue {
    enum class State : unsigned { empty, ready, claimed, complete };
    static_assert(std::atomic<State>::is_always_lock_free,"requires lock-free state");
    std::atomic<State> state{State::empty};
    LiveTimeline::Edit edit;
    int64_t boundary=0;
    uint64_t scheduledPass=0;
    LiveTimeline::Switch result{};
public:
    // Worker only. An unread result also applies back pressure.
    LiveTempo::Result post(const LiveTempo& tempo,uint64_t base,uint64_t next,
                           uint64_t tick,const std::vector<LiveTempo::Event>& events) {
        return enqueue(0,tempo,base,next,tick,events);
    }
    LiveTempo::Result postFor(uint64_t pass,const LiveTempo& tempo,uint64_t base,uint64_t next,
                             uint64_t tick,const std::vector<LiveTempo::Event>& events) {
        if (!pass) return LiveTempo::Result::stale;
        return enqueue(pass,tempo,base,next,tick,events);
    }
private:
    LiveTempo::Result enqueue(uint64_t pass,const LiveTempo& tempo,uint64_t base,uint64_t next,
                              uint64_t tick,const std::vector<LiveTempo::Event>& events) {
        if (state.load(std::memory_order_acquire)!=State::empty) return LiveTempo::Result::busy;
        scheduledPass=pass;
        const auto mapped=tempo.frame(tick,boundary);
        if (mapped!=LiveTempo::Result::ok) return mapped;
        const auto status=tempo.stage(edit,base,next,tick,events);
        if (status==LiveTempo::Result::ok) state.store(State::ready,std::memory_order_release);
        return status;
    }
public:
    bool cancel() noexcept {
        auto expected=State::ready;
        return state.compare_exchange_strong(expected,State::empty,std::memory_order_acq_rel);
    }
    bool collect(LiveTimeline::Switch& out) noexcept {
        if (state.load(std::memory_order_acquire)!=State::complete) return false;
        out=result;
        state.store(State::empty,std::memory_order_release);
        return true;
    }

    // Audio only. Poll at each segment start. A future boundary is a hint:
    // poll again at the split, since the worker may cancel or replace it.
    enum class Poll { none, future, applied, rejected };
    Poll poll(LiveTimeline& timeline,int64_t first,int64_t& split) noexcept {
        auto expected=State::ready;
        if (!state.compare_exchange_strong(expected,State::claimed,std::memory_order_acquire))
            return Poll::none;
        // Check after claiming so a slow worker cannot republish a previous
        // transport pass between the test and the use of the staged edit.
        if (scheduledPass && !timeline.acceptsPass(scheduledPass,first)) {
            result=LiveTimeline::Switch::transportChanged;
            state.store(State::complete,std::memory_order_release);
            return Poll::rejected;
        }
        if (first<boundary) {
            split=boundary;
            state.store(State::ready,std::memory_order_release);
            return Poll::future;
        }
        const auto outcome=first==boundary?timeline.apply(edit):LiveTimeline::Switch::notAligned;
        result=outcome;
        state.store(State::complete,std::memory_order_release);
        return outcome==LiveTimeline::Switch::ok ? Poll::applied : Poll::rejected;
    }
};
} // namespace ostf_example
