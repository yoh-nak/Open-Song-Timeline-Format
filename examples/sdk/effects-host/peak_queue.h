// SPDX-License-Identifier: MIT
#ifndef OSTF_EXAMPLE_PEAK_QUEUE_H
#define OSTF_EXAMPLE_PEAK_QUEUE_H
#include "peak_insert.h"
#ifdef __cplusplus
extern "C" {
#endif

#define PEAK_QUEUE_CAPACITY 64
typedef struct peak_queue peak_queue;
/* Off audio. Both owners must be stopped for reset or destruction. */
int32_t peak_queue_create(peak_queue **out);
/* Opt-in results. Pending requests plus unread results share 64 slots.
   Only the submitting thread may poll. Reset discards both kinds. */
int32_t peak_queue_create_tracked(peak_queue **out);
typedef struct peak_queue_result {
    uint64_t id;
    int32_t status;
} peak_queue_result;
/* OK with id=0 means no result yet. A nonzero id carries the original
   apply status, even on rejection. Invalid arguments or an untracked
   queue return INVALID_ARGUMENT without consuming or writing a result. */
int32_t peak_queue_poll(peak_queue *q, peak_queue_result *out);
/* Scheduled queues always track results. Absolute processing frames must
   increase strictly within each segment. Submit before the audio owner
   plans the containing span. Never mix scheduled and immediate APIs. */
#define PEAK_QUEUE_LATE (-INT32_C(1))
typedef struct peak_queue_span {
    size_t frames, expired;
    uint64_t id;
    int32_t status;
} peak_queue_span;
int32_t peak_queue_create_scheduled(peak_queue **out);
int32_t peak_queue_submit_at(peak_queue *q, const uint8_t *data, size_t bytes,
                             uint32_t cap_frames, uint64_t id, uint64_t frame);
/* Processing owner, immediately before rendering a nonempty span.
   Expire past requests, apply at most one due now, then render out->frames
   before calling again. Poll returns PEAK_QUEUE_LATE for expired IDs. */
int32_t peak_queue_plan_span(peak_queue *q, peak_insert *s, uint64_t frame,
                             size_t available, peak_queue_span *out);
/* Segment zero is the original schedule. Each owner advances its own
   segment monotonically. Higher segments may restart the frame clock.
   Limit available to the current segment. Older pending requests report
   CANCELED via poll, separate from span.expired. Future segments wait.
   Does not reset DSP history or retract already planned changes. */
#define PEAK_QUEUE_CANCELED (-INT32_C(2))
int32_t peak_queue_submit_segment(peak_queue *q, const uint8_t *data, size_t bytes,
                                  uint32_t cap_frames, uint64_t id,
                                  uint64_t segment, uint64_t frame);
int32_t peak_queue_plan_segment(peak_queue *q, peak_insert *s, uint64_t segment,
                                uint64_t frame, size_t available, peak_queue_span *out);
void peak_queue_reset(peak_queue *q);
void peak_queue_destroy(peak_queue *q);
/* One producer. Copy one PKL1 record and a nonzero caller ID. Full returns
   RESOURCE_LIMIT without overwriting anything. Acceptance means queued
   only. Content and runtime compatibility are checked on consumption. */
int32_t peak_queue_submit(peak_queue *q, const uint8_t *data, size_t bytes,
                          uint32_t cap_frames, uint64_t id);
/* One processing owner between calls. OK and id=0 means empty. A nonzero
   id identifies the consumed request even when peak_apply_settings fails.
   Invalid pointers leave the queue and destination untouched. */
int32_t peak_queue_apply_next(peak_queue *q, peak_insert *s, uint64_t *id);
#ifdef __cplusplus
}
#endif
#endif
