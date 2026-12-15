// SPDX-License-Identifier: MIT
#pragma once

#include "transport_event_admission.hpp"

namespace portable_dsp_example {

struct SeekRequest {
    TransportStamp stamp;
    std::uint64_t project_frame;
};

struct SeekTarget {
    SeekRequest seek;
    unsigned processor_slot;
    unsigned sample_rate;
};

struct TransportPlayback {
    TransportStamp stamp;
    std::uint64_t next_frame;
    unsigned processor_slot;
    unsigned sample_rate;
};

enum class SeekAdmission { accepted, not_ready, wrong_route, stale, future, wrong_frame, incompatible_processor, missed_boundary };

constexpr const char* seek_admission_code(SeekAdmission result) noexcept {
    switch (result) {
    case SeekAdmission::accepted: return "accepted";
    case SeekAdmission::not_ready: return "seek-target-not-ready";
    case SeekAdmission::wrong_route: return "wrong-transport-route";
    case SeekAdmission::stale: return "stale-seek-generation";
    case SeekAdmission::future: return "future-seek-generation";
    case SeekAdmission::wrong_frame: return "seek-target-frame-mismatch";
    case SeekAdmission::incompatible_processor: return "incompatible-seek-processor";
    case SeekAdmission::missed_boundary: return "seek-target-missed-boundary";
    }
    return "unknown-seek-admission";
}

// The control thread offers a target only after the standby slot is primed.
// The audio owner adopts at a block boundary. A refusal leaves its active clock
// and slot usable. The owner acknowledges disposition before a slot is reused.
constexpr SeekAdmission adopt_seek(TransportPlayback& active, SeekRequest requested,
                                   unsigned standby_slot, const SeekTarget* ready) noexcept {
    if (requested.stamp.route != active.stamp.route) return SeekAdmission::wrong_route;
    if (requested.stamp.generation <= active.stamp.generation) return SeekAdmission::stale;
    if (!ready) return SeekAdmission::not_ready;
    if (ready->seek.stamp.route != requested.stamp.route) return SeekAdmission::wrong_route;
    if (ready->seek.stamp.generation < requested.stamp.generation) return SeekAdmission::stale;
    if (ready->seek.stamp.generation > requested.stamp.generation) return SeekAdmission::future;
    if (ready->seek.project_frame != requested.project_frame) return SeekAdmission::wrong_frame;
    if (!standby_slot || ready->processor_slot != standby_slot || standby_slot == active.processor_slot
            || ready->sample_rate != active.sample_rate)
        return SeekAdmission::incompatible_processor;
    active = {requested.stamp, requested.project_frame, ready->processor_slot, ready->sample_rate};
    return SeekAdmission::accepted;
}

struct SeekDisposition {
    SeekRequest offered;
    SeekAdmission result;
    unsigned returned_slot;
};

// Two hosts of the slots cooperate through two bounded SPSC queues. Only the
// control side accesses publish, reclaim and writable_slot. Only the audio side
// accesses consume. Publishing transfers the standby until reclaim returns it,
// or returns the old active slot if adoption succeeded.
class SeekHandoff {
public:
    enum class Boundary { waiting, current, missed };

    explicit SeekHandoff(unsigned standby_slot) noexcept
        : control_slot_(standby_slot), audio_standby_(standby_slot) {}

    unsigned writable_slot() const noexcept { return control_slot_; }

    bool publish(SeekTarget ready) noexcept {
        if (!control_slot_ || ready.processor_slot != control_slot_
                || !offers_.try_push({ready.seek.stamp, ready})) return false;
        control_slot_ = 0;
        return true;
    }

    bool reclaim(SeekDisposition& disposition) noexcept {
        TransportEventInbox<SeekDisposition, 1>::Entry receipt{};
        if (control_slot_ || !receipts_.try_pop(receipt)) return false;
        disposition = receipt.event;
        control_slot_ = disposition.returned_slot;
        return true;
    }

    SeekAdmission consume(TransportPlayback& active, SeekRequest requested, Boundary boundary = Boundary::current) noexcept {
        const auto preflight = adopt_seek(active, requested, audio_standby_, nullptr);
        if (preflight != SeekAdmission::not_ready) return preflight;
        if (!pending_) pending_ = offers_.try_pop(offer_);
        if (!pending_) return SeekAdmission::not_ready;
        const auto retired = active.processor_slot;
        auto candidate = active;
        auto result = adopt_seek(candidate, requested, audio_standby_, &offer_.event);
        if (result == SeekAdmission::accepted) {
            if (boundary == Boundary::waiting) return SeekAdmission::not_ready;
            if (boundary == Boundary::missed) result = SeekAdmission::missed_boundary;
            else {
                active = candidate;
                audio_standby_ = retired;
            }
        }
        pending_ = false;
        // There can be only one outstanding offer, so its receipt always has space.
        (void)receipts_.try_push({offer_.stamp, {offer_.event.seek, result, audio_standby_}});
        return result;
    }

private:
    TransportEventInbox<SeekTarget, 1> offers_;
    TransportEventInbox<SeekDisposition, 1> receipts_;
    TransportEventInbox<SeekTarget, 1>::Entry offer_{};
    bool pending_{};
    unsigned control_slot_;
    unsigned audio_standby_;
};

} // namespace portable_dsp_example
