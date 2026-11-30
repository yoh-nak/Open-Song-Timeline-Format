# Python · Track generation inputs, candidates and adoption

[![English](../../../../../images/nav/lang-en.svg)](generation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/generation.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/generation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/generation.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/python/generation.md)



Track generation inputs, candidates and adoption

[Binding index](README.md)

## adopt_draft_dsp_fallback_replacement

[JA](../../../../ja/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement) · [ES](../../../../es/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement) · [ZH](../../../../zh/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement)

**When to use**　Adopt a generated candidate that uses a DSP fallback render.

**What you get**　Check the fallback asset and binding before proceeding with supported adoption.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Expression & DSP](../../../../../OVERVIEW.md#sound)

Atomically adopt a verified Portable DSP fallback replacement and record its receipt.

~~~python
adopt_draft_dsp_fallback_replacement(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str) -> dict[str, object]
~~~

**Call** `adopt_draft_dsp_fallback_replacement(storage, namespace, max_bytes, adoption_id, source, expected, candidate, limits, alternative_id)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L101) · [Operation contract](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adopt_draft_generation_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#adopt_draft_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#adopt_draft_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#adopt_draft_generation_candidate)

**When to use**　Adopt a reviewed generation candidate into a project.

**What you get**　Check adoption conditions and obtain the resulting state. Use validation for inspection alone.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
adopt_draft_generation_candidate(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**Call** `adopt_draft_generation_candidate(storage, namespace, max_bytes, adoption_id, base, output, limits, request, outcome, max_document_bytes)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L66) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft_adoption_replay.py#L25)

## adopt_draft_render_replacement_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate)

**When to use**　Replace an older render with a verified candidate.

**What you get**　Get the adoption state of the supported render exchange.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Explicit adoption for a package with a verified single-Render replacement.

~~~python
adopt_draft_render_replacement_candidate(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int, previous_render_id: str, replacement_render_id: str) -> dict[str, object]
~~~

**Call** `adopt_draft_render_replacement_candidate(storage, namespace, max_bytes, adoption_id, base, output, limits, request, outcome, max_document_bytes, previous_render_id, replacement_render_id)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L81) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1359)

## attach_baseline_generation_context

[JA](../../../../ja/sdk/reference/python/generation.md#attach_baseline_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#attach_baseline_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#attach_baseline_generation_context)

**When to use**　Deliver a generated 5.4 Context with the project.

**What you get**　Get a package that contains the specified Context and can be read by another app.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

Bind a newly authored context and an independent snapshot ZIP to a 5.4 parent.

~~~python
attach_baseline_generation_context(parent_source: bytes | bytearray, parent_limits: OstfpLimits, snapshot_source: bytes | bytearray, snapshot_limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int, document_path: str, snapshot_path: str, asset_id: str) -> BaselineGenerationContextAttachment
~~~

**Call** `attach_baseline_generation_context(parent_source, parent_limits, snapshot_source, snapshot_limits, identifier=identifier, context_id=context_id, snapshot_uri=snapshot_uri, max_document_bytes=max_document_bytes, document_path=document_path, snapshot_path=snapshot_path, asset_id=asset_id)`

**Returns** `BaselineGenerationContextAttachment`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L428) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_baseline_generation_context

[JA](../../../../ja/sdk/reference/python/generation.md#author_baseline_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#author_baseline_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_baseline_generation_context)

**When to use**　Specify the input song for a 5.4 generation service.

**What you get**　Create a Context bound to the specified song snapshot.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Author a fresh standalone Generative Music context for a closed 5.4 musical snapshot.

~~~python
author_baseline_generation_context(source: bytes | bytearray, limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int) -> BaselineGenerationContext
~~~

**Call** `author_baseline_generation_context(source, limits, identifier=identifier, context_id=context_id, snapshot_uri=snapshot_uri, max_document_bytes=max_document_bytes)`

**Returns** `BaselineGenerationContext`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L392) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_draft_generation_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#author_draft_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#author_draft_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_draft_generation_candidate)

**When to use**　Share an AI arrangement as a candidate for comparison or adoption.

**What you get**　Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Package a proposed Score and verify its Note scope before returning the candidate.

~~~python
author_draft_generation_candidate(base: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, proposed_score: bytes | bytearray, *, context_id: str, outcome_id: str, max_document_bytes: int, evidence_ids: dict[str, str] | None=None, archive_expression_reports: tuple[str, ...]=()) -> DraftGenerationCandidate
~~~

**Call** `author_draft_generation_candidate(base, limits, request, proposed_score, context_id=context_id, outcome_id=outcome_id, max_document_bytes=max_document_bytes, evidence_ids=evidence_ids, archive_expression_reports=archive_expression_reports)`

**Returns** `DraftGenerationCandidate`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L600) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1229)

## author_draft_generation_outcome

[JA](../../../../ja/sdk/reference/python/generation.md#author_draft_generation_outcome) · [ES](../../../../es/sdk/reference/python/generation.md#author_draft_generation_outcome) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_draft_generation_outcome)

**When to use**　Record which candidate a generation request returned.

**What you get**　Create an Outcome or validate it against the supplied request and candidate materials.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Bind a verified request to a distinct output project and context.

~~~python
author_draft_generation_outcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, max_document_bytes: int, identifier: str) -> dict[str, object]
~~~

**Call** `author_draft_generation_outcome(base, output, limits, request, max_document_bytes, identifier)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L132) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1459)

## author_draft_generation_request

