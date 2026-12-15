/* SPDX-License-Identifier: MIT */
#include <portable_dsp/c_api.h>

#include "../common/prepared_chain_fixture.h"

#include <float.h>
#include <math.h>
#include <stdio.h>
#include <string.h>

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

static int check_delay_planar(portable_dsp_c_delay* delay) {
    float first[] = {1, -1, 2, -2};
    float left[] = {3, 4, 99};
    float right[] = {-3, -4, 99};
    float right_output[] = {99, 99, 99};
    float last[] = {5, -5};
    const float* inputs[] = {left, right};
    float* outputs[] = {left, right_output};
    float* cross_channel[] = {right, right_output};
    float* overlap[] = {right_output, right_output + 1};
    float* shifted[] = {left + 1, right_output};

    if (portable_dsp_c_delay_reset(delay) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_delay_process(delay, first, 2, 4) != PORTABLE_DSP_C_OK ||
        first[0] != 0 || first[1] != 0 || first[2] != 0 || first[3] != 0 ||
        portable_dsp_c_delay_process_planar(NULL, NULL, NULL, 0, 2) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_delay_process_planar(delay, NULL, NULL, 0, 2) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_delay_process_planar(delay, inputs, outputs, 2, 1) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_delay_process_planar(delay, inputs, cross_channel, 2, 2) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_delay_process_planar(delay, inputs, overlap, 2, 2) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_delay_process_planar(delay, inputs, shifted, 2, 2) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        left[0] != 3 || left[1] != 4 || left[2] != 99 ||
        right[0] != -3 || right[1] != -4 || right[2] != 99 ||
        right_output[0] != 99 || right_output[1] != 99 || right_output[2] != 99) {
        return 0;
    }
    return portable_dsp_c_delay_process_planar(delay, inputs, outputs, 2, 2) == PORTABLE_DSP_C_OK &&
           left[0] == 1 && left[1] == 2 && left[2] == 99 &&
           right_output[0] == -1 && right_output[1] == -2 && right_output[2] == 99 &&
           right[0] == -3 && right[1] == -4 && right[2] == 99 &&
           portable_dsp_c_delay_process(delay, last, 1, 2) == PORTABLE_DSP_C_OK &&
           last[0] == 3 && last[1] == -3;
}

static int near(float sample, float expected) {
    const float tolerance = 0.0000002f;
    return sample >= expected - tolerance && sample <= expected + tolerance;
}

static int check_low_pass(void) {
    portable_dsp_c_low_pass* filter = NULL;
    if (portable_dsp_c_low_pass_create(48000, 2, 2, 24000, &filter) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        filter != NULL || portable_dsp_c_low_pass_create(48000, 2, 2, 12000, &filter) != PORTABLE_DSP_C_OK) {
        portable_dsp_c_low_pass_destroy(filter);
        return 0;
    }
    float first[] = {1, 0};
    float next[] = {0, 0, 0, 0};
    float quiet[] = {0, 0};
    float retuned_input[] = {1, 0};
    float retuned_tail[] = {0, 0};
    const int valid = portable_dsp_c_low_pass_process(filter, first, 1, 2) == PORTABLE_DSP_C_OK &&
                      portable_dsp_c_low_pass_process(filter, next, 2, 3) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
                      next[0] == 0 && next[1] == 0 && next[2] == 0 && next[3] == 0 &&
                      portable_dsp_c_low_pass_process(filter, next, 2, 4) == PORTABLE_DSP_C_OK &&
                      near(first[0], 0.7320508f) && first[1] == 0 &&
                      near(next[0], 0.1961524f) && next[1] == 0 &&
                      near(next[2], 0.0525589f) && next[3] == 0 &&
                      portable_dsp_c_low_pass_reset(filter) == PORTABLE_DSP_C_OK &&
                      portable_dsp_c_low_pass_process(filter, quiet, 1, 2) == PORTABLE_DSP_C_OK &&
                      quiet[0] == 0 && quiet[1] == 0 &&
                      portable_dsp_c_low_pass_process(filter, retuned_input, 1, 2) == PORTABLE_DSP_C_OK &&
                      portable_dsp_c_low_pass_set_cutoff(NULL, 6000) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
                      portable_dsp_c_low_pass_set_cutoff(filter, 6000) == PORTABLE_DSP_C_OK &&
                      portable_dsp_c_low_pass_set_cutoff(filter, 24000) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
                      portable_dsp_c_low_pass_process(filter, retuned_tail, 1, 2) == PORTABLE_DSP_C_OK &&
                      near(retuned_tail[0], 0.346551f) && retuned_tail[1] == 0;
    portable_dsp_c_low_pass_destroy(filter);
    return valid;
}

static int check_biquad(void) {
    const portable_dsp_c_biquad_coefficients values = {0.25, 0.5, 0.25, -0.5, 0.25};
    portable_dsp_c_biquad* filter = NULL;
    if (portable_dsp_c_biquad_create(48000, 4, 1, NULL, &filter) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        filter != NULL || portable_dsp_c_biquad_create(48000, 4, 1, &values, &filter) != PORTABLE_DSP_C_OK) {
        portable_dsp_c_biquad_destroy(filter);
        return 0;
    }
    float first[] = {1, 0};
    float next[] = {0, 0, 0, 0};
    float invalid[] = {0, NAN};
    const int valid = portable_dsp_c_biquad_process(filter, first, 2, 2) == PORTABLE_DSP_C_OK &&
                      portable_dsp_c_biquad_process(filter, next, 4, 3) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
                      portable_dsp_c_biquad_process(filter, invalid, 2, 2) == PORTABLE_DSP_C_NUMERIC_ERROR &&
                      invalid[0] == 0 && isnan(invalid[1]) &&
                      portable_dsp_c_biquad_process(filter, next, 4, 4) == PORTABLE_DSP_C_OK &&
                      first[0] == 0.25f && first[1] == 0.625f && next[0] == 0.5f && next[1] == 0.09375f &&
                      next[2] == -0.078125f && next[3] == -0.0625f;
    portable_dsp_c_biquad_destroy(filter);
    if (!valid) {
        return 0;
    }

    const portable_dsp_c_biquad_coefficients extreme = {1, 2, 0, 0, 0};
    filter = NULL;
    if (portable_dsp_c_biquad_create(48000, 2, 1, &extreme, &filter) != PORTABLE_DSP_C_OK) {
        return 0;
    }
    float seed = 1;
    float overflow[] = {FLT_MAX, 0};
    float after = 0;
    const int protected_history = portable_dsp_c_biquad_process(filter, &seed, 1, 1) == PORTABLE_DSP_C_OK &&
                                  portable_dsp_c_biquad_process(filter, overflow, 2, 2) == PORTABLE_DSP_C_NUMERIC_ERROR &&
                                  overflow[0] == FLT_MAX && overflow[1] == 0 &&
                                  portable_dsp_c_biquad_process(filter, &after, 1, 1) == PORTABLE_DSP_C_OK &&
                                  after == 2 && portable_dsp_c_biquad_reset(filter) == PORTABLE_DSP_C_OK;
    portable_dsp_c_biquad_destroy(filter);
    return protected_history;
}

static int check_biquad_denominator(void) {
    const portable_dsp_c_biquad_coefficients stable = {1, 0, 0, 1, 1e-16};
    const portable_dsp_c_biquad_coefficients boundary = {1, 0, 0, 1, 0};
    portable_dsp_c_biquad* filter = NULL;
    int valid = portable_dsp_c_biquad_create(48000, 2, 1, &boundary, &filter) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
                filter == NULL &&
                portable_dsp_c_biquad_create(48000, 2, 1, &stable, &filter) == PORTABLE_DSP_C_OK;
    float signal[] = {1, 0};
    valid = valid && portable_dsp_c_biquad_process(filter, signal, 2, 2) == PORTABLE_DSP_C_OK &&
            signal[0] == 1 && signal[1] == -1;
    portable_dsp_c_biquad_destroy(filter);
    return valid;
}

