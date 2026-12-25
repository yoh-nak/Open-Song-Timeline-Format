// SPDX-License-Identifier: MIT
#pragma once
#include "group_fade.hpp"
#include <atomic>
#include <optional>
#include <array>

namespace ostf_example {
// Control may poll after scheduling. Publication alone never proves adoption.
enum class SequenceStatus {
    unscheduled, pending, deciding, cancelled, late, dependency_skipped, start_failed, accepted
};

// Fixed slots. Configure before starting, publish once per slot from one
// control producer, retain every accepted group for backward transport seeks.
template<size_t N>
class VoiceSequence {
    using Fade=VoiceFade<N>;
    static_assert(std::atomic<bool>::is_always_lock_free);
    using Decision=SequenceStatus;
    static_assert(std::atomic<Decision>::is_always_lock_free);
    struct Slot {
        int64_t start=0;
        uint32_t length=0;
        bool replacement=false;
        Group pair;
        // Entries borrow players from this slot, cancelled predecessors
        // or a rolled-back attempt. Null entries inherit from source.
        std::array<PreparedVoice*,N> staged{};
        std::optional<size_t> source; // absent means initial
        typename Fade::Pair target{}; // consumer only, entries borrow immutable players
        std::atomic<bool> ready{false};
        std::atomic<Decision> decision{Decision::pending};
        bool cancelled() const noexcept { return decision.load()==Decision::cancelled; }
        bool available() const noexcept { return ready.load() && !cancelled(); }
        bool writable() const noexcept { return !ready.load() && !cancelled(); }
        bool finish() noexcept {
            ready.store(true,std::memory_order_release);
            return !cancelled();
        }
        bool decided=false, acquired=false, accepted=false;
        unsigned failed_voice=0; // published by start_failed, immutable thereafter
        bool movable_retry=false; // control only, one outstanding owner
        bool retry_claimed=false; // single control producer only
    };
    const Group& initial;
    std::array<Slot,8> slots;
    size_t count=0;
    static bool complete(const typename Fade::Pair& group) noexcept {
        return std::all_of(group.begin(),group.end(),[](auto voice){return voice!=nullptr;});
    }
    bool enabled(size_t index) const noexcept {
        return !slots[index].replacement || slots[index-1].cancelled();
    }
    bool writable(size_t index) const noexcept {
        return enabled(index) && slots[index].writable() &&
               (!slots[index].replacement || slots[index].decision.load()==Decision::pending);
    }
    template<class Create>
    bool prepare_owned(Slot& s,const std::vector<Bytes>& packets,Create& create) {
        for (size_t v=0;v<N;++v)
            if (!initial[v] || packets[v].size()<26 ||
                std::memcmp(initial[v]->extent,packets[v].data()+8,16)) return false;
        if (!replace_group(s.pair,packets,create,initial[0]->host_rate,true)) return false;
        for (size_t i=0;i<N;++i) s.staged[i]=s.pair[i].get();
        return true;
    }
    bool replaceable(size_t index) const noexcept {
        return index<count && index+1<count && enabled(index) && slots[index].available() &&
               slots[index].decision.load()==Decision::pending &&
               slots[index+1].replacement && slots[index+1].writable();
    }
    template<class Create>
    bool stage_voice(Slot& s,unsigned voice,const Bytes& packet,Create& create) {
        if (voice>=N || initial.size()!=N || !initial[voice] || packet.size()<26 ||
            std::memcmp(initial[voice]->extent,packet.data()+8,16)) return false;
        auto player=std::make_unique<PreparedVoice>(nullptr);
        player->plugin=create();
        if (!player->prepare(packet,initial[voice]->host_rate,true)) return false;
        s.pair.push_back(std::move(player));
        s.staged[voice]=s.pair.back().get();
        return true;
    }
    static void stop_staged(Slot& s) noexcept {
        for (auto v:s.staged) if (v && v->started) {
            v->plugin->stop_processing(v->plugin);
            v->started=false;
        }
    }
    Decision activate(Slot& s) noexcept {
        auto target=s.source ? slots[*s.source].target : Fade::view(initial);
        if (!complete(target)) return Decision::dependency_skipped;
        for (size_t i=0;i<N;++i) if (auto v=s.staged[i]) {
            if (!v->start()) {
                s.failed_voice=unsigned(i);
                stop_staged(s);
                return Decision::start_failed;
            }
            target[i]=v;
        }
        s.target=target;
        return Decision::accepted;
    }
    bool stopped=false;
    float output[N][512]{};

public:
    explicit VoiceSequence(const Group& playing):initial(playing) {}

