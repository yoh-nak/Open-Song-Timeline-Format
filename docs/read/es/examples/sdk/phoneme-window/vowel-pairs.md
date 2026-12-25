# --guard-vowel-level · IPA

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/vowel-pairs.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/vowel-pairs.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-pairs.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/vowel-pairs.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/vowel-pairs.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_vowel_pairs.py) · [--short-guard-ramp](short-guard.md) · [Base](vowel-vibrato.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · 125 ms + 125 ms · MIDI 57 / 64 / 72 · 5.25 Hz ±30 cents

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_vowel_pairs.py build/vowel-pairs-demo
```

```text
--spread-vowel-level → --guard-vowel-level
compact   a i u e o             5 × 4 × 3 =  60
extended  a i u e o ɯ ɑ y ɛ     9 × 8 × 3 = 216
−50 ms        −30        −10          0             +30
| history     | blend    | untouched | next vowel   |
```

| Mode | PCM changed | Peak 5 ms Δ ↓ / ↑ | RMS range ↓ / ↑ |
|---|---:|---:|---:|
| spread | 100 | 89 / 5 | 32 / 24 |
| spread + guard | 70 | 66 / 0 | 25 / 0 |

## en

Use a new directory. Counts compare each mode to uncorrected output. Direct renderer probes use ordered vowel pairs, 10 ms RMS windows every millisecond from −50 to +30 ms and a 0.00001 dB comparison tolerance. The guard checks 20 ms of preceding audio within the same event, keeps the last 10 ms intact and skips short contexts. It never reads the next vowel's PCM. A separate /m i a i/ score matched four checkpoint restarts. Compact remained unchanged. extended-guard.wav plays the RMS-matched baseline and guarded result. No listening, language, commercial DAW or realtime validation.

## ja

新規出力先を指定します。表は各方式を補正なしと比較した件数です。合成エンジンに母音の順序を入れ替えた組を直接渡し、境界の50 ms前から30 ms後まで、10 msの実効値を1 ms間隔で測定しました。判定許容差は0.00001 dBです。新しいオプションは同じ音素内で直前20 msも判定し、末尾10 msを変更しません。長さが足りない場合は補正を見送ります。次の母音のPCMは参照しません。別途「みあい」のスコアで4回の途中再開が一致しました。compactは波形が変わらず、extended-guard.wavには補正なしと適用後の音声を実効値を合わせて順に収録しています。試聴、言語別の発音精度、商用DAW、リアルタイム処理は未検証です。

## es

Use una carpeta nueva. Cada fila compara con la señal sin corrección. Se probaron pares ordenados directamente en el motor con ventanas RMS de 10 ms cada milisegundo entre −50 y +30 ms y tolerancia de 0,00001 dB. Se comprueban los 20 ms anteriores del mismo fonema, se conservan los últimos 10 ms y se omiten contextos cortos. No se lee el PCM siguiente. Cuatro reanudaciones coincidieron en /m i a i/. Compact no cambió. extended-guard.wav compara ambas versiones con RMS igualado. Sin evaluación auditiva, lingüística, de DAW comercial ni en tiempo real.

## zh

请使用新目录。各行与未修正音频比较。直接向引擎输入有序元音对，在边界前 50 ms 至后 30 ms 内每毫秒测量 10 ms 的 RMS，容差为 0.00001 dB。检查同音素内前 20 ms，保留末尾 10 ms，时长不足则跳过。不读取下一元音的 PCM。另用 /m i a i/ 验证四次恢复均一致。compact 未变化。extended-guard.wav 依次播放匹配 RMS 的原音和处理结果。未验证听感、语言准确性、商用 DAW 或实时处理。
