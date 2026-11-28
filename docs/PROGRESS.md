# 開発引き継ぎ記録

## 2026-11-28 — 配布Converterから候補単体OSTFの曲名を編集

両Converterに `set-candidate-core-title` を追加した。隔離npm・wheelで、入力と出力の識別子、同じ編集を行った候補OSTFPのScoreとの完全バイト一致、既存出力の非上書きを確認した。規格草案に識別子と変更対象を明記した。配布記録は `artifacts/sdk-distribution-Dd3uV2/verification.json`。次工程は候補の移行・互換性試験と規格・SDKの対応表の再照合。Studio実製品の往復は未検証。

## 2026-11-28 — 候補の単体OSTFを両SDKでタイトル編集

TypeScriptとPythonに候補Core専用のタイトル編集を追加した。Portable DSP受入データでUnicodeタイトルの出力が両SDKでバイト一致し、元と同じタイトルの完全バイト保持と異なる入力識別子の拒否を確認した。TypeScriptビルドと既存の単体Score受入チェッカーも通過した。Studio実製品と配布パッケージでの新APIは未検証。次工程はConverterと配布検証への接続。

## 2026-11-28 — Studio受入チェッカーで候補の単体OSTFを検証

Studioの現行コミットは引き続き `7e1dbd8`。PreviewのManifest受理範囲は1.2.0までで、候補の実製品往復は未検証。既存のタイトル編集チェッカーを単体OSTFにも対応させ、TypeScript SDKが作成した編集済み単体ScoreとOSTFPを受理し、期待タイトルと異なる単体Scoreを拒否することを確認した。パッケージ側は素材2件と履歴1件の保持も確認した。次工程はStudioの候補Reader接続を照合できるビルドで実際の入出力を採取することと、独立して進められる規格とSDKの適合範囲の整備。

## 2026-11-28 — 候補出典のRender再検証を配布CLIから実行

両Converterに `verify-candidate-render-projection` を追加した。隔離インストールしたnpm・wheelの両方で、埋込証拠付き5.4投影から候補出典とRenderを照合し、異なる候補をSDK.STALE_ARTIFACTで拒否することを確認した。配布記録は `artifacts/sdk-distribution-8KPC7T/verification.json`。この実行ではスキーマ一括試験とStudio実製品の往復を実施していない。次工程はStudioの現行版で製品往復の前提を再確認し、不足する連携を優先する。

## 2026-11-28 — 5.4保存Renderの候補出典を再検証

両SDKのRender投影検証に候補OSTFPの指定を追加した。出典ZIPを照合し、5.4の全メンバーを再投影して比較する。共有試験で埋込証拠付き変換の再現を両SDKで確認し、一括検証と単体検証の一致も両SDKで確認した。隔離npm・wheelの配布検証も通過した。配布記録は `artifacts/sdk-distribution-ri95Zj/verification.json`。新しい候補出典オプションはソースの共有試験で確認した。次工程はConverter CLIへの5.4出力の候補出典検証の追加。

## 2026-11-28 — 候補OSTFPの保存Renderを5.4へ投影

両SDKで、草案履歴から完全再現できる候補ZIPに限り、保存音声を維持して5.4のScoreへ再束縛した。TypeScriptの共有移行試験からPythonも呼び出し、埋込証拠付き出力のSHA-256一致、音声の完全保持、後編集した候補の拒否を確認した。TypeScriptビルドも通過した。この工程での配布パッケージおよびStudio実製品の往復は未検証。次工程は5.4出力から候補出典を照合する検証API。

## 2026-11-28 — 準備済みセッションの投影を両配布CLIから実行

`project-candidate --prepared-session FILE.json` を追加した。隔離インストールしたnpmとwheelで同じ参加者一覧と文書上限を指定し、5.4のZIP、0.7スナップショットの識別子、元Visitのアンカーが一致することを確認した。配布記録は `artifacts/sdk-distribution-bWNDdA/verification.json`。次工程は候補版の保存Renderを5.4へ投影する場合の履歴・証拠契約を確定する。

## 2026-11-28 — 候補の準備済みセッションを5.4へ投影

候補OSTFPの両SDKで参加者を明示する0.7投影を追加した。候補の参加者、状態、計画、Score参照を照合し、両SDKが同じ5.4 ZIPの識別子を返した。固定済みの参加者一覧と異なる指定はTypeScript試験で拒否した。編集・稼働中セッションの移行は未対応。次工程は配布CLIから参加者と上限を指定できるようにする。

## 2026-11-28 — 候補証拠の保持と抽出を配布CLIで検証

両Converterで、上限付き5.4投影時に省略証拠の識別情報を返し、候補ZIPから指定した証拠を完全バイトで抽出する経路を追加した。隔離npm・wheelで合計より1バイト少ない上限の拒否、合計と同じ上限での報告、抽出データと候補原本の完全バイト保持を確認した。配布記録は `artifacts/sdk-distribution-LHYww2/verification.json`。次工程は準備済みセッションの5.4互換投影を候補版に対応させる。

## 2026-11-28 — 候補OSTFPの5.4投影で埋込証拠を保持

証拠の保持上限を両SDKの候補OSTFP投影APIに公開した。GenerationとReproducibilityの完全バイトを候補原本から別途返し、5.4出力からは証拠メンバーを除く。候補15スキーマの適合試験を再実行し、両SDKで出力SHA-256が一致し、合計バイト数ちょうどの指定を受理し、1バイト不足を拒否することを確認した。次工程は配布CLIから証拠を保持する投影経路を公開する。

## 2026-11-28 — 候補OSTFPの5.4投影を配布CLIで検証

`ostf-convert project-candidate` を公開した。編集済み候補OSTFPから、隔離インストールしたnpm・wheelの両CLIが同じ5.4出力、版、識別情報、省略履歴IDを返した。既存出力の非上書きも確認した。配布記録は `artifacts/sdk-distribution-yLs2if/verification.json`。次工程は候補の埋込証拠を破棄せずに5.4投影と併用する経路を整備する。

## 2026-11-28 — 候補OSTFPの現行状態を5.4へ投影

両SDKに候補OSTFPの5.4投影を追加した。固定例04由来の候補を編集してから投影し、編集済みタイトル、素材の完全バイト、履歴の省略ID、両SDKの出力SHA-256一致を確認した。候補の埋込証拠を伴う投影が拒否されることをTypeScriptで確認した。配布CLIは未対応。次工程は候補OSTFP投影をCLIに接続する。

## 2026-11-28 — 候補Coreから固定5.4への投影

両SDKとConverterに単体候補Coreの5.4投影を追加した。隔離配布CLIで固定例04由来の候補を投影し、元の5.4 Scoreと完全バイトで一致した。版のUnicodeエスケープを再現できない例は両CLIが拒否し、出力を作らなかった。配布記録は `artifacts/sdk-distribution-7gdiv3/verification.json`。次工程は候補OSTFP全体への5.4投影可否の診断を整備する。

## 2026-11-28 — Studio受入用データに単体の候補OSTFを追加

受入用候補OSTFP内のScoreと同一バイトの単体OSTFを出力し、期待値と配布検証記録の対象に加えた。保存済みnpm版の両Validatorモードが同じ長さとSHA-256を返した。過去の配布記録を使った試験用コピーで更新後の照合が通過し、単体OSTFを同じ長さで変更すると拒否された。今回、配布一式の再構築とStudio製品の実行は行っていない。次工程は候補形式に対応した製品で両ファイルを検証する。

## 2026-11-28 — 単体OSTFの候補変換を両配布CLIに追加

`ostf-convert migrate-candidate-core` を公開した。隔離npm・wheelの試験で、同じ草案Scoreから候補OSTFの完全バイトと識別情報が一致した。既存出力の非上書きと、既に候補版の入力を拒否して新規出力を作らないことも確認した。配布記録は `artifacts/sdk-distribution-EpK1EU/verification.json`。次工程は単体OSTFの入力と期待値をStudio受入用データに追加する。

## 2026-11-28 — 配布Validatorで単体の候補Coreを検査

`--candidate-core` を両CLIに追加した。隔離インストールしたnpmとwheelで、固定例04の候補OSTFPから取得した単体Coreの版・長さ・SHA-256が同じ報告となること、草案CoreはSDK.UNSUPPORTED_FORMATとなることを確認した。配布記録は `artifacts/sdk-distribution-PUs9wX/verification.json`。今回はCLI・OSTF ToolsとRenderの配布試験を実行した。次工程は単体Coreの候補版変換をCLIで公開する。

## 2026-11-28 — 公開用スキーマ配置を配布工程で再検証

公開用配置の目録、長さ・SHA-256、IDと配置パス、参照先を照合する検査を追加した。隔離配布試験で同時に生成し、15スキーマをAjvでコンパイルした。保存済みの `artifacts/sdk-distribution-jfvKXa` でnpm、wheel、草案・候補・公開用配置とStudio受入入力を再照合した。改変した候補Coreは拒否された。公開URLへの配備と製品での受入は未実施。

## 2026-11-28 — 公開予定のスキーマ配置をローカル生成

`--candidate-public-layout` で公開予定ID入りスキーマ、完全バイトの継承ファイル、識別情報目録を生成した。生成した16ファイルの長さとSHA-256を照合し、15スキーマを目録のIDでAjvに登録してオフラインでコンパイルした。既存の草案生成と台帳監査も通過した。URLの配備は未実施。次工程は保存した公開用配置を再検証する検査を配布工程に組み込む。

## 2026-11-28 — 候補スキーマの公開予定IDをオフラインで検証

候補15スキーマをローカル名と公開予定IDの両方でAjvに登録し、参照解決と既存の受理・拒否例を照合した。公開IDの重複も検査し、固定5.4の既存IDを維持した。両SDKで候補移行・編集試験を再実行した。URLの配備は未実施。次工程は公開用ファイル配置のローカル生成と検証。

## 2026-11-28 — 候補OSTFPのタイトル編集を配布CLIで検証

両Converterに `set-candidate-score-title` を追加した。隔離インストールしたnpmとwheelで同じ候補入力を編集し、報告と出力ZIPの完全一致、再読込、既存出力の拒否を確認した。npm出力をStudio受入用比較ツールにも渡し、素材2件と履歴1件が保持されたことを確認した。配布検証記録は `artifacts/sdk-distribution-riPrEf/verification.json`。製品実行は未実施。次工程は製品側の候補読込・保存経路との接続。

## 2026-11-28 — 両SDKで候補OSTFPのScoreタイトルを編集

候補Readerと既存のScoreメタデータ編集・再束縛処理を接続した。固定例04から生成した候補を両SDKで編集し、出力ZIPのSHA-256一致と素材・履歴の完全バイト保持を確認した。埋込証拠を伴う編集はTypeScript試験で拒否した。次工程は候補編集を製品側で呼び出せるCLIに接続する。

## 2026-11-28 — Studio再保存の比較ツール

Portable DSP例04のScoreタイトルのみを変更する受入ケースを追加した。候補Readerで束縛を検査し、Scoreの他の値、コンパニオンの内容、素材2件と履歴1件の完全バイトを比較する。SDKで作成した対照出力で成功し、指定タイトルが異なると拒否した。Studio製品での操作は未実施。次工程は候補形式に対応した製品出力をこの比較ツールに渡す。

## 2026-11-28 — Studio受入用入力を配布検証記録に関連付け

隔離配布SDKのCLI、保存Renderの履歴再現、草案と候補の適合試験を同じ実行で検証した。そのnpmから受入用候補OSTFPと期待値を生成し、`artifacts/sdk-distribution-d1vsXN/verification.json` に識別情報を記録した。保存後の一括検査が通過し、候補OSTFPの同じ長さの改変を拒否した。Studio製品での実行は未実施。次工程は候補形式を扱う製品経路で受入用入力を試験する。

## 2026-11-28 — 配布Converterで候補Renderの再発行と履歴照合

隔離インストールしたnpmとwheelのConverterに、保存Renderと埋込証拠を含む同じ草案OSTFPを入力した。両方が同じ候補ZIPを生成し、指定した履歴からの完全再現を検証した。変更済みManifestは両方がSTALE_ARTIFACTで拒否した。配布検証記録は `artifacts/sdk-distribution-DVNzhI/verification.json`。次工程は配布CLIと候補スキーマの正式版候補の組み合わせを製品受入資料へ反映する。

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

## 2026-11-28 — 音声TakeのSection束縛・派生・出自・評価を保持

Production Session 0.7.0の音声Take GroupのSection参照と、候補のparentTakeId、origin、ratingsをOSTFP 1.4共通Score保存で保持する。既存のSection・派生参照検査を使い、SectionとGroupの区間が交差し、候補の親が同じGroupに存在し、派生が循環しないことを照合する。出自は保存された情報として扱い、評価は0〜1を検査する。仕様、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。ベロシティ編集後にSection、派生元、出自、評価を含むProductionをScoreハッシュ以外のバイトごと維持し、未解決Section・親Takeの自己循環・範囲外評価を拒否した。配布物の再構築とStudio実製品の往復は未実施。

次工程ではCore 5.4.0のPerformance Planが指定するVisitと演奏方式を、Note Splitterの既存入力制限と突き合わせる。Performance Plan付きScoreのNote Splitter対応は未完了。

## 2026-11-28 — 音声Compのライブ選択と履歴をScore編集後も保持

Production Session 0.7.0のライブポリシーと選択履歴をOSTFP 1.4共通Score保存で保持する。既存の選択検査を再利用して、モード、現在参照可能な候補、重み、重複、履歴連番を検査する。過去に削除されたComp IDは履歴で保持する。保存は抽選を実行せず、履歴を追加しない。規格草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。重み付き選択を持つ例で、ベロシティ編集の前後に同じ抽選入力が同じ選択結果を返し、削除済みCompを含む履歴とProductionのScoreハッシュ以外のバイトが維持された。重複連番と存在しないライブ候補を拒否した。配布物の再構築とStudio実製品での往復は未実施。

次工程として、音声Take GroupのSectionアンカー解決と候補の親IDを検査する既存監査箇所を確認した。Section束縛と候補の派生・評価情報を保持できる範囲を検証する。

## 2026-11-28 — OSTFPの有限Visit別音声Comp選択をScore編集後も保持

Production Session 0.7.0の保存済みvisitSelectionsを、Performance Planを保持できるOSTFP 1.4のScore編集で扱う。既存の有限Visit診断を再利用して、Plan・Visit・Compの解決、重複、グループとの範囲交差を検査する。音声Take Groupの保存済み採用状態とVisit別の指定を維持し、素材や選択を再生成しない。仕様、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。同じScore区間を再生する3つのVisitで、明示的な無音、Groupの保存済み採用、明示的なComp指定がベロシティ編集と再読込の後も区別され、レンダー素材は同じバイトで解決できた。存在しないVisitへの参照は保存時に拒否した。現在のNote SplitterのCore保存範囲はPerformance Planを含まない。配布物とStudio実製品の往復は未実施。

次工程として、ライブ選択のモードと履歴の連番を検査する既存SDKコードを確認した。ライブ選択と履歴の参照をScore編集時に保持できる範囲を定める。

## 2026-11-28 — OSTFPのレンダー済み音声CompをScore編集後も保持

Production Session 0.7.0のrendered方式CompをOSTFP 1.4の共通Score保存経路に追加した。出力の参照、配置とフレーム範囲、候補素材との分離、ローカル束縛、採用とミュート状態を既存検査で照合する。レンダーと候補の素材、出力設定、採用状態、遷移記録を維持し、Score・Productionハッシュ参照を更新する。保存時に音声は再生成しない。規格草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。ノート分割後の再読込で再生検査結果と候補・レンダー両方のWAVバイトが一致し、候補素材の再利用を保存時に拒否することを確認した。音声の来歴・音響的同等性、配布物の再構築、Studio実製品での往復は未検証。

次工程として、音声Take GroupのVisit選択、ライブ選択、選択履歴が保存済みCompと別の状態として定義されることを確認した。既存のVisit診断を使い、Score編集後もVisit IDと個別の採用を維持できる範囲を定める。

## 2026-11-28 — レンダー済みCompの候補素材再利用を診断

固定5.4.0資料の音声Comp実体化規則に従い、Production Session 0.7.0のrendered方式Compで、出力が同じグループ内の候補素材宣言を直接再利用する場合に両SDKのValidatorが rendered-output-reuses-source-asset を報告する。診断は当該出力参照を指す。仕様、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。同一素材IDを指定する例で診断が出て、候補と出力に別々のローカルWAVを束縛するとこの診断が出ないことを確認した。音声再生成、配布物の再構築、Studio実製品での往復は未実施。

次工程では、保存時に元Scoreの更新だけで候補の素材、Compの選択、遷移の記録、レンダー済み素材を維持できる範囲を定める。既存の素材束縛と構造検査を利用する。素材の分離はレンダリングの来歴や音響的な等価性を証明しない。レンダー済みComp付きScore編集の保存は引き続き未対応。

## 2026-11-28 — 線形クロスフェード付き音声Compの検証と保存

Production Session 0.7.0のregions方式Compで、遷移出力をフェードの向きから左右の候補へ対応付けた。宣言された延長範囲内に収まり候補が一意であれば、フレーム対応、ゲイン、遷移用フェードと残る元フェードを照合する。割り当てが競合する出力は未解決とし、元フェードと同じ側の遷移が重なる場合は再現を確認できないと診断する。

次工程として、出力範囲の過不足がなく、全出力のフレーム・ゲイン・フェードを正確に照合できる線形遷移をOSTFP 1.4の共通Score保存経路に追加した。線形遷移の記録と音声素材は原文のバイトを保持する。規格草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。クロスフェードの片側のゲインだけを−3 dB変更すると差異が報告され、保存を拒否する。正確に対応する例ではノート分割・再読込後もTick 920の再生検査結果とWAVのバイトが一致した。次は実体化済みレンダー出力と来歴の扱いを別途検討する。レンダリング、配布物の再構築とStudio実製品の往復は未実行。

## 2026-11-28 — クロスフェード外の音声Comp出力を個別に照合

遷移のあるProduction Session 0.7.0のregions方式Compでも、一つのソース選択に収まり、遷移窓と交差しない出力について、両SDKが素材フレーム、ゲイン、フェードを照合する。出力と窓は半開区間として扱う。規格草案、API、対応範囲を更新した。

TypeScriptビルドと58件、Python 47件が合格した。遷移後の第3区間の出力だけを−3 dBに変えると crop-gain-differs を報告し、等しいゲインでは報告しないことを確認した。

次工程では、遷移窓に重なる出力を隣接する左右の候補へ対応付け、素材フレームと遷移用フェードを検査する。遷移窓を横切る出力のフレーム対応、遷移付きCompの保存、配布物の再構築、Studio実製品での往復は未実施。

## 2026-11-28 — 音声Compの線形遷移を含む出力範囲を検証

Production Session 0.7.0のregions方式CompのValidatorで、既存のクロスフェード窓・重複・フェード検査に加え、出力区間の和集合がソース選択を過不足なく覆うことを両SDKで確認する。重複は一度だけ数える。欠落やソース範囲外への出力を transition-output-coverage として報告する。規格草案とAPI・対応範囲を更新した。

TypeScriptビルドと58件、Python 47件が合格した。40 Tickの宣言済みクロスフェードを含む例で、完全な出力範囲には新しい診断を出さず、クロスフェード手前の1 Tick欠落を報告することを確認した。

次工程として、既存の切り出し検査が遷移付きCompで候補ごとのフレーム対応を未解決にする箇所を確認した。保存に進む前に、遷移窓で伸ばされた各出力を元候補へ対応付け、素材フレームとゲイン、遷移用フェードを照合する。遷移付きCompの保存、配布物の再構築、Studio実製品での往復は今回未実行。

## 2026-11-28 — OSTFPの複数区間Compの出力と無音を保持

Production Session 0.7.0の遷移なしregions方式Compについて、複数のソース・無音区間をOSTFP 1.4の共通Score保存で扱えるようにした。出力をTick順に照合し、ソース区間を過不足なく覆うことを要求する。既存のフレーム対応、ゲイン、フェード、選択とミュートの検査は引き続き適用する。草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が合格した。Note分割の前後で保存済みCompの再生検査結果が一致し、Tick 920の無音区間開始から音声領域が空になることと、ソース区間を途中までしか覆わない出力を拒否することを確認した。配布物の再構築とStudio実製品での往復は今回未実行。

次工程として、既存の線形遷移検査では出力の重複区間と両側のフェードを照合することを確認した。遷移を許容する場合は、過不足の判定に宣言済みの重複を組み入れ、各出力のフレーム対応の検証を維持する必要がある。レンダー済み出力は引き続き別工程。

## 2026-11-28 — OSTFPの単一区間Compの出力と選択を保持

Production Session 0.7.0の保存済み音声Compを、単一区間・regions方式・遷移なしに限ってOSTFP 1.4の共通Score保存に追加した。Comp区間と出力がグループ全体を覆い、候補を選ぶ場合は独立した出力を1件、無音区間では0件とする。既存の切り出し検査を使い、候補と出力のフレーム、ゲイン、フェードが一致すること、および選択とミュートが整合することを要求する。規格草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が通過した。Note分割の前後で選択Comp出力と候補の再生検査結果が一致し、ゲインの異なる出力は保存を拒否した。音声レンダリング、配布物の再構築、Studio実製品での往復は今回未実行。

次工程として既存のComp検査を確認した。切り出し検査は出力ごとのフレーム対応を評価する。複数区間へ対応するには、それに加えて各ソース区間が出力群で過不足なく覆われ、無音区間に出力が置かれないことを保存前に確認する。複数区間、遷移、レンダー済み出力は今回の保存経路の範囲外。

## 2026-11-28 — OSTFPの未採用音声Take候補をScore編集後も保持

Production Session 0.7.0でComp一覧が空、activeCompIdがnullの音声Take Groupを、OSTFP 1.4の共通Score保存経路に追加した。既存の選択・区間監査を再利用し、所有チャンネル、ミュート、半開範囲、候補間とグループ間の重複、候補IDを検査する。Section束縛、Visit・ライブ選択、選択履歴、派生元または評価を持つ候補はこの範囲に含めない。規格草案、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が通過した。Note分割後の再読込で録音領域が candidate のまま残り、再生検査結果が編集前と一致することを確認した。グループから1 Tickはみ出す候補は候補参照を指す診断で拒否した。配布物の再構築とStudio実製品での往復は今回未実行。

次工程として、既存SDKが実体化されたComp出力を候補領域と別に解決し、フレーム切り出しと出力重複を検査する箇所を確認した。保存時のComp維持は、有効な出力参照、切り出しと選択の検査を揃えてから拡張する。Comp出力付きの保存と保持レンダーの適用性は未対応。

## 2026-11-28 — OSTFPの単独音声領域をScore編集後も保持

Production Session 0.7.0のTrackまたはAudio Trackの単独音声領域を、OSTFP 1.4の共通Score編集経路に追加した。ローカル素材への束縛、半開Tick区間、ソースフレーム範囲、フェード、再生モードとピッチ方針を検査する。音声領域と素材のバイトは維持し、Score・Productionのハッシュ参照を更新する。草案、マニュアル、API、使用例を更新した。

TypeScriptビルドと58件、Python 47件が通過した。両SDKでノート分割の前後にTick 799・800・920・1040で同じ再生検査結果を得た。1フレームの素材に2フレームを要求する領域は拒否した。音声レンダリング、配布物の再構築、Studio実製品での往復は今回未実行。

次工程では、管理対象の音声領域をSDKがcandidate・selected-comp・inactive-compに分類する箇所と、Compのフレーム切り出し検査を確認した。Take/Comp付きの保存に進むには、保存済みの選択と候補全体の参照整合性を維持できる範囲を決める。保持レンダーの適用性は別途評価する。

## 2026-11-28 — OSTFPの未使用音声素材をScore編集後も保持

Production Session 0.7.0の未使用audioSourceを、デバイスや音声領域等のないOSTFP 1.4共通Score保存経路に追加した。固定スキーマのサンプリング宣言を検査し、明示的なローカルManifest束縛を既存の素材照合で解決する。宣言と格納バイトの保持を扱い、音声のデコードは行わない。草案、API、マニュアル、素材例を更新した。

TypeScriptビルドと58件、Python 47件が通過した。1フレームのモノラルWAVを持つ入力でNote分割のScoreが単体編集と一致し、再読込後も同じ音声バイトを解決できることと、サンプルレート0の宣言を拒否することを検証した。配布物の再構築とStudio実製品での往復は今回未実行。

次工程として固定スキーマのaudioRegionsとSDKのinspectPlaybackを確認した。通常領域はScore全体のTick座標と素材のフレーム範囲を参照する。保存範囲を広げる際は、編集前後で同じ領域と再生時刻を選ぶことを確認し、Take/Comp管理下の領域と保持レンダーは引き続き別途評価する。音声領域付きの保存は未対応。

## 2026-11-28 — OSTFPのProduction添付資料をScore編集後も保持

Production Session 0.7.0の `purpose: "other"` 素材を、再生依存のないOSTFP 1.4の共通Score編集経路で許可した。Productionの宣言フィールドを確認し、Manifest 1.4の同一文書内の `productionAsset` 束縛を既存の素材検査で解決する。別用途と明示束縛のない素材は事前照会で区別する。Score・Productionのハッシュ参照を更新し、素材の宣言・束縛・バイトを保持する。草案、API、マニュアル、素材束縛例を更新した。

TypeScriptビルドと58件、Python 47件が通過した。添付資料を持つNote分割、Scale追加、ベロシティ保存の再読込、および束縛を除いた同一ZIP構成の拒否を確認した。配布物の再構築とStudio実製品での往復は今回未実行。

次工程として、固定Production 0.7.0スキーマで `audioSource` が復号後のサンプルレート、フレーム数、チャンネル数とメディア型を要求することを確認した。次は未使用の音声素材に限定して宣言とローカル束縛の検査範囲を定める。音声領域や保持レンダーの適用性は別に評価する。

## 2026-11-28 — OSTFPのミキサーオートメーション付きScore保存

Production Session 0.7.0 のChannel・Sendオートメーションを、OSTFP 1.4の共通Score書き込みで保持できるようにした。両SDKはレーン・対象・ポイントの許可フィールドと既存評価器による参照解決・値域・順序を検証する。デバイス等のターゲットは対象外。次工程として、同じProductionの自由記述と明示的な空のデバイス一覧も保持対象に追加した。新しいスキーマや移行は不要。

TypeScriptビルドと58件、Python 47件が通過した。共通サンプルで再読込前後のTick 480の値が一致し、ゲイン−6 dB・センド無効であること、存在しないセンドの指定を拒否すること、ProductionのScoreハッシュ以外を維持することを確認した。配布物の再構築とStudio実製品の往復は今回未実行。

次はProductionのasset宣言を扱う。固定スキーマの purpose は pluginState、renderedAudio、audioSource、other を区別する。保持レンダーの適用性を継承する経路には使わず、再束縛を検討する最初の候補は再生から参照されないローカル other 素材とする。対応前にManifest束縛と素材同一性の照合が必要。

## 2026-11-28 — OSTFPのScore編集でBusとセンドを保持

Production Session 0.7.0の既存スキーマと固定5.4.0資料の出力・センド規則を照合した。OSTFP 1.4の共通Score編集経路を広げ、デバイスなしのTrack・Bus・Masterに対し、ScoreのTrack参照、センドの形状、出力とセンドの参照解決および非循環性を照合する。Note分割、Scale追加、ベロシティ保存で共通の再束縛を使う。ProductionはScoreハッシュ以外のバイトを保ち、ManifestはScoreとProductionのハッシュを更新する。参照不備と循環は事前照会で production-routing-invalid として報告する。

TypeScriptビルドと58件、Python 47件が通過した。TrackからBusへのプリフェーダーセンドを持つ例で再読込とバイト保持を検証し、Busの自己循環と存在しない出力先を拒否した。配布物とStudio実製品の往復は今回未実行。

次工程ではProduction 0.7.0の automation と両SDKの評価器を確認した。channel/send は維持されるIDを対象にできるが、device・deviceControl・audioRegion はこの保存範囲の外にある。同じSend IDが複数チャンネルにあると評価器で対象があいまいになる。保存範囲を広げる際は、レーンの形状と一意な所有者を検査し、Score Tickを維持したまま再読込した候補で評価値を比較する。オートメーション付きの保存は未対応。

## 2026-11-28 — Note Splitterの確率とベロシティ偏差

Core 5.4.0のNote分割で明示的な確率0・1と相対ベロシティ偏差を両SDKが引き継ぐ。省略は維持する。中間の確率、元ベロシティがない偏差、いずれかの発音で端点が範囲外になる提案は拒否する。OSTFP 1.4でも同じScore書き込みを使用する。草案、API、マニュアル、回帰用の例を更新した。

次工程として、固定5.4.0のPortable DSP §13と固定例05を精査した。保持レンダーのソース区間が同じでも編集後の発音を表すとは限らないため、既存のCompanion拒否を根拠付きで明記し、両SDKで固定例03〜05の拒否を回帰検証した。次は参照付きProductionの中から、レンダー等に依存しない保存範囲を特定する。

TypeScriptビルドと58件、Python 47件が通過した。配布物の再構築とStudio実製品の往復は今回未実行。

## 2026-11-28 — Production Session付きOSTFPのNote Splitter保存

Core 5.4.0の直接Note分割を、Track・MasterルーティングのみのProduction Session 0.7.0を持つOSTFP 1.4にも適用できるようにした。両SDKで既存のCompanion検査と再束縛を共用し、Production内のScore参照とManifest内のScore・Production SHA-256を更新する。分割先には元Noteの明示的なリリースベロシティを引き継ぎ、省略も維持する。草案、API資料、開発者マニュアル、対応範囲を更新した。

TypeScriptビルドと対象13件、Python対象11件が通過した。再読込、素材バイトの維持、Production内のハッシュ以外の内容が同一であること、Studioホスト拡張付きProductionの拒否、リリースベロシティ0の継承を確認した。本工程で配布物検証とStudio実製品の往復は実行していない。次はNoteの確率とベロシティ偏差の意味を定め、参照付きProductionを別工程で扱う。

## 2026-11-28 — OSTFP 1.4のNote Splitter保存

両SDKに、CompanionなしのOSTFP 1.4で単体CoreのNote分割を適用する公開APIを追加した。元ZIPの識別子を照合し、ManifestのScoreハッシュを更新してローカル素材を維持する。TypeScriptビルドと対象13件、Python対象11件が通過した。分割後のScoreが単体Coreの保存結果と一致し、古いZIP識別子とCompanion文書付きの入力を拒否することを確認した。

オフライン配布検査では、npm配布物とPython wheelを隔離インストールした。両SDKが互いの分割済みOSTFPを再読み込みし、Scoreの完全バイトが一致した。次はルーティング専用Productionを付けた場合の再束縛とNote属性の継承規則を検討する。Studio製ツールとの実製品往復は未検証。

## 2026-11-28 — 単体CoreのNote Splitter保存候補

TypeScriptとPythonに単体Core 5.4.0の保存候補を生成するAPIを追加した。元ScoreのSHA-256と長さを照合し、指定Clipの選択Noteの範囲をScoreから求める。先頭発音に元IDを、追加発音に検査済みの新規IDを設定する。対象は依存のない基本的な直接Noteとし、対象Noteの偏差やScoreの歌詞・和声・Take Group・拡張などを伴う場合は対応外として扱う。

TypeScriptビルドと対象13件、Python対象11件が通過した。元Noteのピッチを維持し、選択Noteの置換箇所以外のバイトが一致することと、ベロシティ偏差付きNoteを拒否することを確認した。次は、この限定範囲をCompanionなしのOSTFP 1.4へ接続し、素材の保持と配布SDK間の往復を確認する。Studioとの実製品往復は未検証。

## 2026-11-28 — Note Splitterの改訂照合とID割り当て

TypeScript・Python SDKに、提案を選択時の改訂と照合し、最初の発音に元Note IDを残す確定候補の作成APIを追加した。追加発音にはホストが予約した新規IDを提案順に割り当てる。既存・予約済みIDとの衝突やID数の不一致を拒否する。空の発音一覧は確定候補から除外する。仕様とAPIリファレンスを更新した。

TypeScriptビルドと対象12件、Python対象10件が通過した。元IDの維持、古い改訂、既存・選択IDとの衝突、ID不足を確認した。次は単一Clipの安全に保存できる範囲を定め、属性と参照を保持できる保存経路を実装する。Scoreの書き込みと実製品との往復は今回の検証範囲外。

## 2026-11-28 — Note Splitterの発音提案契約

Studioの `NoteSplitPlan.h` と `SectionToolEdits.cpp` を参照し、生成済みの発音とホストが保持する元Note区間の照合をOSTF Tools草案に記載した。TypeScript・Pythonに最大65,536バイトのJSON提案を検査する公開APIを追加した。順序、重複、元Noteの範囲、ベロシティ、選択IDを検査し、空の発音一覧は変更なしとした。

TypeScriptビルドと対象12件、Python対象10件が通過した。共通例で発音間の空白と終端一致を受理し、選択外ID、重複区間、元区間の超過、範囲外ベロシティを拒否した。次は保存前の改訂照合、新規Note IDと既存参照の維持規則を詰める。発音の生成、Score書き込みとStudio製品の往復は今回の検証範囲外。

## 2026-11-28 — 非採用Compの出力NoteをOSTFPへ保存

両SDKで、明示したCompの出力Note編集をOSTFP 1.4のCompanionレビュー付き保存につないだ。元ZIPの識別子を照合して、最終ScoreからManifestと対応するルーティング専用Productionの参照を更新する。OSTF Tools草案とAPIリファレンスに掲載した。

TypeScriptビルドと全56件、Python全45件が通過した。非採用Compを編集した合成OSTFPを開き直し、単体保存の期待Scoreとの完全バイト一致、Productionの所定のハッシュ更新、古いZIP識別子の拒否を確認した。TypeScriptの初回試験でテスト変数の名前重複を修正し、全件を再実行した。次工程としてStudioの `NoteSplitPlan.h` と `SectionToolEdits.cpp` のNote Splitter境界を確認した。次は選択スナップショットと分割後の発音を受け渡す契約を進める。実製品の編集往復は未検証。

## 2026-11-28 — 非採用Compの出力NoteをCoreへ保存

両SDKに、ホストが指定したCompの出力Noteだけにベロシティ変更を適用する単体Core 5.4.0の公開APIを追加した。元Scoreの識別子を照合し、既存の一括保存経路で選択と変更前の値を検査する。SDK APIリファレンスとOSTF Tools草案に、採用状態を変えずに保存する契約を追加した。

TypeScriptビルドと対象11件、Python対象9件が通過した。合成例では非採用Compの出力Noteの値が60から74になり、変更した値以外のファイルバイトは一致した。再読み込み後の値を確認し、採用CompのNoteを非採用Compの編集対象として渡した場合は拒否した。次はOSTFP 1.4のCompanionレビュー付き保存に接続する。実製品との編集往復は未検証。

## 2026-11-28 — 明示指定したCompの出力Note所有者

Studioの `SectionToolEdits.cpp` では非採用Compの投影から候補を作り、編集時にもComp IDを渡す。両SDKに、指定Compの `outputClipIds` 内で選択Noteを解決し、Track・Clip・Note IDと元ベロシティを返すAPIを追加した。ソースNoteへの書き戻しは行わず、非採用Compも明示IDで読み取る。草案とAPIリファレンスを更新した。

TypeScriptビルドと対象11件、Python対象9件が通過した。合成例でソースNoteの誤指定を拒否した。StudioのCore 5.2.0試験例では、採用 `compA` の `n4` を `outA`、非採用 `compB` の `n6` を `outB` として両SDKが照合し、元値はいずれも95だった。次は保存対応版で、非採用Compを編集しても採用状態とソースNoteが保持されることを検証する。実製品との編集往復は未検証。

## 2026-11-28 — CompのソースNoteと出力Noteの明示リンク

両SDKに、Core 5.2.0／5.4.0の選択Compに宣言された `noteLinks` を取得する公開APIを追加した。既存の上限付き Take Group 検査でリンクの両端を照合し、リンクの宣言順を保持する。SDKはリンクを使って書き込み先を自動選択しない。OSTF Tools草案とAPIリファレンスを更新した。

TypeScriptビルドと対象11件、Pythonの対象9件が通過した。Studioの `03-midi-take-comp.ostf` の `compA` で `n1 → n4` と `n3 → n5`、`compB` で空の一覧を両SDKが返した。合成例で存在しない出力Noteへのリンクを拒否した。次はStudioの `SectionToolEdits.cpp` が非採用Compを投影して編集候補を作る経路と、実際の書き込み先を照合する。実製品の往復は未検証。

## 2026-11-28 — StudioのCore 5.2コンピング例を限定読み取り

Core 5.2.0のComp参照解決に、既存の上限付きTake Group検査を再利用した。Studioの `tests/fixtures/ostf52/03-midi-take-comp.ostf` で、両SDKが明示指定した `compA` の `[0,1920)`／`[1920,3840)` と、`compB` の `[0,3840)` を一致して解決した。後者は保存時の採用Compと異なる明示指定を検証した。旧版はこの読み取り経路に限定し、保存対象版は変更していない。

TypeScriptビルドと全56件、Python全45件が通過した。次はCompの出力NoteとソースNoteの対応を、Studioの編集準備と突き合わせる。現行Studio保存物の `globalTools` や実製品の編集往復は未検証。

## 2026-11-28 — CoreのComp選択と参照を検査して編集範囲を取得

