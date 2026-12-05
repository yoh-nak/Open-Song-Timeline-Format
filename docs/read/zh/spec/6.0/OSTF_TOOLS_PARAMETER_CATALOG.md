# OSTF Tools 参数目录

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

**开发草案 · 辅助翻译**

宿主提供项目中一个插件实例的授权参数视图。

`revision` 标识目录契约版本（1）。`projectId` 和 `instanceId` 标识目标。`projectRevision` 和 `catalogRevision` 分别表示项目和目录的当前修订号。`plugin.format` 和 `plugin.pluginId` 标识格式和产品。

`parameters[]` 中的每项都有 `id`、`name` 和可选的 `description`。可选的 `semantic` 记录语义 ID 和来源（`vendor`、`adapter`、`host`）。`access` 具有独立的 `read`、`write`、`automate` 和 `modulate` 权限。有读取权限时才提供当前值 `value`。

`number` 具有有限的 `minimum`、`maximum` 和 `unit`。可选的 `conversion` 用 `kind: "linear"`、`nativeUnit`、`nativeMinimum` 和 `nativeMaximum` 描述线性映射。`boolean` 使用布尔值。`choice` 使用 `choices` 中的 `id`，`label` 用于显示。

SDK 最多读取 65,536 字节的 UTF-8 JSON，并拒绝重复键或 ID、未知字段及与类型或权限不符的值。应用前，宿主核对目标、修订号和权限，适配器检查原生范围和精度。

