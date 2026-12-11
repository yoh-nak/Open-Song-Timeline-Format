# Documentation directory

[![English](../../images/nav/lang-en.svg)](README.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/README.md) [![Español](../../images/nav/lang-es.svg)](../es/README.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/README.md)

## Start here

- [Getting started with OSTF development](START_HERE.ja.md)
- [Music Generation Engine proposal](../../MUSIC_GENERATION_ENGINE.md)
- [How OSTF fits together](../../OVERVIEW.md)
- [Open Song Timeline Format specifications](docs/SPECIFICATION.md)
- [OSTF SDK illustrated API reference](../../../sdk/reference/README.md)
- [OSTF AI connection and disconnection draft](spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)
- [OSTF interoperability for DAW extensions](spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

## Illustrated guides

- [Integrate a single audio operation](../../guides/en/audio.md)
- [Build a chord tool with Codex or Claude Code](../../guides/en/build.md)
- [Use OSTF in a DAW without OSTF integration](../../guides/en/external-ostf.md)
- [Exchange a chord chart or a vocal part](../../guides/en/score.md)
- [Build collaborative and AI music workflows](../../guides/en/sessions.md)
- [Install the OSTF SDK](../../guides/en/start.md)
- [How OSTF Tools works](../../guides/en/tools.md)
- [Hear it, then build it: an OSTF workshop](../../guides/en/workshop.md)

## Specification and compatibility

- [Pinned OSTF 5.4.0 baseline](baseline/README.md)
- [OSTF 6.0 architecture proposal](spec/6.0/ARCHITECTURE.md)
- [OSTF 6.0 development charter](spec/6.0/CHARTER.md)
- [Compatibility and migration](spec/6.0/COMPATIBILITY_AND_MIGRATION.md)
- [Conformance and versioning](spec/6.0/CONFORMANCE_AND_VERSIONING.md)
- [Design decisions and open questions](spec/6.0/DECISIONS.md)
- [Draft schemas and inheritance from 5.4](spec/6.0/DRAFT_SCHEMA_BUNDLE.md)
- [Inspection and conversion limits in the 6.0 draft](spec/6.0/INSPECTION_AND_CONVERSION.md)
- [Native migration contract draft](spec/6.0/NATIVE_MIGRATION_DRAFT.md)
- [OSTF Tools interoperability draft](spec/6.0/OSTF_TOOLS_DRAFT.ja.md)
- [OSTF Tools editing interoperability](spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
- [OSTF Tools parameter catalog](spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)
- [OSTF Tools project synchronization](spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)
- [Package reading and compatibility limits](spec/6.0/PACKAGE_READER_BOUNDARIES.md)
- [Open Song Timeline Format 6.0](spec/6.0/SPECIFICATION.md)
- [Track freeze and unfreeze](spec/6.0/TRACK_FREEZE_DRAFT.md)

## SDK manuals and API contracts

- [SDK coverage by operation](docs/SDK_COVERAGE_PLAN.md)
- [OSTF SDK functional API architecture](sdk/API_ARCHITECTURE.ja.md)
- [SDK operation contracts](sdk/API_REFERENCE.md)
- [SDK developer manual](sdk/DEVELOPER_GUIDE.ja.md)
- [Public SDK declarations](sdk/PUBLIC_API_INDEX.md)
- [OSTF SDK](sdk/README.md)
- [C++ SDK development preview](sdk/cpp/README.md)
- [Portable DSP for C++](sdk/portable-dsp/README.md)
- [OSTF SDK for Python](sdk/python/README.md)
- [Rust SDK preview](sdk/rust/README.md)
- [OSTF SDK for TypeScript and JavaScript](sdk/typescript/README.md)

## API reference by programming language

- [C++ · preview API](sdk/reference/cpp/README.md)
- [JavaScript API](sdk/reference/javascript/README.md)
- [Python API](sdk/reference/python/README.md)
- [Rust · preview API](sdk/reference/rust/README.md)
- [TypeScript API](sdk/reference/typescript/README.md)

## Songs and examples

- [Demo songs and example files](examples/README.md)
- [Rename a candidate OSTFP and reissue its evidence](examples/sdk/candidate-manifest-evidence.ja.md)
- [Split notes in a candidate OSTFP](examples/sdk/candidate-note-split.md)
- [Save host extensions in a candidate OSTFP](examples/sdk/candidate-production-host-extension.md)
- [Adopt a candidate in the draft format](examples/sdk/draft-adoption.md)
- [Project a standalone draft score to 5.4](examples/sdk/draft-core-baseline-projection.md)
- [Adopt an SDK-authored note candidate](examples/sdk/draft-note-candidate-adoption.md)
- [Inspect an Efficient Exchange 1.0.0 inventory request](examples/sdk/efficient-inventory-request.md)
- [Expand a Lite 1.0.0 song](examples/sdk/lite-expansion.md)
- [Diagnose an OSTF capture from a DAW](examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md)
- [MusicXML notation and playback fixture](examples/sdk/musicxml-playback/README.md)
- [Validate the Audio Model in an OSTFP project](examples/sdk/ostfp-audio-model.md)
- [Production attachments in OSTFP 1.4](examples/sdk/ostfp-production-attachment.md)
- [Update references after a title edit in OSTFP](examples/sdk/ostfp-title-rebinding.md)
- [Compare OSTF Tools edits in two hosts](examples/sdk/tools-editing/README.md)
- [Inspect draft track freeze declarations](examples/sdk/track-freeze/README.md)
- [Read OSTF and OSTFP validator diagnostics](examples/sdk/validator-diagnostics.ja.md)

## Development and releases

- [Repository development instructions](repository-instructions.md)
- [Change log](CHANGELOG.md)
- [Initial development kit file index](FILE_INDEX.md)
- [License scopes](LICENSE-POLICY.md)
- [Notices](NOTICE.md)
- [Build DAWs and OSTF Tools with coding assistants](docs/AI_DEVELOPMENT_GUIDE.ja.md)
- [Codex setup notes and sources](docs/CODEX_SETUP_NOTES.md)
- [OSTF 6.0 development plan](docs/DEVELOPMENT_PLAN.ja.md)
- [OSTF Tools multi-format plug-in operation design](docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)
- [Development and verification log](docs/PROGRESS.md)
- [OSTF releases and distribution policy](docs/RELEASE_POLICY.ja.md)
- [Maintain the specification and SDK together](docs/REPOSITORY_WORKFLOW.ja.md)
- [Maintaining schemas and documentation](docs/SCHEMA_AND_DOCUMENTATION.md)
- [Report on the initial OSTF 6 development kit](docs/STARTER_REPORT.md)
- [OSTF 6.0.0 · OSTF SDK 0.1.0](docs/releases/OSTF-6.0.0-SDK-0.1.0.md)
- [SDK 0.10.0 release candidate](docs/releases/SDK-0.10.0.md)
- [SDK 0.11.0 release candidate](docs/releases/SDK-0.11.0.md)
- [OSTF SDK 0.12.0](docs/releases/SDK-0.12.0.md)
- [OSTF SDK 0.13.0](docs/releases/SDK-0.13.0.md)
- [OSTF SDK 0.13.1](docs/releases/SDK-0.13.1.md)
- [OSTF SDK 0.13.2](docs/releases/SDK-0.13.2.md)
- [OSTF SDK 0.14.0](docs/releases/SDK-0.14.0.md)
- [OSTF SDK 0.15.0](docs/releases/SDK-0.15.0.md)
- [OSTF SDK 0.2.0](docs/releases/SDK-0.2.0.md)
- [OSTF SDK 0.3.0](docs/releases/SDK-0.3.0.md)
- [OSTF SDK 0.4.0](docs/releases/SDK-0.4.0.md)
- [OSTF SDK 0.5.0](docs/releases/SDK-0.5.0.md)
- [OSTF SDK 0.6.0](docs/releases/SDK-0.6.0.md)
- [OSTF SDK 0.7.0](docs/releases/SDK-0.7.0.md)
- [SDK 0.8.0 release candidate](docs/releases/SDK-0.8.0.md)
- [SDK 0.9.0 release candidate](docs/releases/SDK-0.9.0.md)