TypeScriptとPythonに、Core 5.4.0のScoreバイトとホストが指定したTake Group・Comp IDから編集所有区間を返すAPIを追加した。既存の上限付きTake Group検査を再利用し、未解決のTake・Clip参照などを含む場合は編集範囲の作成を拒否する。契約をOSTF Tools草案とSDK APIリファレンスに掲載した。

TypeScriptビルドと対象11件、Pythonの対象9件が通過した。正しい二つのComp source区間と、存在しないClipを指す場合の拒否を合成Coreで確認した。Studioの `tests/fixtures/ostf52/03-midi-take-comp.ostf` はCore 5.2.0であり、今回の5.4.0経路の検証には使っていない。次は旧例との差を照合し、現行Studioが保存したCompまたは `globalTools` 入りの成果物を検証する。

## 2026-11-28 — Core Compの採用区間を編集所有者へ変換

StudioのScore Comp選択とCoreの `compRegions` を照合し、ホストが選択したCompのsource区間をTrack・Clip・Takeの所有区間へ変換するAPIを両SDKに追加した。共通試験例をComp Region形式に変更し、Section範囲、候補抽出、編集計画、Core/OSTFP再読み込みまでの経路に接続した。無音区間をまたぐ要求は編集先が未解決として拒否する。

TypeScriptビルドと対象11件、Pythonの対象9件が通過した。次は実Studioが保存したCoreから、選択CompとTake・Clipの参照を照合する。今回の区間は合成例で、Studio製品での往復と `globalTools` を含む現行保存例の検査は未実施。

## 2026-11-28 — Studio旧デモのProduction拡張読み取り

OSTFP 1.1.0／Core 5.1.0／Production 0.4.0専用の読み取り経路を両SDKに追加した。ZIP、Score・Productionのハッシュと版、ProductionのScore参照を検査し、結果を `legacy-production` として区別する。旧形式全体の検証と書き込みは今回の範囲外とした。

Studioの `examples/demo-songs/first-light-vector.ostfp` で両SDKが同じProduction SHA-256とStudioホスト拡張を報告した。実例に `globalTools` はなく、合成OSTFP 1.4の件数1とは別の結果として記録した。TypeScriptビルドと対象11件、Python対象9件が通過し、Productionのハッシュ不一致も拒否した。次は現行形式で `globalTools` を含むStudioの保存例と実コンピング情報を検証する。

## 2026-11-28 — Studio保存例の版確認とホスト拡張の照合ツール

Studio作業フォルダー内でManifestを読めたOSTFP 159件を調査した。OSTFP 1.4.0でStudioホスト拡張を含む例と、`globalTools` が非空の例は見つからなかった。たとえば `examples/demo-songs/first-light-vector.ostfp` は `org.ostf.studio` 版1.0の拡張を含むが、OSTFP 1.1.0／Core 5.1.0だった。

`tools/check_studio_host_extension.mjs` を追加し、TypeScript・Pythonで同じファイルを検査して拡張の有無、Productionの完全バイト識別子、ツール件数を照合できるようにした。合成OSTFP 1.4.0では件数1で一致し、上記のStudio例は両SDKで `SDK.UNSUPPORTED_FORMAT` になった。次は現行Studioから対象形式の保存例を得て、ホスト拡張とコンピングを検証する。実製品の往復は未検証。

## 2026-11-28 — AI開発ツール向けのDAW・OSTF Tools共通ガイド

GitHubの両言語のREADMEとSDK READMEから、`docs/AI_DEVELOPMENT_GUIDE.ja.md` にたどれるようにした。DAW本体、対応ホスト、ツールプラグインの開始手順を分け、CodexやClaude Codeなどに渡せる依頼例と適合確認を記載した。SDKとサンプルは現行リポジトリで共通管理する。正式配布物が揃った段階で、対応版の取得、インストール、Core・OSTFPの読み取り、VST3検証を実行した画面を追加する。今回は文書のリンク先を確認し、SDK動作の再検証と配布用画面の撮影は行っていない。

## 2026-11-28 — Studio Productionホスト拡張の読み取り

前回の `hostData` はStudio実装内の変数名だった。OSTFPに保存されるフィールドはProductionの `hostExtensions` で、Studioは `org.ostf.studio` の版 `1.0` に `data.globalTools` を格納する。両SDKに、名前空間と版からペイロードを取得し、Production文書とZIPの元バイトも返す読み取り専用APIを追加した。

TypeScriptビルドと対象11件、Pythonの対象9件が通過した。合成したStudio形式の `globalTools` を読み取り、元文書・ZIPの完全バイト、異なる版の未検出と、依存未確認の拡張を含むScale保存の拒否を確認した。次はStudio自身が保存した実例と実コンピング情報で照合する。プラグイン状態の再適用と実製品の保存往復は未検証。

## 2026-11-28 — ルーティング専用Productionを伴うScale追加保存

両SDKで、ベロシティ保存で検証済みのCompanion検査と再束縛をScale保存にも適用した。Track・Masterのみのルーティング専用Production 0.7.0では、ScoreのハッシュとManifestのProduction文書ハッシュを更新し、その他のProductionバイトと素材を保持する。SDK APIリファレンスとOSTF Tools草案を更新した。

TypeScriptビルドと全56件、Python全45件が通過した。合成Productionのバイトとハッシュを照合し、固定例03〜05では対象外のCompanionによる拒否を確認した。次工程として、Studioの `src/ui/OstfpPreview.cpp` で `globalTools` がProductionの名前空間付き `hostData[].data` に保存・復元されることを確認した。次はこのデータの保持を両SDKで検証する。実製品の保存往復は未検証。

## 2026-11-28 — 採用Takeの候補からOSTFP再読み込みまでの共通試験

`sdk/fixtures/tool-adopted-velocity-cases.json` にStudioの所有区間を模した試験例を追加した。Section範囲の解決、Clip内Tick 320からScore Tick 800への変換、採用Takeの選択、プレビューの所有者から直接Clipへの書き込み先対応を経て、両SDKでCore・OSTFPの一括保存を検査する。選択外Noteとパッケージ内の素材の保持も確認する。

TypeScriptビルドと全56件、Python全45件が通過した。次はStudioの実コンピング情報を試作APIへ対応付け、Scale保存でルーティング専用Productionを再束縛できる条件を精査する。今回の共通例は合成データで、Studio製品と第三者DAWの往復は未検証。

## 2026-11-28 — 採用Takeの提案をClip一括編集に変換

両SDKに、所有者付きの選択候補と提案をホストが指定した直接Clip書き込み先へ振り分けるAPIを追加した。同じ書き込み先の変更を一件のClip編集にまとめ、候補にないNote、元値の不一致、書き込み先の欠落、同じ宛先Noteの重複を拒否する。試作では書き込み先でも同じNote IDを要求し、既存のCore/OSTFP一括保存が実際の所有と元値を再照合する。

TypeScriptビルドと対象11件、Pythonの対象9件が通過した。異なるTakeの同じNote IDを異なるClipに振り分け、一方の宛先を省略した場合と両方を同じ宛先Noteに向けた場合を拒否した。次はStudioに近い採用Takeの実例を用い、候補解決から保存・再読み込みまでを一続きの適合試験にする。実製品との往復は未検証。

## 2026-11-28 — 採用Takeの所有区間と編集候補Noteの照合

両SDKで、採用区間をTrack・Clip・Takeの組に対応するNote一覧と照合し、始端順の編集候補を返すAPIを追加した。Note ID、発音開始Tick、変更前の値と計算用の値を既存の範囲解決APIで取得し、所有者と区間を結果に保持する。仕様とAPIリファレンスに組み込み手順を記載した。

TypeScriptビルドと対象11件、Pythonの対象9件が通過した。同じNote IDが別Takeにある場合も元値が混同されないこと、一覧の欠落や重複を拒否することを確認した。次は候補と書き込み可能な直接Clipの対応を検証し、Studioの採用Takeから一括保存候補まで接続する。実製品の編集往復は未検証。

## 2026-11-28 — 採用Takeをまたぐ編集範囲の分割

Studioの `src/ui/SectionToolEdits.cpp` が採用区間の切り替わりを扱う経路を参照した。ホストが渡したTrack・Clip・Takeの所有区間から、要求範囲を半開区間ごとに分割するAPIを両SDKに追加した。区間内の欠落・重複は診断を返す。OSTF Tools草案とAPIリファレンスに例を記載した。

TypeScriptビルドと対象11件、Pythonの対象9件が通過した。入力順に依存しない分割、両端の切り詰め、切替TickのNoteが次の区間にだけ入ること、欠落と重複の診断を確認した。次はStudioの採用Take情報からこの入力を作り、区間ごとのNote一覧を一括保存APIのClip所有者へ接続する。実製品のコンピング・保存往復は未検証。

## 2026-11-28 — Chord・Sectionのベロシティ編集範囲

固定Core 5.4.0の `$defs/chord`、`$defs/section` とStudioの `src/ui/SectionToolEdits.cpp` を参照した。両SDKでChord・SectionのIDからScore Tick範囲を解決し、任意の編集可能範囲と交差させる公開APIを追加した。OSTF Tools草案とSDK APIリファレンスに契約を記載した。

TypeScriptビルドと対象10件、Pythonの対象8件が通過した。Section全体、Chordとホスト範囲の交差、終端を含めないNote抽出、交差なし、重複IDを照合した。次工程の調査で、Studioは採用区間をまたぐ場合に複合ターゲットを返すことを確認した。次はこの範囲を明示的なTakeとClip所有者に対応付ける。実製品との往復は未検証。

## 2026-11-28 — 複数ClipのOSTFPベロシティ保存

両SDKにOSTFP 1.4一括保存APIを追加した。既存のCompanionレビューと元ZIP照合を通し、全Clipの変更を検証してから最終Scoreの識別子をManifestに反映する。ローカル素材を保持し、保存候補を再検査する。OSTF Tools草案とAPIリファレンスへ対応範囲を記載した。

TypeScriptビルドと全54件、Python全43件が通過した。2つのClipの変更を再オープンし、元の素材と期待するScoreの完全バイトを照合した。元ZIPの不一致と2つ目のClipの元値不一致を拒否した。次工程としてStudioの `src/ui/SectionToolEdits.cpp` を確認した。ChordはScore内のIDとstart/duration、Sectionは選択したSectionのTick範囲に対応する。複数の採用Take区間が交差する場合があるため、範囲解決と採用Takeの選択は別に検証する。実製品との往復は未検証。

## 2026-11-28 — 複数Clipのベロシティ編集候補

TypeScriptとPythonに、選択時のCore完全バイト識別子を照合し、複数のTrack/Clip所有者の直接Noteを一つの候補にまとめるAPIを追加した。各Clipは既存の明示選択・元値検証を通る。同じ所有者の重複や途中の失敗は、候補を返さず拒否する。OSTF Tools草案とAPIリファレンスを更新した。

TypeScriptビルドと対象9件、Pythonの対象7件が通過した。2つのClipの編集、変更済みScoreでの再試行、2つ目のClipの元値が異なる場合、同じClipの重複を照合した。Pythonの初回実行で未定義の戻り値型参照を検出し、型注釈の遅延評価で修正した。次はOSTFPの保存経路へ接続し、StudioのChord・Section区間と照合する。実製品でのUndoと複数Clip保存の往復は未検証。

## 2026-11-28 — Studio向けベロシティ編集範囲の解決

Studioの `src/ui/TrackTools.cpp` で使う発音開始TickとTake選択に合わせ、ホストが解決した半開のScore Tick区間と明示選択から、編集候補を返すAPIを両SDKに追加した。未設定の元値はnullで保持し、計算用の既定値は引数で指定する。仕様とAPIリファレンスを更新した。

TypeScriptビルドと対象8件、Pythonの対象6件が通過した。始端の受理、終端の除外、空の明示選択、別Takeの未知IDの拒否、元値nullと計算値96の分離を確認した。Chord・Section自体の区間解決はホストの責務とした。次は複数Clipへまたがる提案の一括確定と、Studio側の区間対応を検証する。実製品での編集往復は未検証。

## 2026-11-28 — OSTFP 1.4のScale追加保存

両SDKに、元ZIPの識別子を照合してScaleを追加し、ManifestのScore SHA-256を更新する公開APIを追加した。既存の再梱包・再検査経路を利用し、ローカル素材を保持した。Companion文書を持つ入力は、依存の更新規約を策定するまで拒否する。外部素材、Manifestのメタデータ・拡張にも既存のScore編集制限を適用する。

TypeScriptビルドと全52件、Python全41件が通過した。再オープンしたScoreと素材の完全バイト、古いZIP識別子の拒否とルーティング専用Productionを伴う入力の拒否を確認した。次工程としてStudioの `src/ui/TrackTools.cpp` を調査し、発音開始Tick、編集中のTake、プロジェクトと改訂の扱いを開発計画へ追記した。Studioの計算用の既定値96と、元値の未設定を保持する共通APIの照合を進める。実製品の往復は未検証。

## 2026-11-28 — 利用先優先のAPI順序とCoreへのScale保存

Studioのコミット `d6cb481` と作業ツリーを調査した。Scale同期とNote・Chord・Section・Take別ベロシティ編集を先行対象とし、ノート分割、グローバル・オーディオスコープ、OSTFP内のグローバルツール状態は実装中のAPI候補としてM6開発計画に記録した。利用先の実装済み・実装中の操作を先に進める。

TypeScriptとPythonに単体CoreのScale保存APIを追加した。元ScoreのSHA-256と長さを確認し、`harmony.scales` への挿入箇所以外のバイトを保持する。PythonではJSON数値の内部表現を整数へ正規化し、追加するScaleのバイト列を両SDKで揃えた。TypeScriptビルドと全52件、Python全41件が通過した。次はOSTFPのScale保存、Studioが利用するベロシティ対象範囲、実装中のツール状態との照合を進める。Studio製品との往復は未検証。

## 2026-11-28 — Scale追加提案の改訂・競合検査

TypeScriptとPythonに、ホストが保持する改訂と現在のScale配置一覧を使って追加候補を検査する公開APIを追加した。既存IDとの衝突と、追加を含む区間重複を拒否する。既存Scale同士の関係は変更しない。OSTF Tools草案とSDK APIリファレンスに、確定時の改訂確認も記載した。

TypeScriptビルドと対象7件、Pythonの対象5件が通過した。接する区間は受理し、1 tickの重複、ID衝突、改訂の不一致を拒否した。次はCoreの元バイトを保持する保存経路と、保存時の改訂ガードを実装する。Scaleの実ファイルへの適用とVST3経由の製品往復は未検証。

## 2026-11-28 — Scale Editorの和声範囲と追加提案

固定Core 5.4.0の `schema/ostf-5.4.0.schema.json` の `$defs/scale` と `spelledPitchClass` を参照した。書き込み可能な半開Tick区間と、その区間に重なる和声文脈をホストが渡す試作契約をOSTF Tools草案に記載した。TypeScriptとPythonの公開APIで、標準Scaleの必須項目だけを持つ追加配列の形式と範囲を検査する。Coreの継承スキーマは変更していない。

TypeScriptビルドと対象7件、Pythonの対象5件が通過した。区間終端に一致するScaleを受理し、1 tickの範囲超過、主音の間隔0を含まない配列、重複IDを拒否した。次は、現在の改訂・既存Scaleや参照との競合をホスト側で照合し、追加を確定する経路を実装する。置換・削除、個別targets、VST3経由のScale提案、実製品の編集往復は未実装または未検証。

## 2026-11-28 — ベロシティ提案を取得するVST3試作ABI

OSTF Tools草案に改訂1の提案用IID、選択スナップショットのJSON、ホスト所有の出力バッファ規則を追加した。C++ SDKの `readVelocityProposal` と匿名Windows VST3を実装した。最小ホストでは想定する選択で2件の提案を取得し、別の選択では `kResultFalse` を確認した。

LLVM-MinGWで匿名モジュールとホストを再構築した。オフライン配布検査は終了コード0で、両SDKがネイティブVST3から得た提案を検査し、保存したOSTFとOSTFPを相互に再読み込みしてScoreの完全バイトを照合できた。実製品Velocity Shaperでの接続、DAWのUndo、Scale Editorの提案契約および実製品往復は残作業。

## 2026-11-28 — ベロシティ提案の試作JSON契約

OSTF Tools草案に、Note ID・変更前の値・変更後の値を持つ、最大65,536バイトの変更配列を定めた。TypeScriptとPythonに公開デコーダーを追加した。重複するNote IDやツールが追加した改訂情報を拒否し、ホストが保持する選択と改訂は既存の確定経路で照合する。SDK APIリファレンスに使用例を記載した。

TypeScriptのビルドと全51件、Pythonの全40件が通過した。匿名Windows VST3を指定したオフライン配布検査でも、両SDKがJSON提案をデコードし、OSTFとOSTFPを相互に再読み込みできた。次はこのデータ契約を運ぶVST3の編集インターフェースと、対応Studioビルドでの編集往復を検証する。

## 2026-11-28 — Windows VST3プローブのロード・初期化診断

`sdk/cpp/tests/tools_vst3_loader_win.cpp` のロード、初期化、終了処理を明示的な呼び出しに置き換えた。従来はアサーション無効時にこれらの処理が省略され得た。ロードやライフサイクルの失敗を非対応プラグインの結果と区別し、OSTF Tools草案とC++ SDK READMEに記載した。

LLVM-MinGWとJUCE 9.0.5同梱のVST3ヘッダーで `NDEBUG` ビルドを行った。匿名モジュールは対応1件・通常1件で成功し、存在しないモジュールはWindowsエラー126と終了値4を返した。既存のStudio製Scale EditorとVelocity Shaperはロードできたが、共通IID照会で引き続き `tresult 1` を返した。次の実製品検証には共通IIDを公開するStudioビルドが必要となる。編集提案のVST3経由の受け渡しは未検証。

## 2026-11-28 — 配布SDK間のベロシティ編集往復

`tools/check_installed_sdk_clis.mjs` で、インストール済みのPython SDKにも同じScore、OSTFP 1.4、試験用提案を渡し、両形式を保存した。TypeScriptとPythonで相互に相手の出力を開き、Scoreの完全バイトが期待値に一致することを確認した。OSTFP保存時は両SDKで保存前照会の識別情報を使用した。

匿名Windows VST3プローブを指定したオフライン配布検証は終了コード0だった。能力交渉と既存の配布CLI検査も通過した。試験範囲をOSTF Tools草案とC++ SDK READMEに追記した。次はStudio製ツールで共通IIDの応答を確認する。実製品が提出する提案、スケール編集、第三者DAWとの往復は未検証。

## 2026-11-28 — 匿名VST3の操作交渉からホスト側保存まで

`tools/check_installed_sdk_clis.mjs` に、匿名Windows VST3の記述子で能力交渉した後、共通のベロシティ編集提案をTypeScriptホストから適用する検査を追加した。OSTF単体とOSTFP 1.4を保存し、再オープンしたScoreが両方とも期待した完全バイトに一致した。OSTFPでは保存前照会の識別情報を保存APIに渡した。OSTF Tools草案とC++ SDK READMEに、ホストが試験用提案を供給することを記載した。

匿名プローブを指定したオフライン配布検証が通過した。両SDKで能力交渉と既存CLIを検証し、保存往復はTypeScriptのインストール環境で実行した。実製品ツールがVST3経由で提案を提出する経路、スケール編集、およびStudioとの往復は未検証。次は共通IIDを公開するStudioビルドで発見を確認する。

## 2026-11-28 — インストール済みSDKでのVST3能力交渉

`tools/check_installed_sdk_clis.mjs` に、Windowsの匿名VST3プローブが返した記述子を両SDKへ渡す配布検査を追加した。npm配布物とwheelをオフラインで再構築して隔離インストールし、両SDKで改訂1の選択ノート向けベロシティ操作の合意と、`edit-transaction` がない場合の非適格を確認した。既存の配布CLI検査も通過した。再実行方法をC++ SDK READMEに記載した。

Studio側の調査では現行ソースに共通IIDの公開を確認できなかった。この工程はOSTFリポジトリ内で実施した。次はStudio側で共通IIDを公開するビルドを用意し、操作交渉と編集往復を確認する。

## 2026-11-28 — VST3能力記述子のSDK検証

TypeScriptとPythonに、発見で受け取った能力記述子をUTF-8 JSONとしてデコードし、65,536バイト上限、改訂と操作・対象・必須機能の型を検査する公開APIを追加した。既存の能力交渉に検査済みデータを渡せる。OSTF Tools草案とSDK APIリファレンスに契約を記載した。

TypeScriptビルドと対象6件、Python 3.13.9の対象4件が通過した。Windowsの匿名VST3プローブが出力した記述子をTypeScriptで検証し、改訂1の選択ノート向けベロシティ編集を交渉できた。実製品の共通IID実装、再ビルドおよび編集往復は未確認。次はStudio側の対応ビルドで同じ経路を検証する。

## 2026-11-28 — VST3プラグイン側の記述子応答

C++ SDKに `writeToolDescription` を追加し、共通IIDで取得したインターフェースから能力記述子を返す手順を、OSTF Tools草案と `sdk/cpp/README.md` に記載した。必要サイズの照会、容量不足時の無書き込み、正確な長さのコピー、引数・サイズの拒否をインプロセス試験で確認した。LLVM-MinGWとJUCE 9.0.5同梱ヘッダーで匿名VST3を再構築し、Windowsホストがツール1件と通常コンポーネント1件を識別した。

次は別リポジトリのStudio製VST3コンポーネントで共通IIDと記述子応答を接続する。今回の試験は匿名モジュールを対象とし、Studio製品の再ビルド、操作交渉、編集往復は未実施。

## 2026-11-28 — VST3発見診断の段階別表示

`sdk/cpp/include/ostf/tools_vst3_draft.hpp` とWindowsプローブで、IID照会、記述子のサイズ取得、コピーを区別できるようにした。IID照会時の `kNoInterface` は通常の非対応とし、記述子取得中に同じ値が返る場合は取得エラーとする。この扱いをOSTF Tools草案に記録した。

LLVM-MinGWとJUCE 9.0.5同梱VST3ヘッダーでC++インプロセス試験とWindowsプローブをビルドした。インプロセス試験と匿名の実ロード試験は通過した。既存のWindows版Scale EditorとVelocity Shaperは、両方とも記述子取得の前の `queryInterface` で `tresult 1` を返した。Studioの現行ソースではScale Editorの既存ProjectScales用IIDが確認できた。次はStudio側のVST3アダプターに共通IIDを公開する経路を用意し、対応ビルドで操作交渉と編集往復を検証する。

## 2026-11-28 — Windows版StudioツールのIID照会

`sdk/cpp/tests/tools_vst3_loader_win.cpp` を改修し、VST3ファクトリのオーディオクラスを列挙して共通IIDを照会できるようにした。`--fixture` では試験用のツール1件と通常コンポーネント1件を引き続き要求する。Studio側の既存LLVM-MinGWとJUCE 9.0.5同梱VST3ヘッダーでビルドし、試験用モジュールが通過した。

ローカルのWindows版Scale EditorとVelocity Shaperはどちらもファクトリからオーディオクラスを生成できた。共通IIDで記述子を取得する処理は両方で `tresult 1` を返し、ツールとして検出できなかった。次はStudio側コンポーネントが草案のIIDを公開する経路を照合し、対応ビルドで操作交渉と編集往復を確認する。実製品編集は未検証。

## 2026-11-28 — Deflate圧縮した履歴スナップショット

`tools/check_native_draft_schemas.mjs` に、Python標準ライブラリでScoreだけをDeflate圧縮したOSTFP 2.0.0-draft.1の履歴例を追加した。両SDKで圧縮済みZIPの完全バイトと識別子を復元し、ZIP全体、展開後の合計、メンバー数の各上限で、等値の受理と1単位不足時の拒否を確認した。生成スキーマ、Ajv 2020、Python 3.13.9を指定した共通検証は終了コード0だった。D6-103に圧縮時の数え方を記載した。

次工程の調査で、Studio側にWindows版Scale EditorとVelocity ShaperのVST3バンドルがあることを確認した。現行の最小ホストは試験用の2クラス構成を固定で要求する。実製品バンドルのクラスを列挙して共通IIDを照会できるようにしてから、発見と編集往復を検証する。実製品バンドルのロードと編集往復は未実施。

## 2026-11-28 — 試作履歴スナップショットのZIP上限

`tools/check_native_draft_schemas.mjs` に、試作OSTFP 2.0.0-draft.1の履歴スナップショットを対象とした上限試験を追加した。外側の制限値を固定し、両SDKで内側ZIPの全体バイト数、展開後の合計バイト数、メンバー数の実測値を上限に指定すると復元できた。それぞれの上限だけを1下げると `SDK.RESOURCE_LIMIT` になった。D6-103とSDK APIリファレンスに境界条件を記載した。

生成スキーマ、Ajv 2020、Python 3.13.9を指定した共通検証は終了コード0だった。今回の履歴ZIPはstoredの試験例で、次は圧縮メンバーを含む履歴に同じ条件を適用する。実製品DAWとStudio製ツールの往復は未検証。

## 2026-11-28 — 履歴スナップショット復元の拒否条件

`tools/check_native_draft_schemas.mjs` の両SDK共通検証で、単体Core、OSTFP 1.4.0と宣言した履歴、試作版と宣言して実際は基準版ZIPを含む履歴を、スナップショット復元APIが `SDK.UNSUPPORTED_FORMAT` で拒否することを確認した。対応済みの試作ZIPは完全バイトで復元でき、対象外の履歴も外側のパッケージを開いた段階で保持できる。D6-103とSDK APIリファレンスを更新した。

生成スキーマ、Ajv 2020、Python 3.13.9を指定した共通検証は終了コード0だった。次は試作スナップショット復元のZIP上限を境界値で照合する。実製品DAWとStudio製ツールの往復検証は未実施。

## 2026-11-28 — D6-103履歴復元の形式・版対応表

`spec/6.0/DECISIONS.md` に、固定OSTFP 1.4.0の移行元とOSTFP 2.0.0-draft.1のスナップショットの復元経路を記録した。`tools/check_native_draft_schemas.mjs` に、同じ試作ZIPを両SDKのスナップショットAPIで完全バイト復元し、移行元用APIでは拒否する事例を追加した。生成スキーマ、Ajv 2020、Python 3.13.9を指定した共通検証は終了コード0だった。

次はスナップショットAPIに対する種別違いと版違いの拒否例を直接検証する。実製品DAWとStudio製ツールでの往復は未検証。

## 2026-11-28 — SDK配布物の保存前照会とD6-103履歴照合

`tools/check_sdk_distribution.mjs` でnpmとwheelを再構築し、隔離環境にオフラインでインストールした。Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、setuptools 77.0.3を使用した。両SDKの公開APIで、同じOSTFP 1.4から同一のSHA-256・長さと空のレビュー結果を取得した。Validator、PCM監査、抽出、移行、Render監査、復元および既存出力の保護も配布CLIで通過した。初回は既存ビルド依存の読み取り制限、次は追加テストのPython上限引数の順序で失敗した。アクセスを承認済みの実行に切り替え、上限はキーワード引数に修正して再実行した。

`sdk/API_REFERENCE.md` とStudio連携仕様に保存前照会の使用例とホストによる書き込み時の改訂確認を記載した。D6-103は、外側の履歴識別子の検査と、復元時の内側ZIPの独立した形式・版・上限検査を明文化した。次は復元経路ごとの対応版と適合テストの対応表を詰める。実製品DAWとStudio製ツールの往復検証は未実施。

## 2026-11-28 — OSTFPベロシティ編集の保存前照会

`spec/6.0/OSTF_TOOLS_DRAFT.ja.md` と `sdk/API_REFERENCE.md` にOSTFP 1.4の保存前照会を追加した。TypeScriptの `inspectOstfpVelocityEditScope` とPythonの `inspect_ostfp_velocity_edit_scope` は、保存と共通のCompanion判定を使い、アーカイブ識別情報、Manifest全体の再確認フラグ、文書ごとの理由を返す。保存時には対象選択と変更前の値を再検証する。

TypeScriptのビルドと全50件、Pythonの全39件が通過した。ルーティング専用の合成例と固定5.4.0例03〜05のレビューを照合した。`spec/6.0/STUDIO_INTEROPERABILITY.ja.md` にホスト側の使用手順を追加した。次はインストール済み配布物からの公開API確認とD6-103の履歴資料の照合を進める。実製品DAWとStudio製ツールの往復検証は未実施。

## 2026-11-28 — OSTFPベロシティ編集を阻む文書の診断

固定5.4.0の例03・04・05と `docs/PACKAGE_AND_MIGRATION.md` のRenderer代替の規則を参照した。両SDKの保存APIが `SDK.UNSUPPORTED_FORMAT` とともに、確認が必要な文書・役割・理由をManifest順に返すようにした。例03のExpression、例04のデバイス・Audio Region・DSP、例05の保持レンダー代替と補足文書を共通ベクトルで照合した。

TypeScript 5.9.3のビルドと対象5件、Python 3.13.9の対象3件が通過した。対応済みのルーティング専用Productionは従来どおり保存できることも確認した。配布物の再構築、既存レンダーの再発行・再レンダリング、実製品VST3の検証は未実施。

次は診断を保存前の読み取り専用照会で取得できるか検討し、Studioで説明と確定操作を分離できるようにする。

## 2026-11-28 — OSTFPベロシティ編集でルーティング専用Productionを再束縛

固定5.4.0のProduction 0.7.0のScore参照を確認した。両SDKのOSTFP 1.4編集経路で、TrackとMasterのみ、デバイス・センドや他のCompanionを持たないProductionに対応した。変更後のScore SHA-256をProductionに反映し、変更したProductionのSHA-256をManifestに更新する。素材は同一バイトを保持する。

同じ構成の合成例でProductionのScore pin以外のバイトと素材を保持することを両SDKで確認した。固定例03・04・05ではExpression、Portable DSP、保持Renderer代替を伴う構成を拒否した。例04・05は試験の展開上限を固定例に合わせて再実行した。TypeScript 5.9.3のビルドと全50件、Python 3.13.9の全39件が通過した。次はProductionの実行時デバイスと既存レンダー、ExpressionとDSPについて、更新の可否と必要な証拠を明確にする。

## 2026-11-28 — トップREADMEを英語・日本語で提供

既定表示のREADMEを英語化し、日本語版 `README.ja.md` と相互にリンクした。既存の支援先とGitHub Issuesへ進めるリポジトリ内のSVGボタンを両ページの冒頭に配置した。

## 2026-11-28 — GitHubトップREADMEを規格開発の案内に更新

OSTF 6.0の策定中であることと、API・SDKの並行開発をREADMEに記載した。現行の規格草案、SDK資料、Studio連携資料への導線を整備し、OSTF Studioと同じBuy Me a Coffeeの支援先と、OSTFリポジトリの公開Issuesへの問い合わせリンクを掲載した。

## 2026-11-28 — CompanionのないOSTFP 1.4へ選択ベロシティを保存

両SDKで既存のパッケージ編集経路を使い、CompanionのないOSTFP 1.4の選択Clip Noteにベロシティ変更を書き出すAPIを追加した。元ZIPの識別子、対象Noteの元値、出力のScore SHA-256を照合し、素材の実バイトを保持する。出力ZIPを読み直して返す。元ZIPの識別子が古い場合と、再束縛条件が未確定のCompanionを持つ場合を拒否する。

共通Core例からパッケージを組み立て、編集済みScoreの期待値、ManifestのScore pin、素材、古い原本の拒否を両SDKで確認した。固定例03でCompanionの拒否を確認した。TypeScript 5.9.3のビルドと全50件、Python 3.13.9の全39件が通過した。実製品VST3、OSTFP 6.0試作、配布物の再構築は未実施。

次はProduction、Expression、Portable DSPのどの条件で演奏の変更が依存データに影響するか、固定例ごとに整理する。D6-103の履歴再発行の証拠整理も継続する。

## 2026-11-28 — 単体Coreベロシティ編集をPythonに実装

Pythonにも、選択された直下Clip Noteの元値・ベロシティ範囲・deviationの終点を照合し、対象トークンだけを更新する公開APIを追加した。TypeScriptとPythonで共通の入力・期待出力を使い、5.4.0と6.0試作の完全バイト、5.4.0のファイル保存と再読み込み、古い元値での再適用拒否を確認した。未選択Noteの指数表記を保存する。Node 24.19.0のTypeScript対象4件とPython 3.13.9の全38件が通過した。

OSTFPの保存ではScoreからアクティブ文書へ依存pinを再照合する条件を草案に記録した。次は既存のパッケージ編集処理を参照し、対応できるCompanion構成から確定と再束縛を検証する。TakeGroup、実製品VST3、Studio実機と配布物の再構築は今回未実施。

## 2026-11-28 — 選択ベロシティを単体Coreに保存して読み戻す

Studio固有メタデータを使わないCore例を用い、TypeScriptに直下Clip Noteのベロシティを書き出す処理を追加した。対象Track・Clip・Noteと元値を照合する。指定済みの値はトークンの置換、未指定の値は標準フィールドの挿入で更新し、未選択ノートの指数表記を含む他のバイトは保持する。

TypeScript 5.9.3のビルドと全49件が通過した。固定5.4.0の出力を一時ファイルへ保存して読み戻し、試作Coreの出力も比較した。元値の古い再適用を拒否した。Pythonの対応、実製品VST3、第三者DAW実機、TakeGroup・OSTFPの保存、配布物の再構築は未実施。

次はPythonでも同じCore編集結果を生成する経路と、OSTFPでScore変更時に依存pinを照合する条件を整理する。D6-103の履歴再発行も残っている。

## 2026-11-28 — Windowsの最小ホストで試験用VST3を実ロード

StudioをリンクしないC++の試験モジュールとWindowsローダーを追加した。Clang 23.1.6とJUCE 9.0.5に同梱されたSteinbergヘッダーで別々に静的リンクし、ローダーからWindowsモジュールを開いて `GetPluginFactory` を呼んだ。ファクトリーの2クラスを生成し、共通IIDに対応する1クラスから候補宣言を取得し、通常クラスを除外した。参照解放・アンロードまで通過した。

試作の発見ABIの確認であり、DAWのバンドル検索、演奏バス、VST3経由の編集・Undo、実製品の動作、配布物の再構築は未実施。次は第三者Scoreの標準Coreへの編集確定・保存往復を独立した入力で検証する。D6-103の履歴再発行の証拠整理も残っている。

## 2026-11-28 — OSTF ToolsのVST3発見ABIをC++で試作

`sdk/cpp/include/ostf/tools_vst3_draft.hpp` に試作IID、`FUnknown` の呼出規約に従う発見インターフェース、上限付きのホスト側読み取り処理を実装した。UTF-8能力宣言の上限、バッファの所有、サイズ照会、容量不足時の扱いを草案にも記載した。

Clang 23.1.6とJUCE 9.0.5に同梱されたSteinbergヘッダーで、Studio本体をリンクせずC++17の試験をビルド・実行した。成功時のコピー、長さの不一致、65536バイト超過、未対応IID、参照解放を確認した。初回の動的リンクでは実行時DLLが不足したため、静的リンクで再実行した。VST3モジュールの実ロード、実製品の編集確定、配布物の再構築は未実施。

次は試験用VST3モジュールと最小ホスト間の発見、それから第三者作成Scoreの編集・保存往復を確認する。D6-103の履歴再発行の証拠整理も残っている。

## 2026-11-28 — OSTF Toolsの能力交渉を両SDKで照合

Pythonの公開入口に能力交渉と試作IIDを追加した。TypeScript側は同じ操作IDを一度返すよう変更し、草案とStudio連携仕様を更新した。最大共通リビジョン、対象範囲、ホストの必要機能、重複操作ID、共通版の欠落を共通JSONの6ケースで照合した。TypeScript 5.9.3の正式ビルドと対象3件、Python 3.13.9の対象1件が通過した。ネイティブVST3、Pythonの編集トランザクション、配布物の再構築は未実施。

次はC++の発見ABIと、第三者作成Scoreの編集結果の保存往復を進める。D6-103の履歴再発行の証拠整理も残っている。

## 2026-11-28 — Studio向け連携仕様と対応状況を公開ブランチに収録

`spec/6.0/STUDIO_INTEROPERABILITY.ja.md` を追加した。固定5.4と6.0試作の識別、SDK版、操作別の実装・検証範囲、Studio側が使用コミットと実際の結果を記録する書式をまとめた。Studio統合方針から参照できる。SDK実装とStudio側のソースは変更していない。

## 2026-11-28 — OSTF Toolsの選択ベロシティ編集を参照実装

固定5.4.0の `SDK_CONTRACT.md` の提案・確定とCoreのvelocity・velocityDeviationを参照し、TypeScriptに1 Takeを扱うインメモリホストを追加した。ホスト所有の選択、基準改訂、元値、保持するdeviationの終点を検査して保留し、確定時に再度改訂を照合する。1回のUndoで確定バッチを戻す。

TypeScript 5.9.3でビルドし、能力選択と編集の対象テスト2件が通過した。未選択ノート、別ホスト、競合、無効な終点、取消済み・消費済みハンドルを拒否した。ネイティブVST3、Python、永続化、Scale編集、実製品の往復は未検証。

次はC++の発見ABIとPythonの共通契約実装、および第三者Scoreを使った保存往復を進める。D6-103の履歴再発行の証拠整理も残っている。

## 2026-11-28 — 第三者DAWとStudio製ツールの受け入れ条件

