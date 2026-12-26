<a id="画面を持たないdaw機能とピアノロール編集"></a>
# DAW function without screen and piano roll editing

[![English](../../../images/nav/lang-en.svg)](HEADLESS_DAW.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/HEADLESS_DAW.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/HEADLESS_DAW.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/HEADLESS_DAW.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../sdk/HEADLESS_DAW.ja.md)


The DAW piano roll, an OSTF Tool, an instrument editor and an external script can share Core note and MIDI event IDs. The host handles the UI, write permissions, revisions, saving and Undo. The SDK reads and validates data and prepares proposed changes.

<a id="dawの操作と保存先"></a>
## Operation and destination of DAW

| Operation of DAW | Where to save Core | Range of SDKs |
|---|---|---|
| Piano Roll Range Display | `tracks[].clips[].notes[]` | Python `read_core_note_window` to read pitch and the original note interval |
| Input Notes | `notes[].start`、`duration`、`pitch` | Python `stage_core_note_placements` to preview insertion into an empty melody clip |
| Move, Change, Delete Notes | `notes[].start`、`duration`Note ID | Python `stage_core_note_edits` to preview direct note edits in standalone Core 6.0.0 |
| Edit onset velocity and split notes | `notes[].velocity`、`notes[]` | Editing Profile r1 in Python TypeScript.Create candidates by matching the above notes |
| CC | `midiEvents[]` The `controlChange` | Keep the controller number and edit the value 0-127 |
| PC | `programChange.program` | Program 0–127. The host previews combinations with Bank Select CC 0 and CC 32. |
| Bend | `pitchBend.value14` | 0～16383, center is 8192.Conversion to semitones follows the instrument pitch bend range |
| After Touch | `channelPressure.value`、`polyPressure.value` | Value 0～127.Distinguished channel units and key units, existing `targetNoteId` Contact Us |

The second half line is Python `read_core_midi_event_window` to look up`stage_core_midi_event_values` Edit the value of an existing event in the preview.Events `start` is clip relative Tick.Source Tick’s semi-open section on the score `[start, end)` . The playback host resolves positions after repeat expansion and maps them to audio frames.

<a id="順番に検証できる編集経路"></a>
## Editing workflows to verify in order

```mermaid
flowchart LR
  A["DAWのピアノロール / OSTF Tool / プラグイン / 外部スクリプト"] --> B["ホストが選択・権限・改訂を確定"]
  B --> C["SDKでノートとMIDIイベントを参照"]
  C --> D["IDと変更前後の値で提案"]
  D --> E["SDKが検査し保存候補を生成"]
  E --> F["ホストでプレビュー・確定・Undo"]
  F --> G["再読込して結果を照合"]
  G --> H["必要な次の操作を選ぶ"]
  H --> C
```

To pass the above proposal with Tools and plugins, check the response of the target operation with both the host and the other party, and fix the project ID, revision, Track, Clip ID, and selected event ID on the host side.You can use the existing Editing Profile r1 to edit and split notes velocity.In this SDK preview, you can execute Python editing of MIDI event value independently from the connection contract of Tools.When publishing this edit in the common Transport, add a dedicated operation ID and revision, and enable it only with a connection that explicitly indicates the response.Plug-in real-time MIDI input/output and parameter operation requires different abilities and calibration tests.

In the draft of the connection specification, operation `edit-midi-event-values` Contact Us `midi-event-selection` negotiate and use the existing proposal Transport.Hosts connect selections and revisions to existing editing sessions.For example, the following line of changes received from the tool:

```json
[
  {"eventId": "expression-1", "before": 48, "after": 80},
  {"eventId": "bend-1", "before": 8192, "after": 10240}
]
```

The host checks duplicate rows, invalid IDs and revisions before preparing a candidate against the selection snapshot.

<a id="画面なしで再現する"></a>
### Reproduce without a GUI

Run the following in the root of the repository:The reference example updates the after-touch of both CC, PC, Bend, and Channel Poly to confirm the storage, reloading, undo and rejection cases.

```sh
python -B examples/sdk/tools-editing/check_headless_midi_edit.py sdk/python/src
```

[Runnable example](../../../../examples/sdk/tools-editing/check_headless_midi_edit.py) · [The API Reference](API_REFERENCE.md#stage-existing-core-midi-event-values) · [Function Different Matures](../../../../sdk/features/maturity.md#area-midi-editing) · [Editing Profile](../examples/sdk/tools-editing/README.md)

<a id="direct-note-edits"></a>

<a id="ノートの移動長さ変更削除"></a>
### Move, Change, Delete Notes

`stage_core_note_edits` takes the reviewed SHA-256, track and clip IDs, selected note IDs and edits keyed by note ID. For moves and resizing use `(開始, 終了)` Source Tick, delete `None` . The end tick is exclusive. Keep the new interval inside the same clip and song.

The SDK inspects up to 64 notes of a single clip and returns a change candidate.Retain the ID, volume, velocity, and order of the notes to be left.For example, you can edit notes with the same sound height separately by ID.Reject scores containing lyrics, MIDI events, scales, Take programs, playing plans and other unresponsive references.The host confirms the candidate and manages the save and Undo.

```sh
python -B examples/sdk/tools-editing/check_direct_note_edits.py sdk/python/src
```

[Note Edit API](API_REFERENCE.md#stage-direct-core-note-edits) · [Reproduction Test](../../../../examples/sdk/tools-editing/check_direct_note_edits.py)

<a id="次の実装と受入条件"></a>
### Next implementation and acceptance conditions

1. Reproduce the same inputs and refusals in TypeScript, then compare commit, reopen and Undo with two independent Tools hosts.
2. Reproduce note edits in TypeScript and check lyrics, per-note expression, Take and Comp preservation. Check MIDI insertion, movement and deletion separately.
3. OSTFP confirms the effect of the attached document and material, and the modified reference and digest are aligned.Verify playback and render separately from the saved results.

The feature catalog distinguishes reading, candidate generation, save and Undo, host integration and real-time evidence for each operation.

<a id="piano-roll-tools"></a>

<a id="ostf-toolsからピアノロールを操作する"></a>
## Operate piano rolls from OSTF Tools

The Python SDK `ostf-score-edit` agrees to the operation from the Tools descriptor and defines the range of one clip of the specified single Core.Please refer to notes and saved MIDI, input notes to empty clips, move and delete selected notes, and change the existing CC/PC/pitch bend channel/polyphonic after-touch functionality.

This is an editorial proposal for returning from the Tool.Hosts match the selection ID, source Tick, and score plates and save the confirmed suggestions.The host also manages Undo to return to the saved original.Python Preview is available.

[Operation ID, JSON format, operation confirmation procedure](../examples/sdk/tools-editing/README.md#piano-roll-tools)
