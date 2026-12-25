# 雨 → eau · offline-singing/0.2 · --sweep-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/swept-level.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/swept-level.md) [![Español](../../../../../images/nav/lang-es.svg)](swept-level.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/swept-level.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/swept-level.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Host and test](../../../../../../examples/sdk/offline-singing/check_swept_level.py) · [External excerpts](../../../../../../examples/sdk/offline-singing/checkpoint_excerpt.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_swept_level.py sweep-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · s16le · A4 → G4
B−80 ms      B−60 ms         B−40 ms              B         B+10 ms
| reference  |                 | gain ≤ 0 dB       | /o/       |
                                 peak above reference (dB)
                B (frame)        extended /y o/      compact /i o/
100 BPM         203040           5.06 → 2.44         5.95 → 2.25
 90 BPM edit    203200           5.16 → 2.54         6.08 → 2.26
sweep-test/compare.html
~~~

## ja

[母音の語尾](vowel-release.md#ja) と同じスコアで、長く伸ばす「eau」に入る前の音量の山を抑えます。`--sweep-level` は `--legato --syllable-slide` が必須で、`--vowel-blend` とは併用できません。別のエンジンIDを使い、先読みを最低40 ms確保します。異なる音節の母音が各100 ms以上続き、明示したピッチカーブがない場合に、境界直前の40 msで最大4 dB下げます。

表は直前の安定部分に対する5 ms RMSの最大上昇量です。境界前50 msと後10 msの発振周波数は補正前後で一致しました。外部プロセスの8区間、テンポ編集後の2声部とミックスも全曲合成と一致しました。比較試聴、言語別の明瞭度、実DAW、リアルタイムは未評価です。

## en

Use the [same score](vowel-release.md#en) to ease peaks entering “eau”. Optional `--sweep-level` requires `--legato --syllable-slide` and excludes `--vowel-blend`. The engine ID changes and lookahead is at least 40 ms. For connected distinct syllable vowels lasting at least 100 ms each without authored pitch curves, reduce peaks by up to 4 dB in the last 40 ms before the change.

The table reports maximum 5 ms RMS rise over the steady reference. Oscillator frequencies matched from 50 ms before to 10 ms after the boundary. Eight external excerpts, edited stems and mix matched full renders. Listening, intelligibility, DAW and real-time use remain untested.

## es

Con el [mismo ejemplo](vowel-release.md#es), `--sweep-level` suaviza picos antes de «eau». Requiere `--legato --syllable-slide` y excluye `--vowel-blend`. Cambia el ID y reserva al menos 40 ms de anticipación. Entre vocales distintas de sílabas consecutivas de al menos 100 ms cada una sin curvas de tono, atenúa hasta 4 dB en los últimos 40 ms.

La tabla muestra la subida máxima del RMS de 5 ms respecto al nivel estable. Coincidieron las frecuencias del oscilador desde 50 ms antes hasta 10 ms después del cambio. Ocho fragmentos externos, las voces editadas y la mezcla coincidieron con la síntesis completa. Faltan pruebas de escucha, inteligibilidad, DAW y tiempo real.

## zh

沿用[同一示例](vowel-release.md#zh)，用 `--sweep-level` 降低进入“eau”之前的峰值。需要 `--legato --syllable-slide`，不能与 `--vowel-blend` 同用。引擎ID改变，至少前瞻40 ms。不同音节的相邻元音各持续至少100 ms且没有指定音高曲线时，在转换前40 ms内最多衰减4 dB。

表中为5 ms RMS相对稳定段的最大升幅。边界前50 ms到后10 ms的振荡频率保持一致。外部进程的8个片段、变速后的声部和混音均与完整合成一致。尚未评估听感、语言清晰度、实际DAW及实时运行。
