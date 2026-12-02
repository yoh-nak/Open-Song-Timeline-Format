# C++ · preview API

[![English](../../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/cpp/README.md)



[All SDK bindings](../../../../../../sdk/reference/README.md)

Publications and members are published in the Preview. The range of responses for each feature can be checked in the manual of the native SDK.

[C++ · preview manual](../../cpp/README.md)

[OSTF ecosystem map](../../../../../OVERVIEW.md) · [Browse by area](#by-area)

<a id="読み取り専用のスナップショットを作る--capture-original-bytes"></a>
## Capture original bytes

~~~cpp
#include <ostf/byte_sequence.hpp>
#include <cassert>

int main() {
    const auto original = ostf::ByteSequence::capture({60, 64, 67}, 3);
    const auto notes = original.copyRange(1, 2, 2);
    assert((notes == ostf::ByteSequence::Bytes{64, 67}));
}
~~~

`sdk/cpp/include` Please add it to the Inclusive Pass. The headers of each function can be checked on the declaration link.[ByteSequence](bytes.md#bytesequence)

<a id="目的から探す--by-task"></a>
## Find an API by task

| Task | Start with this API |
|---|---|
| Show a selected passage’s playing time. | [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) |
| Build the first timeline or chord-chart view in a C++ host. | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) |

<a id="分野別の全項目--all-entries-by-topic"></a>
### All entries by topic

- [Discover tools and propose edits](tools.md) (18)
- [Open packages and resolve resources](archive.md) (71)
- [Retain bytes and inspect diagnostics](bytes.md) (9)

## By area

You can find in the documents and interoperability contracts that the API deals with. A number of subjects involving the conversion are published in each.

### Core

[See this area on the map](../../../../../OVERVIEW.md#core)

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

[See this area on the map](../../../../../OVERVIEW.md#project)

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

### Distributed Session

[See this area on the map](../../../../../OVERVIEW.md#session)

- [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute)
- [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute)

### OSTF Tools

[See this area on the map](../../../../../OVERVIEW.md#tools)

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

### SDK utilities

[See this area on the map](../../../../../OVERVIEW.md#sdk)

- [ArtifactIdentity](bytes.md#artifactidentity)
- [ByteError](bytes.md#byteerror)
- [ByteSequence](bytes.md#bytesequence)


<a id="公開名一覧--az"></a>
## All public names (A–Z)

- [ArtifactIdentity](bytes.md#artifactidentity) — Identify the exact bytes received from another application.
- [ByteError](bytes.md#byteerror) — Handle read errors according to their cause.
- [ByteSequence](bytes.md#bytesequence) — Keep the original bytes while inspecting or editing a document.
- [classifyOstfpVersions](archive.md#classifyostfpversions) — Choose a reader for the declared score and package versions.
- [DecodeOstfpManifest](archive.md#decodeostfpmanifest) — Locate a score and its assets using the Manifest in a ZIP.
- [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) — Locate a score and its assets using the Manifest in a ZIP.
- [discovery_iid](tools.md#discovery_iid) — Discover an OSTF tool by its public interface ID.
- [DiscoveryStage](tools.md#discoverystage) — Discover an OSTF tool by its public interface ID.
- [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) — Choose a reader by inspecting the declared version first.
- [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) — Choose a reader by inspecting the declared version first.
- [InflateOstfpMember](archive.md#inflateostfpmember) — Provide a decoder for Deflate-compressed ZIP assets or documents.
- [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib) — Provide a decoder for Deflate-compressed ZIP assets or documents.
- [INoteSplitProposal](tools.md#inotesplitproposal) — Ask a VST3 tool how to subdivide selected notes.
- [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) — Choose a playback route while preparing a session.
- [inspectOstfpPrefix](archive.md#inspectostfpprefix) — Recognize the leading entries of an OSTFP archive during file detection.
- [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) — Display a project from a native host's file or stream within a size limit.
- [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) — Read scores and assets from a ZIP while checking their headers against their data.
- [inspectOstfpZip](archive.md#inspectostfpzip) — Read scores and assets from a ZIP while checking their headers against their data.
- [inspectOstfpZip](archive.md#inspectostfpzip-1) — Read scores and assets from a ZIP while checking their headers against their data.
- [inspectOstfpZip32](archive.md#inspectostfpzip32) — Read scores and assets from a ZIP while checking their headers against their data.
- [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) — Build the first timeline or chord-chart view in a C++ host.
- [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource) — Check that a received file matches a standalone score resource by ID
- [IProjectSyncSource](bytes.md#iprojectsyncsource) — I want to get the latest permitted views from VST3 Tools.
- [IProjectSyncTool](bytes.md#iprojectsynctool) — I want to connect your subscription to VST3 Tools and notify you of the modification.
- [IProjectSyncView](bytes.md#iprojectsyncview) — I want to share the big synchronic view in several times.
- [IScaleProposal](tools.md#iscaleproposal) — Ask a VST3 tool for a scale that fits a chord progression.
- [IToolDiscovery](tools.md#itooldiscovery) — Discover an OSTF tool by its public interface ID.
- [IToolProposal](tools.md#itoolproposal) — Request an edit proposal from different tools through the same contract.
- [IVelocityProposal](tools.md#ivelocityproposal) — Ask a VST3 tool to shape velocities for selected notes.
- [max_description_bytes](tools.md#max_description_bytes) — Discover an OSTF tool by its public interface ID.
- [note_split_proposal_iid](tools.md#note_split_proposal_iid) — Ask a VST3 tool how to subdivide selected notes.
- [OstfChordVoicing](archive.md#ostfchordvoicing) — Display the authored voicing of a named chord on a keyboard.
- [OstfClipOverview](archive.md#ostfclipoverview) — Place a clip in an arrangement view and list its notes.
- [OstfDirectionOverview](archive.md#ostfdirectionoverview) — Display one track's performance directions over time.
- [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale) — Display guide notes on a keyboard using the key at the cursor.
- [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) — Display guide notes on a keyboard using the key at the cursor.
- [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) — Convert a score interval to a buffer length.
- [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) — Show a selected passage’s playing time.
- [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes) — Convert a score interval to a buffer length.
- [OstfHarmonySpan](archive.md#ostfharmonyspan) — Draw a chord or scale over its authored duration.
- [OstfHarmonyTarget](archive.md#ostfharmonytarget) — Find the chord or track to which a scale applies.
- [OstfImprovisationOverview](archive.md#ostfimprovisationoverview) — Choose which pitches an improvised phrase may use.
- [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview) — Show mid-song key changes on a timeline.
- [OstfKeyOverview](archive.md#ostfkeyoverview) — Check how firmly a song's key is specified.
- [OstfMeterOverview](archive.md#ostfmeteroverview) — Draw beat and bar guides across meter changes.
- [OstfNoteOverview](archive.md#ostfnoteoverview) — Draw pitched notes and drum hits on different lanes.
- [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions) — Choose a reader by inspecting the declared version first.
- [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview) — Find the order of bars when a song repeats or jumps.
- [OstfPhrasingOverview](archive.md#ostfphrasingoverview) — Read phrasing constraints before generating a melody.
- [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview) — Keep a generated phrase in the specified part's pitch range.
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection) — Locate a score and its assets using the Manifest in a ZIP.
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) — Locate one member in a ZIP and inspect its size.
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection) — Recognize the leading entries of an OSTFP archive during file detection.
- [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute) — Choose a playback route while preparing a session.
- [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection) — Display a project from a native host's file or stream within a size limit.
- [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits) — Bound memory use when opening a large project.
- [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) — Pass an embedded score to a read-only viewer.
- [OstfpResourceBinding](archive.md#ostfpresourcebinding) — Locate the package asset referenced by a document resource ID.
- [OstfpStoredMember](archive.md#ostfpstoredmember) — Locate one member in a ZIP and inspect its size.
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) — Read scores and assets from a ZIP while checking their headers against their data.
- [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey) — Detect member paths that appear identical across Unicode spellings.
- [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey) — Detect member paths that appear identical across Unicode spellings.
- [OstfpVersionFamily](archive.md#ostfpversionfamily) — Choose a reader for the declared score and package versions.
- [OstfSampleFrameFraction](archive.md#ostfsampleframefraction) — Convert a score interval to a buffer length.
- [OstfScoreOverview](archive.md#ostfscoreoverview) — Build the first timeline or chord-chart view in a C++ host.
- [OstfSectionOverview](archive.md#ostfsectionoverview) — Display song sections such as an intro or chorus on the timeline.
- [OstfSongScaleOverview](archive.md#ostfsongscaleoverview) — Inspect the scale authored for the entire song.
- [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview) — Distinguish lyrics and voice tracks from ordinary note tracks.
- [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass) — Distinguish enharmonic spellings on a chord chart.
- [OstfTempoOverview](archive.md#ostftempooverview) — Place tempo changes on a tempo track.
- [OstfTimelineOverview](archive.md#ostftimelineoverview) — Build the song timeline for display.
- [OstfTrackOverview](archive.md#ostftrackoverview) — Find the clips belonging to one part in the track list.
- [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview) — Pass a custom performance direction to a compatible extension.
- [OstfVisitOverview](archive.md#ostfvisitoverview) — Identify the current pass when playback visits a bar twice.
- [OstfVisitPartOverview](archive.md#ostfvisitpartoverview) — Inspect a part that changes playing instructions on the second pass.
- [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview) — Map the playback cursor to the score around a jump.
- [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview) — Decide which voice permits changing lyrics or melody during variation.
- [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) — Pass an embedded score to a read-only viewer.
- [project_sync_source_iid](bytes.md#project_sync_source_iid) — I want to see the subscriber interface.
- [project_sync_tool_iid](bytes.md#project_sync_tool_iid) — I want to find a real response in the VST3 instance.
- [project_sync_view_iid](bytes.md#project_sync_view_iid) — I want to see a fixed view interface for modification.
- [readNoteSplitProposal](tools.md#readnotesplitproposal) — Ask a VST3 tool how to subdivide selected notes.
- [readOstfpBoundResource](archive.md#readostfpboundresource) — Get asset bytes from a document-local resource ID.
- [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource) — Get asset bytes from a document-local resource ID.
- [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset) — Extract a packaged asset by its Manifest asset ID.
- [ReadOstfpRange](archive.md#readostfprange) — Display a project from a native host's file or stream within a size limit.
- [readOstfpReadOnly](archive.md#readostfpreadonly) — Display a project from a native host's file or stream within a size limit.
- [readScaleProposal](tools.md#readscaleproposal) — Ask a VST3 tool for a scale that fits a chord progression.
- [readToolDescription](tools.md#readtooldescription) — Discover an OSTF tool by its public interface ID.
- [readToolProposal](tools.md#readtoolproposal) — Request an edit proposal from different tools through the same contract.
- [readVelocityProposal](tools.md#readvelocityproposal) — Ask a VST3 tool to shape velocities for selected notes.
- [scale_proposal_iid](tools.md#scale_proposal_iid) — Ask a VST3 tool for a scale that fits a chord progression.
- [SuppliedCoreResource](archive.md#suppliedcoreresource) — Check that a received file matches a standalone score resource by ID
- [tool_proposal_iid](tools.md#tool_proposal_iid) — Request an edit proposal from different tools through the same contract.
- [velocity_proposal_iid](tools.md#velocity_proposal_iid) — Ask a VST3 tool to shape velocities for selected notes.
- [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) — Check whether sidecars still reference an older score.
- [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers) — Compare Manifest declarations with actual files before extraction or reuse.
- [writeToolDescription](tools.md#writetooldescription) — Discover an OSTF tool by its public interface ID.
