// SPDX-License-Identifier: MIT
#pragma once
#include <array>
#include <cmath>
#include <cstdint>

namespace ostf::singing {

// Mono transition at an absolute host frame. Retain the outgoing continuation
// so a seek inside the transition does not depend on a retired renderer.
class VocalRevisionFade {
    std::array<float,480> tail{};
    std::int64_t start=0;
    unsigned count=0;
public:
    static constexpr unsigned frames(unsigned hz) noexcept {
        return hz==44100 || hz==48000 || hz==96000 ? (hz*5+500)/1000 : 0;
    }
    static float blend(float old,float next,unsigned index,unsigned length) noexcept {
        if (old==next || length<2 || index>=length-1) return next;
        if (!index) return old;
        const double t=double(index)/(length-1);
        const double w=t*t*(3-2*t);
        return float((1-w)*old+w*next);
    }
    bool capture(unsigned hz,std::int64_t at,const float* pcm,unsigned n) noexcept {
        if (!pcm || !n || n!=frames(hz) || at>INT64_MAX-(n-1)) return false;
        for (unsigned i=0;i<n;++i) if (!std::isfinite(pcm[i])) return false;
        for (unsigned i=0;i<n;++i) tail[i]=pcm[i];
        start=at;
        count=n;
        return true;
    }
    // The prepared tail is the outgoing renderer without its preceding
    // transition. Include that transition if the two switches overlap.
    bool chain(unsigned hz,std::int64_t cut,const VocalRevisionFade& prepared,
               const VocalRevisionFade& preceding) noexcept {
        if (!prepared.count || prepared.count!=frames(hz) || prepared.start!=cut ||
            (preceding.count && preceding.count!=prepared.count)) return false;
        auto next=prepared;
        preceding.mix(cut,next.tail.data(),next.count);
        *this=next;
        return true;
    }
    void clear() noexcept { count=0; }
    void mix(std::int64_t first,float* pcm,unsigned n) const noexcept {
        if (!count || !pcm || !n) return;
        const auto skip=first<start ? std::uint64_t(start)-std::uint64_t(first) : 0;
        const auto offset=first>start ? std::uint64_t(first)-std::uint64_t(start) : 0;
        if (skip>=n || offset>=count) return;
        unsigned j=unsigned(offset);
        for (unsigned i=unsigned(skip);i<n && j<count;++i,++j)
            pcm[i]=blend(tail[j],pcm[i],j,count);
    }
};
} // namespace ostf::singing
