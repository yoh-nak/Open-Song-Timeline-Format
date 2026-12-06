# JavaScript · Check capabilities and reproducibility

[![English](../../../../../images/nav/lang-en.svg)](evidence.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/evidence.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/evidence.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/evidence.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/javascript/evidence.md)



Check capabilities and reproducibility

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [authorDraftEvidence](#authordraftevidence) | Attach evidence to the project and identify what it describes. | Bind evidence to the source and specify its role when adding it to the package. |
| [checkImplementationOffer](#checkimplementationoffer) | Choose an implementation that meets the required operation and conditions. | Inspect each requirement for a named offer or select the first fully matching offer in declaration order. |
| [describeCapabilities](#describecapabilities) | Discover SDK capabilities when an application starts. | Read this binding's declared operations and conditions as UTF-8. |
| [inspectImplementationProfile](#inspectimplementationprofile) | Find out what another app declares it supports. | Inspect its profile and local references to identify candidate capabilities. |
| [inspectImplementationProfileEvidence](#inspectimplementationprofileevidence) | Check the structure and references of evidence supporting a capability claim. | Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile. |
| [inspectPackagedObservationAvailability](#inspectpackagedobservationavailability) | Check whether the assets used for a reproducibility observation are available. | Match observation references to the evidence and see which assets the package provides. |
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

[JA](../../../../ja/sdk/reference/javascript/evidence.md#authordraftevidence) · [ES](../../../../es/sdk/reference/javascript/evidence.md#authordraftevidence) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#authordraftevidence)

**When to use**　Attach evidence to the project and identify what it describes.

**What you get**　Bind evidence to the source and specify its role when adding it to the package.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Author a binding to an exact draft artifact without executing a request or making an observation.

~~~js
await authorDraftEvidence(source, limits, input)
~~~

**Returns** `Promise<Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-evidence.ts#L14) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft-adoption.mjs#L31)

## checkImplementationOffer

[JA](../../../../ja/sdk/reference/javascript/evidence.md#checkimplementationoffer) · [ES](../../../../es/sdk/reference/javascript/evidence.md#checkimplementationoffer) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#checkimplementationoffer)

**When to use**　Choose an implementation that meets the required operation and conditions.

**What you get**　Inspect each requirement for a named offer or select the first fully matching offer in declaration order.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Compare declared conditions for one explicitly named offer.

~~~js
checkImplementationOffer(source, maxByteLength, offerId, request)
~~~

**Returns** `Readonly<{ scope: "implementation-offer-conditions"; original: ByteSequence; offer: Readonly<{ effectiveLimits: Readonly<Record<string, number | readonly number[]>>; emptyLimitIntersections: readonly string[]; ... 4 more ...; requiredDependencies: readonly Readonly<...>[]; }>; status: "unavailable" | ... 2 more ... ...`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1366) · [Operation contract](../../API_REFERENCE.md#selecting-a-declared-offer) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1181)

## describeCapabilities

[JA](../../../../ja/sdk/reference/javascript/evidence.md#describecapabilities) · [ES](../../../../es/sdk/reference/javascript/evidence.md#describecapabilities) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#describecapabilities)

**When to use**　Discover SDK capabilities when an application starts.

**What you get**　Read this binding's declared operations and conditions as UTF-8.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Return a fresh UTF-8 snapshot of this binding's bounded operation offers.

~~~js
describeCapabilities()
~~~

**Returns** `Uint8Array`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L16) · [Operation contract](../../API_REFERENCE.md#describe-this-implementation) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1175)

## inspectImplementationProfile

[JA](../../../../ja/sdk/reference/javascript/evidence.md#inspectimplementationprofile) · [ES](../../../../es/sdk/reference/javascript/evidence.md#inspectimplementationprofile) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#inspectimplementationprofile)

**When to use**　Find out what another app declares it supports.

**What you get**　Inspect its profile and local references to identify candidate capabilities.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Inspect declaration references and retain the exact bytes without resolving evidence artifacts.

~~~js
inspectImplementationProfile(source, maxByteLength)
~~~

**Returns** `Readonly<{ scope: "implementation-profile-declarations"; original: ByteSequence; profileId: string; implementationId: string; implementationVersion: string; claims: readonly Readonly<{ id: string; ... 11 more ...; limits: Readonly<...>; }>[]; offers: readonly Readonly<...>[]; dependencies: readonly Readonly<...>[]; }>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L255) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1176)

## inspectImplementationProfileEvidence

[JA](../../../../ja/sdk/reference/javascript/evidence.md#inspectimplementationprofileevidence) · [ES](../../../../es/sdk/reference/javascript/evidence.md#inspectimplementationprofileevidence) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#inspectimplementationprofileevidence)

**When to use**　Check the structure and references of evidence supporting a capability claim.

**What you get**　Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Verify a supplied evidence artifact and resolve only supported native report record types.

~~~js
await inspectImplementationProfileEvidence(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes)
~~~

**Returns** `Promise<Readonly<{ status: "artifact-only"; original: ByteSequence; report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; reference: Readonly<...>; }> | Readonly<...> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L330) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1428)

## inspectPackagedObservationAvailability

[JA](../../../../ja/sdk/reference/javascript/evidence.md#inspectpackagedobservationavailability) · [ES](../../../../es/sdk/reference/javascript/evidence.md#inspectpackagedobservationavailability) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#inspectpackagedobservationavailability)

**When to use**　Check whether the assets used for a reproducibility observation are available.

**What you get**　Match observation references to the evidence and see which assets the package provides.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Inspect only the selected observation's Manifest resource bindings.

~~~js
await inspectPackagedObservationAvailability(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, evidence)
~~~

**Returns** `Promise<Readonly<{ scope: "packaged-observation-availability"; memberPath: string; criterionKind: unknown; resources: readonly (Readonly<{ resourceId: string; status: "bound"; }> | Readonly<{ resourceId: string; status: "unbound"; }>)[]; ... 16 more ...; reference: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L418) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1481)

## PcmComparisonUnavailableError

[JA](../../../../ja/sdk/reference/javascript/evidence.md#pcmcomparisonunavailableerror) · [ES](../../../../es/sdk/reference/javascript/evidence.md#pcmcomparisonunavailableerror) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#pcmcomparisonunavailableerror)

**When to use**　Explain why two recordings cannot be compared.

**What you get**　Inspect the mismatched sample rates, channel counts or frame counts of the two operands.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

A comparison mismatch after the evidence and both PCM operands were verified.

~~~js
PcmComparisonUnavailableError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `new PcmComparisonUnavailableError(message, verifiedEvidence, mismatch, externallySuppliedResourceIds, packageIdentity)` | — |
| `instance.toAuditRecord({ includePackageIdentity = true })` | Keep the conditions that are not able to perform the audio comparison in the audit record. Describe this local check without embedding original report or resource bytes. |

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1006) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS16leDecoder

[JA](../../../../ja/sdk/reference/javascript/evidence.md#pcmwaves16ledecoder) · [ES](../../../../es/sdk/reference/javascript/evidence.md#pcmwaves16ledecoder) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#pcmwaves16ledecoder)

**When to use**　Identify the decoder used for a WAVE recording.

**What you get**　Store this identifier in decodedAudio.decoderDescription for the corresponding bit depth.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~js
pcmWaveS16leDecoder: "ostf-sdk-riff-wave-s16le-v1"
~~~

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L990) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations)

## pcmWaveS24leDecoder

[JA](../../../../ja/sdk/reference/javascript/evidence.md#pcmwaves24ledecoder) · [ES](../../../../es/sdk/reference/javascript/evidence.md#pcmwaves24ledecoder) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#pcmwaves24ledecoder)

**When to use**　Identify the decoder used for a WAVE recording.

**What you get**　Store this identifier in decodedAudio.decoderDescription for the corresponding bit depth.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Identifies packed signed 24-bit linear PCM in a supported RIFF/WAVE stream.

~~~js
pcmWaveS24leDecoder: "ostf-sdk-riff-wave-s24le-v1"
~~~

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L992) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations)

## recomputeImplementationObservationEquality

[JA](../../../../ja/sdk/reference/javascript/evidence.md#recomputeimplementationobservationequality) · [ES](../../../../es/sdk/reference/javascript/evidence.md#recomputeimplementationobservationequality) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#recomputeimplementationobservationequality)

**When to use**　Recheck a reproducibility report against actual data.

**What you get**　Evaluate the match conditions using verified references.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Recompute a native equality criterion over verified resource bindings.

~~~js
await recomputeImplementationObservationEquality(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**Returns** `Promise<Readonly<{ scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; matchesReportedStatus: boolean; ... 18 more ...; reference: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L879) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1521)

## recomputeImplementationObservationPcm

[JA](../../../../ja/sdk/reference/javascript/evidence.md#recomputeimplementationobservationpcm) · [ES](../../../../es/sdk/reference/javascript/evidence.md#recomputeimplementationobservationpcm) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#recomputeimplementationobservationpcm)

**When to use**　Measure the difference between recordings of different bit depths.

**What you get**　Compare 16- and 24-bit WAVE recordings on the same amplitude scale for peak or RMS error.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

![Right-channel samples on the same amplitude scale](../../../../../images/workshop/pcm-depth.svg)

On the 24-bit scale only the second right-channel sample changes, from −256 to −255. The second right-channel sample differs by one 24-bit step.

Compare decoded amplitudes in bound signed 16- or 24-bit WAVE recordings on their declared frame clocks.

~~~js
await recomputeImplementationObservationPcm(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)
~~~

**Returns** `Promise<Readonly<{ scope: "implementation-observation-pcm"; criterion: "pcm-max-absolute-error" | "pcm-root-mean-square-error"; computedValue: number; unit: "normalized-linear-amplitude"; ... 23 more ...; reference: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1221) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../examples/sdk/pcm-depth/compare.mjs#L9)

## recomputePackagedObservation

[JA](../../../../ja/sdk/reference/javascript/evidence.md#recomputepackagedobservation) · [ES](../../../../es/sdk/reference/javascript/evidence.md#recomputepackagedobservation) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#recomputepackagedobservation)

**When to use**　Recheck a package observation using specified evidence.

**What you get**　Get a recomputed result from the package references and supplied external materials.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Recompute a native comparison using package bindings and explicitly supplied external evidence.

~~~js
await recomputePackagedObservation(source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, maxComparedFrames, evidence)
~~~

**Returns** `Promise<Readonly<{ externallySuppliedResourceIds: readonly string[]; scope: "implementation-observation-equality"; criterion: "bytes-equal" | "json-value-equal"; equal: boolean; computedStatus: "met" | "unmet"; ... 19 more ...; reference: Readonly<...>; } | { ...; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L816) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../examples/sdk/pcm-depth/compare-project.mjs#L10)

## recordPackagedEqualityObservation

[JA](../../../../ja/sdk/reference/javascript/evidence.md#recordpackagedequalityobservation) · [ES](../../../../es/sdk/reference/javascript/evidence.md#recordpackagedequalityobservation) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#recordpackagedequalityobservation)

**When to use**　Record whether local assets match in the current observation.

**What you get**　Run the comparison under the supported fixed-version conditions and record its result.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Execute an unconditional fixed Reproducibility equality claim against its local Manifest bindings.

~~~js
await recordPackagedEqualityObservation(project, claimId, actor, maxTotalResourceBytes)
~~~

**Returns** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; reportSha256: string; path: string; environment: { id: string; software: { id: string; name: string; version: "0.12.0-dev.0"; }[]; platform: { ...; }; limitations: never[]; }; observation: { ...; }; }>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L915) · [Operation contract](../../API_REFERENCE.md#record-a-packaged-equality-observation) · [Usage example](../../../../../../examples/sdk/observe_equality.mjs#L6)

## selectOffer

[JA](../../../../ja/sdk/reference/javascript/evidence.md#selectoffer) · [ES](../../../../es/sdk/reference/javascript/evidence.md#selectoffer) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#selectoffer)

**When to use**　Choose an implementation that meets the required operation and conditions.

**What you get**　Inspect each requirement for a named offer or select the first fully matching offer in declaration order.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Choose the first fully matched declaration in document order.

~~~js
selectOffer(source, maxByteLength, request)
~~~

**Returns** `Readonly<{ scope: "implementation-offer-selection"; original: ByteSequence; selectedOfferId: string | null; assessments: readonly Readonly<{ offerId: string; status: "unavailable" | "unknown" | "unsupported" | "declared-match"; findings: readonly Readonly<...>[]; }>[]; }>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1375) · [Operation contract](../../API_REFERENCE.md#selecting-a-declared-offer) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1224)

## validateReproducibilityGraph

[JA](../../../../ja/sdk/reference/javascript/evidence.md#validatereproducibilitygraph) · [ES](../../../../es/sdk/reference/javascript/evidence.md#validatereproducibilitygraph) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#validatereproducibilitygraph)

**When to use**　Check the structure and references of evidence supporting a capability claim.

**What you get**　Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Validate document-local declarations without selecting or executing an observation.

~~~js
validateReproducibilityGraph(source, maxBytes, maxFindings)
~~~

**Returns** `Readonly<{ original: ByteSequence; provenance: readonly Readonly<{ processId: string; environmentId: string; softwareId: string; streamIds: readonly string[]; dependencies: string[]; resourceIds: readonly string[]; }>[] | undefined; ... 5 more ...; truncated: false; }>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L571) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1321)

## verifyDraftEvidence

[JA](../../../../ja/sdk/reference/javascript/evidence.md#verifydraftevidence) · [ES](../../../../es/sdk/reference/javascript/evidence.md#verifydraftevidence) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifydraftevidence)

**When to use**　Verify that external evidence describes the intended material.

**What you get**　Compare material identities to identify the evidence target.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Verify a bounded external JSON binding against the exact draft package it claims.

~~~js
await verifyDraftEvidence(source, limits, evidence, maxEvidenceBytes)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ historicalSource?: Readonly<{ id: string; artifact: ArtifactIdentity; }>; assertion?: "unknown"; profile: "OSTF-Draft-Evidence"; profileVersion: "0.1.0-draft.1"; kind: "generation-context" | "reproducibility-claim"; id: string; subject: Readonly<...>; }>...`

[Declaration](../../../../../../sdk/typescript/src/native-evidence.ts#L44) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L625)

## verifyImplementationObservationBindings

[JA](../../../../ja/sdk/reference/javascript/evidence.md#verifyimplementationobservationbindings) · [ES](../../../../es/sdk/reference/javascript/evidence.md#verifyimplementationobservationbindings) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifyimplementationobservationbindings)

**When to use**　Check whether the assets used for a reproducibility observation are available.

**What you get**　Match observation references to the evidence and see which assets the package provides.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Verify direct artifact bindings of an observation reported as met or unmet.

~~~js
await verifyImplementationObservationBindings(source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, includeDependencies, includeProcessResources, includeObservationEnvironmentResources)
~~~

**Returns** `Promise<Readonly<{ bindings: readonly Readonly<{ dependencies?: readonly string[]; resourceId: string; original: ByteSequence; identity: Readonly<ArtifactIdentity>; }>[]; ... 17 more ...; reference: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L376) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1454)

## verifyPackagedPcmAudit

[JA](../../../../ja/sdk/reference/javascript/evidence.md#verifypackagedpcmaudit) · [ES](../../../../es/sdk/reference/javascript/evidence.md#verifypackagedpcmaudit) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifypackagedpcmaudit)

**When to use**　Inspect the PCM audit delivered with a project.

**What you get**　Verify the audit records and their provenance against the target package.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify archive pins, provenance, and selected evidence bytes without rerunning the comparison.

~~~js
await verifyPackagedPcmAudit(audit, source, maxProfileBytes, claimId, evidenceIndex, project, memberPath, maxReportBytes, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**Returns** `Promise<Readonly<{ scope: "pcm-audit-package-evidence"; origins: Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; ... 4 more ...; claimId: string; }>; ... 4 more ...; verifiedResources: readonly Readonly<...>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1156) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1851)

## verifyPackagedPcmAuditOrigins

[JA](../../../../ja/sdk/reference/javascript/evidence.md#verifypackagedpcmauditorigins) · [ES](../../../../es/sdk/reference/javascript/evidence.md#verifypackagedpcmauditorigins) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifypackagedpcmauditorigins)

**When to use**　Inspect the PCM audit delivered with a project.

**What you get**　Verify the audit records and their provenance against the target package.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Recheck the saved package/external classification of the listed resources.

~~~js
await verifyPackagedPcmAuditOrigins(audit, project, memberPath, maxReportBytes)
~~~

**Returns** `Promise<Readonly<{ resources: readonly Readonly<{ resourceId: string; status: "bound" | "unbound"; }>[]; packageIdentity?: Readonly<ArtifactIdentity>; scope: "pcm-audit-package-origins"; memberPath: string; reportIdentity: Readonly<...>; observationId: string; claimId: string; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1119) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1845)

## verifyPcmAuditRecord

[JA](../../../../ja/sdk/reference/javascript/evidence.md#verifypcmauditrecord) · [ES](../../../../es/sdk/reference/javascript/evidence.md#verifypcmauditrecord) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifypcmauditrecord)

**When to use**　Verify the target and conditions of an audio comparison audit.

**What you get**　Check a record or a set of target ranges. Editing samples requires a separate audio operation.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Recheck the report and the resources explicitly listed in a version 1 local audit.

~~~js
await verifyPcmAuditRecord(audit, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes)
~~~

**Returns** `Promise<Readonly<{ scope: "pcm-audit-listed-identities"; reportIdentity: Readonly<ArtifactIdentity>; observationId: string; claimId: string; verifiedResources: readonly Readonly<{ ...; }>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1091) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1777)

## verifyPcmAuditScope

[JA](../../../../ja/sdk/reference/javascript/evidence.md#verifypcmauditscope) · [ES](../../../../es/sdk/reference/javascript/evidence.md#verifypcmauditscope) · [ZH](../../../../zh/sdk/reference/javascript/evidence.md#verifypcmauditscope)

**When to use**　Verify the target and conditions of an audio comparison audit.

**What you get**　Check a record or a set of target ranges. Editing samples requires a separate audio operation.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Recheck all evidence required by the caller's selected observation scope.

~~~js
await verifyPcmAuditScope(audit, source, maxProfileBytes, claimId, evidenceIndex, reportSource, maxReportBytes, suppliedResources, maxResourceBytes, maxTotalResourceBytes, evidence)
~~~

**Returns** `Promise<Readonly<{ scope: "pcm-audit-selected-identities"; evidenceScope: Readonly<{ includeDependencies: boolean; includeProcessResources: boolean; includeObservationEnvironmentResources: boolean; }>; reportIdentity: Readonly<...>; observationId: string; claimId: string; verifiedResources: readonly Readonly<...>[];...`

[Declaration](../../../../../../sdk/typescript/src/implementation-profile.ts#L1174) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1780)
