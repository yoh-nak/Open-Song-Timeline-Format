# OSTF 6.0以降の成果物と公開状態

[![English](images/nav/lang-en.svg)](read/en/docs/RELEASE_POLICY.ja.md) [![日本語](images/nav/lang-ja.svg)](read/ja/docs/RELEASE_POLICY.ja.md) [![Español](images/nav/lang-es.svg)](read/es/docs/RELEASE_POLICY.ja.md) [![简体中文](images/nav/lang-zh.svg)](read/zh/docs/RELEASE_POLICY.ja.md)

<a id="sdk-1-0-release-qualification"></a>

## SDK 1.0候補の公開判定

公開済みの規格はOSTF 6.0.0、互換性の比較基準はSDK 0.15.0です。公開時のWindows・Ubuntu・macOSの記録には、安定化候補９操作の最低ランタイムでの実行結果、SDKの配布物、Portable DSP C ABIの照合結果が含まれます。 [SDK 0.15.0公開照合記録](releases/receipts/SDK-0.15.0.json) · [安定化候補の対応表](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

| 1.0候補で確認する項目 | 照合する証拠 |
| --- | --- |
| 公開APIと互換性 | 0.15.0の公開パッケージと候補の隔離インストールを比較します。候補９操作の宣言・呼び出し形式と、変更があればその互換性の確認記録を照合します。 |
| 動作環境 | 候補自身のコミットについて、Windows・Ubuntu・macOSでnpmとwheelをテストします。最低ランタイムでの９操作の結果と、Portable DSPのABI照合をそれぞれ記録します。 |
| ソースと配布物の一致 | 同じコミットから作成したソースZIP・npm・wheelを照合します。ソースZIPではSDKの対応表、npmのロックファイル、両パッケージの版を確認します。正式公開後に配布物を再取得し、長さとSHA-256を公開前の記録と突き合わせます。 |

ローカルの公開候補は、リリース予定のバージョン1.0.0でTypeScript／JavaScriptのnpmアーカイブとPythonのwheelを作成します。ローカル検証の結果は開発記録から確認できます。配布用の正式成果物は、対象コミットを固定してから3環境で検証します。

## 過去の正式公開

SDK 0.5.0はCore 6.0.0の有限演奏プランのトラック別Partに対応する。発行対象コミット、CI、公開配布物5点の照合結果を記録した。 [公開結果](releases/receipts/SDK-0.5.0.json) · [リリースノート](releases/SDK-0.5.0.md)

SDK 0.4.0はOSTF 6.0.0の既存の有限演奏プランを対象にしたSDK単独のリリース。GitHub Releasesから取得した5ファイルの長さとSHA-256、発行コミット、各OSの検証結果を記録した。 [公開結果](releases/receipts/SDK-0.4.0.json) · [リリースノート](releases/SDK-0.4.0.md)

SDK 0.3.0はCore区間検索と全言語の図解APIリファレンスを収録する。検証コミット・CI実行・公開ファイル識別情報を記録した。 [公開結果](releases/receipts/SDK-0.3.0.json)

SDK 0.2.0はLite 1.0.0の区間検索を追加するSDK単独の版。規格・全フィールド参照は既発行の6.0.0を利用する。3環境の配布試験を通ったコミットからnpm・wheel、画像・サンプル入りソースZIPを発行した。公開後の全ファイルの識別情報は[SDK 0.2.0の照合記録](releases/receipts/SDK-0.2.0.json)にある。 [リリースノート](releases/SDK-0.2.0.md)

**2026-11-30時点**

規格、SDK、SDKの実行記録、独立実装の統合状態は、それぞれ独立して管理します。この方針は新たな対話承認の関門を設けるものではありません。作業時点の利用者の指示と、環境の権限・公開方針に従います。

[SDK 0.6.0](releases/SDK-0.6.0.md) · [SHA-256](releases/receipts/SDK-0.6.0.json) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46379308278)

<a id="1-現在の状態"></a>

## 1. OSTF 6.0.0初回公開時の状態

