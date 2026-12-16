<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-017.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-017.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-017.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-017.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)



WindowsのCLAPサイドチェイン性能警告を同じ公開版バイナリで再現した。外部バリデーターは全件試験6回中1回、単独試験6回中2回で警告を返した。拒否時にもバイナリとログのSHA-256、終了コード、拒否理由を記録する。

PythonとJavaScriptのOSTFP開封APIで確認済み原本のSHA-256を指定できるようにした。Windows x64でZIPコメントだけを変更した対照を使い、C ABIと同じ診断を返すこと、原本の保持は可能で開封と素材検査は停止することを確認した。

音源復元のJavaScript参照例に、実DAWの収録なしで繰り返せる配布試験を追加した。公開済みnpmとwheelで、2ホスト分の合成データと6件の拒否対照を照合した。

SDK 1.1.10を正式公開した。Windows・macOS・Ubuntuで配布とネイティブ受入を検証し、GitHubから再取得した配布物5点のサイズとSHA-256が一致した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.10) · [公開証跡](../../../releases/receipts/SDK-1.1.10.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49691627870) · [リリースノート](releases/SDK-1.1.10.md)

保存済みの音源復元をJavaScriptでも検証できる参照例を追加した。Windows x64の独立2ホストで、許可済みプリセットと再オープン後のPCMがPythonの結果と一致した。変更済みOSTFP、素材の欠落・不一致、別の保存状態、再オープン後に変わった音声、別プリセットで変わらない音声を拒否した。

SDK 1.1.10候補の旧ビルドはCIの28件を通過したが、同梱のインストール例が1.1.9を指していた。案内を修正し、CIに配布ファイル名との照合を追加した。

Package C ABI 1の開封プレビューでも、照合済みのスコアのパス・版・曲名・PPQ・識別情報をscoreOverviewに返す。Windows x64で既存のCコンシューマー、Python、JavaScriptを使い、必須素材の欠落・不一致・復旧を比較した。次はdevelopのLinux・macOSの受入試験で照合する。

PythonとJavaScriptの開封レポートで、外部素材が欠けても、照合済みスコアの概要を任意で取得できる。スコアのパス、曲名、版、PPQ、ハッシュを返し、プロジェクト全体の読込可否を別に示す。

代替レンダーが存在しないリージョンや別の音源を使うリージョンを指す場合、Package Cは対象の代替レンダーIDとregionIdsの位置を返す。照合済みスコア概要は読み取れる。 [復旧手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

代替レンダーのリージョン参照とProduction照合値の欠落について、PythonとJavaScriptでもCと同じ診断コード・原因・文書パス・JSON Pointer・対象IDを返す。

代替レンダーがProductionに未宣言の音源を指す場合、C・Python・JavaScriptの開封診断はaudioAssetIdの位置と代替レンダーIDを返し、試聴を止める。

代替レンダーの音源がProductionに存在しても、対応するManifestバインディングがなければ、C・Python・JavaScriptはaudioAssetIdの位置を示して試聴を止める。

代替レンダーが音声以外の素材や、存在しない機器・グラフ・入力チャンネルを指す場合、C・Python・JavaScriptは該当項目と代替レンダーIDを示し、試聴を止める。

代替レンダーでリージョンIDが重複する場合は2回目のregionIds要素を、終了Tickが上限を超える場合はcoverageを、C・Python・JavaScriptが開封診断で示す。

代替レンダーが近似または著者申告を宣言する場合、C・Python・JavaScriptは該当項目を示して追加確認を求める。保存リージョンが空の代替レンダーは読み取れるが、試聴候補にはならない。

音源復元結果の照会で、事前確認したOSTFPのSHA-256を指定できる。実測証跡の原本が異なる場合は、DAWのキャプチャを再検証する前にSDK.STALE_ARTIFACTを返す。

SDK 1.1.9を正式公開した。Windows・macOS・Ubuntuで配布とネイティブ受入を検証し、GitHubから再取得した配布物5点のサイズとSHA-256が一致した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.9) · [公開証跡](../../../releases/receipts/SDK-1.1.9.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49662079058) · [リリースノート](releases/SDK-1.1.9.md)

SDK 1.1.8を正式公開した。Windows・macOS・Ubuntuの配布とネイティブ受入を検証し、GitHubから再取得した配布物5点のサイズとSHA-256が一致した。次は、ZIP内メンバーの欠落や代替レンダーがない場合の診断を3環境で照合する。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.8) · [公開証跡](../../../releases/receipts/SDK-1.1.8.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49628917916) · [リリースノート](releases/SDK-1.1.8.md)

SDK 1.1.7を正式公開した。Windows・macOS・Linuxの配布検証が成功し、公開された5点を再取得してサイズとSHA-256を照合した。規格はOSTF 6.0.0。公開候補の確定後に別ブランチで検証したOSTFP開封診断とPortable DSPの変更をdevelopに統合した。統合後の3環境の配布検証が次の確認項目となる。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.7) · [公開証跡](../../../releases/receipts/SDK-1.1.7.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49589873266)

SDK 1.1.6を正式公開した。Windows・macOS・Linuxの配布CIが成功したコミットをタグに固定し、公開された5点を再取得してサイズとSHA-256を照合した。OSTF規格は6.0.0。Package C ABI 1の開封プレビューで、素材、スコア、制作文書の診断と原本の識別情報を確認できる。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.6) · [公開証跡](../../../releases/receipts/SDK-1.1.6.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49563466075)

