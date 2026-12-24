// SPDX-License-Identifier: MIT
#include <peak_insert.h>
#include <peak_display.h>
#include <peak_queue.h>
#include <float.h>
#include <math.h>
#include <stdio.h>
#include <string.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr,"peak test line %d: %s\n",__LINE__,#x); return 1; } } while (0)

static int bypass_test(unsigned hz) {
    peak_insert *s=NULL;
    CHECK(peak_create_bypassable(hz,128,0,0,3,23,1,&s)==PORTABLE_DSP_C_RESOURCE_LIMIT && !s);
    CHECK(!peak_create_bypassable(hz,128,0,0,3,4096,2,&s));
    CHECK(peak_set_bypass(s,2)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_set_bypass(s,1));
    float left[128],right[128],lr[256];
    for (size_t i=0;i<128;++i) {
        left[i]=lr[2*i]=.25f;
        right[i]=lr[2*i+1]=-.125f;
    }
    CHECK(!peak_process(s,left,right,17));
    CHECK(!left[0] && !left[1] && !left[2]);
    CHECK(left[3]==.5f-.25f*4/64 && left[16]==.5f-.25f*17/64);
    CHECK(!peak_set_bypass(s,0));
    lr[33]=NAN;
    CHECK(peak_process_lr(s,lr,17,34)==PORTABLE_DSP_C_NUMERIC_ERROR);
    CHECK(lr[0]==.25f && isnan(lr[33]));
    lr[33]=-.125f;
    CHECK(!peak_process_lr(s,lr,17,34));
    CHECK(lr[0]==.5f-.25f*16/64 && lr[32]==.5f && lr[33]==-.25f);

    // Keep raw peaks, not the trimmed or capped signal, on the delayed path.
    CHECK(!peak_set_bypass(s,1) && !peak_reset(s,0));
    float input[]={2,-1,3,-2,4,-3,5,-4};
    CHECK(!peak_process_lr(s,input,4,8));
    for (size_t i=0;i<6;++i) CHECK(input[i]==0);
    CHECK(input[6]==2 && input[7]==-1);
    size_t n=99,latency=0;
    CHECK(!peak_latency(s,&latency) && latency==3);
    CHECK(peak_drain(s,left,left,1,&n)==PORTABLE_DSP_C_INVALID_ARGUMENT && n==99);
    CHECK(!peak_drain(s,left,right,1,&n) && n==1 && left[0]==3 && right[0]==-2);
    CHECK(!peak_fill_tail_lr(s,lr,4,8,&n) && n==2);
    CHECK(lr[0]==4 && lr[1]==-3 && lr[2]==5 && lr[3]==-4);
    for (size_t i=4;i<8;++i) CHECK(!lr[i]);
    CHECK(!peak_reset(s,2) && !peak_set_bypass(s,0));
    float impulse[]={.25f,-.125f};
    CHECK(!peak_process_lr(s,impulse,1,2) && impulse[0]==0);
    CHECK(!peak_fill_tail(s,left,right,4,&n) && n==3);
    CHECK(left[2]==.25f+.25f*4/64 && right[2]==-.5f*left[2] && !left[3]);
    peak_destroy(s);

    // Compare with a continuously active reference after the return ramp.
    peak_insert *ref=NULL;
    CHECK(!peak_create_bypassable(hz,128,0,128,0,0,1,&s));
    CHECK(!peak_create(hz,128,0,128,0,0,1,&ref));
    CHECK(peak_set_bypass(ref,1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_set_bypass(s,1) && !peak_reset(s,1));
    float a[2]={4,-2}, b[2]={4,-2};
    CHECK(!peak_process_lr(s,a,1,2) && !peak_process_lr(ref,b,1,2));
    CHECK(a[0]==4 && b[0]==1);
    CHECK(!peak_set_bypass(s,0));
    for (size_t i=0;i<128;++i) left[i]=right[i]=lr[2*i]=lr[2*i+1]=.5f;
    CHECK(!peak_process(s,left,right,128) && !peak_process_lr(ref,lr,128,256));
    CHECK(left[0]>lr[0] && left[63]<.5f);
    for (size_t i=63;i<128;++i) CHECK(left[i]==lr[2*i] && right[i]==lr[2*i+1]);
    peak_destroy(s);
    peak_destroy(ref);
    return 0;
}

static int guard_test(unsigned hz) {
    peak_insert *s=NULL;
    CHECK(!peak_create(hz,8,0,0,0,4096,1,&s));
    CHECK(!peak_set_output_limit(s,.5f));
    float lr[]={1,-.25f,.125f,-.25f};
    CHECK(!peak_process_lr(s,lr,2,4));
    CHECK(lr[0]==.5f && lr[1]==-.125f && lr[2]==.125f && lr[3]==-.25f);
    peak_destroy(s);
    CHECK(!peak_create_bypassable(hz,8,0,0,3,4096,1,&s));
    CHECK(!peak_set_bypass(s,1) && !peak_reset(s,1));
    float l[]={2,1,2}, r[]={-1,-4,-1};
    CHECK(!peak_process(s,l,r,3));
    CHECK(!peak_set_output_limit(s,.5f));
    CHECK(peak_set_output_limit(s,NAN)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(peak_set_output_limit(s,-.1f)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(peak_set_output_limit(s,1.1f)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    size_t written=0;
    CHECK(!peak_drain(s,l,r,1,&written) && written==1 && l[0]==.5f && r[0]==-.25f);
    CHECK(!peak_set_output_limit(s,.25f));
    CHECK(!peak_drain_lr(s,lr,1,2,&written) && written==1 && lr[0]==.0625f && lr[1]==-.25f);
    CHECK(!peak_set_output_limit(s,0));
    lr[2]=lr[3]=9;
    CHECK(!peak_drain_lr(s,lr,2,4,&written) && written==1);
    CHECK(!lr[0] && !lr[1] && lr[2]==9 && lr[3]==9);
    CHECK(!peak_reset(s,1));
    float data[]={2,-1,2,-1,2,-1,2,-1};
    CHECK(!peak_process_lr(s,data,4,8) && !data[6] && !data[7]);
    CHECK(!peak_clear_output_limit(s));
    CHECK(!peak_process_lr(s,data,1,2) && data[0]==2 && data[1]==-1);
    CHECK(!peak_set_bypass(s,0) && !peak_set_output_limit(s,1));
    CHECK(!peak_process_lr(s,data,1,2) && data[0]==1 && data[1]==-.5f);
    peak_destroy(s);
    return 0;
}

static int ramp_test(unsigned hz) {
    peak_insert *s=NULL;
    CHECK(!peak_create(hz,8,0,0,3,4096,1,&s));
    CHECK(peak_ramp_output_limit(s,0,8)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_set_output_limit(s,1));
    float l[]={1,1,1,1,1,1,1,1}, r[]={-.5f,-.5f,-.5f,-.5f,-.5f,-.5f,-.5f,-.5f};
    CHECK(!peak_process(s,l,r,3));
    CHECK(!peak_ramp_output_limit(s,0,8));
    CHECK(!peak_process(s,l+3,r+3,2));
    CHECK(l[3]==.875f && l[4]==.75f && r[4]==-.375f);
    CHECK(peak_ramp_output_limit(s,NAN,1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(peak_ramp_output_limit(s,1,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_process(s,NULL,NULL,0));
    CHECK(peak_process(s,l,l,1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_process(s,l+5,r+5,1) && l[5]==.625f);
    CHECK(!peak_ramp_output_limit(s,1,3));
    CHECK(!peak_process(s,l+6,r+6,2) && l[6]==.75f && l[7]==.875f);
    size_t written=0;
    float lr[6];
    CHECK(!peak_drain_lr(s,lr,1,2,&written) && written==1 && lr[0]==1 && lr[1]==-.5f);
    CHECK(!peak_ramp_output_limit(s,0,2));
    CHECK(!peak_fill_tail(s,l,r,4,&written) && written==2);
    CHECK(l[0]==.5f && r[0]==-.25f && !l[1] && !r[1] && !l[2] && !l[3]);
    CHECK(!peak_ramp_output_limit(s,.25f,UINT32_MAX));
    CHECK(!peak_reset(s,1));
    float data[]={1,-.5f,1,-.5f,1,-.5f,1,-.5f};
    CHECK(!peak_process_lr(s,data,4,8) && data[6]==.25f);
    CHECK(!peak_ramp_output_limit(s,0,4) && !peak_set_output_limit(s,.75f));
    CHECK(!peak_process_lr(s,data,1,2) && data[0]==.75f);
    CHECK(!peak_ramp_output_limit(s,0,1) && !peak_clear_output_limit(s));
    CHECK(!peak_process_lr(s,data,1,2) && data[0]==1);
    peak_destroy(s);
    return 0;
}

static int events_test(unsigned hz) {
    peak_insert *a=NULL,*b=NULL;
    CHECK(!peak_create_bypassable(hz,16,0,7,3,4096,1,&a));
    CHECK(!peak_create_bypassable(hz,16,0,7,3,4096,1,&b));
    CHECK(!peak_set_bypass(a,1) && !peak_set_bypass(b,1));
    CHECK(!peak_set_trim(a,2) && !peak_set_trim(b,2));
    peak_limit_event list[]={{0,.75f,0},{3,.125f,7},{5,.5f,4},{15,0,4}};
    float l[16],r[16],lr[32],ref[32];
    for (size_t i=0;i<16;++i) {
        l[i]=ref[2*i]=1+i/16.f;
        r[i]=ref[2*i+1]=-.25f;
    }
    memcpy(lr,ref,sizeof lr);
    const peak_limit_event bad[]={{0,0,0},{16,0,0},{5,NAN,0},{5,2,0},{5,-1,1},{2,0,0}};
    CHECK(peak_process_events_lr(a,lr,16,32,list+1,1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(peak_process_events_lr(a,lr,16,32,NULL,1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(peak_process_events_lr(a,lr,16,32,list,17)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(peak_process_events(a,l,r,0,list,1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_process_events(a,NULL,NULL,0,NULL,0));
    for (size_t i=0;i<sizeof bad/sizeof *bad;++i) {
        peak_limit_event invalid[]={list[0],list[1],bad[i]};
        CHECK(peak_process_events_lr(a,lr,16,32,invalid,3)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(!memcmp(lr,ref,sizeof lr));
        CHECK(peak_ramp_output_limit(a,0,2)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    }
    CHECK(!peak_process_events(a,l,r,16,list,4));
    CHECK(!peak_set_output_limit(b,.75f));
    CHECK(!peak_process_lr(b,ref,3,6));
    CHECK(!peak_ramp_output_limit(b,.125f,7));
    CHECK(!peak_process_lr(b,ref+6,2,4));
    CHECK(!peak_ramp_output_limit(b,.5f,4));
    CHECK(!peak_process_lr(b,ref+10,10,20));
    CHECK(!peak_ramp_output_limit(b,0,4));
    CHECK(!peak_process_lr(b,ref+30,1,2));
    for (size_t i=0;i<16;++i) CHECK(l[i]==ref[2*i] && r[i]==ref[2*i+1]);
    size_t na=0,nb=0;
    CHECK(!peak_drain_lr(a,lr,16,32,&na) && !peak_drain_lr(b,ref,16,32,&nb));
    CHECK(na==3 && nb==3 && !memcmp(lr,ref,6*sizeof(float)) && lr[4]==0);
    peak_destroy(a);
    peak_destroy(b);
    return 0;
}

static int tail_events_test(unsigned hz) {
    for (int mode=0;mode<4;++mode) {
        peak_insert *s=NULL;
        CHECK(!peak_create_bypassable(hz,8,0,0,3,4096,1,&s));
        CHECK(!peak_set_bypass(s,1) && !peak_reset(s,1));
        float input[]={2,-1,2,-1,2,-1};
        CHECK(!peak_process_lr(s,input,3,6));
        float out[10];
        for (size_t i=0;i<10;++i) out[i]=9;
        size_t written=99;
        peak_limit_event events[]={{0,.75f,0},{1,.25f,2},{3,1,0},{4,NAN,0}};
        CHECK(peak_fill_tail_events_lr(s,out,5,10,&written,events,4)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(peak_drain_events(s,out,out+5,5,&written,events+1,1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(peak_drain_events_lr(s,out,5,9,&written,events,3)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(peak_fill_tail_events(s,out,out+5,5,&events[0].offset,events,3)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(written==99 && events[0].offset==0);
        for (size_t i=0;i<10;++i) CHECK(out[i]==9);
        if (mode==0) CHECK(!peak_drain_events(s,out,out+5,5,&written,events,3));
        if (mode==1) CHECK(!peak_drain_events_lr(s,out,5,10,&written,events,3));
        if (mode==2) CHECK(!peak_fill_tail_events(s,out,out+5,5,&written,events,3));
        if (mode==3) CHECK(!peak_fill_tail_events_lr(s,out,5,10,&written,events,3));
        CHECK(written==3);
        for (size_t i=0;i<5;++i) {
            const float suffix=mode<2 ? 9.f : 0.f;
            const float cap=.75f-.25f*i;
            CHECK(out[mode%2 ? 2*i : i]==(i<3 ? cap : suffix));
            CHECK(out[mode%2 ? 2*i+1 : i+5]==(i<3 ? -.5f*cap : suffix));
        }
        CHECK(!peak_fill_tail_events_lr(s,out,5,10,&written,events,3) && !written);
        for (size_t i=0;i<10;++i) CHECK(!out[i]);
        // Neither the event at offset 3 nor the empty drain changes the target.
        CHECK(!peak_reset(s,1));
        float next[]={2,-1,2,-1,2,-1,2,-1};
        CHECK(!peak_process_lr(s,next,4,8) && next[6]==.25f && next[7]==-.125f);
        peak_destroy(s);
    }
    return 0;
}

static int meter_test(unsigned hz) {
    peak_insert *a=NULL,*b=NULL;
    CHECK(!peak_create_bypassable(hz,8,0,0,3,4096,1,&a));
    CHECK(!peak_create_bypassable(hz,8,0,0,3,4096,1,&b));
    peak_output_meter m={99,0,0,0,0};
    CHECK(peak_read_output_meter(a,&m)==PORTABLE_DSP_C_INVALID_ARGUMENT && m.frames==99);
    CHECK(!peak_enable_output_meter(a,1));
    CHECK(!peak_set_bypass(a,1) && !peak_set_bypass(b,1));
    CHECK(!peak_reset(a,1) && !peak_reset(b,1));
    CHECK(!peak_read_output_meter(a,&m) && !m.frames && m.min_gain==1);
    float x[]={2,-1,1,-4,.25f,0,1,-.5f,2,-1,0,0}, y[12];
    memcpy(y,x,sizeof x);
    const peak_limit_event events[]={{4,.5f,0},{5,.25f,1}};
    CHECK(!peak_process_events_lr(a,x,6,12,events,2));
    CHECK(!peak_process_events_lr(b,y,6,12,events,2) && !memcmp(x,y,sizeof x));
    CHECK(!peak_read_output_meter(a,&m) && m.frames==6 && m.limited_frames==1);
    CHECK(m.before_peak==4 && m.after_peak==2 && m.min_gain==.125);
    CHECK(!peak_enable_output_meter(a,1) && !peak_process(a,NULL,NULL,0));
    CHECK(peak_enable_output_meter(a,2)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(peak_process(a,x,x,1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_read_output_meter(a,&m) && m.frames==6 && m.min_gain==.125);
    size_t na=0,nb=0;
    CHECK(!peak_fill_tail(a,x,x+6,6,&na) && !peak_fill_tail(b,y,y+6,6,&nb));
    CHECK(na==3 && nb==3 && !memcmp(x,y,sizeof x));
    CHECK(!peak_read_output_meter(a,&m) && m.frames==3 && m.limited_frames==2);
    CHECK(m.before_peak==2 && m.after_peak==.25f && m.min_gain==.125);
    CHECK(!peak_fill_tail(a,x,x+6,6,&na) && !na);
    CHECK(!peak_read_output_meter(a,&m) && m.frames==3);
    CHECK(!peak_reset(a,1) && !peak_read_output_meter(a,&m) && !m.frames);
    CHECK(!peak_set_output_limit(a,0));
    float data[]={1,0,0,0,0,0,0,0};
    CHECK(!peak_process_lr(a,data,4,8) && !peak_read_output_meter(a,&m));
    CHECK(m.min_gain==0 && m.limited_frames==1 && m.before_peak==1 && !m.after_peak);
    CHECK(!peak_enable_output_meter(a,0) && !peak_enable_output_meter(a,1));
    CHECK(!peak_read_output_meter(a,&m) && !m.frames && m.min_gain==1);
    peak_destroy(a);
    peak_destroy(b);
    return 0;
}

static int display_test(unsigned hz) {
    peak_display *d=NULL;
    peak_insert *s=NULL;
    CHECK(!peak_display_create(&d));
    CHECK(!peak_create(hz,8,0,0,0,4096,1,&s));
    CHECK(!peak_enable_output_meter(s,1));
    peak_window w={0};
    peak_output_meter m;
    CHECK(!peak_display_take(d,&w));
    float first[]={1,-.5f,0,0}, second[]={.5f,-.25f};
    CHECK(!peak_set_output_limit(s,.25f) && !peak_process_lr(s,first,2,4));
    CHECK(!peak_read_output_meter(s,&m) && !peak_display_publish(d,&m));
    m.min_gain=NAN;
    CHECK(peak_display_publish(d,&m)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_clear_output_limit(s) && !peak_process_lr(s,second,1,2));
    CHECK(!peak_read_output_meter(s,&m) && !peak_display_publish(d,&m));
    CHECK(peak_display_take(d,&w) && w.frames==3 && w.blocks==2 && w.limited_frames==1);
    CHECK(w.before_peak==1 && w.after_peak==.5f && w.min_gain==.25 && !w.segment);
    CHECK(!peak_display_take(d,&w) && w.frames==3);
    CHECK(!peak_display_publish(d,&m));
    peak_display_begin_segment(d);
    CHECK(peak_display_take(d,&w) && w.segment==1 && !w.blocks && w.min_gain==1);
    peak_display_begin_segment(d);
    CHECK(!peak_display_publish(d,&m));
    CHECK(peak_display_take(d,&w) && w.segment==2 && w.blocks==1 && w.frames==1);
    peak_display_reset(d);
    CHECK(!peak_display_take(d,&w));
    peak_display_destroy(d);
    peak_destroy(s);
    return 0;
}

static int settings_test(unsigned hz) {
    peak_insert *s=NULL,*copy=NULL;
    uint8_t data[PEAK_SETTINGS_BYTES],again[PEAK_SETTINGS_BYTES];
    CHECK(!peak_create_bypassable(hz,16,-3,7,3,4096,1,&s));
    CHECK(!peak_set_bypass(s,1) && !peak_set_trim(s,2));
    CHECK(!peak_set_output_limit(s,1) && !peak_ramp_output_limit(s,.25f,64));
    float start[]={2,-1,1,-1};
    CHECK(!peak_process_lr(s,start,2,4));
    CHECK(!peak_save_settings(s,data,sizeof data));
    if (hz==48000) {
        // Independent Python struct.pack("<4sIdQQIff", ...) and zlib.crc32.
        const uint8_t expected[]={
            0x50,0x4b,0x4c,0x31,0x80,0xbb,0x00,0x00,0x00,0x00,0x00,0x00,
            0x00,0x00,0x08,0xc0,0x07,0x00,0x00,0x00,0x00,0x00,0x00,0x00,
            0x03,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x07,0x00,0x00,0x00,
            0x00,0x00,0x00,0x40,0x00,0x00,0x80,0x3e,0x89,0xd4,0x46,0xf8
        };
        const uint8_t invalid[][48]={{
            0x50,0x4b,0x4c,0x31,0x80,0xbb,0x00,0x00,0x00,0x00,0x00,0x00,
            0x00,0x00,0x08,0xc0,0x07,0x00,0x00,0x00,0x00,0x00,0x00,0x00,
            0x03,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x06,0x00,0x00,0x00,
            0x00,0x00,0x00,0x40,0x00,0x00,0x80,0x3e,0xe6,0x98,0xe3,0x63
        },{
            0x50,0x4b,0x4c,0x31,0x80,0xbb,0x00,0x00,0x00,0x00,0x00,0x00,
            0x00,0x00,0x08,0xc0,0x07,0x00,0x00,0x00,0x00,0x00,0x00,0x00,
            0x03,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x07,0x00,0x00,0x00,
            0x00,0x00,0x00,0x40,0x00,0x00,0x00,0x40,0xf9,0x10,0x78,0x74
        },{
            0x50,0x4b,0x4c,0x31,0x80,0xbb,0x00,0x00,0x00,0x00,0x00,0x00,
            0x00,0x00,0x08,0xc0,0x07,0x00,0x00,0x00,0x00,0x00,0x00,0x00,
            0x03,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x07,0x00,0x00,0x00,
            0x00,0x00,0xc0,0x7f,0x00,0x00,0x80,0x3e,0x6a,0xe5,0xdf,0xca
        }};
        CHECK(sizeof expected==sizeof data && !memcmp(data,expected,sizeof data));
        for (size_t i=0;i<3;++i)
            CHECK(peak_create_from_settings(hz,8,4096,invalid[i],48,&copy)==PORTABLE_DSP_C_INVALID_ARGUMENT && !copy);
        for (size_t i=0;i<3;++i)
            CHECK(peak_apply_settings(s,invalid[i],48,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    }
    for (size_t i=0;i<sizeof data;++i) {
        data[i]^=1;
        CHECK(peak_create_from_settings(hz,8,4096,data,sizeof data,&copy)==PORTABLE_DSP_C_INVALID_ARGUMENT && !copy);
        data[i]^=1;
    }
    CHECK(peak_create_from_settings(hz,8,4096,data,sizeof data-1,&copy)==PORTABLE_DSP_C_INVALID_ARGUMENT && !copy);
    CHECK(peak_create_from_settings(hz+1,8,4096,data,sizeof data,&copy)==PORTABLE_DSP_C_INVALID_ARGUMENT && !copy);
    CHECK(peak_create_from_settings(hz,8,0,data,sizeof data,&copy)==PORTABLE_DSP_C_RESOURCE_LIMIT && !copy);
    CHECK(!peak_save_settings(s,again,sizeof again) && !memcmp(data,again,sizeof data));
    CHECK(!peak_create_from_settings(hz,8,4096,data,sizeof data,&copy));
    CHECK(!peak_save_settings(copy,again,sizeof again) && !memcmp(data,again,sizeof data));
    float probe[]={1,-.5f,.0625f,-.03125f,0,0,0,0,0,0};
    CHECK(!peak_process_lr(copy,probe,5,10));
    for (size_t i=0;i<6;++i) CHECK(!probe[i]);
    CHECK(probe[6]==.25f && probe[7]==-.125f && probe[8]==.0625f && probe[9]==-.03125f);
    peak_destroy(copy);
    peak_destroy(s);
    // Wet path: compare with a fresh reset including release and drain.
    CHECK(!peak_create(hz,16,-3,7,3,4096,2,&s));
    CHECK(!peak_set_output_limit(s,0) && !peak_clear_output_limit(s));
    CHECK(!peak_save_settings(s,data,sizeof data));
    CHECK(!peak_create_from_settings(hz,8,4096,data,sizeof data,&copy));
    float x[]={.0625f,-.125f,1,-1,0,0,0,0,2,1,.25f,.5f,.25f,0,0,1}, y[16];
    memcpy(y,x,sizeof x);
    CHECK(!peak_process_lr(s,x,8,16) && !peak_process_lr(copy,y,8,16) && !memcmp(x,y,sizeof x));
    size_t a,b;
    CHECK(!peak_drain_lr(s,x,8,16,&a) && !peak_drain_lr(copy,y,8,16,&b));
    CHECK(a==3 && b==3 && !memcmp(x,y,sizeof x));
    peak_destroy(copy);
    peak_destroy(s);
    return 0;
}

static int live_test(unsigned hz) {
    peak_insert *a=NULL,*b=NULL,*preset=NULL;
    uint8_t data[PEAK_SETTINGS_BYTES],saved[PEAK_SETTINGS_BYTES];
    CHECK(!peak_create_bypassable(hz,16,-3,17,3,4096,1,&a));
    CHECK(!peak_create_bypassable(hz,16,-3,17,3,4096,1,&b));
    CHECK(!peak_create_bypassable(hz,8,-3,17,3,4096,2,&preset));
    CHECK(!peak_set_bypass(preset,1) && !peak_set_output_limit(preset,.25f));
    CHECK(!peak_save_settings(preset,data,sizeof data));
    CHECK(peak_apply_settings(a,data,sizeof data,7)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_enable_output_meter(a,1));
    CHECK(!peak_set_output_limit(a,1) && !peak_set_output_limit(b,1));
    float x[32]={2,-1,.75f,-.5f,1,-1,4,-2},y[32];
    memcpy(y,x,sizeof x);
    CHECK(!peak_process_lr(a,x,4,8) && !peak_process_lr(b,y,4,8));
    CHECK(!peak_apply_settings(a,data,sizeof data,7));
    CHECK(!peak_set_trim(b,2) && !peak_set_bypass(b,1) && !peak_ramp_output_limit(b,.25f,7));
    peak_output_meter meter;
    CHECK(!peak_read_output_meter(a,&meter) && meter.frames==4);
    CHECK(!peak_save_settings(a,saved,sizeof saved) && !memcmp(saved,data,sizeof saved));
    // Reject mismatches while ramps, lookahead and release are active.
    for (int i=0;i<5;++i) {
        peak_insert *other=NULL;
        CHECK(!(i==0 ? peak_create : peak_create_bypassable)(
            i==1 ? (hz==48000 ? 44100 : 48000) : hz,8,i==2 ? -6 : -3,
            i==3 ? 18 : 17,i==4 ? 4 : 3,4096,0,&other));
        CHECK(!peak_save_settings(other,saved,sizeof saved));
        CHECK(peak_apply_settings(a,saved,sizeof saved,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        peak_destroy(other);
    }
    data[36]^=1;
    CHECK(peak_apply_settings(a,data,sizeof data,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    data[36]^=1;
    CHECK(peak_apply_settings(a,data,sizeof data-1,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    for (size_t i=0;i<32;++i) x[i]=y[i]=i%2 ? -.125f : .25f;
    CHECK(!peak_process_lr(a,x,5,10) && !peak_process_lr(b,y,5,10));
    CHECK(!peak_clear_output_limit(preset) && !peak_set_bypass(preset,0));
    CHECK(!peak_save_settings(preset,data,sizeof data));
    CHECK(peak_apply_settings(a,data,sizeof data,3)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_process_lr(a,x+10,3,6) && !peak_process_lr(b,y+10,3,6));
    CHECK(!peak_apply_settings(a,data,sizeof data,0));
    CHECK(!peak_clear_output_limit(b) && !peak_set_bypass(b,0));
    CHECK(!peak_process_lr(a,x+16,8,16) && !peak_process_lr(b,y+16,8,16));
    CHECK(!memcmp(x,y,sizeof x));
    size_t na,nb;
    CHECK(!peak_drain_lr(a,x,16,32,&na) && !peak_drain_lr(b,y,16,32,&nb));
    CHECK(na==3 && nb==3 && !memcmp(x,y,sizeof x));
    peak_destroy(a);
    peak_destroy(b);
    peak_destroy(preset);
    return 0;
}

static int queue_test(unsigned hz) {
    peak_queue *q=NULL;
    peak_insert *s=NULL;
    uint8_t data[PEAK_SETTINGS_BYTES],check[PEAK_SETTINGS_BYTES];
    uint64_t id=99;
    CHECK(!peak_queue_create(&q) && !peak_create(hz,8,0,0,0,0,1,&s));
    CHECK(!peak_queue_apply_next(q,s,&id) && !id);
    CHECK(!peak_set_output_limit(s,.25f) && !peak_save_settings(s,data,sizeof data));
    CHECK(peak_queue_submit(q,data,sizeof data,0,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(peak_queue_submit(q,data,sizeof data-1,0,1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    for (unsigned i=1;i<=PEAK_QUEUE_CAPACITY;++i)
        CHECK(!peak_queue_submit(q,data,sizeof data,0,i));
    CHECK(peak_queue_submit(q,data,sizeof data,0,65)==PORTABLE_DSP_C_RESOURCE_LIMIT);
    data[0]^=1;
    CHECK(peak_queue_apply_next(q,NULL,&id)==PORTABLE_DSP_C_INVALID_ARGUMENT && !id);
    for (unsigned i=1;i<=PEAK_QUEUE_CAPACITY;++i)
        CHECK(!peak_queue_apply_next(q,s,&id) && id==i);
    CHECK(!peak_queue_submit(q,data,sizeof data,0,65));
    data[0]^=1;
    CHECK(!peak_queue_submit(q,data,sizeof data,0,UINT64_MAX));
    CHECK(!peak_clear_output_limit(s));
    CHECK(peak_queue_apply_next(q,s,&id)==PORTABLE_DSP_C_INVALID_ARGUMENT && id==65);
    float lr[]={1,-.5f};
    CHECK(!peak_process_lr(s,lr,1,2) && lr[0]==1);
    CHECK(!peak_queue_apply_next(q,s,&id) && id==UINT64_MAX);
    CHECK(!peak_save_settings(s,check,sizeof check) && !memcmp(check,data,sizeof data));
    CHECK(!peak_process_lr(s,lr,1,2) && lr[0]==.25f && lr[1]==-.125f);
    peak_queue_result result={9,123};
    CHECK(peak_queue_poll(q,&result)==PORTABLE_DSP_C_INVALID_ARGUMENT && result.id==9 && result.status==123);
    CHECK(!peak_queue_submit(q,data,sizeof data,0,67));
    peak_queue_reset(q);
    CHECK(!peak_queue_apply_next(q,s,&id) && !id);
    peak_queue_destroy(q);
    CHECK(!peak_queue_create_tracked(&q));
    CHECK(!peak_queue_poll(q,&result) && !result.id && !result.status);
    for (unsigned i=1;i<=PEAK_QUEUE_CAPACITY;++i) {
        if (i==2) data[0]^=1;
        CHECK(!peak_queue_submit(q,data,sizeof data,0,i));
        if (i==2) data[0]^=1;
    }
    CHECK(!peak_queue_poll(q,&result) && !result.id);
    for (unsigned i=1;i<=PEAK_QUEUE_CAPACITY;++i) {
        int32_t rc=peak_queue_apply_next(q,s,&id);
        CHECK(id==i && rc==(i==2 ? PORTABLE_DSP_C_INVALID_ARGUMENT : PORTABLE_DSP_C_OK));
    }
    CHECK(!peak_queue_apply_next(q,s,&id) && !id);
    CHECK(peak_queue_submit(q,data,sizeof data,0,65)==PORTABLE_DSP_C_RESOURCE_LIMIT);
    CHECK(peak_queue_poll(q,NULL)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_queue_poll(q,&result) && result.id==1 && !result.status);
    CHECK(!peak_queue_submit(q,data,sizeof data,0,65));
    CHECK(!peak_queue_apply_next(q,s,&id) && id==65);
    for (unsigned i=2;i<=65;++i) {
        CHECK(!peak_queue_poll(q,&result) && result.id==i);
        CHECK(result.status==(i==2 ? PORTABLE_DSP_C_INVALID_ARGUMENT : PORTABLE_DSP_C_OK));
    }
    CHECK(!peak_queue_poll(q,&result) && !result.id);
    CHECK(!peak_queue_submit(q,data,sizeof data,0,66));
    CHECK(!peak_queue_submit(q,data,sizeof data,0,67));
    CHECK(!peak_queue_apply_next(q,s,&id) && id==66);
    peak_queue_reset(q);
    CHECK(!peak_queue_poll(q,&result) && !result.id);
    CHECK(!peak_queue_apply_next(q,s,&id) && !id);
    peak_queue_destroy(q);
    peak_destroy(s);
    return 0;
}

static int schedule_test(unsigned hz) {
    peak_queue *q=NULL;
    peak_insert *s=NULL;
    CHECK(!peak_queue_create_scheduled(&q) && !peak_create(hz,16,0,0,0,0,1,&s));
    uint8_t data[PEAK_SETTINGS_BYTES];
    peak_queue_result result;
    peak_queue_span span;
    const uint64_t base=UINT64_C(1)<<34;
    const unsigned offsets[]={0,3,4,11,15};
    const float caps[]={1,.25f,.5f,0,.75f};
    const unsigned sizes[]={16,1,5,7};
    for (unsigned run=0;run<4;++run) {
        peak_queue_reset(q);
        for (size_t i=0;i<5;++i) {
            CHECK(!peak_set_output_limit(s,caps[i]) && !peak_save_settings(s,data,sizeof data));
            CHECK(!peak_queue_submit_at(q,data,sizeof data,0,i+1,base+offsets[i]));
        }
        CHECK(peak_queue_submit_at(q,data,sizeof data,0,6,base+15)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(peak_queue_submit_at(q,data,sizeof data,0,6,base+12)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(!peak_clear_output_limit(s) && !peak_reset(s,1));
        float l[16],r[16];
        for (unsigned i=0;i<16;++i) { l[i]=1; r[i]=-.5f; }
        for (unsigned at=0;at<16;) {
            unsigned end=at+sizes[run];
            if (end>16) end=16;
            while (at<end) {
                CHECK(!peak_queue_plan_span(q,s,base+at,end-at,&span));
                CHECK(span.frames && span.frames<=end-at && !span.expired && !span.status);
                CHECK(!peak_process(s,l+at,r+at,span.frames));
                at+=(unsigned)span.frames;
            }
        }
        for (unsigned i=0,k=0;i<16;++i) {
            if (k<4 && i==offsets[k+1]) ++k;
            CHECK(l[i]==caps[k] && r[i]==-.5f*caps[k]);
        }
        for (unsigned i=1;i<=5;++i)
            CHECK(!peak_queue_poll(q,&result) && result.id==i && !result.status);
    }
    peak_queue_reset(q);
    CHECK(peak_queue_submit(q,data,sizeof data,0,1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_queue_submit_at(q,data,sizeof data,0,1,0));
    data[0]^=1;
    CHECK(!peak_queue_submit_at(q,data,sizeof data,0,2,1));
    data[0]^=1;
    CHECK(!peak_queue_submit_at(q,data,sizeof data,0,3,UINT64_MAX));
    uint64_t id=99;
    CHECK(peak_queue_apply_next(q,s,&id)==PORTABLE_DSP_C_INVALID_ARGUMENT && id==99);
    CHECK(peak_queue_plan_span(q,s,0,0,&span)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_clear_output_limit(s));
    CHECK(!peak_queue_plan_span(q,s,1,8,&span) && span.frames==8 && span.expired==1);
    CHECK(span.id==2 && span.status==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_queue_poll(q,&result) && result.id==1 && result.status==PEAK_QUEUE_LATE);
    CHECK(!peak_queue_poll(q,&result) && result.id==2 && result.status==span.status);
    float pair[]={1,-1};
    CHECK(!peak_process_lr(s,pair,1,2) && pair[0]==1);
    CHECK(peak_queue_plan_span(q,s,UINT64_MAX,2,&span)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_queue_plan_span(q,s,UINT64_MAX,1,&span) && span.id==3 && span.frames==1);
    CHECK(!peak_queue_poll(q,&result) && result.id==3 && !result.status);
    peak_queue_reset(q);
    for (unsigned i=0;i<64;++i) CHECK(!peak_queue_submit_at(q,data,sizeof data,0,i+1,i));
    CHECK(peak_queue_submit_at(q,data,sizeof data,0,65,64)==PORTABLE_DSP_C_RESOURCE_LIMIT);
    CHECK(!peak_queue_plan_span(q,s,64,1,&span) && span.expired==64 && !span.id);
    CHECK(!peak_queue_poll(q,&result) && result.status==PEAK_QUEUE_LATE);
    CHECK(!peak_queue_submit_at(q,data,sizeof data,0,65,64));
    peak_queue_destroy(q);
    peak_destroy(s);
    return 0;
}

static int segment_test(unsigned hz) {
    peak_queue *q=NULL;
    peak_insert *s=NULL;
    peak_queue_span span;
    peak_queue_result r;
    uint8_t data[PEAK_SETTINGS_BYTES];
    CHECK(!peak_queue_create_scheduled(&q) && !peak_create(hz,8,0,0,3,4096,1,&s));
    CHECK(!peak_set_output_limit(s,.5f) && !peak_save_settings(s,data,sizeof data));
    CHECK(!peak_queue_submit_at(q,data,sizeof data,0,1,100));
    CHECK(!peak_queue_submit_at(q,data,sizeof data,0,2,103));
    CHECK(!peak_queue_submit_segment(q,data,sizeof data,0,3,1,0));
    CHECK(!peak_set_output_limit(s,.25f) && !peak_save_settings(s,data,sizeof data));
    CHECK(!peak_queue_submit_segment(q,data,sizeof data,0,4,2,0));
    CHECK(!peak_queue_submit_segment(q,data,sizeof data,0,5,2,1));
    CHECK(peak_queue_submit_segment(q,data,sizeof data,0,6,1,50)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(peak_queue_submit_segment(q,data,sizeof data,0,6,2,1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_queue_plan_span(q,s,100,3,&span) && span.id==1 && span.frames==3);
    float lr[]={1,-1,1,-1,1,-1};
    CHECK(!peak_process_lr(s,lr,3,6));
    // Skip segment 1 entirely. Preserve the unread success and delayed audio.
    CHECK(!peak_queue_plan_segment(q,s,2,0,3,&span) && span.id==4 && span.frames==1 && !span.expired);
    CHECK(!peak_process_lr(s,lr,1,2) && lr[0]==.25f && lr[1]==-.25f);
    CHECK(peak_queue_plan_segment(q,s,1,0,1,&span)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(peak_queue_plan_span(q,s,1,1,&span)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!peak_queue_plan_segment(q,s,2,2,2,&span) && span.expired==1 && !span.id);
    const int32_t expected[]={0,PEAK_QUEUE_CANCELED,PEAK_QUEUE_CANCELED,0,PEAK_QUEUE_LATE};
    for (size_t i=0;i<5;++i)
        CHECK(!peak_queue_poll(q,&r) && r.id==i+1 && r.status==expected[i]);
    // Audio can advance before the producer. A stale submission must never play.
    CHECK(!peak_queue_plan_segment(q,s,4,0,8,&span));
    CHECK(!peak_queue_submit_segment(q,data,sizeof data,0,6,3,UINT64_MAX));
    CHECK(!peak_queue_submit_segment(q,data,sizeof data,0,7,5,0));
    CHECK(!peak_queue_plan_segment(q,s,4,8,8,&span) && !span.id && span.frames==8);
    CHECK(!peak_queue_poll(q,&r) && r.id==6 && r.status==PEAK_QUEUE_CANCELED);
    CHECK(!peak_queue_poll(q,&r) && !r.id);
    CHECK(!peak_queue_plan_segment(q,s,5,0,1,&span) && span.id==7);
    peak_queue_reset(q);
    for (unsigned i=0;i<64;++i) CHECK(!peak_queue_submit_at(q,data,sizeof data,0,i+1,i));
    CHECK(peak_queue_submit_segment(q,data,sizeof data,0,65,1,0)==PORTABLE_DSP_C_RESOURCE_LIMIT);
    CHECK(!peak_queue_plan_segment(q,s,1,0,1,&span) && !span.id && !span.expired);
    for (unsigned i=0;i<64;++i)
        CHECK(!peak_queue_poll(q,&r) && r.id==i+1 && r.status==PEAK_QUEUE_CANCELED);
    CHECK(!peak_queue_submit_segment(q,data,sizeof data,0,65,1,1));
    CHECK(!peak_queue_plan_segment(q,s,1,1,1,&span) && span.id==65);
    peak_queue_destroy(q);
    peak_destroy(s);
    return 0;
}

static int cut_test(unsigned hz) {
    CHECK(peak_discard_history(NULL,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    for (unsigned mode=0;mode<3;++mode) {
        peak_insert *s=NULL;
        const size_t delay=mode ? 3 : 0;
        CHECK(!(mode==2 ? peak_create_bypassable : peak_create)(hz,16,0,128,delay,4096,1,&s));
        CHECK(!peak_enable_output_meter(s,1));
        if (mode==2) CHECK(!peak_set_bypass(s,1) && !peak_reset(s,1));
        float old[]={8,-4,8,-4,8,-4,8,-4};
        CHECK(!peak_process_lr(s,old,4,8));
        peak_output_meter meter;
        if (delay) {
            CHECK(peak_discard_history(s,2)==PORTABLE_DSP_C_RESOURCE_LIMIT);
            CHECK(!peak_read_output_meter(s,&meter) && meter.frames==4);
            float l=0,r=0;
            CHECK(!peak_process(s,&l,&r,1));
            CHECK(l==(mode==2 ? 8.f : 1.f) && r==-.5f*l);
        }
        CHECK(!peak_discard_history(s,delay));
        CHECK(!peak_read_output_meter(s,&meter) && !meter.frames && meter.min_gain==1);
        size_t latency=99,written=99;
        CHECK(!peak_latency(s,&latency) && latency==delay);
        float l[]={.5f,.5f,.5f,.5f},r[]={-.25f,-.25f,-.25f,-.25f};
        CHECK(!peak_process(s,l,r,4));
        for (size_t i=0;i<delay;++i) CHECK(!l[i] && !r[i]);
        CHECK(l[delay]==.5f && r[delay]==-.25f);
        CHECK(!peak_drain(s,l,r,1,&written) && written==(delay ? 1u : 0u));
        CHECK(!peak_discard_history(s,delay));
        float next[]={.25f,-.125f};
        CHECK(!peak_process_lr(s,next,1,2));
        CHECK(next[0]==(delay ? 0.f : .25f));
        peak_destroy(s);
    }
    // Same automation clock as a stream primed with silence, even mid-fade.
    peak_insert *a=NULL,*b=NULL;
    CHECK(!peak_create_bypassable(hz,16,0,128,3,4096,1,&a));
    CHECK(!peak_create_bypassable(hz,16,0,128,3,4096,1,&b));
    for (int i=0;i<2;++i) {
        peak_insert *s=i ? b : a;
        CHECK(!peak_set_trim(s,2) && !peak_set_bypass(s,1));
        CHECK(!peak_set_output_limit(s,1) && !peak_ramp_output_limit(s,0,24));
        float warm[14]={0};
        if (!i) warm[12]=8;
        CHECK(!peak_process_lr(s,warm,7,14));
    }
    CHECK(!peak_discard_history(a,3));
    float x[32],y[32];
    for (int i=0;i<32;++i) x[i]=y[i]=i<12 ? .125f : .5f;
    CHECK(!peak_process_lr(a,x,16,32) && !peak_process_lr(b,y,16,32));
    CHECK(!memcmp(x,y,sizeof x) && x[6]>.125f && x[30]==1.f/24);
    peak_destroy(a);
    peak_destroy(b);
    return 0;
}

static int prime_test(unsigned hz) {
    const float lr[]={.25f,-.125f,.5f,-.25f,2,-1,.5f,-.25f,.25f,-.125f};
    const float l[]={.25f,.5f,2,.5f,.25f}, r[]={-.125f,-.25f,-1,-.25f,-.125f};
    for (int mode=0;mode<3;++mode) {
        peak_insert *s=NULL,*ref=NULL;
        CHECK(!(mode ? peak_create_bypassable : peak_create)(hz,2,0,17,5,4096,2,&s));
        CHECK(!(mode ? peak_create_bypassable : peak_create)(hz,8,0,17,5,4096,2,&ref));
        if (mode==2) {
            CHECK(!peak_set_bypass(s,1) && !peak_reset(s,2));
            CHECK(!peak_set_bypass(ref,1) && !peak_reset(ref,2));
        }
        CHECK(!peak_enable_output_meter(s,1));
        float stale[]={-8,4,-8,4},warm[10];
        CHECK(!peak_process_lr(s,stale,2,4));
        memcpy(warm,lr,sizeof lr);
        CHECK(!peak_process_lr(ref,warm,5,10));
        if (mode==1) CHECK(!peak_prime_history(s,l,r,5));
        else CHECK(!peak_prime_history_lr(s,lr,5,10));
        peak_output_meter m;
        CHECK(!peak_read_output_meter(s,&m) && !m.frames);
        memcpy(warm,lr,sizeof lr);
        warm[9]=NAN;
        CHECK(peak_prime_history_lr(s,warm,5,10)==PORTABLE_DSP_C_NUMERIC_ERROR);
        warm[9]=FLT_MAX;
        CHECK(peak_prime_history_lr(s,warm,5,10)==PORTABLE_DSP_C_NUMERIC_ERROR);
        CHECK(peak_prime_history_lr(s,lr,5,9)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(peak_prime_history(s,l,r,4)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        for (unsigned i=0;i<3;++i) {
            float x[]={.125f,.125f,.25f,-.25f},y[4];
            memcpy(y,x,sizeof x);
            CHECK(!peak_process_lr(s,x,2,4) && !peak_process_lr(ref,y,2,4));
            CHECK(!memcmp(x,y,sizeof x));
            if (!i) CHECK(x[0]==(mode==2 ? .25f : .125f));
        }
        size_t a,b;
        do {
            float x[4],y[4];
            CHECK(!peak_drain_lr(s,x,2,4,&a) && !peak_drain_lr(ref,y,2,4,&b));
            CHECK(a==b && !memcmp(x,y,2*a*sizeof(float)));
        } while (a);
        CHECK(!peak_prime_history(s,l,r,5));
        CHECK(!peak_drain_lr(s,warm,2,4,&a) && a==2 && warm[0]!=0);
        peak_destroy(s);
        peak_destroy(ref);
    }
    peak_insert *s=NULL;
    CHECK(!peak_create(hz,8,0,0,0,0,1,&s));
    CHECK(!peak_prime_history_lr(s,NULL,0,0));
    peak_destroy(s);
    // Pre-roll is not output time. The first live frame advances both fades once.
    CHECK(!peak_create_bypassable(hz,8,0,0,1,4096,2,&s));
    CHECK(!peak_set_trim(s,1) && !peak_set_bypass(s,1));
    CHECK(!peak_set_output_limit(s,1) && !peak_ramp_output_limit(s,0,4));
    CHECK(!peak_prime_history(s,l,r,1));
    float x[]={1,-.5f,0,0};
    CHECK(!peak_process_lr(s,x,2,4));
    // The next input is inside the one-frame lookahead. Its trim has
    // advanced one step, so it sets the linked peak for the delayed pair.
    const float wet=(float)(.5/(2.-1./64));
    CHECK(x[0]==(float)((63.*wet+.25)/64) && x[2]==.5f);
    peak_destroy(s);
    // A loud peak older than the supplied interval can still affect release.
    CHECK(!peak_create(hz,8,0,128,1,4096,1,&s));
    float old[]={8,-4,.25f,-.125f};
    CHECK(!peak_process_lr(s,old,2,4));
    float continuous[]={0,0},primed[]={0,0};
    CHECK(!peak_process_lr(s,continuous,1,2));
    CHECK(!peak_prime_history_lr(s,lr,1,2));
    CHECK(!peak_process_lr(s,primed,1,2));
    CHECK(continuous[0]>0 && continuous[0]<primed[0] && primed[0]==.25f);
    peak_destroy(s);
    return 0;
}

static int trim_history_test(unsigned hz) {
    for (int mode=0;mode<3;++mode) {
        peak_insert *s=NULL,*ref=NULL;
        CHECK(!peak_create_bypassable(hz,7,0,17,64,65536,4,&s));
        CHECK(!peak_create_bypassable(hz,64,0,17,64,65536,0,&ref));
        if (mode==2) {
            CHECK(!peak_set_bypass(s,1) && !peak_reset(s,4));
            CHECK(!peak_set_bypass(ref,1) && !peak_reset(ref,0));
        }
        CHECK(!peak_set_trim(ref,4));
        float l[64],r[64],lr[128],warm[128],trim[64];
        for (unsigned i=0;i<64;++i) {
            trim[i]=(i+1)/16.f;
            l[i]=lr[2*i]=i==31 ? 1.f : .125f;
            r[i]=lr[2*i+1]=-.0625f;
        }
        memcpy(warm,lr,sizeof lr);
        CHECK(!peak_process_lr(ref,warm,64,128));
        if (mode) CHECK(!peak_prime_trim_lr(s,lr,64,128,trim,64));
        else CHECK(!peak_prime_trim(s,l,r,64,trim,64));
        CHECK(peak_prime_trim(s,l,r,64,NULL,64)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(peak_prime_trim_lr(s,lr,64,128,trim,63)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(peak_prime_trim_lr(s,lr,64,127,trim,64)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        trim[63]=NAN;
        CHECK(peak_prime_trim(s,l,r,64,trim,64)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        trim[63]=4.01f;
        CHECK(peak_prime_trim_lr(s,lr,64,128,trim,64)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        trim[63]=4;
        l[63]=FLT_MAX;
        CHECK(peak_prime_trim(s,l,r,64,trim,64)==PORTABLE_DSP_C_NUMERIC_ERROR);
        for (unsigned i=0;i<10;++i) {
            float x[14]={.0625f,-.125f},y[14];
            memcpy(y,x,sizeof x);
            CHECK(!peak_process_lr(s,x,7,14) && !peak_process_lr(ref,y,7,14));
            CHECK(!memcmp(x,y,sizeof x));
            if (!i) CHECK(x[0]==(mode==2 ? .125f : .00390625f));
        }
        size_t a,b;
        do {
            float x[14],y[14];
            CHECK(!peak_drain_lr(s,x,7,14,&a) && !peak_drain_lr(ref,y,7,14,&b));
            CHECK(a==b && !memcmp(x,y,2*a*sizeof(float)));
        } while (a);
        peak_destroy(s);
        peak_destroy(ref);
    }
    peak_insert *s=NULL;
    CHECK(!peak_create(hz,8,0,0,1,4096,1,&s));
    CHECK(!peak_set_trim(s,2));
    float pair[]={.25f,-.125f},mute=0;
    CHECK(!peak_prime_trim_lr(s,pair,1,2,&mute,1));
    float x[]={.25f,-.125f,0,0};
    CHECK(!peak_process_lr(s,x,2,4) && !x[0] && x[2]==.25f*65/64);
    peak_destroy(s);
    return 0;
}

static int replay_test(unsigned hz) {
    for (int mode=0;mode<4;++mode) {
        const size_t delay=mode==0 ? 0 : 5;
        peak_insert *s=NULL,*ref=NULL;
        CHECK(!peak_create_bypassable(hz,3,0,128,delay,4096,1,&s));
        CHECK(!peak_create_bypassable(hz,32,0,128,delay,4096,1,&ref));
        if (mode==3) {
            CHECK(!peak_set_bypass(s,1) && !peak_reset(s,1));
            CHECK(!peak_set_bypass(ref,1) && !peak_reset(ref,1));
        }
        float l[19],r[19],lr[38],warm[38],trim[19];
        for (unsigned i=0;i<19;++i) {
            trim[i]=i==2 ? 4.f : 1.f;
            l[i]=lr[2*i]=i==2 ? 2.f : (i+1)/128.f;
            r[i]=lr[2*i+1]=-.0625f;
            warm[2*i]=l[i]*trim[i];
            warm[2*i+1]=r[i]*trim[i];
        }
        CHECK(!peak_process_lr(ref,warm,19,38));
        CHECK(peak_prime_history(s,l,r,19)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        CHECK(peak_prime_trim(s,l,r,19,trim,19)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        if (mode%2) CHECK(!peak_replay_lr(s,lr,19,38,trim,19,19));
        else CHECK(!peak_replay(s,l,r,19,trim,19,19));
        CHECK(peak_replay(s,l,r,19,trim,19,18)==PORTABLE_DSP_C_RESOURCE_LIMIT);
        CHECK(peak_replay_lr(s,lr,19,37,trim,19,19)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        if (delay) CHECK(peak_replay(s,l,r,4,trim,4,19)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        trim[18]=NAN;
        CHECK(peak_replay(s,l,r,19,trim,19,19)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        trim[18]=1;
        lr[37]=INFINITY;
        CHECK(peak_replay_lr(s,lr,19,38,trim,19,19)==PORTABLE_DSP_C_NUMERIC_ERROR);
        float x[]={.25f,-.125f,.125f,-.25f},y[4];
        memcpy(y,x,sizeof x);
        CHECK(!peak_process_lr(s,x,2,4) && !peak_process_lr(ref,y,2,4));
        CHECK(!memcmp(x,y,sizeof x));
        const float raw=delay ? l[14] : .25f;
        CHECK(mode==3 ? x[0]==raw : (x[0]>0 && x[0]<raw));
        size_t a,b;
        do {
            float u[6],v[6];
            CHECK(!peak_drain_lr(s,u,3,6,&a) && !peak_drain_lr(ref,v,3,6,&b));
            CHECK(a==b && !memcmp(u,v,2*a*sizeof(float)));
        } while (a);
        peak_destroy(s);
        peak_destroy(ref);
    }
    return 0;
}

static int pairs_test(unsigned hz) {
    peak_insert *s=NULL;
    CHECK(!peak_create(hz,4,0,0,0,4096,0,&s));
    CHECK(!peak_set_trim(s,1));
    peak_trim_pair pairs[]={{4,.5f},{0,2},{1,4}};
    float l[]={.5f,.125f,.5f},r[]={-.5f,.25f,-.5f};
    const peak_limit_event cap={2,.5f,0};
    CHECK(!peak_process_pairs(s,NULL,NULL,0,NULL,0,NULL,0));
    CHECK(peak_process_pairs(s,l,r,3,pairs,2,NULL,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(peak_process_pairs(s,l,r,3,(const peak_trim_pair*)r,3,NULL,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    pairs[2].right=NAN;
    CHECK(peak_process_pairs(s,l,r,3,pairs,3,&cap,1)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    pairs[2].right=4;
    r[2]=FLT_MAX;
    CHECK(peak_process_pairs(s,l,r,3,pairs,3,&cap,1)==PORTABLE_DSP_C_NUMERIC_ERROR);
    CHECK(l[0]==.5f && r[0]==-.5f && r[2]==FLT_MAX);
    r[2]=-.5f;
    CHECK(!peak_process_pairs(s,l,r,3,pairs,3,&cap,1));
    CHECK(l[0]==1 && r[0]==-.125f && !l[1] && r[1]==.5f && l[2]==.125f && r[2]==-.5f);
    float next[]={1,-1};
    CHECK(!peak_process_lr(s,next,1,2) && next[0]==4.f/64 && next[1]==-4.f/64);
    peak_destroy(s);
    for (unsigned dry=0;dry<2;++dry) {
        CHECK(!peak_create_bypassable(hz,2,0,128,2,4096,1,&s));
        CHECK(!peak_set_bypass(s,dry) && !peak_reset(s,1));
        peak_insert *ref=NULL;
        CHECK(!peak_create_bypassable(hz,3,0,128,2,4096,1,&ref));
        CHECK(!peak_set_bypass(ref,dry) && !peak_reset(ref,1));
        const float a[]={2,.125f,.25f},b[]={-.5f,.25f,-.125f};
        float lr[]={2,-.5f,.125f,.25f,.25f,-.125f};
        CHECK(!peak_process_pairs_lr(ref,lr,3,6,pairs,3,NULL,0));
        CHECK(!peak_replay_pairs(s,a,b,3,pairs,3,3));
        CHECK(peak_replay_pairs_lr(s,lr,3,6,pairs,3,2)==PORTABLE_DSP_C_RESOURCE_LIMIT);
        pairs[2].left=-1;
        CHECK(peak_replay_pairs_lr(s,lr,3,6,pairs,3,3)==PORTABLE_DSP_C_INVALID_ARGUMENT);
        pairs[2].left=1;
        float x[4],y[4];
        size_t u,v;
        CHECK(!peak_drain_lr(s,x,2,4,&u) && !peak_drain_lr(ref,y,2,4,&v));
        CHECK(u==2 && v==2 && !memcmp(x,y,sizeof x));
        CHECK(dry ? (x[0]==a[1] && x[3]==b[2]) : (!x[0] && x[1]>0 && x[1]<.5f));
        peak_destroy(ref);
        peak_destroy(s);
    }
    return 0;
}

static int trim_events_test(unsigned hz) {
    peak_insert *s=NULL,*ref=NULL;
    CHECK(!peak_create(hz,8,0,0,0,4096,1,&s));
    CHECK(!peak_create(hz,8,0,0,0,4096,1,&ref));
    const peak_trim_event ev[]={{1,{3,0},4},{3,{0,2.5f},4},{7,{4,0},0}};
    const peak_trim_pair expected[]={{1,1},{1.5f,.75f},{2,.5f},{1.5f,1},
                                     {1,1.5f},{.5f,2},{0,2.5f},{4,0}};
    const peak_limit_event cap={5,.25f,0};
    float x[16],y[16],l[8],r[8];
    for (unsigned i=0;i<8;++i) {
        x[2*i]=y[2*i]=l[i]=.25f;
        x[2*i+1]=y[2*i+1]=r[i]=-.25f;
    }
    CHECK(!peak_process_pairs_lr(ref,y,8,16,expected,8,&cap,1));
    CHECK(!peak_process_trim_events_lr(s,x,8,16,ev,3,&cap,1));
    CHECK(!memcmp(x,y,sizeof x));
    CHECK(!peak_reset(s,1) && !peak_clear_output_limit(s));
    CHECK(!peak_process_trim_events(s,l,r,3,ev,1,NULL,0));
    CHECK(!peak_process_trim_events(s,NULL,NULL,0,NULL,0,NULL,0));
    CHECK(peak_process_trim_events(s,l+3,r+3,2,NULL,1,NULL,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    peak_trim_event bad[]={{0,{2,1},1},{0,{1,1},0}};
    CHECK(peak_process_trim_events(s,l+3,r+3,2,bad,2,NULL,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    bad[1].offset=2;
    CHECK(peak_process_trim_events(s,l+3,r+3,2,bad,2,NULL,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    bad[1].offset=1;
    bad[1].target.right=NAN;
    CHECK(peak_process_trim_events(s,l+3,r+3,2,bad,2,NULL,0)==PORTABLE_DSP_C_INVALID_ARGUMENT);
    r[4]=INFINITY;
    CHECK(peak_process_trim_events(s,l+3,r+3,2,bad,1,NULL,0)==PORTABLE_DSP_C_NUMERIC_ERROR);
    CHECK(l[3]==.25f && r[3]==-.25f);
    r[4]=-.25f;
    peak_trim_event change=ev[1];
    change.offset=0;
    CHECK(!peak_process_trim_events(s,l+3,r+3,1,&change,1,NULL,0));
    CHECK(!peak_discard_history(s,0));
    change=ev[2];
    change.offset=3;
    const peak_limit_event local={1,.25f,0};
    CHECK(!peak_process_trim_events(s,l+4,r+4,4,&change,1,&local,1));
    for (unsigned i=0;i<8;++i) CHECK(l[i]==y[2*i] && r[i]==y[2*i+1]);
    CHECK(!peak_reset(s,2) && !peak_clear_output_limit(s));
    float next[]={.125f,-.125f};
    CHECK(!peak_process_trim_events_lr(s,next,1,2,NULL,0,NULL,0));
    CHECK(next[0]==.25f && next[1]==-.25f);
    const peak_trim_pair seed={0,4};
    CHECK(!peak_process_pairs_lr(s,next,1,2,&seed,1,NULL,0));
    const peak_trim_event mid={0,{2,2},2};
    next[0]=next[1]=.125f;
    CHECK(!peak_process_trim_events_lr(s,next,1,2,&mid,1,NULL,0));
    CHECK(next[0]==.125f && next[1]==.375f);
    peak_destroy(s);
    peak_destroy(ref);
    return 0;
}

static int test(unsigned hz) {
    CHECK(!trim_events_test(hz));
    CHECK(!pairs_test(hz));
    CHECK(!replay_test(hz));
    CHECK(!trim_history_test(hz));
    CHECK(!prime_test(hz));
    CHECK(!cut_test(hz));
    CHECK(!segment_test(hz));
    CHECK(!schedule_test(hz));
    CHECK(!queue_test(hz));
    CHECK(!live_test(hz));
    CHECK(!settings_test(hz));
    CHECK(!display_test(hz));
    CHECK(!meter_test(hz));
    CHECK(!tail_events_test(hz));
    CHECK(!events_test(hz));
    CHECK(!ramp_test(hz));
    CHECK(!guard_test(hz));
    CHECK(!bypass_test(hz));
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
