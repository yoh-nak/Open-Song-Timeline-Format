# C++ · preview · Open packages and resolve resources

[![English](../../../../../images/nav/lang-en.svg)](archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/archive.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/cpp/archive.md)



Open packages and resolve resources

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [classifyOstfpVersions](#classifyostfpversions) | Choose a reader for the declared score and package versions. | Distinguish recognized version combinations from unsupported ones. |
| [DecodeOstfpManifest](#decodeostfpmanifest) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [decodeOstfpManifestJson](#decodeostfpmanifestjson) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [identifyOstfpDeclaredVersions](#identifyostfpdeclaredversions) | Choose a reader by inspecting the declared version first. | Read the score version and, for a package, the Manifest version. Inspect content separately. |
| [identifyOstfScoreVersion](#identifyostfscoreversion) | Choose a reader by inspecting the declared version first. | Read the score version and, for a package, the Manifest version. Inspect content separately. |
| [InflateOstfpMember](#inflateostfpmember) | Provide a decoder for Deflate-compressed ZIP assets or documents. | Give the reader a function that inflates a member into a buffer of the required size. |
| [inflateOstfpWithZlib](#inflateostfpwithzlib) | Provide a decoder for Deflate-compressed ZIP assets or documents. | Give the reader a function that inflates a member into a buffer of the required size. |
| [inspectCandidatePreparedSessionRoute](#inspectcandidatepreparedsessionroute) | Choose a playback route while preparing a session. | Consult the saved route declarations to determine the start position and route. |
| [inspectOstfpPrefix](#inspectostfpprefix) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [inspectOstfpReadOnly](#inspectostfpreadonly) | Display a project from a native host's file or stream within a size limit. | Read a snapshot of the supplied range. Host streams can provide a callback for range reads. |
| [inspectOstfpStoredZip](#inspectostfpstoredzip) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspectOstfpZip](#inspectostfpzip) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspectOstfpZip](#inspectostfpzip-1) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspectOstfpZip32](#inspectostfpzip32) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspectOstfScoreOverview](#inspectostfscoreoverview) | Build the first timeline or chord-chart view in a C++ host. | Read the title, PPQ, tracks, notes, tempos, authored chords, scales and performance plan. |
| [inspectSuppliedCoreResource](#inspectsuppliedcoreresource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |
| [OstfChordVoicing](#ostfchordvoicing) | Display the authored voicing of a named chord on a keyboard. | Read the MIDI pitches and any per-note velocities supplied. |
| [OstfClipOverview](#ostfclipoverview) | Place a clip in an arrangement view and list its notes. | Read the clip ID, start, length and contained notes. |
| [OstfDirectionOverview](#ostfdirectionoverview) | Display one track's performance directions over time. | Read each direction's position and type and applicable details such as range, phrasing or improvisation. |
| [OstfEffectiveKeyScale](#ostfeffectivekeyscale) | Display guide notes on a keyboard using the key at the cursor. | Use the resolved tonic and intervals. An unknown or unsupported key yields no value. |
| [ostfEffectiveKeyScale](#ostfeffectivekeyscale-1) | Display guide notes on a keyboard using the key at the cursor. | Use the resolved tonic and intervals. An unknown or unsupported key yields no value. |
| [ostfElapsedSampleFrames](#ostfelapsedsampleframes) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [ostfElapsedScoreSeconds](#ostfelapsedscoreseconds) | Show a selected passage’s playing time. | Display the seconds elapsed between two score ticks, including tempo changes. At 480 PPQ, one beat at 120 BPM plus one at 60 BPM lasts 1.5 seconds. |
| [ostfElapsedSourceSampleFrames](#ostfelapsedsourcesampleframes) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [OstfHarmonySpan](#ostfharmonyspan) | Draw a chord or scale over its authored duration. | [inspectOstfScoreOverview](#inspectostfscoreoverview) returns a score overview containing `chords` or `scales` entry. Use the start tick and duration to size the span, then display the saved label, pitches and targets. |
| [OstfHarmonyTarget](#ostfharmonytarget) | Find the chord or track to which a scale applies. | [OstfHarmonySpan](#ostfharmonyspan) The `targets` contains pairs of target types and IDs. For a target of type chord, associate the scale with the chord span carrying the same ID. |
| [OstfImprovisationOverview](#ostfimprovisationoverview) | Choose which pitches an improvised phrase may use. | [inspectOstfScoreOverview](#inspectostfscoreoverview) returns track performance instructions. Use them to find the source of improvisation pitches and see whether it is required or recommended. The caller uses scale IDs or an explicit tonic and intervals to choose pitches and generate the phrase. |
| [OstfKeyChangeOverview](#ostfkeychangeoverview) | Show mid-song key changes on a timeline. | Follow each change position and the key effective there. |
| [OstfKeyOverview](#ostfkeyoverview) | Check how firmly a song's key is specified. | Distinguish the declared states and use any supplied tonic and mode. |
| [OstfMeterOverview](#ostfmeteroverview) | Draw beat and bar guides across meter changes. | Read the effective position and the time signature's numerator and denominator. |
| [OstfNoteOverview](#ostfnoteoverview) | Draw pitched notes and drum hits on different lanes. | Read each note's position, duration and destination as a pitch or sound slot. |
| [OstfpDeclaredVersions](#ostfpdeclaredversions) | Choose a reader by inspecting the declared version first. | Read the score version and, for a package, the Manifest version. Inspect content separately. |
| [OstfPerformancePlanOverview](#ostfperformanceplanoverview) | Find the order of bars when a song repeats or jumps. | Map score positions to playback order using the Visits and intervals in the saved finite plan. |
| [OstfpExternalAssetAssessment](#ostfpexternalassetassessment) | Distinguish required asset failures from missing optional assets | Read the source archive identity, diagnostics and unresolved optional asset IDs. |
| [OstfpExternalAssetFinding](#ostfpexternalassetfinding) | Locate an external asset verification failure | Read the diagnostic code, target ID, JSON Pointer and cause. |
| [OstfPhrasingOverview](#ostfphrasingoverview) | Read phrasing constraints before generating a melody. | Inspect authored length, attack density, contour and motif conditions. |
| [OstfPitchRangeDirectionOverview](#ostfpitchrangedirectionoverview) | Keep a generated phrase in the specified part's pitch range. | Read the declared lowest and highest pitches and the constraint type. |
| [OstfpManifestProjection](#ostfpmanifestprojection) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [OstfpMemberDeclaration](#ostfpmemberdeclaration) | Locate one member in a ZIP and inspect its size. | Identify the member by path for reading or comparison with its declaration. |
| [OstfpPrefixInspection](#ostfpprefixinspection) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [OstfpPreparedSessionRoute](#ostfppreparedsessionroute) | Choose a playback route while preparing a session. | Consult the saved route declarations to determine the start position and route. |
| [OstfpReadOnlyInspection](#ostfpreadonlyinspection) | Display a project from a native host's file or stream within a size limit. | Read a snapshot of the supplied range. Host streams can provide a callback for range reads. |
| [OstfpReadOnlyLimits](#ostfpreadonlylimits) | Bound memory use when opening a large project. | Set limits appropriate to the caller on archive size, member count and decompressed data. |
| [OstfpReadOnlyScore](#ostfpreadonlyscore) | Pass an embedded score to a read-only viewer. | Check the member and Score header, then access the original score bytes and version family. |
| [OstfpResourceBinding](#ostfpresourcebinding) | Locate the package asset referenced by a document resource ID. | Follow bindings by document, resource type and ID to find unresolved resources. |
| [OstfpStoredMember](#ostfpstoredmember) | Locate one member in a ZIP and inspect its size. | Identify the member by path for reading or comparison with its declaration. |
| [OstfpStoredZipInspection](#ostfpstoredzipinspection) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [OstfpSuppliedExternalAsset](#ostfpsuppliedexternalasset) | Supply host-selected external assets for checking | Pair a Manifest asset ID with previously obtained immutable bytes. |
| [ostfpUnicode15PathKey](#ostfpunicode15pathkey) | Detect member paths that appear identical across Unicode spellings. | Check accepted path forms and build a comparison key. Use the original path to read the member. |
| [OstfpUnicodePathKey](#ostfpunicodepathkey) | Detect member paths that appear identical across Unicode spellings. | Check accepted path forms and build a comparison key. Use the original path to read the member. |
| [OstfpVersionFamily](#ostfpversionfamily) | Choose a reader for the declared score and package versions. | Distinguish recognized version combinations from unsupported ones. |
| [OstfSampleFrameFraction](#ostfsampleframefraction) | Convert a score interval to a buffer length. | Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding. |
| [OstfScoreOverview](#ostfscoreoverview) | Build the first timeline or chord-chart view in a C++ host. | Read the title, PPQ, tracks, notes, tempos, authored chords, scales and performance plan. |
| [OstfSectionOverview](#ostfsectionoverview) | Display song sections such as an intro or chorus on the timeline. | Use the section ID, name, start and length to position its label and range. |
| [OstfSongScaleOverview](#ostfsongscaleoverview) | Inspect the scale authored for the entire song. | Read its ID, tonic, intervals and optional display name. |
| [OstfSpecialTrackOverview](#ostfspecialtrackoverview) | Distinguish lyrics and voice tracks from ordinary note tracks. | Identify the specialized track type and its referenced document, voice or track. |
| [OstfSpelledPitchClass](#ostfspelledpitchclass) | Distinguish enharmonic spellings on a chord chart. | Preserve letter and accidental so C♯ and D♭ can be displayed as written. |
| [OstfTempoOverview](#ostftempooverview) | Place tempo changes on a tempo track. | Read the starting tick and BPM effective from that position. |
| [OstfTimelineOverview](#ostftimelineoverview) | Build the song timeline for display. | Place tempo and meter changes, sections and key changes on the same Score tick axis. |
| [OstfTrackOverview](#ostftrackoverview) | Find the clips belonging to one part in the track list. | Read the track ID, name and associated clips together. |
| [OstfVendorDirectionOverview](#ostfvendordirectionoverview) | Pass a custom performance direction to a compatible extension. | Identify the direction by namespace, name and optional version. |
| [OstfVisitOverview](#ostfvisitoverview) | Identify the current pass when playback visits a bar twice. | Use the Visit ID to distinguish the occurrence in playback order. |
| [OstfVisitPartOverview](#ostfvisitpartoverview) | Inspect a part that changes playing instructions on the second pass. | Read the target track, playing method, declared role and overridden directions for that Visit. |
| [OstfVisitSegmentOverview](#ostfvisitsegmentoverview) | Map the playback cursor to the score around a jump. | Convert positions using the interval's score start, playback start and length. |
| [OstfVocalFreedomOverview](#ostfvocalfreedomoverview) | Decide which voice permits changing lyrics or melody during variation. | Read the voice ID, lyric and melody policies, candidate phrase sets and other stored permissions. |
| [preflightOstfpExternalAssets](#preflightostfpexternalassets) | Check external assets before playing the project | Check the host-supplied asset ID, byte length and SHA-256 against the Manifest. |
| [prepareOstfpReadOnlyScore](#prepareostfpreadonlyscore) | Pass an embedded score to a read-only viewer. | Check the member and Score header, then access the original score bytes and version family. |
| [readOstfpBoundResource](#readostfpboundresource) | Get asset bytes from a document-local resource ID. | Follow the binding by document path, resource type and ID. The Declared variant also checks the source document's declaration. |
| [readOstfpDeclaredResource](#readostfpdeclaredresource) | Get asset bytes from a document-local resource ID. | Follow the binding by document path, resource type and ID. The Declared variant also checks the source document's declaration. |
| [readOstfpEmbeddedAsset](#readostfpembeddedasset) | Extract a packaged asset by its Manifest asset ID. | Check the local member declaration and retrieve the asset bytes. |
| [ReadOstfpRange](#readostfprange) | Display a project from a native host's file or stream within a size limit. | Read a snapshot of the supplied range. Host streams can provide a callback for range reads. |
| [readOstfpReadOnly](#readostfpreadonly) | Display a project from a native host's file or stream within a size limit. | Read a snapshot of the supplied range. Host streams can provide a callback for range reads. |
| [SuppliedCoreResource](#suppliedcoreresource) | Check that a received file matches a standalone score resource by ID | Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic. |
| [verifyCandidateCompanionScorePins](#verifycandidatecompanionscorepins) | Check whether sidecars still reference an older score. | Verify the score references in supported Production, Expression, DSP and Prepared Session documents. |
| [verifyOstfpManifestMembers](#verifyostfpmanifestmembers) | Compare Manifest declarations with actual files before extraction or reuse. | Use verified member bindings to access the score or explicitly bound resources. |

## classifyOstfpVersions

[JA](../../../../ja/sdk/reference/cpp/archive.md#classifyostfpversions) · [ES](../../../../es/sdk/reference/cpp/archive.md#classifyostfpversions) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#classifyostfpversions)

**When to use**　Choose a reader for a declared score and package version combination.

**What you get**　Distinguish recognized version combinations from unsupported ones.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Match an exact version pair supported by the SDK member verifier.

~~~cpp
OstfpVersionFamily classifyOstfpVersions(std::string_view packageVersion, std::string_view scoreVersion) noexcept
~~~

**Returns** `OstfpVersionFamily`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L14) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L299)

## DecodeOstfpManifest

[JA](../../../../ja/sdk/reference/cpp/archive.md#decodeostfpmanifest) · [ES](../../../../es/sdk/reference/cpp/archive.md#decodeostfpmanifest) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#decodeostfpmanifest)

**When to use**　Locate a score and its assets using the Manifest in a ZIP.

**What you get**　Use strictly parsed declarations to check member and resource bindings.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Decode the supplied Manifest snapshot using the host's strict JSON parser.

~~~cpp
using DecodeOstfpManifest = std::function<OstfpManifestProjection(const ByteSequence&)>
~~~

**Used by** [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L48)

## decodeOstfpManifestJson

[JA](../../../../ja/sdk/reference/cpp/archive.md#decodeostfpmanifestjson) · [ES](../../../../es/sdk/reference/cpp/archive.md#decodeostfpmanifestjson) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#decodeostfpmanifestjson)

**When to use**　Locate a score and its assets using the Manifest in a ZIP.

**What you get**　Use strictly parsed declarations to check member and resource bindings.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Decode local Manifest declarations using the optional jsoncons backend.

~~~cpp
OstfpManifestProjection decodeOstfpManifestJson(const ByteSequence& manifest)
~~~

**Returns** `OstfpManifestProjection`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L286) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L86)

## identifyOstfpDeclaredVersions

[JA](../../../../ja/sdk/reference/cpp/archive.md#identifyostfpdeclaredversions) · [ES](../../../../es/sdk/reference/cpp/archive.md#identifyostfpdeclaredversions) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#identifyostfpdeclaredversions)

**When to use**　Choose a reader by inspecting the declared version first.

**What you get**　Read the score version and, for a package, the Manifest version. Inspect content separately.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Inspect the declared versions for host routing. Document and member validation is a separate step.

~~~cpp
OstfpDeclaredVersions identifyOstfpDeclaredVersions(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes)
~~~

**Returns** `OstfpDeclaredVersions`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L14) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L242)

## identifyOstfScoreVersion

[JA](../../../../ja/sdk/reference/cpp/archive.md#identifyostfscoreversion) · [ES](../../../../es/sdk/reference/cpp/archive.md#identifyostfscoreversion) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#identifyostfscoreversion)

**When to use**　Choose a reader by inspecting the declared version first.

**What you get**　Read the score version and, for a package, the Manifest version. Inspect content separately.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Read the declared version of bounded standalone or embedded Score bytes.

~~~cpp
std::string identifyOstfScoreVersion(const ByteSequence& score)
~~~

**Returns** `std::string`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L23) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L241)

## InflateOstfpMember

[JA](../../../../ja/sdk/reference/cpp/archive.md#inflateostfpmember) · [ES](../../../../es/sdk/reference/cpp/archive.md#inflateostfpmember) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inflateostfpmember)

**When to use**　Provide a decoder for Deflate-compressed ZIP assets or documents.

**What you get**　Give the reader a function that inflates a member into a buffer of the required size.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Inflate one raw stream. Return true only after consuming all input and filling exactly outputSize bytes.

~~~cpp
using InflateOstfpMember = std::function<bool(const std::uint8_t* input, std::size_t inputSize, std::uint8_t* output, std::size_t outputSize)>
~~~

**Used by** [inspectOstfpZip](archive.md#inspectostfpzip) · [inspectOstfpZip](archive.md#inspectostfpzip-1) · [inspectOstfpZip32](archive.md#inspectostfpzip32)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L33)

## inflateOstfpWithZlib

[JA](../../../../ja/sdk/reference/cpp/archive.md#inflateostfpwithzlib) · [ES](../../../../es/sdk/reference/cpp/archive.md#inflateostfpwithzlib) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inflateostfpwithzlib)

**When to use**　Provide a decoder for Deflate-compressed ZIP assets or documents.

**What you get**　Give the reader a function that inflates a member into a buffer of the required size.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Optional zlib backend for inspectOstfpZip32.

~~~cpp
bool inflateOstfpWithZlib(const std::uint8_t* input, std::size_t inputSize, std::uint8_t* output, std::size_t outputSize)
~~~

**Returns** `bool`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_deflate_zlib.hpp#L10) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L234)

## inspectCandidatePreparedSessionRoute

[JA](../../../../ja/sdk/reference/cpp/archive.md#inspectcandidatepreparedsessionroute) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectcandidatepreparedsessionroute) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectcandidatepreparedsessionroute)

**When to use**　Choose a playback route while preparing a session.

**What you get**　Consult the saved route declarations to determine the start position and route.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Verify candidate companion pins and return the selected session route, if present.

~~~cpp
std::optional<OstfpPreparedSessionRoute> inspectCandidatePreparedSessionRoute( const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**Returns** `std::optional<OstfpPreparedSessionRoute>`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L274) · [Usage example](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L359)

## inspectOstfpPrefix

[JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpprefix) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpprefix) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpprefix)

**When to use**　Recognize the leading entries of an OSTFP archive during file detection.

**What you get**　Read the recognition result for mimetype and Manifest. Full member verification is a separate operation.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Recognize the two leading local records without extracting any members.

~~~cpp
inline OstfpPrefixInspection inspectOstfpPrefix(const ByteSequence::Bytes& source, std::uint64_t maxByteLength)
~~~

**Returns** `OstfpPrefixInspection`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_prefix.hpp#L17) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_prefix.cpp#L10)

## inspectOstfpReadOnly

[JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpreadonly) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpreadonly) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpreadonly)

**When to use**　Display a project from a native host's file or stream within a size limit.

**What you get**　Read a snapshot of the supplied range. Host streams can provide a callback for range reads.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Inspect a bounded OSTFP with the built-in ZIP, Unicode and JSON adapters. An empty overview delegates the declared version pair to the host's reader.

~~~cpp
OstfpReadOnlyInspection inspectOstfpReadOnly(const ByteSequence::Bytes& bytes, const OstfpReadOnlyLimits& limits)
~~~

**Returns** `OstfpReadOnlyInspection`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L23) · [Usage example](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L98)

## inspectOstfpStoredZip

[JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpstoredzip) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpstoredzip) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpstoredzip)

**When to use**　Read scores and assets from a ZIP while checking their headers against their data.

**What you get**　Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Validate a stored ZIP32 archive with ordinary ASCII member paths.

~~~cpp
OstfpStoredZipInspection inspectOstfpStoredZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes)
~~~

**Returns** `OstfpStoredZipInspection`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L29) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_members_win.cpp#L26)

## inspectOstfpZip

[JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpzip) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpzip) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpzip)

**When to use**　Read scores and assets from a ZIP while checking their headers against their data.

**What you get**　Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Validate single-disk ZIP32 or ZIP64 within the supplied in-memory limits.

~~~cpp
OstfpStoredZipInspection inspectOstfpZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate = {})
~~~

**Returns** `OstfpStoredZipInspection`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L46) · [Usage example](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L30)

## inspectOstfpZip

[JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpzip-1) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpzip-1) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpzip-1)

**When to use**　Read scores and assets from a ZIP while checking their headers against their data.

**What you get**　Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Read with host-provided Unicode 15 path validation and collision keys.

~~~cpp
OstfpStoredZipInspection inspectOstfpZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate, const OstfpUnicodePathKey& unicodePathKey)
~~~

**Returns** `OstfpStoredZipInspection`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L51) · [Usage example](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L30)

## inspectOstfpZip32

[JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpzip32) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfpzip32) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpzip32)

**When to use**　Read scores and assets from a ZIP while checking their headers against their data.

**What you get**　Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Validate stored or Deflate ZIP32 members while retaining the exact original archive.

~~~cpp
OstfpStoredZipInspection inspectOstfpZip32(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate)
~~~

**Returns** `OstfpStoredZipInspection`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L41) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L84)

## inspectOstfScoreOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfscoreoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectostfscoreoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfscoreoverview)

**When to use**　Build the first timeline or chord-chart view in a C++ host.

**What you get**　Read the title, PPQ, tracks, notes, tempos, authored chords, scales and performance plan.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate the fields needed for a read-only Score overview.

~~~cpp
OstfScoreOverview inspectOstfScoreOverview(const ByteSequence& score)
~~~

**Returns** `OstfScoreOverview`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L241) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L90)

## inspectSuppliedCoreResource

[JA](../../../../ja/sdk/reference/cpp/archive.md#inspectsuppliedcoreresource) · [ES](../../../../es/sdk/reference/cpp/archive.md#inspectsuppliedcoreresource) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectsuppliedcoreresource)

**When to use**　Check a received file against a standalone score resource by ID.

**What you get**　Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Compare two WAV files of the same length](../../../../../images/workshop/recording-identity.svg)

Both Daybreak takes run for 15 seconds. The fourth bar differs, and only the original matches the saved digest.

Match host-supplied bytes to one standalone Core resource without opening its URI.

~~~cpp
SuppliedCoreResource inspectSuppliedCoreResource(const ByteSequence& score, std::string_view resourceId, const ByteSequence& supplied)
~~~

**Returns** `SuppliedCoreResource`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L338) · [Operation contract](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [Usage example](../../../../../../examples/sdk/check_recording.cpp#L14)

## OstfChordVoicing

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfchordvoicing) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfchordvoicing) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfchordvoicing)

**When to use**　Display the authored voicing of a named chord on a keyboard.

**What you get**　Read the MIDI pitches and any per-note velocities supplied.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfChordVoicing final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::vector<std::uint8_t> pitches` | — |
| `std::optional<std::vector<std::optional<std::uint8_t>>> velocities` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L175)

## OstfClipOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfclipoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfclipoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfclipoverview)

**When to use**　Place a clip in an arrangement view and list its notes.

**What you get**　Read the clip ID, start, length and contained notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfClipOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string id` | — |
| `std::optional<std::string> name` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `bool enabled` | — |
| `std::size_t noteCount` | — |
| `std::vector<OstfNoteOverview> notes` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L36)

## OstfDirectionOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfdirectionoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfdirectionoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfdirectionoverview)

**When to use**　Display one track's performance directions over time.

**What you get**　Read each direction's position and type and applicable details such as range, phrasing or improvisation.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfDirectionOverview final
~~~

**Public members**

| Declaration | Description |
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

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L91)

## OstfEffectiveKeyScale

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfeffectivekeyscale) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfeffectivekeyscale) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfeffectivekeyscale)

**When to use**　Display guide notes on a keyboard using the key at the cursor.

**What you get**　Use the resolved tonic and intervals. An unknown or unsupported key yields no value.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfEffectiveKeyScale final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `OstfSpelledPitchClass tonic` | — |
| `std::vector<std::uint8_t> intervals` | — |

**Used by** [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L243)

## ostfEffectiveKeyScale

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfeffectivekeyscale-1) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfeffectivekeyscale-1) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfeffectivekeyscale-1)

**When to use**　Display guide notes on a keyboard using the key at the cursor.

**What you get**　Use the resolved tonic and intervals. An unknown or unsupported key yields no value.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Resolve a canonical effective Key scale at a Score tick. An ambiguous, absent or unsupported key returns nullopt.

~~~cpp
std::optional<OstfEffectiveKeyScale> ostfEffectiveKeyScale(const OstfScoreOverview& score, std::uint64_t tick)
~~~

**Returns** `std::optional<OstfEffectiveKeyScale>`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L249) · [Usage example](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L112)

## ostfElapsedSampleFrames

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfelapsedsampleframes) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfelapsedsampleframes) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfelapsedsampleframes)

**When to use**　Convert a score interval into an audio-buffer duration.

**What you get**　Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Return the exact frame fraction for the BPM values already stored as double in the overview.

~~~cpp
OstfSampleFrameFraction ostfElapsedSampleFrames(const OstfScoreOverview& score, std::uint64_t startTick, std::uint64_t endTick, std::uint32_t sampleRateHz)
~~~

**Returns** `OstfSampleFrameFraction`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L261) · [Operation contract](../../API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L22)

## ostfElapsedScoreSeconds

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds)

**When to use**　Show a selected passage’s playing time.

**What you get**　Display the seconds elapsed between two score ticks, including tempo changes. At 480 PPQ, one beat at 120 BPM plus one at 60 BPM lasts 1.5 seconds.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![2 intervals of the same 480 tick tempo compared to the number of seconds before change](../../../../../../sdk/reference/music/tempo.svg)

One beat lasts 0.5 seconds at 120 BPM and 1 second at 60 BPM. The two beats fill the selection and take 1.5 seconds to play.

Integrate authored tempos over a half-open Score tick range for host display, in seconds. Throws if no tempo is effective at the start or the map cannot describe the interval.

~~~cpp
double ostfElapsedScoreSeconds(const OstfScoreOverview& score, std::uint64_t startTick, std::uint64_t endTick)
~~~

**Returns** `double`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L253) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L154)

## ostfElapsedSourceSampleFrames

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfelapsedsourcesampleframes) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfelapsedsourcesampleframes) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfelapsedsourcesampleframes)

**When to use**　Convert a score interval into an audio-buffer duration.

**What you get**　Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Two beats in frames at 44.1 kHz](../../../../../images/workflows/selection-time.svg)

At 44,100 Hz the first beat in this file spans 42,336 frames and the second spans 21,168. Together they occupy 63,504 frames. Selecting only the first tick yields 441/10 frames (44.1). A host can keep the fraction until it needs an integer boundary for a waveform or buffer.

Measure a half-open source tick selection from the original Core decimal tempos at the given sample rate.

~~~cpp
OstfSampleFrameFraction ostfElapsedSourceSampleFrames(const ByteSequence& score, std::uint64_t startTick, std::uint64_t endTick, std::uint32_t sampleRateHz)
~~~

**Returns** `OstfSampleFrameFraction`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L265) · [Operation contract](../../API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [Usage example](../../../../../../examples/sdk/selection_frames.cpp#L15)

## OstfHarmonySpan

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfharmonyspan) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfharmonyspan) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfharmonyspan)

**When to use**　Draw a chord or scale over its authored duration.

**What you get**　Read one entry from the score overview’s `chords` or `scales`. Use its start tick and duration for placement, then display the authored label, intervals and targets.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![4 bar chord progression is placed on the score tick.](../../../../../../sdk/reference/music/chord-chart.svg)

Expanding four Lite bars into Core gives one bar each of Am, F, C and G. Each chord lasts 3840 ticks. Use its start and duration to place the chord name over the score.

~~~cpp
struct OstfHarmonySpan final
~~~

**Public members**

| Declaration | Description |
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

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L180)

## OstfHarmonyTarget

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfharmonytarget) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfharmonytarget) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfharmonytarget)

**When to use**　Find the chord or track to which a scale applies.

**What you get**　Each entry in `targets` gives the target type and ID. Match a chord target to the chord span with that ID.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfHarmonyTarget final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string type` | — |
| `std::string id` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L170)

## OstfImprovisationOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfimprovisationoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfimprovisationoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfimprovisationoverview)

**When to use**　Choose which pitches an improvised phrase may use.

**What you get**　Read whether the pitch guidance is binding or advisory and where it comes from. Scale IDs or an explicit tonic and intervals guide the host’s phrase generator.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfImprovisationOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string adherence` | — |
| `std::string sourceType` | — |
| `std::vector<std::string> scaleIds` | — |
| `std::optional<OstfSpelledPitchClass> explicitTonic` | — |
| `std::vector<std::uint8_t> explicitIntervals` | — |
| `std::optional<std::string> explicitLabel` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L57)

## OstfKeyChangeOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfkeychangeoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfkeychangeoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfkeychangeoverview)

**When to use**　Show mid-song key changes on a timeline.

**What you get**　Follow each change position and the key effective there.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfKeyChangeOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string id` | — |
| `std::uint64_t atTick` | — |
| `OstfKeyOverview key` | — |
| `std::optional<std::string> label` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L142)

## OstfKeyOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfkeyoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfkeyoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfkeyoverview)

**When to use**　Check how firmly a song's key is specified.

**What you get**　Distinguish the declared states and use any supplied tonic and mode.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfKeyOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string state` | — |
| `std::optional<OstfSpelledPitchClass> tonic` | — |
| `std::optional<std::string> mode` | — |
| `std::optional<std::string> label` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L135)

## OstfMeterOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfmeteroverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfmeteroverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfmeteroverview)

**When to use**　Draw beat and bar guides across meter changes.

**What you get**　Read the effective position and the time signature's numerator and denominator.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfMeterOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::uint64_t atTick` | — |
| `std::uint8_t numerator` | — |
| `std::uint8_t denominator` | — |
| `std::vector<std::uint8_t> beatGroups` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L118)

## OstfNoteOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfnoteoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfnoteoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfnoteoverview)

**When to use**　Draw pitched notes and drum hits on different lanes.

**What you get**　Read each note's position, duration and destination as a pitch or sound slot.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfNoteOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string id` | — |
| `std::int64_t relativeStartTick` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `std::optional<std::uint8_t> pitch` | — |
| `std::optional<std::string> soundSlotId` | — |
| `std::optional<std::uint8_t> velocity` | — |
| `bool enabled` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L25)

## OstfpDeclaredVersions

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpdeclaredversions) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpdeclaredversions) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpdeclaredversions)

**When to use**　Choose a reader by inspecting the declared version first.

**What you get**　Read the score version and, for a package, the Manifest version. Inspect content separately.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~cpp
struct OstfpDeclaredVersions final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string packageVersion` | — |
| `std::string scoreVersion` | — |

**Used by** [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L8)

## OstfPerformancePlanOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfperformanceplanoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfperformanceplanoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfperformanceplanoverview)

**When to use**　Find the order of bars when a song repeats or jumps.

**What you get**　Map score positions to playback order using the Visits and intervals in the saved finite plan.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfPerformancePlanOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string id` | — |
| `std::string defaultRealization` | — |
| `std::vector<OstfVisitOverview> visits` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L219)

## OstfpExternalAssetAssessment

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpexternalassetassessment) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpexternalassetassessment) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpexternalassetassessment)

**When to use**　Distinguish required asset failures from missing optional assets.

**What you get**　Read the source archive identity, diagnostics and unresolved optional asset IDs.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~cpp
struct OstfpExternalAssetAssessment final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `ArtifactIdentity originalIdentity` | — |
| `std::vector<OstfpExternalAssetFinding> findings` | — |
| `std::vector<std::string> unresolvedOptionalAssetIds` | — |

**Used by** [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L300) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory)

## OstfpExternalAssetFinding

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpexternalassetfinding) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpexternalassetfinding) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpexternalassetfinding)