static int check_fir(void) {
    double kernel[] = {0.5, 0.25, -0.125};
    portable_dsp_c_fir* filter = NULL;
    if (portable_dsp_c_fir_create(48000, 2, 1, kernel, 3, &filter) != PORTABLE_DSP_C_OK) {
        return 0;
    }
    portable_dsp_c_fir* original = filter;
    int valid = portable_dsp_c_fir_create(48000, 2, 1, NULL, 3, &filter) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
                filter == original &&
                portable_dsp_c_fir_create(48000, 2, 1, kernel, 0, &filter) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
                filter == original;
    kernel[0] = 1;
    float impulse = 1;
    float tail[] = {0, 0};
    float invalid[] = {2, NAN};
    valid = valid &&
            portable_dsp_c_fir_process(filter, &impulse, 1, 1) == PORTABLE_DSP_C_OK && impulse == 0.5f &&
            portable_dsp_c_fir_process(filter, NULL, 0, 0) == PORTABLE_DSP_C_OK &&
            portable_dsp_c_fir_process(filter, invalid, 2, 1) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
            portable_dsp_c_fir_process(filter, invalid, 2, 2) == PORTABLE_DSP_C_NUMERIC_ERROR &&
            invalid[0] == 2 && isnan(invalid[1]) &&
            portable_dsp_c_fir_process(filter, tail, 2, 2) == PORTABLE_DSP_C_OK &&
            tail[0] == 0.25f && tail[1] == -0.125f &&
            portable_dsp_c_fir_reset(filter) == PORTABLE_DSP_C_OK;
    float silence = 0;
    valid = valid && portable_dsp_c_fir_process(filter, &silence, 1, 1) == PORTABLE_DSP_C_OK && silence == 0;
    portable_dsp_c_fir_destroy(filter);
    filter = NULL;
    const double twice = 2;
    float overflow = FLT_MAX;
    valid = valid &&
            portable_dsp_c_fir_create(48000, 1, 1, &twice, 1, &filter) == PORTABLE_DSP_C_OK &&
            portable_dsp_c_fir_process(filter, &overflow, 1, 1) == PORTABLE_DSP_C_NUMERIC_ERROR &&
            overflow == FLT_MAX;
    portable_dsp_c_fir_destroy(filter);
    return valid;
}

static int check_planar_low_pass(void) {
    portable_dsp_c_low_pass* filter = NULL;
    if (portable_dsp_c_low_pass_create(48000, 2, 2, 12000, &filter) != PORTABLE_DSP_C_OK) return 0;
    float first[] = {1, -2};
    float left = 0, right = 0, out_right = 99;
    const float* inputs[] = {&left, &right};
    float* outputs[] = {&left, &out_right};
    float* overlap[] = {&out_right, &out_right};
    float last[] = {0, 0};
    const int valid =
        portable_dsp_c_low_pass_process(filter, first, 1, 2) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_low_pass_process_planar(filter, inputs, overlap, 1, 2) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        left == 0 && right == 0 && out_right == 99 &&
        portable_dsp_c_low_pass_process_planar(filter, inputs, outputs, 1, 2) == PORTABLE_DSP_C_OK &&
        near(left, .1961524f) && near(out_right, -.3923048f) && right == 0 &&
        portable_dsp_c_low_pass_process(filter, last, 1, 2) == PORTABLE_DSP_C_OK &&
        near(last[0], .0525589f) && near(last[1], -.1051178f);
    portable_dsp_c_low_pass_destroy(filter);
    return valid;
}

static int check_planar_biquad(void) {
    const portable_dsp_c_biquad_coefficients coefficients = {.25, .5, .25, -.5, .25};
    portable_dsp_c_biquad* filter = NULL;
    if (portable_dsp_c_biquad_create(48000, 2, 2, &coefficients, &filter) != PORTABLE_DSP_C_OK) return 0;
    float first[] = {1, -2};
    float left = 0, right = NAN, out_left = 99, out_right = 99;
    const float* inputs[] = {&left, &right};
    float* outputs[] = {&out_left, &out_right};
    float last[] = {0, 0};
    int valid =
        portable_dsp_c_biquad_process(filter, first, 1, 2) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_biquad_process_planar(filter, inputs, outputs, 1, 2) == PORTABLE_DSP_C_NUMERIC_ERROR &&
        out_left == 99 && out_right == 99;
    right = 0;
    valid = valid &&
        portable_dsp_c_biquad_process_planar(filter, inputs, outputs, 1, 2) == PORTABLE_DSP_C_OK &&
        out_left == .625f && out_right == -1.25f && left == 0 && right == 0 &&
        portable_dsp_c_biquad_process(filter, last, 1, 2) == PORTABLE_DSP_C_OK &&
        last[0] == .5f && last[1] == -1;
    portable_dsp_c_biquad_destroy(filter);
    return valid;
}

static int check_planar_fir(void) {
    const double kernel[] = {.5, .25, -.125};
    portable_dsp_c_fir* filter = NULL;
    if (portable_dsp_c_fir_create(48000, 2, 2, kernel, 3, &filter) != PORTABLE_DSP_C_OK) return 0;
    float first[] = {1, -2};
    float left = 0, right = NAN, out_right = 99;
    const float* inputs[] = {&left, &right};
    float* outputs[] = {&left, &out_right};
    float* overlap[] = {&out_right, &out_right};
    float last[] = {0, 0};
    int valid =
        portable_dsp_c_fir_process(filter, first, 1, 2) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_fir_process_planar(filter, inputs, overlap, 1, 2) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_fir_process_planar(filter, inputs, outputs, 1, 2) == PORTABLE_DSP_C_NUMERIC_ERROR &&
        left == 0 && out_right == 99;
    right = 0;
    valid = valid &&
        portable_dsp_c_fir_process_planar(filter, inputs, outputs, 1, 2) == PORTABLE_DSP_C_OK &&
        left == .25f && out_right == -.5f && right == 0 &&
        portable_dsp_c_fir_process(filter, last, 1, 2) == PORTABLE_DSP_C_OK &&
        last[0] == -.125f && last[1] == .25f;
    portable_dsp_c_fir_destroy(filter);
    return valid;
}

static int check_compressor(void) {
    portable_dsp_c_compressor_settings settings = {0, 2, 0, 0, 3, 0};
    portable_dsp_c_compressor* compressor = NULL;
    if (portable_dsp_c_compressor_create(48000, 2, 2, &settings, &compressor) != PORTABLE_DSP_C_OK) {
        return 0;
    }
    portable_dsp_c_compressor* original_handle = compressor;
    settings.ratio = 0;
    float loud[] = {4, -2};
    float invalid[] = {16, 0, 1, NAN};
    float quiet[] = {0.25f, 0.125f};
    float after_reset[] = {0.25f, 0.125f};
    int valid = portable_dsp_c_compressor_create(48000, 2, 2, &settings, &compressor) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        compressor == original_handle &&
        portable_dsp_c_compressor_create(48000, 2, 2, NULL, &compressor) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        compressor == original_handle &&
        portable_dsp_c_compressor_process(compressor, loud, 1, 1) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        loud[0] == 4 && loud[1] == -2 &&
        portable_dsp_c_compressor_process(compressor, loud, 1, 2) == PORTABLE_DSP_C_OK &&
        fabsf(loud[0] - 2) < 5e-7f && fabsf(loud[1] + 1) < 5e-7f &&
        portable_dsp_c_compressor_process(compressor, NULL, 0, 0) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_compressor_process(compressor, invalid, 2, 4) == PORTABLE_DSP_C_NUMERIC_ERROR &&
        invalid[0] == 16 && invalid[1] == 0 && invalid[2] == 1 && isnan(invalid[3]) &&
        portable_dsp_c_compressor_process(compressor, quiet, 1, 2) == PORTABLE_DSP_C_OK &&
        fabsf(quiet[0] - 0.1458776f) < 5e-7f && quiet[0] == 2 * quiet[1] &&
        portable_dsp_c_compressor_reset(compressor) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_compressor_process(compressor, after_reset, 1, 2) == PORTABLE_DSP_C_OK &&
        after_reset[0] == 0.25f && after_reset[1] == 0.125f;
    portable_dsp_c_compressor_destroy(compressor);
    portable_dsp_c_compressor_destroy(NULL);
    return valid && portable_dsp_c_compressor_reset(NULL) == PORTABLE_DSP_C_INVALID_ARGUMENT;
}

