# OSTF SDK

[![English](../docs/images/nav/lang-en.svg)](../docs/read/en/sdk/README.md) [![日本語](../docs/images/nav/lang-ja.svg)](../docs/read/ja/sdk/README.md) [![Español](../docs/images/nav/lang-es.svg)](../docs/read/es/sdk/README.md) [![简体中文](../docs/images/nav/lang-zh.svg)](../docs/read/zh/sdk/README.md)

[Keys 0.26.0-rc.1 · Play a two-part keyboard arrangement](instrument-dsp/START.en.md)

[Singing DSP / C++17](singing-dsp/README.md#ja)

[Separate sustained sounds and attacks offline](source-separation/README.md)

[Compare audio measurements and review edit guides](../examples/sdk/audio-analysis/README.md)

正式版のSDK 1.1.27はGitHub Releasesからインストールできます。規格とSDKの版は独立しています。このブランチの対応範囲表では開発中の機能も確認できます。

[Read the MIDI messages under a held note](../docs/guides/en/score.md#midi-messages) · [Read the consonant before a note](../docs/guides/en/score.md#phoneme-window) · [Read the lyrics for a selected vocal passage](../docs/guides/en/score.md#lyric-window)

[Piano roll and MIDI editing maturity](features/maturity.md#area-midi-editing) · [画面なしで使うDAW編集の設計と実行例](HEADLESS_DAW.ja.md)

[アプリの用途からSDKを選ぶ（C++・Rustの実行例付き）](../docs/OVERVIEW.ja.md#choose-sdk)

[Portable DSP 単体C++プレビュー](portable-dsp/README.md)では、インストールしたライブラリを独立アプリから呼び出して固定ゲインを処理できます。リポジトリのルートから `git archive --format=zip --output=PortableDSP-source.zip HEAD:sdk/portable-dsp` を実行すると、この部分のソースだけをZIPで取り出せます。

SDK 0.5.0では、同じ曲の中でVisitごとにトラックの固定演奏と無音を選べます。 [2回目の伴奏を休ませる](../docs/guides/ja/score.md#visit-parts)

[OSTFの全体図と分野別API / OSTF ecosystem and API areas](../docs/OVERVIEW.md)

演奏順にノートを取り出すときは、固定の有限Performance Planと区間を指定する。 [SDK 0.5.0の使用例](../docs/guides/ja/score.md#visit-note-window) · [English](../docs/guides/en/score.md#visit-note-window)

[図解APIリファレンス / Illustrated API reference](reference/README.md)

[機能別API構成とSDK 1.0への移行案](API_ARCHITECTURE.ja.md)

[SDK 1.1.27リリースノート](../docs/releases/SDK-1.1.27.md)

[SDK 1.1.26リリースノート](../docs/releases/SDK-1.1.26.md)

## 目的別の図解

[SDKをインストールしてバージョンを確認する](../docs/guides/ja/start.md) · [Codex・Claude Codeで開発する](../docs/guides/ja/build.md)

[楽譜・歌声データ](../docs/guides/ja/score.md) · [分散セッション・共同制作・AI](../docs/guides/ja/sessions.md) · [単機能の音声処理](../docs/guides/ja/audio.md)。各ページの国旗ボタンで同じ章の翻訳を開けます。

## 利用を始める

GitHub Releasesのnpmアーカイブまたはwheelをダウンロードしてローカルに導入できます。 [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [TypeScript／JavaScript](typescript/README.md) · [Python](python/README.md)

TypeScriptとPythonの両方で `.ostf` と `.ostfp` の読込、原本保持、素材参照の検査、範囲を限定した編集・保存・移行を提供します。アプリは `describeCapabilities` または `describe_capabilities` から具体的なofferと制限を取得できます。Validatorは実際に検査した範囲を、Converterは変換した対象と拒否理由を返します。[APIリファレンス](API_REFERENCE.md)・[開発者ガイド](DEVELOPER_GUIDE.ja.md)・[試験した範囲](SCOPE.json)

実装する機能に応じて、固定5.4または6.0の規範本文と使用例を参照してください。[6.0の規格本文](../spec/6.0/SPECIFICATION.md)・[サンプル](../examples/sdk/)・[AI開発ツールでDAW・ツールを作る手順](../docs/AI_DEVELOPMENT_GUIDE.ja.md)

## 対象環境と契約

TypeScriptはNode.js向け、Pythonは標準ライブラリを使用します。SDKの17契約で使用できる入力、操作、診断と残作業は[契約別の対応表](../docs/SDK_COVERAGE_PLAN.md)にあります。C++とRustは独立した開発プレビューです。[C++](cpp/)・[Rust](rust/README.md)

## 3. ツールチェーンの初期選択

| 対象 | 初期選択 | 理由と状態 |
|---|---|---|
| JavaScriptランタイム | Node.js 22以上 | Web Cryptoを使用する。SQLite用の入口には、Node.js 22系では22.13以上でnode:sqliteを利用できる環境が必要。 |
| TypeScript | **5.9.3** を開発依存に固定 | Microsoftが公開した実在する版を選択。最新版を意味しません。 |
| Python | **3.11以上** | 実行コードは標準ライブラリを使用する。隔離配布CIの固定版は3.13.9。 |
| Pythonビルドバックエンド | **setuptools 77.0.3** | 隔離ビルド時にメタデータの宣言と使用版を照合する。 |

TypeScriptコンパイラの取得先と完全性ハッシュは `typescript/package-lock.json` に記録しています。配布試験で使用したランタイムと操作は、各実行の `verification.json` で確認できます。

TypeScriptのライブラリ本体はWeb Cryptoを用い、ファイル・ネットワーク・Node専用のI/Oを呼びません。ただし、ブラウザー向けの配布や対応環境の宣言は別途確認・整備が必要です。SHA-256の提供元が利用できない場合は、明示した診断で失敗します。

## 4. 今後の開発で使用するコマンド

**次のコマンドは、このセットの生成時には実行していません。** 実行を伴う開発タスクで使い、検証不要の指示がある場合は実行結果を `not-run` のまま記録します。現在のホスト権限・ユーザー指示に従い、通常のローカル作業ごとに不要な承認確認を追加しないでください。

リポジトリのルートから、TypeScriptの初回セットアップとビルドは次の順序です。

```sh
npm --prefix sdk/typescript ci
npm --prefix sdk/typescript run typecheck
npm --prefix sdk/typescript run build
```

TypeScriptのテストはビルド済みの実際の `dist/index.js` を読み込みます。未ビルドのまま成功扱いになる代替処理はありません。

```sh
npm --prefix sdk/typescript test
node examples/sdk/byte_identity.mjs
```

Pythonのローカルソース用テストと例は、パッケージのインストールなしで実行できる構成です。

```sh
python -m unittest discover -s sdk/python/tests -p "test_*.py"
python examples/sdk/byte_identity.py
```

Pythonを開発環境へインストールするときは、作業用の仮想環境内で `python -m pip install -e sdk/python` を使用できます。公開済み0.5.0の利用側では上記の配布アーカイブを使えます。

## 5. 次に実装する順序

1. 基準版5.4の正確な原本、スキーマ群、能力宣言を読める状態にする。
2. 重複キー、整数精度、JSON深さ・容量制限、未対応版を扱うパーサーと、読み込んだ原本を保持するモデルを実装する。
3. 最小のCore 5.4を読み、識別子・時間・参照の意味を保持する。パッケージでは未知の対応外データを黙って捨てない。
4. OSTFPの原本・各メンバー・素材の結び付きを維持する。展開後の値を元ZIPのハッシュと取り違えない。
5. 範囲を限定した編集を、両言語で同じフィクスチャーと意味に従って実装する。
6. Lite、変換、交換、生成連携、DSPなどを、依存関係と実際の利用要求に沿って追加する。

4.x・5.xの取り込みと6.0への移行は、規格側の互換性判断に結び付けます。低水準のbyte identityが書けたことだけを根拠に、移行成功や無損失を宣言しません。

C++とRustの開発プレビューは、共通の形式検査と限定的な読取を提供します。各言語の対応範囲はSDK対応表と個別READMEを参照してください。

## 6. 小さな範囲での制約

完全バイト列をメモリーに保持するため、大きな音声素材のストリーミング処理にはまだ対応していません。呼び出し側が渡す上限を超えるコピーは拒否しますが、呼び出し前に確保されたメモリーを制御する機能ではありません。TypeScriptは共有バックストアを拒否し、Pythonは `bytes` / `bytearray` のみを受け付けます。Python側ではcapture中の外部からの同時変更を呼び出し側で防いでください。

両言語のAPI表は [API_REFERENCE.md](API_REFERENCE.md) を参照してください。内部エラーの名前は開発用SDKの名前空間に属し、Generation ExchangeやEfficient Exchangeの既定コードへ自動変換されません。

## 7. 参照した一次資料

以下は2026-11-26に設計上の確認に用いた資料です。SDKを実行・検証した記録ではありません。

- [Microsoft TypeScript 5.9.3 release](https://github.com/microsoft/TypeScript/releases/tag/v5.9.3) — コンパイラーの固定版。
- [Node.js Web Crypto](https://nodejs.org/api/webcrypto.html) — `globalThis.crypto.subtle` とSHA-256 digestのAPI。
- [npm package.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-json/) — パッケージメタデータと `private` の扱い。
- [Python Packaging: writing pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) — ビルドバックエンドとプロジェクトメタデータ。
- [Python version specifiers](https://packaging.python.org/en/latest/specifications/version-specifiers/) — 開発版の `.devN` 表記。
- [Python hashlib](https://docs.python.org/3/library/hashlib.html) — バイト列のSHA-256。
- [Python dataclasses](https://docs.python.org/3/library/dataclasses.html) — 読み取り専用データの表現。

コードはMIT。基準版の仕様書・スキーマ等のライセンスは、基準版およびルートのライセンス方針を維持します。

Generation Exchangeの固定例回帰テストを実行する前に、`python tools/bootstrap_baseline.py` で基準ZIPを展開する。固定例が未展開の場合、該当シナリオにはスキップ理由が表示される。

### TypeScriptのソース検証

Node.js 24.19.0を使い、固定5.4資料を展開済みのリポジトリルートで実行する。

~~~text
node --experimental-transform-types tools/check_typescript_sdk_source.mjs
~~~

Nodeの型変換でSDKソースを読み、両テストファイルを実行する。正式ビルドと型検査はsdk/typescriptのnpmコマンドを別途使用する。

### Efficient Exchange の受信を再開する

アプリケーション側で、検査した要求と応答の元バイトをペアで保存する。再開時には元のペアを復元APIに渡し、新たに検査した不足範囲のチャンクと組み立てる。完成した blob は全体のダイジェストと長さの照合後に利用する。保存先と保持期間はアプリケーションが管理する。共通サンプルは fixtures/efficient-blob-cases.json の resume-with-retained-pieces を参照。

### MIDI audition and take adoption

The [Python session preview](python/README.md#midi-session-preview) connects a revision 1 Tool to host callbacks for selection, audition, atomic adoption and Undo. [Installed consumer](../examples/sdk/tool-session/README.md#installed-midi-session)

### Score edit CLI preview

Use the [development Python CLI](python/README.md#score-workspace--python-cli-preview) to review, save and undo velocity edits, note splits or scale additions in a local SQLite working copy. [Run the six installed-wheel cases](../examples/sdk/tools-editing/README.md#compare-score-edits).

### OSTFP Validator CLI

両SDKの ostf-validate FILE.ostfp は固定5.4.0 OSTFPを検査する。インストール済みPython SDKでは python -m ostf_sdk.validate_cli FILE.ostfp でも実行できる。リポジトリのTypeScriptソースでは Node 24 で node --experimental-transform-types tools/check_typescript_sdk_source.mjs --validator FILE.ostfp を使う。上限は入力16 MiB、展開64 MiB、1000メンバー。

標準出力のJSONには reportVersion、stage、diagnostics、error が含まれる。終了コードは所見なしで0、検査所見またはパッケージエラーで1、引数または入力取得エラーで2。入力ファイルは読み取り専用で扱う。

単体Core 5.4.0は ostf-validate --core FILE.ostf で検査する。ソースからは前述の実行コマンドの --validator の後に --core FILE.ostf を指定する。資源行の構造所見とSong参照エラーをreportVersion 1で返す。単体ファイルの診断の memberPath は null。終了コードと入力上限はOSTFPモードと共通。

PCM監査の一括照合では `ostf-validate --pcm-audit [--scope SCOPE] AUDIT.json PROFILE.json CLAIM_ID EVIDENCE_INDEX FILE.ostfp MEMBER [RESOURCE_ID LOCAL_FILE ...]` を使う。証拠インデックスは0から始まり、`MEMBER` はOSTFP内の報告書のパス。外部素材は資源IDとファイルパスの組を繰り返し指定する。各入力ファイルは最大16 MiB、比較素材の合計は最大64 MiB。成功時は `auditVerification` と終了コード0、照合失敗時は1、入力や用法のエラーは2を返す。

範囲を保存していない監査では、`--scope direct` で直接素材だけを選ぶ。`--scope dependencies,process,environment` は三つすべてを含み、必要な項目だけを指定することもできる。省略時は保存範囲を使い、保存範囲もなければ直接素材を選ぶ。保存範囲と矛盾する明示指定は照合エラーになる。

監査CLIの共通診断データは `sdk/fixtures/pcm-audit-cli-cases.json` にある。外部素材ファイルが存在しない場合と、ファイル指定を省略して素材が足りない場合では、JSONの検査段階と終了コードが異なる。

ローカルにインストールした配布物は `node tools/check_installed_sdk_clis.mjs INSTALLED_NPM_PACKAGE_DIR [VENV_PYTHON]` で検査できる。固定5.4.0の参照資料が必要。npm版のCLIでPCM監査の成功と共通診断6ケースを試し、Python実行パスを渡した場合は、その環境にインストールしたwheelのconsole entry pointにも同じケースを実行する。

### 隔離した配布物の検証

リポジトリのルートで固定5.4.0資料を展開し、Node/npm、TypeScript 5.9.3、Python 3.11以上、setuptools 77.0.3 を準備する。前回の環境は Node 24.19.0 と Python 3.13.9。npmの依存準備とPythonビルド依存の準備を先に済ませ、次のコマンドで実行する。

```text
node tools/check_sdk_distribution.mjs TSC_JS PYTHON [PIP_ZIPAPP [SCHEMA_DIRECTORY AJV_2020_MODULE_PATH]]
```

配布物のAPIグループだけを再確認するときは、インストール済みのnpm利用側ディレクトリとPythonのインストール先を指定する。

```text
node tools/check_installed_sdk_api_groups.mjs TSC PYTHON NPM_CONSUMER PYTHON_SITE
```

Windowsの配布CIでは、同じインストール先をNode.js 22.0.0とPython 3.11.9で開き、MusicXMLの冒頭テンポと反復取り込みの試験結果を配布検証時の記録とバイト単位で照合する。

`TSC_JS` は固定コンパイラの `typescript/bin/tsc`、`PYTHON` は準備した環境のPython実行ファイル。通常はPython環境のpipを使い、埋め込み環境では用意した `pip.pyz` を第3引数に指定できる。

子プロセスごとの制限時間は既定で180秒です。検証環境に合わせて変更するには、実行前に環境変数 `OSTF_DISTRIBUTION_TIMEOUT_MS` をミリ秒で設定してください。PowerShellで600秒にする例は `$env:OSTF_DISTRIBUTION_TIMEOUT_MS = '600000'` です。

スキーマ付き検証では、同じチェックアウトで `node tools/build_native_draft_schemas.mjs NEW_DIRECTORY` を実行し、その出力を `SCHEMA_DIRECTORY` に渡す。配布検証は、入力を作業ディレクトリにコピーし、現行ソースから再生成したバンドルと全ファイル名・SHA-256・バイト長を比較する。相違があればファイル名を報告してパッケージのビルド前に終了する。

草案スキーマとAjvを指定して配布SDKの適合試験が通過すると、`verification.json` の `testedDraftWireVersions` に試験対象バンドルのワイヤ版が記録される。保存済み成果物の検査では、その値を識別情報で固定した `schema-audit.json` と照合する。各操作の対応範囲は適合試験の実行結果を参照する。

同じ実行で候補スキーマをローカル生成し、インストールしたnpmパッケージとwheelを使って候補版への移行、素材束縛、準備済みセッション、埋込証拠の試験を行う。結果は `installedCandidateSchemaAndSdkChecks` に記録する。公開配置の実ファイルは候補バンドルの参照を書き換えた構造と照合し、同じ適合ケースに使用する。候補バンドルの各ファイルの長さとSHA-256を `candidateSchemaFiles` に記録し、試験前後と保存済み成果物の検査時に照合する。

検査はネットワークなしでTypeScriptをビルドしてnpmアーカイブを作り、Python wheelもビルドする。両方を `artifacts/sdk-distribution-*` 内の新規ディレクトリへインストールして同じCLI検査を実行し、成功時に処理系の版と両配布物のSHA-256・長さを `verification.json` へ記録する。配布物と検証用ディレクトリはGitの管理外に置く。Git情報を取得できる環境では、`verification.json` の `sourceCheckout` に検証開始時と終了時のHEADと作業ツリーの状態を記録する。これは2時点の観測であり、成果物の同一性は引き続きハッシュで確認する。

配布検査は同じOSTF Toolsの試験をインストール済みのnpmとwheelに対して実行する。後続Clipの拡張依存衝突で一括編集を拒否し、元のOSTFPをそのまま再読込できるケースも含む。結果は `installedToolsEditingTests` に記録する。既存の匿名Scale試験モジュールと最小ホストを `OSTF_VST3_FIXTURE` と `OSTF_VST3_PROBE` に指定すると、ホスト作成コードから得たVST3提案を両SDKの候補OSTFP参照ホストでも確定し、両者のScoreバイト、競合拒否、Undo後の原本を比較する。

生成済みの試作スキーマの場所とAjv 2020のモジュールを末尾の2引数として追加すると、配布版を使った試作検査も行う。通常のpipを使う場合は、第3引数に空文字を指定する。インストール先を明示し、Pythonは隔離モードで実行する。この検査では両SDKのPortable DSPフォールバック置換、並行再送、改訂競合に加え、Converterでの移行レビュー文書抽出とGeneration履歴移行・元ZIP復元を実行する。結果は `installedDraftSchemaAndSdkChecks` に記録する。 入力スキーマは検査ディレクトリの `draft-schemas/` にコピーし、そのコピーから `schema-audit.json` を作成する。配布SDKの適合性検査も同じコピーを使い、`verification.json` の `draftSchemaCatalog` に目録のSHA-256とバイト長を記録する。

`ostf-validate --auto FILE.ostfp` は固定OSTFP 1.4.0と候補2.0.0をManifestから判別する。候補として判別したパッケージの版・参照の不一致は `--candidate` と同じ診断を返す。草案Manifestは `format-detection` で対応外と報告する。単体Scoreには `ostf-validate --auto-core FILE.ostf` を使う。Core 5.4.0と候補6.0.0をJSON本文の宣言から判別する。[Validator診断の読み方と実行例](../examples/sdk/validator-diagnostics.ja.md)も参照。

`node tools/verify_sdk_distribution_artifacts.mjs DISTRIBUTION_DIRECTORY` で、保存済みのnpm・wheel・スキーマ目録と、目録に記録されたスキーマファイルのサイズとSHA-256を再照合できる。配布物の同一性を確認する操作であり、SDKの動作試験は別に実行する。

構造検査を通過した場合は、単体CoreおよびOSTFP内のScoreに対して take-groups 段階まで検査する。診断の keyword には Take Group の診断コード、memberPath にはOSTFP内のScoreパスが入る。単体Coreでは memberPath は null。

候補OSTFPのホスト向け一覧は `ostf-validate --candidate-inventory FILE.ostfp` で取得できる。通常の候補検査に加え、成功時だけ `inventory` に素材・文書・履歴などの一覧を返す。

Audio Modelの検査には `ostf-validate --audio-model --auto FILE.ostfp` を使う。固定5.4と6.0候補を判別し、Production文書内の診断と、前提の不備で検査を保留したRenderをJSONに出力する。診断があれば終了コード1を返す。草案版Manifestなど自動判別の対象外は `format-detection` 段階で `SDK.UNSUPPORTED_FORMAT` を返す。

準備済み分散セッションの開始Visitと経路を確認するには `ostf-validate --prepared-session-route --auto FILE.ostfp` を使う。JSONの `preparedSessionRoute` は計画、Visit ID、開始添字、全区間を返し、対象セッションがなければ `null` を返す。不正なスナップショットは終了コード1と診断を返す。

有限計画を指定する場合は `ostf-validate --performance-plan PLAN_ID --auto-core FILE.ostf` または `ostf-validate --performance-plan PLAN_ID --auto FILE.ostfp` を使う。成功時の `performancePlan` はVisit順、演奏区間とTrack Partを返す。未解決の計画、区間の不整合、無効なPart置換は終了コード1とJSON診断を返す。

### OSTFPのLite変換

`ostf-convert collapse-package-lite FILE.ostfp OUTPUT` は、固定OSTFP 1.4.0をLite 1.0.0に厳密に変換できるか検査し、結果を標準出力にJSONで返す。既定ではプロジェクトIDを保持する。ラッパー専用と確認した場合の指定方法と実行例は [Liteの開発者向けサンプル](../examples/sdk/lite-expansion.md) を参照。

### OSTFP保持原本の出力

ostf-convert extract-original FILE.ostfp SOURCE_ID OUTPUT は、検証した原本を新しいファイルに書く。成功時は原本のSHA-256とバイト長をJSONで報告する。入力と展開の制限はValidatorと共通。出力先の親ディレクトリはハードリンクをサポートする必要がある。既存の出力先への書き込みはエラーになる。ソースからは Node 24のチェックコマンドで --validator の代わりに --converter extract-original FILE.ostfp SOURCE_ID OUTPUT を指定する。

```text
ostf-convert extract-migration-review FILE.ostfp MEMBER_PATH OUTPUT
```

`plan-migration` でレビュー対象として報告された文書のパスを指定する。両CLIは選択した1文書の元バイトを書き出し、診断コードと元ZIP・文書の識別子をJSONで返す。 例えば未知の補足文書には `draft-companion-unsupported`、必須の不透明文書には `required-opaque-document` が返る。元ZIPはそのまま保持する。対象外のパスはエラーになり、既存の出力ファイルは上書きしない。


任意補足を履歴に退避する場合は、`plan-migration` と `migrate-draft` の両方に `--archive-optional-supplement MEMBER_PATH` を指定する。パスはManifestと完全一致させる。成功時のJSONの `archiveOptionalSupplementPath` に選択パスが入る。必須文書の指定はエラーになる。

例えば移行計画が `extras/unknown.json` を任意の未対応補足文書として報告した場合、次の順で明示退避し、6.0候補から固定5.4原本を復元できます。入力名とメンバーパスを実際の値に置き換え、未使用の出力先を指定してください。

```text
ostf-convert plan-migration original.ostfp --archive-optional-supplement extras/unknown.json
ostf-convert migrate-draft original.ostfp draft.ostfp --archive-optional-supplement extras/unknown.json
ostf-convert migrate-candidate draft.ostfp candidate.ostfp
ostf-convert restore-candidate-source candidate.ostfp restored-original.ostfp
```

`candidate.ostfp` では補足文書をアクティブなメンバーから外し、補足文書を含む元ZIPを移行履歴に保持します。最後のコマンドが返す `identity` は、`original.ostfp` のSHA-256とバイト長に一致します。

`ostf-convert restore-source DRAFT.ostfp OUTPUT` は草案ZIPに記録された移行元を出力する。候補OSTFPから直接復元する場合は `ostf-convert restore-candidate-source CANDIDATE.ostfp OUTPUT` を使用する。成功時のJSONには historyId と元ZIPの identity が含まれる。他のConverter操作と同じ入力上限・排他的出力を使う。TypeScriptソースからは --converter restore-source DRAFT.ostfp OUTPUT を指定する。

ostf-convert plan-migration FILE.ostfp は移行元の識別子、対象版、移行可否と診断をJSONで返す。ostf-convert migrate-draft FILE.ostfp OUTPUT は移行可能な場合だけ試作ZIPを書き出し、出力識別子を追加する。両コマンドに `--archive-reproducibility PATH` または `--archive-generation PATH` を指定すると、その役割に該当する文書を元ZIPとともに履歴へ保持する。例えば固定例12は `ostf-convert migrate-draft 12-generation-candidate.ostfp migrated.ostfp --archive-generation generation.json` で移行できる。出力の `archiveGenerationPath` に選択パスを記録し、`restore-source` で元ZIPを復元できる。既存の出力先は上書きしない。計画の終了コードは可で0、不可で1、引数形式の誤りで2。

Special Tracksの参照やIDに不整合がある場合、`blockers` に `special-track-references-unverified`、Scoreのメンバーパス、`/specialTracks`、SDK診断が入る。ID衝突の診断文は相手側の宣言箇所を示す。

plan-migration と migrate-draft に --reissue-audio-renders を指定すると、既存SDKの限定条件でAudio Renderの記録を再発行する。JSONの reissueAudioRenders に指定値を返す。保存済み出力を利用し、再レンダリングは行わない。`--archive-reproducibility` や `--archive-generation` と併用でき、重複指定は引数エラーになる。

保存Renderを含む5.4 OSTFPで `draft-production-review-required` が出た場合は、計画に表示されたパスからProduction原本を抽出できます。次の例は対象パスが `production.json` の場合です。再発行指定を付けた移行計画が成功した場合に、未使用の出力先へ草案と候補を書き出します。指定後も未知のProductionホスト拡張などでレビューが必要な場合は、対象パスと原本を保全し、移行を保留します。保留状態で `migrate-draft` を呼び出すと、出力を作らず、標準出力のJSONに `eligible: false` と `blockers` を返して終了コード1で終了します。

```text
ostf-convert plan-migration original.ostfp
ostf-convert extract-migration-review original.ostfp production.json production-review.json
ostf-convert plan-migration original.ostfp --reissue-audio-renders
ostf-convert migrate-draft original.ostfp draft.ostfp --reissue-audio-renders
ostf-convert verify-render-migrations draft.ostfp
ostf-convert migrate-candidate draft.ostfp candidate.ostfp --reissue-audio-renders
ostf-convert verify-candidate-render candidate.ostfp HISTORY_ID
```

`HISTORY_ID` は、候補のProduction文書で再発行したRenderに記録された `org.ostf.render-candidate-migration` 拡張の `data.sourceHistoryId` に置き換えます。抽出結果の `sourceIdentity` と `identity` で元のZIPと抽出文書を照合できます。検証は保存済み出力を使った移行の再現を対象とします。

ostf-convert verify-render-migrations DRAFT.ostfp は移行由来のRender記録を照合し、元Render IDと履歴ZIP・出力バイトの識別子をJSONで返す。statusは verified、invalid、absent のいずれか。終了コードは verified のとき0、invalid・absentのとき1。出力ファイルは作成しない。

verify-render-migrations で入力を読み取れた後にSDKのパッケージ検査が失敗した場合は、status invalid と診断をJSONで返す。位置を特定できないSDKエラーの documentPath と pointer は null。

ostf-convert trace-render DRAFT.ostfp RENDER_ID [--max-hops N] は保存されたRenderの来歴を遡る。既定16段、履歴ZIP累積64 MiB、展開累積256 MiBで、各ZIPにも通常上限を適用する。固定版に到達すれば baseline と終了コード0、未接続または途中終了は unlinked または incomplete と終了コード1を返す。引数形式の誤りは2。

ostf-convert restore-snapshot DRAFT.ostfp HISTORY_ID OUTPUT は、指定した試作版の履歴プロジェクトを完全バイトで新規出力する。成功時は履歴IDとidentityをJSONで返す。固定5.4.0の移行元を取り出す場合は restore-source を使用する。
単体Coreの候補変換にはTypeScriptの `migrateDraftCoreToCandidate` またはPythonの `migrate_draft_core_to_candidate` を使う。入力は5.4に投影して完全バイトで再現できる `6.0.0-draft.1` のCore。両操作は原本、候補出力、両方の識別子を返す。
配布CLIの試験では `ostf-validate --candidate FILE.ostfp` の報告を候補ファイルの識別子と照合し、固定5.4のOSTFPを候補モードに渡した場合の拒否も確認する。
草案OSTFPを候補版へ書き出すには `ostf-convert migrate-candidate DRAFT.ostfp OUTPUT` を使う。保存Renderの再発行を明示する場合は末尾に `--reissue-audio-renders` を指定する。成功時は入力と出力のバイト識別子、出力のManifest・Score版をJSONで返す。既存の出力があれば `CLI.OUTPUT_EXISTS` を返す。
候補版の単体OSTFでは、`ostf-convert set-candidate-core-title CANDIDATE.ostf "New title" OUTPUT.ostf` で曲名を変更できます。JSONに入力と出力のSHA-256・バイト長を返します。既存ファイルへの上書きは終了コード1で拒否します。OSTFPに含まれるScoreには `set-candidate-score-title CANDIDATE.ostfp TITLE OUTPUT` を使用します。

候補OSTFPの副題を追加・置換するには `ostf-convert set-candidate-score-subtitle CANDIDATE.ostfp "Subtitle" OUTPUT.ostfp`、削除するには `ostf-convert remove-candidate-score-subtitle CANDIDATE.ostfp OUTPUT.ostfp` を使う。両操作とも入力・出力の識別子と再束縛した文書のパスをJSONで返し、既存ファイルは上書きしない。

候補OSTFPの曲名や副題に保存済みの値を指定した場合、出力には元ZIPの完全バイトを保存する。このときJSONの入力・出力識別子は同じになり、`rebound` は空配列になる。副題のない候補で削除を指定すると `SDK.UNSUPPORTED_FORMAT` を返す。

単体の候補OSTFは、TypeScript版・Python版の両方で次のコマンドを使用できます。JSON応答に入力と出力のSHA-256・バイト長を返し、既存ファイルへの上書きは終了コード1で拒否します。

```sh
ostf-convert set-candidate-core-subtitle CANDIDATE.ostf "補足" WITH_SUBTITLE.ostf
ostf-convert remove-candidate-core-subtitle WITH_SUBTITLE.ostf WITHOUT_SUBTITLE.ostf
```

候補OSTFPのManifestタイトルを変更するには、TypeScriptの `replaceCandidatePackageTitleAndReissueEvidence` またはPythonの `replace_candidate_package_title_and_reissue_evidence` を使う。入力ZIP、読込上限、新しいタイトル、既存の証拠役割それぞれの新しいID、証拠文書ごとのバイト上限を渡す。戻り値の `output` は再検査済みのZIPで、`reissued` で旧証拠の完全バイトと新しい識別情報を取得できる。ScoreやPrepared Distributed Session、素材は元のバイトを保持する。 [TypeScript・Pythonの保存例](../examples/sdk/candidate-manifest-evidence.ja.md)

CLIでは次のコマンドで保存する。証拠が存在しない役割には `-` を渡す。出力がすでにある場合は拒否する。JSONレポートには再発行した役割と旧ID・新ID・新しいバイト識別情報が含まれる。旧証拠は入力ファイルに残る。必要な場合は、レポートのメンバーパスを使い、入力ファイルから `extract-candidate-evidence` で取り出す。

```text
ostf-convert reissue-candidate-package-title INPUT.ostfp "New title" generation-v2 claim-v2 OUTPUT.ostfp
```

保存Renderの候補移行を履歴から検証するには `ostf-convert verify-candidate-render CANDIDATE.ostfp HISTORY_ID` を使う。履歴から再発行してZIP全体が一致すれば、入力履歴と候補出力の識別子を `status: "verified"` のJSONで返す。一致しない場合は `status: "invalid"`、構造化された診断、終了コード1を返す。

候補OSTFPから変換した5.4の保存Renderは、元の候補ZIPを指定して検証できます。埋込証拠付きの例では、投影時と同様に証拠バイト上限を指定します。

```console
ostf-convert verify-candidate-render-projection BASELINE.ostfp CANDIDATE.ostfp --max-archived-evidence-bytes 65536
```

JSONの `verified` 配列に、元と変換後のRender ID、両ZIPの識別子、Production文書パスが入ります。宣言済みの投影をすべて検証すると終了コード0、診断がある場合や投影宣言がない場合は終了コード1を返します。準備済みセッションを明示する場合は `--prepared-session FILE.json` を使用できます。
配布試験は保存Renderと埋込証拠を含む同一入力を両Converterへ渡し、候補版への変換、履歴からのZIP再現、後編集したZIPの拒否も確認する。結果は `verification.json` の `installedCandidateRenderCliChecks` に記録する。
単体の草案OSTFを候補Coreへ変換するには `ostf-convert migrate-candidate-core DRAFT.ostf OUTPUT` を使う。対応する入力は、固定5.4への投影と再移行で元の草案バイトを再現できるCore。成功時は原本と出力のバイト識別子と、出力のScore版をJSONで返す。
候補ZIPそのものを保存済み履歴に追加するには、`ostf-convert append-candidate-snapshot CANDIDATE.ostfp HISTORY_ID MEMBER_PATH OUTPUT` を使う。新しい履歴IDとZIP内のパス（例 `history/checkpoint.ostfp`）を指定する。入力に埋込証拠がある場合は `ostf-convert append-candidate-snapshot-with-evidence CANDIDATE.ostfp HISTORY_ID MEMBER_PATH GENERATION_ID_OR_DASH REPRODUCIBILITY_ID_OR_DASH OUTPUT` を使う。存在する証拠役割に新IDを、存在しない役割に `-` を指定する。レポートには履歴ID、旧証拠と新証拠のID、再発行したバイトの識別情報が含まれる。候補版で格納された履歴ZIPを取り出すには、`ostf-convert restore-candidate-snapshot CANDIDATE.ostfp HISTORY_ID OUTPUT` を使う。履歴の候補版と完全バイトを検査し、独立したZIP上限の内側で読み直した結果を保存する。出力が既存なら拒否する。

候補OSTFPの現行状態を固定5.4へ投影するには `ostf-convert project-candidate CANDIDATE.ostfp OUTPUT` を使う。成功時は出力のManifest版・Score版・バイト識別子と、省略した履歴IDをJSONで返す。埋込証拠を持つ入力では `--max-archived-evidence-bytes N` を指定すると、5.4出力から省略した証拠のパス・役割・識別子も返す。証拠の完全バイトは候補原本から `ostf-convert extract-candidate-evidence CANDIDATE.ostfp MEMBER_PATH OUTPUT` で取り出せる。対応範囲はAPIリファレンスを参照する。
準備済みセッションを固定0.7へ投影する場合は `project-candidate` に `--prepared-session FILE.json` を指定する。JSONには `participants` と正の整数 `maxDocumentBytes` を指定する。成功報告の `preparedSession` には、0.7スナップショットの識別子と、元のVisitと座標を示す `anchor` が含まれる。

`ostf-validate --audio-take-groups --auto FILE.ostfp` は固定OSTFP 1.4.0と候補OSTFP 2.0.0を判別し、保存時のComp選択とVisit指定を検査する。診断にはProductionのメンバーパス、JSON Pointer、対象IDが含まれる。終了コードは診断なしで0、診断または読取・形式エラーで1、引数またはファイル入力エラーで2となる。

### Managed Project Sync

Python development preview [ostf_sdk.project_sync](python/README.md#managed-project-sync-preview) exposes ProjectSession, ProjectView and Subscription for scoped background refresh and one in-memory Undo/Redo level. [Installed host and JS replay](../examples/sdk/tools-editing/README.md#managed-project-sync). Persistence and independent DAWs remain separate.

### Stored Project Sync

Python development preview [StoredProjectSession](python/README.md#stored-project-sync-preview) adds conditional SQLite saves and confirmed reload to ProjectSession. [Two connections and lost responses](../examples/sdk/tools-editing/README.md#stored-project-sync). No automatic merge, process crash recovery of unsaved edits or independent DAW verification.
