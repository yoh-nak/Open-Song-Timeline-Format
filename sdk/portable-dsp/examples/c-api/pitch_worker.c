/* SPDX-License-Identifier: MIT */
/* Private example protocol shared with pitch_pcm.cpp. */
#include <portable_dsp/c_api.h>
#include <ctype.h>
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif

static portable_dsp_c_pitch_cent curve[256];
static portable_dsp_c_pitch_span spans[40];
static portable_dsp_c_pitch_hz contour[96000];
static int16_t pcm[96000];

static double number(double low, double high) {
    char token[64], *end;
    size_t n = 0;
    int ch;
    do { ch = getchar(); } while (isspace(ch));
    while (ch != EOF && !isspace(ch)) {
        if (!ch || n == sizeof(token) - 1) exit(2);
        token[n++] = (char)ch;
        ch = getchar();
    }
    token[n] = 0;
    errno = 0;
    double x = strtod(token, &end);
    if (!n || *end || errno || !(x >= low && x <= high)) exit(2);
    return x;
}

static int64_t integer(int64_t low, int64_t high) {
    double x = number((double)low, (double)high);
    if ((int64_t)x != x) exit(2);
    return (int64_t)x;
}

int main(void) {
    if (portable_dsp_c_abi_version() != PORTABLE_DSP_C_ABI_VERSION) return 1;
    for (size_t i = 0;; ++i) {
        const char* id = portable_dsp_c_capability_id(i);
        if (!id) return 1;
        if (!strcmp(id, "offline-pitch-v1")) break;
    }
    integer(1, 1);
    portable_dsp_c_pitch_plan plan = {0};
    plan.rate_hz = (uint32_t)integer(16000, 48000);
    plan.first_frame = (uint32_t)integer(0, UINT32_MAX);
    size_t frames = (size_t)integer(1, 96000);
    plan.curve = curve;
    plan.curve_count = (size_t)integer(2, 256);
    plan.voiced = spans;
    plan.voiced_count = (size_t)integer(1, 40);
    for (size_t i = 0; i < plan.curve_count; ++i) {
        curve[i].frame = (uint32_t)integer(0, UINT32_MAX);
        curve[i].cents = (int32_t)integer(-600, 600);
    }
    size_t used = 0;
    for (size_t i = 0; i < plan.voiced_count; ++i) {
        spans[i].first_frame = (uint32_t)integer(0, UINT32_MAX);
        spans[i].end_frame = (uint32_t)integer(0, UINT32_MAX);
        size_t count = (size_t)integer(1, frames - used);
        spans[i].contour = contour + used;
        spans[i].contour_count = count;
        for (size_t j = 0; j < count; ++j, ++used) {
            contour[used].frame = (uint32_t)integer(0, UINT32_MAX);
            contour[used].hz = number(80, 1000);
        }
    }
    for (size_t i = 0; i < frames; ++i) pcm[i] = (int16_t)integer(INT16_MIN, INT16_MAX);
    int ch;
    do { ch = getchar(); } while (isspace(ch));
    if (ch != EOF || ferror(stdin) ||
        portable_dsp_c_pitch_render(&plan, pcm, frames, pcm, frames) != PORTABLE_DSP_C_OK) return 2;
#ifdef _WIN32
    if (_setmode(_fileno(stdout), _O_BINARY) == -1) return 3;
#endif
    for (size_t i = 0; i < frames; ++i) {
        putchar((uint16_t)pcm[i] & 255);
        putchar((uint16_t)pcm[i] >> 8);
    }
    return fflush(stdout) || ferror(stdout) ? 3 : 0;
}
