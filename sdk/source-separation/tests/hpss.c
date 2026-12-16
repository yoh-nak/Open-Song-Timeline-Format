// SPDX-License-Identifier: MIT
#include "ostf_hpss.h"
#include <math.h>
#include <stdio.h>
#include <string.h>
#define CHECK(x) do { if (!(x)) { fprintf(stderr, "failed line %d: %s\n", __LINE__, #x); return 1; } } while (0)
enum { N = 48013 };
static float mix[N*2], copy[N*2], h[N*2], p[N*2];
int main(void) {
    h[0] = 42; p[0] = 17;
    CHECK(ostf_hpss_v1(NULL, 1, 1, 48000, h, p) == OSTF_HPSS_INVALID);
    CHECK(ostf_hpss_v1(mix, 0, 1, 48000, h, p) == OSTF_HPSS_INVALID);
    CHECK(ostf_hpss_v1(mix, 2, 3, 48000, h, p) == OSTF_HPSS_INVALID);
    CHECK(ostf_hpss_v1(mix, 2, 2, 0, h, p) == OSTF_HPSS_INVALID);
    CHECK(ostf_hpss_v1(mix, (size_t)-1, 2, 48000, h, p) == OSTF_HPSS_INVALID);
    CHECK(ostf_hpss_v1(mix, 2, 1, 48000, h, h+1) == OSTF_HPSS_INVALID);
    CHECK(ostf_hpss_v1(mix, 2, 1, 48000, mix, p) == OSTF_HPSS_INVALID);
    mix[1] = NAN;
    CHECK(ostf_hpss_v1(mix, 2, 1, 48000, h, p) == OSTF_HPSS_INVALID);
    CHECK(h[0] == 42 && p[0] == 17);
    mix[1] = 0;
    CHECK(!ostf_hpss_v1(mix, 255, 1, 44100, h, p));
    for (int i=0; i<255; ++i) CHECK(h[i] == 0 && p[i] == 0);
    mix[0] = 1;
    CHECK(!ostf_hpss_v1(mix, 1, 1, 44100, h, p));
    CHECK(fabs(h[0]+p[0]-1) < 1e-6);
    for (int i=0; i<N; ++i) {
        mix[2*i] = (float)(0.2*sin(6.283185307179586*440*i/48000) + (i%6000 == 3000 ? 0.7 : 0));
        mix[2*i+1] = -mix[2*i];
    }
    memcpy(copy, mix, sizeof mix);
    CHECK(!ostf_hpss_v1(mix, N, 2, 48000, h, p));
    CHECK(!memcmp(copy, mix, sizeof mix));
    double error = 0, tone_error = 0, impulse = 0;
    for (int i=0; i<N; ++i) {
        CHECK(isfinite(h[2*i]) && isfinite(p[2*i]));
        CHECK(h[2*i] == -h[2*i+1] && p[2*i] == -p[2*i+1]);
        error = fmax(error, fabs((double)h[2*i]+p[2*i]-mix[2*i]));
        if (i%6000 == 3000) impulse += p[2*i];
        else if (i>1024 && i<N-1024) tone_error += (double)p[2*i]*p[2*i];
    }
    printf("peak_error=%.9g mean_click=%.6f off_click_rms=%.8f\n",
           error, impulse/8, sqrt(tone_error/(N-2049-8)));
    CHECK(error < 1e-6 && impulse/8 > 0.60 && sqrt(tone_error/(N-2049-8)) < 0.01);
    return 0;
}
