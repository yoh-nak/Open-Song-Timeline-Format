<a id="候補ostfpでノートを分割する"></a>
# Split notes in a candidate OSTFP

[![English](../../../../images/nav/lang-en.svg)](candidate-note-split.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/candidate-note-split.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/candidate-note-split.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/candidate-note-split.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../examples/sdk/candidate-note-split.md)



Save the track, clip, note ID selected by the host and the entire OSTFP ID at the time of choice. The division proposal. `startTick` and `endTick` It is a total score. To the Added Notes, you assign an unused ID within the Score.

```ts
const base = await ByteSequence.capture(openedBytes, limits.maxArchiveBytes).identify();
const proposal = new TextEncoder().encode(JSON.stringify([{
  noteId: "n2",
  strokes: [
    { startTick: 800, endTick: 900, velocity: 70 },
    { startTick: 920, endTick: 1040, velocity: 80 },
  ],
}]));
const edited = await writeOstfpNoteSplits(
  currentBytes, base, limits, trackId, clipId,
  ["n2"], proposal, ["n2.split"], { candidate: true },
);
const reopened = await inspectNativeOstfpCandidate(edited.copyBytes(), limits);
```

Python uses the same UTP-8 JSON. `proposal` I will give it.

```python
base = ByteSequence.capture(opened_bytes, limits.max_archive_bytes).identify()
edited = write_ostfp_note_splits(
    current_bytes, base, limits, track_id, clip_id,
    ["n2"], proposal, ["n2.split"], candidate=True,
)
reopened = inspect_native_ostfp_candidate(edited.copy_bytes(), limits)
```

The original note ID remains in the first partition. The Harmony Scale, which refers to the original note, follows the reference and further divisions. The limited Performance Plan within the range of compatibility ⁇ ins Visit’s discharge order, Track Direction replacement, stored Comp selection and Visit’s clear noise. We refuse to replace directions that are not addressed. The host verifies the modification immediately before confirmed in his own transaction and keeps the original ZIP for Undo.

[SDK API Reference](../../sdk/API_REFERENCE.md)