第三者DAWが新規作成したOSTF・OSTFPで、Studio本体を介さず実製品のScale EditorとVelocity Shaperを直接使用する試験をM6に追加した。曲の作成元やStudio固有メタデータに依存しない。コードから確定したスケールをStudioで読み戻す試験、ベロシティ確定とUndo、OSTFPのツール構成の再オープンを定義した。実製品と無名のネイティブVST3の試験は未検証。今回の変更は仕様と受け入れ条件であり、動作確認済みなのは既存TypeScriptモックの能力選択まで。

## 2026-11-28 — OSTF Toolsの任意契約をM6へ追加

Studio側の `docs/OSTF_TOOLS.ja.md` を照合し、`spec/6.0/OSTF_TOOLS_DRAFT.ja.md` に能力交渉、VST3共通IIDの試作、選択編集と演奏処理、ホストの確定・Undo、Production Sessionの保存方針を記載した。固定5.4.0のSDK契約にある提案と確定の境界を使用する。TypeScript参照実装に試作IIDと能力選択を追加し、Studio非依存のモックホストでIID照会、版・操作・対象・必須機能の選択、未対応クラスの除外を検証した。TypeScriptのビルドと対象テスト1件が通過した。

次は編集トランザクションを共通契約に接続し、VST3のC++ ABIヘッダー、実バイナリの最小ホスト試験、Pythonでの対応範囲を段階的に整備する。ネイティブVST3での発見・確定・Undoは未実装、未検証。D6-103のGeneration・Reproducibility再発行の証拠整理は継続項目として残す。

## 2026-11-28 — 履歴ZIPを明示的に開く際の形式・版検査

例03からの移行結果に、識別子が実バイトと一致する非ZIP、宣言版と内部版が異なるZIP、復元対象外の版として宣言したZIPをそれぞれ格納した。両SDKは外側のパッケージを読み込み、アクティブ状態の5.4投影で省略した履歴IDを報告した。明示的な原本復元ではそれぞれ `SDK.INVALID_PACKAGE_HEADER`、`SDK.INVALID_MANIFEST`、`SDK.UNSUPPORTED_FORMAT` を返した。

Node 24.19.0、Python 3.13.9、Ajv 8.17.1の共通検査を実行した。SDK本体と配布物に変更はない。次はD6-103の残作業から、履歴へ退避したGeneration・Reproducibilityをアクティブ状態へ再発行できる条件を、利用可能な固定例と対応付ける。

## 2026-11-28 — 履歴ZIPの独立した上限と原本復元・投影を照合

固定5.4.0例03の移行結果でManifestの題名だけを変更し、同じOSTFPを両SDKに渡した。復元結果は固定例03と完全バイトで一致した。5.4への投影は現在の題名を保持し、出力Manifestから履歴と移行参照を外して、対象の履歴IDを報告した。外側の上限を維持したまま、履歴ZIPのアーカイブ長・展開長・メンバー数の各上限を個別に下げると、両SDKとも復元を `SDK.RESOURCE_LIMIT` で拒否した。

Node 24.19.0、Python 3.13.9、Ajv 8.17.1の共通検査を実行した。SDK本体と配布物に変更はない。次は、ハッシュと長さが正しい履歴メンバーでも、入れ子の形式や版の検証が必要となる操作を比較する。

## 2026-11-28 — D6-103の継承・所有・履歴・投影の対応付け

固定5.4.0の `docs/PACKAGE_AND_MIGRATION.md`、試作Manifestの差分台帳、既存の移行・投影・原本復元の実測をD6-103に対応付けた。Core単体を履歴に保存する例、そのIDを移行元に誤指定する例、履歴とアクティブ名がケースフォールド後に衝突する例を共通検査に追加した。Ajv 8.17.1は3件とも構造を受理した。Node 24.19.0とPython 3.13.9の両SDKはCore履歴を受理し、後者2件を `SDK.INVALID_MANIFEST` で拒否した。SDK本体と配布物の変更はない。

次は履歴内のZIPを開く際の独立した上限と、原本の復元・現在状態の投影を混同しない検査を共通入力で確認する。

## 2026-11-28 — 十進時間比較の対応版と正式採用条件

D6-104とSDKリファレンスに、対応版、数値の解釈、既存Generation Exchange 1.1との互換性を記録した。両SDKの公開試作APIは固定5.4.0と `6.0.0-draft.1` のScoreを扱い、別形式や未確定の正式版文字列 `6.0.0` は `SDK.UNSUPPORTED_FORMAT` で拒否する。正式版識別子が確定した時点で対応する検査例を追加する。

両SDKの共通検査で2つの対応版の受理と、別形式・未対応版の拒否を確認した。TypeScriptのビルドと45件、Pythonの36件、Ajv 8.17.1を含む共通検査が通過した。配布物の再構築は未実施。

次はD6-103の採用判断に向け、試作Manifestの履歴とアクティブな文書の責務、5.4への投影条件、検証済みの証拠を整理する。

## 2026-11-28 — 十進Visit時間比較の公開試作API

`compareDraftVisitDurationLimit` と `compare_draft_visit_duration_limit` をパッケージの公開入口に追加した。Scoreと選択済みOfferの原本、文書ごとのバイト上限、有限Visit・範囲を指定する。D6-104とSDK APIリファレンスに呼び出し例と診断を記載した。既存の固定Generation Exchange 1.1の相関・時間判定は従来どおり。

Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、Ajv 8.17.1で、TypeScriptのビルドと45件、Pythonの36件、共通検査が通過した。同じ十進境界入力で試作と既存照合の判定差を確認し、公開入口の文書サイズ上限と上限フィールド欠落も検査した。

setuptools 77.0.3でPython wheelを、固定TypeScriptでnpm配布物を再構築し、隔離環境へオフラインでインストールした。両配布物の公開十進APIで0.96秒ちょうどの判定が通り、既存の配布CLI検査も成功した。配布物の識別情報はローカルの `artifacts/sdk-distribution-wB0YGq/verification.json` にある。

次はD6-104の十進比較について、公開試作の対応範囲と正式版で継承する互換性条件を整理する。

## 2026-11-28 — 厳密なVisit分割のテンポ境界と件数上限

固定5.4.0の区間切替時のテンポ再評価に沿い、十進時間比較のVisit経路に6つの共通入力を追加した。複数テンポの実時間0.97秒と上限直下、後半区間の開始テンポ欠落、最初のテンポ指定と同時に始まる部分範囲、128区間と129区間の境界について両SDKの判定が一致した。TypeScriptは選択範囲に最初に適用されるテンポを二分探索するよう改善した。

TypeScriptのビルドと45件のテスト、Pythonの36件、Ajvを含む共通検査が通過した。既存の公開Offer照合への接続と配布物の再構築は未実施。

次は試作SDKで十進比較を明示的に選択する契約を策定し、既存の固定1.1 APIと区別できる呼び出し経路を実装する。

## 2026-11-28 — Visitとテンポマップを十進時間比較に接続

両SDKの内部試作で、ScoreのJSON検査を一度行い、元数値トークンの読み取りを再利用するようにした。固定5.4.0の有限VisitとGeneration 1.1の半開区間の規則に沿い、単一Visit内のPerformance Tick範囲からソース区間を選び、テンポ境界ごとに分割して厳密積算へ渡す処理を実装した。

両SDKの共通入力で、Visit全体の1.21秒、上限直下、部分範囲の0.605秒、Visit境界をまたぐ入力の拒否を確認した。TypeScriptの正式ビルドとAjvを含む共通検査を実行した。言語別の全テスト、配布物の再構築、公開Offer APIとの接続は未実施。

次はVisit内のテンポ変更、開始テンポの欠落、分割後の区間数超過をこの経路で個別に検証する。

## 2026-11-28 — 複数テンポ区間の厳密な時間積算

両SDKのD6-104試作を、選択済みの複数テンポ区間の時間積算に拡張した。最大128区間とし、既約の累計分子・分母と最終比較の交差積を2048ビットに制限した。共通入力で1.21秒の上限ちょうど、上限直下、累計の数値上限超過、区間数超過を検証した。TypeScriptの正式ビルドとAjvを含む共通検査を実行した。公開Offer APIの挙動と配布物は変更しておらず、言語別の全テストはこの工程では未実施。

次は複数回のJSON検査をまとめ、選択済み区間を一般のVisitとテンポマップから導く処理との接続を検討する。

## 2026-11-28 — 単一テンポ区間の厳密な時間比較

D6-104の試作として、TypeScriptとPythonのGeneration Exchange内部に、選択済みの単一テンポ区間の実時間を元のJSON数値から整数比で比較する処理を追加した。2048ビットを超える比較は `SDK.NUMBER_RANGE` を返す。既存の公開Offer比較は引き続き従来の数値解釈を使う。

固定Generation 1.1に基づく6入力で、両SDKの試作結果が独立した十進有理数演算と一致した。過大な交差積に対する両SDK共通の拒否例も通過した。TypeScript 5.9.3のビルドと45件、Python 3.13.9の36件、およびAjv 8.17.1を含む共通検査が通過した。配布物の再構築は未実施。

次は複数テンポ区間の積算にこの方式を広げ、累積演算の上限と診断を検証する。

## 2026-11-28 — 元のJSON数値を取得する十進比較基盤

D6-104の十進比較に向け、TypeScriptの `json.ts` とPythonの `_json.py` に、元のJSONから指定先の数値を整数比に変換する内部処理を追加した。既存JSON検査を経由し、スケールの上限を検査する。両SDKの共通入力で小数・指数表記、文字列・欠落パス、過大なスケールの6ケースを実行した。TypeScriptのビルドと共通検査を実行した。公開Offer APIへの接続と配布物の再構築は未実施。

次はこの整数比を用いて、単一区間の試作時間上限比較と、積算結果が演算上限を超える場合の診断を実装する。

## 2026-11-28 — Offerの十進数比較と既存SDKの互換性を評価

公開Offer照合と独立した十進有理数演算を、固定5.4.0のGeneration 1.1を基にした6入力で比較した。Node 24.19.0、Python 3.13.9、Ajv 8.17.1の共通検査が通過した。上限 `0.96` と、0.3 BPMで上限200秒の2例は、厳密な十進演算で上限ちょうどになり、現行両SDKでは `incompatible` となった。残り4例は一致した。

D6-104に既存1.1 APIの挙動を維持する判断と、試作6.0側で厳密比較を導入する場合の条件を記録した。SDK本体と配布物に変更はない。次は元のJSON数値トークンを限定して取得する処理と、数値演算の上限・診断の設計を進める。

## 2026-11-28 — 分数BPMとOffer上限の数値境界を照合

固定5.4.0の `docs/COMPLETE_MANUAL.md` の時間演算とGeneration 1.1の `#/$defs/EngineOffer/properties/maxDurationSeconds` を参照した。187.5 BPMで750 Tickの0.25秒と隣接するbinary64上限、および62.5 BPMで960 Tickの24/25秒を挟む2つのbinary64上限を、公開Offer照合で比較した。Node 24.19.0、Python 3.13.9の両SDKで5ケースが一致し、Ajv 8.17.1を含む共通検査が通過した。

十進表記 `0.96` が現行SDKで同じ表記の数学的な秒数より小さい上限となる事例をD6-104に記録した。SDK本体や配布物は変更していない。次はBPMと上限の十進数解釈を採る場合の既存挙動と互換性を、同じ入力で比較する。

## 2026-11-28 — テンポが欠けたVisit区間のOffer判定を統一

固定5.4.0の `docs/COMPLETE_MANUAL.md` の区間切替時のテンポ再評価を参照した。従来は、既知の区間が先に上限を超えると、後続区間のテンポ欠落を調べる前に `incompatible` を返し得た。両SDKは選択範囲に含まれる全区間の開始テンポを先に照合し、不明区間を含む場合は連結順によらず `unconfirmed` を返す。形式と公開APIの変更はない。

テンポが不明な区間が先頭・後方にある2件と、最初のテンポ指定と同じTickから始まる部分範囲を、両SDKの公開APIで確認した。Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、Ajv 8.17.1で、TypeScriptビルドと45件のテスト、Pythonの36件、共通検査が通過した。配布物の再構築は未実施。

次は分数テンポを含む時間上限の精度と、両SDKの数値境界を照合する。

## 2026-11-28 — Offerの実時間をVisit内の複数ソース区間で照合

固定5.4.0の `docs/COMPLETE_MANUAL.md` のVisit連結・区間ごとのテンポ再評価と、Generation 1.1の半開区間を参照した。ソース順と逆の2区間を連結し、片方にテンポ変更を含めた例を公開Submit・Offer照合に追加した。Node 24.19.0とPython 3.13.9の両SDKで全体の1.375秒と部分範囲の0.75秒が上限と等しい場合に時間上限の指摘がなく、全体の上限を1.3749秒へ下げると `incompatible` となった。Ajv 8.17.1で試作Coreの構造を含む共通検査が通過した。SDK本体と配布物の変更はない。

次はソース区間の先頭でテンポを解決できない場合の判定を、固定規格と公開Offer照合で確認する。

## 2026-11-28 — Generation Exchangeの半開区間とVisit境界の検証

固定5.4.0の `schema/ostf-generative-music-1.1.schema.json#/$defs/PerformanceTickRange` の半開区間を参照した。公開SubmitとOffer照合の共通入力に境界の3件を追加した。Node 24.19.0とPython 3.13.9の両SDKで、Visit終端に接する範囲と次のVisitの始端から始まる範囲は、1 Tickより短い時間上限に対して `incompatible` となった。Visit境界をまたぐ範囲は `unconfirmed` と報告した。Ajv 8.17.1を含む共通検査が通過した。SDK本体と配布物に変更はない。

次はVisit内の複数セグメントとテンポ切り替えを含む範囲で、実時間の積算とOffer上限の境界を照合する。

## 2026-11-28 — D6-104の継承条項と両SDKのVisit検査を整理

固定5.4.0のCore有限Visit、文書別資源束縛、Generation Exchange 1.1のアンカーについて、継承元・検証済み挙動・残作業をD6-104に対応付けた。両SDKでは有限Visitの序数チェックを共通の検証コードに移し、試作セッション準備、固定0.7イベント位置検査、Generation Exchange範囲解決から利用するようにした。ファイルの構造と公開APIは変更していない。

TypeScript 5.9.3のビルド、TypeScript 45件、Python 36件が通過した。Node 24.19.0、Python 3.13.9、Ajv 8.17.1の共通検査で、公開Submitの連続序数の解決と欠番の未解決を再確認した。配布物はこの変更後に再構築していない。

次はGeneration Exchangeの非ゼロPerformance Tick範囲がVisit境界に接する場合と、境界をまたぐ場合の固定規格とSDKの判定を比較する。

## 2026-11-28 — Visit順序修正後のオフライン配布検査

`tools/check_sdk_distribution.mjs` をNode 24.19.0、TypeScript 5.9.3、Python 3.13.9、setuptools 77.0.3で実行した。npmアーカイブとPython wheelを再構築し、隔離環境にオフラインでインストールした。両CLIでValidator、PCM監査、抽出、移行、Render監査、復元、既存出力の非上書きを確認した。ローカルの `artifacts/sdk-distribution-UzNTIV/verification.json` に配布物の識別情報がある。

次はD6-104の時間・参照の採用判断に向け、固定5.4.0からの継承条項と、実装・検証を終えた範囲を対応付ける。

## 2026-11-28 — Generation Exchangeの公開Submit検査でVisitの欠番を照合

固定5.4.0例10・11を基に、Visitを2件持つScoreのスナップショット、Requestと親OSTFPを作り、変更したバイトの識別情報を再計算した。同じZIPとSubmitをTypeScriptとPythonの公開APIに渡した。配列順の序数が `[1, 0]` のとき、序数0のVisitの挿入アンカーは `resolved`。後続Visitだけを序数2に変更すると、同じアンカーを両SDKが `unresolved` と報告した。Node 24.19.0、Python 3.13.9、Ajv 8.17.1の共通検査が通過した。SDK本体の変更と配布物の再構築はない。

次はVisit順序修正を含むnpmとPython wheelを構築し、隔離環境にインストールしたCLIの検査を再実行する。

## 2026-11-28 — Visit序数をCore移行とGeneration Exchangeで照合

固定5.4.0 Coreの連続するVisit序数の規則に合わせ、両SDKのGeneration ExchangeがPerformance Tick範囲を解決する際、Plan内のVisit数以上の序数を拒否するようにした。これにより、既存の欠落・重複検査と合わせて連続する序数だけを使う。

配列順と序数順が異なる5.4 Coreを共通入力として、両SDKで6.0試作への移行と5.4への投影を実行した。配列順と序数を維持し、投影元の5.4バイトを完全に復元した。TypeScriptの正式ビルドと45件、Pythonの36件、およびAjvを含む共通検査が通過した。Generation Exchangeの範囲検査に対する専用の拒否ケースと配布物の再構築は未実施。

次はGeneration Exchangeの公開APIを経由して、序数に欠番がある入力で範囲が未解決となることを両SDKで照合する。

## 2026-11-28 — セッションのVisit順序を固定Coreと整合

固定5.4.0の `#/$defs/performanceVisit` と `docs/COMPLETE_MANUAL.md` の連続序数・順序規則を参照した。両SDKの試作セッション準備と固定0.7イベント位置検査は配列順を使っていたため、`ordinal` の欠落・重複・範囲外を拒否し、序数順で位置を計算するよう修正した。パッケージの一般読み込みに新しい検査は追加していない。

TypeScriptの正式ビルドと45件のテストが通過した。その後に追加した序数の拒否3件もTypeScriptの対象テストで通過した。Pythonは拒否例を含む36件が通過した。双方の既存セッションテストで配列順を入れ替え、従来の座標の期待値を維持した。例の追加Visitにも序数を付け、Ajvによる固定0.7イベントの再発行検査を含む共通検査が通過した。配布物の再構築は未実施。

次は他のPerformance Tick計算経路と、世代間の移行で序数を保持する条件を照合する。

## 2026-11-28 — 同じ資源IDを持つCoreとExpressionの束縛を照合

固定5.4.0の `docs/PACKAGE_AND_MIGRATION.md` の文書別資源束縛を参照した。CoreとExpressionに同名の資源IDを宣言し、別々の素材を持つ試作OSTFPを組み立てた。両SDKがそれぞれの素材の完全バイトを返した。CoreのパスにExpression用の束縛種別を付けると、Ajv 8.17.1はManifestの構造を受理し、Node 24.19.0とPython 3.13.9のSDKは双方とも `SDK.INVALID_MANIFEST` で拒否した。SDK本体と配布物に変更はない。

次は、以前の共通入力で判明したVisitの `ordinal` の欠落について、固定Coreスキーマ、試作セッション準備、旧版の読み込みと検証の境界を確認する。

## 2026-11-28 — 共有素材と束縛の重複を照合

固定5.4.0の `docs/PACKAGE_AND_MIGRATION.md` に沿って、異なるExpression資源IDから同一の素材を解決する場合と、同じ束縛を2回記録する場合の共通入力を追加した。Node 24.19.0とPython 3.13.9の両SDKは共有素材の完全バイトを両IDから返し、重複を `SDK.INVALID_MANIFEST` で拒否した。Ajv 8.17.1を含む検査が通過した。SDK本体の変更はない。

次は同一資源IDを別の文書や異なる役割で使用したときの束縛スコープを確認する。

## 2026-11-28 — Expression資源の媒体型と長さを照合

固定5.4.0のExpression 1.0.0スキーマ `#/$defs/Resource` と例03を使用した。例03の移行結果から、正しい資源束縛、文書側の媒体型だけが異なる束縛、文書側の長さだけが異なる束縛を組み立てた。Ajv 8.17.1は3件のExpression文書の構造を受理した。Node 24.19.0とPython 3.13.9の両SDKは正しい束縛で素材の完全バイトを返し、残り2件を `SDK.INVALID_MANIFEST` で拒否した。SDK本体と配布物の変更はない。

次は複数資源から同じ素材を参照する場合と、同じ資源への束縛の重複を照合する。

## 2026-11-28 — Core資源束縛の解決とSHA-256照合

固定5.4.0 Coreの `#/$defs/resource` と素材束縛規則を比較した。CoreのURIとZIP内の素材パスが異なる共通ZIPで、両SDKの解決APIが同じ完全バイトを返した。CoreのSHA-256だけを変更すると、両SDKは `SDK.INVALID_MANIFEST` を返した。Node 24.19.0、Python 3.13.9、Ajv 8.17.1で確認した。SDK本体は変更していない。

生成CoreをAjvに通した際、従来の検査用Visitに必須の `ordinal` がないことが分かった。検査用入力を修正し、構造検査を通した。SDK側のVisit必須項目の網羅性は別途確認する。

固定Coreの資源形状には媒体型と長さがないため、次は両項目を持つExpression資源で文書側の値と素材の照合を検証する。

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

## 2026-11-27 — Interchangeの型付き変換先

固定版 COMPLETE_MANUAL.md のDomain registryとInterchange第3節、Common 1.0 EntityRefを照合した。両SDKでmapped・estimatedの変換先を既存の型別リゾルバーに接続し、Coreの所有条件と実在する対象を検査する。stale・unresolvedでは変換先を解決せず記録を保持する。単体CoreのProduction／Audio参照は未確定のポインターを返し、OSTFPでは束縛済みProductionの実体を使って解決する。

TypeScriptソーステスト38件が成功。正常なCoreの変換先、誤った所有ID、stale、Production文脈なしの単体検査とそのパッケージ内での拒否を確認。Pythonランタイムなし。Pythonと配布物は未検証。次は固定Interchangeのロケータ構文と元バイト範囲を、セレクターの実行なしで確認する。

## 2026-11-27 — Interchange断片の保持とダイジェスト診断

固定版 COMPLETE_MANUAL.md のInterchange第2〜4節および ostf-interchange-1.0.schema.json のFragmentを照合した。両SDKの段階別OSTFP Validatorは、欠けた束縛について資源IDとScoreパスを報告する。元資料の保持を宣言しない場合も、独立して宣言された不透明な断片のバイトは束縛を要求する。stale状態の断片保持、元資料バイトの省略、断片束縛の欠落、Manifestが正しくても断片内の宣言ハッシュが異なる場合を検証した。

TypeScriptソーステスト38件が成功。Pythonランタイムなし。Python、正式ビルド、全規格適合は未検証。次はInterchange Bindingの型付き変換先とスコープを固定5.4.0に照らして調べ、stale・unresolvedの保持と解決結果を区別する。

## 2026-11-27 — 固定5.4.0 Interchangeの資源参照

固定版 COMPLETE_MANUAL.md のInterchangeのSourceとFragmentに関する記述および schema/ostf-interchange-1.0.schema.json を参照した。両SDKの単体Coreで元資料レジストリ、宣言ハッシュ、親参照を照合し、保持が必要な資源IDを返す。OSTFP Validatorのinterchange段階では既存のManifest検査で確認した coreResource 束縛を使って保持対象の実バイトを解決する。単体モードはURIを読み込まず、宣言を検査する。

TypeScriptソーステスト38件が成功。単体宣言、束縛なしの拒否、束縛済みの同一バイトを確認し、NodeのCore CLIでinterchangeへの到達を確認した。Pythonランタイムなし。Python実行、正式ビルド、全規格検証は未実施。次は固定5.4.0のダイジェスト不一致とFragmentの保持を例で確認し、型付き変換先の規則を照合する。

## 2026-11-27 — Take Group検査のValidator接続

単体CoreのCLIと固定5.4.0 OSTFPの段階別Validatorに既存のTake Group検査を接続した。資源構造の所見がない場合にCore内のTake Groupの識別子、参照、選択、範囲およびClip Choiceを上限100000件で検査する。OSTFPでは実Scoreパスを返す。ProductionのAudio Take Group検査は既存の専用APIを参照。型付き参照の中心となるCoreリゾルバーは試作版用であり、固定5.4.0の経路への流用範囲は規範と別途照合する。

TypeScriptソーステスト38件が成功し、未解決トラックのScoreパスとポインターを確認した。NodeソースCLIは固定例02と04でtake-groupsに到達。Pythonランタイムなし。Pythonと配布物は未検証。次は固定版のInterchange資源参照を照合する。

## 2026-11-27 — 単体Core Validator CLI

両SDKの ostf-validate --core に固定Core 5.4.0の資源構造とSong参照の診断を接続した。既存の reportVersion 1 と終了コードを使用する。単体の構造所見の memberPath は null。参照が解決できない場合にも先に取得した資源所見を返す。OSTFPモードは従来どおりファイル引数一つで実行する。

Node 24.19.0のソースCLIで固定例02、未宣言資源フィールドと未解決Song参照の組み合わせ、不正JSON、引数欠落、OSTFP固定例04を確認した。Pythonランタイムなし。Python検証と配布物ビルドは未実施。次はCoreの既存Take Group検査と型付き参照検査をCLI・パッケージ診断へ接続する。

## 2026-11-27 — OSTFP Validator CLI

両SDKに ostf-validate を追加した。固定5.4.0 OSTFPの段階別SDK結果を、reportVersion 1 のJSONに整理する。終了コード0は診断なし、1は検査所見またはパッケージ検査エラー、2は引数・入力取得エラー。既定の上限は入力16 MiB、展開64 MiB、1000メンバーで、読取中も入力上限を適用する。

Node 24.19.0でソースCLIを実行し、固定例04、不正ZIP、存在しないファイルのJSONと終了コード、ヘルプおよび引数欠落を確認した。Pythonランタイムなし。Python実行、配布物のインストール、正式ビルドは未実施。次は同じ出力形式で単体Core 5.4.0の診断を提供する。

## 2026-11-27 — OSTFPの段階別Validator

固定5.4.0のManifest 1.4.0／Score 5.4.0について、ZIP、Manifest構造、実メンバー・束縛、資源行の各検査を両SDKの公開入口に接続した。ZIPは一度読み、取得済みの元ZIP・Manifestを保持する。最初に所見またはエラーを得た段階を返し、後続の未実施検査を成功と扱わない。既存の個別診断APIも共有処理を使う。

TypeScriptソーステスト38件が成功。不正ZIP、Manifest構造違反、Scoreダイジェスト不一致、資源行違反を段階別に確認した。Pythonランタイムなし。Python実行、正式ビルド、全規格への適合性検証は未実施。次は段階別の結果を機械可読形式で取得するCLIを追加する。

## 2026-11-27 — Manifestの同伴文書と束縛の条件診断

固定5.4.0の schema/ostf-package-manifest-1.4.schema.json のルートと document の allOf を照合し、両SDKの構造診断に役割・族・版、Score版による利用条件、同伴文書が必要な束縛を追加した。規格が上限を定める同伴文書の重複は二件目以降を特定する。5.4のManifestにGeneration 1.0.0を並べ、DSP文書なしでDSP束縛を宣言した例で集約診断を確認した。

TypeScriptソーステスト38件が成功。Pythonランタイムなし。Python実行、正式ビルド、全JSON Schema検証は未実施。次はManifest構造、メンバー・参照、資源行の検査を段階別に報告するパッケージValidatorへ接続する。

## 2026-11-27 — Manifestのルートと文書記述子の構造診断

固定5.4.0の schema/ostf-package-manifest-1.4.schema.json に基づき、両SDKでルート、Score、同伴文書、素材・束縛の所見を集約するAPIを追加した。Score版とProduction／Distributedの組み合わせを照合する。Manifestの版選択とZIP読取を従来の素材専用APIと共有する。元のZIPとManifestを返し、参照解決は通常のパッケージ検査で扱う。

TypeScriptソーステスト38件が成功。空のタイトル、型の違うメタデータ、ハッシュが欠落した記述子、対象Scoreと一致しないProduction版を他の素材所見と一緒に確認した。Pythonランタイムなし。Python実行、正式ビルド、全スキーマ検証は未実施。次は同伴文書のfamily・role・version条件と束縛に必要な同伴文書の条件を診断に加える。

## 2026-11-27 — Manifestの素材・束縛の構造診断

固定5.4.0の schema/ostf-package-manifest-1.4.schema.json の asset、binding、externalAsset と共有定義を参照し、両SDKに診断APIを追加した。ZIPを上限付きで検査し、Manifest 1.4.0の素材・束縛の構造所見を manifest.json 内のポインターでまとめる。参照先が解決できない入力でも所見と元ZIP・Manifestを取得できる。構造診断とは別に通常APIで参照とハッシュを照合する。

TypeScriptのソーステスト38件が成功。正常な記述と、余分なキー、不正値、必須項目欠落を併せ持つ記述の診断を確認した。Python、正式ビルド、全スキーマ検証は未実施。次はManifestのルートとScore・同伴文書記述に構造診断を拡張する。

## 2026-11-27 — Productionの素材行の構造診断

固定5.4.0の schema/ostf-production-session-0.7.schema.json の $defs.asset、id、sha256 に沿って、両SDKのOSTFP資源Validatorを拡張した。Production 0.7.0の素材行で必須項目、音源専用項目、整数範囲、余分なフィールドを診断する。固定例04の派生例で、音源行の余分なフィールドと、非音源へのチャンネル項目の混入を文書パスとJSON Pointerで報告し、既存の素材束縛を解決できることを確認した。

TypeScriptのソーステスト38件は成功。Pythonランタイムがなく、Python実行、型検査、正式ビルド、全スキーマ検証は未実施。次はManifest自身の素材・束縛記述の構造診断を確認する。

## 2026-11-27 — 入れ子の資源構造診断

固定5.4.0の schema/ostf-reproducibility-1.0.schema.json の $defs.DecodedAudio と schema/ostf-common-1.0.schema.json の $defs.Extensions に沿って両SDKを拡張した。decodedAudioでは必須情報、上限・下限、チャンネル値、サンプル規約を検査する。extensionsでは名前空間と各項目のversion・dataを検査し、data内の任意フィールドを保持する。固定例09・10の派生例は範囲違反、必須フィールド、名前空間と診断ポインター、元ZIP保持を検証する。

TypeScriptのソーステスト38件は成功。Pythonランタイムがなく、Python実行、型検査、正式ビルド、全スキーマ検証は未実施。次はProduction 0.7の素材記述を固定スキーマと照合して診断に追加する。

## 2026-11-27 — ReproducibilityとGenerative Musicの資源構造診断

固定5.4.0の schema/ostf-reproducibility-1.0.schema.json と schema/ostf-generative-music-1.1.schema.json の $defs.Resource を照合した。両SDKのOSTFP資源診断に族別の許可フィールドと種別、空の説明、Reproducibilityの依存ID配列、Generationのsnapshot-projectメディア型の制約を追加した。固定例09と10および未宣言フィールドと空の説明を含む派生例で診断と元ZIP保持を照合した。decodedAudio と extensions はオブジェクト型まで検査し、内部フィールドは次工程で追加する。

TypeScriptソーステストは38件成功。Pythonランタイムがなく、Python実行、型検査、正式ビルド、全スキーマ検証は未実施。

## 2026-11-27 — Musical Expressionの資源構造診断

固定5.4.0の schema/ostf-musical-expression-1.0.schema.json の $defs.Resource を照合し、両SDKのOSTFP資源構造ValidatorをMusical Expression 1.0.0に拡張した。DSPとは列挙値が異なるため、族別の資源種別を使用する。固定例03と、mapping資源行に未宣言nameおよび型違反descriptionを追加した派生例で、診断と元ZIP保持を確認した。

TypeScriptは node --experimental-transform-types tools/check_typescript_sdk_source.mjs で36件成功。Pythonランタイムがなく、Python実行、型検査、正式ビルド、全スキーマ検証は未実施。次はReproducibilityとGenerative Musicの固定資源行を比較して対象を拡張する。

## 2026-11-27 — Portable DSPの資源構造診断

固定5.4.0の schema/ostf-portable-dsp-1.0.schema.json の $defs.Resource と Common 1.0 のId・Sha256を照合し、OSTFPの資源構造診断APIをTypeScriptとPythonに追加した。対象はScoreとPortable DSP 1.0.0。固定例04の正常入力、およびDSP資源行に余分な name と型違いの description を持つ派生例を検査した。派生例のZIP・記述子ダイジェストを更新してから、メンバーパスと診断ポインター、元ZIPの保持を照合した。

node --experimental-transform-types tools/check_typescript_sdk_source.mjs は35件成功。Pythonランタイムがなく、Pythonテスト、正式ビルド、全スキーマ検証は未実施。次はMusical Expression 1.0.0の資源定義を照合して対象に追加する。

## 2026-11-27 — OSTFPのScore資源行診断

固定Manifest 1.4.0の docs/PACKAGE_AND_MIGRATION.md 第1〜3節と固定Core 5.4.0の schema/ostf-5.4.0.schema.json の $defs.resource に基づき、両SDKでOSTFPのScoreメンバーに資源行Validatorを適用するAPIを追加した。診断はManifestが指定した実パス、JSON Pointer、規則名を含む。元のZIPとScoreの完全バイトを結果に保持する。通常のパッケージ検査が失敗する場合は従来どおりエラーとなる。

node --experimental-transform-types tools/check_typescript_sdk_source.mjs は34件成功。Pythonランタイムがなく、Pythonテスト、正式ビルド、全スキーマ検証は未実施。次は同伴文書の資源行スキーマを照合し、版と族ごとに診断を拡張する。

## 2026-11-27 — Core資源行の構造Validator

固定5.4.0の schema/ostf-5.4.0.schema.json の $defs.resource、id、sha256 をTypeScript／Pythonの専用Validatorに反映した。未知フィールド、必須フィールド、型、列挙値、形式を検査し、JSON Pointerと規則名を返す。元バイトはCore検査結果に保持し、既存の限定読取の挙動を継続する。両言語に正常行、余分なフィールド、エスケープしたポインター、欠落および完全バイト保持の回帰例を追加した。

node --experimental-transform-types tools/check_typescript_sdk_source.mjs は33件成功。PythonランタイムがなくPython実行、正式ビルド、全スキーマ検証は未実施。次はOSTFPのValidatorでScoreのメンバーパスを添えて同じ所見を集約する。

## 2026-11-27 — Manifestの文書単位の素材束縛

固定5.4.0の docs/PACKAGE_AND_MIGRATION.md 第3節と schema/ostf-5.4.0.schema.json の $defs.resource を参照した。固定例04の派生例で、CoreとDSPが同じ資源IDと異なるURIを宣言し、同じ素材に束縛されることを両SDKのテストに追加した。同一キーの重複および別素材との不整合を拒否する。TypeScriptのソーステスト32件と台帳の参照確認が成功。Python、正式ビルド、スキーマ検証は未実施。

派生例の作成中、閉じたCore資源スキーマに含まれない byteLength と mediaType を限定パッケージ検査が受理し得ることを発見し、正例から除いた。次は元バイトを保持したままValidatorでこの構造差を報告する。

## 2026-11-27 — Manifestの従属ダイジェスト更新

固定5.4.0の docs/PACKAGE_AND_MIGRATION.md 第1〜3節を適合性台帳のManifest 1.4.0に対応付けた。TypeScriptのOSTFP編集準備で欠落していたダイジェスト表の初期化を修正した。固定例04で example.json が要レビューと報告されることを確認し、その文書を明示的に除いた検証用派生パッケージで、Score、Production、DSP、Manifestの連鎖、出力ZIP長、素材バイトの保持をプレビューと実出力で照合した。Pythonにも同じ手順のテストを追加した。

node --experimental-transform-types tools/check_typescript_sdk_source.mjs は31件成功。node tools/check_conformance_inventory.mjs で19ファミリーの参照を確認。Pythonランタイムなし。Pythonテスト、正式ビルド、スキーマ検証は未実施。次は第3節に基づいて、同じ素材バイトを共有する複数文書の束縛と曖昧・不整合な照合を調べる。

## 2026-11-27 — Efficient Exchange の保存済みチャンク復元

固定5.4.0の docs/EFFICIENT_EXCHANGE.md 第6節に沿って、保存した blobRequest と blobChunk の完全バイトを再検査するAPIをTypeScriptとPythonで公開した。範囲やハッシュの照合は既存の検査を再利用する。共通ケースは異なる要求への応答を拒否し、正しい応答を再検査した後、不足範囲と合わせて全体を確定する。アプリケーションの保存先と保存手順をAPIリファレンスおよびSDKガイドに記載した。

node --experimental-transform-types tools/check_typescript_sdk_source.mjs で30件成功。Pythonランタイムを利用できず、Pythonテスト・正式ビルド・スキーマ検証は未実施。復元テストではコピーしたバイトを使用した。ディスクを経由するテストとプロセス再起動の実測は今後の対象。次はManifestの参照・束縛に関する継承規則を節単位で照合し、参照元を変更した場合の従属ダイジェスト更新を確認する。

## 2026-11-27 — 5.4規範の適合性台帳とチャンク転送の再開

registry/conformance-inventory.json に固定5.4.0の規範資料、既存SDKテストの所在、今後具体化する証拠を19ファミリー分記録した。Efficient Exchange 1.0.0 は固定版 docs/EFFICIENT_EXCHANGE.md 第6節に対応。sdk/fixtures/efficient-blob-cases.json と両SDKのバイト操作テストに、検査済みの先頭・末尾範囲だけでは拒否し、中間範囲の到着後に既存範囲を再利用するケースを追加した。

node tools/check_conformance_inventory.mjs で固定ZIPと19件の参照を確認した。node --experimental-transform-types tools/check_typescript_sdk_source.mjs は30件成功。Python ランタイムは利用できず、Python テスト、正式ビルドおよびスキーマ検証は未実施。次は保持した要求・応答の完全バイトを別セッションで再検査するケースと、継承する参照規則の節単位の照合を進める。6.0の正式規範とSDKの公開範囲は確定前。

