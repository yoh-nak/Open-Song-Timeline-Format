/* Frozen ABI 1 checks. Compile as C11 against the installed header and DLL. */
#include "ostf_keys.h"
#include <stddef.h>
#include <stdio.h>
#include <math.h>
#include <string.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr,"line %d: %s\n",__LINE__,#x); return 1; } } while (0)

_Static_assert(OSTF_KEYS_ABI==1 && OSTF_KEYS_MAX_FRAMES==512 &&
               OSTF_KEYS_MAX_EVENTS==64, "ABI 1 limits changed");
_Static_assert(sizeof(float)==4 && sizeof(ostf_keys_event)==8 &&
               _Alignof(ostf_keys_event)==4 && offsetof(ostf_keys_event,frame)==0 &&
               offsetof(ostf_keys_event,track)==4 && offsetof(ostf_keys_event,midi)==5,
               "ABI 1 layout changed");
_Static_assert(OSTF_KEYS_OK==0 && OSTF_KEYS_ARGUMENT==1 && OSTF_KEYS_RATE==2 &&
               OSTF_KEYS_STATE==3 && OSTF_KEYS_ID==4 && OSTF_KEYS_VERSION==5 &&
               OSTF_KEYS_APPLY==6 && OSTF_KEYS_VERIFY==7 && OSTF_KEYS_MEMORY==8 &&
               OSTF_KEYS_STOPPED==9 && OSTF_KEYS_BLOCK==10 && OSTF_KEYS_EVENTS==11 &&
               OSTF_KEYS_INTERNAL==12 && OSTF_KEYS_MISSING==13, "ABI 1 codes changed");

static const ostf_keys_event score[]={
    {0,0,{0x90,60,96}}, {0,1,{0x90,67,95}}, {0,2,{0x91,36,93}},
    {0,3,{0x91,43,92}}, {31,1,{0xb0,64,127}}, {63,0,{0x80,60,0}},
    {64,0,{0x90,60,74}}, {126,2,{0xe1,0,80}}, {127,3,{0xb1,10,10}},
    {255,1,{0x80,67,0}}, {256,0,{0xb0,11,86}}, {479,2,{0x81,36,0}},
    {480,2,{0x91,38,87}}, {511,0,{0x80,60,0}}, {512,0,{0xb0,64,0}},
    {512,0,{0x90,60,110}}, {513,2,{0xe1,0,64}}, {960,0,{0x90,60,0}},
    {1023,2,{0x81,38,0}}, {1024,3,{0x81,43,0}}
};
enum { length=1537, count=sizeof score/sizeof *score };
static float ref[2][length];

static int pass(uint32_t hz,uint32_t width,int baseline) {
    ostf_keys *k=NULL;
    CHECK(!ostf_keys_create(hz,width,NULL,0,&k) && k);
    CHECK(!ostf_keys_start(k));
    unsigned next=0;
    float l[513],r[513];
    int sound=0;
    for (unsigned at=0;at<length;at+=width) {
        unsigned n=length-at<width ? length-at : width;
        ostf_keys_event local[count];
        unsigned used=0;
        while (next<count && score[next].frame<at+n) {
            local[used]=score[next++];
            local[used++].frame-=at;
        }
        l[n]=r[n]=123;
        CHECK(!ostf_keys_process(k,l,r,n,local,used));
        CHECK(l[n]==123 && r[n]==123);
        for (unsigned j=0;j<n;j++) {
            CHECK(isfinite(l[j]) && isfinite(r[j]));
            if (l[j]!=0 && r[j]!=0) sound=1;
            if (baseline) { ref[0][at+j]=l[j]; ref[1][at+j]=r[j]; }
            else CHECK(l[j]==ref[0][at+j] && r[j]==ref[1][at+j]);
        }
    }
    CHECK(sound && next==count);
    CHECK(!ostf_keys_stop(k));
    ostf_keys_destroy(k);
    return 0;
}

int main(void) {
    const uint32_t rates[]={32000,44100,48000,88200,96000,192000};
    CHECK(ostf_keys_abi()==1);
    for (unsigned i=0;i<sizeof rates/sizeof *rates;i++) {
        CHECK(!pass(rates[i],512,1));
        for (unsigned n=1;n<=512;n++) CHECK(!pass(rates[i],n,0));
        printf("%u Hz, widths 1..512, 1537 frames each, exact\n",rates[i]);
    }
    return 0;
}
