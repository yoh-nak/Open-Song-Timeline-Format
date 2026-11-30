# C++ · preview · Open packages and resolve resources

プロジェクトを開き、宣言・素材・参照をたどる。

[言語別索引 / Index](README.md)

## classifyOstfpVersions

![classifyOstfpVersions · function](../figures/cpp/api-classifyOstfpVersions.svg)

Match an exact version pair supported by the SDK member verifier.

~~~cpp
OstfpVersionFamily classifyOstfpVersions(std::string_view packageVersion, std::string_view scoreVersion) noexcept
~~~

**戻り値 / Returns** `OstfpVersionFamily`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L14) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L299)

## DecodeOstfpManifest

![DecodeOstfpManifest · type](../figures/cpp/api-DecodeOstfpManifest.svg)

Decode the supplied Manifest snapshot using the host's strict JSON parser.

~~~cpp
using DecodeOstfpManifest = std::function<OstfpManifestProjection(const ByteSequence&)>
~~~

**この型を使う操作 / Used by** [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L48)

## decodeOstfpManifestJson

![decodeOstfpManifestJson · function](../figures/cpp/api-decodeOstfpManifestJson.svg)

Decode local Manifest declarations using the optional jsoncons backend.

~~~cpp
OstfpManifestProjection decodeOstfpManifestJson(const ByteSequence& manifest)
~~~

**戻り値 / Returns** `OstfpManifestProjection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L282) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L86)

## identifyOstfpDeclaredVersions

![identifyOstfpDeclaredVersions · function](../figures/cpp/api-identifyOstfpDeclaredVersions.svg)

Inspect the declared versions for host routing. Document and member validation is a separate step.

~~~cpp
OstfpDeclaredVersions identifyOstfpDeclaredVersions(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes)
~~~

**戻り値 / Returns** `OstfpDeclaredVersions`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L14) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L242)

## identifyOstfScoreVersion

![identifyOstfScoreVersion · function](../figures/cpp/api-identifyOstfScoreVersion.svg)

Read the declared version of bounded standalone or embedded Score bytes.

~~~cpp
std::string identifyOstfScoreVersion(const ByteSequence& score)
~~~

**戻り値 / Returns** `std::string`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L23) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L241)

## InflateOstfpMember

![InflateOstfpMember · type](../figures/cpp/api-InflateOstfpMember.svg)

Inflate one raw stream. Return true only after consuming all input and filling exactly outputSize bytes.

~~~cpp
using InflateOstfpMember = std::function<bool(const std::uint8_t* input, std::size_t inputSize, std::uint8_t* output, std::size_t outputSize)>
~~~

**この型を使う操作 / Used by** [inspectOstfpZip](archive.md#inspectostfpzip) · [inspectOstfpZip](archive.md#inspectostfpzip-1) · [inspectOstfpZip32](archive.md#inspectostfpzip32)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L33)

## inflateOstfpWithZlib

![inflateOstfpWithZlib · function](../figures/cpp/api-inflateOstfpWithZlib.svg)

Optional zlib backend for inspectOstfpZip32.

~~~cpp
bool inflateOstfpWithZlib(const std::uint8_t* input, std::size_t inputSize, std::uint8_t* output, std::size_t outputSize)
~~~

**戻り値 / Returns** `bool`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_deflate_zlib.hpp#L10) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L234)

## inspectCandidatePreparedSessionRoute

![inspectCandidatePreparedSessionRoute · function](../figures/cpp/api-inspectCandidatePreparedSessionRoute.svg)

Verify candidate companion pins and return the selected session route, if present.

**用途**　Candidate Prepared Session Route — 保存状態を調べ、対象の情報を取り出す。

~~~cpp
std::optional<OstfpPreparedSessionRoute> inspectCandidatePreparedSessionRoute( const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値 / Returns** `std::optional<OstfpPreparedSessionRoute>`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L270) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L325)

## inspectOstfpPrefix

![inspectOstfpPrefix · function](../figures/cpp/api-inspectOstfpPrefix.svg)

Recognize the two leading local records without extracting any members.

**用途**　Ostfp Prefix — 保存状態を調べ、対象の情報を取り出す。

~~~cpp
inline OstfpPrefixInspection inspectOstfpPrefix(const ByteSequence::Bytes& source, std::uint64_t maxByteLength)
~~~

**戻り値 / Returns** `OstfpPrefixInspection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_prefix.hpp#L17) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_prefix.cpp#L10)

