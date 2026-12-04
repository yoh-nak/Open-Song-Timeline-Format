/* SPDX-License-Identifier: MIT */
#include <portable_dsp/c_api.h>

#include <math.h>
#include <stdio.h>

static int check_delay(portable_dsp_c_delay* delay) {
    float first[] = {1.0f, -1.0f};
    float next[] = {2.0f, -2.0f, 3.0f, -3.0f, 4.0f, -4.0f};
    float oversized[] = {1, 2, 3, 4, 5, 6, 7, 8};
    float reset[] = {0.25f, -0.25f};
    const float expected[] = {0, 0, 1, -1, 2, -2};
    const float next_input[] = {2, -2, 3, -3, 4, -4};
    const size_t count = sizeof next / sizeof next[0];

    if (portable_dsp_c_delay_process(delay, first, 1, 2) != PORTABLE_DSP_C_OK ||
        first[0] != 0 || first[1] != 0 ||
        portable_dsp_c_delay_process(delay, NULL, 0, 0) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_delay_process(delay, next, 3, count - 1) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_delay_process(delay, oversized, 4, 8) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_delay_process(delay, next, SIZE_MAX, count) != PORTABLE_DSP_C_INVALID_ARGUMENT) {
        return 0;
    }
    for (size_t index = 0; index < 8; ++index) {
        if (oversized[index] != (float)(index + 1)) {
            return 0;
        }
    }
    for (size_t index = 0; index < count; ++index) {
        if (next[index] != next_input[index]) {
            return 0;
        }
    }
    if (portable_dsp_c_delay_process(delay, next, 3, count) != PORTABLE_DSP_C_OK) {
        return 0;
    }
    for (size_t index = 0; index < count; ++index) {
        if (next[index] != expected[index]) {
            return 0;
        }
    }
    return portable_dsp_c_delay_reset(delay) == PORTABLE_DSP_C_OK &&
           portable_dsp_c_delay_process(delay, reset, 1, 2) == PORTABLE_DSP_C_OK &&
           reset[0] == 0 && reset[1] == 0;
}

int main(void) {
    float stereo[] = {0.5f, -0.5f, 1.0f, -0.25f};
    const size_t count = sizeof stereo / sizeof stereo[0];
    if (portable_dsp_c_abi_version() != PORTABLE_DSP_C_ABI_VERSION) {
        fputs("Unexpected Portable DSP C ABI version.\n", stderr);
        return 1;
    }
    if (portable_dsp_c_process_gain(stereo, count, NAN) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        stereo[0] != 0.5f || stereo[1] != -0.5f || stereo[2] != 1.0f || stereo[3] != -0.25f ||
        portable_dsp_c_process_gain(NULL, 1, 0.5f) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_process_gain(NULL, 0, 0.5f) != PORTABLE_DSP_C_OK) {
        fputs("Unexpected gain argument handling.\n", stderr);
        return 1;
    }
    if (portable_dsp_c_process_gain(stereo, count, 0.5f) != PORTABLE_DSP_C_OK ||
        stereo[0] != 0.25f || stereo[1] != -0.25f || stereo[2] != 0.5f || stereo[3] != -0.125f) {
        fputs("Unexpected output samples.\n", stderr);
        return 1;
    }
    portable_dsp_c_delay* delay = NULL;
    if (portable_dsp_c_delay_create(48000, 3, 2, 2, NULL) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_delay_create(NAN, 3, 2, 2, &delay) != PORTABLE_DSP_C_INVALID_ARGUMENT || delay != NULL ||
        portable_dsp_c_delay_reset(NULL) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_delay_process(NULL, NULL, 0, 0) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_delay_create(48000, 3, 2, 2, &delay) != PORTABLE_DSP_C_OK) {
        fputs("Unexpected delay creation result.\n", stderr);
        portable_dsp_c_delay_destroy(delay);
        return 1;
    }
    const int delayed = check_delay(delay);
    portable_dsp_c_delay_destroy(delay);
    portable_dsp_c_delay_destroy(NULL);
    if (!delayed) {
        fputs("Unexpected delay output or argument handling.\n", stderr);
        return 1;
    }
    for (size_t index = 0; index < count; ++index) {
        printf("%g%c", stereo[index], index + 1 == count ? '\n' : ' ');
    }
    return 0;
}
