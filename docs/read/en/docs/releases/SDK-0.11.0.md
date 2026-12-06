# SDK 0.11.0 release candidate

[![English](../../../../images/nav/lang-en.svg)](SDK-0.11.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.11.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.11.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.11.0.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-0.11.0.md)



Compare two recordings when a host needs to check whether an export still matches its reference. The JavaScript and Python SDKs can compare signed 16-bit and packed 24-bit PCM WAVE recordings, including a project-bound reference and a take supplied by the host. Check the wave-pcm-comparison capability before starting.

Peak error reports the largest sample difference. RMS also includes quiet differences after a loud passage. Both decoders put samples on one signed 24-bit integer scale. For RMS the SDK sums the squared differences exactly, then converts the sum to binary64, divides by the sample count, takes the square root and divides by 8,388,608. Reordering the same pairs of samples gives the same result.

Both inputs must agree on sample rate, channel count and selected frame count. For a stereo/mono mismatch the two SDKs can exchange a saved audit that identifies the evidence and explains why a numerical comparison was unavailable. The OSTF specification stays at 6.0.0. C++ and Rust retain their preview scopes.

[PCM](../../../../guides/en/audio.md#pcm-depth) · [JavaScript](../../../../../examples/sdk/pcm-depth/compare-project.mjs) · [Python](../../../../../examples/sdk/pcm-depth/compare-project.py) · [OSTFP](../../../../../examples/sdk/pcm-depth/reference-project.ostfp) · [API](../../sdk/API_REFERENCE.md)
