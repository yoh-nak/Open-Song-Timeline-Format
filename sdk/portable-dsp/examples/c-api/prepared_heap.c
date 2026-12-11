/* SPDX-License-Identifier: MIT */
#include <portable_dsp/c_api.h>

#if !defined(_DEBUG) || !defined(_DLL)
#error Build this test and the installed DLL with the dynamic MSVC debug CRT.
#endif

#include <crtdbg.h>
#include <stdio.h>

static __declspec(thread) int observing;
static __declspec(thread) size_t allocations;
static __declspec(thread) size_t releases;

static int __cdecl observe(int operation, void* pointer, size_t size, int block,
                           long request, const unsigned char* file, int line) {
    (void)pointer;
    (void)size;
    (void)block;
    (void)request;
    (void)file;
    (void)line;
    if (observing) {
        if (operation == _HOOK_ALLOC || operation == _HOOK_REALLOC) ++allocations;
        if (operation == _HOOK_FREE) ++releases;
    }
    return 1;
}

static void begin_observation(void) {
    allocations = releases = 0;
    observing = 1;
}

static int check_block(const char* label, int32_t status) {
    observing = 0;
    if (status == PORTABLE_DSP_C_OK && allocations == 0 && releases == 0) return 1;
    fprintf(stderr, "%s: status=%d, CRT allocations/reallocations=%zu, CRT frees=%zu\n",
            label, (int)status, allocations, releases);
    return 0;
}

int main(void) {
    portable_dsp_c_delay* delay = NULL;
    portable_dsp_c_gain_smoother* gain = NULL;
    portable_dsp_c_fir* fir = NULL;
    portable_dsp_c_compressor* compressor = NULL;
    portable_dsp_c_sample_peak_limiter* limiter = NULL;
    portable_dsp_c_sine_voice_pool* pool = NULL;
    const double taps[] = {0.5, 0.25};
    const portable_dsp_c_gain_event ramp = {0, 0.5f, 4};
    const portable_dsp_c_compressor_settings settings = {-12.0, 2.0, 0.0, 1, 1, 0.0};
    const portable_dsp_c_compressor_curve_event curve = {1, -18.0, 3.0};
    const portable_dsp_c_sine_voice_pool_settings pool_settings = {0, 0, 2, 4, 4096};
    const portable_dsp_c_sine_event notes[] = {
        {0, PORTABLE_DSP_C_SINE_NOTE_ON, 10, 12000, 0.5f},
        {0, PORTABLE_DSP_C_SINE_NOTE_ON, 20, 6000, 0.25f},
    };
    const portable_dsp_c_sine_event changes[] = {
        {0, PORTABLE_DSP_C_SINE_NOTE_CHOKE, 10, 0, 0},
        {0, PORTABLE_DSP_C_SINE_NOTE_ON, 30, 12000, 0.5f},
        {1, PORTABLE_DSP_C_SINE_NOTE_GAIN, 20, 0, 0.125f},
        {2, PORTABLE_DSP_C_SINE_NOTE_FREQUENCY, 30, 6000, 0},
    };
    float interleaved[] = {1, -1, 1, -1, 1, -1, 1, -1};
    float left[] = {0.5f, 0.5f, 0.5f, 0.5f};
    float right[] = {-0.5f, -0.5f, -0.5f, -0.5f};
    const float key[] = {1, 1, 1, 1};
    const float* const input[] = {left, right};
    const float* const detector[] = {key};
    float* const output[] = {left, right};
    size_t written = 0;
    int passed = 0;

    const _CRT_ALLOC_HOOK previous = _CrtSetAllocHook(observe);
    begin_observation();
    const int32_t created = portable_dsp_c_delay_create(48000, 4, 2, 1, &delay);
    observing = 0;
    if (created != PORTABLE_DSP_C_OK || allocations == 0) {
        fputs("The probe did not observe the DLL preparing delay storage.\n", stderr);
        goto cleanup;
    }
    if (portable_dsp_c_gain_smoother_create(4, 2, 1, 1, &gain) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_fir_create(48000, 4, 2, taps, 2, &fir) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_compressor_create_with_curve(48000, 4, 2, 1, &settings, &compressor) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_sample_peak_limiter_create_lookahead(48000, 4, 2, 0, 1, 2, 4096, &limiter) != PORTABLE_DSP_C_OK ||
        portable_dsp_c_sine_voice_pool_create(48000, 4, 2, &pool_settings, &pool) != PORTABLE_DSP_C_OK) {
        fputs("Could not prepare the processor handles.\n", stderr);
        goto cleanup;
    }
    begin_observation();
    if (!check_block("delay interleaved", portable_dsp_c_delay_process(delay, interleaved, 4, 8))) goto cleanup;
    begin_observation();
    if (!check_block("gain ramp", portable_dsp_c_gain_smoother_process(gain, interleaved, 4, 8, &ramp, 1))) goto cleanup;
    begin_observation();
    if (!check_block("FIR planar", portable_dsp_c_fir_process_planar(fir, input, output, 4, 2))) goto cleanup;
    begin_observation();
    if (!check_block("sidechain curve", portable_dsp_c_compressor_process_sidechain_curve_planar(
            compressor, input, output, 4, 2, detector, 1, &curve, 1))) goto cleanup;
    begin_observation();
    if (!check_block("lookahead limiter", portable_dsp_c_sample_peak_limiter_process_planar(
            limiter, input, output, 4, 2))) goto cleanup;
    begin_observation();
    if (!check_block("limiter drain", portable_dsp_c_sample_peak_limiter_drain_planar(limiter, output, 4, 2, &written)) ||
        written != 2) goto cleanup;
    begin_observation();
    if (!check_block("sine voice pool planar", portable_dsp_c_sine_voice_pool_render_planar(
            pool, output, 4, 2, notes, 2))) goto cleanup;
    begin_observation();
    if (!check_block("sine voice pool interleaved", portable_dsp_c_sine_voice_pool_render(
            pool, interleaved, 4, 8, changes, 4))) goto cleanup;
    passed = 1;

cleanup:
    portable_dsp_c_sine_voice_pool_destroy(pool);
    portable_dsp_c_sample_peak_limiter_destroy(limiter);
    portable_dsp_c_compressor_destroy(compressor);
    portable_dsp_c_fir_destroy(fir);
    portable_dsp_c_gain_smoother_destroy(gain);
    begin_observation();
    portable_dsp_c_delay_destroy(delay);
    observing = 0;
    if (releases == 0) {
        fputs("The probe did not observe the DLL releasing delay storage.\n", stderr);
        passed = 0;
    }
    _CrtSetAllocHook(previous);
    return passed ? 0 : 1;
}
