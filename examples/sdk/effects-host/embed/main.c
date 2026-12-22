// SPDX-License-Identifier: MIT
#include <ping_insert.h>
#include <math.h>
#include <stdio.h>

#define CHECK(expr) do { if (!(expr)) { fprintf(stderr, "failure at %d\n", __LINE__); return 1; } } while (0)

int main(void) {
    ping_insert *fx = NULL;
    CHECK(!ping_create(48000, 17, &fx));
    float audio[128];
    for (size_t i=0; i<128; ++i) audio[i]=1.f;
    CHECK(!ping_set_bypass(fx, 1));
    CHECK(!ping_process_packet(fx, audio, 19, 38, NULL, 0));
    CHECK(audio[36] == 1.f - .5f*45/64);
    CHECK(!ping_set_bypass(fx, 0));
    CHECK(!ping_process_packet(fx, audio+38, 19, 38, NULL, 0));
    CHECK(audio[38] == 1.f - .5f*46/64 && audio[75] == .5f);
    CHECK(!ping_set_bypass(fx, 1));
    portable_dsp_c_gain_event wet = {23, .75f, 128};
    CHECK(!ping_process_packet(fx, audio, 64, 128, &wet, 1));
    CHECK(audio[126] == 1.f);
    ping_settings saved;
    CHECK(!ping_get_settings(fx, &saved));
    CHECK(saved.wet == .75f && saved.bypass == 1);
    ping_destroy(fx);

    // A fresh instance receives only the parameter targets, never pointers.
    CHECK(!ping_create(48000, 64, &fx));
    CHECK(!ping_restore_stopped(fx, saved));
    CHECK(ping_restore_stopped(fx, (ping_settings){NAN,0}) == PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(ping_set_bypass(fx, 2) == PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!ping_get_settings(fx, &saved) && saved.wet == .75f && saved.bypass == 1);
    float impulse[2]={1.f,0.f};
    CHECK(!ping_process(fx, impulse, 1, 2, NULL, 0) && impulse[0] == 1.f);
    CHECK(!ping_set_bypass(fx, 0));
    static float silence[12000];
    CHECK(!ping_process_packet(fx, silence, 6000, 12000, NULL, 0));
    CHECK(silence[11998] == 0.f && silence[11999] == .75f);
    CHECK(!ping_reset(fx));
    CHECK(!ping_get_settings(fx, &saved) && saved.wet == .5f && !saved.bypass);
    ping_destroy(fx);
    return 0;
}
