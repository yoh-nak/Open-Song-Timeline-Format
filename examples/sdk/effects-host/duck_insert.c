// SPDX-License-Identifier: MIT
#include "duck_insert.h"
#include <stdlib.h>
#include <float.h>
#include <math.h>
#include <string.h>

struct duck_insert {
    portable_dsp_c_compressor *compressor;
    size_t maximum;
    float *wet[3];
    float *unity;
    double inverse_makeup;
    duck_meter meter;
    float target, start;
    unsigned elapsed, hz;
    portable_dsp_c_compressor_settings settings;
};

void duck_destroy(duck_insert *s) {
    if (!s) return;
    portable_dsp_c_compressor_destroy(s->compressor);
    free(s->wet[0]);
    free(s);
}

static int32_t prepare(int metered, unsigned hz, size_t maximum,
                    const portable_dsp_c_compressor_settings *settings,
                    float mix, duck_insert **out) {
    if (!out) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    *out = NULL;
    if (!settings || !maximum || maximum > 65536 || !(mix >= 0 && mix <= 1))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    duck_insert *s = calloc(1, sizeof *s);
    if (!s) return PORTABLE_DSP_C_OUT_OF_MEMORY;
    int32_t rc = portable_dsp_c_compressor_create_with_curve(
        hz, maximum, metered ? 3 : 2, maximum, settings, &s->compressor);
    if (rc) { free(s); return rc; }
    // Two wet, two program and two optional key planes, all in one allocation.
    s->wet[0] = calloc((metered ? 8 : 6)*maximum, sizeof(float));
    if (!s->wet[0]) { duck_destroy(s); return PORTABLE_DSP_C_OUT_OF_MEMORY; }
    s->wet[1] = s->wet[0]+maximum;
    if (metered) {
        // Channel 3 has the same gain but is never part of the detector.
        s->wet[2] = s->wet[0]+6*maximum;
        s->unity = s->wet[2]+maximum;
        for (size_t i=0; i<maximum; ++i) s->unity[i]=1.f;
        s->inverse_makeup=pow(10.,-settings->makeup_db/20.);
    }
    s->maximum = maximum;
    s->hz = hz;
    s->settings = *settings;
    s->target = s->start = mix;
    s->elapsed = 64;
    *out = s;
    return PORTABLE_DSP_C_OK;
}

int32_t duck_create(unsigned hz, size_t maximum,
                    const portable_dsp_c_compressor_settings *settings,
                    float mix, duck_insert **out) {
    return prepare(0,hz,maximum,settings,mix,out);
}

int32_t duck_create_metered(unsigned hz, size_t maximum,
                            const portable_dsp_c_compressor_settings *settings,
                            float mix, duck_insert **out) {
    return prepare(1,hz,maximum,settings,mix,out);
}

int32_t duck_read_meter(const duck_insert *s, duck_meter *out) {
    if (!s || !s->unity || !out) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    *out=s->meter;
    return PORTABLE_DSP_C_OK;
}

int32_t duck_reset(duck_insert *s) {
    if (!s) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    int32_t rc = portable_dsp_c_compressor_reset(s->compressor);
    if (!rc) {
        s->elapsed = 64;
        s->meter=(duck_meter){0};
    }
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
    const float *program[]={in[0],in[1],s->unity};
    int32_t rc = portable_dsp_c_compressor_process_sidechain_curve_planar(
        s->compressor, program, s->wet, frames, s->unity ? 3 : 2, key ? key : in,
        key ? key_channels : 2, events, count);
    if (rc) return rc;
    if (count) {
        s->settings.threshold_db=events[count-1].threshold_db;
        s->settings.ratio=events[count-1].ratio;
    }
    if (s->unity) {
        // Measure the input before in-place mixing overwrites it.
        duck_meter m={0};
        m.frames=frames;
        float minimum=s->wet[2][0];
        for (size_t i=0; i<frames; ++i) {
            if (s->wet[2][i]<minimum) minimum=s->wet[2][i];
            for (size_t c=0;c<2;++c) {
                const float x=fabsf(in[c][i]);
                if (x>m.input_peak[c]) m.input_peak[c]=x;
            }
        }
        m.minimum_gain=(float)(minimum*s->inverse_makeup);
        m.final_gain=(float)(s->wet[2][frames-1]*s->inverse_makeup);
        if (m.minimum_gain>1) m.minimum_gain=1;
        if (m.final_gain>1) m.final_gain=1;
        s->meter=m;
    }
    for (size_t i=0; i<frames; ++i) {
        if (s->elapsed < 64) ++s->elapsed;
        const double mix = current(s);
        for (size_t c=0; c<2; ++c) {
            const float dry = in[c][i];
            out[c][i] = mix == 0 ? dry : (float)((1-mix)*dry + mix*s->wet[c][i]);
        }
    }
    if (s->unity) for (size_t c=0;c<2;++c) {
        float peak=0;
        for (size_t i=0;i<frames;++i) {
            const float x=fabsf(out[c][i]);
            if (x>peak) peak=x;
        }
        s->meter.output_peak[c]=peak;
    }
    return PORTABLE_DSP_C_OK;
}