static int check_compressor_planar(void) {
    const portable_dsp_c_compressor_settings settings = {0, 2, 0, 0, 3, 0};
    portable_dsp_c_compressor* compressor = NULL;
    if (portable_dsp_c_compressor_create(48000, 2, 2, &settings, &compressor) != PORTABLE_DSP_C_OK) {
        return 0;
    }
    float left[] = {4};
    float right[] = {-2};
    float compressed_left[] = {99};
    const float* inputs[] = {left, right};
    float* outputs[] = {compressed_left, right};
    float* overlap[] = {compressed_left, compressed_left};
    const float invalid_left[] = {16, 1};
    const float invalid_right[] = {0, NAN};
    const float* invalid_inputs[] = {invalid_left, invalid_right};
    float untouched_left[] = {99, 98};
    float untouched_right[] = {97, 96};
    float* untouched[] = {untouched_left, untouched_right};
    float quiet[] = {.25f, .125f};
    const int valid =
        portable_dsp_c_compressor_process_planar(NULL, NULL, NULL, 0, 2) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_compressor_process_planar(compressor, NULL, NULL, 0, 2) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_compressor_process_planar(compressor, inputs, outputs, 1, 1) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_compressor_process_planar(compressor, inputs, overlap, 1, 2) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT &&
        left[0] == 4 && right[0] == -2 && compressed_left[0] == 99 &&
        portable_dsp_c_compressor_process_planar(compressor, inputs, outputs, 1, 2) == PORTABLE_DSP_C_OK &&
        left[0] == 4 && near(compressed_left[0], 2) && near(right[0], -1) &&
        portable_dsp_c_compressor_process_planar(compressor, invalid_inputs, untouched, 2, 2) ==
            PORTABLE_DSP_C_NUMERIC_ERROR &&
        untouched_left[0] == 99 && untouched_left[1] == 98 &&
        untouched_right[0] == 97 && untouched_right[1] == 96 &&
        portable_dsp_c_compressor_process(compressor, quiet, 1, 2) == PORTABLE_DSP_C_OK &&
        fabsf(quiet[0] - .1458776f) < 5e-7f && quiet[0] == 2 * quiet[1];
    portable_dsp_c_compressor_destroy(compressor);
    return valid;
}

static int check_compressor_sidechain(void) {
    const portable_dsp_c_compressor_settings settings = {0, 2, 0, 0, 3, 0};
    portable_dsp_c_compressor* compressor = NULL;
    portable_dsp_c_compressor* reference = NULL;
    if (portable_dsp_c_compressor_create(48000, 2, 2, &settings, &compressor) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_compressor_create(48000, 2, 2, &settings, &reference) != PORTABLE_DSP_C_OK) {
        portable_dsp_c_compressor_destroy(compressor);
        return 0;
    }
    const float mono[] = {-4};
    float first[] = {.5f, -.25f};
    float first_reference[] = {.5f, -.25f};
    const float left[] = {.5f, .5f};
    float right[] = {-.25f, -.25f};
    float left_out[] = {9, 9};
    const float* inputs[] = {left, right};
    float* outputs[] = {left_out, right};
    const float key_left[] = {0, 1};
    const float key_right[] = {0, -4};
    const float* key[] = {key_left, key_right};
    const float* overlapping_key[] = {key_left, right};
    const float broken_key[] = {7, NAN};
    const float* invalid_key[] = {broken_key};
    const float stereo[] = {0, 0, 1, -4};
    float expected[] = {.5f, -.25f, .5f, -.25f};
    const int valid =
        portable_dsp_c_compressor_process_sidechain(NULL, NULL, 0, 0, NULL, 1, 0) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_compressor_process_sidechain(compressor, first, 1, 2, mono, 1, 0) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_compressor_process_sidechain(compressor, first, 1, 2, first, 1, 1) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        first[0] == .5f && first[1] == -.25f &&
        portable_dsp_c_compressor_process_sidechain(compressor, first, 1, 2, mono, 1, 1) == PORTABLE_DSP_C_OK &&
        near(first[0], .25f) && near(first[1], -.125f) &&
        portable_dsp_c_compressor_process_sidechain(reference, first_reference, 1, 2, mono, 1, 1) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_compressor_process_sidechain_planar(compressor, NULL, NULL, 0, 2, NULL, 1) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_compressor_process_sidechain_planar(compressor, inputs, outputs, 2, 2, overlapping_key, 2) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_compressor_process_sidechain_planar(compressor, inputs, outputs, 2, 2, invalid_key, 1) ==
            PORTABLE_DSP_C_NUMERIC_ERROR &&
        left_out[0] == 9 && left_out[1] == 9 && right[0] == -.25f && right[1] == -.25f &&
        portable_dsp_c_compressor_process_sidechain_planar(compressor, inputs, outputs, 2, 2, key, 2) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_compressor_process_sidechain(reference, expected, 2, 4, stereo, 2, 4) == PORTABLE_DSP_C_OK &&
        left_out[0] == expected[0] && right[0] == expected[1] && left_out[1] == expected[2] && right[1] == expected[3];
    portable_dsp_c_compressor_destroy(compressor);
    portable_dsp_c_compressor_destroy(reference);
    return valid;
}

static int check_compressor_sidechain_curve(void) {
    const portable_dsp_c_compressor_settings settings = {-12.041199826559248, 2, 0, 0, 0, 0};
    portable_dsp_c_compressor* compressor = NULL;
    if (portable_dsp_c_compressor_create_with_curve(48000, 2, 2, 1, &settings, &compressor) != PORTABLE_DSP_C_OK) {
        return 0;
    }
    portable_dsp_c_compressor* original = compressor;
    const float left[] = {.5f, .5f}, right[] = {-.25f, -.25f}, mono[] = {1, 1}, broken[] = {1, NAN};
    const float* inputs[] = {left, right};
    const float* detector[] = {mono};
    const float* broken_detector[] = {broken};
    float left_out[] = {9, 8}, right_out[] = {7, 6};
    float* outputs[] = {left_out, right_out};
    const portable_dsp_c_compressor_curve_event change = {1, -24.082399653118497, 4};
    const portable_dsp_c_compressor_curve_event bad_events[] = {{2, -18, 4}, {0, -18, .5}};
    const portable_dsp_c_compressor_curve_event failed_change = {0, 0, 1};
    const int valid =
        portable_dsp_c_compressor_create_with_curve(48000, 2, 2, 3, &settings, &compressor) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT && compressor == original &&
        portable_dsp_c_compressor_process_sidechain_curve_planar(compressor, inputs, outputs, 2, 2, detector, 1,
            bad_events, 2) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_compressor_process_sidechain_curve_planar(compressor, inputs, outputs, 2, 2, detector, 1,
            bad_events, 1) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_compressor_process_sidechain_curve_planar(compressor, inputs, outputs, 2, 2, detector, 1,
            bad_events + 1, 1) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_compressor_process_sidechain_curve_planar(compressor, inputs, outputs, 2, 2, detector, 1,
            NULL, 1) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        left_out[0] == 9 && left_out[1] == 8 && right_out[0] == 7 && right_out[1] == 6 &&
        portable_dsp_c_compressor_process_sidechain_curve_planar(compressor, inputs, outputs, 2, 2, detector, 1,
            &change, 1) == PORTABLE_DSP_C_OK &&
        near(left_out[0], .25f) && near(right_out[0], -.125f) &&
        near(left_out[1], .0625f) && near(right_out[1], -.03125f) &&
        portable_dsp_c_compressor_process_sidechain_curve_planar(compressor, inputs, outputs, 2, 2, broken_detector, 1,
            &failed_change, 1) == PORTABLE_DSP_C_NUMERIC_ERROR &&
        near(left_out[0], .25f) && near(right_out[0], -.125f) &&
        near(left_out[1], .0625f) && near(right_out[1], -.03125f) &&
        portable_dsp_c_compressor_reset(compressor) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_compressor_process_sidechain_planar(compressor, inputs, outputs, 2, 2, detector, 1) ==
            PORTABLE_DSP_C_OK &&
        near(left_out[0], .0625f) && near(right_out[0], -.03125f) &&
        near(left_out[1], .0625f) && near(right_out[1], -.03125f);
    portable_dsp_c_compressor_destroy(original);
    return valid;
}

