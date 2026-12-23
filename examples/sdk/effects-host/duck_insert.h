// SPDX-License-Identifier: MIT
#ifndef OSTF_EXAMPLE_DUCK_INSERT_H
#define OSTF_EXAMPLE_DUCK_INSERT_H
#include <portable_dsp/c_api.h>
#ifdef __cplusplus
extern "C" {
#endif
typedef struct duck_insert duck_insert;
/* One owner. Create, reset and destroy off the audio thread. Reset clears
   the envelope, retains the latest curve and snaps to the mix target. */
int32_t duck_create(unsigned hz, size_t maximum,
                    const portable_dsp_c_compressor_settings *settings,
                    float mix, duck_insert **out);
/* Optional linked-gain probe, before makeup and dry/wet mixing.
   Read on the processing owner between calls. Copy the result to the host
   for display. Linear 1 means no reduction. Zero frames means no reading. */
typedef struct duck_meter {
    size_t frames;
    float minimum_gain, final_gain;
    float input_peak[2], output_peak[2];
} duck_meter;
int32_t duck_create_metered(unsigned hz, size_t maximum,
                            const portable_dsp_c_compressor_settings *settings,
                            float mix, duck_insert **out);
int32_t duck_read_meter(const duck_insert *s, duck_meter *out);
void duck_destroy(duck_insert *s);
int32_t duck_reset(duck_insert *s);
/* DCK1 parameter targets only. Save between calls on the processing owner
   into exactly 56 caller-owned bytes. Persist them outside the callback.
   Restore only while stopped, at the same rate. Success clears history
   and applies the mix immediately. Failure preserves the live instance. */
enum { DUCK_SETTINGS_BYTES = 56 };
int32_t duck_save_settings(const duck_insert *s, uint8_t *data, size_t bytes);
int32_t duck_restore_stopped(duck_insert *s, const uint8_t *data, size_t bytes);
/* Audio owner between blocks. 0 = dry bypass, 1 = fully compressed.
   A new target ramps from the current mix over 64 samples. */
int32_t duck_set_mix(duck_insert *s, float mix);
/* Stereo Float32 planes. Outputs may replace their own inputs exactly.
   Use NULL/0 for self detection or 1/2 separate read-only key planes.
   Up to one ordered threshold/ratio event per frame. On error, output,
   envelope, curve and mix progression are unchanged. Keep all pointer
   arrays and event storage separate from audio. */
int32_t duck_process(duck_insert *s, const float *const *in, float *const *out,
                     size_t frames, const float *const *key, size_t key_channels,
                     const portable_dsp_c_compressor_curve_event *events, size_t count);
/* In-place LRLR stereo, samples = 2*frames. Use NULL/0/0 for self,
   or a disjoint mono or LRLR key with key_samples = frames*key_channels.
   Same event, error and state contract as duck_process. Switch layouts
   between blocks without resetting the envelope or mix ramp. */
int32_t duck_process_interleaved(duck_insert *s, float *audio, size_t frames, size_t samples,
                                 const float *key, size_t key_channels, size_t key_samples,
                                 const portable_dsp_c_compressor_curve_event *events, size_t count);
#ifdef __cplusplus
}
#endif
#endif
