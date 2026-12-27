// SPDX-License-Identifier: MIT
#pragma once
#include <clap/clap.h>

// Example only. All strings are borrowed NUL-terminated UTF-8 during select.
// The host authenticates the explicit singer/bank version and supplies the rows.
#define OSTF_LIVE_FORMANTS_V1 "org.ostf.example.live-formants/1"
typedef struct ostf_live_vowel {
    const char *ipa;
    int32_t hz[3];
} ostf_live_vowel_t;
typedef struct ostf_live_bank {
    const char *singer, *singer_version, *bank, *bank_version;
    double scale, slope;
    const ostf_live_vowel_t *rows;
    uint32_t count;
    const char *ipa[16]; // MIDI channels 1..16
} ostf_live_bank_t;
typedef struct ostf_live_formants {
    // Main thread, deactivated. A rejection keeps the previous selection.
    bool (CLAP_ABI *select)(const clap_plugin_t *,const ostf_live_bank_t *);
    // Audio thread, after process: rejected out-of-bank note-ons in that block.
    uint32_t (CLAP_ABI *outside_keys)(const clap_plugin_t *);
} ostf_live_formants_t;

// Independent example extension. No change to the bank selection table.
#define OSTF_LIVE_LYRICS_V1 "org.ostf.example.live-lyrics/1"
typedef struct ostf_live_unit {
    uint32_t key; // MIDI 36..96
    const char *text, *reading, *language; // null reading uses text
    const char *onset, *nucleus; // explicit IPA tokens or both null
    int32_t pickup; // -1 automatic, otherwise 48 kHz source frames
    uint32_t seed;
    uint32_t gate_frames; // planned note length at 48 kHz for automatic pickup
} ostf_live_unit_t;
enum ostf_live_issue {
    OSTF_LIVE_OK, OSTF_LIVE_ARGUMENT, OSTF_LIVE_ACTIVE, OSTF_LIVE_LIMIT,
    OSTF_LIVE_LANGUAGE, OSTF_LIVE_READING, OSTF_LIVE_SEQUENCE, OSTF_LIVE_ONSET,
    OSTF_LIVE_NUCLEUS, OSTF_LIVE_MISSING, OSTF_LIVE_TIMING, OSTF_LIVE_KEY, OSTF_LIVE_INTERNAL
};
typedef struct ostf_live_progress {
    uint32_t next, mismatched, exhausted; // zero-based cursor and last-block counts
} ostf_live_progress_t;
typedef struct ostf_live_lyrics {
    // Main, inactive. Channels 1..16. Strings borrowed only during preparation.
    // count=0 clears this channel. failed receives UINT32_MAX for non-row errors.
    uint32_t (CLAP_ABI *prepare)(const clap_plugin_t *,uint32_t channel,
        const ostf_live_unit_t *,uint32_t count,uint32_t *failed);
    // Main, inactive. UINT32_MAX for a missing row.
    uint32_t (CLAP_ABI *pickup)(const clap_plugin_t *,uint32_t channel,uint32_t index);
    // Audio thread after process, false for invalid channel/output.
    bool (CLAP_ABI *progress)(const clap_plugin_t *,uint32_t channel,ostf_live_progress_t *);
} ostf_live_lyrics_t;

// Trusted host supplies one pre-tuned OSTFPCM1 packet per lyric unit.
// Metadata is a binding check, not authentication. All pointers borrowed only
// during prepare. The selected bank is independent of live-formants/1.
#define OSTF_LIVE_RECORDINGS_V1 "org.ostf.example.live-recordings/1"
typedef struct ostf_live_identity {
    const char *singer, *singer_version, *bank, *bank_version;
} ostf_live_identity_t;
typedef struct ostf_live_recording {
    ostf_live_identity_t identity;
    const char *language, *onset, *nucleus; // explicit IPA, null onset for V
    uint32_t key, vowel, end, pre, overlap; // key MIDI, markers at 48 kHz
    const uint8_t *packet;
    uint32_t bytes;
} ostf_live_recording_t;
enum ostf_recording_issue {
    OSTF_RECORDING_IDENTITY=100, OSTF_RECORDING_PHONE, OSTF_RECORDING_PACKET
};
typedef struct ostf_live_recordings {
    // Main thread, inactive. Same status and row index as live-lyrics/1,
    // plus ostf_recording_issue. Clear via live-lyrics/1 prepare with count 0.
    uint32_t (CLAP_ABI *prepare)(const clap_plugin_t *,uint32_t channel,
        const ostf_live_identity_t *,const ostf_live_unit_t *,
        const ostf_live_recording_t *,uint32_t count,uint32_t *failed);
} ostf_live_recordings_t;