必須プリセット復旧後の双方向再開封で、初回保存、再保存、Undo後のアーカイブを配布CIの証跡に残す。Windowsでは両ホストの保存結果が一致し、2回目のUndoが初回保存をバイト単位で復元した。比較器は片方向の欠落、プリセットやUndoの差し替え、OSの誤記を拒否した。 [受入手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

保存済みレンダーを宣言するPortable DSP文書にProductionのSHA-256がない場合、Cの開封診断で対象文書と該当位置を示し、開封と試聴を止める。原本の識別情報と照合済みスコア概要は引き続き取得できる。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Ubuntuの配布CIが検出したAPIリファレンス6ファイルのサンプル行リンクを再生成した。ネイティブ集約ではZIP破損、Manifestと版宣言、通常の音源と試聴用レンダーの区別を必須にした。Windowsの実測報告を受理し、欠落・書き換えを加えた12件を拒否した。 [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49653001552/job/152930629792)

ネイティブ受入の集約レポートに、JavaScriptで再開封したWAVの照合を必須とした。WindowsとUbuntuのCI成果物をダウンロードし、両方でPythonのプレビューと同じ96,044バイトとSHA-256を確認した。JavaScriptの記録欠落、ハッシュ不一致、無効なバイト長は両環境のレポートで拒否した。 同梱ファイルの欠落3件と重複宣言1件についても、3環境の集約で診断位置と操作可否を確認する。Windowsの実測報告を受理し、欠落や書き換えを加えた10件の報告を拒否した。 Productionの素材参照がない場合に、Cの開封プレビューが保存済み音声の試聴を不可と判定するようにした。WindowsでPythonとJavaScriptと同じ理由が返り、試聴候補のあるプロジェクトでは引き続き再生前の確認が必要だった。 通常のWAVリージョンと保存済みの代替レンダーを区別した。WindowsでC・Python・JavaScriptが通常の入力を代替レンダーとして提示せず、明示した代替WAVは従来と同じバイト列で再開封できた。

公開済みSDK 1.1.7のwheelと現行開発版で作った2種類の受入報告を使い、同じOSTFPをPythonとJavaScriptで再開封した。必須のプリセットとWAVを照合し、保存済みWAVをバイト単位で再現した。宣言版を書き換えた報告はWAVを書き出す前に拒否した。C受入試験にも独立したJavaScript再開封を組み込んだ。 PythonとJavaScriptのTools参照ホストで、初回読込時にプロジェクトの上限を適用する。Windowsで、上限超過とファイル欠落を検出し、元のファイルと既存のSQLiteチェックポイントを保持した。 Tool応答中に作業ファイルが欠落または差し替わった場合も、両参照ホストがプレビューを拒否する。Windowsで競合した状態を保持し、Undoが増えないことを確認した。 復旧して保存したOSTFPをPythonとJavaScriptで相互に開き、2回目の編集をプレビュー・保存してUndoした。Windowsで両方の保存結果が一致し、初回保存を完全に復元できることを確認した。 2回編集したOSTFPの再読込を公開済みSDKでも照合した。1.0.0のJavaScriptは外部素材なしの保存結果を開けた。1.1.7のJavaScriptとPythonは、ホストから必須プリセットを渡した復旧後の保存結果も開き、アーカイブとスコア、添付ファイルの識別情報が一致した。 必須プリセットの復元前に、前回の検査と同じOSTFPかを確認する。WindowsのCLAP参照ホストでZIPコメントだけが異なる場合の起動前拒否を検証し、正しい組み合わせでは復元後のPCMが保存前と一致した。 TransitとREAPERの既存の音源復元記録を、採取時のOSTFPのSHA-256に固定して再検証した。両方で再開封後のPCMが記録と一致し、ZIPコメントだけを変更した入力はDAWのデータを読む前に拒否した。

素材が欠けているOSTFPや対応外の版を開く前に、Manifestのパッケージ版とスコア版をPythonとJavaScriptでも照会できるようにした。宣言版と検証済み版を分け、開封の判定は従来どおり行う。SDK 1.1.7で公開物の検証に使った重複コピー5点、45,763,296バイトをCドライブから削除した。正本と公開証跡を保持した。 未対応のパッケージ版と、対応するパッケージ版とのスコア版不一致をCが区別するようにした。WindowsでC・Python・JavaScriptが両方の原本を保持して開封を拒否し、スコア版不一致の診断が一致した。

統合版の配布CIで、Portable DSPのC例に必要なヘッダーの収録漏れと、移設したPackage Cの再現試験でPythonの相対パスが解決できない問題を修正した。Windows x64で再検証し、展開したDSP受入ZIPのCTest 2件、Python 75件、JavaScript 82件が通過した。統合版の3環境CIは次の確認項目。 [修正前のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49614888989)

Production文書のチャンネル配列にオブジェクト以外の値がある場合に、その位置を開封診断で返すようにした。Windows x64のC・Python・JavaScript参照ホストは、同一のOSTFPに対してproduction.jsonの/channels/1とSDK.INVALID_MANIFESTを返した。原本の識別情報は一致し、Cでは検証済みスコア概要を読めた。 同梱のスコア・付随文書・素材がZIP内にない場合に、Cの開封プレビューでManifestの宣言位置と対象IDを返すようにした。Windows x64の参照ホストでC・Python・JavaScriptの診断と原本の識別情報が一致した。Cの従来の素材検査は引き続き開封を拒否する。LinuxとmacOSでの検証は今後行う。 ManifestのJSON破損とパッケージ版・スコア版の欠落を、WindowsのC・Python・JavaScript参照ホストで検証した。元の識別情報を保持し、開封と後続操作を止めた。Cの開封結果は版宣言の位置を示し、従来の素材検査のエラーも維持した。 WindowsでZIP末尾を欠いたOSTFPを確認し、C・Python・JavaScriptが同じ原本識別情報を返して開封を拒否することを確認した。従来の素材検査用C APIのエラーステータスも照合した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

同梱の制作文書や音声の照合に失敗しても、SHA-256と構造を照合済みのスコア概要をC開封プレビューから読めるようにした。スコア自体のハッシュ不一致や構造不正では概要も拒否し、プロジェクト全体の開封と再生は止めた。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C参照ホストで指定素材が読めない場合と読込上限を超えた場合に、素材IDと入力内の位置を返すようにした。Windows x64で先頭・2番目の未読込と上限超過を検証し、C・Python・JavaScriptの診断が一致した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Windows x64でC SDKをインストール後に移設し、ソースツリー外のCコンシューマーから原本照合を確認した。再コンパイルしていない旧Cコンシューマーを新旧DLLで実行し、必須素材の欠落時と照合成功時に返るレポートがバイト単位で一致した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

C参照ホストに原本OSTFPのSHA-256照合を追加した。前回と同じバイト列では従来の開封レポートが返り、ZIPコメントだけを変更した原本では素材ファイルの読込前にPythonと同じ診断が返った。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

CTestにCLAP収録の波形照合と第三者バリデーターを追加した。Windows x64の関連5件が通過した。バリデーターのDebug計測ではデノーマル（非正規化数）入力の処理時間について警告が1件出た。 [再現手順](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

収録用CLAPに共通DSPチェーンをつなぎ、48 kHzの参照ホストでタイムラインのフレーム0から96,000ステレオフレームを照合した。フレーム位置と波形の検証コマンドを追加した。独立DAWの隔離起動は収録開始に至らなかった。 [再現手順](../sdk/portable-dsp/README.md#check-a-traced-planar-chain-in-a-host)

CLAP参照ホストが既存ゲインプラグインのパラメーターIDを取得し、フレーム位置を指定したイベントを渡した。ホスト側のローパスとディレイをつなぎ、Windows x64で3種類のサンプルレートと4種類のブロック分割の波形、およびリセット後の無音を同じ期待値で照合した。 [再現手順](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

Windows 11 x64のWASAPI参照ホストで、インストール済みDebug DLL（Portable DSP C ABI 1）のステレオ平面DSPチェーンを動かした。44.1・48・96 kHzで各64ブロックの波形が計算値と一致した。各レートでDebug CRTの確保・解放、プロセスの読み取り・書き込み・その他のI/Oは0件だった。出力は無音を送信し、波形は送信前に比較した。実ホストでの長時間処理と物理出力の照合は別途確認する。 [再現手順](../sdk/portable-dsp/README.md#run-the-planar-chain-in-wasapi)

インストール済みDebug DLLを外部Cプログラムから呼び、ゲイン・ローパス・ディレイの共有素材を12通りの構成で検証した。波形とリセット結果を照合し、処理ブロックごとにDebug CRTのメモリー確保・解放とプロセスのI/O操作を観測した。 [再現手順](../sdk/portable-dsp/README.md#build-and-run)

Cサンプルを別プロジェクトとしてビルドし、インストール済みの共有ライブラリを公開C ABI経由で検証した。CとC++で同じ入力・期待値を使い、3種類のサンプルレートと4種類のブロック分割で、ゲインイベントの位置、ステレオ出力、リセット後の無音を照合した。 [再現手順](../sdk/portable-dsp/README.md#build-and-run)

ゲイン、1ポール・ローパス、固定ディレイの準備済み処理を連結し、3種類のサンプルレートと4種類のブロック分割で計算上の出力と照合した。ゲインの適用フレーム、3フレームの遅延、リセット後の無音が一致し、処理中のC++メモリー確保・解放は観測されなかった。 [再現手順](../sdk/portable-dsp/README.md#build-and-run)

OSTFPの付随文書参照診断、素材復旧中のスコア概要、独立ホストでの保存済みWAV再現をSDK 1.1.7候補にまとめた。検証用ZIPの作成元情報を固定し、API資料のサンプル行リンクを再生成する。 [リリースノート](releases/SDK-1.1.7.md)

必須素材の欠落やハッシュ不一致でOSTFP全体を開けない場合も、内蔵スコアの検査に通ればC APIで概要を参照できる。必須プリセットの欠落とスコアの破損が重なった場合は両方を報告し、原本を保持した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

必須プリセットを照合後、JavaScript参照ホストがPython参照ホストと同じOSTFPを独立して開き直し、保存済みWAVを別ファイルに書き出した。WAVはバイト単位で一致し、改変した試聴レシートと差し替えた証跡を拒否した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

付随文書に保存されたスコアの文書IDと改訂IDを、OSTFP内のスコアと照合する診断をC・Python・JavaScriptで揃えた。IDが異なる場合はそれぞれのフィールドを示し、IDと指定素材が合う場合は開封前の確認を通過した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Portable DSPとMusical Expressionのスコア参照について、版とSHA-256の不一致をC・Python・JavaScriptで照合した。診断は付随文書のID、格納先、該当フィールドを返す。原本は保持され、C APIからスコア概要を確認できる。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Musical Expression文書の制作セッション参照について、一致する場合と、古いSHA-256を参照する場合をC・Python・JavaScriptで照合した。不一致の診断に文書ID・パス・JSON Pointerが含まれ、スコア概要を参照でき、原本が保持されることを確認した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

ZIPの時刻だけを変更したコピーで、インストール済みPython SDKが同じ試聴レシートを再照合し、同じWAVを書き出せることを確認した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

DSP参照の修復後に、旧レシートでの試聴を拒否してWAVを作成しないことを確認した。更新したDSPを明示的に確認したレシートでは、保存済みWAVが修復前の試聴結果とバイト単位で一致した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

DSPの古い制作文書参照を別のOSTFPで修復し、指定済みプリセットを渡して再読込できることをC・Python・JavaScriptで確認した。拒否した原本と無関係な同梱ファイルはバイト単位で保持した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Portable DSP文書が古い制作文書のSHA-256を参照している場合、C・Python・JavaScriptでDSP文書のID、パス、JSON Pointerを返すようにした。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

1.1.6候補から分けた開発ブランチで、制作文書が参照するスコアの版とSHA-256の不一致を検出した。C・Python・JavaScriptで文書ID、パス、JSON Pointerが一致した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

OSTFP開封の診断改善をSDK 1.1.6候補にまとめた。C ABI 1の既存呼び出しを維持し、素材照合、スコアと制作文書の診断、復旧後の試聴を候補コミットの配布CIで確認する。 [リリースノート](releases/SDK-1.1.6.md)

Package C ABI 1に、パッケージとスコアの宣言版、原本保持と操作別の可否を返すプレビューを追加した。Windows x64で、必須プリセットの欠落・ハッシュ不一致・照合成功をPythonの診断と比較した。旧形式のスコア概要と未対応版の原本保持も確認した。任意プリセットの欠落・ハッシュ不一致・復旧成功で、C・Python・JavaScriptの診断コード、素材ID、JSON Pointerが一致した。欠落時もスコア概要を読める。Windows x64で旧C APIの出力がバイト単位で一致することを確認し、今回のコンパイル中間物10,376,080バイトを削除した。 次は3 OSのCIで照合する。不正なスコアを含むOSTFPの開封プレビューで、素材照合後にスコアの実際の格納先と診断を返すようにした。原本のSHA-256を返し、保存や実行に進める成功とは区別する。同梱スコア・付随文書・素材のハッシュがManifestと一致しない場合も、C APIが該当パスと原本の識別情報を返すようにした。さらに、制作文書のチャンネル一覧が不正な場合に3言語で格納先とJSON Pointerを確認した。C APIはスコア概要の可否を独立して返す。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

同じOSTFPの必須プリセットについて、Package CとPythonが欠落・不一致・照合成功で一致することを確認した。照合後の試聴WAVはレビュー済みハッシュに一致し、古いレシートでは原本と既存のWAVを保持した。この試験を公開の受入コマンドと3 OSのネイティブCIに追加した。 [再現手順](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

JavaScript参照ホストの復旧後編集、実DAWでのプリセット再読込検証、CLAPサイドチェインの回帰試験と失敗時の証跡保持をSDK 1.1.5候補にまとめた。規格はOSTF 6.0.0。候補コミットの配布CIでWindows・macOS・Linuxを検証する。 [リリースノート](releases/SDK-1.1.5.md)

SDK 1.1.5を正式公開した。3 OSの配布CIが成功したコミットをタグに固定し、公開された5点を再取得してサイズとSHA-256を照合した。規格はOSTF 6.0.0。復旧後の編集案を受け渡す参照ホストと、プリセット再読込・CLAPサイドチェインの受入試験を公開した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.5) · [公開証跡](../../../releases/receipts/SDK-1.1.5.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49543040130)

素材復旧後のレビュー済みベロシティ編集とGain CLAPの浮動小数点設定復元をSDK 1.1.4候補にまとめた。OSTF規格の版は6.0.0。正式公開に向けて候補コミットを3 OSで配布検証する。 [リリースノート](releases/SDK-1.1.4.md)

SDK 1.1.4を正式公開した。3 OSの配布CIが成功したコミットをタグに固定し、公開された5点を再取得してサイズとSHA-256を照合した。規格はOSTF 6.0.0。素材復旧後のレビュー済み編集をプレビューとして公開した。公開済みSDK 1.1.3の照合済み中間ZIP3点を削除し、約58 MBを確保した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.4) · [公開証跡](../../../releases/receipts/SDK-1.1.4.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49530585634)

CLAPサイドチェインで非正規化数を16ブロック連続処理し、出力、入力バイト列、成功時と拒否時の浮動小数点設定の復元をWindowsで検証した。同一バイナリの独立validatorは全体で32件に合格し、タイミング試験だけの再実行4回は成功2回と警告2回だった。警告時もJSONと標準エラーをCIに残すようにした。 [検証手順](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

マップ済みプリセットを使った単音をWindowsの実DAWで保存し、別プロセスで再読込して再レンダーした。48 kHzのステレオ10,240フレームが完全に一致し、基準波形との差はPCM24の1量子以内だった。ホストの保存前後で12バイトのプリセット状態も一致した。2つのWAVだけで再読込を判定できる試験を追加した。 [再現手順](SDK_ADOPTION.md#instrument-preset-map-draft)

JavaScriptとPythonの参照ホストで、同じOSTFPを素材復旧から編集案の相互利用、保存、再読込、Undoまで検証した。保存したOSTFPがバイト単位で一致し、異なる編集案や競合する保存・Undoを拒否した。実DAWでJavaScript側の直接保存は未検証。次はこの試験を3 OSの配布CIで確認する。 [再現手順](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

Windowsの実DAWで、素材復旧後に承認したベロシティをMIDIテイクへ適用した。編集後とUndo後のプロジェクトを保存し、別プロセスで再読込してそれぞれのMIDIバイト列が一致した。競合後の古いUndoは検査で拒否した。 [再現手順](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

Python参照ホストで素材復旧後にプレビューを承認し、ベロシティ編集をSQLiteへ保存して再読込とUndoまで実行した。プレビューと異なるスコアや、競合する保存は拒否する。 [再現手順](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

必須素材の復旧後、レビュー済みスコアと一致するベロシティ編集をOSTFPの保存候補として生成できるようにした。TypeScriptとPythonで生成結果が一致し、Productionの参照更新、外部素材宣言と同梱素材の保持、再読込を確認した。 [利用手順](SDK_ADOPTION.md#replay-the-detached-adoption-bundle)

Windowsの実DAWからPython参照ホストを呼び出し、素材復旧後の編集前検査5件を実行した。原本、MIDIイベント、改訂、UndoとRedoの表示が保たれた。既存のUndoとRedoを実行でき、DAW固有のプロジェクトを別プロセスで再読込した後もMIDIイベントは一致した。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

Package C ABIとToolsの素材復旧検査を再現コマンドにした。Windowsで必須プリセットの欠落、不一致、照合成功を比較し、原本の維持と編集提案前の停止を確認した。配布CIでは3 OSで判定が一致した。 [再現手順](SDK_ADOPTION.md#replay-the-detached-adoption-bundle) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49522587381)

素材復旧後の編集範囲検査をSDK 1.1.3候補にまとめ、3 OSの配布CIへ再判定の試験を追加した。Windowsの実DAW試験はプラグインの起動時スキャンで停止し、編集や再読込の結果は未確認。 [リリースノート](releases/SDK-1.1.3.md)

SDK 1.1.3を正式公開した。3 OSの配布CIが成功したコミットをタグに固定し、公開された5点を再取得してサイズとSHA-256を照合した。規格はOSTF 6.0.0。復旧後の編集範囲検査はプレビューとして公開した。旧版の照合済み重複コピー10点を削除し、約90 MBを確保した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.3) · [公開証跡](../../../releases/receipts/SDK-1.1.3.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49517167980)

素材復旧後の検査をJavaScriptとPythonのTools参照ホストに接続した。共通のOSTFPで、プリセットの欠落、不一致、照合成功、古い原本ハッシュ、読み込めないファイルを比較した。照合成功後は読み込みが可能になり、編集は依存関係のレビュー待ちとなった。全ケースで原本、Undo、出力先を保持した。次はこの再判定を独立した実ホストで確認する。 [再現手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

代替音声の受け取りで、読み込み時に確認したOSTFPのハッシュを指定できるようにした。古いハッシュは、素材やレシートを開く前に拒否する。SDK 1.1.1のPython配布版で試聴と復旧の回帰試験29件が成功した。正式公開後に重複したCIアーカイブ3点を削除し、約58 MBを確保した。

SDK 1.1.2候補とは別に、必須素材を復旧したOSTFPの編集範囲を検査できるようにした。TypeScriptとPythonの共通素材で、原本の同一性、欠落とハッシュ不一致の拒否、素材を照合した後も残るパッケージと依存文書のレビューを比較した。

REAPERとTransitの保存・再読込時の収録に対し、必須プリセットの復旧で得た代替WAVを照合した。対象区間は48 kHzのフレーム12000から42000までで、WAVのハッシュとレンダーの元データが両方で一致した。プリセットの欠落・内容不一致、古いOSTFP・レシートの指定は位置付き診断で拒否した。今回は保存済みの実ホスト収録を再利用した。

SDK 1.1.2を正式公開した。3 OSの配布CI全28件が成功したコミットをタグに固定し、公開された5点を再取得してサイズとSHA-256を照合した。規格はOSTF 6.0.0。次の編集範囲検査は別ブランチで記録した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.2) · [公開証跡](../../../releases/receipts/SDK-1.1.2.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49505370261)

JavaScriptとPythonの参照ホストで、利用者が指定した必須プリセットとWAVを検証し、同じOSTFPを再判定できるようにした。原本のハッシュは素材を開く前に照合する。共通素材で欠落、内容不一致、復旧、素材指定の取り消し、古い原本指定、開けないローカルファイルを検証した。復旧後も試聴、編集、レンダー、リアルタイム処理は個別の検査を必要とする。公開済みSDK 1.1.0のnpmとwheelでも再現し、SDK 1.0の呼び出し形式とネイティブDSP事前検査の9件を確認した。次はネイティブ参照ホストの素材判定を同じ受入素材で照合する。 [復旧手順](SDK_ADOPTION.md#reassess-the-same-ostfp-after-locating-required-files)

既存のWindows x64向けPackage C ABI参照ホストでも、同じOSTFPの素材判定5件、任意素材と重複指定の対照、原本のハッシュを照合した。配布CIが指摘したAPI参照ページの生成差分を修正し、次の候補で再検証する。

素材の復旧手順をSDK 1.1.1のパッチ候補にまとめた。OSTF 6.0.0を使用し、公開済みSDK 1.0の安定操作を継承する。配布検証は候補コミットに対して行い、正式公開は別途承認を受ける。 [リリースノート](releases/SDK-1.1.1.md)

SDK 1.1.1を正式公開した。3 OSの配布CI全28件が成功したコミットをタグに固定し、公開された5点を再取得してサイズとSHA-256を照合した。規格はOSTF 6.0.0。次のマイルストーンは別ブランチの代替音声の引き継ぎ。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.1) · [公開証跡](../../../releases/receipts/SDK-1.1.1.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49496462261)

SDK 1.1.0を途中版の正式公開候補として準備する。規格の参照版はOSTF 6.0.0、公開互換性の基準はSDK 1.0.0。今回の検証済み範囲を候補に含め、各OSの配布検証とハッシュ照合後に正式公開する。

SDK 1.1.0を正式公開した。採用した規格はOSTF 6.0.0。Windows・macOS・Linuxの配布CIを通過した 55fd568e7f1d をタグに固定し、公開された5ファイルを再取得してサイズとSHA-256を照合した。MIDI 2.0の独立DAWでの保存・再読込、AU実ホストの適合範囲、リアルタイム安全性の追加検証は次期作業に残る。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.0) · [公開証跡](../../../releases/receipts/SDK-1.1.0.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49470716425)

前候補 `5415c1543f20` のCIでは、Toolsの両参照ホストにおける同一ケースの照合が成功した。WindowsのDSP WAV検証は成果物をアップロードした後、8分の制限でキャンセルされたため、ジョブの上限を15分に調整した。SDK安定性ゲートが検出した6件のAPI署名差分について、追加引数や検査結果の変更を確認し、正確なダイジェストと互換性の根拠を `sdk/SCOPE.json` に記録した。ゲートの単体試験は5件成功。次はこの変更を含むコミットで配布CIを実行する。

WindowsのCLAP参照実装に、観測スレッドから待機チェーンを照会するオプションを追加した。Transitではミューテックス待ちの校正に成功し、48 kHzの201コールバックと96,000ステレオフレームを照合した。コールバックに対応付けられた待機サンプルは0件で、待機の有無は未判定。REAPERの試行では有効な収録を取得できなかった。

長時間サイドチェインの実測を、開くOSTFPの保存グラフに結び付ける受信前判定をPythonとJavaScriptに追加した。標準・厳格の両条件、旧方式、グラフIDの不一致、DSP文書の欠落、圧縮比の変更の6ケースで全JSON結果が一致した。圧縮比の変更ではDSP文書内の位置を返し、読み取りは可能な状態を維持した。

保存したPortable DSP圧縮グラフを、2つの独立DAWで実測済みの検出入力と照合した。Windows x64・48 kHzで各96,000ステレオフレームが、保存グラフとC ABIの両方で実測PCMに完全一致した。C ABIは488回と950回の実測処理分割を連続再生した。移設先でも再現し、DSP文書がない対照は拒否した。元の実測における厳格な活動条件は引き続き一方のホストで未達。

MIDI 2.0の保存・再読込収録をSDK受入マトリクスに追加した。参照ホストの実測記録を使う移設対照で、保存Clip File、順序付きUMP、8,000ステレオフレームのPCMが移設前後で一致した。再読込PCMの1バイト改変を位置付きで拒否し、別途指定したバイナリの照合も確認した。独立DAWでの配信成功は引き続き未確認。

MIDI 2.0の実機受入例に、保存プロジェクト、ホスト実行ファイル、CLAPバイナリと再読込前後の収録を同じレシートで照合するオプションを追加した。19件の回帰試験で差し替えとセッションの重複を拒否した。既存の参照ホストの配信成功と独立DAWの未配信も再現した。独立DAWでの保存・再読込をまたぐ配信成功は引き続き未確認。

SDKで同じOSTFPから入力を再構築し、保存済みPortable DSPグラフをREAPER 7.86のCLAPサイドチェインと比較した。Windows x64・48 kHzの3,000ステレオフレームは、接続時、切断時、Undo後、再読込後の各段階で完全一致した。対象は端末出力前の音声。途中版は検証済みの保存状態と素材の引き継ぎを候補とし、確定コミットに対する3 OSの配布試験を公開判定に残す。

保存したPortable DSPグラフで、DAWprojectに渡すサイドチェインの検出入力ありと無音の波形を計算できるようにした。既存のTransit取り込みと完全に同じDAWprojectを生成し、取り込み直後、動作中、検出解除、Undo、再読込の5記録がすべて保存グラフの波形と一致した。コンプレッサー比率の不一致は書き出し前にフィールド位置を返して拒否した。

TransitとREAPERで96,000フレームを新たに実測した。両ホストで検出入力とPCMが許容差内に収まり、観測したコールバックは期限内だった。今回の厳格な活動条件はTransitのプロセス活動の記録により拒否され、受信側のPythonとJavaScriptは最初のコールバック位置とカウンター値まで一致した。

保存グラフの起動前判定に、CLAPの端末観測を照合する入口を追加した。Windows x64の無音出力で48 kHz・480フレームを各300ブロック測定した。両経路で観測範囲内のヒープ確保とI/Oはゼロだった。CLAPは全ブロックが期限内で、C ABIは1ブロックが期限を超えた。別のCLAPモジュールを指定した観測記録は拒否した。

起動前判定で、読めないOSTFPまたは未対応のDSPグラフをライブラリ読み込み前に拒否するようにした。同一のC ABI 1バイナリに結び付いた端末記録では48 kHzがレート保持条件を満たし、96 kHzは端末の48 kHzへの変換で拒否された。独立2ホストの96,000フレームの音声比較は再現したが、コールバック中の活動を許さない条件は記録に基づいて拒否された。

検出入力の係数と幅を真偽値で指定する2ケースを、PythonとTypeScriptの両方で拒否した。Windows x64のC ABI 1を読み込む起動前判定で、正常な保存構成は一致し、異常な構成は元のノード順の詳細位置を返してエンドポイントの確認を省略した。

Portable DSPのオフラインレンダーで、不正な入力IDやノード、接続端点の位置を返すようにした。保存文書内の2番目のグラフを使った追加8件でTypeScriptとPythonのJSON Pointerが一致した。全43ケースで以前のローカル配布物とコード・メッセージ・正常時のPCMが一致した。

独立DAWのネイティブ保存・再読込の証拠を、同じスコアに基づく受信試験に結び付けた。MultitrackStudio Lite 11.4.2の2つの書き出しの演奏内容は一致したが、元のUMPに対してグループ、音高属性、イベント時刻の差があり、厳格モードは拒否した。埋め込みClip Fileの不一致には、メンバーパスとパケット位置を返す。

参照CLAPホストでMIDI 2.0の処理を実行し、ブロック分割と再読込の前後でPCMが完全一致した。同じスコアのREAPER保存記録を再検証し、MPEのノートとPCMが再読込前後で一致した。MIDI 2.0の対照記録では機能の未宣言とUMPの未配信を検出した。対象だけを変更したUMPの対照にはパケット位置とフレームをJSONで返した。

同じOSTFPを開き直し、MPEをFluidSynth 2.6.3、MIDI 2.0を参照受信器に渡した。Windows x64・48 kHzで両経路のPCMがそれぞれ再読込前後で完全一致した。MPEでは対象外の声部が完全一致し、MIDI 2.0では誤ったNote Indexを検出した。

同音高の2ノートが重なる同じスコアで、MIDI 1.0、MPE、MIDI 2.0の書き出し前判定を比較する参照例を追加した。インストール済みPython SDKで3.11.0と3.13.9のJSONが一致した。発音や実ポートへの配信は今回の判定範囲外。

受入ZIPを別の場所に展開し、同梱のwheelで同じMIDI診断を再現した。展開先で目録の822ファイルを照合した。

Windowsのローカル開発ツリーで、npmとwheelの総合配布検証が完了した。公開用に配置した18スキーマと規格本文の再生成、パッケージのSHA-256照合を確認した。正式版の判定には、公開候補として確定したコミットでWindows、Ubuntu、macOSの配布試験をそろえる。

複数トラックのネイティブ復元に失敗した場合、トラックごとに検証済みの代替WAVへ切り替えられるようにした。2種類の保存状態をCLAP参照ホストから非互換の対照プラグインに渡し、両方の拒否を確認した。SDK 1.0.0で両方のWAVをバイト単位で再現し、片方だけ拒否した場合は残りのネイティブ経路を選んだ。拒否記録の重複と別トラックの状態の差し替えは該当レシートの位置を返し、元のOSTFPと既存の出力を保持した。移設した受入ZIPから同じ出力を再現した。

試聴音声の不一致と保存状態の復元拒否を同じ2トラックの案件で照合した。前者の記録を引き継ぐ際は、元のアーカイブとレシート、プリセット、承認済みWAV、ノート、時間軸を確認した。REAPERとTransitで各DAWの形式に保存し、別プロセスで再読込した。48 kHz・PCM24の書き出し4件がレビュー済みの合計10,240ステレオフレームと完全一致した。26ファイルの受入ZIPを移設して結果を再現し、ハッシュを付け直したメディア参照、PCM、元の試聴レシートの改変を拒否した。

同じ混合ケースをREAPERのマスター直結経路で再生した。保存済み状態が現在の世代と経路に合い、切り替え境界に間に合った場合だけ、リードをネイティブ音源へ切り替えた。別プロセスで再読込しても同じ結果となった。遅延、未準備、旧世代、別経路の4対照ではリードの代替WAVを維持した。もう一方の代替WAVは全ケースで継続し、48 kHzで各30,720ステレオフレームを照合した。代替のみの区間は完全一致し、ネイティブに切り替えた区間の最大差はPCM24の1コードだった。73ファイルのZIPを移設して結果を再現した。

同じ混合ケースをTransit 0.7.6でも検証した。Windows x64のヌル音声バックエンドで48 kHz・512フレームのコールバックを使い、6ケースで各36,864ステレオフレームを照合した。遅延、未準備、旧世代、別経路では両方の代替WAVが完全一致した。初回と準備済みセッションの再読込後はネイティブ音源が1フレーム早く鳴り、未補正の最大差はPCM24の19,019コードだった。実測した時差を比較時に反映すると、リードとマスターの最大差は1コードで、もう一方のWAVの時刻は一致した。69ファイルのZIPを移設し、再検証した。サンプル単位で時刻が一致する切り替えと実機出力は未確認。

TransitのCLAP音源に届くMIDIイベントを、初回・再読込・遅延の3ケースで計測した。スコアの発音・消音はフレーム25,576・28,651で、音源への到着は3ケースとも25,575・28,650だった。差はセレクターに入る前に生じ、代替WAVを維持した対照でも音源の出力自体は同一だった。48ファイルのZIPを移設し、発音位置だけを1フレーム変えた記録の拒否も確認した。

サンプル単位の一致を求めるホスト向けに、復元の参照判定へ時刻を検証するオプションを追加した。同じ経路・保存状態・世代の証拠が境界までにそろわない場合は代替WAVを維持する。時刻が違う場合は最初の不一致の位置、期待フレーム、観測フレームを返す。Transitでは音源状態が一致していても時刻の証拠が間に合わない条件で、診断 source-timing-unavailable と、両方の代替WAVの完全一致を確認した。次は別のサンプルレートとブロックサイズで時刻を比較し、時刻が一致するネイティブ経路を実ホストで確認する。

WASAPIの実デバイスでも同じ時刻判定を確認した。128フレームを要求したが、実測のコールバックは480フレームだった。48 kHzのステレオ36,864フレームで両方の代替WAVが完全一致し、音源への発音・消音イベントは512フレームのヌル音声バックエンドと同じく1フレーム早かった。測定点はホストのコールバックで、出力端子の時刻は未計測。

44.1 kHzではデバイスとプロジェクトの両方にレートを設定し、実測441フレームのWASAPIコールバックを確認した。クリップ先頭から発音・消音までのスコア上の時間を換算した期待フレームは25,495・28,320で、初回も別プロセスでの再読込後も一致した。切り替え境界の前に時刻の証拠を取得できる条件ではなかったため、両方の代替WAVを維持した。セレクターとマスターの各PCMは再読込前後でビット一致し、33ファイルのZIPを移設して再現した。レートの改変と発音位置の1フレームの改変を拒否した。

44.1 kHzのTransitで事前試聴の時刻を利用し、初回と別プロセスでの再読込後の両方で、境界前にネイティブ音源への切り替えを確定した。参照アダプターは、保存先に由来するタイトルを除いて事前試聴と現在のプロジェクトが一致することを確認し、観測済みの発音・消音フレームを現在の経路に結び付ける。各36,864ステレオフレームを照合し、切り替え後はセレクターと音源の直接出力がビット一致した。もう一方の音声経路の最大差はPCM24換算で0.0625コードだった。音源・セレクター・マスターのPCMは再読込後もそれぞれビット一致し、66ファイルのZIPを移設して再現した。時刻証拠の世代、事前試聴のテンポ、代替WAVをそれぞれ改変した記録は拒否した。出力端子の時刻は未計測。

ネイティブ音源への切り替え前後の2区間を、WASAPIのプロセスループバックで照合した。準備通知後に再生し、44.1 kHzと48 kHzを別々に収録した。初回・再読込後の計4録音で、各録音内の2区間の時刻オフセットが一致した。最大振幅差は44.1 kHzで0.000424、48 kHzでは線形レート変換した参照との比較で0.003155だった。WASAPIが不連続を報告しなかった並行収録でも、区間間隔が変わった記録を検証器が拒否した。109ファイルのZIPを移設して結果を再現した。測定範囲はプロセスループバックで、物理出力の時刻は未計測。

同じ厳密時刻の条件を48 kHzのREAPERで確認した。事前試聴と本番のCLAP入力では発音・消音がフレーム25,576・28,651で一致した。有効な時刻証拠を使うと、初回・別プロセスでの再読込後ともフレーム24,576でネイティブ音源を選択した。発音を1フレームずらした証拠と証拠なしの対照では、両方の代替WAVが完全一致した。全ケースで各30,720ステレオフレームを照合し、54ファイルのZIPを移設して結果を再現した。時刻と試聴プロジェクトの改変を拒否した。測定範囲は音源とホストのコールバック。

REAPERのマスター測定用エフェクトは既定で出力を消音するため、実出力を調べる収録だけ通過モードを明示した。48 kHzのWASAPIで、初回と別プロセスでの再読込後の両方について、3つの再生区間とその間の無音を含む24,289ステレオフレームを照合した。プロセス単独の収録はホストとビット一致し、分離した出力デバイスの収録はWindowsの実測音量を適用すると最大絶対差8.36×10⁻¹⁰で、デバイス時計も連続していた。71ファイルのZIPの移設後に結果を再現し、無音区間のPCM改変を両方の収録で拒否した。測定範囲はデジタル出力で、物理端子は未計測。

凍結トラックの元ZIP4点から、REAPERの時刻条件、REAPERのWASAPI出力、Transitのプロセスループバックの各結果をSDK 1.0.0で一括再検証できるようにした。受入プロファイルでアーカイブのSHA-256とサイズ、記録時のホスト・アダプター・測定範囲を固定した。収録ZIPは一つずつ一時展開し、終了時に削除する。Windows x64で照合が通り、ZIPの取り違えと同サイズの1バイト改変を拒否した。収録元のローカルパスを含む可能性があるため、この原本はローカルの検証資料として扱う。

外部の開発者が再検証できるよう、保存済みの22プロジェクトを相対メディアパスへ変換し、RPPの収録機固有の書き出し先を除いた。相対位置にWAVを配置し、OSTFPとPCMの原本は維持した。移設前後のプロジェクトとスイートのSHA-256を記録し、時刻・音声・切り替えの3検証結果が一致することを確認した。56ファイルのZIPを独立したディレクトリーに展開し、インストール済みSDK 1.0.0でDAWを起動せずに再検証した。RPP、Transit、内包OSTFPのテキストに絶対パスを注入した対照も拒否した。

読み取り、未知データの保持、編集、オフラインレンダーを同じオファーに要求する受入例を追加した。読み取り専用オファーを選べる場合と、保持・編集を別のオファーに求める場合を確認した。範囲を限定した48 kHzステレオのレンダーは追加確認が必要となり、44.1 kHzモノラルはレートとチャンネル数の両方の位置を返して拒否した。チェックアウトとインストール済みSDK 1.0.0のPython・JavaScriptで4件の結果が一致した。仕様や公開APIの変更はない。

インストール済みのWindows C ABI DLLで、ゲイン・バイクワッド・ディレイの直列処理を確認した。48と96 kHzの各4・7フレーム分割でステレオ17フレームが参照PCMと一致した。計16回の処理区間で共有Debug CRTの確保・解放とプロセスI/Oの増分は0件だった。同期読み取りとヒープ操作の検出対照も確認した。

同じWindows C ABIの直列処理を別スレッドから観測した。各回48 kHz・128フレームで32,768ブロックを処理し、反復5回の観測115点で待機や不明状態は検出されなかった。既知のミューテックス待機と所有者は全回で検出し、処理区間に待機を挿入した対照は拒否した。観測点の間に起きる短い待機、Windowsの観測APIが扱わない待機、実DAWでの締切は未検証。

Windowsの待機チェーン試験を受入ZIPに同梱できるようにした。元ログと使用DLLのハッシュを照合してから、端末固有のパスを除いた観測行を保存する。オフラインで反復5回と待機を入れた対照を再計算でき、ログ、サンプルレート、反復回数、対照の待機件数を変えた4件を拒否した。

WASAPIの実機記録から、DSP処理時間と送出時の推定キュー余裕を別々に再計算できるようにした。48 kHzの出力に対してクライアントを44.1・48・96 kHzに設定し、各300ブロックを採取した。計900ブロックでDSPの予算超過、空キュー、推定キュー余裕の超過はなかった。無音として送出したため、実際の音切れはこの試験の対象外。

Windows x64の48 kHz WASAPIで音声を送出し、通常と送出遅延の対照を各250ブロック採取した。通常はループバックのステレオ96,000フレームと前後のガードが完全に一致し、DSP超過とキュー警告は0件だった。対照ではブロック80でキューが空になり、DSP超過が0件でも、想定したパルスの位置で両チャンネルがゼロになった。パケット時刻から推定したその位置は送出停止区間内だった。レポートをPCMのハッシュとともに再検証できる。次は移設可能な受入素材にまとめる。物理出力は未計測。

通常と送出遅延のWASAPI記録を受入ZIPに同梱した。別のディレクトリーに展開し、実行ファイルを起動せずに両方の照合結果を再現した。通常と対照を逆の順序で梱包する要求は、ZIPを書き出す前に拒否した。

モノラルのサイドチェイン入力を持つコンプレッサーでも、48 kHzのWASAPI出力に対し、48 kHzと96 kHzのクライアントで各300ブロックの時間を照合した。両方でDSP超過、空キュー、推定キュー余裕の超過は0件だった。PCMは無音送出前に照合した。次はサイドチェインを反映したステレオPCMをループバックで採取する。

48 kHzのWASAPIでモノラルのサイドチェインを持つコンプレッサーを動かし、検出入力で減衰するパルスと元の振幅を保つパルスを含むステレオ96,000フレームが完全に一致した。送出遅延の対照ではブロック80でキューが空になり、相対フレーム33,120でパルスが欠落した。通常と対照は受入ZIPから再検証できる。計測範囲はプロセスループバックまで。

同じサイドチェイン試験を44.1 kHzのクライアントと48 kHzのミックスで実行すると、レート変換が有効になり、最初のパルスの振幅が完全一致の条件を満たさなかった。受入ZIPに不一致記録とFloat32収録を同梱し、別のディレクトリーから最初の差を再現した。差の位置を改変した報告書は拒否した。

44.1 kHzで2つのDAWが採取したCLAPコールバックに対し、C ABIに各ホストと同じブロック境界を与えて出力を直接照合した。いずれもステレオ8,191フレームがビット単位で一致した。左右の入れ替えはフレーム0、検出入力の切断と1フレームの遅延はフレーム1,025で検出した。比較は受入ZIPとローカルのC ABIライブラリーで再現できる。

WindowsのVST3参照ホストで、48 kHzのモノラルと44.1 kHzのステレオを別プロセスで再読込した。元のOSTFPと検出入力のゲインを編集したOSTFPの計4件で、有効な主入力と補助入力、主出力、処理後の状態バイト、720フレームのPCMが再読込前後で一致した。ステレオの実測では、左右の入れ替え、検出入力の切断、1フレームの遅延をいずれも検出した。保存した証拠の補助入力幅、状態バイト、プロセスIDを改変した3件は再検証時に拒否した。

独立したVST3対応DAWに44.1 kHzのステレオ主入力、モノラル検出入力、保存状態を取り込んだ。検出入力のプリフェーダー接続を切断し、Undoで復元して保存済みプロジェクトを別プロセスで開いた。有効・Undo・再読込の720フレームは参照ホストの実測PCMと左右とも完全に一致した。切断時は出力が変化し、保存したコンポーネントとコントローラーの状態は4件とも元のバイト列を保持した。受入証拠の再検証では、プロセスID、タップ位置、モジュール、コントローラー状態の改変をそれぞれ拒否した。

同じOSTFPを2つの独立したVST3対応DAWで検証した。一方はモノラルの補助入力を使い、もう一方はステレオ幅の補助入力を要求した。後者の試験用モジュールでは補助入力の2番目を未接続とし、そこに信号が入った場合は処理を拒否した。44.1 kHzの有効・切断・Undo・別プロセスでの再読込の4段階で、両ホストのステレオ720フレームがバイト単位で一致した。各ホストが使ったモジュールの識別情報とバス交渉記録を保持し、異なるモジュールを同一バイナリーとして比較する要求を拒否した。

同一のVST3モジュールで2つのDAWの補助入力を収録した。一方は720フレーム中360フレームでモノラル検出信号を2番目にも複製し、もう一方は2番目を全区間で無音にした。無音または同一信号だけを受け入れる試験用ビルドで、両ホストの有効・切断・Undo・別プロセスでの再読込の4段階がそれぞれ720ステレオフレームでバイト単位に一致した。独立した補助入力信号と、ハッシュを更新した改変済み入力収録は拒否した。

入力収録を無効にしたWindows x64の参照ホスト試験も実施した。44.1 kHzは32,765フレームを各配線258回、48 kHzは131,069フレームを各配線1,033回のコールバックに分割した。無音と複製の両配線でモノラル検出時のPCMにバイト一致し、処理中のDebug CRTの確保・解放とプロセスI/Oのカウンター増加はいずれも0だった。校正では両レートで確保・解放・同期読み込みを各1回検出した。CTestは7件、受入リプレイのPythonテストは11件通過した。ブロッキング待機、実DAWでの処理期限、物理出力は未検証。

共通VST3バイナリーを使い、Windows x64で2つのDAWのソフトウェア連続再生を44.1 kHzで測定した。REAPERはフレーム4,096から112回、Transitは先頭から70回の処理を照合した。共通の28,669フレームで左出力のPCMが参照とバイト一致した。処理本体の最長時間はそれぞれ3.3と10.0マイクロ秒で、ブロックの再生時間を超えた処理は0件だった。受入ZIPを別フォルダーへ展開して結果を再現し、検出入力、再生位置、入出力のブロック境界を個別に改変した対照例3件を拒否した。

左右出力を同じコールバック境界で採取できるようにした。48 kHzのデバイス再生では、REAPERとTransitで先頭から32,765フレームの左右PCMが参照にバイト一致した。処理本体の最長時間はREAPERが4.4マイクロ秒、Transitが3.7マイクロ秒だった。44.1 kHzのソフトウェア再生でも共通28,669フレームの左右が一致した。49ファイルの受入ZIPを別の場所で再検証し、右出力の改変・切り詰めとデバイス記録欠落を拒否した。今回の測定地点はプラグイン出力で、物理出力とDAW全体の処理期限は未検証。

48 kHzで同じ再生のVST3出力とWASAPIプロセスループバックを照合した。Transitでは32,765フレームの左右のサンプル値が一致し、右のバイト差はゼロの符号だけだった。REAPERではマスター出力の左右のサンプル値がVST3出力に一致したが、ループバックは先行の測定で信号範囲が928フレーム短く、マスターも収録した再測定では先頭512フレームの線形ゲインに一致した。どちらも照合区間にパケット異常フラグはなかった。45ファイルのZIPを別の場所へ展開して照合結果を再現し、厳格な照合ではREAPERを不合格とした。プロセスIDと収録準備時刻の改変も拒否した。

[記録一覧](PROGRESS.md) · 1601–1700

## 独立C++アプリでサイン波の単音音源を使う

developのcf3010cbから、Portable DSPにノートイベントで発音する単音の `SineVoice` を加えた。Windows Clang 23.1.6でライブラリCTest 11件、インストール済みライブラリの独立アプリCTest 5件が通過。左右8サンプルは 0、0.5、0、−1、0、0.5、0、0 で一致した。分割処理、発音中の周波数変更、前のノートオフの無視、リセット、不正イベント時の状態保持を確認した。 [4言語の音源APIと実行例](../sdk/portable-dsp/README.md#standalone-sine-voice)

この工程はC++のインターリーブ出力。次は同じ音源をチャンネル別バッファーに直接書き出せるようにし、CLAPインストラメントの入力になる発音イベントを検証する。正式リリースは保留。

## Melody・Bass・Rhythmを一つのフレーズに反映する

developの37097efaから、同じCoreと同じ小節に結び付く3つの候補を一括で生成・照合するPhrase APIを加えた。実行例はリード4音、ベース3音、ドラム12打を別々のクリップに追加し、両SDKの出力2,891バイトは完全一致した。Core Validatorの診断は0件。外部Providerの実行中に呼び出し側が入力を変えた場合も、処理は取り込んだ元データで続く。古い入力、改変パート、重複トラックとID、異なる小節、容量超過は適用全体で拒否した。Windowsの全SDK試験はJavaScript 110件、Python 97件が通過。 [4言語のPhrase APIと実行例](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

Phraseは単体Coreの3クリップを対象にする。次は独立Portable DSPで、指定フレームの発音と消音を処理する単音の楽器用プリミティブを実装する。正式リリースは保留。

## 同じ小節に3パートを配置できることを確認する

developの6d3a4271から、Melody・Bass・Rhythmを同じ元Coreと4/4の小節に結び付けるPhraseの設計を4言語で記録した。既存APIから作った3候補を選択クリップに組み合わせた作例では、両SDKがリード4音、ベース3音、ドラム12打をSource Tick 1920から読み取った。入力と2,891バイトの作例はCore Validatorの診断0件。クリップ内の最初のTickは240・480・480で、曲全体での開始位置は一致する。 [3パートの位置と入力](../../../MUSIC_GENERATION_ENGINE.ja.md#first-phrase-generator)

次は、パートごとの候補を同じ元バイトに対して再検証し、すべて有効なときだけ一つのCoreを返すPhrase APIを実装する。独立Portable DSPは別工程で継続する。正式リリースは保留。

## 選んだドラムキットでオフラインのビートを生成する

developのf84687cbから、TypeScript／JavaScriptとPythonに、選択したドラムキットのSound Slotで1小節を生成・適用するAPIを追加した。例はキック・スネア・ハイハットの12イベントを持ち、両SDKの出力は1,919バイトで完全一致。Core Validatorは診断0件。別Providerによる順序の正規化、同一スロットの二重発音、対象キット外の音、同じキットIDの重複、整数Tickで表せないグリッド、保護範囲、改変候補と古い元スコアを検証した。Windowsの全SDK試験はJavaScript 108件、Python 95件が通過。 [4言語のAPIと実行例](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

この操作は単体Coreの固定4/4と、明示した3つのSound Slotを対象にする。次は既存のMelody・Bass・Rhythmを同じ小節で照合し、一つのPhraseとして適用する範囲を確認する。正式リリースは保留。

## Rhythm Generator用のキットとノートの形を確認する

developのb5e3a2bcから、明示したドラムキットと3つのSound Slotを使う4/4リズムの設計を4言語で記録した。PPQ 480の手作業の例で、キック2回、スネア2回、ハイハット8回を両SDKが同じ位置とIDで読み取った。キックやスネアとハイハットの同時発音も保持した。Core Validatorは空の入力と作例の両方を診断0件で読み込んだ。 [音の配置図と入力スコア](../../../MUSIC_GENERATION_ENGINE.ja.md#first-rhythm-generator)

次は、キット外のスロット・重複ヒット・選択範囲を検証するオフラインProviderと適用APIを両SDKに実装する。正式リリースは保留。

## 独立CLAPリミッターからホストへ先読み遅延を返す

developのc41d789eから、インストール済みPortable DSPだけを使うステレオCLAPリミッターを任意のCLAPビルドに加えた。Windows Clang 23.1.6とCLAP 1.2.7でCTest 4件が通過。48 kHzの48フレームと44.1 kHzの45フレームは、通知・遅延取得・実際の出力で一致した。同じ遅延での再有効化、失敗フレームからの再試行、リセットとインプレース処理も確認した。clap-validator 0.4.1のリミッター結果は18件通過、26件スキップ、失敗・警告は0件。 [4言語の遅延通知と実装](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

制作で使うDAWの遅延補正とリアルタイム性能は未検証。次はCoreの明示的なドラムキットと空のクリップを使うRhythm Generatorの最小範囲を検証する。正式リリースは保留。

## 選んだクリップにオフラインでベースを生成する

developの5349dd4aから、TypeScript／JavaScriptとPythonで、指定クリップにベースを提案・適用するAPIを実装した。PPQ 480の例では二分音符1つと四分音符2つを生成する。両SDKの出力1,332バイトは一致し、Core Validatorの診断は0件。手持ちのProvider、減三和音の第5音、既存の演奏・保護範囲との重なり、古い元スコア、改変した候補の拒否を確認した。Windowsの全SDK試験はJavaScript 106件、Python 93件が通過した。 [4言語のAPIと実行例](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

このベース生成が扱うのは単体Coreの固定4/4の1小節。次はPortable DSPの先読みフレーム数を独立CLAPアダプターからホストに通知する設計と検証を進める。正式リリースは保留。

## オフラインベース生成の最初のスコア構造を確認する

developのaa771dd2から、既存のベース用クリップにルート・第5音・ルートの3音を置く設計を4言語で記録した。PPQ 480の手作業の例を両SDKで読み直し、音高36・43・36と、Source Tickの範囲1920〜2880、2880〜3360、3360〜3840が一致した。クリップに保存する開始位置は240・1200・1680。既存のリードトラックのデータを保持し、Core Validatorは入力と出力を診断0件で読み込んだ。 [設計と入力スコア](../../../MUSIC_GENERATION_ENGINE.ja.md#first-bass-generator)

次は既存のクリップ選択と検証を使い、同じパターンを両SDKのProviderから生成・適用する。Portable DSPは独立したプラグインでの遅延通知を別工程で検証する。正式リリースは保留。

## ローカルMCPから先読みしたWAVを出力する

developのc9d7c7f8から、既存のローカルPCM16サーバーに先読み用の操作を追加した。Windowsで現在のDLLと旧DLL2種を使って、利用できる操作の一覧を確認した。先読み2フレームのMCP呼び出しと直接CLIは、ブロック長を変えても結果のJSONとWAVの全バイトが一致した。容量不足、無効な先読み、既存ファイルへの上書きを拒否した。 [4言語のMCP引数と応答](../sdk/portable-dsp/README.md#limit-wav-lookahead-over-mcp)

プラグインホストへの遅延通知とリアルタイム性能は未検証。4言語のガイドは今回の機能を掲載済み。カタログからの再生成には未登録の翻訳がある。次のMusic Generation工程では、独立したベーストラックに4/4の1小節を置く仕様を既存Coreで検証する。正式リリースは保留。

## PCM16 WAVの先読み遅延を補正する

developのcb1903e8から、独立WAVコマンドに先読みの指定を加えた。処理冒頭の無音を取り除き、入力終了後の音をファイル末尾に収める。Windowsで対象試験7件と共通WAV入出力の既存試験20件が通過。ステレオ試験は1・2・3・5フレームの分割で同じWAVになった。空入力と入力が遅延より短い場合も元の長さを保持し、途中で切れたWAV、容量不足、既存の出力先を拒否した。 [4言語のWAVコマンドと出力例](../sdk/portable-dsp/README.md#limit-wav-lookahead)

次は任意のローカルMCPに先読み用の操作を追加し、CLIとの出力一致と旧ライブラリでの表示を確認する。正式リリースは保留。

## 既存OSTFPにメロディーを反映する

developの66a97869から、TypeScript／JavaScriptとPythonで、選択クリップのメロディー候補をミキサー経路と添付ファイルのあるOSTFPへ反映できるようにした。両SDKの出力は3,931バイトで完全一致し、ValidatorのOSTFP 2.0モードは診断0件。対象クリップ以外のスコアを保持し、ProductionとManifestの参照を更新して、添付テキストとミキサー経路を保った。古いOSTFP、古い元スコア、Audio Modelのあるプロジェクトを拒否することも確認した。Windowsの全SDK試験はJavaScript 104件、Python 91件が通過した。 [API・実行例・OSTFPサンプル](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

実装はミキサー経路だけのProductionに対応する。Expression、DSP、制作音声、プラグイン状態の再評価と外部AIへの接続は未検証。次は独立Portable DSPのPCM16 WAVに、先読み遅延を補正した出力を加える。正式リリースは保留。

## 独立したPythonアプリから先読みリミッターを使う

developの310b18e6から、インストール済みのCライブラリをPython標準のctypesで呼ぶ先読みの実行例を加えた。Windowsの対象試験7件はすべて通過。実行例では遅延・排出とも2フレームで、C++の出力と一致した。旧DLLでは従来のゼロ先読みを使用でき、先読みのシンボルがなければその理由を明示する。既存コンプレッサーは4件通過し、コンプレッサー以前のDLLを使う任意試験は未実施。 [4言語の説明とPythonの実行例](../sdk/portable-dsp/README.md#python-limiter-lookahead)

PCM16 WAVの先読みには冒頭の遅延の除去と末尾の排出を組み込む必要がある。次のMusic Generation工程では、既存OSTFPにメロディーを反映する際の参照と補助文書を確認する。正式リリースは保留。

## 独立したCアプリから先読みリミッターを使う

developのe1a5fd5eから、C ABI 1に先読み設定での作成、遅延取得、残りの音の排出を加えた。Windows Clang 23.1.6でライブラリのCTest 10件と、インストール済みライブラリだけを使うCのCTest 1件が通過。先読み2フレームと分割排出、失敗時のバッファ保持、リセット後の再処理を確認した。DLLの従来26シンボルを保持し、3つを追加した。 [4言語のC API説明](../sdk/portable-dsp/README.md#c-abi-limiter-lookahead)

PythonとWAVの利用例はゼロ先読みまで。プラグインホストでの遅延通知とリアルタイム性能は未検証。次はPythonの独立利用例に同じ契約を加え、Music Generationでは既存OSTFPにメロディーを適用する場合の参照更新を調べる。正式リリースは保留。

## 独立Portable DSPで先読みリミッターを使う

developの7a5bb6ceから、C++リミッターに明示的な遅延、準備時の履歴メモリ上限、入力終了後に残った音を取り出すAPIを加えた。Windows Clang 23.1.6でライブラリのCTest 10件とインストール済みライブラリの利用側CTest 4件が通過した。ステレオ実行例では遅延と排出が各2フレームで一致した。分割処理、短い入力、無効な入力からの再試行、既存のゼロ先読みも確認した。 [4言語の説明と実行例](../sdk/portable-dsp/README.md#standalone-limiter-lookahead)

プラグインホストでの遅延通知とリアルタイム性能は未検証。次はC ABIに先読みの作成・遅延取得・排出を追加し、インストール先だけを使うCの利用例で確認する。正式リリースは保留。

## 既存クリップに1小節のメロディーを作る

developの171369baから、TypeScript／JavaScriptとPythonに1小節分のメロディーを生成・照合するAPIを追加した。例は指定コードからMIDI 60・64・67・64を作り、クリップ内の位置へ書き込む。両SDKの出力Coreは1,401バイトで完全一致し、Validatorは診断0件。別のProvider、保護範囲、古い原本、音高の改変、別クリップの重なるノート、後方のトラック・クリップ、未指定ベロシティーの省略を確認した。WindowsのJavaScript 103件とPython 90件、最終修正後の対象試験は両言語で各8件が通過。 [4言語のAPIと実行例](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

この工程は単体Coreで検証した。次は独立Portable DSPで、プラグイン等から使う先読みリミッターの遅延と終了時の排出方法を確認する。正式リリースは保留。

## 既存クリップにメロディーを生成する設計を検証する

developの300f434aから、既存のメロディークリップへ一小節分のノートを追加する設計案を4言語で記録した。手作業のCore出力で、クリップ開始3360からの相対位置480・1440・2400・3360が、Source Tick 3840・4800・5760・6720として両SDKで読めることを確認した。Validatorは元と出力を診断0件で読み、伴奏トラックは保持された。SDKの生成APIは次の工程で実装する。正式リリースは保留。 [ファイルの配置と生成案](../../../MUSIC_GENERATION_ENGINE.ja.md#first-melody-generator) · [入力Core](../../../../examples/sdk/melody-clip.ostf)

## ローカルMCPでWAVの上限を指定する

developのcae7ab00から、独立WAVリミッターを任意のMCPサーバーから呼べるようにした。Windowsで1フレームずつ処理したMCPと3フレームずつの直接CLIの出力WAVが全バイトで一致した。−1 dBFSの上限、無効な設定と上書きの拒否、旧ライブラリ2種でツールが表示されないことを確認した。既存の圧縮・測定連携も通過。次は既存Coreのメロディー用クリップとノートの契約を調べ、オフライン生成の最小範囲を実例で検証する。正式リリースは保留。 [MCPの引数と結果](../sdk/portable-dsp/README.md#limit-wav-over-mcp)

## PCM16 WAVに書き出してもピーク上限を守る

developの54c5d2fcから、独立リミッターを使うPCM16 WAVコマンドを追加した。−1 dBFSの整数振幅は29,204までで、丸め後も上限を守る。WindowsでWAVリミッター4件と共通I/Oを使う既存WAV処理20件が通過。1・2・3・5フレームの分割で同じPCM、0 dBFSの両端値、−120 dBFSの無音、空WAV、途中で切れた入力と出力の上書き拒否を確認した。次はこの処理をローカルMCPの一覧に追加し、直接CLIと同じWAVになることを比較する。正式リリースは保留。 [WAVコマンドと設定](../sdk/portable-dsp/README.md#limit-peak-in-pcm16-wav)

## Pythonから独立リミッターを呼び出す

developの25f56fd8から、Pythonの標準ライブラリでインストール済みC ABIのリミッターを呼ぶ例を追加した。Windowsで4件が通過。ブロックを分けても出力が一致し、後半に無限大があるブロックはバッファーとゲインを保持した。リセット、閉じたハンドル、旧ABI 1の公開関数不足も照合した。既存コンプレッサー5件と4言語ガイドのPythonコードも通過。次はPCM16 WAVに適用し、整数化後も設定した上限を守ることを確認する。正式リリースは保留。 [Pythonコードとエラーの扱い](../sdk/portable-dsp/README.md#python-sample-peak-limiter)

## 独立リミッターをC ABIから使う

developのec5a2286から、独立リミッターを呼ぶ4関数をオプションのC ABIバージョン1に追加した。Windowsでネイティブ・Cの10件とインストール済みDLLを使うCプロジェクトの1件が通過。既存の22公開関数に新しい4関数が加わったこと、無効な設定で出力ポインターが保持されること、数値異常時に音声と減衰の状態が保たれることを照合した。4言語ガイドのCコードは0.5と−1を出力した。 [C ABIの実行例](../sdk/portable-dsp/README.md#c-abi-sample-peak-limiter)

02620d66のUbuntu独立DSPとWindows・macOS配布は通過した。Ubuntu配布は以前からの翻訳検証で停止。次はPythonのctypesでインストール済みC ABIを呼び、旧ライブラリの検出・ブロック分割・エラー時のバッファー保持を検証する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47459621676)

## 独立C++でサンプルピークを制限する

developの02620d66から、単体C++ライブラリにゼロ先読みのサンプルピークリミッターを追加した。左右共通のゲインが次のフレームに引き継がれ、交互配置とチャンネル別配置で出力が一致する。処理中のメモリー確保を避け、数値不正や重複出力バッファーで失敗したブロックは音声とゲインを保持した。Windows Clangでネイティブ・Cの10件とインストール済みライブラリを使う独立C++の3件が通過。次はC ABIに追加して外部言語から呼べるようにする。正式リリースは保留。 [設定とステレオ実行例](../sdk/portable-dsp/README.md#sample-peak-limiter)

## 自然短音階でオフライン和声を生成する

developのc6e65aa1から、TypeScript／JavaScriptとPythonの4小節和声生成で自然短音階を選べるようにした。Aマイナーで第5度の終わりを指定すると、Am・F・Bdim・Emになる。既存のKeyと時間範囲付きHarmony Scaleを照合して保持し、和声短音階のScaleと競合する候補は拒否した。Providerにもモードが渡る。既定の長調は変わらず、既存OSTFPを開く両言語の例、JavaScript全101件、Python全88件、4言語のAPI索引をWindowsで確認した。 [モードの指定と実行例](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

c6e65aa1のCIではUbuntuの独立DSPとWindows・macOSの配布が通過し、Ubuntu配布は以前からの翻訳検証で停止した。次はPortable DSPの独立C++ランタイムにサンプルピークリミッターのゼロ先読み処理を追加する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47458677510)

## 別のMCP接続で圧縮前後を測る

developの00d69f13から、外部クライアントで一方のローカルMCP接続にWAVの圧縮を依頼し、もう一方で元と出力の同一区間を測る実行例を追加した。Windowsで、左右の区間ピークとRMSをPCMから再計算し、短い最終区間と空のWAVも照合した。先頭2フレームの左はピーク1から0.5、RMSは約0.790569から0.401764になった。前回の検査プログラムの起動問題は、Windows用テスト実行ファイルの横に既存のLLVM-MinGWランタイム2本を揃えて解消した。次はCoreの既存minorキーで4小節の案を生成できる範囲を検証する。正式リリースは保留。 [計測例とグラフ](../sdk/portable-dsp/README.md#measure-wav-compression)

## オフライン和声の最後のコードを指定する

developの33e3e8f0から、TypeScript／JavaScriptとPythonの4小節和声生成に `ending` を追加した。Cメジャーで主和音に着地する進行はC・F・G・C、属和音で次へつなぐ進行はC・Am・Dm・G。明示した指定はProviderに渡り、外部Providerから返った案も最後の度数を照合する。再適用時も同じ指定を確認する。既存OSTFPを開く両言語の例で属和音の出力を確認し、4言語の使用ガイドとAPI索引を更新した。 [和声の例とAPI](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

33e3e8f0のGitHub CIでは、Windows・macOSの配布試験が通過し、修正済みの既存OSTFPテストを隔離配布物で確認した。Ubuntuの独立DSPジョブは2つのMCP接続を含めて通過し、配布ジョブは以前からの翻訳検証で停止した。次はローカルのコンプレッサーとWAV測定をつなぎ、同じ区間のピークとRMSを比較する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47457154798)

## ローカルMCPからPCM16 WAVを圧縮する

developの764124dfから、独立コンプレッサーをPCM16用のローカルMCPサーバーに追加した。Windowsで、対応ライブラリでのツール発見、旧ABI 1ライブラリでの非掲載、入力・出力スキーマ、既存ファイルと原本の保持を確認した。MCPは1フレーム、直接CLIは3フレームずつ処理し、出力WAVが全バイトで一致した。既存の別プロセスWAV検査サーバーはローカルWindowsで終了時にタイムアウトし、検査までつなぐ試験は保留。 [ローカルMCPの実行例](../sdk/portable-dsp/README.md#compress-wav-over-mcp)

764124dfのWindows配布CIで、ZIP内の元Coreと改行形式が異なるチェックアウト済みの単体Coreを試験が比べていた。JavaScriptとPythonの試験をZIP内の実バイト基準に修正した。a6285558のWindows・macOS配布とUbuntu単体の検証は通過。両コミットのUbuntu配布は既存の翻訳検証で停止した。次はオフライン和声で終止先の指定とProviderの候補検証を追加する。正式リリースは保留。 [764124dfのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47456105219) · [a6285558のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47454528539)

## 既存OSTFPに和声候補を適用する

developのa6285558から、TypeScript／JavaScriptとPythonで既存OSTFP 2.0への和声候補の適用を追加した。ZIPと中のCoreを別々に照合し、対応するProduction Sessionの参照とManifestのハッシュを更新する。サンプルで紐付いた添付素材のバイト、制作設定と素材の紐付けを保持した。同じCoreを含む別のZIPと、別のCoreで生成した候補をそれぞれ古い入力として拒否した。Audio Modelを持ち、読込には成功するプロジェクトは、別途レビューが必要なため適用を拒否した。 [4言語の図解とサンプル](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

WindowsでJavaScript全99件、Python全86件、両方の実行例を確認した。出力ZIPは両言語で3,138バイト、SHA-256は `a54de399bc5eb1603ea936c4c527345e3a9dac0d5c73c28793e36d564f5dcf7f`。Validatorの自動判別は入力2件と出力を診断0件で読んだ。ホストの保存・Undo、実AIとの通信は今回の検証範囲外。次は独立DSPのWAVコンプレッサーを任意のローカルツール経由で呼び、直接のCLIと同じPCMになるかを照合する。正式リリースは保留。

## 独立コンプレッサーでPCM16 WAVを書き出す

developのf667f708から、独立Pythonクライアントでモノラル・ステレオPCM16 WAVを加工し、新しいWAVに保存できるようにした。元のサンプルレートとフレーム数を保持してテールは0フレーム。左右共通ゲインとリリースを、1・2・4・10フレームのブロックで同じPCMになることまで検証した。WindowsではWAVコンプレッサー5件、Pythonコンプレッサー5件、既存WAV FIR5件が通過。切れた入力からの途中出力や既存の出力先の上書きを防ぎ、4言語ガイドと機械可読の設定記述子を追加した。 [WAVの図解とコマンド](../sdk/portable-dsp/README.md#compress-pcm16-wav)

次は和声候補を既存OSTFPへ反映する限定トランザクションを検証する。ScoreとProductionのpin更新、対象外メンバーの完全バイト保持、要レビューの付随文書の拒否を照合する。独立DSPではWAVコンプレッサーを外部ツールから呼ぶ経路を続ける。正式リリースは保留。

## 4小節の和声をオフラインで生成する

developのecc97555から、TypeScript／JavaScriptとPythonで、OSTF Core 6.0.0の指定範囲に4小節のコード候補を生成して照合するAPIを追加した。内蔵エンジンはCメジャーでC・F・G・Cを出し、差し替えたProviderは別のPPQでD♭・B♭m・Cdim・A♭の案を返す。両SDKで、元バイトを保持し、harmony.chordsだけを追加したCoreを生成して、新しいOSTFPから読み直した。保護区間、既存コードとの重なり、候補の改変、古い元バイト、ID衝突、未対応条件の拒否を照合した。WindowsでJavaScript全98件、Python全85件と両方の実行例が通過。4言語のAPI索引とOverviewを更新した。 [図解と実行例](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

両SDKが生成したCoreは完全バイトで一致し、SHA-256は `3dfb958ce664c7832a447626b9031731dcd5ea5f24fa4c00164f366700786b68`。Validatorも診断0件で開いた。直前のecc97555はWindows・macOS配布とUbuntu単体が通過し、Ubuntu配布は既存の翻訳検証で停止した。次は独立Portable DSPのPythonクライアントでPCM16 WAVを加工し、入出力とエラー時の原状保持を検証する。その後、既存OSTFPとその付随文書の参照を使って和声候補の適用を検証する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47451248208)

## Pythonから使う独立コンプレッサー

developのaa68a121から、インストール済みPortable DSPのCライブラリを標準ライブラリのctypesで呼ぶPython例を追加した。Windowsの5件で、左右共通ゲインとリリース、無効な設定・バッファ、数値異常での原状保持、使用後の解放、コンプレッサーを持たない旧ABI 1のDLLを確認した。実行例と4言語ガイドも確認した。 [Pythonガイド](../sdk/portable-dsp/README.md#python-compressor)

Music Generation Engineの方向性が承認されたため、最初は4小節の和声候補とCoreへの限定保存を検証する。Portable DSPは次にPythonクライアントでPCM16 WAVを加工する。正式リリースは保留。

## C ABIから使う独立コンプレッサー

developのfd77dc54から、外部アプリがFloat32を処理できるコンプレッサー用の4関数を既存ABIバージョン1に追加した。Windows Clangで独立ソースのネイティブ・C計9件と、インストール済みDLLを使う独立Cプロジェクトの1件が通過。設定のコピー、失敗時の出力先ポインターとバッファ・内部状態の保持、リセット、空ブロックを照合した。4言語ガイドのCコードをビルドして出力が2と−1であること、DLLの既存18シンボルと追加4シンボルを確認した。 [C ABIガイド](../sdk/portable-dsp/README.md#c-abi-compressor)

独立C++版の59016cf1はWindows・macOS配布とUbuntu単体が通過し、Ubuntu配布は既存の翻訳検証で停止した。次はPythonの標準ライブラリでC ABIを呼び、設定、バッファ、ハンドルの解放を検証する。Music Generation Engineは設計案を反映済みで、実装は承認待ち。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47449460316)

## オフライン生成と外部AIを共通化する設計提案

developの59016cf1を基準に、Coreの和声、Generative Music 1.2、Generation Exchange 1.1、AI接続、Analysis、ValidatorとConverterの実装範囲を調査した。4言語の設計資料とOverviewへの導線を追加した。手作業のCore 6.0コード案は両Validatorで診断0件を確認した。生成エンジン、和声差分、OSTFPへの採用、6.0用の外部交換は未実装。承認後は和声候補の範囲検証と最小オフライン生成を開始する。Portable DSPの次は独立コンプレッサーのC ABI。正式リリースは保留。 [Music Generation Engine設計案](../../../MUSIC_GENERATION_ENGINE.ja.md)

## 独立C++版のステレオコンプレッサー

developのd7de317fから、C++17のPortable DSP単体ライブラリでFloat32を処理するコンプレッサーを実装した。Windows Clangで単体コピーをビルドし、ネイティブと既存C ABIの計9件、インストール済みライブラリを使う別プロジェクトの3件が通過した。ブロック分割、インターリーブとチャンネル別処理、ソフトニー、再初期化、失敗時のバッファ・エンベロープ保持を照合した。実行例の出力は (2, −1) と約 (0.3535534, −1.414214)。4言語の単体ガイドを生成し、図と実行例へのリンクを確認した。 [単体ガイド](../sdk/portable-dsp/README.md#stereo-compression)

直前のd7de317fはWindows・macOS配布とUbuntu単体が通過し、Ubuntu配布は既存の翻訳検証で停止した。次は外部利用者向けのC ABIコンプレッサーを実装し、別作業でMusic Generation Engine設計案を既存のGenerative MusicとGeneration Exchangeに照らして作成する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47448285523)

## 左右共通のコンプレッサー

developの921693aaから、両SDKの直列グラフに内部検出器を使うコンプレッサーを実装した。振幅の大きいチャンネルでゲインを決め、左右に共通適用する。両実行例では入力(4, −2)に0.5倍のゲインがかかった。ハードニー、ソフトニー、別々のアタックとリリース、メイクアップゲイン、数値異常時の完了フレームを独立した十進参照値と照合した。外部検出の接続は、直列処理で非対応として返す。新しい機能宣言に合わせ、テスト内の宣言サイズ上限を16KiBから32KiBに更新した。 [4言語の図解とOSTFP](../../../guides/ja/audio.md#linked-compressor)

WindowsではTypeScriptビルド、JavaScript全72件、Python全65件、両実行例とAPI索引の検証が通過した。直前の921693aaではWindows・macOS配布とUbuntu単体が通過し、Ubuntu配布は既存の翻訳検証で停止した。次は同じ内部検出器を独立C++17ランタイムに実装し、Float32のバッファ構成、ブロック境界、リセット、失敗時のバッファ・状態保持を確認する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47447309608)

## ステレオリミッターの先読みと出力位置

developの27fa8401から、両SDKで先読みリミッターの遅延と左右共通のピーク検出を実装した。2フレーム先読みの例では、後続の右ピークで入力フレーム0を両側とも1/4にし、生の出力フレーム2に出す。先頭の無音、末尾のゼロ入力と残りの遅延出力、宣言した補償値、ピーク範囲の更新とメモリ上限をテストした。WindowsでTypeScriptビルド、JavaScript全71件、Python全64件、両方の実行例が通過した。追加したリリースの照合も両言語の対象テストで通過した。 [図解と実行例](../../../guides/ja/audio.md#sample-peak-limiter)

次は内部検出器のコンプレッサーを両SDKに実装し、ハードニーとソフトニー、アタックとリリース、左右共通ゲイン、メイクアップゲインを照合する。正式リリースは保留。

直前の27fa8401ではWindows・macOS配布とUbuntu単体が通過し、Ubuntu配布は既存の翻訳検証で停止した。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47446461668)

## 先読みゼロのステレオリミッター

developのf4001d60から、両SDKの直列グラフで左右共通のサンプルピークリミッターを実装した。左が先に上限を超え、共通ゲインが回復し、右のピークで再び減衰する結果が両方の実行例で一致した。Portable DSP 1.0.0と1.1.0で、ゲインとディレイとの組み合わせ、数値異常時に完了フレームだけを返す処理、正の先読みの拒否を確認した。WindowsのTypeScriptビルドとJavaScript全71件、Python全64件が通過した。API索引も確認した。直前のf4001d60はWindows・macOS配布とUbuntu単体が通過し、Ubuntu配布は既存の翻訳検証で停止した。 [4言語ガイド](../../../guides/ja/audio.md#sample-peak-limiter)

次は両SDKのDSPレンダラーで正の先読みを実装する。遅延バッファ、左右共通の先読み範囲、終端のゼロ補充、グラフの遅延補償、メモリ上限を照合する。正式リリースは保留。

## 符号なしPCM8のWAV区間をFIR係数として読む

developの55af494cから、両SDKのFIRで符号なしPCM8を読み、128を振幅ゼロに変換するようにした。WindowsでTypeScriptのビルド、JavaScriptの関連12件、Pythonの直列11件、両方の実行例、API索引の生成確認が通過した。0・128・255の変換とモノラル係数の左右共有を照合し、奇数長のRIFFデータを正しく読み、パディング欠落を拒否した。 [4言語ガイド](../../../guides/ja/audio.md#pcm8-fir)

575cf0e1のWindows・macOS配布とUbuntu単体が通過した。Ubuntu配布は既存の翻訳検証で停止した。次は両SDKの直列レンダラーで先読みゼロのサンプルピークリミッターを実装し、左右共通の減衰とリリース、既存処理の途中失敗を照合する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47443242481)

## IEEE Float32のWAV区間をFIR係数として読む

developの575cf0e1から、通常のIEEE Float32と拡張WAVの浮動小数点サブタイプを両SDKのFIRで使えるようにした。WindowsでTypeScriptのビルド、JavaScriptの全69件、Pythonの全62件、両方の実行例、API索引の生成確認が通過した。1を超える振幅と、選択区間内だけのNaN・無限大拒否を照合した。既存の整数PCM検証で浮動小数点WAVを引き続き受け付けないことも確認した。 [4言語ガイド](../../../guides/ja/audio.md#float32-fir)

9448d3d4のWindows・macOS配布とUbuntu単体が通過した。Ubuntu配布は既存の翻訳検証で停止した。次は符号なしPCM8のWAVからFIR係数を読み、0・128・255の振幅とモノラル応答のステレオ共有をテストする。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47442411649)

## 整数PCM32のWAV区間をFIR係数として読む

developの9448d3d4から、全ビットが有効な符号付きPCM32 WAVの指定範囲を、両SDKでFIR係数として読めるようにした。WindowsでTypeScriptのビルド、関連JavaScriptテスト10件、Pythonの全61件、両方の実行例、API索引の生成確認が通過した。同じ振幅を持つPCM16・24・32は同じFIR応答になり、符号付きの端値と1ステップの係数も照合した。 [4言語の比較例](../../../guides/ja/audio.md#wav32-fir) · [検証用OSTFP](../../../../examples/sdk/serial-wav32-fir.ostfp)

c7ce7bb2のWindows・macOS配布とUbuntu単体が通過した。Ubuntu配布は既存の翻訳検証で停止した。次はIEEE Float32のWAVを別の対応範囲として読み、単位振幅を超える有限値と選択区間内の非有限値を検証する。整数PCMの比較処理は従来の対応範囲で試験する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47441451347)

## PCM24のWAV区間をFIR係数として読む

developのc7ce7bb2から、PCM比較とFIRでPCM16・PCM24の符号付き読み込みを共有し、全ビットが有効な拡張PCM24にも対応した。WindowsでTypeScriptのビルド、JavaScriptの67件、Pythonの60件、両方の実行例、API索引の生成確認が通過した。同じ振幅を持つPCM16とPCM24の応答、正負の端値と1ステップの係数を照合した。 [4言語の比較例](../../../guides/ja/audio.md#wav24-fir) · [検証用OSTFP](../../../../examples/sdk/serial-wav24-fir.ostfp)

次は両SDKのFIRで符号付きPCM32のWAV区間を扱い、正負の端値と16・24ビットとの振幅の一致を検証する。正式リリースは保留。

## WAVの指定区間をFIR係数として使う

developのf107ffbaから、両SDKがProduction Sessionで宣言したPCM16 WAVの指定区間をFIRの係数として読めるようにした。WindowsでTypeScriptのビルド、両言語の関連テスト各7件、両方の実行例、API索引の生成確認が通過した。モノラルの応答を全チャンネルで共有する場合と、左右に別の応答を使う場合を照合した。レート、範囲、チャンネルの不一致や束縛・ダイジェスト参照の欠落を拒否し、PCM24は未対応と診断した。 [4言語の図解](../../../guides/ja/audio.md#wav-fir) · [検証用OSTFP](../../../../examples/sdk/serial-wav-fir.ostfp)

f107ffbaのUbuntu単体とWindows・macOS配布は通過した。Ubuntu配布は既存の翻訳検証で停止した。次は両SDKの `dsp-render` でPCM24の係数にも対応し、正負の端値とPCM16との振幅の一致を照合する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47440050698)

## OSTFPの係数リソースをFIRの入力にする

developの9738631eから、両SDKのPortable DSP 1.0.0・1.1.0の直列グラフで、Manifestに束縛されたbinary64係数を読み込めるようにした。WindowsでTypeScriptのビルド、両言語の関連テスト各6件、両方のインパルス例、API索引の生成確認が通過した。リソースの種類、係数数とバイト長、非有限値、束縛の欠落、処理量と履歴の上限を照合した。 [4言語の図解](../../../guides/ja/audio.md#resource-fir) · [検証用OSTFP](../../../../examples/sdk/serial-resource-fir.ostfp)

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

developの7168ea47から、Portable DSP 1.0.0と1.1.0の直列グラフで、インライン係数のFIRを適用できるようにした。WindowsでTypeScriptのビルド、JavaScriptの64件、Pythonの57件、両方の実行例、API索引の検証が通過した。インパルス、ステレオの履歴、タップ順、非正規化数、テール、数値エラー、処理量と履歴の上限を確認した。既存の素材付きOSTFPで外部リソースとオーディオ素材のカーネルを指定すると、未対応の診断が返ることも確認した。インストール済み配布物の試験はCIで確認する。 [4言語の図解](../../../guides/ja/audio.md#inline-fir) · [共通検証データ](../../../../sdk/fixtures/serial-inline-fir.json)

2cbbca00のWindows・macOS配布では、インストールしたSDKの2次フィルター試験まで通過した。Ubuntu配布では既存の翻訳検証が残る。次は `sdk/portable-dsp` に、OSTFプロジェクトなしで使える固定係数FIRを追加し、同じインパルスとステレオの共通入力を使ってC++のFloat32出力を検証する。正式リリースは保留。 [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47432957286)

## 独立版Portable DSPでも安定限界付近の係数を扱う

developの2cbbca00から、C++単体とTypeScript／Pythonグラフ処理で、単位円付近の丸め誤差を避ける分母判定をそろえた。WindowsでC++とC ABIの試験7件、インストール済みライブラリを使う独立C試験1件、Pythonのctypes試験4件が通過した。境界の極を拒否し、すぐ内側の係数でインパルス応答を得ることを確認した。 [4言語ガイド](../sdk/portable-dsp/README.md#apply-a-normalized-biquad-to-a-float32-stream)

74e7b600のWindows・macOS配布とUbuntu単体のジョブが通過した。Ubuntu配布は既存の翻訳カタログの検証で停止した。次は `sdk/typescript/src/dsp-render.ts` と `sdk/python/src/ostf_sdk/_dsp_render.py` に、インライン係数を持つFIRを追加し、昇順の積和、チャンネル別の履歴、処理量と履歴の上限を共通入力で照合する。正式リリースは保留。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47432354551)

## ゲイン・2次フィルター・ディレイを同じグラフで検証する

developの74e7b600から、ノード配列と接続の順序が異なる例、ディレイ込みの末尾、各処理上限、数値エラーで中断する位置の共通ケースを追加した。単位円に近い安定な係数が丸めで拒否される例を追加し、両SDKの判定を修正した。WindowsでTypeScriptのビルドと両言語の関連テスト各4件が通過した。配布パッケージをインストールするCIにも同じ試験を追加した。 [4言語の図解](../../../guides/ja/audio.md#biquad) · [共通検証データ](../../../../sdk/fixtures/serial-biquad.json)

次は `sdk/portable-dsp/src/biquad.cpp` の安定判定を同じ境界条件で確認し、C++とC ABIの試験に追加する。その後、直列グラフのインラインFIRを実装する。正式リリースは保留。

## OSTF SDKの直列グラフで2次フィルターを処理する

developの03ad05c2から、TypeScript／JavaScriptとPythonで、Portable DSP文書の固定係数biquadを処理できるようにした。WindowsでTypeScriptのビルド、JavaScriptの63件、Pythonの56件が通過した。共通のOSTFPを開く両言語の例で同じインパルス応答を得た。1.0.0と1.1.0のグラフで、チャンネル別の履歴、非正規化数、テール、数値エラー時に失敗フレームの手前までを返すことを照合した。 [4言語の図解](../../../guides/ja/audio.md#biquad) · [共通検証データ](../../../../sdk/fixtures/serial-biquad.json)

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
