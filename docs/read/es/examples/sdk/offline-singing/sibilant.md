# Offline singing 0.2 · --glottal --sibilant

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/sibilant.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/sibilant.md) [![Español](../../../../../images/nav/lang-es.svg)](sibilant.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/sibilant.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/sibilant.md)

[Español](#es)


[連続する s / Repeated s / Serie de s / 连续的 s](s-chain.md)

[s の末尾 / End of s / Final de s / s 的尾部](s-release.md)

[s と母音の共鳴 / s and vowel resonance / s y resonancia / s 与元音共鸣](sibilant-support.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_sibilant.py) · [Glottal source](glottal.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「さいせいを」の「さ」と「せ」で、子音から母音へ移る瞬間を比較します。before.wav と after.wav は主旋律全体の実効音量をそろえています。新方式では「s」の摩擦音を2つの帯域に集め、直後の母音に短い息の成分を加えます。母音の開始位置は変わりません。子音が耳に刺さらないか、息が強すぎないか、母音の始まりが聞き取れるかを比較してください。聴感評価は未実施です。

<a id="en"></a>
## English

Compare the s-to-vowel transitions in さ and せ using the RMS-matched lead files before.wav and after.wav. The option concentrates friction in two bands and briefly excites the following vowel resonances with airflow noise. Vowel onsets stay fixed. Listen for excessive hiss, breath or a masked onset. Listening evaluation is pending.

<a id="es"></a>
## Español

Compare las transiciones de s a vocal en さ y せ con before.wav y after.wav, igualados en nivel RMS. La fricción se concentra en dos bandas y un soplo breve excita las resonancias de la vocal siguiente. Se conserva el inicio de cada vocal. Escuche si el ruido o el soplo ocultan el inicio. La evaluación auditiva sigue pendiente.

<a id="zh"></a>
## 简体中文

用均方根电平匹配的 before.wav 和 after.wav 对比「さ」和「せ」的辅音与母音衔接。新选项将摩擦声集中在两个频带，并在紧随其后的母音开头加入短暂气声。母音起点不变。试听时请留意嘶声或气声是否过强、母音起点是否清晰。听感尚未评估。

### PowerShell · Python 3.11+

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
$r = "sibilant-demo"
python "$d/check_sibilant.py" $r
python "$d/negotiate.py" --strict --mix "$r/song.ostf" "$r/preview" python "$d/continuous.py" --singer extended --soft-s --soft-onset --glottal --legato --sibilant
```

Use a new directory. The test saves the two matched previews, the unscaled stems, two-voice mixes and measurements.json. RMS matching does not guarantee equal perceived loudness.

```text
48 kHz frame   21000  24000               102000    108000
IPA            s ───── a ───── i ───────── s ─────── e ───── i ───── o
airflow                └ 12 ms                       └ 12 ms
```

| Join | 4–12 kHz share before → after | First vowel ms RMS before → after |
| --- | ---: | ---: |
| s → a | 21.31% → 87.50% | 2.81 → 623.94 |
| s → e | 18.36% → 85.44% | 9.56 → 391.35 |

Frequency share uses a centered 20 ms Hann window on each consonant and non-DC spectral power. RMS uses unscaled signed 16-bit samples. Measurements describe this fixture only.

### Engine scope

- --sibilant requires --glottal. The engine ID gains a -sibilant suffix before /1. Bind IPA maps to the new identity. The score, inventory and engine transport stay unchanged.
- Band-pass centers are 5700 and 8800 Hz. Smooth attack and release are capped at 7 and 6 ms and half the consonant. At a contiguous vowel, noise passes through that vowel’s resonators for at most 12 ms and half of each neighboring event. A rest clears the history.
- The test checks 200- and 6000-frame consonants, resumption at the vowel, a one-tick gap, an unchanged lower stem and byte-identical partial and fresh mixes. No language accuracy or real-time result is implied.
