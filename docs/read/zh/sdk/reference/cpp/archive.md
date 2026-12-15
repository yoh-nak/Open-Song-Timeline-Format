<a id="c--preview--open-packages-and-resolve-resources"></a>
# C++（预览） · 打开工程并解析资源

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](archive.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/cpp/archive.md)



打开工程并解析资源

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [classifyOstfpVersions](#classifyostfpversions) | 为声明的乐谱和工程包版本选择读取方式。 | 判断版本组合是已知还是不受支持。 |
| [DecodeOstfpManifest](#decodeostfpmanifest) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [decodeOstfpManifestJson](#decodeostfpmanifestjson) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [identifyOstfpDeclaredVersions](#identifyostfpdeclaredversions) | 先查看声明的版本，再选择读取器。 | 读取 Score 版本；对于包还读取 Manifest 版本。内容需另行检查。 |
| [identifyOstfScoreVersion](#identifyostfscoreversion) | 先查看声明的版本，再选择读取器。 | 读取 Score 版本；对于包还读取 Manifest 版本。内容需另行检查。 |
| [InflateOstfpMember](#inflateostfpmember) | 为 ZIP 中使用 Deflate 压缩的素材或文档提供解压器。 | 向读取器提供将成员压缩数据展开到指定大小缓冲区的处理函数。 |
| [inflateOstfpWithZlib](#inflateostfpwithzlib) | 为 ZIP 中使用 Deflate 压缩的素材或文档提供解压器。 | 向读取器提供将成员压缩数据展开到指定大小缓冲区的处理函数。 |
| [inspectCandidatePreparedSessionRoute](#inspectcandidatepreparedsessionroute) | 准备会话时选择演奏路径。 | 读取已保存的路径声明，为确定起始位置和路径提供依据。 |
| [inspectOstfpPrefix](#inspectostfpprefix) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [inspectOstfpReadOnly](#inspectostfpreadonly) | 在大小上限内从原生宿主的文件或流读取项目。 | 将所提供范围读为快照。宿主流可通过回调实现范围读取。 |
| [inspectOstfpStoredZip](#inspectostfpstoredzip) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspectOstfpZip](#inspectostfpzip) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspectOstfpZip](#inspectostfpzip-1) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspectOstfpZip32](#inspectostfpzip32) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspectOstfScoreOverview](#inspectostfscoreoverview) | 在 C++ 宿主中建立时间线或和弦谱的初始视图。 | 只读查看曲名、PPQ、轨道、音符、速度、保存的和弦、音阶及演奏计划。 |
| [inspectSuppliedCoreResource](#inspectsuppliedcoreresource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [OstfChordVoicing](#ostfchordvoicing) | 在键盘上显示某个和弦实际指定的音符排列。 | 读取 MIDI 音高序列，以及各音符已指定的力度。 |
| [OstfClipOverview](#ostfclipoverview) | 在编曲界面放置片段并列出其中音符。 | 查看片段标识、起点、长度及所含音符。 |
| [OstfDirectionOverview](#ostfdirectionoverview) | 按时间显示某轨道中的演奏指令。 | 读取指令的位置、类型及有关音域、乐句或即兴的详细条件。 |
| [OstfEffectiveKeyScale](#ostfeffectivekeyscale) | 根据光标处的调性在键盘上标示提示音。 | 取得唯一可解析调性的主音与音程列。未知或不受支持的调性返回空。 |
| [ostfEffectiveKeyScale](#ostfeffectivekeyscale-1) | 根据光标处的调性在键盘上标示提示音。 | 取得唯一可解析调性的主音与音程列。未知或不受支持的调性返回空。 |
| [ostfElapsedSampleFrames](#ostfelapsedsampleframes) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [ostfElapsedScoreSeconds](#ostfelapsedscoreseconds) | 显示所选乐段的演奏时长。 | 返回两个乐谱 tick 之间的秒数，并计入速度变化。在 480 PPQ 下，一拍 120 BPM 加一拍 60 BPM 共 1.5 秒。 |
| [ostfElapsedSourceSampleFrames](#ostfelapsedsourcesampleframes) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [OstfHarmonySpan](#ostfharmonyspan) | 按谱面时长绘制和弦或音阶。 | [inspectOstfScoreOverview](#inspectostfscoreoverview) 返回的乐曲概览包含 `chords` 又是 `scales` 中的一个区间。按起始 tick 和长度绘制区间，再显示保存的标签、音高和目标。 |
| [OstfHarmonyTarget](#ostfharmonytarget) | 确定音阶适用于哪个和弦或轨道。 | [OstfHarmonySpan](#ostfharmonyspan) 是的 `targets` 中保存目标类型与 ID 的组合。例如类型为 chord 时，可将音阶关联到相同 ID 的和弦区间。 |
| [OstfImprovisationOverview](#ostfimprovisationoverview) | 为即兴乐句选择可用音高。 | [inspectOstfScoreOverview](#inspectostfscoreoverview) 返回轨道的演奏指示，可据此判断即兴音符的来源以及须严格遵守还是建议使用。调用方利用音阶 ID 或明确的主音与音程选音并生成乐句。 |
| [OstfKeyChangeOverview](#ostfkeychangeoverview) | 在时间线显示歌曲中途的转调。 | 查看各变更位置与从该处生效的调。 |
| [OstfKeyOverview](#ostfkeyoverview) | 查看歌曲的调性是否已确定。 | 区分显式声明的状态，使用已提供的主音和调式。 |
| [OstfMeterOverview](#ostfmeteroverview) | 随拍号变化绘制拍和小节参考线。 | 取得生效位置及拍号的分子和分母。 |
| [OstfNoteOverview](#ostfnoteoverview) | 分别在钢琴卷帘与打击乐轨上绘制音符。 | 读取音符位置、时长和发音目标，区分音高与打击乐声音槽。 |
| [OstfpDeclaredVersions](#ostfpdeclaredversions) | 先查看声明的版本，再选择读取器。 | 读取 Score 版本；对于包还读取 Manifest 版本。内容需另行检查。 |
| [OstfPerformancePlanOverview](#ostfperformanceplanoverview) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [OstfpExternalAssetAssessment](#ostfpexternalassetassessment) | 区分必需素材错误与可选素材缺失 | 获取原始归档标识、诊断及尚未解析的可选素材 ID。 |
| [OstfpExternalAssetFinding](#ostfpexternalassetfinding) | 定位外部素材核对失败 | 获取诊断代码、目标 ID、JSON Pointer 和原因。 |
| [OstfPhrasingOverview](#ostfphrasingoverview) | 生成旋律候选前读取乐句组织要求。 | 检查作者指定的长度、起音密度、轮廓、动机等条件。 |
| [OstfPitchRangeDirectionOverview](#ostfpitchrangedirectionoverview) | 创建乐句时将其保持在该声部指定音域内。 | 读取指定的最低音、最高音和约束类型。 |
| [OstfpManifestProjection](#ostfpmanifestprojection) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [OstfpMemberDeclaration](#ostfpmemberdeclaration) | 查找 ZIP 中某个文件的位置和大小。 | 按路径识别成员，以便读取或与声明比对。 |
| [OstfpPrefixInspection](#ostfpprefixinspection) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [OstfpPreparedSessionRoute](#ostfppreparedsessionroute) | 准备会话时选择演奏路径。 | 读取已保存的路径声明，为确定起始位置和路径提供依据。 |
| [OstfpReadOnlyInspection](#ostfpreadonlyinspection) | 在大小上限内从原生宿主的文件或流读取项目。 | 将所提供范围读为快照。宿主流可通过回调实现范围读取。 |
| [OstfpReadOnlyLimits](#ostfpreadonlylimits) | 限制打开大型项目时的内存用量。 | 由调用方指定归档大小、成员数和解压量等可接受上限。 |
| [OstfpReadOnlyScore](#ostfpreadonlyscore) | 将内嵌乐谱交给只读查看器。 | 核对成员与 Score 头后取得原始乐谱字节和版本系列。 |
| [OstfpResourceBinding](#ostfpresourcebinding) | 根据文档资源 ID 找到包内素材。 | 按所属文档、资源类型和 ID 追踪绑定，识别未解析的资源。 |
| [OstfpStoredMember](#ostfpstoredmember) | 查找 ZIP 中某个文件的位置和大小。 | 按路径识别成员，以便读取或与声明比对。 |
| [OstfpStoredZipInspection](#ostfpstoredzipinspection) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [OstfpSuppliedExternalAsset](#ostfpsuppliedexternalasset) | 提交宿主选定的外部素材供核对 | 将 Manifest 素材 ID 与已取得的不可变字节配对。 |
| [ostfpUnicode15PathKey](#ostfpunicode15pathkey) | 识别因 Unicode 表示差异而看起来相同的成员路径冲突。 | 检查允许的路径表示并创建比较键。读取时使用原路径。 |
| [OstfpUnicodePathKey](#ostfpunicodepathkey) | 识别因 Unicode 表示差异而看起来相同的成员路径冲突。 | 检查允许的路径表示并创建比较键。读取时使用原路径。 |
| [OstfpVersionFamily](#ostfpversionfamily) | 为声明的乐谱和工程包版本选择读取方式。 | 判断版本组合是已知还是不受支持。 |
| [OstfSampleFrameFraction](#ostfsampleframefraction) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [OstfScoreOverview](#ostfscoreoverview) | 在 C++ 宿主中建立时间线或和弦谱的初始视图。 | 只读查看曲名、PPQ、轨道、音符、速度、保存的和弦、音阶及演奏计划。 |
| [OstfSectionOverview](#ostfsectionoverview) | 在时间线上显示前奏、副歌等区段。 | 按区段 ID、名称、起点和长度确定标签及范围。 |
| [OstfSongScaleOverview](#ostfsongscaleoverview) | 查看为整首歌指定的音阶。 | 读取 ID、主音、音程列，以及可选的显示名称。 |
| [OstfSpecialTrackOverview](#ostfspecialtrackoverview) | 区分歌词、声部等专用轨道和普通音符轨道。 | 识别专用轨道类型以及它引用的文档、声部或轨道。 |
| [OstfSpelledPitchClass](#ostfspelledpitchclass) | 在和弦谱上区分键盘上音高相同的异名同音。 | 保留音名和升降信息，从而按原写法区分 C♯ 与 D♭。 |
| [OstfTempoOverview](#ostftempooverview) | 在速度轨上放置速度切换点。 | 读取生效 tick 和从该处起的 BPM。 |
| [OstfTimelineOverview](#ostftimelineoverview) | 构建歌曲的时间线视图。 | 在同一 Score tick 轴上布置速度、拍号、区段与调性变化。 |
| [OstfTrackOverview](#ostftrackoverview) | 从轨道列表中查找某个声部所属的片段。 | 一并读取轨道 ID、名称及所属片段。 |
| [OstfVendorDirectionOverview](#ostfvendordirectionoverview) | 将作者自定义的演奏指令交给理解其格式的扩展。 | 通过命名空间、名称及可选版本识别指令。 |
| [OstfVisitOverview](#ostfvisitoverview) | 同一小节经过两次时，识别当前是哪一次。 | 根据 Visit ID 判断演奏顺序中的当前通次。 |
| [OstfVisitPartOverview](#ostfvisitpartoverview) | 检查仅在第二遍反复时更改演奏指令的声部。 | 读取该 Visit 的目标轨道、演奏方式、已指定的角色及被替代的指令。 |
| [OstfVisitSegmentOverview](#ostfvisitsegmentoverview) | 在跳转前后将播放光标对应回原谱位置。 | 用区间在原谱和演奏上的起点及长度换算位置。 |
| [OstfVocalFreedomOverview](#ostfvocalfreedomoverview) | 改变唱法时确定哪些声部允许修改歌词或旋律。 | 读取声部 ID、歌词与旋律策略、候选乐句集合等已保存的允许条件。 |
| [preflightOstfpExternalAssets](#preflightostfpexternalassets) | 在播放工程前核对外部素材 | 将宿主提供的素材 ID、字节数和 SHA-256 与 Manifest 核对。 |
| [prepareOstfpReadOnlyScore](#prepareostfpreadonlyscore) | 将内嵌乐谱交给只读查看器。 | 核对成员与 Score 头后取得原始乐谱字节和版本系列。 |
| [readOstfpBoundResource](#readostfpboundresource) | 从文档内的本地资源 ID 找到实际素材字节。 | 按文档路径、资源类型和 ID 追踪绑定。Declared 版还会检查原文档的资源声明。 |
| [readOstfpDeclaredResource](#readostfpdeclaredresource) | 从文档内的本地资源 ID 找到实际素材字节。 | 按文档路径、资源类型和 ID 追踪绑定。Declared 版还会检查原文档的资源声明。 |
| [readOstfpEmbeddedAsset](#readostfpembeddedasset) | 通过 Manifest 中的素材 ID 提取包内音频等素材。 | 核对本地成员声明后取得指定素材的字节。 |
| [ReadOstfpRange](#readostfprange) | 在大小上限内从原生宿主的文件或流读取项目。 | 将所提供范围读为快照。宿主流可通过回调实现范围读取。 |
| [readOstfpReadOnly](#readostfpreadonly) | 在大小上限内从原生宿主的文件或流读取项目。 | 将所提供范围读为快照。宿主流可通过回调实现范围读取。 |
| [SuppliedCoreResource](#suppliedcoreresource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [verifyCandidateCompanionScorePins](#verifycandidatecompanionscorepins) | 检查附属文档是否仍绑定着旧版乐谱。 | 核对受支持 Production、Expression、DSP、Prepared Session 文档中的 Score 引用。 |
| [verifyOstfpManifestMembers](#verifyostfpmanifestmembers) | 提取或复用前核对 Manifest 声明与实际文件。 | 根据成员与声明的核对结果读取乐谱或显式绑定的资源。 |

## classifyOstfpVersions

[EN](../../../../en/sdk/reference/cpp/archive.md#classifyostfpversions) · [JA](../../../../ja/sdk/reference/cpp/archive.md#classifyostfpversions) · [ES](../../../../es/sdk/reference/cpp/archive.md#classifyostfpversions)

**使用场景**　按乐谱和包的声明版本选择读取方式。

**可以获得什么**　判断版本组合是已知还是不受支持。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

匹配由 SDK 会员验证器支持的准确版本对。

~~~cpp
OstfpVersionFamily classifyOstfpVersions(std::string_view packageVersion, std::string_view scoreVersion) noexcept
~~~

**返回值** `OstfpVersionFamily`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L14) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L299)

## DecodeOstfpManifest

[EN](../../../../en/sdk/reference/cpp/archive.md#decodeostfpmanifest) · [JA](../../../../ja/sdk/reference/cpp/archive.md#decodeostfpmanifest) · [ES](../../../../es/sdk/reference/cpp/archive.md#decodeostfpmanifest)

**使用场景**　从 ZIP 的 Manifest 找到乐谱与素材。

**可以获得什么**　使用严格解析的声明核对包成员与资源绑定。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

通过主机的严格 JSON 插件来解码所提供的 Manifest 截图。

~~~cpp
using DecodeOstfpManifest = std::function<OstfpManifestProjection(const ByteSequence&)>
~~~

**使用的** [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L48)

## decodeOstfpManifestJson

[EN](../../../../en/sdk/reference/cpp/archive.md#decodeostfpmanifestjson) · [JA](../../../../ja/sdk/reference/cpp/archive.md#decodeostfpmanifestjson) · [ES](../../../../es/sdk/reference/cpp/archive.md#decodeostfpmanifestjson)

**使用场景**　从 ZIP 的 Manifest 找到乐谱与素材。

**可以获得什么**　使用严格解析的声明核对包成员与资源绑定。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

使用可选的JSoncons背景来解密本地宣言。

~~~cpp
OstfpManifestProjection decodeOstfpManifestJson(const ByteSequence& manifest)
~~~

**返回值** `OstfpManifestProjection`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L286) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L86)

## identifyOstfpDeclaredVersions

[EN](../../../../en/sdk/reference/cpp/archive.md#identifyostfpdeclaredversions) · [JA](../../../../ja/sdk/reference/cpp/archive.md#identifyostfpdeclaredversions) · [ES](../../../../es/sdk/reference/cpp/archive.md#identifyostfpdeclaredversions)

**使用场景**　先查看声明的版本，再选择读取器。

**可以获得什么**　读取 Score 版本；对于包还读取 Manifest 版本。内容需另行检查。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查主机路由的声明版本。文件和会员验证是一个单独的步骤。

~~~cpp
OstfpDeclaredVersions identifyOstfpDeclaredVersions(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes)
~~~

**返回值** `OstfpDeclaredVersions`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L14) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L242)

## identifyOstfScoreVersion

[EN](../../../../en/sdk/reference/cpp/archive.md#identifyostfscoreversion) · [JA](../../../../ja/sdk/reference/cpp/archive.md#identifyostfscoreversion) · [ES](../../../../es/sdk/reference/cpp/archive.md#identifyostfscoreversion)

**使用场景**　先查看声明的版本，再选择读取器。

**可以获得什么**　读取 Score 版本；对于包还读取 Manifest 版本。内容需另行检查。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

阅读已宣布的单独或嵌入式分数比特的版本。

~~~cpp
std::string identifyOstfScoreVersion(const ByteSequence& score)
~~~

**返回值** `std::string`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L23) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L241)

## InflateOstfpMember

[EN](../../../../en/sdk/reference/cpp/archive.md#inflateostfpmember) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inflateostfpmember) · [ES](../../../../es/sdk/reference/cpp/archive.md#inflateostfpmember)

**使用场景**　为 ZIP 中使用 Deflate 压缩的素材或文档提供解压器。

**可以获得什么**　向读取器提供将成员压缩数据展开到指定大小缓冲区的处理函数。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

注入一流原料。返回真实仅在消耗所有输入并填写正确的输出Size字节后。

~~~cpp
using InflateOstfpMember = std::function<bool(const std::uint8_t* input, std::size_t inputSize, std::uint8_t* output, std::size_t outputSize)>
~~~

**使用的** [inspectOstfpZip](archive.md#inspectostfpzip) · [inspectOstfpZip](archive.md#inspectostfpzip-1) · [inspectOstfpZip32](archive.md#inspectostfpzip32)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L33)

## inflateOstfpWithZlib

[EN](../../../../en/sdk/reference/cpp/archive.md#inflateostfpwithzlib) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inflateostfpwithzlib) · [ES](../../../../es/sdk/reference/cpp/archive.md#inflateostfpwithzlib)

**使用场景**　为 ZIP 中使用 Deflate 压缩的素材或文档提供解压器。

**可以获得什么**　向读取器提供将成员压缩数据展开到指定大小缓冲区的处理函数。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

可选的zlib 备份为 inspectOstfpZip32.

~~~cpp
bool inflateOstfpWithZlib(const std::uint8_t* input, std::size_t inputSize, std::uint8_t* output, std::size_t outputSize)
~~~

**返回值** `bool`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_deflate_zlib.hpp#L10) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L234)

## inspectCandidatePreparedSessionRoute

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectcandidatepreparedsessionroute) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectcandidatepreparedsessionroute) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectcandidatepreparedsessionroute)

**使用场景**　准备会话时选择演奏路径。

**可以获得什么**　读取已保存的路径声明，为确定起始位置和路径提供依据。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

检查候选人伴侣点击并返回所选择的会议路线,如果存在。

~~~cpp
std::optional<OstfpPreparedSessionRoute> inspectCandidatePreparedSessionRoute( const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**返回值** `std::optional<OstfpPreparedSessionRoute>`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L274) · [调用示例](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L359)

## inspectOstfpPrefix

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpprefix) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpprefix) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpprefix)

**使用场景**　在文件类型识别阶段检查 OSTFP 的起始布局。

**可以获得什么**　得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

识别两个领先的本地记录,而无需提取任何成员。

~~~cpp
inline OstfpPrefixInspection inspectOstfpPrefix(const ByteSequence::Bytes& source, std::uint64_t maxByteLength)
~~~

**返回值** `OstfpPrefixInspection`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_prefix.hpp#L17) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_prefix.cpp#L10)

## inspectOstfpReadOnly

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpreadonly) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpreadonly) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpreadonly)

**使用场景**　在大小上限内从原生宿主的文件或流读取项目。

**可以获得什么**　将所提供范围读为快照。宿主流可通过回调实现范围读取。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

通过内置的 ZIP、Unicode 和 JSON 适配器检查一个有限的 OSTFP。一个空白的概述将宣布的版本对主机的读者传递。

~~~cpp
OstfpReadOnlyInspection inspectOstfpReadOnly(const ByteSequence::Bytes& bytes, const OstfpReadOnlyLimits& limits)
~~~

**返回值** `OstfpReadOnlyInspection`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L23) · [调用示例](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L98)

## inspectOstfpStoredZip

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpstoredzip) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpstoredzip) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpstoredzip)

**使用场景**　读取 ZIP 中的乐谱和素材，并核对文件头与数据。

**可以获得什么**　按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

通过普通 ASCII 会员路径验证存储的 ZIP32 档案。

~~~cpp
OstfpStoredZipInspection inspectOstfpStoredZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes)
~~~

**返回值** `OstfpStoredZipInspection`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L29) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_members_win.cpp#L26)

## inspectOstfpZip

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpzip) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpzip) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpzip)

**使用场景**　读取 ZIP 中的乐谱和素材，并核对文件头与数据。

**可以获得什么**　按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

单磁盘 ZIP32 或 ZIP64 在提供的内存限制范围内验证。

~~~cpp
OstfpStoredZipInspection inspectOstfpZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate = {})
~~~

**返回值** `OstfpStoredZipInspection`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L46) · [调用示例](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L30)

## inspectOstfpZip

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpzip-1) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpzip-1) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpzip-1)

**使用场景**　读取 ZIP 中的乐谱和素材，并核对文件头与数据。

**可以获得什么**　按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

使用主机提供的 Unicode 15 路径验证和碰撞密钥阅读。

~~~cpp
OstfpStoredZipInspection inspectOstfpZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate, const OstfpUnicodePathKey& unicodePathKey)
~~~

**返回值** `OstfpStoredZipInspection`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L51) · [调用示例](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L30)

## inspectOstfpZip32

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpzip32) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpzip32) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpzip32)

**使用场景**　读取 ZIP 中的乐谱和素材，并核对文件头与数据。

**可以获得什么**　按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

验证存储或解除 ZIP32 会员,同时保留准确的原始档案。

~~~cpp
OstfpStoredZipInspection inspectOstfpZip32(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate)
~~~

**返回值** `OstfpStoredZipInspection`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L41) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L84)

## inspectOstfScoreOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfscoreoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfscoreoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfscoreoverview)

**使用场景**　在 C++ 宿主中建立时间线或和弦谱的初始视图。

**可以获得什么**　只读查看曲名、PPQ、轨道、音符、速度、保存的和弦、音阶及演奏计划。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

验证所需的字段,以获得仅阅读的评分概述。

~~~cpp
OstfScoreOverview inspectOstfScoreOverview(const ByteSequence& score)
~~~

**返回值** `OstfScoreOverview`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L241) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L90)

## inspectSuppliedCoreResource

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectsuppliedcoreresource) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectsuppliedcoreresource) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectsuppliedcoreresource)

**使用场景**　按 ID 检查收到的文件是否匹配独立 Core 资源。

**可以获得什么**　读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![核对两个时长相同的 WAV](../../../../../images/workshop/zh/recording-identity.svg)

两段 Daybreak 录音均长 15 秒。第四小节不同，只有原始录音匹配保存的哈希。

将宿主提供的字节与独立 Core 资源核对，并保留原 URI。

~~~cpp
SuppliedCoreResource inspectSuppliedCoreResource(const ByteSequence& score, std::string_view resourceId, const ByteSequence& supplied)
~~~

**返回值** `SuppliedCoreResource`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L338) · [操作约定](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [调用示例](../../../../../../examples/sdk/check_recording.cpp#L14)

## OstfChordVoicing

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfchordvoicing) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfchordvoicing) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfchordvoicing)

**使用场景**　在键盘上显示某个和弦实际指定的音符排列。

**可以获得什么**　读取 MIDI 音高序列，以及各音符已指定的力度。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfChordVoicing final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::vector<std::uint8_t> pitches` | — |
| `std::optional<std::vector<std::optional<std::uint8_t>>> velocities` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L175)

## OstfClipOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfclipoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfclipoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfclipoverview)

**使用场景**　在编曲界面放置片段并列出其中音符。

**可以获得什么**　查看片段标识、起点、长度及所含音符。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfClipOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string id` | — |
| `std::optional<std::string> name` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `bool enabled` | — |
| `std::size_t noteCount` | — |
| `std::vector<OstfNoteOverview> notes` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L36)

## OstfDirectionOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfdirectionoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfdirectionoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfdirectionoverview)

**使用场景**　按时间显示某轨道中的演奏指令。

**可以获得什么**　读取指令的位置、类型及有关音域、乐句或即兴的详细条件。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfDirectionOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string id` | — |
| `std::string type` | — |
| `std::uint64_t startTick` | — |
| `std::optional<std::uint64_t> durationTicks` | — |
| `std::optional<std::string> label` | — |
| `std::optional<std::string> playingRole` | — |
| `std::optional<OstfPitchRangeDirectionOverview> pitchRange` | — |
| `std::optional<OstfImprovisationOverview> improvisation` | — |
| `std::optional<OstfPhrasingOverview> phrasing` | — |
| `std::optional<OstfVocalFreedomOverview> vocalFreedom` | — |
| `std::optional<OstfVendorDirectionOverview> vendor` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L91)

## OstfEffectiveKeyScale

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfeffectivekeyscale) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfeffectivekeyscale) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfeffectivekeyscale)

**使用场景**　根据光标处的调性在键盘上标示提示音。

**可以获得什么**　取得唯一可解析调性的主音与音程列。未知或不受支持的调性返回空。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfEffectiveKeyScale final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `OstfSpelledPitchClass tonic` | — |
| `std::vector<std::uint8_t> intervals` | — |

**使用的** [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L243)

## ostfEffectiveKeyScale

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfeffectivekeyscale-1) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfeffectivekeyscale-1) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfeffectivekeyscale-1)

**使用场景**　根据光标处的调性在键盘上标示提示音。

**可以获得什么**　取得唯一可解析调性的主音与音程列。未知或不受支持的调性返回空。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

解决一个有效的Canon Key 尺寸在一个 Score 点。一个双重、缺席或未支持的关键将返回零。

~~~cpp
std::optional<OstfEffectiveKeyScale> ostfEffectiveKeyScale(const OstfScoreOverview& score, std::uint64_t tick)
~~~

**返回值** `std::optional<OstfEffectiveKeyScale>`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L249) · [调用示例](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L112)

## ostfElapsedSampleFrames

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfelapsedsampleframes) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfelapsedsampleframes) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfelapsedsampleframes)

**使用场景**　将乐谱区间换算为音频缓冲区长度。

**可以获得什么**　以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

使用概要中以双精度浮点数保存的 BPM 值，返回精确的采样帧分数。

~~~cpp
OstfSampleFrameFraction ostfElapsedSampleFrames(const OstfScoreOverview& score, std::uint64_t startTick, std::uint64_t endTick, std::uint32_t sampleRateHz)
~~~

**返回值** `OstfSampleFrameFraction`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L261) · [操作约定](../../API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L22)

## ostfElapsedScoreSeconds

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds)

**使用场景**　显示所选乐段的演奏时长。

**可以获得什么**　返回两个乐谱 tick 之间的秒数，并计入速度变化。在 480 PPQ 下，一拍 120 BPM 加一拍 60 BPM 共 1.5 秒。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![相同 480 tick 的 2 區域 tempo 改變前後的秒數與比較](../../../../../images/api/zh/tempo.svg)

在 120 BPM 时一拍为 0.5 秒，在 60 BPM 时一拍为 1 秒。选区内两拍的总播放时长为 1.5 秒。

整合作者速度在半开放的 Score 点数范围内,以便在几秒钟内主机显示。如果没有速度在开始时有效,或者地图无法描述间隔。

~~~cpp
double ostfElapsedScoreSeconds(const OstfScoreOverview& score, std::uint64_t startTick, std::uint64_t endTick)
~~~

**返回值** `double`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L253) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L154)

## ostfElapsedSourceSampleFrames

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfelapsedsourcesampleframes) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfelapsedsourcesampleframes) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfelapsedsourcesampleframes)

**使用场景**　将乐谱区间换算为音频缓冲区长度。

**可以获得什么**　以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![44.1 kHz 下两拍的音频帧数](../../../../../images/workflows/zh/selection-time.svg)

在 44,100 Hz 下，此文件的第一拍占 42,336 帧，第二拍占 21,168 帧，共计 63,504 帧。仅选择第一个 tick 得到 441/10 帧（44.1 帧）。宿主可以保留分数，直到需要确定波形或缓冲区的整数边界。

按指定采样率和 Core 原文件中的十进制速度计算所选 tick 区间的长度，含起点、不含终点。

~~~cpp
OstfSampleFrameFraction ostfElapsedSourceSampleFrames(const ByteSequence& score, std::uint64_t startTick, std::uint64_t endTick, std::uint32_t sampleRateHz)
~~~

**返回值** `OstfSampleFrameFraction`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L265) · [操作约定](../../API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [调用示例](../../../../../../examples/sdk/selection_frames.cpp#L15)

## OstfHarmonySpan

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfharmonyspan) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfharmonyspan) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfharmonyspan)

**使用场景**　按谱面时长绘制和弦或音阶。

**可以获得什么**　读取乐谱概览中 `chords` 或 `scales` 的一个区段，以起始 tick 和时长定位，再显示保存的名称、音程与适用对象。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![将 4 bar 的 chord progression 放在 score 上的tick 上。](../../../../../images/api/zh/chord-chart.svg)

将 Lite 的四个小节展开为 Core 后，Am、F、C、G 各占一小节，均长 3840 tick。用各段的起点和长度即可在谱面上显示和弦名称。

~~~cpp
struct OstfHarmonySpan final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string id` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `std::optional<std::string> label` | — |
| `std::vector<OstfHarmonyTarget> targets` | — |
| `std::optional<OstfSpelledPitchClass> tonic` | — |
| `std::optional<OstfSpelledPitchClass> root` | — |
| `std::optional<OstfSpelledPitchClass> bass` | — |
| `std::vector<std::uint8_t> intervals` | — |
| `std::optional<OstfChordVoicing> voicing` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L180)

## OstfHarmonyTarget

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfharmonytarget) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfharmonytarget) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfharmonytarget)

**使用场景**　确定音阶适用于哪个和弦或轨道。

**可以获得什么**　`targets` 的每一项给出目标类型和 ID。和弦类型的目标对应具有该 ID 的和弦区段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfHarmonyTarget final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string type` | — |
| `std::string id` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L170)

## OstfImprovisationOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfimprovisationoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfimprovisationoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfimprovisationoverview)

**使用场景**　为即兴乐句选择可用音高。

**可以获得什么**　读取音高指引的来源及其属于强制条件还是建议。宿主的乐句生成器可使用音阶 ID 或明确给出的主音和音程。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfImprovisationOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string adherence` | — |
| `std::string sourceType` | — |
| `std::vector<std::string> scaleIds` | — |
| `std::optional<OstfSpelledPitchClass> explicitTonic` | — |
| `std::vector<std::uint8_t> explicitIntervals` | — |
| `std::optional<std::string> explicitLabel` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L57)

## OstfKeyChangeOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfkeychangeoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfkeychangeoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfkeychangeoverview)

**使用场景**　在时间线显示歌曲中途的转调。

**可以获得什么**　查看各变更位置与从该处生效的调。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfKeyChangeOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string id` | — |
| `std::uint64_t atTick` | — |
| `OstfKeyOverview key` | — |
| `std::optional<std::string> label` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L142)

## OstfKeyOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfkeyoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfkeyoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfkeyoverview)

**使用场景**　查看歌曲的调性是否已确定。

**可以获得什么**　区分显式声明的状态，使用已提供的主音和调式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfKeyOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string state` | — |
| `std::optional<OstfSpelledPitchClass> tonic` | — |
| `std::optional<std::string> mode` | — |
| `std::optional<std::string> label` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L135)

## OstfMeterOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfmeteroverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfmeteroverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfmeteroverview)

**使用场景**　随拍号变化绘制拍和小节参考线。

**可以获得什么**　取得生效位置及拍号的分子和分母。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfMeterOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::uint64_t atTick` | — |
| `std::uint8_t numerator` | — |
| `std::uint8_t denominator` | — |
| `std::vector<std::uint8_t> beatGroups` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L118)

## OstfNoteOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfnoteoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfnoteoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfnoteoverview)

**使用场景**　分别在钢琴卷帘与打击乐轨上绘制音符。

**可以获得什么**　读取音符位置、时长和发音目标，区分音高与打击乐声音槽。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfNoteOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string id` | — |
| `std::int64_t relativeStartTick` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `std::optional<std::uint8_t> pitch` | — |
| `std::optional<std::string> soundSlotId` | — |
| `std::optional<std::uint8_t> velocity` | — |
| `bool enabled` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L25)

## OstfpDeclaredVersions

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpdeclaredversions) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpdeclaredversions) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpdeclaredversions)

**使用场景**　先查看声明的版本，再选择读取器。

**可以获得什么**　读取 Score 版本；对于包还读取 Manifest 版本。内容需另行检查。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~cpp
struct OstfpDeclaredVersions final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string packageVersion` | — |
| `std::string scoreVersion` | — |

**使用的** [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L8)

## OstfPerformancePlanOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfperformanceplanoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfperformanceplanoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfperformanceplanoverview)

**使用场景**　查看有反复和跳转的歌曲中各小节的演奏顺序。

**可以获得什么**　根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfPerformancePlanOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string id` | — |
| `std::string defaultRealization` | — |
| `std::vector<OstfVisitOverview> visits` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L219)

## OstfpExternalAssetAssessment

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpexternalassetassessment) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpexternalassetassessment) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpexternalassetassessment)

**使用场景**　区分必需素材错误与可选素材缺失。

**可以获得什么**　获取原始归档标识、诊断及尚未解析的可选素材 ID。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~cpp
struct OstfpExternalAssetAssessment final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `ArtifactIdentity originalIdentity` | — |
| `std::vector<OstfpExternalAssetFinding> findings` | — |
| `std::vector<std::string> unresolvedOptionalAssetIds` | — |

**使用的** [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L300) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory)

## OstfpExternalAssetFinding

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpexternalassetfinding) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpexternalassetfinding) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpexternalassetfinding)

**使用场景**　定位外部素材核对失败。

**可以获得什么**　获取诊断代码、目标 ID、JSON Pointer 和原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~cpp
struct OstfpExternalAssetFinding final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string code` | — |
| `std::string targetId` | — |
| `std::string pointer` | — |
| `std::string cause` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L293)

## OstfPhrasingOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfphrasingoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfphrasingoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfphrasingoverview)

**使用场景**　生成旋律候选前读取乐句组织要求。

**可以获得什么**　检查作者指定的长度、起音密度、轮廓、动机等条件。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfPhrasingOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string adherence` | — |
| `std::optional<std::pair<std::uint64_t, std::uint64_t>> phraseLengthTicks` | — |
| `std::optional<std::pair<double, double>> onsetGroupsPerQuarter` | — |
| `std::optional<std::string> development` | — |
| `std::optional<std::string> contour` | — |
| `std::optional<std::string> energyShape` | — |
| `std::optional<std::string> motifRef` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L66)

## OstfPitchRangeDirectionOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpitchrangedirectionoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpitchrangedirectionoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpitchrangedirectionoverview)

**使用场景**　创建乐句时将其保持在该声部指定音域内。

**可以获得什么**　读取指定的最低音、最高音和约束类型。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfPitchRangeDirectionOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::uint8_t lowPitch` | — |
| `std::uint8_t highPitch` | — |
| `std::string constraint` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L46)

## OstfpManifestProjection

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpmanifestprojection) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpmanifestprojection) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpmanifestprojection)

**使用场景**　从 ZIP 的 Manifest 找到乐谱与素材。

**可以获得什么**　使用严格解析的声明核对包成员与资源绑定。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~cpp
struct OstfpManifestProjection final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string packageFormat` | — |
| `std::string packageVersion` | — |
| `std::string scoreFormat` | — |
| `std::string scoreVersion` | — |
| `OstfpMemberDeclaration score` | — |
| `std::vector<OstfpMemberDeclaration> documents` | — |
| `std::vector<OstfpMemberDeclaration> assets` | — |
| `std::vector<OstfpMemberDeclaration> history` | — |
| `std::vector<OstfpResourceBinding> bindings` | — |

**使用的** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L35)

## OstfpMemberDeclaration

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpmemberdeclaration) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpmemberdeclaration) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpmemberdeclaration)