// Optional two-program MIDI mapping, opt-in per channel. Main thread while
// inactive: register the base line first. Exactly one source per alternate.
// Programs 0 and 1 use the same note cursor. A replacement base clears 1.
#define OSTF_LIVE_PROGRAMS_V1 "org.ostf.example.live-programs/1"
typedef struct ostf_live_programs {
    uint32_t (CLAP_ABI *prepare)(const clap_plugin_t *,uint32_t channel,
        const ostf_live_unit_t *,uint32_t count,const ostf_live_bank_t *synth,
        const ostf_live_identity_t *id,const ostf_live_recording_t *packets,uint32_t *failed);
    // Main thread, inactive. Program 1 pickup at 48 kHz, UINT32_MAX if absent.
    uint32_t (CLAP_ABI *pickup)(const clap_plugin_t *,uint32_t channel,uint32_t index);
    // Audio thread after process. Selected program and last-block rejected requests.
    bool (CLAP_ABI *status)(const clap_plugin_t *,uint32_t channel,
                            uint32_t *program,uint32_t *rejected);
} ostf_live_programs_t;

// Optional example extension. Audio thread only, between process calls within
// one activation. The host labels the NEXT sample and versions its MIDI input.
// Never persist a token or use it after destruction of the issuing instance.
#define OSTF_LIVE_SEEK_V1 "org.ostf.example.live-seek/1"
#define OSTF_LIVE_SEEK_SLOTS 8
typedef struct ostf_live_position {
    uint32_t next[16], program[16]; // zero-based per-channel cursors and programs
} ostf_live_position_t;
typedef struct ostf_live_checkpoint {
    const clap_plugin_t *owner;
    uint64_t generation;
    uint32_t slot;
} ostf_live_checkpoint_t;
typedef struct ostf_live_seek {
    // Cold seek: end all notes and reset controllers, then install all cursors.
    bool (CLAP_ABI *position)(const clap_plugin_t *,const ostf_live_position_t *);
    // Warm seek: save/restore controller, audio and selection state together.
    bool (CLAP_ABI *capture)(const clap_plugin_t *,uint32_t slot,uint64_t revision,
                             int64_t frame,ostf_live_checkpoint_t *);
    bool (CLAP_ABI *restore)(const clap_plugin_t *,const ostf_live_checkpoint_t *,
                             uint64_t revision,int64_t frame);
} ostf_live_seek_t;

// Optional channel-wide breath lane. Main thread, deactivated only.
// Copy a dry, zero-origin OSTFPCM1 packet (48 kHz mono PCM16, <=10 s).
// MIDI channels 1..16. CC20 inhale, CC21 exhale. Null + 0 unbinds one CC.
// Positive values retrigger with linear level, zero fades the shared lane.
// The host verifies provenance and avoids duplicating breaths baked into audio.
#define OSTF_LIVE_BREATHS_V1 "org.ostf.example.live-breaths/1"
typedef struct ostf_live_breaths {
    bool (CLAP_ABI *bind)(const clap_plugin_t *,uint32_t channel,uint32_t cc,
                          const uint8_t *packet,uint32_t bytes);
} ostf_live_breaths_t;