[JA](../../../../ja/sdk/reference/python/generation.md#author_draft_generation_request) · [ES](../../../../es/sdk/reference/python/generation.md#author_draft_generation_request) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_draft_generation_request)

**When to use**　Request generation for a song and verify the source on receipt.

**What you get**　Create a Request or validate its correspondence with the supplied Context and ZIP.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Bind a single Track and Score Tick interval to exact context bytes.

~~~python
author_draft_generation_request(source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, max_document_bytes: int, *, identifier: str, track_id: str, start_tick: int, duration_ticks: int, instruction: str) -> dict[str, object]
~~~

**Call** `author_draft_generation_request(source, limits, context, max_document_bytes, identifier=identifier, track_id=track_id, start_tick=start_tick, duration_ticks=duration_ticks, instruction=instruction)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L17) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1281)

## BaselineActiveGenerationContextDiagnostic

[JA](../../../../ja/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic) · [ES](../../../../es/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic)

**When to use**　Check that a saved generation Context still matches the song.

**What you get**　Read the active Context check and the locations of any problems.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
BaselineActiveGenerationContextDiagnostic
~~~

**Public members**

- `code: str`
- `message: str`
- `document_path: str`
- `pointer: str`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L476)

## BaselineActiveGenerationContextValidation

[JA](../../../../ja/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation) · [ES](../../../../es/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation)

**When to use**　Check that a saved generation Context still matches the song.

**What you get**　Read the active Context check and the locations of any problems.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
BaselineActiveGenerationContextValidation
~~~

**Public members**

- `status: str`
- `diagnostics: tuple[BaselineActiveGenerationContextDiagnostic, ...]`
- `document_path: str | None`
- `context_id: str | None`
- `snapshot_identity: ArtifactIdentity | None`
- `scope: str`

**Used by** [inspect_edition_generation_context](generation.md#inspect_edition_generation_context) · [validate_baseline_active_generation_context](generation.md#validate_baseline_active_generation_context)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L484)

## BaselineGenerationContext

[JA](../../../../ja/sdk/reference/python/generation.md#baselinegenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#baselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselinegenerationcontext)

**When to use**　Specify the input song for a 5.4 generation service.

**What you get**　Create a Context bound to the specified song snapshot.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
BaselineGenerationContext
~~~

**Public members**

- `output: ByteSequence`
- `output_identity: ArtifactIdentity`
- `snapshot: ByteSequence`
- `snapshot_identity: ArtifactIdentity`
- `score_identity: ArtifactIdentity`

**Used by** [author_baseline_generation_context](generation.md#author_baseline_generation_context)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L384)

## BaselineGenerationContextAttachment

[JA](../../../../ja/sdk/reference/python/generation.md#baselinegenerationcontextattachment) · [ES](../../../../es/sdk/reference/python/generation.md#baselinegenerationcontextattachment) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselinegenerationcontextattachment)

**When to use**　Deliver a generated 5.4 Context with the project.

**What you get**　Get a package that contains the specified Context and can be read by another app.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
BaselineGenerationContextAttachment
~~~

**Public members**

- `original: ByteSequence`
- `output: ByteSequence`
- `output_identity: ArtifactIdentity`
- `snapshot_identity: ArtifactIdentity`
- `inspection: OstfpInspection`

**Used by** [attach_baseline_generation_context](generation.md#attach_baseline_generation_context)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L420)

## CandidateGenerationInput

[JA](../../../../ja/sdk/reference/python/generation.md#candidategenerationinput) · [ES](../../../../es/sdk/reference/python/generation.md#candidategenerationinput) · [ZH](../../../../zh/sdk/reference/python/generation.md#candidategenerationinput)

**When to use**　Check the input documents and song before submitting a generation job.

**What you get**　Inspect the versioned generation Context or input binding to identify the referenced song.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
CandidateGenerationInput
~~~

**Public members**

- `project: OstfpInspection`
- `context_id: str`
- `context_path: str`
- `context: ByteSequence`
- `archive_identity: ArtifactIdentity`
- `context_identity: ArtifactIdentity`
- `scope: str`

**Used by** [inspect_candidate_generation_input](generation.md#inspect_candidate_generation_input)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L32)

## CandidateRenderDependency

[JA](../../../../ja/sdk/reference/python/generation.md#candidaterenderdependency) · [ES](../../../../es/sdk/reference/python/generation.md#candidaterenderdependency) · [ZH](../../../../zh/sdk/reference/python/generation.md#candidaterenderdependency)

**When to use**　Check which assets and documents a candidate render depends on.

**What you get**　List the referenced dependencies to select inputs for verification.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

~~~python
CandidateRenderDependency
~~~

**Public members**

- `render_id: str`
- `document_path: str`
- `pointer: str`
- `previous_score_sha256: str`
- `candidate_score_sha256: str`
- `output_asset_id: str`
- `output_identity: ArtifactIdentity`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L363)

## commit_generation_provider_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#commit_generation_provider_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#commit_generation_provider_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#commit_generation_provider_candidate)

**When to use**　Record a candidate on the job before returning it from a service.

**What you get**　Obtain the commit result and hand over the candidate linked to its request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Commit a verified candidate and its next running Job State as one revision.

~~~python
commit_generation_provider_candidate(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, job_id: str, publication: bytes | bytearray, result_project: bytes | bytearray, state_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderCandidateResult
~~~

**Call** `commit_generation_provider_candidate(storage, storage_key, expected_revision, service_namespace, requester, job_id, publication, result_project, state_message_id, max_bytes, max_message_bytes, limits)`

**Returns** `GenerationProviderCandidateResult`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2598) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## commit_generation_provider_job_state

[JA](../../../../ja/sdk/reference/python/generation.md#commit_generation_provider_job_state) · [ES](../../../../es/sdk/reference/python/generation.md#commit_generation_provider_job_state) · [ZH](../../../../zh/sdk/reference/python/generation.md#commit_generation_provider_job_state)

**When to use**　Commit progress or termination on a generation service.

**What you get**　Get the committed state update for later queries.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Commit a trusted worker update. Publication and cancellation use their dedicated operations.

~~~python
commit_generation_provider_job_state(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, job_id: str, message: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderJobStateResult
~~~

**Call** `commit_generation_provider_job_state(storage, storage_key, expected_revision, service_namespace, requester, job_id, message, max_bytes, max_message_bytes, limits)`

**Returns** `GenerationProviderJobStateResult`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2754) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L182)

## commit_generation_provider_submit

[JA](../../../../ja/sdk/reference/python/generation.md#commit_generation_provider_submit) · [ES](../../../../es/sdk/reference/python/generation.md#commit_generation_provider_submit) · [ZH](../../../../zh/sdk/reference/python/generation.md#commit_generation_provider_submit)

**When to use**　Record a request accepted by a generation service.

**What you get**　Get the committed intake result for subsequent job queries.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Commit an approved Submit before exposing its acceptance or replay response.

~~~python
commit_generation_provider_submit(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None, service_namespace: str, requester: str, submit: GenerationSubmitBinding, request_path: str, proposed_job_id: str, response_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderSubmitResult
~~~

**Call** `commit_generation_provider_submit(storage, storage_key, expected_revision, service_namespace, requester, submit, request_path, proposed_job_id, response_message_id, max_bytes, max_message_bytes, limits)`

**Returns** `GenerationProviderSubmitResult`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2536) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L176)

## compare_candidate_frame_duration_limit

[JA](../../../../ja/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit) · [ES](../../../../es/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit) · [ZH](../../../../zh/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit)

**When to use**　Check whether a musical interval fits a generation request's duration limit.

**What you get**　Compare the limit with frames, a source-score range or a performance Visit on the supported clock.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Compare Source Frames of bound PCM audio with a literal decimal Offer limit.

~~~python
compare_candidate_frame_duration_limit(archive: bytes | bytearray, limits: OstfpLimits, offer: bytes | bytearray, max_document_bytes: int, *, asset_id: str, start_frame: int, frame_count: int) -> str
~~~

**Call** `compare_candidate_frame_duration_limit(archive, limits, offer, max_document_bytes, asset_id=asset_id, start_frame=start_frame, frame_count=frame_count)`

**Returns** `str`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1813) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L430)

## compare_candidate_source_duration_limit

[JA](../../../../ja/sdk/reference/python/generation.md#compare_candidate_source_duration_limit) · [ES](../../../../es/sdk/reference/python/generation.md#compare_candidate_source_duration_limit) · [ZH](../../../../zh/sdk/reference/python/generation.md#compare_candidate_source_duration_limit)

**When to use**　Check whether a musical interval fits a generation request's duration limit.

**What you get**　Compare the limit with frames, a source-score range or a performance Visit on the supported clock.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Compare a candidate Score's Source Tick range to the literal decimal Offer limit.

~~~python
compare_candidate_source_duration_limit(score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, start_tick: int, duration_ticks: int) -> str
~~~

**Call** `compare_candidate_source_duration_limit(score, offer, max_document_bytes, start_tick=start_tick, duration_ticks=duration_ticks)`

**Returns** `str`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1793) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L384)

## compare_draft_visit_duration_limit

[JA](../../../../ja/sdk/reference/python/generation.md#compare_draft_visit_duration_limit) · [ES](../../../../es/sdk/reference/python/generation.md#compare_draft_visit_duration_limit) · [ZH](../../../../zh/sdk/reference/python/generation.md#compare_draft_visit_duration_limit)

**When to use**　Check whether a musical interval fits a generation request's duration limit.

**What you get**　Compare the limit with frames, a source-score range or a performance Visit on the supported clock.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Compare a draft finite Visit range to an Offer's literal decimal duration limit.

~~~python
compare_draft_visit_duration_limit(score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, performance_plan_id: str, visit_id: str, start_tick: int, duration_ticks: int) -> str
~~~

**Call** `compare_draft_visit_duration_limit(score, offer, max_document_bytes, performance_plan_id=performance_plan_id, visit_id=visit_id, start_tick=start_tick, duration_ticks=duration_ticks)`

**Returns** `str`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1831) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L387)

## correlate_generation_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#correlate_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#correlate_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#correlate_generation_candidate)

**When to use**　Check that a candidate arrangement belongs to the expected job.

**What you get**　Compare the candidate identity with the original request and job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Corroborate delivery against a retained job without inventing a missing snapshot.

~~~python
correlate_generation_candidate(candidate: GenerationCandidateBinding, job: GenerationJobSnapshot, prior: GenerationCandidateBinding | None=None) -> GenerationCandidateCorrelation
~~~

**Call** `correlate_generation_candidate(candidate, job, prior)`

**Returns** `GenerationCandidateCorrelation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2239) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L51)

