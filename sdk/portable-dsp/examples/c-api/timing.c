/* SPDX-License-Identifier: MIT */
#ifndef _WIN32
#define _POSIX_C_SOURCE 200809L
#endif

#include <portable_dsp/c_api.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#ifdef _WIN32
#define WIN32_LEAN_AND_MEAN
#include <windows.h>

static double now_seconds(void) {
    LARGE_INTEGER ticks;
    static LARGE_INTEGER frequency;
    if (frequency.QuadPart == 0 && !QueryPerformanceFrequency(&frequency)) return -1;
    return QueryPerformanceCounter(&ticks) ? (double)ticks.QuadPart / (double)frequency.QuadPart : -1;
}
#else
#include <time.h>

static double now_seconds(void) {
    struct timespec stamp;
    if (clock_gettime(CLOCK_MONOTONIC, &stamp) != 0) return -1;
    return (double)stamp.tv_sec + (double)stamp.tv_nsec / 1e9;
}
#endif

enum { rate = 48000, warmup_blocks = 128, measured_blocks = 20000, max_frames = 1024 };

static int compare_time(const void* left, const void* right) {
    const double a = *(const double*)left, b = *(const double*)right;
    return (a > b) - (a < b);
}

static int benchmark(size_t frames) {
    const double taps[] = {0.5, 0.25, 0.125, 0.125};
    const portable_dsp_c_compressor_settings settings = {-24, 2, 0, 2, 128, 0};
    portable_dsp_c_fir* fir = NULL;
    portable_dsp_c_compressor* compressor = NULL;
    portable_dsp_c_sample_peak_limiter* limiter = NULL;
    float left[max_frames], right[max_frames], key[max_frames];
    const float* const program[] = {left, right};
    const float* const detector[] = {key};
    float* const output[] = {left, right};
    double durations[measured_blocks];
    const double period_us = 1e6 * (double)frames / rate;
    size_t over_period = 0;
    int passed = 0;

    if (portable_dsp_c_fir_create(rate, frames, 2, taps, 4, &fir) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_compressor_create_with_curve(rate, frames, 2, 1, &settings, &compressor) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_sample_peak_limiter_create_lookahead(rate, frames, 2, -6, 128, 32, 65536, &limiter)
            != PORTABLE_DSP_C_OK) goto cleanup;

    for (size_t block = 0; block < warmup_blocks + measured_blocks; ++block) {
        for (size_t frame = 0; frame < frames; ++frame) {
            left[frame] = (frame % 31 < 15) ? 0.75f : -0.75f;
            right[frame] = -left[frame];
            key[frame] = (frame % 67 < 33) ? 0.5f : 0.125f;
        }
        const portable_dsp_c_compressor_curve_event event = {frames / 2, block % 2 ? -18.0 : -24.0, 3};
        const double begin = now_seconds();
        if (portable_dsp_c_fir_process_planar(fir, program, output, frames, 2) != PORTABLE_DSP_C_OK ||
            portable_dsp_c_compressor_process_sidechain_curve_planar(
                compressor, program, output, frames, 2, detector, 1, &event, 1) != PORTABLE_DSP_C_OK ||
            portable_dsp_c_sample_peak_limiter_process_planar(limiter, program, output, frames, 2)
                != PORTABLE_DSP_C_OK) goto cleanup;
        const double end = now_seconds();
        if (begin < 0 || end < begin) goto cleanup;
        if (block >= warmup_blocks) {
            const double elapsed = (end - begin) * 1e6;
            durations[block - warmup_blocks] = elapsed;
            if (elapsed > period_us) ++over_period;
        }
    }

    float peak = 0;
    for (size_t frame = 0; frame < frames; ++frame) {
        const float sample = fabsf(left[frame]);
        if (!isfinite(sample) || left[frame] != -right[frame] || sample > 0.502f) goto cleanup;
        if (sample > peak) peak = sample;
    }
    if (peak == 0) goto cleanup;

    qsort(durations, measured_blocks, sizeof durations[0], compare_time);
    const double median = (durations[measured_blocks / 2 - 1] + durations[measured_blocks / 2]) / 2;
    printf("%zu,%d,%d,%d,%.3f,%.3f,%.3f,%.3f,%.3f,%zu\n", frames, rate, warmup_blocks, measured_blocks,
           period_us, median, durations[measured_blocks * 95 / 100 - 1],
           durations[measured_blocks * 99 / 100 - 1], durations[measured_blocks - 1], over_period);
    passed = 1;

cleanup:
    portable_dsp_c_sample_peak_limiter_destroy(limiter);
    portable_dsp_c_compressor_destroy(compressor);
    portable_dsp_c_fir_destroy(fir);
    if (!passed) fprintf(stderr, "Could not measure a valid %zu-frame block.\n", frames);
    return passed;
}

int main(void) {
    if (portable_dsp_c_abi_version() != PORTABLE_DSP_C_ABI_VERSION) return 1;
    puts("frames,sample_rate_hz,warmup_blocks,measured_blocks,period_us,median_us,p95_us,p99_us,max_us,over_period");
    return benchmark(64) && benchmark(256) && benchmark(max_frames) ? 0 : 1;
}
