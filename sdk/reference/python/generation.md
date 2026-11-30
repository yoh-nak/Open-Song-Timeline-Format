# Python · Track generation inputs, candidates and adoption

生成の入力・候補・採用を追う。

[言語別索引 / Index](README.md)

## adopt_draft_dsp_fallback_replacement

![adopt_draft_dsp_fallback_replacement · function](../figures/python/api-adopt_draft_dsp_fallback_replacement.svg)

Atomically adopt a verified Portable DSP fallback replacement and record its receipt.

**用途**　draft dsp fallback replacement — 検査した候補を採用する。

~~~python
adopt_draft_dsp_fallback_replacement(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `adopt_draft_dsp_fallback_replacement(storage, namespace, max_bytes, adoption_id, source, expected, candidate, limits, alternative_id)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_adoption.py#L101) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adopt_draft_generation_candidate

![adopt_draft_generation_candidate · function](../figures/python/api-adopt_draft_generation_candidate.svg)

**用途**　draft generation candidate — 検査した候補を採用する。

~~~python
adopt_draft_generation_candidate(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `adopt_draft_generation_candidate(storage, namespace, max_bytes, adoption_id, base, output, limits, request, outcome, max_document_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_adoption.py#L66) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft_adoption_replay.py#L25)

## adopt_draft_render_replacement_candidate

![adopt_draft_render_replacement_candidate · function](../figures/python/api-adopt_draft_render_replacement_candidate.svg)

Explicit adoption for a package with a verified single-Render replacement.

**用途**　draft render replacement candidate — 検査した候補を採用する。

~~~python
adopt_draft_render_replacement_candidate(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int, previous_render_id: str, replacement_render_id: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `adopt_draft_render_replacement_candidate(storage, namespace, max_bytes, adoption_id, base, output, limits, request, outcome, max_document_bytes, previous_render_id, replacement_render_id)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_adoption.py#L81) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1319)

## attach_baseline_generation_context

![attach_baseline_generation_context · function](../figures/python/api-attach_baseline_generation_context.svg)

Bind a newly authored context and an independent snapshot ZIP to a 5.4 parent.

~~~python
attach_baseline_generation_context(parent_source: bytes | bytearray, parent_limits: OstfpLimits, snapshot_source: bytes | bytearray, snapshot_limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int, document_path: str, snapshot_path: str, asset_id: str) -> BaselineGenerationContextAttachment
~~~

**呼び出し方 / Call** `attach_baseline_generation_context(parent_source, parent_limits, snapshot_source, snapshot_limits, identifier=identifier, context_id=context_id, snapshot_uri=snapshot_uri, max_document_bytes=max_document_bytes, document_path=document_path, snapshot_path=snapshot_path, asset_id=asset_id)`

**戻り値 / Returns** `BaselineGenerationContextAttachment`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L428) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## author_baseline_generation_context

![author_baseline_generation_context · function](../figures/python/api-author_baseline_generation_context.svg)

Author a fresh standalone Generative Music context for a closed 5.4 musical snapshot.

~~~python
author_baseline_generation_context(source: bytes | bytearray, limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int) -> BaselineGenerationContext
~~~

**呼び出し方 / Call** `author_baseline_generation_context(source, limits, identifier=identifier, context_id=context_id, snapshot_uri=snapshot_uri, max_document_bytes=max_document_bytes)`

**戻り値 / Returns** `BaselineGenerationContext`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L392) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## author_draft_generation_candidate

![author_draft_generation_candidate · function](../figures/python/api-author_draft_generation_candidate.svg)

Package a proposed Score and verify its Note scope before returning the candidate.

~~~python
author_draft_generation_candidate(base: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, proposed_score: bytes | bytearray, *, context_id: str, outcome_id: str, max_document_bytes: int, evidence_ids: dict[str, str] | None=None, archive_expression_reports: tuple[str, ...]=()) -> DraftGenerationCandidate
~~~

**呼び出し方 / Call** `author_draft_generation_candidate(base, limits, request, proposed_score, context_id=context_id, outcome_id=outcome_id, max_document_bytes=max_document_bytes, evidence_ids=evidence_ids, archive_expression_reports=archive_expression_reports)`

**戻り値 / Returns** `DraftGenerationCandidate`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L600) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1189)

## author_draft_generation_outcome

![author_draft_generation_outcome · function](../figures/python/api-author_draft_generation_outcome.svg)

Bind a verified request to a distinct output project and context.

~~~python
author_draft_generation_outcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, max_document_bytes: int, identifier: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `author_draft_generation_outcome(base, output, limits, request, max_document_bytes, identifier)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L132) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1419)

## author_draft_generation_request

![author_draft_generation_request · function](../figures/python/api-author_draft_generation_request.svg)

Bind a single Track and Score Tick interval to exact context bytes.

~~~python
author_draft_generation_request(source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, max_document_bytes: int, *, identifier: str, track_id: str, start_tick: int, duration_ticks: int, instruction: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `author_draft_generation_request(source, limits, context, max_document_bytes, identifier=identifier, track_id=track_id, start_tick=start_tick, duration_ticks=duration_ticks, instruction=instruction)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L17) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1241)

## BaselineActiveGenerationContextDiagnostic

![BaselineActiveGenerationContextDiagnostic · class](../figures/python/api-BaselineActiveGenerationContextDiagnostic.svg)

~~~python
BaselineActiveGenerationContextDiagnostic
~~~

**公開メンバー / Members**

- `code: str`
- `message: str`
- `document_path: str`
- `pointer: str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L476)

## BaselineActiveGenerationContextValidation

![BaselineActiveGenerationContextValidation · class](../figures/python/api-BaselineActiveGenerationContextValidation.svg)

~~~python
BaselineActiveGenerationContextValidation
~~~

**公開メンバー / Members**

- `status: str`
- `diagnostics: tuple[BaselineActiveGenerationContextDiagnostic, ...]`
- `document_path: str | None`
- `context_id: str | None`
- `snapshot_identity: ArtifactIdentity | None`
- `scope: str`

**この型を使う操作 / Used by** [inspect_edition_generation_context](generation.md#inspect_edition_generation_context) · [validate_baseline_active_generation_context](generation.md#validate_baseline_active_generation_context)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L484)

## BaselineGenerationContext

![BaselineGenerationContext · class](../figures/python/api-BaselineGenerationContext.svg)

~~~python
BaselineGenerationContext
~~~

**公開メンバー / Members**

- `output: ByteSequence`
- `output_identity: ArtifactIdentity`
- `snapshot: ByteSequence`
- `snapshot_identity: ArtifactIdentity`
- `score_identity: ArtifactIdentity`

**この型を使う操作 / Used by** [author_baseline_generation_context](generation.md#author_baseline_generation_context)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L384)

## BaselineGenerationContextAttachment

![BaselineGenerationContextAttachment · class](../figures/python/api-BaselineGenerationContextAttachment.svg)

~~~python
BaselineGenerationContextAttachment
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `output: ByteSequence`
- `output_identity: ArtifactIdentity`
- `snapshot_identity: ArtifactIdentity`
- `inspection: OstfpInspection`

**この型を使う操作 / Used by** [attach_baseline_generation_context](generation.md#attach_baseline_generation_context)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L420)

## CandidateGenerationInput

![CandidateGenerationInput · class](../figures/python/api-CandidateGenerationInput.svg)

~~~python
CandidateGenerationInput
~~~

**公開メンバー / Members**

- `project: OstfpInspection`
- `context_id: str`
- `context_path: str`
- `context: ByteSequence`
- `archive_identity: ArtifactIdentity`
- `context_identity: ArtifactIdentity`
- `scope: str`

**この型を使う操作 / Used by** [inspect_candidate_generation_input](generation.md#inspect_candidate_generation_input)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L32)

## CandidateRenderDependency

![CandidateRenderDependency · class](../figures/python/api-CandidateRenderDependency.svg)

~~~python
CandidateRenderDependency
~~~

**公開メンバー / Members**

- `render_id: str`
- `document_path: str`
- `pointer: str`
- `previous_score_sha256: str`
- `candidate_score_sha256: str`
- `output_asset_id: str`
- `output_identity: ArtifactIdentity`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L363)

## commit_generation_provider_candidate

![commit_generation_provider_candidate · function](../figures/python/api-commit_generation_provider_candidate.svg)

Commit a verified candidate and its next running Job State as one revision.

~~~python
commit_generation_provider_candidate(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, job_id: str, publication: bytes | bytearray, result_project: bytes | bytearray, state_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderCandidateResult
~~~

**呼び出し方 / Call** `commit_generation_provider_candidate(storage, storage_key, expected_revision, service_namespace, requester, job_id, publication, result_project, state_message_id, max_bytes, max_message_bytes, limits)`

**戻り値 / Returns** `GenerationProviderCandidateResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2598) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## commit_generation_provider_job_state

![commit_generation_provider_job_state · function](../figures/python/api-commit_generation_provider_job_state.svg)

Commit a trusted worker update. Publication and cancellation use their dedicated operations.

~~~python
commit_generation_provider_job_state(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, job_id: str, message: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderJobStateResult
~~~

**呼び出し方 / Call** `commit_generation_provider_job_state(storage, storage_key, expected_revision, service_namespace, requester, job_id, message, max_bytes, max_message_bytes, limits)`

**戻り値 / Returns** `GenerationProviderJobStateResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2754) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L182)

## commit_generation_provider_submit

![commit_generation_provider_submit · function](../figures/python/api-commit_generation_provider_submit.svg)

Commit an approved Submit before exposing its acceptance or replay response.

~~~python
commit_generation_provider_submit(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None, service_namespace: str, requester: str, submit: GenerationSubmitBinding, request_path: str, proposed_job_id: str, response_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderSubmitResult
~~~

**呼び出し方 / Call** `commit_generation_provider_submit(storage, storage_key, expected_revision, service_namespace, requester, submit, request_path, proposed_job_id, response_message_id, max_bytes, max_message_bytes, limits)`

**戻り値 / Returns** `GenerationProviderSubmitResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2536) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L176)

## compare_candidate_frame_duration_limit

![compare_candidate_frame_duration_limit · function](../figures/python/api-compare_candidate_frame_duration_limit.svg)

Compare Source Frames of bound PCM audio with a literal decimal Offer limit.

**用途**　candidate frame duration limit — 入力間の対応や差を調べる。

~~~python
compare_candidate_frame_duration_limit(archive: bytes | bytearray, limits: OstfpLimits, offer: bytes | bytearray, max_document_bytes: int, *, asset_id: str, start_frame: int, frame_count: int) -> str
~~~

**呼び出し方 / Call** `compare_candidate_frame_duration_limit(archive, limits, offer, max_document_bytes, asset_id=asset_id, start_frame=start_frame, frame_count=frame_count)`

**戻り値 / Returns** `str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1813) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L390)

## compare_candidate_source_duration_limit

![compare_candidate_source_duration_limit · function](../figures/python/api-compare_candidate_source_duration_limit.svg)

Compare a candidate Score's Source Tick range to the literal decimal Offer limit.

**用途**　candidate source duration limit — 入力間の対応や差を調べる。

~~~python
compare_candidate_source_duration_limit(score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, start_tick: int, duration_ticks: int) -> str
~~~

**呼び出し方 / Call** `compare_candidate_source_duration_limit(score, offer, max_document_bytes, start_tick=start_tick, duration_ticks=duration_ticks)`

**戻り値 / Returns** `str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1793) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L344)

## compare_draft_visit_duration_limit

![compare_draft_visit_duration_limit · function](../figures/python/api-compare_draft_visit_duration_limit.svg)

Compare a draft finite Visit range to an Offer's literal decimal duration limit.

**用途**　draft visit duration limit — 入力間の対応や差を調べる。

~~~python
compare_draft_visit_duration_limit(score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, performance_plan_id: str, visit_id: str, start_tick: int, duration_ticks: int) -> str
~~~

**呼び出し方 / Call** `compare_draft_visit_duration_limit(score, offer, max_document_bytes, performance_plan_id=performance_plan_id, visit_id=visit_id, start_tick=start_tick, duration_ticks=duration_ticks)`

**戻り値 / Returns** `str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1831) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L347)

