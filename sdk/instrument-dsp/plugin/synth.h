#ifndef OSTF_SYNTH_H
#define OSTF_SYNTH_H
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif
#if defined(OSTF_SYNTH_STATIC)
#define SYN_API
#elif defined(_WIN32) && defined(OSTF_SYNTH_BUILD)
#define SYN_API __declspec(dllexport)
#elif defined(_WIN32)
#define SYN_API __declspec(dllimport)
#else
#define SYN_API
#endif

typedef struct ostf_synth ostf_synth;
enum { SYN_SAW, SYN_FM, SYN_TABLE, SYN_STRING };
enum { SYN_OK, SYN_ARGUMENT, SYN_FULL, SYN_MIDI, SYN_UNMAPPED };
typedef struct { uint32_t frame; uint8_t status, a, b, reserved; } synth_event;
/* Control thread only. The initial patch is bank 0 program 0 (saw).
   A table is exactly 1024 finite samples in [-1,1], copied on registration. */
SYN_API ostf_synth *ostf_synth_create(uint32_t rate, uint32_t voices);
SYN_API void ostf_synth_destroy(ostf_synth *s);
SYN_API int ostf_synth_patch(ostf_synth *s, uint32_t bank, uint32_t program,
                             uint32_t engine, const float *table);
/* Serialize all calls. Reset retains patches. Events are relative to this block.
   Since 0.28.0-rc.2, CC74 brightness and CC72 release accept 0..127 per
   channel, default 64. Ramps start on the event frame and last ceil(rate/200)
   frames. Reset restores both defaults. Since rc.3, status 0xEn
   uses a=LSB and b=MSB for pitch bend (0..16383, center 8192, +/-2 semitones).
   Same ramp length. Reset centers all channels. Since rc.7, CC66 rising to >=64 latches down
   voices per channel until <64. Reset clears both pedals. Event layout unchanged. */
SYN_API void ostf_synth_reset(ostf_synth *s);
SYN_API int ostf_synth_process(ostf_synth *s, float *left, float *right,
    uint32_t frames, const synth_event *events, uint32_t count);
#ifdef __cplusplus
}
#endif
#endif
