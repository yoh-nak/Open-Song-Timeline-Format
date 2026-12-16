# OSTF SDK 1.1.19

[![English](../../../../images/nav/lang-en.svg)](SDK-1.1.19.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.19.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.19.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.19.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-1.1.19.md)



SDK 1.1.19 is a release candidate for OSTF 6.0.0. The nine stable SDK 1.0 operations and existing native ABI revisions carry forward.

The OSTFP receiving examples check delivery of saved native state and retained audio separately. A reported state restoration failure can enable delivery of the reviewed WAV. The CLAP example checks static native gain in saved device order, matches reviewed external presets to individual devices and compares an independent host's WAV to the expected project placement.

The native compressor reuses its gain below the detector floor. Windows reference tests confirmed matching PCM on the common stereo fixture before and after the change, with separate callback timing measurements.

Publication requires distribution and compatibility results from the exact candidate commit on Windows, Ubuntu and macOS.

[Adoption guide](../SDK_ADOPTION.md) · [SDK scope](../../../../../sdk/SCOPE.json) · [API reference](../../sdk/API_REFERENCE.md) · [SDK 1.1.18 publication receipt](../../../../releases/receipts/SDK-1.1.18.json)
