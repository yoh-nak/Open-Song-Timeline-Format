# Open Song Timeline Format (OSTF)

[![English](docs/images/nav/lang-en.svg)](README.md) [![日本語](docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](docs/images/nav/lang-es.svg)](docs/locales/es.md) [![简体中文](docs/images/nav/lang-zh.svg)](docs/locales/zh.md)

[![Support OSTF development on Buy Me a Coffee](docs/images/buy-me-a-coffee.svg)](https://buymeacoffee.com/yohsukenak) [![Contact & feedback](docs/images/contact-feedback.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/issues)

Open Song Timeline Format (OSTF) is an open standard for describing and exchanging song timelines, notes, harmony, lyrics, and performance and production information across DAWs and music tools. This is the official repository for the specification, schemas, SDKs, validation and conversion tools, and examples.

[![OSTF overview](docs/images/nav/overview-en.svg)](docs/OVERVIEW.md) [![Files & runtime](docs/images/nav/structure-en.svg)](docs/OVERVIEW.md#file-structure) [![SDK feature reference](docs/images/nav/features-en.svg)](sdk/features/README.md) [![API reference](docs/images/nav/api-en.svg)](sdk/reference/README.md) [![ABI reference](docs/images/nav/abi-en.svg)](sdk/abi/README.md) [![All documentation](docs/images/nav/library-en.svg)](docs/read/en/README.md)

## Specification and demo songs

[![Read OSTF 6.0.0](docs/images/nav/standard-en.svg)](docs/read/en/spec/6.0/SPECIFICATION.md) [![Reading guide](docs/images/nav/reading-en.svg)](docs/read/en/docs/SPECIFICATION.md) [![Specification ZIP](docs/images/nav/bundle-en.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/OSTF-6.0.0-specification.zip)

[![Songs & projects](docs/images/nav/songs-en.svg)](docs/read/en/examples/README.md) [![Listen to Daybreak](docs/images/nav/listen-en.svg)](examples/sdk/workshop/song/base.wav)

*A path into the chorus*

[![.ostf · A path into the chorus](docs/images/nav/scorefile-en.svg)](examples/6.0/a-path-into-the-chorus.ostf) [![.ostfp · A path into the chorus](docs/images/nav/projectfile-en.svg)](examples/6.0/a-path-into-the-chorus.ostfp)

**OSTF 6.0.0 and the TypeScript/JavaScript and Python SDKs 1.1.26 are available on GitHub Releases.**

[![Download](docs/images/nav/download-en.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.26) [![Release notes](docs/images/nav/notes-en.svg)](docs/read/en/docs/releases/SDK-1.1.26.md)

[Read the consonant before a note](docs/guides/en/score.md#phoneme-window)

Start by displaying a four-bar chord chart in your own project. [Choose a feature](docs/guides/en/start.md#choose)

[![Choose an SDK](docs/images/nav/choose-sdk-en.svg)](docs/OVERVIEW.md#choose-sdk) [![Install SDK](docs/images/nav/install-en.svg)](docs/guides/en/start.md) [![Build with AI](docs/images/nav/build-en.svg)](docs/guides/en/build.md)

## Illustrated guides

A composer sends four bars of Am, F, C and G. A singer records a take over them. An arranger in another city wants to try a bass fill only over the final G. Their apps can share the chord positions, the original take and the editable bar, so each musician can pick up the same song.

![Shared chords and vocal take across four bars, with only the bass in the fourth bar selected for a new fill.](docs/images/workflows/band-en.svg)

[![Send the chords](docs/images/nav/chords-en.svg)](docs/guides/en/score.md#lite) [![Rejoin at the same cue](docs/images/nav/cue-en.svg)](docs/guides/en/sessions.md#session) [![Ask AI for one part](docs/images/nav/arrange-en.svg)](docs/guides/en/sessions.md#arrange) [![Start a song from a brief](docs/images/nav/compose-en.svg)](docs/guides/en/sessions.md#compose)

[![Score & vocals](docs/images/nav/score-en.svg)](docs/guides/en/score.md) [![Sessions & AI](docs/images/nav/sessions-en.svg)](docs/guides/en/sessions.md) [![Audio editing](docs/images/nav/audio-en.svg)](docs/guides/en/audio.md) [![Listening lab](docs/images/nav/lab-en.svg)](docs/guides/en/workshop.md)

Compare the notes across a bar line with the notes that sound on a repeat in SDK 0.5.0.

[![SDK 0.2.0 · Read notes across a bar line](docs/images/nav/window-en.svg)](docs/guides/en/score.md#note-window) [![Second pass in the piano roll](docs/images/nav/repeat-en.svg)](docs/guides/en/score.md#visit-parts)

Questions, specification proposals, and bug reports are welcome in [GitHub Issues](https://github.com/yoh-nak/Open-Song-Timeline-Format/issues). Posts are public. English and Japanese are welcome.

## Development status

| Area | Current status |
|---|---|
| OSTF 6.0 specification | The published edition defines Core, project packaging and compatibility across 19 format families. [Edition and file versions](docs/OVERVIEW.md#edition-and-file-versions) |
| TypeScript and Python SDKs | SDK 1.1.26 provides Core and OSTFP reading, byte preservation, asset resolution, and scoped editing, saving and migration. The packages can be installed locally. |
| Validator and Converter | Both SDKs have development CLIs for validation, extraction, and migration of supported formats and document combinations. |
| OSTF Tools | The optional interoperability contract is in development. VST3 discovery was verified with a test module in a minimal Windows host. |

The specification and SDK versions are managed independently. Check the supported format, operation, and verification scope before relying on a draft format or API. [Project status](STATUS.json) · [Development and verification log](docs/read/en/docs/PROGRESS.md) · [SDK coverage](docs/read/en/docs/SDK_COVERAGE_PLAN.md)

## Specification and developer resources

Download `OSTF-6.0.0-specification.zip` and open `reference/index.html` to browse all schema fields, constraints and references offline. [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

Start with the [OSTF 6.0.0 specification](docs/read/en/spec/6.0/SPECIFICATION.md) for document versions, inherited requirements and the offline reading order.

- [OSTF 6.0 architecture and draft specification](docs/read/en/spec/6.0/ARCHITECTURE.md) · [Draft format and migration from 5.4](docs/read/en/spec/6.0/NATIVE_MIGRATION_DRAFT.md) · [Compatibility and conversion routes (Japanese)](docs/read/en/spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [Design decisions](docs/read/en/spec/6.0/DECISIONS.md)
- [SDK overview](docs/read/en/sdk/README.md) · [API reference](docs/read/en/sdk/API_REFERENCE.md) · [Developer guide (Japanese)](docs/read/en/sdk/DEVELOPER_GUIDE.ja.md) · [SDK examples](examples/sdk/)
- [Build OSTF DAWs and tools with AI coding assistants (Japanese)](docs/read/en/docs/AI_DEVELOPMENT_GUIDE.ja.md)
- [OSTF Tools interoperability draft (Japanese)](docs/read/en/spec/6.0/OSTF_TOOLS_DRAFT.ja.md)
- [OSTF 5.4.0 baseline](baseline/) · [Inherited schemas and reference index](docs/read/en/docs/SCHEMA_AND_DOCUMENTATION.md#comprehensive-inherited-materials)
- [Development plan (Japanese)](docs/read/en/docs/DEVELOPMENT_PLAN.ja.md) · [Repository instructions](docs/read/en/repository-instructions.md)

## Licenses

The specifications, schemas, and specification examples are under CC0 1.0. The SDKs and development tools are under MIT. See the [license policy](docs/read/en/LICENSE-POLICY.md) and [notices](docs/read/en/NOTICE.md) for file-level scope.