## correlate_generation_offer

[JA](../../../../ja/sdk/reference/python/generation.md#correlate_generation_offer) · [ES](../../../../es/sdk/reference/python/generation.md#correlate_generation_offer) · [ZH](../../../../zh/sdk/reference/python/generation.md#correlate_generation_offer)

**When to use**　Check a service's offer against a request.

**What you get**　Use the capability match to decide where to send the request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Corroborate the exact selected capability and one offer against discovery evidence.

~~~python
correlate_generation_offer(discovery: GenerationCapabilities, submit: GenerationSubmitBinding) -> GenerationOfferCorrelation
~~~

**Call** `correlate_generation_offer(discovery, submit)`

**Returns** `GenerationOfferCorrelation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1710) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L42)

## DraftAdoptionCheckpoint

[JA](../../../../ja/sdk/reference/python/generation.md#draftadoptioncheckpoint) · [ES](../../../../es/sdk/reference/python/generation.md#draftadoptioncheckpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftadoptioncheckpoint)

**When to use**　Track adoption of a generated candidate from its starting state.

**What you get**　Create an adoption checkpoint and read the saved adoption state later.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
DraftAdoptionCheckpoint
~~~

**Public members**

- `revision: str`
- `project: ByteSequence`
- `receipts: tuple[dict[str, object], ...]`

**Used by** [read_draft_adoption](generation.md#read_draft_adoption)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L26)

## DraftCandidateRenderDependencies

[JA](../../../../ja/sdk/reference/python/generation.md#draftcandidaterenderdependencies) · [ES](../../../../es/sdk/reference/python/generation.md#draftcandidaterenderdependencies) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftcandidaterenderdependencies)

**When to use**　Check which assets and documents a candidate render depends on.

**What you get**　List the referenced dependencies to select inputs for verification.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

~~~python
DraftCandidateRenderDependencies
~~~

**Public members**

- `original: ByteSequence`
- `original_identity: ArtifactIdentity`
- `original_score_identity: ArtifactIdentity`
- `candidate_score_identity: ArtifactIdentity`
- `dependencies: tuple[CandidateRenderDependency, ...]`
- `scope: str`

**Used by** [inspect_draft_candidate_render_dependencies](generation.md#inspect_draft_candidate_render_dependencies)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L374)

## DraftCandidateRenderReplacementVerification

[JA](../../../../ja/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification) · [ES](../../../../es/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification)

**When to use**　Review the impact of a proposed render replacement.

**What you get**　Compare supported dependencies and package differences, including the saved audio under inspection.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

~~~python
DraftCandidateRenderReplacementVerification
~~~

**Public members**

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

**Used by** [verify_draft_candidate_render_replacement](generation.md#verify_draft_candidate_render_replacement)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L417)

## DraftCandidateReportReissueError

[JA](../../../../ja/sdk/reference/python/generation.md#draftcandidatereportreissueerror) · [ES](../../../../es/sdk/reference/python/generation.md#draftcandidatereportreissueerror) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftcandidatereportreissueerror)

**When to use**　Find why a replacement candidate's report cannot be reissued.

**What you get**　Distinguish the errors that blocked reissue in the caller.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
DraftCandidateReportReissueError
~~~

**Public members**

- `__init__(self, document_path: str, fields: tuple[str, ...]) -> None`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L576) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## DraftGenerationArtifacts

[JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationartifacts) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationartifacts) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationartifacts)

**When to use**　Share an AI arrangement as a candidate for comparison or adoption.

**What you get**　Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
DraftGenerationArtifacts
~~~

**Public members**

- `project: bytes | bytearray`
- `context: bytes | bytearray`

**Used by** [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) · [author_draft_generation_candidate](generation.md#author_draft_generation_candidate) · [author_draft_generation_outcome](generation.md#author_draft_generation_outcome) · [verify_draft_generation_note_scope](generation.md#verify_draft_generation_note_scope)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L127)

## DraftGenerationCandidate

[JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationcandidate) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationcandidate)

**When to use**　Share an AI arrangement as a candidate for comparison or adoption.

**What you get**　Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
DraftGenerationCandidate
~~~

**Public members**

- `candidate: ByteSequence`
- `context: ByteSequence`
- `outcome: ByteSequence`
- `verification: dict[str, object]`

**Used by** [author_draft_generation_candidate](generation.md#author_draft_generation_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L355)

## DraftGenerationOutcomeVerification

[JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationoutcomeverification) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationoutcomeverification) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationoutcomeverification)

**When to use**　Record which candidate a generation request returned.

**What you get**　Create an Outcome or validate it against the supplied request and candidate materials.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
DraftGenerationOutcomeVerification
~~~

**Public members**

- `original: ByteSequence`
- `binding: dict[str, object]`
- `verified_request: DraftGenerationRequestVerification`
- `output_project: OstfpInspection`

**Used by** [verify_draft_generation_outcome](generation.md#verify_draft_generation_outcome)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L161)

## DraftGenerationRequestVerification

[JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationrequestverification) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationrequestverification) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationrequestverification)

**When to use**　Request generation for a song and verify the source on receipt.

**What you get**　Create a Request or validate its correspondence with the supplied Context and ZIP.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
DraftGenerationRequestVerification
~~~

**Public members**

- `original: ByteSequence`
- `binding: dict[str, object]`
- `project: OstfpInspection`

**Used by** [verify_draft_generation_request](generation.md#verify_draft_generation_request)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L98)

## GenerationCancellationReply

[JA](../../../../ja/sdk/reference/python/generation.md#generationcancellationreply) · [ES](../../../../es/sdk/reference/python/generation.md#generationcancellationreply) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcancellationreply)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationCancellationReply
~~~

**Public members**

- `original_request: ByteSequence`
- `disposition: str`
- `status: str`
- `current: GenerationJobSnapshot`
- `received: GenerationJobSnapshot`

**Used by** [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2153)

## GenerationCandidateBinding

[JA](../../../../ja/sdk/reference/python/generation.md#generationcandidatebinding) · [ES](../../../../es/sdk/reference/python/generation.md#generationcandidatebinding) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcandidatebinding)

**When to use**　Check that a candidate arrangement belongs to the expected job.

**What you get**　Compare the candidate identity with the original request and job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationCandidateBinding
~~~

**Public members**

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

**Used by** [correlate_generation_candidate](generation.md#correlate_generation_candidate) · [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding) · [inspect_generation_client_job](generation.md#inspect_generation_client_job) · [inspect_generation_job_history](generation.md#inspect_generation_job_history) · [validate_generation_candidate](generation.md#validate_generation_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L336)

## GenerationCandidateCorrelation

[JA](../../../../ja/sdk/reference/python/generation.md#generationcandidatecorrelation) · [ES](../../../../es/sdk/reference/python/generation.md#generationcandidatecorrelation) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcandidatecorrelation)

**When to use**　Check that a candidate arrangement belongs to the expected job.

**What you get**　Compare the candidate identity with the original request and job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationCandidateCorrelation
~~~

**Public members**

- `status: str`
- `candidate: GenerationCandidateBinding`
- `job: GenerationJobSnapshot`

**Used by** [correlate_generation_candidate](generation.md#correlate_generation_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2233)

## GenerationCandidateDiagnostic

[JA](../../../../ja/sdk/reference/python/generation.md#generationcandidatediagnostic) · [ES](../../../../es/sdk/reference/python/generation.md#generationcandidatediagnostic) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcandidatediagnostic)

**When to use**　Show a generation failure or candidate issue to the user.

**What you get**　Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationCandidateDiagnostic
~~~

**Public members**

- `code: str`
- `severity: str`
- `status: str`
- `output_id: object`
- `requirement_id: object`
- `pointer: str | None`
- `evidence_index: int | None`

**Used by** [validate_generation_candidate](generation.md#validate_generation_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1362)

## GenerationCapabilities

[JA](../../../../ja/sdk/reference/python/generation.md#generationcapabilities) · [ES](../../../../es/sdk/reference/python/generation.md#generationcapabilities) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcapabilities)

**When to use**　Choose a generation service for a request.

**What you get**　Read the features and conditions declared by the provider.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationCapabilities
~~~

**Public members**

- `original_request: ByteSequence`
- `original_reply: ByteSequence`
- `coverage: str`
- `capability_ids: tuple[str, ...]`

**Used by** [correlate_generation_offer](generation.md#correlate_generation_offer) · [inspect_generation_capabilities](generation.md#inspect_generation_capabilities)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1618)

## GenerationClientJob

[JA](../../../../ja/sdk/reference/python/generation.md#generationclientjob) · [ES](../../../../es/sdk/reference/python/generation.md#generationclientjob) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationclientjob)

**When to use**　Track a generation job from a client or service.

**What you get**　Keep requests associated with their jobs when handling state and replies.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationClientJob
~~~

**Public members**

- `history: GenerationJobHistory`
- `diagnostics: tuple[GenerationDiagnosticNotice, ...]`

**Used by** [inspect_generation_client_job](generation.md#inspect_generation_client_job)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2385)

## GenerationDiagnosticNotice

[JA](../../../../ja/sdk/reference/python/generation.md#generationdiagnosticnotice) · [ES](../../../../es/sdk/reference/python/generation.md#generationdiagnosticnotice) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationdiagnosticnotice)

**When to use**　Show a generation failure or candidate issue to the user.

**What you get**　Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationDiagnosticNotice
~~~

**Public members**

- `original: ByteSequence`
- `message_id: str`
- `in_reply_to: str | None`
- `job_id: str | None`
- `request_sha256: str | None`
- `diagnostics: tuple[GenerationWireDiagnostic, ...]`

**Used by** [inspect_generation_diagnostic](generation.md#inspect_generation_diagnostic)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2333)

## GenerationJobHistory

[JA](../../../../ja/sdk/reference/python/generation.md#generationjobhistory) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobhistory) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobhistory)

**When to use**　Trace a generation job's state changes.

**What you get**　Read recorded transitions, intermediate updates and the terminal result.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationJobHistory
~~~

**Public members**

- `current: GenerationJobSnapshot`
- `snapshots: tuple[GenerationJobSnapshot, ...]`
- `candidates: tuple[GenerationCandidateCorrelation, ...]`
- `missing_publication_ids: tuple[str, ...]`

**Used by** [inspect_generation_job_history](generation.md#inspect_generation_job_history)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2266)

## GenerationJobProgress

[JA](../../../../ja/sdk/reference/python/generation.md#generationjobprogress) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobprogress) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobprogress)

**When to use**　Show progress during a long generation job.

**What you get**　Read the job state, progress and updates for display.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationJobProgress
~~~

**Public members**

- `phase_id: str`
- `completed_units: int`
- `total_units: int`
- `unit: str`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1415)

## GenerationJobSnapshot

[JA](../../../../ja/sdk/reference/python/generation.md#generationjobsnapshot) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobsnapshot) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobsnapshot)

**When to use**　Show progress during a long generation job.

**What you get**　Read the job state, progress and updates for display.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationJobSnapshot
~~~

**Public members**

- `original: ByteSequence`
- `job_id: str`
- `request_id: str`
- `request_sha256: str`
- `sequence: int`
- `state: str`
- `cancellation_requested: bool`
- `candidate_ids: tuple[str, ...]`
- `progress: GenerationJobProgress | None`

**Used by** [correlate_generation_candidate](generation.md#correlate_generation_candidate) · [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) · [inspect_generation_client_job](generation.md#inspect_generation_client_job) · [inspect_generation_job_history](generation.md#inspect_generation_job_history) · [inspect_generation_job_state](generation.md#inspect_generation_job_state)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1423)

## GenerationJobUpdate

[JA](../../../../ja/sdk/reference/python/generation.md#generationjobupdate) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobupdate) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobupdate)

**When to use**　Show progress during a long generation job.

**What you get**　Read the job state, progress and updates for display.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationJobUpdate
~~~

**Public members**

- `status: str`
- `current: GenerationJobSnapshot`
- `received: GenerationJobSnapshot`

**Used by** [inspect_generation_job_state](generation.md#inspect_generation_job_state)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1443)

## GenerationOfferCorrelation

[JA](../../../../ja/sdk/reference/python/generation.md#generationoffercorrelation) · [ES](../../../../es/sdk/reference/python/generation.md#generationoffercorrelation) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationoffercorrelation)

**When to use**　Check a service's offer against a request.

**What you get**　Use the capability match to decide where to send the request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationOfferCorrelation
~~~

**Public members**

- `capability_id: object`
- `offer_id: object`
- `status: str`
- `findings: tuple[GenerationOfferFinding, ...]`
- `resource_ids: tuple[str, ...]`

**Used by** [correlate_generation_offer](generation.md#correlate_generation_offer)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1633)

## GenerationProjectArtifactInspection

[JA](../../../../ja/sdk/reference/python/generation.md#generationprojectartifactinspection) · [ES](../../../../es/sdk/reference/python/generation.md#generationprojectartifactinspection) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprojectartifactinspection)

**When to use**　Inspect project materials referenced by a generation exchange.

**What you get**　Inspect supplied materials for comparison with candidate or request references.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationProjectArtifactInspection
~~~

**Public members**

- `archive_identity: ArtifactIdentity`
- `project: OstfpInspection`

**Used by** [inspect_generation_project_artifact](generation.md#inspect_generation_project_artifact) · [verify_generation_request_member](generation.md#verify_generation_request_member)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L39)

## GenerationProviderCandidateResult

[JA](../../../../ja/sdk/reference/python/generation.md#generationprovidercandidateresult) · [ES](../../../../es/sdk/reference/python/generation.md#generationprovidercandidateresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprovidercandidateresult)

**When to use**　Record a candidate on the job before returning it from a service.

**What you get**　Obtain the commit result and hand over the candidate linked to its request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationProviderCandidateResult
~~~

**Public members**

- `state: str`
- `revision: str | None`
- `reconciled: bool`
- `publication: ByteSequence | None`
- `job_state: ByteSequence | None`

**Used by** [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2590)

## GenerationProviderCheckpoint

[JA](../../../../ja/sdk/reference/python/generation.md#generationprovidercheckpoint) · [ES](../../../../es/sdk/reference/python/generation.md#generationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprovidercheckpoint)

**When to use**　Resume a generation service after it stops.

**What you get**　Save a checkpoint and restore the service records from it on restart.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationProviderCheckpoint
~~~

**Public members**

- `ledger: GenerationSubmissionLedger`
- `jobs: tuple[GenerationProviderJob, ...]`

**Used by** [restore_generation_provider_checkpoint](generation.md#restore_generation_provider_checkpoint)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2413)

## GenerationProviderJob

[JA](../../../../ja/sdk/reference/python/generation.md#generationproviderjob) · [ES](../../../../es/sdk/reference/python/generation.md#generationproviderjob) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationproviderjob)

**When to use**　Track a generation job from a client or service.

**What you get**　Keep requests associated with their jobs when handling state and replies.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationProviderJob
~~~

**Public members**

- `requester: str`
- `request_path: str`
- `submit: GenerationSubmitBinding`
- `history: GenerationJobHistory`

**Used by** [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2405)

## GenerationProviderJobStateResult

[JA](../../../../ja/sdk/reference/python/generation.md#generationproviderjobstateresult) · [ES](../../../../es/sdk/reference/python/generation.md#generationproviderjobstateresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationproviderjobstateresult)

**When to use**　Commit progress or termination on a generation service.

**What you get**　Get the committed state update for later queries.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationProviderJobStateResult
~~~

**Public members**

- `state: str`
- `revision: str | None`
- `reconciled: bool`
- `job_state: ByteSequence | None`

**Used by** [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2747)

## GenerationProviderSubmitResult

[JA](../../../../ja/sdk/reference/python/generation.md#generationprovidersubmitresult) · [ES](../../../../es/sdk/reference/python/generation.md#generationprovidersubmitresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprovidersubmitresult)

**When to use**　Record a request accepted by a generation service.

**What you get**　Get the committed intake result for subsequent job queries.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationProviderSubmitResult
~~~

**Public members**

- `state: str`
- `revision: str | None`
- `reconciled: bool`
- `response: ByteSequence | None`

**Used by** [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) · [respond_generation_provider_job](generation.md#respond_generation_provider_job)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2529)

## GenerationStatusReply

[JA](../../../../ja/sdk/reference/python/generation.md#generationstatusreply) · [ES](../../../../es/sdk/reference/python/generation.md#generationstatusreply) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationstatusreply)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationStatusReply
~~~

**Public members**

- `original_request: ByteSequence`
- `reply_binding: str`
- `status: str`
- `current: GenerationJobSnapshot`
- `received: GenerationJobSnapshot`

**Used by** [inspect_generation_status_reply](generation.md#inspect_generation_status_reply)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2195)

## GenerationSubmission

[JA](../../../../ja/sdk/reference/python/generation.md#generationsubmission) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmission) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmission)

**When to use**　Check what a submitted generation request refers to.

**What you get**　Trace the submission and request identities to detect a mix-up with another request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationSubmission
~~~

**Public members**

- `original: ByteSequence`
- `disposition: str`
- `job: GenerationJobSnapshot | None`

**Used by** [inspect_generation_submission](generation.md#inspect_generation_submission)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1436)

## GenerationSubmissionDecision

[JA](../../../../ja/sdk/reference/python/generation.md#generationsubmissiondecision) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmissiondecision) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmissiondecision)

**When to use**　Handle a resubmitted generation request.

**What you get**　Use intake history and its decision to relate the new submission to an earlier one.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationSubmissionDecision
~~~

**Public members**

- `disposition: str`
- `job_id: str | None`
- `code: str | None`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1460)

## GenerationSubmissionLedger

[JA](../../../../ja/sdk/reference/python/generation.md#generationsubmissionledger) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmissionledger) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmissionledger)

**When to use**　Handle a resubmitted generation request.

**What you get**　Use intake history and its decision to relate the new submission to an earlier one.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Local ledger for authoritatively approved submissions in one service namespace.

~~~python
GenerationSubmissionLedger
~~~

**Public members**

- `__init__(self, service_namespace: str) -> None`
- `service_namespace: str (property)`
- `register(self, requester: str, submit: GenerationSubmitBinding, new_job_id: str) -> GenerationSubmissionDecision` — Registrate the certificated customer's production request and determine whether it is re-received or new job. Register an approved Submit for an identity authenticated by the host.
- `expire(self, job_id: str) -> None` — The designated production jobs are treated as deadline.
- `mark_state_lost(self) -> None` — Recording the loss of Job’s preservation status in the receipt book.
- `active_job_ids(self) -> tuple[str, ...]` — List the IDs of the current work in the receipt book.
- `verify_advances_from(self, previous: 'GenerationSubmissionLedger') -> None` — Check whether the changes from the old book to the present book match with history.
- `verify_retained_job(self, requester: str, submit: GenerationSubmitBinding, job_id: str) -> None` — Make sure the saved job is correctly linked to the customer and the submitted content.
- `checkpoint(self, max_bytes: int) -> ByteSequence` — Remove the current record as a checkpoint and save it for reopen.
- `@classmethod restore(cls, service_namespace: str, source: bytes | bytearray, max_bytes: int) -> 'GenerationSubmissionLedger'` — Read the saved checkpoint in the specified name space and start track again.

**Used by** [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1466) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## GenerationSubmitBinding

[JA](../../../../ja/sdk/reference/python/generation.md#generationsubmitbinding) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmitbinding) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmitbinding)

**When to use**　Check what a submitted generation request refers to.

**What you get**　Trace the submission and request identities to detect a mix-up with another request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationSubmitBinding
~~~

**Public members**

- `original: ByteSequence`
- `request_bytes: ByteSequence`
- `request_identity: ArtifactIdentity`
- `project: GenerationProjectArtifactInspection`
- `base_context: OstfpInspection`
- `active_context_status: str`
- `scope_anchors: tuple[GenerationScopeAnchor, ...]`
- `resource_bindings: tuple[GenerationResourceBinding, ...]`

**Used by** [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) · [correlate_generation_offer](generation.md#correlate_generation_offer) · [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) · [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding) · [inspect_generation_client_job](generation.md#inspect_generation_client_job)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L95)

## initialize_draft_adoption

[JA](../../../../ja/sdk/reference/python/generation.md#initialize_draft_adoption) · [ES](../../../../es/sdk/reference/python/generation.md#initialize_draft_adoption) · [ZH](../../../../zh/sdk/reference/python/generation.md#initialize_draft_adoption)

**When to use**　Track adoption of a generated candidate from its starting state.

**What you get**　Create an adoption checkpoint and read the saved adoption state later.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
initialize_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, project: bytes | bytearray, limits: OstfpLimits, max_bytes: int)
~~~

**Call** `initialize_draft_adoption(storage, namespace, project, limits, max_bytes)`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L59) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1227)

## inspect_candidate_generation_input

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_candidate_generation_input) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_candidate_generation_input) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_candidate_generation_input)

**When to use**　Check the input documents and song before submitting a generation job.

**What you get**　Inspect the versioned generation Context or input binding to identify the referenced song.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Inspect the active candidate Generation context and pin the exact package examined.

~~~python
inspect_candidate_generation_input(source: bytes | bytearray, limits: OstfpLimits, context_id: str, expected_archive: ArtifactIdentity | None=None) -> CandidateGenerationInput
~~~

**Call** `inspect_candidate_generation_input(source, limits, context_id, expected_archive)`

**Returns** `CandidateGenerationInput`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L42) · [Operation contract](../../API_REFERENCE.md#inspect-an-active-generation-input)

## inspect_draft_candidate_render_dependencies

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies)

**When to use**　Check which assets and documents a candidate render depends on.

**What you get**　List the referenced dependencies to select inputs for verification.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Inspect saved Render dependencies of a proposed Score without packaging a candidate.

~~~python
inspect_draft_candidate_render_dependencies(source: bytes | bytearray, limits: OstfpLimits, proposed_score: bytes | bytearray) -> DraftCandidateRenderDependencies
~~~

**Call** `inspect_draft_candidate_render_dependencies(source, limits, proposed_score)`

**Returns** `DraftCandidateRenderDependencies`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L397) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## inspect_edition_generation_context

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_edition_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_edition_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_edition_generation_context)

**When to use**　Check the input documents and song before submitting a generation job.

**What you get**　Inspect the versioned generation Context or input binding to identify the referenced song.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Check the exact history-free musical snapshot declared by a full edition Generation document.

~~~python
inspect_edition_generation_context(project: OstfpInspection, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation
~~~

**Call** `inspect_edition_generation_context(project, snapshot_limits)`

**Returns** `BaselineActiveGenerationContextValidation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L506) · [Operation contract](../../API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspect_generation_cancellation_reply

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_cancellation_reply) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_cancellation_reply) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_cancellation_reply)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate a cancellation acknowledgement without projecting a terminal outcome.