Windows 参考示例把 VST3 归一化值和 CLAP 线性增益比表示为百分比。两个 SDK 核对应用前、应用后和撤销后的值。共享 JSON 用例覆盖布尔和选项类型。 [运行示例](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

[源文](../../../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

<a id="typed-edit-proposal-reference"></a>

TypeScript 和 Python SDK 可使用解析后的提案与当前授权目录执行同样的预检。 [SDK API](../../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## 应用前核对带类型的提案

`set-typed-plugin-parameter` · `plugin-parameter`

`projectId`, `instanceId`, `projectRevision`, `catalogRevision`, `parameterId`, `before`, `after`.

数值须使用公开单位。应用已通过检查的提案前，仍须确认操作并由适配器复核原生值。原有数值操作继续可用。 [`set-plugin-parameter`](../../../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#typed-edit-proposal-reference)

CLAP 测试开关明确将已知的原生值 0 和 1 映射到 JSON 布尔值。仅有两个取值的范围不足以判断其含义。 [布尔值重放](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

选项 ID 与标签和显示顺序独立。适配器将每个 ID 映射到原生值。 [选项重放](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

<a id="routing-edits-to-multiple-instances"></a>
### 向多个实例路由编辑

参考宿主列出可见实例，并核对提案与所选实例 ID。两种格式共享项目修订号。撤销时会重新核对读写权限。 [VST3 / CLAP](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

实例发现和结果恢复受每个本地客户端自己的权限约束。客户端可撤销自己最近一次符合条件的编辑。关闭连接后，该客户端的访问权限失效，其他客户端继续使用同一项目和修订。

宿主将设备操作权限绑定到获准的 Project Sync 订阅。替换或关闭订阅会撤销旧连接。新连接拥有独立的编辑结果访问范围。

每次新应用或撤销只发布一次修订。重放与拒绝不产生新修订。获取视图失败时，宿主先重试发布，再确认后续编辑。

参考实现将目标设备保存到同一检查点。撤销最近的编辑会精确恢复上一个 ZIP。 [OSTFP](../../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

保存路径先按通道 ID 和设备 ID 定位状态，再核对格式与产品 ID。相同产品的不同实例可分别保存状态。

重新载入外部保存时，宿主在发布前核对全部绑定并恢复所有设备。恢复失败时回滚设备状态并保留以前的视图。 [OSTFP](../../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

如果恢复期间提交了更新的检查点，宿主回滚恢复过程，且不发布已被覆盖的视图。重新打开时使用最新保存的修订。

回滚失败后，已关闭会话的读取、编辑和历史结果查询均失效。新会话从现有的持久检查点重新打开。

<a id="block-scoped-automation-proposal-reference"></a>

## 块内自动化提案

`automate-typed-plugin-parameter` · `plugin-parameter` · `blockId` · `points[{frameOffset, value}]`

宿主将 ID 绑定到处理块及其时钟和范围。采样帧偏移从零开始，必须是严格递增且小于块长度的整数。每个值持续到下一点或块末尾。宿主检查读取和自动化权限、当前值、修订号和块 ID，并在执行已确认操作前复核。 [共享验证](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

## 替换已保存的设备自动化点

提供归档的精确标识、轨道 ID、现有整数源 Tick，以及 0 到 1 的归一化值。写入器更新一个数值阶跃点及 Production 摘要，并保留其他 Production 内容、乐曲、状态和素材字节。 [重放验证](../../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

开发版 SDK 也能在同类轨道未占用的 Source Tick 插入一个归一化点。已有点的位置会被拒绝，宿主保留原始 ZIP 以便撤销。 [SDK API](../../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point)

删除操作移除一个现有点并保留轨道。轨道必须至少保留一个点。在设备轨道的新首点之前，基准值未解析。 [SDK API](../../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point)

<a id="negotiating-a-persisted-edit"></a>

### 协商持久化编辑

`edit-saved-device-automation-point` · `saved-device-automation-point` · `edit-transaction` · `saved-automation-edit`

`projectId`, `baseRevision`, `baseSha256`, `laneId`, `atTick`, `before`, `after`

两个 SDK 编码相同的保存编辑提案。宿主检查获准的轨道与 Tick、修订号、归档摘要和原值。确认后再次检查权限并按修订号条件保存。其他保存先完成时，本提案被拒绝且不产生撤销凭据。

插入使用 `insert-saved-device-automation-point`、原目标以及 `edit-transaction` 和 `saved-automation-insert` 能力。`before` 为 JSON `null`，表示该 Tick 未占用。宿主核对已审阅的 ZIP，对已占用或并发冲突的位置拒绝插入。 [示例](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

Windows VST3 参考 Tool 也通过原生接口返回插入提案。保存前由宿主确认目标位置仍为空。

删除使用 `remove-saved-device-automation-point` 与 `saved-automation-remove` 能力。提案的 `before` 为已审阅数值，`after` 为 JSON `null`。宿主在保存前核对修订和现有点。 [回放](../../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

<a id="refreshing-saved-point-views-after-commit"></a>

### 保存后刷新自动化点视图

两个 SDK 从已提交的 SQLite 检查点中提取授权范围内的点。编辑和撤销通知修订版 2 和 3。预览、拒绝和过期提案不产生通知。保存发生竞争时，仅通知成功提交的一方。缩小编辑器的查看范围后拒绝旧响应。 [保存后同步自动化](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

在 Windows 上向保存编辑命令添加同步探针和测试模块的路径。两个 VST3 Tool 实例重放每个 SDK 的七个阶段，并核对视图字节、延迟响应和已撤销的订阅。

<a id="vst3-proposal-round-trip"></a>

#### VST3 提案往返

宿主通过提案 ABI 发送六项选择上下文。VST3 测试模块返回添加新值的提案。两个 SDK 与原生回复的字节一致。宿主核对上下文和权限，只保存已获批准的编辑。 [向 VST3 请求已保存点的编辑提案](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

CLAP 先完成保存并推进修订号。新的 VST3 提案保留该保存。撤销恢复与 CLAP 保存时完全相同的 ZIP，并再次推进修订号。即使摘要相同，旧提案也依然过期。

Windows 探针也在两个 VST3 Tool 实例中重放竞争保存的七个阶段。修订版 2 到 5 触发刷新。冲突和过期重试不会触发快照读取。

插入视图通过 `normalizedValue: null` 表示指定 Tick 没有保存点。插入、撤销和竞争获胜的保存会在提交后同步各自的值。 [回放](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)
