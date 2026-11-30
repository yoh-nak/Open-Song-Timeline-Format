# Codex・Claude Codeでコード進行ビューアを作る

[![English](../../images/nav/lang-en.svg)](../en/build.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/build.md) [![Español](../../images/nav/lang-es.svg)](../es/build.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/build.md)

練習したい小節を見つけやすくするため、コードの開始と終了を表示する小さなリハーサル用ツールを作ります。どちらか一方の開発アシスタントを選び、同じ入力、SDK、合格条件で試せます。

[Codexで作る](#codex) · [Claude Codeで作る](#claude) · [そのまま渡せる依頼文](#task) · [自分のターミナルで結果を確認する](#check)

## 始める前に

[SDKをインストール](start.md)してから、[4小節のコード進行を読む実習](score.md#first-chart)で入力ファイルと見本のプログラムを用意します。次の2つの資料も `ostf-lab` に `API_REFERENCE.md`、`SCOPE.json` の名前で保存してください。

[インストール実習](start.md) · [APIリファレンス](../../read/ja/sdk/API_REFERENCE.md) · [SDKの対応範囲](../../../sdk/SCOPE.json)

<a name="codex"></a>

## Codexで作る

![Codexをostf-labで起動し、配布版APIとLiteファイルを読み、コードの終了Tickを追加する作業を依頼する図。](../../images/onboarding/codex-ja.svg)

ターミナルを `ostf-lab` で開いた状態で次を実行し、初回は画面に従ってサインインします。下の依頼文を入力し、提案された変更では、入力ファイル名が引数から渡され、終了Tickを `start + duration` から計算している箇所を確認します。 [Codex CLIの導入・起動（公式）](https://developers.openai.com/codex/cli/)

```sh
codex
```

[そのまま渡せる依頼文](#task)

<a name="claude"></a>

## Claude Codeで作る

![Claude Codeを同じフォルダーで起動し、見本に基づく実装と、最後のコードだけ違う入力での比較を依頼する図。](../../images/onboarding/claude-ja.svg)

`ostf-lab` のターミナルで次を実行し、初回はサインインの案内に従います。下の依頼文を入力してください。変更内容の提示後に「最後のGをDmにしたコピーを使って同じコマンドを実行し、違った行を見せて」と頼むと、入力に応じて変わることを確かめられます。 [Claude Codeの導入・起動（公式）](https://code.claude.com/docs/en/quickstart)

```sh
claude
```

<a name="task"></a>

## そのまま渡せる依頼文

> このフォルダーの API_REFERENCE.md、SCOPE.json と chart の見本を読んでください。導入済みのOSTF SDK 0.6.0と同じ言語で、見本を残し、新しい rehearsal.mjs または rehearsal.py を作成してください。引数にLite 1.0.0のファイルを受け取り、SDKで展開し、各和音の区間を曲のTickで「[開始,終了) ラベル」と1行ずつ表示してください。上限は見本と同じ65536バイト・128イベントです。入力は読み取り専用とします。four-bars.ostfl.json、最後のGをDmに変えたコピー、不正入力の3件を実行し、変更したファイル、実行コマンド、標準出力と終了コードを報告してください。

<a name="check"></a>

## 自分のターミナルで結果を確認する

実装に使った言語のコマンドを1つ実行します。`[開始,終了)` の終了は次のコードへ切り替わる位置です。この変換例では四分音符が960 Tickで、4/4の1小節は3840 Tickになります。

**Node.js**

```sh
node rehearsal.mjs four-bars.ostfl.json
```

**Python · Windows**

```powershell
.\.venv\Scripts\python.exe rehearsal.py four-bars.ostfl.json
```

**Python · macOS / Linux**

```sh
.venv/bin/python rehearsal.py four-bars.ostfl.json
```

```text
[0,3840) Am
[3840,7680) F
[7680,11520) C
[11520,15360) G
```

<details>
<summary>見本と見比べる（出力箇所の参考解）</summary>

見本のループ内にある出力の1行を、`rehearsal` のコピーで次のように変えると同じ結果になります。

```js
console.log(`[${chord.start},${chord.start + chord.duration}) ${chord.label}`);
```

```python
print(f"[{chord['start']},{chord['start'] + chord['duration']}) {chord['label']}")
```

</details>

| 入力 | 期待する結果 |
| --- | --- |
| 元の4小節 | 下記の4行。元ファイルのバイトは実行前後で同一。 |
| コピーで `sections[0].chords[3]` を `Dm` に変更 | 最後の行だけ `[11520,15360) Dm`。 |
| `{}` だけを保存したJSON | エラーを表示し、0以外の終了コードを返す。 |

この範囲を読めれば、コード表示だけを第三者のDAWやプラグインに組み込めます。演奏や音声合成を扱う場合は、次の作例から必要な範囲だけ選んでください。

[目的別の実装図へ](start.md#choose) · [処理前後を聴く](workshop.md) · [DAW・VST3開発の資料（日本語）](../../read/ja/docs/AI_DEVELOPMENT_GUIDE.ja.md)