~~~python
inspect_generation_cancellation_reply(cancel_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationCancellationReply
~~~

**Call** `inspect_generation_cancellation_reply(cancel_request, reply, max_message_bytes, submit, previous)`

**Returns** `GenerationCancellationReply`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2161) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L129)

## inspect_generation_candidate_binding

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_candidate_binding) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_candidate_binding) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_candidate_binding)

**When to use**　Check that a candidate arrangement belongs to the expected job.

**What you get**　Compare the candidate identity with the original request and job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate a candidate notification and resolve its stored context resources.

~~~python
inspect_generation_candidate_binding(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, expected_job_id: str, project_source: bytes | bytearray, limits: OstfpLimits) -> GenerationCandidateBinding
~~~

**Call** `inspect_generation_candidate_binding(message, max_message_bytes, submit, expected_job_id, project_source, limits)`

**Returns** `GenerationCandidateBinding`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1306) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L46)

## inspect_generation_capabilities

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_capabilities) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_capabilities) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_capabilities)

**When to use**　Choose a generation service for a request.

**What you get**　Read the features and conditions declared by the provider.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Read one explicit discovery exchange and retain its exact request and response.

~~~python
inspect_generation_capabilities(request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int) -> GenerationCapabilities
~~~

**Call** `inspect_generation_capabilities(request, reply, max_message_bytes)`

