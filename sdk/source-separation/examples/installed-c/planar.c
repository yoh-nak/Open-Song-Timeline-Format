// SPDX-License-Identifier: MIT
// Standalone host. Only the module links to the installed separation library.
#include <ostf_separation.h>
#include <math.h>
#include <stdio.h>
#include <string.h>
#ifdef _WIN32
#include <windows.h>
#else
#include <dlfcn.h>
#endif

#define CHECK(x) do { if (!(x)) { fprintf(stderr, "line %d: %s\n", __LINE__, #x); return 1; } } while (0)
typedef int (*Render)(const char *, const ostf_pitch_span_v1 *, size_t, uint64_t, size_t,
                      unsigned, unsigned, const ostf_separation_planes_v1 *, void *,
                      ostf_separation_progress_v1, ostf_separation_result_v1 *);
enum { N = 24017, RATE = 48000, BLOCK = 4093 };
static float input[2][N], output[2][2][N+1];
static const uint64_t origin = (UINT64_C(1) << 53) + 13;
typedef struct { uint64_t stop, next; int invalid; } Progress;

static int progress(void *user, uint64_t staged, uint64_t total) {
    Progress *p = user;
    if (total != N || staged != p->next || output[0][0][0] != 7) p->invalid = 1;
    p->next = staged + BLOCK > total ? total : staged + BLOCK;
    return staged >= p->stop;
}

static int unchanged(void) {
    for (int r = 0; r < 2; ++r)
        for (int c = 0; c < 2; ++c)
            for (int i = 0; i <= N; ++i)
                if (output[r][c][i] != 7) return 0;
    return 1;
}

static int verify(Render render, unsigned channels, int pitch) {
    const char *cap = pitch ? OSTF_SEPARATION_PITCH : OSTF_SEPARATION_COMPONENTS;
    const ostf_pitch_span_v1 note = {101, N-209, 220};
    const ostf_pitch_span_v1 *guide = pitch ? &note : NULL;
    ostf_separation_planes_v1 planes = {
        {input[0], input[1]}, {{output[0][0], output[0][1]}, {output[1][0], output[1][1]}}, N
    };
    ostf_separation_result_v1 result;
    for (int i = 0; i < N; ++i) {
        input[0][i] = (float)(0.4 * sin(6.283185307179586 * 220 * i / RATE));
        input[1][i] = i == BLOCK + 1 ? -0.8f : 0.0f;
    }
    for (int r = 0; r < 2; ++r)
        for (int c = 0; c < 2; ++c)
            for (int i = 0; i <= N; ++i) output[r][c][i] = 7;
    const uint64_t stops[] = {0, BLOCK, N};
    for (int k = 0; k < 3; ++k) {
        Progress p = {stops[k], 0, 0};
        CHECK(render(cap, guide, pitch, origin, N, channels, RATE, &planes, &p, progress,
                     &result) == OSTF_HPSS_CANCELLED);
        CHECK(!p.invalid && result.status == OSTF_HPSS_CANCELLED &&
              result.accepted_frames == stops[k] && unchanged());
    }
    input[0][N-1] = NAN;
    CHECK(render(cap, guide, pitch, origin, N, channels, RATE, &planes, NULL, NULL,
                 &result) == OSTF_HPSS_INVALID);
    CHECK(result.accepted_frames > 0 && unchanged());
    input[0][N-1] = 0;
    planes.output_capacity_frames = N - 1;
    CHECK(render(cap, guide, pitch, origin, N, channels, RATE, &planes, NULL, NULL,
                 &result) == OSTF_HPSS_INVALID && unchanged());
    planes.output_capacity_frames = N;
    planes.outputs[1][0] = output[0][0] + 1;
    CHECK(render(cap, guide, pitch, origin, N, channels, RATE, &planes, NULL, NULL,
                 &result) == OSTF_HPSS_INVALID && unchanged());
    planes.outputs[1][0] = output[1][0];
    CHECK(render(cap, pitch ? NULL : &note, !pitch, origin, N, channels, RATE, &planes,
                 NULL, NULL, &result) == OSTF_HPSS_INVALID && unchanged());
    CHECK(render(OSTF_SEPARATION_STEMS, NULL, 0, origin, N, channels, RATE, &planes,
                 NULL, NULL, &result) == OSTF_SEPARATION_UNSUPPORTED && unchanged());
    Progress p = {UINT64_MAX, 0, 0};
    CHECK(!render(cap, guide, pitch, origin, N, channels, RATE, &planes, &p, progress, &result));
    CHECK(!p.invalid && p.next == N && result.status == 0 && result.accepted_frames == N &&
          result.input_start == origin && result.input_frames == N && result.channels == channels &&
          result.sample_rate_hz == RATE && result.info && result.info->output_count == 2);
    CHECK(!strcmp(result.info->roles[0], pitch ? "pitched-target" : "harmonic"));
    CHECK(!strcmp(result.info->roles[1], pitch ? "residual" : "percussive"));
    for (unsigned c = 0; c < channels; ++c) {
        for (int i = 0; i < N; ++i) {
            CHECK(fabs(output[0][c][i] + output[1][c][i] - input[c][i]) < 1e-6);
            if (pitch && (i < 101 || i >= N - 108)) CHECK(output[0][c][i] == 0);
        }
        CHECK(output[0][c][N] == 7 && output[1][c][N] == 7);
    }
    CHECK(fabs(output[0][0][12050]) > 0.2);
    if (channels == 2) CHECK(output[1][1][BLOCK + 1] < -0.5);
    printf("%s %u channels, %u frames, cancel/rollback and alignment OK\n",
           result.info->method, channels, N);
    return 0;
}

int main(int argc, char **argv) {
    CHECK(argc == 2);
#ifdef _WIN32
    HMODULE module = LoadLibraryA(argv[1]);
    CHECK(module);
    Render render = (Render)GetProcAddress(module, "render_clip");
#else
    void *module = dlopen(argv[1], RTLD_NOW | RTLD_LOCAL);
    CHECK(module);
    Render render = (Render)dlsym(module, "render_clip");
#endif
    CHECK(render);
    for (unsigned channels = 1; channels <= 2; ++channels)
        for (int pitch = 0; pitch <= 1; ++pitch) CHECK(!verify(render, channels, pitch));
#ifdef _WIN32
    CHECK(FreeLibrary(module));
#else
    CHECK(!dlclose(module));
#endif
    return 0;
}
