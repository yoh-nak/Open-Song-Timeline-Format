/* SPDX-License-Identifier: MIT */
/* Installed C ABI only. Fixture bytes and PCM hashes are from the published
   641dae018 Windows C++ consumer, before the C reverb entry points existed. */
#include <portable_dsp/c_api.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define CHECK(x) do { if (!(x)) { fprintf(stderr, "%d: %s\n", __LINE__, #x); exit(1); } } while (0)
#define NEAR(x,y) CHECK(fabs((x)-(y)) < 1e-6)
enum { first=97, count=9601, frames=9735, hit=4800, gap=1200, extra=78030, size=2*(count+extra) };
static float mono[frames], key[frames], pair[2*frames], detector[2*frames], out[size], saved[size];

static size_t load(const char* path, void* dst, size_t max) {
    FILE* f = fopen(path, "rb");
    CHECK(f);
    size_t n = fread(dst, 1, max, f);
    CHECK(fgetc(f) == EOF && !ferror(f) && !fclose(f));
    return n;
}
static void store(const char* path, const void* data, size_t n) {
    FILE* f = fopen(path, "wb");
    CHECK(f && fwrite(data, 1, n, f) == n && !fclose(f));
}

int main(int argc, char** argv) {
    CHECK(argc == 3 && portable_dsp_c_abi_version() == 1);
    size_t i = 0;
    const char* id;
    while ((id = portable_dsp_c_capability_id(i++)) && strcmp(id,"offline-reverb-v1")) {}
    CHECK(id);
    const char* name = argv[1];
    int reload = !strcmp(argv[2],"reload");
    CHECK(reload || !strcmp(argv[2],"save"));
    int rev = !strncmp(name,"reverse",7);
    unsigned space = strstr(name,"plate") ? PORTABLE_DSP_C_PLATE :
                     strstr(name,"room") ? PORTABLE_DSP_C_ROOM : PORTABLE_DSP_C_HALL;
    char path[96], pcm[96], text[129];
    CHECK(strlen(name) < 64);
    snprintf(path,sizeof path,"%s.%s",name,reload ? "saved" : "plan");
    snprintf(pcm,sizeof pcm,"%s.f32",name);
    size_t n = load(path,text,sizeof text-1);
    text[n] = 0;
    portable_dsp_c_reverb_info info;
    CHECK(!portable_dsp_c_reverb_inspect(text,n,&info));
    CHECK(info.space == space && info.reverse == rev && info.first_frame == first && info.frame_count == count);
    CHECK(!info.keep_length && info.duck_wet && info.decay_cs == 150 && info.pre_ms == 25 && info.mix_permille == 437);
    CHECK(info.output_frames == size/2 && info.latency_frames == 0);
    CHECK(info.tail_frames == (rev ? 0 : extra) && info.dry_offset_frames == (rev ? extra : 0));
    CHECK(portable_dsp_c_reverb_inspect(text,n+1,&info) && info.frame_count == count);
    size_t dry = info.dry_offset_frames+hit, echo = rev ? hit-gap : hit+gap;
    size_t wet = 2*(info.dry_offset_frames+echo);
    mono[first+hit] = .5f;
    key[first+echo] = .5f;
    portable_dsp_c_reverb_input src = {mono,frames,1,48000}, side = {key,frames,1,48000};
    out[0] = 123;
    CHECK(portable_dsp_c_reverb_render(text,n,&src,NULL,out,size));
    CHECK(portable_dsp_c_reverb_render(text,n,&src,&side,out,size-1));
    side.rate_hz = 44100;
    CHECK(portable_dsp_c_reverb_render(text,n,&src,&side,out,size));
    side.rate_hz = 48000;
    --side.sample_count;
    CHECK(portable_dsp_c_reverb_render(text,n,&src,&side,out,size));
    ++side.sample_count;
    CHECK(out[0] == 123);
    CHECK(!portable_dsp_c_reverb_render(text,n,&src,&side,out,size));
    NEAR(out[2*dry],.5*.563);
    NEAR(out[2*dry+1],.5*.563);
    const double peak = .5*.437*(space == PORTABLE_DSP_C_PLATE ? .45*pow(.65,6) : .32);
    NEAR(out[wet],peak*pow(10.,(-24-20*log10(.5))*.75/20));
    double tail = 0;
    for (i=0; i<4800; ++i) {
        double x = out[2*(rev ? i : size/2-1-i)];
        tail += x*x;
    }
    CHECK(tail > 0 && tail < 4800*peak*peak);
    if (reload) {
        CHECK(load(pcm,saved,sizeof saved) == sizeof saved && !memcmp(out,saved,sizeof saved));
    } else {
        snprintf(path,sizeof path,"%s.saved",name);
        store(path,text,n);
        store(pcm,out,sizeof out);
    }
    pair[2*(first+hit)] = .5f;
    pair[2*(first+hit)+1] = -.25f;
    src.samples = pair; src.channels = 2; src.sample_count = 2*frames;
    side.samples = detector; side.channels = 2; side.sample_count = 2*frames;
    CHECK(!portable_dsp_c_reverb_render(text,n,&src,&side,saved,size));
    detector[2*(first+echo)+1] = -1;
    CHECK(!portable_dsp_c_reverb_render(text,n,&src,&side,out,size));
    NEAR(out[2*dry],.5*.563);
    NEAR(out[2*dry+1],-.25*.563);
    CHECK(fabs(saved[wet]) > .001);
    for (i=0; i<size; ++i) {
        const double factor = (i == wet || i == wet+1) ? pow(10.,-18./20) : 1.;
        NEAR(out[i],saved[i]*factor);
    }
    /* With no key and keep_length, only the dry-aligned selection remains. */
    char cropped[128];
    const char* space_name = space == PORTABLE_DSP_C_PLATE ? "plate" :
                             space == PORTABLE_DSP_C_ROOM ? "room" : "hall";
    int length = snprintf(cropped,sizeof cropped,"portable-dsp.offline-%s/1 97 9601 %d 1 0 20 0 0",space_name,rev);
    portable_dsp_c_reverb_info short_info;
    CHECK(!portable_dsp_c_reverb_inspect(cropped,length,&short_info));
    CHECK(short_info.keep_length && !short_info.duck_wet && short_info.decay_cs == 20 &&
          !short_info.pre_ms && !short_info.mix_permille && !short_info.dry_offset_frames &&
          !short_info.tail_frames && short_info.output_frames == count);
    CHECK(portable_dsp_c_reverb_render(cropped,length,&src,&side,out,2*count));
    CHECK(!portable_dsp_c_reverb_render(cropped,length,&src,NULL,out,2*count));
    CHECK(!memcmp(out,pair+2*first,2*count*sizeof(float)));
    printf("%s dry=%zu latency=0 tail=%zu farRMS=%g\n",name,dry,info.tail_frames,sqrt(tail/4800));
    return 0;
}