**Returns** `GenerationCapabilities`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1675) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L41)

## inspect_generation_client_job

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_client_job) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_client_job) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_client_job)

**When to use**　Track a generation job from a client or service.

**What you get**　Keep requests associated with their jobs when handling state and replies.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Reconcile locally supplied job evidence without using diagnostics as state transitions.

~~~python
inspect_generation_client_job(submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...], publications: tuple[GenerationCandidateBinding, ...], diagnostic_messages: tuple[bytes | bytearray, ...], max_diagnostic_bytes: int) -> GenerationClientJob
~~~

**Call** `inspect_generation_client_job(submit, snapshots, publications, diagnostic_messages, max_diagnostic_bytes)`

**Returns** `GenerationClientJob`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2390) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L54)

## inspect_generation_diagnostic

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_diagnostic) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_diagnostic) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_diagnostic)

**When to use**　Show a generation failure or candidate issue to the user.

**What you get**　Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Read a wire diagnostic and bind every identity the sender actually supplied.

~~~python
inspect_generation_diagnostic(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, expected_job_id: str | None=None, expected_reply_to: str | None=None) -> GenerationDiagnosticNotice
~~~

**Call** `inspect_generation_diagnostic(message, max_message_bytes, submit, expected_job_id, expected_reply_to)`