**使用场景**　查找 ZIP 中某个文件的位置和大小。

**可以获得什么**　按路径识别成员，以便读取或与声明比对。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~cpp
struct OstfpMemberDeclaration final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string path` | — |
| `std::string sha256` | — |
| `std::optional<std::uint64_t> byteLength` | — |
| `std::string assetId` | — |
| `std::string purpose` | — |
| `std::string mediaType` | — |
| `std::string role` | — |
| `std::string family` | — |
| `std::string version` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L16)

## OstfpPrefixInspection

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpprefixinspection) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpprefixinspection) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpprefixinspection)

**使用场景**　在文件类型识别阶段检查 OSTFP 的起始布局。

**可以获得什么**　得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~cpp
struct OstfpPrefixInspection final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `ByteSequence original` | — |
| `static constexpr std::string_view scope = "local-header-prefix"` | — |

**使用的** [inspectOstfpPrefix](archive.md#inspectostfpprefix)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_prefix.hpp#L11)

## OstfpPreparedSessionRoute

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfppreparedsessionroute) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfppreparedsessionroute) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfppreparedsessionroute)

**使用场景**　准备会话时选择演奏路径。

**可以获得什么**　读取已保存的路径声明，为确定起始位置和路径提供依据。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~cpp
struct OstfpPreparedSessionRoute final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `OstfPerformancePlanOverview plan` | — |
| `std::size_t anchorIndex` | — |

**使用的** [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L268)

## OstfpReadOnlyInspection

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpreadonlyinspection) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpreadonlyinspection) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpreadonlyinspection)

**使用场景**　在大小上限内从原生宿主的文件或流读取项目。

**可以获得什么**　将所提供范围读为快照。宿主流可通过回调实现范围读取。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~cpp
struct OstfpReadOnlyInspection final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `OstfpDeclaredVersions versions` | — |
| `std::optional<OstfScoreOverview> overview` | — |

**使用的** [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [readOstfpReadOnly](archive.md#readostfpreadonly)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L16)

## OstfpReadOnlyLimits

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpreadonlylimits) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpreadonlylimits) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpreadonlylimits)

**使用场景**　限制打开大型项目时的内存用量。

**可以获得什么**　由调用方指定归档大小、成员数和解压量等可接受上限。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~cpp
struct OstfpReadOnlyLimits final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::uint64_t archiveBytes` | — |
| `std::uint64_t members` | — |
| `std::uint64_t expandedBytes` | — |
| `std::uint64_t manifestBytes` | — |
| `std::uint64_t memberBytes` | — |

