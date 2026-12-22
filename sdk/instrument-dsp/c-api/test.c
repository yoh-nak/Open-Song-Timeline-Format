#include "ostf_keys.h"
#include <stdio.h>
#include <string.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr,"failed: %d %s\n",__LINE__,#x); return 1; } } while (0)

static int silent(const float *p,unsigned n) {
    for (unsigned i=0;i<n;i++) if (p[i]!=0) return 0;
    return 1;
}

int main(void) {
    float l[129],r[129],a[128],b[128];
    ostf_keys *k=NULL,*other=NULL;
    ostf_keys_event events[65]={{31,0,{0x90,60,96}},{127,0,{0x90,61,255}}};
    CHECK(sizeof(ostf_keys_event)==8 && ostf_keys_abi()==1);
    CHECK(ostf_keys_create(8000,128,NULL,0,&k)==OSTF_KEYS_RATE && !k);
    CHECK(ostf_keys_create(44100,513,NULL,0,&k)==OSTF_KEYS_BLOCK && !k);
    CHECK(ostf_keys_create(48000,128,"bad",3,&k)==OSTF_KEYS_STATE && !k);
    CHECK(ostf_keys_create(44100,128,NULL,0,&k)==0);
    CHECK(ostf_keys_create(44100,128,NULL,0,&other)==0);
    l[128]=r[128]=77;
    CHECK(ostf_keys_process(k,l,r,128,NULL,0)==OSTF_KEYS_STOPPED);
    CHECK(silent(l,128) && silent(r,128));
    CHECK(!ostf_keys_start(k) && !ostf_keys_start(other));
    l[0]=42;
    /* Reject bad alignment before dereferencing either buffer. */
    CHECK(ostf_keys_process(k,(float*)((unsigned char*)l+1),r,127,NULL,0)==OSTF_KEYS_ARGUMENT);
    CHECK(l[0]==42);
    CHECK(ostf_keys_process(k,l,r,128,(ostf_keys_event*)((unsigned char*)events+1),1)==OSTF_KEYS_EVENTS);
    CHECK(silent(l,128) && silent(r,128));
    l[0]=42;
    CHECK(ostf_keys_process(k,l,l+1,128,NULL,0)==OSTF_KEYS_ARGUMENT && l[0]==42);
    CHECK(ostf_keys_process(k,l,r,129,NULL,0)==OSTF_KEYS_BLOCK && l[0]==42);
    CHECK(ostf_keys_process(k,l,r,128,NULL,1)==OSTF_KEYS_EVENTS);
    CHECK(ostf_keys_process(k,l,r,128,events,65)==OSTF_KEYS_EVENTS);
    CHECK(ostf_keys_process(k,l,r,128,events,2)==OSTF_KEYS_EVENTS);
    CHECK(silent(l,128) && silent(r,128));
    events[1]=(ostf_keys_event){128,0,{0x80,60,0}};
    CHECK(ostf_keys_process(k,l,r,128,events,2)==OSTF_KEYS_EVENTS);
    CHECK(!ostf_keys_process(k,l,r,128,events,1));
    CHECK(silent(l,31) && !silent(l+31,97));
    CHECK(!ostf_keys_process(other,a,b,128,events,1));
    CHECK(!memcmp(l,a,sizeof a) && !memcmp(r,b,sizeof b));
    /* Reject a bad second event after an active note, then retry the block. */
    events[0]=(ostf_keys_event){0,0,{0x80,60,0}};
    events[1]=(ostf_keys_event){127,0,{0x91,67,90}};
    CHECK(ostf_keys_process(k,l,r,128,events,2)==OSTF_KEYS_EVENTS);
    CHECK(silent(l,128) && silent(r,128));
    CHECK(!ostf_keys_process(k,l,r,128,NULL,0));
    CHECK(!ostf_keys_process(other,a,b,128,NULL,0));
    CHECK(!memcmp(l,a,sizeof a) && !memcmp(r,b,sizeof b));
    CHECK(!ostf_keys_stop(k) && !ostf_keys_start(k));
    CHECK(!ostf_keys_process(k,l,r,128,NULL,0) && silent(l,128) && silent(r,128));
    CHECK(!ostf_keys_process(other,a,b,128,NULL,0) && !silent(a,128));
    for (unsigned i=0;i<64;i++)
        events[i]=(ostf_keys_event){127,0,{0xb0,7,90}};
    CHECK(!ostf_keys_process(k,l,r,128,events,64));
    CHECK(l[128]==77 && r[128]==77);
    ostf_keys_destroy(other);
    ostf_keys_destroy(k);
    ostf_keys_destroy(NULL);
    puts("C ABI 1: lifecycle, atomic rejection, isolation, offsets and guards OK");
    return 0;
}
