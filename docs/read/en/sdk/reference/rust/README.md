# Rust · preview API

[![English](../../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/rust/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/rust/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/rust/README.md)



[All SDK bindings](../../../../../../sdk/reference/README.md)

Publications and members are published in the Preview. The range of responses for each feature can be checked in the manual of the native SDK.

[Rust · preview manual](../../rust/README.md)

[OSTF ecosystem map](../../../../../OVERVIEW.md) · [Browse by area](#by-area)

<a id="原本の範囲をコピーする--copy-a-bounded-range"></a>
## Copy a bounded range

~~~rust
use ostf_sdk_development::{ByteError, ByteSequence};

fn main() -> Result<(), ByteError> {
    let source = ByteSequence::capture(&[60, 64, 67], 3)?;
    assert_eq!(source.copy_range(1, 2, 2)?, vec![64, 67]);
    Ok(())
}
~~~

The source version. `sdk/rust` Select the cargo path dependency.`?` Returns the upper limit and range error to the call.[ByteSequence](bytes.md#bytesequence)

<a id="目的から探す--by-task"></a>
## Find an API by task

| Task | Start with this API |
|---|---|
| Show a selected passage’s playing time. | [elapsed_score_seconds](score.md#elapsed_score_seconds) |
| List a song's structure and track notes in Rust. | [inspect_score_overview](score.md#inspect_score_overview) |
| Find the order of bars when a song repeats or jumps. | [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) |
| Compare Manifest declarations with actual files before extraction or reuse. | [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) |

<a id="分野別の全項目--all-entries-by-topic"></a>
### All entries by topic

- [Open packages and resolve resources](archive.md) (17)
- [Read scores, notes, timing and history](score.md) (22)
- [Retain bytes and inspect diagnostics](bytes.md) (3)

## By area

You can find in the documents and interoperability contracts that the API deals with. A number of subjects involving the conversion are published in each.

### Core

[See this area on the map](../../../../../OVERVIEW.md#core)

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

[See this area on the map](../../../../../OVERVIEW.md#project)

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

### Distributed Session

[See this area on the map](../../../../../OVERVIEW.md#session)

- [OstfpPreparedRoute](archive.md#ostfppreparedroute)
- [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails)

### SDK utilities

[See this area on the map](../../../../../OVERVIEW.md#sdk)

- [ByteError](bytes.md#byteerror)
- [ByteSequence](bytes.md#bytesequence)
- [sha256](bytes.md#sha256)


<a id="公開名一覧--az"></a>
## All public names (A–Z)

- [ByteError](bytes.md#byteerror) — Handle read errors according to their cause.
- [ByteSequence](bytes.md#bytesequence) — Keep the original bytes while inspecting or editing a document.
- [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) — Locate a score and its assets using the Manifest in a ZIP.
- [elapsed_sample_frames](score.md#elapsed_sample_frames) — Convert a score interval to a buffer length.
- [elapsed_score_seconds](score.md#elapsed_score_seconds) — Show a selected passage’s playing time.
- [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) — Compare Manifest declarations with actual files before extraction or reuse.
- [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) — Recognize the leading entries of an OSTFP archive during file detection.
- [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) — Read scores and assets from a ZIP while checking their headers against their data.
- [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) — Read scores and assets from a ZIP while checking their headers against their data.
- [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) — Read scores and assets from a ZIP while checking their headers against their data.
- [inspect_score_overview](score.md#inspect_score_overview) — List a song's structure and track notes in Rust.
- [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) — Find the order of bars when a song repeats or jumps.
- [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) — Check that a received file matches a standalone score resource by ID
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection) — Locate a score and its assets using the Manifest in a ZIP.
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) — Locate one member in a ZIP and inspect its size.
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection) — Recognize the leading entries of an OSTFP archive during file detection.
- [OstfpPreparedRoute](archive.md#ostfppreparedroute) — Choose a playback route while preparing a session.
- [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails) — Choose a playback route while preparing a session.
- [OstfpPreparedSegment](archive.md#ostfppreparedsegment) — Map the playback cursor to the score around a jump.
- [OstfpPreparedVisit](archive.md#ostfppreparedvisit) — Identify the current pass when playback visits a bar twice.
- [OstfpStoredMember](archive.md#ostfpstoredmember) — Locate one member in a ZIP and inspect its size.
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) — Read scores and assets from a ZIP while checking their headers against their data.
- [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings) — Compare Manifest declarations with actual files before extraction or reuse.
- [SampleFrameFraction](score.md#sampleframefraction) — Convert a score interval to a buffer length.
- [ScoreClipOverview](score.md#scoreclipoverview) — Place a clip in an arrangement view and list its notes.
- [ScoreKeyChangeOverview](score.md#scorekeychangeoverview) — Show mid-song key changes on a timeline.
- [ScoreKeyOverview](score.md#scorekeyoverview) — Check how firmly a song's key is specified.
- [ScoreKeyState](score.md#scorekeystate) — Check how firmly a song's key is specified.
- [ScoreMeterOverview](score.md#scoremeteroverview) — Draw beat and bar guides across meter changes.
- [ScoreNoteOverview](score.md#scorenoteoverview) — Draw pitched notes and drum hits on different lanes.
- [ScoreNoteTarget](score.md#scorenotetarget) — Draw pitched notes and drum hits on different lanes.
- [ScoreOverview](score.md#scoreoverview) — List a song's structure and track notes in Rust.
- [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute) — Find the order of bars when a song repeats or jumps.
- [ScoreSectionOverview](score.md#scoresectionoverview) — Display song sections such as an intro or chorus on the timeline.
- [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview) — Distinguish lyrics and voice tracks from ordinary note tracks.
- [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget) — Distinguish lyrics and voice tracks from ordinary note tracks.
- [ScoreTempoOverview](score.md#scoretempooverview) — Place tempo changes on a tempo track.
- [ScoreTrackOverview](score.md#scoretrackoverview) — Find the clips belonging to one part in the track list.
- [ScoreVisitPart](score.md#scorevisitpart) — Inspect a part that changes playing instructions on the second pass.
- [sha256](bytes.md#sha256) — Compute a digest in Rust to compare original asset bytes.
- [SuppliedCoreResource](score.md#suppliedcoreresource) — Check that a received file matches a standalone score resource by ID
- [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members) — Compare Manifest declarations with actual files before extraction or reuse.
