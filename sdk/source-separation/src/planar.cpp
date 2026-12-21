// SPDX-License-Identifier: MIT
#include "ostf_separation.h"
#include <algorithm>
#include <cstring>
#include <functional>
#include <memory>

namespace {
struct Planar {
    const ostf_separation_planes_v1& planes;
    size_t frames;
    unsigned channels;
    void* user;
    ostf_separation_progress_v1 progress;
    std::unique_ptr<float[]> staging;
    bool cancelled = false;

    float* plane(size_t role, unsigned channel) {
        return staging.get() + (role * channels + channel) * frames;
    }
};

bool valid(const ostf_separation_planes_v1& planes, size_t frames, unsigned channels) {
    if (planes.output_capacity_frames < frames) return false;
    const std::less<const float*> less;
    const auto overlaps = [&](const float* a, const float* b) {
        return less(a, b + frames) && less(b, a + frames);
    };
    for (unsigned c = 0; c < channels; ++c)
        if (!planes.input[c]) return false;
    for (unsigned i = 0; i < 2 * channels; ++i) {
        auto* dst = planes.outputs[i / channels][i % channels];
        if (!dst) return false;
        for (unsigned c = 0; c < channels; ++c)
            if (overlaps(dst, planes.input[c])) return false;
        for (unsigned j = 0; j < i; ++j)
            if (overlaps(dst, planes.outputs[j / channels][j % channels])) return false;
    }
    return true;
}

size_t read_planes(void* opaque, uint64_t start, size_t n, float* dst) {
    auto& host = *static_cast<Planar*>(opaque);
    for (size_t i = 0; i < n; ++i)
        for (unsigned c = 0; c < host.channels; ++c)
            dst[i * host.channels + c] = host.planes.input[c][start + i];
    return n;
}

int stage(void* opaque, uint64_t start, size_t n, const float* const* src, size_t roles) {
    auto& host = *static_cast<Planar*>(opaque);
    if (roles != 2 || start > host.frames || n > host.frames - start) return 1;
    for (size_t r = 0; r < roles; ++r)
        for (unsigned c = 0; c < host.channels; ++c) {
            float* dst = host.plane(r, c) + start;
            for (size_t i = 0; i < n; ++i) dst[i] = src[r][i * host.channels + c];
        }
    host.cancelled = host.progress && host.progress(host.user, start + n, host.frames);
    return 0;
}

int stopped(void* opaque) {
    return static_cast<Planar*>(opaque)->cancelled;
}
} // namespace

extern "C" int ostf_separation_planar_v1(
    const char* capability, const char* method, const ostf_pitch_span_v1* guide, size_t count,
    uint64_t origin, size_t frames, unsigned channels, unsigned rate, size_t block,
    const ostf_separation_planes_v1* planes, void* user, ostf_separation_progress_v1 progress,
    ostf_separation_result_v1* result) {
    if (!result) return OSTF_HPSS_INVALID;
    *result = {nullptr, OSTF_HPSS_INVALID, origin, frames, 0, channels, rate};
    if (!capability || !method) return result->status;
    const auto* info = ostf_separation_query_v1(capability, 0);
    const bool pitch = std::strcmp(capability, OSTF_SEPARATION_PITCH) == 0;
    if (!info || std::strcmp(method, info->method) || info->output_count != 2 ||
        (!pitch && std::strcmp(capability, OSTF_SEPARATION_COMPONENTS)))
        return result->status = OSTF_SEPARATION_UNSUPPORTED;
    result->info = info;
    if (!planes || !frames || origin > UINT64_MAX - frames || !rate || !block || block > 65536 ||
        (channels != 1 && channels != 2) || frames > SIZE_MAX / sizeof(float) / 2 / channels ||
        (pitch ? (!guide || !count || rate < 8000 || rate > 192000) : (guide || count)) ||
        !valid(*planes, frames, channels)) return result->status;
    if (progress && progress(user, 0, frames)) return result->status = OSTF_HPSS_CANCELLED;
    try {
        Planar host{*planes, frames, channels, user, progress,
                    std::unique_ptr<float[]>(new float[2 * frames * channels])};
        const int status = pitch
            ? ostf_separation_run_pitch_v1(guide, count, origin, frames, channels, rate, block,
                                            &host, read_planes, stage, stopped, result)
            : ostf_separation_run_v1(capability, method, origin, frames, channels, rate, block,
                                      &host, read_planes, stage, stopped, result);
        if (status) return status;
        // No further cancellation poll in the block engine after its last write.
        if (host.cancelled) return result->status = OSTF_HPSS_CANCELLED;
        if (result->accepted_frames != frames) return result->status = OSTF_HPSS_IO_ERROR;
        for (size_t r = 0; r < 2; ++r)
            for (unsigned c = 0; c < channels; ++c)
                std::copy_n(host.plane(r, c), frames, planes->outputs[r][c]);
        return OSTF_HPSS_OK;
    } catch (const std::bad_alloc&) {
        return result->status = OSTF_HPSS_NO_MEMORY;
    }
}
