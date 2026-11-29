# 单独集成一种音频功能

[![English](../../images/nav/lang-en.svg)](../en/audio.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/audio.md) [![Español](../../images/nav/lang-es.svg)](../es/audio.md) [![简体中文](../../images/nav/lang-zh.svg)](audio.md)

这六种设计都需要外部音频引擎。图中的波形是示意图。SDK 0.1.0 可以读取和保留原始素材，并检查其支持的绑定、编辑计划和已保存的渲染。音质和分离效果需要用选定的引擎评估。

[![乐谱与歌声](../../images/nav/score-zh.svg)](score.md) [![协作与 AI](../../images/nav/sessions-zh.svg)](sessions.md)

## 选择用途

- [只校正录音和弦中的一个音](#pitch)
- [剔除杂音，利用周围声音修补缺口](#repair)
- [从混音中估计各乐器的分轨](#stems)
- [分别处理音高、泛音、共振峰、辅音和气声](#timbre)
- [保持音高和起音，延长持续段](#warp)
- [从歌词、音高、发音和表情合成歌声](#singing)

安装 SDK 0.1.0 的 npm 压缩包或 wheel，在当前仓库工作副本的根目录运行示例。JavaScript 使用 Node.js ES 模块。 [安装 SDK](score.md#setup)

单功能工具先检查素材 ID、哈希、长度和源帧范围，只向引擎提交它支持的操作。若目标未解析或功能不支持，保留原始素材并返回原因。将输出绑定为新素材，试听后再采纳。可用下方 CLI 检查已保存的项目。

```sh
ostf-validate --audio-model --auto my-project.ostfp
```

[Audio Model · Validator](../../../examples/sdk/ostfp-audio-model.md)

下列 JSON 是 Audio Model 1.0 的片段。集成时，请把示例 ID 绑定到项目中实际存在的对象、分析记录和素材。

<a name="pitch"></a>

## 只校正录音和弦中的一个音

能否保持原音色取决于素材、分离质量和处理引擎。

![在 C4 与 G4 之间，将估计出的 E4 提升 100 音分到 F4。](../../images/workflows/pitch.svg)

*在 C4 与 G4 之间，将估计出的 E4 提升 100 音分到 F4。*

**实现**　由复音分析器估计音符，记录来源区间、假设和隔离状态。确认可用的波形或掩膜，以 `targetObjectId` 指定目标，写入 `pitch-shift` 和 `cents: 100`。外部引擎渲染后，等响度对比原音，检查串音和起音是否受损。

`$defs/Operation`

```json
{
  "id": "retune-e",
  "kind": "pitch-shift",
  "targetObjectId": "estimated-e4",
  "coordinateSpace": "original-source-frames",
  "cents": 100
}
```

<a name="repair"></a>

## 剔除杂音，利用周围声音修补缺口

歌声后面的一声咔哒可能与辅音同时出现，要先确定需要保留的声音。

![只重建中间缺失的源帧区间，两侧的声音提供上下文。](../../images/workflows/repair.svg)

*只重建中间缺失的源帧区间，两侧的声音提供上下文。*

**实现**　选定噪声对象与源帧区间或时频掩膜。外部修复器根据前后文估计波形，结果作为新素材绑定。用 `replace` 和 `replacementRepresentationId` 记录替换，试听边界有无爆音、环境尾音是否连贯。

`$defs/Operation`

```json
{
  "id": "patch-click",
  "kind": "replace",
  "targetObjectId": "click",
  "coordinateSpace": "original-source-frames",
  "replacementRepresentationId": "patch-wave"
}
```

<a name="stems"></a>

## 从混音中估计各乐器的分轨

练习应用可以让用户单独调低鼓声，再跟着原曲演奏。

![将混合波形估计为打击乐和持续音两条波形。](../../images/workflows/stems.svg)

*将混合波形估计为打击乐和持续音两条波形。*

**实现**　调用分离器，记录 `source-separation` 分析。为各输出建立 `kind: stem` 对象，标明估计来源、假设和绑定的波形素材。对齐源帧，检查串音，再合成试听。独立录制的分轨需要相应的录制依据。

`$defs/Object`

```json
{
  "id": "drums",
  "kind": "stem",
  "sourceRange": {
    "sourceId": "mix",
    "startFrame": 0,
    "frameCount": 48000
  },
  "provenance": "estimated",
  "isolation": "estimated",
  "analysisId": "separate-1",
  "hypothesisId": "drums-h1"
}
```

<a name="timbre"></a>

## 分别处理音高、泛音、共振峰、辅音和气声

可以试着提亮元音，同时保留开头的辅音和结尾的吸气声。

![将基频、共振峰和气声控制分别应用到对应区间。](../../images/workflows/timbre.svg)

*将基频、共振峰和气声控制分别应用到对应区间。*

**实现**　由分析引擎估计有声、无声区间、泛音包络和气声。支持时使用 `pitch-curve` 和 `formant-shift`；特定的泛音或气声操作用 `engine-operation` 记录功能标识与参数。向缺少相应功能的接收方提供已采纳的渲染音频。

`$defs/Operation`

```json
{
  "id": "breath-level",
  "kind": "engine-operation",
  "targetObjectId": "breath",
  "coordinateSpace": "original-source-frames",
  "feature": "org.example.voice.breath-gain",
  "parametersAssetId": "breath-parameters",
  "engine": {
    "id": "org.example.voice",
    "version": "1.0.0"
  }
}
```

<a name="warp"></a>

## 保持音高和起音，延长持续段

可以只延长一句的尾音，让开头的敲击仍准确落在拍点。

![起音锚点固定，将结束位置从 24000 帧移到 36000 帧。](../../images/workflows/warp.svg)

*起音锚点固定，将结束位置从 24000 帧移到 36000 帧。*

**实现**　设置源帧与输出偏移之间的单调锚点。固定起点和起音，只移动终点，在 `time-warp` 中指定 `pitchPolicy: preserve`。外部伸缩引擎完成渲染。与原音对照检查长度、音高、瞬态位置以及是否出现拖影。

`$defs/Operation`

```json
{
  "id": "extend-tail",
  "kind": "time-warp",
  "targetObjectId": "sustain",
  "coordinateSpace": "original-source-frames",
  "anchors": [
    {
      "sourceFrame": 0,
      "outputOffsetFrame": 0
    },
    {
      "sourceFrame": 12000,
      "outputOffsetFrame": 12000
    },
    {
      "sourceFrame": 24000,
      "outputOffsetFrame": 36000
    }
  ],
  "pitchPolicy": "preserve"
}
```

<a name="singing"></a>

## 从歌词、音高、发音和表情合成歌声

同一段旋律可以换声线、换唱法，而无需重录歌词。

![对齐的三个元音和三个音符送入歌声引擎，输出音频素材。](../../images/workflows/singing.svg)

*对齐的三个元音和三个音符送入歌声引擎，输出音频素材。*

**实现**　解析声部、音符和歌词关联，按速度图将 tick 转为时间。将音标映射至引擎词典，并传入它支持的力度和表情。绑定生成音频与原 Score，记录声线和配置，试听咬字、换气与乐句。自然度由外部歌声引擎决定。

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf) · [ostfp-audio-model.md](../../../examples/sdk/ostfp-audio-model.md)

## 试用 SDK 自带的处理器

向自带的处理图传入一个 48 kHz 的立体声帧。该图将电平加倍、反转极性并延迟两帧。

```python
import struct
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project, render_portable_dsp_serial

limits = OstfpLimits(max_archive_bytes=1_000_000, max_members=25,
                     max_expanded_bytes=1_000_000)
project = open_project(Path("examples/sdk/serial-delay.ostfp").read_bytes(), limits)
result = render_portable_dsp_serial(
    project, "delayed-inversion", struct.pack("<2d", 1.0, -0.5),
    dict(sampleRateHz=48000, channels=2, includeTail=True,
         maxFrames=3, maxNodeSamples=12, maxDelaySamples=4))
print(result["status"], struct.unpack("<6d", result["output"].copy_bytes()))
```

`complete (0.0, 0.0, 0.0, 0.0, -2.0, 1.0)`

[serial-delay.ostfp](../../../examples/sdk/serial-delay.ostfp) · [Graph JSON](../../../examples/sdk/serial-delay.dsp.json)

## 参考资料

[![API 索引](../../images/nav/api-zh.svg)](../../../sdk/API_REFERENCE.md) [![下载](../../images/nav/download-zh.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

[OSTF 6.0.0](../../../spec/6.0/SPECIFICATION.md) · [SDK 0.1.0](../../../sdk/SCOPE.json)