// Optional example extension. Main thread, inactive. Install after preparing
// programs. Both directions are replaced together. Null + zero means absent.
// First successful bind clears channel-wide bindings and enables strict mode
// on this channel for BOTH programs. No fallback. Clear before using v1 bind.
#define OSTF_LIVE_PROGRAM_BREATHS_V1 "org.ostf.example.live-program-breaths/1"
typedef struct ostf_live_program_breaths {
    bool (CLAP_ABI *bind)(const clap_plugin_t *,uint32_t channel,uint32_t program,
                          const uint8_t *inhale,uint32_t in_bytes,
                          const uint8_t *exhale,uint32_t out_bytes);
    bool (CLAP_ABI *clear)(const clap_plugin_t *,uint32_t channel);
    // Audio thread after process. Missing positive triggers in this block:
    // bit (2 * program + direction), inhale=0, exhale=1. UINT32_MAX on error.
    uint32_t (CLAP_ABI *missing)(const clap_plugin_t *,uint32_t channel);
} ostf_live_program_breaths_t;

// Inactive host setup. Bit 0 means MIDI channel 1. Opted-in channels
// retain the current breath on a program change until stop or packet end.
// Read on the host worker. The mask is fixed through activation.
#define OSTF_LIVE_BREATH_CARRY_V1 "org.ostf.example.live-breath-carry/1"
typedef struct ostf_live_breath_carry {
    bool (CLAP_ABI *set)(const clap_plugin_t*,uint16_t mask);
    uint16_t (CLAP_ABI *read)(const clap_plugin_t*);
} ostf_live_breath_carry_t;

// Optional read-only view of one activation. Audio thread between calls.
// No borrowed PCM. Re-read after each activation. Zero = unbound,
// UINT32_MAX = unavailable program. Index by channel-1, program, CC-20.
#define OSTF_LIVE_BREATH_INFO_V1 "org.ostf.example.live-breath-info/1"
typedef struct ostf_live_breath_info {
    uint32_t rate;
    uint32_t frames48[16][2][2];
} ostf_live_breath_info_t;
typedef struct ostf_live_breath_query {
    bool (CLAP_ABI *read)(const clap_plugin_t *,ostf_live_breath_info_t *);
} ostf_live_breath_query_t;

// Main thread, inactive. Exact nonempty UTF-8 identifiers, no normalization.
// check and pin return 0 on match, otherwise a mismatch mask or one error.
// pin copies a matching requirement and rechecks it on every activation until
// unpin, replacement by pin or state load, or destruction. A failed pin
// keeps the previous requirement. Always handle the result before activating.
#define OSTF_LIVE_VOICE_MATCH_V1 "org.ostf.example.live-voice-match/1"
enum ostf_live_voice_kind { OSTF_VOICE_SYNTH=1, OSTF_VOICE_RECORDED=2 };
enum ostf_live_voice_result {
    OSTF_VOICE_SINGER=1, OSTF_VOICE_SINGER_VERSION=2,
    OSTF_VOICE_BANK=4, OSTF_VOICE_BANK_VERSION=8, OSTF_VOICE_KIND=16,
    OSTF_VOICE_ABSENT=32, OSTF_VOICE_ARGUMENT=64,
    OSTF_VOICE_ACTIVE=128, OSTF_VOICE_INTERNAL=256
};
typedef struct ostf_live_voice_match {
    uint32_t (CLAP_ABI *check)(const clap_plugin_t *,uint32_t channel,uint32_t program,
                               uint32_t kind,const ostf_live_identity_t *expected);
    uint32_t (CLAP_ABI *pin)(const clap_plugin_t *,uint32_t channel,uint32_t program,
                             uint32_t kind,const ostf_live_identity_t *expected);
    bool (CLAP_ABI *unpin)(const clap_plugin_t *,uint32_t channel,uint32_t program);
} ostf_live_voice_match_t;

// Offline on an exclusively owned active instance. Ordered, borrowed fields
// for exact comparison within this extension version, never a saved project.
// Row UINT32_MAX denotes a program. The receiver must copy before returning.
#define OSTF_LIVE_RESOURCES_V1 "org.ostf.example.live-resources/1"
enum ostf_live_resource_field {
    OSTF_RESOURCE_ID=1, OSTF_RESOURCE_BANK, OSTF_RESOURCE_PHONE,
    OSTF_RESOURCE_RECORDING, OSTF_RESOURCE_INHALE, OSTF_RESOURCE_EXHALE
};
typedef bool (CLAP_ABI *ostf_live_receive_t)(void*,uint32_t channel,uint32_t program,
    uint32_t row,uint32_t field,const void* data,uint32_t bytes);
