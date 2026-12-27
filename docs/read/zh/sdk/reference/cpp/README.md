<a id="c--preview-api"></a>
# C++ API（预览）

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/cpp/README.md)



[所有 SDK 编程语言](../../../../../../sdk/reference/README.zh.md)

在预览中公布的声明和会员。每个功能的响应范围可以通过原始SDK的手册查看。

[C++ · 预览手册](../../cpp/README.md)

[正在唱 DSP / C++17](../../singing-dsp/README.md)

[OSTF 全景图](../../../../../OVERVIEW.zh.md) · [按规范领域查找](#by-area) · [A–Z](#公開名一覧--az)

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

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) | 显示所选乐段的演奏时长。 | 返回两个乐谱 tick 之间的秒数，并计入速度变化。在 480 PPQ 下，一拍 120 BPM 加一拍 60 BPM 共 1.5 秒。 |
| [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) | 在 C++ 宿主中建立时间线或和弦谱的初始视图。 | 只读查看曲名、PPQ、轨道、音符、速度、保存的和弦、音阶及演奏计划。 |

<a id="分野別の全項目--all-entries-by-topic"></a>
### 按主题列出所有条目

| 主题 | API |
|---|---|
| [发现工具并提出编辑建议](tools.md) | 18 |
| [打开工程并解析资源](archive.md) | 75 |
| [保留原始字节并查看诊断](bytes.md) | 9 |


<a id="by-area"></a>
## 按领域

您可以在 API 处理的文件和相互操作合同中查找。各个主题,如转换等,各个主题都将被列入。

