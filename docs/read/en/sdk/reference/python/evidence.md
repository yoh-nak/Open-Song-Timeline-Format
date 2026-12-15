# Python · Check capabilities and reproducibility

[![English](../../../../../images/nav/lang-en.svg)](evidence.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/evidence.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/evidence.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/evidence.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/python/evidence.md)



Check capabilities and reproducibility

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [author_draft_evidence](#author_draft_evidence) | Attach evidence to the project and identify what it describes. | Bind evidence to the source and specify its role when adding it to the package. |
| [check_implementation_offer](#check_implementation_offer) | Choose an implementation that meets the required operation and conditions. | Inspect each requirement for a named offer or select the first fully matching offer in declaration order. |
| [describe_capabilities](#describe_capabilities) | Discover SDK capabilities when an application starts. | Read this binding's declared operations and conditions as UTF-8. |
| [DraftEvidenceVerification](#draftevidenceverification) | Verify that external evidence describes the intended material. | Compare material identities to identify the evidence target. |
| [inspect_implementation_profile](#inspect_implementation_profile) | Find out what another app declares it supports. | Inspect its profile and local references to identify candidate capabilities. |
| [inspect_implementation_profile_evidence](#inspect_implementation_profile_evidence) | Check the structure and references of evidence supporting a capability claim. | Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile. |
| [inspect_packaged_observation_availability](#inspect_packaged_observation_availability) | Check whether the assets used for a reproducibility observation are available. | Match observation references to the evidence and see which assets the package provides. |
| [PCM_WAVE_S16LE_DECODER](#pcm_wave_s16le_decoder) | Identify the decoder used for a WAVE recording | Store this identifier in decodedAudio.decoderDescription for the corresponding bit depth. |
| [PCM_WAVE_S24LE_DECODER](#pcm_wave_s24le_decoder) | Identify the decoder used for a WAVE recording | Store this identifier in decodedAudio.decoderDescription for the corresponding bit depth. |
| [PcmComparisonUnavailableError](#pcmcomparisonunavailableerror) | Explain why two recordings cannot be compared | Inspect the mismatched sample rates, channel counts or frame counts of the two operands. |
| [recompute_implementation_observation_equality](#recompute_implementation_observation_equality) | Recheck a reproducibility report against actual data. | Evaluate the match conditions using verified references. |
| [recompute_implementation_observation_pcm](#recompute_implementation_observation_pcm) | Measure the difference between recordings of different bit depths | Compare 16- and 24-bit WAVE recordings on the same amplitude scale for peak or RMS error. |
| [recompute_packaged_observation](#recompute_packaged_observation) | Recheck a package observation using specified evidence. | Get a recomputed result from the package references and supplied external materials. |
| [record_packaged_equality_observation](#record_packaged_equality_observation) | Record whether local assets match in the current observation. | Run the comparison under the supported fixed-version conditions and record its result. |
| [select_offer](#select_offer) | Choose an implementation that meets the required operation and conditions. | Inspect each requirement for a named offer or select the first fully matching offer in declaration order. |
| [validate_reproducibility_graph](#validate_reproducibility_graph) | Check the structure and references of evidence supporting a capability claim. | Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile. |
| [verify_draft_evidence](#verify_draft_evidence) | Verify that external evidence describes the intended material. | Compare material identities to identify the evidence target. |
| [verify_implementation_observation_bindings](#verify_implementation_observation_bindings) | Check whether the assets used for a reproducibility observation are available. | Match observation references to the evidence and see which assets the package provides. |
| [verify_packaged_pcm_audit](#verify_packaged_pcm_audit) | Inspect the PCM audit delivered with a project. | Verify the audit records and their provenance against the target package. |
| [verify_packaged_pcm_audit_origins](#verify_packaged_pcm_audit_origins) | Inspect the PCM audit delivered with a project. | Verify the audit records and their provenance against the target package. |
| [verify_pcm_audit_record](#verify_pcm_audit_record) | Verify the target and conditions of an audio comparison audit. | Check a record or a set of target ranges. Editing samples requires a separate audio operation. |
| [verify_pcm_audit_scope](#verify_pcm_audit_scope) | Verify the target and conditions of an audio comparison audit. | Check a record or a set of target ranges. Editing samples requires a separate audio operation. |

## author_draft_evidence

[JA](../../../../ja/sdk/reference/python/evidence.md#author_draft_evidence) · [ES](../../../../es/sdk/reference/python/evidence.md#author_draft_evidence) · [ZH](../../../../zh/sdk/reference/python/evidence.md#author_draft_evidence)

**When to use**　Attach evidence to the project and identify what it describes.

**What you get**　Bind evidence to the source and specify its role when adding it to the package.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Author a binding to an exact draft artifact with no execution or observation.

~~~python
author_draft_evidence(source: bytes | bytearray, limits: OstfpLimits, *, kind: Literal['generation-context', 'reproducibility-claim'], identifier: str, history_id: str | None=None) -> dict[str, object]
~~~

**Call** `author_draft_evidence(source, limits, kind=kind, identifier=identifier, history_id=history_id)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L14) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1646)

## check_implementation_offer

[JA](../../../../ja/sdk/reference/python/evidence.md#check_implementation_offer) · [ES](../../../../es/sdk/reference/python/evidence.md#check_implementation_offer) · [ZH](../../../../zh/sdk/reference/python/evidence.md#check_implementation_offer)

**When to use**　Choose an implementation that meets the required operation and conditions.

**What you get**　Inspect each requirement for a named offer or select the first fully matching offer in declaration order.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Compare declared conditions for one explicitly named offer.

~~~python
check_implementation_offer(source: bytes | bytearray, max_byte_length: int, offer_id: str, request: dict[str, object]) -> dict[str, object]
~~~

**Call** `check_implementation_offer(source, max_byte_length, offer_id, request)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1400) · [Operation contract](../../API_REFERENCE.md#selecting-a-declared-offer) · [Usage example](../../../../../../examples/sdk/check-adoption.py#L25)

## describe_capabilities

[JA](../../../../ja/sdk/reference/python/evidence.md#describe_capabilities) · [ES](../../../../es/sdk/reference/python/evidence.md#describe_capabilities) · [ZH](../../../../zh/sdk/reference/python/evidence.md#describe_capabilities)

**When to use**　Discover SDK capabilities when an application starts.

**What you get**　Read this binding's declared operations and conditions as UTF-8.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Return a fresh UTF-8 snapshot of this binding's bounded operation offers.

~~~python
describe_capabilities() -> bytes
~~~

**Call** `describe_capabilities()`

**Returns** `bytes`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L21) · [Operation contract](../../API_REFERENCE.md#describe-this-implementation) · [Usage example](../../../../../../examples/sdk/check-adoption.py#L42)

## DraftEvidenceVerification

[JA](../../../../ja/sdk/reference/python/evidence.md#draftevidenceverification) · [ES](../../../../es/sdk/reference/python/evidence.md#draftevidenceverification) · [ZH](../../../../zh/sdk/reference/python/evidence.md#draftevidenceverification)

**When to use**　Verify that external evidence describes the intended material.

**What you get**　Compare material identities to identify the evidence target.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~python
DraftEvidenceVerification
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `project: OstfpInspection` | — |

**Used by** [verify_draft_evidence](evidence.md#verify_draft_evidence)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L45)

## inspect_implementation_profile

[JA](../../../../ja/sdk/reference/python/evidence.md#inspect_implementation_profile) · [ES](../../../../es/sdk/reference/python/evidence.md#inspect_implementation_profile) · [ZH](../../../../zh/sdk/reference/python/evidence.md#inspect_implementation_profile)

**When to use**　Find out what another app declares it supports.

**What you get**　Inspect its profile and local references to identify candidate capabilities.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Inspect local declaration references and retain exact bytes without resolving evidence artifacts.

~~~python
inspect_implementation_profile(source: bytes | bytearray, max_byte_length: int) -> dict[str, object]
~~~

**Call** `inspect_implementation_profile(source, max_byte_length)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L271) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../examples/sdk/check-instrument-adoption.py#L450)

## inspect_implementation_profile_evidence

[JA](../../../../ja/sdk/reference/python/evidence.md#inspect_implementation_profile_evidence) · [ES](../../../../es/sdk/reference/python/evidence.md#inspect_implementation_profile_evidence) · [ZH](../../../../zh/sdk/reference/python/evidence.md#inspect_implementation_profile_evidence)

**When to use**　Check the structure and references of evidence supporting a capability claim.

**What you get**　Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Verify a supplied artifact and resolve only supported native report record types.

~~~python
inspect_implementation_profile_evidence(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int) -> dict[str, object]
~~~

**Call** `inspect_implementation_profile_evidence(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L359) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../examples/sdk/check-instrument-adoption.py#L478)

## inspect_packaged_observation_availability

[JA](../../../../ja/sdk/reference/python/evidence.md#inspect_packaged_observation_availability) · [ES](../../../../es/sdk/reference/python/evidence.md#inspect_packaged_observation_availability) · [ZH](../../../../zh/sdk/reference/python/evidence.md#inspect_packaged_observation_availability)

**When to use**　Check whether the assets used for a reproducibility observation are available.

**What you get**　Match observation references to the evidence and see which assets the package provides.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Inspect the selected observation's Manifest resource bindings.

~~~python
inspect_packaged_observation_availability(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, *, include_dependencies: bool=True, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**Call** `inspect_packaged_observation_availability(source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L444) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2273)

## PCM_WAVE_S16LE_DECODER

[JA](../../../../ja/sdk/reference/python/evidence.md#pcm_wave_s16le_decoder) · [ES](../../../../es/sdk/reference/python/evidence.md#pcm_wave_s16le_decoder) · [ZH](../../../../zh/sdk/reference/python/evidence.md#pcm_wave_s16le_decoder)

**When to use**　Identify the decoder used for a WAVE recording.

**What you get**　Store this identifier in decodedAudio.decoderDescription for the corresponding bit depth.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~python
PCM_WAVE_S16LE_DECODER = 'ostf-sdk-riff-wave-s16le-v1'
~~~

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1055) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations)

## PCM_WAVE_S24LE_DECODER

[JA](../../../../ja/sdk/reference/python/evidence.md#pcm_wave_s24le_decoder) · [ES](../../../../es/sdk/reference/python/evidence.md#pcm_wave_s24le_decoder) · [ZH](../../../../zh/sdk/reference/python/evidence.md#pcm_wave_s24le_decoder)

**When to use**　Identify the decoder used for a WAVE recording.

**What you get**　Store this identifier in decodedAudio.decoderDescription for the corresponding bit depth.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Identifies packed signed 24-bit linear PCM in a supported RIFF/WAVE stream.

~~~python
PCM_WAVE_S24LE_DECODER = 'ostf-sdk-riff-wave-s24le-v1'
~~~

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1056) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations)

## PcmComparisonUnavailableError

[JA](../../../../ja/sdk/reference/python/evidence.md#pcmcomparisonunavailableerror) · [ES](../../../../es/sdk/reference/python/evidence.md#pcmcomparisonunavailableerror) · [ZH](../../../../zh/sdk/reference/python/evidence.md#pcmcomparisonunavailableerror)

**When to use**　Explain why two recordings cannot be compared.

**What you get**　Inspect the mismatched sample rates, channel counts or frame counts of the two operands.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

A comparison mismatch after the evidence and both PCM operands were verified.

~~~python
PcmComparisonUnavailableError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self, message, verified_evidence, field, subject, reference)` | — |
| `to_audit_record(self, *, include_package_identity: bool=True) -> dict[str, object]` | Keep the conditions that are not able to perform the audio comparison in the audit record. Describe this local check without embedding original report or resource bytes. |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1072) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations)

## recompute_implementation_observation_equality

[JA](../../../../ja/sdk/reference/python/evidence.md#recompute_implementation_observation_equality) · [ES](../../../../es/sdk/reference/python/evidence.md#recompute_implementation_observation_equality) · [ZH](../../../../zh/sdk/reference/python/evidence.md#recompute_implementation_observation_equality)

**When to use**　Recheck a reproducibility report against actual data.

**What you get**　Evaluate the match conditions using verified references.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Recompute a native equality criterion over verified resource bindings.

~~~python
recompute_implementation_observation_equality(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**Call** `recompute_implementation_observation_equality(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L941) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2320)

## recompute_implementation_observation_pcm

[JA](../../../../ja/sdk/reference/python/evidence.md#recompute_implementation_observation_pcm) · [ES](../../../../es/sdk/reference/python/evidence.md#recompute_implementation_observation_pcm) · [ZH](../../../../zh/sdk/reference/python/evidence.md#recompute_implementation_observation_pcm)

**When to use**　Measure the difference between recordings of different bit depths.

**What you get**　Compare 16- and 24-bit WAVE recordings on the same amplitude scale for peak or RMS error.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

![Right-channel samples on the same amplitude scale](../../../../../images/workshop/pcm-depth.svg)

On the 24-bit scale only the second right-channel sample changes, from −256 to −255. The second right-channel sample differs by one 24-bit step.

Compare normalized samples from bound signed 16- or 24-bit WAVE recordings.

~~~python
recompute_implementation_observation_pcm(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, max_compared_frames: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**Call** `recompute_implementation_observation_pcm(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, max_compared_frames, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1279) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../examples/sdk/pcm-depth/compare.py#L10)

## recompute_packaged_observation

[JA](../../../../ja/sdk/reference/python/evidence.md#recompute_packaged_observation) · [ES](../../../../es/sdk/reference/python/evidence.md#recompute_packaged_observation) · [ZH](../../../../zh/sdk/reference/python/evidence.md#recompute_packaged_observation)

**When to use**　Recheck a package observation using specified evidence.

**What you get**　Get a recomputed result from the package references and supplied external materials.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Recompute using package bindings and explicitly supplied external evidence.

~~~python
recompute_packaged_observation(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int, max_compared_frames: int | None=None, *, include_dependencies: bool=True, include_process_resources: bool=False, include_observation_environment_resources: bool=False, external_resources: dict[str, bytes | bytearray] | None=None) -> dict[str, object]
~~~

**Call** `recompute_packaged_observation(source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, max_resource_bytes, max_total_resource_bytes, max_compared_frames, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources, external_resources=external_resources)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L470) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../examples/sdk/pcm-depth/compare-project.py#L10)

## record_packaged_equality_observation

[JA](../../../../ja/sdk/reference/python/evidence.md#record_packaged_equality_observation) · [ES](../../../../es/sdk/reference/python/evidence.md#record_packaged_equality_observation) · [ZH](../../../../zh/sdk/reference/python/evidence.md#record_packaged_equality_observation)

**When to use**　Record whether local assets match in the current observation.

**What you get**　Run the comparison under the supported fixed-version conditions and record its result.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Execute an unconditional fixed Reproducibility equality claim against its local Manifest bindings.

~~~python
record_packaged_equality_observation(project: OstfpInspection, claim_id: str, actor: dict, max_total_resource_bytes: int) -> dict
~~~

**Call** `record_packaged_equality_observation(project, claim_id, actor, max_total_resource_bytes)`

**Returns** `dict`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L982) · [Operation contract](../../API_REFERENCE.md#record-a-packaged-equality-observation) · [Usage example](../../../../../../examples/sdk/observe_equality.py#L18)

## select_offer

[JA](../../../../ja/sdk/reference/python/evidence.md#select_offer) · [ES](../../../../es/sdk/reference/python/evidence.md#select_offer) · [ZH](../../../../zh/sdk/reference/python/evidence.md#select_offer)

**When to use**　Choose an implementation that meets the required operation and conditions.

**What you get**　Inspect each requirement for a named offer or select the first fully matching offer in declaration order.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Choose the first fully matched declaration in document order.

~~~python
select_offer(source: bytes | bytearray, max_byte_length: int, request: dict[str, object]) -> dict[str, object]
~~~

**Call** `select_offer(source, max_byte_length, request)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1412) · [Operation contract](../../API_REFERENCE.md#selecting-a-declared-offer) · [Usage example](../../../../../../examples/sdk/check-adoption.py#L24)

## validate_reproducibility_graph

[JA](../../../../ja/sdk/reference/python/evidence.md#validate_reproducibility_graph) · [ES](../../../../es/sdk/reference/python/evidence.md#validate_reproducibility_graph) · [ZH](../../../../zh/sdk/reference/python/evidence.md#validate_reproducibility_graph)

**When to use**　Check the structure and references of evidence supporting a capability claim.

**What you get**　Graph inspection follows relationships inside the document. Supply the external evidence when checking an implementation profile.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Validate document-local declarations without selecting or executing an observation.

~~~python
validate_reproducibility_graph(source: bytes | bytearray, max_bytes: int, max_findings: int | None=None) -> dict[str, object]
~~~

**Call** `validate_reproducibility_graph(source, max_bytes, max_findings)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L675) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2119)

## verify_draft_evidence

[JA](../../../../ja/sdk/reference/python/evidence.md#verify_draft_evidence) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_draft_evidence) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_draft_evidence)

**When to use**　Verify that external evidence describes the intended material.

**What you get**　Compare material identities to identify the evidence target.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Verify bounded external JSON against the exact draft package it claims.

~~~python
verify_draft_evidence(source: bytes | bytearray, limits: OstfpLimits, evidence: bytes | bytearray, max_evidence_bytes: int) -> DraftEvidenceVerification
~~~

**Call** `verify_draft_evidence(source, limits, evidence, max_evidence_bytes)`

**Returns** `DraftEvidenceVerification`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L51) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1427)

## verify_implementation_observation_bindings

[JA](../../../../ja/sdk/reference/python/evidence.md#verify_implementation_observation_bindings) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_implementation_observation_bindings) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_implementation_observation_bindings)

**When to use**　Check whether the assets used for a reproducibility observation are available.

**What you get**　Match observation references to the evidence and see which assets the package provides.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Verify artifact bindings of an observation reported as met or unmet.

~~~python
verify_implementation_observation_bindings(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**Call** `verify_implementation_observation_bindings(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L407) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2244)

## verify_packaged_pcm_audit

[JA](../../../../ja/sdk/reference/python/evidence.md#verify_packaged_pcm_audit) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_packaged_pcm_audit) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_packaged_pcm_audit)

**When to use**　Inspect the PCM audit delivered with a project.

**What you get**　Verify the audit records and their provenance against the target package.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify archive pins, provenance, and selected evidence bytes without rerunning the comparison.

~~~python
verify_packaged_pcm_audit(audit: object, source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int, *, external_resources: dict[str, bytes | bytearray] | None=None, include_dependencies: bool | None=None, include_process_resources: bool | None=None, include_observation_environment_resources: bool | None=None) -> dict[str, object]
~~~

**Call** `verify_packaged_pcm_audit(audit, source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, max_resource_bytes, max_total_resource_bytes, external_resources=external_resources, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1208) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2645)

## verify_packaged_pcm_audit_origins

[JA](../../../../ja/sdk/reference/python/evidence.md#verify_packaged_pcm_audit_origins) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_packaged_pcm_audit_origins) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_packaged_pcm_audit_origins)

**When to use**　Inspect the PCM audit delivered with a project.

**What you get**　Verify the audit records and their provenance against the target package.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance) · [OSTFP](../../../../../OVERVIEW.md#project)

Recheck the saved package/external classification of the listed resources.

~~~python
verify_packaged_pcm_audit_origins(audit: object, project: OstfpInspection, member_path: str, max_report_bytes: int) -> dict[str, object]
~~~

**Call** `verify_packaged_pcm_audit_origins(audit, project, member_path, max_report_bytes)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1175) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2639)

## verify_pcm_audit_record

[JA](../../../../ja/sdk/reference/python/evidence.md#verify_pcm_audit_record) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_pcm_audit_record) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_pcm_audit_record)

**When to use**　Verify the target and conditions of an audio comparison audit.

**What you get**　Check a record or a set of target ranges. Editing samples requires a separate audio operation.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Recheck the report and the resources explicitly listed in a version 1 local audit.

~~~python
verify_pcm_audit_record(audit: object, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int) -> dict[str, object]
~~~

**Call** `verify_pcm_audit_record(audit, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1149) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2565)

## verify_pcm_audit_scope

[JA](../../../../ja/sdk/reference/python/evidence.md#verify_pcm_audit_scope) · [ES](../../../../es/sdk/reference/python/evidence.md#verify_pcm_audit_scope) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_pcm_audit_scope)

**When to use**　Verify the target and conditions of an audio comparison audit.

**What you get**　Check a record or a set of target ranges. Editing samples requires a separate audio operation.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Recheck all evidence required by the caller's selected observation scope.

~~~python
verify_pcm_audit_scope(audit: object, source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool | None=None, include_process_resources: bool | None=None, include_observation_environment_resources: bool | None=None) -> dict[str, object]
~~~

**Call** `verify_pcm_audit_scope(audit, source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1231) · [Operation contract](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2570)
