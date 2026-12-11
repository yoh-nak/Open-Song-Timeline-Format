# OSTF SDK 0.13.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.13.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-0.13.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.13.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.13.0.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-0.13.0.md)



公開済みOSTF 6.0を対象とするSDKです。Node.jsパッケージ、Python wheel、版のソースアーカイブを配布します。

| 分野 | 適用範囲 |
| --- | --- |
| 公開インターフェース | 8つの機能別入口から既存のJavaScript、TypeScript、Python APIを利用できます。従来のルートからのインポートも使えます。 |
| MusicXML | JavaScriptとPythonで対応範囲の冒頭テンポをプレビューし、取り込み候補を作れます。Pythonでは明示した小節対応表を使い、CoreとOSTFPの反復再生を準備できます。変換報告に省略した情報を記します。 |
| OSTFツール | Project Syncは編集後に許可済みビューを更新します。草案の参照ホストで発見、接続、編集承認、保存、再読込、Undoを試験します。 |
| 携帯 DSP | 独立ランタイム、C API、サンプルはOSTFプロジェクトを扱わない音声アプリでも使えます。ネイティブアダプターは資料に記した範囲のプレビューです。 |
| ネイティブ読み取り | C++とRustはプレビューです。パッケージとフィクスチャの試験は、SDK対応範囲に記載した操作を対象にします。 |

参照先 [インストールガイド](../../../../guides/ja/start.md), [SDK 範囲](../../../../../sdk/SCOPE.json), [APIリファレンス](../../../../../sdk/reference/README.ja.md)そして、 [互換性と対応範囲](../SDK_COVERAGE_PLAN.md)に入ります。 [形式仕様](../../spec/6.0/SPECIFICATION.md) そして、 [スキーマリファレンス](../../../../OVERVIEW.ja.md) でアプリ間でやり取りするデータを説明します。再配布にあたっては [licensing](../../../../../LICENSE) そして、The [TypeScriptの第三者ライセンス表示](../../../../../sdk/typescript/THIRD-PARTY-NOTICES) を参照してください。

次期の開発では独立DAWの受入試験とSDK 1.0に向けたプレビューAPIの評価を続けます。この版の正式公開には公開対象コミットの配布検証が必要です。