**使用的** [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [readOstfpReadOnly](archive.md#readostfpreadonly)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L8)

## OstfpReadOnlyScore

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpreadonlyscore) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpreadonlyscore) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpreadonlyscore)

**使用场景**　将内嵌乐谱交给只读查看器。

**可以获得什么**　核对成员与 Score 头后取得原始乐谱字节和版本系列。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~cpp
struct OstfpReadOnlyScore final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `OstfpVersionFamily family` | — |
| `ByteSequence score` | — |

**使用的** [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L17)

## OstfpResourceBinding

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpresourcebinding) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpresourcebinding) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpresourcebinding)

**使用场景**　根据文档资源 ID 找到包内素材。

**可以获得什么**　按所属文档、资源类型和 ID 追踪绑定，识别未解析的资源。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~cpp
struct OstfpResourceBinding final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string documentPath` | — |
| `std::string resourceKind` | — |
| `std::string resourceId` | — |
| `std::string assetId` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L28)

## OstfpStoredMember

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpstoredmember) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpstoredmember) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpstoredmember)

**使用场景**　查找 ZIP 中某个文件的位置和大小。

**可以获得什么**　按路径识别成员，以便读取或与声明比对。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~cpp
struct OstfpStoredMember final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string path` | — |
| `std::uint64_t dataOffset` | — |
| `std::uint64_t byteLength` | — |
| `std::optional<ByteSequence> inflated` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L12)

