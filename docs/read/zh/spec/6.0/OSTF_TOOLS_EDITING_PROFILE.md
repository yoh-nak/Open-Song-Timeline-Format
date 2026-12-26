<a id="ostf-tools-editing-interoperability"></a>
# OSTF 编辑互动性工具

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) [![简体中文](../../../../images/nav/lang-zh.svg)](OSTF_TOOLS_EDITING_PROFILE.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)



**发展规格。** 此定义了STF Tools 编辑个人资料,修订1号,为 DAW 和工具。延伸现有 [OSTF 工具草案](OSTF_TOOLS_DRAFT.ja.md)是的发布的 OSTF 6.0.0 核心和 OSTFP 文件使用相同的图表和识别器。

<a id="what-a-daw-promises"></a>
## 什么是Daw承诺

声称编辑个人资料的 DAW 必须执行下面的所有所需的托管操作,并允许匹配工具将其支持的操作应用于兼容项目。一个工具可以执行其中一个或多个操作,并且必须准确地说明它支持哪些。DAW 可以与共享 OSTF SDK 或独立实施合同。阅读和保存 OSTF 文件单独不会对编辑个人资料提出任何要求。

使用相同项目、选择、工具版本和有效工具设置的两个符合 DAW 必须为工具提供相同输入,并为相同有效提案进行相同的音乐变更。效应必须生存保存和重新开放。主持人拥有选择、授权、确认和 Undo。接口、原生轨道存储、产生的ID和序列化的差异在下面的等级规则中是允许的。

```mermaid
flowchart LR
  a["DAW A: Score + selection"] --> input["Same OSTF editing input"]
  b["DAW B: Score + selection"] --> input
  input --> tool["OSTF Tool"]
  tool --> proposal["Same edit proposal"]
  proposal --> ca["DAW A: validate and commit"]
  proposal --> cb["DAW B: validate and commit"]
  ca --> result["Equivalent saved musical edit"]
  cb --> result
```

在多个开放工具中进行同步视图,请使用 [Project Sync 开发规格](OSTF_TOOLS_PROJECT_SYNC.md).

<a id="required-operations"></a>
## 需要的操作

兩個主機都必須在 OSTFP Manifest 2.0.0 中支持 Core 6.0.0 獨立和 Core 6.0.0。最低项目子组是单独的分数或分数单一包,直接在一个选择的剪辑或选择的和谐范围中编写字符。参考包可能包含与不相关的轨道和笔记。主机还可以支持兼容的伴侣文件、活跃的 Takes 或 Comp 输出,当它能够解决并保留他们的依赖。未支持的输入必须让项目无效,并报告原因。

| Operation | Target | 主持输入和保存结果 |
|---|---|---|
| `edit-note-velocity` | `note-selection` | 通过所选择的笔记 ID 和其当前攻击速度。使用 JSON null 为缺席值。只适用所提议的攻击速度变化,保存所有其他笔记值。 |
| `split-notes` | `note-selection` | 通过所选择的笔记 ID 和其半开放的 Score Tick 序列。转换返回冲击到 Clip-relative Note 位置和时间。保留地板和允许状态。保持原始笔记 ID 在第一次打击,并为后来的打击保留独特的 ID。留下笔记,没有无关紧的冲击。 |
| `edit-scale` | `harmony-range` | Pass Score PPQ,半开放的写字范围,以及经典的Chord和Scale对象在其保存顺序中交叉范围。在写字范围内应用验证的非过度扩展的尺寸添加。不要取代或删除现有声明。 |

主机将其可见的选择地图到一个特定的文档、跟踪、剪辑和直接笔记 ID,或到一个和谐范围。如果有多个可能的来源,则需要无可争议的选择。使用 Source Score 标签和项目的 PPQ。不要使用播放时间、秒、硬件 MIDI 频道或 UI 序列号作为编辑地址。对于笔记输入,请保留所选笔记的顺序,因为它们在源点击中出现;选择点击命令不会改变请求。

<a id="shared-request-and-edit-transaction"></a>
## 共享请求和编辑交易