### Core

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#core)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) | 先查看声明的版本，再选择读取器。 | 读取 Score 版本；对于包还读取 Manifest 版本。内容需另行检查。 |
| [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) | 在 C++ 宿主中建立时间线或和弦谱的初始视图。 | 只读查看曲名、PPQ、轨道、音符、速度、保存的和弦、音阶及演奏计划。 |
| [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [OstfChordVoicing](archive.md#ostfchordvoicing) | 在键盘上显示某个和弦实际指定的音符排列。 | 读取 MIDI 音高序列，以及各音符已指定的力度。 |
| [OstfClipOverview](archive.md#ostfclipoverview) | 在编曲界面放置片段并列出其中音符。 | 查看片段标识、起点、长度及所含音符。 |
| [OstfDirectionOverview](archive.md#ostfdirectionoverview) | 按时间显示某轨道中的演奏指令。 | 读取指令的位置、类型及有关音域、乐句或即兴的详细条件。 |
| [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale) | 根据光标处的调性在键盘上标示提示音。 | 取得唯一可解析调性的主音与音程列。未知或不受支持的调性返回空。 |
| [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) | 根据光标处的调性在键盘上标示提示音。 | 取得唯一可解析调性的主音与音程列。未知或不受支持的调性返回空。 |
| [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) | 显示所选乐段的演奏时长。 | 返回两个乐谱 tick 之间的秒数，并计入速度变化。在 480 PPQ 下，一拍 120 BPM 加一拍 60 BPM 共 1.5 秒。 |
| [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [OstfHarmonySpan](archive.md#ostfharmonyspan) | 按谱面时长绘制和弦或音阶。 | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) 返回的乐曲概览包含 `chords` 又是 `scales` 中的一个区间。按起始 tick 和长度绘制区间，再显示保存的标签、音高和目标。 |
| [OstfHarmonyTarget](archive.md#ostfharmonytarget) | 确定音阶适用于哪个和弦或轨道。 | [OstfHarmonySpan](archive.md#ostfharmonyspan) 是的 `targets` 中保存目标类型与 ID 的组合。例如类型为 chord 时，可将音阶关联到相同 ID 的和弦区间。 |
| [OstfImprovisationOverview](archive.md#ostfimprovisationoverview) | 为即兴乐句选择可用音高。 | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) 返回轨道的演奏指示，可据此判断即兴音符的来源以及须严格遵守还是建议使用。调用方利用音阶 ID 或明确的主音与音程选音并生成乐句。 |
| [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview) | 在时间线显示歌曲中途的转调。 | 查看各变更位置与从该处生效的调。 |
| [OstfKeyOverview](archive.md#ostfkeyoverview) | 查看歌曲的调性是否已确定。 | 区分显式声明的状态，使用已提供的主音和调式。 |
| [OstfMeterOverview](archive.md#ostfmeteroverview) | 随拍号变化绘制拍和小节参考线。 | 取得生效位置及拍号的分子和分母。 |
| [OstfNoteOverview](archive.md#ostfnoteoverview) | 分别在钢琴卷帘与打击乐轨上绘制音符。 | 读取音符位置、时长和发音目标，区分音高与打击乐声音槽。 |
| [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [OstfPhrasingOverview](archive.md#ostfphrasingoverview) | 生成旋律候选前读取乐句组织要求。 | 检查作者指定的长度、起音密度、轮廓、动机等条件。 |
| [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview) | 创建乐句时将其保持在该声部指定音域内。 | 读取指定的最低音、最高音和约束类型。 |
| [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) | 将内嵌乐谱交给只读查看器。 | 核对成员与 Score 头后取得原始乐谱字节和版本系列。 |
| [OstfSampleFrameFraction](archive.md#ostfsampleframefraction) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [OstfScoreOverview](archive.md#ostfscoreoverview) | 在 C++ 宿主中建立时间线或和弦谱的初始视图。 | 只读查看曲名、PPQ、轨道、音符、速度、保存的和弦、音阶及演奏计划。 |
| [OstfSectionOverview](archive.md#ostfsectionoverview) | 在时间线上显示前奏、副歌等区段。 | 按区段 ID、名称、起点和长度确定标签及范围。 |
| [OstfSongScaleOverview](archive.md#ostfsongscaleoverview) | 查看为整首歌指定的音阶。 | 读取 ID、主音、音程列，以及可选的显示名称。 |
| [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview) | 区分歌词、声部等专用轨道和普通音符轨道。 | 识别专用轨道类型以及它引用的文档、声部或轨道。 |
| [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass) | 在和弦谱上区分键盘上音高相同的异名同音。 | 保留音名和升降信息，从而按原写法区分 C♯ 与 D♭。 |
| [OstfTempoOverview](archive.md#ostftempooverview) | 在速度轨上放置速度切换点。 | 读取生效 tick 和从该处起的 BPM。 |
| [OstfTimelineOverview](archive.md#ostftimelineoverview) | 构建歌曲的时间线视图。 | 在同一 Score tick 轴上布置速度、拍号、区段与调性变化。 |
| [OstfTrackOverview](archive.md#ostftrackoverview) | 从轨道列表中查找某个声部所属的片段。 | 一并读取轨道 ID、名称及所属片段。 |
| [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview) | 将作者自定义的演奏指令交给理解其格式的扩展。 | 通过命名空间、名称及可选版本识别指令。 |
| [OstfVisitOverview](archive.md#ostfvisitoverview) | 同一小节经过两次时，识别当前是哪一次。 | 根据 Visit ID 判断演奏顺序中的当前通次。 |
| [OstfVisitPartOverview](archive.md#ostfvisitpartoverview) | 检查仅在第二遍反复时更改演奏指令的声部。 | 读取该 Visit 的目标轨道、演奏方式、已指定的角色及被替代的指令。 |
| [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview) | 在跳转前后将播放光标对应回原谱位置。 | 用区间在原谱和演奏上的起点及长度换算位置。 |
| [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview) | 改变唱法时确定哪些声部允许修改歌词或旋律。 | 读取声部 ID、歌词与旋律策略、候选乐句集合等已保存的允许条件。 |
| [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) | 将内嵌乐谱交给只读查看器。 | 核对成员与 Score 头后取得原始乐谱字节和版本系列。 |
| [SuppliedCoreResource](archive.md#suppliedcoreresource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) | 检查附属文档是否仍绑定着旧版乐谱。 | 核对受支持 Production、Expression、DSP、Prepared Session 文档中的 Score 引用。 |

### OSTFP

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#project)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [classifyOstfpVersions](archive.md#classifyostfpversions) | 为声明的乐谱和工程包版本选择读取方式。 | 判断版本组合是已知还是不受支持。 |
| [DecodeOstfpManifest](archive.md#decodeostfpmanifest) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) | 先查看声明的版本，再选择读取器。 | 读取 Score 版本；对于包还读取 Manifest 版本。内容需另行检查。 |
| [InflateOstfpMember](archive.md#inflateostfpmember) | 为 ZIP 中使用 Deflate 压缩的素材或文档提供解压器。 | 向读取器提供将成员压缩数据展开到指定大小缓冲区的处理函数。 |
| [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib) | 为 ZIP 中使用 Deflate 压缩的素材或文档提供解压器。 | 向读取器提供将成员压缩数据展开到指定大小缓冲区的处理函数。 |
| [inspectOstfpPrefix](archive.md#inspectostfpprefix) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) | 在大小上限内从原生宿主的文件或流读取项目。 | 将所提供范围读为快照。宿主流可通过回调实现范围读取。 |
| [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspectOstfpZip](archive.md#inspectostfpzip) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspectOstfpZip](archive.md#inspectostfpzip-1) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspectOstfpZip32](archive.md#inspectostfpzip32) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions) | 先查看声明的版本，再选择读取器。 | 读取 Score 版本；对于包还读取 Manifest 版本。内容需另行检查。 |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | 区分必需素材错误与可选素材缺失 | 获取原始归档标识、诊断及尚未解析的可选素材 ID。 |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | 定位外部素材核对失败 | 获取诊断代码、目标 ID、JSON Pointer 和原因。 |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | 查找 ZIP 中某个文件的位置和大小。 | 按路径识别成员，以便读取或与声明比对。 |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection) | 在大小上限内从原生宿主的文件或流读取项目。 | 将所提供范围读为快照。宿主流可通过回调实现范围读取。 |
| [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits) | 限制打开大型项目时的内存用量。 | 由调用方指定归档大小、成员数和解压量等可接受上限。 |
| [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) | 将内嵌乐谱交给只读查看器。 | 核对成员与 Score 头后取得原始乐谱字节和版本系列。 |
| [OstfpResourceBinding](archive.md#ostfpresourcebinding) | 根据文档资源 ID 找到包内素材。 | 按所属文档、资源类型和 ID 追踪绑定，识别未解析的资源。 |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | 查找 ZIP 中某个文件的位置和大小。 | 按路径识别成员，以便读取或与声明比对。 |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [OstfpSuppliedExternalAsset](archive.md#ostfpsuppliedexternalasset) | 提交宿主选定的外部素材供核对 | 将 Manifest 素材 ID 与已取得的不可变字节配对。 |
| [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey) | 识别因 Unicode 表示差异而看起来相同的成员路径冲突。 | 检查允许的路径表示并创建比较键。读取时使用原路径。 |
| [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey) | 识别因 Unicode 表示差异而看起来相同的成员路径冲突。 | 检查允许的路径表示并创建比较键。读取时使用原路径。 |
| [OstfpVersionFamily](archive.md#ostfpversionfamily) | 为声明的乐谱和工程包版本选择读取方式。 | 判断版本组合是已知还是不受支持。 |
| [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets) | 在播放工程前核对外部素材 | 将宿主提供的素材 ID、字节数和 SHA-256 与 Manifest 核对。 |
| [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) | 将内嵌乐谱交给只读查看器。 | 核对成员与 Score 头后取得原始乐谱字节和版本系列。 |
| [readOstfpBoundResource](archive.md#readostfpboundresource) | 从文档内的本地资源 ID 找到实际素材字节。 | 按文档路径、资源类型和 ID 追踪绑定。Declared 版还会检查原文档的资源声明。 |
| [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource) | 从文档内的本地资源 ID 找到实际素材字节。 | 按文档路径、资源类型和 ID 追踪绑定。Declared 版还会检查原文档的资源声明。 |
| [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset) | 通过 Manifest 中的素材 ID 提取包内音频等素材。 | 核对本地成员声明后取得指定素材的字节。 |
| [ReadOstfpRange](archive.md#readostfprange) | 在大小上限内从原生宿主的文件或流读取项目。 | 将所提供范围读为快照。宿主流可通过回调实现范围读取。 |
| [readOstfpReadOnly](archive.md#readostfpreadonly) | 在大小上限内从原生宿主的文件或流读取项目。 | 将所提供范围读为快照。宿主流可通过回调实现范围读取。 |
| [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) | 检查附属文档是否仍绑定着旧版乐谱。 | 核对受支持 Production、Expression、DSP、Prepared Session 文档中的 Score 引用。 |
| [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers) | 提取或复用前核对 Manifest 声明与实际文件。 | 根据成员与声明的核对结果读取乐谱或显式绑定的资源。 |

<a id="distributed-session"></a>
### 分布式会议

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#session)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) | 准备会话时选择演奏路径。 | 读取已保存的路径声明，为确定起始位置和路径提供依据。 |
| [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute) | 准备会话时选择演奏路径。 | 读取已保存的路径声明，为确定起始位置和路径提供依据。 |

<a id="ostf-tools"></a>
### OSTF 工具

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#tools)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [discovery_iid](tools.md#discovery_iid) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [DiscoveryStage](tools.md#discoverystage) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [INoteSplitProposal](tools.md#inotesplitproposal) | 请 VST3 工具为选中音符提出拆分方案。 | 发送音符拆分请求，宿主接收包含各次起音区间的提案。 |
| [IProjectSyncSource](bytes.md#iprojectsyncsource) | 我想从 VST 3 工具中获取最新的允许视图 | 获得指定修改以上的阅读专用视图。 |
| [IProjectSyncTool](bytes.md#iprojectsynctool) | 我想将订阅连接到 VST 3 工具,并通知修改。 | 可以连接或解除阅读源,并在确认后通知修改。 |
| [IProjectSyncView](bytes.md#iprojectsyncview) | 我想把大同期视图分成几次阅读。 | 从同一修正的视图中查看字段范围。 |
| [IScaleProposal](tools.md#iscaleproposal) | 请 VST3 工具为和弦进行提出合适的音阶。 | 获得针对宿主所提供和声区间的音阶提案。 |
| [IToolDiscovery](tools.md#itooldiscovery) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [IToolProposal](tools.md#itoolproposal) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [IVelocityProposal](tools.md#ivelocityproposal) | 请 VST3 工具为选中音符提出力度修改。 | 取得力度提案，由宿主在保存前检查。 |
| [max_description_bytes](tools.md#max_description_bytes) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [note_split_proposal_iid](tools.md#note_split_proposal_iid) | 请 VST3 工具为选中音符提出拆分方案。 | 发送音符拆分请求，宿主接收包含各次起音区间的提案。 |
| [project_sync_source_iid](bytes.md#project_sync_source_iid) | 我想看到订阅的界面。 | 获取阅读专用SnapShot获得的试用作用ID。 |
| [project_sync_tool_iid](bytes.md#project_sync_tool_iid) | 我想在VST3的实例中找到同步响应。 | 获取使用同期界面视图的试用作用ID。 |
| [project_sync_view_iid](bytes.md#project_sync_view_iid) | 我想看到修正的视图界面。 | 获取试用身份证,以阅读视图的长度和范围。 |
| [readNoteSplitProposal](tools.md#readnotesplitproposal) | 请 VST3 工具为选中音符提出拆分方案。 | 发送音符拆分请求，宿主接收包含各次起音区间的提案。 |
| [readScaleProposal](tools.md#readscaleproposal) | 请 VST3 工具为和弦进行提出合适的音阶。 | 获得针对宿主所提供和声区间的音阶提案。 |
| [readToolDescription](tools.md#readtooldescription) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [readToolProposal](tools.md#readtoolproposal) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [readVelocityProposal](tools.md#readvelocityproposal) | 请 VST3 工具为选中音符提出力度修改。 | 取得力度提案，由宿主在保存前检查。 |
| [scale_proposal_iid](tools.md#scale_proposal_iid) | 请 VST3 工具为和弦进行提出合适的音阶。 | 获得针对宿主所提供和声区间的音阶提案。 |
| [tool_proposal_iid](tools.md#tool_proposal_iid) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [velocity_proposal_iid](tools.md#velocity_proposal_iid) | 请 VST3 工具为选中音符提出力度修改。 | 取得力度提案，由宿主在保存前检查。 |
| [writeToolDescription](tools.md#writetooldescription) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |

<a id="sdk-utilities"></a>
### SDK 通用功能

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#sdk)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [ArtifactIdentity](bytes.md#artifactidentity) | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 |
| [ByteError](bytes.md#byteerror) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |
| [ByteSequence](bytes.md#bytesequence) | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 |

<a id="公開名一覧--az"></a>
## 公开名称索引

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [ArtifactIdentity](bytes.md#artifactidentity) | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 |
| [ByteError](bytes.md#byteerror) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |
| [ByteSequence](bytes.md#bytesequence) | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 |
| [classifyOstfpVersions](archive.md#classifyostfpversions) | 为声明的乐谱和工程包版本选择读取方式。 | 判断版本组合是已知还是不受支持。 |
| [DecodeOstfpManifest](archive.md#decodeostfpmanifest) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [discovery_iid](tools.md#discovery_iid) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [DiscoveryStage](tools.md#discoverystage) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) | 先查看声明的版本，再选择读取器。 | 读取 Score 版本；对于包还读取 Manifest 版本。内容需另行检查。 |
| [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) | 先查看声明的版本，再选择读取器。 | 读取 Score 版本；对于包还读取 Manifest 版本。内容需另行检查。 |
| [InflateOstfpMember](archive.md#inflateostfpmember) | 为 ZIP 中使用 Deflate 压缩的素材或文档提供解压器。 | 向读取器提供将成员压缩数据展开到指定大小缓冲区的处理函数。 |
| [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib) | 为 ZIP 中使用 Deflate 压缩的素材或文档提供解压器。 | 向读取器提供将成员压缩数据展开到指定大小缓冲区的处理函数。 |
| [INoteSplitProposal](tools.md#inotesplitproposal) | 请 VST3 工具为选中音符提出拆分方案。 | 发送音符拆分请求，宿主接收包含各次起音区间的提案。 |
| [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) | 准备会话时选择演奏路径。 | 读取已保存的路径声明，为确定起始位置和路径提供依据。 |
| [inspectOstfpPrefix](archive.md#inspectostfpprefix) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) | 在大小上限内从原生宿主的文件或流读取项目。 | 将所提供范围读为快照。宿主流可通过回调实现范围读取。 |
| [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspectOstfpZip](archive.md#inspectostfpzip) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspectOstfpZip](archive.md#inspectostfpzip-1) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspectOstfpZip32](archive.md#inspectostfpzip32) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) | 在 C++ 宿主中建立时间线或和弦谱的初始视图。 | 只读查看曲名、PPQ、轨道、音符、速度、保存的和弦、音阶及演奏计划。 |
| [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [IProjectSyncSource](bytes.md#iprojectsyncsource) | 我想从 VST 3 工具中获取最新的允许视图 | 获得指定修改以上的阅读专用视图。 |
| [IProjectSyncTool](bytes.md#iprojectsynctool) | 我想将订阅连接到 VST 3 工具,并通知修改。 | 可以连接或解除阅读源,并在确认后通知修改。 |
| [IProjectSyncView](bytes.md#iprojectsyncview) | 我想把大同期视图分成几次阅读。 | 从同一修正的视图中查看字段范围。 |
| [IScaleProposal](tools.md#iscaleproposal) | 请 VST3 工具为和弦进行提出合适的音阶。 | 获得针对宿主所提供和声区间的音阶提案。 |
| [IToolDiscovery](tools.md#itooldiscovery) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [IToolProposal](tools.md#itoolproposal) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [IVelocityProposal](tools.md#ivelocityproposal) | 请 VST3 工具为选中音符提出力度修改。 | 取得力度提案，由宿主在保存前检查。 |
| [max_description_bytes](tools.md#max_description_bytes) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [note_split_proposal_iid](tools.md#note_split_proposal_iid) | 请 VST3 工具为选中音符提出拆分方案。 | 发送音符拆分请求，宿主接收包含各次起音区间的提案。 |
| [OstfChordVoicing](archive.md#ostfchordvoicing) | 在键盘上显示某个和弦实际指定的音符排列。 | 读取 MIDI 音高序列，以及各音符已指定的力度。 |
| [OstfClipOverview](archive.md#ostfclipoverview) | 在编曲界面放置片段并列出其中音符。 | 查看片段标识、起点、长度及所含音符。 |
| [OstfDirectionOverview](archive.md#ostfdirectionoverview) | 按时间显示某轨道中的演奏指令。 | 读取指令的位置、类型及有关音域、乐句或即兴的详细条件。 |
| [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale) | 根据光标处的调性在键盘上标示提示音。 | 取得唯一可解析调性的主音与音程列。未知或不受支持的调性返回空。 |
| [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) | 根据光标处的调性在键盘上标示提示音。 | 取得唯一可解析调性的主音与音程列。未知或不受支持的调性返回空。 |
| [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) | 显示所选乐段的演奏时长。 | 返回两个乐谱 tick 之间的秒数，并计入速度变化。在 480 PPQ 下，一拍 120 BPM 加一拍 60 BPM 共 1.5 秒。 |
| [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [OstfHarmonySpan](archive.md#ostfharmonyspan) | 按谱面时长绘制和弦或音阶。 | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) 返回的乐曲概览包含 `chords` 又是 `scales` 中的一个区间。按起始 tick 和长度绘制区间，再显示保存的标签、音高和目标。 |
| [OstfHarmonyTarget](archive.md#ostfharmonytarget) | 确定音阶适用于哪个和弦或轨道。 | [OstfHarmonySpan](archive.md#ostfharmonyspan) 是的 `targets` 中保存目标类型与 ID 的组合。例如类型为 chord 时，可将音阶关联到相同 ID 的和弦区间。 |
| [OstfImprovisationOverview](archive.md#ostfimprovisationoverview) | 为即兴乐句选择可用音高。 | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) 返回轨道的演奏指示，可据此判断即兴音符的来源以及须严格遵守还是建议使用。调用方利用音阶 ID 或明确的主音与音程选音并生成乐句。 |
| [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview) | 在时间线显示歌曲中途的转调。 | 查看各变更位置与从该处生效的调。 |
| [OstfKeyOverview](archive.md#ostfkeyoverview) | 查看歌曲的调性是否已确定。 | 区分显式声明的状态，使用已提供的主音和调式。 |
| [OstfMeterOverview](archive.md#ostfmeteroverview) | 随拍号变化绘制拍和小节参考线。 | 取得生效位置及拍号的分子和分母。 |
| [OstfNoteOverview](archive.md#ostfnoteoverview) | 分别在钢琴卷帘与打击乐轨上绘制音符。 | 读取音符位置、时长和发音目标，区分音高与打击乐声音槽。 |
| [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions) | 先查看声明的版本，再选择读取器。 | 读取 Score 版本；对于包还读取 Manifest 版本。内容需另行检查。 |
| [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | 区分必需素材错误与可选素材缺失 | 获取原始归档标识、诊断及尚未解析的可选素材 ID。 |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | 定位外部素材核对失败 | 获取诊断代码、目标 ID、JSON Pointer 和原因。 |
| [OstfPhrasingOverview](archive.md#ostfphrasingoverview) | 生成旋律候选前读取乐句组织要求。 | 检查作者指定的长度、起音密度、轮廓、动机等条件。 |
| [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview) | 创建乐句时将其保持在该声部指定音域内。 | 读取指定的最低音、最高音和约束类型。 |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | 查找 ZIP 中某个文件的位置和大小。 | 按路径识别成员，以便读取或与声明比对。 |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute) | 准备会话时选择演奏路径。 | 读取已保存的路径声明，为确定起始位置和路径提供依据。 |
| [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection) | 在大小上限内从原生宿主的文件或流读取项目。 | 将所提供范围读为快照。宿主流可通过回调实现范围读取。 |
| [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits) | 限制打开大型项目时的内存用量。 | 由调用方指定归档大小、成员数和解压量等可接受上限。 |
| [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) | 将内嵌乐谱交给只读查看器。 | 核对成员与 Score 头后取得原始乐谱字节和版本系列。 |
| [OstfpResourceBinding](archive.md#ostfpresourcebinding) | 根据文档资源 ID 找到包内素材。 | 按所属文档、资源类型和 ID 追踪绑定，识别未解析的资源。 |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | 查找 ZIP 中某个文件的位置和大小。 | 按路径识别成员，以便读取或与声明比对。 |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [OstfpSuppliedExternalAsset](archive.md#ostfpsuppliedexternalasset) | 提交宿主选定的外部素材供核对 | 将 Manifest 素材 ID 与已取得的不可变字节配对。 |
| [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey) | 识别因 Unicode 表示差异而看起来相同的成员路径冲突。 | 检查允许的路径表示并创建比较键。读取时使用原路径。 |
| [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey) | 识别因 Unicode 表示差异而看起来相同的成员路径冲突。 | 检查允许的路径表示并创建比较键。读取时使用原路径。 |
| [OstfpVersionFamily](archive.md#ostfpversionfamily) | 为声明的乐谱和工程包版本选择读取方式。 | 判断版本组合是已知还是不受支持。 |
| [OstfSampleFrameFraction](archive.md#ostfsampleframefraction) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [OstfScoreOverview](archive.md#ostfscoreoverview) | 在 C++ 宿主中建立时间线或和弦谱的初始视图。 | 只读查看曲名、PPQ、轨道、音符、速度、保存的和弦、音阶及演奏计划。 |
| [OstfSectionOverview](archive.md#ostfsectionoverview) | 在时间线上显示前奏、副歌等区段。 | 按区段 ID、名称、起点和长度确定标签及范围。 |
| [OstfSongScaleOverview](archive.md#ostfsongscaleoverview) | 查看为整首歌指定的音阶。 | 读取 ID、主音、音程列，以及可选的显示名称。 |
| [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview) | 区分歌词、声部等专用轨道和普通音符轨道。 | 识别专用轨道类型以及它引用的文档、声部或轨道。 |
| [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass) | 在和弦谱上区分键盘上音高相同的异名同音。 | 保留音名和升降信息，从而按原写法区分 C♯ 与 D♭。 |
| [OstfTempoOverview](archive.md#ostftempooverview) | 在速度轨上放置速度切换点。 | 读取生效 tick 和从该处起的 BPM。 |
| [OstfTimelineOverview](archive.md#ostftimelineoverview) | 构建歌曲的时间线视图。 | 在同一 Score tick 轴上布置速度、拍号、区段与调性变化。 |
| [OstfTrackOverview](archive.md#ostftrackoverview) | 从轨道列表中查找某个声部所属的片段。 | 一并读取轨道 ID、名称及所属片段。 |
| [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview) | 将作者自定义的演奏指令交给理解其格式的扩展。 | 通过命名空间、名称及可选版本识别指令。 |
| [OstfVisitOverview](archive.md#ostfvisitoverview) | 同一小节经过两次时，识别当前是哪一次。 | 根据 Visit ID 判断演奏顺序中的当前通次。 |
| [OstfVisitPartOverview](archive.md#ostfvisitpartoverview) | 检查仅在第二遍反复时更改演奏指令的声部。 | 读取该 Visit 的目标轨道、演奏方式、已指定的角色及被替代的指令。 |
| [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview) | 在跳转前后将播放光标对应回原谱位置。 | 用区间在原谱和演奏上的起点及长度换算位置。 |
| [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview) | 改变唱法时确定哪些声部允许修改歌词或旋律。 | 读取声部 ID、歌词与旋律策略、候选乐句集合等已保存的允许条件。 |
| [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets) | 在播放工程前核对外部素材 | 将宿主提供的素材 ID、字节数和 SHA-256 与 Manifest 核对。 |
| [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) | 将内嵌乐谱交给只读查看器。 | 核对成员与 Score 头后取得原始乐谱字节和版本系列。 |
| [project_sync_source_iid](bytes.md#project_sync_source_iid) | 我想看到订阅的界面。 | 获取阅读专用SnapShot获得的试用作用ID。 |
| [project_sync_tool_iid](bytes.md#project_sync_tool_iid) | 我想在VST3的实例中找到同步响应。 | 获取使用同期界面视图的试用作用ID。 |
| [project_sync_view_iid](bytes.md#project_sync_view_iid) | 我想看到修正的视图界面。 | 获取试用身份证,以阅读视图的长度和范围。 |
| [readNoteSplitProposal](tools.md#readnotesplitproposal) | 请 VST3 工具为选中音符提出拆分方案。 | 发送音符拆分请求，宿主接收包含各次起音区间的提案。 |
| [readOstfpBoundResource](archive.md#readostfpboundresource) | 从文档内的本地资源 ID 找到实际素材字节。 | 按文档路径、资源类型和 ID 追踪绑定。Declared 版还会检查原文档的资源声明。 |
| [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource) | 从文档内的本地资源 ID 找到实际素材字节。 | 按文档路径、资源类型和 ID 追踪绑定。Declared 版还会检查原文档的资源声明。 |
| [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset) | 通过 Manifest 中的素材 ID 提取包内音频等素材。 | 核对本地成员声明后取得指定素材的字节。 |
| [ReadOstfpRange](archive.md#readostfprange) | 在大小上限内从原生宿主的文件或流读取项目。 | 将所提供范围读为快照。宿主流可通过回调实现范围读取。 |
| [readOstfpReadOnly](archive.md#readostfpreadonly) | 在大小上限内从原生宿主的文件或流读取项目。 | 将所提供范围读为快照。宿主流可通过回调实现范围读取。 |
| [readScaleProposal](tools.md#readscaleproposal) | 请 VST3 工具为和弦进行提出合适的音阶。 | 获得针对宿主所提供和声区间的音阶提案。 |
| [readToolDescription](tools.md#readtooldescription) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [readToolProposal](tools.md#readtoolproposal) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [readVelocityProposal](tools.md#readvelocityproposal) | 请 VST3 工具为选中音符提出力度修改。 | 取得力度提案，由宿主在保存前检查。 |
| [scale_proposal_iid](tools.md#scale_proposal_iid) | 请 VST3 工具为和弦进行提出合适的音阶。 | 获得针对宿主所提供和声区间的音阶提案。 |
| [SuppliedCoreResource](archive.md#suppliedcoreresource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [tool_proposal_iid](tools.md#tool_proposal_iid) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [velocity_proposal_iid](tools.md#velocity_proposal_iid) | 请 VST3 工具为选中音符提出力度修改。 | 取得力度提案，由宿主在保存前检查。 |
| [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) | 检查附属文档是否仍绑定着旧版乐谱。 | 核对受支持 Production、Expression、DSP、Prepared Session 文档中的 Score 引用。 |
| [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers) | 提取或复用前核对 Manifest 声明与实际文件。 | 根据成员与声明的核对结果读取乐谱或显式绑定的资源。 |
| [writeToolDescription](tools.md#writetooldescription) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
