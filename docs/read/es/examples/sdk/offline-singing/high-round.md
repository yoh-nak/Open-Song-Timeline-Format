# OSTF 6.0.0 · offline-singing/0.2 · MIDI 83–84

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/high-round.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/high-round.md) [![Español](../../../../../images/nav/lang-es.svg)](high-round.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/high-round.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/high-round.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_high_round.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [MIDI 72–81](rounded-bend.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_high_round.py high-demo
```

```text
mixed-bends.ostf    す  ah  sí  où  est
MIDI                        82 ↗ 84 ↗ 85
frame @ 48 kHz                156000
A   --close-support --close-join --vowel-blend
B   A + --curve-join
extended-ab.wav       A → 500 ms → B
compact-wide-ab.wav   A → 500 ms → B
```

MIDI 84 · /i/ → /u/ · 20 ms Hann · −75…+15 ms / 3 ms · 31 windows · 2-cent grid

Singer | F0 range A (dB) | B at d04a96278 (dB) | B now (dB) | B max absolute error (cents), old → new
---|---:|---:|---:|---:
extended | 3.50 | 11.28 | 2.77 | 27.8 → 12.0
compact-wide | 1.33 | 6.26 | 1.01 | 25.8 → 11.6

<a id="ja"></a>
## 日本語

「sí」から「où」にかけて声が細くならないか、主旋律の実効値をそろえて比較します。実行例は接続処理を切った A と有効にした B を生成します。旧版の値は同じ B の要求を旧版の合成器に渡して別途測定しました。新版は高音で前後の母音を支える共鳴を並行して合成し、最大60 msかけて切り替えます。逆方向とMIDI 83は合成器だけの試験です。自然さは未試聴です。

<a id="en"></a>
## English

Listen for thinning in the RMS-matched leads. The example generates A and B. The historical column replays the B request through render at d04a96278. F0 range is measured at the written pitch. The error column estimates local pitch within ±50 cents. This search cannot exclude octave errors.

For fully blended close vowels with a low second formant, curveblend5 gradually switches from a swept support filter to two parallel filters between 900 and 980 Hz. The normal 30 ms overlap grows to 60 ms on this fixture. The filters hand off at the existing checkpoint. Rebuild earlier caches. MIDI 83 and reverse transitions are renderer probes. Listening is pending.

<a id="es"></a>
## Español

Compare las voces principales con el mismo nivel RMS entre «sí» y «où». El ejemplo genera A y B. La columna histórica se midió por separado con la misma solicitud B en la versión anterior. Dos resonancias en paralelo permiten una transición de hasta 60 ms en este ejemplo. La dirección inversa y MIDI 83 se probaron solo en el sintetizador. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

比较均方根电平匹配的主唱从「sí」到「où」的变化。示例生成 A 和 B。旧版数据来自相同 B 请求的单独测试。新版并行合成前后两个元音的低频共鸣，本例过渡最长 60 ms。反向和 MIDI 83 仅在合成器中测试。尚未试听评估。
