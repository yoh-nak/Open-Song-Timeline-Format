// SPDX-License-Identifier: MIT
#pragma once
#include "vocal_player.hpp"
#include <vector>

namespace ostf::singing {

// A single monophonic lane. All positions except sourceVowel are host frames.
struct VocalSyllable {
    VocalEvent on;
    std::uint64_t sourceVowel, target, off;
};

class VocalPhrase {
    friend class VocalLine;
    friend class FormantTransport;
    friend class FormantEnsemble;
    friend class RecordedEnsemble;
    struct Item {
        std::uint64_t frame;
        VocalEvent event;
    };
    std::vector<Item> items;
    std::vector<VocalEvent> scratch;
    VocalPlayer player;
    unsigned rate=0;
    std::size_t cursor=0;
    std::uint64_t position=0;
    // A verified, already rendered mono phrase. Borrowed from the ensemble.
    VocalSample recorded{};
    std::uint64_t packetFirst=0,packetEnd=0;
    float packetGain=1;

public:
    // Worker only. Keep all underlying PCM alive through the last render or seek.
    // Rejected edits leave the previous plan and transport unchanged.
    bool prepare(unsigned hz,const VocalSyllable* notes,std::size_t count,
                 const VocalBendPoint* bends=nullptr,std::size_t changes=0) {
        return prepareWithPitchOffsets(hz,notes,count,bends,changes,nullptr,0);
    }

    // Worker. Pitch offsets retune held material only. Calculate pickup times
    // from the host curve first: rounding a fractional pickup backwards through
    // a previous note's transposition can otherwise move it by a frame.
    bool prepareWithPitchOffsets(unsigned hz,const VocalSyllable* notes,std::size_t count,
                                 const VocalBendPoint* bends,std::size_t changes,
                                 const VocalBendPoint* shifts,std::size_t shiftCount) {
        return preparePlan(hz,notes,count,bends,changes,shifts,shiftCount,{});
    }

private:
    // Additional items are worker-planned level changes inside held gates.
    bool preparePlan(unsigned hz,const VocalSyllable* notes,std::size_t count,
                     const VocalBendPoint* bends,std::size_t changes,
                     const VocalBendPoint* shifts,std::size_t shiftCount,
                     const std::vector<Item>& levels) {
        if (shiftCount>2048 || (shiftCount && !shifts)) return false;
        for (std::size_t i=0;i<shiftCount;++i)
            if (!std::isfinite(shifts[i].semitones) ||
                (i && shifts[i].frame<shifts[i-1].frame)) return false;
        VocalPlayer fresh;
        if (!fresh.reset(hz) || !notes || !count || count>1024 ||
            changes>2048 || (changes && !bends)) return false;
        std::vector<Item> plan;
        const auto channel=notes[0].on.channel;
        for (std::size_t i=0;i<count;++i) {
            const auto& note=notes[i];
            auto on=note.on;
            std::uint64_t attack;
            if (on.channel!=channel || on.noteId<0 || !on.sample.blend ||
                note.target>=note.off || (i && note.target<notes[i-1].off) ||
                !fresh.planBentAttack(attack,on,note.sourceVowel,note.target,0,bends,changes))
                return false;
            for (std::size_t j=0;j<i;++j)
                if (notes[j].on.noteId==on.noteId) return false;
            on.join=false;
            on.offset=0;
            if (i) {
                const auto& prev=notes[i-1];
                if (attack<=prev.target) return false;
                // When the consonant takes over, omit the predecessor's release.
                on.join=attack<=prev.off;
                if (on.join) plan.pop_back();
            }
            plan.push_back({attack,on});
            plan.push_back({note.off,{0,channel,VocalAction::off,on.key,0,{},0,on.noteId}});
        }
        const auto first=plan.front().frame;
        if (plan.back().frame-first>60ULL*hz) return false;
        // Collapse earlier bend history to its last value at the first attack.
        float initial=0,bend=0,shift=0;
        std::size_t i=0,j=0,points=0;
        while (i<changes || j<shiftCount) {
            const auto frame=std::min(i<changes ? bends[i].frame : UINT64_MAX,
                                      j<shiftCount ? shifts[j].frame : UINT64_MAX);
            while (i<changes && bends[i].frame==frame) bend=bends[i++].semitones;
            while (j<shiftCount && shifts[j].frame==frame) shift=shifts[j++].semitones;
            if (++points>2048 || std::abs(bend+shift)>24) return false;
            if (frame<=first) initial=bend+shift;
            else plan.push_back({frame,{0,channel,VocalAction::bend,0,bend+shift}});
        }
        if (initial!=0) plan.push_back({first,{0,channel,VocalAction::bend,0,initial}});
        if (plan.size()+levels.size()>4096) return false;
        plan.insert(plan.end(),levels.begin(),levels.end());
        std::stable_sort(plan.begin(),plan.end(),[](const Item& a,const Item& b){
            return a.frame<b.frame;
        });
        scratch.resize(plan.size());
        items.swap(plan);
        recorded={};
        player=fresh;
        rate=hz;
        cursor=0;
        position=first;
        return true;
    }

public:
    std::uint64_t frame() const noexcept { return position; }

