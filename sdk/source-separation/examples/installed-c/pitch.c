// SPDX-License-Identifier: MIT
#include <ostf_separation.h>
#include <math.h>
#include <stdio.h>
#include <string.h>

#define CHECK(x) do { if (!(x)) { fprintf(stderr, "pitch line %d: %s\n", __LINE__, #x); return 1; } } while (0)
enum { N = 96017, RATE = 48000 };
static float mix[2*N], reference[2*N], target[2*N], rest[2*N];
static ostf_pitch_span_v1 guide[] = {{113, 44000, 220.25}, {52117, 43000, 329.63}};
static size_t next, reads;
static int compare, fail, stop;
static ostf_separation_result_v1 result;

static size_t read_pcm(void *u, uint64_t start, size_t n, float *dst) {
    (void)u;
    ++reads;
    if (start > N || n > N-start || (fail == 1 && next)) return 0;
    memcpy(dst, mix + start*2, 2*n*sizeof(float));
    if (fail == 3 && next) dst[0] = NAN;
    return n;
}

static int accept(void *u, uint64_t start, size_t n, const float *const *out, size_t roles) {
    (void)u;
    if (roles != 2 || start != next || n > N-next || (fail == 2 && next)) return 1;
    for (size_t role=0; role<2; ++role) {
        float *at = (role ? rest : target) + 2*start;
        if (compare && memcmp(at, out[role], 2*n*sizeof(float))) return 1;
        if (!compare) memcpy(at, out[role], 2*n*sizeof(float));
    }
    next += n;
    return 0;
}

static int cancel(void *u) { (void)u; return stop && next; }

static int run(size_t block) {
    next = reads = 0;
    return ostf_separation_run_pitch_v1(guide, 2, UINT64_C(9007199254740993), N, 2, RATE,
                                        block, NULL, read_pcm, accept, cancel, &result);
}

int check_pitch(void) {
    const ostf_separation_info_v1 *info = ostf_separation_query_v1(OSTF_SEPARATION_PITCH, 0);
    CHECK(info && !strcmp(info->method, "pitch-comb") && !info->model);
    CHECK(!strcmp(info->roles[0], "pitched-target") && !strcmp(info->roles[1], "residual"));
    CHECK(!ostf_separation_query_v1(OSTF_SEPARATION_STEMS, 0));
    CHECK(ostf_separation_run_v1(OSTF_SEPARATION_PITCH, "pitch-comb", 0, N, 2, RATE,
          4096, NULL, read_pcm, accept, NULL, &result) == OSTF_SEPARATION_UNSUPPORTED && !reads);
    const ostf_pitch_span_v1 valid = guide[1];
    guide[1].start_frame = 44000;
    CHECK(run(257) == OSTF_HPSS_INVALID && !reads);
    guide[1] = valid;
    guide[1].frequency_hz = NAN;
    CHECK(run(257) == OSTF_HPSS_INVALID && !reads);
    guide[1] = valid;
    guide[1].frames = 12;
    CHECK(run(257) == OSTF_HPSS_INVALID && !reads);
    guide[1] = valid;
    guide[1].frames = UINT64_MAX;
    CHECK(run(257) == OSTF_HPSS_INVALID && !reads);
    guide[1] = valid;
    for (int i=0; i<N; ++i) {
        double t = 6.283185307179586*i/RATE;
        double hz = i < 50000 ? guide[0].frequency_hz : guide[1].frequency_hz;
        reference[2*i] = (float)(.25*sin(t*hz));
        reference[2*i+1] = (float)(.19*cos(t*hz));
        mix[2*i] = reference[2*i] + (float)(.24*sin(t*277));
        mix[2*i+1] = reference[2*i+1] + (float)(.17*cos(t*451));
    }
    CHECK(!run(65536) && next == N && result.info == info);
    CHECK(result.input_start == UINT64_C(9007199254740993) && result.accepted_frames == N);
    compare = 1;
    CHECK(!run(257) && next == N);
    CHECK(!run(4093) && next == N);
    double peak = 0, error = 0, energy = 0;
    for (int i=0; i<2*N; ++i) {
        int f = i/2;
        if (f < 113 || (f >= 44113 && f < 52117) || f >= 95117)
            CHECK(target[i] == 0 && rest[i] == mix[i]);
        if ((f > 2000 && f < 42000) || (f > 54000 && f < 93000)) {
            double d = target[i] - reference[i];
            error += d*d;
            energy += (double)reference[i]*reference[i];
        }
        double e = fabs((double)target[i] + rest[i] - mix[i]);
        CHECK(e < 1e-6);
        if (e > peak) peak = e;
    }
    CHECK(error < .01 * energy);
    for (fail=1; fail<=3; ++fail) {
        CHECK(run(257) == (fail == 3 ? OSTF_HPSS_INVALID : OSTF_HPSS_IO_ERROR));
        CHECK(result.accepted_frames == 257 && next == 257);
    }
    fail = 0;
    stop = 1;
    CHECK(run(257) == OSTF_HPSS_CANCELLED && next == 257 && result.accepted_frames == 257);
    printf("pitch-comb: %d stereo frames, 3 partitions identical, peak %.9g, interior error %.3f dB\n",
           N, peak, 10*log10(error/energy));
    return 0;
}
