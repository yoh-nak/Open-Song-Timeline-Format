<a id="lite-100-展開例"></a>
# Lite 1.0.0の楽曲を展開する

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/lite-expansion.md) [![日本語](../../../../images/nav/lang-ja.svg)](lite-expansion.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/lite-expansion.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/lite-expansion.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../examples/sdk/lite-expansion.md)



`expandLite(value, 16)` または `expand_lite(value, 16)` に次のJSONの論理値を渡す。

```json
{"format":"OSTF-Lite","version":"1.0.0","title":"練習曲","meter":"3/4","sections":[{"name":"A","bars":2,"chords":["Am",null],"notes":[{"at":[1,3],"duration":0.25,"pitch":69}]}],"lyrics":""}
```

期待出力はPPQ 960、全体5760 Tick、先頭小節だけにコード `lite.chord.1.1` を持つCore 5.4.0。ノートはClip内の320 Tickから240 Tick続き、ベロシティは省略される。空の歌詞文字列も1つの歌詞フレーズとして保持される。この例は未実行。

UTF-8の元ファイルからは expandLiteBytes または expand_lite_bytes を呼ぶ。結果の original は読み込んだ元バイト列を保持し、core は展開された論理値を持つ。ノートの duration を 0.25000000000000001 に置き換えた入力や、同じJSONキーを2回記述した入力は拒否される。この例も未実行。

Coreファイルとして保存する場合は convertLiteToCore または convert_lite_to_core を使う。返された output のコピーを保存し、出力識別子のバイト長とSHA-256をそのコピーに対応付ける。日本語は両SDKでUTF-8として出力する。指数表記などの違いはあり得るため、識別子は実際に出力したバイト列から取得する。この例は未実行。

この展開例のCore論理値を collapseToLite または collapse_to_lite に渡すと、既定テンポを省略し、旋律トラックがあるため melodyName に Melody を含めるのが期待結果。例えばCoreのノートIDを変更した場合は、再展開で同じIDが得られないため拒否される。この例は未実行。

独立Coreファイルから逆変換する場合は convertCoreToLite または convert_core_to_lite を使う。BPMの表記が120.10の場合、同じ十進値の120.1としてLiteに出力できる。例えば120.10000000000000001がSDKの数値型で120.1に丸められる場合は、Lite出力を返さない。この例は未実行。

CoreのノートIDだけを変更した場合の拒否例では、LiteCollapseError の reason は different-value、pointer は /tracks/0/clips/0/notes/0/id となる。この例も未実行。

最小OSTFPに同じCoreを格納した場合は、Manifestの曲名がScoreと一致し、同梱文書・素材・バインディング・メタデータ・拡張がないことを確認する。projectIdがラッパー専用と分かっている場合、その値を convertOstfpToLite または convert_ostfp_to_lite に渡せる。変換元の識別子はScore単体でなくアーカイブ全体に対応する。この例は未実行。

5.4の公式例 `03-musical-expression.ostfp` を同じAPIに渡し、入出力のURIを指定すると、拒否報告書の `losses` に次の項目が入る。空の `pointer` はExpression文書全体を指す。`04-portable-dsp.ostfp` では `production.json`、`dsp.json`、補足文書 `example.json` がこの順で返る。どちらも変換元ZIPのSHA-256とバイト長を報告書から取得できる。

```json
{ "code": "unsupported-companion", "documentPath": "expression.json", "pointer": "", "severity": "not-representable", "description": "Strict Lite collapse: source-member." }
```

両言語のConverterで、固定版の公式例と同じ3種類の損失を確認できる。次のコマンドは終了コード1で、演奏指示、Expression文書、プロジェクトIDの位置を含むJSON報告書を標準出力に返す。

```text
ostf-convert collapse-package-lite reference/ostf-5.4.0/examples/03-musical-expression.ostfp song.ostfl.json
```

Score単体を包んだ最小パッケージで、作成者がプロジェクトIDを使い捨てのラッパー用と確認できる場合は、末尾に `--wrapper-project-id ID` を指定する。厳密な変換が成立すれば新規ファイルにLiteを書き出し、終了コード0と入出力の識別情報を返す。

