# Python · Check capabilities and reproducibility

対応能力・根拠・再現性を確かめる。

[言語別索引 / Index](README.md)

## author_draft_evidence

![author_draft_evidence · function](../figures/python/api-author_draft_evidence.svg)

Author a binding to an exact draft artifact with no execution or observation.

~~~python
author_draft_evidence(source: bytes | bytearray, limits: OstfpLimits, *, kind: Literal['generation-context', 'reproducibility-claim'], identifier: str, history_id: str | None=None) -> dict[str, object]
~~~

**呼び出し方 / Call** `author_draft_evidence(source, limits, kind=kind, identifier=identifier, history_id=history_id)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_evidence.py#L14) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1239)

## check_implementation_offer

![check_implementation_offer · function](../figures/python/api-check_implementation_offer.svg)

Compare declared conditions for one explicitly named offer.

~~~python
check_implementation_offer(source: bytes | bytearray, max_byte_length: int, offer_id: str, request: dict[str, object]) -> dict[str, object]
~~~

**呼び出し方 / Call** `check_implementation_offer(source, max_byte_length, offer_id, request)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1291) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#selecting-a-declared-offer) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1528)

## describe_capabilities

![describe_capabilities · function](../figures/python/api-describe_capabilities.svg)

Return a fresh UTF-8 snapshot of this binding's bounded operation offers.

**用途**　capabilities — 呼び出し側が使える能力を調べる。

~~~python
describe_capabilities() -> bytes
~~~

**呼び出し方 / Call** `describe_capabilities()`

**戻り値 / Returns** `bytes`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L21) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#describe-this-implementation) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1519)

## DraftEvidenceVerification

![DraftEvidenceVerification · class](../figures/python/api-DraftEvidenceVerification.svg)

~~~python
DraftEvidenceVerification
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `binding: dict[str, object]`
- `project: OstfpInspection`

**この型を使う操作 / Used by** [verify_draft_evidence](evidence.md#verify_draft_evidence)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_evidence.py#L45)

## inspect_implementation_profile

![inspect_implementation_profile · function](../figures/python/api-inspect_implementation_profile.svg)

Inspect local declaration references and retain exact bytes without resolving evidence artifacts.

**用途**　implementation profile — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_implementation_profile(source: bytes | bytearray, max_byte_length: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `inspect_implementation_profile(source, max_byte_length)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L176) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1520)

## inspect_implementation_profile_evidence

![inspect_implementation_profile_evidence · function](../figures/python/api-inspect_implementation_profile_evidence.svg)

Verify a supplied artifact and resolve only supported native report record types.

**用途**　implementation profile evidence — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_implementation_profile_evidence(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `inspect_implementation_profile_evidence(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L264) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1772)

## inspect_packaged_observation_availability

![inspect_packaged_observation_availability · function](../figures/python/api-inspect_packaged_observation_availability.svg)

Inspect the selected observation's Manifest resource bindings.

**用途**　packaged observation availability — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_packaged_observation_availability(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, *, include_dependencies: bool=True, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**呼び出し方 / Call** `inspect_packaged_observation_availability(source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L349) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1837)

## PCM_WAVE_S16LE_DECODER

![PCM_WAVE_S16LE_DECODER · value](../figures/python/api-PCM_WAVE_S16LE_DECODER.svg)

~~~python
PCM_WAVE_S16LE_DECODER = 'ostf-sdk-riff-wave-s16le-v1'
~~~

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L957) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations)

## PcmComparisonUnavailableError

![PcmComparisonUnavailableError · class](../figures/python/api-PcmComparisonUnavailableError.svg)

A comparison mismatch after the evidence and both PCM operands were verified.

~~~python
PcmComparisonUnavailableError
~~~

**公開メンバー / Members**

- `__init__(self, message, verified_evidence, field, subject, reference)`
- `to_audit_record(self, *, include_package_identity: bool=True) -> dict[str, object]` — Describe this local check without embedding original report or resource bytes.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![PcmComparisonUnavailableError.to_audit_record](../figures/python/api-PcmComparisonUnavailableError.to_audit_record.svg)

</details>

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L973) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations)

## recompute_implementation_observation_equality

![recompute_implementation_observation_equality · function](../figures/python/api-recompute_implementation_observation_equality.svg)

Recompute a native equality criterion over verified resource bindings.

~~~python
recompute_implementation_observation_equality(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**呼び出し方 / Call** `recompute_implementation_observation_equality(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L843) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1884)

## recompute_implementation_observation_pcm

![recompute_implementation_observation_pcm · function](../figures/python/api-recompute_implementation_observation_pcm.svg)

Recompute native PCM metrics for the identified signed-16-bit WAVE decoder.

~~~python
recompute_implementation_observation_pcm(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, max_compared_frames: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**呼び出し方 / Call** `recompute_implementation_observation_pcm(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, max_compared_frames, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1180) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1969)

## recompute_packaged_observation

![recompute_packaged_observation · function](../figures/python/api-recompute_packaged_observation.svg)

Recompute using package bindings and explicitly supplied external evidence.

~~~python
recompute_packaged_observation(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int, max_compared_frames: int | None=None, *, include_dependencies: bool=True, include_process_resources: bool=False, include_observation_environment_resources: bool=False, external_resources: dict[str, bytes | bytearray] | None=None) -> dict[str, object]
~~~

**呼び出し方 / Call** `recompute_packaged_observation(source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, max_resource_bytes, max_total_resource_bytes, max_compared_frames, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources, external_resources=external_resources)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L375) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1845)

