/* Independent plug-in callback example and repeatable Windows timing probe. */
#include "synth.h"
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <math.h>
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <avrt.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr,"failed line %d: %s\n",__LINE__,#x); return 1; } } while(0)

static float l[4096],r[4096],a[4096],b[4096];
static int setup(ostf_synth *s) {
    float wave[1024];
    for (int i=0;i<1024;i++) wave[i]=(float)sin(6.283185307179586*i/1024);
    CHECK(!ostf_synth_patch(s,0,1,SYN_FM,NULL));
    CHECK(!ostf_synth_patch(s,0,2,SYN_TABLE,wave));
    CHECK(!ostf_synth_patch(s,0,3,SYN_STRING,NULL));
    CHECK(!ostf_synth_patch(s,130,5,SYN_STRING,NULL));
    wave[0]=NAN;
    CHECK(ostf_synth_patch(s,0,2,SYN_TABLE,wave)==SYN_ARGUMENT);
    return 0;
}

static int verify(ostf_synth *s) {
    const synth_event song[]={
        {0,0xb0,10,0,0},{7,0x90,60,80,0},{63,0xc1,1,0,0},{64,0x91,64,95,0},
        {126,0xc2,2,0,0},{127,0x92,67,90,0},{128,0xbf,0,1,0},{128,0xbf,32,2,0},
        {128,0xcf,5,0,0},{128,0x9f,69,101,0},{250,0xb1,64,127,0},{260,0x81,64,0,0},
        {261,0x91,64,100,0},{512,0x91,64,0,0},{620,0xb1,64,0,0},{1023,0xb0,120,0,0},
        {1700,0xb2,123,0,0},{2000,0xbf,120,0,0}};
    const unsigned total=sizeof song/sizeof song[0];
    CHECK(!ostf_synth_process(s,a,b,4096,song,total));
    CHECK(a[7]==0 && a[8]!=0 && b[8]==0 && b[65]!=0);
    for (unsigned width=1;width<=512;width*=2) {
        ostf_synth_reset(s);
        unsigned k=0;
        for (unsigned at=0;at<4096;at+=width) {
            synth_event local[32];
            unsigned n=0;
            while (k<total && song[k].frame<at+width) {
                local[n]=song[k++];
                local[n++].frame-=at;
            }
            CHECK(!ostf_synth_process(s,l+at,r+at,width,local,n));
        }
        CHECK(!memcmp(a,l,sizeof l) && !memcmp(b,r,sizeof r));
    }
    double energy[4]={0};
    for (unsigned i=0;i<4;i++) {
        ostf_synth_reset(s);
        synth_event note[]={{0,0xc0,(uint8_t)i,0,0},{0,0x90,69,120,0}};
        CHECK(!ostf_synth_process(s,l,r,4096,note,2));
        for (int j=0;j<4096;j++) energy[i]+=l[j]*l[j];
        CHECK(isfinite(energy[i]) && energy[i]>0.001);
        for (unsigned j=0;j<i;j++) CHECK(fabs(energy[i]-energy[j])>0.001);
        if (i==SYN_TABLE) {
            int crossings=0;
            for (int j=1;j<4096;j++) crossings+=l[j-1]<=0 && l[j]>0;
            CHECK(crossings==38);
        }
    }
    ostf_synth_reset(s);
    synth_event bad[]={{0,0x90,60,110,0},{1,0xc0,127,0,0}};
    CHECK(ostf_synth_process(s,l,r,64,bad,2)==SYN_UNMAPPED);
    CHECK(!ostf_synth_process(s,l,r,64,NULL,0));
    for (int j=0;j<64;j++) CHECK(!l[j] && !r[j]);
    bad[1].frame=64;
    CHECK(ostf_synth_process(s,l,r,64,bad,2)==SYN_MIDI);
    CHECK(ostf_synth_process(s,l,l+1,64,NULL,0)==SYN_ARGUMENT);
    CHECK(ostf_synth_process(s,l,r,64,bad,257)==SYN_ARGUMENT);
    synth_event held[]={{0,0x9f,69,90,0},{128,0xbf,64,127,0},{129,0x8f,69,0,0}};
    CHECK(!ostf_synth_process(s,l,r,4096,held,3));
    CHECK(l[4095]!=0 && ostf_synth_patch(s,0,3,SYN_STRING,NULL)==SYN_ARGUMENT);
    synth_event up={0,0xbf,64,0,0};
    CHECK(!ostf_synth_process(s,l,r,4096,&up,1) && !l[4095]);
    synth_event kill[]={{0,0x90,69,90,0},{30,0xb0,120,0,0}};
    CHECK(!ostf_synth_process(s,l,r,64,kill,2) && l[29]!=0 && !l[30]);
    printf("exact 10 partitions, energy %.5f %.5f %.5f %.5f\n",energy[0],energy[1],energy[2],energy[3]);
    return 0;
}

static int order(const void *x,const void *y) {
    double lval=*(const double*)x, rval=*(const double*)y;
    return (lval>rval)-(lval<rval);
}

static int measure(ostf_synth *s,unsigned width) {
    enum { N=4096 };
    static double times[N];
    unsigned late=0;
    LARGE_INTEGER start,end,hz;
    CHECK(QueryPerformanceFrequency(&hz));
    ostf_synth_reset(s);
    synth_event chord[48];
    for (unsigned i=0;i<16;i++)
        chord[i]=(synth_event){0,(uint8_t)(0xc0+i),(uint8_t)(i%4),0,0};
    for (unsigned i=0;i<32;i++)
        chord[16+i]=(synth_event){0,(uint8_t)(0x90+i%16),(uint8_t)(42+i),90,0};
    synth_event automation[48];
    for (int j=0;j<N;j++) {
        for (unsigned c=0;c<16;c++) {
            automation[c]=(synth_event){0,(uint8_t)(0xb0+c),74,(uint8_t)((j+c*8)%128),0};
            unsigned wheel=(j*157u+c*769u)&16383u;
            automation[c+16]=(synth_event){width/2,(uint8_t)(0xe0+c),
                (uint8_t)(wheel&127),(uint8_t)(wheel>>7),0};
            automation[c+32]=(synth_event){width-1,(uint8_t)(0xb0+c),72,(uint8_t)(127-j%128),0};
        }
        QueryPerformanceCounter(&start);
        int rc=ostf_synth_process(s,l,r,width,j%64 ? automation : chord,48);
        QueryPerformanceCounter(&end);
        CHECK(!rc);
        times[j]=(end.QuadPart-start.QuadPart)*1e6/hz.QuadPart;
        late+=times[j]>width*1e6/48000.;
    }
    qsort(times,N,sizeof(double),order);
    printf("%u frames median/p99/max us %.3f %.3f %.3f late %u/%u\n",width,
        (times[N/2-1]+times[N/2])/2,times[(99*N-1)/100],times[N-1],late,N);
    return 0;
}

int main(int argc,char **argv) {
    ostf_synth *s=ostf_synth_create(48000,32);
    CHECK(s && !setup(s) && !verify(s));
    HANDLE task=NULL;
    if (argc!=1) {
        DWORD index=0;
        CHECK(argc==2 && !strcmp(argv[1],"--mmcss"));
        task=AvSetMmThreadCharacteristicsW(L"Audio",&index);
        CHECK(task);
    }
    CHECK(!measure(s,64) && !measure(s,128) && !measure(s,480));
    if (task) CHECK(AvRevertMmThreadCharacteristics(task));
    ostf_synth_destroy(s);
    return 0;
}
