// SPDX-License-Identifier: MIT
#include "ping_insert.h"
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CHECK(x) do { if (!(x)) { fprintf(stderr, "line %d: %s\n", __LINE__, #x); exit(1); } } while (0)

static void reject_bad_planes(ping_insert *s) {
    float buf[20] = {.5f, .25f, .125f, .75f};
    float before[20];
    memcpy(before, buf, sizeof buf);
    const float *in[] = {buf, buf+4};
    float *out[] = {buf+8, buf+12};
    const int32_t bad = PORTABLE_DSP_C_INVALID_ARGUMENT;
    CHECK(!ping_process_planar(s, NULL, NULL, 0, 2, NULL, 0));
    CHECK(ping_process_planar(s, NULL, NULL, 0, 1, NULL, 0) == bad);
    CHECK(ping_process_planar(s, in, out, 1026, 2, NULL, 0) == bad);
    CHECK(ping_process_planar(s, NULL, out, 4, 2, NULL, 0) == bad);
    CHECK(ping_process_planar(s, in, NULL, 4, 2, NULL, 0) == bad);
    const portable_dsp_c_gain_event ev = {4, 1, 64};
    CHECK(ping_process_planar(s, in, out, 4, 2, &ev, 1) == bad);
    float *invalid[] = {NULL, buf+1, buf+4, buf+7, buf+12, buf+15};
    for (size_t i=0; i<sizeof invalid/sizeof *invalid; ++i) {
        out[0] = invalid[i];
        CHECK(ping_process_planar(s, in, out, 4, 2, NULL, 0) == bad);
    }
    out[0] = buf+8;
    buf[7] = NAN;
    CHECK(ping_process_planar(s, in, out, 4, 2, NULL, 0) == bad);
    buf[7] = 0.f;
    CHECK(!memcmp(before, buf, sizeof buf));
}

static void compare(unsigned hz) {
    ping_insert *ref = NULL, *mixed = NULL;
    CHECK(!ping_create(hz, 1025, &ref) && !ping_create(hz, 1025, &mixed));
    const size_t widths[] = {1, 7, 64, 127, 256, 511, 1025};
    for (unsigned pass=0; pass<2; ++pass) {
        if (pass) CHECK(!ping_reset(ref) && !ping_reset(mixed));
        for (unsigned k=0; k<140; ++k) {
            const size_t n = widths[k%7];
            float a[1025], b[1025], c[1027], d[1027], packed[2050], copy[2050];
            for (size_t i=0; i<n; ++i) {
                packed[2*i] = a[i] = (float)((int)((i+k)%31)-15)/32.f;
                packed[2*i+1] = b[i] = (float)((int)((i+2*k)%17)-8)/16.f;
            }
            memcpy(copy, packed, 2*n*sizeof(float));
            const portable_dsp_c_gain_event ev = {n-1, (k%2) ? .25f : 1.f, 64};
            CHECK(!ping_process(ref, packed, n, 2*n, &ev, 1));
            if (k%7 == 1) reject_bad_planes(mixed);
            if (k%5 == 0) {
                CHECK(!ping_process(mixed, copy, n, 2*n, &ev, 1));
                CHECK(!memcmp(copy, packed, 2*n*sizeof(float)));
                continue;
            }
            const float *in[] = {a, b};
            float *out[] = {k&1 ? a : c+1, k&2 ? b : d+1};
            c[0] = d[0] = c[n+1] = d[n+1] = 9.f;
            CHECK(!ping_process_planar(mixed, in, out, n, 2, &ev, 1));
            CHECK(c[0]==9.f && c[n+1]==9.f && d[0]==9.f && d[n+1]==9.f);
            for (size_t i=0; i<n; ++i) {
                CHECK(out[0][i]==packed[2*i] && out[1][i]==packed[2*i+1]);
                if (out[0]!=a) CHECK(a[i]==copy[2*i]);
                if (out[1]!=b) CHECK(b[i]==copy[2*i+1]);
            }
        }
    }
    ping_destroy(ref);
    ping_destroy(mixed);
}

static void packets(unsigned hz, size_t limit) {
    ping_insert *ref=NULL, *small=NULL;
    CHECK(!ping_create(hz, 1025, &ref) && !ping_create(hz, limit, &small));
    float l[1025], r[1025], a[1025], b[1025];
    const float *in[]={l,r};
    float *out[]={a,b}, *same[]={l,r};
    const portable_dsp_c_gain_event ev[]={{0,1,64},{63,.5f,64},{64,0,64},{65,1,64},
                                         {127,.75f,0},{128,.5f,128},{1024,0,64}};
    for (unsigned k=0; k<16; ++k) {
        for (size_t i=0; i<1025; ++i) {
            l[i]=(float)((int)(i%19)-9)/16.f;
            r[i]=(float)((int)(i%17)-8)/16.f;
            a[i]=b[i]=3.f;
        }
        portable_dsp_c_gain_event bad[]={{0,1,1},{1025,0,1}};
        CHECK(ping_process_planar_packet(small,in,out,1025,2,bad,2)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        const float last=r[1024];
        r[1024]=NAN;
        CHECK(ping_process_planar_packet(small,in,out,1025,2,ev,7)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        r[1024]=last;
        for (size_t i=0;i<1025;++i) CHECK(a[i]==3.f && b[i]==3.f);
        CHECK(!ping_process_planar(ref,in,out,1025,2,ev,7));
        CHECK(!ping_process_planar_packet(small,in,same,1025,2,ev,7));
        CHECK(!memcmp(l,a,sizeof l) && !memcmp(r,b,sizeof r));
    }
    ping_destroy(ref);
    ping_destroy(small);
}

static void dense(size_t limit) {
    ping_insert *s=NULL, *ref=NULL;
    CHECK(!ping_create(48000,limit,&s) && !ping_create(48000,1,&ref));
    enum { n=257 };
    float l[n], r[n], a[n], b[n];
    const float *in[]={l,r};
    float *out[]={a,b};
    portable_dsp_c_gain_event events[n];
    for (size_t k=0; k<64; ++k) {
        for (size_t i=0; i<n; ++i) {
            l[i]=i==0 ? .5f : -.125f;
            r[i]=(float)(i%7)/8.f;
            a[i]=b[i]=3.f;
            events[i]=(portable_dsp_c_gain_event){i, (float)((i+k)%9)/8.f, (i%3)*8};
        }
        events[n-1].frame_offset=n-2;
        CHECK(ping_process_planar_packet(s,in,out,n,2,events,n)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        events[n-1].frame_offset=n-1;
        const float gain=events[n-1].linear_gain;
        events[n-1].linear_gain=NAN;
        CHECK(ping_process_planar_packet(s,in,out,n,2,events,n)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        events[n-1].linear_gain=gain;
        CHECK(ping_process_planar(s,in,out,n,2,events,n)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        for (size_t i=0; i<n; ++i) CHECK(a[i]==3.f && b[i]==3.f);
        CHECK(!ping_process_planar_packet(s,in,out,n,2,events,n));
        for (size_t i=0; i<n; ++i) {
            float pair[]={l[i],r[i]};
            portable_dsp_c_gain_event event=events[i];
            CHECK(event.frame_offset==i);
            event.frame_offset=0;
            CHECK(!ping_process(ref,pair,1,2,&event,1));
            CHECK(pair[0]==a[i] && pair[1]==b[i]);
        }
    }
    ping_destroy(ref);
    ping_destroy(s);
}

static void stopped_seek(void) {
    ping_insert *active=NULL, *spare=NULL, *reference=NULL, *wrong=NULL;
    CHECK(!ping_create(48000,64,&active) && !ping_create(48000,64,&spare));
    CHECK(!ping_create(48000,64,&reference) && !ping_create(44100,64,&wrong));
    enum { len=6400, target=6005 };
    float l[len]={.5f}, r[len]={0}, a[len], b[len], x[len], y[len];
    l[5]=.25f;
    const float *in[]={l,r};
    float *out[]={a,b}, *ref[]={x,y};
    portable_dsp_c_gain_event ev[]={{5999,1,16},{target,.25f,8}};
    CHECK(!ping_process_planar_packet(reference,in,ref,len,2,ev,2));
    CHECK(!ping_process_planar_packet(active,in,out,6000,2,ev,1));
    const int bad=PORTABLE_DSP_C_INVALID_ARGUMENT;
    CHECK(ping_seek_stopped(active,active,in,len,target,ev,1)==bad);
    CHECK(ping_seek_stopped(active,wrong,in,len,target,ev,1)==bad);
    CHECK(ping_seek_stopped(active,spare,in,len,len,ev,1)==bad);
    CHECK(ping_seek_stopped(active,spare,in,len,target,ev,2)==bad);
    l[target-1]=NAN;
    CHECK(ping_seek_stopped(active,spare,in,len,target,ev,1)==bad);
    l[target-1]=0;
    const float *tail[]={l+6000,r+6000};
    portable_dsp_c_gain_event next={5,.25f,8};
    CHECK(!ping_process_planar_packet(active,tail,out,len-6000,2,&next,1));
    CHECK(b[0]!=0 && !memcmp(b,y+6000,(len-6000)*sizeof(float)));
    CHECK(!ping_seek_stopped(active,spare,in,len,target,ev,1));
    next.frame_offset=0;
    const float *resume[]={l+target,r+target};
    CHECK(!ping_process_planar_packet(active,resume,out,len-target,2,&next,1));
    CHECK(!memcmp(a,x+target,(len-target)*sizeof(float)));
    CHECK(b[0]!=0 && !memcmp(b,y+target,(len-target)*sizeof(float)));
    CHECK(!ping_seek_stopped(active,spare,NULL,len,0,NULL,0));
    CHECK(!ping_process_planar_packet(active,in,out,len,2,ev,2));
    CHECK(!memcmp(a,x,sizeof a) && !memcmp(b,y,sizeof b));
    ping_destroy(wrong);
    ping_destroy(reference);
    ping_destroy(spare);
    ping_destroy(active);
}

int main(void) {
    stopped_seek();
    dense(1);
    dense(16);
    dense(64);
    dense(257);
    packets(44100,1);
    packets(44100,64);
    packets(48000,64);
    packets(48000,127);
    compare(44100);
    compare(48000);
    return 0;
}
