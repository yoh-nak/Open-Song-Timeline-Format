#ifndef KEYS_RENDER_H
#define KEYS_RENDER_H
#include "ostf_keys.h"
#include <stddef.h>
#include <string.h>

/* A prepared host owns one running instance. The timeline is immutable, sorted
   and in absolute frames. A failed slice after a successful one requires reset. */
typedef struct {
    ostf_keys *keys;
    const ostf_keys_event *score;
    uint32_t count, next, position, width;
    int fault;
} keys_player;

static int player_start(keys_player *p, ostf_keys *keys, uint32_t width,
                        const ostf_keys_event *score, uint32_t count) {
    if (!p || !keys || !width || width>OSTF_KEYS_MAX_FRAMES || (!score && count))
        return OSTF_KEYS_ARGUMENT;
    for (uint32_t i=1;i<count;i++)
        if (score[i].frame<score[i-1].frame) return OSTF_KEYS_EVENTS;
    int rc=ostf_keys_start(keys);
    if (!rc) *p=(keys_player){keys,score,count,0,0,width,0};
    return rc;
}

/* Bound callback work and preflight event density before changing the synth.
   Outputs are separate float planes. No allocation, locks or I/O here. */
#define HOST_MAX_FRAMES 4096u
static int player_render(keys_player *p,float *l,float *r,uint32_t n) {
    if (!p || !p->keys || !l || !r) return OSTF_KEYS_ARGUMENT;
    if (!n || n>HOST_MAX_FRAMES || n>UINT32_MAX-p->position) return OSTF_KEYS_BLOCK;
    uintptr_t a=(uintptr_t)l,b=(uintptr_t)r;
    if ((a>b ? a-b : b-a)<n*sizeof(float)) return OSTF_KEYS_ARGUMENT;
    int rc=p->fault ? OSTF_KEYS_STOPPED : OSTF_KEYS_OK;
    if (rc) goto silent;
    uint32_t next=p->next;
    for (uint32_t pos=0;pos<n;pos+=p->width) {
        uint32_t size=n-pos<p->width ? n-pos : p->width;
        uint32_t first=next;
        while (next<p->count && p->score[next].frame<p->position+pos+size) {
            if (++next-first>OSTF_KEYS_MAX_EVENTS) { rc=OSTF_KEYS_EVENTS; goto silent; }
        }
    }
    ostf_keys_event local[OSTF_KEYS_MAX_EVENTS];
    next=p->next;
    for (uint32_t pos=0;pos<n;pos+=p->width) {
        uint32_t size=n-pos<p->width ? n-pos : p->width;
        uint32_t base=p->position+pos, used=0;
        while (next<p->count && p->score[next].frame<base+size) {
            local[used]=p->score[next++];
            local[used++].frame-=base;
        }
        rc=ostf_keys_process(p->keys,l+pos,r+pos,size,local,used);
        if (rc) {
            if (pos) {
                p->fault=1;
            }
            goto silent;
        }
    }
    p->position+=n;
    p->next=next;
    return OSTF_KEYS_OK;
silent:
    memset(l,0,n*sizeof(float));
    memset(r,0,n*sizeof(float));
    return rc;
}
#endif
