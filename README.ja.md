# Open Song Timeline Format (OSTF)

[![English](docs/images/nav/lang-en.svg)](README.md) [![日本語](docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](docs/images/nav/lang-es.svg)](docs/locales/es.md) [![简体中文](docs/images/nav/lang-zh.svg)](docs/locales/zh.md)

**OSTF 6.0.0規格とTypeScript／JavaScript・Python SDK 0.1.0を正式公開しました。**

[![ダウンロード](docs/images/nav/download-ja.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0) [![リリースノート](docs/images/nav/notes-ja.svg)](docs/releases/OSTF-6.0.0-SDK-0.1.0.md)

Open Song Timeline Format（OSTF）は、楽曲のタイムライン、ノート、和声、歌詞、演奏・制作情報を記述し、DAWや音楽ツールの間で交換するためのオープン規格です。この公式リポジトリで、OSTFの仕様、スキーマ、SDK、検証・変換ツール、使用例を管理しています。

## 目的別の図解マニュアル

コード譜を送りたい、サビだけをAIに編曲してほしい、録音した和音の1音だけを直したい。各マニュアルでは、制作の流れ、アプリが受け渡すデータ、SDKと外部エンジンの使い分けを図と実例で説明します。

[![楽譜・歌声](docs/images/nav/score-ja.svg)](docs/guides/ja/score.md) [![セッション・AI](docs/images/nav/sessions-ja.svg)](docs/guides/ja/sessions.md) [![音声編集](docs/images/nav/audio-ja.svg)](docs/guides/ja/audio.md) [![API 索引](docs/images/nav/api-ja.svg)](sdk/API_REFERENCE.md)

[![Buy Me a Coffeeで開発を支援する](docs/images/buy-me-a-coffee.svg)](https://buymeacoffee.com/yohsukenak) [![お問い合わせ・提案](docs/images/nav/contact-ja.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/issues)

お問い合わせはGitHub Issuesで受け付けています。投稿は公開されます。日本語・英語のどちらでも投稿できます。

## 開発状況

| 対象 | 現在の状況 |
|---|---|
| OSTF 6.0規格 | 正式版でCore 6.0.0、Manifest 2.0.0、全19系列の継承・移行規則、オフラインのスキーマ目録を定めています。 |
| TypeScript / Python SDK | SDK 0.1.0でCoreとOSTFPの読込・原本保持、素材解決、対応範囲を限定した編集・保存・移行を提供します。配布物はローカルで導入できます。 |
| Validator / Converter | 両言語のCLIで、対応する形式と構成の検証・抽出・移行を開発しています。 |
| OSTF Tools | DAWとツール間の任意の相互運用契約を策定中です。最小Windowsホストと試験用モジュールでVST3の発見を検証済みです。 |

規格とSDKは独立したバージョンで管理します。試作形式・APIを利用する際は、対応する版、操作、検証範囲を確認してください。 [開発状況](STATUS.json) · [検証・進捗記録](docs/PROGRESS.md) · [SDK対応範囲](docs/SDK_COVERAGE_PLAN.md)

## 仕様・開発者資料

各項目・制約・スキーマ間の参照を調べるには、規格ZIP `OSTF-6.0.0-specification.zip` を展開して `reference/index.html` を開いてください。 [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

[OSTF 6.0.0規格本文](spec/6.0/SPECIFICATION.md)から、対応する文書版、5.4からの継承条項、オフライン資料を確認できます。

- [OSTF 6.0の設計と規格草案](spec/6.0/ARCHITECTURE.md) · [試作形式と5.4からの移行](spec/6.0/NATIVE_MIGRATION_DRAFT.md) · [互換性と変換経路](spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [設計判断](spec/6.0/DECISIONS.md)
- [SDKの概要](sdk/README.md) · [APIリファレンス](sdk/API_REFERENCE.md) · [開発者マニュアル](sdk/DEVELOPER_GUIDE.ja.md) · [SDK使用例](examples/sdk/)
- [AI開発ツールでOSTF対応DAW・OSTF Toolsを作る](docs/AI_DEVELOPMENT_GUIDE.ja.md)
- [OSTF Tools相互運用草案](spec/6.0/OSTF_TOOLS_DRAFT.ja.md)
- [OSTF 5.4.0基準資料](baseline/) · [継承スキーマとリファレンスの索引](docs/SCHEMA_AND_DOCUMENTATION.md#comprehensive-inherited-materials)
- [開発計画](docs/DEVELOPMENT_PLAN.ja.md) · [開発ルール](AGENTS.md)

## ライセンス

仕様・スキーマ・仕様例はCC0 1.0、SDKと補助ツールはMITです。各ファイルのライセンスの適用範囲は [LICENSE-POLICY.md](LICENSE-POLICY.md) と [NOTICE.md](NOTICE.md) を参照してください。
