# OSTF SDK · 図解APIリファレンス / Illustrated API reference

[全体図からAPIの仕様分野を選ぶ / Find APIs from the OSTF ecosystem map](../../docs/OVERVIEW.md)

「選択範囲で何が鳴るか知りたい」「同じ音を刻みたい」「アクセントだけ変えたい」など、作りたい機能からAPIを選べます。各言語の **目的から探す** は最初に呼ぶ関数への近道です。個別の項目では、使う場面、得られる音楽データや判断材料、呼び出し方の順に読めます。

| やりたいこと | 図で確認すること | 操作例 |
|---|---|---|
| 選択範囲で鳴っている音を調べる | 選択前から伸びるノートと、区間に重なる打楽器 | [Coreの範囲検索（Python）](python/score.md#read_core_note_window) |
| リピートの2回目に鳴るテイクを調べる | 同じ譜面位置の別テイクと、演奏順の開始・終了 | [演奏順の区間検索（Python）](python/score.md#read_core_visit_note_window) |
| 繰り返しの2回目だけ伴奏を休ませる | メロディーは同じ位置で鳴り、2回目のリズムだけが休む | [Part別の演奏図と実行例](../../docs/guides/ja/score.md#visit-parts) |
| 持続音を2回に刻む | 同じ音高の2つの発音と、その間の休符 | [ノート分割（TypeScript）](typescript/tools.md#writedraftcorenotesplits) |
| 音の位置を保ってアクセントを変える | 選択した音と、そのまま残る音の強さ | [ベロシティ編集（JavaScript）](javascript/tools.md#writedraftcorenotevelocities) |
| 表情カーブを読み、発音の強さを提案する | 曲に保存された強さと、energyから求めた強さの違い | [表情レーン](python/audio.md#sample_expression_source_lane) · [ベロシティ解釈](python/audio.md#interpret_expression_velocity) |
| 選んだ2拍の再生時間を表示する | テンポ変更をまたぐtickと秒の関係 | [経過秒数（C++）](cpp/archive.md#ostfelapsedscoreseconds) |
| 4小節のコード進行を表示する | Am・F・C・Gの開始位置と長さ | [Liteの展開（Python）](python/migrate.md#expand_lite) · [コード区間（C++）](cpp/archive.md#ostfharmonyspan) |
| PCMにゲインとディレイをかける | 信号の極性、振幅、出力の遅れ | [直列DSPのレンダー（Python）](python/audio.md#render_portable_dsp_serial) |

| 言語 / Language | 最初に試せる操作 | 収録範囲 |
|---|---|---|
| [TypeScript](typescript/README.md) | 元のバイト列を保持し、識別情報を得る | パッケージの公開関数・クラス・型・定数とSQLiteサブパス |
| [JavaScript](javascript/README.md) | 2トラックの譜面から選択範囲のノートを得る | ESモジュールとしてインポートできる実行時API |
| [Python](python/README.md) | トラックを指定し、ノートと打楽器のスロットを読む | `ostf_sdk.__all__` と公開クラスの宣言メンバー |
| [C++](cpp/README.md) | 上限を決めてバイト列をコピーする | プレビューの公開ヘッダー。任意のVST3草案も収録 |
| [Rust](rust/README.md) | 指定範囲をコピーし、エラーを呼び出し元に返す | プレビューのクレートルートの宣言・再公開項目と固有メソッド |

## 譜面の選択範囲を読む例

ピアノロールで **360 tickから600 tickの手前まで** を選んだ場面です。メロディーのノートは選択の前に始まり、後まで伸びています。検索結果にはその元の長さが残ります。リズムの最後の行は音高の代わりに打楽器のスロット `brush` を持ちます。

![480 PPQの曲。選択範囲は360から600までで、採用中のメロディーと2つのリズムノートに重なる。](../../docs/images/workshop/core-note-window.svg)

[TypeScript](typescript/score.md#readcorenotewindow) · [JavaScript](javascript/score.md#readcorenotewindow) · [Python](python/score.md#read_core_note_window) · [入力譜面と実行例](../../examples/sdk/core-note-window/)

## How to use the reference

Choose a language above, then a task or an exact public name. Start with the musical goal and outcome at the top of an entry. Piano-roll views, chord charts and sample plots illustrate selected operations. Signatures and return types are searchable text. Follow **Example** for a source call or **Guide** for behavior, limits and supported versions. The JavaScript index contains runtime exports. TypeScript also includes type-only declarations. Native entries describe their respective preview surfaces.

API名にある `Draft` や `Candidate` は実際の識別子です。受理する文書の版、検証する条件、必要な予算は操作ごとの契約を参照してください。クラスはSDKが宣言するメンバーを掲載しています。標準ライブラリからの継承メンバーや内部モジュールは収録対象外です。

[操作別の詳しい契約](../API_REFERENCE.md) · [SDKを導入する](../../docs/guides/ja/start.md) · [SDK対応範囲](../../docs/SDK_COVERAGE_PLAN.md) · [規格書・全スキーマフィールド](../../docs/SPECIFICATION.md)