## correlate_generation_candidate

![correlate_generation_candidate · function](../figures/python/api-correlate_generation_candidate.svg)

Corroborate delivery against a retained job without inventing a missing snapshot.

~~~python
correlate_generation_candidate(candidate: GenerationCandidateBinding, job: GenerationJobSnapshot, prior: GenerationCandidateBinding | None=None) -> GenerationCandidateCorrelation
~~~

**呼び出し方 / Call** `correlate_generation_candidate(candidate, job, prior)`

**戻り値 / Returns** `GenerationCandidateCorrelation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2239) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L51)

## correlate_generation_offer

![correlate_generation_offer · function](../figures/python/api-correlate_generation_offer.svg)

Corroborate the exact selected capability and one offer against discovery evidence.

~~~python
correlate_generation_offer(discovery: GenerationCapabilities, submit: GenerationSubmitBinding) -> GenerationOfferCorrelation
~~~

**呼び出し方 / Call** `correlate_generation_offer(discovery, submit)`

**戻り値 / Returns** `GenerationOfferCorrelation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1710) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L42)

## DraftAdoptionCheckpoint

![DraftAdoptionCheckpoint · class](../figures/python/api-DraftAdoptionCheckpoint.svg)

~~~python
DraftAdoptionCheckpoint
~~~

