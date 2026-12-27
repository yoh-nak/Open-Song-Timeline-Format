// SPDX-License-Identifier: MIT
#pragma once
#include "vocal_player.hpp"

namespace ostf::singing {

// One shared pool of 16 notes. Logical MIDI channels keep independent
// controllers and one breath each, even while all note lanes are occupied.
class VocalPolyphony {
    VocalPlayer notes,controls;
    std::array<unsigned,16> owner{};
    static constexpr unsigned none=16;
    unsigned find(unsigned ch,int key,std::int32_t id) const noexcept {
        unsigned tail=none;
        for (unsigned i=0;i<none;++i) {
            const auto& v=notes.channels[i].voice;
            if (owner[i]!=ch || v.key!=key || v.noteId!=id) continue;
            if (!v.released) return i;
            tail=i;
        }
        return tail;
    }
    unsigned allocate(unsigned ch) const noexcept {
        unsigned free=none,tail=none;
        for (unsigned i=0;i<none;++i) {
            const auto& lane=notes.channels[i];
            if (lane.voice.released && lane.voice.sample.pcm) {
                if (owner[i]==ch) return i;
                if (tail==none) tail=i;
            }
            if (free==none && !lane.voice.sample.pcm && !lane.voice.fade && !lane.spliceLeft &&
                !lane.fricative.sample.pcm && !lane.fricative.fade) free=i;
        }
        return free==none?tail:free;
    }
public:
    bool reset(unsigned hz) noexcept {
        if (!notes.reset(hz)) return false;
        controls.reset(hz);
        owner={};
        lastFirst=residual=0;
        fade=0;
        return true;
    }

