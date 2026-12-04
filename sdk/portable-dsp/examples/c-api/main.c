/* SPDX-License-Identifier: MIT */
#include <portable_dsp/c_api.h>

#include <math.h>
#include <stdio.h>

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
    for (size_t index = 0; index < count; ++index) {
        printf("%g%c", stereo[index], index + 1 == count ? '\n' : ' ');
    }
    return 0;
}