**Returns** `GenerationDiagnosticNotice`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2342) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_generation_job_history

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_job_history) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_job_history) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_job_history)

**When to use**　Trace a generation job's state changes.

**What you get**　Read recorded transitions, intermediate updates and the terminal result.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Validate available history without synthesizing missing sequences.

~~~python
inspect_generation_job_history(submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...], publications: tuple[GenerationCandidateBinding, ...]=()) -> GenerationJobHistory
~~~

**Call** `inspect_generation_job_history(submit, snapshots, publications)`

**Returns** `GenerationJobHistory`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2273) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L140)

## inspect_generation_job_state

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_job_state) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_job_state) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_job_state)

**When to use**　Show progress during a long generation job.

**What you get**　Read the job state, progress and updates for display.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Retain the highest bound Job State and distinguish stale delivery from replay.

~~~python
inspect_generation_job_state(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationJobUpdate
~~~

**Call** `inspect_generation_job_state(message, max_message_bytes, submit, previous)`

**Returns** `GenerationJobUpdate`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2102) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L52)

## inspect_generation_project_artifact

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_project_artifact) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_project_artifact) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_project_artifact)

**When to use**　Inspect project materials referenced by a generation exchange.

**What you get**　Inspect supplied materials for comparison with candidate or request references.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Inspect the ProjectArtifact descriptor from submit or candidate publication.

