# OSTF SDK 1.1.9

[![English](../../../../images/nav/lang-en.svg)](SDK-1.1.9.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.9.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.9.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.9.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-1.1.9.md)



SDK 1.1.9 is a patch release for OSTF 6.0.0. It carries forward the nine stable SDK 1.0 operations and Package C ABI 1.

Package C reports missing or duplicate embedded members, malformed archives and version declarations, and a missing Production pin on a retained DSP render. The host can keep the original archive and read a separately verified Score where available.

The Python and JavaScript reference hosts reopen each other’s saved OSTFP after required preset recovery. The acceptance comparison checks exact saved and restored archives, preset and attachment identity, and the second edit across Windows, Ubuntu and macOS.

The tagged commit passed distribution and native acceptance on Windows, macOS and Ubuntu. All five downloads matched their recorded sizes and SHA-256 digests.

[GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.9) · [Distribution CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49662079058) · [Publication receipt](../../../../releases/receipts/SDK-1.1.9.json)

[SDK scope](../../../../../sdk/SCOPE.json) · [Adoption guide](../SDK_ADOPTION.md) · [API reference](../../../../../sdk/reference/README.md)
