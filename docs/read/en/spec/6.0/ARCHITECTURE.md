<a id="ostf-60-アーキテクチャ案--architecture-proposal"></a>
# OSTF 6.0 architecture proposal

[![English](../../../../images/nav/lang-en.svg)](ARCHITECTURE.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/ARCHITECTURE.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/ARCHITECTURE.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/ARCHITECTURE.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../spec/6.0/ARCHITECTURE.md)



**Status: working proposal · No native 6.0 schema is issued by this starter**

<a id="1-日本語概要"></a>
## 1 Japanese Summary

5.4 The existing 19 schemes shall be fixed individually as an inheritance object. The 6.0 development divides file format, internal SDK models, real audio and generation engines, and application operating permits. The first SDK processes the existing 5.4 data and determines from implementation whether a new 6.0 storage format is needed.

This arrangement does not involve the transfer of music information to another owner. The rules that depend on the ownership, reference, time and hash of Core, Production, and each Companion shall be treated as the original version.

## 2. Layers and responsibility

| Layer | Responsibility | Initial work | Explicit boundary |
|---|---|---|---|
| Normative source and registry | Exact family/version identity, semantics, dependencies and change records | Index all 19 current schemas and adopted normative texts | A planned version is not an accepted native document version |
| Bytes and package I/O | Original bytes, immutable resource identity, bounded ZIP/member access | 5.4 `.ostf` and OSTFP 1.4 reading/preservation | Parsing does not trigger network, plugins, models or playback |
| Semantic adapters | ID/reference/time/ownership rules for supported exact families | Core, manifest and bounded Production/companion resolution | Unsupported required content remains visible and preserved |
| Project/edit model | Frozen project view, separately owned draft edits and atomic coherent result | One bounded edit after dependable read/preserve | Internal convenience objects do not silently become a new wire format |
| Optional operations | Lite conversion, expression interpretation, exchange, generation adapters, DSP execution | Add one declared action at a time | Input, plan, result and measured observation remain different records |
| Host integration | User/project authority, storage policy, execution environment, UI, playback and model/plugin availability | Adapter boundary and independent host requirements | A prompt or capability document cannot manufacture authority |

An implementation can use any internal class structure. The same observable meanings, versioned data and error categories must survive both language bindings. The baseline SDK contract is conceptual rather than a fixed ABI.

## 3. Nineteen current schema families

The following rows describe retained source meanings and draft 6.0 work. They are **not SDK support claims**. Schema URLs retain their identifier meaning; local resolution does not imply that each URL is publicly hosted. Links become available after baseline bootstrap.

