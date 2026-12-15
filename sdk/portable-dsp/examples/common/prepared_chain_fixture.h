/* SPDX-License-Identifier: MIT */
#ifndef PORTABLE_DSP_EXAMPLE_PREPARED_CHAIN_FIXTURE_H
#define PORTABLE_DSP_EXAMPLE_PREPARED_CHAIN_FIXTURE_H

#include <math.h>
#include <stddef.h>

enum { chain_frames = 16, chain_channels = 2, chain_delay_frames = 3, chain_step_count = 2 };

static const unsigned chain_rates[] = {44100, 48000, 96000};
static const unsigned chain_partitions[] = {1, 3, 7, 16};
static const size_t chain_step_frames[chain_step_count] = {2, 9};
static const float chain_step_gains[chain_step_count] = {0.5f, 0.25f};
static const float chain_tolerance = 2e-7f;

static inline void fill_prepared_chain_input(float input[chain_channels][chain_frames]) {
    for (size_t frame = 0; frame < chain_frames; ++frame) {
        input[0][frame] = frame < 12 ? (float)((frame % 5) + 1) / 8.0f : 0.0f;
        input[1][frame] = frame < 12 ? -(float)((frame % 3) + 1) / 16.0f : 0.0f;
    }
}

static inline void fill_prepared_chain_fixture(float input[chain_channels][chain_frames],
                                               float expected[chain_channels][chain_frames]) {
    // At cutoff Fs/4 the one-pole coefficient is sqrt(3) - 1.
    const double alpha = sqrt(3.0) - 1.0;
    fill_prepared_chain_input(input);
    for (size_t channel = 0; channel < chain_channels; ++channel) {
        double filtered = 0;
        for (size_t frame = 0; frame < chain_delay_frames; ++frame)
            expected[channel][frame] = 0.0f;
        for (size_t frame = 0; frame + chain_delay_frames < chain_frames; ++frame) {
            const double gain = frame < chain_step_frames[0] ? 1.0 :
                frame < chain_step_frames[1] ? chain_step_gains[0] : chain_step_gains[1];
            filtered += alpha * (gain * input[channel][frame] - filtered);
            expected[channel][frame + chain_delay_frames] = (float)filtered;
        }
    }
}

#endif
