// SPDX-License-Identifier: MIT
#include "peak_display.h"
#include <stdatomic.h>
#include <stdlib.h>
#include <float.h>

enum { full=2, writing=4 };
struct peak_display {
    atomic_uint state; // low bit: producer slot, full: unread data
    unsigned spare;    // exclusively owned by the display thread
    uint64_t segment;  // producer only
    peak_window slots[2];
};

int32_t peak_display_create(peak_display **out) {
    if (!out) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    *out=NULL;
    peak_display *d=calloc(1,sizeof *d);
    if (!d) return PORTABLE_DSP_C_OUT_OF_MEMORY;
    atomic_init(&d->state,0);
    if (!atomic_is_lock_free(&d->state)) {
        free(d);
        return PORTABLE_DSP_C_INTERNAL_ERROR;
    }
    d->spare=1;
    *out=d;
    return PORTABLE_DSP_C_OK;
}

void peak_display_destroy(peak_display *d) { free(d); }

void peak_display_reset(peak_display *d) {
    if (!d) return;
    d->spare=1;
    d->segment=0;
    atomic_store_explicit(&d->state,0,memory_order_relaxed);
}

static void start_window(peak_window *w, uint64_t segment) {
    *w=(peak_window){0};
    w->segment=segment;
    w->min_gain=1;
}

void peak_display_begin_segment(peak_display *d) {
    if (!d) return;
    // Never reset the consumer's spare while it may be reading that slot.
    unsigned index=atomic_exchange_explicit(&d->state,writing,memory_order_acq_rel)&1u;
    start_window(&d->slots[index],++d->segment);
    atomic_store_explicit(&d->state,index|full,memory_order_release);
}

int32_t peak_display_publish(peak_display *d, const peak_output_meter *r) {
    if (!d || !r || !r->frames || r->frames>65536 || r->limited_frames>r->frames ||
        !(r->min_gain>=0 && r->min_gain<=1) ||
        !(r->after_peak>=0 && r->after_peak<=r->before_peak && r->before_peak<=FLT_MAX))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    // Withdraw our slot before modifying it. If the consumer already took
    // it, this exchange acquires the other slot instead. No retry on audio.
    unsigned previous=atomic_exchange_explicit(&d->state,writing,memory_order_acq_rel);
    unsigned index=previous&1u;
    peak_window *w=&d->slots[index];
    if (!(previous&full)) start_window(w,d->segment);
    ++w->blocks;
    w->frames+=r->frames;
    w->limited_frames+=r->limited_frames;
    if (r->min_gain<w->min_gain) w->min_gain=r->min_gain;
    if (r->before_peak>w->before_peak) w->before_peak=r->before_peak;
    if (r->after_peak>w->after_peak) w->after_peak=r->after_peak;
    atomic_store_explicit(&d->state,index|full,memory_order_release);
    return PORTABLE_DSP_C_OK;
}

int peak_display_take(peak_display *d, peak_window *out) {
    if (!d || !out) return 0;
    unsigned observed=atomic_load_explicit(&d->state,memory_order_relaxed);
    // Do not touch the payload before ownership transfers. A later
    // publication at the same index is equally valid and includes the peak.
    if (!(observed&full) || !atomic_compare_exchange_strong_explicit(
        &d->state,&observed,d->spare,memory_order_acq_rel,memory_order_relaxed)) return 0;
    d->spare=observed&1u;
    *out=d->slots[d->spare];
    return 1;
}