1. **谈判。** 更换现有操作描述器,并使用修订1常见提案包编辑个人资料操作。广告和匹配 1 对此个人资料的审查,即使双方也执行其他审查。需要主机功能 `edit-transaction`是的使用现有 `revision`, `operation`, `target` 和 `input` 领域和操作特定的输入和输出形式。合同是运输中立的;VST3草案将其地图为 *IToolProposal*。运输特征的发现和包装仍然分开。旧工具特定的界面仍然可以在常见的配置路线之外得到支持。
2. **提议。** 将请求与准确的项目审查和捕获的选择联系起来。使用相同的设置和音乐输入为大小探测器和负载阅读,在那里运输有两个通话。符合工具必须在相同有效的工具设置中返回相同的音乐提议,以获得相同的输入。它不应依赖于 DAW 品牌、选择点击订单或主机特定的状态。使用随机的工具必须在可重复设置内控制它。该工具将提议返回主机,该工具保留写作权。
3. **验证。** 检查运营和付费负载、所有权、选择、限制和原始值。使用现有操作规则,包括双重身份证和冲突检查。拒绝钢材修订、未知所需的功能、参考主机无法安全更新,并试图更改未选择的材料。永远不适用于未经批准的提议的有效补贴。一项拒绝的提议或没有改变的提议不会产生编辑或 Undo 步骤。
4. **承诺和拯救。** 在发表一个原子编辑之前,立即清理新鲜度。将相同的正常化变更保存到实际核心分数中。对于 OSTFP,更新 Manifest Score 身份和所有受影响的支持联系在同一承诺中,保留未触摸的会员比特。重启同一音乐结果,不要求新的提议。如果持久性失败,则将原始保存的项目保持不稳定。
5. **和。** One Undo 将接受的整个编辑,包括其受影响的联系,转向以前保存的状态。Redo 如果可用,恢复承诺编辑,没有新工具提议。取消、无效的提议和钢铁请求将数据和 Undo 历史留下无限。

<a id="using-the-sdk-from-a-daw"></a>
### 使用 SDK 从 DAW

使用 DAW 的选择来构建输入,然后使用 SDK 的常见请求编码器。将工具的答案传递给中核或OSTFP作家。DAW将结果的候选人反对被抓获的项目审查,并将其与 Undo 联系起来。相同的序列适用于具有不同的内部轨道模型的DAW。

| 用途 | 字体 / JavaScript | Python |
|---|---|---|
| 编码已谈判的请求 | `encodeDraftToolProposalRequest` | `encode_draft_tool_proposal_request` |
| 提出速度提案 | `writeDraftCoreNoteVelocities` / `writeOstfpNoteVelocities` | `write_draft_core_note_velocities` / `write_ostfp_note_velocities` |
| 提出分裂提案 | `writeDraftCoreNoteSplits` / `writeOstfpNoteSplits` | `write_draft_core_note_splits` / `write_ostfp_note_splits` |
| 提出规模提议 | `writeDraftCoreScaleAdditions` / `writeOstfpScaleAdditions` | `write_draft_core_scale_additions` / `write_ostfp_scale_additions` |

作者有其文档入口限制。看《 [SDK API 参考](../../sdk/API_REFERENCE.md).

如果 DAW 通过更换原生片段对象来编辑音符，宿主必须在同一编辑事务中保留所有依赖引用和现有乐谱标识。无法确认安全时，必须使用能保留依赖的路径，或在原生写入前拒绝提案。在事务边界重新核对目标及其依赖。原生片段 ID 与依赖清单属于宿主状态。

<a id="vst3-proposal-results-and-host-persistence"></a>
### VST3提案结果和主持人坚持

对于常见的 VST3 提议界面,仅在大小查询期间下降意味着没有提议。一个失败的界面查询,一个成功的大小查询后失败的副本,或不同的复制长度是运输故障。主持人必须在所有这些情况下让项目不变。它不得通过遗产操作界面撤回相同的编辑,因为常见的通话下降或失败。

使用共享项目存储的主机必须原子上比较并取代预期的修订。它可以首先编辑完整的文件。Undo 必须在恢复前项目之前对已进行的修订进行比较;它不应过写更新的编辑。一个失败的比较和替代,使当前的修订无效。

