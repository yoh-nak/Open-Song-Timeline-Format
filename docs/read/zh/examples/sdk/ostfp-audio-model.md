<a id="ostfp-audio-model-validator"></a>
# 验证 OSTFP 工程中的 Audio Model

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/ostfp-audio-model.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/ostfp-audio-model.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/ostfp-audio-model.md) [![简体中文](../../../../images/nav/lang-zh.svg)](ostfp-audio-model.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../examples/sdk/ostfp-audio-model.md)



<a id="fixed-ostfp-54"></a>
## 固定 OSTFP 5.4

使用与包阅读器相同的存档比特和ZIP限制。

```js
import { validateOstfpAudioModel } from "../../sdk/typescript/dist/index.js";
const { diagnostics, deferredRenders } = await validateOstfpAudioModel(source, limits);
```

```python
from ostf_sdk import validate_ostfp_audio_model

audit = validate_ostfp_audio_model(source, limits)
diagnostics, deferred_renders = audit.diagnostics, audit.deferred_renders
```

审计报告 生产成员路径和JSON Pointers。在Render的Sha256字段中,一个钢点点点点被报告。一个退休的Render携带其阻止诊断。ZIP 和与此无关的包打开错误可能会导致 SDK 错误。

<a id="candidate-ostfp-200"></a>
## 候选人 OSTFP 2.0.0

从安装的 SDK 环境中运行 CLI。

```sh
ostf-validate --audio-model --auto candidate.ostfp
```

在存储器中,已保留存档比特,将其转移到候选人SDK API。TypeScript 示例使用内置的 SDK 在支票中。

```js
import { validateCandidateAudioModel } from "../../sdk/typescript/dist/index.js";

const audit = await validateCandidateAudioModel(source, limits);
for (const { documentPath, pointer, code } of audit.diagnostics) {
  console.log(documentPath, pointer, code);
}
for (const { renderId, blockedBy } of audit.deferredRenders) {
  console.log(renderId, blockedBy.pointer);
}
```

```python
from ostf_sdk import validate_candidate_audio_model

audit = validate_candidate_audio_model(source, limits)
for finding in audit.diagnostics:
    print(finding.document_path, finding.pointer, finding.code)
for render in audit.deferred_renders:
    print(render.render_id, render.blocked_by.pointer)
```

对于具有结构性有效的STFT代表性,没有本地连接,报告列出两份 `SDK.UNRESOLVED_RESOURCE` 发现。JSON Pointers 终点 `/assetId` 和 `/stft/windowAssetId`以此顺序。依赖的Render `blockedBy` 入口是指第一個發現。CLI 返回输出代码1。ZIP 和 Manifest 错误可以在收集音频模型诊断之前停止检查。

<a id="checking-saved-render-selection-across-a-visit"></a>
## 查看在访问中保存的租赁选择

在草案 OSTFP 视图上,用作者计划和访问 ID 打电话给该方法。例如,使用 1000 的工作限制和 32 的间隔限制。

```js
const { checkedIntervals, visitEndTick } =
  draft.validateVisitAudioModel("linear", "first", 1000, 32);
```

```python
checked_intervals, visit_end_tick = draft.validate_visit_audio_model("linear", "first", 1000, 32)
```

一个 Comp 可以在访问的第一个点击后激活一个更换。间隔检查报告冲突,如果覆盖的原始仍在替代开始时发挥作用。

对于从 Visit Tick 1 开始并在 Tick 2 结束的替代,与原始的过渡被称为 AudioModelPlaybackError 与原因选择冲突和间隔 [1, 2] 。一个不活跃的 Comp 可能会保留未解决的编辑计划输出。如果访问在同一间隔内激活它,则错误原因是未解决的计划。

如果一个步骤转路线在Tick 1中打开一个普通存储的Render输出,并在Tick 2中重新转路,则间隔审计报告参与者转路自动化为(1,2)。一条在整个访问期间留下输出变形的路线不会激活转换器。
