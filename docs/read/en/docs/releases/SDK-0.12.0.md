# OSTF SDK 0.12.0

[![English](../../../../images/nav/lang-en.svg)](SDK-0.12.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.12.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.12.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.12.0.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-0.12.0.md)



This SDK distribution includes a Node.js package, a Python wheel and a source archive. The published OSTF 6.0 specification remains the format baseline.

| Area | What developers can do |
|---|---|
| Scores and packages | Convert supported Lite and Core data, inspect vocal phonemes and MIDI, migrate supplied Core resources, and verify preserved project data. |
| `OSTF Tools` | Negotiate edit capabilities, validate proposals against the current project revision and refresh authorized views after a commit. Native reference evidence is recorded by adapter and operation. |
| DAW extensions | Read and exchange OSTF data in extensions of hosts with or without native OSTF support. The extension workflow distinguishes local file exchange from host-authorized edits. |
| Music generation | Generate local harmony and phrase candidates in TypeScript and Python, then review and adopt them through explicit project edits. |
| `Portable DSP` | Build the independent C++ runtime, run the standalone WAV/PCM tools, or integrate through the preview C ABI. Optional integrations include an adapter for local MCP tools. |
| Track freeze | Inspect and prepare the track-freeze draft data. The host supplies the audio render and controls its use, undo and restoration. |

See the [Overview](../../../../OVERVIEW.md), [SDK scope](../../../../../sdk/SCOPE.json), [installation guide](../../../../guides/en/start.md), and [API references](../../../../../sdk/reference/README.md). C++ and Rust SDK interfaces are previews. See [verification and limitations](../SDK_COVERAGE_PLAN.md) for the exact supported operations.