~~~python
inspect_generation_project_artifact(descriptor: object, source: bytes | bytearray, limits: OstfpLimits) -> GenerationProjectArtifactInspection
~~~

**Call** `inspect_generation_project_artifact(descriptor, source, limits)`

**Returns** `GenerationProjectArtifactInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L44) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_generation_status_reply

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_status_reply) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_status_reply) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_status_reply)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate a polling reply to its actual request and the retained complete snapshot.

~~~python
inspect_generation_status_reply(status_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationStatusReply
~~~

**Call** `inspect_generation_status_reply(status_request, reply, max_message_bytes, submit, previous)`

**Returns** `GenerationStatusReply`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2203) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L116)

## inspect_generation_submission

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_submission) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_submission) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_submission)

**When to use**　Check what a submitted generation request refers to.

**What you get**　Trace the submission and request identities to detect a mix-up with another request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate accepted, replayed or rejected Submission to the exact Submit.

~~~python
inspect_generation_submission(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding) -> GenerationSubmission
~~~

**Call** `inspect_generation_submission(message, max_message_bytes, submit)`

**Returns** `GenerationSubmission`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2069) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L35)

## inspect_generation_submit_binding

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_submit_binding) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_submit_binding) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_submit_binding)

**When to use**　Check what a submitted generation request refers to.

**What you get**　Trace the submission and request identities to detect a mix-up with another request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Check frozen Submit bytes and the independently obtained request project.

~~~python
inspect_generation_submit_binding(message: bytes | bytearray, max_message_bytes: int, max_request_bytes: int, project_source: bytes | bytearray, limits: OstfpLimits, request_path: str) -> GenerationSubmitBinding
~~~

**Call** `inspect_generation_submit_binding(message, max_message_bytes, max_request_bytes, project_source, limits, request_path)`

**Returns** `GenerationSubmitBinding`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L106) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L29)

## MusicalSnapshotProjection

[JA](../../../../ja/sdk/reference/python/generation.md#musicalsnapshotprojection) · [ES](../../../../es/sdk/reference/python/generation.md#musicalsnapshotprojection) · [ZH](../../../../zh/sdk/reference/python/generation.md#musicalsnapshotprojection)

**When to use**　Send musical state from the current production to an AI system.

**What you get**　Get a snapshot based on the score, active expression and DSP. Use the full-project inventory for a complete project transfer.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
MusicalSnapshotProjection
~~~

**Public members**

- `original: ByteSequence`
- `snapshot: OstfpInspection`
- `omitted_member_paths: tuple[str, ...]`

**Used by** [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L11)

## project_ostfp_musical_snapshot

[JA](../../../../ja/sdk/reference/python/generation.md#project_ostfp_musical_snapshot) · [ES](../../../../es/sdk/reference/python/generation.md#project_ostfp_musical_snapshot) · [ZH](../../../../zh/sdk/reference/python/generation.md#project_ostfp_musical_snapshot)

**When to use**　Send musical state from the current production to an AI system.

**What you get**　Get a snapshot based on the score, active expression and DSP. Use the full-project inventory for a complete project transfer.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

Keep the Score and supported active musical owners, including assets also used by history.

~~~python
project_ostfp_musical_snapshot(source: bytes | bytearray, limits: OstfpLimits) -> MusicalSnapshotProjection
~~~

**Call** `project_ostfp_musical_snapshot(source, limits)`

**Returns** `MusicalSnapshotProjection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L30) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L3659)

## read_draft_adoption

[JA](../../../../ja/sdk/reference/python/generation.md#read_draft_adoption) · [ES](../../../../es/sdk/reference/python/generation.md#read_draft_adoption) · [ZH](../../../../zh/sdk/reference/python/generation.md#read_draft_adoption)

**When to use**　Track adoption of a generated candidate from its starting state.

**What you get**　Create an adoption checkpoint and read the saved adoption state later.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
read_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int) -> DraftAdoptionCheckpoint | None
~~~

**Call** `read_draft_adoption(storage, namespace, max_bytes)`

**Returns** `DraftAdoptionCheckpoint | None`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L32) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft_adoption_replay.py#L28)

## respond_generation_provider_job

