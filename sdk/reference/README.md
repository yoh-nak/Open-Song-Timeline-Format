# OSTF SDK · 図解APIリファレンス / Illustrated API reference

使う言語を選ぶと、目的別の目次と全公開名のアルファベット順索引が開きます。「呼び出し方」は、同名の引数を宣言に従って用意したときの記法です。各項目の図を左からたどると、渡すデータ、呼ぶ操作、受け取る結果を確認できます。型の図には所属モジュールと代表フィールドを示し、直下に宣言と公開メンバーを掲載しています。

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

Choose a language above, then a task or an exact public name. Each entry pairs a data-flow or type diagram with its declaration. Follow **Example** for a source call or **Guide** for behavior, limits and supported versions. The JavaScript index contains runtime exports. TypeScript also includes type-only declarations. Native entries describe their respective preview surfaces.

API名にある `Draft` や `Candidate` は実際の識別子です。受理する文書の版、検証する条件、必要な予算は操作ごとの契約を参照してください。クラスはSDKが宣言するメンバーを掲載しています。標準ライブラリからの継承メンバーや内部モジュールは収録対象外です。

[操作別の詳しい契約](../API_REFERENCE.md) · [SDKを導入する](../../docs/guides/ja/start.md) · [SDK対応範囲](../../docs/SDK_COVERAGE_PLAN.md) · [規格書・全スキーマフィールド](../../docs/SPECIFICATION.md)
