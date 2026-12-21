// SPDX-License-Identifier: MIT
// Reference host for the installed planar C ABI. C++17, offline workers only.
#pragma once
#include <ostf_separation.h>
#include <array>
#include <atomic>
#include <cstdint>
#include <memory>
#include <string>
#include <utility>
#include <vector>

namespace separation_host {
using Audio = std::vector<std::vector<float>>;

struct Clip {
    std::string id;
    std::uint64_t origin;
    unsigned rate;
    Audio pcm;
};

struct Pair {
    std::string source_id;
    std::uint64_t origin;
    unsigned rate;
    std::array<std::string, 2> roles;
    std::array<Audio, 2> audio;
};

enum class Method { hpss, pitch };
enum class Outcome { applied, stale, cancelled, failed };

class Slot {
    struct Ticket {
        std::atomic<bool> stop{false};
    };
public:
    class Job {
        friend class Slot;
        std::shared_ptr<Ticket> ticket;
        Clip source;
        Method method;
        std::vector<ostf_pitch_span_v1> notes;
        Job(Clip clip, Method selection, std::vector<ostf_pitch_span_v1> guide)
            : ticket(std::make_shared<Ticket>()), source(std::move(clip)), method(selection),
              notes(std::move(guide)) {}
    public:
        Job(Job&&) = default;
        Job(const Job&) = delete;
    };

    class Completion {
        friend class Slot;
        std::shared_ptr<Ticket> ticket;
        std::shared_ptr<Pair> pair;
        int code = OSTF_HPSS_INVALID;
        explicit Completion(std::shared_ptr<Ticket> t) : ticket(std::move(t)) {}
    public:
        Completion(Completion&&) = default;
        Completion(const Completion&) = delete;
        int status() const { return code; }
    };

    // Only the editor thread accesses a Slot. One slot per source clip.
    explicit Slot(Clip source) : clip(std::move(source)) {}
    Slot(const Slot&) = delete;
    Slot& operator=(const Slot&) = delete;

    void edit(Clip replacement) {
        current.reset(); // A restored or reused ID never revives an old request.
        clip = std::move(replacement);
        published.reset();
    }

    Job begin(Method method, std::vector<ostf_pitch_span_v1> guide = {}) {
        Job job(clip, method, std::move(guide));
        current = job.ticket;
        return job;
    }

    void cancel() {
        if (current) current->stop.store(true);
    }

    std::shared_ptr<const Pair> tracks() const { return published; }

    // The worker owns its input. It never dereferences the editor or its tracks.
    static Completion render(Job job, void* user = nullptr,
                             ostf_separation_progress_v1 progress = nullptr) {
        Completion done(std::move(job.ticket));
        if (!done.ticket) return done;
        const auto& src = job.source;
        if (src.id.empty() || src.pcm.empty() || src.pcm.size() > 2) return done;
        const auto frames = src.pcm[0].size();
        for (const auto& plane : src.pcm)
            if (!frames || plane.size() != frames) return done;

        struct Monitor {
            Ticket* ticket;
            void* user;
            ostf_separation_progress_v1 notify;
        } state{done.ticket.get(), user, progress};
        auto monitor = [](void* context, uint64_t staged, uint64_t total) -> int {
            auto& m = *static_cast<Monitor*>(context);
            if (m.ticket->stop.load()) return 1;
            if (m.notify && m.notify(m.user, staged, total)) return 1;
            return m.ticket->stop.load();
        };
        const bool guided = job.method == Method::pitch;
        if (guided != !job.notes.empty()) return done;
        const char* cap = guided ? OSTF_SEPARATION_PITCH : OSTF_SEPARATION_COMPONENTS;
        const auto* info = ostf_separation_query_v1(cap, 0);
        if (!info || info->output_count != 2) {
            done.code = OSTF_SEPARATION_UNSUPPORTED;
            return done;
        }

        auto pair = std::make_shared<Pair>();
        pair->source_id = src.id;
        pair->origin = src.origin;
        pair->rate = src.rate;
        ostf_separation_planes_v1 planes{};
        planes.output_capacity_frames = frames;
        for (size_t c = 0; c < src.pcm.size(); ++c) planes.input[c] = src.pcm[c].data();
        for (size_t r = 0; r < 2; ++r) {
            pair->roles[r] = info->roles[r];
            pair->audio[r].resize(src.pcm.size());
            for (size_t c = 0; c < src.pcm.size(); ++c) {
                pair->audio[r][c].resize(frames);
                planes.outputs[r][c] = pair->audio[r][c].data();
            }
        }
        ostf_separation_result_v1 result{};
        done.code = ostf_separation_planar_v1(cap, info->method,
            guided ? job.notes.data() : nullptr, job.notes.size(), src.origin, frames,
            static_cast<unsigned>(src.pcm.size()), src.rate, 4093, &planes, &state, monitor, &result);
        if (done.code == OSTF_HPSS_OK) {
            if (result.status || result.info != info || result.accepted_frames != frames ||
                result.input_start != src.origin || result.input_frames != frames ||
                result.channels != src.pcm.size() || result.sample_rate_hz != src.rate)
                done.code = OSTF_HPSS_IO_ERROR;
            else
                done.pair = std::move(pair);
        }
        return done;
    }

    // Check freshness and install the two tracks in a single editor operation.
    Outcome finish(Completion done) {
        if (!current || current != done.ticket) return Outcome::stale;
        current.reset();
        if (done.ticket->stop.load() || done.code == OSTF_HPSS_CANCELLED)
            return Outcome::cancelled;
        if (done.code != OSTF_HPSS_OK || !done.pair) return Outcome::failed;
        published = std::move(done.pair);
        return Outcome::applied;
    }

private:
    Clip clip;
    std::shared_ptr<Ticket> current;
    std::shared_ptr<const Pair> published;
};
} // namespace separation_host
