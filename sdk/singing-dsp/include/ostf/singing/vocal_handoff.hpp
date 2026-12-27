// SPDX-License-Identifier: MIT
#pragma once
#include "vocal_player.hpp"
#include <atomic>
#include <vector>

namespace ostf::singing {
// One playback instance. One worker publishes, one audio thread polls.
// Host verifies score, singer and voice identity before publishing.
// Keep the initial packet and this object alive until player reset and worker join.
class VocalHandoff {
    template<std::size_t> friend class VocalSchedule;
    enum class State { free, ready, held };
    static_assert(std::atomic<State>::is_always_lock_free);
    struct Slot {
        std::atomic<State> state{State::free};
        std::vector<unsigned char> bytes;
        VocalSample sample{};
        std::uint64_t attack=0, revision=0;
    };
    std::array<Slot,3> slots{};
    const unsigned channel;
    const std::int32_t noteId;
    const VocalSample initial;
    // With an owner, poll opens a fresh revision namespace on each attack.
    const VocalPlayer* const owner=nullptr;
    static_assert(std::atomic<std::uint64_t>::is_always_lock_free);
    std::atomic<std::uint64_t> active{0};
    std::uint64_t publishedAttack=0, published=0; // worker only
    VocalSample current;       // audio only
    std::uint64_t requested=0, accepted=0;

public:
    VocalHandoff(unsigned ch,std::int32_t id,VocalSample playing) noexcept
        :channel(ch),noteId(id),initial(playing),current(playing) {}

    VocalHandoff(const VocalPlayer& player,unsigned ch,std::int32_t id,VocalSample playing) noexcept
        :channel(ch),noteId(id),initial(playing),owner(&player),current{} {}

    enum class Publish { ready, stale, invalid, full };
    enum class Poll { idle, waiting, switched, ended, stale };

    // Copy on the worker only. Full does not consume the revision.
    Publish publish(std::uint64_t revision,const std::vector<unsigned char>& packet) {
        if (owner) return Publish::invalid;
        return publishFor(0,revision,packet);
    }

    // Capture attack on audio after poll and carry it with the worker request.
    Publish publishFor(std::uint64_t attack,std::uint64_t revision,
                       const std::vector<unsigned char>& packet) {
        if (owner && (!attack || attack!=active.load(std::memory_order_acquire)))
            return Publish::stale;
        if (!owner && attack) return Publish::invalid;
        if (!revision || (attack==publishedAttack && revision<=published))
            return Publish::stale;
        const auto sample=VocalSample::prepare(packet.data(),packet.size(),initial.root,
                                                initial.includesAir);
        if (!initial.pcm || initial.blend || !initial.validLoop() || !sample.pcm ||
            channel<1 || channel>16 || noteId<0 ||
            sample.frames!=initial.frames || sample.origin!=initial.origin)
            return Publish::invalid;
        for (auto& slot:slots) {
            if (slot.state.load(std::memory_order_acquire)!=State::free) continue;
            slot.bytes=packet;
            slot.sample=sample;
            slot.sample.pcm=slot.bytes.data()+24;
            slot.sample.rootOffset=initial.rootOffset;
            // A seek can occur during the copy or just after this check.
            // The consumer independently checks the slot token before use.
            if (owner && attack!=active.load(std::memory_order_acquire))
                return Publish::stale;
            slot.attack=publishedAttack=attack;
            slot.revision=published=revision;
            slot.state.store(State::ready,std::memory_order_release);
            return Publish::ready;
        }
        return Publish::full;
    }

private:
    // Poll::switched here means prepared. No playback change until commit().
    Poll stage(VocalPlayer& player,std::uint64_t wanted,Slot*& candidate) noexcept {
        if (owner && owner!=&player) return Poll::stale;
        const auto attack=owner ? player.attackGeneration(channel,noteId) : 0;
        if (owner && attack!=active.load(std::memory_order_relaxed)) {
            current=attack ? initial : VocalSample{};
            requested=accepted=0;
            active.store(attack,std::memory_order_release);
        }
        if (wanted<requested) return Poll::stale;
        requested=wanted;
        if (!player.referencesPacket(current.pcm)) current={};

        for (auto& slot:slots) {
            const auto state=slot.state.load(std::memory_order_acquire);
            if (state==State::free) continue;
            if (state==State::held) {
                if (!player.referencesPacket(slot.sample.pcm))
                    slot.state.store(State::free,std::memory_order_release);
            } else if (!current.pcm || slot.attack!=attack || slot.revision<wanted) {
                slot.state.store(State::free,std::memory_order_release);
            } else if (slot.revision==wanted) {
                candidate=&slot;
            }
        }
        if (!current.pcm) return Poll::ended;
        if (wanted==accepted) return Poll::idle;
        if (!candidate || !player.canReplace(channel,noteId,current,candidate->sample))
            return Poll::waiting;
        return Poll::switched;
    }
    void commit(VocalPlayer& player,Slot* candidate) noexcept {
        player.beginReplacement(channel,candidate->sample);
        current=candidate->sample;
        accepted=requested;
        candidate->state.store(State::held,std::memory_order_release);
    }

public:
    // Audio thread only, between process calls. Do not share slots with events.
    Poll poll(VocalPlayer& player,std::uint64_t wanted) noexcept {
        Slot* slot=nullptr;
        const auto result=stage(player,wanted,slot);
        if (result==Poll::switched) commit(player,slot);
        return result;
    }

