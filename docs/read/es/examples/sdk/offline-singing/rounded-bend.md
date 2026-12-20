# OSTF 6.0.0 · offline-singing/0.2 · /i/ ↔ /u/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/rounded-bend.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/rounded-bend.md) [![Español](../../../../../images/nav/lang-es.svg)](rounded-bend.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/rounded-bend.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/rounded-bend.md)

[Español](#es)


[息継ぎと音程 / Breath and pitch / Aire y altura / 换气与音高](breath-curve.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_rounded_bend.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Harmonics](harmonic-blend.md) · [MIDI 83–84](high-round.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_rounded_bend.py rounded-demo
```

```text
mixed-bends.ostf     す    ah    sí    où    est
IPA                  sɯ    ɑ     si    u     ɛ
MIDI                             74 ↗ 76 ↗ 77
frame @ 48 kHz                     156000
A   --close-support --close-join --vowel-blend
B   A + --curve-join
extended-ab.wav       A → 500 ms → B
compact-wide-ab.wav   A → 500 ms → B
```

measurements.json · F0 level range (dB) · 20 ms Hann · −60, −30, −15, 0, +15, +30, +60 ms

Singer | MIDI | i → u A | i → u B | u → i A | u → i B
---|---:|---:|---:|---:|---:
extended | 72 | 10.26 | 2.86 | 9.94 | 1.62
extended | 76 | 7.14 | 3.92 | 23.60 | 4.55
extended | 79 | 4.52 | 4.55 | 21.26 | 2.02
extended | 81 | 3.78 | 4.00 | 20.90 | 3.34
compact-wide | 72 | 6.62 | 1.18 | 7.24 | 2.31
compact-wide | 76 | 9.60 | 3.46 | 20.60 | 3.80
compact-wide | 79 | 2.63 | 2.47 | 21.86 | 2.46
compact-wide | 81 | 3.74 | 3.79 | 21.15 | 2.38

<a id="ja"></a>
## 日本語

スペイン語の「sí」からフランス語の「où」へ移る主旋律を、実効値をそろえて比較します。B は指定した音高が連続するとき、最後の30 msで次の母音の第2共鳴に合わせて基音の補強を移します。表は基音の音量幅です。MIDI 76の順方向はスコア全体で測り、逆方向と別の音高は合成器だけで確認しました。高音の順方向では幅が最大約0.22 dB増えた例があります。MIDI 83・84の予備測定では途中に落ち込みが残りました。発音と自然さは未試聴です。

<a id="en"></a>
## English

Compare the RMS-matched leads at sí → où. Both modes raise the support ceiling smoothly above 790 Hz, up to 1050 Hz and at most 80% of the second formant. B moves the resonator between the two allowed centers over the last 30 ms of an eligible close vowel. Matching authored pitches and the two-bank vowel blend permit a lower second formant. Regenerate caches for closesupport2 and curveblend5.

Only forward MIDI 76 uses the full score. Other pitches use short renderer probes and reverse rows swap IPA only in the renderer. Some forward ranges grew by up to 0.22 dB. Exploratory MIDI 83–84 probes still showed dips. Listening is pending.

<a id="es"></a>
## Español

Compare las voces con el mismo nivel RMS al pasar de «sí» a «où». B adapta el refuerzo de la fundamental al segundo formante de la vocal siguiente durante 30 ms. Solo la dirección i → u en MIDI 76 usa la canción completa. En algunas pruebas ascendió la variación hasta 0,22 dB. En MIDI 83 y 84 aún hubo caídas. Falta evaluar la pronunciación y la naturalidad de oído.

<a id="zh"></a>
## 简体中文

比较均方根电平匹配的主唱从「sí」到「où」的变化。B 在最后 30 ms 根据下一个元音的第二共振峰调整基频补强。仅 MIDI 76 正向使用完整歌曲，其他音高及反向只测试合成器。部分正向测试的电平极差增加约 0.22 dB。MIDI 83、84 仍有下降。尚未试听评估。