## 2026-11-27 — M5の5.4逆投影の共通成果物照合

- 共通interopデータに固定例03〜05の5.4逆投影ZIPの完全バイト識別子と、元ZIPに保持される履歴IDを追加した。元5.4素材とのバイト一致も両SDKのテストで比較する。代替Renderの候補を5.4に逆投影した場合の識別子と再発行Render IDも固定した。
- Node v24.19.0で30件通過。固定例の素材保持と、再発行Renderの元候補ZIPとの照合を確認した。各ZIPの検査上限は2,000,000バイト、100メンバー。Python、型検査、AJVは未実施。
- 次は対象を限定した検証からリリース監査を進め、未確定の規範項目に対応する適合性確認を明示する。正式リリース準備は継続中。

## 2026-11-27 — M5の試作移行・採用の共通成果物

- sdk/fixtures/draft-interop-cases.json に固定5.4例03〜05の元ZIPと移行結果の完全バイト識別子を追加した。同じ成果物を両SDKで照合する。単一Note更新・単一delta出力交換を含む小型の試作ZIP二つと、完全バイトを固定した要求・結果・Contextも追加した。
- Node v24.19.0で30件通過。元ZIPの履歴保持、移行ZIPの識別子、代替Renderの採用受領記録、再試行、旧基準との競合と保存バイトの一致を確認した。固定音声は各1フレームの試作用PCMで、音響検証の入力ではない。Pythonの同一テスト、型検査とAJVは未実施。
- 次は5.4への逆投影成果物にも共通照合を広げ、リリース監査に照合上限と未検証条件を追記する。正式リリース準備は継続中。

## 2026-11-27 — 正式版準備の検証範囲とソーステストの再現

- 公開方針と現状を、規格、TypeScript、Python、適合性、Studio統合で照合し、未完了条件を公開方針に記録した。手作業で渡していたTypeScriptのソース解決設定を、リポジトリ内の検証コマンドにした。
- Node v24.19.0で29件通過。固定TypeScriptコンパイラ、Python、AJV 2020はこの環境で利用できず、ビルド・他言語・全スキーマ適合性は未検証。正式リリース判定は未達。
- 次はネイティブ移行と代替Render採用の共通検証データを整備し、ランタイムが利用できる環境で型検査、Python、AJVを実行する。

## 2026-11-27 — M5の代替Render付き候補の明示採用

- 両SDKで、照合済みの単一Render交換候補を明示採用するAPIを追加した。既存のチェックポイント更新を共有し、受領記録に新旧Render IDを含める。元ZIPが現在のZIPと異なる場合は競合を返す。
- Node v24.19.0で29件通過。SQLiteで採用バイトと受領記録を保存し、同一IDの再照会、古い候補の競合、範囲外候補で保存状態が変わらないことを確認した。Python、型検査は未実施。
- 次は正式版の条件と試作プロファイル・SDKの実装範囲を照合し、優先度の高い適合性の欠落を実装する。正式リリース準備は継続中。

## 2026-11-27 — M5の代替RenderでのExpression・DSP再束縛照合

- 両SDKで、代替Renderを含む候補のExpression・Portable DSPについて、更新後のScoreとProductionへのpin変更を再現する。照合では再現した文書の完全バイト識別子と実際の候補を比較し、レポートや代替レンダー付きの文書は別工程に委ねる。
- Node v24.19.0で29件通過。両文書を含む候補の正しい再束縛と、無関係なExpression ID変更の拒否を確認した。Python、型検査、音響検証は未実施。
- 次は代替Render付き候補を明示的に採用するAPIを、既存の受領記録と古い元への競合判定に接続する。正式リリース準備は継続中。

## 2026-11-27 — M5の代替Renderのパッケージ差分照合

- 両SDKで、生成要求・結果の完全バイト、範囲内Note更新、単一Renderの交換を一括照合する。新しい出力素材、Source、束縛をそれぞれ1件追加し、旧素材と既存メンバーは保持する。ProductionとManifestには限定した参照更新を認める。
- Node v24.19.0で29件通過。独立に供給した新delta出力を照合し、正しく再束縛していても無関係なProduction.notesを編集した候補を拒否することを確認した。Python、型検査、音響検証は未実施。
- 次はExpressionとDSPに波及するハッシュ更新の照合を追加し、明示採用との接続条件を検討する。正式リリース準備は継続中。

## 2026-11-27 — M5の供給済み代替Renderの束縛照合

- 両SDKに別途供給された試作OSTFPの代替Render照合APIを追加した。新Scoreの完全バイト、同じProductionパス、計画・入力pin・対象region、既存と重ならないRender ID、別の出力素材とバイトを確認する。各ZIPに別の上限を適用し、参照する新旧成果物の識別子を返す。
- Node v24.19.0で29件通過。新しいdelta出力、誤ったScore、古い出力素材を再利用した場合の拒否を確認した。Python、型検査、音響検証は未実施。
- 次はRender交換がパッケージ全体のどこまで変更できるかを策定し、来歴とすべての影響束縛を照合する。正式リリース準備は継続中。

## 2026-11-27 — M5のNote候補の保存Render依存検査

- 両SDKで、変更案Scoreに対して旧pinが有効でなくなる保存Renderを事前に列挙するAPIを追加した。Render ID・Productionの位置・新旧Scoreのハッシュ・旧出力素材の識別子を返し、元ZIPを保持する。候補Writerは同じ検査を使い、根拠のない再束縛を対象Render名付きで拒否する。
- Node v24.19.0で29件通過。同一Score、Note変更、旧delta出力素材の完全バイト識別子、候補Writerの拒否を確認した。Python、型検査と音響検証は未実施。
- 次は新Scoreに対するRenderと出力素材を明示的に供給する契約を検討し、素材所有者と照合条件を定める。正式リリース準備は継続中。

## 2026-11-27 — M5のNote候補における同梱証拠の再発行

- 両SDKで、Note更新候補の生成・再現性証拠を、明示指定された新規IDで再発行する。文書の役割とパスを維持し、変更後のManifest射影を対象とする。候補照合は元のIDの再利用、Noteの追加・削除を伴う再発行、対象射影の不一致を拒否する。
- Node v24.19.0で29件通過。両文書の再発行、新規IDの必須性、再現性のunknown、変更後Scoreのpin、独立照合を確認した。Pythonと型検査は未実施。
- 次は保存Audio Model Renderを伴う候補の来歴と再利用条件を点検する。正式リリース準備は継続中。

## 2026-11-27 — M5のNote候補におけるpreparedセッション再束縛

- 両SDKの候補Writerと範囲検査で、preparedセッションをNote変更後のScoreに再束縛できるようにした。セッションID、権限者、計画、Visit、Scoreの文書・改訂IDとVisit位置を維持する。WriterとValidatorで同じ再束縛処理を使う。
- Node v24.19.0で29件通過。新Scoreの正しいバイト識別子と、単体では開けるが元と権限者が異なる候補の拒否を確認した。Pythonと型検査は未実施。
- 次は同梱された試作証拠を新しいIDで再発行する条件と、変更後の対象の独立照合を策定する。正式リリース準備は継続中。

## 2026-11-27 — M5の作成済み候補と採用の接続

- 両SDKの候補作成は、Scoreが変わると更新が必要になる試作証拠・セッション・保存Render・レポートを検出し、文書パス付きで明示的に拒否する。既存採用契約で作成済みの候補、Context、Outcomeを使用する例を追加した。
- Node v24.19.0で29件通過。Production・Expression・DSP付き候補のSQLite採用、同一IDの再照会、古い元に基づく別IDの拒否、保存バイトの一致、同梱証拠の拒否を確認した。Pythonの対応テストと型検査は未実施。
- 次は未対応の依存証拠を一種類ずつ扱い、候補と採用の書き込み範囲を維持した再発行条件を定める。正式リリース準備は継続中。

## 2026-11-27 — M5のNote変更候補の作成と再束縛

- 両SDKで、既存の生成要求と変更案Scoreから試作OSTFP候補を作成できるようにした。Productionを先に処理し、ScoreおよびProductionを参照するExpression・DSPを再束縛する。素材とその他のメンバーのバイトは保持する。ContextとOutcomeを発行し、既存の書き込み範囲検査に通った候補だけを返す。
- Node v24.19.0で29件通過。Production・Expression・DSP付き候補の再束縛と、別の検査呼び出しで候補の完全バイト識別子を確認した。Pythonと型検査は未実施。
- 次は作成した候補を採用契約につなぎ、元プロジェクトが古い場合や依存証拠が投影できない場合の拒否を確認する。正式リリース準備は継続中。

## 2026-11-27 — M5の生成候補のNote境界と素材束縛検査

- 共通確認データにNote区間とProductionの再束縛を追加した。開始・終端が一致するNote変更と正しいScore pin更新を受理し、どちらかが1 Tick外れる場合を拒否する。Production本文の無関係な変更と、素材を差し替えたうえで関連ハッシュを整合させた候補も拒否する。
- Node v24.19.0で29件通過。Pythonの同じデータを使うテストは未実行。型検査も未実施。SDKの判定処理は今回変更していない。
- 次はExpressionとPortable DSPを含む候補の再束縛を両SDKで確認し、検査可能な候補を確実に生成する経路を進める。正式リリース準備は継続中。

## 2026-11-27 — M5の生成要求の境界と成果物鮮度

- 両SDKで共通のJSON確認データを追加した。安全整数上限の直前から1 Tickの要求、終端超過、空区間、非整数・真偽値のTick、要求末尾空白による結果の鮮度不一致を扱う。TypeScriptの要求ReaderをPythonと合わせ、ワイヤ上の非整数Tickを構造エラーに分類する。
- Node v24.19.0で29件通過。Pythonの共通確認は作成済みで未実行。型検査も未実施。
- 次は同じ共通確認をNoteの区間境界と、同梱文書・素材の再束縛に広げる。正式リリース準備は継続中。

## 2026-11-27 — M5の外部証拠・生成要求・結果のスキーマ整合

- 試作の外部証拠、生成要求、結果でIDと成果物の束縛形状を共通化した。生成要求のinstructionとtrackIdを、両SDKと同じく孤立サロゲートを含まない文字列に制限した。スキーマ検証ツールにSDK発行の文書と拒否例を追加した。
- 固定資料から17スキーマを生成し、NodeでUnicode境界と検証ツールの構文を確認した。TypeScriptのテストは29件通過。補助平面の絵文字と孤立サロゲートの扱いを確認した。AJV、Pythonと型検査は未実施。
- 次は生成要求の書き込み範囲や成果物の鮮度を、両SDKの共通確認データで照合する。正式リリース準備は継続中。

## 2026-11-27 — M5の試作ID・バイト識別子の境界

- Manifest、履歴、セッション、証拠の試作スキーマでID、SHA-256、バイト長の定義を共有した。素材サイズはゼロを許容し、履歴と証拠の完全バイト識別子は正の長さを要求する。試作Manifestと履歴パスに、Readerの空セグメント、ドットセグメント、禁止文字の制約を反映した。
- 固定5.4資料から17スキーマを生成し、パス境界とサイズ定義の参照をNodeで確認した。TypeScriptのテストは29件通過し、128文字と129文字のIDの扱いを確認した。AJV、Pythonと型検査は未実施。
- 次は試作外部証拠と生成結果の実例でスキーマとReaderの一致を検査する。正式リリース準備は継続中。

## 2026-11-27 — M5の試作証拠subjectスキーマの整合

- 試作パッケージ証拠のsubjectに試作Manifest構造を適用し、試作証拠自身を含む文書記述子を除外する条件を追加した。Readerは実際のManifestから得た射影との一致を引き続き照合する。スキーマ検証ツールにSDKが作成した証拠とセッション、および拒否例を追加した。
- 固定入力から17スキーマを生成して参照と自己参照拒否条件を確認した。Node v24.19.0で29件通過。Readerが自己の記述子を含む証拠と非ゼロ改訂のprepared状態を拒否することを確認した。AJV、Pythonと型検査は未実施。
- 次は文書ID・バイト識別子の境界をManifest、セッション、証拠で照合する。正式リリース準備は継続中。

## 2026-11-27 — M5の試作ManifestスキーマとReaderの整合

- 固定5.4.0のManifestスキーマから作る試作版で、Readerが認める4種の素材束縛に制限した。アクティブな6役割は各1件まで。Production・Expression・DSPの素材束縛に対応文書を要求する。基準5.4スキーマは変更していない。
- 固定入力から17スキーマを生成し、4種の束縛、6種の単数制約、3種の所有文書条件をNodeで確認した。TypeScriptのソーステストは29件通過。AJV 2020が環境に無いため、既存の検証ツールに追加した拒否例はAJVでは未実行。Pythonと型検査も未実施。
- 次は試作のセッション・証拠文書の正例と反例を使い、生成スキーマとReaderの条件を引き続き照合する。正式リリース準備は継続中。

## 2026-11-27 — M5の証拠保全付き逆投影の照合と生成再発行

- 両SDKのRender個別・一括照合と準備済みセッション照合へ、証拠保全の上限指定を渡せるようにした。Render照合では独立に指定した参加者表も利用できる。
- Node v24.19.0で29件通過。保全付きの両照合、旧証拠の完全バイト保持、新しいGenerative Music 1.1文書の同梱とactiveContextの一致を確認した。Pythonと型検査は未実施。
- 次は6.0試作パッケージのスキーマとReaderの照合を行い、正式版での適合範囲を広げる。正式リリース準備は継続中。

## 2026-11-27 — M5の試作証拠を保全する5.4逆投影

- 両SDKで明示したバイト上限内の試作生成・再現性証拠を、保全用の結果に移して5.4へ逆投影できるようにした。元ZIP、各証拠のバイト、識別子と元Manifest位置を結果に保持する。保全指定が無いときは拒否する。5.4用の外部来歴発行も同じ指定で照合できる。
- Node v24.19.0で29件通過。二文書の保全、出力ZIPからの除外、準備済みセッションとの併用、1バイト不足による拒否、外部来歴の再現を確認した。Pythonと型検査は未実施。
- 次はRenderと準備済みセッションの独立照合APIにも保全指定を渡し、5.4の生成コンテキスト再発行を組み合わせて確認する。正式リリース準備は継続中。

## 2026-11-27 — M5の既存5.4生成コンテキストの独立検査

- 両SDKにactiveContext Validatorを追加した。Contextとsnapshot-project資源を解決し、別上限でZIPを開いて、親のScore・Production・Expression・DSPと素材束縛を比較する。診断に文書パスと問題の参照のJSON Pointerを返す。
- Node v24.19.0で29件通過。一致・生成文書なし・未束縛資源・古いScore pin・存在しないactiveContextIdを確認した。Pythonと型検査は未実施。
- 次は、試作証拠の明示保全と新しい5.4証拠の発行を、安全に一つの変換経路で扱う。正式リリース準備は継続中。

## 2026-11-27 — M5の5.4生成コンテキストの同梱

- 両SDKに、5.4の親OSTFPへ独立した音楽スナップショットZIPと新規Generative Music 1.1文書を同梱する経路を追加した。親とスナップショットの音楽文書・素材束縛を照合し、Manifestに文書、素材、generationResourceの束縛を追加する。再読込後に束縛を解決し、音楽状態を再照合する。
- Node v24.19.0で29件通過。スナップショットZIPとProductionの完全バイト、古い音楽状態、パス衝突、既存の生成文書の拒否を確認した。Python、型検査、全スキーマ検証は未実施。
- 次は既存の5.4 OSTFPを対象とした独立のactiveContext Validatorを追加する。正式リリース準備は継続中。

## 2026-11-27 — M5の5.4生成コンテキストの新規発行

- 固定5.4.0のGenerative Music 1.1に沿い、両SDKで履歴のない音楽状態ZIPに対して外部コンテキストを発行する。Score、任意のProduction、完全ZIPを別々に識別する。対象はScore・Production・Expression・Portable DSPの閉じた範囲とし、未束縛リソースと未所有素材を拒否する。
- Node v24.19.0で29件通過。識別子、完全ZIP保持、固定例10の生成履歴の拒否、出力上限を確認した。Python、型検査、全スキーマ適合性は未実施。
- 次は独立したスナップショットZIPを親OSTFPに束縛する明示的な同梱経路を実装し、Readerで音楽状態を照合する。正式リリース準備は継続中。

## 2026-11-27 — M5の5.4逆投影の外部来歴文書

- 固定5.4.0のReproducibility 1.0に沿い、両SDKで逆投影を再現して全メンバーを照合した後、元ZIPと5.4 ZIPの識別子・依存関係、5.4 Scoreのpinを外部文書に記録する。URIを明示し、実行・観測・再現性の主張は発行しない。
- Node v24.19.0で29件通過。文書の版、Scoreと両ZIPの識別子、参加者表の不一致、出力上限を確認した。Python、型検査、全スキーマ適合性は未実施。
- 次はGenerative Music 1.1のContextとsnapshot-projectに沿い、旧要求や候補を引き継がない新規の生成コンテキストの発行を実装する。正式リリース準備は継続中。

## 2026-11-27 — M5の5.4準備済みセッションの独立照合

- 両SDKで、呼び出し側が指定した元の試作ZIPと参加者表から逆投影を再実行し、5.4 ZIPの全メンバーとManifestを照合する。結果には両ZIP、両セッション文書、5.4 Scoreの識別子と元Visitの開始位置を返す。
- Node v24.19.0で29件通過。担当Trackの異なる参加者表の拒否と、準備済みセッション1件・保存Render2件の混在パッケージを確認した。Python、型検査と全スキーマ検証は未実施。
- 次は固定5.4のGenerative Music 1.1とReproducibility 1.0を参照し、投影後の状態に対する新規証拠の発行条件を整理する。正式リリース準備は継続中。

## 2026-11-27 — M5のDistributed 0.7の5.4 OSTFP同梱

- 両SDKの逆投影に準備済みセッションの明示再発行を追加した。指定された参加者を使い、元文書と同じパスに新版文書を格納する。Manifestのfamily、version、SHA-256を更新し、投影後のScoreと束縛を5.4のReaderで再検査する。元ZIPとVisit開始位置は結果に保持する。
- Node v24.19.0で29件通過。Manifest宣言、文書ハッシュ、Readerの再読込、明示入力なしの拒否、試作証拠の阻害理由を確認した。Python、型検査と全スキーマ検証は未実施。
- 次は元ZIPと指定参加者表を使い、準備済みスナップショットの逆投影を独立に照合する。Renderとセッションを共に持つパッケージも対象とする。正式リリース準備は継続中。

## 2026-11-27 — M5のDistributed 0.7 prepared再発行

- 固定5.4.0の schema/ostf-distributed-session-0.7.schema.json の snapshot、participant、position を参照し、両SDKに独立したpreparedスナップショットの作成を追加した。呼び出し側が参加者と担当Trackを指定する。試作の権限者と有限計画、投影後Scoreの完全バイトを照合する。時計情報は生成せず、Visit開始の情報と元のZIP・文書識別子はAPI結果に保持する。
- Node v24.19.0で29件通過。発行文書の項目、Visit位置、Scoreバイト不一致、権限者欠落と不明なTrackの拒否を確認した。Python、型検査、全スキーマ検証は未実施。
- 次は明示的に再発行した文書を5.4 OSTFPへの逆投影に組み込み、Manifest束縛と再読込を検査する。正式リリース準備は継続中。

## 2026-11-27 — M5の変換不能な同梱文書の保全

- 両SDKに、5.4へ変換できない同梱文書の抽出APIを追加した。元ZIPと文書それぞれの完全バイト識別子、文書バイト、阻害理由を返す。抽出文書の合計バイト上限を別に適用する。
- Node v24.19.0で29件通過。3文書の順序と完全バイト、識別子、コピーの独立性、上限ちょうどと1バイト超過、該当文書のない場合を確認した。Pythonと型検査は未実施。
- 次は固定Distributed 0.7スキーマと照らし、prepared状態から旧版スナップショットを明示的に再発行するための時計・参加者の入力を確定する。正式リリース準備は継続中。

## 2026-11-27 — M5の5.4同梱文書の事前検査

- 両SDKで、試作のDistributed Session、生成証拠、再現性証拠について、役割・版・メンバーパス・Manifest上の位置を持つ変換阻害理由をまとめて返す。逆投影のWriterも同じ診断を利用する。
- Node v24.19.0で29件通過。三種の文書が同じ入力にある場合の診断とWriterの拒否、対象文書のない入力を確認した。Pythonと型検査は未実施。
- 次は、能動的な旧版文書へ再発行できない文書を、元ZIP・メンバーの識別子付きで保全する抽出結果を実装する。正式リリース準備は継続中。

## 2026-11-27 — M5のRender逆投影の一括照合

- 両SDKで、一つの元試作ZIPを使って投影来歴のある複数Renderを検査する。各来歴の診断を収集し、パッケージの逆投影とメンバー照合は最大1回。パッケージ全体に差があれば一致を認定しない。
- Node v24.19.0で複数Renderと、PCMを差し替えてProduction・Manifestのハッシュを整合させたケースを検査した。5.4 Audio Model Validatorでは検出されない差し替えを来歴照合が検出した。Python、型検査、音響検証は未実施。
- 次は試作の証拠文書とセッションを5.4へ変換できる条件を整理し、変換できない場合に文書単位で理由を返す。正式リリース準備は継続中。

## 2026-11-27 — M5のRender逆投影の独立照合

- 両SDKに指定Renderの照合APIを追加した。元の試作ZIPのSHA-256と長さを最初に確認し、逆投影を再実行する。5.4側はZIPの格納順に依存せず、全メンバーとManifestの完全バイト識別子を照合する。差があれば最初の不一致パスを返す。
- Node v24.19.0の型変換で29件通過。正しい根拠、別の元ZIP、メンバー並べ替え、投影後のManifest変更を確認した。Python、型検査と音響検証は未実施。
- 次は複数Renderの照合診断へ広げ、Manifest内のハッシュを更新した素材差し替えも確認する。正式リリース準備は継続中。

## 2026-11-27 — M5の保存Renderの5.4逆投影

- 固定5.4.0 COMPLETE_MANUAL §9 AUDIO-RENDER-01 に沿い、両SDKでreadyの保存Renderを5.4 Scoreへ再束縛する。新しいIDとstored-output-onlyを設定し、素材は完全バイトで保持する。来歴は正確な試作ZIPの識別子とRender参照で表現する。既知の旧来歴は元ZIPに残し、未知のRender拡張は拒否する。
- Node v24.19.0の型変換で29件通過。Score編集済みRenderの逆投影、5.4 Scoreのpin、素材の完全バイト、5.4 Audio Model Validatorの結果を確認した。Python、型検査、音響検証は未実施。
- 次は呼び出し側から渡された試作ZIPを使い、投影済みRenderの来歴と素材束縛を独立して照合する。正式リリース準備は継続中。

## 2026-11-27 — M5の試作OSTFP 5.4への逆投影

- 両SDKに現在の試作OSTFPから5.4のパッケージを生成する処理を追加した。Production、Expression、Portable DSPの版とScore束縛を更新し、必要なProductionのハッシュとManifestの文書ハッシュも更新する。素材・設定ペイロードは完全バイトで保持する。履歴のIDは結果に返し、元アーカイブはそのまま保持する。
- Node v24.19.0の型変換で29件通過。素材の保持、文書間の再束縛、履歴除外、試作生成証拠の拒否を確認した。Python、型検査、全スキーマ適合性は未検証。
- 次は保存Audio Model Renderの旧版束縛と来歴の表現を策定し、対応できるRenderの逆投影を実装する。正式リリース準備は継続中。

## 2026-11-27 — M5の単体Core 5.4への逆投影

- 両SDKに単体試作Scoreの逆投影を追加。5.4候補を既存の順方向移行に通し、試作入力の完全バイトが再現できる場合に出力する。入力と出力の識別子を返し、未知の拡張トークンを保持する。5.4旧原本の完全復元やOSTFPの逆投影は別工程。
- Node v24.19.0の型変換で29件通過。拡張と空白の保持、両成果物の識別子、再現できない版トークンの拒否を確認した。Python、型検査、全スキーマ・全プロファイルの適合性は未検証。
- リリース判定は保留。STATUS.jsonの正式規格定義・スキーマ発行は未達で、M5のOSTFP逆投影とM6のStudio統合・言語展開にも残作業がある。次はProduction・Expression・Portable DSPを含む限定OSTFPについて、現在状態の旧版束縛を再構成できる条件を実装する。

## 2026-11-27 — M5のVisitミュートオートメーション

- 固定5.4.0 COMPLETE_MANUAL §9.1 AUDIO-PLAY-01 に沿い、両SDKで参加regionのミュート変化点を上限内で検査する。通常regionでは保存時のミュートをStep値で上書きでき、Comp出力の選択はVisitに従う。有効なRenderに参加regionのミュートレーンがあれば区間付きで報告する。
- Node v24.19.0の型変換で29件通過。保存時にミュートの出力が [1, 2) だけ有効になる場合と、全区間でミュートのままの場合を確認した。Python、型検査と音響検証は未実施。
- 次は正式リリース条件をプロファイルごとの実装・検証実績と照合し、旧版への変換と互換性確認の残作業を進める。

## 2026-11-27 — M5のVisit区間診断と未解決計画

- 固定5.4.0 COMPLETE_MANUAL §9.1 AUDIO-PLAY-01 に沿って、両SDKの試作版に Render ID、Edit Plan ID、元Score Tick、失敗したVisit相対の半開区間を含む例外を追加した。未選択Compに保存された未解決計画の出力を保持し、Visitで選択される時点に再生条件を判定する。
- Node v24.19.0の型変換で29件通過。置換出力と原音が重複する区間 [1, 2) と、同じ区間で未解決計画の出力が選択されるケースを確認した。Python、型検査と音響検証は未実施。
- 次は参加regionのmute automationがあるVisitについて、AUDIO-PLAY-01が禁止する有効化と、検査可能な非選択区間を扱う。正式リリース準備は継続中。

## 2026-11-27 — M5のPerformance Visit区間検査

- 固定5.4.0 COMPLETE_MANUAL §9.1 AUDIO-PLAY-01 に沿い、両SDKの6.0試作OSTFPに有限Visitの保存Render選択検査を追加した。Visitの区間境界と参加regionの開始・終了で分割する。参加regionのmute automationを含むケースは未対応とし、比較数と検査区間数に上限を適用する。
- Node v24.19.0の型変換で29件通過。Visit開始時には成立し、後続のComp出力開始時に原本が重複するケースと、区間上限の拒否を確認した。Python、型検査、音響検証は未実施。
- 次は失敗したVisit相対区間とRender IDを診断に付け、未解決計画がVisit切替で有効にならないか検査する。正式リリース準備は継続中。

## 2026-11-27 — M5の5.4 Audio Model Validator

- 固定5.4.0 COMPLETE_MANUAL §4・§9に基づき、両SDKに ostfp-5.4-audio-model の検査範囲を追加した。Renderの必須依存元と追加ピンを照合し、試作で扱えないdeltaの配置を未対応として報告する。
- Node v24.19.0 の型変換で29件が通過した。正しい5.4 Render、追加入力、素材・Scoreの古いピン、対応範囲外のdelta配置を検査した。Python、型検査、完全なスキーマ適合性と音響検証は未実施。
- 次は有限のPerformance Visit内で保存Renderの選択が変わる境界を扱う。正式リリース準備は継続中。

## 2026-11-27 — M5のRender証拠の複数段階照合

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01と試作の保存Render再発行契約に沿い、両SDKに履歴を段階的に照合するAPIを追加した。個別ZIPの上限に加え、段数、履歴ZIPの合計バイト数、展開量の合計に上限を適用する。各段階で既存の証拠検査を再利用し、直前の履歴を一度だけ開く。5.4到達、由来リンクのない記録への到達、照合の中断を区別する。
- TypeScriptでScore編集2回と5.4移行の3段階を照合し、段数・ZIP合計・展開量合計の制限と、途中の改変で開いた段階の診断を確認した。Node v24.19.0の型変換で29件が通過した。Python、型検査、スキーマ適合性、音響検証は未実施。
- 次は同じ意味検査を5.4のAudio Model Validatorで利用できるようにし、固定版の仕様と試作固有の制限を区別して診断する。正式リリース準備は継続中。

## 2026-11-27 — M5のScoreメタデータ編集後のRender証拠照合

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01と試作のRender再発行契約に沿い、両SDKに個別照合APIと一括Validatorを追加した。編集前の試作OSTFPを独立した上限内で開き、Writerと同じ処理で許可されたScoreの1フィールドとProductionを再構成する。完全バイト識別子、Production素材束縛、保持した履歴を比較する。Validatorは対象文書とJSON Pointerを返す。
- TypeScriptでタイトル・副題の正常な照合、履歴上限の超過、Scoreの第二フィールドの変更、旧Render IDのすり替えを確認した。Node v24.19.0の型変換で29件が通過した。Pythonの実行、型検査、スキーマ適合性と音響検証は未実施。
- 次は複数のScore編集と5.4からの移行を含むRenderの証拠を、全体上限付きでたどり、どの段階で検査を打ち切ったかを報告する。正式リリース準備は継続中。

## 2026-11-27 — M5のScoreメタデータ編集と保存Render再発行

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01と試作の履歴契約に沿い、両SDKの試作Scoreタイトル・副題編集に明示的なRender再発行を追加した。編集前の試作OSTFP全体を新しい履歴メンバーに保持し、既存の5.4移行履歴を維持する。保存Renderがready計画に属し、他のRender拡張の確認を要しない場合、新IDとScore pin、`stored-output-only`、編集前記録への参照を設定する。旧参照と元素材のバイトは保持し、出力ZIPを再検査する。
- 両SDKに試作版の履歴スナップショットを独立した上限で開くAPIを追加した。TypeScriptで既存の5.4移行証拠を持つパッケージの題名編集、履歴のない試作パッケージの副題編集、新旧のScore pin、元ZIPと素材の一致、履歴の上限超過を確認した。Node v24.19.0の型変換で29件が通過した。Python、型検査、スキーマ適合性、音響検証は未実施。
- 次は `org.ostf.render-score-edit` の証拠を検証するAPIとValidator診断を追加し、Scoreの許可された1フィールド、Production、素材、編集前Renderとの対応を検査する。正式リリース準備は継続中。

## 2026-11-27 — M5のAudio Model付きOSTFPのメタデータ編集

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01と試作の証拠・履歴契約に沿い、両SDKの試作Score編集で、保存Renderを持たないAudio Modelを保持しながらタイトル・副題と参照SHA-256を更新する。副題は追加、置換、削除を明示できる。素材、Audio Modelのトークン、元ZIPと履歴を維持して再読取する。保存Renderのある場合はScore編集を確認対象とし、別経路でManifest題名を変更できる。証拠文書がない場合は空のID指定を受け付ける。
- TypeScriptで、Audio Model付きScoreの題名と副題の追加・空文字への置換・削除、Production・素材・履歴の保持、証拠の再発行を確認した。保存Render付きのManifest題名を変えた後も移行証拠の照合が通り、Score編集は拒否された。Node v24.19.0の型変換で29件が通過した。Python、型検査、スキーマ適合性と音響検証は未実施。
- 次は保存Render付きのScoreメタデータ変更について、現行の試作OSTFPを履歴に保持し、再発行先を明示した場合に限定して対応範囲を設計・実装する。正式リリース準備は継続中。

## 2026-11-27 — M5の解析・編集計画の置換系譜

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §2 AUDIO-ID-02とAudio Model 1.0.0のAnalysis・EditPlanに沿い、両SDKで `supersedesAnalysisIds` と `supersedesPlanIds` の対象、重複、循環を照合する。前任記録が無効なら、後続の計画や保存Renderを保留して元の診断を返す。旧スナップショットの参照は履歴の連続性を表し、新計画の音声素材pinを自動で増やさない。試作スキーマは既存の5.4構造を継承済み。
- TypeScriptで解析・計画それぞれの循環、欠落した前任、循環の子孫、独立したRenderの古いScore pin、5.4からの正常な系譜の保持移行を確認した。Node v24.19.0の型変換で29件が通過した。Python、型検査、スキーマ適合性は未実施。
- 次はAudio Modelを含む試作OSTFPの明示的なScoreメタデータ編集を検討し、保存Render・履歴証拠・Productionのpinを維持できる範囲を実装する。正式リリース準備は継続中。

## 2026-11-27 — M5のAudio Model Object関連と系譜

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §2 AUDIO-ID-01・AUDIO-ID-02と§5、Audio Model 1.0.0のObject・共通EntityRefに沿い、両SDKの試作読取・移行で `relatedEntities`、`parentObjectIds`、`supersedesObjectIds` を扱う。型付き参照を同じScoreとProductionの組で解決し、Audio操作IDは所有計画を照合する。親・置換関係を合わせた循環を検査し、無効な祖先の診断を依存する保存Renderに伝える。試作スキーマの3フィールド制限を撤廃した。
- TypeScriptでCore Note、Production素材、計画内で同じIDを持つ操作の参照、5.4からの移行、所有計画の不一致、親・置換の混在する循環と祖先欠落を確認した。Node v24.19.0の型変換で29件が通過し、試作スキーマ17件を生成した。Python、型検査、スキーマ適合性は未実施。
- 次は解析・編集計画の置換系譜と循環を検査し、Render検査で依存する前任記録の状態を報告する。正式リリース準備は継続中。

## 2026-11-27 — M5の保留Renderと原因の報告

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §3 AUDIO-SRC-01、§9 AUDIO-RENDER-01に沿い、両SDKのValidator結果に保留RenderのID、Production内の位置、原因診断を追加した。欠落した親ソースを参照する配列要素は個別の位置で報告し、循環とその子孫はソース系譜の診断を共有する。既知の依存エラーを伝播させ、Render自体の検査で見つかったエラーは通常の診断として返す。
- TypeScriptで無効なソースとその子、Object、Representation、循環とその子、欠落した親のケースを確認した。5件の保留Renderが原因診断を指し、独立したRenderの古いScore pinは通常の診断に残った。Node v24.19.0の型変換で29件が通過した。Python、型検査、スキーマ適合性、音声処理は未実施。
- 次は試作読取と移行で未対応のAudio Model Objectの型付き関連、親・置換関係を扱い、保留Renderの依存追跡に接続する。正式リリース準備は継続中。

## 2026-11-27 — M5の保存Render依存単位の検査

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §3–4、§8–9 AUDIO-RENDER-01に沿い、両SDKの試作Validatorで無効なソース系譜、解析、Object、Representation、計画をID単位で追跡する。原因の診断を保持し、既に無効と判明した依存から派生する参照欠落の重複報告を抑える。別の計画に属する保存Renderの検査は継続する。通常の読取は最初のエラーで停止する。
- TypeScriptで、素材識別子の不一致、Objectと波形の範囲超過を報告し、影響を受ける3件の保存Renderを保留しながら独立したRenderの古いScore pinを検出した。Node v24.19.0の型変換で29件が通過した。Python、型検査、スキーマ適合性は未実施。
- 次はValidator結果に保留したRenderのIDと最初の無効依存を記録し、元の診断にたどれるようにする。Audio Modelの検査全域と正式リリース準備は継続中。

## 2026-11-27 — M5のAudio Model独立診断

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §4の解析プロキシ、§7 AUDIO-DEC-01、§8 AUDIO-EDIT-01・AUDIO-WARP-01に沿い、両SDKでプロキシ変換、分解の再構成証拠、編集操作の参照・アンカーに位置を付けた。Validatorはプロキシごと、分解ごと、操作ごとの独立した検査を継続する。無効なプロキシや編集操作を含む場合は依存する保存Renderの検査に進まない。通常の読取は従来どおり最初のエラーで停止する。
- TypeScriptで同じOSTFPのプロキシ行列、分解の比較フレーム数、ゲイン操作の3件をまとめて報告し、後続のRender診断を抑止することを確認した。ワープの出力アンカーにも診断位置を確認した。Node v24.19.0の型変換で29件が通過した。Python、型検査、スキーマ適合性、音声処理は未実施。
- 次はエラーのあるソース・Object・Representationを依存単位で扱い、有効な枝の保存Render検査を続けられるようにする。正式リリース準備は継続中。

## 2026-11-27 — M5のネイティブAudio Model診断

- 固定5.4.0のAudio Model 1.0.0、`docs/COMPLETE_MANUAL.md` §3の素材・フレーム範囲および§9 AUDIO-RENDER-01・AUDIO-PLAY-01に沿い、両SDKの試作OSTFPのAudio Model検査にProductionメンバーのパスとJSON Pointerを付けた。素材束縛とSHA-256、ソース範囲、保存RenderのScore pin・素材pin・選択にフィールド位置を付け、その他のAudio Model診断は親オブジェクトを指す。Validatorはネイティブ読取と検査を共有し、最初に検出したAudio Modelのエラーを返す。
- TypeScriptで素材束縛の欠落、SHA-256不一致、波形範囲の超過、古いRenderのScore pin、deltaの保存選択違反の位置を確認した。Node v24.19.0の型変換で29件が通過した。Python、型検査、スキーマ適合性、音声処理は未実施。
- 次は解析プロキシ・分解・非破壊編集操作の診断位置を細分化し、独立した複数の問題を報告できる範囲を広げる。正式リリース準備は継続中。

