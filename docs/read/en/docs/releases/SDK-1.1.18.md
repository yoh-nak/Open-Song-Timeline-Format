# OSTF SDK 1.1.18

[![English](../../../../images/nav/lang-en.svg)](SDK-1.1.18.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.18.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.18.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.18.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-1.1.18.md)



SDK 1.1.18 is a release candidate for OSTF 6.0.0. The nine stable SDK 1.0 operations and existing native ABI revisions carry forward.

When opening an OSTFP, the C, Python and JavaScript readers report the asset ID and Manifest location for invalid authorization declarations, duplicate or conflicting IDs and malformed SHA-256 values. Valid digest mismatches and missing required assets retain distinct diagnoses. A host can repeat its readiness check after reviewing a corrected archive and providing the required bytes.

Windows acceptance compared eight invalid declarations, four optional preset states and a mixed recovery sequence. It verified exact archive and Score preservation, rejection of a stale archive identity, and rejection of invalid digests by the existing C client.

Publication requires distribution and compatibility results from the exact candidate commit on Windows, Ubuntu and macOS.

[Adoption guide](../SDK_ADOPTION.md) · [SDK scope](../../../../../sdk/SCOPE.json) · [API reference](../../sdk/API_REFERENCE.md) · [SDK 1.1.17 publication receipt](../../../../releases/receipts/SDK-1.1.17.json)
