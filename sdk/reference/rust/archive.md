# Rust · preview · Open packages and resolve resources

プロジェクトを開き、宣言・素材・参照をたどる。

[言語別索引 / Index](README.md)

## decode_ostfp_manifest_json

![decode_ostfp_manifest_json · function](../figures/rust/api-decode_ostfp_manifest_json.svg)

Decode the local member projection, rejecting duplicate JSON keys at every depth.

~~~rust
pub fn decode_ostfp_manifest_json(bytes: &[u8]) -> Result<OstfpManifestProjection, ByteError>
~~~

**戻り値 / Returns** `Result<OstfpManifestProjection, ByteError>`

[宣言 / Source](../../../sdk/rust/src/manifest_json.rs#L304)

## inspect_ostfp_manifest_bindings

![inspect_ostfp_manifest_bindings · function](../figures/rust/api-inspect_ostfp_manifest_bindings.svg)

Verify Manifest members and index explicit local bindings using the bundled decoder and digest.  This API checks Manifest references. The caller is responsible for verifying resource declarations in the source documents before using their bindings.

**用途**　ostfp manifest bindings — 保存状態を調べ、対象の情報を取り出す。

~~~rust
pub fn inspect_ostfp_manifest_bindings( archive: &OstfpStoredZipInspection, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<OstfpVerifiedBindings<'_>, ByteError>
~~~

**戻り値 / Returns** `Result<OstfpVerifiedBindings<'_>, ByteError>`

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L300)

## inspect_ostfp_prefix

![inspect_ostfp_prefix · function](../figures/rust/api-inspect_ostfp_prefix.svg)

Recognize a stored mimetype header and the following Manifest header.  Only local header identification is performed. Archive member validation is separate.

**用途**　ostfp prefix — 保存状態を調べ、対象の情報を取り出す。

~~~rust
pub fn inspect_ostfp_prefix( source: &[u8], max_byte_length: u64, ) -> Result<OstfpPrefixInspection, ByteError>
~~~

**戻り値 / Returns** `Result<OstfpPrefixInspection, ByteError>`

[宣言 / Source](../../../sdk/rust/src/ostfp.rs#L53) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## inspect_ostfp_stored_zip

![inspect_ostfp_stored_zip · function](../figures/rust/api-inspect_ostfp_stored_zip.svg)

Inspect a single-disk ZIP32 OSTFP with stored, ordinary ASCII file members.

**用途**　ostfp stored zip — 保存状態を調べ、対象の情報を取り出す。

~~~rust
pub fn inspect_ostfp_stored_zip( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**戻り値 / Returns** `Result<OstfpStoredZipInspection, ByteError>`

[宣言 / Source](../../../sdk/rust/src/stored_zip.rs#L195)

## inspect_ostfp_zip

![inspect_ostfp_zip · function](../figures/rust/api-inspect_ostfp_zip.svg)

Validate single-disk ZIP32 or ZIP64, using the same raw Deflate callback contract as ZIP32.

**用途**　ostfp zip — 保存状態を調べ、対象の情報を取り出す。

~~~rust
pub fn inspect_ostfp_zip( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, mut inflate: impl FnMut(&[u8], &mut [u8]) -> bool, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**戻り値 / Returns** `bool, ) -> Result<OstfpStoredZipInspection, ByteError>`

[宣言 / Source](../../../sdk/rust/src/stored_zip.rs#L219)

## inspect_ostfp_zip32

![inspect_ostfp_zip32 · function](../figures/rust/api-inspect_ostfp_zip32.svg)

Validate stored and Deflate members in single-disk ZIP32.  The inflater receives raw Deflate bytes and a fixed-size output slice. It returns true only if the stream ended after consuming all input and writing all output.

**用途**　ostfp zip32 — 保存状態を調べ、対象の情報を取り出す。

~~~rust
pub fn inspect_ostfp_zip32( source: &[u8], max_archive_bytes: u64, max_members: u64, max_expanded_bytes: u64, mut inflate: impl FnMut(&[u8], &mut [u8]) -> bool, ) -> Result<OstfpStoredZipInspection, ByteError>
~~~

**戻り値 / Returns** `bool, ) -> Result<OstfpStoredZipInspection, ByteError>`

[宣言 / Source](../../../sdk/rust/src/stored_zip.rs#L208)

## OstfpManifestProjection

![OstfpManifestProjection · struct](../figures/rust/api-OstfpManifestProjection.svg)

The portion of a strict host-decoded Manifest used for verifying member identities.

~~~rust
pub struct OstfpManifestProjection
~~~

**公開メンバー / Members**

- `package_format: String`
- `package_version: String`
- `score_format: String`
- `score_version: String`
- `score: OstfpMemberDeclaration`
- `documents: Vec<OstfpMemberDeclaration>`
- `assets: Vec<OstfpMemberDeclaration>`
- `history: Vec<OstfpMemberDeclaration>`

**この型を使う操作 / Used by** [decode_ostfp_manifest_json](archive.md#decode_ostfp_manifest_json) · [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members)

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L16)

## OstfpMemberDeclaration

![OstfpMemberDeclaration · struct](../figures/rust/api-OstfpMemberDeclaration.svg)

A local member's identity declared by an OSTFP Manifest.

~~~rust
pub struct OstfpMemberDeclaration
~~~

**公開メンバー / Members**

- `path: String`
- `sha256: [u8; 32]`
- `byte_length: Option<u64>`

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L8)

## OstfpPrefixInspection

![OstfpPrefixInspection · struct](../figures/rust/api-OstfpPrefixInspection.svg)

Original OSTFP bytes after checking the first two local headers.

~~~rust
pub struct OstfpPrefixInspection
~~~

**公開メンバー / Members**

- `original: ByteSequence`

**この型を使う操作 / Used by** [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[宣言 / Source](../../../sdk/rust/src/ostfp.rs#L8)

## OstfpPreparedRoute

![OstfpPreparedRoute · struct](../figures/rust/api-OstfpPreparedRoute.svg)

Verified finite route and the index of the snapshot's anchor Visit.

~~~rust
pub struct OstfpPreparedRoute
~~~

**公開メンバー / Members**

- `anchor_index: usize`
- `visits: Vec<OstfpPreparedVisit>`

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L48)

## OstfpPreparedRouteDetails

![OstfpPreparedRouteDetails · struct](../figures/rust/api-OstfpPreparedRouteDetails.svg)

Verified route with one segment list per Visit, in playback order.

~~~rust
pub struct OstfpPreparedRouteDetails
~~~

**公開メンバー / Members**

- `route: OstfpPreparedRoute`
- `visit_segments: Vec<Vec<OstfpPreparedSegment>>`

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L63)

## OstfpPreparedSegment

![OstfpPreparedSegment · struct](../figures/rust/api-OstfpPreparedSegment.svg)

One source interval projected into the finite performance clock.

~~~rust
pub struct OstfpPreparedSegment
~~~

**公開メンバー / Members**

- `source_start_tick: u64`
- `performance_start_tick: u64`
- `duration_ticks: u64`

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L55)

## OstfpPreparedVisit

![OstfpPreparedVisit · struct](../figures/rust/api-OstfpPreparedVisit.svg)

One prepared Visit in performance order. Positions and duration are in Score ticks.

~~~rust
pub struct OstfpPreparedVisit
~~~

**公開メンバー / Members**

- `visit_id: String`
- `source_tick: u64`
- `performance_tick: u64`
- `duration_ticks: u64`

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L39)

## OstfpStoredMember

![OstfpStoredMember · struct](../figures/rust/api-OstfpStoredMember.svg)

~~~rust
pub struct OstfpStoredMember
~~~

**公開メンバー / Members**

- `pub fn path(&self) -> &str`
- `pub fn byte_length(&self) -> u64`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![OstfpStoredMember.path](../figures/rust/api-OstfpStoredMember.path.svg)
![OstfpStoredMember.byte_length](../figures/rust/api-OstfpStoredMember.byte_length.svg)

</details>

[宣言 / Source](../../../sdk/rust/src/stored_zip.rs#L11)

## OstfpStoredZipInspection

![OstfpStoredZipInspection · struct](../figures/rust/api-OstfpStoredZipInspection.svg)

~~~rust
pub struct OstfpStoredZipInspection
~~~

**公開メンバー / Members**

- `pub fn original(&self) -> &ByteSequence`
- `pub fn members(&self) -> &[OstfpStoredMember]`
- `pub fn read_member(&self, path: &str, max_byte_length: u64) -> Result<Option<&[u8]>, ByteError>`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![OstfpStoredZipInspection.original](../figures/rust/api-OstfpStoredZipInspection.original.svg)
![OstfpStoredZipInspection.members](../figures/rust/api-OstfpStoredZipInspection.members.svg)
![OstfpStoredZipInspection.read_member](../figures/rust/api-OstfpStoredZipInspection.read_member.svg)

</details>

**この型を使う操作 / Used by** [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings) · [inspect_ostfp_stored_zip](archive.md#inspect_ostfp_stored_zip) · [inspect_ostfp_zip](archive.md#inspect_ostfp_zip) · [inspect_ostfp_zip32](archive.md#inspect_ostfp_zip32) · [verify_ostfp_manifest_members](archive.md#verify_ostfp_manifest_members)

[宣言 / Source](../../../sdk/rust/src/stored_zip.rs#L28)

## OstfpVerifiedBindings

![OstfpVerifiedBindings · struct](../figures/rust/api-OstfpVerifiedBindings.svg)

Local Manifest bindings backed by byte-verified archive members.

~~~rust
pub struct OstfpVerifiedBindings<'a>
~~~

**公開メンバー / Members**

- `pub fn score(&self) -> &'a [u8]`
- `pub fn score_overview(&self) -> Result<crate::ScoreOverview, ByteError>` — Read the overview from the caller's verified Score member.
- `pub fn score_performance_plan_route(&self, plan_id: &str) -> Result<crate::ScorePerformancePlanRoute, ByteError>` — Read one finite plan directly from the verified package Score member.
- `pub fn embedded_asset(&self, id: &str) -> Option<&'a [u8]>`
- `pub fn bound_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Option<&'a [u8]>` — Resolve an exact Manifest binding from a document resource identity.
- `pub fn declared_resource(&self, document_path: &str, resource_kind: &str, resource_id: &str) -> Result<Option<&'a [u8]>, ByteError>` — Also verify the resource declaration and, for 5.4 Reproducibility, its dependency graph.
- `pub fn reproducibility_resources(&self, document_path: &str, resource_id: &str) -> Result<Option<Vec<(String, &'a [u8])>>, ByteError>` — Look up the root and its transitive 5.4 Reproducibility dependencies. The root comes first, followed by dependencies in depth-first declaration order. A shared dependency appears once. An absent root binding returns `None`. A missing or mismatched dependency binding fails the entire lookup.
- `pub fn verify_all_resource_declarations(&self) -> Result<(), ByteError>` — Check every explicit binding against its owning document. Unsupported source profiles produce an error. Unbound declarations and whole-document semantics are outside this check.
- `pub fn verify_candidate_companion_score_pins(&self) -> Result<(), ByteError>` — Check Score pins and any Production Session pins in the candidate Production Session, Expression and DSP documents. For Prepared Distributed Session, check the Score identity and the plan/Visit reference.
- `pub fn candidate_prepared_route(&self) -> Result<Option<OstfpPreparedRoute>, ByteError>` — Check candidate companion pins and return the prepared route, if present.
- `pub fn candidate_prepared_route_details(&self) -> Result<Option<OstfpPreparedRouteDetails>, ByteError>` — Check candidate companion pins and project all source intervals in playback order.
- `pub fn verify_candidate_package_evidence(&self) -> Result<(), ByteError>` — Check both candidate Package Evidence roles against the active Manifest projection. JSON object order is ignored and decimal values are compared without binary rounding.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![OstfpVerifiedBindings.score](../figures/rust/api-OstfpVerifiedBindings.score.svg)
![OstfpVerifiedBindings.score_overview](../figures/rust/api-OstfpVerifiedBindings.score_overview.svg)
![OstfpVerifiedBindings.score_performance_plan_route](../figures/rust/api-OstfpVerifiedBindings.score_performance_plan_route.svg)
![OstfpVerifiedBindings.embedded_asset](../figures/rust/api-OstfpVerifiedBindings.embedded_asset.svg)
![OstfpVerifiedBindings.bound_resource](../figures/rust/api-OstfpVerifiedBindings.bound_resource.svg)
![OstfpVerifiedBindings.declared_resource](../figures/rust/api-OstfpVerifiedBindings.declared_resource.svg)
![OstfpVerifiedBindings.reproducibility_resources](../figures/rust/api-OstfpVerifiedBindings.reproducibility_resources.svg)
![OstfpVerifiedBindings.verify_all_resource_declarations](../figures/rust/api-OstfpVerifiedBindings.verify_all_resource_declarations.svg)
![OstfpVerifiedBindings.verify_candidate_companion_score_pins](../figures/rust/api-OstfpVerifiedBindings.verify_candidate_companion_score_pins.svg)
![OstfpVerifiedBindings.candidate_prepared_route](../figures/rust/api-OstfpVerifiedBindings.candidate_prepared_route.svg)
![OstfpVerifiedBindings.candidate_prepared_route_details](../figures/rust/api-OstfpVerifiedBindings.candidate_prepared_route_details.svg)
![OstfpVerifiedBindings.verify_candidate_package_evidence](../figures/rust/api-OstfpVerifiedBindings.verify_candidate_package_evidence.svg)

</details>

**この型を使う操作 / Used by** [inspect_ostfp_manifest_bindings](archive.md#inspect_ostfp_manifest_bindings)

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L69)

## verify_ostfp_manifest_members

![verify_ostfp_manifest_members · function](../figures/rust/api-verify_ostfp_manifest_members.svg)

Check the supported version pair, local member coverage, lengths and SHA-256.  The JSON callback must reject malformed input and duplicate JSON keys. Lengths are required for asset and history declarations. Return exact Score bytes only after all declared members are verified.

**用途**　ostfp manifest members — 参照・識別情報・条件の一致を確認する。

~~~rust
pub fn verify_ostfp_manifest_members( archive: &OstfpStoredZipInspection, decode: impl FnOnce(&[u8]) -> Result<OstfpManifestProjection, ByteError>, sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<&[u8], ByteError>
~~~

**戻り値 / Returns** `Result<OstfpManifestProjection, ByteError>, sha256: impl FnMut(&[u8]) -> Result<[u8; 32], ByteError>, max_manifest_bytes: u64, max_member_bytes: u64, ) -> Result<&[u8], ByteError>`

[宣言 / Source](../../../sdk/rust/src/manifest.rs#L234)
