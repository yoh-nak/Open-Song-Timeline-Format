# OSTFの全体像

[![English](images/nav/lang-en.svg)](OVERVIEW.md) [![日本語](images/nav/lang-ja.svg)](OVERVIEW.ja.md) [![Español](images/nav/lang-es.svg)](OVERVIEW.es.md) [![简体中文](images/nav/lang-zh.svg)](OVERVIEW.zh.md)

バンドに4小節のコード進行を渡すなら **Lite**、音符や歌詞の正確な位置を渡すなら **Core** を使います。同じ曲を別のDAWで録音やミキサー設定と一緒に開くには **OSTFP** を渡します。**OSTF Tools** は、ホストが外部エディターを発見し、選択範囲の編集を提案・確定するための任意の契約です。

![楽曲文書・制作情報・アプリ間契約の関係](images/ostf-overview-ja.svg)

<a id="一つの曲で選ぶ--follow-one-song"></a>

## 一つの曲で選ぶ

| やりたいこと | 使うもの |
|---|---|
| [Am・F・C・Gを渡す](guides/ja/score.md#lite) | Liteでコード名と位置を渡します。Lite 1.0.0の展開先はCore 5.4.0です。Core 6.0.0が必要なら展開後に移行します。 |
| [反復の2回目に別テイクを選ぶ](guides/ja/score.md#visit-note-window) | Coreでは同じ小節への各Visitに演奏位置と採用テイクが対応します。 |
| [別のDAWで歌の録音と伴奏を開く](read/ja/examples/README.md) | OSTFPでScore、制作文書、宣言済みの素材を渡します。受け手はManifestで素材の場所を調べます。 |
| [サビのアクセントを変える](read/ja/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) | ツールが変更を提案し、ホストが対象と現在状態を確認して確定し、編集済みのScoreを保存します。 |
| [サビのベースだけAIに編曲してもらう](guides/ja/sessions.md#arrange) | 編集を許す範囲を送信し、生成エンジンが返した候補を比較して採用します。 |

<a id="apiを仕様分野から引く--find-apis-by-area"></a>

## APIを仕様分野から引く

各言語の索引では、APIを扱うデータ別に探せます。複数の形式を扱う操作は各分野に掲載します。C++とRustはプレビューです。適合性は形式系列・版・操作ごとに確認します。

[TypeScript](read/ja/sdk/reference/typescript/README.md#by-area) · [JavaScript](read/ja/sdk/reference/javascript/README.md#by-area) · [Python](read/ja/sdk/reference/python/README.md#by-area) · [C++](read/ja/sdk/reference/cpp/README.md#by-area) · [Rust](read/ja/sdk/reference/rust/README.md#by-area)

<a id="lite"></a>

### Lite

小節、コード、短い旋律を軽量なJSONで交換します。コード譜を表示するだけならLiteを直接読めます。 [詳しく読む](read/ja/sdk/reference/python/migrate.md#read_lite_note_window)

<a id="core"></a>

### Core

ノート、和声、テンポ、記譜、歌詞・歌唱・コーラスのトラック、演奏順をScoreに記録します。譜面上の位置と、各回の演奏位置を区別できます。 [詳しく読む](read/ja/sdk/reference/python/score.md#read_core_visit_note_window)

<a id="project"></a>

### OSTFP

ZIPを開き、ManifestでScore、付随文書、素材を特定します。Scoreだけを抽出すると、他のメンバーは抽出結果に含まれません。 [詳しく読む](read/ja/sdk/reference/python/archive.md#open_project)

<a id="production"></a>

### Production Session · Audio Model

機器、ルーティング、テイク、オーディオの配置を記述します。Audio Modelは素材と非破壊編集の計画を結びます。レンダー前にエンジンの対応操作を確認します。 [詳しく読む](guides/ja/audio.md)

<a id="sound"></a>

### Musical Expression · Portable DSP

譜面上の位置で表情カーブを読んだり、対応するDSPグラフをデコード済みPCMに適用したりします。グラフは処理内容を記述し、レンダラーがサンプルを生成します。 [詳しく読む](read/ja/sdk/reference/python/audio.md#render_portable_dsp_serial)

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
