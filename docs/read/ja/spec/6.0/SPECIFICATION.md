# Open Song Timeline Format 6.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/SPECIFICATION.md) [![日本語](../../../../images/nav/lang-ja.svg)](SPECIFICATION.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/SPECIFICATION.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/SPECIFICATION.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../spec/6.0/SPECIFICATION.md)


**OSTF 6.0.0 正式規格**

発行元は `d64393976ac76e5874f2ac4789f5e077de8994b3` です。発行記録で目録と原本の正確なバイト列を確認できます。[GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

Core 6.0.0 · OSTFP Manifest 2.0.0

本版はOSTF 5.4.0の書面規格と以下の変更を採用します。すべてのスキーマ参照はローカルで解決できます。SDKやホストは、実装する文書系列・版・操作ごとに対応を宣言します。規格の版は交換の契約を表し、SDKの版とは独立しています。

<a id="multi-measure-rest"></a>

## 長休符の標準表現（D6-113、developで採用）

D6-113はNotation 1.0.0の範囲記号に長休符の標準コードを追加する。公開済みの6.0.0に対する開発版の改訂である。下記の構造制約を既存の記譜スキーマと併用する。既存の列挙値と版識別子は維持する。

[JSON Schema](../../../../../spec/6.0/notation-multi-measure-rest.schema.json) · [OSTF](../../../../../examples/sdk/notation-melody/native-multi-rests.ostf)

~~~text
notation.spans[]    kind = other    code = ostf:multi-measure-rest
start.measureId = first.id     start.offsetQuarter = 0/1
end.measureId = last.id        end.offsetQuarter = last.durationQuarter
eventIds = absent
~~~

長休符は同一パートで記譜順に連続する完全な小節を2つ以上含む。開始点は最初の小節の先頭、終了点は最後の小節の実際の長さとする。小節IDを解決し、小節の順序から表示数を求める。IDの文字列、印刷用小節番号、反復後の演奏回数から数を推測してはならない。範囲は同じパート内で重ねてはならない。

各小節では全声部の全小節休符を残し、音符、装飾音、個別に分割した休符、連符を含めてはならない。弱起と短縮小節を除く。内部に調号、拍子、音部記号の変更、反復や跳躍の境界があれば範囲を分ける。表示で必要な記号を隠す場合は個別の小節を表示する。長休符によって小節、休符、時間軸、再生順、発音を変更してはならない。

~~~json
{
  "id": "multi-rest:1",
  "kind": "other",
  "code": "ostf:multi-measure-rest",
  "start": {
    "measureId": "bar:1",
    "offsetQuarter": {
      "numerator": 0,
      "denominator": 1
    }
  },
  "end": {
    "measureId": "bar:4",
    "offsetQuarter": {
      "numerator": 4,
      "denominator": 1
    }
  }
}
~~~

旧SDKの任意拡張では小節IDの配列を保存していた。移行時は元のバイト列を保持し、版、順序、連続性、休止条件を検証してから同じ範囲を標準記号に置き換える。両表現の併記は禁止する。未知の版や不整合は保持して編集を拒否する。非対応の表示系は各小節の休符を表示できる。解除時は長休符だけを取り除く。

~~~text
io.github.yoh-nak.ostf.multimeasure-rests 1.0.0
data.groups = [["bar:1", "bar:2", "bar:3", "bar:4"]]
multi-rests.ostf → native-multi-rests.ostf
node examples/sdk/notation-melody/check-multi-rests.mjs AJV_2020_MODULE_PATH
~~~

<a id="lite-filename"></a>

## 単体Liteの拡張子（developで採用した改訂）

新しく保存するOSTF Liteの曲には `song.ostfl` のように拡張子を1つ付けます。アプリが新規Liteファイルの名前を決めるときは `.ostfl` を使います。中身は `format: "OSTF-Lite"`、`version: "1.0.0"` のUTF-8 JSONです。Coreのスコアは `.ostf`、プロジェクトは `.ostfp` です。

OSTF 5.4.0の配布例は `01-song.ostfl.json` です。Liteリーダーはこの旧名も読み込めるようにします。`song.ostf.json` という名前で渡された場合も、中身が対応するLiteの曲なら読み込み可能です。どの名前でも形式識別子・対応バージョン・曲の構造を確認します。

旧名から移すときは、単体Liteのファイル名だけを変更できます。JSONの再保存は不要で、バイト列・SHA-256・展開規則は同じです。そのファイルをパスで参照している場合は参照先も更新します。既存ファイルは、利用者が改名や別名保存を選ぶまで元の名前を保持します。

## 適用する規則

1. 単体Scoreでは `format` と `version`、OSTFPではManifestの `packageFormat`、`packageVersion`、Score宣言と実メンバーを照合する。固定5.4.0、初期草案、6.0.0の版結合はそれぞれの入力に適用する。6.0用に採用したスキーマURIと付随文書の版は[版結合表](CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠)にある。
2. 5.4.0の構造は原典の版付きスキーマ、意味は原典ZIP内の `docs/SPECIFICATION.md` とそこで採用された規範本文に従う。5.3以前に採用され、後の版で変更されていない条項も継承する。6.0では明示した対象だけに[構造差分と意味規則](NATIVE_MIGRATION_DRAFT.md)を適用する。草案第1版に限った制約は6.0の入力に適用しない。
3. [19系列の対応表](COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合)を使って、文書の所有者、組み込み方法、移行元と投影先を選ぶ。各系列の固定スキーマとSHA-256は[規格台帳](../../../../../registry/specification-plan.json)の `families`、規範章の原典パスは[適合性台帳](../../../../../registry/conformance-inventory.json)の同じ系列キーにある。`witnessPaths` と `nextWitness` は開発上の試験記録・課題である。
4. 完全バイト保持、構造検査、参照検査、編集、演奏・レンダリング、生成の採用には別々の観測結果を記録する。読めない必須の意味が影響する編集・変換は、対象と理由を示して保留する。検査を省いた項目には成功を記録しない。[検査・変換の結果](INSPECTION_AND_CONVERSION.md)

## 実装時の読み方

### 継承と適合性の判断

以下の決定を6.0に採用する。個々の実装が表明できる操作は、実際に読み書きする文書・版・操作・制限によって決まる。

| 決定 | 実装者が適用する規則 | 判定例 |
|---|---|---|
| D6-102 | 配布に含む5.4の19系列は台帳の版・識別子と原典ZIP内のパスで特定する。6.0への再束縛は採用した役割と組み合わせに限る。 | 固定Lite 1.0.0の展開先はCore 5.4.0。6.0が必要なら展開後に明示的に移行する。 |
| D6-103 | Manifest 2.0.0の各アクティブ役割には、版結合表に載せた形式を一つだけ選ぶ。生成・再現性の資源はその役割を持つ文書パス、種別、資源IDで解決する。 | 同じZIPに新しいセッション、生成用スナップショット、再現性の記録を格納できる。共有する素材の宣言は一つでも、束縛は所有者ごとに作る。 |
| D6-104 | 参照は宣言した所有者とドメインで解決する。Source Tick、Performance Tick、Source Frameを区別し、時計をまたぐ変換にはテンポ、有限Visitまたは束縛された素材を使う。6.0の上限比較では原文の十進数で計算し、区間は開始を含み終端を除く。 | 同じ480 Tickでも演奏順が違えば秒数が変わる。固定5.4の既存交換に対する判定結果を6.0用の十進比較で置き換えない。 |
| D6-105 | 拡張の所在、名前空間、版、依存、必須性にはその所有文書の定義を適用する。未知の任意データを保持し、未知の必須意味または保護範囲の影響を判定できない操作は対象と理由を示して保留する。 | 独立したCore拡張を含む曲名編集では拡張バイトを保持できる。現在の文書全体への依存を持つ未知の拡張では曲名の変更を保留する。 |
| D6-106 | 上記「適用する規則」の順に版・構造・意味を照合し、明記された6.0差分だけを適用する。同梱する原典ZIPと版付き目録で参照先を特定できる。 | ManifestのScore宣言が一致しても実ScoreのSHA-256が違えば受理できない。 |
| D6-107 | 固定SDK契約の17操作を観測可能な入出力と失敗で継承する。対応を表明する実装は対象版・操作・依存・制限を明示する。言語ごとの関数名、ホスト製品、全操作の一括実装は条件に含めない。 | 部分的なDSPレンダラーは処理できるグラフと実際の出力を示す。生成の候補を受信した後の確定にはホスト側の権限と現在状態の照合が必要である。 |
| D6-110 | 読込時の検査範囲、適合性判定の範囲、原本の完全バイト、変換後の識別と損失を各結果に対応付ける。 | OSTFPからScoreだけを取り出す場合は省略する付随文書・素材を報告し、元ZIPの識別を別に保持する。 |
| D6-111 | Manifest 2.0.0では、パスはUTF-8のNFCで表し、Unicode 15.0.0に割り当てられたスカラー値を用いる。衝突判定ではディレクトリ末尾の `/` を除き、`NFC(full-default-case-fold(NFD(path)))` を使う。暗黙の親ディレクトリもファイルと衝突してはならない。参照解決では元の名前が完全一致する必要がある。 | `assets/Straße.wav` と `assets/STRASSE.wav` は同時に格納できない。移行で衝突する旧名や扱えない文字を検出した場合は、対象を報告して元ZIPを保持する。 |

6.0の演奏時間を秒数上限と比較するときは、指定範囲をテンポ境界で分割し、各区間の `60 × ticks / (PPQ × BPM)` を加算する。Performance Tickは指定した有限Visitの演奏順を使う。Source Frameでは束縛された素材の `frames / sampleRateHz` を使う。必要な参照や時計を解決できなければ判定を保留する。時間が上限と等しければ範囲内である。[有限Visitの順序](NATIVE_MIGRATION_DRAFT.md#有限visitの順序)

拡張とパスの具体例は[拡張を含む移行](NATIVE_MIGRATION_DRAFT.md#独立したcore拡張を保持する限定編集)と[パッケージ読込規則](PACKAGE_READER_BOUNDARIES.md)にある。固定5.4のスキーマと識別子は原典のままとし、この判断で必須フィールドは追加しない。

### 操作別の入口

| 操作 | 入力と確認事項 |
|---|---|
| スコアを開く | 音符・譜面・歌詞・Voice・コーラス・和声・Takeの所有者、安定ID、原典の時計と単位を維持する。組み込みProfileの版は各Profileで確認する。 |
| プロジェクトを開く | ZIPの中央ディレクトリ、ローカルヘッダー、パス、サイズを照合する。Manifestが指す実バイトを長さ・ダイジェストと照合し、束縛を宣言した所有者から素材を解決する。[パッケージ読込規則](PACKAGE_READER_BOUNDARIES.md) |
| プロジェクトを編集・保存する | 現在のScore・付随文書・素材と変更の範囲を照合する。保存時に変更したバイトを参照するpinと束縛も更新する。保持した原本と現在の音楽状態の5.4投影をそれぞれ識別する。[移行と損失](COMPATIBILITY_AND_MIGRATION.md) |
| 音を扱う | Expressionの提案は対象ノートへの確定操作を経て反映する。Productionの選択、Portable DSPのグラフ、非破壊の編集計画、保存済みの音声と実際のレンダリングを各対象の識別情報に結び付ける。 |
| 生成・セッションを扱う | 5.4で発行した要求、候補、イベント、観測は元の対象に束縛したまま保持する。新たな準備済みセッションやPackage Evidenceを作成するときは新状態を明示する。継承元の進行中セッション、生成・再現性文書の全意味を新しい証拠文書へ自動移行したと報告してはならない。 |
| ツールと交換する | 実装宣言で対象の版・操作・制限を選び、ホストが対象プロジェクトと許可範囲を照合する。追加の[OSTF Tools相互運用草案](OSTF_TOOLS_DRAFT.ja.md)は任意の開発中の契約である。 |

6.0のManifestは第三者の補足・メタデータ文書を同梱できる。未解釈の文書は宣言と完全バイトを保持し、必須指定があれば利用側に伝える。配布目録版6にこの記述子の構造を収録する。[追加文書の規則](NATIVE_MIGRATION_DRAFT.md#任意補足文書)

## オフライン資料

目録版5以降の `referenceEntryPoint` は `reference/index.html` を指す。収録する全スキーマ（目録版7は18件）について、フィールド・定義・条件分岐をJSON Pointerで検索し、参照先をオフラインで開ける。`referenceFiles` に各ページの長さとSHA-256を記録する。

版4の配布目録では `specificationEntryPoint` がこの本文を指す。ルートの `public-schema-catalog.json` にはスキーマの配置、識別子、バイト長、SHA-256がある。固定5.4の資料は[原典ZIP](../../../../../baseline/OSTF_5.4.0_GitHub_Release.zip)と[個別ファイルの台帳](../../../../../baseline.lock.json)で照合する。展開したZIPでは以下のパスを開く。

| 原典ZIP内のパス | 用途 |
|---|---|
| `docs/SPECIFICATION.md`、`docs/COMPLETE_MANUAL.md` | マスター規格と、過去の版から採用した条項を含む統合規範。 |
| `docs/PARAMETER_REFERENCE.md`、`docs/COMPLETE_MANUAL.ja.md` | 5.4のパラメーター索引と日本語の実装ガイド。6.0で変わる版・役割は上記の対応表に従う。 |
| `docs/EXAMPLES_GUIDE.md`、`docs/EXAMPLE_CATALOG.json`、`examples/` | 固定入力、保存された期待値、関連する使用例。検証結果には実際に使った入力と環境を記録する。 |
| `docs/SDK_CONTRACT.md`、`docs/IMPLEMENTATION_PROFILES.md` | SDKの17操作の観測上の意味と、操作の対応範囲を宣言する形式。 |