## record_packaged_equality_observation

![record_packaged_equality_observation · function](../figures/python/api-record_packaged_equality_observation.svg)

Execute an unconditional fixed Reproducibility equality claim against its local Manifest bindings.

**用途**　packaged equality observation — 観測した結果を記録する。

~~~python
record_packaged_equality_observation(project: OstfpInspection, claim_id: str, actor: dict, max_total_resource_bytes: int) -> dict
~~~

**呼び出し方 / Call** `record_packaged_equality_observation(project, claim_id, actor, max_total_resource_bytes)`

**戻り値 / Returns** `dict`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L884) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#record-a-packaged-equality-observation) · [実際の呼び出し / Example](../../../examples/sdk/observe_equality.py#L16)

## select_offer

![select_offer · function](../figures/python/api-select_offer.svg)

Choose the first fully matched declaration in document order.

**用途**　offer — 条件に合う候補を選ぶ。

~~~python
select_offer(source: bytes | bytearray, max_byte_length: int, request: dict[str, object]) -> dict[str, object]
~~~

**呼び出し方 / Call** `select_offer(source, max_byte_length, request)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1302) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#selecting-a-declared-offer) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1555)

## validate_reproducibility_graph

![validate_reproducibility_graph · function](../figures/python/api-validate_reproducibility_graph.svg)

Validate document-local declarations without selecting or executing an observation.

**用途**　reproducibility graph — 対象範囲を検査し、診断を得る。

~~~python
validate_reproducibility_graph(source: bytes | bytearray, max_bytes: int, max_findings: int | None=None) -> dict[str, object]
~~~

**呼び出し方 / Call** `validate_reproducibility_graph(source, max_bytes, max_findings)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L580) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1683)

## verify_draft_evidence

![verify_draft_evidence · function](../figures/python/api-verify_draft_evidence.svg)

Verify bounded external JSON against the exact draft package it claims.

**用途**　draft evidence — 参照・識別情報・条件の一致を確認する。

~~~python
verify_draft_evidence(source: bytes | bytearray, limits: OstfpLimits, evidence: bytes | bytearray, max_evidence_bytes: int) -> DraftEvidenceVerification
~~~

**呼び出し方 / Call** `verify_draft_evidence(source, limits, evidence, max_evidence_bytes)`

**戻り値 / Returns** `DraftEvidenceVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_evidence.py#L51) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1020)

## verify_implementation_observation_bindings

![verify_implementation_observation_bindings · function](../figures/python/api-verify_implementation_observation_bindings.svg)

Verify artifact bindings of an observation reported as met or unmet.

**用途**　implementation observation bindings — 参照・識別情報・条件の一致を確認する。

~~~python
verify_implementation_observation_bindings(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_implementation_observation_bindings(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L312) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1808)

## verify_packaged_pcm_audit

![verify_packaged_pcm_audit · function](../figures/python/api-verify_packaged_pcm_audit.svg)

Verify archive pins, provenance, and selected evidence bytes without rerunning the comparison.

**用途**　packaged pcm audit — 参照・識別情報・条件の一致を確認する。

~~~python
verify_packaged_pcm_audit(audit: object, source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int, *, external_resources: dict[str, bytes | bytearray] | None=None, include_dependencies: bool | None=None, include_process_resources: bool | None=None, include_observation_environment_resources: bool | None=None) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_packaged_pcm_audit(audit, source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, max_resource_bytes, max_total_resource_bytes, external_resources=external_resources, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1109) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2178)

## verify_packaged_pcm_audit_origins

![verify_packaged_pcm_audit_origins · function](../figures/python/api-verify_packaged_pcm_audit_origins.svg)

Recheck the saved package/external classification of the listed resources.

**用途**　packaged pcm audit origins — 参照・識別情報・条件の一致を確認する。

~~~python
verify_packaged_pcm_audit_origins(audit: object, project: OstfpInspection, member_path: str, max_report_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_packaged_pcm_audit_origins(audit, project, member_path, max_report_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1076) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2172)

## verify_pcm_audit_record

![verify_pcm_audit_record · function](../figures/python/api-verify_pcm_audit_record.svg)

Recheck the report and the resources explicitly listed in a version 1 local audit.

**用途**　pcm audit record — 参照・識別情報・条件の一致を確認する。

~~~python
verify_pcm_audit_record(audit: object, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_pcm_audit_record(audit, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1050) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2098)

## verify_pcm_audit_scope

![verify_pcm_audit_scope · function](../figures/python/api-verify_pcm_audit_scope.svg)

Recheck all evidence required by the caller's selected observation scope.

**用途**　pcm audit scope — 参照・識別情報・条件の一致を確認する。

~~~python
verify_pcm_audit_scope(audit: object, source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool | None=None, include_process_resources: bool | None=None, include_observation_environment_resources: bool | None=None) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_pcm_audit_scope(audit, source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1132) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#implementation-profile-10-declarations) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2103)