typedef struct ostf_live_resources {
    bool (CLAP_ABI *visit)(const clap_plugin_t*,void*,ostf_live_receive_t);
} ostf_live_resources_t;

// Active instance, exclusive offline access. Copy names before deactivation.
// A missing program returns count=0. All pickup and gate lengths are at 48 kHz.
#define OSTF_LIVE_ROUTING_V1 "org.ostf.example.live-routing/1"
typedef struct ostf_live_route {
    ostf_live_identity_t identity;
    uint32_t kind,count,breaths; // bit 0 inhale, bit 1 exhale
} ostf_live_route_t;
typedef struct ostf_live_route_row {
    uint32_t key,pickup48,gate48;
    bool continuation;
} ostf_live_route_row_t;
typedef struct ostf_live_routing {
    bool (CLAP_ABI *describe)(const clap_plugin_t*,uint32_t channel,uint32_t program,
                              ostf_live_route_t*);
    bool (CLAP_ABI *row)(const clap_plugin_t*,uint32_t channel,uint32_t program,
                         uint32_t index,ostf_live_route_row_t*);
} ostf_live_routing_t;

// Active offline snapshot companion. The row carries the preceding
// closure's optional recording window. Zero times mean no fricative.
#define OSTF_LIVE_CLOSURE_ROUTES_V1 "org.ostf.example.live-closure-routes/1"
typedef struct ostf_live_closure_routes {
    bool (CLAP_ABI *row)(const clap_plugin_t*,uint32_t channel,uint32_t program,
                         uint32_t index,bool* enabled,uint32_t* begin48,uint32_t* end48);
} ostf_live_closure_routes_t;

// Optional companion to clap.state. Main thread, inactive. Read explicit pins
// after load to resolve external banks before activation. Returns source kind,
// 0 for unpinned or UINT32_MAX on error. Borrowed strings expire on the next
// successful pin, unpin, load or destruction. Never use IDs as file paths.
#define OSTF_LIVE_VOICE_REQUIREMENTS_V1 "org.ostf.example.live-voice-requirements/1"
typedef struct ostf_live_voice_requirements {
    uint32_t (CLAP_ABI *read)(const clap_plugin_t *,uint32_t channel,uint32_t program,
                              ostf_live_identity_t *out);
} ostf_live_voice_requirements_t;

// Optional CC22 per channel. Main thread while inactive. Positive MIDI key
// 36..96 continues the held note with the next same-key lyric in its original
// program. Rejections leave the cursor intact. Default off. Re-enable after
// project reload. Query last-block counts on the audio thread after process.
#define OSTF_LIVE_ARTICULATION_V1 "org.ostf.example.live-articulation/1"
typedef struct ostf_live_articulation {
    bool (CLAP_ABI *enable)(const clap_plugin_t *,uint32_t channel,bool enabled);
    bool (CLAP_ABI *status)(const clap_plugin_t *,uint32_t channel,
                            uint32_t *accepted,uint32_t *rejected);
} ostf_live_articulation_t;

// Optional CC24 with the held key as value. No lyric row is consumed.
// Same channel, activation and last-block status rules as articulation.
// Optional live MIDI routing. Configure while inactive. Reapply after
// loading a project. Read rejected attacks after each processed block.
// Query on the worker, including before activation. Absent means single line.
#define OSTF_LIVE_KEY_MODE_V1 "org.ostf.example.live-key-mode/1"
typedef struct ostf_live_key_mode {
    bool (CLAP_ABI *polyphonic)(const clap_plugin_t*);
} ostf_live_key_mode_t;

#define OSTF_LIVE_POLYPHONY_V1 "org.ostf.example.live-polyphony/1"
typedef struct ostf_live_polyphony {
    bool (CLAP_ABI *enable)(const clap_plugin_t*,bool);
    bool (CLAP_ABI *rejected)(const clap_plugin_t*,uint32_t*);
} ostf_live_polyphony_t;

