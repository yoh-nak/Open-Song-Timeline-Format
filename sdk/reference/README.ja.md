# OSTF SDK 図解APIリファレンス

[![English](../../docs/images/nav/lang-en.svg)](README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](README.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](README.zh.md)

[アプリの用途からSDKを選ぶ（C++・Rustの実行例付き）](../../docs/OVERVIEW.ja.md#choose-sdk)

作りたい音楽機能、またはお使いのプログラミング言語からAPIを選べます。各項目で使う場面、得られる結果、呼び出し方を確認できます。全体図では、その操作が扱うOSTFの分野を確認できます。 [OSTFの全体図](../../docs/OVERVIEW.ja.md)

[機能別API構成とSDK 1.0への移行案](../../docs/read/ja/sdk/API_ARCHITECTURE.ja.md)

<a id="lite-stable-scope"></a>

## OSTF Liteの安定範囲

SDK 1.0の安定契約は、TypeScript・JavaScript・PythonでのLite 1.0.0からCore 5.4.0への展開と、仕様で定めた範囲のCore・OSTFPからLiteへの変換を対象とします。内容がLite形式なら、旧拡張子 `.ostfl.json` のファイルも原本のバイト列を保持して展開します。Core 6.0への移行は別工程です。

保存前に結果を確認できます。`complete` は省略なしの候補、`partial` は明示的に許可した項目を省いた候補、`rejected` は候補なしの診断です。楽曲データはSDK間で比較でき、出力バイト列は各SDKのレポートで照合できます。

[展開契約](../API_REFERENCE.md#lite-expansion) · [Coreの変換結果](../API_REFERENCE.md#core-to-lite-result) · [OSTFPの変換結果](../API_REFERENCE.md#ostfp-to-lite-result)

## プログラミング言語別

| 言語 | 収録範囲 |
|---|---|
| [TypeScript](../../docs/read/ja/sdk/reference/typescript/README.md) | 公開関数・クラス・型・定数とSQLiteのサブパス。 |
| [JavaScript](../../docs/read/ja/sdk/reference/javascript/README.md) | ESモジュールとして実行時に利用できる公開名。 |
| [Python](../../docs/read/ja/sdk/reference/python/README.md) | `ostf_sdk.__all__` の公開名と、公開クラスが宣言するメンバー。 |
| [C++](../../docs/read/ja/sdk/reference/cpp/README.md) | プレビューの公開ヘッダーと任意のVST3発見草案。 |
| [Rust](../../docs/read/ja/sdk/reference/rust/README.md) | プレビューのクレートが公開する項目、再エクスポート、固有メソッド。 |

<a id="how-to-use-the-reference"></a>

## 目的からAPIを探す

| API | 使う場面 |
|---|---|
| [read_core_note_window](../../docs/read/ja/sdk/reference/python/score.md#read_core_note_window) | 選択区間で鳴っている音を調べる |
| [read_core_visit_note_window](../../docs/read/ja/sdk/reference/python/score.md#read_core_visit_note_window) | 繰り返しで採用されるテイクを調べる |
| [writeDraftCoreNoteSplits](../../docs/read/ja/sdk/reference/typescript/tools.md#writedraftcorenotesplits) | 持続音を2回の発音と休符に分ける |
| [writeDraftCoreNoteVelocities](../../docs/read/ja/sdk/reference/javascript/tools.md#writedraftcorenotevelocities) | 選択した音だけアクセントを変える |
| [sample_expression_source_lane](../../docs/read/ja/sdk/reference/python/audio.md#sample_expression_source_lane) | 演奏の表情カーブを読む |
| [interpret_expression_velocity](../../docs/read/ja/sdk/reference/python/audio.md#interpret_expression_velocity) | 表情からベロシティを提案する |
| [ostfElapsedScoreSeconds](../../docs/read/ja/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds) | テンポ変更をまたぐ2拍を秒で表示する |
| [OstfHarmonySpan](../../docs/read/ja/sdk/reference/cpp/archive.md#ostfharmonyspan) | コード区間をタイムラインに表示する |
| [expand_lite](../../docs/read/ja/sdk/reference/python/migrate.md#expand_lite) | LiteファイルをScoreに展開する |
| [render_portable_dsp_serial](../../docs/read/ja/sdk/reference/python/audio.md#render_portable_dsp_serial) | PCMに対応するゲインとディレイを掛ける |

<a id="譜面の選択範囲を読む例"></a>

## 選択範囲ではどの音が鳴る？

480 PPQのピアノロールで360 tickから600 tickの手前までを選びます。メロディーは選択より前に始まり、後まで伸びています。結果には元の開始位置と長さが残ります。リズムの最後の音は音高の代わりに打楽器スロット `brush` を持ちます。

![選択範囲に重なる旋律と打楽器](../../docs/images/api/ja/core-note-window.svg)

[TypeScript](../../docs/read/ja/sdk/reference/typescript/score.md#readcorenotewindow) · [JavaScript](../../docs/read/ja/sdk/reference/javascript/score.md#readcorenotewindow) · [Python](../../docs/read/ja/sdk/reference/python/score.md#read_core_note_window) · [2回目だけ伴奏を休ませる例](../../docs/guides/ja/score.md#visit-parts)

`Draft` や `Candidate` は実際の公開名の一部です。受理する版、上限、診断は操作別の契約で確認できます。

[操作別の契約](../../docs/read/ja/sdk/API_REFERENCE.md) · [SDKの導入](../../docs/guides/ja/start.md) · [SDK対応範囲](../../docs/read/ja/docs/SDK_COVERAGE_PLAN.md) · [規格と全フィールド](../../docs/read/ja/docs/SPECIFICATION.md)
