// SPDX-License-Identifier: MIT
#ifndef OSTF_EXAMPLE_DUCK_DISPLAY_H
#define OSTF_EXAMPLE_DUCK_DISPLAY_H
#include "duck_insert.h"
#ifdef __cplusplus
extern "C" {
#endif

typedef struct duck_display duck_display;
typedef struct duck_window {
    uint64_t blocks, frames, segment;
    float minimum_gain, final_gain;
    float input_peak[2], output_peak[2];
} duck_window;

/* Create off audio. Reset/destroy only when both owners are stopped. */
int32_t duck_display_create(duck_display **out);
void duck_display_reset(duck_display *d);
void duck_display_destroy(duck_display *d);
/* Producer only, between calls, after a successful transport change.
   Discard unread peaks and publish a clear marker. The consumer can stay
   active. An already acquired copy belongs to the previous segment. */
void duck_display_begin_segment(duck_display *d);
/* One producer. Call once per successful nonempty block with its reading. */
int32_t duck_display_publish(duck_display *d, const duck_meter *reading);
/* One consumer. 1 consumes a window (zero blocks = clear the display),
   including the new segment number even if the marker merged with audio.
   0 leaves out untouched (empty, busy
   or invalid pointer). Poll at the next display tick, never spin. */
int duck_display_take(duck_display *d, duck_window *out);
#ifdef __cplusplus
}
#endif
#endif
