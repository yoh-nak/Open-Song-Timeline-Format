# Open Song Timeline Format (OSTF)

[![English](docs/images/nav/lang-en.svg)](README.md) [![日本語](docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](docs/images/nav/lang-es.svg)](docs/locales/es.md) [![简体中文](docs/images/nav/lang-zh.svg)](docs/locales/zh.md)

[![Buy Me a Coffeeで開発を支援する](docs/images/buy-me-a-coffee.svg)](https://buymeacoffee.com/yohsukenak) [![お問い合わせ・提案](docs/images/nav/contact-ja.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/issues)

Open Song Timeline Format（OSTF）は、楽曲のタイムライン、ノート、和声、歌詞、演奏・制作情報を記述し、DAWや音楽ツールの間で交換するためのオープン規格です。この公式リポジトリで、OSTFの仕様、スキーマ、SDK、検証・変換ツール、使用例を管理しています。

[![OSTFの全体像](docs/images/nav/overview-ja.svg)](docs/OVERVIEW.ja.md) [![ファイル構造と実行](docs/images/nav/structure-ja.svg)](docs/OVERVIEW.ja.md#file-structure) [![SDK機能カタログと対応状況](docs/images/nav/features-ja.svg)](sdk/features/README.ja.md) [![APIリファレンス](docs/images/nav/api-ja.svg)](sdk/reference/README.ja.md) [![ABIリファレンス](docs/images/nav/abi-ja.svg)](sdk/abi/README.ja.md) [![資料一覧](docs/images/nav/library-ja.svg)](docs/read/ja/README.md)

**コード進行とメロディー（OSTF Lite）** をアプリ間で共有できます。Aメロ・サビなどのセクション名と小節数も記録できます。 [コード進行のサンプル（.ostfl）](examples/sdk/four-bars.ostfl)

## 正式規格とデモ曲

[![OSTF 6.0.0 規格本文](docs/images/nav/standard-ja.svg)](docs/read/ja/spec/6.0/SPECIFICATION.md) [![規格の読み方](docs/images/nav/reading-ja.svg)](docs/read/ja/docs/SPECIFICATION.md) [![規格書一式（ZIP）](docs/images/nav/bundle-ja.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/OSTF-6.0.0-specification.zip)

[![楽曲・プロジェクトの一覧](docs/images/nav/songs-ja.svg)](docs/read/ja/examples/README.md) [![Daybreakを試聴](docs/images/nav/listen-ja.svg)](examples/sdk/workshop/song/base.wav)

*A path into the chorus*

[![スコア · .ostf（A path into the chorus）](docs/images/nav/scorefile-ja.svg)](examples/6.0/a-path-into-the-chorus.ostf) [![プロジェクト · .ostfp（A path into the chorus）](docs/images/nav/projectfile-ja.svg)](examples/6.0/a-path-into-the-chorus.ostfp)

**OSTF 6.0.0規格とTypeScript／JavaScript・Python SDK 1.1.26を正式公開しました。**

[![ダウンロード](docs/images/nav/download-ja.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.26) [![リリースノート](docs/images/nav/notes-ja.svg)](docs/read/ja/docs/releases/SDK-1.1.26.md)

[ノートより先に始まる子音を読む](docs/guides/ja/score.md#phoneme-window)

初めて使う方は、4小節のコード進行を表示するところから始められます。 [目的別に選ぶ](docs/guides/ja/start.md#choose)

[![SDKの選び方](docs/images/nav/choose-sdk-ja.svg)](docs/OVERVIEW.ja.md#choose-sdk) [![SDKを入れる](docs/images/nav/install-ja.svg)](docs/guides/ja/start.md) [![AIで開発](docs/images/nav/build-ja.svg)](docs/guides/ja/build.md)

## 目的別の図解マニュアル

作曲者は Am・F・C・G の4小節を送り、歌手はその上に声を重ねます。別の街の編曲者が試したいのは、最後のGに入るベースのフィルだけ。3人が別のアプリを使っていても、コードの位置、元の歌のテイク、変更する小節を共有できれば、同じ曲の続きを作れます。

![4小節のコードと歌のテイクを共有し、ベースだけ第4小節を選んで別案を試す制作例。](docs/images/workflows/band-ja.svg)

[![コード進行を渡す](docs/images/nav/chords-ja.svg)](docs/guides/ja/score.md#lite) [![遠隔で同じ位置に戻る](docs/images/nav/cue-ja.svg)](docs/guides/ja/sessions.md#session) [![AIに1パートを頼む](docs/images/nav/arrange-ja.svg)](docs/guides/ja/sessions.md#arrange) [![一言から全曲案を作る](docs/images/nav/compose-ja.svg)](docs/guides/ja/sessions.md#compose)

[![ノート・歌声](docs/images/nav/score-ja.svg)](docs/guides/ja/score.md) [![セッション・AI](docs/images/nav/sessions-ja.svg)](docs/guides/ja/sessions.md) [![音声編集](docs/images/nav/audio-ja.svg)](docs/guides/ja/audio.md) [![音で試す](docs/images/nav/lab-ja.svg)](docs/guides/ja/workshop.md)

小節線をまたぐノートの例と、SDK 0.5.0で反復時の伴奏を休ませる例をピアノロールで比較できます。

[![SDK 0.2.0 · 小節線をまたぐ選択範囲のノートを読む](docs/images/nav/window-ja.svg)](docs/guides/ja/score.md#note-window) [![2回目の演奏をピアノロールで見る](docs/images/nav/repeat-ja.svg)](docs/guides/ja/score.md#visit-parts)

お問い合わせはGitHub Issuesで受け付けています。投稿は公開されます。日本語・英語のどちらでも投稿できます。

## 開発状況

| 対象 | 現在の状況 |
|---|---|
| OSTF 6.0規格 | 正式版はCore、プロジェクトの梱包、19系列の形式との互換性を定めています。 [6.0で変わった点とファイル内の版番号](docs/OVERVIEW.ja.md#edition-and-file-versions) |
| TypeScript / Python SDK | SDK 1.1.26でCoreとOSTFPの読込・原本保持、素材解決、対応範囲を限定した編集・保存・移行を提供します。配布物はローカルで導入できます。 |
| Validator / Converter | 両言語のCLIで、対応する形式と構成の検証・抽出・移行を開発しています。 |
| OSTF Tools | DAWとツール間の任意の相互運用契約を策定中です。最小Windowsホストと試験用モジュールでVST3の発見を検証済みです。 |

規格とSDKは独立したバージョンで管理します。試作形式・APIを利用する際は、対応する版、操作、検証範囲を確認してください。 [開発状況](STATUS.json) · [検証・進捗記録](docs/read/ja/docs/PROGRESS.md) · [SDK対応範囲](docs/read/ja/docs/SDK_COVERAGE_PLAN.md)

## 仕様・開発者資料

各項目・制約・スキーマ間の参照を調べるには、規格ZIP `OSTF-6.0.0-specification.zip` を展開して `reference/index.html` を開いてください。 [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

[OSTF 6.0.0規格本文](docs/read/ja/spec/6.0/SPECIFICATION.md)から、対応する文書版、5.4からの継承条項、オフライン資料を確認できます。

- [OSTF 6.0の設計と規格草案](docs/read/ja/spec/6.0/ARCHITECTURE.md) · [試作形式と5.4からの移行](docs/read/ja/spec/6.0/NATIVE_MIGRATION_DRAFT.md) · [互換性と変換経路](docs/read/ja/spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [設計判断](docs/read/ja/spec/6.0/DECISIONS.md)
- [SDKの概要](docs/read/ja/sdk/README.md) · [APIリファレンス](docs/read/ja/sdk/API_REFERENCE.md) · [開発者マニュアル](docs/read/ja/sdk/DEVELOPER_GUIDE.ja.md) · [SDK使用例](examples/sdk/)
- [AI開発ツールでOSTF対応DAW・OSTF Toolsを作る](docs/read/ja/docs/AI_DEVELOPMENT_GUIDE.ja.md)
- [OSTF Tools相互運用草案](docs/read/ja/spec/6.0/OSTF_TOOLS_DRAFT.ja.md)
- [OSTF 5.4.0基準資料](baseline/) · [継承スキーマとリファレンスの索引](docs/read/ja/docs/SCHEMA_AND_DOCUMENTATION.md#comprehensive-inherited-materials)
- [開発計画](docs/read/ja/docs/DEVELOPMENT_PLAN.ja.md) · [開発ルール](docs/read/ja/repository-instructions.md)

## ライセンス

仕様・スキーマ・仕様例はCC0 1.0、SDKと補助ツールはMITです。各ファイルのライセンスの適用範囲は [LICENSE-POLICY.md](docs/read/ja/LICENSE-POLICY.md) と [NOTICE.md](docs/read/ja/NOTICE.md) を参照してください。
