/* SPDX-License-Identifier: MIT */
#ifndef PORTABLE_DSP_EXAMPLE_PREPARED_CHAIN_CHECK_H
#define PORTABLE_DSP_EXAMPLE_PREPARED_CHAIN_CHECK_H

#include <portable_dsp/c_api.h>
#include "../common/prepared_chain_fixture.h"

#include <stdio.h>

typedef int (*prepared_chain_observer)(portable_dsp_c_gain_smoother*, portable_dsp_c_low_pass*,
                                      portable_dsp_c_delay*, float* const*, size_t,
                                      const portable_dsp_c_gain_event*, size_t);

static inline int32_t process_prepared_chain(portable_dsp_c_gain_smoother* gain,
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

static inline int check_prepared_chain(unsigned rate, unsigned partition, prepared_chain_observer process) {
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
            if (frame >= offset && frame < offset + frames) {
                const portable_dsp_c_gain_event value = {frame - offset, chain_step_gains[event], 0};
                events[event_count++] = value;
            }
        }
        float* planes[chain_channels] = {output[0] + offset, output[1] + offset};
        if (!process(gain, filter, delay, planes, frames, events, event_count))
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
        if (!process(gain, filter, delay, planes, 1, NULL, 0) ||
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

static inline int check_prepared_chain_cases(prepared_chain_observer process) {
    for (size_t rate = 0; rate < sizeof chain_rates / sizeof chain_rates[0]; ++rate) {
        for (size_t block = 0; block < sizeof chain_partitions / sizeof chain_partitions[0]; ++block) {
            if (!check_prepared_chain(chain_rates[rate], chain_partitions[block], process)) {
                fprintf(stderr, "Prepared C ABI chain failed at %u Hz with blocks of %u frames.\n",
                        chain_rates[rate], chain_partitions[block]);
                return 0;
            }
        }
    }
    return 1;
}

#endif
