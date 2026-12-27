// SPDX-License-Identifier: MIT
#pragma once
#include "formant_ensemble.hpp"
#include "stem_expression.hpp"
#include <atomic>

namespace ostf::singing {

// Single producer, single audio consumer, one continuous transport run.
// The host validates project identity and assigns increasing revisions.
// Stop both threads before destruction or a discontinuous transport reset.
class FormantHandoff {
public:
    // Host maps a stable stem ID to the fixed output plane on the worker.
    using Expression=expression_detail::Controls::Expression;
    enum class Phase { idle, queued, cancelling, fading, applied, cancelled, late };
    enum class Queue { accepted, busy, stale, layout, unreachable };
private:
    static_assert(std::atomic<Phase>::is_always_lock_free);
    std::atomic<Phase> phase{Phase::idle};
    FormantEnsemble slots[2];
    expression_detail::Controls controls;
    unsigned active=0;
    std::uint64_t revision=0, at=0;
    unsigned length=0;
    static constexpr unsigned chunk=128;
    std::array<float,16*chunk> scratch{};

public:
    explicit FormantHandoff(FormantEnsemble&& initial) {
        if (!initial.stems()) throw std::invalid_argument("empty initial ensemble");
        controls.reset(initial.sampleRate());
        slots[0]=std::move(initial);
    }
    Phase status() const noexcept { return phase.load(std::memory_order_acquire); }

    // Worker. Only accepted requests transfer ownership. A revision is spent
    // even if later cancelled or missed. Seek and allocation stay here.
    Queue publish(FormantEnsemble&& next,std::uint64_t version,std::uint64_t first) {
        if (status()!=Phase::idle) return Queue::busy;
        if (version<=revision) return Queue::stale;
        const auto& current=slots[active];
        if (next.stems()!=current.stems() || next.sampleRate()!=current.sampleRate())
            return Queue::layout;
        for (std::size_t i=0;i<current.stems();++i)
            if (next.stemId(i)!=current.stemId(i)) return Queue::layout;
        const unsigned fade=(next.sampleRate()*5+500)/1000;
        if (first>UINT64_MAX-fade || !next.seek(first)) return Queue::unreachable;
        slots[1-active]=std::move(next);
        at=first;
        length=fade;
        revision=version;
        phase.store(Phase::queued,std::memory_order_release);
        return Queue::accepted;
    }

    // Worker. Race only the audio thread's decision at the first mixed frame.
    bool cancel() noexcept {
        Phase expected=Phase::queued;
        return phase.compare_exchange_strong(expected,Phase::cancelling);
    }

    // Worker. An acquire of a terminal state transfers the unused slot back.
    Phase collect() noexcept {
        const auto result=status();
        if (result==Phase::applied || result==Phase::late || result==Phase::cancelled) {
            slots[1-active]=FormantEnsemble{};
            phase.store(Phase::idle,std::memory_order_release);
        }
        return result;
    }

    // Audio consumer only. Inspect the queue once per block. The producer
    // cannot reuse either slot until a terminal result has been collected.
    std::uint64_t frame() const noexcept { return slots[active].frame(); }
    bool render(float* dst,std::size_t capacity,std::size_t stride,unsigned frames) noexcept {
        return renderWithExpression(dst,capacity,stride,frames,nullptr,0);
    }

    // One queue decision per block, even with many expression changes.
    // Validate before touching PCM, the transition, or any previous ramp.
    bool renderWithExpression(float* dst,std::size_t capacity,std::size_t stride,unsigned frames,
                              const Expression* events,std::size_t size) noexcept {
        const auto count=slots[active].stems();
        if (!controls.valid(count,frames,events,size)) return false;
        if (!renderMix(dst,capacity,stride,frames)) return false;
        controls.apply(dst,stride,count,frames,events,size);
        return true;
    }

private:
    bool renderMix(float* dst,std::size_t capacity,std::size_t stride,unsigned frames) noexcept {
        const auto count=slots[active].stems();
        const auto start=frame();
        if (!dst || !frames || stride<frames || capacity<frames ||
            count-1>(capacity-frames)/stride || start>UINT64_MAX-frames) return false;
        auto decision=status();
        if (decision==Phase::cancelling) {
            phase.store(Phase::cancelled,std::memory_order_release);
        } else if (decision==Phase::queued && at<start+frames) {
            const auto action=at<start ? Phase::late : Phase::fading;
            if (phase.compare_exchange_strong(decision,action)) decision=action;
            else phase.store(Phase::cancelled,std::memory_order_release);
        }
        unsigned pos=0;
        auto& old=slots[active];
        if (decision!=Phase::fading) return old.render(dst,capacity,stride,frames);
        if (start<at) {
            pos=unsigned(at-start);
            if (!old.render(dst,capacity,stride,pos)) return false;
        }
        auto& incoming=slots[1-active];
        unsigned elapsed=unsigned(start+pos-at);
        while (pos<frames && elapsed<length) {
            const auto n=std::min({chunk,frames-pos,length-elapsed});
            if (!old.render(dst+pos,capacity-pos,stride,n) ||
                !incoming.render(scratch.data(),scratch.size(),chunk,n)) return false;
            for (unsigned i=0;i<n;++i) {
                const double t=double(elapsed+i)/(length-1);
                const double w=t*t*(3-2*t);
                for (std::size_t j=0;j<count;++j) {
                    auto& a=dst[j*stride+pos+i];
                    const float b=scratch[j*chunk+i];
                    if (a!=b) a=float((1-w)*a+w*b);
                }
            }
            elapsed+=n;
            pos+=n;
        }
        if (elapsed==length) {
            active=1-active;
            phase.store(Phase::applied,std::memory_order_release);
        }
        return pos==frames || incoming.render(dst+pos,capacity-pos,stride,frames-pos);
    }
};
} // namespace ostf::singing
