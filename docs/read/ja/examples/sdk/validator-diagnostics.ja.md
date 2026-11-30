# ValidatorでOSTFとOSTFPの診断を読む

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/validator-diagnostics.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](validator-diagnostics.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/validator-diagnostics.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/validator-diagnostics.ja.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../examples/sdk/validator-diagnostics.ja.md)



固定5.4と6.0候補を扱う開発版SDKをインストールした環境で実行します。npm版とPython版は同じコマンド名で起動できます。両方を検証する場合は、それぞれのインストール環境で同じ入力を使います。

```sh
ostf-validate --auto-core score.ostf
ostf-validate --auto project.ostfp
```

単体ScoreはJSON本文、パッケージはZIP内のManifestから版を判定します。版が既知なら、固定版には `--core` またはファイル名だけの検証、候補には `--candidate-core` または `--candidate` を使って同じ検証に直接進めます。

```mermaid
flowchart TD
    Input["単体Score または OSTFP"] --> Read["入力を制限付きで読み取る"]
    Read -->|読み取り失敗| Io["input"]
    Read --> Detect["JSON本文またはManifestで版を判別"]
    Detect -->|判別失敗・未対応版| Format["format-detection"]
    Detect -->|固定5.4| Baseline["固定版の検証"]
    Detect -->|候補6.0| Candidate["候補版の検証"]
    Baseline --> Report["診断と終了コードを確認"]
    Candidate --> Report
```

## Audio Modelの診断と保留Render

`ostf-validate --audio-model --auto project.ostfp` は、Audio Modelの診断位置と前提の不備で検査を保留したRenderを出力します。両SDKのAPI例も参照できます。[Audio Modelの使用例](ostfp-audio-model.md#candidate-ostfp-200)

## 診断の例

次の2件は隔離インストールしたnpm版・Python版に同じファイルを渡し、終了コード1と同一のJSONを確認したものです。

**草案Core `6.0.0-draft.1` を `--auto-core` に渡した場合**

```json
{
  "reportVersion": 1,
  "stage": "format-detection",
  "diagnostics": [],
  "error": {
    "code": "SDK.UNSUPPORTED_FORMAT",
    "message": "Expected an OSTF Core 5.4.0 or 6.0.0 Score."
  }
}
```

作成元が使った版を確認します。草案ファイルを候補形式にするときは、該当するConverterの移行操作を使います。

**候補Coreの `ppq` が0の場合**

```json
{
  "reportVersion": 1,
  "stage": "candidate-core",
  "diagnostics": [],
  "error": {
    "code": "SDK.INVALID_STRUCTURE",
    "message": "Expected song.title and integer ppq in [1, 960000]."
  }
}
```

この入力は候補版として判別済みです。作成元で `ppq` を有効な値に修正し、再検査します。候補OSTFPで `SDK.INVALID_MANIFEST` が出た場合は、同梱文書の版、Score・Productionへの参照、SHA-256を確認します。診断の分岐や自動処理には `stage` と `error.code` を使い、人向けの `message` は詳細の確認に使います。

候補ScoreのChorusが存在しないVocalを参照する場合は `SDK.UNRESOLVED_RESOURCE` を返します。単体Scoreの段階は `candidate-core`、OSTFPでは `candidate-package` です。宣言の形がスキーマに適合していても、実際のVocalが定義されている必要があります。作成元でChorusの `memberTrackIds` と同じSpecial Tracks内のVocalのIDを照合してください。

候補単体ScoreのInterchange Sourceで `SDK.UNRESOLVED_RESOURCE` が出たら、`interchange.sources[].resourceId` に対応するIDが `resources` にあるか確認します。`SDK.STALE_ARTIFACT` が出たら、Sourceと資源宣言の `sha256` を照合します。素材自体のSHA-256検査には、素材を束縛したOSTFPを検証します。

## MIDIテイクの選択を確認する

`ostf-validate --auto-core examples/sdk/midi-take-selection.candidate.ostf` で、録音したクリップを保持しつつ、無音のCompを選んだScoreを検査できます。サンプルをコピーして `activeCompId` を `"absent"` に変えると、Validatorは終了コード1と `unresolved-active-comp` を返します。JSON Pointerは `/takeGroups/0/activeCompId` です。同じScoreを格納したOSTFPを `--auto` で検査すると、診断の `memberPath` にはManifestで指定したScoreのパスが入ります。[候補Score](../../../../../examples/sdk/midi-take-selection.candidate.ostf)

同じ選択を持つ固定版OSTFPでは、`ostf-convert plan-migration project.ostfp` で移行可否を調べられます。参照切れの場合は終了コード1となり、`blockers` の各項目から `path` と `pointer` をたどれます。`migrate-draft` もこの段階で終了するので、入力と既存の出力ファイルを保持できます。

## 音声Compの端数フレームを確認する

`ostf-validate --audio-take-groups --auto project.ostfp` で、保存した出力Regionと元のTakeを比較できます。例えば100フレームの素材を3 Tickに割り当て、中央の1 Tickだけを使う場合、理想的な開始位置は100/3、終了位置は200/3フレームです。開始を33、長さを34フレームとして保存すると、ゲインとフェードが一致していても、保存区間 [33, 67) と理想区間の間に差が生じます。

この例の診断は `crop-phase-differs` です。出力Regionを示す `pointer` と、診断内の `cropCheck.idealFrameRange` を一緒に参照してください。

```json
{
  "start": { "numerator": "100", "denominator": "3" },
  "end": { "numerator": "200", "denominator": "3" }
}
```

分子・分母は10進整数の文字列です。端点は元素材のフレーム座標で、終了位置を含みません。診断は両区間の差を示します。ホストが採用した丸め方式はファイルの作成側で確認してください。

## 終了コード

| 終了コード | 扱い |
|---|---|
| `0` | 指定した検証が通過。 |
| `1` | 形式の判別または検証で問題を検出。JSONの `stage`、`error`、`diagnostics` を記録。 |
| `2` | ファイルの読み取り失敗またはコマンドの使い方の誤り。読み取り失敗はJSONの `input`、使い方の誤りは標準エラーを確認。 |

[Validatorの利用手順](../../sdk/README.md#ostfp-validator-cli) · [候補の版照合と適合性](../../spec/6.0/CONFORMANCE_AND_VERSIONING.md#coremanifestproductionの版照合)
