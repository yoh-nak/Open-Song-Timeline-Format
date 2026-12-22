/* SPDX-License-Identifier: MIT */
#ifndef OSTF_RUST_SCORE_H
#define OSTF_RUST_SCORE_H
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif

#define OSTF_RUST_SCORE_OK INT32_C(0)
#define OSTF_RUST_SCORE_BUFFER_TOO_SMALL INT32_C(1)
#define OSTF_RUST_SCORE_INVALID_ARGUMENT INT32_C(2)
#define OSTF_RUST_SCORE_RESOURCE_LIMIT INT32_C(3)
#define OSTF_RUST_SCORE_REJECTED INT32_C(4)
#define OSTF_RUST_SCORE_INTERNAL_ERROR INT32_C(5)

uint32_t ostf_rust_score_abi_version(void);

/* Limits are in bytes. max_source_bytes must be at most 2,000,000.
   Nonempty spans must be valid. Input, writable output and the aligned required
   slot must be disjoint. A null output with zero capacity queries the length.
   On OK or BUFFER_TOO_SMALL, required is the UTF-8 byte count, without a
   terminating NUL. Only OK writes output; other errors leave both outputs
   unchanged. An empty title returns OK and zero length. */
int32_t ostf_rust_score_title_v1(const uint8_t* source, uint64_t source_size,
    uint64_t max_source_bytes, uint8_t* output, uint64_t capacity, uint64_t* required);

#ifdef __cplusplus
}
#endif
#endif
