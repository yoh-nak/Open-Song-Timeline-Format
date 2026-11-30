<a id="開発引き継ぎ記録"></a>
# 开发与验证记录

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROGRESS-014.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../PROGRESS.md)

[全部记录](PROGRESS.md) · 1301–1303

<a id="候補版の回帰試験でインストール先のvalidatorを使う"></a>
## 候选版测试统一使用已安装的验证器

在 d15fae7c，混合位深示例与双向审计交换通过全部五项 CI。9b6edad0 新增的隔离测试调用了源码树中的验证器，但 Linux 环境未编译源码。修正后，图和审计检查均使用待验证 npm 安装包中的验证器。

修正测试后，Windows 本地安装包验证已通过。根据维护者的选择，本次仅在 develop 分支开发，正式发布暂缓。

下一个 Lite 里程碑已复现一个问题：输入同时含副标题和语言列表，但调用方只允许省略副标题。SDK 返回了语言列表的位置，却没有提供能标识输入的拒绝报告。下一项检查将核对输入身份、请求策略、拒绝原因以及没有生成 Lite 输出。

`develop` · `9b6edad0e4ed9ebae31e96e31db6348b0e4b2523` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46442330128) · [SDK 0.11.0](releases/SDK-0.11.0.md)

<a id="rmsで小さな差を保持し候補版の配布範囲を確定"></a>
## 保留微弱差异并固定 SDK 候选版范围

在 d15fae7c 中，先计算 33 个最大差值，再计算 34 个单步差值，得到的均方根为 1.4036199695327995。在容差 1.4036199695328 下，调换样本对的顺序竟会改变判定。修正后两种 SDK 以两种顺序均得到 1.4036199695328022，与整数和 Decimal 独立计算一致。安装包验证现包含完整观测回归测试。

从干净提交验证 SDK 0.11.0 候选版。在三个 CI 环境核对安装包身份、能力声明、两个 PCM 示例和双向审计交换，检查源码 ZIP 及校验和。固定候选版内容后继续开发计划内的下一项通用操作。

`develop` · `d15fae7cbd2784ecee85140c40f5e756a5c8617b` · [SDK 0.11.0](releases/SDK-0.11.0.md) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="チャンネル数が違う録音の監査記録をsdk間で交換"></a>
## 跨 SDK 交换声道数不匹配的审计记录

Windows 上安装的 JavaScript 和 Python SDK 分别为含 24 位立体声录音和 16 位单声道参考的测试项目生成了审计记录。两个验证器均核对了对方保存的记录、项目和两份录音的标识，并拒绝六种无效输入。未计算峰值差或均方根。四种语言的指南通过两个帧的样本解释了停止比较的原因。

dedc7a76 的分发 CI 发现三个生成的 API 页面仍指向旧测试，未指向新的可运行示例。已重新生成这些页面及各语言版本。下一步验证干净提交的分发任务，并按既定录音比较范围固定候选版。

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/zh/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
