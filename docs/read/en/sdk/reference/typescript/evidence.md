# TypeScript · Check capabilities and reproducibility

[![English](../../../../../images/nav/lang-en.svg)](evidence.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/evidence.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/evidence.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/evidence.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/typescript/evidence.md)



Check capabilities and reproducibility

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [authorDraftEvidence](#authordraftevidence) | Attach evidence to the project and identify what it describes. | Bind evidence to the source and specify its role when adding it to the package. |
| [checkImplementationOffer](#checkimplementationoffer) | Choose an implementation that meets the required operation and conditions. | Inspect each requirement for a named offer or select the first fully matching offer in declaration order. |
| [describeCapabilities](#describecapabilities) | Discover SDK capabilities when an application starts. | Read this binding's declared operations and conditions as UTF-8. |
| [DraftEvidenceInput](#draftevidenceinput) | Attach evidence to the project and identify what it describes. | Bind evidence to the source and specify its role when adding it to the package. |
| [EqualityObserver](#equalityobserver) | Recheck a reproducibility report against actual data. | Evaluate the match conditions using verified references. |
| [ImplementationOfferRequest](#implementationofferrequest) | Choose an implementation that meets the required operation and conditions. | Inspect each requirement for a named offer or select the first fully matching offer in declaration order. |
| [ImplementationOfferRequirement](#implementationofferrequirement) | Choose an implementation that meets the required operation and conditions. | Inspect each requirement for a named offer or select the first fully matching offer in declaration order. |
| [inspectImplementationProfile](#inspectimplementationprofile) | Find out what another app declares it supports. | Inspect its profile and local references to identify candidate capabilities. |
| [inspectImplementationProfileEvidence](#inspectimplementationprofileevidence) | Check the structure and references of evidence supporting a capability claim. | Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile. |
| [inspectPackagedObservationAvailability](#inspectpackagedobservationavailability) | Check whether the assets used for a reproducibility observation are available. | Match observation references to the evidence and see which assets the package provides. |
| [ObservationEvidenceOptions](#observationevidenceoptions) | Recheck a package observation using specified evidence. | Get a recomputed result from the package references and supplied external materials. |
| [PackagedObservationEvidenceOptions](#packagedobservationevidenceoptions) | Recheck a package observation using specified evidence. | Get a recomputed result from the package references and supplied external materials. |
| [PackageEvidenceRole](#packageevidencerole) | Attach evidence to the project and identify what it describes. | Bind evidence to the source and specify its role when adding it to the package. |
| [PcmComparisonUnavailableError](#pcmcomparisonunavailableerror) | Explain why two recordings cannot be compared | Inspect the mismatched sample rates, channel counts or frame counts of the two operands. |
| [pcmWaveS16leDecoder](#pcmwaves16ledecoder) | Identify the decoder used for a WAVE recording | Store this identifier in decodedAudio.decoderDescription for the corresponding bit depth. |
| [pcmWaveS24leDecoder](#pcmwaves24ledecoder) | Identify the decoder used for a WAVE recording | Store this identifier in decodedAudio.decoderDescription for the corresponding bit depth. |
| [recomputeImplementationObservationEquality](#recomputeimplementationobservationequality) | Recheck a reproducibility report against actual data. | Evaluate the match conditions using verified references. |
| [recomputeImplementationObservationPcm](#recomputeimplementationobservationpcm) | Measure the difference between recordings of different bit depths | Compare 16- and 24-bit WAVE recordings on the same amplitude scale for peak or RMS error. |
| [recomputePackagedObservation](#recomputepackagedobservation) | Recheck a package observation using specified evidence. | Get a recomputed result from the package references and supplied external materials. |
| [recordPackagedEqualityObservation](#recordpackagedequalityobservation) | Record whether local assets match in the current observation. | Run the comparison under the supported fixed-version conditions and record its result. |
| [selectOffer](#selectoffer) | Choose an implementation that meets the required operation and conditions. | Inspect each requirement for a named offer or select the first fully matching offer in declaration order. |
| [validateReproducibilityGraph](#validatereproducibilitygraph) | Check the structure and references of evidence supporting a capability claim. | Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile. |
| [verifyDraftEvidence](#verifydraftevidence) | Verify that external evidence describes the intended material. | Compare material identities to identify the evidence target. |
| [verifyImplementationObservationBindings](#verifyimplementationobservationbindings) | Check whether the assets used for a reproducibility observation are available. | Match observation references to the evidence and see which assets the package provides. |
| [verifyPackagedPcmAudit](#verifypackagedpcmaudit) | Inspect the PCM audit delivered with a project. | Verify the audit records and their provenance against the target package. |
| [verifyPackagedPcmAuditOrigins](#verifypackagedpcmauditorigins) | Inspect the PCM audit delivered with a project. | Verify the audit records and their provenance against the target package. |
| [verifyPcmAuditRecord](#verifypcmauditrecord) | Verify the target and conditions of an audio comparison audit. | Check a record or a set of target ranges. Editing samples requires a separate audio operation. |
| [verifyPcmAuditScope](#verifypcmauditscope) | Verify the target and conditions of an audio comparison audit. | Check a record or a set of target ranges. Editing samples requires a separate audio operation. |

## authorDraftEvidence

[JA](../../../../ja/sdk/reference/typescript/evidence.md#authordraftevidence) · [ES](../../../../es/sdk/reference/typescript/evidence.md#authordraftevidence) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#authordraftevidence)

**When to use**　Attach evidence to the project and identify what it describes.

**What you get**　Bind evidence to the source and specify its role when adding it to the package.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Author a binding to an exact draft artifact without executing a request or making an observation.

~~~typescript
authorDraftEvidence(source: Uint8Array, limits: OstfpLimits, input: DraftEvidenceInput): Promise<Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>>
~~~

**Call** `await authorDraftEvidence(source, limits, input)`

**Returns** `Promise<Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-evidence.ts#L14) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft-adoption.mjs#L31)

## checkImplementationOffer

[JA](../../../../ja/sdk/reference/typescript/evidence.md#checkimplementationoffer) · [ES](../../../../es/sdk/reference/typescript/evidence.md#checkimplementationoffer) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#checkimplementationoffer)

**When to use**　Choose an implementation that meets the required operation and conditions.

**What you get**　Inspect each requirement for a named offer or select the first fully matching offer in declaration order.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Compare declared conditions for one explicitly named offer.

~~~typescript
checkImplementationOffer(source: Uint8Array, maxByteLength: number, offerId: string, request: ImplementationOfferRequest): Readonly<{ scope: "implementation-offer-conditions"; original: ByteSequence; offer: Readonly<{ effectiveLimits: Readonly<Record<string, number | readonly number[]>>; emptyLimitIntersections: readonly string[]; ... 4 more ...; requiredDependencies: readonly Readonly<...>[]; }>; status: "unavailable" | ... 2 more ... ...
~~~

**Call** `checkImplementationOffer(source, maxByteLength, offerId, request)`

**Returns** `Readonly<{ scope: "implementation-offer-conditions"; original: ByteSequence; offer: Readonly<{ effectiveLimits: Readonly<Record<string, number | readonly number[]>>; emptyLimitIntersections: readonly string[]; ... 4 more ...; requiredDependencies: readonly Readonly<...>[]; }>; status: "unavailable" | ... 2 more ... ...`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1360) · [Operation contract](../../API_REFERENCE.md#selecting-a-declared-offer) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1181)

## describeCapabilities

[JA](../../../../ja/sdk/reference/typescript/evidence.md#describecapabilities) · [ES](../../../../es/sdk/reference/typescript/evidence.md#describecapabilities) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#describecapabilities)

**When to use**　Discover SDK capabilities when an application starts.

**What you get**　Read this binding's declared operations and conditions as UTF-8.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Return a fresh UTF-8 snapshot of this binding's bounded operation offers.

~~~typescript
describeCapabilities(): Uint8Array
~~~

**Call** `describeCapabilities()`

**Returns** `Uint8Array`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L16) · [Operation contract](../../API_REFERENCE.md#describe-this-implementation) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1175)

## DraftEvidenceInput

[JA](../../../../ja/sdk/reference/typescript/evidence.md#draftevidenceinput) · [ES](../../../../es/sdk/reference/typescript/evidence.md#draftevidenceinput) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#draftevidenceinput)

**When to use**　Attach evidence to the project and identify what it describes.

**What you get**　Bind evidence to the source and specify its role when adding it to the package.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~typescript
DraftEvidenceInput
~~~

**Public members**

| Declaration | Description |
|---|---|
| `kind: "generation-context" \| "reproducibility-claim"` | — |
| `id: string` | — |
| `historyId?: string` | — |

**Used by** [authorDraftEvidence](evidence.md#authordraftevidence)

[Declaration](../../../../../../sdk/typescript/src/native-evidence.ts#L7)

## EqualityObserver

[JA](../../../../ja/sdk/reference/typescript/evidence.md#equalityobserver) · [ES](../../../../es/sdk/reference/typescript/evidence.md#equalityobserver) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#equalityobserver)

**When to use**　Recheck a reproducibility report against actual data.

**What you get**　Evaluate the match conditions using verified references.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~typescript
EqualityObserver
~~~

**Public members**

| Declaration | Description |
|---|---|
| `observationId: string` | — |
| `environmentId: string` | — |
| `observer: string` | — |
| `operatingSystem: string` | — |
| `architecture: string` | — |

**Used by** [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation)

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L900)

## ImplementationOfferRequest

[JA](../../../../ja/sdk/reference/typescript/evidence.md#implementationofferrequest) · [ES](../../../../es/sdk/reference/typescript/evidence.md#implementationofferrequest) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#implementationofferrequest)

**When to use**　Choose an implementation that meets the required operation and conditions.

**What you get**　Inspect each requirement for a named offer or select the first fully matching offer in declaration order.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~typescript
ImplementationOfferRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `requirements: readonly ImplementationOfferRequirement[]` | — |
| `limits?: Limits` | — |

**Used by** [checkImplementationOffer](evidence.md#checkimplementationoffer) · [selectOffer](evidence.md#selectoffer)

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1336)

## ImplementationOfferRequirement

[JA](../../../../ja/sdk/reference/typescript/evidence.md#implementationofferrequirement) · [ES](../../../../es/sdk/reference/typescript/evidence.md#implementationofferrequirement) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#implementationofferrequirement)

**When to use**　Choose an implementation that meets the required operation and conditions.

**What you get**　Inspect each requirement for a named offer or select the first fully matching offer in declaration order.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~typescript
ImplementationOfferRequirement
~~~

**Public members**

| Declaration | Description |
|---|---|
| `module: string` | — |
| `moduleVersion?: string` | — |
| `family: string` | — |
| `version: string` | — |
| `action: string` | — |
| `featureIds?: readonly string[]` | — |

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1327)

## inspectImplementationProfile

[JA](../../../../ja/sdk/reference/typescript/evidence.md#inspectimplementationprofile) · [ES](../../../../es/sdk/reference/typescript/evidence.md#inspectimplementationprofile) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#inspectimplementationprofile)

**When to use**　Find out what another app declares it supports.

**What you get**　Inspect its profile and local references to identify candidate capabilities.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Inspect declaration references and retain the exact bytes without resolving evidence artifacts.

~~~typescript
inspectImplementationProfile(source: Uint8Array, maxByteLength: number): Readonly<{ scope: "implementation-profile-declarations"; original: ByteSequence; profileId: string; implementationId: string; implementationVersion: string; claims: readonly Readonly<{ id: string; ... 11 more ...; limits: Readonly<...>; }>[]; offers: readonly Readonly<...>[]; dependencies: readonly Readonly<...>[]; }>
~~~

**Call** `inspectImplementationProfile(source, maxByteLength)`

**Returns** `Readonly<{ scope: "implementation-profile-declarations"; original: ByteSequence; profileId: string; implementationId: string; implementationVersion: string; claims: readonly Readonly<{ id: string; ... 11 more ...; limits: Readonly<...>; }>[]; offers: readonly Readonly<...>[]; dependencies: readonly Readonly<...>[]; }>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L249) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1176)

## inspectImplementationProfileEvidence

[JA](../../../../ja/sdk/reference/typescript/evidence.md#inspectimplementationprofileevidence) · [ES](../../../../es/sdk/reference/typescript/evidence.md#inspectimplementationprofileevidence) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#inspectimplementationprofileevidence)

**When to use**　Check the structure and references of evidence supporting a capability claim.

**What you get**　Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Verify a supplied evidence artifact and resolve only supported native report record types.

~~~typescript
inspectImplementationProfileEvidence(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number): Promise<Readonly<{ status: "artifact-only"; original: ByteSequence; report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; reference: Readonly<...>; }> | Readonly<...> | Readonly<...>>
~~~

**Call** `await inspectImplementationProfileEvidence(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes)`

**Returns** `Promise<Readonly<{ status: "artifact-only"; original: ByteSequence; report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; reference: Readonly<...>; }> | Readonly<...> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L324) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1428)

## inspectPackagedObservationAvailability

[JA](../../../../ja/sdk/reference/typescript/evidence.md#inspectpackagedobservationavailability) · [ES](../../../../es/sdk/reference/typescript/evidence.md#inspectpackagedobservationavailability) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#inspectpackagedobservationavailability)

**When to use**　Check whether the assets used for a reproducibility observation are available.

**What you get**　Match observation references to the evidence and see which assets the package provides.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Inspect only the selected observation's Manifest resource bindings.

~~~typescript
inspectPackagedObservationAvailability(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, project: OstfpInspection, memberPath: string, maxReportBytes: number, evidence: ObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "packaged-observation-availability"; memberPath: string; criterionKind: unknown; resources: readonly (Readonly<{ resourceId: string; status: "bound"; }> | Readonly<{ resourceId: string; status: "unbound"; }>)[]; ... 16 more ...; reference: Readonly<...>; }>>
~~~

**Call** `await inspectPackagedObservationAvailability(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, evidence)`

**Returns** `Promise<Readonly<{ scope: "packaged-observation-availability"; memberPath: string; criterionKind: unknown; resources: readonly (Readonly<{ resourceId: string; status: "bound"; }> | Readonly<{ resourceId: string; status: "unbound"; }>)[]; ... 16 more ...; reference: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L412) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1481)

## ObservationEvidenceOptions

[JA](../../../../ja/sdk/reference/typescript/evidence.md#observationevidenceoptions) · [ES](../../../../es/sdk/reference/typescript/evidence.md#observationevidenceoptions) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#observationevidenceoptions)

**When to use**　Recheck a package observation using specified evidence.

**What you get**　Get a recomputed result from the package references and supplied external materials.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Recompute a native equality criterion over verified direct resource bindings.

~~~typescript
ObservationEvidenceOptions
~~~

**Public members**

| Declaration | Description |
|---|---|
| `includeDependencies?: boolean` | — |
| `includeProcessResources?: boolean` | — |
| `includeObservationEnvironmentResources?: boolean` | — |

**Used by** [inspectPackagedObservationAvailability](evidence.md#inspectpackagedobservationavailability) · [recomputeImplementationObservationEquality](evidence.md#recomputeimplementationobservationequality) · [recomputeImplementationObservationPcm](evidence.md#recomputeimplementationobservationpcm) · [verifyPcmAuditScope](evidence.md#verifypcmauditscope)

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L799)

## PackagedObservationEvidenceOptions

[JA](../../../../ja/sdk/reference/typescript/evidence.md#packagedobservationevidenceoptions) · [ES](../../../../es/sdk/reference/typescript/evidence.md#packagedobservationevidenceoptions) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#packagedobservationevidenceoptions)

**When to use**　Recheck a package observation using specified evidence.

**What you get**　Get a recomputed result from the package references and supplied external materials.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
PackagedObservationEvidenceOptions
~~~

**Public members**

| Declaration | Description |
|---|---|
| `externalResources?: ReadonlyMap<string, Uint8Array>` | — |

**Used by** [recomputePackagedObservation](evidence.md#recomputepackagedobservation) · [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit)

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L805)

## PackageEvidenceRole

[JA](../../../../ja/sdk/reference/typescript/evidence.md#packageevidencerole) · [ES](../../../../es/sdk/reference/typescript/evidence.md#packageevidencerole) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#packageevidencerole)

**When to use**　Attach evidence to the project and identify what it describes.

**What you get**　Bind evidence to the source and specify its role when adding it to the package.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~typescript
type PackageEvidenceRole = "generation" | "reproducibility"
~~~

**Used by** [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence) · [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence) · [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) · [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence) · [replaceCandidateScoreTitle](archive.md#replacecandidatescoretitle)

[Declaration](../../../../../../sdk/typescript/src/package-evidence.ts#L9)

## PcmComparisonUnavailableError

[JA](../../../../ja/sdk/reference/typescript/evidence.md#pcmcomparisonunavailableerror) · [ES](../../../../es/sdk/reference/typescript/evidence.md#pcmcomparisonunavailableerror) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#pcmcomparisonunavailableerror)

**When to use**　Explain why two recordings cannot be compared.

**What you get**　Inspect the mismatched sample rates, channel counts or frame counts of the two operands.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

A comparison mismatch after the evidence and both PCM operands were verified.

~~~typescript
PcmComparisonUnavailableError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `constructor(message: string, readonly verifiedEvidence: Awaited<ReturnType<typeof verifyImplementationObservationBindings>>, readonly mismatch: Readonly<{ field: "sampleRateHz" \| "audioChannels" \| "comparedFrames"; subject: number; reference: number }>, readonly externallySuppliedResourceIds: readonly string[] = Object.freeze([]), readonly packageIdentity?: ArtifactIdentity): PcmComparisonUnavailableError` | — |
| `toAuditRecord({ includePackageIdentity = true } = {}): Readonly<{ observationId: string; claimId: string; reportedStatus: string; reportedBasis: string; evidenceScope: Readonly<{ includeDependencies: boolean; includeProcessResources: boolean; includeObservationEnvironmentResources: boolean; }>; ... 8 more ...; reportIdentity: Readonly<...>; }>` | Keep the conditions that are not able to perform the audio comparison in the audit record. Describe this local check without embedding original report or resource bytes. |

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1000) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS16leDecoder

[JA](../../../../ja/sdk/reference/typescript/evidence.md#pcmwaves16ledecoder) · [ES](../../../../es/sdk/reference/typescript/evidence.md#pcmwaves16ledecoder) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#pcmwaves16ledecoder)

**When to use**　Identify the decoder used for a WAVE recording.

**What you get**　Store this identifier in decodedAudio.decoderDescription for the corresponding bit depth.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~typescript
pcmWaveS16leDecoder: "ostf-sdk-riff-wave-s16le-v1"
~~~

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L984) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS24leDecoder

[JA](../../../../ja/sdk/reference/typescript/evidence.md#pcmwaves24ledecoder) · [ES](../../../../es/sdk/reference/typescript/evidence.md#pcmwaves24ledecoder) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#pcmwaves24ledecoder)

**When to use**　Identify the decoder used for a WAVE recording.

**What you get**　Store this identifier in decodedAudio.decoderDescription for the corresponding bit depth.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Identifies packed signed 24-bit linear PCM in a supported RIFF/WAVE stream.

~~~typescript
pcmWaveS24leDecoder: "ostf-sdk-riff-wave-s24le-v1"
~~~

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L986) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations)

## recomputeImplementationObservationEquality

[JA](../../../../ja/sdk/reference/typescript/evidence.md#recomputeimplementationobservationequality) · [ES](../../../../es/sdk/reference/typescript/evidence.md#recomputeimplementationobservationequality) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#recomputeimplementationobservationequality)

**When to use**　Recheck a reproducibility report against actual data.

**What you get**　Evaluate the match conditions using verified references.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Recompute a native equality criterion over verified resource bindings.

~~~typescript
recomputeImplementationObservationEquality(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number, evidence: ObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; matchesReportedStatus: boolean; ... 18 more ...; reference: Readonly<...>; }>>
~~~

**Call** `await recomputeImplementationObservationEquality(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)`

**Returns** `Promise<Readonly<{ scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; matchesReportedStatus: boolean; ... 18 more ...; reference: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L873) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1521)

## recomputeImplementationObservationPcm

[JA](../../../../ja/sdk/reference/typescript/evidence.md#recomputeimplementationobservationpcm) · [ES](../../../../es/sdk/reference/typescript/evidence.md#recomputeimplementationobservationpcm) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#recomputeimplementationobservationpcm)

**When to use**　Measure the difference between recordings of different bit depths.

**What you get**　Compare 16- and 24-bit WAVE recordings on the same amplitude scale for peak or RMS error.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

![Right-channel samples on the same amplitude scale](../../../../../images/workshop/pcm-depth.svg)

On the 24-bit scale only the second right-channel sample changes, from −256 to −255. The second right-channel sample differs by one 24-bit step.

Compare decoded amplitudes in bound signed 16- or 24-bit WAVE recordings on their declared frame clocks.

~~~typescript
recomputeImplementationObservationPcm(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number, maxComparedFrames: number, evidence: ObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "implementation-observation-pcm"; criterion: "pcm-max-absolute-error" | "pcm-root-mean-square-error"; computedValue: number; unit: "normalized-linear-amplitude"; ... 23 more ...; reference: Readonly<...>; }>>
~~~

**Call** `await recomputeImplementationObservationPcm(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)`

**Returns** `Promise<Readonly<{ scope: "implementation-observation-pcm"; criterion: "pcm-max-absolute-error" | "pcm-root-mean-square-error"; computedValue: number; unit: "normalized-linear-amplitude"; ... 23 more ...; reference: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1215) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../examples/sdk/pcm-depth/compare.mjs#L9)

## recomputePackagedObservation

[JA](../../../../ja/sdk/reference/typescript/evidence.md#recomputepackagedobservation) · [ES](../../../../es/sdk/reference/typescript/evidence.md#recomputepackagedobservation) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#recomputepackagedobservation)

**When to use**　Recheck a package observation using specified evidence.

**What you get**　Get a recomputed result from the package references and supplied external materials.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Recompute a native comparison using package bindings and explicitly supplied external evidence.

~~~typescript
recomputePackagedObservation(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, project: OstfpInspection, memberPath: string, maxReportBytes: number, maxResourceBytes: number, maxTotalResourceBytes: number, maxComparedFrames?: number, evidence: PackagedObservationEvidenceOptions = {}): Promise<Readonly<{ externallySuppliedResourceIds: readonly string[]; scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; ... 19 more ...; reference: Readonly<...>; } | { ...; }>>
~~~

**Call** `await recomputePackagedObservation(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)`

**Returns** `Promise<Readonly<{ externallySuppliedResourceIds: readonly string[]; scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; ... 19 more ...; reference: Readonly<...>; } | { ...; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L810) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../examples/sdk/pcm-depth/compare-project.mjs#L10)

## recordPackagedEqualityObservation

[JA](../../../../ja/sdk/reference/typescript/evidence.md#recordpackagedequalityobservation) · [ES](../../../../es/sdk/reference/typescript/evidence.md#recordpackagedequalityobservation) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#recordpackagedequalityobservation)

**When to use**　Record whether local assets match in the current observation.

**What you get**　Run the comparison under the supported fixed-version conditions and record its result.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Execute an unconditional fixed Reproducibility equality claim against its local Manifest bindings.

~~~typescript
recordPackagedEqualityObservation(project: OstfpInspection, claimId: string, actor: EqualityObserver, maxTotalResourceBytes: number): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; reportSha256: string; path: string; environment: { id: string; software: { id: string; name: string; version: "0.12.0-dev.0"; }[]; platform: { ...; }; limitations: never[]; }; observation: { ...; }; }>
~~~

**Call** `await recordPackagedEqualityObservation(project, claimId, actor, maxTotalResourceBytes)`

**Returns** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; reportSha256: string; path: string; environment: { id: string; software: { id: string; name: string; version: "0.12.0-dev.0"; }[]; platform: { ...; }; limitations: never[]; }; observation: { ...; }; }>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L909) · [Operation contract](../../API_REFERENCE.md#record-a-packaged-equality-observation) · [Usage example](../../../../../../examples/sdk/observe_equality.mjs#L6)

## selectOffer

[JA](../../../../ja/sdk/reference/typescript/evidence.md#selectoffer) · [ES](../../../../es/sdk/reference/typescript/evidence.md#selectoffer) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#selectoffer)

**When to use**　Choose an implementation that meets the required operation and conditions.

**What you get**　Inspect each requirement for a named offer or select the first fully matching offer in declaration order.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Choose the first fully matched declaration in document order.

~~~typescript
selectOffer(source: Uint8Array, maxByteLength: number, request: ImplementationOfferRequest): Readonly<{ scope: "implementation-offer-selection"; original: ByteSequence; selectedOfferId: string | null; assessments: readonly Readonly<{ offerId: string; status: "unavailable" | "unknown" | "unsupported" | "declared-match"; findings: readonly Readonly<...>[]; }>[]; }>
~~~

**Call** `selectOffer(source, maxByteLength, request)`

**Returns** `Readonly<{ scope: "implementation-offer-selection"; original: ByteSequence; selectedOfferId: string | null; assessments: readonly Readonly<{ offerId: string; status: "unavailable" | "unknown" | "unsupported" | "declared-match"; findings: readonly Readonly<...>[]; }>[]; }>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1369) · [Operation contract](../../API_REFERENCE.md#selecting-a-declared-offer) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1224)

## validateReproducibilityGraph

[JA](../../../../ja/sdk/reference/typescript/evidence.md#validatereproducibilitygraph) · [ES](../../../../es/sdk/reference/typescript/evidence.md#validatereproducibilitygraph) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#validatereproducibilitygraph)

**When to use**　Check the structure and references of evidence supporting a capability claim.

**What you get**　Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Validate document-local declarations without selecting or executing an observation.

~~~typescript
validateReproducibilityGraph(source: Uint8Array, maxBytes: number, maxFindings?: number): Readonly<{ original: ByteSequence; provenance: readonly Readonly<{ processId: string; environmentId: string; softwareId: string; streamIds: readonly string[]; dependencies: string[]; resourceIds: readonly string[]; }>[] | undefined; ... 5 more ...; truncated: false; }>
~~~

**Call** `validateReproducibilityGraph(source, maxBytes, maxFindings)`

**Returns** `Readonly<{ original: ByteSequence; provenance: readonly Readonly<{ processId: string; environmentId: string; softwareId: string; streamIds: readonly string[]; dependencies: string[]; resourceIds: readonly string[]; }>[] | undefined; ... 5 more ...; truncated: false; }>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L565) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1321)

## verifyDraftEvidence

[JA](../../../../ja/sdk/reference/typescript/evidence.md#verifydraftevidence) · [ES](../../../../es/sdk/reference/typescript/evidence.md#verifydraftevidence) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#verifydraftevidence)

**When to use**　Verify that external evidence describes the intended material.

**What you get**　Compare material identities to identify the evidence target.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Verify a bounded external JSON binding against the exact draft package it claims.

~~~typescript
verifyDraftEvidence(source: Uint8Array, limits: OstfpLimits, evidence: Uint8Array, maxEvidenceBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>...
~~~

**Call** `await verifyDraftEvidence(source, limits, evidence, maxEvidenceBytes)`

**Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>...`

[Declaration](../../../../../../sdk/typescript/src/native-evidence.ts#L44) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L625)

## verifyImplementationObservationBindings

[JA](../../../../ja/sdk/reference/typescript/evidence.md#verifyimplementationobservationbindings) · [ES](../../../../es/sdk/reference/typescript/evidence.md#verifyimplementationobservationbindings) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#verifyimplementationobservationbindings)

**When to use**　Check whether the assets used for a reproducibility observation are available.

**What you get**　Match observation references to the evidence and see which assets the package provides.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Verify direct artifact bindings of an observation reported as met or unmet.

~~~typescript
verifyImplementationObservationBindings(source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number, includeDependencies = false, includeProcessResources = false, includeObservationEnvironmentResources = false): Promise<Readonly<{ bindings: readonly Readonly<{ dependencies?: readonly string[]; resourceId: string; original: ByteSequence; identity: Readonly<ArtifactIdentity>; }>[]; ... 17 more ...; reference: Readonly<...>; }>>
~~~

**Call** `await verifyImplementationObservationBindings(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, includeDependencies, includeProcessResources, includeObservationEnvironmentResources)`

**Returns** `Promise<Readonly<{ bindings: readonly Readonly<{ dependencies?: readonly string[]; resourceId: string; original: ByteSequence; identity: Readonly<ArtifactIdentity>; }>[]; ... 17 more ...; reference: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L370) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1454)

## verifyPackagedPcmAudit

[JA](../../../../ja/sdk/reference/typescript/evidence.md#verifypackagedpcmaudit) · [ES](../../../../es/sdk/reference/typescript/evidence.md#verifypackagedpcmaudit) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#verifypackagedpcmaudit)

**When to use**　Inspect the PCM audit delivered with a project.

**What you get**　Verify the audit records and their provenance against the target package.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify archive pins, provenance, and selected evidence bytes without rerunning the comparison.

~~~typescript
verifyPackagedPcmAudit(audit: unknown, source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, project: OstfpInspection, memberPath: string, maxReportBytes: number, maxResourceBytes: number, maxTotalResourceBytes: number, evidence: PackagedObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "pcm-audit-package-evidence"; origins: Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; ... 4 more ...; claimId: string; }>; ... 4 more ...; verifiedResources: readonly Readonly<...>[]; }>>
~~~

**Call** `await verifyPackagedPcmAudit(audit, source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, evidence)`

**Returns** `Promise<Readonly<{ scope: "pcm-audit-package-evidence"; origins: Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; ... 4 more ...; claimId: string; }>; ... 4 more ...; verifiedResources: readonly Readonly<...>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1150) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1851)

## verifyPackagedPcmAuditOrigins

[JA](../../../../ja/sdk/reference/typescript/evidence.md#verifypackagedpcmauditorigins) · [ES](../../../../es/sdk/reference/typescript/evidence.md#verifypackagedpcmauditorigins) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#verifypackagedpcmauditorigins)

**When to use**　Inspect the PCM audit delivered with a project.

**What you get**　Verify the audit records and their provenance against the target package.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Recheck the saved package/external classification of the listed resources.

~~~typescript
verifyPackagedPcmAuditOrigins(audit: unknown, project: OstfpInspection, memberPath: string, maxReportBytes: number): Promise<Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; scope: "pcm-audit-package-origins"; memberPath: string; reportIdentity: Readonly<...>; observationId: string; claimId: string; }>>
~~~

**Call** `await verifyPackagedPcmAuditOrigins(audit, project, memberPath, maxReportBytes)`

**Returns** `Promise<Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; scope: "pcm-audit-package-origins"; memberPath: string; reportIdentity: Readonly<...>; observationId: string; claimId: string; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1113) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1845)

## verifyPcmAuditRecord

[JA](../../../../ja/sdk/reference/typescript/evidence.md#verifypcmauditrecord) · [ES](../../../../es/sdk/reference/typescript/evidence.md#verifypcmauditrecord) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#verifypcmauditrecord)

**When to use**　Verify the target and conditions of an audio comparison audit.

**What you get**　Check a record or a set of target ranges. Editing samples requires a separate audio operation.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Recheck the report and the resources explicitly listed in a version 1 local audit.

~~~typescript
verifyPcmAuditRecord(audit: unknown, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number): Promise<Readonly<{ scope: "pcm-audit-listed-identities"; reportIdentity: Readonly<ArtifactIdentity>; observationId: string; claimId: string; verifiedResources: readonly Readonly<{ ...; }>[]; }>>
~~~

**Call** `await verifyPcmAuditRecord(audit, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes)`

**Returns** `Promise<Readonly<{ scope: "pcm-audit-listed-identities"; reportIdentity: Readonly<ArtifactIdentity>; observationId: string; claimId: string; verifiedResources: readonly Readonly<{ ...; }>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1085) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1777)

## verifyPcmAuditScope

[JA](../../../../ja/sdk/reference/typescript/evidence.md#verifypcmauditscope) · [ES](../../../../es/sdk/reference/typescript/evidence.md#verifypcmauditscope) · [ZH](../../../../zh/sdk/reference/typescript/evidence.md#verifypcmauditscope)

**When to use**　Verify the target and conditions of an audio comparison audit.

**What you get**　Check a record or a set of target ranges. Editing samples requires a separate audio operation.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Recheck all evidence required by the caller's selected observation scope.

~~~typescript
verifyPcmAuditScope(audit: unknown, source: Uint8Array, maxProfileBytes: number, claimId: string, evidenceIndex: number, reportSource: Uint8Array, maxReportBytes: number, suppliedResources: ReadonlyMap<string, Uint8Array>, maxResourceBytes: number, maxTotalResourceBytes: number, evidence: ObservationEvidenceOptions = {}): Promise<Readonly<{ scope: "pcm-audit-selected-identities"; evidenceScope: Readonly<{ includeDependencies: boolean; includeProcessResources: boolean; includeObservationEnvironmentResources: boolean; }>; reportIdentity: Readonly<...>; observationId: string; claimId: string; verifiedResources: readonly Readonly<...>[];...
~~~

**Call** `await verifyPcmAuditScope(audit, source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)`

**Returns** `Promise<Readonly<{ scope: "pcm-audit-selected-identities"; evidenceScope: Readonly<{ includeDependencies: boolean; includeProcessResources: boolean; includeObservationEnvironmentResources: boolean; }>; reportIdentity: Readonly<...>; observationId: string; claimId: string; verifiedResources: readonly Readonly<...>[];...`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1168) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1780)
