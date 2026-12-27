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

<a id="global-lane-audition"></a>

<a id="グローバルレーンのtool試聴を保存復元する"></a>
## 保存并恢复环球巷工具监听

▁如果您选择了诸如代码或分级等全局道,主机将从道ID中绘制一个专用的音源和FX顺序.▁该道的音乐信息仍保留在Core的现有项目中,监听设置在制作会话中. `hostExtensions` 省省吧,不整齐的 `.ostf` ▁在使用同一种配置时,由主机管理.

```mermaid
flowchart LR
  C["Coreのグローバルレーンと選択範囲"] --> H["ホストが試聴を開始"]
  P["OSTFPのProduction Session hostExtensions"] --> R["レーンIDから音源・FXを照合"]
  R --> H
  H --> I["割り当てた音源"]
  I --> F["FXを配列順に処理"]
  F --> O["ホストの試聴出力"]
```

使用现有存储合同的仅主机有效载荷的一个例子。Namespace `org.example.lane-audition` 版本数 `1` 用于样本. 道道ID和位站ID由主机支持.

```json
{
  "routes": [
    {"laneId": "harmony.chords", "instrument": "chord.keys", "effects": ["filter", "delay"]},
    {"laneId": "harmony.scales", "instrument": "scale.keys", "effects": ["gain"]}
  ]
}
```

| 項目 | ⁇ |
|---|---|
| `routes[].laneId` | 由主机定义的稳定标识符 。▁它不依赖于显示名称或屏幕上的位置 。 |
| `routes[].instrument` | 解析音源槽的逻辑ID. Hosts支持插件和内置音源. |
| `routes[].effects` | ▁按处理顺序排列的 FX 槽的逻辑ID 组合. 空数组只是一个声音源. Each ways▁有专用的处理路径. |

▁主机负责解决插件的实体,预设和二进制状态.▁在提及已存在的生产设备的执行中,设备状态和材料的匹配是 [读设备列和?](ostfp-production-attachment.md) ?▁文件的绝对路径被放置在主机的本地配置中 。▁如果没有相应的道,▁或者无法解决指定的音源或 FX , 则保存的分配将被保留 。 样本停止在道单元中监听准备 。

保存时,请拨打上面的添加/替换 API,并在重新打开时读取适用的扩展名.▁如果您想要听取工具,主机将管理选择和听力的开始/停止,并且只为解析的路由提供试运行事件. Normal MIDI tracks, CC, Bend, 以及 ATs▁在分数中不创建. Existing. `track-tick-range` 如果要使用环球航道的听觉测试,就需要与不同的主体和能力达成一致.

▁此示例 ? 读取和分配恢复 。▁必须验证其他公司主机之间的逻辑 ID,▁如应用和倾听实际状态 。▁如果您有其他文件, 取决于制作摘要,▁请遵循现有的编辑 ? s 。

```sh
python -B examples/sdk/global-lane-audition.py
```

[Python 圆通航测试](../../../../../examples/sdk/global-lane-audition.py)
