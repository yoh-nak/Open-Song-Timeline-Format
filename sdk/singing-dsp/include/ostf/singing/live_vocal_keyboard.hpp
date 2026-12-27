// SPDX-License-Identifier: MIT
#pragma once
#include "live_vocal_mixer.hpp"

namespace ostf::singing {
class LiveVocalPart;

// Persistent channel/key bindings for hosts that deliver phonetic changes
// separately from MIDI. Construct outside the callback. Borrow all patches,
// sequences and audio for as long as a binding, voice or checkpoint uses them.
class LiveVocalKeyboard {
public:
    using Mixer=LiveVocalMixer;
    using Result=Mixer::Result;
    using Issue=Mixer::Issue;
    using Delivery=LiveFormantVoice::Delivery;
    struct Patch {
        const Mixer::Source* source=nullptr;
        const Mixer::Sequence* sequence=nullptr;
        Delivery delivery{};
    };
    // Worker-prepared, rate-specific vowel. Owned by the caller and
    // borrowed through all dependent channels, voices and checkpoints.
    class DefaultVoice {
        friend class LiveVocalPart;
        friend class LiveVocalKeyboard;
        unsigned rate;
        Mixer::Source source;
        std::shared_ptr<const LiveVocalPart> owner;
        DefaultVoice(unsigned hz,Mixer::Source voice,std::shared_ptr<const LiveVocalPart> keep)
            :rate(hz),source(voice),owner(std::move(keep)) {}
    public:
        DefaultVoice(const DefaultVoice&)=delete;
        DefaultVoice& operator=(const DefaultVoice&)=delete;
    };
    struct Air {
        double strength;
        bool inhale;
        std::uint64_t frames,seed,elapsed=0;
    };
    struct Message {
        enum class Kind { midi, bind, unbind, breath };
        Kind kind=Kind::midi;
        Mixer::Event event{};
        unsigned channel=0,key=0;
        const Patch* patch=nullptr;
        std::uint64_t selection=0;
        Air air{};
        static Message midi(Mixer::Event event) noexcept { return {Kind::midi,event}; }
        static Message bind(unsigned ch,unsigned key,const Patch& patch,std::uint64_t selection=0) noexcept {
            return {Kind::bind,{},ch,key,&patch,selection};
        }
        static Message bind(unsigned,unsigned,Patch&&,std::uint64_t=0)=delete;
        static Message unbind(unsigned ch,unsigned key,std::uint64_t selection=0) noexcept {
            return {Kind::unbind,{},ch,key,nullptr,selection};
        }
        static Message breath(unsigned ch,Air air,std::uint64_t selection=0) noexcept {
            return {Kind::breath,{},ch,0,nullptr,selection,air};
        }
    };
private:
    struct State {
        Mixer mix;
        std::array<const Patch*,2048> keys{};
        std::bitset<2048> fresh{};
        std::array<const DefaultVoice*,16> defaults{};
    };
    State live,work;
    static Issue change(Mixer& m,unsigned ch,unsigned key,const Patch& patch) noexcept {
        const auto* seq=patch.sequence;
        if (bool(seq)==bool(patch.source) || (seq && (seq->rate!=m.rate || seq->key!=int(key))))
            return Issue::source;
        const Mixer::Source first=seq?seq->initial():*patch.source;
        auto* slot=m.held(m.attack(ch,key));
        if (!slot) {
            LiveFormantVoice probe;
            if (!probe.reset(m.rate)) return Issue::clock;
            if (first.recording?!probe.startRecorded(int(key),1,*first.recording,first.frames):
                (first.frames || !probe.start(int(key),1,first.phone))) return Issue::source;
            return probe.setDelivery(patch.delivery)?Issue::ok:Issue::delivery;
        }
        if (patch.delivery.elapsedMs>LiveFormantVoice::maxGestureMs) return Issue::delivery;
        if (!m.articulate(slot->owner,first,m.controls[ch-1].selection)) return Issue::source;
        auto delivery=patch.delivery;
        delivery.elapsedMs=slot->offsetMs;
        if (!slot->voice.setDelivery(delivery)) return Issue::delivery;
        slot->bind(seq);
        return Issue::ok;
    }
    Issue apply(const Message& msg,Result& result) noexcept {
        using Kind=Message::Kind;
        auto& m=work.mix;
        auto e=msg.event;
        if (msg.kind==Kind::midi) {
            if (msg.channel || msg.key || msg.patch || msg.selection) return Issue::midi;
            if (!Mixer::on(e) || e.source || e.sequence) return m.apply(e,result);
            const unsigned index=(e.status&15)*128+e.a;
            const auto* patch=work.keys[index];
            if (!patch) {
                const auto* voice=work.defaults[e.status&15];
                if (!voice) return Issue::source;
                e.source=&voice->source;
                return m.apply(e,result);
            }
            if (e.delivery) return Issue::source;
            auto d=patch->delivery;
            if (!work.fresh[index]) d.elapsedMs=0;
            work.fresh.reset(index);
            e.delivery=&d;
            e.source=patch->source;
            e.sequence=patch->sequence;
            return m.apply(e,result);
        }
        if (e.status || e.a || e.b || e.source || e.sequence || e.delivery || e.owner || e.selection ||
            !msg.channel || msg.channel>16 || msg.key>127) return Issue::midi;
        if (msg.selection!=m.controls[msg.channel-1].selection) return Issue::stale;
        if (msg.kind==Kind::breath) {
            const auto& a=msg.air;
            if (msg.patch || msg.key) return Issue::midi;
            return m.breath(msg.channel,a.strength,a.inhale,a.frames,a.seed,a.elapsed)?Issue::ok:Issue::source;
        }
        if (msg.kind==Kind::bind) {
            if (!msg.patch) return Issue::source;
            const auto issue=change(m,msg.channel,msg.key,*msg.patch);
            if (issue!=Issue::ok) return issue;
        } else if (msg.kind!=Kind::unbind || msg.patch) return Issue::midi;
        const auto index=(msg.channel-1)*128+msg.key;
        work.keys[index]=msg.patch;
        work.fresh.set(index,msg.patch!=nullptr);
        return Issue::ok;
    }
public:
    bool reset(unsigned hz,Mixer::Overflow policy=Mixer::Overflow::reject,VocalWheel bend={2,true}) noexcept {
        if (!live.mix.reset(hz,policy,bend)) return false;
        live.keys.fill(nullptr);
        live.defaults.fill(nullptr);
        live.fresh.reset();
        return true;
    }
    std::uint64_t selectSinger(unsigned channel) noexcept {
        const auto token=live.mix.selectSinger(channel);
        if (token) live.defaults[channel-1]=nullptr;
        if (token) for (unsigned i=(channel-1)*128;i<channel*128;++i) {
            live.keys[i]=nullptr;
            live.fresh.reset(i);
        }
        return token;
    }
    std::uint64_t selectSinger(unsigned channel,const DefaultVoice& vowel) noexcept {
        if (vowel.rate!=live.mix.rate) return 0;
        const auto token=selectSinger(channel);
        if (token) live.defaults[channel-1]=&vowel;
        return token;
    }
    Result dispatchFrame(const Message* messages,unsigned count) noexcept {
        if (!live.mix.rate) return {Issue::clock};
        if (!messages || !count || count>256) return {Issue::batch};
        work=live;
        auto result=Mixer::route(count,[&](unsigned i)->const Mixer::Event& {return messages[i].event;},
            [&](unsigned i,Result& r){return apply(messages[i],r);});
        if (result.issue==Issue::ok) live=work;
        return result;
    }
    std::uint64_t attack(unsigned ch,unsigned key) const noexcept { return live.mix.attack(ch,key); }
    bool followTempo(std::uint64_t owner,unsigned frames,double ratio) noexcept {
        return live.mix.followTempo(owner,frames,ratio);
    }
    bool setDepth(float depth) noexcept { return live.mix.setDepth(depth); }
    bool render(float* out,unsigned frames) noexcept { return live.mix.render(out,frames); }
};
} // namespace ostf::singing