## OstfpStoredZipInspection

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpstoredzipinspection) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpstoredzipinspection) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpstoredzipinspection)

**使用场景**　读取 ZIP 中的乐谱和素材，并核对文件头与数据。

**可以获得什么**　按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~cpp
struct OstfpStoredZipInspection final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `const ByteSequence original` | — |
| `const std::vector<OstfpStoredMember> members` | — |
| `static constexpr std::string_view scope = "stored-zip32"` | — |
| `ByteSequence readMember(std::string_view path, std::uint64_t maxByteLength) const` | 将包中的文件列入指定的路径。 |
| `ByteSequence readVerifiedMember(std::string_view path, const ArtifactIdentity& expected, std::uint64_t maxByteLength) const` | 根据测试条件,阅读对 ZIP 成员的数据。 |

**使用的** [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) · [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) · [inspectOstfpZip](archive.md#inspectostfpzip) · [inspectOstfpZip](archive.md#inspectostfpzip-1)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L19)

## OstfpSuppliedExternalAsset

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpsuppliedexternalasset) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpsuppliedexternalasset) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpsuppliedexternalasset)

**使用场景**　提交宿主选定的外部素材供核对。

**可以获得什么**　将 Manifest 素材 ID 与已取得的不可变字节配对。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~cpp
struct OstfpSuppliedExternalAsset final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string id` | — |
| `ByteSequence bytes` | — |

**使用的** [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L288)

## ostfpUnicode15PathKey

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpunicode15pathkey) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpunicode15pathkey) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpunicode15pathkey)

**使用场景**　识别因 Unicode 表示差异而看起来相同的成员路径冲突。

**可以获得什么**　检查允许的路径表示并创建比较键。读取时使用原路径。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

Unicode 15 NFC 验证器和 OSTFP 阅读器的碰撞密钥。

~~~cpp
std::string ostfpUnicode15PathKey(std::string_view path)
~~~

**返回值** `std::string`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_unicode15.hpp#L10) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L222)

## OstfpUnicodePathKey

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpunicodepathkey) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpunicodepathkey) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpunicodepathkey)

**使用场景**　识别因 Unicode 表示差异而看起来相同的成员路径冲突。

**可以获得什么**　检查允许的路径表示并创建比较键。读取时使用原路径。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

验证 Unicode 15 序列和 NFC,然后返回 Unicode 15 全案例折叠碰撞密钥。否认与 ByteError 无效的名称。原始 UTF-8 字节仍然是会员的搜索名称。

~~~cpp
using OstfpUnicodePathKey = std::function<std::string(std::string_view)>
~~~

**使用的** [inspectOstfpZip](archive.md#inspectostfpzip-1)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L38)

## OstfpVersionFamily

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpversionfamily) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpversionfamily) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpversionfamily)

**使用场景**　按乐谱和包的声明版本选择读取方式。

**可以获得什么**　判断版本组合是已知还是不受支持。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~cpp
enum class OstfpVersionFamily
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `baseline54` | — |
| `candidate60` | — |
| `unsupported` | — |

**使用的** [classifyOstfpVersions](archive.md#classifyostfpversions)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L11)

## OstfSampleFrameFraction

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfsampleframefraction) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfsampleframefraction) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfsampleframefraction)

**使用场景**　将乐谱区间换算为音频缓冲区长度。

**可以获得什么**　以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfSampleFrameFraction final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::uint64_t numerator` | — |
| `std::uint64_t denominator` | — |

