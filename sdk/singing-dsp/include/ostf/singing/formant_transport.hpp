// SPDX-License-Identifier: MIT
#pragma once
#include "formant_ensemble.hpp"
#include "stem_expression.hpp"
#include "revision_fade.hpp"
#include <atomic>
#include <type_traits>

namespace ostf::singing {

// Exact transport discontinuities. One worker publishes immutable preparations.
// One audio consumer supplies a monotonic run ID and the actual song frame.
// The caller handles muting on a miss. Never destroy during either operation.
class FormantTransport {
public:
    using Expression=expression_detail::Controls::Expression;
    struct Loop { std::uint64_t begin,end; }; // half-open absolute host frames
    enum class Queue { accepted, busy, stale, layout, invalidLoop, unreachable, invalidLevels };
    enum class Result { idle, pending, applied, missed };
private:
    // Claim the ticket before inspecting the candidate. A successful worker
    // cancellation can then reclaim PCM immediately, even with audio stopped.
    static_assert(std::atomic<std::uint64_t>::is_always_lock_free);
    static constexpr auto claimed=UINT64_MAX, applied=UINT64_MAX-1, missed=UINT64_MAX-2;
    std::atomic<std::uint64_t> ticket{0};
    struct Cursor {
        VocalPlayer player;
        std::size_t cursor;
    };
    static_assert(std::is_trivially_copyable_v<Cursor>);
    struct Run {
        FormantEnsemble ensemble;
        bool switching=false;
        std::optional<Loop> loop;
        expression_detail::Controls controls;
        std::vector<Cursor> checkpoint;
        void rewind() noexcept {
            auto& lanes=ensemble.state->transport.parts;
            for (std::size_t i=0;i<lanes.size();++i) {
                lanes[i].player=checkpoint[i].player;
                lanes[i].cursor=checkpoint[i].cursor;
                lanes[i].position=loop->begin;
            }
        }
    };
    Run slots[2];
    unsigned active=0;
    // Audio-only output clock: a loop wrap never restarts a crossfade.
    unsigned fade=0,elapsed=0;
    static constexpr unsigned chunk=128;
    std::array<float,16*chunk> scratch{};
    std::uint64_t lastPublished=0; // worker only
    std::uint64_t current=1,wanted=1; // audio only

public:
    // Initial run ID 1 starts at the supplied ensemble's current frame.
    explicit FormantTransport(FormantEnsemble&& initial) {
        if (!initial.stems()) throw std::invalid_argument("empty initial ensemble");
        slots[0].controls.reset(initial.sampleRate());
        slots[0].ensemble=std::move(initial);
        lastPublished=1;
    }

    // Worker. The first packet can start before loop.begin (a pickup) or
    // inside the loop. Reject an unreachable seek before transferring ownership.
    Queue publish(FormantEnsemble&& next,std::uint64_t id,std::uint64_t first,
                  std::optional<Loop> loop=std::nullopt) {
        return publishWithLevels(std::move(next),id,first,loop,{});
    }
    // Restore the host's exact per-plane controller snapshot at a seek.
    // Empty means unity. No previous run's partial ramp is inherited.
    Queue publishWithLevels(FormantEnsemble&& next,std::uint64_t id,std::uint64_t first,
                            std::optional<Loop> loop,const std::vector<float>& initial) {
        return prepareRun(std::move(next),id,first,loop,initial,false);
    }

    // Worker. Keep the active loop. The host selects the exact occurrence by
    // starting the new ID at the corresponding audio block boundary.
    Queue publishSwitch(FormantEnsemble&& next,std::uint64_t id,std::uint64_t first) {
        if (ticket.load(std::memory_order_acquire)) return Queue::busy;
        return prepareRun(std::move(next),id,first,slots[active].loop,{},true);
    }

private:
    Queue prepareRun(FormantEnsemble&& next,std::uint64_t id,std::uint64_t first,
                     std::optional<Loop> loop,const std::vector<float>& initial,bool switching) {
        if (ticket.load(std::memory_order_acquire)) return Queue::busy;
        if (id<=lastPublished || id>=missed) return Queue::stale;
        const auto& now=slots[active].ensemble;
        if (next.sampleRate()!=now.sampleRate() || next.stems()!=now.stems()) return Queue::layout;
        for (std::size_t i=0;i<now.stems();++i)
            if (next.stemId(i)!=now.stemId(i)) return Queue::layout;
        if (!initial.empty() && initial.size()!=next.stems()) return Queue::invalidLevels;
        for (float gain:initial) if (!(gain>=0 && gain<=1)) return Queue::invalidLevels;
        Run candidate;
        candidate.switching=switching;
        candidate.controls.reset(next.sampleRate(),initial.data(),initial.size());
        if (loop) {
            if (loop->begin>=loop->end || first>=loop->end ||
                loop->end-loop->begin>60ULL*next.sampleRate()) return Queue::invalidLoop;
            candidate.loop=loop;
            auto copy=next.state->transport;
            candidate.checkpoint.reserve(next.stems());
            for (auto& lane:copy.parts) {
                if (!lane.seek(loop->begin)) return Queue::unreachable;
                candidate.checkpoint.push_back({lane.player,lane.cursor});
            }
        }
        if (!next.seek(first)) return Queue::unreachable;
        candidate.ensemble=std::move(next);
        slots[1-active]=std::move(candidate);
        lastPublished=id;
        ticket.store(id,std::memory_order_release);
        return Queue::accepted;
    }
public:
    bool cancel(std::uint64_t id) noexcept {
        if (!id || id>=missed || !ticket.compare_exchange_strong(id,0)) return false;
        slots[1-active]=Run{};
        return true;
    }
    Result collect() noexcept {
        const auto value=ticket.load(std::memory_order_acquire);
        if (!value) return Result::idle;
        if (value!=applied && value!=missed) return Result::pending;
        slots[1-active]=Run{};
        ticket.store(0,std::memory_order_release);
        return value==applied ? Result::applied : Result::missed;
    }

