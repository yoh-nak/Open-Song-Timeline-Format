# OSTF 6.0をCodexで開始する手順

[![English](docs/images/nav/lang-en.svg)](docs/read/en/START_HERE.ja.md) [![日本語](docs/images/nav/lang-ja.svg)](docs/read/ja/START_HERE.ja.md) [![Español](docs/images/nav/lang-es.svg)](docs/read/es/START_HERE.ja.md) [![简体中文](docs/images/nav/lang-zh.svg)](docs/read/zh/START_HERE.ja.md)

このリポジトリの `develop` で6.0規格とSDKを開発します。初めて読む方は[規格本文](spec/6.0/SPECIFICATION.md)、[SDKの画像付き導入](docs/guides/ja/start.md)・[AIを使った開発実習](docs/guides/ja/build.md)、[SDK機能カタログ](sdk/features/README.ja.md)を開いてください。以下は初期スターターを展開する場合の手順です。

## 1. ZIPを展開する

Windowsのエクスプローラーで、受け取った `OSTF6_Codex_Starter_0.1.0.zip` を「すべて展開」します。

展開後、`AGENTS.md`、`README.md`、`START_HERE.ja.md`、`sdk`、`spec` が直接入っている **OSTF6_Codex_Starter** フォルダーを開発対象にしてください。中の `baseline` だけや、ZIPを開いたままの仮想フォルダーを対象にしないでください。

利用側のアプリケーションとは別のフォルダーで開発します。

## 2. Codexの作業対象にする

利用中のCodexで、上記フォルダーをローカルプロジェクト／作業対象として開きます。画面上のボタン名は利用しているクライアントによって異なります。

最初からGitHub接続が必須という構成にはしていません。既に作成したリポジトリのクローンに配置する場合は、既存ファイルとの差分を確認して取り込み、既存の `.git` やユーザーの作業を置き換えないでください。

このセットには、認証情報、個人環境の設定、モデル指定、承認回避設定、実行権限を変更する設定は含めていません。

## 3. 最初の指示文を貼り付ける

[prompts/START_CODEX.ja.txt](prompts/START_CODEX.ja.txt) の全文をCodexへ貼り付けて実行します。

この指示文は、資料を読んで計画を返すだけで終了せず、最初のSDK実装まで進める内容です。ユーザーが追加した条件、開発環境の制約、現在の指示は引き続き優先されます。

指示文には、次の初回準備が含まれています。

```powershell
python tools/bootstrap_baseline.py
```

Windowsで `python` が利用できず、Pythonランチャーがある場合は `py -3 tools/bootstrap_baseline.py` でも同じ処理です。macOS/Linuxでは環境に応じて `python3` を使用します。このツールはPython 3.11以降を想定したローカルの展開処理で、ネットワークから規格を取得しません。

基準資料は `reference/ostf-5.4.0/` に展開されます。同じ資料が既にある場合は再利用し、内容が異なる場合は上書きせずに停止します。これは参照元を取り違えないための処理であり、OSTFの動作検証ではありません。

## 4. 最初に進める開発

最初の目標は5.4の正式仕様を使った読み込み・保持・書き出しです。

- Coreの文書を読み、対応していない内容も含めて元データを保持する。
- OSTFPの構成と素材を、明示した上限の範囲で読み込む。
- 変更していないデータの元のバイトを失わずに書き出す。
- 対応範囲外、参照切れ、素材不足などを成功と区別して返す。
- TypeScriptとPythonで、同じ入力の意味・失敗条件が揃うようにする。

この段階では、音声合成やDSP、完全な楽譜変換まで一度に作る必要はありません。詳しい順序は [開発計画](docs/DEVELOPMENT_PLAN.ja.md) にあります。

## 5. 開発を再開するとき

[prompts/RESUME_CODEX.ja.txt](prompts/RESUME_CODEX.ja.txt) を使います。SDKの対応状況は [SDK機能カタログ](sdk/features/README.ja.md) で更新します。チャットの記憶だけに依存せず、次回はファイルと実際の差分から再開します。

## 6. 規格とSDKの番号

| 対象 | 初期状態 |
|---|---|
| 継承元の規格 | OSTF 5.4.0 |
| 目標規格 | OSTF 6.0.0・開発ドラフト |
| この開始セット | 0.1.0 |
| TypeScript SDK | 0.1.0-dev.0 |
| Python SDK | 0.1.0.dev0（同じ開発版をPython形式で表記） |

6.0の正式なファイル識別子やProfile番号は、この時点ではまだ発行しません。SDKの修正だけで規格番号を上げる必要もありません。

## 7. GitHubへ配置する場合

継続開発用として `Open-Song-Timeline-Format` のような番号なしのリポジトリを使えます。既存の5.4リポジトリは履歴として残します。SDKは `sdk/` に置いて開始し、必要になってから別リポジトリへ分離できます。

ソース管理では、このフォルダーの内容を展開した状態で配置します。受け渡し用ZIPを1個の添付物として公開することもできます。実装を進めた後の配布ZIPは `tools/package_source.py` で作成できます。

```powershell
python tools/package_source.py
```

出力先は `artifacts/` です。このコマンドはソースの梱包だけを行い、GitHubへの送信、タグ作成、npm/PyPIへの公開は行いません。正式な公開を行うときは、対象リポジトリと公開する版を指定してCodexに依頼してください。

## 8. 検証の扱い

このセットの作成時は、SDKのビルド・テスト・型検査・DSP実行・AI実行を行っていません。SDK内のコマンドやテスト例は、後続開発で使うために収録しています。

後続開発では、その時点のユーザーの指示に従って検証します。検証不要という指示がある場合は省略した範囲を記録し、テスト済みとは書きません。規格の公開可否とSDKの実装・検証状態は別々に記録します。
