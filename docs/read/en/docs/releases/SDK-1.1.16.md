# OSTF SDK 1.1.16

[![English](../../../../images/nav/lang-en.svg)](SDK-1.1.16.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.16.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.16.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.16.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-1.1.16.md)



SDK 1.1.16 is a compatible SDK release for OSTF 6.0.0. It carries forward the nine stable SDK 1.0 operations and the existing native ABI revisions.

Package C ABI 1 can identify saved retained audio candidates after verifying the associated OSTFP references. The report includes materialized outputs of the saved active Comp when its membership and mute flags agree. Preview still requires subject matching and decoder checks. Inactive Comps contribute no saved Regions.

On Windows, the Python Converter can write a new output on exFAT while preserving existing files. The JavaScript Converter reports when the destination needs hard-link support.

Preview features include editable standalone monophonic scores with rests and ties, and an independent C++ harmonic and percussive separation example for offline use.

Distribution and native acceptance passed on Windows, Ubuntu and macOS at the tagged commit. All seven public downloads matched their verified sizes and SHA-256 digests.

[GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.16) · [Distribution CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49821492190) · [Publication receipt](../../../../releases/receipts/SDK-1.1.16.json)

[Adoption guide](../SDK_ADOPTION.md) · [SDK scope](../../../../../sdk/SCOPE.json) · [API reference](../../sdk/API_REFERENCE.md) · [SDK 1.1.15 publication receipt](../../../../releases/receipts/SDK-1.1.15.json)
