// SPDX-License-Identifier: MIT
#include "peak_insert.h"
#include <float.h>
#include <stdlib.h>

struct peak_insert {
    portable_dsp_c_sample_peak_limiter *limiter;
    size_t maximum;
    float *scratch;
    float start, target;
    unsigned step;
};

void peak_destroy(peak_insert *s) {
    if (!s) return;
    portable_dsp_c_sample_peak_limiter_destroy(s->limiter);
    free(s->scratch);
    free(s);
}

int32_t peak_create(unsigned hz, size_t maximum, double ceiling_db,
                    size_t release_frames, size_t lookahead, size_t history_bytes,
                    float trim, peak_insert **out) {
    if (!out) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    *out=NULL;
    if (!maximum || maximum>65536 || !(trim>=0 && trim<=4))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    peak_insert *s=calloc(1,sizeof *s);
    if (!s) return PORTABLE_DSP_C_OUT_OF_MEMORY;
    int32_t rc=lookahead ? portable_dsp_c_sample_peak_limiter_create_lookahead(
        hz,maximum,2,ceiling_db,release_frames,lookahead,history_bytes,&s->limiter)
        : portable_dsp_c_sample_peak_limiter_create(
        hz,maximum,2,ceiling_db,release_frames,&s->limiter);
    if (rc) { free(s); return rc; }
    s->scratch=calloc(2*maximum,sizeof(float));
    if (!s->scratch) { peak_destroy(s); return PORTABLE_DSP_C_OUT_OF_MEMORY; }
    s->maximum=maximum;
    s->start=s->target=trim;
    s->step=64;
    *out=s;
    return PORTABLE_DSP_C_OK;
}

int32_t peak_latency(const peak_insert *s, size_t *frames) {
    if (!s || !frames) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return portable_dsp_c_sample_peak_limiter_latency_frames(s->limiter,frames);
}

int32_t peak_reset(peak_insert *s, float trim) {
    if (!s || !(trim>=0 && trim<=4)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    int32_t rc=portable_dsp_c_sample_peak_limiter_reset(s->limiter);
    if (!rc) {
        s->start=s->target=trim;
        s->step=64;
    }
    return rc;
}

static float gain(const peak_insert *s, unsigned step) {
    return ((64-step)*s->start+step*s->target)/64.f;
}

int32_t peak_set_trim(peak_insert *s, float trim) {
    if (!s || !(trim>=0 && trim<=4)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (trim!=s->target) {
        s->start=gain(s,s->step);
        s->target=trim;
        s->step=0;
    }
    return PORTABLE_DSP_C_OK;
}

static int32_t process(peak_insert *s, float *left, float *right, size_t n, size_t stride) {
    if (!s || n>s->maximum || (n && (!left || !right)))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (!n) return PORTABLE_DSP_C_OK;
    if (stride==1) {
        uintptr_t a=(uintptr_t)left, b=(uintptr_t)right;
        if ((a<b ? b-a : a-b)<n*sizeof(float)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    // Advance a private cursor and stage both channels before touching the stream.
    unsigned step=s->step;
    for (size_t i=0;i<n;++i) {
        if (step<64) ++step;
        const double g=gain(s,step);
        const double l=left[i*stride]*g, r=right[i*stride]*g;
        if (!(l>=-FLT_MAX && l<=FLT_MAX && r>=-FLT_MAX && r<=FLT_MAX))
            return PORTABLE_DSP_C_NUMERIC_ERROR;
        s->scratch[2*i]=(float)l;
        s->scratch[2*i+1]=(float)r;
    }
    int32_t rc=portable_dsp_c_sample_peak_limiter_process(s->limiter,s->scratch,n,2*n);
    if (rc) return rc;
    s->step=step;
    for (size_t i=0;i<n;++i) {
        left[i*stride]=s->scratch[2*i];
        right[i*stride]=s->scratch[2*i+1];
    }
    return PORTABLE_DSP_C_OK;
}

int32_t peak_process(peak_insert *s, float *left, float *right, size_t n) {
    return process(s,left,right,n,1);
}

int32_t peak_process_lr(peak_insert *s, float *lr, size_t n, size_t samples) {
    if (!s || n>s->maximum || samples!=2*n) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return process(s,lr,n && lr ? lr+1 : NULL,n,2);
}

int32_t peak_drain(peak_insert *s, float *left, float *right, size_t capacity, size_t *written) {
    if (!s || capacity>s->maximum) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    float *planes[]={left,right};
    return portable_dsp_c_sample_peak_limiter_drain_planar(s->limiter,planes,capacity,2,written);
}

int32_t peak_drain_lr(peak_insert *s, float *lr, size_t capacity, size_t samples, size_t *written) {
    if (!s || capacity>s->maximum) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return portable_dsp_c_sample_peak_limiter_drain(s->limiter,lr,capacity,samples,written);
}

int32_t peak_fill_tail(peak_insert *s, float *left, float *right, size_t capacity, size_t *written) {
    int32_t rc=peak_drain(s,left,right,capacity,written);
    if (rc) return rc;
    for (size_t i=*written;i<capacity;++i) left[i]=right[i]=0.f;
    return PORTABLE_DSP_C_OK;
}

int32_t peak_fill_tail_lr(peak_insert *s, float *lr, size_t capacity, size_t samples, size_t *written) {
    int32_t rc=peak_drain_lr(s,lr,capacity,samples,written);
    if (rc) return rc;
    for (size_t i=2*(*written);i<samples;++i) lr[i]=0.f;
    return PORTABLE_DSP_C_OK;
}
