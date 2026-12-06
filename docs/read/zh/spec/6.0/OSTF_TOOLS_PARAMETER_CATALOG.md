# OSTF Tools 参数目录

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

**开发草案 · 辅助翻译**

**开发草案。** 目录修订版 1 描述主机对一个已加载插件实例授权公开的视图。这是可与 [Editing Profile](OSTF_TOOLS_EDITING_PROFILE.md) 和 [Project Sync](OSTF_TOOLS_PROJECT_SYNC.md) 配合的可选运行时交换。其修订号独立于 Core 和 OSTFP 的版本。既有 Tool 的发现和编辑请求继续沿用原有契约。

<a id="identity-and-capabilities"></a>
## 标识与能力

| 字段 | 含义 |
|---|---|
| `revision` | 目录契约的修订号。本草案接受 1。 |
| `projectId`、`instanceId` | 当前打开的项目及其中已加载的插件实例。主机管理其范围。 |
| `projectRevision`、`catalogRevision` | 正的安全整数。主机提交编辑时推进项目修订号，描述或能力映射变化时推进目录修订号。客户端提出写入前必须重新读取并核对当前授权。 |
| `plugin.format`、`plugin.pluginId` | 格式和产品的不透明标识。参数 ID 是在此目录内唯一的不透明字符串。 |
| `parameters[].id`、`name`、`description` | 目录中稳定的参数 ID、显示名称及可选说明。供人阅读的标签可以独立于 ID 变化。 |
| `parameters[].semantic` | 可选的 `id` 和 `source`。来源为 `vendor`、`adapter` 或 `host`，用于说明语义声明来自何处。省略表示语义未知。仅有相同语义 ID 无法确定声音等效，也不授权替换。 |
| `parameters[].access` | 此视图的四个独立布尔标志：`read`、`write`、`automate` 和 `modulate`。有读取授权时必须包含当前值，无读取授权时省略该值。主机根据当前授权和已实现操作计算实际访问权限。 |

<a id="values-and-conversion"></a>
## 值与转换

| 参数类型 | 值与取值域 |
|---|---|
| `number` | 有限数值，具有有限且包含端点的 `minimum`、`maximum` 和非空 `unit`。区间宽度必须有限。固定值可使用相等的最小值和最大值。 |
| `boolean` | JSON 的 `true` 或 `false`。 |
| `choice` | `choices` 中声明的某个字符串 ID。每项都有 `id` 和显示用 `label`。标签可以重复，ID 不可重复。 |

数值参数可声明 `conversion`，其中包含 `kind: "linear"`、`nativeUnit`、`nativeMinimum` 和 `nativeMaximum`。原生区间端点必须递增且区间宽度有限，并映射到递增的公开区间 `[minimum, maximum]`。对于原生区间内部的值，取它在原生区间中的相对比例，并映射到公开区间的相同比例处。省略时仅公布公开的值域。适配器可显式公开原生范围的子集；应用编辑时负责实际转换，并检查原生精度、范围和当前状态。

解析器最多接受 65,536 个 UTF-8 字节，并拒绝重复 JSON 键、重复 ID、未知字段、无效修订号和与声明类型或授权不符的值。空参数数组有效。目录数据描述可用操作；主机仍需核对授权和信息是否最新，并报告原生操作的结果。

