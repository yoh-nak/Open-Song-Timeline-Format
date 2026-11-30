<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-014.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)

[All entries](PROGRESS.md) · 1301–1302

<a id="rmsで小さな差を保持し候補版の配布範囲を確定"></a>
## Preserve quiet errors in RMS and freeze the SDK candidate

At d15fae7c the RMS of 33 full-scale differences followed by 34 one-step differences rounded down to 1.4036199695327995. Reversing the sample pairs gave a different verdict at a tolerance of 1.4036199695328. Both corrected SDKs returned 1.4036199695328022 in both orders, matching the independent integer and Decimal calculation. The installed test selection now includes the complete observation regression.

Verify SDK 0.11.0 as a candidate against the clean source commit. Compare installed package identities, capability declarations, both PCM examples and both audit directions on the three CI systems. Inspect the release source ZIP and its checksums. The next development milestone will use a remaining documented operation after the candidate contents are pinned.

`develop` · `d15fae7cbd2784ecee85140c40f5e756a5c8617b` · [SDK 0.11.0](releases/SDK-0.11.0.md) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="チャンネル数が違う録音の監査記録をsdk間で交換"></a>
## Exchange a channel-mismatch audit between SDKs

The installed Windows JavaScript and Python SDKs each produced an audit for a synthetic project with a 24-bit stereo take and a 16-bit mono reference. Each Validator checked the other SDK’s saved record, including the project pin and both recordings, and rejected six invalid input cases. No peak or RMS value was produced. The four illustrated guides now show the two frames and why a channel comparison stops.

CI for dedc7a76 caught three generated API pages pointing to the older test instead of the new runnable example. Regenerated the pages and their language editions. Next verify the clean distribution jobs and freeze the candidate with the existing recording-comparison scope.

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/en/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