    // Sequential blocks. All event storage was reserved by prepare().
    bool render(float* out,unsigned n) noexcept {
        if (!rate || !out || !n || position>UINT64_MAX-n) return false;
        if (recorded.pcm) {
            // Use an absolute index, not a running fractional phase. At 48 kHz
            // unity gain reproduces each signed sample with no second envelope.
            for (unsigned i=0;i<n;++i) {
                const auto f=position+i;
                out[i]=f<packetFirst || f>=packetEnd ? 0.f :
                    packetGain*recorded.at(double(f-packetFirst)*48000./rate);
            }
            position+=n;
            return true;
        }
        auto end=cursor;
        while (end<items.size() && items[end].frame<position+n) {
            auto& e=scratch[end-cursor];
            e=items[end].event;
            e.offset=unsigned(items[end].frame-position);
            ++end;
        }
        if (!player.process(out,n,scratch.data(),end-cursor)) return false;
        position+=n;
        cursor=end;
        return true;
    }

    // Worker only. Exact bounded replay also restores pending blends and releases.
    bool seek(std::uint64_t target) noexcept {
        if (recorded.pcm) {
            if (target>packetFirst && target-packetFirst>60ULL*rate) return false;
            position=target;
            return true;
        }
        if (!rate || items.empty()) return false;
        const auto first=items.front().frame;
        if (target>first && target-first>60ULL*rate) return false;
        player.reset(rate);
        cursor=0;
        position=std::min(first,target);
        std::array<float,1024> discard{};
        while (position<target)
            if (!render(discard.data(),unsigned(std::min<std::uint64_t>(discard.size(),target-position))))
                return false;
        return true;
    }
};

// One independent host stem per entry, in caller order. MIDI channels and
// note IDs are local to each entry. Keep the verified PCM packets alive.
struct VocalPart {
    const VocalSyllable* notes;
    std::size_t count;
    const VocalBendPoint* bends=nullptr;
    std::size_t changes=0;
};

class VocalEnsemble {
    friend class FormantTransport;
    friend class RecordedEnsemble;
    std::vector<VocalPhrase> parts;
    friend class FormantEnsemble;
    // Both callers validate each lane and retain its backing audio.
    bool adopt(unsigned hz,std::vector<VocalPhrase>& next,std::uint64_t last) {
        auto first=next.front().frame();
        for (const auto& lane:next) first=std::min(first,lane.frame());
        if (last<first || last-first>60ULL*hz) return false;
        for (auto& lane:next) if (!lane.seek(first)) return false;
        parts.swap(next);
        return true;
    }
public:
    // Worker only. Start all lanes at the earliest pickup, including any
    // leading silence needed by a later singer.
    bool prepare(unsigned hz,const VocalPart* input,std::size_t count) {
        if (!input || !count || count>16) return false;
        std::vector<VocalPhrase> next(count);
        std::uint64_t last=0;
        for (std::size_t i=0;i<count;++i) {
            const auto& part=input[i];
            if (!next[i].prepare(hz,part.notes,part.count,part.bends,part.changes)) return false;
            last=std::max(last,part.notes[part.count-1].off);
        }
        return adopt(hz,next,last);
    }

    std::uint64_t frame() const noexcept { return parts.empty() ? 0 : parts.front().frame(); }
    std::size_t stems() const noexcept { return parts.size(); }

    // Worker only. Replace the entire transport only after all lanes seek.
    bool seek(std::uint64_t target) {
        if (parts.empty()) return false;
        auto next=parts;
        for (auto& lane:next) if (!lane.seek(target)) return false;
        parts.swap(next);
        return true;
    }

    // Contiguous planar mono floats. Capacity and stride are in samples.
    bool render(float* dst,std::size_t capacity,std::size_t stride,unsigned n) noexcept {
        if (!dst || parts.empty() || !n || stride<n || capacity<n ||
            parts.size()-1>(capacity-n)/stride || frame()>UINT64_MAX-n) return false;
        for (std::size_t i=0;i<parts.size();++i)
            if (!parts[i].render(dst+i*stride,n)) return false;
        return true;
    }
};
} // namespace ostf::singing
