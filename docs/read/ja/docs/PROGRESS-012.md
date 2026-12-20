<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-012.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-012.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-012.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-012.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)


[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[記録一覧](PROGRESS.md) · 1101–1200

## MIDIテイクの参照切れを移行前に報告

無音Compの選択を保つ候補Scoreで、存在しないCompを指定してもConverterが移行を許していた。固定Core 5.4.0とOSTFP 1.4.0の移行前に、両SDKが継承したTake GroupとClip Choiceを検査するよう修正した。単体では `/takeGroups/0/activeCompId`、パッケージではその位置とManifestのScoreパスを返す。正常な候補Scoreは固定版と草案を経由してバイト一致で復元できた。WindowsでTypeScript 5.9.3のビルド、`bytes.test.mjs` 38件、Pythonの `test_bytes.py` 34件が通過した。次は両配布CLIの移行結果と既存出力の保持を照合する。

同じ固定版ZIPを使い、ビルド済みのTypeScriptとソースのPythonから両CLIを実行した。正常な選択は移行後のScoreから読み戻せた。参照切れは計画・実行とも終了コード1となり、入力はバイト一致、新規出力なし、既存出力もバイト一致だった。次の工程はこの修正を含むクリーンな配布物での確認と、正式版に向けた継承系列の対応表の照合。

## 候補Validatorの隔離配布を3環境で確認

クリーンな `4a9790f` からWindowsでnpmとwheelを再構築・隔離導入した。単体ScoreとOSTFPの正常例・参照切れの検査が通り、独立した検証スクリプトで配布物のハッシュと開始・終了時のコミットを照合した。ローカルの記録は `artifacts/sdk-distribution-JkOM1e/verification.json`。Ubuntu 24.04とmacOS 15でも隔離配布・ネイティブ候補の4ジョブが成功した。[CI実行記録](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46276850873)

## 候補ScoreのMIDI Take Group検査を両SDK・Validatorに接続

固定5.4.0の `midiTakeGroup51` から継承した選択・参照・Clip Choiceの検査を、候補版の公開APIに接続した。単体とOSTFP内のScoreに同じ診断コードとJSON Pointerを返す。資料とサンプルは `examples/sdk/midi-take-selection.candidate.ostf` を共用する。WindowsでTypeScriptビルド、`bytes.test.mjs` 37件、Pythonの `test_bytes.py` 33件が通過した。選択した無音Comp、参照切れ、原本保持、検査量の上限、入力版の拒否を確認した。次はクリーンなコミットからnpmとwheelを再構築し、単体とパッケージのCLIを検証する。

## 固定版と候補版の配布CLIで分数フレームの診断を照合

継承Take／Comp §8の `fit` の式を使い、100フレームを3 Tickに割り当てた入力を追加した。中央1 Tickを整数区間 [33, 67) で保存すると、両CLIとも元の理想区間を [100/3, 200/3) と報告し、出力Regionを指した。ゲイン・フェードは一致、終了コードは1、検査後のZIPはバイト一致。Windowsで19bf89bから隔離導入したnpmとwheelを使い、`tools/check_installed_sdk_clis.mjs` が完走した。検証対象は固定OSTFP 1.4.0と候補2.0.0。次は候補CoreのMIDI Take Group診断を単体Scoreとパッケージで揃える。

## Audio Take Group CLIを隔離配布で検証

Windowsで19bf89bからnpmとwheelをオフラインで構築して隔離導入した。固定・候補の診断と候補の成功、終了コード、入力保持を含むTypeScript 14試験とPython 12試験が通過した。ローカル成果物は artifacts/audio-take-cli-ad89dd05 にある。SDK対応範囲に検証済みの版と診断を追記した。次はValidatorのJSON出力で分数フレームを含むクロップ診断の両言語一致を確認する。

## 候補OSTFPのAudio Take Group CLI自動判別を検証

固定版・候補版の両CLIで管理対象Regionの自動化を検出し、診断をSDKと照合した。正常な候補は終了コード0、不整合がある候補は1となり、入力ZIPも保持された。WindowsでTypeScript 14試験、Python 12試験が通過した。次はこのケースを含む隔離配布監査。

## Audio Take Group診断をValidator CLIから取得

両言語のCLIに --audio-take-groups --auto を追加した。固定5.4試験入力で、保存選択の診断と対象位置がSDK出力と一致し、終了コード1になった。WindowsでTypeScript 14試験とPython 12試験に成功した。次は候補OSTFPでの自動判定と新CLIの隔離配布を検証する。

## Comp選択・Render退役を隔離配布で検証

クリーンな ed3e261 で、オフラインnpmパッケージとwheelを再構築・導入し、Comp選択の事前検査、保存、Render退役を含むTypeScript 14試験とPython 12試験を実行した。配布CLI、Audio Model、移行、セッションの既存監査も成功した。記録はローカルの artifacts/sdk-distribution-ByLh8l/verification.json にある。通常実行では既存setuptoolsのメタデータを取得できず、承認済みの実行で再試行した。

## 固定5.4向けのComp選択事前検査

両SDKの公開APIから、固定版を書き込む前に影響する保存Renderと入力ZIP識別子を取得できるようにした。書込時の参照位置と事前検査結果が一致し、別ZIPに識別子を転用すると拒否された。WindowsでTypeScriptビルドと14試験、Python 12試験が通過した。次は配布パッケージを隔離環境に導入し、新APIの導線を検証する。

## 固定5.4の保存Render付きComp選択を検証

固定OSTFPで、選択解除により保存Renderの出力が変わる場合は該当参照を指して拒否した。同じRenderが独立したミュート済み出力を参照する対照では、選択を解除し、再読込後のAudio ModelとRender音声の元バイトを確認した。WindowsでTypeScript 14試験、Python 12試験が通過した。次は固定版の保存前検査を公開し、書込診断と揃える。

## 固定5.4のAudio Modelを検証してComp選択を保存

固定版Validatorを保存前と再読込後に実行する。両SDKで素材のみのAudio Modelを保持した選択解除と、不一致の素材SHA-256を正確なJSON Pointer付きで拒否することを確認した。WindowsでTypeScriptのビルドと14試験、Python 12試験が通過した。次は固定版の保存Renderを含む対照入力を用意する。

## 固定5.4のComp選択を同じ版で保存

TypeScriptとPythonの公開APIからOSTFP 1.4.0／Core 5.4.0の既存Comp選択を保存できるようにした。候補版の書込と事前検査を共用する。選択解除後もScore・音声素材・Visit指定が保持され、元のCompを再選択すると試験用ZIPが完全一致した。WindowsでTypeScriptビルドと14試験、Python 12試験が通過した。次は固定版Audio Model付きの保存条件を検討する。

## 固定5.4の管理対象Region診断を検証

OSTFP 1.4.0／Core 5.4.0の試験入力でTake候補とComp出力に別々の自動化レーンを設定し、両方の位置を報告することを確認した。元のZIPとProductionのバイトは保持され、レーンを持たない対照に診断はなかった。WindowsでTypeScript 14試験、Python 12試験が通過した。次は固定5.4の既存Comp選択を保存できるよう、候補と共用する範囲を確認する。

## 管理対象Regionの自動化を保存前に検出

Audio Take GroupのValidatorに管理対象Regionの自動化診断を追加し、Comp保存の事前検査でも対象レーンのJSON Pointerを返すようにした。入力は読取・保持できる。WindowsでTypeScriptのビルドとバイト・ツール50試験、Pythonのツール12試験が通過した。次は同じ診断を固定5.4の適合例でも確認する。

## 複数Render退役後のVisitと素材束縛を検証

二つのRenderが一つのCompの全出力を覆う場合、両方を明示して同時に退役し、別Compを明示選択するVisit、元素材・Render素材の完全バイト、元ZIP履歴を確認した。片方のIDを欠く要求は拒否した。既存試験で使った管理対象Regionの自動化はVisit再生検査に拒否されたため、有効なチャンネル自動化に修正した。WindowsでTypeScript 14試験、Python 12試験が通過した。次は書込前検査でも管理対象Regionの自動化不整合を診断する。

## 複数出力の退役条件と自動化の保持を検証

一部だけを退役対象にした複数出力Compは、対象ZIPが妥当でも保存を拒否することを両SDKで確認した。退役成功時は独立したチャンネルのミュート自動化が再読込後も一致した。WindowsでTypeScript 14試験、Python 12試験が通過し、適合台帳の19分類と固定資料89件の参照も照合した。次は複数出力すべてを退役した場合の独立Visitと素材束縛の確認。

## Comp管理下の保存Renderを退役

切替後に選択経路がなく、同じCompの全出力を対象にできる場合は、該当Compと出力Regionを現行文書から外す。両SDKで退役後の再選択拒否と元ZIPの完全保持を確認した。WindowsでTypeScriptビルドと14試験、Python 12試験が通過した。次は複数出力の一部だけが退役対象になる場合と、独立する自動化の保持を検証する。

## 保存Renderを素材と元ZIPを保持して退役

Comp切替時に明示したRenderだけを現行集合から外し、元の候補ZIPを既存の履歴形式で保存する。すでにミュート済みでComp管理外の出力だけを対象とする。両SDKで元ZIPと音声素材の完全バイトおよび管理対象出力の拒否を照合した。WindowsのTypeScriptビルドと14試験、Python 12試験が通過した。次は現行のCompが出力を参照する場合の代替出力または選択解除を設計する。

## Comp選択の影響を保存前に取得

両SDKに読み取り専用の検査APIを追加した。対象のZIP識別子と、変更に関係するRender・Region・参照位置を返す。保存処理は同じ判定を使う。WindowsでTypeScriptビルドと14試験、Python 12試験が通過した。次は影響を受けたRenderを明示的に失効させ、素材を保持する編集契約を策定する。

## Comp選択の変更が影響するRender参照を特定

保存Renderの出力を固定したまま入力Regionのミュートだけが変わる対照を追加した。TypeScript・Pythonともに保存を拒否し、対象のcoveredAudioRegionIdsの要素をJSON Pointerで返す。出力だけが変わる対照ではoutputAudioRegionIdsを示す。WindowsでTypeScriptビルドと14試験、Python 12試験が通過した。次は保存済みRenderの失効と素材を保持した編集の契約を検討する。

## PythonでComp選択と保存Renderの依存を検証

既存Compを有効化する変更で、保存Renderの出力Regionのミュートが変わる場合に書込を拒否した。独立した出力Regionを指す対照では、再読込後のAudio ModelとRender音声の元バイトを照合した。WindowsでPythonのツール試験12件が通過した。次は保存Renderの入力側だけに変更が及ぶ場合を検証する。

## Audio Comp選択と保存Renderの依存を照合

両SDKで、ミュートを変更するRegionが保存Renderの入力または出力に使われている場合に書込を拒否する。TypeScriptで関連Renderの拒否と独立Renderの保持を確認した。WindowsでTypeScriptビルドと14試験、Python 12試験が通過した。Pythonで非空Renderを使う対照試験と関連Renderの再生成は後続。

## 素材のみを記述するAudio ModelでComp選択を保存

候補OSTFPでAudio Modelの素材宣言を検査・保持し、2つのComp間を切り替えて再読込した。既定を継承するVisitのみが切り替わり、出力ZIPは期待値と完全一致した。WindowsでTypeScriptビルドと14試験、Python 12試験が通過した。Renderを持つAudio Modelの変更は引き続き要レビュー。次は保存Renderの適用範囲と、選択変更による古いRenderの判定を試験する。

## 複数Audio Comp間の切替と有限Visitを検証

同じ候補OSTFPの素材を参照する2つの保存済みComp間で選択を変更した。再読込後、既定を継承するVisitだけが新しい選択に切り替わり、無音指定と元のCompの明示指定は保持された。出力ミュートと再計算したManifestを含む期待ZIPと完全一致した。WindowsでTypeScript 14件、Python 12件が通過した。次はAudio Modelを含むパッケージで保存選択を変更した場合のRender依存と鮮度の扱いを確認する。

## 候補OSTFPの保存済みAudio Comp選択を更新

TypeScriptとPythonに保存済みCompの選択・解除APIを追加した。元ZIPの識別子を検査し、Productionの選択と出力ミュートを同時に更新してManifestのハッシュを再計算する。WindowsのTypeScriptビルドと焦点試験、Pythonのツール試験12件が成功した。次は複数Comp間の切替と独立した有限Visit指定の組合せを検証する。復元用Renderの生成と依存文書の再計算は未実装。

## 製品非依存の公開契約と対応台帳

現行のSDK、仕様、試験、サンプルを検索し、製品専用APIの定義が現行コードにないことを確認した。STATUS.jsonから製品単位の試験記述を外し、SDK対応表とサンプルを操作名へ統一した。過去の進捗、変更履歴、固定5.4資料は履歴として保持する。SDKの実行試験は行わず、JSONの読み込みと差分を確認した。次は候補OSTFPのAudio Comp選択を保存する共通API。

## Audio Compの保存選択とミュートの不一致を特定

Audio Compの選択を解除した候補で、出力Regionのミュートだけが不整合な場合にRegionのmuteを指すようにした。WindowsでTypeScript・Pythonが不整合を検出し、activeCompIdとmuteを同時に整えた対照は受理した。共有テスト内のフレーム境界試験も通過した。音声Comp選択を書き込むSDK APIは後続。

## 候補Audio Comp出力の1フレーム超過を検出

候補のNote分割後、保存済みAudio Compの出力RegionでsourceFrameCountを1だけ増やし、ProductionのManifestハッシュを更新した。Windowsの両SDKがsourceFrameCountを指すregion-frame-window-outside-assetを報告し、元素材とRender素材を完全バイトで取得できた。TypeScript焦点試験とPythonツール試験12件が通過した。音声編集の書込とRenderの再生成は今回の対象外。

## 候補OSTFPのAudio Takes/Comps検査API

固定5.4と同じ選択・クロップ診断を候補Readerでも利用できるようにした。WindowsのTypeScript焦点試験とPythonツール試験12件が成功した。候補でNote分割後もAudio Takes/Comps診断と元素材・保存Renderの完全バイトが維持された。音声Takeの編集とフレーム精度での編集証拠は後続。

## Audio Modelの適合性台帳から配布試験とサンプルを参照

Audio Modelの台帳にソース試験、隔離配布監査、証拠の独立検証、利用例の参照を追加した。Windowsで台帳検査が成功した。CI 46268141732のネイティブジョブは両OSで成功し、配布ジョブは確認時点で実行中。次の音声検証はTakes/Comps編集後のフレーム境界、保存Renderの鮮度、元素材の保持。

## 候補Audio Modelの診断サンプルを追加

CLIとTypeScript・PythonのAPIでProduction文書の診断位置と保留Renderを読む例を追記した。Windowsで両言語の記載コードを正常な候補に対して実行した。欠落したマスク・窓の診断順は既存の異常系試験で確認済み。

## Audio Modelの配布CLI検証を成果物に保存

隔離配布で両CLIのSTFT診断・依存Renderの保留・原本保持を確認したログを、バイト長とSHA-256付きで報告とCI成果物に含める。Windowsのソース試験でログ出力を確認した。独立検証は正しい試験報告を受理し、成功記録の欠落とログ内容の変更を拒否した。新しい隔離配布CIは未確認。

## STFTのマスク・窓素材を独立に診断

表現の構造が有効な場合、診断APIは同じ表現のマスクと窓をそれぞれ検査する。素材バイトが存在し両束縛だけがない候補で、WindowsのTypeScript・Python CLIは2件の診断を順に返し、最初の診断を理由に依存Renderを保留した。終了コード1と入力の完全保持も照合した。

## 不正なSTFT素材IDにも参照位置を付ける

マスクと窓の素材IDを既存の識別子規則で検査し、失敗時は所在を該当フィールドに結び付ける。Windowsで両SDKが不正な窓IDに同じ診断を返した。直前のCLI形式判別と短い窓素材の隔離配布試験はCI 46267371324でUbuntu・macOSとも成功した。

## STFT窓IDの宣言欠落と素材未束縛の診断を区別

windowがassetならwindowAssetId必須、組み込み窓なら省略する既存契約を明記した。Windowsで候補スキーマと両SDKがID欠落を拒否し、SDKはstft/windowAssetIdにSDK.INVALID_MANIFESTを返した。IDがあって素材の束縛がなければSDK.UNRESOLVED_RESOURCEを返す対照も維持した。隔離配布CIは未確認。

## 配布Audio Model Validatorの形式判別を検査

隔離npm・wheelのCLI試験で固定5.4と候補はそれぞれのscopeを返し、草案Manifestはformat-detectionで拒否することを検査する。WindowsのソースCLIで両言語のJSONと終了コードが3ケースとも一致した。隔離配布実行は未確認。

## Validator CLIでAudio Modelの診断と保留Renderを取得

TypeScript・Python CLIに--audio-model --autoを追加した。Windowsで固定5.4と候補の正常例、および窓素材の長さが不正な候補を検査した。異常例では診断・保留Render・終了コード1が一致し、入力ZIPを保持した。隔離配布CIで使われる焦点試験に追加した。

## 候補Audio Modelの診断APIとSTFT素材の位置

TypeScript・Pythonに候補OSTFP用Audio Model検査APIを追加した。STFT素材の長さ・有限性・束縛の失敗を参照フィールドの位置に結び付けた。Windowsで両SDKがマスクのassetIdと窓のstft/windowAssetIdを区別し、欠落・長さ・非有限値の対照でProduction文書内の同じ位置を返した。隔離配布の実行結果は未確認。

## 候補STFTの窓係数とマスク係数の範囲を区別

同梱素材・明示束縛・Render pinを正しく揃えた対照を追加した。WindowsのTypeScriptとPythonは負数・1超の有限窓係数を受理し、NaN・正負の無限大をSDK.INVALID_MANIFESTで拒否した。TypeScriptは窓素材の完全バイトを照合した。候補規格に窓係数の有限性とマスク範囲の違いを明記した。隔離配布CIは未確認。

## Audio Modelの同梱先Production版を生成スキーマで明示

生成済みAudio Modelの説明に残っていたProduction 0.5.0を、台帳の対象版に置き換えた。草案は0.8.0-draft.1、候補は0.8.0。Audio Model自身の1.0.0と構造制約は維持した。説明の差分を継承台帳に記録し、公開予定配置の検査で候補版を照合する。Windowsの草案台帳・TypeScript候補適合試験と15候補スキーマのコンパイルが成功した。

## 候補の共通識別定義をソースと照合

公開予定配置の目録を正しく更新しても、SHA-256の定義を32桁に差し替えたスキーマはチェックアウトとの照合で拒否する。Windowsでこの対照とTypeScriptの候補適合試験を確認した。またCI 46266033302のUbuntu・macOSの隔離配布で、準備済み経路CLIの両SDK分の証拠記録と照合が通過した。

## 候補の識別情報スキーマから草案証拠のルートを除外

候補evidence.schema.jsonは識別子・バイト識別情報の共通定義を保持し、ルートで草案証拠文書を受理しない。根拠は現行の候補参照が断片に限られ、候補の証拠文書はpackage-evidence.schema.jsonに従うため。草案生成・参照先の断片とSDKの文書版は維持する。Windowsで15スキーマの公開予定配置と両SDKの候補試験一式が通過した。旧配布報告も独立検証が通過した。

## 候補の公開スキーマ対応表を配布目録と照合

公開予定の候補スキーマ10件のうち表から漏れていたAudio Model、移行履歴、識別情報の補助定義を記載した。補助定義とManifestの文書役割の違いを明記し、適合性台帳検査で対応表の掲載ファイルが目録と完全一致することを確認する。Windowsで台帳検査と公開予定配置に含まれる15スキーマのコンパイルが成功した。

## 配布報告で準備済み経路CLIの個別証拠を照合

隔離npm・wheelそれぞれのCLI試験に成功マーカーを追加した。報告生成と独立検証の両方で2件を確認する。Windowsで旧報告の再照合と、両方ある試験報告の受理、Python側がない試験報告の拒否を確認した。新規の隔離配布実行はCI待ち。

## 配布Validatorの不正な準備済みセッション拒否を試験

スナップショット内のScore長だけを変更し、Manifestの文書SHA-256を更新した候補を隔離配布CLI試験に追加した。WindowsのソースCLIで同じSDK.STALE_ARTIFACT、終了コード1、入力ZIPの完全保持を確認した。隔離配布の実行結果はCI待ち。

## Validator CLIから準備済み経路を取得

TypeScriptとPythonのValidatorに--prepared-session-route --autoを追加した。Windowsでは正常候補、セッションなし、不正なスナップショットのJSONと終了コードが両CLIで一致した。隔離npm・wheelのCLI試験に受理ケースを追加した。

## 3環境の準備済み経路の配布証拠をSDK対応表へ反映

8981e2cのCI 46264950631でUbuntu・macOS両方の隔離配布とネイティブ候補ジョブが通過した。準備済み経路の一致・固定0.7投影・C++の開始Visitと全経路の出力を含む。両OSの公開証拠成果物のIDは15311483340と15311334403。Windowsの隔離配布報告と両OSのジョブをSCOPE.jsonへ反映した。

## Windowsの隔離npm・wheelで準備済み経路を確認

クリーンな8981e2cからWindowsで作ったnpm・wheelを隔離インストールし、配布監査sdk-distribution-hJZsOwが通過した。準備済み経路の一致、固定0.7投影後の候補経路なし、CLI・候補往復と公開配置の再生成を確認した。独立検証でも現行報告とソースコミット、成果物の識別子が一致した。CI 46264950631のUbuntu・macOSネイティブジョブも通過。

## 準備済み経路APIを配布適合試験に追加

配布監査が使う候補スキーマ検証に、TypeScript・Pythonの準備済み経路の一致と、固定0.7へ明示投影した後には候補経路がないことの検査を追加した。Windowsで両SDKのソースとAjv 8.17.1を用いた候補検証一式が通過し、15スキーマをコンパイルした。隔離npm・wheelでの新規試験はCI待ち。

## TypeScript・Pythonの準備済み経路全体をSDK間で照合

共有候補の開始Visitと添字に加え、全Visit区間とパート設定もJSONで比較し、Windowsで一致を確認した。Pythonの戻り値を呼出し側で編集しても、次の取得結果は元の経路のままだった。OS別CIにも同じ比較を追加した。

## TypeScript・Pythonの準備済み経路API

読込時に検証したスナップショットから計画ID・Visit ID・開始添字を保持し、呼出し時に既存のScore経路を返す。WindowsでTypeScriptをビルドし、両SDKで開始添字1、経路の一致、セッションなしの戻り値を確認した。OS別CIは未確認。

## 分散セッションがない候補でもScore経路を保持

同じScoreを持つセッションなしの候補を共有試験に追加した。WindowsのC++は準備済み経路なしを返し、Score概要はセッションありの場合と完全一致した。TypeScriptとPythonもScoreから得る有限経路の一致を確認した。RustとOS別CIは未確認。

## C++の準備済みセッション経路で全Visit区間とパート設定を照合

CLIの経路出力に有限Performance Planの全区間とパート設定を含めた。Windowsで、無圧縮・Deflate再格納・名簿なしの候補すべてでScore概要と一致し、再格納前後の経路JSONも完全一致した。OS別CIで同じ比較を実行する。

## C++で検証済み分散セッションのVisit経路を取得

候補OSTFPの検証済みセッションから、有限Performance Planと開始Visitの添字を返すAPIを追加した。区間は既存のScore概要と共通。Windowsで名簿の有無によらず、逆順に記載したVisitがordinal順になり開始添字1となることを確認した。OS別CIは準備済み経路のCLIを再格納版でも検査する。

## 準備済みセッションの空の名簿と権限担当者の欠落を拒否

名簿の省略を認め、明示する場合は空でなく権限担当者を含める既存の候補契約を移行草案に記載した。WindowsのTypeScript・Python・C++で両対照の拒否を確認した。RustとOS別CIは未確認。

## 参加者名簿を省略した準備済みセッションも受理

任意のparticipantsだけを除いた候補を共有試験に追加した。WindowsでTypeScript・Python・C++が受理し、Rustでは明示名簿がある候補と同じVisit経路になることをCIで検査する。閉じた形の拒否対照を追加したCI 46263894337はUbuntu・macOSネイティブジョブで成功した。

## Pythonで共有の準備済み分散セッションを検証

Windowsで正常候補の読込と5ケースの拒否を確認した。対象はScore長、Visit、担当Track、スナップショットとScore識別情報への追加フィールド。Ubuntu・macOSの同じ試験をCIに追加した。直前変更のCI 46263894337は確認時点で実行中。

## C++・Rustの準備済みセッション検証を候補スキーマの閉じた形に合わせた

候補のsession-snapshotとScore identityに追加フィールドを許さない検査を加えた。WindowsでC++とTypeScriptが正常候補を受理し、両階層それぞれに未知のフィールドを加えた対照を拒否した。RustとOS別CIは未確認。

## C++で分散セッションの参加者と担当Trackを検査

準備済み候補の参加者ID・種別、権限担当者の所属、担当Trackの存在と重複を検査する。WindowsでC++とTypeScriptは正常候補を受理し、存在しないTrackへの割当を拒否した。RustとOS別CIの追加試験は未確認。イベント再生は今回の対象外。

## C++で準備済みセッションのVisit参照を照合

Score概要の有限Performance Planを使い、セッションが指定したVisitの所属を検査する。Windowsで正常候補を受理し、Score・Manifestの整合を保ったまま不明なVisitに差し替えた候補を拒否した。TypeScriptも同じ候補を拒否した。RustとOS別CIの追加試験は未確認。次は参加者と担当Trackの照合。

## C++で準備済み分散セッションのScore参照を照合

候補Prepared Distributed Session 0.1.0の版・状態・文書と改訂ID・ScoreのSHA-256と長さを照合する。Windowsで正常候補を受理し、Manifestの文書ハッシュを再計算してもScore長が異なる候補を拒否した。TypeScriptも同じ対照を拒否した。RustとOS別CIは未確認。C++のVisit経路・参加者の照合は後続作業。

## SDKの素材解決契約をAPIリファレンスに反映

DSP係数を例に、ZIPのメンバー取得とManifestの3要素による文書参照をAPIリファレンスに追記した。明示束縛なしの共有対照はCI 46263123489のUbuntu・macOSネイティブジョブで通過した。誤束縛のCI 46263297835は確認時点で実行中。

## DSP素材が別素材に誤って束縛された候補を拒否

同じ長さ・メディア型で別のSHA-256を持つ素材を追加し、束縛だけを差し替えた。WindowsのTypeScriptとPythonは候補読込で、C++はScore参照照合を通過した後の素材取得でSDK.INVALID_MANIFESTを返した。RustとOS別CIは未確認。

## 素材の直接取得と文書参照の違いを規格草案に反映

候補移行草案の素材束縛節に、Portable DSPの係数例と、束縛がない場合の参照解決契約を記載した。スキーマやSDK挙動の変更はない。CI 46263010073のUbuntu・macOSネイティブジョブが成功し、Pythonの係数取得・長さ不一致拒否、C++のDeflate版取得を確認した。明示束縛なしのOS別試験はCI 46263123489で確認する。

## ZIP内に存在する素材の暗黙解決を検査

DSP係数の素材・宣言・ハッシュを保持し、Manifestの明示束縛だけを除いた共有対照を追加した。WindowsでTypeScriptとPythonはパッケージを開き素材を直接読めたが、文書参照の解決は拒否した。C++の宣言素材取得はSDK.ASSET_NOT_FOUNDを返した。RustとOS別の追加試験はCI待ち。

## Pythonでも共有候補のDSP素材を照合

WindowsでPython SDKが共有候補の明示束縛から係数全8バイトを取得し、文書側の長さが異なる候補をSDK.INVALID_MANIFESTで拒否した。同じ試験をUbuntu・macOSのCIに追加した。WindowsのC++読込例ではDeflate再格納版でも係数のSHA-256が一致した。

## Portable DSP素材のOS別検証とDeflate版の照合

CI 46262537957でUbuntu・macOSの候補および配布ジョブがすべて成功した。CI 46262741994の両OSのネイティブジョブで、C++の素材ダイジェストとRustの素材完全バイトが一致した。追加で、同じC++試験を既存のDeflate再格納版にも適用した。Deflate版の素材照合の実行結果は未確認。

## DSP素材宣言の長さ不一致を照合

DSP文書内の係数素材の長さだけを変更し、Manifestの文書SHA-256を再計算した。WindowsでTypeScriptの候補Readerは拒否した。C++の文書参照照合は通り、宣言素材の取得時にSDK.INVALID_MANIFESTで拒否した。RustとOS別の実行はCIで確認する。

## 候補Portable DSPの宣言素材をSDK間で照合

共有候補に8バイトの係数素材と明示束縛を追加した。WindowsのTypeScriptで移行前後の素材バイトが一致し、C++の例で文書側の素材宣言と束縛を検証して得たSHA-256が期待値と一致した。Rustの試験には完全バイト照合を追加した。前回のCI 46262537957は確認時点で実行中。DSPグラフの解釈と実行は今回の検証対象外。

## 候補OSTFPのPortable DSP本文版を照合

共有候補にProduction参照を持つPortable DSP文書を追加した。対照では本文の版だけを旧版に戻し、Manifestの文書SHA-256を再計算した。WindowsでTypeScriptとC++が正常候補を受理し、本文版が不一致の候補をSDK.INVALID_MANIFESTで拒否した。RustとOS別CIは未確認。次は候補のDSPグラフや素材を含む読込の対応範囲を確認する。

## 候補OSTFPのProduction依存の対照試験

ExpressionのProduction SHA-256だけを変更し、ManifestのExpressionハッシュを再計算した対照を追加した。負例からPackage Evidence文書を除き、派生するEvidence不一致と切り分けた。WindowsでTypeScript候補ReaderとC++同梱文書照合が、古いScore改訂とProduction依存不一致の両方をSDK.INVALID_MANIFESTで拒否した。RustとOS別の実行はCIで確認する。次はPortable DSP固有の対照を追加する。

## 候補OSTFPのC++同梱文書照合

C++の明示検証APIで、候補OSTFPのProduction Session、Musical Expression、Portable DSPの版とScore参照を照合し、宣言のあるProduction依存も検査する。WindowsでTypeScript生成の正常例を受理し、Manifestのハッシュを更新してもExpressionの参照改訂が古い例を拒否した。Ubuntu・macOSのCIとPortable DSP固有の対照は未確認。次はProduction依存不一致とPortable DSPの対照を共有試験に追加する。

## 製品非依存の方針を開始手順と適合試験に反映

現行SDK・規格・サンプル・CIにStudio固有の公開口や統合経路がないことを確認した。開始手順と開発計画を共通API方針に合わせ、不透明な拡張データの試験名を汎用化した。次は候補OSTFPのC++同梱文書参照検証を進める。

## C++とRustの候補読込の検査境界を明確化

C++の読取実装を確認し、ManifestとScoreメンバーの照合と、Expression自身のScore改訂参照やProduction依存の照合を区別した。Rust READMEに共有ZIPと古い改訂参照の対照を生成・配置する手順を追記した。文書変更のみで、追加の実行試験は行っていない。

## SDK間の候補OSTFP試験に古いExpression改訂参照を追加

TypeScript生成の対照ZIPで、ExpressionのScore改訂参照だけを変更し、Manifestの文書SHA-256を更新した。TypeScriptがSDK.INVALID_MANIFESTで拒否した。Rustでは同じZIPのメンバー照合に通った後、コンパニオン照合APIで拒否する試験を追加した。Windowsの生成・TypeScript実行とRust型検査が成功。Rust実行はCI待ち。

## 別SDK生成の候補にProductionとExpressionの依存を追加

TypeScriptで作る共通候補OSTFPにProductionとExpressionを追加し、Scoreの文書ID・改訂ID、ExpressionのProduction SHA-256を実ファイルに束縛した。Windowsで草案と候補の生成・TypeScript再読込が成功。Rust相互運用試験に両役割と候補pinの検査を追加した。Rust実行はCIで確認する。

## Rust候補ExpressionのScore識別子を対照

ScoreハッシュとProduction依存が一致する候補を使い、明示したdocumentIdとrevisionIdの一致例、それぞれを変更した拒否例を追加した。WindowsのRust 1.85.1でテストの型検査と警告検査が通過した。追加対照の実行はOS別CIで確認する。

## Rust候補Expressionの版照合がUbuntuで通過

CI 46261271965のUbuntuネイティブジョブでRust単体試験とTypeScript生成候補の読込が通過した。候補Expression本文版、Score pinの版、Production依存の完全バイト照合のケースを含む。macOSネイティブジョブは記録時点で待機中。

## Rust候補文書の版とハッシュ検査を台帳に接続

候補Expressionの本文版、Score pin、Production完全バイトの検証をRust READMEに明記し、適合台帳から対象単体試験へ参照を追加した。台帳の19分類・固定89ファイルの検査が通過。c12829bのCI 46261271965は確認時点で待機中。

## Rustの候補Expressionに対するScore版の対照を追加

候補Expression本文の版ずれに加え、Scoreハッシュは正しいがScore pinの版だけが5.4.0の入力を追加した。Windowsでrustc 1.85.1によるテスト全体の型検査と警告検査は成功した。リンクと実行はCIで確認する。

## Rust候補Readerの文書版不一致の対照を追加

候補Expression 1.1.0のManifest宣言に対し、ScoreとProductionのハッシュを保持したまま本文の版だけを1.0.0にした内部検査の回帰ケースを追加した。WindowsのRust単体試験はこのセッションで未実施。Ubuntu・macOSのオフラインCargo試験で確認する。

## C++・Rustの候補読込を現行CI証拠へ更新

Ubuntu・macOSのネイティブCIで、C++17の候補ZIP・SHA-256照合と、Rust 1.85.1の単体試験および別SDK生成の候補読込が実行されたことを確認した。SDK/SCOPE.jsonの両言語の参照を、同じb30cd83とOS別ジョブへ更新した。書込・配布の対応範囲は追加していない。

## SDKの機械可読対応表を新しい隔離配布へ更新

SDK/SCOPE.jsonのWindows配布証拠をクリーンな b30cd83 の報告形式1へ更新した。既存操作に加えSTFT・EditPlan、Render移行保留、DSP補足文書の検証範囲を反映。現行形式必須と--scopeを併用して実配布物、ソース、ランタイム、候補配置を照合した。正式版の対応表明は未実施。

## 現行の配布CIで報告形式版を必須化

現行CIの独立検証に--require-current-reportを追加した。Windowsで形式版1の保存成果物をコミット指定付きで受理し、版フィールドのない旧報告を通常検証では受理、現行形式必須では拒否することを確認した。変更後のCI結果は未確認。

## 形式版1の配布報告の拒否条件を照合

Windowsの隔離配布成果物の複製で、未対応の報告形式版、適合ログ欠落、未実行宣言と候補証拠の矛盾が、それぞれ別の診断で拒否されることを確認した。候補試験を実行しない報告のnull契約も公開方針へ追記した。実パッケージと元の成果物には変更を加えていない。

## 報告形式1のUbuntu・macOS配布CIを確認

b30cd83のCI 46260206599で両OSの隔離配布とネイティブ候補試験が通過。成果物の検証とアップロードを確認し、成果物IDを状態台帳へ記した。CI外へのダウンロード再照合は未実施。公開方針の配布検証リンクを更新した。

## 形式版1の隔離配布監査と独立再照合が通過

Windowsでクリーンな b30cd83 から npm と wheel を作り、隔離配布・草案と候補の適合試験・往復試験・候補配置の再生成を実行した。sdk-distribution-DeQL93の形式版1報告を別コマンドでコミット指定付き検証し、目録、ログ、配布ファイルの識別子を再照合した。Ubuntu・macOSの同コミットCIは結果未確認。

## 配布監査の候補証拠の必須項目を機械検査

新規配布報告に形式版1を付け、候補試験成功時にスキーマ一覧、ログ、公開目録と再生成目録、往復試験を要求した。既存Ubuntu CI成果物の複製へ形式版を加える対照は通過し、再生成目録の記録を削ると拒否した。新しい生成器での隔離配布は未確認。

## 公開候補配置の再生成と版付き識別子の運用

f145522のソースから別々の出力先に2回生成した目録が完全一致した。双方の15スキーマと規範資料を同じ目録および作業ツリーと照合した。正式発行コミットへの目録の紐付けと、公開済み識別子の保全を公開方針に反映した。外部への正式公開は実施していない。

## 候補Audio ModelのCommon参照を固定5.4に照合

公開配置検証に、STFT窓素材ID、STFT拡張、EditPlan未解決対象IDの参照先を追加した。窓素材IDの参照を同じCommonのExtensionsへ変え、目録のハッシュも更新した対照を拒否した。Windowsの候補適合試験が通過。SDKの実装変更はなく、隔離配布は未確認。

## 候補Coreの継承参照先を公開配置で照合

候補CoreのMusical Model、Notation、Interchange、Special Tracksの参照を固定5.4の対応IDへ照合する検査を追加した。Notationを既存のInterchangeへ向け、目録ハッシュも更新した対照を拒否することをWindowsの候補適合試験で確認した。隔離配布は未確認。

## 継承スキーマの完全バイト固定を検証

固定5.4のCommonスキーマに対して改行を空白へ置換し、JSON値・ファイル長と更新後の目録ハッシュを整合させた対照を追加した。公開候補配置の検証は5.4固定台帳とのハッシュ不一致で拒否した。Windowsの候補適合試験が通過。今回の隔離配布CIは未確認。

## 候補スキーマ識別子と配置の対照を追加

Manifestスキーマの目録IDだけを変える対照と、スキーマ内ID・目録・バイトハッシュを整合させたまま配置と異なるIDに変更する対照を追加した。Windowsで候補公開配置を再生成し、候補スキーマ適合検査が通過。隔離配布CIは未確認。

## 候補スキーマ識別子の割当根拠を決定記録に追記

版付き候補URIと、内容を変更しない5.4継承スキーマの元ID・完全バイト保持の扱いを明記した。Windowsで候補配置を再生成し、収録16ファイルと15スキーマのオフラインコンパイルを確認した。正式IDの採用・公開は未実施。

## 移行書き出し拒否の隔離配布証拠を公開方針に反映

CI 46259222972は両OSの隔離配布・ネイティブ候補の全4ジョブが成功した。未知Production拡張による書き出し拒否と未作成出力先の保持を検証済みとして記録した。既存出力保護の後続対照はWindows実測として区別した。正式版の条件表に候補公開スキーマと文書版の対応を相互参照した。

## 移行保留時の出力保護を対応表へ反映

両ConverterのWindows実測を対応表と状態台帳へ反映した。移行時の入出力保護とAudio Model読込の証拠を区別し、音響再構成を未確認として記録した。先行の書き出し拒否を含むCI 46259222972は記録時点で隔離配布が実行中。

## 移行保留時に既存の出力先も保持することを確認

未知拡張が残る保存Render移行で、出力先が未作成の場合に加え、既存ファイルを指定した場合も両Converterがそのバイト列と入力ZIPを保持することを確認した。Windowsの対象試験が成功。先行CI 46259222972は両OSネイティブが成功し、配布は記録時点で実行中。

## 状態台帳の残作業を製品非依存の条件に整理

現行の状態台帳から特定製品への組み込みを残条件とする記述を取り除いた。過去の実測記録を保持し、独立ホストの相互運用、Scoreの意味検証、再生の検証を残作業として記載した。JSONと差分を検査。移行保留時の書き出し拒否を含むCI 46259222972は記録時点で実行中。

## 移行保留時のConverter出力契約を記録

再発行指定後も未知拡張で保留となる計画はUbuntu・macOSのCI 46258978642で4ジョブが通過した。後続のWindows試験で確認したmigrate-draftの終了値と標準出力JSONを、マニュアルと対応表へ反映した。書き出し拒否の追加ケースの隔離配布は未確認。

## 未知拡張が残るConverter書き出しの拒否を照合

保存Renderの再発行を指定しても未知拡張が残る場合、両Converterのmigrate-draftがplan-migrationと同じ阻害理由をJSONで返し、出力を作らず元ZIPを保つことを確認した。WindowsのAudio Model対象試験が成功。追加対照の隔離配布は未確認。
