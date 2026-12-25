# pitch_edit · timed-xsampa/1 · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/pitch-edit.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/pitch-edit.md) [![Español](../../../../../images/nav/lang-es.svg)](pitch-edit.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/pitch-edit.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/pitch-edit.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_pitch_pickup_edit.py) · [pitch_edit / region](edit-r.md) · [clip-point-cents/2 · 1–64](../offline-singing/cast-worker.md) · [shared-edge/1](joint-edit.md) · [--cross-note-bend](cross-note-bend.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_pitch_pickup_edit.py build/pitch-edit-demo
```

`xsampa_host.render(source, dest, default, ..., pitch_edit=None) → (reports, audit)`

```json
{
  "version": 1,
  "sourceSha256": "15912145cb8040648eb316b288256abfeb0d4c4d8bf5a9319e30f3f0c7bf697f",
  "voiceId": "voice.lead",
  "clipId": "clip.lead",
  "noteId": "n6.1",
  "curveId": "bend.6",
  "at": 2904,
  "expectedCents": -32,
  "cents": 48
}
```

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from check_pitch_pickup_edit import command, inputs, proposal
from xsampa_host import render

(ipa, xsampa), _ = inputs()
edit = proposal(xsampa, 6)
with TemporaryDirectory() as tmp:
    reports, audit = render(xsampa, Path(tmp)/"preview", command("extended"),
                            pitch_edit=edit, start_frame=0, inspect_only=True)
    info = audit["pitchEdit"]
    assert (info["firstPhoneFrame"], info["pointFrame"]) == (63192, 63768)
    print(info)
```

Windows x64 · CPython 3.12.14 · mono s16le · 48 kHz · IPA / X-SAMPA

```text
extended     53688       61752      63192  63209     63768     64200    65250
              │← 8064 →│            │      │         │         │        │
              resume    replace      /m/    Δ PCM     +48 cents +17      /a/
                                                      ↑         ↑
                                                      2904      2922 ticks
```

| singer | curve | resumedAt | firstPhoneFrame | pcmDifference.startFrame | pointFrame |
|---|---|---:|---:|---:|---:|
| extended | linear | 53688 | 63192 | 63209 | 63768 |
| compact-wide | step | 201588 | 211092 | 211114 | 211668 |

## en

Preview a change to one authored point without saving a score. Bind the exact input bytes before IPA projection and identify the point by clip-local tick and IDs. The preview applies after boundary edits and enables pitch_plan. Invalid or stale requests, missing or ambiguous targets, unchanged values and values outside ±2400 cents raise ValueError. The tempo-derived point at tick 2922 is recomputed and cannot be targeted. Keep the original source separately. notation.json records the song tick, point frame and first assigned phone frame (null if absent). Use the report for the actual PCM difference. Four incremental previews matched fresh WAVs and checkpoints. Repeating reused the voice and removing the edit restored the original. Editing the first lead point in the duet rerendered the full lead and reused the lower voice. No DAW, listening or realtime test.

## ja

スコアを書き換えずに手動指定の1点を試聴用に変更します。IPA変換前の元バイト列のSHA-256と各ID、クリップ内ティック at を指定します。境界編集後に適用し、pitch_plan を自動で有効にします。形式不正、古い入力や値、対象の欠落・重複、変更なし、±2400セントを超える値は ValueError です。テンポ変更で生成される2922ティックの補間点は再計算され、直接編集できません。原本は別に保持します。notation.json に曲内ティック、編集点のフレーム、最初の割り当て音素の開始フレーム（なければ null）を記録します。実際の波形差分はレポートで確認します。差分合成4件で全体合成のWAVと保存状態が一致しました。同じ編集は声部を再利用でき、指定を外すと原音に戻りました。二声の先頭で主旋律を編集すると主旋律のみを全体合成し、下声を再利用しました。実DAW、試聴、実時間処理は未検証です。

## es

Cambie un punto manual para la escucha previa sin guardar la partitura. Use el SHA-256 de los bytes originales antes de convertir a IPA, los identificadores y el tick local at. Se aplica tras las ediciones de límites y activa pitch_plan. Una petición inválida o desactualizada, un destino ausente o ambiguo, un valor idéntico o fuera de ±2400 cents genera ValueError. El punto derivado del tempo en el tick 2922 se recalcula y no se puede editar. Conserve el original. notation.json registra el tick de la canción, el cuadro del punto y el inicio del primer fonema asignado (null si no existe). El informe muestra la diferencia PCM real. Cuatro ediciones parciales reprodujeron WAV y estados completos. Repetir reutilizó la voz y retirar la edición restauró el original. Al editar el primer punto del dúo se regeneró la melodía y se reutilizó la voz inferior. Sin DAW, escucha ni tiempo real.

## zh

在不写回原谱的情况下试听单个手动控制点的修改。指定转换为 IPA 前原始字节的 SHA-256、各项 ID 和片段内 tick 值 at。音素边界编辑后应用，自动启用 pitch_plan。格式错误、输入或旧值过期、目标缺失或有歧义、数值未变或超出 ±2400 音分均触发 ValueError。速度变化产生的 2922 tick 插值点会重新计算，不能直接编辑。请另存原始数据。notation.json 记录歌曲 tick、控制点帧及首个关联音素的起始帧（无则为 null）。实际 PCM 差异见报告。4 次增量合成的 WAV 和检查点与完整渲染一致。重复编辑可复用声部，取消后恢复原音。编辑二重唱主旋律首点时仅完整重算主旋律，复用低声部。未测真实 DAW、听感或实时处理。

Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译
