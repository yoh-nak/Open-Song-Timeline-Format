# SDK 0.9.0 release candidate

[![English](../../../../images/nav/lang-en.svg)](SDK-0.9.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.9.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.9.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.9.0.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-0.9.0.md)



Use the existing serial DSP renderer to control peaks on decoded mono or stereo audio. Supply the graph rate and interleaved float64le frames. The graph selects drive, ceiling and the dry/wet mix; the caller receives the processed frames or the complete prefix before a numerical failure.

`renderPortableDspSerial` · `render_portable_dsp_serial` · `serial-dsp-hard-clip`

Existing calls and music files work with the same signatures and format versions. The additional capability covers fixed hard clipping in Portable DSP 1.0 and 1.1. Hosts can select it independently of the existing gain and delay offer. Automation, tanh saturation and real-time guarantees are outside this offer. C++ and Rust continue as previews.

[PCM](../../../../guides/en/audio.md#hard-clip) · [API](../../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [JavaScript](../../../../../examples/sdk/render-hard-clip.mjs) · [Python](../../../../../examples/sdk/render-hard-clip.py)
