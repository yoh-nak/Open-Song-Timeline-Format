# Offline singing 0.2 · --glottal --mora-nasal

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/mora-nasal.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/mora-nasal.md) [![Español](../../../../../images/nav/lang-es.svg)](mora-nasal.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/mora-nasal.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/mora-nasal.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_mora_nasal.py) · [Slide](syllable-slide.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「あおいほん」の最後の「ん」に独立した音符と IPA ɴ を指定します。発音の一例で、歌詞からの自動変換はありません。--mora-nasal には --glottal が必要です。未対応の歌手では厳格モードが合成前に該当音素を報告します。

同じ book.ostf から作った主旋律の実効値をそろえました。close.wav は二つの響きを重ね、sweep.wav は共鳴を連続的に変えます。下図は後者の「ん」を100 msごとに測った実効値です。二声は sweep/mix.wav です。自然さと明瞭度は未評価です。

<a id="en"></a>
## English

Assign the last ん of あおいほん its own note and timed IPA ɴ. This is one pronunciation choice. There is no automatic transcription. --mora-nasal requires --glottal. Strict mode reports an unsupported phone before rendering.

Compare RMS-matched leads from book.ostf. The two resonances overlap in close.wav and shift continuously in sweep.wav. The diagram shows 100 ms RMS windows for the latter nasal. Hear both voices in sweep/mix.wav. Naturalness and intelligibility remain unrated.

<a id="es"></a>
## Español

La última ん de あおいほん tiene una nota propia y el sonido IPA ɴ con tiempos explícitos. Es una pronunciación posible sin transcripción automática. --mora-nasal requiere --glottal. El modo estricto identifica el sonido no admitido antes de sintetizar.

Compare las voces principales de book.ostf con el mismo nivel eficaz. En close.wav se superponen dos resonancias y en sweep.wav la resonancia cambia de forma continua. El gráfico muestra el nivel eficaz de la nasal de sweep.wav cada 100 ms. La mezcla está en sweep/mix.wav. Falta evaluar la naturalidad y la inteligibilidad.

<a id="zh"></a>
## 简体中文

「あおいほん」末尾的「ん」有独立音符，明确标注 IPA ɴ 和起止时间。这只是一种读法，没有自动转写。--mora-nasal 需要 --glottal。严格模式在合成前报告不支持的音素。

两段主旋律来自同一份 book.ostf，整体有效值已匹配。close.wav 叠加两组共鸣，sweep.wav 连续改变共鸣。下图是后者鼻音每 100 ms 的有效值。双声部见 sweep/mix.wav。自然度与清晰度尚未听评。

```text
48 kHz · PCM s16le · 120 → 60 BPM
lead    h [150000,156000)  o [156000,204000)  ɴ [204000,252000)
lower                                          ɴ [204000,252000)
ɴ RMS   ▆ ▇ ▇ ▇ █ ▇ ▇ ▆ ▅ ▃
        6822 7595 7910 8114 8441 8054 8096 7192 5138 2762
ɴ F0    100–150 ms  329.63 Hz    vibrato 325.67–333.67 Hz
o RMS   −10…0 ms    close 5568   sweep 7716
```

```sh
PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_mora_nasal.py book-output
```

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_mora_nasal.py book-output
```