static int check_sample_peak_limiter(void) {
    portable_dsp_c_sample_peak_limiter* limiter = NULL;
    if (portable_dsp_c_sample_peak_limiter_create(48000, 2, 2, 0, 2, &limiter) != PORTABLE_DSP_C_OK) {
        return 0;
    }
    portable_dsp_c_sample_peak_limiter* original = limiter;
    float loud[] = {2, -4};
    float invalid[] = {8, -16, 1, INFINITY};
    float quiet[] = {0.25f, -0.5f};
    float reset[] = {0.25f, -0.5f};
    int valid =
        portable_dsp_c_sample_peak_limiter_create(48000, 2, 2, 1, 2, &limiter) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        limiter == original &&
        portable_dsp_c_sample_peak_limiter_create(48000, 2, 2, 0, 2, NULL) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_sample_peak_limiter_process(limiter, loud, 1, 1) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        loud[0] == 2 && loud[1] == -4 &&
        portable_dsp_c_sample_peak_limiter_process(limiter, loud, 1, 2) == PORTABLE_DSP_C_OK &&
        loud[0] == 0.5f && loud[1] == -1 &&
        portable_dsp_c_sample_peak_limiter_process(limiter, NULL, 0, 0) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sample_peak_limiter_process(limiter, invalid, 2, 4) == PORTABLE_DSP_C_NUMERIC_ERROR &&
        invalid[0] == 8 && invalid[1] == -16 && invalid[2] == 1 && isinf(invalid[3]) &&
        portable_dsp_c_sample_peak_limiter_process(limiter, quiet, 1, 2) == PORTABLE_DSP_C_OK &&
        fabsf(quiet[0] - 0.1362755f) < 1e-6f && fabsf(quiet[1] + 0.2725510f) < 1e-6f &&
        portable_dsp_c_sample_peak_limiter_reset(limiter) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sample_peak_limiter_process(limiter, reset, 1, 2) == PORTABLE_DSP_C_OK &&
        reset[0] == 0.25f && reset[1] == -0.5f;
    portable_dsp_c_sample_peak_limiter_destroy(limiter);
    portable_dsp_c_sample_peak_limiter_destroy(NULL);
    return valid && portable_dsp_c_sample_peak_limiter_reset(NULL) == PORTABLE_DSP_C_INVALID_ARGUMENT;
}

static int check_limiter_lookahead_budget(void) {
    int offered = 0;
    const char* capability = NULL;
    for (size_t index = 0; (capability = portable_dsp_c_capability_id(index)) != NULL; ++index) {
        if (strcmp(capability, "sample-peak-limiter-lookahead-budget") == 0) {
            offered = 1;
            break;
        }
    }
    size_t maximum = 0;
    size_t latency = 0;
    size_t unavailable = 1;
    if (!offered || portable_dsp_c_sample_peak_limiter_max_lookahead_frames(48000, 3, 2, 256, NULL) !=
            PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_sample_peak_limiter_max_lookahead_frames(48000, 3, 2, 256, &maximum) != PORTABLE_DSP_C_OK ||
        maximum == 0 ||
        portable_dsp_c_sample_peak_limiter_max_lookahead_frames(48000, 3, 2, 0, &unavailable) != PORTABLE_DSP_C_OK ||
        unavailable != 0) {
        return 0;
    }
    unavailable = 1;
    if (portable_dsp_c_sample_peak_limiter_max_lookahead_frames(0, 3, 2, 256, &unavailable) != PORTABLE_DSP_C_OK ||
        unavailable != 0) {
        return 0;
    }
    portable_dsp_c_sample_peak_limiter* limiter = NULL;
    if (portable_dsp_c_sample_peak_limiter_create_lookahead(48000, 3, 2, 0, 0, maximum, 256, &limiter) !=
        PORTABLE_DSP_C_OK) {
        return 0;
    }
    const int valid = portable_dsp_c_sample_peak_limiter_latency_frames(limiter, &latency) == PORTABLE_DSP_C_OK &&
        latency == maximum;
    portable_dsp_c_sample_peak_limiter_destroy(limiter);
    limiter = NULL;
    const int32_t rejected = portable_dsp_c_sample_peak_limiter_create_lookahead(48000, 3, 2, 0, 0, maximum + 1, 256, &limiter);
    const int unchanged = limiter == NULL;
    portable_dsp_c_sample_peak_limiter_destroy(limiter);
    return valid && rejected == PORTABLE_DSP_C_INVALID_ARGUMENT && unchanged;
}

static int check_limiter_lookahead(void) {
    portable_dsp_c_sample_peak_limiter* limiter = NULL;
    if (portable_dsp_c_sample_peak_limiter_create_lookahead(48000, 3, 2, 0, 0, 2, 1024, &limiter) !=
        PORTABLE_DSP_C_OK) {
        return 0;
    }
    portable_dsp_c_sample_peak_limiter* original = limiter;
    size_t latency = 99;
    size_t written = 99;
    float input[] = {0.5f, 0.25f, 0.5f, -0.25f, 4, 2};
    float invalid[] = {1, 1, INFINITY, 1};
    float tail[] = {99, 99, 99, 99, 99, 99};
    int valid =
        portable_dsp_c_sample_peak_limiter_create_lookahead(48000, 3, 2, 0, 0, 2, 1, &limiter) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT &&
        limiter == original &&
        portable_dsp_c_sample_peak_limiter_latency_frames(NULL, &latency) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        latency == 99 &&
        portable_dsp_c_sample_peak_limiter_latency_frames(limiter, &latency) == PORTABLE_DSP_C_OK &&
        latency == 2 &&
        portable_dsp_c_sample_peak_limiter_drain(limiter, tail, 3, 6, &written) == PORTABLE_DSP_C_OK &&
        written == 0 && tail[0] == 99 &&
        portable_dsp_c_sample_peak_limiter_process(limiter, invalid, 2, 4) == PORTABLE_DSP_C_NUMERIC_ERROR &&
        invalid[0] == 1 && isinf(invalid[2]) &&
        portable_dsp_c_sample_peak_limiter_process(limiter, input, 3, 6) == PORTABLE_DSP_C_OK &&
        input[0] == 0 && input[1] == 0 && input[2] == 0 && input[3] == 0 &&
        input[4] == 0.125f && input[5] == 0.0625f &&
        portable_dsp_c_sample_peak_limiter_drain(limiter, tail, 3, 5, &written) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        written == 0 && tail[0] == 99 &&
        portable_dsp_c_sample_peak_limiter_drain(limiter, tail, 1, 2, &written) == PORTABLE_DSP_C_OK &&
        written == 1 && tail[0] == 0.125f && tail[1] == -0.0625f && tail[2] == 99 &&
        portable_dsp_c_sample_peak_limiter_process(limiter, input + 4, 1, 2) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        input[4] == 0.125f &&
        portable_dsp_c_sample_peak_limiter_drain(limiter, tail + 2, 2, 4, &written) == PORTABLE_DSP_C_OK &&
        written == 1 && tail[2] == 1 && tail[3] == 0.5f && tail[4] == 99 &&
        portable_dsp_c_sample_peak_limiter_drain(limiter, tail + 4, 1, 2, &written) == PORTABLE_DSP_C_OK &&
        written == 0 && tail[4] == 99 &&
        portable_dsp_c_sample_peak_limiter_reset(limiter) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sample_peak_limiter_process(limiter, input + 4, 1, 2) == PORTABLE_DSP_C_OK &&
        input[4] == 0 && input[5] == 0;
    portable_dsp_c_sample_peak_limiter_destroy(original);
    return valid;
}

static int check_limiter_short_lookahead(void) {
    portable_dsp_c_sample_peak_limiter* limiter = NULL;
    if (portable_dsp_c_sample_peak_limiter_create_lookahead(48000, 2, 2, 0, 0, 3, 1024, &limiter) !=
        PORTABLE_DSP_C_OK) {
        return 0;
    }

    float input[] = {2, -1};
    float left[] = {99, 99};
    float right[] = {99, 99};
    float* planes[] = {left, right};
    float tail[] = {99, 99, 99, 99};
    size_t written = 99;
    /* One frame from process and two from drain make up the three-frame latency. */
    const int valid =
        portable_dsp_c_sample_peak_limiter_process(limiter, input, 1, 2) == PORTABLE_DSP_C_OK &&
        input[0] == 0 && input[1] == 0 &&
        portable_dsp_c_sample_peak_limiter_drain_planar(limiter, planes, 2, 1, &written) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT &&
        written == 99 && left[0] == 99 && right[0] == 99 &&
        portable_dsp_c_sample_peak_limiter_drain_planar(limiter, planes, 2, 2, &written) == PORTABLE_DSP_C_OK &&
        written == 2 && left[0] == 0 && left[1] == 0 && right[0] == 0 && right[1] == 0 &&
        portable_dsp_c_sample_peak_limiter_drain(limiter, tail, 2, 4, &written) == PORTABLE_DSP_C_OK &&
        written == 1 && tail[0] == 1 && tail[1] == -.5f && tail[2] == 99 && tail[3] == 99 &&
        portable_dsp_c_sample_peak_limiter_drain(limiter, tail, 2, 4, &written) == PORTABLE_DSP_C_OK &&
        written == 0 && tail[0] == 1 && tail[1] == -.5f;
    portable_dsp_c_sample_peak_limiter_destroy(limiter);
    return valid;
}

