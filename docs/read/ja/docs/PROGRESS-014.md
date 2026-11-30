<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-014.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)

[記録一覧](PROGRESS.md) · 1301–1301

## チャンネル数が違う録音の監査記録をSDK間で交換

WindowsにインストールしたJavaScript・Python SDKで、24ビットのステレオと16ビットのモノラルを使うテスト用プロジェクトからそれぞれ監査記録を出力した。各Validatorは相手が保存した記録を読み、プロジェクトと両録音の識別情報を照合し、入力に問題のある6ケースも正しく拒否した。ピーク差・RMSの計算結果は生成していない。4言語のガイドに、2フレームの値から比較を中止する理由を読み取れる図を追加した。

dedc7a76の配布CIでは、新しい実行例を追加した3つの言語別APIページが以前のテストを指していたため、生成物の一致確認で停止した。APIページと各言語版を再生成した。次は修正後の配布CIを確認し、録音比較の範囲で候補版を固定する。

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/ja/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
