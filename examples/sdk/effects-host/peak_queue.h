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
