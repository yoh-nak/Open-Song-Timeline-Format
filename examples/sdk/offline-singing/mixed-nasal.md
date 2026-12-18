# OSTF 6.0.0 · offline-singing/0.2 · --nasal-balance

[短い高音の母音 / Short high vowels / Vocales agudas breves / 短高音元音](short-close.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](check_mixed_nasal.py) · [Engine](continuous.py) · [IPA policy](compact.json) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_mixed_nasal.py mixed-nasal-demo
```

```text
mixed-nasal.ostf     す       mi       女       mais     ね
Language             ja       es       zh       fr       ja
IPA · extended       sɯ       mi       ny       mɛ       ne
IPA · compact        su       mi       ni       me       ne
BPM                  120   →  100
A                    --nasal-m --nasal-n --nasal-blend
B                    A + --nasal-balance
extended-ab.wav      A → 500 ms → B
compact-ab.wav       A → 500 ms → B
after/mix.wav        extended B + harmony
small/mix.wav        compact B + harmony
```

measurements.json · mais · m · 5 ms RMS · dBFS · 48 kHz

Singer | 0–5 ms | 5–10 ms | 10–15 ms | 15–20 ms | 20–25 ms
---|---:|---:|---:|---:|---:
extended A | -15.68 | -15.91 | -18.54 | -14.29 | -11.19
extended B | -15.62 | -15.85 | -16.95 | -12.96 | -11.26
compact A | -15.28 | -15.52 | -18.01 | -14.30 | -11.92
compact B | -15.24 | -15.49 | -16.48 | -12.74 | -11.95

<a id="ja"></a>
## 日本語

4言語の音節を並べた発音練習です。主旋律の実効値をそろえた音源で「女」から「mais」への移行を比較できます。B は --nasal-blend と --nasal-m または --nasal-n が必要です。鼻音と母音を重ねる間、両方の波形の相関を約2 msの時定数で追跡し、混合時の振幅補正を最大2.25倍に制限します。表は比較用の音量調整前の値です。

compact では元の3音を unsupported.json に報告します。明示した近似規則で主旋律だけを変換し、元のIPAを保持します。声種を戻すとミックスも一致しました。音素時刻とIPAは指定済みです。自動読み推定、声調、聞き取りやすさ、リアルタイム動作は未検証です。

<a id="en"></a>
## English

This exercise uses timed IPA in four languages. Compare 女 to mais in the RMS-matched leads. B needs --nasal-blend and --nasal-m or --nasal-n. It tracks shared energy over about 2 ms during the release and caps amplitude correction at 2.25×. The table precedes RMS matching. Compact reports three unsupported phones in unsupported.json. Explicit approximations affect only the lead and preserve source IPA. Switching back restored the exact mix. Automatic pronunciation, tones, intelligibility and real time remain untested.

<a id="es"></a>
## Español

El ejercicio usa AFI temporizado en cuatro idiomas. Compare 女 y mais al mismo nivel RMS. B requiere --nasal-blend y --nasal-m o --nasal-n. Estima la energía compartida durante unos 2 ms y limita la corrección a 2,25×. La tabla precede al ajuste RMS. Compact informa de tres sonidos no admitidos en unsupported.json. Las aproximaciones explícitas afectan solo a la voz principal y conservan el AFI original. Al volver se recuperó la mezcla exacta. No se evaluaron la lectura automática, los tonos, la inteligibilidad ni el tiempo real.

<a id="zh"></a>
## 简体中文

本练习为四种语言的音节指定了 IPA 和时间。主唱已对齐均方根电平，可比较从“女”到“mais”的过渡。B 需要 --nasal-blend 以及 --nasal-m 或 --nasal-n。过渡时以约 2 ms 的时间常数估算共同能量，振幅修正上限为 2.25 倍。表中数值取自电平对齐前。compact 在 unsupported.json 中报告三个不支持的音素。显式近似规则只作用于主唱，保留原始 IPA。切换回原歌声后混音完全一致。自动读音、声调、可懂度和实时性能尚未验证。
