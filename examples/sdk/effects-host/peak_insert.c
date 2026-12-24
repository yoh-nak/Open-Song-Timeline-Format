// SPDX-License-Identifier: MIT
#include "peak_insert.h"
#include <float.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>

struct peak_insert {
    portable_dsp_c_sample_peak_limiter *limiter;
    size_t maximum;
    float *scratch;
    float start, target;
    unsigned step;
    int bypassable, bypass, guarded;
    float limit, limit_start, limit_target;
    uint32_t limit_step, limit_frames;
    int metering;
    peak_output_meter meter;
    unsigned dry_steps;
    size_t delay, cursor;
    float *dry;
};

void peak_destroy(peak_insert *s) {
    if (!s) return;
    portable_dsp_c_sample_peak_limiter_destroy(s->limiter);
    free(s->dry);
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

int32_t peak_create_bypassable(unsigned hz, size_t maximum, double ceiling_db,
                               size_t release_frames, size_t lookahead, size_t history_bytes,
                               float trim, peak_insert **out) {
    if (!out) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    *out=NULL;
    if (lookahead>history_bytes/(2*sizeof(float))) return PORTABLE_DSP_C_RESOURCE_LIMIT;
    const size_t bytes=lookahead*2*sizeof(float);
    peak_insert *s=NULL;
    int32_t rc=peak_create(hz,maximum,ceiling_db,release_frames,lookahead,
                           history_bytes-bytes,trim,&s);
    if (rc) return rc;
    if (bytes) {
        s->dry=calloc(1,bytes);
        if (!s->dry) { peak_destroy(s); return PORTABLE_DSP_C_OUT_OF_MEMORY; }
    }
    s->delay=lookahead;
    s->bypassable=1;
    *out=s;
    return PORTABLE_DSP_C_OK;
}

int32_t peak_set_bypass(peak_insert *s, int bypass) {
    if (!s || !s->bypassable || (bypass!=0 && bypass!=1))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    s->bypass=bypass;
    return PORTABLE_DSP_C_OK;
}

int32_t peak_latency(const peak_insert *s, size_t *frames) {
    if (!s || !frames) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return portable_dsp_c_sample_peak_limiter_latency_frames(s->limiter,frames);
}

static void clear_meter(peak_insert *s) {
    s->meter=(peak_output_meter){0,0,0,0,1};
}

int32_t peak_enable_output_meter(peak_insert *s, int enabled) {
    if (!s || (enabled!=0 && enabled!=1)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (enabled!=s->metering) clear_meter(s);
    s->metering=enabled;
    return PORTABLE_DSP_C_OK;
}

int32_t peak_read_output_meter(const peak_insert *s, peak_output_meter *out) {
    if (!s || !out || !s->metering) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    *out=s->meter;
    return PORTABLE_DSP_C_OK;
}

int32_t peak_reset(peak_insert *s, float trim) {
    if (!s || !(trim>=0 && trim<=4)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    int32_t rc=portable_dsp_c_sample_peak_limiter_reset(s->limiter);
    if (!rc) {
        clear_meter(s);
        s->start=s->target=trim;
        s->step=64;
        s->cursor=0;
        s->limit=s->limit_target;
        s->limit_frames=0;
        s->dry_steps=s->bypass ? 64 : 0;
        if (s->dry) memset(s->dry,0,2*s->delay*sizeof(float));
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


// Keep the untrimmed stereo input aligned to the limiter's output clock.
// Called only after an accepted block. Tail calls clock zeros into the ring.
static void blend(peak_insert *s, float *left, float *right, size_t n, size_t stride, int drain) {
    for (size_t i=0;i<n;++i) {
        float dry_l=drain ? 0.f : left[i*stride];
        float dry_r=drain ? 0.f : right[i*stride];
        if (s->delay) {
            float *slot=s->dry+2*s->cursor;
            float l=slot[0], r=slot[1];
            slot[0]=dry_l;
            slot[1]=dry_r;
            dry_l=l;
            dry_r=r;
            if (++s->cursor==s->delay) s->cursor=0;
        }
        if (s->bypass) {
            if (s->dry_steps<64) ++s->dry_steps;
        } else if (s->dry_steps) --s->dry_steps;
        const float wet_l=drain ? left[i*stride] : s->scratch[2*i];
        const float wet_r=drain ? right[i*stride] : s->scratch[2*i+1];
        const double d=s->dry_steps/64.;
        left[i*stride]=d==1 ? dry_l : (float)((1-d)*wet_l+d*dry_l);
        right[i*stride]=d==1 ? dry_r : (float)((1-d)*wet_r+d*dry_r);
    }
}

int32_t peak_set_output_limit(peak_insert *s, float limit) {
    if (!s || !(limit>=0 && limit<=1)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    s->limit=s->limit_target=limit;
    s->limit_frames=0;
    s->guarded=1;
    return PORTABLE_DSP_C_OK;
}

int32_t peak_ramp_output_limit(peak_insert *s, float target, uint32_t frames) {
    if (!s || !s->guarded || !frames || !(target>=0 && target<=1))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    s->limit_start=s->limit;
    s->limit_target=target;
    s->limit_step=0;
    s->limit_frames=frames;
    return PORTABLE_DSP_C_OK;
}

int32_t peak_clear_output_limit(peak_insert *s) {
    if (!s) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    s->guarded=0;
    s->limit_frames=0;
    return PORTABLE_DSP_C_OK;
}

static void guard(peak_insert *s, float *left, float *right, size_t n, size_t stride) {
    if (!s->guarded && !s->metering) return;
    for (size_t i=0;i<n;++i) {
        // Compute from endpoints so rounding never accumulates across blocks.
        if (s->limit_frames) {
            const uint32_t k=++s->limit_step, total=s->limit_frames;
            if (k==total) {
                s->limit=s->limit_target;
                s->limit_frames=0;
            } else {
                s->limit=(float)(((total-k)*(double)s->limit_start+
                                  k*(double)s->limit_target)/total);
            }
        }
        const size_t j=i*stride;
        const float l=fabsf(left[j]), r=fabsf(right[j]);
        const float peak=l>r ? l : r;
        if (s->metering && peak>s->meter.before_peak) s->meter.before_peak=peak;
        if (s->guarded && peak>s->limit) {
            const double ratio=(double)s->limit/peak;
            left[j]=(float)(left[j]*ratio);
            right[j]=(float)(right[j]*ratio);
            if (s->metering) {
                ++s->meter.limited_frames;
                if (ratio<s->meter.min_gain) s->meter.min_gain=ratio;
            }
        }
        if (s->metering) {
            const float a=fabsf(left[j]), b=fabsf(right[j]);
            const float after=a>b ? a : b;
            if (after>s->meter.after_peak) s->meter.after_peak=after;
        }
    }
}

static int overlaps(const void *a, size_t na, const void *b, size_t nb) {
    const uintptr_t x=(uintptr_t)a, y=(uintptr_t)b;
    return x<y ? y-x<na : x-y<nb;
}

static int32_t validate_block(peak_insert *s, float *left, float *right, size_t n, size_t stride,
                       const peak_limit_event *events, size_t count) {
    if (!s || n>s->maximum || (n && (!left || !right)) || count>n || (count && !events))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (!n) return PORTABLE_DSP_C_OK;
    const size_t bytes=n*sizeof(float);
    if (stride==1 && overlaps(left,bytes,right,bytes)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (count) {
        const size_t list_bytes=count*sizeof *events;
        if (overlaps(events,list_bytes,left,stride*bytes) ||
            (stride==1 && overlaps(events,list_bytes,right,bytes)))
            return PORTABLE_DSP_C_INVALID_ARGUMENT;
        for (size_t i=0;i<count;++i) {
            const peak_limit_event e=events[i];
            if (e.offset>=n || (i && e.offset<=events[i-1].offset) ||
                !(e.target>=0 && e.target<=1) || (!i && e.frames && !s->guarded))
                return PORTABLE_DSP_C_INVALID_ARGUMENT;
        }
    }
    return PORTABLE_DSP_C_OK;
}

static void apply_limits(peak_insert *s, float *left, float *right, size_t n, size_t stride,
                         const peak_limit_event *events, size_t count) {
    if (!n) return;
    if (s->metering) {
        clear_meter(s);
        s->meter.frames=n;
    }
    // The SDK sees one intact block. Only the final output cap needs slices.
    size_t at=0;
    for (size_t i=0;i<count && events[i].offset<n;++i) {
        const peak_limit_event e=events[i];
        guard(s,left+at*stride,right+at*stride,e.offset-at,stride);
        if (e.frames) peak_ramp_output_limit(s,e.target,e.frames);
        else peak_set_output_limit(s,e.target);
        at=e.offset;
    }
    guard(s,left+at*stride,right+at*stride,n-at,stride);
}

static int32_t process(peak_insert *s, float *left, float *right, size_t n, size_t stride,
                       const peak_limit_event *events, size_t count) {
    int32_t valid=validate_block(s,left,right,n,stride,events,count);
    if (valid || !n) return valid;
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
    if (s->bypassable) {
        blend(s,left,right,n,stride,0);
    } else for (size_t i=0;i<n;++i) {
        left[i*stride]=s->scratch[2*i];
        right[i*stride]=s->scratch[2*i+1];
    }
    apply_limits(s,left,right,n,stride,events,count);
    return PORTABLE_DSP_C_OK;
}

int32_t peak_process(peak_insert *s, float *left, float *right, size_t n) {
    return peak_process_events(s,left,right,n,NULL,0);
}

int32_t peak_process_events(peak_insert *s, float *left, float *right, size_t n,
                            const peak_limit_event *events, size_t count) {
    return process(s,left,right,n,1,events,count);
}

int32_t peak_process_lr(peak_insert *s, float *lr, size_t n, size_t samples) {
    return peak_process_events_lr(s,lr,n,samples,NULL,0);
}

int32_t peak_process_events_lr(peak_insert *s, float *lr, size_t n, size_t samples,
                               const peak_limit_event *events, size_t count) {
    if (!s || n>s->maximum || samples!=2*n) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return process(s,lr,n && lr ? lr+1 : NULL,n,2,events,count);
}

static int32_t drain(peak_insert *s, float *left, float *right, size_t capacity,
                     size_t stride, size_t *written, const peak_limit_event *events, size_t count) {
    int32_t rc=validate_block(s,left,right,capacity,stride,events,count);
    if (rc) return rc;
    if (!written || (count && overlaps(events,count*sizeof *events,written,sizeof *written)))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    float *planes[]={left,right};
    if (stride==1)
        rc=portable_dsp_c_sample_peak_limiter_drain_planar(s->limiter,planes,capacity,2,written);
    else
        rc=portable_dsp_c_sample_peak_limiter_drain(s->limiter,left,capacity,2*capacity,written);
    if (rc || !*written) return rc;
    if (s->bypassable) blend(s,left,right,*written,stride,1);
    apply_limits(s,left,right,*written,stride,events,count);
    return PORTABLE_DSP_C_OK;
}

int32_t peak_drain(peak_insert *s, float *left, float *right, size_t capacity, size_t *written) {
    return peak_drain_events(s,left,right,capacity,written,NULL,0);
}

int32_t peak_drain_events(peak_insert *s, float *left, float *right, size_t capacity, size_t *written,
                          const peak_limit_event *events, size_t count) {
    return drain(s,left,right,capacity,1,written,events,count);
}

int32_t peak_drain_lr(peak_insert *s, float *lr, size_t capacity, size_t samples, size_t *written) {
    return peak_drain_events_lr(s,lr,capacity,samples,written,NULL,0);
}

int32_t peak_drain_events_lr(peak_insert *s, float *lr, size_t capacity, size_t samples, size_t *written,
                             const peak_limit_event *events, size_t count) {
    if (!s || capacity>s->maximum || samples!=2*capacity) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return drain(s,lr,capacity && lr ? lr+1 : NULL,capacity,2,written,events,count);
}

int32_t peak_fill_tail(peak_insert *s, float *left, float *right, size_t capacity, size_t *written) {
    return peak_fill_tail_events(s,left,right,capacity,written,NULL,0);
}

int32_t peak_fill_tail_events(peak_insert *s, float *left, float *right, size_t capacity, size_t *written,
                              const peak_limit_event *events, size_t count) {
    int32_t rc=peak_drain_events(s,left,right,capacity,written,events,count);
    if (rc) return rc;
    for (size_t i=*written;i<capacity;++i) left[i]=right[i]=0.f;
    return PORTABLE_DSP_C_OK;
}

int32_t peak_fill_tail_lr(peak_insert *s, float *lr, size_t capacity, size_t samples, size_t *written) {
    return peak_fill_tail_events_lr(s,lr,capacity,samples,written,NULL,0);
}

int32_t peak_fill_tail_events_lr(peak_insert *s, float *lr, size_t capacity, size_t samples, size_t *written,
                                 const peak_limit_event *events, size_t count) {
    int32_t rc=peak_drain_events_lr(s,lr,capacity,samples,written,events,count);
    if (rc) return rc;
    for (size_t i=2*(*written);i<samples;++i) lr[i]=0.f;
    return PORTABLE_DSP_C_OK;
}
