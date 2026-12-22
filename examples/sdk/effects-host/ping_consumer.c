// SPDX-License-Identifier: MIT
#include "ping_insert.h"
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

#define CHECK(x) do { if (!(x)) { fprintf(stderr, "line %d: %s\n", __LINE__, #x); exit(1); } } while (0)

int main(void) {
    ping_insert *s = NULL;
    CHECK(ping_create(48000, 0, &s) == PORTABLE_DSP_C_INVALID_ARGUMENT && !s);
    CHECK(ping_create(48000, 32, &s) == PORTABLE_DSP_C_OK && s);
    portable_dsp_c_gain_event events[17];
    float block[64];
    for (size_t i = 0; i < 17; ++i)
        events[i] = (portable_dsp_c_gain_event){i, (float)(i % 2), 0};
    for (size_t j = 0; j < 64; ++j) block[j] = .5f;
    // Reject late errors before committing any slice or moving the ramp.
    CHECK(!ping_process_packet(s, NULL, 0, 0, NULL, 0));
    CHECK(ping_process_packet(s, block, 32, 63, events, 17) == PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(ping_process_packet(s, block, 65537, 131074, NULL, 0) == PORTABLE_DSP_C_INVALID_ARGUMENT);
    events[16].frame_offset = 15;
    CHECK(ping_process_packet(s, block, 32, 64, events, 17) == PORTABLE_DSP_C_INVALID_ARGUMENT);
    events[16].frame_offset = 16;
    block[63] = NAN;
    CHECK(ping_process_packet(s, block, 32, 64, events, 17) == PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(isnan(block[63]));
    block[63] = .5f;
    for (size_t i = 0; i < 64; ++i) CHECK(block[i] == .5f);
    CHECK(!ping_process_packet(s, block, 1, 2, NULL, 0));
    CHECK(block[0] == .25f && block[1] == .25f);
    CHECK(!ping_reset(s));
    block[0] = block[1] = .5f;
    CHECK(!ping_process_packet(s, block, 32, 64, events, 17));
    for (size_t i = 0; i < 32; ++i)
        CHECK(block[2*i] == (i < 16 && i % 2 ? 0.f : .5f) && block[2*i+1] == block[2*i]);
    CHECK(!ping_reset(s));
    for (size_t j = 0; j < 64; ++j) block[j] = .5f;
    CHECK(ping_process(s, block, 32, 64, events, 17) == PORTABLE_DSP_C_INVALID_ARGUMENT);
    block[63] = NAN;
    CHECK(ping_process(s, block, 32, 64, events, 16) == PORTABLE_DSP_C_INVALID_ARGUMENT);
    block[63] = .5f;
    CHECK(ping_process(s, block, 32, 64, events, 16) == PORTABLE_DSP_C_OK);
    for (size_t i = 0; i < 32; ++i)
        CHECK(block[2*i] == (i < 16 && !(i % 2) ? .5f : 0.f) && block[2*i+1] == block[2*i]);

    CHECK(!ping_reset(s));
    // Interrupt a ramp across a block boundary. An invalid offset must not advance it.
    portable_dsp_c_gain_event up = {0, 1, 8}, down = {0, 0, 4}, bad = {4, 1, 0};
    for (size_t j = 0; j < 64; ++j) block[j] = 1.f;
    CHECK(!ping_process(s, block, 4, 8, &up, 1) && block[6] == .25f);
    CHECK(ping_process(s, block+8, 4, 8, &bad, 1) == PORTABLE_DSP_C_INVALID_ARGUMENT);
    CHECK(!ping_process(s, block+8, 4, 8, &down, 1));
    CHECK(block[8] == .4375f && block[14] == 1.f);
    CHECK(!ping_reset(s));
    // A single-frame client must see no added latency on the direct path.
    for (size_t i = 0; i <= 12000; ++i) {
        float pair[2] = {i == 0 ? 1.f : 0.f, 0.f};
        CHECK(!ping_process(s, pair, 1, 2, NULL, 0));
        CHECK(pair[0] == (i == 0 ? .5f : i == 12000 ? .25f : 0.f));
        CHECK(pair[1] == (i == 6000 ? .5f : 0.f));
    }
    ping_destroy(s);
    return 0;
}
