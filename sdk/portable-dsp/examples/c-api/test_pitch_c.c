/* SPDX-License-Identifier: MIT */
#include <portable_dsp/c_api.h>
#include <math.h>
#include <string.h>

#define CHECK(expr) do { if (!(expr)) return __LINE__; } while (0)
int main(void) {
    int16_t src[2400], out[2401], saved[2401];
    portable_dsp_c_pitch_cent curve[] = {{123, 0}, {2523, 0}};
    portable_dsp_c_pitch_hz hz[] = {{123, 220}, {1523, 220}};
    portable_dsp_c_pitch_span spans[] = {{123, 1123, hz, 1}, {1523, 2523, hz+1, 1}};
    portable_dsp_c_pitch_plan p = {16000, 123, curve, 2, spans, 2};
    for (int i = 0; i < 2400; ++i) src[i] = (int16_t)(i % 73 * 100);
    memcpy(out, src, sizeof src);
    out[2400] = 1234;
    CHECK(!portable_dsp_c_pitch_render(&p, out, 2400, out, 2400));
    CHECK(!memcmp(out, src, sizeof src));
    curve[0].cents = curve[1].cents = 200;
    CHECK(!portable_dsp_c_pitch_render(&p, src, 2400, out, 2401));
    CHECK(memcmp(out, src, sizeof src) && out[2400] == 1234);
    CHECK(out[0] == src[0] && out[2399] == src[2399]);
    CHECK(!memcmp(out+999, src+999, 402 * sizeof *src));
    memcpy(saved, out, sizeof out);
#define REJECT(code) CHECK(portable_dsp_c_pitch_render(&p, src, 2400, out, 2400) == code)
    CHECK(portable_dsp_c_pitch_render(&p, src, 2400, out, 2399) == PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(portable_dsp_c_pitch_render(NULL, src, 2400, out, 2400) == PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(portable_dsp_c_pitch_render(&p, src, SIZE_MAX, out, SIZE_MAX) == PORTABLE_DSP_C_RESOURCE_LIMIT);
    p.curve_count = SIZE_MAX;
    REJECT(PORTABLE_DSP_C_RESOURCE_LIMIT);
    p.curve_count = 2;
    spans[1].contour_count = 2400;
    REJECT(PORTABLE_DSP_C_RESOURCE_LIMIT);
    spans[1].contour_count = 1;
    hz[1].hz = NAN;
    REJECT(PORTABLE_DSP_C_INVALID_ARGUMENT);
    hz[1].hz = 220;
    spans[1].first_frame = 1122;
    REJECT(PORTABLE_DSP_C_INVALID_ARGUMENT);
    spans[1].first_frame = 1523;
    spans[1].contour = NULL;
    REJECT(PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!memcmp(saved, out, sizeof out));
    return 0;
}
