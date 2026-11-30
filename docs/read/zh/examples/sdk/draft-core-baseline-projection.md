<a id="project-a-standalone-draft-score-to-54"></a>
# 将独立草案乐谱投影到 5.4

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/draft-core-baseline-projection.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/draft-core-baseline-projection.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/draft-core-baseline-projection.md) [![简体中文](../../../../images/nav/lang-zh.svg)](draft-core-baseline-projection.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../examples/sdk/draft-core-baseline-projection.md)



提供当前单独的设计 得分比特和输入和输出比特限制。存储输出作为一个单独的 5.4 架构。

```js
import { projectDraftCoreToBaseline } from "../../sdk/typescript/dist/index.js";
const result = await projectDraftCoreToBaseline(draftBytes, 4 * 1024 * 1024);
const baselineBytes = result.output.copyBytes();
```

```python
from ostf_sdk import project_draft_core_to_baseline

result = project_draft_core_to_baseline(draft_bytes, 4 * 1024 * 1024)
baseline_bytes = result.output.copy_bytes()
```

5.4 版代币使用正常的 JSON 字符串播放。目前的草案仍然作为原始作品可用。

<a id="project-a-package"></a>
## 项目一包

使用 ProjectDraftOstfpToBaseline(draftBytes,限制)在 TypeScript 或 project_draft_ostfp_to_baseline(draft_bytes,限制)在 Python 与正常档案限制。将其输出写入一个单独的 OSTFP 文件。结果包括从基线文件中忽略的历史输入的ID。原始 ZIP 草案与这些输入仍然可用于原始。

当预备保存的Render项目时,请阅读其 org.ostf.render-baseline-projection 扩展,以便在保存的 ZIP 草案中找到源 Render。使用源档案身份来选择准确的档案。活跃的基线 Score pin 属于新 Render 记录。

若要验证预定的 Render,请通过基线比特、基线限制、预定的 Render ID、准确的草案比特和草案限制来验证BaselineAudioRenderProjection 或 verify_baseline_audio_render_projection。这检查了对提交的草案的投标,即使基线ZIP已与相同的成员重新包装。

在同一包中的多个租赁声明中,请拨打验证BaselineAudioRenderProjections 或验证_baseline_audio_render_projections 有相同的两个档案和限制,忽略所选择的租赁 ID。检查验证和诊断。

在设计包之前,请通过草案比特和ZIP限制拨打 inspectDraftOstfpBaselineCompanions 或 inspect_draft_ostfp_baseline_companions。报告每个阻塞器使用其会员路径、角色和原因,然后保留原始草案可兼容的工具。

要存档被封锁的文件,请拨打 extractDraftOstfpBaselineBlockedCompanions(draftBytes, limit, maxExtractedBytes)或 extract_draft_ostfp_baseline_blocked_companions(draft_bytes, limit, max_extracted_bytes)。保持原始 ZIP 身份与每个返回输入,并写入 entry.bytes 到呼叫者选择的目的地。查看存储后对比的输入身份。

要作者一个单独的分配 0.7 准备的截图,提供保存的草案 ZIP 和截图,准确的项目 5.4 点比特,以及一个参与者记录,如 { 参与者ID: “主持人”,类型: “人”,分配TrackIds: [“领先”] }。使用设计权威 ID 和在预定得分中存在的 Track ID。保持返回的访问字符串与来源身份,以便未来的参考。

对于包含附件草案准备会议的包,请转 { 准备 会议: { 参与者, maxDocumentBytes: 4096 } } 到项目DraftOstfpToBaseline,或准备_session=BaselinePreparedSessionProjection(参与者, 4096) 到 project_draft_ostfp_to_baseline。阅读已准备的会议或已准备的_session在结果上,以保持源 Visit anchor。

使用 verifyBaselinePreparedSessionProjection 或 verify_baseline_prepared_session_projection 与 ZIP,其限制和原始的 roster 选项独立检查包。一个更改的轨道任务会导致会议成员的错误。

投影后,请打电话给作者BaselineProjectionProvenance 或 author_baseline_projection_provenance 与两个 ZIP 和它们的界限。设置不同的位置,如 draft.ostfp 和 baseline.ostfp,并使用相同的准备会议选项,如果适用。将结果报告与 ZIP 单独保存。

对于一个关闭的音乐截图,请打电话给作者BaselineGenerationContext with { id: “generation.new”, contextId: “active”, snapshotUri: “snapshot.ostfp”, maxDocumentBytes: 4096 }。在 Python 中,使用 author_baseline_generation_context 与 ID、 context_id、 snapshot_uri 和 max_document_bytes。保持返回的截图比特与单独的背景文档一起。

要将一个新的背景添加到 5.4 父母,请拨打 attachBaselineGenerationContext 或 attach_baseline_generation_context 与相匹配的独立 ZIP 截图。选择不同的未使用的路径,如 generation/context.json 和 generation/snapshot.ostfp 以及一个资产 ID 如 generation-snapshot。保留返回的父母 ZIP 单独。

若要独立检查 5.4 父母,请拨打验证BaselineActiveGenerationContext 或验证_baseline_active_generation_context 与单独的父母和截图限制。使用诊断会员路径和指标报告破碎的背景参考。

要项目,尽管草案生成和可再生性证据,请选择 maxArchivedEvidenceBytes 或 max_archived_evidence_bytes。存储返回的存档输入与原始ZIP。使用相同的档案限制,在发行基线投影来源报告时。

将相同的档案限制转移到登记者或准备会议验证员。检查并保留预定的ZIP截图,然后将新作者的一代证据添加到父母身上,以便保留的截图和父母可以单独识别。
<a id="distributed-session-lifecycle"></a>
## 分布式会议生涯

投影后,将其准确的比特转到 `projectDraftSessionLifecycleToBaseline`是的对于一个开始和停止的生命周期,一个证据序列可以有这种形状,当主持人有两个观察。

```json
[
  {"eventId": "start", "uncertaintyMs": 2},
  {"eventId": "stop", "effectivePerformanceTick": 960}
]
```

返回准备的截图和事件共享新会议 ID。相应的原始草案记录仍然可用于审计。

要在申请之前检查重新发送的国家事件,请 `inspectBaselineSessionStateEvent(scoreBytes, trustedSnapshotBytes, eventBytes, scoreLimit, documentLimit, authorityId, currentRevision)`是的通过主机的验证身份和当前审查。使用结果的包装检查作为主持人的状态验证的输入。

对于本地可持续存储,请与重新发布的准备截图和准确的分数启动一个名称空间。随后,同时提交一个真实的事件。

```js
await initializeBaselineSessionHistory(storage, namespace, storageLimit, baselineScore,
  projected.output.copyBytes(), limits, documentLimit, authorityId);
const result = await commitBaselineSessionStateEvent(storage, namespace, storageLimit,
  projected.events[0].output.copyBytes(), limits, documentLimit, authorityId);
```

使用存储结果,在向召唤者识别事件之前。如果它回来 `conflict`,阅读当前历史,以评估获胜的更新。
