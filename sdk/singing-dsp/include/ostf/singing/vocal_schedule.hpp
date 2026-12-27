// SPDX-License-Identifier: MIT
#pragma once
#include "vocal_handoff.hpp"

namespace ostf::singing {

// Explicit gate in absolute host frames. Include the consonant pickup in first.
// Each cue borrows a distinct player-bound handoff and its initial one-shot.
struct VocalCue {
    std::uint64_t first, end;
    VocalHandoff* transfer;
    float gain=1.f;
};

template<std::size_t N>
class VocalSchedule {
    template<std::size_t> friend class VocalTransport;
    static_assert(N>=2 && N<=16);
    using Lanes=std::array<std::vector<VocalCue>,N>;
    Lanes lanes;
    VocalPlayer* player=nullptr;
    unsigned rate=0;
    std::uint64_t position=0;
    std::array<std::size_t,N> index{};
    std::array<bool,N> playing{};
    std::array<VocalHandoff*,N> group{};
    VocalHandoff::Poll last=VocalHandoff::Poll::ended;

public:
    VocalSchedule()=default;
    VocalSchedule(const VocalSchedule&)=delete;
    VocalSchedule& operator=(const VocalSchedule&)=delete;

    // Worker only, with exclusive use of the player. A rejected plan makes no edits.
    bool prepare(VocalPlayer& target,unsigned hz,const Lanes& plan) {
        VocalPlayer check;
        if (player || !check.reset(hz)) return false;
        unsigned mask=0;
        std::size_t total=0;
        for (const auto& lane:plan) {
            if (lane.empty() || lane.size()>1024-total) return false;
            total+=lane.size();
            std::uint64_t end=0;
            unsigned channel=0;
            for (const auto& cue:lane) {
                auto* v=cue.transfer;
                if (!v || v->owner!=&target || !v->channel || v->channel>16 ||
                    v->noteId<0 || (channel && channel!=v->channel) ||
                    cue.first<end || cue.end<=cue.first) return false;
                for (const auto& prior:lane) {
                    if (&prior==&cue) break;
                    if (prior.transfer==v) return false;
                }
                channel=v->channel;
                end=cue.end;
                VocalEvent on{0,channel,VocalAction::on,v->initial.root,cue.gain,v->initial};
                if (!check.seekPacket(on,cue.end-cue.first-1)) return false;
            }
            const unsigned bit=1u<<(channel-1);
            if (mask&bit) return false;
            mask|=bit;
        }
        lanes=plan;
        rate=hz;
        player=&target;
        return seek(0);
    }

    // Restore the original one-shots at a discontinuity. New edits require
    // fresh attack tokens. This does not reconstruct an earlier release tail.
    bool seek(std::uint64_t frame) noexcept {
        if (!player || !player->reset(rate)) return false;
        for (std::size_t i=0;i<N;++i) {
            if (group[i]) group[i]->poll(*player,0);
            const auto& lane=lanes[i];
            const auto it=std::lower_bound(lane.begin(),lane.end(),frame,
                [](const VocalCue& cue,std::uint64_t t){return cue.end<=t;});
            index[i]=std::size_t(it-lane.begin());
            group[i]=(it==lane.end() ? lane.back() : *it).transfer;
            playing[i]=false;
        }
        position=frame;
        last=VocalHandoff::Poll::ended;
        return true;
    }

    std::uint64_t frame() const noexcept { return position; }
    VocalHandoff::Poll status() const noexcept { return last; }

    // Audio thread. Split at each gate, including boundaries within the block.
    // One shared revision for all participating lanes, zero for original PCM.
    bool render(float* out,unsigned frames,std::uint64_t revision) noexcept {
        return renderBlock(out,frames,revision,true);
    }

private:
    bool renderBlock(float* out,unsigned frames,std::uint64_t revision,bool poll) noexcept {
        if (!player || !out || !frames || position>UINT64_MAX-frames) return false;
        const auto limit=position+frames;
        while (position<limit) {
            auto next=limit;
            std::array<VocalEvent,2*N> events{};
            std::size_t count=0;
            for (std::size_t i=0;i<N;++i) {
                const auto& lane=lanes[i];
                auto& cursor=index[i];
                if (playing[i] && position==lane[cursor].end) {
                    auto* v=group[i];
                    // Retire even if the same channel and ID restart at this frame.
                    v->active.store(0,std::memory_order_release);
                    v->current={};
                    v->requested=v->accepted=0;
                    events[count++]={0,v->channel,VocalAction::off,v->initial.root,
                                     0,{},0,v->noteId};
                    playing[i]=false;
                    ++cursor;
                }
                if (cursor==lane.size()) continue;
                const auto& cue=lane[cursor];
                if (position<cue.first) {
                    next=std::min(next,cue.first);
                    continue;
                }
                if (!playing[i]) {
                    auto* v=cue.transfer;
                    VocalEvent on{0,v->channel,VocalAction::on,v->initial.root,cue.gain,v->initial};
                    on.noteId=v->noteId;
                    if (!player->seekPacket(on,position-cue.first)) return false;
                    events[count++]=on;
                    group[i]=v;
                    playing[i]=true;
                }
                next=std::min(next,cue.end);
            }
            if (count) {
                if (!player->process(out,1,events.data(),count)) return false;
                ++out;
                ++position;
            }
            if (poll) last=VocalHandoff::pollGroup(*player,group,revision,playing);
            const auto n=unsigned(next-position);
            if (n && !player->process(out,n,nullptr,0)) return false;
            position=next;
            out+=n;
        }
        return true;
    }
};

// Audio thread only. Both immutable plans and their distinct players are
// prepared off-thread and pinned by the host until the transition finishes.
template<std::size_t N>
class VocalTransport {
    VocalSchedule<N>* current;
    VocalSchedule<N>* previous=nullptr;
    VocalSchedule<N>* pending=nullptr;
    std::uint64_t pendingGeneration=0, cut=0, destination=0;
    std::uint64_t cancelled=0;
    std::uint64_t generation;
    unsigned offset=0, length=0;
    std::array<float,1440> scratch{};
public:
    VocalTransport(VocalSchedule<N>& initial,std::uint64_t revision) noexcept
        :current(&initial),generation(revision) {}
    VocalTransport(const VocalTransport&)=delete;
    VocalTransport& operator=(const VocalTransport&)=delete;

