// SPDX-License-Identifier: MIT
// Reference host: random-access source and two job-private temporary tracks.
#pragma once
#include "clip_job.hpp"
#include <cstdio>
#include <functional>
#include <limits>
#include <mutex>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#include <windows.h>
#else
#include <sys/types.h>
#endif

namespace separation_host {

struct Source {
    std::string id;
    uint64_t origin, frames;
    unsigned channels, rate;
    // Capture a stable, independently readable snapshot. Reads can overlap.
    std::function<size_t(uint64_t, size_t, float*)> read;
};

class StoredPair {
    friend class BlockSlot;
    using File = std::unique_ptr<std::FILE, decltype(&std::fclose)>;
    std::array<File, 2> files{{{nullptr, &std::fclose}, {nullptr, &std::fclose}}};
    mutable std::mutex seek_mutex;

    static std::FILE* temporary() {
#ifdef _WIN32
        // CRT tmpfile may require write access to the drive root on Windows.
        wchar_t dir[MAX_PATH + 1];
        const auto length = GetTempPathW(MAX_PATH + 1, dir);
        if (!length || length > MAX_PATH) return nullptr;
        static std::atomic<unsigned long long> serial{0};
        const auto name = std::wstring(dir) + L"ostf-clip-" +
            std::to_wstring(GetCurrentProcessId()) + L"-" + std::to_wstring(++serial);
        HANDLE handle = CreateFileW(name.c_str(), GENERIC_READ | GENERIC_WRITE, 0, nullptr,
            CREATE_NEW, FILE_ATTRIBUTE_TEMPORARY | FILE_FLAG_DELETE_ON_CLOSE, nullptr);
        if (handle == INVALID_HANDLE_VALUE) return nullptr;
        int fd = _open_osfhandle(reinterpret_cast<intptr_t>(handle), _O_RDWR | _O_BINARY);
        if (fd == -1) { CloseHandle(handle); return nullptr; }
        auto* file = _fdopen(fd, "w+b");
        if (!file) _close(fd);
        return file;
#else
        return std::tmpfile();
#endif
    }

public:
    std::string source_id;
    uint64_t origin = 0, frames = 0;
    unsigned channels = 0, rate = 0;
    std::array<std::string, 2> roles;

    // Offline reads only. dst holds n * channels interleaved floats.
    bool read(size_t role, uint64_t start, size_t n, float* dst) const {
        if (role >= 2 || !files[role] || !dst || start > frames || n > frames - start ||
            n > SIZE_MAX / sizeof(float) / channels) return false;
        const auto offset = start * channels * sizeof(float);
        std::lock_guard<std::mutex> lock(seek_mutex);
        auto* file = files[role].get();
#ifdef _WIN32
        if (_fseeki64(file, static_cast<int64_t>(offset), SEEK_SET)) return false;
#else
        if (offset > static_cast<uint64_t>((std::numeric_limits<off_t>::max)()) ||
            fseeko(file, static_cast<off_t>(offset), SEEK_SET)) return false;
#endif
        return std::fread(dst, sizeof(float), n * channels, file) == n * channels;
    }
};

class BlockSlot {
    struct Ticket { std::atomic<bool> stop{false}; };
    std::shared_ptr<Ticket> current;
    std::shared_ptr<const StoredPair> published;

public:
    BlockSlot() = default;
    BlockSlot(const BlockSlot&) = delete;
    BlockSlot& operator=(const BlockSlot&) = delete;

    class Job {
        friend class BlockSlot;
        std::shared_ptr<Ticket> ticket = std::make_shared<Ticket>();
        Source source;
        Method method;
        std::vector<ostf_pitch_span_v1> guide;
        Job(Source src, Method m, std::vector<ostf_pitch_span_v1> notes)
            : source(std::move(src)), method(m), guide(std::move(notes)) {}
    public:
        Job(Job&&) = default;
    };

    class Completion {
        friend class BlockSlot;
        std::shared_ptr<Ticket> ticket;
        std::shared_ptr<StoredPair> pair;
        int code = OSTF_HPSS_INVALID;
        uint64_t accepted = 0;
        explicit Completion(std::shared_ptr<Ticket> t) : ticket(std::move(t)) {}
    public:
        Completion(Completion&&) = default;
        int status() const { return code; }
        uint64_t staged() const { return accepted; }
    };