// Live MIDI only, after enabling polyphony and before activation.
// Last processed block. Channel is 1..16, or zero when count is zero.
// Worker query. Older implementations without this capability cannot
// promise deterministic lane reuse for prepared scores.
#define OSTF_LIVE_REPLACEMENT_MODE_V1 "org.ostf.example.live-replacement-mode/1"
typedef struct ostf_live_replacement_mode {
    bool (CLAP_ABI *enabled)(const clap_plugin_t*);
} ostf_live_replacement_mode_t;

#define OSTF_LIVE_REPLACEMENT_V1 "org.ostf.example.live-replacement/1"
typedef struct ostf_live_replacement {
    bool (CLAP_ABI *enable)(const clap_plugin_t*,bool);
    bool (CLAP_ABI *read)(const clap_plugin_t*,uint32_t* count,uint32_t* channel,uint32_t* key);
} ostf_live_replacement_t;

#define OSTF_LIVE_CLOSURE_V1 "org.ostf.example.live-closure/1"
typedef ostf_live_articulation_t ostf_live_closure_t;

// Inactive recorded row. Replace the CV with one finite voiced stop.
// The host retains these markers for recall. Reprepare the row to undo.
#define OSTF_LIVE_STOP_V1 "org.ostf.example.live-stop/1"
typedef struct ostf_live_stop {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t *,uint32_t channel,uint32_t program,
        uint32_t row,const char* onset,uint32_t begin48,uint32_t end48,uint32_t frames48);
} ostf_live_stop_t;

// Explicit synthetic program only. Row seed and vowel context select the
// generated burst. No implicit fallback when a recording is missing.
#define OSTF_LIVE_SYNTH_STOP_V1 "org.ostf.example.live-synth-stop/1"
typedef struct ostf_live_synth_stop {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t *,uint32_t channel,uint32_t program,
        uint32_t row,const char* onset,uint32_t frames48);
} ostf_live_synth_stop_t;

// Inactive synthetic program only. Bind a sustained m, n or ŋ to an
// explicit IPA ɴ carrier row. Re-prepare the line to remove the binding.
#define OSTF_LIVE_NASAL_V1 "org.ostf.example.live-nasal/1"
typedef struct ostf_live_nasal {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t *,uint32_t channel,uint32_t program,
        uint32_t row,const char* phone);
} ostf_live_nasal_t;

// Same carrier. Isolated IPA ð dʒ l ɹ v w j z ʒ, no vowel.
#define OSTF_LIVE_VOICED_V1 "org.ostf.example.live-voiced/1"
typedef struct ostf_live_voiced {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t *,uint32_t channel,uint32_t program,
        uint32_t row,const char* phone);
} ostf_live_voiced_t;

// Inactive. Select a recorded window or explicitly request a generated
// unvoiced consonant (both markers zero). Separate MIDI note, no loop.
#define OSTF_LIVE_UNVOICED_V1 "org.ostf.example.live-unvoiced/1"
typedef struct ostf_live_unvoiced {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t *,uint32_t channel,uint32_t program,
        uint32_t row,const char* onset,bool generated,uint32_t begin48,uint32_t end48,uint32_t frames48);
} ostf_live_unvoiced_t;

// Inactive. Bind an isolated, host-verified fricative window of the next
// recorded row to the closure immediately before it. Times are packet frames.
#define OSTF_LIVE_FRICATIVE_V1 "org.ostf.example.live-fricative/1"
typedef struct ostf_live_fricative {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t*,uint32_t channel,uint32_t program,
                            uint32_t row,uint32_t begin48,uint32_t end48);
} ostf_live_fricative_t;