    // Dispatch in host order at sample boundaries. A full pool rejects the
    // new attack without taking a sounding key away from another singer.
    struct Displaced {
        unsigned channel=0; // zero when no sounding key was replaced
        int key=-1;
        std::int32_t noteId=-1;
    };
    // Audio thread. Predict ownership for a note-on before reserving
    // companion state. Valid only until the next event or rendered frame.
    bool previewReplacement(const VocalEvent& e,Displaced& displaced) const noexcept {
        displaced={};
        if (e.offset || e.action!=VocalAction::on || !(e.value>0) || !notes.valid(e)) return false;
        const auto existing=find(e.channel,e.key,e.noteId);
        if (existing!=none && !notes.channels[existing].voice.released) return true;
        if (firstFree()==none) {
            const auto& old=notes.channels[0].voice;
            displaced={owner[0],old.key,old.noteId};
        }
        return true;
    }
    bool dispatch(VocalEvent e) noexcept { return route(e,nullptr); }
    // Opt in per event. Even in replacement mode, prefer an existing key,
    // released lane or free lane. A successful takeover reports its owner.
    bool dispatchReplacingFirst(VocalEvent e,Displaced& displaced) noexcept {
        displaced={};
        return route(e,&displaced);
    }
private:
    unsigned firstFree() const noexcept {
        unsigned i=0;
        while (i<none && notes.channels[i].voice.key>=0 && !notes.channels[i].voice.released) ++i;
        return i;
    }
    float lastFirst=0,residual=0;
    unsigned fade=0;
    bool route(VocalEvent e,Displaced* displaced,unsigned spliceFrames=0,unsigned duration=0) noexcept {
        if (e.offset || !notes.valid(e,duration!=0)) return false;
        const auto ch=e.channel;
        auto& control=controls.channels[ch-1];
        if (e.action==VocalAction::on || e.action==VocalAction::off ||
            e.action==VocalAction::noteLevel) {
            auto i=find(ch,e.key,e.noteId);
            if (e.action==VocalAction::on && e.value>0) {
                if (i==none || (displaced && notes.channels[i].voice.released)) {
                    if (displaced) {
                        // Score workers cannot observe how long a sample tail
                        // lasts. Reuse the lowest logically free lane instead.
                        i=firstFree();
                    } else i=allocate(ch);
                    if (i==none) {
                        if (!displaced) return false;
                        i=0;
                        const auto& old=notes.channels[i].voice;
                        if (old.key>=0) *displaced={owner[i],old.key,old.noteId};
                        residual=lastFirst;
                        fade=notes.ramp;
                    }
                    auto& lane=notes.channels[i];
                    if ((displaced && displaced->channel) || owner[i]!=ch || !lane.voice.sample.pcm) {
                        lane=control;
                        lane.air={};
                    }
                    owner[i]=ch;
                }
                if (e.sample.includesAir) control.air.stop(notes.ramp);
            } else if (i==none) return true;
            e.channel=i+1;
            if (duration) return notes.spliceTimedPhone(e,spliceFrames,duration,true);
            if (spliceFrames) return notes.splicePhone(e,spliceFrames,true);
            notes.apply(e);
            return true;
        }
        if (e.action==VocalAction::air) {
            for (unsigned i=0;i<none;++i)
                if (owner[i]==ch && notes.channels[i].voice.sample.includesAir &&
                    notes.channels[i].voice.sample.pcm) return true;
        }
        controls.apply(e);
        if (e.action==VocalAction::air || e.action==VocalAction::airStop) return true;
        for (unsigned i=0;i<none;++i) if (owner[i]==ch) {
            e.channel=i+1;
            notes.apply(e);
            if (e.action==VocalAction::stop) {
                if (!i) { fade=0; lastFirst=residual=0; }
                owner[i]=0;
            }
        }
        return true;
    }
public:
    // Do not allocate a new lane or steal a released note on a late request.
    bool retriggerHeld(VocalEvent e) noexcept {
        const auto ch=e.channel;
        if (!ch || ch>16) return false;
        const auto i=find(ch,e.key,e.noteId);
        if (i==none) return false;
        e.channel=i+1;
        if (!notes.retriggerHeld(e)) return false;
        if (e.sample.includesAir) controls.channels[ch-1].air.stop(notes.ramp);
        return true;
    }
    bool retriggerExpressive(VocalEvent e,const VocalAttackControls& settings) noexcept {
        const auto ch=e.channel;
        if (!ch || ch>16) return false;
        const auto i=find(ch,e.key,e.noteId);
        if (i==none) return false;
        e.channel=i+1;
        if (!notes.retriggerExpressive(e,settings)) return false;
        if (e.sample.includesAir) controls.channels[ch-1].air.stop(notes.ramp);
        return true;
    }
    // Same logical channel/key/instance as dispatch. A continuation never
    // allocates a voice. A new attack follows the non-stealing pool policy.
    bool splicePhone(VocalEvent e,unsigned frames,bool newAttack=false) noexcept {
        return splice(e,frames,0,newAttack);
    }
    bool spliceTimedPhone(VocalEvent e,unsigned frames,unsigned duration,bool newAttack=false) noexcept {
        return duration && splice(e,frames,duration,newAttack);
    }
    bool retimePhone(unsigned ch,int key,unsigned frames,std::int32_t id=-1) noexcept {
        const auto i=find(ch,key,id);
        return ch && i!=none && notes.retimePhone(i+1,key,frames,id);
    }
private:
    bool splice(VocalEvent e,unsigned frames,unsigned duration,bool attack) noexcept {
        if (!notes.validSplice(e,frames,duration!=0) || (duration && !notes.validDuration(e,frames,duration)))
            return false;
        if (attack) return route(e,nullptr,frames,duration);
        const auto ch=e.channel;
        const auto i=find(ch,e.key,e.noteId);
        if (i==none) return false;
        e.channel=i+1;
        const bool ok=duration ? notes.spliceTimedPhone(e,frames,duration) : notes.splicePhone(e,frames);
        if (ok && e.sample.includesAir) controls.channels[ch-1].air.stop(notes.ramp);
        return ok;
    }
public:
    bool articulate(VocalEvent phone,bool keepGlide=true) noexcept {
        const auto ch=phone.channel;
        const auto i=find(ch,phone.key,phone.noteId);
        if (!ch || i==none) return false;
        phone.channel=i+1;
        if (!notes.articulate(phone,keepGlide)) return false;
        if (phone.sample.includesAir) controls.channels[ch-1].air.stop(notes.ramp);
        return true;
    }
    bool articulateStressed(VocalEvent phone,bool keepGlide=true) noexcept {
        const auto ch=phone.channel;
        const auto i=find(ch,phone.key,phone.noteId);
        if (!ch || i==none) return false;
        phone.channel=i+1;
        if (!notes.articulateStressed(phone,keepGlide)) return false;
        if (phone.sample.includesAir) controls.channels[ch-1].air.stop(notes.ramp);
        return true;
    }
    bool setNoteLevelCurve(unsigned ch,int key,std::int32_t id,const VocalLevelCurve& curve,
                           uint32_t elapsed=0) noexcept {
        const auto i=find(ch,key,id);
        return ch && i!=none && notes.setNoteLevelCurve(i+1,key,id,curve,elapsed);
    }
    bool setNoteAccent(unsigned ch,int key,std::int32_t id,const VocalAccent& envelope,
                       uint32_t elapsed,bool scale=false) noexcept {
        const auto i=find(ch,key,id);
        return ch && i!=none && notes.setNoteAccent(i+1,key,id,envelope,elapsed,scale);
    }
    bool articulateLayered(VocalEvent phone,bool carryStress,bool keepGlide=true) noexcept {
        const auto ch=phone.channel;
        const auto i=find(ch,phone.key,phone.noteId);
        if (!ch || i==none) return false;
        phone.channel=i+1;
        if (!notes.articulateLayered(phone,carryStress,keepGlide)) return false;
        if (phone.sample.includesAir) controls.channels[ch-1].air.stop(notes.ramp);
        return true;
    }
    bool closeVowel(unsigned ch,int key,std::int32_t id=-1) noexcept {
        return notes.closeVowel(find(ch,key,id)+1,key,id);
    }
    bool holdFricative(unsigned ch,int key,const VocalFricative& sound,std::int32_t id=-1) noexcept {
        return notes.holdFricative(find(ch,key,id)+1,key,sound,id);
    }
    // Channel monitor follows the most recent still-held attack.
    bool pitch(unsigned ch,double& midi,uint32_t& remaining) const noexcept {
        std::uint64_t newest=0;
        for (unsigned i=0;i<none;++i)
            if (owner[i]==ch && notes.channels[i].attack>newest && notes.pitch(i+1,midi,remaining))
                newest=notes.channels[i].attack;
        return newest!=0;
    }
    bool render(float* out,unsigned frames) noexcept {
        if (!out || !frames) return false;
        for (unsigned j=0;j<frames;++j) {
            // The incoming voice has its own attack. Fade out the final
            // post-expression sample of the old lane, without borrowing
            // its bank, pitch curve, controller or pedal state.
            float first;
            auto sum=notes.renderFrame(&first);
            if (fade) {
                const float tail=residual*float(fade--)/notes.ramp;
                sum+=tail;
                first+=tail;
            }
            lastFirst=first;
            out[j]=std::clamp(sum+controls.renderFrame(),-1.f,1.f);
        }
        return true;
    }
};
} // namespace ostf::singing