## inspectOstfpReadOnly

![inspectOstfpReadOnly · function](../figures/cpp/api-inspectOstfpReadOnly.svg)

Inspect a bounded OSTFP with the built-in ZIP, Unicode and JSON adapters. An empty overview delegates the declared version pair to the host's reader.

**用途**　Ostfp Read Only — 保存状態を調べ、対象の情報を取り出す。

~~~cpp
OstfpReadOnlyInspection inspectOstfpReadOnly(const ByteSequence::Bytes& bytes, const OstfpReadOnlyLimits& limits)
~~~

**戻り値 / Returns** `OstfpReadOnlyInspection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L23) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L66)

## inspectOstfpStoredZip

![inspectOstfpStoredZip · function](../figures/cpp/api-inspectOstfpStoredZip.svg)

Validate a stored ZIP32 archive with ordinary ASCII member paths.

**用途**　Ostfp Stored Zip — 保存状態を調べ、対象の情報を取り出す。

~~~cpp
OstfpStoredZipInspection inspectOstfpStoredZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes)
~~~

**戻り値 / Returns** `OstfpStoredZipInspection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L29) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_members_win.cpp#L26)

## inspectOstfpZip

![inspectOstfpZip · function](../figures/cpp/api-inspectOstfpZip.svg)

Validate single-disk ZIP32 or ZIP64 within the supplied in-memory limits.

**用途**　Ostfp Zip — 保存状態を調べ、対象の情報を取り出す。

~~~cpp
OstfpStoredZipInspection inspectOstfpZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate = {})
~~~

**戻り値 / Returns** `OstfpStoredZipInspection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L46) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L309)

## inspectOstfpZip

![inspectOstfpZip · function](../figures/cpp/api-inspectOstfpZip-1.svg)

Read with host-provided Unicode 15 path validation and collision keys.

**用途**　Ostfp Zip — 保存状態を調べ、対象の情報を取り出す。

~~~cpp
OstfpStoredZipInspection inspectOstfpZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate, const OstfpUnicodePathKey& unicodePathKey)
~~~

**戻り値 / Returns** `OstfpStoredZipInspection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L51) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L309)

## inspectOstfpZip32

![inspectOstfpZip32 · function](../figures/cpp/api-inspectOstfpZip32.svg)

Validate stored or Deflate ZIP32 members while retaining the exact original archive.

**用途**　Ostfp Zip32 — 保存状態を調べ、対象の情報を取り出す。

~~~cpp
OstfpStoredZipInspection inspectOstfpZip32(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate)
~~~

