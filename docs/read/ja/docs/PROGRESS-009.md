<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-009.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-009.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-009.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-009.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)


[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[記録一覧](PROGRESS.md) · 801–900

## 固定5.4.0のValidatorでも歌唱参照を検査

TypeScript・Pythonの単体Core CLIと段階的OSTFP Validatorで、Special Tracksがない入力の未解決Voiceを core-vocal-references 段階で報告する。パッケージ診断は入力の完全バイトを保持する。両CLIが試験Scoreを終了コード1で拒否し、両SDKのパッケージ回帰試験が通過した。Windowsの全回帰はTypeScript 59件、Python 49件が通過した。

## 候補ReaderでSpecial Tracksがない歌唱参照を検査

候補版の単体OSTF・OSTFPを開く通常経路に歌唱参照検査を接続した。Special Tracksがなくても未解決のVoice参照を拒否する。両SDKで単体とパッケージの回帰ケースが通過し、WindowsでTypeScript全59件とPython全49件も通過した。先行コミット e0dc2ae の公開配置監査はGitHub Actions 46234531573でUbuntu・macOSとも成功した。

## 正式発行までの未確定事項を検証記録と対応づけ

公開方針に、規範本文・版、スキーマ識別子、SDK公開面、互換経路、資料の実測証拠と残作業を対応づけた。D6-109の追加言語・ホスト検証方針を製品非依存の現行方針に更新した。適合台帳の照合が通過し、候補版の識別子と公開状態は維持した。

## 公開配置の規範資料に未記載のファイルがないことを検証

候補公開配置の検証で normative 以下の各ファイルと中間ディレクトリを目録の規定集合に照合した。未記載資料を書き加えた回帰ケースを候補適合試験に追加した。Windowsで未記載資料が拒否され、既存成果物と15スキーマの照合が通過した。

## 候補公開配置の再生成を配布監査へ追加

規範本文を含む候補公開配置を同一入力から二つのディレクトリに生成し、目録の完全バイトと掲載ファイルの識別情報が一致することを確認した。この照合を配布監査と保存済み成果物の検証器に追加した。既存Windows配布記録も通過した。追加工程を含むCI全体は次の実行で確認する。

## 候補コンパニオン6役割の原典と意味条件を整理

固定5.4.0のパッケージ規則、移行台帳の候補版、アクティブメンバーの識別子と参照条件を役割別に対応づけた。候補公開配置を再生成し、規範本文の同梱と15スキーマのオフラインコンパイルを確認した。正式発行は未実施。

## CoreとManifestの候補規則を固定原典へ対応づけ

D6-106のCore版選択、ManifestのScore宣言、素材束縛、補足文書、履歴について、5.4.0原典箇所と候補条項、判定例を対応づけた。適合台帳の照合と固定Portable DSP例の候補移行・逆投影・原本復元を再実行し通過した。Python起動をまとめた版の実行46233946396はUbuntu・macOSとも成功した。

## 候補SDK対応表に成果物再照合の証拠を反映

Ubuntu・macOSの実測記録を実行46233608780に更新し、成果物再照合を含めた。Windows監査の確認済み操作に隔離SDK間の歌唱参照・PCM素材往復を、対応表の参照検査にSpecial Tracksを必要としない3世代のCoreの対応を追記した。適合台帳、既存Windows配布物、SDK対応範囲の照合が通過した。

## 両非Windows環境で保存済み成果物の照合まで完了

GitHub Actions 46233608780では ca4237c のUbuntu・macOSジョブが両方終了し、隔離配布適合試験と、保存済み成果物の再照合が両方通過した。Python起動をまとめた後の実行は46233946396で追跡する。

## 草案適合監査のPython起動を17回から1回に削減

Generation Exchangeの範囲・時間上限17ケースは独立した入力と診断を保ったまま、一つのPython実行にまとめた。Windowsの隔離npm・wheelで草案スキーマ適合試験全体が通過し、17ケースの実行を確認した。macOSでの所要時間は再実行で確認する。

## macOS監査の時間切れを確認

GitHub Actions 46232591868のmacOSジョブは適合試験の子プロセスが600秒に達して終了し、保存済み成果物の再照合には到達しなかった。ケースを維持したままmacOSの子プロセス上限を900秒に拡張した。Ubuntuの上限は600秒とする。

## 配布監査の長時間工程をログで識別

実行46232591868のUbuntuジョブで、保存済み成果物の再照合を含む全工程の成功を確認した。macOSジョブは確認時点で候補適合を含む配布監査ステップの実行中。再実行で待機箇所を追えるよう、隔離CLI、候補スキーマ、Score・OSTFP往復の開始を個別に表示するようにした。構文検査と差分検査が通過した。

## 各OSの配布監査で保存済み成果物を再照合

Ubuntu・macOSの配布監査に、同じ実行で生成したnpm、wheel、スキーマとログをレポートから再読込して照合する工程を追加した。候補配布仕様に監査結果と保存済み成果物の対応を記載した。Windowsの既存成果物で検証器が通過した。追加したCI工程はGitHub上の実行で確認する。

## 同梱台帳の不一致を候補適合試験で常時検査

同梱台帳の名前空間とProduction版遷移を別々に変更し、目録の長さ・SHA-256を再計算しても拒否する二つの回帰ケースを候補スキーマ監査へ追加した。Windowsの既存隔離npmとwheelで候補適合試験全体が通過し、公開IDによる15スキーマのコンパイルも再確認した。

## 候補配布に収録した移行台帳とスキーマ識別子を照合

版2の公開配置監査で、収録した台帳の名前空間、候補・継承ファイル集合とコンパニオン版遷移を生成元の値に照合する。公開配置の規則に反映した。既存のWindows監査成果物が通過し、名前空間とProduction版遷移を個別に変更して目録のSHA-256を再計算した二つの試験はどちらも拒否された。公開URLへの配備と正式発行は未実施。

## 候補版のSDK対応範囲と移行台帳を照合

SDK対応範囲にUbuntuとmacOSの配布監査ジョブ、ソースコミット、処理系と実測操作を記録した。公開方針に候補版の版結合、5.4からの移行・逆投影、ランタイムの証拠を対応づけた。適合台帳の19分類・固定資料89件の照合と、Windows配布監査のSDK対応範囲照合が通過した。正式版の規範本文とスキーマ識別子の確定は継続する。

## LinuxとmacOSの隔離配布監査が通過

GitHub Actionsの実行46231857910で、bb38ea5のUbuntu 24.04とmacOS 15ジョブがともに成功した。既存ワークツリーのビルド成果物を読んでいた例とテストを修正し、Node 22.13.1・Python 3.13.9の隔離npm・wheelからCLI、候補スキーマ、歌唱素材往復を検証した。WindowsのネイティブVST3については以前のWindows監査記録を参照する。次は公開予定の対応範囲と規範本文・互換移行台帳を照合する。

## LinuxとmacOSの配布監査経路を追加

Windows以外でも同じ配布監査を再現できるよう、GitHub ActionsでUbuntu 24.04とmacOS 15の構成を追加した。Node 22.13.1とPython 3.13.9で固定原典を展開し、既存の隔離インストールと候補スキーマの監査を実行する。ローカルのWindowsで非Windowsランタイムを利用できなかったため、判定はホスト上の実行ログで行う。

## 候補版の共通往復検証を製品非依存の名称に整理

候補ScoreとOSTFPの保存検査は固定Portable DSP例を使う共通の検証だったため、スクリプト、試験出力、新規監査レポートを候補版往復検証として改名した。既存レポートのフィールドと成果物パスは検証器で引き続き読める。改名後の生成、単体ScoreとOSTFP検査、既存の配布監査とSDK対応範囲の照合が通過した。新名称での配布監査全体は未実施。

## 隔離配布物で歌唱素材と候補スキーマを再検証

Windows x64、Node.js 22.13.1、Python 3.13.9でクリーンな 4f5af9b4e2a8c90a36174d5150900fbebfb9f255 を再構築した。既定の180秒はCLI検査で時間切れとなり、600秒で再試行して配布監査が完了した。隔離npm・wheelの歌唱参照とPCM往復、CLI、VST3試験、候補の公開配置15スキーマが通過した。sdk-distribution-TCLJdj の配布物、ログ、草案19ファイル・候補16ファイルの識別情報とSDK対応範囲を照合した。非Windows環境の監査は未実施。

## 候補OSTFP素材移行修正後の全SDK回帰検証

Windowsのクリーンな 6d07c3765a97d5c82077c360da16369abffeb5d4 でTypeScriptを再ビルドし、package.jsonに登録された3テストファイルをOSTF_TEST_PYTHON付きで実行した。59件が通過した。Pythonのunittest discoverは49件が通過した。次は最新の配布物を再構築し、隔離インストールから候補スキーマに対する適合性を照合する。

## SDK間の歌唱素材往復でPCM WAVのフレームを照合

歌唱参照に併存する明示束縛素材を有効な48 kHz・モノラル・16ビットPCM WAVに更新した。TypeScript→Python→TypeScriptの候補OSTFP往復で、Python標準waveとTypeScriptのPCM検査を使って2フレームの形式と標本値を確認した。Windowsの対象テストは両言語で通過した。対象は試験音声の復元で、市販DAWでの再生は未検証。

## 候補OSTFPの歌唱データをSDK間で往復

WindowsのTypeScript SDKで保存した候補OSTFPをPython SDKで読み込み、歌詞・Voice参照と明示束縛素材を確認した。Pythonで曲名を再編集して保存し、TypeScript側で再読込して曲名、Voice、明示束縛素材と束縛のない添付の原本バイトを照合した。OSTF_TEST_PYTHONを指定した対象テスト1件が通過した。市販ホストと音声デコードは未検証。

## 候補移行で明示束縛したCore素材を解決

5.4.0由来の歌唱参照と音声扱いの試験素材を含むOSTFPが、草案から候補への移行で standalone-resource-unverified となる不具合を再現した。移行時のCore検査に、検証済みパッケージの明示束縛を渡すよう両SDKを修正した。TypeScriptビルドと両言語の対象テスト各1件が通過した。候補版の曲名変更と再読込後も素材バイトを束縛から取得できる。音声デコードおよび独立ホスト間の往復は未検証。

## 候補OSTFPの歌唱参照と素材保持を再読込で確認

5.4.0 OSTFPを6.0草案経由で候補に移行し、Scoreの曲名を変更して保存後に再読込した。歌詞とVoiceの内容を再検査し、束縛のない同名添付 voice.txt の完全バイトも照合した。WindowsでTypeScriptとPythonの既存対象テストを各1件実行し、双方通過した。次は明示的に束縛した歌唱関連素材を含む往復と、異なるホストの保存結果を検証する。

## 歌唱参照とパッケージ素材の境界を明確化

固定5.4.0 Coreスキーマの lyricDocument、lyricVoice、vocalProfile、vocalPerformance を照合した。Core IDと素材パスを暗黙に結び付けない継承規則を6.0草案に記載し、開発者ガイドに候補OSTFPからScoreを取り出して検査する例を追加した。次はこの組み合わせの保存・再読込例を適合テストへ接続する。

## 歌詞・歌唱のローカル参照検査を公開

TypeScriptとPythonで、Core 5.4.0、6.0.0-draft.1、候補6.0.0の歌詞・Voice・VocalPerformance参照をSpecial Tracksなしでも検査できるようにした。宣言順のIDと原本バイトを返す。TypeScriptビルドと両言語の対象テスト各1件が通過した。次はパッケージ内の歌詞素材参照と外部歌唱データの境界を確認する。

## 製品固有のSDK統合を撤去

公開資料からStudio専用の統合仕様と導線を削除した。専用の受入サンプル、固定の製品拡張チェッカー、製品バイナリと私有設定を扱う配布試験の分岐を削除した。共通のOSTF Tools契約と匿名VST3経路を維持した。Windowsで既存の隔離npm・wheelと匿名VST3を使い、check_installed_sdk_clis.mjs が終了コード0で完了した。適合台帳の19分類・固定資料89件も照合した。C++の製品デモ専用テスト入力を削除し、フレーム境界の共通ベクトルを任意の第4引数に移した。C++実行テストは未実施。次は共通の歌詞・歌唱参照の検証を進める。

## 2026-11-29 — 製品非依存の配布監査で共通提案APIを検証

クリーンな `618cdf9a035ec30fdd777e905f7279ed627a424c` をWindows x64のNode.js 22.13.1とPython 3.11.9で再ビルドした。隔離npmとwheelのAPIが生成する拡張要求は完全一致し、独立VST3が応答した。従来のベロシティ提案との一致、非対応操作の拒否、CLI、SQLite、Render、候補公開スキーマ15件が通過した。`sdk-distribution-rU8olV` の配布物とログを照合した。次は規格の他の共通機能と非Windows環境での検証を進める。

## 2026-11-29 — 共通提案要求を配布試験に接続

独立VST3の配布試験で、ベロシティと拡張操作の要求をインストール済みTypeScript SDKから生成するようにした。Python wheelも指定した場合は、同じ拡張要求を生成・解析し、送信するバイトが一致することを検査する。構文検査と台帳検査を実行した。次は試験モジュールを使うクリーンな配布監査を実行する。

## 2026-11-29 — 両SDKで共通提案要求を組み立てる

TypeScript・Pythonに、交渉済みの対象・操作から共通提案要求を生成し、受信側で4フィールドを検査するAPIを追加した。操作固有のJSONを元のバイトで保持し、未合意操作、対象の不一致、サイズ超過、余分なキー、重複キーを拒否した。TypeScriptのビルドと14試験、Pythonの12試験が通過した。両SDKが生成した要求が完全一致し、独立Windows VST3が登録不要の拡張操作の提案を返した。製品固有の処理と操作固有の入力検証は呼出側に置く。

## 2026-11-29 — SDKの公開面と配布検証から製品依存を除去

TypeScript・Python・C++・Rustの公開面を調べた。Studio名を持つ公開関数や、Studioの名前空間を固定するCore実装は確認されなかった。汎用のProduction拡張APIは、呼出側が任意の名前空間と版を指定するため維持した。APIリファレンスと共有試験からStudio固有の名前空間を外し、SDK対応表の検証を実製品なしの配布監査に切り替えた。製品監査は任意の統合記録として保持する。隔離TypeScript 13件、Python 11件、製品バイナリなしの配布記録と既存の任意製品配布記録の照合が通過した。

共通提案搬送のC++試作では、既存の各提案IIDを維持した。独立Windows試験ツールをビルドし、同じ共通IIDで従来のベロシティ提案と未登録の試験拡張操作を取得し、非対応操作の拒否を確認した。隔離配布物のCLI試験が通過した。実製品による共通搬送の相互運用は未検証。

## 2026-11-29 — 汎用SDKの開発方針と拡張交渉を確認

AGENTS.mdと開発計画に、SDKの対象利用先、Studio由来の汎用操作の優先、製品固有処理の分離、初回リリース条件を反映した。現行の提案検査・限定編集・保存は製品選択アルゴリズムから分離され、Windowsモジュールや既定プリセットへの依存は任意の配布試験にある。VST3の既存提案経路は操作別IIDを使うため、共通搬送を追加する方針を草案に記載した。Coreへ操作を登録せず、相互対応する拡張操作・必須機能・片側だけが提供する操作を共通ベクトルで照合した。隔離TypeScript 13件、Python 11件が通過した。次は既存操作を維持したまま共通搬送を試作し、規格全体のSDK実装も並行する。

## 2026-11-29 — Studio本体で外部SDK作成の候補を開く

Windows版Studio（SHA-256 `be74c79e3c4f655c8206dcc79170a09c0dcb37483e0def933b3145f3e6337b2d`）で、隔離SDK生成の単体6.0候補と候補OSTFP、SDKで曲名を変更した候補OSTFPを開く起動試験が通過した。変更後の候補ZIP（SHA-256 `29f7c9b722853c030e39198424cb33e56c7735ec17e0aba6205dd7240ce490c7`）は、素材2件と履歴1件を保持し、Studioで開いた前後のバイトが一致した。固定5.4のタイムライン試験も通過した。Studio本体による候補の編集保存は未検証。

## 2026-11-29 — Studio実製品3種を同じ配布監査で検証

初回の監査では並行ビルドがStudio製Note Splitを更新し、入力ハッシュの不一致を検出して停止した。配布対象外の作業用フォルダーにバイナリを固定して、クリーンな `f1da73fa06e4c06fe2461918ae0e55c22b456084` で再実行した。`sdk-distribution-I3XtxU` でScale Editorの状態復元、Velocity Shaperの異言語往復、Note Splitの保存・再読込・競合・Undoを確認し、公開スキーマ15件と配布物を別コマンドで照合した。SDKの対応範囲にも実製品3モジュールのハッシュを記録した。Studio側の既存概要読込試験と、Note Splitの単体Core・OSTFP 1.4ディスク往復試験も通過した。Studio本体の候補編集保存と第三者DAWの相互往復は未検証。

## 2026-11-29 — Studio製Note Splitの提案を確定・再読込・Undo

配布CLI監査に `OSTF_STUDIO_NOTE_SPLIT_MODULE` を追加した。Windowsの独立プローブが取得した実製品の2ノート・各4発音を使い、隔離TypeScript・Python SDKで5.4と6.0候補のOSTFPを保存して相互に再読込した。候補のScoreバイト、ノートの位置とベロシティ、選択外のノートを照合し、SQLiteで古い選択・競合を拒否して別プロジェクトを維持し、Undo後の再接続で元ZIPの完全一致を確認した。Studio本体と第三者DAWを介した往復は未検証。次は実製品3モジュールの試験をクリーンな配布監査にまとめる。

## 2026-11-29 — Note Splitterの確定・競合・Undoを独立ホストで検証

公開IIDから取得した試験VST3の分割提案を、選択時の改訂とホスト予約IDに対して検査した。既存のSQLiteチェックポイントAPIで候補OSTFPを条件付き保存し、同じ改訂に基づく競合と古い選択の再利用を拒否した。別プロジェクトの名前空間を維持し、Undo後にSQLiteを閉じて開き直してZIP原本との完全一致を確認した。製品DAWとStudio本体のUndo・保存経路は未検証。

Studio製Note Splitの既存Windowsモジュール（SHA-256 `9530fdfe4e641b62ecec5c7be6857edcd66fa45eb03223f7828ea694eb59dabd`）を独立プローブで発見した。公開提案の2ノート・各4発音は隔離した両言語SDKの検査を通過した。次は、この製品提案も候補OSTFPの確定・再読込・Undo試験に通す。

## 2026-11-29 — 公開VST3のNote Splitter提案をOSTFPに保存

独立Windowsプローブが試験VST3から公開IIDで取得した分割提案を、隔離したTypeScript・Python SDKで5.4と6.0候補のOSTFPに保存した。相互再読込でScoreの完全バイトが一致し、分割後のNote ID・時間・ベロシティ、空提案のNoteと選択外Noteの保持、候補OSTFPのプラグイン状態保持を確認した。次は公開提案の確定をホストの改訂・Undoと結び付ける経路、および実製品モジュールでの検証を進める。

## 2026-11-29 — Note Splitterの公開VST3試作IID

StudioでSDKによるNote分割提案検査が使われ始めたため、任意の `split-notes` に公開VST3の試作IIDを追加した。C++の公開インターフェースとホストヘルパーを実装し、Windowsの試験VST3と独立プローブをビルドした。通常のVST3クラスは除外され、試験ツールから取得した提案は隔離TypeScript・Python SDKの既存パーサーで共通ベクトルと一致した。実製品への採用と、公開IIDから取得した提案による編集確定・保存往復は未検証。

## 2026-11-29 — LF版規範文書を含む配布監査完走

Windows x64のNode.js 22.13.1とPython 3.11.9でクリーンな `7baff02fd942b84adc5520a5c1b823915ba812f0` から配布監査を再実行した。`sdk-distribution-2GGbqT` のnpm・wheel・CLI・SQLite・Render・スキーマ検証が通過し、公開候補15スキーマと規範ソース6ファイルを照合した。同梱した規範ソースは、生成元コミットのGit blobと完全一致した。この実行で使用したOSTF Toolsは試験入力。

## 2026-11-29 — 規範文書付き配布監査と改行の再現性

クリーンな `6a2a6ab433fd6bdce2c9680786113c8264127a3d` で、Windows x64のNode.js 24.19.0・Python 3.13.9を使った `sdk-distribution-TeARVU` の監査が完走した。実製品Scale Editorの設定復元、Velocity Shaperの異言語往復、公開15スキーマのコンパイル、同梱規範ソースのハッシュ照合が通過した。続いて作業ツリーのCRLFに由来する差を解消し、規範ソースをLFで配布するようにした。再生成した6ファイルがコミットの同じファイルと完全一致し、15スキーマがコンパイルできた。改行統一後の配布一式の再監査とWindows以外の環境は未実施。

## 2026-11-29 — 公開候補の規範文書を配布目録に束縛

目録版2で、候補規範4文書、移行台帳、CC0ライセンスを元の相対パスで収録し、長さとSHA-256を照合できるようにした。15スキーマのオフラインコンパイル、旧目録の検証、候補文書一覧からの削除および同じ長さの改変の拒否を確認した。次は新しい目録付きで配布監査を再実行し、正式発行に必要な資料一式の確認を進める。

## 2026-11-29 — 公開候補目録に版結合と継承元ZIPを固定

公開配置の目録にCore・Manifest・Scoreの版結合と、固定5.4 ZIPの版・長さ・SHA-256を加えた。再生成した全16メンバーの識別情報は監査済みJVPL03と一致し、15スキーマがオフラインでコンパイルできた。目録版、Scoreの版結合、継承元ZIPハッシュをそれぞれ変更した対照入力は拒否された。旧目録も検証した。次は規範文書の版を追跡できる候補資料と、Windows以外での配布検証を進める。

## 2026-11-29 — 公開配置コンパイル込みの低バージョン配布監査

Windows x64のNode.js 22.13.1とPython 3.11.9で、クリーンな `cd696ceebc773ad7d8ce96bc683c0132bb35a7c2` から配布監査を再実行した。`sdk-distribution-JVPL03` でnpm・wheel・CLI・SQLite・Render・草案と候補の適合試験が通り、公開配置CLIが15スキーマのコンパイルを報告した。別コマンドで配布物・ログ・スキーマの識別情報を再照合した。開発憲章に候補の版、規範の優先関係、移行台帳と検証範囲への参照順を追記した。次は候補の版と規範本文を配布目録へ固定し、Windows以外の配布検証を進める。

## 2026-11-29 — Node.js 22で公開配置の単独コンパイルを確実に実行

Node.js 22.13.1では `import.meta.main` が未定義のため、前回監査の公開配置CLIは単独コンパイルを実行せず終了していた。エントリーポイント判定を修正し、配布監査ではCLIがコンパイル件数を報告したことを確認するようにした。前回の `Xfoc5I` の公開配置を、修正後のCLIでNode.js 22.13.1と24.19.0からオフラインでコンパイルし、両方で15スキーマを確認した。Node.js 22.13.1では引数不足で失敗することも確認した。

## 2026-11-29 — Node.js 22とPython 3.11で配布監査完走

クリーンな `bf737d5220d30da5c7d584f70be34ed566f9e433` から、Windows x64のNode.js 22.13.1・Python 3.11.9でnpmとwheelを再ビルドし、隔離CLI、OSTF Toolsの試験入力、SQLite、Render、草案・候補スキーマの監査が完走した。`sdk-distribution-Xfoc5I` の配布物とログのハッシュを照合した。新しいwheelを使うPython試験48件と、ハッシュ照合済みUnicode 15.0公式NFC・NFD正規化ベクトル19,074行も通過した。この配布監査ではネイティブVST3を実行していない。次はWindows以外の配布検証と、正式版の規範本文・識別子の確認を進める。

## 2026-11-29 — Python 3.11でUnicode 15のZIPパスを検査

再監査はRender工程を通過した後、Python 3.11がUnicode 14を内蔵しているため草案スキーマ監査の非ASCII名入力で停止した。Unicode 15で追加された10文字の結合クラスを補い、UTF-8フラグ・NFC・大小文字の衝突判定を維持した。Python 3.11.9で回帰試験1件を実行し、Python 3.13.9の正規化・比較キーと3,004入力で照合した。次は修正後のwheelを作り、配布監査全体を再実行する。

## 2026-11-29 — 配布監査のRender試験からソースローダー依存を除去

Node.js 22.13.1とPython 3.11.9でnpm・wheelを再ビルドし、CLI、ツール編集、SQLiteの工程が通過した。Render試験がNode.js 24用のソースローダーを起動して停止したため、配布監査では隔離インストールしたJavaScriptを直接読み込むよう修正した。修正後のRender対象試験は同じランタイムで通過した。次はクリーンなコミットで配布監査全体を再実行する。

## 2026-11-29 — Windows x64で最低版に近い配布実行を検証

Node.js 22.13.1とPython 3.11.9の組み合わせでも、両言語のCLI試験が完走した。ベロシティ編集とNote Splitterの相互再読込を確認した。

公式Node.js 22.0.0と22.13.1を取得して配布元のSHA-256と照合し、Python 3.11.9の組込み用配布も展開した。既存監査の隔離npmを使い、Node.js 22.0.0でValidator・Converter、候補の参照診断、保存・移行・復元のCLI試験を完走した。Python 3.11.9へ既存wheelをオフラインでインストールし、Node.js 22.13.1とのチェックポイント交換で、完全一致の再送、SQLite引継ぎ、競合、保存応答喪失からの復旧が通過した。今回の試験は既存配布物を用いた。各環境での再ビルドとWindows以外の配布試験が残る。

## 2026-11-29 — ランタイム条件とSQLiteの追加実測

適合性台帳の検査で、両SDKの版とランタイム条件をnpmおよびPythonのパッケージ定義に照合した。Node.js 22系でSQLiteアダプターを標準起動で利用する条件をAPIリファレンスに追記した。Node.js 24.22.3とPython 3.13.9で既存の隔離配布物のチェックポイント試験を再実行し、完全一致の再送、SQLite引継ぎ、競合、保存応答喪失からの復旧が通過した。Node.js 22系とPython 3.11での配布・実行は引き続き検証対象。

## 2026-11-29 — SDK対応範囲と配布監査を直接照合

成果物検証器に `--scope sdk/SCOPE.json` を追加した。既存の `sdk-distribution-OJG6jU` に対して、記録されたソースコミット、ランタイム、候補公開スキーマとStudio実製品の試験証拠を照合した。対照試験で、ランタイム、候補Manifest版、ソースコミットの不一致をそれぞれ拒否した。次は検証済みの組み合わせを正式版の対応環境と操作範囲へ落とし込む。

## 2026-11-29 — SDKの機械可読な対応範囲を候補版に照合

`sdk/SCOPE.json` にWindows x64のビルド・隔離インストール実績、検証したランタイム、Core 6.0.0とManifest 2.0.0の版結合、候補の検証対象操作を記録した。適合性台帳の検査で、記録された候補版を移行台帳と、TypeScript SDKの版をパッケージ定義と照合する。正式規格の発行、SDKの対応宣言、その他の環境は引き続き個別に確認する。

## 2026-11-29 — 実製品を含む配布一式の監査

`07fa1f02f57e9d8cfd59c7a84dc422766d3949ca` のクリーンな作業ツリーで `sdk-distribution-OJG6jU` の監査が完走した。Scale Editorの非既定設定復元とVelocity Shaperの候補OSTFP相互再読込が隔離npm・wheelで通過した。別コマンドでCLIログ、配布物、草案・候補スキーマ、候補試験ログとStudio向け入力の識別情報を照合した。合成データの対照試験では同じ長さのログ改変と実製品記録の欠落を拒否した。次は正式版の規範本文、版識別子およびSDKが対応を表明する操作を、確認済みの証拠と照合する。

## 2026-11-29 — 配布CLIログとネイティブ試験入力の識別

配布監査がインストール済みCLIのログとそのハッシュを保存するようにした。VST3の任意試験を実行する場合は、プローブ・試験モジュール・実製品モジュールの長さとハッシュを実行前後で照合する。成果物検証器はログと指定された試験入力の役割を対応付ける。Nodeの構文チェックと既存の `sdk-distribution-jB3RIO` の検証は通過した。次は新しい監査成果物で実製品ログと識別情報を照合する。

## 2026-11-29 — 実製品の非既定設定を復元

Studio製Scale Editor Windows Synth版の試験で、取得した既定コンポーネント状態のウィンドウ幅を1120から1320へ変更した。実製品が設定を受理して再出力した状態をOSTFPへ格納し、候補OSTFPを再読込した別プロセスから再適用した。再取得した設定は元の保存バイトと一致し、コードへの公開提案も一致した。コントローラーの状態、他の設定、製品DAWによる構成復元は未検証。

## 2026-11-29 — Scale Editorの実製品コンポーネント状態を再適用

Windows検証プローブに `--capture-state` を追加した。指定クラスの `IComponent::getState` を最大65,536バイトで取得し、Studio製Scale Editorから取得した既定状態を、5.4と6.0候補のOSTFPの素材束縛に使用した。候補OSTFPから再読込した状態を別プロセスの同じクラスへ `setState` で渡すと、取得し直した状態と同じコードへの公開提案が一致した。両言語SDKでScoreとProduction文書・状態素材の一致も確認した。既定値以外の設定、コントローラー側の状態、製品DAWでの復元は未検証。次は既定値と区別できる設定の復元を検査する。

## 2026-11-29 — Scale Editor構成を伴うOSTFPの編集保存

Windows Synth版Scale Editorの既知IIDで得た実製品提案を、Production Session付き5.4・6.0候補OSTFPに両言語の隔離SDKで確定した。再読込後のScore、Production文書、束縛された状態バイトを照合し、ツールと音源の順序、バイパス、利用不能時の方針、競合拒否とUndoを確認した。構成の状態は保持検査用の不透明なバイト列を使用した。次は実製品から取得した状態で、別インスタンスへの設定復元と復元後の公開提案をそれぞれ検証する。

## 2026-11-29 — 実製品Scale提案を両言語の隔離SDKで比較

インストール済みCLIの任意のStudio製品試験を拡張した。実製品から取得した同じScale提案を、隔離TypeScriptとPythonで固定5.4と6.0候補のOSTFPにそれぞれ確定する。両SDKが再読込したScoreがバイト単位で一致し、競合を拒否し、Undoで元のZIPを完全復元することを確認した。成果物は先行の `sdk-distribution-jB3RIO` を再利用した。次はScale EditorのProduction Session構成を含む候補OSTFPで、確定済みScoreとツール設定の両方を照合する。Studio `467a6cc064dca7b0689eb607cf27f28e86b9e7f9` では6.0候補は読取専用の概要表示を使うため、Studioと第三者DAWの編集保存・再読込の実製品試験には対応ビルドが必要。

## 2026-11-29 — 配布一式の再検証とStudio製Scale Editorの公開契約

`3b02c192b2e4a087a66a5828381ad76022abfd74` のクリーンな作業ツリーで、TypeScript 5.9.3とPython 3.13.9を使い隔離npm・wheelを再検証した。初回はインストール済みCLI工程が180秒で時間切れとなり、子工程の上限を600秒に変更した再試行は成功した。`sdk-distribution-jB3RIO/verification.json` と配布物、スキーマ、候補ログ、Studio向け試験入力の識別情報を照合した。固定0.7チェックポイントの異言語交換、SQLite引継ぎ・競合・応答喪失復旧も再確認した。

同じ隔離配布を使った別実行では、公開IIDを備えたStudio製Scale EditorのWindows Synth版を最小ホストで発見し、ホスト作成のコードに対する提案をTypeScript SDKで確定した。5.4と6.0候補で単体ScoreとOSTFPから再読込したScoreのバイト一致、古い編集の拒否、UndoによるZIP原本復元を確認した。Studioの `tools/check_scale_sdk.py` でも同じ製品モジュールをPython参照ホストで試験し、Core 5.4／OSTFP 1.4の提案・確定・再読込・原本復元が通過した。製品モジュールSHA-256は `79db8c4e6827157423d0dc18a5fb16ff7803ec2759897e18f48bfd3d3dcf85e3`。Studioアプリと第三者DAWの相互再保存および候補でのツール構成復元は未検証。次は同じ製品提案をPythonの隔離配布でも候補OSTFPに確定して比較する。

## 2026-11-29 — Distributed Sessionのホスト適合条件を明文化

適合性本文で独立履歴、永続化、認証、時計、配送を分け、ホストから渡される権限ID・時計アンカーと実際の同期や認証の検証条件を記載した。APIリファレンスに保存結果が不明な場合の再オープンと再送を追記した。適合性台帳の19系列と固定89メンバーの検査が通過した。実行コードは変更していない。次は製品境界の残条件と規格・配布SDKの発行条件を突き合わせる。

## 2026-11-29 — SQLite保存応答喪失後の固定0.7復旧

隔離配布のTypeScript・Python双方でSQLiteへのイベント書込みの直後に保存応答と即時再読込を失う状況を模擬し、SDKが `unknown` を返すことを確認した。もう一方のSDKでDBを開き、同じイベントを再送すると、改訂2の確定状態と共通ベクトルのバイト列を維持して再送として扱った。対象の配布試験単体と台帳検査が通過した。製品内での復旧とOSの強制停止・電源断は未検証。

## 2026-11-29 — SQLiteチェックポイントの異言語プロセス間競合

隔離配布のTypeScript・Python SDKを別プロセスから同じSQLite DBに接続し、両方が改訂1を読み取った後に同じ保存候補で競合させた。保存は片方だけ成功し、相手は競合を返した。最終改訂は2で、保存バイトは確定レコードと一致した。配布監査に含まれる対象試験を単体で再実行した。製品ホストや障害発生時の復旧、時計同期、通信配送は別の検証対象。

## 2026-11-29 — 配布SDK間でSQLiteの固定0.7チェックポイントを再開

隔離配布のTypeScript SDKでSQLite DBへ準備済み固定0.7状態を保存し、接続を閉じてPython SDKで同じDBを開き、イベントを確定した。TypeScriptで再オープンし、共通ベクトルとの完全一致、古い保存改訂による更新拒否、再送時の改訂とバイト列の維持を確認した。配布監査の対象試験単体と適合性台帳検査を実行した。今回使用したのは同じローカルDBへの順次接続で、製品ホスト、認証、同期時計、ネットワーク配送、同時アクセス時の耐障害性は未検証。

## 2026-11-29 — 固定0.7チェックポイントの配布SDK間交換

隔離インストール済みの両SDKで、互いに保存した準備チェックポイントを読み、同じ固定0.7イベントを確定した。準備レコード1,748バイトと確定後2,312バイトの両方が共通ベクトルと一致し、Pythonの確定レコードをTypeScriptで再読込・再送して追加書込みがないことを確認した。試験を配布監査に組み込んだ。追加試験単体と台帳検査は実施済みで、追加後の配布監査全体の再実行は未実施。次は実ホスト保存経路と時計・通信の適合範囲を照合する。

## 2026-11-29 — 固定0.7の独立履歴と共通チェックポイントを検証

隔離配布のTypeScript・Python SDKで、固定0.7の準備済み文書と4イベントを独立履歴APIに入力した。同じ停止状態・改訂4・最終Visitを導出し、同一バイトの再送を重複受理せず、順序を崩した履歴を拒否した。受理したイベントと準備済み文書の完全バイトを照合した。草案スキーマ監査のほか、両SDKで共通チェックポイントの保存バイトと破損拒否のソース試験を各1件実行した。次は配布SDK同士で保存チェックポイントを直接交換する試験。

## 2026-11-29 — 固定Distributed Session 0.7のイベント保全

固定0.7へ再発行した開始・割当変更・Visit変更・停止の4種を、それぞれ一つの5.4配布用試験ZIPに収録した。隔離インストール済みTypeScript・Python SDKの草案スキーマ監査で、全4種の事前検査が `draft-companion-unsupported` を返し、レビュー用抽出がイベント文書と各元ZIPの完全バイトを保持することを確認した。まとめて保存された履歴や実行中の状態移行は今回の検証範囲外。次は配布範囲と固定版の独立ライフサイクル検査を適合性台帳で照合する。

## 2026-11-29 — 固定Distributed Session 0.7の変換拒否と原本保全

候補から明示的に5.4へ投影した固定0.7準備済み文書を、隔離インストール済みのTypeScript・Python SDKで検査した。5.4から草案への暗黙移行は `draft-companion-unsupported` と文書パスを返し、Writerは変換を拒否する。レビュー用抽出は文書とZIP原本の完全バイトを保持し、上限を1バイト下回る指定では拒否した。候補スキーマ監査全体が通過した。次は固定0.7の実行中イベント系列を別途保全する経路と対応範囲を確認する。

## 2026-11-29 — 役割別の変換診断と配布試験を対応付け

適合性台帳の `companionDiagnosticEvidence` に、固定5.4からの事前検査と候補から5.4への逆投影で確認した診断を登録した。隔離インストール済みTypeScript・Python SDKで候補スキーマ監査を再実行し、Generation・Reproducibility・Prepared Sessionの逆投影を阻む理由と各メンバーパスを確認した。固定0.7文書から草案への未対応診断は役割専用の配布試験が残る。次は固定0.7の変換拒否と履歴保全の確認。

## 2026-11-29 — 付属文書の変換診断とRust証拠診断の整合

移行契約に役割別の変換阻害理由とWriterの診断を記載した。Rustの候補Package Evidenceは構造不正と実Manifestに対する対象不一致を区別し、後者を `SDK.STALE_ARTIFACT` とする。Windows Rust 1.85.1で単体18件、証拠の有効・古い対象を含む共有統合試験1件が通過した。TypeScript・Pythonの変換APIは変更していない。次は版・診断表に対応する配布試験の証拠を台帳で結び付ける。

## 2026-11-29 — 6.0候補のアクティブ付属文書を継承規則に対応付け

Manifestの6役割を個別に列挙し、固定5.4の系列・版、候補のファミリー・版、再束縛と履歴保持の条件を一表にした。適合性台帳ツールで表の役割・版を移行台帳と照合する。19系列、固定89メンバー、草案バンドル19ファイルと65のファイル間参照の検査が通過した。SDKのコードやスキーマの値は変更していないため配布試験は既存の証拠を参照する。次は役割別の変換失敗と診断の対応表。

## 2026-11-29 — 6.0候補の規範適用順を明文化

`spec/6.0/NATIVE_MIGRATION_DRAFT.md` に、版結合から規範を選ぶ手順、固定5.4と候補差分の優先関係、撤回した草案差分、構造と意味の照合、変換時の再束縛、候補URLと同梱依存の取扱いを追記した。D6-106を開発用の採用判断に更新した。適合性台帳の19系列・固定89メンバーの検査と差分検査が通過した。文書変更のため配布SDK試験は再実行していない。次は付属文書ごとのアクティブ版と継承条項を一表に照合する。

## 2026-11-29 — TypeScript・Pythonの隔離配布監査を再実行

クリーンな `cab2ce2` で、Node 24.19.0、TypeScript 5.9.3、Python 3.13.9、setuptools 77.0.3を使用した。ローカルnpm・wheelの生成と隔離インストール、両SDKのCLI、OSTF ToolsのJSONフィクスチャ、移行・復元、草案18と候補15スキーマ、公開予定配置、Studio受入チェッカーが通過した。監査記録は `artifacts/sdk-distribution-dkUdZW/verification.json`。製品版Studioや第三者DAWとの往復は今回の再実行に含まれない。次は規範本文の採否と、正式に表明する操作別の検証範囲を確定する。

## 2026-11-29 — 候補スキーマ再監査とRust適合性台帳

候補15スキーマと公開予定配置16ファイルを再生成し、Node 24.19.0とローカルAJV 2020で固定5.4からの差分、公開予定ID・参照、TypeScript候補Readerの検査を実行した。Pythonランチャーが利用できず、今回の候補監査でPython経路は未実施。Rust 1.85.1で単体18件と全統合10件が通過し、対象操作と試験の所在を適合性台帳に追加した。次はPythonを含む配布経路で再検証し、規範採用・対象操作の残条件を更新する。

## 2026-11-29 — Rust SDKの調性読取とリリース条件再点検

固定5.4のCore `key`・`keyChange` 定義に従い、初期調性と調性変更、主音の綴り、未登録のモード名、無調・未指定の区別を保持する。Windows Rust 1.85.1で単体18件とTypeScript生成候補ZIPの統合1件が通過した。公開方針の残条件を確認し、正式識別子と規範本文の確定、対応宣言全体の適合性、対象環境ごとの配布検証が引き続き必要と記録した。次は適合性台帳と候補スキーマの確認を更新する。

## 2026-11-29 — Rust SDKのSpecial Tracks ID衝突とボーカル値域

Python SDKのSpecial Tracks参照検査に合わせ、和声・MIDI・来歴・Take Group等の概要未投影の宣言とSpecial Tracks IDの衝突を検査する。ボーカルカーブの補間、単位・パラメーター、有限値と正規化値域、Technique・Breath Eventの強度を合わせて検査する。Windows Rust 1.85.1で単体17件とTypeScript生成候補ZIPの統合1件が通過した。次は残るCore参照検証とリリース条件の再点検。

## 2026-11-29 — Rust SDKのSpecial TracksとChorusメンバー照合

固定5.4の `ostf-special-tracks-1.0.schema.json` とSpecial Tracks章に従い、Lyrics・Vocal・Chorusの概要を宣言順に返す。歌詞文書とVoiceの所属、Voiceに対応するCore Track、同一VoiceのVocal宣言重複、Chorusメンバーが同じプロファイルのVocal宣言を指すことを検査する。Windows Rust 1.85.1で単体17件とTypeScript生成候補ZIPの統合1件が通過。未投影Core領域とのID衝突、全スキーマ項目、ボーカル値域は次工程。

## 2026-11-29 — Rust SDKのボーカルイベント時刻とカーブ範囲

固定5.4の全網羅マニュアルのボーカル時刻規則に合わせ、同一Voice・Clip・開始Tickの音素イベントについて、順序の指定有無の混在と順序値の重複を拒否する。イベントの絶対開始・Clip終端、カーブ点の単調増加、Pitch Curve点の対象Noteゲート内（半開区間）を照合する。Windows Rust 1.85.1で単体17件と候補ZIPの統合1件が通過した。次はChorusメンバー参照とボーカルパラメーターの意味制約。

## 2026-11-29 — Rust SDKのボーカルカーブとイベント参照

固定5.4のCoreスキーマと全網羅マニュアルのボーカル所有規則に沿い、Clip内のVoice重複、カーブやイベントのID、Voice所有Noteへの明示参照、Pitch Curveの音高付きNote、Phoneme Eventの歌詞文書所属を照合する。TypeScript生成候補ZIPにPitch CurveとPhoneme Eventを追加した。Windows Rust 1.85.1で単体16件と統合1件が通過した。次は同一ティックの音素イベント順序、カーブ範囲、Chorusメンバー参照。

## 2026-11-29 — Rust SDKのVocal Performance所有参照と歌詞付き候補ZIP

固定5.4の `vocalPerformance` 定義に沿い、PerformanceのVoiceがクリップのTrackに属し、明示Note一覧が同一ClipのNoteだけを含み、同じVoiceの局所Alignmentをすべて含むことを検査する。歌詞、Voice、Alignment、Vocal Performanceを含む候補ZIPをTypeScript SDKで生成・読取し、Rustでも照合した。Windows Rust 1.85.1で単体15件と統合1件が通過した。次はボーカルカーブ・イベントの参照とChorusのメンバー構成。

## 2026-11-29 — Rust SDKの歌詞内部とVoiceの参照検査

固定5.4の `lyricPhrase`、`lyricUnit`、`lyricAlignment`、`lyricVoice` 定義に従い、歌詞内の参照先、Note・Trackへのリンク、Voiceを指定したAlignmentでの歌詞文書とTrackの所属を照合する。Voice指定のないAlignmentは存在確認を行う。Windows Rust 1.85.1で単体15件と候補ZIP回帰試験1件が通過した。歌詞リンクの正負例は単体試験で確認した。次は歌詞付き候補ZIP、Vocal Performanceへの参照と、未対応のCore領域の検査。

## 2026-11-29 — Rust SDKの主歌詞文書参照と歌詞・素材ID

固定5.4の `schema/ostf-5.4.0.schema.json` とPython SDKのSong参照に合わせ、`primaryLyricDocumentId` が歌詞文書を指すことを検査して概要に返す。歌詞文書・Phrase・Unit・Alignment・Voiceと素材宣言のIDを既存のCore概要のID索引に加える。Windows Rust 1.85.1で単体15件とTypeScript生成候補ZIPの統合1件が通過した。次は歌詞内部のリンクとNote・Trackへの参照を解決する。

## 2026-11-29 — Rust SDKのScore主要IDとメロディートラック参照

固定5.4のCore ID規則とPython SDKのSong参照検査に合わせ、Track・Clip・Note・Sound Slot・Section間のID衝突を拒否する。主メロディーとメロディー一覧のTrack照合、一覧内重複、主メロディーの一覧所属も検査し、概要として返す。Windows Rust 1.85.1で単体15件とTypeScript生成候補ZIPの統合1件が通過。次は歌詞文書参照と、概要に含まれない他のCore ID領域を検査する。

## 2026-11-29 — Rust SDKのクリップ表示とノートID照合

Score概要でクリップの任意の表示名と有効状態を返す。固定5.4の `docs/COMPLETE_MANUAL.md` にあるCore IDの規則に従い、読取対象のクリップIDおよびノートIDをそれぞれScore全体で照合する。Windows Rust 1.85.1で単体15件とTypeScript生成候補ZIPの統合1件が通過した。他の種類のIDを含む文書全体の検査は次工程。

## 2026-11-29 — Rust SDKのScoreノート概要

5.4と6.0候補のScore概要で、ノートのクリップ相対位置、絶対位置、長さ、音高またはSound Slot、ベロシティ、有効状態を取得する。クリップ開始前のノートも絶対位置が非負なら扱う。Sound Slot宣言を索引化し、未解決のノート参照は診断を返す。Windows Rust 1.85.1で単体15件とTypeScript生成候補ZIPの統合試験1件が通過した。次はクリップの表示名と有効状態、およびノートIDの意味検査。ノート編集とScore全体の適合性検証は別工程。

## 2026-11-29 — Rust SDKのScore概要に拍子とSectionを追加

C++参照用概要の対応項目に合わせ、拍子列、拍グループ、Section、任意の楽曲長と小節原点を取得する。拍子の時刻・分母・拍グループ合計とSectionのID・区間を検査する。Windows Rust 1.85.1で単体15件とTypeScript生成候補ZIPの統合試験1件が通過した。次は個々のノートの読取とSound Slot参照の照合。

## 2026-11-29 — Rust SDKの参照用Score概要

Studio連携のC++参照用概要を参照し、5.4と6.0候補の単体Scoreおよび検証済みOSTFPから、題名、PPQ、テンポ列、トラック、クリップ区間、ノート件数を取得する。候補ZIP経路ではManifestとScoreの版も照合する。Windows Rust 1.85.1で単体15件とTypeScript生成候補ZIPの統合試験1件が通過した。拍子、Section、ノート内容と参照整合性の検査は次工程。

## 2026-11-29 — Rust SDKのPrepared Session演奏位置API

Python SDKのPrepared Session検証結果に合わせ、検証済みVisitを演奏順に返す `candidate_prepared_route` を追加した。各Visitの開始ソースティック、累積演奏ティック、長さと、スナップショットの基準Visitの配列位置を返す。Windows Rust 1.85.1で単体14件と、ソース順と演奏順が異なるTypeScript生成候補ZIPの統合試験1件が通過した。次はRustのScore読取・意味検証の対応表を精査し、Studio利用の優先順位に沿って範囲を広げる。

## 2026-11-29 — Rust SDKのPrepared Session有限演奏プラン検証

Python SDKの `_ordered_finite_visits` と `_visit_source_ranges` を参照し、Visit IDと連続するordinal、明示区間またはSection参照、Visit内の区間重複、累積演奏ティックの上限を照合する。Sectionは必要時に1回索引化する。Windows Rust 1.85.1で単体14件とTypeScript SDK生成候補ZIPの統合1件が通過した。Section経路と上限超過は単体で確認した。演奏位置の公開APIとScore全体の意味検証は残る。

## 2026-11-29 — Rust SDKのPrepared Session参加者とトラック割当

Prepared Session候補の参加者表を5.4継承ScoreのトラックIDと照合する。参加者表がある場合はセッション権限者の在籍、参加者IDの一意性、規定の種別、参加者内の割当重複と未定義トラックを検査する。Windows Rust 1.85.1で単体14件とTypeScript SDK生成ZIPの統合試験1件が通過した。統合試験には実際のトラック割当を含めた。次は有限演奏プランのVisit順序、区間参照、演奏ティックの検証。

## 2026-11-29 — TypeScript生成候補ZIPとRust SDKの相互運用

TypeScript SDKの作成・添付・移行APIを通して、Prepared Distributed SessionとGeneration・Reproducibility両方のPackage Evidenceを持つ候補ZIPを生成した。TypeScript候補Readerで検査し、Rustで原本ZIPの完全保持、3役割の存在、Score・Visit参照、証拠の対象Manifestを確認した。Windows Rust 1.85.1で単体13件と相互運用試験1件が通過した。Rustでの参加者割当と演奏経路の意味検証は残る。

## 2026-11-29 — Rust SDKのPackage Evidence数値照合

候補ManifestとPackage Evidenceのsubjectを構造比較し、数値は二進浮動小数点に丸めず10進値として照合する。正規化後の指数が符号付き64ビットの範囲を超える非ゼロ値は、同じ数値トークンの場合のみ一致する。Windows Rust 1.85.1で単体13件と共有統合1件が通過した。ZIP統合試験ではManifestの整数素材長と証拠側の小数表記が一致し、古いsubjectは従来どおり拒否した。次は既存SDK生成のPrepared SessionおよびPackage Evidence候補ZIPとの相互運用試験。

## 2026-11-29 — Rust SDKの候補Package Evidence対象照合

候補仕様とPythonの `_package_evidence.py` に従い、両証拠文書の記述子を除いたManifestを、GenerationとReproducibilityの `subject` と照合する。証拠のID・種類・版とReproducibilityの `assertion` も検査する。JSONオブジェクトのキー順は無視するが、数値の表記は現段階で一致を要求する。Windows Rust 1.85.1で単体12件と共有統合2件が通過し、証拠文書自体のハッシュが有効でも古い対象を拒否した。次は数値照合の差分解消と、SDKが生成した証拠・Prepared Sessionの候補ZIP試験。

## 2026-11-29 — Rust SDKのPrepared Distributed Session参照検査

`spec/6.0/native-session-snapshot.draft-1.schema.json` の候補系列とPython候補Readerを参照し、Prepared Distributed Session 0.1.0のScore完全バイト識別、文書ID・リビジョンID、有限の演奏プランとVisitの一意な参照を検査する。Windows Rust 1.85.1で単体12件と統合2件が通過。スナップショット試験は単体で、候補ZIPでのスナップショット照合、参加者表・演奏経路の意味検証は未実施。次はPackage Evidenceのアクティブ主体照合。

## 2026-11-29 — Rust SDKの候補Production Sessionピン検証

`spec/6.0/NATIVE_MIGRATION_DRAFT.md` の完全バイト束縛に従い、候補のScore照合APIで `productionSha256` も検査する。文書順に依存せず、参照先の欠落やJSONとして等価でもバイトが変わった文書を拒否する。Windows Rust 1.85.1で単体11件と統合2件が通過した。既存のStudio向け `portable-dsp.candidate.ostfp` でScoreとProductionのピンを照合した。次はPrepared Distributed SessionとPackage Evidenceの参照検証。

## 2026-11-29 — Rust SDKの候補Manifest文書IDとScoreピン

Python候補Readerの文書記述子とScoreピンの制約に合わせ、候補Manifestで文書IDの書式・重複と `required` の型を検査する。Production Session、Expression、Portable DSPの本文からScoreの版、SHA-256、指定された文書ID・リビジョンIDを照合するAPIも追加した。Windows Rust 1.85.1で単体10件と共有試験2件が通過。Expressionの試験で素材束縛が有効でもScoreピンが不一致なら拒否することを確認した。次はProductionへの追加ピン、他の付属文書のScoreとの関連、実サンプルでの照合。

## 2026-11-29 — Rust SDKの6.0候補Manifest役割検査

`spec/6.0/DRAFT_SCHEMA_BUNDLE.md` とPython候補Readerに合わせ、OSTFP 2.0.0の束縛を読み取る際にアクティブな付属文書6役割の重複、役割ごとの系列・版、素材束縛の所有文書と種別を検査する。補足のDSP例は任意として扱う。固定5.4の経路は従来どおり。Windows Rust 1.85.1で単体10件と統合4件が通過した。次は候補付属文書の本文とScoreの結び付き、およびManifest文書ID等の検査。今回の検証は本文の意味適合性を含まない。

## 2026-11-29 — Rust SDKのManifest素材束縛一括照合

文書パス・素材種別・素材IDで束縛を索引化し、既存の個別照会と5.4 Reproducibilityの依存参照に共用した。新しい一括照合APIはManifestの明示束縛を同一文書・種別でまとめて本文の宣言と照合する。Windows Rust 1.85.1で単体9件と統合4件（固定5.4配布例6件を含む）が通過した。束縛されていない宣言や文書全体の意味検証は対象外。次は6.0候補のパッケージ読み取り時に必要なManifest意味検査を既存SDKと突き合わせる。

## 2026-11-29 — Rust SDKの共有依存と5.4 Expression素材束縛の検証

固定5.4のExpression 1.0.0およびReproducibility 1.0.0の素材宣言を使った共有フィクスチャを追加した。Expressionの埋め込み素材取得、二つの枝で共有する依存IDの重複排除と取得順、依存素材だけにあるSHA-256不一致の拒否を確認した。Windows Rust 1.85.1で単体9件と対象の共有フィクスチャ試験2件が通過した。試験用パッケージは限定した素材参照の検証用で、文書全体の適合性検証は未実施。次はManifest束縛の一括照合と参照索引の改善。

## 2026-11-29 — Rust SDKのReproducibility依存素材の一括参照

固定5.4 Reproducibility 1.0.0のリソース依存関係とOSTFP 1.4.0の素材束縛を使い、起点と推移的な依存素材の原本バイトをまとめて取得するAPIを追加した。取得順は起点を先頭とする宣言順の深さ優先とした。Windows Rust 1.85.1で単体9件と共有フィクスチャ試験3件が通過し、束縛欠落と循環を拒否した。現工程では実配布例の再実行と全文書の意味検証は未実施。次は5.4 Expressionの素材束縛付き例と依存共有ケースの検証。

## 2026-11-29 — Rust SDKの固定5.4配布例での素材参照検証

固定5.4 ZIPの `examples/` に含まれる6つのOSTFP原本で、原本バイト保持とManifestのメンバー照合を検証した。`09-reproducibility.ostfp` の2件、`10-generative-portable-project.ostfp` のGeneration・Production Session・Portable DSPの4件は、対応するメンバーと同一のバイトを取得できた。`03-musical-expression.ostfp` で束縛がない照会は空の結果を返した。この配布例にはExpression素材の束縛がないため、5.4 Expressionの束縛付きケースは別途必要。Windows Rust 1.85.1の単体9件と、NodeをDeflateバックエンドにした配布例試験1件が通過した。次は依存素材を含む一括参照。
