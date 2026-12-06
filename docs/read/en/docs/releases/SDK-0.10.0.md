# SDK 0.10.0 release candidate

[![English](../../../../images/nav/lang-en.svg)](SDK-0.10.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.10.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.10.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.10.0.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-0.10.0.md)



Use soft saturation to round transients in decoded mono or stereo audio. A host can check the serial-dsp-tanh offer and render its existing Portable DSP graph. With drive, ceiling and mix set to one, input amplitudes of +1 and −1 produce approximately +0.761594 and −0.761594.

`renderPortableDspSerial` · `render_portable_dsp_serial` · `serial-dsp-tanh`

The existing renderer accepts static settings for both supported Portable DSP editions. The error bound for tanh is absolute. For byte-for-byte reproduction, retain the rendered samples or identify and check the actual runtime. Automation and real-time device performance remain outside this capability. The C++ and Rust previews can verify a host-selected recording referenced in a standalone score.

[PCM](../../../../guides/en/audio.md#soft-saturation) · [API](../../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [JavaScript](../../../../../examples/sdk/render-tanh.mjs) · [Python](../../../../../examples/sdk/render-tanh.py) · [C++](../../../../../examples/sdk/check_recording.cpp) · [Rust](../../../../../sdk/rust/examples/check_recording.rs)
