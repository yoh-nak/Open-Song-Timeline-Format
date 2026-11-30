# 候補OSTFPでノートを分割する

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/candidate-note-split.md) [![日本語](../../../../images/nav/lang-ja.svg)](candidate-note-split.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/candidate-note-split.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/candidate-note-split.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../examples/sdk/candidate-note-split.md)



ホストが選択したTrack、Clip、NoteのIDと、選択時のOSTFP全体の識別子を保存します。分割案の `startTick` と `endTick` はScore全体のTickです。追加するNoteには、Score内で未使用のIDを割り当てます。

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

Pythonでは同じUTF-8 JSONを `proposal` に渡します。

```python
base = ByteSequence.capture(opened_bytes, limits.max_archive_bytes).identify()
edited = write_ostfp_note_splits(
    current_bytes, base, limits, track_id, clip_id,
    ["n2"], proposal, ["n2.split"], candidate=True,
)
reopened = inspect_native_ostfp_candidate(edited.copy_bytes(), limits)
```

元のノートIDは最初の分割片に残ります。元ノートを指すHarmony Scaleは、その参照に続けて追加の分割片も参照します。対応範囲内の有限Performance Planでは、Visitの離散順序、Track Directionの差し替え、保存済みComp選択とVisitの明示的な無音を維持します。参照先が解決しないDirection差し替えは拒否します。ホストは自身のトランザクションで確定直前の改訂を確認し、Undo用に元のZIPを保持します。

[SDK APIリファレンス](../../sdk/API_REFERENCE.md)
