<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-026.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-026.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-026.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-026.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[全部记录](PROGRESS.md) · 2501–2501

<a id="ステレオトラックからモノラルbusへの経路をvisit編集で保持する"></a>
## 在 Visit 编辑中保留立体声音轨到单声道总线的路由

将立体声和单声道音轨送入单声道检测器总线。Windows 上的 JavaScript 和 Python 参考宿主对同一个 OSTFP 应用声道平均与等功率下混，并对比了 110 帧。保存和撤销保留通道数与路由。将立体声信号直接接入单声道检测端口会被拒绝。
