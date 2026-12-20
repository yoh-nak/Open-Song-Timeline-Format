# OSTF 6.0.0 · offline-singing/0.2 · 25 ms × 3

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vowel-chain.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vowel-chain.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-chain.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vowel-chain.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vowel-chain.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_vowel_chain.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [50 ms](short-vibrato.md) · [--curve-join](curve-join.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_vowel_chain.py chain-demo
```

```text
A   --glottal --legato --nasal-m --close-support
    --vibrato --vibrato-level --vibrato-join
B   A + --close-join

frame @ 48 kHz       60000  61200  62400  63600
split.ostf        79   | 79   | 79   | 79   | 79
moving.ostf       75   | 77   | 79   | 77   | 75
single.ostf       79 ───────────────────────────
extended-held-ab.wav     A → 500 ms → B
extended-moving-ab.wav   A → 500 ms → B
compact-held-ab.wav      A → 500 ms → B
compact-moving-ab.wav    A → 500 ms → B
```

split.ostf · measurements.json · MIDI 79 · 120 → 60 BPM

Singer | Δ F0 level at frame 61800 (dB) | Vibrato peak-to-peak (cents)
---|---:|---:
extended | 21.85 | 44.66
compact | 24.84 | 44.58

<a id="ja"></a>
## 日本語

「み」を伸ばす途中で音が細くならないか、音量をそろえた主旋律で比べます。B では同じ歌詞単位の同じ母音が続く間、共鳴の強さを全体の長さで決めます。表は音量調整前の中央の基音レベルの差と、最後の音の開始10〜250 ms後のビブラート幅です。同音5分割と1音の主旋律は全サンプルが一致しました。自然さは未試聴です。旧版の再開データは再生成してください。

<a id="en"></a>
## English

Compare RMS-matched leads for dips in the middle of み. B uses the uninterrupted same-unit vowel duration. Support rises between 60 and 100 ms of total duration with 30 ms outer ramps. Reattacks, explicit pitch curves and steps ineligible for legato break the chain. The table measures the middle note in a 20 ms Hann window before matching and vibrato 10–250 ms into the final note. Five equal gates matched one sustained lead exactly. Listening is pending.

The closejoin4 engine requires fresh renders. The +close-join/2 extension replaces the previous flag with elapsed frames capped at 4800 and retains two filter samples (little-endian Hdd, 18 bytes). Lookahead is at least 100 ms. The renderer-only edge probes split the first and last samples into individual gates and resume at three offsets per duration.

<a id="es"></a>
## Español

Compare las voces principales con el mismo nivel RMS. B calcula el refuerzo según la duración total de la vocal continua en una misma unidad de letra. La tabla mide el cambio de nivel de la fundamental antes de igualar el volumen y el vibrato entre 10 y 250 ms tras empezar la última nota. Cinco notas iguales y una sola dieron muestras idénticas. Regenere los estados de reanudación anteriores. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

试听均方根电平匹配的主唱，留意连续短音是否变弱。B 根据同一歌词单元内相同元音的连续总时长调整共鸣。表中为音量匹配前中间音的基频电平差和末音开始后 10 至 250 ms 的颤音幅度。五个同音与一个持续音的主唱采样一致。旧版恢复数据需重新生成。尚未试听评估。