## 2026-11-27 — M5の保存Render移行Validator

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01と `spec/6.0/NATIVE_MIGRATION_DRAFT.md` の証拠契約に沿い、両SDKのValidatorに保存Render移行の一括照合を追加した。明示された履歴参照を列挙し、元OSTFPは別の上限で一度だけ読み、Score・Productionと素材束縛を照合する。診断には文書パスとJSON Pointerを載せる。例えば履歴を取り違えたRenderはその参照フィールド、履歴の上限超過はManifestの履歴エントリーを指す。
- TypeScriptで正常な照合、参照先の取り違え、履歴上限、Productionの変更、素材束縛の欠落を検証した。Node v24.19.0の型変換で29件が通過した。Python、型検査、スキーマ適合性、音響検証は未実施。
- 次はネイティブOSTFPのAudio Model本体の検査に文書パスとJSON Pointerを加え、移行証拠以外の素材不一致や範囲違反もValidatorで追跡できるようにする。正式リリース準備は継続中。

## 2026-11-27 — M5の保存Render移行証拠の照合

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01と試作の履歴・Render拡張規則に沿い、両SDKに移行証拠の検査を追加した。指定上限で元OSTFPを開き、元から再構成したScore・Productionを現行文書の完全バイト識別子と照合する。検査済みのProduction素材束縛を元と照合し、元Render ID、履歴と出力の識別子を返す。移行処理と再構成で同じトークン編集を使い、拡張のJSON表記を両SDKでそろえた。
- TypeScriptで正常な照合、履歴上限、履歴IDの取り違え、Manifestを更新したProduction変更の拒否を確認した。Node v24.19.0の型変換で29件が通過した。Python、言語間での照合、型検査、スキーマ適合性、音響検証は未実施。
- 次は保存Renderの検査結果をValidatorに統合し、元文書、現行Score、依存素材の診断に文書パスとJSON Pointerを付ける。正式リリース準備は継続中。

## 2026-11-27 — M5の保存Renderの明示的な移行

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01、Audio Model 1.0.0のRender・Extensionsと試作の履歴規則に沿い、両SDKに明示指定での保存Render再発行を追加した。元のScore pin、計画、素材、リージョンを試作検査で照合し、対応範囲のready計画に限る。移行先は新IDとScore pin、`stored-output-only` を持ち、`org.ostf.render-migration` に元履歴、Productionパス、Render ID、Score pinを記録する。元の完全ZIPと音声素材は維持し、SDKは新しい音声を生成しない。既存Render拡張や未解決計画は確認対象とする。
- TypeScriptで明示指定、ID衝突回避、元ZIPを開いての証拠照合、音声バイト一致、古いpinの拒否を確認した。Node v24.19.0の型変換で29件が通過した。Python、型検査、スキーマ適合性と音響再検証は未実施。
- 次は履歴参照を第三者が検証できるSDK経路を追加する。参照元と移行先の記録および素材を照合し、改変や履歴の取り違えを区別する。正式リリース準備は継続中。

## 2026-11-27 — M5のAudio Model移行とVisitのComp切替

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01、Audio Model 1.0.0、`spec/6.0/NATIVE_MIGRATION_DRAFT.md` の履歴規則に従い、両SDKの自動移行に保存RenderのないAudio Modelを追加した。移行前に元の素材束縛・Audio Modelを試作読取規則で検査し、移行後も同じ規則で開く。Audio ModelのJSONトークン、素材、元OSTFPの完全バイトを維持する。独立したScore SHA-256を持つRenderは確認対象のままとした。
- TypeScriptで分解と非線形処理素材の移行、元OSTFPと音声の完全バイト一致、Render付きの移行保留を確認した。VisitのComp指定で置換が有効になり、別チャンネルの元リージョンが残る場合も拒否した。Node v24.19.0の型変換で29件が通過した。Python、型検査、スキーマ適合性は未実施。
- 次は保存Render付き移行について、旧Scoreに束縛された証拠を履歴から参照したまま、移行先の新しいRender記録を明示的に発行する条件を扱う。正式リリース準備は継続中。

## 2026-11-27 — M5の差分Renderと再生位置の検査

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §9.1 AUDIO-PLAY-01、Audio Model 1.0.0のRenderとProduction Session 0.7.0のaudioRegionに沿い、両SDKでdeltaの元・出力リージョンをチャンネル・開始Tick・長さで一対一に対応付ける。native配置、範囲・サンプルレート・チャンネル数、出力の0 dB・フェードなしを照合し、差分出力が選択される場合は元も選択する。宣言されたグリッドを検査し、信号の位相は実測しない。
- 通常の再生位置とPerformance Plan Visitの指定位置で、同じProduction選択を使ってdeltaとreplacementの参加リージョンを検査する。TypeScriptで両経路のdelta受理と、元のミュート、ゲイン、配置不一致の拒否を確認した。Node v24.19.0の型変換で29件が通過した。Python、型検査、スキーマ適合性、音声加算、Visit全域の検証は未実施。
- 次はVisitのComp切替で差分・置換の依存が崩れる負例を追加し、Audio Modelを含む5.4からの移行で元のRender証拠を保持する方針を実装する。正式リリース準備は継続中。

## 2026-11-27 — M5の不透明表現、未解決計画と保存時の再生選択

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §6 AUDIO-REP-01、§8、§9 AUDIO-PLAY-01 とAudio Model 1.0.0のRepresentation・EditPlan・Renderを参照した。両SDKと試作スキーマでopaque素材、エンジン情報、未解決計画を保持する。未解決リストにある欠落対象は元のIDを保持する。既知の素材pinは照合し、未解決計画の保存Renderはコン管理やミュート自動化による起動を避けるため、ミュートされた通常リージョンを出力に要求する。
- 既存のProductionの保存選択を使い、置換出力を選んだ状態で元リージョンが同時に選ばれる場合や、対象にミュート自動化がある場合を拒否する。Visit単位の再生可否、delta、実際の再生・音声演算は今後の対象。
- TypeScriptでopaque素材の完全バイト保持、置換と元音声の同時選択の拒否、未解決計画の保存Renderの非アクティブ時の受理とアクティブ時の拒否を確認した。Node v24.19.0の型変換で29件が通過し、試作スキーマ17件を生成した。Python、型検査、スキーマ適合性は未実施。
- 次は保存されたdeltaレンダーの区間・チャンネル・サンプルグリッドと、Performance Plan Visitにおける選択を検査する。Audio Model付き5.4の自動移行と正式リリース準備は未完了。

## 2026-11-27 — M5のエンジン操作と能力宣言の検査

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §8–10、`schema/ostf-audio-model-1.0.schema.json` のEngine・Operation・ProcessorDeclarationと共通スキーマのCapabilityRequirementに沿い、両SDKでエンジン操作、機能・版・操作・素材ドメイン、設定とパラメーターのManifest束縛を検査する。操作の両素材を保存Renderの `dataInputs` に含める。試作リーダーでは読み取り要件に対応する機能版を照合し、未知のread要件はpreserve指定時に保存する。render要件やプロセッサの自己申告から実行可否は推定しない。
- TypeScriptで独自render要件付き計画を読み込み、素材の欠落、Renderのpin欠落、未知のread要件のreject、素材ドメインの重複を拒否し、preserve指定を受理した。Node v24.19.0の型変換で29件が通過し、試作スキーマ17件を生成した。Python、型検査、スキーマ適合性、エンジン実行、代替再生は未実施。
- 次はopaque Representationと未解決EditPlanを保存し、選択できる保存Renderと再生条件の検査を進める。Audio Model付き5.4の自動移行、正式リリース準備は未完了。

## 2026-11-27 — M5の音源分解と再構成証拠の検査

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §7 AUDIO-DEC-01 と `schema/ostf-audio-model-1.0.schema.json` のDecomposition・Component・ReconstructionEvidenceに沿い、両SDKで解析と仮説、構成波形の対象とサンプルレート、選択チャンネルに対応する行列、残差の一意性、比較フレーム数、非線形処理素材のManifest束縛を検査する。試作スキーマで分解を許容した。
- TypeScriptの試作OSTFPで未選択の仮説に属する分解と線形・非線形の記録を読み込み、複数残差、行列の寸法不一致、比較フレーム数の不一致、非線形処理素材の欠落を拒否した。Node v24.19.0の型変換で既存2ファイル29件が通過し、試作スキーマ17件を生成した。Python、型検査、スキーマ適合性、PCMによる再構成の実測は未実施。
- 次はエンジン操作と必須処理能力の宣言、保存レンダーの追加依存を扱う。5.4のAudio Model自動移行と正式リリース準備は未完了。

## 2026-11-27 — M5の曲線・STFTマスクと編集操作の参照検査

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §6.1 AUDIO-CURVE-01、§6.2、§8 AUDIO-EDIT-01、§9 と `schema/ostf-audio-model-1.0.schema.json` のCurve・Stft・Representationに沿い、両SDKで曲線の単位と元フレーム、STFTの変換次元、マスクの実バイト長と値域、窓素材を検査する。pitch-curve、gain-curve、spectral-maskの対象と単位・範囲を照合し、保存Renderにマスクと窓素材のpinを求める。
- TypeScriptの試作OSTFPで曲線の終端nullとマスクの読取、単位不一致、空の無パディング変換、1を超える係数、Renderの素材pin欠落の拒否を確認した。Node v24.19.0の型変換で既存2ファイル29件が通過し、試作スキーマ17件を生成した。Pythonの実行、型検査、スキーマ適合性、音声処理は未実施。
- 次はDecompositionの残差、素材、チャンネル行列、再構成の証拠を照合する。エンジン操作、分解の信号検証、5.4のAudio Model自動移行、正式リリース準備は残る。

## 2026-11-27 — M5の非破壊編集計画の操作検査

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §8 AUDIO-EDIT-01、AUDIO-WARP-01、§9 と `schema/ostf-audio-model-1.0.schema.json` のOperation・WarpAnchorに沿い、両SDKと試作スキーマでgain、pitch-shift、formant-shift、reverse、time-warp、replaceの宣言を扱う。計画内ID、対象と仮説、元フレーム座標、単調な時刻アンカー、置換波形のサンプルレート、保存Renderの入力pinを照合する。
- TypeScriptの試作OSTFPでgain・time-warp・replaceを含む計画を読み込み、置換素材のpin欠落、仮説の未指定、同じ対象へのreverseとtime-warpの併用、単調性違反を拒否した。Node v24.19.0の型変換で既存2ファイル29件が通過し、試作スキーマ17件を生成した。Pythonの実行、型検査、スキーマ適合性は未実施。
- 次は波形以外のRepresentationと、pitch-curve、gain-curve、spectral-maskの単位・座標・依存を扱う。操作の実行、再生選択の検査、5.4のAudio Model自動移行、正式リリース準備は未完了。

## 2026-11-27 — M5の解析プロキシと保存Renderの依存検査

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §4、§9 と `schema/ostf-audio-model-1.0.schema.json` のAnalysisProxyに沿い、両SDKで素材の系譜、既約有理数、フレーム位置、チャンネル行列を検査する。試作の判定は変換元が直接の親で、最後のプロキシフレームの写像が変換元の半開区間内にある場合を扱う。両素材を保存Renderの入力pinに含める。スキーマから `proxyMaps` の空配列制約を外した。
- TypeScriptの `bytes.test.mjs` 21件がNode v24.19.0の型変換で通過した。正の半フレーム差の宣言を受理し、元音声の終端に達する変換、非既約分数、行列不整合、入力pinの欠落を拒否した。試作スキーマ17件を生成した。Pythonの実行、型検査、スキーマ適合性、信号の変換結果の確認は未実施。
- 次は固定5.4.0のOperation定義を参照し、最初の非破壊編集操作を試作読取経路に追加する。編集処理の実行、5.4のAudio Model自動移行、正式リリース準備は未完了。

## 2026-11-27 — M5の保存Renderとエンジン設定の束縛

- 固定5.4.0の `docs/COMPLETE_MANUAL.md` §9 AUDIO-RENDER-01 と `schema/ostf-audio-model-1.0.schema.json` の Engine・DataBinding に沿い、両SDKで解析・レンダーの設定素材のManifest束縛と、宣言された設定SHA-256を検査する。計画が参照する解析とレンダー自身の設定素材を `dataInputs` に要求し、試作スキーマで設定素材を許容した。
- 5.4.0の `examples/05-dsp-fallback.ostfp` のWAVを基に、別のWAV、入出力リージョン、設定JSONを持つ試作OSTFPを組み立てた。TypeScriptで保存Renderの受理、出力バイトの復元、入力や設定のpin欠落と古い設定SHA-256の拒否を確認した。Node v24.19.0の型変換で `bytes.test.mjs` 21件が通過し、試作スキーマ17件を生成した。型検査、Python、スキーマ適合性の実行は未実施。
- 次は `AnalysisProxy` の変換座標と入出力依存を照合する。編集操作と再生選択の検証、5.4からのAudio Model自動移行、正式リリース準備は未完了。

## 2026-11-27 — M5のAudio Model解析と保存レンダーの参照検査

- 固定5.4.0の `schema/ostf-audio-model-1.0.schema.json` の Analysis、Hypothesis、EditPlan、Render と `COMPLETE_MANUAL.md` のAudio Model節に沿い、TypeScriptとPythonに解析の入力区間、仮説グループの選択、推定Objectの解析・仮説の対応検査を追加した。
- 試作スキーマと両SDKで、操作が空のready計画に範囲を限定した。保存されたpre-channel replacement Renderには現行ScoreのSHA-256、計画・解析が使う素材のダイジェスト、別の出力素材、Productionの入力・出力リージョン参照を照合する。出力区間が保存出力の範囲内に収まることを検査する。
- Node v24.19.0の型変換とソース直接読み込みで既存2ファイル計29件が通過した。フィクスチャで解析・計画の読み込み、二重選択の拒否、古いScoreピンの拒否を確認した。スキーマ組み立ては17件出力。TypeScriptの型検査、Pythonの実行、スキーマの適合検証、完全なRender受理経路の動作確認は未実施。
- 次は実素材とProductionリージョンを含む保存Renderの受理・拒否の例を整え、プロキシ、構成依存、編集操作へ進む。レンダリング、再生判断、5.4のAudio Modelの自動移行、正式リリース準備は未完了。

## 2026-11-27 — M5のAudio Model素材とフレーム範囲検査

- Audio Model 1.0.0のSource、SourceRange、Object、Representationを参照し、両SDKで試作OSTFPの音声素材束縛、SHA-256、フレーム・チャンネル範囲、ソースの系譜、波形参照を検査する。スキーマ組み立てにAudio Modelの試作範囲を追加した。解析、編集プラン、Renderや5.4からの自動移行は未対応。
- Node 24.19.0のソース実行で29件が通過した。固定例05の実WAVを使い、最終1フレームと元バイト、未束縛素材、異なるSHA-256、フレーム超過の拒否を確認した。17スキーマとライセンスを生成した。Python実行、TypeScript正式型検査、Ajv全面検証、音声デコードは未実施。
- 次はAnalysis・Hypothesisと保存Renderの参照を検査する。

## 2026-11-27 — M5のTime Map補間

- Musical Model 1.0の線形補間契約に基づき、両SDKで単体Scoreと試作OSTFPの選択済みTime Mapを評価するAPIを追加した。アンカー範囲内で既約有理数を返し、整数丸めや外挿は行わない。音声時計の評価にはOSTFPの所有関係検査を用いる。
- Node 24.19.0のソース実行で28件が通過した。`1/3` と `1/2` の中点 `5/12`、両境界、同じScoreの単体・パッケージ評価の一致、範囲外・古いMap・未約分入力の拒否を確認した。Python実行、TypeScript正式型検査、Ajv全面検証は未実施。
- 次はAudio Modelの音声素材、セグメントと保存された結果の証拠を検査する。

## 2026-11-27 — M5のMusical Model時間宣言検査

- Musical Model 1.0のClock・TimeMap・OccurrenceおよびCommon 1.0のRationalを参照した。両SDKでPPQ、時計の所有者、音声時計の実素材宣言、有限計画のVisit、既約有理数と両軸の単調性を検査する。時間を補間・外挿しない。
- Node 24.19.0のソース実行で28件が通過した。作例の元バイト保持、PPQ不一致、未定義Visit、逆行アンカーと未約分の拒否を確認した。Python実行、TypeScript正式型検査、Ajv全面検証と実際の時間投影は未実施。
- 次は指定された有効なTime Mapの区間内だけで、正確な補間を行うAPIを追加する。

## 2026-11-27 — M5の楽譜イベント範囲とModel Relation検査

- Notation 1.0のEvent・GraceとMusical Model 1.0のRelationを参照し、両SDKで有理数の小節内範囲、装飾音アンカーの循環・順序、提案・確定Relationの型付き参照を検査する。古いRelationなどは元バイトを保持する。
- Node 24.19.0のソース実行で28件が通過した。`11/3 + 1/3` が小節末尾に収まる例、超過、循環アンカー、存在しないTime Map参照、古いRelationのバイト保持を確認した。Python実行、TypeScript正式型検査、Ajv全面検証は未実施。
- 次はMusical ModelのClock、Time Map、Occurrence自体の検査を進める。

## 2026-11-27 — M5の型付き参照とNotationアンカー検査

- Common 1.0のEntityRefとMusical Modelの解決表、Notation 1.0のAnchor、Interchangeの対応状態を参照した。両SDKでNotationのLayoutおよびInterchangeの有効な対応先を型・ID・所有者で照合し、Notationの記号・スパン・ナビゲーションのアンカーを検査する。
- Node 24.19.0のソース実行で28件が通過した。Core NoteのClip所有者、範囲内の小節末尾と範囲外アンカー、古いマッピングのバイト保持を確認した。Python実行とTypeScript正式型検査、Ajv全面検証は未実施。
- 次はNotationイベントそのものの有理数範囲とMusical Model Relationの参照を検証する。

## 2026-11-27 — M5のNotationとInterchange参照検査

- 基準版Notation・Interchange 1.0.0の構造と所有・素材保持の規則を参照し、両SDKにPartとStaff・Voice・Measure・Eventの関連、一部のCore・Model参照、Interchangeの元ファイルと保存断片のSHA-256と束縛検査を追加した。
- Node 24.19.0のソース実行で28件が通過した。作例で楽譜の所有関係不一致、Interchange宣言ハッシュの不一致、保存素材の未束縛の拒否、正しい素材の完全バイトを確認した。Python実行、TypeScript正式型検査、Ajv全面検証は未実施。
- 次はCoreの所有関係を使う共有EntityRef解決と、Notationアンカー・Interchangeのマッピング先の検査を進める。

## 2026-11-27 — M5のMIDI時刻・歌唱参照・特殊Track検査

- Core 5.4.0の `midiEvent` と歌唱イベントの定義、5.4 `SPECIAL_TRACKS.md` の宣言規則を参照した。両SDKでMIDIイベントの種類と絶対Tick、音素の所属文書、曲線・奏法のNote参照、歌詞・Vocal・Chorusの宣言参照を検査する。
- Node 24.19.0のソース実行で27件が通過した。負のClip内MIDIオフセットと特殊Trackを含む作例の元バイト保持、Score開始前のイベント、存在しない音素・曲線参照、歌詞宣言をメンバーにしたChorusの拒否を確認した。Python実行、TypeScript正式型検査、Ajv全面検証は未実施。
- 次はNotationとInterchangeの素材・音楽要素への束縛を検査する。

## 2026-11-27 — M5のMIDI・歌詞・Voice参照検査

- Core 5.4.0の `trackMidi`、`midiBus`、`lyricAlignment`、`vocalPerformance` と元マニュアルのVoice所有規則を参照した。両SDKで論理バス、歌詞文書・句・単位、VoiceとTrack、Alignment、VocalPerformanceの明示Note参照を検査する。固定トリガーを歌唱Noteとして解釈しない。
- Node 24.19.0のソース実行で27件が通過した。関連が正しい作例の元バイト保持、未宣言バス、存在しない歌詞句、固定トリガーを対象とするAlignment、存在しないVocalPerformanceのNoteの拒否を確認した。Python実行、TypeScript正式型検査、Ajv全面検証は未実施。
- 次はMIDIイベントの時刻、音素と曲線の対象、特殊Trackの参照を検査する。

## 2026-11-27 — M5のTrack・Clip・Note検査

- Core 5.4.0の `track`、`clip`、`note`、`soundSlot` を参照し、両SDKの試作読取で基本フィールド、Noteの対象の排他、Sound Slot参照、MIDI値とオフセットを検査する。Clip内の負のNote開始値は、Score絶対位置が非負なら保持する。
- Node 24.19.0のソース実行で27件が通過した。混合Trackの固定トリガーと打楽器、負のClip内オフセットの完全バイト保持、Score開始前のNote、範囲外ピッチ、対象の二重指定、範囲外のベロシティ変化、未定義Sound Slotの拒否を確認した。Python実行とTypeScript正式型検査、Ajv全面検証は未実施。
- 次はMIDI、ボーカル、歌詞の参照を検査する。演奏データは元バイトのまま扱う。

## 2026-11-27 — M5の時間軸とProductionチャンネル検査

- 原典Core 5.4.0の `timeline`、`tempo`、`meter`、`section`、Production 0.7の `channel`、`send` とTrack束縛の規則を参照した。両SDKの試作リーダーに、時刻と数値の範囲、拍グループの合計、チャンネルとsendの形状、Score Trackへの一意な参照を検査する処理を追加した。
- Node 24.19.0のソース実行で27件が通過した。固定例03〜05を含む既存の経路と、空テンポ配列、テンポ0、異常な拍グループ、上限外ゲイン、存在しないTrack、send必須項目欠落の拒否を確認した。Python実行、TypeScript正式型検査、Ajv全面検証は未実施。
- 次はTrack・Clip・Noteの構造検査を進め、特殊Trackと意図的なオフセットを維持する。

## 2026-11-27 — M5のコンパニオン構造と試作リーダーの整合

- 5.4.0のProduction 0.7、Expression 1.0、DSP 1.0の構造から、試作リーダーのルートとScore pinを照合した。両SDKで必須・許可フィールド、Productionの最低チャンネル数、Expression／DSPの文書IDを検査する。5.4専用リーダーの既存経路は従来のまま。
- 固定例03〜05のルート項目を原典スキーマと照合した。Node 24.19.0のソース実行で27件が通過し、診断の箇所まで確認した再実行ではバイト契約19件が通過した。空チャンネル、文書ID欠落、Score pinの未知フィールドを、Manifestハッシュを更新した入力で拒否した。Python実行、TypeScript正式型検査、Ajvによる全面検証は未実施。
- 次はProductionとCoreのネストした構造検証を固定例で確認する。Ajvを利用できる環境では既存の全面検証スクリプトも実行する。

## 2026-11-27 — M5の試作スキーマと固定例の照合

- Production、Expression、DSPの試作スキーマに、SDKが拒否する拡張、レポート、保存済みレンダーの条件を反映した。固定例03〜05の移行出力をDraft 2020-12で検証する `tools/check_native_draft_schemas.mjs` を追加した。
- Node 24.19.0で16スキーマと基準版ライセンスを生成し、固定例03〜05の移行出力の版・役割・対象プロファイル条件を直接照合した。Ajv 8.17.1の一時導入はnpmレジストリへのアクセスが `EACCES` となったため、全面的なSchema検証は未実施。SDKの配布依存は変更していない。Python実行とTypeScript正式型検査も未実施。
- 次は利用できるAjvで全面検証を実行し、並行して試作リーダーと継承スキーマの具体的な差を固定例で確認する。

## 2026-11-27 — M5の試作スキーマ組み立てと継承照合

- 5.4.0のCore、Manifest 1.4、Production 0.7、Expression・DSP 1.0のスキーマを基準に、固定ハッシュ入力から試作スキーマを組み立てる `tools/build_native_draft_schemas.mjs` を追加した。Core定義を丸ごと継承し、試作Manifestの役割・版制約は試作レジストリから生成する。構造とSDKの残範囲を継承表に記録した。
- Node 24.19.0で一時ディレクトリに17スキーマと基準版ライセンスを生成し、ローカル参照先、Coreの `$defs` と必須項目、Manifestの履歴依存と役割組み合わせ数を検査した。Draft 2020-12検証器による実データの検証、Python実行、TypeScript正式型検査は未実施。
- 次は試作入出力をDraft 2020-12検証器で照合し、構造とSDKの不一致を解消する。

## 2026-11-27 — M5のScore題名編集と依存文書の更新

- 両SDKでScoreの `song.title` のみを置き換え、Production、Expression、DSPの参照とManifestを更新してから証拠文書を再発行するAPIを追加した。セッションやレポート・レンダー等が再確認を要する場合は入力を拒否する。
- Node 24.19.0のソース実行で27件が通過した。3つのコンパニオンのScore pinと依存先のProduction pin、再発行文書の参照先、元ZIPの一致、アクティブなセッションがある場合の拒否を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は5.4からの継承表を規格・スキーマ・SDKの実装と照合し、リリースに不足する契約の実装を進める。

## 2026-11-27 — M5のManifest題名編集と証拠文書の再発行

- 両SDKでManifestの `title` を変更し、格納済みの各証拠文書を新IDと新しい対象Manifestで再発行するAPIを追加した。元ZIPと旧文書を別途返し、新ZIPを再検査する。Scoreや履歴、Distributed Session文書はそのまま保持する。
- Node 24.19.0のソース実行で27件が通過した。題名と証拠IDの更新、旧文書とScore・履歴・セッションの元バイト、既存IDと不足するIDの拒否を確認した。Python実行、TypeScript正式型検査は未実施。
- 次はScoreの限定編集で、依存するアクティブ文書のダイジェスト更新と証拠文書の再発行を組み合わせる。

## 2026-11-27 — M5の生成・再現性文書のパッケージ内束縛

- ZIP全体のダイジェストを含めず、自分と同系統の文書記述子を除いたManifestの値に束縛する試作文書を定義した。両SDKで生成コンテキストと `unknown` の再現性主張を格納・再検査する。SchemaとSDK APIリファレンスを追加・更新した。
- Node 24.19.0のソース実行で27件が通過した。Distributed Sessionを含むパッケージに両文書を追加し、先に追加した文書のバイト維持、自分たちの記述子の除外、Manifest変更後の束縛不一致を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は対象を編集した際の明示的な再発行を定義し、元文書とパッケージの保持を検査する。

## 2026-11-27 — M5のDistributed Sessionのパッケージ内束縛

- Manifestの `distributedSession` に準備済みスナップショットを1件追加する両SDKのAPIを実装した。ZIPの再読み込みでもScore、有限計画、Visit、初期状態を検査する。既存Score、履歴、素材と他の文書の元バイトを保持する。
- Node 24.19.0のソース実行で27件が通過した。格納後の再読込、スナップショット・Score・履歴のバイト維持、重複役割、パスの大文字小文字衝突の拒否を確認した。Python実行、TypeScript正式型検査は未実施。
- 次は自己参照を避けてアクティブな生成・再現性の文書をパッケージに束縛する契約へ進む。

## 2026-11-27 — M5のDistributed Session Visit切替

- Distributed Session 0.7の `visitChanged` と位置規則を参照し、両SDKに計画上の次のVisitへの切替、同一時計と増加するUTC時刻、直前文書の完全バイト照合を追加した。イベント全体と個別の文書にバイト上限を適用する。
- Node 24.19.0のソース実行で27件が通過した。Visit切替後の状態と選択Visit、ターゲット不一致、時計変更、逆行時刻の拒否を確認した。Python実行とTypeScript正式型検査は未実施。時計同期と実再生は未検証。
- 次は検証済みsnapshotをパッケージ内のアクティブなDistributed Sessionとして束縛する方式を定め、元イベントは履歴に保持する。

## 2026-11-27 — M5のDistributed Session開始・停止検証

- Distributed Session 0.7の開始位置・即時停止・状態改訂を参照し、両SDKで有限計画内の全Visitのソース範囲と累積Tickを検査する。準備済みsnapshotからの開始・停止は、ホスト側で認証された権限担当者、元文書の完全バイト識別子、逐次改訂、開始時の時計と位置を照合する。
- Node 24.19.0のソース実行で27件が通過した。2番目のVisitの開始位置、選択外のVisitの異常、開始・停止の順序、権限不一致を確認した。Python実行、TypeScript正式型検査、時計同期や再生の実測は未実施。
- 次はVisit切替と時計の継続性の検査を進める。

## 2026-11-27 — M5のDistributed Session試作スナップショット

- 原典のDistributed Session 0.7のScore pinと初期状態を参照し、両SDKに外部スナップショットの作成・検証を追加した。正確なScore識別子、Score文書と改訂ID、有限計画の指定Visitとソース範囲を検査する。旧イベントの再束縛や再生の開始は行わない。
- Node 24.19.0のソース実行で27件が通過した。作例で外部JSONのバイト保持、Score識別子の一致、存在しないVisitと改訂値の差し替えの拒否を確認した。Python実行、TypeScript正式型検査は未実施。
- 次は有限計画全体の検査と、権限を要求する状態遷移の試作契約を進める。

## 2026-11-27 — M5の採用サンプルとDistributed検討

- `examples/sdk/draft-adoption.mjs` と `draft_adoption_replay.py`、実行手順を追加した。TypeScriptで作成する同一SQLiteと完全バイトの入力をPythonから再利用する。
- Node 24.19.0のソース実行で、作例パッケージの生成、候補採用、同じIDによる再送、現在ZIPと候補ZIPの一致を確認した。ローカルでPythonランタイムを確認できず、PythonとSQLiteの言語間検証は未実施。TypeScriptの正式型検査も未実施。
- Distributed Session 0.7のsnapshot・eventのScore識別子と状態改訂を調査した。元イベントの履歴保持と新セッションの明示的作成を試作規格案に記載した。次は新規snapshotの検証契約を実装する。

## 2026-11-27 — M5の試作候補採用

- 両SDKで差分検証済みの候補を明示的に採用するAPIを追加した。既存の条件付きチェックポイントストアに完全ZIPと採用記録を同時保存する。元ZIPの識別子とストア改訂を照合し、同一採用IDの再送を元・候補・結果の識別子で照合する。
- Node 24.19.0のソース実行で27件が通過した。SQLiteで確認応答喪失後の読取照合、再接続後の再送、古い元ZIPと同一IDの異なる結果の拒否、候補ZIPの完全バイトを確認した。Python実行とTypeScript正式型検査は未実施。
- 次は採用ワークフローのサンプルとチェックポイントの互換性確認を整備し、残りのネイティブプロファイル移行へ進む。

## 2026-11-27 — M5の生成候補パッケージ差分検証

- 両SDKにNote差分、Manifestの許容変更、コンパニオンのScore／Production pinとそれ以外のバイト、素材や履歴などのメンバー同一性を検査するAPIを追加した。採用時の現在ZIPの識別子照合と原子的切替の条件を試作仕様に記載した。
- Node 24.19.0のソース実行で27件が通過した。許容するNote変更とProduction pin更新、無関係なManifestタイトルの変更とProduction本文の変更を検査した。Python実行とTypeScript正式型検査は未実施。採用操作は未実装。
- 次は、元ZIP識別子を比較して候補へ切り替える永続ストア契約と再送時の振る舞いを実装する。

## 2026-11-27 — M5の生成候補Note差分検証

- Core 5.4.0のNote構造を参照し、TypeScriptとPythonで試作結果に束縛されたScoreのNote差分を検査する。前後のTrackとClipの構造を照合し、単純なNote変更の前後を要求範囲とClip範囲で検査する。検証時に開いた前後のZIPを差分検査に再利用する。
- Node 24.19.0のソース実行で27件が通過した。同じNoteのピッチ変更が `[0,480)` で拒否され、終点が一致する `[0,560)` で更新1件として検出されることを確認した。Python実行とTypeScript正式型検査は未実施。
- 次はScore以外のパッケージ差分と依存文書の再束縛を検査し、採用の前提条件を定義する。

## 2026-11-27 — M5の試作生成結果束縛

- 5.4 Generative Music 1.1.0の候補の元・出力コンテキストを基に、試作結果文書とスキーマを追加した。両SDKで要求、元と出力のコンテキスト、対象ZIPを照合し、結果文書を作成・検証する。採用前のNote差分検査について、Score Tick区間と変更前後の範囲を規定した。
- Node 24.19.0のソース実行で27件が通過した。結果文書の往復と、要求の再シリアライズ、元と出力の混同、同一ZIPの拒否を確認した。Python実行とTypeScript正式型検査は未実施。Score差分検査と採用は未実装。
- 次は両SDKにNote差分の範囲検証を追加する。

## 2026-11-27 — M5の試作生成要求と書き込み範囲

- 5.4 Generative Music 1.1.0の要求の `baseContextId` と半開Tick範囲を参照し、ローカル試作生成要求のSchemaを追加した。両SDKでコンテキストの完全バイト、実ScoreのPPQ、既存Track 1件、指定Tick範囲を束縛して要求を作成・検証する。
- Node 24.19.0のソース実行で27件が通過した。要求の往復、コンテキストJSONの再シリアライズ、PPQの差し替え、存在しないTrack、Tick上限超過の拒否を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は検証済み要求の完全バイトと別の出力コンテキストを束縛する結果文書を実装し、採用前にScore差分を検証する契約を定める。

## 2026-11-27 — M5の外部証拠束縛検証

- TypeScriptとPythonで、上限付きの外部試作文書を受領し、対象ZIP、Scoreと任意の履歴識別子を再計算して照合するAPIを追加した。受領時のJSONバイトを保持する。5.4 Generative Music 1.1.0の `baseContextId`、書き込み範囲、候補の出力コンテキストを基に、要求と結果の試作規格案を追記した。
- Node 24.19.0のソース実行で27件が通過した。固定例10を履歴に持つ試作ZIPを使い、正常な受領バイトの保持、ZIP・Score・履歴の誤った識別子、未許可の主張値、文書上限超過の拒否を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は検証済みコンテキストを使う試作生成要求を両SDKで作成・検証し、書き込み可能範囲と結果識別子の契約を具体化する。

## 2026-11-27 — M5の新状態に対する生成・再現性束縛

- 外部試作文書 `OSTF-Draft-Evidence` `0.1.0-draft.1` の部分契約とJSON Schemaを追加した。両SDKでパッケージとScoreの完全バイト識別子を算出し、生成コンテキストまたは再現性の主張を作る。任意の履歴参照は独立した識別子で残し、再現性の初期値は `unknown` とする。
- Node 24.19.0のソース実行で27件が通過した。固定例10を履歴に含む試作ZIPで現在と履歴の識別子、Scoreの識別子、主張の初期値、存在しない履歴IDの拒否を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は外部から受け取った束縛を実バイトに照合する検証器を両SDKに実装し、アクティブな要求と結果の契約を具体化する。

## 2026-11-27 — M5の生成・再現性の履歴証拠

- 5.4.0のGenerative Music 1.1.0、Reproducibility 1.0.0と固定例09・10・12を確認した。元コンテキストと元の主張を履歴に維持し、新状態に対する要求・証拠には再発行が必要と規定した。両SDKに専用阻害診断と履歴プロジェクトの明示的な読取APIを追加した。
- Node 24.19.0のソース実行で27件が通過した。固定例10を履歴から開き、元Scoreのpinとアーカイブ識別子を照合した。独立したZIP上限と存在しない履歴IDの拒否、固定例09・10・12の再発行診断を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は新状態に対するコンテキストと主張を作成する試作プロファイルの構造と入力契約を定める。

## 2026-11-27 — M5のExpression作例レポート移行

- Expression 1.0.0の `Report` スキーマと `docs/MUSICAL_EXPRESSION.md` 第9節を参照し、証拠素材を参照しない作例レポートの移行条件を規定した。両SDKでInterpretation・Mapping・Laneの対応を検査し、ReportバイトとScoreの音楽データを維持する。拡張、実装レポート、証拠素材付きレポートは別途対応する。
- Node 24.19.0のソース実行で27件が通過した。固定例03の作例レポートとScoreを移行前後で照合し、存在しないMappingを参照する例の阻害診断を確認した。Pythonの対応例は追加したが実行は未実施。TypeScript正式型検査とExpressionの実行は未実施。
- 次はReproducibilityとGenerative Musicの固定例を調査し、新状態に対する束縛と元状態の証拠保持の移行条件を定める。

## 2026-11-27 — M5のDSP固定例と保存済み音声

- Portable DSP 1.0.0の `RenderAlternative` と固定例04・05を参照し、両SDKで任意の作例文書を完全バイト保持する経路を追加した。DSPの試作移行では、束縛と関連IDが検査済みの `unassessed`／`authored-fixture` の音声関連付けを維持する。
- Node 24.19.0のソース実行で26件が通過した。固定例04・05を変換して再読込し、追加文書、元ZIP、保存済み選択と束縛された音声バイトを照合した。Python実行、TypeScript正式型検査、音響評価は未実施。
- 次は固定例03のExpressionレポートと拡張の移行条件を定義し、対象範囲を広げる。

## 2026-11-27 — M5のExpressionとPortable DSP移行

- 原典のExpression・Portable DSP 1.0.0スキーマの `score` と `productionSha256` を継承し、両SDKに試作1.1.0-draft.1の読取と変換を実装した。Manifestで依存文書が先に並んでも、Productionの実バイトを先に確定してから依存文書を書き換える。
- Node 24.19.0のソース実行で25件が通過した。作例で両コンパニオンから移行後のScoreとProductionへのpinを照合した。基準例03はExpressionの要確認項目、04は追加文書、05はDSPの要確認項目と追加文書が移行を阻害することを実測した。Python実行、TypeScript正式型検査、実音の比較は未実施。
- 次は認識済み追加文書と保存済みレンダーの移行条件を決め、固定例の阻害要因を解消する。

## 2026-11-27 — M5のProduction移行