**使用的** [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) · [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L255)

## OstfScoreOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfscoreoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfscoreoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfscoreoverview)

**使用场景**　在 C++ 宿主中建立时间线或和弦谱的初始视图。

**可以获得什么**　只读查看曲名、PPQ、轨道、音符、速度、保存的和弦、音阶及演奏计划。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfScoreOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string version` | — |
| `std::string title` | — |
| `std::uint32_t ppq` | — |
| `std::vector<OstfTrackOverview> tracks` | — |
| `OstfTimelineOverview timeline` | — |
| `std::optional<std::string> primaryMelodyTrackId` | — |
| `std::optional<std::string> primaryLyricDocumentId` | — |
| `std::vector<OstfSpecialTrackOverview> specialTracks` | — |
| `std::vector<OstfHarmonySpan> chords` | — |
| `std::vector<OstfHarmonySpan> scales` | — |
| `std::optional<OstfSongScaleOverview> songScale` | — |
| `std::vector<OstfPerformancePlanOverview> performancePlans` | — |

**使用的** [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) · [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) · [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) · [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L225)

## OstfSectionOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfsectionoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfsectionoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfsectionoverview)

**使用场景**　在时间线上显示前奏、副歌等区段。

**可以获得什么**　按区段 ID、名称、起点和长度确定标签及范围。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfSectionOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `std::optional<std::string> role` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L125)

## OstfSongScaleOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfsongscaleoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfsongscaleoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfsongscaleoverview)

**使用场景**　查看为整首歌指定的音阶。

**可以获得什么**　读取 ID、主音、音程列，以及可选的显示名称。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfSongScaleOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string id` | — |
| `OstfSpelledPitchClass tonic` | — |
| `std::vector<std::uint8_t> intervals` | — |
| `std::optional<std::string> label` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L193)

## OstfSpecialTrackOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfspecialtrackoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfspecialtrackoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfspecialtrackoverview)

**使用场景**　区分歌词、声部等专用轨道和普通音符轨道。

**可以获得什么**　识别专用轨道类型以及它引用的文档、声部或轨道。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfSpecialTrackOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::string kind` | — |
| `std::optional<std::string> documentId` | — |
| `std::optional<std::string> voiceId` | — |
| `std::optional<std::string> trackId` | — |
| `std::vector<std::string> voiceIds` | — |
| `std::vector<std::string> memberTrackIds` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L159)

## OstfSpelledPitchClass

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfspelledpitchclass) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfspelledpitchclass) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfspelledpitchclass)

**使用场景**　在和弦谱上区分键盘上音高相同的异名同音。

**可以获得什么**　保留音名和升降信息，从而按原写法区分 C♯ 与 D♭。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfSpelledPitchClass final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `char step` | — |
| `std::int8_t alter` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L52)

## OstfTempoOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostftempooverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostftempooverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostftempooverview)

**使用场景**　在速度轨上放置速度切换点。

**可以获得什么**　读取生效 tick 和从该处起的 BPM。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfTempoOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::uint64_t atTick` | — |
| `double bpm` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L113)

## OstfTimelineOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostftimelineoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostftimelineoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostftimelineoverview)

