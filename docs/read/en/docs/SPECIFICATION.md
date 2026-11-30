<a id="open-song-timeline-format--specification--規格案内"></a>
# Open Song Timeline Format specifications

[![English](../../../images/nav/lang-en.svg)](SPECIFICATION.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/SPECIFICATION.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/SPECIFICATION.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/SPECIFICATION.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../SPECIFICATION.md)



[Read the consonant before a note](../../../guides/en/score.md#phoneme-window) · [Read the lyrics for a selected vocal passage](../../../guides/en/score.md#lyric-window)

[Explore the OSTF ecosystem](../../../OVERVIEW.md)

**Current published edition · [OSTF 6.0.0](../spec/6.0/SPECIFICATION.md)**

OSTF 6.0 includes the changes adopted for this edition and the rules it carries forward from OSTF 5.4. [Changes in OSTF 6.0 and rules inherited from 5.4](../../../OVERVIEW.md#edition-and-file-versions)

Core Visit playback order and per-track pinned or silent choices follow published 6.0.0 decision D6-104 and the inherited Performance Plan rules. The SDK 0.5.0 example shows how the two passes of one song differ. [Standards and Playing Charts.](../../../guides/en/score.md#visit-parts)

| Task | Where to start |
|---|---|
| Read the standard | [OSTF 6.0.0](../spec/6.0/SPECIFICATION.md) covers adopted clauses, precedence of sources and guidance for implementers. |
| Browse every schema field offline | [Download the specification ZIP](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/OSTF-6.0.0-specification.zip), extract it and open `reference/index.html` to browse definitions and constraints. |
| Follow the inherited 5.4 rules | [Compatibility across 19 families](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [Integrated 5.4 manual](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/COMPLETE_MANUAL.md) · [Japanese manual](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/COMPLETE_MANUAL.ja.md) · [5.4 parameter index](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/PARAMETER_REFERENCE.md) |
| Open real music files | [Songs, projects and audio previews](../examples/README.md) |
| Implement with the SDK | [Language bindings](../sdk/README.md) · [Public APIs](../sdk/API_REFERENCE.md) · [Supported operations](SDK_COVERAGE_PLAN.md) |

For offline reading of the inherited chapters, extract the [pinned 5.4 distribution](../../../../baseline/OSTF_5.4.0_GitHub_Release.zip) and open its `docs/SPECIFICATION.md`. Apply the amendments listed in the 6.0.0 specification. The edition and the SDK follow independent version histories.

The original 5.4 ZIP contains the inherited chapters. The 6.0.0 specification describes structural and semantic changes. Consult the SDK coverage table for the operations available in each implementation.
