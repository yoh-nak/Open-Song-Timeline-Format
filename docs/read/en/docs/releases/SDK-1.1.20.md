# OSTF SDK 1.1.20

[![English](../../../../images/nav/lang-en.svg)](SDK-1.1.20.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.20.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.20.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.20.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-1.1.20.md)



SDK 1.1.20 is a compatible SDK release for OSTF 6.0.0. It carries forward the nine stable SDK 1.0 operations and the existing native ABI revisions.

Reference hosts reopen an OSTFP after explicitly authorizing a required external preset. The CLAP offline test uses the same archive on Linux, macOS and Windows. The macOS AU reference verifies restored state and PCM at 44.1 and 48 kHz. The Windows VST3 examples cover archive reopening and independent-host output.

Two Windows WASAPI hosts produced matching CLAP callback PCM on the reviewed route. The second also matched process output and volume-adjusted digital endpoint PCM. The tests leave wait attribution, analog output and other real-time environments unverified.

The standalone Portable DSP WAV example applies up to eight fixed parametric EQ bands. The preview covers mono and stereo PCM16 and PCM24.

Distribution and native acceptance passed on Windows, Ubuntu and macOS at the tagged commit. All nine public downloads matched their verified sizes and SHA-256 digests.

[GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.20) · [Distribution CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49936672818) · [Publication receipt](../../../../releases/receipts/SDK-1.1.20.json) · [External asset acceptance evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-external-asset-acceptance.json) · [Offline preset recovery fixtures](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-offline-preset-acceptance.zip)

[Adoption guide](../SDK_ADOPTION.md) · [SDK scope](../../../../../sdk/SCOPE.json) · [API reference](../../sdk/API_REFERENCE.md) · [SDK 1.1.19 publication receipt](../../../../releases/receipts/SDK-1.1.19.json)