**使用场景**　构建歌曲的时间线视图。

**可以获得什么**　在同一 Score tick 轴上布置速度、拍号、区段与调性变化。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfTimelineOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::vector<OstfTempoOverview> tempos` | — |
| `std::vector<OstfMeterOverview> meters` | — |
| `std::optional<std::uint64_t> durationTicks` | — |
| `std::optional<std::uint64_t> barOriginTick` | — |
| `std::vector<OstfSectionOverview> sections` | — |
| `std::optional<OstfKeyOverview> initialKey` | — |
| `std::vector<OstfKeyChangeOverview> keyChanges` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L149)

## OstfTrackOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostftrackoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostftrackoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostftrackoverview)

**使用场景**　从轨道列表中查找某个声部所属的片段。

**可以获得什么**　一并读取轨道 ID、名称及所属片段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfTrackOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::size_t clipCount` | — |
| `std::vector<OstfClipOverview> clips` | — |
| `std::vector<OstfDirectionOverview> directions` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L105)

## OstfVendorDirectionOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvendordirectionoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvendordirectionoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvendordirectionoverview)

**使用场景**　将作者自定义的演奏指令交给理解其格式的扩展。

**可以获得什么**　通过命名空间、名称及可选版本识别指令。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfVendorDirectionOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string namespaceId` | — |
| `std::string name` | — |
| `std::optional<std::string> version` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L85)

## OstfVisitOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvisitoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvisitoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvisitoverview)

**使用场景**　同一小节经过两次时，识别当前是哪一次。

**可以获得什么**　根据 Visit ID 判断演奏顺序中的当前通次。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfVisitOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string id` | — |
| `std::vector<OstfVisitSegmentOverview> segments` | — |
| `std::vector<OstfVisitPartOverview> parts` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L213)

## OstfVisitPartOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvisitpartoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvisitpartoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvisitpartoverview)

**使用场景**　检查仅在第二遍反复时更改演奏指令的声部。

**可以获得什么**　读取该 Visit 的目标轨道、演奏方式、已指定的角色及被替代的指令。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfVisitPartOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string trackId` | — |
| `std::string realization` | — |
| `std::optional<std::string> role` | — |
| `std::optional<std::vector<std::string>> replacesDirectionIds` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L206)

## OstfVisitSegmentOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvisitsegmentoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvisitsegmentoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvisitsegmentoverview)

**使用场景**　在跳转前后将播放光标对应回原谱位置。

**可以获得什么**　用区间在原谱和演奏上的起点及长度换算位置。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfVisitSegmentOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::uint64_t sourceStartTick` | — |
| `std::uint64_t performanceStartTick` | — |
| `std::uint64_t durationTicks` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L200)

## OstfVocalFreedomOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvocalfreedomoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvocalfreedomoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvocalfreedomoverview)

**使用场景**　改变唱法时确定哪些声部允许修改歌词或旋律。

