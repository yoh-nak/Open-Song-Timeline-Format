<a id="compare-ostf-tools-edits-in-two-hosts"></a>
# 2つのホストでOSTF Toolsの編集結果を比較する

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/tools-editing/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/tools-editing/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/tools-editing/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../examples/sdk/tools-editing/README.md)



JavaScriptとPythonのサンプルは同じ試験用Toolを実行します。各ホストは同じスコアと選択から個別に要求を作り、SDKで応答を検証します。編集を確定し、保存したファイルを開き直し、Undoで元のバイト列に戻します。選択はクリック順を逆にして渡し、各ホストが保存済みのクリップ順に戻すことも確認します。

```mermaid
flowchart LR
  js["Node.js host"] --> request["Revision 1 JSON request"]
  py["Python host"] --> request
  request --> tool["One test tool"]
  tool --> reply["Proposal"]
  reply --> result["Commit → reopen → Undo in both hosts"]
```

リポジトリのルートで、既存のビルド手順に従ってTypeScript SDKをビルドし、比較を実行します。PythonホストはこのチェックアウトのSDKソースを読み込みます。

```sh
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check.py
```

| Operation | 再読込後に確かめる結果 |
|---|---|
| Velocity | 最初の選択ノートのベロシティが100から90になります。他の項目とノートは保持します。 |
| Split | Score Tick 30720に置いたクリップのノートを、クリップ相対位置0と960の2音に分割し、その間に空白を残します。最初のノートに元のIDを残し、2つ目にはホストごとに異なるIDを割り当てます。 |
| Scale | 選択開始前から続くAmを読み、次の選択範囲にAマイナーのスケールを追加します。 `[480, 960)`. |

各結果を期待するスコアと照合します。要求と提案のJSONを値で比較し、Manifestの参照ハッシュとUndo後の完全一致を確認します。提案の拒否・辞退も両形式で試します。編集対象は [demo](../../../../../../examples/6.0/a-path-into-the-chorus.ostf)の一時コピーです。テストでは歌詞の参照を外して、スコアのみの入力を作ります。

試験用Toolは別プロセスで動き、標準入力と標準出力でやり取りします。参照ホストのストレージは単一書き込みを前提とし、古い改訂を拒否できるか調べるため、確定前に競合する改訂を入れます。実際のDAWでは、同じトランザクションを各DAWの一括保存と画面のUndoに接続します。バイナリプラグインの発見と再生時の音声は今回の比較対象外です。

[OSTF Tools編集プロファイル](../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
