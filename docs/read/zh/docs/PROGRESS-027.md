<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-027.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-027.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-027.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-027.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[全部记录](PROGRESS.md) · 2601–2604

<a id="単体cでサイドチェインの設定を変更する"></a>
## 在独立 C++ 示例中修改侧链曲线

新示例在首个处理块的第二个样本处修改阈值和压缩比，并演示下一个处理块如何保留这些设置。

<a id="macosで他のosのサイドチェインを再生する"></a>
## 在 macOS 上重放其他操作系统保存的侧链工程

在发行验证的 macOS CLAP 宿主中重新打开 Linux 和 Windows 保存的 OSTFP。分别以三个操作系统为重放目标，比对两种采样率。

<a id="windowsで他のosのサイドチェインを再生する"></a>
## 在 Windows 上重放其他操作系统保存的侧链工程

在发行验证的 Windows CLAP 宿主中重新打开 Linux 和 macOS 保存的 OSTFP，并保留两种采样率的验证日志。

<a id="サイドチェインの再生証跡で変更位置を厳密に確認する"></a>
## 严格检查侧链重放证据中的事件位置

检查事件帧的类型、顺序和范围，并拒绝在数值字段中使用布尔值的证据。
