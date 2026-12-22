// SPDX-License-Identifier: MIT
#include "ping_insert.h"
#include <stdlib.h>
#include <string.h>

enum { batch = 256, max_events = 16 };
struct ping_insert {
    portable_dsp_c_gain_smoother *wet;
    portable_dsp_c_delay *line;
    size_t maximum, cursor;
    int fault;
    float pending[2*batch];
    float *weights;
};

void ping_destroy(ping_insert *s) {
    if (!s) return;
    portable_dsp_c_delay_destroy(s->line);
    portable_dsp_c_gain_smoother_destroy(s->wet);
    free(s->weights);
    free(s);
}

int32_t ping_create(unsigned hz, size_t maximum, ping_insert **out) {
    if (!out) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    *out = NULL;
    if ((hz != 44100 && hz != 48000) || !maximum || maximum > 65536)
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (portable_dsp_c_abi_version() != PORTABLE_DSP_C_ABI_VERSION)
        return PORTABLE_DSP_C_INTERNAL_ERROR;
    ping_insert *s = calloc(1, sizeof *s);
    if (!s) return PORTABLE_DSP_C_OUT_OF_MEMORY;
    s->maximum = maximum;
    s->weights = calloc(maximum, sizeof(float));
    if (!s->weights) { ping_destroy(s); return PORTABLE_DSP_C_OUT_OF_MEMORY; }
    for (size_t i = 0; i < maximum; ++i) s->weights[i] = 1.f;
    int32_t rc = portable_dsp_c_gain_smoother_create(maximum, 1,
        maximum < max_events ? maximum : max_events, .5f, &s->wet);
    // The pending batch contributes exactly 256 frames to the wet path.
    if (!rc) rc = portable_dsp_c_delay_create(hz, batch, 2, (hz+4)/8-batch, &s->line);
    if (rc) { ping_destroy(s); return rc; }
    *out = s;
    return PORTABLE_DSP_C_OK;
}

int32_t ping_reset(ping_insert *s) {
    if (!s) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    s->fault = 1;
    int32_t rc = portable_dsp_c_gain_smoother_reset(s->wet, .5f);
    if (!rc) rc = portable_dsp_c_delay_reset(s->line);
    if (rc) return rc;
    memset(s->pending, 0, sizeof s->pending);
    s->cursor = 0;
    s->fault = 0;
    return PORTABLE_DSP_C_OK;
}

int32_t ping_process(ping_insert *s, float *audio, size_t frames, size_t samples,
                     const portable_dsp_c_gain_event *events, size_t count) {
    if (!s || frames > s->maximum || samples != 2*frames || (frames && !audio) ||
        count > max_events || count > frames || (count && !events))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (s->fault) return PORTABLE_DSP_C_INTERNAL_ERROR;
    if (!frames) return PORTABLE_DSP_C_OK;
    for (size_t i = 0; i < samples; ++i)
        if (!(audio[i] >= -1.f && audio[i] <= 1.f)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    for (size_t i = 0; i < count; ++i)
        if (!(events[i].linear_gain >= 0.f && events[i].linear_gain <= 1.f))
            return PORTABLE_DSP_C_INVALID_ARGUMENT;
    for (size_t i = 0; i < frames; ++i) s->weights[i] = 1.f;
    // The smoother validates all event offsets before advancing its history.
    int32_t rc = portable_dsp_c_gain_smoother_process(s->wet, s->weights, frames, frames, events, count);
    if (rc) return rc;
    for (size_t i = 0; i < frames; ++i) {
        float *pair = s->pending + 2*s->cursor;
        const float l = pair[1], r = pair[0], wet = s->weights[i];
        pair[0] = audio[2*i] + .5f*l;
        pair[1] = audio[2*i+1] + .5f*r;
        audio[2*i] = (1-wet)*audio[2*i] + wet*l;
        audio[2*i+1] = (1-wet)*audio[2*i+1] + wet*r;
        if (++s->cursor == batch) {
            rc = portable_dsp_c_delay_process(s->line, s->pending, batch, 2*batch);
            if (rc) { s->fault = 1; return rc; }
            s->cursor = 0;
        }
    }
    return PORTABLE_DSP_C_OK;
}
