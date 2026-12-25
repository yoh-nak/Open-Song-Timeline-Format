<a id="offline-singing-preview--ostf-600"></a>
# 离线歌声合成预览 · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/singing/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

[ɑ → s · i → y → ɛ](../../../../../../examples/sdk/singing/early-release.md#zh) · [IPA 24/48 kHz](../../../../../../examples/sdk/singing/timed-ipa.md#zh) · [120 → 80 → 150 BPM](../../../../../../examples/sdk/singing/tempo.md#zh)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../examples/sdk/singing/README.md)



```sh
# From the repository root, with sdk/python/src on PYTHONPATH
python examples/sdk/singing/check.py
python examples/sdk/singing/preview.py preview-out
python examples/sdk/singing/preview.py solo-out --score examples/sdk/singing/voices.ostf --tracks lead
```

[Score](../../../../../../examples/sdk/singing/voices.ostf) · [CLI](../../../../../../examples/sdk/singing/preview.py) · [Checks](../../../../../../examples/sdk/singing/check.py) · [SDK](../../../../../../sdk/python/src/ostf_sdk/_singing.py)

```text
tick     0     960   1920  2880  3840  4800  5760  6720  7680
IPA      a     o     mi    so    la    la    mi    a
         ja    ja    en    en    zh    es    es    ja
upper    F4    A4    C5    Bb4   A4    G4    F4    F4
lead     D4    F4    A4    G4    F4    E4    D4    D4
lower    D3    F3    A3    G3    F3    E3    D3    D3
```

图中三个声部共唱八个音节。请选择新目录，比较 warm.wav 和 bright.wav 的同一段五秒音频。source.ostf 保留原始字节。voices.mid 包含 UTF-8 歌词事件。可在 plan.json 查看语言、替代发音和转换损失。MIDI 省略音素和音色。

这是 Python 内部原型。请选择含 1–256 个阶梯式速度事件的单旋律音轨，为每个音节提供国际音标。暂不支持的音节替换为 ə。暂不支持按语言注音、声调、演唱表情播放或实时切换。以上是默认歌词预览的条件。使用 --timed-ipa 读取显式 IPA 事件及支持范围内的音高曲线。

<a id="preview-limits"></a>
### 预览范围

支持 1–8 条音轨、≤1 MiB、≤60 秒、整数 MIDI 音高 36–84 和 ≥25 毫秒的发音时长。每个对齐关系包含一个歌词单元，后续音符延续元音。支持 a i u e o ə ɯ ɑ y ɛ，之前可加一个 m n s h l p t k b d ɡ ɾ ɕ ç ɸ t͡ɕ t͡s。独立的 ɴ 也支持 ん 和 ン。辅音为近似。无音素标记时支持单个元音假名、元音符号、ぱぴぷぺぽ、たちつてと、かきくけこ、ばびぶべぼ、だでど、がぎぐげご、らりるれろ、さしすせそ、はひふへほ、まみむめも、なにぬねの 中的单个假名及对应片假名。含糊的国际音标、缺失的链接和重叠会报错。合成采用发音时长和音节，其他语义请查阅原件。MIDI 格式 1 需要单一受支持的拍号。请在接收编辑器中检查 UTF-8 和一字多音的解释。工程转换和外部编辑器测试不在范围内。

设计参考 [声源与声道滤波](https://www.fon.hum.uva.nl/praat/manual/Source-filter_synthesis_2__Filtering_a_source.html)。本示例使用加权谐波和合成共振，未使用采样人声或模型权重。