static int check_planar_limiter(void) {
    portable_dsp_c_sample_peak_limiter* limiter = NULL;
    if (portable_dsp_c_sample_peak_limiter_create_lookahead(48000, 3, 2, 0, 0, 2, 1024, &limiter) !=
        PORTABLE_DSP_C_OK) {
        return 0;
    }
    float left[] = {.5f, .5f};
    float right[] = {.25f, -.25f};
    const float* inputs[] = {left, right};
    float early_left[] = {99, 99};
    float early_right[] = {99, 99};
    float* early[] = {early_left, early_right};
    const float invalid_left[] = {16, INFINITY};
    const float* invalid[] = {invalid_left, right};
    float mixed[] = {4, 2};
    float first_tail[] = {99, 99};
    float tail_left[] = {99, 98, 97};
    float tail_right[] = {96, 95, 94};
    float* tail[] = {tail_left, tail_right};
    float* overlap[] = {tail_left, tail_left};
    size_t written = 99;
    int valid =
        portable_dsp_c_sample_peak_limiter_process_planar(limiter, inputs, early, 2, 1) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_sample_peak_limiter_process_planar(limiter, invalid, early, 2, 2) ==
            PORTABLE_DSP_C_NUMERIC_ERROR &&
        early_left[0] == 99 && early_left[1] == 99 && early_right[0] == 99 && early_right[1] == 99 &&
        portable_dsp_c_sample_peak_limiter_process_planar(limiter, inputs, early, 2, 2) == PORTABLE_DSP_C_OK &&
        early_left[0] == 0 && early_left[1] == 0 && early_right[0] == 0 && early_right[1] == 0 &&
        left[0] == .5f && left[1] == .5f && right[0] == .25f && right[1] == -.25f &&
        portable_dsp_c_sample_peak_limiter_process(limiter, mixed, 1, 2) == PORTABLE_DSP_C_OK &&
        mixed[0] == .125f && mixed[1] == .0625f &&
        portable_dsp_c_sample_peak_limiter_drain_planar(limiter, overlap, 3, 2, &written) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT &&
        written == 99 && tail_left[0] == 99 && tail_right[0] == 96 &&
        portable_dsp_c_sample_peak_limiter_drain_planar(limiter, NULL, 0, 2, &written) == PORTABLE_DSP_C_OK &&
        written == 0 &&
        portable_dsp_c_sample_peak_limiter_drain(limiter, first_tail, 1, 2, &written) == PORTABLE_DSP_C_OK &&
        written == 1 && first_tail[0] == .125f && first_tail[1] == -.0625f &&
        portable_dsp_c_sample_peak_limiter_process_planar(limiter, inputs, early, 2, 2) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_sample_peak_limiter_drain_planar(limiter, tail, 3, 2, &written) == PORTABLE_DSP_C_OK &&
        written == 1 && tail_left[0] == 1 && tail_right[0] == .5f &&
        tail_left[1] == 98 && tail_left[2] == 97 && tail_right[1] == 95 && tail_right[2] == 94 &&
        portable_dsp_c_sample_peak_limiter_drain_planar(limiter, tail, 3, 2, &written) == PORTABLE_DSP_C_OK &&
        written == 0 && tail_left[0] == 1 && tail_right[0] == .5f &&
        portable_dsp_c_sample_peak_limiter_reset(limiter) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sample_peak_limiter_process_planar(limiter, inputs, early, 2, 2) == PORTABLE_DSP_C_OK;
    portable_dsp_c_sample_peak_limiter_destroy(limiter);

    limiter = NULL;
    valid = valid &&
        portable_dsp_c_sample_peak_limiter_create(48000, 3, 2, 0, 0, &limiter) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sample_peak_limiter_process_planar(limiter, inputs, early, 2, 2) == PORTABLE_DSP_C_OK &&
        early_left[0] == .5f && early_left[1] == .5f && early_right[0] == .25f && early_right[1] == -.25f &&
        portable_dsp_c_sample_peak_limiter_drain_planar(limiter, tail, 3, 2, &written) == PORTABLE_DSP_C_OK &&
        written == 0;
    portable_dsp_c_sample_peak_limiter_destroy(limiter);
    return valid;
}

static int check_sine_voice(void) {
    portable_dsp_c_sine_voice* voice = NULL;
    if (portable_dsp_c_sine_voice_create(48000, 8, 2, 4, 4, 3, &voice) != PORTABLE_DSP_C_OK) return 0;
    portable_dsp_c_sine_voice* original = voice;
    const portable_dsp_c_sine_event notes[] = {
        {0, PORTABLE_DSP_C_SINE_NOTE_ON, 19, 12000, 1},
        {4, PORTABLE_DSP_C_SINE_NOTE_OFF, 19, 0, 0},
    };
    const portable_dsp_c_sine_event invalid_kind = {0, UINT32_MAX, 19, 0, 0};
    const portable_dsp_c_sine_event invalid_choke = {0, PORTABLE_DSP_C_SINE_NOTE_CHOKE, 19, 0, 1};
    const portable_dsp_c_sine_event invalid_gain = {0, PORTABLE_DSP_C_SINE_NOTE_GAIN, 19, 1, .25f};
    const portable_dsp_c_sine_event invalid_tuning = {0, PORTABLE_DSP_C_SINE_NOTE_FREQUENCY, 19, 24000, 0};
    const portable_dsp_c_sine_event invalid_pitch[] = {
        {0, PORTABLE_DSP_C_SINE_NOTE_ON, 19, 12000, 1},
        {4, PORTABLE_DSP_C_SINE_NOTE_ON, 19, 24000, 1},
    };
    const float expected[] = {0, .5f, 0, -1, 0, .5f, 0, 0};
    float output[16];
    for (size_t i = 0; i < 16; ++i) output[i] = 99;
    int valid =
        portable_dsp_c_sine_voice_create(48000, 8, 2, 4, 4, 65537, &voice) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        voice == original &&
        portable_dsp_c_sine_voice_render(voice, output, 8, 16, notes, 4) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_sine_voice_render(voice, output, 8, 15, notes, 2) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_sine_voice_render(voice, output, 8, 16, &invalid_kind, 1) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_sine_voice_render(voice, output, 8, 16, &invalid_choke, 1) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_sine_voice_render(voice, output, 8, 16, &invalid_gain, 1) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_sine_voice_render(voice, output, 8, 16, &invalid_tuning, 1) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_sine_voice_render(voice, output, 8, 16, invalid_pitch, 2) == PORTABLE_DSP_C_INVALID_ARGUMENT;
    for (size_t i = 0; i < 16; ++i) valid = valid && output[i] == 99;
    valid = valid &&
        portable_dsp_c_sine_voice_render(voice, NULL, 0, 0, NULL, 0) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sine_voice_render(voice, output, 8, 16, notes, 2) == PORTABLE_DSP_C_OK;
    for (size_t frame = 0; frame < 8; ++frame) {
        valid = valid && fabsf(output[2 * frame] - expected[frame]) < 1e-6f &&
            output[2 * frame] == output[2 * frame + 1];
    }
    valid = valid && portable_dsp_c_sine_voice_reset(voice) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sine_voice_render(voice, output, 8, 16, NULL, 0) == PORTABLE_DSP_C_OK;
    for (size_t i = 0; i < 16; ++i) valid = valid && output[i] == 0;
    const portable_dsp_c_sine_event choked[] = {
        notes[0], {3, PORTABLE_DSP_C_SINE_NOTE_CHOKE, 19, 0, 0},
    };
    valid = valid && portable_dsp_c_sine_voice_render(voice, output, 8, 16, choked, 2) == PORTABLE_DSP_C_OK &&
        output[2] == .5f;
    for (size_t i = 6; i < 16; ++i) valid = valid && output[i] == 0;
    const portable_dsp_c_sine_event adjusted[] = {
        notes[0], {1, PORTABLE_DSP_C_SINE_NOTE_GAIN, 19, 0, .25f}, notes[1],
    };
    valid = valid && portable_dsp_c_sine_voice_reset(voice) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sine_voice_render(voice, output, 8, 16, adjusted, 3) == PORTABLE_DSP_C_OK &&
        output[2] == .25f && output[6] == -.25f && output[10] == .125f;
    const portable_dsp_c_sine_event retuned[] = {
        notes[0], {1, PORTABLE_DSP_C_SINE_NOTE_FREQUENCY, 19, 6000, 0}, notes[1],
    };
    valid = valid && portable_dsp_c_sine_voice_reset(voice) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sine_voice_render(voice, output, 8, 16, retuned, 3) == PORTABLE_DSP_C_OK &&
        output[2] == .5f && fabsf(output[4] - .5303301f) < 1e-6f && output[10] == -.5f;
    portable_dsp_c_sine_voice_destroy(original);
    return valid;
}