**可以获得什么**　读取声部 ID、歌词与旋律策略、候选乐句集合等已保存的允许条件。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~cpp
struct OstfVocalFreedomOverview final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string voiceId` | — |
| `std::string textPolicy` | — |
| `std::string melodyPolicy` | — |
| `std::string adherence` | — |
| `std::optional<std::string> vocalizationKind` | — |
| `std::vector<std::vector<std::string>> candidatePhraseSets` | — |

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L76)

## preflightOstfpExternalAssets

[EN](../../../../en/sdk/reference/cpp/archive.md#preflightostfpexternalassets) · [JA](../../../../ja/sdk/reference/cpp/archive.md#preflightostfpexternalassets) · [ES](../../../../es/sdk/reference/cpp/archive.md#preflightostfpexternalassets)

**使用场景**　在播放工程前核对外部素材。

**可以获得什么**　将宿主提供的素材 ID、字节数和 SHA-256 与 Manifest 核对。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

根据已验证的本地 Manifest 检查外部素材。调用方授权并提供不可变字节。诊断会阻止使用外部素材。归档、Manifest 或参数错误通过 ByteError 报告。URI 访问和文档绑定解析由单独操作处理。

~~~cpp
OstfpExternalAssetAssessment preflightOstfpExternalAssets(const OstfpStoredZipInspection& archive, const std::vector<OstfpSuppliedExternalAsset>& supplied, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes, std::uint64_t maxSuppliedBytes)
~~~

**返回值** `OstfpExternalAssetAssessment`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L309) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory) · [调用示例](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L39)

## prepareOstfpReadOnlyScore

[EN](../../../../en/sdk/reference/cpp/archive.md#prepareostfpreadonlyscore) · [JA](../../../../ja/sdk/reference/cpp/archive.md#prepareostfpreadonlyscore) · [ES](../../../../es/sdk/reference/cpp/archive.md#prepareostfpreadonlyscore)

**使用场景**　将内嵌乐谱交给只读查看器。

**可以获得什么**　核对成员与 Score 头后取得原始乐谱字节和版本系列。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

检查包成员和分数标题,然后将准确的分数字节交给一个仅阅读的托管视图。

~~~cpp
OstfpReadOnlyScore prepareOstfpReadOnlyScore(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**返回值** `OstfpReadOnlyScore`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L282) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L88)

## readOstfpBoundResource

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfpboundresource) · [JA](../../../../ja/sdk/reference/cpp/archive.md#readostfpboundresource) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfpboundresource)

**使用场景**　从文档内的本地资源 ID 找到实际素材字节。

**可以获得什么**　按文档路径、资源类型和 ID 追踪绑定。Declared 版还会检查原文档的资源声明。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

解决明确的宣言义务。召唤者从其文件包装器提供资源身份。

~~~cpp
ByteSequence readOstfpBoundResource(const OstfpStoredZipInspection& archive, std::string_view documentPath, std::string_view resourceKind, std::string_view resourceId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L318) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L307)

## readOstfpDeclaredResource

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfpdeclaredresource) · [JA](../../../../ja/sdk/reference/cpp/archive.md#readostfpdeclaredresource) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfpdeclaredresource)

**使用场景**　从文档内的本地资源 ID 找到实际素材字节。

**可以获得什么**　按文档路径、资源类型和 ID 追踪绑定。Declared 版还会检查原文档的资源声明。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

在 Score、 Production Session 或 Portable DSP 中查看链接源声明。

~~~cpp
ByteSequence readOstfpDeclaredResource(const OstfpStoredZipInspection& archive, std::string_view documentPath, std::string_view resourceKind, std::string_view resourceId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L323) · [调用示例](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L345)

## readOstfpEmbeddedAsset

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfpembeddedasset) · [JA](../../../../ja/sdk/reference/cpp/archive.md#readostfpembeddedasset) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfpembeddedasset)

**使用场景**　通过 Manifest 中的素材 ID 提取包内音频等素材。

**可以获得什么**　核对本地成员声明后取得指定素材的字节。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

通过其 Manifest ID 阅读一个嵌入资产,经过检查所有本地会员声明后。

~~~cpp
ByteSequence readOstfpEmbeddedAsset(const OstfpStoredZipInspection& archive, std::string_view assetId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L314) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L35)

## ReadOstfpRange

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfprange) · [JA](../../../../ja/sdk/reference/cpp/archive.md#readostfprange) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfprange)

**使用场景**　在大小上限内从原生宿主的文件或流读取项目。

**可以获得什么**　将所提供范围读为快照。宿主流可通过回调实现范围读取。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

将准确的比特范围复制到目的地,在短阅读或 I/O 错误中返回虚假。

~~~cpp
using ReadOstfpRange = std::function<bool(std::uint64_t offset, std::uint8_t* destination, std::size_t size)>
~~~

**使用的** [readOstfpReadOnly](archive.md#readostfpreadonly)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L26)

## readOstfpReadOnly

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfpreadonly) · [JA](../../../../ja/sdk/reference/cpp/archive.md#readostfpreadonly) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfpreadonly)

**使用场景**　在大小上限内从原生宿主的文件或流读取项目。

**可以获得什么**　将所提供范围读为快照。宿主流可通过回调实现范围读取。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

阅读来自主流的有限截图,而不会转让流的所有权。

~~~cpp
OstfpReadOnlyInspection readOstfpReadOnly(std::uint64_t byteLength, const ReadOstfpRange& read, const OstfpReadOnlyLimits& limits)
~~~

**返回值** `OstfpReadOnlyInspection`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L29) · [调用示例](../../../../../../sdk/cpp/tests/cmake_consumer/smoke.cpp#L48)

## SuppliedCoreResource

[EN](../../../../en/sdk/reference/cpp/archive.md#suppliedcoreresource) · [JA](../../../../ja/sdk/reference/cpp/archive.md#suppliedcoreresource) · [ES](../../../../es/sdk/reference/cpp/archive.md#suppliedcoreresource)

**使用场景**　按 ID 检查收到的文件是否匹配独立 Core 资源。

**可以获得什么**　读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

独立歌曲文件和宿主选定文件各自的实测标识。

~~~cpp
struct SuppliedCoreResource final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::string resourceId` | — |
| `std::string kind` | — |
| `std::string uri` | — |
| `std::optional<std::string> declaredSha256` | — |
| `ArtifactIdentity scoreIdentity` | — |
| `ArtifactIdentity identity` | — |

**使用的** [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource)

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L328)

## verifyCandidateCompanionScorePins

[EN](../../../../en/sdk/reference/cpp/archive.md#verifycandidatecompanionscorepins) · [JA](../../../../ja/sdk/reference/cpp/archive.md#verifycandidatecompanionscorepins) · [ES](../../../../es/sdk/reference/cpp/archive.md#verifycandidatecompanionscorepins)

**使用场景**　检查附属文档是否仍绑定着旧版乐谱。

**可以获得什么**　核对受支持 Production、Expression、DSP、Prepared Session 文档中的 Score 引用。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

检查候选人生产、表达、DSP和准备分布式会议分数点。

~~~cpp
void verifyCandidateCompanionScorePins(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**返回值** `void`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L278) · [调用示例](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L357)

## verifyOstfpManifestMembers

[EN](../../../../en/sdk/reference/cpp/archive.md#verifyostfpmanifestmembers) · [JA](../../../../ja/sdk/reference/cpp/archive.md#verifyostfpmanifestmembers) · [ES](../../../../es/sdk/reference/cpp/archive.md#verifyostfpmanifestmembers)

**使用场景**　提取或复用前核对 Manifest 声明与实际文件。

**可以获得什么**　根据成员与声明的核对结果读取乐谱或显式绑定的资源。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查主机编码的本地声明的完整性和字符号身份。

~~~cpp
ByteSequence verifyOstfpManifestMembers(const OstfpStoredZipInspection& archive, const DecodeOstfpManifest& decode, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L51) · [调用示例](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L105)
