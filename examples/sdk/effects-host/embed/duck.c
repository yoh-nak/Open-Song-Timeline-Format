// SPDX-License-Identifier: MIT
#include <duck_insert.h>
#include <math.h>
#include <stdio.h>
#include <string.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr,"duck test line %d\n",__LINE__); return 1; } } while (0)

static int check(unsigned hz) {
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
int main(void) { return check(44100) || check(48000); }
