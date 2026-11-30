<a id="候補ostfpでノートを分割する"></a>
# 拆分候选 OSTFP 中的音符

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/candidate-note-split.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/candidate-note-split.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/candidate-note-split.md) [![简体中文](../../../../images/nav/lang-zh.svg)](candidate-note-split.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../examples/sdk/candidate-note-split.md)



保存主持人选择的Track、Clip、Note ID 以及在选择时的OSTFP 整体 ID。分裂的建议 `startTick` 和 `endTick` 这是整个Score的Tick。添加的笔记将分配在Score中未使用的ID。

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

Python 的 UTM-8 JSON 相同 `proposal` 我把它交给。

```python
base = ByteSequence.capture(opened_bytes, limits.max_archive_bytes).identify()
edited = write_ostfp_note_splits(
    current_bytes, base, limits, track_id, clip_id,
    ["n2"], proposal, ["n2.split"], candidate=True,
)
reopened = inspect_native_ostfp_candidate(edited.copy_bytes(), limits)
```

原始笔记 ID 将留在第一部分。Harmony Scale 引用原始笔记,随后参见其附加分区。符合范围内的有限Performance Plan 可保留 Visit 的分散顺序、Track Direction 更换、保存的 Comp 选项和 Visit 的明显无声。未解决的方向转换拒绝。主持人在其交易中确认修正之前立即确认修正,并保留原始ZIP为Undo。

[SDK API 参考](../../sdk/API_REFERENCE.md)
