<a id="sdk-0110-release-candidate"></a>
# SDK 0.11.0リリース候補

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.11.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-0.11.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.11.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.11.0.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-0.11.0.md)



書き出した録音が基準音と一致するかを調べるための候補版です。JavaScript・Python SDKは、符号付き16ビットと3バイト詰め24ビットのPCM WAVEを比較でき、プロジェクトに収録した基準音とホストから渡されたテイクの組み合わせも扱います。ホストは事前にwave-pcm-comparisonの対応宣言を確認できます。

ピーク差は最も大きなサンプル差を示し、RMSには大音量の後に続く小さな差も反映されます。両方の入力を符号付き24ビットの共通目盛りに変換し、差の二乗を整数で正確に合計します。RMSは合計をbinary64に変換し、サンプル数で割った値の平方根を8,388,608で割って求めます。同じサンプル対の順序を変えても結果は一致します。

両入力のサンプルレート、チャンネル数、選択フレーム数をそろえて比較します。ステレオとモノラルが混在する場合、両SDKは録音の識別情報と数値比較を中止した理由を監査記録として交換できます。OSTF規格は6.0.0、C++・Rustはプレビューです。

[PCM](../../../../guides/ja/audio.md#pcm-depth) · [JavaScript](../../../../../examples/sdk/pcm-depth/compare-project.mjs) · [Python](../../../../../examples/sdk/pcm-depth/compare-project.py) · [OSTFP](../../../../../examples/sdk/pcm-depth/reference-project.ostfp) · [API](../../sdk/API_REFERENCE.md)
