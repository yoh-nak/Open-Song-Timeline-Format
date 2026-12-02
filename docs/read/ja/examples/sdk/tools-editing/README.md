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

標準入出力の試験では、試験用Toolは別プロセスで動きます。両ホストとも単一書き込みを前提とし、確定前に競合する改訂を入れて拒否を確かめます。実際のDAWでは、同じトランザクションをDAWの一括保存と画面のUndoに接続します。実行時の音声は比較の対象外です。

<a id="run-the-windows-vst3-comparison"></a>
## Windowsで実VST3を使って比較する

LLVM-MinGW、VST3 SDKのヘッダー、jsoncons 1.5.0のインクルードディレクトリを用意します。 `$vstSdk` そして、 `$jsoncons` に対応するインクルードパスを設定し、先にTypeScript SDKをビルドします。

```powershell
New-Item -ItemType Directory -Force artifacts/tools-vst3-profile | Out-Null
clang++ -std=c++17 -O2 -static -shared -DOSTF_TOOLS_PROFILE_FIXTURE -I sdk/cpp/include -isystem $vstSdk -isystem $jsoncons sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/tools-vst3-profile/editing-profile.vst3
clang++ -std=c++17 -O2 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/tools-vst3-profile/probe.exe
python examples/sdk/tools-editing/check.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

ローダーがビルドしたモジュールを開き、共通提案インターフェースを呼びます。すべての操作と保存形式で、正常な編集、確定前の古い改訂、Undo前の競合編集、辞退、非対応のホスト機能を確認します。Pythonホストは確定・Undoの後にSQLiteデータベースを開き直します。比較スクリプトは保存された改訂を照合し、無関係なプロジェクトが維持されることも確かめます。JavaScriptホストはファイルを置換します。

[OSTF Tools編集プロファイル](../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
