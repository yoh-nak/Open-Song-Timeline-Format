<a id="inspect-draft-track-freeze-declarations"></a>
# 检查轨道冻结状态（草案）

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/track-freeze/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/track-freeze/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/track-freeze/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../examples/sdk/track-freeze/README.md)



DAW 打开项目时，可以显示保存为冻结状态的通道，并说明乐曲数据是否已变更或缺少渲染声明。本例使用草案格式的 Production JSON，从按已发布格式保存的混音器示例中读取当前乐曲数据的摘要。

```mermaid
flowchart LR
    Score["Active Score bytes"] --> Digest["SHA-256"]
    Production["Production JSON with trackFreezes"] --> Check["Inspect draft freeze declarations"]
    Digest --> Check
    Check --> State["Channel, render ID, end tick and issues"]
```

用 `npm --prefix sdk/typescript run build` 构建，然后运行 `node examples/sdk/track-freeze/inspect.mjs`。安装 Python SDK，或把 `sdk/python/src` 加入 `PYTHONPATH`，再从仓库根目录运行以下代码。

```python
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from ostf_sdk import inspect_draft_track_freezes

with ZipFile("examples/sdk/mixer-sends/two-sends.ostfp") as package:
    active_digest = sha256(package.read("score.ostf")).hexdigest()
production = Path("examples/sdk/track-freeze/production.draft.json").read_bytes()
inspection = inspect_draft_track_freezes(production, 65_536, active_digest)
print([(record.channel_id, record.end_tick, record.issues) for record in inspection.records])
# [('lead', 3840, ())]
```

本示例借用现有录音素材的元数据来检查冻结声明。播放前，宿主需要通过 Manifest 找到渲染文件，并核验音频及其时长。

| 问题 | 含义 |
|---|---|
| `stale-score` | 冻结摘要或 Production 绑定的乐曲数据摘要与给定的 SHA-256 不一致。 |
| `missing-channel` 或 `ambiguous-channel` | 无法将归属方解析为唯一的 Production 通道。 |
| `ineligible-channel` | 轨道类型不受支持，或声明的声道数不是正数。 |
| `missing-render-asset` 或 `ambiguous-render-asset` | 渲染 ID 无法解析为唯一的 Production 素材声明。 |
| `invalid-render-declaration` | 声明缺少 `audioSource` 用途、有效摘要，或为正的声道数、采样率或帧数。 |
| `channel-count-mismatch` | 混音器通道与渲染素材声明的声道数不同。 |

