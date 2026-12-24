// SPDX-License-Identifier: MIT
#include "peak_insert.h"
#include <float.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>

typedef struct trim_ramp {
    peak_trim_pair current, start, target;
    uint32_t step, frames;
} trim_ramp;

struct peak_insert {
    trim_ramp stereo;
    portable_dsp_c_sample_peak_limiter *limiter;
    size_t maximum, release_frames;
    unsigned hz;
    double ceiling_db;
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
    s->hz=hz;
    s->ceiling_db=ceiling_db;
    s->release_frames=release_frames;
    s->delay=lookahead;
    s->stereo=(trim_ramp){.current={trim,trim}};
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

int32_t peak_discard_history(peak_insert *s, size_t max_lookahead_frames) {
    if (!s) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (s->delay>max_lookahead_frames) return PORTABLE_DSP_C_RESOURCE_LIMIT;
    int32_t rc=portable_dsp_c_sample_peak_limiter_reset(s->limiter);
    if (!rc) {
        clear_meter(s);
        s->cursor=0;
        if (s->dry) memset(s->dry,0,2*s->delay*sizeof(float));
    }
    return rc;
}

int32_t peak_reset(peak_insert *s, float trim) {
    if (!s || !(trim>=0 && trim<=4)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    int32_t rc=peak_discard_history(s,s->delay);
    if (!rc) {
        s->stereo=(trim_ramp){.current={trim,trim}};
        s->start=s->target=trim;
        s->step=64;
        s->limit=s->limit_target;
        s->limit_frames=0;
        s->dry_steps=s->bypass ? 64 : 0;
    }
    return rc;
}

static float gain(const peak_insert *s, unsigned step) {
    return ((64-step)*s->start+step*s->target)/64.f;
}

static int32_t prime_history(peak_insert *s, const float *left, const float *right,
                             size_t frames, size_t stride, const float *trims,
                             const peak_trim_pair *pairs) {
    if (!s || frames<s->delay || (pairs && frames>SIZE_MAX/sizeof *pairs) ||
        frames>SIZE_MAX/(stride*sizeof(float)) || (frames && (!left || !right)))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    const double fixed=gain(s,s->step);
    // Check the entire read-only interval before discarding pending audio.
    for (size_t i=0;i<frames;++i) {
        const double g=trims ? trims[i] : fixed;
        const double gl=pairs ? pairs[i].left : g, gr=pairs ? pairs[i].right : g;
        if (!(gl>=0 && gl<=4 && gr>=0 && gr<=4)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
        const double l=left[i*stride]*gl, r=right[i*stride]*gr;
        if (!(l>=-FLT_MAX && l<=FLT_MAX && r>=-FLT_MAX && r<=FLT_MAX))
            return PORTABLE_DSP_C_NUMERIC_ERROR;
    }
    int32_t rc=peak_discard_history(s,frames);
    if (rc) return rc;
    for (size_t at=0;at<frames;) {
        const size_t n=frames-at<s->maximum ? frames-at : s->maximum;
        for (size_t i=0;i<n;++i) {
            const double g=trims ? trims[at+i] : fixed;
            const float l=left[(at+i)*stride], r=right[(at+i)*stride];
            s->scratch[2*i]=(float)(l*(pairs ? pairs[at+i].left : g));
            s->scratch[2*i+1]=(float)(r*(pairs ? pairs[at+i].right : g));
            // Only the last lookahead survives replay. Cursor stays at zero.
            if (s->dry && at+i>=frames-s->delay) {
                const size_t j=at+i-(frames-s->delay);
                s->dry[2*j]=l;
                s->dry[2*j+1]=r;
            }
        }
        rc=portable_dsp_c_sample_peak_limiter_process(s->limiter,s->scratch,n,2*n);
        if (rc) return rc;
        at+=n;
    }
    return PORTABLE_DSP_C_OK;
}

int32_t peak_prime_history(peak_insert *s, const float *left, const float *right, size_t frames) {
    if (!s || frames!=s->delay) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return prime_history(s,left,right,frames,1,NULL,NULL);
}

int32_t peak_prime_history_lr(peak_insert *s, const float *lr, size_t frames, size_t samples) {
    if (!s || frames!=s->delay || samples!=2*frames) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return prime_history(s,lr,frames && lr ? lr+1 : NULL,frames,2,NULL,NULL);
}

int32_t peak_prime_trim(peak_insert *s, const float *left, const float *right,
                        size_t frames, const float *trims, size_t count) {
    if (!s || frames!=s->delay || count!=frames || (frames && !trims)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return prime_history(s,left,right,frames,1,trims,NULL);
}

int32_t peak_prime_trim_lr(peak_insert *s, const float *lr, size_t frames, size_t samples,
                           const float *trims, size_t count) {
    if (!s || frames!=s->delay || samples!=2*frames || count!=frames || (frames && !trims))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return prime_history(s,lr,frames && lr ? lr+1 : NULL,frames,2,trims,NULL);
}

int32_t peak_replay(peak_insert *s, const float *left, const float *right, size_t frames,
                    const float *trims, size_t count, size_t budget) {
    if (!s || count!=frames || (frames && !trims)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (frames>budget) return PORTABLE_DSP_C_RESOURCE_LIMIT;
    return prime_history(s,left,right,frames,1,trims,NULL);
}

int32_t peak_replay_lr(peak_insert *s, const float *lr, size_t frames, size_t samples,
                       const float *trims, size_t count, size_t budget) {
    if (!s || frames>SIZE_MAX/2 || samples!=2*frames || count!=frames || (frames && !trims))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (frames>budget) return PORTABLE_DSP_C_RESOURCE_LIMIT;
    return prime_history(s,lr,frames && lr ? lr+1 : NULL,frames,2,trims,NULL);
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

static peak_trim_pair advance_trim(trim_ramp *r, const peak_trim_event *change) {
    if (change) {
        r->start=r->current;
        r->target=change->target;
        r->step=0;
        r->frames=change->frames;
        if (!r->frames) r->current=r->target;
    }
    if (r->step<r->frames) {
        if (++r->step==r->frames) r->current=r->target;
        else {
            const double t=(double)r->step/r->frames;
            r->current.left=(float)((1-t)*r->start.left+t*r->target.left);
            r->current.right=(float)((1-t)*r->start.right+t*r->target.right);
        }
    }
    return r->current;
}

static int32_t process(peak_insert *s, float *left, float *right, size_t n, size_t stride,
                       const peak_limit_event *events, size_t count, const peak_trim_pair *pairs,
                       const peak_trim_event *changes, size_t length, int automate) {
    int32_t valid=validate_block(s,left,right,n,stride,events,count);
    if (valid) return valid;
    if (length>n || (length && !changes)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (!n) return PORTABLE_DSP_C_OK;
    if (length) {
        const size_t bytes=length*sizeof *changes;
        if (overlaps(changes,bytes,left,n*stride*sizeof(float)) ||
            (stride==1 && overlaps(changes,bytes,right,n*sizeof(float))))
            return PORTABLE_DSP_C_INVALID_ARGUMENT;
        for (size_t i=0;i<length;++i) {
            const peak_trim_event e=changes[i];
            if (e.offset>=n || (i && e.offset<=changes[i-1].offset) ||
                !(e.target.left>=0 && e.target.left<=4 && e.target.right>=0 && e.target.right<=4))
                return PORTABLE_DSP_C_INVALID_ARGUMENT;
        }
    }
    if (pairs && (overlaps(pairs,n*sizeof *pairs,left,n*stride*sizeof(float)) ||
                  (stride==1 && overlaps(pairs,n*sizeof *pairs,right,n*sizeof(float)))))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    // Advance a private cursor and stage both channels before touching the stream.
    unsigned step=s->step;
    trim_ramp ramp=s->stereo;
    size_t next=0;
    for (size_t i=0;i<n;++i) {
        if (step<64) ++step;
        const float g=gain(s,step);
        peak_trim_pair pair=pairs ? pairs[i] : (peak_trim_pair){g,g};
        if (automate) {
            const peak_trim_event *change=next<length && changes[next].offset==i ? &changes[next++] : NULL;
            pair=advance_trim(&ramp,change);
        }
        const double gl=pair.left, gr=pair.right;
        if (pairs && !(gl>=0 && gl<=4 && gr>=0 && gr<=4)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
        const double l=left[i*stride]*gl, r=right[i*stride]*gr;
        if (!(l>=-FLT_MAX && l<=FLT_MAX && r>=-FLT_MAX && r<=FLT_MAX))
            return PORTABLE_DSP_C_NUMERIC_ERROR;
        s->scratch[2*i]=(float)l;
        s->scratch[2*i+1]=(float)r;
    }
    int32_t rc=portable_dsp_c_sample_peak_limiter_process(s->limiter,s->scratch,n,2*n);
    if (rc) return rc;
    s->step=step;
    if (automate) s->stereo=ramp;
    else {
        const float g=gain(s,step);
        s->stereo=(trim_ramp){.current=pairs ? pairs[n-1] : (peak_trim_pair){g,g}};
    }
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
    return process(s,left,right,n,1,events,count,NULL,NULL,0,0);
}

int32_t peak_process_lr(peak_insert *s, float *lr, size_t n, size_t samples) {
    return peak_process_events_lr(s,lr,n,samples,NULL,0);
}

int32_t peak_process_events_lr(peak_insert *s, float *lr, size_t n, size_t samples,
                               const peak_limit_event *events, size_t count) {
    if (!s || n>s->maximum || samples!=2*n) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return process(s,lr,n && lr ? lr+1 : NULL,n,2,events,count,NULL,NULL,0,0);
}

int32_t peak_process_pairs(peak_insert *s, float *left, float *right, size_t n,
                           const peak_trim_pair *pairs, size_t length,
                           const peak_limit_event *events, size_t count) {
    if (!s || n>s->maximum || length!=n || (n && !pairs)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return process(s,left,right,n,1,events,count,pairs,NULL,0,0);
}

int32_t peak_replay_pairs(peak_insert *s, const float *left, const float *right, size_t n,
                          const peak_trim_pair *pairs, size_t length, size_t budget) {
    if (!s || length!=n || (n && !pairs)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (n>budget) return PORTABLE_DSP_C_RESOURCE_LIMIT;
    return prime_history(s,left,right,n,1,NULL,pairs);
}

int32_t peak_process_pairs_lr(peak_insert *s, float *lr, size_t n, size_t samples,
                           const peak_trim_pair *pairs, size_t length,
                           const peak_limit_event *events, size_t count) {
    if (!s || n>s->maximum || length!=n || (n && !pairs) || n>SIZE_MAX/2 || samples!=2*n) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return process(s,lr,n && lr ? lr+1 : NULL,n,2,events,count,pairs,NULL,0,0);
}

int32_t peak_replay_pairs_lr(peak_insert *s, const float *lr, size_t n, size_t samples,
                          const peak_trim_pair *pairs, size_t length, size_t budget) {
    if (!s || length!=n || (n && !pairs) || n>SIZE_MAX/2 || samples!=2*n) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (n>budget) return PORTABLE_DSP_C_RESOURCE_LIMIT;
    return prime_history(s,lr,n && lr ? lr+1 : NULL,n,2,NULL,pairs);
}

int32_t peak_process_trim_events(peak_insert *s, float *left, float *right, size_t n,
                                 const peak_trim_event *changes, size_t length,
                                 const peak_limit_event *events, size_t count) {
    return process(s,left,right,n,1,events,count,NULL,changes,length,1);
}

int32_t peak_process_trim_events_lr(peak_insert *s, float *lr, size_t n, size_t samples,
                                    const peak_trim_event *changes, size_t length,
                                    const peak_limit_event *events, size_t count) {
    if (!s || n>s->maximum || samples!=2*n) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    return process(s,lr,n && lr ? lr+1 : NULL,n,2,events,count,NULL,changes,length,1);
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

// PKL1 writes fixed-width fields, independent of native struct padding.
typedef char peak_ieee_sizes[(sizeof(float)==4 && sizeof(double)==8 &&
    FLT_RADIX==2 && FLT_MANT_DIG==24 && DBL_MANT_DIG==53 && sizeof(size_t)<=8) ? 1 : -1];

static void store_le(uint8_t *p, uint64_t v, unsigned n) {
    for (unsigned i=0;i<n;++i) p[i]=(uint8_t)(v>>(8*i));
}

static uint64_t load_le(const uint8_t *p, unsigned n) {
    uint64_t v=0;
    for (unsigned i=0;i<n;++i) v|=(uint64_t)p[i]<<(8*i);
    return v;
}

static uint32_t settings_crc(const uint8_t *p) {
    uint32_t crc=UINT32_MAX;
    for (size_t i=0;i<PEAK_SETTINGS_BYTES-4;++i) {
        crc^=p[i];
        for (unsigned bit=0;bit<8;++bit)
            crc=(crc>>1)^((crc&1) ? UINT32_C(0xedb88320) : 0);
    }
    return ~crc;
}

int32_t peak_save_settings(const peak_insert *s, uint8_t *data, size_t bytes) {
    if (!s || !data || bytes!=PEAK_SETTINGS_BYTES) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    uint64_t ceiling;
    uint32_t trim, cap=0;
    memcpy(&ceiling,&s->ceiling_db,8);
    memcpy(&trim,&s->target,4);
    if (s->guarded) memcpy(&cap,&s->limit_target,4);
    memcpy(data,"PKL1",4);
    store_le(data+4,s->hz,4);
    store_le(data+8,ceiling,8);
    store_le(data+16,s->release_frames,8);
    store_le(data+24,s->delay,8);
    store_le(data+32,s->bypassable | (s->bypass<<1) | (s->guarded<<2),4);
    store_le(data+36,trim,4);
    store_le(data+40,cap,4);
    store_le(data+44,settings_crc(data),4);
    return PORTABLE_DSP_C_OK;
}

typedef struct peak_settings {
    double db;
    size_t release, delay;
    uint32_t flags;
    float trim, cap;
} peak_settings;

static int32_t decode_settings(unsigned hz, const uint8_t *data, size_t bytes, peak_settings *cfg) {
    if (!data || bytes!=PEAK_SETTINGS_BYTES || load_le(data,4)!=UINT32_C(0x314c4b50) ||
        load_le(data+4,4)!=hz || load_le(data+44,4)!=settings_crc(data))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    const uint64_t ceiling=load_le(data+8,8), release=load_le(data+16,8), delay=load_le(data+24,8);
    const uint32_t flags=(uint32_t)load_le(data+32,4);
    const uint32_t t=(uint32_t)load_le(data+36,4), c=(uint32_t)load_le(data+40,4);
    double db;
    float trim,cap;
    memcpy(&db,&ceiling,8);
    memcpy(&trim,&t,4);
    memcpy(&cap,&c,4);
    if (release>SIZE_MAX || delay>SIZE_MAX || flags>7 || (flags&3)==2 ||
        (!(flags&4) && c) || !(cap>=0 && cap<=1) || !(trim>=0 && trim<=4) || !isfinite(db))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    *cfg=(peak_settings){db,(size_t)release,(size_t)delay,flags,trim,cap};
    return PORTABLE_DSP_C_OK;
}

int32_t peak_apply_settings(peak_insert *s, const uint8_t *data, size_t bytes,
                            uint32_t cap_frames) {
    peak_settings cfg;
    if (!s || decode_settings(s->hz,data,bytes,&cfg) ||
        cfg.db!=s->ceiling_db || cfg.release!=s->release_frames || cfg.delay!=s->delay ||
        (cfg.flags&1)!=(unsigned)s->bypassable ||
        (cap_frames && (!s->guarded || !(cfg.flags&4))))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;

    // Every setter precondition has been checked before the first change.
    peak_set_trim(s,cfg.trim);
    if (s->bypassable) peak_set_bypass(s,(cfg.flags>>1)&1);
    if (!(cfg.flags&4)) return peak_clear_output_limit(s);
    if (cap_frames) return peak_ramp_output_limit(s,cfg.cap,cap_frames);
    return peak_set_output_limit(s,cfg.cap);
}

int32_t peak_create_from_settings(unsigned hz, size_t maximum, size_t history_bytes,
                                  const uint8_t *data, size_t bytes, peak_insert **out) {
    if (!out) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    *out=NULL;
    peak_settings cfg;
    int32_t rc=decode_settings(hz,data,bytes,&cfg);
    if (rc) return rc;
    peak_insert *s=NULL;
    rc=(cfg.flags&1 ? peak_create_bypassable : peak_create)(
        hz,maximum,cfg.db,cfg.release,cfg.delay,history_bytes,cfg.trim,&s);
    if (rc) return rc;
    s->bypass=(cfg.flags>>1)&1;
    s->dry_steps=s->bypass ? 64 : 0;
    if (cfg.flags&4) peak_set_output_limit(s,cfg.cap);
    *out=s;
    return PORTABLE_DSP_C_OK;
}
