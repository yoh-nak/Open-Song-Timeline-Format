// SPDX-License-Identifier: MIT
#include "peak_queue.h"
#include <stdatomic.h>
#include <stdlib.h>
#include <string.h>

typedef struct request {
    uint64_t id;
    uint32_t cap_frames;
    int32_t status;
    uint8_t data[PEAK_SETTINGS_BYTES];
} request;

struct peak_queue {
    atomic_uint head, tail;
    int tracked;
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
    atomic_store_explicit(&q->head,0,memory_order_relaxed);
    atomic_store_explicit(&q->tail,0,memory_order_relaxed);
}

void peak_queue_destroy(peak_queue *q) { free(q); }

int32_t peak_queue_submit(peak_queue *q, const uint8_t *data, size_t bytes,
                          uint32_t cap_frames, uint64_t id) {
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
    r->cap_frames=cap_frames;
    memcpy(r->data,data,bytes);
    atomic_store_explicit(&q->head,next,memory_order_release);
    return PORTABLE_DSP_C_OK;
}

int32_t peak_queue_apply_next(peak_queue *q, peak_insert *s, uint64_t *id) {
    if (!q || !s || !id) return PORTABLE_DSP_C_INVALID_ARGUMENT;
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