int32_t duck_process_interleaved(duck_insert *s, float *audio, size_t frames, size_t samples,
                                 const float *key, size_t key_channels, size_t key_samples,
                                 const portable_dsp_c_compressor_curve_event *events, size_t count) {
    if (!s || frames > s->maximum || samples != 2*frames || key_channels > 2 ||
        key_samples != frames*key_channels || (!key != !key_channels) ||
        count > frames || (count && !events) || (frames && !audio))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    if (!frames) return PORTABLE_DSP_C_OK;
    if (key) {
        // Mono keys can be shorter than the stereo destination.
        const uintptr_t a = (uintptr_t)audio, k = (uintptr_t)key;
        if (a <= k ? k-a < samples*sizeof(float) : a-k < key_samples*sizeof(float))
            return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    float *left = s->wet[0]+2*s->maximum, *right = left+s->maximum;
    float *kl = right+s->maximum, *kr = kl+s->maximum;
    for (size_t i=0; i<frames; ++i) {
        left[i] = audio[2*i];
        right[i] = audio[2*i+1];
        if (key_channels == 2) {
            kl[i] = key[2*i];
            kr[i] = key[2*i+1];
        }
    }
    const float *in[] = {left,right};
    float *out[] = {left,right};
    const float *detector[] = {key_channels == 1 ? key : kl,kr};
    const int32_t rc = duck_process(s,in,out,frames,key ? detector : NULL,key_channels,events,count);
    if (rc) return rc;
    for (size_t i=0; i<frames; ++i) {
        audio[2*i] = left[i];
        audio[2*i+1] = right[i];
    }
    return PORTABLE_DSP_C_OK;
}

// DCK1 uses little-endian IEEE binary32/binary64, never struct padding.
typedef char duck_ieee_sizes[(sizeof(float)==4 && sizeof(double)==8 &&
    FLT_RADIX==2 && FLT_MANT_DIG==24 && DBL_MANT_DIG==53) ? 1 : -1];

static void put32(uint8_t *p, uint32_t v) {
    for (unsigned i=0;i<4;++i) p[i]=(uint8_t)(v>>(8*i));
}
static uint32_t get32(const uint8_t *p) {
    uint32_t v=0;
    for (unsigned i=0;i<4;++i) v |= (uint32_t)p[i]<<(8*i);
    return v;
}
static void put_double(uint8_t *p, double d) {
    uint64_t v;
    memcpy(&v,&d,sizeof v);
    put32(p,(uint32_t)v);
    put32(p+4,(uint32_t)(v>>32));
}
static double get_double(const uint8_t *p) {
    uint64_t v=get32(p) | ((uint64_t)get32(p+4)<<32);
    double d;
    memcpy(&d,&v,sizeof d);
    return d;
}
static uint32_t checksum(const uint8_t *p) {
    uint32_t crc=UINT32_MAX;
    for (size_t i=0;i<52;++i) {
        crc ^= p[i];
        for (unsigned bit=0;bit<8;++bit)
            crc=(crc>>1) ^ ((crc&1) ? UINT32_C(0xedb88320) : 0);
    }
    return ~crc;
}

int32_t duck_save_settings(const duck_insert *s, uint8_t *data, size_t bytes) {
    if (!s || !data || bytes!=DUCK_SETTINGS_BYTES) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    const portable_dsp_c_compressor_settings *cfg=&s->settings;
    memcpy(data,"DCK1",4);
    put32(data+4,s->hz);
    put_double(data+8,cfg->threshold_db);
    put_double(data+16,cfg->ratio);
    put_double(data+24,cfg->knee_db);
    put32(data+32,(uint32_t)cfg->attack_frames);
    put32(data+36,(uint32_t)cfg->release_frames);
    put_double(data+40,cfg->makeup_db);
    uint32_t mix;
    memcpy(&mix,&s->target,sizeof mix);
    put32(data+48,mix);
    put32(data+52,checksum(data));
    return PORTABLE_DSP_C_OK;
}

int32_t duck_restore_stopped(duck_insert *s, const uint8_t *data, size_t bytes) {
    if (!s || !data || bytes!=DUCK_SETTINGS_BYTES || memcmp(data,"DCK1",4) ||
        get32(data+4)!=s->hz || get32(data+52)!=checksum(data))
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    const portable_dsp_c_compressor_settings cfg={
        get_double(data+8), get_double(data+16), get_double(data+24),
        get32(data+32), get32(data+36), get_double(data+40)
    };
    const uint32_t bits=get32(data+48);
    float mix;
    memcpy(&mix,&bits,sizeof mix);
    if (!(mix>=0 && mix<=1)) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    // Allocate and validate a replacement first. No callback may run here.
    portable_dsp_c_compressor *replacement=NULL;
    int32_t rc=portable_dsp_c_compressor_create_with_curve(
        s->hz,s->maximum,s->unity ? 3 : 2,s->maximum,&cfg,&replacement);
    if (rc) return rc;
    portable_dsp_c_compressor_destroy(s->compressor);
    s->compressor=replacement;
    s->settings=cfg;
    if (s->unity) s->inverse_makeup=pow(10.,-cfg.makeup_db/20.);
    s->meter=(duck_meter){0};
    s->target=s->start=mix;
    s->elapsed=64;
    return PORTABLE_DSP_C_OK;
}
