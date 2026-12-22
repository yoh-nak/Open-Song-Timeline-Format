// SPDX-License-Identifier: MIT
#include "duck_insert.h"
#include <stdlib.h>

struct duck_insert {
    portable_dsp_c_compressor *compressor;
    size_t maximum;
    float *wet[2];
    float target, start;
    unsigned elapsed;
};

void duck_destroy(duck_insert *s) {
    if (!s) return;
    portable_dsp_c_compressor_destroy(s->compressor);
    free(s->wet[0]);
    free(s);
}

int32_t duck_create(unsigned hz, size_t maximum,
                    const portable_dsp_c_compressor_settings *settings,
                    float mix, duck_insert **out) {
    if (!out) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    *out = NULL;
    if (!settings || !maximum || maximum > 65536 || !(mix >= 0 && mix <= 1))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    duck_insert *s = calloc(1, sizeof *s);
    if (!s) return PORTABLE_DSP_C_OUT_OF_MEMORY;
    int32_t rc = portable_dsp_c_compressor_create_with_curve(
        hz, maximum, 2, maximum, settings, &s->compressor);
    if (rc) { free(s); return rc; }
    s->wet[0] = calloc(2*maximum, sizeof(float));
    if (!s->wet[0]) { duck_destroy(s); return PORTABLE_DSP_C_OUT_OF_MEMORY; }
    s->wet[1] = s->wet[0]+maximum;
    s->maximum = maximum;
    s->target = s->start = mix;
    s->elapsed = 64;
    *out = s;
    return PORTABLE_DSP_C_OK;
}

int32_t duck_reset(duck_insert *s) {
    if (!s) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    int32_t rc = portable_dsp_c_compressor_reset(s->compressor);
    if (!rc) s->elapsed = 64;
    return rc;
}

static float current(const duck_insert *s) {
    if (s->elapsed == 64) return s->target;
    return (s->start*(64-s->elapsed) + s->target*s->elapsed)/64.f;
}

int32_t duck_set_mix(duck_insert *s, float mix) {
    if (!s || !(mix >= 0 && mix <= 1)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (mix != s->target) {
        s->start = current(s);
        s->target = mix;
        s->elapsed = 0;
    }
    return PORTABLE_DSP_C_OK;
}

static int overlaps(const float *a, const float *b, size_t n) {
    uintptr_t x = (uintptr_t)a, y = (uintptr_t)b;
    return (x < y ? y-x : x-y) < n*sizeof(float);
}

int32_t duck_process(duck_insert *s, const float *const *in, float *const *out,
                     size_t frames, const float *const *key, size_t key_channels,
                     const portable_dsp_c_compressor_curve_event *events, size_t count) {
    if (!s || frames > s->maximum || count > frames || (count && !events) ||
        key_channels > 2 || (!key != !key_channels))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (!frames) return PORTABLE_DSP_C_OK;
    if (!in || !out || !in[0] || !in[1] || !out[0] || !out[1] ||
        overlaps(out[0],out[1],frames)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    // Validate caller routes before committing the compressor's private wet block.
    for (size_t c=0; c<2; ++c) {
        if (overlaps(out[c],in[1-c],frames) ||
            (out[c]!=in[c] && overlaps(out[c],in[c],frames)))
            return PORTABLE_DSP_C_INVALID_ARGUMENT;
        for (size_t j=0; j<key_channels; ++j)
            if (!key[j] || overlaps(out[c],key[j],frames))
                return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    int32_t rc = portable_dsp_c_compressor_process_sidechain_curve_planar(
        s->compressor, in, s->wet, frames, 2, key ? key : in,
        key ? key_channels : 2, events, count);
    if (rc) return rc;
    for (size_t i=0; i<frames; ++i) {
        if (s->elapsed < 64) ++s->elapsed;
        const double mix = current(s);
        for (size_t c=0; c<2; ++c) {
            const float dry = in[c][i];
            out[c][i] = mix == 0 ? dry : (float)((1-mix)*dry + mix*s->wet[c][i]);
        }
    }
    return PORTABLE_DSP_C_OK;
}