    // All operations except render are serialized on the editor thread.
    Job begin(Source src, Method method, std::vector<ostf_pitch_span_v1> notes = {}) {
        Job job(std::move(src), method, std::move(notes));
        cancel();
        current = job.ticket;
        return job;
    }
    void cancel() { if (current) current->stop.store(true); }
    void invalidate() { cancel(); current.reset(); published.reset(); }
    std::shared_ptr<const StoredPair> tracks() const { return published; }

    static Completion render(Job job, size_t block,
                             std::function<bool(uint64_t)> stop_after = {}) {
        Completion done(std::move(job.ticket));
        const auto& s = job.source;
        const bool pitch = job.method == Method::pitch;
        if (!done.ticket || !s.read || s.id.empty() || !s.frames || !s.rate ||
            (s.channels != 1 && s.channels != 2) || s.origin > UINT64_MAX - s.frames ||
            s.frames > INT64_MAX / sizeof(float) / s.channels || !block || block > 65536 ||
            pitch != !job.guide.empty()) return done;
        const auto cap = pitch ? OSTF_SEPARATION_PITCH : OSTF_SEPARATION_COMPONENTS;
        const auto* info = ostf_separation_query_v1(cap, 0);
        if (!info || info->output_count != 2) {
            done.code = OSTF_SEPARATION_UNSUPPORTED;
            return done;
        }
        auto pair = std::make_shared<StoredPair>();
        pair->source_id = s.id;
        pair->origin = s.origin;
        pair->frames = s.frames;
        pair->channels = s.channels;
        pair->rate = s.rate;
        for (size_t r = 0; r < 2; ++r) {
            pair->roles[r] = info->roles[r];
            pair->files[r].reset(StoredPair::temporary());
            if (!pair->files[r]) { done.code = OSTF_HPSS_IO_ERROR; return done; }
        }
        struct Context {
            const Source& src;
            StoredPair& dst;
            Ticket& ticket;
            std::function<bool(uint64_t)>& stop;
            uint64_t next = 0;
        } ctx{s, *pair, *done.ticket, stop_after};
        auto read = [](void* ptr, uint64_t start, size_t n, float* dst) noexcept -> size_t {
            auto& c = *static_cast<Context*>(ptr);
            if (start > c.src.frames || n > c.src.frames - start) return 0;
            try { return c.src.read(start, n, dst); }
            catch (...) { return 0; }
        };
        auto write = [](void* ptr, uint64_t start, size_t n, const float* const* outputs,
                        size_t roles) noexcept -> int {
            auto& c = *static_cast<Context*>(ptr);
            if (roles != 2 || start != c.next || n > c.src.frames - start) return 1;
            const size_t count = n * c.src.channels;
            for (size_t r = 0; r < 2; ++r)
                if (std::fwrite(outputs[r], sizeof(float), count, c.dst.files[r].get()) != count)
                    return 1;
            try {
                if (c.stop && c.stop(start + n)) c.ticket.stop.store(true);
            } catch (...) { return 1; }
            c.next += n;
            return 0;
        };
        auto cancelled = [](void* ptr) noexcept -> int {
            return static_cast<Context*>(ptr)->ticket.stop.load();
        };
        ostf_separation_result_v1 result{};
        done.code = pitch
            ? ostf_separation_run_pitch_v1(job.guide.data(), job.guide.size(), s.origin,
                s.frames, s.channels, s.rate, block, &ctx, read, write, cancelled, &result)
            : ostf_separation_run_v1(cap, info->method, s.origin, s.frames, s.channels,
                s.rate, block, &ctx, read, write, cancelled, &result);
        done.accepted = result.accepted_frames;
        if (done.code) return done;
        if (cancelled(&ctx)) { done.code = OSTF_HPSS_CANCELLED; return done; }
        if (result.status || result.info != info || result.input_start != s.origin ||
            result.input_frames != s.frames || result.channels != s.channels ||
            result.sample_rate_hz != s.rate || done.accepted != s.frames || ctx.next != s.frames ||
            std::fflush(pair->files[0].get()) || std::fflush(pair->files[1].get())) {
            done.code = OSTF_HPSS_IO_ERROR;
            return done;
        }
        done.pair = std::move(pair);
        return done;
    }

    Outcome finish(Completion done) {
        if (!current || current != done.ticket) return Outcome::stale;
        current.reset();
        if (done.ticket->stop.load() || done.code == OSTF_HPSS_CANCELLED)
            return Outcome::cancelled;
        if (done.code || !done.pair) return Outcome::failed;
        published = std::move(done.pair);
        return Outcome::applied;
    }
};
} // namespace separation_host
