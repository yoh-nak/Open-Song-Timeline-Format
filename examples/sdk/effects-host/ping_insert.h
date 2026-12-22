// SPDX-License-Identifier: MIT
#ifndef OSTF_EXAMPLE_PING_INSERT_H
#define OSTF_EXAMPLE_PING_INSERT_H
#include <portable_dsp/c_api.h>
#ifdef __cplusplus
extern "C" {
#endif

/* Example host state, not an SDK export. One owner, no concurrent calls.
   Create, reset and destroy off the audio thread. */
typedef struct ping_insert ping_insert;
int32_t ping_create(unsigned hz, size_t maximum, ping_insert **out);
int32_t ping_reset(ping_insert *s);
/* Host-owned parameter targets only. Never serialize the raw struct or handles.
   Read on the processing owner between calls. Restore while stopped, clearing
   echo history and applying both targets immediately. */
typedef struct ping_settings {
    float wet;
    int bypass;
} ping_settings;
int32_t ping_get_settings(const ping_insert *s, ping_settings *out);
int32_t ping_restore_stopped(ping_insert *s, ping_settings settings);
/* Audio owner, between calls. Split at the desired frame. 64 frames end to
   end, reversible, with the delay and wet automation running underneath. */
int32_t ping_set_bypass(ping_insert *s, int bypass);
void ping_destroy(ping_insert *s);
/* In-place interleaved stereo. At most 16 ordered wet events per block.
   Supply normalized samples. On an internal failure discard the block and
   stop processing until reset. Invalid arguments leave audio and state intact. */
int32_t ping_process(ping_insert *s, float *audio, size_t frames, size_t samples,
                     const portable_dsp_c_gain_event *events, size_t count);
/* Two planes, each with frames floats. Each output may replace its own
   input exactly. No other output overlap. Keep pointer arrays separate
   from audio. Layout may change between blocks without resetting history. */
int32_t ping_process_planar(ping_insert *s, const float *const *inputs,
                            float *const *outputs, size_t frames, size_t channels,
                            const portable_dsp_c_gain_event *events, size_t count);
/* Host packet up to 65536 frames, at most one wet event per frame.
   Keep ordered packet-relative events separate from audio. Split before
   event 17 or at the prepared maximum after validating the entire packet. */
/* Interleaved in place, samples == 2*frames. Same packet rules as planar. */
int32_t ping_process_packet(ping_insert *s, float *audio, size_t frames, size_t samples,
                            const portable_dsp_c_gain_event *events, size_t count);
int32_t ping_process_planar_packet(ping_insert *s, const float *const *inputs,
                                   float *const *outputs, size_t frames, size_t channels,
                                   const portable_dsp_c_gain_event *events, size_t count);
/* Stopped transport only. Supply two distinct, identically prepared instances,
   retained stereo PCM and all strictly ordered absolute wet events in [0,target).
   On success active is ready for target. On failure active is unchanged.
   Spare is scratch on either outcome. No other call may run concurrently. */
int32_t ping_seek_stopped(ping_insert *active, ping_insert *spare,
                          const float *const *inputs, size_t length, size_t target,
                          const portable_dsp_c_gain_event *events, size_t count);
#ifdef __cplusplus
}
#endif
#endif
