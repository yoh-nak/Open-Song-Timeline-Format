# OSTF SDK 1.1.24

[![English](../../../../images/nav/lang-en.svg)](SDK-1.1.24.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.24.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.24.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.24.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-1.1.24.md)



SDK 1.1.24 is a compatible SDK release for OSTF 6.0.0. It retains the nine stable SDK 1.0 operations and the existing native ABI revisions.

The OSTFP preview verifies required assets before repacking and checks the new archive identity before native playback. Reference examples also verify relocated audio against the authorized crop and compare two independent host callback traces with one reference PCM.

The Python and TypeScript Notation previews cover closing measures and barlines, written repeats and alternate endings, D.C. and D.S. jumps with Fine and Coda, and note-level dynamics, articulations, hairpins, slurs, ornaments and pauses.

The previews also retain ordered grace notes at their anchors.

Windows x64 callback captures from two independent hosts matched all 48000 stereo Float32 frames before and after reopening. The captures establish sample equality for the tested device and route. Blocking and physical output on the second host remain unverified.

Distribution and native acceptance passed on Windows, Ubuntu and macOS at the tagged commit. All six public downloads matched their verified byte lengths and SHA-256 digests.

[GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.24) · [Distribution CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50171695083) · [Publication receipt](../../../../releases/receipts/SDK-1.1.24.json)

[Adoption guide](../SDK_ADOPTION.md) · [SDK scope](../../../../../sdk/SCOPE.json) · [SDK 1.1.23 publication receipt](../../../../releases/receipts/SDK-1.1.23.json)