- Production 0.7.0の原典スキーマを参照し、試作版 `0.8.0-draft.1` を定義した。両SDKでScoreの版とSHA-256、Productionの版、ManifestのProduction記述子を更新し、出力を再検査する。audioModel、ホスト拡張、Portable DSP参照を持つProductionは引き続き移行対象外。
- Node 24.19.0のソース実行で25件が通過した。Productionのみの作例で新しいScore pin、Manifestのダイジェストおよび元ZIPを照合し、ホスト拡張の阻害診断を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はExpressionとPortable DSPの版とProductionへの参照を実装し、固定例で確認する。

## 2026-11-27 — M5の単体Core移行とコンパニオン設計

- 両SDKに単体Core試作第1版の読取と変換を追加した。Core 5.4.0のSong参照が解決でき、素材宣言がない場合に版トークンを更新する。元のバイト列も別に保持する。
- 5.4.0の `schema/ostf-production-session-0.7.schema.json`、`schema/ostf-musical-expression-1.0.schema.json`、`schema/ostf-portable-dsp-1.0.schema.json` のpinを確認し、Score、Production、依存コンパニオン、Manifestのダイジェスト更新順を移行契約案に記載した。
- Node 24.19.0の `--experimental-transform-types` とソース解決フックで両TypeScriptテストファイルの25件が通過した。単体Scoreの完全バイト保持、変換後の再読み込み、旧版および未解決素材の拒否を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はProductionの試作プロファイルを定義し、固定例に基づいて両SDKでScore pinの移行を実装する。

## 2026-11-27 — M5の試作OSTFP移行書き出し

- 5.4.0のCore／Manifest 1.4.0を、試作第1版のネイティブパッケージに変換するAPIを両SDKの変換モジュールに追加した。コンパニオンがない場合にScoreの参照を確認し、版と必要な束縛だけを更新する。元ZIPを完全バイトで履歴に保存し、書き出したZIPを再検査してから返す。
- Node 24.19.0の `--experimental-transform-types` とソース解決フックで両TypeScriptテストファイルの25件が通過した。エスケープされた版トークン以外のScoreバイト、元ZIP、出力識別子の一致と、出力上限超過・必須素材欠落の拒否を確認した。Pythonの対応例を追加した。Python実行とTypeScript正式型検査は未実施。
- 次は単体Coreの試作読み込みと移行を両SDKに追加し、アクティブなコンパニオンの版とpinの移行規則に進む。

## 2026-11-27 — M5のネイティブ試作OSTFP読み込み

- Manifest `2.0.0-draft.1` とCore `6.0.0-draft.1` の組み合わせについて、両SDKの専用読み込みAPIに、継承したZIPの上限検査、Scoreと素材の束縛、履歴検査と完全バイト保持を接続した。5.4.0用の既存読み込みAPIは従来版を要求する。ドラフト第1版は `documents` を空配列に限定する。
- Node 24.19.0の `--experimental-transform-types` とソース解決フックで両TypeScriptテストファイルの25件が通過した。固定例10を履歴に含む試作ZIPを開き、外側のZIP、Score、履歴が元バイトに一致することと履歴未宣言時の拒否を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はスコアの必要箇所だけを変更し、元ZIPを履歴として格納する前処理付き書き出しを両SDKに実装する。正式リリース準備は未完了。

## 2026-11-27 — M5の履歴Manifest検証

- 5.4.0のManifest 1.4および既存ZIPパス規則を土台に、6.0試作第1版の履歴検証を `sdk/typescript/src/native-history.ts` と `sdk/python/src/ostf_sdk/_native_history.py` に追加した。履歴ID、予約名とアクティブパスの衝突、ダイジェスト・長さ、`migration.sourceHistoryId` が指す種別を検査する。ZIPとアクティブメンバーの事前検査は呼び出し側の責務とした。
- Node 24.19.0の `--experimental-transform-types` とソース解決フックで両TypeScriptテストファイルを実行し、25件が通過した。固定例10の元ZIPを使い、正しい履歴、パス衝突、重複ID、参照先の欠落と種別違い、メンバーの欠落、SHA-256不一致を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は両SDKでネイティブ試作パッケージの読み込みに履歴検証を接続し、アクティブメンバーの検査とバイト完全保持を揃える。正式リリース準備は未完了。

## 2026-11-27 — M5の試作移行判定と履歴バイト照合

- `spec/6.0/NATIVE_MIGRATION_DRAFT.md` の第1版に従い、TypeScriptの `sdk/typescript/src/conversion.ts`、Pythonの `sdk/python/src/ostf_sdk/_conversion.py` にManifest 1.4.0／Core 5.4.0の試作移行判定と単一履歴メンバーのSHA-256・長さの照合を追加した。旧版、元パッケージの検査が完了しない場合、未解決の依存、すべての追加文書宣言を阻害要因として報告する。
- Node 24.19.0の `--experimental-transform-types` とソース解決フックで `sdk/typescript/tests/bytes.test.mjs` を実行し、16件が通過した。固定例10の履歴識別子とコンパニオンの対象外判定もソース上で照合した。Python実行とTypeScript正式型検査は未実施。
- 次は履歴IDの一意性、アクティブメンバーと履歴のパス衝突、`migration.sourceHistoryId` の参照先と種別を両SDKで検査する。ネイティブ書き出しと正式リリース準備は未完了。

## 2026-11-27 — M5のネイティブ移行契約案

- 試作用ScoreとManifestの版、履歴領域の構造、プロファイルのアクティブ経路、pinの更新と元バイト保持の規則を策定案にした。機械可読の版一覧と履歴フィールド用の部分スキーマを追加した。
- 固定例10の完全ZIP識別子を照合例に使用した。正式なネイティブスキーマ、変換器、両SDKの履歴検証、Python実行とTypeScript正式型検査は未実施。
- 次は両SDKで試作移行の判定と履歴メンバーの検証を実装する。正式リリース準備は未完了。

## 2026-11-27 — M5の単体Core移行前検査

- 両SDKで単体OSTFの元JSON、SHA-256、版と素材宣言を取得する。5.4.0では既存のメタデータ検査とSong参照検査を再利用する。旧版では宣言を保持し、素材の未確認と参照の失敗を明示する。
- Node 24.19.0のソース実行24件が通過した。回帰例で旧版Core・OSTFPの元バイト、存在しないSong参照、必須外部素材の欠落を確認した。Pythonにも対応例を追加したが未実行。TypeScript正式型検査は未実施。
- 次はCore・OSTFPのネイティブ版と履歴・プロファイルの束縛を扱う移行契約の策定。正式リリース準備は未完了。

## 2026-11-27 — M5のOSTFP移行前検査

- 両SDKに元アーカイブ、SHA-256・長さ、宣言されたプロファイル・素材と阻害要因を保持する移行前検査を追加した。現在のManifest 1.4.0・Score 5.4.0ではZIP展開を共有して既存の素材束縛検査を実行し、その他の版は宣言一覧までを返す。
- Node 24.19.0のソース実行で固定例12と、作成したManifest 1.3.0・Score 5.3.0の宣言例の元バイト保持と検査範囲を確認した。既存23テストも通過。Python実行とTypeScript正式ビルド・型検査は未実施。
- 次は単体Coreの移行前検査と、旧版・依存欠落の回帰例を追加する。6.0のネイティブ変換は未定義で、正式リリース準備は未完了。

## 2026-11-27 — M4操作監査とM5互換性の根拠

- Generation Exchange全10操作をSDKの公開APIと照合し、適合文書に検証範囲と残作業を記載した。固定資料のManifest 1.3記述と、5.4の規範・固定例のManifest 1.4との相違を移行設計へ記録した。
- 両SDKでJob Stateの返信先IDがない場合はジョブ、ダイジェスト、カーソルを照合し、明示のIDが不一致なら拒否する。Node 24.19.0のソース実行23件が通過。TypeScript 5.9.3の取得はレジストリへのアクセス拒否、Python実行は環境不足のため未検証。
- 次は元バイトとプロファイルの正確な組み合わせ、未対応・未解決の依存を記録するM5移行前検査を実装する。正式リリース準備は未完了。

## 2026-11-27 — M4の提供側ワーカー状態更新

- 両SDKで、信頼されたワーカーのJob Stateを永続版に照合し、開始・進捗・終端を一順序ずつ確定できる。候補一覧とキャンセルフラグは専用操作に限って更新し、同一再送はストレージ版を進めない。
- Node 24.19.0とインメモリSQLiteの回帰例を含むソース実行23件が通過した。Pythonにも同じ基準例を追加したが実行環境にPythonがなかった。TypeScript正式型検査のコマンドは `tsc` が見つからず停止した。
- M4にはPythonと正式ビルドの確認、トランスポート認証の実装側確認、全経路の相互運用が残る。次はM4の各操作とM5の形式判断を証拠に照らして監査する。正式リリース準備は未完了。

## 2026-11-27 — M4の提供側状態照会とキャンセル

- 両SDKでホストが認証した依頼者、ジョブID、要求ダイジェストを照合して永続状態に応答する。未来カーソル、キャンセル拒否、受付待ち、再送、終端を区別し、初回受付のフラグと新しい順序を原子的に確定する。
- Node 24.19.0のソース実行22件が通過した。所有者不一致、未来カーソル、拒否、永続受付、重複と版競合を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は提供側ワーカーが明示的に状態を進める操作、両SDKでの実行確認とM4の残作業監査。正式リリース準備は未完了。

## 2026-11-27 — M4の提供側候補公開コミット

- 両SDKで、実行中ジョブの次の順序に候補通知と結果OSTFPを置き、そのIDを追加したJob Stateと原子的に保存する。確定後にだけ公開と状態のバイトを返す。同じ候補の再送を照合し、別の依頼者、古い版、公開順序の変更を拒否する。
- Node 24.19.0のソース実行21件が通過した。固定例を用いて共同保存、元通知の復元、再送、依頼者の分離、古い版と順序変更を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は提供側の状態照会とキャンセルを永続状態に結び付ける。正式リリース準備は未完了。

## 2026-11-27 — M4の提供側Submit応答と確定保存

- 両SDKで承認済みSubmitの受理・再送を共同チェックポイントの保存と結び付けた。確定済み保存または読み直しで照合できた保存だけで応答バイトを返し、競合と結果不明は応答を返さない。
- Node 24.19.0のソース実行20件が通過した。書き込み結果不明、応答喪失後の保存確認、古い版の競合、同じジョブの再送を確認した。Python実行とTypeScript正式型検査は未実施。
- M4には候補公開の提供側トランザクション、ポーリング・キャンセルの提供側処理、実トランスポートと相互運用の検証が残る。次は候補とJob Stateの確定保存を実装する。正式リリース準備は未完了。

## 2026-11-27 — M4の提供側保存版間の遷移照合

- 両SDKで、共同チェックポイントを現在の永続版と照合してから版比較で置換する。以前のキー、Request ID、失効、状態喪失、保持履歴、候補識別子を維持する。非終端ジョブの失効による削除も拒否する。
- Node 24.19.0のソース実行で19件が通過し、追加回帰例で進行、版競合、巻き戻し、非終端の失効、失効の取り消しを確認した。Python実行とTypeScript正式型検査は未実施。
- 次はSubmit再送・候補公開の応答と永続トランザクションをつなぎ、M4のリリース要件を監査する。正式リリース準備は未完了。

## 2026-11-27 — M4の提供側共同チェックポイント

- 両SDKで冪等性台帳、元Submitと要求OSTFP、Job Snapshot、候補通知と結果OSTFPを一つの保存データにする。保存前と復元時に束縛を再検査し、現在の候補一覧と実体の欠落を検出する。既存の版比較ストレージで原子的に置き換える。
- Node 24.19.0とSQLiteで候補欠落の拒否、版競合、再オープン、Submit再送と結果ZIPの元バイト保持を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は前回の永続版との遷移照合、失効の不可逆性と候補の不変性を検証する。正式リリース準備は未完了。

## 2026-11-27 — M4の提供側台帳チェックポイント

- 両SDKで、提供側の冪等性台帳を版付きのJSONバイトに保存し、指定名前空間で復元できる。期限切れジョブのキーとRequest IDを保持し、状態喪失を設定した名前空間の受付を停止する。
- Node 24.19.0のソース実行18件が通過した。復元後の再送、名前空間不一致、失効、状態喪失を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はJob Snapshotと候補公開の証拠を台帳と一つの原子的保存にまとめる。正式リリース準備は未完了。

## 2026-11-27 — M4の提供側Submit冪等性

- 固定5.4.0の提供側規則に沿い、両SDKで承認済みSubmitを、サービス名前空間内の認証済み依頼者、キー、Request ID、要求とZIPの完全バイト識別子で照合するローカル台帳を追加した。別キーでも同じRequest ID・内容なら同じジョブへ結び付ける方針を採用した。
- Node 24.19.0のソース実行18件で、再送時の別ロケーター、依頼者分離、キーとRequest IDの競合を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は台帳、状態、候補公開の共同永続化と、失効・状態喪失。正式リリース準備は未完了。

## 2026-11-27 — M4のGeneration Exchange共通回帰検証

- 固定5.4.0の例10–13を使う公開APIの回帰テストを両SDKに追加し、適合文書に入力、診断と実行範囲を記載した。正例の候補と疎な履歴、待機中キャンセル、古い応答、過去順序の競合を対象にする。
- Node 24.19.0のソース実行で追加2件を含む17件が通過した。Python実行、TypeScript正式ビルド・型検査は未実施。
- 次はGeneration Exchangeの提供側冪等性と公開状態の永続化、その後にリリース適合範囲を再監査する。正式リリース準備は未完了。

## 2026-11-27 — M4の有限Visit・PCMフレーム時間上限

- 両SDKでOffer上限を、有限Visitの区間と束縛済み整数PCM WAVのフレーム範囲に照合する。Visitでは範囲をソース区間へ投影し、各区間の元テンポを使う。PCMでは確認済みのサンプルレートで正確に比較する。
- Node 24.19.0で作成例の複数区間をまたぐVisit、Visit外の範囲、PCMの境界とメタデータ不一致を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はGeneration Exchange診断の適合表への接続と、再実行可能な両SDKの検証例。正式リリース準備は未完了。

## 2026-11-27 — M4の可変テンポとOffer上限

- 両SDKで既存のテンポマップ解析を再利用し、元Scoreのプロジェクト全体または単一ソースtick区間を各テンポ点で分割する。秒数を有理数で合算し、有限の正の上限と照合する。
- Node 24.19.0で作成例の全体、区間途中のテンポ切替、小数の上限、開始位置でテンポ未定義の場合を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は有限VisitとPCMフレームの時間上限、適合表への接続。正式リリース準備は未完了。

## 2026-11-27 — M4のOffer言語・時間上限・個別機能

- 両SDKで明示言語、根拠を確定できる一定テンポのソース時刻範囲、カスタム制約の機能IDを照合する。情報不足と明示的な不適合を区別し、未確認の必須条件があればOfferの状態にも反映する。
- Node 24.19.0で固定例13の言語未宣言と、作成例の言語タグ、時間上限の境界、複数テンポの未確認、カスタム制約の証拠不足を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は複数テンポ、有限Visitとフレームの時間根拠、適合表への接続を進める。正式リリース準備は未完了。

## 2026-11-27 — M4のCapabilityリソース照合

- 固定5.4.0 Generation Exchange 1.1に沿い、両SDKで広告Capabilityの設定・環境IDを応答の素材宣言に照合する。選択時は凍結Submitの宣言・OSTFPバインディングと比較し、ロケーターが変わってもバイト識別子と型が一致すれば受け入れる。
- Node 24.19.0で固定例の広告と、作成例の広告宣言欠落、ローカル束縛欠落、ロケーター変更、長さ衝突を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は言語、長さ、機能別のOffer制限と未確認の扱いを検査する。正式リリース準備は未完了。

## 2026-11-27 — M4の単一Offerと要求機能の照合

- 固定5.4.0 Generative Music 1.1のOffer宣言に沿い、両SDKで条件入力、出力種別・粒度・正確な音声形式、編集条件と機能版、制約種別を選択された一つのOfferと照合する。必須と希望の不一致を区別する。
- Node 24.19.0で固定例13の正常系と、作成例の条件入力・音声形式・編集機能版の不一致、希望制約の不一致を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はCapability応答の素材宣言とSubmitの照合、言語・長さ・個別機能制限の検査を進める。正式リリース準備は未完了。

## 2026-11-27 — M4の診断通知とクライアント履歴

- 固定5.4.0 Generation Exchange 1.1の診断通知を両SDKで読み、提示された要求ダイジェスト、ジョブ、返信先と診断コードを照合する。ローカルのクライアントAPIで履歴と診断をまとめ、元の通知バイトと現在の状態を保持する。
- Node 24.19.0で固定例13の独立診断、現在状態の保持、元バイト、不一致ジョブと未知コードの拒否を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は一つのOfferに対する必須出力、条件入力、編集要求、制約の検証。正式リリース準備は未完了。

## 2026-11-27 — M4のCapability問い合わせとOffer照合

- 固定5.4.0 Generation Exchange 1.1のCapabilityメッセージを両SDKで照合し、Submitの凍結Capabilityと広告値、および選択Offerの操作・出力モード・候補数を比較する。フィルター付き応答の欠落は未確認として扱う。
- Node 24.19.0で固定例13の広告と選択Offer、完全・フィルター付き応答の欠落、Capability改変、応答先不一致を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は診断メッセージと保持履歴のクライアント統合、Offerの必須機能検査を進める。正式リリース準備は未完了。

## 2026-11-27 — M4のGeneration Exchange保持履歴

- 両SDKで、保存済みJob Snapshotを順序番号で照合し、同一の再送をまとめる。欠番は保持したまま、同一順序の競合、同じフェーズの進捗後退、候補の公開順序を検査し、素材バイトを照合していない候補IDを返す。
- Node 24.19.0で固定例13の順不同・欠番ありの履歴と候補、再送の集約、過去順序の競合、他フェーズを挟んだ進捗後退を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はCapability Request・ResponseとOfferの照合を実装する。正式リリース準備は未完了。

## 2026-11-27 — M4のキャンセル応答と終端競合

- 固定5.4.0 Generation Exchange 1.1に沿い、両SDKでキャンセル応答を元の要求とジョブに照合する。処理待ち、終端済み、拒否を返されたスナップショットと照合し、Job Stateの現在順序の比較を共有する。
- Node 24.19.0で固定例13の早期・後期キャンセルと待機後の終端、再送、古い応答、診断を欠く拒否の拒絶を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は保持した過去状態との順序競合、進捗と候補公開の履歴を検査する。正式リリース準備は未完了。

## 2026-11-27 — M4のポーリングと進捗

- 固定5.4.0 Generation Exchange 1.1に沿い、両SDKでStatus RequestとJob State応答の要求ID・ジョブ・ダイジェスト・カーソルを照合する。同じ進捗フェーズ内で単位・総量を保ち、完了量の後退を拒否する。
- Node 24.19.0で固定例13のポーリング、応答先の不一致と、作成例の進捗後退、フェーズ切替、総量超過を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はキャンセル応答と終端競合、保持した過去のスナップショットの競合を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の候補公開とJob State照合

- 固定5.4.0 Generation Exchangeの候補公開規則に沿い、両SDKで候補をジョブと要求、公開順序、候補一覧に照合する。候補が先に届いた場合は状態待ちを返す。再送時は候補JSONと成果物のバイト識別子を比較し、同じバイトへの別ロケーターを許容する。
- Node 24.19.0で固定例13の先行候補、後続状態、ロケーターの変更、公開順序の変更拒否、候補一覧からの欠落を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はポーリング、キャンセル、進捗と過去順序の競合検査。正式リリース準備は未完了。

## 2026-11-27 — M4のSubmissionとJob State

- 固定5.4.0 Generation Exchange 1.1の `Submission` と `JobSnapshot` に沿い、両SDKで応答をSubmit、要求ダイジェスト、選択CapabilityとOfferに照合する。Job Stateは最高到達順序を保持し、古い配信、同一再送、競合、終端後の更新を区別する。
- Node 24.19.0で固定例13の初回受理、状態進行、古い配信、同一内容の再送、終端変更の拒否を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は候補通知のIDと公開順序をJob Stateに照合し、ポーリング、キャンセル、進捗、過去順序の競合を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の生成候補Validator診断

- 両SDKで、照合済み候補から必須出力、コンテキスト、リソース、選択、カバレッジ、Audio・Score依存の診断を取得できる。未対応や未確認の範囲を警告として提示し、候補の元バイトと作成者の証拠を保持する。
- Node 24.19.0で固定例13の候補と、作成データによる7種類の診断、元バイト保持を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はSubmitと候補照合を、Submission・Job Stateと順序番号の検証につなぐ。正式リリース準備は未完了。

## 2026-11-27 — M4のScore・Audio双方向依存

- 両SDKで、Score側の型付き参照から到達したAudioにも依存検査を適用する。候補出力ごとに検査済みIDとAudioのレジストリを保持し、両側の参照が交互に続く場合も新しい参照だけを処理する。
- Node 24.19.0の作成例でModelとAudioを交互にたどる循環と、下流の参照先欠落を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は依存と必須出力の検査結果をGeneration Exchangeの検証診断へつなぎ、候補と作成者の証拠を保持する。正式リリース準備は未完了。

## 2026-11-27 — M4のAudio Model識別子証拠

- 固定5.4.0 Audio Model 1.0のSource、Render、Engineに沿い、両SDKで素材・入力・設定・Scoreの宣言SHA-256を、同じコンテキストの検証済みManifest識別子と照合する。Renderの音声入力はSourceの宣言とも照合する。
- Node 24.19.0の作成例で正常ピン、古いScoreとデータ入力、Sourceと入力の不一致、別文書に束縛された設定を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はScoreからAudioへ戻る依存を循環に対応して検査する。正式リリース準備は未完了。

## 2026-11-27 — M4のAudio Model横断参照

- 固定5.4.0 Audio Model 1.0の `Object.relatedEntities` と `musicalObjectId` を両SDKで既存のEntityRef解決につないだ。出力コンテキスト内の参照先ドメインを記録し、Audioの再参照と、到達したModel・Notationの依存をたどる。
- Node 24.19.0の作成例でAudioからModelを経由したCoreへの解決、Notation欠落、Audio型付き参照の循環を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はAudio素材・レンダー・設定のダイジェスト証拠と、Score側から再びAudioへ至る経路を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のNotation入れ子依存

- 固定5.4.0 Notation 1.0.0のScope内参照に沿い、両SDKで装飾音、非音高楽器、スパン・ナビゲーション、和声、属性の楽器、文書からPerformance Planへの参照を照合する。入れ子の参照位置を依存結果に記録する。
- Node 24.19.0で作成例のアンカー、装飾音、欠落楽器、Coreの和声とPerformance Planの解決を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はAudioの残りの証拠とプロファイル横断参照を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のModel・Notation推移依存

- 固定5.4.0 Musical ModelとNotation 1.0.0の定義に沿い、両SDKで選択されたModel・Notationエンティティの主要参照をたどる。型付き参照の解決結果をフィールド位置とともに返し、循環では検査済みのエンティティを再走査しない。
- Node 24.19.0の作成例でNotationからModelとCoreへの多段参照、参照先欠落、プロファイルをまたぐ循環を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は残りの入れ子Notation参照とAudioの証拠・型付き参照を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のAudio Model操作と入れ子依存

- 固定5.4.0 Audio Model 1.0の定義に沿い、両SDKでEdit Plan内の操作、波形・解析・レンダーの入れ子参照をたどる。操作IDは所有計画で限定し、検査結果に所有者と実際のフィールド位置を残す。
- Node 24.19.0の作成例で同名操作の分離、波形からSourceと素材への解決、未束縛の操作パラメーターを確認した。Python実行とTypeScript正式型検査は未実施。
- 次はModel・Notationの依存と、残りのAudio証拠・型付き参照を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のAudio Model推移依存

- 固定5.4.0のAudio Model 1.0に沿い、両SDKで選択されたAudioエンティティから既知の直接フィールドをたどり、Production素材の束縛を確認する。未解決と未束縛を分け、循環する参照先は一度だけ検査する。
- Node 24.19.0で作成例のRenderからEdit Plan・Source・素材までの参照、欠落Region、未束縛素材、循環時の重複防止を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はAudio Modelの入れ子フィールドと選択操作、Model・Notationの推移依存を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の制約・継続状態・選択エンジン参照

- 固定5.4.0 Generative Music 1.1の `Constraint`、`Continuity`、`ContinuityResult`、`EngineIdentity` に沿い、両SDKで制約パラメーター、継続状態、選択エンジンの設定と環境の明示リソースを照合する。ポインターの起点を要求・候補・コンパニオンとして記録する。
- Node 24.19.0の作成例で、束縛・未束縛・未宣言、未選択エンジンの除外、候補の継続状態、ポインターの起点を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はModel・Notation・Audioエンティティからの推移依存を確認する。正式リリース準備は未完了。

## 2026-11-27 — M4の生成リソース参照照合

- 固定5.4.0 Generative Music 1.1に沿い、両SDKで要求の条件入力・再現性指定と、候補の出力・評価・編集可能性の明示リソース参照を照合する。参照箇所を保持し、未宣言と未束縛を区別し、束縛済みでは素材バイトを返す。
- Node 24.19.0で固定例13の2出力の素材が出力コンテキストと同じバイト識別子を持つこと、および作成例の未宣言・未束縛を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は継続条件などの残りのリソース項目、Model・Notation・Audioの推移依存を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のSubmit PCMフレーム点アンカー

- 固定5.4.0 Generative Musicの時間・編集境界と `SourceFrameRange` に沿い、両SDKでinsert・continueの書き込み対象に指定された整数PCM WAVのフレーム点を照合する。基準内のProduction素材とPCMメタデータを解決し、素材末尾を含む境界を検査する。
- Node 24.19.0の作成例で末尾、出力選択の点の拒否、範囲外、素材メタデータ不一致、切り詰め、不一致の操作を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は明示された生成リソースと、選択エンティティからの推移依存を検証する。正式リリース準備は未完了。

## 2026-11-27 — M4のModel・Notation・Audioエンティティ参照

- 固定5.4.0のMusical Model、Notation、Audio Modelの参照表に沿い、両SDKで出力コンテキスト内のScoreとProductionの1.0.0プロファイルからEntityRefを解決する。Notationの文書全体でのID重複と、Audio操作のEdit Plan内のID重複を区別する。
- Node 24.19.0で作成例のModelルートとオブジェクト、Notationの所有者と異種ID重複、Audio操作の所有者と重複、未対応版を確認した。全型の網羅実行、Python実行とTypeScript正式型検査は未実施。
- 次は参照先からの推移依存とPCMフレームの点指定を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のCore所有者とProductionエンティティ参照

- 固定5.4.0のMusical Modelの参照表と各スキーマを参照し、両SDKで候補選択のCoreとProductionの対応表を拡張した。Clip、Note、MIDI Event、Vocal Performance、Visitについては所有者を照合し、重複IDを所有者で救済しない。Productionは出力コンテキスト内のコンパニオンを使う。
- Node 24.19.0で作成例のClip・Note、Lyric Voice、Production素材、不一致の所有者、重複Note、Production欠落を確認した。対応表の全型の実行、Python実行とTypeScript型検査は未実施。
- 次はModel・Notation・Audioの参照型と推移依存を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のSubmit点アンカー

- 固定5.4.0のGenerative MusicのScopeと時間・編集境界に沿い、両SDKで長さ0の候補点を列挙する。insert・continueの書き込み対象で基準コンテキストに属するソースtick・performance tickの点を照合する。読み取り・保護範囲と別操作の点は未解決として報告する。
- Node 24.19.0で固定例11と、作成例でソース末尾、境界超過、Visit内、操作、範囲の役割とコンテキストIDを確認した。Python実行とTypeScript正式型検査は未実施。
- 次はフレーム点、追加のEntityRef、推移依存を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の生成候補のPCMフレーム範囲

- 固定5.4.0 Generative Music 1.1の `SourceFrameRange` とProduction Session 0.7の素材宣言に沿い、両SDKで論理audioSourceを解決し、RIFF/WAVEの整数PCMデータから算出したフレーム数、チャンネル数、サンプルレートと範囲を照合する。
- Node 24.19.0の作成例でフレーム数、対象バインディング、宣言不一致、境界超過、切り詰められたRIFFの未対応判定を確認した。Python実行とTypeScript正式型検査は未実施。
- 次はinsert/continueの点指定、追加のエンティティ型、推移依存、PCM WAV以外を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の生成候補の時間範囲

- 固定5.4.0のGenerative Music 1.1の範囲定義とPerformance PlanのVisit連結に従い、両SDKでソースtickの半開区間と、特定Visit内のグローバルperformance tick区間を照合する。カバレッジでは時間ドメインとPlan・Visitを保持する。
- Node 24.19.0で作成した範囲例を使い、ソース境界、配列順とordinal順が異なるVisit、境界をまたぐ範囲、点とフレームの未対応判定を確認した。Python実行とTypeScript正式型検査は未実施。
- 次は素材の復号フレーム、insert/continueの点、追加のエンティティ型と推移依存を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の生成候補のCoreエンティティ参照

- 固定5.4.0の共通スキーマ `EntityRef` に沿い、両SDKで候補のownerなしCore TrackとSectionを安定IDで照合する。欠落・重複と未対応参照を区別し、カバレッジの集合比較ではポインターと別の識別子として扱う。
- Node 24.19.0で固定例13の既存ポインター経路を再確認し、固定例12の出力スナップショットに対して作成したTrack・Sectionの参照、欠落ID、未対応ownerを照合した。Python実行とTypeScript正式型検査は未実施。
- 次は明示された時間ドメイン、追加のエンティティ型、推移依存を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の生成候補カバレッジ照合

- 固定5.4.0 Generative Music 1.1の `Coverage` に沿い、両SDKで完全カバレッジ宣言の粒度とギャップを検査し、実際の出力選択、対象集合、カバー集合を解決して比較する。現時点の比較対象はプロジェクト全体と完全一致するJSON Pointer集合。
- Node 24.19.0で固定例13のExpressionとPortable DSPの宣言を照合し、候補とSubmitの基準コンテキストの一致を確認した。その後に追加した粒度の型チェック、Python実行とTypeScript正式型検査は未実施。
- 次はEntityRef、明示された時間ドメイン、ポインターの包含関係と推移依存を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のSubmit基準コンテキスト

- 固定5.4.0の `GENERATION_INTEGRATION.md` §5・§9に沿い、両SDKでSubmitの保存要求、選択CapabilityとOffer、基準コンテキストを解決し、アクティブな音楽状態を親と照合する。候補側の基準も照合済みSubmitの基準と比較する。
- Node 24.19.0の固定例10–13でSubmitと候補それぞれのアクティブ状態と出力選択を確認した。追加した基準同士の比較、Python実行、TypeScript型検査は未検証。
- 次は出力カバレッジ、エンティティ、時間ドメイン、推移依存を検証する。正式リリース準備は未完了。

## 2026-11-27 — M4のアクティブコンテキスト照合

- 固定5.4.0の `GENERATION_INTEGRATION.md` §5に沿い、両SDKで結果プロジェクトとアクティブコンテキストのScore・Production・Expression・Portable DSP文書と、各文書の論理的な素材バインディングを比較する。ZIP内パスや素材の格納IDに依存せず、宣言ハッシュと素材メタデータを照合する。
- Node 24.19.0で固定候補例12と通知例13の肯定ケースを確認した。後続の外部素材に関する未対応判定、負例、Python実行とTypeScript型検査は未検証。
- 次は出力カバレッジ、エンティティと明示された時間ドメインを照合し、Submitと推移依存の検査を拡張する。正式リリース準備は未完了。

## 2026-11-27 — M4の生成候補出力選択

- 固定5.4.0 Generative Music 1.1の `CandidateOutput` と `PointerSelection` に沿い、両SDKで出力を要求IDに対応付け、出力コンテキスト内の文書とJSON Pointerを解決する。候補に出現しない必須要求IDと、未対応の選択形式を取得できる。
- Node 24.19.0で固定例13のExpressionとPortable DSPのルートを解決し、両必須IDの出現を確認した。既存15テストも通過。正式なTypeScript型検査とPython実行は未実施。
- 次はアクティブなコンテキストと親の音楽状態を照合し、カバレッジ、エンティティ、時間範囲の検証を進める。正式リリース準備は未完了。

## 2026-11-27 — M4のGeneration Exchange内包コンテキスト

- 固定5.4.0の `GENERATION_INTEGRATION.md` §5とGenerative Music 1.1の `Context` に沿い、両SDKで候補の基準・出力OSTFPを開き、内部ScoreとProductionの宣言ハッシュを照合する。既知の未解決参照、外部素材、必須の不明文書とネイティブ生成・再現履歴を検出する。
- Node 24.19.0のソース実行で固定例12の両コンテキストを読み、元バイトの一致と、検出対象となるリソース参照の解決を確認した。Python実行、TypeScript正式ビルドと型検査は未実施。
- 次は出力選択と要求出力の照合、およびExpression、Portable DSPと関連素材を含む親プロジェクトとの音楽状態比較。推移依存関係全体の検証と正式リリース準備は未完了。

## 2026-11-27 — M4のGeneration Exchange候補通知

- 両SDKで固定5.4.0 Generation Exchange 1.1の `CandidatePublication` を、指定ジョブと照合済みSubmitに関連付けた。結果ZIPのGenerative Music 1.1コンパニオンから候補と要求を照合し、基準・出力コンテキストの素材バイトを解決する。
- Node 24.19.0で固定例10–13を使用し、候補照合、両コンテキストの解決、異なるジョブと改変候補の拒否を確認した。型検査とPython実行は未実施。
- 次はコンテキスト内のOSTFPを読み、ScoreとProductionの識別子、出力選択、推移依存を照合する。正式リリース準備は未完了。

## 2026-11-27 — M4のGeneration Exchange Submit要求照合

- 固定5.4.0の `schema/ostf-generation-exchange-1.1.schema.json` の `Submit` に基づき、両SDKで復号上限、要求バイトの識別子、インライン要求とのJSON値一致、要求ZIPの選択メンバーとの完全バイト一致を確認する処理を追加した。
- Node 24.19.0で固定例11と10の照合、上限超過、インライン要求改変、Base64の不正文字の拒否を確認した。既存15テストも通過した。TypeScriptの正式ビルド・型検査とPythonの実行は未実施。
- 次は候補通知を照合済みSubmitに関連付け、候補文書と出力・コンテキストの依存関係を解決する。正式リリース準備は未完了。

## 2026-11-27 — M4のGeneration Exchange成果物識別子

- 固定5.4.0のGeneration Exchange 1.1の `ProjectArtifact` に従い、両SDKに要求・候補ZIPの完全バイト照合とOSTFP検査を追加した。要求メンバーのSHA-256と長さは別のAPIで照合する。
- Node 24.19.0のソース実行で固定例13に記録された要求・候補ZIPの一致、元バイトの保持、要求メンバーの一致、変更済みZIPと識別子の取り違えの拒否を確認した。既存15件も通過した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次は `Submit` のBase64復号の上限、要求バイトの照合と厳密なJSON解析、インライン要求との値比較を実装する。その後に候補文書と依存関係の完全性を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の共同チェックポイントSQLite保存と不明結果の照合

- 固定5.4.0 Efficient Exchange §11 の復旧要件に沿い、両SDKで版を照合して共同チェックポイントを置き換えるSQLiteアダプターと、不明な保存応答を読み直しで照合する機能を追加した。
- Node 24.19.0 のソース実行テスト15件が通過した。ファイルを再オープンした後の復元、古い版での競合、応答喪失後の照合、結果不明を確認した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次は固定5.4.0のGeneration Exchange 1.1に沿い、要求と候補の成果物識別子を検査する。正式リリース準備は未完了。

## 2026-11-27 — M4の保持取引と受領記録の共同復元

- 固定5.4.0 Efficient Exchange §11 に基づき、両SDKで現在の在庫識別子、取引、受領記録をまとめて保存用データに出力する。復元時に適用済み取引と記録を相互照合し、記録がないキーの復旧結果をunknownとして扱う。
- Node 24.19.0 のソース実行テスト14件が通過した。復元後の再送、現在在庫の不一致、適用済みの受領記録の欠落を確認した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次は原子的な保存アダプター、書き込み結果が不明な場合の調停、その後のGeneration Exchange成果物検査を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のcommit要求とcommitResultの通信処理

- 固定5.4.0 Efficient Exchange §11 とスキーマに沿い、両SDKでcommitを検査し、commitResultを要求と照合して生成・受信できるようにした。結果の識別子と、結果不明時の診断を検査する。
- Node 24.19.0 のソース実行テスト14件が通過した。適用結果、別の結果ダイジェストの拒否、結果不明と診断の条件を確認した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次は現在状態・取引・受領記録の共同保存と、障害後の不明結果の調停を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のメモリ内参照ホストとコミット

- 固定5.4.0 Efficient Exchange §11 に沿い、両SDKでメモリ内参照ホストを追加した。現在と基準の音楽スナップショットを比較し、ホスト確認後に完全な結果と受領記録を更新する。適用済み状態は終端となる。
- Node 24.19.0 のソース実行テスト14件が通過した。適用、同一キー再送、キー競合、破棄による逆戻りの防止、古い基準の拒否を確認した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次はcommitとcommitResultの通信処理、状態と受領記録の永続的な原子性、不明結果の調停を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の取引チェックポイントと検証付き復元