    bool transitioning() const noexcept { return previous!=nullptr; }
    std::uint64_t frame() const noexcept { return current->frame(); }

    // Queue a worker-computed absolute frame pair before the block containing
    // the cut. The host pins next and must not advance it while queued.
    bool queue(VocalSchedule<N>& next,std::uint64_t prepared,std::uint64_t wanted,
               unsigned hz,std::uint64_t oldFrame,std::uint64_t newFrame) noexcept {
        if (pending || previous || !current->player || !next.player ||
            prepared!=wanted || prepared<=generation || prepared<=cancelled ||
            hz!=current->rate || hz!=next.rate || next.player==current->player ||
            oldFrame<frame() || oldFrame>UINT64_MAX-1440 || newFrame>UINT64_MAX-1440)
            return false;
        pending=&next;
        pendingGeneration=prepared;
        cut=oldFrame;
        destination=newFrame;
        return true;
    }
    bool cancel(std::uint64_t revision) noexcept {
        if (!pending || pendingGeneration!=revision) return false;
        cancelled=revision;
        pending=nullptr;
        return true;
    }

    // Seek in the active plan clock, cancelling any pending plan or old fade.
    bool seek(std::uint64_t target) noexcept {
        if (!current->seek(target)) return false;
        if (pending) cancel(pendingGeneration);
        if (previous) {
            previous->seek(previous->frame());
            previous=nullptr;
        }
        return true;
    }

    // The host maps the same musical tick through the old and new tempo maps.
    // Reject a late worker result before touching either transport.
    bool replace(VocalSchedule<N>& next,std::uint64_t prepared,std::uint64_t wanted,
                 std::uint64_t oldFrame,std::uint64_t newFrame) noexcept {
        if (pending || previous || !current->player || !next.player || prepared!=wanted ||
            prepared<=cancelled ||
            prepared<=generation || oldFrame!=frame() || next.rate!=current->rate ||
            next.player==current->player) return false;
        const unsigned fade=(15*current->rate+500)/1000;
        if (oldFrame>UINT64_MAX-fade || newFrame>UINT64_MAX-fade || !next.seek(newFrame))
            return false;
        previous=current;
        current=&next;
        generation=prepared;
        offset=0;
        length=fade;
        return true;
    }

    bool render(float* out,unsigned n,std::uint64_t edit=0) noexcept {
        if (!out || !n || frame()>UINT64_MAX-n) return false;
        if (pending && frame()>cut) return false;
        if (pending && frame()+n>=cut) {
            const auto prefix=unsigned(cut-frame());
            if (destination>UINT64_MAX-(n-prefix)) return false;
            if (prefix && !current->render(out,prefix,edit)) return false;
            auto* incoming=pending;
            pending=nullptr;
            if (!replace(*incoming,pendingGeneration,pendingGeneration,cut,destination))
                return false;
            if (prefix==n) return true;
            out+=prefix;
            n-=prefix;
            edit=0; // Packet revisions are local to the outgoing schedule.
        }
        if (!previous) return current->render(out,n,edit);
        const auto count=std::min(n,length-offset);
        // Freeze outgoing packet updates. The new plan owns all future edits.
        if (!previous->renderBlock(scratch.data(),count,0,false) ||
            !current->render(out,n,edit)) return false;
        for (unsigned i=0;i<count;++i) {
            const double t=double(offset+i)/(length-1);
            out[i]=float(scratch[i]+(double(out[i])-scratch[i])*t*t*(3-2*t));
        }
        offset+=count;
        if (offset==length) {
            previous->seek(previous->frame());
            previous=nullptr;
        }
        return true;
    }
};
} // namespace ostf::singing
