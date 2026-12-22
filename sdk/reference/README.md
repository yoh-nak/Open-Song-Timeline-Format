# OSTF SDK illustrated API reference

[![English](../../docs/images/nav/lang-en.svg)](README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](README.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](README.zh.md)

[Choose an SDK for your app and try the C++ and Rust examples](../../docs/OVERVIEW.md#choose-sdk)

Choose a musical task or the programming language you use. Each entry explains when to use the API, what you get, and how to call it. The overview connects each operation to the part of OSTF it handles. [Overview](../../docs/OVERVIEW.md)

[Functional API groups and the SDK 1.0 plan](../../docs/read/en/sdk/API_ARCHITECTURE.ja.md)

<a id="lite-stable-scope"></a>

## OSTF Lite stable scope

The SDK 1.0 contract covers Lite 1.0.0 to Core 5.4.0 and documented Core-to-Lite and OSTFP-to-Lite exports in TypeScript, JavaScript and Python. Expansion keeps the input bytes, including legacy `.ostfl.json` files whose contents identify them as Lite. Moving from the expanded Core to Core 6.0 is a separate migration.

Before saving, read the result: `complete` has a candidate with no omissions, `partial` has a candidate with explicitly authorized omissions, and `rejected` has a report without a candidate. The stable contract covers these outcomes within the supported input subset. Compare musical data across SDKs and use each report to check its own bytes.

[Expansion contract](../API_REFERENCE.md#lite-expansion) · [Core result](../API_REFERENCE.md#core-to-lite-result) · [OSTFP result](../API_REFERENCE.md#ostfp-to-lite-result)

## Programming languages

| Language | Coverage |
|---|---|
| [TypeScript](../../docs/read/en/sdk/reference/typescript/README.md) | Public functions, classes, types, constants and the SQLite subpath. |
| [JavaScript](../../docs/read/en/sdk/reference/javascript/README.md) | ES module exports available at runtime. |
| [Python](../../docs/read/en/sdk/reference/python/README.md) | Names in `ostf_sdk.__all__` and members declared on public classes. |
| [C++](../../docs/read/en/sdk/reference/cpp/README.md) | Preview headers, including the optional VST3 discovery draft. |
| [Rust](../../docs/read/en/sdk/reference/rust/README.md) | Preview crate exports, re-exports and inherent methods. |

<a id="how-to-use-the-reference"></a>

## Find an API by task

| API | When to use |
|---|---|
| [read_core_note_window](../../docs/read/en/sdk/reference/python/score.md#read_core_note_window) | Find notes sounding in a selection |
| [read_core_visit_note_window](../../docs/read/en/sdk/reference/python/score.md#read_core_visit_note_window) | Find the take used on a repeat |
| [writeDraftCoreNoteSplits](../../docs/read/en/sdk/reference/typescript/tools.md#writedraftcorenotesplits) | Split one sustained note into two attacks and a rest |
| [writeDraftCoreNoteVelocities](../../docs/read/en/sdk/reference/javascript/tools.md#writedraftcorenotevelocities) | Change the accents on selected notes |
| [sample_expression_source_lane](../../docs/read/en/sdk/reference/python/audio.md#sample_expression_source_lane) | Sample an expression curve |
| [interpret_expression_velocity](../../docs/read/en/sdk/reference/python/audio.md#interpret_expression_velocity) | Use expression to propose a velocity |
| [ostfElapsedScoreSeconds](../../docs/read/en/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds) | Display the duration of two beats across a tempo change |
| [OstfHarmonySpan](../../docs/read/en/sdk/reference/cpp/archive.md#ostfharmonyspan) | Place chords on a timeline |
| [expand_lite](../../docs/read/en/sdk/reference/python/migrate.md#expand_lite) | Expand a compact Lite song into a score |
| [render_portable_dsp_serial](../../docs/read/en/sdk/reference/python/audio.md#render_portable_dsp_serial) | Apply supported gain and delay operations to PCM |

<a id="譜面の選択範囲を読む例"></a>

## What sounds in a selection?

Select ticks 360 to 600, excluding the endpoint, on a 480 PPQ piano roll. The melody starts before the selection and continues past it. The result retains its original start and length. The last rhythm event uses the percussion slot `brush` instead of a pitch.

![Melody and percussion overlapping the selected range](../../docs/images/workshop/core-note-window.svg)

[TypeScript](../../docs/read/en/sdk/reference/typescript/score.md#readcorenotewindow) · [JavaScript](../../docs/read/en/sdk/reference/javascript/score.md#readcorenotewindow) · [Python](../../docs/read/en/sdk/reference/python/score.md#read_core_note_window) · [Repeat with one track resting](../../docs/guides/en/score.md#visit-parts)

Names containing `Draft` or `Candidate` are the actual public identifiers. Check the operation contract for supported versions, limits and diagnostics.

[Operation contracts](../../docs/read/en/sdk/API_REFERENCE.md) · [Install the SDK](../../docs/guides/en/start.md) · [Coverage](../../docs/read/en/docs/SDK_COVERAGE_PLAN.md) · [Specification and fields](../../docs/read/en/docs/SPECIFICATION.md)
