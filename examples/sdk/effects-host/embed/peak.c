// SPDX-License-Identifier: MIT
#include <peak_insert.h>
#include <float.h>
#include <math.h>
#include <stdio.h>
#include <string.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr,"peak test line %d: %s\n",__LINE__,#x); return 1; } } while (0)

static int test(unsigned hz) {
    peak_insert *s=NULL;
    size_t latency=99,written=99;
    CHECK(peak_create(hz,128,0,0,3,0,1,&s)!=0 && !s);
    CHECK(!peak_create(hz,128,0,0,3,4096,1,&s));
    CHECK(!peak_latency(s,&latency) && latency==3);
    float l[]={.5f,2,.25f,0,0}, r[]={-.25f,-.5f,.125f,0,-4};
    CHECK(!peak_process(s,l,r,5));
    for (size_t i=0;i<3;++i) CHECK(!l[i] && !r[i]);
    CHECK(l[3]==.25f && r[3]==-.125f && l[4]==.5f && r[4]==-.125f);
    float tail[6]={9,9,9,9,9,9};
    CHECK(!peak_drain_lr(s,NULL,0,0,&written) && written==0);
    CHECK(!peak_drain_lr(s,tail,1,2,&written) && written==1);
    CHECK(tail[0]==.0625f && tail[1]==.03125f && tail[2]==9);
    CHECK(peak_process_lr(s,tail,1,2)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_drain(s,tail,tail+3,3,&written) && written==2);
    CHECK(!tail[0] && !tail[3] && !tail[1] && tail[4]==-1 && tail[2]==9 && tail[5]==9);
    CHECK(!peak_drain(s,tail,tail+3,3,&written) && !written);
    CHECK(!peak_reset(s,1));
    float short_clip[]={-1,2};
    CHECK(!peak_process_lr(s,short_clip,1,2) && !short_clip[0] && !short_clip[1]);
    CHECK(!peak_drain_lr(s,tail,3,6,&written) && written==3);
    CHECK(!tail[0] && !tail[1] && !tail[2] && !tail[3] && tail[4]==-.5f && tail[5]==1);
    // Fill a fixed host packet. A rejected write must not consume the tail.
    for (int planar=0;planar<2;++planar) {
        CHECK(!peak_reset(s,1));
        float packet[14], final[]={-1,2};
        for (size_t i=0;i<14;++i) packet[i]=9;
        CHECK(!peak_process_lr(s,final,1,2));
        written=99;
        CHECK(peak_fill_tail_lr(s,packet+1,6,11,&written)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(peak_fill_tail(s,packet+1,packet+6,6,&written)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(written==99);
        for (size_t i=0;i<14;++i) CHECK(packet[i]==9);
        CHECK(!peak_fill_tail_lr(s,NULL,0,0,&written) && !written);
        if (planar) CHECK(!peak_fill_tail(s,packet+1,packet+7,6,&written));
        else CHECK(!peak_fill_tail_lr(s,packet+1,6,12,&written));
        CHECK(written==3 && packet[0]==9 && packet[13]==9);
        for (size_t i=0;i<6;++i) {
            CHECK(packet[1+(planar ? i : 2*i)]==(i==2 ? -.5f : 0.f));
            CHECK(packet[1+(planar ? 6+i : 2*i+1)]==(i==2 ? 1.f : 0.f));
        }
        CHECK(!peak_fill_tail_lr(s,packet+1,6,12,&written) && !written);
        for (size_t i=1;i<=12;++i) CHECK(!packet[i]);
    }
    peak_destroy(s);

    peak_insert *ref=NULL;
    CHECK(!peak_create(hz,128,-3,71,0,0,1,&s));
    CHECK(!peak_create(hz,128,-3,71,0,0,1,&ref));
    CHECK(!peak_latency(s,&latency) && latency==0);
    CHECK(!peak_process_lr(s,NULL,0,0));
    CHECK(!peak_set_trim(s,3) && !peak_set_trim(ref,3));
    CHECK(peak_set_trim(s,NAN)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    float a[128],b[128],lr[256];
    for (size_t i=0;i<128;++i) {
        a[i]=lr[2*i]=i==21 ? 4 : .125f;
        b[i]=lr[2*i+1]=i==76 ? -2 : -.0625f;
    }
    CHECK(peak_process(s,a,a+1,10)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(peak_process_lr(s,lr,128,255)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_process_lr(ref,lr,128,256));
    CHECK(!peak_process(s,a,b,23));
    b[127]=NAN;
    CHECK(peak_process(s,a+23,b+23,105)==PORTABLE_DSP_C_NUMERIC_ERROR && isnan(b[127]));
    b[127]=FLT_MAX;
    CHECK(peak_process(s,a+23,b+23,105)==PORTABLE_DSP_C_NUMERIC_ERROR);
    b[127]=-.0625f;
    CHECK(!peak_set_trim(s,3));
    CHECK(!peak_process(s,a+23,b+23,105));
    for (size_t i=0;i<128;++i) {
        CHECK(a[i]==lr[2*i] && b[i]==lr[2*i+1]);
        CHECK(fabs(a[i])<=pow(10.,-3./20) && fabs(b[i])<=pow(10.,-3./20));
    }
    CHECK(!peak_drain_lr(s,tail,3,6,&written) && !written);
    CHECK(!peak_reset(s,1) && !peak_set_trim(s,0));
    float pair[]={.25f,-.25f};
    CHECK(!peak_process_lr(s,pair,1,2) && pair[0]==.25f*63/64);
    CHECK(!peak_set_trim(s,1));
    pair[0]=.25f;
    CHECK(!peak_process_lr(s,pair,1,2) && pair[0]==.25f*(63.f/64+1.f/4096));
    peak_destroy(s);
    peak_destroy(ref);
    return 0;
}
int main(void) { return test(44100) || test(48000); }
