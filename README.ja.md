# Open Song Timeline Format (OSTF)

[English](README.md) · **日本語**

[![Buy Me a Coffeeで開発を支援する](docs/images/buy-me-a-coffee.svg)](https://buymeacoffee.com/yohsukenak) [![お問い合わせ・仕様提案・不具合報告](docs/images/contact-feedback.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/issues)

**OSTF 6.0の規格を策定中です。API・SDKも並行して開発しています。**

Open Song Timeline Format（OSTF）は、楽曲のタイムライン、ノート、和声、歌詞、演奏・制作情報を記述し、DAWや音楽ツールの間で交換するためのオープン規格です。この公式リポジトリで、OSTFの仕様、スキーマ、SDK、検証・変換ツール、使用例を管理しています。

お問い合わせはGitHub Issuesで受け付けています。投稿は公開されます。日本語・英語のどちらでも投稿できます。

## 開発状況

| 対象 | 現在の状況 |
|---|---|
| OSTF 6.0規格 | 固定したOSTF 5.4.0を基準に、継承規則、試作形式、移行、適合性を策定中です。6.0の正式リリースは準備中です。 |
| TypeScript / Python SDK | CoreとOSTFPの読み込み・原本保持、素材と参照の検査、対応範囲を限定した編集・保存・移行を実装し、検証を進めています。 |
| Validator / Converter | 両言語のCLIで、対応する形式と構成の検証・抽出・移行を開発しています。 |
| OSTF Studio / OSTF Tools | Studio向け連携仕様を整備し、第三者DAWとツール間の任意契約を試作しています。C++のVST3発見ABIは最小Windowsホストで試験用モジュールを検証済みです。 |

規格とSDKは独立したバージョンで管理します。試作形式・APIを利用する際は、対応する版、操作、検証範囲を確認してください。 [開発状況](STATUS.json) · [検証・進捗記録](docs/PROGRESS.md) · [SDK対応範囲](docs/SDK_COVERAGE_PLAN.md)

## 仕様・開発者資料

- [OSTF 6.0の設計と規格草案](spec/6.0/ARCHITECTURE.md) · [試作形式と5.4からの移行](spec/6.0/NATIVE_MIGRATION_DRAFT.md) · [互換性と変換経路](spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [設計判断](spec/6.0/DECISIONS.md)
- [SDKの概要](sdk/README.md) · [APIリファレンス](sdk/API_REFERENCE.md) · [開発者マニュアル](sdk/DEVELOPER_GUIDE.ja.md) · [SDK使用例](examples/sdk/)
- [AI開発ツールでOSTF対応DAW・OSTF Toolsを作る](docs/AI_DEVELOPMENT_GUIDE.ja.md)
- [OSTF Studio連携仕様](spec/6.0/STUDIO_INTEROPERABILITY.ja.md) · [OSTF Tools相互運用草案](spec/6.0/OSTF_TOOLS_DRAFT.ja.md) · [OSTF Studioリポジトリ](https://github.com/yoh-nak/OSTF-Studio)
- [OSTF 5.4.0基準資料](baseline/) · [継承スキーマとリファレンスの索引](docs/SCHEMA_AND_DOCUMENTATION.md#comprehensive-inherited-materials)
- [開発計画](docs/DEVELOPMENT_PLAN.ja.md) · [開発ルール](AGENTS.md)

## ライセンス

仕様・スキーマ・仕様例はCC0 1.0、SDKと補助ツールはMITです。各ファイルのライセンスの適用範囲は [LICENSE-POLICY.md](LICENSE-POLICY.md) と [NOTICE.md](NOTICE.md) を参照してください。