- 固定5.4.0 Efficient Exchange §10 の取引保持に向け、両SDKで名前空間付きチェックポイントを出力・復元できるようにした。冪等キー、正確な提案識別子、状態番号と終端状態を保持し、受理済み取引の復元時は再検査を求める。
- Node 24.19.0 のソース実行テスト14件が通過した。名前空間不一致、重複レコード、破棄済みの再送、復元後の再受理を確認した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次はホストによる最新状態の照合、原子的な適用および適用結果の冪等な保持を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の状態応答受信と単調性検査

- 固定5.4.0 Efficient Exchange §10 に従い、両SDKでProposalStatusの受信を検査し、同じ取引・提案の状態更新を比較する。古い応答は保持状態を変更せず、同番号の矛盾と終了状態からの遷移は拒否する。
- Node 24.19.0 のソース実行テスト14件が通過した。古い応答、同一内容の再送、同番号の矛盾と終了後の遷移拒否を確認した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次は取引スナップショットの永続保存向け出力と検証付き復元を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の取引照会・破棄要求と状態応答

- 固定5.4.0 Efficient Exchange §10 に沿い、両SDKでstatusRequestとdiscardの入力検査、正確な提案ダイジェストによる照会、ProposalStatusの出力を追加した。内部の awaiting-host は通信状態に変換しない。
- Node 24.19.0 のソース実行テスト14件が通過した。正しい照会、ダイジェスト不一致、待機中の出力拒否、破棄応答と診断を確認した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次は状態応答の受信側検査・単調性と、永続保持および原子的な適用のホスト境界を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の取引保持とホスト受理境界

- 固定5.4.0 Efficient Exchange §10 に沿い、両SDKで単一の呼び出し元・サービス範囲のメモリ内取引を保持する。再送と衝突、単調な状態番号、ホストの明示受理、終了済み識別子の保持、件数上限を扱う。
- Node 24.19.0 のソース実行テスト14件が通過した。再送、キー再利用の拒否、待機と受理の区別、破棄後の再送、保持上限を確認した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次はstatusRequest・discardの通信エンベロープ、ProposalStatus出力、永続保持と原子的な適用のホスト接続を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の事前検査での結果blob復元

- 固定5.4.0 Efficient Exchange §§8–10 に沿い、両SDKで不足する結果メンバーをcopy・literalレシピから復元する。copyに必要な未提供入力を識別子で報告し、復元後にネイティブ検査と文書範囲照合を行う。
- Node 24.19.0 のソース実行テスト14件が通過した。copy元の不足、ScoreとManifestの復元、元のローカル入力の保持を確認した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次は取引の保持、冪等性、単調な状態番号とホスト受理境界を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の提案リソース事前検査

- 固定5.4.0 Efficient Exchange §§9–10 に沿い、両SDKで基準・結果在庫とローカルメンバーの不足を正確な識別子で報告する。すべてある場合は既存OSTFP読込によるネイティブバインディング照合と文書範囲の検査を行う。
- Node 24.19.0 のソース実行テスト14件が通過した。素材未提供、ローカル検査成功、素材バイト列の不一致を確認した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次は復元可能な結果blobをレシピで供給し、取引状態保持とホスト受理の境界を実装する。正式リリース準備は未完了。

## 2026-11-27 — M4の提案文書の実値範囲検査

- 固定5.4.0 Efficient Exchange §9 に沿い、両SDKで供給された基準・結果文書のバイト識別子を確認し、許可・保護範囲を実値で照合する。Manifestバインディング差分を変更宣言に対応付ける。文書が未提供なら未照合状態を返す。
- Node 24.19.0 のソース実行テスト14件が通過した。許可範囲内の置換、文書未提供、保護値と許可範囲外の変更拒否を確認した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次はステージングの待機・準備完了の判定と、変更したネイティブバインディングの実データ照合を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4の提案変更宣言と在庫差分の照合

- 固定5.4.0 Efficient Exchange §9 に沿い、両SDKで文書・素材の変更宣言、ルート範囲、JSON Pointer構文、基準と結果のSHA-256、未申告のメンバー差分を検査する。
- Node 24.19.0 のソース実行テスト14件が通過した。素材変更の宣言有無と不正なPointerの拒否を確認した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次は原本文書を用いた許可・保護範囲の実値検査とManifestバインディング変更を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のBoundProposal入力と在庫の照合

- 固定5.4.0 Efficient Exchange §§3・8–9 とスキーマに沿い、両SDKでproposeエンベロープ、原本ダイジェスト、読み取り値、供給された基準・結果在庫、レシピ出力の所属を検査する。未提供在庫の状態も明示する。
- Node 24.19.0 のソース実行テスト14件が通過した。在庫の有無と在庫外レシピ出力の拒否を確認した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次は文書・素材の変更記述子、変更の網羅性、許可・保護JSON Pointerを検査する。正式リリース準備は未完了。

## 2026-11-27 — M4のBlobRecipe復元

- 固定5.4.0 Efficient Exchange §8 とスキーマに沿い、両SDKで独立BlobRecipeを読み、完全なローカルcopy元とliteralを照合する。出力の合計長・SHA-256が一致した場合だけ返す。
- Node 24.19.0 のソース実行テスト14件が通過した。復元成功、入力の欠落・改変、上限超過、最終ダイジェスト不一致を確認した。正式なTypeScriptビルド・型検査とPython実行は未実施。
- 次はBoundProposalの原本とエンベロープの検査および結果在庫とのレシピ照合を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のFragment値検証と直接素材依存

- 固定5.4.0 Efficient Exchange §7 に基づき、両SDKで応答値を照合済みのローカル文書と比較し、未提供・不一致・一致を区別した。Coreリソース選択で対応が確認済みの直接素材を列挙する。推移的な閉包は未実装。
- Node 24.19.0 のソース実行テスト13件が通過した。値の改変検出、未取得素材を直接依存として記載するケースを確認した。正式なTypeScriptビルド・型検査およびPython実行は未実施。
- 次はM4のBlobRecipeの入力検査と復元を進め、Fragmentの依存列挙を段階的に拡大する。正式リリース準備は未完了。

## 2026-11-27 — M4のFragment応答とCoreエンティティ照合

- 固定5.4.0の docs/EFFICIENT_EXCHANGE.md §7 と対応スキーマに従い、両SDKでFragment応答の在庫・文書・選択子を照合し、実ペイロード長と重複を検査する。ローカル選択では所有者指定のないCore TrackとSectionのID照合を追加した。
- Node 24.19.0のソース実行テスト13件が通過し、Track選択と応答の重複拒否を確認した。正式なTypeScript型検査・ビルドとPython実行は未実施。
- 次は受信値を固定文書と比較し、対応するリソース参照の依存列挙を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のFragment解決とTypeScriptソース実行確認

- 固定5.4.0の docs/EFFICIENT_EXCHANGE.md §7 と対応スキーマに沿い、両SDKで在庫・文書識別子を照合し、JSON Pointerによる選択値と省略理由を生成する。UTF-8バイト上限を適用し、依存関係の完全性は主張しない。
- Node 24.19.0の型構文変換とモジュール解決フックでTypeScriptテスト13件が通過した。検証中にテストの改行リテラルとSdkErrorの循環参照を修正した。コンパイル・型検査は未実施。Python実行ファイルは利用できず、Pythonテストは未実施。
- 次はFragment応答エンベロープの検査と、対応するCoreエンティティ参照の照合を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のfragmentRequest入力検査とblob共通データ接続

- 固定5.4.0の docs/EFFICIENT_EXCHANGE.md §§6–7 と対応スキーマに沿い、両SDKで固定在庫へのfragmentRequestの構造を検査した。blobの共通データを既存テスト入口へ接続し、順序・重複・欠落・空blob・全体SHA-256不一致を検査対象にした。
- ビルド・型検査・テスト・例の実行は未実施。次は固定在庫と照合済みのローカルJSONを用いて選択を解決し、省略理由を報告する。正式リリース準備は未完了。

## 2026-11-27 — M4のローカルblob範囲応答

- 固定5.4.0の docs/EFFICIENT_EXCHANGE.md §6 に従い、両SDKで完全なblobを照合し、要求区間だけを含むローカル応答を生成する。順不同、重複、欠落、空blob、全体SHA-256不一致の共通確認データを追加した。
- ビルド・型検査・テスト・例の実行は未実施。次は共通データを既存テスト入口へ接続し、fragmentRequestの入力検査へ進む。正式リリース準備は未完了。

## 2026-11-27 — M4のblobチャンクのローカル組み立て

- 固定5.4.0の docs/EFFICIENT_EXCHANGE.md §6 に従い、両SDKで順不同のチャンクを組み立て、重複区間・欠落・全体SHA-256を確認する処理を追加した。チャンク数・全体バイト数の上限を設定できる。
- ビルド・型検査・テスト・例の実行は未実施。次は両SDKの転送確認用データと、ローカルblobからの範囲応答を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のblob要求とチャンク応答の検査

- 固定5.4.0の docs/EFFICIENT_EXCHANGE.md §6 と対応スキーマに沿い、両SDKで要求範囲、応答の相関、正確な復号長とチャンクSHA-256を照合した。単一チャンクが全体を覆う場合は全体SHA-256も比較する。
- ビルド・型検査・テスト・例の実行は未実施。次は重複区間の整合性、全区間の充足、組み立て後の全体SHA-256を検査する。正式リリース準備は未完了。

## 2026-11-27 — M4の在庫応答の検査と共通データ

- 固定5.4.0の docs/EFFICIENT_EXCHANGE.md §§2–5 と在庫応答スキーマに従い、両SDKでエンベロープを検査し、復号在庫と別に保持する。共通確認データで原本、照合状態、読み取り値の不一致拒否を扱う。
- ビルド・型検査・テスト・例の実行は未実施。次はblobRequestとblobChunkの範囲・ダイジェストを検査する。正式リリース準備は未完了。

## 2026-11-27 — M4の在庫バインディングのリソース側照合

- 固定5.4.0の docs/EFFICIENT_EXCHANGE.md §4 および docs/PACKAGE_AND_MIGRATION.md のネイティブ規則に従い、両SDKで照合済み文書のリソース種類・ID・属性を素材宣言と比較する。素材バイト列の照合結果は別に保持する。
- ビルド・型検査・テスト・例の実行は未実施。次は在庫応答のエンベロープと原本・バインディング診断の共通確認用データを扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のローカル在庫・Manifest原本照合

- 固定5.4.0の docs/EFFICIENT_EXCHANGE.md §4 とManifestバインディングのスキーマに従い、両SDKに実メンバーの有無と識別子の照合を追加した。Manifestは読み取り値も比較し、バインディングの文書・素材の宣言先とキー重複を検査する。
- ビルド・型検査・テスト・例の実行は未実施。次は検証済み文書のリソース宣言を使ったバインディング照合を扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のBoundInventory原本と宣言の照合

- 固定5.4.0の docs/EFFICIENT_EXCHANGE.md §§3–4 と対応スキーマを参照し、両SDKで独立BoundInventoryのBase64・バイト長・SHA-256・読み取り値の一致を検査した。Manifestと宣言メンバーの対応も検査する。
- 実メンバーの入手可能性、Manifest原本の照合およびネイティブ依存関係は未実装。ビルド・型検査・テスト・例の実行は未実施。次は提供されたManifest原本とローカルメンバーを扱う。正式リリース準備は未完了。

## 2026-11-27 — M4のEfficient Exchange在庫要求の入力検査

- 固定5.4.0の docs/EFFICIENT_EXCHANGE.md §§2・5、SDK_CONTRACT.md、ExchangeとCommonのスキーマを参照し、両SDKでinventoryRequestの構造を検査して原本を保持するAPIを追加した。要求された在庫の読み込みや公開は対象外。
- M3の方向別検証項目を記録した。ビルド・型検査・テスト・例の実行は未実施。次はBoundInventoryのバイト照合とManifestの素材閉包を扱う。正式リリース準備は未完了。

## 2026-11-27 — M3の最小OSTFPと明示的な省略の共通確認用データ

- 固定5.4.0の docs/OSTF_LITE.md §§9–10 と docs/PACKAGE_AND_MIGRATION.md のパッケージ識別規則を参照し、両SDKにアーカイブの原本識別子、ManifestとScoreの別々の拒否、明示した副題・言語一覧の省略と指定外項目の拒否を確認する共通データを追加した。
- ビルド・型検査・テスト・CLI実行は未実施。次はM3の方向別範囲と検証項目を整理し、固定5.4.0のM4 Exchange入力の検査に着手する。正式リリース準備は未完了。

## 2026-11-27 — M3の厳密なLite逆変換とレポートの共通データ

- 固定5.4.0の docs/OSTF_LITE.md §§9–10 と実装プロファイルの方向別定義を参照した。独立Coreの正準Lite出力、変換元・出力識別子、拒否時の損失と64件上限を両SDKの既存テスト入口で確認できるデータを追加した。
- ビルド・型検査・テスト・CLI実行は未実施。次は最小OSTFPと明示的なメタデータ省略の共通データを追加し、方向別のリリース範囲を点検する。正式リリース準備は未完了。

## 2026-11-27 — M3のPython Lite変換CLI

- 固定5.4.0のLite変換を呼び出す Python CLI を実装した。独立Liteの展開、独立Coreの厳密な逆変換、任意の変換レポートを扱う。バイト数とイベント数を制限し、出力ファイルとレポートは排他的に新規作成する。
- TypeScriptはライブラリとして引き続き利用する。ビルド・型検査・テスト・CLI実行は未実施。次は逆変換とレポートの両SDK共通確認用データを追加し、M3の規定との差を見直す。正式リリース準備は未完了。

## 2026-11-27 — M3のLite共通確認用データと残作業

- 固定5.4.0の docs/OSTF_LITE.md §§1・3–5 の規則をもとに、数値字句、Unicode、重複キー、出力バイト上限の共通データを追加し、両SDKの既存テスト入口から読み込むようにした。
- ビルド・型検査・テスト・例の実行は未実施。M3の残作業としてローカルCLI、両方向の互換性確認と拒否レポートの範囲確認を開発計画に記録した。次は既存の変換APIを用いるCLIを扱う。正式リリース準備は未完了。

## 2026-11-27 — M3のLite変換の数値検査とUTF-8出力の統一

- 固定5.4.0の docs/OSTF_LITE.md §§1・3・5・9 に沿い、Liteのバイト展開にも逆変換と共通の十進値照合を適用した。BPMの精度が丸めで失われる入力を拒否する。Pythonの出力は日本語などをUTF-8で保持し、バイト上限を実際の符号化量で判断する。
- ビルド・型検査・テスト・例の実行は未実施。次は数値字句、Unicode、出力上限に関する両言語の互換性確認用データを整える。正式リリース準備は未完了。

## 2026-11-27 — M3のSong言語一覧の損失許容変換

- 固定5.4.0の Core Song スキーマと docs/OSTF_LITE.md §10 に基づき、両SDKの明示的な省略範囲にSongの languages を追加した。歌詞文書の language は再展開照合の対象に残し、失われる配列を原本上の位置で報告する。
- SDKの対応範囲を実装に合わせて更新した。安定IDを持つジャンル・ムード、一般の音楽情報、OSTFPの損失許容変換は未実装。ビルド・型検査・テスト・例の実行は未実施。次は両SDKの入力境界と直列化の差を点検する。正式リリース準備は未完了。

## 2026-11-27 — M3のSongメタデータの損失許容Lite変換

- 固定5.4.0の docs/OSTF_LITE.md §10 に従い、両SDKで明示指定された副題・説明だけを省略する独立Core向け変換を追加した。項目ごとの損失と入出力の識別子を記録し、残りは厳密な再展開比較を行う。
- ビルド・型検査・テスト・例の実行は未実施。次はLite変換のリリース範囲と残る制約を点検し、全損失を列挙できる範囲で損失許容変換を拡張する。正式リリース準備は未完了。

## 2026-11-27 — M3のLite逆変換候補の原本位置診断

- 固定5.4.0の docs/OSTF_LITE.md §§9–10 に沿い、両SDKでテンポ・拍子、Section、コード、ノートの候補生成時の拒否に原本上の位置を付け、該当する損失コードに対応づけた。
- ビルド・型検査・テスト・例の実行は未実施。次は対応する変換とすべての損失を明示できる範囲で損失許容変換に着手する。正式リリース準備は未完了。

## 2026-11-27 — M3のOSTFP文書別拒否理由の集約

- 固定5.4.0の docs/OSTF_LITE.md §§9–10 に沿い、両SDKでManifestとScoreの独立した拒否理由を同じレポートに載せる。生成したLite候補の構造検査に失敗した場合も、Scoreルートを指す拒否理由として返す。
- ビルド・型検査・テスト・例の実行は未実施。次は候補生成時に原本上の位置をより詳しく特定し、厳密変換と明示的な損失許容変換の残作業を整理する。正式リリース準備は未完了。

## 2026-11-27 — M3の厳密なLite逆変換拒否レポート

- 固定5.4.0の docs/OSTF_LITE.md §10 と schema/ostf-lite-1.0.schema.json に沿い、両SDKでCoreおよびOSTFPの構造上の拒否をレポートに記録する。原本識別子と観測した理由を保持し、出力成果物の記載は省略する。
- レポートは検出できた構造上の理由に限定する。ビルド・型検査・テスト・例の実行は未実施。次はManifestとScoreの独立理由および再展開前の拒否を扱う。正式リリース準備は未完了。

## 2026-11-27 — M3のLite逆変換の複数拒否診断

- 固定5.4.0の docs/OSTF_LITE.md §§9–10 に基づき、両SDKでCoreの再展開比較とOSTFP Manifestの独立条件から複数の拒否理由を集める。従来の最初の理由と位置を保持し、最大64件と超過フラグを返す。
- 変換候補を作れない場合は早期に拒否する。ビルド・型検査・テスト・例の実行は未実施。次は理由を規定の損失コードに対応づけ、原本の識別子を含む拒否レポートを扱う。正式リリース準備は未完了。

## 2026-11-27 — M3のLite変換成功レポート

- 固定5.4.0の docs/OSTF_LITE.md §10 と schema/ostf-lite-1.0.schema.json の ConversionReport に沿い、両SDKで厳密なバイト変換の成功レポートを実装した。指定されたURIと実際の入出力識別子を記録する。
- ビルド・型検査・テスト・例の実行は未実施。次は独立の拒否理由を収集し、拒否レポートに反映する。正式リリース準備は未完了。

## 2026-11-27 — M3の最小OSTFPからLiteへの厳密な逆変換

- 固定5.4.0の docs/OSTF_LITE.md §9 と schema/ostf-package-manifest-1.4.schema.json に沿い、両SDKで最小OSTFPの厳密な逆変換を実装した。必須のprojectIdに既定値がないため、呼び出し側がラッパー専用と明示した値を照合する。意味のある同梱データやScoreと異なるManifest曲名があれば拒否する。
- ビルド・型検査・テスト・例の実行は未実施。次は実際の変換元・出力の識別子を使う正式レポートを実装する。正式リリース準備は未完了。

## 2026-11-27 — M3の厳密なLite逆変換の拒否診断

- 固定5.4.0の docs/OSTF_LITE.md §§9–10 を参照し、両SDKの厳密な逆変換が構造の不一致を検出した場合に、理由と原本上のJSON Pointerを持つエラーを返すようにした。既存のSDKエラーコードは維持する。
- 最初の不一致を報告する実装で、全損失を網羅した正式レポートは未実装。ビルド・型検査・テスト・例の実行は未実施。次は意味のある同梱文書・素材・メタデータがない範囲でOSTFPの厳密な逆変換を扱う。正式リリース準備は未完了。

## 2026-11-27 — M3の厳密なCoreからLiteへのバイト逆変換

- 固定5.4.0の docs/OSTF_LITE.md §§9–10 に沿い、両SDKで独立Coreの元バイト列、Lite出力、双方のSHA-256とバイト長を取得できるようにした。等価な十進表記を許容し、読み取り時に数値が丸められる入力を拒否する。
- ビルド・型検査・テスト・例の実行は未実施。次は厳密変換の拒否理由を構造化し、その後OSTFPのラッパーを扱う。正式リリース準備は未完了。

## 2026-11-27 — M3の厳密なCoreからLiteへの論理値逆変換

- 固定5.4.0の docs/OSTF_LITE.md §9 に沿い、両SDKで標準のLite表記を組み立て、再展開したCoreと入力を比較する。生成ID、任意フィールドの省略と配列順を含めて一致した場合に限り返す。
- ビルド・型検査・テスト・例の実行は未実施。次はCoreバイト入力と成果物識別子を追加し、拒否理由の構造化とOSTFPの扱いを進める。正式リリース準備は未完了。

## 2026-11-27 — M3のLiteからのCoreバイト出力

- 固定5.4.0の docs/OSTF_LITE.md §§1・8・10 に沿い、両SDKでLite原本とCore出力のバイト列および実際のSHA-256・バイト長を返す変換APIを追加した。入力・出力バイト数と展開イベント数に上限を設ける。
- 正式な変換レポートと逆変換は未実装。ビルド・型検査・テスト・例の実行は未実施。次は厳密なCoreからLiteへの逆変換と再展開による論理値照合を扱う。正式リリース準備は未完了。

## 2026-11-27 — M3のLiteバイト入力と時刻字句の検査

- 固定5.4.0の docs/OSTF_LITE.md §§3–5、schema/ostf-lite-1.0.schema.json に沿い、両SDKでUTF-8入力を展開し、元バイト列を保持するAPIを追加した。重複キーと、浮動小数点への丸めによって時刻が有効な刻みに見える数値を拒否する。
- ビルド・型検査・テスト・例の実行は未実施。次はCoreバイト出力と変換元・変換結果の識別子を扱う。正式リリース準備は未完了。

## 2026-11-27 — M3のLite論理値展開

- 固定5.4.0の docs/OSTF_LITE.md §§3–8 と schema/ostf-lite-1.0.schema.json に沿い、TypeScriptとPythonでLite 1.0.0の論理値を検査し、Core 5.4.0のタイムライン、コード、旋律、未同期の歌詞を生成する。生成イベント数の上限を受け取る。
- ビルド・型検査・テスト・例の実行は未実施。次は原バイト列からの重複キー・数値字句検査、変換成果物の識別子、厳密な縮約を扱う。正式リリース準備は未完了。

## 2026-11-27 — M2のOSTFP副題追加・削除プレビュー

- 固定5.4.0の Core Song スキーマと docs/PACKAGE_AND_MIGRATION.md §2 に沿って、両SDKでOSTFPの副題追加・削除プレビューを実装した。既存の参照一覧、確認対象、更新後のSHA-256、ZIP32容量の計算を共用する。
- ビルド・型検査・テスト・例の実行は未実施。次のM3に向け、固定5.4.0の docs/OSTF_LITE.md §§1–5 と実装プロファイルの方向別サポートを確認した。次は Lite 1.0.0 の入力検査と、既定値・小節・コード・ノート時刻の正確な展開に着手する。正式リリース準備は未完了。

## 2026-11-27 — M2の独立Core副題プレビューとOSTFPでの追加・削除

- 固定5.4.0の Core Song スキーマと docs/PACKAGE_AND_MIGRATION.md §2 に沿って、両SDKで独立Coreの副題追加・削除プレビューを実装した。空文字列と項目の不在を区別する。OSTFPでの追加・削除保存も実装し、既存の限定編集と同じダイジェスト更新処理を使う。
- ビルド・型検査・テスト・例の実行は未実施。次はOSTFPでの副題追加・削除プレビューを実装する。正式リリース準備は未完了。

## 2026-11-27 — M2の独立Core副題追加と削除

- 固定5.4.0の schema/ostf-5.4.0.schema.json の Song 定義を参照し、両SDKで副題の追加と明示的な削除を実装した。原本を照合し、追加は曲名トークンの直後に挿入し、削除は副題メンバーとカンマ1個を取り除く。
- 追加・削除プレビューとOSTFPへの適用は未実装。ビルド・型検査・テスト・例の実行は未実施。次は独立Coreの追加・削除プレビューを扱う。正式リリース準備は未完了。

## 2026-11-27 — M2のOSTFP副題編集プレビュー

- 固定5.4.0の Core Song スキーマと docs/PACKAGE_AND_MIGRATION.md §2 に従い、両SDKのOSTFP副題プレビューを追加した。曲名と共通の処理で参照、確認対象、更新後のSHA-256とZIP32出力容量を求める。
- 同値なら変更対象と確認対象の一覧は空。同梱文書などに確認対象がある場合は更新後の参照ダイジェストとZIP32容量を省略する。ビルド・型検査・テスト・例の実行は未実施。次は副題が存在しない場合の挿入と明示的な削除の仕様を扱う。正式リリース準備は未完了。

## 2026-11-27 — M2のOSTFP副題置換

- 固定5.4.0の Core Song スキーマと docs/PACKAGE_AND_MIGRATION.md §2 を参照し、両SDKでOSTFP内の既存副題を置換するAPIを追加した。曲名編集と同じ処理で、対応するProduction・Expression・DSPへの参照とManifestのダイジェストを更新し、ローカル素材とバインディングを保持する。
- 副題プレビューのパッケージ版と副題の追加・削除は未実装。ビルド・型検査・テスト・例の実行は未実施。次はパッケージ版のプレビューを実装する。正式リリース準備は未完了。

## 2026-11-27 — M2の独立Core副題編集プレビュー

- 固定5.4.0の schema/ostf-5.4.0.schema.json の Song 定義に従い、両SDKで既存の副題の変更前後の値、SHA-256、バイト長、変更ポインターを返す。プレビューと保存は同じ置換処理を使う。同値なら変更ポインターは空。
- ビルド・型検査・テスト・例の実行は未実施。次は OSTFP の同梱文書依存関係を確認し、副題置換への再結合処理の適用範囲を定める。正式リリース準備は未完了。

## 2026-11-27 — M2の独立Core副題置換

- 固定5.4.0の schema/ostf-5.4.0.schema.json の Song 定義と COMPLETE_MANUAL.md の副題記述を参照した。TypeScriptとPythonで原本識別子を照合し、既存の /song/subtitle の文字列トークンだけを置換する操作を公開APIに追加した。値が同じ場合は原本を返す。
- 副題が存在しない入力への追加、削除、OSTFPへの適用は未実装。ビルド・型検査・テスト・例の実行は未実施。次は副題編集のプレビューを追加する。正式リリース準備は未完了。

## 2026-11-27 — M2のOSTFP曲名編集でのZIP32出力容量

- 固定5.4.0の docs/PACKAGE_AND_MIGRATION.md のパッケージ構造を踏まえ、両SDKで無圧縮ZIP32のサイズ計算を保存と共有した。変更があり確認対象がないとき、プレビューは予測バイト長と上限超過フラグを返す。ローカル素材のバイト長も計算に含める。
- ビルド・型検査・テスト・例の実行は未実施。次は固定5.4.0スキーマと同梱文書依存関係を確認し、曲名以外のCoreメタデータの限定編集に着手する。正式リリース準備は未完了。

## 2026-11-27 — M2のOSTFP曲名編集プレビューと出力の共通化

- 固定5.4.0の docs/PACKAGE_AND_MIGRATION.md §2に沿った文書更新処理を両SDKで共用し、各参照に変更後SHA-256を返す。外部素材宣言がある場合はManifestを確認対象に含める。
- 確認対象がある場合は変更後値を省略する。ビルド・型検査・テスト・例の実行は未実施。次はZIP32のサイズと出力制限をプレビューで扱う。正式リリース準備は未完了。

## 2026-11-27 — M2のExpressionとPortable DSPを含むOSTFP曲名再結合

- 固定5.4.0の `docs/PACKAGE_AND_MIGRATION.md` §2、`docs/MUSICAL_EXPRESSION.md` §9、`docs/PORTABLE_DSP.md` および両1.0スキーマを参照した。両SDKの限定出力でScore参照を先に更新し、Productionを参照するExpression・DSPのダイジェストとManifestの文書ダイジェストを連鎖更新する。
- 履歴、Expressionのレポート、DSPの代替レンダー、ProductionのAudio Model、拡張は確認対象。ビルド・型検査・テスト・例の実行は未実施。次は出力処理を共用してプレビューに文書ごとの変更後ダイジェストを載せる。正式リリース準備は未完了。

## 2026-11-27 — M2のProductionのみを持つOSTFP曲名再結合

- 固定5.4.0 `docs/PACKAGE_AND_MIGRATION.md` §2を参照し、両SDKでScore・Production・Manifestのダイジェストを整合させた曲名編集出力を追加した。ローカル素材とバインディングを維持する。
- Audio Modelの `scoreSha256` とホスト拡張は別途確認を要するため対象外とし、プレビューの確認対象に追加した。D6-111、対応範囲、API、確認例を更新した。
- ビルド・型検査・テスト・例の実行・公開は未実施。次はExpressionとPortable DSPの再結合の適用範囲を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M2のローカル素材付きOSTFP曲名限定出力

- 固定5.4.0 `docs/PACKAGE_AND_MIGRATION.md` §1・§3に沿い、両SDKでローカル素材があるOSTFPの曲名とScoreダイジェストを更新できるようにした。素材のパス・バイト列とバインディングを保持し、3メンバー専用APIの対応範囲を維持する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はProductionのみを持つパッケージの限定再結合を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M2の最小OSTFP曲名限定出力

- 固定5.4.0 `docs/PACKAGE_AND_MIGRATION.md` §1に沿い、両SDKで原本識別子を照合し、3メンバーOSTFPのScoreとManifestのダイジェストを更新したZIP32を返す。原本、元のパス、変更対象外の文書バイトは保持する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次は変更しないローカル素材とバインディングを持つパッケージの出力を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M2のOSTFP曲名編集影響プレビュー

- 固定5.4.0 `docs/PACKAGE_AND_MIGRATION.md` §1・§2に従い、両SDKでScore変更時に影響するManifest・ネイティブ文書のダイジェスト参照を文書パスとJSON Pointer付きで報告する。履歴や不透明なデータは確認対象に載せる。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次回は最小OSTFPで整合するScore・Manifestの限定出力を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M2の独立Core曲名編集プレビュー

- 固定5.4.0の `song.title` とM2方針に基づき、両SDKで編集前後の識別子と曲名、変更箇所を報告するプレビューを追加した。置換と同じバイト生成を共用し、実際の編集では原本識別子を再照合する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はOSTFP Score変更に影響されるダイジェストの参照先調査を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M2の独立Core曲名限定編集

- 固定5.4.0スキーマの `song.title` とM2の限定編集方針に沿い、両SDKに原本のSHA-256・バイト長を照合する曲名編集を追加した。該当JSON文字列だけを置き換え、ほかのバイトと原本を保持する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次は編集プレビューと結果識別子を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1の固定Visit Clip Choice依存診断

- 固定5.4.0の `dependencies` と `ref` のCore Validator検査を両SDKの固定Visit照会と共用した。Clip Choiceの共有依存に矛盾があれば入力位置を返し、候補を持つ固定Trackを未対応として報告する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はM2の独立Coreタイトル編集の原本照合と変更範囲を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のClip Choice素材・音源・識別情報依存

- 固定5.4.0のCore `ref` 列挙と各格納位置を参照した。両SDKの独立Core Validatorで、素材、音源設定、貢献者とクレジット、Phrase Library、生成・来歴など残りの型の保存IDを照会する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・外部素材の取得・公開は未実施。次は固定Visit照会での依存解決の共用を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のClip Choiceハーモニー・歌詞依存

- 固定5.4.0の `ref`、`harmony`、`timeline`、`lyrics` を参照した。両SDKでcurrentのコード、スケール、調の変更、歌詞文書・フレーズ・単位・アラインメント・Voiceへの依存を保存IDで解決する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次は素材、音源設定、識別情報の依存を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のClip Choice依存参照Validator診断

- 固定5.4.0の `dependencies`、`ref`、`clipChoices` と継承Core §67を参照した。両SDKで依存スコープと参照の重複を検査し、currentの対応型について欠落・曖昧さをJSON Pointerで報告する。非currentの参照は保持し、未対応型を区別する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はハーモニーと歌詞の依存解決を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のCore Clip Choice Validator診断

- 固定5.4.0のCore `clipChoices`、`clipChoiceGroup`、`clipCandidate` と継承Core §67・§77、Take／Comp §4を参照した。両SDKで選択・候補の参照切れ、重複、Take Groupとの所有競合、異なるグループ間の未解決な共有をJSON Pointerで報告する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はClip Choiceの依存参照と状態の扱いを検査する。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のCore保存済みVisit上書きValidator診断

- 固定5.4.0の `takeVisitSelection51` と継承Take／Comp §9.1を参照した。両SDKの独立Core Validatorで、有限Plan・Visit、実際のソース区間、上書き組の重複とComp参照を検査する。Productionと同じ処理を使い、PlanとVisitの参照エラーを各入力フィールドで示す。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はCore Clip Choiceの候補と選択参照の診断を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のAudio Compクロップ対応Validator診断

- 固定5.4.0の継承Take／Comp §8に基づく既存のクロップ照合を両SDKのパッケージValidatorに接続した。位相、ゲイン、フェード包絡の差異と部分フェードの表現不能を出力Regionの位置で示し、照合結果を添える。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・音声デコード・公開は未実施。次はCoreの保存済みVisit上書きの独立Validator診断を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のAudio Comp構成RegionメタデータValidator診断

- 固定5.4.0のProduction 0.7 Region・audioSourceと継承Take／Comp §8を参照した。両SDKで候補と出力のフェード総長、素材参照、宣言フレーム範囲の不整合をRegionまたは素材フィールドのJSON Pointer付きで報告する。Audio Visitと検査を共用した。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・デコード・公開は未実施。次は位相・ゲイン・フェード包絡のクロップ診断をValidatorへ接続する。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のAudio CompトランジションValidator診断

- 固定5.4.0のProduction 0.7 `takeTransition51` と継承Take／Comp §8に基づき、両SDKのパッケージValidatorから、宣言窓、候補範囲、出力重複、保存フェードの診断を取得可能にした。Audio Visitの検査を共用し、Compごとに最初の不整合を報告する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はRegionのフェード総長と素材フレーム範囲の詳細な診断を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のCore MIDI Comp Noteリンクと無音のValidator診断

- 固定5.4.0の `takeNoteLink51` と継承Take／Comp §6・§7に基づき、両SDKのCore Validatorでリンク両端、組の重複、出力Note IDの衝突と出力ゲートの明示的無音への侵入をJSON Pointer付きで報告する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はAudio Compのトランジション窓、出力重複、フェード長のValidator診断を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のComp実体化済み出力Validator診断

- 固定5.4.0の継承Take／Comp §4・§6を参照した。両SDKで出力の有無・所属・区間、保存フラグ、管理対象の再利用とMIDI出力Clipの重複をJSON Pointer付きで報告する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はCore MIDI Compのノートリンクと明示的無音を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のComp編集マップValidator診断

- 固定5.4.0の `midiCompRegion51`、Production 0.7の `audioCompRegion51` と継承Take／Comp §5を参照した。両SDKのCoreとProduction Validatorで、編集マップの隙間・重複・範囲外、候補とTakeの対応、無音区間の参照をJSON Pointer付きで報告する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次は実体化済み出力の有無、所属、保存時フラグの診断を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のTake Group区間Validator診断

- 固定5.4.0の継承Take／Comp §3・§4に基づき、両SDKのCoreとProduction Validatorで、同一所有者のグループ重複、同一Takeの候補重複、参照と所属範囲、未所属素材の重複をJSON Pointer付きで報告する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はComp編集マップの区間分割と候補参照の診断を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のSectionアンカーと親TakeのValidator診断

- 固定5.4.0の継承Take／Comp §3・§4に基づき、CoreとProductionの両SDK ValidatorでSectionアンカーの不整合、Take IDの重複、親参照の欠落と循環をJSON Pointer付きで報告する。再生照会と検査を共用した。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はグループと候補の区間・所属範囲の診断を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のlive選択と履歴のValidator診断

- 固定5.4.0の `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` と継承Take／Comp §9.2・§12を参照した。両SDKのCoreとProduction Validatorで、live候補と重み、履歴順序の診断をJSON Pointer付きで報告する。再生照会と検査を共用した。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はSectionアンカーと親Take参照の診断を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のProduction Audio保存済みVisit上書きValidator

- 固定5.4.0の `takeVisitSelection51` と継承Take／Comp §9.1に従い、両SDKのパッケージValidatorが保存済みAudio上書きの重複、参照エラー、無効なソース選択と非交差を診断する。Productionの文書パスと参照位置を返し、既定100,000の作業上限を設けた。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はliveポリシーと履歴の発生箇所付き診断を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のProduction Audio保存時選択Validator

- 固定5.4.0のProduction 0.7と継承Take／Comp §4–6の保存時選択診断を、両SDKのパッケージValidatorから取得可能にした。文書パス、JSON Pointer、対象IDを返し、従来の照会の診断コードを維持した。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はAudio Visit上書きの参照診断を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のCore Take Group Validator

- 固定5.4.0の継承Take／Comp §4・§5に対応する限定Validatorを両SDKに追加した。グループ・Comp ID、所有Track、保存時選択の問題を診断コードとJSON Pointerで返し、有限Visit照会と検査を共用する。
- STATUS、D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はProduction Audioの保存時選択診断をパッケージValidatorへ接続する。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のTake Group識別子と保存時選択

- 固定5.4.0の継承Take／Comp §4・§5を参照した。両SDKのCore Visit照会でTrackの実現方針にかかわらずグループID・所有Track・保存時Comp参照を検査する。Audioの既存診断に加え、グループの所有チャンネルの欠落と種別違反を点検する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はValidatorでTake Group診断と発生箇所を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のTake Group live選択と選択履歴

