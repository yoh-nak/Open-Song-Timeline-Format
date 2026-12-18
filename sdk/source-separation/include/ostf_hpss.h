// SPDX-License-Identifier: MIT
#ifndef OSTF_HPSS_H
#define OSTF_HPSS_H
#include <stddef.h>
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif
enum { OSTF_HPSS_OK = 0, OSTF_HPSS_INVALID = 1, OSTF_HPSS_NO_MEMORY = 2,
       OSTF_HPSS_CANCELLED = 3, OSTF_HPSS_IO_ERROR = 4 };
// Offline only. Three disjoint interleaved buffers, each frames * channels
// floats. Finite input in [-1,1]. No clipping. Errors leave outputs intact.
int ostf_hpss_v1(const float *input, size_t frames, unsigned channels,
                 unsigned sample_rate_hz, float *harmonic, float *percussive);

// Enumerate from zero until NULL. Strings belong to the library. An unknown
// method or a role past the last output also returns NULL.
const char *ostf_separation_method_v1(size_t index);
const char *ostf_separation_role_v1(const char *method, size_t output);

// Reads may overlap. Return the exact frame count, or a short count on error.
// Writes must accept both buffers atomically (0 = accepted). Buffer lifetime
// ends when the callback returns. Use frame offsets, not interleaved indices.
typedef size_t (*ostf_hpss_read_v1)(void *, uint64_t start, size_t frames, float *input);
typedef int (*ostf_hpss_write_v1)(void *, uint64_t start, size_t frames,
                                  const float *harmonic, const float *percussive);
typedef int (*ostf_hpss_cancel_v1)(void *); // optional, nonzero requests stop

// Offline random-access PCM. block_frames: 1..65536. The required counter
// reports the accepted prefix on every return. Discard partial jobs on error.
int ostf_hpss_blocks_v1(uint64_t frames, unsigned channels, unsigned sample_rate_hz,
                        size_t block_frames, void *user, ostf_hpss_read_v1 read_pcm,
                        ostf_hpss_write_v1 write_pcm, ostf_hpss_cancel_v1 cancel,
                        uint64_t *written_frames);
#ifdef __cplusplus
}
#endif
#endif