**When to use**　Locate an external asset verification failure.

**What you get**　Read the diagnostic code, target ID, JSON Pointer and cause.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~cpp
struct OstfpExternalAssetFinding final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string code` | — |
| `std::string targetId` | — |
| `std::string pointer` | — |
| `std::string cause` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L293)

## OstfPhrasingOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfphrasingoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfphrasingoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfphrasingoverview)

**When to use**　Read phrasing constraints before generating a melody.

**What you get**　Inspect authored length, attack density, contour and motif conditions.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfPhrasingOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string adherence` | — |
| `std::optional<std::pair<std::uint64_t, std::uint64_t>> phraseLengthTicks` | — |
| `std::optional<std::pair<double, double>> onsetGroupsPerQuarter` | — |
| `std::optional<std::string> development` | — |
| `std::optional<std::string> contour` | — |
| `std::optional<std::string> energyShape` | — |
| `std::optional<std::string> motifRef` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L66)

## OstfPitchRangeDirectionOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpitchrangedirectionoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpitchrangedirectionoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpitchrangedirectionoverview)

**When to use**　Keep a generated phrase in the specified part's pitch range.

**What you get**　Read the declared lowest and highest pitches and the constraint type.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfPitchRangeDirectionOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::uint8_t lowPitch` | — |
| `std::uint8_t highPitch` | — |
| `std::string constraint` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L46)

## OstfpManifestProjection

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpmanifestprojection) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpmanifestprojection) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpmanifestprojection)

**When to use**　Locate a score and its assets using the Manifest in a ZIP.

**What you get**　Use strictly parsed declarations to check member and resource bindings.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~cpp
struct OstfpManifestProjection final
~~~

**Public members**

| Declaration | Description |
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

**Used by** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L35)

## OstfpMemberDeclaration

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpmemberdeclaration) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpmemberdeclaration) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpmemberdeclaration)

**When to use**　Locate one member in a ZIP and inspect its size.

**What you get**　Identify the member by path for reading or comparison with its declaration.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~cpp
struct OstfpMemberDeclaration final
~~~

**Public members**

| Declaration | Description |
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

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L16)

## OstfpPrefixInspection

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpprefixinspection) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpprefixinspection) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpprefixinspection)

**When to use**　Recognize the leading entries of an OSTFP archive during file detection.

**What you get**　Read the recognition result for mimetype and Manifest. Full member verification is a separate operation.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~cpp
struct OstfpPrefixInspection final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `ByteSequence original` | — |
| `static constexpr std::string_view scope = "local-header-prefix"` | — |

**Used by** [inspectOstfpPrefix](archive.md#inspectostfpprefix)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_prefix.hpp#L11)

## OstfpPreparedSessionRoute

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfppreparedsessionroute) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfppreparedsessionroute) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfppreparedsessionroute)

**When to use**　Choose a playback route while preparing a session.

**What you get**　Consult the saved route declarations to determine the start position and route.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~cpp
struct OstfpPreparedSessionRoute final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `OstfPerformancePlanOverview plan` | — |
| `std::size_t anchorIndex` | — |

**Used by** [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L268)

## OstfpReadOnlyInspection

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpreadonlyinspection) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpreadonlyinspection) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpreadonlyinspection)

**When to use**　Display a project from a native host's file or stream within a size limit.

**What you get**　Read a snapshot of the supplied range. Host streams can provide a callback for range reads.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~cpp
struct OstfpReadOnlyInspection final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `OstfpDeclaredVersions versions` | — |
| `std::optional<OstfScoreOverview> overview` | — |

**Used by** [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [readOstfpReadOnly](archive.md#readostfpreadonly)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L16)

## OstfpReadOnlyLimits

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpreadonlylimits) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpreadonlylimits) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpreadonlylimits)

**When to use**　Bound memory use when opening a large project.

**What you get**　Set limits appropriate to the caller on archive size, member count and decompressed data.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~cpp
struct OstfpReadOnlyLimits final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::uint64_t archiveBytes` | — |
| `std::uint64_t members` | — |
| `std::uint64_t expandedBytes` | — |
| `std::uint64_t manifestBytes` | — |
| `std::uint64_t memberBytes` | — |

