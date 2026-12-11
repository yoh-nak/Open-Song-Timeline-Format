# OSTF SDK 0.15.0

[![English](../../../../images/nav/lang-en.svg)](SDK-0.15.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.15.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.15.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.15.0.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-0.15.0.md)



This SDK release uses the published OSTF 6.0.0 specification.

TypeScript and JavaScript can preview and stage supported finite MusicXML repeats against standalone Core using an explicit measure map. The shared fixture compares preview data and staged bytes with Python. Staging repeats into OSTFP remains available through Python.

The independent Portable DSP example can preview shelf processing and per-channel PCM peaks before export. Export can check the input WAV and processing configuration against the preview. The optional local MCP adapter uses the same processing path.

The distribution workflow compares the candidate with SDK 0.14.0. The SDK 1.0 stability declaration and independent DAW interoperability remain future work. Native document readers, Portable DSP C ABI and draft OSTF Tools integrations retain their documented preview scope.

[SDK scope](../../../../../sdk/SCOPE.json) · [Installation](../../../../guides/en/start.md) · [API reference](../../../../../sdk/reference/README.md) · [OSTF 6.0 specification](../../spec/6.0/SPECIFICATION.md) · [License policy](../../LICENSE-POLICY.md)
