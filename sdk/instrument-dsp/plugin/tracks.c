/* Build beside the rc.7 C11 import library. No framework or audio device. */
#include "track_merge.h"
#include <stdio.h>
#include <string.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr,"line %d: %s\n",__LINE__,#x); return 1; } } while(0)

static int limits(void) {
    track_block out;
    synth_event events[256]={0};
    track_input tracks[16];
    for (unsigned i=0;i<256;++i) events[i].status=0x90;
    for (unsigned i=0;i<16;++i) tracks[i]=(track_input){15-i,events+i*16,16};
    CHECK(merge_tracks(&out,1,tracks,16)==SYN_OK && out.count==256);
    for (unsigned i=0;i<256;++i) CHECK(out.events[i].status==0x9f-i/16);
    tracks[15].count=17;
    CHECK(merge_tracks(&out,1,tracks,16)==SYN_FULL && !out.count);
    tracks[15].count=16;
    tracks[1].channel=15;
    CHECK(merge_tracks(&out,1,tracks,2)==SYN_ARGUMENT && !out.count);
    tracks[1].channel=16;
    CHECK(merge_tracks(&out,1,tracks,2)==SYN_ARGUMENT);
    CHECK(merge_tracks(&out,1,tracks,17)==SYN_ARGUMENT);
    events[0].frame=1;
    CHECK(merge_tracks(&out,1,tracks,1)==SYN_MIDI);
    CHECK(merge_tracks(&out,2,tracks,1)==SYN_MIDI && !out.count);
    CHECK(merge_tracks(&out,1,NULL,0)==SYN_OK && !out.count);
    return 0;
}

/* Fill all slots, then silence one channel at a time. Check against a
   manually interleaved stream, independent of merge_tracks. */
static int full_rack(ostf_synth *s) {
    synth_event input[16][16]={0}, expected[256];
    track_input tracks[16];
    track_block block;
    float left[512],right[512],ref_l[512],ref_r[512];
    for (unsigned i=0;i<16;++i) {
        tracks[i]=(track_input){15-i,input[i],16};
        for (unsigned j=0;j<16;++j) {
            synth_event e={j*32,176,11,(uint8_t)(100+i),0};
            if (j==0) e=(synth_event){0,192,(uint8_t)(i%2),0,0};
            if (j==1 || j==2) e=(synth_event){j*32,144,(uint8_t)(48+j),90,0};
            if (j==15) e=(synth_event){480+i,176,120,0,0};
            input[i][j]=e;
            e.status+=(uint8_t)(15-i);
            expected[16*j+i]=e;
        }
    }
    CHECK(!merge_tracks(&block,512,tracks,16) && block.count==256);
    CHECK(!memcmp(block.events,expected,sizeof expected));
    CHECK(!ostf_synth_process(s,left,right,512,block.events,block.count));
    CHECK(left[300]!=0 && right[300]!=0);
    for (unsigned i=495;i<512;++i) CHECK(left[i]==0 && right[i]==0);
    ostf_synth_reset(s);
    CHECK(!ostf_synth_process(s,ref_l,ref_r,512,expected,256));
    CHECK(!memcmp(left,ref_l,sizeof left) && !memcmp(right,ref_r,sizeof right));
    ostf_synth_reset(s);
    return 0;
}

int main(void) {
    CHECK(!limits());
    ostf_synth *s=ostf_synth_create(48000,32);
    CHECK(s && !ostf_synth_patch(s,0,1,SYN_FM,NULL));
    CHECK(!full_rack(s));
    /* Both source tracks use channel 0 and key 60. Stop only the left track. */
    const synth_event a[]={{0,192,0,0,0},{0,176,10,0,0},{127,144,60,100,0},
        {128,176,66,127,0},{256,128,60,0,0},{512,176,64,127,0},
        {2048,176,64,0,0},{2048,176,66,0,0},{2048,176,123,0,0}};
    const synth_event b[]={{0,192,1,0,0},{0,176,10,127,0},{127,144,60,100,0},
        {1024,224,0,80,0},{4095,176,64,127,0}};
    const synth_event tail[]={{0,128,60,0,0},{1024,176,64,0,0}};
    const track_input first[]={{15,a,9},{2,b,5}}, second[]={{15,NULL,0},{2,tail,2}};
    static float left[8192],right[8192],solo[4096],unused[4096];
    track_block block;
    FILE *log=NULL;
    CHECK(!fopen_s(&log,"tracks.events","w"));
    for (unsigned k=0;k<2;++k) {
        CHECK(!merge_tracks(&block,4096,k ? second : first,2));
        CHECK(block.count==(k ? 2u : 14u));
        for (unsigned j=0;j<block.count;++j) {
            synth_event e=block.events[j];
            CHECK(fprintf(log,"%u %u %u %u\n",4096*k+e.frame,e.status,e.a,e.b)>0);
        }
        CHECK(!ostf_synth_process(s,left+4096*k,right+4096*k,4096,block.events,block.count));
    }
    CHECK(!fclose(log));
    CHECK(left[1800]!=0 && right[1800]!=0 && right[4800]!=0);
    for (unsigned j=4096;j<8192;++j) CHECK(left[j]==0);
    for (unsigned j=7200;j<8192;++j) CHECK(right[j]==0);
    ostf_synth_reset(s);
    for (unsigned k=0;k<2;++k) {
        const track_input *only=k ? second+1 : first+1;
        CHECK(!ostf_synth_process(s,unused,solo,4096,only->events,only->count));
        CHECK(!memcmp(solo,right+4096*k,sizeof solo));
    }
    ostf_synth_destroy(s);
    FILE *pcm=NULL;
    CHECK(!fopen_s(&pcm,"tracks.f32","wb"));
    CHECK(fwrite(left,sizeof(float),8192,pcm)==8192);
    CHECK(fwrite(right,sizeof(float),8192,pcm)==8192);
    CHECK(!fclose(pcm));
    puts("C11 shared synth: isolated stop, 16 routes and 256-event limit OK");
    return 0;
}
