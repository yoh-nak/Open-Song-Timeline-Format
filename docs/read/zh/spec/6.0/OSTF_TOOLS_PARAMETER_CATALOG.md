<a id="ostf-tools-parameter-catalog"></a>
# OSTF Tools 参数目录

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![简体中文](../../../../images/nav/lang-zh.svg)](OSTF_TOOLS_PARAMETER_CATALOG.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)



**开发草案。** 目录修订版 1 描述主机对一个已加载插件实例授权公开的视图。这是可与 [Editing Profile](OSTF_TOOLS_EDITING_PROFILE.md) 和 [Project Sync](OSTF_TOOLS_PROJECT_SYNC.md) 配合的可选运行时交换。其修订号独立于 Core 和 OSTFP 的版本。既有 Tool 的发现和编辑请求继续沿用原有契约。

<a id="identity-and-capabilities"></a>
## 标识与能力

原生适配器范围为 VST3、CLAP 和 Audio Units（AU）。AAX 不在适配器规范及一致性测试范围内。Production Session 可将已有的 `aax` 设备格式标识符保留为已保存的项目数据。宿主仅公布对已加载且获授权的实例可执行的操作。

| 字段 | 含义 |
|---|---|
| `revision` | 目录契约的修订号。本草案接受 1。 |
| `projectId`、`instanceId` | 当前打开的项目及其中已加载的插件实例。主机管理其范围。 |
| `projectRevision`、`catalogRevision` | 正的安全整数。主机提交编辑时推进项目修订号，描述或能力映射变化时推进目录修订号。客户端提出写入前必须重新读取并核对当前授权。 |
| `plugin.format`、`plugin.pluginId` | 格式和产品的不透明标识。参数 ID 是在此目录内唯一的不透明字符串。 |
| `parameters[].id`、`name`、`description` | 目录中稳定的参数 ID、显示名称及可选说明。供人阅读的标签可以独立于 ID 变化。 |
| `parameters[].semantic` | 可选的 `id` 和 `source`。来源为 `vendor`、`adapter` 或 `host`，用于说明语义声明来自何处。省略表示语义未知。仅有相同语义 ID 无法确定声音等效，也不授权替换。 |
| `parameters[].access` | 此视图的四个独立布尔标志：`read`、`write`、`automate` 和 `modulate`。有读取授权时必须包含当前值，无读取授权时省略该值。主机根据当前授权和已实现操作计算实际访问权限。 |

参考管道发布 `read-catalog` 的 JSON Schema。同一架构也用作 MCP 工具 `ostf_read_catalog` 的输出架构。客户端可区分可见目录、表示实例不可用的 `{"catalog":null}` 以及传输错误。架构定义响应结构。准备提案前，请使用 SDK 解析器检查值的范围、ID 的唯一性，以及取值是否属于允许的选项。

参考管道和 MCP 也发布即时编辑 Preview、Apply、回执查询和撤销的响应架构。`checked` 表示 Preview 成功。`applied` 包含已提交的项目修订及已核对的值。`sync: "pending"` 表示编辑已提交，等待向 Project Sync 发布。

参考管道与 MCP 公布实例发现的响应模式。列表包含各可见实例的 ID、原生格式及插件 ID。空列表也是成功响应。外部检查器仍兼容不公布此模式的早期宿主。

参考回放在请求编辑前，核对各目录与发现结果中的实例 ID、原生格式和插件 ID。使用两个设备的测试中，初始的两份目录还必须对应同一工程及其修订号。

Python 和 JavaScript 参考宿主使用相同的响应架构。外部检查器接受 `--require-reply-schemas`，用于核对声明的定义并验证实际响应。

<a id="values-and-conversion"></a>
## 值与转换

| 参数类型 | 值与取值域 |
|---|---|
| `number` | 有限数值，具有有限且包含端点的 `minimum`、`maximum` 和非空 `unit`。区间宽度必须有限。固定值可使用相等的最小值和最大值。 |
| `boolean` | JSON 的 `true` 或 `false`。 |
| `choice` | `choices` 中声明的某个字符串 ID。每项都有 `id` 和显示用 `label`。标签可以重复，ID 不可重复。 |

数值参数可声明 `conversion`，其中包含 `kind: "linear"`、`nativeUnit`、`nativeMinimum` 和 `nativeMaximum`。原生区间端点必须递增且区间宽度有限，并映射到递增的公开区间 `[minimum, maximum]`。对于原生区间内部的值，取它在原生区间中的相对比例，并映射到公开区间的相同比例处。省略时仅公布公开的值域。适配器可显式公开原生范围的子集；应用编辑时负责实际转换，并检查原生精度、范围和当前状态。

解析器最多接受 65,536 个 UTF-8 字节，并拒绝重复 JSON 键、重复 ID、未知字段、无效修订号和与声明类型或授权不符的值。空参数数组有效。目录数据描述可用操作；主机仍需核对授权和信息是否最新，并报告原生操作的结果。