GitHub Releasesで正式発行した対象はOSTF Core 6.0.0、OSTFP Manifest 2.0.0、TypeScript・Python SDK 0.1.0。規格は19系列の継承と差分を固定し、配布目録版7で18スキーマと全フィールドの参照先を提供する。SDKの対象は両言語のAPI、Validator、Converter、ローカル導入用npmアーカイブとwheel。対応する操作・制限は、公開したSDKの能力宣言と対応表に記録している。[変更履歴](../CHANGELOG.md)・[対応範囲](../sdk/SCOPE.json)

| 確認対象 | 照合方法 |
|---|---|
| 規格の完全性 | 固定5.4原典ZIPの89ファイル、19系列の採用条項、18スキーマの参照解決、各アクティブ役割と旧版投影の受入・拒否例を照合する。 |
| 公開API | 公開名を宣言元に結び付けた索引、具体的な操作のリファレンス、入力条件・対応範囲を照合する。コンテキスト読込・編集・実行・観測を操作ごとに表明する。 |
| 配布物 | 同じソースコミットからTypeScriptの型とnpm、Pythonのwheelを作り、Windows・Ubuntu・macOSで隔離導入する。SDKの版、CLI出力、適合試験結果、配布物のバイト長・SHA-256を記録する。 |
| 将来の拡張 | 任意のOSTF Tools、追加のDSPプリミティブ、音響エンジン、C++・Rustの拡張、実製品を使う相互運用は、各実装が対応する版と操作について個別に検証する。 |

### 発行対象と検証結果

発行対象のGitコミットは `d64393976ac76e5874f2ac4789f5e077de8994b3`。Windows Server 2022、Ubuntu 24.04、macOS 15のクリーン環境で両SDKをビルド・導入し、Validator、Converter、スキーマ、相互運用の試験が成功した。UbuntuとmacOSのC++・Rustはプレビューとして検証した。[3環境の配布試験と2環境のネイティブ試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46314573220)

次の値はこのコミットからローカルで作成し、再照合したファイルを識別する。他のビルド環境で作成したファイルにはその環境の検証記録を使う。

| ファイル | バイト長 | SHA-256 |
|---|---:|---|
| `Open-Song-Timeline-Format-6.0.0-source-d64393976ac7.zip` | 8057969 | `512b7ef0747288b8e985822e00592309fc64fee5df41f1a973747bcf89457a17` |
| `ostf-sdk-development-0.1.0.tgz` | 516508 | `e3498798dc21497c3521103bbb6150e3b2b9fd479519e2d1792fad598c76aeba` |
| `ostf_sdk_development-0.1.0-py3-none-any.whl` | 315747 | `dfcbd90b412527a83bbd754758f977fe16068b50374d7ee9bf2f2594e6207c38` |

ソースZIPには規格・固定原典・両SDK・テスト・マニュアル・サンプルを収録する。規格とSDKの注釈付きタグは `ostf-v6.0.0` と `sdk-v0.1.0`。公開ファイル5件をダウンロードし、各ファイルの全バイトとSHA-256が一致した。npm・PyPIへの登録は別工程で扱う。 [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0) · [リリースノート](releases/OSTF-6.0.0-SDK-0.1.0.md)

### 過去の配布候補と開発時点の記録

TypeScript `0.1.0-rc.1` とPython `0.1.0rc1` の隔離配布試験は、Windows Server 2022、Ubuntu 24.04、macOS 15で成功した。各環境でnpmとwheelを導入し、版、操作宣言、CLI、固定5.4と6.0候補の往復および記録した成果物を照合した。C++・Rustの候補版試験はUbuntuとmacOSで成功した。[配布候補の5ジョブ](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46306323780)

規格と開発者資料をまとめて受け取るには、ソースツリーで `python tools/package_source.py --edition` を実行する。出力先にはコミット識別子付きのZIPと受領用の `source-package-receipt.json` がある。ZIPを展開して `python tools/bootstrap_baseline.py` を実行すると、5.4の原典・全例を含めて相対リンクを読める。`FILE_INDEX.md` から規格、SDKマニュアル、使用例を開ける。各ファイルの照合値はZIP内の `SHA256SUMS.txt` にある。

