// SPDX-License-Identifier: MIT
#include "block_job.hpp"
#include <algorithm>
#include <cmath>
#include <future>
#include <iostream>
#include <stdexcept>

using namespace separation_host;
#define CHECK(x) do { if (!(x)) throw std::runtime_error(#x); } while (0)
constexpr uint64_t origin = (UINT64_C(1) << 54) + 37;

static float sample(uint64_t i, unsigned c) {
    return c ? (i % 4093 == 1 ? -0.75f : 0.0f)
             : static_cast<float>(0.35 * std::sin(i * 0.17));
}

static Source generated(uint64_t frames, unsigned channels, unsigned rate) {
    return {"take", origin, frames, channels, rate,
        [channels](uint64_t start, size_t n, float* dst) {
            for (size_t i = 0; i < n; ++i)
                for (unsigned c = 0; c < channels; ++c)
                    *dst++ = sample(start + i, c);
            return n;
        }};
}

static std::vector<ostf_pitch_span_v1> notes(const Source& s, Method method) {
    if (method == Method::hpss) return {};
    return {{101, s.frames - 202, 220}};
}

static void compare(Method method, unsigned channels) {
    auto source = generated(13037, channels, 48000);
    Clip clip{source.id, source.origin, source.rate, Audio(channels)};
    for (unsigned c = 0; c < channels; ++c)
        for (uint64_t i = 0; i < source.frames; ++i) clip.pcm[c].push_back(sample(i, c));
    Slot reference(std::move(clip));
    auto guide = notes(source, method);
    CHECK(reference.finish(Slot::render(reference.begin(method, guide))) == Outcome::applied);
    BlockSlot slot;
    auto begin = [&] { return slot.begin(source, method, guide); };
    CHECK(slot.finish(BlockSlot::render(begin(), 1301)) == Outcome::applied);
    auto saved = slot.tracks();
    CHECK(saved && saved->roles == reference.tracks()->roles && saved->source_id == source.id);
    std::vector<float> buffer(997 * channels);
    for (size_t r = 0; r < 2; ++r) {
        for (size_t end = source.frames; end;) {
            const size_t n = (std::min)(end, size_t(997));
            end -= n;
            CHECK(saved->read(r, end, n, buffer.data()));
            for (size_t i = 0; i < n; ++i)
                for (unsigned c = 0; c < channels; ++c)
                    CHECK(buffer[i*channels+c] == reference.tracks()->audio[r][c][end+i]);
        }
        CHECK(!saved->read(r, source.frames, 1, buffer.data()));
    }
    CHECK(!saved->read(2, 0, 1, buffer.data()));
    for (uint64_t stop : {uint64_t(4093), source.frames}) {
        auto done = BlockSlot::render(begin(), 4093, [stop](uint64_t n) { return n == stop; });
        CHECK(done.status() == OSTF_HPSS_CANCELLED && done.staged() == stop);
        CHECK(slot.finish(std::move(done)) == Outcome::cancelled && slot.tracks() == saved);
    }
    for (int fault = 0; fault < 3; ++fault) {
        auto bad = source;
        bad.read = [read = source.read, fault, calls = 0](uint64_t start, size_t n, float* dst) mutable {
            if (++calls == 2 && fault == 0) return n-1;
            if (calls == 2 && fault == 1) throw std::runtime_error("reader");
            return read(start, n, dst);
        };
        auto done = BlockSlot::render(slot.begin(bad, method, guide), 4093, [fault](uint64_t n) {
            if (fault == 2 && n > 4093) throw std::runtime_error("sink");
            return false;
        });
        CHECK(done.status() == OSTF_HPSS_IO_ERROR && done.staged() == 4093);
        CHECK(slot.finish(std::move(done)) == Outcome::failed && slot.tracks() == saved);
    }
    auto late = BlockSlot::render(begin(), 4093);
    slot.cancel();
    CHECK(slot.finish(std::move(late)) == Outcome::cancelled && slot.tracks() == saved);
    auto stale = BlockSlot::render(begin(), 4093);
    CHECK(stale.status() == OSTF_HPSS_OK);
    slot.invalidate();
    CHECK(slot.finish(std::move(stale)) == Outcome::stale && !slot.tracks());
    CHECK(saved->read(1, 0, 997, buffer.data()));
    saved.reset();
    std::cout << "exact planar match, rollback and stale rejection, channels=" << channels << '\n';
}

static void long_clip(Method method, unsigned channels) {
    constexpr size_t block = 65521;
    auto s = generated(180 * 8000 / channels + 37, channels, 8000);
    size_t largest = 0, writes = 0;
    s.read = [read = s.read, &largest](uint64_t start, size_t n, float* dst) {
        largest = (std::max)(largest, n);
        return read(start, n, dst);
    };
    BlockSlot slot;
    auto job = slot.begin(s, method, notes(s, method));
    auto worker = std::async(std::launch::async, [job = std::move(job), &writes]() mutable {
        return BlockSlot::render(std::move(job), block, [&writes](uint64_t) {
            ++writes;
            return false;
        });
    });
    CHECK(slot.finish(worker.get()) == Outcome::applied);
    auto pair = slot.tracks();
    CHECK(pair && pair->origin == origin && pair->frames == s.frames &&
          pair->channels == channels && pair->rate == s.rate);
    CHECK(writes == (s.frames + block - 1) / block && largest <= block + 4352);
    std::vector<float> a(4093 * channels), b(a.size());
    double peak = 0;
    for (uint64_t start = 0; start < s.frames; start += 4093) {
        const auto n = static_cast<size_t>((std::min)(uint64_t(4093), s.frames - start));
        CHECK(pair->read(0, start, n, a.data()) && pair->read(1, start, n, b.data()));
        for (size_t i = 0; i < n * channels; ++i) {
            const double error = std::abs(double(a[i]) + b[i] - sample(start+i/channels, i%channels));
            CHECK(error < 1e-6);
            peak = (std::max)(peak, error);
        }
    }
    std::cout << pair->roles[0] << " channels=" << channels << " frames=" << s.frames
              << " writes=" << writes << " largest_read=" << largest << " peak=" << peak << '\n';
}

int main(int argc, char** argv) {
    if (argc == 2 && std::string(argv[1]) == "--no-temp") {
        BlockSlot slot;
        auto src = generated(13037, 2, 48000);
        for (auto method : {Method::hpss, Method::pitch}) {
            auto done = BlockSlot::render(slot.begin(src, method, notes(src, method)), 4093);
            CHECK(done.status() == OSTF_HPSS_IO_ERROR && done.staged() == 0);
            CHECK(slot.finish(std::move(done)) == Outcome::failed && !slot.tracks());
        }
        std::cout << "unavailable temporary storage: both methods rejected before staging\n";
        return 0;
    }
    CHECK(argc == 1);
    for (auto method : {Method::hpss, Method::pitch})
        for (unsigned channels : {1u, 2u}) {
            compare(method, channels);
            long_clip(method, channels);
        }
}