**Used by** [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [readOstfpReadOnly](archive.md#readostfpreadonly)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L8)

## OstfpReadOnlyScore

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpreadonlyscore) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpreadonlyscore) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpreadonlyscore)

**When to use**　Pass an embedded score to a read-only viewer.

**What you get**　Check the member and Score header, then access the original score bytes and version family.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~cpp
struct OstfpReadOnlyScore final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `OstfpVersionFamily family` | — |
| `ByteSequence score` | — |

**Used by** [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L17)

## OstfpResourceBinding

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpresourcebinding) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpresourcebinding) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpresourcebinding)

**When to use**　Locate the package asset referenced by a document resource ID.

**What you get**　Follow bindings by document, resource type and ID to find unresolved resources.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~cpp
struct OstfpResourceBinding final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string documentPath` | — |
| `std::string resourceKind` | — |
| `std::string resourceId` | — |
| `std::string assetId` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L28)

## OstfpStoredMember

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpstoredmember) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpstoredmember) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpstoredmember)

**When to use**　Locate one member in a ZIP and inspect its size.

**What you get**　Identify the member by path for reading or comparison with its declaration.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~cpp
struct OstfpStoredMember final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string path` | — |
| `std::uint64_t dataOffset` | — |
| `std::uint64_t byteLength` | — |
| `std::optional<ByteSequence> inflated` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L12)