// Main thread inactive, channels 1..16, duration in 48 kHz frames (0..4800).
// Default off. Host restores configuration. Query between audio blocks only.
// False for absent or released keys. Remaining duration uses HOST frames.
#define OSTF_LIVE_GLIDE_V1 "org.ostf.example.live-glide/1"
typedef struct ostf_live_glide {
    bool (CLAP_ABI *set)(const clap_plugin_t *,uint32_t channel,uint32_t frames48);
    bool (CLAP_ABI *pitch)(const clap_plugin_t *,uint32_t channel,double *midi,uint32_t *remaining);
} ostf_live_glide_t;

// Optional policy for live-glide/1. Inactive main thread, all times at 48 kHz.
// Gaps 0..4800 inclusive, zero disables. Known gates <= short_gate use
// short_gap. Divisor 1..64 caps duration at gate/divisor, zero disables cap.
// All zeros restore held-only behavior. Host restores before activation.
#define OSTF_LIVE_PHRASING_V1 "org.ostf.example.live-phrasing/1"
typedef struct ostf_live_phrasing {
    bool (CLAP_ABI *set)(const clap_plugin_t *,uint32_t channel,uint32_t gap,
                         uint32_t short_gate,uint32_t short_gap,uint32_t divisor);
} ostf_live_phrasing_t;

// Main thread, inactive. One attack per prepared lyric row, channel 1..16,
// program 0/1, zero-based row. Signed cents return to zero over frames48.
// (0,0) restores automatic behavior. Reapply after replacing a lyric line.
#define OSTF_LIVE_ENTRY_V1 "org.ostf.example.live-entry/1"
typedef struct ostf_live_entry {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t *,uint32_t channel,uint32_t program,
                             uint32_t row,int32_t cents,uint32_t frames48);
} ostf_live_entry_t;

// Same table, explicitly select /2 to defer the curve until the first vowel
// source frame. Recorded packets retain pre for scheduling, vowel for pitch.
// /1 remains available and continues to reject pickups.
#define OSTF_LIVE_ENTRY_V2 "org.ostf.example.live-entry/2"

// Inactive host, after lyric preparation. Positions in host frames from
// note-on. Gate [begin,end), points may include end. Data copied on success.
#define OSTF_LIVE_PITCH_V1 "org.ostf.example.live-pitch/1"
typedef struct ostf_live_point { uint32_t frame; double cents; } ostf_live_point_t;
typedef struct ostf_live_pitch {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t *,uint32_t channel,uint32_t program,
        uint32_t row,uint32_t rate,uint32_t begin,uint32_t end,bool linear,
        const ostf_live_point_t *points,uint32_t count);
} ostf_live_pitch_t;

// Inactive only. One half-open interval in frames from the row attack.
// Zero rate, begin, end and intensity clear it.
// Inactive, zero-based row, 48 kHz frames from packet attack.
// kind 0 clears (both times zero), 1 unstressed, 2 primary, 3 secondary.
#define OSTF_LIVE_STRESS_V1 "org.ostf.example.live-stress/1"
typedef struct ostf_live_stress {
    uint32_t (*set)(const clap_plugin_t*,uint32_t channel,uint32_t program,uint32_t row,
                    uint32_t kind,uint32_t begin48,uint32_t duration48);
} ostf_live_stress_t;

// Same table as STRESS_V1. Set the second vowel of a two-row nucleus.
// Both rows use the same full duration. Dispatch the second with CC22.
#define OSTF_LIVE_STRESS_JOIN_V1 "org.ostf.example.live-stress-join/1"

// Opt-in after KEY_MAP_V1. CC102..109 select a prepared group for the
// next attacks. CC110..117 also change a held single-row phone. Row index
// = (CC - first controller in the family) * 128 + value. Channel-local.
#define OSTF_LIVE_KEY_CHOICES_V1 "org.ostf.example.live-key-choices/1"
typedef struct ostf_live_key_choices {
    uint32_t (CLAP_ABI *enable)(const clap_plugin_t*,uint32_t channel,bool enabled);
} ostf_live_key_choices_t;

// Same table. CC110..117 may replace a pending group with another group
// or a single phone. The first row must support held articulation.
// V1 retains its single-phone restriction. Enable only one version.
#define OSTF_LIVE_KEY_CHOICES_V2 "org.ostf.example.live-key-choices/2"