変換レポートが必要なら、例えば入力URIに urn:example:lite-source、出力URIに urn:example:core-output を指定する。成功時の report.source と report.output は、返された元バイト列と出力のSHA-256・バイト長に対応する。この例は未実行。

ノートIDとクリップIDを両方変更した場合、再展開後の比較では issues にそれぞれの different-value と原本上の位置が入る。同じ長さの配列内の比較で、複数の変更を独立に確認できる。この例は未実行。

入出力の識別用URIを指定した厳密な逆変換でノートIDの不一致を検出した場合、エラーの report は status が rejected となり、該当位置を identity-change として記録する。元ファイルのSHA-256は含まれ、output 項目は省略される。この例は未実行。

Manifestの曲名がScoreと異なり、ScoreのノートIDも標準の展開結果と異なる場合、拒否レポートには manifest.json の /title と、ScoreメンバーのノートIDの位置が入る。この例は未実行。

Coreの最初のノートの長さだけをSection末尾より先まで延ばした場合、逆変換は /tracks/0/clips/0/notes/0/duration を指して拒否し、変換レポートでは timing-not-representable を記載する。この例は未実行。

独立CoreのSongに副題だけを追加した場合、projectCoreToLite または project_core_to_lite に省略対象として subtitle を明示すると、成功レポートの policy は allow-loss となり、losses に /song/subtitle が入る。返された original には副題が残る。この例は未実行。

Songに languages があり、同じCoreの歌詞文書にも language がある場合、languages を明示して変換すると前者だけが損失一覧に記録され、後者はLiteの lyricLanguage に残る。この例は未実行。

両SDKで同じ入力を確認するための開発用データは [トップ > ジャスン](../../../../../sdk/fixtures/lite-cases.json) にある。入力のJSON文字列をそのままUTF-8に符号化すると、指数表記や丸め候補の元の数値表記を維持できる。期待結果は記載済みで、実行は未実施。

Python CLIでは ostf-lite expand song.lite.json song.ostf --report expand-report.json で展開し、ostf-lite collapse song.ostf restored.lite.json で厳密に逆変換する。出力名は新規ファイルを指定する。この例は未実行。

逆変換とレポートの期待結果は [トップページ > JSON](../../../../../sdk/fixtures/lite-collapse-cases.json) にも記載した。元のCoreのノートIDを書き換えたケースでは、原本の識別子と拒否理由を報告し、出力成果物を返さない。データは未実行。

Am・F・C・Gの4つのコードはLiteで表せます。このリハーサル用Coreには曲の副題と言語一覧も入っています。副題だけを省略してよい場合、SDKは /song/languages で書き出しを止めます。レポートには元のCoreのURI・バイト長・SHA-256、省略方針 allow-loss、判定 rejected が残り、出力ファイルの記録はありません。どの情報を省略するかを演奏者が決めるまでは、元のCoreを使い続けられます。

[Core](../../../../../examples/sdk/lite-projection/rehearsal.ostf) · [JavaScript](../../../../../examples/sdk/lite-projection/inspect.mjs) · [Python](../../../../../examples/sdk/lite-projection/inspect.py)

バンドに渡したいのはプロジェクト内の4つのコードです。下の例では曲の副題と言語一覧の省略を許可します。返ってくるのはコード進行を含むLiteと、省いた2項目の保存場所を示すレポートです。元データのSHA-256はプロジェクト全体を指します。録音素材や制作文書も含む場合は、元のプロジェクトを保持して拒否レポートを確認します。

[rehearsal.ostfp](../../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [JavaScript](../../../../../examples/sdk/lite-projection/project.mjs) · [Python](../../../../../examples/sdk/lite-projection/project.py)

JavaScriptのエディターで書き出し中に別の曲を開いても、レポートには書き出し開始時の入出力URIが残ります。ホストがgetterでURIを返す場合も同じです。返ってきたコード進行がどの曲のものかは、レポートの元ファイルのSHA-256で確認できます。
