# Project a standalone draft score to 5.4

[![English](../../../../images/nav/lang-en.svg)](draft-core-baseline-projection.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/draft-core-baseline-projection.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/draft-core-baseline-projection.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/draft-core-baseline-projection.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../examples/sdk/draft-core-baseline-projection.md)



Supply the current standalone draft Score bytes and an input and output byte limit. Store output as a separate 5.4 artifact.

```js
import { projectDraftCoreToBaseline } from "../../sdk/typescript/dist/index.js";
const result = await projectDraftCoreToBaseline(draftBytes, 4 * 1024 * 1024);
const baselineBytes = result.output.copyBytes();
```

```python
from ostf_sdk import project_draft_core_to_baseline

result = project_draft_core_to_baseline(draft_bytes, 4 * 1024 * 1024)
baseline_bytes = result.output.copy_bytes()
```

The 5.4 version token uses normal JSON string spelling. The current draft remains available as the original artifact.

## Project a package

Use projectDraftOstfpToBaseline(draftBytes, limits) in TypeScript or project_draft_ostfp_to_baseline(draft_bytes, limits) in Python with normal archive limits. Write its output to a separate OSTFP file. The result includes the IDs of history entries omitted from the baseline file. The original draft ZIP with those entries remains available in original.

When a ready saved Render is projected, read its org.ostf.render-baseline-projection extension to locate the source Render in the retained draft ZIP. Use the sourceArchive identity to select the exact archive. The active baseline Score pin belongs to the new Render record.

To verify a projected Render, pass the baseline bytes, baseline limits, projected Render ID, exact draft bytes and draft limits to verifyBaselineAudioRenderProjection or verify_baseline_audio_render_projection. This checks the projection against the provided draft even when the baseline ZIP has been repacked with identical members.

For several Render declarations in the same package, call validateBaselineAudioRenderProjections or validate_baseline_audio_render_projections with the same two archives and limits, omitting the selected Render ID. Inspect both verified and diagnostics.

Before projecting a package, call inspectDraftOstfpBaselineCompanions or inspect_draft_ostfp_baseline_companions with the draft bytes and ZIP limits. Report each blocker using its member path, role and reason, then retain the original draft for compatible tooling.

To archive the blocked documents, call extractDraftOstfpBaselineBlockedCompanions(draftBytes, limits, maxExtractedBytes) or extract_draft_ostfp_baseline_blocked_companions(draft_bytes, limits, max_extracted_bytes). Keep the original ZIP identity with each returned entry and write entry.bytes to a destination chosen by the caller. Check the entry identity against the bytes after storage.

To author a standalone Distributed 0.7 prepared snapshot, supply the retained draft ZIP and snapshot, the exact projected 5.4 Score bytes, and a participant record such as { participantId: "host", kind: "human", assignedTrackIds: ["lead"] }. Use the draft authority ID and a Track ID that exists in the projected Score. Keep the returned Visit anchor with the source identities for future reference.

For packages with an attached draft prepared session, pass { preparedSession: { participants, maxDocumentBytes: 4096 } } to projectDraftOstfpToBaseline, or prepared_session=BaselinePreparedSessionProjection(participants, 4096) to project_draft_ostfp_to_baseline. Read preparedSession or prepared_session on the result to retain the source Visit anchor.

Use verifyBaselinePreparedSessionProjection or verify_baseline_prepared_session_projection with both ZIPs, their limits and the original roster options to independently check the package. A changed Track assignment produces a mismatch at the session member.

After projection, call authorBaselineProjectionProvenance or author_baseline_projection_provenance with the two ZIPs and their limits. Set distinct locators such as draft.ostfp and baseline.ostfp, and use the same prepared-session options if applicable. Save the result report separately alongside the ZIPs.

For a closed musical snapshot, call authorBaselineGenerationContext with { id: "generation.new", contextId: "active", snapshotUri: "snapshot.ostfp", maxDocumentBytes: 4096 }. In Python use author_baseline_generation_context with identifier, context_id, snapshot_uri and max_document_bytes. Keep the returned snapshot bytes alongside the standalone context document.

To attach a new context to a 5.4 parent, call attachBaselineGenerationContext or attach_baseline_generation_context with a matching independent snapshot ZIP. Choose distinct unused paths such as generation/context.json and generation/snapshot.ostfp and an asset ID such as generation-snapshot. Save the returned parent ZIP separately.

To check a 5.4 parent independently, call validateBaselineActiveGenerationContext or validate_baseline_active_generation_context with separate parent and snapshot limits. Use diagnostic member paths and pointers to report broken context references.

To project despite draft generation and reproducibility evidence, opt in with maxArchivedEvidenceBytes or max_archived_evidence_bytes. Store the returned archived entries with the original ZIP. Use the same archival limit when issuing a baseline projection provenance report.

Pass the same archival limit to the Render or prepared-session verifier. Verify and retain the projected snapshot ZIP before attaching newly authored Generation evidence to the parent, so the retained snapshot and the parent remain separately identifiable.
## Distributed Session lifecycle

After projecting the Score, pass its exact bytes to `projectDraftSessionLifecycleToBaseline`. For a lifecycle with a start and a stop, an evidence array can have this shape when the host has both observations.

```json
[
  {"eventId": "start", "uncertaintyMs": 2},
  {"eventId": "stop", "effectivePerformanceTick": 960}
]
```

The returned prepared snapshot and events share the new session ID. The corresponding original draft records remain available for audit.

To inspect a reissued state event before applying it, call `inspectBaselineSessionStateEvent(scoreBytes, trustedSnapshotBytes, eventBytes, scoreLimit, documentLimit, authorityId, currentRevision)`. Pass the host's authenticated identity and current revision. Use the resulting envelope inspection as input to the host's state validation.

For local durable storage, initialize a namespace with the reissued prepared snapshot and exact Score. Then submit one authenticated event at a time.

```js
await initializeBaselineSessionHistory(storage, namespace, storageLimit, baselineScore,
  projected.output.copyBytes(), limits, documentLimit, authorityId);
const result = await commitBaselineSessionStateEvent(storage, namespace, storageLimit,
  projected.events[0].output.copyBytes(), limits, documentLimit, authorityId);
```

Use the storage result before acknowledging the event to a caller. If it returns `conflict`, read the current history to evaluate the winning update.