// Same table. A finite consonant head retriggers the still-held key at
// its original velocity. The following vowel needs an armed attack.
#define OSTF_LIVE_KEY_CHOICES_V3 "org.ostf.example.live-key-choices/3"

// Same table. A head with entry, pitch, accent or gain controls starts
// a fresh expressive attack at the change frame on the original held lane.
#define OSTF_LIVE_KEY_CHOICES_V4 "org.ostf.example.live-key-choices/4"

// Inactive opt-in. Index each program by its original MIDI keys. One
// attack row or armed group per key. Do not combine with keyboard/1.
#define OSTF_LIVE_KEY_MAP_V1 "org.ostf.example.live-key-map/1"
typedef struct ostf_live_key_map {
    uint32_t (CLAP_ABI *enable)(const clap_plugin_t*,uint32_t channel,bool enabled);
} ostf_live_key_map_t;

// Inactive setup, 1-based channel. Inclusive synthetic keyboard range
// 36..96 or (0,0) for strict score keys. Activation builds both programs
// within 1024 total row/key pairs. Recorded banks require strict keys.
#define OSTF_LIVE_KEYBOARD_V1 "org.ostf.example.live-keyboard/1"
typedef struct ostf_live_keyboard {
    uint32_t (CLAP_ABI *range)(const clap_plugin_t*,uint32_t channel,uint32_t low,uint32_t high);
} ostf_live_keyboard_t;

// Optional inactive MIDI setup. Delays are measured from the previous
// row in host frames. The first row must be an attack at delay zero.
#define OSTF_LIVE_MIDI_RUN_V1 "org.ostf.example.live-midi-run/1"
typedef struct ostf_live_transition { uint32_t delay; bool attack; } ostf_live_transition_t;
typedef struct ostf_live_midi_run {
    uint32_t (CLAP_ABI *wheel)(const clap_plugin_t*,uint32_t channel,float range,bool symmetric);
    uint32_t (CLAP_ABI *arm)(const clap_plugin_t*,uint32_t channel,uint32_t program,
        uint32_t first,uint32_t rate,const ostf_live_transition_t* steps,uint32_t count);
} ostf_live_midi_run_t;

// Linear gain on attacks. Reuse the first attack for subsequent finite boundaries.
#define OSTF_LIVE_NOTE_LEVEL_V1 "org.ostf.example.live-note-level/1"
typedef struct ostf_live_gain_point { uint32_t frame; double gain; } ostf_live_gain_point_t;
typedef struct ostf_live_note_level {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t*,uint32_t channel,uint32_t program,
        uint32_t row,uint32_t rate,const ostf_live_gain_point_t* points,uint32_t count);
    uint32_t (CLAP_ABI *resume)(const clap_plugin_t*,uint32_t channel,uint32_t program,
        uint32_t row,uint32_t source_row,uint32_t elapsed);
} ostf_live_note_level_t;

// Attack: absolute note-relative envelope and elapsed host frames.
// CC22: all zero parameters to explicitly permit layered stress.
#define OSTF_LIVE_NOTE_ACCENT_V1 "org.ostf.example.live-note-accent/1"
typedef struct ostf_live_note_accent {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t*,uint32_t channel,uint32_t program,
        uint32_t row,uint32_t rate,uint32_t begin,uint32_t end,double intensity,uint32_t elapsed);
} ostf_live_note_accent_t;

// Same set table as /1. Also accepts prepared recordings. Accent and
// elapsed are in host frames from attack, independent of the recording's
// 48 kHz pickup and vowel markers. Use ENTRY_V2 for delayed entry pitch.
#define OSTF_LIVE_NOTE_ACCENT_V2 "org.ostf.example.live-note-accent/2"

#define OSTF_LIVE_ACCENT_V1 "org.ostf.example.live-accent/1"
typedef struct ostf_live_accent {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t *,uint32_t channel,uint32_t program,
        uint32_t row,uint32_t rate,uint32_t begin,uint32_t end,double intensity);
} ostf_live_accent_t;

