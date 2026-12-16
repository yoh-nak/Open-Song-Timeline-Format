# OSTF SDK 1.1.15

[![English](../../../../images/nav/lang-en.svg)](SDK-1.1.15.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.15.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.15.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.15.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-1.1.15.md)



SDK 1.1.15 is a compatible patch for OSTF 6.0.0. It carries forward the nine stable SDK 1.0 operations, the OSTF schemas, and both native C ABI revisions.

Package C ABI 1 gains an optional preview entry point that verifies the reviewed archive SHA-256 and opens the same captured bytes in one call. A stale review permits exact archive preservation and blocks opening before ZIP parsing or asset checks.

C, Python and JavaScript distinguish a missing preset, a same-size hash mismatch, a stale review, a damaged ZIP, an unsupported Manifest declaration and a mismatch in the embedded Score. The diagnostic names the actual member and field. The embedded Score diagnostic can differ from that in the preceding C release.

Distribution and native acceptance passed on Windows, Ubuntu and macOS at the tagged commit. All seven public downloads matched their verified sizes and SHA-256 digests.

On Windows, the JavaScript CLI requires a destination filesystem that supports hard links for new output. The 1.1.15 package saved to NTFS. exFAT refused the link.

[GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.15) · [Distribution CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49766046306) · [Publication receipt](../../../../releases/receipts/SDK-1.1.15.json)

[Adoption guide](../SDK_ADOPTION.md) · [SDK scope](../../../../../sdk/SCOPE.json) · [API reference](../../sdk/API_REFERENCE.md) · [SDK 1.1.14 publication receipt](../../../../releases/receipts/SDK-1.1.14.json)
