# JavaScript · Check capabilities and reproducibility

対応能力・根拠・再現性を確かめる。

[言語別索引 / Index](README.md)

## authorDraftEvidence

![authorDraftEvidence · function](../figures/typescript/api-authorDraftEvidence.svg)

Author a binding to an exact draft artifact without executing a request or making an observation.

~~~js
await authorDraftEvidence(source, limits, input)
~~~

**戻り値 / Returns** `Promise<Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-evidence.ts#L14) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L31)

## checkImplementationOffer

![checkImplementationOffer · function](../figures/typescript/api-checkImplementationOffer.svg)

Compare declared conditions for one explicitly named offer.

~~~js
checkImplementationOffer(source, maxByteLength, offerId, request)
~~~

**戻り値 / Returns** `Readonly<{ scope: "implementation-offer-conditions"; original: ByteSequence; offer: Readonly<{ effectiveLimits: Readonly<Record<string, number | readonly number[]>>; emptyLimitIntersections: readonly string[]; ... 4 more ...; requiredDependencies: readonly Readonly<...>[]; }>; status: "unavailable" | ... 2 more ... ...`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1258) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#selecting-a-declared-offer) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1116)

## describeCapabilities

![describeCapabilities · function](../figures/typescript/api-describeCapabilities.svg)

Return a fresh UTF-8 snapshot of this binding's bounded operation offers.

**用途**　Capabilities — 呼び出し側が使える能力を調べる。

~~~js
describeCapabilities()
~~~

**戻り値 / Returns** `Uint8Array`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L16) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#describe-this-implementation) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1110)

## inspectImplementationProfile

![inspectImplementationProfile · function](../figures/typescript/api-inspectImplementationProfile.svg)

Inspect declaration references and retain the exact bytes without resolving evidence artifacts.

**用途**　Implementation Profile — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectImplementationProfile(source, maxByteLength)
~~~

**戻り値 / Returns** `Readonly<{ scope: "implementation-profile-declarations"; original: ByteSequence; profileId: string; implementationId: string; implementationVersion: string; claims: readonly Readonly<{ id: string; ... 11 more ...; limits: Readonly<...>; }>[]; offers: readonly Readonly<...>[]; dependencies: readonly Readonly<...>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L169) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1111)

## inspectImplementationProfileEvidence

![inspectImplementationProfileEvidence · function](../figures/typescript/api-inspectImplementationProfileEvidence.svg)

Verify a supplied evidence artifact and resolve only supported native report record types.

**用途**　Implementation Profile Evidence — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectImplementationProfileEvidence(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ status: "artifact-only"; original: ByteSequence; report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; reference: Readonly<...>; }> | Readonly<...> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L244) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1346)

## inspectPackagedObservationAvailability

![inspectPackagedObservationAvailability · function](../figures/typescript/api-inspectPackagedObservationAvailability.svg)

Inspect only the selected observation's Manifest resource bindings.

**用途**　Packaged Observation Availability — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectPackagedObservationAvailability(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, evidence)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "packaged-observation-availability"; memberPath: string; criterionKind: unknown; resources: readonly (Readonly<{ resourceId: string; status: "bound"; }> | Readonly<{ resourceId: string; status: "unbound"; }>)[]; ... 16 more ...; reference: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L332) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1399)

## PcmComparisonUnavailableError

![PcmComparisonUnavailableError · class](../figures/typescript/api-PcmComparisonUnavailableError.svg)

A comparison mismatch after the evidence and both PCM operands were verified.

~~~js
PcmComparisonUnavailableError
~~~

**公開メンバー / Members**

- `new PcmComparisonUnavailableError(message, verifiedEvidence, mismatch, externallySuppliedResourceIds, packageIdentity)`
- `instance.toAuditRecord({ includePackageIdentity = true })` — Describe this local check without embedding original report or resource bytes.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![PcmComparisonUnavailableError.constructor](../figures/typescript/api-PcmComparisonUnavailableError.constructor.svg)
![PcmComparisonUnavailableError.toAuditRecord](../figures/typescript/api-PcmComparisonUnavailableError.toAuditRecord.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L918) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS16leDecoder

![pcmWaveS16leDecoder · value](../figures/typescript/api-pcmWaveS16leDecoder.svg)

~~~js
pcmWaveS16leDecoder: "ostf-sdk-riff-wave-s16le-v1"
~~~

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L904) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations)

## recomputeImplementationObservationEquality

![recomputeImplementationObservationEquality · function](../figures/typescript/api-recomputeImplementationObservationEquality.svg)

Recompute a native equality criterion over verified resource bindings.

~~~js
await recomputeImplementationObservationEquality(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; matchesReportedStatus: boolean; ... 18 more ...; reference: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L793) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1439)

## recomputeImplementationObservationPcm

![recomputeImplementationObservationPcm · function](../figures/typescript/api-recomputeImplementationObservationPcm.svg)

Recompute the native PCM metrics for the explicitly identified signed-16-bit WAVE decoder.

~~~js
await recomputeImplementationObservationPcm(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "implementation-observation-pcm"; criterion: "pcm-max-absolute-error" | "pcm-root-mean-square-error"; computedValue: number; unit: "normalized-linear-amplitude"; ... 23 more ...; reference: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1133) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1527)

## recomputePackagedObservation

![recomputePackagedObservation · function](../figures/typescript/api-recomputePackagedObservation.svg)

Recompute a native comparison using package bindings and explicitly supplied external evidence.

~~~js
await recomputePackagedObservation(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)
~~~

