# OSTF 6 Codex開始セット — 作成報告

[![English](images/nav/lang-en.svg)](read/en/docs/STARTER_REPORT.md) [![日本語](images/nav/lang-ja.svg)](read/ja/docs/STARTER_REPORT.md) [![Español](images/nav/lang-es.svg)](read/es/docs/STARTER_REPORT.md) [![简体中文](images/nav/lang-zh.svg)](read/zh/docs/STARTER_REPORT.md)

**Starter 0.1.0 · 2026-11-26 · 開発開始用**

## 完成した範囲

このセットは、CodexでOSTF 6.0の仕様とSDKを継続開発するための引き継ぎ一式です。元の5.4配布物、6.0の開発ドラフト、実装順序、TypeScript/Pythonの小さな実ソース、プロジェクト指示、初回・再開プロンプト、補助ツールを作成しました。

6.0の正式仕様、ネイティブ6.0スキーマ、完成SDK、公開済みGitHubリポジトリを作成した状態ではありません。目標版は6.0.0、SDKは独立した0.1.0-dev.0（Python表記0.1.0.dev0）です。

## 同梱資料

| 項目 | 内容 |
|---|---|
| 基準規格 | 5.4.0正式配布ZIP、元の6,177,555 bytesを保持 |
| 5.4の中身 | 89ファイル、現行19スキーマ・全44スキーマ、日本語30章、統合マニュアル、13現行例、旧版資料 |
| 6.0の設計 | 憲章、アーキテクチャ、互換性と移行、適合性と版管理、11件の判断記録 |
| 機械可読な設計索引 | 19現行ファミリーの正確なスキーマ識別子・ハッシュ・版・継承する意味・判断候補 |
| SDK | TypeScriptとPythonのbounded ByteSequence、バイト同一性、範囲コピー、ローカル診断 |
| API資料 | 雛形のAPIリファレンスと、17概念APIすべての未実装・段階別計画 |
| 使用例・確認用材料 | 2言語の使用例、共通のバイトベクトル、後続開発用の未実行テスト |
| Codex向け資料 | AGENTS.md、Windows開始手順、初回・再開プロンプト、開発計画、進捗記録 |
| 補助ツール | 固定した5.4の展開、ソースZIPの作成 |

## 最初の実装

M0で同梱基準資料を準備し、M1で正式仕様のある5.4 Coreの読み込み・保持・書き出しから始めます。OSTFPのManifestと素材保持まで進め、意味の検査・限定編集、Lite、交換へ拡張します。6.0の必要な変更は同時に検討し、元の規範と具体的な入出力を根拠に採否を決めます。

6.0という文字列へ一括置換する移行、全言語・全DSP・全AI機能の一度の完成宣言、未確認のStudio構造を推測した書き換えは計画に含めません。名称はOpen Song Timeline Formatを維持します。

## 実行したこと・していないこと

通常の資料読み取り、原稿・ソース作成、元ZIPと収録ファイルのバイト識別情報の取得、ファイル一覧・チェックサム・配布ZIPの作成を行いました。これらは配布物の作成処理です。

依存パッケージのインストール、SDKビルド、型検査、スキーマ検証、ユニット・統合テスト、使用例実行、DSP・AI・交換サービス実行、Studio統合、相互運用試験は行っていません。bootstrapツールもこの開始フォルダーでは未実行です。実行していない結果は成功扱いにしていません。

SDKの17概念APIはすべて未実装です。現在のソースは元バイト列の所有・同一性・範囲の小さい共通基盤で、CoreやOSTFPを読み込む完成APIではありません。

## 配布と保存

ZIP内には `OSTF6_Codex_Starter/` という親フォルダーが1つあります。展開し、AGENTS.mdが入っているフォルダーをCodexの対象にします。外側の正確なファイル一覧と件数は [FILE_INDEX.md](../FILE_INDEX.md) にあります。

基準の5.4 ZIPは外側の1ファイルとして同梱し、初回準備で内部の89ファイルを `reference/ostf-5.4.0/` に展開します。インストール済み依存関係やビルド出力は同梱しません。SDK開発のファイル数に100個の上限は設けません。

SHA256SUMS.txtは、この配布ZIPに収めたソースのバイト識別情報で、自分自身のハッシュを除外しています。新しいソース配布物を作るときはpackage_source.pyで生成し直します。

Gitの初期化、リモート接続、コミット・プッシュ、GitHub Releases、npm/PyPIへの公開は実施していません。元の5.4以前のリポジトリとOSTF Studioは変更していません。

## 利用先

開始：[START_HERE.ja.md](../START_HERE.ja.md)

初回指示：[START_CODEX.ja.txt](../prompts/START_CODEX.ja.txt)

開発計画：[DEVELOPMENT_PLAN.ja.md](DEVELOPMENT_PLAN.ja.md)

進捗：[STATUS.json](../STATUS.json)・[SDK機能カタログ](../sdk/features/README.ja.md)