**公開メンバー / Members**

- `revision: str`
- `project: ByteSequence`
- `receipts: tuple[dict[str, object], ...]`

**この型を使う操作 / Used by** [read_draft_adoption](generation.md#read_draft_adoption)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_adoption.py#L26)

## DraftCandidateRenderDependencies

![DraftCandidateRenderDependencies · class](../figures/python/api-DraftCandidateRenderDependencies.svg)

~~~python
DraftCandidateRenderDependencies
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `original_identity: ArtifactIdentity`
- `original_score_identity: ArtifactIdentity`
- `candidate_score_identity: ArtifactIdentity`
- `dependencies: tuple[CandidateRenderDependency, ...]`
- `scope: str`

**この型を使う操作 / Used by** [inspect_draft_candidate_render_dependencies](generation.md#inspect_draft_candidate_render_dependencies)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L374)

## DraftCandidateRenderReplacementVerification

![DraftCandidateRenderReplacementVerification · class](../figures/python/api-DraftCandidateRenderReplacementVerification.svg)

~~~python
DraftCandidateRenderReplacementVerification
~~~

**公開メンバー / Members**

- `previous_render_id: str`
- `replacement_render_id: str`
- `document_path: str`
- `score_identity: ArtifactIdentity`
- `previous_asset_id: str`
- `previous_identity: ArtifactIdentity`
- `asset_id: str`
- `output_identity: ArtifactIdentity`
- `source_identity: ArtifactIdentity`
- `candidate_identity: ArtifactIdentity`
- `scope: str`

**この型を使う操作 / Used by** [verify_draft_candidate_render_replacement](generation.md#verify_draft_candidate_render_replacement)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L417)

## DraftCandidateReportReissueError

![DraftCandidateReportReissueError · class](../figures/python/api-DraftCandidateReportReissueError.svg)

~~~python
DraftCandidateReportReissueError
~~~

**公開メンバー / Members**

- `__init__(self, document_path: str, fields: tuple[str, ...]) -> None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L576) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出)

## DraftGenerationArtifacts

![DraftGenerationArtifacts · class](../figures/python/api-DraftGenerationArtifacts.svg)

~~~python
DraftGenerationArtifacts
~~~

**公開メンバー / Members**

- `project: bytes | bytearray`
- `context: bytes | bytearray`

**この型を使う操作 / Used by** [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) · [author_draft_generation_candidate](generation.md#author_draft_generation_candidate) · [author_draft_generation_outcome](generation.md#author_draft_generation_outcome) · [verify_draft_generation_note_scope](generation.md#verify_draft_generation_note_scope)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L127)

## DraftGenerationCandidate

![DraftGenerationCandidate · class](../figures/python/api-DraftGenerationCandidate.svg)

~~~python
DraftGenerationCandidate
~~~

**公開メンバー / Members**

- `candidate: ByteSequence`
- `context: ByteSequence`
- `outcome: ByteSequence`
- `verification: dict[str, object]`

**この型を使う操作 / Used by** [author_draft_generation_candidate](generation.md#author_draft_generation_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L355)

## DraftGenerationOutcomeVerification

![DraftGenerationOutcomeVerification · class](../figures/python/api-DraftGenerationOutcomeVerification.svg)

~~~python
DraftGenerationOutcomeVerification
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `binding: dict[str, object]`
- `verified_request: DraftGenerationRequestVerification`
- `output_project: OstfpInspection`

**この型を使う操作 / Used by** [verify_draft_generation_outcome](generation.md#verify_draft_generation_outcome)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L161)

## DraftGenerationRequestVerification

![DraftGenerationRequestVerification · class](../figures/python/api-DraftGenerationRequestVerification.svg)

~~~python
DraftGenerationRequestVerification
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `binding: dict[str, object]`
- `project: OstfpInspection`

**この型を使う操作 / Used by** [verify_draft_generation_request](generation.md#verify_draft_generation_request)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L98)

## GenerationCancellationReply

![GenerationCancellationReply · class](../figures/python/api-GenerationCancellationReply.svg)

~~~python
GenerationCancellationReply
~~~

**公開メンバー / Members**

- `original_request: ByteSequence`
- `disposition: str`
- `status: str`
- `current: GenerationJobSnapshot`
- `received: GenerationJobSnapshot`

**この型を使う操作 / Used by** [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2153)

## GenerationCandidateBinding

![GenerationCandidateBinding · class](../figures/python/api-GenerationCandidateBinding.svg)

~~~python
GenerationCandidateBinding
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `artifact: GenerationProjectArtifactInspection`
- `published_at_sequence: int`
- `candidate_id: str`
- `job_id: str`
- `request_id: str`
- `request_sha256: str`
- `base_context_bytes: ByteSequence`
- `output_context_bytes: ByteSequence`
- `base_context: OstfpInspection`
- `output_context: OstfpInspection`
- `active_context_status: str`
- `base_context_status: str`
- `output_selections: tuple[GenerationOutputSelection, ...]`
- `missing_required_output_ids: tuple[object, ...]`
- `resource_bindings: tuple[GenerationResourceBinding, ...]`

**この型を使う操作 / Used by** [correlate_generation_candidate](generation.md#correlate_generation_candidate) · [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding) · [inspect_generation_client_job](generation.md#inspect_generation_client_job) · [inspect_generation_job_history](generation.md#inspect_generation_job_history) · [validate_generation_candidate](generation.md#validate_generation_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L336)

## GenerationCandidateCorrelation

![GenerationCandidateCorrelation · class](../figures/python/api-GenerationCandidateCorrelation.svg)

~~~python
GenerationCandidateCorrelation
~~~

**公開メンバー / Members**

- `status: str`
- `candidate: GenerationCandidateBinding`
- `job: GenerationJobSnapshot`

**この型を使う操作 / Used by** [correlate_generation_candidate](generation.md#correlate_generation_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2233)

## GenerationCandidateDiagnostic

![GenerationCandidateDiagnostic · class](../figures/python/api-GenerationCandidateDiagnostic.svg)

~~~python
GenerationCandidateDiagnostic
~~~

**公開メンバー / Members**

- `code: str`
- `severity: str`
- `status: str`
- `output_id: object`
- `requirement_id: object`
- `pointer: str | None`
- `evidence_index: int | None`

**この型を使う操作 / Used by** [validate_generation_candidate](generation.md#validate_generation_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1362)

## GenerationCapabilities

![GenerationCapabilities · class](../figures/python/api-GenerationCapabilities.svg)

~~~python
GenerationCapabilities
~~~

**公開メンバー / Members**

- `original_request: ByteSequence`
- `original_reply: ByteSequence`
- `coverage: str`
- `capability_ids: tuple[str, ...]`

**この型を使う操作 / Used by** [correlate_generation_offer](generation.md#correlate_generation_offer) · [inspect_generation_capabilities](generation.md#inspect_generation_capabilities)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1618)

## GenerationClientJob

![GenerationClientJob · class](../figures/python/api-GenerationClientJob.svg)

~~~python
GenerationClientJob
~~~

**公開メンバー / Members**

- `history: GenerationJobHistory`
- `diagnostics: tuple[GenerationDiagnosticNotice, ...]`

**この型を使う操作 / Used by** [inspect_generation_client_job](generation.md#inspect_generation_client_job)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2385)

## GenerationDiagnosticNotice

![GenerationDiagnosticNotice · class](../figures/python/api-GenerationDiagnosticNotice.svg)

~~~python
GenerationDiagnosticNotice
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `message_id: str`
- `in_reply_to: str | None`
- `job_id: str | None`
- `request_sha256: str | None`
- `diagnostics: tuple[GenerationWireDiagnostic, ...]`

**この型を使う操作 / Used by** [inspect_generation_diagnostic](generation.md#inspect_generation_diagnostic)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2333)

## GenerationJobHistory

![GenerationJobHistory · class](../figures/python/api-GenerationJobHistory.svg)

~~~python
GenerationJobHistory
~~~

**公開メンバー / Members**

- `current: GenerationJobSnapshot`
- `snapshots: tuple[GenerationJobSnapshot, ...]`
- `candidates: tuple[GenerationCandidateCorrelation, ...]`
- `missing_publication_ids: tuple[str, ...]`

**この型を使う操作 / Used by** [inspect_generation_job_history](generation.md#inspect_generation_job_history)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2266)

## GenerationJobProgress

![GenerationJobProgress · class](../figures/python/api-GenerationJobProgress.svg)

~~~python
GenerationJobProgress
~~~

**公開メンバー / Members**

- `phase_id: str`
- `completed_units: int`
- `total_units: int`
- `unit: str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1415)

## GenerationJobSnapshot

![GenerationJobSnapshot · class](../figures/python/api-GenerationJobSnapshot.svg)

~~~python
GenerationJobSnapshot
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `job_id: str`
- `request_id: str`
- `request_sha256: str`
- `sequence: int`
- `state: str`
- `cancellation_requested: bool`
- `candidate_ids: tuple[str, ...]`
- `progress: GenerationJobProgress | None`

**この型を使う操作 / Used by** [correlate_generation_candidate](generation.md#correlate_generation_candidate) · [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) · [inspect_generation_client_job](generation.md#inspect_generation_client_job) · [inspect_generation_job_history](generation.md#inspect_generation_job_history) · [inspect_generation_job_state](generation.md#inspect_generation_job_state)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1423)

## GenerationJobUpdate

![GenerationJobUpdate · class](../figures/python/api-GenerationJobUpdate.svg)

~~~python
GenerationJobUpdate
~~~

**公開メンバー / Members**

- `status: str`
- `current: GenerationJobSnapshot`
- `received: GenerationJobSnapshot`

**この型を使う操作 / Used by** [inspect_generation_job_state](generation.md#inspect_generation_job_state)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1443)

## GenerationOfferCorrelation

![GenerationOfferCorrelation · class](../figures/python/api-GenerationOfferCorrelation.svg)

~~~python
GenerationOfferCorrelation
~~~

**公開メンバー / Members**

- `capability_id: object`
- `offer_id: object`
- `status: str`
- `findings: tuple[GenerationOfferFinding, ...]`
- `resource_ids: tuple[str, ...]`

**この型を使う操作 / Used by** [correlate_generation_offer](generation.md#correlate_generation_offer)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1633)

## GenerationProjectArtifactInspection

![GenerationProjectArtifactInspection · class](../figures/python/api-GenerationProjectArtifactInspection.svg)

~~~python
GenerationProjectArtifactInspection
~~~

**公開メンバー / Members**

- `archive_identity: ArtifactIdentity`
- `project: OstfpInspection`

**この型を使う操作 / Used by** [inspect_generation_project_artifact](generation.md#inspect_generation_project_artifact) · [verify_generation_request_member](generation.md#verify_generation_request_member)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L39)

## GenerationProviderCandidateResult

![GenerationProviderCandidateResult · class](../figures/python/api-GenerationProviderCandidateResult.svg)

~~~python
GenerationProviderCandidateResult
~~~

**公開メンバー / Members**

- `state: str`
- `revision: str | None`
- `reconciled: bool`
- `publication: ByteSequence | None`
- `job_state: ByteSequence | None`

**この型を使う操作 / Used by** [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2590)

## GenerationProviderCheckpoint

![GenerationProviderCheckpoint · class](../figures/python/api-GenerationProviderCheckpoint.svg)

~~~python
GenerationProviderCheckpoint
~~~

**公開メンバー / Members**

- `ledger: GenerationSubmissionLedger`
- `jobs: tuple[GenerationProviderJob, ...]`

**この型を使う操作 / Used by** [restore_generation_provider_checkpoint](generation.md#restore_generation_provider_checkpoint)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2413)

## GenerationProviderJob

![GenerationProviderJob · class](../figures/python/api-GenerationProviderJob.svg)

~~~python
GenerationProviderJob
~~~

**公開メンバー / Members**

- `requester: str`
- `request_path: str`
- `submit: GenerationSubmitBinding`
- `history: GenerationJobHistory`

**この型を使う操作 / Used by** [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2405)

## GenerationProviderJobStateResult

![GenerationProviderJobStateResult · class](../figures/python/api-GenerationProviderJobStateResult.svg)

~~~python
GenerationProviderJobStateResult
~~~

**公開メンバー / Members**

- `state: str`
- `revision: str | None`
- `reconciled: bool`
- `job_state: ByteSequence | None`

**この型を使う操作 / Used by** [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2747)

## GenerationProviderSubmitResult

![GenerationProviderSubmitResult · class](../figures/python/api-GenerationProviderSubmitResult.svg)

~~~python
GenerationProviderSubmitResult
~~~

**公開メンバー / Members**

- `state: str`
- `revision: str | None`
- `reconciled: bool`
- `response: ByteSequence | None`

**この型を使う操作 / Used by** [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) · [respond_generation_provider_job](generation.md#respond_generation_provider_job)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2529)

## GenerationStatusReply

![GenerationStatusReply · class](../figures/python/api-GenerationStatusReply.svg)

~~~python
GenerationStatusReply
~~~

**公開メンバー / Members**

- `original_request: ByteSequence`
- `reply_binding: str`
- `status: str`
- `current: GenerationJobSnapshot`
- `received: GenerationJobSnapshot`

**この型を使う操作 / Used by** [inspect_generation_status_reply](generation.md#inspect_generation_status_reply)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2195)

## GenerationSubmission

![GenerationSubmission · class](../figures/python/api-GenerationSubmission.svg)

~~~python
GenerationSubmission
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `disposition: str`
- `job: GenerationJobSnapshot | None`

**この型を使う操作 / Used by** [inspect_generation_submission](generation.md#inspect_generation_submission)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1436)

## GenerationSubmissionDecision

![GenerationSubmissionDecision · class](../figures/python/api-GenerationSubmissionDecision.svg)

~~~python
GenerationSubmissionDecision
~~~

**公開メンバー / Members**

- `disposition: str`
- `job_id: str | None`
- `code: str | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1460)

## GenerationSubmissionLedger

![GenerationSubmissionLedger · class](../figures/python/api-GenerationSubmissionLedger.svg)

Local ledger for authoritatively approved submissions in one service namespace.

~~~python
GenerationSubmissionLedger
~~~

**公開メンバー / Members**

- `__init__(self, service_namespace: str) -> None`
- `service_namespace: str (property)`
- `register(self, requester: str, submit: GenerationSubmitBinding, new_job_id: str) -> GenerationSubmissionDecision` — Register an approved Submit for an identity authenticated by the host.
- `expire(self, job_id: str) -> None`
- `mark_state_lost(self) -> None`
- `active_job_ids(self) -> tuple[str, ...]`
- `verify_advances_from(self, previous: 'GenerationSubmissionLedger') -> None`
- `verify_retained_job(self, requester: str, submit: GenerationSubmitBinding, job_id: str) -> None`
- `checkpoint(self, max_bytes: int) -> ByteSequence`
- `@classmethod restore(cls, service_namespace: str, source: bytes | bytearray, max_bytes: int) -> 'GenerationSubmissionLedger'`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![GenerationSubmissionLedger.register](../figures/python/api-GenerationSubmissionLedger.register.svg)
![GenerationSubmissionLedger.expire](../figures/python/api-GenerationSubmissionLedger.expire.svg)
![GenerationSubmissionLedger.mark_state_lost](../figures/python/api-GenerationSubmissionLedger.mark_state_lost.svg)
![GenerationSubmissionLedger.active_job_ids](../figures/python/api-GenerationSubmissionLedger.active_job_ids.svg)
![GenerationSubmissionLedger.verify_advances_from](../figures/python/api-GenerationSubmissionLedger.verify_advances_from.svg)
![GenerationSubmissionLedger.verify_retained_job](../figures/python/api-GenerationSubmissionLedger.verify_retained_job.svg)
![GenerationSubmissionLedger.checkpoint](../figures/python/api-GenerationSubmissionLedger.checkpoint.svg)
![GenerationSubmissionLedger.restore](../figures/python/api-GenerationSubmissionLedger.restore.svg)

</details>

**この型を使う操作 / Used by** [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1466) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## GenerationSubmitBinding

![GenerationSubmitBinding · class](../figures/python/api-GenerationSubmitBinding.svg)

~~~python
GenerationSubmitBinding
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `request_bytes: ByteSequence`
- `request_identity: ArtifactIdentity`
- `project: GenerationProjectArtifactInspection`
- `base_context: OstfpInspection`
- `active_context_status: str`
- `scope_anchors: tuple[GenerationScopeAnchor, ...]`
- `resource_bindings: tuple[GenerationResourceBinding, ...]`

**この型を使う操作 / Used by** [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) · [correlate_generation_offer](generation.md#correlate_generation_offer) · [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) · [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding) · [inspect_generation_client_job](generation.md#inspect_generation_client_job)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L95)

## initialize_draft_adoption

![initialize_draft_adoption · function](../figures/python/api-initialize_draft_adoption.svg)

~~~python
initialize_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, project: bytes | bytearray, limits: OstfpLimits, max_bytes: int)
~~~

**呼び出し方 / Call** `initialize_draft_adoption(storage, namespace, project, limits, max_bytes)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_adoption.py#L59) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1187)

## inspect_candidate_generation_input

![inspect_candidate_generation_input · function](../figures/python/api-inspect_candidate_generation_input.svg)

Inspect the active candidate Generation context and pin the exact package examined.

**用途**　candidate generation input — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_candidate_generation_input(source: bytes | bytearray, limits: OstfpLimits, context_id: str, expected_archive: ArtifactIdentity | None=None) -> CandidateGenerationInput
~~~

**呼び出し方 / Call** `inspect_candidate_generation_input(source, limits, context_id, expected_archive)`

**戻り値 / Returns** `CandidateGenerationInput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L42) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-an-active-generation-input)

## inspect_draft_candidate_render_dependencies

![inspect_draft_candidate_render_dependencies · function](../figures/python/api-inspect_draft_candidate_render_dependencies.svg)

Inspect saved Render dependencies of a proposed Score without packaging a candidate.

**用途**　draft candidate render dependencies — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_draft_candidate_render_dependencies(source: bytes | bytearray, limits: OstfpLimits, proposed_score: bytes | bytearray) -> DraftCandidateRenderDependencies
~~~

**呼び出し方 / Call** `inspect_draft_candidate_render_dependencies(source, limits, proposed_score)`

**戻り値 / Returns** `DraftCandidateRenderDependencies`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L397) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## inspect_edition_generation_context

![inspect_edition_generation_context · function](../figures/python/api-inspect_edition_generation_context.svg)

Check the exact history-free musical snapshot declared by a full edition Generation document.

**用途**　edition generation context — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_edition_generation_context(project: OstfpInspection, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation
~~~

**呼び出し方 / Call** `inspect_edition_generation_context(project, snapshot_limits)`

**戻り値 / Returns** `BaselineActiveGenerationContextValidation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L506) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspect_generation_cancellation_reply

![inspect_generation_cancellation_reply · function](../figures/python/api-inspect_generation_cancellation_reply.svg)

Correlate a cancellation acknowledgement without projecting a terminal outcome.

**用途**　generation cancellation reply — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_generation_cancellation_reply(cancel_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationCancellationReply
~~~

**呼び出し方 / Call** `inspect_generation_cancellation_reply(cancel_request, reply, max_message_bytes, submit, previous)`

**戻り値 / Returns** `GenerationCancellationReply`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2161) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L129)

## inspect_generation_candidate_binding

![inspect_generation_candidate_binding · function](../figures/python/api-inspect_generation_candidate_binding.svg)

Correlate a candidate notification and resolve its stored context resources.

**用途**　generation candidate binding — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_generation_candidate_binding(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, expected_job_id: str, project_source: bytes | bytearray, limits: OstfpLimits) -> GenerationCandidateBinding
~~~

**呼び出し方 / Call** `inspect_generation_candidate_binding(message, max_message_bytes, submit, expected_job_id, project_source, limits)`

**戻り値 / Returns** `GenerationCandidateBinding`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1306) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L46)

## inspect_generation_capabilities

![inspect_generation_capabilities · function](../figures/python/api-inspect_generation_capabilities.svg)

Read one explicit discovery exchange and retain its exact request and response.

**用途**　generation capabilities — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_generation_capabilities(request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int) -> GenerationCapabilities
~~~

**呼び出し方 / Call** `inspect_generation_capabilities(request, reply, max_message_bytes)`

**戻り値 / Returns** `GenerationCapabilities`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1675) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L41)

## inspect_generation_client_job

![inspect_generation_client_job · function](../figures/python/api-inspect_generation_client_job.svg)

Reconcile locally supplied job evidence without using diagnostics as state transitions.

**用途**　generation client job — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_generation_client_job(submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...], publications: tuple[GenerationCandidateBinding, ...], diagnostic_messages: tuple[bytes | bytearray, ...], max_diagnostic_bytes: int) -> GenerationClientJob
~~~

**呼び出し方 / Call** `inspect_generation_client_job(submit, snapshots, publications, diagnostic_messages, max_diagnostic_bytes)`

**戻り値 / Returns** `GenerationClientJob`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2390) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L54)

## inspect_generation_diagnostic

![inspect_generation_diagnostic · function](../figures/python/api-inspect_generation_diagnostic.svg)

Read a wire diagnostic and bind every identity the sender actually supplied.

**用途**　generation diagnostic — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_generation_diagnostic(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, expected_job_id: str | None=None, expected_reply_to: str | None=None) -> GenerationDiagnosticNotice
~~~

**呼び出し方 / Call** `inspect_generation_diagnostic(message, max_message_bytes, submit, expected_job_id, expected_reply_to)`

**戻り値 / Returns** `GenerationDiagnosticNotice`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2342) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_generation_job_history

