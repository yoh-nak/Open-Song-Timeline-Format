<a id="ostf-60-開発憲章--development-charter"></a>
# OSTF 6.0 development charter

[![English](../../../../images/nav/lang-en.svg)](CHARTER.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/CHARTER.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/CHARTER.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/CHARTER.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../spec/6.0/CHARTER.md)



**Status: development charter and working proposal · Target: 6.0.0 · Starter: 0.1.0 · 2026-11-26**

<a id="現在の60候補を実装する際の参照順"></a>
## The current 6.0 candidates are implemented.

The form of preservation of the candidate is single core. `6.0.0` and the OSTFP Manifest, including the same version’s Score `2.0.0` It is targeted. When verifying the structure and meaning, refer to the following materials according to version and operation.

| Objective | See first. |
|---|---|
| 5.4 The rules and scope of the candidate in heritage. | [6.0 applicable standards of candidates.](NATIVE_MIGRATION_DRAFT.md#60候補の規範の適用順) |
| Core Manifest Active Document Edition. | [The transfer book.](../../../../../registry/native-migration-draft-1.json) |
| Create, distribute and off-line schemes. | [The skyscanner.](DRAFT_SCHEMA_BUNDLE.md) |
| Projects, losses and storage history to the old version | [Transition and compatibility.](COMPATIBILITY_AND_MIGRATION.md) |
| Proof of conformity and scope of application. | [Compatibility and version management.](CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠) · [The SDK range.](../../../../../sdk/SCOPE.json) |

The name space and role versions adopted in 6.0 are in the transition book. In the release preparation, the same package scheme is offline and the SDK verifies the environment that indicates the response. The lists of the first assignments shall be complied with at the time of official release.

<a id="1-このセットで開始すること"></a>
## Start with this set.

OSTF（**Open Song Timeline Format**) Standards, reference SDKs, and materials to grow and develop in parallel. 5.4 Save as a standard without changing the official distribution and implement SDKs that are actually handled. Specific problems arising from implementation are reflected in the 6.0 standard proposal.

This documentary is **6.0 Design materials for the development start.**and is. No official 6.0 data format, completed SDK or executed conformity certificate. 6.0.0 is a target standard version, and the existing `.ostf` The `version` It is not an instructions to change.

<a id="2-ユーザーの依頼から確定している目標"></a>
## Objectives determined by the user's request.

- Provides specific file formats that can start continuous development with Codex.
- 5.4 The meaning of music, production, production and exchange is treated as an inherited object.
- Configurate that you can track the standard change, SDK, manual, reference, and sample relationships.
- Differentiate performance, capacity declaration, unimplemented scope and implementation records.
- This starter does not build, test, schema verification, audio processing, and AI generation.

The development language priority, the composition of the repositories, and the 6.0 format change proposals were specificated in this set.**Initial implementation policy.**and is. It is not interpreted as that the user has individually identified the native ID, profile number, or non-compatible format changes.

<a id="3-初期の実装方針"></a>
## Initial implementation policy.

Starting with one workplace. `spec/` and `sdk/` to put it. Implement a common small processing in TypeScript/JavaScript and Python, sharing the same input and expected results. The SDK version is independent of the standard version. Standard and SDK public contracts are defined by the common product requirements. Product-indicated APIs and integrated codes are managed in each product.

The first implementation is aimed at the accurate existing format of 5.4. Download, retain original data, address references in the package and settle assets first and move to limited editing and Lite conversion. Not extending the problem solving only by implementation of 5.4 to changes in 6.0 format.

C++, Rust, DSP running, generating back-end, spacecraft drawing, and external format converters are independent extension stages. The language, UI, audio engine and slide configuration are determined by each host.

<a id="4-継承の意味"></a>
## Meaning of Heritage

The "heritage of all functions" is a development goal that does not delete or reinterpret any records of the meaning of data, owners, references, time, authorities, and losses in 5.4. This does not mean that the first SDK can run everything.

Loading, keeping, editing, drawing, sound rendering, and production are a different ability. Even with the data associating sound and note, the engine that performs a complete separation of mixed sound sources or independent pitch editing is not automatically obtained. It also distinguishes the stored sound, re-synthetic state, editing plan, and calculated reproduction results.

