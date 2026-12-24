// SPDX-License-Identifier: MIT
#include "peak_queue.h"
#include <stdatomic.h>
#include <stdlib.h>
#include <string.h>

typedef struct request {
    uint64_t id, frame, segment;
    uint32_t cap_frames;
    int32_t status;
    uint8_t data[PEAK_SETTINGS_BYTES];
} request;

struct peak_queue {
    atomic_uint head, tail;
    int tracked, scheduled;
    int has_frame; // submission owner only
    uint64_t last_frame, last_segment; // submission owner
    uint64_t active_segment; // processing owner
    unsigned next_result; // only the submitting thread accesses this cursor
    request slots[PEAK_QUEUE_CAPACITY+1]; // one empty slot distinguishes full
};

static unsigned next_slot(unsigned i) {
    return i==PEAK_QUEUE_CAPACITY ? 0 : i+1;
}

int32_t peak_queue_create(peak_queue **out) {
    if (!out) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    *out=NULL;
    peak_queue *q=calloc(1,sizeof *q);
    if (!q) return PORTABLE_DSP_C_OUT_OF_MEMORY;
    atomic_init(&q->head,0);
    atomic_init(&q->tail,0);
    if (!atomic_is_lock_free(&q->head) || !atomic_is_lock_free(&q->tail)) {
        free(q);
        return PORTABLE_DSP_C_INTERNAL_ERROR;
    }
    *out=q;
    return PORTABLE_DSP_C_OK;
}

int32_t peak_queue_create_tracked(peak_queue **out) {
    int32_t rc=peak_queue_create(out);
    if (!rc) (*out)->tracked=1;
    return rc;
}

int32_t peak_queue_create_scheduled(peak_queue **out) {
    int32_t rc=peak_queue_create_tracked(out);
    if (!rc) (*out)->scheduled=1;
    return rc;
}

int32_t peak_queue_poll(peak_queue *q, peak_queue_result *out) {
    if (!q || !q->tracked || !out) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    const unsigned index=q->next_result;
    if (index==atomic_load_explicit(&q->tail,memory_order_acquire)) {
        *out=(peak_queue_result){0,PORTABLE_DSP_C_OK};
        return PORTABLE_DSP_C_OK;
    }
    const request *r=&q->slots[index];
    *out=(peak_queue_result){r->id,r->status};
    q->next_result=next_slot(index);
    return PORTABLE_DSP_C_OK;
}

void peak_queue_reset(peak_queue *q) {
    if (!q) return;
    q->next_result=0;
    q->has_frame=0;
    q->last_segment=q->active_segment=0;
    atomic_store_explicit(&q->head,0,memory_order_relaxed);
    atomic_store_explicit(&q->tail,0,memory_order_relaxed);
}

void peak_queue_destroy(peak_queue *q) { free(q); }

static int32_t submit(peak_queue *q, const uint8_t *data, size_t bytes,
                      uint32_t cap_frames, uint64_t id, uint64_t segment, uint64_t frame) {
    if (!q || !data || bytes!=PEAK_SETTINGS_BYTES || !id)
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    const unsigned head=atomic_load_explicit(&q->head,memory_order_relaxed);
    const unsigned next=next_slot(head);
    // Tracked slots remain reserved until the controller reads the result.
    const unsigned free_boundary=q->tracked ? q->next_result :
        atomic_load_explicit(&q->tail,memory_order_acquire);
    if (next==free_boundary)
        return PORTABLE_DSP_C_RESOURCE_LIMIT;
    request *r=&q->slots[head];
    r->id=id;
    r->frame=frame;
    r->segment=segment;
    if (q->scheduled) {
        q->last_frame=frame;
        q->last_segment=segment;
        q->has_frame=1;
    }
    r->cap_frames=cap_frames;
    memcpy(r->data,data,bytes);
    atomic_store_explicit(&q->head,next,memory_order_release);
    return PORTABLE_DSP_C_OK;
}

int32_t peak_queue_submit(peak_queue *q, const uint8_t *data, size_t bytes,
                          uint32_t cap_frames, uint64_t id) {
    if (!q || q->scheduled) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return submit(q,data,bytes,cap_frames,id,0,0);
}

int32_t peak_queue_submit_at(peak_queue *q, const uint8_t *data, size_t bytes,
                             uint32_t cap_frames, uint64_t id, uint64_t frame) {
    return peak_queue_submit_segment(q,data,bytes,cap_frames,id,0,frame);
}

int32_t peak_queue_submit_segment(peak_queue *q, const uint8_t *data, size_t bytes,
                                  uint32_t cap_frames, uint64_t id,
                                  uint64_t segment, uint64_t frame) {
    if (!q || !q->scheduled || segment<q->last_segment ||
        (segment==q->last_segment && q->has_frame && frame<=q->last_frame))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return submit(q,data,bytes,cap_frames,id,segment,frame);
}

int32_t peak_queue_apply_next(peak_queue *q, peak_insert *s, uint64_t *id) {
    if (!q || q->scheduled || !s || !id) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    const unsigned tail=atomic_load_explicit(&q->tail,memory_order_relaxed);
    if (tail==atomic_load_explicit(&q->head,memory_order_acquire)) {
        *id=0;
        return PORTABLE_DSP_C_OK;
    }
    request *r=&q->slots[tail];
    *id=r->id;
    const int32_t rc=peak_apply_settings(s,r->data,sizeof r->data,r->cap_frames);
    // Release the completed slot to the controller without ever waiting.
    if (q->tracked) r->status=rc;
    atomic_store_explicit(&q->tail,next_slot(tail),memory_order_release);
    return rc;
}

int32_t peak_queue_plan_span(peak_queue *q, peak_insert *s, uint64_t frame,
                             size_t available, peak_queue_span *out) {
    return peak_queue_plan_segment(q,s,0,frame,available,out);
}

int32_t peak_queue_plan_segment(peak_queue *q, peak_insert *s, uint64_t segment,
                                uint64_t frame, size_t available, peak_queue_span *out) {
    if (!q || !q->scheduled || !s || !out || !available || available-1>UINT64_MAX-frame ||
        segment<q->active_segment)
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    q->active_segment=segment;
    peak_queue_span span={available,0,0,PORTABLE_DSP_C_OK};
    unsigned tail=atomic_load_explicit(&q->tail,memory_order_relaxed);
    const unsigned start=tail;
    // Snapshot once. Even with concurrent submissions, visit at most 64
    // slots and publish all completed results in one release operation.
    const unsigned head=atomic_load_explicit(&q->head,memory_order_acquire);
    while (tail!=head) {
        request *r=&q->slots[tail];
        if (r->segment>segment) break;
        if (r->segment<segment) {
            r->status=PEAK_QUEUE_CANCELED;
            tail=next_slot(tail);
            continue;
        }
        if (r->frame>frame) {
            const uint64_t distance=r->frame-frame;
            if (distance<span.frames) span.frames=(size_t)distance;
            break;
        }
        if (r->frame<frame) {
            r->status=PEAK_QUEUE_LATE;
            ++span.expired;
        } else {
            span.id=r->id;
            span.status=peak_apply_settings(s,r->data,sizeof r->data,r->cap_frames);
            r->status=span.status;
        }
        tail=next_slot(tail);
    }
    if (tail!=start) atomic_store_explicit(&q->tail,tail,memory_order_release);
    *out=span;
    return PORTABLE_DSP_C_OK;
}
