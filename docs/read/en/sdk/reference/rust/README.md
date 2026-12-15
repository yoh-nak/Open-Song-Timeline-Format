# Rust · preview API

[![English](../../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/rust/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/rust/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/rust/README.md)



[All SDK bindings](../../../../../../sdk/reference/README.md)

Publications and members are published in the Preview. The range of responses for each feature can be checked in the manual of the native SDK.

[Rust · preview manual](../../rust/README.md)

[OSTF ecosystem map](../../../../../OVERVIEW.md) · [Browse by area](#by-area) · [A–Z](#公開名一覧--az)

<a id="coreとvalidationから呼び出す"></a>
## Import from Core and Validation

| Import path | Operations |
| --- | --- |
| `ostf_sdk_development::core` | Retain original bytes, read Core and OSTFP and calculate time |
| `ostf_sdk_development::validation` | Verify Manifest bindings, ZIP members and explicitly supplied resources |

The functions and types can still be imported from the crate root. This example uses Core to retain the original score and recording bytes and Validation to check them for a specified resource ID. [Resource check arguments and diagnostics](score.md#inspect_supplied_core_resource)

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

| API | When to use | What you get |
|---|---|---|
| [elapsed_score_seconds](score.md#elapsed_score_seconds) | Show a selected passage’s playing time. | Display the seconds elapsed between two score ticks, including tempo changes. At 480 PPQ, one beat at 120 BPM plus one at 60 BPM lasts 1.5 seconds. |
| [inspect_score_overview](score.md#inspect_score_overview) | List a song's structure and track notes in Rust. | Build a view from the title, PPQ, tempo, meter, sections, tracks and clips. |
| [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) | Find the order of bars when a song repeats or jumps. | Map score positions to playback order using the Visits and intervals in the saved finite plan. |
| [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) | Compare Manifest declarations with actual files before extraction or reuse. | Use verified member bindings to access the score or explicitly bound resources. |

<a id="分野別の全項目--all-entries-by-topic"></a>
### All entries by topic

| Topic | API |
|---|---|
| [Open packages and resolve resources](archive.md) | 20 |
| [Read scores, notes, timing and history](score.md) | 22 |
| [Retain bytes and inspect diagnostics](bytes.md) | 3 |


## By area

You can find in the documents and interoperability contracts that the API deals with. A number of subjects involving the conversion are published in each.

### Core

[See this area on the map](../../../../../OVERVIEW.md#core)

| API | When to use | What you get |
|---|---|---|
| [elapsed_sample_frames](score.md#elapsed_sample_frames) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [elapsed_score_seconds](score.md#elapsed_score_seconds) | Show a selected passage’s playing time. | Display the seconds elapsed between two score ticks, including tempo changes. At 480 PPQ, one beat at 120 BPM plus one at 60 BPM lasts 1.5 seconds. |
| [inspect_score_overview](score.md#inspect_score_overview) | List a song's structure and track notes in Rust. | Build a view from the title, PPQ, tempo, meter, sections, tracks and clips. |
| [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) | Find the order of bars when a song repeats or jumps. | Map score positions to playback order using the Visits and intervals in the saved finite plan. |
| [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |
| [OstfpPreparedSegment](archive.md#ostfppreparedsegment) | Map the playback cursor to the score around a jump. | Convert positions using the interval's score start, playback start and length. |
| [OstfpPreparedVisit](archive.md#ostfppreparedvisit) | Identify the current pass when playback visits a bar twice. | Use the Visit ID to distinguish the occurrence in playback order. |
| [SampleFrameFraction](score.md#sampleframefraction) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [ScoreClipOverview](score.md#scoreclipoverview) | Place a clip in an arrangement view and list its notes. | Read the clip ID, start, length and contained notes. |
| [ScoreKeyChangeOverview](score.md#scorekeychangeoverview) | Show mid-song key changes on a timeline. | Follow each change position and the key effective there. |
| [ScoreKeyOverview](score.md#scorekeyoverview) | Check how firmly a song's key is specified. | Distinguish the declared states and use any supplied tonic and mode. |
| [ScoreKeyState](score.md#scorekeystate) | Check how firmly a song's key is specified. | Distinguish the declared states and use any supplied tonic and mode. |
| [ScoreMeterOverview](score.md#scoremeteroverview) | Draw beat and bar guides across meter changes. | Read the effective position and the time signature's numerator and denominator. |
| [ScoreNoteOverview](score.md#scorenoteoverview) | Draw pitched notes and drum hits on different lanes. | Read each note's position, duration and destination as a pitch or sound slot. |
| [ScoreNoteTarget](score.md#scorenotetarget) | Draw pitched notes and drum hits on different lanes. | Read each note's position, duration and destination as a pitch or sound slot. |
| [ScoreOverview](score.md#scoreoverview) | List a song's structure and track notes in Rust. | Build a view from the title, PPQ, tempo, meter, sections, tracks and clips. |
| [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute) | Find the order of bars when a song repeats or jumps. | Map score positions to playback order using the Visits and intervals in the saved finite plan. |
| [ScoreSectionOverview](score.md#scoresectionoverview) | Display song sections such as an intro or chorus on the timeline. | Use the section ID, name, start and length to position its label and range. |
| [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview) | Distinguish lyrics and voice tracks from ordinary note tracks. | Identify the specialized track type and its referenced document, voice or track. |
| [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget) | Distinguish lyrics and voice tracks from ordinary note tracks. | Identify the specialized track type and its referenced document, voice or track. |
| [ScoreTempoOverview](score.md#scoretempooverview) | Place tempo changes on a tempo track. | Read the starting tick and BPM effective from that position. |
| [ScoreTrackOverview](score.md#scoretrackoverview) | Find the clips belonging to one part in the track list. | Read the track ID, name and associated clips together. |
| [ScoreVisitPart](score.md#scorevisitpart) | Inspect a part that changes playing instructions on the second pass. | Read the target track, playing method, declared role and overridden directions for that Visit. |
| [SuppliedCoreResource](score.md#suppliedcoreresource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |

### OSTFP

[See this area on the map](../../../../../OVERVIEW.md#project)

| API | When to use | What you get |
|---|---|---|
| [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) | Compare Manifest declarations with actual files before extraction or reuse. | Use verified member bindings to access the score or explicitly bound resources. |
| [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | Distinguish required asset failures from missing optional assets | Read the source archive identity, diagnostics and unresolved optional asset IDs. |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | Locate an external asset verification failure | Read the diagnostic code, target ID, JSON Pointer and cause. |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | Locate one member in a ZIP and inspect its size. | Identify the member by path for reading or comparison with its declaration. |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [OstfpPreparedSegment](archive.md#ostfppreparedsegment) | Map the playback cursor to the score around a jump. | Convert positions using the interval's score start, playback start and length. |
| [OstfpPreparedVisit](archive.md#ostfppreparedvisit) | Identify the current pass when playback visits a bar twice. | Use the Visit ID to distinguish the occurrence in playback order. |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | Locate one member in a ZIP and inspect its size. | Identify the member by path for reading or comparison with its declaration. |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings) | Compare Manifest declarations with actual files before extraction or reuse. | Use verified member bindings to access the score or explicitly bound resources. |
| [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets) | Check external assets before playing the project | Check the host-supplied asset ID, byte length and SHA-256 against the Manifest. |
| [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members) | Compare Manifest declarations with actual files before extraction or reuse. | Use verified member bindings to access the score or explicitly bound resources. |

### Distributed Session

[See this area on the map](../../../../../OVERVIEW.md#session)

| API | When to use | What you get |
|---|---|---|
| [OstfpPreparedRoute](archive.md#ostfppreparedroute) | Choose a playback route while preparing a session. | Consult the saved route declarations to determine the start position and route. |
| [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails) | Choose a playback route while preparing a session. | Consult the saved route declarations to determine the start position and route. |

### SDK utilities

[See this area on the map](../../../../../OVERVIEW.md#sdk)

| API | When to use | What you get |
|---|---|---|
| [ByteError](bytes.md#byteerror) | Handle read errors according to their cause. | Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry. |
| [ByteSequence](bytes.md#bytesequence) | Keep the original bytes while inspecting or editing a document. | Retain the bytes within the specified limit and read ranges from them later. |
| [sha256](bytes.md#sha256) | Compute a digest in Rust to compare original asset bytes. | Get the 32-byte SHA-256 digest and compare it with a known digest. |

<a id="公開名一覧--az"></a>
## All public names (A–Z)

| API | When to use | What you get |
|---|---|---|
| [ByteError](bytes.md#byteerror) | Handle read errors according to their cause. | Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry. |
| [ByteSequence](bytes.md#bytesequence) | Keep the original bytes while inspecting or editing a document. | Retain the bytes within the specified limit and read ranges from them later. |
| [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [elapsed_sample_frames](score.md#elapsed_sample_frames) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [elapsed_score_seconds](score.md#elapsed_score_seconds) | Show a selected passage’s playing time. | Display the seconds elapsed between two score ticks, including tempo changes. At 480 PPQ, one beat at 120 BPM plus one at 60 BPM lasts 1.5 seconds. |
| [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) | Compare Manifest declarations with actual files before extraction or reuse. | Use verified member bindings to access the score or explicitly bound resources. |
| [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspect_score_overview](score.md#inspect_score_overview) | List a song's structure and track notes in Rust. | Build a view from the title, PPQ, tempo, meter, sections, tracks and clips. |
| [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route) | Find the order of bars when a song repeats or jumps. | Map score positions to playback order using the Visits and intervals in the saved finite plan. |
| [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | Distinguish required asset failures from missing optional assets | Read the source archive identity, diagnostics and unresolved optional asset IDs. |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | Locate an external asset verification failure | Read the diagnostic code, target ID, JSON Pointer and cause. |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | Locate one member in a ZIP and inspect its size. | Identify the member by path for reading or comparison with its declaration. |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [OstfpPreparedRoute](archive.md#ostfppreparedroute) | Choose a playback route while preparing a session. | Consult the saved route declarations to determine the start position and route. |
| [OstfpPreparedRouteDetails](archive.md#ostfppreparedroutedetails) | Choose a playback route while preparing a session. | Consult the saved route declarations to determine the start position and route. |
| [OstfpPreparedSegment](archive.md#ostfppreparedsegment) | Map the playback cursor to the score around a jump. | Convert positions using the interval's score start, playback start and length. |
| [OstfpPreparedVisit](archive.md#ostfppreparedvisit) | Identify the current pass when playback visits a bar twice. | Use the Visit ID to distinguish the occurrence in playback order. |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | Locate one member in a ZIP and inspect its size. | Identify the member by path for reading or comparison with its declaration. |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [OstfpVerifiedBindings](archive.md#ostfpverifiedbindings) | Compare Manifest declarations with actual files before extraction or reuse. | Use verified member bindings to access the score or explicitly bound resources. |
| [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets) | Check external assets before playing the project | Check the host-supplied asset ID, byte length and SHA-256 against the Manifest. |
| [SampleFrameFraction](score.md#sampleframefraction) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [ScoreClipOverview](score.md#scoreclipoverview) | Place a clip in an arrangement view and list its notes. | Read the clip ID, start, length and contained notes. |
| [ScoreKeyChangeOverview](score.md#scorekeychangeoverview) | Show mid-song key changes on a timeline. | Follow each change position and the key effective there. |
| [ScoreKeyOverview](score.md#scorekeyoverview) | Check how firmly a song's key is specified. | Distinguish the declared states and use any supplied tonic and mode. |
| [ScoreKeyState](score.md#scorekeystate) | Check how firmly a song's key is specified. | Distinguish the declared states and use any supplied tonic and mode. |
| [ScoreMeterOverview](score.md#scoremeteroverview) | Draw beat and bar guides across meter changes. | Read the effective position and the time signature's numerator and denominator. |
| [ScoreNoteOverview](score.md#scorenoteoverview) | Draw pitched notes and drum hits on different lanes. | Read each note's position, duration and destination as a pitch or sound slot. |
| [ScoreNoteTarget](score.md#scorenotetarget) | Draw pitched notes and drum hits on different lanes. | Read each note's position, duration and destination as a pitch or sound slot. |
| [ScoreOverview](score.md#scoreoverview) | List a song's structure and track notes in Rust. | Build a view from the title, PPQ, tempo, meter, sections, tracks and clips. |
| [ScorePerformancePlanRoute](score.md#scoreperformanceplanroute) | Find the order of bars when a song repeats or jumps. | Map score positions to playback order using the Visits and intervals in the saved finite plan. |
| [ScoreSectionOverview](score.md#scoresectionoverview) | Display song sections such as an intro or chorus on the timeline. | Use the section ID, name, start and length to position its label and range. |
| [ScoreSpecialTrackOverview](score.md#scorespecialtrackoverview) | Distinguish lyrics and voice tracks from ordinary note tracks. | Identify the specialized track type and its referenced document, voice or track. |
| [ScoreSpecialTrackTarget](score.md#scorespecialtracktarget) | Distinguish lyrics and voice tracks from ordinary note tracks. | Identify the specialized track type and its referenced document, voice or track. |
| [ScoreTempoOverview](score.md#scoretempooverview) | Place tempo changes on a tempo track. | Read the starting tick and BPM effective from that position. |
| [ScoreTrackOverview](score.md#scoretrackoverview) | Find the clips belonging to one part in the track list. | Read the track ID, name and associated clips together. |
| [ScoreVisitPart](score.md#scorevisitpart) | Inspect a part that changes playing instructions on the second pass. | Read the target track, playing method, declared role and overridden directions for that Visit. |
| [sha256](bytes.md#sha256) | Compute a digest in Rust to compare original asset bytes. | Get the 32-byte SHA-256 digest and compare it with a known digest. |
| [SuppliedCoreResource](score.md#suppliedcoreresource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |
| [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members) | Compare Manifest declarations with actual files before extraction or reuse. | Use verified member bindings to access the score or explicitly bound resources. |