The 19th edition of the Schedule. [ARCHITECTURE.md](ARCHITECTURE.md) and [specification-plan.json](../../../../../registry/specification-plan.json) It is recorded individually.

<a id="5-60-で整理する論点"></a>
## 5.6 To resolve the issue.

| The argument. | Policy at the beginning. | Certainly specific things you need. |
|---|---|---|
| Regulation of documents. | It is the place of the legacy and the priority. | The original terms and the new terms. |
| Profile and dependence. | Identify the exact family/version combination. | Diagnosis, reading and writing. |
| The SDK contract. | The 17 entries points are assigned to the implementation range. | Real API, range of response, specific I/O |
| ID, reference and number. | Maintain the current meaning and record unclear implementation points. | Small reboot entries that show collision and accuracy loss. |
| Old version transfer. | Convert the direction and range as a clear transformation. | Conversion tables, loss reports, conservation of original data |
| Extended management | To maintain unknown information and to handle the necessary functions. | Name space, dependency, unknown time action project |
| 6.0 in native form. | Consider the need by implementation. | Non-compatible points, methods of transition, all the owners affecting |

Only moving to Codex, creating SDKs, and re-editing documents do not require non-compatible changes in the storage format. 6.0 What form changes will be issued? [DECISIONS.md](DECISIONS.md) and treat them.

<a id="6-最初に完成させる縦の実装範囲"></a>
## 6. the extent of implementation to be completed first.

1. 5.4 The archives are packed. `tools/bootstrap_baseline.py` We are moving to the reference directory.
2. Identify accurate 5.4 documents and packages and implement the download pathway that returns the original byte line and diagnosis.
3. Keeping uninterpreted information without leaving, and in non-edited travel, it creates a pathway that can return the original documents and assets.
4. Explore the relationship, numbers and dependencies within the implementation range and distinguish the composition and meaning diagnosis.
5. One limited editing connects to the range of changes, standard status, reference hash updates, and unrelated data preservation.
6. Implement a reduction that reports the rigorous development and loss of Lite and connects it to a common sample.

These are the future work units and not a list of functions running in this starter. In the future, the objects will be reduced to the same unit. If not implemented, clarify the situation.

<a id="7-成果物の関係"></a>
## Relationship of results.

Standard designs, Schema, SDKs, capabilities lists, samples, and API materials represent the same changes from different perspectives. When you find a shortness in SDK, first check if the standard rules already exist. If implementation fails, fix the SDK and make a change if it needs to add meaning.

The shortway that destroys data models, the API that exists only by name, the empty success value, and the successful display of the results that are not executed will not be completed. The completion of the document, the existence of implementation, and the confirmation of operation are recorded separately.

<a id="8-開発時に維持する境界"></a>
## 8 – The limit to maintain during development

- 5.4 does not change the archive, Schema ID, or the result record of the old version.
- Music data, model name, URI and prompt letters do not generate the host's execution permits.
- `.ostfp` Just read, don’t start getting plugins, models, arbitrary codes, and networks.
- The success of the old version is not expressed as the success of audio reproduction or full conversion.
- Formal decisions in 6.0 shall be declared subject to the new formal documents and transition records.

There is no new approval procedure here. The ordinary development decisions are recorded and progressed, respecting the user’s instructions and the authorities of the implementation environment.

<a id="9-次に読む資料"></a>
## Next articleThe following reading.

[ARCHITECTURE.md](ARCHITECTURE.md) Heritage and responsibility.[COMPATIBILITY_AND_MIGRATION.md](COMPATIBILITY_AND_MIGRATION.md) in the old version,[CONFORMANCE_AND_VERSIONING.md](CONFORMANCE_AND_VERSIONING.md) The scope and publicity,[DECISIONS.md](DECISIONS.md) It defines uncertain things.

5.4 This article is based on the standards of implementation. [SPECIFICATION.md](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SPECIFICATION.md)、[SDK_CONTRACT.md](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/SDK_CONTRACT.md)、[COMPLETE_MANUAL.md](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/COMPLETE_MANUAL.md) to see it. These links may not exist before the development.
