# singing-transfer/2 · selectionApproximations

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/cast-ranges.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/cast-ranges.md) [![Español](../../../../../images/nav/lang-es.svg)](cast-ranges.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/cast-ranges.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/cast-ranges.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[CLI](../../../../../../examples/sdk/offline-singing/stored_ranges.mjs) · [Test](../../../../../../examples/sdk/offline-singing/check_cast_ranges.py) · [IPA](../../../../../../examples/sdk/offline-singing/compact.json)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_cast_ranges.py" cast-test
$p="cast-test"
$pin=Get-Content "$p/pin.txt"
node "$d/stored_ranges.mjs" "$p/voices.ostfp" $pin extended compact allow-approximation "$p/ranges.json" cast-playback
Get-Content cast-playback/3/selection.json
~~~

~~~text
Windows x64 · Node 24.19.0 · CPython 3.12.14 · TypeScript SDK 1.1.27
PPQ 960       1920           2760       2880
frame         53459          83730      87491
lead compact  | en ɑ → a     |          |
lower compact | en ɑ → a                |
window 3                     [0, 3761) frames
compact       ja ɯ → u   en ɑ → a   zh y → i   fr ɛ → e
A.wav         compact + extended   RMS 2048.001   peak 5274
B.wav         extended + compact   RMS 2048.006   peak 5339
mono PCM16 · 48 kHz · 148104 frames each · 2 × 8 windows · 32 stems + 16 mixes
~~~

## ja

[音程移行の比較](approach.md#ja)

[区間再合成](fresh-ticks.md#ja)と保存再生の両方で、selection.json の各声部に selectionApproximations を追加しました。startFrame と endFrame は元の音素の絶対位置です。offsetFrames と frameCount は選択範囲と重なる部分の先頭からの相対位置と長さです。終端は含みません。区間3では下声を compact にした場合だけ英語の置換が残ります。元の approximations と exact の拒否判定は声部全体が対象です。

A.wav と B.wav は歌手を交換し、全体の実効値をそろえた比較用です。正規化前の再合成を保存PCMと照合しました。音素の重なりは音響的な影響範囲を示しません。発音品質・聴感・実機DAW・リアルタイムは未評価です。

## en

[Pitch approach](approach.md#en)

[Regeneration](fresh-ticks.md#en) and playback add selectionApproximations to each stem in selection.json. Original absolute startFrame and endFrame remain intact. offsetFrames and frameCount locate the overlap relative to the selection start, excluding the end. In window 3 only a compact lower voice retains the English mapping. Whole-voice approximations and exact rejection still apply.

A.wav and B.wav swap singers at matched overall RMS. Regenerated audio was checked against stored PCM before scaling. Event overlap does not measure acoustic influence. Pronunciation quality, listening, DAWs and real-time use remain untested.

## es

[Transición de tono](approach.md#es)

La [resíntesis](fresh-ticks.md#es) y la reproducción añaden selectionApproximations a cada voz de selection.json. startFrame y endFrame siguen siendo absolutos. offsetFrames y frameCount sitúan el solapamiento desde el inicio de la selección, sin incluir el extremo final. En el intervalo 3 solo la voz inferior compact conserva la sustitución inglesa. approximations y el rechazo de exact siguen cubriendo toda la voz.

A.wav y B.wav intercambian cantantes con igualación RMS global. Se comparó el PCM antes del ajuste. El solapamiento no mide el efecto acústico. No se evaluaron pronunciación, escucha, DAW ni tiempo real.

## zh

[音高过渡](approach.md#zh)

[重新合成](fresh-ticks.md#zh)和保存音频播放均在 selection.json 各声部增加 selectionApproximations。startFrame 和 endFrame 保留原始绝对位置。offsetFrames 和 frameCount 给出相对选区起点的重叠位置与长度，不含终点。在区间 3 中，仅下声部使用 compact 时保留英语替换。approximations 和 exact 拒绝条件仍针对整个声部。

A.wav 和 B.wav 交换歌手并匹配整体 RMS。调整前已对比重新合成与保存的 PCM。事件重叠不代表声学影响范围。尚未评估发音质量、听感、实际 DAW 或实时运行。