## OstfpStoredZipInspection

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpstoredzipinspection) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpstoredzipinspection) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpstoredzipinspection)

**When to use**　Read scores and assets from a ZIP while checking their headers against their data.

**What you get**　Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~cpp
struct OstfpStoredZipInspection final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `const ByteSequence original` | — |
| `const std::vector<OstfpStoredMember> members` | — |
| `static constexpr std::string_view scope = "stored-zip32"` | — |
| `ByteSequence readMember(std::string_view path, std::uint64_t maxByteLength) const` | Read the files in the package in the specified path. |
| `ByteSequence readVerifiedMember(std::string_view path, const ArtifactIdentity& expected, std::uint64_t maxByteLength) const` | Following the test conditions, the data of the target ZIP members is collected. |

**Used by** [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) · [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) · [inspectOstfpZip](archive.md#inspectostfpzip) · [inspectOstfpZip](archive.md#inspectostfpzip-1)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L19)

## OstfpSuppliedExternalAsset

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpsuppliedexternalasset) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpsuppliedexternalasset) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpsuppliedexternalasset)

**When to use**　Supply host-selected external assets for checking.

**What you get**　Pair a Manifest asset ID with previously obtained immutable bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~cpp
struct OstfpSuppliedExternalAsset final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string id` | — |
| `ByteSequence bytes` | — |

**Used by** [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L288)

## ostfpUnicode15PathKey

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpunicode15pathkey) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpunicode15pathkey) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpunicode15pathkey)

**When to use**　Detect member paths that appear identical across Unicode spellings.

**What you get**　Check accepted path forms and build a comparison key. Use the original path to read the member.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Unicode 15 NFC validator and collision key for the OSTFP reader.

~~~cpp
std::string ostfpUnicode15PathKey(std::string_view path)
~~~

**Returns** `std::string`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_unicode15.hpp#L10) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L222)

## OstfpUnicodePathKey

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpunicodepathkey) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpunicodepathkey) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpunicodepathkey)

**When to use**　Detect member paths that appear identical across Unicode spellings.

**What you get**　Check accepted path forms and build a comparison key. Use the original path to read the member.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Validate Unicode 15 repertoire and NFC, then return the Unicode 15 full case-folded collision key. Reject invalid names with ByteError. The original UTF-8 bytes remain the member's lookup name.

~~~cpp
using OstfpUnicodePathKey = std::function<std::string(std::string_view)>
~~~

**Used by** [inspectOstfpZip](archive.md#inspectostfpzip-1)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L38)

## OstfpVersionFamily

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpversionfamily) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfpversionfamily) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpversionfamily)

**When to use**　Choose a reader for a declared score and package version combination.

**What you get**　Distinguish recognized version combinations from unsupported ones.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~cpp
enum class OstfpVersionFamily
~~~

**Public members**

| Declaration | Description |
|---|---|
| `baseline54` | — |
| `candidate60` | — |
| `unsupported` | — |

**Used by** [classifyOstfpVersions](archive.md#classifyostfpversions)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L11)

## OstfSampleFrameFraction

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfsampleframefraction) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfsampleframefraction) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfsampleframefraction)

**When to use**　Convert a score interval into an audio-buffer duration.

**What you get**　Get elapsed frames at the specified sample rate as a reduced fraction. The host chooses rounding.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfSampleFrameFraction final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::uint64_t numerator` | — |
| `std::uint64_t denominator` | — |

