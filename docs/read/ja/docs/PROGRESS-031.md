<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-031.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-031.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-031.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-031.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)

[記録一覧](PROGRESS.md) · 3001–3007

## SDK 0.15.0を正式公開

同じコミットのWindows・Ubuntu・macOSの配布検証を完了し、npm、Python wheel、ソースZIP、検証報告、SHA-256一覧を公開した。5点をGitHub Releasesから再取得し、公開前のバイト列と照合した。規格はOSTF 6.0.0。

[公開照合記録](../../../releases/receipts/SDK-0.15.0.json) · [GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.15.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48741472230)

## SDK 0.15.0の公開判定

SDK 0.15.0の対象は、単体CoreへのMusicXML有限反復の取り込みと、Portable DSPのWAV処理例です。規格はOSTF 6.0.0。SDK 0.14.0を基準に、候補コミットの配布物と動作をWindows・Ubuntu・macOSで照合します。

## TypeScriptとJavaScriptで単体CoreにMusicXMLの反復を取り込む

MusicXMLの有限反復を、小節対応で既存のCore 6.0.0の再生順に落とし込む。TypeScriptとJavaScriptのConversionにプレビューと保存候補のAPIを追加し、Pythonの既存例とプレビューおよび候補バイトが一致した。整理済みの安定化候補９操作の範囲は維持した。

[小節対応と使用例](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

## SDK 1.0に向けて配布物と最低ランタイムを照合

ローカルで作成したSDK 0.14.0のnpmとwheelをWindows上のNode.js 22.0.0・Python 3.11.0で再確認し、９操作が通過した。ソースZIPの検証にはSDK対応表・npmロックファイル・パッケージの版の照合を追加した。正式候補は候補自身のコミットと３環境で検証する。

[SDK 1.0候補の公開判定](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

## SDK 1.0の安定化候補を言語別の対応表に掲載

安定化候補９操作の入力条件とTypeScript／JavaScript・Pythonの公開APIを対応表に記載した。４言語版にある32件のAPIリンクと操作を機械可読の対応範囲と照合する。公開SDK 0.14.0で確認した内容と、1.0候補の配布物で再確認する条件を記載した。

[SDK 1.0の安定化候補一覧](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

## 安定API候補の差分を配布検証で確認

TypeScriptの公開宣言やPythonの呼び出し形式が変わった場合に、操作・公開名・変更前後のハッシュ・互換性の根拠を照合する。SDK 0.14.0の公開検証記録と開発中の比較レポートは差分なしで通過した。試験では未確認・重複・古い差分の記録を拒否した。

## SDK 0.14.0を互換性検証の基準に採用

公開SDK 0.14.0のnpm・wheelを受領記録と照合し、Windowsで再ビルドした配布物と比較した。安定化候補9項目のTypeScript宣言とPython呼び出し形式は一致した。公開ソースからビルドしたCクライアントも、作業中のABI 1ライブラリに差し替えて同じ結果になった。

[SDK 0.14.0の公開検証報告](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.14.0/SDK-0.14.0-verification.json)
