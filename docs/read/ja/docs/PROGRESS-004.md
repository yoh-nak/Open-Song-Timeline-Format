<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-004.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-004.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-004.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-004.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)


[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[記録一覧](PROGRESS.md) · 301–400

## 2026-11-28 — 試作OSTFPの素材の完全性と参照先を照合

固定5.4.0の `docs/PACKAGE_AND_MIGRATION.md` の素材束縛規則を参照した。同じZIPを両SDKに渡し、正しい宣言の受理と、パスの大文字・小文字の差、宣言長の差、同じ長さでSHA-256が異なる実バイト、未宣言の資源への束縛の拒否を確認した。4つの拒否はいずれも `SDK.INVALID_MANIFEST`。Node 24.19.0、Python 3.13.9、Ajv 8.17.1で試作スキーマ検査を実行した。SDK本体の変更と配布物の再構築はない。

次は有効なCore資源束縛の解決と、文書側の媒体型・ハッシュ・長さの不一致を照合する。

## 2026-11-28 — ZIP階層の通常ファイルとディレクトリを照合

明示・暗黙の親ディレクトリと、大小文字を折り畳むと親に一致する通常ファイルを持つケースを整備した。Node 24.19.0とPython 3.13.9の両SDKで前者2件の読取と後者の `SDK.INVALID_PACKAGE_HEADER` を確認した。試作仕様に例を追記した。SDK本体の変更と配布物の再構築はない。

次は試作ManifestのZIPエントリー検査から素材束縛検査に移り、宣言パスと素材の実バイトの不一致を共通入力で診断する。

## 2026-11-28 — UnicodeのZIP名と衝突を両SDKで検証

固定Manifest 1.4の `#/$defs/path` とSDKのUnicode 15処理に沿って、NFCの実名、分解形の実名、Unicodeケースフォールドで衝突する2名の共通ZIPを作る検査を追加した。Node 24.19.0とPython 3.13.9の両SDKがNFC名を受理し、分解形と衝突を `SDK.INVALID_PACKAGE_HEADER` で拒否した。既存のAjv 8.17.1検査も成功した。SDK本体に変更はない。

次は階層名のファイルとディレクトリの衝突、および明示ディレクトリと暗黙ディレクトリの扱いを照合する。

## 2026-11-28 — Manifestの実メンバー参照を照合

固定5.4.0のManifest `#/$defs/path` と両SDKの名前処理を参照し、実名との完全一致を試作仕様に記載した。実名 `score.json` に対して宣言だけを `Score.json` にした共通ZIPを追加した。Ajv 8.17.1で宣言の形状を受理し、Node 24.19.0とPython 3.13.9の両SDKは `SDK.INVALID_MANIFEST` で拒否した。SDK本体は変更していない。

次はUnicode 15の正規化とケースフォールド衝突を、同じZIPを使って検証する。

## 2026-11-28 — 任意補足文書の保持と移行診断

固定5.4.0の `docs/PACKAGE_AND_MIGRATION.md` とManifest 1.4を参照し、試作Manifestの補足文書の受理条件を仕様とSDK対応表に記録した。両SDKで、既知の補足宣言に不正なJSON本文が付いた場合も移行計画が元ZIPを保持し、対象パスに診断を返すよう修正した。

Ajv 8.17.1、Node 24.19.0、Python 3.13.9で同じ入力4件を照合した。既知の任意補足文書は移行と5.4投影で完全バイトを保持し、必須・未知・不正本文の補足文書は移行計画が拒否した。TypeScript 5.9.3の正式ビルド、TypeScript 45件、Python 36件が成功した。配布物の再構築は未実施。

次はManifestのパス制約について、試作スキーマの構造検査と、両SDKの実メンバー名および衝突判定を照合する。

## 2026-11-28 — Manifest履歴参照を両SDKで照合

同じOSTFPをTypeScriptとPythonに渡す開発時の検査を追加した。Ajv 8.17.1では履歴フィールドを伴わない `migration` を拒否し、空の履歴配列を伴う参照の構造を受理した。その参照先IDが存在しないZIPを、Node 24.19.0とPython 3.13.9の両SDKが `SDK.INVALID_MANIFEST` で拒否した。既存のAjv検査も通過した。

次は任意補足文書について、既知ファミリーの受理、必須指定の拒否、未知ファミリーの移行時の保持と診断を比較する。

## 2026-11-28 — CoreとManifestのスキーマ継承を照合

固定5.4.0のCoreスキーマとOSTFP Manifest 1.4スキーマを対象に、D6-101とD6-103の試作差分を移行台帳へ記録した。生成スキーマの検査に固定元のバイト照合と差分位置の双方向照合を追加し、試作仕様に変更範囲と意味検査の対象を記載した。

Node 24.19.0で18スキーマを生成し、Ajv 8.17.1で継承照合2件と既存の移行・著作例および拒否例を確認した。別の検査ディレクトリでCoreの `song` を変更し、台帳にない差分として拒否されることも確認した。適合性台帳19分類の参照先を確認した。SDKソースの変更はなく、言語別テストと配布物の再構築はこの工程では未実施。

次はManifestの任意補足文書の扱いと履歴宣言の相互参照を、スキーマと両SDKで同じ入力を使って比較する。

## 2026-11-28 — 配布検査の再実行と正式リリース条件の整理

`tools/check_sdk_distribution.mjs` を追加した。固定済みTypeScriptとsetuptoolsを確認し、Git管理外の新規ディレクトリでnpmアーカイブとPython wheelをビルド、オフラインでローカルインストールし、共通の配布CLI検査を実行する。成功時の `verification.json` に実行環境の版、両配布物のSHA-256と長さを記録する。

Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、setuptools 77.0.3でスクリプトを実行し、正式ビルド、両配布物の再インストール、両CLIの監査・Validator・Converterの検査が成功した。開発計画に、6.0の規範本文・識別子、移行と適合性、各SDKの対応範囲、対象環境と利用先で残る作業を記録した。

続いて固定5.4.0から18スキーマを生成し、Ajv 8.17.1 Draft 2020-12の既存検査を全件実行した。移行した例03・04・05、試作のセッション・証拠・生成の出力と拒否例、再発行した固定0.7イベントの期待結果を確認した。次はD6-101とD6-103の試作Core・Manifestに関する変更を固定5.4.0と照合し、正式化に必要な追加検証を特定する。

## 2026-11-28 — インストール済みCLIでのPCM監査検証

`tools/check_installed_sdk_clis.mjs` を拡張し、インストール済みnpm SDKから固定5.4.0例09の派生OSTFPと合成PCMを組み立てるようにした。チャンネル不一致から作ったローカル監査レコードについて、正常な再照合と共通診断表の6ケースを配布CLIで検査する。Python実行パスを渡した場合はインストール済みwheelのエントリーポイントで同じ入力を検査する。

TypeScript 5.9.3で型検査を行い、SDKの資源ID、文書範囲、配列アクセスなどの型エラーを修正した。Python 3.13.9の実行で見つかった監査テストの変数上書き、移行テストの未インポート、旧規格への投影で不足していた引数、移行時のJSON空白の差を修正した。既存の共通ベクトルの期待値は維持した。

正式TypeScriptビルドとビルド出力のテスト45件、TypeScriptのソーステスト45件、Pythonのソーステスト36件が成功した。npmのローカル配布物とPython wheelを隔離環境へインストールし、両CLIで監査の正常例と診断6ケースを含む配布物検査が成功した。適合性台帳19分類の参照先を確認した。使用したビルド依存はTypeScript 5.9.3とsetuptools 77.0.3。次は再現可能な隔離環境の構築手順を整理し、残るリリース条件を確認する。

## 2026-11-28 — PCM監査CLIの共通診断表

両SDKの混合PCMテストから読む診断表を追加した。外部素材の欠落・改変、入力ファイルの欠落、素材IDの重複、16 MiBを1バイト超える単一素材、64 MiBを超える外部素材合計について、終了コード、段階、診断コードをそろえて確認する。上限試験はテスト中に一時ファイルを生成し、レポジトリには数値と診断の期待値を保存する。

TypeScriptのソースCLIで6ケースの期待結果を確認し、適合性台帳19分類の参照先を確認した。Python実行と正式TypeScriptビルドは未実施。次はインストール済みCLIで両言語の同じケースを実行できる検証経路を整備する。

## 2026-11-28 — 旧PCM監査レコードのCLI範囲指定

両SDKの `--pcm-audit` に `--scope` を追加した。検査範囲を持たない版1レコードでも、直接素材だけ、または依存・Process・観測環境を含む組み合わせを選択できる。保存された範囲を持つ監査では矛盾する明示指定を拒否する。指定省略時の挙動と外部ローカル素材の上限は維持した。

混合PCMのTypeScript対象テストで、旧監査と明示範囲を指定したCLI照合、範囲の省略と矛盾、重複トークンの拒否を確認した。適合性台帳19分類の参照先も確認した。Python実行と正式TypeScriptビルドは未実施。次はCLIの証拠入力上限と失敗時の診断を、両言語で共通の実行検証表にまとめる。

## 2026-11-28 — PCM監査のCLI照合

両SDKのValidator CLIに `--pcm-audit` を追加した。監査とプロファイルのJSON、Claim ID、証拠インデックス、OSTFP、報告書メンバー名を入力とし、外部素材は明示された資源IDとローカルファイルの組だけを読む。個別16 MiB・合計64 MiBの上限を適用し、既存のパッケージ監査APIを呼び出す。保存された検査範囲を使用する。

TypeScriptの対象テストで、CLIとSDKの結果の一致、素材欠落時の終了コード1、重複した外部IDの終了コード2を検証した。Python実行と正式TypeScriptビルドは未実施。次は検査範囲を持たない版1の監査レコード向けに、CLIでの明示的な範囲指定を整備する。

## 2026-11-28 — パッケージPCM監査の一括照合

固定5.4.0の資源束縛と完全バイトの照合規則に沿い、両SDKにパッケージ監査の一括検査APIを追加した。報告書と任意のOSTFP識別子、Manifestによる供給区分、選択された観測の素材ID集合、内外の素材の完全バイトを照合する。再計算APIと同じ素材解決処理を使い、URIの取得やPCM比較は行わない。

混合PCMのTypeScript対象テストで、一括照合、外部素材の欠落と改変、総バイト上限、供給区分が正しくても必要な依存素材が監査一覧から欠けている場合の拒否を確認した。適合性台帳19分類の参照先も確認した。Python実行と正式TypeScriptビルドは未実施。次は検査の範囲と結果をCLIから利用できる形式を策定する。

## 2026-11-28 — PCM監査レコードのOSTFP全体の識別子

固定5.4.0の完全バイト照合の原則に沿い、両SDKでパッケージから生成されたPCM監査レコードに、OSTFP全体のSHA-256と長さを任意で保存するようにした。既定では保存し、明示的に省略できる。監査の供給区分検査は識別子がある場合に完全バイトを照合する。識別子がない既存の版1は、報告書とManifest束縛を従来の範囲で照合する。

TypeScriptの対象テストで元のパッケージの受理、Manifestの改行だけを変えた再梱包の拒否、識別子を省略した監査で同じ再梱包の束縛が照合できることを確認した。適合性台帳19分類の参照先も確認した。Python実行と正式TypeScriptビルドは未実施。次は、供給区分と網羅性を一回の操作で検査できる範囲を策定する。

## 2026-11-28 — 監査記録の供給区分とManifestの照合

固定5.4.0のReproducibility資源束縛を使い、両SDKにPCM監査レコードの外部供給IDをパッケージと照合するAPIを追加した。報告書の完全バイトと観測の記述、素材の識別子を照合し、監査一覧に含まれる各素材についてManifest束縛の有無と外部供給IDの整合を確認する。この検査は外部バイトの再取得や、ZIP全体の同一性証明を含まない。

TypeScriptの対象テストで、正しい供給区分の受理と、外部IDの追加・欠落または異なる報告書による拒否を確認した。適合性台帳19分類の参照先を確認した。Python実行と正式TypeScriptビルドは未実施。次は監査レコードで元のパッケージ全体を任意にピン留めする方法を策定する。

## 2026-11-28 — Processと観測環境を含む監査範囲の共通検証

固定5.4.0 Reproducibility第3〜5・8節に沿い、両SDKの混合PCMテストに、Processのパラメーター、その推移依存、別の観測環境の構成という三つの素材を追加した。監査レコードをJSONとして読み戻し、追加の範囲指定なしで全素材を再照合する。三つの素材のどれかが一覧から欠ける場合は拒否する。

TypeScriptのソーステスト45件が成功し、適合性台帳19分類の参照先を確認した。Python実行と正式TypeScriptビルドは未実施。次は、監査記録の外部供給IDを元のOSTFPのManifest束縛に照合できる範囲を策定する。

## 2026-11-28 — PCM監査レコードに検査範囲を保存

固定5.4.0 Reproducibilityの観測と区別して管理するローカル監査形式の版1に、任意の `evidenceScope` を追加した。両SDKの出力は、依存・Process・観測環境の素材を含めたかを三つの真偽値で記録する。網羅性検査は記録された条件を用い、呼び出し側の明示指定が矛盾すれば拒否する。従来の版1レコードでは呼び出し側が範囲を指定できる。

TypeScriptの対象テストで、保存範囲の復元、旧版1レコードの受理、矛盾と不正型の拒否を確認した。適合性台帳19分類の参照先を確認した。Python実行と正式TypeScriptビルドは未実施。次はProcessと観測環境の素材を実際に加えた保存・再照合の共通ケースを整備する。

## 2026-11-28 — 選択した観測に対する監査素材の網羅性

固定5.4.0 Reproducibility第3・5・8節の素材参照を追う既存処理を再利用し、両SDKに監査記録の選択範囲検査を追加した。Implementation Profileがピン留めしたPCM観測の必要素材を解決し、監査レコードの一覧とID集合を照合する。依存、Process、環境を含めるかは呼び出し側が選択する。既存の一覧内素材だけを再照合するAPIも利用できる。

混合PCMのTypeScript対象テストで、正しい一覧の受理、選択素材の欠落、完全バイトが一致する範囲外素材の拒否を確認した。適合性台帳19分類の参照先も確認した。Python実行と正式TypeScriptビルドは未実施。次は監査レコードに検査範囲の宣言を保持する後方互換な方法を策定する。

## 2026-11-28 — ローカル監査レコードの証拠再照合

固定5.4.0 Reproducibility第3・8節に沿い、両SDKで版1のPCM監査レコードに記載された報告書と素材の完全バイトを再照合するAPIを追加した。報告書の観測ID・Claim ID・報告状態・根拠を確認し、各記載素材を監査レコードと報告書の資源宣言の両方に照合する。比較の再実行や、監査記録に列挙された素材の網羅性は検査範囲に含めない。

共通の混合PCMテストにJSON保存後の再照合、報告状態の改変と外部素材欠落の拒否を追加した。Python実行と正式TypeScriptビルドは未実施。次は監査レコードの素材一覧が選択範囲を満たすことの検査を策定する。

## 2026-11-28 — PCM比較不能のローカル監査記録

固定5.4.0 Reproducibility第3・8節の証拠同一性と観測の区別に沿い、両SDKで `PcmComparisonUnavailableError` をJSON化できるローカル監査レコードへ変換するAPIを追加した。版1は、報告書と照合済み素材のSHA-256・長さ、ClaimとObservationのID、元の報告状態と根拠、不一致の値、外部供給IDを持つ。元のバイト列と計算値は埋め込まない。

混合PCMの対象テストに、監査レコードのJSON往復、素材の同一性と元の報告状態の保持を追加した。Python実行と正式TypeScriptビルドは未実施。次は監査記録と元の報告書・素材を再照合する範囲を定義する。

## 2026-11-28 — 比較条件が不一致の場合の照合済みPCM証拠

固定5.4.0 Reproducibility第3・6.3・6.4節に従い、両SDKでPCM比較条件の不一致を `PcmComparisonUnavailableError` へ拡張した。完全バイト、デコード宣言、選択窓の照合が済んだときに、証拠と不一致項目・両値を保持する。パッケージ内外の素材を併用した場合は、外部供給した素材IDも保持する。既存のSDK診断コードは継承し、比較値を生成しない。

TypeScriptの対象テストで、レート・チャンネル・フレーム数の不一致、外部入力の元バイトと報告状態の保持、範囲外診断との区別を確認した。Python実行と正式TypeScriptビルドは未実施。次は比較不能の理由と検証結果を発行せずに永続化できる監査用の説明形式を検討する。

## 2026-11-28 — 混合PCMのレート・チャンネル診断

固定5.4.0 Reproducibility第6.3・6.4節の比較条件に沿い、両SDKでPCMのサンプルレート、チャンネル数、選択フレーム数の不一致を個別に診断する。共通ベクトルに、48 kHzステレオのパッケージ素材と、44.1 kHzステレオまたは48 kHzモノラルの外部WAVEを比較する条件を追加した。外部素材のハッシュとデコード宣言は各WAVEに合わせて照合した上で、比較条件の不一致を検査する。

TypeScriptの対象テストで、両ケースの `SDK.UNSUPPORTED_FORMAT` と実測条件を含む診断を確認した。適合性台帳19分類の参照先も確認した。Python実行と正式TypeScriptビルドは未実施。次は比較不能時でも検証済み素材の事実を保持する結果形式を検討する。

## 2026-11-28 — 混合PCMの無効な比較窓と診断位置

固定5.4.0 Reproducibility第6.3・6.4節に沿い、共通PCMベクトルに、パッケージ内素材と外部素材の明示窓が異なる長さの場合と、外部参照の窓が末尾を超える場合を追加した。両SDKで範囲外診断に、該当する報告書のClaimと比較窓のJSON Pointerを付けた。

TypeScriptの対象テストで、長さ不一致の `SDK.UNSUPPORTED_FORMAT` と、範囲外の `SDK.UNRESOLVED_RESOURCE` および `/claims/0/reference/selector/window` を確認した。適合性台帳19分類の参照先も確認した。Python実行と正式TypeScriptビルドは未実施。次は混合PCMでのサンプルレート・チャンネル不一致と、それぞれの診断範囲を検証する。

## 2026-11-28 — パッケージ内外のPCMと異なる開始位置のRMS比較

固定5.4.0 Reproducibility第6.4・8節に沿い、共通PCMベクトルに対象のフレーム1と外部参照のフレーム0を比較する条件を追加した。両SDKのテストで、RMSの期待値0.375、比較フレーム数1、報告された測定値との一致を検査する。比較窓が1フレームでも、完全WAVEの合計104バイトを照合する。

TypeScriptの対象テストが成功し、103バイトでの拒否も確認した。Python実行と正式TypeScriptビルドは未実施。次は明示窓の長さ不一致と範囲外を、パッケージ内外の素材を併用する経路で検証する。

## 2026-11-28 — パッケージ内外のPCM素材を併用する共通検証

固定5.4.0 Reproducibility第3・6.3・8節に沿い、既存の共通PCMベクトルに、パッケージ内の対象と外部供給の比較参照を併用する条件を追加した。両SDKのテストは同じステレオPCM列からWAVEを組み立て、外部素材のManifest束縛を持たない派生OSTFPで最大絶対誤差を再計算する。2フレーム、合計104バイトの境界、外部素材の欠落と同サイズの改変も検査する。

TypeScriptのソーステスト45件が成功した。Python実行と正式TypeScriptビルドは未実施。次は同じ素材構成でRMSと異なる開始位置の明示窓を検証し、SDKの実行検証範囲を記録する。

## 2026-11-28 — 明示的に供給したパッケージ外証拠の照合

固定5.4.0 Reproducibility第3・8節の資源同一性とURIの扱いに沿い、両SDKのパッケージ再計算APIに外部素材マップを追加した。選択範囲にある未束縛IDだけを受け付け、Manifestの束縛済み素材と共通のバイト上限で完全バイトを照合する。再計算結果は外部供給で使用したIDを返す。URIの取得やManifestの変更は行わない。

TypeScriptの対象テストで外部依存の補完、共有上限の境界、同じ長さの改変、束縛済みIDの上書きと対象外IDの拒否を確認した。適合性台帳19分類の参照先も確認した。Python実行と正式TypeScriptビルドは未実施。次はパッケージと外部素材を併用したPCM再計算の共通検証データを整える。

## 2026-11-28 — パッケージ内証拠による観測値の再計算

固定5.4.0 Reproducibility第3・6・8節に沿い、両SDKでManifestに束縛された素材から観測値を再計算するAPIを追加した。既存の比較処理に再利用し、未束縛素材はエラーとする。素材の複製前に個別・合計バイト上限を適用し、PCMではフレーム上限を必須とした。依存追跡は既定で有効とし、URIから素材を取得しない。

TypeScriptの対象テストで、パッケージ内のバイト比較とPCM最大誤差の再計算、未束縛依存、バイト上限、PCMのフレーム上限指定を確認した。Pythonの実行と正式TypeScriptビルドは未実施。次はパッケージ外素材を呼び出し側が明示的に供給する場合の照合契約を検討する。

## 2026-11-28 — 選択した観測のパッケージ内素材可用性

固定5.4.0の `docs/REPRODUCIBILITY.md` 第3・5・8節に沿い、両SDKでImplementation Profileがピン留めした観測を選び、必要な素材のManifest束縛の有無を確認するAPIを追加した。既存の完全バイト照合と素材の選択処理を共有する。初期設定で依存をたどり、Processと観測環境の素材はオプションで含める。URIは取得しない。

TypeScriptのソーステスト45件が成功した。束縛済み素材2件と未束縛の依存素材1件を返し、無関係の宣言を除外すること、および直接素材だけを選ぶ場合を確認した。Pythonの実行検証と正式TypeScriptビルドは未実施。次は、この結果からパッケージ内の供給済み素材を使って再計算へ進めるAPIを策定する。

## 2026-11-28 — Manifestで束縛されていない証拠素材

固定5.4.0の `docs/REPRODUCIBILITY.md` 第3・10節と `docs/PACKAGE_AND_MIGRATION.md` の資源束縛を確認した。両SDKのOSTFP Validatorは、パッケージ検査の成功時にManifest束縛のないReproducibility資源を最大32件返す。CLIにも同じ可用性情報を出力し、終了コードは成功のままとする。URIは保持し、取得や同一性の推定は行わない。

TypeScriptの対象テストとCLIで、追加した33件のうち32件と省略フラグを返し、通常の診断は空で終了コード0となることを確認した。適合性台帳19分類の参照先も確認した。Pythonの実行検証と正式TypeScriptビルドは未実施。次は選択した観測に必要な素材とその依存に限定した可用性照合を策定する。

## 2026-11-28 — 大規模依存グラフとOSTFPの所見上限

固定5.4.0の `docs/SPECIFICATION.md` と `docs/PACKAGE_AND_MIGRATION.md` を確認した。Manifest 1.4では同じ役割のアクティブ文書は最大1件なので、上限の検証には単一のReproducibility報告書を使用した。両SDKのOSTFP Validatorでは資源の依存検査を専用段階に回し、循環でメンバー検査が先に終了していた問題を修正した。通常の読み込みは従来どおり循環を拒否する。

TypeScriptのソーステスト45件が成功した。12,000件の依存鎖の末尾にある自己循環、OSTFP内の独立した33循環に対する32件と上限診断、および通常読み込みの拒否を確認した。Python実行と正式TypeScriptビルドは未実施。次は報告書内の検査に続き、Manifestの資源束縛が利用できない証拠を診断する範囲を確認する。

## 2026-11-28 — 独立した循環の集約

固定5.4.0 Reproducibility第5節の非循環性検査を拡張し、両SDKで循環する強連結成分ごとに所見を返すようにした。同一成分内の経路の違いは重複報告せず、成分のIDは最大16件とする。再帰を使わず、収集件数の上限は参照診断と共有する。

共通ベクトル `sdk/fixtures/reproducibility-cycles.json` を使い、TypeScriptの対象テスト2件で、資源・Process双方の2成分、循環に依存するだけの行の除外、上限1件と2件の境界を確認した。Pythonの実行検証と正式TypeScriptビルドは未実施。次は大きな依存グラフと複数報告書を持つパッケージで診断上限を確認する。

## 2026-11-28 — 依存配列の位置と循環の診断

固定5.4.0 Reproducibility第5節に沿い、両SDKで依存配列の未解決・重複要素に添字付きJSON Pointerを返すようにした。同じ配列の解決済みの辺は循環検査に使う。循環の診断には実際の循環経路から最大16件のIDを含め、循環を参照するだけの行は経路から除く。

TypeScriptの対象テストで未解決要素、重複要素、同じ依存配列から到達する循環を同時に確認した。適合性台帳19分類の参照先も確認した。Pythonの実行検証と正式TypeScriptビルドは未実施。次は複数循環を独立して報告する範囲と検証用ベクトルを整備する。

## 2026-11-28 — 資源依存とProcess単位の診断

固定5.4.0 Reproducibility第5節に沿い、両SDKで資源依存とProcess依存を行単位で検査するようにした。Processの関連参照の検査を依存辺から独立させ、片方の不備で別の行の診断が消えないようにした。循環は参照先の解決できた依存リストで検査する。問題のあるProcess行は解決済み一覧から除く。

TypeScriptの対象テストで、資源、ソフトウェア、Process、Claimの未解決参照4件が同時に位置付きで返ることを確認した。適合性台帳19分類の参照先も確認した。Python実行と正式TypeScriptビルドは未実施。次は依存リスト内の添字と循環に関与するIDを診断に追加する。

## 2026-11-28 — Reproducibilityの複数所見と上限

固定5.4.0の報告書内の独立した参照検査を両SDKで集約できるようにした。スタンドアロンAPIの上限は呼び出し側が指定する。OSTFP Validatorは最大32件を返し、追加所見を検出した場合は上限の診断を付ける。従来の最初のエラーも保持する。前回のPython実装にあったClaim・Observationの位置変数の誤りを修正した。

TypeScriptの対象テストとCLIで、同一Observationにある未解決のClaim・環境参照の両方を確認した。上限1・2の境界と適合性台帳19分類の参照先も確認した。Python実行と正式TypeScriptビルドは未実施。次は単一グループにまとめているProcessと資源のグラフ診断を、独立した箇所ごとに返す。

## 2026-11-28 — Reproducibility参照エラーの位置とCLI照合

固定5.4.0の報告書構造に沿い、両SDKでClaim、Observation、Processおよび環境素材の参照診断に報告書メンバーを起点としたJSON Pointerを追加した。循環のように単一フィールドに帰属しない診断はメンバー全体を指す。続いてTypeScriptのCLIを実際に起動し、固定例09の派生パッケージについてSDKと同じ `/observations/0/claimId` を返すことを確認した。Python実行と正式TypeScriptビルドは未実施。次は複数の独立した参照エラーを上限付きで集約する。

## 2026-11-28 — OSTFP ValidatorへのReproducibility参照検査の統合

固定5.4.0の `docs/REPRODUCIBILITY.md` 第3〜5・7〜8節に対応する報告書の参照検査を、両SDKのOSTFP Validatorに統合した。ZIP、Manifest、メンバー、資源構造の検査後に `reproducibility-graph` を実行する。失敗した報告書のメンバー名、ルートポインター、診断コードと詳細を返し、アーカイブと読み込み済みのプロジェクトを保持する。

TypeScriptで固定例09と、ObservationのClaim参照だけを変えManifestを再計算した派生パッケージを確認した。Python実行と正式TypeScriptビルドは未実施。次は報告書内の参照エラーに行を特定するJSON Pointerを付け、CLIとSDKで同じ位置を返す。

## 2026-11-28 — Reproducibility報告書全体の局所参照検査

固定5.4.0の `docs/REPRODUCIBILITY.md` 第3〜5・7〜8節と対応スキーマに沿って、観測の選択を必要としない検査APIを両SDKに追加した。資源とProcessの循環、環境の素材、Processの局所参照を検査する。次工程としてClaimの素材・手法・ProcessとObservationのClaim・環境・Process・証拠への参照も検査対象に含めた。元の報告バイトを保持する。

TypeScriptの対象テストで固定例09の受理、原本バイト、未選択のProcess循環と未解決Claimの拒否を確認した。Pythonの実行検証と正式TypeScriptビルドは未実施。次はOSTFP Validatorからこの検査を呼び出し、所見を対象メンバーに関連付ける。

## 2026-11-28 — 公式developへの保存と再計算時の証拠範囲

公式GitHubにローカルを接続し、開発途中の規格、SDK、文書、テストをコミット `dbc0e26` として `develop` にプッシュした。今後の運用はAGENTS.mdに記録した。固定5.4.0の原本ZIPはピン済みSHA-256と一致し、展開した参照ディレクトリは除外した。

等価比較とPCM誤差の再計算に、間接依存・Process素材・観測環境素材の照合を選べる引数を両SDKで追加した。選択した素材のバイト照合を比較前に行い、既存の上限を共有する。TypeScriptの対象テストで環境素材付きの再計算と素材欠落の診断を確認した。Python実行と正式TypeScriptビルドは未実施。次は固定5.4.0 Reproducibilityの宣言グラフを、観測選択なしでValidatorから検査する範囲を策定する。

## 2026-11-28 — Observationが指定する環境素材の完全バイト照合

固定5.4.0の `docs/REPRODUCIBILITY.md` 第3・4・8節と対応スキーマのEnvironment、Software、RandomStreamを確認した。両SDKでObservationの環境が宣言する構成、ソフトウェア成果物、乱数シード、初期状態を個別のオプションで完全バイト照合できるようにした。Processがない場合も利用できる。各素材IDは共通の上限内で一度だけ数え、依存追跡を併用すると環境素材も起点に加える。環境を指定しない人間評価では空のID一覧を返す。

TypeScriptのソーステスト44件が成功。共有素材、依存追跡、素材バイトと宣言の欠落、合計上限を確認した。Pythonの実行検証と正式TypeScriptビルドは未実施。次は直接、Process、観測環境の各検査範囲を一度に指定する場合の利用例と、報告再計算APIへの適用範囲を整理する。

## 2026-11-28 — Process由来の素材の完全バイト照合

固定5.4.0の `docs/REPRODUCIBILITY.md` 第3〜5・8節と対応スキーマを参照し、両SDKの証拠照合にProcess由来の素材を追加するオプションを実装した。素材IDごとに重複を除き、既存の個別・合計バイト上限で長さとSHA-256を確認する。依存追跡オプションを併用すると、追加された素材も起点になる。続いて併用時の起点と依存の結果をテストした。

Node 24.19.0のTypeScriptソーステスト44件が成功。乱数シードのバイト欠落・改変、合計上限、依存追跡の併用を対象テストで確認した。Python実行と正式TypeScriptビルドは未実施。次はProcessを持たないObservationの環境から直接参照される素材の独立した照合範囲を検討する。

## 2026-11-28 — Processと実行環境の局所参照

固定5.4.0の `docs/REPRODUCIBILITY.md` 第4・5・8節と `schema/ostf-reproducibility-1.0.schema.json` に従い、両SDKでClaimとObservationが参照する到達可能なProcessを検査する。Processの依存グラフに循環がないことを確認し、ソフトウェアと乱数ストリームを指定環境内で解決する。続いて、構成、実行ファイル、乱数シードと初期状態の素材IDを資源台帳で解決する処理を追加した。参照の検査結果は `provenance` として返す。

TypeScriptソーステスト44件で、到達順序、循環、ソフトウェアとシードの未解決参照を確認した。Pythonの実行検証と正式TypeScriptビルドは未実施。次工程はProcess由来の資源を呼び出し側が明示的に完全バイト照合へ含めるAPIと上限の設計・検証。

## 2026-11-28 — 観測証拠の間接依存素材

固定5.4.0の `docs/REPRODUCIBILITY.md` 第3・5・8節と `schema/ostf-reproducibility-1.0.schema.json` の `Resource.dependencies` に沿い、両SDKで直接素材から到達する依存素材の完全バイトを照合するオプションを追加した。共有依存はIDごとに一度だけ数え、既存の個別・合計バイト上限を適用する。循環判定はパッケージの資源グラフ検査を再利用した。続いて監査用に起点IDと各素材の依存先IDを返すようにした。既存の呼び出しは従来の直接照合を行う。

TypeScriptの対象テストとソーステスト44件が成功。共有依存、合計上限の境界、供給バイトと宣言の欠落、循環、監査結果を確認した。適合性台帳の19分類で参照先を確認した。Python実行と正式TypeScriptビルドは未実施。次は同規格第5節の `Process` と観測環境の局所参照を照合する。

## 2026-11-28 — 外部手法・評価プロトコルの証拠照合

固定5.4.0の `docs/REPRODUCIBILITY.md` 第3・7・8節と `schema/ostf-reproducibility-1.0.schema.json` に沿い、両SDKの証拠照合に `methodResourceId` と `protocolResourceId` を追加した。該当素材は既存のバイト上限内で完全バイトを照合し、元の報告と素材を保持する。人間の判断には `human-decision` を求め、元の質問を返す。次工程として、報告された手法の測定値・単位・しきい値から報告内の整合性を確認する処理を追加した。手法の実行と測定値の再現性確認は外部に残る。

TypeScriptのソーステストで、外部素材の欠落、同サイズの改変、判断根拠の不一致、報告値の欠落・一致・不一致・単位違いを確認した。Python実行と正式TypeScriptビルドは未実施。次は第5節の資源依存グラフを使い、直接素材から到達する依存の完全バイトを別の検査範囲として扱う。

## 2026-11-28 — PCM誤差の再計算と測定記録の照合

固定5.4.0の `reference/ostf-5.4.0/docs/REPRODUCIBILITY.md` 第6.3・6.4・8節と同版の `schema/ostf-reproducibility-1.0.schema.json` を参照した。両SDKで、明示されたデコーダを使う16-bit PCM WAVEから最大絶対誤差とRMS誤差を再計算するAPIを実装した。供給された素材の完全バイトとデコード宣言を確認し、全体・共通窓・個別フレーム窓を扱う。次工程として、Measurementの値・単位・フレーム数・チャンネル数の照合も実装した。比較単位は正規化振幅とし、再計算した状態と測定記録の照合結果を別々に返す。

Node 24.19.0でTypeScriptソーステスト44件が成功した。共通ベクトル `sdk/fixtures/pcm-observation-comparison.json` で最大誤差0.5、RMS約0.3535533905932738、範囲選択、上限、メタデータ不一致を確認し、測定範囲の一致・不一致・不正値も対象テストで確認した。Pythonランタイムと正式TypeScriptビルドは未実施。次は固定規格の `identified-method` と `human-protocol` の外部成果物と報告内容を照合し、実行や人間による評価に属する情報を保持する。

## 2026-11-28 — 等価比較の測定記録との照合

固定5.4.0の `REPRODUCIBILITY.md` 第8節と `ostf-reproducibility-1.0.schema.json` の `Measurement` を参照し、両SDKの独立再計算で、対応する測定記録の比較種別・単位・真偽値を確認するようにした。欠落、型・単位の不備、複数候補、一致、不一致を結果に含める。報告状態との矛盾を別に返し、元の報告は変更しない。

Node 24.19.0のソーステスト44件が成功。固定例09から作った検査専用の派生報告を用い、測定値は再計算と一致するが報告状態は矛盾するケース、数値0、単位違い、比較種別違い、重複測定を確認した。Pythonと正式TypeScriptビルドは未実施。次工程の調査で、既存のPCM処理は主に素材とフレーム情報の検査を扱うことを確認した。次は固定規格第6.3・6.4節のPCM誤差を再計算できる入力とデコード条件を定義する。

## 2026-11-28 — Reproducibilityのバイト・JSON値比較

固定5.4.0の `REPRODUCIBILITY.md` 第3・6.1・6.2節と `ostf-reproducibility-1.0.schema.json` に基づき、証拠素材を照合した後に両SDKで `bytes-equal` と `json-value-equal` を再計算するAPIを追加した。バイト範囲、JSON Pointer、局所IDを扱い、報告状態と再計算結果を分けて返す。比較参照を持たない `preserved-result` のバイト比較は、対象全体の識別子を確認する。

Node 24.19.0のソーステスト44件が成功。固定例09の別表記のJSONがバイトでは不一致、JSON値では一致することを確認した。範囲と局所ID選択、重複ID、精度を失う数値、不正Unicodeも検査した。Pythonと正式TypeScriptビルドは未実施。次は報告のMeasurementに含まれる比較種別、単位、値を再計算結果と照合する。

## 2026-11-28 — Observationの対象・証拠素材の直接照合

固定5.4.0の `REPRODUCIBILITY.md` 第3・8節と `ostf-reproducibility-1.0.schema.json` の `Subject`、`Observation`、`Resource` に沿い、両SDKで `met`／`unmet` と報告されたObservationの対象、比較参照、必須素材、添付証拠を、供給された完全バイトのSHA-256と長さに照合した。同じ素材IDは一度だけ数え、観測者と日時の記載および環境の参照も検査する。報告の結果は再計算せず、検査範囲を直接の素材結合に限定する。

Node 24.19.0のソーステスト44件が成功。固定例09から作った検査専用の派生データで、素材の重複排除、素材不足、同じ長さの改変、総バイト上限、`not-run` の拒否を確認した。Pythonと正式TypeScriptビルドは未実施。次は、固定規格のバイト比較とJSON値比較の基準を、完全な対象素材を使って再計算する。

## 2026-11-28 — Implementation Profileの証拠参照照合

固定5.4.0の `IMPLEMENTATION_PROFILES.md` 第9節と `REPRODUCIBILITY.md` 第8節を参照し、両SDKで供給された証拠文書のSHA-256・バイト長を照合し、Reproducibility 1.0のClaimまたはObservationをレコードIDで解決するAPIを追加した。Observationは同じ報告書のClaimへの参照を確認する。外部報告書は完全バイト照合の結果を返し、内容の解釈は行わない。

Node 24.19.0のソーステスト44件が成功し、同じ長さの改変を追加した対象テストも成功した。固定例07・09で `authored-fixture` と `not-run` の保持、参照先種別の不一致と実行済みに書き換えたfixtureの拒否を確認した。Pythonと正式TypeScriptビルドは未実施。次は、実行・独立評価・人間判断の報告が持つ証拠と対象の照合を具体化する。

## 2026-11-28 — Implementation Profileの単一Offer要求照合

固定5.4.0の `IMPLEMENTATION_PROFILES.md` 第7〜10節に沿い、要求のmodule・family・版・actionと数値条件を指定した一つのOfferに照合するAPIを両SDKへ追加した。各要求行に対応するClaimを探し、上限と対応値の集合を照合する。限定範囲を判断できない場合、要求した上限が未宣言の場合、具体的な生成Offerが未解決の場合を不明として報告する。依存の利用不可と宣言上の一致を別々に扱う。

Node 24.19.0のソーステスト43件が成功。固定例07の一致、版違い、未宣言の操作、上限違反、別Offerにしかない操作、利用不可の依存と生成Offer未解決を確認した。Pythonと正式TypeScriptビルドは未実施。次は、呼び出し側が提供した報告書の完全バイトを証拠参照と照合する処理に進む。

## 2026-11-28 — Implementation ProfileのOffer条件

固定5.4.0の `ostf-implementation-profile-1.0.schema.json` の `Limits` と `IMPLEMENTATION_PROFILES.md` 第7・8節に沿い、両SDKでOffer自身と参照Claimの上限・対応値を照合するようにした。数値上限の最小値と対応値の積集合を返し、空になった項目を明示する。依存は当該Offerと参照Claimの分だけをIDで重複排除し、宣言時の可用性を保持する。

Node 24.19.0のソーステスト43件が成功し、より厳しい上限、48 kHzのみの積集合、チャンネルの不一致、別Offerとの分離、依存の重複排除と不正な制約の拒否を確認した。Pythonと正式TypeScriptビルドは未実施。次は要求するfamily・操作・数値条件を指定したとき、単一Offerの条件を満たせるか照合する工程に進む。

## 2026-11-28 — Implementation Profile 1.0の宣言検査

固定5.4.0の `ostf-implementation-profile-1.0.schema.json` と `IMPLEMENTATION_PROFILES.md` 第2・6〜9節に基づき、両SDKに読み取りAPIを追加した。入力の完全バイト、宣言された操作・範囲、Claim・Offer・依存の関係を保持する。局所IDの重複、参照切れ、familyの版範囲、制限のないbounded、claim参照だけを根拠にしたreported observationを拒否する。外部証拠の取得や実測の確認はこの検査に含めない。

Node 24.19.0のソーステスト43件が成功した。固定例07のバイトと `authored-fixture` の保持、参照切れ、版範囲、範囲・根拠の不備を確認し、制限事項を結果に含めた後の対象テストも成功した。Pythonと正式TypeScriptビルドは未実施。次は同一Offer内のClaimと制約を照合し、両立しない条件を検出する。

## 2026-11-28 — 固定0.7チェックポイントの共通バイト検査

両SDKが同じ入力を使う `sdk/fixtures/baseline-session-checkpoint.json` を追加した。日本語を含むScore、準備スナップショット、受理イベントをUTF-8の元バイトで保持し、製品コードと独立した組み立てで準備直後・イベント受理後の長さとSHA-256を作成した。切り詰め、過大な長さ、版違い、空レコード、受理記録の重複、Scoreの改変を両バインディングの読み込みと更新テストに加えた。

Node 24.19.0のソーステスト42件が成功し、Score改変ケース追加後の対象テストも成功した。共通期待値との完全バイト照合と、各破損ケースの拒否・追加書き込みなしを確認した。Pythonと正式TypeScriptビルドは未実施で、言語間の実行結果一致は未確認。

次工程の基準資料を確認した。固定5.4.0の `IMPLEMENTATION_PROFILES.md` 第6〜9節は、family・版・操作・範囲・依存・証拠を個別に扱う。一方、`sdk/SCOPE.json` は独立した開発用記録で、公式Profile識別子を持たない。次は固定 `ostf-implementation-profile-1.0.schema.json` の宣言を安全に読み取る検査から開始する。

## 2026-11-28 — 固定0.7履歴の条件付き保存

固定5.4.0の状態改訂・再送規則と試作移行ドラフトに基づき、両SDKに既存の `EfficientCheckpointStorage` を使う履歴APIを追加した。Score、準備スナップショット、受理イベントを元バイトで一括保存し、読み出し時に再検証する。競合は保存済み履歴を保持して返し、同値再送は書き込まない。応答が失われた場合は既存の完全バイト照合で確定を確認する。

Node 24.19.0のソーステスト41件が成功。SQLiteに対する競合、受理済み再送、応答喪失からの照合、再開後のバイト保持を確認した。Pythonと正式TypeScriptビルドは未実施。次は両言語の保存形式を共通テストデータで照合し、不正なフレームと台帳の拒否を検証する。

## 2026-11-28 — 固定0.7の状態履歴検証

固定5.4.0の `ostf-distributed-session-0.7.schema.json` と継承「Event and authority」に基づき、両SDKに位置なし準備スナップショットから状態履歴を検証するAPIを追加した。既存の認証・Score pin・イベント・再送の検査を共有し、受理順に改訂、Visit、時計ドメイン、参加者のTrack割当を計算する。入力件数と総バイト数、Visit走査を制限し、受理された最初のイベントバイトを保持する。

Node 24.19.0のソーステスト41件が成功。開始・割当解除・Visit切替・停止後再送と、異なる時計ドメイン、停止後の新規状態イベントの拒否を確認した。Pythonと正式TypeScriptビルドは未実施。永続化に向け、既存のストレージ版比較と一括更新を使う保存案を移行ドラフトに記載した。

## 2026-11-28 — 固定0.7の受理済みイベント再送

固定5.4.0の継承「Event and authority」と受理済みイベント再送の規則に沿い、両SDKの受信検査にホスト台帳の原本を渡す引数を追加した。発行者、セッション、Scoreを照合し、受理済みの改訂と同一IDのJSON値を確認してから再送扱いにする。再送は現在の改訂を維持し、両入力の完全バイトを返す。同じIDで異なる値は `SDK.IDEMPOTENCY_CONFLICT`、台帳照合なしの古い改訂は `SDK.STALE_ARTIFACT` になる。

Node 24.19.0のソーステスト41件が成功し、空白と順序が変わった同値再送、認証失敗、内容の衝突、台帳を渡さない古いイベントを確認した。Pythonと正式TypeScriptビルドは未実施。次は固定0.7受信の遷移計算を追加し、権限・Visit・時計・割当の状態を複数イベントにまたがって検証する。

## 2026-11-28 — 固定0.7の状態イベント内容検査

固定5.4.0の `ostf-distributed-session-0.7.schema.json` の `sessionStateChangedPayload` と `position`、継承「Event and authority」を参照した。両SDKの受信検査で、割当先の参加者とTrack、有限Visit上の位置、時計不確かさ、有効テンポを照合し、開始・Visit変更・割当・停止の種別を返すようにした。前工程で入ったPythonの条件式の構文誤りも修正した。

Node 24.19.0でソーステスト41件が成功。不明Track、VisitのソースTick不整合、Scoreと異なるテンポ、存在しない暦日を拒否した。Pythonと正式TypeScriptビルドは未実施。次は、認証・Score pin確認後に受理済みイベントIDと完全なJSON値を照合する履歴を実装する。

## 2026-11-28 — 固定0.7の状態イベント受信照合

固定5.4.0の `ostf-distributed-session-0.7.schema.json` と継承「Event and authority」に基づき、両SDKに0.7の状態イベントの外枠を照合するAPIを追加した。信頼済みの権限スナップショット、認証済み発行者、参加者台帳、Score完全バイト、有限計画、ホストの現在改訂を照合し、元の3入力を保持する。再発行した状態イベントを受信側で照合する例を加えた。

Node 24.19.0のソーステスト41件が成功。権限不一致、古い改訂、Score末尾だけが変わった場合、偽の発行者を拒否した。Pythonと正式TypeScriptビルドは未実施。次は状態イベントのペイロード検査と、受理済みIDの再送を扱う受信側履歴の契約を整える。

## 2026-11-28 — Distributed 0.7再発行のスキーマ検査経路

`tools/check_native_draft_schemas.mjs` に、固定0.7スキーマのSHA-256を台帳と照合して読み込み、SDKから出力した準備スナップショットと開始・Visit変更・割当変更・停止を検査するケースを追加した。スキーマは固定版のみを別のAJVインスタンスで使う。両SDKのテストに、重複・未使用の証拠、非有限の時計不確かさ、位置付きイベントに不要なTickの拒否を加えた。

Node 24.19.0の対象ソーステストが成功し、スキーマ検査スクリプトの構文を確認した。AJV 2020モジュール、Python、TypeScriptコンパイラはこの環境で利用できず、AJVによる固定0.7出力検証・Python実行・正式ビルドは未実施。次は出力された固定0.7イベントの受信・再検査に必要な権限、Score pin、重複イベントの規則を整理する。

## 2026-11-28 — Distributed Sessionライフサイクルの0.7再発行

固定5.4.0の `ostf-distributed-session-0.7.schema.json` の `event`、`position`、`sessionStateChangedPayload` に合わせ、両SDKに試作ライフサイクルを新しい0.7セッションとして出力するAPIを追加した。認証済みの発行者、台帳、試作履歴と5.4投影Scoreを照合する。開始・Visit変更には利用側の時計不確かさ、割当・停止には利用側のPerformance Tickを要求する。停止Tickは観測文脈として出力し、再送は受理済みイベント1件に集約する。入力レコードのバイトと再発行結果を対にして返す。

Node 24.19.0のソーステスト41件が成功し、停止の専用アサーションを追加した対象テストも成功した。UTC変換、割当解除とVisit切替、停止、証拠不足による拒否を確認した。Python実行、AJVによる固定0.7出力検査、正式TypeScriptビルドは未実施。次は再発行したスナップショットと全イベント種別を固定0.7スキーマで検証する。

## 2026-11-28 — 再生中の割当解除とイベントスキーマ

固定5.4.0の `ostf-distributed-session-0.7.schema.json` の `sessionStateChangedPayload` を基に、試作イベント4種の形状を `native-session-event.draft-1.schema.json` に明記し、スキーマ生成と構造検査の対象に加えた。両SDKのテストで、再生中の割当解除と同一バイト再送の後にVisitが前方へ切り替わる履歴を作った。

Node 24.19.0で対象ソーステストが成功。再送が改訂を消費せず、割当前の時計アンカーが維持されることを確認した。生成ツールが18スキーマを出力し、参照先を照合した。AJVでの構造検査、Python実行、正式TypeScriptビルドは未実施。次は固定0.7のEvent受理規則と試作イベントの照合方法を比較し、明示的に変換できる記録の範囲を定める。

## 2026-11-28 — Distributed SessionのTrack割当変更

固定5.4.0の `ostf-distributed-session-0.7.schema.json` の `sessionStateChangedPayload` と継承「Event and authority」に基づき、両SDKと試作スナップショットのスキーマに任意の参加者台帳を追加した。権限担当者が発行した `assignmentChanged` は、準備中または再生中に固定台帳上の参加者のTrack一覧を置換する。Visitと時計を維持し、準備スナップショットの5.4投影で初期台帳を差し替える操作を拒否する。

Node 24.19.0のソーステスト41件が成功し、投影時の台帳一致を追加確認した対象テストも成功した。準備状態での割当更新、未知の参加者・Track、位置付き割当、発行者不一致の拒否を確認した。Pythonと正式TypeScriptビルドは未実施。次は再生中の割当解除と後続イベントのアンカー・改訂を、一続きの試作ライフサイクルで照合する。

## 2026-11-28 — Distributed Sessionの前方Visit切替

固定5.4.0の `ostf-distributed-session-0.7.schema.json` の `sessionStateChangedPayload` と、継承 `COMPLETE_MANUAL.md` の「Event and authority」に基づき、両SDKで隣接Visitに限っていた試作切替を前方の任意のVisitに拡張した。固定した有限計画の順序と到達先の開始アンカーを照合する。逆行、同じVisitへの切替、未宣言の対象を拒否する。SDKとドラフトの説明を更新した。

Node 24.19.0の対象テストで、ソースTickが戻る第1→第3 Visitのスキップ、累積Tickと改訂の更新、逆行と未宣言Visitの拒否を確認した。Python実行と正式TypeScriptビルドは未実施。次は固定版の `assignmentChanged` と試作の参加者台帳の差を調べ、権限と割当の契約を具体化する。

## 2026-11-28 — Distributed Sessionのイベント再送

固定5.4.0の `SPECIFICATION.md` 第2・10節、`schema/ostf-distributed-session-0.7.schema.json`、`COMPLETE_MANUAL.md` の継承「Event and authority」と照合した。両SDKの試作ライフサイクルで、受理済みイベントの完全バイトの再送を停止後も受理済みとして扱うよう修正した。再送は状態版や直前イベントを更新せず、同じIDでバイトが異なる場合は `SDK.IDEMPOTENCY_CONFLICT`、新しいIDで古い状態を使う場合は `SDK.STALE_ARTIFACT` を返す。受信件数・サイズ制限は再送にも適用する。

Node 24.19.0で対象テスト1件が成功。停止前後の再送、元イベントの順序とバイト、空白だけが変わった同一ID、新規の古いイベントを確認した。Pythonと正式TypeScriptビルドは未実施。次は試作の隣接Visit遷移と固定版の前方スキップを照合する。

## 2026-11-27 — Special Tracksの移行事前診断

固定5.4.0の `COMPLETE_MANUAL.md`「Special Tracks Profile 1.0.0」第2〜5節に基づく検査を、両SDKの移行事前判定に接続した。単体Coreは専用の診断を返し、OSTFPの `plan-migration` と `migrate-draft` は同じ入力識別子、Scoreパス、`/specialTracks`、衝突先を含む診断をJSONで報告する。入力ZIPを保持し、移行不可の場合は出力ZIPを作成しない。

Node 24.19.0でソーステスト41件が成功し、CLIの終了コード1、診断、入力保持、出力先の不在を確認した。Python実行と正式TypeScriptビルドは未実施。次は、Distributed Session 0.7の引き継ぎと試作ライフサイクルの境界を、台帳と固定規範に照らして確認する。

## 2026-11-27 — Special Tracksの試作移行と5.4逆投影

両SDKの単体Core・OSTFP試作移行と逆投影に、Special Tracksの参照とID衝突の検査を適用した。固定5.4.0の `COMPLETE_MANUAL.md`「Special Tracks Profile 1.0.0」第2〜5節と、試作移行ドラフトの保持条件が根拠。TypeScriptの派生例で、5.4→試作→5.4のScoreが完全バイトで一致し、履歴から元のOSTFPも完全バイトで復元されることを確認した。別題IDとの衝突は移行時と逆投影時の双方で拒否された。

Node 24.19.0のソーステスト41件が成功した。Pythonの同等のテストは記述済みで、実行と正式TypeScriptビルドは未実施。次はConverterの事前判定でこの拒否理由を表示し、ユーザーが出力前に解決箇所を特定できるようにする。

## 2026-11-27 — 任意Core機能のID宣言と局所ID

固定 `schema/ostf-5.4.0.schema.json` と `COMPLETE_MANUAL.md` 継承Core第11、73〜78節を照合し、Phrase Library、Presentation、Clip Choices、Generation Process、曲のScaleを両SDKのSpecial Tracks衝突検査に追加した。衝突メッセージには宣言箇所のJSON Pointerを含める。Phrase Template内のNote、opaqueな文書ID、参照先IDは衝突として扱わない。

Node 24.19.0で対象テスト1件が成功。Template、Role Definition、Candidateとの衝突、局所Note・文書ID・参照の同名許容を確認した。Pythonと正式TypeScriptビルドは未実施。次は5.4→6.0試作→5.4の経路でSpecial TracksとVoiceを保持できるか調査し、読み戻したCoreの参照を検証する。

## 2026-11-27 — 段階別ValidatorのSpecial Tracks検査

両SDKの段階別OSTFP Validatorと単体CoreのCLIに `special-tracks` を追加した。Take Groupの後に検査し、通過時はInterchangeへ進む。固定 `schema/ostf-5.4.0.schema.json` の宣言を棚卸しし、曲の別題やクレジット、調性変更、声の曲線や音素、来歴レコードなどをID衝突の対象に追加した。固定版の `COMPLETE_MANUAL.md`「Special Tracks Profile 1.0.0」第2節と継承Coreの「11. Global Core ID uniqueness」を根拠とした。

TypeScriptの対象テストで、正常なOSTFPの通過と、曲の別題との衝突による段階別診断および入力ZIPの完全バイト保持を確認した。Pythonと正式TypeScriptビルドは未実施。次はPhrase Library、Presentation、Clip Choicesなどにある宣言を、局所IDと参照から区別する規則を確定する。

## 2026-11-27 — Special Tracksの所有関係とOSTFP往復

固定5.4.0の `COMPLETE_MANUAL.md`「Special Tracks Profile 1.0.0」第2・4節と継承Coreの「11. Global Core ID uniqueness」に基づき、Voice、Alignment、VocalPerformanceの参照処理を両SDKで既存の試作Coreと共有した。Special TracksのIDはNote、Clip、Direction、Voice、VisitなどのCore宣言と照合する。拡張や別プロファイル内のID、参照オブジェクト自体はこの照合対象に加えていない。

Node 24.19.0でソーステスト41件が成功し、OSTFP往復ケースを追加後の対象テストも成功した。Note IDとの衝突、不明なVocalPerformanceのNote、OSTFP往復後のScore完全バイトを確認した。Pythonと正式TypeScriptビルドは未実施。次は段階別Validatorに接続し、固定スキーマからCoreのID宣言箇所を棚卸しして未対応の宣言を補う。

## 2026-11-27 — Special Tracks参照検査

19ファミリーの台帳から、固有のテストが未登録だったSpecial Tracksに着手した。固定5.4.0の `COMPLETE_MANUAL.md`「Special Tracks Profile 1.0.0」第3〜5節と `schema/ostf-special-tracks-1.0.schema.json` に基づき、両SDKで歌詞文書とVoiceフィルター、Vocal宣言、ChorusからVocalへの参照を検査するAPIを追加した。元のCoreバイトを保持する。

Node 24.19.0で対象テスト1件が成功。前方参照、異なる歌詞文書に属するVoiceの拒否、Lyrics宣言をChorusのメンバーにできないことを確認した。Python実行と正式ビルドは未実施。次はCore全体とのID衝突とVocalPerformanceの所有関係を検査し、パッケージの往復確認に進む。

## 2026-11-27 — 生成候補の採用前依存検査

通常の生成候補とRender置換候補の両採用APIが、保存前に共通の結果検証へ到達することを確認した。任意の外部素材が残る候補に対し、正しいContext識別子を渡しても `SDK.UNRESOLVED_RESOURCE` が返り、SQLiteチェックポイントの版、プロジェクトの完全バイト、採用レシートが同じであることを両SDKのテストに追加した。仕様の根拠は固定5.4.0の `COMPLETE_MANUAL.md`「3.2 History-free context snapshot」と試作移行ドラフトの依存条件。

Node 24.19.0で対象テスト1件が成功。Python実行と正式TypeScriptビルドは未実施。次は19ファミリーの規範継承と試作対応について、公開準備に不足する検証・文書・実装を台帳から見直す。

## 2026-11-27 — 試作Context証拠と生成利用時の依存検査

固定5.4.0の `COMPLETE_MANUAL.md`「3.2 History-free context snapshot」と6.0移行ドラフトを照合した。両SDKで試作Context証拠の完全バイト識別を維持し、要求の基点と結果として使用するときに外部素材・未束縛宣言・未解決の素材使用・不透明な必須文書を拒否するようにした。任意外部素材を含む派生ZIPで、証拠の照合は成功し、要求および結果の作成は `SDK.UNRESOLVED_RESOURCE` になるテストを両言語に追加した。

Node 24.19.0のソーステスト40件が成功。回帰ケースの追加後は対象テスト1件が成功した。Pythonと正式TypeScriptビルドは未実施。次は試作候補の採用入口で依存検査が適用される範囲を確認し、候補への適合性台帳に反映する。

## 2026-11-27 — Generation Exchangeと試作移行の閉包確認

固定例10と11から、入れ子のDSPにグラフで使われない未束縛の係数宣言を加えた派生例を両言語で作成した。入れ子、親、Submitのダイジェストと長さを再計算し、既存のグラフ参照がすべて解決できることを確認するテストを加えた。固定5.4.0の `COMPLETE_MANUAL.md`「3.2 History-free context snapshot」に基づく共通検査で、TypeScriptのSubmit照合と6.0試作Context作成はいずれも `SDK.UNRESOLVED_RESOURCE` を返した。

Node 24.19.0のソーステスト40件が成功。移行のアサーション追加後も対象テスト1件が成功。Pythonと正式TypeScriptビルドは未実施。次は、直接作成する6.0試作の外部Context証拠が証明する範囲を、移行元の閉じた5.4スナップショットに適用する条件と照合する。

## 2026-11-27 — 組み込み生成スナップショットの閉包

固定例10の入れ子Manifestに任意の外部素材記述子を追加した派生例を両言語で作成した。外側のManifestとGenerationのZIPハッシュ・長さを更新し、従来の音楽素材を維持した状態で、TypeScriptの段階別Validatorが `SDK.UNRESOLVED_RESOURCE` を返して入力を保持することを確認した。固定5.4.0の `COMPLETE_MANUAL.md`「3.2 History-free context snapshot」に従い、両SDKのGeneration ExchangeとValidatorが共有する読み取り経路で、参照箇所のない宣言済み素材にも内部バインディングを要求するようにした。

Node 24.19.0のソーステスト39件が成功。Pythonと正式TypeScriptビルドは未実施。次は参照箇所のない宣言済み素材を入れ子に持つ派生例でExchange経路の拒否を直接確認し、6.0試作移行の閉包検査との対応を確認する。

## 2026-11-27 — 生成コンテキスト照合と親の任意外部素材

固定Manifest 1.4の外部素材記述子には所有文書の情報がない。両SDKで、親にある未解決の `onMissing: "warn"` は検査結果に残し、音楽所有者の内部バインディングから必要な素材を確認するよう修正した。外部素材を持つスナップショットの拒否は維持した。根拠は固定 `schema/ostf-package-manifest-1.4.schema.json` の `#/$defs/externalAsset`、`GENERATION_INTEGRATION.md` 第5節と `COMPLETE_MANUAL.md` の「3.2 History-free context snapshot」。

固定例10で親に任意の外部記述子を加えた場合の照合成功とDSP係数の内部バインディングを除いた場合の拒否をTypeScriptで確認した。Node 24.19.0のソーステスト39件が成功。Pythonテストは記述済みで、実行と正式TypeScriptビルドは未実施。次は外部記述子をスナップショット側に置く派生例で、閉じた依存関係の要件を回帰検査する。

## 2026-11-27 — 生成コンテキストのDSP素材差分

固定5.4.0の例10から、親のFIR係数を一つ変更し、DSPリソース、Manifestの素材、DSP文書のSHA-256を連動更新する派生例を両SDKのテストに加えた。Score、Production、Expression、元のスナップショットを保持した。親とスナップショットの双方で同じリソースIDが異なるバイト列に解決され、段階別Validatorは `SDK.STALE_ARTIFACT` を返した。根拠は `docs/GENERATION_INTEGRATION.md` 第5節。

Node 24.19.0でTypeScriptソーステスト39件が成功。Pythonと正式TypeScriptビルドは未実施。次は同節の履歴除外規則について、未解決の任意外部素材が親の履歴にだけ属する場合と、音楽依存の場合を固定Manifestのスキーマに沿って比較する。

## 2026-11-27 — 固定版OSTFPの生成コンテキスト照合

固定5.4.0の `docs/GENERATION_INTEGRATION.md` 第5節と `schema/ostf-generative-music-1.1.schema.json` に基づき、両SDKの段階別Validatorに generation-context を追加した。既存の専用APIと照合処理を共有し、構造・参照検査後の同じ親プロジェクトを使用する。失敗時は文書パス、JSON Pointer、SDK診断コードを返し、入力ZIPの完全バイトを保持する。継承される規範要件に変更はない。

Node 24.19.0のソースCLIで固定例03・04・05・09・10・12が診断なしで通過した。10と12は generation-context まで到達した。固定例10から親のExpressionだけを変更した派生例を両言語のテストに加えた。TypeScriptソーステスト39件が成功し、派生例の `SDK.STALE_ARTIFACT` と入力バイトの保持を確認した。19ファミリーの台帳参照も確認した。Pythonの実行と正式TypeScriptビルドは未実施。次はDSPの依存素材だけが変わった派生例を使い、各バインディングが有効な場合の照合を確認する。

## 2026-11-27 — 試作履歴スナップショットの復元

両SDKに履歴IDで試作OSTFPを選び、個別のZIP上限と識別子を照合して元の完全バイトを返すAPIを追加した。Converterの restore-snapshot はその結果を既存の排他的な出力手順で書き出す。試作版の履歴を指定する操作であり、固定版の移行元は restore-source で扱う。

Node 24.19.0の実験的トランスパイルを用いたnpmパッケージのオフライン導入後、履歴復元、存在しないID、既存出力拒否、壊れたRender来歴の追跡を確認した。Pythonと正式ビルドは未検証。次は規格各ファミリーのリリース準備を棚卸しし、優先度の高い適合性の不足に対応する。

## 2026-11-27 — Render来歴の段階追跡CLI

両SDKのConverterに trace-render DRAFT.ostfp RENDER_ID [--max-hops N] を追加した。既存の来歴検査でScore編集と移行を遡り、履歴ZIPの段数、累積アーカイブ長、累積展開長を制限する。固定版に到達、来歴未接続、途中までの照合を状態で分け、照合済みの段と診断をJSONで返す。

TypeScriptソーステスト38件が成功。固定例05の派生例で3段の来歴、1段上限による途中結果、未接続、負の引数の拒否、入力バイトの維持を確認した。Pythonランタイムなし。Pythonと正式ビルドは未検証。次はインストール済み経路と試作履歴の完全バイト復元を検証する。

## 2026-11-27 — 不正Render来歴の配布CLI検証

既存の試作置換例から、Productionのダイジェストは有効だがRenderが存在しない履歴IDを指す派生ZIPを作り、インストール済みCLIのスモーク検証に追加した。両SDKのCLIはパッケージ版違いなどで来歴照合を開始できない場合にも、invalidとSDK診断をJSONで返す。この場合は文書パスとポインターがnullになる。

Node 24.19.0の実験的トランスパイルを使ったnpmパッケージをローカルに導入し、不正履歴ID、移行記録なし、パッケージ版違いと入力維持を確認した。Pythonおよび正式TypeScriptビルドは未検証。次は複数の履歴を遡るRender来歴の読み取りCLIを追加する。

## 2026-11-27 — 移行済みRenderのCLI照合

両SDKのConverterに verify-render-migrations DRAFT.ostfp を追加した。移行由来のRender記録を既存の一括Validatorで照合し、検証できたRenderの元ID・履歴ZIP・保存済み出力の識別子と診断をJSONで返す。特定できる記録がない場合はabsentを返す。出力ファイルや再レンダリングは発生しない。

TypeScriptソーステスト38件が成功。固定例05の派生例の再発行RenderでSDK結果とCLI結果の一致、入力ZIPの完全バイト維持、移行記録なしの場合のabsentを確認した。Pythonランタイムなし。Python、正式ビルド、異常来歴のCLI試験は未検証。次は不正な来歴の診断例と配布物の検証を拡張する。

## 2026-11-27 — ConverterのAudio Render再発行オプション

両SDKの plan-migration と migrate-draft に --reissue-audio-renders を追加した。計画と出力のJSONに選択値を含める。--archive-reproducibility との併用を構文上認め、同じオプションの重複指定は拒否する。既存の試作移行の可否判定を使い、再発行時は保存済み出力のバイトと元ZIPを保持する。

TypeScriptのソーステスト38件が成功。固定例05をもとに作成したAudio Model派生例で、既定拒否、明示再発行、SDKとCLIの完全出力一致、重複引数拒否を確認した。Pythonランタイムなし。Pythonと正式ビルドは未検証。次は移行済みRenderの来歴をCLIで読み取り検証する経路を追加する。

## 2026-11-27 — Converter CLIでの計画確認と試作移行

両SDKのConverterに plan-migration と migrate-draft を追加した。JSONに移行元識別子、対象版、移行可否、診断を含める。既定経路で証拠再発行が必要な場合は出力せず、明示したReproducibility文書だけを --archive-reproducibility で履歴化できる。作成時は既存の排他的出力処理を使う。

固定例09の既定の拒否、明示的な履歴化を伴う計画・移行、元ZIPの完全バイト復元をNodeのソースCLIで実行した。実験的トランスパイルを用いたnpmパッケージのオフライン導入後も、移行・拒否・復元を確認した。正式TypeScriptビルドとPythonは未検証。次はAudio Renderの再発行を明示できるCLIと固定例を確認する。

## 2026-11-27 — Converter CLIでの移行元復元

両SDKの ostf-convert に restore-source DRAFT.ostfp OUTPUT を追加した。独立した既定ZIP上限を履歴に適用し、検査済みの元ZIPを出力する。既存Converterと同じ排他的出力処理を使い、成功レポートに履歴IDと元ZIPの識別子を含める。

Node 24.19.0の実験的トランスパイルを使ったローカルnpmパッケージをオフラインで導入し、インストール済みValidator、原本抽出、移行元ZIPの完全バイト復元、既存出力拒否を確認した。正式TypeScriptビルド、Pythonランタイムおよびwheelの確認は未実施。次は移行計画の確認から試作ZIPを作るCLI経路を追加する。

## 2026-11-27 — 共有素材の保持と移行元ZIPの復元

両SDKに、試作OSTFPのmigration.sourceHistoryIdから元の1.4.0 OSTFPを特定し、別のZIP上限と識別子照合の上で完全バイトを返すAPIを追加した。固定例09の派生例でReproducibilityとScoreの資源を同じ素材に束縛し、履歴化後もScoreの素材だけは現行集合で解決できることを確認した。専用素材は履歴ZIPに残る。

TypeScriptソーステスト38件が成功。固定例と派生例の復元バイト一致と、内側ZIPの上限超過を確認した。Pythonランタイムなし。Pythonと正式ビルドは未検証。次はConverter CLIと配布物の検証に元ZIP復元をつなぐ。

## 2026-11-27 — Reproducibility履歴と新規対象の分離

固定5.4.0の REPRODUCIBILITY.md と試作の履歴規則に沿って、両SDKに明示指定したReproducibility文書を元ZIPへ保持する移行選択肢を追加した。試作版の現行集合から旧文書、束縛、他文書と共有されない束縛素材を外す。新規対象に対する外部証拠は新IDとunknownを持ち、旧観測を転記しない。既定の移行拒否は継続する。

TypeScriptソーステスト38件が成功。固定例09で新規証拠、元文書の識別子、元ZIPの完全バイト、専用素材の履歴化を確認した。Pythonランタイムなし。Pythonと正式ビルドは未検証。次は共有素材の保持を追加検証し、元ZIPを明示的に取り出す経路を整える。

## 2026-11-27 — Expression履歴不一致と後続候補の検証

両SDKの固定例12の派生テストを追加した。履歴ZIP内のExpression報告が欠落または変更され、Manifestと履歴ダイジェストがそれぞれ整合していても、現行報告を外す候補を拒否する。固定例から明示的に履歴保持した候補では、採用した成果物から次のノート変更候補を作成し、元の履歴ZIPの完全バイトが一致することを確認した。

TypeScriptソーステスト38件が成功。Pythonランタイムなし。Pythonと正式ビルドは未検証。次は固定例09でReproducibilityの観測履歴と、新しい対象識別子を結ぶ再発行の準備を進める。

## 2026-11-27 — 履歴保持を伴うExpression報告の整理と候補採用

両SDKの試作候補作成に、呼び出し元が文書のパスを明示した場合に限って、旧Scoreの authored-fixture 報告を候補の現行集合から外す選択肢を追加した。移行元の固定1.4.0履歴ZIP、そのExpression文書のパスおよび報告全体の一致を要求する。候補の検証は同じ条件を再確認し、履歴ZIPや他の実バイトの変更を許容しない。新たな評価結果は作成しない。

TypeScriptソーステスト38件が成功。固定例12で既定の拒否、明示的な履歴保持、ノート変更1件、候補採用を確認した。Pythonランタイムなし。Pythonと正式ビルドは未検証。次は過去の報告が欠ける場合と内容が変わっている場合の負例を追加する。

## 2026-11-27 — 移行済み要求の候補とExpression報告の再発行

固定例12に対して、移行した出力Contextを基準に先頭ノート全体を対象とする新規要求を作り、ピッチだけを手作業で変更した。候補作成は expression.json の reports の再発行を要するため拒否されることを確認した。両SDKのエラーに文書パスと該当フィールドを追加し、従来のSDK診断コードを維持した。候補作成に失敗したとき、採用ストアの元ZIPと受領履歴が変更されないことを検証した。

TypeScriptのソーステスト38件が成功。Pythonランタイムなし。固定例12の候補出力・採用はExpression報告の再発行が未実装のため未達。次は報告の鮮度と元証拠保持を両立させる明示的な再発行・履歴化を設計し、候補作成につなげる。

## 2026-11-27 — 移行済みContextを基準とする新規要求

両SDKに、試作Contextと元の候補との来歴を照合してから新規要求を作成するAPIを追加した。Track、Tick範囲、指示は呼び出し元から明示入力し、過去の要求IDの再利用を拒否する。試作ZIPと外部Contextを同じ取得バイトに固定し、要求および来歴を別々に返す。

TypeScriptソーステスト38件が成功。固定例12から作成した試作要求を再検証し、新規指示、外部Contextの識別子、履歴要求IDの拒否を確認した。Pythonランタイムなし。Pythonと正式ビルドは未検証。次はこの要求を基準に合成の候補・結果を作り、編集範囲と採用の境界を検証する。

## 2026-11-27 — 新規ContextとGeneration候補の来歴照合

両SDKに新規Contextと過去の候補を明示指定して照合するAPIを追加した。選択した候補の基準／出力Contextについて、元プロジェクトとGeneration文書の識別子、要求・候補・Context ID、新規Contextと試作ZIPの識別子を返す。履歴ZIPの一致を確認し、元スナップショットから試作移行を再実行して出力識別子を照合する。要求内容の複製や候補採用は行わない。

TypeScriptソーステスト38件が成功。例12の出力Contextとの一致と、同じ新規文書を基準Contextに対応付けた場合の拒否を確認した。Pythonランタイムなし。Pythonと正式ビルドは未検証。次は新規文脈を明示的に作成する試作要求の基準として利用する経路を確認する。

## 2026-11-27 — 移行スナップショットからの新規Context作成

両SDKで、固定5.4.0の履歴Contextを指定し、照合済みの元スナップショットを既存の試作移行処理へ渡して新しい外部Generation Contextを作成する経路を追加した。新しいIDを要求し、元スナップショットZIPを履歴に保持する。元プロジェクトの要求と候補は履歴として扱い、新規Contextにコピーしない。

TypeScriptソーステスト38件が成功。固定例12の出力Contextから作成した新規文脈を既存の証拠Validatorで照合し、履歴ZIPの完全バイトとID再利用拒否を確認した。Pythonランタイムなし。Pythonと正式ビルドは未検証。次は新規文脈を明示入力とする再発行操作に過去の要求・候補の識別子を関連付ける。

## 2026-11-27 — 過去のGeneration要求・候補とContextの対応

固定5.4.0の GENERATION_INTEGRATION.md および ostf-generative-music-1.1.schema.json のRequestとCandidateを照合し、両SDKの再発行準備に要求・候補の参照台帳を追加した。要求の基準Context、候補の元要求と基準・出力Contextを対応付ける。参照欠落、基準Context不一致、スナップショット検査に由来する診断を区別して返す。

TypeScriptソーステスト38件が成功。固定例10と12で要求・候補の対応、元スナップショット上限の診断伝播を確認した。Pythonランタイムなし。Pythonと正式ビルドは未検証。次は移行済みの音楽スナップショットから新規Generation Contextを作成する手順を実装する。

## 2026-11-27 — Generation文脈の再発行準備

固定5.4.0の GENERATION_INTEGRATION.md に基づき、両SDKに過去のContextとスナップショットを照合する計画APIを追加した。証拠抽出結果から元のプロジェクト資源、完全バイト識別子、過去の activeContextId、Score／Productionのハッシュと個別診断を対応付ける。スナップショットに独立したZIP上限を適用する。過去のactive指定は現在の主張として採用せず、移行可否は元の計画に従う。

TypeScriptソーステスト38件が成功。固定例10・12のスナップショットと上限超過を照合した。Pythonランタイムなし。Pythonと正式ビルドは未検証。次は元の要求・候補記録とContextの対応を確かめ、新規Contextの作成につなぐ。

## 2026-11-27 — 移行前の証拠素材の台帳

固定5.4.0の PACKAGE_AND_MIGRATION.md 第3節に従い、両SDKの証拠抽出で文書パスと資源種別・IDからManifestの束縛を照合する。資源の宣言、Reproducibilityの依存ID、束縛済み資源の素材パスと完全バイトを返す。未束縛の資源も宣言を保持し、URIの取得は行わない。

TypeScriptソーステスト38件が成功。固定例09・10・12で資源ID、素材のハッシュと長さ、完全バイトを照合した。Pythonランタイムなし。Python、正式ビルド、証拠の再発行は未検証または未実装。次はGenerationの文脈を起点に、抽出した識別子を明示的な再発行計画に組み込む。

## 2026-11-27 — 固定例の移行判定と証拠抽出

固定5.4.0の例02を単体Coreの完全バイト往復ケースに追加し、例09・10・12を証拠再発行が必要となるケースに追加した。両SDKの新APIは移行計画に加えて、再発行が必要なReproducibility・Generation文書の元バイトと識別子を返す。出力するのは検査結果であり、試作版への移行可否は既存の規則で判定する。

TypeScriptソーステスト38件が成功。例02の逆投影による完全バイト一致、例09・10・12の固定ZIP識別子、対象文書の完全バイト、未再発行の移行拒否を確認した。Pythonランタイムおよび正式TypeScriptコンパイラは利用できず、Pythonと正式ビルドは未検証。次は証拠文書から参照する素材を台帳化し、再発行手順につなぐ。

## 2026-11-27 — インストール済みSDK CLIの検証手順

tools/check_installed_sdk_clis.mjs を追加した。インストールされたnpmパッケージから検証用OSTFPを組み立て、別ディレクトリでValidator、Converterの原本バイトと識別子、既存出力の非上書きを照合する。Python仮想環境を渡した場合はインストール済みメタデータからconsole_scriptsを特定し、同じ入力と期待値を実行する。

Node 24.19.0の実験的トランスパイルで用意した一時JSをnpm pack・npm installでオフライン導入し、インストール済みnpm経路のスモーク検証が成功した。公式TypeScript 5.9.3コンパイラは利用できず、新規オフラインキャッシュには存在しなかった。Pythonランタイムなし。正式ビルド、型検査、Python wheelは未検証。どちらの配布レジストリにも送信していない。

## 2026-11-27 — 原本抽出Converter CLI

両SDKに ostf-convert extract-original FILE.ostfp SOURCE_ID OUTPUT を追加した。既存の原本抽出APIとValidatorの入力上限を再利用し、同じ親ディレクトリに一時出力を書いた後、ハードリンクの排他的作成で確定する。既存の出力先は保持し、新規出力の成功時に識別子をJSONで返す。

Node 24.19.0ソーステスト38件が成功。Converterの子プロセスで原本のバイトと識別子、既存の出力拒否とバイト保持を確認した。Validatorの固定例04とConverterのヘルプも確認した。Pythonは実装とテストを追加したが実行環境なし。正式ビルドとインストール済みCLIは未検証。次はパッケージから両CLIを再現可能に実行する検証を整備する。

## 2026-11-27 — Interchange保持原本の抽出と損失参照

固定版InterchangeのSourceとLoss、および COMPLETE_MANUAL.md のInterchange第2・5節を照合した。両SDKに、OSTFPのSource IDを指定し、originalPreservedの宣言と束縛・ハッシュを照合して原本バイトを返す操作を追加した。損失記録のmapped・approximatedの変換先を型付き参照リゾルバーに接続した。omittedの参照は履歴として保持する。

TypeScriptのソーステスト38件が成功。原本の完全バイトと識別子、存在しないSource、解決不能なmapped参照とomitted保持を確認した。Pythonランタイムなし。Pythonと正式ビルドは未検証。次は保持原本の抽出を、出力先の既存ファイルを保護するConverter CLIへ接続する。

## 2026-11-27 — Interchange変換記録と損失申告

固定版 COMPLETE_MANUAL.md のInterchange第5節と schema/ostf-interchange-1.0.schema.json のConversion・Lossを照合した。両SDKで損失行の必須文字列、区分、重大度、元資料参照、semanticSubsetで申告した各特徴の対応記録を検査する。保存出力を宣言したOSTFPはその資源を束縛し、byteIdenticalの保存出力は保持原本のハッシュと照合する。外部出力の実バイト検査と変換の実行はこの段階の対象外。

TypeScriptソーステスト38件が成功。未記録の特徴、解決不能な元資料、出力束縛の欠落、byteIdenticalのハッシュ不一致を確認した。Pythonランタイムなし。Python、正式ビルド、全規格適合は未検証。次は損失行の型付き変換先と保持原本を使った出力操作を調べる。

## 2026-11-27 — Interchangeロケータの構文と元バイト範囲

固定版 COMPLETE_MANUAL.md のInterchange第3〜4節および schema/ostf-interchange-1.0.schema.json のLocatorを照合した。両SDKでロケータの形状、byteRange・midiEventの十進構文、pageRegionの正規化座標、名前空間の文字列型を検査する。OSTFPから取得できる元資料のバイト長で有効な範囲を照合し、stale・unresolved・conflictedの範囲は現在のバイトに再適用しない。XPathを含むセレクターはいずれも実行しない。

TypeScriptソーステスト38件が成功。長さゼロ、末尾ちょうど、範囲超過、staleとしての保持を確認した。Pythonランタイムなし。Pythonと正式ビルドは未検証。次は固定版Interchangeの変換記録と損失記録における資源参照を調べる。
