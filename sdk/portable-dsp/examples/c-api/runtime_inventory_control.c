/* SPDX-License-Identifier: MIT */
/* Independently loadable refusal fixtures. Processor calls must never follow discovery. */
#include <stddef.h>
#include <stdint.h>
#include <stdlib.h>

#if defined(_WIN32)
#define CONTROL_EXPORT __declspec(dllexport)
#define CONTROL_CALL __cdecl
#else
#define CONTROL_EXPORT __attribute__((visibility("default")))
#define CONTROL_CALL
#endif

CONTROL_EXPORT uint32_t CONTROL_CALL portable_dsp_c_abi_version(void) {
    return CONTROL_ABI;
}

#if CONTROL_ABI == 1
CONTROL_EXPORT const char* CONTROL_CALL portable_dsp_c_capability_id(size_t index) {
#if defined(CONTROL_DUPLICATE)
    return index < 2 ? "compressor-sidechain" : NULL;
#elif defined(CONTROL_MISSING_CAPABILITY)
    return index == 0 ? "compressor" : NULL;
#else
    return index == 0 ? "compressor-sidechain" : NULL;
#endif
}

/* The signatures mirror the installed ABI. These functions deliberately fail loudly if called. */
struct portable_dsp_c_compressor;
struct portable_dsp_c_compressor_settings;

CONTROL_EXPORT int32_t CONTROL_CALL portable_dsp_c_compressor_create(
    double rate, size_t maximum, size_t channels, const struct portable_dsp_c_compressor_settings* settings,
    struct portable_dsp_c_compressor** result) {
    (void)rate;
    (void)maximum;
    (void)channels;
    (void)settings;
    (void)result;
    abort();
}

CONTROL_EXPORT void CONTROL_CALL portable_dsp_c_compressor_destroy(struct portable_dsp_c_compressor* handle) {
    (void)handle;
    abort();
}

#if !defined(CONTROL_MISSING_EXPORT)
CONTROL_EXPORT int32_t CONTROL_CALL portable_dsp_c_compressor_process_sidechain(
    struct portable_dsp_c_compressor* handle, float* program, size_t frames, size_t program_samples,
    const float* detector, size_t detector_channels, size_t detector_samples) {
    (void)handle;
    (void)program;
    (void)frames;
    (void)program_samples;
    (void)detector;
    (void)detector_channels;
    (void)detector_samples;
    abort();
}
#endif
#endif
