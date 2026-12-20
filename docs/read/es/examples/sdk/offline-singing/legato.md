# Offline singing 0.2 · --glottal --legato

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/legato.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/legato.md) [![Español](../../../../../images/nav/lang-es.svg)](legato.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/legato.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/legato.md)

[Español](#es)


[母音間の音程移行 / Vowel transitions / Transición vocálica / 元音间音高过渡](syllable-slide.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_legato.py) · [Score](../../../../../../examples/sdk/offline-singing/melisma.ostf) · [Timing](../../../../../../examples/sdk/offline-singing/melisma.json) · [Glottal source](glottal.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

目標は、歌詞が聞き取れ、音程のつながり、息遣い、強弱が自然に聞こえる歌声です。まず「さ」の母音を3音に伸ばす例で、音が変わる瞬間を比較します。下のコマンドで作る step.wav と legato.wav は、同じ主旋律の実効音量をそろえた試聴用ファイルです。音程が急に跳ねないか、逆に次の音に早く移りすぎないかを聴き比べます。

同じ歌詞の母音が続く場合に、次の音の最大48ミリ秒前から音程を滑らかに変えます。複数の点で指定したピッチカーブはそのまま使います。上行・下行ともに波形から変化を測定しました。自然さの聴感評価は未実施です。

<a id="en"></a>
## English

The goal is intelligible singing with natural pitch transitions, breath and dynamics. Compare the RMS-matched step.wav and legato.wav. Listen for a jump in the three-note vowel of さ or an overly early arrival at the next note. The glide starts at most 48 ms before the next gate. Multi-point pitch curves take priority. Rising and falling transitions were measured. Listening evaluation is pending.

<a id="es"></a>
## Español

El objetivo es un canto inteligible con transiciones, respiración y dinámica naturales. Compare step.wav y legato.wav con el mismo nivel RMS. Escuche si la vocal de さ salta de tono o llega demasiado pronto a la siguiente nota. La transición comienza como máximo 48 ms antes del cambio. Las curvas de varios puntos tienen prioridad. Se midieron ascensos y descensos. La evaluación auditiva sigue pendiente.

<a id="zh"></a>
## 简体中文

目标是让歌词清晰，音高衔接、呼吸和力度自然。请对比均方根电平匹配的 step.wav 和 legato.wav，留意「さ」的母音在三个音符之间是否突变或过早到达下一个音高。过渡最多提前 48 毫秒开始，优先保留多点音高曲线。已测量上行和下行，听感尚未评估。

### PowerShell · Python 3.11+

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
$r = "legato-demo"
python "$d/check_legato.py" $r
python "$d/negotiate.py" --strict --mix --ipa-choices "$d/melisma.json" "$d/melisma.ostf" "$r/preview" python "$d/continuous.py" --singer extended --soft-s --soft-onset --glottal --legato
```

Use a new directory. The test writes two matched lead previews, the original unscaled stems, mixes and joins.json. RMS matching uses the quieter lead as the reference. It does not guarantee equal perceived loudness.

```text
Song frame     24000      57696   60000      105696  108000      156000
IPA            a ────────────────────────────────────────────────────┤
MIDI + cents   62 + 0 ──────╱ 65 + 50 ──────────╱ 69 − 25 ───────────┤
```

| Gate frame | Direction | −60 ms | −36 ms | −24 ms | −12 ms | +20 ms |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 60000 | ↑ | 294.48 | 301.89 | 322.15 | 345.32 | 358.21 |
| 108000 | ↑ | 358.21 | 369.23 | 390.24 | 417.39 | 432.43 |
| 60000 | ↓ | 440.37 | 428.57 | 400.00 | 375.00 | 358.21 |
| 108000 | ↓ | 358.21 | 350.36 | 324.32 | 301.89 | 289.16 |

Values are approximate Hz from 12 ms windows with integer period fitting. They test direction only. Longer windows separately check steady pitches within 0.5 Hz.

### Engine scope

- --legato requires --glottal. The glottal-legato- engine ID prefix separates rendering receipts and IPA maps. This changes engine interpretation only. The [pitch plan](pitch-plan.md) still describes score targets.
- Both events must share a lyric unit and unnamespaced IPA vowel and meet at consecutive note gates. Each note has zero or one curve point. Its fixed cents offset contributes to the interval. Skip unisons, leaps over an octave and transitions shorter than 10 ms.
- The transition occupies at most half the preceding in-note vowel and at most 2304 frames of declared lookahead. For normalized progress t, the added cents equal the interval times t²(3−2t). The phase continues across the boundary.
- The middle-note edit rerendered from frame 57696 and reused the lower voice. PCM and checkpoint comparisons passed. The multi-point control mix was byte-identical with the option on and off.
- Evaluate intelligibility, pitch joins, consonants, breath and dynamics separately on matched examples. Record language, singer and listener judgments separately from waveform tests. Mixed-language pronunciation and commercial engine behavior remain unverified.
