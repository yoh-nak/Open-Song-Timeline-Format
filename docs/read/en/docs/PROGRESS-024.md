<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-024.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-024.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-024.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-024.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)

[All entries](PROGRESS.md) · 2301–2301

<a id="portable-dspのcディレイをチャンネル別バッファで処理する"></a>
## Process the Portable DSP C delay with separate channel buffers

The C ABI adds per-channel delay input and output. The external C example uses distinct left and right signals and checks that two-frame delay history continues when switching away from and back to interleaved output. It also checks overlapping outputs and a mismatched channel count.