嵌入 OSTFP 适配器提供一项可选草案能力声明，适用于在同一个串行事务中比较预期原生修订号并写入音乐编辑和绑定归档的宿主。请为实际执行此比较的 DAW 路径声明该能力。要求此能力的预览会将此要求保留到 Apply。适配器在 Apply 时检查当前声明，并将预期修订号交给原生事务。修订号过期时会在任何变更之前拒绝整个编辑。以下示例包含本地能力名称、诊断和宿主观测证据。 [带修订检查的嵌入编辑示例](../../docs/SDK_ADOPTION.md#require-a-revision-check-inside-native-apply) 。

<a id="what-must-match-across-daws"></a>
## 什么要在 DAWs 上相匹配

将核心内容与起点后和重新打开后进行比较。相同稳定的现有 ID 必须识别相同的笔记,在编辑后具有相同的位置、长度、轨道、速度和启用状态。尺寸添加必须保持相同的ID、限制、音频和间隔。新分配的笔记 ID 可能在主机之间有所不同,如果有一个单一地图,保留了每个参考和原始 ID 在第一次冲击时。比较不相关的音乐数据,并验证未触摸的包成员的保存。ZIP 压缩、JSON 白空间和 UI 行为在这个比较之外。结果是同等的保存编辑;音频播放取决于乐器和播放环境。

 [速度固定](../../../../../sdk/fixtures/tool-velocity-core-cases.json) 顯示取代 60 與 70 並添加 50 到沒有以前的速度的筆記。和 [分裂固定](../../../../../sdk/fixtures/tool-note-split-cases.json) 将一个笔记分为两个间隔,并留下第二个选择的笔记不变。在两个主机中使用相同的输入、有效设置和工具构建。

<a id="conformance-and-rollout"></a>
## 兼容和滚动

在索赔个人资料之前,独立执行主机边界在两个DAW或测试主机,并运行相同的工具构建与每个操作,保存格式和所需的子组。检查承诺,重新开放, Undo, no-op,钢材审查,一个冲突的提议和选外编辑。确认没有不一致的操作如适用提供。记录主机、工具、使用时SDK、适用的版本和操作结果。练习必须验证实际改变的成绩数据,而不仅仅是发现或成功的插件呼叫。

 [二位主持人参考练习](../../examples/sdk/tools-editing/README.md) 执行请求准备,验证,承诺,重新打开和 Undo 单独反对 JavaScript 和 Python SDK。两者都执行同一测试工具,在共同审查1提案合同上进行测试。JSON 对象会员命令和白空间不会影响平等;序列命令仍然显著。运输水平下降是使用的,当一个规模工具没有添加,因为规模回复合同需要至少一个添加。

Windows 引用运行也通过共享提案 IID 加载了本地 VST3。JavaScript 主机使用本地文件,Python 主机使用修订检查的 SQLite 存储。兩者都檢查相同的保存音樂結果,並與 Undo 恢復原始字符串。检查的输入仅为得分。生产 DAW 集成和更广泛的项目依赖仍然需要独立的证据。遗产界面和发布项目比特保持。

<a id="independent-daw-integration-evidence"></a>
### DAW独立融入证据

对于一个独立的 DAW 要求,运行参考比较与 DAW 的实际项目模型的适配器,持续保存和重新打开操作,以及 Undo 插槽。适配器可以自动化这些操作。它不应取代这些步骤的参考主机。一个参考路由驱动器只检查测试界面。

保持项目和工具构建身份,请求和提议观察,保存和重新开放的结果,以及观察的 Undo 堆数。过去的烟雾比较适用于所进行的操作和项目子组。提交分开案例的错误和未选择的提议,以及任何额外依赖范围要求的DAW。看《 [外部主持程序](../../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter).

<a id="optional-piano-roll-and-midi-editing-preview"></a>
## ▁可选钢琴卷和 MIDI 编辑预览

 [钢琴卷接线合同](../../examples/sdk/tools-editing/README.md#piano-roll-tools) 定义当前版本1信封的4个可选操作。 ▁按行动和目标发现支持。 现有的编辑配置要求,Core schemas和OSTFPschemas保留了已发表的含义.
