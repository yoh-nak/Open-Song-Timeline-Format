<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-026.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-026.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-026.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-026.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[全部记录](PROGRESS.md) · 2501–2517

<a id="nativeリージョンの波形を途中から読み出す"></a>
## 从定位点读取原生区域的波形

测试使用 48 kHz 的 Plan 和 44.1 kHz 的 WAV，实际读取 110 帧立体声 PCM16。测试对照连续读取和乱序区块，并核对裁剪结束后的静音以及重复 Visit 时恢复读取的结果。

<a id="planの出力フレームからnativeリージョンの素材位置を求める"></a>
## 从 Plan 输出帧查找原生区域的素材位置

原生区域也可以直接接受 Plan 返回的精确 Source Tick 分数。两个 SDK 均加入了 48 kHz 输出、44.1 kHz 素材的测试，涵盖速度变化、Visit 重复和裁剪结束。

<a id="planの正確なsource-tickをfitリージョンへ渡す"></a>
## 将 Plan 的精确 Source Tick 传给 fit 区域

Plan 返回的分数可直接用于计算 fit 区域的源帧，无需转换为浮点数。两套参考测试核对了小数 BPM 得出的分数，以及经过反复段落时读取的 110 帧音频。API 参考文档说明了分数格式和精度上限。

<a id="小数bpmとvisitの保存順を検証する"></a>
## 验证十进制 BPM 与 Visit 保存顺序

测试比较两个 BPM 分别为 96.100000000000001 和 96.1 的 Score，确认输出帧对应不同的精确源节拍分数。Visit 序号不变时，反转 JSON 数组不会改变结果。Windows 上的 JavaScript 和 Python 验证的是不含 Production 文档的 OSTFP。

<a id="有限planの出力フレームから元のsource-tickを取得する"></a>
## 从有限 Plan 的输出帧读取原始源节拍

新 API 将含速度变化和 Visit 跳转的有限 Plan 的输出采样位置映射为原始分数源节拍。在 48 kHz 测试中，刚进入重复的第 55 帧对应源节拍 1/75。Windows 上的 JavaScript 和 Python 验证了边界和 110 帧的素材读取。

<a id="小数のsource-tickをまとめて素材フレームに変換する"></a>
## 批量将分数源节拍转换为素材帧

可混合整数与分数源节拍，批量读取 fit 区段的素材位置。API 只查找一次区段，按输入顺序返回最简分数。Windows 上的 JavaScript 和 Python 验证等值分数、范围或检查上限的拒绝情况，以及 110 个输出帧实际读取的素材位置。

<a id="fitリージョンの素材フレーム位置を分数で取得する"></a>
## 以分数读取 fit 区段的素材帧位置

新 API 不经取整读取指定源节拍的素材帧。将从素材第 5 帧开始的 62 帧分配到 3 个 Tick 后，起点之后 1 Tick 对应 77/3 帧。Windows 上的 JavaScript 和 Python 验证两种音高策略、区段边界、不支持的播放模式以及查找与工作预算诊断。

<a id="重なったaudio-regionの片方だけをミュートする"></a>
## 将两个重叠音频区段之一静音

测试在同一检测器源音轨上叠加 native 和 fit 区段，仅将 fit 区段静音。native 区段继续向检测器提供信号，共用 FIR 保留 fit 区段的上一采样一帧。Windows 上的 JavaScript 和 Python 对比了 110 个立体声帧，并验证了重复、清除 Visit 覆盖、保存和撤销。

<a id="検出経路のfit-audio-regionでゲインを保持する"></a>
## 保留检测器路径上 fit 音频区段的增益

参考宿主将适配乐曲时长的音频区段从原始乐曲位置映射到所选素材范围，并在线性增益处理中使用随速度改变音高的 followRate 策略。Windows 上的 JavaScript 和 Python 对比了 48 kHz 的 110 帧，并验证了清除 Visit 覆盖、保存和撤销。

<a id="検出ポートへ直結するaudio-regionの線形ゲインを検証する"></a>
## 验证直接输入检测器的音频区段的线性增益

参考宿主根据原始源位置逐帧计算音频区段增益，并将其用于音轨 FIR 效果的输入。在效果之后应用同样的增益会得到不同信号。Windows 上的 JavaScript 和 Python 对比了 48 kHz 的 110 帧，并验证了重复、区段终点、清除其他音轨的 Visit 覆盖、保存和撤销。

<a id="検出経路にある通常audio-regionのオートメーションを保持する"></a>
## 在检测器路径中保留普通音频区段的自动化

改变其他音轨的 Visit 选择后，不属于 Comp 的音频区段的增益和静音仍作用于同一素材和源节拍位置。Windows 上的 JavaScript 和 Python 比较了 48 kHz 的 110 帧，并验证了重复、区段终点、保存和撤销。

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
