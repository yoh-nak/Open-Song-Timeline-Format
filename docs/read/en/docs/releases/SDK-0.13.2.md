# OSTF SDK 0.13.2

[![English](../../../../images/nav/lang-en.svg)](SDK-0.13.2.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.13.2.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.13.2.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.13.2.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-0.13.2.md)



This maintenance release uses OSTF 6.0.0 and keeps the public JavaScript, TypeScript and Python entry points from SDK 0.13.1.

Compatibility checks report TypeScript declaration changes per exported name and entry point and check the defaults of public Python methods. The installed package tests also cover the nine proposed stability operations.

The optional Project Sync audit compares a host transaction journal with the trace and saved OSTFP files. The Windows reference host exercises the journal with native VST3. Independent DAW capture and the SDK 1.0 stability commitments remain future work.

C++ and Rust readers and draft OSTF Tools integrations remain previews.

[SDK scope](../../../../../sdk/SCOPE.json) · [Installation](../../../../guides/en/start.md) · [API reference](../../../../../sdk/reference/README.md) · [OSTF 6.0 specification](../../spec/6.0/SPECIFICATION.md) · [License policy](../../LICENSE-POLICY.md)