![inspect_generation_job_history · function](../figures/python/api-inspect_generation_job_history.svg)

Validate available history without synthesizing missing sequences.

**用途**　generation job history — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_generation_job_history(submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...], publications: tuple[GenerationCandidateBinding, ...]=()) -> GenerationJobHistory
~~~

**呼び出し方 / Call** `inspect_generation_job_history(submit, snapshots, publications)`

**戻り値 / Returns** `GenerationJobHistory`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2273) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L140)

## inspect_generation_job_state

![inspect_generation_job_state · function](../figures/python/api-inspect_generation_job_state.svg)

Retain the highest bound Job State and distinguish stale delivery from replay.

**用途**　generation job state — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_generation_job_state(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationJobUpdate
~~~

**呼び出し方 / Call** `inspect_generation_job_state(message, max_message_bytes, submit, previous)`

**戻り値 / Returns** `GenerationJobUpdate`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2102) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L52)

## inspect_generation_project_artifact

![inspect_generation_project_artifact · function](../figures/python/api-inspect_generation_project_artifact.svg)

Inspect the ProjectArtifact descriptor from submit or candidate publication.

**用途**　generation project artifact — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_generation_project_artifact(descriptor: object, source: bytes | bytearray, limits: OstfpLimits) -> GenerationProjectArtifactInspection
~~~

