# OSTF 6 — Codex Development Starter

**Open Song Timeline Format · Starter 0.1.0 · 2026-11-26**

**OSTF 6.0の仕様とSDKを、Codexで継続開発するための開始セットです。**

6.0の正式版や完成した音楽SDKではありません。基準となるOSTF 5.4.0の正式配布物、6.0の設計方針、SDKの小さな開発雛形、実装順序、引き継ぎ指示を収録しています。仕様・SDK・資料を同じ作業フォルダーで変更できる構成です。

## 最初に開くもの

1. [START_HERE.ja.md](START_HERE.ja.md) — Windowsでの開始手順。
2. [prompts/START_CODEX.ja.txt](prompts/START_CODEX.ja.txt) — Codexに最初に貼り付ける指示文。
3. [AGENTS.md](AGENTS.md) — 開発中に継続して守るプロジェクトのルール。
4. [docs/DEVELOPMENT_PLAN.ja.md](docs/DEVELOPMENT_PLAN.ja.md) — 段階ごとの実装内容と完了条件。
5. [SDK開発者マニュアル](sdk/DEVELOPER_GUIDE.ja.md)と[継承資料の索引](docs/SCHEMA_AND_DOCUMENTATION.md#comprehensive-inherited-materials) — 現在のAPI、使用例、5.4の全資料。

## 現在の状態

| 対象 | このセットの状態 |
|---|---|
| 継承元 | OSTF 5.4.0の公開用ZIPを元のバイトのまま同梱 |
| OSTF 6.0 | 設計・変更候補を記述した開発ドラフト。ネイティブ形式は未確定 |
| TypeScript / Python SDK | Core 5.4.0とOSTFP Manifest 1.4.0の限定検査・原本保存、明示素材束縛、Score投影を実装。実行検証は未実施 |
| C++ / Rust | 後続段階。既存Studioの実装環境を確認して優先度を決定 |
| AI・DSP・音程編集 | 既存仕様を引き継ぐ実装対象。エンジンはこの開始セットに未収録 |
| ビルド・テスト | このセットの作成時には実施していない |
| GitHub / パッケージ公開 | 未実施。リモート接続や認証設定は含めていない |

## フォルダー構成

| 場所 | 役割 |
|---|---|
| `baseline/` | 正式な5.4.0配布ZIPと読み方 |
| `baseline.lock.json` | 参照するZIP・各ファイルの正確なバイト識別情報 |
| `reference/ostf-5.4.0/` | 固定ZIPから展開した89ファイルの参照資料 |
| `spec/6.0/` | 6.0の開発方針、構造、継承・移行、適合性、判断記録 |
| `registry/` | 対象バージョン・設計状態の機械可読な記録 |
| `sdk/typescript/` | TypeScript / JavaScript用SDKの開発雛形 |
| `sdk/python/` | Python用SDKの開発雛形 |
| `examples/sdk/` | バイト識別とCoreの原本保存の使用例 |
| `docs/` | 実装計画、API対応表、Studio統合、公開方針、進捗 |
| `prompts/` | 初回と再開時の指示文 |
| `tools/` | 基準資料の展開とソース配布用ZIP作成 |

最初はこのフォルダー全体を1つのリポジトリとして扱えます。推奨リポジトリ名は **Open-Song-Timeline-Format** です。規格とSDKは初めから別々のバージョン番号を持ち、必要になればSDKを別リポジトリへ移せます。既存の5.4以前のリポジトリやOSTF Studioは変更しません。

## 最初の実装目標

最初に実装するのは、**正式仕様が存在する5.4のCoreとOSTFPについて、元データを失わずに読み込み・保持・書き出す処理**です。その過程で見つかる曖昧さや不整合を根拠に、6.0の必要な変更を確定します。

ファイルのバージョン文字列を6.0へ一括置換することは移行ではありません。新しい形式、Profileの番号、破壊的変更は、仕様・スキーマ・移行例・SDKの変更が揃ってから決定します。

## 開発と配布

実装ソースは保守しやすい粒度に分けます。配布用には1個のZIPにできます。SDKの開発ファイル数に100個の上限は設けません。この開始セット自体の外側のファイル一覧は [FILE_INDEX.md](FILE_INDEX.md)、作成内容は [docs/STARTER_REPORT.md](docs/STARTER_REPORT.md) を参照してください。

正本は [STATUS.json](STATUS.json) と [docs/PROGRESS.md](docs/PROGRESS.md) です。「未実装」「実装済み・未検証」「確認済み」を区別し、生成したソースだけを動作済みと扱いません。

## License / Support

仕様・スキーマ・仕様例はCC0 1.0、元のコードと新しいSDK・補助ツールはMITです。詳細は [LICENSE-POLICY.md](LICENSE-POLICY.md) と [NOTICE.md](NOTICE.md) を参照してください。

開発支援：[Buy Me a Coffee — Yohsuke Nakano](https://buymeacoffee.com/yohsukenak)

---

This is a development handoff, not a released OSTF 6.0 format or a complete SDK. It preserves the exact OSTF 5.4 source release, supplies draft design decisions and language scaffolding, and directs the first implementation toward faithful 5.4 reading/preservation before selecting evidence-based 6.0 changes. No SDK build, test, DSP render, AI generation or remote publication was performed while preparing this starter.
