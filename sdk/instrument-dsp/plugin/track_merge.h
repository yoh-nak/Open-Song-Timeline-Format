/* Host example only. No new DSP entry point or ABI. */
#ifndef OSTF_EXAMPLE_TRACK_MERGE_H
#define OSTF_EXAMPLE_TRACK_MERGE_H
#include "synth.h"

typedef struct {
    uint32_t channel; /* Host assignment, 0..15, unique in this rack. */
    const synth_event *events;
    uint32_t count;
} track_input;

typedef struct {
    synth_event events[256];
    uint32_t count;
} track_block;

/* Inputs and scratch must be disjoint. On failure discard this block.
   Keep assignments stable across calls. Ties follow track order then input order. */
static int merge_tracks(track_block *out, uint32_t frames,
                        const track_input *tracks, uint32_t count) {
    uint32_t cursor[16]={0}, channels=0, total=0;
    if (!out) return SYN_ARGUMENT;
    out->count=0;
    if (!frames || frames>4096 || count>16 || (count && !tracks)) return SYN_ARGUMENT;
    for (uint32_t i=0;i<count;++i) {
        const track_input *t=&tracks[i];
        if (t->channel>=16 || (channels & (1u<<t->channel)) ||
            (t->count && !t->events)) return SYN_ARGUMENT;
        channels|=1u<<t->channel;
        if (t->count>256-total) return SYN_FULL;
        total+=t->count;
        for (uint32_t j=0;j<t->count;++j) {
            const synth_event *e=&t->events[j];
            const unsigned op=e->status>>4;
            if (e->frame>=frames || (j && e->frame<t->events[j-1].frame) ||
                e->reserved || e->a>127 || e->b>127 ||
                (op!=8 && op!=9 && op!=11 && op!=12 && op!=14) ||
                (op==12 && e->b)) return SYN_MIDI;
        }
    }
    while (out->count<total) {
        uint32_t selected=count, earliest=frames;
        for (uint32_t i=0;i<count;++i) {
            const track_input *t=&tracks[i];
            if (cursor[i]<t->count && t->events[cursor[i]].frame<earliest) {
                earliest=t->events[cursor[i]].frame;
                selected=i;
            }
        }
        if (selected==count) return SYN_MIDI;
        const track_input *t=&tracks[selected];
        synth_event e=t->events[cursor[selected]++];
        e.status=(uint8_t)((e.status&0xf0u)|t->channel);
        out->events[out->count++]=e;
    }
    return SYN_OK;
}
#endif
