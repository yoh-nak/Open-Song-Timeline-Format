<a id="diagnose-an-ostf-capture-from-a-daw"></a>
# DAWから取得したOSTFデータの診断

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) [![日本語](../../../../../images/nav/lang-ja.svg)](DAW_DIAGNOSTICS.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md)



DAWアダプターで、正しい段階のOSTFPが保存されたか、元の録音が保たれたか、音声が期待した位置に書き出されたかを調べます。6つのサンプルは合成データで、オフラインで実行できます。

<a id="diagnostic-fixture"></a>

<a id="run-the-six-sample-captures"></a>
## 6つのサンプルを検証する

このリポジトリのPython SDKを使い、リポジトリのルートで実行します。仮想環境を有効にしてから、下のコマンドで開発用SDKをインストールします。

```sh
python -m pip install -e sdk/python
python tools/bootstrap_baseline.py
```

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics --check
```

最初のコマンドは、1つずつ異常を含む12 kHzのデータを6例作ります。次のコマンドは、検証ツールの終了コードとJSONを `expectations.json` の期待値と照合し、全例の結果をまとめて表示します。サンプルの検証が成功すれば、仕込んだ異常をすべて検出できています。

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics-48k --sample-rate 48000
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics-48k --check
```

48 kHzのサンプルでも同じ6種類の診断を試せます。サンプルレートの不一致例では、検証ツールの期待値が48 kHzで、実際のWAVは12 kHzです。JSONレポートで、検証対象のサンプルレートを確認できます。

| 取得データの問題 | 期待するコード | 確認する項目 |
| --- | --- | --- |
| チャンネル別WAVの欠落 | `capture-files-missing` | 不足しているファイルを示す `missingFiles` |
| サンプルレートの不一致 | `wav-format-mismatch` | 音声形式を示す `expected` そして、 `observed` |
| 段階の異なるOSTFP | `archive-state-mismatch` | 不一致を示す `stage` そして、 `part` |
| Undoが古い改訂番号を参照 | `save-trace-mismatch` | 不一致を示す `step` そして、 `field` |
| タイミング承認の使い回し | `review-acceptance-failed` | 対象の `step`, `stage` そして、 `reason` |
| 証跡JSONの構文不正 | `capture-json-invalid` | 対象の `file`, `line` そして、 `column` （構文エラーの場合） |

<a id="capture-json-diagnostics"></a>

<a id="read-a-capture-error"></a>
## 取得データのエラーを読む

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify tempo-diagnostics/stale-undo \
  --save-trace tempo-diagnostics/stale-undo/save-trace.json --diagnostics-json
```

この例は終了コード2を返し、標準エラーにJSONオブジェクトを1つ出力します。拒否されたUndoが使った改訂番号を確認できます。まず `expected` そして、 `observed` を比較してから、アダプターを再実行します。

検証ツールはモノラル16ビットPCMを読みます。標準WAVヘッダーと、整数PCMのサブタイプで有効ビット数が16のWAVE_FORMAT_EXTENSIBLEヘッダーに対応します。サンプル値とWAVの構造を照合するため、サンプル値が一致していても、バイトレートの不整合、データチャンクの重複、RIFFコンテナ外の余分なバイトは次のエラーになります。

```text
wav-invalid
```

別の診断コード `stem-pcm-mismatch` の場合は、 `frame` に許容範囲を初めて外れたフレームが入ります。チャンネル別WAVの全区間が別の参照出力と一致すると、 `referenceMatches` に、一致した出力名が入ります。他の編集者の保存とUndoの出音が同じなら、複数の名前が入ることがあります。

<a id="require-adapter-evidence"></a>

<a id="require-evidence-from-a-daw-adapter"></a>
## DAWアダプターの証跡を必須にする

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py prepare tempo-input-48k --sample-rate 48000
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py run-adapter tempo-input-48k daw-capture \
  --adapter ./my-daw-adapter.py --require-evidence --diagnostics-json
```

出音に加えて、保存競合、Undo、競合前後のタイミング承認を確認する試験で、このオプションを使います。

| 必須ファイル | 記録内容 |
| --- | --- |
| `save-trace.json` | 保存、保存競合、Undo、Redoの改訂履歴 |
| `review-proof.json` | 競合前と競合後のタイミング承認記録 |
| `tempo.musicxml` | 承認に使った元のMusicXML |

不足しているファイルはまとめて表示されます。確認に使えるよう、出力フォルダは残ります。既定では提出された証跡を照合します。必須のOSTFP、WAV、取得メタデータがそろっていれば、証跡ファイルを省略できます。

<a id="replay-capture-report"></a>

<a id="replay-a-retained-capture-report"></a>
## 保存済みのキャプチャー報告を再検証する

検証またはアダプター実行のJSON出力を採取ファイルと一緒に保存してください。再検証では、報告に記録されたJavaScript、保存履歴、タイミング承認の検査を繰り返します。保存履歴や承認ファイルを移動した場合は、その場所を指定できます。

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture \
  --verify-evidence daw-report.json --diagnostics-json
```

OSTFPとWAVの識別情報を照合し、採取メタデータ、保存履歴、承認ファイル、MusicXMLのハッシュが記録されていれば照合します。ファイルが変わった場合は `capture-report-mismatch` でファイルの位置を知らせます。ステムの場合は段階とチャンネルも付きます。以前の報告では、それぞれに記録された識別情報と検査項目で再検証できます。

保存したManifest、Core、Productionを検査するとき、チェッカーは正確な数値とJSONの型を照合します。等しい十進数の表記は受理し、真偽値が数値に変わるとアーカイブの状態不一致として報告します。

用途 `--host-evidence DAW_EXECUTABLE TRANSACTION_LOG` で、指定したDAW実行ファイルと操作ログのSHA-256を記録します。 `--source-commit COMMIT` に完全なGit SHAを指定すると、ソース改訂とチェッカーの識別情報を記録できます。これらのオプションは `verify` そして、 `run-adapter`の両方で使えます。再検証時は報告を作成したときと同じオプションを指定します。ファイルと採取結果の対応は採取者が指定します。