**呼び出し方 / Call** `inspect_generation_project_artifact(descriptor, source, limits)`

**戻り値 / Returns** `GenerationProjectArtifactInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L44) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_generation_status_reply

![inspect_generation_status_reply · function](../figures/python/api-inspect_generation_status_reply.svg)

Correlate a polling reply to its actual request and the retained complete snapshot.

**用途**　generation status reply — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_generation_status_reply(status_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationStatusReply
~~~

**呼び出し方 / Call** `inspect_generation_status_reply(status_request, reply, max_message_bytes, submit, previous)`

**戻り値 / Returns** `GenerationStatusReply`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2203) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L116)

## inspect_generation_submission

![inspect_generation_submission · function](../figures/python/api-inspect_generation_submission.svg)

Correlate accepted, replayed or rejected Submission to the exact Submit.

**用途**　generation submission — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_generation_submission(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding) -> GenerationSubmission
~~~

**呼び出し方 / Call** `inspect_generation_submission(message, max_message_bytes, submit)`

**戻り値 / Returns** `GenerationSubmission`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2069) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L35)

## inspect_generation_submit_binding

![inspect_generation_submit_binding · function](../figures/python/api-inspect_generation_submit_binding.svg)

Check frozen Submit bytes and the independently obtained request project.

**用途**　generation submit binding — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_generation_submit_binding(message: bytes | bytearray, max_message_bytes: int, max_request_bytes: int, project_source: bytes | bytearray, limits: OstfpLimits, request_path: str) -> GenerationSubmitBinding
~~~

**呼び出し方 / Call** `inspect_generation_submit_binding(message, max_message_bytes, max_request_bytes, project_source, limits, request_path)`

**戻り値 / Returns** `GenerationSubmitBinding`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L106) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L29)

## MusicalSnapshotProjection

![MusicalSnapshotProjection · class](../figures/python/api-MusicalSnapshotProjection.svg)

~~~python
MusicalSnapshotProjection
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `snapshot: OstfpInspection`
- `omitted_member_paths: tuple[str, ...]`

**この型を使う操作 / Used by** [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L11)

## project_ostfp_musical_snapshot

![project_ostfp_musical_snapshot · function](../figures/python/api-project_ostfp_musical_snapshot.svg)

Keep the Score and supported active musical owners, including assets also used by history.

**用途**　ostfp musical snapshot — 目的に必要なデータを取り出す。

~~~python
project_ostfp_musical_snapshot(source: bytes | bytearray, limits: OstfpLimits) -> MusicalSnapshotProjection
~~~

**呼び出し方 / Call** `project_ostfp_musical_snapshot(source, limits)`

**戻り値 / Returns** `MusicalSnapshotProjection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L30) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3481)

