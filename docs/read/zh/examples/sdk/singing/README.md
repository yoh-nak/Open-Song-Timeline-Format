<a id="offline-singing-preview--ostf-600"></a>
# 离线歌声合成预览 · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/singing/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../examples/sdk/singing/README.md)


[实验项目交换 · 洲际实验 ·](../note-exchange.md)

[-我 -我 -没有](nasal-links.md) · [ɑ → y · +2 dB](join-level.md) · [RMS · 0 / 0.5 / 1](vowel-level.md) · [日本语](vowel-level.md#ja) · [Español](vowel-level.md#es) · [简体中文](vowel-level.md#zh)

[25-70▁ms / PCM( PCM) 互联网档案馆的存檔,存档日期2013-12-02.](short-tail.md) · [日本语](short-tail.md#ja) · [Español](short-tail.md#es) · [简体中文](short-tail.md#zh)

[CV · 25 分钟](short-cv.md) · [日本语](short-cv.md#ja) · [Español](short-cv.md#es) · [简体中文](short-cv.md#zh)

[- 25分钟](short-links.md) · [日本语](short-links.md#ja) · [Español](short-links.md#es) · [简体中文](short-links.md#zh)

[ɯ → ɑ · 音分](curve-links.md) · [日本语](curve-links.md#ja) · [Español](curve-links.md#es) · [简体中文](curve-links.md#zh)

[ɑ → s · i → y → ɛ](early-release.md) · [日本语](early-release.md#ja) · [Español](early-release.md#es) · [简体中文](early-release.md#zh)

[IPA 24/48 kHz](timed-ipa.md) · [日本语](timed-ipa.md#ja) · [Español](timed-ipa.md#es) · [简体中文](timed-ipa.md#zh)

[120 → 80 → 150 BPM](tempo.md) · [日本语](tempo.md#ja) · [Español](tempo.md#es) · [简体中文](tempo.md#zh)

[a → o](vowel-links.md) · [日本语](vowel-links.md#ja) · [Español](vowel-links.md#es) · [简体中文](vowel-links.md#zh)

[p/b/m](nasal-context.md) · [IPA ɴ](nasal.md) · [日本语](nasal.md#ja) · [Español](nasal.md#es) · [简体中文](nasal.md#zh)

[IPA t͡ɕ t͡s](affricates.md) · [日本语](affricates.md#ja) · [Español](affricates.md#es) · [简体中文](affricates.md#zh)

[IPA ɕ ç ɸ](friction.md) · [日本语](friction.md#ja) · [Español](friction.md#es) · [简体中文](friction.md#zh)

[IPA ɾ](tap.md) · [日本语](tap.md#ja) · [Español](tap.md#es) · [简体中文](tap.md#zh)

[递增预览](refresh.md) · [日本语](refresh.md#ja) · [Español](refresh.md#es) · [简体中文](refresh.md#zh)

[PCM 窗口](window.md) · [日本语](window.md#ja) · [Español](window.md#es) · [简体中文](window.md#zh)

[/b d / -- -- 独立攻击](voiced.md) · [日本语](voiced.md#ja) · [Español](voiced.md#es) · [简体中文](voiced.md#zh)

[/p t k/](stops.md) · [日本语](stops.md#ja) · [Español](stops.md#es) · [简体中文](stops.md#zh)

[/m n l/](sonorants.md) · [日本语](sonorants.md#ja) · [Español](sonorants.md#es) · [简体中文](sonorants.md#zh)

[呼吸释放](breath.md) · [日本语](breath.md#ja) · [Español](breath.md#es) · [简体中文](breath.md#zh)

[词组动态](dynamics.md) · [日本语](dynamics.md#ja) · [Español](dynamics.md#es) · [简体中文](dynamics.md#zh)

[Vibrato](vibrato.md) · [日本语](vibrato.md#ja) · [Español](vibrato.md#es) · [简体中文](vibrato.md#zh)

[Legato](legato.md) · [日本语](legato.md#ja) · [Español](legato.md#es) · [简体中文](legato.md#zh)

[/s/ · /h/](air.md) · [日本语](air.md#ja) · [Español](air.md#es) · [简体中文](air.md#zh)

[SMF 1 = OSTF 核心 6.0.0](import-smf.md) · [日本语](import-smf.md#ja) · [Español](import-smf.md#es) · [简体中文](import-smf.md#zh)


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
