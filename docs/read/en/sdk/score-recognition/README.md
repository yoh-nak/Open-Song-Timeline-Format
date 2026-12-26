# Score recognition · experimental JSON interface 0.1

[![English](../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/score-recognition/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/score-recognition/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/score-recognition/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../sdk/score-recognition/README.md)


[Two PDF readers and verification](../../examples/sdk/score-recognition/README.md)

A host can review one monophonic page with any local or external recognizer and stage a new Core 6.0.0 score. This source-tree Python CLI has no PDF parser dependency. No installed SDK declarations or format versions change. The host selects the engine and passes original PDF bytes plus the request object separately. No engine code is loaded by the bridge. Keep the source bytes, raw result, corrections and approval together outside Core.

## Wire contract

Run Python on [bridge.py](../../../../../sdk/score-recognition/bridge.py) with the following positional arguments. Each file after BARS is UTF-8 JSON without duplicate keys, at most 256 KiB. All object fields below are required and closed. Success writes one response to stdout. Reject nonzero exit status and discard stdout on error. Diagnostics on stderr identify the failing field or beat. Capture bytes directly for stage.

* `request PDF BARS` emits the exact request below. PDF must start with %PDF- and fit 16 MiB. BARS is the host-confirmed number of complete measures on page 1, integer 1–16. Only page 1 is in scope. The bridge checks identity and the header. The engine must check PDF validity, page availability and supported musical layout and refuse incompatible input. Never round subdivisions into beats.
* `validate PDF BARS RESULT` checks the echoed request, provenance and all cells. Returns unresolved IDs in written order. Structural success can include unread beats.
* `preview PDF BARS RESULT FIXES` recomputes pitch and timing after corrections. Returns a review object with original cells, effective events, correction flags, engine, request, result and candidate SHA-256, tempo default and omissions. Any remaining ambiguity stops preview. Show this report to the reviewer.
* `stage PDF BARS RESULT FIXES APPROVAL` requires the exact reviewed preview object. Pass it only after explicit confirmation. The bridge recomputes it before returning candidate bytes. Approval is a freshness check, not authentication. The caller controls review and adoption. Never redirect into an existing project.

Example request for study.pdf

~~~json
{"profile":"ostf.score-recognition/0.1","sha256":"641e79130e4f36b87b089dad0a812810b87df83b9c2b251a77ef6e353acab8c7","page":1,"bars":2}
~~~

RESULT contains request (exact echo), engine and version (each 1–96 ASCII letters, digits or . _ : -), and cells (array). One cell per quarter in 4/4, sorted m1b1 through m1b4, m2b1 and so on. A missing, repeated, reordered or extra beat is invalid. Each ID fixes both onset and duration. One example cell follows.

~~~json
{"id":"m1b1","page":1,"box":[0.159375,0.15,0.21875,0.75],"confidence":1,"choices":[{"kind":"note","step":"F","octave":4,"accidental":"sharp"}]}
~~~

* box gives left, top, right, bottom in [0,1] relative to the visible rotated page, origin top left, positive width and height. Use the expected region even for unread beats. Confidence is a finite engine-local number in [0,1], never automatic approval.
* choices holds 0–8 distinct hypotheses. Empty means unread. Multiple means unresolved. One is a proposal. A rest is exactly {"kind":"rest"}. A note uses uppercase A–G, integer octave 0–8 (C4 = MIDI 60), accidental none, sharp, flat or natural. No key signature or transposition. An explicit sign replaces the alteration for that step and octave until the next bar or another sign. None inherits. A rest does not clear the state.
* FIXES maps existing IDs to complete events of the same shape. Use {} if unneeded. A reviewer may supply a new interpretation. Example for a missed F and a disputed sharp follows.

~~~json
{"m1b4":{"kind":"note","step":"F","octave":4,"accidental":"none"},"m1b1":{"kind":"note","step":"F","octave":4,"accidental":"sharp"}}
~~~

Output uses PPQ 480 and a default 120 BPM. Core note IDs equal cell IDs. Reviewed rests consume time without attacks. The report retains spelling and explicit rests. The Core file omits print layout, recognition evidence and Notation. No existing score is edited. No automatic conversion of other rhythms, pickup bars, polyphony, repeat signs or additional pages. Use a different negotiated profile for those cases.

## Located review 0.2

[Source-tree CLI](../../../../../sdk/score-recognition/review.py) · [Reproducible inputs](../../examples/sdk/score-recognition/README.md#review-02)

An opt-in sibling of 0.1. Existing clients keep bridge.py. Use review.py when a host must display uncertain symbols before adopting a Core candidate. No package export, SDK ABI or score schema changes. This tool depends on the checkout and the existing Python SDK.

~~~text
python review.py request SOURCE TYPE BARS
python review.py inspect SOURCE TYPE BARS RESULT
python review.py correct SOURCE TYPE BARS RESULT FIXES
python review.py stage SOURCE TYPE BARS RESULT FIXES APPROVAL
~~~

TYPE is electronic-pdf, scan-pdf or scan-png. Declare provenance explicitly. A PDF header alone cannot distinguish scans. The request binds sourceType, original SHA-256, page 1, bars and profile ostf.score-recognition/0.2. The same file with a different type invalidates the review. The engine must decode the source. Same size and JSON limits as 0.1.

RESULT echoes the request and carries engine, version and cells as in 0.1, plus a marks object. Each mandatory mark has page, box, confidence and choices with the same coordinates and ranges as cells. Use [] for unknown, never omit an unlocated measure or voice. Give the best available search area, up to the entire page. Supply four cell placeholders per unresolved measure. Malformed wire data is rejected separately from musical diagnostics. Structural choices are distinct nonempty ASCII tokens of at most 48 characters, up to eight. For example, meter may have ["3/4","4/4"]. The following table specifies all values representable by this converter.

| Mandatory ID | Supported interpretation |
|---|---|
| layout | single-system |
| meter | 4/4 |
| key | 0 (no signature, written accidentals still apply) |
| mN.measure | complete |
| mN.voice | single |
| mN.beam | none |
| mN.repeat | none |

N starts at 1. These marks describe one system, a constant meter and key, and per-measure properties. Report changes, partial measures, extra voices, beams and repeats explicitly as unsupported values or unresolved alternatives. Never discard them to obtain output.

inspect and correct return the full items list with original choices, engine confidence, effective value, corrected and needsReview flags. For each blocking issue diagnostics gives id, category, code, page, box and supported value. IDs refer to the original source. The order is layout, meter, key, measure/voice/beam/repeat per bar, then written beats. Empty choices yield unread, alternatives ambiguous, and a single proposal below 0.8 low-confidence. A single unsupported value takes precedence even after editing. This threshold is a review policy for the preview profile, not a calibrated accuracy estimate.

FIXES is {"resultSha256":"<raw RESULT SHA-256>","edits":{"meter":"4/4","m2.voice":"single"}}. Submit the complete cumulative edit set each time. A host may explicitly confirm a low-confidence value. Beat edits use the complete 0.1 event object. Never supply a supported token unless the source warrants it. An unresolved interpretation gives canStage=false and candidate=null even when the command succeeds. Otherwise candidate includes effective ticks, pitch, omissions and the proposed digest. Present the whole response for approval. stage checks that exact response again and writes only the Core bytes. Approval is local host consent, not a signature. The same output limitations as 0.1 apply.

## Eighth pairs 0.3

Opt in with `review.py --eighth-pairs` before each operation. The default remains 0.2. Regenerate the request, engine result, fixes and approval together. Version 0.3 uses profile `ostf.score-recognition/0.3` and the same clocks, source identity and validation rules. [Measured example](../../examples/sdk/score-recognition/README.md#eighth-notes).

One quarter-beat cell can represent a single beamed pair. Use this same choice shape when correcting the entire beat.

~~~json
{"kind":"eighthPair","notes":[{"kind":"note","step":"F","octave":4,"accidental":"none"},{"kind":"note","step":"G","octave":4,"accidental":"none"}]}
~~~

Exactly two pitched events in written order share the beat box and confidence. The corresponding mN.beam value must be pair-b1, pair-b2, pair-b3 or pair-b4 for that beat. Use none if no pair occurs. At most one pair per bar. A mismatch or additional pair blocks staging with beam.rhythm-conflict once the affected beats and beam resolve. Fix both fields together when regrouping. Keep unread beats empty. No nested groups or rests inside the pair.

For beat m1b2 the candidate rows have IDs m1b2.1 and m1b2.2, sourceId m1b2 and durationTick 240 at PPQ 480. Apply accidentals in order. The Core notes retain timing and pitch. Keep the review for beam engraving, written spelling and image provenance. No Notation or stable SDK export is added.

## Long rests 0.4

For one aligned half rest or a full bar of silence in 4/4, pass --long-rests before the operation to review.py. Use the same flag on replay.py. This selects ostf.score-recognition/0.4 including eighth pairs. Defaults and --eighth-pairs are unchanged. Recreate the request, result, fixes and approval when switching profiles. [Input and checks](../../examples/sdk/score-recognition/README.md#long-rests).

A choice or correction for a half rest starting at beat 3 is {"kind":"longRest","value":"half","startBeat":3}. Repeat it in both covered cells. A half starts at beat 1 or 3. A whole starts at beat 1 and repeats {"kind":"longRest","value":"whole","startBeat":1} in all four cells. Beat numbers are one-based within the measure. Use the same source box for cells referring to the same glyph. Never infer these choices from empty cells.

The host reviews all covered IDs. A conflicting resolved value yields event.rest-conflict at its beat. Unresolved choices keep their original diagnostics. Invalid start beats, types and shapes are rejected. To split a whole into halves replace all four cells and approve the new review, even if the Core bytes remain identical. Rows still advance one quarter each. Core stores the silent time and track duration. Keep the review to recover the written rest grouping. No new Core fields or package exports.

## Mixed eighths 0.5

Use --mixed-eighths before each replay.py or review.py operation for ostf.score-recognition/0.5. This profile includes 0.4 and adds one mixed beat. Older requests retain their shape. Regenerate the request, observations, corrections and approval when changing profiles.

~~~json
{"kind":"mixedEighths","notes":[{"kind":"rest"},{"kind":"note","step":"F","octave":4,"accidental":"none"}]}
~~~

A choice or complete beat correction must contain exactly one note and one rest in written order. The beam mark must not assign a beamed pair to that beat. Both halves share the source box and confidence. The two candidate rows carry sourceId and durationTick 240 at PPQ 480. The sounding Core note keeps the suffix .1 or .2 of its actual slot. Only notes update accidental state. Reversing the order changes the attack by 240 ticks and invalidates the previous review. Keep the report for written rests and spelling. [Example](../../examples/sdk/score-recognition/README.md#mixed-eighths).

For [conflicting eighths](../../examples/sdk/score-recognition/README.md#mixed-eighth-conflicts), staff-grid 0.18 returns an empty beat choice list and confidence 0. The voice box covers the conflicting beats in that measure. Each beat keeps its own box even after an adjacent beat is corrected. The measure box remains separate. In the [barline study](../../examples/sdk/score-recognition/README.md#barline-review), the mixed beat box ends at the detected barline and voice evidence stays in its own measure. A missing stem or flag on the tested rest-first final beat leaves that beat unread while preserving the next beat. The [pitch and position study](../../examples/sdk/score-recognition/README.md#final-beat-pitch-and-position) keeps the same JSON fields when the first symbol shifts. An event edit alone leaves `voice.unread` and `measure.unread` blocking until those marks are resolved. The 0.5 wire format is unchanged. Recompute corrections against the new result digest.
