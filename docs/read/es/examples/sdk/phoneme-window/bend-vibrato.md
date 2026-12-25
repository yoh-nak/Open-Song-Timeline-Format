# Pitch bend + vibrato · OSTF pitchCurves

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/bend-vibrato.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/bend-vibrato.md) [![Español](../../../../../images/nav/lang-es.svg)](bend-vibrato.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/bend-vibrato.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/bend-vibrato.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/host_vibrato.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_bend_vibrato.py) · [overlay_phrase_vibrato](phrase-vibrato.md) · [Controls](host-vibrato.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · offline-mix/2 · 48 kHz mono s16le · MIDI 64 · compact-wide ɛ

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_bend_vibrato.py build/bend-vibrato-demo
```

```text
overlay_vibrato(score, clip, note, curve_id, *, rate_hz, depth_cents,
                delay_ms=100, rise_ms=100, release_ms=100) -> dict
PitchRangeError(ValueError) → curve_id, at (clip tick), cents
tick        3840       4017         4320          4443        5040
bend        −45   ↗    −10     ↗    tempo    ↗    +35    ↘    0 cent
tempo       60 BPM                  75 BPM
vibrato     100 ms delay → 100 ms rise → 5 Hz ±40 cents → 100 ms fade
```

## en

Use a fresh directory. Select one unextended linear cents curve covering the full note. Replace it only after accepting the same-ID candidate. Keep the original separately for undo and tempo changes. Zero depth returns a detached copy. The host adds elapsed-time vibrato at the union of bend points, tempo knots and sample ticks. Step, partial, ambiguous and extended curves raise ValueError. The reference ±100-cent limit raises PitchRangeError without clipping. Compare straight.wav (bend) and vibrato.wav (bend plus vibrato) at matched RMS. At 79 sustain positions, absolute errors of the added pitch estimated from paired 25 ms PCM windows averaged 1.62 cents and peaked at 3.25. Edit and undo matched full renders and Node reconstruction. No listening, DAW or realtime tests.

## ja

新規出力先を使います。音符全体を覆う拡張なしの直線補間カーブを1本指定します。同じIDの候補を採用したときだけ差し替え、取り消しやテンポ変更に備えて原本を別に保持します。深さゼロなら元の点列の独立したコピーを返します。元の折れ点、テンポ変更位置、サンプリング位置を合わせ、実時間で計算した揺れを加えます。段階補間、範囲不足、対象の重複、拡張付きはValueErrorです。参照例の±100セントを超えるとPitchRangeErrorを返し、値を切り詰めません。straight.wavは手描きの音程のみ、vibrato.wavは揺れを加えた音声で、実効値を合わせています。安定区間79か所で25 msの窓を使い、両音声の音程差から推定した追加分の絶対誤差は平均1.62、最大3.25セントでした。編集と取り消しは全体合成およびNode.jsでの復元と一致しました。試聴、DAW、リアルタイム処理は未検証です。

## es

Use una carpeta nueva y una sola curva lineal en cents sin extensiones que cubra toda la nota. El candidato conserva el ID. Guarde el original para deshacer o cambiar el tempo. Con profundidad cero se devuelve una copia independiente. Se suma el vibrato en tiempo real transcurrido sobre los puntos originales, cambios de tempo y muestras. Curvas escalonadas, parciales, ambiguas o extendidas producen ValueError. Superar ±100 cents produce PitchRangeError sin recorte. Compare straight.wav y vibrato.wav con RMS igualado. En 79 ventanas de 25 ms, el error absoluto del vibrato añadido fue de 1,62 cents de media y 3,25 de máximo. Edición y reversión coinciden con la síntesis completa y Node. Sin pruebas auditivas, de DAW ni de tiempo real.

## zh

使用新目录，指定一条覆盖整音符且无扩展的线性音分曲线。候选保留原 ID，请另存原曲线以便撤销或变速后重算。深度为零时返回独立副本。在原始折点、变速点和采样点上叠加按实际时间计算的颤音。阶梯、覆盖不全、目标不明确或带扩展的曲线触发 ValueError。超出 ±100 音分时报 PitchRangeError，不截断。straight.wav 与 vibrato.wav 已匹配 RMS。比较 79 个 25 ms 窗口，新增音高变化的绝对误差平均为 1.62 音分，最大为 3.25 音分。编辑和撤销与完整合成及 Node 重建一致。未做听评、DAW 或实时测试。
