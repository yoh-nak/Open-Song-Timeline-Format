<a id="rust--preview-api"></a>
# Rust API（预览）

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/rust/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/rust/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/rust/README.md)



[所有 SDK 编程语言](../../../../../../sdk/reference/README.zh.md)

在预览中公布的声明和会员。每个功能的响应范围可以通过原始SDK的手册查看。

[Rust · preview 手册](../../rust/README.md)

[OSTF 全景图](../../../../../OVERVIEW.zh.md) · [按规范领域查找](#by-area)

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

| 目标 | 首先调用的 API |
|---|---|
| 显示所选乐段的演奏时长。 | [elapsed_score_seconds](score.md#elapsed_score_seconds) |
| 用 Rust 打开乐谱并列出曲式与各轨音符。 | [inspect_score_overview](score.md#inspect_score_overview) |
| 查看有反复和跳转的歌曲中各小节的演奏顺序。 | [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) |
| 提取或复用前核对 Manifest 声明与实际文件。 | [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) |

<a id="分野別の全項目--all-entries-by-topic"></a>
### 按主题列出所有条目

- [打开工程并解析资源](archive.md) (17)
- [读取乐谱、音符、时间与编辑历史](score.md) (22)
- [保留原始字节并查看诊断](bytes.md) (3)

<a id="by-area"></a>
## 按领域

您可以在 API 处理的文件和相互操作合同中查找。各个主题,如转换等,各个主题都将被列入。

### Core

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#core)

- [elapsed_sample_frames](score.md#elapsed_sample_frames)
- [elapsed_score_seconds](score.md#elapsed_score_seconds)
- [inspect_score_overview](score.md#inspect_score_overview)
- [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route)
- [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource)
- [OstfpPreparedSegment](archive.md#ostfppreparedsegment)
- [OstfpPreparedVisit](archive.md#ostfppreparedvisit)
- [SampleFrameFraction](score.md#sampleframefraction)
- [ScoreClipOverview](score.md#scoreclipoverview)
- [ScoreKeyChangeOverview](score.md#scorekeychangeoverview)
- [ScoreKeyOverview](score.md#scorekeyoverview)
- [ScoreKeyState](score.md#scorekeystate)
- [ScoreMeterOverview](score.md#scoremeteroverview)
- [ScoreNoteOverview](score.md#scorenoteoverview)
- [ScoreNoteTarget](score.md#scorenotetarget)
- [ScoreOverview](score.md#scoreoverview)
- [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute)
- [ScoreSectionOverview](score.md#scoresectionoverview)
- [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview)
- [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget)
- [ScoreTempoOverview](score.md#scoretempooverview)
- [ScoreTrackOverview](score.md#scoretrackoverview)
- [ScoreVisitPart](score.md#scorevisitpart)
- [SuppliedCoreResource](score.md#suppliedcoreresource)

### OSTFP

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#project)

- [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json)
- [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings)
- [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)
- [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip)
- [inspect_ostfp_zip](archive.md#inspect_ostfp_zip)
- [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32)
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection)
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration)
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection)
- [OstfpPreparedSegment](archive.md#ostfppreparedsegment)
- [OstfpPreparedVisit](archive.md#ostfppreparedvisit)
- [OstfpStoredMember](archive.md#ostfpstoredmember)
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection)
- [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings)
- [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members)

<a id="distributed-session"></a>
### 分布式会议

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#session)

- [OstfpPreparedRoute](archive.md#ostfppreparedroute)
- [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails)

<a id="sdk-utilities"></a>
### SDK 通用功能

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#sdk)

- [ByteError](bytes.md#byteerror)
- [ByteSequence](bytes.md#bytesequence)
- [sha256](bytes.md#sha256)


<a id="公開名一覧--az"></a>
## 公开名称索引

- [ByteError](bytes.md#byteerror) — 按读取失败原因分别处理错误。
- [ByteSequence](bytes.md#bytesequence) — 检查或编辑文档时保留原始字节。
- [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) — 从 ZIP 的 Manifest 找到乐谱与素材。
- [elapsed_sample_frames](score.md#elapsed_sample_frames) — 将乐谱区间换算为缓冲区长度。
- [elapsed_score_seconds](score.md#elapsed_score_seconds) — 显示所选乐段的演奏时长。
- [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) — 提取或复用前核对 Manifest 声明与实际文件。
- [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) — 在文件类型识别阶段检查 OSTFP 的起始布局。
- [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) — 读取 ZIP 中的乐谱和素材，并核对文件头与数据。
- [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) — 读取 ZIP 中的乐谱和素材，并核对文件头与数据。
- [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) — 读取 ZIP 中的乐谱和素材，并核对文件头与数据。
- [inspect_score_overview](score.md#inspect_score_overview) — 用 Rust 打开乐谱并列出曲式与各轨音符。
- [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) — 查看有反复和跳转的歌曲中各小节的演奏顺序。
- [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) — 按 ID 检查收到的文件是否匹配独立 Core 资源
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection) — 从 ZIP 的 Manifest 找到乐谱与素材。
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) — 查找 ZIP 中某个文件的位置和大小。
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection) — 在文件类型识别阶段检查 OSTFP 的起始布局。
- [OstfpPreparedRoute](archive.md#ostfppreparedroute) — 准备会话时选择演奏路径。
- [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails) — 准备会话时选择演奏路径。
- [OstfpPreparedSegment](archive.md#ostfppreparedsegment) — 在跳转前后将播放光标对应回原谱位置。
- [OstfpPreparedVisit](archive.md#ostfppreparedvisit) — 同一小节经过两次时，识别当前是哪一次。
- [OstfpStoredMember](archive.md#ostfpstoredmember) — 查找 ZIP 中某个文件的位置和大小。
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) — 读取 ZIP 中的乐谱和素材，并核对文件头与数据。
- [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings) — 提取或复用前核对 Manifest 声明与实际文件。
- [SampleFrameFraction](score.md#sampleframefraction) — 将乐谱区间换算为缓冲区长度。
- [ScoreClipOverview](score.md#scoreclipoverview) — 在编曲界面放置片段并列出其中音符。
- [ScoreKeyChangeOverview](score.md#scorekeychangeoverview) — 在时间线显示歌曲中途的转调。
- [ScoreKeyOverview](score.md#scorekeyoverview) — 查看歌曲的调性是否已确定。
- [ScoreKeyState](score.md#scorekeystate) — 查看歌曲的调性是否已确定。
- [ScoreMeterOverview](score.md#scoremeteroverview) — 随拍号变化绘制拍和小节参考线。
- [ScoreNoteOverview](score.md#scorenoteoverview) — 分别在钢琴卷帘与打击乐轨上绘制音符。
- [ScoreNoteTarget](score.md#scorenotetarget) — 分别在钢琴卷帘与打击乐轨上绘制音符。
- [ScoreOverview](score.md#scoreoverview) — 用 Rust 打开乐谱并列出曲式与各轨音符。
- [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute) — 查看有反复和跳转的歌曲中各小节的演奏顺序。
- [ScoreSectionOverview](score.md#scoresectionoverview) — 在时间线上显示前奏、副歌等区段。
- [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview) — 区分歌词、声部等专用轨道和普通音符轨道。
- [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget) — 区分歌词、声部等专用轨道和普通音符轨道。
- [ScoreTempoOverview](score.md#scoretempooverview) — 在速度轨上放置速度切换点。
- [ScoreTrackOverview](score.md#scoretrackoverview) — 从轨道列表中查找某个声部所属的片段。
- [ScoreVisitPart](score.md#scorevisitpart) — 检查仅在第二遍反复时更改演奏指令的声部。
- [sha256](bytes.md#sha256) — 在 Rust 中计算摘要以核对原始素材。
- [SuppliedCoreResource](score.md#suppliedcoreresource) — 按 ID 检查收到的文件是否匹配独立 Core 资源
- [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members) — 提取或复用前核对 Manifest 声明与实际文件。
