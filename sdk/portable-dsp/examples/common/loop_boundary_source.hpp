// SPDX-License-Identifier: MIT
#pragma once

#include "transport_event_admission.hpp"

#include <atomic>
#include <cstddef>
#include <optional>

namespace portable_dsp_example {

enum class LoopBoundarySource { prepared_instrument, retained_pcm, silence };

struct PreparedLoop {
    TransportStamp stamp;
    std::size_t next_event;
};

// Use one slot per preparation. One worker publishes once after its last access
// to the standby instance. One render thread may then take ownership at a wrap
// if the stamp matches. Keep the slot alive until both sides have finished.
class PreparedLoopPublication {
public:
    void publish(PreparedLoop prepared) noexcept {
        prepared_ = prepared;
        ready_.store(true, std::memory_order_release);
    }

    [[nodiscard]] std::optional<PreparedLoop> ready() const noexcept {
        if (!ready_.load(std::memory_order_acquire)) return std::nullopt;
        return prepared_;
    }

private:
    static_assert(std::atomic<bool>::is_always_lock_free);
    PreparedLoop prepared_{};
    std::atomic<bool> ready_{false};
};

// The host supplies completed work and audio already validated for this exact
// source and interval. Choose once at the wrap and keep the route for the cycle.
constexpr LoopBoundarySource select_loop_boundary_source(
    TransportStamp requested, std::optional<TransportStamp> prepared,
    std::optional<TransportStamp> authorized_pcm) noexcept {
    if (prepared && same_transport(requested, *prepared)) return LoopBoundarySource::prepared_instrument;
    if (authorized_pcm && same_transport(requested, *authorized_pcm)) return LoopBoundarySource::retained_pcm;
    return LoopBoundarySource::silence;
}

} // namespace portable_dsp_example
