# OSTFの全体像

[![English](images/nav/lang-en.svg)](OVERVIEW.md) [![日本語](images/nav/lang-ja.svg)](OVERVIEW.ja.md) [![Español](images/nav/lang-es.svg)](OVERVIEW.es.md) [![简体中文](images/nav/lang-zh.svg)](OVERVIEW.zh.md)

バンドに4小節のコード進行を渡すなら **OSTF Lite**、音符や歌詞の正確な位置を渡すなら **Core** を使います。単体の **Core（.ostf）** と録音フォルダを一緒に渡せます。Coreには録音への相対パスを記録します。制作文書も含めて1ファイルにまとめる方法が **OSTFP** です。 **OSTF Tools** は、ホストが外部エディターを発見し、選択範囲の編集を提案・確定するための任意の契約です。

![楽曲文書・制作情報・アプリ間契約の関係](images/ostf-overview-ja.svg)

<a id="一つの曲で選ぶ--follow-one-song"></a>

## 一つの曲で選ぶ

| やりたいこと | 使うもの |
|---|---|
| [Am・F・C・Gを渡す](guides/ja/score.md#lite) | Liteでコード名と位置を渡します。 |
| [反復の2回目に別テイクを選ぶ](guides/ja/score.md#visit-note-window) | Coreでは同じ小節への各Visitに演奏位置と採用テイクが対応します。 |
| [スコアを録音と一緒に渡す](#standalone-media) | Coreと録音フォルダを相対パスで結び付け、同じ配置でコピーします。 |
| [サビのアクセントを変える](read/ja/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) | ツールが変更を提案し、ホストが対象と現在状態を確認して確定し、編集済みのScoreを保存します。 |
| [サビのベースだけAIに編曲してもらう](guides/ja/sessions.md#arrange) | 編集を許す範囲を送信し、生成エンジンが返した候補を比較して採用します。 |

[旧版の .ostf や素材フォルダを使う場合](#edition-and-file-versions)

<a id="file-structure"></a>

## ファイル構造・実行時の処理・SDK

### 2種類のJSON文書

![2種類のJSON文書](images/structure/ja/song-json.svg)

OSTF Liteのスコア（.ostfl.json）とCoreのスコア（.ostf）は、それぞれ単独で保存できるJSONファイルです。Liteの例では1小節目のコードを `sections[0].chords[0]`（`"Am"`）で読めます。Coreの例では `harmony.chords[0]` にコードの開始位置と長さがtickで入り、メロディーの最初の音は `tracks[0].clips[0].notes[0]` にあります。

[four-bars.ostfl.json](../examples/sdk/four-bars.ostfl.json) · [a-path-into-the-chorus.ostf](../examples/6.0/a-path-into-the-chorus.ostf)

<a id="standalone-media"></a>

### 単体の .ostf と素材フォルダを渡す

この例では、Coreの `resources[0].uri` に `"song/base.wav"` が入っています。アプリが `.ostf` のあるフォルダを起点にこのパスをたどると、Daybreakの試聴用WAVを開けます。別のPCに渡すときは、次の配置のまま両方をコピーします。

```text
workshop/
├── daybreak-with-audio.ostf
└── song/
    └── base.wav
```

WAV本体はフォルダに残ります。参照が示すのはファイルの場所で、再生タイミングは別に指定します。

[単体のCore](../examples/sdk/workshop/daybreak-with-audio.ostf) · [参照先のWAV](../examples/sdk/workshop/song/base.wav)

### OSTFPの中のファイルとフォルダ

![OSTFPの中のファイルとフォルダ](images/structure/ja/project-members.svg)

この2例で素材の有無が違うのは、梱包した内容が異なるためです。単体の .ostf でも外部素材を参照できます。

左の例では、スコア（.ostf）をプロジェクトに収めています。 `manifest.json` の `score.path` が `score.ostf` を指し、`score.sha256` で中身を照合できます。右の音声素材入りの例では `documents[]` に制作・DSP文書、`assets[]` にWAVとフィルター係数が載ります。`bindings[]` は文書内の資源IDを素材のIDに結び付けます。別のプロジェクトを開くときも、ファイル名を決め打ちせずManifestの宣言をたどります。

[a-path-into-the-chorus.ostfp](../examples/6.0/a-path-into-the-chorus.ostfp) · [04-portable-dsp.ostfp](../examples/5.4/04-portable-dsp.ostfp)

### ノートの編集と音声レンダリングを追う

![ノートの編集と音声レンダリングを追う](images/structure/ja/host-and-storage.svg)

ツールでノートの強さを80から96にする例です。試聴では再生イベントだけが変わります。保存するには、ホストがプロジェクト・選択範囲・改訂を照合し、提案をUndo可能な編集として確定して、Coreのノートに96を書き込みます。受け手は同じツールを持っていなくても、保存済みの強さで演奏できます。

*ツール構成を再現する*場合は、任意のOSTF Tools草案に従い、Production Sessionで表せるデバイスの順序、インスタンスID、バイパス、設定を保存します。ホストは未設置の機器の状態を保持し、実行できない段を知らせます。音源より前の追加ノート処理チェーンには、表現方法が引き続き検討中の部分があります。DSPの例では `devices[0].portableDspGraphId` が `dsp.json` のグラフを指定します。ここに保存するのは処理手順です。対応レンダラーにPCMを入力するとサンプルが得られ、必要なら音声素材として保存できます。

[Toolsの契約（草案）](read/ja/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) · [renderPortableDspSerial](read/ja/sdk/reference/typescript/audio.md#renderportabledspserial) · [render_portable_dsp_serial](read/ja/sdk/reference/python/audio.md#render_portable_dsp_serial)

<a id="choose-sdk"></a>

### 作りたいアプリからSDKを選ぶ

**まず、追加したい機能と、自分が編集するアプリの言語を決めます。** 曲名を表示するだけなら、既存のC++アプリにはC++版、RustアプリにはRust版を組み込めます。どちらか一方で完結します。デスクトップかサーバーかは、アプリをどこで動かすかという別の判断です。

![作りたいアプリからSDKを選ぶ](images/structure/ja/sdk-operations.svg)

| 作りたい機能 | 選び方と、最初に試すこと |
|---|---|
| 選択した小節のノートをエディターに表示する | **TypeScript／JavaScript**。Node.js 22以上で指定区間の音を読み、開始位置と音高をアプリのピアノロールに描きます。ブラウザーだけで動かしたい場合、現行の配布版が対応を宣言しているのはNode.jsです。 |
| 選んだ小節のノートを一覧にして編曲者へ渡す | **Python**。Python 3.11以上で同じ区間の音を読み、必要な項目を自分のスクリプトで出力します。手元のPCでもサーバーでも実行できます。 |
| C++製DAWで、開く前に曲名とトラックを見せる | **C++プレビュー**。プロジェクト選択画面から `.ostfp` を読み、取得した名前を画面に並べます。ホストで外部のOSTF Tools対応VST3も見つけたい場合は、同じC++版に発見用のインターフェースがあります。 |
| Rust製の曲目管理ツールで、曲を検索できるようにする | **Rustプレビュー**。`.ostf` から曲名とトラック名を取り出し、自分のアプリの検索索引に登録します。SDKが受け持つのはCoreファイルの読み取りです。 |

[区間の音を読む・JavaScript](../examples/sdk/core-note-window/read.mjs) · [同じ処理・Python](../examples/sdk/core-note-window/read.py)

#### C++とRustで同じ曲を開いてみる

デモ曲のフォルダーには、単体のCoreファイル `.ostf` と、それを梱包したプロジェクト `.ostfp` があります。今回は、この2つの入口から曲名とトラック名を取り出します。両プレビューにはOSTFP内のファイルをManifestの宣言と照合するAPIもあります。 以下は、このリポジトリの最新版を取得して、ルートフォルダーで実行します。

**C++でプロジェクト選択画面に使う情報を読む**

C++17、CMake 3.20以上、zlib、jsonconsのヘッダーを用意します。WindowsはOSの暗号機能を使い、macOS／LinuxはOpenSSL 3のCryptoライブラリも使います。下の `PATH_TO_JSONCONS_INCLUDE` は `jsoncons/json.hpp` の入ったインクルードディレクトリに置き換えてください。

```sh
cmake -S sdk/cpp -B artifacts/cpp-host -DOSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON -DOSTF_CPP_JSONCONS_INCLUDE_DIR="PATH_TO_JSONCONS_INCLUDE"
cmake --build artifacts/cpp-host --config Release --target inspect_ostfp_read_only
```

ビルドした実行ファイルに `.ostfp` を渡します。Visual Studioのように構成別のディレクトリを作る環境では、実行ファイルは `artifacts/cpp-host/Release/inspect_ostfp_read_only.exe` にあります。

```sh
./artifacts/cpp-host/inspect_ostfp_read_only examples/6.0/a-path-into-the-chorus.ostfp
```

出力JSONでは `status` が `read-only-overview`、`title` が `A path into the chorus`、`tracks[0].name` が `Lead melody` になります。自分のC++アプリでは `ostf::inspectOstfpReadOnly` の `overview` から同じ情報を取れます。 [C++サンプル](../examples/sdk/inspect_ostfp_read_only.cpp)

**Rustで曲目一覧の1行を作る**

RustとCargoを用意し、次のコマンドを実行します。サンプルは `inspect_score_overview` で `.ostf` を読み、曲名と各トラック名を表示します。

```sh
cargo run --manifest-path sdk/rust/Cargo.toml --example song_summary -- examples/6.0/a-path-into-the-chorus.ostf
```

```text
A path into the chorus
  Lead melody
```

[Rustサンプル](../sdk/rust/examples/song_summary.rs) · [inspect_score_overview](read/ja/sdk/reference/rust/score.md#inspect_score_overview)

#### 機能の有無で選ぶ場面

サビのノートの強さを変更して保存するなら、TypeScript／JavaScript版かPython版の対応する編集・保存APIを使います。C++とRustの上の例で取得できるのは表示や確認に使う情報です。外部ツールを探す段階では、C++版のVST3発見草案により、ホストがコンポーネントに対応操作の説明を照会できます。編集を採用して保存するのはホストです。 [VST3発見草案](read/ja/spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

<details>
<summary>操作別の対応表を見る（Lite・Core・OSTFP・Tools・DSP）</summary>

![操作別のSDK対応例](images/structure/ja/sdk-operations-matrix.svg)

[TypeScript · expandLite](read/ja/sdk/reference/typescript/migrate.md#expandlite) · [JavaScript · openProject](read/ja/sdk/reference/javascript/archive.md#openproject) · [Python · negotiate_draft_tool](read/ja/sdk/reference/python/tools.md#negotiate_draft_tool) · [C++ · IToolDiscovery](read/ja/sdk/reference/cpp/tools.md#itooldiscovery) · [Rust · inspect_score_overview](read/ja/sdk/reference/rust/score.md#inspect_score_overview)

</details>

<a id="apiを仕様分野から引く--find-apis-by-area"></a>

## APIを仕様分野から引く

各言語の索引では、APIを扱うデータ別に探せます。複数の形式を扱う操作は各分野に掲載します。C++とRustはプレビューです。適合性は形式系列・版・操作ごとに確認します。

[TypeScript](read/ja/sdk/reference/typescript/README.md#by-area) · [JavaScript](read/ja/sdk/reference/javascript/README.md#by-area) · [Python](read/ja/sdk/reference/python/README.md#by-area) · [C++](read/ja/sdk/reference/cpp/README.md#by-area) · [Rust](read/ja/sdk/reference/rust/README.md#by-area)

<a id="lite"></a>

### コード進行とメロディー（OSTF Lite）

セクション名、小節数、コード進行、メロディーをJSONで交換します。コード進行を表示するだけならLiteを直接読めます。 [詳しく読む](read/ja/sdk/reference/python/migrate.md#read_lite_note_window)

<a id="core"></a>

### Core

ノート、和声、テンポ、記譜、歌詞・歌唱・コーラスのトラック、演奏順をScoreに記録します。曲中の位置（演奏順に展開する前の位置）と、各回の演奏位置を区別できます。 [詳しく読む](read/ja/sdk/reference/python/score.md#read_core_visit_note_window)

<a id="project"></a>

### OSTFP

ZIPを開き、ManifestでScore、付随文書、素材を特定します。Scoreだけを抽出すると、他のメンバーは抽出結果に含まれません。 [詳しく読む](read/ja/sdk/reference/python/archive.md#open_project)

<a id="production"></a>

### Production Session · Audio Model

機器、ルーティング、テイク、オーディオの配置を記述します。Audio Modelは素材と非破壊編集の計画を結びます。レンダー前にエンジンの対応操作を確認します。 [詳しく読む](guides/ja/audio.md)

<a id="sound"></a>

### Musical Expression · Portable DSP

曲中の位置（演奏順に展開する前の位置）で表情カーブを読んだり、対応するDSPグラフをデコード済みPCMに適用したりします。グラフは処理内容を記述し、レンダラーがサンプルを生成します。 [詳しく読む](read/ja/sdk/reference/python/audio.md#render_portable_dsp_serial)

<a id="session"></a>

### Distributed Session

共有する曲・位置・状態と参加者ごとの操作権限を扱います。通信や音声配信にはホストが選んだ方法を使います。 [詳しく読む](guides/ja/sessions.md#session)

<a id="exchange"></a>

### Efficient Exchange

不足する素材の部分取得、編集提案と確定結果の交換を行います。更新のたびにプロジェクト全体を再送する必要がありません。 [詳しく読む](read/ja/sdk/reference/python/exchange.md)

<a id="generation"></a>

### Generation

入力素材、編集可能範囲、返された候補を関連付けます。採用記録から、どの候補が曲に組み込まれたかをたどれます。 [詳しく読む](read/ja/sdk/reference/python/generation.md)

<a id="tools"></a>

### OSTF Tools

任意の草案で、ツールの発見、対応操作の合意、編集提案を扱います。確定した編集は通常のScoreに保存できます。Plugin ContextとVST3の発見手順にはそれぞれの契約があります。 [詳しく読む](read/ja/sdk/reference/python/tools.md#negotiate_draft_tool)

<a id="assurance"></a>

### Implementation Profile · Reproducibility

実装が宣言した文書の版と対応操作を調べます。Evidenceで、特定の入力に対する観測結果を参照できます。 [詳しく読む](read/ja/sdk/reference/python/evidence.md)

<a id="sdk"></a>

### SDK

原本のバイトを保持し、ハッシュや診断を取得します。対象バージョン、上限、エラー条件は操作別のリファレンスを参照してください。 [詳しく読む](read/ja/sdk/reference/python/bytes.md)

[OSTF 6.0.0](read/ja/spec/6.0/SPECIFICATION.md) · [形式系列と移行](read/ja/spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

<a id="edition-and-file-versions"></a>

## 旧版ファイルとの互換性

**OSTF 6.0は規格一式の名前です。** 楽曲を作る人は、渡したい内容に合わせてLite、Core、OSTFPを選べます。版番号を意識するのは、主に読み書きするソフトを実装するときや、古いソフトと交換するときです。

- **OSTF 6.0で追加・拡張** — たとえば、プロジェクト内のファイル名を照合し、同じパスとして衝突する組み合わせを検出する規則を定めました（D6-111）。6.0で採用した変更はこの区分に掲載します。
- **OSTF 5.4から継承** — たとえば、Liteでコード進行を渡す方法は6.0でも使えます。旧版で定めた意味を保つ項目です。これだけで5.4のアプリが6.0のプロジェクト全体を開ける保証にはなりません。

OSTF Toolsのように正式採用前の提案には「草案」と表示します。

5.4で追加されたLiteは6.0にも継承されています。Coreは5.3の正式規格にも登場する、従来の .ostf です。

5.3・5.4・6.0の各Coreスキーマに、この参照を記録する欄があります。Python SDKの単体Core移行では、5.3は入力版が対応外、5.4も外部素材が未検証なら変換を保留します。いずれの場合も、元ファイルと素材フォルダはそのまま利用できます。

<details>
<summary>ファイルを読み書きする人向け：実ファイルに入る番号と移行手順</summary>

| ファイル／用途 | 実ファイルで照合する値 | 何を判断するか |
|---|---|---|
| OSTF Lite（.ostfl.json） | `format: "OSTF-Lite"`, `version: "1.0.0"` | Liteの読み取り規則を選ぶ |
| 単体のOSTF Coreファイル | `format: "OSTF"`, `version: "6.0.0"` | Coreの構造と意味を選ぶ |
| 6.0のOSTFPプロジェクト | `packageVersion: "2.0.0"`, `score.version: "6.0.0"` | 梱包目録と、中に入るCoreファイルの読み取り規則をそれぞれ選ぶ |
| 旧5.4のOSTFPを開く場合 | `packageVersion: "1.4.0"`, `score.version: "5.4.0"` | 既存プロジェクトを従来の規則で読む |

番号を分けているのは、たとえば梱包目録だけが変わったときにも、ノートやコードの解釈や以前のファイルとの交換を保つためです。6.0のプロジェクトへ書き出す場合は、SDKでLite 1.0.0を展開してCore 5.4.0を得たあと、Core 6.0.0へ明示的に移行します。JSONの数字だけを変えると、内容と読み取り規則が食い違います。SDKのリリース番号はライブラリの配布版を表します。 [正式規格](read/ja/spec/6.0/SPECIFICATION.md) · [文書ごとの対応表](read/ja/spec/6.0/CONFORMANCE_AND_VERSIONING.md)

</details>

<details>
<summary>サンプルの版を確認する</summary>

`a-path-into-the-chorus.ostfp` はCore 6.0.0／Manifest 2.0.0、`04-portable-dsp.ostfp` はCore 5.4.0／Manifest 1.4.0を使っています。

</details>
