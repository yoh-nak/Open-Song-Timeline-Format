// SPDX-License-Identifier: MIT
#pragma once
#include <cstdint>
#include <cstddef>

namespace ostf::singing {

struct BreathGate {
    enum class Status { ok, invalid, tooShort, limit };
    Status status;
    std::int64_t fade=0,end=0;
    std::uint32_t required48=0;
};

// Host frames. The pickup is the already scheduled consonant attack,
// not the vowel target. Never extend a shorter authored breath.
inline BreathGate planBreathGate(unsigned rate,std::int64_t start,std::int64_t end,
                                 std::int64_t pickup=INT64_MAX) noexcept {
    using Status=BreathGate::Status;
    if ((rate!=44100 && rate!=48000 && rate!=96000) || end<start)
        return {Status::invalid};
    if (pickup<end) end=pickup;
    if (end<=start) return {Status::tooShort};
    const auto length=std::uint64_t(end)-std::uint64_t(start);
    const auto ramp=(3*rate+500)/1000;
    if (length<=ramp) return {Status::tooShort};
    if (length>10ULL*rate) return {Status::limit};
    return {Status::ok,end-ramp,end,std::uint32_t((length*48000+rate-1)/rate)};
}

// Absolute output frames. The pickup is already converted to host frames.
// A change at the cut has not yet been dispatched.
struct HeldTarget {
    std::uint64_t vowel;
    std::uint32_t pickup;
};

enum class HeldTiming { ok, invalid, range, collision };

// Absolute frames on one clock. 'next' is the next vowel (or release
// with zero pickup). Reserve more than the four-millisecond closing ramp.
inline bool validClosureWindow(std::uint64_t vowel,std::uint64_t close,
        std::uint64_t next,std::uint32_t pickup,unsigned rate) noexcept {
    return rate && vowel<close && next>=pickup && next-pickup>close &&
           next-pickup-close>rate/250;
}

// Exclusive access. No allocations. An error leaves all targets untouched.
// The caller sends the release at newEnd only after success.
inline HeldTiming retimeHeldTargets(HeldTarget* rows,std::size_t count,
        std::uint64_t cut,std::uint64_t oldEnd,std::uint64_t newEnd) noexcept {
    if (!rows || !count || count>1024 || cut>=oldEnd || cut>=newEnd)
        return HeldTiming::invalid;
    std::uint64_t anchor=cut;
    for (std::size_t i=0;i<count;++i) {
        const auto& row=rows[i];
        if (row.vowel<row.pickup || row.vowel>=oldEnd ||
            (i && row.vowel-row.pickup<=rows[i-1].vowel)) return HeldTiming::invalid;
        if (row.vowel-row.pickup<cut) {
            // Once a pickup has sounded, keep its vowel arrival as well.
            if (anchor<row.vowel) anchor=row.vowel;
        } else if (!i) return HeldTiming::invalid;
    }
    if (newEnd<=anchor) return HeldTiming::collision;
    const auto before=oldEnd-anchor,after=newEnd-anchor;
    if (before>UINT32_MAX || after>UINT32_MAX) return HeldTiming::range;
    // Round absolute offsets once, nearest with ties to even. Avoid drift
    // from adding rounded phone durations or converting through milliseconds.
    const auto target=[&](const HeldTarget& row) {
        if (row.vowel<=anchor) return row.vowel;
        const auto product=(row.vowel-anchor)*after;
        const auto q=product/before,r=product%before;
        return anchor+q+(r*2>before || (r*2==before && (q&1)));
    };
    std::uint64_t previous=0;
    for (std::size_t i=0;i<count;++i) {
        const auto& row=rows[i];
        const auto next=target(row);
        if (next<row.pickup || next>=newEnd || (i && next-row.pickup<=previous) ||
            (row.vowel-row.pickup>=cut && next-row.pickup<cut)) return HeldTiming::collision;
        previous=next;
    }
    for (std::size_t i=0;i<count;++i) rows[i].vowel=target(rows[i]);
    return HeldTiming::ok;
}
} // namespace ostf::singing
