// SPDX-License-Identifier: MIT
#ifndef OSTF_EXAMPLE_PEAK_DISPLAY_H
#define OSTF_EXAMPLE_PEAK_DISPLAY_H
#include "peak_insert.h"
#ifdef __cplusplus
extern "C" {
#endif

typedef struct peak_display peak_display;
typedef struct peak_window {
    uint64_t blocks, frames, segment;
    uint64_t limited_frames;
    float before_peak, after_peak;
    double min_gain;
} peak_window;

/* Create off audio. Reset/destroy only when both owners are stopped. */
int32_t peak_display_create(peak_display **out);
void peak_display_reset(peak_display *d);
void peak_display_destroy(peak_display *d);
/* Producer only, between calls, after a successful transport change.
   Discard unread peaks and publish a clear marker. The consumer can stay
   active. An already acquired copy belongs to the previous segment. */
void peak_display_begin_segment(peak_display *d);
/* One producer. Call once per successful nonempty block with its reading.
   Counters are unsigned 64-bit totals since the previous take or segment. */
int32_t peak_display_publish(peak_display *d, const peak_output_meter *reading);
/* One consumer. 1 consumes a window (zero blocks = clear the display),
   including the new segment number even if the marker merged with audio.
   0 leaves out untouched (empty, busy
   or invalid pointer). Poll at the next display tick, never spin. */
int peak_display_take(peak_display *d, peak_window *out);
#ifdef __cplusplus
}
#endif
#endif
