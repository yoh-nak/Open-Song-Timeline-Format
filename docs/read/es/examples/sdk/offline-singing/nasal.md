# Offline singing 0.2 · --glottal --nasal-m

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/nasal.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/nasal.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/nasal.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/nasal.md)

[Español](#es)


[高音の m / High m / m aguda / 高音 m](nasal-support.md)

[鼻音 m と n の比較 / Contrast m and n / Contraste m y n / 对比鼻音 m 与 n](nasal-n.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_nasal.py) · [Glottal source](glottal.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「さあ前へ」の「ま」に、音程を持つ鼻音 m を加えます。唇を閉じるときに高域を弱め、開くときに母音の共鳴へ戻します。母音 a は元のノート開始位置で始まります。muted.wav は未対応の m を無音にした比較用、nasal.wav は m を発音した主旋律です。両方の実効音量をそろえました。鼻音と母音がつながって聞こえるか、子音が短すぎないかを試聴できます。

スコアに IPA の m と発音時刻が必要です。文字から発音を推定する機能や、日本語の「ん」の自動変換は含みません。聴感上の自然さと明瞭度は未評価です。

<a id="en"></a>
## English

In さあ前へ, m carries pitch into the vowel of ま. Upper resonances weaken as the lips close and return as they open. The a event stays at note onset. Compare the RMS-matched leads muted.wav (unsupported m silenced) and nasal.wav (voiced m). Listen for a continuous transition and a distinct consonant. Explicit timed IPA m is required. There is no automatic text conversion. Naturalness and intelligibility await listening evaluation.

<a id="es"></a>
## Español

En さあ前へ, la m de ま mantiene el tono hasta la vocal. Al cerrar los labios se atenúan las resonancias altas y al abrirlos vuelven las de la vocal. La a empieza con la nota. Compare muted.wav (m silenciada) con nasal.wav (m sonora), igualados en nivel RMS. La entrada requiere m en AFI con tiempos explícitos. No se convierte el texto automáticamente. La naturalidad y la inteligibilidad quedan pendientes de escucha.

<a id="zh"></a>
## 简体中文

在「さあ前へ」中，「ま」的鼻音 m 带有音高。闭唇时减弱高频共鸣，开唇时逐渐恢复母音共鸣。母音 a 仍从音符起点开始。请比较均方根电平匹配的 muted.wav（不支持的 m 静音）与 nasal.wav（有声 m）。需要明确标注 IPA m 和时刻，不会自动从文字推断发音。自然度和清晰度尚待听评。

### PowerShell · Python 3.11+

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
$r = "nasal-demo"
python "$d/check_nasal.py" $r
python "$d/negotiate.py" --strict --mix "$r/song.ostf" "$r/preview" python "$d/continuous.py" --singer extended --soft-s --soft-onset --glottal --legato --nasal-m --sibilant
```

Use a new directory. The test switches only the lead engine. The second command enables m on both voices. The lower part has only vowels. Compare nasal/mix.wav with preview/mix.wav.

```text
Song frame     100848    102000                     106848    108000
IPA            a ────────┤ m ─────────────────────────────────┤ a
Lips           closing   │ closed                   opening   │ open
WAV frame       79848     81000                      85848     87000
```

### Scope and measured results

- The option requires --glottal, adds m to supportedIPA and gives the engine a distinct identity. Use that identity for IPA maps. Existing scores and process messages are unchanged. Without m support strict mode stops and permissive mode keeps the interval silent.
- The synthetic nasal uses resonances at 275, 1040 and 2480 Hz with reduced upper bands. Transitions between a vowel and m occupy up to 1152 frames (24 ms) before the boundary, capped at half of the departing event. The phase and filter states continue. A gap clears them.
- The lead m spans [102000, 108000) at 48 kHz. A 60 ms period fit starting 20 ms into the unscaled nasal measured 391.99 Hz (G4). RMS in signed PCM units was 3091 over [102600, 106800) and 7743 over [110400, 114600) for a. These values describe one synthetic phrase.
- The test covers two singer profiles, a separate 200-frame m before u, a one-tick rest, checkpoints at the nasal and vowel, reuse of the lower part and exact full versus incremental mixes. No real-time or third-party performance claim follows.
