// SPDX-License-Identifier: MIT
#ifndef OSTF_EXAMPLE_PEAK_INSERT_H
#define OSTF_EXAMPLE_PEAK_INSERT_H
#include <portable_dsp/c_api.h>
#ifdef __cplusplus
extern "C" {
#endif

typedef struct peak_insert peak_insert;
/* PKL1 parameter snapshot, little endian. Save between calls on the
   processing owner. Create a fresh instance off audio in a separate output
   slot at the saved sample rate. Host chooses block and memory budgets.
   Ramps recall their targets. No audio, meter or transport history. */
#define PEAK_SETTINGS_BYTES 48
int32_t peak_save_settings(const peak_insert *s, uint8_t *data, size_t bytes);
int32_t peak_create_from_settings(unsigned hz, size_t maximum, size_t history_bytes,
                                  const uint8_t *data, size_t bytes, peak_insert **out);
/* Processing owner between calls. Require identical prepared settings
   and bypass capability. Keep histories. Trim and bypass use their normal
   fades. cap_frames=0 switches the final cap immediately. A positive
   duration requires active caps on both sides. Failure changes nothing. */
int32_t peak_apply_settings(peak_insert *s, const uint8_t *data, size_t bytes,
                            uint32_t cap_frames);
/* Optional statistics for the final cap, after the bypass blend.
   Processing owner only. Read after each nonempty process/drain before
   the next one. Linear absolute stereo maxima, minimum shared gain.
   Initial enable, disable and reset clear the snapshot (gain 1).
   Failed/empty calls preserve it. Tail padding is excluded. */
typedef struct peak_output_meter {
    size_t frames, limited_frames;
    float before_peak, after_peak;
    double min_gain;
} peak_output_meter;
int32_t peak_enable_output_meter(peak_insert *s, int enabled);
int32_t peak_read_output_meter(const peak_insert *s, peak_output_meter *out);
/* One owner. Prepare, reset and destroy off audio. Maximum 1..65536.
   Trim is linear 0..4. The history budget applies only to lookahead. */
int32_t peak_create(unsigned hz, size_t maximum, double ceiling_db,
                    size_t release_frames, size_t lookahead, size_t history_bytes,
                    float trim, peak_insert **out);
/* Optional latency-matched bypass. History budget includes 2 floats per
   lookahead frame for the untrimmed path. Starts fully limited. */
int32_t peak_create_bypassable(unsigned hz, size_t maximum, double ceiling_db,
                               size_t release_frames, size_t lookahead, size_t history_bytes,
                               float trim, peak_insert **out);
/* Between blocks on the processing owner. 1 = untrimmed dry, 0 = limited.
   Reversible 64-output-frame fade. Dry content can exceed the ceiling.
   Reset clears both histories and snaps to the selected endpoint. */
int32_t peak_set_bypass(peak_insert *s, int bypass);
/* Optional stereo-linked sample cap after bypass, including drain. Linear
   0..1, zero mutes. Off by default. Update between calls on the processing
   owner. Effective next output frame, retained across reset, no smoothing. */
int32_t peak_set_output_limit(peak_insert *s, float limit);
/* Requires an active cap. Interpolate from the last cap over frames>0
   output frames including drain. A downward ramp permits peaks above the
   target until completion. Set immediately for hard limits. Reset snaps
   to the target. Retargeting restarts from the last applied value. */
int32_t peak_ramp_output_limit(peak_insert *s, float target, uint32_t frames);
int32_t peak_clear_output_limit(peak_insert *s);
void peak_destroy(peak_insert *s);
int32_t peak_latency(const peak_insert *s, size_t *frames);
int32_t peak_reset(peak_insert *s, float trim);
/* Processing owner at a discontinuity before new input. Discard wet and
   dry delay, release, drain and meter history. Preserve trim, bypass and
   cap ramps. Work scales with lookahead. Reject without changes when the
   prepared lookahead exceeds the caller's frame budget. */
int32_t peak_discard_history(peak_insert *s, size_t max_lookahead_frames);
/* Replace history with exactly one lookahead of read-only input, oldest
   first. The supplied length is the work bound. Hold the current trim and
   freeze automation during priming. No meter reading or output is emitted.
   Zero delay with zero frames discards history. */
int32_t peak_prime_history(peak_insert *s, const float *left, const float *right, size_t frames);
int32_t peak_prime_history_lr(peak_insert *s, const float *lr, size_t frames, size_t samples);
/* Supply the actual linear input trim (0..4) for each history frame.
   One shared stereo gain per frame, count==frames. The dry delay holds
   untrimmed input. Live controls and ramp cursors remain unchanged. */
int32_t peak_prime_trim(peak_insert *s, const float *left, const float *right,
                        size_t frames, const float *trims, size_t count);
int32_t peak_prime_trim_lr(peak_insert *s, const float *lr, size_t frames, size_t samples,
                           const float *trims, size_t count);
/* Replay from a fresh release state through the frame before resuming.
   Same gain and ownership rules as peak_prime_trim, but lookahead <= frames
   <= budget. Earlier peaks contribute to release. O(frames), no output.
   Prefer a prepared spare instance off audio for long intervals. */
int32_t peak_replay(peak_insert *s, const float *left, const float *right, size_t frames,
                    const float *trims, size_t count, size_t budget);
int32_t peak_replay_lr(peak_insert *s, const float *lr, size_t frames, size_t samples,
                       const float *trims, size_t count, size_t budget);
/* Between blocks. Reach the new trim in 64 frames, including the next one. */
int32_t peak_set_trim(peak_insert *s, float trim);
/* Stereo Float32 in place. Disjoint planes or LRLR with exactly 2*n samples.
   Invalid input preserves audio, trim ramp and limiter history. */
int32_t peak_process(peak_insert *s, float *left, float *right, size_t n);
int32_t peak_process_lr(peak_insert *s, float *lr, size_t n, size_t samples);
/* Borrow an immutable array disjoint from audio for this call only.
   Strictly increasing output offsets < n. Zero duration sets a cap,
   positive duration ramps from an already active cap. Invalid lists
   leave audio and state untouched. NULL is allowed for zero count. */
typedef struct peak_limit_event {
    size_t offset;
    float target;
    uint32_t frames;
} peak_limit_event;
int32_t peak_process_events(peak_insert *s, float *left, float *right, size_t n,
                            const peak_limit_event *events, size_t count);
int32_t peak_process_events_lr(peak_insert *s, float *lr, size_t n, size_t samples,
                               const peak_limit_event *events, size_t count);
/* Absolute input gains, one pair per frame, finite linear 0..4.
   Replaces shared trim for this call. Its ramp still advances in process.
   Borrow immutable pairs disjoint from audio. Same cap events as above.
   Replay freezes controls and uses the same frame budget as peak_replay. */
typedef struct peak_trim_pair { float left, right; } peak_trim_pair;
int32_t peak_process_pairs(peak_insert *s, float *left, float *right, size_t n,
                           const peak_trim_pair *pairs, size_t length,
                           const peak_limit_event *events, size_t count);
int32_t peak_replay_pairs(peak_insert *s, const float *left, const float *right, size_t n,
                          const peak_trim_pair *pairs, size_t length, size_t budget);
int32_t peak_process_pairs_lr(peak_insert *s, float *lr, size_t n, size_t samples,
                           const peak_trim_pair *pairs, size_t length,
                           const peak_limit_event *events, size_t count);
int32_t peak_replay_pairs_lr(peak_insert *s, const float *lr, size_t n, size_t samples,
                          const peak_trim_pair *pairs, size_t length, size_t budget);
/* Absolute stereo input gains in [0,4]. Borrow disjoint read-only changes
   with strictly increasing input offsets < n. Zero duration sets immediately.
   A ramp starts on the event frame from the last applied pair. Continue with
   these calls even without changes. Other nonempty process calls replace
   the ramp with their last input gains. Reset starts both at shared trim.
   Replay and drain freeze it. PKL1 does not include this automation. */
typedef struct peak_trim_event {
    size_t offset;
    peak_trim_pair target;
    uint32_t frames;
} peak_trim_event;
int32_t peak_process_trim_events(peak_insert *s, float *left, float *right, size_t n,
                                 const peak_trim_event *changes, size_t length,
                                 const peak_limit_event *events, size_t count);
int32_t peak_process_trim_events_lr(peak_insert *s, float *lr, size_t n, size_t samples,
                                    const peak_trim_event *changes, size_t length,
                                    const peak_limit_event *events, size_t count);
/* Drain the delayed output in either layout. Stop on zero written with
   positive capacity. Reset before resuming after a nonempty drain. */
int32_t peak_drain(peak_insert *s, float *left, float *right, size_t capacity, size_t *written);
int32_t peak_drain_lr(peak_insert *s, float *lr, size_t capacity, size_t samples, size_t *written);
/* Fill the unused suffix of a host packet after the last input.
   On success write delayed audio first, then silence to capacity.
   written counts delayed frames only. Keep it separate from audio.
   On failure leave the entire destination and written unchanged. */
int32_t peak_fill_tail(peak_insert *s, float *left, float *right, size_t capacity, size_t *written);
int32_t peak_fill_tail_lr(peak_insert *s, float *lr, size_t capacity, size_t samples, size_t *written);
/* Same event rules as process, relative to this call's capacity.
   Validate the entire list before draining. Only offsets below *written
   take effect. Padding never advances ramps. Keep written disjoint from
   the list and audio. The drain variants leave the unused suffix intact. */
int32_t peak_drain_events(peak_insert *s, float *left, float *right, size_t capacity, size_t *written,
                          const peak_limit_event *events, size_t count);
int32_t peak_drain_events_lr(peak_insert *s, float *lr, size_t capacity, size_t samples, size_t *written,
                             const peak_limit_event *events, size_t count);
int32_t peak_fill_tail_events(peak_insert *s, float *left, float *right, size_t capacity, size_t *written,
                              const peak_limit_event *events, size_t count);
int32_t peak_fill_tail_events_lr(peak_insert *s, float *lr, size_t capacity, size_t samples, size_t *written,
                                 const peak_limit_event *events, size_t count);
#ifdef __cplusplus
}
#endif
#endif
