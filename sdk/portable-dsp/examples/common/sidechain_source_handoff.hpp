// SPDX-License-Identifier: MIT
#pragma once

#include "transport_event_admission.hpp"

#include <array>
#include <cstdint>
#include <cstring>
#include <limits>

namespace portable_dsp_example {

// The control side already matched the archive, device and audition. It publishes
// the boundary on a single-producer queue. The audio side receives aligned sources
// and owns the transport clock. There is no plug-in or document work in render().
class SidechainSourceHandoff {
public:
    using Frame = std::array<float, 2>;
    enum class Admission { none, queued, wrong_route, stale, future, not_ready, too_late, missed, switched, cancelled };

    struct Result {
        bool rendered{};
        std::size_t retained_frames{};
        Admission admission{};
    };

    bool publish(TransportStamp stamp, std::uint64_t boundary, std::uint64_t ready_frame) noexcept {
        return offers_.try_push({stamp, {boundary, ready_frame, false}});
    }

    // A cancellation withdraws a pending offer. A source already selected stays live.
    bool cancel(TransportStamp stamp) noexcept {
        return offers_.try_push({stamp, {0, 0, true}});
    }

    // All planes are already prepared. An output may exactly match either input,
    // or be disjoint from it. Partial overlap is refused before consuming an offer.
    Result render(TransportStamp stamp, std::uint64_t start, const Frame* retained, const Frame* live,
                  Frame* output, std::size_t frames) noexcept {
        if (!frames || frames > std::numeric_limits<std::uint64_t>::max() - start ||
            frames > std::numeric_limits<std::size_t>::max() / sizeof(Frame) ||
            !copy_compatible(retained, output, frames) || !copy_compatible(live, output, frames)) return {};
        const auto end = start + frames;
        if (initialized_ && stamp.route == active_.route && stamp.generation < active_.generation) {
            copy(output, retained, frames);
            return {true, frames, Admission::stale};
        }
        if (!initialized_ || !same_transport(stamp, active_)) {
            active_ = stamp;
            initialized_ = true;
            valid_generation_ = true;
            has_offer_ = selected_live_ = false;
        } else if (next_frame_ != start) {
            // A seek or loop with an unchanged generation cannot reuse approval.
            valid_generation_ = has_offer_ = selected_live_ = false;
        }
        next_frame_ = end;

        Entry received{};
        auto result = Admission::none;
        if (offers_.try_pop(received)) {
            if (received.stamp.route != stamp.route) result = Admission::wrong_route;
            else if (!valid_generation_ || received.stamp.generation < stamp.generation) result = Admission::stale;
            else if (received.stamp.generation > stamp.generation) result = Admission::future;
            else if (received.event.cancel) {
                has_offer_ = false;
                result = Admission::cancelled;
            }
            else if (received.event.ready_frame >= received.event.boundary) result = Admission::too_late;
            else if (received.event.ready_frame > start) result = Admission::not_ready;
            else if (received.event.boundary < start) result = Admission::missed;
            else {
                boundary_ = received.event.boundary;
                has_offer_ = true;
                result = Admission::queued;
            }
        }
        std::size_t retained_frames = selected_live_ ? 0 : frames;
        if (has_offer_ && boundary_ < end) {
            if (!selected_live_) retained_frames = static_cast<std::size_t>(boundary_ - start);
            selected_live_ = true;
            has_offer_ = false;
            result = Admission::switched;
        }
        copy(output, retained, retained_frames);
        copy(output + retained_frames, live + retained_frames, frames - retained_frames);
        return {true, retained_frames, result};
    }

private:
    struct Ready {
        std::uint64_t boundary;
        std::uint64_t ready_frame;
        bool cancel;
    };
    using Inbox = TransportEventInbox<Ready, 1>;
    using Entry = Inbox::Entry;

    static bool copy_compatible(const Frame* input, Frame* output, std::size_t frames) noexcept {
        if (!input || !output) return false;
        const auto source = reinterpret_cast<std::uintptr_t>(input);
        const auto target = reinterpret_cast<std::uintptr_t>(output);
        const auto distance = source > target ? source - target : target - source;
        return !distance || distance >= frames * sizeof(Frame);
    }

    static void copy(Frame* output, const Frame* input, std::size_t frames) noexcept {
        if (frames) std::memmove(output, input, frames * sizeof(Frame));
    }

    Inbox offers_;
    TransportStamp active_{};
    std::uint64_t next_frame_{};
    std::uint64_t boundary_{};
    bool initialized_{};
    bool valid_generation_{};
    bool has_offer_{};
    bool selected_live_{};
};

} // namespace portable_dsp_example
