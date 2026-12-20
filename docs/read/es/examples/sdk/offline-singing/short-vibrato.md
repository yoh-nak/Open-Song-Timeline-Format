# OSTF 6.0.0 · offline-singing/0.2 · み + vibrato

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/short-vibrato.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/short-vibrato.md) [![Español](../../../../../images/nav/lang-es.svg)](short-vibrato.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/short-vibrato.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/short-vibrato.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_short_vibrato.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Legato](close-join.md) · [25 ms](vowel-chain.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_short_vibrato.py short-demo
```

```text
A   --glottal --legato --nasal-m --close-support
    --vibrato --vibrato-level --vibrato-join
B   A + --close-join

frame @ 48 kHz      60000     62400
split.ostf       79   |  79   | 79
moving.ostf      75   |  79   | 75
                      ← 50 ms →
extended-held-ab.wav    A → 500 ms → B
extended-moving-ab.wav  A → 500 ms → B
compact-held-ab.wav     A → 500 ms → B
compact-moving-ab.wav   A → 500 ms → B
```

split.ostf · measurements.json · MIDI 79 · 120 → 60 BPM

Singer | Δ F0 level at frame 61200 (dB) | Vibrato peak-to-peak (cents)
---|---:|---:
extended | 21.89 | 44.50
compact | 24.90 | 44.62

<a id="ja"></a>
## 日本語

「み」を3音に伸ばし、中央に50 msの短い音を置きます。各組の主旋律は実効値をそろえています。B は同じ歌詞単位の同じ母音が連続するとき、共鳴を保ちます。表は音量調整前の中央の基音レベルの変化と、最後の音の開始10〜250 ms後の揺れ幅です。同音で3分割した主旋律は1音の場合と一致しました。聴感は未評価です。

<a id="en"></a>
## English

Listen for a dip in the middle of the RMS-matched lead pairs. B carries resonance through eligible same-unit vowels across the short middle note. The table measures the fundamental in a 20 ms Hann window before matching, then vibrato depth 10–250 ms into the final note. For equal pitches, lead PCM matched one sustained note with the same initial event ID. Listening is pending.

<a id="es"></a>
## Español

Compare las voces principales al mismo nivel RMS. B mantiene la resonancia de la vocal dentro de la misma unidad de letra durante la nota corta. La tabla mide el cambio de nivel de la fundamental antes de igualar el volumen y la amplitud del vibrato entre 10 y 250 ms tras el inicio de la última nota. Tres notas iguales dieron las mismas muestras que una sola. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

试听均方根电平匹配的主唱，留意中间短音是否变弱。B 在同一歌词单元的相同元音连续演唱时延续共鸣。表中为匹配音量前短音中央的基频电平变化，以及末音开始后 10 至 250 ms 的颤音幅度。三个同音与一个持续音的主唱采样一致。尚未试听评估。
