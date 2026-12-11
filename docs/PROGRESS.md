# 開発引き継ぎ記録

[![English](images/nav/lang-en.svg)](read/en/docs/PROGRESS.md) [![日本語](images/nav/lang-ja.svg)](read/ja/docs/PROGRESS.md) [![Español](images/nav/lang-es.svg)](read/es/docs/PROGRESS.md) [![简体中文](images/nav/lang-zh.svg)](read/zh/docs/PROGRESS.md)

## SDK 1.0.0を正式公開

同じコミットのWindows・Ubuntu・macOSで配布と最小ランタイムの9操作を検証した。Portable DSPのC ABIを照合し、公開したnpm、Python wheel、ソースZIP、検証報告、SHA-256一覧を再取得して一致を確認した。OSTF規格は6.0.0。

[公開照合記録](releases/receipts/SDK-1.0.0.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.0.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48756368171)

## SDK 1.0.0の正式公開候補を作成

Windowsの隔離環境でnpmとwheelの配布試験を通過した。公開済みSDK 0.15.0と比較し、安定化対象の既存APIに差分がなく、TypeScriptのOSTFP反復API 2件が追加されていることを確認した。正式公開には候補コミット自身の3環境の検証が必要。

[公開判定と配布手順](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

## OSTFPの反復APIをSDK 1.0の安定化候補に追加

公開SDK 0.15.0を基準に、TypeScriptのOSTFP反復API 2件を追加として照合した。Windowsでは最小ランタイムで9操作を再実行し、静的ルーティングと録音レビューの候補ZIPがPythonと一致した。

[安定化候補の対応表](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

## SDK 0.15.0を互換性検証の基準に採用

公開npmとwheelを受領記録のハッシュで照合した。単体Coreの反復取り込みを安定化候補に加え、９操作のTypeScript 16項目とPython 18項目に宣言や呼び出し形式の差分がないことを確認した。Windowsでは最小ランタイムでMusicXMLの変換を再実行し、Portable DSPのCクライアントを候補DLLと照合した。

[SDK 0.15.0公開照合記録](releases/receipts/SDK-0.15.0.json)

## OSTFPの反復プレビューで録音のフレームを確認

TypeScriptとJavaScriptでネイティブPCM WAVEの区間をレビューできるようにした。共通例では、各Visitのソースフレーム、素材のSHA-256、候補ZIPがPythonと一致した。変更したレビューを拒否し、既存プランの再利用ではZIP原本を返すことを確認した。

[録音レビュー付きの取り込み例](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

## TypeScriptとJavaScriptでOSTFPにMusicXMLの反復を取り込む

静的なProductionルーティングを持つOSTFPの反復プレビューと保存候補が、隔離導入したnpmとPython wheelでバイト単位まで一致した。素材を保持し、古いアーカイブや小節対応、変更されたプレビューを拒否することを確認した。録音レビューは引き続きPythonで扱う。ホスト上のCIは未実行。

[OSTFPへの取り込み例](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

## SDK 0.15.0を正式公開

同じコミットのWindows・Ubuntu・macOSの配布検証を完了し、npm、Python wheel、ソースZIP、検証報告、SHA-256一覧を公開した。5点をGitHub Releasesから再取得し、公開前のバイト列と照合した。規格はOSTF 6.0.0。

[公開照合記録](releases/receipts/SDK-0.15.0.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.15.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48741472230)

## SDK 0.15.0の公開判定

SDK 0.15.0の対象は、単体CoreへのMusicXML有限反復の取り込みと、Portable DSPのWAV処理例です。規格はOSTF 6.0.0。SDK 0.14.0を基準に、候補コミットの配布物と動作をWindows・Ubuntu・macOSで照合します。

## TypeScriptとJavaScriptで単体CoreにMusicXMLの反復を取り込む

MusicXMLの有限反復を、小節対応で既存のCore 6.0.0の再生順に落とし込む。TypeScriptとJavaScriptのConversionにプレビューと保存候補のAPIを追加し、Pythonの既存例とプレビューおよび候補バイトが一致した。整理済みの安定化候補９操作の範囲は維持した。

[小節対応と使用例](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

## SDK 1.0に向けて配布物と最低ランタイムを照合

ローカルで作成したSDK 0.14.0のnpmとwheelをWindows上のNode.js 22.0.0・Python 3.11.0で再確認し、９操作が通過した。ソースZIPの検証にはSDK対応表・npmロックファイル・パッケージの版の照合を追加した。正式候補は候補自身のコミットと３環境で検証する。

[SDK 1.0候補の公開判定](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

## SDK 1.0の安定化候補を言語別の対応表に掲載

安定化候補９操作の入力条件とTypeScript／JavaScript・Pythonの公開APIを対応表に記載した。４言語版にある32件のAPIリンクと操作を機械可読の対応範囲と照合する。公開SDK 0.14.0で確認した内容と、1.0候補の配布物で再確認する条件を記載した。

[SDK 1.0の安定化候補一覧](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

## 安定API候補の差分を配布検証で確認

TypeScriptの公開宣言やPythonの呼び出し形式が変わった場合に、操作・公開名・変更前後のハッシュ・互換性の根拠を照合する。SDK 0.14.0の公開検証記録と開発中の比較レポートは差分なしで通過した。試験では未確認・重複・古い差分の記録を拒否した。

## SDK 0.14.0を互換性検証の基準に採用

公開SDK 0.14.0のnpm・wheelを受領記録と照合し、Windowsで再ビルドした配布物と比較した。安定化候補9項目のTypeScript宣言とPython呼び出し形式は一致した。公開ソースからビルドしたCクライアントも、作業中のABI 1ライブラリに差し替えて同じ結果になった。

[SDK 0.14.0の公開検証報告](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.14.0/SDK-0.14.0-verification.json)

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

[公開照合記録](releases/receipts/SDK-0.14.0.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.14.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48730977824)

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

[公開照合記録](releases/receipts/SDK-0.13.2.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.2) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48720276989)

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

[公開照合記録](releases/receipts/SDK-0.13.1.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.1) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48710068136)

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

現行6.0、固定5.4参照、草案から全項目図を再生成した。4言語それぞれの70図を含む584ファイルが、改行を揃えた上で掲載版とすべて一致した。図の索引は19系列と7つの登録済み入口を掲載している。 [JSON全項目図](images/schema-diagrams/ja/README.md)

## 公開版とローカル配布物でフレーズ生成を照合

公開SDK 0.13.0とWindowsで作成したローカル配布物を使い、JavaScriptとPythonで4/4・3/4のOSTFPにオフライン生成候補を採用して再読込した。拍子ごとに4つの出力がバイト単位で一致した。主旋律・ベース・ドラムのノート数、既存ルーティングと素材の保持、ManifestとProduction Sessionのハッシュ更新を確認した。

## ローカルの配布検査を一通り実行

Windowsで現在の作業ツリーからnpmとwheelを作り直し、隔離導入後のCLI、機能別API、スキーマ適合、CoreとOSTFPの往復を確認した。通知ファイルを含む成果物の再照合と公開SDK 0.13.0との互換性検査も通過した。作業ツリーに未コミットの変更があるため、正式候補のコミットを指定した検査ではこの記録を拒否した。 [配布検証の手順](RELEASE_POLICY.ja.md)

同じ配布物をNode.js 22.0.0とPython 3.11.9で検証した。機能別APIを読めることを確認し、MusicXMLの冒頭テンポと反復取り込みの結果が配布記録とバイト単位で一致した。

## 配布物のライセンスと第三者通知を照合

公開SDK 0.13.0のnpmとwheelに含まれる5件のライセンス・通知をソースと照合した。Portable DSPのライセンスは公開ソースZIPとローカルの導入先で確認した。第三者通知を削除したnpm、Unicodeの通知を改変したwheel、通知のハッシュを変えた検証記録は拒否された。 [ライセンスの適用範囲](../LICENSE-POLICY.md)

## 変換APIの初回収録版と機能宣言を照合

MusicXML取り込みとLite変換レポートの初回収録版がSDK 0.13.0であることを公開配布物で照合した。MusicXMLの冒頭テンポは両SDKの機能宣言にあり、反復取り込みはPythonの公開APIと実行記録にある。対応表に記録し、機能別入口の配布検査を通過した。 [SDK対応範囲](../sdk/SCOPE.json)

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

Windows・Ubuntu・macOSでnpmとwheelをビルドし、隔離環境で導入した。公開した5ファイルを再取得し、サイズとSHA-256を照合した。規格はOSTF 6.0.0を維持した。 [公開結果](releases/receipts/SDK-0.13.0.json) · [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48688019471)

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

## AAXを操作対象から外し、保存済みデータを保持することを検証

候補npmとwheelで、既存のAAXデバイス情報と状態を読み取れ、同じファイルのVST3状態を更新してもAAX側と素材を保持できることを確認した。AAXを直接更新する要求は両版で拒否した。 [プラグイン状態のAPI](../sdk/API_REFERENCE.md#replace-saved-plug-in-state)

## 候補npmとwheelで実VST3のProject SyncとUndoを確認

インストール済みの候補SDKを使い、実VST3の提案から編集・保存・Undo・Redo・再読込までの11段階と、書き出した7つのOSTFPを照合した。保存後に別プロセスで開き直し、古い提案や購読が影響しないことも確認した。 [Project Syncの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## 別リポジトリのDAWで実VST3から編集済みコピーを保存

Windowsの既存DAWビルドで、ノート分割・スケール提案と範囲指定のベロシティ編集を実行した。Core 5.4と6.0の単体スコアとOSTFPを使った16ケースで、保存済みコピーを開き直し、元ファイルと変更対象外の同梱ファイルを照合した。

## DAWの実行ファイルと操作ログを検証報告に記録

OSTF Toolsの起動検証で、DAWの実行ファイルと操作ログのSHA-256を一緒に保存し、後から照合できるようにした。 [外部ツールの検証手順](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

## SQLite保存の応答前に終了した場合の復旧を検証

正式版と候補版のnpm・wheelを交差させた4通りで、保存確定後に書き込みプロセスを終了させた。別のSDKで保存済みOSTFPを開き、保持した識別情報から保存記録を確認できた。 [正式配布との照合](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## npmとwheelの間でOSTFPとSQLiteの保存記録を引き継ぐ

正式版と候補版を交差させた4通りで、編集済みOSTFPを再読込し、保存記録を照合して元のバイト列に戻した。Python側は工程ごとに別プロセスで実行した。 [正式配布との照合](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## 正式版と候補版の間でSQLiteの保存を引き継ぐ

編集済みOSTFPとその保存記録を、正式版と候補版の両方向で再接続して確認した。古い改訂への書き込みは拒否され、元のOSTFPを新しい改訂として復元できた。 [正式配布との照合](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## 正式版と候補版でOSTFPの編集と再読込を検証

同じTypeScriptコードでOSTFPのノートのベロシティを80から96に変更し、開き直して確認した。元のアーカイブを保持し、変更前の識別情報やベロシティを使った再編集は両方のSDKが拒否した。 [正式配布との照合](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## 正式版と候補版で既存のTypeScriptコードを検証

公開npmルートを使う同じコードを、正式版0.12.0とWindowsの候補版で型検査・実行した。CoreとOSTFPの読取で音高69を取得し、OSTFPにまとめたスコアのバイト列も一致した。 [正式配布との照合](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## 正式版と候補版でPython APIの引数を照合する

公開名に加えて、位置引数の順序、キーワード名、引数の種類と省略可否を照合した。Windowsの候補wheelで正式版0.12.0の557件を確認し、試験用のコピーではキーワード名の変更と必須引数の追加を検出した。 [正式配布との照合](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

## Windowsの配布検査を通しで実行し成果物を照合

隔離したnpmとwheelで、機能別API、CLI、OSTF Tools、候補CoreとOSTFPの往復を確認した。公開用の18スキーマと規格本文の配置を再生成し、配布報告書・パッケージ・検証ログも照合した。実行元は変更を含むローカルの作業ツリー。 [配布検証の手順](RELEASE_POLICY.ja.md)

## WindowsでRustとPortable DSPの公開入口を検証

Rustの通常試験、機能別API、候補OSTFPの読取で計34件を確認した。Portable DSPをC ABI付きでビルドし、インストール先から独立したC++とCのサンプルを実行した。Cライブラリーの公開シンボル64件と機能ID35件も照合した。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md)

## 録音付きスコアの移行をConversion APIから呼ぶ

TypeScriptとPythonのConversionから、録音素材と単体Core 5.4を渡してCore 6.0へ移行できる。既存のルート入口と同じ関数を使い、録音の相対パスとバイト列を保持する。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)

## OSTF Toolsの起動記録に使用したSDKを残す

参照ホストが読み込んだSDKのモードと、配布物を使った場合の名前・版・内容のSHA-256を記録する。Windowsでnpmとwheelを使った26ケースを収録し、再照合した。 [外部ツールの検証手順](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

## 配布SDKでOSTF Toolsの発見と外部起動を検証する

参照ホストから隔離インストールしたnpmとwheelを指定できるようにした。指定先が存在しない場合は起動前に失敗する。 [外部ツールの検証手順](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

## 保存の読み直しで改訂番号と照合したバイト列を結び付ける

TypeScriptとJavaScriptのチェックポイント復旧で、保存後に読み直した改訂とバイト列を一組として保持する。読み直しの応答がバイト照合中に再利用されても、別の改訂番号を成功として返さない。 [保存の照合](../sdk/API_REFERENCE.md#sqlite-save-receipts)

## SQLiteの保存と保存記録を同時に確定する

JavaScriptとPythonのSQLiteアダプターで、保存記録が消失した場合にチェックポイントの変更も取り消すようにした。保存済みの改訂と元のバイト列はそのまま読み出せる。 [SQLiteの保存記録](../sdk/API_REFERENCE.md#sqlite-save-receipts)

## Project Syncの照合で曖昧な観測値を拒否する

保存・再読込の検証器が、トレースや報告の重複JSONキー、数値に丸め誤差が出る入力、ノート位置として記録された真偽値を拒否する。保存済みの参照ホストのVST3記録を再照合した。 [Project Syncの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## Windowsでnpmとwheelの配布検査を完了する

隔離インストールした両SDKでCLI、OSTF Tools、変換・往復、候補スキーマを確認した。公開用の18スキーマを再生成し、配置の一致と配布報告の照合も完了した。今回の記録はローカルの開発状態に対応する。 [配布検証の手順](RELEASE_POLICY.ja.md)

## ノート分割とスケール追加で呼び出し時の変更案を保持する

TypeScriptとJavaScriptのCore・OSTFP編集で、保存開始後に呼び出し元が変更案のバッファーを再利用できるようにした。ノート分割の選択と新規ノートID、OSTFPのZIP上限、Coreの元データ照合も開始時の指定を保つ。 [編集API](../sdk/API_REFERENCE.md)

## ベロシティの一括編集とComp出力編集で呼び出し時の入力を保持する

Core・OSTFPの一括編集とComp出力編集にも入力の保持を適用した。呼び出し後に選択や変更案が変わっても元の編集を保存し、呼び出し時点で古いCore識別情報は拒否する。 [一括編集とComp出力編集](../sdk/API_REFERENCE.md)

## OSTFPのベロシティ編集は呼び出し時の変更案を保存する

TypeScriptとJavaScriptの単一Clip編集で、非同期処理を始める時点に対象・選択・ベロシティの値・ZIP上限を取り込む。処理中に呼び出し元が次の編集案を作っても、先に頼んだ編集の結果は変わらない。 [保存するAPI](../sdk/API_REFERENCE.md)

## 正式公開されたSDKの公開名を照合する

SDK 0.12.0の正式配布物とWindowsの開発ビルドを比較した。ルートとSQLite入口、JavaScriptの公開名311件、TypeScriptの宣言名467件、Pythonの公開名568件を維持している。SQLite入口の宣言は別に照合した。 [照合手順](../sdk/API_ARCHITECTURE.ja.md#正式配布の公開名を照合する)

## SDKの機能別入口と互換性を照合する

機能別APIの設計に、Studioの変換・出力・解析の移行条件と、変換結果・長時間ジョブの契約案を記録した。npmとwheelの配布検査は8つの入口すべてで主要な公開名とルートからの呼び出しとの同一性を確認する。 [機能別APIの設計](../sdk/API_ARCHITECTURE.ja.md)

## Portable DSPのWAVを宣言どおりの長さで確定する

PythonのWAV書き出しで、PCMの実バイト数を宣言したフレーム数と照合する。書き込み不足や余分なデータがあれば一時ファイルのまま破棄し、途中で作られた保存先も上書きしない。 [WAV書き出しの例](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

## Pythonから読み取り専用のチャンネル別音声を処理する

Portable DSPのPythonサンプルで、書き込み可能な出力を明示すると、読み取り専用のFloat32入力も使える。準備時のフレーム上限を確認してから入力をコピーし、書き込み可能なバッファーは借用する。 [チャンネル別バッファー](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

## MusicXMLの冒頭テンポ取り込みを機能照会に追加する

JavaScriptとPythonのImplementation Profileに同じofferを追加した。MusicXMLとCoreの対応版、Coreの上限、冒頭テンポだけを扱う範囲を照会できる。 [冒頭テンポのAPI](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## TypeScriptのConversion APIでMusicXMLの冒頭テンポを取り込む

プレビューと候補生成をルートとConversionグループに公開した。インストールしたnpmパッケージから型を読み込み、拒否と候補ありの結果を区別して扱えることを確認する。 [冒頭テンポのAPI](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## TypeScriptもMusicXMLの冒頭テンポをCore候補に反映する

同じXMLとCoreからTypeScriptとPythonが返すプレビュー、変換結果、候補バイトを照合する。既存BPMや速度記号の十進数がわずかに異なる場合は、競合として検出する。 [テンポ候補の照合手順](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

## TypeScriptがMusicXMLのバイト列から冒頭テンポを読む

Node.jsで元のXMLを読み、Python版とテンポ情報と省略箇所を照合する。不正なUTF-8、DTD、壊れたXML、上限を超えた入力を拒否する。 [冒頭テンポの照合手順](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

## TypeScriptでMusicXMLの冒頭テンポ情報を抽出する

解析済みXMLから、再生テンポ、表示用の速度記号、省略箇所を求める処理を追加した。付点の換算と長い十進数を整数の比で計算し、Pythonのプレビュー結果と照合する。 [冒頭テンポの照合手順](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

## PythonのConversion APIでMusicXMLの冒頭テンポを取り込む

プレビューで得た2つのSHA-256を使って、元XMLと編集前のCoreを照合する。候補と省略箇所を受け取ってから、アプリが保存するかを決める。 [冒頭テンポのAPI](../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## MusicXMLの冒頭テンポ処理をPython SDK内で共有する

MusicXMLの解析、取り込みのプレビュー、Core候補の生成をPythonパッケージに組み込んだ。参照コマンドは同じ処理を呼び、従来の入出力と診断を維持する。 [テンポ候補の参照例](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

## MusicXMLのテンポ候補を別のSDKで開く

配布検査でPythonの参照例が作る4件の変換結果をJavaScriptから照合する。候補のバイト列、元ファイルの識別情報、省略した要素の位置と、長い十進数表記が保たれることを確認する。 [テンポ候補を開く例](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

## MusicXMLのテンポ候補と省略の報告を照合する

参照例の変換結果は入力のMusicXML、編集前のCore、出力候補の識別情報を持つ。既定では報告された省略があると候補を返さず、明示的に許可されたときは省略箇所を添えて候補を返す。 [テンポ候補の参照例](../examples/sdk/musicxml-playback/README.md#generate-and-reopen-a-core-candidate)

## MusicXMLの冒頭テンポを取り込むときの診断

プレビューで、冒頭テンポと同じ方向指示にあるテキストや強弱記号の位置を報告する。元のMusicXMLをSHA-256で確認してからCoreの候補を生成する。 [テンポ取り込みの参照例](../examples/sdk/musicxml-playback/README.md#preview-an-import-into-an-existing-score)

## 機能別APIの入口を配布物から照合する

npmとwheelを隔離インストールし、既存の8グループから公開ルートと同じ値や関数を取得できるかを配布検査で照合する。Audio Processingは独立したPortable DSPの配布検査を使う。 [機能別公開API設計](../sdk/API_ARCHITECTURE.ja.md)

## Portable DSPの移設先からCとC++をビルドする

CMakeの配布検証で、ヘッダー、静的ライブラリ、DLLとインポートライブラリの参照先が指定したインストール先に収まることを確認する。Windowsで空白を含む独自のディレクトリ構成にインストールして移設し、CとC++の利用例をビルドした。 [Portable DSPのビルド手順](../sdk/portable-dsp/README.md#build-and-run)

## Portable DSPのチャンネル別バッファーの重複を検出する

C++のGain SmootherとDelayで、チャンネルに同じバッファーや範囲が重なるバッファーを指定した場合、音声やランプ・ディレイの状態を更新する前に拒否する。従来のC ABIでリンクした利用側プログラムも新しいDLLで実行できた。 [チャンネル別バッファー](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

## OSTFPの一覧取得と外部素材の照合をメタデータから独立させる

5.4系と6.0系のOSTFPで、一覧に使わないManifestメタデータに高精度の値があっても、保存済みの文書と素材の一覧を取得できる。外部素材は呼び出し元が渡したバイト列を宣言と照合し、元のOSTFPを保持する。 [ホスト向けAPI](../sdk/API_REFERENCE.md#ostfp-host-inventory)

## オーディオ範囲とVisitのCompを編集してもManifestの精度を保つ

Audio Regionのクロップ・移動とVisitごとのCompの指定・解除で、ProductionのSHA-256を更新し、Manifestのメタデータにある編集対象外の十進数を元の表記で保存する。TypeScriptとPythonが同じ候補OSTFPを生成することを照合する。 [オーディオ編集API](../sdk/API_REFERENCE.md#stage-a-native-audio-region-crop)

## OSTFPの曲名と副題を編集してもManifestの精度を保つ

TypeScriptとPythonで、候補OSTFPの曲名・副題を変更するとき、関係するSHA-256を更新し、Manifest中の編集対象外の十進数を元の表記のまま保存する。曲名の変更と副題の追加・削除を、隔離した配布SDKでも検証する。 [編集API](../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## MusicXMLの保存検証でJSONの値と型を照合する

保存したManifest、Core、Productionを比較するとき、数値の精度を保ち、真偽値が数値に置き換わった場合は拒否する。数値として等しい表記は引き続き受理する。 [再検証手順](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

## MusicXMLの再生報告にDAWのビルドと操作ログを記録する

MusicXMLから再生した結果の報告に、DAWの実行ファイルと操作ログのSHA-256、指定のソースコミットを記録できる。再検証では、採取時に指定した条件を照合してから、保存済みOSTFP、WAVと承認記録を確認する。 [再検証手順](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

## フリーズの受入報告にDAWのビルドと操作ログを記録する

DAWの実行ファイルと操作ログのSHA-256、指定のソースコミットを採取報告に記録できる。再検証で同じファイルとチェッカーを照合し、採取したOSTFPと音声も確認する。 [DAW出力の検証手順](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

## C++とRustのネイティブ読取記録を再照合する

ログと6本の実行ファイルを成果物として保存し、別の環境で試験件数、ファイルのSHA-256と記録したコミットを照合できる。Windowsの既存記録を再検証し、ログ、件数、実行ファイルの変更と、未コミットの作業ツリーから作った報告の候補版への紐づけを拒否することを確認した。 [配布検証の手順](RELEASE_POLICY.ja.md)

## 配布候補のCLI記録で移行と検証の結果を照合する

Windows・macOS・Linuxの成果物の再検証で、npmとwheelの移行結果とValidatorの診断記録を確認する。記録の一部を除いたログは、SHA-256を付け直しても検証器が拒否する。 [配布検証の手順](RELEASE_POLICY.ja.md)

Windowsで配布の一括検証を再実行し、隔離インストール、候補スキーマ、単体ScoreとOSTFPの往復を確認した。同じ配布物のハッシュ、パッケージ情報、記録した診断も再照合した。 [実行記録](../STATUS.json)

## 配布SDKでLite変換とOSTFP検証の境界を確かめる

5.4のスコアだけを入れたOSTFPと、6.0のOSTFPを作り、それぞれのValidatorで検査して原本バイトを照合する。Lite変換は5.4の例でノート位置と音程を保持し、6.0の入力や精度を保てないテンポ値にはSDKエラーを返す。これらの条件をnpmとwheelの配布検証に組み込んだ。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md)

## RustプレビューにCoreとValidationの入口を追加する

既存の公開宣言を機能別モジュールからも参照できる。Windowsで外部クレートとしてビルドし、時間計算、素材の照合、エラーが従来の公開型と互換であることを確認した。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md) · [RustのAPIと使用例](../sdk/reference/rust/README.md)

## フリーズ解除の保存検証で微小なセンドゲイン変更を検出する

Production SessionとManifestの数値を丸めずに比較する。数値として等しい表記を受理し、PCM比較では従来の許容差を使う。Windowsで採取チェッカー30件とProject Syncチェッカー13件を確認した。 [DAWの出力を検証する手順](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

## Project Syncの保存検証で微小なテンポ変更を検出する

ベロシティ編集以外の変更を調べるとき、Score・Production Session・Manifestの数値を十進数のまま照合する。同じ値の表記違いは受理し、浮動小数点への丸めで隠れていたテンポの変更も検出する。 [DAW向け検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## MusicXML再生の採取結果を保存済み報告と照合する

保存済みのDAW検証報告から、OSTFP、WAV、保存履歴、MusicXMLとタイミング承認の記録を再検証できる。保存内容や音声が等しくても、元の採取ファイルとバイト列が異なればJSON診断で対象を示す。 [MusicXMLの再検証手順](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#replay-capture-report)

## トラックフリーズの採取ファイルを保存済み報告と照合する

保存済み報告を指定して、フリーズ時のOSTFPとWAVを再検証できる。音声サンプルが同じでも、WAVのバイト列が変わった場合はハッシュ照合で検出する。 [DAWの出力を再検証する手順](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

## Project Syncの報告にDAWの実行ファイルとログを記録する

DAWから受け取った書き出しと同じ報告に、実行ファイルとトランザクションログのSHA-256を記録できる。WindowsのSDK参照ホストと実VST3で11段階と7件のOSTFPを採取し、書き出しの取り込みとオフライン照合を確認した。 [DAW向けの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## 公開済みValidatorの拒否結果を保つ

6.0 OSTFPの再現性リソースに循環や存在しない依存先がある場合、SDK 0.12.0と同じエラーコードと終了コードを返し、文書と参照の位置も報告する。インベントリーはパッケージを開けた後に出力する。 [診断例](../examples/sdk/validator-diagnostics.ja.md#edition-package-validation)

## 公開済みのOSTFP検査インターフェースを保つ

SDK 0.12.0の公開npmとwheelを照合し、OSTFP検査の既存型とコンストラクターに必須項目が増えていたことを確認した。TypeScriptでは読込結果の型に音声フレーム・サイドチェーンの操作を持たせ、Pythonでは読込時に操作を設定する。従来の型と位置引数は引き続き使える。 [公開API設計](../sdk/API_ARCHITECTURE.ja.md)

## 6.0 OSTFPのGeneration Contextで拒否の位置を返す

生成文書のアクティブID・Scoreの参照・スナップショットのリソースIDで中断した場合、TypeScriptとPythonのValidatorが同梱ファイル名とJSON Pointerを返す。束縛の欠落、破損したZIP、異なる音楽状態には参照位置付きの診断を返す。 [診断例](../examples/sdk/validator-diagnostics.ja.md#generation-context-validation)

## 6.0 OSTFPの依存関係の診断位置を返す

TypeScriptとPythonのValidation API・CLIが、Reproducibilityの循環を同梱文書のJSON Pointer付きで報告する。33件の循環を持つ入力で32件と上限通知が返ること、読込APIが従来どおり拒否すること、検査中断時の位置をCLIで取得できることをWindowsで確認した。 [診断例](../examples/sdk/validator-diagnostics.ja.md#edition-package-validation)

## C++・Rustのネイティブ試験結果を個別に記録

ネイティブCIに、共通ケース数、Rustの試験件数、実行ファイルとログのハッシュを保存する処理を追加した。配布パッケージと独立DAWの検証は、それぞれ既存の記録で追跡する。

## C++とRustで同じOSTF入力を検証

WindowsでC++とRustをビルドし、両方で素材参照54件と音声フレーム位置74件を照合した。RustのCIに、ZIP32とZIP64、Manifestの素材束縛、5.4のDeflate例などを使う10件の試験をまとめて組み込んだ。

## 機能別APIの隔離インストールを照合

Windowsでnpmとwheelを作り直し、8つの機能別入口が公開ルートと同じ実体を参照することを確認した。CI指定のNode.jsとPythonでも、インストール済みの生成テストが両方とも通過した。

## DAWが出力したProject Syncの記録を直接検証

DAW側の試験で保存したトレース、OSTFP、VST3の要求と応答を、アダプターを起動せず検証できるようにした。取り込み後の報告には出力ファイルのハッシュを記録し、同じファイルを再検証できる。 [DAW向けの再現手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## OSTF Toolsのネイティブ提案を保存結果と照合

参照ホストが受信したVST3の記述子、編集要求、提案の原文を保存し、確定したノート編集と照合できるようにした。状態付きVST3を用いたWindowsの参照試験で、保存・再読込・Undoと拒否時の保存状態を検証した。 [DAW向けの再現手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## CLAPの再生記録と実行バイナリを照合

CLAPサイドチェーンの参照試験が使ったホスト実行ファイルとプラグインを保存し、保存・再読込の記録にある長さとSHA-256を照合する。比較結果には、バイナリ照合、再読込の要求、PCMの差を個別に記録する。

## サイドチェーン計測に実行時のバイナリを保存

サイドチェーンの計測に使った共有ライブラリとWAV検査ツールを証拠に含め、記録済みの長さとSHA-256を照合するようにした。別のライブラリによる再レンダーは引き続き個別に記録する。

## Portable DSPの旧Cクライアントで状態付き処理を検証

サイドチェーンのカーブ処理が加わる前のCクライアントを再ビルドし、旧DLLと現在のDLLで同じ実行ファイルを動かした。Windowsでディレイ、フィルター、サイドチェーン、先読みリミッターなどのクライアント内の検査が通過した。 [差し替え検証の手順](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

## Audio Analysisの機能別入口

既存のWAV比較とPCM監査を、TypeScriptとPythonのAudio Analysis入口にまとめた。PCM16とPCM24の2フレームを比較し、両方の隔離インストールでPCM24の最小刻み1つ分の振幅差が一致した。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md#audio-analysis-entry-points)

## Generationの機能別入口

和声・メロディー・ベース・リズム・フレーズの既存APIを、TypeScriptとPythonのGeneration入口にまとめた。両方の隔離インストールで3拍子のフレーズを生成し、採用結果のノート数を照合した。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md#generation-entry-points)

## Renderingの機能別入口

直列DSPグラフをPCMへレンダーする既存関数を、TypeScriptとPythonのRendering入口から呼べるようにした。隔離インストールした両SDKのFIR例は3フレームの出力が一致した。 [機能別API設計](../sdk/API_ARCHITECTURE.ja.md#rendering-entry-points)

## ToolsとPluginの機能別入口

Toolsには操作の合意、編集のプレビュー、同期をまとめた。Pluginからは、ホストが提示したパラメーター情報を読み、型・権限・改訂に従って変更案を検査できる。隔離インストールしたnpm・wheelで既存の参照試験を実行した。 [各入口と実行例](../sdk/API_ARCHITECTURE.ja.md#tools-plugin-entry-points)

## WindowsのSDK配布とTools参照ホストを再検証

ローカルのnpm・wheelで配布検証とCore・OSTFPの往復試験が通過した。公開レイアウトの18スキーマをコンパイルし、再生成したカタログと配布物の識別情報も照合した。別の試験では、ToolsのPython・JavaScript参照ホストで発見からUndoまでの26ケースを実行し、保存した証拠を再検証した。

## Windowsで旧C ABIの実行ファイルを再検証

Portable DSPをインストールし、独立したCのサンプルとC++の25試験を実行した。旧ABI 1でリンクした同じ実行ファイルに現在のDLLを読み込ませ、旧DLLと出力が一致することを確認した。 [ABI差し替えの手順](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

## Coreの機能別入口

単体スコアとOSTFPを開き、同梱文書の元バイトやノートなどの区間を読む操作を、Coreのインポート先から呼べるようにした。5.4と6.0で使える操作の違いを示し、6.0のプロジェクトから最初のノートを読む例を追加した。 [Coreの対応範囲](../sdk/API_ARCHITECTURE.ja.md#core-entry-points)

## 6.0 OSTFPの検査をSDKから呼ぶ

6.0のパッケージ検査をValidation APIに追加し、CLIと共有した。テイク参照、Generation Context、Reproducibilityの検査結果から、同梱文書名とJSON Pointerを確認できる。 [診断の例](../examples/sdk/validator-diagnostics.ja.md)

## WindowsでC++パッケージ読取を照合

Windowsの候補CIにも共通のC++読取試験を組み込んだ。ローカルのMSVCビルドではStoredとDeflateの照合、参照やダイジェストの不一致の拒否、素材参照54件と音声フレーム位置74件を確認した。GitHub Actionsでは固定したzlibをソースからビルドする構成で、実行結果は未確認。 [zlib 1.3.2](https://github.com/madler/zlib/releases/tag/v1.3.2)

## CoreとOSTFPのValidation入口

TypeScriptとPythonの機能別入口から、既存の8つの検査を呼べるようにした。Coreのテイク選択では6.0の参照切れをJSON Pointerで確認できる。OSTFPの段階検査は5.4向けで、6.0のOSTFPは既存のCLIから検査できる。 [対応する版と検査範囲](../sdk/API_ARCHITECTURE.ja.md#validation-entry-points)

## Lite変換の機能別入口

[機能別API設計](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)にLite変換の入口と結果の使い方を追加した。Windowsの隔離インストールで従来と同じ関数を参照することと、Core・OSTFPからLiteへの7ケースを確認した。次はValidationの候補操作について、検査の範囲と診断位置を照合する。

## 4言語で同じCoreの音声フレーム計算を照合

Core 5.4と6.0の共通ケースを、TypeScript、Python、C++、Rustの試験経路に追加した。テンポ変更をまたぐ分数、半フレームの丸め、64ビットの分子・分母の上限と安全な整数位置の上限を、それぞれのAPI契約に従って照合した。

## SDK 1.0候補の検証範囲を整理

公開APIの設計資料に、9グループの実行記録と安定化に必要な追加検証を記載した。CoreのSource Tickを音声フレームに変換する試験を配布ジョブへ追加し、Windowsで隔離インストール済みのnpmとwheelに対して、5.4の非ゼロ位置、6.0のテンポ変更をまたぐ分数と丸めを照合した。

## SDK候補の3環境の配布記録を一括で照合

Ubuntu、macOS、Windowsの候補配布を個別に再検証し、ソースコミット、SDKとランタイムの版、機能宣言、公開スキーマの識別を比較する集約ジョブを追加した。ローカルでは合成した環境記録を使い、不足や内容の不一致を拒否できることを確認した。

## Lite変換の実行記録を配布成果物に含める

隔離インストールしたnpmとwheelのLite変換7ケースを配布レポートに結び付けた。成果物検証器は、保存した2言語の結果とリポジトリ内の入力を照合し、候補の内容と識別情報、失敗時の診断位置を確認する。

## OSTFPからLiteへの変換を共通の結果で扱う

OSTFPからLiteへの変換も完全変換・部分変換・拒否を同じ結果型で扱えるようにした。拒否時の報告をManifestと内部スコアのパスで区別し、成功時と同じ入力アーカイブの識別情報を確認する検証を追加した。

## CoreからLiteへの変換を共通の結果で扱う

単体CoreからLiteへの変換で、完全変換・部分変換・拒否を既存報告付きで受け取るAPIをTypeScriptとPythonに追加した。部分変換で省略するSong項目は呼び出し側が明示する。出力の数値表記は言語間で異なり得るため、変換後のデータと診断を比較し、ダイジェストは各言語が返した出力バイト列と照合する。次はOSTFPからLiteへの変換で同じ結果契約を使えるかを確認する。

## SDK 1.0に向けた機能別API設計

公開SDKとStudio内の変換処理を照合し、機能別の責務、変換の損失報告、公開名を維持する移行順を整理した。SDKの図解リファレンスから設計を読める。次の工程は既存Lite変換を使って損失報告を両言語で比較する。変更はローカル。

## MusicXMLの繰り返し候補をOSTFPに追加

単体Core向けの反復候補をOSTFPにも適用した。Scoreとルーティング専用Productionのダイジェストを更新し、束縛済みWAVを原本のバイト列で保持する。承認後に別の保存が起きた場合、変更対象一覧の改変、未宣言メンバーを拒否する。WindowsでMusicXMLの102テストが通過した。変更はローカル。

## MusicXMLの繰り返しを既存Coreに追加する候補を作成

単体Coreを対象に、MusicXMLの各小節をNotation小節IDとCoreセクションIDで照合し、時間範囲が一致した場合にVisitの追加案を返す。承認したプレビューと3つの元入力を照合してから、既存スコアの内容を保った候補を生成する。Windowsで、前奏を含むスコアへの追加、既存プランの再利用、再生順とtick、入力の変更や小節範囲の不一致の拒否を検証した。変更はローカル。

## MusicXMLの小節をCore Visitのtick範囲に変換

MusicXMLの参照ツールにPPQを指定し、小節の開始tickと長さから順序付きCore Visit候補を作れるようにした。和音、装飾音、複数声部、途中の小節からのdivisions変更を検証した。パートごとに長さが異なる場合や整数tickで表せない小節は診断する。繰り返される小節が同じ元tickを指し、ノートの再生位置だけが進むことを既存SDKで照合した。変更はローカル。

## MusicXMLの繰り返しから小節の再生順を取得

MusicXML 4.0の参照ツールに、明示された繰り返し1組と第1・第2括弧から有限の小節順を取得する処理を追加した。複数小節の括弧と前後の小節を検証し、複数パートで指示が一致しない場合や未対応のジャンプを拒否した。公開済みのサンプルは原本を維持し、検証用のコピーから括弧内の再生回数指定を除いた。得られた小節順でCoreのVisitを組み、ノートの再生位置を照合した。変更はローカル。

## JSONパイプの切断後に残った編集要求を止める

OSTF ToolsのJSONパイプで、切断を検知していても受信済みの要求や承認中の要求でパラメーターが変わる問題を修正した。要求の処理前と書き込み直前に接続を確認する。確定後に切断した場合は変更が残り、新しい接続は旧接続の処理結果やUndoを利用できない。Windowsで模擬パラメーターと実VST3・CLAPの参考ホストを検証した。変更はローカル。

## 異常終了したOSTF Toolの提案を保存前に止める

Windowsで、ツールが完全な提案を返した後に異常終了すると、参考ホストが編集の適用とUndoを行った後で接続失敗を返すことを再現した。JavaScriptとPythonの参考ホストを修正し、ツールの正常終了を確認してから提案をプレビューに渡す。応答前、応答の途中、完全な応答の直後の異常終了を検証し、単体スコア、保存済みOSTFPの改訂、Undo履歴が変わらないことを確認した。変更はローカル。

## Project Syncで拒否後の保存改訂を照合

WindowsのVST3参考ホストで、保存、Undo後の保存、Redo後の保存が別の保存改訂になり、古い提案、権限外の提案、再読込前の接続からの提案を拒否した後は改訂もOSTFPも変わらないことを確認した。実行時とオフラインで11段階と7つのOSTFPを照合した。保存先が付けた改訂を文字列として扱うため、SQLite以外のアダプターでも検証できる。独立DAWでの実行は今後の検証。変更はローカル。

## Project Syncで再読込前の編集接続を拒否

WindowsのVST3参考ホストで、プロジェクトを別プロセスで開き直し、新しい改訂1に対して、閉じたセッションで編集権限のあった接続から提案を送った。編集処理は呼ばれず、通知、読み取り、保存済みOSTFPの変更もなかった。11段階と7つのOSTFPを実行時とオフラインで照合した。独立DAWでの実行は今後の検証。変更はローカル。

## WindowsでRustとC++の読取プレビューを検証

Windows x64でRustの標準テスト22件と、TypeScriptで生成したOSTFPを読む相互運用テスト1件が通過した。RustとC++の両方で、区間時刻65件と単体スコアの素材参照54件を検証した。C++ではOSTFP内のDSP素材のハッシュを確認し、古いExpression参照を拒否した。RustのWindows試験を配布CIに追加した。変更はローカル。

## 配布報告のOSとCPUアーキテクチャを照合

配布報告にNode.jsとPythonの実行環境を記録する処理を追加した。ローカルでWindows x64の実行環境を採取し、保存済みの配布成果物を使って新しい照合を確認した。OSやCPUアーキテクチャの不一致、32ビットPython、記録の欠落を拒否した。LinuxとmacOSでは記録例の照合を試し、実機での配布試験は今後の検証。変更はローカル。

## 配布アーカイブの名前と版を隔離インストールの記録と照合

WindowsでSDK 0.12.0のnpmとwheelを隔離インストールし、両方のパッケージ名・版とImplementation Profileを照合した。版だけを変えたnpmとwheelは、配布報告のハッシュを更新しても拒否された。メタデータが複数あるwheelも拒否した。変更はローカル。

Windowsの総合配布試験と独立した成果物検証が通過した。配布物から起動したCLI、OSTF Tools、オフライン生成、公開候補スキーマ18件の再生成、CoreとOSTFPの往復を確認した。未コミットの作業ツリーによるSDK 0.12.0の検証記録。

## 配布CIで候補スキーマの検証記録を必須にする

配布成果物の独立検証に、候補適合、公開スキーマ配置の再生成、公開スキーマを使った往復試験の記録を必須にするオプションを追加した。Windowsで保存済みのSDK 0.12.0の報告を受理し、3種類の証拠を個別に欠く報告を拒否することを確認した。GitHub上のCIは未実行。変更はローカル。

## 旧版CアプリでPortable DSPの共有ライブラリを入れ替える

旧版ABI 1のヘッダーとライブラリでリンクしたC実行ファイルをWindows x64で検証した。DLLがない状態で起動に失敗し、旧版と現行のDLLでは処理の検査を通過して同じ出力になった。LinuxとmacOSにも、実行ファイルの隣だけに共有ライブラリを配置して差し替える試験を配布CIに追加した。LinuxとmacOSでの実行は未確認。変更はローカル。

## Project Syncで古い改訂の提案を拒否

Undo後の改訂3に対し、編集権限のある接続から改訂1の提案を新しいIDで送った。WindowsのVST3参考ホストは編集処理を呼ばずに拒否し、追加通知・読み取り・保存の変更はなかった。10段階と6つのOSTFPを実行時とオフラインで照合し、従来のバージョン2の記録も再検証した。独立DAWでの動作は今後の検証。変更はローカル。

## Project SyncでUndoとRedoの保存結果を照合

独立DAW向けの検証ツールに、Undo・権限外の編集拒否・Redoの直後に保存されているOSTFPを照合するモードを追加した。WindowsのネイティブVST3参考ホストで9段階と5つのOSTFPを確認し、オフラインでも再検証した。拒否前後の保存内容は完全に一致し、別プロセスはRedo後の保存を開いた。独立DAWでの実行は今後の検証。変更はローカル。

## SDK 1.0に向けたWindowsの互換性確認

現行0.12.0のインストール済みSDKで、Node 22.0.0とPython 3.11.9のCoreノート読み取りと原本ハッシュを確認した。SQLiteの保存結果はNode 22.13.1とPython 3.11.9の別プロセス間で照合し、再適用で改訂が進まないことを確認した。MusicXML関連84件、Portable DSP本体15件、独立Cアプリ1件が通過した。公開APIのPythonソース行リンクを再生成し、4言語の参照を照合した。変更はローカル。

Windowsの隔離環境でnpmとwheelの配布試験も通過した。インストール済みCLI、オフライン生成、OSTF Tools、候補スキーマ、単体CoreとOSTFPの往復を確認し、別の検証ツールで成果物のハッシュと検証報告を照合した。今回の結果は未コミットのローカル作業ツリーでの基準記録で、SDK 1.0候補の配布検証は今後の工程。

## CLAP削除後のOSTFPをVST3だけで再読込

Windowsの別プロセスにVST3の試験用パスだけを渡し、CLAPを削除したOSTFPを開いた。VST3のゲイン50%とモノ出力を復元し、読み込みで保存改訂が進まないことを確認した。CLAPの状態素材は元のバイト列を保持し、元のMCP接続ではUndoでOSTFPを完全に復元できた。変更はローカル。

## エフェクト削除とUndoを保存前後でキャンセル

WindowsでMCPからCLAPの削除とUndoを保存直前・直後にキャンセルした。SQLiteのDELETEとWALの両方で、保存前はファイルとチェーンが維持され、保存後は再適用せずに確定結果を回収できた。Undo後は元のOSTFPとネイティブ状態が戻った。次は削除したプラグインを持たない別ホストで、保存済みプロジェクトを開く試験を行う。変更はローカル。

## パイプとMCPから削除・Undoを再送

Windowsの参考ホストで、パイプと別プロセスのMCPから、既存CLAPの削除とUndoを検証した。同じ要求の再送には元の確定結果を返し、同じ要求IDで提案の内容を変えると拒否した。別接続と権限を失った接続には確定結果を返さない。Undo後のOSTFPは元と完全に一致した。次は保存の前後でMCPキャンセルを検証する。変更はローカル。

## 承認したエフェクト削除を参考ホストに反映

WindowsのPython参考ホストで、承認後にCLAPを保存済みチェーンと接続中の一覧から外した。保存直前に権限を取り消すと拒否された。操作元の接続でUndoすると、同じIDと状態でCLAPが戻った。削除とUndoごとにProject Syncが1改訂進み、Undo後のOSTFPは元と完全に一致した。パイプとMCPでは削除のプレビューを検証した。次は削除とUndoの書き込み、および再送時の確定結果の回収を接続する。変更はローカル。

## 既存エフェクトをOSTFPから外し、Undoで復元

Windowsの参考保存アダプターで、依存のないCLAPをチャンネルのスロットと機器一覧から外した。ネイティブ状態のファイルとManifestの素材登録は保持した。保存時にも参照を確認し、VST3のオートメーションとサイドチェーンを維持した。保存応答の消失、別接続による先行保存、UndoでのOSTFP完全復元を検証した。次はホストの承認と稼働中のインスタンス管理につなぐ。正式リリースは保留。

## 既存エフェクトの削除前に参照を検査

Windowsの参考ホストで、VST3へのオートメーションと無効状態のサイドチェーンを削除の阻害理由として返した。同じチェーンのCLAPには参照がなく、削除後の並びを確認できた。見えない機器があるチェーン、古い並び、別接続が先に保存した改訂は拒否した。プレビューでOSTFPと機器状態は変わらない。次は依存のないエフェクトの条件付き保存とUndoを実装する。正式リリースは保留。

## エフェクト挿入の前後とUndo後のPCMを比較

Windowsの参考ホストで、同じ4サンプルをゲイン50%のVST3で処理した。CLAPを挿入して保存した後はVST3の出力を左右に複製してゲイン75%のCLAPへ渡し、各サンプルが入力の0.375倍になることを確認した。新しいMCPホストで再読込しても同じ値になり、Undo後は最初のモノ出力に戻った。次は既存エフェクトの削除前に参照関係を検査する。正式リリースは保留。

## エフェクト挿入とUndoを保存前後でキャンセル

Windowsで独立したMCPクライアントから、CLAPの挿入とUndoを保存直前・直後にキャンセルした。保存前なら改訂、チェーン、OSTFPを維持し、確定結果は残らなかった。保存後なら元の接続で確定結果を回収でき、再送による二重適用は起きなかった。SQLiteのDELETE・WALで検証した。次は挿入前後とUndo後の実音声を比較する。正式リリースは保留。

## 保存した挿入エフェクトを新しいMCPホストで復元

Windowsで別プロセスのMCPホストを起動し、保存済みOSTFPからエフェクトの順序とインスタンスIDを復元した。CLAPのゲインは起動時の100から保存値の75に戻った。参考ホストは形式とプラグインIDをローカルで許可した組と照合する。以前の編集案・確定結果・Undoを別の接続から使えないことも確認した。次は保存直前と直後のMCPキャンセルを検証する。正式リリースは保留。

## 挿入したエフェクトをOSTFPに保存しUndo

Windowsの参考ホストで、VST3の後ろに追加したCLAPを、Production Sessionの順序・ネイティブ状態・Manifestの対応付けとともに保存した。スコア・WAV・既存の機器状態とルーティングを保持し、Undoで元のOSTFPをバイト単位で復元した。保存応答の消失と別接続の先行保存も検証した。次は新しいMCPホストでパッケージを開き、許可済みのファクトリーで追加済みの機器を復元する。正式リリースは保留。 [再現手順](../examples/sdk/tools-editing/README.md#save-an-inserted-effect-and-undo-in-ostfp)

## パイプとMCPからエフェクトを挿入しUndo

承認後にCLAPを1台だけ作成し、Undoで取り外した。同じ要求を再送しても、最初に確定したインスタンスIDと改訂が返り、再作成されない。別の接続や権限を失った接続には確定結果を返さない。

## 挿入のUndoで追加したエフェクトを取り外す

参考ホストは元の順序を読み戻した後、挿入したCLAPだけを解放する。接続済みのクライアントからもそのカタログは消え、既存のVST3の状態は同じバイト列のままだった。読み戻しの失敗時は挿入済みの状態に戻し、Undoを再試行できた。

## 参考ホストでネイティブCLAPを挿入

承認された挿入案に対して、ホストがインスタンスIDを発行し、チェーンを読み戻してから改訂を確定する。Windowsの参考ホストでVST3の後ろにCLAPを挿入した。読み戻しが一致しない場合は元のチェーンに戻し、作成途中のCLAPを破棄した。

## 挿入候補の取得とエフェクト挿入プレビューを追加

ホストが許可した候補を形式とプラグインIDで指定し、チェーン順とプロジェクト・候補一覧の改訂を照合できる。先頭への挿入と、既存エフェクトの直後への挿入を確認した。実際のインスタンス作成は次の工程になる。

## 新しいMCPホストでエフェクト順と状態を再読込

保存したOSTFPからエフェクトの順序とVST3・CLAPの状態を復元し、新しい接続で並べ替えとUndoを確認した。以前の編集案と確定結果は引き継がない。機器の復元に失敗すると、すでに復元した機器を元に戻して起動を中止した。

## エフェクト順の保存前後でMCPキャンセルを検証

並べ替えとUndoを外部MCPクライアントからキャンセルした。保存直前ならOSTFPとライブの順序を維持し、保存後なら元の接続から確定結果を回収できた。SQLiteのDELETEとWALで確認した。

## エフェクトの並べ替えをOSTFPへ保存

VST3とCLAPの並べ替えをProduction Sessionに保存し、SQLiteのDELETEとWALで再読込とUndoを確認した。スコア、WAV、プラグイン状態の各ファイルを維持し、Undoで元のOSTFP全体を復元した。先に別の接続が保存した場合は、そのOSTFPを維持した。

## パイプとMCPから並べ替え、Undo、確定結果を扱う

書き込みを有効にした参考ホストでは、承認済みの並べ替えとUndoを外部から行える。同じ要求を再送しても再適用せず、元の接続に確定結果を返す。別の接続や権限を失った接続には結果を返さない。試験はメモリ内のレイアウトで行った。

## 参考ホストでエフェクトの並べ替えとUndoを検証

ホストの承認後、同じエフェクトを既存のスロット間で入れ替え、Undoで元のチェーンに戻した。読み戻しが提案と一致しない場合は復元し、復元できない場合は接続を閉じた。今回はプロセス内の参考ホストで検証した。

## エフェクトの並べ替え案を適用前に検証

並べ替え案のインスタンスIDと変更前の順序を、指定改訂のチェーン全体と照合する。権限で一部のエフェクトが非表示の場合は案を拒否する。パイプとMCPで読み取り専用のプレビューを確認した。

## 外部接続からエフェクトチェーンを照会

パイプとMCPから、指定した改訂で参照権限のあるエフェクトを順番に取得できる。別の改訂を指定すると古い要求として拒否される。参考ホストはチェーンの変更操作を公開していない。

## 再読込の途中で新しいOSTFPが保存された場合を検証

VST3とCLAPの復元中に別の接続が新しい改訂を保存すると、参考ホストは処理中の復元を両機器で取り消した。途中の改訂はProject Syncに通知せず、新しい保存済みOSTFPを維持した。

## 再起動したMCPホストで保存済みの一括変更を復元

別プロセスのMCPホストがOSTFPからVST3とCLAPを復元してから、新しいProject Sync接続を開始した。以前のセッションの編集案、確定結果、Undoは引き継がず、再起動後の一括編集とUndoが保存先に正しく反映されることを確認した。

## 保存前後のMCPキャンセルを一括ApplyとUndoで検証

保存前のキャンセルではVST3とCLAPを直前の状態に戻し、OSTFPと改訂を維持した。保存後のキャンセルでは、元の接続から確定結果を照会できた。ApplyもUndoも再送による二重書き込みは発生しなかった。

## 保存済みの次の改訂を両機器へ再読込

別の接続が保存したOSTFPをWindowsのVST3とCLAPに再読込し、2つの参照先にProject Syncで同じ改訂を届けた。途中で機器の復元に失敗した場合、ライブ状態を更新前に戻した。通知だけが失敗した場合は、保存済みの状態を保ったまま通知を再試行できる。

## 保存付きのパイプとMCPで一括操作と競合を検証

別プロセスから一括ApplyとUndoを行い、WindowsのVST3・CLAPで保存結果を照合した。別の接続が先に保存した場合は、後続の一括変更を両機器で取り消し、先に保存されたOSTFPを維持した。次は、新しい保存内容を両機器に再読込する処理をつなぐ。

## Global Mixの一括ApplyとUndoをOSTFP保存に接続

参考ホストは2台分の状態を保存してからライブの改訂を確定する。WindowsのVST3とCLAPで、保存前に中断すると両機器を復元し、保存後に応答を失うとSQLiteの確定記録から結果を回収できることを確認した。保存結果を照合できない場合はセッションを閉じる。次は保存付きのパイプとMCPを検証する。

## Global Mixの一括変更を1つのOSTFP改訂に保存

一括Applyで得たVST3とCLAPの状態を1回で保存し、新規インスタンスに再読込できた。SQLiteのDELETEとWALの両方で、別プロセスのUndoが元のOSTFPをバイト単位で復元し、再送で改訂が進まないことを確認した。参考試験ではApply後に保存を実行している。次はホストの一括Applyと保存を接続する。

## パラメーターパイプとMCPでGlobal Mixを一括操作

書き込みを有効にした参考ホストで、別プロセスからVST3とCLAPをまとめて変更し、同じ要求の再送と確定結果の照会で追加の書き込みが発生しないことを確認した。1回のUndoで両機器の状態が元のバイト列に戻った。次はOSTFPの保存と再読込を検証する。 [参考ホストの再現手順](../examples/sdk/tools-editing/README.md#apply-and-undo-a-global-mix-batch-in-the-reference-host)

## Global Mixの一括ApplyとUndoの再送で確定結果を返す

参考ホストでは、同じ接続が同一要求を再送すると確定済みの結果を返す。要求IDが同じでも内容が違えば競合を返す。権限を失った接続や別の接続には確定結果を返さない。

## 参考ホストでGlobal Mixの一括ApplyとUndoを検証

承認後に権限と改訂を再検証し、複数機器の変更を一度に確定する。途中で失敗した場合は変更前の状態バイト列へ戻し、戻せなかった機器を報告する。WindowsのVST3とCLAPで一括Applyと1回のUndoを確認した。

## TypeScriptでもGlobal Mixの一括編集案をプレビュー

TypeScriptとPythonで共通の試験データを使い、対象別と一括案全体の判定が一致することを確認した。変更先、単位、改訂、権限が合わない案についても比較できる。

## Global Mixの一括編集案をプレビュー

一つの提案で複数の対象を指定し、変更前後の値、単位、権限と改訂を対象ごとに照合できるようにした。パラメーターパイプとMCPからプレビューでき、プロジェクトの値、改訂、Undo履歴は変わらない。

## Global Mix Controlでパラメーターの対象を絞り込む

TypeScriptとPythonから、トラック種別、明示された役割、直接の接続先、製品、パラメーターの意味IDや単位で絞り込めるようにした。選択結果には対象IDとプロジェクト・カタログの改訂を含める。

## Python SDKでGlobal Mix Controlの一覧を検証

PythonとTypeScriptの両SDKで、同じ一覧と不正例を読み、IDや経路、カタログに不整合がある場合は同じJSON Pointerを返すようにした。埋め込まれたカタログは一覧全体のサイズ上限で検証する。

## TypeScript SDKでGlobal Mix Controlの一覧を検証

パイプやMCPから受け取った一覧について、IDの重複、プロジェクト改訂とカタログの対応、トラックと外部入出力の参照をクライアント側で検証できるようにした。

## Global Mix Controlの経路一覧に外部入出力を追加

マイク入力やモニター出力を、トラックから独立した端点として表せるようにした。端点と接続先のトラックをそれぞれ閲覧できる場合に経路を表示する。外部入出力の端点には音声とMIDIを区別して記録できる。

## Global Mix Controlにプラグインの製品情報と状態操作の対応状況を追加

メーカー、製品名、バージョンは取得できた項目だけを情報源とともに返す。状態の取得と復元は個別に対応可否を示す。状態バイト列は一覧に含めない。WindowsのVST3とCLAPの試験では、状態を取得・復元して照合した。

## Global Mix Controlにトラックの役割とポートを追加

宣言済みの役割と情報源、トラックの入出力ポート、経路が使うポートを一覧に追加した。楽器やトラック名から役割を推定せず、ポートは同じトラック内のIDと入出力方向で照合する。

## Global Mix Controlの一覧をMCPから読み取る

任意のMCPツールで、パラメーターパイプと同じ応答スキーマと認可済み一覧を取得できるようにした。WindowsのVST3とCLAPで、ApplyとUndoの前後の照合、アクセス範囲外のトラックと経路の除外を確認した。

## Global Mix Controlの応答スキーマを実機器で検証

一覧の応答スキーマに既存のParameter Catalogを組み込んだ。WindowsのVST3とCLAPの試験機器で、編集とUndoの前後に一覧を読み、個別カタログの値、権限、改訂と照合した。トラック配置と信号経路は参考ホストのフィクスチャを使った。

## Global Mix Controlの一覧を動作中の参考ホストから取得

任意の読み取りメソッドを参考ホストに接続した。別プロセスのクライアントで一覧を読み、既存のパラメーター操作とUndoの前後で改訂と値が一致することを確認した。プラグインとトラックの権限を両方適用する。

## Global Mix Controlのトラック横断一覧を試作

単一のプロジェクト改訂から、トラック、機器の挿入順、接続、既存Parameter CatalogをまとめるPython参考実装を追加した。複数形式の機器、Return・Bus・Master、並列経路と循環、接続ごとの閲覧範囲をフィクスチャで確認した。

## インストーラー終了時にOSTF Toolの配置ロックを解放

参考インストーラーはOSのファイルロックを使う。別プロセスでの同時操作を拒否し、所有プロセス終了後は準備済みと配置済みを再照合できる。旧方式のマーカーが残っている場合は処理を保留する。

## OSTF Toolの配置直前と直後のプロセス終了を検証

別プロセスを版ディレクトリへの移動直前と直後に終了させた。Windowsでは旧版をどちらの場合も検出でき、新版は移動後だけ検出できた。どちらの場合もロックが残った。書き込み元が停止した試験専用ルートでロックを外し、パッケージの内容を照合した。

## OSTF Toolのインストール中断後に配置状態を照合

確認済みの内容と照合し、準備済み、配置済み、競合、配置なし、ロックありを区別できるようにした。確認中はパッケージを移動せず、既存のロックを保持する。Windowsでインストーラーの参考試験9件が通った。

## 検出対象から外したOSTF Toolの版を復元

保持していたパッケージの内容が元の確認記録と一致する場合、同じ検索ルートに復元できるようにした。固定版のプロジェクト参照とローカル承認はそのまま使える。別ルートからの復元、内容が変わったパッケージ、同じ版の配置がある場合の上書きは拒否する。

## 確認済みのOSTF Toolを検出対象から外す参考実装

指定した版の内容を照合し、ファイルを保持したまま検出対象から外す。固定版を参照するプロジェクトでは利用不可として扱い、互換範囲を指定した場合は範囲内の別の版を解決できる。既存のプロジェクト参照や設定は保持する。

## Project Syncの記録をアダプターとVST3の実ファイルに照合

同期試験ではDAWアダプターの実行ファイルとスクリプト、VST3ローダーとToolのSHA-256を実行前後で比較する。保存済みの報告とOSTFPを再検証するときも、同じファイルを指定してハッシュを照合できる。

## OSTF Toolsの起動・編集記録をアダプターの実体と照合

発見、接続、編集、Undoの試験報告に、実行前後で一致を確認したアダプター実行ファイルとスクリプトのSHA-256を記録する。後から報告と保存データを検証するときは、手元のアダプターを起動せずに同じファイルか確かめられる。

## ノッチ・バンドパス・ピーキングEQの設定を出力前に照合

プレビュー時のWAVとフィルター設定を記録し、書き出し時に同じ条件か確認できるようにした。中心周波数、Q、ピーキングEQのゲイン、フレーム範囲、WAVのSHA-256を照合し、公開直前にも入力WAVの変更を確認する。

## ノッチ・バンドパス・ピーキングEQで書き出し前に測定

3種類のフィルターのピークとRMSを、WAVを作成せずに測定できるようにした。CLI、Python、ローカルMCPで、フレーム範囲や測定窓、クリップ数の報告を指定できる。

## ノッチ・バンドパス・ピーキングEQでWAVの範囲出力に対応

3種類のフィルターで、CLI、Python、ローカルMCPから書き出し範囲を指定できるようにした。区間より前の音声も処理して状態を引き継ぐ。書き出し区間について、クリップ数の報告とクリップ時の書き出し拒否にも対応する。

## フィルターのWAV書き出しでクリップ数を報告

ローパスとハイパスの書き出し結果に、PCMの範囲に収めたサンプル数をチャンネルごとに含められるようにした。PCM16とPCM24で、丸め後に正負の限界を超える場合だけを数え、同じ条件で書き出し拒否を選んだ場合にも検出する。

## クリップするWAVの書き出しを停止するオプションを追加

ローパスとハイパスのWAV書き出しに、出力区間でPCMの範囲を超えるサンプルがあれば保存を止めるオプションを追加した。既定ではこれまで通りPCMの範囲に収める。プレビューではクリップするサンプル数を確認できる。

## 3 OSの固定フィルター出力を配布検証で照合

配布検証に、Linux・Windows・macOSで同じステレオ素材と固定フィルターのプレビュー・出力WAVを保存する工程を追加した。別にビルドしたLinuxライブラリで各出力を再レンダーし、WAVの全バイトを比較する。手元のWindowsでは2つのライブラリ間で相互に再現できた。

## 保存した固定フィルターのプレビューを別プロセスで検証

保存済みのプレビューJSONと入力・出力WAVから、指定区間と各窓のピークとRMSを再計算できるようにした。Portable DSPのライブラリを指定すると同条件で再レンダーし、出力WAVの全バイトを照合できる。

## 固定フィルターのプレビューとWAV書き出しを照合

プレビューから入力WAVのSHA-256、フィルター種別、カットオフ、フレーム範囲を取得し、書き出し時に照合できるようにした。設定や素材が違う場合は出力せず、処理後の公開直前にも素材が変わっていないことを確認する。

## Portable DSPの固定フィルターで処理前後の音量を測定

固定ローパスとハイパスをファイルに書き出す前に、入力と処理後のピーク、RMS、クリップ数を確認できるようにした。CLIとローカルMCPで区間や測定窓を指定でき、フィルターは区間より前の音声も処理する。

## Portable DSPの固定ローパスで範囲出力を追加し、2種類のPCM24を照合

固定カットオフのローパスでも、Python、CLI、ローカルMCPから指定フレームを書き出せるようにした。Windowsでローパスとハイパスの両方を、3バイト格納のPCM24と32ビット容器のPCM24で試し、CLIとMCPの出力が全体処理の同じ3フレームと一致することを確認した。

## Portable DSPのハイパスでWAVの指定範囲を書き出し

単体のCLI、Python、ローカルMCPから、ハイパス処理したWAVの指定フレームだけを書き出せるようにした。指定位置までの音声も処理するため、全体を処理してから同じ区間を切り出した結果と一致する。

## Project SyncのOSTFP出力を上限内で読み取って照合

外部アダプターのOSTFPは読み込む時点でアーカイブサイズを制限し、SDKで展開上限を検証した後に、読み取り済みのメンバーを比較する。Windowsでサイズ超過、展開上限超過、ハッシュを更新した音声差し替えの拒否を確認した。VST3参照実行とオフライン再検証も通過した。

## Project Syncの保存結果をOSTFPリーダーでも検証

保存時と再オープン時の出力を、メンバー内容の照合に加えて現行SDKのOSTFPリーダーでも検証する。メンバー内容が同一でもZIP内の配置規則に違反する出力は失敗する。WindowsのVST3参照ホストで9段階と2つの出力を確認し、保存した証跡をオフラインで再検証した。

## 曲名編集の照合対象をTool付随文書だけのOSTFPに限定

Tool付随文書以外にProduction SessionなどがあるOSTFPを、曲名とスコアのダイジェストだけを変更する照合の対象から外した。公開済みの制作サンプルで対象外になることと、現行のTypeScriptとPythonのライターが草案のTool付随文書を含む入力を拒否することを確認した。

## Tool参照を保持したOSTFPの曲名編集を照合

元のOSTFP、指定した曲名、編集後のOSTFPを読み取り専用で照合する。スコアは既存SDKが単体Coreで生成する曲名だけの変更と一致し、ManifestはスコアのSHA-256だけが変わる。Tool付随文書と他のメンバーの内容が保持されることも検査する。

## OSTFPへのTool付随文書の追加を読み取り専用で照合

元のパッケージ、付随文書の提案、追加後のパッケージを照合する手順を追加した。Manifestには提案した宣言だけが追加され、付随文書のバイトが提案と一致し、既存メンバーが保持されることを検査する。

## OSTFPの草案Tool付随文書とManifest宣言を生成

既存パッケージと保存済み参照の一覧から、プロジェクトIDを付けた付随文書と任意のmetadata宣言を生成できるようにした。宣言のダイジェストは生成したJSONのUTF-8バイトと一致し、元のパッケージのSHA-256も記録する。

## OSTFPのTool参照を保持した曲名編集の条件を比較

現在のリーダーとライターの挙動を表で整理し、草案の付随文書が曲名編集時の保持条件を満たすかを読み取り専用で判定する手順を追加した。対象外の付随文書、参照の重複、プロジェクトIDやダイジェストの不一致は条件を満たさない。

## 保存済みTool参照を単体CoreとOSTFPで同じ規則で検査

候補選択と付随文書の読み取りで参照の検査処理を共有した。単体CoreとOSTFPで、逆順の版範囲、必要な操作の欠落、値のない設定を同じ理由で拒否し、有効な未知の設定は保持する。

## 単体CoreとOSTFPのTool付随文書を同じ草案で比較

公開済みデモに合わせた2つの付随文書の例を追加した。単体CoreではスコアのSHA-256、OSTFPではManifestが検証する文書バイトとプロジェクトIDが結び付けに使われる。両方式で別のスコアやプロジェクトに参照が結び付かないことを確認した。

## 保存済みTool参照の草案スキーマと記入例を追加

プロジェクトと一緒に持ち運ぶTool ID、版条件、操作と対象、設定のJSON構造を示した。記入例で互換版を選べることと、Toolが未導入でも単体CoreとOSTFPの保存・再読込で未知の設定と参照が保持されることを照合した。

## 起動前記述子の草案スキーマと記入例を追加

第三者のインストーラーとDAWが同じ記述子を作成・検査できるよう、JSON SchemaとToolの記入例を追加した。スキャンでは、記述子の構造に加え、フォルダとのID・版の一致、操作・起動先の重複、実行ファイルの配置を検査する。

## 外部DAWアダプター試験で同一コピーと変更コピーを比較

2か所に同じ配布物がある場合は、優先する検索先から起動し、編集・再読込・Undoまでを照合する。優先順位の低い検索先にある配布物だけを変更した場合は、競合として起動を見送ることを確認した。

## 内容が同じToolの複製を自動選択で一つとして扱う

複数の検索先に同じTool IDと完全な版文字列がある場合、配布物の指紋が一致すれば優先する検索先を選ぶ。内容が違う場合や検査上限を超える場合、スキャン後に記述子が変わった場合は、競合として扱う。

## 第三者DAW向けにTool連携の検証手順をまとめる

発見・起動許可・Editing Profileでの編集をつなぐ図を掲載した。参考実装の報告書を生成して再検証するコマンドと、第三者DAWの実際の保存・Undoを確認するために残す記録を追加した。

## 選択したToolが変わったら再許可を求める

競合後に明示選択したToolの実行ファイルを変更すると、元の許可では起動を見送ることを確認した。変更後の配布物を確認して許可し直すと、同じ保存済み参照で編集・保存・再読込・Undoを再開できる。

## Tool候補の競合をホストで明示的に解消

同じTool IDと版の配布物が競合した場合に、ホストのローカル選択で適合する候補を指定できるようにした。保存済みの版条件と参照は保持し、選択した配布物の内容を起動許可と照合してから編集を行う。

## Toolが未導入または候補が競合する場合は起動を見送る

外部アダプターの発見試験に、候補がない場合と、優先度が同じ互換版が競合する場合を追加した。単体CoreとOSTFPで、診断を区別し、起動やUndoの追加を行わず、保存済み参照とプロジェクトを保持することを確認した。

## DAWアダプター側でToolを発見して編集を確定

外部アダプター試験に、検索先と保存済み参照を渡してアダプター側で候補を選ぶケースを追加した。単体CoreとOSTFPで、優先する検索先の互換版を選んでから、起動・編集・再読込・Undoを照合する。

## DAWアダプターの検証記録をソースの版に結び付ける

外部アダプターの試験報告書にソースのコミットと参考実装・検証ツールのファイルハッシュを記録できるようにした。再検証時にコミットや照合対象のソースが違えば拒否する。DAW側で実行して記録する範囲も資料に追記した。

## 再起動後に同じSQLiteプロジェクトを開いて編集

SQLiteの参考アダプターは、競合後に新しいプロセスから同じデータベースを読み直す。最初の競合で確定した改訂番号を引き継ぎ、新たな確定とUndoで改訂番号が進むこと、別プロジェクトが保持されることを照合する。

## 競合後にホストを再起動し、保存済みTool参照で編集を再開

競合で残った新しい改訂を別のホストプロセスで開き直す試験を追加した。同じTool参照とローカル許可で新たな編集を行い、そのUndoが競合後の改訂を復元することを単体CoreとOSTFPで照合する。

## Toolの編集確定とUndoが別の保存と競合する場合を照合

外部アダプター試験に、Toolの編集確定前とUndo前に別の保存が入るケースを追加した。単体CoreとOSTFPで、ファイル保存の参考ホストとSQLiteの参考アダプターが、どちらも新しい改訂を保持することを照合する。

## SQLiteで管理するプロジェクトの保存とUndoを照合

Python参考アダプターがOSTF Toolの編集をホスト内のSQLiteへ保存し、再読込とUndoを同じデータベースで行う。単体CoreとOSTFPの両方で、Undo後のプロジェクト、改訂番号、同じデータベースにある別プロジェクトを確認する。

## DAWアダプター試験を保存済みファイルから再検証

試験の入力、ホストの観測値、編集要求と提案、保存・再読込・Undo後のファイルを報告書と一緒に保持できるようにした。再検証はホストやToolを起動せずに行い、報告書の結果と保存ファイル、期待する編集内容を照合する。

## PythonとJavaScriptの参考ホストを外部コマンドで比較

Python参考ホストを外部アダプターの呼び出し形式に接続した。両実装で、単体CoreとOSTFPを使い、起動を見送る5条件と、起動後のプレビュー・確定・再読込・Undoをそれぞれ照合した。

## DAWアダプター試験でTool起動からUndoまでを照合

許可済みToolを起動し、保存済み設定で選択ノートのベロシティを変更する試験を追加した。単体CoreとOSTFPで、プレビュー中の原本、確定後に再読込したスコア、Undo後の原本を照合し、要求・提案と各ファイルのハッシュを記録する。

## DAWアダプター試験でTool起動時の診断を記録

外部ホストコマンドの診断とUndo件数を参考ホストと照合する試験を追加した。単体CoreとOSTFPについて、起動を見送る5ケースを実行し、作業ファイルのバイト、Toolの起動を示すマーカー、出力の有無を確認する。

## Toolの起動見送り理由を診断コードで返す

参考ホストは起動前に、版条件の不一致、記述子の変更、配布物の再許可が必要な状態、配布物を検査できない状態を区別する。DAWはこのコードを使って、再スキャンと再許可を別の操作として案内できる。

## Toolの版条件と配布物を起動直前に再確認

PythonとJavaScriptの参考ホストが同じ照合処理を使い、保存済みの版条件とローカル許可を確認してからToolを起動する。版条件に合わない場合、記述子が変わった場合、実行ファイルが許可時と異なる場合に起動を見送ることを試験した。

## JavaScript参考ホストがTool起動前に編集機能を照合

別のホストで選択した候補を受け取っても、JavaScript参考ホストは自身に編集確定機能がなければToolを起動しない。単体CoreとOSTFPで、起動、編集要求、プロジェクトの変更、Undoの追加が発生しないことを確認した。

## 編集を確定できないホストでToolの起動候補を返さない

参考ホストは配布物を検出し、編集確定機能だけが不足している場合にその理由を返す。起動候補は返さず、接続の初期化要求も送らない。保存済み参照は保持し、必要な機能を持つホストでは同じ配布物を選択できることを確認した。

## Toolを別の検索先へ入れ直して編集を再開

元のインストールを外すと保存済み参照が未解決になり、同じ配布物を別の検索先に入れ直すと、保存済み設定と元のローカル許可を使って編集を再開できた。単体CoreとOSTFPで両参考ホストの確定・再読込・Undoを照合した。

## インストールしたToolで編集・保存・Undoを照合

一時フォルダで検査した配布物を公開し、保存済みのTool参照から選択した。PythonとJavaScriptの参考ホストはそれぞれ同じ配布物を起動し、単体CoreとOSTFPでプレビュー・確定・再読込・Undoの結果を照合した。

## 同じ検索先でToolの新版を準備して公開

参考インストーラーは選択した検索先の一時フォルダで配布物を検証し、版フォルダに一括で移す。準備中の版は検索に出ず、検査後に内容が変わった配布物の公開を拒否し、公開済みの同じ版を上書きしないことを確認した。

## Toolの起動許可を配布物の内容と照合

選択した実行ファイルと配布物内の通常ファイルの相対パス・SHA-256を使って、ホストのローカル許可を照合する。記述子の変更は再スキャンを求め、実行ファイルや同梱ライブラリ、既定設定の変更は再許可を求める。両参考ホストの起動試験に照合を追加した。

## Tool参照の文書宣言を6.0のManifestスキーマに照合

同じ試験用文書を既存のmetadataと新しいroleで宣言し、候補スキーマと公開用スキーマ配置の両方で検査した。任意のmetadataを使う案に必要な文書の検証と、曲名編集時に原本を保持する書き込み条件を整理した。

## OSTFPのTool参照を格納する文書種別の互換性を比較

現行の両SDKは、Tool参照をmetadataの未知のfamilyとして格納した試験パッケージを開ける。新しいroleを直接指定した試験パッケージは開けない。既存リーダーとの互換性を保つ案として、任意のmetadataに専用familyを定義する方針を草案に記録した。

## OSTFPのTool参照をプロジェクトIDと文書ハッシュで照合

OSTFPの試験用メタデータにプロジェクトIDを持たせる。曲名を更新したスコアを含む試験パッケージでも、同じプロジェクトIDなら参照を読み取れる。別プロジェクトへの取り違えと文書のハッシュ不一致を検出した。専用の文書種別と書き込み契約は草案段階。

## 新規フォルダへのCoreとTool参照の書き出しを再開

一つのチェックポイントから2ファイルを書き出し、両方が予定したバイト列と一致した場合だけ完了印を付ける。片方を書いた状態から再開し、想定外のファイルがある場合は上書きせず競合を報告する。

## CoreとTool参照をホスト内で同じ改訂として保存

既存のSQLiteチェックポイントにCoreと付随JSONのバイト列を一組で保存する試作を追加した。保存の競合、古い改訂からのUndo、同じ保存要求の再送、再読込で両方の内容がそろうことを確認した。

## CoreとTool参照の保存が途中で止まった場合を検証

現在の2ファイルを保存前と保存予定の版に照合する。片方だけが更新され、もう片方が保存前と一致する場合は不足する更新を示す。両方の版に一致しない内容があれば競合として扱う。試験では候補の判定だけを行い、元のファイルを保持した。

## 隣接するTool参照と単体Coreの結び付けを検証

単体Coreのバイト列のSHA-256を試験用の参照文書に記録する。ファイルの組を移動・改名しても一致し、同名のCoreを差し替えると参照を使う前に不一致を報告する。OSTFPの正式な付随文書の役割と、保存時の更新契約は草案の判断事項とする。

## Toolが未導入の状態で別の編集を保存

単体CoreとOSTFPのタイトルを編集して別フォルダで再読込し、試験用の隣接JSONにあるTool参照と設定がバイト単位で残ることを両SDKで照合した。OSTFPに参考文書を埋め込む試験では、両SDKのリーダーで読み取れたが、既存の書き込み経路は保存を拒否し、原本を保持した。

## 同じToolの標準入出力を2つの参考ホストで照合

PythonとJavaScriptの参考ホストが、同じ一時パッケージのToolにそれぞれ接続する。単体CoreとOSTFPで、要求と提案の内容、プレビュー、保存とUndo、辞退と応答ID不一致の結果を照合した。

## 標準入出力で編集案を受け取り、プレビューとUndoを確認

初期化済みの接続でベロシティの編集案を受け取り、既存のEditing Profile参考ホストで適用する。単体CoreとOSTFPでプレビューの取消、適用・再読込・Undo、提案の辞退と応答ID不一致を検証した。

## 独立したToolと標準入出力で初期化

参考ホストは選んだ記述子とToolが返すID・版・能力・設定形式を照合する。分割された応答を読み取り、不一致、不正なフレーム、応答待ちの期限切れを検証した。

## 保存済みTool参照から互換候補を選ぶ

試作スキャンの候補をTool ID・版・設定形式・必要な編集操作で照合する。互換候補がある最上位の検索先から版を選び、同順位の配布物の同一性を確認できない場合は競合を返す。

## 記述子から環境に合う起動候補を確認

OSTF Toolsの試作スキャンでEditing Profileの能力宣言を既存SDKで読み、OS・CPU・接続方式で起動候補を絞る。起動パスがパッケージ内の通常ファイルを指すことを確認する。

## 一時フォルダからOSTF Toolsの記述子を探索

指定した検索先を優先順に走査し、決められた階層の記述子と、その配置に一致するID・版を確認する。不正な記述子を個別に報告し、他の候補の探索を続ける。実行ファイルは読み込まない。

## OSTF Toolsの検索先案を3つのOSの入力で確認

発見仕様案の参考例で、利用者の標準フォルダ、登録した追加先、システム共通フォルダの順に検索先を組み立てる。Windowsの既知フォルダ、macOSのApplication Support、LinuxのXDGを模した入力を確認した。

## 起動後に変わった能力で編集を要求しない場合を検証

Toolが事前に必須としたホスト機能を取り下げる場合と、未宣言のリビジョンを加える場合を拒否する。Toolが必要条件を追加できる場合でも、ホストがその条件を満たさなければ編集を求めない。両方の能力宣言を保持し、プロジェクトとUndo履歴を照合する。

## 選択した編集に対応するToolだけを起動

参考ホストは起動前に共通リビジョン、操作、対象、必要なホスト機能を照合する。起動後は同じ条件で実行時の能力を確認してから編集を要求する。

## 不正な事前の能力宣言をTool起動前に拒否

両方の参考ホストで、必須項目が欠けた宣言、64 KiBを超える宣言、操作と対象の組が重複する宣言をToolの起動前に拒否する。単体CoreとOSTFPの両方で、プロジェクトとUndo履歴の保持を確認した。

## APIリファレンスの生成差分を一度に報告

生成済みAPIリファレンスの変更、欠落、不要になったファイルを一度の検査にまとめる。修正対象のファイル名と再生成コマンドを表示する。

## SDK配布検証の実例リンクとWAV引数試験を修正

APIリファレンスの参考ホストへのリンクを再生成し、4言語の閲覧版でも同じ呼び出しを指すようにした。Portable DSPのWAV試聴試験は、計測窓に0を指定したときにCLIが引数チェックで拒否することを確認する。

## 未宣言の実行時操作が加わった場合は提案を要求しない

参考ホストで事前の能力宣言と実行時記述子を照合する。Toolが操作を追加した場合に要求を止め、対応リビジョンを狭めても合意できる場合は通常どおり適用・Undoできることを検証する。

## 事前の能力宣言を実行時に広げていないか照合する

Editing Profileの事前照合例に、実行時の能力が事前の宣言を絞る範囲に収まるかを検査するオプションを追加した。リビジョンの追加、操作と対象の追加、ホスト要件の緩和をそれぞれ報告する。

## 事前に対応していた操作を実行時に拒否するケースを検証する

事前の能力JSONが編集に対応していても、実行時のToolが共通リビジョンを提供しない場合を試す。両方の記述子を保持し、編集要求が送られずプロジェクトが保たれることを照合する。

## Toolを起動する前に既存のEditing Profile能力を照合する

ホストとToolの能力JSONを読み、指定した操作と対象をリビジョン1で合意できるか表示する例を追加した。記録済みのdescribe応答があれば、事前の判定と実行時の判定を比較できる。

## Toolが実際に返した能力記述子を保存する

標準入出力の検証で、両参照ホストが受け取った記述子のバイト列を保存できるようにした。オフラインでも、リビジョン、操作、対象とホスト機能から編集の可否を照合する。

## 不正なTool記述子は編集を始める前に拒否する

JavaScriptとPythonの参照ホストで、リビジョン配列が不正なTool記述子を拒否するケースを追加した。編集要求を送らず、保存やUndoを変更せずに診断コードを返す。

## 異なるToolの編集結果を保存済み記録で比較する

2つの標準入出力試験の保存済み記録を検証し、編集要求、提案、プレビュー、保存、再読込、Undoの結果を比較できるようにした。

## 外部Toolを同じEditing Profileの試験に接続する

標準入出力の検証に、呼び出すインタープリターと外部Toolのスクリプトを指定できるようにした。両方のハッシュを記録し、同じ編集契約で確認した結果をオフラインで照合できる。

## Python製の参照Toolを2つのホストで動かす

標準入出力で動くPython製の参照Toolを追加した。JavaScriptとPythonの参照ホストは同じ編集契約で、ノートの強さ、分割、スケール追加を処理する。

## 接続先の対応リビジョンや対象が合わないときに編集を止める

標準入出力のEditing Profile検証に、共通リビジョンがないToolと、選択した対象向けの操作を提供しないToolを追加した。両ホストで編集要求を送らず、プロジェクトとUndoを保持できるか確認する。

## 標準入出力の証跡にホストの起動スクリプトを結び付ける

検証ツールで、外部ホストの実行ファイルに渡すスクリプトを明示し、そのSHA-256を証跡に記録できるようにした。オフライン検証でも指定したスクリプトを照合する。

## WindowsをEditing Profileの標準入出力検証に加える

プレビュー、適用、UndoとSQLite保存を確認する標準入出力の配布検証にWindowsを追加した。保存した証跡はGitコミット、検証スクリプト、ツールの識別情報も照合できる。

## 試聴WAVを書き出さずにエフェクトの測定値を取得する

試聴クライアントに測定専用モードを追加した。ゲインレーンとローパスは同じMCP経路でピークとRMSを返し、指定すればフレーム区間ごとの値も返す。

## 保存済みゲインレーンの試聴でも入力を照合する

ゲインレーン付きの試聴はローカルMCPでピークとRMSを測定し、同じWAV、ゲイン計画、フレーム範囲を確認して書き出す。測定結果は試聴レポートに含まれる。

## 生成フレーズのローパス書き出しに測定結果を引き継ぐ

試聴クライアントはローカルMCPでローパスを測定し、同じWAV・カットオフ計画・フレーム範囲を照合して書き出す。試聴レポートに処理前後のピークとRMSを加えた。

## ローパスの測定を配布ジョブで保存・再現する

配布検証はローパスの入力WAV、計画、照合結果を3環境で保存し、別ビルドのLinuxライブラリで再検証する。Windowsでは別ビルドで4区間の測定値と書き出しハッシュが一致し、RMSを書き換えた記録は拒否した。

## ローパス区間と全体レンダーを独立して照合する

ローパスの区間を書き出し、別に処理した全体レンダーの同じPCMと比較する実行例を追加した。プレビューのピーク・RMSをWAVから再計算し、測定値とハッシュをJSONで返す。WindowsではPCMと区間RMSの改変を検出した。

## 24ビットWAVのローパス測定と書き出しを照合する

3バイトのPCM24と、32ビット容器に24ビットの有効データを持つWAVを同じカットオフ計画で処理した。Windowsで両形式のピーク・RMSと出力PCMが一致し、測定範囲より後にある不正なパディングは拒否した。プレビューは32ビット容器を結果に明記する。

## ローパスの書き出しをプレビューの入力に結び付ける

CLIとMCPで、プレビュー時のWAV・カットオフ計画・入力フレーム範囲を、書き出し時に照合できるようにした。Windowsで両者の書き出し結果が一致し、計画や選択の変更、書き出し確定前のWAV変更で出力が作られないことを確認した。

## 書き出す前にローパスのピークとRMSを測る

カットオフ計画の読み取り専用プレビューをCLIとMCPに追加した。Windowsで両者の結果が同じになり、前後のピーク・RMSが入力と出力のPCM16に一致した。選択範囲より後にある不正な変更も拒否した。

## カットオフ変更を保ってローパスの区間を書き出す

低域通過フィルターのカットオフ計画に入力フレームの範囲指定を追加した。Windowsで、区間の手前の音と周波数変更を反映した書き出しが、全体を処理してから切り出したPCMと一致した。

## 保存したゲイン抜粋を配布ジョブで再現検証する

ゲイン抜粋アーカイブのファイル照合、全体レンダーから切り出したPCMとの比較、区間ごとのピークとRMSの再計算を1コマンドにまとめた。Windowsで独立ライブラリによる再現を確認し、改変後にチェックサムを更新したWAVやRMSも拒否した。配布ジョブは3環境の記録を独立したLinuxライブラリで再処理する。

## OSTFPゲイン抜粋の再現用ファイルを配布試験に残す

外部MCPで検証したゲイン抜粋について、WAV、計画、プレビューと書き出しの結果、照合に使った入力情報を配布試験のアーカイブに含めるようにした。アーカイブの各ファイルにはSHA-256を記録する。

## 確認済みのゲインプレビューから書き出す

ゲインプレビューの結果に、WAVと計画のSHA-256および選択フレーム範囲を返せるようにした。レンダーで同じ情報を渡すと入力を照合する。Windowsでファイル、計画、範囲の違いを拒否し、確定直前にWAVを変更した試験でも一時出力を破棄した。

## 保存したOSTFPのゲイン計画を外部ツールで区間再現する

テンポ変更を含むOSTFPからゲイン計画を出力し、切り離したPCM24 WAVとともに外部MCPアダプターへ渡した。Windowsで、テンポ変更をまたぐ12フレームの書き出しと3区間の測定値が、全体のレンダーから切り出した音声と一致した。

## 選択したゲインプレビュー区間をWAVに書き出す

ゲインプレビューと同じ入力フレーム範囲を、CLIとMCPの書き出しに指定できるようにした。Windowsでフェード途中のPCM24区間を書き出し、全体を処理してから切り出したPCMと一致した。範囲外や、選択区間より後で入力が欠けている場合は出力を確定しなかった。

## ゲインプレビューでWAVの任意区間を測る

ゲインプレビューに、入力フレームの開始位置と長さを指定できる範囲測定を追加した。選択より前に始まったランプも元の時間軸で処理する。Windowsでランプの途中からのPCM24測定を実際の出力WAVと照合し、入力範囲外の指定を拒否した。

## Linux・macOS・Windowsのサイドチェイン記録を再現する

曲線のチェックサムを必須にしたGitHub Actionsの配布試験がLinux・macOS・Windowsで通過した。3環境のアーカイブを取得し、独立ビルドのWindowsライブラリで87件を再レンダーした。各プラットフォームの報告値と音声の識別情報はGitHub Actionsの横断比較と一致した。 [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48075718493/job/147527494471)

## ゲインレンダーでクリッピングを拒否する

ゲインプランを書き出すとき、PCMの上限または下限に収める必要があるサンプルを検出し、出力を確定する前に中止できるようにした。WindowsのPCM16・PCM24で、途中まで処理した後のクリッピングでも一時ファイルが残らず、範囲内のフルスケール音声は書き出せることを確認した。

## ゲインプレビューでクリップしたサンプルを数える

ゲインプレビューに、PCM書き出し時に範囲外だったサンプル数をチャンネル別に返すオプションを追加した。全体と各区間で数えられる。WindowsのPCM16・PCM24で限界値に収まるサンプルは0件となり、増幅によって上下限へ収められたサンプルだけを数えることを確認した。

## ゲインプランの測定を時間区間ごとに表示する

ゲインプランのプレビューに固定フレーム幅の区間を追加した。曲全体のピークとRMSに加えて、指定間隔ごとの各チャンネルの値を返す。WindowsのPCM16・PCM24で最後の短い区間も計測し、再生用WAVから独立に測った値と照合した。1回の応答は最大256区間とする。

## ゲインプランの適用結果を保存前に測る

CLIとMCPからゲインプランを試し、WAVを作らずに各チャンネルの処理前後のピークとRMSを取得できるようにした。WindowsではCLIとMCPの値が一致した。PCM16とPCM24で、丸めやクリッピングを含めて実際の出力WAVから求めた値とも一致した。

## MCPでゲインプランを事前検査する

ゲインプランの事前検査をCLIとMCPに追加した。WAVのPCMと予定を照合し、入力の仕様と最後のイベントが完了する境界を返す。Windowsで両経路の結果が一致し、末尾に収まらないランプは出力を作らずに拒否した。

## フレーム単位のゲインプランをMCPからレンダーする

Portable DSPのゲインプランをMCPで指定できるようにした。Windowsでフレーム1から2フレームのランプを適用し、1フレームずつ処理したMCP出力が3フレームずつ処理したCLI出力と一致した。長さの不一致、末尾を越えるランプ、小数のフレーム位置を指定した場合は出力を作らずに拒否する。

## 配布用の再現試験で曲線チェックサムを必須にする

配布用のサイドチェイン比較に、すべての曲線付きレポートでSHA-256を必須にするオプションを追加した。独立した各OSの配布試験と横断比較で有効にする。従来の記録は既定の比較で検証できる。

## 保存した測定レポートで曲線も照合する

サイドチェインの曲線付き測定レポートに曲線のSHA-256を保存するようにした。保存したイベントだけを変更した場合は再レンダーの前に拒否する。曲線のチェックサムがない旧レポートでも、LinuxとWindowsの採取記録58件を再現できた。

## 測定レポートの入力WAVをレンダーにも引き継ぐ

サイドチェイン測定クライアントが、処理対象と検出WAVのチェックサムをレンダーへ渡すようにした。固定設定と曲線付きの両方で、レンダー前に検出WAVを差し替えると出力を作らずに拒否することをWindowsのMCP接続で確認した。

## 固定サイドチェインの入力をレンダー前に検査する

固定サイドチェイン用のCLIとMCPに読み取り専用の検査を追加した。PCM、サンプルレートとフレーム数の一致を検査し、2つのWAVのチェックサムを返す。WindowsでCLIとMCPの検査結果が一致し、サンプルレートが違う検出WAVを拒否した。返された識別情報を使ったレンダーも確認した。

## 固定設定のサイドチェインでも入力WAVを照合する

固定設定のサイドチェイン圧縮でも、検査済みの入力WAVをCLIとMCPに指定できるようにした。WindowsでCLIとMCPの出力が一致し、検出WAVの識別情報が違う要求を拒否した。固定設定と曲線付きの両方で保存済み出力を保護し、LinuxとWindowsで採取済みの58件を再現した。

## 保存済みの検出WAVを再レンダー時にも照合する

サイドチェイン曲線の再現検証でも、保存された入力WAVのチェックサムをレンダーに渡す。Windowsでは、照合後に検出WAVを差し替えると処理を拒否し、保存済み出力が維持された。LinuxとWindowsで採取済みの記録を独立ビルドのWindowsライブラリで再レンダーし、58件すべての出力が一致した。

## 事前検査のチェックサムをレンダー時に照合する

CLIとMCPのサイドチェイン曲線レンダーに、事前検査で得た入力のチェックサムを渡せるようにした。Windowsで、検査済み入力は通常どおりレンダーでき、PCMや曲線を変えると出力を作らずに拒否した。レンダー中に検出WAVを変更した試験でも出力は確定されなかった。

## 事前検査で入力WAVと曲線のSHA-256を取得する

CLIとMCPの曲線検査で、入力WAVの名前・バイト数・SHA-256と、元のイベント列のSHA-256を取得できるようにした。WindowsでCLIとMCPの値を独立に計算して照合し、JSONの整形だけではハッシュが変わらず、イベントやWAVが変わると対応するハッシュが変わることを確認した。検査中にWAVが変わった場合は結果を返さない。

## レンダー前に統合後のサイドチェイン曲線を取得する

サイドチェイン曲線の読み取り専用検査に、同じフレームの変更をまとめたJSONを返すオプションを追加した。入力のdB値と省略項目を保ったまま、変更フレームごとに1件を返す。WindowsでCLIとMCPの結果を確認し、MCPから返された曲線をレンダーに渡して元の曲線と同じWAVになった。

## レンダー前にWAVとサイドチェイン曲線を検査する

CLIとMCPから、WAVを作らずに入力PCM、サンプルレートと長さの一致、イベントの範囲と競合を検査できる。結果には入力イベント件数と統合後の変更フレーム数が入る。Windowsで同一フレームの2イベントを1変更として確認し、範囲外のイベントと異なるサンプルレートのWAVを拒否した。

## 同じフレームの分割イベントをそのまま配布試験に残す

同じフレームに分けた5件の入力イベントを、測定レポートとWAVとともに保存する。Windowsで同じ変更を1件ずつにまとめた形式と出力が一致し、別ビルドでも1・5フレーム分割で再現できた。先行する省略形式のLinux・Windows成果物も取得し、計54回の再レンダーが保存済みWAVと一致した。

## 同じフレームの異なるサイドチェイン変更をまとめて適用する

しきい値・圧縮比・検出ゲインの変更は、異なる項目であれば同じフレームに別々のイベントとして指定できる。Windowsで、複数のレーンから分けて渡したイベントと1件にまとめたイベントが同じWAVになることを確認した。同一フレームで同じ項目が重複した場合は拒否し、測定レポートのeventCountには入力の件数を保持する。

## 省略形式と全項目を明示した曲線のWAVを配布試験で照合する

変更項目だけを書いた曲線と測定レポートを、全項目を明示した例と一緒に保存する。Windowsで両形式のWAVが一致し、別ビルドのライブラリで省略形式も1・5フレームの分割で再現できた。先行するLinuxとWindowsの検出ゲイン曲線の成果物も取得し、計50回の再レンダーで一致した。

## サイドチェイン自動化で変更する項目だけを指定する

WAV用サイドチェイン自動化では、しきい値・圧縮比・検出ゲインのうち変更する項目だけを書けるようにした。省略した項目は直前の値を保持する。Windowsで各項目を個別に変更する5フレームの例を用い、従来の書き方と同じWAVになることを1・2・5フレーム分割で確認した。CLI、MCP、保存済み測定からの再レンダーも一致した。

## 検出ゲイン曲線の5フレームを配布成果物に残す

PCM24ステレオ検出のゲイン切り替え・保持・等倍復帰を含む5フレームのWAV、曲線、測定レポートを保存する。Windowsで別のライブラリを使い、1・2・5フレームの分割でも同じ出力になった。先行する固定ゲインのLinuxとWindowsの配布成果物も取得し、計44回の再レンダーが保存済みWAVと一致した。

## サイドチェインの検出ゲインをフレーム単位で切り替える

Portable DSPのWAV用サイドチェイン自動化のイベントで検出ゲインも指定できるようにした。指定フレームの処理前に切り替え、省略時は直前のゲインを保持する。Windowsで、PCM24ステレオ検出の減衰・保持・増幅・等倍への復帰を1・2・3・5フレームの分割で照合し、CLIとMCPの出力も一致した。

## 検出ゲインの減衰と増幅を配布成果物に残す

自動化と組み合わせたPCM16検出の減衰と、右チャンネルが最大振幅のパックPCM24検出の増幅を、配布試験で保存する。Windowsで、元のPCM16プログラムの同じフレームの左サンプルがそれぞれ3444と5793になり、別にビルドしたライブラリでも1・3フレームの分割で同じWAVになった。

## WAVを保ったままサイドチェイン検出ゲインを指定する

Portable DSPのスタンドアロンCLIとMCPで、外部検出信号のゲインを指定できるようにした。Windowsで振幅を半分にすると、固定設定の出力の対象サンプルが8192から11585になり、CLIとMCPで一致した。PCM24検出の増幅ではクリップせず、しきい値と圧縮比の自動化を含む測定レポートでも再レンダーが一致した。両入力WAVを保持した。

## 保存済みサイドチェイン試験を全種類再レンダーする

別にビルドしたPortable DSPライブラリで、検出チャンネルの切り替えに加え、固定設定と自動化のPCM16、8,201フレームのPCM24も再レンダーする。GitHubのLinux・Windows成果物で計36回が保存済みWAVと一致し、古いLinux成果物の6回も一致した。WAVを保持してレポートのメイクアップゲインだけを変えた場合、PCM16とPCM24の両方で再レンダーが差を検出した。

## GitHubのLinuxとWindowsの成果物を別ライブラリで再レンダーする

GitHub Actionsの実行48052845790からLinuxとWindowsの成果物を取得し、ZIPのSHA-256と作成元コミットを照合した。各OSの4通りの出力と5件の保存済み再レンダー記録を検査し、別にビルドしたWindowsライブラリで計24件を再レンダーした。1・2・3フレームのブロック長すべてで、出力WAVが保存済みのバイト列と一致した。macOSと3 OSのCI比較は確認待ち。

## 別にビルドしたライブラリで検出チャンネル切り替えを再レンダーする

保存した4通りの検出試験を、成果物を生成したものと別のPortable DSPライブラリで再レンダーできるようにした。Windowsで独立ビルドしたライブラリを使い、1・2・3フレームのブロックで計12件が保存済みWAVと一致した。WAVを変えずにレポートのしきい値を書き換えたケースは再レンダーで拒否された。GitHubで3 OSの成果物を別ビルドで検証する結果は確認待ち。

## 検出チャンネル切り替えのWAVを成果物から照合する

ステレオとモノの検出WAV、固定設定と自動化の出力・測定レポート、ライブラリの再レンダー記録を配布試験の成果物に残すようにした。Windowsで保存した出力4件と再レンダー記録5件を照合し、モノ検出時の出力WAVの改変を検出した。既存の切り替え試験はLinux CIでも通過した。新しい成果物の3 OS比較と正式リリースは保留。

## 検出チャンネルの切り替えと同じフレームで設定を変える

検出ピークが右から左へ移るフレームで、しきい値と圧縮比を変えるWAV試験を追加した。Windowsで、同じピークを持つステレオとモノの検出WAVが同じ出力になり、設定変更のフレームで左チャンネルのピークが0.25から0.0625に下がった。1・2・3フレームの処理ブロックでも一致した。正式リリースは保留。

## LinuxとWindowsの再レンダー記録6件を照合する

GitHub ActionsからLinuxとWindowsの成果物を取得し、各3件の再レンダー記録を実ファイルと照合した。同じGitコミットで各環境のライブラリ情報が一致し、固定PCM16、自動化PCM16、自動化PCM24の出力WAVは環境間でバイト単位で一致した。macOSの結果は確認待ち。正式リリースは保留。

## ステレオ検出信号の左右を切り替えて同じゲインを確認する

パックされたPCM24のステレオ検出信号で、最大振幅のパルスを右から左へ切り替える配布試験を追加した。Windowsで、同じピークを持つモノ検出信号とWAV全体が一致し、ブロック長を変えた再レンダーでも一致した。正式リリースは保留。

## ライブラリ照合を含む再レンダー結果をCI成果物に残す

CIのサイドチェイン成果物に3件の再レンダー結果を残し、ライブラリの記録、ブロック長、出力WAVを後から照合できるようにした。Windowsで実際に作成した3件の記録は一致し、記録の改変と欠落は拒否された。正式リリースは保留。

## 再レンダーに使うライブラリを測定時の記録と照合する

保存済みレポートを再レンダーする前に、ライブラリのバイト数とSHA-256を記録と照合するオプションを追加した。Windowsで名前を変えた同じDLLは3件の測定を再現でき、同じサイズで1バイトだけ変えたDLLは読み込み前に拒否された。正式リリースは保留。

## サイドチェイン検証に使用したコミットとバイナリを記録する

CIのサイドチェイン成果物にGitコミット、OS、CPUアーキテクチャ、使用した2つのバイナリのSHA-256を記録するようにした。Windowsで実ファイルから求めたハッシュと一致し、異なるコミット、OSの重複、不正な識別情報を照合時に拒否した。正式リリースは保留。

## 長いPCM24サイドチェイン測定も環境間で照合する

8,201フレームのPCM24測定について、入力・検出・出力WAV、6件の変化計画、257・4,096フレームの再レンダー結果をCIで保存し、環境間の照合対象にした。Windowsで独立した2組は出力が一致し、再レンダー記録の改変や測定データの欠落は検出された。正式リリースは保留。

## ブロック長を変えてサイドチェインの再レンダーを照合する

保存済みレポートから異なる処理ブロック長で再レンダーするオプションを追加した。WindowsでPCM24の8,201フレームを257・4,096フレームのブロック長で処理し、両方の境界と最終フレームに設定変更を置いても出力は完全に一致した。正式リリースは保留。

## 保存した設定からサイドチェインWAVを再生成して照合する

同じ設定と変化計画を使って一時フォルダへ再レンダーし、保存済みの出力とバイト単位で照合するオプションを追加した。WindowsでLinuxとWindowsのCIレポートから4つの出力を正確に再生成でき、自動化イベントを1フレームずらしたレポートは拒否された。正式リリースは保留。

## 検出用WAVと書き出し情報もオフラインで照合する

サイドチェインのレポートをオフラインで照合する際、検出用WAVのサンプルレート・フレーム数・PCM形式と、書き出し結果の音声情報も確認するようにした。Windowsの実測で24-in-32 PCMの検出音を確認し、ハッシュを合わせた検出音でもサンプルレート、長さ、パディングの異常を拒否した。正式リリースは保留。

## 2種類のPCM24で複数区間の測定を配布試験に加える

パックされたPCM24と24-in-32 PCMで同じ8,201フレームを処理し、4,100フレームの2区間と最後の1フレームをオフラインで照合する試験を追加した。Windowsの実測で出力WAVはバイト単位で一致し、RMSの改変と最後のフレームの欠落は拒否された。正式リリースは保留。

## 保存済みレポートのピークとRMSをオフラインで照合する

サイドチェイン測定の照合例に、出力WAVの区間ごとのピーク・RMSと処理前後の差を再計算するオプションを追加した。Windowsの実測でPCM16、PCM24、24-in-32 PCMを確認し、レポートのRMS差分を変更すると照合に失敗した。正式リリースは保留。

## LinuxとWindowsのサイドチェイン測定結果を照合する

GitHub ActionsからLinuxとWindowsの測定ファイルを取得し、保存済みレポートのピークとRMSをPCM16から再計算した。固定設定とオートメーションの両方で、全サンプルと出力WAVのバイト列が一致した。macOSの結果は確認待ち。正式リリースは保留。

## 環境別のサイドチェイン測定をPCMから再計算する

Linux・Windows・macOSの保存済みレポートとWAVを集約し、各フレームのピークとRMSをPCM16から計算し直すCIを追加した。Windowsで独立に測定した2組は全サンプルが一致し、RMSの書き換えと出力の1サンプル分の差を検出できた。3環境の照合結果は確認待ち。正式リリースは保留。

## サイドチェイン測定のレポートとWAVをCIに保存する

固定設定とオートメーションの測定レポート、2つの入力WAV、2つの出力WAV、変更計画を保存するようSDK配布CIを更新した。Windowsで実際の処理からこの7ファイルを作り、保存先で両方のレポートを再照合した。変更後のGitHub Actionsでの配布物は確認待ち。正式リリースは保留。

## 同じ3フレームでサイドチェイン測定を再現する

3フレームのステレオWAV、モノラル検出用WAV、フレーム1で設定を変えるJSONを作るサンプルを追加した。Windowsで固定設定とフレーム指定の処理を別々のMCP接続で測定し、保存後に3つのWAVをオフラインで照合した。作り直した入力と計画はバイト単位で一致した。正式リリースは保留。

## Windowsのファイル変更試験を再現可能にする

GitHub ActionsのWindowsでは短時間の同サイズ上書きで記録時刻が同じになり、即時検出を期待した試験が失敗した。書き出し中の変更にはサイズの差を使い、測定中の同サイズ変更はハッシュで検出する試験として残した。Windowsで3件を10回繰り返して通過した。 [Windows CIの記録](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48035589095/job/147371405548)

## サイドチェイン測定のWAVを保存後に照合する

保存済みの測定JSONと3つのWAVを、Pythonの標準ライブラリだけで照合する例を追加した。Windowsで別のフォルダにコピーした3ファイルを照合でき、同じサイズの検出用WAVの変更、不正なパス、出力名の不一致、重複キーを拒否した。次はSDK配布CIで同じ照合を確認する。正式リリースは保留。

## サイドチェイン測定で使ったWAVを後から確認する

処理対象・検出用・出力WAVのSHA-256とバイト数をレポートに記録する。Windowsで3ファイルを別の手段で照合し、測定中にいずれかが変わる3件の試験ではレポートの返却を拒否した。広範なローカル試験はタイムアウトした。次はCIを確認し、保存済みレポートのオフライン照合例を追加する。正式リリースは保留。

## サイドチェイン処理の前後を別のMCP接続で測る

検出用WAVと変更計画を指定して書き出し、処理対象のピークとRMSを同じフレーム範囲で比較する。

## ローカルMCPでWAVのサイドチェインを使う

対応ライブラリで固定設定とオートメーションを公開する。入力WAVと検出用WAVのファイル名を検証し、CLIと同じ音声を書き出す。

## サイドチェインの設定変更をWAVに適用する

入力WAVのフレーム番号で指定した変更点を適用し、ブロック長を変えても同じ音声になることを確認した。入力の範囲外に変更点がある場合は出力を確定しない。

## Pythonでサイドチェインの設定を変更する

サンプル位置付きのイベントでしきい値とレシオを変更する。従来のDLLでイベントなしのサイドチェイン処理も試せる。

## C APIからサイドチェインの設定を変更する

作成時にイベント用のメモリを確保し、サンプル位置を指定してしきい値とレシオを変更する。処理が失敗した場合は、直前の設定と出力を保持する。

## 単体C++でサイドチェインの設定を変更する

最初のブロックの2サンプル目でしきい値とレシオを変え、次のブロックでも変更後の設定が使われる例を追加した。

## macOSで他のOSのサイドチェインを再生する

LinuxとWindowsが保存したOSTFPを、配布検証のmacOS版CLAPホストで開き直す。3つのOSをそれぞれ再生先にして両サンプルレートを照合する。

同じGitHub Actions実行で、3つのOS間の全6方向を44.1 kHzと48 kHzで照合した。12通りすべてで保存済み変更点8件とステレオPCMが一致した。 [3つのOSの再生結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48022516862)

## Windowsで他のOSのサイドチェインを再生する

LinuxとmacOSが保存したOSTFPを、配布検証のWindows版CLAPホストで開き直す。両サンプルレートの照合結果を保存する。

## サイドチェインの再生証跡で変更位置を厳密に確認する

変更フレームの型・順序・範囲を確認し、真偽値が数値として扱われる証跡を拒否する。

## Linuxで他のOSのサイドチェインを再生する

macOSとWindowsが保存したOSTFPを、配布検証のLinux版CLAPホストで開き直す。両サンプルレートの照合結果をレポートに添付する。

GitHub Actions上で、macOSとWindowsのOSTFPを44.1 kHzと48 kHzで再生し、各8件の変更点とPCMの一致を確認した。 [Linuxの再生ログ](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48020390160/job/147321845126)

## サイドチェイン曲線を3つのOSで照合する

配布時の比較で、48 kHzと44.1 kHzの保存済み変更点と出力PCMを照合する。

Linux・macOS・Windowsで両レートの出力PCMがバイト単位で一致した。LinuxとmacOSが保存したOSTFPをWindowsで開き直し、変更点とPCMの一致も確認した。 [GitHub Actionsの比較結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48018063449/job/147313874188)

## 保存済みサイドチェインの再生証跡を持ち運ぶ

OSTFP、フレームごとの変更と出力PCMを記録し、別のCLAPプロセスで開き直して照合する。

## 44.1 kHzの素材配置とサイドチェイン曲線を同時に照合する

半端なフレーム位置から始まる検出信号を補間し、保存済みのしきい値・レシオと合わせて両SDKから再生する。

## PythonとTypeScriptで保存済みのサイドチェイン曲線を照合する

同じOSTFPを両SDKで読み直し、ネイティブのパラメーター値、サンプル位置、別プロセスでのCLAP出力を比較する。

## 保存済みのサイドチェイン曲線をCLAPで再生する

OSTFPのしきい値とレシオをSource Tickからサンプル位置へ換算し、CLAPで再生した音をC++直接呼び出しと照合する。

## 全フレームのサイドチェイン変更を分割して照合する

しきい値とレシオを毎フレーム変え、8フレーム一括処理と3・1・4フレームの分割処理の出力をC++のカーブと照合する。

## しきい値とレシオの同時変更をフレーム単位で照合する

CLAPの同一フレームの2イベントをC++の圧縮カーブと比較し、音声出力の一致と処理時間を確認する。

## 短いブロックでもサイドチェインを比較する

サンプルレートとブロックサイズを指定できるようにし、44.1 kHz・64フレームでCLAPとC++の出力を照合する。

## CLAP経由とC++直接呼び出しのサイドチェインを測る

同じ音声と検出信号を使い、サイドチェイン出力を照合してから1ブロックの処理時間を比較する。

## Python APIのサンプルリンクを再生成する

ミキサーの実行例で移動したSource Tick変換の呼び出し位置を参照し直し、SDK配布CIで失敗したAPIリファレンスの照合を修正する。

## 単体ZIPからPortable DSPを組み込む手順を検証する

コミットから作った単体ZIPを展開し、同梱のC++試験、インストール済みライブラリを使うサンプル、任意のCLAP参照ホストを順に確認する。 [単体ビルドと試験](../sdk/portable-dsp/README.md#build-and-run)

## 準備済みPortable DSP処理のヒープ使用を実測する

単体C++試験で、準備後の信号処理に割り当てや解放が発生するかを計測する。 [単体ビルドと試験](../sdk/portable-dsp/README.md#build-and-run)

## MCPのWAV照合失敗の原因を識別する

ファイルやレポートの不一致を外部アプリから判別できるよう、失敗応答に理由を加える。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## MCPで複数の書き出し結果を選んで照合する

起動時に登録したWAVと計測レポートの組を、外部クライアントがIDで選んで照合できるようにする。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## MCPから指定済みのWAVと計測レポートを照合する

起動時に利用者が選んだファイルを対象に、読み取り専用のMCPツールでWAVと計測結果を照合する。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## 外部アプリからWAV照合の入出力を照会する

ファイルを開く前に、WAV照合ツールの引数順と入出力のJSON Schemaを取得できるようにする。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## WAVと計測レポートのコピーを照合する

元のプロジェクトを開かずに、コピーしたWAVの同一性と区間内外のPCM集計をレポートと照合する。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## PCMの計測結果をWAVのバイト列に紐付ける

完成したWAVを配置する前にSHA-256とバイト数を記録し、コピーしたファイルと計測結果を照合できるようにする。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## 経路の到達可能区間と実際のPCMを照合する

選んだ経路の到達可能区間を重複なしでまとめ、書き出したPCMの非ゼロフレームを区間内外で集計する。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## WAVを書きながらPCMピークと無音フレームを測る

量子化して書き出すPCMから、チャンネルごとのピーク、全チャンネルがゼロのフレーム数、非ゼロ信号の開始と終了を集計する。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## 経路ごとにクリップの信号が届き得る区間を確認する

クリップの配置と経路全体のミュート、センド有効状態を合わせ、選択した出力点まで信号を通せるフレーム区間を返す。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## 試聴前にミュートとセンド無効の区間を確認する

トラック、バス、マスターのミュートと、センド自体が無効な区間を、クリップ配置と同じフレーム位置で別々に確認できる。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## 事前検証でクリップの配置とWAVの読み取り範囲を確認する

各トラックについて、クリップが入るタイムラインの範囲、元のWAVの読み取り範囲、分数フレーム位置、ミキサー処理前にクリップが入らない区間を報告する。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## 書き出す区間とミックスを事前に検証する

試聴と同じ入力の準備を行い、予定フレーム数と初期化したゲインデバイス数をJSONで返す。WAVを書き出す前に、PCM範囲やミキサーの経路を確認できる。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## 試聴前に保存済みのミキサー経路を確認する

保存済みの出力先、センド、ゲインレーンと、選択に使えるマスター経路をJSONで読み取れる。クリップとサンプル位置の検証は書き出し時に行う。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## Production Sessionのミックスをライブラリなしで書き出す

選んだ経路にデバイスがなければ、Portable DSPの共有ライブラリを読み込まずに、保存済みのクリップとミキサー設定を反映したWAVを書き出せる。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## デバイスのないトラックをミックスに加える

デバイスチェーンが空のトラックを選んで、保存済みのクリップ音量、フェード、フェーダー、ルーティングを反映する。元のWAVと同じサンプルレートで、デバイス付きトラックと合わせて試聴できる。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## マスターでトラックの直接出力とバス出力を合わせる

マスターへの保存済み直接出力を選び、トラックのフェーダー後の信号をバス出力と合算できる。合算した信号にマスターデバイスとフェーダーを適用する。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## 合算したバス出力にマスターの保存済みデバイスを適用する

マスターへ届く信号を合算してから、保存済みのPortable DSPゲインデバイスを適用する。その後にマスターのフェーダー、左右バランス、ミュートを反映する。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## 子バスの出力を親バスで受けて試聴する

保存済みの出力経路をたどり、子バスの出力と親バスに直接入る信号を合算する。親バスのデバイスとフェーダーを合算信号に適用してからマスターへ送る。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## 複数のバスを一つのマスターで試聴する

各バスの保存済みデバイスとフェーダーを個別に処理し、フレーム位置をそろえて合算してからマスター設定を適用する。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## 選んだバスをマスター出力で試聴する

バスの保存済み直接出力先をたどり、マスターの音量、左右バランス、ミュートを適用した信号をWAVへ書き出せる。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## バスで直接出力とセンドを合算する

保存された直接出力先を照合し、トラックのフェーダー後の信号をセンドと同じバス入力で試聴できる。同じトラックが両経路を使う場合は、一回のゲイン処理から両方の信号を取り出す。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## センドの合算に保存済みバスデバイスを適用する

同じバスへ入るセンドを浮動小数点で合算し、保存済みのPortable DSPゲインを適用する。バスのフェーダー前と後を選んでWAVに書き出せる。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## 合算したセンドをバスのフェーダー後で試聴する

バス入力へ合算したセンドに、保存された音量、左右バランス、ミュートのオートメーションを適用できる。Windowsで4,275フレームを照合し、テンポ変更後も設定が反映されることと、バスがミュートされてもその入力を試聴できることを確認した。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## 複数トラックのセンドを同じバス入力で合わせる

別々のゲインデバイスを持つ2トラックを曲のフレーム位置で同期し、PCM24へ変換する前に合算した。2つ目のトラックが処理ブロックの境界をまたいで鳴る4,275フレームを独立計算と照合した。

## 同じバスに入るトラックのセンドを合算する

プリ／ポストフェーダーの両センドを同じバス入力で合算し、無効なセンドの寄与はゼロにした。テンポ変更を含む375フレームを独立計算と照合し、225フレームの区間出力も全体の対応部分とPCM24の1単位以内で一致した。

## 保存済みセンドをバスの入力で試聴する

保存されたプリ／ポストフェーダーの位置とセンド音量を使い、バスへ入る信号を書き出した。送信元ミュート、センドの有効状態、テンポ変更をまたぐセンド音量を確認した。トラックの直接出力はセンドのない場合と一致した。

## トラックの音量・パン・ミュートのオートメーションを試聴する

テンポが変わる375フレームの前後を独立計算と照合した。ポストフェーダーは保存された音量、パン、ミュートに従い、プリフェーダーは同じ区間でデバイス出力を保持した。

## 保存済みのフェーダー音量とパンを反映して試聴する

オーディオトラックのデバイス処理後に、保存済みのフェーダー音量とパンを適用できるようにした。フェーダー前でPCMの上限を超えるサンプルも浮動小数点で後段へ渡し、WAVを書き出す段階でPCMに変換する。

## 同じオーディオトラックのクリップを重ねて試聴する

複数のネイティブクリップを合算してから保存済みのトラックデバイスのゲインを適用し、PCM24で書き出した。重なりと375フレームの無音を含む出力2250フレームを独立計算と照合した。750フレームの区間出力も全体の対応部分と一致した。

## ネイティブクリップを先に来る終点まで書き出す

タイムラインが先に終わるクリップを696フレーム、素材の切り出し範囲が先に終わるクリップを750フレーム書き出した。両方を独立計算と照合し、区間が素材の終点をまたぐ場合も同じ位置で止まることを確認した。

## 録音クリップの区間書き出しで元のフェードを維持する

元のクリップのTickを使い、フェードインとフェードアウトをデバイス処理前に適用した。テンポ変更を含む375フレームを独立計算と照合し、両方のフェードの途中を含む225フレームの書き出しも全体の同じ範囲と一致した。

## 録音クリップのゲインをデバイスの前に適用する

保存されたクリップの +6.02 dB をトラックのデバイスより先に適用した。途中でPCMの上限を超える信号も浮動小数点で処理し、最後にWAVへ変換した。225フレームの区間書き出しは全体の同じ部分と一致した。

## 録音クリップの一部をTickで指定して書き出す

録音クリップ内の区間を指定できるようにした。テンポ変更をまたぐ225フレームとクリップ末尾までの86フレームを別々に書き出し、全体を処理したWAVの同じ範囲と照合した。

## 録音クリップのゲインをテンポ変更の前後で照合する

112 BPMから140 BPMに変わる録音クリップを用意した。ゲインを曲のTickから独立に計算し、出力375フレームの左右両チャンネルを比較した。差は最大0.5 PCM単位だった。

## 小数フレームに置いた録音クリップを試聴する

曲のフレーム429で始まる出力に対し、録音の切り出し先頭から3/7フレーム進んだ位置を補間した。末尾は切り出し範囲の最後のサンプルを保持し、ゲインも同じタイムラインで評価した。

## 録音クリップに保存済みゲインを適用する

OSTFPの録音素材から750フレームを切り出し、クリップの所属トラックに保存されたゲインを適用した。曲で鳴る位置からゲインの切り替えを計算し、元のWAVの切り出し位置と区別して書き出した。

## 保存済みゲインの処理前後を同じ演奏で測る

90,000フレームの同じリード音声を使い、ゲインレーンの適用前後のピークとRMSを測った。6,000フレームごとの比較図には、スコアの位置と処理に使ったゲインのイベント位置を表示する。

## 保存済みゲインを対象トラックの試聴に適用する

OSTFPに保存したゲインレーンを、デバイスを持つトラックだけに適用する試聴例を追加した。同じ区間をドライで書き出す操作と、WAVを作らずゲイン計画を確認する操作も用意した。

## ゲイン計画の処理前後を音声と実測図で比較する

1秒のステレオコードにゲインのステップとランプを適用し、前後のWAVとピーク・RMS比較図を追加した。処理ブロックを変えても同じ比較図になり、途中で中断されたランプは目標値に到達した印を付けないことを確認した。

## 保存済みゲイン計画を単体ツールでWAVに適用する

入力フレームで指定したステップとランプをPCM16・PCM24のWAVに適用した。OSTFPから生成した268フレームの計画も、元のOSTFPを読み込まずに単体ツールで書き出せた。

## 線形ゲインの途中から始める試聴を照合する

Source Tick 3から9の抜粋は1125/7フレームの位置から始まる。開始ゲインとテンポ変更後の値を、分数の開始位置から独立に計算した268フレームと照合した。開始位置を先に丸めると異なる結果になった。

## テンポ変更をまたぐ線形ゲインをPortable DSPで再生する

Source Tickの線形補間をテンポ変更とオートメーション点で分け、サンプルフレーム単位のランプへ変換した。Windowsでステレオ514フレームを独立計算と比較し、最大サンプル誤差は約3.0×10⁻⁸だった。3種類のブロック長でも出力は一致した。

## 保存済みのゲインレーンをPortable DSPの処理に渡す

OSTFPのProductionとDSPグラフから、開始ゲイン0.25とフレーム54・375のステップ変更を取り出した。WindowsではOSTFを読み込まないCのゲイン処理で、3種類のブロック長にわたりステレオ482フレームが一致した。

## フレーム途中から始まる抜粋のカットオフ位置を照合する

抜粋の開始位置が5/8フレームにあるとき、開始位置を引いてから丸めるとカットオフはフレーム0、2、8で変わる。これらの位置を直接指定したWAVと一致し、曲全体での位置を先に丸めたWAVとは異なることを確認した。

## カットオフ変更を音声フレームへ丸める境界を確認する

フレームの中間にある2.5と7.5は、それぞれ偶数の2と8に丸める。異なるSource Tickが同じフレームに重なる場合と、変更がWAVの終端に丸められる場合は、該当する位置を示して書き出し前に拒否する。

## 試聴WAVの保存先が処理中に競合しても先着ファイルを保持する

ローパス処理後、出力確定の直前に同名のWAVが保存される状況を再現した。先に保存されたWAVはバイト単位で保持され、試聴の書き出しは失敗として報告される。一時ファイルも残らないことを確認した。

## ローパスのカットオフ変更への対応を試聴前に確認する

旧版のPortable DSPでは、カットオフ変更を伴う保存と出力形式の確認をレンダー前に拒否する。同じ旧版で、ローパスをかけない通常の試聴WAVは保存できることを確認した。

## スコアで指定したローパス処理をWAVに保存する

計測に使った変更予定をそのまま使い、処理後の試聴を新しいPCM16またはPCM24のWAVに保存できる。保存前に計画を確認でき、同名のWAVを保護する。

## テンポ変更を挟むカットオフの適用位置を照合する

120 BPMから90 BPMへ切り替わる前後の3か所でローパスを変更した。スコア上のTickで指定した結果と、音声フレームを直接指定した結果の実測値が90窓で一致した。各変更を1フレーム遅らせると、テンポ境界付近のRMSに差が出ることも確認した。

## スコア上のカットオフ変更を試聴の計測図に重ねる

テンポマップを使い、Source Tickで指定したカットオフ変更を抜粋内の音声フレームに換算する。6/8に入る位置とカットオフの切り替えが同じフレームにあることを、処理前後のピークとRMSの図で比較できる。

## WAVのカットオフ変更前後を実測して図にする

Windowsで同じステレオWAVを257フレームと4,096フレームのブロックで処理し、ピークとRMSの比較図が一致した。図では200 Hzの音が維持され、8 kHzの音がカットオフを下げるにつれて弱まる。

## WAVのカットオフ変更をJSONでまとめて指定する

複数の変更を入力フレーム順に指定できる。3回の変更が同じ処理ブロックに入っても履歴が続き、CLIとローカルMCPのWAV出力が一致する。

## WAVの指定フレームでローパスのカットオフを変更する

WAV処理の途中でカットオフを切り替え、異なるブロック長とCLI・ローカルMCPで同じ出力を確認した。入力の終端以降を指定した場合は出力を作成しない。

## CとPythonの単体アプリからローパスのカットオフを変更する

C ABI 1のオプション機能として追加した。変更位置の前後で同じフィルターの履歴が続き、旧ライブラリでも固定カットオフの処理が利用できる。

## リージョンのゲイン変換を含むサイドチェーン試験を照合する

配布CIと同じNode.jsとPythonで、ストレッチ付きリージョンのゲインをFIR前に適用するケースの差を再現した。dBから振幅へ変換する比較には既存の数値許容差を適用し、各ホストの入力ダイジェストと保存・Undoのバイト照合を維持する。

## C++のローパスで履歴を保ったままカットオフを変更する

フィルターの同じインスタンスを使い、サンプル境界で12 kHzから6 kHzに変更した。変更後も前のサンプルの応答が続き、インターリーブとチャンネル別バッファーで出力が一致した。

## 拍子変更後の試聴を波形SVGで表示する

現行のWAV検査ツールでステレオ音声を13区間に分けて計測した。SVGの2つのチャンネルに対して、6/8がフレーム0、試聴の終端がフレーム308,571に描かれることを確認した。

## 拍子変更後に作曲した4小節をPortable DSPで試聴する

単体Coreを直接処理したWAVと、OSTFPをローカルMCP経由で処理したWAVが、48 kHz・24-bit PCMのステレオ308,571フレームで一致した。選んだ6/8の小節頭はフレーム0のマーカーに対応する。

## 4/4のイントロに続く6/8の4小節を作曲する

両SDKの作曲サンプルで、Source Tick 1920から6/8の4小節にコードとメロディー・ベース・ドラムを生成した。CoreとOSTFPの保存結果が一致し、前後の拍子、イントロのノート、OSTFPのミキサー経路と添付ファイルを保持することを確認した。

## 拍子が変わる曲の同じ小節に3パートを生成する

4/4のイントロに続く6/8の1小節で、メロディー2音、ベース2音、ドラム8打がSource Tick 1920からそろう。CoreとOSTFPの往復で拍子を保持し、小節途中の拍子変更や小節頭から外れた指定は拒否する。

## 拍子が変わる曲の中でHarmonyを4小節生成する

選んだ4小節が同じ対応拍子に収まる場合、曲の前後に拍子変更があってもHarmonyを生成できる。4/4のイントロに続く6/8の例では、CoreとOSTFPを開き直し、イントロのコードと拍子変更を保持したまま4つのコードを生成したことを確認する。

## OSTF ToolsのSQLiteチェックポイントを証跡から再検証する

SQLiteの参照試験で閉じたデータベースを証跡に含め、改訂番号、保存済みプロジェクトのバイト列、別プロジェクトの保持を照合する。LinuxとmacOSでは各環境の証跡をアップロード前に再検証し、別のLinuxジョブでも両方を照合する。

## OSTF Toolsの標準入出力試験をSQLiteの保存処理につなぐ

Python参照ホストを標準入出力のままSQLiteの保存処理で動かせる。プレビュー中は保存済みの改訂とバイト列を読み、適用とUndoでは改訂が一致するときだけ保存する。最終状態をCoreまたはOSTFPで出力し、JavaScriptホストとの試験で照合する。

## 標準入出力の編集試験で古いUndoによる上書きを防ぐ

編集の保存・再読込後に別の変更を保存するケースを、標準入出力の試験にも追加した。古いUndoの拒否と、新しいプロジェクトおよびUndo件数の保持をCoreとOSTFPの両方で確認する。Linux CIの外部アダプター版の52ケースは、成果物を取得してWindowsでも再検証した。

## 外部ホストでもOSTF Toolsの標準入出力試験を実行する

外部ホスト用アダプターからも、標準入出力の試験用Toolを呼び出せる。既存の独立したPython参照ホストを外部アダプターとして起動し、JavaScriptホストと照合する。前回のLinux CIの成果物は、ハッシュを照合してWindowsで52ケースを再検証した。

## OSTF Toolsの編集試験をLinuxとmacOSのCIに追加する

標準入出力でJavaScriptとPythonの参照ホストを動かし、プレビューの取り消し、適用、保存、再読込、Undoを検証する。LinuxとmacOSで保存した証跡を、別のLinuxジョブでホストを起動せず再検証する。

## OSTF Toolsのプレビューから適用と再読込までを照合する

適用前にプレビュー候補、保存状態、Undo件数を記録し、適用後に保存したスコアと再読込結果をプレビューの内容と照合する。CoreとOSTFPで、最後に一度のUndoで元の状態に戻ることも確認する。

## OSTF Toolsのプレビューを取り消しても保存状態が変わらないことを確認する

プレビュー専用の試験を任意で有効にできる。有効な編集案、プレビュー中の保存済みファイル、取り消し後の出力を照合し、Undo件数が変わらないことを確認する。保存した試験記録からも再検証できる。

## OSTF Toolsの編集要求と提案を元のスコアから照合する

実行時と再検証時に、元のスコア、選択範囲、試験ケースから期待する編集要求と提案を求めて照合する。両ホストで同じ誤りがあり、レポートのハッシュも一致する場合に検出できるようにした。

## OSTF Toolsの編集プロファイル試験を保存後に再検証する

2ホストの試験で、実際の編集要求・提案、保存済みのプロジェクト、再読込したスコア、Undo後の最終出力を任意で保持できる。保存したファイルと証跡レポートから、編集内容や最終状態をホストの再起動なしで照合する。

## nativeリージョンの波形を途中から読み出す

48 kHzのPlanと44.1 kHzのWAVを使い、実際のステレオPCM16を110フレーム読み出す試験を追加した。連続読み出しと順不同の区間読み出しを照合し、素材の切り出し終了後の無音とVisit反復での読み出し再開を確認する。

## Planの出力フレームからnativeリージョンの素材位置を求める

nativeリージョンでもPlanが返す分数のSource Tickを直接使える。48 kHzの出力と44.1 kHzの素材を使い、テンポ変更、Visitの反復、素材の切り出し終了を含む試験を両SDKに追加した。

## Planの正確なSource Tickをfitリージョンへ渡す

Planが返す分数を、数値に変換せずfitリージョンの素材フレーム計算へ渡せる。小数BPMから得た分数と、反復を含む110フレームの素材読み出しを両ホストの試験で照合する。分数の形式と精度上限はAPIリファレンスに記載した。

## 小数BPMとVisitの保存順を検証する

BPMに96.100000000000001と96.1を保存した2つのスコアで、出力フレームに対応する分数のSource Tickが異なることを照合した。VisitのJSON配列を逆順にしても、順序番号が同じなら結果は一致する。WindowsのJavaScript・PythonでProductionを含まないOSTFPを使って検証した。

## 有限Planの出力フレームから元のSource Tickを取得する

テンポ変更とVisitのジャンプを含む有限Planで、出力のサンプル位置を元のSource Tickへ分数で戻すAPIを追加した。48 kHzの試験では、反復直後のフレーム55がSource Tick 1/75に対応する。WindowsのJavaScript・Pythonで境界と110フレームの素材読み出しを照合した。

## 小数のSource Tickをまとめて素材フレームに変換する

fitリージョンの素材位置を、整数と分数のSource Tickを混ぜてまとめて取得できる。リージョンの探索は1回で、結果は入力順の既約分数。WindowsのJavaScript・Pythonで同値の分数、範囲外と検査上限の診断、実際の110フレームの素材読み出しを照合した。

## fitリージョンの素材フレーム位置を分数で取得する

指定したSource Tickに対応する素材フレームを丸めずに読むAPIを追加した。素材フレーム5から62フレームを3 Tickに割り当てた例では、開始から1 Tick後は77/3フレームになる。WindowsのJavaScript・Pythonで両方の音程方針、開始と終端の範囲、対象外の再生方式、参照先と検査予算の診断を照合した。

## 重なったAudio Regionの片方だけをミュートする

同じ検出元トラックでnativeとfitのリージョンを重ね、fitだけをミュートした。nativeは検出器に届き続け、共通のFIRには前のフレームのfit信号が1フレームだけ残る。WindowsのJavaScript・Pythonで110ステレオフレーム、反復、Visit上書き解除、保存とUndoを照合した。

## 検出経路のfit Audio Regionでゲインを保持する

曲の尺に合わせて再生するAudio Regionを、元の曲位置から素材の選択範囲へ割り当てた。再生速度に応じて音程が変わるfollowRateで線形ゲインを適用し、WindowsのJavaScript・Pythonで48 kHzの110フレーム、Visit上書き解除、保存とUndoを照合した。

## 検出ポートへ直結するAudio Regionの線形ゲインを検証する

Audio Regionのゲインを元の曲位置からフレームごとに求め、トラックのFIRエフェクトの入力に適用した。エフェクトの後に同じゲインを適用した場合と信号が異なることを確認した。WindowsのJavaScript・Pythonで48 kHzの110フレーム、反復とリージョン終端、別トラックのVisit上書き解除、保存とUndoを照合した。

## 検出経路にある通常Audio Regionのオートメーションを保持する

別トラックのVisit選択を変更しても、Compに属さないAudio Regionのゲインとミュートが同じ素材とSource Tickに適用される。WindowsのJavaScript・Pythonで48 kHzの110フレームを照合し、反復、リージョン終端、保存とUndoを検証した。

## Sendの有効化と送信元のミュートが同時に起きる場合を検証する

同じSource TickでSendを有効にして送信元をミュートすると、そのSendはミュート解除まで検出用Busへ信号を送らない。別経路からの信号は残る。WindowsのJavaScript・Pythonで48 kHzの110フレーム、Visit上書きの解除、保存とUndoを確認した。

## 連続したVisit内でミュートが効くフレームを照合する

1つの連続区間内にあるミュート点を、48 kHzの直接検出入力とBus経由で照合した。0始まりの24フレーム目でミュートになり、反復を開始する55フレーム目で解除され、79フレーム目で再びミュートになる。WindowsのJavaScript・Pythonで110フレームと保存・Undoを確認した。

## 検出経路のAudio TrackミュートをVisit編集で保持する

Audio Trackがステップ式ミュートに入ると、通常出力とSendから検出用Busへの信号が止まる。検出ポートに直接送る信号は側鎖のミュート設定に従う。WindowsのJavaScript・Pythonで110フレーム、Visitの上書き解除、保存とUndoを照合した。

## 上流Busのミュートと別トラックの検出信号を照合する

検出用Busが自身のミュートを検出信号へ適用しない設定でも、上流Busをミュートするとその経路の信号だけが止まる。別トラックの信号は残り、反復の冒頭で上流Busの信号が戻る。WindowsのJavaScript・Pythonで110フレーム、保存とUndoを照合した。

## 検出用BusのミュートをVisit編集で保持する

ステップ式のミュートを元の曲位置から評価する。Busの出力はミュートに従い、検出信号は `followMute: true` のときに止まる。同じ区間を繰り返すと、冒頭の保存値から再評価する。WindowsのJavaScript・Python参照ホストで110フレーム、保存とUndoを照合した。

## ステレオトラックからモノラルBusへの経路をVisit編集で保持する

ステレオとモノラルのトラックをモノラルの検出用Busへ送った。同じOSTFPで、左右の平均を使う場合と等電力の係数で合成する場合を、WindowsのJavaScript・Pythonで110フレーム照合した。保存とUndoで各トラックのチャンネル数と配線を保持し、ステレオ信号をモノラルの検出ポートへ直接つなぐ経路は拒否した。

## モノラルトラックからステレオBusへの経路をVisit編集で保持する

モノラルとステレオのトラックをステレオの検出用Busへ送った。同じOSTFPで、モノラル信号を左右へ等倍で送る場合と等電力パンを使う場合を、WindowsのJavaScript・Pythonで110フレーム照合した。保存とUndoでチャンネル数と配線を保持した。検出ポートへの直接接続ではチャンネル数の一致を引き続き検査する。

## モノラルの検出用BusをVisit編集で保持する

2本のモノラルトラックを1本のモノラルBusにまとめ、合流後にハードクリップをかけた。WindowsのJavaScript・Pythonで110フレームを照合し、両方の検出経路とバイパスを確認した。反復区間で片方を無音にしても、もう片方の信号は残った。保存とUndoでWAV素材と経路を保持した。

## Sendのゲインと有効状態をVisit編集で保持する

保存時は無効なSendを、再生中に有効にする例を検証した。元のSource Tickでオン・オフと段階式・線形のゲインを評価すると、ジャンプ先でSendが有効になり、反復の先頭で無効に戻った。WindowsのJavaScript・Pythonで110ステレオフレームを照合し、指定解除を保存しても両レーンを保持し、Undoで元のOSTFPを復元した。

## Sendで検出用Busへ送る経路をVisit編集で保持する

トラックのメイン出力をマスターに残し、Sendで検出用Busへ送る構成を検証した。WindowsのJavaScript・Pythonで110ステレオフレームを照合し、Sendのゲインはどちらの取り出し位置でも適用され、トラックのフェーダーとパンはフェーダー後のSendにだけかかることを確認した。ミュートやSend無効化でその枝だけが外れ、指定解除の保存とUndoでもSendとメイン出力を保持した。

## 入れ子のBusを通る検出経路をVisit編集で保持する

2本のトラックを内側のBusでまとめてクリップし、外側のBusで3本目と合流させた。内側のBusのフェーダー、パン、ミュートはその枝にだけ作用した。WindowsのJavaScript・Pythonで110ステレオフレームと保存・Undoを照合し、内側のオートメーションも保持した。循環する配線は拒否した。

## 3本以上のトラックが入る検出用BusをVisit編集で保持する

3本のトラックを直接つなぎ、3本目を右だけに送ってミュートすると2本の対照と一致することを確認した。WindowsのJavaScript・Pythonで、反復区間の無音指定、保存とUndo、同じBusの別々の取り出し位置を使う2台のコンプレッサーを照合した。検査上限を超える経路は編集を拒否した。

## 検出用Busで合流後にかけるエフェクトをVisit編集で保持する

2本のトラックを合流させてから、検出用Busにハードクリップをかけた。WindowsのJavaScript・Pythonで110ステレオフレームを照合し、各入力を別々にクリップした場合と信号が異なることを確認した。Busのエフェクトはフェーダー前後の両方に届き、Busのゲインとパンはフェーダー後にだけ反映された。指定解除の保存でルーティングとグラフを保持し、Undoで元のOSTFPを復元した。

## Bus入力の直列エフェクトをVisit編集で保持する

Busへ直接出力するトラックにゲインとハードクリップを直列に置き、順番を逆にすると検出信号が変わることを確認した。ゲインをバイパスするとハードクリップのみの対照と一致した。WindowsのJavaScript・Pythonで110ステレオフレームを照合し、反復区間の指定解除を保存してもエフェクト順とグラフを保持し、Undoで元のOSTFPを復元した。

## Bus入力のFIRで参照WAVとフィルター履歴を保持する

左右で係数が異なる2タップのWAVを、Busへ出力する片方のAudio TrackのFIRに割り当てた。WindowsのJavaScript・Pythonで、再生位置のジャンプと反復を含む110ステレオフレームを照合した。片方を無音にした反復区間では、FIRが直前のサンプルを1フレームだけ使い、もう片方は鳴り続けた。指定解除の保存とUndoでWAVのバイト列と紐付けを保持した。紐付けがない場合や検査上限を超えた場合は編集を拒否した。

## Bus入力のエフェクトとフェーダーの順番をVisit編集で保持する

Busへ直接出力するAudio Trackに対応するPortable DSPエフェクトを1個置けるようにした。WindowsのJavaScriptとPythonで、ハードクリップ、トラック側のゲインとパン、Busでの合流の順に処理し、110ステレオフレームを照合した。反復区間の指定解除でエフェクトのグラフと設定を保持し、Undoで元のOSTFPを復元した。

## Busへ入力するトラックのゲインとパンをVisit編集で保持する

Busへ直接つながるAudio Trackの段階式・線形オートメーションを合流前に適用し、両方の検出経路でそのトラックの信号だけが変わることを確認した。WindowsのJavaScript・Python参照ホストで110ステレオフレームを照合した。反復区間の指定解除は両SDKで同じ保存候補を生成し、Undoは元のOSTFPをバイト単位で復元した。

## BusのゲインとパンのオートメーションをVisit編集で保持する

サイドチェーンへ直接つながるBusのゲインとパンについて、段階式・線形オートメーションを元のSource Tickで照合した。WindowsのJavaScript・Pythonで110ステレオフレームを確認し、フェーダー後にだけ制御が反映されることを確かめた。反復区間の指定解除では両レーンと素材を保ったまま同じアーカイブを生成し、Undoで元のバイト列を復元した。

## Busのフェーダー前の信号とミュートの扱いを検証する

2本のAudio Trackを直接受けるBusでは、Visit編集時にフェーダー前の接続も保持できるようにした。WindowsのJavaScript・Python参照ホストで、フェーダー後にだけBusのゲインとパンがかかることを110ステレオフレームで照合した。Busをミュートするとマスターへの経路が閉じ、検出信号は接続の設定に従って維持または遮断された。検出信号を維持する接続で反復区間の指定解除を保存し、Undoで元のOSTFPを復元した。

## Bus経由のサイドチェーンを保ったままVisitのテイクを編集する

2本のステレオAudio TrackからBusへ直接出力する構成で、反復区間のテイク指定解除と明示的な無音を設定できるようにした。WindowsのJavaScript・Pythonで保存候補のバイト列が一致し、指定解除後は保存済みの既定テイクと同じ検出信号とコンプレッサー出力になった。改訂を確認して保存し、Undoで編集前のOSTFPをバイト単位で復元した。Busを入れ子にした場合は編集を拒否する。

## 2本のオーディオトラックからBus経由でサイドチェーンへ送る

保存済みOSTFPで、2本のオーディオトラックの出力をBusに送り、Busのフェーダー後の信号をコンプレッサーの検出器に渡した。反復区間で片方のテイクを差し替えると検出信号が変わり、そのテイクを無音にするともう片方の信号が残った。WindowsのJavaScriptとPythonの参照ホストで、全110ステレオフレームの検出信号とコンプレッサー出力を照合した。この検証の時点では、Visit編集APIはこのBus経路での指定解除を拒否していた。[再現テスト](../tools/check_production_wave_binding.py)

## 線形オートメーションの最初と最後の制御点を検証する

パンの最初の点へ到達するまでは保存値を使い、フェーダーの最後の点を越えたらその値を保持した。再生位置のジャンプと反復を含む全110フレームで、パンの変化が最初の点より前にかからないことと、フェーダーが最後の値を越えて変化しないことを確認した。保存・再読込・Undoでも両方のレーンを保持した。

## 線形フェーダーとパンをVisitのフレームで照合する

各出力フレームを元のSource Tickに対応付け、ゲインとパンの線形補間を照合した。再生位置が飛ぶと、カーブは移動先の時刻の値を使う。反復の開始時は、最初の出力フレームが参照する時刻から再開する。コンプ指定解除の保存・再読込・Undoで両方のレーンを保持した。

## 段階式フェーダーとパンを同じサイドチェーンで使う

各Visitでパンとフェーダーを元のSource Tickで評価した。フェーダーが半分から等倍へ変わる区間では、パンだけを変えた場合に比べてポストフェーダーの検出信号が2倍になった。プリフェーダーの信号は一致し、指定解除・保存・Undoで両方のレーンを保持した。

## Visitの元の時刻でサイドチェーンのパンを評価する

反復区間ごとに元のSource Tickで段階式のパンを評価した。再生位置が飛ぶと途中の設定が反映され、反復に戻ると最初の値が再び使われる。ポストフェーダーだけに変化が現れ、指定解除・保存・Undoでもオートメーションを保持した。

## 保存したパンをサイドチェーンの読み取り結果に加える

サイドチェーンの送信元から保存済みのパンを取得できるようにした。参考ホストのステレオバランスで、パンを右へ寄せるとポストフェーダーの左側だけが小さくなり、プリフェーダーの信号にはパンもフェーダーもかからないことを照合した。Visitの指定解除とUndoでも保存したパンを保持した。

## 左右別のWAV係数でサイドチェーンを処理する

ステレオWAVの指定範囲をチャンネル別のFIR係数として読み、各チャンネルの畳み込みと、コンプレッサーが左右に適用する共通ゲインを両SDKで照合した。Visitの指定解除と無音を試し、保存・UndoでWAVとルーティングを保持した。ステレオの係数が必要な設定でモノラルWAVを参照すると編集を拒否した。

## WAVの指定フレームを使うサイドチェーンのFIR

OSTFPに保存したWAVの途中から2フレームを係数として読み、インライン版と同じ出力を確認した。Visitの指定解除を保存してもWAVのバイト列を保持する。フレーム範囲、サンプルレート、チャンネル数が宣言と合わない場合は編集を拒否した。

## OSTFP内の係数ファイルを使うサイドチェーンのFIR

Manifestが参照する係数ファイルを使い、インライン係数と同じ検出信号とコンプレッサー出力を得た。Visitの指定解除を保存しても係数ファイルのバイト列を保持し、元のOSTFPをUndoで復元した。参照の欠落、係数の個数の不一致、非有限の係数は編集時に拒否した。

## FIRを経由するサイドチェーンでVisitの境目を検証する

2タップのFIRを通した検出信号を両SDKで照合した。再生位置が飛ぶ箇所と反復の境目で直前のサンプルが寄与し、2回目を無音に指定した場合も最初の1フレームだけその成分が残った。指定解除の保存・再読込・Undoと、係数が検証上限を超えた場合の拒否を確認した。

## 送信元のハードクリップとフェーダーの順序を検証する

固定ゲイン、ハードクリップ、フェーダーの順に処理してコンプレッサーへ送る経路を検証した。エフェクトの順序を入れ替えた場合や、先にフェーダーを適用した場合は検出信号が変わる。2回目のコンプ指定を解除しても、保存したエフェクトの順序と経路を保持する。

## 固定ゲインを通るサイドチェーンのVisit編集

送信元の固定ゲインをプリフェーダーとポストフェーダーの両方で適用した。参考ホストで4倍のゲイン、半分のフェーダー、エフェクトのバイパスを照合し、2回目のコンプ指定解除を保存・再読込・Undoした。

## 左右で異なる検出信号を使うサイドチェーンのVisit編集を検証する

ステレオの検出信号で、最初のVisitは左、2回目は右のピークが大きくなるようにした。両SDKで全110フレームを比較し、各フレームの最大ピークから計算した同じゲインが左右に適用されることを確認した。2回目の指定解除、無音、保存とUndoを検証し、ステレオの検出ポートにモノラルの経路をつないだ場合は編集を拒否した。

## サイドチェーン付きのVisit別Comp指定を解除する

反復の2回目だけに適用していたコンプ指定を解除しても、別のAudio Trackからコンプレッサーに送る経路を保持する。保存とUndoで元の経路を保ち、2回目の検出信号と出力の変化を検証する。必須の検出ポートへの接続が無効なら編集を拒否する。

## 外部の検出信号でPortable DSPコンプレッサーを実行する

直列レンダラーにポートIDと検出用PCMを渡せるようにした。Visitから組み立てた検出信号を使い、両SDKで全110フレームのコンプレッサー出力を照合した。誤ったポート、入力長の不一致、必須入力の欠落を拒否し、非有限のサンプルがあれば異常位置より前の完全なフレームを返すことを確認した。

## Visitごとにサイドチェーンへ送る検出信号を確認する

別のAudio TrackにあるPortable DSPコンプレッサーの検出ポートまで、保存済みのサイドチェーンをたどった。参考ホストがVisitで選ばれたWAVから入力信号を作り、プリ・ポストフェーダー、ミュート追従、接続無効、2回目だけ無音の結果を両SDKで照合した。各状態で検出信号の全110フレームが一致した。

## エフェクトチェーン付きのVisit別Comp編集を保存・Undoする

4スロットのエフェクトチェーンがあるOSTFPで、Comp指定の解除をプレビューして保存し、Undoで編集直前のOSTFPを復元した。両参考ホストは、競合する無音指定が先に保存された場合も含めて各版を開き直し、デバイス順、バイパス、DSPの参照、全110フレームのPCMを確認した。

## Visit再生でエフェクトの順序とバイパスを保持する

ゲイン、ハードクリップ、FIRを持つAudio Trackで、Visit別Compを編集しても、保存済みのデバイス順とバイパス指定を保持することを確認した。両参考ホストはその順序で処理し、バイパスしたスロットを通過させる。全110フレームが一致し、順序を入れ替えた場合やバイパスを解除した場合は出力が変わった。

## 繰り返すVisitの全区間を保存済みのFIRに通す

2回のVisitを通して出力時刻を連続させ、選択されたルームテイクを保存済みの2タップFIRに通した。再生位置が飛ぶ箇所と繰り返しの境目でも、直前のサンプルがFIR出力に寄与することを確認した。未処理のステレオトラックと合わせた全110フレームのPCMが、既定のテイク・別テイク・無音・指定解除の各状態で両SDK間で一致した。

## Audio TrackのPortable DSPエフェクトを保持してVisitを編集する

Audio Trackに割り当てたPortable DSPエフェクトを保持したまま、Visit別Compを指定・無音・解除できるようにした。参考ホストは保存済みのデバイスとグラフをたどって、選択されたWAVからVisit開始位置に対応する1フレームをFIRに渡した。両SDKで既定のテイク、別テイク、無音の出力が一致し、グラフとトラックのチャンネル数が合わない場合は編集を拒否した。

## FIR素材と証跡を保持してVisit別Compを保存・Undoする

固定WAVを使うFIRグラフ付きのOSTFPで、Visit別Compの変更を証跡付きで保存・Undoした。両参考ホストが保存後の版、Undoで戻した版、競合する編集が先に保存された版を開き直し、Compの選択とFIRの素材・出力を照合した。証跡を更新していても、DSP文書のProduction参照が古ければ再読込を拒否することを確認した。

## 独立したPortable DSPグラフを保持してVisitを編集する

Productionのデバイスに接続していない、メイン入力一つのゲイン・FIRグラフを含むOSTFPで、Visit別Compを指定・解除できるようにした。固定WAVを係数に使うFIRを両SDKで実行し、選択の前後で素材参照と出力サンプルが一致することを確認した。サイドチェーン入力や、必要なProduction参照がないグラフは編集時に拒否する。

## スコアを対象とするExpressionレーンを保持してVisitを編集する

曲全体やCoreトラックを対象とするSource TickのExpressionレーンを含むOSTFPで、Visit別Compの指定・解除に対応した。両SDKで編集前後にレーンを読み、対象と補間値が一致することを確認した。音声リージョンを直接参照するレーンは、出力との関係を確認する別の編集契約が必要になる。

## Visit別Compの変更を証跡付きで保存・Undoする

パッケージ証跡のあるOSTFPで、確認済みの原本を履歴に保持し、Compの指定・解除後のManifestに対して証跡を再発行できるようにした。付随文書のProduction参照を照合し、両参考ホストの保存・Undoから編集前のOSTFPをバイト単位で復元した。証跡の確認情報がない場合やIDが不足する場合も検証した。

## 付随文書を保持してVisit別Compを指定・解除する

ExpressionとPortable DSPが素材だけを参照するOSTFPで、VisitのComp指定と解除に対応した。既存のProduction参照を更新し、Productionへの参照を持たない文書は元のバイト列を保持する。共有素材、スコア、WAVを保持し、両SDKが同じOSTFPを出力することを確認した。

## Visitの無音指定を保存済みプロジェクトで解除・Undoする

JavaScriptとPythonの参考ホストで公開APIを使い、無音指定を解除した候補をプレビューしてSQLiteへ保存した。保存後は二回目のVisitで既定のルームテイクが鳴り、Undo後は解除前のOSTFPと無音指定が復元された。別テイクの指定が先に保存された場合、古い保存やUndoを拒否した。各状態で一回目のComp指定を保持し、全110フレームのステレオPCMを照合した。

## SDKからVisit別のCompを指定・解除する

TypeScriptとPythonの公開APIで、指定したVisitに別のCompや明示的な無音を保存する候補を作り、指定を解除してTake Groupの既定の選択に戻せるようにした。両SDKで同じOSTFPを生成し、別のVisitの指定とWAVを保持することを確認した。デバイスや付随文書を含むOSTFPの編集と、独立したDAWでの検証が残る。

## SDK内部でVisit別のComp選択を書き込む

TypeScriptとPythonの内部処理は、確認済みのOSTFPを照合して、指定したVisitに別のCompまたは明示的な無音を保存する候補を作る。初回の指定、別のVisitへの追記、既存の指定の置換を検証した。指定済みの値を再指定すると元のOSTFPを返す。対象はデバイスや付随文書がないProduction Sessionで、公開APIと付随文書を含む編集は次の段階で扱う。

## Visit別のComp選択をプレビュー・保存・Undoする

Pythonの参考ホストは、両方のVisitが既定のルームテイクを使うOSTFPから、二回目だけ別テイクを使う候補を作った。SQLiteでプレビュー後も保存状態が維持されること、同時編集後の古い保存とUndoを拒否すること、直前のOSTFPをバイト単位で復元できることを検証した。JavaScriptでも保存候補と履歴を開き、一回目の再生計画と両方のWAVを保持し、PCM全110フレームが一致した。この書き込みは検証用フィクスチャが担当する。汎用SDKライターと独立したDAWでの検証が残る。

## 繰り返しの二回目だけ別のルームテイクを使う

保存したVisit別のComp選択によって、二回目だけ別のルームテイクを再生した。両SDKで一回目の出力、Visit外の既定のComp、両方のWAVを保持し、参考ホストのステレオPCM全110フレームが一致した。

## 繰り返しの二回目だけルーム音声を無音にする

Audio Take Groupに保存したVisit別の無音指定を読み取り、一回目はステレオとルーム音声、二回目はステレオ音声だけを出力した。一回目の55フレームは通常の繰り返しと一致し、ルームWAVのバイト列は保持された。

## 繰り返すVisitで出力サンプルの時刻を引き継ぐ

同じ二つの音声区間を続けて再生した。両SDKは各Visitで同じ素材範囲と位相を返し、参考ホストはVisit間で同じ出力クロックを使った。二度目の先頭の小数フレーム位置を含め、ステレオPCM全110フレームが一致した。

## 有限Visitの途中で飛んでも元のフェードを保持する

元のタイムラインで1 Tickを飛ばす有限Visitを開き直し、切り替え後のPCMを照合した。両SDKの参考ホストはフェードを最初からかけ直さず、元のリージョン上の位置と小数フレームの位相を使って同じ55フレームを出力した。

## テンポ変更の途中にあるフェードをサンプル単位で照合する

ステレオのフェードインの途中で128 BPMから96 BPMに切り替わる音声を、両SDKを使う参考ホストで出力した。48 kHzのステレオPCM 86フレームが一致し、テンポ境界の前後、フェードの折り返し、終端直前のサンプルを期待値と照合した。

## 重なる音声リージョンのフェードをPCMで照合する

移動後の二つのリージョンを開き直し、保存済みの線形フェードを適用して加算した。48 kHzのステレオPCM 47フレームがJavaScriptとPythonで一致し、フェード開始・折り返し・終端付近のサンプルを期待値と照合した。

## 重なる音声リージョンの移動でフェード設定を保持する

通常の二つのリージョンを同じ区間に重ね、保存済みのフェードとWAVを両SDKで保持した。フェードの合計がリージョン長を超える場合は該当項目を示して拒否し、Audio Take Groupが管理するリージョンも編集対象外として確認した。

## テンポ変更をまたぐリージョン移動を保存してUndoする

128 BPMから96 BPMに変わる境界をまたぐようリージョンを移動した。両SDKでタイムラインの正確なフレーム位置と切り出したPCMを照合し、同じ改訂に対する保存、古い確定の拒否、Undoによる復元を参考ホストで検証した。

## 音声リージョンの開始位置を移動する

両SDKから、元のWAV範囲とリージョンの長さを保ったまま、開始位置をSource Tickで変更した保存候補を作成できるようにした。48 kHzの試験ではモノラル素材の開始が11250フレームから5625フレームに移り、ステレオの出力は維持された。

## 付随文書の参照更新と証拠の再発行を一度に照合する

同じ切り出しでExpressionのProduction参照を更新し、Production参照を持たないDSP文書をバイト単位で保持した。両SDKで新しい証拠が更新後のManifest宣言を指すことを確認し、履歴IDから切り出し前のOSTFPを復元した。

## 切り出し後にExpressionとDSPのProduction参照を更新する

資源宣言だけを持つExpressionとPortable DSPで、切り出し後のProductionを指すハッシュとManifestのハッシュを更新する。両SDKで再読込し、共有素材とWAVのバイト列を照合した。演奏表現レーンを持つ文書は個別の検討が必要なため、今回の操作では拒否する。

## 切り出しのプレビューと確定を同じ改訂に結び付ける

両SDKの参考ホストで、プレビューが保存済みデータを変更しないことを確認した。同じOSTFPの別の編集が先に保存されたときは古い確定を拒否する。確定済みの要求を再送すると元の保存結果を返し、現在の改訂は変更しない。

## 音声リージョンの切り出しを公開SDKから準備する

両SDKの公開入口から、束縛済みWAVの切り出し範囲を変更したOSTFPの保存候補を作成できるようにした。証拠付きの編集と、履歴を追加しない通常の編集を検証した。利用者が確認した候補の確定とUndoはホストが管理する。

## 音声リージョンの切り出しをSDK内部で保存候補にする

両SDKに、デバイスを使わないProductionで束縛済みのPCM WAVを対象にした内部処理を追加した。二つのフレーム項目と関連する照合情報を更新し、再読込して検証する。古い編集元、証拠の確認漏れ、素材範囲外の指定を拒否し、同じ切り出し範囲なら入力と同じバイト列を返す。

## 片方の音声リージョンだけを切り詰めて再読込する

参考ホストでモノラル側の切り出しを4フレームから3フレームに変更した。両SDKで再読込し、ステレオ側の配置とPCMを保持しながら、モノラル側の出力だけが意図どおり変わることを確認した。Python側では改訂を照合して保存とUndoも検証した。

## 再読込した二つのWAVから48 kHzのPCMを照合する

二つの束縛を持つOSTFPを開き直し、保存済みの切り出し範囲を出力した。参考処理では変換時に直前のサンプルを保持し、モノラルを左右に配った。両SDKで、素材間の無音を含むステレオPCMがバイト単位で一致した。

## 束縛した二つのWAVの配置を再読込する

配布版の両SDKでOSTFPを開き直し、44.1 kHzのステレオ素材と48 kHzのモノラル素材の出力先チャンネル、素材内の切り出し、タイムライン位置を一括で照合した。二つ目のWAVを束縛する前は、両リージョンを求める読み取りが未解決を返した。

## 二つのWAVを順に束縛して各段階を復元する

Windowsで配布版の両SDKを使い、同じOSTFPに二つのWAVを個別に束縛した。最終版の証拠文書で両方の束縛を照合し、それぞれの編集前のOSTFPを履歴IDからバイト単位で復元した。

## WAV束縛の保存とUndoでホスト改訂を照合する

Windowsで配布版の両SDKを使い、SQLiteに保存したOSTFPを再度開いて履歴から編集前のバイト列を復元した。保存やUndoが遅れた場合は、先に確定した改訂とデータを保持した。実際のDAWでの検証は引き続き必要。

## WAV束縛後のOSTFPを別ファイルに保存して復元する

外部WAVを束縛して別名で保存し、明示した履歴IDから元のOSTFPをバイト単位で復元した。Windowsで既存の出力先と未知の履歴IDを拒否することも確認した。次はホストの改訂付き保存とUndoへの接続を検証する。

## 元の証拠を履歴に残してWAVを束縛する

履歴IDと新しい証拠IDを明示すると、編集前のOSTFPを保存候補の履歴に収め、追加したWAVを参照する証拠文書を作成できる。再現性の判定は未確認とし、編集前の証拠は履歴からそのまま復元できる。

## 履歴内の証拠を保持してProduction WAVを束縛する

WAVを束縛したOSTFPから履歴プロジェクトを復元し、元の証拠を含むZIPがバイト単位で一致することを両SDKで確認した。現在のパッケージに付いた証拠は別途確認が必要なため、操作を拒否する。

## ExpressionとPortable DSPを保持してWAVを束縛する

Musical ExpressionとPortable DSPを含むOSTFPで、元のProduction WAVを追加できるようにした。二つの付随文書、ProductionとScoreへの照合情報、共有素材の束縛は保存候補にも保持される。

## プラグインを使わずにProduction WAVの束縛を検証する

二つの未束縛素材を持つOSTFPで、44.1 kHzのステレオWAV一つだけを束縛した。別の素材は未束縛のまま保持し、再読込後に音声リージョンが元のサンプルレートとフレーム数を参照することを確認した。先行するCLAP再束縛試験のGitHub成果物では、LinuxとWindowsで無効・有効の両経路の再オープン出力が、それぞれステレオ3,000フレームでバイト単位に一致した。

## 元のProduction WAVを両SDKで再束縛する

利用者が選んだ元のWAVを、未束縛のProduction素材IDに結び付けるSDK操作を追加した。CLAP参考試験では両SDKの保存候補をメンバー単位で照合し、元の音声で再オープンした。

## CLAPの検出用WAVを明示的に再束縛する

元のWAVを明示的に渡し、保存済みのハッシュと音声属性を照合してからManifestに束縛を追加する。無効な経路は無効のまま、有効な経路は元の検出音声で再生する。先行するゲイン編集試験では、LinuxとWindowsの保存後とUndo後の出力がそれぞれ完全一致した。

## 素材がない無効なCLAP経路のゲインを保存してUndoする

無効な検出経路のゲインを変更し、プレビュー、保存、再オープン、Undoを確認した。素材の未束縛状態を維持し、保存後もUndo後も同じ音声を出力する。先行する44.1 kHzの試験では、GitHubのLinux・macOS・Windowsで再オープンしたステレオ3,000フレームがバイト単位で一致した。

## 素材がない無効なCLAP検出経路を再オープンする

OSTFPのリージョンと素材IDを保持し、検出用WAVとManifestの素材束縛だけを外した。経路を無効にしたままなら、WAVがあるときと同じ主入力を出力する。同じ経路を有効にすると、素材がないため再生を拒否する。先行するWAVありの試験では、GitHubのLinuxとWindowsの出力が3,000フレームすべて一致した。

## 無効にしたCLAP検出経路を再オープンする

送信元をミュートせず、サイドチェインの経路だけを無効にして保存する。再オープン時は経路とポートの対応を照合し、コンプレッサーへ無音の検出信号を渡す。主入力のステレオ音声はそのまま出力される。先行するミュート追従試験のGitHub成果物では、LinuxとWindowsで追従する場合と追従しない場合の出力が、それぞれステレオ3,000フレームでバイト単位に一致した。

## CLAPの検出経路がミュートに追従する設定を検証する

送信元チャンネルをミュートしたOSTFPを二つ作り、ポストフェーダーの followMute だけを切り替える。追従する設定では検出信号が無音になり、追従しない設定ではミュート前と同じステレオ出力になる。先行するタップ位置のGitHub試験では、LinuxとWindowsでプリ／ポストそれぞれの再オープン出力3,000フレームがバイト単位で一致した。

## CLAPのプリ／ポストフェーダーを再オープンで照合する

同じリージョンを合成し、経路ゲインで振幅を半分にする。ポストフェーダーでは送信元チャンネルのゲインも適用し、さらに振幅を半分にする。両参考ホストと別プロセスの再オープンで、それぞれの出力を照合する。先行する44.1 kHzのGitHub試験では、LinuxとWindowsの成果物から再オープン要求を照合し、ステレオ3,000フレームがバイト単位で一致した。

## 保存したリージョンゲインでCLAPを再生する

主入力と後から重なる検出リージョンをそれぞれ半分の振幅にし、先に流れている検出リージョンは等倍で合成する。保存したゲインを再オープン時にも反映し、素材のハッシュとゲイン適用後の音声を照合する。

## 44.1 kHzで主入力と検出入力を再生する

44.1 kHzのWAVを含むOSTFPを追加した。素材とCLAPの処理を同じサンプルレートに設定し、リージョンの配置と50 msのリリースを両参考ホストで照合する。別プロセスで開き直した音声も検証する。OS間の比較工程にも44.1 kHzの再オープンを追加し、要求と出力PCMを照合する。先行のGitHub配布検証ではAPIの実例リンクの行番号が古く、CLAP比較の前に停止したため、TypeScriptとJavaScriptのリファレンスを再生成した。

## 別プロセスで開き直したCLAP出力をOS間で照合する

Linux・macOS・Windowsの比較に、ネイティブ主入力と検出入力を別プロセスで開き直した成果物を追加した。元のOSTFPから再オープン要求を再構成し、要求のハッシュ、入力のレイアウト、出力音声を照合する。

## 音声のレイアウトを明記して別プロセスで開き直す

CLAPの観測記録にサンプルレートとチャンネル順を追加した。別プロセスの参考アダプターが、主入力を左・右の順、検出入力をモノラルとする要求を受けてOSTFPを開き直す。結果の音声と入力の観測を照合し、左右が逆の指定を拒否する。

## CLAPのステレオ主入力を保存した位置に配置する

端数フレームの試験では、主入力を検出入力と同じ配置APIで読み、保存した範囲の外を無音にする。主入力と検出入力それぞれの切り出しと合成信号を記録し、出力音声とともにオフラインで照合する。

## ネイティブリージョンの配置を一括で取得する

両SDKに一括取得を追加した。要求順と重複IDを保ち、サンプルレートごとに各境界を一度だけ計算する。CLAPの参考ホストは複数の検出リージョンを一度の呼び出しで取得する。

## 保存したネイティブリージョンの配置をSDKから読む

両SDKに、リージョンIDから正確な開始・終端、サンプルレート、素材の切り出し範囲を取得するAPIを追加した。CLAPの参考ホストはこのAPIから配置を読み、一定テンポ、テンポ変更、端数フレームの各試験を実行する。

## サンプルの間に始まる検出リージョンを再生する

開始と終端がサンプルの間にある例を追加した。両参考ホストは元の位相を線形補間し、保存範囲の最後では範囲外の素材を読まない。観測記録には正確な境界と出力フレーム数を残す。

## テンポ変更をまたぐ検出リージョンを照合する

途中で128 BPMから96 BPMに変わるOSTFPを追加した。検出リージョンは48 kHzでフレーム750から始まり、変更なしの2250に対して変更ありでは2500で終わる。両SDKの参考ホストとオフライン検証で、素材が保存されたサンプルレートのまま再生されることを照合した。

## 複数リージョンの検出信号を3つのOSで照合する

Linux・macOS・Windowsの比較ジョブに、重なるリージョンを含むCLAPの成果物を追加した。各成果物をオフラインで検証し、切り出しと配置、合成した検出信号、ステレオ出力を照合する。出力の最大サンプル差はOSごとに記録する。

## 複数リージョンの実CLAP出力をオフラインで検証する

書き出したOSTFPから素材の切り出しと検出信号を再構成し、観測記録およびステレオ出力をCLAPの起動なしで照合できるようにした。Windowsで3,000フレームを確認し、位置の違う切り出し、ミュートを解除して詰め直したOSTFP、合成信号や出力音声の改変を拒否した。

## 重なる検出リージョンを2つの参考ホストで照合する

JavaScriptの参考ホストも同じOSTFPを開き、リージョンの位置と切り出した素材を独立に解決するようにした。Pythonの試験と、各切り出しのハッシュ、合成した検出信号、実CLAPのステレオ出力を照合する。照合用にOSTFP、音声、観測JSONを書き出す。

## 重なるオーディオリージョンをCLAPの検出入力に送る

Pythonの参考ホストで、OSTFPに記録された位置と素材の切り出し範囲から、重なるリージョンを合成した。ミュートしたリージョンは合成から外し、素材範囲が先に尽きたリージョンはそこで無音にした。実CLAPでステレオ出力を照合する試験を追加した。

## デバイスに接続したサイドチェーンを一覧する

両SDKで、保存済みのデバイスIDからサイドチェーン接続を記録順に取得できるようにした。無効な設定も一覧に含め、CLAPとAUの参照ホストはこの一覧から対象を選ぶ。前回のGitHub CIで見つかったPortable DSPマニュアルの見出しリンクを日本語・スペイン語・簡体字中国語で補った。

## 保存済みサイドチェーンの設定をSDKから読む

両SDKに、接続IDから送信元と送信先、保存済みのゲイン、タップ位置、ミュート設定を読むAPIを追加した。WindowsのCLAP参照試験ではタップとミュートの各ケースを照合した。macOSで生成したAUのゲイン編集と両方の再読込結果もWindowsで再検証した。

## AUのゲイン変更と元の状態をオフラインで照合する

AUを起動せずに、両SDKが作成したOSTFP、ゲイン変更後の再読込、元のOSTFPの再読込を一緒に検証するコマンドを追加した。Windowsの模擬試験では、TypeScript側の編集ファイルを差し替えた場合と、変更後の音声記録を元の再読込結果として渡した場合を拒否した。

## 保存したAUの検出ゲインを開き直して比較する

macOSの別プロセス試験で保存したAUの照合結果を取得し、Windowsで再検証した。両SDKで同じAU接続ゲインを保存し、変更後と元のOSTFPを開き直す試験を追加した。Windowsの模擬プローブでは、約6.02 dB下げると検出信号が半分になり、状態素材とWAVが保持されることを確認した。変更後の実AUの音声はmacOSで確認する。

## 別プロセスで取得したAUの音声と接続を照合する

macOSのCIから実AUの成果物を取得し、WindowsでOSTFP、照合記録、出力4サンプルを再検証した。別プロセスでアダプターを呼び、同じファイルと照合結果を再検証するCLIを追加した。Windowsでは模擬アダプターで、入力の書き換え、ポートの違い、照合結果の変更が拒否された。

## AUの入力範囲と出力の検証結果を保存する

macOSで、保存済みWAVから切り出したメイン音声と検出信号を実AUに渡し、4サンプルの出力を確認した。OSTFP、出力PCM、ポートと素材の照合記録を出力し、オフラインで再検証する手順を追加した。Windowsの模擬プローブでは、入力範囲、ポート、状態素材または出力を変えた記録を拒否した。

## 保存済みWAVをAUのメイン入力と補助入力に渡す

macOSのCIで実AUの補助入力を照合し、4サンプルの出力を確認した。追加した試験では、OSTFPに保存した2つのWAVから異なる開始フレームで4サンプルずつ切り出し、メイン入力と補助入力に渡す。Windowsでは模擬プローブで切り出しと両SDKの照合を確認した。追加分のネイティブ再生はmacOSで検証する。

## AUの補助入力を検証する参照試験を追加する

AUv3の参照モジュールに別IDの補助入力版を追加し、保存した状態を開き直して両SDKで照合する試験をmacOSのCIに接続した。Windowsでは模擬プローブでPythonとJavaScriptの検証経路を通過した。実AUのビルドと音声比較はmacOSで確認する。

## VST3の補助入力を保存済みサイドチェーンと照合する

Windowsの参照ホストでVST3を開き直し、実際のモノラル補助入力を両SDKで照合した。モノラルの送信元は一致し、ステレオの送信元とメイン入力は拒否された。VST3に補助信号を渡した4サンプルと、既存のゲイン試験も一致した。

## 保存済みサイドチェーンを実際の入力ポートと照合する

TypeScriptとPythonのSDKで、ホストが観測したプラグイン、ポートID、チャンネル数を保存済み接続と照合できるようにした。Windowsで実CLAPを使って一致・幅の不一致・無効な接続を確認した。VST3とAUのライブ接続は未検証。

## 検出入力のチャンネル数を接続前に確認する

保存上はステレオの送信元を実CLAPのモノラル検出入力につなごうとする例を追加した。WindowsでPythonとJavaScriptの参照再生が音声処理前に拒否すること、およびオフラインの検証でも拒否することを確認した。正常な4,500フレームの再生と保存の照合も通過した。

## 複数のサイドチェーン接続から一つを編集する

同じCLAPエフェクトの2つのインスタンスに接続を保存した。WindowsでTypeScriptとPythonの出力を照合し、2番目の接続だけが変わることを確認した。無効な1番目の接続は保存値を保持し、再読込後も検出入力は無音で、ステレオ出力は元の入力と一致した。

## サイドチェーンの保存済みゲインを検証する

保存済み接続のゲインが数値以外、または範囲外の場合は、両SDKで変更を拒否するようにした。通常の編集に加え、不正な型と範囲外の保存値を参照試験に追加した。

## SDKからサイドチェーンの接続ゲインを保存する

TypeScriptとPythonに、OSTFP内のサイドチェーン接続ゲインを変更するAPIを追加した。Windowsで両SDKの出力をメンバー単位で照合し、実CLAPで開き直した4,500フレームの出力が独立計算と一致した。次はGitHubの3 OSの参照ジョブで同じ編集を確認する。正式リリースは保留。

## 保存したサイドチェーンの接続ゲインを編集する

Windowsの参照ホストで検出入力の接続ゲインを約6.02 dB下げて保存した。開き直すと検出信号の振幅が半分になり、CLAPの出力は独立計算と一致した。スコア、WAV、プラグイン状態はバイト単位で保持され、古い改訂と別デバイスに対する変更を拒否した。正式リリースは保留。

## CLAPサイドチェーンの再生結果をOS間で照合する

GitHubで生成したLinuxの記録と手元のWindowsの記録を比較した。変更前、保存後、アダプター再読込の各4500フレームは、左右ともバイト単位で一致した。保存内容と接続も一致した。3つのOSの成果物を集約して比較するCIジョブを追加した。正式リリースは保留。

## CLAPの保存と再読込を3つのOSで共通検証する

参照再生とホストアダプターの保存・再読込を検査する共通手順をLinux、macOS、WindowsのCIに接続した。Windowsの手元では共通手順が通過し、保存したOSTFP、4500フレームのPCM、接続記録と照合記録を出力した。ほかのOSの新しいジョブはGitHubで確認する。正式リリースは保留。

## CLAPの保存と再読込をホストアダプターで自動実行する

WindowsでJavaScript参照アダプターを保存と再読込で別々に起動した。アダプターが保存したOSTFP、4500フレームのPCMと接続記録を照合し、入力コピーを書き換えた場合は拒否した。GitHubの自動検証に実行結果の出力を追加した。正式リリースは保留。

## ホストによるOSTFPの保存と再読込を照合する

Windowsの参照試験で、ZIP内の並び替えを含む保存後のOSTFPを開き直し、提出されたアーカイブと4500フレームのPCMが期待したCLAP設定の変更と一致することを確認した。変更前の音声や、編集対象外のミキサーゲインを含む保存は拒否した。正式リリースは保留。

## CLAPの変更前と保存後を別プロセスで照合する

Windowsの参照ホストでOSTF Toolsからしきい値と圧縮比を編集し、状態をOSTFPへ保存した。新しいプロセスで再読込し、変更前後それぞれ4500フレームが期待した音声と一致し、サイドチェーン接続と音声素材が保持されることを確認した。変更前の音声や記録を保存後として流用した場合は拒否した。正式リリースは保留。

## CLAPの実ポートと素材参照を接続記録で照合する

WindowsのJavaScript参照ホストがCLAPを起動し、実際に使った検出ポート、送信元、状態、2つのWAV区間と出力PCMを記録した。検査ツールはOSTFPと照合し、PCMが同じでもポートや対象のID、素材の切り出し範囲、出力の識別情報が異なる記録を拒否した。正式リリースは保留。

## ホストのCLAP出力と入力OSTFPを照合記録に残す

WindowsでJavaScript参照ホストの出力を採取し、ホスト名、ビルド、入力OSTFPとPCMの識別情報を含む照合記録を生成した。別の入力OSTFPや、経路復元を検証済みに変更した記録を再照合で拒否した。PCMの一致は記録し、DAW内部の経路復元は未検証とした。正式リリースは保留。

## 第三者ホスト向けにCLAP再生の検証セットを出力する

Windowsの参照ホストで入力OSTFP、参照PCM、照合記録を出力した。プラグインを起動しない検査で保存経路と素材をたどり、4500フレームの出力を独立計算と照合した。PCMを書き換えると、ハッシュを更新した場合も拒否した。GitHubの自動検証に参照セットの出力を追加した。正式リリースは保留。

## CLAP不在時の3つの方針を照合する

Windowsの参照ホストで、主入力の再生、無音、プレビュー保留をそれぞれ保存済みの方針に従って確認した。同じ表示名でIDが異なる候補と、IDが同じで形式が異なる候補は選ばれなかった。各方針でスコアタイトルの編集後も状態と接続が保持され、元のCLAPを読み込むと同じ処理音を再現した。状態の回帰試験7件が通過した。正式リリースは保留。

## CLAPが利用できない環境でOSTFPを編集する

Windowsの参照ホストで、プラグインの不在を報告し、保存済みのバイパス方針に従って主入力をそのままプレビューした。スコアのタイトルを変更してOSTFPを保存しても、プラグイン状態、接続、音声素材は保持された。新しいCLAPプロセスで復元すると元の処理音とサンプル単位で一致した。状態の回帰試験7件が通過した。正式リリースは保留。

## JavaScriptとPythonで同じCLAP入力を復元する

Windowsで両SDKが同じOSTFPから主入力と検出入力のWAV区間を独立に解決した。接続情報と切り出した素材が一致し、それぞれ別のCLAPプロセスで再生した4500フレームのステレオ出力もバイト単位で一致した。状態の回帰試験7件が通過した。正式リリースは保留。

## CLAPの主入力と検出入力を別々の素材から復元する

Windowsの参照ホストで、OSTFP内のステレオWAVとモノWAVをそれぞれ異なる保存開始位置から4500フレーム復元した。波形が異なる左右の主入力を使い、一括処理と分割処理がサンプル単位で一致し、回復後は保存した主入力の左右に戻ることを確認した。CLAPの15試験と状態の7回帰試験が通過した。正式リリースは保留。

## CLAPサイドチェーンのリリースを複数ブロックで照合する

Windowsの参照ホストで保存したWAVリージョンから4500フレームの検出信号を再生した。検出信号が止まる位置で区切り、後続を127フレームずつ処理した結果は、一括処理とサンプル単位で一致した。独立計算した減衰と回復に両チャンネルが一致し、最後には元の音量に戻った。CLAPの15試験と状態の7回帰試験が通過した。正式リリースは保留。

## CLAPサイドチェーンのフェーダーとミュートを照合する

Windowsの参照ホストで6つのOSTFPを開き直し、プリ／ポストフェーダーと接続ゲインの違いを両チャンネルの出力で確認した。ミュート追従では検出入力が無音になり、追従を外すと信号が残った。無効な接続も無音になった。状態の回帰試験7件が通過した。正式リリースは保留。

## 保存したCLAPサイドチェーンの入力を復元する

Windowsの参照ホストで、OSTFPの接続と素材参照からモノWAVの1フレームを解決し、実際のCLAPポートに渡した。ポートIDが異なる場合は拒否し、未接続のインスタンスには無音を渡した。保存とUndoの後で出力を照合し、CLAPの15試験と状態の7回帰試験が通過した。正式リリースは保留。

## CLAPサイドチェーンの設定をOSTFPで再現する

Windowsの参照ホストで、同じミキサーチャンネルの2つのCLAPインスタンスをデバイスIDで識別し、編集した一方の設定をOSTFPに保存した。新しいプロセスでそれぞれの設定と音声出力を再現した。スコア、WAV、もう一方の設定はバイト単位で保持され、UndoではZIP原本が戻った。CLAPの15試験と状態の7回帰試験が通過した。正式リリースは保留。

## OSTF ToolsからCLAPサイドチェーンを操作する

Windowsの参照ホストで実際のCLAPコンプレッサーからしきい値と圧縮比を読み込み、OSTF Toolsのカタログに公開した。プレビューでは設定と音声を保持し、選択したパラメーターの適用とUndoで、検出信号があるときの減衰が9 dBと13.5 dBの間で変化した。無音の検出入力では主入力がそのまま出力された。CLAPの15試験が通過した。正式リリースは保留。

## CLAPサイドチェーンの処理中に設定を読み込む

Windowsの参照ホストで、音声処理の途中に同じ保存設定を読み込んだ。処理中のブロックはオートメーションどおり3 dB減衰し、次のブロックは読み込んだ設定で6 dB減衰した。ホストに通知された設定値も読み込んだ値と一致し、CLAPの15試験が通過した。正式リリースは保留。

## CLAPサイドチェーンを別インスタンスで再現する

Windowsの参照ホストで、保存したしきい値と圧縮比を新しいCLAPインスタンスへ読み込んだ。同じ主入力と検出信号をまとめて処理しても分割して処理しても、両インスタンスの出力はC++の直接処理とサンプル単位で一致した。CLAPの15試験が通過した。正式リリースは保留。

## CLAPサイドチェーンのしきい値と比率を調整する

CLAPホストにしきい値と圧縮比を公開した。変更は指定フレームで適用し、検出エンベロープは引き継ぐ。設定の保存と再読込、同じ位置での複数の変更、処理エラー時の設定保持を参照ホストで確認した。正式リリースは保留。

## CLAPホストでサイドチェーンを試す

Portable DSPの独立CLAP例に、ステレオの主入力とモノの検出入力を持つコンプレッサーを追加した。参照ホストで、検出入力による音量変化、ブロック分割、上書き処理、不正な接続の拒否をC++の直接処理と照合した。正式リリースは保留。

## 2本のWAVでサイドチェーンを実行する

単体のWAVコンプレッサーに、音楽と検出信号を別ファイルで入力する機能を追加した。WindowsでPCM16・PCM24の混在、ブロック長を変えた場合の出力一致、サンプルレートや長さの不一致と途中で切れた検出WAVの拒否を確認した。正式リリースは保留。

## Pythonからサイドチェーンを使う

Portable DSPの単体Pythonコンプレッサーにインターリーブとチャンネル別のサイドチェーンを追加した。Windowsで連続処理と形式切り替えの一致、不正な経路での状態保持、旧DLLで従来の圧縮を続けられることを確認した。正式リリースは保留。

## C ABIからサイドチェーンを使う

Portable DSPのC ABI 1に、インターリーブとチャンネル別のサイドチェーン処理を追加した。対応機能IDで呼び出しを選べる。Windowsの独立Cサンプルでは、途中で形式を切り替えた結果が通常の通し処理と一致し、入力の重複や不正な値の後も状態が維持された。正式リリースは保留。

## チャンネル別バッファーでサイドチェーンを使う

Portable DSPのC++コンプレッサーがチャンネル別の処理対象と検出信号を受け取れるようにした。Windowsで、インターリーブからチャンネル別へ途中で切り替えた結果が通し処理と一致した。検出信号と出力の重複や不正な値は、音声や状態を変更せずに拒否した。正式リリースは保留。

## 独立C++コンプレッサーでサイドチェーンを使う

別のモノまたはステレオの信号で、処理対象の音量を下げる機能をPortable DSPのC++コンプレッサーに追加した。Windowsの試験では、ブロックを分割して検出入力をモノからステレオへ切り替えても結果が一致し、不正な入力で音声や状態が変わらないことを確認した。正式リリースは保留。

## OSTFPの処理前後を同じ時間軸で比較する

OSTFPに紐付いた元WAVと再処理後のWAVを、同じ384フレーム区間で計測する例を追加した。Windowsで両音声のピークとRMSを176区間すべてで独立に照合した。SVGは共通の時間軸と振幅スケールで比較し、JSONには計測値とファイルのSHA-256を記録する。正式リリースは保留。

## OSTFPの再現音をWAVで試聴する

OSTFPを開き直して処理した音をPCM24の `output.wav` に出力するようにした。WindowsでJavaScriptの再処理結果と全サンプルを照合し、独立したWAV検査ツールとも384フレーム単位の176区間でピークが一致した。比較記録のハッシュも更新したWAV改変を検出した。正式リリースは保留。

## 同梱WAVから両SDKが独立にPCMを読み込む

JavaScriptもOSTFPのCoreリソースを解決し、同梱のPCM24 WAVからFloat64入力を生成するようにした。Windowsで両SDKの入力と出力が全バイト一致した。比較用入力の改変、PCM16への差し替え、Coreリソースの紐付け欠落を拒否した。正式リリースは保留。

## 試聴WAVとエフェクトをOSTFPから再現する

試聴WAVと880 Hzのハイパス、線形ゲイン0.5を同じOSTFPに保存する例を追加した。Windowsで67,584ステレオフレームを再計算し、PythonとJavaScriptのFloat64出力は全バイト一致した。単体WAV処理との差は最大1 PCM24コードだった。両SDKのパッケージ検査は診断なし。LinuxのGitHub Actionsに同じ比較を追加した。正式リリースは保留。

## 試聴WAVのハイパスとゲインを実測で照合する

CLAPの試聴WAVに880 Hzのハイパスと線形ゲイン0.5を適用し、処理前後のピークを同じ軸に描いた。Windowsでは最後のA4の出力RMSが入力の22.28%で、計算値は22.35%だった。正式リリースは保留。

## ノート図とWAVの実測ピークを同じ軸で確認する

試聴版のPCM24 WAVから384フレームごとの最大絶対振幅を測り、ノート図の同じフレーム軸に重ねた。Windowsで176区間を独立したWAV検査ツールと照合し、和音の後と最後のチョーク後の無音も確認した。正式リリースは保留。

## 試聴版のノートイベントをフレーム軸で図示する

WAV比較で使うノートプログラムから、発音、音程とゲインの変更、リリース、チョークのフレーム位置を表示するSVGを生成した。マニュアルに試聴版の図を掲載し、GitHub検証で同じ図を再生成して照合する。正式リリースは保留。

## CLAPとC ABIの演奏を試聴できる長さに伸ばす

ノートの間隔と長さを伸ばした1.408秒の試聴版を追加した。WindowsでCLAPとC ABIの67,584ステレオフレームを比較し、PCM16とPCM24のそれぞれでWAVファイルが一致した。正式リリースは保留。

## CLAPとC ABIで同じ演奏をWAVにする

発音中の音量・音程変更やチョークを含む640フレームの演奏を、CLAPとC ABIで異なるブロックサイズに分けて処理した。WindowsでPCM16とPCM24の両チャンネルが全サンプル一致した。正式リリースは保留。

## CLAPのブロック分割と終了通知の再送を照合する

同じ640フレームを3通りに分割し、両チャンネルの波形と5件の終了通知を比較する。追加の実行では同時の2件のうち1件だけを一時的に拒否し、該当の通知だけが次のブロックで返ることを確かめる。前回のGitHubのGCC・MSVCビルドで拒否された試験コードも修正した。正式リリースは保留。

## ノートオンと同時のCLAP演奏表現を検証する

同じフレームの音程と音量を、到着順にかかわらず発音開始時の音程とアタックに反映する。イベントを64フレームでまとめて送る場合と、16・48フレームに分けて送る場合を照合し、同じフレームの2件の終了通知も確認した。正式リリースは保留。

## CLAPノートIDで同じキーの重なりを区別する

CLAPネイティブのノートイベントを使う8音の参照音源を追加した。同じキーの2音に個別の音程と音量を適用し、リリースやチョークの終了通知が元のノートIDに戻ることを参考ホストで照合した。正式リリースは保留。

## CLAP参照音源で一音の音程を変更する

単音と8音のCLAP参照音源で、発音中のノートに半音単位の音程補正を追加した。チャンネルのピッチベンドとの合成、別チャンネルの同じキーへの影響がないこと、ノートオンでの補正リセット、不正な値を含むブロックの取り消しをWindowsで照合した。正式リリースは保留。

## 和音の一音に演奏表現を適用する

発音中のE4だけにゲイン変更とF4への音程変更を加えるWAVサンプルを追加した。異なるブロック境界で処理した独立C++とC ABIをWindowsで照合し、PCM16・PCM24の全49,152ステレオフレームが量子化の1段階以内で一致した。正式リリースは保留。

## 独立C++とC ABIの和音WAVを比較する

Windowsで同じ3音の和音を両経路から書き出し、PCM16とPCM24の全49,152ステレオフレームが量子化の1段階以内で一致した。配布ZIPを使う3 OSの検証に比較を追加した。ホスト上の結果確認は進行中。正式リリースは保留。

## 独立C++の和音をPCM24でも書き出す

和音サンプルで3バイト格納のPCM24を選べるようにした。同じ演奏をPCM16とPCM24で読み直し、フレーム数、音の位置、PCM16ではゼロになる微小なサンプルの保持を照合する。正式リリースは保留。

## 配布ZIPから和音とWAVツールの試験を実行する

Linux、macOS、Windowsの配布ZIP試験で、インストール済みライブラリを使う独立サンプルに和音WAVとWAVツールの両試験が登録されていることを確認する。正式リリースは保留。

## 独立C++の和音サンプルから再生用WAVを書き出す

和音サンプルから48 kHzステレオのPCM16 WAVを書き出す。既存のWAVツールとヘッダー生成や新規ファイル作成を共有する。出力を読み直し、各音の位置、リリース後の無音、既存ファイルの保持を検証する。正式リリースは保留。

## 独立C++の和音サンプルでボイスプールの分割処理を照合する

和音のイベント列をボイスプールに渡し、一括処理と8フレーム、17フレーム単位の処理を比較する。境界上のイベントは次のブロックで処理し、各ボイスを個別に合成した結果とサンプル単位で照合する。正式リリースは保留。

## CLAP参照ホストをWindows標準の検索パスで起動する

MinGWでビルドするCLAP参照ホストにもコンパイラのランタイムを静的リンクした。Windowsの標準ディレクトリだけを検索する環境で、参照ホストと独立バリデーターを実行する。正式リリースは保留。

## 先読みリミッターのブロック分割を照合する

CLAPの参照ホストで、48 kHzと44.1 kHzのステレオ入力を一定長と不揃いなブロックに分け、出力をサンプル単位で比較する。入出力に同じバッファーを使った場合も照合する。正式リリースは保留。

## 試聴結果と計測SVGに拍子変更を示す

試聴範囲内の拍子変更について、Source Tickと正確な音声フレーム位置をスコアクロックへ出力する。計測SVGにも変更後の拍子を示し、テンポ変更と同じ位置ではマーカーを共有する。正式リリースは保留。

## 拍子が変わるスコアを小節番号で試聴する

小節境界で拍子が変わるスコアでは、試聴範囲を通しの小節番号または表示小節番号から求める。6/8から4/4へ切り替わる例でSource Tick指定と照合する。正式リリースは保留。

## 拍子が変わるスコアをSource Tickで区間試聴する

通常の試聴とMCP経由の試聴で、Source Tickの開始と終了を指定できる。ノートが区間に収まることを確認し、音声フレーム位置はテンポマップから求める。正式リリースは保留。

## 試聴WAVのヘッダーと最終フレームを検査する

フレーズ試聴の書き出し後にWAV本体を開き、ヘッダーの形式とフレーム数を照合する。最終PCMフレームを読み、ヘッダーに正しいフレーム数があっても末尾が欠けたファイルを検出する。正式リリースは保留。

## 試聴WAVの応答を要求した形式と照合する

フレーズ試聴クライアントで、WAVの名前、フレーム数、サンプルレート、チャンネル数、PCMビット深度を応答と照合する。食い違う応答はエラーとし、比較中なら次の書き出しへ進まない。ビット深度を省略する従来のPCM16応答も試験する。正式リリースは保留。

## 指定したクリップを含むOSTFPを再読込して試聴する

6/8の第2小節を2小節にまたがるクリップに生成し、OSTFPの保存後に開き直す試験を追加した。通常のクリップ配置と同じ試聴イベントとPCM24 WAVが得られ、ルーティングと添付ファイルも保存されることを確認する。正式リリースは保留。

## 後続小節で指定したクリップを自動選択から外す

4小節の作曲例で、後続小節に明示指定されたクリップは先行小節の自動選択から除外する。別の空クリップがあれば既存の規則で選び、すべて指定済みなら対象の小節とトラックを報告する。正式リリースは保留。

## 生成先クリップの重複を作曲前に検出する

4小節の作曲例で、同じパート内に同じクリップIDが指定された場合は、作曲せずにパート名と該当する小節番号を表示する。単体CoreとOSTFPで、2小節を覆うクリップの重複指定を拒否し、入力のバイトを保持する試験を追加した。正式リリースは保留。

## 作曲前に各小節の候補クリップを確認する

両SDKのオフライン作曲例に `--list-clips` を追加した。選んだトラックの候補IDと小節ごとのSource Tick範囲を表示する。Windowsの比較試験では、単体CoreとOSTFPで同じ一覧が得られ、無効なクリップは候補に入らず、入力のバイトも変わらなかった。正式リリースは保留。

## 4小節の作曲で生成先クリップIDを指定する

両SDKのオフライン作曲例が `--clip-map` のJSONで小節ごとの生成先クリップを受け取る。対象の条件を確認し、未指定の小節は従来どおりに選ぶ。CoreとOSTFPの生成先を照合し、別の小節のクリップを指定すると出力を作成せず停止することを検証した。正式リリースは保留。

## 作曲例が条件を満たす空クリップを選ぶようにする

両SDKの作曲例で、既定IDのクリップにも有効・空・小節全体を覆う条件を適用した。既定が使えないときは同じトラックの代替候補が1つの場合に選ぶ。候補が複数ある場合と、対象小節に既存ノートがある場合の拒否を検証した。正式リリースは保留。

## ルーティング付きOSTFPの生成からPCM24試聴までを照合する

6/8のテンプレートをルーティング付きOSTFPに入れて4小節を生成し、開き直したスコアと添付素材、Productionルーティングを確認した。第2小節の試聴イベントとPCM24 WAVは、単体Coreの場合と一致した。正式リリースは保留。

## 作曲結果を新しいファイルへ保存して試聴する

オフライン作曲例に `--output` を追加した。両SDKで既存の保存先を上書きせず、最終小節の生成に失敗した場合は出力を作成しない。生成したOSTFPと単体Coreを同じ条件で試聴し、書き出したPCM24を照合した。APIリファレンスのサンプル参照行を再生成した。正式リリースは保留。

## 既存OSTFPの4小節をルーティング付きで生成する

両SDKのオフライン作曲例が既存OSTFPを入力し、Harmonyと4小節のPhraseを順に反映できる。Windowsで両実装の出力バイト、単体Coreのスコア、Productionのルーティングと添付素材の保持を確認した。最終小節で失敗すると標準出力に中間成果物を出さない。正式リリースは保留。

## フレーズ比較の2つの試聴を同じMCP接続で書き出す

フレーズ比較がボイスプールを一度だけ確認し、同じ接続に2つの試聴プログラムと別のWAV名を順に渡す。比較結果は両方の書き出しを終えてから計測する。正式リリースは保留。

## フレーズ試聴のピークとRMSを範囲全体で比較する

MCPのフレーズ試聴例に `--compare-summary-only` を追加した。2つの試聴WAVを一時ファイルとして書き出し、ローカルWAVサマリーでピーク差とRMS差を取得する。窓ごとのピーク位置とSVGは区間測定で取得できる。正式リリースは保留。

## プラナーWAV比較からMCPの範囲サマリーを利用する

サマリーモードの比較クライアントが、解析サーバーの公開ツールを確認して範囲サマリーを要求する。従来のサーバーでは1つの窓を使って同じ結果を返す。どちらも独立に計測したピークを書き出し結果と照合する。正式リリースは保留。

## ローカルJSONとMCPにWAV比較サマリーを公開する

範囲内のピークとRMSの比較を `compare_summary` と `portable_dsp_wav_compare_summary` から利用できる。CLIと同じ計測処理を呼び出し、MCPでは入出力のスキーマを取得できる。正式リリースは保留。

## ローカルWAV比較で範囲全体の値だけを取得する

独立WAV比較CLIの `--summary-only` は、チャンネル別のピークとRMSと差分を、窓の一覧を作らずにJSONで返す。フレーム範囲を指定した場合とファイル全体の場合に対応する。正式リリースは保留。

## 分割比較中のWAV変更を検出する

長いWAVを比較するローカルCLIが、範囲全体の計測後と各分割区間の計測後に入力2つのファイル情報を照合する。変更を検出すると `input_changed` で終了する。同じサイズの書き換えと計測中のファイル削除を試験した。正式リリースは保留。

## ローカルCLIで長いWAVの比較を分割して測定する

独立したWAV比較CLIが窓数上限を超える範囲を分割して測り、フレーム位置と末尾の短い窓を保って1つの結果を返す。範囲全体のRMSは指定範囲を通しで測定した結果を使う。正式リリースは保留。

## ローカルCLIから2つのWAVを比較する

独立WAVツールの `compare` に元と処理後のファイル名を渡し、区間ごとのピークやRMSをJSONで取得できる。同じアダプターの `describe-comparison` で対応項目を確認できる。正式リリースは保留。

## WAV比較中の元ファイル変更を検出する

プラナーWAVの比較クライアントが、書き出し前後と計測後に元ファイルの識別子・サイズ・時刻を照合する。変更を検出すると比較結果を返さない。同じ長さの書き換えを事前確認・書き出し・計測の各段階に差し込み、後続段階へ進まないことを確認した。正式リリースは保留。

## WAVの先読み上限をPCMの浮動小数点変換なしで調べる

先読み上限の事前確認ではWAVのPCMをバイト列のまま検査し、音声処理用の浮動小数点サンプルへの変換を省いた。書き出しと同じフレーム長と24-in-32 PCMのパディング検査を使う。2ブロック目で切れた入力とパディング不正の拒否を確認した。正式リリースは保留。

## WAV比較で書き出し前に先読み上限を照会する

先読みフレーム数か履歴用メモリを指定したWAV比較では、MCPで上限を確認してから書き出しを依頼する。上限を超える場合は利用できる最大フレーム数を伝える。ネイティブの照会が未対応のライブラリでは書き出し側の準備処理で予算を検証する。正式リリースは保留。

## ローカルMCPでWAVの先読み上限を調べる

Portable DSPのローカルMCPで、音声ディレクトリ内のWAVとメモリ予算を指定し、書き出しに先立って先読み上限を取得できる。Windowsのstdio検証でCLIと同じ結果になり、出力先の指定、音声ディレクトリ外のパス、存在しない入力を拒否し、ファイルが増えないことを確認した。正式リリースは保留。

## WAVを書き出す前に先読み上限を調べる

Portable DSPのCLIとPythonサンプルで、入力WAVを分割して検査し、指定した履歴用メモリで確保できる先読みフレーム数を出力ファイルの作成前に取得できる。Windowsで上限値の書き出しと1フレーム超過の拒否、予算不足の0、旧ライブラリのnull、切れたWAVと24-in-32 PCMの非ゼロパディングの拒否を確認した。次はローカルMCPで事前確認を利用する経路を検証する。正式リリースは保留。

## 指定した先読みで書き出したWAVを比較する

独立した比較クライアントが、先読みフレーム数と履歴用メモリ上限をWAV処理ツールに渡す。報告された先読みを確認し、結果のWAVを別の解析サーバーで測定する。他の処理モードでこれらの指定を使うとCLIは拒否する。正式リリースは保留。

## WAV処理で先読みフレーム数と履歴用メモリを指定する

独立WAVサンプルで、CLI・Python・MCPから先読みフレーム数と履歴メモリの上限を指定できる。既定値と従来の出力報告は維持した。短い入力より先読みが長い場合も出力は入力と同じ長さになり、予算超過時は出力ファイルを公開しない。正式リリースは保留。

## 独立Pythonから先読みフレーム数の上限を取得する

Pythonのリミッターサンプルが、リミッター生成の前に先読み上限を問い合わせられる。問い合わせが未対応の状態と結果0を区別し、FFIで桁あふれする整数を拒否する。Windowsで生成の境界、2種類の旧ライブラリでの互換性、既存の左右別処理を確認した。正式リリースは保留。

## C ABIから先読みフレーム数の上限を取得する

Cホストが、リミッターを生成する前に先読みの最大フレーム数を取得できる。ABI 1に機能IDを追加した。Cの実行例では、取得値で生成できること、その次の値で失敗すること、先読みを設定できない状態とNULL出力を確認した。正式リリースは保留。

## 履歴用メモリ上限から先読み可能なフレーム数を取得する

C++の先読みリミッターが、ストリーム構成と履歴用メモリ上限から最大フレーム数を割り当て前に返す。準備処理も同じ計算を使う。モノラルとステレオで0〜256バイトの各上限を試し、最大値で準備でき、その次の値が拒否されることを確認した。無効なストリームで0になることも確認した。正式リリースは保留。

## 独立C++ホストでパラメーターの範囲を表示する

インストール済みC++ライブラリを使う実行例で、パラメーターID、単位、上下限と端点を含むかどうかを表示する。44.1 kHzと96 kHzのそれぞれでカットオフの境界を確認し、0 Hzと余分な文字を含む入力を拒否した。正式リリースは保留。

## C++でローパスとリミッターの設定範囲を公開する

ローパスとサンプルピークリミッターのC++ APIで、カットオフ、上限、リリース、先読みの範囲を型付きで取得できる。処理側の準備も同じ範囲で検証する。インストール済みライブラリの実行例で、48 kHz時のカットオフ境界、リミッターの端点と無効値、先読みメモリ上限を照合した。正式リリースは保留。

## インストール済みC++ライブラリで左右別の処理をつなぐ

独立C++サンプルを追加し、ホストが所有するステレオバッファでローパスと先読みリミッターをつないだ。インストール済みライブラリを使ったCTestで、5種類のブロック長と、空・1フレームの入力をインターリーブの基準処理と照合した。7フレームの例では2フレームの遅延を補正し、リニアピークは1.0だった。正式リリースは保留。

## WAV全体のピークとRMSをMCPで要約する

WAV比較クライアントは、ファイル全体を一度に測定し、チャンネル別のピークとRMS、処理前後の差だけを返せる。ピークは処理側の報告と照合する。WindowsのMCP試験で8,193フレームのPCM16と空のWAVを使い、RMSをPCMからの独立計算と照合した。正式リリースは保留。

## 区間数の上限を超えるWAVを分割して比較する

WAV比較クライアントが解析サーバーの区間数上限を調べ、連続する複数の応答をフレーム位置に沿ってまとめる。Windowsでは8,193フレームのステレオPCM16を4,097区間に分け、1回あたり4,096区間の上限をまたいで試験した。片側のピークは最後の1フレームにあり、左右とも処理側の報告と一致した。正式リリースは保留。

## 処理済みWAVのピークを別のローカルMCPで照合する

MCPクライアントのサンプルで、書き出したWAVを別の解析サーバーへ渡せる。区間ごとにピークとRMSを比較し、チャンネル別の最大値を処理時の報告と照合する。Windowsで3フレームのステレオPCM24を2区間に分け、最終フレームの右チャンネルにあるピークも照合した。空のモノラルPCM16では比較区間が空でピークは0になった。正式リリースは保留。

## WAV処理チェーンをローカルMCPから使う

オプションのローカルMCPで、必要なローパスと先読みリミッターの関数を備えたCライブラリからWAV処理チェーンを使える。Windowsの標準入出力試験でスキーマを検証し、ステレオPCM24のファイルとチャンネル別ピークが単体CLIと一致した。旧ライブラリでは既存ツールが動き、WAV処理チェーンは `unknown_tool` を返した。正式リリースは保留。

## WAV処理のサンプルピーク上限を指定する

WAVの単体サンプルで、コマンドラインとPythonからサンプルピークの上限を指定できる。リミッターとPCM書き出しに同じ指定値を使う。Windowsでチェーンの6件と単体リミッターの9件が成功した。CLIから−12 dBFSを指定したPCM16出力は報告値と一致し、−9.25 dBFSのPCM24出力はインターリーブの基準処理と一致した。範囲外の上限で出力ファイルができないことも確認した。正式リリースは保留。

## WAVに書き出したチャンネル別ピークを報告する

左右別に処理するWAVサンプルが、遅延補正後に書き込んだ整数サンプルからチャンネルごとの `outputPeakLinear` を返す。WindowsではPCM16・PCM24を直接読み直して報告値と照合した。末尾のドレインで初めて現れるピークと、空・1フレーム・24-in-32入力も確認した。WAV関連6組、計41件の試験が成功した。前回のコミットではGitHubのmacOS WAVジョブの成功を確認した。正式リリースは保留。

## 左右別に処理するローパスと先読みリミッターをWAVに適用する

独立PythonサンプルでモノラルとステレオのWAVを分割処理し、先読み遅延の2フレームを補正する。Windowsのローカル試験で、PCM16・PCM24のステレオ出力が3種類のブロック長で基準のインターリーブ処理とバイト単位で一致した。空、1フレーム、途中で切れた入力も確認した。前回分のGitHub CIは単体ジョブとWindows・macOSのWAVジョブが成功した。今回のパッケージ版はLinux・Windows・macOSのCIで検証する。正式リリースは保留。

## 単体Pythonで左右別のローパスと先読みリミッターをつなぐ

独立Pythonサンプルを追加した。ローパスとリミッターで同じ左右バッファを借用し、保留された出力を末尾に足して先頭の遅延分を取り除く。7フレームの入力で、ブロック長を5通りに変えても、基準となるインターリーブ処理と同じFloat32出力になった。

## Pythonのローパス・バイクアッド・FIRを左右別に使う

独立Pythonサンプルの3種類のフィルターをチャンネル別処理に対応させた。左右で異なるインパルスを使い、処理形式を切り替えても履歴が続くことを照合した。左右別のC APIが追加される前のライブラリでも、3種類すべてのインターリーブ処理を確認した。

## Cのローパス・バイクアッド・FIRをチャンネル別に処理する

Portable DSPの3種類のCフィルターに左右別の入出力を追加した。外部Cサンプルはチャンネルごとに異なるインパルスを使い、インターリーブと左右別の処理を切り替えても各フィルターの履歴が続くことを確認した。

## Pythonから先読みリミッターの末尾を左右別に取り出す

独立Pythonサンプルのリミッターに左右別の処理を追加し、先読み版には左右別の末尾読み出しを追加した。同じハンドルでインターリーブと左右別の末尾読み出しを併用し、書き込まなかった領域が保たれることを検証した。旧ライブラリでのインターリーブ処理と末尾読み出しも確認した。

## 先読みリミッターの末尾をチャンネル別バッファで受け取る

CとC++のPortable DSPで、先読みリミッターの末尾をチャンネル別に読み出せるようにした。外部Cサンプルで、先読み中に入出力形式を切り替え、末尾の2フレームをインターリーブとチャンネル別で1フレームずつ受け取れることを確認した。

## Pythonのコンプレッサーを左右別のバッファで使う

独立Pythonサンプルの `Compressor` に `supports_planar` と `process_planar` を追加した。左右別の処理とインターリーブ処理で同じエンベロープを使い、不正なバッファと非有限値を異なる例外で報告する。左右別の処理に対応する前のライブラリでも、従来のインターリーブ処理を確認した。

## Portable DSPのCコンプレッサーを左右別のバッファで使う

C ABIにチャンネル別のコンプレッサー入出力を追加した。外部Cサンプルでは左のピークに対して左右が同じ比率で減衰し、バッファの重なりや非有限値を拒否した後も、インターリーブ処理でリリースが正しく続くことを確認した。

## Pythonのディレイをチャンネル別バッファで処理する

独立Pythonサンプルの `FixedDelay` に `supports_planar` と `process_planar` を追加した。チャンネル別バッファを借用し、同じハンドルのインターリーブ処理と遅延履歴を共有する。旧ABI 1のライブラリを読み込み、従来のインターリーブ処理を使えることも確認した。

## Portable DSPのCディレイをチャンネル別バッファで処理する

C ABIにチャンネル別のディレイ入出力を追加した。外部Cサンプルでは左右で異なる入力を使い、インターリーブ出力からチャンネル別出力に切り替えてから戻しても、2フレームの遅延履歴が続くことを照合した。重複する出力やチャンネル数の不一致も検証した。

## Portable DSPのC音源をチャンネル別バッファに直接レンダーする

単音と複音の正弦波音源に、チャンネル別出力のC APIを追加した。外部Cサンプルは2音を鳴らしたまま出力形式を切り替え、左右のサンプルがインターリーブ出力と一致することを照合する。バッファの重複や未定義イベントを拒否しても発音状態と出力を保持することも確認した。

## Apple向けC ABIの公開シンボルを公開ヘッダーから生成する

Apple向けPortable DSPのリンカー設定を `c_api.h` の公開宣言から生成するようにした。Windows上でDarwin向けにCMakeを構成し、従来と同じ49関数が対象になること、複数行の宣言を読み取れること、重複や未認識の宣言を構成時に検出できることを確認した。

## WAVとMCPの音源機能をネイティブ一覧から取得する

正弦波音源、ディレイセンド、複音プールのWAVとMCPの例では、ノートの即時消音・音量変更・音程変更の可否をC ABIの機能IDから判断する。一覧がない旧版では、独立した音源で短い音声試験を行って対応項目を選ぶ。

前回のmacOSのCIで見つかった機能列挙関数の公開漏れを、Apple向けの共有ライブラリの公開シンボル一覧で修正した。

## Portable DSPの共有ライブラリから処理機能を調べる

C ABIに機能IDの列挙を追加した。外部アプリは先読みリミッターやノート単位のピッチ変更を、読み込んだライブラリに合わせて表示できる。前回のpkg-config検証では、Ubuntuで空白のないインストール先への移動後にCサンプルのビルドと実行が通った。

## OSTF Toolsのアダプター適用範囲を明確にする

AAXをアダプター仕様、実装、適合試験の対象外とし、既存Production Sessionの形式識別子との関係を編集カタログ仕様と開発計画に明記した。Portable DSPのpkg-configはUbuntuで空白を含むパスのフラグ照合に失敗したため、空白のない移動先を検証対象とし、空白を含む環境にはCMakeを案内する。

## pkg-configでインストール済みPortable DSPのC ABIを見つける

Portable DSPの任意C ABIにpkg-config情報を追加した。Windowsでは空白を含むインストール先で、ライブラリとヘッダーの独自の階層に対応し、メタデータの版が実際の共有ライブラリのABIと一致することを確認した。UbuntuのCIには移動後の検索とコンパイルの検証を追加した。

## CMakeでPortable DSPの必要なコンポーネントを指定する

インストール済みPortable DSPのCMakeパッケージで、C ABIを設定時の必須条件にできるようにした。WindowsではCoreのみとC ABI付きの両方を別々の場所にインストールし、外部サンプルのビルドと、必須コンポーネントがない場合の拒否を確認した。

## 試聴で測ったピークをスコア上の位置に対応付ける

フレーズ試聴で測定したピークごとに、正確な分数Source Tickを返せるようにした。Windowsで2つのテンポマップの換算を独立に照合し、境界が分数フレームの場合も丸める前の位置で換算することを確認した。

## フレーズ比較図にスコアのテンポ変更位置を示す

フレーズ比較SVGに、各スコアのSource Tick境界を対応する音声フレーム位置で表示できるようにした。Windowsで、テンポ変更が異なる2つの試聴を同じ90000フレームの尺度で照合し、独立プレビューが範囲外のマーカーを拒否することも確認した。

## フレーズ試聴のフレーム位置をスコアのSource Tickに対応付ける

フレーズ試聴でテンポの境界を正確な分数フレームと丸め後の整数フレームで照会できるようにした。Windowsでは、途中でテンポが変わる6/8の選択区間と分数フレームになる境界を検証し、MCP比較で両方のスコアの対応表を確認した。

## フレーズの2つの版でピークとRMSを比較する

フレーズ試聴で2つのスコアの同じ選択区間を比較できるようにした。WindowsのPCM24ベース試験では、差分が各WAVを個別に測定した結果と一致し、ベロシティ変更後のRMSの上昇を確認した。試聴区間の長さが異なるスコアは拒否した。

## フレーズ試聴のピークとRMSを図にする

フレーズ試聴の区間測定からSVGを作成できるようにした。試聴WAVは一時ファイルのままです。WindowsのPCM24試験では、最後の短い区間を含む棒と線を測定値に照合し、既存SVGの上書きが拒否されることも確認した。

## フレーズ試聴の音量変化を短い区間ごとに測る

フレーズ試聴で、連続した区間ごとにピーク、ピーク位置、RMSを測定できるようにした。Windowsでは90000フレームのPCM24ベースを24000フレームの3区間と末尾18000フレームに分け、保存済みWAVの測定と一致することを確認した。区間数が上限を超える指定と、幅0の指定は拒否した。

## フレーズ試聴を保存せずに長さと音量を測る

フレーズ試聴で、独立Portable DSP解析ツールを使って長さと各チャンネルのピーク・RMSを測定できるようにした。Windowsでは一時試聴と別に保存したPCM16・PCM24のWAVを照合し、測定結果が一致し、スコアと保存済みWAVが保持されることを確認した。

## フレーズ試聴のWAV形式をレンダー前に確認する

フレーズ試聴に、MCPのボイスプールから出力WAVの形式を照会する機能を追加した。Windowsで、事前に得たPCM16とPCM24の情報が実際の試聴結果に一致し、照会で元のスコアと既存WAVに変更がないことを確認した。

## ノートから音を合成する前にWAV出力形式を確認する

3つのサイン波合成ツールで、指定したビット幅に対応する出力エンコードと従来のPCMの形式タグを公開した。WindowsでCLIの既定値とMCPのPCM24指定を検証し、生成されたWAVのヘッダーと照合した。

## C ABIを使う音声処理のWAV形式を事前に確認する

C ABIを使うWAVファイル用エフェクトでも、CLIとMCPで入力のビット幅と出力エンコードを照会できるようにした。WindowsのPython 3.12では、MCPのバンドパスで拡張形式の3種類の格納幅を処理し、結果のWAVヘッダーを公開情報と照合した。

## WAVを組み合わせる前に2つの入力の互換性を確認する

独立WAVツールで、ステレオ結合と連結のそれぞれに必要な入力の一致条件を公開した。WindowsのMCP試験では両方の入力を検査し、フレーム数が異なる場合に、ステレオ結合は拒否し、連結は受け付けることを照合した。

## Portable DSPのWAV処理を呼ぶ前に出力形式を確認する

WAVを書き出す操作は、CLI、ローカルJSONツール、MCPで出力の形式タグ、チャンネル数、入力から出力へのエンコードの対応を返す。有効24ビットを32ビットに格納した入力は、従来形式のPCM24として出力する。WindowsのCLIとMCPで、取得した対応と実際のWAVヘッダーを照合した。

## Portable DSPのWAVツールで有効ビット数と格納幅を照会する

独立したWAV CLIとMCPから、拡張形式の整数PCMで対応する有効ビット数と格納幅の組み合わせを取得できる。16ビット格納は有効16ビット、24ビット格納は有効24ビット、32ビット格納は有効24ビット。メタデータの組み合わせを使ってモノラルとステレオを検証し、有効32ビットの入力では出力が作成されないことを確認した。

## Portable DSPのWAVツールで入力のチャンネルマスクを照会する

独立したWAV CLIとMCPの入力情報に、WAVE_FORMAT_EXTENSIBLEで対応するチャンネルマスクを追加した。モノラルは4、ステレオは3を返し、ステレオ専用操作とモノラル素材の結合はそれぞれに必要な入力だけを示す。WindowsでCLIとMCPを検証し、未対応のマスクでは出力ファイルが作られないことを確認した。

## 外部DAW向けにMCP再オープンの検証手順を追加

外部ホストのMCP応答とOSTFPの2つの書き出しをオフラインで照合できるようにした。ゲート前に有効だった提案、再オープン後のセッションの識別、2つのデバイスの状態参照、最新のOSTFPがバイト単位で一致することを検証する。Windows参照ホストでSQLiteの2モードを計測した。独立DAWによる実測は引き続き必要。

ネイティブ状態を元に戻せず閉じたMCPセッションも、外部ホスト用チェッカーの対象にした。旧接続で一覧・カタログ・編集にアクセスできないことと、新しい接続で最新のOSTFPを引き継ぐことを照合する。Windows参照ホストのSQLiteロールバックジャーナルとWALで、両方の再オープン試験を検証した。

保存が一度も確定しなかったまま閉じたMCPセッション向けの検証も追加した。編集前・停止後・再オープン後のOSTFPを照合し、再オープン後の値が編集前と一致することを確認する。Windows参照ホストのSQLiteロールバックジャーナルとWALで確認した。

再オープン後に作り直した編集の適用とUndoも、外部ホストの証跡で照合できるようにした。応答記録とカタログで値と改訂を確認し、適用により対象デバイスだけの保存状態が変わり、Undoで再オープン直後のOSTFPをバイト単位で復元したことを確認する。Windows参照ホストでSQLiteの2モードを検証した。

外部ホストの適用前後で、スコアや録音素材など編集対象外のOSTFPメンバーもバイト単位で照合するようにした。ダイジェストを再計算した有効なOSTFPでも、スコアやWAVが変わっていれば拒否されることをWindows参照ホストの証跡で確認した。

外部MCPチェッカーで、ManifestとProduction Sessionの編集対象外の設定も比較するようにした。対象の状態ファイルのハッシュとバイト数、それに伴うProduction Sessionのハッシュに更新を限定する。JSONの空白やキー順だけが異なる保存は通過し、関係のないチャンネルのゲインやManifestのタイトルを変えたファイルは拒否された。

## 応答前に別の保存が入っても二つの成功記録を保つ

適用の保存、別接続からの次の保存、最初の応答の消失をこの順に再現した。ネイティブ状態を戻せない旧MCPセッションは再オープンを要求した。再接続後は最新のOSTFPと値を読み込めた。保存ストアに二つの成功記録が残り、先の適用のUndoでは新しいOSTFPを上書きできなかった。WindowsのVST3・CLAPでSQLiteのロールバックジャーナルとWALを照合した。

ネイティブ状態を元に戻せた場合に、同じプロジェクトの別プラグインで編集プレビューが通る不具合を修正した。再オープンが必要になったプロジェクトでは、すべてのインスタンスの新しいプレビューと適用に同じ結果を返し、最後に公開したカタログは読める。WindowsのVST3・CLAPで、SQLiteのロールバックジャーナルとWALの両方を確認した。

## MCPの再接続で失敗した編集の応答記録を照合する

適用の保存とネイティブ状態の復元が失敗した後、MCPのホストプロセスを終了して同じOSTFPを開き直した。失敗した適用の成功記録は存在せず、旧セッション宛ての提案は拒否された。新しいセッションで提案を作り直すと保存でき、Undoで直前のOSTFPをバイト単位で復元した。WindowsのVST3・CLAPを使い、SQLiteのロールバックジャーナルとWALで確認した。

Undoの保存とネイティブ復元が失敗した場合は、MCPの再接続後も先に確定した適用とそのOSTFPを保持した。保存ストアには適用の成功記録があり、失敗したUndoの成功記録はなかった。新しいMCP接続には旧セッションの応答記録とUndo履歴が引き継がれないことを、SQLiteのロールバックジャーナルとWALの両方で確認した。

## 適用・Undoの保存に失敗し、復元できないセッションを閉じる

保存に失敗した適用またはUndoでプラグインも元に戻せないと、参照ホストは例外を返し、カタログとProject Syncを開いたままにしていた。再オープンが必要との応答を返し、既存の接続と購読を閉じるよう修正した。Windowsの実VST3・CLAPで適用・Undoの計8件を検証し、最後に保存したOSTFPから値を復元できた。

ネイティブ書き込み後、保存前に書き込み権限を取り消した場合も、復元に失敗すれば同じ再オープン応答とセッション停止になることを、WindowsのVST3・CLAPで適用とUndoの計8件について確認した。復元に成功する既存のMCP試験も、SQLiteのロールバックジャーナルとWALの両方で通過した。

## 閉じたセッションから外部クライアントが編集できないことを確認

停止前に接続していたJSONパイプのクライアントで6種類の応答を照合した。停止後はインスタンス一覧が空、カタログがnullとなり、プレビュー・適用・応答記録の照会・Undoは拒否された。Windowsの実VST3・CLAPの4件で、応答が公開済みのJSON Schemaにも適合した。

## プラグイン状態を復元できないときはセッションを閉じる

真偽値・選択肢の取り込みで、アダプターが状態を変えた後に失敗し、元の状態への復元も失敗するケースを模擬した。参照ホストはカタログ・編集・既存のProject Sync購読を停止した。保存済みOSTFPを開き直した新しいセッションでは、両インスタンスの値と音声を復元できた。Windowsの実VST3・CLAPで4件通過した。

## 再同期中に新しい保存があれば最新のOSTFPを開き直す

真偽値・選択肢の状態を実プラグインに取り込んでいる間に、別ホストがさらに新しい改訂を保存した。取り込み中の改訂は公開せず、元のネイティブ状態と音声を復元した。新しいセッションでOSTFPを開き直し、両インスタンスの型付きの値と音声が最新の保存結果と一致することを確認した。WindowsのVST3・CLAPで4件通過した。

## プラグイン状態の取り込みに失敗しても再試行できる

ネイティブ状態の読み込み後にアダプターが失敗を返す状況を模擬し、ホストが取り込み前の状態と音声に戻すことを確認した。保存済みOSTFPとProject Syncの改訂を保持し、再試行の成功時にだけ新しい改訂を公開した。Windowsの実VST3・CLAPで真偽値と選択肢の4件が通過した。

## 保存直前に競合したプラグイン編集を取り消す

真偽値・選択肢をプラグインに書き込んだ後、別ホストが先にUndoを保存する競合を再現した。古い編集を拒否し、ネイティブ状態と音声を復元し、保存済みOSTFPを保持した。元の編集には適用の応答記録と有効なUndoがなく、再同期で別ホストのUndoを取り込んだ。Windowsの実VST3とCLAPで4件通過した。先行する確認待ちの競合は、macOS CIで実AUv3の2件が通過した。

## 保存の競合後に型付きのプロジェクト状態を再同期

先に別ホストが保存した変更を保ち、確認待ちだった提案をネイティブ書き込み・保存・応答記録なしで拒否した。取り込み後のProject Syncと音声を実VST3・CLAPの4試験と模擬AUv3で照合した。

## 真偽値・選択肢の編集をOSTFPに保存して照合

WindowsのVST3・CLAPの4試験で、編集後のOSTFPの再読込、Project Syncでの型の保持、別デバイスの状態と音声の維持、Undoでの元のZIPの完全復元を確認した。macOS CIでは実AUv3の真偽値・選択肢の両方で、同じ保存・再読込・Undoの照合が通過した。

## AUv3の真偽値・選択肢の参照試験を追加

既存のゲインをアダプターで真偽値・選択肢に変換し、共通ホストの編集・Undo、別インスタンスへの復元、もう一方のPCMの維持を照合する。Windowsでは模擬AUv3の手順と既存のVST3・CLAPの4試験が通過した。macOS CIでも実AUv3の真偽値・選択肢の両試験が通過した。

## 配布CIで検出したAPI例の行リンクを再生成

外部パイプの検証コードを変更した際に、Python版APIリファレンスの例への行リンクが古くなっていた。CIと同じPython 3.13.9で生成し直し、4言語版に反映した。

## 共通ホストで真偽値と選択肢の編集・Undoを検証

VST3とCLAPの真偽値・選択肢を共通ホストのJSONパイプ経路につないだ。4つのネイティブ試験で値と音声の復元、再送時の二重適用防止、別インスタンスへの状態復元を確認した。

## 編集の前にプラグイン一覧とカタログの一致を確認

参照クライアントがインスタンスID、形式、製品IDと両デバイスのプロジェクト改訂を照合する。5件の不一致を編集前に拒否し、WindowsのVST3・CLAPのパイプとMCPで編集とUndoを確認した。

## プラグイン一覧の応答スキーマを共通化

JSONパイプとMCPで一覧応答の形を公開した。JavaScript参照ホストのパイプ検証とWindowsのVST3・CLAPネイティブMCP試験が通過した。

## OSTF Toolsのプラグイン形式の対象を更新

VST3、CLAP、AUを開発対象とし、AAXを仕様提案と今後の計画から外した。

## 直接組み立てたOSTF Tools提案の改訂を検証

真偽値の改訂をPythonで受理してしまう問題を修正した。TypeScriptとPythonで、直接組み立てた提案の改訂7件と既存の提案判定を照合した。

## Overviewに音楽生成とプラグイン設定の図を追加

Music Generationの候補・採用と、VST3・CLAP・AUv3のホスト読込からパラメーターの照会・適用・保存・Undoまでを4言語で図示した。

## SDK 0.12.0の正式公開

Windows、Ubuntu、macOSで配布試験が成功した。GitHub Releasesの5点を取得し、バイト数とSHA-256が公開前の配布物と一致することを確認した。 [SDK 0.12.0の公開記録](releases/receipts/SDK-0.12.0.json)

## SDK 0.12.0の公開準備

四言語の案内とOverviewを整え、公開宣言からAPIリファレンスを再生成した。ローカルでTypeScriptのビルド・型検査、JavaScript 145件、Python 116件が成功した。次は公開対象コミットの配布試験とGitHub配布物の照合。

## 同じチャンネルのVST3 2台を実際に保存して照合する

Windowsで同一VST3製品を2台使用し、同じチャンネルに保存した8個のOSTFPを実行時とオフラインで照合した。デバイスIDの対応を一貫して入れ替えた記録も検出した。正式リリースは保留。

## 同一製品のAUv3を2台挿した場合の保存状態を検査する

同一製品のAUv3を2台使うmacOS参照試験に8個のOSTFP書き出しを追加した。同じチャンネルに置いた2台のデバイスIDを入れ替える模擬試験では、状態の取り違えを検出した。正式リリースは保留。

## AUv3とCLAPの保存状態をmacOSとUbuntuで照合する

macOSのAUv3・CLAP参照試験に中間を含む8個のOSTFP書き出しを組み込み、Ubuntuでデバイス別状態を再照合するよう設定した。正式リリースは保留。

## 編集対象以外のプラグイン状態が変わらないことを照合する

最初のApply前と2回目のApply直後のOSTFPを保存し、VST3・CLAPで各編集の対象だけがネイティブ状態を変更することをWindowsで確認した。オフライン照合と誤変更を拒否する試験も通過した。正式リリースは保留。

## SQLiteから書き出したOSTFPをオフラインで検証する

WindowsのVST3・CLAP参照ホストでSQLiteに保存した6個のOSTFPを書き出し、実行時とオフラインの両方でデバイスの紐付けを照合した。別段階のOSTFPと書き出し欠落の検出も確認した。正式リリースは保留。

## 直接保存したOSTFPからデバイスの紐付けを確認する

外部ホストが出したデバイスIDを直接保存されたOSTFPのProductionと照合します。WindowsのVST3・CLAP参照試験で、製品IDと紐付いたネイティブ状態を確認しました。正式リリースは保留。

## 外部ホストのカタログ応答を操作前に検証する

外部ホスト適合試験で、実行時のカタログ応答と保存した試験記録を同じ規則で検証する。JSONキーの重複、未対応のカタログ、別インスタンスの応答では次の要求を送らない。WindowsのVST3・CLAP参照試験が通過した。正式リリースは保留。

## 同じOSTFPを開き直す試験で再試行前にカタログを照合する

同じOSTFPを開き直した別セッションへ古い提案を送る試験で、Previewと再試行の前に2台のカタログを照合する。WindowsのVST3・CLAP参照ホストで実行とオフライン照合を確認した。正式リリースは保留。

## OSTF Toolsの再読込後にカタログを照合する

保存済みOSTFPとUndo後のチェックポイントを開き直したときに、確定結果の照会や次の編集を送る前に2台のカタログを照合する。WindowsのVST3・CLAP参照ホストで試験を再実行した。正式リリースは保留。

## Portable DSPのCLAPサンプルとゲイン制御を4言語化

CLAPの状態保存、チャンネル別バッファー、フレーム単位のゲイン変更の記録を4言語の翻訳カタログに登録した。Windowsで新規ビルドしたCLAPサンプルの参照ホストと独立バリデーターの11試験が通過した。正式リリースは保留。

## Portable DSPのWAV編集とチャンネル操作を4言語化

フェード、トリム、DC補正、チャンネル操作、連結、逆再生、無音追加、極性反転の検証記録を4言語の翻訳カタログに登録した。現行WindowsのWAV CLIでPCM16とPCM24の関連19試験を確認した。正式リリースは保留。

## Portable DSPの波形比較・切り出し・正規化を4言語化

ピーク位置からの切り出し、波形SVG、加工前後の比較、PCM16の切り出しと正規化の記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## Portable DSPの区間別WAV測定を4言語化

Mid/Side、ステレオ類似度、DCオフセット、RMS、PCM16端点、ピーク位置と切り出しの記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## インストール済みC ABIからWAV処理と解析を照合する

Pythonの固定ゲイン・ディレイとMCPによる出力解析の説明を4言語の翻訳カタログに登録した。現行Windows DLLのMCP試験で、PCM24のフィルター処理と別プロセスのWAV解析を照合した。正式リリースは保留。

## Portable DSPのC ABIとフィルターの対応範囲を4言語化

固定ゲインとディレイ、1次ローパス、2次フィルター、FIR、およびC・Python・MCPからの対応範囲を4言語の翻訳カタログに登録した。正式リリースは保留。

## Portable DSPのWAV入出力と外部接続を4言語化

単体WAVゲイン、CLIの機能照会、Python・ローカルJSON・MCPからの接続、WAV解析の検証記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## トラックフリーズの保存と解除の検証記録を4言語化

トラックフリーズの再レンダー、差し替え、全トラック解除の検証記録を4言語の翻訳カタログに登録した。Node.jsとPythonの参照ホストで16段階の保存と3件の保存競合を照合した。正式リリースは保留。

## SDK対応範囲計画の同時保存とトラックフリーズを4言語化

Project Sync証跡のオフライン照合、同一操作IDによる競合、編集プロファイル、トラックフリーズの検証記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## 編集送信前に2台の開始時カタログを照合する

OSTF Toolsのチェックポイント検査で、新しいホストプロセスの2台が同じプロジェクトを指し、開始時の改訂とゲイン値が一致することを最初の編集前に確認する。WindowsのVST3・CLAP参照ホストで保存・再読込・Undoと記録の再照合を確認した。正式リリースは保留。

## SDK対応範囲計画の音高専用購読とWAL保存競合を4言語化

音高専用購読への切り替え、タイトルとベロシティの保存、WALでの競合と再試行、開き直したセッションでの権限検証を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画のローカル通信とWALのUndo・Redoを4言語化

ローカルパイプとMCPでの編集、AUの初期値復元、WALでの保存・Undo・Redoと通知範囲の検証記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画の保存引き継ぎとSQLite分離を4言語化

保存済み編集の言語間引き継ぎ、確定結果の取得、SQLiteの読み取り分離、WALでのロールバックに関する検証記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画の遅延通知とビュー生成の復旧を4言語化

Project Syncの遅延通知と古い応答の拒否、ビュー生成失敗後の再試行、Undo・Redo時の保存状態の検証記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画のProject Sync再接続と競合を4言語化

再読込と購読の差し替え、遅延通知と応答、再接続後の編集提案、Redo後の保存競合に関する検証記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画の共有セッションとProject Syncを4言語化

音声素材付きOSTFPの再送と復旧、購読権限の差し替え、Project Syncのスナップショット更新、保存改訂を引き継ぐ再読込の記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画のCLAP音源とDAW拡張接続を4言語化

CLAP音源のホスト試験、AI接続とキャンセル後の結果取得、DAW拡張の共有セッションとSQLite保存の記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画の独立音源とボイスプールを4言語化

単体正弦波音源、ボイスプール、ディレイへのルーティング、C ABI・Python・MCPの試験記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画のコンプレッサーと先読みリミッターを4言語化

単体コンプレッサー、Source Tickのフレーム変換、クリップ処理、WAV・MCP・CLAPでの先読みとレイテンシーに関する検証記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画のフレーズ試聴とOSTFP保存を4言語化

複数小節の生成、試聴区間・パート・ベロシティの指定、PCM24とOSTFPの試聴、制作設定を保持する保存の検証記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画のオフライン生成とProvider連携を4言語化

短調ハーモニー、拍子別のメロディー・ベース・リズム・フレーズ、ローカルProviderとの通信、生成結果の試聴に関する記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画のWAVフィルターとオフライン生成を4言語化

WAVフィルターの対応形式と実測値、ベルEQのOSTFP比較、オフラインのハーモニーとリズムの拍子・終止形・シードの記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画のFIRと単体フィルター処理を4言語化

FIRの素材とWAVの対応範囲、5.4との変換比較、リミッターとコンプレッサー、単体フィルターの検証記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画の保存点同期と演奏順の対応を4言語化

保存済みの点の更新と競合、SDK各版の演奏順とノート検索、C++・Rustのリソース照合とPortable DSPの対応記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画のオートメーションと保存レーンを4言語化

ステップ提案、保存済みの点の追加と削除、競合時の同期、テンポ変更と再生位置移動時のネイティブ試験を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画の初回保存復旧と型付き編集を4言語化

初回保存の中断復旧、競合後の同期、保存した編集とUndoの再検査、CLAP・VST3の真偽値と選択肢の試験記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画のMCP保存・Undoと中断復旧を4言語化

権限取り消し時の保存拒否、Undoの再送、OSTFPの直接保存と中断復旧、オフライン証跡の検証記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画の操作権限と混在形式の検証記録を4言語化

カタログ更新、提案とUndoの権限、要求の再送、VST3・CLAP・AUv3の混在試験の記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画のPortable DSPとカタログ更新を4言語化

Portable DSPのC ABIとMCP試聴、VST3・CLAPのカタログ更新、権限と改訂に応じた提案・Undoに関する検証記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画のMCPとオフライン音声処理を4言語化

AUv3のMCP保存操作、時間指定のステップとランプ、PCM分割取得、Portable DSP単体の試聴処理に関する検証記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画の状態復元とAUv3の検証記録を4言語化

プラグイン状態の保存・再読込、型付きパラメーター、AUv3の即時編集、SQLiteのUndoについて、参照試験の記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画のプラグイン編集と保存の検証記録を4言語化

単一・複数のプラグイン編集、Project Sync購読、OSTFPの保存と再読込、競合時のロールバックについて、参照試験の記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## 独立DAWでOSTF Toolsの保存とUndoを照合する手順を追加

参照試験の入力と独立DAWアダプターの責務を4言語の手順に追加した。改訂6のWindowsとmacOS混在ホストの保存・再起動・UndoのCI通過を確認した。独立DAWでの実行は未確認。正式リリースは保留。

## OSTF Toolsの初回適用前に保存先のデバイスを照合

初回のApplyと保存失敗の試験でも、提案前に公開一覧と保存先のIDを照合するようにした。WindowsのVST3・CLAPで改訂6の保存と証跡の検証が通過し、2台の保存先を入れ替えた証跡を拒否した。改訂5の証跡も照合した。正式リリースは保留。

## OSTF Toolsの再起動試験で提案前の公開範囲を照合

同じ保存状態で別セッションを開く試験の両方で、提案の前に公開一覧を検査するようにした。WindowsのVST3・CLAPで改訂5の保存と証跡の検証が通過し、余分なインスタンスをどちらのセッションでも拒否した。改訂4の要求順も検証した。正式リリースは保留。

## OSTF ToolsのAUv3・CLAP混在試験で公開範囲を検査

前回のWindows CIでVST3・CLAPの保存と証跡の照合が通過した。AUv3・CLAPの混在試験にも公開範囲の検査を追加し、macOSが出力した証跡をLinuxで再検査する工程に接続した。この変更のCI結果は未確認。正式リリースは保留。

## OSTF Toolsの保存試験で公開インスタンスを照合

共通チェッカーに2台の公開範囲を検査するオプションを追加した。JavaScript参照試験と証跡の再検査を実行し、初回照会とUndo後の再起動で余分なインスタンスを検出した。独立DAWは未検証。正式リリースは保留。

## SDK対応範囲計画のPCM24処理とCLAPノート音量を4言語化

単体WAVの極性反転、DC補正、PCM24のコンテナ互換、区間抽出、連結、クレストファクターと、CLAPのノート音量を4言語の翻訳カタログに登録した。正式リリースは保留。

## SDK対応範囲計画の冒頭の検証記録を4言語化

SDK対応範囲計画の冒頭から、単体WAV処理、OSTF Toolsの応答検証、Distributed Sessionの保存結果の照会に関する記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## ライセンス方針とサンプル一覧の翻訳を補完

Portable DSPとCLAPサンプルのライセンス表示、および外部OSTFセッションのサンプルへの案内を4言語の閲覧版に反映した。正式リリースは保留。

## OSTF Toolsの応答検証と複数形式の試験手順を4言語化

Parameter Catalogの応答スキーマと、VST3・CLAP・AUv3を組み合わせた参照試験の手順を4言語で再生成した。正式リリースは保留。

## 進捗アーカイブ021の全100件を4言語の索引に掲載

記録2093〜2100の配布SDK再検証、Portable DSPのWAV入力検査、イントロを残した4小節生成を翻訳し、アーカイブ021の全100件を4言語の索引に掲載した。正式リリースは保留。

## 進捗アーカイブ021の配布SDK・5.4互換出力・即時編集を4言語化

記録2083〜2092の配布CI証跡とオフライン再検証、5.4互換OSTFPのFIR再生、外部ホストの操作照会と即時編集プロファイルを4言語の翻訳カタログに登録した。正式リリースは保留。

## 進捗アーカイブ021のマルチフォーマット設計とPortable DSP配布を4言語化

記録2073〜2082のOSTF Toolsのマルチフォーマット設計、Portable DSP独立配布、CLAPとVST3の保存・再起動・Undoの検証を4言語の翻訳カタログに登録した。正式リリースは保留。

## 進捗アーカイブ021のTrack Freeze・音楽生成・MusicXMLを4言語化

記録2063〜2072のTrack Freeze、音楽生成API、MusicXMLのテンポと録音タイミングの照合を4言語の翻訳カタログに登録した。正式リリースは保留。

## 進捗アーカイブ021のWALとProject Sync証跡を4言語化

記録2053〜2062のWALでの保存と同期、実VST3のProject Sync証跡、別プロセスによる再読込とLinuxでの再検証を4言語の翻訳カタログに登録した。正式リリースは保留。

## 進捗アーカイブ021の直接保存と中断復旧を4言語化

記録2043〜2052のOSTFP直接保存、初回保存とUndoの中断復旧、Project Syncの再試行と確定記録の照合を4言語の翻訳カタログに登録した。正式リリースは保留。

## 進捗アーカイブ021のParameter CatalogとProject Syncを4言語化

記録2033〜2042の保存済みオートメーション、Parameter Catalog、Project Syncの購読と復旧、マルチプラグイン共通契約の調査を4言語の翻訳カタログに登録した。正式リリースは保留。

## 進捗アーカイブ021の承認中の競合と再起動検証を4言語化

記録2025〜2032の古い提案の拒否、承認待ちの編集競合、同じ保存版からの再起動、時間指定レンダーの記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## 進捗アーカイブ014の全100件を4言語の索引に掲載

記録1390〜1400のVST3提案、Undo・Redoの保存競合、Windows VST3の通知再生を翻訳し、アーカイブ014の全100件を4言語の索引に掲載した。次はアーカイブ021の記録2025から続ける。正式リリースは保留。

## 進捗アーカイブ014のVST3通知と再接続を4言語化

記録1380〜1389のVST3通知の振り分け、順不同の改訂、読み取り範囲の変更、再接続前後の編集提案の検証を4言語の翻訳カタログに登録した。正式リリースは保留。

## 進捗アーカイブ014の保存引き継ぎと再試行を4言語化

記録1370〜1379のJavaScript・Python間のOSTFP引き継ぎ、管理役の停止後の保存確認、保持したZIPからの再試行、VST3 Toolのビュー照合を4言語の翻訳カタログに登録した。正式リリースは保留。

## 進捗アーカイブ014の外部再読込と保存競合の復旧を4言語化

記録1361〜1369のOSTFP再読込、保存応答を失った場合の照会、未保存編集の保護、競合後の明示的な破棄・再読込を4言語の翻訳カタログに登録した。正式リリースは保留。

## 進捗アーカイブ014のVST3同期とOSTFP保存・Undoを4言語化

記録1352〜1360の保存結果照会、VST3購読の差し替え、Coreと音声素材付きOSTFPの保存・Undo・同期を4言語の翻訳カタログに登録した。正式リリースは保留。

## 進捗アーカイブ014の認証付き復帰とSQLiteの保存確認を4言語化

記録1344〜1351の認証付きHTTPでの生成ジョブ復帰と取消、共有セッションのプロセス間接続、SQLiteの保存競合と操作記録の照合を4言語の翻訳カタログに登録した。正式リリースは保留。

## 進捗アーカイブ014のDAW図解と生成依頼の復帰を4言語化

記録1336〜1343のDAW拡張の図解、AI接続、Generation Exchangeでの復帰とAPI一覧の記録を4言語の翻訳カタログに登録した。正式リリースは保留。

## 閲覧版検査で不足するアーカイブの範囲を表示

閲覧版の検査が、アーカイブごとの収録件数と索引の範囲を照合するようにした。記録1332〜1335のDAW拡張機能、読み取り・同期、共有セッションを4言語の翻訳カタログに登録した。正式リリースは保留。

## 進捗アーカイブ022を完成させ4言語の索引に掲載

記録2180以降の残りを翻訳し、4言語のアーカイブページと索引を生成した。正式リリースは保留。

## 進捗アーカイブ022の生成・保存済みオートメーションを4言語化

`develop` の `12a77e3c` から記録2171〜2180の10件を翻訳カタログに登録した。一次ハイパス、3/4・6/8の生成、保存済みオートメーション、保存競合時の復元、複数デバイスの再読込を扱う。先頭80件を4言語で表示し、見出し320件、ローカルリンク188件、文書内アンカー112件、外部URL252箇所の原文との一致、コード表記と主要な数値を照合した。外部URLの到達性は未確認。未登録項目は117件から60件に減った。次は記録2181から続ける。正式リリースは保留。

## 進捗アーカイブ022のAUv3・CLAP保存証跡とDSPの記録を4言語化

`develop` の `f03e2bad` から記録2161〜2170の10件を翻訳カタログに登録した。AUv3とCLAPを同じOSTFPに保存して再起動・Undoした証跡、Portable DSPのFIR・リミッター・音源、オフライン生成の記録を扱う。先頭70件を4言語で表示し、見出し280件、ローカルリンク184件、文書内アンカー112件、外部URL252箇所の原文との一致、コード表記と主要な数値を照合した。外部URLの到達性は未確認。未登録項目は186件から117件に減った。次は記録2171から続ける。正式リリースは保留。

## 進捗アーカイブ022のPCM24試聴と混在プラグイン検証を4言語化

`develop` の `ff0269f2` から、記録2151〜2160の10件を翻訳カタログに登録した。PCM24の逆順・極性・DC補正とCLI・MCPの連携、OSTFPと制作ルーティング付きの試聴、VST3・CLAP・AUv3を組み合わせた編集・Undo・保存の参照試験を扱う。先頭60件を4言語で表示し、見出し240件、ローカルリンク176件、文書内アンカー108件、外部URL244箇所の原文との一致、コード表記と主要な数値を照合した。外部URLの到達性は未確認。未登録項目は315件から186件に減った。次は記録2161から続ける。正式リリースは保留。

## 進捗アーカイブ022の共通応答とWAVコンテナの検証を4言語化

`develop` の `f14d8d58` から、記録2141〜2150の10件を翻訳カタログに登録した。Python・JavaScript参照ホストの共通応答定義と、32ビットコンテナに24有効ビットを持つWAVのゲイン、フェード、正規化、トリム、チャンネル処理、連結、無音追加を扱う。先頭50件を4言語で表示し、見出し200件、ローカルリンク144件、文書内アンカー84件、外部URL204箇所の原文との一致、コード表記と主要な数値を照合した。外部URLの到達性は未確認。未登録項目は459件から315件に減った。次は記録2151から続ける。正式リリースは保留。

## 進捗アーカイブ022のPCM24処理とOSTF Tools応答検証を4言語化

`develop` の `b525afd8` から、記録2131〜2140の10件を翻訳カタログに登録した。PCM24のFIR・サチュレーション・コンプレッサー・ピークリミッター、音源の書き出しと計測、OSTF Toolsのカタログ・即時編集・Undoの応答検証を扱う。先頭40件を4言語で表示し、見出し160件、ローカルリンク104件、文書内アンカー52件、外部URL168箇所の原文との一致、コードの識別子と主要な数値を照合した。外部URLの到達性は未確認。アーカイブ022の未登録項目は585件から459件に減った。次は記録2141から続ける。正式リリースは保留。

## 進捗アーカイブ022の旧C ABI互換性とPCM24ディレイを4言語化

`develop` の `a1b5d26a` から、記録2121〜2130の10件を翻訳カタログに登録した。旧C ABIでの対応機能の確認、ソースZIPからの構築、インストール済みライブラリのC・C++・Python利用と公開関数の照合、PCM24固定ディレイの検証記録を扱う。確認済みの先頭30件を4言語で表示し、見出し120件、ローカルリンク64件、文書内アンカー24件、外部URL132箇所の原文との一致、コード表記と主要なバージョン番号を照合した。外部URLの到達性は未確認。アーカイブ022の未登録項目は687件から585件に減った。次は記録2131から続ける。正式リリースは保留。

## 進捗アーカイブ022の権限取り消しとWAV処理を4言語化

`develop` の `0fdc95da` から、記録2111〜2120の10件を翻訳カタログに登録した。MCPの承認中やSQLiteへのUndo準備後の権限取り消し、OSTFP保存、MusicXML再生の証跡、独立Portable DSPのWAV処理を扱う。確認済みの先頭20件を4言語で表示し、見出し80件、ローカルリンク48件、文書内アンカー16件、外部URL72箇所の原文との一致、コード表記と主要な数値を照合した。外部URLの到達性は未確認。アーカイブ022の未登録項目は786件から687件に減った。次は記録2121から続ける。正式リリースは保留。

## 進捗アーカイブ022の試聴とプラグイン権限を4言語化

`develop` の `5c5eca08` から、記録2101〜2110の10件を翻訳カタログに登録した。作曲先のトラックとドラムスロットの指定、CLIとMCPでの試聴、VST3同期の証跡、VST3・CLAP・AUv3の読み取り専用権限を扱う。別の進捗アーカイブへのリンクは、閲覧中の言語のページを開くように修正した。4言語の見出し40件、ローカルリンク20件、文書内アンカー12件、履歴間のリンク先16件を照合し、外部URL32箇所は原文と一致した。外部URLの到達性は未確認。アーカイブ022の未登録項目は882件から786件に減った。既存の001〜021を一括で再生成する検査では、翻訳カタログの未登録項目1371件が報告された。次は記録2111から続ける。正式リリースは保留。

## 進捗アーカイブ019の全100件を4言語の索引に掲載

`develop` の `be5f7305` から、記録1891〜1900の10件を登録した。PCM24の無音追加・連結・チャンネル分離と再結合、ゲイン・正規化・フェード・トリム・モノラル化・極性反転・DCオフセット除去の検証記録を翻訳した。全100件を4言語で生成し、各索引に追加した。対象の生成・再生成確認で未翻訳0件。400件の見出し、448件のローカルリンク、384件の文書内アンカー、コード表記と主要な数値を照合した。閲覧版全体の検証は588ページを確認し、未生成のアーカイブ022とその索引に起因する8件が残った。次はアーカイブ022の記録2101から進める。確認時の未登録項目は882件。正式リリースは保留。

## 進捗アーカイブ019のカタログ同期とPCM24対応を4言語化

`develop` の `4bedede1` から、記録1881〜1890の10件を翻訳カタログに登録した。対象はデバイスごとのカタログ改訂、権限内の差分と再取得、切断後の拒否と通知待ちの結果取得、WAVのクレストファクター計測、PCM24の解析・区間抽出・逆再生。確認済みの90件を4言語で表示し、360件の見出し、368件のローカルリンク、344件の文書内アンカー、コード表記と主要な実測値を照合した。アーカイブ019の未登録項目は177件から90件に減った。次は記録1891から続ける。アーカイブ022と閲覧版全体の検証は未完了。正式リリースは保留。

## 進捗アーカイブ019のパラメーター再照会と6/8拍子を4言語化

`develop` の `17b1d83e` から、記録1871〜1880の10件を翻訳カタログに登録した。対象はゲイン操作の対象識別、カタログの変更時におけるApplyとUndo、6/8拍子とProviderの拍子指定、CLAPの再照会とVST3のパラメーター名変更。確認済みの80件を4言語で表示し、320件の見出し、328件のローカルリンク、304件の文書内アンカー、コード表記とバージョン表記を照合した。アーカイブ019の未登録項目は249件から177件に減った。次は記録1881から続ける。アーカイブ022と閲覧版全体の検証は未完了。正式リリースは保留。

## 進捗アーカイブ019の複数デバイス保存と再読込を4言語化

`develop` の `5f48245a` から、記録1861〜1870の10件を翻訳カタログに登録した。対象はVST3・CLAPの共通OSTFP保存先、同製品インスタンスの識別、外部保存の再読込とロールバック、CLAPノート音量の実測、6/8生成、意味IDによるゲイン検出。確認済みの70件を4言語で表示し、280件の見出し、288件のローカルリンク、276件の文書内アンカー、識別子・数値・コード表記を照合した。アーカイブ019の未登録項目は330件から249件に減った。次は記録1871から続ける。正式リリースは保留。

## 進捗アーカイブ019の点の挿入・削除と複数デバイス同期を4言語化

`develop` の `9e3d5824` から、記録1851〜1860の10件を翻訳カタログに登録した。対象は保存済みオートメーション点の挿入・削除とUndo、VST3とCLAPを同時に扱う参照ホスト、接続ごとの権限と結果の分離、確定後のビュー発行。確認済みの60件を4言語で表示し、240件の見出し、244件のローカルリンク、240件の文書内アンカー、識別子・数値・コード表記を照合した。アーカイブ019の未登録項目は423件から330件に減った。次は記録1861から続ける。正式リリースは保留。

## 進捗アーカイブ019の保存競合と応答消失からの復元を4言語化

`develop` の `11fb2959` から、記録1841〜1850の10件を翻訳カタログに登録した。対象は保存競合での音声復元、Apply・Undoの保存応答の回収、実プラグインの再オープンと同期、型付き提案検証API、保存済みオートメーション点の挿入。確認済みの50件を4言語で表示し、200件の見出し、204件のローカルリンク、200件の文書内アンカー、識別子・数値・コード表記を照合した。アーカイブ019の未登録項目は492件から423件に減った。次は記録1851から続ける。正式リリースは保留。

## 進捗アーカイブ019の保存競合・再送・権限失効を4言語化

`develop` の `5590623b` から、記録1831〜1840の10件を翻訳カタログに登録した。対象は競合保存やUndo後のVST3提案取り直し、共通の数値編集と精度による拒否、同時再送の一度だけの適用、接続ごとの権限、確定した状態のOSTFP保存と同期。確認済みの40件を4言語で表示し、160件の見出し、164件のローカルリンク、160件の文書内アンカー、識別子・数値・コード表記を照合した。アーカイブ019の未登録項目は579件から492件に減った。次は記録1841から続ける。正式リリースは保留。

## 進捗アーカイブ019の保存済みオートメーションとVST3 Toolを4言語化

`develop` の `9880dc4d` から、記録1821〜1830の10件を翻訳カタログに登録した。対象はVST3とCLAPの保存レーン再生、ブロック境界とシーク、保存競合時の編集とUndo、実VST3 Toolの同期と提案。確認済みの30件を4言語で表示し、120件の見出し、124件のローカルリンクとリンク先アンカー、識別子・数値・コード表記を照合した。アーカイブ019の未登録項目は687件から579件に減った。次は記録1831から続ける。正式リリースは保留。

## 進捗アーカイブ019のパラメーター型とブロック自動化を4言語化

`develop` の `fce1b5c9` から、記録1811〜1820の10件を翻訳カタログに登録した。対象はVST3のProject Sync搬送、型付きカタログと提案、VST3・CLAPの真偽値と選択式、CLAPのブロックオートメーション。確認済みの20件を4言語で表示し、80件の見出し、84件のローカルリンクとリンク先アンカー、識別子・数値・コード表記を照合した。アーカイブ019の未登録項目は804件から687件に減った。次は記録1821から続ける。正式リリースは保留。

## 進捗アーカイブ019のプラグイン状態とProject Syncを4言語化

`develop` の `3276bf29` から、記録1801〜1810の10件を翻訳カタログに登録した。対象はOSTF Toolsの模擬パラメーター操作、VST3とCLAPの音声照合、OSTFPへの状態保存と復元、SQLiteの保存競合、Project Syncの権限付きビュー。4言語の表示で40件の見出し、44件のローカルリンクとリンク先のアンカーを照合した。アーカイブ019の未登録項目は912件から804件に減った。次は記録1811から続ける。正式リリースは保留。

## 進捗アーカイブ018の全100件を4言語で公開

`develop` の `11be9c1b` から、記録1781〜1800のノート別ゲインと周波数、和声的短音階、正確なサンプル位置、CLAPのPitch Bend、6/8のHarmonyとRhythmを翻訳した。アーカイブ018の全100件と4言語の索引を生成し、017と018の再生成チェックで未登録0件を確認した。018の400件の見出し、432件のローカルリンク、328件の文書内アンカー、12件の外部リンク、言語切り替えと識別子を照合した。全資料チェックの失敗はアーカイブ019・022と索引の未掲載に伴う12件。次はアーカイブ019の記録1801から続ける。正式リリースは保留。 [日本語版アーカイブ018](read/ja/docs/PROGRESS-018.md)

## 進捗アーカイブ018の3パート編曲とノート別ゲインを4言語化

`develop` の `6f69a834` から、記録1771〜1780の10件を翻訳カタログに登録した。3/4のPhrase生成・OSTFP保存・ドラムを含む試聴、BiquadのSDK間照合、4小節の編曲・試聴・比較図、ノート別ゲインが対象。ドラムの試聴節には4言語で共通のリンク先を追加した。確認済みの80件を4言語で表示し、320件の見出し、312件のローカルリンク、284件の文書内アンカー、12件の外部リンクとコミット識別子・バージョン番号を照合した。アーカイブ018の未登録項目は426件から279件に減った。次は記録1781から続ける。正式リリースは保留。

## 進捗アーカイブ018の一次ハイパスと3/4生成を4言語化

`develop` の `941c757e` から、記録1761〜1770の10件を翻訳カタログに登録した。対象は3/4でのHarmony試聴、一次ハイパスのC++・C・Python・WAV・MCPからの利用と実測、固定3/4のHarmony Provider・Melody・Bass。確認済みの70件を4言語で表示し、280件の見出し、268件のローカルリンク、248件の文書内アンカー、12件の外部リンク、コミット識別子とバージョンを照合した。アーカイブ018の未登録項目は555件から426件に減った。次は記録1771から続ける。正式リリースは保留。

## 進捗アーカイブ018のtanh実測とHarmonyの種子・拍子を4言語化

`develop` の `e37690e2` から、記録1751〜1760の10件を翻訳カタログに登録した。対象はtanhの実測曲線とWAV・MCP処理、Harmonyの種子、生成位置と表示小節番号、固定3/4の和声生成。リンク検証で日本語の見出しを使うリンクが他言語では対応する節へ移動できないことを確認し、4言語のガイドに共通のアンカーを追加した。確認済みの60件を4言語で表示し、240件の見出し、228件のローカルリンク、212件の文書内アンカー、12件の外部リンクを照合した。アーカイブ018の未登録項目は699件から555件に減った。次は記録1761から続ける。正式リリースは保留。 [生成位置と小節番号](MUSIC_GENERATION_ENGINE.ja.md#generation-bar-numbering)

## 進捗アーカイブ018のハードクリップとtanhサチュレーションを4言語化

`develop` の `aed1eb10` から、記録1741〜1750の10件を翻訳カタログに登録した。対象は2小節のPhrase試聴、共有ライブラリごとに異なるMCPの即時停止対応、C++・C・Python・WAV・MCPのハードクリップ、独立C++のtanhサチュレーション。確認済みの50件を4言語で表示し、200件の見出し、188件のローカルリンク、176件の文書内アンカー、12件の外部リンクとコミット識別子・バージョン番号を照合した。アーカイブ018の未登録項目は831件から699件に減った。次は記録1751から続ける。正式リリースは保留。

## 進捗アーカイブ018のWAV合成・2小節生成・ノート即時停止を4言語化

`develop` の `97174507` から、記録1731〜1740の10件を翻訳カタログに登録した。対象はWAV合成のメモリ割当と3 OSの検証、2小節のPhrase生成、C++・C・Python・WAVでのノート即時停止。確認済みの40件を4言語で表示し、160件の見出し、148件のローカルリンク、136件の文書内アンカー、12件の外部リンク、コミット識別子とバージョン番号を照合した。アーカイブ018の未登録項目は975件から831件に減った。次は記録1741から続ける。正式リリースは保留。

## 進捗アーカイブ018のCLAP音源と単体ZIPの記録を4言語化

`develop` の `30d1e8da` から、記録1721〜1730の10件を翻訳カタログに登録した。複数ボイスのWAV出力、CLAP音源と処理時間の計測、テンポ変更を含む試聴、独立ソースZIP、和声の変格終止が対象。確認済みの30件を4言語で表示し、120件の見出し、120件のローカルリンク、108件の文書内アンカー、コミット識別子とバージョン番号を照合した。アーカイブ018の未登録項目は1110件から975件に減った。次は記録1731から続ける。正式リリースは保留。

## 進捗アーカイブ018のディレイ・CLAP状態・複数ボイスを4言語化

`develop` の `62f2efce` から、記録1711〜1720の10件を翻訳カタログに登録した。音源とディレイのミックス、別プロセスの和声生成、CLAP音源のゲイン保存・復元、C++・C ABI・Pythonからの複数ボイス利用が対象。確認済みの20件を4言語で表示し、80件の見出しとリンク、リンク先のアンカー、コミット識別子とバージョンを照合した。アーカイブ018の未登録項目は1245件から1110件に減った。次は記録1721から続ける。正式リリースは保留。

## 進捗アーカイブ018の単音音源とCLAPの記録を4言語化

`develop` の `d007c04f` から、記録1701〜1710の10件を翻訳カタログに登録した。単音音源のチャンネル別出力、CLAPでのMIDI入力、C ABI・Python・MCPからの利用、PhraseのOSTFP適用、CLAPリミッターの非正規化数処理が対象。4言語の表示で40件の見出しとリンク、そのアンカー、コミット識別子とバージョン番号を照合した。アーカイブ018の未登録項目は1371件から1245件に減った。次は記録1711から続ける。正式リリースは保留。

## 進捗アーカイブ017の全100件を4言語で公開

`develop` の `804843cd` から、記録1681〜1700の先読みリミッター、メロディー・ベース・リズム・Phrase生成、独立サイン波音源を翻訳した。アーカイブ017の全100件と索引を4言語で生成し、未登録0件を確認した。400件の見出し、472件のローカルリンク、396件の文書内アンカー、外部リンク244件、言語切り替えとSHA-256値を照合した。次は未登録1371件のアーカイブ018を記録1701から進める。正式リリースは保留。 [日本語版アーカイブ017](read/ja/docs/PROGRESS-017.md)

## 進捗アーカイブ017の独立コンプレッサーと和声生成を4言語化

`develop` の `366053c5` から、記録1671〜1680の10件を翻訳カタログに登録した。独立コンプレッサーのC ABI・Python・MCPからの利用、4小節のオフライン和声、既存OSTFPへの適用、C++のピークリミッターが対象。確認済みの80件を4言語で表示し、320件の見出し、348件のローカルリンク先、316件の文書内アンカー、240件の外部リンク、SHA-256値の維持を照合した。アーカイブ017の未登録項目は354件から228件に減った。次は記録1681から続ける。正式リリースは保留。

## 進捗アーカイブ017のFIR・リミッター・生成設計の記録を4言語化

`develop` の `c7599f96` から、記録1660〜1670の11件を翻訳カタログに登録した。対象はOSTFPとWAVのFIR係数、ステレオリミッターと先読み、独立コンプレッサー、オフライン音楽生成の設計提案。確認済みの70件は4言語で訳文が表示され、280件の見出し、308件のローカルリンク先、216件の外部リンクの維持を照合した。アーカイブ017の未登録項目は480件から354件に減った。次は記録1671から続け、全100件が揃った時点で各言語のページと索引を書き出す。正式リリースは保留。

## AUv3とCLAPの保存・再起動・Undoの証跡を確認

`develop` の `ae85b84d` でmacOSの混在試験が通過した。即時変更と、OSTFP保存後に別プロセスで開き直す試験の双方で、モノラルのAUv3とステレオのCLAPのPCM、両デバイスの保存先ID、Undoの結果を照合した。CI内で証跡を再検証し、GitHub Actionsに `macos-au-clap-checkpoint` があることを確認した。独立DAWとAAXは未検証。配布CIの進捗アーカイブ017を集計したところ、翻訳済みの登録が必要な項目は480件だった。次は開発記録1660から翻訳と検証を進める。正式リリースは保留。 [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651632199/job/146088777144) · [検証証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651632199/artifacts/15988616486)

## AUv3とCLAPを同じOSTFPへ保存する参照試験

`develop` の `646248b5` でmacOSの別プロセス版が通過した。次にAUv3とCLAPを別々のデバイスIDへ結び、同じOSTFPへの保存、プロセスを再起動しての復元、Undoを調べる試験をCIに追加した。音声はAUv3のモノラルとCLAPのステレオを個別に照合し、保存したデバイスID・ネイティブ状態・配布試験モジュールの識別情報を記録する。次はmacOSの保存試験結果と証跡を確認する。Ubuntuの配布試験では独立パッケージの検証後に、4言語の進捗アーカイブ017・018・019・022の欠落が残った。正式リリースは保留。 [macOSの別プロセス試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651319551/job/146087796685) · [Ubuntuの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651053669/job/146086954556)

## 別プロセスから異なる形式のプラグインを編集する

`develop` の `cf995af7` でmacOSのAUv3とCLAPを同一参照セッションで検証した。続いて混在試験に `--pipe` を追加した。WindowsのVST3とCLAPでは別プロセスから共通要求を合意し、各プラグインの適用とUndoの結果を取得した。ホストは承認時の実PCMと操作対象外の内部状態を照合し、クライアント終了時に両方が元どおりであることを確認した。macOSの別プロセス版もCIに追加した。次は同ジョブと配布CIを確認する。正式リリースは保留。 [AUv3とCLAPの同一セッション検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47651053669/job/146086954271)

## 異なるプラグイン形式を1つのセッションで編集してUndoする

`develop` の `c944684a` から、同じ参照ホストで別形式のプラグインを順に編集・Undoする試験を追加した。WindowsのVST3とCLAPで、対象の25%ゲインに対応する全PCMサンプルとUndo後の復元を照合し、相手側の音声と内部状態のバイト列が変わらないことを確認した。再送は同じ結果を返し、承認は各デバイスの適用とUndoに1回ずつだった。macOSのAUv3とCLAPを組み合わせる同じ試験を `tools-au-clap-reference` に追加した。前回のOSTFP試聴は3 OSのジョブを通過した。配布試験ではAPIリファレンスからサンプルへの行番号が古く失敗したため、参照を再生成した。次は混在試験と配布試験の結果を確認する。独立DAWの確認とAAXの接続条件は残る。正式リリースは保留。 [混在試験](../examples/sdk/tools-editing/check_mixed_native_parameter.py) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47650300811)

## 制作ルーティング付きの生成フレーズをOSTFPに保存して試聴する

`0bdd7cbf` のOSTFP試聴はWindows・macOS・UbuntuのCIを通過した。JavaScriptとPythonのフレーズ生成例に `--output-project` を追加した。Windowsでは3/4のサンプルを両言語で保存し、出力全体の一致、宣言されたCoreハッシュ、マスターへの3ルートと添付ファイル、既存出力の上書き拒否を確認した。生成済みOSTFPの第2小節をMCPでPCM24にすると、取り出した単体CoreからのWAVに全バイト一致し、プロジェクトも試聴前後で同じだった。インストール済みSDK検証に保存例を組み込み、4言語ガイドを更新した。次はホストCIと、独立ホストまたは共通クライアントの相互運用を進める。正式リリースは保留。 [ルーティング付きの作曲と試聴](MUSIC_GENERATION_ENGINE.ja.md) · [OSTFP試聴のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47649854000)

## OSTFPのCoreスコアを開いて同じフレーズを試聴する

`d6bcf81e` のPCM24試聴はWindows・macOS・UbuntuのCIを通過した。直接レンダー用の試聴プログラムとMCP試聴で、OSTFP 2.0からManifestが宣言するCoreスコアを読めるようにした。Windowsでは `scores/reviewed.ostf` を宣言したプロジェクトと単体スコアで同じ音符プログラムを得た。Coreのハッシュが不一致の場合は出力を作る前に拒否した。MCPでは同じPCM24フレーズのWAVが全バイト一致し、プロジェクトのバイト列を保持した。4言語ガイドを更新した。次はCIと、付随文書を含むOSTFPでの確認を進める。正式リリースは保留。 [作曲したフレーズの試聴](MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [PCM24試聴のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47649356171)

## 生成したフレーズの試聴をMCPでPCM24にする

Music Generation Engineの試聴例で `--sample-bits 24` を選べるようにした。Windowsでは、表示小節13のベースだけを保存済みベロシティーでレンダーし、MCPの257フレーム単位と直接レンダラーの4,096フレーム単位の出力がステレオ90,000フレームで全バイト一致した。PCM16の1段より小さい非ゼロのサンプル値を確認し、既定PCM16、短い音、独自トラックID、出力先の衝突も照合した。4言語の試聴ガイドを更新し、既存のUbuntuに加えてWindows・macOSのCIにも試聴試験を接続した。次はホストCIを確認し、OSTFP内のScoreを同じ試聴経路に接続する。正式リリースは保留。 [作曲した4小節の試聴](MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

## CLIとMCPをつないでPCM24を補正し、出力を検査する

Windowsの単体MCP試験で、32ビットコンテナの24有効ビットを持つステレオ6フレームをCLIでトリムし、元の開始位置1の4フレームをMCPへ渡した。DC補正とゲイン0.5を適用し、検査で左右のピーク `1 / 2^23` と `3 / 2^23`、実効値、平均ゼロを照合した。出力のPCM24は独立した期待値とバイト単位で一致し、入力ファイルも確認した。4言語ガイドに入力形式の見つけ方と `artifact.name` による操作のつなぎ方を追加した。前回のUbuntu・Windows CIは通過し、macOSは確認を続けている。次は新しい通し試験のCIを確認し、Music Generation EngineとOSTF Toolsの既存計画から次の相互運用項目を選ぶ。正式リリースは保留。 [単体WAVガイド](read/ja/sdk/portable-dsp/README.md#apply-gain-to-a-wav-file) · [DC除去のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47648704001)

## 32ビットコンテナのPCM24 WAVのDCオフセットを補正する

`b8045d5e` の極性反転はWindows・macOS・UbuntuのCIを通過した。単体のDCオフセット除去も32ビットコンテナの24有効ビットを読み、各チャンネルの平均値を差し引いて3バイト格納PCM24を書き出す。WindowsのCLIで飽和、正負の端数処理、空入力、処理ブロックをまたぐステレオと不正パディングを照合した。MCPでは左右の平均がPCM24の59段分と−6段分の入力を補正し、出力を再検査して両チャンネルの平均がゼロになったことを確認した。単体WAVコマンドの入力判定を共通化し、4言語ガイドを更新した。次は3 OSのCIと、OSTF文書を使わずに複数の操作をつないだ場合の検証を進める。正式リリースは保留。 [DCオフセット除去](read/ja/sdk/portable-dsp/README.md#center-a-wav-around-zero) · [極性反転のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47648197792)

## 32ビットコンテナのPCM24 WAVの極性を直接反転する

`65c73628` の逆順処理はWindows・macOS・UbuntuのCIを通過した。単体の極性反転も32ビットコンテナの24有効ビットを直接入力し、3バイト格納PCM24を書き出す。Windowsではモノラル、左右の片チャンネル、空入力、処理ブロックをまたぐ飽和を照合した。未選択側の不正パディングは検出して出力を取り消した。MCPで右だけを反転したときの飽和1サンプルと、モノラルにしたときに残るPCM24の1段分を確認した。4言語ガイドを更新した。次は3 OSのCIと、DCオフセット除去の入力対応を進める。正式リリースは保留。 [WAVの極性反転](read/ja/sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav) · [逆順処理のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47647843150)

## 32ビットコンテナのPCM24 WAVをフレーム単位で逆順にする

`0502a8f5` の無音追加はWindows・macOS・UbuntuのCIを通過した。単体WAVの逆順処理も32ビットコンテナの24有効ビットを直接読み、フレーム内のサンプル値と左右の順序を保って3バイト格納PCM24を書き出す。WindowsのCLIで奇数バイトのモノラル、空入力、8,201フレームのステレオを照合した。先頭フレームの不正パディングを後続ブロックの書き出し後に検出しても、出力が残らないことを確認した。MCPでも2回の反転で元のPCM24にバイト単位で戻った。4言語ガイドを更新した。次は逆順処理のCIと、極性反転の入力対応を進める。正式リリースは保留。 [WAVの逆順処理](read/ja/sdk/portable-dsp/README.md#reverse-a-wav-in-time) · [無音追加のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47647475134)

## 32ビットコンテナのPCM24 WAVに前後の無音を加える

`6e3c77f9` のWAV連結はWindows・macOS・UbuntuのCIを通過した。単体WAVの無音追加も32ビットコンテナの24有効ビットを直接読み、元のサンプル値とチャンネル順を保って3バイト格納PCM24を書き出す。Windowsでは奇数バイトのモノラル、ステレオ、空入力、無音追加0、不正パディングを照合した。MCPでは先頭に4,103フレーム、末尾に1フレームを追加し、応答の位置から元の3フレームをバイト単位で復元した。4言語ガイドを更新した。次はCIと、ステレオのチャンネル順を保ったフレーム逆順処理を進める。正式リリースは保留。 [無音の追加](read/ja/sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav) · [連結のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47647113329)

## 異なる格納形式のPCM24 WAVを再生順に連結する

`b1c4c890` のステレオ結合はWindows・macOS・UbuntuのCIを通過した。単体WAV連結で、サンプルレート・チャンネル数・有効ビット数の同じWAVを、パック形式PCM24と32ビットコンテナの組み合わせでも扱えるようにした。WindowsのCLIでは、片側と両側の32ビットコンテナ入力、奇数・偶数バイトのモノラル、空入力、4,097フレームのステレオを検証した。不正なパディングはどちらの入力でも出力を残さず拒否した。MCPでは3フレームの後ろに2フレームを連結し、返された位置から後半を切り出して元と一致することを確認した。4言語ガイドを更新した。次は連結のCIを確認し、無音を加える処理にも入力対応を広げる。正式リリースは保留。 [WAV連結](read/ja/sdk/portable-dsp/README.md#append-one-wav-after-another) · [ステレオ結合のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47646699187)

## 異なるコンテナのPCM24モノラルWAVをステレオに結合する

`d7707162` のダウンミックスと片チャンネル抽出はWindows・macOS・UbuntuのCIを通過した。単体のステレオ結合で、サンプルレートとフレーム数が同じPCM24モノラルWAVを、3バイト格納と32ビットコンテナを組み合わせて扱えるようにした。Windowsでは0フレームと4,103フレームで片側と両側の入力を照合し、左右のサンプルと入力ごとのコンテナ幅を確認した。データのバイト数が同じでもフレーム数が違う入力を拒否し、どちらかの後半に不正なパディングがある場合は出力が残らなかった。MCPでも混在入力と出力を照合した。4言語ガイドを更新した。次は結合のCIを確認し、ファイルを時間方向に連結する処理の入力対応を進める。正式リリースは保留。 [ステレオ結合](read/ja/sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo) · [チャンネル操作のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47646343589)

## 32ビットコンテナの24有効ビットWAVからモノラルを作る

`e855b4b9` のトリムはWindows・macOS・UbuntuのCIを通過した。ダウンミックスと片チャンネル抽出は、32ビットコンテナの24有効ビットを直接読み、モノラルの3バイト格納PCM24を書き出す。WindowsのCLIとMCPでパック形式の入力と同じ出力を確認した。CLIでは左右を平均したときの正負の端数、4,096フレームをまたぐ抽出、未選択チャンネルの不正パディングによる出力中止を照合した。4言語ガイドを更新した。次は3 OSのCIを確認し、互換性のあるモノラル2本をステレオへ結合する入力対応を進める。正式リリースは保留。 [ダウンミックス](read/ja/sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono) · [トリムのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47645878129)

## 32ビットコンテナの24有効ビットWAVの前後をトリムする

`4ac3544b` のノーマライズはWindows・macOS・UbuntuのCIを通過した。単体のWAVトリムも32ビットコンテナの24有効ビットを直接読み、残した範囲を3バイト格納のPCM24として書き出す。WindowsのCLIでは、しきい値と同じ振幅の端を除き、内部の無音と元の開始位置を保つことを確認した。ステレオで4,096フレームをまたぐ例、空データ、切り捨てる領域の不正なパディングも照合した。MCPでは元の5フレームから開始位置1の3フレームを出力し、後続フェードのサンプル値まで確認した。4言語ガイドを更新した。次はトリムのCIと、ステレオからモノへのダウンミックスの入力対応を進める。正式リリースは保留。 [WAVトリム](read/ja/sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav) · [ノーマライズのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47645532673)

## 32ビットコンテナの24有効ビットWAVのピークをそろえる

`8f02bc1e` のフェードはWindows・macOS・UbuntuのCIを通過した。単体のWAVノーマライズも32ビットコンテナから24有効ビットでピークを測り、3バイト格納のPCM24を書き出す。WindowsのCLIとMCPで、元のピークが `2^-22` の短い入力から、出力の整数値 `2097152, -1048576` と実測ピーク `0.25` を確認した。両端の非対称な最大値、無音、空データ、後続ブロックのステレオピーク、不正パディングも照合した。4言語ガイドを更新した。次はノーマライズのCIを確認し、元のフレーム位置を保ったトリムの入力対応を進める。正式リリースは保留。 [WAVノーマライズ](read/ja/sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak) · [フェードのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47645173479)

## 32ビットコンテナの24有効ビットWAVを直接フェードする

`fac2002e` のゲイン変更はUbuntuとmacOSのCIで通過し、WindowsのCIも確認を続けている。単体のWAVフェードは32ビットコンテナの24有効ビットを直接入力でき、出力は3バイト格納のPCM24になる。Windowsの8,194フレームのステレオ試験では、処理ブロックをまたぐ両端のフェードを全サンプルで照合した。後半に不正なパディングがある場合は失敗し、出力が残らないことを確認した。MCPでは出力の整数値 `0, 1, -1`、ピーク `2^-23` と入力・出力のビット数を照合した。4言語ガイドを更新した。次はホストCIを確認し、単体ノーマライズの24有効ビット入力を進める。正式リリースは保留。 [WAVフェード](read/ja/sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav) · [ゲインのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47644855131)

## 32ビットコンテナの24有効ビットWAVにゲインを適用する

`2c5b08eb` のWindows・macOS CIで、OSTF Toolsのカタログ応答試験が通過した。Portable DSPの単体WAVゲインは32ビットコンテナの24有効ビットを直接読み、同じサンプルレート、チャンネル数、フレーム数の3バイト格納PCM24を書き出す。WindowsのCLIではゲイン1、0.5、2の結果がパック形式PCM24からの処理と一致した。モノラル・ステレオ、空データ、4096フレームをまたぐ入力、非ゼロのパディングを照合した。MCPで出力の整数値 `-4194304, 1, -1` と入力・出力のビット数を確認した。4言語ガイドを更新した。次は3 OSのCIを確認し、単体フェードの入力対応を進める。正式リリースは保留。 [WAVゲイン](read/ja/sdk/portable-dsp/README.md#apply-gain-to-a-wav-file) · [OSTF ToolsのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47644311717)

## 未知の対象と形式不備のカタログ応答を外部クライアントで照合する

`42aef0a6` を基に、外部パイプ試験で未登録のインスタンスが `catalog: null`、インスタンスIDのない要求が `invalid-request` になることを照合した。WindowsではNodeの模擬ホストとネイティブVST3・CLAPを使う参照ホストの双方で、公開された5種類の応答定義と実際の応答が一致した。読み取り専用のピアはPreviewとApplyを拒否し、結果の記録と改訂の変更がなかった。既存の4言語の説明が適用される試験変更で、次はWindows CIの `portable-dsp-clap-validator` とmacOSの `tools-au-reference` を確認する。正式リリースは保留。 [応答の仕様](read/ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

## PythonとJavaScriptの参照ホストで応答スキーマを共通化する

`279f4c19` のmacOS AUv3保存試験で、即時編集の5種類の応答検証が通過した。参照ホストの定義を1つのJSONに移し、Pythonの従来の定義と構造が一致することを確認した。Windowsでは別プロセスのPythonクライアントでJavaScriptホストの定義と実際の応答を照合した。読み取り専用のデバイスと値が非公開のパラメーターを含む構成でも試験し、Undo後の両PCMが元に戻った。4言語の仕様を更新した。次は `tools-au-reference` の `check_parameter_pipe.py --require-reply-schemas` とネイティブAUv3の保存試験を確認する。正式リリースは保留。 [パラメーターカタログ](read/ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [AUv3保存試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47643918550/job/146064363599)

## AUv3の保存試験で即時編集の応答を検証する

`develop` の `315012ee` を基に、既存のmacOS AUv3保存試験のクライアントにカタログ・Preview・Apply・結果取得・Undoの応答検証を追加した。Windows上の模擬ホストで、Applyと結果取得が改訂2・値25を返し、Undoが改訂3で値75を復元することを照合した。変更は試験クライアントのみのため、4言語の応答の説明がそのまま適用される。次はmacOSの `tools-au-reference` で `check_saved_au_mcp.py` のネイティブAUv3結果を確認する。正式リリースは保留。 [AUv3保存の参照手順](read/ja/examples/sdk/tools-editing/README.md)

## OSTF Toolsの即時編集結果をクライアントから検証する

`develop` の `2a33ea5a` に対するmacOS AUv3とWindows VST3・CLAPのCIで、カタログ応答の検証が通過した。参照パイプとMCPにPreview、Apply、結果の再取得、Undoの応答スキーマを追加した。Windowsでは、ネイティブのVST3・CLAP編集、古い提案と権限取り消し、SQLiteのDELETE・WAL両モードでの結果の再取得とOSTFPの完全な復元を照合した。確定結果に改訂がなければ検証が失敗し、Project Syncへの通知待ちを表す応答は通過した。次はmacOSの保存試験でも即時編集の各応答を検証する。独立DAWとAAXは未検証、正式リリースは保留。 [応答の仕様](read/ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [カタログ応答のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47643519928)

## OSTF Toolsのカタログ応答をMCPから検証できるようにする

`develop` の `e533a929` から、参照パイプの `read-catalog` とMCPの `ostf_read_catalog` に共通の応答JSON Schemaを公開した。WindowsのVST3・CLAPで許可済み、読み取り専用、非公開の応答を検証した。共通フィクスチャで数値・真偽値・選択肢を照合し、読み取り権限のない値を含む応答を拒否した。既存のWAV比較もWindows・macOS・UbuntuのCIで通過した。次はmacOSの `tools-au-reference` で `check_timed_audio_mcp.py` のAUv3結果を確認し、即時編集のPreviewとApplyの応答定義を追加する。独立DAWとAAXホストの検証は継続、正式リリースは保留。 [パラメーターカタログ](read/ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) · [WAV比較のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47642756740)

## 24有効ビットのWAVを容器の違いが分かる形で比較する

developの `342209c5` に対するWindows・macOS・UbuntuのCIで、PCM24音源の生成と別のMCPサーバーによる計測が通過した。WAV比較では、どちらかがPCM24の場合に両側の有効ビット数を返し、32ビットコンテナを使った側だけに容器のビット数を記録する。Windowsで32ビットコンテナとパック形式の両方向、PCM16とPCM24の比較、コンプレッサーで32ビットコンテナの入力をパック形式に書き出した場合のピークとRMSをPCMに照合した。4言語ガイドを更新し、履歴017は記録1659までの236見出し、248件の言語別リンク、184件の外部リンクを照合した。次は3 OSの比較試験と記録1660を確認する。正式リリースは保留。 [WAV比較の利用ガイド](read/ja/sdk/portable-dsp/README.md#export-the-peak-differences-as-json) · [音源計測のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47642173543)

## PCM24音源を別のMCPサーバーで計測する

developの `0ff08be7` に対するWindows・macOS・UbuntuのCIで、PCM24の単音、ディレイセンド、複数ボイスの書き出しが通過した。2つのローカルMCPサーバーを使う独立クライアントに `--sample-bits 24` を追加した。Windowsでは、インストール済みCライブラリで生成した音を独立ビルドのWAV検査に渡し、出力バイト列、ピークの整数値32、ピーク位置とRMSを照合した。2フレームのディレイ後は最初のピークがフレーム1から3に移った。Windows・macOSのCIからも検査サーバーに接続するようにした。4言語ガイドを更新し、履歴017は記録1657までの228見出し、240件の言語別リンク、180件の外部リンクを照合した。次は3 OSの検査結果と記録1658を確認する。正式リリースは保留。 [音源の計測ガイド](read/ja/sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp) · [音源書き出しのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47641645479)

## 独立音源からPCM24 WAVを書き出す

developの `0548726c` に対するWindows・macOS・UbuntuのCIでPCM24リミッターと先読みの試験が通過した。単音、ディレイセンド、複数ボイスの正弦波音源に、CLIの `--sample-bits 24` とMCPの `sampleBits` を追加した。WindowsではWAV試験16件が通過し、現行と旧CライブラリでCLIとMCPのPCM24が一致した。モノラルの小さな音はピークの整数値32を保持し、生成したWAVをMCPからPCM24ディレイに渡して位置の変化を確認した。4言語ガイドを更新し、履歴017は記録1655までの220見出し、232件の言語別リンク、172件の外部リンクを照合した。次は3 OSの音源試験と記録1656を確認する。正式リリースは保留。 [音源の利用ガイド](read/ja/sdk/portable-dsp/README.md#render-a-json-note-program-to-pcm16-wav) · [リミッターのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47641057833)

## PCM24 WAVのピークリミッターで整数の上限と長さを保つ

developの `6bdcb3c9` に対するWindows・macOS・UbuntuのCIでPCM24コンプレッサーの試験が通過した。先読みの有無にかかわらず、ピークリミッターのCLIとMCPもパック形式のPCM24と、Python 3.12以降で利用できる32ビットコンテナ内の24有効ビットを処理できるようにした。Windowsでリミッター9件と共通のWAV処理34件が通過した。PCM24で102.75段階に当たる上限を指定すると、出力の絶対値は102以下だった。先読み5フレームより短い1フレームの入力でも、遅延を補償して同じ長さで書き出した。現行版と旧版でCLIとMCPの結果が一致した。4言語ガイドを更新し、履歴017は記録1653までの212見出し、224件の言語別リンク、172件の外部リンクを照合した。次は3 OSのリミッター試験と記録1654を確認する。正式リリースは保留。 [ピークリミッターの利用ガイド](read/ja/sdk/portable-dsp/README.md#limit-peaks-in-a-pcm16-wav) · [コンプレッサーのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47640565446)

## PCM24 WAVのコンプレッサーでリリースを測る

developの `734412df` に対するWindows・macOS・UbuntuのCIでPCM24のサチュレーション試験が通過した。コンプレッサーのCLIとMCPもパック形式PCM24と、Python 3.12以降で利用できる32ビットコンテナ内の24有効ビットを読み取れるようにした。WindowsのWAV試験7件が通過した。48 kHzステレオのリリース区間で小さな入力の整数値128が102になり、ブロック幅を変えても出力が一致した。現行版と旧版のCライブラリでCLIとMCPを照合し、32ビットコンテナの入力からも同じパック形式のサンプルが得られた。4言語ガイドを更新し、履歴017は記録1651までの204見出し、212件の言語別リンク、164件の外部リンクを照合した。次は3 OSのコンプレッサー試験と記録1652を確認する。正式リリースは保留。 [コンプレッサーの利用ガイド](read/ja/sdk/portable-dsp/README.md#compress-pcm16-wav) · [サチュレーションのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47640174211)

## ハードクリップとtanhサチュレーションでPCM24を処理する

developの `e044525c` に対するWindows・macOS・UbuntuのCIで、PCM24のFIRと既存のWAV処理が通過した。ハードクリップとtanhのCLIとMCPにPCM24を追加した。WindowsでWAV試験6件が通過し、Python 3.12以降の32ビットコンテナ内の24有効ビットをtanhで処理して、パック形式のPCM24として保存できることを確認した。どちらの処理もCLIとMCPの結果が一致し、PCM16の量子化幅より小さい振幅を保持した。サチュレーションの追加前のライブラリでは対応項目だけが表示された。4言語ガイドを更新し、履歴017は記録1649までの196見出し、196件の言語別リンク、156件の外部リンクを照合した。次は3 OSのサチュレーション試験と記録1650を確認する。正式リリースは保留。 [サチュレーションの利用ガイド](read/ja/sdk/portable-dsp/README.md#standalone-hard-clip-wav) · [PCM24 FIRのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47639755580)

## WAVのFIR処理でPCM24のインパルス応答を保持する

developの `78ca77ff` に対するWindows・macOS・UbuntuのCIで、前回追加したPCM24固定ディレイの試験が通過した。WAV用FIRのCLIとMCPにも、パック形式のPCM24と、Python 3.12以降で利用できる32ビットコンテナ内の24有効ビットを追加した。WindowsではFIRの7件とディレイの6件、現行・旧CライブラリのMCP試験が通過した。FIRの最終タップまでを含め、ブロック幅が異なるCLIとMCPのPCMとWAVが一致した。モノラルではPCM16の量子化幅より小さいサンプル、丸め、奇数バイトのパディングを確認した。4言語ガイドを更新し、履歴017は記録1647までの188見出し、188件の言語別リンク、152件の外部リンクを照合した。次は3 OSのFIR試験と記録1648を確認する。正式リリースは保留。 [FIRの利用ガイド](read/ja/sdk/portable-dsp/README.md#apply-a-fixed-impulse-response-to-a-pcm16-wav) · [固定ディレイのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47639383958)

## WAVの固定ディレイでPCM24とテールを保持する

developの `9670dcaa` に対するWindows・macOS・UbuntuのCIで、インストール済みCヘッダーにある公開関数48件をすべて取得できた。固定ディレイのCLIとMCPは、パック形式のPCM24と、Python 3.12以降では32ビットコンテナに入った24有効ビットの入力を扱えるようになった。24ビット入力は指定したテールを含めてパック形式のPCM24で出力する。WindowsではディレイWAV6件と共通のWAV処理28件が通過し、現行版と旧版のMCPで、ブロック幅を変えてもPCMが一致することを確認した。4言語の利用ガイドを更新し、履歴017は記録1645までの180見出し、180件の言語別リンク、144件の外部リンクを確認した。次は3 OSのCIと記録1646を確認する。正式リリースは保留。 [固定ディレイの利用方法](read/ja/sdk/portable-dsp/README.md#delay-a-pcm16-wav-from-python) · [3 OSの公開関数検査](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47638849797)

## インストール済みのCヘッダーと共有ライブラリを照合する

developの `4783e94a` に対するWindowsとmacOSのCIで、移設後のC試験1件、WAV回帰試験を含むC++試験15件、外部Python、現行版と旧版のMCP試験が通過した。Ubuntuの単体配布試験も通過した。インストール済みのCヘッダーにある関数をすべて共有ライブラリから取得できるかを、3 OSのCIで確認するようにした。Windowsの移設済みMSVC版・Clang版では公開48件をすべて読み込めた。現行ヘッダーと旧DLLを組み合わせた確認では、取得できない8件を報告して停止した。履歴017は記録1643まで4言語で確認し、172見出し、172件の言語別リンク、136件の外部リンクを照合した。次は3 OSの公開シンボル検査と記録1644を確認する。正式リリースは保留。 [Windowsの移設試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47638515452/job/146047235660) · [macOSの移設試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47638515452/job/146047235795)

## MSVCでWAVサンプルを修正し、Portable DSPのインストール先を移す

developの `7fd1e946` に対するWindows CIで、WAVサンプル内のラムダから参照する定数をMSVCが受理しなかった。バッファー幅を使用箇所の中で定義し、RMSの基準値には関数テンプレート内の静的な定数を使うよう修正した。macOSのCIはCの1件とC++の14件が通過し、WAV回帰試験は登録されていなかったため、CIで使用中のPythonを指定して登録を確認するようにした。WindowsではMSVC 19.44.35230.0でビルドし、空白を含むパスへインストール先を移してから、Cの1件とWAVを含むC++の15件、Pythonのディレイ5件、CLIとMCPの音声処理が通過した。履歴017は記録1639まで4言語で確認し、156見出し、156件の言語別リンク、120件の外部リンクを照合した。次はWindows・macOSの移設後のCIと記録1640を確認する。正式リリースは保留。 [修正前のWindows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637921032/job/146045307058) · [macOSのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637921032/job/146045307202)

## インストール済みのPortable DSPを独立したCとC++から使う

developの `5209ccd3` に対するCIで、WindowsとmacOSともに外部Pythonの現行ライブラリ試験37件が通過し、追加の旧版を指定する9件はスキップだった。Windowsでは配布用ソースZIPのCとC++の利用例を別ディレクトリにコピーし、インストール済みCMakeパッケージを参照してClang 23.1.6でビルドした。Cは1件、C++はWAV回帰試験を含む15件が通過した。同じ接続をWindows・macOSのCIに追加した。公開APIと利用手順は既存のものを使う。次は両OSでCとC++の接続を照合し、履歴017は記録1637から再開する。正式リリースは保留。 [独立ビルドとインストールの手順](read/ja/sdk/portable-dsp/README.md) · [WindowsとmacOSのPython試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637637561)

## 別ディレクトリのPythonからインストール済みのDSPを検証する

developの `f040ad70` に対するCIで、WindowsとmacOSの配布用ソースZIPから現行版を構築し、旧3版とともにMCP試験が通過した。両OSのCIに、別ディレクトリからインストール済みC ABIを読み込むPython試験を追加した。対象はディレイ、バイクアッド、FIR、コンプレッサー、ピークリミッター、単音と複数音の正弦波です。Windowsでは現行版の37件が通過し、旧ライブラリを別途指定する9件はスキップだった。履歴017は記録1635〜1636を4言語で確認し、確認済み36件の144見出し、144件の言語別リンク、108件の外部リンクを照合した。次はインストール済みライブラリのCIと記録1637を確認する。正式リリースは保留。 [Windowsの配布用ZIPのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637369554/job/146043557351) · [macOSの配布用ZIPのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47637369554/job/146043557373)

## Portable DSPの配布用ZIPから現行C ABIのMCP試験を実行する

developの `49b0812e` に対するCIで、Windows・macOSともに旧ライブラリ3版のMCP試験とWAV・ゲインの互換性試験19件が通過した。WindowsではPortable DSPの配布用ソースZIPを展開し、Clang 23.1.6で現行ライブラリをビルド・インストールした。ZIP内の試験コードを使い、対応するノート操作、CLIとMCPのPCM、フィルターの周波数特性、不正なWAVの拒否を確認した。Windows・macOSのCIもZIP内の試験コードと依存一覧を使い、現行版と旧3版を同じ手順で試すようにした。履歴017の記録1629〜1634を4言語で確認し、確認済み34件の136見出し、136件の言語別リンク、100件の外部リンクを照合した。次は配布用ZIPを使うCIの結果と記録1635を確認する。正式リリースは保留。 [Windowsの互換性CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636862567/job/146041963822) · [macOSの互換性CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636862567/job/146041963782)

## 旧C ABIのノート操作をMCPの機能一覧から照合する

developの `302560c3` に対するWindows・macOSのCIで、ノートゲインと周波数変更の追加前のライブラリがインストールされ、正弦波WAV14件とゲイン変化5件が通過した。Windowsではnote-choke、ノートゲイン、周波数変更の各追加前のDLLに対し、MCP経由の音声処理も照合した。単音、ディレイ付き、複数音の各機能一覧が読み込んだDLLに対応し、未対応イベントの要求をWAVを作らずに拒否した。3版を使うMCP試験をWindows・macOSのCIにも追加し、実行手順の構文を検証した。履歴017の記録1621〜1628を4言語で確認し、確認済み28件の112見出し、112件の言語別リンク、76件の外部リンクを照合した。次は新しいMCPジョブの結果と記録1629を確認する。正式リリースは保留。 [Windowsの互換性CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636070539/job/146039442137) · [macOSの互換性CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47636070539/job/146039442192)

## ノート操作を追加する前のC ABIを互換性試験に加える

developの `f64e63bd` に対するWindowsとmacOSのCIで、旧版を使うゲイン変化5件と正弦波WAV14件がスキップなしで通過した。Windowsではノートゲインと周波数変更の追加前の2版も構築した。対応しない命令は定義に現れず、WAVを作らず拒否することを含め、正弦波WAVの14件が通過した。この2版をWindowsとmacOSのCIにも加え、4つのコミットの浅い取得とジョブ構文を確認した。履歴017は記録1613〜1620を4言語で確認し、確認済み20件の80見出し、80件の言語別リンク、44件の外部リンクを照合した。次は拡張した互換性ジョブと記録1621を確認する。正式リリースは保留。 [Windowsの互換性CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47635664073/job/146038110161) · [macOSの互換性CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47635664073/job/146038110136)

## 旧C ABIとの互換性試験をCIに組み込み、履歴017を開始する

developの `36d14c93` から、WindowsとmacOSのPortable DSP WAVジョブで、ゲイン状態APIとnote-chokeの追加前の2版を構築して互換性試験に渡すようにした。公開リポジトリから固定コミットを取得できることとジョブの構文を確認した。Windowsでは前回の旧版との19テストに加え、今回も独立WAV MCP試験が通過した。履歴017の記録1601〜1612を4言語で確認し、48見出し、48件の言語別リンクと28件の外部リンクを照合した。掲載後のUbuntu CIでは016の欠落報告がなくなり、017〜019と022が残っている。次は新しい互換性ジョブのWindows・macOS結果と記録1613を確認する。正式リリースは保留。 [WAVステレオ解析の手順](read/ja/sdk/portable-dsp/README.md#compare-the-left-and-right-channels-of-a-wav) · [Ubuntu配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47635148151/job/146036455417)

## 開発履歴016を4言語で掲載し旧C ABIの互換性を再検証する

developの `b5f6bc19` から、記録1587〜1600のステレオ再結合、連結、逆再生、無音追加、極性反転、端点検査を4言語で確認し、履歴016の100件を全言語の索引に掲載した。翻訳の未登録は0件で、400見出し、388件の言語別リンクと236件の外部リンクを照合した。全体の資料検査から016の欠落は解消し、017〜019と022が残った。Windowsでは `10d798f4` と `c5acbae0` の旧C ABI 1ライブラリを別々に構築し、ゲイン変化と正弦波WAVの19テストを通過した。前回未実施の2件は、旧版で固定ゲインが使えることと、未対応のnote-chokeが案内・実行されないことを確認した。次はUbuntu CIの出力を照合し、記録1601から履歴017を進める。正式リリースは保留。 [履歴1501〜1600](read/ja/docs/PROGRESS-016.md)

## 開発履歴016のチャンネル処理を4言語で照合する

developの `198a2b8a` から、記録1573〜1586の切り出しとフェード、モノラル化、DCオフセット、トリム、片側出力とステレオ結合を4言語で確認した。確認済み86件の344見出し、332件の言語別リンクと188件の外部リンク、PCM識別子を照合した。未登録翻訳は507件から261件に減った。WindowsではMinGWの実行時ライブラリを静的リンクしたPortable DSP C ABIをインストールし、ゲイン変化、正弦波WAV、コンプレッサーの22テストが通過した。旧ライブラリを使う互換性試験2件は未実施。WindowsとmacOSのC ABI WAV CIも通過した。次は記録1587〜1600を確認して履歴016を4言語で掲載する。正式リリースは保留。 [Portable DSPの利用ガイド](read/ja/sdk/portable-dsp/README.md) · [Windows C ABI CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47634097436/job/146033080768)

## 開発履歴016のWAV解析・加工を4言語で確認する

developの `2506ffeb` から、記録1557〜1572のピークとRMS、波形表示、区間抽出、正規化、フェードを4言語で確認した。確認済み72件を表示し、288見出し、276件の言語別リンク、132件の外部リンクと記録中のSHA-256を照合した。未登録翻訳は759件から507件に減った。Windowsではインストール済みPortable DSPで構築したWAV CLIと独立MCPクライアントの試験が通過した。Windows・macOSのSDK配布とC ABI経由のWAV処理もCIで通過した。UbuntuのSDK配布は読者向け資料の検査で停止している。次は記録1573から続ける。正式リリースは保留。 [Portable DSPの利用ガイド](read/ja/sdk/portable-dsp/README.md) · [配布とWAV処理のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47633206710)

## 開発履歴016のCLAP接続とWAV処理を4言語で確認する

developの `aac98091` から、記録1545〜1556のシーク、バッファー、CLAP状態の保存、WAV CLIとMCPの接続を4言語で確認した。確認済み56件の224見出し、216件の言語別リンク、68件の外部リンクを照合した。未登録翻訳は960件から759件に減った。Windowsではインストール済みPortable DSPを使うWAV CLIをMCPの独立クライアントで再検証した。Ubuntuの単体・CLAP、Windowsの独立CLAP検証、macOSのSDK配布が通過した。Ubuntu配布は未掲載の履歴で停止した。DAWの既存試験ログでは起動時のVST走査後に保存・出音の結果が得られていない。次は記録1557のピーク・RMS解析から続ける。正式リリースは保留。 [Portable DSPの利用ガイド](read/ja/sdk/portable-dsp/README.md) · [Windows CLAP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47632774080/job/146028885062)

## 開発履歴016のDAW診断とPortable DSP単体試験を照合する

developの `3f659e5e` から、記録1529〜1544の証跡エラー、拡張WAVの条件、Portable DSPの単体C++試験を4言語で確認した。確認済み44件の176見出しと、168件の言語別リンク、20件の外部リンクを照合した。未登録翻訳は1152件から960件に減った。DAW診断の12 kHz・48 kHzの計12例が通過した。WindowsではPortable DSPだけをコピーして構築し、単体13テストとインストール済みライブラリを使う独立アプリの14テストが通過した。macOSのSDK配布とUbuntuのPortable DSP単体CIも通過し、UbuntuのSDK配布は未掲載の履歴ページで停止した。次は記録1545から続ける。正式リリースは保留。 [Portable DSPの単体利用](read/ja/sdk/portable-dsp/README.md) · [Ubuntuの単体CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47632179303/job/146027007903)

## 開発履歴016のDAW出力検証と診断を4言語で確認する

developの `9c6437bf` から、記録1513〜1528のフレーム照合、48 kHz出力、保存履歴、外部アダプター、JSON診断を4言語で確認した。確認済み28件を表示し、112リンクと原文見出し・コミット識別子を照合した。未登録翻訳は1281件から1152件に減った。12 kHzと48 kHzの合成キャプチャーで、両SDKによるネイティブ再生位置と参照ホストの保存履歴の自己検証が通過した。実DAWの採取は未実施。次は記録1529から、証跡JSONの構文エラーと内容エラーを区別する検証を続ける。正式リリースは保留。 [DAW出力の検証手順](read/ja/examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

## 開発履歴016の録音テンポ検証12件を4言語で確認する

developの `3e81d222` から、記録1501〜1512の候補生成、条件付き保存、Undo・Redo、複数録音とDAW向け出力検証を4言語で確認した。対象12件で原文見出しと48リンクの参照先を照合し、アーカイブ016の未登録翻訳は1401件から1281件に減った。MusicXML再生例の84テストが通過した。WindowsとmacOSの実プラグイン試験も通過した。Ubuntuの配布CIは読者向け資料の検証まで進み、未掲載の履歴ページで停止した。次は記録1513のフレーム位置照合から続ける。アーカイブ全体の掲載と正式リリースは保留。 [MusicXML再生の検証手順](read/ja/examples/sdk/musicxml-playback/README.md) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631412149/job/146024577785)

## 永続化したUndo準備と権限取り消しをWindows CIで照合する

developの `d1151142` に対するWindows CIで、SQLiteにUndoの準備記録を作った後の権限取り消しをロールバックジャーナルとWALの両方で確認した。その時点の準備記録はUndoできず、権限を戻した後は同じリクエストを確定できた。同じ実行のmacOSでは実AUv3の保存MCP試験が通過した。開発履歴016の記録1501〜1600を再開対象として確認した。独立DAW、AAX、正式リリースは保留。 [Windows MCPのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631180097/job/146023848553) · [macOS AUv3のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47631180097/job/146023848539)

## SQLiteがUndoを準備した直後の権限取り消しを検証する

developの `98cc7df1` に対するWindows CIで保存直前の取り消しが通過し、macOSの実AUv3でも保存とUndoの回帰試験が通過した。WindowsのMCP試験を拡張し、SQLiteがUndoの準備記録を書いた直後に書き込み権限を取り消した。ロールバックジャーナルとWALの両方で、保存の応答記録がない準備記録は実行できず、OSTFPと改訂は変わらなかった。権限を戻して同じリクエストを送ると、準備記録に対応する同じ操作IDで保存できた。4言語のガイドを更新した。次は追加ケースをWindows CIで照合する。正式リリースは保留。 [前回のWindows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630886835/job/146022910144) · [前回のmacOS CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630886835/job/146022910176)

## OSTFP保存の直前にも書き込み権限を確認する

developの `4693a7ac` に対するWindows CIで承認中の権限取り消しを確認した。参照ホストは保存候補の作成後にも権限を再確認するようにした。Windowsの実VST3・CLAPを使ったMCPで、SQLiteのロールバックジャーナルとWALの両方を検証した。候補作成中に権限を取り消すとApplyもUndoも拒否され、プラグインを直前の状態に戻し、保存済みOSTFPと改訂を保持した。拒否した操作の応答記録は作られず、権限を戻した後のUndoは成功した。4言語のガイドを更新した。次は追加したWindows CIと共通ホストを使うmacOS CIを確認する。正式リリースは保留。 [承認中の取り消しを確認したCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630549547/job/146021866540)

## MCPの承認中に書き込み権限を取り消す

developの `0b654cfa` から、承認中の権限変更を実VST3・CLAPのMCP試験に加えた。Windowsで5モードが通過した。VST3のApply承認中に読み取り専用へ切り替えると、書き込み、応答記録、Undo、改訂変更は発生しなかった。CLAPのUndo承認中に切り替えると、確定済みのゲインと内部状態のバイト列を保持した。どちらの機器も引き続き読み取れ、再送で再承認は発生しなかった。4言語のガイドを照合した。次はWindows CIで同じ試験を確認する。独立DAW、AAX、正式リリースは保留。 [MCPの検証ガイド](read/ja/examples/sdk/tools-editing/README.md)

## 実AUv3のMCP保存と読み取り専用権限をCIで照合する

developの `c0251b7a` に対するmacOS CIで、読み取り専用copyは表示されたまま編集を拒否し、追加の承認や応答記録が作られないことを確認した。書き込み可能なmixはApplyとUndoの応答を取り消してから、同じ接続で確定済みの応答を復旧できた。Undo後のOSTFPの完全一致、両機器のPCM、再読込後の権限境界も通過した。次はMCPで、編集中に書き込み権限が取り消された場合を既存の実機試験と照合する。独立DAW、AAX、正式リリースは保留。 [macOS AUv3 MCPのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47630174612/job/146020665501)

## AUv3のMCP保存試験に読み取り専用インスタンスを追加する

developの `7d132d42` に対するWindows CIで、実VST3の編集・Undoと、同じMCP接続にある読み取り専用の実CLAPの維持を確認した。AUv3のSQLite保存試験にも同じ混合権限を加えた。読み取り専用copyへの編集拒否、mixの保存とUndoの応答復旧、copyのカタログと状態、両機器のPCMを検証する。ローカルでは模擬ゲインを使う2プロセス試験が通過し、4言語のガイドを照合した。次は実AUv3を使うmacOS CIで照合する。独立DAW、AAX、正式リリースは保留。 [Windows MCPのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629873400/job/146019710116)

## 同じMCP接続で読み取り専用と編集可能な機器を扱う

developの `ec05dd65` から、独立したMCPクライアントの参照試験に実VST3と実CLAPの混合権限を追加した。Windowsで4モードが通過した。読み取り専用CLAPは表示・取得でき、PreviewとApplyは拒否された。拒否時に応答記録や改訂変更はなく、VST3の編集とUndoの後もCLAPの値と内部状態のバイト列は一致した。前回のパイプ検証更新に対するmacOS AUv3とWindows VST3同期のCIは通過した。次は今回のWindows MCPのCIを確認する。独立DAW、AAX、正式リリースは保留。 [MCP参照試験](read/ja/examples/sdk/tools-editing/README.md) · [前回のmacOS AUv3](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629480251/job/146018458773)

## 外部ホストの機能宣言と応答を検証する

developの `ef7d7bff` に対するmacOS CIでは、実AUv3の読み取り専用copyへのPreviewとApplyが拒否され、mixの編集とUndoおよび両方のPCM照合が通過した。同じCIのWindows実CLAPでも読み取り専用bassの試験が通過した。外部チェッカーはSDKの宣言パーサーで対応操作の構造を検証してから交渉するようにした。ローカル試験では文字列の `requiredHostFeatures`、入れ子の重複キー、`NaN`、終端欠落、上限超過、オブジェクト以外の応答を拒否した。JavaScript参照ホストは書き込み権限を変えた両ケースを通過し、Windowsの実VST3と読み取り専用CLAPの再試験も通過した。4言語の手順とAPI索引を照合した。次は変更後のネイティブCIを照合する。独立DAW、AAX、正式リリースは保留。 [macOS AUv3のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629092352/job/146017228033) · [Windows CLAPのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47629092352/job/146017228205)

## AUv3参照試験に読み取り専用ピアを追加する

developの `c0e8c7c5` に対するGitHub Actionsで、JavaScriptの読み取り専用ピアと、Windowsの実CLAPの読み取り専用ピアが通過した。AUv3のパラメーターツリー参照試験にも同じ外部チェッカーを接続し、読み取り専用のcopyを保持したままmixを編集・Undoするケースを追加した。ホスト確認はmixの2回だけで、両機器のPCMとカタログがUndo後に復元されることを検査する。Windowsの模擬機器とAU向けOSTFP試験は通過した。実AUv3での試験は次のmacOS CIで確認する。4言語の手順を照合した。独立DAWと正式リリースは保留。 [実CLAPのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47628730660/job/146016072226)

## 同じ接続の書き込み可能な機器と読み取り専用機器を照合する

developの `d919c42d` から、外部ホスト用チェッカーで、同じ接続に読み取り専用の機器を1つ指定できるようにした。Windowsの実VST3とCLAPでは両方のゲインを読み取れたが、読み取り専用のCLAPへのPreviewとApplyは拒否され、ホスト確認、書き込み、応答記録、改訂変更は発生しなかった。VST3の編集とUndoは各1回で、CLAPの状態バイト列は維持された。JavaScript参照ホストと従来の両方を書き込めるケースも通過した。CIの試験と4言語の手順を追加した。独立DAW、AAX、正式リリースは保留。次はGitHub Actionsで同じ試験を照合する。 [外部ホストの権限を調べる手順](read/ja/examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## 開発履歴015を4言語の索引から読めるようにする

developの `820a9d2a` から、VST3の再接続、購読切り替え、保存競合、Undo／Redoの残り23件を翻訳し、履歴1401〜1500の4言語ページと各索引の行を生成した。100件の見出しと本文のリンク400箇所を照合し、履歴015の未登録翻訳は0件になった。直近のWindows配布とVST3同期のCIは通過した。Ubuntuは分離インストールとスキーマ検証に通り、未生成の履歴を含む文書検査で停止した。次は履歴016の、和声取得元が遅れた場合のVST3再生記録から続ける。正式リリースは保留。 [開発履歴1401〜1500](read/ja/docs/PROGRESS-015.md)

## CIの試聴とVST3同期の保存証跡を照合する

developの `75c21483` で、LinuxのPortable DSPジョブが試聴試験13件と独自IDでのCLI・MCP間のWAV比較を通過した。前回のWindows CIからVST3同期の証跡を取得し、9段階の記録と保存・再読込した2つのOSTFPを別実行で照合した。両ZIPは完全に一致し、ソースコミットを変えた場合と再読込ZIPの1バイトを変えた場合は拒否された。前回のWindows・macOS配布は通過し、UbuntuはSDKとスキーマの検証後に文書検査で停止した。開発履歴015の7件を追加し、先頭77件の見出しとリンク308箇所を4言語で確認した。未登録翻訳は141件。次はWindows VST3で保存競合と復旧を再現した9段階の記録から続ける。独立DAWと正式リリースは保留。 [Linux試聴試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47627404987/job/146011891992) · [VST3同期の証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47627017220/artifacts/15978450141)

## 独自のトラックとドラムスロットをCLIとMCPで試聴する

developの `58885a18` から、試聴CLIとローカルMCPのホスト例に作曲例と共通のID指定を追加した。Windowsで、独自IDを指定してもノートプログラムのバイト列は既定IDの結果と一致し、結果報告には実際のトラックIDが入った。未割り当てスロットと重複トラックは出力を作らず拒否した。Portable DSPの直接レンダーとMCP経由で、元の試聴と同じ90,000フレームのステレオWAVになった。4言語の手順とAPI索引を照合した。次はGitHub Actionsの試聴試験と開発履歴015の残りを確認する。正式リリースは保留。 [独自IDでの生成と試聴](MUSIC_GENERATION_ENGINE.ja.md#compose-after-an-intro)

## 作曲先のトラックとドラムスロットを選ぶ

developの `9bfbad0e` から、オフライン作曲例でリード・ベース・ドラムのトラックIDと3種類のドラムスロットIDを指定できるようにした。キットのIDはドラムトラックの `drumKitId` を使う。Windowsの配布SDK試験10件が通過し、独自IDのトラック、キット、スロットでJavaScriptとPythonの出力が一致した。イントロとキットの定義を保持し、未登録のスロットや重複トラック指定ではスコアを出力しなかった。4言語の手順とAPIの実例リンクを更新した。次は配布試験を確認する。試聴例のトラック・スロット指定と正式リリースは保留。 [トラックとスロットの指定](MUSIC_GENERATION_ENGINE.ja.md#compose-after-an-intro)

## プロジェクトのクリップIDを使って4小節を生成する

developの `8714ded1` から、作曲例でテンプレートと異なるクリップIDを使えるようにした。既定IDのクリップが指定小節を覆う場合はその経路を保ち、それ以外は小節全体を覆う有効で空のクリップが1つのときに選ぶ。Windowsの配布SDK試験で、イントロに既定IDがあっても次の小節には別のクリップを選び、120 tick先行するクリップの最初の音をクリップ内Tick 120に保存した。4小節目に候補が2つある場合は出力せず、入力ファイルを保持した。JavaScriptとPythonの生成結果は完全に一致した。4言語の手順とAPIの実例リンクを更新した。正式リリースは保留。 [クリップと生成範囲](MUSIC_GENERATION_ENGINE.ja.md#compose-after-an-intro)

## イントロを残して2小節目から4小節を生成する

developの `900e0e10` から、JavaScriptとPythonの作曲例に `--start-tick` を追加した。3/4・480 PPQのイントロ付きCoreでは、Source Tick 1440からC–F–G–Cを生成し、イントロのGとリードノートを保持した。WindowsにインストールしたmacOS配布の両SDKで生成結果が完全に一致し、既存コードに重なる範囲と小節途中の指定を拒否した。入力と出力は両Validatorで診断0件。選んだ4小節をPortable DSPで独立に試聴し、257・4096フレームの処理単位でステレオ308,571フレームのWAVが一致した。サンプル、4言語の手順、配布SDKでの試験を更新した。次はGitHub Actionsで配布試験を確認する。正式リリースは保留。 [イントロ後の生成と試聴](MUSIC_GENERATION_ENGINE.ja.md#compose-after-an-intro)

## Portable DSPのソースZIPからWAV検証を再現する

developの `4b6a0cd1` で、Portable DSPのソースZIPと収録135件のハッシュを照合した。展開したソースからWindowsでC ABI付きのビルドを作り、14件のネイティブ試験とインストール後のWAVローパス試験8件が通過した。GitHub ActionsではPortable DSP単体、Windows・macOSのWAV、LinuxのCLAPとバリデーター、Windows・macOSのSDK配布が通過した。Ubuntuの配布は文書検査で停止した。開発履歴015はWALの保存・失敗時の再試行・Undo／Redoの記録5件を翻訳し、先頭70件のリンクと見出し280箇所を4言語で照合した。履歴015の未登録は255件から204件。次は同じ未使用操作IDに異なるOSTFPを送った競合試験の記録から続ける。正式リリースは保留。 [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47625316294)

## Portable DSPのWAV処理でフォーマットの矛盾を拒否する

developの `42cddc8f` のGitHub Actionsで、Portable DSP単体、Windows・macOSのWAV、LinuxのCLAPとバリデーターが通過した。今回はPythonのC ABI使用例で、WAVヘッダーの格納幅・有効ビット数・フレーム幅・毎秒バイト数の矛盾を処理前に拒否するようにした。正常な拡張PCM16は処理し、従来対応していた24-in-32では、3バイト格納PCM24と同じ出力をCLIとMCPで再確認した。WindowsのWAV試験8本で38件が通過し、4言語のマニュアルは既存のコード例321件とアンカー231件を照合した。次は今回のCIを確認し、履歴015のWAL Redo保存4件の記録から続ける。正式リリースは保留。 [WAV処理の手順](read/ja/sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

## Portable DSPのWAV処理で不完全なフレームを拒否する

developの `693fc5f6` から、PythonのC ABI使用例で、WAVの音声データ長が処理前にフレーム境界と一致するかを検査するようにした。ステレオPCM16で末尾の一部を切り捨てて出力していた挙動を再現したうえで、余分な1バイト、片チャンネル分の余分なサンプル、宣言した端数のバイトが欠けた入力を、いずれも出力せずに拒否することを確認した。WindowsのWAV試験8本で36件が通過し、正常なPCM24と24-in-32、奇数長のRIFFパディングでもCLIとMCPの結果が一致した。図の入力と出力は従来どおりのため、説明を4言語のマニュアルに追加した。次はGitHub Actionsで今回のWAV試験を確認する。正式リリースは保留。 [WAV処理の手順](read/ja/sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

## macOSで作成したSDK配布物をWindowsで再検証する

developの `36060edf` で、API索引修正後のWindows・macOS配布ジョブの成功を確認した。Ubuntuは分離インストールとスキーマの検証に通り、成果物を保存した後、翻訳と履歴ページの検査で止まった。macOSのnpmとwheelをダウンロードし、対象コミットとハッシュを照合してWindowsへオフラインでインストールした。SQLiteの完全再送、言語間の引き継ぎ、保存競合、応答途絶からの復旧、状態イベントの順序違いが通過し、2つのチェックポイントのハッシュがmacOSの記録と一致した。Portable DSP単体・WAV・CLAPのCIも通過した。履歴015の4件を翻訳し、先頭65件のリンクと見出し260箇所を4言語で確認した。未登録は291件から255件。次はWALでのRedo保存と4件の記録の照合から続ける。正式リリースは保留。 [macOSのSDK配布物](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623951466/artifacts/15976218749)

## 配布SDKで実VST3の同期と保存復旧を再検証する

developの `77d5cf05` で、UbuntuのCI成果物 `15975421026` からインストールしたnpmとPython wheelをWindowsの隔離環境で使用した。実VST3の単体Coreと音声付きOSTFPの試験が通過し、購読の再接続、古い通知・提案の拒否、SQLite WALでの競合と応答の復旧、Undo／RedoによるZIPの完全復元、両言語の再読込での素材保持を確認した。開発履歴015は5件を4言語に追加し、先頭61件のリンクと見出し244箇所を照合した。履歴015には未登録の翻訳が291件残る。次は配布ジョブを確認し、同じノートを含む古い改訂の応答を拒否した記録から翻訳を再開する。独立DAW、AAXのホスト対応、正式リリースは保留。 [使用したCI成果物](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

## 共通操作照会のPython API実例リンクを再生成する

developの `8b7c26e4` から、Windows、macOS、Ubuntuの配布ジョブで停止したPython ToolsのAPI索引を再生成した。`negotiate_draft_tool` の実例リンクが、操作の宣言を照合する外部ホスト用チェッカーを指すようになった。生成後に `--write` なしでAPI索引を照合し、差分が実例リンク1箇所であることを確認した。次は3OSの配布ジョブを確認する。正式リリースは保留。 [Ubuntuの停止箇所](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623560697/job/145999834820)

## 形式をまたぐ即時編集プロファイルを草案化する

developの `1ccf3631` でGitHub ActionsのmacOSジョブ `145999834785` が、操作照会を加えたJavaScript参照ホスト、AUv3のネイティブ試験、MCP経由の保存試験を通過した。カタログ草案に、既存の型付き提案を使う任意プロファイルを追加した。ホストが宣言する操作、ネイティブの読み戻し、再送とUndo、対応を示すための検証条件を定義した。4言語のビューと実行手順へのリンクを検証した。次は独立DAWの2デバイス試験で、実際の読み戻しまたはPCMと別デバイスへの影響を確認する。AAXの独立ホスト対応と正式リリースは保留。 [即時編集プロファイル草案](read/ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#cross-format-immediate-edit-profile)

## 外部ホストが宣言するプラグイン編集操作を照会する

developの `d7485836` でGitHub ActionsのmacOSジョブ `145998982667` が、JavaScript参照ホスト、AUv3のネイティブ試験、MCP経由の保存試験を通過した。今回はデバイス照会の前に、ホストの宣言から改訂1の数値編集操作をSDKの共通処理で照合するようにした。未対応の改訂、操作の欠落、別の対象、利用できない機能を要求する宣言を拒否することを確認した。ローカルではJavaScript参照ホストと実VST3・CLAPの試験が通過し、4言語の手順を確認した。次はこの変更の `tools-au-reference` を確認する。独立DAWとAAXホストへの接続は未検証。正式リリースは保留。 [macOSの参照試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623283800/job/145998982667)

## プラグイン編集時に両インスタンスのカタログを照合する

developの `b5a57793` から、共通ゲイン編集の試験でカタログの構造と値の公開権限を照合し、Apply、再送、Undoの前後に両インスタンスのプロジェクト改訂と値を確認するようにした。Windowsの実VST3・CLAPとJavaScript参照ホストで通過した。JavaScriptでは値を公開しない項目を追加した状態でも通過し、その値を誤って返す応答と、もう一方に古い改訂を返す応答を拒否した。4言語の手順も確認した。GitHub ActionsでAUv3試験の前に停止したため、PythonのSDK読み込み順を修正し、`PYTHONPATH`未設定で先行試験を反復した。次はGitHub Actionsの `tools-au-reference` で同じチェックとAUv3の結果を確認する。独立DAW、AAXのホスト組み込み、正式リリースは保留。 [共通チェックの手順](read/ja/examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## 配布SDKで保存応答の途絶と異なる書き込みの競合を検証する

developの `2185ad7f` から、固定Distributed Session 0.7のSQLite保存試験を強化した。保存の応答が失われた後、別言語のSDKが開き直すと、空白だけが違うJSONは同じイベントとして応答を復旧できた。同じイベントIDでトラックの割り当てを変えた再送は拒否され、保存改訂と保存済みのバイト列が維持された。競合試験では異なる2つの有効な候補を同じ改訂に送り、確定した方のバイト列だけを確認した。WindowsにインストールしたUbuntu製npmとwheelで試験4回が通過した。実VST3・CLAPの別試験では、最初のOSTFP公開の中断後にPCMが復元され、Undoの中断後にも元のZIPと両方のPCMが復元された。4言語ガイドとSDK対応範囲を更新した。独立DAWの適合確認と正式リリースは保留。次は配布CIを確認し、履歴015の再送拒否後の編集記録から続ける。 [保存応答の復旧手順](guides/ja/sessions.md#session-save-recovery)

## 5.4互換出力でFIRの再生を比較できるサンプルを追加する

developの `aa29cb9b` から、WAVを係数に使うJavaScript・PythonのFIR例に `--candidate` を追加し、5.4原本、6.0候補、5.4互換出力の比較手順を4言語で掲載した。Ubuntuで生成したnpmとwheelをWindowsにインストールし、2種類のグラフでテールを含む各4個のFloat64サンプルが3形式すべてで一致することを確認した。従来のPCM24例と、候補入力の指定がない場合の拒否も確認した。別のパラメーター付きフィードバックグラフは、両SDKで同じ `SDK.UNSUPPORTED_FORMAT` 診断を返した。次は履歴015の再送拒否後の曲名編集の記録から続ける。独立DAWでの再生と正式リリースは保留。 [FIRと5.4互換出力の検証手順](guides/ja/audio.md#wav-fir-projection)

## 配布SDKで5.4互換OSTFPの素材と再生結果を照合する

developの `8bbbc85c` で、Ubuntu製のnpmとPython wheelをWindowsにインストールした環境から、編集済み候補OSTFPを5.4互換のManifest 1.4.0・Core 5.4.0へ出力した。両ConverterのZIPはバイト単位で一致し、相手側のValidatorで診断0件。曲名・副題・WAV・係数ファイルを保持し、出力から省略した変換元履歴を両方が報告した。履歴は候補原本に残る。別の `serial-wav-fir.ostfp` を5.4から候補へ移行して書き戻し、2種類の直列FIRグラフを両SDKで再生した結果、3形式でテールを含むFloat64 PCMが完全に一致した。履歴015の3件を4言語へ追加し、先頭56件のリンク先と見出し224件を照合した。未登録翻訳は360件から339件。次は再送拒否後に新しく編集を保存する記録から続ける。独立DAWと正式リリースは保留。 [5.4への互換出力](../sdk/README.md#ostfp保持原本の出力)

## 配布SDK間で音声付きOSTFPの編集と原本復元を照合する

developの `fb77435d` で、Ubuntuで作成したnpmとPython wheelをWindowsに独立インストールした環境から、音声付きOSTFPの日本語曲名・副題を両SDKで順序を入れ替えて保存した。最終ZIPはバイト単位で一致し、両Validatorで再読込した診断は0件。WAVとFIR係数のハッシュも維持された。両Converterで履歴から元の5.4 OSTFPをバイト単位で復元し、既存出力への上書きを拒否して保存済みZIPを保持することを確認した。履歴015には保存競合と再試行の4件を4言語で追加し、先頭53件のリンク先と見出し212件を照合した。未登録翻訳は384件から360件。次は明示的な破棄と再読込による競合復旧の記録から続ける。独立DAWと正式リリースは保留。 [使用した配布物と試験プロジェクト](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

## UbuntuのSDK配布物をWindowsで再検証する

developの `ef884950` で、UbuntuのCI成果物を取得し、展開した155項目からnpmパッケージ、Python wheel、実装プロファイル、実行記録、候補スキーマと例を、対象コミット `15572d8b` の検証報告に照合した。別のコミットを指定した場合と、試験用の複製でwheelを1バイト変えた場合は拒否された。元の配布物をWindows上の独立した環境にオフラインでインストールし、両SDKが公開CoreとCIの候補OSTFPを診断0件で検証できた。履歴015の同期記録4件を翻訳し、先頭49件のリンク先と見出し196件を4言語で確認した。未登録翻訳は414件から384件。次は競合後に新しい保存改訂で編集を再開する記録を扱う。独立DAWの動作確認と正式リリースは保留。 [UbuntuのSDK配布物と証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

## UbuntuのSDK証跡保存とVST3再接続後の操作を確認する

developの `15572d8b` で、GitHub ActionsのUbuntuジョブが隔離インストール・候補スキーマ検証、SDK証跡照合、成果物保存を順に通過した。翻訳検査は不足を検出し、完全版ソースの作成は予定どおり停止した。WindowsのローカルVST3試験では、単体Coreと音声付きOSTFPの再接続、閲覧権限ごとの読み取り、条件付き保存、バイト単位のUndo・Redo、古い保存改訂の拒否を照合した。履歴015の7件の翻訳を追加し、先頭45件のリンクと見出し180箇所を4言語で確認した。未登録翻訳は483件から414件。次は音程のみの権限からベロシティ編集を拒否した記録を翻訳する。独立DAWは未検証で、正式リリースは保留。 [UbuntuのSDK証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026) · [VST3同期仕様](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## SDKの配布証跡を文書検査より先に保存する

developの `554ba75e` から配布CIの順序を変更した。前回はWindowsとmacOSの配布チェックが通過し、Ubuntuも隔離インストールと候補スキーマ検証を通過したが、未登録翻訳9,478件で停止し、SDKの検証証跡を保存できなかった。今回は証跡の照合と保存を先に実行する。2種の文書検査は両方実行し、片方でも失敗すれば完全版ソースの作成に進まない。シェルで4通りの検査結果を確認した。ローカルでは同一コミットから作った完全版ソースZIP 2本のSHA-256が一致し、展開後に収録2,578件のハッシュ、文書995件のリンク先2,675件、継承サンプル13件と6.0の曲ファイル2種を検証した。履歴015の翻訳を3件追加し、先頭38件のリンク先152件を4言語で照合した。次はUbuntuの証跡保存を確認し、Redo後の実VST3提案の記録から履歴を続ける。正式リリースは保留。 [前回のUbuntu配布チェック](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619075656/job/145985810416)

## 静的リンクしたCLAPとVST3の保存・再起動・Undoを照合する

developの `66f7544d` で、MinGWのCLAPゲインと実VST3の参照例を同じWindowsホストで操作した。SQLiteに保存する場合と、OSTFPを直接保存してSQLiteに操作記録を残す場合の両方で、再起動後の両PCM、旧提案の拒否、Undoによる復元を照合した。2種類の証跡は、別実行で入力バイナリー4点のハッシュとともに再検証できた。GitHub ActionsではLinuxのCLAP試験、WindowsのCLAP検査と保存証跡、Portable DSP単体、VST3 Project Sync、AU参照例、証跡の横断照合が通過した。履歴015はTrack Freezeの5件を4言語へ追加し、先頭35件のリンク140本を確認した。未登録翻訳は573件から519件。独立DAWと正式リリースは保留。次は配布ジョブの結果を確認し、フリーズ宣言の検査記録から履歴を続ける。 [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619075656) · [保存と再検証の手順](read/ja/examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## WindowsのCLAPサンプルをコンパイラーのDLLなしで読み込む

developの `cd2e24c1` から、MinGWでビルドするCLAPモジュールへコンパイラーのランタイムを静的リンクした。変更前の8音サイン波音源は、コンパイラーのDLLを検索できない環境でWindowsエラー126になった。インストール済みの独立Portable DSPとCLAP 1.2.7ヘッダーを使った修正後のビルドでは、参照ホスト4件とclap-validator 0.4.1の7件が通過。Windowsのシステムディレクトリーだけを `PATH` に設定しても7件が通り、全モジュールでコンパイラーDLLへの参照が消え、公開シンボルが `clap_entry` のみであることを確認した。利用手順と対応範囲を4言語で更新した。実DAWでの動作は未確認で、正式リリースは保留。次は履歴015のMIDIフリーズと2種類のセンドの検証記録を整え、新しいCI結果を確認する。 [CLAPのビルドと配布](read/ja/sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

## Portable DSPの独立ソース配布を検証しフリーズ履歴を整える

developの `c6a6d4c9` からPortable DSPの単体ソースZIPを作成し、ZIPと一覧にある135ファイルのSHA-256を検証した。展開したソースからWindowsでライブラリをビルドし、ライブラリ14件、インストール先を使う独立C++プログラム14件、Cプログラム1件が通過した。MCP 1.30.0ではOSTF SDKを検索パスに入れずに、WAVの単体処理、C ABIで処理したWAVの検査、CLIとのWAV照合を確認した。Track Freezeの候補作成64件が両SDKで通過した。関連する履歴015の11件を翻訳し、先頭30件とリンク120本を4言語で照合した。未登録翻訳は684件から573件になった。次はMIDIフリーズと2種類のセンドの検証記録から続ける。独立DAWでの採取は未確認で、正式リリースは保留。 [Portable DSP単体ビルド](read/ja/sdk/portable-dsp/README.md#build-and-run)

## 履歴015の単体Coreテンポ保存とフリーズ解除を4言語で照合する

developの `6c91da64` から、単体CoreへのMusicXMLテンポ取り込み、全トラック解除と再レンダー音声の採取に関する履歴11件を追加で翻訳した。先頭19件を4言語で生成し、リンクと見出し76件を照合した。履歴015の未登録翻訳は789件から684件になった。単体Coreの保存競合・再読込・Undo・RedoとSQLite受付記録はPythonとJavaScriptで一致した。Track Freezeは保存16段階と競合3件、PCM 360,000フレームとミキサー4状態を確認し、模擬採取29件が通過した。独立DAWでの採取、履歴全ページ生成、正式リリースは保留。次は `726a4103` の再レンダーの条件付き保存とUndoから続ける。 [Track Freezeの参照手順](read/ja/examples/sdk/track-freeze/README.md)

## 履歴015のテンポ保存と録音確認を4言語で照合する

developの `c9465029` から、履歴015の先頭8件を4言語で生成し、元の改訂、報告内容、リンク先を照合した。対象箇所の代替表示はなく、履歴015の未登録翻訳は858件から789件になった。録音リージョンのレビュー13件とOSTFP候補作成7件が通過し、録音位置・素材フレームと、OSTFPの条件付き保存・Undo・Redo・SQLite受付記録がPythonとJavaScriptで一致した。履歴015の全ページ生成、独立DAWでの実測、正式リリースは保留。次は `58ecd776` の単体CoreへのMusicXMLテンポ取り込みから履歴順に続ける。 [MusicXML再生ガイド](read/ja/examples/sdk/musicxml-playback/README.md)

## 開発計画を4言語で揃えPortable DSPの単体テストを確認する

developの `cbde0258` から開発計画の未登録翻訳165件を解消し、Portable DSPの依存関係図と現行プレビューの範囲、Tools同期、AI接続、DAW拡張、Track Freeze、MusicXML、マルチプラグイン操作の記述を4言語に反映した。全体構造検査の残りは開発履歴015〜019と索引の24件。Portable DSPのC ABIを含むWindows Releaseビルドを作成し、テスト実行環境にClangのランタイムDLLの場所を追加してCTest 14件すべてが通過した。独立DAWでの実測は未確認で、正式リリースは保留。次は `tools/render_reader_editions.py collect tools/reader_catalog --history-pages 15 --pending artifacts/ostf-reader-history-015-pending.json` で得た翻訳待ち858件を履歴順に確認する。 [開発計画](read/ja/docs/DEVELOPMENT_PLAN.ja.md)

## OSTF Toolsのマルチフォーマット設計を4言語に揃える

developの `e388c426` から、外部アプリの操作、時刻指定のレンダー、Portable DSPとの接続、互換性を保つ移行手順を加え、日本語・英語・スペイン語・簡体字中国語の読者版を生成した。対象資料の未登録翻訳はゼロ。全体構造検査は568ページを対象に実行し、指摘は32件から28件になった。Portable DSPのC ABIを使うMCP 1.30.0の参照例では、固定ゲインと512フレーム単位のランプの両方で、応答キャンセル後にレンダー結果を再取得し、PCM 768,000バイトの一致を確認した。独立DAWでの適合確認とAAXの調査が残る。正式リリースは保留。次は `docs/DEVELOPMENT_PLAN.ja.md` と読者版のコードブロックを照合して `tools/check_reader_editions.py` を再実行する。 [マルチフォーマット設計](read/ja/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

## マルチフォーマット設計を翻訳し承認中に終了した接続を閉じる

developの `0b275a9b` から、OSTF Toolsの共通契約、ホストとアダプターの責務、VST3・CLAP・AU・AAXの対応範囲を4言語で揃えた。この範囲で翻訳の代替表示はなく、Mermaid図を原文どおり保持した。設計資料全体の不足は609件から366件になった。Windowsの参照パイプでは承認中に終了したクライアントへの応答でエラーになるケースを再現し、終了後は返信を閉じるよう修正した。実VST3・CLAPのPython・Node.jsクライアント、確定結果の再照会、Undo、承認中に別の編集が入った場合、独立JavaScript試験ホストが通過した。次は外部操作、時刻指定、Portable DSPの節を揃える。独立DAWとAAXの動作は未確認で、正式リリースは保留。 [マルチフォーマット設計](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

## AI接続とDAW拡張の草案で言語切り替えを揃える

developの `8e532712` から、AI接続とDAW拡張の英語・スペイン語・簡体字中国語の言語切り替えを標準のリンクに揃えた。564ページを対象にした構造検査では、この6件を解消し、残りは38件から32件になった。残る項目は開発計画のコード、開発履歴、OSTF Toolsマルチフォーマット設計の読者版。マルチフォーマット設計の未登録翻訳は609件で、次は共通構造、機能、アダプター対応表から着手する。独立DAWの実測と正式リリースは保留。 [マルチフォーマット設計](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

## 検査・変換とTrack Freezeの仕様資料を4言語に揃える

developの `db0d18b4` から、MusicXMLの冒頭テンポと再生タイミングの検査・変換、およびTrack Freeze草案の候補作成・保存・採取範囲を4言語で揃えた。2章計8ページで翻訳の未登録はゼロになり、コードブロックとローカルリンク204件を照合した。MusicXMLの条件付き保存では両SDKの操作とSQLite確定記録が一致した。Track Freezeの参照ホストでは保存16段階と競合3件が通過した。次はリポジトリ全体の読者版リンクと見出しを検査し、修正範囲を絞る。独立DAWの実測と正式リリースは保留。 [検査と変換](read/ja/spec/6.0/INSPECTION_AND_CONVERSION.md) · [Track Freeze草案](read/ja/spec/6.0/TRACK_FREEZE_DRAFT.md)

## MusicXML再生ガイドの4言語版を公開する

developの `9f025721` から、DAW採取、12 kHzと48 kHzの出力、保存履歴と承認、採取アダプター、JSON診断を翻訳した。4言語の全ページを生成し、ガイドの未登録363件を解消した。図とコマンド45ブロック、表、ローカルリンク60件を照合した。合成音声とSQLiteの保存済みOSTFPを両レートで書き出し、保存履歴・承認記録を添えた別の検証と、各レートの診断6件が通過した。次は配布CIとリポジトリ全体の翻訳集計を確認する。独立DAWでの出音は未確認で、正式リリースは保留。 [日本語のMusicXML再生ガイド](read/ja/examples/sdk/musicxml-playback/README.md)

## MusicXMLの複数録音と競合時の保存手順を4言語に揃える

developの `ef34f516` から、複数録音のタイミング比較、承認、候補の作成、条件付き保存、WAV差し替え・配置移動後のUndo・Redoまでを4言語に反映した。対象範囲では翻訳の代替表示がなく、図とコマンド36ブロックは原文と一致した。未登録箇所は462件から363件に減った。複数録音の標準例、別の編集者によるWAV差し替え、tick 720への移動の3例で、PythonとJavaScriptの保存済みOSTFPのタイミング、操作記録、SQLite確定記録が一致した。次はDAW採取と診断の節を翻訳する。4言語全ページの生成、独立DAWでの実測、正式リリースは保留。 [複数録音の取り込み手順](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

## MusicXMLのOSTFP取り込みと録音1件の確認手順を4言語に揃える

developの `4d7476cb` から、OSTFP候補の作成と条件付き保存、録音リージョンのタイミング比較、承認記録、保存後のUndo・Redoまでを4言語に反映した。対象範囲で翻訳の代替表示はなく、図とコマンド26ブロックは原文と一致した。ガイド全体の未登録箇所は645件から462件に減った。OSTFP候補、録音タイミングの確認、承認済み候補の試験27件が通過した。録音内のテンポ変更がある場合とない場合の両方で、保存記録、WAV、タイミング、Undo・RedoがPythonとJavaScriptで一致した。次は複数録音の確認と保存手順。4言語全ページの生成、独立DAWでの実測、正式リリースは保留。 [録音タイミングの確認手順](../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

## MusicXMLの記譜・再生テンポと単体Coreの保存手順を翻訳する

developの `d473f956` から、表示テンポと再生テンポの区別、初期テンポの抽出、Core内の保存先、既存スコアへの取り込み、保存競合とUndo・Redoまでを4言語で確認した。図とコマンドの10ブロックは原文と一致し、各版から対応言語のスコアガイドへリンクできる。未登録箇所は906件から645件に減った。ローカルでMusicXML例とテンポ配置を検証し、初期テンポ4件、候補計画10件、候補作成7件が通過した。単体Coreの保存競合、再読込、Undo・Redo、SQLiteの確定記録はPythonとJavaScriptで一致した。次はOSTFPへの取り込みと録音タイミングの確認を翻訳する。4言語の全ページ生成と独立DAWでの実測は未完了。正式リリースは保留。 [MusicXML再生ガイドの原文](../examples/sdk/musicxml-playback/README.md)

## SDK APIリファレンスの4言語版を再生成する

developの `ebeb3813` から、プラグイン状態の保存、型付きパラメーターの照会・提案、オートメーション点の編集などを翻訳し、未登録240件を解消した。4言語版を原文から再生成し、ローカルリンク684件と図・実行例10ブロックを照合した。TypeScriptのカタログ試験19件、Pythonのカタログ試験3件、提案検証3件が通過した。実VST3・CLAPの試験用モジュールで保存済みオートメーションの再生・シーク、点の挿入・削除、Project Sync、ZIPのUndoによる完全復元を確認した。次は配布CIとMusicXML再生ガイドを確認する。独立DAWの検証と正式リリースは保留。 [日本語のAPIリファレンス](read/ja/sdk/API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

## 外部OSTFセッションとTrack FreezeのAPIを4言語に揃える

developの `f03bc123` から、外部OSTFセッションの再読込・購読変更と、Track Freezeの宣言検査、埋め込み音声、条件付き保存候補、差し替え、解除を4言語で更新した。対象節のリンクと見出し参照を照合し、重複したフリーズのアンカーを整理した。APIリファレンスの未登録箇所は420件から240件に減った。両SDKの外部セッション例は購読範囲、再読込、SQLite競合を検証し、フリーズの共通試験93件と保存16段階・競合3件が通過した。次はAPIリファレンスの残りを節ごとに揃え、全ページを再生成する。正式リリースは保留。 [Track FreezeのAPIリファレンス](read/ja/sdk/API_REFERENCE.md#inspect-draft-track-freeze-declarations)

## 音楽生成APIの入力・適用手順を4言語に揃える

developの `caf849f9` から、オフラインのコード進行、メロディー、ベース、ドラム、3パートの生成と適用の5節を4言語で更新した。対象節の翻訳はすべて登録済みで、Mermaid図とファイルリンクを確認した。APIリファレンス全体の未登録箇所は618件から420件に減った。JavaScriptのビルド済みSDKとPythonのソースで、シード付きのC–Dm–F–C、ルーティング付きコード進行、6/8の各パートとフレーズ、ルーティング付きメロディーと3/4フレーズのOSTFPを照合した。次は外部OSTFセッションとTrack FreezeのAPI節。正式リリースは保留。 [日本語の音楽生成API](read/ja/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## Track FreezeのMIDI信号とDAW採取手順を4言語で公開する

developの `93c04098` から、MIDIのプリ／ポストフェーダーセンド、DAW採取、デバイス編集、差し替えと一括解除の証跡手順を翻訳し、4言語の読者ページを生成した。このガイドの未登録翻訳は333件からゼロになった。図と実行例28ブロック、表、言語切り替えとローカルリンクを照合した。MIDIの360,000フレームとミキサー4段階、合成ファイルによるDAW採取検証29件が通過した。独立DAWでの実測と正式リリースは保留。次は配布CIを確認し、SDKのAPIリファレンスについて4言語の未登録箇所とリンクを確認する。 [Track Freezeガイド](read/ja/examples/sdk/track-freeze/README.md)

## フリーズ音声の差し替え・解除・Undoの手順を4言語に揃える

developの `65607744` から、音声の差し替え、単一・全トラックの解除、フリーズ中のデバイス編集、条件付き保存とUndo・Redoを4言語に反映した。フリーズ中の編集まで翻訳の代替表示はなく、図と実行例16ブロックは原文と一致した。未登録箇所は423件から333件に減った。ローカルの `check-host.py` は、JavaScriptとPythonの16保存段階と3件の保存競合が一致し、一括解除前後のZIPをUndo・Redoで復元できた。次はMIDIのセンドとDAW採取を翻訳し、`check-signal.py` と採取検証の回帰試験を実行する。独立DAWでの採取と4言語の読者ページ生成は未完了。正式リリースは保留。 [差し替えとUndoの実行例](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

## Track Freezeの検査と保存候補を4言語に揃える

developの `58ac3c11` から、フリーズ宣言、ZIP内のWAV検査、条件付き保存候補、Portable DSPの依存関係を4言語で生成できるようにした。対象部分で未登録の翻訳はなく、図と実行例の6ブロックは原文と一致した。ガイド全体の未登録箇所は552件から423件に減った。JavaScriptとPythonの共通試験は、宣言18件、WAV検査11件、フリーズ30件、差し替え10件、解除15件、一括解除9件が通過した。次は差し替え・解除・参照ホストでの保存とUndoの節を翻訳し、`check-host.py` を実行する。4言語の全ページ生成と独立DAWでの採取は未完了。正式リリースは保留。 [Track Freezeの原文と実行例](../examples/sdk/track-freeze/README.md)

## 再読込のCI通過を記録しSDKとC++の入口を4言語で揃える

developの `11f3742a` でWindowsの別プロセス再読込（145957937376）とLinuxのオフライン検証（145958325014）が通過した。SDKの入口とC++ガイドで、Portable DSP単体利用、ソースZIPの作り方、VST3試験のビルドと音声検証を4言語に反映した。ガイド2ページの不足39件を補い、各4言語版を再生成して差分とリンク8本を照合した。今回はSDKのバイナリに変更なし。次はTrack Freezeガイドの未登録箇所を節ごとに確認する。独立DAWとAAXは未検証で、正式リリースは保留。 [GitHub Actionsの証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47610218587/artifacts/15970358611)

## Project Syncを別プロセスで再読込する

developの `1e91e8d3` から、参照ホストの編集プロセスを終了してから別のNode.jsプロセスを起動するようにした。SQLiteから保存済みスコアを復元し、ノートと音程の購読を作り直す。ローカルの実VST3試験では9段階が通過し、保存時と再読込後のOSTFPがバイト単位で一致した。SQLiteに記録がない場合は、保存済みOSTFPが同じフォルダーにあっても再読込に失敗した。オフライン照合と回帰試験4件が通過。前回のUbuntu CIを止めた英語文言10件を補い、対象ガイド4言語と図195点が検証を通過した。全資料では未登録の翻訳が12,583件残る。次はWindowsとLinuxのCI結果を確認し、SDK資料の未登録翻訳をページ別に集計する。独立DAWとAAXは未検証で、正式リリースは保留。 [参照ホストの手順](read/ja/examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## Project Syncの記録と検証スクリプトをGitHub Actionsで照合した

developの `a15abce6` でWindowsの実VST3試験（145956293548）とLinuxの再検証（145956679803）が通過した。共有した記録と2つのOSTFPに加え、取得元のGitコミットと検証スクリプトのSHA-256も一致した。次は参照ホストの再読込を別のNode.jsプロセスに移し、元のプロセスを閉じた後にSQLiteから復元できるかを照合する。独立DAWとAAXは未検証で、正式リリースは保留。 [GitHub Actionsの証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47609692203/artifacts/15970940969)

## Project Syncの記録を取得元のコミットと照合する

developの `1acfec95` でGitHub ActionsのWindowsでの実VST3試験と、Linuxでの9段階のオフライン照合が通過した。続けて `--source-commit` を記録と再検証の両方に追加し、Gitのコミットと検証スクリプトのSHA-256を照合するようにした。ローカルの実VST3で9段階と2つのOSTFPを再検証し、回帰試験4件で従来の報告書の再検証と、異なるコミット・スクリプトの拒否を確認した。手順は4言語に反映。次はこの照合を含むCIを確認する。独立DAWは未検証で、正式リリースは保留。 [WindowsとLinuxのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47609445820)

## Windows CIで実VST3のProject Sync記録を取りLinuxで照合する

developの `447f53c7` から、編集プロファイルの試験用VST3とローダーをCMakeでビルドするオプションを追加した。Windows CIはこのVST3でProject Syncの9段階を実行し、報告書と3つの出力を保管する。Linux CIはそのファイルをダウンロードして再検証する。ローカルのWindowsではMSVCで編集プロファイル、ローダー、既存のゲイン試験用VST3をビルドし、新しいプロファイルで9段階とオフライン照合が通過した。4言語の案内を更新した。前回のWindows・macOS・Linux CIは通過。新しいWindowsジョブとLinuxでの照合、独立DAWの実測は未確認。正式リリースは保留。 [CIと試験手順](read/ja/examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## 実VST3の提案と参照ホストのProject Sync記録を照合する

developの `ba477a1e` から、TypeScriptとSQLiteのSDK参照ホストを外部DAW向け検証ツールに接続した。Windowsの実VST3からベロシティ編集提案を取り、2つのSDKクライアントで購読、通知、権限変更、Undo・Redo、再読込の9段階を実行した。SQLiteから保存済みと再読込後のOSTFPを書き出し、記録と一緒にオフラインで再検証した。検証器の回帰試験4件と前回のWindows・macOS・Linux CIは通過。4言語の手順を更新した。今回の参照ホストのCI実行と独立DAWでの検証は未実施。次は編集プロファイルの実VST3を含むCI範囲を確認する。正式リリースは保留。 [参照ホストの実行手順](read/ja/examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## 独立DAWのProject Sync記録をオフラインで検証する

developの `f708c3a7` から、検証済みの通知記録と2つのOSTFPを `--artifacts` で保持し、`--verify-evidence` でDAW起動なしに照合できるようにした。Windowsで試験用アダプターの回帰試験4件が通過した。ファイルのSHA-256不一致、SHA-256を更新しても内容が変わったWAV、報告書内の通知記録の変更を拒否した。CIと4言語の再現手順を更新した。前回のWindows・macOS・Linux CIは通過。今回のCIと独立DAWでの実測は未確認。次は新しいCIと独立DAWの実行記録を照合する。正式リリースは保留。 [オフライン検証手順](read/ja/examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## Project Syncの保存試験とノート編集を4言語で揃える

developの `50e9bd39` から、保存・Undoの実行コマンドと、ノート編集権限・音程専用ビューの引き継ぎを4言語版に反映した。各版に原文と同じ36点の図を収録し、既存の見出し参照とローカルリンクを照合した。Project Syncの未登録翻訳は63件からゼロになった。Windowsで単体Coreの実VST3試験と、両SDKのOSTFP試験を実行し、再読込後のノート・音程、バイト単位のUndo、Redo後のベロシティ編集を再検証した。前回のWindows・macOS・Linux CIは通過。次は独立ホスト向け検証ツールと証跡の要件を照合する。独立DAWは未確認で、正式リリースは保留。 [ノート編集と音程専用ビュー](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#keep-note-editing-separate-from-pitch-only-views) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607798778)

## WALで購読範囲を絞った後の編集と保存を4言語で揃える

developの `269bc804` から、音程専用の購読への切り替え、旧購読の拒否、再読込後に新しい購読で編集を続ける手順を4言語版に反映した。既存の図を対応する節へ移し、図の内容と各版の既存リンクを照合した。未収録翻訳は108件から63件に減った。Windowsの実VST3と両SDKで、旧購読と読み取り専用購読からの提案拒否、再読込後の競合、確定記録のロールバック、明示的な再読込後の保存を再検証した。前回のWindows・macOS・Linux CIは通過。次はノート編集と音程専用ビューの引き継ぎを揃え、残りの翻訳を確認する。独立DAWは未確認で、正式リリースは保留。 [購読の切り替え](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#narrow-a-subscription-and-keep-editing-after-reopening) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607466689)

## WALの保存結果とUndo・Redoの同期を4言語で揃える

developの `52ba3fb6` から、WALで古い読み取りと新しい読み取りが見る内容、確定記録の書き込み失敗、同じ内容を復元するUndo・Redoの保存を4言語版に反映した。元資料の図4点と既存のリンクを照合し、未収録翻訳は135件から108件に減った。Windowsの実VST3と両SDKで、2回の保存をまたぐ読み取り、確定記録のロールバックと1回の再試行、異なる操作IDによるUndo・Redoの保存、通知の遅延と両Toolのビュー更新を再検証した。前回のWindows・macOS・Linux CIは通過。次はWALでの購読切り替え、権限失効後の提案拒否、再読込後の競合を揃える。独立DAWは未確認で、正式リリースは保留。 [WALの図解](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-wal-saves-and-follow-undo-and-redo) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607152623)

## 条件付き保存と確定記録の照合を4言語で揃える

developの `623cea01` から、別ホストが先に保存した場合の再読込、以前の操作の確定記録の読み出し、SQLiteで保存内容と確定記録が一緒に見える条件を4言語版に反映した。元資料のシーケンス図3点を移し、既存の図とリンクも照合した。未収録翻訳は171件から135件に減った。Windowsで実VST3と両SDKのOSTFP試験を実行し、保存前後の中断、同一内容を別IDで保存した場合、同じ操作IDでの同時保存、読み取り中のコミットとロールバックを再検証した。前回のWindows・macOS・Linux CIは通過。次はWALモードでの読取・書込と確定記録のロールバックを揃える。独立DAWは未確認で、正式リリースは保留。 [確定記録の図解](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-which-save-committed-after-reopening) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47606833117)

## ビュー生成に失敗した編集・Undo・Redoの再試行を4言語で揃える

developの `24623458` から、ビュー生成に失敗した場合の改訂、Undo・Redo履歴、保存済みOSTFPの扱いと、別プロセスで開く手順を4言語版に反映した。再試行と両Toolへの公開を示す図を追加し、既存の図とリンクを照合した。未収録翻訳は207件から171件に減った。Windowsの実VST3と両SDKで、編集・Undo・Redoが失敗したときの状態保持、再試行で一度だけ更新されるビュー、ベロシティ編集の確定時のRedo履歴の変更、別プロセスからのノートとWAVの読み直しを再検証した。前回のWindows、macOS、LinuxのCIは通過。次は別プロセスからの条件付き保存と受付結果の照合を揃える。独立DAWは未確認で、正式リリースは保留。 [再試行の図解](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-when-an-authorized-view-cannot-be-generated) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47606500756)

## Redo後の保存競合とToolの同期を4言語で説明する

developの `d50958f3` から、Redo後に別プロセスの保存が先に確定した場合の作業改訂、購読、明示的な再読込、Undoの動作を4言語の資料に反映し、シーケンス図を追加した。既存の図とリンクを照合し、未収録翻訳は246件から207件に減った。Windowsの実VST3と両SDKで、保存競合、購読を維持した再読込、通知の遅延、権限の切り替えとUndo後の古い応答の拒否を再検証した。前回のWindows・macOS・Linux CIは通過。次は後半のビュー生成失敗とUndo・Redoの再試行手順を揃える。独立DAWは未確認で、正式リリースは保留。 [Redo後の保存競合](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605998665)

## 外部ホストの公開パラメーターIDで保存試験を実行する

developの `37b8df78` から、保存・再起動・Undoの試験に `--gain-id` を追加した。意味タグを持たないJavaScript参照ホストで独自のインスタンスIDとゲインIDを使い、実VST3・CLAPでも公開IDを指定して直接保存を照合した。両方の記録がオフライン検証を通過し、IDの入れ替え、空のID、対象外のインスタンスを含む記録は拒否した。前回の初回保存復旧はmacOS・Windows・LinuxのCIで通過。4言語の手順を更新し、次は今回のCIと独立DAW側の接続を確認する。正式リリースは保留。 [ID指定の手順](read/ja/examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605665560)

## 初回書き出しが中断したOSTFPを復旧する

developの `2261a2e7` から、初回保存でSQLiteの確定後に書き出しが中断した場合、初回の受付結果と残っている一時ファイルを照合して復旧するようにした。Windowsで4件の中断試験、実VST3・CLAPの初回保存とUndoの中断、直接保存の7段階と証跡の再検証が通過した。一時ファイルの改変、SQLite確定前の中断、保存済みファイルを後から削除した場合には書き出しを拒否した。前回のAUv3・Windows・Linuxの4件の証跡照合は通過。今回のmacOS初回保存試験と独立DAWの実測は未確認。次は今回のCIで初回保存を確認する。正式リリースは保留。 [復旧手順](read/ja/examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605368621)

## AUv3をOSTFP直接保存とUndo中断の共通試験に接続する

developの `f38ef698` から、AUv3とVST3・CLAPの参照アダプターで直接保存・再読込の引数を共用した。macOS CIに実AUv3の直接保存とUndo中断を追加し、WindowsとmacOSの直接保存の試験記録もLinuxの照合対象にした。手元のWindowsでは保存単体試験2件、実VST3・CLAPのUndo中断、AUv3のコマンド起動と4言語の手順を確認した。前回のWindows、macOS、Linux証跡照合は通過した。今回追加した実AUv3と直接保存の証跡照合はCIでの検証待ち。独立DAWは未確認で、正式リリースは保留。 [AUv3試験手順](read/ja/examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605083741)

## 実VST3・CLAPでUndoの保存中断と再起動を照合する

developの `2de26a7e` から、Undoの確定直後にOSTFPの書き出しを中断する試験をWindows CIに追加した。手元のWindowsで、元の要求と再送が再読込を要求し、復旧したOSTFPが変更前とバイト単位で一致し、両トラックのPCMが戻ることを確認した。古い提案と受付結果、以前のUndo履歴も再起動後には使えない。前回のWindows CIは保存試験の後でSDKの読み込みに失敗したため、試験の読み込み順を修正し、Pythonの環境設定を無視した状態でストレージ試験2件とネイティブ試験を再実行した。4言語の手順を更新。前回のmacOS AUv3は通過。今回のCIと独立DAWは未確認で、正式リリースは保留。 [試験手順](read/ja/examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [前回のWindows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604792830/job/145940858599)

## 中断したOSTFPの書き出しを保存記録から復旧する

developの `df063825` から、直接保存の単一ライター参照例に、保存直前のOSTFPと確定済み操作の受付結果を照合する明示的な復旧を追加した。2件の中断試験と、Windowsの実VST3・CLAPの直接保存7段階、証跡の再検証が通過した。実プラグインでSQLite確定後に書き出しを中断させると、通常の再読込では不一致を拒否し、明示的な復旧で対象の25%と別トラックのPCMを確認できた。前回コミットのWindows・macOSと証跡照合CIは通過済み。今回のCI、独立DAW、初回保存や複数ライターの復旧は未確認。次は今回のWindows CIを照合する。正式リリースは保留。 [復旧手順](read/ja/examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604464361)

## 実VST3・CLAPで直接保存したOSTFPを開き直す

developの `2b37e934` から、参照アダプターにOSTFPを直接保存する選択肢を追加した。保存改訂と受付結果は隣のSQLiteに記録し、開き直す際はOSTFPの内容を照合してから実プラグインを復元する。Windowsで直接保存の7段階と証跡の再検証、既存のSQLite経路が通過した。ファイルを1バイト変えた場合とSQLiteの記録がない場合は再読込を拒否した。4言語の手順とWindows CIを更新。前回コミットのmacOS AUv3と両OSの証跡照合は通過済み。新しいCIと独立DAWの実測は未確認。次はWindows CIの直接保存を照合する。正式リリースは保留。 [再現手順](read/ja/examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [前回のmacOS試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604101985/job/145938682067)

## OSTFPの保存と再起動を実ファイルの証跡で照合する

developの `28134af2` から、厳密な保存試験でファイルの識別情報を確認し、直接保存したOSTFPの場合は報告された最終アーカイブと照合するようにした。Windowsで実VST3・CLAPのSQLite保存から再起動・Undoまでの7段階、証跡の再検証、JavaScriptの既定試験を実行した。直接保存は検証用に組み立てた記録で確認した。保存ファイルなし、空ファイル、メモリのみの報告、失敗時の残留ファイル、直接保存のハッシュ不一致を含む5件を拒否した。4言語の手順を更新した。次はmacOSのAUv3証跡を確認し、直接保存を行う外部ホストで照合する。独立DAWでの再現は未確認。正式リリースは保留。 [照合手順](read/ja/examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## マルチプラグイン操作の現状と共通ホスト契約を整理する

developの `8506af22` を基準に、VST3・CLAP・AUv3の参照実装、ローカルJSONパイプとMCPの対応、AAXの公開条件を調査した。共通契約、ホスト、形式アダプター、クライアント接続の責務と、AIの編集提案・承認・復旧を設計資料に追記した。SDKと規格本文の変更を伴わない調査。独立DAWの実測とAAXの独立ホスト条件は未確認。次の実装工程では `check_parameter_checkpoint.py --host-adapter` を使う独立ホストから、保存・再起動・Undoの証跡を照合する。正式リリースは保留。 [調査・設計資料](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

## ネイティブ通知の振り分けと再接続後の提案を4言語で揃える

developの `f79adfc2` から、接続トークンに基づく通知の振り分けと、再接続後の提案の適用条件を4言語版に反映した。Windowsで実VST3を使う両SDKの試験を実行し、読み取り待ちのToolを再接続した場合、旧通知や旧提案を拒否し、新しい接続の改訂を一度だけ取得することを確認した。両SDKの保存ZIPメンバーとUndoも一致した。各言語で図4点とローカルリンク20件を照合し、未収録翻訳は282件から246件に減った。 [通知の振り分け](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment) · [再接続後の提案](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

## 手元の編集を破棄して保存済みOSTFPを開く手順を揃える

developの `324aafec` から、Project Syncの明示的な破棄と再読込を4言語版に反映した。再読込の成功時に既存の購読へ公開し、以前のUndo・Redo履歴を消去して、その読み取りの保存トークンを引き継ぐ条件を記載した。古い確認やビュー生成の失敗ではセッションを維持する。WindowsのVST3参照例と別プロセスのNode.js例を含め、各言語でシーケンス図3点、API・コマンド表記3件、ローカルリンク21件を照合した。未収録翻訳は312件から282件に減った。 [破棄と再読込の仕様](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

## 保存管理プロセスの停止からの復旧を4言語で揃える

developの `166c5252` から、管理プロセス停止後に元の操作の保存結果と現在のOSTFPを別々に照会する手順と、保持ZIPを元の操作ID・保存改訂で再送する条件を4言語に反映した。各言語で2つのシーケンス図と21件のローカルリンクを照合した。Windowsで両SDKの参照試験を実行し、停止後の8ケース、保持ZIPの5ケース、同じZIPを別操作IDで再送する2通りの順序が一致した。Project Sync文書の未収録翻訳は333件から312件に減った。 [停止後の復旧](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops) · [保持ZIPでの再試行](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

## Project Syncの再読込と保存応答の回復を4言語で揃える

developの `921d6da3` から、OSTFP再読込で保存改訂を引き継ぐ手順と、保存応答を失った場合の復旧手順を4言語版に反映した。保存が確定して応答が届かなかった場合と、別の操作IDだけが同じZIPを保存した場合を区別した。各言語で3点のシーケンス図、22件のローカルリンク、既存の見出し参照先を照合した。Project Sync文書の未収録翻訳は360件から333件に減った。直前のAUv3と保存記録の再検証は通過した。 [再読込の仕様](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward) · [保存応答の回復](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

## Project Syncの購読切り替えと外部DAWの検証手順を揃える

developの `e9e6276a` から、購読の置き換え、新しいVST3読み取り元への接続、待機中の旧通知の破棄と、外部DAWが保存・再読込した記録を比較する手順を4言語の読者版に反映した。既存の見出し参照先を保持し、各言語で2つのシーケンス・検証図と24件のローカルリンクを照合した。Project Sync文書の未収録翻訳は384件から360件に減った。直前のAUv3と保存記録の再検証は通過した。 [購読切り替えの検証](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change) · [外部DAWの検証](read/ja/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#check-an-external-daws-project-sync-trace)

## Parameter Catalog全体を4言語で再生成できるようにする

developの `395d4408` から、型付き提案、複数デバイスへの振り分け、ブロック単位のオートメーション、保存後の同期ビューを4言語に反映した。対象文書の未収録翻訳177件を解消し、4言語すべてを再生成した。各言語で15の見出し、169個のAPI・JSON表記、31件のローカルリンクを照合し、ほかのページからの21件の見出し参照も確認した。前回のAUv3と保存記録の再検証は通過し、Ubuntu配布はリポジトリ全体の翻訳検査で停止した。 [Parameter Catalog日本語版](read/ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

## パラメーターの識別と値の変換を4言語で揃える

developの `edcdece3` から、Parameter Catalogの冒頭を仕様本文に揃えた。プロジェクト改訂とカタログ改訂の使い分け、読み取り・書き込み・オートメーション・モジュレーションの4権限、数値・真偽値・選択式、線形変換と65,536バイトの入力上限を説明した。4言語で38個のAPI・JSON表記、10行の表、言語切り替えと参照リンクを照合した。未収録翻訳は264件から177件に減った。直前のAUv3と保存記録の再検証は通過した。 [識別情報と対応機能](read/ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#identity-and-capabilities)

## 保存点の置き換えとVST3提案の7項目を4言語で揃える

developの `462e862b` から、Parameter Catalogの読者版で保存点の置き換えを仕様本文と揃えた。正の10進数を表す改訂文字列、小文字のSHA-256、置き換え前後の正規化値など7項目を表にした。VST3のToolに送る6項目と、返る7項目、ホストの確定とUndoの条件を明記した。4言語で13個のインライン表記と4件の再現手順リンクを照合し、同文書の未収録翻訳は336件から264件に減った。直前のAUv3と保存記録の再検証は通過した。 [置き換えの仕様](read/ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-edit)

## 保存済みオートメーションの挿入と削除を4言語で参照できるようにする

developの `375f75e6` から、Parameter Catalogの読者版に保存点の挿入・削除の専用節を設け、空きTickと保持値の違い、条件付き保存、競合、Undo後の同期ビューを仕様本文と揃えた。4言語で25個のAPI・JSON表記と4件の再現手順リンクを照合した。同文書の未収録翻訳は438件から336件に減った。直前のAUv3試験と保存記録の再検証は通過した。 [挿入の仕様](read/ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-insertion) · [削除の仕様](read/ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-removal)

## 時間指定レンダーとPCM取得の契約を4言語で読めるようにする

developの `2a96d7ac` から、Parameter Catalogの線形ランプ、時間指定オファーの照会、インライン上限を超えるPCMの3節を4言語の読者版に反映した。既存節を保持し、62件のAPI・JSONのインライン表記、3つの見出し参照先、参照試験へのリンクを各言語で照合した。Parameter Catalog全体の翻訳検査では438件が未収録。前回のAUv3とWindows・macOS記録の再検証は通過した。 [日本語の線形ランプ仕様](read/ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block)

## OSTF Toolsの保存と再起動の手順を4言語で更新する

developの `b08cfe9f` から、承認中の競合、操作結果の再取得、保存済みデバイスの照合、同じ保存版を開く2回の起動を収録する記録を、英語・日本語・スペイン語・簡体字中国語のガイドに反映した。4言語とも試験コマンドを保持し、ガイドの翻訳検査で未収録は0件だった。macOSの実AUv3と、Windows・macOSの記録をLinuxで再検証するCIが通過した。 [日本語の試験手順](read/ja/examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [AUv3 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47599898774/job/145925459254) · [保存記録の再検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47599898774/job/145925797418)

## 同じ保存版の再起動結果をオフラインで検証する

developの `56641aa9` から、同じOSTFPを2回開いたときの提案、拒否、操作結果の照会、PCM、保存版とOSTFPの識別情報を試験記録のrevision 4に収録した。Windowsで生成した記録を再検証し、結果、操作結果、PCM、OSTFPのハッシュを改変した4件は拒否された。AUv3のCIで判明した複数パラメーターの扱いを修正し、公開された意味IDでゲインを選ぶようにした。 [再現手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## 同じ保存版を開き直しても前の提案を拒否する

developの `bf016ddf` から、同じ保存版のOSTFPを開き直すと以前の提案を適用できる問題をWindowsのVST3・CLAPで再現した。参照ホストは起動ごとに新しい識別子を発行するようにした。新しいホストで以前の提案は `wrong-target` になり、操作結果、保存版、OSTFPのSHA-256と音声は変わらなかった。ネイティブ試験の記録をrevision 3にし、以前の記録も検証できるようにした。 [再現手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## 承認中に別のクライアントが保存したOSTFPを保つ

developの `93e5b2c0` から、MCP経由のVST3変更が承認を待つ間に、同じホストの別クライアントがCLAPのゲインを50%から12.5%にする試験を追加した。承認後のVST3変更は `stale` になり、CLAPの確定結果は操作したクライアントだけが取得できた。保存済みOSTFPを新しいCLAPインスタンスで開き直し、12.5%の音声出力を確認した。CLAP側のUndoで変更直前のOSTFPにバイト単位で戻った。WindowsでSQLiteのrollback journalとWALを照合した。 [再現手順](../examples/sdk/tools-editing/README.md#use-one-client-for-vst3-and-clap)

## MCP経由で承認中の値の競合を確認する

developの `ebb3e1e3` から、VST3・CLAPで承認中にゲインを変更する操作をMCPの別プロセスから再現した。古い提案は `isError: true` と `stale` を返し、変更後の値を保持した。元の確定改訂、別インスタンス、操作結果の取得、Undoへの影響を照合した。AUv3の使用例で移動したPython APIリファレンスの参照先も更新した。 [MCPの試験手順](../examples/sdk/tools-editing/README.md#use-one-client-for-vst3-and-clap)

## 承認中に変わったプラグインの値を保持する

developの `dd199efd` から、OSTF Toolsの承認中にホスト側でゲインを12.5%へ変更する試験を追加した。25%への提案は承認後の再照合で `stale` になり、12.5%の値と別インスタンスを保持した。WindowsのVST3とCLAPの実プラグインで、確定改訂・操作結果・Undo履歴に拒否した提案が残らないことを照合した。AUv3にも同じ試験とPCMの比較を追加し、macOS CIで実行する。 [再現手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## 古い提案と要求IDの再利用を共通試験で照合する

developの `ce9e6980` から、ゲイン変更の共通試験に2例を追加した。適用済みの提案を新しい要求IDで送ると `stale` になり、結果は保存されない。同じ要求IDを検査済みの別提案に使うと `request-id-conflict` になり、元の結果を再取得できる。WindowsのVST3・CLAPとJavaScriptの参照ホストで、確定改訂、再生サンプル、Undoを照合した。macOSのAUv3は同じ試験を呼び出すため、更新後のCIで確認する。 [再現手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## 開発記録1901〜2000を参照できるようにする

developの `21d5e8e3` から、開発記録1901〜2000を4言語の索引につないだ。日本語は原文、英語は作成時の検証記録を掲載した。スペイン語・簡体字中国語は各項目の要約と、同じコミットの検証記録へのリンクを掲載した。次は未生成の履歴ページと既存の参照先を照合する。 [履歴索引](read/ja/docs/PROGRESS.md)

## 最近の開発記録を4言語で復元する

developの `784500a1` から、既存履歴の番号を保ちながら指定した範囲だけを再生成できるようにし、記録2001〜2023を4言語の索引につないだ。Portable DSP、生成フレーズの試聴、Toolsの保存確認の記録を対象にした。過去の索引行は保持した。次は未生成の履歴ページを同じ手順で照合する。 [履歴索引](read/ja/docs/PROGRESS.md)

## Portable DSPの4言語マニュアルを揃える

developの `d87902be` から、バンドパス、ノッチ、ピーキングEQ、24ビットWAVとMCPの形式照会、OSTFP再生の説明を既存の4言語マニュアルに反映した。321件のコードブロックは各言語で原文と一致し、231件の原文アンカー、言語切り替え、351件のローカルリンクも確認した。既存の訳文を維持するマニュアルとして登録し、コードとアンカーの一致を全体検査で必須にした。直前のCIはWindows・macOS配布とPortable DSPが通過し、Ubuntuは全体の翻訳検査で止まった。全体収集では49,503件中14,365件が未収録。次は生成対象の進捗記録などを既存資料と照合する。 [Portable DSPマニュアル](read/ja/sdk/portable-dsp/README.md) · [Ubuntu配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47595295605/job/145910742462)

## SDKの4言語APIリファレンスを再生成する

developの `02e56c56` から、保存済みデバイスのオートメーション、生成Provider、拍子と候補検証に関する説明を補い、言語別APIリファレンスを再生成した。対象164ページの翻訳不足は0件で、公開API名、コード例、言語切り替えと63,331件のローカルリンクを照合した。操作別ガイドにはフリーズの6操作の短い説明を4言語で追加し、詳しい契約と実行例を原文へつないだ。直前のCIではPortable DSPとWindows・macOSの配布が通過し、Ubuntuはリポジトリ全体の翻訳検査で止まった。操作別ガイド全体の翻訳と開発履歴などの再生成は残る。次はPortable DSPマニュアルの既存訳と不足箇所を照合する。 [言語別APIリファレンス](../sdk/reference/README.ja.md) · [Ubuntu配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47594242484/job/145907410127)

## Music Generation Engineの4言語資料を文書索引につなぐ

developの `2f07cc3a` から、Music Generation Engineの既存4言語版を同じ資料として登録した。生成側で言語ごとの原稿を重複収集しなくなり、翻訳カタログの不足件数は18,802件から15,946件になった。4言語索引、言語ボタン、共通アンカー10件と各ページのリンクを確認し、生成側のAPIリンクからも対応言語へ移動できることを検証した。全体検査には未収録翻訳、古いコード例、未生成の履歴ページが残る。次はカタログ収集結果を基に、生成対象の資料を順次復元する。 [設計資料](MUSIC_GENERATION_ENGINE.ja.md)

## WAVツールの対応形式をMCPから取得する

developの `2e2545ae` から、フィルターと独立WAVツールの `tools/list` に入力と出力の形式情報を追加した。Windowsでは両サーバーの試験が通過し、32ビット枠の24ビットPCMを入力専用の形式として照会できること、検査ツールの形式情報に出力欄がないことを確認した。前回の24-in-32処理もUbuntuのPortable DSP CIで通過した。配布はAPI参照の修正後にWindowsとmacOSで通過し、Ubuntuではパッケージ検証の後に4言語カタログの不足18,715件で止まった。次はカタログの不足を既存差分と今回の変更で照合する。 [対応形式の取得](../sdk/portable-dsp/README.md#discover-input-and-output-wav-formats) · [Ubuntu配布チェック](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593450748/job/145904919802)

## 32ビット枠に格納された24ビットWAVを処理する

developの `b9d4fe74` から、5種類のWAVフィルターで、24有効ビットを32ビット枠に格納したWAVE_FORMAT_EXTENSIBLE PCMを受け付けるようにした。出力は3バイト格納のPCM24で、結果に `sourceContainerBits: 32` が入る。WindowsのPython 3.12では、同じ試験音を3バイト格納で入力した結果と全バイト一致し、CLIとMCPでも一致した。32ビットPCM、未使用ビットが非ゼロの入力、途中で切れた入力は出力を残さず拒否した。既存の新旧DLL試験も通過した。次はGitHub Actionsでフィルターと配布チェックを確認し、利用可能な音声形式を記述する項目を既存WAVツールと照合する。 [利用手順](../sdk/portable-dsp/README.md#filter-24-bit-recordings-stored-in-a-32-bit-wav)

## Python APIリファレンスのサンプル参照を更新する

developの `3e684023` から、Biquad比較例の行移動に合わせてPythonリファレンスを再生成した。変更は `inspect_native_ostfp_candidate` と `render_portable_dsp_serial` のサンプルリンク2件。配布CIと同じ検査をWindowsで再現し、再生成後は `tools/check_public_api_index.mjs` の読み取り専用検査が通過した。次は配布CIで索引とPCM24の検証結果を確認する。 [配布CIでの検出](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

## ハイパスとローパスで24ビットWAVを処理する

developの `d7f8a48f` から、ハイパスとローパスにも3バイト格納のPCM24入出力を追加した。Windowsの481フレームのステレオ試験では、ローパスが16ビットの最小刻みより小さい正負の直流値を保ち、ハイパスはその値を除去した。CLIの256フレーム処理とMCPの127フレーム処理は新旧DLLとも全バイト一致した。前回のPortable DSP CIは通過した。配布チェックではPython音声APIリファレンスの生成差分が検出されたため、次は `tools/check_public_api_index.mjs` で差分の原因を確認する。 [利用手順](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav) · [Portable DSP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463708) · [配布チェック](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

## 3種類のフィルターで24ビットWAVを処理する

developの `2d9cb5e6` から、ピーキングEQ・ノッチ・バンドパスのCLIとローカルMCPを3バイト格納のPCM24に対応させた。Windowsのモノラル試験では、バンドパスが16ビットの最小刻みより小さい信号を保ち、257・1024フレームで処理した出力が一致した。奇数長のRIFFデータのパディング、0 dBのピーキングEQの全バイト一致、ノッチの減衰、途中で切れたファイルで出力が残らないことを確認した。新旧DLLのPCM16試験も通過した。前回のバンドパスOSTFP再生はUbuntu CIで通過した。次はハイパスとローパスで同じ入出力を使えるようにする。 [PCM24の利用手順](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [OSTFPのUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47592487054/job/145901833356)

## バンドパスをOSTFPに保存して再生する

developの `45ca264b` から、既存のBiquad比較例に `--band-pass` を追加した。Windowsでは48 kHz・4,800ステレオフレームがPythonとJavaScriptのFloat64で全バイト一致し、Float32に丸めた結果は独立C ABIとも一致した。Q 5の試験で1200 Hzは0.000 dB、6000 Hzは−28.092 dBだった。両Validatorの診断は0件で、既存3フィルターのPython比較も通過した。次はUbuntu CIを確認し、既存のPCM24の読み書きを設計済みフィルターで共有できるか調べる。独立DAWでの検証は未実施。 [比較手順](../sdk/portable-dsp/README.md#band-pass-biquad-project)

## バンドパスをWAVとローカルMCPから使う

developの `c40c753e` から、指定した周波数帯を取り出すPCM16 WAVのCLIと、ローカルMCPの `portable_dsp_wav_band_pass` を追加した。Windowsの48 kHzステレオ試験では1200 Hzが0.000 dB、6000 Hzが−28.099 dBだった。CLIの1024フレーム処理とMCPの257フレーム処理はWAV全体で一致した。不正な値、既存ファイルの上書き拒否、旧DLLでの機能非公開も確認した。前回のネイティブ版はUbuntu、Windows、macOSのCIが通過した。次は今回のCI結果を確認し、`examples/sdk/compare-high-pass-biquad.py` にバンドパスのOSTFP再生比較を追加する。 [WAVとMCP](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [ネイティブ版CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591945506)

## Portable DSPで周波数帯を取り出す

developの `7ccea7f8` から、バンドパスの係数設計をC++、C ABIプレビュー、Python利用例に追加した。Windows Releaseのネイティブ14件と、新旧DLLのPython各9件が通過した。48 kHz、Q 5の試験で、中心の1200 Hzは許容差内で0 dB、6000 Hzの振幅は入力の5%未満だった。257・1024フレームでFloat32出力は全バイト一致した。Cの試験は不正設定で既存の係数が保たれることを確認した。前回のノッチはUbuntuでOSTFPとMCPの照合が通過し、WindowsとmacOSのWAVジョブも完了した。次は今回のCIを確認し、既存のWAV処理にバンドパスを接続する。 [バンドパスの利用例](../sdk/portable-dsp/README.md#isolate-a-frequency-band) · [ノッチのUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591538708/job/145898831804)

## ノッチフィルターをOSTFプロジェクトに保存して再生する

developの `2ac10d54` から、既存のBiquad比較例に `--notch` を追加した。Windowsでは48 kHzステレオの4800フレームがPythonとJavaScriptのFloat64出力で全バイト一致し、Float32に丸めると独立C ABIの再生結果と一致した。Q 1で末尾50 msの変化は60 Hz側で−92.133 dB、120 Hz側で−1.597 dBだった。両Validatorの診断は0件で、既存のハイパスとピーキングEQの比較も通過した。次はUbuntuの `portable-dsp-standalone` で両OSTFPの照合結果を確認する。独立DAWでの再生は未確認。 [OSTFPの比較手順](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

## ノッチフィルターをWAVとローカルMCPから使う

developの `053fd2e4` から、PCM16 WAVを処理するCLIと、同じ処理を呼ぶ `portable_dsp_wav_notch` を追加した。Windowsの48 kHzステレオ試験では、末尾100 msで60 Hz側のRMSが75 dBを超えて低下し、120 Hz側の変化は−0.076 dBだった。CLIは1024フレーム、MCPは257フレームずつ処理し、出力WAVは全バイト一致した。不正な設定、出力の上書き拒否、旧DLLでのノッチ非公開も確認した。旧DLLの既存機能の検証と、前回のネイティブ版のUbuntu・Windows・macOS CIも通過した。今回のホストCIと独立DAWでの検証は残っている。次はCIを確認し、`examples/sdk/compare-high-pass-biquad.py` と対応するJavaScriptの例で、ノッチ係数を保存したOSTFPの再生を比較する。 [WAVとMCPの利用例](../sdk/portable-dsp/README.md#apply-the-notch-to-a-wav-or-over-local-mcp) · [ネイティブ版CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590570483)

## Portable DSPでノッチフィルターの係数を作る

developの `a6281992` から、周波数とQを指定するノッチ設計をC++、C ABIプレビュー、Pythonの利用例に追加した。Windows Releaseでネイティブ14件とPython 8件が通過した。旧DLLでノッチが未対応と分かることも確認した。48 kHzのステレオ試験音の末尾100 msでは、60 Hzは−153.6281 dB、別チャンネルの120 Hzは−0.0765 dBだった。257・1024フレームの処理結果は全バイト一致した。新しいDLLでも従来のピーキングEQ OSTFP再生ハッシュは一致した。前回のUbuntu CIでは両SDKのOSTFP再生とValidatorが通過した。次は今回のCIを確認し、ノッチをWAVとMCPから使えるようにする。 [ノッチの利用例](../sdk/portable-dsp/README.md#remove-a-narrow-tone-with-a-notch-filter) · [前回のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590128450/job/145894312007)

## ピーキングEQをOSTFプロジェクトに保存して再生する

developの `757ed729` から、既存のBiquad比較例に `--peaking-eq` を追加した。独立ライブラリで設計した係数を既存ノードに書き込み、48 kHzのOSTFPを作る。Windowsでは2回の実行でOSTFPと入出力が一致し、PythonとJavaScriptの4800ステレオフレームはFloat64で全バイト一致した。Float32に丸めると独立C ABIとも全バイト一致した。両Validatorの診断は0件で、従来のハイパス比較も通過した。前回のUbuntu CIではWAVとMCPのEQが通過した。次は新しいプロジェクト再生をUbuntu CIで確認する。 [再現手順](../sdk/portable-dsp/README.md#peaking-eq-biquad-project) · [前回のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589739274/job/145893052590)

## ピーキングEQをWAVとローカルMCPから使う

developの `5161b52b` から、PCM16 WAVのCLIとローカルMCPにピーキングEQを接続した。Windowsの48 kHzステレオ音で、1,200 Hzは+6.000 dB、6,000 Hzは+0.241 dBを実測した。257フレームのMCPと1024フレームのCLIは全バイト一致した。0 dBでは試験入力とバイト一致し、不正な周波数やQでは出力を生成せず、既存ファイルの上書きも拒否した。旧DLLではピーキングEQを公開せず、ハイパスの公開を確認した。次はLinux上のMCP検証を確認し、同じ係数をOSTFのBiquadで利用する例を検討する。 [WAVとMCPの入力例](../sdk/portable-dsp/README.md#apply-a-bell-eq-to-a-pcm16-wav) · [前回のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589370819/job/145891864809)

## Portable DSPでピーキングEQの係数を作る

developの `ea60f838` から、中心周波数・Q・増減量を指定してBiquad係数を作る `design_peaking_eq` を、独立したC++ API、共有C ABIプレビューとPythonの利用例に追加した。Windows Releaseで14件のネイティブテストと7件のPythonテストが通過した。48 kHzで1,200 Hzの+6 dBは入力の約1.995倍になり、257・1024フレームの処理でFloat32出力が一致した。極が丸めで安定範囲を外れる入力や不正な設定も確認した。前回の短いノートのUbuntu試聴は通過済み。次はLinux・macOSのCIと、独立したWAV入出力・MCPからの接続を確認する。 [EQ利用例](../sdk/portable-dsp/README.md#boost-or-cut-one-frequency-band) · [前回のUbuntu試聴](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588841263/job/145890187282)

## 短いノートを元の長さの中で試聴する

developの `13dff15f` から、従来のリリースに収まらないノートがある場合に、選択範囲の最短ノートに合わせて試聴音源の共通リリースとアタックを調整する。Windowsの12件の試聴テストが通過した。6/8の第2小節に200フレームのベース音を置くと、アタックとリリースは各100フレーム。直接実行とMCPの90000フレームのWAVは全バイト一致し、終端以降の無音も確認した。既存のWAVハッシュは全て一致した。次は `portable-dsp-standalone` で短いノートの再現を確認する。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [前回のUbuntuパート試聴](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588490936/job/145889058506)

## 生成したフレーズのパートを選んで試聴する

developの `39614b13` から、通常の試聴とMCP試聴に `--part` を加えた。Windowsの11件の試聴テストが通過し、選択したパートが存在しない場合は出力を生成しなかった。テンポ変更を含む6/8の第2小節のベースだけを選び、ベロシティーを反映した90000ステレオフレームが両経路で一致した。全パートの通常・ベロシティー付きWAVは従来と同じハッシュだった。既存図の小節や各トラックの対応はソロ試聴にも使える。前回のUbuntu CIはベロシティー付き試聴を検証した。次は `portable-dsp-standalone` でパート指定付き試聴を確認する。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [前回のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588077514/job/145887749312)

## 試聴でノートのベロシティーを反映する

developの `b270a5d8` から、通常の試聴とMCP試聴に `--note-velocity` を追加した。Windowsで10件の試聴テストが通過した。テンポ変更のある6/8の第2小節を、すべてのベロシティーを64にして48 kHzのステレオPCM16にレンダーし、257フレームずつのMCPと4096フレームずつの直接実行で90000フレームが全バイト一致した。通常ゲインのWAVは従来のハッシュと一致した。オプションが触れるのは発音ゲインなので既存の小節図を使える。前回のLinux CIはWindowsとmacOSの保存デバイス証跡を両方再検証した。次は `portable-dsp-standalone` で同じ試聴を照合する。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [ToolsのLinux照合](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587740191/job/145887014969)

## 再起動後に保存済みデバイスとの対応を照合する

developの `b3569871` から、ネイティブ参照ホストの試験用一覧に、インスタンスが対応する保存済みチャンネルとデバイスのIDを載せる。`--require-device-bindings` 付きのWindows実VST3・CLAP試験で保存と再起動、Undoと証跡再検証が通過した。製品IDを維持したまま、保存先を共有、入れ替え、欠落させた再起動証跡を拒否した。前回のLinux CIはWindowsとmacOSの両方で作成コミットと検証ツールの一致を確認した。次は同じ製品を2台使うmacOSのAUv3試験とLinux再検証を確認する。 [前回のLinux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587477776/job/145886186704) · [検証手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## 公開した検証記録を作成コミットと照合する

developの `7884dc3a` から `--source-commit` を追加し、CIは双方で作成時のGit SHAを保存する。LinuxではそのSHAと実際に実行する検証ツールのファイル識別情報も照合する。Windowsの実VST3・CLAP参照で試験用SHAの記録と照合が通過し、異なるSHAや検証ツールのハッシュを差し替えた記録は拒否された。従来の記録も既定のモードで照合できた。前回のLinuxジョブはWindowsとmacOSから取得した両方の証跡を再検証した。次は今回のGit SHA付きCI結果を確認し、同じ手順を別実装のホストに適用する。 [前回のLinuxジョブ](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587252208/job/145885437189)

## WindowsとmacOSの保存記録をLinuxで再検証する

developの `5c466cd5` から、macOSでAUv3の証跡も公開し、別Linuxジョブが両方をダウンロードして厳密モードで再検証するようにした。最初のWindows CIで公開された `windows-tools-checkpoint` を取得し、実VST3・CLAPの操作、PCM、保存・Undoの記録をローカルで再照合した。新しい `--expect-fixture` で同じ記録をAUとして渡した場合の拒否も確認した。前回のmacOSジョブは実AUv3の厳密検証を通過。今回追加したLinuxジョブは未実行。次は `tools-checkpoint-evidence` が両方の公開記録を受け取ったことを確認する。 [Windows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586907802/job/145883959592) · [Windowsの証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586907802/artifacts/15960598863)

## Windows CIでVST3・CLAPの保存とUndoを照合する

developの `d56489a9` から、Windowsの配布CIにVST3・CLAPの保存・再起動・Undoの照合を追加した。SteinbergのMITヘッダーとCLAPヘッダーのコミットを固定し、ローカルのVisual Studio 2022 Releaseで両方をビルドした。厳密モードで保存OSTFPとPCMの照合が通り、4バイナリの識別情報もオフラインで再検証した。`actionlint` は通過した。前回のmacOS CIでは実AUv3の保存記録を必須にした試験が通過した。次はGitHubのWindowsジョブが出力する `windows-tools-checkpoint` を再検証する。 [Windowsの再現手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586323707/job/145882077366)

## 保存の証跡を必須にして実VST3・CLAPを照合する

developの `f9a39675` から、`--require-saved-ostfp` を追加した。WindowsでVST3、Portable DSP、CLAPの試験用プラグインとプローブを再ビルドし、revision 2の一覧・個別カタログ、両方のPCM、SQLiteに保存したOSTFP、Undo後のアーカイブを照合した。オフライン再検証では保存記録のない音声のみの証跡、初回一覧時の保存記録の欠落、初回適用でアーカイブまたは保存改訂が変わらない証跡を拒否した。前回のmacOS CIでは実AUv3のrevision 2が通過した。次は `tools-au-reference` で必須モードを確認し、独立DAWの試験でも全工程の保存記録を照合する。 [検証手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [前回のmacOS CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585811976/job/145880439336)

## 外部ホストの一覧から再起動後のプラグインを照合する

developの `dabc4bac` から、初回と再起動後に `list-instances` を呼び、個別カタログの形式・製品IDと照合する。WindowsのJavaScript参照ホストで既定と固有のインスタンスIDを試し、revision 1と2の証跡を再検証した。重複ID、一覧とカタログの食い違い、再起動後に両方の応答をそろえて製品を差し替えた証跡を拒否した。手元の既存ネイティブバイナリでの試行は、読み込みまたはネイティブ状態の取得で止まった。前回のmacOS CIでは固有IDのJavaScript経路と実AUv3の保存・編集が通過した。次は今回の `tools-au-reference` で実AUv3のrevision 2を照合する。 [前回のmacOS CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585316510/job/145878877954) · [再現手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## 外部ホスト独自のインスタンスIDで保存とUndoを照合する

developの `ba23b10a` から、保存・再起動チェッカーに `--instance-ids` を追加した。WindowsのJavaScript参照ホストで、既定IDとホスト固有の2つのIDについて保存失敗、適用と再送、再起動、Undo後の値と両方のPCMを確認した。両形式の証跡をオフラインで再検証し、証跡内のIDの入れ替えとコマンドの重複IDが拒否されることも確認した。次は独立DAWが提供するテスト用プロジェクトで、`check_parameter_checkpoint.py --instance-ids` に実際の2台のIDを指定し、保存とUndo後の停止・再起動を照合する。独立DAW、AAX、今回の変更に対するホスト上のCIは未確認。 [試験手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## スコアの表示小節番号で試聴区間を選ぶ

developのf6551427から、直接試聴とMCP試聴に `--display-bar` を追加した。保存済みの `timeline.barOrigin` からSource Tick位置を決める。Windowsで表示小節0と、起点10の表示小節11が対応する順番指定と同じ発音プログラムになることを確認した。MCPでは起点12の表示小節13を選び、直接実行で選んだ第2小節と90000フレームのWAVが一致した。前回のUbuntu配布試験でMCP試聴が通過し、総合配布試験は翻訳カタログの未登録17839件で停止した。次は区間指定の結果を使って生成例の試聴手順を整え、配布結果を確認する。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [UbuntuのMCP試聴](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47584219815/job/145875377731)

## 選んだ小節をローカルMCPでレンダーする

developの9b695f21から、Coreの小節範囲を既存のPortable DSPローカルMCPへ渡すアプリ例を追加した。Windowsで、テンポ変更のある6/8の第2小節をMCPでは257、直接実行では4096フレームずつ処理し、90000フレームのステレオPCM16 WAVが全バイト一致した。再実行で既存WAVが保たれ、空の範囲からはファイルが作られないことも確認した。前回のLinux配布試験では小節範囲の8試験が通過した。総合配布試験を止めていたPython APIリファレンスのAUv3実行例リンク2件を再生成し、索引チェックを通した。ローカルの翻訳カタログ検査は未登録17821件を報告した。次はLinuxのMCP試聴と総合配布試験を確認する。 [試聴手順](MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [Linuxの区間試聴試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47583775152/job/145873974365)

## 作曲済みCoreから選んだ小節だけを試聴する

developのd506e582から、Phrase試聴例に `--start-bar` を追加した。選んだ小節の開始時刻を分数計算のまま引いてから、試聴内の位置をフレームに丸める。Windowsで試聴の8試験が通過し、境界をまたぐノートの拒否も確認した。6/8の第2小節途中を120 BPMから90 BPMに変えた例は48 kHzで90000ステレオフレーム。実Portable DSPの257・4096フレーム処理でWAVの全バイトが一致した。macOSの実AUv3証跡を生成後に再検証する試験も通過した。次は選んだ生成区間の試聴を、既存のローカルMCPの発音プログラム経路に接続して照合する。 [生成した4小節の試聴](MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [macOSの証跡再検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47583355349/job/145872644453)

## 保存・再起動の証跡をホストなしで再検証する

developの2fd23d7cから、証跡JSONだけで操作を照合する `--verify-evidence` を追加した。Windowsの実VST3・CLAPとJavaScript試験ホストの証跡が通過し、要求、応答、PCM、OSTFPのSHA-256、工程順、入力実ファイルを意図的に変えた場合は拒否された。macOSの実AUv3でも証跡の生成が通過した。次はmacOSの配布試験で生成直後の証跡を再検証し、独立DAWから受け取る記録にも同じ手順を使う。 [オフライン照合](../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [macOSの証跡生成](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582947717/job/145871365846)

## 外部ホストのPCMと保存の証跡を出力する

developの60acb564から、保存・再起動チェッカーの証跡オプションを追加した。Windowsで実VST3・CLAPとJavaScript試験ホストを使い、5工程の要求・応答、PCM、保存ファイルの識別情報を記録した。実VST3・CLAPではSQLite内のOSTFPも照合し、再読込とUndoで保存済みデータを復元したことをSHA-256と長さで確認した。失敗時に証跡を作らず、既存の証跡を上書きしないことも確認した。共通化したアダプターの実AUv3試験がmacOSで通過し、次は同じAUv3経路から証跡ファイルを作る試験を確認する。 [証跡の出力手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOSの外部アダプター検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582525454/job/145870043648)

## VST3とCLAPの保存・再起動後のPCMを照合する

developの2467b16cから、WindowsのVST3・CLAP試験ホストを保存・再起動チェッカーへ接続した。VST3のモノラルとCLAPのステレオについて、各チャンネル4サンプルのFloat32出力を確認した。保存失敗、読み直したあとの値とPCM、古いセッションの拒否、Undoで直前のOSTFPがバイト単位で復元されることを実プラグインで照合した。macOSでは実AUv3の保存失敗直後のPCMも別の配布試験で確認した。次は同じチェッカーの結果を、独立DAW側の出力・保存ログと合わせて記録できるようにする。 [Windowsの再現アダプター](../examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py) · [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581993082/job/145868310582)

## AUv3のOSTFP保存を外部チェッカーに接続する

developのb8b815deから、実AUv3を使う参照ホストを保存・再起動チェッカーにつないだ。ネイティブ状態をOSTFPに格納し、SQLiteの改訂とProject Syncの改訂を別々に追う。macOSで実AUv3を2台使い、保存・再起動、古い提案の拒否、2台のPCM、Undo後のOSTFPのバイト一致を確認した。保存失敗時はゲイン・改訂・操作結果を保持し、失敗直後に2台の音声を直接照合する確認もWindowsの代替DSPで通過した。次はVST3・CLAPのネイティブ参照経路で、保存・再起動後の音声を同じように測る。 [アダプター](../examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py) · [macOSの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581791624/job/145867670213)

## 外部アダプターの保存と再起動を共通手順で照合する

developのaa5e1ec8から、保存・再起動チェッカーが指定したアダプターを起動できるようにした。保存先を渡し、ゲインの公開ID・プロジェクトID・開始改訂は各カタログから取得する。WindowsのJavaScript試験ホストでIDと開始改訂を変え、再起動時にカタログ改訂も更新した。再読込後のカタログで新しい変更提案を作り、2台のPCMを確認した。次は独立DAW側で同じ2台の信号を用意し、実際の保存とPCMの記録を比較する。 [アダプターの要求と観測項目](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#別プロセスから即時変更を再現する)

## JavaScript試験ホストを再起動して保存値と音声を照合する

developのb083499cから、JavaScript試験ホストに保存と再読込を追加した。変更とUndoの保存結果を別プロセスで読み、2台のゲイン・改訂・Float32 PCMが一致することをWindowsとmacOSで確認した。保存先が使えない場合、改訂・ゲイン・結果照会は変化しない。接続が変わると以前の操作結果とUndo履歴は失効し、古い提案も拒否する。保存には試験用JSONを使用した。 [再現コード](../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [macOSの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580689410/job/145864194431)

## JavaScriptの別実装へ共通ゲイン要求を送る

developの2f40ceaeから、TypeScript SDKを使うJavaScriptの別実装を追加した。Pythonの外部チェッカーから互いに異なる公開IDのゲインを操作し、誤った宛先の拒否、適用とUndoの再送、カタログの復元を照合した。WindowsとmacOSで各デバイスへの書き込みが2回で、適用・Undoの全段階で2台のFloat32音声が期待値と一致した。 [JavaScriptの試験ホスト](../examples/sdk/tools-editing/parameter-pipe-host.mjs) · [macOSの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580262620/job/145862861923)

## 外部ホストを指定して共通ゲイン操作を検証する

developの2e598308から、パイプの共通チェッカーが指定したホストを別プロセスで起動できるようにした。2台の公開カタログを変更前に確認し、意味IDで見つけたゲインと開発者が指定した公開IDの両方をWindowsの実VST3・CLAP参照ホストで照合した。参照ホストは各対象でネイティブの書き込みが2回に収まり、Undo後に元の状態に戻ったことも確認した。次は別実装のホストから同じテスト専用プロジェクトを用意し、クライアントの観測内容とホスト側のPCM・保存状態を突き合わせる。 [外部ホストの実行方法](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## JSONパイプとMCPでUndoの再送を照合する

developの45875da0から、ApplyとUndoの結果を同じ接続から再照会する共通手順を追加した。Windowsの実VST3・CLAPを使い、JSONパイプとMCPでUndoの再送が元と同じ値・改訂を返し、追加の承認や書き込みが発生しないことを確認した。macOSの配布試験では、同じ再送を含むAUv3のパイプ試験で2台のPCMが期待値と一致した。 [ローカルのMCP試験](../examples/sdk/tools-editing/check_parameter_mcp.py) · [macOSの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579490334/job/145860427208)

## 別プロセスからAUv3を操作し、2台の音声を照合する

developのa72b713dから、別プロセスの共通試験をAUv3の2インスタンスに接続した。クライアントはカタログで64ビットのアドレスを文字列のまま取得し、変更と再送を行う。macOSの配布試験で、Applyの承認前、Undoの承認前、終了後に2台の実AUv3のPCMが期待値と一致した。WindowsでもVST3・CLAPのパイプ回帰とOSTFPの再読込を確認した。 [AUv3の再現試験](../examples/sdk/tools-editing/check_au_parameter_tree.py) · [macOSの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579210436/job/145859536667)

## 共通のゲイン操作を別プロセスから実行する

developの56681fecから、同じクライアント手順をローカルJSONパイプ経由で再現した。WindowsのVST3・CLAPで各デバイスの承認と書き込みがApplyとUndoの2回に収まり、元のネイティブ状態が復元された。別実装と照合するため、要求と応答を設計資料に追記した。次はmacOSのAUv3でも別プロセスから同じ手順を実行し、ホストが確認した実音声を照合する。 [別プロセスの再現試験](../examples/sdk/tools-editing/check_parameter_pipe.py) · [要求と結果](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#別プロセスから即時変更を再現する)

## 3形式の即時ゲイン操作を共通の手順で照合する

developの023f09a6から、VST3・CLAP・AUv3の参照ホスト試験で同じクライアント手順を使うようにした。対象を選んで25%への変更を確認し、読み戻しと再送の結果、別インスタンスへの誤適用の拒否、Undoでの復元を照合する。Windowsで実VST3・CLAPと既存の保存・同期試験が通過した。macOSの配布試験で、AUv3のPCMと別インスタンスが変化しないことを確認した。 [共通試験](../examples/sdk/tools-editing/immediate_parameter_replay.py) · [macOSの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47578678462/job/145857856669)

## ホストが用意したステレオ信号でランプを試聴する

developのa24be929から、ホストが保持する入力をC ABIのランプ処理に渡す再現試験を追加した。左右の入力は周期が異なり、無音と正負の振幅を含む。WindowsとLinuxで511フレームのインターリーブと512フレームのチャンネル別処理を実行し、どちらもMCP応答取消し後に768000バイトをサンプル単位で照合した。 [再現試験](../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [Linuxの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47578128849/job/145856131692)

## Pythonでチャンネル別のバッファーを借用する

developのd84983fbから、Pythonに `supports_planar` と `process_planar` を追加した。Windowsで、入力への書き戻しと別領域への出力を混在させ、重複を拒否した後もランプが元の状態から続くことを確認した。a24be929の配布試験でWindowsとmacOSのインストール済みライブラリに対するPythonの5試験が通過した。WindowsとLinuxのMCPでは、512フレームずつC ABIで処理したチャンネル別PCMを、応答取消し後に768000バイトすべて照合した。 [Pythonの使用例](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks) · [配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47577866860)

## C ABIでチャンネル別の音声にランプを引き継ぐ

developの5c27793aから、チャンネル別の入出力を扱う `portable_dsp_c_gain_smoother_process_planar` を追加した。WindowsとLinuxの独立C利用側で、インターリーブ音声で始めたランプがチャンネル別の音声で継続し、入力への書き戻しと別バッファーへの出力が混在できることを確認した。部分的な重複や別チャンネルと共有する出力は音声と状態を保持して拒否された。 [C ABIの宣言](../sdk/portable-dsp/include/portable_dsp/c_api.h) · [Linuxの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47577157751/job/145853017107)

## PythonでPortable DSPのランプを実行し、MCPで回復する

developの3d610367から独立したctypes例に `GainSmoother` と `GainEvent` を追加した。Windowsで旧ABI 1ライブラリの機能照会、無効なイベントを拒否した後のランプの継続と、ハンドルの解放を検証した。LinuxとmacOSでもインストールしたライブラリのPython試験が通過した。WindowsとLinuxのMCP試験では511フレームずつ処理し、取消し後に回復したステレオ768000バイトを照合した。 [Pythonの使用例](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks) · [LinuxのMCP試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47576908058/job/145852210317)

## Portable DSPのC ABIでランプをブロック間に引き継ぐ

developの10d798f4から、ABI 1に任意の `portable_dsp_c_gain_smoother` を追加した。WindowsとLinuxで、インストールしたライブラリをリンクするCの試験を実行した。不正なイベントで音声と状態が変わらず、次のブロックで元のランプを完走することを確認した。Windowsでは旧・新のABI 1ライブラリで既存の固定ゲイン試験も通過した。 [Cの使用例](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-c-audio-blocks) · [Linuxの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47576440187/job/145850704100)

## Portable DSPの処理ブロック幅を変えてもランプのPCMが一致する

developのbffb582bから、独立C++例で1、257、511、512、1024、48000フレームの処理幅を比較した。WindowsとLinuxのMCP試験でも511と512の両方で、試聴結果の768000バイトを照合した。次は `sdk/portable-dsp/include/portable_dsp/c_api.h` と `sdk/portable-dsp/src/c_api.cpp` を起点に、処理状態を維持する任意のC ABIを実装し、ブロックをまたぐ補間と旧ライブラリとの互換性を検証する。 [独立C++例](../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [Linuxの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575605533/job/145848084822)

## Portable DSPで線形ランプを処理し、MCPで音声を回復する

developの5a01c8e2から、独立したC++の `GainTimeline` と `GainSmoother` を使う例を追加した。参照ホストはOSTFのランプ開始フレームの次から補間を始めるよう変換する。WindowsとLinuxで512フレームのブロック境界をまたぐ2本のランプを処理し、MCP応答を取り消した後にステレオ768000バイトを照合した。 [独立C++例](../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [Linuxの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575336138/job/145847247582)

## 独立したPortable DSPの試聴音声をMCPで回復する

developの6ebafd1cから、既存の固定ゲインC ABIをOSTF Toolsの参照ホストで使用した。WindowsとLinuxの別プロセスのMCPサーバーに共有ライブラリを読み込み、48 kHz・ステレオの48000フレームで、フレーム1と47997のゲイン変化を検証した。応答を取り消した後に再レンダーせず、インターリーブされた768000バイトとSHA-256を照合した。 [再現試験](../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [Linuxの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574815923/job/145845614831)

## 長い試聴結果をAUv3の連続ブロックで生成する

developのd093e39dから、49152フレームの試聴を96個のAUv3ブロックに分けて生成する試験を追加した。macOSの実AUv3で、冒頭と最終ブロックのゲイン変化、別インスタンスの出力、元の応答を取り消した後に取得した393216バイトとSHA-256を照合した。Windowsで独立Portable DSPのC ABIにも48000フレームのステレオを渡し、位置1と47997のゲイン変化を照合した。次は固定ゲインのC ABI例を `examples/sdk/tools-editing/check_timed_audio_mcp.py` のホスト側へ接続し、MCPでPCMを回復できることを確認する。 [長い試聴の再現試験](../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574272185/job/145843937062)

## レンダー完了後に失われた音声IDを照会し直す

developのd8ff842bから、元のインスタンスIDとブロックIDで、同じ接続の保存済み音声IDを照会できるようにした。WindowsとmacOSの別プロセスMCP試験で、レンダー完了後の応答を取り消し、音声IDを回復して768000バイトとSHA-256を照合した。再照会と分割取得を繰り返してもレンダーは1回だった。 [音声IDの照会契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574012118/job/145843094818)

## 1件の応答に収まらない試聴PCMを分割取得する

developの51bef891から、一時音声IDを同じ接続で分割取得できるようにした。WindowsとmacOSの別プロセスMCP試験で、48 kHz・ステレオ・1秒分の768000バイトを元どおり結合し、SHA-256を照合した。ローカル試験では、別接続、インスタンス違い、権限の取消し、期限切れと範囲外を拒否し、再読みによってレンダーが繰り返されないことを確認した。実VST3・CLAP・AUv3の短い応答も通過した。 [分割取得の契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47573698804/job/145842095672)

## 外部クライアントが時間指定操作の応答を検証できるようにする

developのee11b3dfから、時間指定の照会・プレビュー・レンダーの出力スキーマを、ローカルパイプの `describe` とMCPの `tools/list` の両方で公開した。Windowsの実VST3・CLAPを別プロセスから操作し、応答が両経路の同じスキーマに適合し、形式情報を省いたPCM応答は不適合になることを確認した。macOSでも6d461024のAUv3応答を照合した。48 kHz・ステレオ・1秒の無音でもインライン上限を超えることを確認したので、次は `examples/sdk/tools-editing/parameter_pipe.py` を起点に同じ接続で分割取得できる返却方法を検証する。 [出力スキーマの契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572949960/job/145839732615)

## MCPのレンダー応答からPCMの並び順を読めるようにする

developのf9b00639から、時間指定オファーと成功応答に `audioFormat` を追加した。Windowsの実VST3はモノ、実CLAPはステレオのplanar形式とPCMを別プロセスのMCPで照合した。macOSの実AUv3でもモノの形式と512サンプルを照合した。独立した試験でinterleaved形式と不正なサンプルの拒否を検証した。 [PCM応答の契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572640777/job/145838740860)

## VST3・CLAPのステップを別プロセスのMCPからレンダーする

developの0f2adc94から、Windowsの実VST3・CLAPを別プロセスのMCP経由で照会・プレビュー・承認・レンダーした。48 kHzの4フレームで、VST3のモノ出力4サンプル、CLAPのステレオ出力8サンプルと保持値25%を照合した。クライアントが渡した確認フラグと再送は拒否され、確認拒否後に改めて承認した1回だけが実行された。Avidの公開資料を再確認し、AAXの独立ホスト組み込みは未確認とした。次は新しいレンダーの応答に音声のチャンネル数とフレーム配置を明示できるよう、各参照アダプターの返り値を照合する。 [再現試験](../examples/sdk/tools-editing/check_timed_step_mcp.py) · [形式別の検証範囲](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#時刻を指定する操作の公開)

## VST3・CLAPのステップを同じ時間指定契約で再生する

developの29a28c8cから、VST3とCLAPの既存ネイティブ試験を、発行した接続だけが使える時間指定パイプにも接続した。Windowsで両形式のゲインがフレーム1と3で変わり、最終値が25%になることを確認した。別接続と再送は実行されず、OSTFPの連続ブロックとサンプル2へのシークも従来どおり照合できた。試験対象はリポジトリのステップ対応プラグイン。次は別プロセスのstdioクライアントから、この形式別のランタイム経路を再現する。 [ステップの再現試験](../examples/sdk/tools-editing/check_native_automation.py)

## 照会したブロックを別プロセスから一度だけレンダーする

developのa8738030から、参照パイプとMCPに時間指定のプレビューとレンダーを追加した。照会した接続をブロックに結び付け、ホスト確認後に権限とブロックを再検査する。Windowsの試験では、同じオファーを参照する別接続、対象違い、確認中の取消し、再送でレンダーが始まらなかった。macOSの実AUv3でも、別プロセスのMCPから承認付きでレンダーし、音声512サンプルが一致した。 [時間指定の共通契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571709281/job/145835811385)

## 外部のローカルクライアントが時刻指定の許可を照会する

developの09c11d4eから、ホストが有効にした接続で `read-timed-offer` またはMCPの `ostf_read_timed_offer` を使えるようにした。許可された対象・操作・パラメーターとブロックのサンプルレート、フレーム数を返し、失効後は空を返す。Windowsで、別接続や別インスタンスの範囲、失効と従来のVST3・CLAPのローカルパイプとMCPの編集・Undoを確認した。macOSでも実AUv3を別プロセスのMCPから照会し、失効後にオファーが返らないことを確認した。 [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571099333/job/145833858263)

## 前のブロックから続くランプの途中に新しい操作を予約しない

developのf5d00d3eから、AUv3参照アダプターがランプの終了位置を保持し、次のブロックで終了より前に始まるステップとランプを拒否するようにした。Windowsの模擬処理と069c7cd7の実AUv3試験で、終了位置と同じフレームから始まるランプだけが予約され、1024サンプルが一致した。現行の参照パイプとMCPの `describe` は即時変更を広告する。次は `examples/sdk/tools-editing/parameter_pipe.py` の照会と参照クライアントを起点に、接続とブロックを限定した時刻指定用の能力照会を検証する。 [草案の契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47570284976/job/145831312430)

## 確認中に取り消したランプ権限でレンダーを開始しない

developの5ab84e84から、ホストの確認中にランプの権限を取り消すケースを追加した。Windowsの模擬処理とmacOSの実AUv3試験で、要求が拒否されてレンダーが始まらず、権限を戻して改めて承認した場合だけ、3種類のカーブそれぞれで1回だけレンダーされた。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569976619/job/145830331465)

## 共通提案でオフラインの線形ランプを許可する

developの767afabbから、ステップ操作と独立した草案操作 `ramp-typed-plugin-parameter` を追加した。ホストがブロックごとに数値パラメーターを許可し、両SDKが開始位置・長さ・値・重複を検査する。Windowsでビルド、両SDKの判定照合、OSTFP読込、模擬レンダー、API索引と読者ガイド4言語を検証した。macOSで5ab84e84の共通提案をAUv3に渡し、一定テンポ、ブロック境界のテンポ変更、ブロック途中のテンポ変更で各1024サンプルが保存曲線と一致した。SQLiteとMCPも通過。正式リリースは保留。 [草案の契約](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569769465/job/145829663450)

## 同じAUv3ブロックにテンポ変更前後のランプを予約する

developの94bd4343をmacOSのジョブ145826598408で検証した。1ブロック目のサンプル510でテンポが変わる線形ゲインを、506から510、510から512の2本に変換して同時に予約した。1024サンプルが保存曲線に一致し、読み戻しは25%、もう片方の出力は75%だった。2本目が範囲外または重なる入力では一部だけ予約されることもなかった。次は既存のステップ提案と独立した線形ランプの許可条件を共通操作で検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568799687/job/145826598408)

## テンポ変更をまたぐ線形ゲインをAUv3で再生する

developのc1948ee4をmacOSのジョブ145825181873で検証した。OSTFPの線形ゲインをテンポ変更位置で分割し、サンプル508から512、512から514の2本のAUv3ランプに変換した。境界は50%、最終値は25%で、元のSource Tick曲線から計算した1024サンプルと実ユニットの出力が一致した。もう片方は75%のままだった。Windowsのパッケージ・模擬試験とAPI索引照合も通過。次はテンポが1ブロックの途中で変わる場合の予約と再生を確認する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568344087/job/145825181873)

## OSTFPの線形ゲイン区間をAUv3のランプへ渡す

developのc1e19069をmacOSのジョブ145823880694で検証した。OSTFPの線形ゲイン区間の両端から、サンプル508から516までのAUv3ランプを組み立てた。各Source Tickの保存値から計算した期待波形と、実機の1024サンプルが一致した。テンポ変更を含む単一ランプと、端数のあるサンプル端点は拒否した。次はテンポ変更位置で区間を分割し、テンポが変わっても保存曲線に沿うことを確認する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567939033/job/145823880694)

## AUv3のゲインランプを2つのブロックで試す

developのdbc0b751をmacOSのジョブ145822365727で検証した。サンプル508から516までのネイティブランプは、最初のブロック末尾で56.25%、次の先頭512で50%、516で25%に到達した。2ブロック全1024サンプルと最後の25%の読み戻しが一致し、もう片方は75%を維持した。初回試験で見つかった古い値のキャッシュは、オフラインのホストスレッドでレンダー状態を反映するよう修正した。次は一定テンポのOSTFP線形ゲイン区間からランプの開始位置と長さを組み立てる。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567459244/job/145822365727) · [Appleのランプ予約API](https://developer.apple.com/documentation/audiotoolbox/auscheduleparameterblock)

## AUv3のブロック境界と丸め後の衝突を検証する

developの50f037d7をmacOSのジョブ145820330487で検証した。テンポが切り替わる試験用OSTFPから、サンプル511を前ブロックの末尾、512を次の先頭に配置した。1024サンプルと値の読み戻しはすべて期待値に一致した。Source Tick 512と513が偶数丸めで同じサンプル512に重なる入力は、予約前に拒否された。Windowsのパッケージ・模擬試験とAPI索引照合も通過。次はブロックをまたぐAUv3のゲインランプを検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566815528/job/145820330487)

## AUv3の時刻指定を連続する2ブロックで検証する

developのde969d41をmacOSのジョブ145817965317で検証した。最初の512サンプル後にAUv3のパラメーターツリーから50%を読み戻し、次のTypeScript提案の前提に使った。古い75%を前提にした提案を拒否した。2ブロック目は50%で始まり、曲頭からのサンプル516と1008で87.5%、12.5%へ変わった。1024サンプルはすべて期待波形と一致し、最後の読み戻しは12.5%、もう片方は75%だった。Windowsの模擬試験、TypeScript回帰33件、API索引照合も通過した。次は前ブロック末尾と次の先頭にある点、および丸め後に同じ位置となる点を検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566064106/job/145817965317)

## AUv3の1ブロックに時刻指定の2点を渡す

developの6d782465をmacOSのジョブ145816567105で検証した。OSTFPのSource Tick 8を48 kHzのサンプル188、Source Tick 16を375へ変換し、TypeScript SDKの1つの提案で2点を渡した。512サンプルすべてが75%・25%・50%の期待波形と一致し、次のブロックは50%、もう片方は75%を維持した。逆順、同じ位置、上限超過、範囲外の点は拒否された。次は最後のゲインをパラメーターツリーから読み戻し、次のブロックの提案に使う。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565610749/job/145816567105)

## TypeScript SDKの時刻指定提案をAUv3に渡す

developの46f5e087をmacOSのジョブ145815430212で検証した。Node.jsのクライアントが許可済みカタログとホスト発行のブロックを読み、TypeScript SDKで作った時刻指定提案はPython SDKの提案と内容が一致した。PythonホストはNode.jsの提案で実ユニットをレンダーし、サンプル375の切り替えと全PCMを照合した。ブロックの再利用は拒否。次は同じブロック内の2点を渡し、順序と衝突の処理を確認する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565253237/job/145815430212)

## AUv3の時刻指定をホストが発行したブロックへ限定する

developのf9dc791cをmacOSのジョブ145814269214で検証した。共通提案 `automate-typed-plugin-parameter` で許可されたゲインと1ブロックだけを操作し、サンプル375で切り替わるPCMを照合した。違うブロック、範囲外の点、未許可のパラメーター、確認中の権限取り消し、同じブロックの再利用を拒否した。Windowsの模擬試験とAPI索引照合も通過。次はTypeScript SDKが組み立てた時刻指定提案を同じホストで実ユニットに渡す。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564884233/job/145814269214)

## AUv3試験用ユニットでサンプル位置を指定する

developのf4173496をmacOSのジョブ145812821276で検証した。OSTFPのSource Tick 16を48 kHzのサンプル375に変換し、AUv3の予約APIへ渡した。試験用ユニットは指定位置で75%から25%に切り替わり、512サンプルをすべて照合できた。次のブロックでは25%を維持し、もう片方は75%のままだった。Apple標準ミキサーでは平滑化が入るため、次は確認した試験用パラメーターと対象ブロックだけに時刻指定の許可を与える経路を検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564420518/job/145812821276) · [Appleのサンプル時刻API](https://developer.apple.com/documentation/audiotoolbox/aueventsampletime)

## AUv3のMCP確定結果を接続権限で制限する

developの8efaecc0をmacOSのジョブ145811765690で検証した。アクセス権を取り消したAUの確定結果とカタログは取得できず、同じ要求の再送も拒否された。もう片方のAUは引き続き照会できた。別プロセスが新しいプロジェクトIDで同じSQLiteを開くと、過去の確定結果とUndoは引き継がれず、古い提案が拒否された。OSTFPとPCMは同一で、Windowsの模擬試験も通過した。次は試験用AUv3でフレーム位置を指定してレンダーし、Apple標準ミキサーで観測した平滑化と区別して対応範囲を記録する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564082507/job/145811765690)

## 外部MCPクライアントからAUv3の確定結果を読み直す

developのc490654cをmacOSのジョブ145810443670で検証した。別プロセスのMCPクライアントがSQLiteの改訂2と3を確認してからApplyとUndoの応答を中断し、同じ接続でそれぞれの確定結果を取得した。同じ要求IDを再送しても改訂は進まず、もう片方のAU状態は変わらなかった。Undoで元のOSTFPとPCMが戻り、Windowsの模擬試験も通過した。次はアクセス権を取り消した場合と、新しい接続から過去の確定結果を求めた場合を検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563661073/job/145810443670)

## AUv3のSQLite確定後に応答が失われた場合を検証する

developの9207961eをmacOSのジョブ145809342418で検証した。別のSQLite接続で確定済みの改訂と保存記録を確認した後、ホスト内部の保存呼び出しで応答消失を模擬した。ApplyとUndoは記録から結果を復旧し、同じ要求IDを送っても改訂と両方の音声は変わらなかった。最終Undoでは元のOSTFPがバイト単位で復元された。SQLiteのDELETE・WAL両モードとWindowsの模擬試験が通過。次は外部MCPクライアントとの接続で同様の復旧を検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563320967/job/145809342418)

## AUv3のApplyとUndoを確定前に中断する

developの6e82dcd1をmacOSのジョブ145808336589で検証した。Applyは音声が25%になりUndo計画が保存された後に止め、75%のPCMと改訂1の原本に戻った。Undoは音声が75%に戻った直後に止め、25%のPCMと改訂2の保存内容を維持した。どちらも中断した要求の確定記録は作られず、同じ要求IDで再試行できた。完了したUndoは元のOSTFPをバイト単位で復元した。SQLiteのDELETE・WAL両モードとWindowsの模擬試験が通過。次はSQLiteの確定には成功しても応答が失われた場合を検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563000763/job/145808336589)

## AUv3の保存とUndoをSQLiteで照合する

developの59d9d56bをmacOSのジョブ145807082618で検証した。SQLiteのDELETE・WAL両モードで、別接続から改訂2の変更済みOSTFPを読み、Undo後の改訂3では原本と同じバイト列を確認した。Project Syncのビュー生成時に実際のAUv3出力を測定し、対象は75%から25%になった後に75%へ戻り、もう片方は75%のままだった。Windowsの模擬試験も通過。次は実ユニットへの値変更後、SQLite確定前に中断した場合を検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562598306/job/145807082618)

## OSTFPのAU状態素材を両SDKで差し替える

developの3963e438で既存の状態置換APIが `au` に対応した。macOSのジョブ145805911324では、同一製品2個のうち1個だけを更新し、TypeScriptとPythonがバイト単位で同じOSTFPを返した。別プロセスで対象の2パラメーターとPCMを復元でき、もう片方の状態素材、スコアとWAVを保持した。古いZIP識別子と異なる製品IDの拒否、同じ状態の再指定でZIPを保持するケースも通過。Windowsのパッケージ試験、VST3置換とCLAP保持の模擬試験、API索引の再生成と照合も通過した。次はSQLite保存とホストのUndoを実際のAUv3に接続する。 [API契約](../sdk/API_REFERENCE.md#replace-saved-plug-in-state) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562233292/job/145805911324)

## AUv3固有のドキュメント状態を別プロセスで復元する

developの050ad870をmacOSのジョブ145804337211で検証した。試験用AUv3の `fullStateForDocument` をOSTFPに保存し、各デバイスのバイナリプロパティリストを元と同じバイト列で読み戻した。別プロセスで新しく開いた対象はゲイン25%と別パラメーター37.5%を復元し、25%のPCMを出力した。もう片方は初期値と75%のPCMを維持した。Windowsの模擬素材試験も通過した。次は同一製品2個の片方の状態素材だけをSDKで置換し、開き直して検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561739861/job/145804337211) · [Appleのドキュメント状態API](https://developer.apple.com/documentation/audiotoolbox/auaudiounit/fullstatefordocument)

## AUv3の開始ゲインをOSTFPに保存して読み戻す

developのa265bd62をmacOSのジョブ145803270777で検証した。同じ64ビットのパラメーターIDを持つ2個のAUv3を別のProductionデバイスとして保存した。OSTFPを開き直し、Undo後のユニットに開始ゲイン25%を再適用すると対象の音声だけが25%になり、もう片方は75%のままだった。Windowsで対象外メンバーのバイト保持と、入れ替えたインスタンス対応の拒否も確認した。次はAUv3固有のドキュメント状態を取得し、新しいインスタンスで復元を調べる。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561401633/job/145803270777)

## AUv3の編集とUndoをオフライン音声で照合する

developの7b513f0fをmacOSのジョブ145802106374で検証した。48 kHz・モノラルFloat32の出力は75%時に `[0.375, -0.1875, 0.09375, -0.375]`、確定後の25%時に `[0.125, -0.0625, 0.03125, -0.125]` となった。Undoで元の出力に戻り、プレビュー中ともう片方の出力は変わらなかった。Windowsの模擬試験とAudioToolboxミキサーの回帰試験も通過した。次は64ビットのパラメーターIDをOSTFPに保存し、開き直して出力を再現する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561031584/job/145802106374) · [AppleのレンダーAPI](https://developer.apple.com/documentation/audiotoolbox/auaudiounit/renderblock)

## 同一のAUv3を2個開いたときの編集先を検証する

developの21b28f90をmacOSのジョブ145800942206で検証した。同じプロセスで開いた2つのAUv3は同じ製品ID・パラメーターIDと初期値を持つ。誤ったインスタンスへのApplyを拒否し、片方の確定結果やUndoがもう片方に現れず、値も変わらなかった。Windowsの模擬試験と従来のAudioToolboxミキサー試験も通過。次は参照AUv3にオフライン音声を通し、確定とUndoが実際の出力に反映されるか照合する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560670324/job/145800942206)

## TypeScript SDKの編集提案をAUv3へ渡す

developの82b2813aをmacOSのジョブ145800053616で検証した。参照ホストのAUv3カタログを読み取ったTypeScript SDKとPython SDKは同じ内容の提案を生成した。Node.jsから受け取った提案で実ユニットのアドレス `9007199254740993` を変更し、読み戻しとUndoを行ってもアドレス `1` は変わらなかった。Windowsの模擬試験とTypeScriptのパラメーターカタログ試験19件も通過。次は同じアドレスを公開するAUv3を2個開き、片方への操作がもう片方に影響しないことを確認する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560386833/job/145800053616)

## AUv3のパラメーターツリーを共通カタログに接続する

developの87a7ce3aをmacOSのジョブ145799127402で検証した。同じプロセス内に登録した試験用AUv3は、下位32ビットが同じアドレス `9007199254740993` と `1` をグループ内に公開する。Python SDKは両方のIDを文字列で保持し、前者のみ75%から25%へ変更してUndoできた。後者は50%のままだった。初回のビルド引数の誤りは修正済み。次は同じカタログをNode.jsのTypeScript SDKで読み取り、生成された提案を実ユニットに戻す。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560092243/job/145799127402) · [AUの登録API](https://developer.apple.com/documentation/audiotoolbox/auaudiounit/registersubclass(_:as:name:version:))

## AUゲインの即時変更と時刻指定を区別する

developのfa321eedをmacOSのジョブ145797702785で検証した。実際のミキサーから得たカタログでは、25%への即時変更の提案が通り、サンプル375を指定した変更は拒否された。オートメーション権限だけを有効にした対照カタログでは、同じ時刻指定の提案が通った。OSTFPの読み戻し、平滑化の再計測、Undoも通過した。次はAUv3のパラメーターツリーを検証できる再現可能な試験用ユニットとmacOSのビルド手順を絞る。 [AUの再現手順](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559643775/job/145797702785)

## Audio Unitのゲインが落ち着く位置を測る

developの558a2b51で、macOSのジョブ145796785973が通過した。予約は1回、測定は連続4096サンプル。サンプル375を指定すると376で出力が変化し、1536から測定末尾まで25%の期待波形と絶対誤差100万分の1以内で一致した。WindowsのOSTFP読み戻しも通過。次は共通操作のカタログと提案検証で、即時ゲイン変更を許可し時刻指定を拒否する境界を確かめる。 [AUの再現手順](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559359603/job/145796785973)

## OSTFPの曲中ゲインをAudio Unitのサンプル位置へ渡す

developの15cd75bdで、OSTFPのSource Tick 16に保存したゲイン25%を48 kHzのサンプル375に対応付けた。macOSのジョブ145796031956では、Apple標準ミキサーが予約を受理し、パラメーターの読み戻しは25%だった。PCMはサンプル376から徐々に変化し、そのブロックの137サンプルが指定位置で切り替わるステップ波形と異なった。開始ゲインの再適用とUndoは通過。次は追加の操作を行わずに後続ブロックを測り、25%に落ち着く位置を確認する。正式リリースは保留。 [AUの試験手順](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

## AUの開始ゲインをOSTFPで保持する

developのf459f625から、既存のProduction数値ステップ点を使用してAudio Unitの開始時ゲインを保存する参照例を追加した。Windowsのパッケージ試験ではSource Tick 0の点を0.25に更新し、OSTFPを開き直してデバイスとスコープ付きパラメーターIDを照合した。異なる製品とスコープは拒否し、スコアを含む他のメンバーは保持された。macOSのジョブ145794180770では、音声デバイスを使わずに、OSTFPから読み戻した値を新しいApple標準ミキサーに適用した。出力は変更直後と一致し、Undo後は初期出力に戻った。次は開始点より後のAUオートメーションを、保存したイベント位置と実際のオフライン出力に照らして検証する。正式リリースは保留。 [AUの試験手順](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47558519598/job/145794180770)

## macOSのAudio Unitでオフライン出力を照合する

developのe7ed6fe5から、Apple標準ミキサーの試験に48 kHz・モノラルFloat32の固定入力を追加した。macOSのジョブ145792404162で、入力 `[0.5, -0.25, 0.125, -0.5]` に対する25%時の出力 `[0.125, -0.0625, 0.03125, -0.125]` を照合した。保存値を別インスタンスに明示的に再適用した後も同じ出力となり、Undoで初期出力に戻った。ネイティブプロパティリストのみを読み込むと、ゲインは100%のままだった。次はProductionのデバイス設定を確認し、AUのパラメーター値と対象をOSTFPに保存できる範囲を検討する。外部AU、独立DAW、時刻指定のオートメーションは未検証。正式リリースは保留。 [AUの試験手順](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557949853/job/145792404162)

## macOSのAudio Unitを共通操作で検証する

developの4e6c63e2から、Apple標準のMultichannel MixerをAudioToolboxで開く試験ホストを追加した。macOSのジョブ145791075705では、出力音量の列挙、OSTF Toolsから25%に変更し読み戻す操作、対象を特定した値を新しいインスタンスに明示的に再適用する操作、Undoによる100%への復元が通過した。初回試験で見つけた初期値の前提は、基準値を明示設定して解消した。macOSで取得したネイティブプロパティリストのみで復元すると、同じ試験のゲインは100%のままだった。このミキサーでネイティブ状態だけによるゲイン復元は確認できなかった。次は同じミキサーでオフラインの音声出力を測り、保存済みのパラメーター値を再適用した後も出力が一致することを照合する。外部AU、音声レンダー、独立DAWは未検証。正式リリースは保留。 [AUの試験手順](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557529637/job/145791075705)

## 返信を失ったUndoの確定結果を照会する

developのbded839dから、Undoへ任意の `requestId` と確認対象の `projectRevision` を渡し、確定結果を元の接続から照会できるようにした。WindowsのVST3・CLAPとSQLiteの両ジャーナル方式で、保存前に取り消したUndoには結果がなく、保存確定後の応答を取り消してもUndoの結果が取得できることを確認した。編集直前のOSTFPを完全に復元し、後続のCLAP編集後に古いUndoを再送しても、新しい保存と音は保持された。改訂の変更やApplyへのID再利用は競合となり、権限が失効した接続からの照会は拒否した。標準MCP、Python・Node.jsのパイプと制御スレッドの回帰試験が通過した。次はmacOSのAUで同じ共通操作を照合できる環境を確認する。正式リリースは保留。 [Undo結果の照会手順](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## MCPからOSTFPに保存し、取り消しとUndoを照合する

developのa1f44a88から、MCPでの取り消しを保存アダプターにも伝え、ネイティブ側で変更を準備した後でもSQLiteの保存を開始する前なら元に戻せるようにした。WindowsのVST3・CLAPで、保存開始前のApplyとUndoの取り消し、確定後のApply結果の照会、両形式の25%への再読込とUndoでのアーカイブ完全復元を照合した。スコアとWAVは元と一致し、同じ入力からロールバックジャーナルとWALで同じOSTFPを生成した。既存の保存・同期とMCP制御スレッドの試験も通過した。次はUndoの確定後に応答を失った場合の照会を実装する。独立DAW、ネットワーク、AU、AAXは未検証。正式リリースは保留。 [MCPと保存の再現手順](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## MCPの操作をホスト指定の制御スレッドで実行する

developのc2948f47から、利用側のDAWが `run_on_host(operation, is_cancelled)` を渡して、MCPの操作と接続終了処理を自分の制御スレッドに割り当てられるようにした。専用スレッドの参照試験は、カタログ用の読み取り、ネイティブ状態の取得、書き込み、確認、接続終了が指定スレッドで実行されたことを検証した。WindowsのVST3・CLAPで待機中の要求、書き込み前、確定後、Undoの取り消しと、並行する同じ要求、適用前の切断を照合した。6ケースは従来のMCPワーカー経路でも通過した。次はこの接続と既存のOSTFP・SQLite保存を組み合わせ、MCPからの変更が実際の保存とUndoに反映されることを照合する。独立DAW、ネットワーク、AU、AAXは未検証。正式リリースは保留。 [制御スレッドでの再現手順](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## MCPの取り消しと重複要求を照合する

developの0e8a8899から、ホストがネイティブ書き込みの直前にMCPの取り消しと切断を確認するようにした。WindowsのVST3では確認中のApply・Undoの取り消し、CLAPではApply前の切断と確定後の取り消しを照合した。確定後の取り消しを初めて試した際に同じMCP要求への重複応答が見つかり、アダプターが結果を返す直前にも取り消し状態を確認するよう修正した。確定済みの値は変わらず、元の接続で結果を照会できた。同じID・提案バイト列の並行呼び出しは1回の書き込みを共有した。次は実DAWが自分の制御スレッドに処理を渡すための接続点を検証する。独立DAW、ネットワーク、AU、AAXは未検証。正式リリースは保留。 [取り消しと並行要求の再現手順](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## MCPからVST3・CLAPの共通操作を試す

developの4a80eb5aから、OSTF Toolsの操作をMCPの標準入出力で公開する任意の参照アダプターを追加した。別プロセスのJSON-RPCクライアントがMCP 2025-11-25で接続し、VST3・CLAPで操作発見、プレビュー、ホスト確認、適用と結果照会、Undoを確認した。ホストの拒否、読み取り専用権限、確認フラグの混入、操作IDと異なる提案の再送を拒否し、Undo後のネイティブ状態は元のバイト列と一致した。MCP終了後は接続の権限が失効し、既存のPython・Node.jsパイプ試験も通過した。4言語の資料に接続図を加えた。独立DAW、実エージェント製品、ネットワーク、AU、AAXは未検証。正式リリースは保留。次は確認中や確定直後の切断を含む、実ホスト連携に向けた境界を検証する。 [MCPの参照試験](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 別プロセスのクライアントが操作と入力を発見する

developの04671dc7から、ローカルの参照パイプに `describe` を追加した。ホストはプロトコル識別子と版、フレーム上限、各リクエストのJSON Schema、ホスト確認が必要な操作、SDKに渡せる提案能力を返す。WindowsのVST3・CLAP試験では、PythonとNode.jsが操作を発見し、Node.jsは返された能力を使って提案を作成した。読み取り専用クライアントは変更操作の入力を取得できるが、変更要求は確認も書き込みも行わず拒否された。TypeScriptの関連33件が通過し、4言語の再現資料を更新した。外部エージェント、ネットワーク、独立DAW、AU、AAXは未検証。正式リリースは保留。次はホストが権限と確認を担当する任意のローカルエージェント接続を検討する。 [ローカル接続の発見手順](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## Node.jsから同じVST3・CLAPセッションを操作する

developのaf5faf0bから、PythonとNode.jsの別プロセスを同一のホスト・VST3・CLAPに順に接続した。Node.jsはTypeScript SDKでカタログを解釈し、25%への変更提案を作成した。両クライアントの確認拒否・適用・Undoの順序とネイティブの書き込み回数が一致し、Undoで双方の元の状態バイト列を復元した。操作IDは両者で共通に使った。Node.jsからは自分の応答だけを回収し、同じ提案を再送しても追加適用せず、内容の異なる再送は競合になった。TypeScriptの交渉・カタログ試験33件が通過し、4言語の資料を更新した。ネットワーク接続、独立DAW、AU、AAXは未検証。正式リリースは保留。次は汎用クライアントが操作と入力を機械可読で発見できるようにする。 [共通クライアントの再現手順](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 別プロセスから共通のプラグイン操作を試す

developの9b409bc2から、ホストが起動した別プロセスと1行ずつJSONを交換するローカル参照搬送を追加した。Windowsの実VST3とCLAPへ同じ手順で接続し、ゲイン変更、結果照会、Undo、接続を替えた後の権限と結果の分離を確認した。不正なJSON、クライアントが送った確認フラグ、128 KiB超の行を拒否した。ホストの確認中に対象プロセスを終了させた試験でもプラグインの状態とプロジェクト改訂が保たれた。4言語のガイドを更新した。試験はホストが管理するローカルの子プロセスが対象で、ネットワーク接続、独立DAW、AU、AAXは未検証。正式リリースは保留。次は別言語のクライアントから同じ搬送を検証する。 [共通クライアントの再現手順](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 応答が失われたパラメーター変更を照会する

developの852643d8から、共通のローカル参照クライアントでApplyの確定結果を照会できるようにした。WindowsのVST3・CLAP試験ではApplyの応答を破棄し、同じ操作IDから確定時の値と改訂を回収した。照会と同じ要求の再送で、追加の確認・ネイティブ書き込み・ビュー公開の再試行が発生しないことを照合した。異なるバイト列でのID再利用、他クライアントからの照会、権限失効と切断も確認した。Undo後も確定結果は残り、ビュー公開の保留と復旧が照会に反映される。OSTFP、SQLite、両SDKと実VST3の同期試験も通過した。外部接続、独立DAW、AU、AAXは未検証。正式リリースは保留。次は1接続を1つのホスト付与権限に紐付けるローカルのプロセス間搬送を検討する。 [共通操作と結果照会](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## ホストが確認する共通のパラメーター操作を試す

developのe6f28d6fから、Python参照ホストに `ReferenceParameterClient` を追加した。VST3とCLAPを同じ列挙・カタログ照会・プレビュー・適用・Undoで操作する。確認はホスト側の処理で行い、承認後に権限と提案を再検査する。Windowsの実プラグイン試験では25%への変更、正確な状態復元、確認の拒否、確認中の切断、並行編集後の古いUndoの拒否を照合した。OSTFP・SQLite・両SDKのProject Syncと実VST3の同期試験も通過した。4言語の再現資料を更新した。独立DAW、外部接続、AU、AAXは未検証。正式リリースは保留。次はこのクライアントから操作結果を安全に再照会できるようにする。 [共通のクライアント操作](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## VST3・CLAPのオートメーションと保存レーンを照合する

developのd360e7aaから、ブロック内の提案、実プラグインの出力、保存レーンの再生とシークの手順を4言語で再生成した。共通提案試験、Windowsの両形式の実プラグイン試験、保存済みOSTFPの試験が通過した。フレーム1と3の変化、隣接ブロックの保持ゲイン、サンプル2へシークしたときの50%の開始値を照合した。編集ガイドの未登録翻訳はゼロで、全31件のコードブロックは原文と一致する。全体の構造検査ではガイド外に230件の既存の指摘が残る。次は参照ホストからクライアントの通信方式に依存しない操作入口を切り出せる範囲を確認する。独立DAW、AU、AAXは未検証。正式リリースは保留。 [オートメーションの再現手順](read/ja/examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

## VST3・CLAPの真偽値と選択肢を照合する

developのfda20353から、真偽値スイッチと選択式ゲインの再現手順を4言語で再生成した。Windowsの既存フィクスチャーを使い `examples/sdk/tools-editing/check_native_switch.py` の4実行が通過した。両SDKの判定が一致し、Undoで元のサンプルと状態バイト列が復元された。別インスタンスは保存したスイッチの無音と、選択肢の200%ゲインを再現した。全31件のコードブロックは原文と一致し、ガイド全体の未登録翻訳は117件。次はブロック内オートメーションと保存済みレーンの手順を参照試験と照合する。独立DAW、AU、AAXは未検証。正式リリースは保留。 [真偽値と選択肢の試験](read/ja/examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

## OSTFPに保存した実プラグイン状態の復元を照合する

developの69cc2739から、VST3とCLAPの保存状態の復元、VST3だけの差し替え、保存競合後のUndo、別のToolによるビュー更新を4言語で再生成した。Windowsの参照試験では、両SDKが同じ差し替えZIPを生成し、新規インスタンスでVST3は62.5%、CLAPは25%に復元された。スコアとWAVのバイト列は保持された。SQLiteのロールバックジャーナルとWALでUndo後の改訂3と競合後の改訂6のZIPが一致し、別のToolに届く8段階のProject Syncも実VST3で照合した。編集ガイドの未登録翻訳は216件から192件に減った。独立DAWでの試験は未実施。正式リリースは保留。 [状態の復元と差し替え](read/ja/examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

## CLAPとVST3の値・メタデータ通知を照合する

developの66c7650eから、CLAPの値とメタデータの通知、VST3の名前変更通知、デバイスごとのカタログ照会を4言語で再生成した。WindowsでVST3のメタデータ試験モジュールを現行ソースからビルドし、両形式の4試験が通過した。値だけを復元すると両改訂は変わらず、現在値の前提がずれた提案は拒否される。名前が変わると通知元デバイスのカタログ改訂だけが進み、他方の提案は引き続き適用できる。読み取り失敗後の再試行と購読切り替えも照合した。編集ガイドの未登録翻訳は267件から216件に減った。独立DAWでの試験は未実施。正式リリースは保留。 [値とメタデータの通知試験](read/ja/examples/sdk/tools-editing/README.md#clap-value-rescan)

## 最初のパラメーター編集とVST3・CLAPの共通クライアントを照合する

developの2fcf7e69から、最初のパラメーター編集とVST3・CLAP共通クライアントの手順を4言語で再生成した。JavaScriptとPythonで共通の19工程を照合した。WindowsのVST3単体では25.5%を新しいインスタンスで復元し、両形式では37.5%から25%への適用と37.5%へのUndo、カタログ改訂後の古いUndoの拒否、読み取り中に切断したクライアントの拒否、Project Syncの公開保留からの復旧を確認した。編集ガイドの未登録翻訳は327件から267件に減った。独立DAWでの試験は未実施。正式リリースは保留。 [最初の編集](read/ja/examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit) · [1つのクライアントで両形式を操作](read/ja/examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 型付きカタログと提案の事前照合を再検証する

developの0c7e8a39から、VST3の同期ビューの再生、型付きパラメーターカタログ、適用前の提案照合を4言語で再生成した。古い件数を、試験コードと一致する即時23件・ブロック内オートメーション26件に修正した。Windowsで両SDKの共通試験とVST3・CLAPの実機フィクスチャー試験が通過し、適用前・適用後・Undo後の値、呼び出し元ごとの適用結果、失効した権限の拒否、8段階の同期ビューを照合した。編集ガイドの未登録翻訳は405件から327件に減った。前回の配布試験はWindows・macOSが通過し、Ubuntuは翻訳カタログで停止した。独立DAWでの試験は未実施。正式リリースは保留。 [型付き提案の試験手順](read/ja/examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## 第三者DAW用の検証コマンドを参照ホストで試す

developのa52fbec8から、アダプターに渡す3つのパス、編集の5つの結果、Undo履歴と保存ファイルの記録方法を4言語でそろえた。Node.js参照ホストをアダプターとして起動するコマンドを追加し、WindowsのVST3で各結果6ケース、計30ケースが通過した。レポートに参照ホストであることが記録され、Undoの件数と保存・再読込ファイルが結果に対応することを照合した。Project Syncの検証器も試験用アダプターで4件が通過した。編集ガイドの未登録翻訳は他の節に405件残る。独立DAWでの試験は未実施。正式リリースは保留。 [参照ホストを使った確認手順](read/ja/examples/sdk/tools-editing/README.md#check-the-adapter-command-with-the-reference-host)

## WALの保存再試行と同じ操作IDの競合を確認する

developのcd8d579aから、WALでの再試行、保存済みベロシティー編集の再オープン、同じ操作IDの保存競合の手順を4言語で再生成した。Windowsで音声付きOSTFPのVST3参照試験を実行し、ロールバック後の再試行、別プロセスの先行保存による古い再試行の拒否、Undo・RedoによるZIPの完全復元を確認した。同じ操作ID・基準改訂・OSTFPを使った要求は1回だけ書き込み、異なるOSTFPを同じ操作IDで同時に要求すると1件だけが確定する。記録は確定したZIPと一致した。編集ガイドの未登録翻訳は459件から405件に減った。前回の配布試験はWindowsとmacOSで完了し、Ubuntuは翻訳カタログで停止した。独立DAWでの試験は未実施。正式リリースは保留。 [WALの再試行と操作ID](read/ja/examples/sdk/tools-editing/README.md#recover-a-wal-save-after-rollback-and-retry)

## WALの通知順序とProject Syncの権限切り替えを説明する

developのb0302caaから、Undo通知がRedoより遅れて届く場合、保留中のノート読み取りを音高だけの購読に替える場合、開き直した後に新しい権限で曲名を編集する場合の手順を4言語で再生成した。前回のWindows実VST3と両SDKの試験記録に照らし、改訂ごとに各Toolが1回だけ更新されること、失効した権限や適用済み提案の再送では追加の読み取りや保存が発生しないことを確認した。保存競合後に開き直して編集してもWAVは保たれる。編集ガイドの未登録翻訳は495件から459件に減った。独立DAWでの試験は未実施。正式リリースは保留。 [WALの通知順序](read/ja/examples/sdk/tools-editing/README.md#refresh-wal-views-after-delayed-notifications) · [購読権限を変更した後の編集](read/ja/examples/sdk/tools-editing/README.md#apply-an-edit-after-changing-project-sync-grants)

## 保存応答の回収とSQLiteの読み取りを照合する

developの1cebf608から、操作IDでSaveの確定記録を回収する手順と、ロールバックジャーナルとWALそれぞれの読み取り試験を4言語で再生成した。WindowsのVST3参照試験で、応答の喪失後に読み取りだけで保存結果を回収できること、書き込み前に中断した操作に確定記録がないこと、同じZIPを別の操作IDで保存しても元の操作は確定しないことを確認した。WALでは既存の読み取りが旧版を保持し、新規接続は更新後のOSTFPと確定記録を読めた。確定記録の追加に失敗した場合のロールバック、再試行、Undo・Redoによるバイト単位の復元も通過した。編集ガイドの未登録翻訳は528件から495件に減った。独立DAWでの試験は未実施。正式リリースは保留。 [操作IDからの回収](read/ja/examples/sdk/tools-editing/README.md#recover-a-lost-save-response-by-operation-id) · [SQLiteの読み取り試験](read/ja/examples/sdk/tools-editing/README.md#verify-sqlite-save-and-read-isolation)

## VST3のUndo後の通知と別プロセスからの再読込を確認する

developの758197d4から、遅延通知とUndoの再試行、ベロシティー編集の分岐、別プロセスで開き直す手順を4言語で再生成した。Windowsで音声付きOSTFPのVST3試験とPython・JavaScriptの相互読込を再実行した。改訂14を待つToolによる改訂13の拒否、ビュー不足時のUndo・Redoの再試行、開き直した後の購読とWAVの保持、別ホストが先に保存した場合の古い保存改訂の拒否を確認した。全30個のコード例は原文に一致し、編集ガイドの未登録翻訳は585件から528件に減った。独立DAWでの試験は未実施。正式リリースは保留。 [遅延通知とUndo](read/ja/examples/sdk/tools-editing/README.md#handle-delayed-notifications-and-retry-undo) · [別プロセスで再オープン](read/ja/examples/sdk/tools-editing/README.md#open-the-saved-velocity-edit-in-a-new-process)

## 実VST3で保存・再読込・購読権限を照合する

developのe54a18f9から、WindowsのVST3同期プローブと試験モジュールを現行ソースからビルドした。単体OSTFと音声付きOSTFPを実行し、JavaScriptとPythonの両方で保存データ、UndoによるZIPの復元、WAVと参照の保持、別プロセスでの再オープン、旧購読の通知と提案の拒否を確認した。最初の保存・再読込・権限検証の手順を4言語で再生成し、各言語の仕様ガイドにリンク先を補った。編集ガイドの未登録翻訳は639件から585件に減り、新しい参照リンク12件がすべて解決した。閲覧版全体では別ページの構造指摘230件が残る。前回のGitHub配布試験ではWindowsとmacOSが通過し、Ubuntuは翻訳カタログで停止した。独立DAWでの試験は未実施。正式リリースは保留。 [Windowsの同期検証手順](read/ja/examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

## スコア編集の両SDK比較と背景和声の同期を確認する

developのf1e96e3bから、単体OSTFとOSTFPのベロシティー変更・ノート分割・スケール追加を参照ホストで再実行した。標準入出力は40組80結果、WindowsのVST3共通提案インターフェースは30組60結果が通過した。背景和声の例では両SDKがノート選択 `lite.note.2.1` を維持し、改訂2で `sync.scale` を読んでUndo後の改訂3で元の和声を復元した。4言語の編集ガイドに改訂ごとの表を追加し、比較・背景和声・Windowsの試験手順を翻訳不足なしで再生成した。編集ガイドの他の節には未登録翻訳639件、閲覧版全体には別ページの構造指摘230件が残る。独立DAWでの試験は未実施。正式リリースは保留。 [スコア編集と背景和声の手順](read/ja/examples/sdk/tools-editing/README.md#compare-score-edits)

## VST3の保存編集提案とProject Syncを一度に検証する

developの710ca34bから、VST3から保存編集の提案を受け取る手順と、保存確定後のProject Sync通知を4言語で再生成した。各表の改訂、ゲイン、監視側の値、通知を照合し、両方を一度に確認するWindowsコマンドを追加した。参照ホストで実行し、Undo後にZIPが以前と同一でも古い提案が拒否されること、先に確定したCLAPの値と音声が残ること、実VST3 Toolが許可範囲内のビューを再生することを確認した。編集ガイドの未登録翻訳は732件から639件に減り、閲覧版全体には別ページの構造指摘230件が残る。独立DAWでの試験は未実施。正式リリースは保留。 [保存編集と同期の手順](read/ja/examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

## 保存済みオートメーション点の変更・挿入・削除を4言語で照合する

developのeb04c623から、保存済みの点の変更・挿入・削除、提案、Undo後の同期を4言語で再生成した。検証では通常のVST3ゲイン試験モジュールがオートメーションのセッションを拒否したため、`OSTF_VST3_AUTOMATION_FIXTURE` を有効にして現行ソースからビルドし直した。この準備条件をガイドに明記した。WindowsでVST3・CLAPの実音声とZIPの復元、挿入時の13段階、競合した削除後の再提案、実VST3の提案・同期経路を照合した。編集ガイドの未登録翻訳は840件から732件に減り、全体の構造検証には別ページの230件が残る。GitHubの配布試験47545902566はWindows・macOSで完了し、Ubuntuは翻訳カタログの確認で停止した。独立DAWでの試験は未実施。正式リリースは保留。 [保存済みオートメーションの実行例](read/ja/examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

## 型付きパラメーターの保存・Undoと再読込の手順を再生成する

developの99aa1b89から、保存競合、確定応答の回収、VST3とCLAPを同じOSTFPに保存する手順、外部保存の再読込と失敗処理を4言語で再生成した。対象3節で訳文の不足がなく、見出しへの既存リンクと全28個のコード例を維持している。再生成時に原文と同じ見出しIDが直前にある場合は重複させない。編集ガイドを対象にした未登録翻訳は900件から840件に減った。閲覧版全体は別ページの230件が残る。GitHubの配布試験47545583394はmacOS・Windowsで通過し、Ubuntuは翻訳カタログ確認で停止した。独立DAWでの試験は未実施で、正式リリースは保留。 [保存・Undoの手順](read/ja/examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 外部DAWの同期記録の書き方を翻訳データに登録する

developのb1999626から、外部DAWでのProject Sync検証手順とWindowsでのVST3準備手順を `tools/reader_text.json` に登録した。通知・購読・改訂・編集結果のJSONフィールドを原文どおりに保ち、4言語で再生成した対象部分が掲載内容と一致することと、全28個のコードブロックを照合した。編集ガイドの未登録翻訳は1008件から900件に減った。全閲覧版の構造検証には別ページの230件が残る。独立DAWでの実行と正式リリースは保留。 [同期手順と記録項目](read/ja/examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## OSTF Toolsの保存と外部DAWの同期手順を4言語でそろえる

developの1a774631から、4言語のOSTF Tools編集ガイドに、型付きパラメーターの保存・Undoと、外部DAWでProject Syncを確かめる9段階の手順を補った。Windowsで現行ソースからVST3の試験用ローダーとフィクスチャーをビルドし、VST3・CLAPそれぞれ17段階でPythonとJavaScriptの記録が一致した。2台の再読込と競合、UndoによるZIPの復元も確認した。外部DAW用の検証器は試験用アダプターで4件が通過し、独立DAWでの接続試験は未実施。閲覧版の構造検証は別ページの230件が残る。前回のGitHub配布試験ではUbuntuとmacOSで隔離パッケージとスキーマを検証でき、macOSとWindowsの配布ジョブは完了した。Ubuntuは翻訳カタログの不足17023件で停止した。編集ガイドに絞った集計では、日本語・スペイン語・簡体字中国語に各336件の未登録項目がある。正式リリースは保留。 [4言語の編集ガイド](read/ja/examples/sdk/tools-editing/README.md#saved-typed-parameter) · [前回の配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47544920129)

## 配布SDKの6/8拍子試験とPortable DSPガイドをそろえる

developの64b2d1b4で、GitHub Actionsの独立Portable DSPとCLAPの試験が通過した。Ubuntu・macOS・WindowsのSDK配布ジョブは、隔離した利用側のディレクトリに6/8拍子のスコア2件がなく、既存の作曲試験で停止した。ステージング処理に2件を加え、Windowsで新しくビルドしたnpmパッケージとwheelを使って、作曲サンプルの試験7件が通過した。4言語のPortable DSPガイドにはノートゲインの例と、ハイパスのC・Python・WAV・MCPの実行例、測定表、OSTFPとの連携図を補った。4言語ともコードブロックの順序と内容が原文に一致し、WindowsでハイパスWAVの3試験が通過した。閲覧版全体の構造検証には別ページの234件が残る。正式リリースは保留。 [Ubuntuの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47544105724/job/145748722760) · [Portable DSPガイド](read/ja/sdk/portable-dsp/README.md#streaming-dc-block)

## Ubuntuで24ビットWAVの取り込みを照合し、配布検証の停止箇所を修正する

developの3ea4320cを対象にしたUbuntu 24.04のGitHub Actionsで、GNU C++ 13.3.0を使い、ソース配布物から独立WAVツールをビルドした。利用側のCTestは14件すべて通過し、拡張PCM24と32ビット格納PCM24のCLIケースを含む。MCPの標準入出力試験も通過。別ジョブで確認したWindowsのCLAPホストのビルドエラーと、Python・C++ APIリファレンスの古いサンプル行番号を修正した。ローカルMSVCのC++17コンパイル、CLAPホスト試験4件と128イベントの音量処理、Python 3.13.9でのAPIリファレンス再照合が通過。翻訳カタログの全体検証はローカルで不足項目を報告しており、次はCIを確認したうえでファイル別の不足件数から対象を選ぶ。正式リリースは保留。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47543538585/job/145746952747)

## 32ビット幅に格納された24ビットPCMを取り込む

developのc9e6b453から、独立WAVツールで有効24ビット・格納32ビットの拡張WAVを解析し、指定区間を3バイトPCM24に変換できる。Windows CLIで通常のPCM24と同じ解析値、符号付き端点、モノラルの奇数バイト、複数ブロックのステレオ、空区間を照合。読み取ったサンプルの下位バイトが非ゼロなら拒否し、途中の失敗でも出力を残さない。MCPで `sourceContainerBits` と `sampleBits` の両方、および出力の全バイトを検証。次は独立WAVツールのクロスプラットフォーム検証へ同じ入出力ケースを通す。正式リリースは保留。 [対応条件と取り込みの手順](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

## WAVE_FORMAT_EXTENSIBLEのPCMを読み取る

developのcab41422から、独立WAVツールが有効ビット数と格納幅が同じPCM16・PCM24の拡張ヘッダーに対応する。対象は中央モノラルと前方左右ステレオ。Windows CLIで各ビット深度とチャンネル数の組み合わせの解析、等倍書き出し、区間抽出を照合し、非PCM、別配置、格納幅と有効ビットの違い、不正な拡張長を拒否した。MCPのPCM24処理を拡張ヘッダーの入力で確認。出力は従来のPCMヘッダー。次は32ビット格納の有効24ビットPCMを取り込む場合のサンプル配置と書き出し方針を検討する。正式リリースは保留。 [対応条件](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

## 24ビットWAVのDCオフセットを除去する

developの275e9e49から、独立WAVツールがPCM24のチャンネルごとの平均を分数として保持して差し引く。Windows CLIで正負の中間値、両端点のクリップ、奇数バイトのモノラル、複数ブロックのステレオ、空入力、既存出力の保護を確認。MCPで補正後の平均が0になる入力を実行し、出力と実測値がCLIと一致した。次はWAVE_FORMAT_EXTENSIBLEのPCM入力を調べ、コンテナ幅と有効ビット数を区別できる読み取り条件を定める。正式リリースは保留。 [DCオフセット補正](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

## 24ビットWAVの極性を反転して飽和数を報告する

developの3ccae5b1から、独立WAVツールがPCM24の全チャンネルまたは指定した片側の極性を反転する。Windows CLIで負側端点の飽和と件数、未選択チャンネルの保持、複数ブロック、飽和しない2回反転、空入力を照合した。MCPで右だけ反転し、モノラル変換後に飽和由来の1刻みの残差と通常サンプルの相殺を確認した。次はPCM24のDCオフセット除去で有理数の平均、丸め、飽和を検証する。正式リリースは保留。 [極性反転の手順](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

## 24ビットの左右を平均してモノラルにする

developの4ddbb716から、独立WAVツールのモノラル変換がPCM24のビット深度を維持する。Windows CLIで左右の相殺、正負の中間値、フルスケール、空入力、処理ブロック境界とモノラル入力の拒否を確認した。MCPで3フレームの出力と実測ピークを照合し、既存試験も通過。次はPCM24の極性反転を実装し、片側だけの反転と負側端点の飽和を検証する。正式リリースは保留。 [モノラル変換の手順](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

## 24ビットWAVの前後をトリムして元の位置を記録する

developのc161949aから、独立WAVツールでPCM24の前後をトリムし、元ファイルでの開始位置と総フレーム数を返せる。Windows CLIでしきい値と同じ±1のフレームの除外、モノラルの奇数長、ステレオのブロック境界、区間内の無音、無音・空入力を照合。MCPで切り出し前の開始フレーム1を記録し、ビット深度を保ったまま後続フェードに渡せることを確認した。次は左右を平均するモノラル変換をPCM24に対応させ、半端値の丸めと左右相殺を照合する。正式リリースは保留。 [トリムの手順](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

## 24ビットWAVにフェードをかける

developの8e012b8cから、独立WAVツールの線形フェードがPCM24のビット深度を保つ。Windows CLIで奇数長のモノラル、空入力、フェードなしのバイト一致、8,194フレームのステレオを検証した。ステレオは入出の両方が処理ブロックをまたぎ、全サンプルを別の計算結果と照合した。MCPで実測ピーク、スキーマとCLI出力の全バイト一致を確認。次はPCM24の先頭・末尾トリムを追加し、元ファイル上の位置が後続フェードに引き継げることを確認する。正式リリースは保留。 [フェードの手順](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

## 24ビットWAVのピークを指定値にそろえる

developのde68e80fから、独立WAVツールでPCM24のビット深度を保ったまま指定ピークへ正規化できる。Windows CLIで正側の上限と負側のフルスケール、無音・空入力、ピークが処理ブロックをまたぐステレオを検証した。MCPで実測ピークとクリップ数を確認し、CLI出力のWAVと全バイト一致した。次は同じPCM24書き出し経路をフェードに接続し、区間の開始・終了とブロック境界を確認する。正式リリースは保留。 [正規化の手順](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

## 24ビットWAVのゲインを調整する

developのc207b509から、独立WAVツールがPCM24のビット深度を保って固定ゲインを適用する。Windows CLIで等倍のバイト一致、半分にしたときの正負の丸め、2倍時の3サンプルのクリップ、ミュート、最大float32ゲイン、複数ブロックのステレオを検証した。MCPではCLIと結果・WAVの全バイトが一致し、PCM16を含む既存試験も通過。次はPCM24の目標ピークを指定する正規化を同じゲイン処理に接続する。正式リリースは保留。 [ゲイン処理の手順](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

## 24ビットステレオWAVを左右に分けて再結合する

developの0eb0bac0から、独立WAVツールのチャンネル選択とステレオ結合が3バイトPCM24に対応。Windows CLIでは4,103フレームと空入力、MCPでは奇数長の3フレームで、左右を分離して再結合すると元WAVと全バイト一致した。CLIで出力バイトレート上限とビット深度の混在を検査し、既存のPCM16解析・加工もCLIとMCPで回帰確認した。次はゲイン処理でPCM24幅を維持するため、丸めと飽和および処理結果の報告範囲を確認する。正式リリースは保留。 [左右の分離と結合](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

## 24ビットWAVをサンプル値を保って連結する

developのb8c58313から、独立WAVツールが同じ形式のPCM24同士を再生順に連結する。Windows CLIでモノラルの奇数・偶数バイト、複数ブロックのステレオ、空入力を確認し、連結後の2区間を切り出して両入力と全バイト一致した。ビット深度が異なる入力はどちらの順でも出力前に拒否した。MCPで出力スキーマとバイト列を照合。次は左右チャンネルの分離と結合をPCM24で検証する。正式リリースは保留。 [WAV連結の手順](../sdk/portable-dsp/README.md#append-one-wav-after-another)

## 24ビットWAVの前後に無音を追加する

developのea1a79e0から、独立WAVツールでPCM24の前後に任意の長さの無音を追加できる。Windows CLIで奇数長のモノラル、複数ブロックの無音を含むステレオ、空入力、追加0フレームを照合し、再抽出で元のWAVを復元した。データだけが上限内でRIFFのパディングを含めると超える要求も拒否した。MCPで無音付き出力と再抽出のバイト列を確認し、CLI・MCPの回帰試験も通過。次は同じサンプル幅のPCM24を連結し、両入力の各区間が元ファイルと一致することを検証する。正式リリースは保留。 [無音追加の手順](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

## 24ビットWAVを逆再生用に書き出す

developのe866b1d8から、独立WAVツールでPCM24の再生フレームを逆順にできる。Windows CLIでモノラル3フレーム、ステレオ8,201フレーム、空入力の書き出しを独立したWAVと照合し、2回の反転で元のバイト列に戻ることを確認した。MCPでは3フレームの往復と出力スキーマを検証。CLIとMCPの既存試験も通過。次はPCM24の前後に無音を挿入できるよう、フレーム幅とRIFFサイズ上限にパディングを反映する。正式リリースは保留。 [逆再生用の書き出し手順](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

## 24ビットWAVの指定区間を切り出す

developの547da118から、独立WAVツールの区間抽出が1サンプル3バイトのPCM24に対応。CLI・ローカルJSON・MCPでサンプル値、ビット深度、サンプルレート、チャンネル順を保持する。WindowsのCLI試験でモノラルの奇数バイト、空区間、複数ブロックにまたがるステレオ、範囲外、既存ファイルの保護を検証。MCPでは出力スキーマとCLIとのWAV全バイト一致を確認。既存のPCM16試験も通過。次は同じ出力ヘッダーを使い、フレーム順の反転でPCM24の境界とパディングを検証する。正式リリースは保留。 [区間抽出の手順](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

## 独立WAVツールで24ビットPCMを解析する

developの914d31dbから、モノラル・ステレオの3バイト整数PCMをCLI、ローカルJSON、MCPで解析できる。ピーク、RMS、DCオフセット、クレストファクター、ステレオとMid/Sideの各測定はフルスケールを8,388,608として報告する。Windowsで奇数バイトのモノラルデータ、4,096フレームをまたぐ読み取り、左右1刻みの差、PCM16とのDCオフセット比較、PCM24への出力操作の拒否を検証した。PCM16の既存試験も通過。次はWAV区間の抜き出しでPCM24のバイト列を保持するため、出力ヘッダーと奇数バイトのパディングをレビューする。正式リリースは保留。 [解析の手順](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

## 通知待ちでも適用済みの結果を再取得する

developの9fc65854から、Project Syncの更新通知が保留中でも、認可済みクライアントは同一要求の確定結果を `sync: pending` 付きで再取得できる。WindowsのVST3・CLAP参照試験で、二重書き込みなし、同じIDで内容が異なる再送の拒否、旧接続からの再取得拒否、新規編集・Undoの保留、通知回復後の結果を照合した。OSTFP、SQLite、Project Syncの回帰も通過。次は独立Portable DSPのWAV解析でPCM24の読み取りと正規化を確認する。外部トランスポートは未検証。正式リリースは保留。 [再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## プラグインの読み取り中に切断された操作を止める

developの668784a3から、共通の参照ホストがプラグイン状態の取得後に接続と権限を再確認する。WindowsのVST3とCLAPで読み取り直後の切断を再現し、カタログ、変更の確認・確定、結果の再取得、Undoを拒否した。拒否時のネイティブ状態とプロジェクト改訂、ホストのUndoを照合した。既存のOSTFP、SQLite、Project Sync試験も通過。次は共通操作入口から確定結果を取得するときに同期通知の保留と適用結果を区別する経路を確認する。独立DAWとリモート接続は未検証。正式リリースは保留。 [再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 処理前後のクレストファクターを比較する

developのdf4faf1aから、同じ範囲・ウィンドウのクレストファクターを比較できる。実ファイルで半分のゲインは比を維持し、2倍のゲインで1サンプルがクリップすると約1.8974から1.7888へ下がった。片方が無音の差分はnull。CLIとローカルJSONの結果は一致し、MCPのスキーマ検証を含む既存試験も通過。次は独立WAV読込のPCM24対応範囲を調べる。正式リリースは保留。 [比較手順](../sdk/portable-dsp/README.md#compare-crest-factor-before-and-after-processing)

## 独立Portable DSPでWAVのクレストファクターを測る

developのd921f7f7から、PCM16 WAVのチャンネルごとのピークとRMSの比を、選択範囲と区間ごとに取得できる。5フレームのステレオで左√5、右√(5/2)を確認。無音、空範囲、短い最終区間を照合し、CLIとMCPのJSONが一致した。既存のCLI・ローカルJSON・MCP試験も通過。次は処理前後の同じ区間で比の変化を取得する。正式リリースは保留。 [Portable DSPの解析ガイド](../sdk/portable-dsp/README.md#measure-per-channel-crest-factor)

## カタログ差分の読込失敗から再取得する

developの5088a122から、実VST3・CLAPのうち先に変更を読めた側と、後から読込に失敗した側を組み合わせた。unavailableは途中の結果を返さず、再取得で未取得の更新を1回だけ返した。2つ目の読込中に購読を切り替えると、読込の成否にかかわらずclosedを返した。両形式のOSTFP・SQLite・Undo・Project Syncの回帰試験が通過。次は独立Portable DSPのWAV解析でピークとRMSからクレストファクターを計測する。正式リリースは保留。 [再現手順](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

## 閲覧権限のあるカタログだけ差分を取得する

developの918873a2から、参照ホストの購読クライアントがカタログ差分を照会できる。VST3とCLAPの名称変更を、Project Syncの改訂を進めず検知した。権限外の項目は返さず、同じ更新の再取得、購読の置き換え、再接続、閲覧対象の削除、切断を両方向で検証した。両形式のOSTFP・SQLite・Project Syncの回帰試験も通過。次は差分取得中の読込失敗や購読失効と、その後の再取得を検証する。正式リリースは保留。 [差分照会の再現手順](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

## 1つのプロジェクトで各デバイスのカタログ改訂を独立に扱う

developのce5457caから、専用のVST3とCLAPを同時に開き、どちらから通知した場合も発行元だけカタログが更新されることを確認した。発行元の旧案は拒否され、もう片方のプレビュー済みの案は適用できた。編集確定後は共通のプロジェクト改訂が進み、古い案を拒否した。Undoで両デバイスの状態バイト列を復元し、別々のカタログ改訂を維持した。OSTFP・SQLite・Project Syncの既存試験も通過。次はプロジェクト改訂と独立に、権限内のカタログ更新をクライアントから検知できるようにする。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

## VST3のパラメーター名変更を共通カタログへ反映する

developの2cf5de8eから、専用のVST3試験モジュールが状態復元時にkParamTitlesChangedを通知する。ホストはRecalled gainを読み直し、値とプロジェクト改訂を維持したままカタログ改訂を1つ進めた。古い案を拒否し、新しい編集のUndoで状態バイト列を復元した。CLAPの同じ再現試験、通常VST3の音声、両形式のOSTFP・SQLite・Project Syncが通過。次は同じプロジェクトの2デバイスで、片方の通知がもう片方のカタログ改訂に波及しないことを確認する。正式リリースは保留。 [VST3の再現手順](../examples/sdk/tools-editing/README.md#vst3-metadata-rescan)

## CLAPのメタデータ通知でカタログ改訂を進める

developのe37949f5から、専用のCLAP試験プラグインが状態復元で表示名をGainからRecalled gainへ変更し、メタデータと値の通知を同時に返す。参照ホストは改訂を1つ進め、変わった名前を両SDKで照合した。ゲインとプロジェクト改訂は維持し、旧案を拒否した。再度の値通知ではカタログ改訂を維持し、新しい編集とUndoで元の状態バイト列を確認した。CLAPの試験11件とVST3・CLAPの保存・同期の回帰試験が通過。次はVST3のタイトル変更通知も同じカタログ経路に接続する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#clap-metadata-rescan)

## CLAPの状態復元で実機の値更新通知を受け取る

developの560c7e79から、CLAPの試験ホストが実機の値更新通知回数を参照クライアントに返す。有効な復元でCLAP_PARAM_RESCAN_VALUESを1回ずつ受け、壊れた状態では通知も書き込みもなかった。25%への復元後、カタログとプロジェクトの改訂を維持し、古い提案を拒否して新しい50%の編集を適用した。Undoは25%の状態バイト列を復元した。CLAP 10件とVST3・CLAPの保存、SQLite、Project Syncが通過。次はメタデータ変更の通知とカタログ改訂を同じ経路で検証する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#clap-value-rescan)

## ローカルHarmonyワーカーへ固定拍子を渡す

developのf933dbf3から、両SDKのローカルワーカー例で明示的に通信形式2を選べるようにした。同じ2880 tickの3/4と6/8を別ワーカーが区別して進行を選ぶことを確認。旧応答の版、拍子と小節長の不一致を拒否した。同梱ワーカーでは新旧の通信形式で6/8のCoreのハッシュが一致し、既存の通信形式1を含む7件の試験が通過した。次はCLAP実機からのカタログ更新通知を参照ホストで確認する。正式リリースは保留。 [ローカルワーカー例](MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

## Harmony Providerへ固定拍子を渡す

developのaec96133から、両SDKがHarmonyGenerationContextのmeterに固定拍子を渡すようにした。小節長が同じ3/4と6/8を区別できる。拍子を省略した旧候補は元スコアと再照合して適用でき、異なる拍子を指定した候補は拒否した。JavaScript 145件、Python 116件、既存のローカルワーカー例5件が通過した。固定6/8の4小節を再生成すると、両SDKのCoreは従来の5622バイトと完全一致した。次はローカルワーカーにも明示的に拍子を渡せる経路を追加する。正式リリースは保留。 [APIリファレンス](read/ja/sdk/API_REFERENCE.md)

## 固定6/8の4小節をコード生成から試聴までつなぐ

developの4a5ecddcから、既存の両SDKの作曲例に固定6/8のテンプレートを接続した。シード4のC・Dm・F・Cは各1440 Source Tick。リード8音・ベース8音・ドラム32打を含む5622バイトのCoreが両SDKで一致し、Validatorの診断は0件。独立Portable DSPで96イベントを48 kHzのステレオ288000フレームに変換し、257・4096フレームのWAVが全バイト一致した。生成・作曲7件、試聴6件の試験が通過。次は同じ長さの3/4と6/8をHarmony Providerが区別できるように拍子を受け渡す。正式リリースは保留。 [図と試聴手順](MUSIC_GENERATION_ENGINE.ja.md)

## 固定6/8の2小節を独立Portable DSPで試聴する

developのe6b1798fから、両SDKの2小節生成例と試聴例が固定6/8に対応した。リード4音・ベース4音・ドラム16打を持つ3397バイトのCoreが一致し、両Validatorの診断は0件。48 kHzで144000フレームのステレオWAVを独立C ABIで生成し、257・4096フレームの処理単位で全バイト一致した。生成例6件、試聴例5件の試験が通過。次は4小節のcompose-offlineでコード生成から固定6/8の試聴まで接続する。正式リリースは保留。 [生成と試聴のガイド](MUSIC_GENERATION_ENGINE.ja.md)

## カタログ更新後に旧Undoの実機書き込みを止める

developの9884d42eから、WindowsのVST3・CLAPが62.5%のゲインを確定したあとで、試験用の割り当てを変更した。旧Undoはcatalog-changedを返し、実機の状態とプロジェクトの改訂を維持した。最新カタログによる12.5%の編集は実行でき、そのUndoで62.5%時点の状態バイト列を完全に復元した。OSTFP・SQLite・Project Syncの既存試験も通過。次は固定6/8の2小節Phraseを両SDKで作り、独立Portable DSPで試聴する。正式リリースは保留。 [参照試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## カタログ更新後の古いゲイン編集案を止める

developのec01949eから、VST3・CLAPの試験用アダプターで、プレビュー後とホスト検証後のカタログ更新を再現した。古い改訂はcatalog-changed、許可済みカタログから消えたIDはdeniedを返した。どちらも実機の状態・プロジェクトの改訂・Undoを維持し、同じ要求IDで新しい案を適用してUndoできた。実機音声、OSTFP、SQLiteとProject Syncの8工程が通過。次は適用後にカタログが変わった場合、古いUndoと新しい編集を照合する。正式リリースは保留。 [参照試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 意味IDが同じ複数デバイスから操作先を選ぶ

developの670dafc6から、VST3とCLAPの両方で同じ意味IDのゲインが見つかると、対象を指定するまで参照クライアントが編集案を作らないことを確認した。両デバイスの状態バイト列とプロジェクト改訂1を保持。読取専用と、対象デバイスへの権限がない接続からも提案は作らなかった。対象指定後の実機編集、Undo、OSTFP、SQLite、Project Syncの既存試験が通過した。次は対象選択後にカタログ改訂が変わった場合の再照会と拒否を検証する。正式リリースは保留。 [参照試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## VST3とCLAPのゲインを意味IDで見つける

developの9eb0cbe8から、両形式の参照ホストが試験用の線形ゲインを説明・意味ID・来歴付きで公開する。クライアントは許可済みカタログで意味と単位を照合し、その項目IDで提案する。WindowsのVST3 ID 17、CLAP ID 0で同じ要求、25%の音声、読み戻しとUndoを確認した。JavaScript・Pythonのカタログ判定、OSTFP保存・復元、SQLiteとProject Syncの既存試験も通過。共通語彙、外部接続、独立DAW、AUとAAXは未検証。次は同じ意味IDの候補が複数あるときに、対象を選ぶまで書き込まないことを検証する。正式リリースは保留。 [参照試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 固定6/8のBassとPhraseを生成する

developの733912f9から、Bassがルート音と第5音を付点四分音符で1音ずつ生成するようにした。480 PPQの例で開始はSource Tick 1440・2160、長さは各720 tick。独自Providerへの6/8の拍情報、他トラックの保持、メロディー2音・ベース2音・ドラム8打を組み合わせたPhraseの再読込を確認した。両SDKのCoreはバイト単位で一致し、Validatorの診断は各0件。JavaScript 145件とPython 116件が通過。正式リリースは保留。次はマルチプラグイン設計に沿って、参照ホストの形式共通の操作境界を検証する。 [生成ガイド](MUSIC_GENERATION_ENGINE.ja.md) · [OSTF Toolsの設計](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

## 固定6/8のメロディーを付点四分音符2つで生成する

developの6cb56992から、固定6/8の空クリップにルート音と第5音を1拍ずつ置けるようにした。960 PPQの例はSource Tick 2880・4320に始まり、各1440 tick続く。両SDKが独自Providerに6/8と2拍分の間隔を渡し、980バイトのCoreが一致した。スコアのみのOSTFPを開き直しても同じCoreが得られ、両Validatorの診断は0件。奇数PPQ、保護範囲、不正な音数や拍間隔を拒否した。次は固定6/8のBassを同じクロックで検証する。正式リリースは保留。 [Melody API](read/ja/sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

## CLAP音源で1ブロックに128件の音量変更を処理する

developの45804d58から、独立DSPと8音のCLAP音源に同じ音量イベントを渡し、48 kHz・256フレームの連続128ブロックで出力が一致することを確認した。Windowsの参照ホストで3回測り、各経路1回あたり2万コールバックを記録した。CLAPの中央値は30.4〜31.8 µs、P99は108.7〜157.2 µs。5.33 msを超えた回数は4・4・1回だった。既存のピッチベンド測定とCLAP全10試験も通過。次はオフラインMelody Generatorで固定6/8を扱う。正式リリースは保留。 [測定条件と再現方法](../sdk/portable-dsp/README.md#measure-polyphonic-clap-note-volume)

## 独立CLAP音源で発音中のノートの音量を変える

developのea4a1c59から、単音・8音のCLAP参照音源で、MIDIのチャンネルとキーを明示したノート音量イベントを既存の `note_gain` に接続した。ベロシティーから求めたゲインに0.5倍・2倍・0.5倍を順に適用し、別チャンネルの同じキーは音量を維持した。128フレーム一括と64フレームずつの出力が、独立DSPとサンプル単位で一致した。不正値を含むブロックでは出力と発音状態を保持した。Windowsの10件のCLAP試験が通過。次は多数のノート音量イベントを渡す場合の処理時間と出力を測る。正式リリースは保留。 [実機試験](../sdk/portable-dsp/README.md#clap-sine-note-volume)

## 実機を元に戻せないときは旧セッションを終了する

developのe2985587から、2つ目の復元に失敗し、1つ目も元に戻せない状況をVST3・CLAPと同一VST3 2個で再現した。同期通知を発行せず、旧購読だけでなくローカルの参照・編集・確定結果の取得を失効させた。保存改訂14のZIPはそのまま保持し、開き直して両方の状態を復元した。新規セッションで改訂15に編集を保存し、16のUndoで元のZIPを復元した。次は独立Portable DSPのCLAP音源でノート単位の音量表現を検証する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

## 再読込中に確定した新しい保存を保持する

developのa32da9d8から、保存改訂10を復元中に別のNodeプロセスが改訂11を確定する競合を実機で再現した。VST3・CLAP構成とVST3 2個の両方で、ライブ状態を復元前に戻し、改訂11のZIPと以前の同期ビューを保持した。開き直したセッションは改訂11から始め、改訂12の編集と13のUndoで競合に勝ったZIPを完全に復元した。次は、実機のロールバック自体が失敗したときに購読と権限が失効することを検証する。正式リリースは保留。 [再現手順](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

## 別プロセスが保存したOSTFPを複数デバイスに反映する

developの2433eb44から、別のNodeプロセスが保存した次のOSTFPを複数デバイスで再読込できるようにした。実VST3・CLAPと、同じ製品のVST3 2個の両構成で、2つ目の復元を失敗させると1つ目も元に戻り、保存済みZIPと同期改訂が保たれた。再試行で両方の復元に成功したあと、改訂を一度だけ発行した。新しい編集のUndoで別プロセスのZIPを復元した。次は復元中にさらに新しい保存が確定する競合を検証する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

## 同じVST3製品を2つ挿したときの状態を区別する

developのd01ba45dから、保存先をチャンネルIDとデバイスIDで指定できるようにした。同じ製品を同じProductionチャンネルに2つ開き、片方ずつの保存、2つ目のUndo、再オープンを実機で照合した。両SDKが同じ個別参照を解決し、Undoでは1つ目の保存値と元のZIPを保持した。同じ保存先を2つのインスタンスに割り当てる構成は、状態を復元する前に拒否した。既存のVST3・CLAPの保存とオートメーション試験も通過。次は別プロセスが保存した共通チェックポイントを開いている実機すべてに反映する。正式リリースは保留。 [再現手順](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

## VST3とCLAPを同じOSTFPに保存する

developの203a1f10から、実VST3とCLAPを同じSQLiteのOSTFPチェックポイントに接続した。VST3を50%、CLAPを37.5%に順に保存し、CLAPのUndoでVST3が50%の直前のZIPを完全に復元した。スコア・WAV・別デバイスの状態を保持し、保存状態の参照先は両SDKで一致した。未保存の別デバイスの値がある場合は同期ビューの発行を止め、確定済みZIPと未保存の値を保持した。再オープン後にも編集とUndoを確認。次は同じ製品を複数挿した場合に、保存先のデバイスIDで状態を識別する。正式リリースは保留。 [2デバイスの実機手順](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

## 複数デバイスの編集確定と同期ビュー発行をまとめる

developの7a329955から、実VST3・CLAPを扱う参照ホストで適用・Undoと同期ビューの発行を同じ処理経路にした。プレビュー、古い提案、切断後の操作、再送で新しい改訂が出ないことを照合した。ビュー取得を失敗させた試験では、実機の値と最終公開済みのビューを保持し、同期だけを再試行して新しい改訂を届けた。両形式の既存OSTFP試験も17段階ずつ通過。現在の共通経路はメモリ内の即時数値変更を扱う。次は両形式を1つのOSTFPチェックポイントに結び、別デバイスを保持したまま保存・Undoできることを検証する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 複数デバイスの操作権限をProject Sync購読に結ぶ

developの393da969から、VST3とCLAPの参照ホストでクライアントの操作権限を購読に結んだ。VST3を扱う購読を曲名だけに置き換えると、旧接続からの列挙・読み取り・編集・確定結果の再取得・Undoが失効した。再接続しても旧結果は取得できず、接続中のクライアントは確定結果を読み、CLAPを編集してUndoできた。従来のOSTFP保存・Undoも両形式で17段階ずつ照合した。今回の例では確定後にホストが明示的にビューを発行する。次は確定とビュー発行を同じ制御経路にまとめ、失敗や再送のときに余分な改訂が出ないことを検証する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 接続ごとにデバイスの表示と編集結果を制限する

developのb7e8ad77から、同じVST3・CLAPプロジェクトに編集者2人と読取専用クライアントを接続した。クライアントごとに表示対象を制限し、同じVST3に同じ要求IDで確定した2件の結果を別々に取得できた。他人のUndo、古い改訂、読取専用の編集を拒否し、切断した側からの列挙・読取・再送・Undoも拒否した。残ったクライアントはVST3の変更をUndoし、CLAPの編集と元の状態への復元を続けられた。従来の単体・OSTFP・SQLite・Project Syncの試験も通過。正式リリースは保留。次は複数デバイスのクライアントをProject Syncの購読に結び、購読範囲の変更と失効を照合する。 [実機の再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 1つのプロジェクトからVST3とCLAPのゲインを操作する

developの1974b343から、1つの参照ホストに実VST3とCLAPを同時に開き、JavaScriptクライアントが同じ手順で列挙・プレビュー・確定・読取・Undoを行った。両形式で25%の音声を確認し、Undoで元の状態バイト列に戻った。別デバイスの状態を保持し、非公開の対象、対象IDが異なる提案、古い改訂、書き込み権限の取消後のUndoを拒否した。既存のOSTFP・SQLite・Project Sync試験も通過。公開SDKのAPI・正式リリースの扱いは前工程と同じ。次は同一プロジェクトで利用者ごとの許可と編集結果を分ける。 [再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 保存済みの点の削除とUndoを別Toolに同期する

developの7ab2392aから、同じ点の削除、Undo、競合した値への更新、再確認した削除を含む12段階を、Python・JavaScriptと実VST3 Tool 2個で照合した。プレビュー、権限の取消、競合で負けた提案、古い値、最後の点を削除する提案では追加の読み取りが発生しなかった。CLAPの選択を維持し、VST3とCLAPの音声および既存の挿入・置換の同期も検証した。独立DAW・AU・AAXは未検証で、正式リリースは保留。次はVST3・CLAPの参照ホストを調べ、同じ入口から対象の列挙・照会・編集・Undoを実行する。 [同期の再現手順](../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)

## 実VST3 Toolから保存済みの点を削除する

developの71aead03から、確認した値を `before`、削除を `after: null` にした実VST3の提案を受け取り、両SDKと同じバイト列で保存できるようにした。別接続が同じ点を0.75に先に保存すると古い削除案は拒否され、最新値を確認した提案のUndoでは勝ったZIPを完全に復元した。権限解除、最後の1点の削除、音声と既存の挿入・置換同期の回帰も確認した。正式リリースは保留。次は削除・Undo・競合の確定結果を別Toolが受け取ることを検証する。 [実機の再現手順](../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

## 保存済みオートメーションの点を削除する

developの3ad7636bから、数値のデバイス・ステップレーンの既存点を1つ削除するAPIを両SDKに追加した。Source Tick 1の削除では同じZIPを生成し、実VST3・CLAPがフレーム1・2で直前の値を保持することを確認した。先頭点を削除したときは新しい先頭点まで基準値が未解決で、最後に残った1点の削除は拒否した。別プロセスのUndoで元のZIPとVST3の音声を復元し、既存の挿入・置換・同期も通過。次は削除をToolから提案し、確認した値と元のZIPを照合する。正式リリースは保留。 [APIの契約](../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point)

## 挿入・Undo・競合で確定した点を別Toolに同期する

developのf42987acから、挿入前の空き位置、挿入、Undo、他レーンの保存、同じ位置への競合を含む13段階を、Python・JavaScriptと実VST3 Tool 2個で照合した。VST3を監視するToolは `null → 0.125 → null` を読み、同じ位置に先に保存された値 `0.375` も取得した。プレビュー・拒否・古い提案の再送では読み込みは増えなかった。既存の置換・再提案の同期試験も通過。正式リリースは保留。次は既存点の削除と、削除後に保持される値・Undoを両SDKで確かめる。 [同期の実機例](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

## 実VST3 Toolの挿入案で保存とUndoを検証する

developの02d50f5bから、Windowsの実VST3 Toolが空きSource Tickへの挿入を宣言し、共有提案インターフェースで案を返すようにした。戻り値は両SDKとバイト単位で一致し、別レーンと数値の `before` を持つ要求はToolが拒否した。返された案をホストが照合し、SQLiteへの保存、同じTickの競合拒否、ZIPを完全に復元するUndoまで確認した。正式リリースは保留。次は挿入、先に保存された競合、Undoの確定結果を別ToolのProject Syncビューで確かめる。 [実機の再現手順](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

## 空き位置への挿入をToolから提案する

developの423a5845から、`insert-saved-device-automation-point` と `before: null` で空いている位置への追加を提案できるようにした。両SDKの提案バイト列は一致し、置換専用の権限だけでは挿入をネゴシエートできなかった。既存のSQLite参照ホストでプレビュー・権限解除・確定・Undoを検証し、同じTickを別接続が先に保存した場合は古い提案を拒否した。最新のZIPを指定し直してもその位置は `occupied-point` を返す。実VST3・CLAPの音声と既存の置換・同期試験も通過。次は実VST3 Toolが挿入提案を返す経路に接続する。正式リリースは保留。 [提案の再現手順](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

## 保存済みの空いているSource Tickに点を挿入する

developのdd8bd82dから、両SDKで数値のデバイス・ステップレーンを指定し、空いている位置へ1点を挿入できるようにした。Source Tick 2の挿入では同じZIPが生成され、Windows実VST3のサンプルフレーム2だけが0.5から0.125に変化した。CLAPの音声、既存点、他のメンバーを保持し、Undoで元のZIPと音声を復元した。競合保存のあとに挿入し直した場合のUndoも、先に保存されたCLAP編集を保持した。従来の置換と同期、音楽生成の配列追加の回帰も通過。次は空き位置と元のZIPを照合するTool提案へ接続する。正式リリースは保留。 [API](../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point)

## 型付きパラメーター提案の検証を両SDKで公開する

developのa9f9e054から、参照サンプルにあった型付き提案の検査をTypeScript・JavaScriptとPythonの開発SDKで直接使えるようにした。即時変更23件、オートメーション26件について、拒否理由の順序、値・単位、ブロックとフレーム上限の判定が一致した。実VST3の真偽値・オートメーション、実CLAPの選択肢、両形式の保存・Undo・再オープン17段階も通過。API一覧と4言語の資料を更新した。正式リリースは保留。次は保存済みオートメーションの空いているSource Tickへ点を挿入し、タイミングとUndoを検証する。 [APIの契約](../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## 保存履歴17段階を実VST3 Toolで読み直す

developの070ab42cから、実VST3・CLAPの保存履歴それぞれについて、PythonとJavaScriptが出力した表示データを実VST3 Tool 2個に渡し、17段階をバイト単位で照合した。再オープンで両方の購読を差し替え、古い接続の通知と要求改訂を下回る応答を拒否した。重複通知と拒否済みの編集による追加読込もなかった。再ビルドしたプローブで従来のパラメーター同期と保存済みオートメーションの回帰も通過。次は型付き提案の検証を両SDKの公開APIとしてまとめる。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 型付き編集の保存と再オープンをJavaScriptでも照合する

developのfb73cc7cから、実VST3・CLAPのPython参照ホストが記録した各17段階のOSTFPをJavaScriptでも読み、ZIPの同一性・表示ゲイン・同期改訂・通知を照合した。編集、Undo、保存競合、再オープン後の編集が一致し、旧インスタンスのスナップショットは拒否された。従来の8段階の実VST3 ABI試験も通過した。次は新しい17段階の履歴を実VST3同期ABIで再生し、再オープン時の購読の差し替えまで確かめる。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 最新の保存から新しい実プラグインを開き直す

developのb48cfdd3から、保存済みOSTFPをサウンド処理の新しいインスタンスに読み込み、保存の改訂を保ったまま別のProject Syncセッションを開始できるようにした。Windowsの新しい実VST3・CLAPプロセスはSQLiteの改訂8を復元し、古いセッションの提案を拒否した。新規編集とUndoはSQLiteの改訂9・10に保存され、同期側には新しいインスタンスの改訂2・3を通知した。Undoは開き直した時点のZIPと実機状態をそのまま復元した。次はこの保存・再オープンの同期履歴をJavaScript側でも再生して照合する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 応答の回収より後続の保存が先だった場合に最新のZIPを保つ

developの7ab4bc7aから、実VST3・CLAPのApplyで改訂7を保存したあと、元の応答を返す前に別Nodeプロセスで改訂8を保存した。改訂7の記録はSQLiteから照合できたが、古い通知を出さず、最新のZIPと直前の音声を保った。プレビューと適用は再オープンを求め、以前の確定結果は引き続き取得できた。次は実際に最新の保存から新しいセッションを開き、古い要求を拒否して新しい編集とUndoを確かめる。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## Undoの保存応答が途切れたときに復元結果を回収する

developの2b928789から、Undoにも同じSQLiteの保存記録の照合を使うようにした。実VST3・CLAPで確定前の中断が直前の編集とUndoの再試行を保つこと、確定後の応答消失では元のZIPに戻った改訂3を一度だけ通知することを確認した。別プロセスでも同じUndo記録を取得でき、最初の適用結果も残った。次は応答を回収する前に別プロセスが後続の保存を行い、古い状態を公開せずに再オープンを求めることを検証する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 型付き編集の保存応答が途切れたときに結果を回収する

developの73f4c0bdから、保存の応答が途切れたときに元の改訂・保存候補のバイト列・操作IDでSQLiteの記録を照合するようにした。実VST3・CLAPでは、保存確定前の中断で状態を戻し、別の提案を確定した後の応答消失では、保存済みの改訂2を返して一度だけ通知した。確定結果の回収と再送でプラグインやSQLiteを書き直さず、Undo、競合、再読込の試験も通過した。次はUndo確定後の応答消失を起こし、復元したZIPと改訂を一度だけ通知する経路を確認する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 競合に勝った保存を再読込して編集を再開する

developのbef6c84bから、保存の競合後に参照ホストが確定済みの次の改訂を読み直せるようにした。実VST3・CLAPで対象を37.5%、もう一方を50%とする改訂4を一度だけ通知し、負けた古い提案は拒否した。新しい提案を62.5%で改訂5に保存し、Undoで勝ったZIPとネイティブ状態をそのまま復元して改訂6を通知した。複数改訂を見逃した場合は再オープンを要求し、表示と音声を更新しなかった。次は保存確定後に応答が失われる事例を起こし、SQLiteの適用結果から改訂を一度だけ反映する経路を検証する。正式リリースは保留。 [再読込の手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 型付き編集が保存競合に負けたときの音声を復元する

developのa6584c7fから、型付き編集が実プラグインで50%に変わった後、OSTFP保存の直前に別Nodeプロセスで反対側のデバイスをSQLiteへ保存した。実VST3・CLAPの両方で、負けた編集は `stale` を返し、25%の音声とネイティブ状態バイト列を復元した。先に確定した改訂4のZIPが保持され、負けた編集の通知や有効なUndoはなかった。次は、勝った保存を参照ホストに再読込し、旧提案を拒否して新しい改訂から編集できることを検証する。正式リリースは保留。 [競合保存の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 型付きパラメーターの適用とUndoを保存・同期する

developのc4b31e7bから、実プラグインで確定した値をOSTFPのデバイス状態として保存してからProject Syncに通知する参照経路を追加した。WindowsのVST3・CLAPで対象のゲインを25%から50%に変えて改訂2を保存し、別クライアントが50%を取得した。もう一方のデバイスは25%を維持し、Undoでは元のZIPと25%を復元して改訂3を通知した。プレビュー、単位違い、古い要求、確定済みの再送では新しい通知なし。次はSQLiteの競合保存を実際に起こし、負けた編集が音声を戻し、通知とUndoを作らないことを確認する。正式リリースは保留。 [実機の再現手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 接続解除と同時にパラメーター操作の権限を閉じる

developのb36ded60から、参照ホストのパラメーター操作をProject Syncの購読に関連付けた。Windowsの実VST3・CLAPで、一方を切断するとそのクライアントだけがカタログ・結果・編集と同期購読にアクセスできなくなった。購読をスコア専用に差し替えた場合とプロジェクトを閉じた場合にも、古い操作経路は失効した。再接続時は新しい範囲を使う。既存の保存・再読込・SQLiteと実VST3同期8工程も通過。正式リリースは保留。次は、型付きApply・Undoを保存済みデバイス状態のチェックポイントへつなぎ、別接続が確定した値だけを受け取ることを確認する。 [参照ホストの再現手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## クライアントごとに適用結果を分ける

developのe3d4b91aから、参照ホストがクライアントごとの範囲を発行し、ホストとクライアントの両方が許した操作だけを受け付けるようにした。Windowsの実VST3・CLAPで、2つのクライアントが同じ要求IDを独立に使い、互いの結果を取得できないことを確認した。読み取り専用、解除済み、再発行された範囲も照合し、Undoは元の状態バイト列を復元した。既存の同時再送、保存、SQLite、実VST3同期も通過。正式リリースは保留。次はホストとの切断時に、そのクライアントのパラメーター照会と結果取得の権限を失効させる。 [再現手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## 適用中の同時再送を一つの変更にまとめる

developの0c03ba9cから、参照ホストが照会・適用・Undoを直列に扱うようにした。Windowsの実VST3とCLAPを使い、最初の書き込み後に適用結果を記録する手前で停止し、同じIDの再送と異なる提案を同時に送った。どちらも最初の確定を待ち、同一要求は元の結果を受け取り、異なる提案は競合で拒否された。ネイティブ書き込みは一度で、Undo一回で音声と状態バイト列が元に戻った。SQLiteと実VST3同期8工程も通過。正式リリースは保留。次はホストが発行する呼び出し元の範囲に要求IDを結び付け、別クライアントの結果を回収できないことを照合する。 [再現手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## 適用応答を失ったときに同じ結果を回収する

developのb582505cから、型付き即時編集の参照ホストに要求IDを追加した。Windowsの実VST3・CLAPで、同じIDと提案バイト列の再送が、Undo後も元の適用結果だけを返すことを確認した。提案を差し替えた要求は競合、権限を取り消した要求は拒否となり、プラグインへの書き込み回数は増えなかった。保存、再読込、SQLite、実VST3同期8工程も通過。現在の参照実装は逐次呼び出しとセッション内のメモリ保持が対象。正式リリースは保留。次は `plugin_parameter_host.py` で並行呼び出しを直列化し、同時再送で一度だけ適用されることを確認する。 [再現手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## ネイティブ値の精度エラーでも直前のUndoを保つ

developのdd1aea41から、実CLAPの型付き操作で25%から25.5%への変更を試した。公開範囲内のためプレビューは通るが、Float32の値から正確に読み戻せないため、確定時に `invalid-value` を返した。音声は25%、改訂と状態バイト列は直前の確定時のままで、既存のUndoは37.5%へ戻せた。実VST3・CLAPの保存・再読込・SQLite・Project Sync回帰も通過。正式リリースは保留。次は共通の入口で、応答を失ったときの同一要求の再送とUndoの維持を検証する。 [実機の再現手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## 同じ型付き提案でVST3とCLAPのゲインを編集する

developの6e8e4000から、Python参照ホストが型付き提案を直接受け取り、両形式に共通する許可済みカタログと照合して確定・Undoする入口を追加した。Windowsで両SDKの要求バイト列、実プラグインの音声37.5%→25%→37.5%、未公開ID・単位・権限・古い提案の拒否を確認した。状態の再読込、SQLiteと実VST3の同期8工程も通過した。対象は即時の数値変更。AU・AAXと独立DAWは未検証で、正式リリースは保留。次は `check_native_parameter.py` でCLAPの表現精度による拒否をホストの入口から再現し、改訂と既存Undoを照合する。 [実機の再現手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## プラグイン形式を横断するOSTF Tools操作を設計する

developの18614e30を基準に、既存のParameter Catalog、実VST3・CLAP試験と供給元の公開資料を確認した。提案は、ホストが公開パラメーターの照会、適用、読み戻し、Undoを管理する共通入口から始める。AUの実機照合と、AAXの独立ホストへの組み込み条件は未確認。この工程では資料を更新した。次は `examples/sdk/tools-editing/typed_parameter_gate.py` とライブ参照例で、即時数値書き込みの共通境界を確かめる。 [調査・設計報告](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

## 保存競合と提案の再取得を実VST3 Toolへ同期する

developの3221eae9から、競合保存・提案の再取得・Undoを含む7工程を、両SDKの履歴からWindowsの実VST3 Tool2個へ渡した。閲覧データのバイト列と取得回数が一致し、確定した改訂2〜5は再読込、競合で負けた提案とUndo後の古い再送では取得0回を確認した。既存の閲覧範囲を狭める7工程、パラメーター状態の8工程の実同期も通過した。正式リリースは保留。次は、空いているSource Tickに数値ステップポイントを挿入し、タイミングと元のZIPへのUndoを検証する。 [実Toolでの同期手順](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

## 競合保存とUndoの後に実VST3 Toolから提案を取得し直す

developの93d69869から、先に確定したCLAP保存の改訂2に対し、古いVST3提案を拒否し、実Toolに新しい提案を取得して改訂3へ保存した。Undoの改訂4は改訂2と同じZIPで、先に確定したCLAPレーンと12.5%の出力を維持した。同じハッシュでも改訂2の提案を拒否し、取得し直した提案は改訂5で保存できた。両SDKの7工程の競合・再取得同期、ネイティブ状態素材の一致、既存の実VST3 ABI同期も確認した。正式リリースは保留。次はこの競合と再取得の7工程を `sdk/cpp/tests/tools_project_sync_vst3.cpp` の実Toolに渡す。 [改訂別の比較表](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

## 実VST3 Toolから保存ポイントの編集提案を受け取る

developの5afc7680から、Windowsの実VST3フィクスチャーが保存ポイント編集を宣言し、共通提案ABIで6項目の選択情報を受けて変更値を返すようにした。返却バイト列は両SDKの提案と一致した。別のCLAPレーンはToolが拒否し、改訂が差し替えられた応答はホストが拒否した。実Toolの提案から権限・競合・保存・音声・Undo・Project Syncまで通過。既存の2ホスト比較30組、60結果も通過した。正式リリースは保留。次は外部保存とUndo後に古い提案を拒否し、新しい改訂で取得した提案だけを保存する。 [実Toolからの提案の再現手順](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

## 保存済みポイントの同期を実VST3 Toolに届ける

developの39fd196fから、両SDKの7工程の保存ポイント履歴をWindowsのVST3 Project Sync ABIで再生した。各履歴に対して実Toolインスタンス2個を使い、保存・Undo時の閲覧データのバイト列、古い応答と解除済み購読の拒否、再読込回数を照合した。既存の8工程のネイティブ同期とSQLite・実音声の回帰試験も通過した。競合試験はSDK参照ホスト内で確認。正式リリースは保留。次は `sdk/cpp/tests/tools_vst3_profile_fixture.hpp` から保存ポイントの編集提案自体をVST3のTool要求ABIへつなぐ。 [実Toolでの再現手順](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

## 保存とUndoを購読中のToolへ同期する

developのc33613a3から、保存済みオートメーション点の確定済みチェックポイントを両SDKのProject Syncへ渡した。7工程と競合試験の3工程で閲覧内容と通知が一致した。保存の改訂2でVST3の値が0.125、Undoの改訂3で0.25に戻った。閲覧範囲を曲名だけに狭めると以前の購読からの応答と通知を拒否した。プレビュー、拒否、古い提案、競合で負けた提案は追加通知を発行せず、競合で確定したCLAP側だけ通知した。既存の8工程のVST3 ABI同期試験も通過した。保存ポイントの同期はSDK参照ホスト内で検証した。正式リリースは保留。次は `sdk/cpp/tests/tools_project_sync_vst3.cpp` でこの7工程を実VST3 Toolに渡す。 [通知と閲覧範囲の再現手順](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

## Toolの保存編集提案を権限・改訂・保存競合で照合する

developの86e35638から、保存済みのオートメーション点を編集するTool提案を追加した。TypeScriptとPythonで同じ提案バイト列を生成し、再生用の権限だけの場合は合意しない。Python参照ホストが対象・範囲・改訂・ZIPのハッシュ・現在値を照合し、確定直前に権限を再確認した。SQLiteで競合相手の保存が先行すると対象ZIPを上書きせず、拒否された提案にUndoの記録はなかった。承認された編集だけが実音声を12.5%へ変え、別プロセスのUndoで元のZIPと25%出力へ戻った。正式リリースは保留。次は `examples/sdk/tools-editing/native_parameter_sync.py` を使い、保存とUndoを許可済みのToolへ伝え、拒否時に更新を発行しないことを照合する。 [提案の契約と再現手順](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

## 保存済みのデバイスオートメーションを編集してUndoする

developのdf07b393から、TypeScriptとPythonに既存の数値ステップ1点をSource Tickで更新する保存候補APIを追加した。両SDKの候補ZIPが一致し、対象のProduction値とManifestハッシュ以外のScore・WAV・ネイティブ状態を原本のまま維持した。VST3は25%から12.5%へ変化し、CLAPは25%を維持した。SQLiteの改訂2を再読込し、別プロセスのUndoで改訂3に元のZIPと25%出力を復元した。古いZIP、存在しない点、無効な値と線形レーンも拒否した。正式リリースは保留。次は `examples/sdk/tools-editing/typed_parameter_gate.py` と保存例をつなぎ、Toolの保存済み編集提案を現在の権限と改訂で照合する。 [APIと再現手順](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

## シーク先の保持ゲインを復元してから再生する

developの3f4d14d4から、VST3とCLAPの検証用モジュールでサンプル2へのシークを確認した。保存レーンの50%を専用のネイティブ状態として準備し、再生前に復元すると、モノラルまたは左チャンネルで0.5・0.25・0・0になった。未準備のインスタンス、元の100%の状態、別形式の状態ではレンダーを開始しなかった。連続ブロックの再検証とCLAP CTest 10件も通過した。音声履歴が必要な処理は継続課題。正式リリースは保留。次は既存の保存とUndoの経路を用い、保存済みのステップレーン1本をSource Tickで編集し、Scoreとネイティブ状態の原本を維持する。 [シークの再現手順](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

## 同じ実プラグインで隣接ブロックの値を引き継ぐ

developのcf97c90aから、同じVST3・CLAPインスタンスで絶対サンプル0・4・8のブロックを連続再生した。最初の出力は1・0.5・0.5・0.25、2番目は25%で受け渡し、オフセット0で無音化した。イベントなしの3番目も無音を維持した。2番目の開始値を誤って100%とする試験は、最初のブロック完了後に両形式で拒否された。両SDKの6つの計画と、既存のVST3ゲイン・Tool検出・CLAP CTest 10件も通過した。正式リリースは保留。次はシーク開始時に保持値を明示的に復元する経路と、未準備の再生を拒否する経路を比較する。 [連続ブロックの音声表](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

## 保存レーンを途中から始まるブロックに割り当てる

developのf3db23d1から、サンプル0・1・2・4・5で始まる4フレームの計画を両SDKで照合した。開始より前の値を引き継ぎ、左境界と一致する変更はオフセット0として保持した。右境界の変更は次のブロックに回り、変更がない区間は開始値だけを持つ。丸めによる衝突拒否と先頭ブロックの実音声も再検証した。途中のブロックは計画の照合まで。正式リリースは保留。次は既存のCLAPとVST3のプローブで、サンプル0と4の隣接ブロックを同じ実インスタンスで再生する。 [5つのブロックの比較表](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

## 保存したデバイスレーンを実プラグインで再生する

developの643dedb8から、OSTFPにVST3とCLAPのデバイスレーンを保存し、両SDKで再読込した。48 kHzでテンポ変更をまたぐSource Tick 0・1・4・6が、厳密なサンプル位置0・1・3・4になることを確認した。各アダプターで正規化値を共通のゲイン値へ変換し、VST3とCLAPの出力が一致した。フレーム4は次のブロックに残し、丸めによる同一フレームへの衝突は適用前に拒否した。元のネイティブ状態素材のバイト列を確認し、共通提案の回帰試験も通過。正式リリースは保留。次は `examples/sdk/tools-editing/check_saved_automation.py` と `read-saved-automation.mjs` に、途中から始まるブロックの継続値と境界の検証を加える。 [保存レーンの再現手順](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

## VST3とCLAPのオートメーション出力を照合する

developの692890e8から、VST3用の複数ポイント検証モードを追加した。Windowsで、同じ提案をVST3のパラメーターキューとCLAPのイベント列へ渡し、モノラルと左チャンネルの4サンプル（1、0.5、0.5、0.25）と次のブロックへ持ち越す25%を照合した。VST3は後半に無効なオフセットがあるキューを適用前に拒否し、出力とゲインを維持した。既存のVST3即時ゲイン・選択式・Tool検出とCLAP CTest 10件も通過。正式リリースは保留。次はProductionのデバイスオートメーション評価と `readCoreSourceFramePositions` を使い、保存済みSource Tickレーンをブロック提案へ変換する。 [2形式の再現手順](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

## CLAPで指定フレームにオートメーションを適用する

developの81aa6b63から、承認済みの提案をCLAP Gainの実モジュールへ渡した。Windowsの4フレームでは、左右とも100%・50%・50%・25%のゲインになり、最後のゲイン25%を読み取れた。両SDKの判定が一致し、プレビュー・権限取り消し・同じブロックIDの再送では追加レンダーなし。ネイティブの現在値が提案の期待値と異なる場合も拒否した。CLAP CTest 10件通過。正式リリースは保留。次は `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` に複数ポイント用の検証モードを設け、同じ提案のモノラル出力を照合する。 [音声サンプルと再現手順](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

## オートメーション提案をブロック単位で検証する

developの3a250357から、ホストが発行するブロックIDとサンプルフレーム位置を含むオートメーション提案を追加した。両SDKで24件の判定が一致し、既存の即時編集20件も通過。読み取りとオートメーションの権限を照合し、通常の書き込み権限だけでの操作、期限切れのブロック、重複・範囲外・逆順のフレーム位置を拒否する。今回の検証は適用前の判定まで。正式リリースは保留。次は `sdk/portable-dsp/examples/clap/host_test.cpp` に検証済み提案を渡し、ステレオ出力を照合する。 [オートメーション提案の再現手順](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

## VST3とCLAPで3択の提案を照合する

developのef478285から、別クラスIDを持つVST3用の3択モジュールを追加した。VST3の正規化値0・0.5・1とCLAPの整数値0・1・2を同じ提案IDに対応付けた。WindowsのVST3はモノラル、CLAPはステレオで無音・等倍・2倍を検証した。両SDKの判定、Undo後の元のサンプルと状態バイト列、別インスタンスでの2倍の再現が一致した。VST3の真偽値・数値ゲイン・Tool検出も通過した。正式リリースは保留。次は `sdk/portable-dsp/examples/clap/host_test.cpp` を起点に、サンプルフレーム単位のオートメーション提案と明示的な権限を検証する。 [2形式の再現手順](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

## CLAPの3択をIDで適用する

developの1325873bから、CLAPに専用IDを持つ3択の検証用モジュールを追加した。表示順とネイティブ値の順を変え、両SDKで安定した選択肢IDを照合した。Windowsでは等倍、2倍、無音のステレオ出力を確認し、Undoで元のサンプルと状態バイト列に戻った。別インスタンスでは保存した2倍のゲインを再現した。表示ラベル、数値、未知のID、失効した権限、古い改訂の提案は拒否した。CLAPのCTest 10件とCLAP・VST3の真偽値の再検証が通過した。正式リリースは保留。次は `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` に3択の検証モードを追加する。 [選択式の再現手順](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

## VST3とCLAPで同じ真偽値の提案を照合する

developの4c40265fから、専用のクラスIDを持つVST3スイッチの検証モードを追加した。Windowsで、CLAPと同じ真偽値提案をVST3にも送り、型違い・権限失効・古い改訂を拒否した。VST3のモノラル4サンプルとCLAPの両チャンネル各4サンプルで、無音化、Undoによる元の状態と出力の復元、別インスタンスでの無音の再現が通過した。既存のVST3のゲインとTool検出も通過。正式リリースは保留。次は `sdk/portable-dsp/examples/clap/gain_plugin.cpp` を起点に、選択肢IDを3つのネイティブ値へ対応付ける。 [VST3とCLAPの再現手順](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

## CLAPの真偽値で無音化・Undo・再読込を照合する

developのb627ebb0から、Portable DSPのCLAP例に独立した検証用スイッチを追加した。ネイティブの0/1をJSONの真偽値に対応付け、両SDKが同じ提案に同じ判定を返した。Windowsでステレオ各4サンプルを照合し、承認後の無音化、Undo後の元のサンプルと状態バイト列、別インスタンスで無音を再現することを確認した。数値の0、失効した権限、古い改訂は拒否した。CLAP CTest 9件と既存の数値編集・保存・同期試験が通過した。正式リリースは保留。次は `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` に別IDのVST3検証用スイッチを追加し、同じ提案を両形式の実モジュールで照合する。 [真偽値の図解と再現手順](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

## 型付き提案を実プラグインのゲインに適用する

developのaf304fe3から、Python参照ホストの型付き照合をWindowsのVST3とCLAPのゲイン経路につないだ。単位の不一致と権限の取り消しを拒否し、ネイティブ書き込みなしで元の状態バイト列と音声出力を維持した。承認後の適用とUndoは両モジュールで37.5%→25%→37.5%。OSTFPの再読込、SQLiteの競合検証とVST3 Project Syncも通過した。正式リリースは保留。次は `sdk/portable-dsp/examples/clap/gain_plugin.cpp` と `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` を確認し、真偽値をネイティブの値と音声出力で検証する。 [実プラグインでの再現](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## 型付きの編集提案を適用前に照合する

developのbdec4d78から、JavaScriptとPythonの参照例に型付き提案の事前照合を追加した。対象ID、両改訂、現在の読み書き権限、変更前の値と変更後の型・範囲を検証し、共通20件で両実装の判定が一致した。既存の数値編集試験も両実装で通過した。今回の参照例は適用前の照合まで。正式リリースは保留。次は `examples/sdk/tools-editing/check_native_parameter.py` の実ゲイン経路を型付き照合につなぎ、拒否時に状態と音声が変化しないことを確認する。 [照合の再現手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## プラグインのパラメーターを共通の型で照会する

developの79f7abaeから、TypeScriptとPythonにパラメーターカタログの読み取りを追加した。数値・真偽値・選択式、範囲・単位、現在値と読み書き・オートメーション・モジュレーションの権限を両SDKで検証した。共通の拒否ケース17件が通過。WindowsではVST3とCLAPのゲインを両SDKで読み取り、37.5%から25%への適用と37.5%へのUndoを確認した。保存競合とVST3 Project Syncの既存試験も通過した。実プラグインでの真偽値・選択式の書き込み、オートメーション、モジュレーション、AU、AAX、独立DAWは未検証。正式リリースは保留。 [カタログの図解](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

次は `sdk/fixtures/tool-parameter-catalog.json` と `examples/sdk/tools-editing/plugin-parameter-host.mjs` を起点に、提案の対象ID、改訂、現在の書き込み権限と値の型をホストで照合する。

## プラグイン状態ビューをVST3の同期インターフェースで届ける

developの27360adeから、JavaScriptとPythonが別々に記録した8工程のビューを、Windowsの実VST3 Toolインスタンス2個でそれぞれ再生した。取得したバイト列、古い改訂の応答の拒否、権限を絞る前にキューへ入った通知の拒否、重複や保存競合時に追加読込がないことを確認した。通常のVST3同期試験も通過。独立DAWでの動作は未検証。正式リリースは保留。 [VST3再現手順](../examples/sdk/tools-editing/README.md#replay-the-parameter-views-through-vst3)

次はプラグインが公開するパラメーターの型、範囲、単位、変換と操作可否を、ホスト形式に依存しないカタログとして定義し、両SDKで検証する。

## 別のToolへ許可範囲内でプラグイン状態を同期する

developのb040f67fから、実プラグインの状態を保存したSQLiteの8工程を両SDKのProject Syncへ接続した。CLAPを選択中のToolは選択を維持しながらVST3の25%→62.5%とUndoを背景で読み直し、もう一方のToolはVST3だけを取得した。通知は購読IDと改訂だけを渡す。権限を曲名だけに絞った後の旧購読の読み取りと遅延応答、重複通知、競合で拒否された保存を検証した。現在の確認範囲はプロセス内の参照実装。正式リリースは保留。 [同期の図解](../examples/sdk/tools-editing/README.md#refresh-authorized-plug-in-views-in-another-tool)

次は既存のVST3 Project Sync搬送でこのビューをネイティブToolインスタンスへ届け、権限を絞った後も旧ビューが復活しないことを確認する。

## 状態の保存とUndoをSQLiteで競合させる

developの3f4972baから、ネイティブ状態差し替えをSQLiteの条件付き保存に接続した。準備した元ZIPと編集後の識別子を別のチェックポイントに保持し、別プロセスは確定レシートを照会してUndoを行う。WindowsのロールバックジャーナルとWALで、改訂3のUndoは元のOSTFPに完全一致した。別プロセスのCLAP保存が先行した場合は古いVST3保存を拒否し、未確定の編集にUndoを発行しなかった。改訂6へ保存が進んだ後の古いUndoも拒否した。両モードで再読込したZIPが一致し、実モジュールで改訂3の25%・25%と改訂6の62.5%・25%を照合した。独立DAWへの組み込みは未検証。正式リリースは保留。 [保存とUndoの図解](../examples/sdk/tools-editing/README.md#save-and-undo-with-a-competing-writer)

次は確定後のプラグイン状態をProject Syncの許可されたビューへ反映し、古い改訂と権限の失効を検証する。

## 既存OSTFPのVST3状態だけを差し替える

developの1f30a9b2から、TypeScriptとPythonにOSTFP 2.0.0のネイティブ状態を条件付きで差し替えるAPIを追加した。Windowsで両SDKの更新済みZIPは完全一致し、新規インスタンスはVST3を62.5%、CLAPを25%で復元した。Core・関係のないWAV・CLAP状態をバイト単位で保持した。古いZIP識別子と別のプラグインIDは拒否し、同一状態は元のZIPを返し、長さ変更は両宣言へ反映した。正式リリースは保留。 [API契約](../sdk/API_REFERENCE.md#replace-saved-vst3-or-clap-state) · [実モジュールの再現手順](../examples/sdk/tools-editing/README.md#replace-one-saved-device-state)

次は永続化済みのプロジェクトで、状態差し替えを他の編集と競合させ、確定・Undo・再読込の結果を照合する。

## OSTFPからプラグイン状態と音声を復元する

developのed10fb12から、実VST3とCLAPの状態を同じOSTFPに保存し、Productionの各デバイスからManifest経由で解決した。JavaScriptとPythonの読込でプラグインID、バイト数、SHA-256が一致した。新規インスタンスへ読み込んだ後は両方とも25%となり、音声と再取得したバイト列も一致した。束縛の入れ替え、欠落、ZIP内のバイト改変は復元前に拒否した。現行の6.0スキーマでManifest・Production・Coreはエラー0件。WindowsのCLAPホストとvalidator計8件も通過した。独立DAW間でのプロジェクト復元は未検証。正式リリースは保留。 [保存と再読込の図解](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

次は既存OSTFPのプラグイン状態を編集後のバイト列へ条件付きで差し替え、別スロットとその他の素材が維持されることを確認する。

## 保存したプラグイン状態を新規インスタンスで復元する

developの348a4b47から、確定後のネイティブ状態を形式別の一時ファイルへ保存し、新しく開いたWindows VST3とCLAPに読み込んだ。両形式で25%と音声が復元し、再取得した状態は原本と一致した。切り詰め、ヘッダー改変、余分なデータ、相手形式を拒否し、復元済みの値、音声、状態を維持した。VST3単独の25.5%とCLAPの既存試験8件も通過した。OSTFPへの保存と独立DAWでの動作は未検証。正式リリースは保留。 [状態復元の図解](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

次はネイティブ状態をOSTFPのpluginState素材に束縛し、再読込で取り出した原本から新規インスタンスを復元する。

## 同じ操作でVST3とCLAPの音声を照合する

developの996930ecから、独立版Portable DSPのCLAPゲインを共通の参照ホストへ接続した。Windowsで、VST3のID 17とCLAPのID 0を共通のGainに対応付け、同じ要求と結果で37.5%→25%→37.5%を確認した。別操作の50%は古いUndoで変わらない。CLAPのFloat32で正確に戻せない25.5%は変更前に拒否した。LLVM-MinGWで実行時ライブラリを解決できなかった初回ビルドを静的リンクでやり直し、CLAPのホスト・validator計8件と両形式のブリッジ試験が通過した。独立DAWとOSTFPへの状態保存は未検証。正式リリースは保留。 [比較の再現手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

次は変更後のプラグイン状態を取得し、同じモジュールの新規インスタンスで値と音声を復元する経路を検証する。

## 共通の編集要求とUndoを実VST3に接続する

developの4e2c1aa2から、両SDKが同じバイト列で生成した要求をPython参照ホストで検証し、開いたままのWindows VST3に反映した。適用とUndoで35%→25.5%→35%を読み戻し、各処理でモノラルの4サンプルを照合した。権限取り消しと別インスタンスを拒否した。別経路から50%に変更すると古いUndoとネイティブの古い値による書き込みを拒否し、50%を維持した。保存・再読込、タイムラインのオートメーション、独立DAWは今後の工程。正式リリースは保留。 [図解と再現手順](../examples/sdk/tools-editing/README.md#apply-the-same-request-to-a-live-vst3)

次は独立Portable DSPのCLAPゲインを同じ要求で操作し、CLAPのパラメーターと音声の読み戻しをVST3の結果と照合する。

## VST3の設定変更が音声に届くことを確認する

developの88eff80fから、VST3試験モジュールの通常のエフェクトにGainを公開した。Windowsでコントローラー値の変更だけでは処理が変わらず、ブロック先頭のキューに値を渡すと4サンプルが35%→25.5%→35%と変わることを確認した。オフセット1は出力と処理値を維持したまま拒否した。既存Toolの発見とベロシティ提案も通過した。両SDKの提案との接続、保存・再読込、独立DAWでの検証は残る。正式リリースは保留。 [Windows再現手順](../sdk/cpp/README.md#windows-native-module-smoke-test)

次は共通パラメーター要求をネイティブホストへ渡し、許可した値変更とUndoを同じインスタンスで照合する。

## 2つの参照ホストでプラグインの操作結果を照合する

developの62b298f5から、Python参照ホストを追加した。JavaScriptとPythonで同じ19工程を再生し、照会・確定・拒否・Undoの結果と要求バイト列のSHA-256が一致した。確定したミックス値は25.5%、Undo後は35%。WindowsでJavaScriptは18試験、Pythonは既存12試験に加え共通19工程の試験を通過した。検証対象は模擬バックエンド。正式リリースは保留。 [共通試験](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

次はVST3試験用モジュールに公開パラメーターを加え、ホストの操作を実際の処理ブロックで照合する。

## 模擬プラグインの公開パラメーターを操作する

developの78a30599から、既存のOSTF Tools提案を使い、Node.js参照ホストでリバーブのミックスを35%から25%に変更してUndoで35%へ戻した。Windowsで参照試験3件と既存の交渉・編集試験14件が通過した。ネイティブ接続と保存・再読込は未検証。正式リリースは保留。 [再現手順](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

次は同じ操作をPython参照ホストに接続し、同じ要求と結果を照合する。

## 6/8の八分音符にキックとスネアを置く

developの1c2fde2aから、両SDKのRhythmで6/8のドラム8打を生成できるようにした。WindowsでJavaScriptとPythonの生成試験が27件ずつ通過。480 PPQの例ではSource Tick 1440にキック、2160にスネア、八分音符の全6か所にハイハットを再読込した。外部Providerは6/8を受け取り、範囲外の位置6は拒否された。両SDKの1388バイトのCoreは一致し、Validatorの診断は0件。正式リリースは保留。 [RhythmのAPI](read/ja/sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

次は6/8のMelodyで付点四分音符を2つ作り、各拍のTickとProvider文脈を照合する。

## 3/4と6/8の拍を同じ進行で聞き比べる

developの1d53efb5から、同じC・F・G・Cに3/4または6/8のクリックを付ける例を追加した。Windowsで試聴試験5件が通過。120 BPM、48 kHzで小節は各72000フレーム。3/4は小節内0・24000・48000、6/8は0・36000でクリックが鳴る。各モードの6秒のステレオWAVは257・4096フレームの処理単位で全バイト一致した。正式リリースは保留。 [試聴手順と拍の比較](MUSIC_GENERATION_ENGINE.ja.md)

次はRhythm Generatorで6/8の八分音符位置0・3にキックとスネアを置き、両SDKのProvider文脈とノート保存を照合する。

## 固定6/8に1小節ずつコードを生成する

developのddfcee59から、両SDKで固定6/8の4小節にコードを生成できるようにした。WindowsでJavaScriptとPythonの生成試験が26件ずつ通過。481 PPQではProviderに1小節1443 Tickが渡り、保存後も6/8を保持した。960 PPQの例ではC・F・G・Cの開始は0・2880・5760・8640。両SDKの807バイトは一致し、Validatorの診断は0件。正式リリースは保留。 [6/8のHarmony API](read/ja/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

次は、同じ四分音符テンポでも異なる6/8と3/4の拍のまとまりを、独立DSPで聞き比べる例を検証する。

## 8音に対する128件のPitch Bendを測定する

developの49d14ee4から、CLAP参照ホストに密なベンドの測定を追加した。Windows x64のReleaseビルドで8件のCLAP試験が通過。48 kHzの256フレームに8音で計128件のベンドを送り、独立DSPとCLAPのステレオFloat32は一致した。2万回の測定で中央値とP99は独立DSPが26.2・130.7 µs、CLAPが43.9・308.1 µs。約5333 µsの周期を超えたのはそれぞれ9回と11回。正式リリースは保留。 [測定手順と値](read/ja/sdk/portable-dsp/README.md#measure-polyphonic-clap-bends)

次はオフラインHarmonyに固定6/8を追加し、拍子を保持したまま4小節の位置と長さを照合する。

## 独立CLAP音源でMIDI Pitch Bendを再生する

developの50e4d314から、単音と複音のCLAP音源にチャンネル別のPitch Bendを追加した。Windowsの参照ホスト4件、clap-validator 0.4.1の4件が通過。第1チャンネルの周波数を約493.88・440・392.00 Hzへ変え、第2チャンネルの440 Hzを保持した出力が独立DSPと一致した。最初の適合検査では複音のイベント展開で上限に達した。展開用の領域を事前に確保した後、全検査と複音の再検査3回が通過した。実DAWと密なベンドの処理時間は未検証。正式リリースは保留。 [独立CLAPの資料](read/ja/sdk/portable-dsp/README.md#clap-sine-pitch-bend)

次は密なベンドを処理する検証用のCLAPホストで、出力が一致することと処理時間を測定する。

## Coreの小数BPMからサンプル位置を正確に求める

developの8ceb273dから、CoreのSource Tickを分数のフレーム位置と整数のサンプル位置に変換する両SDKのAPIを追加した。既存のAudio Model用の積分を共用し、JSONに保存されたBPMを計算に使う。WindowsでJavaScript 121件、Python 108件、試聴例5件が通過。120.5 BPMの試聴例は両言語でフレーム11950・23900・35851・51851・67851になり、WAVは両言語と異なる処理単位で一致した。Core Validatorの診断は0件。正式リリースは保留。 [サンプル位置API](read/ja/sdk/API_REFERENCE.md#map-core-source-ticks-to-sample-frames)

次は独立Portable DSPの周波数変更を任意のCLAPアダプターへつなぎ、MIDI Pitch Bendの受信と音声を参照ホストで照合する。

## 両SDKで同じPitch Bend試聴用データを作る

developの60124564から、同じCoreをJavaScriptで読み、独立DSP用JSONを作る例を追加した。Windowsで5件が通過。120から90 BPMに変わる例と160 BPMで18112.5フレームを18112に丸める例は、Pythonとイベント値が一致した。JavaScriptの1024フレーム処理とPythonの257・4096フレーム処理でWAVは全バイト一致。JavaScriptの例は整数BPMに対応する。正式リリースは保留。 [両言語の試聴例](read/ja/sdk/portable-dsp/README.md#score-pitch-bend-audition)

次は現在の音声位相計算が使う元BPMトークンの積分を再利用し、小数BPMでも両SDKが正確にサンプル位置を求められる入口を作る。

## CoreのPitch Bendを独立DSPで試聴する

developのd476bf2cから、1音とそれを対象とするPitch Bendを読み、受信側の幅を上下2半音とした独立DSP用JSONを作る例を追加した。Windowsで3試験が通過し、Core Validatorの診断は0件。周波数変化はフレーム24000・36000・52000。48 kHzの測定は約440.024・493.870・392.012・440 Hzで、257・4096フレームの処理単位でWAVは全バイト一致した。正式リリースは保留。 [CoreからWAVまでの手順](read/ja/sdk/portable-dsp/README.md#score-pitch-bend-audition)

次は同じCoreをJavaScript SDKで読み、Pythonと同じイベントプログラム・WAVになることを照合する。

## ローカルMCPからノートの周波数を変える

developのd42d3a94から、単音・ディレイセンド・複音プールのローカルMCPが `note-frequency` を公開する。Windowsで新旧DLLを使い、独立WAV検査まで通過。3つの音源でフレーム3の周波数変更によりフレーム4のPCM16が−11585になった。旧DLLはイベントを一覧に出さず、実行要求を `invalid_request` で拒否してWAVを作らなかった。正式リリースは保留。 [ローカルMCPの資料](read/ja/sdk/portable-dsp/README.md)

次はOSTFのPitch Bendを読み、曲のTickを独立DSPのフレームに変換する試聴例を検証する。

## WAVのJSONプログラムで発音中の周波数を指定する

developのac3e2ae9から、3つのWAVプログラム記述に `note-frequency` を追加した。Windowsで新旧のライブラリを使った14件が通過。1・8フレームの処理単位で出力が一致し、フレーム2のPCM16は左右とも17378。旧DLLでは操作が一覧に現れず、要求した場合もWAVを作成せずに拒否した。正式リリースは保留。 [独立WAVプログラムの資料](read/ja/sdk/portable-dsp/README.md)

次はローカルMCPで同じ機能確認を行い、ツールの出力と旧DLLの拒否を検証する。

## 独立Pythonから発音中のノートを調律する

developの7300ffa4から、単音と複音のPython音源で `note-frequency` を使えるようにした。Windowsで単音10件、プール6件、既存WAV12件が通過。周波数を変える位置で処理を分割してもFloat32が一致した。旧DLLでは音声バッファーと発音状態を維持したまま拒否される。正式リリースは保留。 [独立Pythonのガイド](read/ja/sdk/portable-dsp/README.md)

次はWAVのJSONと機能一覧にこのイベントを追加し、新旧のライブラリで確認する。

## Cから発音中のノートを調律する

developのe1aa94e7から、従来のCイベントに `PORTABLE_DSP_C_SINE_NOTE_FREQUENCY` を追加した。Windowsでランタイム14件とインストール済みCの実行例1件が通過。単音と複音プールで周波数変更後のサンプルを照合した。新旧のDLLの公開関数40件は一致。旧DLLは種別4を拒否してバッファーと発音状態を保持した。正式リリースは保留。 [Cイベント宣言](../sdk/portable-dsp/include/portable_dsp/c_api.h)

次は独立Pythonから周波数を変更し、分割実行と旧DLLの拒否時の動作を照合する。

## 独立C++音源で発音中のノートの周波数を変える

developのb5167bf6から、発音中のノートに `note_frequency` を適用できるようにした。Windowsでランタイム14件とインストール済みC++の音源例4件が通過。48 kHzでフレーム1から12000 Hzを6000 Hzに切り替え、位相と立ち上がりを保った。フレーム1・2・5は左右とも0.500・0.530・−0.500。処理単位による差はなく、ポリフォニック試験では指定したボイスだけが変化した。正式リリースは保留。 [独立C++の周波数変更例](read/ja/sdk/portable-dsp/README.md#standalone-sine-note-frequency)

次は同じ操作を既存のC ABIに追加し、旧DLLの互換性と独立Cの出力を照合する。

## 別プロセスのProviderで和声的短音階を生成する

developのde211496から、両言語のローカルProvider例に `--harmonic-minor` を追加した。Windowsでプロセス間試験5件が通過。3/4とシード9を渡すと、エンジン版3の第7度を含む応答からAm・Bdim・G♯dim・Eを保存し、CoreのSHA-256が一致した。従来の既定出力、相関ID、サイズ上限、タイムアウトの試験も通過。正式リリースは保留。 [ローカルProviderの説明](MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

次は独立DSPに戻り、発音中のノートの周波数をサンプル位置で変える操作を検証する。

## 4小節の編曲でGとG♯を聞き比べる

developのc19dc140から、両方の作曲例に和声的短音階を追加した。Windowsで相互試験6件が通過。各モードで両SDKのCoreが全バイト一致し、Validatorの診断は0件。第3小節のEmがEになり、リードの2音目がMIDI 67から68へ移った。ベースとドラムは同一。独立DSPで48 kHzのWAVを257・4096フレームの処理単位で比較して一致を確認した。2つのモード間の出力差はフレーム180002〜205712の範囲内だった。正式リリースは保留。 [4小節の作曲例](MUSIC_GENERATION_ENGINE.ja.md#compose-four-bars-offline)

次は別プロセスのローカルHarmony Providerにこのモードを渡し、第7度の応答を両ホストで照合する。

## 和声的短音階のコードを生成する

developの1e76a11dから、両SDKのHarmonyリクエストに `harmonic-minor` を追加した。WindowsでTypeScriptビルド、JavaScript 120件、Python 107件が通過。Aの例を開き直すとAm・F・Bdim・Eになった。外部Providerの度数も同じ検査を通り、CaugとG♯dimの音程を照合した。既存の短調Keyと明示のScaleは保持し、衝突する音階は拒否する。両SDKが保存した1000バイトのCoreは完全に一致し、Validatorの診断は0件。正式リリースは保留。 [Harmonyの操作契約](read/ja/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

次は4小節の作曲例からこのモードを選び、コードに応じて書き出されたノートとドラムの位置を比較する。

## ローカルMCPから発音中のノートのゲインを変える

developの6035bfe2から、単音・ディレイセンド・ボイスプールのツールが、対応するDLLで `note-gain` を公開する。WindowsのローカルMCPと別プロセスのWAV検査を新旧DLLで完走。新DLLの各ツールでフレーム3は−8192、フレーム5は8192だった。旧DLLは `note-choke` に対応し、ゲイン操作は `invalid_request` で拒否してWAVを作らなかった。正式リリースは保留。 [ローカルMCPの説明](read/ja/sdk/portable-dsp/README.md)

次はMusic GenerationのHarmonyに和声的短音階を加え、既存の調と音階との整合性を照合する。

## ゲインの変更をWAVのJSONプログラムで指定する

developのbdd982acから、`note-gain` をWAVレンダラーの3つの記述モードに追加した。Windowsで新旧3種類のライブラリを使い、12件が通過した。対応ライブラリのPCM16はフレーム1で8192、リリース中のフレーム5で4096。1フレームと8フレームの処理単位でWAVは全バイト一致した。旧ライブラリや不正なイベントではWAVを公開しない。正式リリースは保留。 [WAVプログラムの説明](read/ja/sdk/portable-dsp/README.md)

次はローカルMCPにも同じ対応確認をつなぎ、ツール一覧と実行結果を新旧ライブラリで比較する。

## 独立Pythonから発音中のノートのゲインを変える

developの1d9e5949から、単音とボイスプールで `SineEvent(..., "note-gain", ..., linear_gain=.25)` を使えるようにした。Windowsで単音8件、プール5件、既存WAV9件が通過。オプションの旧ライブラリを用いるWAV比較1件は今回の実行では省略。変更フレームで処理を分割してもプールのFloat32が完全に一致した。イベント追加前のDLLでは拒否後も音声と発音状態を保持した。正式リリースは保留。 [PythonのStandaloneガイド](read/ja/sdk/portable-dsp/README.md)

次は、ライブラリでゲイン操作を検証してから、WAVのJSON入力に使えるイベントとして公開する。

## Cから発音中のノートのゲインを変える

developの16c37610から、既存のCイベントの `kind` に `PORTABLE_DSP_C_SINE_NOTE_GAIN` を追加した。Windowsでランタイム14件とインストール済みライブラリを使う独立Cプロジェクト1件が通過。新旧のDLLで公開関数40件が一致した。旧ABI 1 DLLで新イベントを試すと拒否され、バッファーと音源状態を保持した。正式リリースは保留。 [Cのイベント宣言](../sdk/portable-dsp/include/portable_dsp/c_api.h)

次はPythonの独立音源とボイスプールで同じ操作を使い、処理単位を変えた場合と旧DLLを照合する。

## 発音中のノートのゲインをサンプル位置で変える

developの3950f536から、独立C++のSine VoiceとVoice Poolに `note_gain` を追加した。指定したノートの振幅を発音中に変更し、他の声部と発振器の位相を保持する。Windowsでランタイム14件とインストール済みC++サンプル3件が通過。実測はフレーム1・3・5で0.250・−0.250・0.125。従来の4小節の試聴WAVも全バイト一致した。正式リリースは保留。 [独立C++の実測例](read/ja/sdk/portable-dsp/README.md#standalone-sine-note-gain)

次はC ABIから同じイベントを送り、インストール済みCの例とDLLの公開シンボルを照合する。

## 主音とモードを指定して4小節を作る

developの4accfa17から、作曲例で `--key` と `--mode` を選べるようにした。Windowsのソースと隔離済みnpm・wheelで各5件が通過。D♭メジャーはD♭・B♭m・G♭・D♭、EナチュラルマイナーはEm・C・Am・Emになり、ルートの変化をMIDI音高で照合した。両SDKで各Coreが全バイト一致し、Validatorの診断は0件。既存の調と衝突する場合は出力を作らず、入力を保持した。正式リリースは保留。 [調を指定する作曲例](MUSIC_GENERATION_ENGINE.ja.md#compose-four-bars-offline)

次は、独立C++ランタイムで発音中のノートだけにゲインを指定できるようにし、他の声部や位相への影響を照合する。

## 生成した2つのスコアを図で比較する

developのe942586bから、保存済みのCoreを読み、コードと3トラックのイベントを描く例を追加した。Windowsで2回生成したSVGが全バイト一致。両方のコード名8件、メロディーとベースの音名40件、ドラム72打を照合し、第2・第3小節のコードの違いを確認した。実際にレンダリングして表示を確認し、四言語の資料に掲載した。正式リリースは保留。 [比較図と再生成手順](MUSIC_GENERATION_ENGINE.ja.md#compose-four-bars-offline)

次は4小節作曲例で主音とモードを選べるようにし、フラット系の調とナチュラルマイナーを照合する。

## 既定とシード付きの4小節を試聴する

developの206ed578から、試聴例に `--bars 4` を追加した。Windowsで試聴試験4件が通過。既定・シード付きとも、3パートの計112イベントを48 kHzの308571ステレオフレームに書き出した。各バージョンを257と4096フレームの処理単位で比較し、WAVが全バイト一致した。各小節の末尾1フレームはPCM16で無音。正式リリースは保留。 [4小節をWAVにする手順](MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

次は、実際に生成した2つのCoreからコード・メロディー・ベース・ドラムの位置を読み、変わった小節を図で比較する。

## コード進行から4小節をオフラインで編曲する

developの7204ddfdから、Harmonyが生成したコードを保存し、その位置とルートをMelody・Bass・Rhythmに渡す例を追加した。関連試験4件はWindowsでソースと隔離済みnpm・wheelのそれぞれで通過。既定ではC・F・G・C、`--seed 4 --ending plagal` ではC・Dm・F・C。どちらも両SDKでCoreが全バイト一致し、Validatorの診断は0件。最後のドラムクリップを無効にした場合は途中結果を出さず、入力も保持した。正式リリースは保留。 [4小節の作曲例と処理図](MUSIC_GENERATION_ENGINE.ja.md#compose-four-bars-offline)

次は、同じ4小節を独立Portable DSPで試聴できるようにする。

## 独立DSPで設計した係数をOSTFでも使う

developの6e83bd5dから、独立ライブラリで設計した20 Hzの一次ハイパスを既存の `biquad` ノードに入れる例を追加した。Windowsで48 kHzのステレオ4800フレームを処理し、両SDKのFloat64出力は全バイト一致。Float32に丸めた出力はC ABIの独立Biquadとも全バイト一致した。2回の実行でOSTFPと前後のPCMが一致し、Validatorの診断は0件。正式リリースは保留。 [連携例と処理図](read/ja/sdk/portable-dsp/README.md#high-pass-biquad-project)

次は、Harmonyの4小節を生成してから、そのコードをもとにMelody・Bass・Rhythmをまとめて作る例を続ける。

## 制作セッション付きOSTFPに3/4のPhraseを保存する

developの0567f4b9から、ルーティングを含む3/4の入力サンプルを追加した。Windowsの生成試験がJavaScriptとPythonで24件ずつ通過。保存後はSource Tick 1440に始まるメロディー3音、ベース2音、ドラム9打を再読込し、全3トラックのマスターへのルート、添付の `settings.txt`、ZIP内のパスを照合した。両SDKのOSTFPは6219バイトで一致し、入力・出力のValidatorの診断は0件。正式リリースは保留。 [3/4のOSTFPサンプル](../examples/sdk/phrase-routing-waltz.ostfp)

次は独立ライブラリで得た一次ハイパス係数を既存のPortable DSP Biquadノードに渡し、ネイティブと両SDKの処理結果を照合する。

## ドラムの確認音を加えて3パートを試聴する

developの9ced72a1から、`--drum-cues` でSound Slot IDに対応する確認音を追加できるようにした。Windowsで試聴試験3件が通過し、3/4の2小節のドラム18打をサンプル位置と照合した。メロディー6音・ベース4音・ドラム18打を含む48 kHzのステレオWAVは、257と4096フレームの処理単位で全バイト一致した。割り当てのないSound Slotは出力を作る前に拒否する。前工程のnpm・wheelを隔離したローカル検証も通過した。正式リリースは保留。 [ドラムの試聴例](MUSIC_GENERATION_ENGINE.ja.md#audition-three-parts-with-drums)

次は、3/4のPhraseを制作セッション付きのOSTFPに反映し、ミキサーのルートと素材の保存結果を照合する。

## 固定3/4の2小節を生成して試聴する

developのc02091d1から、表示用の小節番号が1の3/4スコアを追加した。Windowsの2小節生成試験と試聴試験で、既存の4/4と新しい3/4を確認。3/4では両SDKが同じCoreを保存し、Validatorの診断は0件。音程のある2パートを48 kHzでレンダリングすると第2小節は77143フレームから始まり、全体は154286フレームだった。257・4096フレームの処理単位でPCM16ステレオWAVが全バイト一致した。正式リリースは保留。 [3/4の入力スコア](../examples/sdk/phrase-two-bars-waltz.ostf)

同じ2小節生成試験を、作業ツリーのSDKを外して個別にインストールしたnpmパッケージとPython wheelでも実行し、2件の成功を確認した。

次は、生成されたドラム3スロットにデモ用の音を明示的に割り当て、3パートを一緒に確認できる試聴例を作る。

## 固定3/4のドラムを生成し、3パートを一度に保存する

developの2c89650aから、固定3/4で八分音符6枠のRhythmと、Melody・Bass・RhythmをまとめるPhraseに対応した。WindowsでJavaScript 118件とPython 105件が通過。480 PPQの例を読み直すと、Source Tick 1440にメロディー3音、ベース2音、ドラム9打が始まる。範囲外の8分音符位置6は拒否した。両SDKの出力Coreは2134バイト、スコアのみのOSTFPは2759バイトでそれぞれ一致し、両Validatorの診断は0件。ルーティングを含む3/4のプロジェクトは今回未確認。正式リリースは保留。 [Rhythm API](read/ja/sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Phrase API](read/ja/sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

次は固定3/4の2小節を続けて生成し、Portable DSPでの試聴まで接続する。

## 固定3/4のBassに2つのノートを置く

developのe933b2e8から、480 PPQでルートを1440から2400、第5音を2400から2880に置く例を追加した。WindowsでTypeScriptビルド、JavaScript 117件、Python 104件が通過。外部Providerが2枠に音高を割り当てることと、3枠の応答が拒否されることを確認した。両言語のCoreは970バイトで一致し、Validatorの診断は0件。正式リリースは保留。 [Bass APIと実行例](read/ja/sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

次は同じ固定3/4で、既存のドラムキットを使うRhythmを生成できるようにする。

## 固定3/4のメロディーを既存クリップに生成する

developの464734a5から、Melodyは固定3/4で1拍に1ノートを提案できるようになった。WindowsでJavaScript 116件とPython 103件が通過。960 PPQの例では、Source Tick 2880・3840・4800にド・ミ・ソが入り、クリップ内の開始位置は480・1440・2400。Providerの3つの音高選択を受理し、4つ渡された場合は拒否した。両言語のCoreは1039バイトで一致し、Validatorの診断は0件だった。正式リリースは保留。 [Melody APIと実行例](read/ja/sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

次は固定3/4のBassで、ルート音を2拍、5度を1拍に置くレシピを検証する。

## 固定3/4をローカルHarmony Providerに渡す

developのd228c51cから、JavaScriptとPythonのホスト例に `--waltz` を追加した。Windowsで4件のProvider試験が通過。試験用ワーカーは960 PPQ、1小節2880 Tick、シード9を確認した。付属ワーカーでも両ホストが、0・2880・5760・8640にC・Dm・F・Gを保存し、CoreのSHA-256が一致した。正式リリースは保留。 [Providerの実行例](MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

次はMelodyの小節境界と音符の組み立てを調べ、固定3/4の1小節生成を追加する。

## PCM16 WAVのフィルター処理前後を独立に測る

developの9c835915から、一次ハイパスで生成したWAVを別の検査ツールで比較できるようにした。Windowsで新旧DLLのstdioと独立検査を合わせた試験が通過。48 kHzで一定の左入力0.25に20 Hzのフィルターを適用し、25 msと75 msからの窓で出力ピークはそれぞれ約0.010803と0.000031。4つの1200フレーム窓と最後の1フレームを実際のPCMと照合した。元のWAVは全バイトが一致した。正式リリースは保留。 [測定手順と結果](../sdk/portable-dsp/README.md#standalone-high-pass-measurement)

次は、JavaScriptとPythonのHarmony Providerホストが固定3/4の小節長を同じワーカーへ渡し、同じCoreを保存することを検証する。

## ローカルMCPから一次ハイパスを呼び出す

developのba903685から、必要なネイティブ関数を備える場合に `portable_dsp_wav_high_pass` を公開した。Windowsの新旧DLLでstdio試験が通過。新DLLのWAVは直接CLIと全バイトが一致し、ナイキスト周波数を指定した依頼や不正なファイル名は拒否した。旧DLLは従来のツールを列挙し、ハイパスの呼び出しには `unknown_tool` を返した。正式リリースは保留。 [ローカルMCPの呼び出し例](../sdk/portable-dsp/README.md#standalone-high-pass-over-mcp)

次はWAV検査ツールにつなぎ、一定の入力に対するDC成分の減衰を実測する。

## 一次ハイパスをPCM16 WAVに適用する

developの3f9dc69dから、独立WAVコマンドで一次ハイパスを指定できるようにした。Windowsで新しいWAV試験3件とローパスの回帰試験5件が通過。48 kHzの入力に12 kHzの設定を使い、出力は左右が±4096、0、∓4096の3フレーム。処理単位1・2・3で全バイトが一致し、不正なカットオフや係数設計を備える前のDLLでは新しいWAVが作られなかった。正式リリースは保留。 [WAVコマンド](../sdk/portable-dsp/README.md#standalone-high-pass-wav)

次は、対応DLLを読み込んだ場合だけローカルMCPで同じWAV処理を使えるようにする。

## 独立Pythonアプリから一次ハイパスの係数を取得する

developの8f99b9e1から、Pythonで独立Cライブラリに係数を問い合わせ、既存のBiquadに渡せるようにした。Windowsの新DLLで試験6件が通過し、4800フレームのFloat32出力は257と1024フレームの処理単位で一致した。旧DLLでは追加関数がない旨を報告し、係数を直接渡す従来の処理は通過した。旧DLLの試験は5件通過、1件は対象外。正式リリースは保留。 [Pythonバインディング](../sdk/portable-dsp/examples/c-api/portable_dsp_biquad.py)

次は独立PCM16 WAVコマンドでカットオフを指定し、ファイルの読み書きとブロック間の連続性を検証する。

## 独立C APIから一次ハイパスを設定する

developの492ff6beから、Cで一次ハイパスの係数を取得し、既存のBiquadへ渡せるようにした。Windowsでネイティブ試験14件とインストール済みのC使用例が通過。不正な指定では出力の係数が保持された。DLLの公開関数は従来の39個を保持し、追加は1個。ABI 1の範囲で、ほかの環境での確認は未実施。正式リリースは保留。 [C APIの呼び出し方](read/ja/sdk/portable-dsp/README.md#streaming-dc-block)

次は独立Python使用例から係数を取得し、現在と従来の両方のDLLで動作を確認する。

## ストリーミング音声のDC成分を抑える

developの73939c58から、既存のBiquadで使える一次ハイパスの係数設計を独立C++ APIに追加した。WindowsのClang 23.1.6でネイティブ試験14件と、インストール済みライブラリを使う例が通過。48 kHz、カットオフ20 Hzで一定のステレオ入力を処理し、100 ms後の左右は約8.73×10⁻⁷と−4.36×10⁻⁷だった。257と1024フレームの処理単位で全サンプルが一致した。仕様上のDSPグラフには変更を加えていない。ほかのツールチェーンでの確認は今後の工程。正式リリースは保留。 [C++の使用例](read/ja/sdk/portable-dsp/README.md#streaming-dc-block)

次は係数設計をC ABIの追加関数で公開し、既存のBiquad処理でそのまま利用できることを確認する。

## 3/4のHarmonyを独立Portable DSPで試聴する

developの0b27a57eから、3/4の第2小節の途中で120 BPMから90 BPMに変わる試聴例を追加した。Windowsで試聴例の試験4件が通過。48 kHzで開始フレーム0・72000・156000・252000を確認し、インストール済みのC ABIで348000フレームのPCM16ステレオWAVを生成した。257と4096フレームの処理単位で全バイトが一致した。他環境での試聴は未確認。正式リリースは保留。 [WAVの再現手順](MUSIC_GENERATION_ENGINE.ja.md#audition-generated-harmony)

次は独立ランタイムのストリーミング向けDC除去を調査し、WAV全体の平均を引く既存処理との用途の違いを確認する。

## 固定3/4のHarmonyを4小節生成する

developの7bb0c278から、Harmony生成はSource Tick 0の拍子を読み、固定3/4または4/4の小節を4つ使う。WindowsでTypeScriptビルド、JavaScript 115件、Python 102件が通過。480・960 PPQでコードの長さと保存後の位置を照合し、途中で拍子が変わるケースと小節先頭からずれる依頼を拒否した。両言語の `--waltz` の例で、960 PPQの0・2880・5760・8640にC・F・G・Cを再読込した。Melody・Bass・Rhythm・Phraseは固定4/4の範囲。正式リリースは保留。 [Harmony API](read/ja/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

次は3/4のコード進行を独立Portable DSPで試聴し、処理単位を変えてもWAVのバイト列が一致することを確認する。

## 生成位置と表示用の小節番号を分ける

developの7e334414から、継承するComplete Manual第26節に合わせ、Harmonyと各パートの生成位置をSource Tick 0から計算した。WindowsでTypeScriptビルド、JavaScript 114件、Python 101件が通過。小節番号を1に設定したCoreで、Harmonyは0、Phraseの3パートは1920に生成され、1 Tickずらした依頼は拒否された。生成済みCoreを読み直して小節番号も保持されたことを確認した。API索引と対象の4言語版も検証した。他環境での実行は未確認。正式リリースは保留。 [生成位置と小節番号](MUSIC_GENERATION_ENGINE.ja.md#generation-bar-numbering)

次はHarmonyの四小節生成を固定3/4へ拡張し、既存の4/4と照合する。

## 両言語のホストからローカルProviderへシードを渡す

developの91b85cc9から、JavaScriptとPythonのホスト例で `--seed 9` を指定し、同じワーカーにシードを渡せるようにした。WindowsでProvider試験3件が通過。両方の出力はC・Dm・F・Gで、CoreのSHA-256も一致した。シードを省略した従来例と、相関ID不一致などの拒否も確認した。正式リリースは保留。 [ローカルProviderの実行例](MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

次は生成時の拍子の対応を広げる前に、`barOrigin` の扱いを修正する。継承仕様のComplete Manual第26節では表示用の小節番号を表すが、Windowsの両SDKで `barOrigin: 1` のときにSource Tick 0が拒否され、1が小節の先頭として受理される不一致を再現した。

## Harmonyのコード進行をシードで選ぶ

developの726c1ccfから、Harmonyの依頼とProviderの入力に任意の32ビットシードを追加した。Cメジャーの `--plagal-ending --seed 4` はC・Dm・F・C。WindowsでJavaScript 113件とPython 100件が通過し、TypeScriptの追加確認で負のゼロから0への正規化も照合した。同じ設定のCoreは両SDKで879バイトが一致、Validatorの診断は0件。既存OSTFPでも同じ進行を再読込できた。両SDKで不正なシードと採用時の不一致を拒否した。Coreの保存形式は従来どおり。正式リリースは保留。 [シード指定の使い方](MUSIC_GENERATION_ENGINE.ja.md)

次はローカルの別プロセスProviderへもシードを渡し、2言語のホストが同じ結果を確認できるようにする。

## tanh処理前後を独立WAV検査で照合する

developの26ae1c00から、ローカルMCPのtanh処理と独立WAV検査をつなげた。Windowsで新DLLとハードクリップのみの旧DLLを使う試験が通過した。新DLLの処理結果は、3フレームを2と1フレームの窓で比較できる。最初の窓の左ピークは約0.74985、RMSは約0.63378で、WAVから読んだPCMで照合した。元WAVは全バイト一致。GitHub Actions 47486504937で前工程のDSP・CLAPジョブを確認した。正式リリースは保留。 [独立検査の例](read/ja/sdk/portable-dsp/README.md#compare-standalone-tanh-saturation)

次はMusic Generation EngineのHarmonyで、同じシードから同じ候補を生成し、候補の採用時にもシードを照合する。

## ローカルMCPにtanhサチュレーションを追加する

developの2a6b768dから、インストール済みライブラリが提供する場合に `portable_dsp_wav_tanh_saturation` を公開した。Windowsでtanh対応・ハードクリップのみ・両方を備える前の3種類のDLLを使って試験した。新しいtanh経路は、処理単位を変えた直接CLIと全バイト一致。旧ライブラリでの非公開、不正な上限の拒否、既存WAVの非上書きも確認した。正式リリースは保留。 [MCPの呼び出し例](read/ja/sdk/portable-dsp/README.md#standalone-tanh-saturation-over-mcp)

次はtanhの出力を独立WAV検査につなぎ、ピークとRMSをPCMの実測値と照合する。

## tanhサチュレーションをPCM16 WAVに適用する

developの9beb5812から、独立tanh処理をPCM16 WAVに適用するCLIと機械可読の説明を追加した。WindowsでtanhのWAV試験2件、既存ハードクリップWAV 3件、ローカルMCPの回帰試験が通過した。設定drive 2、ceiling 0.5、mix 0.5で±20,439・±10,335・±5,834を測定し、1と2フレームの処理単位で全バイトが一致した。tanhを備える前のDLLや不正な混合比ではWAVを作らなかった。正式リリースは保留。 [tanh WAV CLIの手順](read/ja/sdk/portable-dsp/README.md#standalone-tanh-saturation-wav)

次は、ライブラリが対応する場合にだけローカルMCPからtanhのWAV処理を利用できるようにする。

## ハードクリップとtanhの入出力を図で比較する

developの686ed2a8から、同じインストール済みFloat32ライブラリで−1〜＋1の257点を実測し、原音・ハードクリップ・tanhのSVGを作成する手順を追加した。入力0.25はハードクリップで0.375、tanhで約0.315398544だった。tanhの独立した指数式との最大絶対誤差は約2.97×10⁻⁸。Windowsで同じSVGを2回生成して全バイト一致、3本の曲線に各257点を確認した。5つのREADMEから図へのリンクを照合し、レンダリングも確認した。正式リリースは保留。 [実測カーブと再現コマンド](read/ja/sdk/portable-dsp/README.md#measured-saturation-curves)

次は既存のPCM16処理を再利用して、tanhのWAV CLIと機械可読の入出力を追加する。

## 独立Pythonからtanhサチュレーションを使う

developの6baa8c43から、Pythonの `TanhSaturator` を追加した。Windowsで新旧のインストール済みDLLを使い、tanh 3件・ハードクリップ3件・WAV 3件が通過した。作例の設定で入力±0.25に対して約±0.315398544を確認。旧DLLではtanhを利用できないことを通知し、ハードクリップは実行できた。GitHub Actions 47485400039の独立DSPとCLAPジョブも成功している。全資料チェックには別途未翻訳が残る。正式リリースは保留。 [Pythonの利用方法](read/ja/sdk/portable-dsp/README.md#standalone-tanh-saturation)

次は同じインストール済みライブラリで両処理の入出力を測り、カーブをSVGで比較できるようにする。

## 独立C APIからtanhサチュレーションを呼ぶ

developの0ba6b21eから、`portable_dsp_c_process_tanh_saturation` をABI 1へ追加した。WindowsでネイティブCTest 14件と、独立インストールしたCのCTest 1件が通過。入力±0.25の対称性、空バッファーの扱い、非有限値を含むときの入力保持を確認した。既存の38公開関数を維持し、新関数だけを追加した。正式リリースは保留。 [Cで使う手順](read/ja/sdk/portable-dsp/README.md#standalone-tanh-saturation)

次はPythonから実行し、インストールしたハードクリップとtanhの入出力カーブを実測する。

## 独立C++ライブラリにtanhサチュレーションを追加する

developの158df102から、ウェット信号にtanhカーブを適用し、原音の混合比を指定できる処理を追加した。Windows Clang 23.1.6でネイティブCTest 14件、独立インストールしたハードクリップとtanhのCTest 2件が通過。tanhのステレオ試聴用サンプル値は±0.7498323、±0.3153985、±0.1780293だった。同一ビルド内の分割処理、チャンネル別のバッファー、非有限値を含むときの処理停止も確認した。正式リリースは保留。 [C++の設定と実行例](read/ja/sdk/portable-dsp/README.md#standalone-tanh-saturation)

次は独立tanh処理をC ABIに追加し、既存の利用側との互換性を照合する。

## ハードクリップ前後のピークとRMSを別のツールで比較する

developの116936e7から、ハードクリップで作ったWAVを別プロセスの検査ツールに渡し、同じフレーム範囲のピークとRMSを返す作例を追加した。Windowsで新旧DLLのローカルMCP試験が通過。新DLLのステレオ試験では先頭2フレームの左ピークが1.0から0.75、RMSが0.790569から0.637377に変化し、最後の1フレームも別窓で比較した。元WAVは全バイト一致。GitHub Actions 47484790251では直前のPythonバインディングを含む3 OSの独立DSPジョブが通過した。正式リリースは保留。 [処理・計測の実行例](read/ja/sdk/portable-dsp/README.md#compare-standalone-hard-clip)

次はFloat32の入出力検証と原音の混合処理を再利用し、独立C++のtanhサチュレーションを追加する。

## ローカルMCPからハードクリップを呼ぶ

developのe75a9e06から、独立Cライブラリがハードクリップを提供する場合に、ローカルMCPの `portable_dsp_wav_hard_clip` が使えるようになった。Windowsで新旧3種類のDLLを試し、新DLLは処理単位を変えた直接CLIと同じWAVとメタデータを返した。不正な上限、既存ファイルの上書き拒否、旧DLLでツールを公開しないことも確認した。正式リリースは保留。 [ローカルMCPによる呼び出し](read/ja/sdk/portable-dsp/README.md#standalone-hard-clip-over-mcp)

次は処理前後を独立のWAV検査ツールに渡し、ピークとRMSの変化を照合する。

## PCM16 WAVにハードクリップをかける

developのfb5bc8afから、PCM16 WAVを独立Portable DSPでハードクリップし、設定と結果をJSONで確認できるCLIを追加した。WindowsでWAV試験3件と基礎ラッパー試験3件が通過した。drive 2、ceiling 0.5、mix 0.5で±24,576・±12,288・±6,144のサンプルが、1・2・4,096フレームの3種類の処理単位で一致した。途中で切れたWAVを拒否した場合の出力なし、元ファイルの保持、既存出力の非上書きも確認した。正式リリースは保留。 [WAV CLIの使い方](read/ja/sdk/portable-dsp/README.md#standalone-hard-clip-wav)

次は、インストール済みライブラリに該当関数がある場合だけ、この処理をローカルMCPの機能一覧に出す。

## 独立Pythonからハードクリップを使う

developの675b2d3fから、Python標準ライブラリだけでインストール済みPortable DSPのハードクリップを呼ぶ例を追加した。Windowsのハードクリップ3件・ゲイン4件が通過した。Float32バッファーの指定部分だけが変わり、不正な入力では書き換えず、既存DLLでは関数がないことを明示して、従来のゲインは使えた。正式リリースは保留。 [Pythonの利用例](read/ja/sdk/portable-dsp/README.md#standalone-hard-clip)

次はPCM16 WAVを処理するCLIを追加し、同じ処理の出力と説明を外部ツールから利用できるようにする。

## 独立C APIにハードクリップを追加する

developの4e14884cから、Cの `portable_dsp_c_process_hard_clip` を追加した。WindowsでネイティブCTest 13件と、独立インストールしたCコンシューマーのCTest 1件が通過した。ステレオ出力、不正な上限、非有限値を含むときの入力保持を確認した。既存の37公開関数を維持し、新関数だけを追加した。ABIは引き続き1。PythonバインディングとホストCIは別途確認する。正式リリースは保留。 [C APIと設定](read/ja/sdk/portable-dsp/README.md#standalone-hard-clip)

次は独立Pythonラッパーから呼び出し、旧ライブラリの扱いとバッファー境界を確認する。

## 独立Portable DSPでウェット信号をハードクリップする

developのa5cc9622から、ドライブ、ウェット上限、原音との混合を指定できるC++処理を追加した。WindowsのClang 23.1.6でネイティブCTest 13件と、インストールしたライブラリを使う単体C++のCTestが通過した。しきい値、ブロック分割、チャンネル別の入出力、非有限値を含むときの入力保持を確認した。試験例の設定では入力±1が±0.75になった。別途、参照リンク再生成後のGitHub Actions 47483668296で3 OSの独立SDKパッケージ試験が成功した。Ubuntuの全資料チェックには未翻訳項目が残る。正式リリースは保留。 [ハードクリップの利用手順](read/ja/sdk/portable-dsp/README.md#standalone-hard-clip)

次は同じ処理をC ABIから利用できるようにし、既存エクスポートとの互換性を照合する。

## 生成した2小節のメロディーとベースを試聴する

developの5542fba9から、生成後のCoreのリード8音・ベース6音をサンプル位置に変換し、独立Portable DSPでWAVにする作例を追加した。112 BPMで2小節目は102,857フレームから始まり、48 kHzステレオPCM16で全205,714フレーム。257・4,096フレームの処理単位で全バイトが一致し、各小節末は無音だった。WindowsでHarmonyとPhraseの試聴テスト5件が通過し、空のCoreでは出力しないことを確認した。実DAWと他のOSは未検証。正式リリースは保留。 [2パートの試聴手順](MUSIC_GENERATION_ENGINE.ja.md#audition-generated-phrase)

次は独立Portable DSPのハードクリップを実装し、Float32のしきい値と分割処理を検証する。

## MCPがライブラリごとに即時停止を公開する

developのfeb5940cから、ローカルMCPの単音・ディレイセンド・複音のツールが、共有ライブラリの実際の停止動作を調べて `note-choke` を公開する。Windowsで新DLL、停止イベント追加前の複音DLL、単音のみの旧DLLを照合した。新DLLの3ツールはフレーム3から無音のPCM16を返し、旧DLLではスキーマに出さず、要求を `invalid_request` としてWAVを作らず拒否した。リモート接続、実DAW、他OSは未検証。正式リリースは保留。 [ローカルMCPの利用手順](read/ja/sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

次は再生成後の配布CIを確認し、生成したPhraseのメロディーとベースを独立Portable DSPで試聴する作例を進める。

## Phrase APIリファレンスから2小節の実行例を開く

developの8e306e67から、JavaScript・TypeScript・PythonのPhrase APIリファレンスと4言語版を再生成した。作例の追加後、CIでは索引に残っていた旧サンプルへのリンクを検出していた。ローカルでAPI索引の照合と、対象168ページ・195図・2,538翻訳項目の検証が通過した。このコミットのホストCIは確認待ち。正式リリースは保留。 [2小節の作例](MUSIC_GENERATION_ENGINE.ja.md#sequence-two-phrase-bars)

次はMCPの機能一覧を、共有ライブラリが実際に処理できる即時停止イベントに合わせる。

## WAVの発音プログラムで即時停止を使う

developの715593a5から、発音JSONの `note-choke` をWAV出力に反映し、`--describe LIBRARY` で実際の共有ライブラリが処理できるイベントを確認できるようにした。WindowsのWAV試験10件と既存MCP回帰が通過した。新DLLではフレーム3から停止し、旧DLLを指定した説明は従来のイベントだけを表示し、処理を拒否したときもWAVを作らなかった。MCPでの動的公開は後続。2小節作例を追加した後のCIでは参照索引の再生成が必要と判明した。正式リリースは保留。 [WAVの利用手順](read/ja/sdk/portable-dsp/README.md#sine-voice-program-wav)

次は新しい作例を含めてAPI参照を再生成し、続けてMCPの機能一覧にライブラリごとの対応を反映する。

## 独立Python音源からノートを即時停止する

developの5154f817から、Pythonの `SineEvent` に `note-choke` を追加した。Windowsで単音6件・複音4件・既存WAV 8件が通過した。リリース中の音を指定フレームで止め、1ボイスのプールでは同じフレームで次の音を鳴らせることを確認した。旧ABI 1 DLLは出力を変更せずに拒否し、その後は従来のノートで処理を続けられた。WAVのJSONとMCPでのイベント公開、CLAPへの接続は後続。正式リリースは保留。 [独立Pythonの利用手順](read/ja/sdk/portable-dsp/README.md#python-sine-voice)

次は、別途インストールされた共有ライブラリがこのイベントを扱えるかを、利用中の音源に触れずに判定できるようにする。

## インストール済みSDKで2小節の作例を検証する

developのd2fd1badから、2小節の実行例をnpmパッケージとPython wheelの独立インストール先で動かす試験を配布検証に追加した。Windowsのローカル配布検証は最後まで通過し、出力バイトの一致と2小節目が失敗したときの出力停止を確認した。前工程のGitHub Actions 47481816902ではWindows CLAP検証と3 OSの独立SDKパッケージ試験が成功した。今回追加した作例のホストCIは結果待ちで、Ubuntuの全資料チェックには別途未翻訳項目が残る。正式リリースは保留。 [CIの結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47481816902)

次は独立Portable DSPのPythonラッパーでノート即時停止を検証する。

## C ABIからもノートを即時停止する

developのc5acbae0から、Cの単音・複音音源に `PORTABLE_DSP_C_SINE_NOTE_CHOKE` を追加した。WindowsでネイティブCTest 12件とPythonの既存WAV試験8件が通過した。Cの例で指定位置からの無音化、同じフレームでの空きボイス再利用、ゲインが0以外の入力の拒否を確認した。新旧DLLの公開関数37個は一致した。以前のDLLは新イベントを出力を書き換えずに拒否し、更新版では3フレーム目から停止した。PythonラッパーとCLAPアダプターへの接続、他OSの検証は後続。正式リリースは保留。 [Cで音源を使う手順](read/ja/sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

次は独立Pythonラッパーに同じイベントを追加する。

## 独立C++音源にノートの即時停止を追加する

developのf3e9f611から、音源の `note_choke` で指定したノートを発音中・リリース中ともサンプルフレーム単位で即座に止められる。プールは空いたボイスを同じフレームの後続イベントで再利用する。WindowsのClang 23.1.6でC ABIの既存例を含むCTest 12件が通過し、停止位置、別IDの扱い、不正入力時の保持、1ボイスの再利用を確認した。C ABIとCLAPでの即時停止、他OSの結果は別工程。正式リリースは保留。 [独立C++ APIの使い方](read/ja/sdk/portable-dsp/README.md#sine-voice-pool)

次は既存のC ABIと互換性を保ったまま、このイベントを追加する。

## 1小節のPhraseを2小節のアレンジにつなぐ

developの14891bd2から、CとFの小節を順に生成するCore用の実行例を追加した。各小節のリード・ベース・ドラムは別の空クリップに入り、1小節目の検証済みCoreから2小節目を生成する。Windowsで両SDKの出力は4,311バイトで一致し、Core Validatorは診断0件。両言語を使う試験2件で、合計38イベントの位置と、2小節目の無効なクリップでは途中のCoreが出力されないことを確認した。複数小節のOSTFPトランザクションとライブ外部Providerは別工程。正式リリースは保留。 [2小節の実行例](MUSIC_GENERATION_ENGINE.ja.md#sequence-two-phrase-bars)

次はWindowsのCLAP・SDK配布CIを確認し、2小節の作例を独立インストールしたSDKでも検証する。

## WindowsのCLAPビルドとHarmonyの改行別照合を修正する

developのcebae3aeで、GitHub ActionsのUbuntu・Windows・macOSの独立WAVジョブがすべて成功した。以前のWindows CIで見つかったCLAP参照ホストのコンパイル失敗は、Windowsヘッダーのマクロ展開を無効にして修正した。手元のWindows ClangでCLAP CTest 8件と、8ボイス音源の独立検証33件が通過し、独立検証は11件スキップ、警告0件。Harmonyのバイト照合は、改行を保存するSDKの動作に合わせ、LFの879バイトとCRLFの895バイトを両方確認するようにした。JavaScriptとPythonの対象試験は各17件通過した。修正後のホストCIは確認中。別の全言語資料チェックには未翻訳項目が残る。正式リリースは保留。 [独立WAVのCI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47481581072)

次は修正後のWindowsの結果を確認し、1小節のPhrase候補を複数小節に安全につなぐ条件を既存APIで調べる。

## WindowsとmacOSのCIで単体ZIPからWAV合成を検証する

developの0b07f9d5から、WindowsとmacOSにも単体ソースZIPを展開し、インストールしたC ABIでWAV合成を検証するジョブを追加した。Windowsの手元環境ではClang 23.1.6とMinGW向けDLL名を使い、ワークフローと同じ工程で8件が通過した。GitHub Actionsの47479999418では既存Ubuntuの単体ZIP・WAV・MCPジョブの成功を確認した。追加したホスト側MSVC・macOSは結果待ち。別のWindows CLAP検証では `windows.h` を含む参照ホストの `std::min` 3箇所でコンパイルに失敗している。正式リリースは保留。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47479999418/job/145548411275)

次は `sdk/portable-dsp/examples/clap/host_test.cpp` のWindowsビルドを修正し、GitHub ActionsのWAVとCLAPの結果を確認する。

## WAV合成のイベント領域をブロック単位で確保する

developのdd5d55d7から、独立Portable DSPのWAVレンダラーが発音イベントの最も多いブロックに合わせてネイティブ領域を確保するようにした。Windowsで、分散した1,024イベントが4,096バイトでは旧実装で拒否されることを再現した。修正後は16と64フレームの処理単位で期待どおりのPCMが一致し、同じイベントを1ブロックに詰めると出力を作らず拒否した。WAVテスト8件とローカルMCPの回帰試験が通過した。2種類の試聴WAVも4,096バイトで以前と同じSHA-256になった。他のOSと実DAWは未検証。正式リリースは保留。 [独立DSPのWAV合成手順](read/ja/sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

次は各OSのCIでインストール済みPortable DSPから同じWAV試験が実行されているかを調べ、未設定の箇所を補う。

## 終止形と調を選んでPortable DSPで試聴する

developの9438ecedから、試聴サンプルに `--ending` と `--mode` を追加した。Windowsの試聴テスト3件が通過し、独立Portable DSPのC ABIでC・Am・F・CとAm・F・Dm・Amをそれぞれ48 kHz、8秒のステレオPCM16 WAVにした。各WAVは257と4,096フレーム処理で全バイト一致し、全小節末で無音を確認した。既定のC・F・G・Cも以前と同じSHA-256だった。旧手順の4,096バイト制限ではこの環境のプール初期化が失敗したため、動作確認した65,536バイトに手順を更新した。他のOSと実DAWは未検証。正式リリースは保留。 [試聴の再現手順](MUSIC_GENERATION_ENGINE.ja.md#audition-generated-harmony)

次は `sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py` で、1ブロックに実際に集中するイベント数を求め、長く疎な発音プログラムを同じメモリ制限で処理できるようにする。

## 和声候補で下属和音から主和音に着地する

developの4225d969から、Harmonyの `ending` に `plagal` を追加した。内蔵の進行はCメジャーでC・Am・F・C、AナチュラルマイナーでAm・F・Dm・Am。内蔵・カスタムProviderとも、候補生成時と適用時に第3小節の下属和音、第4小節の主和音を確認する。WindowsでTypeScriptのビルドとJavaScript 112件、Python 99件が通過した。両SDKのCore出力は879バイトで一致し、Validatorの診断は0件。既存OSTFPの実行例でも両言語で同じ和音と位置を再読込した。ライブAI接続と実DAWは未検証。正式リリースは保留。 [和声生成の手順](MUSIC_GENERATION_ENGINE.ja.md)

次は `examples/sdk/preview-generated-harmony.py` で終止形とモードを選び、独立Portable DSPのWAVで聴き比べられるようにする。

## 単体ソースZIPからCLAPのビルドまで検証する

developの7b9e8d47から作った単体ZIPは107ファイル。収録ファイルのチェックサムとREADMEの31種類のローカルリンクを展開先で照合した。Windowsでチェックアウト外のソースからライブラリと任意のCLAPモジュールをビルドし、ライブラリ11件、CLAP 8件のCTestが通過した。Ubuntuの独立ビルドCIも、作業ツリーのコピーから単体ZIPの生成・展開・チェックサム照合へ切り替えた。変更後のUbuntu CIは未確認。正式リリースは保留。 [単体ZIPとビルド手順](read/ja/sdk/portable-dsp/README.md)

次はMusic Generation Engineの和声候補に、既存の終止指定と互換性を保ちながら下属和音から主和音に着地する終止を加える。

## Portable DSPの単体ソースZIPを作る

developの9ee7d19fから、`python tools/package_source.py --portable-dsp` でコミット済みPortable DSPのソース、MITライセンス、実行例を単体ZIPにまとめられるようにした。同じコミットから2回作ったZIPのハッシュは一致。Windowsでチェックアウト外へ展開し、ライブラリCTest 12件、独立C++のCTest 8件、独立CのCTest 1件が通過した。同じコミットの既存 `--edition` ZIPも変更前のパッケージャーと全バイト一致。単体READMEのローカルリンク38件を照合した。今回の作成先はローカルのみ。正式リリースは保留。 [単体ビルドの手順](read/ja/sdk/portable-dsp/README.md)

次はこの変更を含むコミットから単体ZIPを作り直し、READMEに含めたFIR図もアーカイブ内だけで読めることを確認する。

## テンポが途中で変わるコード進行を試聴する

developの3eab2eb4から、テンポ区間ごとの長さを分数で積算するようにした。2小節目の途中に120から90 BPMへ変化を入れても、コードの開始位置0・96,000・208,000・336,000を正確に求められた。Windowsで時計の試験2件が通過し、境界がサンプルの間にある場合の拒否も確認した。464,000フレームのステレオWAVは257・4,096フレームの処理単位で全バイト一致。正式リリースは保留。 [試聴例とテンポ変更の手順](MUSIC_GENERATION_ENGINE.ja.md#audition-generated-harmony)

次は独立配布用のPortable DSPソースZIPをローカルに作り、OSTFリポジトリ外からビルドと利用ができることを検証する。

## 8ボイス音源の処理時間を参照ホストで測る

developのe09fcfe1から、48 kHz・256フレームで、独立APIとCLAP経由の同じ音を20,000ブロックずつ測る機能を追加した。WindowsのCore i5-6600で3回実行し、CLAPの8音発音中は中央値23.8〜24.0 µs、99パーセンタイル62.2〜148.3 µsだった。各回29〜34ブロックはバッファ周期5.333 msを超え、発音中のCLAPの最大は17.456 ms。直接APIとCLAPの出力は照合済み。CLAP CTest 8件が通過した。計測は参照ホストの通常スレッドで、実DAWは未検証。正式リリースは保留。 [4言語の再現手順と観測値](read/ja/sdk/portable-dsp/README.md#measure-polyphonic-clap)

次はHarmonyの試聴アプリにテンポ変更を含む時計の照合を加え、OSTFのSource Tickと独立DSPのサンプルフレームの対応を検証する。

## 独立した8ボイスのCLAP音源を追加する

developのc2235cf1から、既存の単音版とは別のCLAP IDで、インストール済みPortable DSPの8ボイスを使うモジュールを追加した。Windowsでは最初のビルドにモジュールの静的リンク指定が足りず、読み込みに失敗した。指定をそろえて再実行し、CLAP CTest 8件が通過した。ホスト試験ではA4とE5の同時発音、片方だけのリリース、9音目を追加した場合の既存波形、ゲイン復元を照合。ポリフォニー版の独立Validatorは33件通過、11件スキップ、失敗・警告は0件。実DAWでの操作・負荷は未測定。正式リリースは保留。 [8ボイス音源の仕様](read/ja/sdk/portable-dsp/README.md#clap-polyphonic-sine-instrument)

次は256フレーム単位の処理を繰り返し、音源単体とCLAPアダプターの処理時間を参照ホストで測定する。

## 同時発音数を超えたときの処理を選べるようにする

developの1f41902eから、C++のボイス割当で、上限に達したときに既存の音を維持して新規ノートオンだけを省く選択肢を追加した。省いた件数を取得できる。WindowsのCTest 12件が通過し、1ボイスの試験で2要求を省いた音声が、受理したイベントだけを単音音源で描画した結果と完全に一致した。不正なイベントで拒否したブロックは件数と出力を保持した。既定設定とC ABIは引き続きブロック全体を拒否する。正式リリースは保留。 [ボイス上限時のAPI](read/ja/sdk/portable-dsp/README.md#sine-voice-pool)

次はこの処理をCLAPポリフォニー音源に接続し、既存の単音プレビューとは別のモジュールとして読み込みと発音を検証する。

## 生成したコード進行を独立DSPで試聴する

developの4dab0eecから、Music Generation Engineで採用したCoreのC・F・G・Cを、アプリ側で試聴用のノートオン・ノートオフ24件にした。120 BPM、PPQ 960、48 kHzの実行例でコード開始位置をサンプルフレームへ正確に換算し、コード末尾の無音を照合した。Windowsで3ボイスの独立DSPが作ったステレオWAVは384,000フレーム、1,536,044バイトで、処理単位257と4,096で完全に一致。変速のある曲と実DAWでの再生は検証範囲外。正式リリースは保留。 [4言語の再生経路と試聴手順](MUSIC_GENERATION_ENGINE.ja.md#audition-generated-harmony)

次は用意した複数ボイスを既存の単音CLAPプレビューと別のモジュールとしてホストへ接続する範囲を検討する。

## ローカルMCPから複数ボイスで和音を鳴らす

developの97e8bc12から、音源のツール一覧に `portable_dsp_wav_sine_voice_pool` を追加した。Windowsの現行DLLで1秒の和音を作り、直接コマンドとのバイト一致と入出力スキーマを確認した。同時発音数・メモリ不足をエラーにし、上書きの拒否も照合。単音までのDLLと音源のないDLLではこのツールを表示しない。正式リリースは保留。 [MCPの項目と実行例](read/ja/sdk/portable-dsp/README.md#render-sine-voice-pool-over-mcp)

次はMusic Generation Engineのコード進行をアプリ側で発音イベントへ変換して、独立DSPで試聴できる経路を検証する。

## JSONの複数ノートを一つのPCM16 WAVにする

developのab8aca1fから、絶対フレームの発音リストを `--voice-pool` で複数ボイスとして処理できるようにした。48 kHzステレオの1秒例はC・E・Gのノートオン3件と個別のノートオフ3件を含む。Windowsでは257フレームと4,096フレームの処理でWAVが全バイト一致した。直接WAV試験7件と現行MCP回帰が通過し、3音目の割当が途中で失敗した場合にも出力ファイルが残らないことを確認した。正式リリースは保留。 [JSONとコマンドの実行例](read/ja/sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

次はポリフォニー対応DLLをローカルMCPが見分けられるようにし、既存の単音コマンドと別のツールとして公開する。

## Pythonの独立アプリから複数ボイスを呼び出す

developのeff80eb7から、Python標準のctypesで `SineVoicePool` を利用できるようにした。Windowsではプール試験3件、単音試験4件、WAV試験6件と現行DLLのローカルMCP回帰が通過。2音が発音中に片方をリリースしてボイスを再利用でき、空き不足で拒否したブロックでは出力と状態を保持した。単音のみの旧ABI 1 DLLで単音を利用でき、プール機能の不在を明示することも確認した。正式リリースは保留。 [4言語のPython実行例](read/ja/sdk/portable-dsp/README.md#python-sine-voice-pool)

次はJSONの絶対フレームに重なるノートを指定し、複数ボイスでPCM16 WAVを作るコマンドと検証例を追加する。

## 複数ボイスの音源をC ABIから使う

developのd4076e03から、C ABI 1に複数ボイス用の作成・描画・リセット・解放を追加した。WindowsのライブラリCTest 12件と独立Cのインストール試験1件が通過。Cの例で2音の同時発音とリリース終了時のボイス再利用を照合し、容量・メモリ上限を超えた場合に出力が変わらないことも確認した。Windows DLLは従来の33公開関数を保持し、4関数が増えた。正式リリースは保留。 [C ABIと実行例](read/ja/sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

次は同じ複数ボイスをPythonから呼び出し、単音までの旧DLLを区別できることを確認する。

## C++の音源に同時発音数とノートIDによるボイス割当を追加する

developの4bfd664fから、`SineVoicePool` がノートIDで空きボイスを割り当て、リリース終了後に再利用できるようにした。発音数・イベント数・メモリを準備時に指定し、空き不足や不正イベントのブロックは再生状態と出力を変更せず拒否する。WindowsのライブラリCTest 12件、独立インストールを使うアプリのCTest 8件が通過。固定で3声を割り当てた実行例と全サンプルが一致し、チャンネル別出力、ブロックをまたいだリリース、同じIDでの再発音も確認した。処理時間の上限は未測定。正式リリースは保留。 [C++ APIと使い方](read/ja/sdk/portable-dsp/README.md#sine-voice-pool)

次は独立C ABIで同じボイス割当を利用できるようにし、既存のABI 1シンボルを保持していることを確認する。

## 独立したC++アプリで3音の和音を鳴らす

developのa96cbd0bから、C4・E4・G4を3つの `SineVoice` で発音し、個別のノートIDでリリースさせる実行例を加えた。48 kHzの128フレームで、一括処理と17フレームずつの処理が全サンプルで一致し、各音の振幅とエンベロープ式にも一致した。Windowsの独立アプリCTestは8件通過。今回はWAVの回帰を省略した。音源の自動割当とボイスの再利用は後続。正式リリースは保留。 [和音の発音・リリース図と実行例](read/ja/sdk/portable-dsp/README.md#mix-three-instrument-voices)

次は固定した音ごとの割当を置き換えられる、複数ボイスの割当・解除時の振る舞いを設計する。

## 2言語のホストから同じHarmony Providerを使う

developのf9e9cef3から、Pythonホストでも別プロセスの同じHarmony Providerを利用できるようにした。Windowsのホスト間試験2件が通過。C・F・Dm・Gの候補を採用したCoreは両言語で同じSHA-256になった。返信IDの不一致、異なる終止、上限を超える出力、タイムアウトを各ホストで拒否した。Pythonは別プロセスの標準出力を上限まで読み、超過時にプロセスを終了する。実AI接続と他OSの実行は未検証。正式リリースは保留。 [4言語の実行例](MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

次は独立Portable DSPの複数の音源をC++アプリで組み合わせ、和音の発音とノートオフを個別に扱う手順を検証する。

## CLAP音源の出力ゲインを保存・復元する

developの954ab220から、独立CLAP音源が出力ゲインを12バイトの状態ストリームに保存し、別インスタンスに復元できるようにした。短い読み書き、途中で切れた入力、別モジュールの識別、値の異常と余分な末尾を照合。処理中のオートメーションが復元値を上書きしないことと、再度発音したA4に復元値が反映されることを確認した。既存ゲインエフェクトの状態バイトも元どおり一致。WindowsのCLAP CTestは6件通過。独立Validatorは33件通過、11件スキップ、失敗・警告0件だった。実DAWへの保存は未検証。正式リリースは保留。 [4言語の状態形式](read/ja/sdk/portable-dsp/README.md#clap-sine-instrument)

次はMusic Generation Engineに戻り、外部Harmony Providerの同じJSONをPythonホストからも利用する範囲と検証条件を確認する。

## CLAP音源にホストから操作できる出力ゲインを追加する

developのc5c8297aから、独立CLAP音源に0〜1の `Output Gain` を公開した。MIDI発音とゲイン変更を同じブロックに送り、左右同じ位置で値が変わること、同位置の最後の値が有効なこと、処理外の値更新、範囲外イベントの拒否、ミュート解除後の位相を動的ホストで確認した。WindowsのCLAP CTestは6件通過。clap-validator 0.4.1では28件通過、16件スキップ、失敗・警告は0件だった。実DAWとプリセット保存は未検証。正式リリースは保留。 [音源と出力ゲイン](read/ja/sdk/portable-dsp/README.md#clap-sine-instrument)

次は出力ゲインをCLAPの状態ストリームに保存し、新しい音源インスタンスへの復元を動的ホストで確認する。

## 別プロセスのHarmony候補を既存のSDKで検証する

developの9a758baaから、JavaScriptホストから独立Pythonプロセスに調・拍の小さなコンテキストを渡し、返った4つの度数を既存のHarmony Providerとして検証する例を追加した。元スコアのバイト、識別情報、保護範囲はホスト内で管理する。Windowsで実行例と回帰試験2件が通過し、C・F・Dm・Gの4コードを生成した。相関IDの不一致、終止先の不一致、4 KiB超の出力、3秒のタイムアウトを拒否した。公開APIや規格スキーマの変更は不要だった。実サービスの接続と別OSでの実行は未検証。正式リリースは保留。 [4言語の設計図と再現手順](MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

次は独立Portable DSPのCLAP音源のパラメーター公開を調べ、ホストで設定できる単音音源の最初の操作を検証する。

## ローカルMCPで音源とディレイを一度に処理する

developの3107789bから、ローカルMCPで発音リストとディレイ設定をまとめて渡せる `portable_dsp_wav_sine_delay_send` を追加した。Windowsで現行DLLのstdio回帰と独立WAV検査、旧DLL2種類の試験が通過した。8フレームの例で、1フレームずつ処理するMCPと3フレームずつ処理する直接コマンドのWAVが全バイト一致。範囲外の遅延・ゲイン、出力先の上書き、音声フォルダ外へのパスを拒否し、旧ライブラリではツールを表示しないことを確認した。正式リリースは保留。 [4言語の引数と実行手順](read/ja/sdk/portable-dsp/README.md#mix-sine-delay-send-over-mcp)

次はMusic Generation Engineの外部Providerについて、既存の生成・候補検証を再利用できるローカルプロセス接続の範囲を調べる。

## Pythonから音源とディレイを一つのWAVへ書き出す

developのff5b2ca3から、C ABIの音源と固定ディレイを使い、直接音と戻りを加算してからPCM16に書き出せるようにした。Windowsの直接レンダー試験6件と既存のMCP回帰が通過。8フレームの出力をC++実行例の値と照合し、加算後のクリップ処理、不正なゲインと上書きの拒否を確認した。1,920フレーム遅延の1秒ステレオ例は、処理単位257と4,096で同じWAVになった。別OSのCIは未確認。正式リリースは保留。 [機械可読の入出力と実行手順](read/ja/sdk/portable-dsp/README.md#render-sine-delay-send-wav)

次は同じ処理をローカルMCPの個別ツールとして公開し、音源だけの処理とディレイを混ぜる処理をツール一覧から選べるようにする。

## 独立アプリで音源とディレイをミックスする

developの89400a3aから、インストール済みPortable DSPを使って直接音とディレイの戻りをミックスするC++例を追加した。48 kHzステレオの8フレームを一括と3・3・2フレームで処理し、全サンプルが一致。フレーム3は左右とも−0.375、フレーム7ではディレイの戻りだけが左右に0.125残った。Windows Clang 23.1.6の独立アプリCTestはWAV回帰を含む8件が通過した。他環境のCIは未確認。正式リリースは保留。 [信号経路の図と実行例](read/ja/sdk/portable-dsp/README.md#mix-a-voice-with-delay)

次はこの構成をMCPコマンドから拡張する前に、同じ処理をインストール済みC ABIとPythonの既存WAVツールを組み合わせて再現できるか確認する。

## CLAPリミッターで非正規化数を処理し、ホスト設定を復元する

developのff33986dから、x86-64の音声コールバック内だけでFloat32の非正規化数をゼロとして扱うようにした。Windowsのclap-validator 0.4.1で修正前の5回中1回に3.22倍の警告が再現し、修正後の5回に警告は出なかった。新しいホスト試験は修正前に失敗し、修正後は遅延後の無音と成功・エラー両方での浮動小数点設定の復元を確認した。CLAPのCTest 6件と独立ライブラリのCTest 11件が通過した。別のCPUアーキテクチャと実DAWの負荷は未測定。正式リリースは保留。 [CLAPリミッターの仕様](read/ja/sdk/portable-dsp/README.md#clap-lookahead-limiter)

次はPortable DSPの独立開発として、音源を既存のエフェクトやミキサーに接続する例と、その処理境界を確認する。

## OSTFPにリード・ベース・ドラムをまとめて反映する

developの41fe89beから、TypeScript／JavaScriptとPythonのPhrase候補を既存OSTFPにまとめて採用するAPIを追加した。3本のミキサー経路と添付ファイルを保持し、ScoreとProductionに関係するManifestのハッシュ参照を更新する。入力ZIPと内蔵Coreの照合に失敗した場合、3つ目の候補が改変された場合、Audio Modelがある場合は適用を拒否した。WindowsではTypeScriptビルドとJavaScript 111件、Python 98件が通過した。出力OSTFPは両SDKで5,975バイトが一致し、Validatorの診断は0件。正式リリースは保留。 [実行例と4言語のAPIガイド](read/ja/sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

次は独立CLAPリミッターの微小信号処理をclap-validatorで再測定し、以前の警告が再現する条件を確認する。外部Providerの通信と複数小節のPhraseは後続。

## 別のローカルMCP接続で発音と無音の区間を測る

developの2b0078abから、レンダー側が返したWAV名を独立した検査サーバーに渡す実行例を追加した。WindowsでMCPの全回帰試験と直接レンダー4件が通過した。8フレームの試験でチャンネル別のピーク・ピーク位置・RMSを照合。1秒の実行例は直接CLIと同じWAVになり、50ミリ秒窓20個のうち450〜500ミリ秒と950〜1,000ミリ秒はピークとRMSがゼロだった。両方の発音区間のピークは最大0.25。Linux CIの実行結果は未確認。正式リリースは保留。 [4言語の実行手順と測定図](read/ja/sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp)

次は `sdk/typescript/src/package.ts` と `sdk/python/src/ostf_sdk/_package.py` のMelody採用処理を照合し、既存のルーティングを保持しながらPhraseの3パートを一度にOSTFPへ採用する範囲を決める。

## ローカルMCPから発音リストをWAVにする

developの60ef12a6から、既存のstdioアダプターで発音リストをJSON引数として受け取る `portable_dsp_wav_sine_voice` を追加した。Windowsでは現行DLLと旧ABI 1 DLL 2種類のMCP試験が通過。8フレームのステレオ出力が直接CLIのWAVと全バイト一致し、出力先の上書きと音声フォルダ外へのパスを拒否した。旧DLLのツール一覧には音源が現れない。正式リリースは保留。 [ローカルMCPの使い方](read/ja/sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

次は既存の独立WAV検査サーバーとつなぎ、音源を呼び出したクライアントが生成結果のサンプルを別接続で測定できる例を追加する。

## JSONの発音リストを単独でWAVに書き出す

developの6d2b2353から、絶対サンプルフレームの発音イベントを受け取り、PCM16 WAVと機械可読の結果を返す独立CLIを追加した。Windowsの対象試験4件、既存PCM16処理27件、MCPの回帰が通過。1秒のサンプルは48 kHzステレオ、48,000フレーム、4イベント、192,044バイトで、ブロック長257と4,096で同じWAVになった。イベントの順序、空WAV、不正な計画、JSONキーの重複、既存ファイルを保持することを確認した。 [4言語のコマンドとJSON例](read/ja/sdk/portable-dsp/README.md#sine-voice-program-wav)

次は同じJSONをローカルMCPの引数から渡せるようにし、CLIと同じバイト列になるか検証する。正式リリースは保留。

## 独立したPythonアプリで単音音源を使う

developのf8658da6から、Python標準のctypesでPortable DSPの単音音源を呼び出す実行例を追加した。Windowsの音源試験4件が通過し、旧ABI 1で音源シンボルを見つけられない場合の通知も確認した。インストール済みDLLから8フレームを生成し、想定した振幅と一致した。共通ラッパーを使う既存エフェクト31件とMCPの回帰試験が通過。別の旧DLL向け任意試験2件をスキップした。 [PythonのAPIと実行手順](read/ja/sdk/portable-dsp/README.md#python-sine-voice)

次は絶対フレーム位置を持つ機械可読の発音リストから、単体でPCM16 WAVを書き出す導線を作る。正式リリースは保留。

## 独立したCアプリから単音音源を呼ぶ

developの3c60d6c4から、C ABI 1に音源の作成・描画・リセット・解放を追加した。Windows Clang 23.1.6でライブラリCTest 11件と、インストール済みライブラリだけを使うCのCTest 1件が通過。DLLは既存29シンボルを保持し、新しい4シンボルを公開した。Cの実行例ではステレオの発音とリリース、ナイキスト周波数の拒否、イベント容量の境界、不正イベントで出力を保持することを確認した。 [4言語のC APIと実行例](read/ja/sdk/portable-dsp/README.md#c-abi-sine-voice)

次は同じ音源をPythonから使い、古いABI 1で音源機能を見分けられることを検証する。正式リリースは保留。

## 独立CLAPインストラメントでMIDIから発音する

developのd5562c4aから、インストール済みPortable DSPで動く独立ステレオCLAP音源を追加した。Windows Clang 23.1.6とCLAP 1.2.7でCTest 6件が通過。48 kHzのA4、チャンネルの異なるノートオフの無視、ベロシティー0でのリリース、リセットを検証した。最初のValidator検証では音源が低いレートで有効化できなかったため、8 kHzでも利用でき、ナイキスト周波数以上の音だけを省くようにした。修正後の音源はclap-validator 0.4.1で19件通過、25件スキップ、失敗・警告0件。 [4言語のMIDI入力と音源ソース](read/ja/sdk/portable-dsp/README.md#clap-sine-instrument)

制作で使うDAWとリアルタイム性能は未検証。既存CLAPリミッターは今回もCTestを通過し、独立Validatorでは非正規化数の入力で遅くなる警告が1件出た。次は独立音源のC ABIを追加し、この速度差は別工程で確認する。正式リリースは保留。

## 単音音源をチャンネル別バッファーに出力する

developの81811b6eから、`SineVoice` にチャンネル別Float32出力を追加した。Windows Clang 23.1.6でライブラリCTest 11件、インストール済みライブラリの独立アプリCTest 6件が通過。2種類のレイアウトで出力が一致し、ブロック間で切り替えても位相と発音・リリースを引き継いだ。重複バッファー、チャンネル数の不一致、ヌルチャンネルを拒否して出力を保持した。 [チャンネル別出力の実行例](read/ja/sdk/portable-dsp/README.md#standalone-sine-planar)

次はこの出力を使う独立CLAPインストラメントを作り、ホストからのMIDIイベントで発音を検証する。正式リリースは保留。

## 独立C++アプリでサイン波の単音音源を使う

developのcf3010cbから、Portable DSPにノートイベントで発音する単音の `SineVoice` を加えた。Windows Clang 23.1.6でライブラリCTest 11件、インストール済みライブラリの独立アプリCTest 5件が通過。左右8サンプルは 0、0.5、0、−1、0、0.5、0、0 で一致した。分割処理、発音中の周波数変更、前のノートオフの無視、リセット、不正イベント時の状態保持を確認した。 [4言語の音源APIと実行例](read/ja/sdk/portable-dsp/README.md#standalone-sine-voice)

この工程はC++のインターリーブ出力。次は同じ音源をチャンネル別バッファーに直接書き出せるようにし、CLAPインストラメントの入力になる発音イベントを検証する。正式リリースは保留。

## Melody・Bass・Rhythmを一つのフレーズに反映する

developの37097efaから、同じCoreと同じ小節に結び付く3つの候補を一括で生成・照合するPhrase APIを加えた。実行例はリード4音、ベース3音、ドラム12打を別々のクリップに追加し、両SDKの出力2,891バイトは完全一致した。Core Validatorの診断は0件。外部Providerの実行中に呼び出し側が入力を変えた場合も、処理は取り込んだ元データで続く。古い入力、改変パート、重複トラックとID、異なる小節、容量超過は適用全体で拒否した。Windowsの全SDK試験はJavaScript 110件、Python 97件が通過。 [4言語のPhrase APIと実行例](read/ja/sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

Phraseは単体Coreの3クリップを対象にする。次は独立Portable DSPで、指定フレームの発音と消音を処理する単音の楽器用プリミティブを実装する。正式リリースは保留。

## 同じ小節に3パートを配置できることを確認する

developの6d3a4271から、Melody・Bass・Rhythmを同じ元Coreと4/4の小節に結び付けるPhraseの設計を4言語で記録した。既存APIから作った3候補を選択クリップに組み合わせた作例では、両SDKがリード4音、ベース3音、ドラム12打をSource Tick 1920から読み取った。入力と2,891バイトの作例はCore Validatorの診断0件。クリップ内の最初のTickは240・480・480で、曲全体での開始位置は一致する。 [3パートの位置と入力](MUSIC_GENERATION_ENGINE.ja.md#first-phrase-generator)

次は、パートごとの候補を同じ元バイトに対して再検証し、すべて有効なときだけ一つのCoreを返すPhrase APIを実装する。独立Portable DSPは別工程で継続する。正式リリースは保留。

## 選んだドラムキットでオフラインのビートを生成する

developのf84687cbから、TypeScript／JavaScriptとPythonに、選択したドラムキットのSound Slotで1小節を生成・適用するAPIを追加した。例はキック・スネア・ハイハットの12イベントを持ち、両SDKの出力は1,919バイトで完全一致。Core Validatorは診断0件。別Providerによる順序の正規化、同一スロットの二重発音、対象キット外の音、同じキットIDの重複、整数Tickで表せないグリッド、保護範囲、改変候補と古い元スコアを検証した。Windowsの全SDK試験はJavaScript 108件、Python 95件が通過。 [4言語のAPIと実行例](read/ja/sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

この操作は単体Coreの固定4/4と、明示した3つのSound Slotを対象にする。次は既存のMelody・Bass・Rhythmを同じ小節で照合し、一つのPhraseとして適用する範囲を確認する。正式リリースは保留。

## Rhythm Generator用のキットとノートの形を確認する

developのb5e3a2bcから、明示したドラムキットと3つのSound Slotを使う4/4リズムの設計を4言語で記録した。PPQ 480の手作業の例で、キック2回、スネア2回、ハイハット8回を両SDKが同じ位置とIDで読み取った。キックやスネアとハイハットの同時発音も保持した。Core Validatorは空の入力と作例の両方を診断0件で読み込んだ。 [音の配置図と入力スコア](MUSIC_GENERATION_ENGINE.ja.md#first-rhythm-generator)

次は、キット外のスロット・重複ヒット・選択範囲を検証するオフラインProviderと適用APIを両SDKに実装する。正式リリースは保留。

## 独立CLAPリミッターからホストへ先読み遅延を返す

developのc41d789eから、インストール済みPortable DSPだけを使うステレオCLAPリミッターを任意のCLAPビルドに加えた。Windows Clang 23.1.6とCLAP 1.2.7でCTest 4件が通過。48 kHzの48フレームと44.1 kHzの45フレームは、通知・遅延取得・実際の出力で一致した。同じ遅延での再有効化、失敗フレームからの再試行、リセットとインプレース処理も確認した。clap-validator 0.4.1のリミッター結果は18件通過、26件スキップ、失敗・警告は0件。 [4言語の遅延通知と実装](read/ja/sdk/portable-dsp/README.md#clap-lookahead-limiter)

制作で使うDAWの遅延補正とリアルタイム性能は未検証。次はCoreの明示的なドラムキットと空のクリップを使うRhythm Generatorの最小範囲を検証する。正式リリースは保留。

## 選んだクリップにオフラインでベースを生成する

developの5349dd4aから、TypeScript／JavaScriptとPythonで、指定クリップにベースを提案・適用するAPIを実装した。PPQ 480の例では二分音符1つと四分音符2つを生成する。両SDKの出力1,332バイトは一致し、Core Validatorの診断は0件。手持ちのProvider、減三和音の第5音、既存の演奏・保護範囲との重なり、古い元スコア、改変した候補の拒否を確認した。Windowsの全SDK試験はJavaScript 106件、Python 93件が通過した。 [4言語のAPIと実行例](read/ja/sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

このベース生成が扱うのは単体Coreの固定4/4の1小節。次はPortable DSPの先読みフレーム数を独立CLAPアダプターからホストに通知する設計と検証を進める。正式リリースは保留。

## オフラインベース生成の最初のスコア構造を確認する

developのaa771dd2から、既存のベース用クリップにルート・第5音・ルートの3音を置く設計を4言語で記録した。PPQ 480の手作業の例を両SDKで読み直し、音高36・43・36と、Source Tickの範囲1920〜2880、2880〜3360、3360〜3840が一致した。クリップに保存する開始位置は240・1200・1680。既存のリードトラックのデータを保持し、Core Validatorは入力と出力を診断0件で読み込んだ。 [設計と入力スコア](MUSIC_GENERATION_ENGINE.ja.md#first-bass-generator)

次は既存のクリップ選択と検証を使い、同じパターンを両SDKのProviderから生成・適用する。Portable DSPは独立したプラグインでの遅延通知を別工程で検証する。正式リリースは保留。

## ローカルMCPから先読みしたWAVを出力する

developのc9d7c7f8から、既存のローカルPCM16サーバーに先読み用の操作を追加した。Windowsで現在のDLLと旧DLL2種を使って、利用できる操作の一覧を確認した。先読み2フレームのMCP呼び出しと直接CLIは、ブロック長を変えても結果のJSONとWAVの全バイトが一致した。容量不足、無効な先読み、既存ファイルへの上書きを拒否した。 [4言語のMCP引数と応答](read/ja/sdk/portable-dsp/README.md#limit-wav-lookahead-over-mcp)

プラグインホストへの遅延通知とリアルタイム性能は未検証。4言語のガイドは今回の機能を掲載済み。カタログからの再生成には未登録の翻訳がある。次のMusic Generation工程では、独立したベーストラックに4/4の1小節を置く仕様を既存Coreで検証する。正式リリースは保留。

## PCM16 WAVの先読み遅延を補正する

developのcb1903e8から、独立WAVコマンドに先読みの指定を加えた。処理冒頭の無音を取り除き、入力終了後の音をファイル末尾に収める。Windowsで対象試験7件と共通WAV入出力の既存試験20件が通過。ステレオ試験は1・2・3・5フレームの分割で同じWAVになった。空入力と入力が遅延より短い場合も元の長さを保持し、途中で切れたWAV、容量不足、既存の出力先を拒否した。 [4言語のWAVコマンドと出力例](read/ja/sdk/portable-dsp/README.md#limit-wav-lookahead)

次は任意のローカルMCPに先読み用の操作を追加し、CLIとの出力一致と旧ライブラリでの表示を確認する。正式リリースは保留。

## 既存OSTFPにメロディーを反映する

developの66a97869から、TypeScript／JavaScriptとPythonで、選択クリップのメロディー候補をミキサー経路と添付ファイルのあるOSTFPへ反映できるようにした。両SDKの出力は3,931バイトで完全一致し、ValidatorのOSTFP 2.0モードは診断0件。対象クリップ以外のスコアを保持し、ProductionとManifestの参照を更新して、添付テキストとミキサー経路を保った。古いOSTFP、古い元スコア、Audio Modelのあるプロジェクトを拒否することも確認した。Windowsの全SDK試験はJavaScript 104件、Python 91件が通過した。 [API・実行例・OSTFPサンプル](read/ja/sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

実装はミキサー経路だけのProductionに対応する。Expression、DSP、制作音声、プラグイン状態の再評価と外部AIへの接続は未検証。次は独立Portable DSPのPCM16 WAVに、先読み遅延を補正した出力を加える。正式リリースは保留。

## 独立したPythonアプリから先読みリミッターを使う

developの310b18e6から、インストール済みのCライブラリをPython標準のctypesで呼ぶ先読みの実行例を加えた。Windowsの対象試験7件はすべて通過。実行例では遅延・排出とも2フレームで、C++の出力と一致した。旧DLLでは従来のゼロ先読みを使用でき、先読みのシンボルがなければその理由を明示する。既存コンプレッサーは4件通過し、コンプレッサー以前のDLLを使う任意試験は未実施。 [4言語の説明とPythonの実行例](read/ja/sdk/portable-dsp/README.md#python-limiter-lookahead)

PCM16 WAVの先読みには冒頭の遅延の除去と末尾の排出を組み込む必要がある。次のMusic Generation工程では、既存OSTFPにメロディーを反映する際の参照と補助文書を確認する。正式リリースは保留。

## 独立したCアプリから先読みリミッターを使う

developのe1a5fd5eから、C ABI 1に先読み設定での作成、遅延取得、残りの音の排出を加えた。Windows Clang 23.1.6でライブラリのCTest 10件と、インストール済みライブラリだけを使うCのCTest 1件が通過。先読み2フレームと分割排出、失敗時のバッファ保持、リセット後の再処理を確認した。DLLの従来26シンボルを保持し、3つを追加した。 [4言語のC API説明](read/ja/sdk/portable-dsp/README.md#c-abi-limiter-lookahead)

PythonとWAVの利用例はゼロ先読みまで。プラグインホストでの遅延通知とリアルタイム性能は未検証。次はPythonの独立利用例に同じ契約を加え、Music Generationでは既存OSTFPにメロディーを適用する場合の参照更新を調べる。正式リリースは保留。

## 独立Portable DSPで先読みリミッターを使う

developの7a5bb6ceから、C++リミッターに明示的な遅延、準備時の履歴メモリ上限、入力終了後に残った音を取り出すAPIを加えた。Windows Clang 23.1.6でライブラリのCTest 10件とインストール済みライブラリの利用側CTest 4件が通過した。ステレオ実行例では遅延と排出が各2フレームで一致した。分割処理、短い入力、無効な入力からの再試行、既存のゼロ先読みも確認した。 [4言語の説明と実行例](read/ja/sdk/portable-dsp/README.md#standalone-limiter-lookahead)

プラグインホストでの遅延通知とリアルタイム性能は未検証。次はC ABIに先読みの作成・遅延取得・排出を追加し、インストール先だけを使うCの利用例で確認する。正式リリースは保留。

## 既存クリップに1小節のメロディーを作る

developの171369baから、TypeScript／JavaScriptとPythonに1小節分のメロディーを生成・照合するAPIを追加した。例は指定コードからMIDI 60・64・67・64を作り、クリップ内の位置へ書き込む。両SDKの出力Coreは1,401バイトで完全一致し、Validatorは診断0件。別のProvider、保護範囲、古い原本、音高の改変、別クリップの重なるノート、後方のトラック・クリップ、未指定ベロシティーの省略を確認した。WindowsのJavaScript 103件とPython 90件、最終修正後の対象試験は両言語で各8件が通過。 [4言語のAPIと実行例](read/ja/sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

この工程は単体Coreで検証した。次は独立Portable DSPで、プラグイン等から使う先読みリミッターの遅延と終了時の排出方法を確認する。正式リリースは保留。

## 既存クリップにメロディーを生成する設計を検証する

developの300f434aから、既存のメロディークリップへ一小節分のノートを追加する設計案を4言語で記録した。手作業のCore出力で、クリップ開始3360からの相対位置480・1440・2400・3360が、Source Tick 3840・4800・5760・6720として両SDKで読めることを確認した。Validatorは元と出力を診断0件で読み、伴奏トラックは保持された。SDKの生成APIは次の工程で実装する。正式リリースは保留。 [ファイルの配置と生成案](MUSIC_GENERATION_ENGINE.ja.md#first-melody-generator) · [入力Core](../examples/sdk/melody-clip.ostf)

## ローカルMCPでWAVの上限を指定する

developのcae7ab00から、独立WAVリミッターを任意のMCPサーバーから呼べるようにした。Windowsで1フレームずつ処理したMCPと3フレームずつの直接CLIの出力WAVが全バイトで一致した。−1 dBFSの上限、無効な設定と上書きの拒否、旧ライブラリ2種でツールが表示されないことを確認した。既存の圧縮・測定連携も通過。次は既存Coreのメロディー用クリップとノートの契約を調べ、オフライン生成の最小範囲を実例で検証する。正式リリースは保留。 [MCPの引数と結果](read/ja/sdk/portable-dsp/README.md#limit-wav-over-mcp)

## PCM16 WAVに書き出してもピーク上限を守る

developの54c5d2fcから、独立リミッターを使うPCM16 WAVコマンドを追加した。−1 dBFSの整数振幅は29,204までで、丸め後も上限を守る。WindowsでWAVリミッター4件と共通I/Oを使う既存WAV処理20件が通過。1・2・3・5フレームの分割で同じPCM、0 dBFSの両端値、−120 dBFSの無音、空WAV、途中で切れた入力と出力の上書き拒否を確認した。次はこの処理をローカルMCPの一覧に追加し、直接CLIと同じWAVになることを比較する。正式リリースは保留。 [WAVコマンドと設定](read/ja/sdk/portable-dsp/README.md#limit-peak-in-pcm16-wav)

## Pythonから独立リミッターを呼び出す

developの25f56fd8から、Pythonの標準ライブラリでインストール済みC ABIのリミッターを呼ぶ例を追加した。Windowsで4件が通過。ブロックを分けても出力が一致し、後半に無限大があるブロックはバッファーとゲインを保持した。リセット、閉じたハンドル、旧ABI 1の公開関数不足も照合した。既存コンプレッサー5件と4言語ガイドのPythonコードも通過。次はPCM16 WAVに適用し、整数化後も設定した上限を守ることを確認する。正式リリースは保留。 [Pythonコードとエラーの扱い](read/ja/sdk/portable-dsp/README.md#python-sample-peak-limiter)

## 独立リミッターをC ABIから使う

developのec5a2286から、独立リミッターを呼ぶ4関数をオプションのC ABIバージョン1に追加した。Windowsでネイティブ・Cの10件とインストール済みDLLを使うCプロジェクトの1件が通過。既存の22公開関数に新しい4関数が加わったこと、無効な設定で出力ポインターが保持されること、数値異常時に音声と減衰の状態が保たれることを照合した。4言語ガイドのCコードは0.5と−1を出力した。 [C ABIの実行例](read/ja/sdk/portable-dsp/README.md#c-abi-sample-peak-limiter)

02620d66のUbuntu独立DSPとWindows・macOS配布は通過した。Ubuntu配布は以前からの翻訳検証で停止。次はPythonのctypesでインストール済みC ABIを呼び、旧ライブラリの検出・ブロック分割・エラー時のバッファー保持を検証する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47459621676)

## 独立C++でサンプルピークを制限する

developの02620d66から、単体C++ライブラリにゼロ先読みのサンプルピークリミッターを追加した。左右共通のゲインが次のフレームに引き継がれ、交互配置とチャンネル別配置で出力が一致する。処理中のメモリー確保を避け、数値不正や重複出力バッファーで失敗したブロックは音声とゲインを保持した。Windows Clangでネイティブ・Cの10件とインストール済みライブラリを使う独立C++の3件が通過。次はC ABIに追加して外部言語から呼べるようにする。正式リリースは保留。 [設定とステレオ実行例](read/ja/sdk/portable-dsp/README.md#sample-peak-limiter)

## 自然短音階でオフライン和声を生成する

developのc6e65aa1から、TypeScript／JavaScriptとPythonの4小節和声生成で自然短音階を選べるようにした。Aマイナーで第5度の終わりを指定すると、Am・F・Bdim・Emになる。既存のKeyと時間範囲付きHarmony Scaleを照合して保持し、和声短音階のScaleと競合する候補は拒否した。Providerにもモードが渡る。既定の長調は変わらず、既存OSTFPを開く両言語の例、JavaScript全101件、Python全88件、4言語のAPI索引をWindowsで確認した。 [モードの指定と実行例](read/ja/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

c6e65aa1のCIではUbuntuの独立DSPとWindows・macOSの配布が通過し、Ubuntu配布は以前からの翻訳検証で停止した。次はPortable DSPの独立C++ランタイムにサンプルピークリミッターのゼロ先読み処理を追加する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47458677510)

## 別のMCP接続で圧縮前後を測る

developの00d69f13から、外部クライアントで一方のローカルMCP接続にWAVの圧縮を依頼し、もう一方で元と出力の同一区間を測る実行例を追加した。Windowsで、左右の区間ピークとRMSをPCMから再計算し、短い最終区間と空のWAVも照合した。先頭2フレームの左はピーク1から0.5、RMSは約0.790569から0.401764になった。前回の検査プログラムの起動問題は、Windows用テスト実行ファイルの横に既存のLLVM-MinGWランタイム2本を揃えて解消した。次はCoreの既存minorキーで4小節の案を生成できる範囲を検証する。正式リリースは保留。 [計測例とグラフ](read/ja/sdk/portable-dsp/README.md#measure-wav-compression)

## オフライン和声の最後のコードを指定する

developの33e3e8f0から、TypeScript／JavaScriptとPythonの4小節和声生成に `ending` を追加した。Cメジャーで主和音に着地する進行はC・F・G・C、属和音で次へつなぐ進行はC・Am・Dm・G。明示した指定はProviderに渡り、外部Providerから返った案も最後の度数を照合する。再適用時も同じ指定を確認する。既存OSTFPを開く両言語の例で属和音の出力を確認し、4言語の使用ガイドとAPI索引を更新した。 [和声の例とAPI](read/ja/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

33e3e8f0のGitHub CIでは、Windows・macOSの配布試験が通過し、修正済みの既存OSTFPテストを隔離配布物で確認した。Ubuntuの独立DSPジョブは2つのMCP接続を含めて通過し、配布ジョブは以前からの翻訳検証で停止した。次はローカルのコンプレッサーとWAV測定をつなぎ、同じ区間のピークとRMSを比較する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47457154798)

## ローカルMCPからPCM16 WAVを圧縮する

developの764124dfから、独立コンプレッサーをPCM16用のローカルMCPサーバーに追加した。Windowsで、対応ライブラリでのツール発見、旧ABI 1ライブラリでの非掲載、入力・出力スキーマ、既存ファイルと原本の保持を確認した。MCPは1フレーム、直接CLIは3フレームずつ処理し、出力WAVが全バイトで一致した。既存の別プロセスWAV検査サーバーはローカルWindowsで終了時にタイムアウトし、検査までつなぐ試験は保留。 [ローカルMCPの実行例](read/ja/sdk/portable-dsp/README.md#compress-wav-over-mcp)

764124dfのWindows配布CIで、ZIP内の元Coreと改行形式が異なるチェックアウト済みの単体Coreを試験が比べていた。JavaScriptとPythonの試験をZIP内の実バイト基準に修正した。a6285558のWindows・macOS配布とUbuntu単体の検証は通過。両コミットのUbuntu配布は既存の翻訳検証で停止した。次はオフライン和声で終止先の指定とProviderの候補検証を追加する。正式リリースは保留。 [764124dfのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47456105219) · [a6285558のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47454528539)

## 既存OSTFPに和声候補を適用する

developのa6285558から、TypeScript／JavaScriptとPythonで既存OSTFP 2.0への和声候補の適用を追加した。ZIPと中のCoreを別々に照合し、対応するProduction Sessionの参照とManifestのハッシュを更新する。サンプルで紐付いた添付素材のバイト、制作設定と素材の紐付けを保持した。同じCoreを含む別のZIPと、別のCoreで生成した候補をそれぞれ古い入力として拒否した。Audio Modelを持ち、読込には成功するプロジェクトは、別途レビューが必要なため適用を拒否した。 [4言語の図解とサンプル](read/ja/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

WindowsでJavaScript全99件、Python全86件、両方の実行例を確認した。出力ZIPは両言語で3,138バイト、SHA-256は `a54de399bc5eb1603ea936c4c527345e3a9dac0d5c73c28793e36d564f5dcf7f`。Validatorの自動判別は入力2件と出力を診断0件で読んだ。ホストの保存・Undo、実AIとの通信は今回の検証範囲外。次は独立DSPのWAVコンプレッサーを任意のローカルツール経由で呼び、直接のCLIと同じPCMになるかを照合する。正式リリースは保留。

## 独立コンプレッサーでPCM16 WAVを書き出す

developのf667f708から、独立Pythonクライアントでモノラル・ステレオPCM16 WAVを加工し、新しいWAVに保存できるようにした。元のサンプルレートとフレーム数を保持してテールは0フレーム。左右共通ゲインとリリースを、1・2・4・10フレームのブロックで同じPCMになることまで検証した。WindowsではWAVコンプレッサー5件、Pythonコンプレッサー5件、既存WAV FIR5件が通過。切れた入力からの途中出力や既存の出力先の上書きを防ぎ、4言語ガイドと機械可読の設定記述子を追加した。 [WAVの図解とコマンド](read/ja/sdk/portable-dsp/README.md#compress-pcm16-wav)

次は和声候補を既存OSTFPへ反映する限定トランザクションを検証する。ScoreとProductionのpin更新、対象外メンバーの完全バイト保持、要レビューの付随文書の拒否を照合する。独立DSPではWAVコンプレッサーを外部ツールから呼ぶ経路を続ける。正式リリースは保留。

## 4小節の和声をオフラインで生成する

developのecc97555から、TypeScript／JavaScriptとPythonで、OSTF Core 6.0.0の指定範囲に4小節のコード候補を生成して照合するAPIを追加した。内蔵エンジンはCメジャーでC・F・G・Cを出し、差し替えたProviderは別のPPQでD♭・B♭m・Cdim・A♭の案を返す。両SDKで、元バイトを保持し、harmony.chordsだけを追加したCoreを生成して、新しいOSTFPから読み直した。保護区間、既存コードとの重なり、候補の改変、古い元バイト、ID衝突、未対応条件の拒否を照合した。WindowsでJavaScript全98件、Python全85件と両方の実行例が通過。4言語のAPI索引とOverviewを更新した。 [図解と実行例](read/ja/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

両SDKが生成したCoreは完全バイトで一致し、SHA-256は `3dfb958ce664c7832a447626b9031731dcd5ea5f24fa4c00164f366700786b68`。Validatorも診断0件で開いた。直前のecc97555はWindows・macOS配布とUbuntu単体が通過し、Ubuntu配布は既存の翻訳検証で停止した。次は独立Portable DSPのPythonクライアントでPCM16 WAVを加工し、入出力とエラー時の原状保持を検証する。その後、既存OSTFPとその付随文書の参照を使って和声候補の適用を検証する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47451248208)

## Pythonから使う独立コンプレッサー

developのaa68a121から、インストール済みPortable DSPのCライブラリを標準ライブラリのctypesで呼ぶPython例を追加した。Windowsの5件で、左右共通ゲインとリリース、無効な設定・バッファ、数値異常での原状保持、使用後の解放、コンプレッサーを持たない旧ABI 1のDLLを確認した。実行例と4言語ガイドも確認した。 [Pythonガイド](read/ja/sdk/portable-dsp/README.md#python-compressor)

Music Generation Engineの方向性が承認されたため、最初は4小節の和声候補とCoreへの限定保存を検証する。Portable DSPは次にPythonクライアントでPCM16 WAVを加工する。正式リリースは保留。

## C ABIから使う独立コンプレッサー

developのfd77dc54から、外部アプリがFloat32を処理できるコンプレッサー用の4関数を既存ABIバージョン1に追加した。Windows Clangで独立ソースのネイティブ・C計9件と、インストール済みDLLを使う独立Cプロジェクトの1件が通過。設定のコピー、失敗時の出力先ポインターとバッファ・内部状態の保持、リセット、空ブロックを照合した。4言語ガイドのCコードをビルドして出力が2と−1であること、DLLの既存18シンボルと追加4シンボルを確認した。 [C ABIガイド](read/ja/sdk/portable-dsp/README.md#c-abi-compressor)

独立C++版の59016cf1はWindows・macOS配布とUbuntu単体が通過し、Ubuntu配布は既存の翻訳検証で停止した。次はPythonの標準ライブラリでC ABIを呼び、設定、バッファ、ハンドルの解放を検証する。Music Generation Engineは設計案を反映済みで、実装は承認待ち。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47449460316)

## オフライン生成と外部AIを共通化する設計提案

developの59016cf1を基準に、Coreの和声、Generative Music 1.2、Generation Exchange 1.1、AI接続、Analysis、ValidatorとConverterの実装範囲を調査した。4言語の設計資料とOverviewへの導線を追加した。手作業のCore 6.0コード案は両Validatorで診断0件を確認した。生成エンジン、和声差分、OSTFPへの採用、6.0用の外部交換は未実装。承認後は和声候補の範囲検証と最小オフライン生成を開始する。Portable DSPの次は独立コンプレッサーのC ABI。正式リリースは保留。 [Music Generation Engine設計案](MUSIC_GENERATION_ENGINE.ja.md)

## 独立C++版のステレオコンプレッサー

developのd7de317fから、C++17のPortable DSP単体ライブラリでFloat32を処理するコンプレッサーを実装した。Windows Clangで単体コピーをビルドし、ネイティブと既存C ABIの計9件、インストール済みライブラリを使う別プロジェクトの3件が通過した。ブロック分割、インターリーブとチャンネル別処理、ソフトニー、再初期化、失敗時のバッファ・エンベロープ保持を照合した。実行例の出力は (2, −1) と約 (0.3535534, −1.414214)。4言語の単体ガイドを生成し、図と実行例へのリンクを確認した。 [単体ガイド](read/ja/sdk/portable-dsp/README.md#stereo-compression)

直前のd7de317fはWindows・macOS配布とUbuntu単体が通過し、Ubuntu配布は既存の翻訳検証で停止した。次は外部利用者向けのC ABIコンプレッサーを実装し、別作業でMusic Generation Engine設計案を既存のGenerative MusicとGeneration Exchangeに照らして作成する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47448285523)

## 左右共通のコンプレッサー

developの921693aaから、両SDKの直列グラフに内部検出器を使うコンプレッサーを実装した。振幅の大きいチャンネルでゲインを決め、左右に共通適用する。両実行例では入力(4, −2)に0.5倍のゲインがかかった。ハードニー、ソフトニー、別々のアタックとリリース、メイクアップゲイン、数値異常時の完了フレームを独立した十進参照値と照合した。外部検出の接続は、直列処理で非対応として返す。新しい機能宣言に合わせ、テスト内の宣言サイズ上限を16KiBから32KiBに更新した。 [4言語の図解とOSTFP](guides/ja/audio.md#linked-compressor)

WindowsではTypeScriptビルド、JavaScript全72件、Python全65件、両実行例とAPI索引の検証が通過した。直前の921693aaではWindows・macOS配布とUbuntu単体が通過し、Ubuntu配布は既存の翻訳検証で停止した。次は同じ内部検出器を独立C++17ランタイムに実装し、Float32のバッファ構成、ブロック境界、リセット、失敗時のバッファ・状態保持を確認する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47447309608)

## ステレオリミッターの先読みと出力位置

developの27fa8401から、両SDKで先読みリミッターの遅延と左右共通のピーク検出を実装した。2フレーム先読みの例では、後続の右ピークで入力フレーム0を両側とも1/4にし、生の出力フレーム2に出す。先頭の無音、末尾のゼロ入力と残りの遅延出力、宣言した補償値、ピーク範囲の更新とメモリ上限をテストした。WindowsでTypeScriptビルド、JavaScript全71件、Python全64件、両方の実行例が通過した。追加したリリースの照合も両言語の対象テストで通過した。 [図解と実行例](guides/ja/audio.md#sample-peak-limiter)

次は内部検出器のコンプレッサーを両SDKに実装し、ハードニーとソフトニー、アタックとリリース、左右共通ゲイン、メイクアップゲインを照合する。正式リリースは保留。

直前の27fa8401ではWindows・macOS配布とUbuntu単体が通過し、Ubuntu配布は既存の翻訳検証で停止した。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47446461668)

## 先読みゼロのステレオリミッター

developのf4001d60から、両SDKの直列グラフで左右共通のサンプルピークリミッターを実装した。左が先に上限を超え、共通ゲインが回復し、右のピークで再び減衰する結果が両方の実行例で一致した。Portable DSP 1.0.0と1.1.0で、ゲインとディレイとの組み合わせ、数値異常時に完了フレームだけを返す処理、正の先読みの拒否を確認した。WindowsのTypeScriptビルドとJavaScript全71件、Python全64件が通過した。API索引も確認した。直前のf4001d60はWindows・macOS配布とUbuntu単体が通過し、Ubuntu配布は既存の翻訳検証で停止した。 [4言語ガイド](guides/ja/audio.md#sample-peak-limiter)

次は両SDKのDSPレンダラーで正の先読みを実装する。遅延バッファ、左右共通の先読み範囲、終端のゼロ補充、グラフの遅延補償、メモリ上限を照合する。正式リリースは保留。

## 符号なしPCM8のWAV区間をFIR係数として読む

developの55af494cから、両SDKのFIRで符号なしPCM8を読み、128を振幅ゼロに変換するようにした。WindowsでTypeScriptのビルド、JavaScriptの関連12件、Pythonの直列11件、両方の実行例、API索引の生成確認が通過した。0・128・255の変換とモノラル係数の左右共有を照合し、奇数長のRIFFデータを正しく読み、パディング欠落を拒否した。 [4言語ガイド](guides/ja/audio.md#pcm8-fir)

575cf0e1のWindows・macOS配布とUbuntu単体が通過した。Ubuntu配布は既存の翻訳検証で停止した。次は両SDKの直列レンダラーで先読みゼロのサンプルピークリミッターを実装し、左右共通の減衰とリリース、既存処理の途中失敗を照合する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47443242481)

## IEEE Float32のWAV区間をFIR係数として読む

developの575cf0e1から、通常のIEEE Float32と拡張WAVの浮動小数点サブタイプを両SDKのFIRで使えるようにした。WindowsでTypeScriptのビルド、JavaScriptの全69件、Pythonの全62件、両方の実行例、API索引の生成確認が通過した。1を超える振幅と、選択区間内だけのNaN・無限大拒否を照合した。既存の整数PCM検証で浮動小数点WAVを引き続き受け付けないことも確認した。 [4言語ガイド](guides/ja/audio.md#float32-fir)

9448d3d4のWindows・macOS配布とUbuntu単体が通過した。Ubuntu配布は既存の翻訳検証で停止した。次は符号なしPCM8のWAVからFIR係数を読み、0・128・255の振幅とモノラル応答のステレオ共有をテストする。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47442411649)

## 整数PCM32のWAV区間をFIR係数として読む

developの9448d3d4から、全ビットが有効な符号付きPCM32 WAVの指定範囲を、両SDKでFIR係数として読めるようにした。WindowsでTypeScriptのビルド、関連JavaScriptテスト10件、Pythonの全61件、両方の実行例、API索引の生成確認が通過した。同じ振幅を持つPCM16・24・32は同じFIR応答になり、符号付きの端値と1ステップの係数も照合した。 [4言語の比較例](guides/ja/audio.md#wav32-fir) · [検証用OSTFP](../examples/sdk/serial-wav32-fir.ostfp)

c7ce7bb2のWindows・macOS配布とUbuntu単体が通過した。Ubuntu配布は既存の翻訳検証で停止した。次はIEEE Float32のWAVを別の対応範囲として読み、単位振幅を超える有限値と選択区間内の非有限値を検証する。整数PCMの比較処理は従来の対応範囲で試験する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47441451347)

## PCM24のWAV区間をFIR係数として読む

developのc7ce7bb2から、PCM比較とFIRでPCM16・PCM24の符号付き読み込みを共有し、全ビットが有効な拡張PCM24にも対応した。WindowsでTypeScriptのビルド、JavaScriptの67件、Pythonの60件、両方の実行例、API索引の生成確認が通過した。同じ振幅を持つPCM16とPCM24の応答、正負の端値と1ステップの係数を照合した。 [4言語の比較例](guides/ja/audio.md#wav24-fir) · [検証用OSTFP](../examples/sdk/serial-wav24-fir.ostfp)

次は両SDKのFIRで符号付きPCM32のWAV区間を扱い、正負の端値と16・24ビットとの振幅の一致を検証する。正式リリースは保留。

## WAVの指定区間をFIR係数として使う

developのf107ffbaから、両SDKがProduction Sessionで宣言したPCM16 WAVの指定区間をFIRの係数として読めるようにした。WindowsでTypeScriptのビルド、両言語の関連テスト各7件、両方の実行例、API索引の生成確認が通過した。モノラルの応答を全チャンネルで共有する場合と、左右に別の応答を使う場合を照合した。レート、範囲、チャンネルの不一致や束縛・ダイジェスト参照の欠落を拒否し、PCM24は未対応と診断した。 [4言語の図解](guides/ja/audio.md#wav-fir) · [検証用OSTFP](../examples/sdk/serial-wav-fir.ostfp)

f107ffbaのUbuntu単体とWindows・macOS配布は通過した。Ubuntu配布は既存の翻訳検証で停止した。次は両SDKの `dsp-render` でPCM24の係数にも対応し、正負の端値とPCM16との振幅の一致を照合する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47440050698)

## OSTFPの係数リソースをFIRの入力にする

developの9738631eから、両SDKのPortable DSP 1.0.0・1.1.0の直列グラフで、Manifestに束縛されたbinary64係数を読み込めるようにした。WindowsでTypeScriptのビルド、両言語の関連テスト各6件、両方のインパルス例、API索引の生成確認が通過した。リソースの種類、係数数とバイト長、非有限値、束縛の欠落、処理量と履歴の上限を照合した。 [4言語の図解](guides/ja/audio.md#resource-fir) · [検証用OSTFP](../examples/sdk/serial-resource-fir.ostfp)

7de4bfc6のUbuntu単体とWindows・macOS配布が通過した。Ubuntu配布は既存の翻訳検証で停止した。次は両言語の `dsp-render` で既存PCMパーサーを再利用し、Production Sessionに束縛したWAVの指定範囲をFIRに使う。モノラル共有、チャンネル別、サンプルレートと範囲の一致を検証する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47437607015)

## MCPでFIRの出力を受け取り、ピーク・RMSとテールを測る

developのd9fbfa43から、FIRが返したWAVの名前を、別のMCPセッションで動く解析に渡す例を追加した。WindowsのMCP 1.30.0で、入力と同じ区間のピークとRMS、追加テール単独の測定、正確なPCM、空のWAVを確認した。既存のディレイとローパスの連携も通過した。 [4言語の測定例](../sdk/portable-dsp/README.md#fir-mcp-analysis)

次は `sdk/typescript/src/dsp-render.ts` と `sdk/python/src/ostf_sdk/_dsp_render.py` で、Manifestに束縛されたbinary64係数素材をFIRに読み込む。係数数とバイト長、非有限値、素材の欠落、処理上限を両言語の共通データで検証する。正式リリースは保留。

## MCPクライアントからWAV用FIRを発見して実行する

developの7de4bfc6から、PCM16のローカルMCPアダプターにFIRを追加した。WindowsのMCP 1.30.0で、操作の発見、ステレオ出力とテール、日本語ファイル名、無効な係数やパス、数値エラー後に出力が残らないことを確認した。FIRを持たない2つの旧ライブラリでは一覧から省かれた。既存のディレイ・ローパスと解析の連携、4言語のガイド生成も通過した。 [4言語ガイド](../sdk/portable-dsp/README.md#fir-wav)

0856d2c2のUbuntu単体とWindows・macOS配布が通過した。Ubuntu配布は既存の翻訳検証で停止した。次は `sdk/portable-dsp/examples/c-api/portable_dsp_delay_inspect_mcp.py` でFIRを実行し、返されたファイル名を解析側に渡して、元の区間のピーク・RMSと追加テールを測る例を作る。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47437088149)

## PCM16 WAVにFIRを適用し、操作をJSONで発見できるようにする

developの0856d2c2から、Pythonの独立CLIでPCM16 WAVに固定係数FIRを適用できるようにした。ファイルやライブラリを開かずに係数配列、テール、結果項目をJSONで確認できる。WindowsでFIRの5試験、既存のディレイとローパスの10試験、4言語の掲載資料の生成確認が通過した。テールとブロック分割、空のWAV、無効な係数、途中の処理失敗で作業中の出力が残らないことを照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#fir-wav)

9e2803e8のUbuntu単体とWindows・macOS配布が通過した。Ubuntu配布は既存の翻訳検証で停止した。次は `sdk/portable-dsp/examples/c-api/portable_dsp_delay_wav_mcp.py` にFIRを追加し、対応ライブラリでの発見・処理・エラーと、旧ライブラリでの表示範囲を独立クライアントで確認する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47436686019)

## 共有ライブラリのFIRを独立したPythonコードから使う

developの9e2803e8から、インストール済みPortable DSPのFIRを呼び出すPython例を追加した。Windowsで新旧合わせた31件が通過した。FIRではステレオ履歴、リセット、無効なサイズと数値エラーの区別に加え、FIRの関数を持たないABIバージョン1のDLLを実際に読み込み、診断を確認した。掲載コードと実行例は同じ3タップの応答を表示した。 [Pythonの4言語ガイド](../sdk/portable-dsp/README.md#python-fir)

560643bcのUbuntu単体とWindows・macOS配布は通過した。Ubuntu配布は既存の翻訳検証で停止した。次は `sdk/portable-dsp/examples/c-api/pcm16_wav.py` を使ってPCM16 WAVのFIR処理を作り、機械可読な操作定義、テール、ブロック分割、失敗時の出力を検証する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47436195960)

## オプションのC ABIから固定係数FIRを使う

developの560643bcから、ABIバージョン1にFIRの準備・処理・リセット・解放を追加した。WindowsでコアとCの8試験、インストール済み共有ライブラリを使う独立C試験、4言語の掲載コードが通過した。係数のコピー、無効なサイズと数値エラーの区別、失敗後のサンプルと履歴、リセットを確認した。 [C ABIの4言語ガイド](../sdk/portable-dsp/README.md#c-abi-fir)

次は `sdk/portable-dsp/examples/c-api` で、共有ライブラリを直接呼ぶPython例を追加する。既存のストリーム管理を再利用し、FIRの関数がない旧ライブラリを開いた場合の診断も検証する。正式リリースは保留。

## OSTFファイルなしで固定係数FIRを使う

developのaa0a930cから、独立C++ライブラリに `portable_dsp::Fir` を追加した。準備時に係数をコピーし、Float32のインターリーブとプレーナーを処理する。Windowsでコア・C ABIの8試験、インストール済みライブラリを使う別プロジェクトの2試験、4言語に共通の掲載コードが通過した。タップ順、ステレオ履歴、レイアウト切り替え、数値エラー後のサンプルと履歴を照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#standalone-fir)

次は `sdk/portable-dsp/include/portable_dsp/c_api.h` と `sdk/portable-dsp/src/c_api.cpp` から独立FIRを呼び出せるようにし、係数コピー、バッファーサイズと数値エラーの区別、リセットを独立Cビルドで確認する。正式リリースは保留。

## 直列グラフでインラインFIRを処理する

developの7168ea47から、Portable DSP 1.0.0と1.1.0の直列グラフで、インライン係数のFIRを適用できるようにした。WindowsでTypeScriptのビルド、JavaScriptの64件、Pythonの57件、両方の実行例、API索引の検証が通過した。インパルス、ステレオの履歴、タップ順、非正規化数、テール、数値エラー、処理量と履歴の上限を確認した。既存の素材付きOSTFPで外部リソースとオーディオ素材のカーネルを指定すると、未対応の診断が返ることも確認した。インストール済み配布物の試験はCIで確認する。 [4言語の図解](guides/ja/audio.md#inline-fir) · [共通検証データ](../sdk/fixtures/serial-inline-fir.json)

2cbbca00のWindows・macOS配布では、インストールしたSDKの2次フィルター試験まで通過した。Ubuntu配布では既存の翻訳検証が残る。次は `sdk/portable-dsp` に、OSTFプロジェクトなしで使える固定係数FIRを追加し、同じインパルスとステレオの共通入力を使ってC++のFloat32出力を検証する。正式リリースは保留。 [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47432957286)

## 独立版Portable DSPでも安定限界付近の係数を扱う

developの2cbbca00から、C++単体とTypeScript／Pythonグラフ処理で、単位円付近の丸め誤差を避ける分母判定をそろえた。WindowsでC++とC ABIの試験7件、インストール済みライブラリを使う独立C試験1件、Pythonのctypes試験4件が通過した。境界の極を拒否し、すぐ内側の係数でインパルス応答を得ることを確認した。 [4言語ガイド](../sdk/portable-dsp/README.md#apply-a-normalized-biquad-to-a-float32-stream)

74e7b600のWindows・macOS配布とUbuntu単体のジョブが通過した。Ubuntu配布は既存の翻訳カタログの検証で停止した。次は `sdk/typescript/src/dsp-render.ts` と `sdk/python/src/ostf_sdk/_dsp_render.py` に、インライン係数を持つFIRを追加し、昇順の積和、チャンネル別の履歴、処理量と履歴の上限を共通入力で照合する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47432354551)

## ゲイン・2次フィルター・ディレイを同じグラフで検証する

developの74e7b600から、ノード配列と接続の順序が異なる例、ディレイ込みの末尾、各処理上限、数値エラーで中断する位置の共通ケースを追加した。単位円に近い安定な係数が丸めで拒否される例を追加し、両SDKの判定を修正した。WindowsでTypeScriptのビルドと両言語の関連テスト各4件が通過した。配布パッケージをインストールするCIにも同じ試験を追加した。 [4言語の図解](guides/ja/audio.md#biquad) · [共通検証データ](../sdk/fixtures/serial-biquad.json)

次は `sdk/portable-dsp/src/biquad.cpp` の安定判定を同じ境界条件で確認し、C++とC ABIの試験に追加する。その後、直列グラフのインラインFIRを実装する。正式リリースは保留。

## OSTF SDKの直列グラフで2次フィルターを処理する

developの03ad05c2から、TypeScript／JavaScriptとPythonで、Portable DSP文書の固定係数biquadを処理できるようにした。WindowsでTypeScriptのビルド、JavaScriptの63件、Pythonの56件が通過した。共通のOSTFPを開く両言語の例で同じインパルス応答を得た。1.0.0と1.1.0のグラフで、チャンネル別の履歴、非正規化数、テール、数値エラー時に失敗フレームの手前までを返すことを照合した。 [4言語の図解](guides/ja/audio.md#biquad) · [共通検証データ](../sdk/fixtures/serial-biquad.json)

独立Python例の03ad05c2はUbuntuの単体ジョブで通過した。同じ実行のUbuntu配布ジョブは、既存資料に未登録の翻訳7,534件があり、全体の翻訳検証で停止した。macOSとWindowsの配布ジョブは通過した。 [単体ジョブ](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47430290536/job/145381467687) · [翻訳検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47430290536/job/145381467571)

次は `sdk/fixtures/serial-biquad.json` と両言語のバイト契約試験を拡張し、ゲイン・2次フィルター・ディレイを1本の直列グラフで処理する場合の順序、テール、枠上限、再実行を照合する。正式リリースは保留。

## Pythonから2次フィルターを使い数値エラーを区別する

developのff99e058から、正規化係数5つを受け取る独立Python例を追加した。ハンドルの所有とバッファー検査をほかの例と共有し、無効なブロックサイズと数値上の失敗を別の例外で扱う。Windowsでインストール済みDLLを使う試験16件と、4言語の掲載例が通過した。非有限入力やオーバーフロー後のサンプルと履歴を照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#process-normalized-biquad-coefficients-from-python)

次はUbuntuで独立Python例を確認し、`sdk/typescript/src/dsp-render.ts` と `sdk/python/src/ostf_sdk/_dsp_render.py` に、既存OSTF規格の静的biquadを追加する。共通サンプルで `float64-ordered` の演算ごとの非正規化数の扱いと、途中失敗で完全なフレームだけを返すことを検証する。正式リリースは保留。

## C ABIで2次フィルターの数値エラーを区別する

developの754edf60から、オプションのC ABIに正規化2次フィルターの準備、処理、リセット、解放を追加した。無効なブロックサイズは状態コード1、非有限入力やFloat32の範囲外では4を返す。Windowsのコア・C試験7件、インストール先を使う独立C試験1件、4言語の掲載Cコードが通過した。失敗したブロックのサンプルと履歴が保たれることを照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#process-a-normalized-biquad-through-the-c-abi)

developのff99e058で、Ubuntuのインストール済みライブラリを使う独立C試験が通過した。Windowsのctypesで `artifacts/portable-low-pass-1796418227/install-c-biquad/bin/libportable_dsp_c.dll` を読み込み、状態コード1と4、およびエラー後のインパルス応答を参照値に照合した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47429765603/job/145379655649)

## 独立C++ランタイムに正規化係数の2次フィルターを追加する

developのb8eb1757から、Portable DSP単体に `Biquad` を追加した。5.4のPortable DSP §9.1と同じ係数順でbinary64の履歴を更新し、検査済みのブロックをFloat32で返す。WindowsでコアとCの試験7件が通過した。独立計算したインパルス、分割ブロック、チャンネル別バッファー、不安定な係数の拒否、非有限入力やオーバーフロー時のサンプルと履歴の保持を照合した。4言語の掲載コードもインストール済みライブラリでビルドして実行した。 [4言語ガイド](../sdk/portable-dsp/README.md#apply-a-normalized-biquad-to-a-float32-stream)

developの754edf60で、2次フィルターを含むUbuntuのスタンドアロン試験が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47429143476/job/145377538546)

## ローパスの出力をMCPの区間比較に渡す

developのde4da719から、既存の2接続MCPクライアントにローパス処理とピーク・RMS比較をつなぐ例を追加した。Windowsの独立試験と4言語の掲載例で、全3フレームを幅2で比較し、左ピークが `[32767,32768]/32768` から `[23987,22266]/32768` に変わることと、各区間のRMSを照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#measure-peak-and-rms-changes-after-a-low-pass)

developのb8eb1757で、Ubuntuの2接続を使うローパスの比較試験が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47428590768/job/145375537461)

## WAVのローパス処理をローカルMCPで公開する

developの4c2222d8から、PCM16ローパスの機能記述を追加し、対応するC関数のあるライブラリを指定すると既存のローカルMCPから使えるようにした。WindowsでWAV試験10件、独立MCP試験、4言語の掲載例を実行した。ローパスの発見、出力PCM、ナイキスト周波数での拒否、ディレイのみを提供する従来のDLLでの起動と処理を確認した。 [4言語ガイド](../sdk/portable-dsp/README.md#discover-and-apply-the-wav-low-pass-over-mcp)

developのde4da719で、UbuntuのローカルMCP試験が通過した。 [UbuntuのMCP検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47427886918/job/145373086330)

## PCM16 WAVを小さなブロックでローパス処理する

developのd9ca1ebdから、インストール済みのCライブラリを使い、PCM16 WAVをローパス処理して新しいWAVに書き出すPython例を追加した。ディレイとWAV入出力を共有する。WindowsでローパスWAV試験4件、ディレイWAV試験5件、MCP連携、4言語の掲載例が通過した。1・2・3フレームのどの区切り方でも出力PCMが一致し、端数が半分の場合の丸めも照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-wav)

developの4c2222d8で、Ubuntuのインストール済みライブラリを使うPCM16ローパス試験が通過した。 [UbuntuのWAV検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47427110476/job/145370403418)

## Pythonから1次ローパスを呼び出す

developの6ef6c181から、C ABIを通して1次ローパスを使う独立Python例を追加した。ディレイと共通のハンドル所有とFloat32バッファー検査を使い、ブロック処理、履歴のリセット、終了時の解放ができる。Windowsでインストール済みDLLを使う試験18件と、4言語の掲載例が通過した。 [4言語ガイド](../sdk/portable-dsp/README.md#filter-consecutive-float32-blocks-from-python)

developのd9ca1ebdで、Ubuntuのインストール済みライブラリを使うPythonローパス試験が通過した。Windowsでは48 kHz・12 kHzカットオフで入力 `[32767,0,0,0,-32768,0]` を1、2、3フレームのブロックに分け、期待するPCM16 `[23987,0,6427,0,-22266,0]` と照合した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47426384973/job/145367884503)

## C ABIから1次ローパスを呼び出す

developの9d9653c5から、オプションのC ABIに1次ローパスの作成、インターリーブ処理、リセット、解放を追加し、固定ディレイと共通の引数検査を使うようにした。WindowsでコアとCの試験6件、インストール済みの独立C試験1件、既存Pythonゲインとディレイの試験9件、4言語の掲載C例が通過した。公開シンボル10件と、2ブロックをまたぐインパルス応答を照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#process-a-one-pole-low-pass-through-the-c-abi)

developの6ef6c181で、Ubuntuのインストール済みライブラリを使う独立C試験が通過した。Windowsでは `artifacts/portable-low-pass-1796418227/install-c-low-pass/bin/libportable_dsp_c.dll` をctypesから読み、分割したインパルス応答がC++の参照値に一致した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47425797456/job/145365843668)

## 独立C++ランタイムに1次ローパスを追加する

developの58d2e56bから、Portable DSP単体のC++ライブラリに `OnePoleLowPass` を追加した。インターリーブとチャンネル別のFloat32バッファーを処理し、各チャンネルの履歴をブロック間で保持する。WindowsでコアとCの試験6件が通過した。48 kHzと96 kHzでカットオフ6 kHzの振幅が約0.7071になること、インパルス応答、バッファーの重なりや無効な設定の拒否を照合した。4言語の掲載C++コードをインストール済みライブラリでビルドし、実行した。 [4言語ガイド](../sdk/portable-dsp/README.md#filter-a-float32-stream-with-a-one-pole-low-pass)

developの9d9653c5で、1次ローパスを含むUbuntuのスタンドアロン試験が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47425244984/job/145363911573)

## WAVディレイの生成物を別のMCPツールで検査する

developの680f9228から、2つのMCPセッションでWAVディレイとピーク検査をつなぐクライアント例を追加した。ディレイのファイル名と出力フレーム数を次のツールに渡す。Windowsの独立試験と4言語の掲載コマンドで、左右ともピークがフレーム0から2へ移ること、出力のPCM一致、空入力では両方のピークと差分がnullになることを照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#measure-the-peak-shift-after-a-delay)

developの58d2e56bで、Ubuntuの2接続を使うMCPクライアント試験が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47424575881/job/145361604223)

## WAVディレイをローカルMCPツールとして公開する

developのb5c1ac84から、インストール済みのCディレイを使うオプションのstdio MCPアダプターを追加した。既存の機能記述とWAVレンダーを再利用する。Windowsの独立クライアントと4言語の掲載例で、ツールの発見、余韻を含むPCM、Unicodeを含む出力名、フォルダー外の名前の拒否、既存出力の保持を照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#run-the-wav-delay-as-a-local-mcp-tool)

developの680f9228で、Ubuntuの独立MCP試験が通過した。外部AIクライアントとネットワーク経由の接続は未検証。 [UbuntuのMCP検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47423916530/job/145359339304)

## WAVディレイの引数と結果を機械可読にする

developの823dbbfbから、独立PythonのWAVディレイに `--describe` を追加した。外部プログラムがCライブラリやWAVを開く前に、必要なABI、音声形式、引数とフレーム集計のJSONスキーマを取得できる。Windowsで独立WAV試験5件と4言語の掲載コマンドが通過し、機能記述の既定値と実際の出力の項目が一致した。 [4言語ガイド](../sdk/portable-dsp/README.md#discover-the-wav-delay-parameters)

developのb5c1ac84で、Ubuntuの機能記述を含む独立WAV試験が通過した。 [Ubuntuの機能記述検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47423354228/job/145357368766)

## PythonからPCM16 WAVに固定ディレイをかける

developの1c005aedから、インストール済みのCディレイでPCM16 WAVを小さなブロックに分けて処理する独立Python例を追加した。元の長さにそろえる出力と、余韻を含める出力を選べる。Windowsで4件の試験と4言語の掲載例を実行し、PCM16の上下限、短いモノラル・空入力、入力の保持、処理途中で別の利用者が作った出力先の保持を照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#delay-a-pcm16-wav-from-python)

developの823dbbfbで、Ubuntuのインストール済みライブラリを使うPython WAV試験が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47422891036/job/145355770289)

## インストール済みの固定ディレイをPythonから使う

developの032a7108から、PythonでCの固定ディレイを所有し、ブロック処理、履歴リセット、コンテキストを抜けるときの解放ができる独立例を追加した。Windowsでインストール済みDLLを使うディレイ試験5件、ゲイン試験4件と、4言語の掲載例が通過した。複数ブロックの履歴、無効なサイズでの入力・履歴の保持、例外時の解放、解放済みハンドルの拒否を照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#keep-delay-state-across-python-blocks)

developの1c005aedで、Ubuntuのインストール済みライブラリを使うPythonディレイ試験が通過した。Windowsで上下限を含む入力 `[(-32768,32767),(16384,-1200),(1,-1)]` に2フレームのディレイをかけ、無音2フレームに続いて元の3フレームがPCM16で正確に出ることをバッファー単位で確認した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47422478479/job/145354326271)

## C ABIで音声ブロックをまたいで固定ディレイをかける

developの2c13bc39から、準備済みの固定ディレイを不透明なCハンドルで保持し、Float32ブロックのインプレース処理、履歴リセット、解放をできるようにした。WindowsでコアとCの試験5件、インストール先を別フォルダーから使うC試験1件、既存Pythonゲイン試験4件が通過した。4言語の掲載Cコードもコンパイルして実行した。Windowsではディレイ追加後に必要になったコンパイラーの別DLLを静的リンクで解消した。 [4言語ガイド](../sdk/portable-dsp/README.md#process-a-fixed-delay-across-c-audio-blocks)

developの032a7108で、Ubuntuのインストール済みライブラリを使うCと既存Pythonゲインの試験が通過した。Windowsのインストール済みDLLにctypesで直接接続して、作成、2フレームのディレイをブロック境界をまたいで処理、リセット、破棄まで確認した。メモリー確保失敗の強制注入とmacOSのビルドは未実施。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47421618087/job/145351335790)

## インストール済みのC ABIをPythonから使う

developの8b1a1dc4から、標準ライブラリのctypesでPortable DSPの共有ライブラリを使う独立例を追加した。ABI版を照合し、整列した書き込み可能な連続Float32バッファーをその場で処理する。Windowsの別フォルダーからインストール済みDLLを読み込む試験4件と、4言語の掲載例が通過した。不一致のABI、読み取り専用・不連続・非整列のバッファー、不正ゲイン、空入力を照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#call-the-installed-c-library-from-python)

developの2c13bc39で、Ubuntuのインストール済みライブラリを使うPythonの試験が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47420651102/job/145347969289)

## 独立アプリ向けのC ABIで固定ゲインを処理する

developの744588efから、Portable DSPのオプションの共有ライブラリにABI版の照会とFloat32固定ゲインを追加した。公開ヘッダーは `sdk/portable-dsp/include/portable_dsp/c_api.h`。WindowsのLLVM-MinGWでコアとC利用例の試験5件、インストール先を別フォルダーから使うCの試験1件、既定のC++のみのビルドとインストールが通過した。DLLの公開シンボルは宣言どおり2件で、Cの出力は `[0.25,-0.25,0.5,-0.125]` に一致した。 [4言語ガイド](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

developの8b1a1dc4で、Ubuntuのインストール済みライブラリを使う独立C試験が通過した。Windowsでは `artifacts/portable-c-abi-1796416351/install/bin/libportable_dsp_c.dll` をPythonから読み込み、ABI版1、同じ出力、無限大ゲイン時のバッファー保持を実測した。macOSのビルド、外部AIクライアントとの接続、長期のバイナリ互換性は未検証。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47420107985/job/145346084670)

## 対応する区間でMid/SideのピークとRMSを同時に比較する

developの1d322488から、スタンドアロンの比較JSON、ローカルJSON、stdio MCPでMid/Sideの最大絶対振幅と差分も取得できるようにした。RMSと同じリクエストで指定できる。WindowsのWAV試験、独立MCP試験、4言語の掲載例で、加工後の2区間目は両成分のピークが0.25、RMSが約0.176777になることを照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#compare-midside-peaks-and-rms-together)

ピーク比較を含むdevelopの744588efで、Ubuntuのスタンドアロンビルドとstdio MCP試験が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47419357902/job/145343491618)

## 対応する区間ごとにMid/Side RMSを比較する

developのd0c4ad99から、スタンドアロンの比較JSON、ローカルJSON、stdio MCPに区間別の加工前後のMid/Side RMSと符号付き差分を追加した。WindowsでWAV・独立MCP試験と4言語の掲載例を実行し、左右の極性、無音のステレオ、モノラルでのnull、1フレームの末尾と半サンプル相当の値を照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#compare-midside-rms-across-aligned-windows)

RMS比較を含むdevelopの1d322488で、Ubuntuのスタンドアロンビルドとstdio MCP試験が通過した。Windowsの既存検査で、下記と同じWAVの最大振幅は加工前 `[(0.25,0),(0.125,0.125),(0,0)]`、加工後 `[(0,0.25),(0.25,0.25),(1/65536,65535/65536)]` に一致した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47418787059/job/145341487639)

## 極性補正から区間別の比較とモノラル化をつなぐ

developのd8c72584から、MCPの極性反転で返るファイル名を区間別比較とモノラル化に直接渡す例を更新した。Windowsの独立MCP試験と4言語の掲載例で、先頭2フレームは類似度が−1から1に変わり、無音の末尾は前後ともnullになった。補正前のモノラル出力 `[0,0,0]`、補正後の `[8192,-4096,0]` と、両ステレオWAVの保持を照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#verify-a-polarity-correction-before-mixing-to-mono)

極性補正を含むdevelopのd0c4ad99で、Ubuntuのスタンドアロンビルドとstdio MCP試験が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47418100275/job/145339088265)

Mid/Side比較用のWAVは冒頭2フレームを無音にし、以後のサンプルを加工前 `[(8192,8192),(-8192,-8192),(8192,0),(0,8192),(0,0)]`、加工後 `[(8192,-8192),(-8192,8192),(16384,0),(0,0),(32767,-32768)]` とした。開始2、長さ5、区間幅2でのRMSは加工前 `[(0.25,0),(0.125,0.125),(0,0)]`、加工後 `[(0,0.25),(0.25/√2,0.25/√2),(1/65536,65535/65536)]` だった。

## 対応する区間ごとに左右チャンネルの類似度を比較する

developの66fec18dから、スタンドアロンの比較JSON、ローカルJSON、stdio MCPに、加工前後それぞれの左右チャンネルの類似度と符号付き差分を追加した。WindowsでWAV試験、独立MCP試験、4言語の掲載例を実行した。類似度1から−1への変化、内積ゼロ、片側無音、モノラル、末尾の1フレームを照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-aligned-windows)

比較機能を含むdevelopの647cd368で、Ubuntuのスタンドアロンビルドとstdio MCP試験が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47416994981/job/145335243640)

次は `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` と4言語ガイドの極性補正からモノラル化までの手順に、区間別比較を直接つなぐ。WindowsのローカルJSONでは、既存の `opposed-pair.wav` の右だけを反転すると先頭2フレームが−1から1、末尾の無音1フレームが前後ともnullになった。PCMを照合すると原本のモノラル化は `[0,0,0]`、補正後は `[8192,-4096,0]` だった。外部AIクライアントとの接続は未検証。正式リリースは保留。

## 加工前後のピークを中心に音声を切り出す

developの628e22a2から、MCPで加工前後のピークを比較し、それぞれの左ピークを中心にステレオ3フレームを切り出す手順を追加した。Windowsの独立MCP試験と4言語の掲載例で、加工前はファイルのフレーム2、加工後はフレーム3から切り出し、どちらも出力の2番目のフレームがピークになることを確認した。PCM12サンプルが参照値に一致し、独立試験で両入力の保持を照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#extract-excerpts-centered-on-both-peaks)

切り出しの連携試験を含むdevelopのc99c680bで、Ubuntuのスタンドアロンビルドとstdio MCP試験が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47414693134/job/145327171623)

次は `sdk/portable-dsp/examples/standalone/wav_preview.py` で区間別の左右チャンネルの類似度を加工前後で比較する。Windowsの既存WAV検査で、先頭2フレームを無音にし、その後に加工前 `[(4096,4096),(4096,4096),(4096,0),(0,4096),(4096,0)]`、加工後 `[(4096,-4096),(4096,-4096),(4096,4096),(4096,4096),(4096,4096)]` を配置した。フレーム2から5フレームを幅2で検査すると、類似度は加工前 `[1,0,null]`、加工後 `[-1,1,1]` に一致した。外部AIクライアントとの接続は未検証。正式リリースは保留。

## 対応する区間ごとに加工前後のピーク位置を比較する

developのa22d0623から、スタンドアロンの比較JSON、ローカルJSON、stdio MCPにチャンネル別ピーク位置の比較を追加した。加工前後のファイル先頭基準のフレーム番号と符号付き差分を返す。無音側の位置と、その位置を使う差分はnullになる。WindowsでWAV試験と独立MCP試験が通過し、同じ振幅の先着、正負の差分、1フレームの最終区間、両WAVの保持を照合した。4言語の掲載例も実行した。 [4言語ガイド](../sdk/portable-dsp/README.md#compare-peak-frame-positions-across-aligned-windows)

比較機能を含むdevelopのd2064829で、Ubuntuのスタンドアロンビルドとstdio MCP試験が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47413360443/job/145322493499)

次は `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` で、同じ例の左チャンネルの加工前ピーク3、加工後ピーク4を中心とした3フレームの切り出しを検証する。WindowsのローカルJSONではそれぞれ開始2と3のステレオ出力を得て、PCMが `[(0,0),(500,-500),(-500,100)]` と `[(0,500),(500,-500),(0,700)]` に一致した。外部AIクライアントとの接続は未検証。正式リリースは保留。

## ゲイン処理のクリップ数と保存WAVの上下限サンプルを照合する

developの43a263d5から、ゲイン処理が返すファイル名をMCPの区間比較に直接渡す例を追加した。Windowsの独立MCP試験と4言語の掲載例で、処理中のクリップ2件、出力の上下限サンプル3件、各区間で上限の件数が1件増えることを照合した。独立試験では出力PCM6値と比較前後の両WAVの保持も確認した。 [4言語ガイド](../sdk/portable-dsp/README.md#compare-pcm16-endpoints-by-window-after-applying-gain)

連携試験を含むdevelopの12e953dbで、Ubuntuのスタンドアロンビルドとstdio MCP試験が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47412330146/job/145318866480)

次は `sdk/portable-dsp/examples/standalone/wav_preview.py` で、同じ区間にある加工前後のチャンネル別ピーク位置を比較できるようにする。Windowsの既存WAV検査で、開始フレーム3、幅2、長さ5の範囲を確認した。入力PCMの2チャンネルの組は加工前 `[(500,-500),(-500,100),(0,0),(0,0),(100,100)]`、加工後 `[(0,500),(500,-500),(0,700),(0,0),(100,0)]`。先頭3フレームは無音とした。区間別のピーク位置は加工前 `[[3,3],[null,null],[7,7]]`、加工後 `[[4,3],[null,5],[7,null]]` に一致した。外部AIクライアントとの接続は未検証。正式リリースは保留。

## 対応する区間ごとにPCM16の上下限の件数を比較する

developのfb4c97e3から、WAV加工前後の区間別比較に、−32768と32767に達したチャンネル別の件数と符号付き差分を追加した。スタンドアロンの比較JSON、ローカルJSON、stdio MCPで取得できる。WindowsでWAV試験、独立MCP試験、4言語の掲載例を実行した。途中開始、1フレームの最終区間、上下限の直前の値の除外、両WAVの保持を確認した。 [4言語ガイド](../sdk/portable-dsp/README.md#compare-pcm16-limit-counts-across-aligned-windows)

区間別比較を含むdevelopの5e5455cbで、Ubuntuのスタンドアロンビルドとstdio MCP試験が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47410403617/job/145312063096)

次のゲイン処理との連携に向け、WindowsのローカルJSONで6フレームのモノラルWAVを加工した。加工時のクリップは2件、出力で上下限にあるサンプルは3件で、比較では2区間とも上限の件数が1件増えた。出力PCMの6値と原本保持も照合した。次は `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` の `check_gain_window_limits` に直接比較を追加する。外部AIクライアントとの接続は未検証。正式リリースは保留。

## 全体のDCを除去した後に残る区間の偏りを確認する

developの390e8896から、WAV全体のDC除去と対応区間の比較をMCPでつなぐ例を追加した。Windowsでは左右の全体平均がゼロになり、最初の2区間に反対符号の偏りが残った。最後の1フレームは両チャンネルともゼロになった。独立MCP試験で補正後のPCMと両ファイルの保持を照合し、4言語の掲載例を実行した。 [4言語ガイド](../sdk/portable-dsp/README.md#check-local-bias-after-removing-the-whole-file-offset)

連携試験を含むdevelopのc20382e8で、Ubuntuのスタンドアロンビルドとstdio MCP試験が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47408974929/job/145307066251)

次は `sdk/portable-dsp/examples/standalone/wav_preview.py` でPCM16端点の件数を加工前後で区間・チャンネル別に比較する。Windowsで既存の `--inspect --include-window-pcm16-limits` を2つのWAVに実行し、開始フレーム3、5、7の各区間について、正負の件数と加工前後の手計算との差分を参照値に照合した。最後の区間は1フレーム。参照は `artifacts/wav-gain-1796352668/window-endpoint-compare-reference.json`。比較機能への組み込みが次の実装。外部AIクライアントとの接続は未検証。正式リリースは保留。

## 対応する区間ごとのDCオフセットを比較する

developの5ea180edから、加工前後の比較に区間・チャンネル別のDCオフセットと符号付き差分を追加した。スタンドアロンの比較JSON、ローカルJSONとstdio MCPで取得できる。Windowsで途中開始、短い最終区間、PCM16端点間の差分 `±65535/32768` が独立参照に一致した。独立CTest 2件、MCP試験、4言語の掲載例も通過した。 [4言語ガイド](../sdk/portable-dsp/README.md#compare-dc-offset-across-aligned-windows)

区間別DC比較を含むdevelopの5c87188bでUbuntu CIが通過した。次は `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` で、全体のDCを除去した後に残る局所的な偏りを比較する。WindowsのローカルJSONで全体平均がゼロになった後も、最初の2区間に反対符号の偏りが残ることと、出力PCM・原本保持を確認した。参照は `artifacts/wav-gain-1796352668/wav-dc-removal-residual-reference-diudle81/reference.json`。外部AIクライアントとの接続は未検証。正式リリースは保留。 [区間別DC比較のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47408038223/job/145303735247)

## ゲイン処理後に指定範囲を比較する

developの41489e59から、MCPでゲインを半分にし、同じ元フレーム範囲の加工前後を比較する例を追加した。Windowsの独立MCP試験と4言語の掲載例で、フレーム5・7・9から始まる長さ2・2・1の区間のRMSを参照値と照合した。最後の区間では左右とも差分が−0.015625だった。独立試験ではクリップがゼロで、出力PCMが参照と一致し、比較後も両WAVのバイト列が保持された。 [4言語ガイド](../sdk/portable-dsp/README.md#compare-a-selected-range-after-applying-gain)

連携試験を含むdevelopの70de8890でUbuntu CIが通過した。次は `sdk/portable-dsp/examples/standalone/wav_preview.py` の加工前後比較で区間ごとのDCオフセットと符号付き差分を扱う。 `artifacts/wav-dc-window-comparison-reference-4w226qpi/reference.json` に独立参照を用意し、Windowsで両WAVを検査して手元で差分を求めると、範囲途中からの3区間が参照に一致した。最初の区間はPCM16の両端点間の差分で、左右がそれぞれ `65535/32768` と `-65535/32768` だった。外部AIクライアントとの接続は未検証。正式リリースは保留。 [連携試験のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47407052827/job/145300306813)

## 加工前後のRMSを区間ごとに比較する

developの099c6e24から、区間内のRMSを加工前・加工後・符号付き差分で返すオプションを追加した。スタンドアロンの比較JSON、ローカルJSON、stdio MCPで使える。Windowsで独立CTest 2件、MCP試験、CLIと4言語の掲載例が通過した。 [4言語ガイド](../sdk/portable-dsp/README.md#compare-the-change-in-rms-across-successive-windows)

区間RMS比較を含むdevelopのd1458f48でUbuntu CIが通過した。次は `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` で途中のフレームから開始して末尾に短い区間が残るゲイン連携例を検証する。WindowsのローカルJSONでフレーム5、7、9から始まる2・2・1フレームの比較結果を照合した。参照は `artifacts/wav-gain-rms-window-reference-0dp2ub70/reference.json`。外部AIクライアントとの接続は未検証。正式リリースは保留。 [区間RMS比較のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47313388140/job/144974168517)

## 片チャンネルのピーク前後を書き出す

developの65752670から、MCPで右チャンネルのピーク位置を取得し、その前後をステレオで切り出してから右だけをモノラルに書き出す例を追加した。Windowsでフレーム7を中心に原本の3フレームを取り出し、モノラルPCMが `[0, -16384, 0]` になることを確認した。独立MCP試験では入力2ファイルも保持され、4言語の掲載例が通過した。 [4言語ガイド](../sdk/portable-dsp/README.md#export-the-audio-around-one-channels-peak)

次は連携試験のUbuntu CIを確認し、`sdk/portable-dsp/examples/standalone/wav_preview.py` の加工前後の比較で、区間別のRMSと差分を返す。正式リリースは保留。

## 区間ごとに各チャンネルのピーク位置を調べる

developのf197724cから、CLIの `--include-window-peak-frames` とローカルJSON・stdio MCPの `includeWindowPeakFrames` を追加した。区間ごとに、ファイル先頭基準でチャンネル別の最初のピーク位置を返す。無音チャンネルは `null`。Windowsで独立参照、独立CTest 2件、MCP試験と4言語の掲載例が通過した。 [4言語ガイド](../sdk/portable-dsp/README.md#find-each-channels-peak-frame-within-a-window)

ピーク位置の検査を含むdevelopの6fff8d3cでUbuntu CIが通過した。次は `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` で、片チャンネルのピーク前後を切り出し、そのチャンネルだけをモノラルで書き出す。WindowsのローカルJSONで右のピークがフレーム7、出力PCMが `[0, -16384, 0]` と確認した。参照は `artifacts/wav-gain-1796352668/wav-right-peak-excerpt-8jbskv8s/reference.json`。外部AIクライアントとの接続は未検証。正式リリースは保留。 [ピーク位置のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47310971895/job/144965926534)

## ゲイン処理前後のPCM16端点を区間ごとに比較する

developのbde77908から、モノラルWAVをMCPで区間検査し、ゲインを適用して再検査する例を追加した。Windowsで、出力にはPCM16端点のサンプルが3個あり、ゲイン処理中に実際にクリップしたのは2個と確認した。最初の区間は32767にちょうど達し、残る2個は次の区間にある。独立MCP試験でPCMと原本の保持を照合し、4言語の掲載例を実行した。 [4言語ガイド](../sdk/portable-dsp/README.md#compare-pcm16-endpoints-by-window-after-applying-gain)

次は連携試験のUbuntu CIを確認し、`sdk/portable-dsp/examples/standalone/wav_gain.cpp` で区間内の左右チャンネル別ピーク位置をファイル先頭基準で取得する。独立参照を `artifacts/wav-channel-window-peak-frames-4gqfjf3i/reference.json` に用意した。正式リリースは保留。

## 区間ごとのPCM16端点のサンプルを数える

developの07740bd8から、CLIの `--include-window-pcm16-limits` とローカルJSON・stdio MCPの `includeWindowPcm16Limits` を追加した。各区間で−32,768と32,767の件数をチャンネル順に返す。Windowsで途中開始、端点に隣接する値、短い最終区間と空範囲の参照に一致し、独立CTest 2件、MCP試験、4言語の掲載例が通過した。 [4言語ガイド](../sdk/portable-dsp/README.md#count-pcm16-endpoint-samples-across-successive-windows)

区間別の端点検査を含むdevelopの4d24ec0eでUbuntu CIが通過した。次は `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` で、一定のゲインを適用する前後の端点件数を区間ごとに比較する。WindowsのローカルJSONで、出力に端点のサンプルが3個あり、実際にゲイン処理でクリップしたのは2個と照合した。参照は `artifacts/wav-gain-1796352668/wav-gain-window-limits-4vnpu309/reference.json`。外部AIクライアントとの接続は未検証。正式リリースは保留。 [区間別端点検査のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47309658765/job/144961446339)

## RMSが最も高い区間を切り出す

developの63074e0bから、MCPでチャンネル別RMSを比較し、最も高い区間を切り出す例を追加した。Windowsの独立MCP試験と4言語の掲載例では、左ピーク最大の区間はフレーム0、左RMS最大の区間はフレーム3から始まった。後者の左右3フレームをコピーし、PCMと原本保持を照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#extract-the-window-with-the-highest-channel-rms)

次は連携試験のUbuntu CIを確認し、`sdk/portable-dsp/examples/standalone/wav_gain.cpp` でPCM16上限・下限のサンプル数を区間ごとに調べる機能を追加する。参照値を `artifacts/wav-window-pcm16-limits-reference-egm9l_nr/reference.json` に用意した。正式リリースは保留。

## 区間ごとのチャンネル別RMSを測る

developの9842588cから、CLIの `--include-window-rms` とローカルJSON・stdio MCPの `includeWindowRms` を追加した。モノラル・ステレオとも、各区間でファイルのチャンネル順にRMSを返す。Windowsで途中開始、短い最終区間、空範囲の独立参照に一致し、独立CTest 2件、MCP試験、4言語の掲載例が通過した。 [4言語ガイド](../sdk/portable-dsp/README.md#measure-per-channel-rms-across-successive-windows)

区間別RMSを含むdevelopの5b6f0fdfでUbuntu CIが通過した。次は `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` で、ピークの高い短音とRMSの高い持続音を区別して切り出す例を検証する。WindowsのローカルJSONで、ピーク最大の区間はフレーム0、RMS最大の区間はフレーム3から始まることを確認し、持続音側を切り出した。参照は `artifacts/wav-gain-1796352668/wav-channel-rms-excerpt-haky86vt/reference.json`。外部AIクライアントとの接続は未検証。正式リリースは保留。 [区間別RMSのUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47308340826/job/144956977599)

## 偏りのある区間だけを補正する

developの3f130be5から、全体のDC平均がゼロでも偏りのある区間をMCPで見つけ、切り出し・補正・再検査を行う例を追加した。Windowsで補正後のDCが両チャンネルともゼロ、PCMが `(1024, 1024), (-1024, -1024)` となることを確認した。クリップはゼロで、原本と未補正の切り出しを保持した。独立MCP試験と4言語の掲載例が通過した。 [4言語ガイド](../sdk/portable-dsp/README.md#center-an-excerpt-with-a-local-dc-offset)

次は連携試験のUbuntu CIを確認し、`sdk/portable-dsp/examples/standalone/wav_gain.cpp` の区間別検査にモノラル・ステレオのチャンネル別RMSを追加する。独立参照を `artifacts/wav-channel-window-rms-reference-_dwt15zp/reference.json` に用意した。正式リリースは保留。

## 区間ごとのDCオフセットを測る

developの84693ebaから、CLIの `--include-window-dc-offset` とローカルJSON・stdio MCPの `includeWindowDcOffset` を追加した。各区間にチャンネル順の平均線形振幅を返す。短い最終区間は実際のフレーム数で計算し、空範囲は区間なし。Windowsで独立参照、独立CTest 2件、MCP試験、4言語の掲載例が通過した。 [4言語ガイド](../sdk/portable-dsp/README.md#measure-dc-offset-across-successive-windows)

区間別DCオフセットを含むdevelopのdcaa29cbでUbuntu CIが通過した。次は `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` で偏りのある区間だけを切り出して補正する例を検証する。参照を `artifacts/wav-window-dc-correction-reference-6d3lxtya/reference.json` に用意し、WindowsのローカルJSONで切り出したPCMが期待どおりに補正され、元のWAVが保持されることを確認した。外部AIクライアントとの接続は未検証。正式リリースは保留。 [区間別DCオフセットのUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47305753749/job/144948192374)

## 逆極性の区間をモノラル試聴用に切り出す

developの428738cdから、MCPで相似度が負の区間を見つけ、切り出しとモノラル化をつなぐ例を追加した。全体の相似度がゼロで、区間ごとには `1, -1, null` となる参照WAVで検証した。Windowsの独立MCP試験では、ステレオの切り出しから作ったモノラルの2フレームがゼロになり、入力2ファイルのバイト列が保持された。4言語の掲載例も実行した。 [4言語ガイド](../sdk/portable-dsp/README.md#preview-an-opposite-polarity-window-in-mono)

次は連携試験のUbuntu CIを確認し、`sdk/portable-dsp/examples/standalone/wav_gain.cpp` で区間ごとのDCオフセット検査を追加する。参照値を `artifacts/wav-window-dc-reference-h49va1zr/reference.json` に作成した。実際の外部AIクライアントとの接続は未検証。正式リリースは保留。

## 区間ごとにステレオの相似度を調べる

developの1d787c8eから、CLIの `--include-stereo-window-similarity` とローカルJSON・stdio MCPの `includeStereoWindowSimilarity` を追加した。区間ごとの正規化内積を返し、片側が無音またはモノラル入力の場合は `null`。 [4言語ガイド](../sdk/portable-dsp/README.md#compare-stereo-similarity-across-successive-windows)

Windowsで独立参照の同一・逆極性・内積ゼロ・片側無音を含む測定と空範囲を照合した。独立CTest 2件、MCP試験、4言語の掲載例と、developの18e0951fのUbuntu CIが通過した。 [区間ごとの相似度のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47304441094/job/144943759919)

次のMCP連携例に向け、WindowsのローカルJSONで、範囲全体の相似度がゼロのWAVから逆極性の2フレームだけを切り出し、モノラル出力が2フレームともゼロであることを確認した。参照は `artifacts/wav-gain-1796352668/wav-negative-window-preview-euhg935t/reference.json`。次は `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` に同じ連携試験を追加する。外部AIクライアントは未検証。正式リリースは保留。

## 区間ごとのMid/Side RMSを測る

developの6d00c7d7から、CLIの `--include-mid-side-window-rms` とローカルJSON・stdio MCPの `includeMidSideWindowRms` を追加した。区間ごとにPCM16へ丸める前のMid/Side RMSを返す。短い最終区間は実際のフレーム数で計算し、モノラル区間は `null`、空範囲には区間がない。 [4言語ガイド](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-across-successive-windows)

Windowsで独立参照WAVの途中開始・短い最終区間・空範囲を照合した。独立CTest 2件とMCP試験が通過した。4言語の掲載例ではSideピークが同じ2区間で、RMSが `0.25` と `0.25 / sqrt(2)` に分かれた。developのcd249abaでUbuntu CIも通過した。 [区間別RMSのUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47303538033/job/144940743851)

次は `sdk/portable-dsp/examples/standalone/wav_gain.cpp` で区間ごとの左右の相似度を一度に返す。 `artifacts/wav-window-similarity-reference-b1hyj7lj/reference.json` に、同じ波形・逆極性・内積ゼロ・片側無音が連続する参照WAVの期待値を記録した。Windowsで既存のWAV検査を区間ごとに呼び、独立参照と一致した。外部AIクライアントとの接続は未検証。正式リリースは保留。

## Sideピークが最も強い区間を切り出す

developのf582b613から、MCPで区間ごとのSideピークを比較し、最も強い区間の正確なピーク位置と前後のPCMを取得する例を追加した。Windowsで短い最終区間を選び、ファイルのフレーム9にあるピークと直前のフレームを切り出した。独立MCP試験と4言語ガイド例が通過した。 [4言語ガイド](../sdk/portable-dsp/README.md#open-an-excerpt-around-the-strongest-side-peak)

連携試験を含むdevelopの22f9dd62でUbuntu CIが通過した。次は `sdk/portable-dsp/examples/standalone/wav_gain.cpp` で区間ごとのMid/Side RMSを一度に返す検査を追加する。途中開始と短い最終区間の参照値を `artifacts/wav-gain-1796352668/mid-side-window-rms-reference.json` に用意し、既存のRMS検査を区間ごとに呼ぶと同じ値が得られることをWindowsで確認した。外部AIクライアントとの接続は未検証。正式リリースは保留。 [連携試験のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47301951533/job/144935412460)

## 区間ごとのMid/Sideピークを測る

developの0e85cb1dから、CLIの `--include-mid-side-window-peaks` とローカルJSON・stdio MCPの `includeMidSideWindowPeaks` を追加した。正の区間幅を指定すると、区間ごとにPCM16へ丸める前のMid/Sideピークを返す。モノラル区間は `null`、空範囲は区間なし。 [4言語ガイド](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-across-successive-windows)

Windowsで独立参照の途中開始・短い最終区間・空範囲の値を照合した。独立CTest 2件、MCP試験、4言語ガイド例の実行と生成チェックが通過した。次はUbuntuの独立ジョブを確認し、MCPでSideピークが強い区間から正確な位置と切り出し範囲を求める手順を検証する。正式リリースは保留。

## ピーク位置の前後を切り出す

developの5b7c688eから、MCPでMid/Sideのピーク位置を取得し、その前後1フレームを既存の切り出しツールに渡す例を追加した。6フレームの参照WAVでは、先頭のMidと末尾のSideに対し、ファイル範囲内の `[0, 2)` と `[4, 6)` を切り出した。Windowsで独立MCP試験と4言語の掲載例を実行し、両出力のPCMと原本の保持を照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#extract-audio-around-a-mid-or-side-peak)

連携試験を含むdevelopの3dd5f321でUbuntu CIが通過した。次は `sdk/portable-dsp/examples/standalone/wav_gain.cpp` で区間ごとのMid/Sideピークを一度に取得するオプションを追加する。途中開始、短い最終区間、空範囲の独立参照を `artifacts/wav-mid-side-windows-reference-_qs0vnax/reference.json` に用意し、Windowsで既存APIを区間ごとに呼ぶと同じピークが得られることを確認した。実際の外部AIクライアントとの接続は未検証。正式リリースは保留。 [連携試験のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47300753147/job/144931388228)

## MidとSideのピーク位置を調べる

developの85343676から、CLIの `--include-mid-side-peak-frames` と、ローカルJSON・stdio MCPの `includeMidSidePeakFrames` を追加した。MidとSideの最大絶対振幅が最初に現れる位置をファイル先頭基準で返す。ゼロの成分の位置は `null`、モノラルでは結果全体が `null`。 [4言語ガイド](../sdk/portable-dsp/README.md#find-the-first-frame-of-each-mid-and-side-peak)

Windowsの独立CTest 2件、MCP試験、4言語ガイド例の実行と生成チェックが通過した。範囲の開始を480から481に変えると、同値のMidピークの位置が480から481へ変わり、Sideは482のままだった。位置の検査を含むdevelopの8d39a3f7でUbuntu CIも通過した。 [ピーク位置のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47299902537/job/144928548549)

次は `sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py` でピーク位置の前後をファイル内に収めて切り出し、ガイドに手順を載せる。WindowsのローカルJSONでは、ファイルの最初と最後にあるピークの周囲を既存APIで切り出し、参照PCM `artifacts/wav-peak-excerpt-reference-b59y0xfd/reference.json` と照合した。外部AIクライアントとの接続は未検証。正式リリースは保留。

## WAVのMid/Sideピークを測る

developの92d522fbから、CLIの `--include-mid-side-peak` とローカルJSON・stdio MCPの `includeMidSidePeak` を追加した。指定範囲内で、PCM16への丸め前のMidとSideそれぞれの最大絶対振幅を返す。無音・空のステレオ範囲は両方ゼロ、モノラルでは `null`。 [4言語ガイド](../sdk/portable-dsp/README.md#measure-mid-and-side-peaks-in-a-wav)

Windowsで単発のピーク、半刻み、PCM16の端点を含む独立参照の6条件に一致した。独立CTest 2件、MCP試験と4言語ガイド例の実行が通過した。次はUbuntuで確認し、`wav_gain.cpp` でMidとSideのピークが最初に現れるファイル先頭基準のフレーム番号を返すオプションを追加する。正式リリースは保留。

## 丸め前のMidと書き出したモノラルWAVを比較する

developの82bf154fから、左右の平均がPCM16の半刻みに来る3フレームをMCPで検査・モノラル化・再検査する例を追加した。Windowsで丸め前のMid RMSが `1/65536`、書き出したPCMが `[1, -1, -1]`、そのRMSが `1/32768` になった。独立MCP試験と4言語の掲載例が通過した。 [処理前後の例](../sdk/portable-dsp/README.md#compare-mid-with-the-written-mono-wav)

半刻みの連携試験を含むdevelopの99c97b87でUbuntu CIが通過した。次は `sdk/portable-dsp/examples/standalone/wav_gain.cpp` でMid/Sideのピークを選択範囲から調べる検査を追加する。処理のブロック境界に近い単発のピーク、正負端点、半刻み、無音、空範囲の参照を `artifacts/wav-mid-side-peak-reference-3z06wpqy/reference.json` に用意した。実際の外部AIクライアントとの接続は未検証。正式リリースは保留。 [連携試験のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47296539291/job/144917372220)

## WAVのMid/Side RMSを測る

developのee2eecc3から、`--include-mid-side-rms` とローカルJSON・stdio MCPの `includeMidSideRms` を追加した。左右の和と差をそれぞれ半分にして、PCM16に丸める前の線形振幅のRMSを返す。ステレオの無音または空範囲では両方ゼロ、モノラル入力では `null` を返す。 [4言語ガイド](../sdk/portable-dsp/README.md#measure-mid-and-side-rms-in-a-wav)

Windowsで独立参照の6条件に一致した。半刻みと逆極性のフルスケール近傍4,103フレームでも、Midの `1/65536` が保持された。独立CTest 2件、MCP試験、4言語ガイド例の実行と生成チェックも通過した。次はUbuntuで確認し、`test_wav_gain_mcp.py` でモノラル化の前後のRMSを比較する。実際の外部AIクライアントとの接続は未検証。正式リリースは保留。

## 極性を補正してモノラル化の結果を比較する

developのf74d509eから、MCPで左右を検査し、右の極性を明示的に反転し、再検査とモノラル化で確認する例を追加した。Windowsの独立クライアントで測定値が−1から1へ、モノラルPCMが `[0, 0, 0]` から `[8192, -4096, 0]` へ変わったことを確認した。4言語ガイドの掲載例も実行し、同じ結果を得た。 [極性補正の例](../sdk/portable-dsp/README.md#verify-a-polarity-correction-before-mixing-to-mono)

極性補正の連携試験を含むdevelopのd845b78aでUbuntu CIが通過した。次は `sdk/portable-dsp/examples/standalone/wav_gain.cpp` で、左右の和と差を各々半分にした信号のRMSを返す検査を追加する。1サンプル値未満の振幅、逆極性のフルスケール4,103フレーム、無音、空範囲を含む丸め前の参照値を `artifacts/wav-mid-side-rms-reference-tcfqiyg5/reference.json` に用意した。実際の外部AIクライアントとの接続は未検証。正式リリースは保留。 [極性補正のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47295196022/job/144912913192)

## WAVの左右チャンネルを比較する

developの6803721bから、WAV検査に `--include-stereo-similarity` を追加した。ローカルJSONとstdio MCPでは `includeStereoSimilarity` を指定する。同じフレームの左右サンプルから正規化内積を求め、測定範囲に対して1つの `stereoSimilarity` を返す。モノラル、片側無音、空範囲は `null`。DCオフセットを含むサンプル値で計算する。 [4言語ガイド](../sdk/portable-dsp/README.md#compare-the-left-and-right-channels-of-a-wav)

Windowsで独立参照WAVの結果 `1, -1, 0, null, null` と原本保持を照合した。独立CTest 2件、MCP試験、4言語の掲載例の実行と生成チェックも通過した。次はUbuntuの独立ジョブを確認し、`test_wav_gain_mcp.py` で左右の比較から明示的な極性反転、再測定、モノラル化につなぐ。外部AIクライアントは未検証。正式リリースは保留。

## ゲイン処理でクリップした件数を出力WAVの端点件数と比較する

developのd373ee51から、MCPで検査・ゲイン処理・再検査とつなぐ例を4言語ガイドに追加した。入力WAVには端点のサンプルが1個、出力には3個あり、処理時にクリップしたのは2個だった。16,384のサンプルはこのゲインで正側の端点32,767にちょうど達する。Windowsの独立MCP試験と各言語の掲載例を実行し、出力PCM、件数と原本の保持を照合した。 [ゲイン処理前後の検査](../sdk/portable-dsp/README.md#inspect-before-and-after-applying-gain)

連携試験を含むdevelopのff87d287でUbuntu CIが通過した。次は `sdk/portable-dsp/examples/standalone/wav_gain.cpp` に、左右の同時刻のサンプルを比較する検査を追加する。正規化内積の参照値として、同一波形・逆極性・内積がゼロの組み合わせ・片側無音・空範囲を `artifacts/wav-stereo-similarity-reference-03yu1ryl/reference.json` に用意した。片側無音と空範囲では比を計算できないため、参照値は `null` とした。外部AIクライアントは未検証。正式リリースは保留。 [連携試験のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47291002192/job/144899122343)

## WAVでPCM16の端点に達したサンプルを数える

developの61f24589から、WAV検査に `--include-pcm16-limits` を追加した。ローカルJSONとstdio MCPでは `includePcm16Limits` を指定すると、各チャンネルの `pcm16Limits` に−32,768と32,767の件数が入る。件数は選択範囲単位で、ピークのウィンドウとは別に集計する。 [4言語ガイド](../sdk/portable-dsp/README.md#count-pcm16-limit-samples-in-a-wav)

Windowsで参照WAVの全4,103フレーム、4,094からの9フレーム、空範囲の件数と入力保持を照合した。独立CTest 2件、MCP試験、4言語のJSON例の実行と生成チェックも通過した。次はUbuntu CIを確認し、`test_wav_gain_mcp.py` にゲイン処理前後の検査を追加して、端点にある件数と実際にクリップした件数の違いを示す。外部AIクライアントは未検証。正式リリースは保留。

## 極性反転からモノラル化へつなぐ

developの8c5f0d2cから、左右が同じ3フレームをMCPで右だけ反転してモノラル化する試験を追加した。WindowsでPCMが `[0, -1, 0]`、ピークが `1/32768` になり、入力WAVが保持された。上限に達したフレームでは左右の平均−0.5が−1に丸められる。4言語ガイドに処理順と数値例を追加し、生成チェックが通過した。  [処理例](../sdk/portable-dsp/README.md#check-cancellation-after-a-polarity-inversion)

連携試験を含む33c14294のUbuntu CIが通過した。次は `sdk/portable-dsp/examples/standalone/wav_gain.cpp` のWAV検査で、選択範囲内の正負のPCM16端点をチャンネル別に数える。過去にクリッピングされたかどうかは端点の数から判定できないため、処理時のクリッピング報告と区別する。全4,103フレーム、4,094からの9フレーム、空の範囲について期待値を `artifacts/wav-pcm16-limits-reference-m39z52eb/reference.json` に準備した。外部AIクライアントとの検証は未実施。正式リリースは保留。 [連携試験のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47286721622/job/144885049691)

## ローカルJSONとMCPでWAVの極性を反転する

developのd8692fe2から、ローカルJSONの `describe_polarity` / `invertPolarity` とstdio MCPの `portable_dsp_wav_invert_polarity` を追加した。チャンネル指定を公開し、別名WAVと飽和数を返す。Windowsの独立CTest 2件とMCP試験が通過した。4言語ガイドからJSON例を抽出して実行し、右チャンネルだけが反転し、飽和数が1になることを照合した。ネイティブ変更のUbuntu CIは通過した。 [4言語ガイド](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav) · [ネイティブ変更のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47285682626/job/144881692759)

次はアダプター変更のUbuntu CIを確認し、`test_wav_gain_mcp.py` で片側の極性反転からモノラル化につなぎ、同じ波形の打ち消しとPCM16の上限を検証する。外部AIクライアントとの接続は未検証。正式リリースは保留。

## 独立CLIでWAVの極性を反転する

developの7ced3a55から、`--invert-polarity` と `--describe-polarity` を追加した。モノラルまたはステレオの全チャンネル、またはステレオの片側を指定し、PCM16の符号を反転したWAVを新規作成する。−32,768を反転した値は正側の上限32,767に収め、飽和した件数を返す。 [4言語ガイド](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

Windowsで左・右・両方を反転した4,103フレームが独立した参照PCMと一致し、飽和数は順に821・821・1,642だった。モノラル、空入力と上書き拒否を含む独立CTest 2件、既存MCP試験、4言語のガイド生成が通過した。次はUbuntuで確認し、`--describe-polarity` をローカルJSONとMCPに接続する。正式リリースは保留。

## MCPで無音追加後に元の音声を取り出す

developの2c46aa2cから、無音追加で返ったファイル名とフレーム情報を切り出しへ渡す実行例を4言語のガイドに追加した。Windowsで全言語の例を実行し、元のPCMと音声形式が一致した。独立MCP試験では、無音追加後の7フレームのうち、開始フレーム2から元の4フレームが返ることを確認した。 [無音追加と切り出しの実行例](../sdk/portable-dsp/README.md#recover-the-original-frames-after-adding-silence)

187165a1のUbuntu CIでも、無音追加から切り出しまでの独立MCP試験が通過した。再試験は `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`。実際のAIクライアントとの接続は未検証。正式リリースは保留。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47284807292/job/144878797329)

次は `sdk/portable-dsp/examples/standalone/wav_gain.cpp` にPCM16の極性反転を追加する。左・右・両方を反転した4,103フレームの参照PCMと、負の最大振幅−32,768を反転したときの飽和数をローカルの `artifacts/wav-polarity-reference-f21fd9yh/reference.json` に記録した。

## ローカルJSONとMCPでWAVに無音を追加する

developの5f9eb8eaから、ローカルJSONの `describe_padding` と `padSilence`、MCPの `portable_dsp_wav_pad_silence` を追加した。Windowsの独立CTestとMCP試験では、前後の無音の長さ、空入力、RIFF上限、上書き拒否を確認した。追加結果の開始位置と元のフレーム数を使って元のPCMを取り出し、バイト単位で一致した。4言語のガイドに呼び出し例を追加し、配置図は引き継いだ。 [WAVへの無音追加](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

2c46aa2cのUbuntu CIでも独立CTestとMCPのstdio試験が通過した。Windowsでは4言語のJSON例を実行し、12,308フレームの参照PCMと一致した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47284416370/job/144877538426)

## 独立CLIでWAVの先頭と末尾に無音を追加する

developの0f612f51から、`--pad-silence` と `--describe-padding` を追加した。モノラル・ステレオのPCM16 WAVの前後に指定数の無音フレームを加え、元のPCMをそのままコピーする。出力のヘッダー上限を確認してから新しいWAVを作り、前後の追加数と元のフレーム数を返す。 [4言語ガイド](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

Windowsで8,201フレームを先頭7フレーム、末尾4,100フレームの無音で挟み、出力12,308フレームが参照PCM `903a4761000afbf72b544e8047d7416ca49d2c53b189e4119a7ccec823c167ec` と一致した。参照はローカルの `artifacts/wav-padding-reference-swmsc4pf/reference.json` に記録した。独立CTest 2件、既存MCP試験、4言語ガイドのコマンドが通過し、3c64d514のUbuntu CIでも `portable-dsp-standalone` が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47283029222/job/144872977689)

## ローカルJSONとMCPでPCM16 WAVを逆再生用に書き出す

developのb51f034aから、ローカルJSONの `describe_reverse` と `reverse`、MCPの `portable_dsp_wav_reverse` を追加した。Windowsでモノラル、ステレオ、0フレームのWAVを2回反転し、元のバイト列と一致することを確認した。音声フォルダー外への入出力と上書きの拒否も照合した。4言語のガイドにJSON例を追加し、フレーム反転の図を引き継いだ。 [WAVの逆再生](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

0f612f51のUbuntu CIでも独立CTestとMCPのstdio試験が通過した。Windowsでは4言語のJSON例を実行し、8,201フレームの参照PCMと一致した。実際のAIクライアントとの接続は未検証。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47282603822/job/144871574900)

## 独立CLIでPCM16 WAVを逆再生用に書き出す

developの30a598d9から、`--reverse` と `--describe-reverse` を追加した。WAVの末尾からブロック単位で読み込み、各ブロック内でもフレームを逆順にする。サンプル値、チャンネル順、サンプルレート、フレーム数を保った新しいWAVを書き出す。 [4言語ガイド](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

Windowsで8,201フレームのステレオを処理し、独立した参照PCMのSHA-256 `effc17f239e4e95c8a17753480303e0a59566de21f1bc2b6fffae01044ac49b8` と一致した。参照はローカルの `artifacts/wav-reverse-reference-k8hwg55f/reference.json` に記録した。独立CTest 2件、既存MCP試験、4言語ガイドのコマンドが通過し、8c8047e3のUbuntu CIでも `portable-dsp-standalone` が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47281968339/job/144869478126)

## ローカルJSONとMCPでPCM16 WAVを再生順につなぐ

developの9a6ed3f7から、ローカルJSONの `describe_concatenation` と `concatenate`、MCPの `portable_dsp_wav_concatenate` を追加した。Windowsの独立CTestとMCPのstdio試験で、切り出し結果の受け渡し、両方の入力順、境界のフレーム数と空入力を照合した。4言語のガイドにJSON例を追加し、コマンドライン版のフレーム図を引き継いだ。 [WAVの連結](../sdk/portable-dsp/README.md#append-one-wav-after-another)

30a598d9のUbuntu CIでも独立CTestとMCPのstdio試験が通過した。Windowsでは4言語のJSON例をそのまま実行し、4,103フレームの参照PCMと一致した。実際のAIクライアントとの接続は未検証。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47281558455/job/144868152828)

## 独立CLIでPCM16 WAVを再生順につなぐ

developのc039d600から、`--concatenate` と `--describe-concatenation` を追加した。同じサンプルレートとチャンネル数のWAVを指定順に連結し、新しいWAVに書き出す。両方の素材のPCMをそのままコピーし、つなぎ目の位置は結果に含まれる1本目のフレーム数で特定できる。 [4言語ガイド](../sdk/portable-dsp/README.md#append-one-wav-after-another)

Windowsで4,097フレームと6フレームをつなぎ、出力4,103フレームを参照PCM `b769647e02fa4116cda37034df15472fea11d3feb4769a7f80ccc82361672cbb` と照合した。独立CTest 2件、既存MCP試験、4言語ガイドのコマンドが通過した。参照はローカルの `artifacts/wav-concat-reference-j8w_94tu/reference.json` に記録した。8e437fc3のUbuntu CIでも `portable-dsp-standalone` が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47280566756/job/144864865893)

## MCPでステレオWAVを左右に分けて再結合する

developの7e06c87bから、ステレオを左右に分け、結果のチャンネル名とファイル名から結合の入力を組み立てる手順を4言語のガイドに追加した。Windowsで各ガイドを実行し、PCMと音声の形式が一致することを確認した。独立MCP試験では、入力順を交換すると左右が入れ替わることも確認した。 [再現手順](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

c039d600のUbuntu CIでも独立MCP試験が通過した。再試験は `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`。実際のAIクライアントとの接続は未検証。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47280167336/job/144863541310)

## ローカルJSONとMCPでモノラルWAV 2本をステレオに組み立てる

developのd33374d0から、ローカルJSONの `describe_stereo_join` と `joinStereo`、MCPの `portable_dsp_wav_join_stereo` を追加した。Windowsの独立CTestとMCPのstdio試験では、どちらの入力も指定した音声フォルダー内に収まること、不一致と上書きを拒否することを確認した。左右を取り出して再結合すると元のステレオPCMと一致した。4言語のガイドに呼び出し例を追加し、左右配置の図を引き継いだ。 [ステレオの組み立て](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

f946352bのUbuntu CIで独立CTestとMCPのstdio試験が通過した。Windowsでは4言語のJSON例を直接実行した。別途ローカルJSONでも4,103フレームを左右に分けて再結合し、参照PCMと一致した。結果は `artifacts/wav-stereo-join-reference-oc47vdrm/round-trip-qbbqdmqx/report.json` に記録した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47279567967/job/144861562380)

## 独立CLIでモノラルWAV 2本をステレオに組み立てる

developの245a1b80から、`--join-stereo` と `--describe-stereo-join` を追加した。同じサンプルレートとフレーム数のモノラルPCM16 WAV 2本を受け取り、1本目を左、2本目を右に配置して新規ファイルに書き出す。 [4言語ガイド](../sdk/portable-dsp/README.md#join-two-mono-wav-files-as-stereo)

Windowsで4,103フレームの参照PCM `b769647e02fa4116cda37034df15472fea11d3feb4769a7f80ccc82361672cbb` と一致した。サンプルレートと長さの不一致、RIFFヘッダー上限、上書きの拒否も照合した。独立CTest 2件、既存MCP試験、4言語ガイド生成が通過し、d33374d0のUbuntu CIでも `portable-dsp-standalone` が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47279204269/job/144860367378)

## ローカルJSONとMCPでステレオWAVの片側を取り出す

developの9ce5bdb1から、ローカルJSONの `describe_channel_selection` と `selectChannel`、MCPの `portable_dsp_wav_select_channel` を追加した。Windowsの独立CTestとMCPのstdio試験で、左右の出力PCM、選択チャンネル、実測ピークと無効な選択の拒否を確認した。既存の左右のサンプル図を4言語のガイドに引き継ぎ、JSONの実行例を追加した。 [片側チャンネルの書き出し](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

e2940919のUbuntu CIで独立CTestとMCPのstdio試験が通過した。Windowsでは4言語のガイドに載せたJSONを直接実行し、参照PCMと一致した。実際のAIクライアントとの接続は未検証。正式リリースは保留。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47278283334/job/144857301509)

次の作業に向けて、左右のモノラルをサンプルごとに交互に並べ、元のステレオPCMと一致する4,103フレームの参照を用意した。サンプルレートまたは長さが異なる入力も `artifacts/wav-stereo-join-reference-oc47vdrm/` に用意した。次は `sdk/portable-dsp/examples/standalone/wav_gain.cpp` にステレオの組み立てを追加し、`reference.json` のPCMのSHA-256と照合する。

## 独立CLIでステレオWAVの片側を取り出す

developの39c26a52から、`--select-channel` と `--describe-channel-selection` を追加した。左右いずれかのPCM16を1チャンネルのWAVへコピーし、選択したチャンネルと出力の実測ピークを返す。 [4言語ガイド](../sdk/portable-dsp/README.md#export-one-channel-of-a-stereo-wav)

Windowsで左右4,103フレームの出力PCMを独立した参照データとバイト単位で照合した。独立CTest 2件、既存MCP試験、4言語ガイド生成が通過した。9ce5bdb1のUbuntu CIでも `portable-dsp-standalone` が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47277957826/job/144856239489)

## MCPでトリム後にフェードをかけて元の位置を記録する

developの20358b32から、トリムの出力をフェードに渡し、元の開始フレーム番号をクライアントに記録する例を4言語のガイドに追加した。Windowsで各ガイドのコードを実行し、元のフレーム2〜6に対応する5フレームの出力PCMを照合した。独立MCP試験ではトリム後の長さに収まらないフェードを拒否することも確認した。 [連続処理の再現手順](../sdk/portable-dsp/README.md#fade-a-trimmed-clip-and-keep-its-source-position)

594079b4のUbuntu CIでも連続処理の独立MCP試験が通過した。ローカルJSONによる別の照合結果は `artifacts/trim-fade-reference-z_jw0ngg/report.json` に記録した。再試験は `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`。実際のAIクライアントとの接続は未検証。正式リリースは保留。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47277316857/job/144854116456)

次の作業に向けて、ステレオ4,103フレームから左右それぞれのサンプルを取り出した参照PCMを用意した。`artifacts/wav-channel-reference-2dk1_0mj/reference.json` に両方のSHA-256と処理境界の値を記録した。次は `sdk/portable-dsp/examples/standalone/wav_gain.cpp` に、指定チャンネルをモノラルWAVへコピーする処理を追加する。

## ローカルJSONとMCPでWAVの先頭と末尾を切り詰める

developの89659873から、ローカルJSONの `describe_trim` と `trim`、MCPの `portable_dsp_wav_trim` を追加した。出力ファイル名、元のWAVでの開始フレーム番号、元と出力のフレーム数を返す。Windowsで参照PCMとの一致と上書き拒否を確認した。独立MCP試験では0フレームのWAVを解析に渡し、両チャンネルのピークとRMSが0になることを確認した。従来のトリム図は同じしきい値と範囲判定を示すため、4言語のガイドに引き続き掲載した。 [WAVのトリム](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

20358b32のUbuntu CIでも独立CTestとMCPのstdio試験が通過した。Windowsでは4言語のガイドに載せたJSONを直接実行し、参照PCMとの一致を確認した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47276885711/job/144852689992)

## 独立CLIでWAVの先頭と末尾を切り詰める

developの9aaabb51から、`--trim` と `--describe-trim` を追加した。いずれかのチャンネルがしきい値を超える最初・最後のフレームを探し、その間のPCMを新しいWAVへそのままコピーする。全フレームがしきい値以下なら0フレームのWAVを作る。出力には元のフレーム数と、残した範囲の開始フレーム番号を返す。 [4言語ガイド](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

Windowsで8,195フレームのステレオ素材を処理し、フレーム番号4,095からの3フレームが参照PCMとバイト単位で一致した。参照データはローカルの `artifacts/wav-trim-reference-vithhg9i/reference.json` に記録した。独立CTest 2件、既存MCP試験と4言語ガイドのコマンドも通過した。27670061のUbuntu CIでも `portable-dsp-standalone` が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47276168674/job/144850331300)

## ローカルJSONとMCPでWAVのDCオフセットを補正する

developの08a3ba74から、ローカルJSONの `describe_dc_removal` と `removeDcOffset`、MCPの `portable_dsp_wav_remove_dc_offset` を追加した。補正前後の値をチャンネル順に返し、クリップ数を全チャンネルで集計する。Windowsでモノラルの補正結果、ステレオの出力PCMと残留値、クリップ数、上書き拒否を確認した。MCPの独立試験では補正後のWAVを再測定し、補正時の報告値と照合した。 [4言語ガイド](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

9aaabb51のUbuntu CIでも独立CTestとMCPのstdio試験が通過した。Windowsでは4言語のガイドにあるJSONを直接実行し、ステレオの参照PCMと一致した。再試験は `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`。実際のAIクライアントとの接続は未検証。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47275765289/job/144849008712)

## 独立CLIでWAVのDCオフセットを補正する

developの469ef105から、`--remove-dc-offset` と `--describe-dc-removal` を追加した。PCM16の各チャンネルから平均値を引き、整数に丸めて新しいWAVに書き出す。補正前後の実測オフセットとクリップ数を返す。 [4言語ガイド](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

Windowsで参照PCMとバイト単位で照合した。モノラル4フレームでは補正後の平均が0になり、ステレオ4,100フレームでは2,050サンプルがクリップし、補正後のオフセットが左約−0.125008、右0.125になった。参照データはローカルの `artifacts/dc-removal-reference-ia21389v/reference.json` に記録した。独立CTest 2件、既存MCP試験と4言語ガイドのコマンドが通過した。31e8ecfaのUbuntu CIでも `portable-dsp-standalone` が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47274918951/job/144846234130)

## ローカルJSONとMCPでWAVのDCオフセットを測る

developの0c081462から、実行ファイルが対応する場合にローカルJSONとMCPのWAV解析で `includeDcOffset` を選べるようにした。trueを渡すと各チャンネルに `dcOffsetLinear` が加わる。Windowsの独立CTestとMCPのstdio試験で、正負の測定値、空範囲の0、無効な型の拒否、通常の解析結果とピーク比較の互換性を確認した。4言語のガイドにあるJSONも実行し、フレーム番号4,094から5フレームの左右が0.175と−0.175になった。 [4言語ガイド](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

469ef105のUbuntu CIでも独立CTestとMCPのstdio試験が通過した。再試験は `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`。実際のAIクライアントとの接続は未検証。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47274473088/job/144844762140)

## 独立CLIでWAVのDCオフセットを測る

developのd630b290から、`--inspect` に任意の `--include-dc-offset` を追加した。PCM16の各チャンネルについて、波形の中心のずれを符号付き平均振幅 `dcOffsetLinear` で返す。範囲指定やピークの区間表示と併用できる。 [4言語ガイド](../sdk/portable-dsp/README.md#measure-dc-offset-in-a-wav)

Windowsで4,101フレームの参照PCMを測定し、全体の左 `5129/32808`、右 `-769/4101`、フレーム番号4,094から選んだ5フレームの左 `7/40`、右 `-7/40` と一致した。空範囲、PCM16の正負の上限と既定のJSONも照合した。参照PCMと期待値はローカルの `artifacts/dc-offset-reference-0c8z097e/reference.json` に記録した。独立CTest 2件、既存MCP試験、4言語ガイドのコマンドが通過した。d64c1385のUbuntu CIでも `portable-dsp-standalone` が通過した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47273815411/job/144842598420)

## MCPでモノラル変換したWAVのレベルを測る

developのefdbc178から、変換結果のファイル名をMCPのWAV解析に渡す例を4言語のガイドに追加した。Windowsで各言語のサンプルを実行した。最初の2フレームのピークが0.25、後ろの2フレームが無音で、ファイル全体のRMSは約0.1768だった。独立MCP試験では、解析前後でファイルのバイト列と音声フォルダー内のファイル一覧が一致した。 [再現手順](../sdk/portable-dsp/README.md#measure-the-mono-wav-after-conversion)

d630b290のUbuntu CIでも連続処理の独立MCP試験が通過した。再試験は `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`。実際のAIクライアントとの接続は未検証。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47273340438/job/144841022205)

## ローカルJSONとMCPからステレオWAVをモノラルへ変換

developのc97b2fc6から、ローカルJSONの `describe_downmix` と `downmix`、MCPの `portable_dsp_wav_downmix` を追加した。音声フォルダー内に新しいモノラルWAVを作り、入力と出力のチャンネル数、ファイル名と実測ピークを返す。Windowsの独立CTestとMCPのstdio試験で、PCM一致、スキーマ、モノラル入力の拒否と上書き拒否を確認した。 [4言語ガイド](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

2b68fdb8のUbuntu CIで独立CTestとMCPのstdio試験が通過した。Windowsでは4言語のガイドにあるJSONを直接実行して参照PCMとの一致を確認した。再試験は `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47272753160/job/144839067683)

ローカルJSONで4,101フレームのモノラル変換結果を解析に渡し、ピーク1.0とRMS約0.505が独立計算値と一致した。結果はローカルの `artifacts/downmix-reference-xs1if33m/downmix-inspect-iajnpboz/report.json` に保存した。

## 独立CLIでステレオWAVをモノラルへ変換

developのadd0f74eから、`--downmix` と `--describe-downmix` を追加した。ステレオPCM16 WAVの左右をサンプルごとに平均し、中間値を0から遠い整数に丸める。新しい1チャンネルのWAVにサンプルレートとフレーム数を引き継ぎ、実測ピークを返す。 [4言語ガイド](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

Windowsで4,101フレームの出力を独立した参照PCMのSHA-256 `e67eba3f7e22981ad2bef2686eec7bf2f0e02ce211a475699fa97325942434f7` と照合した。左右の打ち消し、正負の上限、丸め、4,096フレームの処理境界、空入力、上書き拒否を確認した。独立CTest 2件、既存MCP回帰試験と4言語ガイド生成が通過した。c97b2fc6のUbuntu CIでも `portable-dsp-standalone` が通過した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47272414558/job/144837971231)

## MCPでWAVを切り出して両端にフェードをかける

developのa60b281fから、切り出しで取得したファイル名をフェードの入力に使用するMCP実行例を4言語のガイドに追加した。Windowsで4言語すべてのコードを直接実行し、8フレームの素材から切り出した6フレームの出力が期待PCMと一致した。独立MCP試験では日本語のファイル名、元のWAVと切り出し結果の保持、切り出しの長さを超えるフェードの拒否も照合した。 [再現手順](../sdk/portable-dsp/README.md#extract-a-clip-and-fade-its-edges)

516b92c9のUbuntu CIでも独立MCP試験が通過した。再試験は `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`。実際のAIクライアントとの接続は未検証。正式リリースは保留。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47271694297/job/144835574115)

次のステレオからモノラルへの変換に向け、左右の平均を0から遠い側に丸める中間値、左右の打ち消し、正負の上限を含む4,101フレームの参照PCMを作成した。ローカルの `artifacts/downmix-reference-xs1if33m/reference.json` にPCMのSHA-256 `e67eba3f7e22981ad2bef2686eec7bf2f0e02ce211a475699fa97325942434f7` を記録した。次は `sdk/portable-dsp/examples/standalone/wav_gain.cpp` に独立CLIの変換を追加し、期待値と照合する。

## ローカルJSONとMCPからWAVにフェードをかける

developのdf1e299bから、ローカルJSONの `describe_fade` と `fade`、MCPの `portable_dsp_wav_fade` を追加した。音声フォルダー内に新しいWAVを作り、ファイル名と実測ピークを返す。Windowsの独立CTestとMCPのstdio試験で、出力PCM、無効なフレーム数、重なるフェード、既存ファイルの保持を確認した。ガイド4言語に呼び出し例を追加した。 [WAVフェード](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

06053926のUbuntu CIで独立CTestとMCPのstdio試験が通過した。Windowsでは別途、4,100フレームの素材の4,090から10フレームをローカルJSONで切り出し、返ったファイル名を使って先頭2フレームと末尾3フレームにフェードをかけた。出力10フレームすべてが期待PCMと一致した。結果はローカルの `artifacts/fade-reference-n47jb99r/extract-fade-ji057ryn/report.json` に保存した。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47270993698/job/144833266296)

## 独立CLIでWAVの先頭・末尾にフェードをかける

developのb2d96bf4から、`--fade` と `--describe-fade` を追加した。先頭・末尾の線形フェードは同じゲインを全チャンネルに適用し、フレーム数にゲイン0と1の両端を含める。0は省略、1フレームや重なる範囲は出力前に拒否する。既存のGainTimelineとGainSmootherでブロックをまたぐ状態を保持する。 [4言語ガイド](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

Windowsでステレオ4,100フレーム、先頭5フレームと末尾9フレームの出力を参照PCMのSHA-256 `c0134d25f284a0cb9c2d8f2647fd574f1da55113fe3cdf69d8bd02f940c31fc6` と照合した。独立CTest 2件、既存MCPの回帰試験、4言語ガイド生成が通過した。df1e299bのUbuntu CIでも `portable-dsp-standalone` が通過した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47270610271/job/144832032975)

## MCPでWAVを正規化して前後を比較

developのccd5cec9から、ステレオWAVを作るサンプルとMCPの2回の呼び出しを4言語のガイドに追加した。独立したWindowsのMCPクライアントで、正規化の結果に含まれるファイル名を使って比較した。最初の2フレームでは左のピークが0.5から0.25、右が1から0.5に下がり、後ろの2フレームは無音だった。全体のRMSが左右とも半分になり、比較後にファイルのバイト列が保持されることも確認した。 [再現手順](../sdk/portable-dsp/README.md#compare-levels-after-normalization)

bbe044feのUbuntu CIで独立MCP試験が通過した。Windowsでは4言語のガイドからサンプルとJSONを直接取り出し、すべて再現した。再試験は `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`。実際のAIクライアントとの接続は未検証。正式リリースは保留。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47269892291/job/144829641221)

次のWAVフェードに向け、ステレオ4,100フレームで先頭5フレームと末尾9フレームを線形に変える期待PCMを独立計算した。ローカルの `artifacts/fade-reference-n47jb99r/reference.json` にPCMのSHA-256を記録した。次は `sdk/portable-dsp/examples/standalone/wav_gain.cpp` に処理を追加し、先頭・末尾の無音と4,096フレームの処理境界をまたぐ結果を照合する。

## ローカルJSONとMCPからWAVのピークを正規化

developの2138361bから、ローカルJSONの `describe_normalization` と `normalize`、MCPの `portable_dsp_wav_normalize` を追加した。設定した音声フォルダー内で新しいWAVを作り、目標値、実測ピークとゲインを返す。Windowsの独立CTest 2件とMCPのstdio試験で、モノラル・ステレオそれぞれの期待PCMとのバイト一致、日本語ファイル名、無効な目標値、フォルダー外の出力拒否と既存ファイル保持を確認した。 [正規化の使い方](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

42c08a2dのUbuntu CIで `portable-dsp-standalone` が通過した。Windowsでは別途、4,100フレームのステレオ素材をローカルJSONで正規化し、前後33区間の比較で最大ピークが0.5から0.75になったことを確認した。比較結果はローカルの `artifacts/portable-dsp-wav-inspection-reference/normalization-comparison-ymtt5d79/comparison.json` に保存した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47269360855/job/144827882047)
## WAVのピークを指定値に正規化

developのf50ab092から、独立CLIの `--normalize` を追加した。全チャンネルの最大絶対値から共通ゲインを求め、変換後に実測したピークとクリップ数を結果JSONに含める。Windowsでピーク0.5を目標0.75にそろえた出力を独立PCMのSHA-256と照合した。正側と負側の上限、目標0、無音・空入力、不正な目標値、上書き拒否も確認した。独立CTest 2件、MCPの回帰試験、4言語ガイド生成が通過した。 [正規化の使い方](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

2138361bのUbuntu CIで、独立CLIの正規化を含む `portable-dsp-standalone` が通過した。再試験は `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47268750407)

## ローカルJSONとMCPからWAVを切り出す

developの724b506dから、起動時に指定した音声フォルダー内でPCM16の切り出しを実行できるようにした。Windowsの独立MCPクライアントで出力スキーマ、PCMのバイト一致、日本語ファイル名、入力保持と上書き拒否を確認した。ローカルJSONでは範囲外・フォルダー外の拒否も照合した。独立CTest 2件、MCP試験と4言語ガイド生成が通過した。 [切り出しの使い方](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

次は既存のピーク解析とゲイン処理を使うピーク正規化を検証する。MCPの再試験は `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`。正式リリースは保留。

0235f76dのUbuntu CIでローカルJSONとMCPの切り出し試験が通過した。次の正規化用に、元のピーク0.5から目標0.75へ調整するゲイン1.5と、期待するPCMのSHA-256を独立計算し、ローカルの `artifacts/portable-dsp-wav-inspection-reference/peak-normalization-reference.json` に保存した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47268083147)

## PCM16 WAVの指定範囲を別のファイルに切り出す

developの835ef34fから、独立CLIの `--extract` で指定フレームのPCMを新規WAVに書き出せるようにした。Windowsでフレーム4095〜4097を独立生成した参照WAVと完全バイトで照合し、サンプルのSHA-256も一致した。全範囲、終端の0フレーム、日本語ファイル名、範囲外と上書きの拒否を確認した。独立CTest 2件、既存MCPの回帰試験、4言語ガイド生成が通過した。 [切り出しの使い方](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

724b506dのUbuntu CIで、独立CLIの切り出しと既存MCPの回帰試験が通過した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47267725240)

## WAVの解析範囲全体でRMSの変化を比較

developのf4fe54dfから、比較のJSONにチャンネル別の範囲RMSを追加するオプションを、独立CLI・ローカルJSON・MCPに追加した。Windowsで5フレームのゲイン0.5の参照例を独立したPCM読込と照合し、RMS差は左約−0.158113883・右約−0.223606798だった。区間ピーク、オプション省略時の従来形式、空範囲の0、RMS情報がない解析の拒否、MCP出力スキーマも確認した。単体CTest 2件、独立MCP試験、4言語ガイド生成が通過した。 [RMS比較の使い方](../sdk/portable-dsp/README.md#include-the-change-in-rms-for-the-selected-range)

次は既存の範囲読込を使ってPCM16 WAVの指定区間を別ファイルに書き出し、元のサンプルとバイト単位で照合する。MCP比較の再試験は `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`。正式リリースは保留。

c5a40ee4のUbuntu CIで独立サンプルとMCPのRMS比較試験が通過した。次の切り出し用に、フレーム4095〜4097のPCMを独立に抽出した参照WAVとSHA-256をローカルの `artifacts/portable-dsp-wav-inspection-reference` に用意した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47267074269)

## ローカルJSONとMCPから2つのWAVを直接比較

developのb7394bcaから、指定フォルダー内のWAVを2つ渡すと区間ピークの差を返す、読み取り専用の操作を追加した。WindowsでローカルJSONと独立MCPクライアントを使い、正負の差分、MCP出力スキーマとの一致、ファイルが変更・追加されないこと、フォルダー外の参照と異なるサンプルレートの拒否を照合した。独立CTest 2件・MCP試験・4言語のガイド生成が通過した。 [直接比較の使い方](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

d8ea1c50のUbuntu CIで、ローカルJSONの直接比較と独立MCP試験を含むPortable DSPの試験が通過した。次のRMS比較用に、入力PCMの5フレームから計算した値をローカルの `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200/rms-reference.json` に保存した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47266421503)

## WAV加工前後の区間ピーク差をJSONで取得

developの6b85e77dから、同じ区間の加工前・加工後ピークと「加工後−加工前」の差を、独立サンプルからJSONで出力できるようにした。Windowsで参照PCMと照合し、最初の区間が左−0.25・右−0.5、無音が左右0、入力を逆にすると符号が反転することを確認した。入力の保持、既存結果の上書き拒否、不一致の拒否、従来のSVG出力も確認した。独立CTest 2件、MCP回帰、4言語のガイド生成が通過した。 [数値比較の使い方](../sdk/portable-dsp/README.md#export-the-peak-differences-as-json)

b7394bcaのUbuntu CIで独立サンプルとMCP試験が通過した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47265999624)

## WAV加工前後のピークを同じ時間軸で比較

developの5e909c15から、波形表示の独立サンプルで2つの解析JSONを比較できるようにした。Windowsで0.5倍のゲインを適用したPCMと、同じフレーム座標で高さが半分になるSVGを照合した。サンプルレート、チャンネル数、解析の開始フレーム・長さ、区間幅が違う場合の拒否、従来の単一表示も確認した。Chromeで比較図を表示し、単体CTest 2件、MCPの回帰試験、4言語のガイド生成が通過した。 [比較図と使い方](../sdk/portable-dsp/README.md#compare-original-and-processed-waveforms)

次は同じ区間のピークの増減を、外部プログラムから使えるJSONで返す。再試験は `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`。外部AIアプリやリモート接続は未検証。正式リリースは保留。

824885fcのUbuntu CIで、比較図を再生成する試験を含む独立サンプルとMCP試験が通過した。次の数値比較用に、WAVのPCMから「加工後−加工前」の区間ピーク差を計算し、ローカルの `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200/delta-reference.json` に保存した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47264606338)

## WAVの区間ピークをSVGで表示

developのcba34c23から、区間ピークの解析JSONを読み、時間軸に沿ってチャンネル別の棒を描く独立Pythonサンプルを追加した。Windowsで5フレームの参照WAVを2・2・1フレームに分け、図の幅が200・200・100、棒の高さが左右のピークに対応することを確認した。Chromeで表示を確認し、同じ図を再生成できること、空・不正入力と上書き拒否も検査した。独立CTest 2件、MCPの回帰試験、4言語ガイドの生成が通過した。 [波形例と使い方](../sdk/portable-dsp/README.md#draw-the-waveform-preview)

次は加工前後を同じ時間軸で比較する独立例を追加する。再試験は `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`。外部AIアプリやリモート接続は未検証。正式リリースは保留。

014be7beのUbuntu CIで、図を再生成する試験を含む独立サンプルとMCP試験が通過した。次の比較例に向け、ローカルの `artifacts/portable-dsp-wav-inspection-reference/gain-comparison-1796356967783688200` に加工前後の解析JSONとSVGを用意した。独立したPCM読込で、ゲイン0.5適用後の5フレームがすべて元の振幅の半分になることを確認した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47263603136)

## WAVの波形プレビュー向けに区間ピークを取得

developのbc90e027から、WAV解析に区間のフレーム数を指定すると、区間の開始位置・実フレーム数・チャンネル別ピークを返すようにした。Windowsでフレーム4095〜4099の独立した参照結果を照合し、2・2・1フレームの出力、読込ブロックをまたぐ区間、空範囲、無効な区間長、4096区間の上限を確認した。独立サンプルのCTest 2件、MCP経由の数値と上限エラー、4言語ガイドの生成が通過した。 [区間ピークの使い方](../sdk/portable-dsp/README.md#get-peaks-for-a-waveform-preview)

次は返された区間の位置とピークから波形を描く独立サンプルを作る。MCPの再試験は `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`。外部AIアプリやリモート接続は未検証。正式リリースは保留。

acdfd449のUbuntu CIで、独立サンプルとMCPの区間ピーク試験が通過した。次の描画用に、幅500で2・2・1フレームを200・200・100に割り当てた参照データをローカルの `artifacts/portable-dsp-wav-inspection-reference/preview-layout-reference.json` に用意した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47261930615)

## WAVの指定フレームだけを解析

developのa2e67643から、開始フレームとフレーム数の指定をCLI・ローカルJSON・MCPで受け付けるようにした。Windowsで4,100フレームのうちフレーム4095から3フレームを測定し、ピークは左0.5・右1.0、RMSは左約0.408248290463863・右約0.577350269189626という独立した参照値と一致した。終端の0フレーム指定、範囲外の拒否、従来の全体測定、既存のゲイン処理も検証した。単体試験2件、独立MCP試験、4言語ガイド生成が通過した。 [範囲指定の使い方](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

次はこの範囲読込を使い、波形プレビュー用に区間ごとのピークを取得する。再試験は `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` と `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`。外部AIアプリやリモート接続は未検証。正式リリースは保留。

cb7749a6のUbuntu CIで独立サンプルとMCPの範囲指定試験が通過した。次の波形プレビュー用に、4095から5フレームを2フレームずつ区切ったピークの期待値をローカルの `artifacts/portable-dsp-wav-inspection-reference/envelope-reference.json` に用意した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47259809478)

## WAVの解析・ゲイン結果にMCPの出力スキーマを追加

developのa3a4695fから、MCPのツール一覧に解析とゲインの成功結果のスキーマを追加した。Windowsの独立クライアントで実際の応答を照合し、範囲外の解析値と構造が不正なゲイン結果をスキーマが拒否することも確認した。次は既存の全フレーム測定に加え、指定フレーム範囲を測定できるようにする。

3d72429dのUbuntu CIで、単体実行とMCPの出力スキーマ試験が通過した。次の範囲指定の照合用データは、ローカルの `artifacts/portable-dsp-wav-inspection-reference` に用意した。フレーム4095から3フレームのRMSは、左約0.408248290463863、右約0.577350269189626。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47258844690)

## PCM16 WAVのピークとRMSをCLI・MCPで取得

developのd40854ddから、既存のPCM16 RIFF読込を使う読み取り専用の解析を追加した。CLIの `--inspect`、ローカルJSONの `inspect`、MCPの `portable_dsp_wav_inspect` が同じ結果形式を返す。Windowsで48 kHz・ステレオ4フレームの参照値と照合し、ピークは左0.5・右1.0、RMSは左約0.3535533905932738・右0.5と一致した。単体試験2件と独立MCP試験では、4,100フレームのブロック境界、モノラル、0フレーム、破損入力、入力のバイト保持、既存ゲイン処理も確認した。4言語のガイドを更新した。 [WAVの解析手順](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

Ubuntu CIで独立サンプルとMCP試験が通過した。MCPの再試験は `python -B sdk/portable-dsp/examples/standalone/test_wav_gain_mcp.py <WAV executable>`。外部AIアプリとリモート通信は検証待ち。正式リリースは保留。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47258511632)

## ローカルMCPからPortable DSPのWAV処理を呼ぶ

developの6cae72d7から、独立したMCPアダプターでWAVゲインを公開した。MCP Python SDK 1.30.0（MIT）を別環境に固定し、既存のローカルツールの入力スキーマ、処理、エラーを再利用した。Windows Python 3.12の独立JSON-RPCクライアントで2025-11-25の初期化、ツール発見、日本語ファイル名、出力PCM、構造化結果、上書き・フォルダー外参照・無効ゲインの拒否を確認した。通常の独立サンプル2件と4言語のガイドも確認した。 [接続手順](../sdk/portable-dsp/README.md#connect-a-local-mcp-client) · [公式MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v1.30.0)

12f82099のUbuntu CIでMCPの独立試験と単体C++・WAV試験が通過した。CLAPのUbuntu試験とWindowsの独立バリデーターも通過した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47257646696)

次は読み取り専用のPCM16 WAV解析を追加し、チャンネル別ピークとRMSを独立した入力例で照合する。MCPの再試験は `python -B examples/standalone/test_wav_gain_mcp.py <WAV executable>`。外部AIアプリへの接続、リモート通信、実DAWでのCLAP再読込は検証待ち。正式リリースは保留。

解析用に、48 kHzのステレオ4フレームをローカルの `artifacts/portable-dsp-wav-inspection-reference` に作成した。PCM16を32768で割った線形振幅で、ピークの期待値は左0.5・右1.0、RMSは左0.3535533905932738・右0.5。

## ローカルの外部ツールにWAV処理を公開

developの25a9169cから、UTF-8のJSONで機能照会とWAV処理を呼べるローカルアダプターを追加した。機能照会ではネイティブ実行ファイルの対応形式とゲイン範囲から入力スキーマを返す。実行時は起動時に指定した音声フォルダーのファイル名を受け取り、生成したWAVの名前と処理結果、またはエラーコードを返す。WindowsのPython 3.12で独立サンプルのCTest 2件が通過し、日本語ファイル名、PCM、絶対・親パス、デバイス名、入力の欠落、上書き拒否を照合した。4言語の生成も確認した。 [ローカルJSONツール](../sdk/portable-dsp/README.md#use-the-local-json-tool)

45bb6b4aのUbuntu CIで、Portable DSPのコア4件と独立サンプル2件が通過した。Ubuntuでは音声フォルダー外のWAVを指すシンボリックリンクの拒否も確認した。CLAPのUbuntuテストとWindowsの独立検証も通過した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47256689281)

次はこの入出力を任意のMCP標準入出力アダプターにつなぎ、独立クライアントから機能の発見・実行・エラーを照合する。回帰検証は `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain`。RESTと実DAWでのCLAP再読込は検証待ち。正式リリースは保留。

## 外部PythonプロセスからPortable DSPのWAV処理を呼ぶ

developの4e58a6eeから、別プロセスでWAVツールを起動するPython標準ライブラリのサンプルと、`--json-errors` によるエラー形式の版・コードを追加した。Windowsでインストール済みライブラリを使うCTest 2件が通過し、機能照会、PCM・結果JSON、無効ゲイン、入力がない場合、破損WAV、未対応形式、出力先の上書き拒否、実行ファイルがない場合を照合した。4言語の生成確認も実施した。 [外部Pythonクライアント](../sdk/portable-dsp/README.md#call-the-wav-tool-from-python)

e6c30acdのUbuntu CIで、コア4件と外部Pythonクライアントを含む独立サンプル2件が通過した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47255804945/job/144782678416)

次は `sdk/portable-dsp/examples/standalone/wav_gain_client.py` を境界に、ローカルの外部ツールから機能の照会と実行を試す。既存経路の再試験は `ctest --test-dir <standalone example build> -R portable_dsp_wav_gain` で実行する。実DAWのCLAPプロジェクト再読込は引き続き独立環境待ち。正式リリースは保留。

## Portable DSPのWAV処理とパラメーターを取得

developのf9f2f4f2から、`portable_dsp_wav_gain --describe` で操作名、定義と結果の版、対応音声形式、チャンネル数、ゲインの単位・数値表現・範囲を取得できる。Windowsでコア4件と独立サンプル2件が通過し、定義に載せた上下限で実際の出力サンプルを照合した。次は外部の呼び出し側から、定義の取得、実行、構造化したエラーの受け渡しを通して検証する。 [使い方](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

6baf5a7eのUbuntu CIでもコア4件と独立サンプル2件が通過した。ビルドログに出たファイルクローズ関数の属性に関するGCC警告には、クローズ処理をラムダに包む修正を追加した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47254961970)

## Portable DSPでWAVを加工する独立CLI

developのe64b6392から、インストール済みPortable DSPを使う単体サンプルに `portable_dsp_wav_gain` を追加した。16ビット整数PCMのモノラル・ステレオWAVを読み、線形ゲインを適用して別のWAVと結果JSONを出力する。WindowsのClang 23.1.6でコア4件、インストール後の独立サンプル2件のCTestが通過した。Python標準ライブラリでステレオ4,100フレーム、JSON、モノラルのクリッピング、奇数長の補助チャンク、日本語ファイル名、切り詰められた入力と上書き拒否を照合した。ガイド4言語の生成も確認した。 [WAV加工の使い方](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

f9f2f4f2のCIではUbuntuの独立サンプルとCLAP、WindowsのCLAP検証が通過した。MCP・REST、WAV以外の変換、実DAWでのCLAP再読込は今後の工程。正式リリースは保留。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47254671339)

## CLAPの状態復元と処理中のオートメーションを検証

developの643cc847から、CLAPのテストホストでオーディオスレッドをイベント取得時に止め、メインスレッドで現在値と同じゲイン0.5を復元した。再開したブロックではオートメーションのゲイン0が適用され、次のブロックは復元された0.5で処理された。Windowsでテストホストと独立 `clap-validator` 0.4.1のCTestが通過した。ガイド4言語の生成も確認した。 [CLAPゲインの保存と復元](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

developの244f418eを対象にしたCIでは、UbuntuのCLAPと単体実行、WindowsのCLAPホストと独立バリデーターが通過した。ローカルでは、復元時に改訂番号を更新しない対照版をテストが拒否することも確認した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47252970247)

実DAWでは、検証専用のREAPER 7.86が起動時の既存VST3走査でタイムアウトし、プロジェクト試験に到達しなかった。次は既存プラグインの影響がない独立環境で、CLAPゲインの保存、再読込、PCM一致を確認する。試験の準備ファイルはローカルの `artifacts/reaper-786-test` にある。正式リリースは保留。

## 独立CLAP検証をWindows CIに追加

developの4b06c25bから、公式 `clap-validator` 0.4.1を使う任意のCTestを追加した。Windowsでは配布ZIPのSHA-256を照合し、ゲインエフェクトの全44項目を実行した。32件が通過、12件が対象外、失敗と警告は0件。状態のバイト一致、短いストリーム入出力、サンプル位置付きのオートメーションを含む。手順を4言語で記載し、Windows CIが同じ配布物を照合して再実行するようにした。実DAWでのプロジェクト再読込は未検証で、正式リリースは保留。 [独立CLAP検証手順](../sdk/portable-dsp/README.md#run-independent-clap-validation)

developの3642f390を対象にしたGitHub Actions実行47247740907では、Windowsの独立CLAP検証、UbuntuのCLAPテスト、CLAPに依存しないUbuntuの単体テストが通過した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47247740907)

## CLAPゲインの状態を保存して別インスタンスで復元

developの5cc6de7fから、任意CLAPゲインエフェクトは `clap.state` で現在のゲインを保存・復元する。識別子と版を含む12バイトのレコードを使い、短い読み書きを繰り返すストリームに対応した。Windowsのテストホストでゲイン0.5の保存バイト、別インスタンスの読込と出音、ホストへの値更新通知を照合した。途中の読込エラー、書き込みエラー、版違い、非有限値、余分な末尾バイトも検査した。無効な読込でゲインは変わらない。4言語ガイドを更新した。実DAWでのプロジェクト再読込は未検証で、正式リリースは保留。 [CLAPゲインの保存と復元](../sdk/portable-dsp/README.md#save-and-restore-the-clap-gain)

GitHub Actions実行47246977958のUbuntuジョブで、状態の保存・復元を含むCLAPテストと、CLAPを使わない単体テストが通過した。対象はdevelopのb5ae1246。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47246977958)

## Portable DSPの任意CLAPゲインエフェクトを試作

developの8b9a40aeから、インストール済みPortable DSPと公式CLAP 1.2.7だけを使う別CMakeプロジェクトを追加した。ステレオFloat32のGainパラメーターをフレーム単位で適用し、同じフレームでは最後の値を採用する。Windowsで実際の `.clap` モジュールをテストホストがロードし、別出力、インプレース、無効イベントの拒否、パラメーターの反映を確認した。CLAPヘッダーの固定コミットは29ffcc273be7c7c651f6c9953b99e69700e2387a。Ubuntu向けの独立CIと4言語ガイドを追加した。実DAWでの検証、状態保存、専用画面は後続工程で、正式リリースは保留。 [CLAPサンプル](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

developのd46dd54dを対象にしたGitHub Actions実行47246172335では、UbuntuのCLAPジョブでモジュールのロードと音声処理が通過した。CLAPを使わない単体ジョブも成功した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47246172335)

## Portable DSPで別々の入力・出力バッファーを扱う

developのceb25228から、`GainSmoother` と `Delay` のチャンネル別処理に別出力のオーバーロードを追加した。独立した入力サンプルを維持し、同じチャンネルでの完全一致だけをインプレースとして許容する。部分重複、別チャンネルの入出力重複、出力同士の重複は処理前に拒否する。Windowsで、インプレースと別出力のサンプル一致、別出力とインプレースを混ぜたブロック、拒否後の再試行と遅延履歴を確認した。ライブラリの4テストとインストール済みライブラリを使う独立アプリが通過。ガイドを4言語で更新した。実プラグインホストと実時間性能は未検証で、正式リリースは保留。 [別出力の契約](../sdk/portable-dsp/README.md#write-to-separate-output-buffers)

developの12eb78daを対象にしたGitHub Actions実行47245174093では、Ubuntuの単体ビルド、テスト、インストールと独立アプリの実行が通過した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47245174093)

## Portable DSPでチャンネル別の音声バッファーを処理

developの2b5abe32から、`GainSmoother` と `Delay` は `process_planar` でチャンネルごとのFloat32配列を直接処理する。ゲイン変化と遅延の出力は、従来のインターリーブ処理とサンプル単位で一致した。途中でバッファー形式を切り替えても処理状態は維持される。nullチャンネル、範囲外のイベント、ディレイのチャンネル数不一致を拒否した後も音声と処理状態は維持された。Windowsでライブラリの4テストとインストール済みライブラリを使う独立C++アプリが通過した。前回のGitHub Actions実行47243500937ではUbuntu上の単体Portable DSPジョブが成功した。実プラグインホストと実時間性能は未検証で、正式リリースは保留。 [チャンネル別バッファーの使い方](../sdk/portable-dsp/README.md#process-separate-channel-buffers)

developのa63e504aを対象にしたGitHub Actions実行47244326725では、Ubuntu上で単体ビルド、テスト、インストールと独立アプリの実行が通過した。 [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47244326725)

## Portable DSPでシーク直後のゲインを復元

developの8bef4aa9から、`GainTimeline::restore_before` で、再生を再開するフレームの直前のスムーサー状態を復元できる。音声の再処理は不要で、それ以前の予定点だけを処理する。シーク先と同じ位置のイベントは通常のブロック処理に残る。Windowsで、14フレームの各位置から再開した出力が連続再生と一致した。ランプの途中、再指定の境界、64ビット上限、初期ゲインの不正値も検査した。ライブラリの3テスト、インストール済みライブラリを使う独立アプリ、4言語ガイドの生成チェックが通過。実プラグインホストでの動作と実時間性能は未検証で、正式リリースは保留。 [シーク後のゲイン](../sdk/portable-dsp/README.md#restore-gain-after-a-seek)

## Portable DSPでゲインの予定を音声ブロックに割り当てる

developのe58d0fffから、`GainTimeline` はホストの絶対フレームで登録した変更点を、ブロック相対の `GainRampEvent` に割り当てる。境界上の点は次のブロックでオフセット0になり、出力容量が不足すると必要な件数だけを返す。同じブロックを再試行してもイベントは消費されない。Windowsで、2の53乗を超えるフレーム位置、64ビット上限、同じ範囲の一括と分割の出力一致を検証した。ライブラリの3テスト、インストール済みライブラリを使う独立C++アプリ、4言語ガイドの生成チェックが通過。シーク後のスムーサー状態復元と実プラグインホストへの接続は後続工程。正式リリースは保留。 [予定したゲイン変更の使い方](../sdk/portable-dsp/README.md#map-scheduled-gain-to-audio-blocks)

## Portable DSPでブロックをまたぐゲインのランプを処理

developのc87343edから、`GainSmoother` はイベントのフレームから指定フレーム数で線形振幅のゲインを目標値まで変化させる。ブロック境界をまたいで状態を保持し、途中で目標値が変わると直前に適用したゲインから再開する。固定値を指定できるリセットも追加した。Windowsで、一括処理と分割処理の一致、割り込み、空ブロック、リセット、不正なイベントを含む呼び出しの状態保持を照合した。ライブラリの2テストとインストール済みライブラリを使う独立C++アプリのテストが通過した。4言語ガイドに例と図を追加した。プラグインホストでの接続と実時間性能は未検証。正式リリースは保留。 [ゲインのランプ](../sdk/portable-dsp/README.md#ramp-gain-across-block-boundaries)

## Portable DSPでフレーム単位のゲイン変更を処理

developの3bf6e7b2から、`process_gain_events` がブロック内の指定フレームから全チャンネルのゲインを切り替える。境界のイベントは次のブロックのオフセット0に置く。ステレオ入力を一括処理した結果が、分割処理と次ブロックに引き継ぐゲインの両方で一致した。範囲外・重複・順序違反・非有限値を含むイベントは、音声とゲインの状態を書き換える前に拒否した。Windowsでライブラリの2テストとインストール済みライブラリを使う独立アプリが通過し、使い方と図を4言語で更新した。次は、ホスト側からブロック境界にゲインの変化を渡す実装と、スムージングの契約をそれぞれ検証する。正式リリースは保留。 [イベントAPI](../sdk/portable-dsp/README.md#change-gain-at-a-frame-within-a-block)

## Portable DSPの単体C++に固定長ディレイを追加

developのcf4b999aから、`ProcessSpec` でサンプルレート、最大ブロック長、チャンネル数を渡し、`Delay` で整数フレームの遅延を処理できる。準備時に履歴のメモリを確保し、処理中は割り当てない。入力を一括で処理した場合と3ブロックに分けた場合で、ステレオ出力と遅延の末尾が一致した。不正な準備や処理で履歴が維持され、リセット後に無音から始まることも照合した。Windowsで単体ライブラリの2テストと、インストール済みライブラリを使う独立C++アプリのテストが通過した。4言語ガイドに処理図とAPIの使い方を追加した。プラグインホストでの動作と実時間性能は未検証で、正式リリースは保留。 [ブロックをまたぐ遅延の使い方](../sdk/portable-dsp/README.md#delay-a-stream-across-blocks)

## Portable DSPの単体C++実行を開始

developの90b1b967から、Portable DSPをOSTF SDKの独立コンポーネントとする方針を開発計画に追加した。`sdk/portable-dsp` だけをコピーし、WindowsのClang 23.1.6とCMakeでビルド、単体試験、インストールを実行した。別ディレクトリのC++アプリがインストール済みターゲットを読み、ステレオ2フレームの出力が `0.25, -0.25, 0.5, -0.5` と一致した。4言語ガイドとMIT通知を追加した。Ubuntuの独立ジョブはdevelopへ反映後に確認する。プラグインアダプター、実時間性能、Studioの移行は未検証。次はサンプルレート、最大ブロック長、準備・リセットを持つ処理の契約を設計する。正式リリースは保留。 [単体C++プレビュー](../sdk/portable-dsp/README.md)

## 拡張WAVヘッダーの整数PCMを照合できるようにした

developの305510f1から、TypeScriptとPythonの共通PCM検査が `WAVE_FORMAT_EXTENSIBLE` の整数PCMを扱う。今回の対象は1または2チャンネルで、有効ビット数と格納ビット数が等しいデータ。拡張サイズ、サブタイプ、チャンネルマスクを検査する。DAWの照合では16ビットのモノラルWAVを読み、サンプル値と元ファイルのSHA-256を確認した。MusicXML関連84テスト、TypeScriptの24ビット・ステレオの回帰テスト、JS/Python間のフリーズ関連64例がローカルで通過した。4言語ガイドとAPIの利用条件を更新した。独立DAWは未検証で、正式リリースは保留。 [DAW診断ガイド](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#capture-json-diagnostics) · [WAV拡張ヘッダーの仕様](https://learn.microsoft.com/en-us/windows/win32/api/mmreg/ns-mmreg-waveformatextensible)

## DAWの出音検証でRIFF/WAVEの構造も確認

developの17748e3fから、出音の検証にもSDKのPCM RIFF/WAVE構造チェックを適用した。サンプル値が同じでも、バイトレートの不整合、データチャンクの重複、RIFF外の余分なバイトは `wav-invalid` になる。正しくパディングされた補助チャンクを含むWAVは検証できる。MusicXML関連83テストと、12 kHz・48 kHzの診断計12例がローカルで通過した。4言語ガイドにフォーマットタグ1の条件を記載した。独立DAWの出力は未検証で、正式リリースは保留。 [出音の診断](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#capture-json-diagnostics)

## DAW診断を48 kHzでも照合

developの844a58c6から、診断再現ツールは12 kHzと48 kHzの両方で6例を生成し、`--check` のJSONに検証したサンプルレートを含める。48 kHzのレート不一致例は、フレーム数を維持したままヘッダーに12 kHzを設定する。ローカルで両レートの全12例が通過し、12 kHzの `expectations.json` は既存ファイルとバイト一致した。developのUbuntuジョブで両レートを個別に実行し、レポートをそれぞれ保存する。4言語ガイドに48 kHzのコマンドを追加した。正式リリースは保留。 [診断再現手順](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#diagnostic-fixture)

developの576311bbを対象にしたGitHub Actions実行47236406998で、12 kHzと48 kHzの両ジョブが成功し、レポートが保存された。独立DAWでの採取は未実施。次はアダプターが利用可能になり次第、48 kHzの依頼を発行して出音と保存履歴を照合する。 [CIの実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47236406998)

## DAWアダプターの保存・タイミング証跡を必須にできるようにした

developの3e33d1b3から、`run-adapter --require-evidence` で保存履歴、競合前後のタイミング承認記録、元のMusicXMLを要求できるようにした。提出された記録は保存したOSTFPと照合され、不足ファイルの名前はJSONにまとめて返る。出音のみを確認する従来の呼び出しでは、証跡は引き続き任意。両方の経路を含むMusicXML関連82テストがローカルで通過し、4言語ガイドのコマンドと参照先を確認した。前回のGitHub Actions実行47235036012では6つのDAW診断が通過し、Ubuntu配布は未翻訳の資料チェックで停止した。独立DAWの出力は未検証で、正式リリースは保留。 [証跡を必須にする手順](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md#require-adapter-evidence)

## DAWの書き出し診断を4言語で案内

developの28e45e31を対象にした実行47233073116では、DAW診断、WindowsとmacOSの配布検証、UbuntuとmacOSのネイティブ検証が成功した。Ubuntuの配布検証は多言語資料のチェックで停止した。DAW診断を独立した4言語のガイドにし、6例の操作手順とエラーコードの対応を追加した。ローカルでも6例が通過し、古いUndoの例が終了コード2と改訂番号3・2を返すことを確認した。次は `tools/render_reader_editions.py collect` のファイル別レポートでMusicXML全体の翻訳を区分し、数値、サンプル位置、用語を原文と照合する。独立DAWの出力は未検証で、正式リリースは保留。 [4言語の診断ガイド](../examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md) · [CI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47233073116)

## DAW診断のCI成功を確認し、オフライン配布資料のリンクを修正

developの276ab9cfを対象にした実行47232017411では、独立したDAW診断ジョブが成功し、6例のJSONレポートが保存された。Ubuntuの配布検証もAPI索引を通過したが、オフライン規格本文が開発中のフリーズ仕様へ外部リンクしていたため停止した。規格の入口からこの開発用の節を外し、4言語の閲覧版を再生成した。ローカルで候補スキーマと配布レイアウトの検証が通過した。フリーズ仕様への案内は全体像のページにある。翻訳カタログの収集にはファイル・言語別レポートを追加し、変更前と同じ4999件が21ファイルに残っていることを照合した。正式リリースは保留で、独立DAWの出音は未検証。 [診断結果と配布検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47232017411)

## CIを止めていたAPI用例へのリンクを修正

developの42edd05eを対象にしたGitHub Actionsの実行47231389051は、3 OSすべてでTypeScriptのAPIリファレンスの鮮度チェックが失敗した。用例の呼び出し位置が移動していたため、TypeScript・JavaScriptの2ページを再生成した。ローカルでAPI索引とDAW診断6例が通過した。DAW診断は配布検証とは独立したUbuntuジョブへ移し、それぞれの結果が確認できるようにした。別途、ローカルの多言語資料チェックでは進捗追記前の翻訳カタログに4990件の欠落があった。次は診断ジョブの出力を確認し、翻訳カタログを補う。独立DAWは未検証で、正式リリースは保留。 [修正前のCI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47231389051)

## developのCIで診断再現データを照合

developの35abf899から、既存のSDK検証のUbuntuジョブに、6種類のDAW診断を生成・照合してJSONを保存する工程を追加した。同じコマンドをローカルで実行し、6例が通過した。対象は合成データで、独立DAWは未検証。正式リリースは保留。次はGitHub Actionsの診断結果を確認し、実DAWの書き出しが利用できれば48 kHzの依頼で照合する。 [診断再現データの使い方](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

## 6つの診断例を実際の検証コマンドで一括照合

developのd2087c8fから、`--check` で6例を検証CLIに通し、終了コード、標準出力、標準エラーのJSONに必要な項目がそろうかを照合する。結果はCIで読めるJSONになり、不一致があっても全例の結果を返す。欠損WAVだけを復元した試験では、その例だけが期待したエラーを返さず検証に失敗した。次は既存のdevelop向けCIで自動実行し、JSON結果を残す。独立DAWは未検証で、正式リリースは保留。 [診断再現データの使い方](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

## アダプター向けの診断再現データを追加

developの17119917から、DAWを起動せずに検証できる12 kHzの診断再現データを生成する手順を追加した。WAV不足、レート違い、保存段階違い、古いUndo改訂、古い受け入れ記録、不正な保存履歴JSONの6例で、検証コマンドの終了コードとJSON項目が事前の期待値と一致した。MusicXML関連81テストが通過。次は各例をまとめて実行しCIから検証できる入口を追加する。独立DAWは未検証で、正式リリースは保留。 [診断再現データの使い方](../examples/sdk/musicxml-playback/README.md#diagnostic-fixture)

## 証跡ファイルの読み取りエラーを切り分け

developの8458c94eから、検証用JSONの構文、文字コード、サイズ超過を、保存履歴や受け入れ記録の内容不一致と区別する。構文エラーは行・列、文字コードエラーはファイルのバイト位置、サイズ超過は上限を返す。任意の証跡ファイルは音声比較の前に読み取る。MusicXML関連81テストが通過し、12 kHzと48 kHzの合成自己検証は両SDKで一致した。次はアダプター開発者が診断コードとフィールドを確認できる再現例を追加する。独立DAWは未検証で、正式リリースは保留。 [JSON診断の使い方](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

## 保存履歴と受け入れ記録の失敗箇所をJSONで返す

developのfb90fac4から、保存履歴では失敗した操作と項目、および期待値と実際値を返す。受け入れ記録では競合前後のどちらか、照合した段階、OSTFPとMusicXMLのダイジェストを返す。古い改訂を参照するUndoと、競合前の確認記録の再利用をCLIで検出し、48 kHzの合成自己検証は両SDKで通過。次は証跡JSONの文字コードや構文が不正な場合と、内容の照合に失敗した場合を区別する。独立DAWは未検証で、正式リリースは保留。 [JSON診断の使い方](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

## WAV書き出しの設定違いとアダプターの失敗を区別

developのfffd70dfから、WAVのサンプルレート、チャンネル数、ビット深度、フレーム数が異なる場合に期待値と実際値を返すようにした。不正なWAVヘッダー、途切れたPCM、欠損ファイル、異常終了、時間切れにも個別のコードを付けた。12 kHzと48 kHzの合成自己検証は両SDKで通過。次は保存履歴と受け入れ記録についても、失敗した段階と期待値・実際値をJSONで区別する。独立DAWは未検証で、正式リリースは保留。 [JSON診断の使い方](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

## 取り違え診断をアダプター向けのJSONでも返す

developのaf3fda7fから、検証コマンドに `--diagnostics-json` を追加した。OSTFPの状態、元WAV、録音の素材参照、出音の不一致をコードで識別し、最初にずれたフレームや一致候補を取り出せる。ローカルアダプターが標準エラーへ出力しても、検証器はJSONを1件だけ返す。MusicXML関連72テストと48 kHzの両SDKによる合成自己検証が通過。次はサンプルレート、チャンネル数、フレーム数、欠損ファイル、時間切れのエラーを構造化する。独立DAWは未検証で、正式リリースは保留。 [JSON診断の使い方](../examples/sdk/musicxml-playback/README.md#capture-json-diagnostics)

## OSTFPの保存段階と録音の参照先を診断

developのafdc9a63から、別の段階のOSTFPを提出した場合に、再圧縮されていても中身が一致する段階を表示する。元WAVが両方とも保持され、リージョンの参照先だけが変わった場合はリージョン、チャンネル、実際と期待の素材IDを表示する。MusicXML関連70テストと48 kHzの両SDKによる合成自己検証が通過。次はこれらの診断をアダプターが処理できるJSONでも返す。独立DAWは未検証で、正式リリースは保留。 [ファイルの取り違えの診断](../examples/sdk/musicxml-playback/README.md#capture-mismatch-diagnostics)

## 書き出したWAVのチャンネルと保存段階の取り違えを診断

developのafafadc9から、OSTFP内の元WAVが変わった場合に、ファイル名、対象チャンネル、実際と期待のSHA-256を表示する。チャンネル別の出音では、失敗時に他の参照WAVと全フレームを比較し、一致する候補を表示する。保存時のWAVに競合相手の出音が入った試験では、同じ音になる競合相手とUndoの両方を示した。48 kHzの合成自己検証は両SDKで通過。次はOSTFP自体の保存段階の取り違えと参照先の変更も診断する。独立DAWは未検証で、正式リリースは保留。 [ファイルの取り違えの診断](../examples/sdk/musicxml-playback/README.md#capture-mismatch-diagnostics)

## アダプターの部分出力と時間切れを検出

developのdf53ee5bから、不足しているOSTFP・WAV・MusicXMLのファイル名をまとめて表示するようにした。3ファイルを欠いたまま正常終了する合成アダプターを拒否し、時間切れと終了コード7の診断も実行して確認した。途中までの出力は調査用に残る。MusicXML関連66テストと48 kHzの両SDKによる自己検証が通過。独立DAWは未検証で、正式リリースは保留。次は書き出し時にステージやチャンネルを取り違えた場合の診断を追加する。 [アダプターの実行と検証](../examples/sdk/musicxml-playback/README.md#run-a-local-capture-adapter)

## 指定したDAWアダプターを実行し、その出力を照合

developの14cde333から、準備済みの入力とSHA-256を確認してローカルアダプターへ渡し、出力されたOSTFP・WAV・任意の保存履歴と受け入れ記録を検証するコマンドを追加した。48 kHzの合成アダプターで実行し、両SDKで結果を照合した。入力が変わった場合、出力先がすでにある場合、アダプターが正常終了しても古い受け入れ記録が返った場合を拒否した。MusicXML関連64テストが通過。独立DAWは未検証で、正式リリースは保留。次は部分的な書き出しと時間切れを検証する。 [アダプターの実行と検証](../examples/sdk/musicxml-playback/README.md#run-a-local-capture-adapter)

## 外部DAW向けに操作と出力を定義した依頼を生成

developのbeb009dcから、12 kHzと48 kHzの `prepare` が作る依頼に、元OSTFPとMusicXMLのSHA-256、保存競合を含む6操作、5つのOSTFPと10本のWAVのファイル名を追加した。拒否された保存には出力を求めず、Undoが相手の状態、Redoがテンポ取り込み後の状態へ戻ることを機械可読で示す。両レートで入力のダイジェストを照合し、MusicXML関連61テストが通過。次は任意の外部アダプターを起動して結果を検証する入口を追加する。独立DAWは未検証で、正式リリースは保留。 [外部アダプター向け依頼](../examples/sdk/musicxml-playback/README.md#capture-adapter-request)

## DAW向けの再現データ一式を出力

developの502d5bfcから、参照ホストがSQLiteに保存した5つのOSTFP、合成WAV 10本、保存履歴、受け入れ記録、MusicXML、採取元情報を一式で出力できるようにした。48 kHz版の19ファイルを通常の検証コマンドで読み直し、両SDKで照合した。既存の出力先は上書きせず、参照データの表示を維持する。MusicXML関連60テストが通過。独立DAWの出力は未取得で、正式リリースは保留。次は外部ホストが出力するファイル名と操作手順を機械可読の依頼に含める。 [再現データ一式の出力](../examples/sdk/musicxml-playback/README.md#export-the-reference-capture)

## 競合前後のテンポ受け入れ記録を照合

developのc7bcef5cから、競合前後に確認したテンポの記録を、提出されたOSTFPとMusicXMLの原本に照合できるようにした。相手が録音を移動したあとに古い記録を使った場合、MusicXMLを整形し直した場合、確認済みの再生位置が保存・Redoに反映されていない場合を検出する。48 kHzの合成例で保存履歴と受け入れ記録を同時に検証し、MusicXML関連60テストが通過。次は参照ホストが実際に保存したファイルと両方の記録を一式で出力する。実DAWは未検証で、正式リリースは保留。 [再確認に使った記録の照合](../examples/sdk/musicxml-playback/README.md#submitted-review-proof)

## 提出された保存履歴を5時点のOSTFPと照合

developの9244e69dから、DAWが提出する保存履歴を任意で検証できるようにした。競合で拒否した保存がストレージ改訂を進めていないこと、再保存・Undo・Redoが正しい改訂とZIPを参照していることを照合する。再圧縮したUndoは、そのZIP自身のSHA-256を履歴に記録すれば検証できる。48 kHzの合成例を両SDKで確認し、MusicXML関連58テストが通過。次は競合前後のテンポ受け入れ記録も確認できるようにする。独立DAWは未検証で、正式リリースは保留。 [提出する保存履歴の形式](../examples/sdk/musicxml-playback/README.md#submitted-save-trace)

## SQLiteに保存したOSTFPを出音の検証に接続

developのc00f62eeから、12 kHzと48 kHzの自己検証を参照ホストのSQLite保存に接続した。録音を移動した相手が先に保存すると、古い候補と確認記録を拒否して再確認する。保存・Undo・Redoを含む5時点のOSTFPをSQLiteから読み出し、両SDKでZIPの識別子と録音位置を照合した。MusicXML関連55テストが通過した。比較に使ったチャンネル別WAVは合成音声で、独立したDAWからの出力は未取得。正式リリースは保留。次は外部から提出する保存履歴をZIPと対応づけて検証できるようにする。 [DAWの保存と出音の検証](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

## 提出されたOSTFPを両SDKで照合

developの5a918798から、オフライン検証コマンドで提出されたOSTFPのネイティブVisitをPythonで照合し、任意でJavaScriptでも同じバイト列を確認できるようにした。48 kHzの合成検証例は、再圧縮した保存ZIPとSDK出力のRedo ZIPを異なるSHA-256として記録し、両SDKで各録音の位置が一致した。MusicXML関連55テストと従来の録音移動を伴う保存競合が通過。次は48 kHz用の参照例を実際のSQLite保存・Undo・Redoにも接続する。独立DAWは未検証で、正式リリースは保留。 [DAWの保存と出音の検証](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

## 48 kHzのSDK候補と再圧縮したOSTFPを照合

developの827237a2から、自己検証でSDKが生成した保存・Redo候補を12 kHzと48 kHzの両方で開いて比較した。48 kHzの候補を規格の先頭2メンバー順序を守ってDEFLATEで再圧縮でき、ZIPのSHA-256が変わっても録音の状態、元WAV、チャンネル別WAVが一致した。一方、2本目の元WAVを変更して参照ハッシュを更新したプロジェクトは拒否した。MusicXML関連55テストが通過。次は提出されたOSTFPでも両SDKの再生位置を照合できるようにする。実DAWは未検証で、正式リリースは保留。 [48 kHzの検証手順](../examples/sdk/musicxml-playback/README.md#capture-at-48-khz)

## 48 kHzのDAW書き出しを照合できるようにする

developの94e5770bから、48 kHzの素材とモノラルPCM16書き出しを使う検証例を追加した。元の12 kHz版も実行できる。両レートで5時点・2チャンネルの再生位置をPythonとJavaScriptで照合し、48 kHzの保存後は2本目が43200フレームから始まり59200フレームで素材が尽きることを確認した。MusicXML関連53テストが通過。実DAWからの採取は未実施で、正式リリースは保留。次は48 kHzでSDKが生成した保存候補やZIPの再圧縮を含む検証を追加する。 [DAWの出音を照合する](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

## DAW検証のフレーム位置を両SDKで照合

developの39d39e9cから、5時点・2チャンネルの検証用フレーム位置をPythonとJavaScriptのネイティブVisitで照合した。出音がずれた場合は、最初の不一致のフレーム番号、実際値と期待値、最大誤差を表示する。合成入力では再生開始の1フレーム遅れを10800フレーム、無音区間に残った音を15000フレームで検出した。MusicXML関連52テストが通過。次は12 kHzで書き出せないDAW向けに48 kHzの入力を追加する。実DAWは未検証で、正式リリースは保留。 [DAWの出音を照合する](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

## DAWの保存ファイルとチャンネル別WAVを照合する手順を追加

developの966bb830から、2チャンネルのテンポ変更・Undo・Redoを追うオフライン検証を追加した。5時点のOSTFPと10本のモノラルWAVを検査し、元のWAV、再生開始位置、ソースフレーム位置、無音区間を照合する。MusicXML関連52テストとCLIが通過し、1フレームの遅れ、無音区間に残る音、Undoで相手の配置まで戻してしまうケースを検出した。実DAWの出力は未取得で、正式リリースは保留。次は手計算の期待値を両SDKのネイティブVisitと照合する。 [DAWの保存と出音の検証](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

## 録音の配置を変更した相手の編集をUndo後も保持

developのed3dfb9aから、相手が2本目の録音をtick 1440から720へ移動する保存競合を追加した。移動後は144 BPMへの切り替えをまたぐため、再確認で秒位置と無音区間を再計算した。テンポ変更後の開始時刻は `144/173` 秒、Undo後は `3/4` 秒で、相手が選んだtickと両WAVは保存・Undo・Redoの全てで保持した。PythonとJavaScriptでZIPとSQLiteの保存記録が一致し、MusicXML関連48テストが通過。次は実DAWから得た保存ファイルとチャンネル別の出音を検証する手順を用意する。正式リリースは保留。 [録音の移動との競合](../examples/sdk/musicxml-playback/README.md#multiple-recordings-move)

## 別の編集者が差し替えたWAVを再確認とUndoで保持

developのd03dae2cから、別の編集者が2本目のWAVの読み出し区間内にある1サンプルを書き換え、ProductionとManifestの参照ハッシュを更新して先に保存するケースを追加した。Coreと1本目のWAV、両録音の秒位置は相手の保存で変わらない。両参照ホストで古い候補を拒否し、再確認では新しいWAVのハッシュを記録した。再適用・Undo・Redoの全てで相手のWAVを保持し、ZIPとSQLiteの保存記録も一致した。MusicXML関連48テストが通過。次は2本目の録音の配置が変わる競合を検証する。実DAWは未検証で、正式リリースは保留。 [WAV差し替えとの競合](../examples/sdk/musicxml-playback/README.md#multiple-recordings-replacement)

## 複数録音のテンポ変更で保存競合とUndo・Redoを照合

developの3166c6cfから、2本のWAVが入ったOSTFPで別の編集者がManifestを先に保存するケースを両言語で再現した。同梱Coreが同じでも古い確認記録は失効し、再確認した候補だけを保存できた。Undo・Redo後のOSTFPが各時点のZIPとバイト単位で一致し、両チャンネルの録音位置、WAV、後続テンポと記譜のテンポ記号を保持した。PythonとJavaScriptは相手側のSQLiteの保存記録も照合した。MusicXML関連48テストが通過。次は競合相手が2本目のWAVだけを差し替えるケースを確認する。実DAWは未検証で、正式リリースは保留。 [複数録音の保存と復元](../examples/sdk/musicxml-playback/README.md#multiple-recordings-save)

## 複数の録音を確認した記録からOSTFP候補を生成

developの14fced30から、複数録音用の確認記録を使ってOSTFP候補を生成し、全リージョンのチャンネル、位置、ソースフレーム、WAVを開き直して照合した。バイト比較では冒頭BPMと必要な参照ハッシュだけが変わった。実際に生成した候補をJavaScriptでも開き、両チャンネルの結果が別に用意したOSTFPと一致した。MusicXML関連48テストとCLIが通過。次は複数録音の保存競合とUndo・Redoを検証する。実DAWの出音は未検証で、正式リリースは保留。 [複数録音の候補生成](../examples/sdk/musicxml-playback/README.md#multiple-recordings-stage)

## 複数の録音をまとめて確認済みとして記録

developの1b306d54から、Python参照コマンドで比較結果全体と、元のOSTFP・Core・MusicXML・各WAVのSHA-256を照合する複数録音用の受け入れ記録を追加した。2本目のWAVの1サンプルだけの変更、Manifestだけの保存、記録内のWAV順序の入れ替えを拒否した。MusicXML関連47テスト、CLIでの発行・再検証、両SDKのプレビュー照合が通過。次は確認済みの全録音を照合しながらOSTFP候補を生成する。実DAWの出音は未検証で、正式リリースは保留。 [複数録音の確認と再検証](../examples/sdk/musicxml-playback/README.md#multiple-recordings-acceptance)

## チャンネルごとに異なるWAVを使う録音の位置を両SDKで照合

developの7aa7ef84から、8,000 Hzと11,025 HzのWAVを別々にバインドしたOSTFPを作り、テンポ変更前後のPythonプレビューをJavaScriptのネイティブVisitと照合した。後者の録音は開始位置が移動しても、ソース範囲 `[1000,5000)` と無音区間 `95/1764` 秒を保持した。MusicXML関連45テスト、従来の録音フレームとCompの照合、単一リージョンの保存・復元2例が通過。次は全リージョンとWAVをまとめて確認済みとして記録する方式を定義する。実DAWの出音は未検証で、正式リリースは保留。 [複数録音の照合手順](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

## 同じテンポ変更が複数の録音に与える影響を比較

developのae8cee26から、Python参照例に複数の録音リージョンを比較する `--all-recordings` を追加した。別々のオーディオチャンネルに置いた2本を検証し、144 BPMの区間内に収まる2本目は、曲中での秒位置が移動しても再生時間とソース終端フレームが変わらないことを確認した。MusicXML関連45テストと、既存の両言語による録音の保存・復元2例が成功。複数リージョンは読み取り専用で、次は異なるWAVをバインドした2チャンネルの位置をJavaScriptのネイティブVisitで照合する。実DAWは未検証で、正式リリースは保留。 [複数録音の再現例](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

## 録音区間の途中でテンポが切り替わる場合の保存と復元

developの22f89c41から、録音の途中のtick 960に144 BPMのテンポ変更を置く検証例を追加した。JavaScriptではCoreのBPMの原文を有理数として読み、テンポ区間をまたぐ再生時間とSDKが求めるソースフレームを照合した。PythonとJavaScriptで、保存競合、再適用、Undo・Redo、録音の秒位置、WAVとZIPの識別子、SQLiteの保存記録が一致した。従来の録音例も再検証した。実DAWでの音声出力は未検証で、正式リリースは保留。次は一つのテンポ変更の影響を複数の録音リージョンについて確認できるよう、読み取り専用のレビューを拡張する。 [録音テンポの再現手順](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

## 確認済み録音テンポの保存と復元を両SDKで照合

developの4ac3af4cから、JavaScript参照ホストで確認記録と元のZIP・Core・MusicXML・WAVを照合し、保存の競合、再適用、Undo・Redoを再現した。各段階のZIP識別子、録音位置、無音区間がPythonと一致した。両言語で相手側のSQLiteを開き、成功した保存記録4件と拒否時の記録なしを確認した。次は録音リージョンの途中に後続テンポ変更があるケースを比較する。実DAWは未検証で、正式リリースは保留。 [両ホストの再現手順](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

## 確認済みの録音テンポを条件付き保存とUndoに接続

developの4c5c5b1aから、Python参照ホストでManifestだけが先に保存された場合の競合を再現した。同梱Coreが同じでも受け入れ記録は失効し、再確認して作り直した候補だけを保存できた。Undo・Redoで各時点のZIP、録音位置、無音区間を復元し、WAVと記譜のテンポ記号が一致した。次はJavaScript参照ホストで保存記録とネイティブ再生位置を照合する。正式リリースは保留。 [録音テンポの保存と復元](../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

## 確認済みの録音テンポからOSTFP候補を生成

developのb7dd2877から、受け入れ記録を再検証し、冒頭の再生BPMと必要な参照ハッシュを更新する参照コマンドを追加した。録音のtickと素材フレーム範囲、後続テンポ、記譜記号、WAVは保持する。6テストと、CLIでの候補生成・古い確認記録の拒否、6.0スキーマ検証、JavaScriptでのWAVとネイティブ再生位置の再読込が通過。次は条件付き保存とUndo・Redoにつなぐ。正式リリースは保留。 [確認済みテンポの候補生成](../examples/sdk/musicxml-playback/README.md#native-region-tempo-candidate)

## 録音リージョンのテンポ変更を確認した記録を検証

developの345386d1から、秒位置と無音区間を含むレビュー全体のSHA-256を表示し、利用側が指定したレビューと現時点の結果が一致する場合にだけ受け入れ記録を作る参照操作を追加した。MusicXMLが空白だけ変化した場合、Coreが同じでもManifestが変化した場合、WAV識別子の差を含む10テストが通過した。元ファイルへの変更と候補の生成は行わない。次は受け入れ済みの単一リージョンを、参照を更新したOSTFP候補へ変換する。正式リリースは保留。 [受け入れ記録の作成と検証](../examples/sdk/musicxml-playback/README.md#native-region-tempo-acceptance)

## 録音を含むOSTFPのテンポ変更を事前に比較

developのeaeef902から、単一のネイティブ録音について、変更前後の秒位置、読み出し終端と無音区間を比較する読み取り専用の参照ツールを追加した。後続テンポを含む場合と120.1 BPMの分数計算、CompやWAVの不一致を拒否する例を含む6テストが通過。CLIでも元のOSTFPが変化しないことを確認した。次はレビュー結果を明示的に承認するときの識別子と更新条件を定義する。保存への適用と正式リリースは保留。 [録音リージョンの事前確認](../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

## ネイティブ録音のフレーム位置を元Coreの十進BPMで計算

developのecce90beから、PythonとJavaScriptのVisit再生位置およびAudio Compの切り出しを、元のJSONのBPMを使って計算するよう修正した。120.1 BPMの例で理想の終端フレームは12002000/1201となり、9,608 Hzの別例では切り出しがフレーム[4400, 5600)と完全に一致した。両言語の参照照合、TypeScriptビルド、JavaScript 84テスト、Python 72テストが通過。次は録音の位置が変わることを確認したうえで適用できる条件を定義する。実DAWでの確認と正式リリースは保留。 [再現手順](../examples/sdk/musicxml-playback/README.md#native-region-tempo)

## 録音リージョンの秒位置と素材フレームを別々に照合

developの5f079eadから、同じWAVのフレーム範囲を参照するネイティブ録音を、120 BPMと108.125 BPMで比較した。再生開始は1/2秒から96/173秒に移り、遅い方では選択フレームが先に尽きた。Python・JavaScriptのVisit検査が一致し、既存のOSTFP取り込みが録音リージョンのあるProductionを要確認として拒否することも検証した。別途120.1 BPMでは、Pythonのフレーム分数がJSONの十進値から求めた結果とわずかに異なることを観測した。次は両SDKのテンポの取得経路を調べる。音声レンダーと正式リリースは保留。 [録音リージョンとテンポの図解](../examples/sdk/musicxml-playback/README.md#native-region-tempo)

## OSTFPのテンポ保存と復元をJavaScriptとPythonで照合

developの2fa66c63から、Pythonで作ったOSTFP候補をJavaScriptの参照ホストにも渡し、独立したSQLiteデータベースで競合、保存、Undo・Redoを実行した。両ホストの改訂、ZIP・Core・Production・WAVのSHA-256と出力ルートが一致。JavaScriptが書いた保存記録4件と競合による記録なしをPythonから確認した。次はネイティブ録音リージョンを含むProductionで、ソースフレームを保持した場合の秒位置の変化を検証する。実DAWは未検証で、正式リリースは保留。 [両ホストの再現手順](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

## OSTFPのテンポ取り込みを条件付き保存とUndoに接続

developのcd2e5733から、Python参照ホストで、同梱Coreが同じまま別接続がManifestのタイトルを保存する競合を再現した。古いZIPの候補は拒否し、再読込後は新しいタイトルを保持してテンポと記譜記号を保存できた。Undo・Redoで各ZIPをバイト単位で復元し、WAV、素材の束縛、ルーティングと参照ハッシュを再読込後も照合した。次はJavaScript参照ホストでも同じ検証を行う。実DAWと正式リリースは保留。 [保存と復元の図解](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

## MusicXMLの冒頭テンポをOSTFP候補に反映

developの09921092から、OSTFP・同梱Core・MusicXMLの識別子と変更対象メンバーをプレビューし、照合後にOSTFP候補を生成する参照例を追加した。静的ルーティングのProductionとManifestの参照を更新し、WAVと素材束縛を保持した。処理範囲外のオートメーション、Coreの改訂情報、Manifestメタデータは診断する。7テスト、6.0スキーマ検証、JavaScriptでの再読込とWAV解決が通過。既存OSTFPへの保存とUndoは未実装。正式リリースは保留。 [OSTFP候補生成の図解](../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp)

## 単体Coreのテンポ保存をJavaScriptとPythonで照合

developの4a3e6f24から、Pythonで生成した候補をJavaScript参照ホストでも保存した。独立したSQLiteデータベースで競合、再読込、保存、Undo・Redoを実行し、改訂とCoreのSHA-256が一致した。JavaScriptの保存受領記録4件と拒否時の記録なしをPythonから確認した。次はOSTFPのManifestと付随文書への影響範囲を調べる。実DAWとOSTFPでの保存は未検証。正式リリースは保留。 [両ホストの再現手順](../examples/sdk/musicxml-playback/README.md#tempo-import-save)

## MusicXMLのテンポ取り込みを条件付き保存とUndoに接続

developの58ecd776から、Python参照ホストとSQLiteの2接続で、保存直前に曲名の更新が割り込むケースを検証した。古い候補の保存は拒否され、受付記録も残らない。再読込後に候補を作り直すと、先に保存された曲名と後続テンポを保持しながら、冒頭テンポと記譜記号を同時に保存できた。UndoとRedoで各スコアのバイト列を完全に復元し、再接続でも最後の結果を確認した。次はJavaScript参照ホストで同じ保存とUndoを照合する。OSTFPと正式リリースは保留。 [保存競合の図解と実行手順](../examples/sdk/musicxml-playback/README.md#tempo-import-save)

## MusicXML冒頭テンポのCore候補を生成

developの15af8b9cから、プレビューの両SHA-256を照合して冒頭テンポと記譜記号の不足分を追加するCore候補生成を実装した。7テストで、他のJSONの完全保持、追加不要時の原本一致、小数の保持、入力変更・競合時の拒否を確認した。CLIで生成した候補は6.0スキーマ検証とPython・JavaScript SDKでの再読込を通過。元ファイルへの保存、Undo、OSTFPは未実装。次は参照ホストの条件付き保存へ接続する。正式リリースは保留。 [候補生成と再読込](../examples/sdk/musicxml-playback/README.md#tempo-import-staging)

## MusicXML冒頭テンポの適用プレビューを追加

developのfa86f58dから、MusicXMLと既存Coreを読み、冒頭テンポと指定したNotation小節への記号の追加・再利用・競合を判定するPythonの参照例を追加した。元ファイルのSHA-256と採用根拠を結果に記録する。小数の微差、同値の数値表記、IDの衝突、イベントに紐付いた既存の記号を含む10テストが通過。次は元のバイト列を照合したうえで、関係しないJSONを保持したCore候補を生成する。ファイル書き込み、SDK公開API、正式リリースは保留。 [適用プレビュー](../examples/sdk/musicxml-playback/README.md#tempo-import-preview)

## MusicXMLの冒頭テンポの保存先をCoreサンプルで確認

developのf50aae5dから、再生値108.125 BPMをCoreのtick 0、付点四分音符＝90をNotationの小節先頭へ置いたサンプルを用意した。MusicXML読み取り結果と分数で照合し、6.0のスキーマ検証と、Python・JavaScript SDKでのノート読み取りが通過した。既存プロジェクトの競合判定と書き込みは未実装。次は既存のテンポと小節IDを確認する適用候補を検証する。正式リリースは保留。 [Coreの保存例と照合方法](../examples/sdk/musicxml-playback/README.md#tempo-placement)

## MusicXMLの冒頭テンポを読み取る参照ツールを追加

developの7b133ad3から、MusicXML 4.0の冒頭の指示を読み取り、元の位置、記譜の表示値、四分音符換算値、明示再生値と採用元をJSONで返す参照ツールを追加した。23件の診断例を含む4テスト、既存3ケースとの比較、Coreの4回のVisitが通過した。次は既存CoreとNotationへの対応を、書き込みから独立した候補として照合する。SDK公開API、Coreの書き込み、再生は未実装。正式リリースは保留。 [参照ツールと診断](../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

## MusicXMLの表示テンポと明示再生テンポを別々に照合

developのdacbf78cから、再生テンポが135 BPM、108 BPM、指定なしの3ケースを照合した。付点四分音符＝90の表示を保存し、108 BPMを明示した場合の最初の2/4小節は10/9秒、表示から135 BPMを採用した場合は8/9秒と分数で確認した。公式4.0 XSDと専用チェッカーは全3ケースで通過。次は限定したテンポ取り込みの入力範囲と診断を定義する。変換器と音声出力は未検証。正式リリースは保留。 [期待値と検証コード](../examples/sdk/musicxml-playback/README.md)

## MusicXMLの記譜と再生を照合するサンプルを追加

developの9a44e76fから、フルートだけのクレッシェンド、付点四分音符＝90と明示の再生テンポ135 BPM、1・2番括弧を持つMusicXMLを追加した。公式4.0 XSDと専用チェッカーが通過した。期待値から用意したCoreをPython SDKで読み、小節1→2→1→3のノート開始・終了位置を確認した。次は明示テンポと記譜の四分音符換算値が異なる例を追加する。変換器・実アプリでの再生は未検証。正式リリースは保留。 [図解と再現手順](../examples/sdk/musicxml-playback/README.md)

## 全トラックの一括解除を実DAW向けの採取検証に追加

developのdb56f2e8から、`--all-track-unfreeze` でMIDIとオーディオを含むOSTFP 13段階、WAV 59本、改訂記録を照合できるようにした。保存競合後の両フリーズとフェーダー値、解除後の両信号と残されたWAV、Undo・Redo後のZIPを確認する。模擬テスト29件が通過し、片方だけの解除、復元ZIPの変更、拒否時の改訂の進行、MIDI信号の誤りを検出した。実DAWでの採取は未実施で、次は対応アダプターで採取する。正式リリースは保留。 [一括解除の採取手順](../examples/sdk/track-freeze/README.md#capture-all-track-unfreeze)

## 一括解除の保存とUndoを参照ホストで検証

developの877a8616から、MIDIとオーディオの一括解除を1回の改訂として処理する参照例を追加した。保存が競合すると、保存済みZIPには両方のフリーズと先に確定したフェーダー値が残る。再読込後は古いZIPを元にした解除を拒否し、現在のZIPに基づく一括解除を1回で保存する。公開形式のリーダーで両WAVを解決し、Undo・Redoで直前と直後のZIPを完全に復元した。両参照ホストで保存16段階が一致した。実DAWの再生は未検証。正式リリースは保留。 [一括解除の保存とUndoの図解](../examples/sdk/track-freeze/README.md#save-all-track-unfreeze-and-undo-it)

## 全トラックのフリーズを一括解除するSDK APIを追加

developのa271b9feから、`stageDraftTrackUnfreezeAll` と `stage_draft_track_unfreeze_all` を追加した。フリーズ中の全トラックが再び元の入力を使えるか確認し、フリーズ記録をまとめて外したOSTFPの保存候補を返す。WAVとミキサー設定は保持する。入力不足では候補を返さない。MIDIとオーディオの一括解除、個別解除との比較、入力ZIPの競合やDSP文書の参照更新を含む9ケースが両SDKで通過した。次は一括解除を参照ホストの条件付き保存とUndoにつなぐ。実DAW検証は未実施。正式リリースは保留。 [全トラック解除の図解と例](../examples/sdk/track-freeze/README.md#unfreeze-all-tracks-in-one-save)

## 再レンダーを実DAW向けの採取検証に追加

developの69c1f849から、`--rerender` でOSTFP 12段階、WAV 48本、改訂記録を検証できるようにした。先に確定したフェーダー値、古い入力の拒否、両WAVの紐付けと選択ID、Undo・Redo後のZIPを照合する。既存の採取形式も使える。模擬テスト24件が通過し、MIDIとオーディオの正常系と、入力ハッシュ・マスター信号・選択ID・復元ZIPの誤りを検出した。実DAWの採取は未実施で、次は対応するDAWアダプターから出力を取得する。正式リリースは保留。 [再レンダーの採取手順と図解](../examples/sdk/track-freeze/README.md#capture-a-replacement-freeze-render)

## 再レンダーの条件付き保存とUndoを参照ホストで検証

developの726a4103から、差し替え候補を用意した後に別接続がフェーダーを保存するケースを追加した。競合した保存は記録を残さず、再読込後も古いZIPを元にした提案を拒否する。現在のZIPに基づく差し替えは1回の改訂で保存でき、再読込時に新しいWAVと競合で確定したフェーダー値を確認した。古いWAVも参照でき、UndoとRedoでそれぞれのZIPを完全に復元した。Node.jsとPythonの保存12段階が一致した。実DAWは未検証で、次は独立DAWの採取手順に同じ観測を追加する。正式リリースは保留。 [保存と再読込の図解](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

## 再レンダーでフリーズ音声を差し替えるAPIを追加

developのcf2dfaa3から、TypeScript/JavaScriptの `stageDraftTrackRerender` とPythonの `stage_draft_track_rerender` を追加した。フリーズ中のZIPを基準に、新しいWAVとManifestの参照を追加し、対象のフリーズ記録だけを同じ配列位置で更新する。古いWAV、ほかのフリーズとミキサー編集を維持する。再レンダー10ケースと既存のフリーズ74ケースが両SDKで通過した。次は参照ホストで差し替えの条件付き保存、再読込、Undoを照合する。実DAW検証には引き続き対応アダプターが必要。正式リリースは保留。 [図解とAPIの使い方](../examples/sdk/track-freeze/README.md#replace-a-saved-freeze-render)

## DAWアダプターの起動と出力の照合を接続

developのf5d6ee52から、`--host-adapter` で採取条件のJSONと出力先をDAWアダプターへ渡し、その出力を同じ実行で照合できるようにした。照合が通れば、アダプター、採取条件、各出力のSHA-256を記録する。採取済みのディレクトリーも従来どおり検証できる。模擬アダプターで基本版と拡張版を実行し、異常終了、タイムアウト、採取不足、出力先に既存ファイルがある場合の扱いを確認した。実DAWは未検証で、次は実DAWにつながるアダプターをこの入口に接続する。正式リリースは保留。 [実行方法とJSON項目](../examples/sdk/track-freeze/README.md#run-a-daw-capture-adapter)

## 実DAW向けの採取検証にフリーズ中の編集を追加

developの2838ec3bから、照合ツールに `--device-edit` を追加した。OSTFP 11段階、WAV 44本、改訂履歴を使い、拒否後に保存状態が変わらないこと、解除と編集が1回で保存されること、Undo・RedoでZIPと信号が復元されることを確認する。従来の6段階の検証も利用できる。MIDI・オーディオの正常系と、改訂・信号・復元ZIPの誤りの検出を含む模擬テスト12件が通過した。実DAWと実プラグインは未検証で、次は対応アダプターから実データを取得する。正式リリースは保留。 [拡張した採取と照合の手順](../examples/sdk/track-freeze/README.md#capture-device-edits-while-frozen)

## フリーズ中の編集と、解除を伴う編集の保存を照合

developの9dc1f9f5から、Node.jsとPythonの参照ホストで、フリーズ中のフェーダー変更と元のデバイス制御の編集を比較した。フェーダーの変更ではフリーズWAVを維持し、元のデバイス制御だけを変える操作は拒否した。解除と編集を組み合わせた場合は1回の改訂と条件付き保存で反映でき、編集段階で失敗すると保存ZIPと通知の状態が変化しなかった。1回のUndoとRedoで各ZIPを完全に復元した。9段階と拒否2件を両言語で照合した。実DAWは未検証。次は独立DAW用の採取手順に同じ操作を追加する。正式リリースは保留。 [編集と保存の図解](../examples/sdk/track-freeze/README.md#edit-a-frozen-track)

## 途中で有効になるデバイスのフリーズ依存関係を検査

developのb14149a0から、有効化とバイパスのステップオートメーションを同じtickで適用し、実際に有効となる区間に必要なDSP素材とネイティブ状態を検査するようにした。フリーズでは終了tickを含めず、解除ではライブのタイムライン全体を検査する。追加9ケースを含む両SDKの74ケースと参照ホスト、信号経路、模擬採取7件が通過した。DSP実行と実DAWは未検証。次はフリーズ中に元のデバイス制御を編集した場合と、フェーダー側を変更した場合の保存動作を照合する。正式リリースは保留。 [保存候補の依存関係](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

## Portable DSPの依存素材を検査してフリーズ・解除を保存

developの5b45bed4から、保存時に有効なPortable DSPのグラフ、チャンネルへの割り当て、係数などの素材の参照を検査するようにした。ProductionへのSHA-256参照とManifestのハッシュを一緒に更新し、グラフの定義と係数ファイルを保持する。両SDKで65ケースが通過し、参照ホストと信号経路の検証、模擬採取7件も通過した。Portable DSPの実行や実DAWとの往復は未検証。次は有効化・バイパスのオートメーションで途中から必要になるDSP素材を検査する。正式リリースは保留。 [依存素材と保存の図解](../examples/sdk/track-freeze/README.md#portable-dsp-dependencies)

## 元のPCM WAVと素材の宣言値を照合

developの8ffbcba8から、SDKが読み取れる整数PCM WAVについて、実フレーム数・チャンネル数・サンプルレートがProductionの宣言と異なる場合、フリーズまたは解除の保存候補を作らないようにした。3ケースを追加し、両SDKで計58ケース、参照ホストと信号経路の検証、模擬採取7件が通過した。次のSDK作業は、Portable DSPが選択されたデバイスについて、保存済みの依存素材を再生経路の検査で確認すること。実DAW検証には対応アダプターが必要。正式リリースは保留。 [元の素材の検査条件](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

## フリーズと解除の保存前に元の音声範囲を検査

developの1e9416adから、TypeScript/JavaScriptとPythonで、素材の宣言フレーム数を超えるリージョンと、フェードの合計がリージョン長を超える指定を拒否するようにした。Coreトラックの参照切れも既存のパッケージ検査で拒否することを確認した。保存候補の16ケース、解除の10ケース、宣言とフリーズWAVの29ケース、参照ホストと模擬採取7件が通過した。元の音声のデコードと実DAW検証は未確認。次は `examples/sdk/track-freeze/check-stage.py` で元の整数PCM WAVEと素材の宣言値を照合する。正式リリースは保留。 [ステージングの図解と制約](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

## オーディオトラックのフリーズで元のWAVと配置を照合

developのfcc5fb8cから、実DAW向けの照合ツールに単一オーディオリージョンの検証を追加した。Manifestから元の録音WAVを解決し、素材内の開始フレームと曲上の開始tickを別々に反映した22,500フレームを、採取した信号とフリーズWAVに照合する。模擬データでは、素材フレーム1500からの音をタイムラインのフレーム3750へ配置し、前後が無音になることを確認した。誤った素材開始位置や解除時のリージョン変更を検出する。実DAWのMIDI・オーディオ両トラックの採取には対応アダプターが必要。正式リリースは保留。 [設定と再現手順](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

## 実DAWのMIDIフリーズ計測を照合する手順を追加

developの4f6583f1から、外部ホストが出力したOSTFPの6段階とWAVの24本を比較するツールを追加した。元のスコアと素材、フリーズWAV、プリとポストのセンド、マスターの信号を照合する。古い改訂を使った解除の後と、現在の改訂で解除してUndoした後のZIPは、フェーダー変更を確定したZIPと完全一致することを確認する。模擬データ4件で、正常時の証拠記録と、ZIPの変更・センドの取り違え・二重再生の検出を確認した。実DAWと実プラグインは未検証で、次は対応アダプターで出力を採取し、同ツールを実データに適用する。正式リリースは保留。 [採取と照合の手順](../examples/sdk/track-freeze/README.md#check-a-daw-capture)

## MIDIフリーズと2種類のセンドの信号を検証

developの06b16bc6から、TypeScript/JavaScriptとPythonの再生経路検査が、保存されたプリ／ポストフェーダーのセンドを返すよう修正した。Pythonの参照ホストはテスト音源とインサートで作った36万PCMフレームとフリーズWAVを照合した。フリーズ中は2つの処理を通さず、フェーダーを半分にしてもプリのセンドは1920のまま、ポストは1920から960に下がった。解除後は両処理を復帰し、フェーダー値を保持した。JavaScriptでも各段階のセンド設定を照合した。既存のフリーズ50ケース、SQLite参照ホストの6段階、Pythonのバイト処理55件を再検証した。実DAWの信号・プラグイン処理は未検証。次は参照例を基準に実ホストの音声、保存、Undoを採取する。実ホストでの採取には対応アダプターが必要。正式リリースは保留。 [信号経路と再現手順](../examples/sdk/track-freeze/README.md#follow-a-midi-freeze-through-two-sends)

## 参照ホストでフリーズの条件付き保存・Undoと音声選択を検証

developの55f769fbから、`examples/sdk/track-freeze/check-host.py` とNode.js参照ホストを追加した。SQLiteの保存結果と操作記録を別接続で確認し、両SDKで6つの保存時点の内容が一致した。競合した解除の保存は既存ZIPを上書きせず、開き直した後の解除は先に確定したゲインを保持した。Undoで直前のZIPをバイト単位で復元した。単一オーディオリージョンの実行例では、フリーズ中だけレンダー音声のPCMサンプルをフェーダー前で取得した。既存の50ケースも通過した。実DAWの音声出力・プラグイン処理とMIDIの再生は未検証。次は音源・インサート・センドを含む再生経路を検証する。正式リリースは保留。 [参照ホストの実行例](../examples/sdk/track-freeze/README.md#save-and-undo-in-a-reference-host)

## フリーズ解除候補でミキサー設定と元の素材を保持

developの1a3b2a8bから、TypeScript/JavaScriptとPythonで対象チャンネルだけを解除する草案OSTFPを作れるようにした。両SDKの候補はバイト単位で一致し、後から変更したゲイン・パン・センド設定、別チャンネルのフリーズ、既存WAVとManifestの参照を保持した。既にライブなら入力ZIPをそのまま返し、元の音声を解決できない場合や確認後にZIPが変わった場合は拒否する。最後の記録を外した候補は通常のOSTFPリーダーで開けることも確認した。解除8ケースと既存のフリーズ42ケースが通過した。正式リリースは保留。次は参照ホストで条件付き保存とUndoに接続し、フリーズ中と解除後の信号経路を検証する。 [解除候補の例](../examples/sdk/track-freeze/README.md#stage-an-unfreeze)

## フリーズ音声を含む草案OSTFPの保存候補を作成

developの38e55655から、TypeScript/JavaScriptとPythonで、ホストが用意したPCM WAVEとフリーズ記録を保存候補のZIPにまとめる処理を追加した。レンダー元ZIPのSHA-256を照合し、スコア・既存のWAV・ミキサー設定を保持する。MIDIとオーディオの候補ZIPは両SDKでバイト単位に一致した。保存候補13ケース、音声付き検査11ケース、宣言検査18ケースが通過した。正式リリースは保留。条件付き保存・再生はホスト側で行う。次は `examples/sdk/track-freeze/check-stage.py` を使い、レンダーと他のチャンネルの記録を維持したまま対象のフリーズを解除する候補を検証する。 [図解と作成例](../examples/sdk/track-freeze/README.md#stage-a-render-for-conditional-save)

## 草案OSTFPのフリーズ音声とフレーム数を照合

developの8c571e2bから、TypeScript/JavaScriptとPythonに草案OSTFP専用のフリーズ検査APIを追加した。Manifestの明示的な束縛を通じて埋め込みWAVを読み、PCMのチャンネル数・サンプルレート・実フレーム数を照合した。保存済みの小数BPMや途中のテンポ変更から、必要なフレーム数を正確に切り上げて求められる。両SDKで宣言18ケースと音声付き11ケースが通過し、従来の公開リーダーは草案を引き続き拒否した。TypeScriptビルド、両SDKの既存の区間長試験、API索引の照合も通過した。再生やフリーズ・解除の確定は未実装。次は `examples/sdk/track-freeze/check-bound.py` の検査を使い、WAV・Manifestの束縛・フリーズ記録をまとめて保存する処理を検証する。正式リリースは保留。 [図解と検査例](../examples/sdk/track-freeze/README.md#check-an-embedded-render)

## 保存済みトラックフリーズの宣言を両SDKで検査

developの4b6910a3から、TypeScript/JavaScriptに `inspectDraftTrackFreezes`、Pythonに `inspect_draft_track_freezes` を追加した。Productionの保存レコードからチャンネル・素材ID・終了tickを取得し、古いスコア、欠落や重複した宣言、チャンネル数の不一致を報告する。原本のProduction JSONは保持した。TypeScriptビルドと両SDK共通の18ケースが通過し、実行例では既存OSTFPのスコアSHA-256と照合した。Manifestによる実素材の解決、PCMとフレーム数の検証、フリーズ・解除の書き込みは未実装。次は既存のManifestリゾルバーとPCM・テンポ処理を接続する。正式リリースは保留。 [読み取りの実行例](../examples/sdk/track-freeze/README.md)

## 音声付きOSTFPの同一性比較を小さな区間に分割

developの59c7aa0bから、TypeScript版の外部セッションが編集・再読込時に行うOSTFPのバイト比較を、最大64 KiBずつに分けた。別々に読み込んだ同一データでは再読込通知が出ず、末尾の1バイトだけ違う編集は確定でき、Undoで元の内容に戻ることを確認した。TypeScriptビルド、対象回帰試験、Windows VST3の音声付きOSTFPとCore単体の参照試験が通過した。公開APIと規格の変更はなく、正式リリースは保留。同期の第三者DAW試験は対応アダプター待ち。 [再読込の実行例](../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

## 第三者DAWの同期記録を照合するチェッカーを追加

developの21fde66aから、`examples/sdk/tools-editing/check_project_sync.py` を追加した。二つのToolを開くところから、権限変更、旧通知・応答の破棄、保存、Undo/Redo、再読込までの9段階と、保存時・再読込時のOSTFPを照合できる。模擬アダプターを別プロセスで実行するケースを含む4テストが通過した。権限外の情報、旧購読での再取得、保存時の余分な通知、音声改変、Production Sessionの参照不整合を拒否した。第三者DAWでは未実施。対応アダプターが利用でき次第、`check_project_sync.py --vst3 … --host-adapter … --host-build … --evidence …` を使い、実DAWの記録を照合する。正式リリースは保留。 [外部DAWでの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## Redo後のVST3提案を両SDKで検証

developの0ce7661aから、WindowsのVST3参照プラグインをビルドし、Redo後にベロシティ75を65へ変更する提案を取得した。NodeとPythonは、音程のみの閲覧権限では編集処理前に拒否し、ノート編集権限で同じ提案を一度だけ適用・保存した。両Toolは改訂5を一度取得し、音程側には元の音程だけが届いた。保存したOSTFPは両SDKで一致し、元のWAVと既存の保存記録を保持した。Windowsの音声付きOSTFP・Core単体、API索引の照合が通過した。

既存のEditing Profile比較も、JSON経路の40ケースとWindows VST3経路の30ケースが、それぞれ両参照ホストで通過した。同期の参照検証はここまで完了。現時点で残るのは第三者DAWの実際の通知・保存・Undo/Redo経路を使う相互運用試験1セット。作業環境に対応アダプターがなく、未実施。実行時は `examples/sdk/tools-editing/check.py --vst3 … --host-adapter … --host-build … --evidence …` に加え、DAW側で二つの購読の通知と読み取りを記録する。正式リリースは保留。 [外部DAWでの検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## 再接続後のRedo保存と古い保存改訂の拒否を検証

developの73958a21から、再接続後の曲名編集をUndoしたあと、NodeとPythonでRedoを保存した。曲名編集後のOSTFPがバイト単位で復元され、両VST3 Toolは改訂4を一度だけ取得した。保存時の再取得はなかった。曲名編集とRedoの保存記録は別々に照合でき、内容が一致する過去の保存改訂からの書き込みは拒否された。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。第三者DAWは未検証。正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` のRedo後の経路に、新しいVST3ベロシティ提案と権限の検証を接続する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再接続後の曲名編集をUndoし、保存内容を照合

developの20e16d95から、再接続後の曲名編集をNodeとPythonでUndoして保存した。ベロシティ保存時点のOSTFPがWAVを含めてバイト単位で復元され、ベロシティ編集・曲名編集・Undoの保存記録をそれぞれ照合できた。ノート用と音程用のVST3は改訂3を一度ずつ取得し、保存時の再取得はなかった。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。第三者DAWは未検証。正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` でRedoを保存し、改訂4への追従と過去の改訂からの書き込み拒否を検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再接続後の初回編集を両VST3インスタンスに反映

developのf0a862d4から、別プロセスで開き直したOSTFPの曲名を新しい権限で編集し、保存した。ノート用と音程用のVST3は改訂2を一度ずつ取得し、重複通知での再取得はなかった。ノート用はベロシティ75を維持し、音程用には同じ音程だけが届いた。NodeとPythonの保存結果が一致し、WAVとベロシティ編集時の保存記録を保持した。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。第三者DAWは未検証。正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` で今回の曲名編集をUndoし、ベロシティ保存時のOSTFPを復元して別の保存記録で照合する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## VST3再接続時に音程側が先に表示できることを確認

developのe57d7bd3から、再接続後のノート側で改訂1がまだ取得できない状態を2回再現した。音程用Toolは先に一度だけ読み取り、ノート用Toolは取得を保留した。ノート側の応答を用意すると、追加の通知なしで保存済みベロシティを一度だけ読み取った。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。第三者DAWは未検証。正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` で再読込後に新しい編集を行い、VST3の各購読が改訂2へ進むことを確認する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再読込後のノートと音程をWindows VST3で照合

developの2222fbfdから、NodeとPythonが保存・再読込で取得した表示データを使って、ノート用と音程用のVST3インスタンスを再接続した。両方とも改訂1を一度だけ取得し、旧接続の改訂10の通知は取得の前後で拒否した。ノート用にはベロシティ75が含まれ、音程用は同じ音程だけを受け取った。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。第三者DAWは未検証。正式リリースは保留。次は `sdk/cpp/tests/tools_project_sync_vst3.cpp` でノート側の初回応答を遅らせ、音程側の読み取りへの影響を確認する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存したベロシティを別プロセスで再読込

developのb769c7b6から、NodeとPythonが互いの保存したOSTFPを別プロセスで開き直す試験を追加した。曲名・音程のみ・ノートの各購読は改訂1から始まり、前のプロセスの通知と読み取りIDを拒否した。ノート表示でベロシティ75を確認し、音程のみの表示では同じ音程だけを取得した。OSTFPとWAVの識別情報、Redoとベロシティ編集の保存記録も照合した。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。再読込直後のWindows VST3接続と第三者DAWは未検証。正式リリースは保留。次は `sdk/cpp/tests/tools_project_sync_vst3.cpp` で、この再読込の購読を新しいVST3接続として再生する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 音程のみの権限からのベロシティ編集を拒否

developの243fcd60から、同じベロシティ変更を先に音程のみの購読から送った。NodeとPythonの両ホストは編集処理を呼び出す前に拒否し、改訂9と保存済みOSTFPを保持した。新しい保存記録もWindows VST3の再取得も発生しなかった。同じ提案IDと内容をノート編集権限から送ると一度だけ適用・保存された。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。第三者DAWは未検証。正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` の保存試験で、別プロセスが最終OSTFPを開き、権限別の情報と保存記録を照合する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 競合復旧後のベロシティ編集と音程のみの購読を照合

developの2e8fac95から、音声付きOSTFPの参照試験を進めた。NodeとPythonでRedo保存後に別のノート編集権限を追加し、選択したノートのベロシティを90から75に変更した。音程だけを購読するWindows VST3のToolは編集で一度だけ読み直し、同じ音程だけを受け取った。両SDKが保存したOSTFPのバイト列は一致し、WAVと文書の参照関係を保持した。Redoの保存改訂を基準に今回の保存記録を照合できた。Windowsで音声付きOSTFPとCore単体の参照試験が通過した。第三者DAWは未検証。正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-reopen.mjs` と `project_sync_reload.py` で、同じ編集を音程のみの購読から送ると拒否され、編集権限からは適用できることを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 競合復旧後のRedoを保存し、保存記録を個別に照合

developのe490dbb0から、復旧後の曲名編集をRedoしてプロジェクト改訂9を保存した。Node・Pythonの両ホストで、曲名編集後のOSTFPがWAVを含めてバイト単位で一致した。途中の別プロセスの保存、曲名編集、Undo、Redoの記録を個別に照合し、現在のOSTFPと内容が同じ古い編集改訂での書き込みは拒否された。Windows VST3の両ToolはRedoで一度取得し、保存では追加取得しなかった。音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は別のノート編集権限でベロシティを変更し、音程だけの購読にベロシティが渡らず、保存したOSTFPに変更と音声が残ることを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再試行の競合から復旧した後のUndoを保存

developのdce97f98から、Node・Pythonの両ホストで復旧後の曲名編集をUndoして改訂8を保存した。途中で別プロセスが保存したOSTFPがWAVを含めてバイト単位で復元され、元の保存記録とUndo後の保存記録は、同じOSTFPの識別情報でもそれぞれの保存改訂と操作IDで照合できた。内容が一致する古い保存改訂での書き込みは拒否された。Windows VST3では両ToolがUndoで一度取得し、保存では追加取得しなかった。音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次はRedoも保存し、曲名編集を復元したOSTFPとその保存記録を照合する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再試行の競合から復旧し、新しい保存改訂で編集を継続

developのe703e783から、再試行が拒否されたあとに編集中の変更を明示的に破棄し、別プロセスが保存したOSTFPをプロジェクト改訂6として再読込した。Node・Pythonの両ホストで新しい曲名編集を改訂7に進め、取り込んだ保存改訂を条件に保存できた。別プロセスの保存と新しい保存の記録を個別に照合し、拒否された操作に保存記録がないことも確認した。Windows VST3の両Toolは再読込と編集で一度ずつ取得し、保存では追加取得しなかった。音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は復旧後の編集をUndoして保存し、別プロセスのOSTFPをバイト単位で復元した記録と元の保存記録を区別できることを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存失敗と再試行の間に別プロセスの保存が入る場合を検証

developのef9d00bfから、保存記録を意図的に失敗させたあと、再試行前に別プロセスで異なるOSTFPを保存した。Node・Pythonの両ホストで同じ操作IDによる再試行は古い保存改訂のため拒否され、編集中の曲名と音程の表示、先に確定したOSTFPと保存記録が維持された。拒否された操作には保存記録がなかった。Windows VST3で別経路の記録を再生し、拒否後の追加取得がないことを確認した。音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は再試行の競合後に明示的に再読込して先に保存された版を取り込み、その保存改訂から編集を続けられることを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 競合復旧後の保存記録の書き込み失敗と再試行を検証

developのff243d08から、再読込後の最初の保存で保存記録の書き込みを意図的に失敗させた。Node・Pythonの両ホストで、改訂5の編集中の曲名と音程の表示、改訂4の保存版、先に確定したOSTFPと保存記録が維持された。障害を除いて同じ操作IDで再試行すると、再読込時に取り込んだ保存改訂を条件に一度だけ保存できた。Windows VST3は保存の失敗時も再試行の成功時も追加取得しなかった。C++プローブを再ビルドし、音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は書き込み失敗と再試行の間に別のプロセスが保存した場合、古い改訂の再試行が拒否されることを確認する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存競合から復旧したあとに新しい編集を保存

developの27acdc07から、保存競合で先に確定したOSTFPを再読込したあと、既存の曲名購読で編集して改訂5を保存した。Node・Pythonの両ホストが取り込んだ保存改訂を条件に同じOSTFPを保存し、WAVのバイト列と音程だけの購読を維持した。先に確定した保存と復旧後の保存を別々の記録で照合でき、拒否された保存の記録は作られなかった。Windows VST3の各Toolは編集後に一度取得し、保存では追加取得しなかった。音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は再読込後の最初の保存で記録の書き込みを失敗させ、編集内容を保持したまま同じ操作を再試行できることを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再読込後の保存競合と明示的な復旧を検証

developの30047d62から、開き直したホストが新しい曲名を編集中に、独立プロセスで別のOSTFPを先に保存した。Node・Pythonの両方で、古い保存改訂を指定した保存と通常の再読込を拒否し、編集中の曲名、音程だけの購読、先に保存されたOSTFPと記録を維持した。明示的に編集を破棄して再読込すると、先に保存された曲名が表示され、以前のUndo履歴は消去された。Windows VST3はローカル編集と明示的な再読込で各1回取得し、競合で追加取得しなかった。C++プローブを再ビルドし、音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は再読込後の新しい曲名編集を保存し、取り込んだ保存改訂が次の書き込み条件になることを確認する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 開き直したホストで旧購読からの編集を拒否し、新しい購読で保存

developの3069b05fから、Node・Pythonで相手のSDKが保存したOSTFPを開き直し、新しいプロジェクト改訂1を指定した同じ曲名編集を旧購読と新しい購読から送った。旧購読の編集は処理の呼び出し前に拒否され、保存版と記録は変わらなかった。新しい曲名購読からの編集は改訂2で確定し、読み込んだ保存改訂を条件に保存できた。Windows VST3では曲名と音程の各Toolが編集後に一度だけ取得し、編集拒否や保存では追加取得しなかった。C++プローブを再ビルドし、音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は再読込後に別プロセスの保存と競合した場合の編集・読み取りの保持と明示的な再読込を検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 別プロセスで開き直したときの曲名・音程の購読を検証

developのa6933068から、NodeとPythonの別プロセスが相手のSDKで保存したWAL内のOSTFPを開き、完全なバイト列、WAV、直近2件の保存記録を照合した。曲名と音程だけの購読は新しいIDとプロジェクト改訂1から始まり、前の接続に宛てた改訂6の通知と読み取りIDは拒否された。Windows VST3でも、以前の通知を読み取りの前後に渡しても無視し、新しい取得元から各Toolが一度だけ読み取った。C++プローブを再ビルドし、音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は `project-sync-reopen.mjs` と `project_sync_reload.py` で前の購読からの編集を拒否したあと、開き直したホストの権限で新しい編集を保存できることを確かめる。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再送拒否のあとに新しい曲名編集を保存

developの29926050から、同じ曲名権限で別の提案IDと曲名を送信し、Node・Pythonの参照ホストでプロジェクト改訂6を保存した。前回の保存記録と新しい保存記録を取得でき、新しいOSTFPは期待したバイト列と一致した。Windows VST3では曲名と音程のToolが改訂6を一度ずつ読み取り、保存だけでは追加取得しなかった。C++プローブの再ビルドと音声付きOSTFP・Core単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` のWAL試験で保存済みOSTFPを別プロセスから開き、曲名と音程の購読を発行し直して、以前の接続に宛てた通知が無視されることを確認する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存済みの曲名編集を再送しても再適用されないことを検証

developの223965ebから、改訂5を保存したあと、同じ提案IDと曲名を有効な曲名権限から最新の改訂を指定して再送した。Node・Pythonの両方で `SDK.IDEMPOTENCY_CONFLICT` になり、編集処理を呼び出さず、表示、作業改訂、保存済みOSTFPと5件目の保存記録を維持した。Windows VST3の再生でも拒否後の追加取得はなかった。C++プローブを再ビルドし、音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `project-sync-reopen.mjs` と `project_sync_reload.py` で再送拒否のあとに別の提案IDで曲名を編集して保存し、両Toolが次の改訂を一度取得することを照合する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 旧購読と読み取り専用購読からの編集拒否を検証

developの47a83863から、同じ曲名編集の提案IDと内容を、旧ノート購読と新しい音程だけの読み取り購読で送信した。Node・Pythonの両方で編集処理の呼び出し前に拒否され、表示、プロジェクト改訂、OSTFPのバイト列、既存の保存記録が維持された。既存の曲名権限から同じ提案を送ると1回だけ確定し、Windows VST3で拒否された2段階に追加の読み取りがないことを再生して確認した。C++プローブを再ビルドし、音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `project-sync-reopen.mjs` と `project_sync_reload.py` で改訂5の正しい編集権限を使って、確定済みの提案IDを再送した場合を照合する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 取得範囲の切り替え後も別のToolで編集・保存できることを検証

developの2e3b6b4fから、Node・Pythonの参照ホストでノートの取得範囲を音程だけに絞ったあと、既存の曲名の購読から編集して改訂5を保存した。両SDKの通知と取得データが一致し、別接続から保存済みOSTFPと5件目の保存記録を照合できた。Windows VST3で曲名と音程の各Toolが改訂5を1回取得し、保存時は追加取得せず、旧取得元にも読み取り要求が戻らないことを確認した。C++プローブの再ビルドとCore単体・音声付きOSTFPの試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `project-sync-reopen.mjs` と `project_sync_reload.py` で同じ編集を旧ノート購読と音程だけの読み取り購読から送信し、拒否された操作で改訂・表示・保存記録が変わらないことを照合する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 読み取りの保留中にノートの取得範囲を音程だけに切り替え

developのc6452f9dから、Node・Pythonの参照ホストで、改訂4のノート購読を音程だけの購読に切り替え、その取得結果を記録した。旧購読の読み取りは拒否され、旧通知は新しい購読に影響しなかった。Windows VST3では、ノートの読み取りが保留中に取得元を切り替え、旧取得元が追いついても追加の読み取り要求が届かず、音程だけの取得元を1回読み取ることを確認した。曲名のToolは改訂4の表示と取得回数を維持した。C++プローブを再ビルドし、音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-reopen.mjs` と `project_sync_reload.py` で切り替え後に別の曲名編集を保存し、改訂5の両方の取得範囲をVST3で再生する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## ノート内容が同じでも古い改訂の応答をVST3で拒否

developの52ad3582から、WAL再生で改訂4を要求中のノートToolに、改訂4と同じバイト列を持つ改訂3の応答を返した。Toolは応答を採用せず、出力を変えずに改訂4を待ち続けた。正しい改訂番号の応答が返ると、新しい通知なしで1回だけ取得でき、曲名の取得回数も増えなかった。C++プローブを再ビルドし、Node・Pythonの記録によるWindows VST3の音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `sdk/cpp/tests/tools_project_sync_vst3.cpp` の `--wal-sync` で、読み取りが保留中にノートの取得範囲を絞った取得元へ切り替え、古い取得元への読み取りと通知を隔離する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## VST3でノートの取得元だけがRedoに遅れる場合を検証

developの148c2968から、`sdk/cpp/tests/tools_project_sync_vst3.cpp` のWAL再生に、ノートの取得元だけが改訂3に留まるケースを追加した。曲名のToolはRedoの改訂4を先に取得した。ノートのToolは2回取得を試しても結果を返さず、改訂4を待ち続けた。ノートの取得元が改訂4に追いつくと、新しい通知がなくても1回だけ取得できた。C++の参照プローブを再ビルドし、Node・Pythonの記録によるWindows VST3の音声付きOSTFP試験とCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次はノート内容が同じでも改訂番号が古い応答が返ったとき、改訂4の要求を維持できることを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## VST3でUndoより先にRedoが届く場合を検証

developの93ca7156から、`sdk/cpp/tests/tools_project_sync_vst3.cpp` のWAL再生に通知順序を変えるケースを追加した。曲名・ノートのToolは、Undo通知を保留している間は編集後の改訂2を表示し続けた。Redo通知が先に届くと改訂4を1回取得し、後から届いたUndoと重複したRedoでは表示も取得回数も変わらなかった。C++の参照プローブを再ビルドし、Node・Pythonの記録によるWindows VST3の音声付きOSTFP試験とCore単体のスモーク試験が通過した。第三者DAWは未検証で、正式リリースは保留。次はノートの取得元だけを改訂3に留め、曲名が改訂4に進んでもノートの取得が保留され、追いついた時点で一度だけ取得できることを確認する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## WAL経路のUndo・Redo通知をWindows VST3で再生

developのf3e77f33から、Node・Pythonの参照ホストがWAL経路で出した曲名とノートの通知・取得データを7段階で記録し、Windows VST3の2インスタンスで各記録を再生した。記録は両SDKで一致し、曲名とノートの各Toolは接続時と編集・Undo・Redoで1回ずつ取得し、保存だけでは追加取得しなかった。曲名は編集とUndo・Redoに追従し、選択ノートは同じ状態を保った。C++の参照プローブを再ビルドし、音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `sdk/cpp/tests/tools_project_sync_vst3.cpp` の `--wal-sync` でUndoの通知を保留してRedoを先に届け、遅れたUndoと重複したRedoで取得回数や表示が変わらないことを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## WALモードでRedoまで保存し、4件の保存記録を照合

developの9d841e9eから、Node・Pythonの参照ホストでUndo後にRedoし、2回目の保存とバイト単位で同じOSTFPを4つ目の操作IDで保存した。曲名とノートの購読はプロジェクト改訂4に進み、4件の保存記録を別々に照合できた。2回目とRedoのOSTFPが同じでも、2回目の保存改訂での書き込みは拒否され、記録は作られなかった。WindowsのCore単体と音声付きOSTFPの参照試験が通過した。WAL経路の購読はSDKで確認済みで、専用のVST3再生と第三者DAWは未検証。正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` と `project_sync_reload.py` のWAL経路でUndo・Redoの通知と取得データを記録し、Windows VST3が操作ごとに1回取得し保存だけでは取得しないことを再生して確認する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 過去と同じOSTFPを保存したUndoの記録を照合

developのaec7676fから、`examples/sdk/tools-editing/project-sync-saved.mjs` のWAL参照試験にUndoの保存を追加した。Node・Pythonの別プロセスが曲名編集を保存し、SDKのUndoで曲名とノートの表示を元に戻したあと、最初のOSTFPと完全に同じバイト列を3つ目の操作IDで保存した。最初の保存とUndoの保存は、同じOSTFPの識別情報でも、それぞれ別の保存改訂と操作IDで照合できた。古い保存改訂での書き込みは拒否され、新しい記録は作られなかった。Windows VST3のCore単体と音声付きOSTFPの試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `project-sync-reopen.mjs` と `project_sync_reload.py` でRedoも保存し、戻した編集と4回分の保存記録を照合する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## WALモードで連続した2回の保存記録を照合

developのab9fa558から、`examples/sdk/tools-editing/project-sync-saved.mjs` の `verifyWalSaveSnapshot` で、読み取り中にNode・Pythonの各プロセスが2回の曲名編集を保存するケースを追加した。読み取り中の接続では元のOSTFPが見え、2回分の新しい記録はまだ見えなかった。新しい接続では最新のOSTFPと両方の保存記録を確認でき、それぞれのOSTFPの識別情報を入れ替えた照会は拒否された。Windows VST3の音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次はUndoを保存して以前と同じバイト列に戻したとき、同じOSTFPに対応する2件の記録を保存改訂と操作IDで区別できるか検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## WALモードで保存記録の書き込み失敗と再試行を検証

developの5272bd9eから、WAL参照データベースに試験用トリガーを追加し、Node・Pythonの保存記録の書き込みを意図的に失敗させた。既存の読み取り接続と新規接続の両方で、元の保存改訂とOSTFPのバイト列が維持され、新しい記録がないことを確認した。障害を除いて同じ操作を再試行すると保存改訂が1回だけ進み、確定済みOSTFPと記録がそろった。Windows VST3のCore単体と音声付きOSTFPの試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` の `verifyWalSaveSnapshot` で元の読み取りを継続したまま2回保存し、新規接続が両方の保存記録と最新のOSTFPを照合できるかを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## WALモードで保存中の読み取りを検証

developのe17beee4から、`examples/sdk/tools-editing/project-sync-saved.mjs` にWALモード専用のSQLite参照試験を追加した。Node・Pythonの各プロセスが保存を確定したあとも、読み取りを継続中の接続には元のOSTFPが見え、新しい保存記録は現れなかった。その間に開いた新しい接続には保存済みのOSTFPと対応する記録が見え、元の接続も読み取りを終えてから両方を取得できた。Windows VST3の音声付きOSTFPとCore単体の試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `verifyWalSaveSnapshot` で保存記録の書き込みに失敗させ、新しい接続からも元のOSTFPだけが見えることと、障害を取り除いた再試行が一度だけ確定することを検証する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 未使用の保存操作IDに異なるOSTFPが届く場合を検証

developのe3dc42adから、同じ操作IDと保存改訂を使うNodeとPythonのプロセスに、それぞれ異なる有効なOSTFPを準備させ、同時に保存を開始した。片方だけが確定し、もう片方は `SDK.IDEMPOTENCY_CONFLICT` になった。保存改訂は1回だけ進み、確定したOSTFPのバイト列だけが保存記録と一致した。Windows VST3の音声付きOSTFPとCore単体が通過した。第三者DAWは未検証で、正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` にWALモード専用のSQLiteを用意し、読み取り中に保存が確定した場合の読み取り結果を比較する。 [仕様図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 同じ保存操作が2つのプロセスから届く場合を検証

developの3a668487から、NodeとPythonの保存プロセスを両方準備してから、同じ操作ID、保存改訂、OSTFPで保存を開始する参照試験を追加した。両方に同じ保存改訂が返り、保存改訂は1回だけ進んだ。続いて、同じ操作IDで異なる有効なOSTFPを渡すと両SDKが `SDK.IDEMPOTENCY_CONFLICT` を返し、保存済みのZIPと記録は維持された。Windows VST3の音声付きOSTFPとCore単体の試験が通過した。WALモードと第三者DAWは未検証で、正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` の `verifyConcurrentSaveReplay` で、未使用の操作IDに対し異なる2つのOSTFPが同時に届いた場合を検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存の確定待ちとロールバックを別接続から検証

developの91053863から、`examples/sdk/tools-editing/project-sync-saved.mjs` にSQLiteの読み取りを開いたまま別プロセスで保存するケースを追加した。NodeとPythonの書き込みが確定を待つ間は、既存の読み取り接続に元のOSTFPが見え、新しい保存記録は現れなかった。確定後は新しいOSTFPと同じ改訂の保存記録がそろい、ロック待ちがタイムアウトしてロールバックした後は元のOSTFPと改訂が維持された。Windows VST3の音声付きOSTFPとCore単体の試験が通過した。WALモードと第三者DAWは未検証。正式リリースは保留。次は同じ操作IDと同じ提出データで独立した保存プロセスを同時に起動し、保存改訂が1回だけ進み、同じ保存記録が返ることを照合する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 同じOSTFPを別の保存操作が確定した場合を検証

developの176dd212を起点に、音声付きOSTFPの参照試験へ競合ケースを追加した。書き込み前に中断した操作と、同じバイト列を保存した別プロセスの操作を比較し、保存記録は後者だけに作られることを確認した。中断した操作を古い保存改訂で再試行すると競合になり、先に保存された改訂とZIPは維持された。Windows VST3のCore単体と音声付きOSTFPのJavaScript・Python併用試験が通過した。第三者DAWは未検証で、正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` と `project_sync_reload.py` で、別接続が書き込みトランザクションの確定前、確定後、ロールバック後に何を読み取れるかを照合する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 書き込み前と確定後の中断を保存記録で区別

developの30768536から、別プロセスをSQLiteへの書き込み前に終了させるケースを追加した。両SDKで、操作IDと提出予定ファイルの識別情報を使って照会しても保存記録はなく、保存改訂、OSTFPのバイト、購読側の通知は変化しなかった。同じ条件で明示的に再試行すると保存は1回確定し、応答を失った後も保存記録を照会して確認できた。Windows VST3のCore単体、音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は中断後に別の操作が同じ内容を保存した場合も、元の操作の成功と区別できることを検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 別プロセスの保存応答を失ったときの復旧を検証

developのc924928fから、ベロシティ編集を開き直した独立ホストの条件付き保存を、応答が届かない状態で検証した。保存前の読み取り専用処理で提出予定のOSTFPの識別情報を得た。JavaScriptとPythonの保存プロセスはパッケージと保存記録を確定してから、成功応答を返さず終了した。元のホストは同じ保存を再送せず、保持した識別情報で記録を照会して成功を確認した。その保存版を採用し、新しい曲名を保存でき、ベロシティ90とWAVは維持された。Windows VST3の音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は書き込み前に終了し、保存記録がない場合の扱いを検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 別プロセスの保存記録を後続の保存から独立して確認

developの34d49807から、開き直したホストが曲名を条件付き保存するとき、操作IDに対応する保存記録をSQLiteに残す経路を追加した。元のホストがその後に別の曲名を保存しても、独立プロセスは最初の保存改訂とOSTFPの識別情報から過去の保存結果を確認できた。過去の操作IDに最新OSTFPを組み合わせた照会は拒否され、最新ファイルはそのまま保持された。JavaScriptとPythonの照合、Windows VST3のCore単体と音声付きOSTFPの試験が通過した。第三者DAWは未検証。正式リリースは保留。次は別プロセスの保存応答が失われた場合に、同じ保存を送り直さず記録から復旧する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存競合と復旧をWindows VST3で再生

developのb8c06c91から、両SDKの通知記録に、別プロセスとの保存競合と復旧を含む9段階を追加した。Windows VST3で、別プロセスの保存、古い保存の拒否、再読込の拒否、保存の成功では取得回数が増えなかった。ローカルUndoと明示的な再読込、続く曲名編集では曲名とノートの各Toolが1回取得した。両SDKの全44段階が一致し、プローブ再ビルドと音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は別プロセスの保存記録を付け、後続の保存があってもその結果だけを確認できるか検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存競合後、元のホストで新しい保存版を採用

developのc4543fa7から、元のホストが改訂24で保存できなかったUndoを明示的に破棄し、別プロセスの保存版を改訂25として採用する試験を追加した。通常の再読込と古い改訂を使った破棄確認は両SDKで拒否された。採用後も曲名とノートの購読は継続し、以前のUndo・Redo履歴は消去された。取得したSQLiteの保存改訂を使い、次の曲名変更を改訂26として保存できた。別プロセスで新しい曲名、ベロシティ90、同じWAVを確認し、両SDKで全同梱ファイルが一致した。Windows VST3のCore単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は競合から再開までをVST3で再生し、取得回数を確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 開き直したホストから条件付きで曲名を保存

developの5ac571d5から、保存済みのベロシティ編集を開き直した別プロセスが、曲名の改訂2を元のSQLite保存改訂に対する条件付き書き込みで保存する試験を追加した。元のホストはローカルのUndoを改訂24として保持し、古い保存改訂での上書きは拒否された。独立した読み取りプロセスで、保存先の新しい曲名、ベロシティ90、WAVの識別情報を確認した。JavaScriptとPythonを併用した音声付きOSTFP試験が通過した。第三者DAWは未検証。正式リリースは保留。次は元のホストが保存競合後に作業内容を明示的に破棄し、新しい保存版で編集・保存を再開する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 開き直したホストの最初の編集をWindows VST3で取得

developの23eac50cから、別プロセスで開き直したJavaScript・Pythonホストが曲名をローカルで編集し、各ホストの改訂2を通知する参照試験を追加した。VST3の曲名・選択ノートの各Toolは同じ新しい接続から改訂2を1回取得し、改訂21の旧通知を拒否した。新しい曲名を取得しつつノートのベロシティ90とWAVを保持し、SQLiteの保存済みOSTFPはバイト単位で変化しなかった。プローブ再ビルド、Core単体、音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は開き直したホストから条件付きで保存し、最初のホストとの保存競合を確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 独立ホストへの再接続をWindows VST3で照合

developの61c8e320から、JavaScriptとPythonの独立ホストが開き直したOSTFPの曲名・ノートのビューをWindows VST3で個別に再生した。旧接続の改訂21の通知を新しい接続での取得前後に渡しても拒否され、各Toolは改訂1を1回取得した。新しい接続のノートは保存時のベロシティ90を返し、旧接続の取得回数は増えなかった。プローブ再ビルドと音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は開き直したホストで行った最初の編集もVST3で取得する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 保存済みのベロシティ編集を別のSDKで開き直す

developの80e8425fから、JavaScriptで保存したOSTFPを独立したPythonプロセスで開き、Pythonで保存したOSTFPを独立したJavaScriptプロセスで開く検証を追加した。双方向で曲名、選択ノートのベロシティ90、ZIPとWAVの識別情報、SQLiteの保存改訂が一致した。開き直した各ホストはプロジェクト改訂1の購読を発行し、保存元の読み取り要求と改訂21の通知を拒否した。保存先への書き込みは発生しなかった。Windows VST3のCore単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は独立ホストのビューをWindows VST3に渡し、新しい接続で旧通知による取得が発生しないことを確かめる。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## ベロシティ編集済みのOSTFPを独立ホストで開き直す

developの49b116c2から、新しいNode.jsホストが同じSQLiteの保存先を別プロセスで開く参照試験を追加した。元のホストが作業セッションを開いている間も、新しいホストは改訂1から曲名と選択ノートを購読し、改訂21の旧ホストの通知と読み取り要求を拒否した。ベロシティ90、OSTFPとWAVの識別情報、保存先の改訂が一致した。新しいホストにUndo・Redo履歴は引き継がれず、読み込みは保存先を更新しなかった。Windows VST3の音声付きOSTFP試験が通過した。第三者DAWは未検証。正式リリースは保留。次は保存と再読込を別々のSDKで行う。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 履歴の切り替えを選択ノートのVST3ビューで照合

developのd1c5387eから、曲名・選択ノートのビューを9段階記録し、JavaScriptとPythonの結果をWindows VST3で個別に再生した。失敗した編集、確定後に拒否された旧Redo、保存では追加取得がなかった。確定した改訂ごとに各Toolは1回取得し、選択ノートは改訂21で100から90、Undoの改訂22で100に戻った。ホスト記録の全35段階、プローブ再ビルド、Windows VST3のCore単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は別プロセスで保存済みのベロシティ編集を開き直し、音源のバイトと新しい購読を照合する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## Undo後の新しい編集でRedo履歴が切り替わる条件を検証

developの5f65c3dbから、Undoでスケールを外した改訂18で、新しいVST3のベロシティ編集を試行した。表示生成の失敗後も両SDKで元のスケールをRedoできた。同じOSTFPに再び戻し、新たに取り直したベロシティ提案を適用すると、ノートの強さが100から90に変わり、以前のスケールをRedoできなくなった。両SDKの保存済みOSTFPはWAVを含む全同梱ファイルが一致し、新しい編集のUndoで元のZIPを復元した。Windows VST3のPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は選択ノートと曲名のビューをWindows VST3で再生し、失敗や拒否で追加取得が起きないことを確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## Undo・Redoの失敗と再試行をWindows VST3で再生

developのa3fcdc70から、両SDKの通知とビューの記録を26段階に拡張した。Windows VST3の各ToolはUndo・Redoの失敗と保存で追加取得せず、再試行が確定した改訂16・17とその後のUndoの改訂18で、それぞれの購読範囲を1回ずつ取得した。両SDKで改訂、通知の有無、JSONの値が一致した。プローブ再ビルド、Core単体、音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次はUndo後に新しい編集を試み、確定の成否に応じてRedo履歴が正しく維持・破棄されることを確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## UndoとRedoの表示生成が失敗しても再試行できることを確認

developの872b0912から、UndoとRedoでセクション表示を生成できない場合を音声付きOSTFPの参照試験に追加した。両SDKは確定を拒否し、曲名・和声・セクションのビュー、作業中のOSTFP、保存済みのZIPと保存先の改訂を維持した。失敗時は通知がなかった。表示生成を復旧させて再試行すると、Undoは改訂16、Redoは改訂17となり、それぞれの保存時点をバイト単位で復元した。Redo後のUndoも成功した。Windows VST3のPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は失敗と再試行をVST3の取得回数で照合する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 編集候補を確定するまで既存の表示と保存済みの状態を保つ

developの95ee7cbdから、VST3提案を再試行してOSTFPの編集候補を作成した直後に、同じホストへ別の処理を要求するケースを追加した。JavaScriptは非同期ハンドラー、Pythonは同期ハンドラー内の再入呼び出しを使用した。どちらも既存の購読には改訂14を返し、別の編集・保存・購読切り替え・Undoは拒否した。保存済みのZIPと通知を維持したまま、元の編集は改訂15として1回だけ確定し、保存された。Windows VST3のCore単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次はUndoとRedoの表示生成が失敗した場合に再試行できることを確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 表示生成失敗からの再試行をWindows VST3で再生

developの9fc36565から、表示生成の失敗、再試行と保存、Undoと保存を両SDKの記録に追加した。Windows VST3の2インスタンスは、失敗と保存では追加取得せず、再試行の改訂15とUndoの改訂16でそれぞれ1回取得した。曲名・和声・セクションの記録を両SDKで照合し、Windowsプローブ再ビルドと音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は編集候補を公開前で止め、ホストが公開済みの表示だけを返すことを確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 購読ビューの生成に失敗した編集を安全に再試行

developのbd105766から、改訂14の新しいVST3提案を初めて適用する際、ホストがセクション表示を生成できない場合を再現した。両SDKは編集の確定を拒否し、曲名・和声・セクションの既存の表示、作業中のOSTFP、保存済みのOSTFPを維持した。通知も発生しなかった。完全な表示を生成できる状態で同じ提案IDと改訂を使って再試行すると、改訂15が1回確定し、保存できた。以後の再送は拒否され、Undo保存で外部のZIPを完全に復元した。Windows VST3のCore単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は失敗・再試行・Undoの通知をVST3側の取得回数で照合する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## Undoで同じファイルに戻っても旧提案は失効したまま

developのae7dd9d7から、音声付きOSTFPの改訂12で取得した未適用のVST3提案を、同じZIPを復元したUndo改訂14で承認するケースを追加した。購読は有効なままだが、両SDKは旧改訂の提案を編集処理の呼び出し前に拒否し、保存先と通知を変えなかった。同じ購読で改訂14から取り直すと同じ提案バイトが返り、改訂15に保存できた。両SDKでWAVを含む全同梱ファイルが一致し、保存したUndoで外部のOSTFPを完全に復元した。Windows VST3のPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は新しい提案のビュー生成に失敗した場合の再試行を検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 両SDKの同期クライアントでUndo後の応答を検証

developの8ac2c393から、JavaScript・PythonのProjectSyncClientで曲名、和声、セクションを別々に購読し、改訂13の取得待ちをUndoの改訂14で更新した。各クライアントは旧改訂のビュー、復元後と同じ内容を持つ旧改訂の応答、他の購読から返った改訂14の応答を拒否した。待機中は取得済みとして表示に使えるビューを返さず、正しい購読の改訂14を受け取った時点で取得待ちを終了した。Windows VST3のCore単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次はUndoで同じ内容に戻った後も旧改訂の未確定提案を適用できないことを、この復旧経路で確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## Undo後に届く旧改訂の読み取り応答を拒否

developの9da4bc18から、Undoの改訂14を待つWindows VST3 Toolへ、まず実際の改訂13のビューを返し、次に復元済みの内容を改訂13として返した。曲名・和声またはセクションの各Toolは両方の応答を拒否して改訂14を要求し続け、正しい応答を受け取った時点で更新した。Windowsプローブの再ビルドと、JavaScript・Python併用の音声付きOSTFP試験が通過した。第三者DAWは未検証。正式リリースは保留。次は同じケースを両SDKのProjectSyncClientでも直接検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## Undoの通知が編集より先に届いたときの取得を確認

developの6f0fb532から、編集の改訂13を保留し、Undoの改訂14を先にVST3へ通知した。復元した表示内容は改訂12と同じだったが、各Toolは改訂14を1回取得した。取得の前後に改訂13の通知を渡しても追加取得はなかった。両SDKの記録を使用し、曲名・和声の購読を継続する場合と、和声をセクション購読に切り替えた場合の両方を検証した。Windowsプローブの再ビルド、Core単体、音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は通知に加え、遅れて返る旧改訂のビュー自体を拒否することを確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 購読切り替え失敗後の編集とUndoをVST3で再生

developの083354d9から、JavaScriptとPythonの通知記録を15段階に拡張した。未定義の購読範囲への切り替え拒否と保存では、Windows VST3 Toolの追加取得はなかった。既存の購読を通じて改訂13の編集と改訂14のUndoを知らせると、各Toolが対応するビューを1回ずつ取得した。曲名・和声と、切り替え済みのセクションの経路を確認した。Windowsプローブの再ビルドと音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は編集とUndoの通知を逆順で届け、内容が元に戻っていても新しい改訂を1回取得することを確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 購読の切り替え失敗時に既存の編集権限を維持

developの89b78ebaから、外部のOSTFPをUndoで復元した改訂12で、未定義の表示範囲への切り替えを試験した。両SDKは切り替えを拒否し、既存の購読で読み取りを続けられた。切り替え前に受け取ったVST3提案は、元の編集処理を1回だけ呼び出して改訂13として保存できた。再送は拒否され、Undoを保存すると外部のZIPを完全に復元した。保存したOSTFPは両SDKで全同梱ファイルが一致した。Windows VST3のCore単体・音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は切り替え失敗後の編集とUndoの通知をWindows VST3の取得回数で照合する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 旧購読のVST3編集提案を適用前に拒否する

developのb245fd6bから、音声付きOSTFPの復旧直後に、編集権限付きの和声購読でスケール提案を受け取り、その購読を同じ改訂10の読み取り専用セクション購読に切り替えた。両SDKは旧購読と切り替え先の両方からの適用を拒否し、編集処理の呼び出し、保存、通知はいずれも発生しなかった。編集権限のある別の購読で取り直した同じ内容の提案は保存できた。Windows VST3のJavaScript・Python併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は切り替え自体が拒否された場合に既存の編集権限と提案が有効であることを検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## SDKが発行したセクション購読をVST3で再生

developのf54b89b6から、JavaScriptとPythonのホストが改訂11で和声購読をセクション購読に切り替える経路を追加した。両ホストは旧購読の読み取りと通知の照会を拒否し、クライアントは待機中だった和声の応答と通知を受け付けなかった。両SDKが発行したセクションビューをWindows VST3で個別に再生し、改訂11で1回、Undoの改訂12で1回取得することを確認した。曲名側は既存の購読を継続した。Windows VST3のCore単体と、音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は旧購読にひも付いた未確定の編集提案も拒否されるかを同じ復旧経路で検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 和声の取得待ちで購読を解除する

developの33a4606bから、和声側が改訂11を待つ間に接続を解除するWindows VST3参照試験を追加した。解除された読み取り元は改訂11に追いついた後も取得を拒否した。旧通知は解除中と同じ改訂11の曲名への再接続後の両方で拒否され、元から曲名を購読していたToolの取得回数に影響しなかった。Undoでは両方の有効な曲名購読が新改訂を受け取った。Windowsプローブの再ビルドとJavaScript・Python併用の音声付きOSTFP試験が通過した。第三者DAWは未検証。正式リリースは保留。次はSDKホストが実際に発行したセクション購読のビューで同じ再接続を検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 和声の読み取り元が遅れても曲名側を更新

developの3397509dから、VST3の再生試験で和声の読み取り元だけを再読込の改訂10にとどめた。改訂11の通知後、曲名側は先に1回取得できた。和声側は旧改訂を返さず、遅れて届いた改訂10の通知の後も改訂11を要求した。読み取り元が追いつくと新しい通知なしで1回だけ取得した。JavaScript・Python双方の記録で再生し、Windows VST3プローブの再ビルド、Core単体、音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は待機中に和声の購読を取り消した場合を確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## 再読込と直後の編集の通知を逆順で再生

developのf8cb5abbから、`sdk/cpp/tests/tools_project_sync_vst3.cpp` のRedo復旧試験に順不同の再生を追加した。JavaScriptとPythonの記録を使い、スケール確定の改訂11を先に通知し、再読込の改訂10と改訂11の重複通知を渡した。曲名と和声の各VST3 Toolは改訂11を1回だけ取得し、取得後に届いた改訂10でも追加取得はなかった。Windowsプローブ再ビルドと音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は片方の読み取り元だけ改訂10に遅れた場合を確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## JavaScriptとPythonの通知を同じWindows VST3で照合

developのc5d2c852から、Python参照ホストが独立したSQLiteで実行した10段階の通知と曲名・和声のビューを記録した。JavaScriptの結果と比較し、改訂番号、通知の有無、JSONを読み取った値が全段階で一致した。両方の記録を個別にWindows VST3の2インスタンスに渡し、保存競合や保存のたびに取得回数が増えず、Redo・再読込・スケール適用・Undoで1回ずつ増えることを確認した。音声付きOSTFP試験はJavaScript単体とPython併用の両方が通過した。第三者DAWは未検証。正式リリースは保留。次は再読込とスケール適用の通知が遅れて届く場合を同じプローブで確認する。 [参照試験と図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## Redo後の競合と復旧をWindows VST3の取得回数で照合

developの34604bd0から、`examples/sdk/tools-editing/project-sync-saved.mjs` にJavaScript参照ホストの通知と購読ビューの記録を追加した。Windows VST3の2インスタンスで記録を再生し、曲名と和声の各インスタンスが接続時とRedo・確認済み再読込・編集適用・Undoで1回ずつ取得することを確認した。保存失敗・再試行・拒否された再読込・成功した保存で追加取得はなかった。C++プローブの再ビルドと、Pythonを併用したWindows VST3の音声付きOSTFP試験が通過した。第三者DAWとPythonの通知記録のネイティブ再生は未検証。正式リリースは保留。次は同じプローブにPythonの独立した記録を渡す。 [参照試験と図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## Redo後の保存競合から外部の保存版を読み込み直す

developのff4bf29eから、両SDKの参照試験で、通常の再読込と古い改訂への破棄確認を拒否した。改訂9の破棄を明示的に確認すると、先に保存されたOSTFPを改訂10として読み込み、既存の購読を維持して古いUndo・Redo履歴を終了した。新しいVST3提案を改訂11として保存した結果、別プロセスが設定した曲名とWAVを保持できた。JavaScriptとPythonで全同梱ファイルが一致し、Undo後の保存は外部のZIPをバイト単位で復元した。Windows VST3のCore単体・音声付きOSTFP・Python併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は競合時と再読込時の通知をWindows VST3側の実取得回数で照合する。 [参照試験と図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## Redo直後の保存競合を独立プロセスで検証

developの62bbecfaから、`examples/sdk/tools-editing/project-sync-saved.mjs` と `project_sync_reload.py` に、別プロセスが先にOSTFPを保存するケースを追加した。両SDKでSaveと再試行が拒否され、保存済み改訂8と作業中のRedo改訂9、曲名と和声の購読ビューが保たれた。失敗後の追加通知はなく、先に保存されたOSTFPはWAVを含む全同梱ファイルが一致した。Windows VST3の音声付きOSTFP試験が通過した。第三者DAWは未検証。正式リリースは保留。次は明示的な破棄と再読込の後に、新しいVST3提案を保存する。 [参照試験と図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## Undoで同じファイルに戻っても旧提案が失効したままであることを確認

developの9934a88fから、Windows VST3の音声付きOSTFP参照試験を拡張した。2回のUndoを保存して元のZIPと完全に一致した後も、JavaScriptとPythonの両SDKは一度も採用していない旧改訂の提案を拒否した。保存と通知は発生しなかった。Redoを2回行うと、曲名のみ、曲名とスケールの順で復元され、改訂6・7の購読ビューと保存後のZIPがそれぞれの保存時点と一致した。両SDKのSQLite併用試験が通過した。第三者DAWは未検証。正式リリースは保留。次は同じ2つの参照例でRedoの直後に外部保存が競合した場合を検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

## 提案の取得後に入ったホスト編集を保護する

developのd9dbaf5aから、`examples/sdk/tools-editing/project-sync-saved.mjs` と `project_sync_reload.py` を拡張した。承認を待つ間にホストが曲名を編集して保存すると、和声ビューと購読IDが同じでも両SDKは旧改訂の提案を拒否し、保存先と通知を変えなかった。新しい改訂のスコアからVST3に再依頼すると同じ提案バイトが返り、両SDKは曲名を維持してスケールを保存した。WAVを含む全同梱ファイルが両SDKで一致し、2回のUndoをそれぞれ保存すると曲名編集後と原本のZIPを完全に復元した。Windowsの参照VST3と独立SQLiteを使用。第三者DAWは未検証。SDKの正式リリースは保留。次はUndoで内容が同一に戻った際の未採用提案の失効とRedoを同じ参照例で確認する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

## 読み取り専用で再接続したVST3 Toolの提案を拒否する

developの51c11187から、Windows VST3の同じToolで、旧接続、読み取り専用の接続、編集権限付きの接続から同一のスケール提案を取得した。JavaScriptとPythonの両ホストは、読み取り専用の購読からの提案を拒否し、購読の差し替え後も旧購読の提案を拒否した。編集権限付きの購読から取得した提案だけが適用・保存され、両SDKで保存後の全同梱ファイルとUndo後のZIPが一致した。プローブを再ビルドし、C++単体、Core単体とWindows VST3の音声付きOSTFP試験が通過した。第三者DAWは未検証。SDKの正式リリースは保留。次は提案の取得後、承認前にホスト側で別の編集が入った場合を検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

## 再接続後のVST3提案をJavaScriptとPythonで照合

developのaecd3eecから、`examples/sdk/tools-editing/project_sync_reload.py` に、同じVST3提案をPythonで処理する経路を追加した。独立したSQLiteで、旧購読と採用済み提案が拒否され、追加の書き込みや通知が発生しないことを確認した。採用後のOSTFPはWAVを含む全同梱ファイルがJavaScript側と一致し、Undo保存後のZIPは両SDKで入力と一致した。Windows VST3の音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。SDKの正式リリースは保留。次は再接続時に読み取りだけ許可した場合の提案拒否と、編集権限を付け直した後の最初の適用を検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

## 再接続後に採用したVST3提案の再送とUndoを検証

developのf3ad3206から、`examples/sdk/tools-editing/project-sync-saved.mjs` で、採用済みのネイティブ提案IDを現在の改訂で再送した。Undoの前後ともSDKは再適用を拒否し、保存先や同期通知は増えなかった。Undoは新しい改訂を通知し、条件付き保存で編集前のOSTFPの全バイトを復元した。元の独立したチェックポイントにも変更はなかった。C++単体、Windows VST3、Core単体と音声付きOSTFPのPython併用試験が通過した。再接続した提案の処理はJavaScript側で検証し、Python側と第三者DAWでは未検証。SDKの正式リリースは保留。次は同じ提案をPythonの参照ホストにも渡して結果を照合する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

## 同じ改訂番号の旧接続と新しい接続の提案を区別する

developのbe285dd1から、`examples/sdk/tools-editing/project-sync-saved.mjs` と `sdk/cpp/tests/tools_project_sync_vst3.cpp` に、同じVST3 Toolを再接続してスケール編集を提案する試験を追加した。旧接続と新しい接続はともに改訂1で、提案のバイト列も同じだった。失効した購読の提案は、書き込みや通知を発生させずに拒否された。新しい購読の提案は適用・保存でき、保存済みOSTFPのスケールとWAV、元のチェックポイントの維持を確認した。C++単体、Windows VST3、Core単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。SDKの正式リリースは保留。次は同じ提案を繰り返し適用できないこととUndoによる原本の復元を検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

## 再接続後の最初の編集をVST3 Toolで読む

developの6b356443から、再接続先で編集した曲名をWindows VST3プローブへ渡した。旧接続の改訂4の通知が届いても、新しい接続のToolは改訂2の曲名を一度だけ取得した。同じ通知の再送では取得は増えず、元のセッションと別プロジェクトのToolも更新されなかった。LLVM-MinGWでプローブを再ビルドし、C++単体、Core単体、音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。SDKの正式リリースは保留。次は再接続したToolの編集提案をホストへ渡し、旧接続から届く提案と区別する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

## VST3の読み取り待機中に接続を失効させる

developのf3b86388から、`examples/sdk/tools-editing/project-sync-saved.mjs` と `sdk/cpp/tests/tools_project_sync_vst3.cpp` で、改訂4を待つToolを切断し、保存済みOSTFPの新しいセッションへ接続した。旧通知を再接続の前後で破棄し、読み取り元が改訂4に追いついた後も旧接続は取得を拒否した。新しい購読は曲名を改訂1から取得し、JavaScriptの購読側は遅れて届いた旧表示データを拒否した。ほかのToolの取得回数は変わらなかった。LLVM-MinGWでプローブを再ビルドし、C++単体、Core単体、音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。SDKの正式リリースは保留。次は再接続先の編集による改訂2の取得も実VST3で検証する。 [図と参照試験](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

## VST3の読み取り元が遅れても要求改訂を保持する

developのe936e23bから、Windows VST3のセクション表示用の読み取り元を改訂2に留めた状態で、Toolに改訂3の通知を届けた。最初の読み取りでは表示を返さず、別プロジェクトのToolは通常どおり取得できた。その後に改訂2の通知が届いても要求が下がらず、読み取り元が追いつくと改訂3の追加通知なしで一度だけ取得した。LLVM-MinGWで試験を再ビルドし、C++単体、Core単体、音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。SDKの正式リリースは保留。次は読み取りの待機中に接続を切り替え、以前の要求改訂が新しい接続に残らないことを確認する。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

## 順不同のVST3通知でも各OSTFPの最新改訂を取得する

developのa5f3bd5fから、`examples/sdk/tools-editing/project-sync-saved.mjs` と `sdk/cpp/tests/tools_project_sync_vst3.cpp` で、独立した2つのOSTFPセッションに改訂2・3を作った。Windows VST3のToolへ、逆順と重複、別プロジェクト、失効した接続の通知を交ぜて届けた。各Toolは改訂3を一度だけ取得し、遅れて届いた改訂2では再取得しなかった。JavaScriptのクライアントでも中間改訂と同じ改訂番号の別プロジェクトの表示を拒否した。プローブを再ビルドし、C++単体、Core単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。SDKの正式リリースは保留。次は読み取り元が要求改訂に追いついていない場合の再取得を検証する。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

## 別プロジェクトのVST3 Toolに通知が混ざらないことを確認

developの5f415dd0から、音声付きOSTFPのWindows参照試験に、別のOSTFPセッションに接続する3つ目のVST3 Toolを追加した。2つのプロジェクトの通知を相手側の処理へ渡しても拒否され、JavaScript側でも別の購読の表示データを拒否した。3つ目のToolは自分のプロジェクトの編集でだけ表示を更新し、元の2つのToolは追加で取得しなかった。LLVM-MinGWでプローブを再ビルドし、C++単体、Windows VST3、Core単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。SDKの正式リリースは保留。次は、各プロジェクトの通知が前後して届く場合も取得先の改訂が戻らないことを検証する。 [図と参照コード](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

## C++参照ホストでToolごとの通知振り分けを共通化

developの13d575e4から、`sdk/cpp/tests/tools_project_sync_reference_host.hpp` に、Toolごとに保留通知を接続へ紐付ける参照処理を追加した。別Tool宛て、旧接続宛て、切断中の通知を破棄し、接続変更に失敗しても元の接続を維持した。Windows VST3の試験では、一方の閲覧範囲を差し替えても、もう一方に宛てた有効な通知が届いた。LLVM-MinGWでプローブを再ビルドし、C++単体、Windows VST3、Core単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。SDKの正式リリースは保留。次は別プロジェクトにつないだ3つ目のネイティブToolを追加し、通知が混ざらないことを照合する。 [図と参照コード](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment)

## 保存済みOSTFPへの再接続で旧セッションの通知を破棄する

developの83f3453dから、保存後にセクション表示のVST3 Toolを切断し、同じOSTFPをSQLiteから開き直した新しいセッションへ接続した。以前の改訂9の保留通知は破棄され、新しい購読は改訂1のセクションを取得した。失効した読み取り元は取得を拒否し、曲名を読むToolは元の接続で追加取得も発生しなかった。LLVM-MinGWで試験実行ファイルを再ビルドし、C++単体、Windows VST3、Core単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。SDKの正式リリースは保留。次は `sdk/cpp/tests/tools_project_sync_vst3.cpp` の通知振り分けを再利用できる参照ホストの処理にまとめ、2つのToolの接続が独立していることを確認する。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

## OSTFP再読込後にVST3 Toolの閲覧範囲を差し替える

developのfddcf961から、`examples/sdk/tools-editing/project-sync-saved.mjs` と `sdk/cpp/tests/tools_project_sync_vst3.cpp` で、再読込直後に一方のToolの閲覧範囲を選択ノートからセクション情報へ切り替えた。Windows試験用ホストは同じ改訂に残っていた旧接続の通知を破棄し、失効した読み取り元は追加取得を拒否した。JavaScriptの購読側も旧購読の応答を拒否した。セクションの購読では曲名を編集できず、曲名を読むToolは元の購読を継続した。次の編集で各Toolが一度だけ更新され、保存では追加取得がなかった。LLVM-MinGWの再ビルド後、C++単体とWindows VST3、Core単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。SDKの正式リリースは保留。次は保存後に別のプロジェクトへ接続し、旧プロジェクトの保留通知を検証する。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

## 再読込後の編集と保存でVST3 Toolの取得回数を照合

developの671005b0から、音声付きOSTFPの再読込後に曲名を編集し、条件付きで保存する工程をWindows VST3試験に追加した。編集で2つのToolはそれぞれ一度だけ新しい改訂を取得し、保存では追加の通知や取得はなかった。保存後に別のSQLite接続から読み直した曲名と選択ノートは編集時のビューと一致した。ネイティブの試験実行ファイルを再ビルドし、C++単体、Core単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。SDKの正式リリースは保留。次は再読込後に一方のToolの読み取り範囲を切り替え、古い応答が新しい購読に届かないことを確認する。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

## 破棄・再読込後の音声付きOSTFPを2つのVST3 Toolで確認

developのc2b3444eから、`examples/sdk/tools-editing/project-sync-saved.mjs` と `sdk/cpp/tests/tools_project_sync_vst3.cpp` を拡張した。JavaScriptの外部セッションが生成した再読込前後のビューを、Windows VST3の試験用モジュールの2インスタンスへそれぞれの読み取り範囲で渡した。曲名の変更と選択ノートの維持を確認し、古い改訂の応答は両Toolが拒否した。同じ改訂を繰り返し読んでも読み取り元への追加取得はなかった。LLVM-MinGWで試験実行ファイル、ローダー、モジュールを再ビルドし、C++単体、Core単体と音声付きOSTFPのPython併用試験が通過した。第三者DAWは未検証。SDKの正式リリースは保留。次は再読込後の編集と保存の通知を区別して確認する。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

## 同じOSTFPへの複数の保存操作の記録を分ける

developのf673bb48から、同じSQLite改訂を条件に、同一のZIPを保存しようとする2つの操作を別々に記録した。どちらを先に再試行しても、確定した操作だけに保存記録が付き、残る操作は競合となった。確定済みの操作を再試行しても保存改訂とWAVは変わらなかった。Node.js単独とPython併用のプロセス間試験が通過し、Pythonは先に確定する側と競合する側の両方を確認した。第三者DAWと通常ファイルでの復旧は未検証。SDKの正式リリースは保留。次はWindows VST3参照試験で、明示的な破棄と再読込後の表示を複数のToolから照合する。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

## 保持したOSTFPの保存再試行を両SDKで照合する

developの7c456b15から、PythonでJavaScriptが作成した事前記録と保持済みZIPを読み、元の操作を再試行する経路を追加した。確定、確定済み記録の取得、競合、異なる有効なZIP、候補ZIPなしの5ケースで、両SDKの保存結果、現在のZIP・WAVの識別情報が一致した。ZIPなし・識別情報不一致では保存を書き込まず、事前記録も維持した。Node.js単独とPython併用の参照試験が通過した。次は同じOSTFPに対する未確認の保存操作が複数ある場合に、操作ごとの事前記録と保存結果が混ざらないことを確認する。第三者DAWと通常ファイルでの復旧は未検証。SDKの正式リリースは保留。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

## 保持したOSTFPで停止した保存を再試行する

developのde264403から、`examples/sdk/daw-extensions/shared-session-processes.mjs` に、保存候補のZIPを事前記録とは別に保持して明示的に再試行するケースを追加した。別のJavaScriptプロセスが候補の識別情報を照合し、元の操作IDと保存改訂を指定した。保存先が同じなら一度だけ確定し、すでに確定済みなら元の記録を返し、別の保存が先行していれば競合になった。同じ操作を繰り返しても改訂は進まず、いずれのWAVも原本と一致した。Node.js単独とPython併用の参照試験が通過した。Pythonによる再試行、第三者DAWと通常ファイルでの復旧は未検証。SDKの正式リリースは保留。次はPythonで同じ事前記録を使って再試行し、候補の識別情報が一致しない場合にも書き込みを拒否することを確かめる。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

## Pythonが停止した音声付きOSTFPの保存をJavaScriptで判定する

developの904e84c6から、`examples/sdk/daw-extensions/reopen_shared_ostfp.py` でPythonが保存の事前記録を作成し、SQLiteで確定する直前または直後に終了する経路を追加した。元の管理役がJavaScriptとPythonの各場合に、別の保存の前後も含めた8ケースで、両SDKの復旧判定、元の保存改訂、現在のZIPとWAVが一致した。Node.js単独とPython併用のプロセス間試験が通過した。第三者DAWと通常ファイルの復旧は未検証。SDKの正式リリースは保留。次は停止前と同じ保存候補を別に保持していた場合、明示的な保存再試行が重複や上書きを起こさないことを確認する。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

## 停止後のOSTFP復旧結果をJavaScriptとPythonで照合

developの2575951eから、`examples/sdk/daw-extensions/reopen_shared_ostfp.py` にJavaScriptが書いた事前記録の照会を追加した。保存確定の前後で停止させ、別の管理役が保存する前後も含めた4ケースで、元の操作の確定・未確認と保存改訂、現在の曲名とSQLite改訂、ZIPとWAVのSHA-256・バイト長が両SDKで一致した。照会後も事前記録と現在の保存は同じだった。Node.js単独とPython併用のプロセス間試験が通過した。第三者DAWと通常ファイルの復旧は未検証。SDKの正式リリースは保留。次はPythonが事前記録を書いて停止し、JavaScriptが復旧する逆方向の試験を追加する。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

## 管理プロセスが停止した後に音声付きOSTFPを復旧する

developのdd428a29から、`examples/sdk/daw-extensions/shared-session-processes.mjs` で音声付きOSTFPの保存確定前と確定後に管理プロセスを終了させた。別のプロセスがSQLiteの事前記録を読み、元の操作が確定したかを判別した。さらに別の管理役が同じ内容を保存しても元の操作が未確認のままであることと、新しい内容を保存しても確定済みの元の記録が残ることを確認した。再読込と照会で保存先は変わらず、WAVは原本とバイト単位で一致した。CoreとOSTFPのプロセス間参照試験を実行し、Pythonを組み合わせた既存のOSTFP競合復旧も通過した。第三者DAWと通常ファイルでの復旧は未検証。SDKの正式リリースは保留。次は同じ事前記録をPythonで読み直して結果を照合する。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops)

## 別言語の管理役が先に保存した場合の競合復旧

developのcaf87a51から、Pythonが音声付きOSTFPを編集中に、別のJavaScript管理役が曲名を保存するケースを追加した。Pythonの古い改訂での保存は拒否され、手元の編集と先に保存したOSTFPが両方残った。明示的な破棄と再読込のあと、Pythonは新しい改訂を使って保存した。別のJavaScript管理プロセスで、3件の確定済みの保存記録と、拒否された操作の記録がないこと、曲名、セクション位置、ZIPとWAVの識別情報を照合した。両方のプロセス間参照手順が通過した。第三者DAWと通常ファイルでの復旧は未検証。SDKの正式リリースは保留。次は音声付きOSTFPの保存応答を受け取る前に管理プロセスが停止した場合、再起動後に保存記録とWAVを照合する。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

## Pythonで編集・保存したOSTFPをJavaScriptに戻す

developの8286fe58から、`examples/sdk/daw-extensions/reopen_shared_ostfp.py` でJavaScriptから引き継いだSQLite改訂を条件に曲名を変更・保存した。新しいJavaScript管理プロセスでZIPの識別情報、新しい曲名、元のセクション位置、WAVのSHA-256とバイト長、両方の保存記録を照合した。元の購読IDは新しいセッションで拒否された。Node.js単独とPythonを組み合わせたプロセス間試験が通過した。第三者DAWと通常ファイルでの復旧は未検証。SDKの正式リリースは保留。次はPythonが同じチェックポイントを引き継いだあと、別のJavaScript管理役が先に保存するケースを検証する。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

## JavaScriptからPythonへ、保存済みOSTFPを引き継ぐ

developのb4498772から、`examples/sdk/daw-extensions/reopen_shared_ostfp.py` を追加した。別のPython管理プロセスがJavaScriptの競合復旧後に保存されたSQLiteを開き、ZIPとWAVのSHA-256・バイト長、保存先の改訂、操作IDに対応する保存結果を照合した。タイトルとセクション位置は新しい購読で読み出せ、元の購読IDは拒否された。SQLiteの保存改訂は変わらなかった。Node.jsのみとPythonを使う参照手順の比較が通過した。次はPythonで引き継いだ改訂を条件に新しい編集を保存し、JavaScriptでその結果を読み直す。第三者DAWと通常ファイルの復旧は未検証。SDKの正式リリースは保留。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

## 独立プロセスで音声付きOSTFPの競合復旧と再起動を検証

developの84cc65e3から、`examples/sdk/daw-extensions/shared-session-processes.mjs` に音声付きOSTFPの競合復旧を追加した。エディターとエフェクトを別のNode.jsプロセスとして起動し、管理役が手元の改訂を確認して破棄・再読込したあとも両者の購読が有効で、古い応答だけが拒否されることを確認した。クライアントからの破棄要求は拒否された。次の条件付き保存ではWAVが保持され、別の管理プロセスで同じZIPを開き直して新しい購読を発行した。プロセス間の参照試験とWindows VST3の音声付きOSTFP両SDK比較が通過した。第三者DAW、通常ファイルの競合復旧と、同じDBをPython管理プロセスで引き継ぐ試験は未実施。SDKの正式リリースは保留。次は同じSQLiteをPythonで開き、ZIP、保存先の改訂、閲覧範囲、WAVを照合する。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

## 競合後に手元の編集を明示的に破棄して再読込する

TypeScriptビルド、JavaScript 83件とPython 72件のテスト、API索引の再生成と照合が通過した。

developのf0bef2eaからTypeScript/JavaScriptとPythonの外部セッションに明示的な破棄・再読込APIを追加した。古い確認やビュー生成の失敗では手元の編集と履歴を保護した。破棄と再読込の成功後は既存の購読に通知し、次の保存に読み取ったSQLiteの改訂を使用した。Windows VST3のCore単体と音声付きOSTFPの比較が通過し、5つのOSTFPで同梱ファイルが両言語で一致した。第三者DAWと通常ファイルでの復旧は未検証。SDKの正式リリースは保留。次は `examples/sdk/daw-extensions/shared-session-processes.mjs` で独立プロセスのクライアントを使って同じ操作を検証する。 [図と実行例](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

## 同じOSTFPを保存した別の操作と元の保存を区別する

developの6f20122fから、JavaScriptとPythonで、元の保存がSQLiteに届かず別の操作が同じZIPバイト列を保存するケースを追加した。別の操作の記録は見つかり、元の操作は照会でも同じ操作IDでの再試行でも未確定だった。再試行は保存済みデータと手元の編集を保ち、同期通知を出さなかった。Undoは元のバイト列を復元したが新しい改訂を発行するため、現行SDKは明示的な再読込を引き続き拒否した。Windows VST3のCore単体と音声付きOSTFPの両SDK比較が通過した。第三者DAWと通常ファイルの復旧は未検証。SDKの正式リリースは保留。次は両SDKの外部セッションで、管理役が明示的に手元の編集を破棄して再読込する操作を定義・実装する。 [保存結果の照会図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

## 音声付きOSTFPの再読込に失敗した場合の再試行

developの285ceb77から、両SDKの参照例でビューの生成失敗を再現した。手元の改訂、既存ビュー、保存条件が保たれ、外部のファイルにも変更はなかった。再試行が成功してから新しい保存条件を引き継いだ。Windows VST3のCore単体と音声付きOSTFPの両SDK比較が通過した。第三者DAWと通常ファイルの復旧は未検証。SDKの正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` で、別の操作が同じバイト列を保存した場合に未確定の保存を成功扱いしないことを確認する。 [再読込の図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

## 新しい保存のあとでも元の保存結果を確認する

developの5508eff6から、JavaScriptとPythonの音声付きOSTFP参照例で、保存応答を破棄した直後に別接続で異なる曲名を保存した。照会では元の操作の改訂を確認でき、SQLiteには新しい方のファイルが残った。新しい曲名は明示的な再読込で表示された。両言語で4つのOSTFPスナップショットの全同梱ファイルがバイト単位で一致し、Windows VST3のCore単体と音声付きOSTFPの試験が通過した。第三者DAWと通常ファイルの復旧は未検証。SDKの正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` で再読込時にビューの生成が失敗した場合、SQLiteの改訂を維持して再試行できることを確認する。 [保存結果の照会図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

## 再読込後に失われた保存応答をSQLiteで確認する

developの441674cdから、JavaScriptの参照例で音声付きOSTFPを再読込したあとの最初の保存応答を破棄し、応答が失われた状況を再現した。別のSQLite接続から操作ID・保存前の改訂・書き込んだバイト列を指定して保存結果を照会し、再書き込みや追加の同期通知なしで、保存済みの改訂と内容を確認した。Windows VST3のCore単体とPython比較付きOSTFPの試験が通過した。Python側での応答消失、競合相手が次の改訂を確定した後の照会、第三者DAW、通常ファイルでの復旧は未検証。SDKの正式リリースは保留。次は `examples/sdk/tools-editing/project_sync_reload.py` に応答消失を追加する。 [保存結果の照会図](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

## 音声付きOSTFPの再読込と保存競合を両SDKで照合

developのa55eefa2から、`examples/sdk/tools-editing/project_sync_reload.py` を追加した。JavaScriptとPythonが別々のSQLiteで、外部の曲名変更を再読込して保存し、同じバイト列で保存先の改訂だけが進んだ場合も次の保存条件に引き継いだ。その後の競合では手元の編集と先に保存されたファイルを保持した。保存済み・未保存・競合相手が保存した3つのOSTFPで、WAVを含む全ZIPメンバーの名前と内容が一致した。Windows VST3参照例のCore単体と音声付きOSTFPの両方が通過した。第三者DAWと通常ファイルの保存復旧は未検証。SDKの正式リリースは保留。次は `examples/sdk/tools-editing/project-sync-saved.mjs` で再読込後の保存応答を失うケースを追加し、SQLiteの保存結果を照会する。 [図と試験手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

## OSTFPの再読込でSQLiteの改訂を保存条件に引き継ぐ

developのccdd9bc2から、音声付きOSTFPの参照例を拡張した。他の接続が保存した曲名を読み直し、そのSQLite改訂を使って次の保存が成功した。同じバイト列で保存先の改訂だけが進んだ場合は、同期通知を出さず保存条件を更新した。さらに別の接続が先に保存すると、手元の編集と、音声素材を含む外部保存の両方を保持した。Core単体とPython比較付きOSTFPの参照試験が通過した。次はPythonでも同じ再読込と競合を照合する。第三者DAWは未検証。SDKの正式リリースは保留。 [図と試験手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward)

## 未保存編集を保護し、外部の保存内容を明示的に再読込

developのb268f869から、JavaScriptとPythonの共有セッションに再読込APIを追加した。未保存・古い改訂は拒否し、同じバイト列では通知も履歴も変わらない。新しい保存内容を取り込むと既存の購読に新改訂を知らせ、以前のUndo履歴を終了する。SQLite参照例で、ビュー生成失敗時の状態維持と、再読込した内容を基準に次の保存が成功することを検証した。TypeScriptビルド、JavaScript 83件・Python 72件のテスト、独立プロセス例とWindowsの素材付きOSTFPの保存競合試験、4言語のAPI照合が通過した。次は音声付きOSTFPで再読込と保存先の改訂トークンを連携する。実DAWと一般ファイルは未検証。SDKの正式リリースは保留。 [図とAPI](../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

## OSTFPの保存競合を検出し、同期の余分な通知を防ぐ

developの020b36ebから、音声付きOSTFPの参照例に別のSQLite接続からの先行保存を追加した。古い管理役の保存、再試行、Undo後の保存はすべて拒否され、先に保存したパッケージはバイト単位で保持された。同期通知は実際のRedoとUndoでだけ増え、失敗した保存では改訂も通知も増えなかった。Core単体とPython比較付きOSTFPの参照例が通過した。次は未保存の編集を保護したうえで、外部の保存内容を明示的に読み直すSDK操作を検証する。第三者DAWは未検証。SDKの正式リリースは保留。 [OSTFPの試験手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

## 音声素材付きOSTFPの保存とUndoを両SDKで照合

developの8baa818dから、JavaScriptとPythonの参照ホストが同じWindows VST3へ独立にスケール編集を依頼し、別々のSQLiteへ保存する比較を追加した。依頼内容と提案バイト列、保存済みZIP内の全ファイルが一致し、どちらもUndo後に元のZIPを復元した。実VST3の同期に使ったのはJavaScript側の再読込データ。Core単体と音声付きOSTFPの参照例、および既存のネイティブEditing Profile試験の30ケース・60結果が通過した。次は素材付きOSTFPの保存競合と同期通知を確認する。第三者DAWは未検証。SDKの正式リリースは保留。 [手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

## 音声素材付きOSTFPでVST3の編集・同期・Undoを検証

developのc2d79b19から、WindowsのVST3試験を `examples/sdk/mixer-sends/two-sends.ostfp` に広げた。提案で追加したスケールを保存して別接続から読み直し、ManifestとProduction Sessionの参照ハッシュを照合した。同梱WAVのバイト列、素材IDの結び付き、オーディオ区間とミキサー設定を保持し、Undo後にZIP原本と完全一致した。Core単体とOSTFPの両方でネイティブ同期試験が通過した。次はPython参照ホストでも同じ素材付きOSTFPを編集・保存し、両言語の結果を照合する。実DAWは未検証。SDKの正式リリースは保留。 [図と手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

## 実VST3の提案をCore保存・Undo・同期につなぐ

developの2f631639から、共通提案インターフェースで試験用VST3にスケール追加を依頼し、返された提案を保存・Undo・Project Sync試験で使った。古い改訂での再適用を拒否し、保存後のスケールとUndo後のCoreの原本一致を確認した。同期試験の2インスタンスは提案取得とは別に起動した。再ビルドしたローダーとVST3で、Editing Profileの30ケースを2つの参照ホストで実行し、60結果が通過した。次は同じ同期試験を素材付きOSTFPに広げ、Manifestと変更対象外の同梱データを照合する。第三者DAWは未検証。SDKの正式リリースは保留。 [図と再現手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

## 保存したCoreの編集とUndoを実VST3のビューで照合

developの3c7765aaから、Coreにスケールを追加し、SQLiteに保存して別接続から読み直した。試験用VST3の2インスタンスに保存済みスコアのビューを渡し、購読を絞った側は選択ノートだけを、もう片方は和声の変化を受け取った。Undo後に保存・再読込したCoreは編集前のバイト列と一致した。LLVM-MinGWで実行ファイルと試験用VST3を再ビルドし、既存の同期試験と保存済みスコアの試験を実行した。次は同じVST3の共通提案インターフェースからスケール編集を受け取る。実DAWでは未検証。SDKの正式リリースは保留。 [図と再現手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-views-from-a-saved-edit-and-undo)

## 別プロセスの参加者を接続したまま購読を差し替え

developの2388fb69から、JavaScriptのSQLite参照例で、編集中の参加者を接続したままセクション情報の読み取り専用へ変更した。同じ通信経路からの旧購読による読み取り・通知・編集と、別の参加者による新しい購読IDの利用を拒否した。Undo後は、遅延した曲名の応答を退け、許可されたセクションだけを再取得した。SQLiteの保存改訂は進まなかった。JavaScriptの独立プロセス試験が通過した。次はWindowsのVST3参照試験を保存済みスコアから得たビューと接続する。第三者DAWは未検証。SDKの正式リリースは保留。 [図と手順](../examples/sdk/daw-extensions/README.md#connect-independent-participants)

## SDKで読み取り範囲と編集権限を同時に切り替え

developのe56fcf78から、JavaScriptとPythonのProject Syncホストと共有セッション管理役に購読差し替えAPIを追加した。SQLiteに保存した曲名を再読込した後、編集許可をセクションの読み取り専用へ切り替えた。旧購読による参照・通知・編集を拒否し、Undo後には遅延した曲名の応答を捨ててセクションだけを再取得した。無効な範囲を指定すると切り替え前の購読が維持された。TypeScriptビルド、JavaScript 83件とPython 72件のテスト、両言語の参照例、4言語のAPI資料の照合が通過した。第三者DAWは未検証。次は別プロセスの参加者を接続したまま差し替えを検証する。SDKの正式リリースは保留。 [図と手順](../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

## 実VST3の購読を切り替えたときに旧通知を破棄

developの3f421ebfから、WindowsのVST3参照試験に、旧プロジェクトの改訂4の通知を待機させたまま、新しいプロジェクトの読み取り許可へ切り替えるケースを追加した。ホストが旧通知を破棄し、失効済みの読み取り元が取得を拒否した。Toolは新しいセクション情報を改訂1で読み、改訂2の通知後に更新した。LLVM-MinGWで再ビルドした実VST3とC++の単体試験が通過した。第三者DAWは未検証。実ホストの制御経路、保存、Undoを使った相互運用確認が残る。SDKの正式リリースは保留。 [通知の流れと再現手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

## 管理役が停止しても保存前の記録から結果を照会

developの51072729から、JavaScriptとPythonでSHA-256とバイト長を使う保存記録照会を追加した。保存前に操作情報をSQLiteへ記録し、JavaScriptの管理役を確定直前または直後に停止させて、別プロセスで復帰を検証した。確定済みなら元の保存改訂を取得でき、記録のない操作は、別の管理役が後から同じバイト列を保存しても未確認のままだった。TypeScriptビルド、両言語の対象テストと相互照会例、JavaScriptのプロセス間例を実行した。実DAWと一般ファイルの保存復帰は未検証。次は `sdk/cpp/tests/tools_project_sync_vst3.cpp` のネイティブ読み取り・同期試験で、許可範囲の差し替えを確認する。SDKの正式リリースは保留。 [図と手順](../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

## JavaScriptとPythonで同じSQLiteの保存記録を照合

developのcc5d0a7dから、JavaScriptとPythonの別プロセスが同じSQLiteファイルを順に開く実行例を追加した。同じスコアを異なる操作IDで保存し、両方向で相手の保存改訂を確認した。操作を同じ内容で繰り返しても保存先の改訂は2のままだった。実DAWと一般ファイルの保存復帰は未検証。次は `examples/sdk/daw-extensions/shared-session-processes.mjs` で保存前に操作情報を永続化し、応答を受け取る前に管理役が停止しても保存を照会できるか検証する。SDKの正式リリースは保留。 [図と手順](../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

## 保存応答を失ってもSQLiteの操作記録から確定を確認

developの1dc96a70から、JavaScriptとPythonのSQLiteアダプターに、チェックポイントと保存操作の記録を同時に確定する機能を追加した。JavaScript参照例では応答を落とし、書き込みを再送せず1回の照会で元の保存を確認した。別の管理役が後から保存しても、その操作の改訂を参照できた。両言語で操作IDの不一致と記録作成失敗時の一括ロールバックを検証した。TypeScriptビルド、JavaScript 83件・Python 72件と4言語のリファレンス照合が通過した。実DAWと一般ファイルは未検証。次はJavaScriptとPythonで同じSQLiteファイルを開き、保存操作の記録を相互に照合する。SDKの正式リリースは保留。 [図と手順](../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

## 管理役が同じ保存先を使うときの上書き競合を検証

developの5f856bc8から、別の管理役がSQLiteに先に保存すると、古い管理役による上書きを拒否する試験を追加した。別プロセスがスコアを元のバイト列へ戻した後も、保存先の改訂が先に進んでいるため競合を検知した。編集中の改訂3と保存先の新しい内容・改訂はいずれも保持された。JavaScriptの独立プロセス例と両言語の共有セッション例を実行した。実DAWと一般ファイルの条件付き保存は未検証。次は保存確定直後の応答喪失を再現し、再送前に保存済みかを確認する。SDKの正式リリースは保留。 [図と手順](../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

## 管理役の再起動後に保存済みスコアから復帰

developの452f9f8eから、JavaScriptの共有セッション例を別々の管理役プロセスで実行した。SQLiteに保存した改訂2のスコアをバイト単位で復元し、保存していない改訂3の編集は復帰後に現れなかった。旧購読IDを拒否し、新しい購読で改訂1から開始した。復帰前後でSQLiteの改訂は同じだった。JavaScriptのプロセス間例と両言語の既存の共有セッション例が通過した。実DAWは未検証。次は同じSQLite保存先を開いた別の管理役が先に保存した場合の競合を確認する。SDKの正式リリースは保留。 [図と手順](../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

## DAW拡張機能の共有セッションを独立プロセスで検証

developの0a728950から、JavaScriptの参照例で編集側とエフェクト側を別プロセスに分けた。エフェクト側は曲名編集後にセクション時刻だけを最新改訂で読み直し、別のプロセスの購読IDによる取得、未許可の編集、遅延した旧ビューは拒否された。セッションを開き直すと新しい購読が必要になった。JavaScriptのプロセス間試験と、両言語の既存の共有セッション例を実行した。新セッションはメモリ内で開き直した。次は管理役を別プロセスで再起動し、SQLiteの保存済みスコアから復帰を検証する。実DAWと正式リリースは保留。 [図と手順](../examples/sdk/daw-extensions/README.md#connect-independent-participants)

## 取消応答を失っても状態照会で受付を復元

developのeb613209から、TypeScript／JavaScriptとPythonの接続SDKに、提供元が記録した取消受付を返す項目を追加した。JavaScriptは認証付きローカルHTTP、Pythonはローカルアダプターで、SQLite保存直後の応答喪失を再現した。再接続後の照会で受付が分かり、生成や取消は再送されず、保存先の改訂も変化しなかった。TypeScriptビルド、Generation ExchangeのJavaScript 9件・Python 5件、両言語のAI接続例3本ずつを実行した。実サービス、実DAW、分散保存先は未検証。次は `examples/sdk/daw-extensions/shared-session.mjs` の参加者を独立プロセスに分けて検証する。SDKの正式リリースは保留。 [図と手順](../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

## 復帰した生成ジョブの状態照会と取消を認証付きHTTPで検証

developの6a906c54から、JavaScript参照提供元に状態照会と取消の経路を接続した。取消権限なし・範囲外・別利用者を拒否し、SQLiteへの書き込み直前に失効した場合も改訂が変わらないことを確認した。有効な取消では受付を記録し、処理側が確定した後の照会で初めて `cancelled` が返った。両言語の再起動例とGeneration Exchangeのテストを実行した。実サービス・実DAW・分散保存先は未検証。次はSQLiteへの取消保存後に応答を喪失させ、再認可後の状態照会で受付を復元できるか検証する。SDKの正式リリースは保留。 [図と手順](../examples/sdk/daw-extensions/README.md#check-and-cancel-the-recovered-job)

## 認証付きHTTPで再起動後の生成ジョブに復帰

developの31a2f7cfから、TypeScript／JavaScriptとPythonの提供元用SDKに復帰認可を確認するコールバックを追加した。TypeScriptのビルド、Generation ExchangeテストのJavaScript 9件・Python 5件、両言語の再起動例が通過した。JavaScriptのローカルHTTPでは、新しい認可で同じジョブを取得し、期限切れ、照会中の失効、別の提供元・曲の範囲・利用者、異なる依頼バイト列を拒否した。復帰による再送とSQLiteの改訂変化はなかった。実サービスの認証と実DAWは未検証。次は `examples/sdk/daw-extensions/generation-ai-restart.mjs` に認証付きの状態照会と取消を接続し、失効後に取消が保存されないことを確かめる。SDKの正式リリースは保留。 [図と手順](../examples/sdk/daw-extensions/README.md#authenticated-recovery-over-http)

## クライアント再起動後も生成依頼を再送せずに復帰

developの55969c55から、送信前に依頼の識別情報を保存し、新しい認可と元のバイト列で既存ジョブを照会するSDK機能を追加した。TypeScript／JavaScriptとPythonの例は別々のクライアントプロセスを起動して、受理応答を失っても二度目の送信や保存先の更新なしで同じジョブへ戻れることを確認した。認証主体や送信バイト列が異なる復帰と、保存済みの依頼の二重送信は拒否された。次は、認証付き搬送で失効と再認可を検証する。SDKの正式リリースは保留。 [図と手順](../examples/sdk/daw-extensions/README.md#resume-after-a-client-process-restart)

## APIリファレンスの一覧を表に統一

developの32f69639から、TypeScript、JavaScript、Python、C++、Rustの分類別・A–Z・分野別ページのAPI一覧を、API名・使う場面・得られるものの表に統一した。公開メンバーと宣言への索引も表にした。4言語の閲覧版を再生成し、GFMで分類別とA–Zの説明が一致することを確認した。日本語版のLite分類をPC幅とモバイル幅で描画した。今回の変更は資料と生成処理のみ。SDKの開発はAI接続のプロセス再起動からの復帰を継続する。 [APIリファレンス](../sdk/reference/README.ja.md)

## 受理応答を失った生成依頼を再送せずに復帰

developの7dd51505から、TypeScript／JavaScriptとPythonに保存済みのSubmissionを読み取り専用で照会する経路を追加した。SQLite参照提供元が依頼を受理した直後に応答を落とし、再接続後に同じジョブへ復帰した。元のSubmitと異なる内容・別依頼者・別メッセージの応答を拒否し、復帰時に二度目のSubmitも保存先の更新も発生しないことを確認した。次はクライアントの再起動後に認可と依頼の対応を復元する手順。実サービスと実DAWでの接続は未検証。SDKの正式リリースは保留。 [復帰の図と再現手順](../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

## SDKのAI接続管理をGeneration Exchange 1.1へ接続

developのc30c1448から、TypeScript／JavaScriptとPythonに固定Submit用アダプターを追加。SQLiteの参照提供元で実メッセージを使い、承認済みバイトとの不一致、別の応答ID・依頼者の拒否、再接続後の再送防止、取消拒否・受付・確定の区別を両言語で確認した。実サービスの認証、ネットワーク搬送、実DAWと管理役の再起動は未検証。次は参照例で、受理後に応答を失った依頼を同じ仕事として確認する手順を検証する。SDKの正式リリースは保留。 [メッセージの流れと再現手順](../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

## OverviewのAI接続図とSDKの共通接続管理

developの6788d9a5から、Overview冒頭に4言語のAI接続図へのリンクを置き、TypeScript／JavaScriptとPythonに同一プロセス用の接続管理役を追加した。模擬提供元で範囲外送信、別の呼び出し元、切断後の応答、重複送信、再接続時の同じ仕事の照会、取消未確認と取消済みの区別を検証した。次は参照アダプターを既存のGeneration Exchangeの実メッセージに接続する。提供元の認証、実DAW接続、プロセス再起動後の復帰は未検証。SDKの正式リリースは保留。 [図](OVERVIEW.ja.md#generation) · [参照例](../examples/sdk/daw-extensions/README.md#connect-to-a-mock-ai-provider)

## AI接続・切断を共通仕様として草案化

developの3d466939から、DAWと拡張機能のAI接続、送信権限、候補の採用、切断と取消、既存ジョブへの再接続を図解付き草案に追加した。4言語の図と案内リンクを確認。SDK変更と実サービスへの接続はこの工程の対象外。次は模擬提供元で接続の失効、遅延応答の破棄、取消確認、同じジョブへの再接続を再現する。 [AI接続・切断仕様案](../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

## Overviewの全体図にOSTF非対応DAWでの利用経路を追加

developの95535fa3から、4言語の全体像と関連図に「外部Core／OSTFP → 対応プラグイン → DAWに音声出力」の経路を追加し、複数参加時の管理役と、OSTF Toolsを確定する対応ホストの役割を示した。全体図5枚をブラウザーで描画し、図中の文字の収まりと案内リンクを確認した。今回の変更は資料のみ。製品間通信の参照試験を継続する。 [OSTFの全体像](OVERVIEW.ja.md#daw-extensions)

## OSTF非対応DAWで使うプラグインの動作を図解

developの145ac026から、外部OSTFから歌声を出す経路、共有セッションでの改訂通知とUndo、保存先の競合を図解した。日本語・英語・スペイン語・簡体字中国語の図12枚をブラウザーで描画し、文字のはみ出しと重なりを確認した。仕様草案、全体像、Toolsガイドから図解へ案内する。今回の変更は資料のみ。製品間通信と一般ファイルの条件付き上書きは前工程からの継続項目。 [図解ガイド](guides/ja/external-ostf.md)

## OSTF非対応DAW向けの共有セッションをSDKに実装

developのb6f74bd2から、TypeScript／JavaScriptとPythonに共有セッション管理役を追加した。Coreスコアを使い、権限別の取得、古い提案・重複提案の拒否、確定・Undo・Redo、SQLiteの別接続による保存競合、単体 .ostf の別名出力を両言語で検証した。仕様のシーケンス図、公開API索引、リファレンス、再現例を更新した。実DAW、製品間通信、一般ファイルの条件付き上書きは未検証。次は共有セッションの参照例を独立プロセスに分け、購読を接続へ結び付けて失効と再接続を検証する。SDKの正式リリースは保留。 [図と再現手順](../examples/sdk/daw-extensions/README.md#manage-an-external-session)

TypeScriptのビルド、既存のToolsテスト14件、PythonのToolsテスト12件、読み取り・同期の参照例、公開API索引の再生成と照合、仕様・例のリンク確認が通過した。

## OSTF非対応DAWでのファイル保存とプラグイン間共有を策定

developの7009b07fから、独立取込・ファイル交換・共有セッションの違いと、管理役への明示参加、編集・Undo、保存競合、参照素材の保持を草案に追加した。4言語の案内先と進捗JSONを確認。SDK・搬送・外部保存の実装は未検証。次は仕様案の適合試験に沿って二つの参照クライアントと管理役の保存競合を再現する。 [共有セッション仕様案](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)

## DAW拡張機能の読み取り・同期プロファイルを具体化

`develop` の `02997877` から、改訂1の要求・許可・取得・終了、Source Tickの時間範囲、部分ビューと権限失効を定義した。TypeScript SDK 0.12.0-dev.0をビルドし、`node examples/sdk/daw-extensions/read-sync.mjs` でファイル取込の分離、歌詞とセクションの個別取得、確定とUndo、旧応答の破棄、権限失効、再接続、正当な空ビューを確認。既存のTools同期サンプルも通過した。

実際の歌声・音声処理、VST3・M4Lの搬送、ホストへの書き戻しは未検証。次は `sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp` の読み出し契約を確認し、スコープ、旧応答、失効の試験を独立したネイティブ参照クライアントで再現する。 [図と手順](../examples/sdk/daw-extensions/README.md)

## DAW拡張機能のOSTF相互運用を草案化

`develop` の `a5d84237` から、ファイル取込、ホスト取得、同期、編集提案を定義した。歌唱音源、エフェクト、M4Lを対象に、読み取り権限、再生時の状態切替、ホストによる確定・Undoを記載した。4言語の導線、仕様案と解説の相対リンク、STATUS.jsonの構文を確認。SDK変更や新しい接続の実行検証はこの工程の対象外。次は仕様案の適合試験表を基に、歌唱音源とエフェクトの取得・同期を同じプロジェクトで検証する。

[DAW拡張機能の相互運用仕様案](../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

## OSTF Toolsの仕組みを5枚の図で解説

発見と合意、編集の確定、別Toolへの同期、VST3の搬送、保存先を4言語で図解した。

[OSTF Toolsの仕組み](OVERVIEW.md#tools)

## OSTF Toolsの同期クライアントをSDKに実装

TypeScriptとPythonのTool側に、最新改訂に基づく再取得、古い応答の破棄、切断時のビュー無効化を追加した。両言語で同じ和声編集とUndoを実行し、古い応答や別の購読の応答が表示用ビューに入らないことを確認した。実VST3でも古い応答の拒否、重複通知、読み取り権限を変更した再接続を確認した。正式リリースは保留。

[Tool側の同期手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#using-the-sdk-in-the-tool)

## OSTF Toolsの同期ホストをSDKに実装

TypeScriptとPythonに読み取り範囲付きの購読・改訂通知・スナップショットを追加した。和声を編集しても、ノート側の選択を維持しながら内部の和声が更新され、Undoも新しい改訂として届くことを両言語で確認した。正式リリースは保留。Windowsで同じVST3を2インスタンス開き、編集とUndoで両方のビューが更新されることを確認した。独立したDAWでの確認は残る。

[プロジェクト同期仕様](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

## 開いているOSTF Toolsのプロジェクト同期を策定

同じプロジェクトの変更を、画面の表示範囲にかかわらず購読中の全Toolに通知する仕様を追加した。各Toolは許可済みの背景データを自動更新し、古い提案は確定できない。SDKの購読処理とVST3への接続は未実装。

[プロジェクト同期仕様](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

## 第三者DAW向けの受け入れ手順を公開

実VST3の共通試験に外部ホストを接続し、DAWの保存・再読込・Undoを照合できるようにした。参照ホストを外部入口に接続して試験器を確認した。第三者DAWの適合結果は、そのDAWのアダプターで同じ試験を実行して取得する。

[第三者DAWの試験手順](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

## 実VST3の共通提案とSQLiteのUndoを検証

匿名のWindows VST3から共通IIDで3操作の提案を受け取り、単体CoreとOSTFPで比較した。Python参照ホストではSQLiteを再接続し、古い改訂の拒否、Undo後の原本一致と別プロジェクトの維持を確認した。第三者DAWでは、同じ試験入力を実際の編集とUndoに接続して検証する工程が残る。

[実VST3試験の再現手順](../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison)

## 共通のOSTF Toolで2つの参照ホストを照合

同じ試験用ToolをJavaScriptとPythonの参照ホストに接続し、単体スコアとOSTFPで編集・再読込・Undoを比較した。次は共通提案の実プラグイン搬送と、独立DAWの保存・Undoへの接続を検証する。

[2ホストの再現手順](../examples/sdk/tools-editing/README.md)

## OSTF Tools編集プロファイルを策定

2つのDAWで同じToolのノート操作と音階追加を確定・保存・再読込するための共通契約を定義した。次は参照ホストに共通経路を接続し、同じToolと入力を使って2ホストの結果を比較する。

[編集プロファイル](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

## フリーズと解除の保存仕様

Production Sessionのフリーズ状態、レンダーの参照、元トラックを維持する切替、解除と失敗時の扱いを定義した。構造検査はJSONスキーマ断片で行う。SDK実装と実音声の往復試験は次工程。

[フリーズ仕様](../spec/6.0/TRACK_FREEZE_DRAFT.md)

## JSON構造図を4言語化し形式一覧と照合

英語・日本語・スペイン語・簡体字中国語の全項目図を生成した。規格の19系統と固定JSON入口7件を索引に載せ、既存の57スキーマに開発草案13件とOSTF Toolsの実行時メッセージ図を追加した。

4言語で同じ項目番号と参照先を確認した。SDKの実行試験は対象外。次にスキーマを更新する際は、追加・変更した説明文の翻訳と全項目図を一緒に更新する。

[JSON全項目図への入口](OVERVIEW.md#schema-trees)

## 全JSONパラメーターを仕様書の画像として図示

全階層、スキーマの説明、参照先の番号を画像内に配置した。索引から形式別の全項目図とファイル間の参照図を開ける。

[JSON仕様の全項目図](images/schema-diagrams/README.md)

## 全JSONパラメーターの参照ツリーを生成

スキーマから現行版の項目ツリーを生成するようにした。追加のオフライン版には、OSTF Liteなど5.4で固定した全スキーマも収録する。

[JSONパラメーターのツリー](OVERVIEW.ja.md#schema-trees)

## MIDI・楽譜の変換とプラグイン状態を図解

MIDI 2.0、表現制御、DAWproject、MusicXML、楽譜記号、プラグイン状態を6枚で図示した。楽譜記号を保持し、再生値の生成過程を記録する変換設計を追加した。

[変換と再生の設計](guides/ja/score.md#format-exchange)

## 歌唱データと歌唱ソフトへの受け渡しを図解

声部と歌詞の時間関係、歌唱表現の保存、Synthesizer VとVOCALOIDへの受け渡し設計を3枚の図で説明した。製品別のプロジェクト変換と実機での往復は未検証。

[DAW](guides/ja/score.md#vocal-arrangement)

## 曲とDAWの保存項目を図示

実際のデモを使って、曲のtick、クリップ内のノート位置、原音のフレーム、ZIP内の素材参照を図示した。再生中のトランスポートと、反復演奏・テイク・オートメーションの保存項目も追加した。

[DAW](OVERVIEW.ja.md#song-storage)

## トラックからミキサーへの接続を図示

トラック、MIDIイベント、歌唱情報、音源、録音入力、ミキサー設定、バスのつながりを4言語で図示した。配布例で同じチャンネルの通常出力とセンドを確認できる。

[DAW](OVERVIEW.ja.md#track-connections)

## 2つのチャンネルから同じバスへ送る

メロディーと録音から同じパラレルバスへ送れます。センドIDは、無効なセンドも含めてミキサー全体で一意にします。同じIDが現れると、後から現れたセンドの位置を duplicate-send-id で示します。

[two-sends.ostfp](../examples/sdk/mixer-sends/two-sends.ostfp)

## 歌唱レーンとサーバーでの呼び出しを図示

全体像の図にメロディー・コーラス・表示歌詞・発音歌詞と保存先を追加した。C++でOSTFP、RustでCoreを開き、どちらも曲名とトラック名をブラウザーに返す流れを示した。

[DAWのトラック](OVERVIEW.ja.md#daw-tracks) · [サーバーの経路](OVERVIEW.ja.md#choose-sdk)

## DAWのトラックとマスターの保存先

DAWの5つのレーンをLite・Core・Production Sessionの保存項目と対応させた。制作文書付きの例ではメロディーと録音が同じmasterへ送られ、スコアだけの例には制作文書がない。Windowsの画面を使わないC++・Rustの使用例で同じ曲名とトラック名を読み取った。Webの窓口はアプリ側が用意する。

2枚の図を4言語で描画し、文字が枠内に収まることを確認した。Core原本の時計を読む実装は、Windows、Linux、macOSでCI全5ジョブが合格した。

[DAW](OVERVIEW.ja.md#daw-tracks) · [SDK](OVERVIEW.ja.md#choose-sdk) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46472468393)

## スコアに保存したテンポでオーディオの境界を求める

Windows上で、元の十進数から独立に計算した分数との比較と不正入力の拒否を含む65件に、C++とRustの使用例がそれぞれ合格した。ファイル読み込みを共通化したC++の録音素材の照合例も54件すべて合格した。

`develop` · `e4a6a75c3bdd380332c337fc57b7b6444ac57fe6` · [selection_frames.cpp](../examples/sdk/selection_frames.cpp) · [check_native_sample_frames.py](../tools/check_native_sample_frames.py)

## オーディオの選択境界で端数フレームを保持する

Rustで原本の十進テンポを読み、44100 Hzで最初の1 tickが441/10フレーム、2拍全体が63504/1フレームになることを確認した。Windowsのライブラリ試験は22件合格し、外部フィクスチャ用の10件をスキップした。実行例はC++用の参照ベクトル112件と、独立に分数計算した72件に一致した。

Lite拡張子改訂のCIはWindows・Linux・macOSで全5ジョブが合格した。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46464967447)

`sdk/rust/src/score_frames.rs` · [selection_time.rs](../sdk/rust/examples/selection_time.rs)

C++の概要APIはBPMをdoubleで保持し、その格納値に対する正確なフレーム数を返します。480 PPQ・44100 Hz・120.1 BPMの1 tickでは、C++の概要からは64651283713228800/1408547695956241、Rustで原本を読むと55125/1201です。120 BPMならどちらも735/16です。

## Liteの曲を .ostfl で保存する

6.0系のdevelopでは、新規Liteの曲を `.ostfl` で保存します。5.4の例で使われた `.ostfl.json` も引き続き開けます。変わるのはファイル名だけです。

改名した5曲と5.4の原典例1曲を両SDKで展開し、曲の内容が一致した。6曲ともPython CLIでLiteに書き戻して再展開し、同じ内容を確認した。改名した5ファイルのSHA-256は元の値と一致した。

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../examples/sdk/practice.ostfl)

## Rustで選択区間の秒数を読む

Rustプレビューで、62.5 BPMと125 BPMにまたがる2拍を1.44秒と計測した。Windowsのライブラリ試験は20件合格し、別途フィクスチャを要する10件はスキップした。

`sdk/rust/examples/selection_time.rs` · `examples/sdk/decimal-clocks.candidate.ostf`

## 3拍子の2小節を試す

3拍子の2小節を図示し、導入済みの両SDKで展開と逆変換を実行した。復元した演奏データが一致し、Python CLIのレポートは入出力の実バイトに一致した。重複キー、丸められる数値、変更されたID、セクション外のノート長、曲の言語一覧と歌詞の言語の区別を含む追加の9ケースも各SDKで確認した。

`develop` · `cd759baa2ef54e38246f9b3a2e241b51262030c1` · [practice.ostfl.json](../examples/sdk/practice.ostfl) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46456710895)

## 曲を切り替えても変換元を特定する

JavaScriptの公開変換API 5種と、プロジェクトの書き出しを拒否する場合を試験した。ホストの選択ファイルを呼び出し直後に切り替えても、継承したgetterで渡したURI、エラー時の元ファイル、プロジェクト内のスコアの位置が書き出し開始時の値に一致した。

`develop` · `a7fa0b1357a765890fa2a7adc82e9144454a4bf3` · [Core → Lite](guides/ja/score.md#lite-projection)

## 開いたファイルから書き出し操作を選ぶ

単体スコアとスコアだけのプロジェクトを区別する対応宣言を両SDKに追加した。宣言と選択を確認する試験は各言語2件とも合格した。前工程で時間切れになったCLI試験は同じ配布物を使った再実行で合格した。別のJavaScript試験で、書き出し中にファイル選択を変えると、元のスコアの識別情報に変更後のURIが付くことを確認した。次は呼び出した時点の入出力URIを保持する。

`develop` · `b536d10f874b7bba55a964ae67b3ff1cef4998c7` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46454156801)

## スコアだけのプロジェクトから4つのコードを渡す

JavaScriptとPythonで music/rehearsal.ostf に置いたスコアから4つのコードを書き出し、許可した省略項目を1件ずつ記録した。言語一覧の省略が未許可の場合、プロジェクトIDが違う場合、付随文書がある場合の拒否を確認した。出力のSHA-256は各SDKが実際に生成したバイトから求める。TypeScriptの厳密な型検査でも成功レポートの省略項目を読めるようにした。

`develop` · `2729f05d02fe1c08832d94bfa01b1fd300c4d8b7` · [rehearsal.ostfp](../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../examples/sdk/lite-projection/list-omissions.mts)

## Liteに書き出せないときに元の曲を残す

副題だけを省略する設定では、以前の両SDKは言語一覧の位置だけを返し、拒否レポートがなかった。開発版は元データ全体の識別情報、指定された方針、残った拒否理由を記録する。JavaScript・Pythonで既存の厳密変換を含む対象試験各3件が通った。4言語の手順は同じコード進行の図を共用する。次はスコアだけを収録したOSTFPで明示的に省略項目を選べるようにし、元のパッケージの識別情報とスコアのメンバーパスを検証する。

Windowsで導入したnpmパッケージとwheelは同じ拒否レポートを返した。サンプルのスコアとレポートはそれぞれのスキーマに適合した。スコアだけを収録したプロジェクトでも両方の厳密変換はアーカイブを識別し、サブフォルダにあるスコアの副題と言語一覧を指した。

`develop` · `50329c68d0b4109ec9e783446480d2a85db77d4f` · [Core → Lite](guides/ja/score.md#lite-projection) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46446500277)

## 候補版の回帰試験でインストール先のValidatorを使う

混在PCMの例と監査記録の交換はd15fae7cで全5ジョブに合格した。9b6edad0では候補版に追加した隔離試験がソース側のValidatorを呼び出し、ソースをビルドしていないLinux環境で停止した。グラフと監査記録の両方を、検証対象のnpmパッケージが提供するValidatorで調べるように修正した。

修正後のWindows配布試験では、npmとwheelの隔離インストールから回帰試験まで完了した。今回は所有者の指定によりdevelopでの開発を継続し、正式公開は保留する。

次のLite工程に向け、曲の副題と言語一覧を両方持つスコアで、副題だけを省略するよう指定した。言語一覧の位置は返ったが、入力を識別する拒否レポートは得られなかった。次は入力の識別情報、省略方針、拒否理由、Lite出力がないことを両SDKで検証する。

`develop` · `9b6edad0e4ed9ebae31e96e31db6348b0e4b2523` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46442330128) · [SDK 0.11.0](releases/SDK-0.11.0.md)

## RMSで小さな差を保持し、候補版の配布範囲を確定

d15fae7cでは、最大振幅差33個の後に最小差34個を並べると、RMSが1.4036199695327995に丸められた。許容値1.4036199695328では、サンプル対を逆順にするだけで合否が変わった。修正後の両SDKはどちらの順序でも1.4036199695328022を返し、整数とDecimalによる独立計算と一致した。観測の回帰試験をパッケージ導入後にも実行するようにした。

候補版SDK 0.11.0はクリーンなコミットに対して検証する。3つのCI環境でインストール後の版・対応宣言、単体とプロジェクトのPCM例、監査記録の双方向交換を確認し、配布用ソースZIPの収録内容とチェックサムを照合する。候補版の収録内容を固定した後は、残っている共通操作の開発に進む。

`develop` · `d15fae7cbd2784ecee85140c40f5e756a5c8617b` · [SDK 0.11.0](releases/SDK-0.11.0.md) · [JSON](../sdk/fixtures/pcm-depth-comparison.json)

## チャンネル数が違う録音の監査記録をSDK間で交換

WindowsにインストールしたJavaScript・Python SDKで、24ビットのステレオと16ビットのモノラルを使うテスト用プロジェクトからそれぞれ監査記録を出力した。各Validatorは相手が保存した記録を読み、プロジェクトと両録音の識別情報を照合し、入力に問題のある6ケースも正しく拒否した。ピーク差・RMSの計算結果は生成していない。4言語のガイドに、2フレームの値から比較を中止する理由を読み取れる図を追加した。

dedc7a76の配布CIでは、新しい実行例を追加した3つの言語別APIページが以前のテストを指していたため、生成物の一致確認で停止した。APIページと各言語版を再生成した。次は修正後の配布CIを確認し、録音比較の範囲で候補版を固定する。

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](guides/ja/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)

## プロジェクト内の基準音と外部テイクを照合

SDK 0.10.0候補の99f62ce7はmacOS配布ジョブの再試行を含め全5ジョブに合格した。3環境でインストールしたSDKのサチュレーション測定は許容範囲内だった。npmパッケージ、wheel、対象コミットのソースZIP、検証記録、チェックサムをartifacts/sdk0100-preflight/assetsに準備した。ソースZIPはクリーンな作業ツリーの生成記録と一致した。候補版の正式公開は対象版の承認待ち。

0.11.0開発版では、16ビットの基準音をOSTFPに収録し、24ビットのテイクだけをホストから渡した。Windowsに導入した両SDKで2フレームの最大差は量子化の1段階、外部素材のIDはsubjectだった。素材の欠落・変更、3種類の上限、同梱素材の置換の計6ケースも両言語で確認した。音声が単体サンプルと同じなので、4言語のガイドでは実測済みのステレオ図を共用した。次はCIで配布物を確認し、同じプロジェクトと外部素材で保存済みの監査記録を再検証する。

f255e85fのCIは全5ジョブに合格した。Windows・Ubuntu・macOSの各配布記録で、検証開始・終了時のクリーンなコミット、単体サンプルの出力、両SDKのwave-pcm-comparison対応宣言を確認した。

`develop` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46438199951) · `f255e85fb657ee14473ae59cfebbcf50f036a7d3` · [0.10.0 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46432159756) · [PCM](guides/ja/audio.md#pcm-depth) · [OSTFP](../examples/sdk/pcm-depth/reference-project.ostfp)

## 16ビットと24ビットのテイクの最小差を測定

実例の2フレーム目の右チャンネルで、両SDKが1/8,388,608の最大誤差を再計算した。Windowsに導入したnpmとwheelでサンプルの出力はともに「unmet 2 1」だった。共有試験は2指標、正負の極値、モノラルのパディング、区間指定、異なるビット深度、デコーダー宣言の矛盾を扱う。図解には実測サンプル値を示した。

次はLinuxとmacOSの導入済みSDKで出力を照合し、新しいデコーダーと対応宣言を両配布物から取得できることを確認する。先行するサチュレーション候補版のmacOS配布ジョブはランナーが工程を実行する前にキャンセルされたため、そのジョブだけを再実行した。

`develop` · `31cc1a6fbdb6e44dc307cbf114674b1eb22d887f` · [PCM](guides/ja/audio.md#pcm-depth) · [JSON](../examples/sdk/pcm-depth/report.json)

## 24ビット録音と参照用PCMを比較する

0.10.0候補版のソースでは7ケースを2指標で照会し、両SDKで未対応を確認した。期待値を持つ5ケースの最大誤差とRMSは有理数で独立検算した。次は既存のPCM比較操作の対応範囲を拡張する。サチュレーションの候補コミットは先にプッシュ済み。

`develop` · `99f62ce7979d5e2dae3bdc07cd1462c9fcbe5983` · [JSON](../sdk/fixtures/pcm-depth-comparison.json) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46432159756)

## SDK 0.10.0候補版の配布物を検証する

候補版のパッケージ番号を確定した。npmアーカイブとwheelを導入して実行時の版とDSPの対応宣言を照合し、ステレオの精度を再測定する。ソースZIPを再度開いてサンプル、試験値、マニュアル、API索引の収録も確かめる。比較の基準となる公開版はSDK 0.6.0。

`develop` · `4bfceefc92678d64d3ff5d63944cbddd0231dbc0` · [SDK 0.10.0](releases/SDK-0.10.0.md) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46429663098)

## SDKの案内から公開済みのインストーラーを開く

SDKの案内に未公開タグへのリンクと古い版の表示があった。GitHub ReleasesでSDK 0.6.0のnpmアーカイブとwheelを確認し、案内の配布先を修正した。開発版の対応範囲表にはその版の検証記録を結び、ガイドでもどのブランチの範囲表を開くか明記した。

3つのCI環境で同じ4,098サンプルを照合し、両SDKが許容誤差を満たした。JavaScriptとPythonの出力バイトはUbuntuで一致し、WindowsとmacOSではハッシュが異なった。CI全5ジョブが成功した。次は候補版の配布物を対象コミットと照合する。

`develop` · `b66fa4661eafdbf8634eb304d8b9e7cda7ba3f89` · [SDK](../sdk/README.md) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46429663098)

## インストールしたSDKでソフトサチュレーションの精度を測定

Windowsで2,049ステレオフレームを処理し、100桁の十進演算で求めた基準値と照合した。最大絶対誤差はJavaScriptで1.39 × 10⁻¹⁶、Pythonで7.04 × 10⁻¹⁷。両者のPCMハッシュは異なり、どちらも許容誤差2⁻⁴⁸を満たした。

配布検証で入力と出力のハッシュ、実行環境、誤差が最大になったチャンネルとフレームを記録する。候補版を確定する前に3つのOSのCI記録を照合する。

`develop` · `762fb2dcb04b6c434873627989e8f4861346d65c` · [PCM](guides/ja/audio.md#soft-saturation) · [Python](../tools/measure_serial_tanh.py)

## インストールした両SDKでtanhサチュレーションを検証

Windowsで開発版npmとwheelを隔離導入し、両SDKでDSPの2つの文書版それぞれについて独立計算した基準11ケースに合格した。サンプルが表示する左右の値は小数点以下6桁で一致した。検証済みの0.9.0配布物では同じグラフに対して未対応の診断を確認した。規格と公開版は従来どおり。

次は入力範囲を広げて入出力曲線の最大絶対誤差を実測し、実行環境とともに記録する。先行のC++工程はLinux・macOSの録音照合を含むCI全5ジョブが成功した。

`develop` · `671934f0f2e8406e6236d7d289f3a1038bf2fc56` · [PCM](guides/ja/audio.md#soft-saturation) · [JSON](../sdk/fixtures/serial-tanh.json) · [C++ CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46424876437)

## C++とRustで同じ単体スコアの録音を照合

WindowsのC++17ホストでRustと共通の54ケースが成功した。Daybreakの元テイク（360,044バイト）はスコアと一致し、同じ長さの別テイクはSDK.STALE_ARTIFACTになった。どちらの操作でも元ファイルは保持された。先行のRustコミットはLinux・macOS両方のネイティブCIにも合格した。

次はC++ホストをLinux・macOSでも検証する。並行して固定設定のtanhサチュレーターの基準PCMを用意し、Portable DSP規格の許容誤差に照らして測定する。

`develop` · `be83812e4b6ae87d46ca696eaff6461e3172de78` · [C++](../sdk/cpp/README.md) · [Rust CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46423114115)

## Rustで選択した録音を単体スコアと照合

WindowsのRustプレビューでJavaScript・Pythonと共通の素材照合50ケースとDaybreakの4ケースが成功した。両方のスコア版で元のWAVを特定し、同じ長さの別テイクを検出した。ファイルはホストが選択する。スコアにハッシュがない場合は実測値を返す。

次はLinux・macOSで同じ試験を実行し、C++プレビューでも同じDaybreakの2つの録音を照合する。

`develop` · `4f5e69c30b68c30bfa177d0d25d6dc4ef33b5ced` · [Rust](../sdk/rust/README.md) · [check_native_core_resource.py](../tools/check_native_core_resource.py)

## SDK 0.9.0候補の配布物を照合

候補版のCI全5ジョブが成功した。3 OSの記録が同じクリーンなコミットを指し、npmとwheelから実行したサンプルの左右出力も一致した。npmパッケージ、wheel、ソースZIP、検証記録、チェックサムの5点を準備し、Windows上の新しいフォルダに導入して音声出力、MIDI、素材移行、双方向転送を再確認した。公開中のSDKは0.6.0。後続のRustカタログ試験はLinuxとmacOSでも成功した。

`6b8e6d23b2698a26e3863dca76f75ca1b1b60e32` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46418855954) · [SDK 0.9.0](releases/SDK-0.9.0.md) · [Rust CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46420105408)

## Rustプレビューで単体スコアの曲名を確認

WindowsでRustの楽曲カタログ例を実行し、Core 5.4と6.0のDaybreakで、WAVなし・同サイズの別テイク・元のWAVの6ケースを確認した。すべてで曲名とトラック一覧が得られ、スコアと存在するWAVのバイトは保持された。録音がオフラインでも曲を一覧に載せられる。次は、ホストが選んだ録音を素材IDとハッシュで特定する操作をネイティブ環境で調べる。

`develop @ 6b8e6d23b2698a26e3863dca76f75ca1b1b60e32` · [Rust](../sdk/rust/README.md) · [Daybreak](OVERVIEW.ja.md#standalone-media)

## 3 OSでハードクリップの出力が一致

実装コミットのCIは全5ジョブが成功した。公開版0.6.0でもJavaScript・Pythonの両方が同じプロジェクトを開き、ハードクリップのレンダリングには未対応を返した。候補版の配布試験で両サンプルの出力をパッケージの識別情報と一緒に記録するようにした。次は配布物を候補コミットと照合する。

`develop @ 9c0ab617708649d0a30986203e4dbab36b959bbe` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46417660895) · [SDK 0.9.0](releases/SDK-0.9.0.md)

## 開発版SDKでハードクリップをレンダリング

JavaScript・Pythonの両方で2つのDSP文書版から期待どおりのPCMバイト列を得た。各実装で入力8ケースと設定・接続17ケースを検証し、モノラル、ステレオ、クリップ後のディレイも確認した。数値エラー時は完了フレームまでを返す。新しい対応宣言は設定値が固定のハードクリップを対象とする。オートメーションとtanhは未対応。

Windowsではnpmパッケージとwheelを個別に導入して配布試験に合格した。図解に掲載したサンプルの出力は、いずれも左が0.625、右が−0.625だった。4言語のAPIリファレンス5,136項目を索引と照合した。次は同一コミットを3 OSのクリーンなCI環境で検証する。

`develop @ 8347f0cd70f1478de1bde24ae6784146b9e76d74` · [PCM](guides/ja/audio.md#hard-clip) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

## ハードクリップの適合試験を準備

導入済みのSDK 0.8.0でステレオの例を開き、2つのDSP文書版と8種類の入力で、JavaScript・Pythonの双方が未対応を返すことを確認した。次の実装と照合するため、期待する出力と数値エラーが最初に起きる位置を記録した。

`develop @ 9bc50fceb9270b69358905cbb06075536b5b61d3` · [PCM](guides/ja/audio.md#hard-clip) · [JSON](../sdk/fixtures/serial-hard-clip.json)

## SDK 0.8.0候補の配布物を検証

同一コミットのCI全5ジョブが成功し、3 OSの配布試験がクリーンなチェックアウトを記録した。npmパッケージ、wheel、ソースZIP、検証記録、チェックサムをローカルに準備した。別環境へのオフライン導入でMIDI、素材照合、移行、双方向転送、TypeScriptのstrict型検査が成功した。公開中のSDKは0.6.0で、後続2版は対象版を指定した公開承認待ち。

`develop @ 06c2a8948be4b9f8d0c188ff0a3828fb86330a98` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46411938875) · [SDK 0.8.0](releases/SDK-0.8.0.md)

## 上限ぴったりのスコアを移行する

開発版の両SDKで、6,288バイトのDaybreakを上限6,288で移行できた。上限6,287では両方がエラーになり、成功時には360,044バイトのWAVが元のまま返った。入力と最終出力を指定上限で検査し、中間の草案に必要な領域は入力サイズから計算する。次は同じ候補コミットから作られた配布物、ソース、CIの記録を照合する。

`develop @ 22beca8dbe208a980565ce3c2172ff028e2852a7` · [SDK 0.8.0](releases/SDK-0.8.0.md)

## プロジェクト更新後に転送を再開する

両言語の受信側が、バイト数の同じ旧版プロジェクトの区間を拒否し、新しい応答から更新版を復元した。公開版0.6.0と開発版0.8.0の全組み合わせで合格した。別の境界試験で、6,288バイトの単体Coreを移行する際に内部草案のため上限に余分な8バイトを要することが判明した。次はこの境界を修正し、上限ぴったりと1バイト超過を検証する。

`develop @ 6091bb440a0dadf1d38859a700b507d24d131e92` · [Daybreak](guides/ja/workshop.md#exchange)

## JavaScriptとPythonでプロジェクトを受け渡す

公開版と開発版の全4組み合わせで、インストール済みのJavaScriptとPythonが同じ7,116バイトのプロジェクトを双方向に復元した。逆順到着と同一区間の再送に成功し、区間欠落、別の要求への応答、内容改変はエラーになった。今回の検証はローカルのパイプでメッセージを受け渡す範囲。実ネットワーク、認証、切断からの復帰は別途検証する。

`develop @ 98803f005cfb51cb41d04fa4ef2ae578f546f8e2` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46407575316) · [Daybreak](guides/ja/workshop.md#exchange)

## 録音フォルダを保ってスコアを移行

インストール済みの両SDKでDaybreakをCore 5.4から6.0へ移行した。スコアは配布済みの例とバイト単位で一致し、360,044バイトのWAVも一致した。各言語で移行22ケースと既存の素材照合50ケースが合格した。両スコアはそれぞれの公式スキーマに適合し、TypeScriptのstrict型検査も通過した。次は2分割したプロジェクトをJavaScriptとPythonで双方向に受け渡す。

`develop @ 14ccc0407b49cdb81e97d3dcc960d9e511363b1e` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46404963276) · [API](../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings)

## 録音を参照する単体Coreの移行条件

5.4のスコア単体移行を導入済みの両SDKで確認した。ハッシュ付きとハッシュなしのWAVのどちらでも、素材宣言があれば移行は未検証の参照を報告した。別操作の素材照合は成功し、スコアの元バイトは保持された。素材を持たない基準例は既存の経路で移行できた。次の対象は、移行時に素材を明示的に渡し、欠落や変更を変換前に診断する経路。

`develop @ 3c6445e9da03143c8cea9a1ae4888589807fc9fe` · [Core](OVERVIEW.ja.md#edition-and-file-versions) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46404326145)

## 単体Coreの素材をIDで照合する

開発版の両SDKに、単体Coreの素材IDと受け取った全バイトを照合するAPIを追加した。2つの版でID重複、ハッシュ省略、別テイク、上限を含む各50ケースが合格した。両版の公式スキーマでも25組の素材リストを照合した。導入済みサンプルはDaybreakの元テイクに一致し、TypeScriptのstrict型検査も通過した。先行の曲名編集コミットはCI全5ジョブが合格した。

`develop @ 833dfd8eb3c7d11f80e50ffee27609716b738cb8` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46402454722) · [API](../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id)

## 曲名を変えたスコアから同じ録音を開く

JavaScriptとPythonの保存結果はバイト単位で一致し、曲名以外のバイト、元のスコア、WAVを保持した。保存したスコアの相対URIから元のWAVを開いて照合できた。同名で再保存するとエラーになり、既存ファイルも保持した。先行例のCIで自動生成APIリファレンスのリンクの更新漏れを検出し、該当項目を再生成した。

`develop @ 8fd9e43f373dbcec48792d5c36afe6cc2d39b7e6` · [Daybreak](OVERVIEW.ja.md#standalone-media)

## 単体Coreと一緒に届いた録音を照合

同じ長さの元テイクと別テイクを導入済みの両SDKで区別した。ハッシュ省略、ファイル欠落、存在しない素材IDを含む各5ケースを確認した。図解とサンプルは既存のバイト照合APIを使う。次はスコアだけを編集して保存したときのURIとハッシュの保持を確認する。

`develop @ 625956fcf29cc61c065a9acd1732c09e2151b6ff` · [Daybreak](OVERVIEW.ja.md#standalone-media)

## インストール済みCLIとスキーマの検証

MIDI区間読取はWindows、Ubuntu、macOSのCI全5ジョブで合格した。Windowsで同じ導入済みパッケージを使ってCLI試験も単独で完走した。素材参照試験でPythonの起動をまとめ、変更前後で208項目の合格と順序が一致した。次は単体Coreと一緒に受け渡すWAVを照合する。

`develop @ e4658330ed65b43920336a0ce9428a32366ae484` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46398574228)

## 開発版SDKでMIDIコントローラーレーンを表示

両SDKで6種のメッセージ、半開区間、クリップ開始前の位置、ベンドの保存値と診断を共通50ケースで確認した。既存の音素30ケースも両言語で合格した。D4を伸ばしたサンプルからCC・AT・ベンドを読み、図と実行例を整備した。API索引はTypeScript 390、JavaScript 276、Python 486、C++ 89、Rust 37項目。

作成したnpmパッケージとwheelを別環境にオフライン導入し、両言語で図の4イベントを再現した。TypeScriptのstrict型検査も成功した。各言語のインストール後の50ケースが通った後、ローカル一括試験は既存CLI試験で3分の上限に達し、CLIを個別に再検証中。

`develop @ 9379a295d8c807719596e9e7e1d2d2ec633b5f4b` · [MIDI](guides/ja/score.md#midi-messages) · [API](../sdk/API_REFERENCE.md#read-the-midi-messages-under-a-held-note)

## クリップに記録されたMIDIメッセージを読む

macOS再試験後にCI全5ジョブが成功し、配布物5点を照合してローカルタグを作成した。自動承認レビューがmainとタグのプッシュを拒否したため、SDK 0.7.0を明示した公開承認を待つ。

次工程では、保存されたMIDIメッセージのスキーマ28ケースと、持続音サンプルの元のスコア位置・選択区間の期待値7ケースを照合した。

`develop @ 939b7eff69bf72608fc67f3c12c682296a213386` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46389287698) · [JSON](../sdk/fixtures/core-midi-event-window.json)

## SDK 0.7.0 の配布検証

初回のmacOS配布試験は、継承スキーマの検証中に15分の上限に達した。Windows・Ubuntuの配布試験と両ネイティブプレビュー試験は通過した。失敗したジョブのみ再実行した。

`develop @ 939b7eff69bf72608fc67f3c12c682296a213386` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46389287698)

## 2026-11-30　SDK 0.7.0 音素区間の実装と資料

両SDKで共通30ケースに合格し、サンプルはCore 6.0.0正式スキーマに適合した。4言語の図解と実装由来のAPI索引を更新した。TypeScript 388、JavaScript 275、Python 484、C++ 89、Rust 37項目。次はCIでインストール後の検証を行い、公開ファイルを照合する。

`develop @ 424ae04079db5be92cd8473c80e972fffd5b4cc4` · [.github/workflows/sdk-distribution.yml](../.github/workflows/sdk-distribution.yml) · [API](../sdk/API_REFERENCE.md#read-the-consonant-before-a-note)

## 2026-11-30　SDK 0.6.0 正式公開

Windows・macOS・Ubuntuで、インストール済みの両SDKが歌詞の共通16ケースに合格した。ネイティブプレビュー2ジョブも成功した。Windowsで配布物を別途オフライン導入し、掲載サンプルの出力とTypeScriptのstrict型検査を確認した。公開ファイル5点を再取得し、検証済み成果物と全バイトおよびSHA-256が一致した。

発行コミット `0258b7f5c0b54965588183e8330a7696a8a4578c`

[GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46379308278) · [SHA-256](releases/receipts/SDK-0.6.0.json)

次の候補は、明示的に記録された音素イベントの単位・時間軸・参照を歌唱エディターに渡す操作とする。

## 2026-11-30　SDK 0.6.0 歌唱ガイドと公開API

公開シンボルから索引を生成し、TypeScript 386、JavaScript 274、Python 482、C++ 89、Rust 37項目を照合した。サビの実データを使って選択範囲と歌詞の図を作り、4言語の歌唱ガイドに読み取り例を追加した。Core 6.0.0の正式スキーマでサンプルを検証した。次は配布物の検証と公開。

## 2026-11-30　SDK 0.6.0 歌詞区間の実装

TypeScript／JavaScriptとPythonに歌詞区間の読み取りを追加した。共通の16ケースで両実装のノート、歌詞グループ、境界、診断と入力の保持を確認した。次にAPI索引、歌唱ガイド、インストール後の検証を行う。

## 2026-11-30　Lite・Coreの保存範囲とアプリでのSDKの呼び分け

同じサビのD4をLiteとCoreで保存した例を追加した。構成、キーと区間スケール、CC・AT・ベンド、歌唱、音声素材を比較し、制作・共同作業の保存先を示した。SDK選択図ではWeb画面、自作のHTTP API、Node.jsまたはPythonのバックエンド、ローカルのC++・Rustプレビューを区別した。

4言語のトップREADMEで、支援・お問い合わせのボタンを言語切替の直下に移した。LiteとCoreのJSONを比較する図は全体像ページに集約した。

LiteとCoreのサンプルは各正式スキーマで検証した。TypeScriptとPythonはサビの同じD4（開始3840、終了7680 tick）を返した。4言語のトップページのボタン順、全体図と構造図25点の文字配置、資料内リンクを確認した。

## 2026-11-30　単体スコアと素材フォルダの保存例

全体図とZIPの図を修正し、単体のCoreが相対パスでWAVを参照する例を追加した。正式スキーマで5.3、5.4、6.0の例を検査し、6.0のサンプルが指定するWAVのSHA-256を照合した。入門図は用途中心とし、旧版の素材参照とSDK移行の制限は互換性の節に記録した。

## 2026-11-30　日本語ガイドでのファイル名と用途の表記

日本語のダウンロードボタンに形式名と拡張子を併記した。OSTF Liteはコード進行・メロディー・セクションを扱う形式として紹介し、入門図、SDKガイド、サンプル一覧の用語をそろえた。

## 2026-11-30　規格全体の版とファイルに記録する番号の案内

入門図を用途中心に変更し、6.0で追加・拡張した規則と5.4から継承した規則を実例で説明した。Lite・Core・OSTFPのファイル識別値と移行手順は4言語の全体図から参照できる。識別値を配布サンプルのJSONとManifestに照合した。

## 2026-11-30　作りたいアプリから選ぶSDK入門

言語選択の図を、作りたいアプリから選べる4例に改めた。WindowsでC++のプロジェクト読み込み例とRustの楽譜読み込み例を実行し、同じデモ曲の曲名とトラック名を取得した。インストールガイドとAPIリファレンスから手順と出力例を開けるようにした。

## 2026-11-30　JSON・プロジェクト構成と実行時の全体図

4言語のREADMEで主要な資料とサンプルをボタンから開けるようにした。全体図にLiteとCoreのJSON、2つの実在するOSTFPの構成、Toolsの試聴・確定とDSPレンダー、SDK 0.5.0の言語別の操作例を追加した。6.0デモのパッケージ内の楽譜は単体のファイルとバイト単位で一致する。

実例のJSONパス、ZIP内のファイルとSHA-256、デバイスからDSPグラフへの参照を照合した。ブラウザーで新しい図16点とボタン64点を含むSVGを描画し、文字が枠に収まることを確認した。

## 2026-11-30　GitHub 資料の多言語化

READMEで選んだ言語のまま、OSTFの全体図、使い方、規格の閲覧版、プログラミング言語別のAPI項目に進めるようにした。英語・日本語・スペイン語・簡体字中国語の全体図では図中の説明も切り替わる。API項目の言語リンクは同じ識別子を指し、各版から共通の宣言とサンプルに移動できる。 [資料一覧](read/ja/README.md) · [全体像](OVERVIEW.ja.md) · [APIリファレンス](../sdk/reference/README.ja.md)

各言語に共通の例、コードブロック、公開名、参照先、図を照合する検査を追加した。機械翻訳を含む閲覧版には対応する原文へのリンクを付けた。対象は現行のリポジトリ資料で、公開済みの規格とSDKの配布ファイルは発行時の内容を保つ。今後のAPI変更時も各言語の該当項目を同時に更新する。

4言語の閲覧経路472ページで、延べ5,044件のAPI項目（各言語1,261件）、内部リンク58,185件、翻訳図87点を照合した。別途、4種類の全体図を含む91点をブラウザーで描画し、文字のはみ出しがないことを確認した。

## 2026-11-30　SDK 0.5.0 正式公開

タグ `sdk-v0.5.0` の発行コミットは `706fd8395183b200f1551cae15e13e27e636ff02`。Windows、Ubuntu、macOSの配布試験と、Ubuntu・macOSのネイティブプレビューの計5ジョブが成功した。各配布環境のインストール済みパッケージで演奏順43ケース、譜面位置24ケース、Lite 13ケースが両言語で通過した。Windowsの新規導入先でも、従来の反復譜は5音、2回目の伴奏を休ませた譜面は4音という掲載例をJavaScriptとPythonで確認し、TypeScriptの公開型をstrict設定でコンパイルした。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46349240209) · [再現用の譜面とプログラム](../examples/sdk/visit-note-window/)

GitHub Releasesの全5ファイルを公開URLから取得し、配布前のファイルと全バイト・長さ・SHA-256を照合した。タグの日本語・英語マニュアル、演奏図、サンプル譜、全体図、API総合索引とPython索引も公開URLで発行コミットと一致した。次回は歌唱ソフト向けに、保存済みの歌詞とノートを譜面の指定区間で引き渡す要件を整理する。 [公開照合記録](releases/receipts/SDK-0.5.0.json) · [図解](guides/ja/score.md#visit-parts)

## 2026-11-30　SDK 0.5.0 発行候補

Core 6.0.0 の有限演奏プランで、各 Visit の Part がトラックの固定演奏・無音を切り替える例を追加した。演奏順検索のシグネチャを維持し、TypeScript／JavaScript と Python の両方で同じ43ケース、従来の譜面位置検索24ケースを確認。外部演奏が必要な場合と未指定のトラックが残る場合は、範囲外の Visit も含めて診断する。 [変更したAPI](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window) · [共通ケース](../sdk/fixtures/core-visit-note-window.json)

SDK出力から、反復時に伴奏が休み、メロディーの別テイクが鳴る図を生成した。4言語の操作例・導入ガイド・配布名を更新。API宣言と索引を照合し、42ページ・1,261項目・内部リンク7,902件・音楽図10点と、マニュアル・サンプル135ページの545の参照先を確認した。規格・フィールド定義は6.0.0の既存のPart規則で足りる。次に発行候補コミットの隔離配布試験を行う。 [図解と操作例](guides/ja/score.md#visit-parts) · [リリースノート](releases/SDK-0.5.0.md)

## 2026-11-30　SDK 0.4.0 正式公開

発行コミットは `e5d1349362e521b0b485b79b09baf6e4d7215999`、タグは `sdk-v0.4.0`。Windows・Ubuntu・macOSの配布試験とUbuntu・macOSのネイティブ検証が成功した。macOSの配布試験は初回にスキーマ検査が15分でタイムアウトし、同一コミットの該当ジョブを再実行した。両言語のインストール済みSDKで、新しい演奏順検索27ケース、既存の譜面位置検索24ケース、Lite検索13ケースが通った。言語別APIリファレンス42ページの1,261項目、内部リンク7,899件、音楽的な挙動を示す9図の参照を確認した。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46344595467) · [サンプル譜面と読み込み例](../examples/sdk/visit-note-window)

公開URLから5ファイルを取得し、検証済みの配布物と全バイト、長さ、SHA-256が一致した。タグ上の全体図・解説ページ・API総合索引・Pythonの索引も認証なしで取得し、発行コミットの内容と照合した。Windowsの新規導入先では、掲載したJavaScript・Pythonの例が同じ5音を出し、TypeScriptの公開型をstrict設定でコンパイルできた。次回は同じVisit内で固定演奏と無音のトラックが混在するケースを両言語に追加する。 [公開ファイルの照合記録](releases/receipts/SDK-0.4.0.json)

## 2026-11-30　OSTF全体図と仕様分野別API索引

Liteの短いコード譜、Coreの演奏用Score、素材を含むOSTFP、ホストとツールが交わす提案を一つの図に整理した。言語別リファレンスは各公開項目に対象文書・契約を付け、変換のように複数にまたがる操作を両方の索引に載せる。これは既存仕様の読者案内で、規格・APIの適合要件は既刊の定義に従う。5言語の全1,261項目に分類を付与し、APIリファレンス42ページの内部リンク7,899件と全体図への11の参照先、マニュアル・例134ページからのリンク先540件を確認した。Web表示用に全体図をローカルで描画して確認。SDK 0.4.0のソース配布に収録する。 [全体図](OVERVIEW.md) · [APIリファレンス](../sdk/reference/README.md)

## 2026-11-30　SDK 0.4.0 発行候補

元コミット `3d424fd`。単体Core 6.0.0の固定有限プランを対象に、TypeScript/JavaScriptの `readCoreVisitNoteWindow` とPythonの `read_core_visit_note_window`、両言語の `CoreVisitNote` を追加。既存のSource Tick APIを維持した。共通27ケースで反復、Visit別Comp・明示的無音、Section連続・ギャップ・ゲート切断・上限・診断を両言語で検証し、既存のCore 24ケースも両言語で通過した。[譜面](../examples/sdk/visit-note-window/repeat.ostf) · [契約とパラメーター](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

図は同じ譜面位置から出る2回のメロディーをSDK実行結果から作図する。目的別索引、言語別API、導入資料、日英ほか4言語の譜面マニュアルと実行例を更新。規格および全フィールドの定義は既存のノート・カット・Compの規則で足りるため6.0.0を維持。C++・Rustの宣言は既存プレビューの範囲。リリース候補コミットの隔離配布試験と公開ダウンロードの照合に進む。

## 2026-11-30　SDK 0.3.0のAPIを音楽制作の目的から選ぶ

5言語の索引に「したいこと → 最初に呼ぶAPI」を追加した。各公開項目の冒頭に用途と得られる結果を記し、引数・戻り値・型メンバーは検索可能なテキストで掲載する。C++のコード区間では、譜面を開く関数からコード譜の表示に使う区間をたどれる。[目的別APIリファレンス](../sdk/reference/README.md)

分割前後のノート、ベロシティ、テンポと秒、コードの区間、表情カーブ、直列DSPの入力・出力を図示し、Core・Liteの範囲選択図も該当操作に掲載した。ノート分割では同じ音高で20 tickの休符、DSPでは左チャンネルの先頭サンプル +1 が2フレーム後に −2 となることをPython SDKの出力で確認。テンポ図はC++のクロック検証例を用いた計算例。全8図をローカルで描画して確認した。[作図の入力と計算](../tools/api_reference_music.py)

公開宣言との再生成比較、5言語の42ページ・1,256項目の用途・結果、図と相互参照のリンク先を確認した。SDK本体の変更、配布物の再構築、公開済みタグの更新は行っていない。次のAPI追加時も用途と結果を記し、有限Visitで同じ小節を再訪するときの再生順と保存位置を説明する図を、対応する実装例と一緒に整備する。

## 2026-11-30　SDK 0.3.0 正式公開と図解リファレンスの検証

発行コミット `34e9873cfacbd09ce21e701a5977a63fda7b70a5`、タグ `sdk-v0.3.0`。TypeScript 381宣言、JavaScript 272実行時エクスポート、Python 477公開名、C++プレビュー89宣言（オーバーロードを含む）、Rustプレビュー37公開項目を掲載。42ページのリンク5,994件と参照SVG 1,142点を検査した。宣言との再生成比較を3環境の配布CIで実施。C++の型と同じ綴りを含む関数にも別の画像・節を割り当てた。 [言語別リファレンス](../sdk/reference/README.md)

Windows・Ubuntu・macOSの配布と、Ubuntu・macOSのネイティブ検証の計5ジョブが成功。Windowsでも発行用npm・wheelを新規導入し、掲載したTypeScript・JavaScript・Pythonの入門例、Coreの24ケース・Liteの13ケースを両実装で確認。区間図の再生成結果はコミットと同一。C++17・Rust 1.85.1の入門例もコンパイル・実行した。GitHub Releasesの全5ファイルを公開URLから再取得し、配布前の長さ・SHA-256・全バイトと一致した。 [検証記録](releases/receipts/SDK-0.3.0.json) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46335619232)

次回は、同じ区間を繰り返す有限VisitとVisit別Compを含む譜面で、演奏順とSource Tickの対応を決める。規格は6.0.0。高度な音声処理・外部エンジン連携等はSDK対応表で継続する。

## 2026-11-30　SDK 0.3.0 発行候補と全公開APIの図解

単体Coreの区間検索を両言語で実装し、境界・スコープ・採用Comp・打楽器・不正値等を共通24ケースで確認。5言語のAPI索引に宣言、利用例、入出力図を対応付けた。候補コミットで配布検証を行い、発行後に公開物を照合する。 [図解リファレンス](../sdk/reference/README.md) · [使用例](../examples/sdk/core-note-window/)

## 2026-11-30　SDK 0.2.0 正式公開と規格・楽曲ライブラリ

発行コミット `0b35ca83e6264ce060f213eda53320a97cf42434`、タグ `sdk-v0.2.0`。Windows・Ubuntu・macOSで両言語の配布パッケージとスキーマを検証し、Ubuntu・macOSのネイティブプレビューを含めたCI全5ジョブが成功した。Lite区間検索は共通入力13ケースと能力照会を各言語で検証。Windowsで発行対象npm・wheelを新規導入し、読譜例の音高列 `[60, 67, 64]` と再生成図のバイト一致を確認した。規格本文は6.0.0を継承する。

ソースZIPに規格案内、図解、5.4の原例13点、6.0の譜面・プロジェクト、Daybreakの試聴音源を収録。5.4の13点は旧公式リポジトリのGit blobとも一致した。公開URLから全5ファイルを再取得し、検証済みファイルとのバイト一致・長さ・SHA-256を確認した。次はCoreの複数トラックと有効Takeをまたぐ区間検索の契約・共通入力を作る。 [公開版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.2.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46331487998) · [公開ファイルの照合記録](releases/receipts/SDK-0.2.0.json)

## 2026-11-30　正式規格・デモ曲をリポジトリの入口に配置

4言語のトップから6.0.0本文、正式規格ZIP、楽曲一覧、試聴音源へ直接進める。5.4と同じ `docs/SPECIFICATION.md` には版別の読み順と継承資料を掲載した。旧公式リポジトリの `examples/` と固定配布ZIPを照合し、13ファイルを `examples/5.4/` に原本のまま収録した。旧デモ曲「A path into the chorus」はSDKの移行経路で6.0.0に変換し、単体Scoreと同一のScoreを内包するManifest 2.0.0のプロジェクトを `examples/6.0/` に収録した。「Daybreak」では元譜と部分編曲の違いを2本のWAVで聴き比べられる。規格とSDKの機能変更はない。 [規格案内](SPECIFICATION.md) · [デモ曲](../examples/README.md)

Windowsで旧版13点のSHA-256とバイト長、6.0曲の単体・内包Scoreの完全一致を確認。6.0の2曲4ファイルをTypeScript・Pythonの両Validatorで読み、89ページから439のローカル参照先を確認した。次にこの配置を含むコミットの配布物を検証する。

## 2026-11-30　公開済み規格の出典リンクを配布検査で扱う

SDK 0.2.0の配布候補の3環境試験で、6.0.0本文に記録済みの正式リリースページをZIP内のファイルとして検査し、失敗した。出典を示す当該版の公式URLを識別し、ローカル依存資料の存在、目録・スキーマのハッシュ検査を継続する。失敗した候補の配布物は発行に使用しない。規格本文、SDK、マニュアルのリンク先や図の内容に変更はない。

## 2026-11-30　区間検索の能力宣言

区間検索をImplementation Profileの `lite-note-window` として照会できるようにした。両言語の能力照会で、Liteへの要求は制限確認を要する `unknown`、Coreへの要求は `unsupported`。この区別を配布試験にも組み込んだ。上の操作に対応する図は同じ検索結果を表示するため変更不要。0.2.0の配布には能力宣言を含むコミットを使用する。

## 2026-11-30　SDK 0.2.0 配布候補

0.1.0版の配布と最新のガイド修正 `fd938ea` を起点に、単体Lite旋律の区間検索を両言語に実装した。全曲の既存の次数・単位・イベント上限を継承し、空範囲でも入力を検査する。仕様原典は固定5.4の `docs/OSTF_LITE.md` §5–7、6.0.0本文のD6-102。規範とスキーマの変更はない。

WindowsでTypeScriptのビルド、両言語で各13ケース（境界、同時音、入力保持、拒否等）を確認した。実データから描くピアノロールと再生成コード、4言語の操作例、両SDKのリファレンス、導入図のパッケージ名を更新した。全API索引を生成し、ローカルのマニュアル・サンプル87ページの参照を検査した。次に候補コミットで3環境の隔離配布検証を行い、成功した配布物をGitHub Releasesに掲載して再取得する。 [使用例](guides/ja/score.md#note-window) · [リリースノート](releases/SDK-0.2.0.md)

## 2026-11-30　SDKのインストールとコード譜の実習

4言語のインストールガイドを更新した。配布パッケージの選択とバージョン確認を図で示し、4小節のコード譜と読み取り用スクリプトは音楽データを扱う任意の実習に移した。AI開発ガイドからもこの実習を参照できる。 [インストールガイド](guides/ja/start.md) · [コード譜の実習](guides/ja/score.md#first-chart)

Windowsの新規Node.jsプロジェクトとPython仮想環境で、譜面やサンプルスクリプトを置かずに導入し、どちらもSDKを読み込んで `0.1.0` を表示することを確認した。案内ページの内部リンクとアンカーを確認し、更新した5点のSVGをレンダリングした。

## 2026-11-30　配布版SDKの導入とAI開発の図解実習

4言語で、GitHub Releasesのファイル選択からLiteコード譜の表示までを案内する実習と、Codex・Claude Codeで同じ譜面のリハーサル用ツールを作る実習を追加。SDKの導入成功例には実行出力の抜粋、AI開発には手順図・依頼文・参考差分・合否条件を掲載した。旧AIガイドの「配布準備中」を発行済み0.1.0への導線に改めた。目的別の15項目は入力・処理・確認方法から既存の利用図と実装図に進める。 [インストール・目的別索引](guides/ja/start.md) · [AI開発](guides/ja/build.md) · [読譜のソース](../examples/sdk/first-chart/)

検証では公式Releaseのnpm・wheelのSHA-256と手元の記録を照合。新規フォルダーでNode.js 24.19.0／npm 11.17.0、Python 3.12.14の仮想環境にそれぞれオフライン導入し、両方ともSDKの版は0.1.0。元譜の4行、コピーの最後のGをDmにした差分、不正入力での失敗、入力バイトの保持を、両言語の読譜例と参考差分で確認した。終端を加えた出力は最終行が `[11520,15360) G`。ライブラリの配布内容に変更なし。

4言語28ページのローカルリンク1278件（節リンク338件）と、各言語15項目の利用図・実装図への接続を検査。配布マニュアルの既存リンク検査も通過した。Codexの起動方法はローカルCLIヘルプと公式文書、Claude Codeの起動方法は公式文書を照合。両製品の対話セッションや生成コードの品質を測定したものではない。今後実機の操作画面を掲載する場合は、クライアント版・対象言語・確認した作例をともに記録する。

## 2026-11-30　図・譜面・音で追える6小節の制作実習

4言語のREADMEと目的別マニュアルに試聴実習を追加。6/8の曲「Daybreak」で、Liteによるコード共有、Core 6.0.0への移行、特定小節の編曲、OSTFPへの保存を追える。JavaScriptのコード譜表示とPythonによる生成・読込をSDK 0.1.0の配布版で実行した。別の固定例でDistributed Session 0.7の重複イベントが1件として受理されること、Daybreakの2分割逆順取得で元の7116バイトとSHA-256が一致することを確認。 [実習](guides/ja/workshop.md) · [入力と処理コード](../examples/sdk/workshop/)

人工音による移調・分離・欠損の修復と、歌声ソフトに音節を渡して音高、倍音、共鳴、子音、息の各設定を変える例を収録。新規WAV 10点、元のScoreと編曲後のOSTFP、実データから描く図3点の再生成がバイト単位で一致。伴奏の2テイクは指定範囲外のPCMが一致し、曲の差分は第4小節のベースノートのみ。40 msの欠損は左右から求めた40フレーム周期で原音と一致し、歌声2テイクは冒頭1020フレーム以降が一致した。

両言語の配布版Validatorで元譜・編曲譜・歌詞付きScoreと編曲後のパッケージを確認。Lite 1.0／Core 6.0のスキーマ、4言語20ページのローカル参照962件（節リンク230件）と配布マニュアルの既存リンク検査も通過した。次に実演奏や歌唱製品を使った例を追加する際は、許諾済みの素材、エンジンの版、原音、処理結果を対応付ける。AI作曲・実楽器の分離品質・自然な歌唱・実ネットワークの同期精度は本教材の測定対象外。

## 2026-11-30　制作例と単機能の組み込み手順を図で対応付けた

READMEから、3人で同じ4小節を作る例と各章の実装手順に進める。15の制作例に入力・処理・出力または分岐の図を追加した。日本語・英語・スペイン語・簡体字中国語ごとにSVGを同梱し、歌声の5つの制御項目には個別に試聴する箇所を示した。[SDKの部分導入と歌声受け渡し](guides/ja/score.md) · [自動アドリブの実行例](guides/ja/sessions.md#adlib) · [時間伸縮の試聴](guides/ja/audio.md#warp)

配布版SDK 0.1.0でLite変換の能力宣言、4小節の和声、ボーカル3音の発音・音高・開始時刻（2500／3125／3750 ms）、セッションの権限者、DSPの出力を照合。Gの小節で5音が境界内に収まり、Fに変更すると対象外として空の候補を返した。両ValidatorおよびLite・Core・Audio Model断片のスキーマ検査も成功した。4言語の16ページでローカル参照666件・節リンク90件を確認し、実装図60点を描画した。

48 kHz・440 Hzの合成単音のWAVを再生成して全バイトを照合。フレーム数は24000と36000、正方向のゼロ交差は220回と330回。先頭・末尾の各12000フレームは一致した。図は両ファイルの5 msごとのRMSから作成した。[WAVの生成例](../examples/sdk/anchored_sustain.py)

この試聴結果は既知の周期を持つ単音の例で、実演や歌唱の品質は未測定。次回実エンジンの例を追加する場合は、対象素材、エンジンの版、変更区間と比較音源を対応させて記録する。

## 2026-11-30　4言語の目的別マニュアルと単機能の実装例

GitHubのREADMEと3冊のマニュアルで英語、日本語、スペイン語、簡体字中国語を選べる。各章から言語を切り替えると同じ題材に移る。15枚の図でLite譜・コード進行・歌声受け渡し、共同制作・分散セッション・クラウドDAW・AI生成、単機能の音声ツールを解説した。[楽譜と歌声](guides/ja/score.md) · [共同制作とAI](guides/ja/sessions.md) · [音声編集](guides/ja/audio.md)

配布版SDK 0.1.0で、Liteの4和音を両言語で展開し、歌詞とノートの対応、セッションの権限者、ゲイン・ディレイの出力を掲載例と照合した。両言語のValidatorでScoreとセッションを検査した。新しいLiteとCoreのサンプルおよびAudio ModelのJSON断片5件を各スキーマと照合した。リンク検査では74資料から283の参照先を確認し、図とナビゲーションはSVGを描画して確認した。[Liteの4小節](../examples/sdk/four-bars.ostfl) · [3母音のScore](../examples/sdk/three-vowels.ostf)

次に実エンジンを統合する際は、今回の設計例に対して入出力、対象区間外の保持、試聴結果をそのエンジンの版とともに記録する。今回の検証範囲は文書とSDKサンプルで、歌声の自然さ、ステム分離の精度、ネットワーク越しの同期は未測定。

## 2026-11-30　OSTF 6.0.0 と汎用SDK 0.1.0を正式発行

規格・SDKに独立したタグ `ostf-v6.0.0`、`sdk-v0.1.0` を付け、どちらも検証済みコミット `d64393976ac76e5874f2ac4789f5e077de8994b3` に結び付けた。前回の検証済みnpm、wheel、ソースZIPをそのまま配布した。規格ZIPは同じ監査記録の目録と全52ファイルを照合して梱包し、再展開して検査した。

GitHub Releasesの公開URLから5ファイルすべてを認証なしで取得し、全バイト・長さ・SHA-256を照合した。各ファイルの識別情報は `STATUS.json` の `publication.githubRelease` に保存した。SDKコードの変更や再ビルドは行っていない。次の開発対象はC++・Rustのプレビュー拡充、追加DSP、高度なオーディオ編集、外部エンジン連携。npm・PyPIへの登録は別工程。 [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

## 2026-11-30　OSTF 6.0とSDK 0.1.0の発行準備完了

発行対象コミット `d64393976ac76e5874f2ac4789f5e077de8994b3` で、Windows Server 2022、Ubuntu 24.04、macOS 15にnpmとwheelを隔離導入し、SDKの能力宣言、CLI、適合試験、配布ファイルの照合に成功した。C++・RustのプレビューもUbuntu・macOSで試験した。 [3環境の配布試験と2環境のネイティブ試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46314573220)

同じコミットから作ったソースZIP 2個がバイト単位で一致した。Windowsで展開した291ファイルのCRCと目録の290件のハッシュを照合し、固定5.4の89ファイルを復元した。マニュアルとサンプル61件から226の参照先を確認した。ローカルのnpm、wheel、ソースZIPの名前・長さ・SHA-256は[検証記録](../STATUS.json)の `releasePreparation` にある。

正式発行は所有者の指示を待つ。追加のDSP処理、C++・Rustの操作拡充、実製品同士のOSTF Tools相互運用は今後の開発として追跡する。

## 発行準備対象のSDK 0.1.0と公開API索引

SDKの配布版を0.1.0にそろえ、版に合う導入例と変更履歴を用意した。[公開API索引](../sdk/PUBLIC_API_INDEX.md)はTypeScriptの公開宣言376件、SQLiteの追加入口1件、Pythonの公開名473件を各定義に結び付ける。配布試験が索引をソースと照合する。生成文書で外側のProduction pinを省略した場合も、有効なコンテキストのProduction pinを内側の実文書と照合する。

RC5の[3環境の隔離配布・ネイティブ試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46313275334)が成功した。Windowsの0.1.0でTypeScriptの76試験、Pythonの66試験、18スキーマと両CLIの試験、61資料から226参照先へのリンク照合が成功した。新規に検査した公開名と宣言元も一致した。Validator変更後の[RC5配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46313873041)も成功した。0.1.0の正確な配布ファイルとクリーン環境での実測は次の工程で記録する。

## Validatorで入れ子の生成スナップショットと再現性グラフを検査

両言語に版を指定したOSTFP読込と生成コンテキスト検査を追加した。独立した上限で内側のOSTFPを開き、親の音楽状態と比較する。両Validatorが新しい形式を自動判別し、再現性1.1.0の主張・観測・資源・処理の参照を調べる。[APIと戻り値](../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot)

WindowsでTypeScriptのビルドと18スキーマを含む両SDKの適合試験が成功。正常なZIPの終了値は0。内側に別のScoreを格納して全メンバーのダイジェストを更新した例と、存在しない主張を指す観測は、両CLIとも終了値1で同じ文書・JSON Pointerを返した。入力ZIPのバイトを再照合した。次は発行対象となる資料と、指定したSDK配布物の隔離インストールを照合する。

## 分散・生成・再現性の全構造を持つ6.0文書

D6-103で3種の付随文書の版を採用した。原典5.4スキーマとの差分を許可した箇所に限定し、軽量な準備済みセッション・証拠文書も受理する。両SDKの一般読込に版結合、権限者とアクティブID、資源束縛の検査を追加した。[独立した作成例](../examples/sdk/full_companions.py)

WindowsでTypeScriptのビルドと76試験、Pythonの66試験、全18スキーマのコンパイル、59資料・158参照先の照合、両SDKによる公開配置との適合試験、19系列・89原典の照合、旧目録版6の再読込に成功した。新規ZIPで共有するスナップショット資源、セッションイベント、Scoreの保持、権限者・対象ID・pinの不一致を確認した。SDKはRC5。次は候補Validatorが新しい役割の組み合わせを扱う経路と、隔離インストールでの配布検証を確認する。

## 未知の補足文書と必須指定の保持

配布目録版6のManifestとSDK RC4の一般読込で、第三者の補足・メタデータ文書を扱えるようにした。Windowsで両SDKが任意・必須文書のバイナリをそのまま取り出し、ZIP原本と必須指定を保持した。既知のLite本文との不一致、予約済み系列を別の役割へ置く入力、対応範囲外の曲名編集を拒否した。15スキーマのコンパイル、版5の既存配布物の再読込、59資料・157参照先の照合が成功。[追加文書の規則](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#任意補足文書)

RC3の[隔離配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46310922639)が成功した。次に5.4の生成・再現性・分散セッションの全構造を新しい6.0プロジェクトに束縛する方法を策定する。

## 自作のScoreからOSTFPを作成する

SDK RC3に `packageScore` / `package_score` を追加した。ホストが指定するIDと題名でManifestを作成し、Scoreの原本バイトを格納し、ZIPを読み直した結果を返す。固定5.4と6.0に対応する。[空のScore](../examples/sdk/empty-score.ostf)と[両言語の保存手順](../sdk/DEVELOPER_GUIDE.ja.md#自作スコアを新規プロジェクトとして保存する)を追加した。

WindowsのTypeScriptビルド・76試験、Pythonの66試験、15スキーマを使う候補の適合試験が成功。両言語が独立して生成したZIPのSHA-256は、空のScoreが `7dd0fd71d0b0886488029a96f16b497da52f9ce799e799065e6f2f1e0971ea3f`、固定例02が `2943310fbecb362774c5056f636c049cfb4a4ce9a98f3389f116d8d4a73acbd7` で一致した。プロジェクトIDは `p1`、題名は「習作 🎵」。RC3の隔離導入と5.4でアクティブに使える文書の6.0への継承を次に確認する。

## 継承・時計・拡張・読込規則の採用

6.0本文にD6-102、104～107、110、111の適用範囲と具体例を追加した。19系列の原典、原文の十進数による時間判定、未知拡張の扱い、操作ごとの能力、完全バイトの保持、Unicode 15.0.0のパス照合を、両SDKから独立して読める。発行前の採用判断を機械可読台帳と突き合わせる検査も追加した。[6.0本文](../spec/6.0/SPECIFICATION.md#継承と適合性の判断)

Windowsで15スキーマをコンパイルし、両SDKで6つの役割と旧版からの移行を含む配布配置の検査、59資料・156参照先の照合が通った。SDK RC2は[3環境の隔離導入と両ネイティブ試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46309115867)で全5ジョブが成功した。次は新しいプロジェクトを書き始める手順と、5.4の活動中の文書を6.0で利用する条件を整理する。

## 音声モデルの相互検査を配布環境で再現する

TypeScriptが生成した全ケースを一つの隔離Pythonプロセスへ渡すようにした。両SDKで読み取りの成否、素材の完全バイト、診断コード・文書・JSON Pointerを比較し、処理件数も照合する。Windowsで候補・初期草案を含む対象試験と、両CLIによるSTFTの2件の診断・Render保留・入力保存の照合が通った。次はRC2の配布環境の結果と6.0の判断台帳を確認する。

## 固定版と6.0を共通の入口から開く

TypeScript `0.1.0-rc.2` とPython `0.1.0rc2` に `openProject` / `open_project` を追加した。単体ScoreとOSTFPをバイトで識別し、入力の宣言に合う読込処理と上限を適用する。原本は完全バイトで取得できる。対象はCore 5.4.0・6.0.0、Manifest 1.4.0・2.0.0。初期草案は専用の入口で開く。[両言語の使用例](../sdk/DEVELOPER_GUIDE.ja.md)

WindowsでTypeScriptをビルドしソース試験75件、Pythonで65件が通った。19系列・原典89ファイルの照合も通った。RC1の[ソース配布版のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46307709069)ではUbuntuのソースZIP再現、Windows・Ubuntuの隔離導入、両ネイティブ試験が成功。macOSでは音声モデルのPython子プロセスが30秒でタイムアウトした。次に同じ試験ベクトルの起動をまとめ、RC2の隔離導入と規範本文の採用範囲を照合する。

## 正確なコミットから規格・SDK・資料をまとめるソース配布

`python tools/package_source.py --edition` はGitに保存したバイトを読み、規格版・両SDK版・コミットを記録する。索引とチェックサムは配布ZIP内に生成する。規格、SDK、ツール、全サンプル、試験、ライセンス、進捗記録を一緒に受け取れる。[取得後の使い方](SCHEMA_AND_DOCUMENTATION.md#offline-field-reference)

Windowsでコミット `4408634` から2回生成した285ファイルのZIPは完全一致した。サイズ8,016,664バイト、SHA-256は `52022a9bacd434a3d2e1d99fdb93fb4777fc4b152fcecfdaea52ae3a4b8f1063`。展開先でチェックサムと5.4原典89ファイルを照合し、59件のマニュアル・説明付きサンプルから156か所のローカル参照先を確認した。この再現試験をUbuntu配布CIに追加した。SDK配布候補の[3環境の隔離導入](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46306323780)と[項目リファレンス版のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46306927106)は成功。次に規格の判断台帳と採用範囲を照合し、単体ScoreとOSTFPの利用手順を両SDKで確認する。

## 6.0のオフライン項目リファレンス

配布目録版5に、同梱する15スキーマから生成するHTML索引と系列別ページを追加した。各項目のJSON Pointer、制約、子スキーマ、条件分岐と参照先を読める。原典5.4の別版文書も同梱ZIPから参照できる。日英READMEにある[生成手順](SCHEMA_AND_DOCUMENTATION.md#offline-field-reference)で同じ資料を作成できる。

WindowsでHTMLを独立して解析し、16ページ、4,222か所の定義・項目等と5,394件のリンク先を照合した。15スキーマのコンパイル、過去の目録版4の読込、TypeScript・Pythonの候補版適合試験が成功した。ページ欠落、バイト変更、ハッシュを再計算した変更の各試験で不整合を検出した。Windowsで隔離導入済みRC1のCLI一括試験も両言語で完走した。次に実際の配布環境の結果と、実装者向けの使用例・対応範囲を照合する。

## Windowsの配布CLIが報告するファイルの照合

配布候補の[CI 46305443007](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46305443007)でUbuntu・macOSの配布試験とC++・Rustの試験が成功した。Windowsではnpmとwheelが導入され、Liteの出力内容・SHA-256・長さ・メディア型が一致した。PythonとNodeが一時ディレクトリ名のチルダを `~` と `%7E` で表したため、URIの文字列比較が失敗した。

導入監査でURIをローカルのパスに戻して比較し、出力先に空白、チルダ、`#`、`%` を含む回帰ケースを加えた。Windowsでは3通りの表記から同じファイル名を復元した。内容識別子の比較は従来どおり全項目を対象にする。クリーンなローカル作業ツリーの再試行は展開資料の読取権限で中断した。次に修正後のWindows配布試験を完走させ、オフラインで読める6.0項目リファレンスを整備する。

## 汎用SDKの初回配布候補 0.1.0-rc.1

TypeScriptは `0.1.0-rc.1`、Pythonの配布メタデータは `0.1.0rc1` に進めた。モジュール名、CLI名、公開APIは維持した。npmとwheelの説明にはローカルインストール、能力宣言の取得、単体スコア検証の手順を記載した。npmが出力したロックファイルに固定コンパイラの取得先と完全性ハッシュを記録した。[TypeScript](../sdk/typescript/README.md)・[Python](../sdk/python/README.md)

Windowsのビルド、TypeScript全74試験、Python全64試験、19系列の台帳照合が成功。両SDKの照会で同じSDK版と5件のofferを確認した。ローカルの隔離配布試験は新しいnpmとwheelのインストールと版の照合まで成功し、CLI一括試験で180秒の上限に達した。先行する規格本文の配布CIは[46303808089](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46303808089)で成功した。次にこのSDK候補をクリーンなコミットからWindows、Ubuntu、macOSで照合し、対応範囲と各成果物の識別子を記録する。

## 配布目録から読める規格本文

目録版4の `specificationEntryPoint` に、6.0の文書版、継承の優先順、19系列の原典、移行・保存・実行の境界をまとめた。元のスキーマと規範章は同梱の5.4原典ZIPから回収できる。検査・変換の文書と任意のOSTF Tools草案もオフライン配置に含めた。日本語・英語のREADMEから同じ入口を開ける。[発行準備版の規格本文](../spec/6.0/SPECIFICATION.md)

Windowsで15スキーマをコンパイルし、本文からの全Markdownリンクが配置内に解決すること、19系列の原典パスが固定台帳にあること、入口の差し替えの拒否、両SDKでの移行と復元を確認した。版3の既存配置も再検証した。版識別子採用工程の配布検証は[CI 46303176593](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46303176593)で成功した。次工程は初回SDK候補の版、実行対象、配布パッケージに同梱する利用手順を揃え、隔離インストールで確認する。

## D6-101で6.0の文書版とスキーマ識別子を採用

Core `6.0.0` とManifest `2.0.0` の結合、付随6役割の版、新規スキーマ10件のURIを規格側で決定した。候補版を読み書きしている利用先では、採用に伴うデータの再書き出しは不要。固定5.4と初期草案には、それぞれ従来の版結合を適用する。[規格の判断](../spec/6.0/DECISIONS.md#5-d6-101--60-のネイティブ識別子)・[機械可読の版](../registry/native-migration-draft-1.json)

Windowsで採用前後の配布目録を比較し、スキーマ15件とライセンス1件の全記録が一致した。両方の配置でスキーマ15件をオフラインコンパイルした。継承19系列の台帳検査、草案の18スキーマ・外部参照65件の照合、両SDKの候補版結合試験が成功。試験には6役割を同時に使うOSTFP、5.4への投影、元ZIPの復元、採用した付随文書の版を改変した目録の拒否を含む。先行する[DSP](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46301752100)と[SDKの5つのoffer](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46302412589)の配布CIも成功。次は、5.4の19系列の規範と6.0の差分を、オフラインで読める配布物の入口から辿れるようにする。

## 利用先から照会できるSDKの操作と制限

両SDKのImplementation Profileで、単体Lite変換、ExpressionのSource Tickレーン取得、ノートvelocity提案、Portable DSP直列レンダリング、固定OSTFPの比較観測作成を別々のofferとして照会できる。ホストは系列・版・操作に加え、各claimの制限も読める。Windowsのソース版で両宣言が固定スキーマに適合し、5件のofferと全claim・依存宣言が一致した。[操作の一覧](../sdk/API_REFERENCE.md#describe-this-implementation)

TypeScriptのビルドと全74試験、Python全64試験、継承19系列の台帳検査が成功した。隔離インストール後の宣言一致も配布監査に追加した。この時点で新しい配布監査結果は未取得。次工程はCore・Manifestと付随文書の版結合を規範本文、台帳、スキーマ生成で照合し、発行前に決定できる識別子を確定する。

## Portable DSPのゲインと整数遅延から音声を出力

48 kHz・ステレオの3フレームに、逆相の2倍ゲインと2フレームの遅延を適用した。テール込みの5フレームが固定版・移行した候補版ともに期待バイトと一致した。出力補正量は1、サブノーマルは正のゼロ。入力が非有限の場合と乗算オーバーフローでは、失敗したフレーム・チャンネルを報告し、それ以前に完了したフレームだけを返した。固定例04の複合グラフは対応範囲外として拒否した。[入力グラフ](../examples/sdk/serial-delay.dsp.json)・[両SDKの呼出規約](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

WindowsでTypeScriptビルド・全74試験、Python全64試験、固定資料と契約台帳の照合、サンプルDSPの固定スキーマ検査が成功。固定版の17契約すべてに限定した実装経路がある。モジュール全体の適合、Productionのミックス、楽器や他のDSPノードは別途検証する。次は、測定した操作と制限をSDKのImplementation Profileから利用先が読み取れるようにする。観測作成工程の配布CIは成功した。[配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46301049029)

## 保存結果の比較から新規Observationを作成

固定例09で、25バイトの素材が宣言どおり保持されていること、参照の36バイトとは一致しないこと、両方のJSON値が等しいことをTypeScript・Pythonで測定した。新規Observationには実行時刻、観測者、環境、比較した素材IDと真偽値を記録した。合計61バイトの上限を60に下げた比較は両SDKが拒否した。原本に収録された3件の `not-run` を維持し、実行結果1件を加えた両サンプルの出力が固定スキーマに通った。[TypeScript/Nodeの例](../examples/sdk/observe_equality.mjs)・[Pythonの例](../examples/sdk/observe_equality.py)

WindowsでTypeScriptビルド・全73試験、Python全63試験が成功。固定5.4 SDK Contractで部分実装は16操作となった。次はPortable DSPの対応プリミティブで、明示的なクロックとサンプル列を入力して実際の音声出力を計算する。条件付き比較や生成プロセスの再実行は残る。先行するExpression解釈の配布CIも成功した。[配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46300401463)

## Expressionのノート提案と競合を実行レポートに記録

固定例03と6.0候補版の両方で、ホストが許可した先頭ノートのvelocity提案は60、保存された値は80となった。同順位で値が異なる2レーンは `priority-tie` として両方のIDを報告し、数値を返さなかった。共通の派生例14件で必須レーンの優先、重み付き平均、偶数丸め、クランプ、所有Clipと発音位置などを確認した。[試験入力](../sdk/fixtures/expression-velocity.json)

WindowsでTypeScriptビルドと全72試験、Python全62試験、固定資料と契約台帳の照合が成功。17契約のうち15操作に部分実装がある。次はReproducibilityの保存結果のバイト一致を実際に測定し、観測記録を作る。Portable DSPの実レンダリング、Expressionの演奏時計と他の宛先も残る。先行するレーン計算の配布CIは成功した。[配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46299582278)

## 固定版と候補版のMusical Expressionレーンを計算

固定例03と移行した候補版で、Source Tickの7例を両SDKで計算した。線形レーンでは15,360で0.5、46,080で0.825となり、終端61,440では値がない。段階レーンは終端直前まで0.5を保持した。未知の語彙、予約語彙と矛盾する下限、後続点の時刻重複・値域超過も検出した。Scoreのvelocityは80のまま。WindowsでTypeScriptビルド・全71試験、Python全61試験、固定資料19系列・89ファイルの索引検査が成功した。[共通入力](../sdk/fixtures/expression-source-lanes.json)

次は固定例03のノート所属、発音位置、複数レーンの優先順位、数値マッピングを使ってノートへの提案を求める。先行する提案作成工程の配布CIはUbuntu・macOSで成功した。Source Tick上限工程の過去の実行ではmacOSの配布ジョブが失敗し、後続の音声時計・契約台帳・提案作成工程で配布検査が成功している。[提案作成のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46298442609)・[過去の実行](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46296755749)

## 閉じた音楽スナップショットから編集提案を作成

両SDKで固定例08から、曲名とリビジョンだけを変更する747バイトの提案を作成した。提案原本のSHA-256は `349cdf46b53eeea51122260a04f05f19b9ab2174678b696e894b5b906a346ce1` で一致し、受信側は保持した二つの目録と素材から提案を再構築し、文書の変更範囲を確認できた。保護された曲名の変更、未宣言の変更、上限より1バイト大きいメッセージは拒否した。歌詞のテキスト素材を追加・削除する別例では、素材の宣言と文書側の参照を両SDKで照合した。[使い方と送信例](../sdk/DEVELOPER_GUIDE.ja.md#編集前後のスナップショットから提案を作る)

WindowsでTypeScriptビルド・全70試験、Python全60試験が成功した。素材の差分レシピ作成は残作業。17契約のうち14操作に部分実装があり、Expression解釈、Portable DSPレンダリング、観測文書作成の3操作は未実装。次は固定例03の語彙・レーン・解釈規則を使い、実際に計算した値と競合の証拠を扱う。先行する音声時計の配布CIは成功。[配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46297334499)

## 17のSDK契約と公開APIの対応を照合

素材の範囲読み出し、目録、フラグメント、トランザクションの準備・照会・確定・破棄、生成ジョブの受け付けについて、公開APIと実行試験を照合した。台帳には13操作の部分実装を記録した。編集提案の作成、Expressionの解釈、Portable DSPのレンダリング、Reproducibility観測文書の作成の4操作には実装が残る。SDKの対象範囲と進捗記録が食い違えば、固定版の17操作を照合する検査が失敗する。[操作別の実装と制限](../sdk/API_REFERENCE.md#sdk-contract-coverage)

WindowsでTypeScript全69試験、Python全59試験、固定資料19系列・89ファイルと契約台帳の照合が成功した。次は閉じた二つの音楽スナップショットから、文書の編集許可範囲と保護範囲を照合してEfficient Exchangeの提案原本を作成する。原典は固定配布物内の `docs/SDK_CONTRACT.md` §3。[固定版の展開手順](../baseline/README.md)

## 音声素材の時計で秒数上限を照合

固定例04を候補版に移行し、Productionの `source-audio` に束縛された48,000 HzのPCM WAVEで、末尾14,400フレームが十進値0.3秒と一致することを確認した。末尾の1フレームでは、1/48,000秒を挟む二つの十進上限を両SDKが区別した。範囲外の終端、空区間、上限ゼロ、Manifest側の素材IDを渡した場合も共通ケースで検査した。[開発者向け使用例](../sdk/DEVELOPER_GUIDE.ja.md#音声素材の末尾から03秒を選ぶ)・[8件の共通ケース](../sdk/fixtures/source-frame-limits.json)

WindowsでTypeScriptのビルド、バイト契約46試験とGeneration Exchange 9試験、Pythonのバイト契約42試験とGeneration Exchange 5試験が成功した。固定資料19系列・89ファイルの参照検査も成功した。候補APIの範囲は、パッケージに束縛された整数PCMの素材内時刻。前工程の配布CIはこの記録の時点で実行中。次はSDK Contractの17操作について、機械可読の実装状態と既存の実行証拠の食い違いを解消する。[前工程の配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46296755749)

## 元の譜面と演奏順で異なる長さを比較

候補Core 6.0.0のSource Tickと単一の有限VisitのPerformance Tickについて、元のJSONに書かれたBPMと秒数上限を整数比で比較する規則をD6-104に採用した。両SDKで同じ入力を使い、逆順のVisitでは冒頭480 Tickが譜面上で0.48秒、演奏順で0.24秒になることを確認した。テンポ変更をまたぐ0.72秒について、上限ちょうどと `0.719999999999999999` の超過も識別した。[入力例](../examples/sdk/decimal-clocks.candidate.ostf)・[仕様判断](../spec/6.0/DECISIONS.md#8-d6-104--id時間変換)

WindowsでTypeScriptビルドと45試験、Pythonの41試験、初期草案と候補版のスキーマ・SDK統合検証が成功。128区間と129区間の境界、譜面末尾、未宣言の長さ、固定5.4への誤適用を検査した。19系列・89ファイルの固定資料参照も照合した。次の工程は、音声素材の実サンプルレートと素材内のSource Frame範囲を同じ秒数上限に照合すること。前工程の音楽スナップショット投影は配布CIで成功した。[配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46295585170)

## 親プロジェクトから音楽スナップショットを作成

両SDKに固定5.4の投影を実装した。Score、Production、Expression、DSPとその束縛を保持し、生成・再現性・交換履歴と履歴専属の素材を除く。結果には元のZIPと省略パスを返す。音楽文書と履歴が同じDSP係数を参照する場合に、係数の完全バイトと音楽側の束縛が残ることを確認した。所属不明の補助文書や、意味を判定できない拡張を含む親の投影は保留する。[サンプル](../examples/sdk/musical_snapshot.mjs)・[4つの照合値](../sdk/fixtures/musical-snapshot-projection.json)

WindowsでTypeScriptビルド・44試験、Pythonの40試験が成功した。固定例03・09・10・12の出力ZIPのSHA-256は両言語で一致した。例10の実行サンプルは11メンバーの親から8メンバーを残し、編集開始用の目録を作成した。先行する準備済みスナップショット目録のCIも成功した。次はM5の時刻比較について、6.0候補Scoreでの十進境界・有限Visitの適合例と、固定版Offerの比較結果を照合する。[先行工程のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46294597637)

## 準備済み音楽スナップショットをトランザクションの起点にする

両SDKで固定例10の内部ZIPから3,589バイトの音楽目録を作成し、同じSHA-256でトランザクションホストを初期化できた。生成コンテキストの作成と目録の作成で、音楽文書・素材の所属検査を共通化した。受信側でも、生成・再現性・交換履歴が残る目録の `musical-snapshot` 宣言を拒否する。[両言語の使用例](../sdk/DEVELOPER_GUIDE.ja.md#音楽スナップショットを編集の起点にする)

WindowsのTypeScriptビルド・43試験、Pythonの39試験が成功した。生成履歴を含む親、再ハッシュした誤った目録、所属しない素材を検査した。次は親の履歴記録と資源を分類し、音楽文書も使う素材を保持した独立スナップショットを作成する。直前の転送目録工程はCIで成功。過去の `186692c` のmacOS試験は再実行でも候補スキーマのタイムアウトとなった。後続コミットで同じ配布検査は成功している。[全プロジェクト転送目録のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46293137454)・[過去の再実行記録](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46289516827/job/141437162467)

## 固定5.4の全プロジェクトから転送目録を作成

両SDKが固定版の6つのOSTFP例から全メンバーを識別し、Efficient Exchange 1.0.0のBoundInventoryを作成した。例04では、元のZIPとは別に、目録本体3,540バイトと送信用レコード8,380バイトを得た。両言語の目録のSHA-256は一致した。任意の未知文書の原本保持、未知の必須文書・外部素材・サイズ超過の拒否も検査した。[APIと使用例](../sdk/DEVELOPER_GUIDE.ja.md#ostfp全体を転送する目録を作る)

WindowsでTypeScriptビルド・42試験、Pythonの38試験、19系列・89ファイルの参照検査が成功した。配布パッケージの試験対象にも追加した。先行する素材範囲応答のCIは成功した。次の工程は、履歴を含まない音楽スナップショットについて、Score・Production・Expression・DSPと素材の所属を検査して転送目録を作成すること。[素材範囲応答のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46291995063)

## 許可された素材からEfficient Exchangeの範囲要求に応答

両SDKに `readBlobRange`／`read_blob_range` を実装した。ホストが依頼者に対するアクセス権を判断し、SDKが完全な素材の識別子、半開区間、チャンクのSHA-256を確認して返信する。応答のJSONとBase64を含むサイズを事前に計算し、上限超過時は素材の取得前に拒否する。[利用例](../sdk/DEVELOPER_GUIDE.ja.md#許可した素材の一部を返す)

WindowsでTypeScriptビルド・41試験とPythonの37試験が成功した。固定例08の応答ex-004とex-010は両言語で原典の値と一致した。空素材、許可のない要求、選択区間外の改変、応答サイズの1バイト差も確認した。次は固定1.0のInventory作成を、完全なプロジェクトの記述から進める。生成入力工程のCIは成功。前々工程のmacOS配布ジョブでは候補検査が15分のタイムアウトに達したため、失敗ジョブを再実行した。[生成入力工程のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46291309849)・[再実行対象](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46289516827)

## 候補パッケージの生成入力を照合

両SDKがManifest 2.0.0のアクティブな生成コンテキストを選び、解決済みの依存資源、コンテキスト原本、外側のZIPの識別子を確認できるようになった。両言語で、同じコンテキストを含む別バイトのZIPを新規に検査でき、古いZIPの識別子を使った再開は拒否された。再現性の主張IDを指定した場合、未解決の外部素材を持つ場合、第1草案の入力も拒否された。[規格](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#アクティブな要求と結果の設計案)・[使用例](../sdk/DEVELOPER_GUIDE.ja.md#生成入力を選び同じファイルで再開する)

Windowsの候補統合試験・TypeScriptビルドと40試験・Pythonの36試験が成功した。Pythonの第1草案の生成結果で依存チェックが飛ばされる編集中の回帰を既存試験が検出し、呼出位置を復元して再実行した。直前のレポート／代替音源工程はCIでも成功した。次は、SDK Contractの `readBlobRange` に必要なアクセス許可、完全バイトの識別、範囲とチャンクの検査を両言語で扱う。[先行工程のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46290484426)

## 解釈レポートと代替音源の申告を継承

Expressionの解釈レポートと証拠素材ID、Portable DSPの代替音源の関係・根拠を候補スキーマで固定5.4と同じ構造に戻した。5.4の保存済み代替音源を両SDKで開くと、作者が申告した関係と根拠を取得できる。例05の関係を近似、根拠を作者申告とした入力で、両SDKは同じ申告と元と同じ選択リージョンを返した。[規格](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合)・[SDKの表示例](../sdk/DEVELOPER_GUIDE.ja.md#保存された代替音源の申告を表示する)

WindowsでTypeScriptビルド・40試験、Pythonの36試験、候補スキーマとSDKの統合試験が成功した。未知のレポート根拠、重複した証拠ID、未定義の音響等価性の値はスキーマが拒否した。実装レポートの構造には試験入力を使い、音響測定は行っていない。第1草案の再生成物19ファイルは先行版とバイト一致した。次は生成要求で利用する候補OSTFPのアクティブなコンテキストと入力の識別を扱う。

## ExpressionとPortable DSPの未知の拡張を原本で受け渡す

候補スキーマに5.4の文書ルートおよびDSPグラフの名前空間付き拡張を復元した。TypeScriptの `readOstfpDocumentBytes` とPythonの `read_ostfp_document_bytes` は、Manifestに宣言された正確なパスとSHA-256を照合し、文書とパッケージの原本を返す。適用版は固定5.4・第1草案・6.0候補の3組。[スキーマの差分](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)・[両SDKの使用例](../sdk/DEVELOPER_GUIDE.ja.md#未知の拡張を含む同梱文書を取り出す)

WindowsでTypeScriptビルド・40試験、Pythonの36試験、候補のローカル／公開候補IDによるスキーマ検査とSDK統合試験が成功した。固定例03・04・05から作成した3パッケージでは、拡張の原本保持と、意味を確認できない編集に対する拒否を照合した。誤ったハッシュ、パスの大文字小文字による宣言衝突、異なる版の組み合わせも両SDKが拒否した。先行工程の配布記録v2はCIに合格した。次はExpressionレポートとDSP代替音源の宣言に残る試作時の制限を、証拠の扱いと合わせて見直す。[先行工程のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46288907781)

## インストール済みSDKの機能宣言を配布記録に収録

配布検証記録v2はnpmとwheelから取得したImplementation Profileを個別に保存し、バイト長・SHA-256・実装ID・SDK版をオフラインで照合する。WindowsでTypeScriptの816バイトとPythonの804バイト、両アーカイブ、候補スキーマとカタログの再生成を照合した。1バイトの変更と、ハッシュを更新して言語を取り替えた例を拒否した。旧記録v1は履歴として検証でき、現行記録を要求するモードでは拒否された。Windowsの記録は変更を含む作業ツリーで取得した。

前工程のoffer選択はUbuntu・macOSの配布・ネイティブ検査にも合格した。次はExpressionとPortable DSPで継承する拡張の構造と、未解釈の文書を原本のまま取り出す両言語のAPIを整備する。[前工程のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46286976383)

## ホストが要求する操作を一つのofferで照合

両SDKに `selectOffer`・`select_offer` を実装した。ホストはモジュール契約版、文書版、操作、機能IDと上限を同時に指定できる。宣言に記録された依存関係も確認し、条件を満たす最初のofferと、それまでに調べた候補の診断を返す。対応が不明な私有機能は未解決になる。固定例では、ローカルで縮約できるofferと閲覧だけのofferを併せて初めて満たせる要求は選択されない。[4つのofferのサンプル](../examples/sdk/implementation-offers.json)・[ホスト側のコード](../sdk/DEVELOPER_GUIDE.ja.md#複数のofferから選ぶ)

WindowsでTypeScriptビルドと40試験、Pythonの36試験、候補スキーマ統合検査が成功。サンプルは固定Implementation Profile 1.0.0のスキーマを通過した。前工程の機能宣言APIはUbuntu・macOSで各2ジョブが成功。次は候補規格の版結合と、SDKが扱う文書・操作の対応範囲を配布物から引けるようにする。[前工程のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46286053902)

## SDKに対応する変換方向を問い合わせる

両SDKの公開APIが、呼び出した実装を識別するImplementation Profile 1.0.0のバイト列を返す。最初のofferは単体のLite 1.0.0とCore 5.4.0の双方向変換を扱う。claimの変換方向、対象版、制限、自己宣言という根拠を読み取れる。候補Score 6.0.0を直接渡す要求はこのofferの対象外になる。[API](../sdk/API_REFERENCE.md#describe-this-implementation)・[使用例](../sdk/DEVELOPER_GUIDE.ja.md#sdkの対応機能を取得する)

WindowsでTypeScriptのビルド・39試験、Pythonの35試験が成功。候補スキーマ統合試験では両SDKの出力を固定スキーマで検証し、異なる実装IDと共通のclaim・offer・依存関係を照合した。同じ試験で固定例の展開・厳密な縮約も実行した。先行工程のカタログv3はUbuntu・macOSのCIでも成功した。次は、ホストが要求した個々の機能IDを、選択したoffer内のclaimと照合する。[先行工程のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46285527974)

## 候補配布物だけで固定版の規範を照合

候補カタログv3に5.4.0の公式ZIP、照合用ロック、規格計画を含めた。Windowsで独立に作成した2件のカタログがバイト単位で一致し、ステージングしたZIPの10スキーマで7種類・60件の文書をオフライン検証した。ZIPを改変した場合と誤った定義を指定した場合の拒否、旧カタログv2の読み込み、候補スキーマと両SDKの試験も確認した。[候補配布物の構成](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)

先行工程の固定版交換形式の照合はUbuntu・macOSの4ジョブでも成功した。次は、第三者ホストがSDKに問い合わせられる機能宣言と、宣言が指す実装・検証範囲を照合する。正式規格のアクティブ文書の結合と公開SDKの対応範囲は引き続き策定中。[先行工程のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46284867214)

## 独立交換形式の版とスキーマを6.0候補に結合

Plugin Context、Generation Exchange、Implementation Profile、Lite、Efficient Exchangeについて、5.4の固定スキーマを適用する識別子と版を規定し、機械可読な台帳に収録した。変換報告書とTransfer Inventoryを含む7種類の文書を、それぞれのルートまたは定義へ結び付けた。例08・13はカタログから個別メッセージを取り出し、インベントリ2件は元バイトのハッシュと長さを検査した。[規範と対応表](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#独立して交換する固定版文書の識別)

Windowsで原本照合した10スキーマをオフラインで登録し、文書・メッセージ60件を構造検証した。それぞれの版を `6.0.0` に置き換えた対照と、Plugin Contextで対象Scoreだけを6.0.0に変えた対照は拒否された。候補スキーマのTypeScript・Python試験、19系列・89メンバーの台帳検査も成功。先行のコード反復修正はUbuntu・macOSの配布CIで成功した。[CI実行記録](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46284094661)

次は、ステージングする候補配布物からもこの機械可読台帳と固定版の原典・スキーマを参照できるようにする。正式版のアクティブ文書の結合と公開SDKの操作範囲は継続課題。

## コードのない小節を含むLiteを厳密に往復

展開元が `["C","G",null,null]` の4小節でも、旧SDKは誤って `["C","G"]` を反復候補に選び、再展開時の不一致で変換を拒否していた。両SDKで、小節を候補周期だけずらしたときにすべてのコードが同じ位置関係・ラベルで現れることを確認するよう修正した。有効な入力を固定仕様どおりに戻せる。[使用例と規則](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#厳密なlite書き出しの拒否)

Windowsで各SDKに対し、コードなし・C・Gから作れる1〜8小節の全9,840通りを独立した最短周期の計算と照合し、再展開したScoreの論理値一致も確認した。TypeScriptビルド、`bytes.test.mjs` 38件、Pythonの `test_bytes.py` 34件が通過した。配布検査には入力5例を追加した。

前工程 `b467acb` のUbuntu 24.04とmacOS 15では、隔離したnpm・wheelのConverterで公式例の3種類の損失、明示したラッパーの変換、既存出力の維持が確認できた。ネイティブ候補を含む4ジョブが成功した。[CI実行記録](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46283592041)

次の工程では、Lite本体と変換報告書のように一つの固定版スキーマが複数の文書形を定める場合を含め、6.0と併用する独立形式の識別・参照解決を規格と照合する。

## プロジェクトIDを保持するOSTFP→Lite変換を両Converterに追加

TypeScriptとPythonのSDKはラッパー専用IDを指定できない場合も変換報告書を返す。`ostf-convert collapse-package-lite` は既定でプロジェクトIDを保持する。Windowsで公式例03を渡した結果、両CLIの報告書は全項目が一致した。固定版の例06にある演奏指示、Expression文書、プロジェクト識別の損失を確認した。最小ラッパーはIDの明示で正規Liteを生成でき、既存出力を指定した再実行では保存済みバイトが維持された。成功・拒否の報告書を固定版の共通定義とLiteスキーマで照合した。[実行例](../examples/sdk/lite-expansion.md)

WindowsでTypeScriptのビルドと両SDKの該当試験が通過した。直前の同梱文書対応 `f5a1828` の配布CIも成功した。[CI実行記録](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46282894634)

次は、コードが置かれていない小節を含む有効なLiteが、展開と厳密な逆変換を往復できるか確認する。

## Lite書き出しで失われる同梱文書をManifestの順に特定

両SDKが、固定OSTFPの厳密なLite変換で `manifest.json` の `/documents` に加え、変換できない各文書のパスを返す。固定5.4.0の公式例03で `expression.json`、公式例04で `production.json`、`dsp.json`、`example.json` を確認した。各項目は文書全体を指し、報告書のSHA-256とバイト長は入力ZIPに一致した。補足文書63件と64件の試験で、診断がちょうど上限64件に収まる場合と超過する場合も区別できた。[使用例](../examples/sdk/lite-expansion.md)

WindowsでTypeScriptをビルドし、`bytes.test.mjs` 38件とPythonの `test_bytes.py` 34件が成功した。一つ前の記譜・MIDI損失対応はUbuntu 24.04とmacOS 15の配布・ネイティブ候補の4ジョブが成功した。[CI実行記録](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46282177317)

次に、呼び出し元が元プロジェクトの識別情報を維持する場合を扱い、公式例06が示す演奏指示・Expression文書・プロジェクト識別の3種類の損失を同じ入力で照合する。

## 記譜とMIDI制御イベントをLite損失として個別に報告

同じノートを保持できても、Liteには楽譜のパート・譜表やサステインペダルのCC64を記録できない。両SDKが `/notation` に `notation-data`、`/tracks/0/clips/0/midiEvents` に `midi-expression` を返すよう修正した。Windowsで両言語の単体・パッケージ厳密変換試験が通過した。入力例は公開移行APIを経て候補Coreとなり、ローカル配置・公開予定配置の15スキーマを用いる検査も完走した。[共通試験入力](../sdk/fixtures/lite-collapse-cases.json)

直前の `ade0410` で追加した隔離npm・wheelのLite試験は、Ubuntu 24.04とmacOS 15の配布ジョブで成功した。ネイティブ候補の2ジョブも成功。`STATUS.json` のGitHub保存状態をリモートdevelopの実態に合わせ、正式リリースの有無を明示した。[CI実行記録](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46281624693)

次は、OSTFPでProductionやExpressionを含むとき、パッケージ全体の拒否報告から対象の文書と意味を特定できる範囲を固定版のLite変換規則と照合する。正式リリースの残作業は規範本文と版の確定、公開SDKの対応範囲の決定、対象配布物の検証。

## OSTFP全体のLite書き出しで失われる位置を照合

Manifestにだけ存在する別タイトルを `manifest.json` の `/title` に `unsupported-field` として報告するよう、両SDKを修正した。同じ報告書で `arrangement/melody.ostf` の複数トラック、または歌詞文書・フレーズの損失を位置付きで取得できた。拒否報告書のSHA-256とバイト長は入力ZIP全体と一致した。WindowsでTypeScriptビルドと厳密変換2試験、Pythonの対応2試験に成功した。

配布監査ではnpmとwheelからこの4試験を実行する。Python試験は実際にロードしたモジュールの場所も照合する。前段の `d4ec448` はUbuntu・macOSの4ジョブで成功した。[CI実行記録](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46280953809)

次の確認は、この変更を含むコミットからの隔離配布監査と、厳密なLite書き出しで記譜やMIDI表現を含む場合の損失分類。正式規格の版結合とSDKのリリース対象操作の確定は継続する。

## Liteで保持できないトラック・歌詞・サブタイトルを特定

両SDKの厳密なLite変換で、2本のトラックは `/tracks` に `multiple-tracks`、日本語の歌詞と対訳を別文書にした例は `/lyrics/documents` と `/lyrics/phrases` に `lyrics-structure` を返すよう修正した。以前はいずれも `unknown-required-semantics` だった。既存の構造上の拒否、入力の識別情報、出力を作らない条件を維持した。[両言語共通の試験入力](../sdk/fixtures/lite-collapse-cases.json)

候補Coreの編集APIでサブタイトルを追加し、5.4へ投影してから厳密なLite変換を試した。両言語の拒否報告書は全項目が一致し、固定版スキーマの `$defs/ConversionReport` を通過した。対象は投影後の固定Core、位置は `/song/subtitle`。WindowsでTypeScriptのビルドと該当する厳密変換試験、Pythonの `test_bytes.py` 34件、候補スキーマ検査が成功した。一つ前の `dc02dd2` はUbuntu・macOSの配布とネイティブ候補の計4ジョブが成功した。[CI実行記録](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46279527128)

次は、同じLite損失分類をOSTFPのScoreメンバーに対して検証し、同時に生じるManifest側の損失と各文書の位置が独立に残ることを確認する。

## 19系列の候補対応表とLiteからの往復

固定5.4.0から継承する19系列について、候補で用いる文書版、固定版で交換する範囲、保存・移行の扱いを互換性資料にまとめた。`tools/check_conformance_inventory.mjs` で全19系列の版、系列の過不足、固定配布物89メンバーを照合した。[互換性資料](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

日本語歌詞と分数時刻を持つ固定Lite例 `examples/01-song.ostfl.json` を両SDKで展開・移行し、候補Core 2,459バイトが両言語で一致した。逆投影した固定Coreと、厳密なLite変換後に再展開したCoreもバイト一致。Windowsで15スキーマの候補検査を実行し、ローカル配置と公開予定配置の両方で成功した。移行修正 `f6f51a0` の隔離配布とネイティブ候補はUbuntu・macOSとも成功した。[配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46278913014)

次は、候補で編集したScoreにLiteで表現できない項目がある場合について、厳密な逆変換の診断位置と原本保持を両言語で照合する。正式リリース判定には各系列の規範差分、公開識別子とSDKの対応操作の確定が残る。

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

## 保存Renderの再発行と未知拡張のレビューを区別

再発行付きの移行計画が成功した場合にのみ書き出すこと、未知拡張の保留が残る場合は対象パスと原本を保全することを仕様とSDK READMEに追記した。既存のWindows両Converter実測を根拠とする文書変更。CI 46258978642は記録時点で未完了。

## 保存Renderと未知のProduction拡張が併存する移行を検証

再発行が可能な5.4入力に未知ホスト拡張を加えた対照を作り、再発行の明示後も両Converterがproduction.jsonのレビューを要求し、原本を維持することを確認した。Windowsの対象試験が通過。追加ケースの隔離配布CIは未確認。

## 保存Renderのレビュー抽出を隔離配布で確認

CI 46258573400の4ジョブすべてが成功した。対象Productionの完全バイト抽出と上書き拒否を隔離npm・wheelで確認し、後続のレビュー対象外Score拒否のWindows実測と区別した。公開方針と対応表に反映。次は候補で読み取れるProductionの未知拡張が保存Renderと併存する場合の移行保留を照合する。

## 保存Renderレビュー抽出の対象境界を確認

保留対象のProduction文書の抽出に続けて、同じZIPのレビュー対象外Scoreを指定すると両ConverterがSDK.UNRESOLVED_RESOURCEを返し、出力を作らないことを確認した。Windowsの対象試験が成功。追加した拒否対照の隔離配布は未確認。

## 保存Renderの抽出条件を適合資料へ反映

保存済みRenderの再発行が未指定の場合の診断、Production原本の抽出、出力上書き拒否の確認範囲を移行草案とSDK対応表に反映した。CI 46258573400は記録時点で実行中。文書変更のみのためSDK実行は追加していない。

## 保存RenderのConverter移行手順を整備

既存CLIテストと仕様を照合し、移行保留からProduction抽出、明示再発行、候補履歴の検証までをSDK READMEに記載した。検証の履歴IDを対象Renderから特定する方法も追記した。文書変更でCLIの新規実行は行っていない。

## Converterで保存Renderの移行レビューを照合

固定5.4の保存Renderが移行保留のとき、両ConverterがProduction原本を取り出し、同じ診断・パス・元ZIPと出力の識別子を返すことを確認した。再実行による上書きを拒否し、元ZIPも保持した。Windows対象試験が通過。隔離配布の追加ケースは未確認。

## 保存Renderの移行レビューでProduction原本を抽出

固定5.4の保存Renderを通常移行が保留するケースで、両SDKが対象パス、診断、元Productionと元ZIPの完全バイトを返すことを確認した。抽出上限が元文書より1バイト少ない場合はSDK.RESOURCE_LIMITで拒否。Windows対象試験が通過し、隔離配布は未確認。

## STFT窓係数の隔離配布結果を反映

CI 46258004416のUbuntu・macOS全4ジョブが通過し、両SDKの候補読込で窓の束縛と係数長の対照を確認した。保存Renderの入力欠落・ハッシュ不一致は後続のWindows実測として区別した。次は5.4からの移行計画が保存Renderのレビューが必要な場合に元文書を返す経路を照合する。

## 保存RenderのSTFT窓ハッシュ不一致を検証

同一の窓素材とManifest束縛を維持し、保存Renderの入力ハッシュだけが異なる候補を両SDKがSDK.INVALID_MANIFESTで拒否した。WindowsのAudio Model対象試験が通過。今回の対照の隔離配布は未確認。

## 保存RenderのSTFT窓入力欠落を検証

候補OSTFPで正しい長さの窓素材とProduction束縛を維持し、RenderのdataInputsから窓だけを外した入力を両SDKがSDK.INVALID_MANIFESTで拒否することを確認した。WindowsのAudio Model対象試験が通過。隔離配布と音響処理は未確認。

## STFT素材窓のバイト形式と診断を仕様に追記

係数形式と長さ、所有Productionへの明示束縛、保存Renderのデータ入力に必要なハッシュを明記した。Windowsで検証した正常例と2種類の診断を根拠とする文書変更。隔離配布CI 46258004416は記録時点で実行中。次はマスク・窓素材を持つ保存Renderで、データ入力の欠落を独立して検証する。

## 候補STFT窓係数の束縛と長さを両SDKで検証

FFTサイズ2に対してfloat64le係数2個とRender入力の束縛を持つ候補を受理し、窓素材が未解決の候補と係数1個の候補を別々の診断で拒否した。WindowsのAudio Model対象試験が両SDKで成功。隔離配布と音響処理の実行は未確認。

## STFTマスクの束縛条件を仕様に反映

候補OSTFPのSTFTマスク読込について、ZIP内に素材が存在する場合も所有Production文書の明示束縛が必要なことを記録した。前工程の両SDKの対照を根拠とする文書変更。先行の正常ケースのCI 46257672564は両OSネイティブが成功し、隔離配布は記録時点で実行中。次はSTFT窓係数の素材を持つ場合の明示束縛とバイト数を照合する。

## 候補STFTマスクの明示束縛を検証

ZIP内の素材とハッシュを維持したままProductionのマスク束縛だけを外した候補を、両SDKがSDK.UNRESOLVED_RESOURCEで拒否した。WindowsのAudio Model対象試験は通過。新ケースの隔離配布は未確認。

## 正常な候補Audio Modelの原本保持を両SDKで照合

同一の候補OSTFPをTypeScript・Pythonで開き、元ZIPと明示束縛されたSTFTマスク素材のバイト一致を確認した。Windowsの対象試験は成功。先行の拒否対照を含むCI 46257331232は両OSの全4ジョブが成功した。新しい正常対照の隔離配布は未確認。

## Audio Model読込の検証範囲を対応表に反映

草案・候補の両SDKで確認した拒否ケースと、TypeScriptの候補正常読込をSDK対応表に記録した。CI 46257331232は両OSのネイティブ候補試験が成功し、追加のAudio Model試験を含む隔離配布は記録時点で実行中。次は配布結果を確認し、候補正常形のPython読込も同じ入力で照合する。

## Audio Modelの旧入力を移行レビューで扱う条件を明記

組み込み窓と素材ID、readyと未解決IDの矛盾を、元ZIPとProduction文書を保全したまま扱う方針を互換性文書に反映した。隔離配布監査が対象の両SDKテストを選択することを確認した。CI 46257331232は記録時点で実行中。今回の変更は文書のみ。

## 候補OSTFPのAudio Model読込を草案の診断と照合

候補版のScoreとProductionの版・ハッシュを整合させた対照を作成した。組み込み窓と素材IDの併記、readyと未解決対象の併記を両SDKが草案と同じ診断で拒否した。WindowsのAudio Model対象試験が通過。隔離配布と音響処理は未確認。

## Audio Modelのスキーマ対照を両SDKの読込で確認

組み込みSTFT窓と素材IDの併記、およびready編集プランと未解決IDの併記を、同じ草案OSTFP入力で両SDKが拒否する回帰試験を追加した。WindowsのAudio Model対象試験は成功。候補版Readerの同じ入力、隔離配布、処理エンジンの実行は今回未確認。

## Audio ModelのEditPlan状態の構造差分を対照

固定5.4スキーマが許すreadyと未解決IDの併記を、候補のローカルと公開予定IDで拒否する回帰試験を追加した。readyの正常形と、未解決IDを持つunresolvedの保存形を確認した。WindowsのTypeScript候補適合試験が成功。Python、隔離配布とAudio Modelの実行は今回未実施。

## STFT窓参照の5.4と候補の構造差分を実測

組み込み窓と素材IDの併記が固定5.4スキーマでは通り、6.0候補のローカルと公開予定IDでは拒否されることを確認した。候補の組み込み窓（素材IDなし）と素材窓の正常対照も通過した。WindowsでTypeScript候補適合試験が成功。Python、隔離配布、実処理は今回未実施。

## 固定5.4と6.0候補の構造差分を整理

移行台帳のJSON Pointerと候補スキーマを照合し、6系統の構造差分と移行への影響をスキーマ資料に追記した。ローカルで候補継承監査とTypeScript側の候補適合試験が成功した。Pythonと隔離配布は今回再実行していない。次は候補の制約によりレビューが必要なAudio Model入力を固定版との対照で確認する。

## 公開予定スキーマと現行規範資料の一致を再確認

7616c36で候補配置を生成し、16バンドルファイルの照合、15スキーマのオフラインコンパイル、同梱規範資料の作業ツリーとのバイト一致を確認した。公開方針に再現手順を追加した。公開URLへの配置は行っていない。次は仕様の変更分類と公開スキーマの継承関係を照合する。

## 履歴退避と原本復元の隔離配布結果を記録

CI 46256197194のUbuntu・macOS全4ジョブが成功した。任意補足の候補からの原本復元と、Windowsで確認した現在状態の5.4投影を対応表で区別した。正式発行に向けた規範本文・識別子の確定と、残るSDK契約の検証は継続する。

## 退避済み補足文書が現在状態の5.4投影に出ないことを確認

候補から現在状態を5.4へ投影し、退避文書と原本ZIPの両方が出力に含まれず、除外した履歴IDが結果に返ることを両SDKで照合した。Windowsの草案スキーマ適合試験が終了コード0で完了。追加した投影対照の隔離配布は未確認。

## 候補の履歴復元と現在状態の投影の扱いを明記

任意補足文書の明示退避を、候補への変換、元ZIP復元、現在状態の5.4投影まで追跡できるようにした。Windows両SDKの実測に加えてUbuntuの隔離配布CI 46256197194が通過。macOS隔離配布は記録時点で実行中。次は現在状態の投影に退避済みメンバーが混入しないことを両SDKで直接検証する。

## 任意補足文書の退避でパスの大文字小文字を検証

Manifestと異なる大文字小文字のパスを渡すと、両SDKがSDK.INVALID_ARGUMENTで拒否する回帰ケースを追加した。完全一致する指定での候補移行と原本復元も含め、Windowsの草案スキーマ適合試験が終了コード0で完了した。今回のケースを含む隔離配布CIは未確認。

## 任意補足文書の候補移行・復元を手順化

Converterの既存適合試験と照合し、移行計画から6.0候補への変換、5.4原本の完全復元までをSDK READMEに追記した。明示パス、未使用の出力先、復元時の識別子を記載した。文書変更で新規の実行試験は行っていない。追加API回帰を含むCI 46256197194は記録時点で実行中。

## 未対応の任意補足文書を候補の履歴から復元

未対応かつ任意の補足文書を明示指定で退避して候補へ変換し、候補で文書がアクティブにならず、履歴復元で元の5.4 ZIPが完全一致することを両SDKで確認した。Windowsの草案スキーマ適合試験が終了コード0で完了。隔離配布CIの追加ケースは未確認。

## DSP補足文書のハッシュ検証が両OSの隔離配布で通過

CI 46255726775のUbuntu・macOSでネイティブ候補試験と隔離配布試験の全4ジョブが成功した。ハッシュ拒否は隔離配布の候補適合で確認した。SDK対応表と状態を更新した。次は対応外の任意文書を履歴に退避した場合の候補往復と、明示選択に必要な条件を照合する。

## DSP補足文書の隔離配布と製品非依存の検証範囲

CI 46255458309でUbuntu・macOSの隔離配布とネイティブ試験が通過し、補足文書の往復を配布版で確認した。ハッシュ拒否を追加したCI 46255726775は両OSのネイティブ試験が通過し、隔離配布は記録時点で実行中。SDK対応表は独立試験で得た証拠を記載する構成に揃えた。

## 補足文書の対応範囲を適合台帳から参照可能にした

Manifest分類から任意補足文書の規範草案へリンクし、DSP補足文書の保持とハッシュ不一致に対する両SDKの実測を対応表へ反映した。適合台帳検査で19分類と固定89ファイルを確認した。追加のSDK実行は行っていない。CI 46255726775はUbuntuネイティブが成功し、残り3ジョブは記録時点で実行中。

## DSP補足文書の適合条件を規範草案へ反映

候補Readerが本文をJSONとして解釈する前に、展開した完全バイトをManifestのSHA-256と照合することを追記した。逆投影表では現在対応する任意補足文書のファミリーと版を特定した。前工程のWindows実測を根拠とする文書変更で、新規の実行試験は未実施。

## DSP補足文書の完全バイト照合に拒否ケースを追加

補足文書のJSONに改行だけを追加し、Manifestの旧SHA-256を保持した入力を追加した。構造上有効な宣言でも両SDKがSDK.INVALID_MANIFESTを返すことを、Windowsの候補適合試験で確認した。先行の往復テストはCI 46255458309のUbuntu・macOSネイティブジョブとUbuntu配布ジョブで成功し、macOS配布ジョブは記録時点で実行中。追加した拒否ケースの隔離配布結果は未確認。

## 任意のDSP補足文書の逆投影を両SDKで照合

固定5.4例04、候補編集後、5.4投影後で、補足文書のManifest宣言と完全バイトが一致することをPython側でも確認した。投影ZIPのSHA-256はTypeScriptと一致。Windowsの候補適合試験全体が終了コード0で完了した。隔離配布CIでの追加ケースは未確認。

## 候補OSTFPから5.4への投影条件を役割別に記録

TypeScriptとPythonの逆投影実装、候補適合試験、移行契約を照合し、後方書き出し章に各文書の出力版と例外を追記した。保存Render、Prepared Session、証拠の別返却、旧出力に含まれない履歴を区別した。文書のみの変更で実行試験は未実施。次は任意補足文書の完全バイト保持を候補往復の検証項目として照合する。

## 候補スキーマの識別子と文書版を対応付け

適合性と版管理の本文に、候補URIの組み立て方とCore・OSTFP・6つの同梱文書役割の対応表を追加した。候補版の公開配置をローカル生成し、16収録ファイルの識別と15スキーマのオフラインコンパイルを確認した。SDK実装差分はない。次は5.4への投影可否を文書の役割別に照合する。

## 配布監査の記録を再照合

Windowsの隔離配布成果物をコミット ecbe0fe に結び付け、npm・wheel・CLIログ・セッションログのハッシュを再確認した。UbuntuとmacOSはCI 46254744555で成果物の検証・アップロードが成功し、公開APIで成果物IDとZIPのSHA-256を確認した。ダウンロードURLからZIPを取得できなかったため、CI外でのバイト照合は未確認。次は候補スキーマの識別子と規範本文の対応を確認する。

## 有限Visit時間比較の仕様判断を記録

Plan全体の時刻軸、Visit順、Section順、Score durationの有無による境界を6.0の決定記録へ反映した。Windowsの隔離npm・wheelで確認済みの挙動を記述した変更で、SDKの実行時変更はない。修正コミット80073b9のGitHub Actions 46254744555でUbuntu・macOSのネイティブ候補試験と隔離配布ジョブがそれぞれ成功した。アップロード成果物の独立再照合は未実施。正式リリースに向けて、候補スキーマ識別子と適合性台帳の対応を引き続き確認する。

## 配布CIの候補Score時間比較を修正

Ubuntu・macOSの隔離配布CIの失敗をスキーマ付きWindows監査で再現した。草案スキーマ監査に残っていた6.0.0の拒否期待を受理に修正し、未対応6.1.0の拒否を追加した。WindowsでTypeScript・Pythonを使う草案スキーマ監査全体が終了コード0で完了。次は修正コミットのUbuntu・macOS配布CIと成果物を確認する。

## 有限Visit時間比較の隔離配布監査

Windows x64で ecbe0fe を npm パッケージとPython wheelにビルドし、新規の隔離先にインストールした。sdk-distribution-kj8I4w が終了コード0で完了し、duration省略、逆順Section、先行Visitのオフセット、両端の範囲外拒否、厳密十進比較を実配布入口から確認した。最新変更の他OSでの実行は未確認。次は候補仕様のリリース判定に必要な検証項目と現行のCI証拠を照合する。

## 有限Visit時間比較の先行Visitオフセット

480 Tickの先行Visitを配列の後ろに置き、ordinalで定まる再生順に従って後続Visitの範囲を解決することを検証した。Windowsのビルド済みTypeScriptとPythonソースで、720から1440までの比較と、開始前・終端超過の拒否を確認した。隔離配布用の回帰ケースを更新した。隔離配布での実行結果は未確認。

## 並べ替えた有限Visitの区間をまたぐ時間比較

後のSectionから先のSectionへ進むVisitを作り、異なるテンポの境界をまたぐ部分範囲で厳密時間を検証した。WindowsでTypeScriptビルド済み出力とPythonソースに対し、0.60秒ちょうどを受理し0.599999999999999999秒を拒否することを確認した。同じ対照を隔離配布監査に追加した。隔離環境の結果は未確認。次は別Visitの長さが先行オフセットに加算されるケースを照合する。

## 有限Visitの厳密時間比較でScoreのduration省略に対応

明示比較APIは省略時に有限Visitのソース範囲を使用する。WindowsでTypeScriptをビルドし、両SDKで0.96秒ちょうど、僅かに短い上限、明示null、Visit終端未満の宣言を検証した。隔離配布監査に省略ケースを追加した。配布CIの実行結果は未確認。次は並べ替えた複数ソース区間をまたぐ比較を照合する。

## SDKの製品非依存方針を現行資料に反映

開発計画と状態台帳から製品固有の統合目標・試験項目を外し、独立したホストとツールの相互運用を対象にした。音階追加、ノート分割、ベロシティ変更は共通操作として残し、説明とテスト名を操作名に揃えた。既存の実装と公開契約を検索し、削除済みの製品専用API・アダプターが現行経路に残っていないことを確認した。過去の進捗記録と固定5.4資料は履歴として扱う。実行時の変更はない。次は有限Visitの時間上限比較で、候補Scoreの任意フィールドの扱いを確認する。

## 候補6.0の有限Visitに厳密十進時間比較を適用

明示的な時間上限比較APIが、従来の5.4と草案に加えて候補6.0.0のScoreを受理する。WindowsでTypeScriptを再ビルドし、候補の960 Tick・62.5 BPMに対し0.96秒ちょうどは受理、0.959999999999999999秒は拒否することを両SDKで確認した。隔離配布監査に同じ対照を追加。仕様の仮称や保存形式、既存Offerのワイヤー規則は変更しない。正式発行の判断根拠を製品非依存の適合証拠に統一した。

## Visit再生前提の照会に有効な演奏ロールを追加

TypeScript・PythonでVisit Part、該当Source TickのplayingRole、Track既定値の順に解決し、値と由来を返す。経路照会と同じPart置換検証を使い、固定Noteゲートは従来のまま。5.4 OSTFP・候補・逆投影でロール置換、別Visitの同じソース時刻のロール、半開終端のTrack既定値を照合した。Windowsで候補適合スクリプト、TypeScriptビルド、Audio Model回帰が成功。隔離配布CI結果は未確認。

## OSTFP移行前後でVisitの再生前提を照合

5.4原本、6.0候補、5.4逆投影のすべてで、fixed PartのNoteが320 Tickで発音しVisit終端480 Tickで切れる前提を確認した。次のopen Partは外部実現を要求し、固定Noteゲートを返さない。Windowsの候補適合スクリプトでTypeScript・Pythonの両方が通過した。出力は事前照会であり、音声レンダリングは行っていない。

## OSTFP往復で有限Visit・共有素材・ProductionのScore pinを照合

有限Visitと明示ロール置換を持つScoreを、Production・Expression・CoreとExpressionが共有する素材付きのOSTFPで検証した。5.4 OSTFPから草案と候補を経て5.4へ投影し、経路・Part・素材束縛・ProductionのScoreハッシュを照合した。元の5.4 ZIPは履歴から完全バイトで復元し、両SDKで投影パッケージのSHA-256が一致した。Windowsの候補適合スクリプトが成功。隔離配布CIの追加ケースは未確認。

## 候補Core移行で有限VisitのPartを完全バイト保持

5.4の対照Scoreを草案、候補6.0、5.4投影へ通した。Visitをordinalの逆順で記載し、同一Trackの明示的なDirection置換と空配列を含めた。Windowsで候補スキーマの受理、TypeScript・Pythonの候補バイト一致、両SDKの経路一致および5.4投影と元バイトの完全一致を確認した。実行は候補適合スクリプトのソースSDK経路。追加ケースは配布CIでも実行する。次は素材やProductionを伴う候補OSTFPで同条件を照合する。

## 有限Performance Planの隔離Validatorを3環境で確認

クリーンな7bb5583からのWindows監査 sdk-distribution-L2cwBh と、CI 46252021493のUbuntu・macOS配布で、登録済みnpm・wheel入口が5.4単体Scoreと候補OSTFPの計画を同じ値で返し、欠落した計画を拒否した。CI成果物2件をダウンロードし、配布ZIPのSHA-256、実行コミット、内包ファイルとCLI成功ログを再確認した。Windowsの今回の監査はスキーマ入力なし。次は世代間移行で計画の実現条件と参照を維持する範囲を点検する。

## 隔離npm・wheelの有限計画Validator試験を追加

配布CLI監査で、5.4単体Scoreと6.0候補OSTFPに対し有限計画の固定期待値を照合し、存在しない計画のJSON診断と終了コードを検査する。計画と入力を固定し、npm・wheelの登録済み実行入口を使用する。JS構文と差分検査を実施。隔離配布監査の実行結果は次回記録する。

## 有限Performance PlanのValidator CLIを追加

TypeScript・Python両CLIに --performance-plan PLAN_ID を追加。既存の版判別とScore・OSTFPの計画検証を再利用し、成功時は区間とPart、失敗時はJSON診断を返す。Windowsで候補単体・候補OSTFPを両CLIで検査し全出力が一致、欠落計画は全組み合わせで終了1・SDK.INVALID_STRUCTUREを確認した。同じ候補OSTFPの成功ケースを候補CIへ追加した。通常のValidator経路は既存のまま。

## 準備済みセッションの再束縛でVisit Part変更を拒否

TypeScript・Pythonで、区間に加え、既定の実現方式とVisitのPart宣言を比較する。演奏時間を維持した状態でopenをsilentに変更した候補は拒否し、計画名だけを変えた候補は受理できる。WindowsでTypeScriptビルドと共通入力の拒否ケース、Pythonの拒否・許容ケースを確認。候補CIにもPart変更の対照を追加した。既存の保存形式は変更しない。

## TypeScript・Pythonの有限経路でTrack Partを検証

単体Scoreと検証済みOSTFPの経路APIで、Visit Partの実現方式、同一Trackのロール、およびソース区間と交差する置換先を検査・投影する。省略と空配列を維持し、関連TrackのplayingRole重複を拒否する。WindowsでTypeScriptをコンパイルし、同じ候補のPart出力がPythonと一致し、両者が区間外の置換を拒否することを確認した。C++との共通CI照合を追加した。再生処理は別工程。

## TypeScript・Pythonの検証済みOSTFPから有限計画を取得

既存のOSTFP検査結果に有限計画の読み取りメソッドを追加した。単体経路と同じ処理を使用し、検証済みScoreからTitle等の編集やセッション作成を経ずに区間を取得する。WindowsでTypeScriptのビルドと両言語の単体・候補OSTFP・セッション間の区間照合が成功した。候補CIに同じ比較を追加。Partの意味検査は次工程。

## TypeScript・Pythonで単体Scoreの有限経路を取得

単体Coreの計画をIDで取得し、既定の実現方式、Visitの開始位置と全区間を返す公開APIを追加した。セッション検証と区間処理を共通化し、既存のセッション入力とアンカーを維持した。WindowsでTypeScriptをコンパイルし、同じ候補Scoreについて両言語の単体投影とセッション投影の一致を確認。Pythonの終端・ライフサイクル試験も成功した。Partの検証とOSTFPからの直接入口は次工程。

## RustのOSTFP読み取りから有限計画を直接参照

検証済みOSTFPのScoreバイトを複製せず、計画・区間・Partを取得する入口を追加した。ManifestのScore版と照合し、単体Score APIと同じ処理で投影する。逆順の2区間にまたがる同じplayingRoleを1回だけ置換できる対照を追加。Windows Rust 1.85.1の通常19件と共通候補1件が成功した。先行CI 46250741858のUbuntu・macOS候補ジョブも成功した。

## RustのVisitロール照合で重複と重複区間を拒否

固定5.4 COMPLETE_MANUALの同一TrackのplayingRole非重複規則に従って、関連Trackのロールを開始Tick順に検査し、ID重複を拒否する。Visitごとに全Directionを走査する代わりに、Track単位で索引を再利用し、ソース区間と交差する範囲を検索する。同じDirectionが複数のソース区間と交差しても置換先は一つとして扱う。Windows Rust 1.85.1の通常19件と候補相互運用1件が成功した。

## 共通候補OSTFPでRustのVisit Part投影を照合

TypeScriptが生成する共通候補OSTFPに、同一TrackのplayingRoleを置換するVisitと、Direction終了・開始境界で交差せず空の置換を持つVisitを追加した。Rustが実現方式とロール・置換をordinal順に返し、区間経路は準備済みセッションと引き続き一致する。Windows Rust 1.85.1の通常19件と相互運用1件が成功。C++側の共通入力の新ケースはCI待ち。

## Rustの単体Score経路でVisit Partとロール置換を検査

Trackの実現方式、任意ロール、置換先の省略と空配列を返す。同一Trackの有効なplayingRoleと半開ソース区間の交差を確認し、未解決Track・競合の置換漏れ・区間外の置換を拒否する。固定5.4配布の現行例には有限計画が見つからなかったため、5.4形式の対照入力を作成した。Windows Rust 1.85.1通常19件と候補相互運用1件が成功。再生と音声処理は対象外。

## Rustで単体Scoreの有限Performance Planを取得

計画IDを指定して既定実現方式、Visit順と全区間の開始位置・長さを取得する読み取り専用APIを追加した。準備済みセッションと同じ区間検証を使い、既存のAPIは維持する。Windows Rust 1.85.1で通常18件と、TypeScriptが生成した候補OSTFPから取り出したScoreの計画とセッション経路を完全照合する追加1件が成功。Part設定と再生は対象外。次は単体5.4入力の適合範囲を照合する。

## GitHubの候補配布成果物を取得して再検証

CI 46249954906のUbuntu・macOS成果物を取得した。GitHub APIのZIP SHA-256と一致し、展開後のnpm・wheel、候補スキーマ、規範資料、監査ログ、往復試験入力が検証を通過した。両方の監査開始・終了が20c7de8のクリーンな作業ツリーに対応する。Visit全区間の利用例をAPIリファレンスに追加し、WindowsでTypeScriptを再ビルドした後にPythonと同じ区間出力を確認した。初回のローカル確認は古いdistを使用して失敗した。正式発行と未対応領域は残る。

## CI成果物を期待するソースコミットに照合

成果物検証器に --source-commit を追加した。CIでは監査開始・終了がクリーンで、両方のコミットが実行コミットと一致する場合に検証を通す。ローカルWindows監査成果物で、記録されたコミットを受理し、別コミットを拒否し、既存の --scope 照合も通ることを確認した。前回のCI 46249954906は確認時点で進行中で、リモート成果物のダウンロード照合は未実施。

## 配布CIの候補証拠を再検証可能な形で保存

成功した各OS配布ジョブに14日間の実行成果物を追加した。対象は隔離試験用npm・wheel、目録、草案と候補スキーマ、監査ログ、固定の往復試験入力。インストール先やキャッシュは対象外。Windowsのクリーン監査成果物から同じ集合だけを取り出し、SDK対応範囲付きで検証器が成功することを確認した。GitHubでのアップロードとダウンロード後の再照合は次のCIで確認する。

## クリーンなWindows候補配布の全監査を完了

Windows x64のNode 24.19.0、Python 3.13.9、TypeScript 5.9.3、setuptools 77.0.3でe225cdfのクリーンな開始・終了を記録した。sdk-distribution-wlL0vmの隔離npm・wheel、候補適合ログ、公開候補15スキーマ、再生成目録、再配送と保存往復を検証した。成果物検証器をSDK対応範囲付きで再実行した。先行のCI 46249293989はUbuntu・macOS候補・配布の4ジョブが成功。正式発行と未検証領域は残る。

## 候補配布の生成元照合を仕様資料に反映

候補生成時の原典照合、履歴成果物の再検証、発行先の応答バイト照合を配布目録の文書に記載した。適合台帳で19系列・固定資料89件の参照を確認。CI 46249293989は確認時点で実行中。次は文書更新後のクリーンな作業ツリーで、候補スキーマを含むWindows隔離配布監査を実行する。

## 配布候補の規範資料を生成元のチェックアウトと照合

候補配布監査で収録した規範資料を、改行正規化後の生成元ファイルと完全バイト比較する。従来の履歴成果物検証は同梱目録との照合を維持する。ローカルで正常な候補配置を受理し、規範資料を改変して目録のハッシュも更新した場合は生成元照合が拒否することを確認した。この対照を候補配布試験に追加した。実際の発行先や正式識別子は別工程。

## 公開候補の再生成と目録外ファイル拒否をCIに組み込み

独立した2つの出力ディレクトリで候補公開配置を作り、目録と収録22ファイルのバイト一致、および15スキーマのオフラインコンパイルを確認した。候補・継承・規範資料・ルートの4箇所で追加ファイルの拒否を確認し、同じ対照を配布監査に組み込んだ。目録v2は全体の集合検査を使い、旧目録は従来の検査を維持する。配布CIでの追加ケースの実行結果は未確認。

## 公開候補スキーマ配置の未収録ファイルを拒否

ローカルで目録v2の公開候補を再生成し、15スキーマをオフラインでコンパイル、固定5.4資料89件と19系列の参照を台帳検査した。検証器は規範資料に加え、配置ルート、候補スキーマ、継承スキーマの実ファイル集合を目録と照合する。正常配置を受理し、ルート、候補、継承の各場所に未登録ファイルを追加すると拒否することを確認した。正式識別子と発行先での照合は残る。

## 隔離配布SDKで分散セッションの再配送と監査ログを確認

CI 46248605108はUbuntu・macOSの配布監査と候補ジョブがすべて通過した。再配送試験と独立ログの照合を含む配布監査手順を公開方針に記載した。Windowsのローカル監査 sdk-distribution-IlcXsk でも、TypeScript 5.9.3のビルド、隔離npm・wheelの実行、再配送ログと配布物識別子の照合が成功した。この実行ではスキーマ入力を使わず、監査中の文書更新があるため単一のクリーンなコミットには帰属させない。実ネットワークや時刻同期の試験は含まない。次は配布対象環境での再現性と公開スキーマの残条件を照合する。

## 分散セッションの再配送結果を配布監査ログに束縛

隔離SDKの監査が再配送結果を独立のJSONログへ出力し、成果物検証器は長さ・SHA-256・監査報告との内容一致を確認する。旧報告は従来の検査経路で扱う。ローカルの合成成果物で旧形式と正常ログの受理、報告不一致・ログ改変・識別情報欠落の拒否を確認した。完全な隔離配布監査はCIで追跡する。

## 分散セッションの順序逆転と再配送を照合

独立した試験ホストで停止を開始より先に渡し、Pythonが状態を保存せず拒否することを確認。開始・停止を順に受理した後にTypeScriptが同じSQLiteを再開し、時計アンカー、イベント原本、遅延した開始の再送で改訂が増えないことを照合した。WindowsのNode 24.19.0、既存のTypeScriptビルドとPythonソースで監査スクリプトが成功。実ネットワークや時計同期は試験対象外。隔離配布物での同じ試験はCI待ち。

## 分散セッションの候補適合証拠を台帳に登録

既存の固定0.7履歴・SQLiteの記録に、逆順Section経路の4言語照合、後続区間を変更した再束縛の拒否、Rustの終端・重複・総演奏長の検証箇所を追加した。node tools/check_conformance_inventory.mjsを実行し19系列と固定資料89件の参照を確認した。この検査はSDKを実行しない。公開名前空間と版結合は依然候補で、独立ホストでの時計・配送境界をまたぐ復旧の実行証拠が残る。

## 後続区間の変更を拒否する再束縛契約を記録

CI 46247998990のUbuntu・macOS候補ジョブで、TypeScriptとPythonが後続区間だけの1 Tick移動を拒否した。コードを確認し、草案から候補への移行と生成候補の保存・照合が同じ比較を通ることを規格草案と対応表に反映。今回はコード変更なし。次はセッションの有限経路以外の候補公開要件を点検する。

## 逆順Section経路を固定期待値で照合

CI 46247897903でUbuntu・macOS候補ジョブの成功を確認した。同じ入力について、TypeScript・Python・C++の全区間が一致し、Rustでも開始Tickと長さの固定期待値を満たした。3言語比較にも同じ固定期待値を加え、全実装で同じ誤結果になる場合を検出できるようにした。後続区間だけを移動する再束縛試験のCI 46247998990は確認時点で進行中。差分とステータスJSONを検査した。

## Visitの後続区間だけを移動した候補の再束縛を拒否

CI 46247748415のUbuntu・macOS候補ジョブでTypeScript・Python・C++の全区間一致を確認した。追加試験は先頭ソースTick、各Visit開始Tick、演奏長を維持して、後続区間のソース位置だけを1 Tick移動する。TypeScriptとPythonが再束縛時にSDK.UNSUPPORTED_FORMATを返すことを照合する。構文・差分検査済み。追加ケースとRust全区間の最終CI結果は未確認。

## Rustで準備済みVisitの全区間を取得

候補OSTFPの準備済み経路に全区間を取得する追加APIを設けた。既存の経路型とAPIを維持し、検証は共通化した。逆順Sectionの共通試験入力で3区間のSource・Performance開始Tickと長さを照合する。差分検査済み、Rust実行はCI待ち。

## 有限Visitの全区間をセッション検証から取得

TypeScriptとPythonの検証結果に全区間のSource・Performance開始Tickと長さを追加した。候補再束縛時に先頭位置だけでなく同一の全区間を要求する。既存のanchorとwire形式を維持する。逆順Sectionの共通入力でC++との全区間照合をCIに追加。構文・差分検査済み、実行はCI待ち。次はRustの全区間投影。

## 有限VisitのTimeline終端対照がUbuntu・macOSで通過

16971e1のCI 46247527801で、TypeScript・Python公開API試験の終端一致と1 Tick超過、およびRust候補試験の終端対照・null・総演奏長超過が含まれるステップの成功を両OSで確認した。確認時点ではC++候補全体と配布監査が実行中。次工程は複数Sectionの区間投影を言語間で照合する。

## 有限Visitの候補CIに固定5.4資料の展開を追加

CI 46247346906のUbuntu・macOS候補ジョブで終端テスト手順が失敗。Ubuntuログでは、公開セッション試験が使用する固定5.4の10-generative-portable-project.ostfpが未展開で、テスト本体へ到達していなかった。候補CIで既存のbootstrap_baseline.pyを実行してから試験するよう修正した。差分検査済み。次は修正後CIでTypeScript・Python・Rustの実行結果を確認する。

## 有限Visitの境界規則を移行草案に明記

候補SDKが扱う半開区間、終端一致、宣言終端の省略、Section参照順を移行草案に記載した。Rustの対照ケースにdurationの明示nullを追加し、総演奏長の超過が宣言Timeline終端の超過で隠れない入力を明示した。差分検査済み。CI 46247346906は確認時点で進行中で、今回のRustケースの実行は次のCI待ち。

## Timeline終端の公開API試験を候補CIで実行する設定を追加

CI 46247008673のUbuntu・macOS候補ジョブで逆順Visit・Sectionの共通入力が成功した。終端対照を追加したTypeScript・Pythonのテストは通常の配布監査が選ぶテスト名に含まれていなかったため、候補CIに実行手順を追加した。手順は各言語の公開セッションAPIの該当テストを選ぶ。差分とステータスJSONを確認。新手順の実行結果はCI待ち。

## 有限VisitのTimeline終端対照を追加

TypeScriptとPythonの公開セッション作成APIで、終端3840に一致する場合の受理と1 Tick超過の場合のSDK.INVALID_STRUCTUREを試験する。Rustの候補セッション照合でも終端30に一致する既存のSection経路と1 Tick超過の直接範囲を照合。C++には同等の既存候補CIケースがある。JS構文と差分を確認。実行はCI待ち。

## 有限Visitのソース終端を4言語で統一

CI 46246922749でUbuntu・macOSの候補ジョブが成功し、3言語のVisit開始位置照合を確認した。今回、C++の既存検査に合わせ、TypeScript、Python、Rustで宣言Timeline終端を越えるソース区間の解決を拒否する。終端と一致する半開区間は許容し、duration省略時は追加の終端を推定しない。差分検査済み、実行検証はCI待ち。次は終端一致と1 Tick超過の共通対照試験。

## 逆順のVisitとSectionを共通適合入力に追加

CI 46246788664でUbuntu・macOS候補ジョブの成功を確認した。C++の空配列・省略と構造診断の修正を含む。次の共通入力ではVisitの記載をordinalの逆順にし、前のVisitを逆時系列の2つのSectionに分けた。前のVisitの先頭ソースTick 480と次の演奏開始Tick 480を維持し、配列順とソース時系列を取り違える実装を検出する。構文・差分検査を実施。更新入力による実行はCI待ち。

## 有限Visitの開始位置を3言語でCI照合

同じ演奏経路の草案・候補OSTFPから、TypeScriptとPythonのセッション検証およびC++ Score概要を使って、Visit順と各Source・Performance開始Tickを照合する。比較対象はVisitの開始位置。全区間、Part、Rustの同じ投影は別工程。差分検査済み、実行はCI待ち。

## 有限VisitのCI診断期待値を修正

CI 46246612599のUbuntu・macOS候補ジョブは失敗。Ubuntuのログで範囲外のロール置換を正しく拒否し、SDK.INVALID_STRUCTUREを返したことを確認した。CI側がSDK.UNRESOLVED_RESOURCEを期待していたため、時間条件に違反する置換、Section重複、Timeline終端超過の3件を構造違反に分類した。未知Trackは参照未解決を期待する。次は修正コミットの候補CIと、同じ入力による言語間照合。

## 有限Visitの空の置換先をCI照合対象に追加

同じTrackに対し、最初のVisitでは有効な置換先を指定し、既存ロールと交差しない次のVisitでは空配列を明示する。別のfixtureではキーの省略を照合する。C++ READMEに公開順序と省略時の扱いを追記。3651609のCI 46246612599は確認時点で実行中。今回の実行検証はCI待ち。次は言語間で有限演奏経路の同じ入力を照合する。

## C++で有限VisitのPart設定を公開

Track、実現方式、任意のroleと置換先を元の並びで取得できる。置換先の未指定と空配列を保持する。CLI投影のCI照合を拡張した。差分検査を実施。C++実行結果はCI待ち。次は演奏経路の言語間照合。

## SDKの製品非依存方針を再確認

実装、サンプル、現行CIに以前削除したStudio専用APIや製品固有アダプターが残っていないことを検索で確認した。規格方針と開発計画に、製品の実装順や内部仕様を公開APIの判断基準から外す方針を明記した。過去の試験記録と5.4固定資料は保持する。実装差分がないためSDK実行試験は省略。次は共通の有限Performance PlanのVisit Part投影。

## 有限Performance Planの演奏区間をC++ Score概要へ出力

Visitをordinal順に並べ、Section指定の区間は記載順のまま連結して、各ソース開始Tick・演奏開始Tick・長さを返す。CLI出力と候補Scoreから独立に計算した区間を照合する。Partの公開投影や再生は残る。公開構造体変更につき再ビルドが必要。差分検査済み。CI待ち。

## C++で有限Visitのソース区間と総演奏長を照合

固定版§6に従い、Visit内のSectionの重複区間と宣言Timeline終端を越えるソースを拒否する。重複判定用に区間をソートするが原本順は変更しない。Planの総演奏長も最大安全Tickに制限する。逆順の隣接Section、重複、Timeline終端超過を試験に追加。差分検査済み、CI待ち。

## C++でVisit内の演奏ロール置換を検査

固定版の有限Visit規則に従い、置換は同じTrackのplayingRoleでソース区間と交差するものに限定する。Visitのロールと既存ロールが衝突する場合は明示置換を要求する。ソース範囲を1 Tick移して置換が適用外になる対照試験を追加。差分検査済み、CI待ち。

## C++で有限VisitのPart参照と実現方式を検査

Visit内でPartが既存Trackを指し、同じTrackを重複指定せず、fixed・open・silentを使うことを確認する。Trackの代わりにClipのIDを指定する拒否例を正常例と対にした。役割の置換先と時刻の意味検査は残る。差分検査済み。実行結果はCI待ち。

## C++で有限Performance PlanのVisitを検査

固定CoreのorderedFinite PlanとVisitのID、既定方針、連続するordinal、排他的な参照範囲またはSection参照を検査する。逆順で記載した固有ordinalの受理と重複ordinalの拒否を試験に追加。Track Partの意味検査とパフォーマンス経路の公開は残る。差分検査済み。CI待ち。

## 点・区間のvendor Directionを混在させる出力試験

版ありの点と版なしの区間を同じTrackへ置き、宣言順、別々の時刻表現、版の有無を出力照合に追加した。新規結果はCI待ち。先行CI 46245654255と46245732533ではphrasingの小数密度とvocalFreedomの候補列の出力が両OSで通過した。差分検査済み。

## C++ Direction概要でvendor宣言の識別情報を取得

点・区間の両方で名前空間、名称、任意版を検査し概要へ返す。予約org.ostf配下を拒否する対照試験を追加した。不透明データは内容を解釈せず原本に保持する。公開構造体変更につき再ビルドが必要。差分検査済み、CI結果待ち。

## C++ Direction概要の利用例と実測範囲を記録

READMEに読取CLIとC++からのアクセス方法、点・区間と型付き設定の扱いを記載した。演奏ロール・音域とImprovisationの出力はCI 46245508808、46245577466でUbuntu・macOSとも通過した。phrasing出力は46245654255のUbuntuで合格。macOSとvocalFreedom出力は確認中。

## C++ Direction概要でvocalFreedomの設定と候補を取得

Voice、歌詞・メロディ方針、遵守方針、任意発声種別、代替Phraseの候補列を型付きで返す。候補とPhraseの記載順を維持し、CLI出力を候補Scoreと照合する。公開構造体変更により利用側は再ビルドする。差分検査済み、実行結果はCI待ち。

## C++ Direction概要でphrasingの設定を取得

遵守方針、長さ・オンセット密度の範囲、展開・輪郭・エネルギー、motif参照を型付きで返す。CLI例と分数密度を含む候補の比較を更新。公開構造体変更につき再ビルドが必要。差分検査済み、追加CI待ち。

## C++ Direction概要からImprovisationのピッチ指定を取得

遵守方針、ピッチソース種別、和声Scale IDの記載順、明示Scaleの主音・音程・任意ラベルを型付きで返す。CLI例の比較対象に4方式のパラメーターを追加した。公開構造体変更のため利用側は再ビルドが必要。差分検査済み。実行結果はCI待ち。

## C++ Direction概要から演奏ロールと音域を取得

公開概要にplayingRoleおよびpitchRangeの型付き値を追加し、CLI例で元のScoreと照合する。ほかの種類のパラメーター公開は残る。公開構造体変更につき利用側は再ビルドする。差分検査済み。追加CI待ち。先行のphrasing列挙値試験はCI 46245289218でUbuntu・macOSとも通過した。

## C++ Score概要でTrack Directionの時刻と種類を取得

Track別にDirectionのID・種類・時刻・ラベルを宣言順で返し、長さの有無で点と区間を区別する。CLI例と候補Scoreの比較を更新した。パラメーターの公開投影は残る。公開構造体変更につき利用側は再ビルドする。差分検査済み、CIは結果待ち。

## phrasingとvocalFreedomの対照試験を両OSで確認

Ubuntu・macOSのネイティブ試験で、フレーズ長の逆転（46245115825）、未宣言Voice（46245173810）、別文書の代替Phrase（46245224766）の拒否を確認した。正常例も受理した。列挙値の新規CI 46245289218は実行中。STATUS.jsonとSDK対応表を更新した。

## C++でphrasingの列挙値を検査

固定Coreのdevelopment、contour、energyShapeを互いに独立した値集合で照合する。contourで有効なascendingをenergyShapeに入れた場合の拒否例を、risingの受理例と対にした。差分検査済み。実行結果はCI待ち。

## vocalFreedomの候補Phrase文書所属を対照試験に追加

Voiceの歌詞文書から二つの候補を参照する受理例と、一つのPhraseを別の既存文書に移した拒否例を追加した。Phrase IDの存在確認とVoiceの文書への所属を区別する。差分検査済み、実行結果はCI待ち。

## C++でvocalFreedomのVoiceと歌詞候補を照合

Voiceを同じTrackから解決し、歌詞・メロディ方針、adherence、任意vocalizationKindを検査する。alternativesでのみ候補を要求し、各PhraseをVoiceの歌詞文書に照合する。正しいVoiceと未宣言Voiceの対照試験を追加。差分検査済み、実行結果はCI待ち。

## C++でphrasing Directionの長さ・密度・motif参照を検査

固定CoreのphrasingDirectionParametersに沿い、adherence、音楽プロパティの存在、長さと密度の数値範囲、motifRefのPhrase Template参照を確認する。長さの上下限が等しい受理例と逆転した拒否例を追加した。輪郭などの列挙値とvocalFreedomの詳細は残る。差分検査済み、CI待ち。

## C++でpitchRangeとplayingRoleのパラメーターを検査

音域の上下限0〜127、上下順、strict/preferredを検査し、playingRoleは空文字を拒否する。同一ピッチを上下限に指定した受理例と、上限だけ1下げた拒否例を追加した。差分検査済み。追加試験はCI待ち。

## vendor Directionの点と区間を混在させる入力を検査

点指定に不透明データを含めた受理例と、同じ宣言に開始・期間を併記した拒否例を追加した。試験は不透明データの内容を解釈しないことも確認する。差分検査済み、CI待ち。先行の実効Key全区間試験はCI 46244803566で両OSが通過した。

## C++でTrack Directionの点と区間の時刻を検査

vendorの点指定と範囲指定を区別し、他のDirectionも開始と終端を安全Tick範囲へ制限する。playingRoleの終端が上限の候補と1 Tick超える候補を対照試験に追加した。差分検査済み。実行結果はCI待ち。

## C++でTrack Directionの宣言IDを共通集合へ登録

Direction IDをTrack・Clip・Note等の既読宣言と照合し、Track IDを再利用する候補を拒否例に追加した。差分検査済み。追加試験はCI待ち。先行CI 46244669035、46244741717で和声Scale範囲と曲全体・明示Scaleの検査がUbuntu・macOSで通過した。実効Keyの全区間試験はCI 46244803566で実行中。

## C++でImprovisationの全区間にわたり実効Keyを検査

Directionの開始と範囲内の調変更を照合する。範囲外の終了Tickで無調になる場合は受理し、同じDirectionを1 Tick延ばして無調を含む場合は拒否する対照試験を追加した。差分検査済み。CI結果は未確認。

## C++でImprovisationの曲全体Scaleと明示Scaleを検査

Core 5.4継承のDirection開始・期間とadherenceを検査し、songScaleが選ばれたときは既存の曲全体Scaleを要求する。explicitScaleでは主音と音程を検査する。曲全体Scaleあり・なしと明示Scaleの試験を追加した。effectiveKeyScaleの区間全体での解決可能性は今後の対象。差分検査済み、実行結果はCI待ち。

## 和声Scale参照の欠落とDirection範囲外の重複を試験

Directionが参照するScaleの一方を除いた拒否例と、同じ重複がDirectionの半開区間外にある受理例を追加した。追加試験はCI待ち。CI 46244442985で実効Keyの7モードはUbuntu・macOS両方が通過した。差分検査済み。

## C++でImprovisation Directionの和声Scale重複を検査

固定版Complete Manual §103に従い、harmonyScalesの参照を解決し、Direction内で交差する半開区間を検査する。参照順が逆でも隣接区間を受理し、重複は拒否する試験を追加した。差分検査済み、実行結果はCI待ち。先行の7モード試験はCI 46244442985のUbuntuで通過し、macOSは未完了。

## 実効Keyの境界・競合試験と和声の順序を両OSで確認

修正後のCI 46244373067で、和声対象の順序・ボイシング速度配列の省略と、実効Keyの切替・未知モード・競合・回復を確認した。Ubuntu・macOSのネイティブ試験が通過。7モード全件を増補したCI 46244442985は確認時点で実行中。STATUS.jsonと対応表を更新した。

## 実効Key Scaleで規定7モードを試験

既存のmajorとdorianにminor、phrygian、lydian、mixolydian、locrianを追加し、指定Tickの完全な音程集合を照合する。未知モードと同時刻競合からの回復ケースも維持。差分検査済み。先行CI 46244373067と追加試験の結果は確認待ち。

## 実効KeyのCIを止めていた和声試験データを修正

CI 46244243771は両OSで和声順序の正常例を読む途中に失敗した。同じChordから派生させた二つの宣言が同じIDを持っていたため、速度配列省略側に固有IDを割り当てた。差分検査済み。修正後の和声順序・実効Keyの検証はCI待ち。

## C++実効Key Scaleの未知モード・競合・回復を試験

未知モードと同時Tickの複数調変更で未解決が継続し、後続する単独の調変更で解決が再開することを候補OSTFPのCLI試験に追加した。差分検査済み。CI結果は未確認。

## 実効Key ScaleをCLI例と候補試験に接続

読取例の任意KEY_TICK引数からAPIを呼ぶ。候補OSTFPで調変更直前のC major、変更時のD♭ dorian、無調開始時の未解決を照合する。既存の引数1個の出力は維持。差分検査済み。試験の実行結果はCI待ち。

## C++で有効なKeyから規定のScaleを導出

固定5.4資料のComplete Manual §101に沿い、指定Tickの初期Keyまたは直近の調変更から7種類の既定モードを導出する。無調・未指定・未知モード・同時刻の競合では未解決を返す。曲全体のScaleや和声Scaleとは独立のAPI。差分検査済み。API固有の実行試験は未実施。

## 曲全体のScaleのC++出力を両OSで確認

CI 46243959419のUbuntu・macOSネイティブ試験でsongScaleを候補Scoreと照合した。和声区間、対象、音程、ボイシングについて検証済みの出力範囲もSDK対応表へまとめた。複数対象の順序と速度配列省略を組み合わせたCI 46244027813は確認時点で実行中。実効Scale選択は残る。

## 和声概要で複数対象の順序と速度配列の省略を検査

Note・Chord・Trackの順に対象を記載したScaleと、速度配列がないChordボイシングを同じ候補に追加した。元ScoreとCLI概要で順序と省略を照合する。新規CIは未確認。先行CI 46243873243では重複ピッチとnull速度の出力がUbuntu・macOSで通過した。差分検査済み。

## C++和声概要で曲全体のScaleを取得

OstfScoreOverviewに任意songScaleを追加し、曲に記載されたID・主音・音程・ラベルを返す。CLI例も出力し、候補Scoreとの照合に追加した。公開構造体変更につき再ビルドが必要。差分検査済み。追加試験はCI待ち。先行CI 46243741183、46243805162で種別付き対象と音程等の出力照合がUbuntu・macOSとも通過した。

## C++和声概要でボイシングを取得可能にする

Chordから記載順のピッチと任意の速度配列を取得する。重複ピッチ、速度配列の有無、個々のnullを維持し、既存の対照例とCLI出力を照合する。公開構造体が変わるため再ビルドが必要。差分検査済み、実行結果はCI待ち。

## C++の和声概要から和声の主音・根音・音程を取得

検査済みのScale主音と音程、Chordの根音・ベース・音程を公開概要とCLI例へ反映した。音程の配列順を維持する。候補Scoreと出力を照合する試験を更新した。公開構造体変更のため利用側は再ビルドする。差分検査済み。CI結果は未確認。

## C++の和声概要でScale対象を取得可能にする

和声区間にScaleの明示対象を種別とIDの組で追加した。宣言順を維持し、CLI例でも対象を出力する。候補Scoreの出力照合にtargetsを加えた。公開構造体変更のため利用側は再ビルドが必要。音程・主音の投影は残る。差分検査済み、CI待ち。

## C++のScore概要からChord・Scaleの区間を取得可能にする

OstfScoreOverviewの末尾に和声区間一覧を追加し、種類ごとに宣言順のID、開始、長さ、任意ラベルを返す。CLI例も同じ情報を出力し、CIで候補Scoreと照合する。公開構造体のレイアウトが増えるため利用側は再ビルドする。音程や対象の公開投影、実効Scale選択は残る。差分検査済み。CIは結果待ち。先行ボイシング試験はCI 46243546410のUbuntu・macOSで通過した。

## C++の和声参照と曲全体のScaleを両OSで確認

CI 46243278644、46243354963、46243414264、46243474208のネイティブ試験がUbuntu・macOSで通過した。種別が異なるScale対象、音程0欠落、曲全体のScaleのID衝突・音程重複を拒否した。最新のChordボイシング試験はCI 46243546410で実行中。STATUS.jsonとSDK対応表に記録した。

## C++で構造化Chordとボイシングを検査

Core 5.4のChordを参照し、ルートと音程の組、ベースの綴り、ボイシングのピッチと任意ベロシティの対応を検査する。繰り返しピッチとnull速度を受理し、速度配列との長さ不一致を拒否する試験を追加した。差分検査済み、CI待ち。

## 曲全体のScaleにもC++の音程・ID検査を適用

Core 5.4のsong.scaleにも和声Scaleと同じ綴り・音程集合の検査を適用し、IDを共通宣言集合へ登録する。正常例、TrackとのID衝突、重複音程を含む拒否試験を追加した。差分検査済み。CIは結果待ち。

## C++で和声Scaleの主音と音程集合を検査

CoreのspelledPitchClassとScaleのintervalsに従い、主音の綴りと、0を含む重複のない0〜11の音程集合を検査する。既存の正常例と対になるよう0だけを除いた候補を追加した。差分検査済み、CIは結果待ち。Scaleの実効選択は対象外。

## C++で和声Scaleの対象参照を種別とIDで解決

Core 5.4のScale対象Section・Track・Clip・Chord・Noteを照合し、欠落・種別違い・重複を拒否する。同じChord IDをChordとして参照する受理例と、Noteとして参照する拒否例を追加。差分検査済み。CIは結果待ち。実効Scale選択や音程検査は残る。

## C++概要のID・時刻照合に和声ChordsとScalesを追加

Core 5.4継承の和声イベントを共通宣言IDへ登録し、期間を安全なTick範囲で検査する。固有IDのChordを受理し、Trackと同じIDを拒否する対照試験を追加した。和声対象参照・音程の詳細は残る。差分検査済み。実行結果はCI待ち。先行の空キット・未宣言Slotと下側MPEの試験はCI 46243087225、46243013890で両OSが通過した。

## ドラムキットを指定できる推論TrackをC++で検査

Core 5.4のdrumKitIdの説明に従い、種別を省略したTrackにピッチNoteのみがある場合はキット指定を拒否する。空TrackとSlotを含むTrackの扱いは維持した。拒否例をCIへ追加した。差分検査済み。実行結果は未確認。

## ドラムキットのNote所属を対照試験に追加

同じScore内に宣言されたSound SlotをNoteが参照し、指定キットのメンバーである場合だけ概要を返す試験を追加した。キットの一覧だけを変更し、Slotの存在とキット所属を区別する。差分検査済み、CI結果は未確認。

## C++でドラムキットのSound Slot参照とTrack所属を検査

Core 5.4継承のdrumKitのIDとSound Slot一覧を読み、未宣言Slot、未宣言キット、キット外のSlotを使うNoteを検出する。空キットを受理し不明Slotを拒否する対照試験を追加。差分検査済み。実行結果はCI待ち。

## MPE下側ゾーンのメンバー対照試験を追加

上側ゾーンのメンバー受理・マスター拒否はCI 46242855732でUbuntu・macOSとも通過。下側ゾーンにメンバー1個を宣言した場合にチャンネル2を受理し、一般のMIDI範囲内でもメンバー外の3を拒否する試験を追加した。差分検査済み。新規試験はCI待ち。

## C++のMIDI Note参照と明示チャンネルを両OSで確認

CI 46242707208でMIDIイベントのNote参照を検査し、Track IDを拒否した。46242779192ではNoteの明示チャンネル16を受理し17を拒否した。両OSのネイティブ試験が通過。MPEメンバーのCI 46242855732は確認時点で実行中。STATUS.jsonとSDK対応表に検証範囲を記録した。

## C++でMPE Noteの明示チャンネルをゾーンと照合

Core 5.4 Complete Manual §93–94に従ってメンバーチャンネル範囲を算出する。上側ゾーンのチャンネル15を受理し、マスター16をNoteの明示チャンネルとして拒否する対照試験を追加した。チャンネル省略の扱いは未変更。差分検査済み。新規試験はCI待ち。先行CI 46242525094はネイティブ・配布とも両OSで成功し、MIDI時刻とPitch Bend値の試験も46242582254、46242641234の両OSで成功した。

## C++でNoteに明示されたMIDIチャンネルを検査

Core 5.4が定める1〜16に従い、チャンネル16を受理し17を拒否する対照試験を追加した。Trackによる継承とMPEメンバーの意味上の解決は未実装。差分検査済み。追加試験はCI待ち。

## C++でMIDIイベントのNote参照を解決

Core 5.4のMIDIイベントのtargetNoteIdをScore内のNoteに照合し、他種別の有効なIDでも拒否する。参照を持てないProgram ChangeとChannel Modeも確認する。Pitch Bendの有効試験と、同じイベントがTrack IDを指す拒否試験を用意した。チャンネル・ピッチの意味整合性は残る。差分検査済み。実行結果はCI待ち。

## C++でMIDIイベント型ごとの値を検査

Coreの6イベント型で必要な整数値を検査する。Control ChangeとChannel Modeのコントローラー範囲を区別し、Pitch Bendは14ビットとする。16383と16384の対照試験を追加した。物理出力、チャンネル解決、参照Noteとの意味整合性は残る。差分検査済み。実行結果はCI待ち。

## C++でMIDIイベントのID・絶対Tick・明示チャンネルを検査

Core 5.4のClip相対開始をScore上の位置へ換算できる範囲で検査し、負の相対開始は絶対位置が非負なら許容する。MIDIイベントIDを既読の宣言と照合し、明示チャンネルは1〜16とする。Scoreの0 Tickで受理し、-1 Tickで拒否する対照試験を追加した。イベント型別の値・ルーティング検査は残る。差分検査済み、実行結果はCI待ち。

## C++でTrackのMIDIモードとMPEゾーンを検査

Core 5.4継承のtrackMidiとmpeSettingsの条件に沿って、チャンネル1〜16、モードごとの排他的な設定、MPEのupper/lowerとメンバー数1〜15を確認する。MPEメンバー15と16の対照試験を追加した。差分検査済み、実行結果はCI待ち。イベント単位のMIDI検査は残る。

## C++ Score概要で論理MIDIバス参照を検査

Core 5.4継承のmidi.busesを読み、Trackの任意busIdを同じScore内で解決する。バスIDは主要宣言と照合する。バス宣言だけを変えた受理・拒否の対照試験を追加した。MIDIモード、イベント意味検証、物理ポート割当は対象外。差分検査済み。実行結果はCI待ち。ID対照試験の先行CI 46242292311はUbuntuネイティブで通過を確認した。

## C++歌唱カーブの制御点検査を読みやすく整理

Vocal Performanceの参照解決から制御点検査を関数に抽出した。ピッチ曲線には対象Noteの区間を渡し、表情曲線には区間を渡さない。診断と検査条件は維持。差分検査済み、変更後のCI結果は未確認。先行CI 46242212100では調変更と素材IDの衝突拒否がUbuntuで通過した。

## 調変更と素材宣言の固有IDを受理する対照試験

Trackと重複する拒否例に対し、IDだけを別名にした調変更と素材宣言の正常例を追加した。差分検査済み。実行結果はCI待ち。先行CI 46241991617のUbuntu・macOSではClipの最大安全終端での受理と1 Tick超過での拒否を確認した。

## 調変更の衝突例を正しいキー構造に修正

先行試験の調性オブジェクトが不完全で、ID照合前の構造検査でも失敗する可能性があった。候補Coreに沿ってstateと綴り付きtonicを設定し、Trackと素材宣言のID衝突も試験に追加した。差分検査済み。修正後の試験はCI待ち。先行CI 46241991617はUbuntuでClip終端の超過拒否と上限での受理に通過した。

## C++ Score概要のID照合に調変更と素材宣言を追加

Rust概要と同じく、調変更およびCoreのresourcesのIDを主要な宣言と照合する。Track IDを調変更で再利用する候補OSTFPの拒否試験を追加した。素材のハッシュや依存関係を検査する処理とは別の照合。差分検査済み、追加試験はCI待ち。

## C++の歌詞なし候補とClip終端超過の検証状況を更新

歌詞ブロックなしで未宣言Voiceを参照する場合の拒否をCI 46241791277のUbuntu・macOSで確認した。Clip終端超過の拒否はCI 46241924973のUbuntuで確認し、macOSは実行中。終端ちょうどの対照試験はCI 46241991617で実行中。STATUS.jsonとSDK対応表を更新した。

## 最大安全Tickちょうどで終わるClipの対照試験

開始を1 Tick早めて終端を最大安全Tickに合わせた正常例を、終端超過を拒否する既存試験に追加した。差分検査済み。実行結果はCI待ち。先行CI 46241702278ではmacOS側もピッチ制御点の境界と呼吸強度を検証済み。

## C++で安全なTick範囲を越えるClip終端を拒否

Clip開始と長さの組を照合し、両方が個別に範囲内でも終端が最大安全Tickを越える場合は拒否する。最大Tickに長さ1の空Clipを置いた回帰試験を追加した。差分検査済み。追加試験はCI待ち。歌詞ブロックなしで未宣言Voiceを指す候補はCI 46241791277のUbuntuで拒否を確認した。macOSの確認は保留。

## ピッチ制御点の対照試験をUbuntuで確認

CI 46241702278のUbuntuネイティブ試験で、対象Note開始Tickの制御点を受理し、終了Tickの制御点と範囲外の呼吸強度を拒否した。macOSはキュー待ち。歌詞なしの参照検査CI 46241791277も確認時点で未完了。C++ READMEに読取時の歌詞・歌唱参照と診断の範囲を記載した。

## 歌詞ブロックなしのScoreでも歌唱参照を検査

歌詞ブロックがないScoreもVocal Performanceを検査する。Voice宣言が無いまま歌唱が参照するケースを回帰試験に追加した。差分検査済み。追加試験はCI待ち。先行CI 46241647343はUbuntuで呼吸強度の範囲外拒否に通過した。

## ピッチ制御点の開始Tickと終了Tickを対照試験で確認

対象Noteの終了Tickに置いた制御点の拒否に対し、同じ候補で制御点だけを開始Tickへ移した正常例を追加した。半開区間の両端を比較する。終了Tickの拒否はCI 46241574737でUbuntuが通過し、macOSはキュー待ち。対照試験と強度試験は未確認。差分検査済み。

## C++で歌唱イベントの強度を検査し先行CIを確認

Technique・Breath Eventの任意強度は数値0〜1に限定する。呼吸強度1.5の拒否試験を追加し、差分検査を実施した。新規試験はCI待ち。46241157184は両OSのネイティブと配布監査が通過。46241230316と46241314997は両OSのネイティブ試験が通過し、明示Note所属の矛盾と音素の不明Noteを拒否した。歌唱カーブ制御点のCI 46241574737は確認時点で未完了。

## C++で歌唱カーブの制御点と値を検査

補間方式、ピッチ単位・表情パラメーター、空でない昇順の制御点、Clip時刻範囲、表情値0〜1を確認する。ピッチ制御点は対象Noteの半開区間に限定し、終端ちょうどの点を拒否試験に追加した。差分検査済み。ネイティブCIは結果待ち。

## C++で同時刻の音素順序を照合

同じVoiceの同時刻グループ内で明示orderの重複、および明示と省略の混在をRustと同様に拒否する。異なるIDで同じ時刻・orderの音素を持つ候補OSTFPを回帰試験に追加した。差分検査済み、実行結果はCI待ち。カーブ制御点と値の検査は残る。

## C++で音素・技法・呼吸イベントの時刻を検査

イベント開始がScoreの0 Tickより前へ出ず、正の長さを持ち、Clipの終端を越えないことを確認する。Clip終端から始まる呼吸イベントの拒否例を追加した。同時刻の音素順序やカーブ制御点・値の検査は残る。差分検査済み、追加試験はCI待ち。

## C++で歌唱カーブ・技法の対象Noteを照合

Pitch Curveの対象はVocal Performanceに属する有音程Noteとし、同一NoteへのPitch Curveの重複を拒否する。Expression CurveとTechniqueは対象が明示された場合に所属を確認する。Breath Eventを含む各イベントのIDも照合する。不明Pitch Curve対象の回帰試験を追加。差分検査済み、追加試験はCI待ち。時刻・制御点と値の検査は残る。

## C++で音素イベントの歌詞UnitとNote所属を検査

音素イベントのUnitをVoiceの歌詞文書と照合する。明示Note一覧がなければVoice付きアラインメントとClip内Noteの積集合を使い、音素の任意Note参照を照合する。不明Noteの拒否試験を追加した。音素の時刻・値や他の歌唱イベントは今後の対象。差分検査済み。追加試験はCI待ち。対照試験の修正後、CI 46241157184のUbuntuネイティブジョブは通過した。

## 歌詞アラインメントとVocal Performanceの明示Note所属を照合

Voiceを指定するアラインメントが同じClipのNoteを参照する場合、Vocal Performanceの明示Note一覧にそのNoteが含まれることを検査する。別の実在Noteだけを指定した候補を拒否試験に追加した。暗黙の所属を使ったイベント検査は未実装。差分検査済み。CIは確認待ち。

## Special TracksなしのCI対照試験をCLI出力に合わせる

Ubuntu CI 46241010030でC++のビルドと候補OSTFPの読取は成功したが、対照ケースのJSON比較が失敗した。概要CLIはSpecial Tracks一覧が空の場合にキーを省略するため、期待値を実際の出力契約に合わせた。次の失敗時にケース名と観測値を記録する。差分検査済み。修正後のCIは未確認。

## C++ Score概要に歌詞アラインメント参照検査を追加

Unit・Note・任意のVoice参照を解決する。Voiceを明示する場合はUnitの歌詞文書とNoteのTrackも照合する。不明Noteの拒否試験を追加した。アラインメントによるVocal Performanceの暗黙のNote所属は未対応。差分検査済み。実行結果はCI待ち。

## C++ Score概要で歌詞Phrase・Unitの親参照を確認

Phraseから歌詞文書、UnitからPhraseへの参照を解決し、両宣言のIDも共通集合に登録する。不明な親を指定した候補OSTFPをCIの拒否試験に追加した。アラインメントは未対応。差分検査済み、実行結果はCI待ち。先行CI 46240807751ではClip内のVoice重複を両OSで拒否した。

## Special Tracksなしの歌唱付きScoreを受理する対照試験

Special Tracksだけを省いた正しい参照の候補OSTFPを追加した。同構成の不明Noteを拒否する既存試験と対にし、正常な歌唱参照がある場合はSpecial Tracks一覧が空の概要を読み取れることを検査する。差分検査済み。追加試験はCI待ち。先行CI 46240737614ではSpecial Tracks付き候補の不明Note拒否がUbuntu・macOSで通過した。

## 歌詞を含むScoreでSpecial Tracksがなくても歌唱参照を照合

歌詞ブロックのあるScoreではSpecial Tracksの有無に関係なく、歌詞文書・Voice・Vocal Performanceの読取検査を適用する。既存の不明Note試験からSpecial Tracksだけを除いたケースを追加した。歌詞ブロックなしの経路、歌詞アラインメントとイベント詳細は今後の対象。差分検査済み。実行結果はCI待ち。

## 同一Clipで同じVoiceを使うVocal Performanceの拒否試験を追加

別IDのVocal Performanceに同じVoiceを割り当て、Clip内のVoice重複を拒否するケースを追加した。差分検査済み。実行結果はCI待ち。先行CI 46240620609ではVoiceとTrackの宣言ID衝突をUbuntu・macOSの両方で拒否した。

## C++ Special Tracks読取でVocal Performanceの所属を検査

Voiceが同じTrackに属すること、Clip内でVoiceが重複しないこと、明示Note参照が同じClipにあることを検査する。Vocal PerformanceのIDも既読の宣言と照合する。候補OSTFPに不明Noteを設定する拒否試験を追加した。アラインメントからの所属導出、イベント時刻とパラメーター検査、Special Tracksなしの経路は未対応。差分検査済み、実行結果はCI待ち。

## SectionのID衝突拒否を両OSで確認

CI 46240480301のUbuntu・macOSネイティブ試験で、TrackとSectionのID衝突を拒否することを確認した。歌詞文書の追加拒否例はCI 46240549941のUbuntuで通過し、macOSは確認時点で実行中。Voice拒否例のCI 46240620609は未完了。次に、C++概要のID照合と別に、Vocal PerformanceのVoiceとNoteが正しいTrack・Clipに属するかの検査範囲を決める。

## C++のSpecial Tracks読取でVoiceと他の宣言とのID重複を拒否

Special Tracksの解決時に読むVoiceを共通ID照合へ追加した。既存のVoice参照先を残し、Trackと同じIDのVoiceを追加する拒否例をCIへ追加した。差分検査済み。新規試験はCI待ち。先行CI 46240419559ではTrackとClipの衝突拒否がUbuntuとmacOSで通過した。

## C++の共通宣言ID照合をSectionと歌詞文書へ拡張

既に概要で読むSectionと歌詞文書を主要宣言IDの照合に含めた。TrackとSectionの重複、および既存の歌詞参照を維持したままTrackと歌詞文書のIDを重複させる入力をCI試験に追加した。歌詞文書の照合は主要歌詞またはSpecial Tracksを解決する読取経路に適用する。差分検査済み。追加試験の結果はCI待ち。

## C++ Score概要の主要な宣言で種類をまたぐID重複を拒否

Rustと同様、Sound Slot・Track・Clip・Noteは同じ宣言ID集合で照合する。参照の解決先は引き続き宣言種別ごとに特定する。TrackとClipに同じIDを置く候補OSTFPの拒否試験を追加した。差分検査済み。実行結果はCI待ち。

## C++ Score概要でTrackをまたぐClip ID重複を拒否

Clip IDの照合範囲をScore全体へ拡張した。異なるTrackに同じClip IDを置き、追加側のノートを空にした候補OSTFPを回帰試験に追加した。差分検査済み。CI 46240352954のUbuntu・macOSネイティブ試験で通過した。

## C++ Score概要でClipをまたぐNote ID重複を拒否

Score内のNote IDを照合し、Clipが別でも同じIDをSDK.INVALID_STRUCTUREで拒否する。別のClip IDで同じノートを含む候補OSTFPの回帰試験を追加した。差分検査済み。CI 46240211757のUbuntu・macOSネイティブ試験で合格した。先行CI 46239773895はUbuntu・macOSのネイティブとnpm・wheel配布の全4ジョブが通過した。

## C++でSpecial Tracksと追加のCore宣言を照合

Rust概要と比較し、Provenance記録、Presentationロール、Phrase Library、Generationプロセス、Clip Choiceグループと候補を追加した。Clip Choice候補のIDを再利用した入力をC++ CIの拒否例に追加し、同じ構造でIDだけが異なる読取成功例と対にした。この入力は概要のID検査用で、完全なスキーマ適合例ではない。CI 46240003804のUbuntu・macOSネイティブジョブで両ケースが通過した。

## 製品非依存の配布監査をUbuntu・macOSで確認

0c7b444のCI 46239525070で隔離npm・wheelの配布ジョブ、ネイティブ候補ジョブが両OSで通過した。SDK対応表の冒頭を現行監査へ更新した。未知メタデータのC++回帰試験を含む別のCI 46239773895は確認時点で実行中。正式版の全適合性は引き続き未確認。

## C++概要で未知データと宣言IDを区別する回帰試験

同一IDを既知の代替曲名宣言に置いた場合は拒否し、未知のメタデータに置いた場合は候補OSTFPの概要が一致することをCIで検査する。SDKの限定的な読取動作を対象とし、未知フィールドのスキーマ適合性や保存を判定しない。CI 46239773895のUbuntu・macOSネイティブジョブで、既知宣言との衝突の拒否と未知フィールドを含む候補の概要一致が通過した。

## C++のSpecial Tracks ID衝突検査を相互運用CIで確認

候補CoreのSpecial Tracksプロファイルと各宣言のIDを、対象範囲の曲名、歌詞、トラック、ノート等のCore宣言と照合する。CI 46239525070のUbuntu・macOS両ジョブで、TypeScript生成候補の読取と、代替曲名にプロファイルIDを重複させてManifestを再計算した入力の拒否を確認した。全Core宣言の網羅検査は今後の作業。同CIのnpm・wheel配布ジョブはこの記録時点で実行中。

## 共通編集操作の名称とABIの位置付けを明確化

OSTF Tools草案とSDKガイドを操作名に揃え、スケール追加・ノート分割の個別IIDを先行草案との互換経路として記載した。共通の提案搬送を新規操作の入口とし、既存の識別子と公開シグネチャは維持した。差分検査を実施した。

## SDKと適合検証を製品非依存に統一

先行変更で削除したStudio専用アダプター・受入手順に続き、配布検証器の製品別判定と旧製品専用レポートの読取分岐を削除した。旧レポートを再検証する場合は、その生成時点の検証器を使う。試験とサンプルのホスト拡張には例示用の名前空間を使い、SDKの公開シグネチャ、OSTFのスキーマ、既存ファイルにある任意のホスト拡張の扱いを維持した。開発計画とリリース条件は規格の契約と独立したホストによる相互運用を基準とする。変更したJavaScript 2本の構文とGit差分を検査した。続けて現行配布監査のCI結果を確認する。

## C++ Score概要にSpecial Tracksの読取と参照解決を追加

歌詞・ボーカル・コーラスの宣言を順序付きで取得し、歌詞文書とVoiceの対応、Voiceのトラック、コーラスのVocal宣言を照合する。TypeScript生成候補を共通入力に、Ubuntu・macOSのCI 46239154777で無圧縮・Deflateの読取と未解決コーラス参照の拒否が通過した。Score全体のID衝突や歌唱イベントの意味検査はこのC++概要の検証範囲外。

## C++で主旋律トラックと主要歌詞文書を解決

候補Scoreの概要に primaryMelodyTrackId と primaryLyricDocumentId を追加し、宣言されたIDを照合する。Manifestハッシュを更新した入力でも参照先が存在しない場合にSDK.UNRESOLVED_RESOURCEを返す。試験のhashlibインポート不足を修正し、編集時に一時的に空になったCIファイルを直前の内容から復元した。修正後のCI 46238810857でUbuntu・macOSのネイティブ試験が通過した。Special TracksのC++概要は今後の対象。

## macOSでもネイティブSDKの候補OSTFP読取を検証

UbuntuとmacOSの両方で同じネイティブ候補ジョブを実行し、CI 46238151086で成功した。macOSではOpenSSL 3を使ってC++ ReaderをCMakeでビルドし、stored・Deflate候補OSTFPの概要とManifestハッシュ不一致拒否を検査した。Rustでは通常試験とTypeScript生成候補の相互運用を実施した。両言語の対応表にmacOSの実測記録を追加した。

## C++ ReaderがZIPとして正常なScoreのハッシュ不一致を拒否

候補Scoreへ空白を追加してJSON内容を維持し、DeflateとZIP CRCを更新した入力を作った。ManifestのScore SHA-256は更新せず、LinuxのC++ Readerが SDK.INVALID_MANIFEST を返して概要を出力しないことを試験した。GitHub Actions 46237998121のネイティブ試験が通過した。

## LinuxでC++パッケージReader全体をビルド・実行

UbuntuのCI 46237822887で、jsoncons 1.5.0の固定コミット、システムzlib、OpenSSL 3を使ってCMakeのReaderと例をビルドした。TypeScript生成の候補OSTFPと、そのメンバーのバイトを維持したDeflate再圧縮版を読み込み、版、曲名、PPQ、トラック一覧とClip件数を元Scoreと照合した。編集や全意味検査はこの証拠の範囲外。

## C++の素材識別をOpenSSL 3でLinuxに接続

C++の任意パッケージReader構成ではWindowsのCNGと、他環境のOpenSSL Cryptoを選択する。UbuntuのCI 46237621338で空・バイナリ・16 MiB超のSHA-256、TypeScript生成候補OSTFPのScoreメンバー一致、誤った長さ・ハッシュの拒否を確認した。jsonconsとzlibを含むCMakeパッケージReader全体のLinuxビルドは未実施。

## LinuxでC++17とTypeScript候補OSTFPのZIP読取を照合

Ubuntu CI 46237391416でC++17のByteSequenceとstored ZIPテストを実行し、TypeScript生成の候補OSTFPについて原本バイト保持、ローカルと中央ディレクトリ、CRC異常、入力上限の試験が通過した。Linuxで確認した範囲はポータブルZIP層で、Windows CNGと外部JSON依存を使うManifest検証はこのジョブの対象外。対応表に実測を記録した。

## LinuxでRustプレビューとTypeScriptの候補OSTFPを照合

Rust 1.85.1で通常の試験18件と、TypeScript生成の候補OSTFPを読む個別相互運用試験1件が成功した。候補のZIP保持、Scoreの概要、準備済みセッションのVisit経路、パッケージ証拠を確認した。GitHub ActionsのRustジョブ141265607202を対応表へ記録した。先行コミット9ce59b3の隔離配布監査もUbuntu・macOSで通過し、レビュー用Score抽出と未記載パスの拒否を確認した。

## レビュー抽出後の修正と候補移行を通しで確認

移行保留となるScoreを抽出し、試験上の意図したVoiceを明示して修正し、Score束縛のSHA-256を更新した新しいOSTFPを作った。両SDKで再計画が適格となり、草案・候補への移行、歌唱参照の再検査、修正版ZIPの完全復元を確認した。元の不整合ZIPのバイトも保持された。Windowsで対象試験が両SDKとも通過した。

## 移行診断からレビュー用Scoreを取得する手順を整備

開発者ガイドにplan-migrationの診断位置、原本抽出、編集後の再検査の手順を追加した。未記載のパスを指定したときの診断をScoreにも共通する文言へ修正し、Windowsの両CLIで出力が作られないことを確認した。このケースを隔離配布監査に追加した。

## 移行保留時にレビュー用Score原本を抽出

歌唱参照で移行を保留した5.4.0 OSTFPから、既存のレビュー抽出契約とCLIでScoreの完全バイトを取得できるようにした。両SDKの対象試験で原本一致と抽出上限を確認した。両Converter CLIは同じScore・入力の識別子を報告し、TypeScript CLIで既存出力の上書き拒否も確認した。隔離配布監査に両CLIの抽出と上書き拒否を追加した。

## 歌唱参照の移行診断に実フィールドのJSON Pointerを追加

歌詞アラインメントとVocalPerformanceの未解決Voice参照では、両SDKの移行前診断が対象フィールドを指す。WindowsでTypeScriptビルドと両SDKの対象試験が通過し、両Converter CLIが /tracks/0/clips/0/vocalPerformances/0/voiceId を返すことを確認した。この期待値を隔離配布監査にも追加した。

## 隔離Converterで歌唱参照の移行拒否を検証

5.4.0 OSTFPの未解決Voiceを使い、両Converterのplan-migrationとmigrate-draftが同じ素材識別・Scoreパス・診断コードを返し、出力を作らず入力を維持するケースを配布監査に追加した。WindowsのCLI確認と、隔離SDKを使うUbuntu・macOSのCI 46236144103が通過した。

## 未解決の歌唱参照を5.4移行前に診断

Special Tracksがない5.4.0のCoreとOSTFPを、Validatorと同じ参照検査で移行前に判定する。未解決参照は vocal-references-unverified として報告し、OSTFPではScoreパスと診断を保持する。TypeScriptビルドと対象試験、Python全49件が通過した。両SDKでパッケージ変換が保留されることを確認した。

## 隔離Validatorの歌唱参照回帰を両OSで確認

Special Tracksがない未解決Voiceを持つ5.4.0・候補6.0.0の単体とOSTFPを追加し、隔離npmとwheelのValidatorで終了コード・診断段階・診断コードを照合した。GitHub Actions 46235513567でUbuntuとmacOSの配布監査全体が通過した。SDK対応表に当該の実測記録を反映した。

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

## 2026-11-29 — Rust SDKのExpression・Generation・Reproducibility素材参照

6.0候補Expression 1.1.0と、固定5.4のExpression 1.0.0、Generation 1.1.0、Reproducibility 1.0.0の素材宣言を照合する。Reproducibilityは欠落ID、重複辺、循環を検査する。6.0候補でのGeneration・Reproducibilityは既存の証拠文書の方針に従う。参照根拠は固定5.4の対応スキーマと `spec/6.0/DRAFT_SCHEMA_BUNDLE.md` の役割・束縛規則。Windows Rust 1.85.1で単体9件と共通フィクスチャ試験1件（7ケース）が通過した。5.4 Expressionの実パッケージ試験、依存素材自体の一括解決、文書全体の意味検証は残る。


## 2026-11-29 — Rust SDKの参照元文書の素材宣言検証

Score、Production Session、Portable DSPの本文にあるリソース宣言と、Manifestの素材情報を照合する入口を追加した。Windows Rust 1.85.1で候補の付属文書2種から素材を取得し、共有Score試験でSHA-256不一致、宣言欠落、重複IDを拒否した。単体9件、共有試験6件が通過した。次はExpression、Generation、Reproducibilityの宣言と依存検証。

## 2026-11-29 — Rust SDKの埋め込み素材バインディング

Manifest内の文書パス・種別・リソースIDから埋め込み素材を引く入口を追加した。対象の文書・素材宣言と重複を検査し、全メンバーのバイト照合後に素材を参照できる。Windows Rust 1.85.1で候補OSTFPのProduction SessionとPortable DSPから素材を取得し、種別違い・存在しないIDの扱いを確認した。単体9件、共有試験5件が通過した。次は参照元文書本文の宣言との照合。

## 2026-11-29 — Rust SDKのManifest JSONデコーダー

ローカルメンバー宣言を読み取るRust内蔵JSONデコーダーを追加した。UTF-8、JSON文法、深さ上限、エスケープ解決後の重複キーを検査し、宣言上の長さを安全な非負整数として取得する。Windows Rust 1.85.1で単体9件と候補OSTFPの全宣言メンバー照合が通過した。候補照合は内蔵JSONとSHA-256を使用する。次はバインディングと素材参照。

## 2026-11-29 — Rust SDKの内蔵SHA-256

FIPS 180-4に基づくバイト列のSHA-256を追加し、候補OSTFPのManifest照合テストで外部ハッシュ処理を置き換えた。WindowsのRust 1.85.1で空入力・短い入力・複数ブロックへまたがるパディングの既知値を照合し、単体7件と候補Manifest試験が通過した。次は重複キーを拒否するManifest JSONデコーダーと素材参照解決。

## 2026-11-29 — Rust SDKのManifest素材識別検証

ホストが解析したManifest宣言から、対応版、ローカルメンバーの過不足と重複、長さ、SHA-256を検証し、Scoreの元バイトを返すAPIを追加した。WindowsのRust 1.85.1で候補OSTFPの実Manifestを使い、試験用Nodeアダプターで全メンバーの照合、素材ハッシュ不一致、長さ欠落、素材宣言欠落の拒否を確認した。厳密JSONデコーダーとSHA-256実装の同梱、参照解決は残る。

## 2026-11-29 — Rust SDKの単一ディスクZIP64

ZIP64の終端、ロケーター、中央とローカルの64ビット追加フィールド、署名付き・署名なしディスクリプターを照合するAPIを追加した。Windows Rust 1.85.1で単体6件と共有フィクスチャ4件が通過した。ZIP64素材取得、ロケーター不一致、圧縮サイズ上位32ビット不一致の拒否を確認した。次はManifestと素材SHA-256の照合。

## 2026-11-29 — Rust SDKのDeflateコールバックと固定5.4原本

ZIP32の圧縮メンバーを、上限確認済みの出力スライスに展開するホストAPIを追加した。WindowsのRust 1.85.1と試験用Node zlibで、固定5.4の圧縮OSTFP原本6件と署名付きディスクリプターを持つ候補素材を読み、原本保持とメンバーCRCを確認した。デコーダーの失敗とCRC不一致を拒否した。単体6件、共有フィクスチャ3件が通過。Rust同梱のDeflate実装、ZIP64、Manifest本文検証は残る。

## 2026-11-29 — Rust SDKのZIP32データディスクリプター

非圧縮メンバーの署名付き・署名なしディスクリプターを、次の物理ローカルヘッダーまたは中央ディレクトリまでの長さで判定する。WindowsのRust 1.85.1で単体6件と共有フィクスチャ2件の試験が通過した。署名と同じCRC値を持つ署名なし形式、CRC・サイズの照合、サイズ不一致の拒否を確認した。次はDeflateメンバーの上限付き展開。

## 2026-11-29 — Rust SDKの非圧縮ZIP32検査

原本を保持し、中央ディレクトリを物理順に照合して、展開上限内のメンバーをCRC確認後に参照できるようにした。WindowsのRust 1.85.1で通常試験5件と候補OSTFPの実ファイル試験1件が通過した。実ファイル試験でCRC不一致、末尾切断、件数・サイズ上限を拒否した。次はDeflate・データディスクリプター対応とManifestの宣言検証。

## 2026-11-29 — Rust SDKのOSTFP先頭ヘッダー検査

Rustの原本保持に、先頭の非圧縮mimetypeと続くManifestのローカルヘッダーを識別するAPIを追加した。公式Rust 1.85.1のコンパイラーと標準ライブラリをハッシュ照合して作業フォルダーに展開し、Windows MSVCでRustの4試験を実行した。原本バイト、切断、非対応フラグと上限の診断を確認した。次はZIP中央ディレクトリとメンバーCRCの検査。

## 2026-11-29 — JUCE接続試験のCMake再現

外部CMakeホストに任意のJUCEターゲットを追加した。WindowsのMSVC 2022とNinjaでJUCE 9.0.5およびSDKを同じビルドでリンクし、5.4配布例、6.0候補、Studio旧版、版不一致時のカーソル復元を確認した。Studio本体の読込画面への統合は引き続き未検証。

## 2026-11-29 — JUCE FileInputStreamとC++ SDKの接続試験

JUCE入力をSDKの絶対オフセット読込に接続し、正常終了とエラー時の両方で元のカーソル位置へ戻す参照例を追加した。Studioと同じJUCE 9.0.5とMSVC 2022のC++20で、5.4配布例、6.0候補、Studio旧版デモ、版不一致の4件を検証した。JUCEがMinGWを拒否したためMSVCで実施した。Studio本体のUIへの組み込みは残る。

## 2026-11-29 — Studioの入力ストリームとSDKの接続

Studioの `MainComponent::loadSong` と `songReader_` を確認し、SDKに絶対オフセット指定の上限付き読込APIを追加した。Windows外部CMakeホストで5.4・候補・Studio旧版の読込、短い読込の拒否、上限超過でコールバックを呼ばないことを確認した。Studio側の作業ブランチには対象UIファイルの未コミット編集があり、本体の変更はこの工程では行っていない。次はStudio側の作業に合わせて参照専用表示を接続する。

## 2026-11-29 — C++ SDKのホスト向け参照専用読込入口

ZIP・Unicode・JSONの組み合わせ、明示的な読込上限、版の振り分けを `inspectOstfpReadOnly` にまとめた。独立例と外部CMakeホストを同APIに切り替え、Windowsで5.4・6.0候補の概要、Studio旧版の既存リーダーへの振り分け、Score版不一致の拒否を確認した。次はStudioアプリでこの入口を呼び、既存UIの表示と版の振り分けを検証する。

## 2026-11-29 — 外部CMakeホストからのC++ SDKリンク

SDKを `add_subdirectory` で取り込み、ホストが `ostf::package` だけをリンクする独立した試験プロジェクトを追加した。Windows C++17で5.4配布例と6.0候補の曲名を確認し、Studio旧版デモを既存リーダー経路に分類できた。Studio本体のUIへの組み込みは残る。

## 2026-11-29 — C++ SDKのCMakeビルド入口

`ostf::zip` と任意のWindows用 `ostf::package` をCMakeターゲットとして追加した。既存のCMake、Ninja、LLVM-MinGW、zlibおよびjsonconsで最小ホストを構成・ビルドし、5.4、6.0候補、Studio旧版デモの振り分けを確認した。次はStudioのCMakeから組み込み、実アプリで読込を検証する。

## 2026-11-29 — C++のOSTFP参照専用ホスト例

SDKの公開APIだけで原本を上限付きで読み、版に応じて参照専用概要または既存ホスト読込への指示をJSONで返す例を追加した。Windows C++17で5.4正式配布例、6.0候補、Studio旧版デモの出力と版不一致の拒否を確認した。次はこの境界をStudio本体のファイル選択と表示に接続し、実アプリで検証する。

## 2026-11-29 — C++とTypeScriptのサンプルフレーム分数の照合

TypeScript SDKの多倍長演算で4種類のPPQ、4種類のサンプルレート、7種類の区間の期待値を生成した。Windows C++17で112件すべての既約分数が一致した。小数BPMで複数区間にまたがる分数加算、テンポ境界、空区間を含む。C++の64ビット演算範囲を超える入力とStudio実再生は、今回の一致確認の範囲外。

## 2026-11-29 — C++ SDKのサンプルフレーム分数

テンポ区間の共通処理を再利用し、BPMの倍精度値を分数として扱うサンプルフレーム換算APIを追加した。Windows C++17で整数フレーム、44.1 kHzの1 tickの端数、小数BPM、64ビット演算上限の診断を確認し、既存のOSTFP回帰試験も通過した。TypeScriptの多倍長範囲とStudio再生への組み込みは残る。

## 2026-11-29 — C++ SDKのテンポ区間による経過秒

Score tick範囲をBPM変更点ごとに積算し、表示用の秒を返すAPIを追加した。Windows C++17で複数区間、変更境界、空区間、開始位置に有効なテンポがない場合、変更位置重複を確認した。5.4配布例、6.0候補、Studio旧版デモの回帰試験も通過した。サンプル位置の厳密計算とStudio本体への統合は残る。

## 2026-11-29 — C++ SDKのセクションと調の参照専用概要

セクション範囲と、`song.key` の初期調および `timeline.keyChanges` の変更をC++概要に追加した。Windows C++17でセクションの長さ、嬰ヘの綴り、独自モード名の保持、無調への変化、tick 0の調変化の拒否を確認した。5.4配布例、6.0候補、Studio旧版デモの回帰試験も通過した。次はテンポ区間を積算する時間変換と実際のStudio表示の確認。

## 2026-11-29 — C++ SDKのテンポと拍子の参照専用概要

参照専用Score概要にテンポ変化、拍子変化、任意の加算拍グループ、曲の長さと小節起点の宣言値を追加した。Windows C++17で小数BPMと複数の変化、7/8の加算グループ、小節起点、拍グループ合計不一致の拒否を確認した。5.4配布例、6.0候補、Studio旧版デモの回帰試験も通過した。次はセクションや調号の表示、時間変換とStudio本体での統合検証。

## 2026-11-29 — C++ SDKの音符表示とSound Slot参照

参照専用Score概要に音符の相対・絶対tick、長さ、音高またはSound Slot、任意ベロシティ、有効状態を追加した。Windows C++17で負の相対tickが有効な絶対位置になること、ベロシティ省略の保持、未宣言Sound Slotの拒否を確認した。5.4配布例、6.0候補、Studio旧版の回帰試験も通過した。次はテンポと拍子を含むタイムライン表示とStudio本体での検証。

## 2026-11-29 — C++ SDKのクリップ表示用概要

Score概要にクリップID、任意の名前、開始tick、長さ、enabled、音符件数を追加した。Windows C++17で5.4正式配布のMusical Expression例の2クリップを照合し、長さゼロの拒否も確認した。6.0候補とStudio旧版デモの既存試験も通過した。次は参照専用ビューでの利用および音符本文・参照の検証。

## 2026-11-29 — C++ SDKの参照専用Score概要

5.4と6.0候補のScoreから、曲名、PPQ、トラックID・名前・クリップ件数を取得するAPIを追加した。Windows C++17で固定5.4配布例6件と6.0候補を検査し、トラックが空の正規サンプルも確認した。概要の対象フィールドは検査するが、クリップ本文や楽曲全体の意味検証は残る。次はStudio側の参照専用ビューでの利用を検証する。

## 2026-11-29 — C++ SDKの単体Score版識別と参照専用読込の拒否試験

単体OSTFと埋め込みScoreで共通の版識別APIを追加した。候補ManifestとScoreのSHA-256が一致し、本文だけが5.4を宣言するOSTFPを生成した。Windows C++17で両方の宣言を個別に識別し、参照専用APIが不一致を拒否することを確認した。5.4配布例と6.0候補、Studioデモの既存試験も通過した。次は参照専用表示に必要なScore構造の検証を進める。

## 2026-11-29 — Studio向け参照専用Scoreの受け渡し

C++ SDKに5.4と6.0候補の版組み合わせの判定と、全宣言メンバー・Scoreヘッダーを検査してScore原本バイトを返す参照専用APIを追加した。Windows C++17で5.4配布OSTFP 6件と6.0候補、旧Studioデモの版識別、混在版の分類を確認した。次はStudio本体での参照専用表示と、その前提となるScore全体の意味検証。

## 2026-11-29 — Studio読込経路に向けたC++版識別

Studioの `src/ui/OstfpPreview.cpp` のManifest版制限を確認し、C++ SDKに版宣言を読む制御スレッド向けAPIを追加した。Windows C++17でStudioデモ実ファイル2件のOSTFP 1.1.0／Core 5.1.0、OSTFP 1.2.0／Core 5.2.0と、候補OSTFP 2.0.0／Score 6.0.0を識別した。既存SDK試験も通過した。次はStudio本体側の読込先分岐と参照専用表示の統合。

## 2026-11-29 — C++ Unicode 15.0公式正規化ケース

Unicode Consortiumの15.0.0 NormalizationTest.txtのSHA-256を固定した。19,074行の5列から得た95,370入力をWindows C++17のOSTFPパス照合に通し、公式NFC列との一致による受理・拒否と、受理時の固定フォールドキーを確認した。従来の差分302,718件も再実行した。次はStudioの実際のOSTFP読込経路への組み込みを確認する。

## 2026-11-29 — C++ Unicode 15パス照合の差分試験

固定Unicode 15の全収録コードポイント、正規分解形、複数の結合文字の並びから、Python 3.13.9のNFCと固定ケースフォールドによる期待値を生成した。Windows C++17で302,718件のキーと非NFC拒否結果が一致した。Unicode Consortiumの公式複数文字適合テストおよびStudio統合は未実施。次はホストでの読込APIの組み込みと適合範囲の確認。

## 2026-11-29 — C++ SDKのUnicode 15パス照合実装

既存SDKの固定文字範囲と全ケースフォールドを再利用し、同じ文字範囲の正規分解・合成データを生成してC++の任意アダプターを追加した。Windows C++17で日本語名、全ケースフォールド衝突、Hangul合成、アクセント付き文字およびKawiの結合順序を確認した。5.4配布例と候補OSTFPも再試験した。Unicode全適合データとの照合とStudio統合が残る。

## 2026-11-29 — C++ SDKのUTF-8パスとUnicode照合境界

C++のOSTFP読込に、UTF-8フラグ、符号化、相対パスを検査し、Unicode 15のNFC・文字範囲・ケースフォールドをホストに委ねるAPIを追加した。ローカルと中央の名前は元バイトで比較する。Windows C++17の試験用コールバックとTypeScriptの既存実装で、日本語素材名の保持と、全ケースフォールドによる衝突の拒否を確認した。C++用の汎用Unicode 15実装と、実ホストでの統合検証が残る。

## 2026-11-29 — C++ SDKのReproducibility依存グラフ

Reproducibility素材を取得する際に文書内の依存グラフを非再帰で検査する。Windows C++17とTypeScriptで同じ4件を確認し、依存チェーンを受理し、参照先欠落・同一依存の重複・循環を拒否した。5.4正式配布例と候補OSTFPの既存試験も通過した。次はZIPの非ASCIIパス規則と意味検証の対応範囲を詰める。

## 2026-11-29 — ZIP64ディスクリプターのSDK間照合

署名付き・署名なしのZIP64ディスクリプターと、圧縮サイズの上位32ビットだけが異なる不正例を生成した。Windows C++17とTypeScriptのZIP読込で同じ3件を検証し、正常例の素材取得と不正例の拒否が一致した。ZIP64以外の追加フィールドは現行の両SDKで対応範囲外。次はパス規則とReproducibilityの依存グラフを照合する。

## 2026-11-29 — C++ SDKのZIP64終端とメンバーサイズ

上限付きの単一ディスクZIP64読込APIを追加した。終端、ロケーター、中央ディレクトリ、ローカルヘッダーの64ビット情報を照合する。Windows C++17でZIP64の素材参照を解決し、誤ったロケーター位置の拒否を確認した。ZIP64ディスクリプターの専用試験、未知の追加フィールド、非ASCIIパスは残る。

## 2026-11-29 — C++ SDKのZIP32中央ディレクトリ順とDeflateディスクリプター

中央ディレクトリをローカルヘッダーのオフセット順に処理し、中央ディレクトリの記載順に依存せず物理レコードと照合するようにした。Windows C++17で、全ディレクトリ項目を逆順にし、末尾のDeflate素材に署名付きディスクリプターを付けたOSTFPから正しい素材バイトを取得した。従来の非圧縮ディスクリプター、5.4原本、候補OSTFPも再試験した。次はZIP64の終端情報とメンバーサイズの扱い。

## 2026-11-29 — C++ SDKのZIP32データディスクリプター

非先頭メンバーの署名あり・なしのZIP32データディスクリプターを、次のローカルヘッダーまたは中央ディレクトリまでの長さで判定し、CRCと両サイズを照合する処理を追加した。Windows C++17で非圧縮の署名あり・なしと圧縮サイズ不一致の拒否を検証し、従来の候補および固定配布例も試験した。Deflateとディスクリプターを併用する個別フィクスチャ、ZIP64、ディレクトリ順が物理順と異なる場合は次の検証範囲。

## 2026-11-29 — C++ SDKでDeflate付きOSTFP原本を読込

ZIP32のメンバー展開をホストに渡すAPIと任意のzlibアダプターを追加した。Windows C++17とStudio同梱のzlib 1.3.2で、固定5.4配布例6件を再格納せずに読み、全宣言メンバーと15件の素材バインディングを照合し、原本バイトの保持を確認した。空ストリーム、切断、後続データ、展開長不一致も検証した。ZIP64、データディスクリプター、依存グラフは次の範囲。

## 2026-11-29 — C++ SDKで5.4正式配布例の素材照合

固定配布ZIPと6件の展開済みOSTFPのSHA-256をロックと照合した。TypeScript SDKで各OSTFPを展開して非圧縮ZIP32に再格納し、全メンバーのバイト完全一致を確認した。Windows C++17で6件のManifest宣言と全ローカルメンバー、15件の素材バインディングの照合に成功した。配布時のOSTFP原本はいずれも圧縮メンバーを含む。原本のC++読込に必要なDeflate対応と、リソース依存グラフの検証が残る。

## 2026-11-29 — C++ SDKの付属文書リソース種別の照合

固定5.4と候補の版組み合わせをC++の参照解決で検査し、候補Musical Expressionおよび固定5.4のGenerative MusicとReproducibilityに対応した。Windows C++17で生成した3件の付属文書フィクスチャ、ScoreのURI欠落と不正種別の拒否、既存の候補Production SessionとPortable DSPの解決を確認した。次は実際の固定5.4配布例と依存グラフを検証する。

## 2026-11-29 — C++ SDKのScore素材バインディング試験

TypeScriptの既存ZIP32ライターでScoreのリソース宣言に絞った試験用OSTFPを4件生成した。Windows C++17で正しい宣言から素材が取得できること、Score自体のハッシュが正しくても素材SHA-256の不一致、宣言欠落、重複IDを拒否することを確認した。既存のProduction SessionとPortable DSP試験も通過した。次は他の付属文書のリソース種別と必須フィールドを規格と照合する。

## 2026-11-29 — C++ SDKの文書内リソース宣言の照合

Score、Production Session、Portable DSPを対象に、Manifestの参照元文書を読み、宣言されたリソースIDと素材メタデータを照合するAPIを追加した。Windows LLVM-MinGWのC++17で候補OSTFPのProduction SessionとPortable DSPからの参照を解決し、素材IDで直接取得したバイトとの一致を確認した。Score経路の実ファイル試験、文書宣言不一致の試験、他の付属文書と完全な意味検証を次の対象とする。

## 2026-11-29 — C++ SDKのManifest素材バインディング

C++の候補OSTFP読込に、文書パス・リソース種別・リソースIDから埋め込み素材を取得するAPIを追加した。Manifest上の文書・素材宣言を確認し、同じ参照元からの重複バインディングを拒否する。Windows LLVM-MinGWのC++17で候補OSTFPの全バインディングが素材ID直接取得と同じバイトを返すこと、未宣言素材・重複バインディングを拒否することを確認した。次は文書本文のリソース宣言とバインディングを照合する。

## 2026-11-29 — C++ SDKの埋め込み素材ID解決

任意のjsonconsアダプターでManifestの埋め込み素材IDを読み取り、全ローカルメンバーのバイト照合後にIDから素材を取得するAPIを追加した。Windows LLVM-MinGWのC++17警告エラー扱いで候補OSTFPを検証し、宣言された全素材のSHA-256、存在しないID、重複IDの拒否を確認した。次は文書を起点とした素材バインディングを照合する。外部素材とStudio製品統合は未検証。

## 2026-11-29 — C++ SDKの候補Manifest JSONデコーダー

Studio側に既存のjsoncons 1.5.0（Boost Software License 1.0）を使用する任意デコーダーを追加した。C++だけで候補OSTFPのManifest本文を読み、Score・素材・履歴を含む実メンバーの照合をWindowsで実行した。エスケープを含む重複キー、入れ子の重複、コメント、後続JSON、無効UTF-8、深さ超過の拒否を確認した。全スキーマの意味検証と参照解決、Studio製品への統合は未実施。

## 2026-11-29 — C++ SDKのManifestメンバー宣言の一括照合

原本ManifestをホストのJSONデコーダーに渡すAPIを追加した。戻された宣言に対し、固定5.4または候補の版組み合わせ、メンバーの過不足、長さ、SHA-256を確認してScoreバイトを返す。Windowsで候補Manifestから取得した宣言を使い、正常系、誤った版、ハッシュ不一致、素材長さの欠落、未宣言素材、重複パス、読み込み上限を検証した。C++でのJSONデコーダー統合と参照解決は残る。

## 2026-11-29 — C++ SDKのOSTFPメンバー識別照合

検査済みの非圧縮ZIP32から指定パスの完全バイトを上限付きで取得し、長さとSHA-256を照合できるようにした。Windows版をビルドし、候補OSTFPのScoreと素材についてManifest宣言との一致、欠落パス、長さ・ハッシュ不一致、上限超過を確認した。試験ではPythonでManifest宣言を取得し、C++のManifest解析と参照解決はまだ未実装。

## 2026-11-29 — C++ SDKの非圧縮ZIP32メンバー検査

中央ディレクトリとローカルヘッダー、CRC、メンバー範囲、件数と展開サイズ上限を照合するC++ APIを追加した。WindowsのLLVM-MinGWで候補OSTFPを読み、原本の保持、改変CRCとローカル宣言の不一致、切断、上限超過の拒否を確認した。対応するのはASCIIパスの連続した非圧縮ZIP32。Manifest本文、素材のSHA-256、参照解決は次の範囲。

## 2026-11-29 — C++ SDKのOSTFP先頭検査

固定5.4と候補OSTFPで共有するmimetypeとManifestの先頭ローカルヘッダーを認識するC++ APIを追加した。TypeScript・Pythonと同じ先頭検査の上限と診断を使用する。StudioのLLVM-MinGWで候補ZIP、バイト上限超過、mimetype名違い、descriptorフラグ、切断を検証した。中央ディレクトリとManifest本文・素材の実バイトは後続の実装対象。

## 2026-11-29 — C++ SDKのWindows原本識別

Windows CNGを使うC++の原本識別APIを実装した。バイト長と小文字SHA-256を返す。StudioのLLVM-MinGWで警告エラー扱いのビルドを行い、空入力、元バッファ変更後のバイナリ、16 MiBを超える分割入力を照合した。バイナリと分割入力の期待値はNodeで計算した。別OSの識別と形式読込みは未実装。

## 2026-11-29 — C++ SDKの上限付き原本保持

C++に原本の独立コピーと上限付き範囲コピーを追加した。TypeScript・Pythonと同じ安全整数範囲、サイズ超過、範囲外の診断順序を適用した。StudioのLLVM-MinGWでC++17、警告エラー扱いでビルドし、入力変更からの分離、範囲コピー、終端の空範囲、失敗時の診断を実行確認した。C++でのSHA-256、OSTF/OSTFP読込とStudio実装への組込みは未実施。

## 2026-11-29 — Rust SDKの原本保持プリミティブ

Rustの開発用クレートに入力コピー、読み取り専用アクセス、上限付き範囲コピーと共有診断を実装した。TypeScript・Pythonの安全整数境界と検査順序を適用し、原本の独立性と範囲の境界を確認するテストを追加。Cargoとrustcが利用できないためRustのコンパイル・実行は未実施。Cargo.tomlの解析とソース配布の対象ファイル選択を確認した。配布ツールにRustのビルド出力除外を追加し、既存の日本語READMEも配布対象として登録した。次はRust実行環境で確認し、SHA-256と形式読込を追加する。

## 2026-11-29 — C++の公開IID診断と現行最小ホスト

C++の発見試験に照会失敗、成功扱いのnull、サイズ取得失敗、コピー失敗を追加し、段階・出力保持・参照解放を照合した。Studioの既存LLVM-MinGWとJUCE 9.0.5同梱VST3ヘッダーで単体試験、最小ホスト、試験モジュールを再ビルドして実行した。試験モジュールの編集提案と通常VST3の区別は通過。既存製品のVelocity Shaperは発見し、Scale Editor Effects版はIID照会でtresult 1を返すことを再確認した。Rustコンパイラは作業環境のPATHと既定配置に見つからず、Rust実行は未実施。

## 2026-11-29 — 証拠付き候補OSTFPのチェックポイント追記

両SDKに、履歴追記とGeneration・Reproducibility再発行を一つの検査済み出力にまとめるAPIを追加した。6役割を含む候補ファイルで両証拠を再発行し、保存済み履歴から元のZIPを完全復元した。TypeScriptで必須ID不足の拒否も確認し、両ソースSDKの候補適合試験が終了コード0。両Converterに証拠再発行付きの追記コマンドを追加した。両ソースCLIでGeneration・Reproducibilityの新IDを指定し、互いの出力から元ZIPを復元してSHA-256一致を確認した。配布用の追記・復元回帰試験を追加し、隔離npm・wheel（sdk-distribution-d8ZuWL）の配布試験が終了コード0。両証拠を再発行した別の確認でも、相互復元したZIPのSHA-256は入力と一致した。配布物、候補適合ログ、公開予定配置とGitの記録を再照合した。

## 2026-11-29 — 候補OSTFPのチェックポイント追記

両SDKに、入力ZIPそのものを指定の履歴IDとパスで追記するAPIを追加した。TypeScriptで既存メンバーのバイト保持、2回の追記後の最初の履歴復元、履歴ID重複の拒否を確認した。Pythonでも追記・復元の元バイト一致を確認し、候補適合試験は終了コード0。両Converterに追記コマンドを追加し、ソースCLI同士で互いの出力から同じ入力ZIPを復元してSHA-256を照合した。回帰試験は隔離両CLIによる追記と復元を扱う。隔離npm・wheelの配布検証（sdk-distribution-ZtuP3D）が終了コード0。相互の出力を復元し、入力ZIPのSHA-256と一致した。埋込証拠付きでは両CLIが出力なしで拒否した。目録と成果物を再照合し、証拠再発行を伴う追記を次の作業とする。

## 2026-11-29 — 候補OSTFPの履歴スナップショットの復元

TypeScript・Python SDKに履歴IDで候補ZIPを復元する公開APIを追加した。候補適合試験が終了コード0。両SDKで格納済みZIPのハッシュと外側の原本保持、内側の独立したサイズ上限を確認した。TypeScriptでは候補ZIPを旧版として宣言する例も拒否した。両Converterに履歴復元コマンドを追加した。両ソースCLIで格納済み候補ZIPと出力の完全バイト一致、欠落IDと既存出力の拒否を確認した。sdk-distribution-56Bo2wの隔離npm・wheelで配布試験が完走。両Converterの復元ZIPは格納済みZIPと同一のSHA-256だった。配布物、候補適合ログと公開予定スキーマを再照合し、開始・終了時のクリーンなHEAD c360385を目録で確認した。次は候補スナップショットを安全に追記するAPIを検討する。

## 2026-11-29 — 6.0候補識別子の開発基準を採用

D6-101でCore 6.0.0、Manifest 2.0.0、版付き公開配置を候補の開発基準として採用した。固定5.4・第1草案・候補の対応表を移行契約冒頭に置いた。候補の配布検証記録とスキーマを再照合した。正式発行と公開配備は未実施。次は候補で支援する履歴復元・投影の操作境界を確定する。

## 2026-11-29 — 配布目録のGit作業ツリー記録

配布実行の開始・終了時のGit HEADと作業ツリー状態を検証目録に記録する。Git情報のないソース配布や従来目録も扱う。スクリプト構文検査と前回成果物の再照合に成功。コミット6cb0bd7の隔離配布検証が終了コード0。sdk-distribution-HAt6z5の目録では開始・終了とも同じHEADとclean:trueを記録した。npm・wheel、スキーマ目録、候補適合ログ、Studio受入用合成入力も再照合した。

## 2026-11-29 — Converterで候補のタイトル変更と証拠再発行

両言語のConverterに、候補Manifestタイトルの変更と証拠再発行を行うサブコマンドを追加した。両ソースCLIで同一入力を保存し、候補Validatorが両出力を診断なしで受理した。既存出力は両CLIで終了コード1になり、SHA-256が変わらないことを確認。配布CLIの回帰試験も追加した。再ビルドした隔離npm・wheel（sdk-distribution-WaBZBz）で、両証拠の新IDを指定した出力を候補Validatorで再読込し、レポートの出力識別子と照合した。IDが欠ける場合は両CLIが終了コード1を返し、出力ファイルが作られないことを確認。配布全体の試験は終了コード0。npm・wheel、草案・候補・公開予定スキーマ、候補適合ログ、Studio受入用の合成入力を目録に再照合した。次は製品対応の残条件と候補版の規範範囲を照合する。

## 2026-11-29 — 公開予定スキーマの配布ファイルを台帳化

移行台帳に候補スキーマ10件と固定5.4由来の5スキーマ・ライセンスを列挙し、公開予定目録の過不足を監査するようにした。目録の欠落・余分な項目を拒否する回帰試験を追加。新規生成と15スキーマのコンパイル、既存配布物の再照合、候補適合試験のTypeScript経路が通過した。生成器にも同じ台帳照合を接続し、目録に過不足がある場合は出力ディレクトリの作成前に拒否するようにした。新規配置の生成・コンパイルと既存の回帰試験を再実行し、終了コード0。公開URIは候補のまま。

## 2026-11-29 — 公開配置のManifest履歴参照を照合

公開予定配置の監査に、Manifestのhistory・migrationと共通SHA-256・ID定義への参照を追加した。既存の15スキーマはオフラインで照合・コンパイルに成功。historyを実在するmigration定義へ差し替え、目録の長さとハッシュも更新した派生入力を拒否した。4参照すべての誤配線を候補適合試験へ追加した。実在する別定義へ差し替え、目録の長さとSHA-256を更新した4例を拒否し、TypeScript経路の候補適合試験は終了コード0。正式な公開識別子の採用と公開は未実施。

## 2026-11-29 — Velocity Shaper製品の候補OSTFP相互読込

最小Windowsホストが取得した実製品の提案を、配布npm・wheelの両SDKで同じ候補OSTFPに適用した。相互に保存結果を再読込し、Scoreの完全バイト一致とVST3保存状態の保持を確認した。両SDKが古いアーカイブ識別子を拒否。第三者DAWとStudio本体の相互運用、およびScale Editorの製品検証は残る。

## 2026-11-29 — Velocity Shaper製品提案の候補OSTFP保存

公開IIDで発見した既存のStudio Velocity Shaperからの実提案を、隔離npmの候補OSTFP Writerで確定した。再読込で選択したノートの変更、非対象ノート、保存済みVST3状態バイトを照合し、古いアーカイブ識別子を使った再編集を拒否した。最小ホストの検証であり、第三者DAWやStudio本体の実行検証は残る。

## 2026-11-29 — 証拠再発行のSDK保存例

配布npm・wheel（sdk-distribution-Y57Hdd）で、同じ候補OSTFPからガイド記載の両コード例を実行した。出力を候補Validatorで再読込し、両方で診断なし、ScoreのSHA-256一致を確認した。サンプルをSDK利用手順から案内した。次は公開IIDを備えたScale Editorビルドで製品受入を進める。

## 2026-11-29 — 証拠再発行の配布検証とStudio製品試験

sdk-distribution-Y57Hddの隔離npm・wheelで候補Manifestタイトル編集と証拠再発行を含む配布検証が終了コード0。成果物、スキーマ、候補適合ログの識別子を再照合した。Studio本体のHEAD e9f97caのPreviewソースは引き続きManifest 1.2.0までを受理する。既存のWindows製品モジュールを最小ホストで個別に試し、Velocity Shaper（SHA-256 04c80d02328bb84c44950a9e40ee3554a4b88beab8b31a49c91ccebd6818ac98）は公開IIDで発見し、編集提案の確定とOSTFP再読込まで確認した。Scale EditorのEffectsビルド（6d3d37cf443736737b150d7c8665e347ba493f10881d389a812a4b08cdf380e8）とSynthビルド（7b8ec62d1fa4c33a37a960eec51c20bdd582129e300d09a76493974c33a3dfc6）はqueryInterfaceが1を返し、製品の編集試験には未到達。既存バイナリのビルド元コミットは未確認。StudioのScaleEditor.cppを確認し、VST3照会がStudio内の2つのIIDを扱い、公開IIDはJUCEへ委譲することを特定した。連携ガイドに製品側の受入条件を追記した。次は公開契約を提供する製品ビルドで再試験する。

## 2026-11-29 — 候補Manifestのタイトル変更と証拠再発行

両SDKに、候補Manifestのタイトルを書き換え、明示された新IDで証拠を再発行する公開APIを追加した。6役割のパッケージで保存・再読込し、Pythonの出力をTypeScriptで読み直した。証拠JSONは意味が一致し、他の文書と素材は元のバイトに一致した。SDK間のZIP全体のSHA-256は異なる。TypeScript型検査と両ソースSDKの候補適合試験は通過。SDK APIリファレンスに引数、出力、拒否条件を追記した。更新後の隔離npm・wheelによる配布検証を開始し、TypeScript 5.9.3のビルド通過を確認した。

## 2026-11-29 — 6役割が共存する候補OSTFPの適合

全6文書、Score、束縛済み素材を含むZIPを構成した。Score・Production参照と2件の証拠対象が解決し、隔離npm・wheelが入力ZIPを完全バイトで保持した。Manifestのタイトルのみを変更すると両SDKが古い証拠を拒否し、TypeScriptでは証拠再発行を伴わないScoreタイトル編集も拒否した。候補スキーマのローカル・公開予定配置を含む適合試験は終了コード0。次は更新時の再発行と保存の検証を広げる。

## 2026-11-29 — 候補OSTFPの同梱本文と役割の照合

Distributed Session・Generation・Reproducibilityの本文を旧版・草案版に差し替え、候補Manifestの宣言を保持して拒否を確認した。Reproducibility役割に候補スキーマで妥当なGeneration本文を置く例も追加した。元のハッシュと再計算したハッシュの両方を試し、隔離npm・wheelの診断コードが一致した。候補スキーマ試験と差分検査は通過。次は6役割が共存する実パッケージの依存と保存境界を確認する。

## 2026-11-29 — 候補Manifestの6役割の版照合

移行台帳から6役割の系列と版を適合性草案に掲載した。候補スキーマのローカル配置と公開予定配置で、6役割の共存、追加3役割の旧版・草案版・草案系列および重複の拒否を確認した。sdk-distribution-gIKAJ3の隔離npmとwheelを指定した候補適合試験は終了コード0。次はManifestの宣言だけでなく同梱する追加3役割の本文について、旧版・草案版の組み合わせを検査する。

## 2026-11-29 — 候補単体ScoreのInterchange検査

TypeScriptとPythonの候補単体Readerを既存のInterchange検査に接続した。固定5.4のInterchange 1.0で規定する添付リソースへの参照、SHA-256と親Sourceの整合性を読み込み時に照合する。単体ファイルから外部素材を読み込む処理は追加していない。TypeScriptの型検査と差分検査は通過。両SDKで、候補スキーマに適合する3例を実行した。妥当なSourceは受理し、欠落リソースはSDK.UNRESOLVED_RESOURCE、不一致ダイジェストはSDK.STALE_ARTIFACTを返した。適合性草案で単体Readerが照合する宣言とOSTFPが照合する実バイトの境界を明記した。現行実装を含む隔離npm・wheelの配布検証が終了コード0で完了した。sdk-distribution-gIKAJ3の候補適合ログ、npm、wheel、草案・候補・公開予定スキーマ、Studio試験フィクスチャの同一性を再照合した。Validatorの診断例にInterchangeの確認箇所を追記した。次は規範本文と未確定の版結合を照合する。

## 2026-11-29 — 候補参照診断の配布試験を追加

隔離npmとwheelに対し、Musical ModelのクロックとNotationのSpanアンカーが解決できる例と欠落する例を単体ScoreとOSTFPで試すケースを追加した。明示指定と自動判定で終了コードと診断JSONを照合する。試験スクリプトの構文検査、現行草案スキーマの生成と目録検査、TypeScript 5.9.3のビルドは通過。隔離npmとwheelの両Validatorで対象ケースの一致を確認した（`artifacts/sdk-distribution-9rMPVv`）。全体検証はこの確認後、Python CLIの後続試験中に既定の180秒で時間切れとなり、検証目録は未生成。制限を600秒にして全体検証を再実行し、完走後に成果物を再照合する。

## 2026-11-29 — 候補Musical Model・Notationの参照検査

固定5.4からの参照規則を確認し、既存の草案参照検査を候補単体ScoreのMusical ModelとNotation、および候補OSTFPのNotationにも接続した。スキーマに適合する候補で、Time Mapが指すクロックとSpanのイベント・小節アンカーを両SDKで照合し、存在しない参照は拒否、成立する例は原本バイトを保持した。次は隔離インストールした配布Validatorで同じ検査を確認する。

## 2026-11-29 — 候補Special Tracksの配布Validator適合

隔離npmとwheelのValidatorで、空のSpecial Tracksと、存在しないVocalを参照するChorusを単体ScoreとOSTFPに入れて検査した。明示指定と自動判定で受理・拒否のJSONが一致し、欠落参照はSDK.UNRESOLVED_RESOURCEを返した。公開予定スキーマ付き配布検証が通過し、`artifacts/sdk-distribution-DhpVnc/verification.json` の配布物とスキーマ目録を再照合した。次は候補形式のMusical Model・Notationの依存参照を照合する。

## 2026-11-29 — 継承Profileの照合と候補Special Tracks参照検査

固定5.4の19系列と候補スキーマ・Readerの範囲をSDK対応表に整理した。候補の単体ScoreとOSTFPで、Special Tracksの参照検査に既存の検証処理を適用した。スキーマ上は妥当でも存在しないVocalを指すChorusは、両SDKがSDK.UNRESOLVED_RESOURCEで拒否した。次は候補Validatorの配布版で同じ参照拒否を確認する。Studio実製品は未検証。

## 2026-11-29 — Validator診断の実測例と利用手順

隔離npmとwheelに草案CoreとPPQが0の候補Coreを渡し、両方が終了コード1と同じJSONを返すことを確認した。実測JSON、判定の流れ、終了コード、段階別の対処を使用例へ掲載した。次は固定5.4から継承する各Profileについて、候補Reader・スキーマ・Validatorの対応範囲を照合する。

## 2026-11-29 — 単体CoreのValidator版自動判定

両CLIに `--auto-core` を追加した。Core 5.4.0と6.0.0候補の正常入力で明示指定時と同じレポートを返し、不正な候補PPQは候補側の診断、草案版は判別工程の診断で拒否した。ソースと隔離npm・wheelで同じケースを確認した。次はCLIの診断サンプルを利用者向けの適合手順に整備する。

## 2026-11-29 — Validator CLIのOSTFP版自動判定

npm・PythonのValidatorに `--auto` を追加した。固定1.4と候補2.0をManifestから選択する。判別後のエラーは選択したReaderの診断を返す。両ソースCLIで候補の成功レポートと識別子を照合した。隔離npmとwheelで、固定・候補の成功レポート、未対応Manifestの拒否、候補と旧版の宣言・本文を混在させた4組の診断を確認した。`artifacts/sdk-distribution-kSsmAb/verification.json` のnpm・wheel識別子を再照合した。今回の実行はスキーマを省略。次はValidatorの運用手順と候補リリース対象の診断一覧を照合する。

## 2026-11-29 — 候補Productionの版不一致と診断を照合

固定版・草案版のProduction宣言、草案版の本文、草案Coreを指すProduction参照の4件を追加した。正しいメンバーハッシュを付けた上で、隔離npmとwheelの候補ReaderがすべてSDK.INVALID_MANIFESTを返すことと、ローカル・公開予定スキーマの構造判定を確認した。候補の版結合と診断を適合性文書へ追記した。次は同じ方式で自動検出するCLIの版・診断の組み合わせを確認する。

## 2026-11-29 — 候補編集の操作別適合範囲を照合

候補CoreとOSTFPの編集を操作別に照合し、対象版・対応範囲と根拠をSDK対応表へ集約した。隔離npm、wheel、公開予定15スキーマ、候補適合ログの識別子を再照合した。匿名VST3の検証、有限Visitの追加検証とStudio実製品の残条件を記録した。次は公開予定の候補Core・Manifest・Productionの版結合と診断の表明を整理する。

## 2026-11-29 — 候補Note Splitterの有限Performance Plan保持

固定5.4のPerformance Plan付き音声プロジェクトを候補OSTFPへ移行し、分割前後の計画、Track Direction、3つのVisitのComp選択、既存レンダーの素材バイトを比較した。無音の明示指定、保存済み選択、Visit固有の選択は保持され、存在しないDirectionを差し替える候補Scoreは拒否された。ソースと隔離インストール済みの両環境でTypeScript 13件、Python 11件が通過。次は候補Score編集の適合範囲とリリース対象一覧を照合する。

## 2026-11-29 — 候補Note Splitterの配布版相互再読込

同じ候補OSTFPを隔離インストールしたnpmとwheelで分割し、両方向の再読込でScoreバイトの一致とVST3状態の保持を確認した。候補Note Splitterの両言語向け使用例を追加した。公開予定スキーマを含む一括配布検証も通過した。`artifacts/sdk-distribution-THIOzk/verification.json` の配布物・目録・候補ログの識別子を再照合した。Studio製品での動作は未検証。次は候補形式での有限Performance Planと分割参照の適合性を照合する。

## 2026-11-29 — 候補形式のNote Splitter保存

両SDKで候補Coreと候補OSTFPの直接Note分割を有効にした。単体とパッケージのScoreバイトの一致、和音とローカルプラグイン状態の保持、古いZIP識別子の拒否を確認した。候補単体ScoreのHarmony Scaleは元のNote参照を維持し、新規の分割片のIDを追加する。TypeScriptビルドと対象13件、Python対象11件が通過。次は隔離インストールしたSDKで候補形式の分割を再検証する。

## 2026-11-29 — レビュー済み拡張の配布SDK検証

新規npmとwheelをオフライン構築して隔離インストールし、レビュー済み拡張の登録、候補Scoreのバイト保持、元ZIP・候補ZIP双方の改訂競合の拒否を含む対象試験を確認した。TypeScript 13件、Python 11件が通過。二つのZIPを照合するSDK使用例を追記した。公開予定スキーマを含む一括配布検証も完走し、`artifacts/sdk-distribution-UO5h73/verification.json` のnpm・wheel、候補ログ、スキーマ目録を再照合した。Studio実製品は未検証。次は候補ScoreのNote Splitter保存とその参照保持を検証する。

## 2026-11-29 — 所有ホストのレビュー済み拡張を候補へ引き継ぐ

固定1.4と候補OSTFP双方の識別子を照合し、元の名前空間と版を確認してからレビュー済みdataを候補へ登録するAPIを両SDKに追加した。候補Scoreのバイト保持と、元ZIPと候補ZIPそれぞれの古い識別子の拒否を確認した。次は隔離配布物で再検証する。Studio実製品は未検証。

## 2026-11-29 — 固定5.4ホスト拡張の移行レビューと原本抽出

Studio型のホスト拡張を持つ5.4 OSTFPからの標準移行の拒否、対象Productionパスを伴うレビュー抽出、ZIPと文書の原本バイト、抽出上限超過の拒否を両SDKで確認した。TypeScript対象13件、Python対象11件が通過。所有ホストが依存を確認する手順を追記した。次は元文書・移行対象の明示的な識別子を持つ所有ホストの移行判断をSDKに渡せるようにする。

## 2026-11-29 — ホスト拡張編集の配布検証とSDK使用例

新規npm・wheelの隔離インストールで候補Productionホスト拡張の登録・置換・削除と依存文書付き更新の拒否を確認した。公開予定スキーマを含む一括配布検証が通過し、`artifacts/sdk-distribution-e9Ok6D/verification.json` の配布物、目録、候補ログを再照合した。TypeScriptとPythonのホスト向け使用例を追加した。例はSDK対象試験と同じAPIを説明するコード断片。Studio実製品は未検証。次は固定5.4からのホスト拡張を含む移行で、拡張が失われず参照を更新できる条件を整理する。

## 2026-11-29 — 候補Productionのホスト拡張を登録・削除

両SDKに候補Productionの登録・削除を追加した。ホスト拡張がないProductionへの初回登録、重複の拒否、削除後の再読込とScoreバイト保持を検証した。公開予定スキーマの適合試験にも、Productionを参照するExpression・DSPがあるときに更新が拒否されるケースを追加した。次は隔離配布物で登録・更新・削除と依存拒否を確認する。

## 2026-11-29 — 候補Productionの既存ホスト拡張を限定更新

両SDKに、名前空間と版で指定した既存拡張のdataだけを置換するAPIを追加した。Score参照を維持し、ManifestのProductionハッシュを更新する。依存ハッシュ・埋込証拠・保存済みAudio Modelレンダーを持つ構成はレビューを要求する。素材を含む候補で更新結果と元Score・状態ファイルの一致、古いZIP識別子の拒否を確認した。配布物とStudio実製品は未検証。次は依存文書付きの拒否と、拡張の新規登録や削除の契約を検証する。

## 2026-11-29 — 候補Productionのホスト拡張を適合試験に組み込み

候補版が固定5.4のスキーマ構造に戻す箇所を継承台帳に記録し、草案と候補の差分監査を揃えた。候補の適合試験に、名前空間の形式検査、Productionを参照するExpressionとDSPのハッシュ照合、両SDKの原本読み取り、逆投影拒否を追加した。新規npm・wheelの隔離配布検証が通過した。`artifacts/sdk-distribution-s0IMOn/verification.json` のnpm・wheel、候補適合ログと公開予定15スキーマの識別子を再照合した。Studio実製品は未検証。次はScore参照を変更せずに候補パッケージのホスト拡張を更新する契約を検討する。

## 2026-11-29 — 候補Productionのホスト拡張を読み取り可能に

候補スキーマと両SDKのReaderで、固定5.4と同じProductionホスト拡張の構造を受理し、名前空間と版で取得できるようにした。Score変更時は既存の限定保存に加え、生成の参照更新と逆投影をレビュー対象にした。候補の原本バイトとProductionメンバーの一致、版が異なる場合の未検出、限定保存の拒否を両SDKで確認した。草案・候補スキーマを生成し、Ajvで同じ拡張の草案拒否・候補受理を確認した。次は公開予定スキーマと隔離配布物を組み合わせた検証を行う。

## 2026-11-29 — 候補Productionのホスト拡張制約を再現

候補OSTFPにStudio型の不透明なProduction拡張を入れ、Manifestの文書ハッシュも更新したケースを両SDKに追加した。候補Readerは空でないホスト拡張を拒否し、固定5.4のAPIは元のペイロードと原本を取得できることを確認した。TypeScriptビルドと13件、Pythonの11件が通過。次は候補スキーマとReaderを同時に改訂し、読み取り・保存・移行で許可する範囲を定義する。

## 2026-11-29 — 候補OSTFPのベロシティ編集事前検査

TypeScript・Pythonの事前検査APIに候補Reader指定を追加した。制作チェーン付き候補では同じZIP識別子を返し、パッケージメタデータを持つ候補では事前にレビューを要求し、保存も拒否することを確認した。TypeScriptビルドと対象13件、Python対象11件が通過。配布物・製品は未検証。次は候補OSTFPのProductionホスト拡張の読み取り経路を照合する。

## 2026-11-29 — Studio Scale Editor向け候補形式の受入条件

製品モジュールの任意受入試験を候補OSTFPにも拡張した。同じ公開VST3提案で単体CoreとOSTFPのScoreバイトを比較し、競合確定の拒否とUndoの完全復元を確認する。隔離npmに接続し、匿名VST3を製品指定欄に入れた対照ケースで旧版・候補版の両受入経路が通過した。製品アダプターの適合は未確認。次は公開IIDを備えたStudio製モジュールと第三者ホストで受入試験を行う。

## 2026-11-29 — 匿名VST3提案の候補OSTFP受入試験

配布CLI試験に、匿名VST3から得た同じScale提案を両SDKの候補OSTFP参照ホストで確定し、Scoreバイトの一致、競合拒否、Undo後の原本一致を検証する経路を追加した。`artifacts/sdk-distribution-P8Oao1` の隔離npmとwheelで実行し、旧OSTFPと候補OSTFPの確定・再読込・Undoを確認した。CLI、OSTF Tools、Render移行試験も通過し、npmとwheelの識別情報を再照合した。今回の配布実行ではスキーマ検査を省略した。独立プローブでStudioのsection-tools-windows同梱Scale Editor（SHA-256 `7d540c80319749317988faf6591df253cfdfe99e0e673e40afbc1d841eb19680`）も確認したが、公開IIDの照会が tresult 1 を返した。製品の編集確定には公開インターフェースを備えたビルドが必要。

## 2026-11-29 — 候補Scaleの参照ホストと一括配布検証

制限を延長した一括配布検証が完走した。`artifacts/sdk-distribution-JGbywS/verification.json` で隔離SDKのCLI、OSTF Tools、草案・候補スキーマを確認し、成果物と目録の識別子を再照合した。その後、両SDKのScale参照ホストに候補OSTFPの選択・ステージ・確定を追加した。競合確定の拒否とUndoによるZIP原本の復元をTypeScript 13件、Python 11件のソース試験で確認した。参照ホスト追加後の再配布検証とStudio製品は未検証。次は匿名VST3を使う候補OSTFPの参照ホスト試験を配布検証に追加する。

## 2026-11-29 — 隔離インストール済みSDKで候補Tools編集を検証

新規npmとwheelをオフライン構築し、`artifacts/sdk-distribution-5d7AeK` の隔離先にインストールした。インストール済みSDKを指定してOSTF Tools試験を直接実行し、TypeScript 13件とPython 11件が通過。候補Scaleの単体・パッケージ往復と候補Velocityの単一Clip・一括・Comp出力を含む。一括配布試験はCLI工程で既定180秒を超えたため、設定を延長して別途再実行中。Studio ScaleEditor.cppの照会経路は専用インターフェースを使用しており、公開アダプターを含む製品の検証は継続する。

## 2026-11-29 — 候補Core・OSTFPのScale Editor読み取りと保存

両SDKで候補Scoreのホスト作成コードを読み、同じスケール提案を単体Scoreと候補OSTFPに保存した。再読込したScoreバイトの一致、ローカル状態の保持、古いZIP識別子の拒否を確認した。TypeScriptビルドと対象試験13件、Python対象試験11件が通過。配布物とStudio製Scale Editor実機は未検証。次は配布済みSDKで候補の編集経路を再検証する。

## 2026-11-29 — 候補OSTFPのComp出力ベロシティ保存

両SDKのComp出力保存APIで候補OSTFPを扱えるようにした。Productionを含む5.4由来の候補ZIPで、選択したComp出力Noteのベロシティを保存し、再読込後の値と範囲外Noteの拒否を確認した。TypeScriptビルドと対象試験13件、Python対象試験11件が通過。配布物と製品は未検証。次工程は候補CoreとOSTFPのScale Editor用読み取り・保存経路。

## 2026-11-29 — 候補OSTFPの複数Clipベロシティ編集を一括保存

両SDKの一括保存APIで候補Readerを指定できるようにした。異なる2つのClipを1つの候補ZIPに保存し、Scoreの編集結果、素材・履歴のバイト保持、古いZIP識別子や2件目の古い編集前値による一括拒否を検証した。TypeScriptビルドと対象試験13件、Python対象試験11件が通過。配布物とStudio実製品は未検証。次工程はComp出力の候補保存で所有関係と保存範囲を確認する。

## 2026-11-29 — 候補Production付きOSTFPの限定ベロシティ保存を検証

両SDKでProduction付き5.4 ZIPを候補へ移行し、単一Clipのベロシティ編集後に再読込した。Production本文の変更がScoreのSHA-256だけであること、ManifestのProductionハッシュ、素材とプラグイン状態のバイト、ツールと音源の順序・バイパス・利用不可時ポリシーを確認した。TypeScript 13件とPython 11件が通過。配布物とStudio実製品は未検証。次工程は候補OSTFPの複数Clipを一括確定する経路。

## 2026-11-29 — 候補OSTFPの限定ベロシティ確定

両SDKの単一Clip用保存APIに候補指定を追加した。候補Readerで事前・事後検査し、ZIP全体の識別子を照合する。5.4由来の候補ZIPでScoreの編集バイト、素材と履歴の保持、古いパッケージ識別子の拒否を確認した。TypeScriptのビルドと対象試験13件、Python対象試験11件が通過。候補の同梱Productionとの往復、複数Clip、Studio実製品は未検証。次は候補Production付き構成で依存ハッシュとツール状態を確認する。

## 2026-11-29 — 候補Coreのベロシティ編集

TypeScriptとPythonで候補Core 6.0.0のChord・Section範囲解決と単体Scoreの限定ベロシティ保存を有効化した。従来の依存チェックを維持し、保存後のバイト、再読込、古い値・依存拡張の拒否を確認した。TypeScriptの対象試験13件とPythonの対象試験11件が通過。候補OSTFPへの確定とStudio実製品での往復は今回の検証対象外。次は候補OSTFPの保存契約と既存の再束縛経路を照合する。

## 2026-11-29 — 限定編集から外れる保存結果の拒否を配布試験に組み込み

候補Readerで受理できるパッケージを使い、パッケージ題名の追加変更と、参照ハッシュを正しく更新したミキサー変更をStudio受入チェッカーが拒否することを配布工程に追加した。正常な4組と併せて試験し、両SDKのスキーマ付き配布一括検証が通過した。結果は `artifacts/sdk-distribution-gFDJaD/verification.json` の `studioCandidateFixture.sdkUnexpectedChangesRejected` に記録した。Studio実製品は未検証。次工程は規格の操作別対応と実際の配布証拠を照合する。

## 2026-11-29 — Studio限定編集のCompanionを再束縛した期待値と照合

受入チェッカーは、元のProduction・DSP本文のScoreハッシュと既存のProduction参照ハッシュだけを実メンバーに合わせた期待値を作り、保存済みの本文と比較するようになった。`sdk-distribution-w8D1KM` の3対照ファイルが通過した。Productionのミキサー値を変更し、DSPのProduction参照とManifestの全影響ハッシュを更新した有効な候補ZIPを作り、受入チェッカーがProductionの内容変更を拒否することを確認した。配布再構築とStudio実製品は未検証。次工程は製品受入記録と最新の規範・配布証拠を突き合わせる。

## 2026-11-29 — Studio受入で限定編集以外のManifest変更を検出

受入チェッカーのManifest比較を、Scoreと同梱文書のSHA-256を除く全フィールドに広げた。候補Readerは実メンバーとSHA-256を引き続き照合する。`sdk-distribution-w8D1KM` の曲名のみ・曲名と副題・副題のみのOSTFP対照ファイルが通過した。別途、SDKが読めるZIPでパッケージ題名・メタデータ・外部素材宣言を個別に変えた3件を受入チェッカーが拒否することを確認した。配布の再構築とStudio実製品は未検証。次工程は同じ条件で保存済みCompanionの編集範囲と受入結果を照合する。

## 2026-11-29 — 副題のみの受入ケースを含む配布一括試験が通過

両SDKを再構築して隔離インストールし、CLI、OSTF Tools、保存Render、草案・候補スキーマの試験を実行した。副題だけを変更した単体OSTFとOSTFPのScoreの識別子が一致し、固定5.4の原本復元も通過した。初期状態・曲名のみ・曲名と副題・副題のみの4組を公開予定スキーマで確認し、`artifacts/sdk-distribution-w8D1KM/verification.json` と配布成果物を再照合した。Studio実製品は未検証。次工程は製品受入ケースに対する保存検査と残る正式規範の照合。

## 2026-11-29 — 副題だけを変更するStudio受入ケースを追加

受入チェッカーが副題のみの変更を検査できるようにし、配布試験の初期状態・曲名編集・曲名と副題の編集に第4の対照ケースを追加した。既存の隔離npm `sdk-distribution-R0ct2a` で単体OSTFとOSTFPを編集し、Scoreの完全バイト識別子の一致、曲名の保持、固定5.4 ZIPの復元を確認した。副題のみの対照ファイルに対する公開予定スキーマ検査5件と、曲名のみのケースで曲名が未変更なら拒否することも確認した。一括配布試験の再実行とStudio実製品試験は未実施。次工程は第4ケースを含む配布記録の再生成と受入条件の照合。

## 2026-11-29 — Studio受入チェッカーに指定ビルドの識別子を追加

`--product-build` を追加し、保存ファイルの照合に通った場合に指定ファイル名・SHA-256・バイト長を `declaredProductBuild` に記録するようにした。`sdk-distribution-R0ct2a` の単体・パッケージ対照ファイルで、npmアーカイブを識別子確認用のファイルとして渡し、別コマンドで求めたSHA-256と長さへの一致を確認した。既存コマンドの互換性と重複フラグの拒否も確認した。Studio実製品の動作は未検証。次工程は製品ビルドで得たファイルと実行記録を、同じ受入条件で検証できるか照合する。

## 2026-11-29 — 共通保存処理を組み込んだ配布版の一括検証が通過

保存処理を共通化したTypeScript版を含めnpmとwheelを再構築した。隔離インストール版のConverterとホスト保存例で、素材の保持、旧入力識別子の拒否、既存出力への非上書きを確認した。草案・候補スキーマ、Audio Model、OSTF Tools、Studio受入対照試験を含む一括検証も通過し、配布記録は `artifacts/sdk-distribution-R0ct2a/verification.json`。Studio製品試験の記録項目を連携ガイドに追記した。候補に対応したStudio実製品での検証は未実施。次工程は製品受入結果を保存する形式と候補適合記録を照合する。

## 2026-11-29 — ローカル素材を保持するホスト編集・保存例を追加

`examples/sdk/edit_candidate_subtitle_with_local_asset.mjs` に、入力のSHA-256照合、副題編集、対象Core素材の再解決、別ファイルへの保存・再読込を追加した。TypeScript Converterと同じ新規出力処理を使用し、書込みを完了した一時ファイルから出力を作る。既存の隔離npmと作業ツリーの両方で、素材の識別子保持、旧アーカイブ識別子の拒否、既存出力への非上書きを検証した。隔離wheelも含む既存CLI試験は通過した。ヘルパー移動後の配布再構築とStudio実製品は未検証。次工程は新しい配布成果物での再実行と、製品受入への接続。

## 2026-11-29 — ローカル素材に束縛したCoreリソースの対照試験

同じScoreを持つ2つの候補OSTFPを作り、片方だけにManifestの素材宣言・束縛とハッシュ付きメモ素材を追加した。`sdk-distribution-5ZVhFF` の隔離npm・wheelの両CLIで、束縛ありではインベントリの未束縛一覧が空になり、副題編集と5.4投影が成功することを確認した。投影後は素材宣言・束縛・解決した完全バイトが入力と一致した。未束縛側の拒否も再確認し、操作別対応表を更新した。Studio実製品と配布再構築は未実施。次工程はこの対照ケースをホストの読み取り・保存手順と照合する。

## 2026-11-29 — 未束縛Coreリソースに対する操作別対応を検証

`sdk-distribution-5ZVhFF` の隔離npm・wheelで、未束縛メモ素材を含む候補OSTFPのインベントリ・副題編集・5.4投影を検証した。限定副題編集後もホストのインベントリでは同じ未束縛IDが表示された。5.4投影は `SDK.UNRESOLVED_RESOURCE` を返し、出力を作らなかった。原本も完全バイトで保持された。警告扱いの外部素材と必須素材の対応を含め、Studio連携ガイドに操作別の表を追加した。Studio実製品と配布の再構築は未実施。次工程はローカル素材の束縛を明示した対照ケースと、製品受入条件の照合。

## 2026-11-29 — ホスト例で未束縛リソースを外部素材と区別

候補OSTFPのインベントリ例に、未束縛リソースの文書パス・種別・ID、および必須の不透明文書のパス一覧を追加した。固定した `sdk-distribution-5ZVhFF` の両Validatorで、Scoreに宣言された未束縛メモ素材がホスト表示に現れ、外部素材一覧と区別されることを確認した。素材のない経路、警告扱いの未解決外部素材、必須外部素材の読込拒否も配布CLI試験で確認した。配布再構築とStudio実製品試験は未実施。次工程は同じインベントリを使用する操作別の対応条件を連携資料で照合する。

## 2026-11-29 — 外部素材を選択時のOSTFPに照合するホスト例を追加

`examples/sdk/check_host_external_asset.mjs` を追加した。選択時のアーカイブSHA-256を照合してから、ホストが認可後に用意したローカル素材のバイトを上限付きで読む。候補と固定5.4の双方で、アーカイブ・素材の識別子と宣言ハッシュを確認した。候補の識別子を投影後の5.4に渡すケースは `SDK.STALE_ARTIFACT` で拒否した。初回の試験では隔離wheelがサンドボックスから読み取れなかったため、読み取り可能な実行で再試験し、`sdk-distribution-5ZVhFF` の両SDKと公開予定スキーマによる候補適合試験が通過した。Studio実製品と配布の再構築は未実施。次工程は検証済み素材の使用例と製品受入条件を照合する。

## 2026-11-29 — 外部素材照合を候補・固定5.4の隔離配布版で検証

同じ宣言を持つ候補OSTFPとそこから投影した固定5.4 OSTFPで、ホスト入力のバイト照合を両SDKで試験した。ハッシュなし、ハッシュ不一致、上限超過、別種の素材IDを検査し、元の入力バッファを変更しても返されたバイトが保持されることを確認した。アーカイブごとの識別子を確認し、5.4出力のSHA-256は両SDKで一致した。一括配布試験が通過し、配布記録は `artifacts/sdk-distribution-5ZVhFF/verification.json`。Studio実製品は未検証。次工程はホストが取得済み素材を操作へ渡す条件と、保存済み束縛との境界の照合。

## 2026-11-29 — ホストが供給した外部素材のバイトを両SDKで照合

TypeScript・Pythonに、検査済みOSTFPの外部素材IDとホストが供給したバイトを照合するAPIを追加した。宣言のSHA-256がある場合は一致を要求し、ない場合は取得バイトの識別子と宣言ハッシュなしの結果を返す。取得や保存済み束縛の変更は行わない。TypeScriptビルドと両SDKの候補適合試験で、一致・不一致・上限超過・ローカル素材IDの拒否・未解決一覧の維持を確認した。Python試験で誤って位置引数を使った上限はキーワード指定に修正し再試験した。配布再構築とStudio実製品試験は未実施。次工程は隔離配布版と固定5.4で同APIを照合する。

## 2026-11-29 — 警告指定の外部素材を候補から5.4へ投影

固定Manifest 1.4が警告扱いの外部素材を表現できるため、候補からの投影に限り、読込検査に通った警告指定の宣言を保持するよう両SDKを更新した。必須素材の欠落と他の投影阻害条件は引き続き適用する。TypeScriptの初回ビルドで変数名の重複を検出し、修正後の一括配布検証が通過した。両配布Converterで宣言と未解決IDの保持、副題付きの5.4出力、必須素材の拒否を確認した。配布記録は `artifacts/sdk-distribution-Dp5Dnr/verification.json`。Studio実製品は未検証。次工程は外部素材の認可・解決を行うホストの連携境界を照合する。

## 2026-11-29 — 未解決の外部素材を含む候補の操作別対応を照合

`sdk-distribution-pzs1th` の両配布Converterで、警告指定の外部素材が未解決でも候補の副題編集は成功し、元の宣言と未解決IDを保持することを確認した。5.4投影は `unresolved-external-asset` で拒否する。初回試験で投影を成功と仮定していた箇所を、実装の明示的な投影条件に照らして修正した。必須素材の欠落は両操作が `SDK.UNRESOLVED_RESOURCE` で拒否し、保存先を作らない。配布再構築とStudio実製品試験は未実施。次工程は外部素材を持つ候補の投影方針と互換性を確認する。

## 2026-11-29 — 外部ホストで未解決の外部素材を区別

`sdk-distribution-pzs1th` の隔離npm・wheelの両Validatorで、候補OSTFPの外部素材の欠落条件を確認した。警告指定では未解決IDを表示し、既存のローカル束縛数と移行元は変わらなかった。必須指定では `SDK.UNRESOLVED_RESOURCE` を返し、インベントリは出力しなかった。両ケースを配布CLI試験に追加し、Studio連携ガイドを更新した。配布再構築とStudio実製品試験は未実施。次工程はホストの操作別対応と、候補・固定版それぞれの検証記録を照合する。

## 2026-11-29 — 外部ホスト向け候補インベントリ例を両Validatorで検証

外部ホスト例でアーカイブ識別子に加えScoreのパス・版・SHA-256を照合するようにした。`sdk-distribution-pzs1th` の隔離npm・wheelの両Validatorで、候補OSTFPの素材束縛数と移行元を表示し、旧版を指定した場合は診断を返すことを確認した。JSONを返さない起動コマンドも独立に試験した。配布再構築とStudio実製品試験は未実施。次工程は候補の外部素材が未解決の場合のホスト表示と、操作別の対応範囲を照合する。

## 2026-11-29 — Section・Chord参照を含むOSTFPのNote分割を配布版で検証

変更しないNote・Section・Chordを同時に参照するCore拡張を含む固定5.4互換OSTFPを、再構築した隔離npm・wheelで分割して再読込した。拡張を含むScoreの完全バイト、更新後のManifestのScore・Productionハッシュ、Productionから解決した素材を照合した。候補スキーマとStudio受入対照試験を含む配布一括試験も通過した。配布記録は `artifacts/sdk-distribution-pzs1th/verification.json`。Studio実製品は未検証。次工程は外部ホスト向けの対応表と実製品の残条件を照合する。

## 2026-11-29 — 変更対象外のSection・Chordを参照する拡張の保持

両SDKの限定ノート編集で、依存監査が一意に解決したSectionとChordを変更対象外として扱うようにした。Velocity Shaperの共有作例で両種別の拡張と対象オブジェクトを保持し、存在しないSectionや変更対象のNote・Clip・Trackへの依存は拒否した。TypeScriptのビルドとOSTF Tools試験13件、Pythonの同試験11件が通過した。配布再構築とStudio実製品試験は未実施。次工程は配布版での確認と、パッケージ内の同じ依存条件の照合。

## 2026-11-29 — Track依存のCore拡張を維持する限定編集を検証

固定5.4のCoreルート拡張の参照型を照合し、既存Trackだけに依存する現在有効な拡張を持つ候補の副題編集を試験した。TypeScript・Pythonとも単体とOSTFP内のScoreが一致し、Trackの内容と拡張の完全バイトを維持した。両SDKが生成したZIPのSHA-256も一致した。文書全体に依存する拡張の編集拒否と併せて隔離npm・wheelで再確認し、スキーマ付き配布一括試験が通過した。配布記録は `artifacts/sdk-distribution-q76YK5/verification.json`。Studio実製品での検証は未実施。次工程はこの限定編集と、参照対象そのものを変更する編集の対応範囲を照合する。

## 2026-11-29 — 現在有効な文書依存Core拡張を持つ候補の編集を保留

候補の単体OSTFとOSTFPの曲名・副題編集を両SDKで更新した。現行の文書全体に依存するCore拡張がある場合は値の変更を拒否し、同じ値の再指定では元バイトを維持する。固定5.4のCore拡張形状は維持した。TypeScriptビルドと両SDKの候補適合試験で、スキーマに適合する文書依存拡張を含む両形式の副題変更を拒否し、候補ZIPの曲名再指定は原本を返すことを確認した。依存範囲 `none` の拡張・素材の保持試験も通過した。次工程は隔離配布版での拒否と、オブジェクト依存の扱いの照合。配布再構築とStudio実製品試験は未実施。

## 2026-11-29 — 未知Core拡張と未束縛素材の同時保持を照合

候補OSTFPの同一試験入力に、依存範囲 `none` の未知Core拡張と宣言済み未束縛バイナリ素材を組み合わせた。TypeScript・Pythonの候補適合試験で、曲名編集と固定5.4への投影後も、指数表記・Unicodeエスケープを含む拡張と素材のバイトが保持され、両SDKの投影ZIP識別子が一致した。未宣言ZIPメンバーの拒否も再確認した。今回の試験はソースSDKを使用し、配布再構築とStudio実製品試験は未実施。次工程は未知拡張の依存範囲と限定編集時の扱いを照合する。

## 2026-11-29 — 同一メタデータの再指定を再構築した配布CLIで検証

隔離npm・wheelのConverterで候補OSTFPに保存済みの曲名・副題を再指定した。元ZIPとの完全バイト一致、同じ入出力識別子、空の再束縛一覧、既存出力への非上書き、および副題がない場合の削除拒否を確認した。草案・候補スキーマと受入対照試験を含む配布一括試験が通過し、`artifacts/sdk-distribution-aNw5T4/verification.json` の成果物と適合ログを再照合した。Studio実製品は未検証。次工程は残る正式規範と候補実装の差分を照合する。

## 2026-11-29 — 候補OSTFPの曲名・副題に同じ値を指定した場合の保持

単体候補では同じ値を指定すると原本を返す一方、候補OSTFPでは草案の証拠再発行用エラーを返していた。TypeScript・Pythonの候補OSTFP APIで、検査成功後に元ZIPと空の再束縛を返すようにした。存在しない副題の削除も単体と同じ `SDK.UNSUPPORTED_FORMAT` になった。TypeScriptビルドと両SDKの候補スキーマ適合試験が通過し、曲名・副題の再指定では完全バイトを確認した。隔離配布版の再構築とStudio実製品試験は未実施。次工程は新しい配布CLIでの再指定、出力識別子、非上書きの照合。

## 2026-11-29 — 保存済みRender付き候補の副題編集拒否を検証

埋込証拠を持たず、再発行済みAudio Model Renderを持つ候補について、`sdk-distribution-LltG2w` の隔離npm・wheelの両Converterで副題編集を試験した。両方が保存Renderの別途レビューを求める `SDK.UNSUPPORTED_FORMAT` を返し、出力を作らず、候補の完全バイトと既存Renderの検証結果を維持した。Audio Modelの対象ソース試験は1件通過した。この工程では配布の再構築とStudio製品試験は未実施。次工程は候補対応範囲と正式版に残る規範・実装の差分を照合する。

## 2026-11-29 — 候補OSTFPの副題編集に依存文書の拒否試験を追加

`sdk-distribution-LltG2w` の隔離npm・wheelで、埋込Generation証拠付き候補と準備済みDistributed Session付き候補を試験した。両Converterが副題の変更を `SDK.UNSUPPORTED_FORMAT` で拒否し、出力ファイルを作らず、入力の完全バイトを維持することを確認した。APIリファレンスに条件を記載した。保存Audio Model Renderだけを持つ候補の副題編集拒否は次工程で独立に試験する。Studio実製品の試験は未実施。

## 2026-11-29 — 副題編集後の5.4投影を両配布CLIで照合

`sdk-distribution-LltG2w` の隔離npm・wheelを使い、固定Portable DSP例04の副題を追加・置換・削除した各段階で、単体OSTFとOSTFPの双方を固定5.4へ投影した。6通りのSDK・編集段階の組み合わせで、投影後のScoreが両経路で完全バイト一致し、指定した副題またはその削除が反映されることを確認した。対応表を更新した。配布の再構築とStudio実製品の試験はこの工程では未実施。次工程は残る候補操作の対応範囲と配布適合ケースを照合する。

## 2026-11-29 — スキーマ付き配布一括試験の再実行が通過

子プロセス上限600秒の一括試験が完走した。Audio Modelと両Converterの候補Render移行・再生検証、隔離npm・wheelのCLIと編集試験、草案・候補スキーマ適合試験、公開配置15スキーマ、Studio受入対照ファイル15件が通過した。 `artifacts/sdk-distribution-LltG2w/verification.json` と成果物・候補適合ログを再照合した。Studioのコミット `d37a1d1` のプレビューはManifest 1.2.0までを受理するため、製品による候補2.0.0の往復は未検証。次工程は最終の公開予定版と対応範囲の照合、および対応製品ビルドでの受入試験。

## 2026-11-29 — Audio Model試験を単独で再検証

隔離npm・wheelを参照するAudio Modelソース試験を単独で再実行し、Node 24.19.0で1件が通過した。総時間は222秒で、前回の子プロセス上限180秒を超えた。配布ツールに `OSTF_DISTRIBUTION_TIMEOUT_MS` を追加し、タイムアウト時に対象コマンドと取得済み出力を表示するようにした。上限600秒でスキーマ付きの一括配布試験を再開した。配布記録の確定とStudio実製品の確認は別途追跡する。

2026-11-29の配布一括試験はTypeScriptビルドと両インストール版のCLI・編集試験を通過した後、Audio Modelソース試験の子プロセスが180秒でタイムアウトした。公開配置での受入ケースは下記の独立した試験で照合済み。一括試験はAudio Model試験を個別に再現してから再実行する。

## 2026-11-29 — Studio受入対照ファイルを公開予定スキーマで照合

スキーマ付き配布試験に、Portable DSP受入例の初期状態・曲名編集後・副題編集後の3組を公開予定スキーマで検査する処理を追加した。既存の `sdk-distribution-YUimYG` の隔離npmと公開配置を使い、単体CoreとOSTFP内のManifest・Score・Production・DSPの計15件が通過した。初回の対象一覧は任意補足文書も含んでいたため、候補Readerの検査後、公開スキーマへの照合対象をアクティブ文書に絞った。Studio実製品による保存・再読込は未検証。次工程は修正後の配布工程を一括再実行し、検証記録の生成と成果物の再照合を確認する。

## 2026-11-28 — 公開予定スキーマの文書間参照を照合

Manifest、Production、Expression、Portable DSP、準備済みDistributed Session、Package Evidenceの所定の参照先とProductionのScore版指定を公開配置検証器に組み込んだ。既存配布の15スキーマのコンパイルと配布成果物の再照合が通過した。目録を更新したうえで、ExpressionのScoreとPackage Evidenceのsubjectを別の有効な定義に差し替えたケース、およびProductionのScoreを草案版に戻したケースを拒否した。SDKの再ビルド、公開URLの配備、Studio実製品の検証は未実施。次工程は生成済みの候補パッケージと公開予定スキーマを使い、対応範囲の適合証拠を照合する。

## 2026-11-28 — 公開予定スキーマのCompanion版結合を台帳に照合

公開配置検証器で、アクティブな6役割のManifest記述子と本文スキーマのファミリー・版、および任意補足文書の `required: false` を移行契約台帳に照合するようにした。既存配布の15スキーマのコンパイルと成果物の再照合が通過した。Production旧版、Distributed Sessionの旧ファミリー、Package Evidenceの草案版、Manifestの旧版許可、補足文書の必須指定制約の除去の5件は、目録を更新しても拒否した。SDKの再ビルドとStudio実製品の検証は未実施。次工程は公開予定スキーマ間で参照先の版を固定する束縛規則と候補適合ケースの照合。

## 2026-11-28 — 公開予定スキーマの名前空間と版結合を台帳に照合

公開配置検証器が、目録の名前空間とCore・Manifest・Score記述子の版を移行契約台帳に照合するようにした。既存の `sdk-distribution-YUimYG` で公開配置15スキーマをオフラインコンパイルし、npm・wheelを含む配布成果物を再照合した。名前空間の差し替えと、CoreまたはManifest内のScore版を変更して目録の長さ・SHA-256を更新したケースを拒否することを確認した。今回はSDK本体・公開配置の再生成およびStudio実製品の検証は実施していない。次工程は公開予定のCompanion版とManifestのrole・family・versionの照合を確認する。

## 2026-11-28 — Studio受入チェッカーで副題編集済み対照ファイルを検証

受入チェッカーに任意の `--subtitle` を追加した。配布版npmのConverterで曲名と副題を編集した単体OSTF・OSTFPを照合し、両Scoreの完全バイト識別子の一致、素材・履歴の保持、固定5.4 ZIPの完全バイト復元を確認した。副題を変更していないファイルに副題の期待値を指定した場合は拒否した。隔離npm・wheelのCLI、草案・候補スキーマ、公開予定配置の検証が通過し、成果物とログの識別子も再照合した。配布記録は `artifacts/sdk-distribution-YUimYG/verification.json`。Studio実製品の保存・再読込は未実施。次工程は候補規範本文と公開予定スキーマの版結合を監査し、対応するStudio製品ビルドが用意できた時点で同じ受入ケースを実行する。

## 2026-11-28 — 単体候補OSTFの副題編集を両Converterに追加

`set-candidate-core-subtitle` と `remove-candidate-core-subtitle` を公開し、入出力の識別子をJSONで返すようにした。TypeScript 5.9.3のビルドと隔離npm版・wheel版のCLI試験が通過した。Unicode副題の追加・置換・削除後に単体出力と候補OSTFP内Scoreが完全バイト一致すること、JSONの識別子が実際のバイトと一致すること、既存出力が変わらないことを確認した。CLIの利用例と候補規格の一致条件を更新した。配布記録は `artifacts/sdk-distribution-rMUp3N/verification.json`。次工程はスキーマ付き配布検証でStudio受入チェッカーに副題編集済みの対照ファイルを通すこと。スキーマ付き配布検証とStudio実製品の保存・再読込は今回未実施。

## 2026-11-28 — 単体候補OSTFの副題編集を両SDKに追加

入力の完全バイト識別子を照合してから、単体候補OSTFの副題を追加・置換・削除できるようにした。固定DSP例の候補で、各変更後の単体Scoreと候補OSTFP内ScoreがTypeScript・Pythonの両方で完全バイト一致することを確認した。TypeScriptビルドと候補スキーマ適合試験が通過した。次工程は単体副題のConverter対応と配布検証。Studio実製品は未検証。

## 2026-11-28 — 候補OSTFPの副題編集を配布Converterで検証

両Converterに副題の追加・置換と削除を公開した。隔離npm版・wheel版で、Unicode副題の3段階の出力をSDKと比較し、ZIPの完全バイト、入力・出力識別子、再束縛先、既存出力の非上書きを確認した。配布記録は `artifacts/sdk-distribution-lNqn8y/verification.json`。この工程ではスキーマ付き配布試験とStudio実製品は未実施。次工程は単体候補OSTFの副題編集とホストの履歴保持を照合する。

## 2026-11-28 — 候補OSTFPのScore副題編集を両SDKで公開

既存の限定メタデータ編集を候補版の副題にも公開し、追加・置換・明示削除を実装した。固定Portable DSPの候補にUnicodeの副題を設定して置換・削除し、曲名、履歴、復元した元ZIPの保持を確認した。各段階の候補ZIPのSHA-256は両SDKで一致し、TypeScriptビルドと候補適合試験も通過した。次工程は両Converterと隔離配布版からの操作を検証する。Studio実製品は未検証。

## 2026-11-28 — 候補インベントリの外部ホスト用サンプルを追加

CLIから候補OSTFPの版と移行元を取得するサンプルを作成した。QhDtjNの隔離npm・wheelを使用し、固定Portable DSPの候補で、識別子・束縛数・履歴の出力が一致した。固定5.4入力には一覧を返さず、候補でない旨を報告した。次工程は製品ホストが返す実ファイルと、規格候補の対応範囲の照合。今回のスキーマ付き配布手順全体とStudio実製品は未検証。

## 2026-11-28 — 候補ホストインベントリをValidator CLIから取得

`--candidate-inventory` を両CLIに追加し、文書・素材・束縛・履歴を成功応答から取得できるようにした。隔離npm・wheelで候補の一覧がSDKと一致し、誤って5.4を指定した場合は一覧を返さず拒否することを確認した。通常の候補の応答も従来どおり確認した。配布記録は `artifacts/sdk-distribution-QhDtjN/verification.json`。次工程は外部ホスト向け利用例と、規格の対象範囲・Studio実製品の照合。

## 2026-11-28 — ホスト用インベントリに候補OSTFPの履歴を公開

TypeScriptとPythonのホスト用インベントリに履歴IDとエントリーの識別情報を追加した。内包ZIPの版を偽った候補でも、外側の検査が済んだ履歴の宣言を取得でき、復元では実体の版不一致を拒否する。両SDKの履歴インベントリの一致と公開配置スキーマを含む候補試験、TypeScriptビルドを確認した。次工程はホスト用インベントリを使用する外部連携の検証。今回の新APIの隔離配布版およびStudio実製品は未検証。

## 2026-11-28 — 候補OSTFPの適合証拠とStudio受入を対応付け

候補2.0.0で構造、文書整合性、素材、履歴、公開予定配置、Studio実製品に必要な証拠を適合性資料にまとめた。配布方針から最新のAt6Sw9の記録に接続し、配布成果物、適合ログ、受入データ、公開配置を再照合した。SDKの適合試験をこの工程で再実行したものではない。次工程は残る規範参照の確定と対応製品での実行記録。Studio実製品は未検証。

## 2026-11-28 — Studio受入チェッカーのSDKによる対照試験を配布工程へ組み込み

隔離npmのConverterで候補の単体OSTFとOSTFPの曲名を編集し、両方を受入チェッカーに渡すようにした。単体とパッケージ内の編集済みScoreの識別子を比較し、元の5.4 ZIPの復元結果を期待値と照合する。SDKによる対照試験の結果は `studioCandidateFixture.sdkControlChecks` に記録する。隔離npm・wheelの配布検証と成果物の再照合は通過し、対照試験も成功した。配布記録は `artifacts/sdk-distribution-At6Sw9/verification.json`。次工程は製品が保存した候補OSTF・OSTFPを同じ条件で照合することと、候補規範本文の残項目を確定すること。Studio実製品の往復は未検証。

## 2026-11-28 — Studioの候補受入データに5.4復元期待値を記録

受入データ生成時に元の5.4 ZIPを復元し、入力と完全バイトを比較するようにした。生成する期待値には履歴IDと識別子を記録し、成果物の再照合で履歴記述子と固定5.4原典台帳に照合する。fjyrL5の隔離npm版で受入データを再生成し、照合に成功した。配布記録の期待値ハッシュを更新しても、復元期待値の改変は拒否した。この工程で配布手順全体とStudio実製品は未実施。次工程は製品入出力の採取および候補適合範囲の確定。

## 2026-11-28 — Studio受入の移行元を固定5.4の原典台帳と照合

候補OSTFPの編集中に維持された元ZIPを、Portable DSP例04の固定SHA-256・バイト長に照合するようチェッカーを更新した。fjyrL5の隔離npm版で期待したサンプルを受理し、候補と再保存後の両方に別の有効な5.4 ZIPを格納して識別情報も更新した入力を拒否した。Studioツリーは7e1dbd8で実製品の候補往復は未検証。次工程は対応製品が生成したファイルと同じ受入条件を照合すること、および候補規範本文の確定。

## 2026-11-28 — 候補適合試験ログを配布記録へ追加

スキーマ付き配布検証が、候補スキーマとSDKの試験出力を `candidate-conformance.log` に保存し、配布記録に識別子を含めるようにした。隔離npm・wheelのスキーマ付き配布検証と成果物の再照合が通過した。ログを同じ長さのまま改変したケースを拒否した。配布記録は `artifacts/sdk-distribution-fjyrL5/verification.json`。Studio実製品の結果はこのログの対象外。次工程は規範節の適合範囲と製品受入の確認。

## 2026-11-28 — 候補OSTFPの履歴IDとパスの衝突を照合

別の履歴パス・アクティブScore・予約メンバーとの大小文字違いの衝突、および別パス間での履歴ID重複を、NMApJRの隔離npm・wheelで検証した。候補・公開配置スキーマが許容する形でも、両Readerは4例を拒否した。次工程は候補の公開前確認で、履歴・文書・素材の適合性と製品受入を整理する。Studio実製品は未検証。

## 2026-11-28 — 候補ZIPの履歴メンバー識別子の不一致を検証

Manifestの形状が適合する一方、履歴メンバーのSHA-256、バイト長、移行元IDがそれぞれ食い違う候補3例を作成した。NMApJRの隔離npm・wheelは、明示復元に進む前に全例を拒否した。候補スキーマと公開配置を含む候補適合試験が通過した。Studio実製品は未検証。次工程は移行履歴を持つ候補の編集と保存がStudioで検証可能かを再確認し、独立して候補の適合範囲を詰める。

## 2026-11-28 — 候補履歴ZIPの外側読取と内側復元の検査を照合

履歴メンバーが1.4.0を宣言し、実体が2.0.0の候補OSTFPを作成した。NMApJRの隔離npm・wheelは外側の候補読取で履歴バイトを保持し、明示復元時にはSDK.INVALID_MANIFESTを返した。5.4への現在状態の投影は対象履歴IDを報告し、履歴メンバーを出力しなかった。候補適合試験を再実行した。次工程は履歴付き候補に対する実製品の入出力と、残る規範参照条件を整理する。Studio実製品は未検証。

## 2026-11-28 — 公開配置の対応表を作成し配布検証を再実行

公開配置の15スキーマに対応する規格節または固定5.4の系列を示した。現行ソースから隔離npm・wheelを作成し、往復サンプル、継承6スキーマの差分、公開配置の参照先、両SDKの草案・候補適合試験を検証した。保存済み成果物の再照合も通過した。配布記録は `artifacts/sdk-distribution-NMApJR/verification.json`。次工程は規範本文で残る版結合・参照規則の確定と、Studio対応ビルドでの製品受入。公開URL配備とStudio実製品は未検証。

## 2026-11-28 — 公開配置の参照先定義をオフラインで照合

公開配置の目録検証で、スキーマ参照先のJSON Pointerまで検査するようにした。VYLXzyの公開配置15スキーマのコンパイルと配布成果物の再照合を確認した。目録を更新しても、同一ファイル内の欠落定義と固定5.4の依存ファイル内の欠落定義は拒否した。今回の全配布手順とStudio実製品は未再検証。次工程は規範文書と公開用スキーマの対応表を整え、配布手順を再実行する。

## 2026-11-28 — 公開配置の継承スキーマとライセンスを原典照合

公開配置の検証を固定5.4原典台帳にも結び付けた。VYLXzyの候補15スキーマをコンパイルし、配布成果物の再照合を確認した。継承スキーマとライセンスに対し、バイト長を保ったまま内容と配置目録を変えた2ケースを拒否した。この工程でSDK全配布手順は再実行していない。次工程は依存する固定スキーマと候補規範節の対応を確認し、Studioの製品受入条件を追う。

## 2026-11-28 — Productionと関連3スキーマの継承差分を台帳化

Production・Audio Model・Expression・Portable DSPで、固定5.4から変わる版識別、参照、試作の構造制約をJSON Pointerで列挙した。草案と候補の6対象を照合し、候補試験は両ソースSDKと公開配置スキーマで通過した。追加4スキーマの未宣言の追加プロパティ制約変更は全件拒否した。次工程は継承版を持つ付随スキーマの同一性と依存解決を確認する。今回の全配布手順とStudio実製品は未検証。

## 2026-11-28 — 候補CoreとManifestの5.4継承差分を検証

草案で使用するJSON Pointerの比較処理を候補スキーマにも適用した。固定5.4原典の識別子と台帳を照合し、候補CoreとManifestで未宣言の差分がないことを確認した。候補CoreのPPQ上限を変更した試験データは該当ポインタを報告して拒否した。ソースの両SDKと公開配置スキーマの候補試験は通過した。この変更後の配布検証全体とStudio実製品は未検証。次工程はProduction・Expression・DSPの継承差分を同じ方法で照合する。

## 2026-11-28 — Studio受入試験で移行元ZIPの復元を照合

Scoreの曲名編集を検査する候補OSTFP用チェッカーに、移行元参照の保持と元5.4 ZIPの完全バイト復元を追加した。VYLXzyの隔離npm版でSDK出力を受理し、履歴ファイルを残したままManifestの移行元参照を除いた候補を拒否した。Studioツリーは7e1dbd8で、候補OSTFPに対応した製品の往復は未検証。次工程は製品対応後の入力採取と、継承スキーマに対する候補の適合条件の整理。

## 2026-11-28 — 互換経路の索引と往復サンプルを追加

5.4・草案・候補の移行、編集済み状態の5.4投影、元ZIPの復元を互換性文書にまとめた。固定Portable DSP例04のサンプルを開発ツリーとVYLXzyの隔離npm版で実行し、同じ識別子を確認した。5.4投影では変更後の曲名を、履歴復元では元ZIPの完全バイトを確認した。配布検証からもサンプルを実行するよう接続した。この変更後の配布手順全体は未再実行。次工程はStudioでの実際の入出力を既存の受入チェッカーと照合するか、対応範囲を候補版の資料に反映する。

## 2026-11-28 — 配布Converterで候補OSTFPから5.4の元ZIPを復元

両Converterに `restore-candidate-source` を追加した。任意補足を履歴に退避した候補について、履歴ID、元ZIPの識別子、出力バイト、既存出力の非上書きを隔離npm・wheelで確認した。草案・候補スキーマ付き配布検証と成果物の再照合も通過した。配布記録は `artifacts/sdk-distribution-VYLXzy/verification.json`。次工程は移行・投影・履歴復元の対応条件を規格の利用者向け索引に集約する。Studio実製品は未検証。

## 2026-11-28 — 候補OSTFPから固定5.4の移行元を復元

候補専用の復元APIを両SDKに公開した。候補の移行元履歴を独立上限で開き、固定5.4の版と識別子を照合して完全バイトを返す。Portable DSP例04の編集済み候補から元の5.4を復元でき、履歴のZIP上限が1バイト不足する場合は両SDKで拒否した。TypeScriptで移行元未宣言の拒否も確認した。TypeScriptビルドとソースSDKによる候補スキーマ試験が通過。次工程はConverterで候補からの直接復元を公開し、隔離npm・wheelの両CLIで確認する。Studio実製品は未検証。

## 2026-11-28 — Converterで任意補足の退避と履歴復元を照合

両Converterの `plan-migration` と `migrate-draft` に `--archive-optional-supplement PATH` を追加した。隔離npm・wheelで、退避指定の報告、必須文書の拒否、`restore-source` による5.4 ZIPの完全復元、候補OSTFP移行後の元ZIPの完全バイト保持を確認した。スキーマ付き配布検証と成果物の再照合も通過した。配布記録は `artifacts/sdk-distribution-4McXK0/verification.json`。次工程は候補OSTFPの履歴復元を公開SDK経由で扱う条件の整理。Studio実製品は未検証。

## 2026-11-28 — 明示選択した任意補足文書を履歴へ退避

両SDKの5.4移行に任意補足文書のパス指定を追加した。未知の任意文書をアクティブな構成から外し、元ZIPを完全バイトで履歴に保持することを確認した。必須文書の退避指定は拒否した。TypeScriptのビルドと草案スキーマ適合試験が通過。ログは `artifacts/optional-supplement-archive.log`。この変更はソースSDKで検証済み。次工程はConverterのオプション、履歴復元、候補OSTFPへの継承を隔離配布版で照合する。Studio実製品は未検証。

## 2026-11-28 — 未知補足文書を配布Converterで抽出

`extract-migration-review` の試験に、固定5.4の未知任意補足と未知必須補足を追加した。元ZIPと抽出文書の識別子、診断コード、内容、再実行時の出力非上書きを隔離npm・wheelの両CLIで確認した。スキーマ付き配布検証と成果物の再照合も通過した。配布記録は `artifacts/sdk-distribution-aeveE7/verification.json`。次工程は旧版の任意文書を履歴へ保存する場合の明示条件と、必須の依存関係を維持する条件の整理。Studio実製品は未検証。

## 2026-11-28 — 5.4の不透明な補足文書を移行レビューで抽出

両SDKの移行レビュー抽出に未知・不適合な補足文書と必須不透明文書を追加し、同じパスの複数診断では一度だけ抽出した。草案スキーマ全適合試験で、既知任意、既知必須、未知任意、未知必須、本文不適合の5ケースを検証した。移行を保留するケースでは元ZIPと文書を完全バイトで保持する。ログは `artifacts/supplement-review-final.log`。次工程は抽出のCLI配布再検証と、旧版文書を履歴のみへ残した場合の可逆性の整理。Studio実製品は未検証。

## 2026-11-28 — 候補の任意補足文書の互換性を照合

固定Portable DSP例04の補足文書について、候補編集と5.4投影で記述子と完全バイトを保持した。402OA3の隔離npm・wheelは、未知ファミリー、必須指定、本文が実行済みと主張する文書を拒否した。候補スキーマと公開配置スキーマも未知ファミリーと必須指定を拒否し、本文側の条件はReaderが検査することを確認した。次工程は未知文書を含む固定5.4入力について、移行レビュー抽出・履歴復元と候補版への昇格条件を照合する。Studio実製品は未検証。

## 2026-11-28 — 共有素材修正版を配布検証し、未束縛素材の保持を照合

新規npm・wheelを隔離導入し、共有素材の5.4投影、草案・候補スキーマ、公開配置、Studio受入用データを検証した。宣言済みの未束縛バイナリ素材は曲名編集と5.4投影後も完全バイトで保持し、同じバイト列を未宣言で格納したZIPは両SDKが拒否した。成果物の再照合も通過。配布記録は `artifacts/sdk-distribution-402OA3/verification.json`。次工程は既知の補足文書と未知の文書の互換性境界を候補の規範本文・試験で照合する。Studio実製品は未検証。

## 2026-11-28 — 候補OSTFPの共有素材を5.4投影で保持

候補OSTFPの5.4投影で単体Core向けのリソース制約が適用されていたため、両SDKで候補パッケージのローカル束縛を使うよう修正した。CoreとExpressionが同じ素材を参照する入力で、曲名編集と5.4投影後も両束縛と素材が維持され、両SDKの出力SHA-256が一致した。単体投影はローカル束縛を利用しないため従来どおり拒否する。次工程は新SDKの隔離配布検証と、未知のメンバーの保持条件の照合。Studio実製品は未検証。

## 2026-11-28 — 候補素材束縛の参照元を照合

候補Expressionの語彙素材を、宣言された参照元から解決した。LOpmogの隔離npm・wheelは他文書と大文字小文字の異なるパスからの取得を拒否した。候補ZIPでも、他文書、大小文字の不一致、未宣言リソース、束縛重複、未宣言素材の5ケースを両SDKで拒否した。規格草案に参照元の照合規則を記載した。次工程は同一素材を複数文書が共有するケースと、未知のメンバーの保持範囲を候補試験で照合する。Studio実製品は未検証。

## 2026-11-28 — 候補Manifestと実Scoreの照合を追加検証

候補版を宣言するManifestに、固定5.4、草案、異なるformatのScoreを格納し、記述子のハッシュを更新する場合と維持する場合の6ケースを作成した。Manifest単体は適合し、実Scoreは不適合となることを候補・公開配置スキーマで確認した。LOpmogの隔離npm・wheelは全ケースを拒否した。次工程はZIP内のScore以外の参照・依存関係を規範本文で整理し、適合試験の対象と照合する。Studio実製品は未検証。

## 2026-11-28 — 候補アクティブ文書6役割の版とハッシュを照合

Production、Expression、DSP、準備済みDistributed Session、Generation・Reproducibility証拠の文書本体を草案版に交換し、記述子のハッシュを維持した場合と更新した場合を検査した。LOpmogの隔離npm・wheelでは12ケースを両方が拒否し、診断コードも一致した。候補スキーマと公開配置スキーマも不適合な文書版を拒否した。配布手順全体とStudio実製品はこの工程では未再実行。次工程は実Score版とManifestのScore記述子が食い違う場合の試験、および規範本文の参照規則整理。

## 2026-11-28 — 候補ManifestとScoreの版結合を照合

固定5.4、草案、候補のManifest版とScore版の9組を、LOpmogの隔離npm・wheel、候補スキーマ、公開配置スキーマで比較した。候補2.0.0とCore 6.0.0の組だけを候補の読込経路で受理した。規格草案にアクティブ文書6役割の版表を追加した。次工程は候補Manifestの記述子と実ペイロードの版・ハッシュが一致する条件を残りの役割で照合する。Studio実製品は未検証。

## 2026-11-28 — 公開配置の実スキーマで候補版の組み合わせを検証

候補適合検査が、公開配置のスキーマIDと構造を候補バンドルに照合し、実ファイルで同じ受理・拒否ケースを実行するようにした。LOpmogの隔離npm・wheelを使った候補試験が通過。Coreの版を変え、そのファイルの目録ハッシュと長さも更新した配置は不一致として拒否した。この変更後の配布手順全体は未再実行。次工程は候補形式の版結合と継承条項を規範本文に集約し、製品の往復条件と照合する。

## 2026-11-28 — 配布検証の入力草案を現行ソースと照合

配布検証のスキーマ指定時に、入力のコピーを現行ソースから再生成した草案と照合するようにした。追加・欠落・内容差のあるファイルを一覧で報告し、SDKビルドに入る前に終了する。旧バンドルではExpressionとPortable DSPの2ファイルを特定して拒否した。現行バンドルでは両配布SDKの適合試験、スキーマ検査、保存済み成果物の再照合が通過した。配布記録は `artifacts/sdk-distribution-LOpmog/verification.json`。次工程は6.0候補の公開IDと版結合の確定に向けた規範本文と台帳の整合確認。

## 2026-11-28 — 曲名編集後の互換投影を配布CLIで照合

固定Portable DSP例04から候補を作成し、単体OSTFとOSTFP内の同一Scoreに同じ曲名編集を適用した。隔離npm・wheelで、単体の5.4投影がパッケージの5.4投影と同じScoreを完全バイトで返すことを確認した。SDK対応表に両経路の適用条件を追記した。現行ソースで草案18・候補15スキーマを生成し、配布SDKの適合試験と成果物の再照合も通過した。古い生成済み草案ではExpression・DSPの試験が失敗したため、同じチェックアウトからの再生成手順を記載した。配布記録は `artifacts/sdk-distribution-quNkvA/verification.json`。次工程は検査対象と現行生成スキーマの同一性を配布検証の開始時点で確認すること。Studio実製品での往復は未検証。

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