配布監査レポートの形式版2は、隔離インストールしたnpmとwheelに問い合わせて取得した実装宣言を `typescript-implementation-profile.json`・`python-implementation-profile.json` に保存する。`verification.json` の `implementationProfiles` は各ファイル名、バイト長、SHA-256を記録する。成果物を受け取ったホストは、そのファイルの `claims` と `offers` から対象文書・操作・制限を読める。規格の候補版結合は同じ配布物内の `candidate-public-layout/public-schema-catalog.json` の `wireVersions` にある。照合ツールの `--require-current-report` は形式版2を要求し、このオプションを省けば過去の形式版1の成果物も当時の記録に従って照合できる。

| 成果物 | 確認済みの範囲 | 正式リリースまでの残条件 |
|---|---|---|
| 固定OSTF 5.4.0 | 固定ZIPと展開89ファイルを台帳のSHA-256・長さと照合した。 | 6.0で継承・変更する規則を系列ごとに確定する。 |
| OSTF 6.0草案 | Core `6.0.0-draft.1`、Manifest `2.0.0-draft.1`、6つのアクティブ役割を照合した。草案バンドルの18スキーマとライセンス、ファイル間参照65件を監査した。 | 規範本文、正式な版結合、公開スキーマ識別子を確定し、一貫した資料とサンプルを用意する。 |
| TypeScript `0.1.0-dev.0`・Python `0.1.0.dev0` | ローカルnpmとwheelのビルド、隔離インストール、CLI、OSTF Tools、草案と候補版の適合性を検証した。対象は固定例と追加試験で実行した操作。 | 正式SDKとして表明する版・操作・対応環境を確定し、その組み合わせを検証する。 |
| 互換移行・投影 | 対象固定例の往復、履歴からの完全バイト復元、保存Renderの移行レビュー抽出を検証した。保存RenderはUbuntu・macOSの隔離配布Converterでも抽出と上書き拒否を確認した。 | 未対応の組み合わせと損失・保持条件を台帳に記録し、対応表と実装を照合する。 |
| OSTF Tools | SDKと独立試験ホストで能力交渉と限定編集を検証した。 | 対応を表明する操作を製品非依存の試験入力で検証する。個別製品の相互運用結果は任意の統合記録として追跡する。 |
| GitHubとパッケージ配布 | ソースを公式リポジトリの `develop` で管理し、検査用配布物はローカルに保存している。 | 正式リリースの実行、タグ、公開設定は別途の指示に従う。 |

