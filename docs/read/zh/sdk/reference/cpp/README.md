<a id="c--preview-api"></a>
# C++ API（预览）

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/cpp/README.md)



[所有 SDK 编程语言](../../../../../../sdk/reference/README.zh.md)

在预览中公布的声明和会员。每个功能的响应范围可以通过原始SDK的手册查看。

[C++ · 预览手册](../../cpp/README.md)

[OSTF 全景图](../../../../../OVERVIEW.zh.md) · [按规范领域查找](#by-area)

<a id="読み取り専用のスナップショットを作る--capture-original-bytes"></a>
## 捕获原始比特

~~~cpp
#include <ostf/byte_sequence.hpp>
#include <cassert>

int main() {
    const auto original = ostf::ByteSequence::capture({60, 64, 67}, 3);
    const auto notes = original.copyRange(1, 2, 2);
    assert((notes == ostf::ByteSequence::Bytes{64, 67}));
}
~~~

`sdk/cpp/include` 请将其添加到内置通道中。每个函数的标题可以通过宣言链接查看。[ByteSequence](bytes.md#bytesequence)

<a id="目的から探す--by-task"></a>
## 按用途查找

| 目标 | 首先调用的 API |
|---|---|
| 显示所选乐段的演奏时长。 | [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) |
| 在 C++ 宿主中建立时间线或和弦谱的初始视图。 | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) |

<a id="分野別の全項目--all-entries-by-topic"></a>
### 按主题列出所有条目

- [发现工具并提出编辑建议](tools.md) (18)
- [打开工程并解析资源](archive.md) (71)
- [保留原始字节并查看诊断](bytes.md) (9)

<a id="by-area"></a>
## 按领域

您可以在 API 处理的文件和相互操作合同中查找。各个主题,如转换等,各个主题都将被列入。

### Core

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#core)

- [identifyOstfScoreVersion](archive.md#identifyostfscoreversion)
- [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview)
- [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource)
- [OstfChordVoicing](archive.md#ostfchordvoicing)
- [OstfClipOverview](archive.md#ostfclipoverview)
- [OstfDirectionOverview](archive.md#ostfdirectionoverview)
- [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale)
- [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1)
- [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes)
- [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds)
- [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes)
- [OstfHarmonySpan](archive.md#ostfharmonyspan)
- [OstfHarmonyTarget](archive.md#ostfharmonytarget)
- [OstfImprovisationOverview](archive.md#ostfimprovisationoverview)
- [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview)
- [OstfKeyOverview](archive.md#ostfkeyoverview)
- [OstfMeterOverview](archive.md#ostfmeteroverview)
- [OstfNoteOverview](archive.md#ostfnoteoverview)
- [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview)
- [OstfPhrasingOverview](archive.md#ostfphrasingoverview)
- [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview)
- [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore)
- [OstfSampleFrameFraction](archive.md#ostfsampleframefraction)
- [OstfScoreOverview](archive.md#ostfscoreoverview)
- [OstfSectionOverview](archive.md#ostfsectionoverview)
- [OstfSongScaleOverview](archive.md#ostfsongscaleoverview)
- [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview)
- [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass)
- [OstfTempoOverview](archive.md#ostftempooverview)
- [OstfTimelineOverview](archive.md#ostftimelineoverview)
- [OstfTrackOverview](archive.md#ostftrackoverview)
- [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview)
- [OstfVisitOverview](archive.md#ostfvisitoverview)
- [OstfVisitPartOverview](archive.md#ostfvisitpartoverview)
- [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview)
- [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview)
- [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore)
- [SuppliedCoreResource](archive.md#suppliedcoreresource)
- [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins)

### OSTFP

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#project)

- [classifyOstfpVersions](archive.md#classifyostfpversions)
- [DecodeOstfpManifest](archive.md#decodeostfpmanifest)
- [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson)
- [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions)
- [InflateOstfpMember](archive.md#inflateostfpmember)
- [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib)
- [inspectOstfpPrefix](archive.md#inspectostfpprefix)
- [inspectOstfpReadOnly](archive.md#inspectostfpreadonly)
- [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip)
- [inspectOstfpZip](archive.md#inspectostfpzip)
- [inspectOstfpZip](archive.md#inspectostfpzip-1)
- [inspectOstfpZip32](archive.md#inspectostfpzip32)
- [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions)
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection)
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration)
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection)
- [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection)
- [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits)
- [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore)
- [OstfpResourceBinding](archive.md#ostfpresourcebinding)
- [OstfpStoredMember](archive.md#ostfpstoredmember)
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection)
- [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey)
- [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey)
- [OstfpVersionFamily](archive.md#ostfpversionfamily)
- [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore)
- [readOstfpBoundResource](archive.md#readostfpboundresource)
- [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource)
- [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset)
- [ReadOstfpRange](archive.md#readostfprange)
- [readOstfpReadOnly](archive.md#readostfpreadonly)
- [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins)
- [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers)

<a id="distributed-session"></a>
### 分布式会议

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#session)

- [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute)
- [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute)

<a id="ostf-tools"></a>
### OSTF 工具

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#tools)

- [discovery_iid](tools.md#discovery_iid)
- [DiscoveryStage](tools.md#discoverystage)
- [INoteSplitProposal](tools.md#inotesplitproposal)
- [IProjectSyncSource](bytes.md#iprojectsyncsource)
- [IProjectSyncTool](bytes.md#iprojectsynctool)
- [IProjectSyncView](bytes.md#iprojectsyncview)
- [IScaleProposal](tools.md#iscaleproposal)
- [IToolDiscovery](tools.md#itooldiscovery)
- [IToolProposal](tools.md#itoolproposal)
- [IVelocityProposal](tools.md#ivelocityproposal)
- [max_description_bytes](tools.md#max_description_bytes)
- [note_split_proposal_iid](tools.md#note_split_proposal_iid)
- [project_sync_source_iid](bytes.md#project_sync_source_iid)
- [project_sync_tool_iid](bytes.md#project_sync_tool_iid)
- [project_sync_view_iid](bytes.md#project_sync_view_iid)
- [readNoteSplitProposal](tools.md#readnotesplitproposal)
- [readScaleProposal](tools.md#readscaleproposal)
- [readToolDescription](tools.md#readtooldescription)
- [readToolProposal](tools.md#readtoolproposal)
- [readVelocityProposal](tools.md#readvelocityproposal)
- [scale_proposal_iid](tools.md#scale_proposal_iid)
- [tool_proposal_iid](tools.md#tool_proposal_iid)
- [velocity_proposal_iid](tools.md#velocity_proposal_iid)
- [writeToolDescription](tools.md#writetooldescription)

<a id="sdk-utilities"></a>
### SDK 通用功能

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#sdk)

- [ArtifactIdentity](bytes.md#artifactidentity)
- [ByteError](bytes.md#byteerror)
- [ByteSequence](bytes.md#bytesequence)


<a id="公開名一覧--az"></a>
## 公开名称索引

- [ArtifactIdentity](bytes.md#artifactidentity) — 识别从其他应用收到的确切字节。
- [ByteError](bytes.md#byteerror) — 按读取失败原因分别处理错误。
- [ByteSequence](bytes.md#bytesequence) — 检查或编辑文档时保留原始字节。
- [classifyOstfpVersions](archive.md#classifyostfpversions) — 为声明的乐谱和工程包版本选择读取方式。
- [DecodeOstfpManifest](archive.md#decodeostfpmanifest) — 从 ZIP 的 Manifest 找到乐谱与素材。
- [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) — 从 ZIP 的 Manifest 找到乐谱与素材。
- [discovery_iid](tools.md#discovery_iid) — 通过公共接口 ID 发现支持 OSTF 的工具。
- [DiscoveryStage](tools.md#discoverystage) — 通过公共接口 ID 发现支持 OSTF 的工具。
- [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) — 先查看声明的版本，再选择读取器。
- [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) — 先查看声明的版本，再选择读取器。
- [InflateOstfpMember](archive.md#inflateostfpmember) — 为 ZIP 中使用 Deflate 压缩的素材或文档提供解压器。
- [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib) — 为 ZIP 中使用 Deflate 压缩的素材或文档提供解压器。
- [INoteSplitProposal](tools.md#inotesplitproposal) — 请 VST3 工具为选中音符提出拆分方案。
- [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) — 准备会话时选择演奏路径。
- [inspectOstfpPrefix](archive.md#inspectostfpprefix) — 在文件类型识别阶段检查 OSTFP 的起始布局。
- [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) — 在大小上限内从原生宿主的文件或流读取项目。
- [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) — 读取 ZIP 中的乐谱和素材，并核对文件头与数据。
- [inspectOstfpZip](archive.md#inspectostfpzip) — 读取 ZIP 中的乐谱和素材，并核对文件头与数据。
- [inspectOstfpZip](archive.md#inspectostfpzip-1) — 读取 ZIP 中的乐谱和素材，并核对文件头与数据。
- [inspectOstfpZip32](archive.md#inspectostfpzip32) — 读取 ZIP 中的乐谱和素材，并核对文件头与数据。
- [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) — 在 C++ 宿主中建立时间线或和弦谱的初始视图。
- [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource) — 按 ID 检查收到的文件是否匹配独立 Core 资源
- [IProjectSyncSource](bytes.md#iprojectsyncsource) — 我想从 VST 3 工具中获取最新的允许视图
- [IProjectSyncTool](bytes.md#iprojectsynctool) — 我想将订阅连接到 VST 3 工具,并通知修改。
- [IProjectSyncView](bytes.md#iprojectsyncview) — 我想把大同期视图分成几次阅读。
- [IScaleProposal](tools.md#iscaleproposal) — 请 VST3 工具为和弦进行提出合适的音阶。
- [IToolDiscovery](tools.md#itooldiscovery) — 通过公共接口 ID 发现支持 OSTF 的工具。
- [IToolProposal](tools.md#itoolproposal) — 使用同一约定向不同工具请求编辑提案。
- [IVelocityProposal](tools.md#ivelocityproposal) — 请 VST3 工具为选中音符提出力度修改。
- [max_description_bytes](tools.md#max_description_bytes) — 通过公共接口 ID 发现支持 OSTF 的工具。
- [note_split_proposal_iid](tools.md#note_split_proposal_iid) — 请 VST3 工具为选中音符提出拆分方案。
- [OstfChordVoicing](archive.md#ostfchordvoicing) — 在键盘上显示某个和弦实际指定的音符排列。
- [OstfClipOverview](archive.md#ostfclipoverview) — 在编曲界面放置片段并列出其中音符。
- [OstfDirectionOverview](archive.md#ostfdirectionoverview) — 按时间显示某轨道中的演奏指令。
- [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale) — 根据光标处的调性在键盘上标示提示音。
- [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) — 根据光标处的调性在键盘上标示提示音。
- [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) — 将乐谱区间换算为缓冲区长度。
- [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) — 显示所选乐段的演奏时长。
- [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes) — 将乐谱区间换算为缓冲区长度。
- [OstfHarmonySpan](archive.md#ostfharmonyspan) — 按谱面时长绘制和弦或音阶。
- [OstfHarmonyTarget](archive.md#ostfharmonytarget) — 确定音阶适用于哪个和弦或轨道。
- [OstfImprovisationOverview](archive.md#ostfimprovisationoverview) — 为即兴乐句选择可用音高。
- [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview) — 在时间线显示歌曲中途的转调。
- [OstfKeyOverview](archive.md#ostfkeyoverview) — 查看歌曲的调性是否已确定。
- [OstfMeterOverview](archive.md#ostfmeteroverview) — 随拍号变化绘制拍和小节参考线。
- [OstfNoteOverview](archive.md#ostfnoteoverview) — 分别在钢琴卷帘与打击乐轨上绘制音符。
- [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions) — 先查看声明的版本，再选择读取器。
- [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview) — 查看有反复和跳转的歌曲中各小节的演奏顺序。
- [OstfPhrasingOverview](archive.md#ostfphrasingoverview) — 生成旋律候选前读取乐句组织要求。
- [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview) — 创建乐句时将其保持在该声部指定音域内。
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection) — 从 ZIP 的 Manifest 找到乐谱与素材。
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) — 查找 ZIP 中某个文件的位置和大小。
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection) — 在文件类型识别阶段检查 OSTFP 的起始布局。
- [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute) — 准备会话时选择演奏路径。
- [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection) — 在大小上限内从原生宿主的文件或流读取项目。
- [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits) — 限制打开大型项目时的内存用量。
- [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) — 将内嵌乐谱交给只读查看器。
- [OstfpResourceBinding](archive.md#ostfpresourcebinding) — 根据文档资源 ID 找到包内素材。
- [OstfpStoredMember](archive.md#ostfpstoredmember) — 查找 ZIP 中某个文件的位置和大小。
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) — 读取 ZIP 中的乐谱和素材，并核对文件头与数据。
- [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey) — 识别因 Unicode 表示差异而看起来相同的成员路径冲突。
- [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey) — 识别因 Unicode 表示差异而看起来相同的成员路径冲突。
- [OstfpVersionFamily](archive.md#ostfpversionfamily) — 为声明的乐谱和工程包版本选择读取方式。
- [OstfSampleFrameFraction](archive.md#ostfsampleframefraction) — 将乐谱区间换算为缓冲区长度。
- [OstfScoreOverview](archive.md#ostfscoreoverview) — 在 C++ 宿主中建立时间线或和弦谱的初始视图。
- [OstfSectionOverview](archive.md#ostfsectionoverview) — 在时间线上显示前奏、副歌等区段。
- [OstfSongScaleOverview](archive.md#ostfsongscaleoverview) — 查看为整首歌指定的音阶。
- [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview) — 区分歌词、声部等专用轨道和普通音符轨道。
- [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass) — 在和弦谱上区分键盘上音高相同的异名同音。
- [OstfTempoOverview](archive.md#ostftempooverview) — 在速度轨上放置速度切换点。
- [OstfTimelineOverview](archive.md#ostftimelineoverview) — 构建歌曲的时间线视图。
- [OstfTrackOverview](archive.md#ostftrackoverview) — 从轨道列表中查找某个声部所属的片段。
- [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview) — 将作者自定义的演奏指令交给理解其格式的扩展。
- [OstfVisitOverview](archive.md#ostfvisitoverview) — 同一小节经过两次时，识别当前是哪一次。
- [OstfVisitPartOverview](archive.md#ostfvisitpartoverview) — 检查仅在第二遍反复时更改演奏指令的声部。
- [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview) — 在跳转前后将播放光标对应回原谱位置。
- [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview) — 改变唱法时确定哪些声部允许修改歌词或旋律。
- [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) — 将内嵌乐谱交给只读查看器。
- [project_sync_source_iid](bytes.md#project_sync_source_iid) — 我想看到订阅的界面。
- [project_sync_tool_iid](bytes.md#project_sync_tool_iid) — 我想在VST3的实例中找到同步响应。
- [project_sync_view_iid](bytes.md#project_sync_view_iid) — 我想看到修正的视图界面。
- [readNoteSplitProposal](tools.md#readnotesplitproposal) — 请 VST3 工具为选中音符提出拆分方案。
- [readOstfpBoundResource](archive.md#readostfpboundresource) — 从文档内的本地资源 ID 找到实际素材字节。
- [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource) — 从文档内的本地资源 ID 找到实际素材字节。
- [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset) — 通过 Manifest 中的素材 ID 提取包内音频等素材。
- [ReadOstfpRange](archive.md#readostfprange) — 在大小上限内从原生宿主的文件或流读取项目。
- [readOstfpReadOnly](archive.md#readostfpreadonly) — 在大小上限内从原生宿主的文件或流读取项目。
- [readScaleProposal](tools.md#readscaleproposal) — 请 VST3 工具为和弦进行提出合适的音阶。
- [readToolDescription](tools.md#readtooldescription) — 通过公共接口 ID 发现支持 OSTF 的工具。
- [readToolProposal](tools.md#readtoolproposal) — 使用同一约定向不同工具请求编辑提案。
- [readVelocityProposal](tools.md#readvelocityproposal) — 请 VST3 工具为选中音符提出力度修改。
- [scale_proposal_iid](tools.md#scale_proposal_iid) — 请 VST3 工具为和弦进行提出合适的音阶。
- [SuppliedCoreResource](archive.md#suppliedcoreresource) — 按 ID 检查收到的文件是否匹配独立 Core 资源
- [tool_proposal_iid](tools.md#tool_proposal_iid) — 使用同一约定向不同工具请求编辑提案。
- [velocity_proposal_iid](tools.md#velocity_proposal_iid) — 请 VST3 工具为选中音符提出力度修改。
- [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) — 检查附属文档是否仍绑定着旧版乐谱。
- [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers) — 提取或复用前核对 Manifest 声明与实际文件。
- [writeToolDescription](tools.md#writetooldescription) — 通过公共接口 ID 发现支持 OSTF 的工具。
