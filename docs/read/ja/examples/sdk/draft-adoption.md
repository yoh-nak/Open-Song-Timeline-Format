<a id="ostf試作版の候補採用サンプル"></a>
# 試作形式の候補を採用する

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/draft-adoption.md) [![日本語](../../../../images/nav/lang-ja.svg)](draft-adoption.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/draft-adoption.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/draft-adoption.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../examples/sdk/draft-adoption.md)



SDKをビルドしてから、リポジトリのルートで実行します。Node.jsのサンプルは、新しいディレクトリに試作OSTFPのペア、コンテキスト、要求、結果文書とSQLiteデータベースを生成します。

```text
node examples/sdk/draft-adoption.mjs draft-adoption-output
python examples/sdk/draft_adoption_replay.py draft-adoption-output
```

Node.jsは作例ScoreのNoteのピッチを60から62に変更した候補を採用します。コンテキスト、要求、結果文書を検査し、候補ZIPと採用記録をSQLiteへ同時に保存します。2回目の採用呼び出しでは `replayed: true` を確認します。

Pythonは同じDBを開き、出力された元ファイルを使って同じ採用IDを再送します。採用記録が再利用され、DB内の完全ZIPが `candidate.ostfp` と一致することを確認します。`request.json`、`outcome.json`、コンテキストJSONの空白を変更すると、完全バイト識別子が変わります。

このサンプルはリポジトリ内のZIPライターを使って試作パッケージを作ります。採用操作にはSDKの公開APIを使用します。作例の音符変更は手作業で記述した入力です。
