// SPDX-License-Identifier: MIT
#include "clip_job.hpp"
#include <chrono>
#include <cmath>
#include <future>
#include <iostream>
#include <stdexcept>

using namespace separation_host;
#define CHECK(x) do { if (!(x)) throw std::runtime_error(#x); } while (0)

struct Gate {
    std::promise<void> entered, resume;
    static int wait(void* context, uint64_t staged, uint64_t) noexcept {
        if (staged != 4093) return 0;
        auto& gate = *static_cast<Gate*>(context);
        try {
            gate.entered.set_value();
            return gate.resume.get_future().wait_for(std::chrono::seconds(15))
                != std::future_status::ready;
        } catch (...) { return 1; }
    }
};

static void check_pair(const Pair& pair, const Clip& src, Method method) {
    CHECK(pair.origin == src.origin && pair.rate == src.rate && pair.source_id == src.id);
    CHECK(pair.roles[0] == (method == Method::pitch ? "pitched-target" : "harmonic"));
    CHECK(pair.roles[1] == (method == Method::pitch ? "residual" : "percussive"));
    for (const auto& track : pair.audio) CHECK(track.size() == src.pcm.size());
    for (size_t c = 0; c < src.pcm.size(); ++c) {
        const auto& a = pair.audio[0][c];
        const auto& b = pair.audio[1][c];
        CHECK(a.size() == src.pcm[c].size() && b.size() == a.size());
        for (size_t i = 0; i < a.size(); ++i)
            CHECK(std::abs(a[i] + b[i] - src.pcm[c][i]) <= 1e-6f);
    }
}

static void exercise(Method method, unsigned channels) {
    constexpr size_t frames = 13037;
    Clip clip{"clip-A", (UINT64_C(1) << 54) + 37, 48000, Audio(channels)};
    for (unsigned c = 0; c < channels; ++c)
        for (size_t i = 0; i < frames; ++i)
            clip.pcm[c].push_back(float(0.3 * std::sin(0.03 * i + c)));
    std::vector<ostf_pitch_span_v1> guide;
    if (method == Method::pitch) guide.push_back({101, frames - 202, 220});

    Slot slot(clip);
    auto begin = [&] { return slot.begin(method, guide); };
    CHECK(slot.finish(Slot::render(begin())) == Outcome::applied);
    const auto previous = slot.tracks();
    CHECK(previous);
    check_pair(*previous, clip, method);

    // Pause after a real block. The editor can edit while the worker is paused.
    for (int scenario = 0; scenario < 4; ++scenario) {
        Gate gate;
        auto entered = gate.entered.get_future();
        auto worker = std::async(std::launch::async, [job = begin(), &gate]() mutable {
            return Slot::render(std::move(job), &gate, Gate::wait);
        });
        CHECK(entered.wait_for(std::chrono::seconds(15)) == std::future_status::ready);
        if (scenario == 0) slot.cancel();
        if (scenario == 1) CHECK(slot.finish(Slot::render(begin())) == Outcome::applied);
        if (scenario >= 2) {
            Clip replacement = clip;
            replacement.origin += 7;
            replacement.pcm[0][100] = 0.8f;
            slot.edit(std::move(replacement));
            if (scenario == 3) slot.edit(clip); // undo, same ID and bytes
            CHECK(!slot.tracks());
        }
        const auto before = slot.tracks();
        gate.resume.set_value();
        auto done = worker.get();
        CHECK(done.status() == (scenario == 0 ? OSTF_HPSS_CANCELLED : OSTF_HPSS_OK));
        CHECK(slot.finish(std::move(done)) == (scenario == 0 ? Outcome::cancelled : Outcome::stale));
        CHECK(slot.tracks() == before);
        if (scenario == 0) CHECK(before == previous);
        if (scenario == 1) CHECK(before && before != previous);
        slot.edit(clip);
        CHECK(slot.finish(Slot::render(begin())) == Outcome::applied);
    }
    auto saved = slot.tracks();
    auto late = Slot::render(begin());
    slot.cancel();
    CHECK(slot.finish(std::move(late)) == Outcome::cancelled && slot.tracks() == saved);
    CHECK(slot.finish(Slot::render(slot.begin(Method::pitch))) == Outcome::failed);
    CHECK(slot.finish(Slot::render(slot.begin(Method::pitch, {{0, 1, 220}}))) == Outcome::failed);
    CHECK(slot.tracks() == saved);
    // Close the editor while a worker is inside the DLL, then reopen the
    // same source. The completion owns its ticket even after slot destruction.
    auto closing = std::make_unique<Slot>(clip);
    Gate gate;
    auto entered = gate.entered.get_future();
    auto worker = std::async(std::launch::async,
        [job = closing->begin(method, guide), &gate]() mutable {
            return Slot::render(std::move(job), &gate, Gate::wait);
        });
    CHECK(entered.wait_for(std::chrono::seconds(15)) == std::future_status::ready);
    closing.reset();
    Slot reopened(clip);
    auto fresh = reopened.begin(method, guide);
    gate.resume.set_value();
    auto orphan = worker.get();
    CHECK(orphan.status() == OSTF_HPSS_OK);
    CHECK(reopened.finish(std::move(orphan)) == Outcome::stale && !reopened.tracks());
    CHECK(reopened.finish(Slot::render(std::move(fresh))) == Outcome::applied);
    check_pair(*reopened.tracks(), clip, method);

    Slot other(clip);
    CHECK(other.finish(Slot::render(begin())) == Outcome::stale && !other.tracks());
    check_pair(*previous, clip, method);
    std::cout << previous->roles[0] << " / " << previous->roles[1] << " channels=" << channels
              << " frames=" << frames << " stale, undo, replacement, cancellation, failure and reopen OK\n";
}

int main() {
    for (auto method : {Method::hpss, Method::pitch})
        for (unsigned channels : {1u, 2u}) exercise(method, channels);
}
