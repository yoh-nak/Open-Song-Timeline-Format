<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-024.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-024.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-024.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-024.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)

[記録一覧](PROGRESS.md) · 2301–2301

## Portable DSPのCディレイをチャンネル別バッファで処理する

C ABIにチャンネル別のディレイ入出力を追加した。外部Cサンプルでは左右で異なる入力を使い、インターリーブ出力からチャンネル別出力に切り替えてから戻しても、2フレームの遅延履歴が続くことを照合した。重複する出力やチャンネル数の不一致も検証した。
