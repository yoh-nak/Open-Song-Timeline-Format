<a id="ostf-6-codex開始セット--作成報告"></a>
# Report on the initial OSTF 6 development kit

[![English](../../../images/nav/lang-en.svg)](STARTER_REPORT.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/STARTER_REPORT.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/STARTER_REPORT.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/STARTER_REPORT.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../STARTER_REPORT.md)



**Starter 0.1.0 · 2026-11-26 · Start for development**

<a id="完成した範囲"></a>
## The extent completed.

This set is a transition for the specifications of OSTF 6.0 and SDK in Codex to continue to develop. We created the original 5.4 distribution, 6.0 development draft, implementation order, small real source of TypeScript/Python, project instructions, initial and re-start prompt, and assistant tools.

6.0's official specifications, native 6.0 schemes, complete SDKs, publicly published GitHub repositories are not created. The target version is 6.0.0, and the SDK is 0.1.0-dev.0 (Python tables 0.1.0.dev0) independent.

<a id="同梱資料"></a>
## The same package.

| The item | The content |
|---|---|
| The standard. | 5.4.0 Official Distribution ZIP, the original 6,177,555 bytes |
| 5.4 in the | 89 files, current 19 schemes, all 44 schemes, Japanese 30 chapters, integrated manual, 13 current cases, old edition materials |
| The 6.0 design. | Charter, Architecture, Compatibility and Transition, Compatibility and Edition Management, 11 judgment records |
| Machine readable design index. | 19 Current Family's Accurate Scheme Identifier, Hash Edition, Hered Meaning and Judgment Candidate |
| SDK | TypeScript and Python’s bounded ByteSequence, byte identity, range copy, local diagnosis |
| The Fire Documentation | The API Reference and the 17 Concept API All Unimplemented and Stage Planning |
| Examples of use and verification materials. | Examples of use of two languages, common byte vector, unrun test for subsequent development |
| Codex for the documentation. | AGENTS.md, Windows Starting Steps, Start & Restart Prompt, Development Plan, Progress Records |
| Assistance Tools | Fixed 5.4 displays, source ZIP creation |

<a id="最初の実装"></a>
## The first implementation.

Prepare the standard package material with M0 and start with the 5.4 Core recording, keeping and writing with the M1 official specification. Go to OSTFP’s Manifest and Asset Maintenance, expanding to meaning testing, limited editing, Lite, and exchange. The necessary changes in 6.0 will be considered at the same time and adoption will be decided on the basis of the original standards and specific I/O.

Transition to a single-set line of letters 6.0, full-language, full-DSP, full-AI functional one-time completion declaration, uncertified Studio structure predicted conversion is not included in the plan. The name keeps the Open Song Timeline Format.

<a id="実行したことしていないこと"></a>
## What you did not do.

We read regular documents, created script and source, obtained byte identification information from the original ZIP and record files, made file lists, check-sams and distributed ZIPs. These are the processing of distribution.

Dependent package installation, SDK building, type testing, schema verification, unit integration test, use case execution, DSP, AI exchange service execution, studio integration, interoperability tests have not been conducted. The bootstrap tool is not running in this Start folder. The results that are not performed are not treated with success.

All the 17 concept APIs of SDK are not implemented. The current source is a small common basis of the original byte line's ownership, identity and range, and it is not a complete API that loads Core or OSTFP.

<a id="配布と保存"></a>
## Distribution and preservation.

Within the ZIP. `OSTF6_Codex_Starter/` There is one parent folder. To expand and make the folder containing AGENTS.md subject to Codex. The exact list of files and the number of items. [FILE_INDEX.md](../FILE_INDEX.md) It is in.

Standard 5.4 ZIP is packed as an external file, with the initial preparation of 89 internal files. `reference/ostf-5.4.0/` We are developing. Installed dependence or build output are not packed together. No maximum of 100 files are set on SDK development.

SHA256SUMS.txt excludes its own hash with the byte identification of the source contained in this distributed ZIP. When creating a new source distribution, it is re-generated with package_source.py.

Git’s initialization, remote connection, commit push, GitHub Releases, and npm/PyPI are not published. The original 5.4 previous repositories and OSTF Studio have not been changed.

<a id="利用先"></a>
## Use first.

The start:[START_HERE.ja.md](../START_HERE.ja.md)

The first instructions:[START_CODEX.ja.txt](../../../../prompts/START_CODEX.ja.txt)

The development plan:[DEVELOPMENT_PLAN.ja.md](DEVELOPMENT_PLAN.ja.md)

The progress:[STATUS.json](../../../../STATUS.json)and[SDK feature catalog](../../../../sdk/features/README.md)