**戻り値 / Returns** `Promise<Readonly<{ externallySuppliedResourceIds: readonly string[]; scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; ... 19 more ...; reference: Readonly<...>; } | { ...; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L730) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1409)

## recordPackagedEqualityObservation

![recordPackagedEqualityObservation · function](../figures/typescript/api-recordPackagedEqualityObservation.svg)

Execute an unconditional fixed Reproducibility equality claim against its local Manifest bindings.

**用途**　Packaged Equality Observation — 観測した結果を記録する。

~~~js
await recordPackagedEqualityObservation(project, claimId, actor, maxTotalResourceBytes)
~~~

**戻り値 / Returns** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; reportSha256: string; path: string; environment: { id: string; software: { id: string; name: string; version: "0.3.0"; }[]; platform: { ...; }; limitations: never[]; }; observation: { ...; }; }>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L829) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#record-a-packaged-equality-observation) · [実際の呼び出し / Example](../../../examples/sdk/observe_equality.mjs#L6)

## selectOffer

![selectOffer · function](../figures/typescript/api-selectOffer.svg)

Choose the first fully matched declaration in document order.

**用途**　Offer — 条件に合う候補を選ぶ。

~~~js
selectOffer(source, maxByteLength, request)
~~~

**戻り値 / Returns** `Readonly<{ scope: "implementation-offer-selection"; original: ByteSequence; selectedOfferId: string | null; assessments: readonly Readonly<{ offerId: string; status: "unavailable" | "unknown" | "unsupported" | "declared-match"; findings: readonly Readonly<...>[]; }>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1267) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#selecting-a-declared-offer) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1143)

## validateReproducibilityGraph

![validateReproducibilityGraph · function](../figures/typescript/api-validateReproducibilityGraph.svg)

Validate document-local declarations without selecting or executing an observation.

**用途**　Reproducibility Graph — 対象範囲を検査し、診断を得る。

~~~js
validateReproducibilityGraph(source, maxBytes, maxFindings)
~~~

**戻り値 / Returns** `Readonly<{ original: ByteSequence; provenance: readonly Readonly<{ processId: string; environmentId: string; softwareId: string; streamIds: readonly string[]; dependencies: string[]; resourceIds: readonly string[]; }>[] | undefined; ... 5 more ...; truncated: false; }>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L485) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1240)

## verifyDraftEvidence

![verifyDraftEvidence · function](../figures/typescript/api-verifyDraftEvidence.svg)

Verify a bounded external JSON binding against the exact draft package it claims.

**用途**　Draft Evidence — 参照・識別情報・条件の一致を確認する。

~~~js
await verifyDraftEvidence(source, limits, evidence, maxEvidenceBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>...`

[宣言 / Source](../../../sdk/typescript/src/native-evidence.ts#L44) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L560)

## verifyImplementationObservationBindings

![verifyImplementationObservationBindings · function](../figures/typescript/api-verifyImplementationObservationBindings.svg)

Verify direct artifact bindings of an observation reported as met or unmet.

**用途**　Implementation Observation Bindings — 参照・識別情報・条件の一致を確認する。

~~~js
await verifyImplementationObservationBindings(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, includeDependencies, includeProcessResources, includeObservationEnvironmentResources)
~~~

**戻り値 / Returns** `Promise<Readonly<{ bindings: readonly Readonly<{ dependencies?: readonly string[]; resourceId: string; original: ByteSequence; identity: Readonly<ArtifactIdentity>; }>[]; ... 17 more ...; reference: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L290) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1372)

## verifyPackagedPcmAudit

![verifyPackagedPcmAudit · function](../figures/typescript/api-verifyPackagedPcmAudit.svg)

Verify archive pins, provenance, and selected evidence bytes without rerunning the comparison.

**用途**　Packaged Pcm Audit — 参照・識別情報・条件の一致を確認する。

~~~js
await verifyPackagedPcmAudit(audit, source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "pcm-audit-package-evidence"; origins: Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; ... 4 more ...; claimId: string; }>; ... 4 more ...; verifiedResources: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1068) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1740)

## verifyPackagedPcmAuditOrigins

![verifyPackagedPcmAuditOrigins · function](../figures/typescript/api-verifyPackagedPcmAuditOrigins.svg)

Recheck the saved package/external classification of the listed resources.

**用途**　Packaged Pcm Audit Origins — 参照・識別情報・条件の一致を確認する。

~~~js
await verifyPackagedPcmAuditOrigins(audit, project, memberPath, maxReportBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; scope: "pcm-audit-package-origins"; memberPath: string; reportIdentity: Readonly<...>; observationId: string; claimId: string; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1031) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1734)

## verifyPcmAuditRecord

![verifyPcmAuditRecord · function](../figures/typescript/api-verifyPcmAuditRecord.svg)

Recheck the report and the resources explicitly listed in a version 1 local audit.

**用途**　Pcm Audit Record — 参照・識別情報・条件の一致を確認する。

~~~js
await verifyPcmAuditRecord(audit, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "pcm-audit-listed-identities"; reportIdentity: Readonly<ArtifactIdentity>; observationId: string; claimId: string; verifiedResources: readonly Readonly<{ ...; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1003) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1666)

## verifyPcmAuditScope

![verifyPcmAuditScope · function](../figures/typescript/api-verifyPcmAuditScope.svg)

Recheck all evidence required by the caller's selected observation scope.

**用途**　Pcm Audit Scope — 参照・識別情報・条件の一致を確認する。

~~~js
await verifyPcmAuditScope(audit, source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "pcm-audit-selected-identities"; evidenceScope: Readonly<{ includeDependencies: boolean; includeProcessResources: boolean; includeObservationEnvironmentResources: boolean; }>; reportIdentity: Readonly<...>; observationId: string; claimId: string; verifiedResources: readonly Readonly<...>[];...`

[宣言 / Source](../../../sdk/typescript/src/implementation-profile.ts#L1086) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1669)