**Used by** [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) · [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L255)

## OstfScoreOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfscoreoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfscoreoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfscoreoverview)

**When to use**　Build the first timeline or chord-chart view in a C++ host.

**What you get**　Read the title, PPQ, tracks, notes, tempos, authored chords, scales and performance plan.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfScoreOverview final
~~~

**Public members**

| Declaration | Description |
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

**Used by** [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) · [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) · [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) · [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L225)

## OstfSectionOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfsectionoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfsectionoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfsectionoverview)

**When to use**　Display song sections such as an intro or chorus on the timeline.

**What you get**　Use the section ID, name, start and length to position its label and range.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfSectionOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `std::optional<std::string> role` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L125)

## OstfSongScaleOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfsongscaleoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfsongscaleoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfsongscaleoverview)

**When to use**　Inspect the scale authored for the entire song.

**What you get**　Read its ID, tonic, intervals and optional display name.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfSongScaleOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string id` | — |
| `OstfSpelledPitchClass tonic` | — |
| `std::vector<std::uint8_t> intervals` | — |
| `std::optional<std::string> label` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L193)

## OstfSpecialTrackOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfspecialtrackoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfspecialtrackoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfspecialtrackoverview)

**When to use**　Distinguish lyrics and voice tracks from ordinary note tracks.

**What you get**　Identify the specialized track type and its referenced document, voice or track.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfSpecialTrackOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::string kind` | — |
| `std::optional<std::string> documentId` | — |
| `std::optional<std::string> voiceId` | — |
| `std::optional<std::string> trackId` | — |
| `std::vector<std::string> voiceIds` | — |
| `std::vector<std::string> memberTrackIds` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L159)

