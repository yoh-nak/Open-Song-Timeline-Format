# OSTF 6.0.0 · OSTF SDK 0.1.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/OSTF-6.0.0-SDK-0.1.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](OSTF-6.0.0-SDK-0.1.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/OSTF-6.0.0-SDK-0.1.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/OSTF-6.0.0-SDK-0.1.0.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/OSTF-6.0.0-SDK-0.1.0.md)



Open Song Timeline Format 6.0.0 は OSTFP Manifest 2.0.0 で Core 6.0.0 をカップルにします。それは、印刷された 5.4.0 書面規格の 19 フォーマットファミリーを含みます。製品独立した TypeScript/JavaScript と Python SDK は別々にバージョン化されています。両方とも、サポートされた文書の読み取り、バイテ保存、資産解析、編集、認証および変換を提供します。

OSTF 6.0.0の規格と汎用SDK 0.1.0を発行します。原本の保持・素材解決・編集・変換の対応範囲は操作ごとに確認できます。C++・Rustはソースによるプレビューです。追加のDSP処理、高度なオーディオ編集、外部エンジン連携、実製品間の任意のOSTF Tools相互運用は継続開発の対象です。

## Download and use · 配布物の使い方

| 素材 | コンテンツと入場点 |
|---|---|
| `OSTF-6.0.0-specification.zip` | オフライン仕様、18のスケジュール、フィールド参照、およびスケジュールベースライン。ZIPを抽出して開く。 `reference/index.html`」カタログはそれぞれのスケジュールをURIとSHA-256によって特定します。 |
| `Open-Song-Timeline-Format-6.0.0-source-d64393976ac7.zip` | マニュアル、例、完全ソース、テスト、およびC++/Rustの予測 `sdk/cpp/` そして、 `sdk/rust/`」オープン `FILE_INDEX.md`」走る `python tools/bootstrap_baseline.py` 5.4 参照を拡張する。 |
| `ostf-sdk-development-0.1.0.tgz` | Node.js 22 以降向けの TypeScript/JavaScript SDK です。アプリのディレクトリでダウンロード済みのファイルからインストールします。 |
| `ostf_sdk_development-0.1.0-py3-none-any.whl` | Python SDK for Python 3.11 またはそれ以降ダウンロードされたファイルから仮想環境にインストールします。 |
| `SHA256SUMS.txt` | SHA-256は上記の4つのアーカイブのためのハッシュです。ファイルを1つのディレクトリに置き、実行 `sha256sum -c SHA256SUMS.txt`」PowerShell で使用する `Get-FileHash -Algorithm SHA256 <file>` そのフィルネームのハッシュを比較する。 |

```sh
npm install --offline ./ostf-sdk-development-0.1.0.tgz
python -m pip install --no-index ./ostf_sdk_development-0.1.0-py3-none-any.whl
```

GitHubのリリース資産は、このエディションの配布チャンネルです. npm と PyPI レジストリの公開は別々のステップです。GitHub はまた、タグからソースアーカイブを生成します。チェックマニュアルには、4つの名付けリリースアーカイブが含まれています。

## Provenance · 検証範囲

バージョンタグ `ostf-v6.0.0` そして、 `sdk-v0.1.0` 検証された源を確認する `d64393976ac76e5874f2ac4789f5e077de8994b3`」このリリースは、そのコミットメントからの仕様とスケジュールの結びつきを引き出します。アーカイブされたソース内の準備ラベルは、確認時にその状態を記録します。公開された SDK パッケージとソース ZIP は、準備記録から正確なバイトを保持します。仕様 ZIP は、確認されたオフラインカタログとそのファイルをパッケージ化します。

ソーススイートは、76のTypeScriptテストと66のPythonテストを通過しました。Windows Server 2022, Ubuntu 24.04 および macOS 15 に分離された npm および車輪インストールが実施されました。C++ と Rust のプレビューは、Ubuntu と macOS でチェックを通過しました。SDK 範囲は、サポートされた操作と制限を記録します。 [結果は](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46314573220) · [確認源](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/d64393976ac76e5874f2ac4789f5e077de8994b3) · [API 参照](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d64393976ac76e5874f2ac4789f5e077de8994b3/sdk/API_REFERENCE.md) · [SDK 範囲](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d64393976ac76e5874f2ac4789f5e077de8994b3/sdk/SCOPE.json)