static int check_sine_voice_pool(void) {
    portable_dsp_c_sine_voice_pool* pool = NULL;
    const portable_dsp_c_sine_voice_pool_settings settings = {0, 2, 2, 4, 4096};
    if (portable_dsp_c_sine_voice_pool_create(48000, 8, 2, &settings, &pool) != PORTABLE_DSP_C_OK) return 0;
    portable_dsp_c_sine_voice_pool* original = pool;
    const portable_dsp_c_sine_voice_pool_settings insufficient = {0, 2, 2, 4, 1};
    portable_dsp_c_sine_event notes[] = {
        {0, PORTABLE_DSP_C_SINE_NOTE_ON, 10, 12000, .5f},
        {0, PORTABLE_DSP_C_SINE_NOTE_ON, 20, 12000, .5f},
        {2, PORTABLE_DSP_C_SINE_NOTE_OFF, 10, 0, 0},
        {3, PORTABLE_DSP_C_SINE_NOTE_ON, 30, 12000, .25f},
    };
    float output[16];
    for (size_t i = 0; i < 16; ++i) output[i] = 99;
    int valid =
        portable_dsp_c_sine_voice_pool_create(48000, 8, 2, &insufficient, &pool) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_sine_voice_pool_create(48000, 8, 2, NULL, &pool) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        pool == original &&
        portable_dsp_c_sine_voice_pool_render(pool, output, 8, 16, notes, 5) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_sine_voice_pool_render(pool, output, 8, 16, notes, 4) == PORTABLE_DSP_C_INVALID_ARGUMENT;
    for (size_t i = 0; i < 16; ++i) valid = valid && output[i] == 99;
    notes[3].frame_offset = 4;
    valid = valid &&
        portable_dsp_c_sine_voice_pool_render(pool, NULL, 0, 0, NULL, 0) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sine_voice_pool_render(pool, output, 8, 16, notes, 4) == PORTABLE_DSP_C_OK;
    const float expected[] = {0, 1, 0, -.5f, 0, .75f, 0, -.75f};
    for (size_t frame = 0; frame < 8; ++frame) {
        valid = valid && fabsf(output[2 * frame] - expected[frame]) < 1e-6f &&
            output[2 * frame] == output[2 * frame + 1];
    }
    valid = valid && portable_dsp_c_sine_voice_pool_reset(pool) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sine_voice_pool_render(pool, output, 8, 16, NULL, 0) == PORTABLE_DSP_C_OK;
    for (size_t i = 0; i < 16; ++i) valid = valid && output[i] == 0;
    notes[2].kind = PORTABLE_DSP_C_SINE_NOTE_CHOKE;
    notes[3].frame_offset = notes[2].frame_offset;
    valid = valid && portable_dsp_c_sine_voice_pool_render(pool, output, 8, 16, notes, 4) == PORTABLE_DSP_C_OK &&
        output[6] == -.25f && output[7] == -.25f;
    notes[2] = (portable_dsp_c_sine_event){1, PORTABLE_DSP_C_SINE_NOTE_GAIN, 10, 0, .125f};
    notes[3] = (portable_dsp_c_sine_event){3, PORTABLE_DSP_C_SINE_NOTE_OFF, 10, 0, 0};
    valid = valid && portable_dsp_c_sine_voice_pool_reset(pool) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sine_voice_pool_render(pool, output, 8, 16, notes, 4) == PORTABLE_DSP_C_OK &&
        output[2] == .625f && output[3] == .625f && output[6] == -.5625f && output[7] == -.5625f;
    notes[2] = (portable_dsp_c_sine_event){1, PORTABLE_DSP_C_SINE_NOTE_FREQUENCY, 10, 6000, 0};
    valid = valid && portable_dsp_c_sine_voice_pool_reset(pool) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sine_voice_pool_render(pool, output, 8, 16, notes, 3) == PORTABLE_DSP_C_OK &&
        output[2] == 1 && output[3] == 1 &&
        fabsf(output[4] - .3535534f) < 1e-6f && output[4] == output[5] && output[6] == -.5f && output[7] == -.5f;
    portable_dsp_c_sine_voice_pool_destroy(original);
    return valid;
}

static int check_sine_planar(void) {
    portable_dsp_c_sine_voice* voice = NULL;
    portable_dsp_c_sine_voice_pool* pool = NULL;
    const portable_dsp_c_sine_voice_pool_settings settings = {0, 0, 2, 2, 4096};
    const portable_dsp_c_sine_event notes[] = {
        {0, PORTABLE_DSP_C_SINE_NOTE_ON, 10, 12000, .5f},
        {0, PORTABLE_DSP_C_SINE_NOTE_ON, 20, 6000, .25f},
    };
    const portable_dsp_c_sine_event unknown = {0, UINT32_MAX, 20, 0, 0};
    float left[] = {99, 99, 99, 99};
    float right[] = {99, 99, 99};
    float* planes[] = {left, right};
    float* overlap[] = {left, left + 1};
    float full[12];
    float start[6];

    const int created =
        portable_dsp_c_sine_voice_create(48000, 6, 2, 0, 0, 2, &voice) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sine_voice_pool_create(48000, 6, 2, &settings, &pool) == PORTABLE_DSP_C_OK;
    int valid = created &&
        portable_dsp_c_sine_voice_render_planar(voice, planes, 3, 1, notes, 1) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_sine_voice_render_planar(voice, NULL, 0, 2, NULL, 0) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sine_voice_render_planar(voice, planes, 3, 2, notes, 1) == PORTABLE_DSP_C_OK &&
        left[0] == 0 && left[1] == .5f && fabsf(left[2]) < 1e-6f &&
        left[0] == right[0] && left[1] == right[1] && left[2] == right[2] &&
        portable_dsp_c_sine_voice_pool_render(pool, full, 6, 12, notes, 2) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sine_voice_pool_reset(pool) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_sine_voice_pool_render(pool, start, 3, 6, notes, 2) == PORTABLE_DSP_C_OK;
    for (size_t index = 0; index < 6; ++index) valid = valid && start[index] == full[index];
    for (size_t frame = 0; frame < 3; ++frame) left[frame] = right[frame] = 99;
    valid = valid &&
        portable_dsp_c_sine_voice_pool_render_planar(pool, overlap, 3, 2, NULL, 0) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_sine_voice_pool_render_planar(pool, planes, 3, 2, &unknown, 1) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT;
    for (size_t frame = 0; frame < 3; ++frame) valid = valid && left[frame] == 99 && right[frame] == 99;
    valid = valid && left[3] == 99;
    valid = valid &&
        portable_dsp_c_sine_voice_pool_render_planar(pool, planes, 3, 2, NULL, 0) == PORTABLE_DSP_C_OK;
    for (size_t frame = 0; frame < 3; ++frame) {
        valid = valid && left[frame] == full[2 * (frame + 3)] && right[frame] == full[2 * (frame + 3) + 1];
    }
    portable_dsp_c_sine_voice_pool_destroy(pool);
    portable_dsp_c_sine_voice_destroy(voice);
    return valid;
}

static int check_hard_clip(void) {
    float block[] = {-1, .25f, 1, INFINITY};
    if (portable_dsp_c_process_hard_clip(block, 4, 2, .5f, .5f) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        block[0] != -1 || block[1] != .25f || block[2] != 1 || !isinf(block[3])) return 0;
    block[3] = -.25f;
    if (portable_dsp_c_process_hard_clip(block, 4, 2, 0, 1) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        block[0] != -1 || block[3] != -.25f ||
        portable_dsp_c_process_hard_clip(NULL, 1, 2, .5f, 1) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_process_hard_clip(NULL, 0, 2, .5f, 1) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_process_hard_clip(block, 4, 2, .5f, .5f) != PORTABLE_DSP_C_OK) return 0;
    return block[0] == -.75f && block[1] == .375f && block[2] == .75f && block[3] == -.375f;
}

static int check_tanh_saturation(void) {
    float samples[] = {-.25f, .25f, INFINITY};
    if (portable_dsp_c_process_tanh_saturation(samples, 3, 2, .5f, .5f) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        samples[0] != -.25f || samples[1] != .25f || !isinf(samples[2]) ||
        portable_dsp_c_process_tanh_saturation(NULL, 0, 2, 0, .5f) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_process_tanh_saturation(NULL, 0, 2, .5f, .5f) != PORTABLE_DSP_C_OK) return 0;
    if (portable_dsp_c_process_tanh_saturation(samples, 2, 2, .5f, .5f) != PORTABLE_DSP_C_OK) return 0;
    return fabsf(samples[0] + .3153985f) < 1e-6f && fabsf(samples[1] - .3153985f) < 1e-6f;
}

