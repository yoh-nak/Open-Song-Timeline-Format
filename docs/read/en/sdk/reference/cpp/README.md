# C++ · preview API

[![English](../../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/cpp/README.md)



[All SDK bindings](../../../../../../sdk/reference/README.md)

Publications and members are published in the Preview. The range of responses for each feature can be checked in the manual of the native SDK.

[C++ · preview manual](../../cpp/README.md)

[Singing DSP / C++17](../../singing-dsp/README.md)

[OSTF ecosystem map](../../../../../OVERVIEW.md) · [Browse by area](#by-area) · [A–Z](#公開名一覧--az)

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

| API | When to use | What you get |
|---|---|---|
| [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) | Show a selected passage’s playing time. | Display the seconds elapsed between two score ticks, including tempo changes. At 480 PPQ, one beat at 120 BPM plus one at 60 BPM lasts 1.5 seconds. |
| [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) | Build the first timeline or chord-chart view in a C++ host. | Read the title, PPQ, tracks, notes, tempos, authored chords, scales and performance plan. |

<a id="分野別の全項目--all-entries-by-topic"></a>
### All entries by topic

| Topic | API |
|---|---|
| [Discover tools and propose edits](tools.md) | 18 |
| [Open packages and resolve resources](archive.md) | 75 |
| [Retain bytes and inspect diagnostics](bytes.md) | 9 |


## By area

You can find in the documents and interoperability contracts that the API deals with. A number of subjects involving the conversion are published in each.

### Core

[See this area on the map](../../../../../OVERVIEW.md#core)

| API | When to use | What you get |
|---|---|---|
| [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) | Choose a reader by inspecting the declared version first. | Read the score version and, for a package, the Manifest version. Inspect content separately. |
| [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) | Build the first timeline or chord-chart view in a C++ host. | Read the title, PPQ, tracks, notes, tempos, authored chords, scales and performance plan. |
| [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |
| [OstfChordVoicing](archive.md#ostfchordvoicing) | Display the authored voicing of a named chord on a keyboard. | Read the MIDI pitches and any per-note velocities supplied. |
| [OstfClipOverview](archive.md#ostfclipoverview) | Place a clip in an arrangement view and list its notes. | Read the clip ID, start, length and contained notes. |
| [OstfDirectionOverview](archive.md#ostfdirectionoverview) | Display one track's performance directions over time. | Read each direction's position and type and applicable details such as range, phrasing or improvisation. |
| [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale) | Display guide notes on a keyboard using the key at the cursor. | Use the resolved tonic and intervals. An unknown or unsupported key yields no value. |
| [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) | Display guide notes on a keyboard using the key at the cursor. | Use the resolved tonic and intervals. An unknown or unsupported key yields no value. |
| [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) | Show a selected passage’s playing time. | Display the seconds elapsed between two score ticks, including tempo changes. At 480 PPQ, one beat at 120 BPM plus one at 60 BPM lasts 1.5 seconds. |
| [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [OstfHarmonySpan](archive.md#ostfharmonyspan) | Draw a chord or scale over its authored duration. | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) returns a score overview containing `chords` or `scales` entry. Use the start tick and duration to size the span, then display the saved label, pitches and targets. |
| [OstfHarmonyTarget](archive.md#ostfharmonytarget) | Find the chord or track to which a scale applies. | [OstfHarmonySpan](archive.md#ostfharmonyspan) The `targets` contains pairs of target types and IDs. For a target of type chord, associate the scale with the chord span carrying the same ID. |
| [OstfImprovisationOverview](archive.md#ostfimprovisationoverview) | Choose which pitches an improvised phrase may use. | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) returns track performance instructions. Use them to find the source of improvisation pitches and see whether it is required or recommended. The caller uses scale IDs or an explicit tonic and intervals to choose pitches and generate the phrase. |
| [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview) | Show mid-song key changes on a timeline. | Follow each change position and the key effective there. |
| [OstfKeyOverview](archive.md#ostfkeyoverview) | Check how firmly a song's key is specified. | Distinguish the declared states and use any supplied tonic and mode. |
| [OstfMeterOverview](archive.md#ostfmeteroverview) | Draw beat and bar guides across meter changes. | Read the effective position and the time signature's numerator and denominator. |
| [OstfNoteOverview](archive.md#ostfnoteoverview) | Draw pitched notes and drum hits on different lanes. | Read each note's position, duration and destination as a pitch or sound slot. |
| [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview) | Find the order of bars when a song repeats or jumps. | Map score positions to playback order using the Visits and intervals in the saved finite plan. |
| [OstfPhrasingOverview](archive.md#ostfphrasingoverview) | Read phrasing constraints before generating a melody. | Inspect authored length, attack density, contour and motif conditions. |
| [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview) | Keep a generated phrase in the specified part's pitch range. | Read the declared lowest and highest pitches and the constraint type. |
| [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) | Pass an embedded score to a read-only viewer. | Check the member and Score header, then access the original score bytes and version family. |
| [OstfSampleFrameFraction](archive.md#ostfsampleframefraction) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [OstfScoreOverview](archive.md#ostfscoreoverview) | Build the first timeline or chord-chart view in a C++ host. | Read the title, PPQ, tracks, notes, tempos, authored chords, scales and performance plan. |
| [OstfSectionOverview](archive.md#ostfsectionoverview) | Display song sections such as an intro or chorus on the timeline. | Use the section ID, name, start and length to position its label and range. |
| [OstfSongScaleOverview](archive.md#ostfsongscaleoverview) | Inspect the scale authored for the entire song. | Read its ID, tonic, intervals and optional display name. |
| [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview) | Distinguish lyrics and voice tracks from ordinary note tracks. | Identify the specialized track type and its referenced document, voice or track. |
| [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass) | Distinguish enharmonic spellings on a chord chart. | Preserve letter and accidental so C♯ and D♭ can be displayed as written. |
| [OstfTempoOverview](archive.md#ostftempooverview) | Place tempo changes on a tempo track. | Read the starting tick and BPM effective from that position. |
| [OstfTimelineOverview](archive.md#ostftimelineoverview) | Build the song timeline for display. | Place tempo and meter changes, sections and key changes on the same Score tick axis. |
| [OstfTrackOverview](archive.md#ostftrackoverview) | Find the clips belonging to one part in the track list. | Read the track ID, name and associated clips together. |
| [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview) | Pass a custom performance direction to a compatible extension. | Identify the direction by namespace, name and optional version. |
| [OstfVisitOverview](archive.md#ostfvisitoverview) | Identify the current pass when playback visits a bar twice. | Use the Visit ID to distinguish the occurrence in playback order. |
| [OstfVisitPartOverview](archive.md#ostfvisitpartoverview) | Inspect a part that changes playing instructions on the second pass. | Read the target track, playing method, declared role and overridden directions for that Visit. |
| [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview) | Map the playback cursor to the score around a jump. | Convert positions using the interval's score start, playback start and length. |
| [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview) | Decide which voice permits changing lyrics or melody during variation. | Read the voice ID, lyric and melody policies, candidate phrase sets and other stored permissions. |
| [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) | Pass an embedded score to a read-only viewer. | Check the member and Score header, then access the original score bytes and version family. |
| [SuppliedCoreResource](archive.md#suppliedcoreresource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |
| [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) | Check whether sidecars still reference an older score. | Verify the score references in supported Production, Expression, DSP and Prepared Session documents. |

### OSTFP

[See this area on the map](../../../../../OVERVIEW.md#project)

| API | When to use | What you get |
|---|---|---|
| [classifyOstfpVersions](archive.md#classifyostfpversions) | Choose a reader for the declared score and package versions. | Distinguish recognized version combinations from unsupported ones. |
| [DecodeOstfpManifest](archive.md#decodeostfpmanifest) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) | Choose a reader by inspecting the declared version first. | Read the score version and, for a package, the Manifest version. Inspect content separately. |
| [InflateOstfpMember](archive.md#inflateostfpmember) | Provide a decoder for Deflate-compressed ZIP assets or documents. | Give the reader a function that inflates a member into a buffer of the required size. |
| [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib) | Provide a decoder for Deflate-compressed ZIP assets or documents. | Give the reader a function that inflates a member into a buffer of the required size. |
| [inspectOstfpPrefix](archive.md#inspectostfpprefix) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) | Display a project from a native host's file or stream within a size limit. | Read a snapshot of the supplied range. Host streams can provide a callback for range reads. |
| [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspectOstfpZip](archive.md#inspectostfpzip) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspectOstfpZip](archive.md#inspectostfpzip-1) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspectOstfpZip32](archive.md#inspectostfpzip32) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions) | Choose a reader by inspecting the declared version first. | Read the score version and, for a package, the Manifest version. Inspect content separately. |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | Distinguish required asset failures from missing optional assets | Read the source archive identity, diagnostics and unresolved optional asset IDs. |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | Locate an external asset verification failure | Read the diagnostic code, target ID, JSON Pointer and cause. |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | Locate one member in a ZIP and inspect its size. | Identify the member by path for reading or comparison with its declaration. |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection) | Display a project from a native host's file or stream within a size limit. | Read a snapshot of the supplied range. Host streams can provide a callback for range reads. |
| [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits) | Bound memory use when opening a large project. | Set limits appropriate to the caller on archive size, member count and decompressed data. |
| [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) | Pass an embedded score to a read-only viewer. | Check the member and Score header, then access the original score bytes and version family. |
| [OstfpResourceBinding](archive.md#ostfpresourcebinding) | Locate the package asset referenced by a document resource ID. | Follow bindings by document, resource type and ID to find unresolved resources. |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | Locate one member in a ZIP and inspect its size. | Identify the member by path for reading or comparison with its declaration. |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [OstfpSuppliedExternalAsset](archive.md#ostfpsuppliedexternalasset) | Supply host-selected external assets for checking | Pair a Manifest asset ID with previously obtained immutable bytes. |
| [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey) | Detect member paths that appear identical across Unicode spellings. | Check accepted path forms and build a comparison key. Use the original path to read the member. |
| [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey) | Detect member paths that appear identical across Unicode spellings. | Check accepted path forms and build a comparison key. Use the original path to read the member. |
| [OstfpVersionFamily](archive.md#ostfpversionfamily) | Choose a reader for the declared score and package versions. | Distinguish recognized version combinations from unsupported ones. |
| [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets) | Check external assets before playing the project | Check the host-supplied asset ID, byte length and SHA-256 against the Manifest. |
| [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) | Pass an embedded score to a read-only viewer. | Check the member and Score header, then access the original score bytes and version family. |
| [readOstfpBoundResource](archive.md#readostfpboundresource) | Get asset bytes from a document-local resource ID. | Follow the binding by document path, resource type and ID. The Declared variant also checks the source document's declaration. |
| [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource) | Get asset bytes from a document-local resource ID. | Follow the binding by document path, resource type and ID. The Declared variant also checks the source document's declaration. |
| [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset) | Extract a packaged asset by its Manifest asset ID. | Check the local member declaration and retrieve the asset bytes. |
| [ReadOstfpRange](archive.md#readostfprange) | Display a project from a native host's file or stream within a size limit. | Read a snapshot of the supplied range. Host streams can provide a callback for range reads. |
| [readOstfpReadOnly](archive.md#readostfpreadonly) | Display a project from a native host's file or stream within a size limit. | Read a snapshot of the supplied range. Host streams can provide a callback for range reads. |
| [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) | Check whether sidecars still reference an older score. | Verify the score references in supported Production, Expression, DSP and Prepared Session documents. |
| [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers) | Compare Manifest declarations with actual files before extraction or reuse. | Use verified member bindings to access the score or explicitly bound resources. |

### Distributed Session

[See this area on the map](../../../../../OVERVIEW.md#session)

| API | When to use | What you get |
|---|---|---|
| [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) | Choose a playback route while preparing a session. | Consult the saved route declarations to determine the start position and route. |
| [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute) | Choose a playback route while preparing a session. | Consult the saved route declarations to determine the start position and route. |

### OSTF Tools

[See this area on the map](../../../../../OVERVIEW.md#tools)

| API | When to use | What you get |
|---|---|---|
| [discovery_iid](tools.md#discovery_iid) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [DiscoveryStage](tools.md#discoverystage) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [INoteSplitProposal](tools.md#inotesplitproposal) | Ask a VST3 tool how to subdivide selected notes. | Send a note-split request and receive the proposed attack intervals in the host. |
| [IProjectSyncSource](bytes.md#iprojectsyncsource) | I want to get the latest permitted views from VST3 Tools. | Read more than specified modifications. |
| [IProjectSyncTool](bytes.md#iprojectsynctool) | I want to connect your subscription to VST3 Tools and notify you of the modification. | You can connect or disconnect the reader and notify the modification after confirmation. |
| [IProjectSyncView](bytes.md#iprojectsyncview) | I want to share the big synchronic view in several times. | Read the bits range from a view fixed on the same modification. |
| [IScaleProposal](tools.md#iscaleproposal) | Ask a VST3 tool for a scale that fits a chord progression. | Receive a scale proposal for the harmonic span supplied by the host. |
| [IToolDiscovery](tools.md#itooldiscovery) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [IToolProposal](tools.md#itoolproposal) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [IVelocityProposal](tools.md#ivelocityproposal) | Ask a VST3 tool to shape velocities for selected notes. | Receive proposed velocities for the host to inspect before saving. |
| [max_description_bytes](tools.md#max_description_bytes) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [note_split_proposal_iid](tools.md#note_split_proposal_iid) | Ask a VST3 tool how to subdivide selected notes. | Send a note-split request and receive the proposed attack intervals in the host. |
| [project_sync_source_iid](bytes.md#project_sync_source_iid) | I want to see the subscriber interface. | Get the test ID used to obtain a special snapshot. |
| [project_sync_tool_iid](bytes.md#project_sync_tool_iid) | I want to find a real response in the VST3 instance. | Get the test ID used for the synchronization of the interface. |
| [project_sync_view_iid](bytes.md#project_sync_view_iid) | I want to see a fixed view interface for modification. | Get a test action ID to read the length and range of the view. |
| [readNoteSplitProposal](tools.md#readnotesplitproposal) | Ask a VST3 tool how to subdivide selected notes. | Send a note-split request and receive the proposed attack intervals in the host. |
| [readScaleProposal](tools.md#readscaleproposal) | Ask a VST3 tool for a scale that fits a chord progression. | Receive a scale proposal for the harmonic span supplied by the host. |
| [readToolDescription](tools.md#readtooldescription) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [readToolProposal](tools.md#readtoolproposal) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [readVelocityProposal](tools.md#readvelocityproposal) | Ask a VST3 tool to shape velocities for selected notes. | Receive proposed velocities for the host to inspect before saving. |
| [scale_proposal_iid](tools.md#scale_proposal_iid) | Ask a VST3 tool for a scale that fits a chord progression. | Receive a scale proposal for the harmonic span supplied by the host. |
| [tool_proposal_iid](tools.md#tool_proposal_iid) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [velocity_proposal_iid](tools.md#velocity_proposal_iid) | Ask a VST3 tool to shape velocities for selected notes. | Receive proposed velocities for the host to inspect before saving. |
| [writeToolDescription](tools.md#writetooldescription) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |

### SDK utilities

[See this area on the map](../../../../../OVERVIEW.md#sdk)

| API | When to use | What you get |
|---|---|---|
| [ArtifactIdentity](bytes.md#artifactidentity) | Identify the exact bytes received from another application. | Compare SHA-256 digests. An artifact identity also includes the total byte length. |
| [ByteError](bytes.md#byteerror) | Handle read errors according to their cause. | Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry. |
| [ByteSequence](bytes.md#bytesequence) | Keep the original bytes while inspecting or editing a document. | Retain the bytes within the specified limit and read ranges from them later. |

<a id="公開名一覧--az"></a>
## All public names (A–Z)

| API | When to use | What you get |
|---|---|---|
| [ArtifactIdentity](bytes.md#artifactidentity) | Identify the exact bytes received from another application. | Compare SHA-256 digests. An artifact identity also includes the total byte length. |
| [ByteError](bytes.md#byteerror) | Handle read errors according to their cause. | Stable diagnostic codes distinguish limits from invalid input and help decide what to report or retry. |
| [ByteSequence](bytes.md#bytesequence) | Keep the original bytes while inspecting or editing a document. | Retain the bytes within the specified limit and read ranges from them later. |
| [classifyOstfpVersions](archive.md#classifyostfpversions) | Choose a reader for the declared score and package versions. | Distinguish recognized version combinations from unsupported ones. |
| [DecodeOstfpManifest](archive.md#decodeostfpmanifest) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [discovery_iid](tools.md#discovery_iid) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [DiscoveryStage](tools.md#discoverystage) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) | Choose a reader by inspecting the declared version first. | Read the score version and, for a package, the Manifest version. Inspect content separately. |
| [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) | Choose a reader by inspecting the declared version first. | Read the score version and, for a package, the Manifest version. Inspect content separately. |
| [InflateOstfpMember](archive.md#inflateostfpmember) | Provide a decoder for Deflate-compressed ZIP assets or documents. | Give the reader a function that inflates a member into a buffer of the required size. |
| [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib) | Provide a decoder for Deflate-compressed ZIP assets or documents. | Give the reader a function that inflates a member into a buffer of the required size. |
| [INoteSplitProposal](tools.md#inotesplitproposal) | Ask a VST3 tool how to subdivide selected notes. | Send a note-split request and receive the proposed attack intervals in the host. |
| [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) | Choose a playback route while preparing a session. | Consult the saved route declarations to determine the start position and route. |
| [inspectOstfpPrefix](archive.md#inspectostfpprefix) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) | Display a project from a native host's file or stream within a size limit. | Read a snapshot of the supplied range. Host streams can provide a callback for range reads. |
| [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspectOstfpZip](archive.md#inspectostfpzip) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspectOstfpZip](archive.md#inspectostfpzip-1) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspectOstfpZip32](archive.md#inspectostfpzip32) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) | Build the first timeline or chord-chart view in a C++ host. | Read the title, PPQ, tracks, notes, tempos, authored chords, scales and performance plan. |
| [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |
| [IProjectSyncSource](bytes.md#iprojectsyncsource) | I want to get the latest permitted views from VST3 Tools. | Read more than specified modifications. |
| [IProjectSyncTool](bytes.md#iprojectsynctool) | I want to connect your subscription to VST3 Tools and notify you of the modification. | You can connect or disconnect the reader and notify the modification after confirmation. |
| [IProjectSyncView](bytes.md#iprojectsyncview) | I want to share the big synchronic view in several times. | Read the bits range from a view fixed on the same modification. |
| [IScaleProposal](tools.md#iscaleproposal) | Ask a VST3 tool for a scale that fits a chord progression. | Receive a scale proposal for the harmonic span supplied by the host. |
| [IToolDiscovery](tools.md#itooldiscovery) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [IToolProposal](tools.md#itoolproposal) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [IVelocityProposal](tools.md#ivelocityproposal) | Ask a VST3 tool to shape velocities for selected notes. | Receive proposed velocities for the host to inspect before saving. |
| [max_description_bytes](tools.md#max_description_bytes) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [note_split_proposal_iid](tools.md#note_split_proposal_iid) | Ask a VST3 tool how to subdivide selected notes. | Send a note-split request and receive the proposed attack intervals in the host. |
| [OstfChordVoicing](archive.md#ostfchordvoicing) | Display the authored voicing of a named chord on a keyboard. | Read the MIDI pitches and any per-note velocities supplied. |
| [OstfClipOverview](archive.md#ostfclipoverview) | Place a clip in an arrangement view and list its notes. | Read the clip ID, start, length and contained notes. |
| [OstfDirectionOverview](archive.md#ostfdirectionoverview) | Display one track's performance directions over time. | Read each direction's position and type and applicable details such as range, phrasing or improvisation. |
| [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale) | Display guide notes on a keyboard using the key at the cursor. | Use the resolved tonic and intervals. An unknown or unsupported key yields no value. |
| [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) | Display guide notes on a keyboard using the key at the cursor. | Use the resolved tonic and intervals. An unknown or unsupported key yields no value. |
| [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) | Show a selected passage’s playing time. | Display the seconds elapsed between two score ticks, including tempo changes. At 480 PPQ, one beat at 120 BPM plus one at 60 BPM lasts 1.5 seconds. |
| [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [OstfHarmonySpan](archive.md#ostfharmonyspan) | Draw a chord or scale over its authored duration. | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) returns a score overview containing `chords` or `scales` entry. Use the start tick and duration to size the span, then display the saved label, pitches and targets. |
| [OstfHarmonyTarget](archive.md#ostfharmonytarget) | Find the chord or track to which a scale applies. | [OstfHarmonySpan](archive.md#ostfharmonyspan) The `targets` contains pairs of target types and IDs. For a target of type chord, associate the scale with the chord span carrying the same ID. |
| [OstfImprovisationOverview](archive.md#ostfimprovisationoverview) | Choose which pitches an improvised phrase may use. | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) returns track performance instructions. Use them to find the source of improvisation pitches and see whether it is required or recommended. The caller uses scale IDs or an explicit tonic and intervals to choose pitches and generate the phrase. |
| [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview) | Show mid-song key changes on a timeline. | Follow each change position and the key effective there. |
| [OstfKeyOverview](archive.md#ostfkeyoverview) | Check how firmly a song's key is specified. | Distinguish the declared states and use any supplied tonic and mode. |
| [OstfMeterOverview](archive.md#ostfmeteroverview) | Draw beat and bar guides across meter changes. | Read the effective position and the time signature's numerator and denominator. |
| [OstfNoteOverview](archive.md#ostfnoteoverview) | Draw pitched notes and drum hits on different lanes. | Read each note's position, duration and destination as a pitch or sound slot. |
| [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions) | Choose a reader by inspecting the declared version first. | Read the score version and, for a package, the Manifest version. Inspect content separately. |
| [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview) | Find the order of bars when a song repeats or jumps. | Map score positions to playback order using the Visits and intervals in the saved finite plan. |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | Distinguish required asset failures from missing optional assets | Read the source archive identity, diagnostics and unresolved optional asset IDs. |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | Locate an external asset verification failure | Read the diagnostic code, target ID, JSON Pointer and cause. |
| [OstfPhrasingOverview](archive.md#ostfphrasingoverview) | Read phrasing constraints before generating a melody. | Inspect authored length, attack density, contour and motif conditions. |
| [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview) | Keep a generated phrase in the specified part's pitch range. | Read the declared lowest and highest pitches and the constraint type. |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | Locate one member in a ZIP and inspect its size. | Identify the member by path for reading or comparison with its declaration. |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute) | Choose a playback route while preparing a session. | Consult the saved route declarations to determine the start position and route. |
| [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection) | Display a project from a native host's file or stream within a size limit. | Read a snapshot of the supplied range. Host streams can provide a callback for range reads. |
| [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits) | Bound memory use when opening a large project. | Set limits appropriate to the caller on archive size, member count and decompressed data. |
| [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) | Pass an embedded score to a read-only viewer. | Check the member and Score header, then access the original score bytes and version family. |
| [OstfpResourceBinding](archive.md#ostfpresourcebinding) | Locate the package asset referenced by a document resource ID. | Follow bindings by document, resource type and ID to find unresolved resources. |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | Locate one member in a ZIP and inspect its size. | Identify the member by path for reading or comparison with its declaration. |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [OstfpSuppliedExternalAsset](archive.md#ostfpsuppliedexternalasset) | Supply host-selected external assets for checking | Pair a Manifest asset ID with previously obtained immutable bytes. |
| [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey) | Detect member paths that appear identical across Unicode spellings. | Check accepted path forms and build a comparison key. Use the original path to read the member. |
| [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey) | Detect member paths that appear identical across Unicode spellings. | Check accepted path forms and build a comparison key. Use the original path to read the member. |
| [OstfpVersionFamily](archive.md#ostfpversionfamily) | Choose a reader for the declared score and package versions. | Distinguish recognized version combinations from unsupported ones. |
| [OstfSampleFrameFraction](archive.md#ostfsampleframefraction) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [OstfScoreOverview](archive.md#ostfscoreoverview) | Build the first timeline or chord-chart view in a C++ host. | Read the title, PPQ, tracks, notes, tempos, authored chords, scales and performance plan. |
| [OstfSectionOverview](archive.md#ostfsectionoverview) | Display song sections such as an intro or chorus on the timeline. | Use the section ID, name, start and length to position its label and range. |
| [OstfSongScaleOverview](archive.md#ostfsongscaleoverview) | Inspect the scale authored for the entire song. | Read its ID, tonic, intervals and optional display name. |
| [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview) | Distinguish lyrics and voice tracks from ordinary note tracks. | Identify the specialized track type and its referenced document, voice or track. |
| [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass) | Distinguish enharmonic spellings on a chord chart. | Preserve letter and accidental so C♯ and D♭ can be displayed as written. |
| [OstfTempoOverview](archive.md#ostftempooverview) | Place tempo changes on a tempo track. | Read the starting tick and BPM effective from that position. |
| [OstfTimelineOverview](archive.md#ostftimelineoverview) | Build the song timeline for display. | Place tempo and meter changes, sections and key changes on the same Score tick axis. |
| [OstfTrackOverview](archive.md#ostftrackoverview) | Find the clips belonging to one part in the track list. | Read the track ID, name and associated clips together. |
| [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview) | Pass a custom performance direction to a compatible extension. | Identify the direction by namespace, name and optional version. |
| [OstfVisitOverview](archive.md#ostfvisitoverview) | Identify the current pass when playback visits a bar twice. | Use the Visit ID to distinguish the occurrence in playback order. |
| [OstfVisitPartOverview](archive.md#ostfvisitpartoverview) | Inspect a part that changes playing instructions on the second pass. | Read the target track, playing method, declared role and overridden directions for that Visit. |
| [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview) | Map the playback cursor to the score around a jump. | Convert positions using the interval's score start, playback start and length. |
| [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview) | Decide which voice permits changing lyrics or melody during variation. | Read the voice ID, lyric and melody policies, candidate phrase sets and other stored permissions. |
| [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets) | Check external assets before playing the project | Check the host-supplied asset ID, byte length and SHA-256 against the Manifest. |
| [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) | Pass an embedded score to a read-only viewer. | Check the member and Score header, then access the original score bytes and version family. |
| [project_sync_source_iid](bytes.md#project_sync_source_iid) | I want to see the subscriber interface. | Get the test ID used to obtain a special snapshot. |
| [project_sync_tool_iid](bytes.md#project_sync_tool_iid) | I want to find a real response in the VST3 instance. | Get the test ID used for the synchronization of the interface. |
| [project_sync_view_iid](bytes.md#project_sync_view_iid) | I want to see a fixed view interface for modification. | Get a test action ID to read the length and range of the view. |
| [readNoteSplitProposal](tools.md#readnotesplitproposal) | Ask a VST3 tool how to subdivide selected notes. | Send a note-split request and receive the proposed attack intervals in the host. |
| [readOstfpBoundResource](archive.md#readostfpboundresource) | Get asset bytes from a document-local resource ID. | Follow the binding by document path, resource type and ID. The Declared variant also checks the source document's declaration. |
| [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource) | Get asset bytes from a document-local resource ID. | Follow the binding by document path, resource type and ID. The Declared variant also checks the source document's declaration. |
| [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset) | Extract a packaged asset by its Manifest asset ID. | Check the local member declaration and retrieve the asset bytes. |
| [ReadOstfpRange](archive.md#readostfprange) | Display a project from a native host's file or stream within a size limit. | Read a snapshot of the supplied range. Host streams can provide a callback for range reads. |
| [readOstfpReadOnly](archive.md#readostfpreadonly) | Display a project from a native host's file or stream within a size limit. | Read a snapshot of the supplied range. Host streams can provide a callback for range reads. |
| [readScaleProposal](tools.md#readscaleproposal) | Ask a VST3 tool for a scale that fits a chord progression. | Receive a scale proposal for the harmonic span supplied by the host. |
| [readToolDescription](tools.md#readtooldescription) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [readToolProposal](tools.md#readtoolproposal) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [readVelocityProposal](tools.md#readvelocityproposal) | Ask a VST3 tool to shape velocities for selected notes. | Receive proposed velocities for the host to inspect before saving. |
| [scale_proposal_iid](tools.md#scale_proposal_iid) | Ask a VST3 tool for a scale that fits a chord progression. | Receive a scale proposal for the harmonic span supplied by the host. |
| [SuppliedCoreResource](archive.md#suppliedcoreresource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |
| [tool_proposal_iid](tools.md#tool_proposal_iid) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [velocity_proposal_iid](tools.md#velocity_proposal_iid) | Ask a VST3 tool to shape velocities for selected notes. | Receive proposed velocities for the host to inspect before saving. |
| [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) | Check whether sidecars still reference an older score. | Verify the score references in supported Production, Expression, DSP and Prepared Session documents. |
| [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers) | Compare Manifest declarations with actual files before extraction or reuse. | Use verified member bindings to access the score or explicitly bound resources. |
| [writeToolDescription](tools.md#writetooldescription) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