    // Control, before either thread uses publish/render. All cuts use the
    // source grid. Adjacent fades are legal but overlaps are ambiguous.
    bool schedule(int64_t start,uint32_t length) noexcept {
        if (count==slots.size() || length<2 || start<0 ||
            start>int64_t(INT32_MAX)*48000-length ||
            (count && start<slots[count-1].start+slots[count-1].length)) return false;
        slots[count].start=start;
        slots[count++].length=length;
        return true;
    }

    // Reserve a distinct index immediately after its original, before playback.
    // Reuse of the original index can never follow a replacement implicitly.
    bool reserve_replacement() noexcept {
        if (!count || count==slots.size()) return false;
        auto& next=slots[count];
        next.start=slots[count-1].start;
        next.length=slots[count-1].length;
        next.replacement=true;
        ++count;
        return true;
    }

    // A slot is never recycled. Its dependents keep their explicit source
    // and will be skipped if it did not produce an accepted group.
    bool cancel(size_t index) noexcept {
        if (index>=count || !enabled(index)) return false;
        auto expected=Decision::pending;
        return slots[index].decision.compare_exchange_strong(expected,Decision::cancelled);
    }

    // Producer: verify snapshot generation and voice order in the host.
    template<class Create>
    bool publish(size_t index,const std::vector<Bytes>& packets,Create create) {
        if (index>=count || initial.size()!=N || packets.size()!=N) return false;
        auto& s=slots[index];
        if (!writable(index)) return false;
        if (!prepare_owned(s,packets,create)) return false;
        return s.finish();
    }

    // Single producer. Stage the entire next group while it is disabled.
    // The same CAS both retires the old slot and enables the prepared one.
    // If the consumer won, retain the disabled group until teardown.
    template<class Create>
    bool replace_pending(size_t index,const std::vector<Bytes>& packets,Create create) {
        if (!replaceable(index) || initial.size()!=N || packets.size()!=N) return false;
        auto& next=slots[index+1];
        if (!prepare_owned(next,packets,create)) return false;
        next.finish();
        return cancel(index);
    }

    // Preserve the pending take's dependency and all unchanged players.
    // Never borrow the consumer's target or mutate the original slot.
    template<class Create>
    bool replace_pending_voice(size_t index,unsigned voice,const Bytes& packet,Create create) {
        if (!replaceable(index)) return false;
        auto& old=slots[index];
        auto& next=slots[index+1];
        if (old.source && slots[*old.source].cancelled()) return false;
        if (!stage_voice(next,voice,packet,create)) return false;
        next.source=old.source;
        for (size_t i=0;i<N;++i) if (i!=voice) next.staged[i]=old.staged[i];
        next.finish();
        return cancel(index);
    }

    std::optional<unsigned> failed_voice(size_t index) const noexcept {
        if (status(index)!=Decision::start_failed) return std::nullopt;
        return slots[index].failed_voice;
    }

    // One explicit retry per failed attempt. Only this stateless player can
    // reuse stopped instances here. A retry never changes the earlier cut.
    template<class Create>
    bool retry_failed_voice(size_t failed,size_t later,unsigned voice,
                            const Bytes& packet,Create create) {
        if (later>=count || failed>=later || failed_voice(failed)!=voice ||
            slots[failed].retry_claimed || slots[later].replacement ||
            status(later)!=Decision::pending || !writable(later)) return false;
        auto& old=slots[failed];
        auto& next=slots[later];
        if (!stage_voice(next,voice,packet,create)) return false;
        next.source=old.source;
        for (size_t i=0;i<N;++i) if (i!=voice) next.staged[i]=old.staged[i];
        old.retry_claimed=true;
        next.movable_retry=true;
        return next.finish();
    }

    // Control only. A late or cancelled retry has never started. Forward its
    // prepared players once, without changing the outcome of the old slot.
    bool reschedule_retry(size_t missed,size_t later) noexcept {
        if (later>=count || missed>=later || slots[later].replacement ||
            status(later)!=Decision::pending || !writable(later)) return false;
        auto& old=slots[missed];
        const auto outcome=status(missed);
        if (!old.movable_retry || (outcome!=Decision::late && outcome!=Decision::cancelled))
            return false;
        // A same-cut successor may already have borrowed these players.
        if (slots[missed+1].replacement) return false;
        auto& next=slots[later];
        next.source=old.source;
        next.staged=old.staged;
        old.movable_retry=false;
        next.movable_retry=true;
        return next.finish();
    }