TypeScript 和 Python SDK 解码数值型、布尔型和选择型描述符。Windows 参考测试比较运行中的一个 VST3 增益与一个 CLAP 增益目录；两者在共同值域中均以百分比表示。适配器内部，VST3 使用归一化值，CLAP 使用线性增益比值。此参考测试应用即时数值写入。 [重放实际增益目录](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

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

<a id="linear-ramps-in-an-issued-block"></a>
## 已签发块中的线性斜坡

可选的修订版 1 操作 `ramp-typed-plugin-parameter` 使用目标 `plugin-parameter` 和主机能力 `offline-linear-render`。它与阶跃操作分别协商，以便主机公布对所选实例能够保证的插值。主机签发块，并在 `linearParameterIds` 中列出可用的数值参数 ID。该参数仍需具备 `read` 和 `automate` 权限，缺少授权时返回 `denied`。

输入沿用阶跃提案的 ID、修订号、`before`、`unit` 和 `blockId`。每个点包含 `frameOffset`、`value` 和 `durationFrames`。斜坡从 `frameOffset` 处保持的值开始，在 `frameOffset + durationFrames` 处达到 `value`。偏移量位于所签发块内，时长为 1 到 `frameCount` 的整数采样帧。一个请求中的斜坡按时间排序，区间端点可以相接。无效的点、时长或重叠会返回 `invalid-point`。只有适配器能将进行中的斜坡延续到后续块时，主机才提供跨块斜坡。

例如，在 512 帧的块中，可从第 508 帧开始用 8 帧渐变到 25%，并在下一块达到目标值。AUv3 测试在确认后重新检查授权，并在派发时消耗该块。离线渲染保留已保存的自动化和撤销栈。现有阶跃点仍保留两个字段。本草案新增运行时操作，已发布的文件格式保持原样。 [参考测试](../../../../../examples/sdk/tools-editing/check_au_parameter_tree.py)

如果斜坡延续到下一块，AUv3 参考适配器会保留区间直至预定终点。对于同一参数，起点早于终点的新阶跃或斜坡都会被拒绝，即使来自其他请求。起点恰好位于终点的事件可以接受。适配器会在原生调度前检查整个批次。SDK 的单请求校验不跟踪适配器的渲染位置或待处理事件。

<a id="reference-timed-offer-discovery"></a>
### 查询定时处理邀约

本地主机可以为某个连接启用 `read-timed-offer`（MCP 中为 `ostf_read_timed_offer`），参数为 `instanceId`。响应中的 `offer` 包含操作、目标、提案修订号、所需主机能力、项目和实例 ID、当前项目与目录修订号、获准参数 ID 和点数上限。`block` 含不透明 ID、帧数和采样率。主机签发块，渲染范围变化时撤回。例如，客户端可以查询主声部增益在 48000 Hz 的 512 帧块中可使用两个线性斜坡点。参考实现将查询到的邀约绑定到一个连接；过期、派发后或没有获准块时返回 `{"offer":null}`。查询保持原生处理与已保存项目原样。

同一连接可将 `instanceId` 和 JSON 提案字符串传给 `preview-timed-render` 与 `render-timed`（MCP 中为 `ostf_preview_timed_render` 和 `ostf_render_timed`）。确认后，主机重新检查邀约标识、客户端及参数授权和提案。获准的渲染在派发前消耗邀约，并从参考处理器返回有容量限制的 PCM。其他连接发送同一提案会被拒绝；重发已消耗邀约返回 `stale-block`。派发前检测到取消时，只要原范围仍有效，邀约便可继续使用。即时编辑和撤销的行为及兼容性保持不变。

邀约和成功的渲染响应都含 `audioFormat`，包括以 Hz 为单位的 `sampleRate`、`frameCount`、`channelCount` 和 `layout`。扁平的 `samples` 数组包含有限的 PCM 数值。`planar` 的索引为 `channel * frameCount + frame`，`interleaved` 为 `frame * channelCount + channel`，均从 0 开始。立体声 CLAP 的 planar 测试中，通道 0 的 4 个样本排在通道 1 的 4 个样本之前。成功响应保留适配器的样本顺序。样本数无效或含非数值、非有限样本时，主机返回 `invalid-render-result` 且不发布 PCM。已经派发的邀约保持已消耗状态。

对于定时操作，参考管道的 `describe` 和 MCP 的 `tools/list` 发布相同的 `outputSchema`。客户端可验证邀约、决策和 PCM 结果的结构。主机还检查依赖实时状态或多个字段的约束，包括样本数、授权有效性和一次性派发。

<a id="pcm-that-exceeds-the-inline-limit"></a>
### 超出内嵌上限的 PCM

定时结果超出内嵌上限时，`render-timed` 保留 PCM，并用 `audioArtifact` 代替 `samples`。样本顺序仍由 `audioFormat` 描述。描述符包括不透明 ID、`encoding: "f64le"`、字节长度、SHA-256 摘要、最大分块大小和以秒为单位的有效期。字节是无容器头的小端 IEEE 754 binary64 样本。例如，48000 帧的立体声块占 768000 字节。

同一连接可以调用 `read-timed-audio` 或 `ostf_read_timed_audio`，传入 `instanceId`、`artifactId`、`byteOffset` 和 `byteLength`。成功时会用 `dataBase64` 返回所请求的字节，并附偏移与长度。客户端可重复读取范围、拼接各块并核对 SHA-256。参考实现每连接仅保留一份快照，最多 4 MiB，有效期 60 秒，分块最多 16 KiB。新快照替换旧快照。连接关闭、快照过期或参数授权撤销会返回 `not-found`。读取不会再次渲染。超过参考实现 PCM 容量的邀约会在确认前被拒绝。

如果已完成渲染的响应丢失，可在同一连接中使用原 `instanceId` 和 `blockId` 调用 `read-timed-audio-result` 或 `ostf_read_timed_audio_result`。主机在同一连接内签发不同的块 ID。响应返回保留的渲染描述符，不可用时返回 `not-found`。恢复描述符与读取字节遵守相同的授权及有效期检查。快照已保留后取消，可能不发送原响应，但仍可取得描述符。原生派发前取消则不创建快照。

<a id="editing-a-persisted-device-step-point"></a>
## 编辑已保存的设备阶跃点

包准备 API 通过归档的精确标识、自动化道 ID 和已有的 Source Tick 定位一个已保存点。取值归一化到 Production 的设备域 [0, 1]。准备操作更新点值和 Manifest 中的 Production 摘要，保留 Score、原生状态、其他道和 Production 的其余标记。主机事务确认后可以保存准备好的归档，并保留原 ZIP 以便撤销。块提案的范围仍限于一个渲染块。 [保存与撤销重放](../../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

SDK 也可在同类自动化道的空闲 Source Tick 准备插入一个归一化数值点。它保留现有点并按 Tick 顺序插入，位置已占用时返回 `SDK.INVALID_ARGUMENT`。条件保存和恢复精确原归档的撤销使用同一主机事务。 [插入示例](../../examples/sdk/tools-editing/README.md#insert-a-saved-device-automation-point)

删除准备操作接收相同的归档标识、自动化道及已有 Source Tick，保留相邻点和自动化道。该道必须至少保留一个点。如果前面有点，空 Tick 会报告延续自该点的保持值。设备自动化道的新首点之前，基准值未解析。主机可通过恢复保留的归档进行撤销。 [删除示例](../../examples/sdk/tools-editing/README.md#remove-a-saved-device-automation-point)

<a id="negotiating-a-persisted-edit"></a>
### 协商替换已保存的自动化点

可选参考操作 `edit-saved-device-automation-point` 使用修订版 1 封装、目标 `saved-device-automation-point` 和主机能力 `edit-transaction`、`saved-automation-edit`。输入包含七个字段。

| 字段 | 含义 |
|---|---|
| `projectId` | 主机为该项目分配的不透明 ID。 |
| `baseRevision` | 参考主机发出的正十进制修订字符串。 |
| `baseSha256` | 基础归档字节的小写 SHA-256。 |
| `laneId`、`atTick` | 已保存的自动化道和已有的整数 Source Tick。 |
| `before`、`after` | 当前值和提案值，均归一化到 [0, 1]。 |

主机确认对该自动化道和 Tick 的保存编辑授权，比对当前修订号、归档标识和点值，并以完全相同的基础字节准备编辑。确认时重新检查授权，仅在修订号仍匹配时保存候选归档。预览、值未变化、拒绝授权或过期请求均保持当前检查点不变。撤销需要已提交的保存回执，并且只有已保存修订仍为当前修订时才恢复原归档。参考实现使用 SQLite 完成条件保存。

<a id="vst3-proposal-round-trip"></a>
#### VST3 提案往返

Windows 测试模块在发现描述符中声明持久化操作。主机通过现有 Tool 提案 ABI 发送六个上下文字段，省略 `after`。Tool 返回提案封装和全部七个字段。主机先将封装和上下文与原请求核对，再检查当前授权、修订号与归档标识。Tool 可以拒绝接受所选范围。测试模块提出将选定测试点的值减半，由主机决定是否提交。 [原生提案重放](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

保存发生冲突或撤销后，主机必须使用当前修订号、归档标识和点值请求新提案。恢复相同的归档字节会保留归档标识，但推进主机修订号。针对旧修订签发的提案仍然过期。参考实现以已提交的 CLAP 点更改为基础重新准备 VST3 编辑，应用或撤销 VST3 编辑时均保留另一条自动化道。

Windows 探针也在两个 VST3 Tool 实例中重放竞争保存的七个阶段。修订版 2 到 5 触发刷新。冲突和过期重试不会触发快照读取。

<a id="negotiating-a-persisted-insertion"></a>
### 协商插入已保存的自动化点

可选参考操作 `insert-saved-device-automation-point` 沿用替换操作的修订版 1 封装和目标 `saved-device-automation-point`。主机需具备 `edit-transaction` 和 `saved-automation-insert`。输入仍为相同的七个字段。插入时 `before` 为 JSON `null`，表示指定的 Source Tick 没有已保存的点。`after` 是 [0, 1] 内的归一化数值。从另一个 Tick 延续的值不会占用目标 Tick。

主机将返回的提案绑定到签发时的插入操作、自动化道、Tick、基础修订号、ZIP 哈希和目标应为空的条件。确认时重新检查该道和 Tick 的授权，仅在当前修订号及基础字节完全匹配时保存。当前修订中已有点则返回 `occupied-point`。较新的检查点在初次验证时会导致 `stale`，若其抢先完成条件保存则返回 `conflict`。被拒绝或冲突的插入不会改变当前检查点和撤销历史。

参考主机通过 TypeScript 和 Python 编码的请求以及原生 VST3 提案 ABI 验证插入。Windows 测试 Tool 声明支持插入，并在收到 `before: null` 后为获准的自动化道和 Tick 返回一个提案。其他道或数值替换上下文会被拒绝。准备或保存前，主机会独立检查该位置是否已有点。 [插入提案重放](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="negotiating-a-persisted-removal"></a>
### 协商删除已保存的自动化点

可选操作 `remove-saved-device-automation-point` 沿用修订版 1 封装和目标 `saved-device-automation-point`，需要 `edit-transaction` 和 `saved-automation-remove`。七个字段中的 `before` 为已确认的归一化值，`after` 为 JSON `null`。发给 Tool 的请求省略 `after`，Tool 返回的提案包含该字段。

主机将提案绑定到签发的上下文，并再次检查授权、修订号、ZIP 哈希和点的精确数值。点不存在则返回 `missing-point`，若为该道的最后一个点则返回 `last-point`。准备期间若另一写入者先提交，条件保存会返回 `conflict` 并保留成功提交的点。新提案须使用成功提交的修订号、ZIP 和已确认点值。撤销已确认的删除会恢复原始归档。 [原生删除重放](../../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

<a id="refreshing-saved-point-views-after-commit"></a>

### 保存后刷新自动化点视图

两个 SDK 从已提交的 SQLite 检查点中提取授权范围内的点。编辑和撤销通知修订版 2 和 3。预览、拒绝和过期提案不产生通知。保存发生竞争时，仅通知成功提交的一方。缩小编辑器的查看范围后拒绝旧响应。 [保存后同步自动化](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

在 Windows 上向保存编辑命令添加同步探针和测试模块的路径。两个 VST3 Tool 实例重放每个 SDK 的七个阶段，并核对视图字节、延迟响应和已撤销的订阅。

在插入的参考范围视图中，目标 Tick 为空时使用 `normalizedValue: null`。即使自动化道仍保持前一个 Tick 的值，该字段也只反映当前位置是否有保存点。插入试验在保存后发布新点，撤销后发布 `null`，同一 Tick 冲突时发布成功提交的点。只有检查点的已提交修订才触发新的快照读取。 [插入同步重放](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

删除使用同一保存点占用视图。删除提交后，该行包含 `null`，撤销会恢复点值。删除被拒时，视图保留最后一次已提交的修订，包括并发中成功提交的值。 [删除同步重放](../../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)