static int check_high_pass_design(void) {
    portable_dsp_c_biquad_coefficients coefficients = {1, 2, 3, 4, 5};
    if (portable_dsp_c_design_first_order_high_pass(48000, 24000, &coefficients)
            != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        coefficients.b0 != 1 || coefficients.b1 != 2 || coefficients.b2 != 3 ||
        coefficients.a1 != 4 || coefficients.a2 != 5 ||
        portable_dsp_c_design_first_order_high_pass(48000, 12000, NULL)
            != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_design_first_order_high_pass(48000, 12000, &coefficients) != PORTABLE_DSP_C_OK) {
        return 0;
    }
    portable_dsp_c_biquad* filter = NULL;
    if (portable_dsp_c_biquad_create(48000, 2, 2, &coefficients, &filter) != PORTABLE_DSP_C_OK) {
        return 0;
    }
    float samples[] = {.25f, -.125f, .25f, -.125f};
    const int valid = portable_dsp_c_biquad_process(filter, samples, 1, 2) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_biquad_process(filter, samples + 2, 1, 2) == PORTABLE_DSP_C_OK &&
        fabsf(samples[0] - .125f) < 1e-7f && fabsf(samples[1] + .0625f) < 1e-7f &&
        fabsf(samples[2]) < 1e-7f && fabsf(samples[3]) < 1e-7f;
    portable_dsp_c_biquad_destroy(filter);
    return valid;
}

static int check_peaking_eq_design(void) {
    portable_dsp_c_biquad_coefficients coefficients = {1, 2, 3, 4, 5};
    if (portable_dsp_c_design_peaking_eq(48000, 1200, 0, 6, &coefficients) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        coefficients.b0 != 1 || coefficients.b1 != 2 || coefficients.b2 != 3 ||
        coefficients.a1 != 4 || coefficients.a2 != 5 ||
        portable_dsp_c_design_peaking_eq(48000, 1200, 1, 6, NULL) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_design_peaking_eq(48000, 1200, 1, 6, &coefficients) != PORTABLE_DSP_C_OK) {
        return 0;
    }
    portable_dsp_c_biquad* filter = NULL;
    if (portable_dsp_c_biquad_create(48000, 1, 1, &coefficients, &filter) != PORTABLE_DSP_C_OK) {
        return 0;
    }
    float sample = .25f;
    const int valid = portable_dsp_c_biquad_process(filter, &sample, 1, 1) == PORTABLE_DSP_C_OK && sample > .25f;
    portable_dsp_c_biquad_destroy(filter);
    return valid;
}

static int check_notch_design(void) {
    portable_dsp_c_biquad_coefficients coefficients = {1, 2, 3, 4, 5};
    return portable_dsp_c_design_notch(48000, 24000, 5, &coefficients) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
           coefficients.b0 == 1 && coefficients.b1 == 2 && coefficients.b2 == 3 &&
           coefficients.a1 == 4 && coefficients.a2 == 5 &&
           portable_dsp_c_design_notch(48000, 60, 5, NULL) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
           portable_dsp_c_design_notch(48000, 60, 5, &coefficients) == PORTABLE_DSP_C_OK &&
           coefficients.b0 > 0 && coefficients.b0 < 1 && coefficients.b0 == coefficients.b2;
}

static int check_band_pass_design(void) {
    portable_dsp_c_biquad_coefficients coefficients = {1, 2, 3, 4, 5};
    return portable_dsp_c_design_band_pass(48000, 24000, 5, &coefficients) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
           coefficients.b0 == 1 && coefficients.b1 == 2 && coefficients.b2 == 3 &&
           coefficients.a1 == 4 && coefficients.a2 == 5 &&
           portable_dsp_c_design_band_pass(48000, 1200, 5, NULL) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
           portable_dsp_c_design_band_pass(48000, 1200, 5, &coefficients) == PORTABLE_DSP_C_OK &&
           coefficients.b0 > 0 && coefficients.b1 == 0 && coefficients.b2 == -coefficients.b0;
}

static int check_shelf_design(int high_shelf) {
    int32_t (PORTABLE_DSP_C_CALL *design)(double, double, double, portable_dsp_c_biquad_coefficients*) =
        high_shelf ? portable_dsp_c_design_high_shelf : portable_dsp_c_design_low_shelf;
    portable_dsp_c_biquad_coefficients coefficients = {1, 2, 3, 4, 5};
    if (design(48000, 24000, 6, &coefficients) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        coefficients.b0 != 1 || coefficients.b1 != 2 || coefficients.b2 != 3 ||
        coefficients.a1 != 4 || coefficients.a2 != 5 ||
        design(48000, 1200, 6, NULL) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        design(48000, 1200, 6, &coefficients) != PORTABLE_DSP_C_OK) {
        return 0;
    }
    const double edge = high_shelf ? -1 : 1;
    const double gain = (coefficients.b0 + edge * coefficients.b1 + coefficients.b2) /
                        (1 + edge * coefficients.a1 + coefficients.a2);
    return fabs(gain - pow(10.0, 0.3)) < 1e-12;
}

static int check_gain_smoother(void) {
    portable_dsp_c_gain_smoother* gain = NULL;
    if (portable_dsp_c_gain_smoother_create(4, 0, 2, .75f, &gain) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_gain_smoother_create(4, 2, 5, .75f, &gain) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        portable_dsp_c_gain_smoother_create(4, 2, 2, NAN, &gain) != PORTABLE_DSP_C_INVALID_ARGUMENT ||
        gain != NULL || portable_dsp_c_gain_smoother_create(4, 2, 2, .75f, &gain) != PORTABLE_DSP_C_OK) {
        portable_dsp_c_gain_smoother_destroy(gain);
        return 0;
    }
    float first[] = {1, -1, 1, -1};
    float next[] = {1, -1, 1, -1, 1, -1};
    float stepped[] = {1, -1, 1, -1};
    const portable_dsp_c_gain_event ramp = {1, .25f, 4};
    const portable_dsp_c_gain_event bad[] = {{0, .5f, 1}, {0, 1, 0}};
    const portable_dsp_c_gain_event step = {1, 1, 0};
    const int valid =
        portable_dsp_c_gain_smoother_process(gain, first, 2, 4, &ramp, 1) == PORTABLE_DSP_C_OK &&
        first[0] == .75f && first[1] == -.75f && first[2] == .625f && first[3] == -.625f &&
        portable_dsp_c_gain_smoother_process(gain, NULL, 0, 0, NULL, 0) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_gain_smoother_process(gain, next, 3, 5, NULL, 0) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_gain_smoother_process(gain, next, 3, 6, NULL, 1) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_gain_smoother_process(gain, next, 3, 6, bad, 2) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        next[0] == 1 && next[1] == -1 && next[2] == 1 && next[3] == -1 && next[4] == 1 && next[5] == -1 &&
        portable_dsp_c_gain_smoother_reset(gain, NAN) == PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_gain_smoother_process(gain, next, 3, 6, NULL, 0) == PORTABLE_DSP_C_OK &&
        next[0] == .5f && next[1] == -.5f && next[2] == .375f && next[3] == -.375f &&
        next[4] == .25f && next[5] == -.25f &&
        portable_dsp_c_gain_smoother_reset(gain, .5f) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_gain_smoother_process(gain, stepped, 2, 4, &step, 1) == PORTABLE_DSP_C_OK &&
        stepped[0] == .5f && stepped[1] == -.5f && stepped[2] == 1 && stepped[3] == -1;
    portable_dsp_c_gain_smoother_destroy(gain);
    portable_dsp_c_gain_smoother_destroy(NULL);
    return valid;
}

