/* SPDX-License-Identifier: MIT */
#ifndef PORTABLE_DSP_C_API_H
#define PORTABLE_DSP_C_API_H

#include <stddef.h>
#include <stdint.h>

#if defined(_WIN32)
#  if defined(PORTABLE_DSP_C_BUILDING_LIBRARY)
#    define PORTABLE_DSP_C_API __declspec(dllexport)
#  else
#    define PORTABLE_DSP_C_API __declspec(dllimport)
#  endif
#  define PORTABLE_DSP_C_CALL __cdecl
#else
#  if defined(__GNUC__) || defined(__clang__)
#    define PORTABLE_DSP_C_API __attribute__((visibility("default")))
#  else
#    define PORTABLE_DSP_C_API
#  endif
#  define PORTABLE_DSP_C_CALL
#endif

#ifdef __cplusplus
extern "C" {
#endif

/* Preview ABI. Check the loaded library against the header before processing. */
#define PORTABLE_DSP_C_ABI_VERSION UINT32_C(1)
#define PORTABLE_DSP_C_OK INT32_C(0)
#define PORTABLE_DSP_C_INVALID_ARGUMENT INT32_C(1)

PORTABLE_DSP_C_API uint32_t PORTABLE_DSP_C_CALL portable_dsp_c_abi_version(void);

/* Scale sample_count caller-owned Float32 samples in place. A zero count
   permits a null pointer. A null nonempty buffer or a non-finite gain returns
   INVALID_ARGUMENT before writing. Supply finite samples and a gain that
   keeps the output finite. The function does not allocate or clip. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_gain(
    float* samples, size_t sample_count, float linear_gain);

#ifdef __cplusplus
}
#endif

#endif
