# 資料一覧

[![English](../../images/nav/lang-en.svg)](../en/README.md) [![日本語](../../images/nav/lang-ja.svg)](README.md) [![Español](../../images/nav/lang-es.svg)](../es/README.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/README.md)

## 最初に読む

- [OSTFの開発を始める](START_HERE.ja.md)
- [Music Generation Engine 設計案](../../MUSIC_GENERATION_ENGINE.ja.md)
- [OSTFの全体像](../../OVERVIEW.ja.md)
- [Open Song Timeline Format 規格案内](docs/SPECIFICATION.md)
- [OSTF SDK 図解APIリファレンス](../../../sdk/reference/README.ja.md)
- [OSTFクライアントのAI接続・切断仕様案](../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)
- [DAW拡張機能のOSTF相互運用仕様案](../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

## 図解マニュアル

- [音声編集機能を一つだけ組み込む](../../guides/ja/audio.md)
- [Codex・Claude Codeでコード進行ビューアを作る](../../guides/ja/build.md)
- [OSTF非対応DAWでOSTFを使う](../../guides/ja/external-ostf.md)
- [コード進行と歌声データを渡す](../../guides/ja/score.md)
- [共同制作とAIを組み込む](../../guides/ja/sessions.md)
- [OSTF SDKをインストールする](../../guides/ja/start.md)
- [OSTF Toolsの仕組み](../../guides/ja/tools.md)
- [聴いて組み込むOSTF制作実習](../../guides/ja/workshop.md)

## 規格・互換性

- [固定したOSTF 5.4.0の継承元](baseline/README.md)
- [OSTF 6.0 アーキテクチャ案](spec/6.0/ARCHITECTURE.md)
- [OSTF 6.0 開発憲章](spec/6.0/CHARTER.md)
- [互換性と移行](spec/6.0/COMPATIBILITY_AND_MIGRATION.md)
- [適合性とバージョン管理](spec/6.0/CONFORMANCE_AND_VERSIONING.md)
- [設計判断と未解決の課題](spec/6.0/DECISIONS.md)
- [試作スキーマと5.4からの継承](spec/6.0/DRAFT_SCHEMA_BUNDLE.md)
- [6.0草案の入力検査と変換の境界](spec/6.0/INSPECTION_AND_CONVERSION.md)
- [ネイティブ移行契約案](spec/6.0/NATIVE_MIGRATION_DRAFT.md)
- [OSTF Tools 相互運用草案](spec/6.0/OSTF_TOOLS_DRAFT.ja.md)
- [OSTF ToolsのDAW間編集互換仕様](spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
- [OSTF Tools パラメーターカタログ](spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)
- [OSTF Toolsのプロジェクト同期](spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)
- [パッケージ読み取りと互換性の境界](spec/6.0/PACKAGE_READER_BOUNDARIES.md)
- [Open Song Timeline Format 6.0](spec/6.0/SPECIFICATION.md)
- [トラックのフリーズと解除](spec/6.0/TRACK_FREEZE_DRAFT.md)

## SDKマニュアル・API契約

- [SDKの操作別対応範囲](docs/SDK_COVERAGE_PLAN.md)
- [OSTF SDKの機能別公開API設計](sdk/API_ARCHITECTURE.ja.md)
- [SDK操作別APIリファレンス](sdk/API_REFERENCE.md)
- [SDK開発者マニュアル](sdk/DEVELOPER_GUIDE.ja.md)
- [SDKの公開API宣言一覧](sdk/PUBLIC_API_INDEX.md)
- [OSTF SDK](sdk/README.md)
- [C++ SDK 開発プレビュー](sdk/cpp/README.md)
- [C++向けPortable DSP](sdk/portable-dsp/README.md)
- [Python版OSTF SDK](sdk/python/README.md)
- [Rust SDKプレビュー](sdk/rust/README.md)
- [TypeScript・JavaScript版OSTF SDK](sdk/typescript/README.md)

## プログラミング言語別API

- [C++ API（プレビュー）](sdk/reference/cpp/README.md)
- [JavaScript API](sdk/reference/javascript/README.md)
- [Python API](sdk/reference/python/README.md)
- [Rust API（プレビュー）](sdk/reference/rust/README.md)
- [TypeScript API](sdk/reference/typescript/README.md)

## デモ曲・サンプル

- [デモ曲とサンプルファイル](examples/README.md)
- [候補OSTFPのタイトル変更と証拠再発行](examples/sdk/candidate-manifest-evidence.ja.md)
- [候補OSTFPでノートを分割する](examples/sdk/candidate-note-split.md)
- [候補OSTFPのホスト拡張を保存する](examples/sdk/candidate-production-host-extension.md)
- [試作形式の候補を採用する](examples/sdk/draft-adoption.md)
- [単体の試作Scoreを5.4に投影する](examples/sdk/draft-core-baseline-projection.md)
- [SDKで作ったノート候補を採用する](examples/sdk/draft-note-candidate-adoption.md)
- [Efficient Exchange 1.0.0の在庫要求を検査する](examples/sdk/efficient-inventory-request.md)
- [Lite 1.0.0の楽曲を展開する](examples/sdk/lite-expansion.md)
- [DAWから取得したOSTFデータの診断](examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md)
- [MusicXMLの記譜と再生を確認するサンプル](examples/sdk/musicxml-playback/README.md)
- [OSTFPのAudio Modelを検証する](examples/sdk/ostfp-audio-model.md)
- [OSTFP 1.4のProduction添付資料](examples/sdk/ostfp-production-attachment.md)
- [OSTFP曲名編集に伴う参照の更新](examples/sdk/ostfp-title-rebinding.md)
- [2つのホストでOSTF Toolsの編集結果を比較する](examples/sdk/tools-editing/README.md)
- [トラックのフリーズ状態を調べる（草案）](examples/sdk/track-freeze/README.md)
- [ValidatorでOSTFとOSTFPの診断を読む](examples/sdk/validator-diagnostics.ja.md)

## 開発記録・リリース

- [リポジトリの開発ルール](repository-instructions.md)
- [変更履歴](CHANGELOG.md)
- [開始セットのファイル索引](FILE_INDEX.md)
- [ライセンスの適用範囲](LICENSE-POLICY.md)
- [権利表記](NOTICE.md)
- [AI開発ツールでOSTF対応DAW・OSTF Toolsを作る](docs/AI_DEVELOPMENT_GUIDE.ja.md)
- [Codexの設定メモと出典](docs/CODEX_SETUP_NOTES.md)
- [OSTF 6.0 開発計画](docs/DEVELOPMENT_PLAN.ja.md)
- [OSTF Toolsのマルチプラグイン操作設計](docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)
- [開発・検証の引き継ぎ記録](docs/PROGRESS.md)
- [OSTFの公開状態と配布方針](docs/RELEASE_POLICY.ja.md)
- [規格とSDKを一緒に管理する方法](docs/REPOSITORY_WORKFLOW.ja.md)
- [スキーマと資料の保守](docs/SCHEMA_AND_DOCUMENTATION.md)
- [OSTF 6 開始セットの作成報告](docs/STARTER_REPORT.md)
- [OSTF 6.0.0 · OSTF SDK 0.1.0](docs/releases/OSTF-6.0.0-SDK-0.1.0.md)
- [SDK 0.10.0 リリース候補](docs/releases/SDK-0.10.0.md)
- [SDK 0.11.0リリース候補](docs/releases/SDK-0.11.0.md)
- [OSTF SDK 0.12.0](docs/releases/SDK-0.12.0.md)
- [OSTF SDK 0.13.0](docs/releases/SDK-0.13.0.md)
- [OSTF SDK 0.13.1](docs/releases/SDK-0.13.1.md)
- [OSTF SDK 0.13.2](docs/releases/SDK-0.13.2.md)
- [OSTF SDK 0.14.0](docs/releases/SDK-0.14.0.md)
- [OSTF SDK 0.15.0](docs/releases/SDK-0.15.0.md)
- [OSTF SDK 0.2.0](docs/releases/SDK-0.2.0.md)
- [OSTF SDK 0.3.0](docs/releases/SDK-0.3.0.md)
- [OSTF SDK 0.4.0](docs/releases/SDK-0.4.0.md)
- [OSTF SDK 0.5.0](docs/releases/SDK-0.5.0.md)
- [OSTF SDK 0.6.0](docs/releases/SDK-0.6.0.md)
- [OSTF SDK 0.7.0](docs/releases/SDK-0.7.0.md)
- [SDK 0.8.0 リリース候補](docs/releases/SDK-0.8.0.md)
- [SDK 0.9.0 リリース候補](docs/releases/SDK-0.9.0.md)
