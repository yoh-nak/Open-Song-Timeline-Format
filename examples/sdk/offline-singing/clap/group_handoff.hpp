// SPDX-License-Identifier: MIT
#pragma once
#include "group_fade.hpp"
#include <atomic>

namespace ostf_example {
// One scheduled switch per transport run. A single control producer owns
// storage until the audio consumer has stopped. No reclamation in render().
template<size_t N>
class VoiceHandoff {
    static_assert(std::atomic<bool>::is_always_lock_free);
    const Group& current;
    Group incoming;
    VoiceFade<N> original, transition;
    std::atomic<bool> ready{false};
    enum class Decision { pending, cancelled, committed };
    static_assert(std::atomic<Decision>::is_always_lock_free);
    std::atomic<Decision> decision{Decision::pending};
    bool decided=false, accepted=false, expired=false;

    // Audio thread only. An unpublished group may still be under construction.
    void stop_incoming() noexcept {
        if (!accepted) return;
        for (auto it=incoming.rbegin();it!=incoming.rend();++it) {
            auto& voice=**it;
            voice.plugin->stop_processing(voice.plugin);
            voice.started=false;
        }
        accepted=false;
    }

public:
    VoiceHandoff(const Group& playing,int64_t start48,uint32_t frames48)
        :current(playing),original{playing,playing,0,2},
         transition{playing,incoming,start48,frames48} {}

    // Control thread. The host checks generation and voice order first.
    template<class Create>
    bool publish(const std::vector<Bytes>& packets,Create create) {
        if (decision.load()!=Decision::pending || ready.load() || packets.size()!=N || current.size()!=N ||
            transition.length<2 || transition.start<0 ||
            transition.start>int64_t(INT32_MAX)*48000-transition.length) return false;
        for (size_t v=0;v<N;++v)
            if (!current[v] || packets[v].size()<26 ||
                std::memcmp(current[v]->extent,packets[v].data()+8,16)) return false;
        if (!replace_group(incoming,packets,create,current[0]->host_rate,true)) return false;
        ready.store(true,std::memory_order_release);
        return decision.load()!=Decision::cancelled;
    }

    // A successful cancellation wins against the first callback which could
    // mix B. Audio stops the incoming group; control retains storage until join.
    bool cancel() noexcept {
        auto expected=Decision::pending;
        return decision.compare_exchange_strong(expected,Decision::cancelled);
    }

    // Audio thread. Use the previous group if publication missed the start
    // or any player failed to start. A seek cannot revive a late group.
    bool render(int64_t first,uint32_t frames) noexcept {
        PlaybackReport ignored;
        return render_checked(first,frames,ignored);
    }
    bool render_checked(int64_t first,uint32_t frames,PlaybackReport& report) noexcept {
        report=PlaybackReport::invalid(first,frames,current.empty() || !current[0] ? 0 : current[0]->host_rate);
        if (current.size()!=N || !current[0] || !current[0]->host_rate ||
            !frames || frames>512 || first<0 ||
            first>int64_t(INT32_MAX)*current[0]->host_rate-frames)
            return VoiceFade<N>::silence((accepted ? transition : original).output);
        if (decision.load()==Decision::cancelled) expired=true;
        if (!decided && !expired && ready.load(std::memory_order_acquire)) {
            decided=true;
            accepted=uint64_t(first)*48000<=uint64_t(transition.start)*current[0]->host_rate;
            if (accepted) accepted=start_group(incoming);
        }
        // Recheck after start_processing: control may have cancelled during startup.
        if (accepted && decision.load()==Decision::cancelled) {
            stop_incoming();
            expired=true;
        }
        if (uint64_t(first+frames-1)*48000>uint64_t(transition.start)*current[0]->host_rate) {
            if (!decided) expired=true;
            if (accepted && decision.load()!=Decision::committed) {
                auto expected=Decision::pending;
                if (!decision.compare_exchange_strong(expected,Decision::committed)) stop_incoming();
            }
        }
        return (accepted ? transition : original).render_checked(first,frames,report);
    }
    const float* channel(unsigned v) const noexcept {
        return v<N ? (accepted ? transition : original).output[v] : nullptr;
    }
    bool switching() const noexcept { return accepted; }

    // Audio thread after the last callback. Destroy on control after join.
    void stop() noexcept {
        stop_incoming();
        decided=true;
    }
};
using GroupHandoff=VoiceHandoff<2>;
using TrioHandoff=VoiceHandoff<3>;
} // namespace ostf_example