TypeScript 和 Python SDK 解码数值型、布尔型和选择型描述符。Windows 参考测试比较运行中的一个 VST3 增益与一个 CLAP 增益目录；两者在共同值域中均以百分比表示。适配器内部，VST3 使用归一化值，CLAP 使用线性增益比值。此增益比较验证即时数值编辑。 [重放实际增益目录](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

共用的 Python 参考宿主可以应用和撤销布尔及选项编辑。原生适配器转换数值，客户端发送 JSON 布尔值或目录选项 ID，无需单位。Windows 的 VST3 和 CLAP 参考测试通过 JSON 管道验证两种类型的回读、回执重试和撤销。

AUv3 参考测试通过在适配器中映射已知增益值，检验相同的两种离散编辑类型。运行 AU 参数树检查器时，请传入 `--discrete` 和已编译的探针。回放测量两个实例的输出，验证撤销，并在新实例中恢复编辑后的状态。

保存回放使用同一插件产品的两个实例测试布尔和选项编辑。宿主将编辑后的设备状态保存到 OSTFP，经 Project Sync 发布带类型的值，并在新实例中重开两个设备。撤销恢复原始 OSTFP 的字节。另一设备、乐曲文件及源 WAV 的字节在编辑过程中保持不变。

保存回放还会在第一个宿主等待确认时，由第二个宿主提交另一设备的编辑。第一个提案因过期被拒绝，且不留下回执或原生写入。显式同步后，先保存的 OSTFP 与带类型的 Project Sync 视图一致。使用旧修订号撤销时，先保存的归档保持原样。

参考测试还会检查写入原生插件后的保存冲突。如果第二个宿主先保存，原宿主将精确还原插件状态并保留当前的 Project Sync 视图。失败的编辑没有应用回执，也没有可用的撤销记录。显式同步后会载入先保存的状态。

参考测试模拟插件适配器载入已保存状态后报告失败。宿主恢复先前的实时状态并保留已发布的修订。重试成功后会载入已保存状态，并发布一个新修订。

如果原生恢复期间第二次保存超越了正在载入的带类型检查点，参考宿主会恢复之前的实时状态并保留当前 Project Sync 修订。重新打开时，会载入最新保存的归档并在新会话中发布恢复的带类型值。

如果原生恢复与回滚均失败，参考宿主会关闭受影响的工程会话。现有目录和编辑客户端失去访问权限，现有 Project Sync 订阅也无法继续读取。新会话可以载入最后一次提交的 OSTFP。

会话关闭后，之前连接的 JSON 管道客户端会收到空的实例列表和 null 目录。预览、应用、查询回执和撤销均被拒绝。返回值沿用已发布的输出模式。

应用或撤销保存失败可能留下已暂存的原生插件更改。如果原生设备无法回滚，参考宿主会返回 reopen-required，关闭客户端和 Project Sync 的访问，并允许新会话载入最后一次提交的 OSTFP。

在写入原生设备后撤销客户端的写入权限也可能需要回滚。如果回滚失败，同样关闭会话并返回 reopen-required。

MCP 保存回放在应用中断且无法回滚后重启宿主进程。重新打开的会话读取最后一次提交的 OSTFP，没有找到中断写入的成功回执，并拒绝发往已关闭会话的提案。为新会话创建的提案可以基于同一个已提交归档进行保存和撤销。

中断的撤销具有独立的持久回执标识。撤销未提交时，重新打开的宿主保留此前的应用及其保存检查点。应用回执仍留在存储中，但新连接没有已关闭 MCP 会话中的两个请求 ID。

已保存的应用在回复到达前可能被后续保存超越。MCP 参考实现保留两次保存各自的精确持久回执。如果过期的原生设备状态也无法回滚，客户端需要重新打开。撤销此前的应用无法覆盖更新的检查点。

如果恢复要求重新打开工程且原生回滚成功，参考实现会保留最后发布的目录，并拒绝该工程内所有实例的新写入和预览。重新打开后，客户端可以读取最新检查点并根据当前修订创建提案。

<a id="typed-edit-proposal-reference"></a>
## 带类型的编辑提案

TypeScript 和 Python SDK 提供即时提案与块范围提案的参考检查。输入为已解码的请求和当前获准目录；在原生派发前返回判定。 [SDK API](../../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

可选草案操作 `set-typed-plugin-parameter` 以 `plugin-parameter` 为目标，使用修订版 1 提案封装。输入包含 `projectId`、`instanceId`、`projectRevision`、`catalogRevision`、`parameterId`、`before` 和 `after`。数值输入还必须提供公开的确切 `unit`；布尔型和选择型输入省略 `unit`。现有的 `set-plugin-parameter` 保留原有载荷。

参考实现依次检查封装与输入、目标 ID、当前读写授权以及两个修订号。目录中未列出或不可访问的 ID 返回 `denied`。随后根据声明的取值域校验两个值，将 `before` 与当前值比较；值相同则返回 `unchanged`。`checked` 表示输入通过这些检查。应用仍须获得确认，适配器也须在提交前比较当前原生状态再写入。

CLAP 信号开关测试将已知的原生值 0 和 1 显式映射为 JSON 布尔值。仅有两个取值并不能说明其语义。测试比较编辑和恢复后的音频，并在新实例中重新打开已保存的开关。 [布尔值重放](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

对于枚举参数，适配器把每个公开选项 ID 映射到对应原生值。ID 应独立于显示标签及排序。CLAP 参考测试使用三个不同增益，并在接受提案前检查原生标签和数值。 [选择项重放](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

<a id="routing-edits-to-multiple-instances"></a>
### 将编辑提案路由到多个实例

参考会话只列出客户端可见的实例。客户端用不透明实例 ID 路由带类型提案，主机核对请求中的实例是否一致。两种原生格式共享同一个项目修订号。编辑或撤销会推进该修订号，使两个设备的旧提案失效。撤销使用主机记录的编辑，并重新检查当前读写授权。参考实现支持本地客户端的即时数值编辑。 [双实例示例](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

本地客户端句柄限制发现范围与参数访问权限。回执查询限于原客户端和目标实例。客户端只能对自己的最近一次可撤销编辑请求撤销，且仍须具备当前授权。关闭句柄会移除其回执及访问权限。其他客户端继续使用同一项目和修订号，受信任的主机仍可管理自己的撤销历史。

受信任的主机将多设备客户端绑定到 Project Sync 订阅时，会一并选择获准视图和设备授权。替换、结束或关闭订阅会撤销旧句柄。新句柄使用独立的回执范围；无关的订阅及其授权继续有效。

在进程内同步参考实现中，新应用或撤销通过串行控制路径发布已提交的修订。回执重放和被拒的编辑均不改变发布状态。若捕获视图失败，返回已应用但待发布的结果。主机会先重试发布视图，再允许后续确认编辑提交。

Windows 共享检查点参考实现每次应用只准备一个设备状态，保留另一设备状态，并发布已保存的视图。最近一次撤销精确恢复前一个归档。重新打开时恢复两个设备，并在保留持久保存基线的同时开启新的同步修订。 [共享 OSTFP 检查点](../../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

链中有相同产品时，已保存路由首先解析通道和设备 ID，再检查格式和产品 ID。产品字段用于确认可恢复性，具体已保存设备由通道与设备 ID 标识。 [恢复相同产品](../../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

共享保存参考实现通过串行控制路径重新加载外部提交的下一个检查点。它验证所有设备绑定、恢复运行状态，并在发布前重新检查检查点。恢复失败时回滚运行状态并保留旧视图；若无法确认回滚，则关闭订阅并要求重新打开。 [多设备重新加载示例](../../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

恢复设备状态期间若另一个写入者完成保存，该保存会取代打开的主机所准备的检查点。主机回滚暂存的运行值，不发送已被取代归档的通知。若错过多个存储修订，应以新的 Project Sync 标识重新打开最新检查点。

若回滚失败，已关闭的参考会话会拒绝目录读取、提案回执查询和新编辑。这适用于该会话的全部客户端，包括受信任的本地路径。下一个有效会话将打开当前持久化检查点。

<a id="cross-format-immediate-edit-profile"></a>
## 跨格式即时编辑配置

此可选开发配置使用目录修订版 1 和现有的类型化提案，适用于能通过原生适配器查询和控制已加载乐器或效果器的宿主。适配器将原生标识、值、标志和回读结果映射到公共约定。插件可以公开常规的原生控件。加载插件和提供公共编辑是两项独立能力。

提供此配置的宿主必须先声明类型化操作，再接受编辑。宿主仅列出对此连接可见的实例，省略无读取权限的当前值。预览必须保持原生状态和项目修订号不变。执行已确认的应用前，宿主必须重新检查授权、目标、修订号和当前值。宿主必须在公开的值域中验证原生结果并记录提交后才能报告成功。若适配器无法在该值域内精确表示请求值，宿主必须拒绝此编辑。

同一会话中的两个设备都必须能看到已提交的项目修订号。连接使用同一请求 ID 和内容重试时，必须取回原始回执且不得再次写入。使用同一 ID 但改变内容的请求必须被拒绝。撤销必须检查当前修订号和授权，恢复已记录的值，并保持另一设备不变。宿主管理编辑和撤销历史。自动化、重启后的持久化和采样级精确的音频行为需要单独验证。

符合性测试使用两个可见设备，并为每个设备重放发现、预览、应用、回执恢复、拒绝过期或目标不符的提案以及撤销。记录宿主构建版本、平台、各原生格式和所测试的控件。协议重放验证客户端可见的行为。要验证原生行为，还需回读或测量输出，并确认另一设备未被改变。参考测试涵盖 Windows 上的 VST3、CLAP 和 macOS 上的 AUv3。独立 DAW 运行仍待验证。 [重现公共测试](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="block-scoped-automation-proposal-reference"></a>
## 块范围自动化提案

可选草案操作 `automate-typed-plugin-parameter` 使用修订版 1 和目标 `plugin-parameter`。输入沿用即时编辑的项目、实例、修订号、参数 ID、`before` 和数值 `unit`。它以不透明的 `blockId` 和包含 `{frameOffset, value}` 记录的非空 `points` 数组代替 `after`。

主机将块 ID 绑定到特定渲染块及其时钟、帧数和范围。Tool 提供从该块开头起算的整数采样偏移。第 0 帧即第一个采样帧。偏移必须严格递增，且小于主机指定的帧数。值从对应偏移生效，持续至下一点或块结束。参考实现检查明确授予的 `read` 和 `automate`。`write` 和 `modulate` 授权各自独立。

主机像即时编辑一样检查目标、项目修订号、目录修订号和当前值。块不可用或不匹配返回 `stale-block`；点格式不正确、偏移无效或重复时返回 `invalid-point`；不支持的值或单位返回 `invalid-value`。通过检查的提案仍须确认。交给处理器时，主机必须重新检查有效授权、块标识和当前状态；参考实现中每个块 ID 最多接受一次该操作。草案涵盖单个回放或渲染块。DAW 的持久自动化道与调制有各自的要求。 [共用参考测试](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

Windows 参考实现通过 CLAP 事件列表和 VST3 测试参数队列渲染同一增益方案。两种测试模块均按给定偏移进行阶跃变化。主机会为具备所需行为的适配器与插件组合公布此操作。仅凭原生队列格式无法确定处理器的插值行为。

保存自动化道参考实现使用带原生参数 ID 的 Production 设备目标。它读取以 Source Tick 保存的归一化阶跃点，并借助 Score 的速度映射确定采样位置。各适配器将保存的归一化值转换为目录单位。示例取最近的整数帧，正中时取偶数，并拒绝帧位置冲突。当前增益取自明确的初始值和严格早于该块的点。半开渲染区间内的点转换为块相对偏移。左端点仍然是在偏移 0 处发生的变化。块内无变化时，主机省略提案。 [保存自动化道重放](../../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

对于相邻渲染块，将计划的起始值与同一处理器实际保持的增益比对。仅在检查后，偏移 0 的事件才改变第一个样本。原生事件列表为空时，可使用保持值继续渲染。

位置不连续时，主机必须显式准备。在保存增益参考实现中，主机求出严格早于目标位置的保持值，用已知测试模块的原生参数准备状态并捕获它。新回放实例在处理前恢复该状态。来自其他原生格式或起始增益错误的状态，必须在渲染跳转后的块前拒绝。准备好的状态只适用于该测试模块和目标位置。单个保持参数值不能确定有状态处理器所需的历史。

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

使用 Project Sync 的主机从已提交检查点生成有范围限制的点视图。通知仅包含订阅 ID 和修订号。Tool 先使缓存快照失效，再读取获准视图。发布撤销后的检查点会在刷新视图中恢复原值。失败的编辑不发送修订通知。若并发编辑成功提交，只有其检查点发出更新。

参考测试通过一个显示 CLAP 的编辑器和独立的 VST3 观察实例比较两个 SDK。编辑器可保留 CLAP 选择，同时在后台视图刷新 VST3 值。查看范围缩小为曲名后，旧订阅的迟到响应与通知会被拒绝。 [参考重放](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

在插入的参考范围视图中，目标 Tick 为空时使用 `normalizedValue: null`。即使自动化道仍保持前一个 Tick 的值，该字段也只反映当前位置是否有保存点。插入试验在保存后发布新点，撤销后发布 `null`，同一 Tick 冲突时发布成功提交的点。只有检查点的已提交修订才触发新的快照读取。 [插入同步重放](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

删除使用同一保存点占用视图。删除提交后，该行包含 `null`，撤销会恢复点值。删除被拒时，视图保留最后一次已提交的修订，包括并发中成功提交的值。 [删除同步重放](../../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)

在 Windows 上，VST3 Project Sync ABI 探针使用两个实际 Tool 实例为每个 SDK 重放两条七阶段记录。一条涵盖保存、范围缩小和撤销；另一条涵盖并发保存、更新后的编辑和撤销。探针逐字节比较视图，确认陈旧或重复通知不会触发额外快照读取，并分别检查视图的读取范围与主机对持久编辑的授权。