## read_draft_adoption

![read_draft_adoption · function](../figures/python/api-read_draft_adoption.svg)

**用途**　draft adoption — 指定した入力から保存済みの情報を読み取る。

~~~python
read_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int) -> DraftAdoptionCheckpoint | None
~~~

**呼び出し方 / Call** `read_draft_adoption(storage, namespace, max_bytes)`

**戻り値 / Returns** `DraftAdoptionCheckpoint | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_adoption.py#L32) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft_adoption_replay.py#L28)

## respond_generation_provider_job

![respond_generation_provider_job · function](../figures/python/api-respond_generation_provider_job.svg)

Reply to a job control request using the authenticated host's requester scope.

~~~python
respond_generation_provider_job(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, message: bytes | bytearray, response_message_id: str, allow_cancel: bool, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderSubmitResult
~~~

**呼び出し方 / Call** `respond_generation_provider_job(storage, storage_key, expected_revision, service_namespace, requester, message, response_message_id, allow_cancel, max_bytes, max_message_bytes, limits)`

**戻り値 / Returns** `GenerationProviderSubmitResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2664) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## restore_generation_provider_checkpoint

![restore_generation_provider_checkpoint · function](../figures/python/api-restore_generation_provider_checkpoint.svg)

Restore and recheck original messages and archives in a joint provider checkpoint.

