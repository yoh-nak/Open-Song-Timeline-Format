# OSTF SDK 0.13.0

[![English](../../../../images/nav/lang-en.svg)](SDK-0.13.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.13.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.13.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.13.0.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-0.13.0.md)



This SDK edition targets the published OSTF 6.0 specification. The distribution comprises a Node.js package, a Python wheel and an edition source archive.

| Area | Scope |
| --- | --- |
| Public interfaces | Eight functional entry points expose the existing JavaScript, TypeScript and Python APIs. Existing root imports remain available. |
| MusicXML | JavaScript and Python preview and stage a supported opening tempo. Python stages repeat playback for Core and OSTFP with an explicit measure map. Conversion reports identify omitted information. |
| OSTF Tools | Project Sync keeps authorized views current after an edit. The draft reference hosts exercise discovery, connection, edit approval, save, reopen and Undo. |
| Portable DSP | The standalone runtime, C API and examples serve audio applications without OSTF project support. Native adapters are scoped by their documented preview coverage. |
| Native readers | C++ and Rust remain previews. Their package and fixture checks cover the operations listed in the SDK scope. |

See the [installation guide](../../../../guides/en/start.md), [SDK scope](../../../../../sdk/SCOPE.json), [API references](../../../../../sdk/reference/README.md), and [compatibility and coverage](../SDK_COVERAGE_PLAN.md). The [format specification](../../spec/6.0/SPECIFICATION.md) and [schema reference](../../../../OVERVIEW.md) describe what applications exchange. Review [licensing](../../../../../LICENSE) and the [TypeScript third-party notices](../../../../../sdk/typescript/THIRD-PARTY-NOTICES) for redistribution.

The next development cycle will continue independent DAW acceptance and the review of preview APIs for SDK 1.0. Formal publication of this SDK edition requires the release commit's distribution checks.