**戻り値 / Returns** `OstfpStoredZipInspection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L41) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L84)

## inspectOstfScoreOverview

![inspectOstfScoreOverview · function](../figures/cpp/api-inspectOstfScoreOverview.svg)

Validate the fields needed for a read-only Score overview.

**用途**　Ostf Score Overview — 保存状態を調べ、対象の情報を取り出す。

~~~cpp
OstfScoreOverview inspectOstfScoreOverview(const ByteSequence& score)
~~~

**戻り値 / Returns** `OstfScoreOverview`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L241) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L90)

## OstfChordVoicing

![OstfChordVoicing · struct](../figures/cpp/api-OstfChordVoicing.svg)

~~~cpp
struct OstfChordVoicing final
~~~

**公開メンバー / Members**

- `std::vector<std::uint8_t> pitches`
- `std::optional<std::vector<std::optional<std::uint8_t>>> velocities`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L175)

## OstfClipOverview

![OstfClipOverview · struct](../figures/cpp/api-OstfClipOverview.svg)

~~~cpp
struct OstfClipOverview final
~~~

**公開メンバー / Members**

- `std::string id`
- `std::optional<std::string> name`
- `std::uint64_t startTick`
- `std::uint64_t durationTicks`
- `bool enabled`
- `std::size_t noteCount`
- `std::vector<OstfNoteOverview> notes`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L36)

## OstfDirectionOverview

![OstfDirectionOverview · struct](../figures/cpp/api-OstfDirectionOverview.svg)

~~~cpp
struct OstfDirectionOverview final
~~~

**公開メンバー / Members**

- `std::string id`
- `std::string type`
- `std::uint64_t startTick`
- `std::optional<std::uint64_t> durationTicks`
- `std::optional<std::string> label`
- `std::optional<std::string> playingRole`
- `std::optional<OstfPitchRangeDirectionOverview> pitchRange`
- `std::optional<OstfImprovisationOverview> improvisation`
- `std::optional<OstfPhrasingOverview> phrasing`
- `std::optional<OstfVocalFreedomOverview> vocalFreedom`
- `std::optional<OstfVendorDirectionOverview> vendor`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L91)

## OstfEffectiveKeyScale

![OstfEffectiveKeyScale · struct](../figures/cpp/api-OstfEffectiveKeyScale.svg)

~~~cpp
struct OstfEffectiveKeyScale final
~~~

**公開メンバー / Members**

- `OstfSpelledPitchClass tonic`
- `std::vector<std::uint8_t> intervals`

**この型を使う操作 / Used by** [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L243)

## ostfEffectiveKeyScale

![ostfEffectiveKeyScale · function](../figures/cpp/api-ostfEffectiveKeyScale-1.svg)

Resolve a canonical effective Key scale at a Score tick. An ambiguous, absent or unsupported key returns nullopt.

~~~cpp
std::optional<OstfEffectiveKeyScale> ostfEffectiveKeyScale(const OstfScoreOverview& score, std::uint64_t tick)
~~~

**戻り値 / Returns** `std::optional<OstfEffectiveKeyScale>`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L249) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L80)

## ostfElapsedSampleFrames

![ostfElapsedSampleFrames · function](../figures/cpp/api-ostfElapsedSampleFrames.svg)

Return elapsed sample frames as a reduced exact fraction, subject to uint64 arithmetic limits.

~~~cpp
OstfSampleFrameFraction ostfElapsedSampleFrames(const OstfScoreOverview& score, std::uint64_t startTick, std::uint64_t endTick, std::uint32_t sampleRateHz)
~~~

**戻り値 / Returns** `OstfSampleFrameFraction`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L261) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L22)

## ostfElapsedScoreSeconds

![ostfElapsedScoreSeconds · function](../figures/cpp/api-ostfElapsedScoreSeconds.svg)

Integrate authored tempos over a half-open Score tick range for host display, in seconds. Throws if no tempo is effective at the start or the map cannot describe the interval.

~~~cpp
double ostfElapsedScoreSeconds(const OstfScoreOverview& score, std::uint64_t startTick, std::uint64_t endTick)
~~~

**戻り値 / Returns** `double`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L253) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L154)

## OstfHarmonySpan

![OstfHarmonySpan · struct](../figures/cpp/api-OstfHarmonySpan.svg)

~~~cpp
struct OstfHarmonySpan final
~~~

**公開メンバー / Members**

- `std::string id`
- `std::uint64_t startTick`
- `std::uint64_t durationTicks`
- `std::optional<std::string> label`
- `std::vector<OstfHarmonyTarget> targets`
- `std::optional<OstfSpelledPitchClass> tonic`
- `std::optional<OstfSpelledPitchClass> root`
- `std::optional<OstfSpelledPitchClass> bass`
- `std::vector<std::uint8_t> intervals`
- `std::optional<OstfChordVoicing> voicing`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L180)

## OstfHarmonyTarget

![OstfHarmonyTarget · struct](../figures/cpp/api-OstfHarmonyTarget.svg)

~~~cpp
struct OstfHarmonyTarget final
~~~

**公開メンバー / Members**

- `std::string type`
- `std::string id`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L170)

## OstfImprovisationOverview

![OstfImprovisationOverview · struct](../figures/cpp/api-OstfImprovisationOverview.svg)

~~~cpp
struct OstfImprovisationOverview final
~~~

**公開メンバー / Members**

- `std::string adherence`
- `std::string sourceType`
- `std::vector<std::string> scaleIds`
- `std::optional<OstfSpelledPitchClass> explicitTonic`
- `std::vector<std::uint8_t> explicitIntervals`
- `std::optional<std::string> explicitLabel`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L57)

## OstfKeyChangeOverview

![OstfKeyChangeOverview · struct](../figures/cpp/api-OstfKeyChangeOverview.svg)

~~~cpp
struct OstfKeyChangeOverview final
~~~

**公開メンバー / Members**

- `std::string id`
- `std::uint64_t atTick`
- `OstfKeyOverview key`
- `std::optional<std::string> label`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L142)

## OstfKeyOverview

![OstfKeyOverview · struct](../figures/cpp/api-OstfKeyOverview.svg)

~~~cpp
struct OstfKeyOverview final
~~~

**公開メンバー / Members**

- `std::string state`
- `std::optional<OstfSpelledPitchClass> tonic`
- `std::optional<std::string> mode`
- `std::optional<std::string> label`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L135)

## OstfMeterOverview

![OstfMeterOverview · struct](../figures/cpp/api-OstfMeterOverview.svg)

~~~cpp
struct OstfMeterOverview final
~~~

**公開メンバー / Members**

- `std::uint64_t atTick`
- `std::uint8_t numerator`
- `std::uint8_t denominator`
- `std::vector<std::uint8_t> beatGroups`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L118)

## OstfNoteOverview

![OstfNoteOverview · struct](../figures/cpp/api-OstfNoteOverview.svg)

~~~cpp
struct OstfNoteOverview final
~~~

**公開メンバー / Members**

- `std::string id`
- `std::int64_t relativeStartTick`
- `std::uint64_t startTick`
- `std::uint64_t durationTicks`
- `std::optional<std::uint8_t> pitch`
- `std::optional<std::string> soundSlotId`
- `std::optional<std::uint8_t> velocity`
- `bool enabled`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L25)

## OstfpDeclaredVersions

![OstfpDeclaredVersions · struct](../figures/cpp/api-OstfpDeclaredVersions.svg)

~~~cpp
struct OstfpDeclaredVersions final
~~~

**公開メンバー / Members**

- `std::string packageVersion`
- `std::string scoreVersion`

**この型を使う操作 / Used by** [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L8)

## OstfPerformancePlanOverview

![OstfPerformancePlanOverview · struct](../figures/cpp/api-OstfPerformancePlanOverview.svg)

~~~cpp
struct OstfPerformancePlanOverview final
~~~

**公開メンバー / Members**

- `std::string id`
- `std::string defaultRealization`
- `std::vector<OstfVisitOverview> visits`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L219)

## OstfPhrasingOverview

![OstfPhrasingOverview · struct](../figures/cpp/api-OstfPhrasingOverview.svg)

~~~cpp
struct OstfPhrasingOverview final
~~~

**公開メンバー / Members**

- `std::string adherence`
- `std::optional<std::pair<std::uint64_t, std::uint64_t>> phraseLengthTicks`
- `std::optional<std::pair<double, double>> onsetGroupsPerQuarter`
- `std::optional<std::string> development`
- `std::optional<std::string> contour`
- `std::optional<std::string> energyShape`
- `std::optional<std::string> motifRef`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L66)

## OstfPitchRangeDirectionOverview

![OstfPitchRangeDirectionOverview · struct](../figures/cpp/api-OstfPitchRangeDirectionOverview.svg)

~~~cpp
struct OstfPitchRangeDirectionOverview final
~~~

**公開メンバー / Members**

- `std::uint8_t lowPitch`
- `std::uint8_t highPitch`
- `std::string constraint`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L46)

## OstfpManifestProjection

![OstfpManifestProjection · struct](../figures/cpp/api-OstfpManifestProjection.svg)

~~~cpp
struct OstfpManifestProjection final
~~~

**公開メンバー / Members**

- `std::string packageFormat`
- `std::string packageVersion`
- `std::string scoreFormat`
- `std::string scoreVersion`
- `OstfpMemberDeclaration score`
- `std::vector<OstfpMemberDeclaration> documents`
- `std::vector<OstfpMemberDeclaration> assets`
- `std::vector<OstfpMemberDeclaration> history`
- `std::vector<OstfpResourceBinding> bindings`

**この型を使う操作 / Used by** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L35)

## OstfpMemberDeclaration

![OstfpMemberDeclaration · struct](../figures/cpp/api-OstfpMemberDeclaration.svg)

~~~cpp
struct OstfpMemberDeclaration final
~~~

**公開メンバー / Members**

- `std::string path`
- `std::string sha256`
- `std::optional<std::uint64_t> byteLength`
- `std::string assetId`
- `std::string purpose`
- `std::string mediaType`
- `std::string role`
- `std::string family`
- `std::string version`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L16)

## OstfpPrefixInspection

![OstfpPrefixInspection · struct](../figures/cpp/api-OstfpPrefixInspection.svg)

~~~cpp
struct OstfpPrefixInspection final
~~~

**公開メンバー / Members**

- `ByteSequence original`
- `static constexpr std::string_view scope = "local-header-prefix"`

**この型を使う操作 / Used by** [inspectOstfpPrefix](archive.md#inspectostfpprefix)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_prefix.hpp#L11)

## OstfpPreparedSessionRoute

![OstfpPreparedSessionRoute · struct](../figures/cpp/api-OstfpPreparedSessionRoute.svg)

~~~cpp
struct OstfpPreparedSessionRoute final
~~~

**公開メンバー / Members**

- `OstfPerformancePlanOverview plan`
- `std::size_t anchorIndex`

**この型を使う操作 / Used by** [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L264)

## OstfpReadOnlyInspection

![OstfpReadOnlyInspection · struct](../figures/cpp/api-OstfpReadOnlyInspection.svg)

~~~cpp
struct OstfpReadOnlyInspection final
~~~

**公開メンバー / Members**

- `OstfpDeclaredVersions versions`
- `std::optional<OstfScoreOverview> overview`

**この型を使う操作 / Used by** [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [readOstfpReadOnly](archive.md#readostfpreadonly)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L16)

## OstfpReadOnlyLimits

![OstfpReadOnlyLimits · struct](../figures/cpp/api-OstfpReadOnlyLimits.svg)

~~~cpp
struct OstfpReadOnlyLimits final
~~~

**公開メンバー / Members**

- `std::uint64_t archiveBytes`
- `std::uint64_t members`
- `std::uint64_t expandedBytes`
- `std::uint64_t manifestBytes`
- `std::uint64_t memberBytes`

**この型を使う操作 / Used by** [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [readOstfpReadOnly](archive.md#readostfpreadonly)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L8)

## OstfpReadOnlyScore

![OstfpReadOnlyScore · struct](../figures/cpp/api-OstfpReadOnlyScore.svg)

~~~cpp
struct OstfpReadOnlyScore final
~~~

**公開メンバー / Members**

- `OstfpVersionFamily family`
- `ByteSequence score`

**この型を使う操作 / Used by** [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L17)

## OstfpResourceBinding

![OstfpResourceBinding · struct](../figures/cpp/api-OstfpResourceBinding.svg)

~~~cpp
struct OstfpResourceBinding final
~~~

**公開メンバー / Members**

- `std::string documentPath`
- `std::string resourceKind`
- `std::string resourceId`
- `std::string assetId`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L28)

## OstfpStoredMember

![OstfpStoredMember · struct](../figures/cpp/api-OstfpStoredMember.svg)

~~~cpp
struct OstfpStoredMember final
~~~

**公開メンバー / Members**

- `std::string path`
- `std::uint64_t dataOffset`
- `std::uint64_t byteLength`
- `std::optional<ByteSequence> inflated`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L12)

## OstfpStoredZipInspection

![OstfpStoredZipInspection · struct](../figures/cpp/api-OstfpStoredZipInspection.svg)

~~~cpp
struct OstfpStoredZipInspection final
~~~

**公開メンバー / Members**

- `const ByteSequence original`
- `const std::vector<OstfpStoredMember> members`
- `static constexpr std::string_view scope = "stored-zip32"`
- `ByteSequence readMember(std::string_view path, std::uint64_t maxByteLength) const`
- `ByteSequence readVerifiedMember(std::string_view path, const ArtifactIdentity& expected, std::uint64_t maxByteLength) const`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![OstfpStoredZipInspection.readMember](../figures/cpp/api-OstfpStoredZipInspection.readMember.svg)
![OstfpStoredZipInspection.readVerifiedMember](../figures/cpp/api-OstfpStoredZipInspection.readVerifiedMember.svg)

</details>

**この型を使う操作 / Used by** [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) · [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) · [inspectOstfpZip](archive.md#inspectostfpzip) · [inspectOstfpZip](archive.md#inspectostfpzip-1)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L19)

## ostfpUnicode15PathKey

![ostfpUnicode15PathKey · function](../figures/cpp/api-ostfpUnicode15PathKey.svg)

Unicode 15 NFC validator and collision key for the OSTFP reader.

~~~cpp
std::string ostfpUnicode15PathKey(std::string_view path)
~~~

**戻り値 / Returns** `std::string`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_unicode15.hpp#L10) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L222)

## OstfpUnicodePathKey

![OstfpUnicodePathKey · type](../figures/cpp/api-OstfpUnicodePathKey.svg)

Validate Unicode 15 repertoire and NFC, then return the Unicode 15 full case-folded collision key. Reject invalid names with ByteError. The original UTF-8 bytes remain the member's lookup name.

~~~cpp
using OstfpUnicodePathKey = std::function<std::string(std::string_view)>
~~~

**この型を使う操作 / Used by** [inspectOstfpZip](archive.md#inspectostfpzip-1)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L38)

## OstfpVersionFamily

![OstfpVersionFamily · enum class](../figures/cpp/api-OstfpVersionFamily.svg)

~~~cpp
enum class OstfpVersionFamily
~~~

**公開メンバー / Members**

- `baseline54`
- `candidate60`
- `unsupported`

**この型を使う操作 / Used by** [classifyOstfpVersions](archive.md#classifyostfpversions)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L11)

## OstfSampleFrameFraction

![OstfSampleFrameFraction · struct](../figures/cpp/api-OstfSampleFrameFraction.svg)

~~~cpp
struct OstfSampleFrameFraction final
~~~

**公開メンバー / Members**

- `std::uint64_t numerator`
- `std::uint64_t denominator`

**この型を使う操作 / Used by** [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L255)

## OstfScoreOverview

![OstfScoreOverview · struct](../figures/cpp/api-OstfScoreOverview.svg)

~~~cpp
struct OstfScoreOverview final
~~~

**公開メンバー / Members**

- `std::string version`
- `std::string title`
- `std::uint32_t ppq`
- `std::vector<OstfTrackOverview> tracks`
- `OstfTimelineOverview timeline`
- `std::optional<std::string> primaryMelodyTrackId`
- `std::optional<std::string> primaryLyricDocumentId`
- `std::vector<OstfSpecialTrackOverview> specialTracks`
- `std::vector<OstfHarmonySpan> chords`
- `std::vector<OstfHarmonySpan> scales`
- `std::optional<OstfSongScaleOverview> songScale`
- `std::vector<OstfPerformancePlanOverview> performancePlans`

**この型を使う操作 / Used by** [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) · [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) · [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) · [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L225)

## OstfSectionOverview

![OstfSectionOverview · struct](../figures/cpp/api-OstfSectionOverview.svg)

~~~cpp
struct OstfSectionOverview final
~~~

**公開メンバー / Members**

- `std::string id`
- `std::string name`
- `std::uint64_t startTick`
- `std::uint64_t durationTicks`
- `std::optional<std::string> role`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L125)

## OstfSongScaleOverview

![OstfSongScaleOverview · struct](../figures/cpp/api-OstfSongScaleOverview.svg)

~~~cpp
struct OstfSongScaleOverview final
~~~

**公開メンバー / Members**

- `std::string id`
- `OstfSpelledPitchClass tonic`
- `std::vector<std::uint8_t> intervals`
- `std::optional<std::string> label`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L193)

## OstfSpecialTrackOverview

![OstfSpecialTrackOverview · struct](../figures/cpp/api-OstfSpecialTrackOverview.svg)

~~~cpp
struct OstfSpecialTrackOverview final
~~~

**公開メンバー / Members**

- `std::string id`
- `std::string name`
- `std::string kind`
- `std::optional<std::string> documentId`
- `std::optional<std::string> voiceId`
- `std::optional<std::string> trackId`
- `std::vector<std::string> voiceIds`
- `std::vector<std::string> memberTrackIds`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L159)

## OstfSpelledPitchClass

![OstfSpelledPitchClass · struct](../figures/cpp/api-OstfSpelledPitchClass.svg)

~~~cpp
struct OstfSpelledPitchClass final
~~~

**公開メンバー / Members**

- `char step`
- `std::int8_t alter`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L52)

## OstfTempoOverview

![OstfTempoOverview · struct](../figures/cpp/api-OstfTempoOverview.svg)

~~~cpp
struct OstfTempoOverview final
~~~

**公開メンバー / Members**

- `std::uint64_t atTick`
- `double bpm`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L113)

## OstfTimelineOverview

![OstfTimelineOverview · struct](../figures/cpp/api-OstfTimelineOverview.svg)

~~~cpp
struct OstfTimelineOverview final
~~~

**公開メンバー / Members**

- `std::vector<OstfTempoOverview> tempos`
- `std::vector<OstfMeterOverview> meters`
- `std::optional<std::uint64_t> durationTicks`
- `std::optional<std::uint64_t> barOriginTick`
- `std::vector<OstfSectionOverview> sections`
- `std::optional<OstfKeyOverview> initialKey`
- `std::vector<OstfKeyChangeOverview> keyChanges`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L149)

## OstfTrackOverview

![OstfTrackOverview · struct](../figures/cpp/api-OstfTrackOverview.svg)

~~~cpp
struct OstfTrackOverview final
~~~

**公開メンバー / Members**

- `std::string id`
- `std::string name`
- `std::size_t clipCount`
- `std::vector<OstfClipOverview> clips`
- `std::vector<OstfDirectionOverview> directions`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L105)

## OstfVendorDirectionOverview

![OstfVendorDirectionOverview · struct](../figures/cpp/api-OstfVendorDirectionOverview.svg)

~~~cpp
struct OstfVendorDirectionOverview final
~~~

**公開メンバー / Members**

- `std::string namespaceId`
- `std::string name`
- `std::optional<std::string> version`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L85)

## OstfVisitOverview

![OstfVisitOverview · struct](../figures/cpp/api-OstfVisitOverview.svg)

~~~cpp
struct OstfVisitOverview final
~~~

**公開メンバー / Members**

- `std::string id`
- `std::vector<OstfVisitSegmentOverview> segments`
- `std::vector<OstfVisitPartOverview> parts`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L213)

## OstfVisitPartOverview

![OstfVisitPartOverview · struct](../figures/cpp/api-OstfVisitPartOverview.svg)

~~~cpp
struct OstfVisitPartOverview final
~~~

**公開メンバー / Members**

- `std::string trackId`
- `std::string realization`
- `std::optional<std::string> role`
- `std::optional<std::vector<std::string>> replacesDirectionIds`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L206)

## OstfVisitSegmentOverview

![OstfVisitSegmentOverview · struct](../figures/cpp/api-OstfVisitSegmentOverview.svg)

~~~cpp
struct OstfVisitSegmentOverview final
~~~

**公開メンバー / Members**

- `std::uint64_t sourceStartTick`
- `std::uint64_t performanceStartTick`
- `std::uint64_t durationTicks`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L200)

## OstfVocalFreedomOverview

![OstfVocalFreedomOverview · struct](../figures/cpp/api-OstfVocalFreedomOverview.svg)

~~~cpp
struct OstfVocalFreedomOverview final
~~~

**公開メンバー / Members**

- `std::string voiceId`
- `std::string textPolicy`
- `std::string melodyPolicy`
- `std::string adherence`
- `std::optional<std::string> vocalizationKind`
- `std::vector<std::vector<std::string>> candidatePhraseSets`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L76)

## prepareOstfpReadOnlyScore

![prepareOstfpReadOnlyScore · function](../figures/cpp/api-prepareOstfpReadOnlyScore.svg)

Verify the package members and Score header before handing exact Score bytes to a read-only host view.

~~~cpp
OstfpReadOnlyScore prepareOstfpReadOnlyScore(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値 / Returns** `OstfpReadOnlyScore`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L278) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L88)

## readOstfpBoundResource

![readOstfpBoundResource · function](../figures/cpp/api-readOstfpBoundResource.svg)

Resolve an explicit Manifest binding. The caller supplies the resource identity from its document parser.

**用途**　Ostfp Bound Resource — 指定した入力から保存済みの情報を読み取る。

~~~cpp
ByteSequence readOstfpBoundResource(const OstfpStoredZipInspection& archive, std::string_view documentPath, std::string_view resourceKind, std::string_view resourceId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L289) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L307)

## readOstfpDeclaredResource

![readOstfpDeclaredResource · function](../figures/cpp/api-readOstfpDeclaredResource.svg)

Verify the bound source declaration in Score, Production Session or Portable DSP.

**用途**　Ostfp Declared Resource — 指定した入力から保存済みの情報を読み取る。

~~~cpp
ByteSequence readOstfpDeclaredResource(const OstfpStoredZipInspection& archive, std::string_view documentPath, std::string_view resourceKind, std::string_view resourceId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L294) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L311)

## readOstfpEmbeddedAsset

![readOstfpEmbeddedAsset · function](../figures/cpp/api-readOstfpEmbeddedAsset.svg)

Read an embedded asset by its Manifest ID after verifying all local member claims.

**用途**　Ostfp Embedded Asset — 指定した入力から保存済みの情報を読み取る。

~~~cpp
ByteSequence readOstfpEmbeddedAsset(const OstfpStoredZipInspection& archive, std::string_view assetId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L285) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L35)

## ReadOstfpRange

![ReadOstfpRange · type](../figures/cpp/api-ReadOstfpRange.svg)

Copy an exact byte range into destination, returning false on a short read or an I/O error.

~~~cpp
using ReadOstfpRange = std::function<bool(std::uint64_t offset, std::uint8_t* destination, std::size_t size)>
~~~

**この型を使う操作 / Used by** [readOstfpReadOnly](archive.md#readostfpreadonly)

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L26)

## readOstfpReadOnly

![readOstfpReadOnly · function](../figures/cpp/api-readOstfpReadOnly.svg)

Read a bounded snapshot from a host stream, without transferring ownership of the stream.

**用途**　Ostfp Read Only — 指定した入力から保存済みの情報を読み取る。

~~~cpp
OstfpReadOnlyInspection readOstfpReadOnly(std::uint64_t byteLength, const ReadOstfpRange& read, const OstfpReadOnlyLimits& limits)
~~~

**戻り値 / Returns** `OstfpReadOnlyInspection`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L29) · [実際の呼び出し / Example](../../../sdk/cpp/tests/cmake_consumer/smoke.cpp#L20)

## verifyCandidateCompanionScorePins

![verifyCandidateCompanionScorePins · function](../figures/cpp/api-verifyCandidateCompanionScorePins.svg)

Verify candidate Production, Expression, DSP and Prepared Distributed Session Score pins.

**用途**　Candidate Companion Score Pins — 参照・識別情報・条件の一致を確認する。

~~~cpp
void verifyCandidateCompanionScorePins(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値 / Returns** `void`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L274) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp_read_only.cpp#L323)

## verifyOstfpManifestMembers

![verifyOstfpManifestMembers · function](../figures/cpp/api-verifyOstfpManifestMembers.svg)

Check completeness and byte identity of the host-decoded local declarations.

**用途**　Ostfp Manifest Members — 参照・識別情報・条件の一致を確認する。

~~~cpp
ByteSequence verifyOstfpManifestMembers(const OstfpStoredZipInspection& archive, const DecodeOstfpManifest& decode, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L51) · [実際の呼び出し / Example](../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L105)
