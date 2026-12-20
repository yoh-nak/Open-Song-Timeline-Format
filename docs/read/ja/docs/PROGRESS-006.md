<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-006.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-006.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-006.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-006.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)


[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[記録一覧](PROGRESS.md) · 501–600

## 2026-11-28 — 候補Renderの履歴検証CLI

両Converterに `verify-candidate-render` を追加した。保存Renderと両証拠を持つ入力をCLIから候補版へ再発行し、両CLIで候補ZIPと履歴からの再現結果が一致することを確認した。編集済みManifestは両CLIがSTALE_ARTIFACTで拒否した。今回は開発CLIの試験。次工程は保存Render付き候補の変換と履歴検証を配布CLIでも実行する。

## 2026-11-28 — 候補OSTFPへの変換を両配布CLIに追加

`ostf-convert migrate-candidate` を追加した。隔離インストール済みnpmとwheelで固定例04由来の草案を変換し、報告、出力バイト、既存出力の非上書きを照合した。保存RenderオプションはCLIに公開したが、この配布試験には保存Render付き入力を含めていない。ローカル記録は `artifacts/sdk-distribution-Oj3eSi/verification.json`。次工程は候補Renderの履歴検証をCLIから操作できるようにする。

## 2026-11-28 — 隔離配布版の候補Validatorを検証

インストール済みnpmで固定例04から候補OSTFPを生成し、配布npmとwheelのCLIから版・長さ・SHA-256が同じ報告で返ることを確認した。固定5.4を候補モードに渡した場合の拒否と、通常モードでの受理も確認した。ローカル記録は `artifacts/sdk-distribution-W5jJ4K/verification.json`。今回はCLIとOSTF Toolsの配布試験を実施し、スキーマ試験の再実行は行っていない。次工程は候補パッケージの変換を配布CLIから操作できるようにする。

## 2026-11-28 — 両Validator CLIから候補OSTFPを検査

`--candidate` を追加し、候補Readerの結果から版とアーカイブ・Scoreの識別子を共有JSON形式で返す。受入用例04の候補で両CLIの報告が一致した。固定5.4例を候補経路で拒否し、既存CLI経路で受理することも確認した。次工程は候補の検査をインストール済みCLIの配布試験に追加する。

## 2026-11-28 — Studio受入用の候補OSTFPを生成

隔離インストール済みnpmからPortable DSP例04の候補を書き出し、生成した `expected.json` の長さ・SHA-256が実ファイルと一致することを確認した。Studio `7e1dbd8` のPreviewの受理分岐は1.0.0〜1.2.0。候補2.0.0の製品受入は未実施。次工程は候補形式を扱う製品経路の実装と受入。

## 2026-11-28 — 配布検証に候補スキーマの識別情報を固定

隔離配布試験を再実行し、試験前後で候補バンドル16ファイルの長さとSHA-256が一致することを確認した。ローカルの `artifacts/sdk-distribution-4tQCc9/verification.json` からnpm、wheel、草案19ファイル、候補16ファイルを再照合した。試験用コピーの候補Coreを同じ長さで変更した例はSHA-256不一致で拒否した。次工程は正式版の配布構造と製品受入の証拠を照合する。

## 2026-11-28 — 配布版SDKで候補OSTFPの適合試験

`check_sdk_distribution.mjs` に候補試験を組み込み、 新規npmとwheelを隔離環境にオフラインでインストールした。候補15スキーマ、固定例03〜05の移行、候補素材束縛、埋込証拠、準備済みセッションを実行し、草案適合性と既存CLI・OSTF Tools試験も通過した。ローカル記録は `artifacts/sdk-distribution-Lw4uSX/verification.json`。次工程は候補スキーマの識別情報も配布検証記録に固定する。

## 2026-11-28 — 埋込証拠の改変拒否と保存Renderとの併用

Generation証拠の対象を改変し、記述子のSHA-256も更新した候補ZIPを両SDKが拒否した。2種の証拠と保存Renderを併用した草案の移行では、一つの履歴に元ZIPを保持し、両SDKで候補ZIPのSHA-256が一致した。履歴からの再発行照合も通過した。次工程は候補の適合試験を配布SDKにも適用する。

## 2026-11-28 — Generation・Reproducibilityの埋込証拠を候補へ再発行

候補系列OSTF-Package-Evidence 0.1.0を台帳、候補スキーマ、両SDKに追加した。両証拠を持つ草案で、元ZIPの完全バイト保持、両証拠が同じ候補Manifestの射影を指すこと、Reproducibilityがunknownであること、両SDKの候補ZIPのSHA-256一致を確認した。候補15スキーマを検査した。次工程は改変された候補証拠と保存Renderを併用するケースの検証。

## 2026-11-28 — 準備済みDistributed Sessionを候補OSTFPへ移行

候補系列をOSTF-Prepared-Distributed-Session 0.1.0とし、両SDKで準備済みスナップショットの移行と再読込を実装した。JSONの数値トークンの再直列化で生じた言語差を、版トークンの範囲編集に変更して解消した。候補14スキーマ、候補Scoreへの参照、同じ候補ZIPのSHA-256を確認した。次工程はGenerationとReproducibilityの埋込証拠への対応。

## 2026-11-28 — 保存Renderの候補ZIPを草案履歴から検証

両SDKで選択した草案履歴を独立したZIP上限で開き、再発行を再実行して候補ZIP全体の識別子を照合するAPIを追加した。両SDKの再現一致、TypeScriptで履歴上限超過とManifest変更の拒否を確認した。次工程は候補版未確定のアクティブ文書の契約を照合する。

## 2026-11-28 — 保存Renderを候補OSTFPへ明示的に再発行

両SDKに保存Renderの再発行を追加した。元の草案ZIP、音声バイト、既存履歴を保持し、新規Renderと候補Scoreを結び付ける。同じ草案入力で両SDKの候補ZIPのSHA-256が一致し、TypeScript試験で履歴と音声の完全バイトを照合した。次工程は候補Readerの履歴から再発行を検証する経路。

## 2026-11-28 — 候補OSTFPの移行対象と拒否ケースを検証

固定例03・04・05を草案経由で両SDKから候補版へ変換し、候補ZIPのSHA-256一致と素材・履歴の完全バイト保持を確認した。アクティブなGeneration証拠を持つ草案ZIPは両SDKで拒否した。保存Renderを含む入力の拒否はTypeScriptの既存Audio Model試験で確認した。次工程は保存Renderの候補移行規則と検証を作成する。

## 2026-11-28 — 両SDKで草案OSTFPを候補版に変換

固定例04を草案へ移行し、両SDKの候補変換が同じZIP識別子を返すことを確認した。候補ZIPを再読込し、原本・素材・既存履歴の完全バイトを保持することと、更新されたManifestとScoreの構造を照合した。次工程は未対応役割・保存Renderの拒否と、候補変換の検証対象を拡張する。

## 2026-11-28 — 両SDKで候補OSTFPの読み込み

候補Manifest 2.0.0とCore 6.0.0を扱う公開Readerを両SDKに追加した。既存のZIP・資源束縛・履歴検査を再利用し、候補で採用範囲が決まっていないアクティブ役割を拒否する。TypeScriptを再ビルドし、同じ素材付き候補ZIPを両SDKで読み、素材と原本の保持を確認した。候補版への書込は次工程。

## 2026-11-28 — 両SDKの単体Core候補変換

草案版Coreを候補6.0.0へ変換する公開APIと候補Coreの検査APIを追加した。既存の5.4投影と再移行による完全バイト照合を利用し、入力の版トークン以外を保持する。TypeScriptのビルドと候補スキーマ適合例、Pythonの公開APIで原本保持、出力バイト、候補の再読込を確認した。次工程はOSTFPのコンパニオン、素材および履歴を保持する候補変換。

## 2026-11-28 — 候補OSTFPのExpression素材束縛を検査

候補ZIPにExpressionの素材を追加し、文書パス・資源ID・素材IDをたどって、実バイトの長さとSHA-256を照合した。同じ長さの素材改変、存在しない資源ID、別文書への束縛を拒否した。13候補スキーマの生成と検査を再実行した。検査ツール内の例であり、両SDKの候補版移行は未実装。次工程は入力の再束縛を行う共通の移行手順をSDK側で実装する。

## 2026-11-28 — 候補OSTFPのZIP実バイトと参照を照合

候補13スキーマを再生成し、適合試験にTypeScriptのZIP部品による往復を追加した。Scoreと3文書のSHA-256を実バイトで確認し、正しいZIPでも文書ハッシュが古い例と、文書ハッシュを更新してもScore・Production参照が古い例を拒否した。候補版の公開SDKと素材付き移行は未検証。次工程は素材付きパッケージの束縛と移行経路を照合する。

## 2026-11-28 — 候補コンパニオンの文書本体を検査

Production・Expression・DSPの候補文書を適合検査に追加した。候補ScoreとProductionのJSONバイトからSHA-256を計算し、文書とManifestに設定した例を受理すること、3文書それぞれで固定版・草案版のペイロードと草案のScore指定を拒否することを確認した。ZIP内のハッシュ照合と両SDKによる候補版の読み書きは未検証。次工程はこれらの例を実際のOSTFPに格納し、改変時の検査を追加する。

## 2026-11-28 — 候補CoreとManifestの受理・拒否例

候補13スキーマを新規生成し、再現可能な検査ツールでコンパイルした。候補CoreとManifestの受理、旧版と草案の版指定、役割の重複、候補未定の役割の拒否を確認した。今回はスキーマの構造検査で、SDKやZIPの意味検証は未実行。次工程は素材・コンパニオン付きZIPで変更後のScoreと文書ハッシュの照合を試験する。

## 2026-11-28 — M5再束縛対象の候補スキーマを生成

生成ツールに `--candidate-rebind` を追加した。候補13スキーマをAjvでオフラインコンパイルし、ManifestのCore指定、3役割と任意補足の版を確認した。通常の草案18スキーマも再生成し、台帳監査を通過した。SDK動作は今回再実行していない。次工程は候補パッケージの正負の適合例と、移行時のピン更新を試験する。

## 2026-11-28 — 再束縛するコンパニオンの版候補

Production 0.8.0、Expression 1.1.0、DSP 1.1.0をM5の候補として記録し、5.4の版、草案系列、更新する束縛の順序を照合した。18スキーマを再生成し、6役割を含む台帳監査が通過した。今回はSDK動作を再実行していない。次工程は確定済みの構造差分を候補スキーマの生成へ反映する。

## 2026-11-28 — CoreとManifestの正式版候補の版結合

D6-101と移行レジストリにCore 6.0.0、OSTFP Manifest 2.0.0、ManifestのScore指定6.0.0を登録した。台帳監査で規格目標、草案シリーズ、ManifestのScore指定との一致を検査した。SDKの入出力の変更や再実行は今回の範囲外。次工程はコンパニオンごとの版候補と互換差分を照合し、候補変換の実装に反映する。

## 2026-11-28 — M5で正式版候補に引き継ぐ移行試験

開発計画で、固定5.4からの移行、編集後の原本復元と現状態投影、版・役割の不一致、草案から正式版候補への移行を照合した。既存の配布SDK試験の該当ケースを確認した。今回は規格資料の更新と差分検査を実施し、SDKの再実行は行っていない。次工程は採用する変更セットと各書込先の版を対応付ける。

## 2026-11-28 — 配布SDKの適合試験を草案ワイヤ版と照合

オフラインでnpmとwheelを再構築・インストールし、両配布CLI、編集、草案適合性の試験を実行した。検証報告の `testedDraftWireVersions` を草案目録と照合した。試験用コピーでManifestのScore版だけを5.4.0に変更すると拒否され、旧形式の報告も引き続き検証できた。次工程はM5の採用状況と正式版候補に必要な移行ケースの照合。実製品の受入検証は別途残る。

## 2026-11-28 — 配布目録にワイヤ版の組み合わせを記録

草案目録に Core、OSTFP、Manifest の Score 版、任意補足の組み合わせを出力した。正式版候補で照合するスキーマと両 SDK の条件を配布文書に記載した。新規の一時ディレクトリで18スキーマを生成し、6役割・19ファイル・65参照の監査と目録出力を確認した。SDKの再実行は今回の検証に含まない。次工程は配布 SDK の適合試験結果を目録のワイヤ版に紐付ける。

## 2026-11-28 — 公式リポジトリ名に対応する公開スキーマID候補

公開スキーマの版付き名前空間候補を移行レジストリに記録した。草案目録が候補IDを出力し、継承する固定5.4のIDとの衝突を検査する。Ajvでその候補をネットワーク接続なしに登録し、18スキーマをコンパイルして従来の正例・負例の判定と照合した。

台帳監査とAjv・両SDKの草案適合性検査を実行した。URLの配備は未検証。次工程は採用候補となるワイヤ版の組み合わせと、正式な配布バンドルの互換条件を照合する。

## 2026-11-28 — 正式リリース条件を成果物ごとに照合

公開方針の現状表を初期スターター時点から更新した。固定5.4資料、6.0草案、両SDK、互換移行、Studio・第三者ホスト、配布の各項目に、確認済みの範囲と正式版に残る条件を記載した。保存済みのnpm、wheel、目録とスキーマ19ファイルを識別子検査で再確認した。今回はSDK動作を再実行していない。

次工程は、公開識別子とM5採用条項に必要な条件を具体化する。製品ビルドによる受入は独立して追跡する。

## 2026-11-28 — 保存済み配布検査の成果物を再照合

`tools/verify_sdk_distribution_artifacts.mjs` を追加した。隔離配布ディレクトリのnpm、wheel、草案スキーマ目録と、目録に記録された全ファイルをSHA-256・長さで照合する。前工程の `sdk-distribution-DrIJIV` で19ファイルを確認し、別の試験用コピーでCoreスキーマを同じ長さのまま改変するとハッシュ不一致で拒否した。

今回は成果物の同一性を検証した。次工程は検証した配布物と仕様草案の版を、正式版に必要な条件の一覧へ対応付ける。

## 2026-11-28 — 配布検査で同じスキーマの目録を保存

`check_sdk_distribution.mjs` がスキーマを検査用ディレクトリにコピーし、そのコピーの目録生成と配布SDK検査を実行する。生成した目録のSHA-256と長さを、npmとwheelの識別子と同じ `verification.json` に記録する。元ディレクトリ・コピー・目録に記録された19ファイルの識別子が一致し、ファイル間参照65件を解決した。

配布CLI、OSTF Tools、Ajv・両SDKの適合性検査は成功した。目録の識別子と検証JSONの一致も確認した。実行先はGit管理外の `artifacts/sdk-distribution-DrIJIV/`。次工程はこの検証記録を使い、リリースに必要な成果物ごとの検証範囲と残条件を照合する。

## 2026-11-28 — 配布版Converterで移行操作を検証

npmとwheelをオフラインで再構築して隔離先にインストールし、移行レビュー文書の抽出とGeneration履歴移行を両配布SDKで実行した。元文書の完全一致、既存出力の非上書き、固定例12の元ZIP復元を確認した。既存の配布CLI、OSTF Tools試験、Ajv・両SDKの草案適合性検査も通過した。

`artifacts/sdk-distribution-6qxHAS/` に配布物の識別子と検査結果 `verification.json`、同じ検査スキーマの独立監査 `schema-audit.json` を保存した。次工程は配布検査にスキーマ目録の同時出力を組み込み、正式版の残条件を各成果物に対応付ける。

## 2026-11-28 — Generation履歴移行を両Converter CLIへ接続

`plan-migration` と `migrate-draft` に `--archive-generation PATH` を追加した。固定例12では、明示指定なしの保留、指定時の計画と移行、同じ指定の重複拒否を確認した。移行後のアクティブなGeneration文書は除かれ、両CLIの `restore-source` で元ZIPが完全一致した。

Ajv・両SDKの草案適合性検査とCLI試験を実行した。次工程はローカル配布物を再構築し、追加したCLI操作を配布物から再実行する。

## 2026-11-28 — Converter CLIから移行レビュー文書を抽出

TypeScript・PythonのConverterに `extract-migration-review` を追加した。明示したメンバーパスの元文書だけを新規ファイルに書き出し、診断と元ZIP・文書の識別子をJSONで返す。共通試験では、両CLIの報告、出力バイト、対象外パスの拒否、既存出力の非上書きを確認した。

Ajv・両SDKの草案適合性とCLI検査を実行した。次工程は、新しい抽出を含むローカル配布検査の再実行と、Generationの履歴移行オプションのCLI接続。

## 2026-11-28 — 移行前の確認対象を元バイトのまま抽出

両SDKに限定再束縛のレビューを必要とする元コンパニオンの抽出APIを追加した。元ZIPの完全バイトと識別子に加え、対象パス、診断、文書の完全バイトと識別子を返す。Production・Expression・DSPの未知拡張作例で、対象文書と完全一致し、抽出上限を1バイト下回る指定で拒否することを検査した。

TypeScriptビルド、Ajvと両SDKの草案適合性検査を実行した。次工程は、レビュー資料の抽出を開発用CLIからも利用できるようにする。

## 2026-11-28 — 空の拡張欄を含むExpression・DSPの往復移行

ExpressionとPortable DSPの文書ルート、DSPグラフの `extensions` が空オブジェクトなら、両SDKと草案スキーマが受理するようにした。固定例03と05の派生例を草案に移行し、5.4へ戻して対象文書のバイトを照合した。空でない未知拡張は事前検査で引き続き保留する。

TypeScriptビルドとAjv・両SDKの草案適合性チェックを実行した。次は未知拡張が存在する場合に、再束縛を伴わず保管・抽出できる経路の対応範囲を照合する。

## 2026-11-28 — 固定版コンパニオンの未知拡張と移行診断を検証

固定例03・05から、Production 0.7.0、Expression 1.0.0、Portable DSP 1.0.0それぞれに未知拡張を追加したパッケージを作成した。固定版スキーマとReaderは文書を受理し、草案の移行事前検査は対象パスを示して保留した。両SDKで元ZIPと拡張を含む文書の完全バイトを保持し、実際の移行も拒否することを確認した。

Ajv・両SDKの草案適合性チェックを実行した。次工程は、明示された拡張の依存を解決できる場合に、保持や再束縛を許可できる条件の検討。

## 2026-11-28 — 草案コンパニオンの継承元と移行方式を版台帳へ記録

全6アクティブ役割を固定5.4の系列・版・スキーマに対応付け、草案の移行方式を目録に出力する。Production、Expression、DSPは限定再束縛、Distributedは準備済みスナップショットの新規作成、GenerationとReproducibilityは履歴保持と新規証拠作成として記録した。正式版番号の欄は未確定とした。

草案バンドルを生成し、固定版系列とスキーマ、6役割、19ファイルと65件のファイル間参照を監査した。この変更は台帳と検証ツールが対象で、SDK動作は再実行していない。次工程は限定再束縛で拒否される有効な5.4文書について、保持と新版での読み方を照合する。

## 2026-11-28 — 全6役割でコンパニオン本体の版を検証

各役割の有効な作例から文書本体の版だけを変え、Manifestの版を保ったまま文書ハッシュを更新した。Ajvと両SDKで拒否することを検査した。生成・再現性の埋込証拠のReaderでは、本体の系列・版の違いを構造診断とし、対応する証拠の対象が古い場合の診断と区別する。

TypeScriptビルド、Ajv・両SDKの草案適合性検査、TypeScript全58件とPython全47件を実行した。次工程は正式な版結合と対応する文書・SDKの範囲を照合する。

## 2026-11-28 — 固定版・草案・未発行版の版結合を検証

同じ最小Scoreから、固定版と草案の正しい組み合わせ、ManifestとScore記述子の混在、記述子とメンバー実体の混在、未発行の版を使う7件のZIPを作成した。両SDKの固定版Readerと草案Readerが、それぞれ対応する正例だけを受理して元ZIPを保持し、残りを版の不一致として拒否した。

Ajv・両SDKの草案適合性検査を実行した。この検査は版を区別する目的であり、正式版の互換性や公開識別子は未確定。次は正式候補の各コンパニオンが固定版の意味を継承する条件を個別に整理する。

## 2026-11-28 — スキーマ識別子の切替をオフラインで検証

6.0草案のスキーマの複製に、検証用の絶対IDを割り当てた。草案から別ファイルに向く参照を検証用IDまたは固定5.4の既存IDに解決し、継承スキーマは変更せず登録した。Ajvで18ファイルをコンパイルし、既存の正例・負例の構造検査が元のバンドルと一致することを確認した。

Ajvと両SDKによる草案適合性検査を実行した。ID切替の照合はAjvの構造検査が対象で、ワイヤ版の変更は未検証。次は公開する系列ごとの版結合と名前空間を、固定5.4との互換条件と照合する。

## 2026-11-28 — 草案スキーマの参照先を配布目録で検査

生成器と目録監査が同じ参照解決処理を使うようにした。生成済みバンドルから参照元・参照文字列・参照先ファイルを目録に出力し、同一ファイル内と別ファイルのJSON Pointerも照合する。別ファイルへの参照は65件で、Manifestの履歴参照を存在しないポインターへ差し替えた作例は監査で拒否された。

バンドル生成と台帳監査が成功した。この工程ではSDKの実行検証を追加していない。次は公開識別子へ移る場合の参照先候補を、この目録を使って照合する。

## 2026-11-28 — 草案の役割とスキーマファイル名を台帳で照合

全6役割のファイル名を移行レジストリに記録し、ビルド・監査・適合性検査から参照するようにした。草案目録に役割、系列、版、ファイル名を出力する。Distributed Sessionのスナップショットとイベントは別ファイルであり、GenerationとReproducibilityは共通の証拠スキーマを参照する。

生成した18スキーマとライセンス19ファイルが以前のバンドルと完全一致し、台帳検査とAjv・両SDKの草案適合性チェックが成功した。公開スキーマIDは未決定。次工程は草案目録から、正式候補に昇格する際に更新すべき識別子と参照を確認する。

## 2026-11-28 — 草案Manifestの重複役割を読込時に診断

TypeScript・Pythonの草案OSTFP Readerが、コンパニオンの内容を解釈する前に、Manifestのアクティブ役割の重複を検査する。全6役割について異なるIDとパスを持つ2メンバーを宣言し、両SDKが役割名を含む同じ診断を返すことを確認した。固定5.4の読込規則は従来どおりとする。

TypeScriptビルドとAjv・両SDKの草案適合性検査が成功した。次工程は公開版の採用候補に残る、コンパニオン版名とファイル名の整合性を照合する。

## 2026-11-28 — 草案Manifestの全6役割を版・系列・件数で照合

試作レジストリから全6役割の記述子を組み立て、Ajvで正しい組み合わせの構造を受理し、異なる版・系列と重複役割を拒否することを確認した。異なる版を含む完全なZIPを両SDKで読み、全役割でManifest診断を返すことも確認した。

草案スキーマとSDKの適合性チェックを実行した。この検査は記述子と版の組み合わせが対象で、試作の版識別子は継続使用する。次工程は、実体付きの同一役割重複を両SDKでも検証する。

## 2026-11-28 — 配布SDKでOSTF Tools編集試験を実行

ローカル配布検査に、隔離先にインストールしたnpmとwheelで共通のOSTF Tools試験を実行する工程を追加した。後続Clipの依存衝突による一括編集拒否、Core拡張の保持、Production再束縛を配布SDKから検査した。TypeScript 13件とPython 11件が成功した。配布手順をSDKガイドに追記した。

次工程はOSTF Toolsの製品ホスト受入と、草案スキーマの正式化に向けた未確定項目の照合。

## 2026-11-28 — 一括ベロシティ編集の拡張依存衝突を検証

2クリップのうち後続クリップの編集Noteだけに有効な拡張が依存する5.4作例を追加した。先頭クリップ単独の編集は成功し、一括処理は両SDKのCore・OSTFP APIで拡張のポインターを返して拒否した。OSTFP入力バイトを再読込し、Scoreとローカル素材が完全一致することを確認した。

TypeScriptツール検査13件、Pythonツール検査11件が成功した。対象はSDKの候補作成で、製品ホストのファイル置換は検証していない。次は配布SDKでも同じ編集診断を照合し、リリース監査に反映する。

## 2026-11-28 — Comp出力の編集でCore拡張の依存を検証

Core 5.4の明示選択したComp出力をベロシティ変更する経路で、出力Noteに依存する拡張はレビューを求め、Note Linkが指す元TakeのNoteだけに依存する拡張はバイト単位で保持することを両SDKで確認した。規格草案とSDK対応範囲を更新した。

TypeScriptのツール検査13件、Pythonのツール検査11件が成功した。今回の拡張付きComp試験は単体Coreを対象とする。次は出力が複数Clipにまたがる編集で、一部に依存の衝突があるときに結果が返らないことを確認する。

## 2026-11-28 — 拡張保持とProduction再束縛を同時に検証

Core 5.4.0の拡張を含むManifest 1.4.0のOSTFPに、Production Session 0.7.0のルーティング、ミキサー自動化、素材束縛を組み合わせた。Note分割後の再読込で、ScoreとProductionのハッシュ、単体編集と同一のScore、Scoreハッシュ以外のProductionバイト、束縛先素材の完全一致を検査した。

TypeScriptのツール検査13件とPythonのツール検査11件が成功した。試験は限定分割と保存を対象とし、再生は未実施。次は採用済みCompに対する編集や別のID変更操作の依存確認を比較する。

## 2026-11-28 — 拡張付きOSTFPのNote分割と再読込を検証

固定Core 5.4.0とManifest 1.4.0の作例で、分割するNoteへの拡張依存を持つOSTFPが対象ポインター付きで拒否された。独立したNoteへの拡張依存を持つOSTFPは保存後に読み直せ、単体編集とScoreバイトが一致し、同梱素材も完全一致した。規格草案と検証範囲を更新した。

TypeScriptのツール検査13件、Pythonのツール検査11件が成功した。試験パッケージにはProduction文書を含めていない。次工程は拡張と同時にProductionを再束縛する組み合わせ、および他のID変更経路の照合。

## 2026-11-28 — Core拡張の依存確認をNote分割へ適用

両SDKが直接Noteのベロシティ変更と分割で同じ依存確認を使用する。固定5.4の分割で元Note IDを最初の断片に残す場合でも、元Noteに依存する有効な拡張はレビューを要求する。別Noteへの依存を持つ拡張は空白・数値表記を含む元バイトを保持した。規格草案とAPIリファレンスを更新した。

TypeScriptビルドとツール検査13件、Pythonのツール検査11件が成功した。拡張付きOSTFPの分割を直接検証するケースと、分割以外のID変更への適用が残る。

## 2026-11-28 — 局所参照を持つCore拡張とベロシティ編集を照合

両SDKの直接Clip編集で、現在有効な拡張の局所参照を型・IDで解決する。変更Noteと所属Clip・Trackの参照はレビューを要求し、一意に解決できる無関係なNoteの拡張は元バイトを維持した。未解決参照の拒否も確認した。影響範囲を判定できない他の参照種別はレビュー対象とした。

TypeScriptのビルドと対象1件、Pythonのツール検査11件が成功した。規格草案およびAPIリファレンスを更新した。次はNote分割などIDや所属が変わる編集で、同じ参照保護を適用できるか確認する。

## 2026-11-28 — 文書全体に依存するCore拡張の編集前確認

両SDKの直接ClipベロシティWriterで、現在有効な文書全体依存の拡張を持つScoreの値変更を拒否し、対象のJSON Pointerを返す。固定5.4と6.0草案の入力で拒否を検査し、依存なしの未検証拡張を保持する既存例も確認した。規格草案とSDKリファレンスを更新した。

TypeScriptビルドと全58件、Python全47件を実行した。次は `scope: objects` の局所参照を使って、影響する編集と独立な編集を区別する。

## 2026-11-28 — 限定編集を挟んだ未知Core拡張の保持を検証

状態が `unverified`、依存範囲が `none` の未知拡張を含む共通例で、5.4 Coreから試作Coreに移行し、選択Noteのベロシティを編集して5.4へ戻した。期待するScoreと完全一致し、拡張内のエスケープ、指数表記、空白が維持された。規格草案にこの検証範囲を記載した。

TypeScriptの対象1件とPythonのツール検査11件が成功した。現在の依存を宣言する未知拡張について、編集の前後で状態を維持できる条件は別途検証する。

## 2026-11-28 — 固定5.4からの継承と6.0草案の境界を照合

適合性台帳の19系列に、継承スキーマ、試作差分、履歴・証拠の試作、固定版を参照する系列の区分を記録した。監査で系列の過不足と草案本文への参照を検査する。スキーマバンドル資料に区分の意味を記載した。

`check_conformance_inventory.mjs` が19系列、89基準メンバー、草案バンドル19ファイルを確認した。この工程でSDKの動作試験は追加していない。次は個別の採否判断で、既存の拡張・成果物を保持できる読み手と編集時の条件を照合する。

## 2026-11-28 — 草案スキーマ配布物の版とバイト識別を監査

監査ツールが生成ディレクトリのファイル識別子を出力できるようにした。コピーされた固定スキーマとライセンスを元のバイトと照合し、草案が公開IDを宣言していないことを検査する。スキーマ18件とライセンスで成功し、ライセンスを変更した試験入力は拒否した。規格草案に使い方を記載した。次工程は正式識別子を決める前に、継承する章と置き換える章の境界を明示する。

## 2026-11-28 — ローカル配布npmでGeneration履歴サンプルを検証

`check_sdk_distribution.mjs` が新しく梱包・インストールしたnpmのエントリーから既存サンプルを実行し、変更1件とExpression報告パスを確認する。出力を配布検査のJSONへ保存する。開発ツリーの実行結果と比較し、要求・候補の識別子を含めて一致した。

ローカルnpmとPython wheelをオフラインで構築し、インストール済みCLIと草案スキーマ適合性検査が成功した。通常の実行では既存Python環境のsetuptoolsメタデータにアクセスできなかったため、梱包検査を許可された実行で再試行した。次工程は正式スキーマの残条件と、Studio実製品の受入範囲の照合。

## 2026-11-28 — Generation履歴から候補を作る実行例を追加

`examples/sdk/generation_from_history.mjs` で固定5.4例12を履歴から完全復元し、新しいContextと要求を作成したうえで、手書きの1ノート変更を候補として検証する。事前に確認する対象、識別子の照合、旧Expression報告の明示的な履歴保存をAPIリファレンスから参照できるようにした。

Nodeで実行し、変更ノート1件、履歴保存したExpression文書パス、要求と候補の識別子を出力することを確認した。例は候補の作成と検証までを扱う。次工程は配布SDKから同じ例を実行できることの確認と、6.0の残りの適合条件の照合。

## 2026-11-28 — Generation履歴から新しい要求を発行する経路を検証

固定例12を履歴保存してから復元し、既存の候補出力Contextを移行した成果物に対して新しい要求を作成した。両SDKで元ZIPの完全一致、候補の来歴、新しい要求の対象識別子を検査した。規格草案とAPIリファレンスに手順を記載した。

TypeScript全58件、Python全47件が成功した。新しい生成処理や結果の再発行は実行していない。既存試験の手書き候補の照合と採用も成功した。次は、この往復を独立したSDK使用例として実行できるようにする。

## 2026-11-28 — 固定5.4のGenerationを保持して草案へ移行

TypeScript・Pythonの移行APIに、ManifestのGeneration文書パスを明示して履歴へ保存するオプションを追加した。既存の再現性保存経路を共有し、アクティブ文書との共有素材を維持する。規格草案とAPIリファレンスに固定例を記載した。

TypeScriptのビルドとAjv・両SDKの草案適合性チェックで、固定例10・12を移行して元ZIPを完全復元し、例09の既存経路も確認した。アクティブ証拠の再発行とStudio製品の受入は未検証。次は履歴保持パッケージに対するGeneration要求の再発行と対象照合を検証する。

## 2026-11-28 — 固定5.4の再現性・生成例で移行境界を検証

固定例09・10・12を両SDKの移行事前検査に追加した。通常の移行では対象文書のパスを報告し、元ZIPを完全に保持することを確認した。例09は明示的な履歴保存で移行し、アクティブ文書に旧Reproducibilityが残らず、元ZIPを完全に復元できることを確認した。規格草案とSDK対応表に使用例を記載した。

`tools/check_native_draft_schemas.mjs` をAjv・両SDKで実行した。Generation証拠のアクティブ再発行とStudio製品の受入は未検証。次はGeneration証拠の変換条件を草案の証拠形式および既存Generation候補APIと照合する。

## 2026-11-28 — Studio向けOSTFP受入用データを生成

Studioの読込関数の保存版、外部素材の条件、サイズ上限をSDKと照合して連携ガイドに記載した。固定例05から原本・6.0草案・5.4投影の3ファイルと期待値を生成する例を追加した。ProductionのリソースIDで代替素材の束縛を引き、ZIP内素材のSHA-256と長さを照合する。

生成例を実行し、Pythonから3ファイルを再読込してTypeScriptの一覧と保存済み代替Regionが一致することを確認した。Studioの受入と再生は未実施。次はStudioの対象ビルドで製品の読込結果を記録しつつ、規格側では未検証の互換性・移行項目の適合データを追加する。

## 2026-11-28 — ホスト向け一覧に外部素材の宣言を追加

固定Manifest 1.4.0の外部素材宣言を、TypeScript・Python両SDKの一覧APIで取得できるようにした。保存URIは読み取り専用の情報として扱う。未解決外部IDと文書内の未束縛リソースは個別に返す。草案の読込境界とStudio向け手順を更新した。

TypeScriptのビルドと全58件、Python全47件が成功した。固定5.4由来の試験で警告扱いの外部宣言と未束縛DSPリソースの一覧を確認した。Studio実製品での読込・再生は未検証。次工程はStudio側の読込上限とSDKで受理できる保存版の対応表を作り、固定例を使った製品側の受入試験につなげる。

## 2026-11-28 — Studio向けのOSTFP版・素材束縛一覧

TypeScriptとPythonに、検査済みOSTFPから元ZIP識別子、Manifest・Score・付随文書の保存版、素材束縛を取得するAPIを追加した。束縛のキーは文書パス、リソース種別、リソースIDの組で、未束縛・外部未解決・必須不透明の各項目を確認できる。Manifestの既存の表現を利用した。Studio連携資料に使用例を記載した。

TypeScriptビルドと `check_native_draft_schemas.mjs` が成功した。Manifest 1.4.0への投影ZIPを両SDKで検査し、出力一覧が一致し、Productionの新音声とDSPの旧音声がそれぞれ正しい素材へ解決されることを確認した。次工程は未束縛・外部参照を含む一覧例と、Studio側のManifest 1.4.0受理条件の検証。Studio実製品での読込・再生は未検証。

## 2026-11-28 — フォールバック置換の5.4投影とStudio読込条件を照合

両SDKで置換済み試作OSTFPを5.4へ投影し、Manifest 1.4.0、Production 0.7.0、Portable DSP 1.0.0を確認した。再読込後も元ソースはミュートされ、新しい保持音声が対象領域を担当し、旧音声は証拠として同じバイトを取得できた。PythonはTypeScriptが投影したZIPも再読込した。

check_native_draft_schemas.mjsがAjvと両SDKで成功し、適合性台帳も照合した。参照したStudioのsrc/ui/OstfpPreview.cppはManifest 1.2.0までを受理する。今回の1.4.0の実製品読込は未検証で、Studioの受理経路に対応が必要。次工程はStudio向け互換性の版・参照条件を整理し、SDK側の未検証適合範囲も並行して解消する。


## 2026-11-28 — インストール済み配布SDKでフォールバック確定を検証

配布検査に生成済み試作スキーマとAjvを指定できるようにした。npm・wheelを隔離先へインストールし、TypeScript本体とSQLiteアダプターをそのnpmからロードし、Pythonは隔離モードでインストール先を明示した。フォールバック確定の並行再送、別IDでの競合、同一IDで異なる候補の拒否、保存したZIPの完全一致を両配布SDKで確認した。

Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、setuptools 77.0.3で、ローカル配布物とCLI、Windowsの試験VST3、試作スキーマ検査が成功した。配布物の識別子と検査結果はGit管理外の artifacts/sdk-distribution-2lQONY/verification.json に記録した。次工程はStudioの既存ファイル読込経路で5.4互換投影と再生選択を照合する。Studio実機の再生は未実施。


## 2026-11-28 — Portable DSPフォールバック置換を原子的に確定

両SDKの既存Draft Adoptionストレージにフォールバック置換を接続した。固定Portable DSP §13の派生候補を検査し、原本識別子と保存先改訂の照合後に候補ZIPと確定記録を一括保存する。同じID・候補の並行要求は1件だけ保存し、もう一方に同じ記録を返す。別候補で同じIDを使うと拒否し、古い原本を別IDで送れば競合を返す。

TypeScriptビルドと全58件、Python 47件、両SDKのcheck_native_draft_schemas.mjsが成功した。SQLiteで候補ZIPの完全一致と受領記録1件を確認した。次工程はフォールバック置換の配布物再構築と、ホストが保存した再生選択をStudioで読み戻す経路の照合。実機の音響動作は未検証。


## 2026-11-28 — Portable DSPフォールバック置換の差分検証API

両SDKに、原本識別子と作成済み候補の照合APIを実装した。単一代替IDに対応するProduction領域、同じ音声形状の新規ローカル素材と束縛、関連ハッシュのみを差し替える候補を受理する。Scoreと他のメンバーはバイト単位で保持し、既存素材や文書の参照変更は拒否する。APIは検証済み候補を返し、永続化は呼び出し側が担当する。

TypeScriptビルド、check_native_draft_schemas.mjsの両SDK試験、適合性台帳照合が成功した。基準例05に由来する候補で、正しい置換、古い原本、無関係なProduction注記の変更を区別した。次工程は保存ストレージ側で改訂を再照合する確定・再送試験。実機での音響動作は未検証。


## 2026-11-28 — Portable DSPフォールバックの素材差し替えを検証

固定Portable DSP §13および例05を基に、新しい保持音声をProduction領域とDSP代替宣言へ束縛した。試作版の両SDKで、元ソースのミュート、新素材を選んだ再生計画、旧素材への証拠束縛、移行元ZIPの完全復元を確認した。古いProductionハッシュと領域の素材不一致は拒否した。新音声はテスト用バイト変更で、音響レンダリングは未実施。

check_native_draft_schemas.mjsがAjvおよびTypeScript・Pythonで成功し、適合性台帳も照合した。スキーマ変更はない。次工程は明示的なフォールバック置換のトランザクションで、古い原本や無関係な変更を拒否する条件の整備。今回の範囲は候補パッケージの再読込であり、専用の確定APIは未実装。


## 2026-11-28 — レンダー置換でExpressionとDSPの共有証拠を保持

draft-interop-cases.jsonのAudio Model deltaレンダー置換に、旧出力を共有するExpressionとPortable DSPの証拠素材を追加した。TypeScriptとPythonの採用経路で、再生計画が元入力と新出力を参照し、両Companionは旧出力の原本を参照し続けることを確認した。証拠の束縛も新出力へ変更する候補は両SDKが拒否し、保存済みプロジェクトを維持した。音響レンダリングは行っていない。

check_native_draft_schemas.mjsがAjvと両SDKで成功し、19 familyの台帳も照合した。スキーマ変更はない。次工程はAudio Modelの置換とは別に、Portable DSPが選ぶフォールバックレンダーそのものの置換と参照保持を確認する。


## 2026-11-28 — 候補採用と旧Expression報告の履歴化で共有素材を保持

固定例03の共有素材派生ケースに対し、試作移行後に最初のNoteのピッチを変更する生成候補を作成した。著者作成の旧Expression報告を履歴化し、両SDKのSQLite採用経路から保存済みプロジェクトを再読込した。現行Expressionは採用済みScoreのSHA-256を参照し、CoreとExpressionから共有素材の元バイトを取得できた。旧報告を含む移行元ZIPは履歴から完全復元した。

check_native_draft_schemas.mjsがAjvと両SDKで成功し、19 familyの適合性台帳も照合した。スキーマ変更はない。次工程はDSPレンダーを置換する際の共有素材と選択の保持。配布物再構築とStudio実製品の往復は未実施。


## 2026-11-28 — Expression参照更新時の共有素材を検証

固定5.4.0例03を基に、Coreと有効なExpressionが同じManifest素材をそれぞれ束縛するケースを追加した。6.0試作移行と5.4への投影で、Expressionが現行ScoreのSHA-256を指し、共有素材のバイトと両文書の束縛を保持することを確認した。履歴からは移行元OSTFP全体を完全復元した。スキーマや保存形式の変更はない。

check_native_draft_schemas.mjsがAjv、TypeScript・Python両SDKで成功し、適合性台帳の照合も通過した。次工程は候補採用で旧Expression報告を履歴化する経路、または有効なDSPレンダーを置換する経路の共有素材を確認する。配布物再構築とStudio実製品の往復は未実施。


## 2026-11-28 — 共有素材を保持したScore編集・移行・復元

固定Package and Migration §3の共有素材規則を、CoreとProductionが同じローカル素材を文書別のmemo宣言から参照する例で検証した。Scale追加でScoreとProductionのハッシュ連鎖を更新し、素材、両束縛、Productionのハッシュ参照以外の全バイトを維持した。別の資源種別を使った照会は拒否した。試作版への移行と5.4への投影で両束縛が解決し、履歴復元は編集済み移行元ZIPとバイト単位で一致した。

TypeScript関連テスト13件とPython 47件が成功した。適合性台帳へ対象と試験ファイルを記録した。次工程はアクティブなExpressionやDSPを再発行する操作でも素材の所有範囲を維持できるかの検証。配布物の再構築とStudio製Scale Editorの実機往復は未実施。


## 2026-11-28 — 固定基準資料と6.0試作の版結合を照合

適合性台帳の確認に、5.4.0展開原本89件の長さとSHA-256、対象19 familyと記載された規範節見出しの照合を追加した。生成スキーマを指定すると、移行契約台帳に対しCoreの版、OSTFPからのScore版固定、6種類のアクティブCompanionと任意補足文書の版結合を確認する。正式識別子は変更していない。

18スキーマを再生成し、版結合の検査と既存のcheck_native_draft_schemas.mjsをTypeScript・Pythonで実行して成功した。生成したExpressionスキーマからdraftサフィックスを除いた派生例は拒否された。次工程は、固定Manifestの共有素材を複数の文書から参照したまま片方を編集する互換性試験。正式版の適合性宣言とStudio製Scale Editorの公開アダプターは残作業。


## 2026-11-28 — 配布SDK再構築とStudio Scale Editor製品受け入れ検査

Scale要求エンコーダーを含むnpm・wheelを固定依存でオフライン構築し、独立Windows試験VST3のScale往復、Studio製Velocity Shaperの提案確定、両SDKの相互読込と配布CLIを再検証した。

tools/check_installed_sdk_clis.mjsにOSTF_STUDIO_SCALE_MODULEを追加した。指定VST3から公開IIDで提案を取得し、同じ提案を適用した単体CoreとOSTFPのScore、およびUndo後のZIPを照合する。試験VST3を入力した場合は完走した。Studioのpiano-dynamics-windows同梱Scale Editor（SHA-256 7b8ec62d1fa4c33a37a960eec51c20bdd582129e300d09a76493974c33a3dfc6）は検査で公開IID照会時にkResultFalseを返したため、製品適合は未確認。次工程は公開アダプターを含む製品ビルドでの再検証とStudio本体での再読込。


## 2026-11-28 — 公開Scale要求のSDKエンコードとStudio接続箇所

TypeScript・Pythonに公開Scale要求のエンコーダーを追加した。PPQ、半開区間、コード、スケールだけを送信し、原本や改訂はホストに保持する。UTF-8で65,536バイトを超える要求を拒否する。StudioのScaleEditor.cppのVST3照会点と、既存のProjectWriter経路を確認し、公開アダプターの接続と受け入れ条件を公式リポジトリに記録した。

TypeScriptビルドと関連テスト13件、Pythonの47件が成功した。SDKが生成した要求をWindowsの試験VST3にそのまま渡し、Scale提案を実際に取得した。配布検査は新APIを呼ぶよう更新したが、この変更での配布物再構築は未実施。次工程はStudio側の公開アダプターと実バイナリ往復。


## 2026-11-28 — PythonのScale参照ホストと配布SDK間の照合

Python SDKにDraftOstfpScaleHostを追加した。原本と改訂を照合してOSTFPの保存候補を作り、状態遷移をロックで保護する。別ホストの選択と競合した確定を拒否し、候補の破棄と元アーカイブへのUndoに対応する。Core／OSTFPのスキーマ変更はない。

Pythonの47件とtools/check_sdk_distribution.mjs が成功した。独立Windowsホストの同じVST3提案で、配布版PythonとTypeScriptの確定後Scoreバイトが一致し、Undoで原本ZIPを復元することを確認した。StudioのScaleEditor.cppにはStudio専用IIDの実装が現存し、公開IScaleProposalの接続は確認できなかった。次工程はStudio製アダプターと実製品の往復検証。


## 2026-11-28 — VST3 Scale提案のOSTFP確定とUndo

TypeScriptのDraftOstfpScaleHostを追加した。OSTFP 1.4から選択文脈を読み、既存のScore保存器で候補アーカイブを作る。改訂を照合して確定し、Undoでは元のアーカイブ全体を復元する。別ホストの選択、競合する確定、消費済みトランザクション、Undo後に古くなった選択を拒否する。ファイル形式の変更はない。

tools/check_sdk_distribution.mjs が成功した。独立WindowsホストのVST3応答を配布版TypeScript SDKへ渡し、単体Coreと再読込したOSTFPのScoreバイトが一致すること、Undo後にZIP原本が完全一致することを確認した。Pythonの参照ホスト追加、Studio製Scale Editorのアダプターと実製品での往復は残作業。


## 2026-11-28 — Scale Editor用VST3提案IIDの草案と実バイナリ試験

共通発見のedit-scaleに、試作IScaleProposalとC++のreadScaleProposalを追加した。ホストのPPQ・半開区間・Chord・Scaleを渡す二段階のバッファ契約と、追加提案の扱いを草案に定義した。既存のVelocity ABIとCoreスキーマに変更はない。SDK APIリファレンスと実装手順を更新した。

Windows試験バイナリを再構築した。ホストが配置したGコードを含む要求をVST3へ渡し、取得した提案を配布版TypeScript SDKでステージ・保存し、Core 5.4.0からコードと新規Scaleを読み戻した。tools/check_sdk_distribution.mjs のオフライン構築と両配布CLI検査が成功した。次工程はStudio Scale Editorのアダプターと、ネイティブScale提案のOSTFP保存・Undoの検証。


## 2026-11-28 — Studio製Velocity Shaperの非ゼロ編集をOSTFPで検証

前回と同じStudio製Windows VST3（SHA-256 28098708a8c9a3a3cf45a6579e6b5de5f30c7128f177bbb3bb1dc69cced7ab73）を使用した。テスト用にSelection offset +10を指定した製品固有のJUCE状態を、OSTFP 1.4の明示束縛から取得して独立ホストで適用した。公開IIDが返した60→70の提案を配布版TypeScript SDKで保存し、対象外ノートと元値未指定ノート、状態素材を維持して再読込した。

tools/check_sdk_distribution.mjs のオフラインnpm・wheel構築、製品バイナリの追加試験、既存の匿名VST3の両SDK往復と配布CLI検査が成功した。製品の編集確定はTypeScript経路で検証した。Studio本体での再読込とUndo、Scale Editorの公開IID対応は次工程。


## 2026-11-28 — Studio製Velocity Shaperの公開IIDと変更なし提案を検証

Studioのpiano-dynamics-windows配下のVelocity Shaper（SHA-256 28098708a8c9a3a3cf45a6579e6b5de5f30c7128f177bbb3bb1dc69cced7ab73）を独立Windowsホストで発見した。公開提案IIDは既定値で空配列を返し、従来の両SDKは拒否していた。空配列を変更なしとして読めるようにし、Undoや保存を発行しない契約を草案に追記した。

C++試験ホストを再構築し、実VST3の応答を両SDKへ渡して確認した。TypeScriptビルドと関連テスト13件、Pythonの47件が成功。確認した同梱Scale EditorはIID照会でkResultFalseを返した。非ゼロ設定でのVelocity編集確定、Scale Editor発見、Studioとの往復は未検証。次工程は実Velocity設定の適用と確定。


## 2026-11-28 — OSTFPから試験VST3のコンポーネント状態を復元

Windows試験ホストは再オープンしたOSTFP 1.4のProduction Session 0.7.0から、保存済みクラスIDと明示束縛された状態素材を取得する。同じクラスを初期化し、読み取り専用IBStreamでIComponent::setStateに状態を渡した。試験ツールでは同じ選択への提案が70から66に変わり、不適合な状態は拒否された。規格草案とC++手順を更新し、パッケージ形式は変更していない。

C++17で試験モジュールとホストを再構築し、tools/check_sdk_distribution.mjs によるオフラインnpm・wheel構築、相互再読込、配布CLI検査が成功した。次工程はStudio製アダプターと正式版の残条件の照合。コントローラー状態、実製品の状態復元・再生は未検証。


## 2026-11-28 — 保存済みVST3クラスIDで試験ホストを再接続

Windows試験ホストはVST3ファクトリーから得るクラスIDをGUIDフィールド順で出力する。Core 5.4.0／OSTFP 1.4の配布試験で、取得した値をProduction Session 0.7.0のpluginIdに保存し、再オープン後に一致するクラスだけを生成した。試験ツールの能力と提案を再取得し、通常クラスとの区別、未知IDの拒否、16進表記の大文字小文字を確認した。既存の任意pluginId表記と規格スキーマは維持した。

固定コンパイラでWindows試験モジュールとホストを再構築し、tools/check_sdk_distribution.mjs のオフラインnpm・wheel構築、相互再読込、配布CLI検査が成功した。通常環境からコンパイラを実行できなかったため承認済みの実行で再試行した。次工程は実コンポーネントへの状態適用の試験。Studio実製品は未検証。


## 2026-11-28 — Windows VST3の提案を配布SDKで保存・相互再読込

Windowsの独立ホストが試験VST3バイナリのIIDを発見し、返されたVelocity提案をインストール済みnpm・wheelで検査した。Core 5.4.0／OSTFP 1.4の保存後、相手側SDKでも同じScoreを読めることを確認した。OSTFPにはProduction Session 0.7.0のutilityとinstrument、ローカル状態素材を同梱し、順序・方針・原本バイトも再読込で照合した。

tools/check_sdk_distribution.mjs のオフライン構築・インストール・配布CLI検査が成功した。旧ローダーは試験引数を受け付けなかったため、提案を実装した既存のprobeを使用した。固定Python依存は通常サンドボックスで読めなかったため、許可された実行で検証した。保存された状態とスロット識別子は試験データ。次工程では保存済みプラグインIDと実クラスの対応および状態適用を検証する。Studio実製品は未検証。


## 2026-11-28 — 同一TrackのVST3音源とツールをScore編集後も保持

Production Session 0.7.0の既存device.roleとchannel.deviceIdsを使用し、限定Score保存にネイティブVST3 instrumentを追加した。再読込APIはonUnavailableも返し、未指定はnull／Noneとする。規格草案、API、対応表と使用例を更新した。スキーマ変更はない。

TypeScriptビルドと関連テスト13件、Pythonの47件が成功した。Scale用とVelocity用のツール、その後段の音源を一つのTrackに置き、Scale確定後に順序・ローカル状態素材・フォールバック指定を読み戻した。次工程はホスト実行時の復元と追加依存の照合。実製品の再生と状態復元は未検証。


## 2026-11-28 — 有効なネイティブVST3 utilityを含むScore保存

Production Session 0.7.0のdevice定義に従い、保存済みのVST3 utilityが有効かつ非バイパスでも、経路が一意で束縛済みローカル素材だけに依存する限定Score編集を許可した。onUnavailableの既存3値と保存済みフラグ、順序、状態素材を保持する。Portable DSP、デバイス用オートメーション、未検証のレンダー依存は既存の確認対象に残す。スキーマは変更していない。

TypeScriptビルドと全58件、Pythonの47件が成功した。非バイパスのScale用スロットとバイパス済みのVelocity用スロットの混在、ローカル状態バイト、指定したフォールバック方針を保存後に確認した。次工程は同一Track上のネイティブ音源を含む構成の照合。実プラグインでの動作は未検証。


## 2026-11-28 — ホスト向けに保存済みデバイス列の読取APIを追加

Production Session 0.7.0のchannel.deviceIdsを使用し、両SDKでチャンネル内のデバイス列と保存済みフラグ、記述子、ローカル状態の解決結果を返す。順序はデバイス宣言の配列順に依存しない。規格草案、API、対応表と使用例を更新した。

TypeScriptビルドと関連テスト13件、Pythonの47件が成功した。宣言順と逆のスロット順、束縛済みの状態バイト、未束縛の診断を再読込で確認した。実ホストでの状態適用と有効なデバイス列を伴うScore保存は未検証。次工程では有効なツール列の依存関係を確認する。


## 2026-11-28 — バイパス済みVST3ツールの状態素材を保持

Production Session 0.7.0のstateAssetIdとOSTFP 1.4のproductionAsset束縛を使用する。既存の検査でpluginStateのローカル束縛が解決できる場合、両SDKでScore編集後も状態バイトを保持する。未解決なら production-plugin-state-unresolved を報告し、保存を拒否する。規格草案とSDK資料を更新し、基準スキーマは維持した。

TypeScriptビルドと関連テスト13件、Pythonの47件が成功した。非テキスト状態バイトをScale編集後に同じ束縛で読み戻し、束縛を削除した場合の診断を確認した。次工程は有効なツール列の依存関係と実ホストでの復元条件の確認。プラグインへの状態適用は未検証。


## 2026-11-28 — Score編集後にバイパス済みVST3ツール構成を保持

Production Session 0.7.0のdevice、plugin、channel.deviceIdsを利用し、限定Score編集でバイパス済みの状態素材なしVST3 utilityを保持する。TypeScriptの試験ホストではIIDからの能力照合を同じ往復に接続した。両SDKで2スロットの順序と設定、更新後のScoreを確認した。スキーマは変更していない。

TypeScriptビルドと関連テスト13件、Pythonの47件が成功した。次工程は状態素材の保持条件と実製品の往復検証。実プラグインの実行と状態素材付き構成の保存は未検証。


## 2026-11-28 — Scale EditorのOSTFP往復試験

Studioに依存しないSDK試験で、ホスト側が作成したCore 5.4.0のコードをOSTFP 1.4から読み取り、ルートを使ってScaleを提案した。改訂照合付きでステージし、保存後にコードと新規Scale、素材の原本を読み戻す。古いアーカイブ識別子で再保存すると拒否されることも確認した。OSTF Tools草案に試験範囲を記録した。

TypeScriptの関連テスト13件、Pythonの47件が成功した。次工程では発見とツール構成の保存をこの往復に接続する。Studio実製品の相互運用は未検証。


## 2026-11-28 — Scale Editorの和声文脈を読むAPI

Core 5.4.0のharmony.chordsとharmony.scalesおよびOSTF Tools草案に基づき、両SDKで編集中の半開区間と交差する和声を抽出する。元の曲の時刻と順序、和声項目、PPQ、原本を保持する。OSTFPでは既存のScore読取結果から利用できる。規格草案と対応表、APIリファレンスを更新した。

TypeScriptビルドと関連テスト13件、Python 47件が成功した。境界に接するコードの除外、範囲開始前から続くコードの取得、原本保持、重複ID拒否、単体Coreで新規Scaleを書き出した後の再読込を確認した。次工程は独立ホストで読取から編集確定と再読込までをつなぐ。Studio実製品は未検証。


## 2026-11-28 — Scale Editorの確定候補で既存Scale IDを検査

Studio向けの単体CoreおよびOSTFPの追加保存経路と、ホストが使用する確定候補APIを照合した。既存ScaleのID欠落・空値・重複を、両SDKで構造エラーとして拒否する。Pythonでは既存区間の項目欠落もSDK診断へ統一した。Core 5.4.0の harmony.scales のスキーマは変更していない。

TypeScriptビルドと関連テスト13件、Pythonの47件が成功した。次工程はScale Editorに渡す和声文脈を既存の読取APIと照合する。Studio実製品での往復検証は未実施。


## 2026-11-28 — Note Splitterで拡張Directionを保持

Core 5.4.0の固定スキーマの vendorPointDirection、vendorRangeDirection、vendorDirectionParameters と COMPLETE_MANUAL.md の §98・§110–111 を参照した。両SDKで時刻と名前空間付きパラメーターを検査し、分割後も独自データを保持する。Score内の独自参照の意味と再生時の動作は検証対象外。

TypeScriptビルドとtool-negotiationの13件、Pythonの47件が成功した。OSTFP往復で一点および区間Directionの内容を確認した。Studio実製品の検証と配布物の再構築は未実施。リリース条件の照合を開始した。STATUS.jsonではネイティブ形式と正式スキーマが未確定で、SDKの正式適合性も未確認。次工程ではStudio向けの保存APIと実製品の往復で必要な検証範囲を照合する。


## 2026-11-28 — Note SplitterでChordを指すHarmony Scaleを保持

Core 5.4.0のharmony.chordsを検査し、ScaleのChord対象を一意に解決する。ChordとScaleのIDを新規Note断片IDの採番で予約する。OSTFPの編集・再読込で、オンコードのベース、拡張音程、重複するボイシング音、未指定ベロシティを保った。存在しないChordを指すScaleは拒否する。規格草案、APIリファレンス、SDK対応表と使用例を更新した。

TypeScriptは npm run build と npm test（58件）、Pythonは -m unittest discover -s sdk/python/tests（47件）が成功した。配布物の再構築とStudio実製品の往復は未実施。次工程は拡張Directionの契約と保存条件の照合。


## 2026-11-28 — 分割したNoteにHarmony Scale対象を引き継ぐ

Core 5.4.0のScaleが分割対象Noteを直接指す場合、元IDの対象トークンを保持し、その直後に新しい断片IDを発音順に追加する。Scaleの区間とその他の対象は維持する。対象追加をバイト上限内で行い、途中の候補は外部に公開しない。規格草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。n2を指すScaleにn2.splitが追加され、分割のない場合は元Scoreの全バイトが維持されることを両SDKで確認した。配布物の再構築とStudio実製品の往復は未実施。

次工程として、Chordが時刻付きHarmonyとScale対象の両方に現れることを確認した。Chordを含むScoreで、安定したChord IDを使う束縛を維持できる条件を検証する。拡張Directionの扱いも残る。

## 2026-11-28 — Note Splitterで時刻付きHarmony Scale参照を保持

Core 5.4.0のimprovisationでharmonyScalesを扱う。両SDKはScaleの音階・区間・IDを検査し、Section・Track・Clip・Noteへの既存束縛を解決する。Directionと各Scaleの交差区間で、参照先同士が重複する場合は拒否する。分割対象Noteへの直接束縛は未解決の編集意味を保持するため拒否し、他のScale宣言と参照は変更しない。仕様、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。OSTFPのScore分割と再読込で時刻付きScaleとClipへの束縛を保持し、1 Tickの重複と分割対象Noteへの直接束縛を拒否することを確認した。配布物再構築とStudio実製品往復は未実施。

次工程として、Scaleの対象にNoteも指定できることを確認した。分割後のNote IDへ対象束縛を引き継ぐ規則を、元IDと新規IDの扱いに合わせて定める。Chordを含むHarmonyおよび拡張Directionは今回未対応。

## 2026-11-28 — Note SplitterでSong音階と有効なKey参照を保持

Core 5.4.0のimprovisationでsongScaleとeffectiveKeyScaleを保持する。前者は明示されたSong音階を検査し、後者は開始時に有効なKeyと半開区間内のKey変更を照合する。両SDKは既存のNote・Key・音階宣言の意味を変更せず、未知の調を推定しない。仕様、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。OSTFPの分割・再読込でSong音階と区間内のKey変更を使うDirectionが維持された。明示Song音階の欠落と区間内の未知モードを拒否し、終了Tickちょうどの無調化は区間判定に含めないことを確認した。配布物再構築とStudio実製品往復は未実施。

次工程では、harmonyScalesが参照する時刻付きScaleの範囲、重複、およびNote・Clip等への対象束縛を検証する。分割するNoteに直接束縛されたHarmony Scaleの扱いには別途判断が必要。拡張Directionも未対応。

## 2026-11-28 — Note SplitterでexplicitScaleのimprovisationを保持

Core 5.4.0の編集対象TrackにあるimprovisationのexplicitScaleを保持する。主音の綴り、0を含む重複のない半音間隔、strict/preferred、半開Tick範囲、同種Directionの非重複を検査する。元Noteの音高は変更しない。仕様草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。OSTFP 1.4の分割・再読込後もDirectionと音高が一致し、間隔0の欠落と間隔の重複を拒否した。Studio実製品での往復と配布物の再構築は未実施。

次工程として固定5.4.0資料を確認した。effectiveKeyScaleは有効なKeyとKey変更を使い、songScaleは明示のSong音階を要する。harmonyScalesは参照されたScaleの時刻を使い、重なった参照に配列順の優先はない。これら参照型の保存と拡張Directionへの対応は未完了。

## 2026-11-28 — Note SplitterでpitchRange Directionを保持

Core 5.4.0の編集対象TrackにあるpitchRangeを維持する。両SDKで半開Tick区間、同種区間の非重複、0〜127の上下限順序、指定された楽器音域への包含を検査する。演奏・生成の音域指定は原文で保持し、具体的なNote分割で元の音高を変更しない。仕様、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。OSTFP 1.4の再読込後もDirectionと分割したNoteの音高が維持され、上下限の逆転を拒否した。配布物の再構築とStudio実製品での往復は未実施。

次工程では、improvisationのピッチ語彙をDirection内に直接持つexplicitScaleと、キー・曲・Harmonyを参照する方式に分けて検証する。編集対象Trackでのimprovisationと拡張Directionは今回未対応。

## 2026-11-28 — Note SplitterでVisit PartのplayingRole置換を保持

Core 5.4.0の単一Clip直接Noteの分割で、編集対象TrackのplayingRole Directionと、有限Visit PartのreplacesDirectionIdsを扱う。置換先は同じTrackに属し、Visitのソース区間と交差するplayingRoleに限る。競合する役割は明示的な置換を要求する。元のDirection・Visit Partは書き換えない。仕様、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。OSTFP 1.4を分割・再読込してDirectionとVisit指定を保持できること、競合する役割の置換漏れと未知のIDの指定を拒否することを確認した。配布物の再構築、Studio実製品での往復は今回未実施。

次工程として、編集Trackに置ける標準Directionのうち、まだ許容していないimprovisationとpitchRangeの定義を確認した。音符の分割とピッチ語彙・音域制約の関係を確認し、他種のDirectionを保持できる範囲を定める。

## 2026-11-28 — Note Splitterで有限Performance Planを保持

Core 5.4.0の直接Note分割で有限Performance Planを保持できるようにした。両SDKでPlanとVisitのID、序数、ソース区間とSection参照、PartのTrackと演奏方式を検査する。Directionの置換を持つPartは別工程。有限Visitの診断には既存の順序とソース範囲検査を再利用した。規格草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。OSTFP 1.4を分割保存し再読込した後もPlanが一致し、3つのVisitで音声の無音・保存済み選択・Visit固有選択の結果が維持された。序数が重複するPlanを拒否した。配布物の再構築とStudio実製品での往復は今回未実施。

次工程では、Core 5.4.0のVisit Partが置き換えるDirection参照を調査し、分割前後で役割指定の意味を維持するための所有Trackと範囲の検査を定める。
