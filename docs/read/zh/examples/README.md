<a id="songs-and-example-files--デモ曲とサンプルファイル"></a>
# 演示歌曲与示例文件

[![English](../../../images/nav/lang-en.svg)](../../en/examples/README.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/examples/README.md) [![Español](../../../images/nav/lang-es.svg)](../../es/examples/README.md) [![简体中文](../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../examples/README.md)


[生成 Core 候选前审查 PDF 识别](sdk/score-recognition/README.md)


[读取提前进入的辅音](../../../guides/zh/score.md#phoneme-window) · [读取所选唱段的音符和歌词](../../../guides/zh/score.md#lyric-window)

[分别同步歌唱音源与效果器视图](../../../../examples/sdk/daw-extensions/README.md)

[在不支持 OSTF 的 DAW 中共享会话并有条件地保存](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

[在重复中放松节奏](../../../../examples/sdk/visit-note-window/rest-on-repeat.ostf) · [演奏图与执行方式](../../../guides/zh/score.md#visit-parts)

**重复的句子** — 例如,在另一个 take 中重新访问相同的 score 位置。 [单身核心](../../../../examples/sdk/visit-note-window/repeat.ostf) · [描述](../../../guides/zh/score.md#visit-note-window) · [Python](../../../../examples/sdk/visit-note-window/read.py) · [JavaScript](../../../../examples/sdk/visit-note-window/read.mjs)

用 OSTF Core（.ostf）读取音符与和弦，用 OSTFP（.ostfp）打开项目及相关文件。在 GitHub 上选择“Download raw file”保存副本。WAV 可以用常用播放器试听。 [OSTF 6.0.0 標準本文](../spec/6.0/SPECIFICATION.md)

[PCM 16/24](../../../guides/zh/audio.md#pcm-depth) · [JavaScript](../../../../examples/sdk/pcm-depth/compare.mjs) · [Python](../../../../examples/sdk/pcm-depth/compare.py)

<a id="send-two-channels-to-one-bus"></a>
## 将两个通道发送到同一总线

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp) · [JavaScript](../../../../examples/sdk/mixer-sends/read.mjs) · [Python](../../../../examples/sdk/mixer-sends/read.py)

<a id="ostf-600--ostfp-manifest-200"></a>
## OSTF 6.0.0 · OSTFP 宣言 2.0.0

| Song / 歌曲 | Score | 项目 | What to try / 看 |
|---|---|---|---|
| **A path into the chorus** | [OSTF](../../../../examples/6.0/a-path-into-the-chorus.ostf) | [OSTFP](../../../../examples/6.0/a-path-into-the-chorus.ostfp) | Verse 和 Chorus 的 8 bar 的 chord progression ・旋律 ・ 日本语 lyrics .单个分数和包中的分数是相同的字符串。比较或形状与 [5.4 分数](../../../../examples/5.4/02-expanded-song.ostf). |
| **Daybreak** | [原演 A · OSTF](../../../../examples/sdk/workshop/song/base.ostf) | [改變基礎的演奏 B · OSTFP](../../../../examples/sdk/workshop/song/variation.ostfp) | 6/8 time signature, 6 bar 等。在第4bar中,基础会改变。比较 [A · WAV](../../../../examples/sdk/workshop/song/base.wav) 和 [B · WAV](../../../../examples/sdk/workshop/song/variation.wav) 7、5秒。 |

Daybreak的意思[代码列表(Lite 1.0.0)](../../../../examples/sdk/workshop/daybreak.ostfl)我也打开。点击此处的音频和图表。 [查看制作步骤](../../../guides/zh/workshop.md#song)

<a id="ostf-540--original-examples--旧版の実例"></a>
## OSTF 5.4.0 · Original examples / 旧版本的例子

下面的13个文件保留了比特和文件名。 [5.4.0 分发包](../../../../baseline/OSTF_5.4.0_GitHub_Release.zip)是的其项目使用Manifest 1.4.0。目录包含作者脚本。 [原创例子指南](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/EXAMPLES_GUIDE.md) · [原始许可政策](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/LICENSE-POLICY.md) · [声明](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/NOTICE.md)

|对象| 文件 |
|---|---|
|歌曲| [01 小](../../../../examples/5.4/01-song.ostfl.json) · [02 · 核心分数](../../../../examples/5.4/02-expanded-song.ostf) |
|音乐表达| [03 · 表达式项目](../../../../examples/5.4/03-musical-expression.ostfp) |
|移动处理| [04 · 移动 DSP](../../../../examples/5.4/04-portable-dsp.ostfp) · [05 · Retained-audio 替代品](../../../../examples/5.4/05-dsp-fallback.ostfp) |
|转换与交换| [06 · 小损失报告](../../../../examples/5.4/06-lite-loss-report.json) · [07 · 实施资料](../../../../examples/5.4/07-implementation-profile.json) · [08 有效交换](../../../../examples/5.4/08-efficient-exchange.json) |
|Reproducibility| [09 生殖能力项目](../../../../examples/5.4/09-reproducibility.ostfp) |
|生成| [10、可携带项目](../../../../examples/5.4/10-generative-portable-project.ostfp) · [11、提交](../../../../examples/5.4/11-generation-submit.json) · [12、候选人项目](../../../../examples/5.4/12-generation-candidate.ostfp) · [13、世代交换](../../../../examples/5.4/13-generation-exchange.json) |

[音频中断后恢复键盘播放](../../../../examples/sdk/keys-recovery/README.md#zh)
