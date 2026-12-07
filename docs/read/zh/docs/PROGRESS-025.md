<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-025.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-025.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-025.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-025.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[全部记录](PROGRESS.md) · 2401–2402

<a id="複数のサイドチェーン接続から一つを編集する"></a>
## 编辑多条已保存侧链连接中的一条

为同一个 CLAP 效果器的两个实例各保存了一条检测输入连接。Windows 回放比较了 TypeScript 和 Python 的结果，确认仅第二条连接发生变化。禁用的第一条连接保留了保存值。重新打开后，它的检测输入保持静音，立体声输出与原始输入一致。

<a id="サイドチェーンの保存済みゲインを検証する"></a>
## 验证已保存的侧链增益

如果已保存连接的增益为非数值或超出范围，两套 SDK 都会拒绝修改。参考回放同时覆盖这两种无效的保存值和有效修改。
