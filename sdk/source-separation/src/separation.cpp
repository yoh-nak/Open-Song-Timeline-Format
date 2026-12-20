// SPDX-License-Identifier: MIT
#include "ostf_separation.h"
#include <cstring>

namespace {
#if defined(_WIN32)
constexpr auto os = "windows";
#elif defined(__APPLE__) && defined(__MACH__)
constexpr auto os = "darwin";
#elif defined(__linux__)
constexpr auto os = "linux";
#else
constexpr auto os = "other";
#endif
#if defined(_M_X64) || defined(__x86_64__)
constexpr auto arch = "x86_64";
#elif defined(_M_ARM64) || defined(__aarch64__)
constexpr auto arch = "arm64";
#else
constexpr auto arch = "other";
#endif

const char* const roles[] = {"harmonic", "percussive"};
const ostf_separation_info_v1 hpss = {
    OSTF_SEPARATION_COMPONENTS, "hpss", "2",
    nullptr, nullptr, nullptr, "MIT", "offline-cpu", os, arch,
    "windows-x86_64", "identity", 2, roles
};

const char* const pitch_roles[] = {"pitched-target", "residual"};
const ostf_separation_info_v1 pitch = {
    OSTF_SEPARATION_PITCH, "pitch-comb", "1",
    nullptr, nullptr, nullptr, "MIT", "offline-cpu", os, arch,
    "windows-x86_64", "identity", 2, pitch_roles
};

struct Host {
    void* user;
    ostf_hpss_read_v1 read;
    ostf_separation_write_v1 write;
    ostf_hpss_cancel_v1 cancel;
};

size_t read_block(void* opaque, uint64_t start, size_t frames, float* dst) {
    auto& host = *static_cast<Host*>(opaque);
    return host.read(host.user, start, frames, dst);
}

int write_block(void* opaque, uint64_t start, size_t frames, const float* h, const float* p) {
    auto& host = *static_cast<Host*>(opaque);
    const float* outputs[] = {h, p};
    return host.write(host.user, start, frames, outputs, hpss.output_count);
}

int cancelled(void* opaque) {
    auto& host = *static_cast<Host*>(opaque);
    return host.cancel(host.user);
}
} // namespace

extern "C" const ostf_separation_info_v1* ostf_separation_query_v1(
    const char* capability, size_t index) {
    if (!capability || index != 0) return nullptr;
    if (std::strcmp(capability, hpss.capability) == 0) return &hpss;
    return std::strcmp(capability, pitch.capability) == 0 ? &pitch : nullptr;
}

extern "C" int ostf_separation_run_v1(
    const char* capability, const char* method, uint64_t input_start, uint64_t frames,
    unsigned channels, unsigned rate, size_t block, void* user, ostf_hpss_read_v1 read_pcm,
    ostf_separation_write_v1 write_pcm, ostf_hpss_cancel_v1 cancel,
    ostf_separation_result_v1* result) {
    if (!result) return OSTF_HPSS_INVALID;
    *result = {nullptr, OSTF_HPSS_INVALID, input_start, frames, 0, channels, rate};
    if (!capability || !method) return result->status;
    const auto* info = ostf_separation_query_v1(capability, 0);
    if (info != &hpss || std::strcmp(method, info->method) != 0) {
        result->status = OSTF_SEPARATION_UNSUPPORTED;
        return result->status;
    }
    result->info = info;
    if (!read_pcm || !write_pcm || frames > UINT64_MAX - input_start) return result->status;

    Host host{user, read_pcm, write_pcm, cancel};
    uint64_t accepted = 0;
    const int status = ostf_hpss_blocks_v1(frames, channels, rate, block, &host,
                                            read_block, write_block, cancel ? cancelled : nullptr,
                                            &accepted);
    result->accepted_frames = accepted;
    result->status = status;
    return status;
}
