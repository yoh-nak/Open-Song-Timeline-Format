<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-027.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-027.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-027.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-027.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[全部记录](PROGRESS.md) · 2601–2607

<a id="サイドチェインの設定変更をwavに適用する"></a>
## 将侧链设置变更应用于 WAV 文件

处理器在输入 WAV 指定的帧应用变更，不同块长下输出音频一致。变更位置超出输入范围时不会写出目标文件。

<a id="pythonでサイドチェインの設定を変更する"></a>
## 通过 Python 修改侧链曲线

使用带样本位置的事件修改阈值和压缩比。也支持在旧版 DLL 上执行不含事件的侧链处理。

<a id="c-apiからサイドチェインの設定を変更する"></a>
## 通过 C API 修改侧链设置

创建时预留事件内存，在指定样本位置修改阈值和压缩比。处理失败时保留此前的设置与输出。

<a id="単体cでサイドチェインの設定を変更する"></a>
## 在独立 C++ 示例中修改侧链曲线

新示例在首个处理块的第二个样本处修改阈值和压缩比，并演示下一个处理块如何保留这些设置。

<a id="macosで他のosのサイドチェインを再生する"></a>
## 在 macOS 上重放其他操作系统保存的侧链工程

在发行验证的 macOS CLAP 宿主中重新打开 Linux 和 Windows 保存的 OSTFP。分别以三个操作系统为重放目标，比对两种采样率。

同一次 GitHub Actions 运行在 44.1 kHz 和 48 kHz 下验证了三个操作系统间的全部六个方向。12 种重放组合的 8 个已保存变更与立体声 PCM 均一致。 [三个操作系统上的重放结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48022516862)

<a id="windowsで他のosのサイドチェインを再生する"></a>
## 在 Windows 上重放其他操作系统保存的侧链工程

在发行验证的 Windows CLAP 宿主中重新打开 Linux 和 macOS 保存的 OSTFP，并保留两种采样率的验证日志。

<a id="サイドチェインの再生証跡で変更位置を厳密に確認する"></a>
## 严格检查侧链重放证据中的事件位置

检查事件帧的类型、顺序和范围，并拒绝在数值字段中使用布尔值的证据。
