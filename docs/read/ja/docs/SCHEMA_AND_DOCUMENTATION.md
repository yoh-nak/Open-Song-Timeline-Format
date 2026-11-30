<a id="schema-and-documentation-development-contract"></a>
# スキーマと資料の保守

[![English](../../../images/nav/lang-en.svg)](../../en/docs/SCHEMA_AND_DOCUMENTATION.md) [![日本語](../../../images/nav/lang-ja.svg)](SCHEMA_AND_DOCUMENTATION.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/SCHEMA_AND_DOCUMENTATION.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/SCHEMA_AND_DOCUMENTATION.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../SCHEMA_AND_DOCUMENTATION.md)



<a id="preserve-the-exact-baseline"></a>
## 正確なベースラインを保存する

5.4 アーカイブには 44 つのスケジュールが含まれ、そのうち 19 は現在の参照セットを構成しています。 `baseline.lock.json` 実際のファイルをピン。彼らの識別と宣言された組み合わせは、実施の権限を維持する。D6-101 は 6.0 エディションのアイデンティティを採用します。

<a id="sdk-api-declarations"></a>
## SDK API 宣言

対象の [APIインデックス](../sdk/PUBLIC_API_INDEX.md) すべての root TypeScript エクスポート、SQLite サブパス、および Python をリンクします。 `__all__` 宣言への入り口更新するには、走る。 `node tools/check_public_api_index.mjs PATH_TO_TYPESCRIPT_JS PYTHON --write` リポジトリのタイプスクリプトコピーヤーで。コマンドなしで走る `--write` 出版されたインデックスとソースを比較する。 [手術セマンティックと例](../sdk/API_REFERENCE.md)

<a id="offline-field-reference"></a>
## オフラインフィールド参照

総合版版、走り出し `python tools/package_source.py --edition` GITチェックアウトでZIP には、仕様、SDK ソース、API ガイド、例、テスト、ライセンス通知、および 1 つのコマンドから 5.4 アーカイブが含まれています。オープン `FILE_INDEX.md` 引き出されたディレクトリに走る `python tools/bootstrap_baseline.py` オリジナルの 5.4 マニュアルと例にリンクを読むことができます。

リポジトリのルートから、Python 3.11+ と Node.js 22+ で以下のコマンドを実行します。新しい出力ディレクトリを使用します。

```sh
python tools/bootstrap_baseline.py
node tools/build_native_draft_schemas.mjs ostf-edition --candidate-public-layout
```

開く `ostf-edition/reference/index.html` ブラウザで。スケジュールを選択し、フィールド名またはJSON Pointerを検索します。たとえば、STFPマニフェストを開いて、 `/$defs/score/properties/version` スコアバージョンが制限されているのを見る。フォロー A `$ref` 参考定義をオフラインで読むためのリンクです。親の物体は、必要なフィールドをリストします。条件付き部門は、独自の入力を持っています。カタログでは、各ページをバイトの長さとSHA-256によって識別します。このエディションには、オリジナルの形式で相続された家族のための5.4リリースアーカイブが含まれています。

日本語で利用する場合も同じ索引を開きます。対象のスキーマを選び、項目の制約、親の `required`、条件分岐、参照先を確認してください。時計・単位・参照の所有者や移行の意味は[規格本文](../spec/6.0/SPECIFICATION.md)で確認できます。

採用されたマスター・スペクションは、 `reference/ostf-5.4.0/docs/SPECIFICATION.md`完全なマニュアルには、以前採択された規制機関が含まれています。日本のマニュアルは実施ガイドです。例は契約を示すものであり、その規制のタイミング、所有権、範囲、または国家規則を超えることはできません。

<a id="when-selecting-a-60-change"></a>
## 6.0 の変更を選択するとき

正確な 5.4 ルール、動機づけの入力と意図された違いを記録する `spec/6.0/DECISIONS.md`」変更が明確化、オプション拡張、バグ修正、または不一致な表現の変更であるかどうかを確認します。この区別が明らかになった後、先住民ファミリー版を割り当てる。作業記録として推測スケジュールのURLを公開しないでください。

採択された変更については、規制規則、関連する構造的制限、文書間セマンティック、SDKの行動、変換/損失の説明、能力要求および例を更新します。アルゴリズムや証拠を保持して、単にそれらを説明する表現からオーディオを分離するために必要です。

<a id="offline-resolution"></a>
## オフライン解散

実施スケジュールは、明確なバージョン・トゥ・ロケーション・ファイル・レジストリを通じてロードされます。スケール `$id` そして、 `$ref` ストレッチはアイデンティティであり、ネットワークリソースを捕獲する権限ではありません。ベースのURIとフラグメント解像度セマンティックを保存し、未知の参照を空っぽの受け入れスケジュールで置き換えることを避ける。利用可能な注入のみを解決するか、明確な診断を返す。

