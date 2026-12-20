<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-030.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-030.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-030.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-030.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)


[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[記録一覧](PROGRESS.md) · 2901–3000

## WAVと処理設定をプレビューと照合して書き出す

プレビューで入力WAVと処理設定のSHA-256を取得し、書き出し時に照合できるようにした。Windowsで、ブロック長の変更は許可し、入力WAVや設定の変更は拒否することを確認した。処理中に入力が更新された場合も、出力先にファイルを作らずに停止する。

[Portable DSPの使用例](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

## WAVを書き出す前に処理後の最大値を確認

先読み補償を含む処理チェーンを読み取り専用で実行し、書き出しと同じPCM丸めと上限でチャンネルごとの最大値を返す。WindowsでPCM16・PCM24のレポートが書き出しと一致し、MCPではシェルフ対応の異なる3つのライブラリで確認した。

[Portable DSPの使用例](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

## WAV処理チェーンで低域と高域を調整

低域・高域シェルフをローパスとリミッターの間に追加した。WindowsではPCM24の結果が、異なるブロック長でもインターリーブ処理の参照WAVとバイト単位で一致した。MCPは読み込んだライブラリに応じて両方、低域のみ、またはシェルフ項目なしを表示する。

[Portable DSPの使用例](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

## SDK 0.14.0を正式公開

同じコミットのWindows・Ubuntu・macOSの配布検証を完了し、npm、Python wheel、ソースZIP、検証報告、SHA-256一覧を公開した。5点をGitHub Releasesから再取得し、公開前のバイト列と照合した。規格はOSTF 6.0.0。

[公開照合記録](../../../releases/receipts/SDK-0.14.0.json) · [GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.14.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48730977824)

## SDK 0.14.0の公開判定

低域・高域シェルフと配布互換性検査をSDK 0.14.0の対象にする。規格版はOSTF 6.0.0。公開前には候補コミット自身のWindows・Ubuntu・macOSの配布検証と成果物のハッシュ照合が必要。SDK 1.0の安定API宣言と独立DAWでの相互運用は次期の作業とする。

## 高域シェルフを追加

低域シェルフと同じバイクワッドで高域を増減できるようにした。C++、C ABI 1、Python、WAVの書き出しとローカルMCPから利用できる。保存したOSTFPの係数は既存のシリアルレンダーで再生できる。

## 低域シェルフをWAVとOSTFPで利用

Portable DSPの低域シェルフをPCM WAVの書き出しとMCPの試聴用測定に追加した。プレビューの入力と設定を照合して書き出せる。係数を保存したOSTFPでは、ネイティブ、Python、TypeScriptのレンダー結果を比較した。

## 低域シェルフの係数設計を追加

Portable DSPの既存バイクワッドで低域を増減できるよう、C++、C ABI 1、Pythonの呼び出し例に低域シェルフの係数設計を追加した。配布CIのC ABI照合は、旧クライアントの差し替えに加え公開シンボルと機能IDを3環境で追跡する。

## 安定化候補のAPIを操作単位で照合

各操作のTypeScript宣言とPythonの呼び出し形式を、公開版と候補版の配布物から記録する。ルートと機能別入口を確認し、差分を操作名に結び付ける。集約時には対応範囲表と照合し、対象操作やAPI名が欠けている記録を拒否する。

## 3環境の最低バージョン検証を配布CIへ追加

配布CIでWindows・Ubuntu・macOSそれぞれのnpmとwheelを、Node.js 22.0.0とPython 3.11.0で再実行する手順を追加した。集約では安定化候補9項目のログ、MusicXMLの結果、実行環境と配布物のSHA-256を照合する。

## Windowsの最低対応バージョン候補で9項目を照合

公開SDK 0.13.2のnpmとwheelを受領記録に照合し、Windows x64のNode.js 22.0.0とPython 3.11.0で安定化候補の9項目を確認した。MusicXMLの冒頭テンポと反復の結果は公開時のUbuntu成果物とバイト単位で一致した。macOS・Linuxと1.0候補自身の検証は別途行う。

## TypeScriptの公開関数が参照する型も照合

SDK 0.13.2の公開npm・wheelを互換性検査の基準に切り替えた。TypeScriptの公開関数が参照する引数・戻り値の型もたどるため、関数の宣言行が同じでも、参照先の型が変わった入口と公開名を特定できる。

## SDK 0.13.2を正式公開

Windows・Ubuntu・macOSのCIを通過した同じコミットをタグ付けし、npm、Python wheel、ソースZIP、検証結果、SHA-256一覧を公開した。GitHubから5点を再取得し、公開前の成果物とサイズおよびSHA-256が一致することを確認した。規格はOSTF 6.0.0。

[公開照合記録](../../../releases/receipts/SDK-0.13.2.json) · [GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.2) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48720276989)

## SDK 0.13.2の公開範囲

SDK 0.13.2はOSTF 6.0.0の保守版候補です。公開版0.13.1との互換性検査を強化し、OSTF Toolsの取引ログをトレースと保存済みOSTFPに照合する手順を収録します。Windows・Ubuntu・macOSの配布試験と、対象コミットに結び付く配布物の照合を正式公開前に行います。

## 実VST3の参照ホストが取引ログを採取

公開SDK 0.13.1を導入し、実VST3の提案を受けるWindows参照ホストから取引ログを採取した。編集・保存と再読込を別プロセスで行い、8件の取引イベント、11段階のProject Sync、7件のOSTFPを照合した。拒否時の保存リビジョンだけを変えたログは取り込み時に拒否した。

## 独立DAWのProject Sync取引ログを照合

Project Sync検査に、ホスト自身の取引ログをトレースとOSTFPに照合する任意の手順を追加した。保存・Undo・Redo・再読込と拒否時の改訂、提案の結果、保存バイトのハッシュを8件のイベントで確認する。模擬ログによる取り込み・再照合と不一致の拒否を含む15件の回帰試験が通過した。独立DAWでの採取は残っている。

## 公開ソースでPortable DSPのWindows C ABIを照合

SDK 0.13.1の公開ソースからMSVCとLLVM-MinGWでWindows x64のDLLを作成した。0.13.0向けのC実行ファイルを両DLLに差し替えても出力が一致し、C ABI 1の64関数と35の機能IDを取得できた。MSVCでは外部C・C++の導入例とDebugのヒープ検証も通過した。

## Windowsの下限に近いランタイムで安定化候補を実行

SDK 0.13.1の公開npm・wheelを照合し、WindowsのNode.js 22.0.0とPython 3.11.9で、安定化候補の9操作に対応する試験を実行した。MusicXMLの冒頭テンポと反復の検証結果は公開時のCI成果物とバイト単位で一致した。

## SDK 1.0の安定化候補を操作単位で記録

正式版0.13.1を基準に9つの操作について、公開名、対象形式、配布検証の参照先を対応表に記録した。8つの機能別入口の検査に候補の公開名を組み込み、隔離導入したnpm・wheelで確認した。候補にはCore・OSTFP読取、変換と検証、限定したDSP・PCM処理、オフラインフレーズ生成を含む。

## TypeScriptの型差分を公開名と入口で特定

配布物の型宣言ファイル全体の照合に加えて、各入口から公開される名前と、その名前が参照する宣言を対応付けた。変更のある名前には前後のSHA-256を記録する。型宣言だけでgeneratePhraseの引数を狭めた試験用コピーから、ルートとGenerationの両入口で同じ変更を検出した。

## Pythonの引数省略時の互換性を確認

音声Compのライブ選択で使う省略用の内部値を、公開wheelと候補側それぞれのモジュール内で同一性により確認した。138件のメソッドシグネチャのうち比較できた既定値は14件となった。既定値を別のオブジェクトとNoneに置き換えた入力を拒否し、公開wheelで重み付き選択の引数省略と明示的なNoneの結果を確認した。

## Python公開クラスのメソッド互換性を検証

SDK 0.13.1の公開wheelと隔離導入した同じ版を照合し、ルートと機能別の公開経路でメソッドのシグネチャ138件を確認した。定数で照合できる既定値8件を比較し、自動比較ができない既定値6件はレポートに記録した。

## SDK 0.13.1を互換性検証の基準に更新

公開済みのnpmとwheelを隔離した場所で展開し、配布記録のSHA-256に照合して公開APIを再試験した。機能別を含む30組の公開名、66件の型宣言、Pythonの8グループの呼び出し、SQLiteの引き継ぎと復旧を確認した。検証レポートの集約で欠落を拒否することを7例で確認した。更新後の配布CIは未実行。

## SDK 0.13.1を正式公開

Windows・Ubuntu・macOSのCIを通過した同じコミットをタグ付けし、npm、Python wheel、ソースZIP、検証結果、SHA-256一覧を公開した。GitHubから5点を再取得し、公開前の成果物とサイズおよびSHA-256が一致することを確認した。規格はOSTF 6.0.0。

[公開照合記録](../../../releases/receipts/SDK-0.13.1.json) · [GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.1) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48710068136)

## SDK 0.13.1の公開範囲

OSTF 6.0.0を維持し、配布と互換性の検証を強化したSDK 0.13.1を公開候補とする。正式タグに進む条件は、候補コミット自身のWindows・Ubuntu・macOS配布試験と、同じコミットに結び付く配布物の照合。独立DAWの相互運用と1.0の安定API範囲は次期の作業に残す。

## 累積変更を分離したソースツリーで検証

配布用ソースを展開し、未コミットの変更54ファイルを重ねた作業用ツリーで4言語の資料を検証した。作業中の未追跡草案は元の場所に保持した。資料636ページ、ローカルリンク89,683件、図195点と公開API索引が通過し、配布ワークフローの静的検査にも合格した。

## OSTF Tools検証スクリプトの改行を環境間で統一

Windowsの作業ツリーに残っていた検証スクリプトのCRLFを、公開コミットと同じLFに戻した。参照ホスト2本のGit属性もLFに固定し、改行変換を有効にしたWindowsで展開しても3ファイルがコミットとバイト単位で一致することを確認した。macOSのAUv3とAUv3・CLAPの証拠は、作業ツリーのチェッカーでも再照合を通過した。

## 公開時のmacOS AUv3・CLAP保存記録をWindowsで再照合

SDK 0.13.0の公開コミットで取得したmacOSのCI成果物2件を取得し、GitHubのSHA-256と照合した。公開ソースZIPのチェッカーを使い、AUv3ペアとAUv3・CLAP混在のOSTFPを各8件、AUv3の直接保存レポートを1件確認した。macOSで観測されたPCM・Undo・デバイスの状態保持を、Windowsでオフライン再検証した。

## 公開SDKでVST3とCLAPの混在保存を照合

公開SDK 0.13.0のnpmとwheelを使い、Windowsの参照ホストでVST3とCLAPの両デバイスを同じOSTFPに保存した。8件のOSTFPを取り出し、編集したデバイスの状態だけが変わること、再起動後に両方のPCMが一致すること、古い編集案の拒否とUndoを確認した。出力ファイルと両プラグインの識別情報はオフラインでも照合した。

## Node.js 22.13.1とPython 3.11.9で実VST3の同期を照合

公開SDK 0.13.0を使い、Windowsの参照ホストでSQLiteを使うProject Syncの11段階をNode.js 22.13.1とPython 3.11.9でも確認した。Node.js 24.19.0とPython 3.12.14の記録に対し、OSTFP 7件、VST3の記録3件、同期トレースがすべてバイト単位で一致した。

## 更新したProject Sync検査を実VST3で再実行

公開SDK 0.13.0を隔離導入し、Windowsの参照ホストと同じVST3試験用プラグインでProject Syncの11段階を再実行した。保存・再読込・Undo・Redoと拒否時のOSTFP計7件、VST3の記述子・要求・提案が前回の結果とバイト単位で一致した。更新したチェッカーでオフライン再照合も通過した。

## Project Syncの実ホスト検査で取引ログの更新を確認

DAWの実行ファイルと取引ログを指定してProject Syncを実行した場合、空のログや実行前と同じログは証拠として受け付けない。取り込みとオフライン照合では保存済みログの内容と識別情報を確認する。Windows上でモックによる回帰試験14件が通過した。独立DAWでの実測は引き続き別途必要。

## 検証済み配布物で草案・候補スキーマの工程を実行

Windowsの一括配布検査で使ったnpmとwheelのハッシュを照合し、同じ導入先で草案・候補スキーマの追加検査を実行した。公開レイアウトの18スキーマをコンパイルし、再生成結果と過去のWindows検証のカタログが一致した。Core・OSTFPでタイトルと副題の編集、再読込、対象外の変更の拒否を確認した。

## Windowsの配布検査を再実行し、レポートを照合

子プロセスの上限をCIと同じ600秒にしてnpmとwheelを再ビルドし、前回時間切れになったCLIを含めて配布検査を完了した。生成されたレポートとアーカイブ、機能宣言、ライセンス、MusicXML・Lite・SQLiteの記録を照合した。この実行では草案・候補スキーマの追加検査を指定しておらず、作業ツリーも未コミットのため正式候補としては扱わない。

## Python wheelの生成時刻をソースコミットに揃える

Windowsで作り直したwheelを比較すると、82ファイルの内容は一致し、差分はZIP内の時刻だけだった。コミット時刻を指定した2回のビルドはバイト単位で一致したため、配布CIでも同じ設定を使う。

## Conversion APIの配布検査をSDK対応表と連動

Core・OSTFPからLiteへの変換レポートAPIを、SDK対応表に記載された名前で両言語の機能別入口に照合する。MusicXMLの冒頭テンポ機能IDも同じ対応表から取得し、導入済みSDKの機能宣言と照合する。公開0.13.0ではLite変換の7例で結果・候補・診断が両言語の契約を満たした。

## 展開したソースZIPから資料と曲サンプルを検証

展開したソースZIPだけで5.4の参照資料を復元し、4言語の閲覧資料636ページと89,615件のローカルリンクを照合した。固定5.4の曲サンプル13件と6.0のCore・OSTFPの組も通過した。生成したファイル索引のリンクを全収録ファイルと照合する検査を追加し、リンク欠落と誤った行き先を拒否した。

## 規格とSDKのソースZIPを全ファイル照合

配布CIで、ソースZIPのSHA-256と受領記録、収録ファイルすべてのチェックサム、規格とSDKの版、ソースコミットを照合するようにした。Windowsでdevelopの同じコミットから2回生成したZIPはバイト単位で一致し、各2,913件の収録ファイルを検証した。欠落したチェックサム、改変した本文、不一致の版とコミットを持つ試験用アーカイブは拒否した。

## 配布互換性とC ABIの比較基準を統一

npm・wheelの互換性検査、Portable DSPのC ABI再試験、配布結果の集約が同じSDK 0.13.0の公開記録を参照するようにした。公開タグと記録のコミットが一致し、Gitと公開ZIPのPortable DSP 179ファイルは95件がバイト一致、84件が改行だけの差だった。ワークフローの静的検査は通過した。

## Portable DSPのABI再試験結果をCI成果物に追加

SDK 0.13.0のC実行ファイルで共有ライブラリを差し替える検査から、実行ファイルと新旧ライブラリのSHA-256、実行結果をJSONとして保存する。Linux、Windows、macOSの各ジョブで取得できるようにした。Windowsで同一バイトのDLLを使った保存手順と、ワークフローの静的検査が通過した。更新後のGitHub Actionsは未実行。

## Portable DSPのDebug・Release導入を検証

公開SDK 0.13.0のソースZIPからPortable DSPを取り出し、Windows MSVCでDebugとReleaseを検証した。同じ場所に順に導入すると両構成のCMake設定が最後に導入したライブラリを指すことを、導入ファイルのハッシュで確認した。構成別に導入すると、各C++サンプル23件とC ABIサンプル1件が通過した。導入手順を4言語に追記した。

## npm配布物のTypeScript型宣言66件を照合

公開SDK 0.13.0とWindowsのローカル配布物では、改行を揃えると型宣言66ファイルすべてが一致した。フレーズ生成APIの引数を数値から文字列に変えた試験用コピーでは、公開名と既存の利用例が通過した一方、互換性レポートに変更ファイルが記録された。

## 配布CIの集約で互換性試験の結果を確認

互換性レポートを配布CIで取り込む際に、公開APIの保持、TypeScriptの利用例、SQLiteの双方向引き継ぎと中断復旧の結果を確認する。候補のコミットと配布物のハッシュがそろっていても、必要な試験結果が欠けたレポートは拒否する。

## JSONの全項目図を4言語で再生成して照合

現行6.0、固定5.4参照、草案から全項目図を再生成した。4言語それぞれの70図を含む584ファイルが、改行を揃えた上で掲載版とすべて一致した。図の索引は19系列と7つの登録済み入口を掲載している。 [JSON全項目図](../../../images/schema-diagrams/ja/README.md)

## 公開版とローカル配布物でフレーズ生成を照合

公開SDK 0.13.0とWindowsで作成したローカル配布物を使い、JavaScriptとPythonで4/4・3/4のOSTFPにオフライン生成候補を採用して再読込した。拍子ごとに4つの出力がバイト単位で一致した。主旋律・ベース・ドラムのノート数、既存ルーティングと素材の保持、ManifestとProduction Sessionのハッシュ更新を確認した。

## ローカルの配布検査を一通り実行

Windowsで現在の作業ツリーからnpmとwheelを作り直し、隔離導入後のCLI、機能別API、スキーマ適合、CoreとOSTFPの往復を確認した。通知ファイルを含む成果物の再照合と公開SDK 0.13.0との互換性検査も通過した。作業ツリーに未コミットの変更があるため、正式候補のコミットを指定した検査ではこの記録を拒否した。 [配布検証の手順](RELEASE_POLICY.ja.md)

同じ配布物をNode.js 22.0.0とPython 3.11.9で検証した。機能別APIを読めることを確認し、MusicXMLの冒頭テンポと反復取り込みの結果が配布記録とバイト単位で一致した。

## 配布物のライセンスと第三者通知を照合

公開SDK 0.13.0のnpmとwheelに含まれる5件のライセンス・通知をソースと照合した。Portable DSPのライセンスは公開ソースZIPとローカルの導入先で確認した。第三者通知を削除したnpm、Unicodeの通知を改変したwheel、通知のハッシュを変えた検証記録は拒否された。 [ライセンスの適用範囲](../LICENSE-POLICY.md)

## 変換APIの初回収録版と機能宣言を照合

MusicXML取り込みとLite変換レポートの初回収録版がSDK 0.13.0であることを公開配布物で照合した。MusicXMLの冒頭テンポは両SDKの機能宣言にあり、反復取り込みはPythonの公開APIと実行記録にある。対応表に記録し、機能別入口の配布検査を通過した。 [SDK対応範囲](../../../../sdk/SCOPE.json)

## 公開SDKとの互換性比較を配布CIに追加

Ubuntuの配布CIに、公開SDK 0.13.0のnpm・wheelを取得してハッシュを照合し、候補版の導入先と比較する工程を追加した。WindowsでCI指定のNode.jsとPythonを使い、言語・入口ごとの公開範囲30項目と機能別TypeScript利用例を確認した。更新したUbuntuジョブは未実行。 [公開APIの互換性検査](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

互換性レポートに候補コミットとnpm・wheelのSHA-256を記録し、配布結果の集約時にも照合する。導入先のPythonファイルを1件改変した試験では、API比較を始める前に拒否した。

SDK 0.13.0公開時の3環境の記録で、更新した集約検査をローカルで再実行した。従来のコマンドで公開レポートを完全に再現し、新しい検査では互換性レポートを取り込んだ。wheelのSHA-256を改変したコピーは拒否された。

## Portable DSPの配布CIにSDK 0.13.0のC ABI比較を追加

Windows x64で公開SDK 0.13.0にリンクしたC実行ファイルを使い、ローカルで再ビルドしたDLLへの差し替え後も出力が一致した。同じバイト列のDLLを使う場合も、実行結果と同一性を記録できる。変更後のGitHub Actionsでの実行は今後の工程。 [Portable DSPの検証手順](../sdk/portable-dsp/README.md)

## Python公開APIの既定値を照合

SDK 0.12.0の公開wheelと0.13.0の導入先を比較し、ルートの既定値240件が維持されていることを確認した。0.13.0の自己照合では261件を確認し、関数など自動比較の対象外の9件を結果に記録した。名前と省略可否を保ったまま数値の既定値を変えた試験用コピーは拒否された。 [公開APIの互換性検査](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## TypeScriptの機能別入口を使う利用側コードを検証

公開SDK 0.13.0を使い、MusicXMLの冒頭テンポ108.125をCoreに反映し、Project Syncで更新を取得してOSTFPを検証する利用例を型検査・実行した。公開名を残したまま変換関数に必須引数を追加した試験用コピーは、型検査で拒否された。 [公開APIの互換性検査](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## Portable DSPの公開版どうしでC ABIを照合

SDK 0.12.0と0.13.0の公開タグからWindows x64用DLLをビルドした。旧版の48公開関数と5公開構造体の宣言を照合し、0.12.0でリンクしたC実行ファイルがDLLを0.13.0に差し替えても同じ結果を出すことを確認した。機能IDを列挙する関数は0.13.0で利用でき、両版のABI番号は1だった。 [C ABI差し替え検査](../sdk/portable-dsp/README.md)

## SDK 0.13.0の公開配布物でProject Syncを検証

公開npmとwheelをWindowsに隔離導入し、参照ホストとネイティブVST3の試験モジュールで11段階と7件のOSTFPを照合した。保存・再読込・Undo・Redoと、開き直す前の接続から届く要求の拒否を確認した。独立DAWでの実行には、そのDAW自身の編集と保存を記録できるアダプターが必要になる。 [Project Syncの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## SDK 0.13.0の機能別APIを互換性検証に追加

公開npmの10入口と公開wheelの8機能別モジュールを照合した。Pythonのルートに残した公開名をCoreの機能別入口から削除したコピーと、公開npmの導入先を改変したコピーは拒否された。0.12.0を基準とした従来の検査も通過した。 [公開APIの互換性検査](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## SDK 0.13.0の正式公開

Windows・Ubuntu・macOSでnpmとwheelをビルドし、隔離環境で導入した。公開した5ファイルを再取得し、サイズとSHA-256を照合した。規格はOSTF 6.0.0を維持した。 [公開結果](../../../releases/receipts/SDK-0.13.0.json) · [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48688019471)

## SDK 0.13.0の正式公開に向けた候補を整理

公開済みOSTF 6.0を基準に、機能別API、限定したMusicXML変換、Project Sync、Portable DSPの現行範囲をSDK 0.13.0の対象にする。互換性と同一コミットの配布を確認してから公開する。 [SDK 0.13.0リリースノート](releases/SDK-0.13.0.md)

## MusicXMLの下限試験を配布アーカイブと照合

MusicXMLの試験前に、インストール済みSDKのファイルをnpmとwheelの元の内容に照合する。変換結果に影響しないファイルを差し替えた場合も拒否する。 [SDK配布の検証手順](RELEASE_POLICY.ja.md)

## 不正な通知を拒否してProject Syncの更新を続ける

読み取り待ちに不正な通知が届いた場合、両SDKが共通の診断を返す。保留中の購読IDと改訂は維持され、正しい応答でビューを更新できる。 [Project Syncの実行例](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

## 不正な読み取り範囲をOSTF Toolsの共通診断で拒否

購読の読み取り範囲にオブジェクトや配列を渡した場合、PythonでもJavaScriptと同じ診断を返す。既存の購読と編集権限を使ってスケールを追加し、Undoで原本に戻せることを確認した。 [Project Syncの実行例](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

## OSTF Toolsの初期接続を記録して再検証

参照ホストがToolに提示した操作と、Toolが応答したID・対応操作・設定スキーマを、単体CoreとOSTFPの編集試験に残す。再検証では記録のハッシュと接続内容を照合する。 [DAW相互運用の検証手順](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

## JavaScriptの機能別APIを実行時に照合

インストールしたnpmをアプリと同じ入口から読み込み、ソースで公開している実行時APIがそろうことを確認する。8グループ66件が一致し、型宣言を保ったままCoreの実行時エクスポートだけを削除したコピーは拒否された。 [機能別APIの配布検査](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

## Pythonの機能別APIをソースとwheelで照合

Pythonの機能別入口について、wheelの全公開名をソースと照合する。正常なwheelで8グループ138件が一致し、Coreの公開名一覧から `package_score` を抜いたコピーは拒否された。 [機能別APIの配布検査](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

TypeScriptにも同じ照合を追加した。正常なnpmで130件が一致し、Renderingの型専用エクスポートを削除したコピーは拒否された。

## 機能別APIの型宣言を配布検査で照合

インストール済みnpmの機能別入口がルートと同じ宣言を参照することを、型専用エクスポートも含めて確認する。正常な配布物で8グループ130件を照合し、Renderingの型を別の定義に差し替えたコピーを拒否した。 [機能別APIの配布検査](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

## Portable DSPのC ABIで先読みより短い入力を検証

先読みが3フレームで入力が1フレームのとき、処理と残りの出力の先頭を合わせて3フレーム除くと、リミッターを通した1フレームが得られる。チャンネル別と交互配置のバッファーを切り替えながら、インストール済みのWindows向けライブラリで確認した。 [C ABIのリミッター](../sdk/portable-dsp/README.md)

## Reproducibilityの依存先IDの診断を統一

固定5.4 OSTFPの構造検査で、依存先の文字列IDが重複すれば配列の位置を、文字列以外の値があればその要素の位置を報告する。JavaScriptとPythonで同じ診断になるようにした。 [Validatorの契約](../sdk/API_REFERENCE.md)

## 6.0 OSTFPのスコア検証にメンバーパスを追加

6.0 OSTFPのスコアで声部参照などに問題がある場合、JSON Pointerに加えて、Manifestが指す実際のメンバーパスを返す。 [Validatorの契約](../sdk/API_REFERENCE.md)

## MusicXMLの反復記号と括弧の省略を報告

反復記号の装飾や1番・2番括弧の表示文字などを取り込めない場合は、元のパート・小節・小節線上の位置を報告する。単体CoreとOSTFPの両方で、明示的に省略を許可した場合だけ再生順を含む部分変換を返す。 [反復取り込みの使用例](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

## MusicXMLのテンポ記号で省略される書式を報告

冒頭テンポの取り込みで、テンポ記号の括弧や書体などを持ち込めない場合は記号の位置を報告する。既定では候補を返さず、省略を明示的に許可するとテンポ値と基本の記号を含む部分変換を返す。 [MusicXML取り込みの使用例](../examples/sdk/musicxml-playback/README.md)

## SQLiteの確定直後にプロセスが終了した場合を検証

インストール済みのnpmとwheelを使い、SQLiteでイベントを確定したプロセスが応答前に終了しても、もう一方の言語で再読込できることを確認した。同じイベントを再送しても、改訂番号と保存バイト列は変わらなかった。 [配布監査の手順](RELEASE_POLICY.ja.md)

## C++・Rustプレビューの試験記録を3環境で照合

ネイティブ読取の集約で、Linux・macOS・Windowsの成果物について、採取OSとコミット、ログとバイナリのSHA-256、試験件数を再照合する手順を追加した。 [ネイティブ読取の検証手順](RELEASE_POLICY.ja.md#native-reader-matrix)

## WindowsのMusicXML下限試験を配布報告と照合

配布CIの集約で、Windowsの下限試験が記録したNode.jsとPythonの版、2種類のMusicXML検証結果、元の配布報告のSHA-256を照合するようにした。 [配布監査の手順](RELEASE_POLICY.ja.md)

## 配布用C++とRustで単体スコアの読み取りを検証

Windowsで、SDKの外に分けたC++とRustの利用側プロジェクトから、単体スコアの分数サンプル位置と録音素材のSHA-256を確認した。C++はインストール済みCMakeパッケージ、Rustは新しく作成したcrateを使用した。配布CIにも同じ検査を追加した。 [C++の利用手順](../sdk/cpp/README.md#use-the-installed-c-reader) · [Rustの利用手順](../sdk/rust/README.md)

## SDKの対応下限でMusicXMLとSQLiteを検証

インストール済みSDKでNode.js 22.0.0とPython 3.11.9を使用し、MusicXMLの検証結果が配布試験と一致することを確認した。Windowsの配布CIに同じ比較を追加した。SQLiteの保存競合と再読込はNode.js 22.13.1で確認した。 [配布物の検証手順](../sdk/README.md#隔離した配布物の検証)

## MusicXMLの公開範囲と配布APIを照合

開発中のMusicXML取り込みを操作と言語ごとに対応範囲へ記録した。配布SDKのConversion入口から必要な関数を取得できることを確認し、SDK 0.12.0の公開済み配布物との互換性を再検証した。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md)

## 保存したCLAPサイドチェーンを配布SDKで再現

WindowsのMSVC版とLLVM-MinGW版で保存したサイドチェーンのカーブを互いに再読込し、LinuxとmacOSで保存した例もLLVM-MinGW版で照合した。ネイティブ状態の復元を確認してからレンダー要求を送り、状態が破損している場合はレンダーに進まない。 [保存・再読込の手順](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

## インストール済みPortable DSPでCLAPを検証

WindowsのLLVM-MinGWで、インストール済みのPortable DSPを使ってCLAPをビルドした。テスト時の検索パスをWindowsのシステムディレクトリに限定して、参照ホストと独立バリデーターを実行した。CLAP音源とC ABIのステレオ出力はPCM16とPCM24の両方で一致した。 [CLAPのビルド手順](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

## Windowsの異なるコンパイラ間でPortable DSPのC ABIを照合

MSVCでリンクした既存のCアプリと、LLVM-MinGWでリンクしたCアプリの両方で、異なるコンパイラで作ったDLLに交換しても同じ出力を得た。検証時だけ元のインポート名でDLLを配置し、両方のファイル名を記録する。 [C ABIの検証手順](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

## VST3とCLAPの状態を配布SDKで照合

配布版のwheelでVST3とCLAPのゲインを順に編集し、保存・再起動・Undo後のPCMを照合した。配布版npmでも8件のOSTFPを開き、操作対象でないプラグインの状態とUndoで戻した状態を確認した。 [チェックポイントの検証手順](../examples/sdk/tools-editing/README.md#verify-vst3-clap-checkpoints)

## 配布SDKでVST3の保存と再読込を検証

VST3の保存・再読込の比較試験で、親プロセスと書き込み・再読込ワーカーが同じ配布SDKを使うようにした。参照ホストのProject Syncでは11段階と7つのOSTFPを採取し、オフラインで再照合した。 [VST3の検証手順](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

## SDK配布報告でMusicXMLの反復試験を確認

現行の配布報告を照合するときは、MusicXMLの冒頭テンポと反復取り込みの試験記録を両方確認する。通常の照合では、過去の報告を当時の記録に従って検証できる。

## OSTFPの反復取り込みをPython Conversion APIで公開

小節の対応と変更するメンバーを確認してから、OSTFPの保存候補を作成できる。録音付きのOSTFPでは、各Visitで参照するWAVの範囲も確認できる。 [OSTFPの反復取り込みAPI](../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## OSTFPの反復取り込みをPython SDKの内部に移設

パッケージの検証、録音の範囲確認、反復候補の生成をPythonパッケージに収録した。反復とテンポの参考CLIが同じ処理を使う。

## OSTFPの反復候補を承認済みの入力から作る

OSTFPの参考実装で、プレビュー後に変わったアーカイブを読み込む前に拒否し、承認内容にJSONで表せない値があれば診断を返す。再適用で変更がなければ元のアーカイブと同じバイト列を返す。

## MusicXMLの反復をPythonのConversion APIから取り込む

小節対応を明示して、MusicXMLの反復を既存の単体Coreに取り込むプレビューと候補生成をwheelに収録した。既存の公開APIと参考コマンドを維持し、別のアプリから呼べるPythonの入口を追加した。 [反復取り込みAPI](../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

## MusicXMLの反復を録音付きOSTFPでプレビュー

PCM WAVを持つプロジェクトで、反復の各Visitが参照する音声フレームと素材の終端を確認できる。保存候補の作成時に同じプレビューを要求し、WAVのバイト列を保持する。 [録音付きの反復取り込み](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

## MusicXMLの反復候補をnpmとwheelで照合

Pythonのwheelから作ったCoreとOSTFPの候補をnpmのSDKで開き、8回のVisitで鳴るノートの順序とWAVの保持を確認する。プレビュー後に小節対応が変わると、単体CoreとOSTFPの両方で同じ診断を返す。 [MusicXMLの反復を取り込む手順](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

## MusicXMLの冒頭テンポと同じ位置にある強弱・ペダルの省略を報告

冒頭テンポと同じsound要素にある再生の強弱やペダル指示を診断に記録する。厳密変換は候補を作らず、省略を許可した場合は元の位置を報告してテンポの候補を返す。 [MusicXMLの変換手順](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

## RustのCargoアーカイブを外部アプリから利用

Cargoアーカイブだけでテストできるように、APIグループの試験用スコアをクレートに同梱した。外部のCargoプロジェクトから曲名とトラック名を読む手順を配布検証に追加した。 [Rust SDKの外部利用手順](../sdk/rust/README.md#use-the-crate-from-a-separate-application)

## インストールしたC++ SDKを外部プロジェクトから利用

Windowsで、別の場所に移したC++ SDKを外部のCMakeプロジェクトから使い、無圧縮とDeflateのOSTFPを読み込んだ。ZIP検査だけの構成も動作した。配布検証は外部サンプルの実行ログと実行ファイルを保存する。 [C++ SDKの導入手順](../sdk/cpp/README.md#use-the-installed-c-reader)

## OSTF Toolsの起動・編集記録を配布検証の集約ジョブで照合

3つのランナーから取り込む記録に採取OSを追加した。集約ジョブで終了応答、保存、Undo、競合後の再起動を再照合する。 [配布検証の手順](RELEASE_POLICY.ja.md)

## 外部ホスト検証にOSTF Toolsの終了応答を追加

単体CoreとOSTFPの両方で、正常応答後の編集とUndo、応答IDの不一致や拒否時の保存状態を検証できる。ツールが受け取った要求と用意した応答を保存し、ホストを起動せずに再照合する。 [起動・編集の検証手順](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

## OSTF Toolsの接続終了を2つの参考ホストで確認

JavaScriptとPythonの参考ホストは、ツールが終了応答への対応を宣言した場合、応答と正常終了を確認してから編集案をプレビューや適用に渡す。Windowsの14テストでは従来のEOFによる終了も通り、終了応答の不一致、拒否、期限切れではスコア、SQLiteの保存状態、Undoが変化しなかった。第三者DAWと他のOSでは未検証。 [参考ホストの動作](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

## Portable DSPのRelease DLLでブロック処理時間を測定

Windowsの独立したCプログラムから、FIR、オートメーション付きサイドチェーン圧縮、先読みリミッターを連続して呼び出した。48 kHzと256フレームの3回の測定では、20,000ブロックあたりの中央値が43.5〜44.9 µs、p99が138.0〜148.2 µsだった。5.333 msのブロック周期を超えた回数は各回で1、0、0回だった。 [C ABIの測定手順](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

## Portable DSPのDLLをまたぐメモリー確保を検証

WindowsのDebugビルドを使い、C APIから呼ぶディレイ、ゲインランプ、FIR、サイドチェーン圧縮、先読みリミッターの処理と末尾の取り出しを測定した。ディレイの準備と破棄でCRTの確保・解放を観測でき、準備済みの処理中は観測件数がゼロだった。 [C ABIの測定手順](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

## Portable DSPのCハンドルを並行処理で検証

Windowsに導入したC ABIから、長さの異なる3つのディレイを別スレッドで処理した。インターリーブとチャンネル別バッファーを交互に渡しても、各ハンドルは固有の履歴を維持した。以前のABI 1にリンクした2本のCプログラムでも、新しいDLLで出力が一致した。 [Portable DSPの使い方](../sdk/portable-dsp/README.md)

## MusicXML変換結果を配布監査に保存

冒頭テンポ変換の結果を配布物の検証記録に保存し、Windows、Ubuntu、macOSの3環境で同一の結果を照合できるようにした。ローカルで模擬した3環境では、結果の欠落と改変を検出した。 [配布の照合手順](RELEASE_POLICY.ja.md)

## 冒頭テンポ変更後の録音クリップの出力を検証

SDK参照ホストが保存した5段階のOSTFPから、各2本のWAVを読み出した。別リポジトリのDAWのオフライン再生処理で分離出力し、48 kHzの全10本を元のサンプルと照合した。100 BPMに変更すると、録音の開始は24,000から28,800フレーム、オーバーダブは36,000から43,200フレームに移った。素材の読み出し位置と末尾の無音も一致した。 [録音クリップの検証手順](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

## 保存済みの再生テンポを使うMusicXML取り込みを検証

有効なCore 6.0の108.125 BPMをそのまま使い、付点四分音符90の速度記号を追加した。npmとwheelの出力はバイト単位で一致し、この入力と4件の出力が公開Coreスキーマに適合した。 [冒頭テンポの検証手順](../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

別リポジトリのWindows DAWで、単体CoreとOSTFPを開き、6つのノートのベロシティを変えて別ファイルに保存した。再読込すると両方のスコアは一致し、再生タイムラインと速度記号は編集前の内容を保持した。

同じDAWのオフライン再生エンジンで、ノートオンごとに短いパルスを出す試験音源を使った。48 kHzでは108.125 BPMの四分音符1拍後に26,636フレーム目で鳴り、速度記号を同じにして再生テンポだけを120 BPMに変えると24,000フレーム目で鳴った。速度記号の追加前後とDAWの再保存前後で、各組のPCMが一致した。実機の音声出力と通常の音源を使う再生は未検証。

## ConversionからOSTFPのスコアを取り出す

TypeScriptとPythonの機能別入口で既存のスコア抽出を公開した。素材を含むサンプルで、元のOSTFPと抽出したスコアのバイト列、除外した同梱ファイルの一覧を照合した。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)
