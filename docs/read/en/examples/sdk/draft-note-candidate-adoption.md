# Adopt an SDK-authored note candidate

[![English](../../../../images/nav/lang-en.svg)](draft-note-candidate-adoption.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/draft-note-candidate-adoption.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/draft-note-candidate-adoption.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/draft-note-candidate-adoption.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../examples/sdk/draft-note-candidate-adoption.md)



Create a candidate with authorDraftGenerationCandidate or author_draft_generation_candidate using the existing draft project and generation context, an exact request document, and the proposed Score bytes. Choose distinct result context and outcome IDs.

Initialize a checkpoint with the current project. When a caller explicitly selects the candidate, pass its candidate ZIP and context as the output artifacts, and its outcome bytes as the adoption outcome. Use a stable adoption ID for retries. Read the checkpoint to obtain the committed ZIP and receipt.

A retry with the same ID and artifacts returns the same receipt. A fresh adoption ID based on a ZIP that is no longer current reports a conflict.

For a draft containing embedded Generation and Reproducibility evidence, provide new IDs under evidenceIds (TypeScript) or evidence_ids (Python). Reissuance follows the proposed Note update and uses the same evidence member paths.

If the project has a saved Audio Model Render, call inspectDraftCandidateRenderDependencies or inspect_draft_candidate_render_dependencies before candidate authoring. Retain the original ZIP and use the reported Render ID and asset identity to identify the prior material.

For a separately supplied single-Render replacement candidate, explicitly call adoptDraftRenderReplacementCandidate or adopt_draft_render_replacement_candidate and provide both the previous and replacement Render IDs. The receipt records those IDs together with the exact artifact identities.
