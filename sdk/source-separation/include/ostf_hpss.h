// SPDX-License-Identifier: MIT
#ifndef OSTF_HPSS_H
#define OSTF_HPSS_H
#include <stddef.h>
#ifdef __cplusplus
extern "C" {
#endif
enum { OSTF_HPSS_OK = 0, OSTF_HPSS_INVALID = 1, OSTF_HPSS_NO_MEMORY = 2 };
// Offline only. Three disjoint interleaved buffers, each frames * channels
// floats. Finite input in [-1,1]. No clipping. Errors leave outputs intact.
int ostf_hpss_v1(const float *input, size_t frames, unsigned channels,
                 unsigned sample_rate_hz, float *harmonic, float *percussive);
#ifdef __cplusplus
}
#endif
#endif
