// SPDX-License-Identifier: MIT
#include <duck_insert.h>
#include <math.h>
#include <stdio.h>
#include <string.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr,"duck test line %d\n",__LINE__); return 1; } } while (0)

// Compare with a continuous planar reference across both layout switches.
static int compare_layouts(unsigned hz, size_t channels) {
    duck_insert *ref=NULL, *fx=NULL;
    portable_dsp_c_compressor_settings cfg={-9,3,4,11,73,1};
    CHECK(!duck_create(hz,128,&cfg,.875f,&ref));
    CHECK(!duck_create(hz,128,&cfg,.875f,&fx));
    CHECK(!duck_set_mix(ref,.25f) && !duck_set_mix(fx,.25f));
    float l[128],r[128],kl[128],kr[128],audio[256],key[256],before[256];
    float a[128],b[128];
    for (size_t i=0;i<128;++i) {
        l[i]=audio[2*i]=(float)(i%13)/16;
        r[i]=audio[2*i+1]=-(float)(i%7)/8;
        kl[i]=i<31 ? .125f : .5f;
        kr[i]=i<53 ? 1.f : 0;
        if (channels) key[i*channels]=kl[i];
        if (channels==2) key[2*i+1]=kr[i];
    }
    const float *in[]={l,r}, *side[]={kl,kr};
    float *out[]={a,b};
    portable_dsp_c_compressor_curve_event ev[]={{9,-18,4},{76,-6,2}};
    CHECK(!duck_process(ref,in,out,128,channels ? side : NULL,channels,ev,2));
    float *begin[]={l,r};
    CHECK(!duck_process(fx,in,begin,9,channels ? side : NULL,channels,NULL,0));
    for (size_t i=0;i<9;++i) CHECK(l[i]==a[i] && r[i]==b[i]);
    float *lr=audio+18;
    float *det=channels ? key+9*channels : NULL;
    ev[0].frame_offset=0;
    ev[1].frame_offset=67;
    memcpy(before,audio,sizeof audio);
    CHECK(!duck_process_interleaved(fx,NULL,0,0,NULL,0,0,NULL,0));
    CHECK(duck_process_interleaved(fx,lr,68,135,det,channels,68*channels,ev,2)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(duck_process_interleaved(fx,lr,68,136,det,channels,68*channels+1,ev,2)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(duck_process_interleaved(fx,lr,68,136,lr+135,1,68,ev,2)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(duck_process_interleaved(fx,lr,68,136,lr-1,1,68,ev,2)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    if (channels) {
        float saved=det[68*channels-1];
        det[68*channels-1]=NAN;
        CHECK(duck_process_interleaved(fx,lr,68,136,det,channels,68*channels,ev,2)==PORTABLE_DSP_C_NUMERIC_ERROR);
        det[68*channels-1]=saved;
    }
    CHECK(!memcmp(before,audio,sizeof audio));
    CHECK(!duck_process_interleaved(fx,lr,68,136,det,channels,68*channels,ev,2));
    for (size_t i=9;i<77;++i) CHECK(audio[2*i]==a[i] && audio[2*i+1]==b[i]);
    CHECK(!memcmp(audio+154,before+154,102*sizeof(float)));
    const float *rest[]={l+77,r+77}, *end_key[]={kl+77,kr+77};
    float *end[]={l+77,r+77};
    CHECK(!duck_process(fx,rest,end,51,channels ? end_key : NULL,channels,NULL,0));
    for (size_t i=77;i<128;++i) CHECK(l[i]==a[i] && r[i]==b[i]);
    duck_destroy(fx);
    duck_destroy(ref);
    return 0;
}

static int check(unsigned hz) {
    for (size_t c=0;c<=2;++c) CHECK(!compare_layouts(hz,c));
    duck_insert *s = NULL;
    portable_dsp_c_compressor_settings cfg = {0,2,0,0,0,0};
    CHECK(!duck_create(hz,128,&cfg,1,&s));
    float l[128], r[128], zero[128]={0}, hot[128];
    for (size_t i=0;i<128;++i) { l[i]=1; r[i]=-.5f; hot[i]=4; }
    const float *in[]={l,r}, *key[]={zero,hot};
    float *out[]={l,r};
    CHECK(!duck_process(s,NULL,NULL,0,NULL,0,NULL,0));
    CHECK(!duck_process(s,in,out,1,key,2,NULL,0));
    CHECK(l[0]==.5f && r[0]==-.25f && hot[0]==4);
    l[0]=4; r[0]=1;
    CHECK(!duck_process(s,in,out,1,NULL,0,NULL,0));
    CHECK(l[0]==2 && r[0]==.5f);
    l[0]=1; r[0]=-.5f;
    CHECK(!duck_set_mix(s,0));
    CHECK(duck_set_mix(s,NAN)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(duck_process(s,in,out,129,key,2,NULL,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(duck_process(s,in,out,64,NULL,1,NULL,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(duck_process(s,in,out,64,in,2,NULL,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    portable_dsp_c_compressor_curve_event bad[]={{0,0,1},{63,0,1}};
    hot[63]=NAN;
    CHECK(duck_process(s,in,out,64,key,2,bad,2)==PORTABLE_DSP_C_NUMERIC_ERROR);
    hot[63]=4;
    bad[1].frame_offset=0;
    CHECK(duck_process(s,in,out,64,key,2,bad,2)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    for (size_t i=0;i<64;++i) CHECK(l[i]==1 && r[i]==-.5f);
    CHECK(!duck_process(s,in,out,17,key,2,NULL,0));
    CHECK(l[0]==.5f+1.f/128 && l[16]==.5f+17.f/128);
    CHECK(!duck_set_mix(s,0));
    CHECK(!duck_process(s,in,out,47,key,2,NULL,0) && l[46]==1);
    CHECK(!duck_set_mix(s,1));
    CHECK(!duck_reset(s));
    CHECK(!duck_process(s,in,out,64,key,2,bad,1) && l[46]==1);
    CHECK(!duck_reset(s));
    CHECK(!duck_process(s,in,out,64,key,2,NULL,0) && l[46]==1);
    duck_destroy(s);

    // Envelope, mix and automation must survive arbitrary host boundaries.
    cfg.attack_frames=7; cfg.release_frames=31;
    duck_insert *other=NULL;
    CHECK(!duck_create(hz,128,&cfg,1,&s));
    CHECK(!duck_create(hz,128,&cfg,1,&other));
    float a[2][128], b[2][128];
    float *whole[]={a[0],a[1]}, *split[]={b[0],b[1]};
    for (size_t i=47;i<128;++i) hot[i]=0;
    portable_dsp_c_compressor_curve_event ev={33,-12,4};
    CHECK(!duck_set_mix(s,.25f) && !duck_set_mix(other,.25f));
    CHECK(!duck_process(s,in,whole,128,key+1,1,&ev,1));
    CHECK(!duck_process(other,in,split,33,key+1,1,NULL,0));
    const float *rest[]={l+33,r+33}, *side[]={hot+33};
    float *tail[]={b[0]+33,b[1]+33};
    ev.frame_offset=0;
    CHECK(!duck_process(other,rest,tail,95,side,1,&ev,1));
    CHECK(!memcmp(a,b,sizeof a));
    CHECK(a[0][47]<a[0][127]);
    duck_destroy(other);
    duck_destroy(s);
    return 0;
}
// Independent vectors from Python struct.pack("<4sIdddIIdf", ...) + zlib.crc32.
static int recall(unsigned hz) {
    static const uint8_t expected[][DUCK_SETTINGS_BYTES]={
        {68,67,75,49,68,172,0,0,0,0,0,0,0,128,
         50,192,0,0,0,0,0,0,10,64,0,0,0,0,
         0,0,16,64,11,0,0,0,73,0,0,0,0,0,
         0,0,0,0,244,63,0,0,192,62,59,1,86,208},
        {68,67,75,49,128,187,0,0,0,0,0,0,0,128,
         50,192,0,0,0,0,0,0,10,64,0,0,0,0,
         0,0,16,64,11,0,0,0,73,0,0,0,0,0,
         0,0,0,0,244,63,0,0,192,62,255,40,44,119},
        {68,67,75,49,128,187,0,0,0,0,0,0,0,128,
         50,192,0,0,0,0,0,0,0,0,0,0,0,0,
         0,0,16,64,11,0,0,0,73,0,0,0,0,0,
         0,0,0,0,244,63,0,0,192,62,57,206,42,65},
        {68,67,75,49,128,187,0,0,0,0,0,0,0,128,
         50,192,0,0,0,0,0,0,10,64,0,0,0,0,
         0,0,16,64,11,0,0,0,73,0,0,0,0,0,
         0,0,0,0,244,63,0,0,192,127,249,89,247,118},
        {68,67,75,50,128,187,0,0,0,0,0,0,0,128,
         50,192,0,0,0,0,0,0,10,64,0,0,0,0,
         0,0,16,64,11,0,0,0,73,0,0,0,0,0,
         0,0,0,0,244,63,0,0,192,62,139,95,181,61},
    };
    const uint8_t *gold=expected[hz==48000];
    const portable_dsp_c_compressor_settings cfg={-3,1,4,11,73,1.25};
    const portable_dsp_c_compressor_settings final={-18.5,3.25,4,11,73,1.25};
    duck_insert *fx=NULL,*ref=NULL;
    CHECK(!duck_create(hz,64,&cfg,1,&fx));
    CHECK(!duck_create(hz,64,&cfg,1,&ref));
    float audio[128],other[128];
    for (size_t i=0;i<128;++i) audio[i]=other[i]=(i%2 ? -.5f : 1.f);
    portable_dsp_c_compressor_curve_event events[]={{0,-6,2},{7,-18.5,3.25}};
    CHECK(!duck_set_mix(fx,.375f) && !duck_set_mix(ref,.375f));
    CHECK(!duck_process_interleaved(fx,audio,8,16,NULL,0,0,events,2));
    CHECK(!duck_process_interleaved(ref,other,8,16,NULL,0,0,events,2));
    uint8_t saved[DUCK_SETTINGS_BYTES], bad[DUCK_SETTINGS_BYTES];
    memset(saved,0xaa,sizeof saved);
    CHECK(duck_save_settings(fx,saved,sizeof saved-1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(saved[0]==0xaa && saved[55]==0xaa);
    CHECK(!duck_save_settings(fx,saved,sizeof saved));
    CHECK(!memcmp(saved,gold,sizeof saved));
    CHECK(duck_restore_stopped(fx,saved,sizeof saved-1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(duck_restore_stopped(fx,expected[hz!=48000],sizeof saved)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    for (size_t i=0;i<sizeof saved;++i) {
        memcpy(bad,saved,sizeof bad);
        bad[i]^=1;
        CHECK(duck_restore_stopped(fx,bad,sizeof bad)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    }
    // Correct checksum but invalid ratio, mix or version.
    if (hz==48000) for (size_t i=2;i<5;++i)
        CHECK(duck_restore_stopped(fx,expected[i],sizeof saved)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    float key[]={1.f,NAN};
    CHECK(duck_process_interleaved(fx,audio,2,4,key,1,2,events,1)==PORTABLE_DSP_C_NUMERIC_ERROR);
    CHECK(!duck_save_settings(fx,bad,sizeof bad) && !memcmp(saved,bad,sizeof saved));
    CHECK(!duck_process_interleaved(fx,audio,64,128,NULL,0,0,NULL,0));
    CHECK(!duck_process_interleaved(ref,other,64,128,NULL,0,0,NULL,0));
    CHECK(!memcmp(audio,other,sizeof audio));
    duck_destroy(fx);
    duck_destroy(ref);

    // Reopen at a different maximum, with deliberately different defaults.
    const portable_dsp_c_compressor_settings defaults={0,1,0,0,0,0};
    CHECK(!duck_create(hz,128,&defaults,0,&fx));
    CHECK(!duck_create(hz,64,&final,.375f,&ref));
    CHECK(!duck_restore_stopped(fx,saved,sizeof saved));
    CHECK(!duck_save_settings(fx,bad,sizeof bad) && !memcmp(bad,gold,sizeof bad));
    float l[64],r[64],k[64];
    for (size_t i=0;i<64;++i) {
        l[i]=other[2*i]=.5f;
        r[i]=other[2*i+1]=-.25f;
        k[i]=i<23 ? 1.f : 0.f;
    }
    const float *in[]={l,r}, *detector[]={k};
    float *out[]={l,r};
    CHECK(!duck_process(fx,in,out,64,detector,1,NULL,0));
    CHECK(!duck_process_interleaved(ref,other,64,128,k,1,64,NULL,0));
    for (size_t i=0;i<64;++i) CHECK(l[i]==other[2*i] && r[i]==other[2*i+1]);
    CHECK(l[22]<.5f && l[63]>l[22]);
    duck_destroy(fx);
    duck_destroy(ref);
    return 0;
}

static int meter_check(unsigned hz) {
    duck_insert *fx=NULL,*plain=NULL;
    const portable_dsp_c_compressor_settings cfg={0,2,0,0,0,0};
    CHECK(!duck_create_metered(hz,64,&cfg,.5f,&fx));
    CHECK(!duck_create(hz,64,&cfg,.5f,&plain));
    duck_meter m;
    CHECK(duck_read_meter(plain,&m)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!duck_read_meter(fx,&m) && !m.frames);
    // Silent program, active key. The unity probe is never in the detector.
    float l[4]={0}, r[4]={0}, kl[4]={0}, kr[4]={4,16,1,4};
    const float *in[]={l,r}, *key[]={kl,kr};
    float *out[]={l,r};
    CHECK(!duck_process(fx,in,out,4,key,2,NULL,0));
    CHECK(!duck_read_meter(fx,&m) && m.frames==4);
    CHECK(m.minimum_gain==.25f && m.final_gain==.5f);
    CHECK(!m.input_peak[0] && !m.input_peak[1] && !m.output_peak[0] && !m.output_peak[1]);
    CHECK(!duck_process(fx,NULL,NULL,0,NULL,0,NULL,0));
    kr[3]=NAN;
    CHECK(duck_process(fx,in,out,4,key,2,NULL,0)==PORTABLE_DSP_C_NUMERIC_ERROR);
    CHECK(!duck_read_meter(fx,&m) && m.frames==4 && m.minimum_gain==.25f && m.final_gain==.5f);
    kr[3]=4;
    float a[]={-2,.5f,1,-.25f,1,.25f,1,.25f}, b[8];
    memcpy(b,a,sizeof a);
    CHECK(!duck_process_interleaved(fx,a,4,8,kr,1,4,NULL,0));
    CHECK(!duck_process_interleaved(plain,b,4,8,kr,1,4,NULL,0));
    CHECK(!memcmp(a,b,sizeof a) && !duck_read_meter(fx,&m));
    CHECK(m.input_peak[0]==2 && m.input_peak[1]==.5f);
    CHECK(m.output_peak[0]==1.5f && m.output_peak[1]==.375f);
    CHECK(!duck_process(fx,in,out,4,key,1,NULL,0));
    CHECK(!duck_read_meter(fx,&m) && m.minimum_gain==1 && m.final_gain==1);
    CHECK(!duck_set_mix(fx,0) && !duck_reset(fx));
    CHECK(!duck_read_meter(fx,&m) && !m.frames);
    l[0]=16;
    CHECK(!duck_process(fx,in,out,4,NULL,0,NULL,0));
    CHECK(!duck_read_meter(fx,&m) && m.minimum_gain==.25f && m.final_gain==1);
    CHECK(m.output_peak[0]==16 && l[0]==16);
    // DCK1 omits transient readings and the host's metering choice.
    uint8_t state[DUCK_SETTINGS_BYTES];
    duck_destroy(plain);
    const portable_dsp_c_compressor_settings makeup={-12.041199826559248,2,0,0,0,6.020599913279624};
    CHECK(!duck_create(hz,64,&makeup,1,&plain));
    CHECK(!duck_save_settings(plain,state,sizeof state));
    CHECK(!duck_restore_stopped(fx,state,sizeof state));
    CHECK(!duck_read_meter(fx,&m) && !m.frames);
    l[0]=.0625f;
    CHECK(!duck_process(fx,in,out,4,NULL,0,NULL,0));
    CHECK(!duck_read_meter(fx,&m) && m.minimum_gain==1 && m.output_peak[0]==.125f);
    CHECK(!duck_process(fx,in,out,4,key+1,1,NULL,0));
    CHECK(!duck_read_meter(fx,&m) && m.minimum_gain==.125f && m.final_gain==.25f);
    CHECK(m.output_peak[0]==.0625f);
    duck_destroy(plain);
    duck_destroy(fx);
    return 0;
}

int main(void) { return meter_check(44100) || meter_check(48000) || check(44100) || check(48000) || recall(44100) || recall(48000); }