| # | Current family | Baseline version | Exact source schema | Meaning retained | 6.0 development treatment |
|---:|---|---|---|---|---|
| 1 | Core Score | `5.4.0` | [ostf-5.4.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-5.4.0.schema.json) | Source timeline, harmony, MIDI/notes, lyrics/Voices, stable entities and existing extension ownership. | Keep existing owners/clocks. Decide a new discriminator only after an actual native change is specified. |
| 2 | Production Session | `0.7.0` | [ostf-production-session-0.7.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-production-session-0.7.schema.json) | Audio-source assets, regions, routing, devices, automation, Takes/Comps and explicit native/portable renderer selection. | Preserve device order and one selected renderer. No automatic engine or audio-interface implementation. |
| 3 | Distributed Session | `0.7` | [ostf-distributed-session-0.7.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-distributed-session-0.7.schema.json) | Session authority, revisions, performance commitments and established message/state semantics. | Transport and SDK adapters cannot replace session authority. New distributed version remains undecided. |
| 4 | OSTFP Manifest | `1.4.0` | [ostf-package-manifest-1.4.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-package-manifest-1.4.schema.json) | Exact family combinations, native document roles, member bytes and resource bindings. | Keep strict native ZIP member/path/binding rules for 5.4. Decide any new combination explicitly. |
| 5 | Plugin Context | `1.4.0` | [ostf-plugin-context-1.4.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-plugin-context-1.4.schema.json) | Plugin context and inherited supported mutation allowlists. | Do not broaden mutation permission through a new generic SDK operation. |
| 6 | Common primitives | `1.0.0` | [ostf-common-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-common-1.0.schema.json) | Shared types, stable identifiers and EntityRef domains core/model/notation/production/audio. | This is a schema resource, not a native profile document; do not add root discriminators. |
| 7 | Musical Model | `1.0.0` | [ostf-musical-model-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-musical-model-1.0.schema.json) | Independent musical entities and relationships to their Core owners. | Preserve current embedded placement; do not duplicate authoritative note owners. |
| 8 | Notation | `1.0.0` | [ostf-notation-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-notation-1.0.schema.json) | Rational notation time, voices, written/sounding relationships and links to performed music. | Do not reduce notation to MIDI ticks or claim engraving/OMR from parsing. |
| 9 | Interchange | `1.0.0` | [ostf-interchange-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-interchange-1.0.schema.json) | Conversion provenance, mappings and declared loss between exact representations. | Use actual existing report structures before proposing new migration metadata. |
| 10 | Audio Model | `1.0.0` | [ostf-audio-model-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-audio-model-1.0.schema.json) | Audio representations, acoustic objects and non-destructive edit-plan semantics. | Separate stored plan, executable editing, source isolation and actual render. |
| 11 | Special Tracks | `1.0.0` | [ostf-special-tracks-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-special-tracks-1.0.schema.json) | Lyric, vocal and chorus track references to canonical lyric/Voice owners. | Preserve canonical ownership and explicit 4.x projections; no duplicate lyric authority. |
| 12 | Generative Music | `1.1.0` | [ostf-generative-music-1.1.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-generative-music-1.1.schema.json) | Frozen requests, capabilities/offers, complete contexts, candidates, assessments and adoption history. | Include Expression/DSP in active music closure; preserve original request and history identities. |
| 13 | Generation Exchange | `1.1.0` | [ostf-generation-exchange-1.1.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-generation-exchange-1.1.schema.json) | Ten-operation job exchange with exact request/project artifacts, terminal states and cancellation rules. | A transport client is not a model. Candidate publication remains distinct from host adoption. |
| 14 | Musical Expression | `1.0.0` | [ostf-musical-expression-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-musical-expression-1.0.schema.json) | Declared vocabularies, scales/units, scoped curves, interpretation proposals and conflict handling. | Preserve proposal/adoption distinction and exact vocabulary meaning; no universal emotional measure. |
| 15 | Portable DSP | `1.0.0` | [ostf-portable-dsp-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-portable-dsp-1.0.schema.json) | Fifteen primitives, typed processing graphs, parameters, clock/state/reset, resources and numeric semantics. | Graph readers and processing engines have separate capabilities; reference engine is later work. |
| 16 | Reproducibility | `1.0.0` | [ostf-reproducibility-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-reproducibility-1.0.schema.json) | Artifact/environment/process descriptions, seven independent claim types and actual or not-run observations. | Keep declarations, expected fixtures and measurements distinct; avoid history/self-hash cycles. |
| 17 | Implementation Profile | `1.0.0` | [ostf-implementation-profile-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-implementation-profile-1.0.schema.json) | Seven primary modules, five extension modules, eight independent actions, exact versions and coherent offers. | Use bounded truthful claims; a scaffold or method name does not implement an action. |
| 18 | OSTF Lite | `1.0.0` | [ostf-lite-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-lite-1.0.schema.json) | Constrained input, exact Core expansion/defaults/IDs/time and explicit collapse loss. | Current Lite expands to Core 5.4.0; a 6.0 expansion target needs a separately identified rule. |
| 19 | Efficient Exchange | `1.0.0` | [ostf-efficient-exchange-1.0.schema.json](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/schema/ostf-efficient-exchange-1.0.schema.json) | Thirteen-operation inventory/chunk/fragment/delta/stage/commit protocol with stale-base and retry semantics. | Retain original inventory/proposal bytes and host atomicity; do not treat fragments as full projects. |

The five embedded native profiles (Musical Model, Notation, Interchange, Audio Model and Special Tracks) retain their actual embedded owners. Their Implementation Profile family names do not add a root `profile` field to those objects. Common is a shared schema resource. Distributed uses its exact existing `OSTF-Distributed-Session-0.7` identification; it is not rewritten into a generic profile/version pair for convenience.

## 4. Three identities stay separate

| Identity | What it identifies | Consequence |
|---|---|---|
| Entity identity | A particular note, lyric unit, clip, take, resource declaration or other owned entity | Equal values or identical bytes do not merge separate entities |
| Artifact identity | Exact original document, asset, request, inventory or ZIP bytes | Reformatting JSON or recompressing ZIP changes its byte identity |
| Musical-state identity | Complete active owners, descriptor identities and genuine resource closure under native snapshot rules | Expression/DSP changes can make a request stale even when the Score is unchanged |

