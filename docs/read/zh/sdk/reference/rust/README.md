<a id="rust--preview-api"></a>
# Rust API（预览）

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/rust/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/rust/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/rust/README.md)



[所有 SDK 编程语言](../../../../../../sdk/reference/README.zh.md)

在预览中公布的声明和会员。每个功能的响应范围可以通过原始SDK的手册查看。

[Rust · preview 手册](../../rust/README.md)

[OSTF 全景图](../../../../../OVERVIEW.zh.md) · [按规范领域查找](#by-area) · [A–Z](#公開名一覧--az)

<a id="coreとvalidationから呼び出す"></a>
## 从 Core 和 Validation 导入

| 导入路径 | 操作 |
| --- | --- |
| `ostf_sdk_development::core` | 保留原始字节，读取 Core 和 OSTFP，计算时间 |
| `ostf_sdk_development::validation` | 核验清单绑定、ZIP 成员和显式提供的资源 |

函数和类型仍可从 crate 根模块导入。此示例使用 Core 保留乐曲数据和录音的原始字节，再用 Validation 按资源 ID 核验。 [资源检查参数与诊断](score.md#inspect_supplied_core_resource)

~~~rust
use ostf_sdk_development::{
    core::ByteSequence,
    validation::{inspect_supplied_core_resource, ByteError, SuppliedCoreResource},
};

fn check_take(score: &[u8], wav: &[u8], max_bytes: u64) -> Result<SuppliedCoreResource, ByteError> {
    let score = ByteSequence::capture(score, max_bytes)?;
    let recording = ByteSequence::capture(wav, max_bytes)?;
    inspect_supplied_core_resource(&score, "daybreak.preview", &recording)
}
~~~

<a id="原本の範囲をコピーする--copy-a-bounded-range"></a>
## 复制有限范围

~~~rust
use ostf_sdk_development::{ByteError, ByteSequence};

fn main() -> Result<(), ByteError> {
    let source = ByteSequence::capture(&[60, 64, 67], 3)?;
    assert_eq!(source.copy_range(1, 2, 2)?, vec![64, 67]);
    Ok(())
}
~~~

源版 `sdk/rust` 将其指定为 Cargo 的 Path 依赖。`?` 将上限和范围的错误返回呼叫器。[ByteSequence](bytes.md#bytesequence)

<a id="目的から探す--by-task"></a>
## 按用途查找

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [elapsed_score_seconds](score.md#elapsed_score_seconds) | 显示所选乐段的演奏时长。 | 返回两个乐谱 tick 之间的秒数，并计入速度变化。在 480 PPQ 下，一拍 120 BPM 加一拍 60 BPM 共 1.5 秒。 |
| [inspect_score_overview](score.md#inspect_score_overview) | 用 Rust 打开乐谱并列出曲式与各轨音符。 | 利用曲名、PPQ、速度、拍号、区段、轨道和片段概要构建视图。 |
| [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) | 提取或复用前核对 Manifest 声明与实际文件。 | 根据成员与声明的核对结果读取乐谱或显式绑定的资源。 |

<a id="分野別の全項目--all-entries-by-topic"></a>
### 按主题列出所有条目

| 主题 | API |
|---|---|
| [打开工程并解析资源](archive.md) | 20 |
| [读取乐谱、音符、时间与编辑历史](score.md) | 22 |
| [保留原始字节并查看诊断](bytes.md) | 3 |


<a id="by-area"></a>
## 按领域

您可以在 API 处理的文件和相互操作合同中查找。各个主题,如转换等,各个主题都将被列入。

### Core

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#core)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [elapsed_sample_frames](score.md#elapsed_sample_frames) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [elapsed_score_seconds](score.md#elapsed_score_seconds) | 显示所选乐段的演奏时长。 | 返回两个乐谱 tick 之间的秒数，并计入速度变化。在 480 PPQ 下，一拍 120 BPM 加一拍 60 BPM 共 1.5 秒。 |
| [inspect_score_overview](score.md#inspect_score_overview) | 用 Rust 打开乐谱并列出曲式与各轨音符。 | 利用曲名、PPQ、速度、拍号、区段、轨道和片段概要构建视图。 |
| [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [OstfpPreparedSegment](archive.md#ostfppreparedsegment) | 在跳转前后将播放光标对应回原谱位置。 | 用区间在原谱和演奏上的起点及长度换算位置。 |
| [OstfpPreparedVisit](archive.md#ostfppreparedvisit) | 同一小节经过两次时，识别当前是哪一次。 | 根据 Visit ID 判断演奏顺序中的当前通次。 |
| [SampleFrameFraction](score.md#sampleframefraction) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [ScoreClipOverview](score.md#scoreclipoverview) | 在编曲界面放置片段并列出其中音符。 | 查看片段标识、起点、长度及所含音符。 |
| [ScoreKeyChangeOverview](score.md#scorekeychangeoverview) | 在时间线显示歌曲中途的转调。 | 查看各变更位置与从该处生效的调。 |
| [ScoreKeyOverview](score.md#scorekeyoverview) | 查看歌曲的调性是否已确定。 | 区分显式声明的状态，使用已提供的主音和调式。 |
| [ScoreKeyState](score.md#scorekeystate) | 查看歌曲的调性是否已确定。 | 区分显式声明的状态，使用已提供的主音和调式。 |
| [ScoreMeterOverview](score.md#scoremeteroverview) | 随拍号变化绘制拍和小节参考线。 | 取得生效位置及拍号的分子和分母。 |
| [ScoreNoteOverview](score.md#scorenoteoverview) | 分别在钢琴卷帘与打击乐轨上绘制音符。 | 读取音符位置、时长和发音目标，区分音高与打击乐声音槽。 |
| [ScoreNoteTarget](score.md#scorenotetarget) | 分别在钢琴卷帘与打击乐轨上绘制音符。 | 读取音符位置、时长和发音目标，区分音高与打击乐声音槽。 |
| [ScoreOverview](score.md#scoreoverview) | 用 Rust 打开乐谱并列出曲式与各轨音符。 | 利用曲名、PPQ、速度、拍号、区段、轨道和片段概要构建视图。 |
| [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [ScoreSectionOverview](score.md#scoresectionoverview) | 在时间线上显示前奏、副歌等区段。 | 按区段 ID、名称、起点和长度确定标签及范围。 |
| [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview) | 区分歌词、声部等专用轨道和普通音符轨道。 | 识别专用轨道类型以及它引用的文档、声部或轨道。 |
| [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget) | 区分歌词、声部等专用轨道和普通音符轨道。 | 识别专用轨道类型以及它引用的文档、声部或轨道。 |
| [ScoreTempoOverview](score.md#scoretempooverview) | 在速度轨上放置速度切换点。 | 读取生效 tick 和从该处起的 BPM。 |
| [ScoreTrackOverview](score.md#scoretrackoverview) | 从轨道列表中查找某个声部所属的片段。 | 一并读取轨道 ID、名称及所属片段。 |
| [ScoreVisitPart](score.md#scorevisitpart) | 检查仅在第二遍反复时更改演奏指令的声部。 | 读取该 Visit 的目标轨道、演奏方式、已指定的角色及被替代的指令。 |
| [SuppliedCoreResource](score.md#suppliedcoreresource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |

### OSTFP

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#project)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) | 提取或复用前核对 Manifest 声明与实际文件。 | 根据成员与声明的核对结果读取乐谱或显式绑定的资源。 |
| [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | 区分必需素材错误与可选素材缺失 | 获取原始归档标识、诊断及尚未解析的可选素材 ID。 |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | 定位外部素材核对失败 | 获取诊断代码、目标 ID、JSON Pointer 和原因。 |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | 查找 ZIP 中某个文件的位置和大小。 | 按路径识别成员，以便读取或与声明比对。 |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [OstfpPreparedSegment](archive.md#ostfppreparedsegment) | 在跳转前后将播放光标对应回原谱位置。 | 用区间在原谱和演奏上的起点及长度换算位置。 |
| [OstfpPreparedVisit](archive.md#ostfppreparedvisit) | 同一小节经过两次时，识别当前是哪一次。 | 根据 Visit ID 判断演奏顺序中的当前通次。 |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | 查找 ZIP 中某个文件的位置和大小。 | 按路径识别成员，以便读取或与声明比对。 |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings) | 提取或复用前核对 Manifest 声明与实际文件。 | 根据成员与声明的核对结果读取乐谱或显式绑定的资源。 |
| [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets) | 在播放工程前核对外部素材 | 将宿主提供的素材 ID、字节数和 SHA-256 与 Manifest 核对。 |
| [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members) | 提取或复用前核对 Manifest 声明与实际文件。 | 根据成员与声明的核对结果读取乐谱或显式绑定的资源。 |

<a id="distributed-session"></a>
### 分布式会议

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#session)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [OstfpPreparedRoute](archive.md#ostfppreparedroute) | 准备会话时选择演奏路径。 | 读取已保存的路径声明，为确定起始位置和路径提供依据。 |
| [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails) | 准备会话时选择演奏路径。 | 读取已保存的路径声明，为确定起始位置和路径提供依据。 |

<a id="sdk-utilities"></a>
### SDK 通用功能

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#sdk)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [ByteError](bytes.md#byteerror) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |
| [ByteSequence](bytes.md#bytesequence) | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 |
| [sha256](bytes.md#sha256) | 在 Rust 中计算摘要以核对原始素材。 | 取得 32 字节的 SHA-256 摘要，与已知摘要比较。 |

<a id="公開名一覧--az"></a>
## 公开名称索引

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [ByteError](bytes.md#byteerror) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |
| [ByteSequence](bytes.md#bytesequence) | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 |
| [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [elapsed_sample_frames](score.md#elapsed_sample_frames) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [elapsed_score_seconds](score.md#elapsed_score_seconds) | 显示所选乐段的演奏时长。 | 返回两个乐谱 tick 之间的秒数，并计入速度变化。在 480 PPQ 下，一拍 120 BPM 加一拍 60 BPM 共 1.5 秒。 |
| [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) | 提取或复用前核对 Manifest 声明与实际文件。 | 根据成员与声明的核对结果读取乐谱或显式绑定的资源。 |
| [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [inspect_score_overview](score.md#inspect_score_overview) | 用 Rust 打开乐谱并列出曲式与各轨音符。 | 利用曲名、PPQ、速度、拍号、区段、轨道和片段概要构建视图。 |
| [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | 区分必需素材错误与可选素材缺失 | 获取原始归档标识、诊断及尚未解析的可选素材 ID。 |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | 定位外部素材核对失败 | 获取诊断代码、目标 ID、JSON Pointer 和原因。 |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | 从 ZIP 的 Manifest 找到乐谱与素材。 | 使用严格解析的声明核对包成员与资源绑定。 |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | 查找 ZIP 中某个文件的位置和大小。 | 按路径识别成员，以便读取或与声明比对。 |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [OstfpPreparedRoute](archive.md#ostfppreparedroute) | 准备会话时选择演奏路径。 | 读取已保存的路径声明，为确定起始位置和路径提供依据。 |
| [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails) | 准备会话时选择演奏路径。 | 读取已保存的路径声明，为确定起始位置和路径提供依据。 |
| [OstfpPreparedSegment](archive.md#ostfppreparedsegment) | 在跳转前后将播放光标对应回原谱位置。 | 用区间在原谱和演奏上的起点及长度换算位置。 |
| [OstfpPreparedVisit](archive.md#ostfppreparedvisit) | 同一小节经过两次时，识别当前是哪一次。 | 根据 Visit ID 判断演奏顺序中的当前通次。 |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | 查找 ZIP 中某个文件的位置和大小。 | 按路径识别成员，以便读取或与声明比对。 |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | 读取 ZIP 中的乐谱和素材，并核对文件头与数据。 | 按归档类型选择 ZIP32 存储、ZIP32 Deflate 或受支持的 ZIP64 入口，取得已检查的成员。 |
| [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings) | 提取或复用前核对 Manifest 声明与实际文件。 | 根据成员与声明的核对结果读取乐谱或显式绑定的资源。 |
| [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets) | 在播放工程前核对外部素材 | 将宿主提供的素材 ID、字节数和 SHA-256 与 Manifest 核对。 |
| [SampleFrameFraction](score.md#sampleframefraction) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [ScoreClipOverview](score.md#scoreclipoverview) | 在编曲界面放置片段并列出其中音符。 | 查看片段标识、起点、长度及所含音符。 |
| [ScoreKeyChangeOverview](score.md#scorekeychangeoverview) | 在时间线显示歌曲中途的转调。 | 查看各变更位置与从该处生效的调。 |
| [ScoreKeyOverview](score.md#scorekeyoverview) | 查看歌曲的调性是否已确定。 | 区分显式声明的状态，使用已提供的主音和调式。 |
| [ScoreKeyState](score.md#scorekeystate) | 查看歌曲的调性是否已确定。 | 区分显式声明的状态，使用已提供的主音和调式。 |
| [ScoreMeterOverview](score.md#scoremeteroverview) | 随拍号变化绘制拍和小节参考线。 | 取得生效位置及拍号的分子和分母。 |
| [ScoreNoteOverview](score.md#scorenoteoverview) | 分别在钢琴卷帘与打击乐轨上绘制音符。 | 读取音符位置、时长和发音目标，区分音高与打击乐声音槽。 |
| [ScoreNoteTarget](score.md#scorenotetarget) | 分别在钢琴卷帘与打击乐轨上绘制音符。 | 读取音符位置、时长和发音目标，区分音高与打击乐声音槽。 |
| [ScoreOverview](score.md#scoreoverview) | 用 Rust 打开乐谱并列出曲式与各轨音符。 | 利用曲名、PPQ、速度、拍号、区段、轨道和片段概要构建视图。 |
| [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [ScoreSectionOverview](score.md#scoresectionoverview) | 在时间线上显示前奏、副歌等区段。 | 按区段 ID、名称、起点和长度确定标签及范围。 |
| [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview) | 区分歌词、声部等专用轨道和普通音符轨道。 | 识别专用轨道类型以及它引用的文档、声部或轨道。 |
| [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget) | 区分歌词、声部等专用轨道和普通音符轨道。 | 识别专用轨道类型以及它引用的文档、声部或轨道。 |
| [ScoreTempoOverview](score.md#scoretempooverview) | 在速度轨上放置速度切换点。 | 读取生效 tick 和从该处起的 BPM。 |
| [ScoreTrackOverview](score.md#scoretrackoverview) | 从轨道列表中查找某个声部所属的片段。 | 一并读取轨道 ID、名称及所属片段。 |
| [ScoreVisitPart](score.md#scorevisitpart) | 检查仅在第二遍反复时更改演奏指令的声部。 | 读取该 Visit 的目标轨道、演奏方式、已指定的角色及被替代的指令。 |
| [sha256](bytes.md#sha256) | 在 Rust 中计算摘要以核对原始素材。 | 取得 32 字节的 SHA-256 摘要，与已知摘要比较。 |
| [SuppliedCoreResource](score.md#suppliedcoreresource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members) | 提取或复用前核对 Manifest 声明与实际文件。 | 根据成员与声明的核对结果读取乐谱或显式绑定的资源。 |
