# Rust · preview · Open packages and resolve resources

[![English](../../../../../images/nav/lang-en.svg)](archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/rust/archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/rust/archive.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/rust/archive.md)



Open packages and resolve resources

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [decode_ostfp_manifest_json](#decode_ostfp_manifest_json) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [inspect_ostfp_manifest_bindings](#inspect_ostfp_manifest_bindings) | Compare Manifest declarations with actual files before extraction or reuse. | Use verified member bindings to access the score or explicitly bound resources. |
| [inspect_ostfp_prefix](#inspect_ostfp_prefix) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [inspect_ostfp_stored_zip](#inspect_ostfp_stored_zip) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspect_ostfp_zip](#inspect_ostfp_zip) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [inspect_ostfp_zip32](#inspect_ostfp_zip32) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [OstfpExternalAssetAssessment](#ostfpexternalassetassessment) | Distinguish required asset failures from missing optional assets | Read the source archive identity, diagnostics and unresolved optional asset IDs. |
| [OstfpExternalAssetFinding](#ostfpexternalassetfinding) | Locate an external asset verification failure | Read the diagnostic code, target ID, JSON Pointer and cause. |
| [OstfpManifestProjection](#ostfpmanifestprojection) | Locate a score and its assets using the Manifest in a ZIP. | Use strictly parsed declarations to check member and resource bindings. |
| [OstfpMemberDeclaration](#ostfpmemberdeclaration) | Locate one member in a ZIP and inspect its size. | Identify the member by path for reading or comparison with its declaration. |
| [OstfpPrefixInspection](#ostfpprefixinspection) | Recognize the leading entries of an OSTFP archive during file detection. | Read the recognition result for mimetype and Manifest. Full member verification is a separate operation. |
| [OstfpPreparedRoute](#ostfppreparedroute) | Choose a playback route while preparing a session. | Consult the saved route declarations to determine the start position and route. |
| [OstfpPreparedRouteDetails](#ostfppreparedroutedetails) | Choose a playback route while preparing a session. | Consult the saved route declarations to determine the start position and route. |
| [OstfpPreparedSegment](#ostfppreparedsegment) | Map the playback cursor to the score around a jump. | Convert positions using the interval's score start, playback start and length. |
| [OstfpPreparedVisit](#ostfppreparedvisit) | Identify the current pass when playback visits a bar twice. | Use the Visit ID to distinguish the occurrence in playback order. |
| [OstfpStoredMember](#ostfpstoredmember) | Locate one member in a ZIP and inspect its size. | Identify the member by path for reading or comparison with its declaration. |
| [OstfpStoredZipInspection](#ostfpstoredzipinspection) | Read scores and assets from a ZIP while checking their headers against their data. | Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset. |
| [OstfpVerifiedBindings](#ostfpverifiedbindings) | Compare Manifest declarations with actual files before extraction or reuse. | Use verified member bindings to access the score or explicitly bound resources. |
| [preflight_ostfp_external_assets](#preflight_ostfp_external_assets) | Check external assets before playing the project | Check the host-supplied asset ID, byte length and SHA-256 against the Manifest. |
| [verify_ostfp_manifest_members](#verify_ostfp_manifest_members) | Compare Manifest declarations with actual files before extraction or reuse. | Use verified member bindings to access the score or explicitly bound resources. |

## decode_ostfp_manifest_json

[JA](../../../../ja/sdk/reference/rust/archive.md#decode_ostfp_manifest_json) · [ES](../../../../es/sdk/reference/rust/archive.md#decode_ostfp_manifest_json) · [ZH](../../../../zh/sdk/reference/rust/archive.md#decode_ostfp_manifest_json)

**When to use**　Locate a score and its assets using the Manifest in a ZIP.

**What you get**　Use strictly parsed declarations to check member and resource bindings.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Decode the local member projection, rejecting duplicate JSON keys at every depth.

~~~rust
pub fn decode_ostfp_manifest_json(bytes: &[u8]) -> Result<OstfpManifestProjection, ByteError>
~~~

**Returns** `Result<OstfpManifestProjection, ByteError>`

[Declaration](../../../../../../sdk/rust/src/manifest_json.rs#L304)

## inspect_ostfp_manifest_bindings

[JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_manifest_bindings) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_manifest_bindings) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_manifest_bindings)

**When to use**　Compare Manifest declarations with actual files before extraction or reuse.

**What you get**　Use verified member bindings to access the score or explicitly bound resources.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Verify Manifest members and index explicit local bindings using the bundled decoder and digest.  This API checks Manifest references. The caller is responsible for verifying resource declarations in the source documents before using their bindings.

~~~rust
pub fn inspect_ostfp_manifest_bindings( archive: &OstfpStoredZipInspection, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<OstfpVerifiedBindings<'_>, ByteError>
~~~

**Returns** `Result<OstfpVerifiedBindings<'_>, ByteError>`

[Declaration](../../../../../../sdk/rust/src/manifest.rs#L385)

## inspect_ostfp_prefix

[JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_prefix) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_prefix) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_prefix)

**When to use**　Recognize the leading entries of an OSTFP archive during file detection.

**What you get**　Read the recognition result for mimetype and Manifest. Full member verification is a separate operation.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Recognize a stored mimetype header and the following Manifest header.  Only local header identification is performed. Archive member validation is separate.

~~~rust
pub fn inspect_ostfp_prefix( source: &[u8], max_byte_length: u64, ) -> Result<OstfpPrefixInspection, ByteError>
~~~

**Returns** `Result<OstfpPrefixInspection, ByteError>`

[Declaration](../../../../../../sdk/rust/src/ostfp.rs#L53) · [Operation contract](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspect_ostfp_stored_zip

[JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_stored_zip) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_stored_zip) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_stored_zip)

**When to use**　Read scores and assets from a ZIP while checking their headers against their data.

**What you get**　Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Inspect a single-disk ZIP32 OSTFP with stored, ordinary ASCII file members.

~~~rust
pub fn inspect_ostfp_stored_zip( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**Returns** `Result<OstfpStoredZipInspection, ByteError>`

[Declaration](../../../../../../sdk/rust/src/stored_zip.rs#L195) · [Usage example](../../../../../../sdk/rust/examples/check_ostfp_external_assets.rs#L46)

## inspect_ostfp_zip

[JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_zip) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_zip) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_zip)

**When to use**　Read scores and assets from a ZIP while checking their headers against their data.

**What you get**　Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Validate single-disk ZIP32 or ZIP64, using the same raw Deflate callback contract as ZIP32.

~~~rust
pub fn inspect_ostfp_zip( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, mut inflate: impl FnMut(&[u8], &mut [u8]) -> bool, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**Returns** `bool, ) -> Result<OstfpStoredZipInspection, ByteError>`

[Declaration](../../../../../../sdk/rust/src/stored_zip.rs#L219)

## inspect_ostfp_zip32

[JA](../../../../ja/sdk/reference/rust/archive.md#inspect_ostfp_zip32) · [ES](../../../../es/sdk/reference/rust/archive.md#inspect_ostfp_zip32) · [ZH](../../../../zh/sdk/reference/rust/archive.md#inspect_ostfp_zip32)

**When to use**　Read scores and assets from a ZIP while checking their headers against their data.

**What you get**　Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Validate stored and Deflate members in single-disk ZIP32.  The inflater receives raw Deflate bytes and a fixed-size output slice. It returns true only if the stream ended after consuming all input and writing all output.

~~~rust
pub fn inspect_ostfp_zip32( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, mut inflate: impl FnMut(&[u8], &mut [u8]) -> bool, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**Returns** `bool, ) -> Result<OstfpStoredZipInspection, ByteError>`

[Declaration](../../../../../../sdk/rust/src/stored_zip.rs#L208)

## OstfpExternalAssetAssessment

[JA](../../../../ja/sdk/reference/rust/archive.md#ostfpexternalassetassessment) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpexternalassetassessment) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpexternalassetassessment)

**When to use**　Distinguish required asset failures from missing optional assets.

**What you get**　Read the source archive identity, diagnostics and unresolved optional asset IDs.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Bounded asset check results tied to the exact original OSTFP bytes.

~~~rust
pub struct OstfpExternalAssetAssessment
~~~

**Public members**

| Declaration | Description |
|---|---|
| `archive_sha256: [u8; 32]` | — |
| `archive_byte_length: u64` | — |
| `findings: Vec<OstfpExternalAssetFinding>` | — |
| `unresolved_optional_asset_ids: Vec<String>` | — |

**Used by** [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets)

[Declaration](../../../../../../sdk/rust/src/manifest.rs#L258) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory)

## OstfpExternalAssetFinding

[JA](../../../../ja/sdk/reference/rust/archive.md#ostfpexternalassetfinding) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpexternalassetfinding) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpexternalassetfinding)

**When to use**　Locate an external asset verification failure.

**What you get**　Read the diagnostic code, target ID, JSON Pointer and cause.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

A failed external asset check with a stable code and Manifest location.

~~~rust
pub struct OstfpExternalAssetFinding
~~~

**Public members**

| Declaration | Description |
|---|---|
| `error: ByteError` | — |
| `target_id: String` | — |
| `pointer: String` | — |
| `cause: &'static str` | — |

[Declaration](../../../../../../sdk/rust/src/manifest.rs#L249)

## OstfpManifestProjection

[JA](../../../../ja/sdk/reference/rust/archive.md#ostfpmanifestprojection) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpmanifestprojection) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpmanifestprojection)

**When to use**　Locate a score and its assets using the Manifest in a ZIP.

**What you get**　Use strictly parsed declarations to check member and resource bindings.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

The portion of a strict host-decoded Manifest used for verifying member identities.

~~~rust
pub struct OstfpManifestProjection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `package_format: String` | — |
| `package_version: String` | — |
| `score_format: String` | — |
| `score_version: String` | — |
| `score: OstfpMemberDeclaration` | — |
| `documents: Vec<OstfpMemberDeclaration>` | — |
| `assets: Vec<OstfpMemberDeclaration>` | — |
| `history: Vec<OstfpMemberDeclaration>` | — |

**Used by** [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) · [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members)

[Declaration](../../../../../../sdk/rust/src/manifest.rs#L16)

## OstfpMemberDeclaration

[JA](../../../../ja/sdk/reference/rust/archive.md#ostfpmemberdeclaration) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpmemberdeclaration) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpmemberdeclaration)

**When to use**　Locate one member in a ZIP and inspect its size.

**What you get**　Identify the member by path for reading or comparison with its declaration.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

A local member's identity declared by an OSTFP Manifest.

~~~rust
pub struct OstfpMemberDeclaration
~~~

**Public members**

| Declaration | Description |
|---|---|
| `path: String` | — |
| `sha256: [u8; 32]` | — |
| `byte_length: Option<u64>` | — |

[Declaration](../../../../../../sdk/rust/src/manifest.rs#L8)

## OstfpPrefixInspection

[JA](../../../../ja/sdk/reference/rust/archive.md#ostfpprefixinspection) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpprefixinspection) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpprefixinspection)

**When to use**　Recognize the leading entries of an OSTFP archive during file detection.

**What you get**　Read the recognition result for mimetype and Manifest. Full member verification is a separate operation.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Original OSTFP bytes after checking the first two local headers.

~~~rust
pub struct OstfpPrefixInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |

**Used by** [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[Declaration](../../../../../../sdk/rust/src/ostfp.rs#L8)

## OstfpPreparedRoute

[JA](../../../../ja/sdk/reference/rust/archive.md#ostfppreparedroute) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfppreparedroute) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfppreparedroute)

**When to use**　Choose a playback route while preparing a session.

**What you get**　Consult the saved route declarations to determine the start position and route.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Verified finite route and the index of the snapshot's anchor Visit.

~~~rust
pub struct OstfpPreparedRoute
~~~

**Public members**

| Declaration | Description |
|---|---|
| `anchor_index: usize` | — |
| `visits: Vec<OstfpPreparedVisit>` | — |

[Declaration](../../../../../../sdk/rust/src/manifest.rs#L48)

## OstfpPreparedRouteDetails

[JA](../../../../ja/sdk/reference/rust/archive.md#ostfppreparedroutedetails) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfppreparedroutedetails) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfppreparedroutedetails)

**When to use**　Choose a playback route while preparing a session.

**What you get**　Consult the saved route declarations to determine the start position and route.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Verified route with one segment list per Visit, in playback order.

~~~rust
pub struct OstfpPreparedRouteDetails
~~~

**Public members**

| Declaration | Description |
|---|---|
| `route: OstfpPreparedRoute` | — |
| `visit_segments: Vec<Vec<OstfpPreparedSegment>>` | — |

[Declaration](../../../../../../sdk/rust/src/manifest.rs#L63)

## OstfpPreparedSegment

[JA](../../../../ja/sdk/reference/rust/archive.md#ostfppreparedsegment) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfppreparedsegment) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfppreparedsegment)

**When to use**　Map the playback cursor to the score around a jump.

**What you get**　Convert positions using the interval's score start, playback start and length.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

One source interval projected into the finite performance clock.

~~~rust
pub struct OstfpPreparedSegment
~~~

**Public members**

| Declaration | Description |
|---|---|
| `source_start_tick: u64` | — |
| `performance_start_tick: u64` | — |
| `duration_ticks: u64` | — |

[Declaration](../../../../../../sdk/rust/src/manifest.rs#L55)

## OstfpPreparedVisit

[JA](../../../../ja/sdk/reference/rust/archive.md#ostfppreparedvisit) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfppreparedvisit) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfppreparedvisit)

**When to use**　Identify the current pass when playback visits a bar twice.

**What you get**　Use the Visit ID to distinguish the occurrence in playback order.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

One prepared Visit in performance order. Positions and duration are in Score ticks.

~~~rust
pub struct OstfpPreparedVisit
~~~

**Public members**

| Declaration | Description |
|---|---|
| `visit_id: String` | — |
| `source_tick: u64` | — |
| `performance_tick: u64` | — |
| `duration_ticks: u64` | — |

[Declaration](../../../../../../sdk/rust/src/manifest.rs#L39)

## OstfpStoredMember

[JA](../../../../ja/sdk/reference/rust/archive.md#ostfpstoredmember) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpstoredmember) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpstoredmember)

**When to use**　Locate one member in a ZIP and inspect its size.

**What you get**　Identify the member by path for reading or comparison with its declaration.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~rust
pub struct OstfpStoredMember
~~~

**Public members**

| Declaration | Description |
|---|---|
| `pub fn path(&self) -> &str` | Check the passes within the package stored by members. |
| `pub fn byte_length(&self) -> u64` | Check the asset and the original byte number and determine the scope to read. |

[Declaration](../../../../../../sdk/rust/src/stored_zip.rs#L11)

## OstfpStoredZipInspection

[JA](../../../../ja/sdk/reference/rust/archive.md#ostfpstoredzipinspection) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpstoredzipinspection) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpstoredzipinspection)

**When to use**　Read scores and assets from a ZIP while checking their headers against their data.

**What you get**　Access inspected members using the entry point for stored ZIP32, Deflate ZIP32 or the supported ZIP64 subset.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~rust
pub struct OstfpStoredZipInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `pub fn original(&self) -> &ByteSequence` | Repeat the work of the ZIP used for testing. |
| `pub fn members(&self) -> &[OstfpStoredMember]` | List members within ZIP and select the file to remove. |
| `pub fn read_member(&self, path: &str, max_byte_length: u64) -> Result<Option<&[u8]>, ByteError>` | Read the files in the package in the specified path. |

**Used by** [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) · [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) · [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) · [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) · [preflight_ostfp_external_assets](archive.md#preflight_ostfp_external_assets)

[Declaration](../../../../../../sdk/rust/src/stored_zip.rs#L28)

## OstfpVerifiedBindings

[JA](../../../../ja/sdk/reference/rust/archive.md#ostfpverifiedbindings) · [ES](../../../../es/sdk/reference/rust/archive.md#ostfpverifiedbindings) · [ZH](../../../../zh/sdk/reference/rust/archive.md#ostfpverifiedbindings)

**When to use**　Compare Manifest declarations with actual files before extraction or reuse.

**What you get**　Use verified member bindings to access the score or explicitly bound resources.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Local Manifest bindings backed by byte-verified archive members.

~~~rust
pub struct OstfpVerifiedBindings<'a>
~~~

**Public members**

| Declaration | Description |
|---|---|
| `pub fn score(&self) -> &'a [u8]` | See the score from the project tested. |
| `pub fn score_overview(&self) -> Result<crate::ScoreOverview, ByteError>` | Show a time line and track summary from the score of the package. Read the overview from the caller's verified Score member. |
| `pub fn score_performance_plan_route(&self, plan_id: &str) -> Result<crate::ScorePerformancePlanRoute, ByteError>` | Follow a limited play plan and see which areas of the score are played in what order. Read one finite plan directly from the verified package Score member. |
| `pub fn embedded_asset(&self, id: &str) -> Option<&'a [u8]>` | Remove the asset packed in the package. |
| `pub fn bound_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Option<&'a [u8]>` | Identify and use the asset referred to in the document. Resolve an exact Manifest binding from a document resource identity. |
| `pub fn declared_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Result<Option<&'a [u8]>, ByteError>` | Check the reference information on the declared asset. Also verify the resource declaration and, for 5.4 Reproducibility, its dependency graph. |
| `pub fn reproducibility_resources(&self, document_path: &str, resource_id: &str) -> Result<Option<Vec<(String, &'a [u8])>>, ByteError>` | Find the materials used to verify reproductivity within the project. Look up the root and its transitive 5.4 Reproducibility dependencies. The root comes first, followed by dependencies in depth-first declaration order. A shared dependency appears once. An absent root binding returns `None`. A missing or mismatched dependency binding fails the entire lookup. |
| `pub fn verify_all_resource_declarations(&self) -> Result<(), ByteError>` | The asset project has been declared as an asset. Check every explicit binding against its owning document. Unsupported source profiles produce an error. Unbound declarations and whole-document semantics are outside this check. |
| `pub fn verify_candidate_companion_score_pins(&self) -> Result<(), ByteError>` | Make sure that the score referred to in the accompanying document and the score in the package match. Check Score pins and any Production Session pins in the candidate Production Session, Expression and DSP documents. For Prepared Distributed Session, check the Score identity and the plan/Visit reference. |
| `pub fn candidate_prepared_route(&self) -> Result<Option<OstfpPreparedRoute>, ByteError>` | Check the starting conditions and play routes saved in the prepared session. Check candidate companion pins and return the prepared route, if present. |
| `pub fn candidate_prepared_route_details(&self) -> Result<Option<OstfpPreparedRouteDetails>, ByteError>` | Check the starting conditions and play routes saved in the prepared session. Check candidate companion pins and project all source intervals in playback order. |
| `pub fn verify_candidate_package_evidence(&self) -> Result<(), ByteError>` | Check the basis and response of the subject material on the package. Check both candidate Package Evidence roles against the active Manifest projection. JSON object order is ignored and decimal values are compared without binary rounding. |

**Used by** [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings)

[Declaration](../../../../../../sdk/rust/src/manifest.rs#L69)

## preflight_ostfp_external_assets

[JA](../../../../ja/sdk/reference/rust/archive.md#preflight_ostfp_external_assets) · [ES](../../../../es/sdk/reference/rust/archive.md#preflight_ostfp_external_assets) · [ZH](../../../../zh/sdk/reference/rust/archive.md#preflight_ostfp_external_assets)

**When to use**　Check external assets before playing the project.

**What you get**　Check the host-supplied asset ID, byte length and SHA-256 against the Manifest.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Verify local Manifest members and compare host-authorized external bytes by ID.  Findings for declared assets follow Manifest order, then undeclared inputs follow supplied order. Optional missing assets are reported separately. Bad archives, malformed declarations, duplicate input IDs and limit failures return a `ByteError`. The check performs no URI access or document binding.

~~~rust
pub fn preflight_ostfp_external_assets( archive: &OstfpStoredZipInspection, supplied: &[(&str, &[u8])], max_manifest_bytes: u64, max_member_bytes: u64, max_supplied_bytes: u64, ) -> Result<OstfpExternalAssetAssessment, ByteError>
~~~

**Returns** `Result<OstfpExternalAssetAssessment, ByteError>`

[Declaration](../../../../../../sdk/rust/src/manifest.rs#L271) · [Operation contract](../../API_REFERENCE.md#ostfp-host-inventory) · [Usage example](../../../../../../sdk/rust/examples/check_ostfp_external_assets.rs#L56)

## verify_ostfp_manifest_members

[JA](../../../../ja/sdk/reference/rust/archive.md#verify_ostfp_manifest_members) · [ES](../../../../es/sdk/reference/rust/archive.md#verify_ostfp_manifest_members) · [ZH](../../../../zh/sdk/reference/rust/archive.md#verify_ostfp_manifest_members)

**When to use**　Compare Manifest declarations with actual files before extraction or reuse.

**What you get**　Use verified member bindings to access the score or explicitly bound resources.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Check the supported version pair, local member coverage, lengths and SHA-256.  The JSON callback must reject malformed input and duplicate JSON keys. Lengths are required for asset and history declarations. Return exact Score bytes only after all declared members are verified.

~~~rust
pub fn verify_ostfp_manifest_members( archive: &OstfpStoredZipInspection, decode: impl FnOnce(&[u8]) -> Result<OstfpManifestProjection, ByteError>, sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<&[u8], ByteError>
~~~

**Returns** `Result<OstfpManifestProjection, ByteError>, sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<&[u8], ByteError>`

[Declaration](../../../../../../sdk/rust/src/manifest.rs#L234)