A full project may retain generation, transfer and reproduction history. A native history-free musical snapshot includes actual Score, optional Production, active Expression/DSP and genuine musical resources, with native history removed under the existing projection rules. An inspection fragment is neither a full project nor a complete musical snapshot.

The SDK should model these views explicitly. It must not reuse an old archive digest for a newly packed equivalent project, and it must not treat history-only appends as musical changes where the native contract excludes them. Unknown required dependencies cannot be dropped to manufacture a complete snapshot.

## 5. Time and value representation

Retain Core integer ticks and PPQ, clip-local versus source-global coordinates, performance-plan visits, notation rational durations and audio sample frames. Conversions need explicit mappings and rounding policy where the source contract permits one. Do not normalize all clocks to floating-point seconds or one global 4/4 timeline.

Keep units and scales attached to expressive and DSP values. A normalized intent dimension is not automatically a velocity, gain or physical measurement. MIDI pitches, tuning, acoustic F0, displayed note spelling and written pitch need explicit conversion and scope. No single generic `pitch` property is introduced by this starter.

JSON Schema structural declarations remain only one part of the contract. Cross-document pins, closure, scope, frame metadata and state transitions require semantic logic. An error in one layer must not be disguised as a successful empty result in another.

## 6. Native package preservation

For OSTFP 1.4, retain the first uncompressed `mimetype` member with exact bytes `application/vnd.ostf-project+zip`, then `manifest.json`, with every later payload declared once. Resolve the active Score and all descriptor/resource bindings from their actual paths; conventional filenames are not authority.

A preservation operation retains untouched original bytes and opaque data. A deliberate rewrite creates new bytes and updates every affected native pin. Source archives and new results remain distinguishable. Required unknown semantics can prevent a faithful complete edit even if their bytes can be preserved.

A future package-version change must specify all native family combinations, member rules, resource roles and old-reader behavior. No new package version is chosen here.

## 7. SDK API organization

The 17 baseline conceptual entry points form five work groups:

| Group | Entry points | Implementation order |
|---|---|---|
| Project/capabilities | `openProject`, `describeCapabilities`, `selectOffer` | First bounded reading/preservation path, then precise claims |
| Inventory/inspection | `makeInventory`, `readBlobRange`, `readFragment` | After exact native resource and byte identity handling |
| Change transactions | `makeProposal`, `stageProposal`, `queryTransaction`, `commitProposal`, `discardProposal` | After coherent snapshots and scope rules |
| Conversion/interpretation | `expandLite`, `collapseToLite`, `interpretExpression` | Lite first; expression interpretation only for specified mappings |
| Engines/evidence | `renderPortableDsp`, `submitGeneration`, `recordObservation` | Separate optional modules with actual dependencies and honest records |

A TypeScript/Python package may expose only the operations it implements. Do not generate 17 success-returning placeholders. Equivalent observable semantics are the goal; identical method spelling or exception machinery is not required. Binding-specific state, async cancellation and error details must preserve the same outcomes.

## 8. Proposed source layout

The optional [OSTF Tools draft](OSTF_TOOLS_DRAFT.ja.md) uses the capability negotiation and change transaction boundaries above. Its first binding is VST3 component discovery. Host adoption and file conformance can advance independently.

Use `spec/6.0/` for authored decisions and new text, `registry/` for development metadata, `sdk/` for language implementations, and `reference/ostf-5.4.0/` only for generated read-only baseline extraction. Keep tests/examples tied to their declared source version. Do not edit generated baseline files to fix an SDK failure.

Independent package versions allow later SDK extraction into a separate repository. Nothing in this architecture requires a new remote repository, a separate account, a specific IDE or a rewrite of any consuming application.

## 9. First architecture decision checkpoint

After the first supported 5.4 read/preserve/edit slice exists, record concrete ambiguity or representational limitations in [DECISIONS.md](DECISIONS.md). For every proposed wire change, identify affected owners, exact old/new meanings, conversion direction, data that cannot be represented, required resources and the smallest useful example.

A rename or reorganized source folder is not sufficient evidence that the native format must change. If all needed improvements are implementation-only, retain valid 5.4 storage and record that conclusion explicitly while continuing the 6.0 development program.

## 10. Baseline sources

- [5.4 master specification](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SPECIFICATION.md)
- [SDK contract](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)
- [Package and migration](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PACKAGE_AND_MIGRATION.md)
- [Conformance](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/CONFORMANCE.md)
- [Machine-readable plan](../../../../../registry/specification-plan.json)