    // Audio thread. A newer host request fences out all older runs even if
    // its packet is not ready. No fallback to stale audio. Split the host
    // block at an arbitrary seek. Loop wraps are handled within the block.
    std::uint64_t frame() const noexcept { return slots[active].ensemble.frame(); }
    bool renderAt(std::uint64_t id,std::uint64_t first,float* dst,
                  std::size_t capacity,std::size_t stride,unsigned frames) noexcept {
        return renderAtWithExpression(id,first,dst,capacity,stride,frames,nullptr,0);
    }
    bool renderAtWithExpression(std::uint64_t id,std::uint64_t first,float* dst,
                                std::size_t capacity,std::size_t stride,unsigned frames,
                                const Expression* events,std::size_t size) noexcept {
        const auto count=slots[active].ensemble.stems();
        if (!expression_detail::Controls::valid(count,frames,events,size)) return false;
        if (!renderTimeline(id,first,dst,capacity,stride,frames,count)) return false;
        // Apply once in output time, after any fast copies of repeated periods.
        slots[active].controls.apply(dst,stride,count,frames,events,size);
        return true;
    }

private:
    bool renderTimeline(std::uint64_t id,std::uint64_t first,float* dst,std::size_t capacity,
                        std::size_t stride,unsigned frames,std::size_t count) noexcept {
        if (!dst || !frames || stride<frames || capacity<frames ||
            count-1>(capacity-frames)/stride || id<wanted || id>=missed) return false;
        // A newer discontinuity fences this run even if its data is late.
        // Release the predecessor so the worker can collect and submit a seek.
        if (fade && id>current) finishSwitch();
        wanted=id;
        if (id!=current) {
            auto expected=id;
            if (!ticket.compare_exchange_strong(expected,claimed)) return false;
            auto& next=slots[1-active];
            if ((next.switching && first!=frame()) ||
                first!=next.ensemble.frame() || (!next.loop && first>UINT64_MAX-frames)) {
                ticket.store(missed,std::memory_order_release);
                return false;
            }
            if (next.switching) {
                next.controls=slots[active].controls;
                fade=VocalRevisionFade::frames(next.ensemble.sampleRate());
                elapsed=0;
            }
            active=1-active;
            current=id;
            if (!fade) ticket.store(applied,std::memory_order_release);
        }
        auto& run=slots[active];
        if (first!=frame()) return false;
        if (!run.loop && first>UINT64_MAX-frames) return false;
        if (!renderRun(run,dst,capacity,stride,frames,count)) return false;
        unsigned pos=0;
        while (fade && pos<frames) {
            const auto n=std::min({chunk,frames-pos,fade-elapsed});
            if (!renderRun(slots[1-active],scratch.data(),scratch.size(),chunk,n,count)) return false;
            for (unsigned i=0;i<n;++i) {
                for (std::size_t j=0;j<count;++j) {
                    const float old=scratch[j*chunk+i];
                    auto& sample=dst[j*stride+pos+i];
                    sample=VocalRevisionFade::blend(old,sample,elapsed+i,fade);
                }
            }
            elapsed+=n;
            pos+=n;
            if (elapsed==fade) finishSwitch();
        }
        return true;
    }

    void finishSwitch() noexcept {
        fade=0;
        ticket.store(applied,std::memory_order_release);
    }

    static bool renderRun(Run& run,float* dst,std::size_t capacity,std::size_t stride,
                          unsigned frames,std::size_t count) noexcept {
        if (!run.loop) return run.ensemble.render(dst,capacity,stride,frames);
        for (unsigned pos=0;pos<frames;) {
            const auto n=unsigned(std::min<std::uint64_t>(frames-pos,run.loop->end-run.ensemble.frame()));
            if (!run.ensemble.render(dst+pos,capacity-pos,stride,n)) return false;
            pos+=n;
            if (run.ensemble.frame()!=run.loop->end) continue;
            run.rewind();
            // Once an entire period is present in this block, replay its
            // exact PCM. Copy disjoint spans, even for one-frame loops.
            if (n==run.loop->end-run.loop->begin) {
                unsigned available=n;
                while (frames-pos>=n) {
                    const auto take=std::min(available,((frames-pos)/n)*n);
                    for (std::size_t j=0;j<count;++j) {
                        auto* plane=dst+j*stride;
                        std::copy_n(plane+pos-available,take,plane+pos);
                    }
                    pos+=take;
                    available+=take;
                }
            }
        }
        return true;
    }
};
} // namespace ostf::singing
