<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-026.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-026.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-026.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-026.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[全部记录](PROGRESS.md) · 2501–2506

<a id="sendの有効化と送信元のミュートが同時に起きる場合を検証する"></a>
## 验证发送启用与源静音同时生效

发送启用和源静音发生在同一个 Source Tick 时，解除静音前该发送不会向检测器总线提供信号。其他独立输入仍保留。Windows 上的 JavaScript 和 Python 对比了 48 kHz 的 110 帧，并验证了清除 Visit 覆盖、保存和撤销。

<a id="連続したvisit内でミュートが効くフレームを照合する"></a>
## 验证连续 Visit 内静音生效的帧

测试在 48 kHz 下比较连续源区段内的静音点，同时验证检测器直接输入和经总线输入。从零计数的第 24 帧开始静音，第 55 帧开始重复时解除静音，第 79 帧再次静音。Windows 上的 JavaScript 和 Python 对比了 110 帧，并验证了保存和撤销。

<a id="検出経路のaudio-trackミュートをvisit編集で保持する"></a>
## 在 Visit 编辑中保留检测器路径上的音轨静音

音轨的阶跃静音生效时，普通输出和发送停止向检测器总线提供信号。直接连接检测端口时遵照连接的静音策略。Windows 上的 JavaScript 和 Python 对比了 110 帧，并验证了清除 Visit 覆盖、保存和撤销。

<a id="上流busのミュートと別トラックの検出信号を照合する"></a>
## 验证上游总线静音与独立的检测信号

即使检测器总线不将自身静音用于检测信号，上游总线静音也只停止该路由的信号。另一条音轨仍保留在检测信号中，重复区间开始时恢复上游信号。Windows 上的 JavaScript 和 Python 对比了 110 帧，并验证了保存和撤销。

<a id="検出用busのミュートをvisit編集で保持する"></a>
## 在 Visit 编辑中保留检测器总线的静音

阶跃静音按乐曲中的原始位置计算。总线输出遵循静音，检测信号在 `followMute: true` 启用时停止。重复区间时，从区间开始处重新计算已保存的值。Windows 上的 JavaScript 和 Python 参考宿主比较了 110 帧并验证了保存与撤销。

<a id="ステレオトラックからモノラルbusへの経路をvisit編集で保持する"></a>
## 在 Visit 编辑中保留立体声音轨到单声道总线的路由

将立体声和单声道音轨送入单声道检测器总线。Windows 上的 JavaScript 和 Python 参考宿主对同一个 OSTFP 应用声道平均与等功率下混，并对比了 110 帧。保存和撤销保留通道数与路由。将立体声信号直接接入单声道检测端口会被拒绝。