検証に使った開発版配布物とスキーマ目録は、ローカルの `artifacts/sdk-distribution-DeQL93/verification.json` に記録している。npm、wheel、`schema-audit.json`、草案バンドル19ファイル、候補バンドル16ファイルを再照合した。候補形式の編集操作別の実測範囲は [候補Score・Production編集の検証範囲](SDK_COVERAGE_PLAN.md#候補scoreproduction編集の検証範囲) に記載する。規格とSDKの検証結果は [開発状況](../STATUS.json) と [SDK対応表](SDK_COVERAGE_PLAN.md) を参照する。

5.4のアーカイブに含まれる過去の報告書は、その当時の版と作業だけを説明します。6.0の検証結果として転用しません。

スキーマ付き配布検証では候補の適合試験ログを `candidate-conformance.log` に保存し、その長さとSHA-256を `verification.json` に記録する。このログは候補スキーマとSDKを使った検証の記録である。独立実装の受入は別の実行記録として扱う。[候補OSTFPの適合性と受入証拠](../spec/6.0/CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠) を参照する。

配布監査の `installed-cli.log` と `verification.json` は、任意のネイティブ試験で使用したVST3モジュールとプローブを長さ・SHA-256で特定する。成果物検証器はログの完全性とネイティブ試験の成功記録を確認する。ネイティブ入力ファイルは監査成果物に同梱せず、記録は再実行時の入力照合に使用する。

Lite変換の隔離インストール試験は、両言語で実行した7ケースを `lite-outcomes-javascript.json` と `lite-outcomes-python.json` に保存する。 `installedLiteOutcomeLogs` に長さとSHA-256を記録する。成果物検証器はソースの例と候補の内容、診断位置、各出力のバイト列を照合する。 `--require-candidate` は両方の記録を要求する。

候補版の再検証では、`installed-cli.log` にnpmとwheelそれぞれの操作結果が必要になる。移行入力と抽出したScoreの保持、有限Performance Plan、参照先のないVoiceの拒否、6.0のReproducibility診断のファイル名とJSON Pointerを照合する。

3環境の配布監査が成功すると、集約ジョブが成果物を再検証する。同じソースコミット、SDK版、指定ランタイムに加え、機能宣言、公開スキーマのファイル識別、パッケージ名と版を照合する。環境ごとのパッケージと報告書のSHA-256は `distribution-matrix-report.json` に記録する。ローカルで照合する場合は、実行時のコミットをチェックアウトし、ダウンロードした3つのディレクトリ名を保持する。

```sh
node tools/verify_sdk_distribution_matrix.mjs EVIDENCE_DIRECTORY COMMIT NODE_VERSION PYTHON_VERSION PYTHON REPORT_PATH
```

MusicXMLの冒頭テンポ変換では、隔離導入したnpmとwheelで照合した結果を `musicxml-tempo-conversion-cases.json` に保存する。配布マトリックスは各ランナーのファイルの長さとSHA-256を照合し、3環境で同じ結果がそろったことを確認する。過去の単体配布報告も引き続き再照合できる。

配布CIでは、Windows・Ubuntu・macOSそれぞれの配布物をNode.js 22.0.0とPython 3.11.0で実行する。集約では安定化候補9項目のログと実行環境を照合し、MusicXMLの冒頭テンポと反復の結果が同じ環境の配布報告と一致することを確認する。

新しい記録を照合する場合は、上のコマンドの末尾に互換性基準のリリース記録、続いて `--runtime-floors FLOOR_EVIDENCE_DIRECTORY` を指定する。旧WindowsのMusicXML記録を照合する場合は、従来どおり展開済みの `ostf-musicxml-windows-runtime-floor` ディレクトリを指定する。

下限試験を始める前に、インストール先のnpmパッケージとwheelのPythonモジュールを、配布アーカイブ内のファイル名と内容に照合する。下限試験の記録には両アーカイブのサイズとSHA-256を残し、集約時に配布報告の値と照合する。

MusicXMLの反復取り込みでは、wheelを使う参考実装が作ったCoreとOSTFPの候補をnpmから再読込する。反復時のノート順、変更元の照合と拒否、同梱WAVの保持、更新後のダイジェストを `musicxml-repeat-conversion-cases.json` の記録から確かめる。

OSTF Toolsの発見・起動・編集は `editing-profile-stdio-<runner>` に記録する。集約ジョブはランナーごとの報告書と保存済み出力を取り出し、記録された採取OS、同じソースコミット、終了応答、保存とUndo、競合後の再起動を再照合する。ホストの実行は採取ジョブが担当する。 [終了応答を含む検証手順](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

ネイティブ読取試験は各OSから `ostf-native-reader-evidence-<OS>` を出力する。報告にはC++・Rustの共通ケース数、Rustの通常試験とフィクスチャ試験の件数、実行ファイルとログのSHA-256を記録する。npm・wheelの配布監査や独立DAWの統合記録は、対応する成果物から確認する。

展開したネイティブ読取の成果物には、ログと6本の実行ファイルが入る。次のコマンドで試験件数をログから再集計し、各ファイルの識別情報と、指定コミットのクリーンな作業ツリーで作ったことを示す記録を照合する。照合中に同梱の実行ファイルを起動する必要はない。

```sh
python tools/record_native_reader_evidence.py EVIDENCE_DIRECTORY --verify --source-commit COMMIT
```

<a id="native-reader-matrix"></a>

### C++・Rustプレビューの3環境照合

集約ジョブは、3環境すべてで同じコミットのログと配布用ファイルを照合する。C++とRustの単体スコア試験、共通ケース数、Rustの通常試験とフィクスチャ試験の件数を確認する。環境ごとの報告書のSHA-256は `native-reader-matrix-report.json` に記録する。展開した3つの成果物ディレクトリはダウンロード時の名前を使う。

```sh
python tools/verify_native_reader_matrix.py EVIDENCE_DIRECTORY COMMIT REPORT_PATH
```

C++ SDKをインストールして外部プロジェクトからリンクする試験の結果は、同じ成果物の実行ログと外部サンプルの実行ファイルから確認する。照合時に `--require-installed-consumer` を指定すると、両方の記録を要求する。

RustはローカルのCargoアーカイブを展開してテストし、別のCargoプロジェクトから曲名とトラック名を読み取る。照合時に `--require-rust-crate` を指定すると、そのアーカイブと実行記録を要求する。

分散セッションの配布監査は `installed-session-checkpoint.json` に、隔離SDK間のチェックポイント受け渡し、SQLiteの競合・応答紛失からの復旧、順序が逆転したイベントの再配送結果を保存する。成果物検証器はログの長さとSHA-256を照合し、監査報告の `installedSessionCheckpointInterop` とログの内容が一致することを確認する。再配送試験は配送順を模擬し、保存後の時計アンカーとイベント原本を確認する。

現行の配布監査では、SQLiteに改訂2を確定したプロセスを応答前に終了させる。npmからwheelへ、wheelからnpmへ再読込し、保存したイベントが1件だけ存在すること、同じイベントを再送しても改訂番号と保存バイト列が変わらないことを確認する。

GitHub Actionsの配布監査が成功すると、再検証に必要な候補スキーマ、配布試験用パッケージ、ログ、固定試験入力をOS別の実行成果物として14日間保存する。ダウンロードした成果物を展開し、その実行のソースコミットで `node tools/verify_sdk_distribution_artifacts.mjs DISTRIBUTION_DIRECTORY --source-commit COMMIT` を実行すると、ファイルの完全性と記録された照合結果を再検証できる。

現在のSDK対応範囲と監査結果は、リポジトリのルートで次のコマンドを実行して照合できる。

```powershell
node tools/verify_sdk_distribution_artifacts.mjs artifacts/sdk-distribution-DeQL93 --scope sdk/SCOPE.json
```

この検査では、記録されたソースコミットとランタイム、候補の公開スキーマ、隔離インストール後のCLIログを照合する。 配布監査の報告形式1で候補適合試験が成功した場合は、候補スキーマ一覧、適合ログ、公開配置と再生成の目録、往復試験の記録が必須となる。候補適合試験を実行しなかった報告では、同じ証拠欄を明示的に `null` とする。形式版が未対応の場合や、候補適合の実行状態と証拠欄が一致しない場合はエラーを返す。版フィールドのない既存報告も、その時点で記録した検証範囲で照合できる。現行CIでは `--require-current-report` を指定して、生成した報告に現在の形式版が明記されていることを要求する。製品を使った任意の相互運用試験は、該当する別の配布記録で管理する。

現行の配布報告では、MusicXMLの冒頭テンポと反復取り込みの両方について、隔離インストールしたSDKの試験記録を照合する。

### 公開予定スキーマをローカルで再検証する

配布CIでは `--require-candidate` を指定し、隔離インストールしたSDKでの候補適合試験、公開スキーマ配置の再生成、公開スキーマを使った往復試験の記録を必須にする。ローカルで候補適合試験まで実行した報告を再検証するときも、このオプションを使える。

配布CIは、npmのpackage.jsonとwheelのMETADATAに記載されたパッケージ名と版を、隔離インストール時にverification.jsonのinstalledPackagesに記録した値と照合する。Pythonの配布版とSDKの共通版はそれぞれの項目で確認する。ローカルで同じ照合をするには、配布成果物の検証コマンドの末尾に次のオプションを付ける。

```text
--inspect-package-metadata PYTHON
```

配布成果物の検証では、保存した2つのImplementation Profileについて、対応機能、サポートする操作の組み合わせ、依存関係の宣言が一致することも確かめる。

新しい配布報告では、Node.jsとPythonが実際に動いたOSとCPUアーキテクチャをruntimePlatformに記録する。Pythonのポインター幅も記録し、配布CIではランナーのOSとアーキテクチャに合う64ビット実行環境を照合する。Windows x64の保存済み成果物を別の環境から検証する場合も、検証コマンドの末尾に次のように期待値を指定できる。

```text
--runner-platform Windows/X64
```

ネイティブプレビューのCIでは、Rustの読取テストとサンプルをWindows、Linux、macOSで実行する構成にした。C++のパッケージ読取テストはLinuxとmacOSのCIで実行し、Windowsでのローカル検証結果は進捗記録で管理する。

リポジトリのルートから、未作成の出力ディレクトリと固定バージョンのAjv 8.17.1の `dist/2020.js` を指定する。

```text
node tools/build_native_draft_schemas.mjs NEW_DIRECTORY --candidate-public-layout
node tools/check_public_schema_layout.mjs NEW_DIRECTORY AJV_2020_MODULE_PATH
```

候補名のURI、旧版から継承したスキーマの原本、目録に記録した版結合とハッシュ、バンドル内参照を確認し、ネットワークなしでスキーマをコンパイルする。 配置を二度生成して目録の完全バイトが一致し、双方が同じ目録で検証できることを確認する。正式発行時は確定した目録を発行コミットに結び付ける。公開済みの規範スキーマを差し替える必要が生じた場合は、新しい版の識別子と変更記録を用意し、以前の目録と識別子の対応を維持する。規範資料の内容を現在の作業ツリーとバイト照合する検査は、配布監査の再生成工程で行う。公開パスに実際に配置されたファイルの可用性や、SDKの全操作の適合を示す記録は別途必要となる。

### 候補版の対応表を読むときの基準

| 確認する範囲 | 規範本文・台帳 | SDKの証拠 |
|---|---|---|
| CoreとOSTFPの版結合 | [移行台帳](../registry/native-migration-draft-1.json) の releaseCandidateWireVersions。Core 6.0.0とManifest 2.0.0の組み合わせ。 | [SDK対応範囲](../sdk/SCOPE.json) の candidateDistributionEvidence。台帳と同じ版値を検査する。 |
| 5.4から候補版への移行 | [互換性と移行](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) の現在検証できる経路。 | 固定例および追加試験で、素材の明示束縛、保留理由、埋込履歴からの原本復元を確認した。 |
| 候補版から5.4への投影 | [互換性と移行](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#5-後方書き出しの判断表)。 | 現在状態の投影と履歴からの原本復元を別々に検証する。互換条件を満たさない場合は理由を報告する。 |
| ランタイムと配布 | [適合性と版管理](../spec/6.0/CONFORMANCE_AND_VERSIONING.md)。 | Windows、Ubuntu、macOSの監査は、実測した処理系とコミットに対応する。WindowsのネイティブVST3の結果は、他OSのSDK監査とは別に記録する。 [報告形式1のUbuntu・macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46260206599) |

正式識別子の採用後も、SDKが対応する操作と診断を配布試験の結果に結び付け、未対応経路を資料に明記する。

## 2. 版番号を分ける

| 管理対象 | 変更を判断する単位 |
|---|---|
| 規格の版 | 保存形式、必須の意味、互換性、規範的な処理・交換契約。 |
| 各Profileの版 | そのProfileの構造と意味、Coreや他のProfileとの正確な結合。 |
| SDKの版 | 利用者に公開するAPI、実装範囲、不具合修正、動作条件。 |
| 利用アプリケーションの版 | UI、再生・制作機能、対応SDKと形式、利用者向けの動作。 |
| スターターの版 | 引継ぎセット自体の資料・配置・開発補助の変更。 |

SDKで不具合を直したことだけでOSTF規格の版を上げる必要はありません。逆に、規格の形式が確定していても、SDKの全言語・全モジュールが同時に完成する必要はありません。対応する形式と操作を個別に記載します。

開発環境をCodexへ移したことだけを理由に、保存形式を破壊的に変更しません。6.0の互換性変更には、具体的な理由、移行方法、旧データの扱いを添えます。

## 3. 公開する内容の区分

### 規格資料

規範本文、スキーマ、版結合、変更点、移行・損失の規則、全項目リファレンス、マニュアル、実例を、同じ決定内容から更新します。未確定の設計候補はドラフトとして示し、採用済みの規範と混在させません。

### SDK

ソース、パッケージ定義、API説明、使用例、対応範囲、依存条件、ライセンス、変更履歴をまとめます。未実装の関数に成功値を返させて、APIの網羅数を増やしません。型定義、読み取り、保持、編集、レンダリング、生成、変換、交換を区別して記載します。

### 実行・相互運用の記録

実行した場合に、対象コードの版、入力、環境、操作、結果、制限を記録します。作成した期待値、未実行のテスト、将来の計画は、実行結果から分けます。実行しない指示で準備した公開物は、その事実をそのまま説明します。

### 配布パッケージ

参照元、ファイル一覧、必要なライセンス、版とサイズ、チェックサムを付けます。ソースを管理するファイル数に100という上限は設けません。最初のスターターは扱いやすい大きさにまとめますが、SDKの機能を1ファイルへ詰め込むことを設計目標にしません。

## 4. 記述の基準

| 記載する状態 | 使える表現の例 | 避ける混同 |
|---|---|---|
| 計画済み | 「M1で実装予定」「インターフェース案」 | 「対応済み」 |
| ソース作成済み・未実行 | 「実装を作成、ビルド・実行は未実施」 | 「動作確認済み」「テスト合格」 |
| 限定した実行確認あり | 「指定した入力と環境で確認」 | 「あらゆる入力で完全互換」 |
| 不透明な素材を保持 | 「元の音声・プラグイン状態を保持」 | 「編集・再合成・同音再現可能」 |
| 生成クライアント実装 | 「要求と候補の交換に対応」 | 「AIモデルを内蔵」「歌声生成エンジン完成」 |
| DSPの一部を実装 | 「指定プリミティブと条件に対応」 | 「全プラグインの同音再現」 |

Implementation Profileを実際に生成する場合は、規範で定められた `basis` と `scope` を使います。準備段階の対応表を、そのままネイティブな能力宣言として配布しません。

## 5. 検証方針と利用者の指示

初期スターターの準備時点では実行検証を行わなかった。その後の検証結果は作業時の入力、操作、実行環境とともに進捗記録へ記載する。対象変更に応じてビルド・読み込み・保存・互換性を確認し、利用者の指示に従って範囲を決める。

利用者が検証不要として作業を依頼した場合は、承認済みの実装や資料作成を止めず、検証結果を `not-run` として記録します。今回の準備セットの利用に、別途のテスト承認を要求しません。自動化した処理は、実行されなかった確認を成功扱いする設定にしません。

## 6. 公開操作

ローカルのコード変更、文書整備、配布ZIPの作成と、外部サービスへの公開を区別します。実際のGitHubリポジトリ、ブランチ、公開範囲、利用者が求めた操作を把握してから、現在の許可に沿って公開します。

このスターターは、リモートURL、認証情報、署名キー、発行先のアカウント、パッケージ名の所有を設定しません。既存タグの付け替え、過去の公開物の削除、他のプロジェクトへの変更を、通常のバージョン更新の一部として自動実行しません。

公開がすでに指示・許可されている場合は、同じ承認を繰り返し求めず、対象の準備を進めます。環境から拒否された操作は、その拒否を回避するために権限設定や指示を書き換えません。

## 7. ライセンスと履歴

基準版は元のライセンスと履歴を保持します。新しい仕様・スキーマ資料とコードの適用範囲は、ルートのライセンス方針に従います。新しいSDKコードはMIT、規格資料は既存のCC0方針を継承する構成です。外部依存や第三者素材を導入した場合は、その実際のライセンスを別途記録します。

最終的な公開状態、未実施事項、次の作業は `STATUS.json` と [SDK機能カタログ](../sdk/features/README.ja.md) に残します。規格の文書完成、SDKの実装完成、動作確認、外部公開は、1つの「完了」フラグへまとめません。

## 8. 2026-11-27の正式版準備の照合

| 照合対象 | 現在確認できる範囲 | 残作業 |
|---|---|---|
| 規格と互換性 | 固定5.4.0由来の17試作スキーマ、限定移行・逆投影、差分条件がある。 | 6.0規範・正式識別子・全プロファイルの互換性と移行範囲を確定する。 |
| TypeScript SDK | Node 24.19.0のソース実行で30件通過。試作の参照、変換、採用などの限定ケースを含む。 | 固定コンパイラの型検査・正式ビルド・配布物の検証。 |
| Python SDK | ソースと共通入力の検証ケースがある。 | Python 3.11以上で実行、パッケージのビルド、TypeScriptとの相互確認。 |
| 適合性と実運用 | AJV用の試作スキーマ検証ツールがあり、SQLiteの局所的な採用と交換をソーステストで確認した。 | AJV検証、全モジュールの実装・実機検証、音響と外部実装との相互運用。 |
| 利用先 | 開発計画に対象が記載されている。 | C++・Rustの実装と独立したホストの相互運用を実環境で確認する。 |

この時点の詳細はSTATUS.json、SDK_COVERAGE_PLAN.md、SDK機能カタログに記録する。外部公開は別途指示に従う。

共通の試作移行・逆投影・代替Render採用ケースを sdk/fixtures/draft-interop-cases.json に固定した。個別入力は2,000,000バイトと100メンバーの範囲で、固定例03〜05と小型のPCMケースを扱う。5.4への逆投影ZIPは保持された元ZIPと個別に識別する。Nodeのソース実行を確認済みであり、Python実行、TypeScriptの正式ビルド、AJV全スキーマ検証は未取得。

## 2026-11-29の正式版準備の再点検

Rust SDKでは、候補OSTFPの素材束縛・付属文書参照と、Scoreの参照用概要を段階的に検証した。TypeScript SDKが生成した候補ZIPを使った試験実績は進捗記録にある。規範本文と正式識別子の確定、対応を表明する全操作の適合性、対象環境ごとの配布・インストールの確認は残る。

### 正式発行前に照合する項目

目録版4では `specificationEntryPoint` が実装者向けの規格本文を指す。本文と19系列の原典対応表、任意のTools契約を含めて検査する。版3以前の配置は当時の資料集合で照合する。

公開予定配置の目録版3は規格台帳と継承元の5.4.0原典ZIPを含む。配布前に、新しい配置だけを入力にして固定版の交換スキーマと例を取得できる。配置の保存先、ファイルの照合方法、旧目録の扱いは[スキーマバンドル仕様](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)に記載する。

6.0候補で独立した版を引き継ぐ5系列について、7種類の文書の識別フィールド、固定版、スキーマ内の適用箇所を決定した。完全バイトを固定した10スキーマで60件の構造検証を行った。アクティブな同梱文書の正式な版結合と、公開SDKで表明する操作の検証は引き続き下表で管理する。[固定版交換形式の識別](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#独立して交換する固定版文書の識別)

| 項目 | 現在参照できる証拠 | 残る作業 |
|---|---|---|
| 規範本文と版 | Core・Manifestと6役割の版結合を[移行台帳](../registry/native-migration-draft-1.json)に記録した。 | 19系列の継承条項と差分を配布する規範本文から引けるようにする。 |
| スキーマの識別子と配布目録 | D6-101で10件の版付き識別子と6役割の版を採用した。継承スキーマと5.4原典ZIPの識別子は保持する。 | 発行時に配備した配置と発行対象のローカル目録を照合する。 |
| SDK・Validator・Converter | [SDK対応範囲](../sdk/SCOPE.json)に記録した環境と操作。対象例にはCore、OSTFP、素材束縛、逆投影、原本復元を含む。Windowsの隔離npm・wheelでは準備済み分散セッション経路の一致と固定0.7への投影を確認した（8981e2c、sdk-distribution-hJZsOw）。未知Production拡張が残る場合の移行保留と新規出力の防止は、[Ubuntu・macOSの隔離配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46259222972)で確認済み。 | 正式SDKの版、各言語の公開範囲と診断、未対応操作を決め、表明する範囲をクリーンな配布物で検証する。 |
| 音楽プロファイルと互換性 | [適合性台帳](../registry/conformance-inventory.json)と[互換性・移行](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) | 未実装・未検証の経路を残作業として追跡する。保存・検証・変換の証拠と、レンダーや再生の証拠は対応する契約ごとに確認する。 |
| 読者向け資料 | [SDKリファレンス](../sdk/API_REFERENCE.md)、[開発者ガイド](../sdk/DEVELOPER_GUIDE.ja.md)、[サンプル](../examples/sdk/) | 版と公開操作が確定した時点で、記述・実行手順・出力例を揃える。 |

準備状況は操作、入力形式、処理系と検証結果の組み合わせで記録する。発行、リリースタグ、配布先への公開は別途の指示に従う。
