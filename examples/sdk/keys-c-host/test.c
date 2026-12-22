#include "keys_render.h"
#include <stdio.h>
#define CHECK(x) do { if (!(x)) {fprintf(stderr,"line %d: %s\n",__LINE__,#x);return 1;} } while (0)
static float l[4097],r[4097];

static int silent(unsigned n) {
    for (unsigned i=0;i<n;i++) if (l[i]!=0 || r[i]!=0) return 0;
    return 1;
}

int main(void) {
    keys_player p={0};
    ostf_keys *keys=NULL;
    ostf_keys_event e[66]={{511,0,{0x90,64,100}},{512,0,{0x80,64,0}},{960,0,{0x90,72,90}}};
    CHECK(!ostf_keys_create(48000,512,NULL,0,&keys));
    CHECK(!player_start(&p,keys,512,e,3));
    CHECK(!player_render(&p,l,r,960) && p.next==2 && p.position==960);
    CHECK(silent(511));
    CHECK(!player_render(&p,l,r,1) && p.next==3 && p.position==961);
    l[0]=33;
    CHECK(player_render(&p,l,r,4097)==OSTF_KEYS_BLOCK && l[0]==33);
    CHECK(player_render(&p,l,l+1,480)==OSTF_KEYS_ARGUMENT && l[0]==33);
    e[1].frame=10;
    CHECK(player_start(&p,keys,512,e,3)==OSTF_KEYS_EVENTS && p.position==961);

    /* Density failure in slice two must not commit slice one. */
    e[0]=(ostf_keys_event){0,0,{0x90,60,100}};
    for (unsigned i=1;i<66;i++) e[i]=(ostf_keys_event){512,0,{0xb0,7,100}};
    CHECK(!player_start(&p,keys,512,e,66));
    CHECK(player_render(&p,l,r,1024)==OSTF_KEYS_EVENTS);
    CHECK(!p.position && !p.next && !p.fault && silent(1024));
    CHECK(!player_render(&p,l,r,512) && p.next==1 && !silent(512));
    CHECK(!player_start(&p,keys,512,e,65));
    CHECK(!player_render(&p,l,r,1024) && p.next==65);

    /* A bad channel in slice two cannot roll back an already committed slice. */
    e[1].midi[0]=0x91;
    CHECK(!player_start(&p,keys,512,e,2));
    CHECK(player_render(&p,l,r,960)==OSTF_KEYS_EVENTS && silent(960));
    CHECK(p.fault && !p.next && !p.position);
    CHECK(player_render(&p,l,r,1)==OSTF_KEYS_STOPPED);
    CHECK(!player_start(&p,keys,512,NULL,0));
    CHECK(!player_render(&p,l,r,4096) && silent(4096));
    CHECK(!ostf_keys_stop(keys));
    ostf_keys_destroy(keys);
    puts("slice edges, density preflight, fault latch and reset OK");
    return 0;
}
