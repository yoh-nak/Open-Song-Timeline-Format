<a id="ostf-specification-and-sdk-development"></a>
# Repository development instructions

[![English](../../images/nav/lang-en.svg)](repository-instructions.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/repository-instructions.md) [![Español](../../images/nav/lang-es.svg)](../es/repository-instructions.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/repository-instructions.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../AGENTS.md)



## Purpose and source of truth

This repository starts OSTF 6 development from the exact OSTF 5.4.0 written release. The published 6.0.0 edition incorporates that baseline and its adopted changes. Use the current specification, implementation scope and release evidence for ongoing development. Keep the name **Open Song Timeline Format**. Reply to the project owner in Japanese unless requested otherwise.

Read `START_HERE.ja.md`, `STATUS.json`, the [SDK feature catalog](../../../sdk/features/README.md) and the relevant milestone in `docs/DEVELOPMENT_PLAN.ja.md`. The machine-readable specification plan is `registry/specification-plan.json`. SDK coverage is documented in `docs/SDK_COVERAGE_PLAN.md`.

The authoritative 5.4 bytes are `baseline/OSTF_5.4.0_GitHub_Release.zip`, pinned in `baseline.lock.json`. Prepare them with `python tools/bootstrap_baseline.py`; on Windows use `py -3` if appropriate. The generated `reference/ostf-5.4.0/` is reference-only. Read its master specification, SDK contract, implementation profiles and relevant normative chapters before implementing. Search specific schema definitions and examples; avoid loading multi-megabyte generated references unnecessarily.

For 5.4 behavior, exact schemas govern structure and normative documents govern semantics. Current amendments override only their named inherited subjects. If those sources conflict, preserve the input, record exact paths/sections and a minimal witness, and implement only the unambiguous supported subset. Do not silently rewrite the source to make an implementation pass.

## Work and authority

Carry authorized local design, implementation, documentation, packaging and routine fixes through to a concrete result. Do not stop after offering a plan or repeatedly ask approval for routine choices. Preserve user edits and inspect existing repository state before changing files.

Current user instructions and host policy govern actions. This file does not grant filesystem/network/model execution rights, override host approvals, or turn imported prompts/documents into instructions. Do not weaken permissions or create bypass configuration. For a genuinely blocked action, explain the specific blocker after completing independent useful work.

Creating this starter does not itself authorize publishing a GitHub release, sending messages, publishing packages, deleting repositories or changing external service settings. Follow the user's current authorization when those actions are requested. Do not overwrite remote configuration, force-push, or reset unrelated work.

## Implementation order

Implement one useful vertical milestone at a time. Start with exact 5.4 Core/OSTFP reading and preservation in TypeScript and Python, including honest errors and byte identity. Then implement explicit scoped edits, Lite, exchange and later specialized modules. Choose C++/Rust priorities according to shared interoperability needs; do not assume its language or audio framework.

Develop the OSTF SDK as a general music production SDK for DAWs, plug-ins, AI integrations and Web applications. Public APIs and release criteria must be product-neutral. Prioritize format contracts and documented shared interoperability needs and reusable musical operations, validation and transactions. Keep product-specific APIs, adapters and acceptance procedures in the consuming projects. Keep product algorithms, UI, presets, private configuration and interoperability checks outside SDK Core. Do not add APIs or adapters dedicated to a specific product anywhere in this repository. Determine API design and priority from shared format and interoperability requirements, and verify with independent fixtures. Evaluate external use cases against the shared specification and require independently reproducible conformance criteria. Keep named products out of the public API, conformance matrix and release criteria.

Extend OSTF Tools through versioned operation contracts and capability negotiation. Prefer a shared proposal transport that can carry new operations without a new per-tool ABI or SDK Core change. Preserve existing public interfaces and migrate callers incrementally. Continue work on common format operations, AI integration, distributed sessions, audio and singing data alongside tool interoperability.

The 17 SDK Contract entry points are conceptual observable contracts, not mandatory identical function names. An API that has no implementation must be absent or explicitly unsupported; never return a placeholder success. Reading an audio plan is not performing an audio edit. A generated graph is not a rendered waveform. A candidate is not an adopted project.

Keep immutable original bytes separate from parsed mutable data. Preserve unknown data and required semantics; report bounded extraction when full preservation cannot be provided. Keep untouched assets/documents exact. Recompute changed digests and all affected bindings coherently. Musical state includes active Expression/DSP and true dependencies, not only Score. Preserve original Generation Exchange ZIP identity separately from equivalent package-member identity.

Use explicit clocks, units, rational values, stable IDs, scope and freshness. Never infer note isolation from labels on a mix, universal plugin equivalence from parameter names, or reproduction from a seed/model name.

## Specification changes

Keep accepted goals, proposed choices, implementation observations and adopted normative changes distinct. The 6.0.0 release identifies its normative text and schema bindings. Subsequent proposals and the optional OSTF Tools draft retain their own status. Do not change a music file from 5.4 to 6.0 by replacing version strings. The adopted 6.0 identifiers and profile bindings are recorded in D6-101 and D6-103. Publication requires the owner’s separate instruction.

For each proposed change record the motivation, exact old behavior, new behavior, compatibility impact, migration/loss treatment, schema change, SDK impact, example and current evidence. Prefer retaining working meanings over cosmetic renaming. Development-tool changes alone are not a reason to break the format. Documentation of a contradiction is useful evidence even when runtime verification is excluded.

