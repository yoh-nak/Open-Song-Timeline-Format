// SPDX-License-Identifier: MIT
// Example module boundary only. The host supplies a non-real-time worker.
#include <ostf_separation.h>

#ifdef _WIN32
__declspec(dllexport)
#endif
int render_clip(const char *capability, const ostf_pitch_span_v1 *guide, size_t count,
                uint64_t origin, size_t frames, unsigned channels, unsigned rate,
                const ostf_separation_planes_v1 *planes, void *user,
                ostf_separation_progress_v1 progress, ostf_separation_result_v1 *result) {
    const ostf_separation_info_v1 *info = ostf_separation_query_v1(capability, 0);
    if (!info) return OSTF_SEPARATION_UNSUPPORTED;
    return ostf_separation_planar_v1(capability, info->method, guide, count,
                                     origin, frames, channels, rate, 4093,
                                     planes, user, progress, result);
}