- 固定5.4.0の `takeLiveSelection51`、`takeLiveCandidate51`、`takeSelectionHistory51` と継承Take／Comp §9.2・§12を参照した。両SDKで現行live候補と重み、履歴の順序を検査し、履歴の削除済みIDを保持する。Audio live照会と検査を共用した。
- 有限の候補重みの総和が数値範囲を超える場合のAudio live選択は、最大重みで比率を正規化する。D6-111、対応範囲、API、確認例を更新した。
- ビルド・型検査・テスト・例の実行・公開は未実施。次はTake Groupの識別子と保存時選択の一貫性を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のProduction Audio Take区間所有

- 固定5.4.0のProduction 0.7 `audioTake51`、`audioTakeGroup51` と継承Take／Comp §3・§4を参照した。両SDKで、同一Take内候補、同一チャンネルのグループ、未所属Regionとグループの半開区間の重複を点検する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はlive選択と履歴の現行・過去参照を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のAudio Compクロップのフェード包絡

- 固定5.4.0のProduction 0.7 Regionフェード規則と継承Take／Comp §8を参照した。両SDKで元のフェードが出力に保持されるか、ランプの一部を切り出したため既存Regionのフェードで表現できないかを区別して報告する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・音声デコード・公開は未実施。次はAudio Take内の候補区間の重複とチャンネル内のグループ範囲を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のAudio Compクロップのゲインと端数フレーム

- 固定5.4.0のProduction 0.7 Region `gainDb` と継承Take／Comp §8を参照した。両SDKは保存ゲインの一致と算出可能な理想フレーム範囲を別項目で返す。分数は正確な文字列の組で返し、丸めや保存データの更新は行わない。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・音声デコード・公開は未実施。次は元のフェード包絡の維持と表現可能性を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のProduction Audio Compクロップ照合

- 固定5.4.0のProduction 0.7と継承Take／Comp §8に基づき、両SDKで単一候補に対応するトランジションなしのRegion出力を照合する。fitは開始位置とレート、nativeはテンポ積分による開始位置と枯渇考慮後の終了位置を点検する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・デコード・公開は未実施。次はゲインと端数フレーム近似の開示を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のProduction Audio Comp構成Regionの素材範囲

- 固定5.4.0のProduction 0.7 Region・audioSourceと継承Take／Comp §8に基づき、両SDKで候補および全出力のグループ範囲、合計フェード長、宣言フレーム範囲を点検する。既存の素材フレーム上限検査を共用した。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・デコード・公開は未実施。次はnative／fitのクロップ位相とレートの検査を扱う。正式規格とSDKのリリース準備は未完了。

## 2026-11-27 — M1のProduction Audio Comp線形出力フェード

- 固定5.4.0のProduction 0.7 Regionフェードと継承Take／Comp §8に基づき、両SDKで `regions` 出力の重複・宣言窓・フェード長の一致を点検する。音声や保存値は変更しない。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はRegion内のフェード総長とデコード済み素材の範囲を扱う。正式規格とSDKのリリース準備は未完了。

## 2026-11-27 — M1のProduction Audio Compトランジション窓

- 固定5.4.0のProduction 0.7 `takeTransition51` と継承Take／Comp §8を参照した。両SDKでトランジション窓の接続点、両候補のソースTick範囲、窓同士の重複、出力モードとの整合を点検する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次は実体化済みRegionの重複と保存フェードの整合を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のProduction Audio Comp編集マップ

- 固定5.4.0のProduction 0.7 `audioComp51`、`audioCompRegion51` と継承Take／Comp §5・§6を参照した。両SDKのAudio Visit照会で保存済みCompの全区間被覆、候補Regionの参照と区間内包、sourceと出力の有無の整合を点検する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はトランジション窓の接続点・候補範囲・出力モードを検査する。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のProduction Audio Take Groupアンカーと親参照

- 固定5.4.0のProduction 0.7 `audioTakeGroup51.sectionId`、`audioTake51.parentTakeId` と継承Take／Comp §3・§4を参照した。Sectionアンカーの交差、親参照のグループ内解決と循環検査を両SDKでCore MIDIと共用した。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はAudio Comp編集マップの区間・候補参照とトランジション境界を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1の保存済みProduction Audio Visit上書き

- 固定5.4.0のProduction 0.7 `audioTakeGroup51`、`takeVisitSelection51` と継承Take／Comp §9.1を参照した。両SDKで、別の有限Plan／Visitに保存されたAudio Comp上書きも検査する。CoreとAudioで組の一意性とソース区間の検査を共用した。
- ソース区間の共通化で外れた音声区間ヘルパーの参照を修正し、Visitの総長と照会Tickを別の変数にした。D6-111、対応範囲、API、確認例を更新した。
- ビルド・型検査・テスト・例の実行・公開は未実施。次はAudio Take GroupのSectionアンカー、親参照とAudio Compマップを扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1の保存済みCore MIDI Visit上書き

- 固定5.4.0の `takeVisitSelection51` と統合マニュアルの継承Take／Comp §9.1を参照した。両SDKで、固定Trackの保存済み上書きの有限Plan／Visit、組の重複、Comp参照、ソース区間との交差を点検する。ソース区間解決は既存のAudio Visit照会と共用した。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はProduction Audio Take Groupの保存済み上書きへ同等の検査を適用する。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のCore MIDI Take Groupアンカーと親参照

- 固定5.4.0の `midiTakeGroup51.sectionId`、`midiTake51.parentTakeId` と統合マニュアルの継承Take／Comp §3・§4を参照した。両SDKでアンカーの参照解決とソース区間の交差、グループ内の親参照と循環を点検する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次は他の有限Planも含めた保存時Visit上書き参照の検査を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のCore MIDI Take／Comp Clip重複

- 固定5.4.0の `clip`、`midiTake51`、`midiComp51`、`midiTakeGroup51` と統合マニュアルの継承Take／Comp §3・§4・§6を参照した。
- 両SDKの固定Visit照会で、同一Take内の候補、同一Comp内の出力、同一Trackのグループ同士、およびグループと未所属Clipの半開区間の重複を点検する。保存順序を維持する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はSectionアンカー、親Take参照と循環、および残るComp出力の意味検証を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1の固定Visit入口Bank Select

- 固定5.4.0の `controlChangeEvent`、`programChangeEvent` と統合マニュアルの継承Core §86・§92を参照した。両SDKで入口のProgram Changeごとに、同じ論理経路の先行するCC 0・32を関連付け、欠落と順序の衝突を区別する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はTakeとCompのClip区間の重複と、残るComp出力の意味検証を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1の固定Visit入口MIDI値

- 固定5.4.0の `controlChangeEvent`、`programChangeEvent`、`pitchBendEvent` と統合マニュアルの継承Core §86・§92を参照した。両SDKの入口照会で、論理経路とパラメーターごとの最終書き込み値を報告し、最大順序キーの衝突を未解決として扱う。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はBank SelectとProgram Changeの対応、残るComp出力の意味検証を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1の固定Visit入口MIDI順序キー

- 固定5.4.0の対象MIDIイベント定義と統合マニュアルの継承Core §86・§92を参照した。両SDKで連続区間の入口に記録されたCC・Program Change・Pitch Bendの順序キーを報告し、同じ論理経路での衝突と経路未解決を区別する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次は入口で明示された状態と残るComp出力の意味検証を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1の固定Visit MIDI論理経路

- 固定5.4.0の `midi`、`midiBus`、`trackMidi` と統合マニュアルの継承Core §82–84、§92、§96を参照した。
- 両SDKの初期状態警告で、論理Busの参照状態と実効チャンネルを報告する。イベントの保存値を維持し、単一チャンネルTrackの省略を補う。物理ポートと機器状態は未解決のまま扱う。
- D6-111、対応範囲、API、確認例を更新した。SDKビルド・型検査・テスト・例の実行・公開は未実施。次は入口Tickで明示されたイベントの順序と、Comp出力の残る意味検証を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のCore MIDI Comp Noteリンクと明示的無音

- 固定5.4.0の `takeNoteLink51` と統合マニュアルの継承Take／Comp §6・§7 に基づき、両SDKでNoteリンクの両端と組の重複、出力ゲートと無音区間の交差を点検する。
- D6-111、対応範囲、API、確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はMIDI Busとチャンネルの解決、明示された初期状態、Comp出力の残る意味検証を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のCore MIDI Compマップ検査

- 固定5.4.0の `midiCompRegion51` と統合マニュアルの継承Take／Comp §5を参照した。
- 両SDKの固定Visit照会で、Compマップの全区間被覆、保存順、sourceのTake／Clipへの所属と区間内包、silenceの参照禁止を点検する。
- D6-111、対応範囲、API、開発者向け確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次は §6・§7 に沿ったNoteリンクと明示的無音の検査、MIDI経路と初期状態の診断を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1の外部MIDI初期状態の警告

- 固定5.4.0のCore `controlChangeEvent`、`programChangeEvent`、`pitchBendEvent` と統合マニュアルの固定Visitでの発音・切断規則を参照した。
- 両SDKの固定Visit照会で、連続区間の開始より前にある対象イベントを外部MIDI初期状態の警告として別途返す。現在Tickのイベント一覧と原本は維持する。
- D6-111、API、対応範囲、開発者向け確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次はCompマップの参照・区間検証と、明示されたMIDI経路・初期状態の照会を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1の固定Visit Clip Choice選択

- 固定5.4.0のCore `clipChoices`、`clipChoiceGroup`、`clipCandidate` と統合マニュアルの継承Core §67、§77を参照した。
- 両SDKでcurrentの明示候補とnullを扱い、Clipの保存時有効状態を維持する。非currentまたは同一Clipを複数グループが参照する場合、関連する固定Trackを未対応として報告する。
- D6-111、対応範囲、API、開発者向け確認例を更新した。ビルド・型検査・テスト・例の実行・公開は未実施。次は外部MIDIの初期状態とComp出力の意味検証を扱う。正式規格とSDKのリリース準備は未完了。

## 2026-11-27 — M1の固定Visit Core MIDI Comp選択

- 固定5.4.0のCore `midiTakeGroup51`、`midiComp51`、`takeVisitSelection51` と統合マニュアルの継承Take／Comp §6、§9.1を参照した。
- 両SDKの固定Visit照会で保存時Comp、Plan／Visit別のComp、明示的な無音を解決し、実体化済みClipのNoteゲートとMIDI参照を扱う。原本と保存フラグを維持する。
- D6-111、SDK対応範囲、API、開発者向け確認例を更新した。ビルド、型検査、テスト、確認例の実行、音声処理、公開は未実施。
- 次は継承Core §77によるClip Choiceの選択解決、外部MIDI初期状態、Comp出力の意味検証を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のfixed VisitノートゲートとMIDI参照

- 固定5.4.0のCore Track・Clip・Note・midiEvent定義と、統合マニュアルの固定Visitでの発音・連続結合・切断を参照した。
- 両SDKで指定TickのゲートとMIDI参照を調査し、連続区間をまたぐ継続、切断、条件付き確率、活動していない対象Noteを区別する。Core Take／CompとClip Choiceの対象Trackはこの報告の未対応一覧に載せる。
- D6-111、API、マニュアルと例を更新。ビルド・型検査・テスト・音声やMIDI出力・例の実行・公開は未実施。
- 次回はCore側の有限VisitのTake／Comp出力・Clip ChoiceとMIDI初期状態を扱う。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1の有限Visit Core Track入力条件

- 固定5.4.0のCore 5.4.0 performancePlan・visitPart・Track.enabled定義と統合マニュアルの有限Visit、Productionチャンネルおよび音源の独立性を参照。
- 両SDKの有限Visit照会でTrackの有効状態、Part／既定の実現方針、対応チャンネルとSolo・master経路フラグを返す。Score由来入力とProduction Regionを独立に扱う。
- D6-111、API、マニュアルと確認例を更新した。SDKビルド、型検査、テスト、例の実行、音声処理、公開は未実施。
- 次回はfixed VisitでのClipの有効性とNote／MIDIイベントの発音・切断境界を扱う。正式規格・SDKともリリース準備は未完了。

## 2026-11-27 — M1の有限Visit内TickとProduction再生前提の合成

- 固定5.4.0の継承Take/Comp §9.1とProduction再入場 §24.1–3を参照した。
- 両SDKでVisit相対Tickを元ソースTickへ写し、選択Compの一Tick分の位相とその時点のProduction状態を同じ照会にまとめた。管理Regionの保存時ミュートだけを読み取り時に上書きし、普通Regionのオートメーションと保存データを維持する。
- D6-111、API、開発者マニュアルと例を更新した。ビルド、型検査、テスト、例の実行、音声処理、公開は未実施。
- 次回は有限VisitのScore由来Trackの入力条件をProduction Regionとは独立して追跡する。正式規格・SDKともリリース準備は未完了。

## 2026-11-27 — M1のSolo／SoloSafeソース選択

- 固定5.4.0統合マニュアルの継承Production §22.1–3を参照し、旧portable選択候補としての位置づけを6.0草案に記録した。
- 両SDKで指定Tickの出力・有効センドからsolo busへの到達を求め、track／audioTrackのsoloとsoloSafeを反映する。選択後のmaster経路候補とキー信号候補を報告し、実信号や可聴出力は判定しない。
- D6-111、API、開発者マニュアル、確認例を更新。ビルド、型検査、テスト、例の実行、音声処理、公開は未実施。
- 次回は有限Visitの選択・ソース位相と指定TickのProduction状態をひとつの有界照会で組み合わせる。正式規格・SDKともリリース準備は未完了。

## 2026-11-27 — M1の指定Tickの出力・センド・サイドチェーン

- 固定5.4.0統合マニュアルの継承Productionのmute・Sidechain・Automation規則と§22.3の候補記述を参照した。
- 両SDKの指定Tick報告に出力／センド／サイドチェーンの局所条件を追加。センドenabled、mute、followMute、装置enabledを照合し、音声出力経路のmaster到達を調べる。条件次第でキーが利用可能でも通常出力経路に加えない。
- D6-111、API、開発者マニュアルと例を更新。ビルド、型検査、テスト、確認例・音声処理の実行、公開は未実施。
- 次回はSolo/SoloSafeのソース選択と、側鎖およびホスト信号の可用性との差を扱う。正式規格とSDKのリリース準備は未完了。

## 2026-11-27 — M1の指定ソースTick再生前提

- 固定5.4.0の継承Productionオートメーション・Take/Comp保存時選択とdocs/PORTABLE_DSP.md §2の有効／バイパス規則を参照した。
- 両SDKに単一ソースTickの保存選択・Region／チャンネルミュート・装置制御の読み取り専用合成を追加した。普通Regionのミュート解除と、動的に有効になった装置の直接素材前提を検査する。チャンネルミュートは素材の要否から独立して報告する。
- D6-111、API、マニュアルと確認例を更新。依存導入、ビルド、型検査、テスト、音声処理、公開は未実施。
- 次回はセンド有効値とサイドチェーンのfollowMuteを含む実効ルーティングの条件を追跡する。正式規格・SDKのリリース準備は未完了。

## 2026-11-27 — M1のソースTick Productionオートメーション

- 固定5.4.0統合マニュアルの継承Productionオートメーションと§24.3、Take/Comp管理Region規則、Production 0.7.0のautomation・automationTargetを参照。
- 両SDKでソースTickから点・保持・線形補間・静的値を返す。最初の点より前のopaque device値やRegion区間外を明示し、対象の曖昧さ、重複レーン・点、型・値域の不一致を拒否する。
- D6-111、API、マニュアルと使用例を更新。ビルド、型検査、テスト、例の実行、音声処理、外部公開は未実施。
- 次回は評価済み値をチャンネル／Regionミュートや装置選択と合わせ、指定時点の再生前提を照合する。正式規格・SDKともリリース準備は未完了。

## 2026-11-27 — M1のnative位相とフレーム窓枯渇

- 固定5.4.0のTake/Comp §9.1、統合マニュアルの旧Production §24.2、Core 5.4.0 tempo、Production 0.7.0 audioSourceを参照した。旧候補の状態をD6-111に記録した。
- 両SDKでRegionの元の開始から原テンポを積分し、nativeモードの理想フレーム位置と宣言窓の枯渇を報告する。解析済みbinary64 BPMの有理数演算とし、テンポ不明・メタデータ不足・精度上限を明示する。
- D6-111、API、開発者マニュアルと期待値を更新した。SDKビルド、型検査、テスト、確認例・音声処理、公開は未実施。
- 次回はProductionオートメーションのソースTick評価と、最初の点より前の未解決デバイス値を扱う。正式規格とSDKのリリース準備は未完了。

## 2026-11-27 — M1のVisit境界とfitモードの理想フレーム位相

- 固定5.4.0のdocs/COMPLETE_MANUAL.mdでTake/Comp §9.1と継承Production「Performance Plan re-entry」§24.1–2、Production 0.7.0のaudioRegionを参照した。
- 両SDKで元のソース区間、Visit内相対Tick、連続・切断・Visit開始を報告する。Regionの元の位置を使ってフェード評価用Tickオフセットとfitモードの理想フレーム位置の正確な分数を計算する。nativeモードは元のフレーム窓を返す。
- D6-111、API、開発者マニュアルと期待値を更新。SDKビルド、型検査、テスト、例の実行、音声処理、外部公開は未実施。
- 次回はnativeモードのため原ソーステンポを積分し、フレーム窓枯渇を判定する。続けてソースTickのProductionオートメーションを扱う。正式規格・SDKともリリース準備は未完了。

## 2026-11-27 — M1の自由ライブComp選択

- 固定5.4.0のdocs/COMPLETE_MANUAL.mdの継承Take/Comp §9.2と、Production 0.7.0のtakeLiveSelection51・takeLiveCandidate51を参照した。
- 両SDKにfixed・manual・cycle・random・weightedの選択を追加。候補ID、重み、ホスト入力を検査する。必要な起動番号・抽選値がない場合や指定Compが見つからない場合は、理由を付けて保存時選択を返す。起動、保存フラグ更新、有限Visitの変更は行わない。
- D6-111、API、開発者マニュアルとコード例を更新。SDKビルド、型検査、テスト、例の実行、音声処理、外部公開は未実施。
- 次回は有限Visitの結合・切断境界とソース時刻・位相の扱いを進め、再生処理の前提を明示する。正式規格・SDKともリリース準備は未完了。

## 2026-11-27 — M1の有限Visitと音声Compのソース区間

- 固定5.4.0のdocs/COMPLETE_MANUAL.md内の継承Take/Comp §9.1–2、Core 5.4.0のperformanceVisit・performancePlan、Production 0.7.0のtakeVisitSelection51とaudioTakeGroup51を参照した。
- 両SDKに有限Plan／Visitを指定するAPIを追加した。明示上書きと保存選択・無音を区別し、通常Regionと選択Compの実体化出力を非連続のソース区間に投影する。交差判定数に上限を設け、保存時データは変更しない。
- D6-111、API、開発者マニュアルを更新した。SDKビルド、型検査、テスト、確認例の実行、音声処理、外部公開は未実施。
- 次回は自由ライブ選択のポリシーを検査し、Visit境界でのソース状態・位相・オートメーションを扱う。正式規格・SDKともリリース準備は未完了。

## 2026-11-27 — M1のネイティブ装置状態と保持レンダー

- 固定5.4.0の docs/PORTABLE_DSP.md §2・§13、docs/COMPLETE_MANUAL.md の継承装置状態規則、Production 0.7.0のstateAssetIdとPortable DSP 1.0.0のRenderAlternativeを参照した。
- 両SDKで装置状態のpluginState用途と束縛、保存時native選択への必要性を報告する。保持レンダーはProductionピン、装置・グラフ・素材・Region・ソースチャンネルおよびTick範囲を照合し、保存時のRegion選択を併記する。
- D6-111、API・使用例・マニュアルを更新。ビルド、型検査、テスト、使用例の実行、音声処理、公開は未実施。
- 次回は有限Visitの選択上書きとライブ選択の規則を扱う。実際の再生、代替レンダーの配置・元信号抑止の完全検査、正式規格とSDKのリリースは未完了。

## 2026-11-27 — M1の保存時Audio Region選択と素材前提

- 固定5.4.0の docs/COMPLETE_MANUAL.md 内の継承Take/Comp「Materialized output, saved flags and atomicity」§6、Production 0.7.0のaudioRegion・audioTakeGroup51・audioComp51を参照した。
- 両SDKの保存時再生前提に、普通の非ミュートRegionと選択Compの実体化出力の直接素材検査を追加した。候補・非選択Comp出力・ミュート済みの普通Regionを区別し、参照切れや保存フラグの矛盾を報告する。選択中DSPは既存デバイス別結果を併用する。
- D6-111、API、マニュアル、例を更新。ビルド、型検査、テスト、例の実行、音声処理、GitHubへの公開は未実施。
- 次回はネイティブレンダーの装置状態と代替レンダーの来歴を照合し、その後Visit／ライブ選択と時間条件を扱う。正式規格とSDKのリリース準備は未完了。

## 2026-11-27 — M1のProduction宣言ルーティング

- 固定5.4.0の docs/COMPLETE_MANUAL.md の継承Production出力・センド・サイドチェーン規則と、schema/ostf-production-session-0.7.schema.json のchannel・send・SidechainConnectionを参照した。
- 両SDKで出力、センド、サイドチェーンを結んだ宣言グラフを報告する。参照切れと装置所有・対象種別の不一致を記録し、無効な設定の辺も含めた5.4の宣言循環を検査する。実行時のルーティングは評価しない。
- D6-111、APIリファレンス、開発者マニュアルと使用例を更新した。ビルド、型検査、テスト、使用例の実行、公開は未実施。
- 次回は選択されたレンダー方式と実際のAudio Regionを手がかりに再生前提を特定し、保持されるだけの代替素材と区別する。正式規格とSDKのリリース準備は未完了。

## 2026-11-27 — M1のProductionスロットと必須サイドチェーン

- 固定5.4.0の docs/PORTABLE_DSP.md §2–3、docs/COMPLETE_MANUAL.md 内の継承Production装置・サイドチェーン規則、Production 0.7.0の channel／SidechainConnection を参照した。
- 両SDKでdeviceIdsを使いportableデバイスのスロットを特定し、effect／utilityのグラフ幅を照合する。targetPortIdの正確な対応、音声源、幅、重複・無効設定を検査し、有効な接続を欠く必須ポートを報告する。
- D6-111、API、開発者マニュアルに追記した。SDKビルド、型検査、テスト、例の実行、音声処理、公開は未実施。
- 次回はProductionの出力ルート、センドとサイドチェーンの依存を統合して循環と選択時の再生要件を確認する。正式規格とSDKのリリース準備は未完了。

## 2026-11-27 — M1のDSP型付き接続と瞬時循環

- 固定5.4.0の docs/PORTABLE_DSP.md §3–4と schema/ostf-portable-dsp-1.0.schema.json のChannels・InputPort・Connection・ノード定義を参照した。
- 両SDKで選択グラフの信号型・幅、端点と名前付きポート、必須入力、本出力の接続を検査する。正のフレーム遅延に入る辺を瞬時依存から除き、全ノードについて循環を検出する。出力祖先には元の配線を用いる。
- D6-111とAPI・マニュアルに期待値を追加した。ソース作成・参照のみでビルド、型検査、テスト、例の実行、音声処理、外部公開は未実施。
- 次回はProductionのチャンネルと選択デバイスのスロット幅を結び、サイドチェーンのポートID・幅と必須入力を検査する。正式規格・SDKともリリース準備は未完了。

## 2026-11-27 — M1のPortable DSPデバイス選択と出力依存

- 固定5.4.0の docs/PORTABLE_DSP.md §2–4・§11.2、Production 0.7.0デバイスとPortable DSP 1.0.0接続・サンプルプレーヤーの定義を参照した。
- 両SDKに静的なportable選択とグラフID・役割・Productionピンの照合、接続端点とグラフ出力の検査、出力祖先の一覧を追加した。5.4の全ノード評価に従い、選択グラフの素材参照は出力祖先で削らない。有効バイパス中も維持する。サンプルプレーヤーの宣言ループ区間も検査する。
- D6-111、API、マニュアル、使用例を更新した。ソース確認のみ。ビルド、型検査、テスト、例の実行、音声デコード、外部公開は未実施。
- 次回は端点の信号型・幅、必須ポートと遅延を除いた瞬時因果順を検査する。その後Productionチャンネルとサイドチェーンに範囲を広げる。正式規格・SDKともリリース準備は未完了。

## 2026-11-27 — M1のDSP素材メタデータとグラフ範囲

- 固定5.4.0の docs/PORTABLE_DSP.md §9.3・§11.2、Portable DSP 1.0.0のKernel・SamplePlayerNode・Graph定義、Production 0.7.0のaudioSource定義を参照した。
- 両SDKで外部FIR係数の宣言バイト長、サンプルプレーヤーと音声IRのレート・チャンネル・ソースフレーム区間を検査し、束縛状態とは独立の結果として報告する。直接素材参照にはDSPグラフIDを付け、使用例にグラフID一覧を追加した。
- D6-111とAPI・開発者マニュアルを更新。ソース確認のみで、依存インストール、SDKビルド、型検査、テスト、例の実行、音声デコード、公開は未実施。
- 次回はProductionデバイスのレンダー選択とグラフ内配線をたどり、操作ごとの素材閉包を調べる。サンプルプレーヤーのループ区間も検査対象に加える。正式規格とSDKのリリース準備は未完了。

## 2026-11-27 — M1のExpression・Portable DSP素材参照

- 固定5.4.0の docs/MUSICAL_EXPRESSION.md、docs/PORTABLE_DSP.md、docs/PACKAGE_AND_MIGRATION.md §3–5、および各1.0.0スキーマの語彙・校正・証拠・FIR・サンプルプレーヤー・代替音声を参照した。
- 両SDKのOSTFP検査結果に、参照元JSON Pointer、対象文書、素材種別・ID、束縛状態を追加した。未宣言・種別不一致・未束縛・Productionなし・Productionピンなしを区別する。明示ピンと実体の矛盾は従来どおり拒否する。
- D6-111に参照箇所の検査と操作別依存閉包の区別を記録。使用例で参照結果を表示し、固定DSP例を使う期待値を追記した。ビルド・型検査・テスト・例の実行・公開は未実施。
- 次回は係数長とProductionのサンプルメタデータを参照箇所と照合し、選択中のグラフや処理に必要な素材に範囲を絞る。正式規格・SDKともリリース準備は継続中。

## 2026-11-27 — M1の素材台帳とReproducibility依存関係

- 固定5.4.0の docs/PACKAGE_AND_MIGRATION.md §3–5、docs/REPRODUCIBILITY.md のリソース・処理依存規則、継承パッケージの素材束縛規則、Core・Production・Generation・Expression・DSP・Reproducibilityの固定スキーマを参照した。
- 両SDKで、Manifestに束縛がない場合も文書ごとのID重複、ロケータ、種別・用途、必須バイトメタデータを検査する。未束縛の宣言を返す。Reproducibilityのリソース依存は同じ台帳内の存在・重複・循環を検査する。
- D6-111に用途別依存閉包の考え方とProduction renderedAudio／Manifest用途の写像課題を記録。未束縛のCore素材を持つ確認例を追加した。ビルド、型検査、テスト、例の実行、公開は未実施。
- 次回はExpressionとPortable DSPで実際に参照される素材を追跡し、操作に必要な依存を特定する。全依存閉包、正式規格・SDKのリリース準備は継続中。

## 2026-11-27 — M1のUnicode ZIPパス比較

- 固定5.4.0の継承マニュアル「OSTF Project Package 1.1」§2、Manifest 1.4.0の #/$defs/path、Unicode 15.0.0 CaseFoldingとUAX #15を参照した。
- 両SDKにbit 11付きUTF-8名、割当済みUnicode 15.0.0スカラー値とNFCの検査、固定ケースフォールドによる名前衝突と祖先ファイルの検査を追加。中央とローカルの名前は生バイトで、Manifestは完全一致で照合する。
- バンドルのCPythonでUnicodeデータ版を確認し、tools/build_unicode_paths.pyで両言語の比較用データを生成した。Unicodeライセンスを各SDKに収録した。SDKのビルド、型検査、ユニットテスト、使用例・適合検査の実行、公開は未実施。
- 次回はコンパニオンのリソース宣言と未解決依存を扱い、素材の依存閉包を明示する。ZIPの他の文字コード・追加フィールド・可変長ZIP64、コンパニオン完全検査、正式規格とSDKのリリース準備は継続中。

## 2026-11-27 — M1のManifest構造と補助文書の照合

- 固定5.4.0の schema/ostf-package-manifest-1.4.schema.json のルート・各記述子・allOf、docs/PACKAGE_AND_MIGRATION.md §1–2、継承マニュアルの補助文書の位置づけ、各補助形式のルート識別子を参照。
- 両SDKにManifest 1.4.0の閉じたルート・記述子、必須キー、任意型と外部素材の任意SHA-256検査を追加。Generation Exchange 1.0/1.1、Efficient Exchange 1.0、Implementation Profile 1.0、Lite 1.0の補助文書は、役割・宣言版と実体の識別子を照合したうえで不透明に保持する。
- D6-111とSDK文書を更新し、ハッシュが一致しても形式識別子が不一致になる例を著者作成の確認ケースとして追加した。依存導入、ビルド、型検査、テスト、例の実行、外部公開は未実施。6.0形式とSDKはリリース準備未完了。
- 次はUnicodeのZIPパス比較に用いるケースフォールドの定義とデータ版を選定し、両SDKで揃える。追加フィールドとコンパニオンの意味検査、素材の依存閉包は後続。

## 2026-11-27 — M1のデータディスクリプタとZIP64

- 固定5.4.0の `docs/PACKAGE_AND_MIGRATION.md` §1および `docs/COMPLETE_MANUAL.md` の継承「OSTF Project Package 1.1」§2、PKWARE APPNOTE §4.3.9・§4.3.14–16・§4.5.3に基づき、両SDKで署名の有無を問わずデータディスクリプタを照合する処理を実装した。中央ディレクトリ、CRC、格納長、展開長が一致する場合のみ進む。
- 単一ディスクで固定長のZIP64終端レコード、ロケーター、メンバーの0x0001追加フィールド、64ビットディスクリプタを追加。数値上限と展開前の範囲検査を維持する。Unicodeパス、他の追加フィールド、可変長ZIP64終端、複数ディスクは対象外。D6-111を更新した。
- `examples/sdk/author_ostfp_descriptor.py` に小さいZIP32およびメンバー単位ZIP64の入力生成例を追加した。コード・仕様・文書の作成とソース確認のみ。SDKと生成例の実行、ビルド、型検査、テスト、適合検証、公開は未実施。
- 次回はManifest 1.4.0の閉じたオブジェクト・フィールド型・既知の補助文書を両言語で確認する。次にUnicodeのパス比較と素材・コンパニオンの依存閉包を扱う。正式規格・SDKともリリース準備は未完了。

## 2026-11-27 — M1のOSTFP読込、M2の参照検査、Score投影

- 根拠は固定5.4.0の `docs/PACKAGE_AND_MIGRATION.md` §1–3、`docs/COMPLETE_MANUAL.md` 内の継承「OSTF Project Package 1.1」§2–6とCoreの曲参照規則、`docs/SDK_CONTRACT.md` §2–4・§6・§8、`schema/ostf-package-manifest-1.4.schema.json`、`schema/ostf-5.4.0.schema.json`、`schema/ostf-production-session-0.7.schema.json` と各現行コンパニオンスキーマ。
- 両SDKにZIP32の中央ディレクトリ・ローカルヘッダー・メンバー範囲の照合、Stored／Deflate、CRC-32、明示したアーカイブ・メンバー数・展開量上限、Manifest 1.4.0とCore 5.4.0の照合を追加。SHA-256と素材長を確認し、明示束縛を文書パス・種別・IDで解決する。元ZIPおよび各メンバーの完全バイト列を保持し、不透明な文書と未解決の外部素材を明示する。
- M2に着手し、曲メタデータからメロディトラック・歌詞文書への参照を検査。Converterの初回経路として、元OSTFPと省略メンバー一覧を残すCore 5.4.0へのScore投影を追加した。編集、Lite変換、旧版移行は未実装。
- D6-111にUnicodeパスの比較規則とZIP機能の対応範囲を記録。現実装はASCIIパス、追加フィールドとデータディスクリプタのない単一ディスクZIP32に限定する。SDKの版とネイティブ文書の形式識別子は維持した。
- 作業は固定資料・スキーマとローカルソースの読み取り、コード・文書・使用例の作成のみ。SDKインストール、ビルド、型検査、テスト、例の実行、スキーマ検証、相互運用、DSP・AI実行は未実施。GitHubとパッケージ公開も未実施。
- 次回は署名あり／なしのデータディスクリプタとZIP64の小さな固定例を仕様に照合し、両SDKのトポロジー検査を拡張する。続いて完全なManifest構造、Unicodeパス、コンパニオンの意味と必須処理要件、リソース閉包を扱う。M2はCore上の参照・時間の検査を増やしてから、古いハッシュを引き継がない限定編集を実装する。C++／RustはStudioの実コードとホスト境界の確認が先行する。正式6.0・SDKのリリース準備は未完了。

## 2026-11-26 — M0完了・M1の入力検査と原本保存

- `python` と `py` が利用できなかったため、PowerShell の `Get-FileHash` と `Expand-Archive` を使用した。固定ZIPのSHA-256・長さと、展開した89ファイルすべてのSHA-256・長さ・総ファイル数が `baseline.lock.json` と一致した。元ZIPは変更していない。
- 5.4.0の根拠は `reference/ostf-5.4.0/` の `docs/SPECIFICATION.md` §1–3、`docs/SDK_CONTRACT.md` §2–4・§8–9、`docs/IMPLEMENTATION_PROFILES.md` §3・§6–9、`docs/PACKAGE_AND_MIGRATION.md` §1–3、`docs/COMPLETE_MANUAL.md` の継承元OSTFP §1–2、`schema/ostf-5.4.0.schema.json` のルートと `song/timeline/harmony/lyrics` 定義。Manifestの次工程には `schema/ostf-package-manifest-1.4.schema.json` を参照する。
- TypeScriptとPythonに、Core 5.4.0の曲名・PPQの取得、入力上限、重複キー・数値・必須コレクションの検査、原本の保存例と、OSTFP先頭ヘッダーの検査を追加した。Validator用の入力検査とConverterでも使うバイト保持の共通基盤であり、形式間変換は未実装。
- D6-110で検査・適合判定・原本保存・変換の結果の意味を草案化した。SDK API、開発者マニュアル、5.4の全リファレンス・マニュアル・サンプルの参照経路を整備した。6.0のネイティブ形式およびスキーマ識別子は未確定。
- 開始指示に従い、SDKインストール・ビルド・型検査・テスト・サンプル実行・スキーマ検証・DSP・AI実行は未実施。Gitコマンドは利用できず、このフォルダー直下に `.git` は確認できなかった。外部公開は未実施。
- 次はZIP中央ディレクトリとローカルヘッダーを照合し、展開前にメンバー数・パス・圧縮方式・サイズを制限する。Manifest 1.4.0を読み、宣言と実データの一致を確認してからScoreと素材を公開する。続けてCoreの完全な構造・参照検査、Liteの明示変換を進める。C++/RustはStudioの実コードと接続条件の確認後に着手する。

## 2026-11-26 — Starter 0.1.0の作成

### 実際に作成したもの

- 元の5.4.0 ZIPと、ZIP・89収録ファイルのバイト識別情報。
- 6.0の開発ドラフト、19スキーマの継承・判断計画。
- TypeScript / Pythonの小さなSDK雛形と将来実行する使用例・テスト。
- Codexの開発ルール、初回・再開プロンプト、段階的な開発計画。
- 基準資料を展開する補助ツール、ソース配布用ZIPの梱包ツール。

### 実行の記録

資料の読み取り、文書・ソースの作成、基準資料のバイト識別情報の計算、配布用のファイル一覧とZIP作成を行いました。基準ZIPの同一性は保持済みのバイト識別情報に基づきます。

SDKのインストール・ビルド・テスト・型検査・スキーマ検証・DSPレンダリング・AI生成・交換サービスの実行は行っていません。基準資料の展開ツールをユーザーのCodex環境で実行した結果もまだありません。

### 現在の未完了範囲

ネイティブ6.0形式の確定、17種類の音楽SDK契約API、5.4 Core/OSTFPのSDK読み込み・保存、相互変換、音楽意味検証、DSP・生成の実処理、Studioへの組み込み、リモート公開は未完了です。SDKの雛形に含まれるバイト列処理は、それらの機能が完成したことを意味しません。

### 次に行う具体的な作業

`prompts/START_CODEX.ja.txt` を起点にM0の準備を行い、M1の5.4読み込み・保持・書き出しを実装してください。形式の一括改名や全言語への同時展開から始めないでください。

## 次の作業記録の書式

各作業で次を追記し、`STATUS.json` とAPI対応表を併せて更新します。

- 作業日と対象のマイルストーン
- 参照した規格の正確な版・ファイル・節
- 変更したファイルと実装した範囲
- 実際に実行したコマンドと結果（実行していなければ未実施）
- 未実装・未検証・対応外・環境依存の範囲
- 仕様上の判断と、必要であれば最小の具体例
- 次に実装する最小のまとまり

自動で日付や成功結果だけを追記する仕組みにせず、実際の作業内容を記録してください。
