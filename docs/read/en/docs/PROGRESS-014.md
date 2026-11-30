<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-014.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)

[All entries](PROGRESS.md) · 1301–1301

<a id="チャンネル数が違う録音の監査記録をsdk間で交換"></a>
## Exchange a channel-mismatch audit between SDKs

The installed Windows JavaScript and Python SDKs each produced an audit for a synthetic project with a 24-bit stereo take and a 16-bit mono reference. Each Validator checked the other SDK’s saved record, including the project pin and both recordings, and rejected six invalid input cases. No peak or RMS value was produced. The four illustrated guides now show the two frames and why a channel comparison stops.

CI for dedc7a76 caught three generated API pages pointing to the older test instead of the new runnable example. Regenerated the pages and their language editions. Next verify the clean distribution jobs and freeze the candidate with the existing recording-comparison scope.

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/en/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
