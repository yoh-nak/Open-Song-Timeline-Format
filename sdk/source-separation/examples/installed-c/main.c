// SPDX-License-Identifier: MIT
// Independent C consumer. Only the reference oracle needs whole-clip buffers.
#include <ostf_hpss.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define CHECK(x) do { if (!(x)) { fprintf(stderr, "line %d: %s\n", __LINE__, #x); return 1; } } while (0)
enum { RATE = 16000, BLOCK = 65521, FRAMES = 180 * RATE + 37 };
typedef struct {
    float *input, *h, *p;
    uint64_t next;
    unsigned reads, writes;
    int cancel_now, cancel_after_read, stop_after_write, short_read, fail_write;
} Host;

static size_t read_pcm(void *user, uint64_t start, size_t frames, float *dst) {
    Host *host = user;
    if (start > FRAMES || frames > FRAMES - start || frames > BLOCK + 4352) return 0;
    ++host->reads;
    memcpy(dst, host->input + 2 * start, 2 * frames * sizeof(float));
    if (host->cancel_after_read) host->cancel_now = 1;
    return frames - host->short_read;
}

static int write_pcm(void *user, uint64_t start, size_t frames, const float *h, const float *p) {
    Host *host = user;
    if (host->fail_write || start != host->next || start >= FRAMES || !frames ||
        frames > BLOCK || frames > FRAMES - start) return 1;
    if (memcmp(h, host->h + start*2, frames*2*sizeof(float)) ||
        memcmp(p, host->p + start*2, frames*2*sizeof(float))) return 1;
    host->next += frames;
    ++host->writes;
    if (host->stop_after_write) host->cancel_now = 1;
    return 0;
}

static int cancelled(void *user) { return ((Host *)user)->cancel_now; }

static int run(Host *host, size_t block, uint64_t *written) {
    return ostf_hpss_blocks_v1(FRAMES, 2, RATE, block, host, read_pcm, write_pcm, cancelled, written);
}

int main(void) {
    const char *method = ostf_separation_method_v1(0);
    CHECK(method && !strcmp(method, "hpss") && !ostf_separation_method_v1(1));
    CHECK(!strcmp(ostf_separation_role_v1(method, 0), "harmonic"));
    CHECK(!strcmp(ostf_separation_role_v1(method, 1), "percussive"));
    CHECK(!ostf_separation_role_v1(method, 2) && !ostf_separation_role_v1("vocals", 0));
    CHECK(!ostf_separation_role_v1(NULL, 0));

    float *data = calloc(6 * FRAMES, sizeof(float));
    CHECK(data);
    Host host = {0};
    host.input = data;
    host.h = data + 2 * FRAMES;
    host.p = data + 4 * FRAMES;
    // Different pitches and independently timed attacks on either side of seams.
    for (int i = 0; i < FRAMES; ++i) {
        data[2*i] = (float)(0.14*sin(6.283185307179586*233*i/RATE) + (i % BLOCK == BLOCK-1 ? .6 : 0));
        data[2*i+1] = (float)(0.11*sin(6.283185307179586*397*i/RATE) - (i % BLOCK == 1 ? .7 : 0));
    }
    data[2*FRAMES-1] = .9f;
    uint64_t written = 99;
    CHECK(run(&host, 0, &written) == OSTF_HPSS_INVALID && !written);
    CHECK(run(&host, 65537, &written) == OSTF_HPSS_INVALID && !written);
    host.cancel_now = 1;
    CHECK(run(&host, BLOCK, &written) == OSTF_HPSS_CANCELLED && !host.reads && !written);
    host.cancel_now = 0;
    host.cancel_after_read = 1;
    CHECK(run(&host, BLOCK, &written) == OSTF_HPSS_CANCELLED && !host.writes && !written);
    host.cancel_after_read = host.cancel_now = 0;
    host.short_read = 1;
    CHECK(run(&host, BLOCK, &written) == OSTF_HPSS_IO_ERROR && !written);
    host.short_read = 0;
    host.fail_write = 1;
    CHECK(run(&host, 257, &written) == OSTF_HPSS_IO_ERROR && !written);
    host.fail_write = 0;
    CHECK(!ostf_hpss_v1(data, FRAMES, 2, RATE, host.h, host.p));
    double peak = 0;
    for (int i = 0; i < 2*FRAMES; ++i) {
        double err = fabs((double)host.h[i] + host.p[i] - data[i]);
        CHECK(err < 1e-6);
        if (err > peak) peak = err;
    }
    for (int i = BLOCK; i+1 < FRAMES; i += BLOCK) {
        CHECK(host.p[2*(i-1)] > .5 && host.p[2*(i+1)+1] < -.6);
        CHECK(fabs(host.p[2*(i-1)+1]) < .05 && fabs(host.p[2*(i+1)]) < .05);
    }
    CHECK(host.p[2*FRAMES-1] > .7);
    host.stop_after_write = 1;
    host.reads = 0;
    CHECK(run(&host, 4093, &written) == OSTF_HPSS_CANCELLED);
    CHECK(written == 4093 && host.next == written && host.reads == 1 && host.writes == 1);
    host.next = host.reads = host.writes = host.cancel_now = host.stop_after_write = 0;
    CHECK(!run(&host, BLOCK, &written));
    CHECK(written == FRAMES && host.next == FRAMES && host.writes == (FRAMES+BLOCK-1)/BLOCK);
    printf("hpss harmonic+percussive, %u stereo frames, %u blocks, bit-identical, peak error %.9g\n",
           (unsigned)written, host.writes, peak);
    free(data);
    return 0;
}
