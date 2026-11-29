# Open Song Timeline Format 6.0

**Prepublication specification · 発行準備版**

Core 6.0.0 · OSTFP Manifest 2.0.0

This edition incorporates the written OSTF 5.4.0 release and the changes identified below. A reader may resolve every schema locally. An SDK or host declares support for the particular family, version and operation it implements. The edition number identifies the interchange contract independently of any SDK version.

## 適用する規則

1. 単体Scoreでは `format` と `version`、OSTFPではManifestの `packageFormat`、`packageVersion`、Score宣言と実メンバーを照合する。固定5.4.0、初期草案、6.0.0の版結合はそれぞれの入力に適用する。6.0用に採用したスキーマURIと付随文書の版は[版結合表](CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠)にある。
2. 5.4.0の構造は原典の版付きスキーマ、意味は原典ZIP内の `docs/SPECIFICATION.md` とそこで採用された規範本文に従う。5.3以前に採用され、後の版で変更されていない条項も継承する。6.0では明示した対象だけに[構造差分と意味規則](NATIVE_MIGRATION_DRAFT.md)を適用する。草案第1版に限った制約は6.0の入力に適用しない。
3. [19系列の対応表](COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合)を使って、文書の所有者、組み込み方法、移行元と投影先を選ぶ。各系列の固定スキーマとSHA-256は[規格台帳](../../registry/specification-plan.json)の `families`、規範章の原典パスは[適合性台帳](../../registry/conformance-inventory.json)の同じ系列キーにある。`witnessPaths` と `nextWitness` は開発上の試験記録・課題である。
4. 完全バイト保持、構造検査、参照検査、編集、演奏・レンダリング、生成の採用には別々の観測結果を記録する。読めない必須の意味が影響する編集・変換は、対象と理由を示して保留する。検査を省いた項目には成功を記録しない。[検査・変換の結果](INSPECTION_AND_CONVERSION.md)

## 実装時の読み方

| 操作 | 入力と確認事項 |
|---|---|
| スコアを開く | 音符・譜面・歌詞・Voice・コーラス・和声・Takeの所有者、安定ID、原典の時計と単位を維持する。組み込みProfileの版は各Profileで確認する。 |
| プロジェクトを開く | ZIPの中央ディレクトリ、ローカルヘッダー、パス、サイズを照合する。Manifestが指す実バイトを長さ・ダイジェストと照合し、束縛を宣言した所有者から素材を解決する。[パッケージ読込規則](PACKAGE_READER_BOUNDARIES.md) |
| プロジェクトを編集・保存する | 現在のScore・付随文書・素材と変更の範囲を照合する。保存時に変更したバイトを参照するpinと束縛も更新する。保持した原本と現在の音楽状態の5.4投影をそれぞれ識別する。[移行と損失](COMPATIBILITY_AND_MIGRATION.md) |
| 音を扱う | Expressionの提案は対象ノートへの確定操作を経て反映する。Productionの選択、Portable DSPのグラフ、非破壊の編集計画、保存済みの音声と実際のレンダリングを各対象の識別情報に結び付ける。 |
| 生成・セッションを扱う | 5.4で発行した要求、候補、イベント、観測は元の対象に束縛したまま保持する。新たな準備済みセッションやPackage Evidenceを作成するときは新状態を明示する。継承元の進行中セッション、生成・再現性文書の全意味を新しい証拠文書へ自動移行したと報告してはならない。 |
| ツールと交換する | 実装宣言で対象の版・操作・制限を選び、ホストが対象プロジェクトと許可範囲を照合する。追加の[OSTF Tools相互運用草案](OSTF_TOOLS_DRAFT.ja.md)は任意の開発中の契約である。 |

## オフライン資料

目録版5の `referenceEntryPoint` は `reference/index.html` を指す。配布する15スキーマについて、フィールド・定義・条件分岐をJSON Pointerで検索し、参照先をオフラインで開ける。`referenceFiles` に各ページの長さとSHA-256を記録する。

版4の配布目録では `specificationEntryPoint` がこの本文を指す。ルートの `public-schema-catalog.json` にはスキーマの配置、識別子、バイト長、SHA-256がある。固定5.4の資料は[原典ZIP](../../baseline/OSTF_5.4.0_GitHub_Release.zip)と[個別ファイルの台帳](../../baseline.lock.json)で照合する。展開したZIPでは以下のパスを開く。

| 原典ZIP内のパス | 用途 |
|---|---|
| `docs/SPECIFICATION.md`、`docs/COMPLETE_MANUAL.md` | マスター規格と、過去の版から採用した条項を含む統合規範。 |
| `docs/PARAMETER_REFERENCE.md`、`docs/COMPLETE_MANUAL.ja.md` | 5.4のパラメーター索引と日本語の実装ガイド。6.0で変わる版・役割は上記の対応表に従う。 |
| `docs/EXAMPLES_GUIDE.md`、`docs/EXAMPLE_CATALOG.json`、`examples/` | 固定入力、保存された期待値、関連する使用例。検証結果には実際に使った入力と環境を記録する。 |
| `docs/SDK_CONTRACT.md`、`docs/IMPLEMENTATION_PROFILES.md` | SDKの17操作の観測上の意味と、操作の対応範囲を宣言する形式。 |