## OstfSpelledPitchClass

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfspelledpitchclass) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfspelledpitchclass) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfspelledpitchclass)

**When to use**　Distinguish enharmonic spellings on a chord chart.

**What you get**　Preserve letter and accidental so C♯ and D♭ can be displayed as written.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfSpelledPitchClass final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `char step` | — |
| `std::int8_t alter` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L52)

## OstfTempoOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostftempooverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostftempooverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostftempooverview)

**When to use**　Place tempo changes on a tempo track.

**What you get**　Read the starting tick and BPM effective from that position.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfTempoOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::uint64_t atTick` | — |
| `double bpm` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L113)

## OstfTimelineOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostftimelineoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostftimelineoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostftimelineoverview)

**When to use**　Build the song timeline for display.

**What you get**　Place tempo and meter changes, sections and key changes on the same Score tick axis.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfTimelineOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::vector<OstfTempoOverview> tempos` | — |
| `std::vector<OstfMeterOverview> meters` | — |
| `std::optional<std::uint64_t> durationTicks` | — |
| `std::optional<std::uint64_t> barOriginTick` | — |
| `std::vector<OstfSectionOverview> sections` | — |
| `std::optional<OstfKeyOverview> initialKey` | — |
| `std::vector<OstfKeyChangeOverview> keyChanges` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L149)

## OstfTrackOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostftrackoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostftrackoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostftrackoverview)

**When to use**　Find the clips belonging to one part in the track list.

**What you get**　Read the track ID, name and associated clips together.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfTrackOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::size_t clipCount` | — |
| `std::vector<OstfClipOverview> clips` | — |
| `std::vector<OstfDirectionOverview> directions` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L105)

## OstfVendorDirectionOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvendordirectionoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvendordirectionoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvendordirectionoverview)

**When to use**　Pass a custom performance direction to a compatible extension.

**What you get**　Identify the direction by namespace, name and optional version.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfVendorDirectionOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string namespaceId` | — |
| `std::string name` | — |
| `std::optional<std::string> version` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L85)

## OstfVisitOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvisitoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvisitoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvisitoverview)

**When to use**　Identify the current pass when playback visits a bar twice.

**What you get**　Use the Visit ID to distinguish the occurrence in playback order.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfVisitOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string id` | — |
| `std::vector<OstfVisitSegmentOverview> segments` | — |
| `std::vector<OstfVisitPartOverview> parts` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L213)

## OstfVisitPartOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvisitpartoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvisitpartoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvisitpartoverview)

**When to use**　Inspect a part that changes playing instructions on the second pass.

**What you get**　Read the target track, playing method, declared role and overridden directions for that Visit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfVisitPartOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string trackId` | — |
| `std::string realization` | — |
| `std::optional<std::string> role` | — |
| `std::optional<std::vector<std::string>> replacesDirectionIds` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L206)

## OstfVisitSegmentOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvisitsegmentoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvisitsegmentoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvisitsegmentoverview)

**When to use**　Map the playback cursor to the score around a jump.

**What you get**　Convert positions using the interval's score start, playback start and length.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfVisitSegmentOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::uint64_t sourceStartTick` | — |
| `std::uint64_t performanceStartTick` | — |
| `std::uint64_t durationTicks` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L200)

## OstfVocalFreedomOverview

[JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvocalfreedomoverview) · [ES](../../../../es/sdk/reference/cpp/archive.md#ostfvocalfreedomoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvocalfreedomoverview)

**When to use**　Decide which voice permits changing lyrics or melody during variation.

**What you get**　Read the voice ID, lyric and melody policies, candidate phrase sets and other stored permissions.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~cpp
struct OstfVocalFreedomOverview final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string voiceId` | — |
| `std::string textPolicy` | — |
| `std::string melodyPolicy` | — |
| `std::string adherence` | — |
| `std::optional<std::string> vocalizationKind` | — |
| `std::vector<std::vector<std::string>> candidatePhraseSets` | — |

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L76)

## preflightOstfpExternalAssets

[JA](../../../../ja/sdk/reference/cpp/archive.md#preflightostfpexternalassets) · [ES](../../../../es/sdk/reference/cpp/archive.md#preflightostfpexternalassets) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#preflightostfpexternalassets)

**When to use**　Check external assets before playing the project.

**What you get**　Check the host-supplied asset ID, byte length and SHA-256 against the Manifest.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Check external asset readiness against a verified local Manifest without opening its URIs. The caller authorizes and supplies immutable bytes. Findings block use of the external assets. Archive, Manifest and argument failures use ByteError. This check does not resolve document bindings.

~~~cpp
OstfpExternalAssetAssessment preflightOstfpExternalAssets(const OstfpStoredZipInspection& archive, const std::vector<OstfpSuppliedExternalAsset>& supplied, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes, std::uint64_t maxSuppliedBytes)
~~~

**Returns** `OstfpExternalAssetAssessment`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L309) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory) · [Usage example](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L39)

## prepareOstfpReadOnlyScore

[JA](../../../../ja/sdk/reference/cpp/archive.md#prepareostfpreadonlyscore) · [ES](../../../../es/sdk/reference/cpp/archive.md#prepareostfpreadonlyscore) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#prepareostfpreadonlyscore)

**When to use**　Pass an embedded score to a read-only viewer.

**What you get**　Check the member and Score header, then access the original score bytes and version family.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify the package members and Score header before handing exact Score bytes to a read-only host view.

~~~cpp
OstfpReadOnlyScore prepareOstfpReadOnlyScore(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**Returns** `OstfpReadOnlyScore`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L282) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L88)

## readOstfpBoundResource

[JA](../../../../ja/sdk/reference/cpp/archive.md#readostfpboundresource) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfpboundresource) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfpboundresource)

**When to use**　Get asset bytes from a document-local resource ID.

**What you get**　Follow the binding by document path, resource type and ID. The Declared variant also checks the source document's declaration.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Resolve an explicit Manifest binding. The caller supplies the resource identity from its document parser.

~~~cpp
ByteSequence readOstfpBoundResource(const OstfpStoredZipInspection& archive, std::string_view documentPath, std::string_view resourceKind, std::string_view resourceId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L318) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L307)

## readOstfpDeclaredResource

[JA](../../../../ja/sdk/reference/cpp/archive.md#readostfpdeclaredresource) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfpdeclaredresource) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfpdeclaredresource)

**When to use**　Get asset bytes from a document-local resource ID.

**What you get**　Follow the binding by document path, resource type and ID. The Declared variant also checks the source document's declaration.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Verify the bound source declaration in Score, Production Session or Portable DSP.

~~~cpp
ByteSequence readOstfpDeclaredResource(const OstfpStoredZipInspection& archive, std::string_view documentPath, std::string_view resourceKind, std::string_view resourceId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L323) · [Usage example](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L345)

## readOstfpEmbeddedAsset

[JA](../../../../ja/sdk/reference/cpp/archive.md#readostfpembeddedasset) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfpembeddedasset) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfpembeddedasset)

**When to use**　Extract a packaged asset by its Manifest asset ID.

**What you get**　Check the local member declaration and retrieve the asset bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Read an embedded asset by its Manifest ID after verifying all local member claims.

~~~cpp
ByteSequence readOstfpEmbeddedAsset(const OstfpStoredZipInspection& archive, std::string_view assetId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L314) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L35)

## ReadOstfpRange

[JA](../../../../ja/sdk/reference/cpp/archive.md#readostfprange) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfprange) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfprange)

**When to use**　Display a project from a native host's file or stream within a size limit.

**What you get**　Read a snapshot of the supplied range. Host streams can provide a callback for range reads.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Copy an exact byte range into destination, returning false on a short read or an I/O error.

~~~cpp
using ReadOstfpRange = std::function<bool(std::uint64_t offset, std::uint8_t* destination, std::size_t size)>
~~~

**Used by** [readOstfpReadOnly](archive.md#readostfpreadonly)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L26)

## readOstfpReadOnly

[JA](../../../../ja/sdk/reference/cpp/archive.md#readostfpreadonly) · [ES](../../../../es/sdk/reference/cpp/archive.md#readostfpreadonly) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfpreadonly)

**When to use**　Display a project from a native host's file or stream within a size limit.

**What you get**　Read a snapshot of the supplied range. Host streams can provide a callback for range reads.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Read a bounded snapshot from a host stream, without transferring ownership of the stream.

~~~cpp
OstfpReadOnlyInspection readOstfpReadOnly(std::uint64_t byteLength, const ReadOstfpRange& read, const OstfpReadOnlyLimits& limits)
~~~

**Returns** `OstfpReadOnlyInspection`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L29) · [Usage example](../../../../../../sdk/cpp/tests/cmake_consumer/smoke.cpp#L48)

## SuppliedCoreResource

[JA](../../../../ja/sdk/reference/cpp/archive.md#suppliedcoreresource) · [ES](../../../../es/sdk/reference/cpp/archive.md#suppliedcoreresource) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#suppliedcoreresource)

**When to use**　Check a received file against a standalone score resource by ID.

**What you get**　Read the saved URI and the digest of the supplied bytes. A pin mismatch raises a diagnostic.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Measured identities for the standalone score and the file selected by its host.

~~~cpp
struct SuppliedCoreResource final
~~~

**Public members**

| Declaration | Description |
|---|---|
| `std::string resourceId` | — |
| `std::string kind` | — |
| `std::string uri` | — |
| `std::optional<std::string> declaredSha256` | — |
| `ArtifactIdentity scoreIdentity` | — |
| `ArtifactIdentity identity` | — |

**Used by** [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource)

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L328)

## verifyCandidateCompanionScorePins

[JA](../../../../ja/sdk/reference/cpp/archive.md#verifycandidatecompanionscorepins) · [ES](../../../../es/sdk/reference/cpp/archive.md#verifycandidatecompanionscorepins) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#verifycandidatecompanionscorepins)

**When to use**　Check whether sidecars still reference an older score.

**What you get**　Verify the score references in supported Production, Expression, DSP and Prepared Session documents.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify candidate Production, Expression, DSP and Prepared Distributed Session Score pins.

~~~cpp
void verifyCandidateCompanionScorePins(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**Returns** `void`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L278) · [Usage example](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L357)

## verifyOstfpManifestMembers

[JA](../../../../ja/sdk/reference/cpp/archive.md#verifyostfpmanifestmembers) · [ES](../../../../es/sdk/reference/cpp/archive.md#verifyostfpmanifestmembers) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#verifyostfpmanifestmembers)

**When to use**　Compare Manifest declarations with actual files before extraction or reuse.

**What you get**　Use verified member bindings to access the score or explicitly bound resources.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Check completeness and byte identity of the host-decoded local declarations.

~~~cpp
ByteSequence verifyOstfpManifestMembers(const OstfpStoredZipInspection& archive, const DecodeOstfpManifest& decode, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L51) · [Usage example](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L105)
