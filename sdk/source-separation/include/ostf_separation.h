// SPDX-License-Identifier: MIT
#ifndef OSTF_SEPARATION_H
#define OSTF_SEPARATION_H

#include "ostf_hpss.h"

#ifdef __cplusplus
extern "C" {
#endif

#define OSTF_SEPARATION_COMPONENTS "harmonic-percussive"
#define OSTF_SEPARATION_STEMS "instrument-stems"
enum { OSTF_SEPARATION_UNSUPPORTED = 5 };

// Immutable, library-owned metadata, valid until the library is unloaded.
// NULL model fields mean no learned model. Licenses never cover user audio.
typedef struct {
    const char *capability;
    const char *method;
    const char *method_version;
    const char *model;
    const char *model_version;
    const char *model_license;
    const char *code_license;
    const char *runtime;
    const char *build_os;
    const char *build_arch;
    const char *verified_platform;
    const char *frame_mapping;
    size_t output_count;
    const char *const *roles;
} ostf_separation_info_v1;

// Enumerate each capability from zero. NULL means no method at this index.
// A method in one capability never satisfies a request for another.
const ostf_separation_info_v1 *ostf_separation_query_v1(const char *capability, size_t index);

// Input and accepted output ranges are half-open. Each output frame i maps
// to input_start + i. All roles share the same sample clock and length.
typedef struct {
    const ostf_separation_info_v1 *info;
    int status;
    uint64_t input_start;
    uint64_t input_frames;
    uint64_t accepted_frames;
    unsigned channels;
    unsigned sample_rate_hz;
} ostf_separation_result_v1;

// Clip-relative offsets for both callbacks. Return zero to accept all roles
// together. Copy temporary PCM before returning. Do not throw across this ABI.
typedef int (*ostf_separation_write_v1)(void *user, uint64_t start, size_t frames,
                                        const float *const *outputs, size_t output_count);

// Offline. Stage writes privately. Commit only on status zero. On failure
// accepted_frames describes a discarded prefix, never a complete separation.
int ostf_separation_run_v1(const char *capability, const char *method,
                           uint64_t input_start, uint64_t frames, unsigned channels,
                           unsigned sample_rate_hz, size_t block_frames, void *user,
                           ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                           ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);

#define OSTF_SEPARATION_PITCH "pitch-guided"

// Ordered, non-overlapping half-open spans relative to the first input frame.
// One fundamental per span. Supply at least six periods per note.
typedef struct {
    uint64_t start_frame;
    uint64_t frames;
    double frequency_hz;
} ostf_pitch_span_v1;

// Offline pitch-comb/1. Reads may overlap. Both outputs keep the input clock.
// Outside spans, pitched-target is silent and residual equals the input.
// Guide storage must remain valid and unchanged throughout this call.
int ostf_separation_run_pitch_v1(const ostf_pitch_span_v1 *guide, size_t count,
                                 uint64_t input_start, uint64_t frames, unsigned channels,
                                 unsigned sample_rate_hz, size_t block_frames, void *user,
                                 ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                                 ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);

// Offline worker bridge for host-owned, contiguous planar float PCM.
// Supply one input and two output planes per active channel. Output indices
// are [role][channel] in query order. Each input has frames samples, each
// output has at least output_capacity_frames samples. No output may overlap
// another output or the input. Keep all buffers and descriptors stable and
// exclusive until return. Inactive channel slots are ignored.
typedef struct {
    const float *input[2];
    float *outputs[2][2];
    size_t output_capacity_frames;
} ostf_separation_planes_v1;

// Called on the calling thread at zero and after each staged block. Nonzero
// cancels, even at total. Do not throw or read staged output from a callback.
typedef int (*ostf_separation_progress_v1)(void *user, uint64_t staged, uint64_t total);

// HPSS requires NULL/0 guide. Pitch-comb requires a nonempty guide. The
// caller owns the worker thread. Outputs remain untouched on any failure,
// including late cancellation. accepted_frames counts staged frames only.
// Requires scratch for both complete outputs. Use the callback APIs for
// bounded-memory processing. Never call from a real-time audio callback.
int ostf_separation_planar_v1(const char *capability, const char *method,
                              const ostf_pitch_span_v1 *guide, size_t count,
                              uint64_t input_start, size_t frames, unsigned channels,
                              unsigned sample_rate_hz, size_t block_frames,
                              const ostf_separation_planes_v1 *planes, void *user,
                              ostf_separation_progress_v1 progress, ostf_separation_result_v1 *result);

#ifdef __cplusplus
}
#endif
#endif
