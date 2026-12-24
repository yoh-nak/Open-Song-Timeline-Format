#define OSTF_SYNTH_BUILD
#include "synth.h"
#include <math.h>
#include <stdlib.h>
#include <string.h>

enum { SLOTS=128, SIZE=1024, VOICES=32 };
#ifdef OSTF_SYNTH_CLAP
enum { MIN_RATE=1000, MAX_RATE=1000000 };
#else
enum { MIN_RATE=32000, MAX_RATE=96000 };
#endif
typedef struct {
    unsigned bank, program, engine;
    float wave[SIZE];
} patch;
/* Signed CC displacement or pitch ratio offset. Advance once per channel frame,
   including silent frames. Re-target from the last value actually rendered. */
typedef struct {
    float value, target, delta;
    unsigned remaining;
} ramp;

static void set_target(ramp *r, float target, unsigned frames) {
    if (target==r->target) return;
    r->target=target;
    r->remaining=frames;
    r->delta=(target-r->value)/r->remaining;
}

static void advance(ramp *r) {
    if (r->remaining) {
        if (--r->remaining) r->value+=r->delta;
        else r->value=r->target;
    }
}

typedef struct {
    unsigned bank, slot, pedal, volume, pan, expression;
    ramp brightness, release, bend;
    unsigned sostenuto;
} part;
typedef struct {
    unsigned active, channel, key, slot, down, releasing, captured;
    unsigned pos, length, seed, fill;
    uint64_t age;
    float phase, step, level, velocity, filter, last;
    float saw_step, saw_gain[3];
    unsigned saw_count;
} voice;
struct ostf_synth {
    unsigned limit, used, ramp_frames;
    float rate;
    uint64_t clock;
    part parts[16];
    patch patches[SLOTS];
    voice v[VOICES];
    float step[128], sine[SIZE], bend_offset[16384];
    unsigned capacity;
    float *delay;
};

void ostf_synth_reset(ostf_synth *s) {
    if (!s) return;
    memset(s->v,0,sizeof s->v);
    s->clock=0;
    for (unsigned c=0;c<16;c++) s->parts[c]=(part){0,0,0,100,64,127,{0},{0},{0},0};
}