~~~python
restore_generation_provider_checkpoint(service_namespace: str, source: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderCheckpoint
~~~

**呼び出し方 / Call** `restore_generation_provider_checkpoint(service_namespace, source, max_bytes, max_message_bytes, limits)`

**戻り値 / Returns** `GenerationProviderCheckpoint`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2424) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## save_generation_provider_checkpoint

![save_generation_provider_checkpoint · function](../figures/python/api-save_generation_provider_checkpoint.svg)

Validate and atomically publish one complete provider checkpoint.

~~~python
save_generation_provider_checkpoint(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None, ledger: GenerationSubmissionLedger, jobs: tuple[GenerationProviderJob, ...], max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> EfficientCheckpointWrite
~~~

**呼び出し方 / Call** `save_generation_provider_checkpoint(storage, storage_key, expected_revision, ledger, jobs, max_bytes, max_message_bytes, limits)`

**戻り値 / Returns** `EfficientCheckpointWrite`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2472) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_baseline_active_generation_context

![validate_baseline_active_generation_context · function](../figures/python/api-validate_baseline_active_generation_context.svg)

Validate the selected active context without requiring an exchange request.

**用途**　baseline active generation context — 対象範囲を検査し、診断を得る。

~~~python
validate_baseline_active_generation_context(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation
~~~

**呼び出し方 / Call** `validate_baseline_active_generation_context(source, limits, snapshot_limits)`

**戻り値 / Returns** `BaselineActiveGenerationContextValidation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L493) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L890)

## validate_generation_candidate

![validate_generation_candidate · function](../figures/python/api-validate_generation_candidate.svg)

Report local diagnostics while retaining the candidate and its original evidence.

**用途**　generation candidate — 対象範囲を検査し、診断を得る。

~~~python
validate_generation_candidate(binding: GenerationCandidateBinding) -> tuple[GenerationCandidateDiagnostic, ...]
~~~

**呼び出し方 / Call** `validate_generation_candidate(binding)`

**戻り値 / Returns** `tuple[GenerationCandidateDiagnostic, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1372) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_generation_exchange.py#L50)

## verify_draft_candidate_render_replacement

![verify_draft_candidate_render_replacement · function](../figures/python/api-verify_draft_candidate_render_replacement.svg)

Check independently supplied replacement bindings without admitting a Note-only candidate.

**用途**　draft candidate render replacement — 参照・識別情報・条件の一致を確認する。

~~~python
verify_draft_candidate_render_replacement(source: bytes | bytearray, source_limits: OstfpLimits, candidate: bytes | bytearray, candidate_limits: OstfpLimits, proposed_score: bytes | bytearray, previous_render_id: str, replacement_render_id: str) -> DraftCandidateRenderReplacementVerification
~~~

**呼び出し方 / Call** `verify_draft_candidate_render_replacement(source, source_limits, candidate, candidate_limits, proposed_score, previous_render_id, replacement_render_id)`

**戻り値 / Returns** `DraftCandidateRenderReplacementVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L443) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## verify_draft_generation_note_scope

![verify_draft_generation_note_scope · function](../figures/python/api-verify_draft_generation_note_scope.svg)

Check Score-only Note differences after exact outcome verification.

**用途**　draft generation note scope — 参照・識別情報・条件の一致を確認する。

~~~python
verify_draft_generation_note_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_draft_generation_note_scope(base, output, limits, request, outcome, max_document_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L209) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_draft_generation_outcome

![verify_draft_generation_outcome · function](../figures/python/api-verify_draft_generation_outcome.svg)

Verify a received outcome without applying or adopting the candidate.

**用途**　draft generation outcome — 参照・識別情報・条件の一致を確認する。

~~~python
verify_draft_generation_outcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> DraftGenerationOutcomeVerification
~~~

**呼び出し方 / Call** `verify_draft_generation_outcome(base, output, limits, request, outcome, max_document_bytes)`

**戻り値 / Returns** `DraftGenerationOutcomeVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L168) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1451)