// Optional, inactive only. Copy up to eight release edits, oldest first.
// All positions are host frames from the note trigger, including pickup.
#define OSTF_LIVE_ACCENT_EDITS_V1 "org.ostf.example.live-accent-edits/1"
typedef struct ostf_live_accent_edit {
    uint32_t cut,previous_end;
} ostf_live_accent_edit_t;
typedef struct ostf_live_accent_edits {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t *,uint32_t channel,uint32_t program,
        uint32_t row,uint32_t rate,uint32_t begin,uint32_t end,double intensity,
        const ostf_live_accent_edit_t *edits,uint32_t count);
} ostf_live_accent_edits_t;

// Opt in after pitch/accent preparation, inactive only. Example CC23 maps
// 0..127 to 0..1 over 15 ms per channel. Unmarked rows retain authored data.
#define OSTF_LIVE_DEPTH_V1 "org.ostf.example.live-depth/1"
typedef struct ostf_live_depth {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t *,uint32_t channel,uint32_t program,
        uint32_t row,bool scale_curve,bool scale_accent);
} ostf_live_depth_t;

// Opt in each participating recorded vowel after loading its row.
// Only prefix-free, sustained rows. Reapply after restoring a bank.
#define OSTF_LIVE_PHASE_V1 "org.ostf.example.live-phase/1"
typedef struct ostf_live_phase {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t *,uint32_t channel,uint32_t program,
        uint32_t row,bool enabled);
} ostf_live_phase_t;

// Inactive worker preparation for a recorded row. Rebind after row replacement.
#define OSTF_LIVE_SPECTRUM_V1 "org.ostf.example.live-spectrum/1"
typedef struct ostf_live_spectrum {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t *,uint32_t channel,uint32_t program,
        uint32_t row,bool enabled);
} ostf_live_spectrum_t;
// Same set() contract, opt-in cycle interpolation for sustained pitch.
#define OSTF_LIVE_SPECTRUM_V2 "org.ostf.example.live-spectrum/2"
// Same set() contract, also interpolate envelopes along linear cents curves.
#define OSTF_LIVE_SPECTRUM_V3 "org.ostf.example.live-spectrum/3"

// Total gate from attack in 48 kHz source frames. Use mode 1 (direct),
// 2 (cached) or 3 (tracking). Zero duration restores native spectral timing.
#define OSTF_LIVE_SUSTAIN_V1 "org.ostf.example.live-sustain/1"
typedef struct ostf_live_sustain {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t*,uint32_t channel,uint32_t program,
                             uint32_t row,uint32_t mode,uint32_t gate48);
} ostf_live_sustain_t;

// Open-ended keyboard sustain. Same mode codes. Half-time from the end
// of the prefix crossfade in 48 kHz frames (>=480). Use V1 gate=0 to reset.
#define OSTF_LIVE_HOLD_V1 "org.ostf.example.live-hold/1"
typedef struct ostf_live_hold {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t*,uint32_t channel,uint32_t program,
                             uint32_t row,uint32_t mode,uint32_t half48);
} ostf_live_hold_t;

// Supply a stable vowel marker in the same 48 kHz packet as the recorded
// row. Mode 1/2/3. Both duration fields zero keep native speed.
#define OSTF_LIVE_OPENING_V1 "org.ostf.example.live-opening/1"
typedef struct ostf_live_opening {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t*,uint32_t channel,uint32_t program,
                             uint32_t row,uint32_t mode,uint32_t stable48,
                             uint32_t gate48,uint32_t half48);
} ostf_live_opening_t;

// Pin the final spectral envelope independently of loop markers.
// Packet offsets are absolute 48 kHz frames, stable48 < last48 < end.
#define OSTF_LIVE_OPENING_V2 "org.ostf.example.live-opening/2"
typedef struct ostf_live_opening_v2 {
    uint32_t (CLAP_ABI *set)(const clap_plugin_t*,uint32_t channel,uint32_t program,
                             uint32_t row,uint32_t mode,uint32_t stable48,
                             uint32_t gate48,uint32_t half48,uint32_t last48);
} ostf_live_opening_v2_t;