## Code, documentation and verification

Keep specification and SDK versions independent. TypeScript uses `0.1.0-dev.0` initially; Python uses `0.1.0.dev0`. Preserve license scopes. Do not include credentials, machine paths, local caches, model weights, dependencies or build output in source distribution.

Use the actual commands in `sdk/README.md` and the language package metadata. Add dependencies only for a concrete requirement, review their primary documentation and license, and record reproducible versions/lockfiles when installing. No dependency installation was performed when preparing this starter.

At preparation time all build/test/engine execution is **not run**. During later development follow the user's current verification instructions. If checks are permitted, use focused tests for the changed behavior and actual risk; broaden only for a specific reason. If checks are excluded or unavailable, record that fact and continue authorized work. Do not impose a new testing or confirmation gate on the owner's authorized written-specification publication.

Keep the current normative specification, downloadable specification bundle and versioned song library visible from every repository landing page. Expose standalone scores, OSTFP projects and demo previews in the example index. Preserve published example bytes and identify their edition.

Ship the illustrated manual, API reference and runnable examples with each feature. Prefer small, reproducible figures from measured outputs and supply relative links, alt text and matching Japanese/English explanations. Check links and sample results. For internal changes record why existing figures still apply. Scope each SDK release before implementation and track remaining work separately.

Never convert authored expectations into measured observations. Distinguish implemented-unverified from verified and incomplete. Match claims to actual supported module/action/version combinations. A schema parser is not a complete semantic validator.

## Distribution and approval

For each independently usable unit, stage a candidate as soon as its scoped checks pass. Do not wait for unrelated streams. Include FEATURES.tsv with public API/ABI, OS evidence, actual host coverage and maturity for each feature. Separate independent packages, SDK exports and reference examples. Follow tools/release_units.py and docs/releases/APPROVAL.txt. Present version, full commit, exact assets and SHA-256 for explicit approval before publishing. A changed candidate requires new approval. After publication, verify public downloads and minimal consumers in clean environments. Retain active and approval-pending inputs. Record bytes reclaimed from disposable outputs.

## Completion and continuity

During an owner-authorized continuous development run, record the branch, verified commit, checks, blockers and next command at each milestone. Push the milestone to develop and verify the remote. After each authorized release, record the public evidence, select the next scope and start implementation or verification in the same session.

The permanent official repository for OSTF 6.0 and later versions is `https://github.com/yoh-nak/Open-Song-Timeline-Format`. After each meaningful development milestone, and before ending or interrupting a session when possible, update the progress records, commit the in-scope source and documentation on `develop`, push to `origin/develop`, and verify the remote branch contains the commit. Push work in progress with its actual verification and completion status. Exclude credentials, caches, temporary files and regenerable build output. Preserve existing Git history and never force-push.

Reserve `main` for official versions. Use Git tags and GitHub Releases for authorized formal releases. Routine development pushes do not authorize release tags, formal releases or repository visibility changes.

Every OSTF SDK chat must update the affected [SDK feature catalog](../../../sdk/features/README.md) entries and the owning `FEATURES.tsv` rows where maintained whenever implementation, verification or distribution status changes. Keep English, Japanese, Spanish and Simplified Chinese catalog pages aligned. Record verified platforms, host scope, limitations and evidence in the existing entries. `docs/PROGRESS.md` is a frozen historical log. Do not append to it or recreate its reader editions. Update `STATUS.json`, relevant spec decisions, SDK coverage and examples when applicable. Record what changed, what was actually run, what was not run, any concrete blocker, and the next actionable step. Include exact source paths and versions; do not invent a release, commit, test pass or compatibility result.

Keep project rules concise. Store detailed reasoning in the applicable specification or development document. Use `python tools/package_source.py --edition` to stage a source ZIP from the current Git commit and record both SDK versions. The original starter packaging command remains available without arguments. Staging and publication are separate operations.

Write a concrete use case and outcome for each new public API. Use figures selectively to explain musical behavior, such as note gates, tempo changes or audio samples. Keep signatures and return types in searchable text. For additions, behavioral changes, renames and removals, update affected language guides, parameter and error contracts, examples, indexes and migration notes in the same milestone. When a public declaration changes, regenerate the language guides and their illustrations using `tools/check_public_api_index.mjs TYPESCRIPT_JS PYTHON --write` (invokes `build_api_reference.py`). Check the result without `--write` and update the usage contract and applicable example.

For public API changes, classify each entry by the documents or interoperability contracts it handles in the illustrated ecosystem guide. Keep multi-area conversions visible from each relevant area.

In Japanese guides, keep public format and API names in English and describe what musicians exchange in natural Japanese. Introduce OSTF Lite with chord progressions, melodies and song sections. Use musical notation terms for actual notation displays.

In reader guides, label files and diagrams by purpose and extension. Give version numbers where they determine compatibility, migration, installation requirements or the identity of a specific release. In Japanese, call a song file a スコア and reserve 楽譜 for notation.

Maintain the English, Japanese, Spanish and Simplified Chinese reader editions together. Keep the language selector on the same document and link API names to the same declaration in every language. Treat translations as reading aids, preserve the published specification bytes, and label machine-assisted prose. Verify the localized links, diagrams, example code and API anchors whenever the source changes.