[JA](../../../../ja/sdk/reference/python/generation.md#respond_generation_provider_job) · [ES](../../../../es/sdk/reference/python/generation.md#respond_generation_provider_job) · [ZH](../../../../zh/sdk/reference/python/generation.md#respond_generation_provider_job)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Reply to a job control request using the authenticated host's requester scope.

~~~python
respond_generation_provider_job(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, message: bytes | bytearray, response_message_id: str, allow_cancel: bool, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderSubmitResult
~~~

**Call** `respond_generation_provider_job(storage, storage_key, expected_revision, service_namespace, requester, message, response_message_id, allow_cancel, max_bytes, max_message_bytes, limits)`

**Returns** `GenerationProviderSubmitResult`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2664) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## restore_generation_provider_checkpoint

[JA](../../../../ja/sdk/reference/python/generation.md#restore_generation_provider_checkpoint) · [ES](../../../../es/sdk/reference/python/generation.md#restore_generation_provider_checkpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#restore_generation_provider_checkpoint)

**When to use**　Resume a generation service after it stops.

**What you get**　Save a checkpoint and restore the service records from it on restart.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Restore and recheck original messages and archives in a joint provider checkpoint.

~~~python
restore_generation_provider_checkpoint(service_namespace: str, source: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderCheckpoint
~~~

**Call** `restore_generation_provider_checkpoint(service_namespace, source, max_bytes, max_message_bytes, limits)`

**Returns** `GenerationProviderCheckpoint`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2424) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## save_generation_provider_checkpoint

[JA](../../../../ja/sdk/reference/python/generation.md#save_generation_provider_checkpoint) · [ES](../../../../es/sdk/reference/python/generation.md#save_generation_provider_checkpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#save_generation_provider_checkpoint)

**When to use**　Resume a generation service after it stops.

**What you get**　Save a checkpoint and restore the service records from it on restart.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Validate and atomically publish one complete provider checkpoint.

~~~python
save_generation_provider_checkpoint(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None, ledger: GenerationSubmissionLedger, jobs: tuple[GenerationProviderJob, ...], max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> EfficientCheckpointWrite
~~~

**Call** `save_generation_provider_checkpoint(storage, storage_key, expected_revision, ledger, jobs, max_bytes, max_message_bytes, limits)`

**Returns** `EfficientCheckpointWrite`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2472) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_baseline_active_generation_context

[JA](../../../../ja/sdk/reference/python/generation.md#validate_baseline_active_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#validate_baseline_active_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#validate_baseline_active_generation_context)

**When to use**　Check that a saved generation Context still matches the song.

**What you get**　Read the active Context check and the locations of any problems.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

Validate the selected active context without requiring an exchange request.

~~~python
validate_baseline_active_generation_context(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation
~~~

**Call** `validate_baseline_active_generation_context(source, limits, snapshot_limits)`

**Returns** `BaselineActiveGenerationContextValidation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L493) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L930)

## validate_generation_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#validate_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#validate_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#validate_generation_candidate)

**When to use**　Share an AI arrangement as a candidate for comparison or adoption.

**What you get**　Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Report local diagnostics while retaining the candidate and its original evidence.

~~~python
validate_generation_candidate(binding: GenerationCandidateBinding) -> tuple[GenerationCandidateDiagnostic, ...]
~~~

**Call** `validate_generation_candidate(binding)`

**Returns** `tuple[GenerationCandidateDiagnostic, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1372) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L50)

## verify_draft_candidate_render_replacement

[JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement)

**When to use**　Review the impact of a proposed render replacement.

**What you get**　Compare supported dependencies and package differences, including the saved audio under inspection.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Check independently supplied replacement bindings without admitting a Note-only candidate.

~~~python
verify_draft_candidate_render_replacement(source: bytes | bytearray, source_limits: OstfpLimits, candidate: bytes | bytearray, candidate_limits: OstfpLimits, proposed_score: bytes | bytearray, previous_render_id: str, replacement_render_id: str) -> DraftCandidateRenderReplacementVerification
~~~

**Call** `verify_draft_candidate_render_replacement(source, source_limits, candidate, candidate_limits, proposed_score, previous_render_id, replacement_render_id)`

**Returns** `DraftCandidateRenderReplacementVerification`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L443) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## verify_draft_generation_note_scope

[JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_note_scope) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_note_scope) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_note_scope)

**When to use**　Check whether an arrangement candidate changed only the permitted passage.

**What you get**　Inspect note ranges or package differences to decide whether to accept the candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Check Score-only Note differences after exact outcome verification.

~~~python
verify_draft_generation_note_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**Call** `verify_draft_generation_note_scope(base, output, limits, request, outcome, max_document_bytes)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L209) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_draft_generation_outcome

[JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_outcome) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_outcome) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_outcome)

**When to use**　Record which candidate a generation request returned.

**What you get**　Create an Outcome or validate it against the supplied request and candidate materials.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Verify a received outcome without applying or adopting the candidate.

~~~python
verify_draft_generation_outcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> DraftGenerationOutcomeVerification
~~~

**Call** `verify_draft_generation_outcome(base, output, limits, request, outcome, max_document_bytes)`

**Returns** `DraftGenerationOutcomeVerification`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L168) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1491)

## verify_draft_generation_package_scope

[JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_package_scope) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_package_scope) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_package_scope)

**When to use**　Check whether an arrangement candidate changed only the permitted passage.

**What you get**　Inspect note ranges or package differences to decide whether to accept the candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Verify a bounded package delta, including exact dependent digest updates.

~~~python
verify_draft_generation_package_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**Call** `verify_draft_generation_package_scope(base, output, limits, request, outcome, max_document_bytes)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L268) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1514)

## verify_draft_generation_request

[JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_request) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_request) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_request)

**When to use**　Request generation for a song and verify the source on receipt.

**What you get**　Create a Request or validate its correspondence with the supplied Context and ZIP.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Verify an external generation request with the supplied context and ZIP.

~~~python
verify_draft_generation_request(source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, request: bytes | bytearray, max_document_bytes: int) -> DraftGenerationRequestVerification
~~~

**Call** `verify_draft_generation_request(source, limits, context, request, max_document_bytes)`

**Returns** `DraftGenerationRequestVerification`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L104) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1216)

## verify_draft_render_replacement_package_scope

[JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope)

**When to use**　Review the impact of a proposed render replacement.

**What you get**　Compare supported dependencies and package differences, including the saved audio under inspection.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Verify a single replacement Render package delta and the exact bound generation outcome.

~~~python
verify_draft_render_replacement_package_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int, previous_render_id: str, replacement_render_id: str) -> dict[str, object]
~~~

**Call** `verify_draft_render_replacement_package_scope(base, output, limits, request, outcome, max_document_bytes, previous_render_id, replacement_render_id)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L481) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## verify_generation_request_member

[JA](../../../../ja/sdk/reference/python/generation.md#verify_generation_request_member) · [ES](../../../../es/sdk/reference/python/generation.md#verify_generation_request_member) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_generation_request_member)

**When to use**　Compare a separately received request with the one stored in a package.

**What you get**　Check the Request bytes at the explicitly supplied member path.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Corroborate the exact Request bytes at a caller-selected package member path.

~~~python
verify_generation_request_member(artifact: GenerationProjectArtifactInspection, path: str, request_sha256: object, request_byte_length: object) -> ByteSequence
~~~

**Call** `verify_generation_request_member(artifact, path, request_sha256, request_byte_length)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L61) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
