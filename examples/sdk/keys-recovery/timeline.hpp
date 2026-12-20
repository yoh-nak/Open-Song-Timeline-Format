#pragma once
#include "host_example.hpp"
#include <algorithm>
#include <array>
#include <cstdint>
#include <vector>

namespace example {
// The event list is complete, sorted and immutable after preparation.
// Absolute frames belong to the host's song clock, not the device queue.
class Timeline {
public:
    using Frame=std::uint64_t;
    struct Message { Frame at; KeysHost::Event event; };
    enum class Result { ok, unprepared, wrongPosition, outOfRange, tooManyEvents, rejected };
    static constexpr Frame maxGap=8192;

    // Control thread only. The caller has already resolved and verified KeysState.
    bool prepare(const KeysHost& initial, std::size_t block, Frame duration,
                 const std::vector<Message>& score) {
        if (!duration || !block || block>KeysHost::Engine::maxFrames) return false;
        Frame previous=0;
        for (const auto& item : score) {
            if (item.at<previous || item.at>=duration || item.event.frame!=0) return false;
            previous=item.at;
        }
        Cursor fresh{initial};
        if (!fresh.host.start()) return false;
        std::array<float,KeysHost::Engine::maxFrames> l{},r{};
        if (!fresh.host.process(l.data(),r.data(),block,nullptr,0) || !fresh.host.start()) return false;
        events=score;
        cursor=fresh;
        limit=duration;
        width=block;
        return true;
    }

    Frame position() const noexcept { return cursor.frame; }

    // A stale or discontinuous request produces silence without moving the cursor.
    Result render(Frame at,float* l,float* r,std::size_t n) noexcept {
        if (!l || !r || !n || n>KeysHost::Engine::maxFrames) return Result::outOfRange;
        const auto result=!width ? Result::unprepared :
            at!=cursor.frame ? Result::wrongPosition :
            n>width || n>limit-at ? Result::outOfRange : advance(cursor,l,r,n);
        if (result!=Result::ok) {
            std::fill_n(l,n,0.f);
            std::fill_n(r,n,0.f);
        }
        return result;
    }

    // Suspend callbacks before calling this. Replay only [position, target).
    // Commit the fixed-size candidate after *all* skipped blocks succeed.
    Result recover(Frame target) noexcept {
        if (!width) return Result::unprepared;
        if (target<cursor.frame) return Result::wrongPosition;
        if (target>limit || target-cursor.frame>maxGap) return Result::outOfRange;
        Cursor candidate=cursor;
        std::array<float,KeysHost::Engine::maxFrames> l{},r{};
        while (candidate.frame<target) {
            const auto n=static_cast<std::size_t>(std::min<Frame>(width,target-candidate.frame));
            const auto result=advance(candidate,l.data(),r.data(),n);
            if (result!=Result::ok) return result;
        }
        cursor=candidate;
        return Result::ok;
    }

private:
    struct Cursor { KeysHost host; Frame frame{}; std::size_t next{}; };
    Result advance(Cursor& c,float* l,float* r,std::size_t n) const noexcept {
        std::array<KeysHost::Event,KeysHost::Engine::maxEvents> block;
        std::size_t count=0;
        while (c.next+count<events.size()) {
            const auto& item=events[c.next+count];
            if (item.at>=c.frame+n) break;
            if (count==block.size()) return Result::tooManyEvents;
            auto event=item.event;
            event.frame=static_cast<std::size_t>(item.at-c.frame);
            block[count++]=event;
        }
        if (!c.host.process(l,r,n,block.data(),count)) return Result::rejected;
        c.frame+=n;
        c.next+=count;
        return Result::ok;
    }
    Cursor cursor{};
    Frame limit{};
    std::size_t width{};
    std::vector<Message> events;
};
} // namespace example
