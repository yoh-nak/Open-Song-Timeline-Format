# OSTF 6.0.0 · offline-singing/0.2 · --tap-curve

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/tap-curve.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/tap-curve.md) [![Español](../../../../../images/nav/lang-es.svg)](tap-curve.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/tap-curve.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/tap-curve.md)

[Español](#es)


[「ひろ」の音量 / Tap level / Nivel de la vibrante simple / 闪音音量](tap-level.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_tap_curve.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Short taps](short-tap.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_tap_curve.py tap-bend-demo
```

```text
bent.ostf             さ       ら       さ       ら      と
IPA                   sa      ɾa       sa      ɾa      to
MIDI note             63      70       70      63      62
BPM                   120  →  60
A                     --tap-r --tap-smooth
B                     A + --tap-curve
extended-ab.wav       A → 500 ms → B
compact-wide-ab.wav   A → 500 ms → B
after/mix.wav         B + harmony
```

measurements.json · MIDI · 48 kHz · 0% = ɾ onset · 100% = vowel onset

Singer | Target | Frames | A 10% | B 10% | B 50% | B 140%
---|---|---:|---:|---:|---:|---:
extended | 63.95 → 69 | 600 | 67.06 | 64.07 | 67.35 | 69.01
extended | 69 → 64 | 1600 | 63.26 | 68.86 | 66.92 | 63.95
compact-wide | 63.95 → 69 | 600 | 67.06 | 63.95 | 67.06 | 69.01
compact-wide | 69 → 64 | 1600 | 63.26 | 68.7 | 67.06 | 63.95

<a id="ja"></a>
## 日本語

二つの「ら」で、子音だけが別の高さに飛ばないかを聴き比べます。主旋律の実効値をそろえました。B は直前の母音が終わる直前の音高から、次の母音の開始音高へ移ります。子音開始と同時の段階変化は直前の母音に含めません。表は8 msの窓による推定で、周囲の音も含みます。主旋律の音高を変えずに受け側のノートとカーブを半音ずつ逆に動かすと、全サンプルが一致しました。自然さは未試聴です。

<a id="en"></a>
## English

Compare the two taps in the RMS-matched leads. B requires --tap-smooth. On contiguous pre-note taps between distinct lyric units it samples the departing curve at the left limit of the consonant onset and the arriving curve at note-on. Linear values use rendered frames. A missing curve contributes zero cents. Present curves must start at note-on and stay within the note. The existing duration taper and one-octave interval limit apply. Intervening points after the outgoing vowel ends do not drive the tap. Authored data stays intact.

The +tap-curve/1 state extension adds eight bytes for the incoming offset in cents. A 50-cent edit changed the pre-note tap, preserved earlier audio and matched the fresh mix. The table uses 8 ms local correlation estimates. Listening is pending.

<a id="es"></a>
## Español

Compare la entrada de las dos sílabas «ら» al mismo nivel RMS. B enlaza la altura justo antes de la consonante con la altura inicial de la vocal siguiente. Un salto en el inicio de la consonante no se aplica a la vocal anterior. La tabla usa ventanas de 8 ms. Al compensar un semitono de la nota con la curva, las muestras de la voz principal coincidieron. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

比较均方根电平匹配的两次「ら」起音。B 从辅音开始前的音高过渡到下一元音的起始音高。辅音起点处的阶梯变化不计入前一元音。表中采用 8 ms 窗口估算音高。将后一个音符与曲线反向调整一个半音后，主唱采样完全一致。尚未试听评估。
