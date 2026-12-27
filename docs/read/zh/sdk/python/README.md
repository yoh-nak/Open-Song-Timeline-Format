<a id="open-song-timeline-format-sdk-for-python"></a>
# Python 版 OSTF SDK

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/python/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/python/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/python/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../sdk/python/README.md)



[读取已保存的 MIDI 控制点](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [音素时序](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[读取所选唱段的音符和歌词](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#lyric-window)

[描述的语言参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/sdk/reference/python/README.md)

Python SDK 编辑 **1.1.29** 打包为供 GitHub Releases 使用的 wheel。它读取 Core 乐谱和 OSTFP 包，保留原始字节，并提供限定范围的编辑、验证和转换。运行时使用 Python 标准库。 [SDK 发布列表](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases) · [规格和SDK范围](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11)

要在性能顺序中显示重复的行,请 `read_core_visit_note_window`是的每个结果都保持其源笔记和门在那个通道上听到。 [工作例子](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11/examples/sdk/visit-note-window) 一条路线现在可以明确地在一个通道上休息。 [路径例子](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#visit-parts)

<a id="install-and-inspect-the-local-wheel"></a>
## 安装和检查本地轮子

使用 Python 3.11 或更高版本的项目虚拟环境。安装下载的轮子。

```sh
python -m pip install --no-index ./ostf_sdk_development-1.1.29-py3-none-any.whl
```

测试从 develop 构建的包时，请在安装命令中使用实际文件名。使用下方示例查询已安装的 SDK 版本和能力。上方下载链接指向已发布的版本。

下面的例子列出了由安装的连接所宣布的报价。

```python
import json
from ostf_sdk import SDK_VERSION, describe_capabilities

profile = json.loads(describe_capabilities())
print(SDK_VERSION, [offer["id"] for offer in profile["offers"]])
```

与可选 `pdf` 额外, 运行 `ostf-convert export-pdf melody.ostf melody.pdf` ▁要打印一个 [单曲三重旋律](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/score-pdf/README.md#en). 稳定文件的开发概况。

Try `ostf-convert import-musicxml score.musicxml new.ostf` 创建独立的核心分数。 密码 [稳定发展的出口合同](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/musicxml-playback/export.md#en) 覆盖 `ostf-convert export-musicxml melody.ostf melody.musicxml` 用于1至8个对齐的SDK部件。 CLI在写出新文件之前重新打开并比较候选人. 使用 `ostf-convert export-mxl melody.ostf melody.mxl` ▁一个压缩的分数。 同一导入命令在所记录的配置文件内接受MXL. [示例和限制](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/musicxml-playback/roundtrip.md)

用途 `ostf-validate --auto-core song.ostf` 要确认一个单独的分数。JSON 报告确定了执行的检查。SDK 还提供 `ostf-convert` 和 `ostf-lite`是的每个操作都有自己的支持输入、预算和诊断。 [API 参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

<a id="lite変換"></a>
### 稍微转换

```text
ostf-lite expand song.lite.json song.ostf --report expand-report.json
ostf-lite collapse song.ostf recovered.lite.json --report collapse-report.json
```

转换先和报告中指定新文件名。如果无法执行严格的缩写,则可以通过报告查看拒绝的项目。使用前提交的最高限度 `--max-input-bytes`、`--max-output-bytes`、`--max-events` 是的。

<a id="develop-from-source"></a>
## 从源头发展

在存储库的根运行 `python tools/bootstrap_baseline.py`然后, `python -m unittest discover -s sdk/python/tests`是的在虚拟环境中使用源链,运行 `python -m pip install -e sdk/python`是的构建背景是粘贴到设置工具77.0.3。

SDK是MIT许可的。看 `LICENSE` 和 `UNICODE-LICENSE` 包含的通知。

[SDK 0.2.0 笔记窗示例和钢琴滚动](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#note-window)

<a id="scale-additions"></a>
<a id="adding-scales--sdk-1x"></a>
## 添加天平 ^ SDK 1.x

使用软件包根读取相通度横跨选择区并添加一个计时尺度
而不改变现有的和弦或比例。

```text
read_draft_scale_context(source, max_byte_length, start_tick, end_tick) -> DraftScaleContext
encode_draft_scale_context(context) -> bytes
parse_draft_scale_additions(source, start_tick, end_tick) -> tuple[dict, ...]
stage_draft_scale_additions(source, start_tick, end_tick, expected_revision, current_revision, existing) -> tuple[dict, ...]
write_draft_core_scale_additions(source, expected_identity, max_byte_length, start_tick, end_tick, proposal) -> DraftCoreScaleOutput
write_ostfp_scale_additions(source, expected, limits, start_tick, end_tick, proposal, *, candidate=False) -> ByteSequence
```

以分数滴答通过半开放范围. 积分需要所有现有的规模投放.
向作家提供原始的文物身份. ▁对本地模式使用候选模式
OSTFP. 现有名称草稿仍然有效. 作家现在拒绝 IDs 已经使用到其它处
▁在分数和曲面和弦的排列中. 分配新内容 ID 和清新的▁stale(摇篮)
重试前的选择。 ▁见 [订正1 实例和错误](../../examples/sdk/tools-editing/README.md#compare-score-edits).

<a id="selected-split"></a>
<a id="splitting-selected-notes--sdk-1x"></a>
## 分割选中的音符 ^ SDK 1.x

使用软件包根将一个持续音符变成反复攻击. 留着第一个
ID 并提供新鲜的 ID ▁按求婚顺序排列的中风。

```text
parse_draft_note_splits(source, selected_notes) -> tuple[dict, ...]
stage_draft_note_splits(source, selected_notes, expected_revision, current_revision, reserved_ids, new_note_ids) -> tuple[dict, ...]
write_draft_core_note_splits(source, expected, max_byte_length, track_id, clip_id, selected_ids, proposal, new_note_ids) -> DraftCoreNoteSplitOutput
write_ostfp_note_splits(source, expected, limits, track_id, clip_id, selected_ids, proposal, new_note_ids, *, candidate=False) -> ByteSequence
```

解析器对照选定的半开分数间隔检查提案 。
记录修改和保留 IDs. 作家需要原始文物
确定身份,在遣返候选人之前验证整个提案。 使用候选人
本地模式 OSTFP. 过 ID 列表,从不串. 一次一样的中风
保留原音符字节。 现有名称和呼号不变.
See [修订版1,实例和错误](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison).

<a id="selected-velocity"></a>
<a id="selected-attack-velocity--sdk-1x"></a>
## 选定攻击速度 ^ SDK 1.x

使用包根来软化一个剪辑中所选的音符而无需改变发音,发时或放出速度.

```text
parse_draft_velocity_changes(source) -> tuple[DraftVelocityChange, ...]
write_draft_core_note_velocities(source, max_byte_length, *, track_id, clip_id, selected_note_ids, changes) -> DraftCoreVelocityOutput
write_ostfp_note_velocities(source, expected, limits, *, track_id, clip_id, selected_note_ids, changes, candidate=False, external_assets=None, reviewed_score=None) -> ByteSequence
```

修订 1 接受 JSON 阵列 : `{noteId, before, after}` 最高可达65,536个UTF-8字节.
仅对缺失的上个值无效使用. 选定的供应独有 IDs 和至少一个变化。
将 " 直接核心5.4.0和6.0.0注 " 改为 " 候选人 " 。 `output`. 仅限得分的 OSTFP
▁为本地版提供原始存档身份并使用候选模式。
承诺前检查新鲜度. 现有名称草案仍然有效。 ▁现在复制选中内容
▁在发送前失败, 且速度指示符不变 。
See [合同、诊断和实例](../../examples/sdk/tools-editing/README.md#compare-score-edits).

<a id="tools-negotiation"></a>
<a id="stable-tools-negotiation--sdk-1x"></a>
## SDK 1.x 稳定工具谈判

`negotiate_draft_tool(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str]) -> ToolAgreement | None`

同一职能可从下列来源获得: `ostf_sdk` 和 `ostf_sdk.tools`. SDK 1.x Python合同涵盖进口、关键词名称和选择语义。 现有来电者保留草案名称.

```python
from ostf_sdk.tools import negotiate_draft_tool

target = "track-range"
row = dict(operation="listen", target=target, requiredHostFeatures=[])
host = dict(revisions=[1, 2], operations=[row])
tool = dict(revisions=[2, 3], operations=[dict(row, requiredHostFeatures=["start", "stop", "track-output"])])
features = {"start", "stop", "track-output"}
assert negotiate_draft_tool(host, tool, target, features) == {"revision": 2, "operations": ["listen"]}
features.remove("stop")
assert negotiate_draft_tool(host, tool, target, features) is None
```

▁通过非空名解码声明. 使用最高共享正整数至2**53 - 1. 布尔语没有资格 。 ▁所有行都适用于每一份公布的修订版。 ▁主机行识别所支持的操作和目标对. ▁对于准确的目标,每个工具行都需要列出的每个特性. 替代行独立获得资格. ▁每个操作在第一个符合条件的工具顺序中出现一次. ▁没有共同的修订或符合条件的操作返回 `None`. ▁结果为有独立可变清单的新词典.

唯一可用的特性通行证 `{"stop"}` 或 `["stop"]`. 空字符串或字节现在返回 `None` 用于防止子字符串匹配。 不符合要求的清单不能批准一项行动。 使用一个空列表来获取任何要求 。 ▁在谈判前验证电汇声明。 ▁在主机或选择更改后重新检查 。 发现,建议运输,授权,执行和Undo分别有合同.

<a id="immediate-parameter-changes"></a>
## 立即参数变化

`check_draft_tool_parameter_proposal(catalog, request)`

使用新打入的目录来检查拟议增益变化 。 SDK检查目标,修改,读取和写出赠款,当前值和域. 主办方拥有确认和本土发送. 现有的SDK签名不变.

▁对于应用和撤消,同步引用适配器必须返回精确的观测值 `applied`. 缺少、打错或不同的值生成 `reopen-required`. 写作可能已经发生 。 重试前重新打开并检查设备 。 参考主机不发出成功收发或提前办理本案的改版. Python会话也关闭了工程同步并取消客户端的处理.

[查一下证明人](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="block-automation-validation"></a>
## 块自动化验证

`check_draft_tool_parameter_proposal(catalog, request, block)`

SDK 1.x对照授权的目录和主机发布的块检查一修订一阶或线性坡道提案. 框架抵消额必须严格在内部增加 `[0, frameCount)`. 公羊需要一个明确启用的数字参数. 持续时间为正整数至区块长度. 斜坡在下一个街区可能完成. 主办方追踪各项请求中未完成的事件。

A `checked` ▁结果允许进一步审查。 参考主机需要布尔赠款,单独确认并重新检查访问权限、块身份和交接回话后的目录。 过期或被替换的要约返回 `stale-block`. 已撤消的访问返回 `denied`. 无论是发送音频。 现有的SDK签名和决定不变.

[运行对齐的检查](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="saved-device-automation-points"></a>
## 保存的设备自动化点

`insert_ostfp_device_automation_point`, `replace_ostfp_device_automation_point`, `remove_ostfp_device_automation_point`

SDK 1.x支持在支持的OSTFP中每编辑一个数字设备步骤点,并配有一个制作会话伴奏. 以ID方式解决车道问题,并使用非负式安全整数"源头滴答". 只在空勾选时插入。 仅替换或去除已存在的点。 数值从0到1不等。 ▁删除最后一点被拒绝 。 ▁删除了第一个点后,下一个点之前的基线就未解决了.

编剧们还原候选字节. ▁他们拒绝一个僵硬的ZIP身份,在不变的替换上保留了原来的字节. 参考主机检查保存的修订版, 即使是在精确的 Undo 之后 。 ▁只有布尔 `true` (c) 证实一项储蓄或许可。 提供字符串或数字的主机必须经过明显的布尔值 。 SDK签名不变.

[运行配对示例](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="parameter-catalog-reads"></a>
## 参数目录读取

`parse_draft_tool_parameter_catalog(source: bytes) -> DraftToolParameterCatalog`

读取一个主机授权的参数目录修订 1(最多为65,536 UTF-8字节)以显示一个控制. 使用参数ID来选择 。 名称和选择标签可能重复。 仅用读取权限显示当前值 。 书写、自动化和调制是独立的赠款。

SDK验证结构和域. ▁在显示值前,▁请检查返回的实例和产品与发现和项目, 并对照当前请求进行修改 。 拒绝的管道答复(`null`)与有效的空参数列表不同。 ▁必须丢弃不匹配的回复 。 ▁在提议编辑前重读. SDK 1.x保留了现有的签名和诊断. 不需要移徙。

[运行配对示例](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

<a id="project-sync-notifications"></a>
## ▁项目同步通知

SDK 1.x保证在过程内进行连续投票. 给每个打开的工程一个独特的ID. 民意调查 `notice` ▁从上一个开始 **已接受** 修订,甚至对发送者。 重复一次错过的民意调查。 打开 `notify`,隐藏旧的快照并使用 `read` 和 `accept` 来刷新。 较新的通知提高了最低限度可接受的修订。 关闭连接客户端 。

承诺后公布完整的授权视图。 捕获过程中相互竞争的承诺或关闭 `SDK.STALE_ARTIFACT`. 一套改变范围的建议 `SDK.INVALID_ARGUMENT`. 既不公布被否决的意见,也不公布失败. 不需要签名迁移. 持久性和外部性 DAWs 是在这种担保之外。

[运行配对示例](../../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="midi-session-preview"></a>
## MIDI▁会话预览

使用开发的 Python 轮对一个选中的自旋轨道上的提案进行试镜, 并在通过前审查新选取 。. 直接导入可选模块. 发表 1.1.27 车轮在它之前. 现有订正案 1 工具 IDs 运输没有变化。

```python
from ostf_sdk.midi_session import EDIT, LISTEN, Selection, Session, Snapshot

def audition(host, tool):
    session = Session(host, tool)
    scope = host.selection()  # Selection("melody", 0, 960)
    if LISTEN in session.available(scope):
        session.apply(session.prepare(LISTEN, scope))
    return session  # Call session.stop() when the listener finishes.

def adopt(host, tool, approve):
    session = Session(host, tool)
    group = host.selection()  # Selection("melody", 0, 960, "melody-takes")
    plan = session.prepare(EDIT, group)
    if approve(session.validate(plan)):
        return session.apply(plan)  # Retain this Snapshot for session.undo(receipt).
```

| Python 调用 | 成果和责任 |
|---|---|
| `Snapshot(project, revision, score)` | 不可移动项目ID,非负式安全整数修订和原Core 6.0.0字节,最多为262,144字节. |
| `Selection(track, start, end, group=None)` | 半开源滴答范围. 关闭团队试镜. 编辑必须覆盖整个拥有的 Take Group 。 |
| `Session(host, tool).discover()` | 描述来自 `tool.describe() -> bytes`. 单凭发现不能授权执行. |
| `available(scope)` | 手术多发多发. 要求数 `tool.propose(wire) -> bytes`, `host.snapshot()`, `host.selection()`,明确 `host.supports(feature, scope) is True` 和可调用的路由方法。 |
| `prepare(op, scope)` | 与项目绑定的不可移动计划,修订,分数摘要,选择和工具回复. 保持这个不透明的地方。 |
| `validate(plan)` | Selection-relative 注释词典 LISTEN 或候选 核心字节 EDIT. ▁没有承诺。 |
| `apply(plan)` | ▁确认后修订. LISTEN 电话 `host.start(base, scope) -> token`然后, `host.output(token, track, notes)` ▁无。 EDIT电话 `host.commit(base, scope, score) -> Snapshot`. |
| `stop()`, `disconnect()` | 调用 `host.stop(token)` ▁每次正试镜一次。 断开连接退出工具 。 失败的停止会留下可用于重试的手柄 。 |
| `undo(receipt)` | 需要当前收件和撤消赠款,然后调用 `host.undo(receipt) -> Snapshot`. |

运行于序列化的主机控制线程 。 ▁主机必须在解剖学上比较选择和准确的基数,保存新分数并记录原字节为Undo. ▁它必须在自己的交易中拒绝僵化的“撤销”。 SDK不拥有持久性,音频设备或传输. 工具回复以65,536字节和1-128个整数加注为限。 ▁没有用于编辑的动态选择,剪接选择,扩展或生成数据. 处理 `ValueError` 计划陈旧或无效以及 `SdkError` ▁为SDK诊断。 ▁主机和工具错误被传播 。

[运行孤立的消费者](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tool-session/README.md#installed-midi-session)

<a id="score-workspace--python-cli-preview"></a>
## 分数工作空间 ^ Python CLI 预览

开发轮安装 `ostf-score-edit`. 已公布的1.1.27轮早于此命令. 使开发建设保持独立环境. ▁这个CLI可能会改变.

| Command | Effect |
|---|---|
| `ostf-score-edit init DB INPUT` | 将Core 6.0.0分或只得分的 OSTFP 复制到一个新的本地 SQLite 工作空间. 第一次还我 `base`. |
| `ostf-score-edit status DB` | 读取当前基础,修订版,SHA-256和UNDO可用. |
| `ostf-score-edit preview DB OP PROPOSAL --base BASE SELECTION` | 检查选定范围,并显示拟议值、候选人摘要和批准标志,而不作出承诺。 |
| `ostf-score-edit apply DB OP PROPOSAL --base BASE SELECTION --approve TOKEN` | 重算写入交易中的预览 。 将新的字节和一个 Undo 快照一起提交 。 |
| `ostf-score-edit undo DB --base BASE` | 恢复上一个字节, 消耗 Undo 快照并推进修改 。 |
| `ostf-score-edit export DB OUTPUT --base BASE` | 写出一个新文件 。 现有路径被拒绝。 |

`OP` 是 `edit-note-velocity` 或 `split-notes` 与 `--track ID --clip ID --note ID` (重复: `--note` 用于多个音符). 分期付款,供应一次 `--new-id ID` ▁按提案顺序按附加注数计算。 用于 `edit-scale`,使用时 `--ticks START END` 以独有的结束。 ▁通过相应的修订 1 UTF-8 JSON 提案数组作为文件,最多可达65,536字节. 输入和扩展包限为4 MiB. ▁只有直接支持的笔记和只记分的项目属于范围.

▁审查预览后再提供其符号 。 符号绑定工作空间,修订,输入,选择,提议字节和输出. ▁它不认证一个用户。 无法返回 `unchanged` ▁不替换 Undo 。 陈旧的基数或不同的核准编辑返回 `SDK.STALE_ARTIFACT`. 拒绝时读作 `status` 并审查一份新的提案。 命令释放JSON,成功时退出0,拒绝时退出1. 参数出错▁第 2 出错 。

数据库是工作副本。 ▁后来导入文件的编辑是独立的. CLI从不回信到那个文件▁或者控制一个DAW。 ▁每个成功的编辑都取代了单一的"Undo快照". 保留现有的参考主机用于外部工具的发现和运输.

[示例和核查](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tools-editing/README.md#compare-score-edits)

<a id="dawproject-note-exchange--develop-preview"></a>
## DAWproject 便条交换 ^ 开发预览

Run `ostf-convert export-dawproject score.ostf --preview` 或 `ostf-convert import-dawproject notes.dawproject --preview`. 审核损失情况,并使用退回的核准书进行新档案处理. [双向和限制](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/dawproject-cli.md#en).

<a id="vocal-files--develop-preview"></a>
## Vocal▁文件 \ 开发预览

与该 [▁可选锁定环境](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/vocal-cli.md#guide)走路 `ostf-convert convert-vocal source.svp target.ustx --preview` 信任文件上的文件. 保存前审查报告. 科雷尔, SVP, VSQX, VPR, USTX, VSQ 财务报告和已审计财务报表 UST 使用相同的命令。

<a id="piano-roll-tools-preview"></a>
### 钢琴卷工具预览

用途 `ostf-score-edit tool-describe` 发现四种可选操作, `tool-request` 将选定的分数视图发送到工具。 ▁用相同的描述和选择,使用 `preview` 和 `apply` 检查并保存 Note 位置, Note 闸门更改或保存 MIDI 数值. ▁此预览中的工具操作接受独立的 Core 6.0.0. ▁见 [线条形状、命令参数和重放](../../examples/sdk/tools-editing/README.md#piano-roll-tools).

<a id="managed-project-sync-preview"></a>
## 管理工程同步预览

仅限发展轮. ▁从 `ostf_sdk.project_sync`. 现有
`ostf_sdk.tools.ProjectSyncHost` 和 `ProjectSyncClient` 呼叫者不需要迁移。

```python
from ostf_sdk.project_sync import ProjectSession, ProjectView

def update(original, edited, note_id):
    def views(data):
        # This harmony-only edit retains the same note.
        return {"score": ProjectView(data, frozenset({note_id}))}

    host = ProjectSession("open-42", original, views)
    try:
        editor = host.subscribe("score")
        watcher = host.subscribe("score", (note_id,))
        reviewed = editor.snapshot
        host.commit(editor, reviewed, edited)
        assert watcher.selection == (note_id,)
        host.undo(editor, editor.snapshot)
        assert watcher.snapshot.view == original
    finally:
        host.close()
```

- `ProjectSession(instance_id: str, project: ByteSequence, project_views: Callable[[ByteSequence], Mapping[str, ProjectView]])` 拥有一个在序列化控制线上打开的工程. ▁每个开口都使用独有的ID. 纯回调返回每个授权范围为 `ProjectView(data: ByteSequence, visible_ids: frozenset[str] = frozenset())` ▁每处变化。 瞄准镜名称是固定的。 其例外情况在出版前就已公布。
- `subscribe(scope: str, selection: tuple[str, ...] = ()) -> Subscription` 保留明显的可见 IDs 顺序. 读取 `Subscription.snapshot: ProjectSyncSnapshot | None` 和 `selection: tuple[str, ...]` 更改后再次更改. 已丢弃 IDs 保持未选中状态。 `replace_grant(sub, scope) -> Subscription` 成功时退出原作. ▁如果替换无效, 原始保留活动 。 使用 `revoke(sub) -> None` 立即撤销进入权。 `close() -> None` 退休所有读者. 丢弃任何先前复制的退休数据.
- `commit(sub, base, project: ByteSequence) -> int`, `undo(sub, base) -> int` 和 `redo(sub, base) -> int` 需要打电话者审查准确的快照才能订阅。 ▁从1起,修改后增加修订。 等位字节保留历史和修订. ▁一一一一一复多及复多可出. 新的编辑取代了重做分支 。 `notice(sub, after_revision: int) -> dict[str, str | int] | None` 连接更新而不确认已交付 。
- `SDK.STALE_ARTIFACT` 需要重新审查或订阅。 `SDK.INVALID_ARGUMENT` 覆盖错误的视图、未知的范围、无效的选择和无法获取的历史。 保留 `host.project: ByteSequence`,在信任的主机上写入授权,验证和确认. ▁只将授权的视图发送到 Tools 。 ▁此内存帮助器不会保存,执行运输或执行进程隔离.

[安装的消费者](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tools-editing/README.md#managed-project-sync)

<a id="stored-project-sync-preview"></a>
## 存储的工程同步预览

用途 `ostf_sdk.project_sync.StoredProjectSession` ▁当两个主机窗口可以编辑时
相同的保存项目。 现有记忆 `ProjectSession` 用户不需要迁移。
▁在串行主机线上,打开一个呼叫者拥有的 `SqliteEfficientCheckpointStorage`
并保留每个项目的一个命名空间。 初始化新命名空间一次
`storage.replace(namespace, None, original, "create-id")` 检查状态
`saved`. 永远不要为另一个项目重新使用命名空间 。

```python
from ostf_sdk.project_sync import StoredProjectSession

def prepare_edit(storage, views, edited):
    session = StoredProjectSession("window-42", storage, "song", views)
    editor = session.subscribe("score")
    session.commit(editor, editor.snapshot, edited)
    # Keep the session open in the host until the conflict is resolved.
    return session, editor

# session, editor = prepare_edit(storage, views, edited)
# revision = session.save(editor, editor.snapshot, "save-42")
```

- `StoredProjectSession(instance_id, storage, namespace: str, project_views)` 读取已存在的字节。 使用相同的投影合同与 [ProjectSession](#managed-project-sync-preview). 鉴定文物,授权在主办单位作文. 订阅是一个新鲜度检查,而不是写入权限 。
- `save(sub, base: ProjectSyncSnapshot, operation_id: str) -> str` 返回新内容 `storage_revision`. ▁经审查的快照必须是最新的。 保存叶子工具通知和工程历史不变 。 `saved_revision: int` 跟踪已通过的 **第二届会议** 订正本。 ▁在写入前保留命名空间,预保存存储修订,精确字节身份和唯一操作ID.
- ▁在丢失的响应中, 重试未更改的状态, 使用相同的 ID 或呼叫 `storage.read_save_receipt(namespace, prior_revision, identity, operation_id)` 重新打开后。 收据可以证明那封信是承诺的。 分别取出头相. 遗失的收据并不授权无条件覆盖。 使用新的操作ID来进行新的保存 。 SQLite例外宣传.
- `reload(sub, base, reviewed: EfficientCheckpointRecord, *, discard_unsaved=False) -> int` 记录从 `storage.read(namespace)`. 必要时首先保留/导出本地字节 。 只有在两个被审查的版本都得到明确确认后,才能将旗帜设置为▁True. ▁通过会刷新当前视图并清除复出/重出。 同一检查站的清空重新装入是无。 其它作者可能在最后读取后进步. 下一次保存检查了通过的修订。
- `SDK.STALE_ARTIFACT` 需要重新审查缺失的检查站、僵硬的手柄、冲突或未经证实的抛弃物。 `SDK.IDEMPOTENCY_CONFLICT` 表示重复使用 ID 具有不同基础或内容. 空 IDs 产量 `SDK.INVALID_ARGUMENT`. 存储字节限制产量 `SDK.RESOURCE_LIMIT`. 关闭会话并分开存储 。

[▁可操作的冲突和恢复测试](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tools-editing/README.md#stored-project-sync)

<a id="conversion-worker-v1--branch-preview"></a>
## 转换工 v1 分机预览

Run `python -m ostf_sdk.conversion_worker` ▁在二进制管道上交换 DAWproject 笔记或导出所选声道。 安装的软件包包括 `conversion_example.cpp` 和 `python -m ostf_sdk.conversion_demo CLIENT`. [协议、先决条件和重播](../../examples/sdk/conversion-host/README.md#wire)。已发布的 1.1.28 软件包中没有此接口。