    // One shared revision per group. Use this instead of individual poll calls.
    // No locks, allocations or player copies. All channels must be distinct.
    template<std::size_t N>
    static Poll pollGroup(VocalPlayer& player,const std::array<VocalHandoff*,N>& voices,
                          std::uint64_t wanted) noexcept {
        std::array<bool,N> all{};
        all.fill(true);
        return pollGroup(player,voices,wanted,all);
    }

    // Host specifies score participation at this block, in voices array order.
    // A missing render never implies a rest. Independent air is not replaced.
    template<std::size_t N>
    static Poll pollGroup(VocalPlayer& player,const std::array<VocalHandoff*,N>& voices,
                          std::uint64_t wanted,const std::array<bool,N>& required) noexcept {
        static_assert(N>=2 && N<=16);
        unsigned mask=0;
        std::size_t count=0;
        bool releasing=false;
        for (std::size_t i=0;i<N;++i) {
            const auto* v=voices[i];
            if (!v || v->owner!=&player || !v->channel || v->channel>16 || v->noteId<0)
                return Poll::stale;
            const unsigned bit=1u<<(v->channel-1);
            if (mask&bit) return Poll::stale;
            mask|=bit;
            if (!required[i]) {
                const auto& c=player.channels[v->channel-1];
                if (c.voice.sample.pcm || c.outgoing.sample.pcm) return Poll::stale;
                releasing|=c.voice.fade!=0;
                continue;
            }
            ++count;
            if (v->active.load(std::memory_order_relaxed)==
                player.attackGeneration(v->channel,v->noteId) && wanted<v->requested)
                return Poll::stale;
        }
        std::array<Slot*,N> slots{};
        std::size_t idle=0;
        bool waiting=false, ended=false;
        for (std::size_t i=0;i<N;++i) {
            // Visit every member even if one is late: publish attack tokens
            // and recycle unreferenced slots on all channels after a seek.
            // Retire old generation tokens and held slots even during rests.
            auto* v=voices[i];
            const auto result=v->stage(player,required[i] ? wanted : v->requested,slots[i]);
            if (!required[i]) continue;
            if (result==Poll::stale) return result;
            idle+=result==Poll::idle;
            waiting|=result==Poll::waiting;
            ended|=result==Poll::ended;
        }
        if (!count || ended) return Poll::ended;
        if (idle) return idle==count ? Poll::idle : Poll::stale;
        if (releasing) return Poll::waiting;
        if (waiting) return Poll::waiting;
        // The audio thread owns playback and ready slots cannot be overwritten.
        for (std::size_t i=0;i<N;++i)
            if (required[i]) voices[i]->commit(player,slots[i]);
        return Poll::switched;
    }
};
} // namespace ostf::singing
