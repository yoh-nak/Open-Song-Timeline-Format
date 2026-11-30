<a id="候補ostfpのホスト拡張を保存する"></a>
# 在候选 OSTFP 中保存宿主扩展

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/candidate-production-host-extension.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/candidate-production-host-extension.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/candidate-production-host-extension.md) [![简体中文](../../../../images/nav/lang-zh.svg)](candidate-production-host-extension.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../examples/sdk/candidate-production-host-extension.md)



目标是与Production相匹配的候选人OSTFP。例如,主持人自己管理。 `org.example.daw` 保存设置。在编辑开始时保持ZIP的SHA-256和长度,并在确认时交付当前的ZIP。如果您先确认了其他编辑,则SDK `SDK.STALE_ARTIFACT` 我将返回。

## TypeScript

```ts
const namespace = "org.example.daw";
const version = "1";
const context = { candidate: true };
const previous = await inspectOstfpProductionHostExtension(openedBytes, limits, namespace, version, context);
const base = await ByteSequence.capture(openedBytes, limits.maxArchiveBytes).identify();
const write = previous ? replaceCandidateProductionHostExtension : addCandidateProductionHostExtension;
const payload = new TextEncoder().encode(JSON.stringify({ toolOrder: ["scale", "velocity"] }));
const output = await write(currentBytes, base, limits, namespace, version, payload);
const saved = await inspectOstfpProductionHostExtension(output.copyBytes(), limits, namespace, version, context);
```

## Python

```python
import json

namespace, version = "org.example.daw", "1"
previous = inspect_ostfp_production_host_extension(opened_bytes, limits, namespace, version, candidate=True)
base = ByteSequence.capture(opened_bytes, limits.max_archive_bytes).identify()
write = replace_candidate_production_host_extension if previous else add_candidate_production_host_extension
payload = json.dumps({"toolOrder": ["scale", "velocity"]}).encode("utf-8")
output = write(current_bytes, base, limits, namespace, version, payload)
saved = inspect_ostfp_production_host_extension(output.copy_bytes(), limits, namespace, version, candidate=True)
```

`openedBytes` / `opened_bytes` 编辑开始时的ZIP`currentBytes` / `current_bytes` 确认前的ZIP,`limits` 是主持人设置的SDK的阅读限制。在存储返回的ZIP之前,请确保主机交易中标准修正没有发生变化。提供 Undo 的主持人将保持预定工作。

如果要删除,`removeCandidateProductionHostExtension` / `remove_candidate_production_host_extension` 将相同的包装、识别、名称空间和版本交付给您。如果您有Expression 或 DSP,请参阅存储的列表、嵌入式证据和生产黑客,则需要单独审查。

[火焰参考](../../sdk/API_REFERENCE.md)

<a id="固定54のホスト拡張を移行前に確認する"></a>
## 固定 5.4 主机扩展在转移之前检查

如果固定 5.4 OSTFP 对 Production 有主机扩展,则标准草案转移将相关文件转换为审查。在 TypeScript 中 `extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)`在Python `extract_ostfp_migration_review_companions(source, limits, max_extracted_bytes)` 使用它,您可以获取原始 ZIP 识别和评论的 Production 原件。诊断 `draft-production-review-required` 基于文件护照,转移官员可以识别对象。

要继续转移,扩展主持人将查看Score的ID、修改、范围和外部状态。只要能在新Score中确认依赖的存在,主持人 `transferReviewedProductionHostExtension` 又是 `transfer_reviewed_production_host_extension` 在评论时,先前ZIP和候选人ZIP的识别符号,对象的名称空间和版本,并通过评论JSON注册。根据依赖确认的结果,主持人可以使用原始插件或交付适合候选人的插件。请保留原始 ZIP 和评论文件,以便您可以跟踪评论结果。

```ts
const migrated = await transferReviewedProductionHostExtension(
  currentBaselineBytes, reviewedBaselineIdentity,
  currentCandidateBytes, reviewedCandidateIdentity,
  limits, "org.example.host", "1.0", reviewedPayload,
);
```

```python
migrated = transfer_reviewed_production_host_extension(
    current_baseline_bytes, reviewed_baseline_identity,
    current_candidate_bytes, reviewed_candidate_identity,
    limits, "org.example.host", "1.0", reviewed_payload,
)
```

兩個識別人員在評論開始時獲得,`reviewedPayload` / `reviewed_payload` 将由主持人确认的 JSON 对象的 UTF-8 比特交付。SDK 确认已指定的扩展存在,并且候选人未注册相同的名称空间和版本组。如果任何 ZIP 已更改,请重新审查当前内容。
