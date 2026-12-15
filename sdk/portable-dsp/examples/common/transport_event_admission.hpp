// SPDX-License-Identifier: MIT
#pragma once

#include <array>
#include <atomic>
#include <cstddef>
#include <cstdint>
#include <type_traits>

namespace portable_dsp_example {

// The receiving host assigns a fresh route identity for each activation.
// A queued event keeps the generation captured when it was created.
struct TransportStamp {
    std::uint64_t route;
    std::uint64_t generation;
};

// One control-thread producer and one audio-thread consumer. The producer keeps
// the captured stamp even if delivery is delayed past publication of a new route.
template<class Event, std::size_t Capacity>
class TransportEventInbox {
public:
    struct Entry {
        TransportStamp stamp{};
        Event event{};
    };

    bool try_push(Entry entry) noexcept {
        const auto index = write_.load(std::memory_order_relaxed);
        const auto next = advance(index);
        if (next == read_.load(std::memory_order_acquire)) return false;
        slots_[index] = entry;
        write_.store(next, std::memory_order_release);
        return true;
    }

    bool try_pop(Entry& entry) noexcept {
        const auto index = read_.load(std::memory_order_relaxed);
        if (index == write_.load(std::memory_order_acquire)) return false;
        entry = slots_[index];
        read_.store(advance(index), std::memory_order_release);
        return true;
    }

private:
    static_assert(Capacity > 0);
    static_assert(std::is_trivially_copyable_v<Event>);
    static_assert(std::atomic<std::size_t>::is_always_lock_free);

    static constexpr std::size_t advance(std::size_t index) noexcept { return index == Capacity ? 0 : index + 1; }

    std::array<Entry, Capacity + 1> slots_{};
    std::atomic<std::size_t> write_{0};
    std::atomic<std::size_t> read_{0};
};

constexpr bool same_transport(TransportStamp left, TransportStamp right) noexcept {
    return left.route == right.route && left.generation == right.generation;
}

enum class TransportEventAdmission { accepted, wrong_route, stale_generation, future_generation, block_full };

constexpr const char* transport_admission_code(TransportEventAdmission result) noexcept {
    switch (result) {
    case TransportEventAdmission::accepted: return "accepted";
    case TransportEventAdmission::wrong_route: return "wrong-transport-route";
    case TransportEventAdmission::stale_generation: return "stale-transport-event";
    case TransportEventAdmission::future_generation: return "future-transport-event";
    case TransportEventAdmission::block_full: return "transport-event-block-full";
    }
    return "unknown-transport-admission";
}

// Call from the owner of the outgoing block after scheduling its events.
// Only an accepted event changes the block, and accepted events retain arrival order.
template<class Event, std::size_t Capacity>
constexpr TransportEventAdmission append_transport_event(TransportStamp current, TransportStamp queued,
                                                         const Event& event, std::array<Event, Capacity>& block,
                                                         std::size_t& count) noexcept {
    static_assert(std::is_trivially_copy_assignable_v<Event>);
    if (queued.route != current.route) return TransportEventAdmission::wrong_route;
    if (queued.generation < current.generation) return TransportEventAdmission::stale_generation;
    if (queued.generation > current.generation) return TransportEventAdmission::future_generation;
    if (count >= Capacity) return TransportEventAdmission::block_full;
    block[count++] = event;
    return TransportEventAdmission::accepted;
}

} // namespace portable_dsp_example