static int check_gain_smoother_planar(void) {
    portable_dsp_c_gain_smoother* gain = NULL;
    if (portable_dsp_c_gain_smoother_create(4, 2, 1, .75f, &gain) != PORTABLE_DSP_C_OK) return 0;
    const portable_dsp_c_gain_event ramp = {0, .25f, 4};
    float first[] = {1, -1, 1, -1};
    float left[] = {1, 1, 1};
    float right[] = {-1, -1};
    float wet_right[] = {8, 8};
    const float* inputs[] = {left, right};
    float* cross_channel[] = {right, wet_right};
    float* partial[] = {left + 1, wet_right};
    float* mixed[] = {left, wet_right};
    const int valid =
        portable_dsp_c_gain_smoother_process(gain, first, 2, 4, &ramp, 1) == PORTABLE_DSP_C_OK &&
        first[0] == .625f && first[1] == -.625f && first[2] == .5f && first[3] == -.5f &&
        portable_dsp_c_gain_smoother_process_planar(gain, NULL, NULL, 0, 2, NULL, 0) == PORTABLE_DSP_C_OK &&
        portable_dsp_c_gain_smoother_process_planar(gain, inputs, mixed, 2, 1, NULL, 0) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_gain_smoother_process_planar(gain, inputs, cross_channel, 2, 2, NULL, 0) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT &&
        portable_dsp_c_gain_smoother_process_planar(gain, inputs, partial, 2, 2, NULL, 0) ==
            PORTABLE_DSP_C_INVALID_ARGUMENT &&
        left[0] == 1 && left[1] == 1 && left[2] == 1 && right[0] == -1 && right[1] == -1 &&
        wet_right[0] == 8 && wet_right[1] == 8 &&
        portable_dsp_c_gain_smoother_process_planar(gain, inputs, mixed, 2, 2, NULL, 0) == PORTABLE_DSP_C_OK &&
        left[0] == .375f && left[1] == .25f && left[2] == 1 &&
        right[0] == -1 && right[1] == -1 && wet_right[0] == -.375f && wet_right[1] == -.25f;
    portable_dsp_c_gain_smoother_destroy(gain);
    return valid;
}

static int32_t process_prepared_chain(portable_dsp_c_gain_smoother* gain,
                                       portable_dsp_c_low_pass* filter, portable_dsp_c_delay* delay,
                                       float* const* output, size_t frames,
                                       const portable_dsp_c_gain_event* events, size_t event_count) {
    const float* input[chain_channels] = {output[0], output[1]};
    int32_t status = portable_dsp_c_gain_smoother_process_planar(gain, input, output, frames, chain_channels,
                                                               events, event_count);
    if (status == PORTABLE_DSP_C_OK)
        status = portable_dsp_c_low_pass_process_planar(filter, input, output, frames, chain_channels);
    if (status == PORTABLE_DSP_C_OK)
        status = portable_dsp_c_delay_process_planar(delay, input, output, frames, chain_channels);
    return status;
}

static int check_prepared_chain(unsigned rate, unsigned partition) {
    portable_dsp_c_gain_smoother* gain = NULL;
    portable_dsp_c_low_pass* filter = NULL;
    portable_dsp_c_delay* delay = NULL;
    float output[chain_channels][chain_frames], expected[chain_channels][chain_frames];
    const size_t capacity = partition < chain_step_count ? partition : chain_step_count;
    int passed = 0;

    if (portable_dsp_c_gain_smoother_create(partition, chain_channels, capacity, 1.0f, &gain) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_low_pass_create(rate, partition, chain_channels, rate / 4.0, &filter) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_delay_create(rate, partition, chain_channels, chain_delay_frames, &delay) != PORTABLE_DSP_C_OK)
        goto cleanup;

    fill_prepared_chain_fixture(output, expected);
    for (size_t offset = 0; offset < chain_frames; offset += partition) {
        const size_t remaining = chain_frames - offset;
        const size_t frames = remaining < partition ? remaining : partition;
        portable_dsp_c_gain_event events[chain_step_count];
        size_t event_count = 0;
        for (size_t event = 0; event < chain_step_count; ++event) {
            const size_t frame = chain_step_frames[event];
            if (frame >= offset && frame < offset + frames)
                events[event_count++] = (portable_dsp_c_gain_event){frame - offset, chain_step_gains[event], 0};
        }
        float* planes[chain_channels] = {output[0] + offset, output[1] + offset};
        if (process_prepared_chain(gain, filter, delay, planes, frames, events, event_count) != PORTABLE_DSP_C_OK)
            goto cleanup;
    }
    for (size_t channel = 0; channel < chain_channels; ++channel) {
        for (size_t frame = 0; frame < chain_frames; ++frame) {
            if (!(fabsf(output[channel][frame] - expected[channel][frame]) <= chain_tolerance)) {
                fprintf(stderr, "C ABI chain %u Hz block %u: channel %zu frame %zu differs.\n",
                        rate, partition, channel, frame);
                goto cleanup;
            }
        }
    }

    if (portable_dsp_c_gain_smoother_reset(gain, 1.0f) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_low_pass_reset(filter) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_delay_reset(delay) != PORTABLE_DSP_C_OK)
        goto cleanup;
    for (size_t frame = 0; frame <= chain_delay_frames; ++frame) {
        float silence[chain_channels] = {0};
        float* planes[chain_channels] = {&silence[0], &silence[1]};
        if (process_prepared_chain(gain, filter, delay, planes, 1, NULL, 0) != PORTABLE_DSP_C_OK ||
            silence[0] != 0 || silence[1] != 0)
            goto cleanup;
    }
    passed = 1;

cleanup:
    portable_dsp_c_delay_destroy(delay);
    portable_dsp_c_low_pass_destroy(filter);
    portable_dsp_c_gain_smoother_destroy(gain);
    return passed;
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
    if (!check_gain_smoother() || !check_gain_smoother_planar()) {
        fputs("Unexpected gain smoother output, routing or ramp state.\n", stderr);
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
    const int delayed = check_delay(delay) && check_delay_planar(delay);
    portable_dsp_c_delay_destroy(delay);
    portable_dsp_c_delay_destroy(NULL);
    if (!delayed) {
        fputs("Unexpected delay output or argument handling.\n", stderr);
        return 1;
    }
    if (!check_low_pass() || !check_planar_low_pass()) {
        fputs("Unexpected low-pass output or argument handling.\n", stderr);
        return 1;
    }
    if (!check_biquad() || !check_biquad_denominator() || !check_planar_biquad()) {
        fputs("Unexpected biquad output, status or history.\n", stderr);
        return 1;
    }
    if (!check_high_pass_design() || !check_peaking_eq_design() || !check_notch_design() ||
        !check_band_pass_design() || !check_shelf_design(0) || !check_shelf_design(1)) {
        fputs("Unexpected biquad design or output.\n", stderr);
        return 1;
    }
    if (!check_fir() || !check_planar_fir()) {
        fputs("Unexpected FIR output, status or history.\n", stderr);
        return 1;
    }
    if (!check_compressor() || !check_compressor_planar() || !check_compressor_sidechain() ||
        !check_compressor_sidechain_curve()) {
        fputs("Unexpected compressor output, status or history.\n", stderr);
        return 1;
    }
    if (!check_sample_peak_limiter()) {
        fputs("Unexpected sample-peak limiter output, status or gain history.\n", stderr);
        return 1;
    }
    if (!check_limiter_lookahead_budget() || !check_limiter_lookahead() || !check_planar_limiter()) {
        fputs("Unexpected lookahead limiter latency, tail or lifecycle.\n", stderr);
        return 1;
    }
    if (!check_limiter_short_lookahead()) {
        fputs("Unexpected lookahead limiter tail for input shorter than its latency.\n", stderr);
        return 1;
    }
    if (!check_sine_voice()) {
        fputs("Unexpected sine voice event handling, envelope or reset.\n", stderr);
        return 1;
    }
    if (!check_sine_voice_pool()) {
        fputs("Unexpected sine voice pool sample output, allocation or reset.\n", stderr);
        return 1;
    }
    if (!check_sine_planar()) {
        fputs("Unexpected planar sine output, channel routing or retained instrument state.\n", stderr);
        return 1;
    }
    for (size_t rate = 0; rate < sizeof chain_rates / sizeof chain_rates[0]; ++rate) {
        for (size_t block = 0; block < sizeof chain_partitions / sizeof chain_partitions[0]; ++block) {
            if (!check_prepared_chain(chain_rates[rate], chain_partitions[block])) {
                fprintf(stderr, "Prepared C ABI chain failed at %u Hz with blocks of %u frames.\n",
                        chain_rates[rate], chain_partitions[block]);
                return 1;
            }
        }
    }
    if (!check_hard_clip()) {
        fputs("Unexpected hard clip output or argument handling.\n", stderr);
        return 1;
    }
    if (!check_tanh_saturation()) {
        fputs("Unexpected tanh saturation output or argument handling.\n", stderr);
        return 1;
    }
    for (size_t index = 0; index < count; ++index) {
        printf("%g%c", stereo[index], index + 1 == count ? '\n' : ' ');
    }
    return 0;
}