複数のJSONキー、無限の値、数値制限、合理的なタイミング、バイト対値のアイデンティティは、明確なSDK処理を必要とします。JSON スケジュールの認証は構造的制限をカバーし、パッケージの閉鎖、参照目標、時計、保護された変更、新鮮さはセマンティックなチェックが必要です。完全な認証は、実施されていないセマンティックチェックの成功を意味するものではありません。

<a id="generating-references"></a>
## 参照を生み出す

ベースラインは提供 `tools/build_reference.py` そして、 `tools/build_manual.py`」彼らはそのリリースのファイルとセクションマップをターゲットにします。論理を調整する前に読んでください。新しいディレクトリで古いジェネレーターを実行することは6.0参照移行ではありません;固定参照ツリーを過剰に書き換えたり、現在の実施に合致するために歴史テキストを変更したりしないでください。

新しい発電機は、明確な現在のファミリー登録とドキュメントマップを採用し、安定したアンカーを生成し、すべての公開定義/フィールド/コンストラントをソースにリンクし、生成された概要から規制ソーステキストを別々に保つべきです。生成されたファイルは、声明のカバーを測定し、正確性や実行時間能力を計算しない。マークは入力アイデンティティで生産を生み出し、その入力から再生する。

<a id="documentation-layers"></a>
## ドキュメンタリー層

| 層 | 役割 |
|---|---|
| 規制規格 | 正確に観測可能な意味、時計、所有権、失敗および互換性 |
| 構造参照 | 選択されたスケジュールバージョンの完全な定義、フィールド、制限および参照 |
| SDK API 参照 | 現在の実施された公共API、入力/出力/エラーおよびバージョン範囲 |
| 日本語/英語マニュアル | 課題、統合の道、例、制限、移民の説明 |
| サンプル | 著作権入力/出力設定および別々に特定された実際の実行出力 |
| 証拠 / 状態 | 何が実行され、正確な環境、結果、未試用範囲 |

最初の有用なAPI参照は、実際の小さなSDK表面を文書化する必要があります。17 コンセプト SDK のすべての操作が実行されていることを示すページを生成しないでください。実際の実施ごとに詳細な API ドキュメンタリーを追加します。

<a id="source-licensing"></a>
## ソースライセンス

地元の固定ベースラインは、その含まれるライセンスの下に残ります。外部基準と公式ツールチェーン文書へのリンク; このリポジトリに完全な外部マニュアルをコピーしないでください。新規規格プロザと新規コードの追跡 `LICENSE-POLICY.md`.

<a id="comprehensive-inherited-materials"></a>
## 総合相続物質

地元ベースラインの準備後、ピンクされたリリースは、 [パラメーター参照](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/PARAMETER_REFERENCE.md)で、The [完全な統合マニュアル](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/COMPLETE_MANUAL.md)で、The [日本のマニュアル](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/COMPLETE_MANUAL.ja.md)そして、その [サンプルガイド](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/EXAMPLES_GUIDE.md) 彼女とともに [マシン読書カタログ](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/10cb3a405a2369315631d470aac0f1eafa3c50cb/docs/EXAMPLE_CATALOG.json)」これらを遺伝された 5.4 リファレンスとして保存します。6.0 レジストリと決定記録の変更を追跡し、プロジェクト所有の例の木に新しい使用例を置く。ルールまたはサポートされた操作が変更される場合、参考、マニュアルおよび例を組み合わせて更新します。

<a id="github-reader-editions"></a>
## GitHub資料の多言語版

全体像、APIリファレンス、資料一覧は英語、日本語、スペイン語、簡体字中国語から選べます。公開済みの規格とリリース証跡の原文を正本とします。コードブロック、公開識別子、ファイル名、診断コードは、どの版でも同じつづりです。

全体図とAPIリファレンスの入口は言語ごとに編集します。生成するページは、`tools/reader_text.json` の確認済みの表現と `tools/reader_catalog/` の該当訳を更新してください。`python tools/render_reader_editions.py collect tools/reader_catalog --pending artifacts/reader-pending.json` で未訳箇所を一覧にし、`python tools/render_reader_editions.py write tools/reader_catalog` で閲覧版を生成します。`python tools/render_reader_editions.py check tools/reader_catalog` で生成物の更新漏れを、`python tools/check_reader_editions.py` で移動先、コード、API項目の整合性を調べます。SDKが変わった場合は公開API索引を先に再生成してください。

全体像、各APIの用途と結果、規格本文の入口は個別に翻訳しています。長い解説や履歴の初訳には、CTranslate2変換版 `michaelfeil/ct2fast-m2m100_418M` のリビジョン `06bd83294674f3737eb929e501aa5beafaa229d8` のM2M100 418Mを使用しました。閲覧版の再生成はリポジトリに含まれる辞書とPythonでオフライン実行できます。数値、音楽用語、規範条項の訳を変更する場合は、採用前に原文と照合してください。
