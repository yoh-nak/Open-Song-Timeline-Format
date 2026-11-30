# OSTFの全体像 / How OSTF fits together

**コード進行を渡したいだけならLiteから、ノートや歌詞の正確な位置を渡すならCoreから始められます。** 同じ曲を録音素材やミキサー設定と一緒に開くにはOSTFPを使います。OSTF Toolsは、対応するホストで外部ツールを発見し、選択ノートなどに対する操作をやり取りするための任意の契約です。

![LiteをCoreに展開し、必要ならScoreと素材をOSTFPに梱包する。下段は任意の制作文書、ホストとツールや他の参加者の間の契約、それらを扱うSDK。](images/ostf-overview.svg)

Read the map from the task you have. **Lite** carries a compact song, **Core** describes the score, and **OSTFP** packages a score with its declared resources. A host can use **OSTF Tools** to negotiate edits, **Distributed Session** to coordinate participants, or **Generation** to exchange requests and candidates. The labels below group SDK entries by the material they handle. They are reading aids. Actual conformance is declared per document family, version and operation. [OSTF 6.0.0](../spec/6.0/SPECIFICATION.md) · [19系列の対応表 / Format families](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合)

## 一つの曲で選ぶ / Follow one song

| やりたいこと | この場面で選ぶもの | 試す |
|---|---|---|
| Am・F・C・Gの4小節をバンドに送る | **Lite**でコード名と位置を渡す。Lite 1.0.0の展開先はCore 5.4.0。Core 6.0.0にする場合は続けて移行する。 | [コード譜から始める](guides/ja/score.md#lite) |
| 2回目のサビで別テイクのどの音が鳴るか表示する | **Core**の有限演奏プランを読む。元の譜面位置が同じ音にも、各回の演奏位置がある。 | [演奏順の例と図](guides/ja/score.md#visit-note-window) |
| 歌の録音と伴奏を別のDAWで開く | **OSTFP**でScore、制作文書と宣言済み素材を渡す。受け手はManifestから必要な資源を解決する。 | [開けるデモ曲とプロジェクト](../examples/README.md) |
| 外部ツールからサビのノートの強さを変える | **OSTF Tools**でホストと操作を合意し、変更を提案する。ホストが対象と現在状態を確認して確定し、結果をScoreに保存する。 | [相互運用の草案と実装範囲](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md) |
| サビのベースだけAIに編曲してもらう | **Generation**で対象範囲を指定して依頼し、戻った候補を比較して採用する。音を作るのは選んだ生成エンジン。 | [部分アレンジの例](guides/ja/sessions.md#arrange) |

## APIを仕様分野から引く / Find APIs by area

各言語の索引では分野名を開くと該当する公開APIを一覧できます。個別項目の「仕様分野」からここへ戻れます。たとえばLiteからCoreへの変換は両方の分野に載ります。C++とRustはプレビューで、掲載範囲は言語ごとに異なります。

[TypeScript](../sdk/reference/typescript/README.md#by-area) · [JavaScript](../sdk/reference/javascript/README.md#by-area) · [Python](../sdk/reference/python/README.md#by-area) · [C++](../sdk/reference/cpp/README.md#by-area) · [Rust](../sdk/reference/rust/README.md#by-area)

### Lite

小節、コード、短い旋律などを軽量なJSONで交換します。表示用の音を得るだけならLiteを直接読み、通常のScoreを必要とする操作では変換先の版を選びます。 [Liteの範囲検索](../sdk/reference/python/migrate.md#read_lite_note_window)

### Core

単体のScoreにノート、テンポ、和声、記譜、歌詞・歌唱・コーラスのトラック、演奏順を記述します。音高付きノートの番号と時間位置を読む操作はここから選べます。 [元の譜面位置を読む](../sdk/reference/python/score.md#read_core_note_window) · [演奏順で読む](../sdk/reference/python/score.md#read_core_visit_note_window)

<a id="project"></a>

### OSTFP

プロジェクトのZIPを開き、ManifestでScore、付随文書、素材の所在と識別情報を照合します。Scoreだけを取り出すときは、梱包されていた音声や制作設定の扱いも確認します。 [プロジェクトを開く](../sdk/reference/python/archive.md#open_project) · [素材入りの例](../examples/README.md)

### Production

Production Sessionは機器、ルーティング、テイクやオーディオの配置を表し、Audio Modelは素材と非破壊編集の計画を結びます。保存された計画を読むAPIと、実際に処理を実行できるエンジンの対応範囲は個別に確認します。 [音声編集の手順](guides/ja/audio.md)

<a id="sound"></a>

### Expression & DSP

Musical Expressionは譜面位置に沿った表情、Portable DSPはサンプル列を処理するグラフを扱います。表情からベロシティを提案する場合と、デコード済みPCMにゲインやディレイを掛ける場合とで入口が異なります。 [表情を読む](../sdk/reference/python/audio.md#sample_expression_source_lane) · [PCMを処理する](../sdk/reference/python/audio.md#render_portable_dsp_serial)

<a id="session"></a>

### Distributed Session

複数の演奏者がどの曲・位置・状態を共有するか、誰にどの操作が許されるかを扱います。遠隔通信や音声配信の方法はホストが選べます。 [離れた参加者との同期](guides/ja/sessions.md#session)

<a id="exchange"></a>

### Efficient Exchange

参加者間で不足する素材の一部を要求したり、差分の提案・確定結果を交換したりする契約です。大きなプロジェクト全体を再送せず更新を渡したいときに使います。 [差分とトランザクションのAPI](../sdk/reference/python/exchange.md)

### Generation

生成の入力、依頼、候補、採用の記録を扱います。元のScore、編集を許す範囲、採用する候補を結び付けることで、異なる生成サービスを制作に組み込めます。 [候補を検査するAPI](../sdk/reference/python/generation.md)

<a id="tools"></a>

### OSTF Tools

ホストと独立したツールの間で、発見、対応能力の合意、編集提案を行う任意の相互運用草案です。確定済みの音楽データは通常のScoreとして読めます。5.4から継承したPlugin Contextと、この草案のVST3発見手順にはそれぞれの契約を適用します。 [Tools草案](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md) · [対応操作を合意するAPI](../sdk/reference/python/tools.md#negotiate_draft_tool)

<a id="assurance"></a>

### Profiles & Evidence

Implementation Profileで実装が扱う操作と版を照合し、ReproducibilityやEvidenceで特定の入力に対する観測結果をたどれます。 [検証と能力宣言のAPI](../sdk/reference/python/evidence.md) · [SDK対応範囲](SDK_COVERAGE_PLAN.md)

<a id="sdk"></a>

### SDK utilities

元のバイト列の保持、ハッシュ、診断、SDKバージョンなど、複数の形式で共用する実装部品です。呼び出しに必要な上限、対象の版、エラーは個別APIで確認できます。 [原本と診断を扱うAPI](../sdk/reference/python/bytes.md)
