# 在未集成 OSTF 的 DAW 中使用 OSTF

[![English](../../images/nav/lang-en.svg)](../en/external-ostf.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/external-ostf.md) [![Español](../../images/nav/lang-es.svg)](../es/external-ostf.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/external-ostf.md)

以歌声乐器和另一款插件为例，了解如何打开、共享和保存同一首歌。

<a id="open"></a>

## 插件打开 OSTF，并将歌声送入 DAW 混音器

![歌声插件读取外部 OSTF 文件并向 DAW 输出歌声](../../images/external-ostf/zh/open.svg)

在歌声乐器中选择外部 `.ostf` 或 `.ostfp` 文件。插件读取其支持的旋律和歌词，并通过 DAW 的常规音频路径输出歌声。若另一款插件单独打开同一文件，它会获得自己的工作状态。

<a id="share"></a>

## 两个插件跟踪同一首歌的修订

![两个插件通过同一管理器接收修订和撤销结果](../../images/external-ostf/zh/share.svg)

两个插件显式加入用户指定的同一管理器后，可以共享同一首歌。A 修改歌词后，管理器确认新的修订，B 重新读取获准访问的视图。基于旧修订的提案会被拒绝，撤销也会生成新的修订。

<a id="save"></a>

## 分别保存 DAW 工程和 OSTF 文件

![保存目标发生外部变化时，管理器停止覆盖](../../images/external-ostf/zh/save.svg)

保存 DAW 工程和保存 OSTF 是两个操作。共享会话由管理器保存 OSTF。如果目标被外部更新，管理器停止覆盖，当前工作内容可另存到其他位置。

图示描述草案中的行为。SDK 参考示例已验证进程内管理器及 SQLite 保存冲突。实际 VST3/M4L 连接、跨产品通信与普通文件的条件覆盖仍待验证。

[互操作草案](../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session) · [SDK 参考示例](../../../examples/sdk/daw-extensions/README.md#manage-an-external-session) · [OSTF 概览](../../OVERVIEW.zh.md)