    // Publish exactly one replacement against an explicit earlier group.
    // No base means the initial group. Never guess a base from playback order.
    template<class Create>
    bool publish_voice(size_t index,unsigned voice,const Bytes& packet,Create create,
                       std::optional<size_t> base=std::nullopt) {
        if (index>=count || !writable(index) ||
            (base && (*base>=index || !enabled(*base) || !slots[*base].available()))) return false;
        auto& s=slots[index];
        if (!stage_voice(s,voice,packet,create)) return false;
        s.source=base;
        return s.finish();
    }

    // Producer: explicitly recall the same immutable take in this run.
    // A matching singer name alone cannot establish identical pronunciation,
    // pitch, score edits or dependencies. No PCM or instance is copied.
    bool return_to_initial(size_t index) noexcept {
        if (index>=count || !writable(index)) return false;
        auto& s=slots[index];
        return s.finish();
    }
    bool reuse(size_t index,size_t earlier) noexcept {
        if (index>=count || earlier>=index || !writable(index) ||
            !enabled(earlier) || !slots[earlier].available()) return false;
        auto& s=slots[index];
        s.source=earlier;
        return s.finish();
    }

    // Consumer. Each decision is final on the first block needing new audio.
    // Split at the first host sample with nonzero incoming gain, so a single
    // callback can include several changes, even at a fractional rate ratio.
    bool render(int64_t first,uint32_t frames) noexcept {
        PlaybackReport ignored;
        return render_checked(first,frames,ignored);
    }
    bool render_checked(int64_t first,uint32_t frames,PlaybackReport& report) noexcept {
        report=PlaybackReport::invalid(first,frames,initial.empty() || !initial[0] ? 0 : initial[0]->host_rate);
        if (stopped || initial.size()!=N || !initial[0] ||
            !frames || frames>512 || first<0) return Fade::silence(output);
        const auto hz=initial[0]->host_rate;
        if ((hz!=44100 && hz!=48000 && hz!=96000) ||
            first>int64_t(INT32_MAX)*hz-frames) return Fade::silence(output);
        for (const auto& voice:initial) if (!voice || voice->host_rate!=hz) return Fade::silence(output);
        const auto end=first+frames;
        auto from=Fade::view(initial), to=from;
        int64_t pos=first, start=0;
        uint32_t length=2;
        auto emit=[&](int64_t until) {
            if (until<=pos) return true;
            float samples[N][512];
            if (!Fade::blend_checked(from,to,start,length,pos,uint32_t(until-pos),samples,report))
                return Fade::silence(output);
            for (size_t v=0;v<N;++v)
                std::copy_n(samples[v],until-pos,output[v]+(pos-first));
            pos=until;
            return true;
        };
        // A failed slice silences the block. Still decide every due slot now,
        // or a late publication could change playback on recovery or rewind.
        bool audio_ok=true;
        for (size_t k=0;k<count;++k) {
            auto& s=slots[k];
            const auto boundary=int64_t(uint64_t(s.start)*hz/48000)+1;
            if (boundary>=end) break;
            if (!s.decided) {
                s.decided=true;
                auto expected=Decision::pending;
                if (!s.decision.compare_exchange_strong(expected,Decision::deciding)) continue;
                if (!enabled(k)) {
                    s.decision.store(Decision::dependency_skipped,std::memory_order_release);
                    continue;
                }
                s.acquired=s.ready.load(std::memory_order_acquire);
                const auto reason=s.acquired ? activate(s) : Decision::late;
                s.accepted=reason==Decision::accepted;
                s.decision.store(reason,std::memory_order_release);
            }
            if (!s.accepted || !audio_ok) continue;
            if (!emit(boundary)) {
                audio_ok=false;
                continue;
            }
            from=to;
            to=s.target;
            start=s.start;
            length=s.length;
        }
        return audio_ok && emit(end);
    }
    const float* channel(unsigned v) const noexcept { return v<N ? output[v] : nullptr; }
    SequenceStatus status(size_t index) const noexcept {
        return index<count ? slots[index].decision.load(std::memory_order_acquire) : Decision::unscheduled;
    }
    bool accepted(size_t index) const noexcept { return status(index)==Decision::accepted; }
    // Consumer after the final callback. Join both threads before destruction.
    void stop() noexcept {
        stopped=true;
        for (auto& s:slots) if (s.accepted) stop_staged(s);
    }
};
using GroupSequence=VoiceSequence<2>;
using TrioSequence=VoiceSequence<3>;
} // namespace ostf_example
