# Open Song Timeline Format (OSTF)

[![English](docs/images/nav/lang-en.svg)](README.md) [![日本語](docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](docs/images/nav/lang-es.svg)](docs/locales/es.md) [![简体中文](docs/images/nav/lang-zh.svg)](docs/locales/zh.md)

[OSTF at a glance · Lite, Core, OSTFP and Tools](docs/OVERVIEW.md)

**[Illustrated API reference by language](sdk/reference/README.md)** · TypeScript / JavaScript / Python / C++ / Rust

Follow each pass of a repeated phrase, including its selected take and performed note lengths. [See the piano roll](docs/guides/en/score.md#visit-note-window)

## Specification and demo songs

**[Read OSTF 6.0.0](spec/6.0/SPECIFICATION.md)** · [Reading guide](docs/SPECIFICATION.md) · [Specification ZIP](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/OSTF-6.0.0-specification.zip) · [Songs & projects](examples/README.md) · [Listen to Daybreak](examples/sdk/workshop/song/base.wav)

[.ostf · A path into the chorus](examples/6.0/a-path-into-the-chorus.ostf) · [.ostfp · A path into the chorus](examples/6.0/a-path-into-the-chorus.ostfp)

**OSTF 6.0.0 and the TypeScript/JavaScript and Python SDKs 0.4.0 are available on GitHub Releases.**

[![Download](docs/images/nav/download-en.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.4.0) [![Release notes](docs/images/nav/notes-en.svg)](docs/releases/SDK-0.4.0.md)

[SDK 0.2.0 · Read notes across a bar line](docs/guides/en/score.md#note-window)

Open Song Timeline Format (OSTF) is an open standard for describing and exchanging song timelines, notes, harmony, lyrics, and performance and production information across DAWs and music tools. This is the official repository for the specification, schemas, SDKs, validation and conversion tools, and examples.

Start by displaying a four-bar chord chart in your own project. [Choose a feature](docs/guides/en/start.md#choose)

[![Install SDK](docs/images/nav/install-en.svg)](docs/guides/en/start.md) [![Build with AI](docs/images/nav/build-en.svg)](docs/guides/en/build.md)

## Illustrated guides

A composer sends four bars of Am, F, C and G. A singer records a take over them. An arranger in another city wants to try a bass fill only over the final G. Their apps can share the chord positions, the original take and the editable bar, so each musician can pick up the same song.

![Shared chords and vocal take across four bars, with only the bass in the fourth bar selected for a new fill.](docs/images/workflows/band-en.svg)

[Send the chords](docs/guides/en/score.md#lite) · [Rejoin at the same cue](docs/guides/en/sessions.md#session) · [Ask AI for one part](docs/guides/en/sessions.md#arrange) · [Start a song from a brief](docs/guides/en/sessions.md#compose)

[![Score & vocals](docs/images/nav/score-en.svg)](docs/guides/en/score.md) [![Sessions & AI](docs/images/nav/sessions-en.svg)](docs/guides/en/sessions.md) [![Audio editing](docs/images/nav/audio-en.svg)](docs/guides/en/audio.md) [![API reference](docs/images/nav/api-en.svg)](sdk/reference/README.md) [![Listening lab](docs/images/nav/lab-en.svg)](docs/guides/en/workshop.md)

[![Support OSTF development on Buy Me a Coffee](docs/images/buy-me-a-coffee.svg)](https://buymeacoffee.com/yohsukenak) [![Contact & feedback](docs/images/contact-feedback.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/issues)

Questions, specification proposals, and bug reports are welcome in [GitHub Issues](https://github.com/yoh-nak/Open-Song-Timeline-Format/issues). Posts are public. English and Japanese are welcome.

## Development status

| Area | Current status |
|---|---|
| OSTF 6.0 specification | Core 6.0.0, Manifest 2.0.0, inheritance across 19 format families and the offline schema catalog are defined in the published edition. |
| TypeScript and Python SDKs | SDK 0.4.0 provides Core and OSTFP reading, byte preservation, asset resolution, and scoped editing, saving and migration. The packages can be installed locally. |
| Validator and Converter | Both SDKs have development CLIs for validation, extraction, and migration of supported formats and document combinations. |
| OSTF Tools | The optional interoperability contract is in development. VST3 discovery was verified with a test module in a minimal Windows host. |

The specification and SDK versions are managed independently. Check the supported format, operation, and verification scope before relying on a draft format or API. [Project status](STATUS.json) · [Development and verification log](docs/PROGRESS.md) · [SDK coverage](docs/SDK_COVERAGE_PLAN.md)

## Specification and developer resources

Download `OSTF-6.0.0-specification.zip` and open `reference/index.html` to browse all schema fields, constraints and references offline. [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

Start with the [OSTF 6.0.0 specification](spec/6.0/SPECIFICATION.md) for document versions, inherited requirements and the offline reading order.

- [OSTF 6.0 architecture and draft specification](spec/6.0/ARCHITECTURE.md) · [Draft format and migration from 5.4](spec/6.0/NATIVE_MIGRATION_DRAFT.md) · [Compatibility and conversion routes (Japanese)](spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [Design decisions](spec/6.0/DECISIONS.md)
- [SDK overview](sdk/README.md) · [API reference](sdk/API_REFERENCE.md) · [Developer guide (Japanese)](sdk/DEVELOPER_GUIDE.ja.md) · [SDK examples](examples/sdk/)
- [Build OSTF DAWs and tools with AI coding assistants (Japanese)](docs/AI_DEVELOPMENT_GUIDE.ja.md)
- [OSTF Tools interoperability draft (Japanese)](spec/6.0/OSTF_TOOLS_DRAFT.ja.md)
- [OSTF 5.4.0 baseline](baseline/) · [Inherited schemas and reference index](docs/SCHEMA_AND_DOCUMENTATION.md#comprehensive-inherited-materials)
- [Development plan (Japanese)](docs/DEVELOPMENT_PLAN.ja.md) · [Repository instructions](AGENTS.md)

## Licenses

The specifications, schemas, and specification examples are under CC0 1.0. The SDKs and development tools are under MIT. See the [license policy](LICENSE-POLICY.md) and [notices](NOTICE.md) for file-level scope.
