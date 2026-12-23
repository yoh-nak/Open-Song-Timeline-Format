// SPDX-License-Identifier: MIT
#include "duck_display.h"
#include <stdatomic.h>
#include <stdlib.h>

enum { full=2, writing=4 };
struct duck_display {
    atomic_uint state; // low bit: producer slot, full: unread data
    unsigned spare;    // exclusively owned by the display thread
    uint64_t segment;  // producer only
    duck_window slots[2];
};

int32_t duck_display_create(duck_display **out) {
    if (!out) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    *out=NULL;
    duck_display *d=calloc(1,sizeof *d);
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

void duck_display_destroy(duck_display *d) { free(d); }

void duck_display_reset(duck_display *d) {
    if (!d) return;
    d->spare=1;
    d->segment=0;
    atomic_store_explicit(&d->state,0,memory_order_relaxed);
}

static void start_window(duck_window *w, uint64_t segment) {
    *w=(duck_window){0};
    w->segment=segment;
    w->minimum_gain=w->final_gain=1;
}

void duck_display_begin_segment(duck_display *d) {
    if (!d) return;
    // Never reset the consumer's spare while it may be reading that slot.
    unsigned index=atomic_exchange_explicit(&d->state,writing,memory_order_acq_rel)&1u;
    start_window(&d->slots[index],++d->segment);
    atomic_store_explicit(&d->state,index|full,memory_order_release);
}

int32_t duck_display_publish(duck_display *d, const duck_meter *r) {
    if (!d || !r || !r->frames) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    // Withdraw our slot before modifying it. If the consumer already took
    // it, this exchange acquires the other slot instead. No retry on audio.
    unsigned previous=atomic_exchange_explicit(&d->state,writing,memory_order_acq_rel);
    unsigned index=previous&1u;
    duck_window *w=&d->slots[index];
    if (!(previous&full)) start_window(w,d->segment);
    ++w->blocks;
    w->frames+=r->frames;
    if (r->minimum_gain<w->minimum_gain) w->minimum_gain=r->minimum_gain;
    w->final_gain=r->final_gain;
    for (unsigned c=0;c<2;++c) {
        if (r->input_peak[c]>w->input_peak[c]) w->input_peak[c]=r->input_peak[c];
        if (r->output_peak[c]>w->output_peak[c]) w->output_peak[c]=r->output_peak[c];
    }
    atomic_store_explicit(&d->state,index|full,memory_order_release);
    return PORTABLE_DSP_C_OK;
}

int duck_display_take(duck_display *d, duck_window *out) {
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