构建 TypeScript SDK 并准备好 Python SDK 后，运行 `python examples/sdk/track-freeze/check.py` 核对两套 SDK 的共用用例。[规范草案](../../../spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="check-an-embedded-render"></a>
## 核验包内渲染

```mermaid
flowchart LR
    Project["Draft OSTFP"] --> Binding["Manifest productionAsset binding"]
    Binding --> Wav["Embedded WAVE frame count"]
    Project --> Tempo["Saved tempo and exclusive endTick"]
    Tempo --> Frames["Exact duration × native rate, rounded up"]
    Wav --> Compare["Compare actual and expected frames"]
    Frames --> Compare
```

将 ZIP 传给 JavaScript 的 `inspectDraftOstfpTrackFreezes(archive, limits)` 或 Python 的 `inspect_draft_ostfp_track_freezes(archive, limits)`。结果包含 `productionPath` / `production_path`、原始 ZIP，以及各冻结记录的声明和渲染问题。运行 `python examples/sdk/track-freeze/check-bound.py` 可构建含实际 WAV 的草案 ZIP 并比较两套 SDK。在测试区间内，128 BPM、960 PPQ 下的 3,840 tick 在 12 kHz 时对应 22,500 帧；128.001 BPM 时的结果向上取整仍为 22,500 帧。

| 渲染问题 | 含义 |
|---|---|
| `unbound-render` | Production 中被检查的渲染 ID 没有显式的 Manifest 绑定。 |
| `unsupported-pcm` | 文件字节不符合受支持的整数 PCM WAVE 子集。 |
| `pcm-declaration-mismatch` | 实际声道数、采样率或帧数与 Production 声明不符。 |
| `timing-unavailable` | 在本检查的边界内，无法根据已保存的时间数据确定区间。 |
| `render-length-mismatch` | 实际帧数与按渲染采样率换算并向上取整后的帧数不同。 |

草案 API 仅在对应声明通过检查后报告渲染检查结果。ZIP 格式错误或成员哈希不匹配时，包检查即失败。常规包读取器继续采用已发布的结构。

<a id="stage-a-render-for-conditional-save"></a>
## 为条件式保存暂存渲染

```mermaid
flowchart LR
    Current["Current OSTFP bytes"] --> Verify["Check render input SHA-256, channel and duration"]
    Render["Host-rendered pre-mixer WAVE"] --> Verify
    Source["Bound original asset, frame window, fades and supported PCM metadata"] --> Verify
    Verify --> Candidate["One draft ZIP with WAV, Manifest binding and freeze record"]
    Candidate --> Host["Host saves conditionally against the original ZIP"]
```

在 JavaScript 中调用 `stageDraftTrackFreeze(source, limits, { channelId, renderAssetId, endTick, inputProjectSha256 }, render)`。Python 示例见下方。

```python
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from ostf_sdk import OstfpLimits, stage_draft_track_freeze

path = Path("examples/sdk/mixer-sends/two-sends.ostfp")
source = path.read_bytes()
with ZipFile(path) as package:
    test_render = package.read("assets/phrase.wav")
staged = stage_draft_track_freeze(
    source, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    test_render, channel_id="source", render_asset_id="source-freeze", end_tick=3840,
    input_project_sha256=sha256(source).hexdigest(),
)
print(staged.freeze.expected_frame_count)  # 22500
```

示例使用现有测试 WAV 演示如何生成保存候选。实际工作流应提供宿主在混音器前渲染的音频。ID 可使用 ASCII 字母、数字、下划线或连字符。首次冻结支持未存储演奏计划、录音备选组、侧链路由或 Audio Model 的线性项目。终点须覆盖所选通道的所有片段和音频区域。宿主核验渲染与实时播放依赖，执行条件式保存并登记撤销。

如果原始区域的 `sourceStartFrame` 与 `sourceFrameCount` 之和超过素材声明的 `frameCount`，或淡变超出区域长度，两种候选生成操作都会拒绝。22,500 帧的源素材可从第 0 帧取用 22,500 帧。从第 1 帧开始时最多只能取 22,499 帧。范围越界时，SDK 会在返回候选 ZIP 前拒绝。

若原始素材属于受支持的整数 PCM WAVE，两种操作还会将保存的帧数、采样率和声道数与绑定素材的实际字节核对。即使区域位于声明范围内，实际只有 22,500 帧的 WAV 声明为 22,501 帧也会被拒绝。宿主负责检查此子集之外的素材能否解码。

<a id="portable-dsp-dependencies"></a>
### Portable DSP 依赖项

```mermaid
flowchart LR
    Controls["Saved flags and step automation"] --> Slot["Device active during the checked interval"]
    Slot --> Graph["Mapped graph and channel slot"]
    Graph --> Input["Resolve required graph resources"]
    Input --> Change["Stage the freeze or unfreeze in Production"]
    Change --> Pin["Update the DSP document's Production SHA-256"]
    Pin --> Manifest["Update both document digests in Manifest"]
```

如果某设备在区间内任意 tick 处已启用且未旁通，SDK 就会检查它。保存的标志与布尔型 `deviceControl` 阶跃自动化会一并求值。tick 0 的控制点优先于保存的标志，同一 tick 的控制点同时生效。对目标通道上的活动 Portable DSP 设备，如果无法解析处理图、槽位映射无效或缺少图资源，就无法生成候选。所需系数文件必须有匹配的资源声明和 Manifest 绑定。活动原生设备若声明了状态素材，也需要对应绑定。

冻结检查 `[0, endTick)` 区间。解除冻结会检查整段实时播放时间轴；若未保存正时长，则检查所有已写入的控制点。在测试中，缺少系数的设备在 tick 3840 启用。仍可生成结束于 3840 的冻结候选；由于实时播放在该点后继续，解除冻结需要该系数。

Production 变更后，SDK 会更新 Portable DSP 文档中指向 Production 摘要的固定引用，以及 Manifest 中两个文档的摘要。处理图定义与系数字节保持不变。宿主执行实际渲染并核验设备运行。

运行 `python examples/sdk/track-freeze/check-stage.py` 可逐字节比较 JavaScript 和 Python 生成的候选包。测试用 MIDI 渲染采用合成 PCM。

<a id="replace-a-saved-freeze-render"></a>
## 替换已保存的冻结渲染

```mermaid
flowchart LR
    Current["Current frozen OSTFP and its SHA-256"] --> Stage["Stage a replacement for one channel"]
    Render["New pre-fader WAVE"] --> Stage
    Stage --> Next["Candidate selects the new WAVE"]
    Stage --> Keep["Retain the old WAVE, source and other freezes"]
    Next --> Save["Host compares current ZIP and saves once"]
```

通道已有冻结记录时，使用 `stageDraftTrackRerender(source, limits, request, render)` 或 `stage_draft_track_rerender(source, limits, render, *, channel_id, render_asset_id, end_tick, input_project_sha256)`。根据当前快照，通过原始音源及设备链，在与首次冻结相同的推子前抽头渲染。传入已冻结 ZIP 的 SHA-256 和新的渲染素材 ID。

```python
from ostf_sdk import stage_draft_track_rerender

current = staged.output.copy_bytes()
replacement = stage_draft_track_rerender(
    current, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    test_render, channel_id="source", render_asset_id="source-freeze-2", end_tick=3840,
    input_project_sha256=sha256(current).hexdigest(),
)
print(replacement.freeze.declaration.render_asset_id)  # source-freeze-2
```

此独立示例复用冻结示例的测试 PCM。宿主会提供新渲染的 WAVE。候选在数组原位置替换一条冻结记录，并添加到新 WAVE 的绑定。旧 WAVE 及其绑定、当前混音设置和其他冻结记录均保留。只要 ZIP 及成员哈希有效、原始实时输入可解析，即使先前的 WAVE 无法解码也可替换。将候选作为一次条件式保存和一个撤销步骤处理。

<a id="stage-an-unfreeze"></a>
## 生成解除冻结候选

```mermaid
flowchart LR
    Saved["Frozen OSTFP with current mixer settings"] --> Review["Check current ZIP digest and saved live inputs"]
    Review --> Candidate["Remove only the selected freeze record"]
    Candidate --> Host["Apply through the host's conditional Save"]
    Candidate --> Retained["Keep render WAV, bindings and other freezes"]
```

将当前已保存的包传给 `stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256)`。可按以下代码扩展上面的 Python 示例。

```python
from ostf_sdk import stage_draft_track_unfreeze

frozen = staged.output.copy_bytes()
restored = stage_draft_track_unfreeze(
    frozen, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    channel_id="source", expected_project_sha256=sha256(frozen).hexdigest(),
)
print(restored.removed.channel_id)  # source
```

检查使用当前审核过的 ZIP 摘要，因此可保留冻结后的混音调整。移除最后一条记录时，输出会移除整个可选 `trackFreezes` 字段，渲染仍保留 Manifest 绑定。若通道已经实时运行，函数原样返回输入且无已移除记录。应用候选前，宿主须确认其环境能够激活原始音源和设备链。

`check-stage.py` 还检查删除一条记录时其他记录保持不变、缺少原始音频时阻止解除，以及解除时仍可保留无法解码的旧渲染。

<a id="unfreeze-all-tracks-in-one-save"></a>
## 一次保存解除所有轨道的冻结

```mermaid
flowchart LR
    Input["Current frozen OSTFP"] --> Check["Check the original inputs of every frozen track"]
    Check --> Candidate["One candidate ZIP with all freeze records removed"]
    Check --> Failure["A required input is missing: keep the current ZIP"]
    Candidate --> Save["Host's conditional Save and one Undo step"]
```

用 `stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256)` 或等效的 Python API 一次恢复所有已保存的冻结轨道。候选会保留旧渲染 WAV 和当前混音设置。清空记录时移除 `trackFreezes` 字段。如果项目原本无记录，候选返回完全相同的 ZIP，已移除记录列表为空。

```python
from ostf_sdk import stage_draft_track_unfreeze_all

current = staged.output.copy_bytes()
all_live = stage_draft_track_unfreeze_all(
    current, OstfpLimits(max_archive_bytes=200_000, max_members=16, max_expanded_bytes=200_000),
    expected_project_sha256=sha256(current).hexdigest(),
)
print([row.channel_id for row in all_live.removed])  # ['source'] in the fixture
```

`check-stage.py` 在同一项目中冻结 MIDI 和音频轨道，验证两套 SDK 返回同一 ZIP，并保留旧 WAV 和随后的混音调整。只要有一轨缺少原始输入，就不会返回全轨候选。宿主检查实时播放可用性，并将成功的候选作为一次事务保存。

<a id="save-and-undo-in-a-reference-host"></a>
## 在参考宿主中验证保存与撤销

```mermaid
flowchart LR
    Edit["Confirm freeze or unfreeze"] --> Stage["Stage complete OSTFP"]
    Stage --> Save["Compare SQLite checkpoint revision and save"]
    Save --> Reopen["Reopen through another connection"]
    Reopen --> Select["Read either the original or the frozen pre-fader input"]
    Save --> Undo["Undo restores the preceding ZIP"]
```

构建 TypeScript 并准备好 Python SDK 后，运行 `python examples/sdk/track-freeze/check-host.py`。Node.js 与 Python 参考宿主各打开一个临时 SQLite 项目，通过 `ExternalOstfSession` 应用草案操作。每次保存后，另一连接读取已保存的 OSTFP 及其回执。测试在冻结中调整增益，再让第二个写入方先保存。解除失败不会生成回执，且保留先写入的项目。显式重新加载后，解除操作保留先保存的增益。一次撤销可精确还原冻结时的 ZIP。

参考音频路径使用 `two-sends.ostfp` 中的单一区域。测试渲染在同一帧有不同的 PCM 样本。读取器在混音器前选择一个输入，并报告各阶段的样本、所选素材及已保存的增益。两宿主核对这些观测和已保存 ZIP 的摘要。此测试使用已存储的音频样例，实际 DAW 播放与真实插件渲染需单独验证。

<a id="save-all-track-unfreeze-and-undo-it"></a>
### 保存全轨解除冻结并撤销

```mermaid
flowchart LR
    Both["MIDI and audio both frozen"] --> Stage["Stage all-track unfreeze as one revision"]
    Stage --> Conflict["Competing fader Save keeps both frozen"]
    Conflict --> Retry["Reload and apply to the current ZIP"]
    Retry --> Save["One Save: both tracks live"]
    Save --> Undo["One Undo: both tracks frozen again"]
    Undo --> Redo["One Redo: both tracks live again"]
```

参考宿主在音频通道已冻结时给 MIDI 通道加入测试 WAV。两项解除作为同一个项目修订发布。实际保存前，另一 SQLite 连接仍读到上次保存的两条冻结记录。推子调整抢先保存后，全轨保存失败且不生成回执。重新加载后，SDK 拒绝旧 ZIP 摘要，接受抢先保存项目的摘要。

保存成功使存储修订增加一次。已发布格式的读取器重新打开 OSTFP 时，两轨均恢复实时播放，并可解析两个保留的 WAV。撤销精确还原包含两条冻结记录的抢先保存 ZIP，重做精确还原全轨实时播放的 ZIP。JavaScript 与 Python 核对 16 个保存检查点，包括 4 个新的一键解除检查点。

<a id="save-a-replacement-and-undo-it"></a>
### 保存替换并撤销

```mermaid
flowchart LR
    Old["Saved freeze with its original WAV"] --> Stage["Stage a replacement using the current ZIP digest"]
    Stage --> Conflict["Competing fader Save wins"]
    Conflict --> Reload["Reload winner; refuse the old render digest"]
    Reload --> Save["Stage from the current ZIP and save once"]
    Save --> Reopen["Reopen and select the new WAV"]
    Reopen --> Undo["Undo restores the original WAV selection"]
    Undo --> Redo["Redo restores the replacement ZIP"]
```

参考测试在另一连接保存推子调整时生成替换候选。替换保存因比较失败而不生成回执。重新加载后，携带旧 ZIP 摘要的提案也会被拒绝。下一提案携带重新加载的摘要并发布一个修订。宿主执行条件式保存前，另一连接仍读取抢先保存的项目。

重新打开项目时在推子前选择新 WAV，同时保留抢先保存的推子设置及两个 WAV 的绑定。测试素材在同一帧使用符号相反的样本来区分两路输入。撤销与重做分别精确还原操作前和操作后的 ZIP。

<a id="edit-a-frozen-track"></a>
### 编辑冻结中的轨道

```mermaid
flowchart LR
    Frozen["Saved freeze"] --> Gain["Change the fader"]
    Gain --> Keep["Save with the same freeze WAV"]
    Frozen --> Device["Change pre-fader device automation"]
    Device --> Refuse["Refuse a device-only edit"]
    Device --> Confirm["Confirmed unfreeze and device edit"]
    Confirm --> Stage["Stage both changes in one OSTFP"]
    Stage --> Save["Publish one revision and save"]
    Stage --> Fail["Edit fails: keep the original freeze"]
    Save --> Undo["One Undo restores the frozen ZIP"]
```

参考宿主分别授权调整增益、编辑原设备的启用自动化，以及解除冻结并同时编辑设备。原轨处于冻结时，单独编辑设备会被拒绝。组合操作先生成解除候选，再应用设备编辑，并把一个完整候选交给 `ExternalOstfSession.apply`。若自动化编辑失败，解除候选停留在处理器内。两种拒绝均保留当前修订、已保存 ZIP 和通知状态。

测试随后通过组合操作成功更改自动化，并确认新修订先于条件式保存。实时路径会对样本应用测试极性反转效果，并保留已保存的推子值。一次撤销精确还原冻结 ZIP，重做恢复编辑后的实时 ZIP。JavaScript 与 Python 均运行两种设备编辑拒绝测试。示例中各宿主处理器负责落实所处理操作的编辑规则。

<a id="follow-a-midi-freeze-through-two-sends"></a>
## 比较 MIDI 冻结轨道的两路发送

```mermaid
flowchart LR
    Notes["Core notes"] --> Instrument["Test instrument"]
    Instrument --> Insert["Test insert"]
    Insert --> Pick{"One pre-fader input"}
    WAV["Bound freeze WAV"] --> Pick
    Pick --> Pre["Pre-fader send"]
    Pick --> Fader["Track fader"]
    Fader --> Post["Post-fader send"]
    Pre --> Bus["Parallel bus"]
    Post --> Bus
    Bus --> Master["Master"]
    Fader --> Master
```

用相同的 TypeScript 构建结果和 Python SDK 运行 `python examples/sdk/track-freeze/check-signal.py`。参考宿主通过确定性振荡器和单样本回声将音符转换为 PCM。冻结 MIDI 轨道后，解码绑定的 WAV，比较全部 360,000 个推子前样本。冻结路径停用两个处理器；解除后按保存顺序恢复，并保留降低后的推子值。

第 1 帧以 PCM 样本值衡量所选轨道的贡献。两路发送的增益固定，总线和主输出的增益均为 1。

| 阶段 | 推子前发送 | 推子后发送 | 主输出贡献 |
|---|---:|---:|---:|
| 实时播放 | 1920 | 1920 | 7680 |
| 已冻结 | 1920 | 1920 | 7680 |
| 已冻结，推子增益减半 | 1920 | 960 | 4800 |
| 已解除冻结，推子增益仍为一半 | 1920 | 960 | 4800 |

示例还检查 JavaScript SDK 报告相同的已保存发送抽头，包括禁用的音频发送；输出连接没有发送抽头。信号模型在 Python 参考宿主中运行。上方 SQLite 示例涵盖修订校验保存和撤销。

<a id="check-a-daw-capture"></a>
## 核验 DAW 采集结果

用 `check-daw-capture.py` 核验 DAW 或自动化适配器导出的文件。选择带一个活动乐器和一个插入效果的确定性 MIDI 轨道，或仅有一个原生区域且无设备的音频轨道。将轨道直接送至增益为 1 的主输出，并通过两路启用的发送接入同样通往主输出、增益为 1 的总线。每路发送的增益为一半（约 −6.0206 dB），分别位于推子前和推子后。声像居中，只采集所选轨道的贡献。

```mermaid
flowchart LR
    Live["live: save original"] --> Freeze["frozen: freeze, save, reopen"]
    Freeze --> Mix["mixed: halve fader and save"]
    Mix --> Stale["stale: reject unfreeze based on frozen ZIP"]
    Stale --> Unfreeze["unfrozen: reload, unfreeze and save"]
    Unfreeze --> Undo["undo: undo unfreeze and save"]
```

按图中的六个阶段分别采集 `<stage>.ostfp` 和四个 WAV。命名为 `<stage>-pre-fader.wav`、`<stage>-pre-send.wav`、`<stage>-post-send.wav` 和 `<stage>-master.wav`。采集源设备链或冻结选择之后的混音器输入、应用发送增益后各路信号及主输出贡献。所有文件使用相同的零帧起点和区间。关闭抖动、归一化、测试路径上的附加处理与无关音频。实时信号峰值取 128 至 16,000 PCM 单位，以避免静音和削波。

| 轨道 | 源乐曲数据区间 | 12 kHz 单声道 PCM16 采集大小 |
|---|---|---:|
| MIDI（默认） | `[0, 61440)` | 360,000 帧 |
| 音频（`--track-kind audio`） | 固定 128 BPM、960 PPQ 下的 `[0, 3840)` | 22,500 帧 |

MIDI 的速度与 PPQ 须匹配采集时长，例如 128 BPM、960 PPQ。音频使用未静音、增益为 1、边界落在整帧的区域，并绑定 12 kHz 单声道 PCM16 源。验证器通过 Manifest 解析 `sourceAssetId`，从 `sourceStartFrame` 读取 `sourceFrameCount` 个样本并放在 `startTick`，区域前后为静音。将重建信号与混音器输入及绑定的冻结 WAV 比较。例如，从 tick 640 开始、持续 2560 tick 的区域占用 `[3750, 18750)`，即使它从原 WAV 的第 1500 帧读取。

```mermaid
flowchart LR
    Region["Audio region · sourceAssetId"] --> Binding["Manifest binding"]
    Binding --> Slice["Original WAV · frames 1500–16499"]
    Slice --> Timeline["Pre-fader frames 3750–18749"]
    Silence["Silence before and after region"] --> Reference["22,500-frame reference"]
    Timeline --> Reference
    Reference --> Compare["Compare captured PCM"]
    FreezeWav["Bound freeze WAV"] --> Compare
    Captures["Live, frozen and unfrozen captures"] --> Compare
```

在 `stale` 阶段，先保存推子调整，再用 `frozen.ostfp` 的旧修订尝试提交解除，采集未变化的已保存项目。随后重新加载，用当前修订解除并撤销一次。`stale` 和 `undo` 包必须与此前的 `mixed` 包逐字节一致。

```sh
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_CAPTURES --channel melody --host-build "DAW and adapter build" --evidence verification.json
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_AUDIO_CAPTURES --channel source --track-kind audio --host-build "DAW and adapter build" --evidence audio-verification.json
```

验证器检查冻结修订、绑定的 WAV、乐曲数据及原始成员、预期的混音变更，并逐帧比较两路发送和主输出。独立舍入可产生最多两个 PCM16 单位的差异。所有检查通过后才记录文件 SHA-256。适配器负责从真实宿主操作采集文件。验证器检验文件一致性，单凭文件无法确定采集来源。自动测试使用合成文件。

再次验证时，请提供已保存的报告以及相同的通道和配置选项。验证器会重新检查音频和项目，并将每个文件与记录的 SHA-256 核对。如有适配器请求记录，也会进行核对。

```sh
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_AUDIO_CAPTURES --channel source --track-kind audio --verify-evidence audio-verification.json
```

要将采集结果关联到某一 DAW 构建，请在生成报告和复核时传入 `--host-evidence DAW_EXECUTABLE TRANSACTION_LOG` 。验证器记录并比较两个文件的 SHA-256。使用 `--source-commit COMMIT` 并提供完整的 Git SHA，可记录源码修订，并在复核时要求修订及验证器保持一致。DAW、事务日志与采集结果的对应关系由操作人员提供。

<a id="capture-device-edits-while-frozen"></a>
### 采集冻结期间的设备编辑

任一轨道配置都可加入 `--device-edit DEVICE_ID`。将无延迟极性反转效果作为最后一个插入。初始设备停用、旁通关闭，tick 0 放置一个设为 `false` 的布尔型 `deviceControl.enabled` 阶跃点。MIDI 链以启用的乐器开始，音频链只有极性反转。

```mermaid
flowchart LR
    Base["undo · saved frozen ZIP"] --> Denied["Device-only edit rejected"]
    Denied --> Failed["Unfreeze + invalid edit rejected"]
    Failed --> Edit["Unfreeze + enable insert saved"]
    Edit --> Undo["One Undo restores frozen ZIP"]
    Undo --> Redo["One Redo restores edited ZIP"]
```

从基础过程的 `undo` 检查点继续，每个附加阶段采集一个 OSTFP 和同样的四个 WAV。总计 11 个 OSTFP 和 44 个 WAV。

| 附加阶段 | 采集内容 |
|---|---|
| `edit-denied` | 尝试不解除冻结而启用插入，采集未变动的冻结项目。 |
| `compound-failed` | 确认包含无效自动化编辑的组合操作，例如用字符串替代布尔值。采集未变动的冻结项目。 |
| `compound-edit` | 在一次操作中解除冻结并将已有启用点设为 `true`。保存并采集实时项目及反相信号。 |
| `compound-undo` | 撤销一次并保存，采集恢复的冻结 ZIP 和原信号。 |
| `compound-redo` | 重做一次并保存，采集恢复的实时 ZIP 和反相信号。 |

在 `device-edits.json` 的 `stages` 数组中先记录 `undo`，再按顺序记录上方五项。每项记录 `stage`、`outcome`、`projectRevision`、`storageRevision` 与已保存 ZIP 的 `projectSha256`。`undo` 用 `baseline`，后两项用 `rejected`，最后三项用 `saved`。修订计数可从任意非负整数开始，拒绝时保持不变，每次成功操作和保存各推进一次。适配器从实际宿主操作记录结果。

```sh
python examples/sdk/track-freeze/check-daw-capture.py PATH_TO_CAPTURES --channel source --track-kind audio --device-edit polarity --host-build "DAW and adapter build" --evidence edit-verification.json
```

验证器确认组合编辑仅改动已有启用点并移除冻结记录，同时保留推子值和渲染素材，并逐帧比较两路发送及主输出的预期极性。扩展过程输出证据版本 2，包含修订记录的 SHA-256；基础六阶段仍输出版本 1。

<a id="run-a-daw-capture-adapter"></a>
### 运行 DAW 采集适配器

验证器可启动 DAW 适配器并在同次运行核验其输出。使用空采集目录或在已有父目录下指定新目录，在 DAW 中使用独立的测试项目。

```sh
python examples/sdk/track-freeze/check-daw-capture.py capture-audio --track-kind audio --channel source --device-edit polarity --host-adapter adapter.py --host-build "DAW and adapter build" --evidence audio-verification.json
```

```mermaid
flowchart LR
    Checker["Checker writes case.json"] --> Adapter["Adapter runs the DAW's operations"]
    Adapter --> Export["OSTFP checkpoints, WAVs and optional trace"]
    Export --> Verify["Checker verifies the captures"]
    Verify --> Evidence["Evidence with file hashes"]
```

验证器启动可执行文件，对 `.py` 适配器使用当前 Python 解释器。每个 `--adapter-arg` 单独传入，其后依次为生成的 `case.json` 和输出目录的绝对路径。适配器直接写入该目录，全部导出完成后成功退出；失败时返回非零。默认超时 900 秒，可用 `--adapter-timeout` 设置。

| 用例字段 | 适配器输入 |
|---|---|
| `mode`, `captureVersion` | `track-freeze` 及基础、设备编辑、重新渲染或全轨解除的采集版本 |
| `trackKind`, `channelId`, 可选 `deviceId` | 准备的测试素材、Production 通道及插入效果 |
| `sourceInterval`, `pcm` | 乐曲数据的 tick 区间、时钟和 PCM 采集设置 |
| `stages`, `stems` | 有序检查点及每个检查点的四个输出名 |
| `deviceEditTrace` | 扩展修订记录的文件名 |
| `rerenderTrace`, `rerenderWinnerGain` | 替换修订记录文件名与抢先保存的线性推子增益 |
| `allTrackUnfreeze` | MIDI 通道、独立的 MIDI 采集区间和分轨、修订记录名及抢先保存的音频推子增益 |

适配器在真实 DAW 实现所述操作，并导出观察到的每个检查点和信号。验证器保留导出文件，并在已验证证据中记录适配器及请求的哈希。适配器失败或采集验证失败都不会生成报告。离线模式可使用已采集目录。

<a id="capture-a-replacement-freeze-render"></a>
### 采集替换后的冻结渲染

在基础 MIDI 或音频配置中使用 `--rerender`，设备编辑配置单独运行。从选中原冻结 WAV、推子增益为一半的 `undo` 继续，根据该 ZIP 准备新渲染。尝试保存前先让另一个写入方把推子增益降至四分之一并保存。

```mermaid
flowchart LR
    Base["Original frozen ZIP · half gain"] --> Winner["Competing Save · quarter gain"]
    Winner --> Refuse["Old Save and old input digest rejected"]
    Refuse --> Replace["Save replacement based on winning ZIP"]
    Replace --> Undo["Undo restores winning ZIP"]
    Undo --> Redo["Redo restores replacement ZIP"]
```

全程保持音源确定性。推子在下游，两个渲染可使用相同的 PCM。验证器比较四路记录信号，并根据报告的所选素材 ID 区分两个绑定 WAV。

| 附加阶段 | 采集内容 |
|---|---|
| `rerender-winner` | 单独抢先保存的项目，保留原冻结且增益为四分之一。 |
| `rerender-save-conflict` | 首次替换保存被拒后，抢先保存的项目。 |
| `rerender-stale` | 重新加载并拒绝旧输入摘要后的同一项目。 |
| `rerender-saved` | 基于抢先保存的 ZIP 完成替换，有新渲染 ID，两个 WAV 均保留。 |
| `rerender-undo` | 撤销一次并保存后恢复的抢先保存 ZIP。 |
| `rerender-redo` | 重做一次并保存后的替换 ZIP。 |

每阶段写出一个 OSTFP 和四个标准 WAV。`rerender.json` 的 `stages` 从 `undo` 开始，按顺序加上六项。每项沿用设备编辑记录的修订和项目 SHA-256 字段，添加 `selectedRenderAssetId`。`undo` 用 `baseline`，两次拒绝用 `rejected`，其余用 `saved`。记录已保存的修订。抢先保存及各次成功保存均使两个计数各增一次，拒绝时不变。两次拒绝和 `rerender-saved` 包含 `inputProjectSha256`，前者取 `undo`，后者取 `rerender-winner` 的 ZIP 摘要。

```sh
python examples/sdk/track-freeze/check-daw-capture.py capture-rerender --track-kind audio --channel source --rerender --host-adapter adapter.py --host-build "DAW and adapter build" --evidence rerender-verification.json
```

核验 12 个 OSTFP、48 个 WAV 和替换记录后输出证据版本 3。现有配置继续输出版本 1 和 2。

<a id="capture-all-track-unfreeze"></a>
### 采集全轨解除冻结

将 `--all-track-unfreeze MIDI_CHANNEL_ID` 与 `--track-kind audio` 一起使用。基础音频流程使用另有一条确定性单声道 MIDI 轨的项目。从最终 `undo` 继续，此时音频已冻结、MIDI 实时播放。

```mermaid
flowchart LR
    Audio["Audio freeze saved"] --> Both["Add the MIDI freeze"]
    Both --> Conflict["Competing mixer Save keeps both freezes"]
    Conflict --> Live["Reload and save both tracks live"]
    Live --> Undo["Undo restores both freezes"]
    Undo --> Redo["Redo restores the all-live ZIP"]
```

| 附加阶段 | 采集内容 |
|---|---|
| `batch-frozen` | 冻结 `undo.ostfp` 的 MIDI 轨并保存两条记录，音频推子增益保持一半。 |
| `batch-winner` | 暂存全轨解除，再由另一写入方先保存四分之一音频推子增益，保留两条冻结记录。 |
| `batch-conflict` | 全轨解除保存被拒后采集抢先保存的 ZIP。 |
| `batch-stale` | 重新加载、重交旧 ZIP 摘要，并采集未变的抢先保存 ZIP。 |
| `batch-live` | 在抢先保存的 ZIP 上解除全轨冻结并保存，采集两条实时轨道，包里保留两个渲染。 |
| `batch-undo` | 撤销一次并保存恢复为两轨冻结的 ZIP。 |
| `batch-redo` | 重做一次并保存恢复为两轨实时播放的 ZIP。 |

每个附加阶段导出 OSTFP、隔离音频轨道的四个标准 WAV 和 MIDI 通道的 `<stage>-midi-pre-fader.wav`。MIDI 区间是 128 BPM、960 PPQ 下的 `[0, 61440)` 源 tick，对应 12 kHz 单声道 PCM16 的 360,000 帧；音频仍为 22,500 帧。保持 MIDI 乐器确定性，以比较实时及冻结路径。

`all-track-unfreeze.json` 的 `stages` 从 `undo` 开始，随后记录七个检查点。记录常规的结果、修订和项目 SHA-256，添加 `selectedRenderAssetIds` 将冻结通道映射到所选素材 ID。`undo` 仅含音频通道，两轨冻结时都包含，两轨实时播放时为空。`batch-conflict` 和 `batch-stale` 用 `rejected`，`undo` 用 `baseline`，其余用 `saved`。两次拒绝与 `batch-live` 均含 `expectedProjectSha256`，拒绝取 `batch-frozen` 摘要，成功取 `batch-winner` 摘要。

```sh
python examples/sdk/track-freeze/check-daw-capture.py capture-all --track-kind audio --channel source --all-track-unfreeze melody --host-adapter adapter.py --host-build "DAW and adapter build" --evidence all-track-verification.json
```

核验 13 个 OSTFP、59 个 WAV 和修订记录，再输出证据版本 4。用已发布格式的读取器打开全轨实时播放的 ZIP，检查保留的两个 WAV，并逐字节比较撤销和重做后保存的 ZIP。仍可使用其他采集配置。
