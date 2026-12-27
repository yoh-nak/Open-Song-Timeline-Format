// SPDX-License-Identifier: MIT
#pragma once
#include "vocal_phrase.hpp"
#include <memory>
#include <stdexcept>

namespace ostf::singing {

// Worker only. Consume one trusted prepare_bank_note result bound by the
// host to its singer, score and note. Audio borrows the packet until reset.
class BankNote {
    std::vector<unsigned char> storage;
    VocalSample sample{};
    unsigned anchor=0,cross=0;
    BankNote()=default;
public:
    BankNote(const BankNote&)=delete;
    BankNote& operator=(const BankNote&)=delete;
    static std::unique_ptr<BankNote> prepare(std::vector<unsigned char> packet,
            int target,unsigned vowel,unsigned end,unsigned pre,unsigned overlap) {
        if (target<0 || target>127 || (!pre && overlap) || overlap==1 ||
            overlap>pre || pre>vowel || end>192000)
            throw std::invalid_argument("invalid bank note markers");
        std::unique_ptr<BankNote> result(new BankNote);
        result->storage=std::move(packet);
        const auto raw=VocalSample::prepare(result->storage.data(),result->storage.size(),target,false);
        if (!raw.pcm || raw.origin || raw.frames!=end)
            throw std::invalid_argument("invalid bank note packet");
        result->sample=raw.sustainVowel(vowel,end);
        if (!result->sample.pcm) throw std::invalid_argument("unstable bank note sustain");
        result->anchor=pre;
        result->cross=overlap;
        return result;
    }
    // One monophonic score lane, already mapped to the 48 kHz clock.
    // A linked release follows the next attack. Otherwise preserve its
    // absolute time and use only the intervening rest for the next pickup.
    struct PickupGate {
        std::uint64_t anchor48,off48;
        unsigned pre,vowel,minimum48;
        bool linked=false;
    };
    struct PickupPlan {
        std::vector<unsigned> budgets;
        std::size_t failed=SIZE_MAX;
    };
    static PickupPlan planPickups(const std::vector<PickupGate>& gates) {
        PickupPlan result;
        result.budgets.reserve(gates.size());
        for (std::size_t i=0;i<gates.size();++i) {
            const auto& g=gates[i];
            if (g.pre>g.vowel || g.vowel>=192000 || !g.minimum48 || g.off48<=g.anchor48 ||
                g.off48-g.anchor48<std::uint64_t(g.vowel-g.pre)+g.minimum48 ||
                (i && gates[i-1].off48>g.anchor48) ||
                (g.linked && (i+1==gates.size() || g.off48!=gates[i+1].anchor48))) {
                result.failed=i;
                result.budgets.clear();
                return result;
            }
            auto allowed=g.pre;
            if (i) {
                const auto& prev=gates[i-1];
                // Sum is bounded by the already validated previous off.
                const auto earliest=prev.linked ?
                    prev.anchor48+(prev.vowel-prev.pre)+prev.minimum48 : prev.off48;
                const auto room=g.anchor48-earliest;
                if (room<allowed) allowed=unsigned(room);
            }
            result.budgets.push_back(allowed);
        }
        return result;
    }

    struct Pickup {
        std::vector<unsigned char> packet;
        unsigned pre=0,vowel=0,end=0,trimmed=0;
        bool compressed=false;
    };
    // Worker only. first is the earliest attack to preserve, supplied by
    // the host. Keep the interval from the score anchor through the tail exact.
    static Pickup fitPickup(const unsigned char* packet,std::size_t bytes,
                            unsigned pre,unsigned vowel,unsigned first,unsigned budget,
                            bool allowCompression=false) {
        const auto raw=VocalSample::prepare(packet,bytes,0,false);
        if (!raw.pcm || raw.origin || raw.frames>192000 || first>pre ||
            pre>vowel || vowel>=raw.frames)
            throw std::invalid_argument("invalid pickup source");
        Pickup out;
        out.pre=std::min(pre,budget);
        const unsigned removed=pre-out.pre;
        out.trimmed=std::min(first,removed);
        out.compressed=out.trimmed<removed;
        if (out.compressed && (!allowCompression || out.pre<2))
            throw std::invalid_argument("insufficient pickup budget");
        out.vowel=vowel-removed;
        out.end=raw.frames-removed;
        out.packet.resize(24+2*out.end);
        std::copy_n(packet,24,out.packet.data());
        for (unsigned i=0;i<4;++i) out.packet[12+i]=static_cast<unsigned char>(out.end>>(8*i));
        auto* dst=out.packet.data()+24;
        if (!out.compressed) {
            std::copy_n(raw.pcm+2*out.trimmed,2*out.end,dst);
            return out;
        }
        // Integrate each output bin in exact integer subframes. No sample
        // from the vowel enters the last compressed consonant bin.
        const auto span=uint64_t(pre-first);
        for (unsigned i=0;i<out.pre;++i) {
            int64_t sum=0;
            for (auto pos=i*span;pos<(i+1)*span;) {
                const auto index=pos/out.pre;
                const auto next=std::min((i+1)*span,(index+1)*out.pre);
                const auto* p=raw.pcm+2*(first+index);
                const int word=p[0]+256*p[1];
                sum+=int64_t(word>=32768?word-65536:word)*int64_t(next-pos);
                pos=next;
            }
            const auto half=int64_t(span/2);
            const auto value=uint16_t((sum+(sum<0?-half:half))/int64_t(span));
            dst[2*i]=static_cast<unsigned char>(value);
            dst[2*i+1]=static_cast<unsigned char>(value>>8);
        }
        std::copy_n(raw.pcm+2*pre,2*(raw.frames-pre),dst+2*out.pre);
        return out;
    }
    int key() const noexcept { return sample.root; }
    VocalSyllable note(std::int32_t id,unsigned channel,unsigned velocity,
                       std::uint64_t beat,std::uint64_t off) const {
        if (id<0 || !channel || channel>16 || !velocity || velocity>127 || beat>=off)
            throw std::invalid_argument("invalid bank note gate");
        VocalEvent on{0,channel,VocalAction::on,sample.root,velocity/127.f,sample,0,id};
        on.overlap=cross;
        return {on,anchor,beat,off};
    }
};
} // namespace ostf::singing