#ifdef OSTF_SYNTH_CLAP
/* Private CLAP setup, with slots 0..3 installed in program order. */
void ostf_synth_clap_setup(ostf_synth *s, const uint8_t *data) {
    ostf_synth_reset(s);
    for (unsigned c=0;c<16;c++,data+=6) {
        part *p=&s->parts[c];
        p->slot=data[0];
        p->volume=data[1];
        p->pan=data[2];
        p->expression=data[3];
        p->brightness.value=p->brightness.target=data[4]-64.f;
        p->release.value=p->release.target=data[5]-64.f;
    }
}
void ostf_synth_clap_read(const ostf_synth *s, uint8_t *data) {
    for (unsigned c=0;c<16;c++,data+=6) {
        const part *p=&s->parts[c];
        data[0]=(uint8_t)p->slot;
        data[1]=(uint8_t)p->volume;
        data[2]=(uint8_t)p->pan;
        data[3]=(uint8_t)p->expression;
        data[4]=(uint8_t)(64.f+p->brightness.target);
        data[5]=(uint8_t)(64.f+p->release.target);
    }
}
ostf_synth *ostf_synth_create_clap(double rate, uint32_t voices) {
#else
ostf_synth *ostf_synth_create(uint32_t rate, uint32_t voices) {
#endif
    if (!(rate>=MIN_RATE && rate<=MAX_RATE) || !voices || voices>VOICES) return NULL;
    ostf_synth *s=calloc(1,sizeof *s);
    if (!s) return NULL;
    s->limit=voices;
    s->rate=(float)rate;
    s->ramp_frames=(unsigned)ceil(rate/200.0);
    /* MIDI 0 at -2 semitones is above 7 Hz. Include the interpolation tap. */
    s->capacity=1;
    while (s->capacity<rate/7+3) s->capacity*=2;
    s->delay=calloc((size_t)voices*s->capacity,sizeof(float));
    if (!s->delay) { free(s); return NULL; }
    s->used=1;
    /* MIDI center and both endpoints are exact table indices. */
    for (int i=0;i<16384;i++) {
        double normalized=(i-8192)/(i<8192 ? 8192. : 8191.);
        s->bend_offset[i]=(float)(exp2(normalized/6.)-1.);
    }
    for (int i=0;i<128;i++) s->step[i]=(float)(440.*exp2((i-69)/12.)/rate);
    for (unsigned i=0;i<SIZE;i++) s->sine[i]=(float)sin(6.283185307179586*i/SIZE);
    ostf_synth_reset(s);
    return s;
}

void ostf_synth_destroy(ostf_synth *s) { if (s) free(s->delay); free(s); }

static unsigned find_slot(const ostf_synth *s, unsigned bank, unsigned program) {
    for (unsigned i=0;i<s->used;i++)
        if (s->patches[i].bank==bank && s->patches[i].program==program) return i;
    return s->used;
}

int ostf_synth_patch(ostf_synth *s, uint32_t bank, uint32_t program,
                     uint32_t engine, const float *table) {
    if (!s || bank>16383 || program>127 || engine>SYN_STRING ||
        (engine==SYN_TABLE)!=(table!=NULL)) return SYN_ARGUMENT;
    for (unsigned j=0;j<s->limit;j++) if (s->v[j].active) return SYN_ARGUMENT;
    if (table) for (unsigned j=0;j<SIZE;j++)
        if (!(table[j]>=-1 && table[j]<=1)) return SYN_ARGUMENT;
    unsigned i=find_slot(s,bank,program);
    if (i==SLOTS) return SYN_FULL;
    patch *p=&s->patches[i];
    p->bank=bank;
    p->program=program;
    p->engine=engine;
    if (table) memcpy(p->wave,table,sizeof p->wave);
    if (i==s->used) s->used++;
    return SYN_OK;
}

/* Preflight and render use identical bank and program transitions. */
static int select_patch(const ostf_synth *s, part *p, synth_event e) {
    if ((e.status>>4)==12) {
        unsigned i=find_slot(s,p->bank,e.a);
        if (i==s->used) return SYN_UNMAPPED;
        p->slot=i;
    } else if (e.a==0) p->bank=(p->bank&127u)|(e.b<<7);
    else p->bank=(p->bank&16256u)|e.b;
    return SYN_OK;
}

static void dispatch(ostf_synth *s, synth_event e) {
    unsigned c=e.status&15, op=e.status>>4;
    part *p=&s->parts[c];
    if (op==12 || (op==11 && (e.a==0 || e.a==32))) {
        select_patch(s,p,e);
        return;
    }
    if (op==14) {
        set_target(&p->bend,s->bend_offset[e.a+(e.b<<7)],s->ramp_frames);
        return;
    }
    if (op==9 && e.b) {
        /* Reject a note before voice stealing if its fundamental could
           reach Nyquist within the supported bend range. */
        if (s->step[e.a]*(1.f+s->bend_offset[16383])>=0.5f) return;
        voice *v=s->v;
        for (unsigned i=0;i<s->limit;i++) {
            voice *q=&s->v[i];
            if (!q->active) { v=q; break; }
            if (q->releasing>v->releasing ||
                (q->releasing==v->releasing && q->age<v->age)) v=q;
        }
        *v=(voice){0};
        v->active=v->down=1;
        v->age=++s->clock;
        v->slot=p->slot;
        v->channel=c;
        v->key=e.a;
        v->velocity=e.b/127.f;
        v->step=s->step[e.a];
        unsigned n=(unsigned)(1.f/v->step);
        v->length=n;
        v->seed=(unsigned)v->age*1664525u+1013904223u;
        return;
    }
    if (op==11) {
        if (e.a==74) { set_target(&p->brightness,e.b-64.f,s->ramp_frames); return; }
        if (e.a==72) { set_target(&p->release,e.b-64.f,s->ramp_frames); return; }
        if (e.a==7) { p->volume=e.b; return; }
        if (e.a==10) { p->pan=e.b; return; }
        if (e.a==11) { p->expression=e.b; return; }
        if (e.a==64) p->pedal=e.b>=64;
        if (e.a==66) {
            unsigned on=e.b>=64;
            if (on==p->sostenuto) return; /* Do not catch later notes on repeated CC. */
            p->sostenuto=on;
        }
    }
    voice *oldest=NULL;
    for (unsigned i=0;i<s->limit;i++) {
        voice *v=&s->v[i];
        if (!v->active || v->channel!=c) continue;
        if (op!=11) {
            if (v->down && v->key==e.a && (!oldest || v->age<oldest->age)) oldest=v;
        } else {
            if (e.a==66) v->captured=p->sostenuto && v->down;
            if (e.a==120) v->active=0;
            if (e.a==123) v->down=0;
            if (!p->pedal && !v->captured && !v->down) v->releasing=1;
        }
    }
    if (oldest) { oldest->down=0; oldest->releasing=!p->pedal && !oldest->captured; }
}

#ifdef OSTF_SYNTH_CLAP
/* The CLAP adapter validates messages and renders up to the event frame first. */
void ostf_synth_clap_control(ostf_synth *s, synth_event event) {
    dispatch(s,event);
}
#endif

static float lookup(const float *wave,float phase) {
    float x=(phase-floorf(phase))*SIZE;
    unsigned i=(unsigned)x;
    return wave[i&1023]+(wave[(i+1)&1023]-wave[i&1023])*(x-i);
}

/* The quadratic PolyBLEP saw has sine amplitudes -2*sinc(k*d)^2/(pi*k).
   Above 1/8 cycle per sample at most three harmonics fit. Keep their
   levels and phase while excluding the higher, folded components. */
static float saw_smooth(float x) {
    return x*x*(3.f-2.f*x);
}

static float saw_limited(const float *sine,voice *v,float t,float d) {
    /* A held pitch reuses coefficients. A bend updates them on its
       exact sample, without quantizing the pitch or resetting phase. */
    if (d!=v->saw_step) {
        v->saw_step=d;
        v->saw_count=0;
        for (int k=1;k<=3;k++) {
            float frequency=k*d;
            if (frequency>=0.5f) break;
            float a=lookup(sine,0.5f*frequency)/(3.14159265f*frequency);
            float gain=a*a/k;
            if (k>1 && frequency>0.465f)
                gain*=saw_smooth((0.5f-frequency)/0.035f);
            v->saw_gain[v->saw_count++]=gain;
        }
    }
    float limited=0;
    for (unsigned k=0;k<v->saw_count;k++) {
        /* Phase is nonnegative and below three cycles. */
        float x=(k+1)*t*SIZE;
        unsigned i=(unsigned)x;
        float a=sine[i&(SIZE-1)];
        limited-=v->saw_gain[k]*(a+(sine[(i+1)&(SIZE-1)]-a)*(x-i));
    }
    return limited*0.636619772f;
}

static float sample(ostf_synth *s,unsigned i) {
    voice *v=&s->v[i];
    const patch *p=&s->patches[v->slot];
    const part *channel=&s->parts[v->channel];
    float tone=channel->brightness.value/64.f;
    float ratio=1.f+channel->bend.value;
    float t=v->phase,d=v->step*ratio,x;
    v->phase+=d;
    if (v->phase>=1) v->phase-=1;
    switch (p->engine) {
    case SYN_SAW:
        if (d>=0.16f) {
            x=saw_limited(s->sine,v,t,d);
        } else {
            x=2*t-1;
            if (t<d) { float u=1-t/d; x+=u*u; }
            else if (t>1-d) { float u=1+(t-1)/d; x-=u*u; }
            if (d>0.125f)
                x+=saw_smooth((d-0.125f)/0.035f)*(saw_limited(s->sine,v,t,d)-x);
        }
        v->filter+=(0.28f+tone*(tone<0 ? 0.26f : 0.7f))*(x-v->filter);
        x=v->filter;
        break;
    case SYN_FM:
        x=lookup(s->sine,t+(0.32f+tone*0.32f)*v->velocity*lookup(s->sine,2*t));
        break;
    case SYN_TABLE:
        x=lookup(p->wave,t);
        v->filter+=0.035f*(x-v->filter);
        if (fabsf(v->filter)<1e-18f) v->filter=0;
        if (tone<0) x+=(-tone)*(v->filter-x);
        else if (tone>0) x+=tone*0.5f*(lookup(p->wave,t*2)-x);
        break;
    default: {
        /* Keep the original loop at center. Compensate the averaging filter's
           low-frequency delay when bending, relative to that original loop.
           The allocated line covers the full downward bend. */
        float *line=s->delay+i*s->capacity;
        float mix=0.5f-0.4f*fmaxf(0,tone);
        float period=ratio==1.f ? (float)v->length : (v->length+mix)/ratio-mix;
        unsigned whole=(unsigned)period;
        float frac=period-whole;
        if (v->fill<whole+(frac>0)) {
            v->seed=v->seed*1664525u+1013904223u;
            x=(v->seed>>8)*(1.f/8388608.f)-1;
        } else {
            unsigned read=(v->pos-whole)&(s->capacity-1);
            float a=line[read];
            if (frac>0) a+=frac*(line[(read-1)&(s->capacity-1)]-a);
            x=tone==0 ? 0.498f*(a+v->last) :
                (0.996f+0.06f*fminf(0,tone))*((1-mix)*a+mix*v->last);
            v->last=a;
            if (fabsf(x)<1e-18f) x=0;
        }
        line[v->pos]=x;
        v->pos=(v->pos+1)&(s->capacity-1);
        if (v->fill<s->capacity) v->fill++;
    }
    }
    if (v->releasing) {
        float release=channel->release.value;
        float ms=40.f+release*(release<0 ? 35.f/64.f : 280.f/63.f);
        v->level-=(1000.f/ms)/s->rate;
        if (v->level<=0) { v->active=0; return 0; }
    } else if (v->level<1) {
        v->level+=500.f/s->rate;
        if (v->level>1) v->level=1;
    }
    return x*v->level*v->velocity;
}

int ostf_synth_process(ostf_synth *s,float *l,float *r,uint32_t n,
                       const synth_event *events,uint32_t count) {
    if (!s || !l || !r || !n || n>4096 || (uintptr_t)l%4 || (uintptr_t)r%4 ||
        ((uintptr_t)l>(uintptr_t)r ? (uintptr_t)l-(uintptr_t)r : (uintptr_t)r-(uintptr_t)l)<n*sizeof(float))
        return SYN_ARGUMENT;
    memset(l,0,n*sizeof(float));
    memset(r,0,n*sizeof(float));
    if (count>256 || (count && (!events || (uintptr_t)events%4))) return SYN_ARGUMENT;
    part preview[16];
    memcpy(preview,s->parts,sizeof preview);
    for (unsigned k=0;k<count;k++) {
        synth_event e=events[k];
        unsigned op=e.status>>4;
        if (e.frame>=n || (k && e.frame<events[k-1].frame) || e.reserved ||
            e.a>127 || e.b>127 || (op!=8 && op!=9 && op!=11 && op!=12 && op!=14) ||
            (op==12 && e.b)) return SYN_MIDI;
        if (op==11 && e.a!=0 && e.a!=32 && e.a!=7 && e.a!=10 && e.a!=11 &&
            e.a!=64 && e.a!=66 && e.a!=72 && e.a!=74 && e.a!=120 && e.a!=123) return SYN_MIDI;
        if (op==12 || (op==11 && (e.a==0 || e.a==32)))
            if (select_patch(s,&preview[e.status&15],e)) return SYN_UNMAPPED;
    }
    unsigned k=0;
    for (unsigned j=0;j<n;j++) {
        while (k<count && events[k].frame==j) dispatch(s,events[k++]);
        for (unsigned c=0;c<16;c++) {
            advance(&s->parts[c].brightness);
            advance(&s->parts[c].release);
            advance(&s->parts[c].bend);
        }
        for (unsigned i=0;i<s->limit;i++) if (s->v[i].active) {
            const part *p=&s->parts[s->v[i].channel];
            float x=sample(s,i)*(p->volume*p->expression)*(0.16f/(127*127));
            l[j]+=x*(127-p->pan)/127.f;
            r[j]+=x*p->pan/127.f;
        }
    }
    return SYN_OK;
}
