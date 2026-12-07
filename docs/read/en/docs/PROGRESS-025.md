<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-025.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-025.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-025.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-025.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)

[All entries](PROGRESS.md) · 2401–2403

<a id="検出入力のチャンネル数を接続前に確認する"></a>
## Check the detector channel count before binding

The new fixture connects a source declared stereo to a live CLAP mono detector. Windows verified that the Python and JavaScript reference clients refuse it before audio processing and that the offline verifier also rejects it. The valid 4,500-frame playback and saved-project comparisons passed.

<a id="複数のサイドチェーン接続から一つを編集する"></a>
## Edit one of several saved sidechain connections

Two instances of the same CLAP effect each had a saved detector connection. The Windows replay compared the TypeScript and Python results and verified that only the second connection changed. The disabled first connection retained its saved values. After reopening, its detector input was silent and its stereo output matched the dry input.

<a id="サイドチェーンの保存済みゲインを検証する"></a>
## Validate the saved sidechain gain

Both SDKs refuse to edit a saved connection with a nonnumeric or out-of-range gain. The reference replay covers those two malformed saved values alongside a valid edit.
