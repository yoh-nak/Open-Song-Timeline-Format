// SPDX-License-Identifier: MIT
#include "ping_insert.h"
#include <stdlib.h>
#include <string.h>

enum { batch = 256, max_events = 16 };
struct ping_insert {
    portable_dsp_c_gain_smoother *wet;
    portable_dsp_c_delay *line;
    unsigned hz;
    size_t maximum, cursor;
    int fault;
    ping_settings targets;
    unsigned active_steps;
    float pending[2][batch];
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
    s->targets.wet = .5f;
    s->active_steps = 64;
    s->hz = hz;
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

int32_t ping_get_settings(const ping_insert *s, ping_settings *out) {
    if (!s || !out) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (s->fault) return PORTABLE_DSP_C_INTERNAL_ERROR;
    *out = s->targets;
    return PORTABLE_DSP_C_OK;
}

int32_t ping_set_bypass(ping_insert *s, int bypass) {
    if (!s || (bypass != 0 && bypass != 1)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (s->fault) return PORTABLE_DSP_C_INTERNAL_ERROR;
    s->targets.bypass = bypass;
    return PORTABLE_DSP_C_OK;
}

int32_t ping_reset(ping_insert *s) {
    return ping_restore_stopped(s, (ping_settings){.5f, 0});
}

int32_t ping_restore_stopped(ping_insert *s, ping_settings settings) {
    if (!s || !(settings.wet >= 0.f && settings.wet <= 1.f) ||
        (settings.bypass != 0 && settings.bypass != 1))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    s->fault = 1;
    int32_t rc = portable_dsp_c_gain_smoother_reset(s->wet, settings.wet);
    if (!rc) rc = portable_dsp_c_delay_reset(s->line);
    if (rc) return rc;
    memset(s->pending, 0, sizeof s->pending);
    s->cursor = 0;
    s->targets = settings;
    s->active_steps = settings.bypass ? 0 : 64;
    s->fault = 0;
    return PORTABLE_DSP_C_OK;
}

// Both layouts share the same pending planes, cursor and ABI handles.
static int32_t process(ping_insert *s, const float *left, const float *right,
                       float *out_l, float *out_r, size_t stride, size_t frames,
                       const portable_dsp_c_gain_event *events, size_t count) {
    if (count > max_events || count > frames || (count && !events))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (s->fault) return PORTABLE_DSP_C_INTERNAL_ERROR;
    if (!frames) return PORTABLE_DSP_C_OK;
    for (size_t i = 0; i < frames; ++i) {
        const float l = left[stride*i], r = right[stride*i];
        if (!(l >= -1.f && l <= 1.f && r >= -1.f && r <= 1.f))
            return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    for (size_t i = 0; i < count; ++i)
        if (!(events[i].linear_gain >= 0.f && events[i].linear_gain <= 1.f))
            return PORTABLE_DSP_C_INVALID_ARGUMENT;
    for (size_t i = 0; i < frames; ++i) s->weights[i] = 1.f;
    const float *control[] = {s->weights};
    int32_t rc = portable_dsp_c_gain_smoother_process_planar(
        s->wet, control, &s->weights, frames, 1, events, count);
    if (rc) return rc;
    if (count) s->targets.wet = events[count-1].linear_gain;
    for (size_t i = 0; i < frames; ++i) {
        const float dry_l = left[stride*i], dry_r = right[stride*i];
        const float l = s->pending[1][s->cursor], r = s->pending[0][s->cursor];
        // Integer steps keep reversal and end points independent of partitioning.
        if (s->targets.bypass) {
            if (s->active_steps) --s->active_steps;
        } else if (s->active_steps < 64) ++s->active_steps;
        const float wet = s->weights[i] * (s->active_steps / 64.f);
        s->pending[0][s->cursor] = dry_l + .5f*l;
        s->pending[1][s->cursor] = dry_r + .5f*r;
        out_l[stride*i] = s->active_steps ? (1-wet)*dry_l + wet*l : dry_l;
        out_r[stride*i] = s->active_steps ? (1-wet)*dry_r + wet*r : dry_r;
        if (++s->cursor == batch) {
            const float *in[] = {s->pending[0], s->pending[1]};
            float *out[] = {s->pending[0], s->pending[1]};
            rc = portable_dsp_c_delay_process_planar(s->line, in, out, batch, 2);
            if (rc) { s->fault = 1; return rc; }
            s->cursor = 0;
        }
    }
    return PORTABLE_DSP_C_OK;
}

int32_t ping_process(ping_insert *s, float *audio, size_t frames, size_t samples,
                     const portable_dsp_c_gain_event *events, size_t count) {
    if (!s || frames > s->maximum || samples != 2*frames || (frames && !audio))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    float *right = frames ? audio+1 : NULL;
    return process(s, audio, right, audio, right, 2, frames, events, count);
}

static int overlaps(const float *a, const float *b, size_t frames) {
    const uintptr_t x = (uintptr_t)a, y = (uintptr_t)b;
    return (x > y ? x-y : y-x) < frames*sizeof(float);
}

static int32_t packet(ping_insert *s, const float *const *inputs, float *const *outputs,
                      size_t frames, size_t stride, const portable_dsp_c_gain_event *events,
                      size_t count) {
    if (frames <= s->maximum && count <= max_events)
        return process(s, inputs[0], inputs[1], outputs[0], outputs[1], stride, frames, events, count);
    // Check the entire event list before touching the first slice. Later
    // events must stay readable until all outputs are complete.
    if (count > frames || (count && !events)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    const size_t spans = stride == 2 ? 1 : 2;
    for (size_t c=0; count && c<spans; ++c) {
        const uintptr_t a = (uintptr_t)events, b = (uintptr_t)outputs[c];
        if (a <= b ? b-a < count*sizeof(*events) : a-b < frames*stride*sizeof(float))
            return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    for (size_t i=0; i<count; ++i) {
        if (events[i].frame_offset >= frames ||
            (i && events[i-1].frame_offset >= events[i].frame_offset) ||
            !(events[i].linear_gain >= 0.f && events[i].linear_gain <= 1.f))
            return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    for (size_t c=0; c<2; ++c)
        for (size_t i=0; i<frames; ++i)
            if (!(inputs[c][stride*i] >= -1.f && inputs[c][stride*i] <= 1.f))
                return PORTABLE_DSP_C_INVALID_ARGUMENT;
    size_t next = 0;
    for (size_t pos=0; pos<frames; ) {
        size_t n = frames-pos < s->maximum ? frames-pos : s->maximum;
        // The next slice owns the 17th event, including its first ramp step.
        if (count-next > max_events && events[next+max_events].frame_offset < pos+n)
            n = events[next+max_events].frame_offset-pos;
        portable_dsp_c_gain_event local[max_events];
        size_t used = 0;
        while (next<count && events[next].frame_offset < pos+n) {
            local[used] = events[next++];
            local[used++].frame_offset -= pos;
        }
        int32_t rc = process(s, inputs[0]+stride*pos, inputs[1]+stride*pos, outputs[0]+stride*pos, outputs[1]+stride*pos,
                             stride, n, local, used);
        if (rc) return rc;
        pos += n;
    }
    return PORTABLE_DSP_C_OK;
}

int32_t ping_process_packet(ping_insert *s, float *audio, size_t frames, size_t samples,
                            const portable_dsp_c_gain_event *events, size_t count) {
    if (!s || frames > 65536 || samples != 2*frames || (frames && !audio))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (!frames) return ping_process(s, NULL, 0, 0, events, count);
    const float *inputs[] = {audio, audio+1};
    float *outputs[] = {audio, audio+1};
    return packet(s, inputs, outputs, frames, 2, events, count);
}

int32_t ping_process_planar_packet(ping_insert *s, const float *const *inputs,
                            float *const *outputs, size_t frames, size_t channels,
                            const portable_dsp_c_gain_event *events, size_t count) {
    if (!s || channels != 2 || frames > 65536)
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (!frames) return ping_process(s, NULL, 0, 0, events, count);
    if (!inputs || !outputs || !inputs[0] || !inputs[1] || !outputs[0] || !outputs[1] ||
        overlaps(outputs[0], outputs[1], frames))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    for (size_t c = 0; c < 2; ++c) {
        if (overlaps(outputs[c], inputs[1-c], frames) ||
            (outputs[c] != inputs[c] && overlaps(outputs[c], inputs[c], frames)))
            return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    return packet(s, inputs, outputs, frames, 1, events, count);
}

int32_t ping_process_planar(ping_insert *s, const float *const *inputs,
                            float *const *outputs, size_t frames, size_t channels,
                            const portable_dsp_c_gain_event *events, size_t count) {
    if (!s || frames > s->maximum || count > max_events) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return ping_process_planar_packet(s, inputs, outputs, frames, channels, events, count);
}

int32_t ping_seek_stopped(ping_insert *active, ping_insert *spare,
                          const float *const *inputs, size_t length, size_t target,
                          const portable_dsp_c_gain_event *events, size_t count) {
    if (!active || !spare || active == spare || active->hz != spare->hz ||
        active->maximum != spare->maximum || target >= length ||
        length > SIZE_MAX/sizeof(float) || count > target || count > SIZE_MAX/sizeof(*events) ||
        (count && !events) || (target && (!inputs || !inputs[0] || !inputs[1])))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    int32_t rc = ping_reset(spare);
    if (rc) return rc;
    float scratch[2][batch];
    float *out[] = {scratch[0], scratch[1]};
    portable_dsp_c_gain_event local[batch];
    size_t next = 0;
    for (size_t pos=0; pos<target; ) {
        const size_t n = target-pos < batch ? target-pos : batch;
        const float *in[] = {inputs[0]+pos, inputs[1]+pos};
        size_t used = 0;
        while (next<count && events[next].frame_offset < pos+n) {
            if (events[next].frame_offset < pos || used >= n)
                return PORTABLE_DSP_C_INVALID_ARGUMENT;
            local[used] = events[next++];
            local[used++].frame_offset -= pos;
        }
        rc = ping_process_planar_packet(spare, in, out, n, 2, local, used);
        if (rc) return rc;
        pos += n;
    }
    if (next != count) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    // Keep the caller's handle addresses stable, including on subsequent resets.
    ping_insert previous = *active;
    *active = *spare;
    *spare = previous;
    return PORTABLE_DSP_C_OK;
}
