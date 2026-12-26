<a id="ostfpのオーディオクリップ編集"></a>
# OSTFP 音频剪辑编辑

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/AUDIO_CLIP_EDITING.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/AUDIO_CLIP_EDITING.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/AUDIO_CLIP_EDITING.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](AUDIO_CLIP_EDITING.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../sdk/AUDIO_CLIP_EDITING.ja.md)


▁关于 DAW 的音频剪辑被保存为 OSTFP 制作会话中的音频区域. Python, TypeScript 和 JavaScribt 的 SDK 可以在保留原PCM WAV 的同时,创建一个保存的候选,可以改变参考材料的范围或位置.

| DAWContact ▁我们 | 变动 | 保留值 |
|---|---|---|
| 调整材料范围 | 原始 WAV 顶端 `sourceStartFrame` 和 `sourceFrameCount` | 开始和长度, 频道, 现有淡出, WAV |
| 移动剪切 | 源选项 `startTick` | 长度、 材料范围、 通道、 已存在的淡出、 WAV |

SDK与被审查的OSTFP的标识符和编辑对象相匹配. PCM WAV中帧数,样本率,和保存的频道数都记录在实际文件中,如果不同,则保存的候选者将不会返回. WAV头可以省略频道数. 候选者会更新制作会话和相应的参考文摘.▁如果数值相同,则返回原来的字节列.

```mermaid
flowchart LR
  A["OSTFPと編集対象のリージョン"] --> B["SDKで配置・WAV・参照を照合"]
  B --> C["移動または素材範囲の候補"]
  C --> D["候補を開いて確認"]
  D --> E["ホストが改訂を照合して保存しUndoを記録"]
```

PCM WAV已经解决,生产会话支持稳定保修. Digest更新到表达式和DSP随附文件上,并带有空目标列表,在公共API.DAW波形显示,用户身份识别,交叉虚构生成,剪切分拆,时间拉伸,实时回放等描述的条件下,也可以使用被保存证据的更新并有明确审查. DPI.DWAW波式显示,用户识别,交叉假冒生成,剪辑分拆分,时间拉长,实时回回放是个人操作.

SDK的TypeScript从寄存器的根部构建后,可以匹配候选者,保存并再加载,更改前的Undo,由Python和JavaScribt生成的48 kHz参考PCM.

```sh
python -B tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
```

[公开API](API_REFERENCE.md#stage-a-native-audio-region-crop) · [▁按函数排列的性质](../../../../sdk/features/maturity.zh.md#scope-native-audio-region-edit) · [如何使用 Python/ Java 脚本](../../../../tools/check_production_wave_binding.py)
