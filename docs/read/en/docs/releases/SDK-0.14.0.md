# OSTF SDK 0.14.0

[![English](../../../../images/nav/lang-en.svg)](SDK-0.14.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.14.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.14.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.14.0.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-0.14.0.md)



This SDK release uses the published OSTF 6.0.0 specification.

Portable DSP adds low- and high-shelf design to the standalone C++ library and preview C ABI 1. The included Python examples process PCM WAV files and expose these operations through an optional local MCP adapter. Existing OSTFP serial graphs carry the resulting biquad coefficients.

Distribution checks compare the proposed stable TypeScript and Python operations with SDK 0.13.2, exercise minimum runtime candidates on Windows, Ubuntu and macOS, and check native ABI exports and capability IDs.

The SDK 1.0 stability declaration, independent DAW interoperability, and further format and adapter coverage remain future work. C++ and Rust document readers and draft OSTF Tools integrations remain previews.

[SDK scope](../../../../../sdk/SCOPE.json) · [Installation](../../../../guides/en/start.md) · [API reference](../../../../../sdk/reference/README.md) · [OSTF 6.0 specification](../../spec/6.0/SPECIFICATION.md) · [License policy](../../LICENSE-POLICY.md)
