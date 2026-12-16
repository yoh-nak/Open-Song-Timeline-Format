/* SPDX-License-Identifier: MIT */
#include <portable_dsp/c_api.h>

#include <math.h>
#include <stdio.h>

static int refuses(const portable_dsp_c_compressor_settings* settings, double rate, size_t frames,
                   size_t channels, size_t detector_channels, size_t events, uint32_t field) {
    portable_dsp_c_compressor_preflight_result report = {UINT32_MAX, SIZE_MAX};
    return portable_dsp_c_compressor_preflight(rate, frames, channels, detector_channels, events,
                                              SIZE_MAX, settings, &report) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
           report.field == field && report.required_scratch_bytes == 0;
}

int main(void) {
    const portable_dsp_c_compressor_settings settings = {-18, 4, 0, 0, 2400, 0};
    portable_dsp_c_compressor_preflight_result report;
    const size_t program_bytes = 16 * 2 * sizeof(float);
    if (portable_dsp_c_compressor_preflight(48000, 16, 2, 1, 0, program_bytes, &settings, &report) !=
            PORTABLE_DSP_C_OK ||
        report.field != PORTABLE_DSP_C_COMPRESSOR_FIELD_NONE || report.required_scratch_bytes != program_bytes)
        return 1;

    if (portable_dsp_c_compressor_preflight(48000, 16, 2, 2, 2, program_bytes, &settings, &report) !=
            PORTABLE_DSP_C_RESOURCE_LIMIT || report.field != PORTABLE_DSP_C_COMPRESSOR_FIELD_SCRATCH_LIMIT ||
        report.required_scratch_bytes <= program_bytes)
        return 2;
    const size_t budget = report.required_scratch_bytes;
    if (portable_dsp_c_compressor_preflight(48000, 16, 2, 2, 2, budget, &settings, &report) != PORTABLE_DSP_C_OK ||
        report.required_scratch_bytes != budget ||
        portable_dsp_c_compressor_preflight(48000, 16, 2, 0, 0, program_bytes, &settings, &report) != PORTABLE_DSP_C_OK)
        return 3;

    portable_dsp_c_compressor_settings bad = settings;
    bad.ratio = 0;
    if (!refuses(&settings, NAN, 16, 2, 1, 0, PORTABLE_DSP_C_COMPRESSOR_FIELD_SAMPLE_RATE) ||
        !refuses(&settings, 48000, 16, 0, 1, 0, PORTABLE_DSP_C_COMPRESSOR_FIELD_CHANNELS) ||
        !refuses(&settings, 48000, 0, 2, 1, 0, PORTABLE_DSP_C_COMPRESSOR_FIELD_BLOCK_FRAMES) ||
        !refuses(&settings, 48000, SIZE_MAX, 2, 1, 0, PORTABLE_DSP_C_COMPRESSOR_FIELD_BLOCK_FRAMES) ||
        !refuses(&bad, 48000, 16, 2, 1, 0, PORTABLE_DSP_C_COMPRESSOR_FIELD_SETTINGS) ||
        !refuses(NULL, 48000, 16, 2, 1, 0, PORTABLE_DSP_C_COMPRESSOR_FIELD_SETTINGS) ||
        !refuses(&settings, 48000, 16, 2, 3, 0, PORTABLE_DSP_C_COMPRESSOR_FIELD_DETECTOR_CHANNELS) ||
        !refuses(&settings, 48000, 16, 2, 1, 17, PORTABLE_DSP_C_COMPRESSOR_FIELD_MAX_EVENTS) ||
        !refuses(&settings, 48000, 16, 2, 0, 1, PORTABLE_DSP_C_COMPRESSOR_FIELD_MAX_EVENTS))
        return 4;

    if (portable_dsp_c_compressor_preflight(48000, 16, 2, 1, 2, budget, &settings, &report) != PORTABLE_DSP_C_OK)
        return 5;
    portable_dsp_c_compressor* compressor = NULL;
    if (portable_dsp_c_compressor_create_with_curve(48000, 16, 2, 2, &settings, &compressor) != PORTABLE_DSP_C_OK)
        return 5;
    const float left[1] = {0.5f}, right[1] = {-0.25f}, detector[1] = {1.0f};
    float left_out[1] = {9}, right_out[1] = {9};
    const float* inputs[2] = {left, right};
    const float* key[1] = {detector};
    float* outputs[2] = {left_out, right_out};
    const portable_dsp_c_compressor_curve_event curve = {0, -12, 2};
    const int32_t processed = portable_dsp_c_compressor_process_sidechain_curve_planar(
        compressor, inputs, outputs, 1, 2, key, 1, &curve, 1);
    portable_dsp_c_compressor_destroy(compressor);
    if (processed != PORTABLE_DSP_C_OK || !(left_out[0] > 0 && left_out[0] < left[0]) ||
        right_out[0] != -0.5f * left_out[0])
        return 6;
    printf("Dry stereo: %zu scratch bytes; stereo sidechain with two events: %zu bytes.\n", program_bytes, budget);
    return 0;
}
