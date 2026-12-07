<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-026.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-026.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-026.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-026.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)

[All entries](PROGRESS.md) · 2501–2501

<a id="ステレオトラックからモノラルbusへの経路をvisit編集で保持する"></a>
## Preserve a stereo track routed to a mono Bus in Visit edits

We routed a stereo track and a mono track to a mono detector Bus. The Windows JavaScript and Python hosts compared 110 frames from the same OSTFP using channel averaging and equal-power downmix. Save and Undo retained the channel widths and routing. A direct stereo connection to a mono detector port was rejected.
