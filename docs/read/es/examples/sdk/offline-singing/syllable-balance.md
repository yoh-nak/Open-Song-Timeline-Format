# OSTF 6.0.0 · offline-singing/0.2 · はな、ひら、ふわ

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/syllable-balance.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/syllable-balance.md) [![Español](../../../../../images/nav/lang-es.svg)](syllable-balance.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/syllable-balance.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/syllable-balance.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_syllable_balance.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [A](jet-balance.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_syllable_balance.py syllable-demo
```

```text
flowers.ostf   はな はな   ひら ひら   ふわ ふわ    125 BPM
               h a        ç i        ɸ ɯ
ms            -60     -15   0       30        80
               [ RMS C ]    |       [ RMS V   ]
A              --jet-balance
B              A + --syllable-balance
duet-ab.wav    A  →  500 ms  →  B      mono 48 kHz s16
```

20 log₁₀(C/V) · measurements.json · dB

Singer | IPA | Δ A | Δ B | Range A | Range B
---|---|---:|---:|---:|---:
extended | h | 2.11 | 0.66 | 1.06 | 0.73
extended | ç | 1.58 | 1.07 | 5.19 | 4.09
extended | ɸ | 1.97 | 0.62 | 6.02 | 4.60
compact-wide | h | 1.51 | 0.58 | 1.67 | 1.51
compact-wide | ç | 2.17 | 1.32 | 7.07 | 5.39
compact-wide | ɸ | 2.19 | 0.70 | 4.78 | 3.35

<a id="ja"></a>
## 日本語

同じスコアの二声と各声部を、全体のRMSをそろえて比較できます。子音の息が母音に埋もれないか、繰り返したときの強弱が残るかを聴き比べます。Δ は反復間の音量比の差、Range は3音高と3開始位置での最大値と最小値の差です。B は同じノートの母音が直結する場合に限り、子音の内側を最大±1.2 dB調整します。先読みは200 ms増えます。母音と再開状態は一致しました。自然さは未試聴です。

<a id="en"></a>
## English

Compare the RMS-matched duet and solo pairs for masked breaths and lost accents. Δ measures the absolute change in contrast on repetition. Range spans MIDI 53, 65 and 72 at frames 24000, 51746 and 176603. B adjusts only the interior of fresh 30–100 ms consonants followed immediately by a same-note vowel longer than 80 ms. The correction tapers at the limits and stays within ±1.2 dB. The engine adds 200 ms of lookahead. Vowels and checkpoints matched exactly. Listening remains pending.

<a id="es"></a>
## Español

Compare el dúo y las voces por separado con el mismo nivel RMS. Escuche si se distingue el aire y se conserva el acento al repetir. Δ mide la diferencia absoluta entre repeticiones y Range la amplitud entre tres alturas y tres posiciones. B ajusta hasta ±1,2 dB el interior de la consonante si sigue una vocal contigua de la misma nota. Requiere 200 ms más de anticipación. Las vocales y los estados de reanudación coinciden. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

分别试听均方根电平一致的二重唱和单声部，留意重复时气声是否被元音掩盖、重音是否保留。Δ 表示两次发音的音量比之差的绝对值，Range 表示三个音高和三个起点组合下的极差。B 仅在同一音符内紧接元音时调整辅音内部，幅度不超过 ±1.2 dB，额外前瞻 200 ms。元音和恢复状态完全一致。尚未进行听感评估。