## verify_draft_generation_package_scope

![verify_draft_generation_package_scope · function](../figures/python/api-verify_draft_generation_package_scope.svg)

Verify a bounded package delta, including exact dependent digest updates.

**用途**　draft generation package scope — 参照・識別情報・条件の一致を確認する。

~~~python
verify_draft_generation_package_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_draft_generation_package_scope(base, output, limits, request, outcome, max_document_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L268) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1474)

## verify_draft_generation_request

![verify_draft_generation_request · function](../figures/python/api-verify_draft_generation_request.svg)

Verify an external generation request with the supplied context and ZIP.

**用途**　draft generation request — 参照・識別情報・条件の一致を確認する。

~~~python
verify_draft_generation_request(source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, request: bytes | bytearray, max_document_bytes: int) -> DraftGenerationRequestVerification
~~~

**呼び出し方 / Call** `verify_draft_generation_request(source, limits, context, request, max_document_bytes)`

**戻り値 / Returns** `DraftGenerationRequestVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L104) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1176)

## verify_draft_render_replacement_package_scope

![verify_draft_render_replacement_package_scope · function](../figures/python/api-verify_draft_render_replacement_package_scope.svg)

Verify a single replacement Render package delta and the exact bound generation outcome.

**用途**　draft render replacement package scope — 参照・識別情報・条件の一致を確認する。

~~~python
verify_draft_render_replacement_package_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int, previous_render_id: str, replacement_render_id: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_draft_render_replacement_package_scope(base, output, limits, request, outcome, max_document_bytes, previous_render_id, replacement_render_id)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_generation.py#L481) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## verify_generation_request_member

![verify_generation_request_member · function](../figures/python/api-verify_generation_request_member.svg)

Corroborate the exact Request bytes at a caller-selected package member path.

**用途**　generation request member — 参照・識別情報・条件の一致を確認する。

~~~python
verify_generation_request_member(artifact: GenerationProjectArtifactInspection, path: str, request_sha256: object, request_byte_length: object) -> ByteSequence
~~~

**呼び出し方 / Call** `verify_generation_request_member(artifact, path, request_sha256, request_byte_length)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L61) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)
