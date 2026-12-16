<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-021.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-021.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-021.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-021.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)



必須プリセット復旧を再生へ適用するマスターPCM検証を追加した。公開SDK 1.1.12で同じ30,000フレームを再生成した。照合器は合成対照で検証し、実DAWの収録はまだ得られていない。

SDK 1.1.12を正式公開した。Windows・Ubuntu・macOSで配布とネイティブ受入を検証し、GitHubから再取得した配布物6点のサイズとSHA-256が一致した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.12) · [公開証跡](../../../releases/receipts/SDK-1.1.12.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49723141801)

Package CとREAPER・Transitの復旧証跡を公開SDK 1.1.11のwheelとともに受入ZIPへまとめた。別ディレクトリで展開してオフラインで44ファイルの照合と再検証を行い、証跡を1バイト変更した対照を拒否した。

Package Cの必須プリセット復旧証跡をWindows x64のREAPER 7.86とTransit 0.7.6の保存済み収録に結び付けた。両方の配置はフレーム12,000から42,000までで、復旧WAVのSHA-256が一致し、各DAWの再オープン前後のPCMも一致した。

同じ線形オートメーション付きOSTFPで、必須プリセットの指定、取り消し、再指定をPackage CとPython・JavaScriptで照合した。Windows x64では取り消し後に処理を拒否し、再指定後の30,000フレームのWAVが最初のWAVとバイト単位で一致した。

配布受入に、必須プリセットの復旧でオフラインDSP処理が可能になった後に、指定を取り消して同じ出力先へ再試行する対照を追加した。Windows x64の1.1.11でPythonとJavaScriptの診断が一致し、OSTFP原本と書き出し済みWAVを保持した。

OSTFPの代替WAVをオフラインで再現する参照例にDSP事前診断を追加した。Windows x64でPythonとJavaScriptが、遅延、途中からの切り出し、必須プリセットと線形オートメーション、任意外部素材の4例で事前診断とPCMの一致を確認した。グラフのサンプルレートが異なる入力を拒否し、既存WAVを保持した。

Windows x64のC ABI・Python・JavaScriptの参照ホストでOSTFPの必須プリセットを復旧し、代替WAVを照合した。指定を取り消した場合は再書き出しを拒否し、ZIPコメントだけが変わった場合は外部素材を開く前に拒否した。原本と保存済みWAVを保持した。

SDK 1.1.11を正式公開した。Windows・Ubuntu・macOSで配布とネイティブ受入を検証し、GitHubから再取得した配布物5点のサイズとSHA-256が一致した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.11) · [公開証跡](../../../releases/receipts/SDK-1.1.11.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49710334866)

Portable DSPのC ABIに、コンプレッサーの検出入力とブロック構成を事前に確認するAPIを追加した。PCMやハンドルを渡さず、設定不備の項目と必要な作業領域を調べられる。

PCMなしで直列Portable DSPのオフライン処理可否を調べる事前診断をPythonとJavaScriptに追加した。レンダーと同じ検証を使い、検出入力の幅とポートID、資源上限を確認する。

公開版SDK 1.1.10で独立2 DAWのサイドチェイン収録を再生し、44.1 kHzの8191フレームと48 kHzの131069フレームをPython・JavaScript・C ABIで照合した。PythonとJavaScriptのSDK版が異なる場合は再現結果を拒否する。

正式配布のSDK 1.0.0では、ステレオ主入力にモノラル検出入力を渡すと両言語でSDK.INVALID_ARGUMENTを返した。検出入力もステレオにした対照は1.0.0と1.1.10の両方で同じFloat32出力になった。

CLAPサイドチェインの入力を事前に用意し、コールバックだけを計測するx86-64参照試験を追加した。正規化数と非正規化数を順序を入れ替えて各2回計測し、PCMとホストの浮動小数点設定の復元を照合する。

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

[記録一覧](PROGRESS.md) · 2001–2100

## プロジェクトのクリップIDを使って4小節を生成する

developの `8714ded1` から、作曲例でテンプレートと異なるクリップIDを使えるようにした。既定IDのクリップが指定小節を覆う場合はその経路を保ち、それ以外は小節全体を覆う有効で空のクリップが1つのときに選ぶ。Windowsの配布SDK試験で、イントロに既定IDがあっても次の小節には別のクリップを選び、120 tick先行するクリップの最初の音をクリップ内Tick 120に保存した。4小節目に候補が2つある場合は出力せず、入力ファイルを保持した。JavaScriptとPythonの生成結果は完全に一致した。4言語の手順とAPIの実例リンクを更新した。正式リリースは保留。 [クリップと生成範囲](../../../MUSIC_GENERATION_ENGINE.ja.md#compose-after-an-intro)

## イントロを残して2小節目から4小節を生成する

developの `900e0e10` から、JavaScriptとPythonの作曲例に `--start-tick` を追加した。3/4・480 PPQのイントロ付きCoreでは、Source Tick 1440からC–F–G–Cを生成し、イントロのGとリードノートを保持した。WindowsにインストールしたmacOS配布の両SDKで生成結果が完全に一致し、既存コードに重なる範囲と小節途中の指定を拒否した。入力と出力は両Validatorで診断0件。選んだ4小節をPortable DSPで独立に試聴し、257・4096フレームの処理単位でステレオ308,571フレームのWAVが一致した。サンプル、4言語の手順、配布SDKでの試験を更新した。次はGitHub Actionsで配布試験を確認する。正式リリースは保留。 [イントロ後の生成と試聴](../../../MUSIC_GENERATION_ENGINE.ja.md#compose-after-an-intro)

## Portable DSPのソースZIPからWAV検証を再現する

developの `4b6a0cd1` で、Portable DSPのソースZIPと収録135件のハッシュを照合した。展開したソースからWindowsでC ABI付きのビルドを作り、14件のネイティブ試験とインストール後のWAVローパス試験8件が通過した。GitHub ActionsではPortable DSP単体、Windows・macOSのWAV、LinuxのCLAPとバリデーター、Windows・macOSのSDK配布が通過した。Ubuntuの配布は文書検査で停止した。開発履歴015はWALの保存・失敗時の再試行・Undo／Redoの記録5件を翻訳し、先頭70件のリンクと見出し280箇所を4言語で照合した。履歴015の未登録は255件から204件。次は同じ未使用操作IDに異なるOSTFPを送った競合試験の記録から続ける。正式リリースは保留。 [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47625316294)

## Portable DSPのWAV処理でフォーマットの矛盾を拒否する

developの `42cddc8f` のGitHub Actionsで、Portable DSP単体、Windows・macOSのWAV、LinuxのCLAPとバリデーターが通過した。今回はPythonのC ABI使用例で、WAVヘッダーの格納幅・有効ビット数・フレーム幅・毎秒バイト数の矛盾を処理前に拒否するようにした。正常な拡張PCM16は処理し、従来対応していた24-in-32では、3バイト格納PCM24と同じ出力をCLIとMCPで再確認した。WindowsのWAV試験8本で38件が通過し、4言語のマニュアルは既存のコード例321件とアンカー231件を照合した。次は今回のCIを確認し、履歴015のWAL Redo保存4件の記録から続ける。正式リリースは保留。 [WAV処理の手順](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

## Portable DSPのWAV処理で不完全なフレームを拒否する

developの `693fc5f6` から、PythonのC ABI使用例で、WAVの音声データ長が処理前にフレーム境界と一致するかを検査するようにした。ステレオPCM16で末尾の一部を切り捨てて出力していた挙動を再現したうえで、余分な1バイト、片チャンネル分の余分なサンプル、宣言した端数のバイトが欠けた入力を、いずれも出力せずに拒否することを確認した。WindowsのWAV試験8本で36件が通過し、正常なPCM24と24-in-32、奇数長のRIFFパディングでもCLIとMCPの結果が一致した。図の入力と出力は従来どおりのため、説明を4言語のマニュアルに追加した。次はGitHub Actionsで今回のWAV試験を確認する。正式リリースは保留。 [WAV処理の手順](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav)

## macOSで作成したSDK配布物をWindowsで再検証する

developの `36060edf` で、API索引修正後のWindows・macOS配布ジョブの成功を確認した。Ubuntuは分離インストールとスキーマの検証に通り、成果物を保存した後、翻訳と履歴ページの検査で止まった。macOSのnpmとwheelをダウンロードし、対象コミットとハッシュを照合してWindowsへオフラインでインストールした。SQLiteの完全再送、言語間の引き継ぎ、保存競合、応答途絶からの復旧、状態イベントの順序違いが通過し、2つのチェックポイントのハッシュがmacOSの記録と一致した。Portable DSP単体・WAV・CLAPのCIも通過した。履歴015の4件を翻訳し、先頭65件のリンクと見出し260箇所を4言語で確認した。未登録は291件から255件。次はWALでのRedo保存と4件の記録の照合から続ける。正式リリースは保留。 [macOSのSDK配布物](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623951466/artifacts/15976218749)

## 配布SDKで実VST3の同期と保存復旧を再検証する

developの `77d5cf05` で、UbuntuのCI成果物 `15975421026` からインストールしたnpmとPython wheelをWindowsの隔離環境で使用した。実VST3の単体Coreと音声付きOSTFPの試験が通過し、購読の再接続、古い通知・提案の拒否、SQLite WALでの競合と応答の復旧、Undo／RedoによるZIPの完全復元、両言語の再読込での素材保持を確認した。開発履歴015は5件を4言語に追加し、先頭61件のリンクと見出し244箇所を照合した。履歴015には未登録の翻訳が291件残る。次は配布ジョブを確認し、同じノートを含む古い改訂の応答を拒否した記録から翻訳を再開する。独立DAW、AAXのホスト対応、正式リリースは保留。 [使用したCI成果物](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

## 共通操作照会のPython API実例リンクを再生成する

developの `8b7c26e4` から、Windows、macOS、Ubuntuの配布ジョブで停止したPython ToolsのAPI索引を再生成した。`negotiate_draft_tool` の実例リンクが、操作の宣言を照合する外部ホスト用チェッカーを指すようになった。生成後に `--write` なしでAPI索引を照合し、差分が実例リンク1箇所であることを確認した。次は3OSの配布ジョブを確認する。正式リリースは保留。 [Ubuntuの停止箇所](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623560697/job/145999834820)

## 形式をまたぐ即時編集プロファイルを草案化する

developの `1ccf3631` でGitHub ActionsのmacOSジョブ `145999834785` が、操作照会を加えたJavaScript参照ホスト、AUv3のネイティブ試験、MCP経由の保存試験を通過した。カタログ草案に、既存の型付き提案を使う任意プロファイルを追加した。ホストが宣言する操作、ネイティブの読み戻し、再送とUndo、対応を示すための検証条件を定義した。4言語のビューと実行手順へのリンクを検証した。次は独立DAWの2デバイス試験で、実際の読み戻しまたはPCMと別デバイスへの影響を確認する。AAXの独立ホスト対応と正式リリースは保留。 [即時編集プロファイル草案](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#cross-format-immediate-edit-profile)

## 外部ホストが宣言するプラグイン編集操作を照会する

developの `d7485836` でGitHub ActionsのmacOSジョブ `145998982667` が、JavaScript参照ホスト、AUv3のネイティブ試験、MCP経由の保存試験を通過した。今回はデバイス照会の前に、ホストの宣言から改訂1の数値編集操作をSDKの共通処理で照合するようにした。未対応の改訂、操作の欠落、別の対象、利用できない機能を要求する宣言を拒否することを確認した。ローカルではJavaScript参照ホストと実VST3・CLAPの試験が通過し、4言語の手順を確認した。次はこの変更の `tools-au-reference` を確認する。独立DAWとAAXホストへの接続は未検証。正式リリースは保留。 [macOSの参照試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47623283800/job/145998982667)

## プラグイン編集時に両インスタンスのカタログを照合する

developの `b5a57793` から、共通ゲイン編集の試験でカタログの構造と値の公開権限を照合し、Apply、再送、Undoの前後に両インスタンスのプロジェクト改訂と値を確認するようにした。Windowsの実VST3・CLAPとJavaScript参照ホストで通過した。JavaScriptでは値を公開しない項目を追加した状態でも通過し、その値を誤って返す応答と、もう一方に古い改訂を返す応答を拒否した。4言語の手順も確認した。GitHub ActionsでAUv3試験の前に停止したため、PythonのSDK読み込み順を修正し、`PYTHONPATH`未設定で先行試験を反復した。次はGitHub Actionsの `tools-au-reference` で同じチェックとAUv3の結果を確認する。独立DAW、AAXのホスト組み込み、正式リリースは保留。 [共通チェックの手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## 配布SDKで保存応答の途絶と異なる書き込みの競合を検証する

developの `2185ad7f` から、固定Distributed Session 0.7のSQLite保存試験を強化した。保存の応答が失われた後、別言語のSDKが開き直すと、空白だけが違うJSONは同じイベントとして応答を復旧できた。同じイベントIDでトラックの割り当てを変えた再送は拒否され、保存改訂と保存済みのバイト列が維持された。競合試験では異なる2つの有効な候補を同じ改訂に送り、確定した方のバイト列だけを確認した。WindowsにインストールしたUbuntu製npmとwheelで試験4回が通過した。実VST3・CLAPの別試験では、最初のOSTFP公開の中断後にPCMが復元され、Undoの中断後にも元のZIPと両方のPCMが復元された。4言語ガイドとSDK対応範囲を更新した。独立DAWの適合確認と正式リリースは保留。次は配布CIを確認し、履歴015の再送拒否後の編集記録から続ける。 [保存応答の復旧手順](../../../guides/ja/sessions.md#session-save-recovery)

## 5.4互換出力でFIRの再生を比較できるサンプルを追加する

developの `aa29cb9b` から、WAVを係数に使うJavaScript・PythonのFIR例に `--candidate` を追加し、5.4原本、6.0候補、5.4互換出力の比較手順を4言語で掲載した。Ubuntuで生成したnpmとwheelをWindowsにインストールし、2種類のグラフでテールを含む各4個のFloat64サンプルが3形式すべてで一致することを確認した。従来のPCM24例と、候補入力の指定がない場合の拒否も確認した。別のパラメーター付きフィードバックグラフは、両SDKで同じ `SDK.UNSUPPORTED_FORMAT` 診断を返した。次は履歴015の再送拒否後の曲名編集の記録から続ける。独立DAWでの再生と正式リリースは保留。 [FIRと5.4互換出力の検証手順](../../../guides/ja/audio.md#wav-fir-projection)

## 配布SDKで5.4互換OSTFPの素材と再生結果を照合する

developの `8bbbc85c` で、Ubuntu製のnpmとPython wheelをWindowsにインストールした環境から、編集済み候補OSTFPを5.4互換のManifest 1.4.0・Core 5.4.0へ出力した。両ConverterのZIPはバイト単位で一致し、相手側のValidatorで診断0件。曲名・副題・WAV・係数ファイルを保持し、出力から省略した変換元履歴を両方が報告した。履歴は候補原本に残る。別の `serial-wav-fir.ostfp` を5.4から候補へ移行して書き戻し、2種類の直列FIRグラフを両SDKで再生した結果、3形式でテールを含むFloat64 PCMが完全に一致した。履歴015の3件を4言語へ追加し、先頭56件のリンク先と見出し224件を照合した。未登録翻訳は360件から339件。次は再送拒否後に新しく編集を保存する記録から続ける。独立DAWと正式リリースは保留。 [5.4への互換出力](../sdk/README.md#ostfp保持原本の出力)

## 配布SDK間で音声付きOSTFPの編集と原本復元を照合する

developの `fb77435d` で、Ubuntuで作成したnpmとPython wheelをWindowsに独立インストールした環境から、音声付きOSTFPの日本語曲名・副題を両SDKで順序を入れ替えて保存した。最終ZIPはバイト単位で一致し、両Validatorで再読込した診断は0件。WAVとFIR係数のハッシュも維持された。両Converterで履歴から元の5.4 OSTFPをバイト単位で復元し、既存出力への上書きを拒否して保存済みZIPを保持することを確認した。履歴015には保存競合と再試行の4件を4言語で追加し、先頭53件のリンク先と見出し212件を照合した。未登録翻訳は384件から360件。次は明示的な破棄と再読込による競合復旧の記録から続ける。独立DAWと正式リリースは保留。 [使用した配布物と試験プロジェクト](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

## UbuntuのSDK配布物をWindowsで再検証する

developの `ef884950` で、UbuntuのCI成果物を取得し、展開した155項目からnpmパッケージ、Python wheel、実装プロファイル、実行記録、候補スキーマと例を、対象コミット `15572d8b` の検証報告に照合した。別のコミットを指定した場合と、試験用の複製でwheelを1バイト変えた場合は拒否された。元の配布物をWindows上の独立した環境にオフラインでインストールし、両SDKが公開CoreとCIの候補OSTFPを診断0件で検証できた。履歴015の同期記録4件を翻訳し、先頭49件のリンク先と見出し196件を4言語で確認した。未登録翻訳は414件から384件。次は競合後に新しい保存改訂で編集を再開する記録を扱う。独立DAWの動作確認と正式リリースは保留。 [UbuntuのSDK配布物と証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026)

## UbuntuのSDK証跡保存とVST3再接続後の操作を確認する

developの `15572d8b` で、GitHub ActionsのUbuntuジョブが隔離インストール・候補スキーマ検証、SDK証跡照合、成果物保存を順に通過した。翻訳検査は不足を検出し、完全版ソースの作成は予定どおり停止した。WindowsのローカルVST3試験では、単体Coreと音声付きOSTFPの再接続、閲覧権限ごとの読み取り、条件付き保存、バイト単位のUndo・Redo、古い保存改訂の拒否を照合した。履歴015の7件の翻訳を追加し、先頭45件のリンクと見出し180箇所を4言語で確認した。未登録翻訳は483件から414件。次は音程のみの権限からベロシティ編集を拒否した記録を翻訳する。独立DAWは未検証で、正式リリースは保留。 [UbuntuのSDK証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619899099/artifacts/15975421026) · [VST3同期仕様](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo)

## SDKの配布証跡を文書検査より先に保存する

developの `554ba75e` から配布CIの順序を変更した。前回はWindowsとmacOSの配布チェックが通過し、Ubuntuも隔離インストールと候補スキーマ検証を通過したが、未登録翻訳9,478件で停止し、SDKの検証証跡を保存できなかった。今回は証跡の照合と保存を先に実行する。2種の文書検査は両方実行し、片方でも失敗すれば完全版ソースの作成に進まない。シェルで4通りの検査結果を確認した。ローカルでは同一コミットから作った完全版ソースZIP 2本のSHA-256が一致し、展開後に収録2,578件のハッシュ、文書995件のリンク先2,675件、継承サンプル13件と6.0の曲ファイル2種を検証した。履歴015の翻訳を3件追加し、先頭38件のリンク先152件を4言語で照合した。次はUbuntuの証跡保存を確認し、Redo後の実VST3提案の記録から履歴を続ける。正式リリースは保留。 [前回のUbuntu配布チェック](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619075656/job/145985810416)

## 静的リンクしたCLAPとVST3の保存・再起動・Undoを照合する

developの `66f7544d` で、MinGWのCLAPゲインと実VST3の参照例を同じWindowsホストで操作した。SQLiteに保存する場合と、OSTFPを直接保存してSQLiteに操作記録を残す場合の両方で、再起動後の両PCM、旧提案の拒否、Undoによる復元を照合した。2種類の証跡は、別実行で入力バイナリー4点のハッシュとともに再検証できた。GitHub ActionsではLinuxのCLAP試験、WindowsのCLAP検査と保存証跡、Portable DSP単体、VST3 Project Sync、AU参照例、証跡の横断照合が通過した。履歴015はTrack Freezeの5件を4言語へ追加し、先頭35件のリンク140本を確認した。未登録翻訳は573件から519件。独立DAWと正式リリースは保留。次は配布ジョブの結果を確認し、フリーズ宣言の検査記録から履歴を続ける。 [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47619075656) · [保存と再検証の手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## WindowsのCLAPサンプルをコンパイラーのDLLなしで読み込む

developの `cd2e24c1` から、MinGWでビルドするCLAPモジュールへコンパイラーのランタイムを静的リンクした。変更前の8音サイン波音源は、コンパイラーのDLLを検索できない環境でWindowsエラー126になった。インストール済みの独立Portable DSPとCLAP 1.2.7ヘッダーを使った修正後のビルドでは、参照ホスト4件とclap-validator 0.4.1の7件が通過。Windowsのシステムディレクトリーだけを `PATH` に設定しても7件が通り、全モジュールでコンパイラーDLLへの参照が消え、公開シンボルが `clap_entry` のみであることを確認した。利用手順と対応範囲を4言語で更新した。実DAWでの動作は未確認で、正式リリースは保留。次は履歴015のMIDIフリーズと2種類のセンドの検証記録を整え、新しいCI結果を確認する。 [CLAPのビルドと配布](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

## Portable DSPの独立ソース配布を検証しフリーズ履歴を整える

developの `c6a6d4c9` からPortable DSPの単体ソースZIPを作成し、ZIPと一覧にある135ファイルのSHA-256を検証した。展開したソースからWindowsでライブラリをビルドし、ライブラリ14件、インストール先を使う独立C++プログラム14件、Cプログラム1件が通過した。MCP 1.30.0ではOSTF SDKを検索パスに入れずに、WAVの単体処理、C ABIで処理したWAVの検査、CLIとのWAV照合を確認した。Track Freezeの候補作成64件が両SDKで通過した。関連する履歴015の11件を翻訳し、先頭30件とリンク120本を4言語で照合した。未登録翻訳は684件から573件になった。次はMIDIフリーズと2種類のセンドの検証記録から続ける。独立DAWでの採取は未確認で、正式リリースは保留。 [Portable DSP単体ビルド](../sdk/portable-dsp/README.md#build-and-run)

## 履歴015の単体Coreテンポ保存とフリーズ解除を4言語で照合する

developの `6c91da64` から、単体CoreへのMusicXMLテンポ取り込み、全トラック解除と再レンダー音声の採取に関する履歴11件を追加で翻訳した。先頭19件を4言語で生成し、リンクと見出し76件を照合した。履歴015の未登録翻訳は789件から684件になった。単体Coreの保存競合・再読込・Undo・RedoとSQLite受付記録はPythonとJavaScriptで一致した。Track Freezeは保存16段階と競合3件、PCM 360,000フレームとミキサー4状態を確認し、模擬採取29件が通過した。独立DAWでの採取、履歴全ページ生成、正式リリースは保留。次は `726a4103` の再レンダーの条件付き保存とUndoから続ける。 [Track Freezeの参照手順](../examples/sdk/track-freeze/README.md)

## 履歴015のテンポ保存と録音確認を4言語で照合する

developの `c9465029` から、履歴015の先頭8件を4言語で生成し、元の改訂、報告内容、リンク先を照合した。対象箇所の代替表示はなく、履歴015の未登録翻訳は858件から789件になった。録音リージョンのレビュー13件とOSTFP候補作成7件が通過し、録音位置・素材フレームと、OSTFPの条件付き保存・Undo・Redo・SQLite受付記録がPythonとJavaScriptで一致した。履歴015の全ページ生成、独立DAWでの実測、正式リリースは保留。次は `58ecd776` の単体CoreへのMusicXMLテンポ取り込みから履歴順に続ける。 [MusicXML再生ガイド](../examples/sdk/musicxml-playback/README.md)

## 開発計画を4言語で揃えPortable DSPの単体テストを確認する

developの `cbde0258` から開発計画の未登録翻訳165件を解消し、Portable DSPの依存関係図と現行プレビューの範囲、Tools同期、AI接続、DAW拡張、Track Freeze、MusicXML、マルチプラグイン操作の記述を4言語に反映した。全体構造検査の残りは開発履歴015〜019と索引の24件。Portable DSPのC ABIを含むWindows Releaseビルドを作成し、テスト実行環境にClangのランタイムDLLの場所を追加してCTest 14件すべてが通過した。独立DAWでの実測は未確認で、正式リリースは保留。次は `tools/render_reader_editions.py collect tools/reader_catalog --history-pages 15 --pending artifacts/ostf-reader-history-015-pending.json` で得た翻訳待ち858件を履歴順に確認する。 [開発計画](DEVELOPMENT_PLAN.ja.md)

## OSTF Toolsのマルチフォーマット設計を4言語に揃える

developの `e388c426` から、外部アプリの操作、時刻指定のレンダー、Portable DSPとの接続、互換性を保つ移行手順を加え、日本語・英語・スペイン語・簡体字中国語の読者版を生成した。対象資料の未登録翻訳はゼロ。全体構造検査は568ページを対象に実行し、指摘は32件から28件になった。Portable DSPのC ABIを使うMCP 1.30.0の参照例では、固定ゲインと512フレーム単位のランプの両方で、応答キャンセル後にレンダー結果を再取得し、PCM 768,000バイトの一致を確認した。独立DAWでの適合確認とAAXの調査が残る。正式リリースは保留。次は `docs/DEVELOPMENT_PLAN.ja.md` と読者版のコードブロックを照合して `tools/check_reader_editions.py` を再実行する。 [マルチフォーマット設計](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

## マルチフォーマット設計を翻訳し承認中に終了した接続を閉じる

developの `0b275a9b` から、OSTF Toolsの共通契約、ホストとアダプターの責務、VST3・CLAP・AU・AAXの対応範囲を4言語で揃えた。この範囲で翻訳の代替表示はなく、Mermaid図を原文どおり保持した。設計資料全体の不足は609件から366件になった。Windowsの参照パイプでは承認中に終了したクライアントへの応答でエラーになるケースを再現し、終了後は返信を閉じるよう修正した。実VST3・CLAPのPython・Node.jsクライアント、確定結果の再照会、Undo、承認中に別の編集が入った場合、独立JavaScript試験ホストが通過した。次は外部操作、時刻指定、Portable DSPの節を揃える。独立DAWとAAXの動作は未確認で、正式リリースは保留。 [マルチフォーマット設計](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

## AI接続とDAW拡張の草案で言語切り替えを揃える

developの `8e532712` から、AI接続とDAW拡張の英語・スペイン語・簡体字中国語の言語切り替えを標準のリンクに揃えた。564ページを対象にした構造検査では、この6件を解消し、残りは38件から32件になった。残る項目は開発計画のコード、開発履歴、OSTF Toolsマルチフォーマット設計の読者版。マルチフォーマット設計の未登録翻訳は609件で、次は共通構造、機能、アダプター対応表から着手する。独立DAWの実測と正式リリースは保留。 [マルチフォーマット設計](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

## 検査・変換とTrack Freezeの仕様資料を4言語に揃える

developの `db0d18b4` から、MusicXMLの冒頭テンポと再生タイミングの検査・変換、およびTrack Freeze草案の候補作成・保存・採取範囲を4言語で揃えた。2章計8ページで翻訳の未登録はゼロになり、コードブロックとローカルリンク204件を照合した。MusicXMLの条件付き保存では両SDKの操作とSQLite確定記録が一致した。Track Freezeの参照ホストでは保存16段階と競合3件が通過した。次はリポジトリ全体の読者版リンクと見出しを検査し、修正範囲を絞る。独立DAWの実測と正式リリースは保留。 [検査と変換](../spec/6.0/INSPECTION_AND_CONVERSION.md) · [Track Freeze草案](../spec/6.0/TRACK_FREEZE_DRAFT.md)

## MusicXML再生ガイドの4言語版を公開する

developの `9f025721` から、DAW採取、12 kHzと48 kHzの出力、保存履歴と承認、採取アダプター、JSON診断を翻訳した。4言語の全ページを生成し、ガイドの未登録363件を解消した。図とコマンド45ブロック、表、ローカルリンク60件を照合した。合成音声とSQLiteの保存済みOSTFPを両レートで書き出し、保存履歴・承認記録を添えた別の検証と、各レートの診断6件が通過した。次は配布CIとリポジトリ全体の翻訳集計を確認する。独立DAWでの出音は未確認で、正式リリースは保留。 [日本語のMusicXML再生ガイド](../examples/sdk/musicxml-playback/README.md)

## MusicXMLの複数録音と競合時の保存手順を4言語に揃える

developの `ef34f516` から、複数録音のタイミング比較、承認、候補の作成、条件付き保存、WAV差し替え・配置移動後のUndo・Redoまでを4言語に反映した。対象範囲では翻訳の代替表示がなく、図とコマンド36ブロックは原文と一致した。未登録箇所は462件から363件に減った。複数録音の標準例、別の編集者によるWAV差し替え、tick 720への移動の3例で、PythonとJavaScriptの保存済みOSTFPのタイミング、操作記録、SQLite確定記録が一致した。次はDAW採取と診断の節を翻訳する。4言語全ページの生成、独立DAWでの実測、正式リリースは保留。 [複数録音の取り込み手順](../examples/sdk/musicxml-playback/README.md#multiple-recordings)

## MusicXMLのOSTFP取り込みと録音1件の確認手順を4言語に揃える

developの `4d7476cb` から、OSTFP候補の作成と条件付き保存、録音リージョンのタイミング比較、承認記録、保存後のUndo・Redoまでを4言語に反映した。対象範囲で翻訳の代替表示はなく、図とコマンド26ブロックは原文と一致した。ガイド全体の未登録箇所は645件から462件に減った。OSTFP候補、録音タイミングの確認、承認済み候補の試験27件が通過した。録音内のテンポ変更がある場合とない場合の両方で、保存記録、WAV、タイミング、Undo・RedoがPythonとJavaScriptで一致した。次は複数録音の確認と保存手順。4言語全ページの生成、独立DAWでの実測、正式リリースは保留。 [録音タイミングの確認手順](../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

## MusicXMLの記譜・再生テンポと単体Coreの保存手順を翻訳する

developの `d473f956` から、表示テンポと再生テンポの区別、初期テンポの抽出、Core内の保存先、既存スコアへの取り込み、保存競合とUndo・Redoまでを4言語で確認した。図とコマンドの10ブロックは原文と一致し、各版から対応言語のスコアガイドへリンクできる。未登録箇所は906件から645件に減った。ローカルでMusicXML例とテンポ配置を検証し、初期テンポ4件、候補計画10件、候補作成7件が通過した。単体Coreの保存競合、再読込、Undo・Redo、SQLiteの確定記録はPythonとJavaScriptで一致した。次はOSTFPへの取り込みと録音タイミングの確認を翻訳する。4言語の全ページ生成と独立DAWでの実測は未完了。正式リリースは保留。 [MusicXML再生ガイドの原文](../examples/sdk/musicxml-playback/README.md)

## SDK APIリファレンスの4言語版を再生成する

developの `ebeb3813` から、プラグイン状態の保存、型付きパラメーターの照会・提案、オートメーション点の編集などを翻訳し、未登録240件を解消した。4言語版を原文から再生成し、ローカルリンク684件と図・実行例10ブロックを照合した。TypeScriptのカタログ試験19件、Pythonのカタログ試験3件、提案検証3件が通過した。実VST3・CLAPの試験用モジュールで保存済みオートメーションの再生・シーク、点の挿入・削除、Project Sync、ZIPのUndoによる完全復元を確認した。次は配布CIとMusicXML再生ガイドを確認する。独立DAWの検証と正式リリースは保留。 [日本語のAPIリファレンス](../sdk/API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

## 外部OSTFセッションとTrack FreezeのAPIを4言語に揃える

developの `f03bc123` から、外部OSTFセッションの再読込・購読変更と、Track Freezeの宣言検査、埋め込み音声、条件付き保存候補、差し替え、解除を4言語で更新した。対象節のリンクと見出し参照を照合し、重複したフリーズのアンカーを整理した。APIリファレンスの未登録箇所は420件から240件に減った。両SDKの外部セッション例は購読範囲、再読込、SQLite競合を検証し、フリーズの共通試験93件と保存16段階・競合3件が通過した。次はAPIリファレンスの残りを節ごとに揃え、全ページを再生成する。正式リリースは保留。 [Track FreezeのAPIリファレンス](../sdk/API_REFERENCE.md#inspect-draft-track-freeze-declarations)

## 音楽生成APIの入力・適用手順を4言語に揃える

developの `caf849f9` から、オフラインのコード進行、メロディー、ベース、ドラム、3パートの生成と適用の5節を4言語で更新した。対象節の翻訳はすべて登録済みで、Mermaid図とファイルリンクを確認した。APIリファレンス全体の未登録箇所は618件から420件に減った。JavaScriptのビルド済みSDKとPythonのソースで、シード付きのC–Dm–F–C、ルーティング付きコード進行、6/8の各パートとフレーズ、ルーティング付きメロディーと3/4フレーズのOSTFPを照合した。次は外部OSTFセッションとTrack FreezeのAPI節。正式リリースは保留。 [日本語の音楽生成API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## Track FreezeのMIDI信号とDAW採取手順を4言語で公開する

developの `93c04098` から、MIDIのプリ／ポストフェーダーセンド、DAW採取、デバイス編集、差し替えと一括解除の証跡手順を翻訳し、4言語の読者ページを生成した。このガイドの未登録翻訳は333件からゼロになった。図と実行例28ブロック、表、言語切り替えとローカルリンクを照合した。MIDIの360,000フレームとミキサー4段階、合成ファイルによるDAW採取検証29件が通過した。独立DAWでの実測と正式リリースは保留。次は配布CIを確認し、SDKのAPIリファレンスについて4言語の未登録箇所とリンクを確認する。 [Track Freezeガイド](../examples/sdk/track-freeze/README.md)

## フリーズ音声の差し替え・解除・Undoの手順を4言語に揃える

developの `65607744` から、音声の差し替え、単一・全トラックの解除、フリーズ中のデバイス編集、条件付き保存とUndo・Redoを4言語に反映した。フリーズ中の編集まで翻訳の代替表示はなく、図と実行例16ブロックは原文と一致した。未登録箇所は423件から333件に減った。ローカルの `check-host.py` は、JavaScriptとPythonの16保存段階と3件の保存競合が一致し、一括解除前後のZIPをUndo・Redoで復元できた。次はMIDIのセンドとDAW採取を翻訳し、`check-signal.py` と採取検証の回帰試験を実行する。独立DAWでの採取と4言語の読者ページ生成は未完了。正式リリースは保留。 [差し替えとUndoの実行例](../examples/sdk/track-freeze/README.md#save-a-replacement-and-undo-it)

## Track Freezeの検査と保存候補を4言語に揃える

developの `58ac3c11` から、フリーズ宣言、ZIP内のWAV検査、条件付き保存候補、Portable DSPの依存関係を4言語で生成できるようにした。対象部分で未登録の翻訳はなく、図と実行例の6ブロックは原文と一致した。ガイド全体の未登録箇所は552件から423件に減った。JavaScriptとPythonの共通試験は、宣言18件、WAV検査11件、フリーズ30件、差し替え10件、解除15件、一括解除9件が通過した。次は差し替え・解除・参照ホストでの保存とUndoの節を翻訳し、`check-host.py` を実行する。4言語の全ページ生成と独立DAWでの採取は未完了。正式リリースは保留。 [Track Freezeの原文と実行例](../examples/sdk/track-freeze/README.md)

## 再読込のCI通過を記録しSDKとC++の入口を4言語で揃える

developの `11f3742a` でWindowsの別プロセス再読込（145957937376）とLinuxのオフライン検証（145958325014）が通過した。SDKの入口とC++ガイドで、Portable DSP単体利用、ソースZIPの作り方、VST3試験のビルドと音声検証を4言語に反映した。ガイド2ページの不足39件を補い、各4言語版を再生成して差分とリンク8本を照合した。今回はSDKのバイナリに変更なし。次はTrack Freezeガイドの未登録箇所を節ごとに確認する。独立DAWとAAXは未検証で、正式リリースは保留。 [GitHub Actionsの証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47610218587/artifacts/15970358611)

## Project Syncを別プロセスで再読込する

developの `1e91e8d3` から、参照ホストの編集プロセスを終了してから別のNode.jsプロセスを起動するようにした。SQLiteから保存済みスコアを復元し、ノートと音程の購読を作り直す。ローカルの実VST3試験では9段階が通過し、保存時と再読込後のOSTFPがバイト単位で一致した。SQLiteに記録がない場合は、保存済みOSTFPが同じフォルダーにあっても再読込に失敗した。オフライン照合と回帰試験4件が通過。前回のUbuntu CIを止めた英語文言10件を補い、対象ガイド4言語と図195点が検証を通過した。全資料では未登録の翻訳が12,583件残る。次はWindowsとLinuxのCI結果を確認し、SDK資料の未登録翻訳をページ別に集計する。独立DAWとAAXは未検証で、正式リリースは保留。 [参照ホストの手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## Project Syncの記録と検証スクリプトをGitHub Actionsで照合した

developの `a15abce6` でWindowsの実VST3試験（145956293548）とLinuxの再検証（145956679803）が通過した。共有した記録と2つのOSTFPに加え、取得元のGitコミットと検証スクリプトのSHA-256も一致した。次は参照ホストの再読込を別のNode.jsプロセスに移し、元のプロセスを閉じた後にSQLiteから復元できるかを照合する。独立DAWとAAXは未検証で、正式リリースは保留。 [GitHub Actionsの証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47609692203/artifacts/15970940969)

## Project Syncの記録を取得元のコミットと照合する

developの `1acfec95` でGitHub ActionsのWindowsでの実VST3試験と、Linuxでの9段階のオフライン照合が通過した。続けて `--source-commit` を記録と再検証の両方に追加し、Gitのコミットと検証スクリプトのSHA-256を照合するようにした。ローカルの実VST3で9段階と2つのOSTFPを再検証し、回帰試験4件で従来の報告書の再検証と、異なるコミット・スクリプトの拒否を確認した。手順は4言語に反映。次はこの照合を含むCIを確認する。独立DAWは未検証で、正式リリースは保留。 [WindowsとLinuxのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47609445820)

## Windows CIで実VST3のProject Sync記録を取りLinuxで照合する

developの `447f53c7` から、編集プロファイルの試験用VST3とローダーをCMakeでビルドするオプションを追加した。Windows CIはこのVST3でProject Syncの9段階を実行し、報告書と3つの出力を保管する。Linux CIはそのファイルをダウンロードして再検証する。ローカルのWindowsではMSVCで編集プロファイル、ローダー、既存のゲイン試験用VST3をビルドし、新しいプロファイルで9段階とオフライン照合が通過した。4言語の案内を更新した。前回のWindows・macOS・Linux CIは通過。新しいWindowsジョブとLinuxでの照合、独立DAWの実測は未確認。正式リリースは保留。 [CIと試験手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## 実VST3の提案と参照ホストのProject Sync記録を照合する

developの `ba477a1e` から、TypeScriptとSQLiteのSDK参照ホストを外部DAW向け検証ツールに接続した。Windowsの実VST3からベロシティ編集提案を取り、2つのSDKクライアントで購読、通知、権限変更、Undo・Redo、再読込の9段階を実行した。SQLiteから保存済みと再読込後のOSTFPを書き出し、記録と一緒にオフラインで再検証した。検証器の回帰試験4件と前回のWindows・macOS・Linux CIは通過。4言語の手順を更新した。今回の参照ホストのCI実行と独立DAWでの検証は未実施。次は編集プロファイルの実VST3を含むCI範囲を確認する。正式リリースは保留。 [参照ホストの実行手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## 独立DAWのProject Sync記録をオフラインで検証する

developの `f708c3a7` から、検証済みの通知記録と2つのOSTFPを `--artifacts` で保持し、`--verify-evidence` でDAW起動なしに照合できるようにした。Windowsで試験用アダプターの回帰試験4件が通過した。ファイルのSHA-256不一致、SHA-256を更新しても内容が変わったWAV、報告書内の通知記録の変更を拒否した。CIと4言語の再現手順を更新した。前回のWindows・macOS・Linux CIは通過。今回のCIと独立DAWでの実測は未確認。次は新しいCIと独立DAWの実行記録を照合する。正式リリースは保留。 [オフライン検証手順](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## Project Syncの保存試験とノート編集を4言語で揃える

developの `50e9bd39` から、保存・Undoの実行コマンドと、ノート編集権限・音程専用ビューの引き継ぎを4言語版に反映した。各版に原文と同じ36点の図を収録し、既存の見出し参照とローカルリンクを照合した。Project Syncの未登録翻訳は63件からゼロになった。Windowsで単体Coreの実VST3試験と、両SDKのOSTFP試験を実行し、再読込後のノート・音程、バイト単位のUndo、Redo後のベロシティ編集を再検証した。前回のWindows・macOS・Linux CIは通過。次は独立ホスト向け検証ツールと証跡の要件を照合する。独立DAWは未確認で、正式リリースは保留。 [ノート編集と音程専用ビュー](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#keep-note-editing-separate-from-pitch-only-views) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607798778)

## WALで購読範囲を絞った後の編集と保存を4言語で揃える

developの `269bc804` から、音程専用の購読への切り替え、旧購読の拒否、再読込後に新しい購読で編集を続ける手順を4言語版に反映した。既存の図を対応する節へ移し、図の内容と各版の既存リンクを照合した。未収録翻訳は108件から63件に減った。Windowsの実VST3と両SDKで、旧購読と読み取り専用購読からの提案拒否、再読込後の競合、確定記録のロールバック、明示的な再読込後の保存を再検証した。前回のWindows・macOS・Linux CIは通過。次はノート編集と音程専用ビューの引き継ぎを揃え、残りの翻訳を確認する。独立DAWは未確認で、正式リリースは保留。 [購読の切り替え](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#narrow-a-subscription-and-keep-editing-after-reopening) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607466689)

## WALの保存結果とUndo・Redoの同期を4言語で揃える

developの `52ba3fb6` から、WALで古い読み取りと新しい読み取りが見る内容、確定記録の書き込み失敗、同じ内容を復元するUndo・Redoの保存を4言語版に反映した。元資料の図4点と既存のリンクを照合し、未収録翻訳は135件から108件に減った。Windowsの実VST3と両SDKで、2回の保存をまたぐ読み取り、確定記録のロールバックと1回の再試行、異なる操作IDによるUndo・Redoの保存、通知の遅延と両Toolのビュー更新を再検証した。前回のWindows・macOS・Linux CIは通過。次はWALでの購読切り替え、権限失効後の提案拒否、再読込後の競合を揃える。独立DAWは未確認で、正式リリースは保留。 [WALの図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#read-wal-saves-and-follow-undo-and-redo) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47607152623)

## 条件付き保存と確定記録の照合を4言語で揃える

developの `623cea01` から、別ホストが先に保存した場合の再読込、以前の操作の確定記録の読み出し、SQLiteで保存内容と確定記録が一緒に見える条件を4言語版に反映した。元資料のシーケンス図3点を移し、既存の図とリンクも照合した。未収録翻訳は171件から135件に減った。Windowsで実VST3と両SDKのOSTFP試験を実行し、保存前後の中断、同一内容を別IDで保存した場合、同じ操作IDでの同時保存、読み取り中のコミットとロールバックを再検証した。前回のWindows・macOS・Linux CIは通過。次はWALモードでの読取・書込と確定記録のロールバックを揃える。独立DAWは未確認で、正式リリースは保留。 [確定記録の図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-which-save-committed-after-reopening) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47606833117)

## ビュー生成に失敗した編集・Undo・Redoの再試行を4言語で揃える

developの `24623458` から、ビュー生成に失敗した場合の改訂、Undo・Redo履歴、保存済みOSTFPの扱いと、別プロセスで開く手順を4言語版に反映した。再試行と両Toolへの公開を示す図を追加し、既存の図とリンクを照合した。未収録翻訳は207件から171件に減った。Windowsの実VST3と両SDKで、編集・Undo・Redoが失敗したときの状態保持、再試行で一度だけ更新されるビュー、ベロシティ編集の確定時のRedo履歴の変更、別プロセスからのノートとWAVの読み直しを再検証した。前回のWindows、macOS、LinuxのCIは通過。次は別プロセスからの条件付き保存と受付結果の照合を揃える。独立DAWは未確認で、正式リリースは保留。 [再試行の図解](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-when-an-authorized-view-cannot-be-generated) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47606500756)

## Redo後の保存競合とToolの同期を4言語で説明する

developの `d50958f3` から、Redo後に別プロセスの保存が先に確定した場合の作業改訂、購読、明示的な再読込、Undoの動作を4言語の資料に反映し、シーケンス図を追加した。既存の図とリンクを照合し、未収録翻訳は246件から207件に減った。Windowsの実VST3と両SDKで、保存競合、購読を維持した再読込、通知の遅延、権限の切り替えとUndo後の古い応答の拒否を再検証した。前回のWindows・macOS・Linux CIは通過。次は後半のビュー生成失敗とUndo・Redoの再試行手順を揃える。独立DAWは未確認で、正式リリースは保留。 [Redo後の保存競合](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#handle-a-competing-save-after-redo) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605998665)

## 外部ホストの公開パラメーターIDで保存試験を実行する

developの `37b8df78` から、保存・再起動・Undoの試験に `--gain-id` を追加した。意味タグを持たないJavaScript参照ホストで独自のインスタンスIDとゲインIDを使い、実VST3・CLAPでも公開IDを指定して直接保存を照合した。両方の記録がオフライン検証を通過し、IDの入れ替え、空のID、対象外のインスタンスを含む記録は拒否した。前回の初回保存復旧はmacOS・Windows・LinuxのCIで通過。4言語の手順を更新し、次は今回のCIと独立DAW側の接続を確認する。正式リリースは保留。 [ID指定の手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605665560)

## 初回書き出しが中断したOSTFPを復旧する

developの `2261a2e7` から、初回保存でSQLiteの確定後に書き出しが中断した場合、初回の受付結果と残っている一時ファイルを照合して復旧するようにした。Windowsで4件の中断試験、実VST3・CLAPの初回保存とUndoの中断、直接保存の7段階と証跡の再検証が通過した。一時ファイルの改変、SQLite確定前の中断、保存済みファイルを後から削除した場合には書き出しを拒否した。前回のAUv3・Windows・Linuxの4件の証跡照合は通過。今回のmacOS初回保存試験と独立DAWの実測は未確認。次は今回のCIで初回保存を確認する。正式リリースは保留。 [復旧手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605368621)

## AUv3をOSTFP直接保存とUndo中断の共通試験に接続する

developの `f38ef698` から、AUv3とVST3・CLAPの参照アダプターで直接保存・再読込の引数を共用した。macOS CIに実AUv3の直接保存とUndo中断を追加し、WindowsとmacOSの直接保存の試験記録もLinuxの照合対象にした。手元のWindowsでは保存単体試験2件、実VST3・CLAPのUndo中断、AUv3のコマンド起動と4言語の手順を確認した。前回のWindows、macOS、Linux証跡照合は通過した。今回追加した実AUv3と直接保存の証跡照合はCIでの検証待ち。独立DAWは未確認で、正式リリースは保留。 [AUv3試験手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47605083741)

## 実VST3・CLAPでUndoの保存中断と再起動を照合する

developの `2de26a7e` から、Undoの確定直後にOSTFPの書き出しを中断する試験をWindows CIに追加した。手元のWindowsで、元の要求と再送が再読込を要求し、復旧したOSTFPが変更前とバイト単位で一致し、両トラックのPCMが戻ることを確認した。古い提案と受付結果、以前のUndo履歴も再起動後には使えない。前回のWindows CIは保存試験の後でSDKの読み込みに失敗したため、試験の読み込み順を修正し、Pythonの環境設定を無視した状態でストレージ試験2件とネイティブ試験を再実行した。4言語の手順を更新。前回のmacOS AUv3は通過。今回のCIと独立DAWは未確認で、正式リリースは保留。 [試験手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [前回のWindows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604792830/job/145940858599)

## 中断したOSTFPの書き出しを保存記録から復旧する

developの `df063825` から、直接保存の単一ライター参照例に、保存直前のOSTFPと確定済み操作の受付結果を照合する明示的な復旧を追加した。2件の中断試験と、Windowsの実VST3・CLAPの直接保存7段階、証跡の再検証が通過した。実プラグインでSQLite確定後に書き出しを中断させると、通常の再読込では不一致を拒否し、明示的な復旧で対象の25%と別トラックのPCMを確認できた。前回コミットのWindows・macOSと証跡照合CIは通過済み。今回のCI、独立DAW、初回保存や複数ライターの復旧は未確認。次は今回のWindows CIを照合する。正式リリースは保留。 [復旧手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [前回のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604464361)

## 実VST3・CLAPで直接保存したOSTFPを開き直す

developの `2b37e934` から、参照アダプターにOSTFPを直接保存する選択肢を追加した。保存改訂と受付結果は隣のSQLiteに記録し、開き直す際はOSTFPの内容を照合してから実プラグインを復元する。Windowsで直接保存の7段階と証跡の再検証、既存のSQLite経路が通過した。ファイルを1バイト変えた場合とSQLiteの記録がない場合は再読込を拒否した。4言語の手順とWindows CIを更新。前回コミットのmacOS AUv3と両OSの証跡照合は通過済み。新しいCIと独立DAWの実測は未確認。次はWindows CIの直接保存を照合する。正式リリースは保留。 [再現手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [前回のmacOS試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47604101985/job/145938682067)

## OSTFPの保存と再起動を実ファイルの証跡で照合する

developの `28134af2` から、厳密な保存試験でファイルの識別情報を確認し、直接保存したOSTFPの場合は報告された最終アーカイブと照合するようにした。Windowsで実VST3・CLAPのSQLite保存から再起動・Undoまでの7段階、証跡の再検証、JavaScriptの既定試験を実行した。直接保存は検証用に組み立てた記録で確認した。保存ファイルなし、空ファイル、メモリのみの報告、失敗時の残留ファイル、直接保存のハッシュ不一致を含む5件を拒否した。4言語の手順を更新した。次はmacOSのAUv3証跡を確認し、直接保存を行う外部ホストで照合する。独立DAWでの再現は未確認。正式リリースは保留。 [照合手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## マルチプラグイン操作の現状と共通ホスト契約を整理する

developの `8506af22` を基準に、VST3・CLAP・AUv3の参照実装、ローカルJSONパイプとMCPの対応、AAXの公開条件を調査した。共通契約、ホスト、形式アダプター、クライアント接続の責務と、AIの編集提案・承認・復旧を設計資料に追記した。SDKと規格本文の変更を伴わない調査。独立DAWの実測とAAXの独立ホスト条件は未確認。次の実装工程では `check_parameter_checkpoint.py --host-adapter` を使う独立ホストから、保存・再起動・Undoの証跡を照合する。正式リリースは保留。 [調査・設計資料](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

## ネイティブ通知の振り分けと再接続後の提案を4言語で揃える

developの `f79adfc2` から、接続トークンに基づく通知の振り分けと、再接続後の提案の適用条件を4言語版に反映した。Windowsで実VST3を使う両SDKの試験を実行し、読み取り待ちのToolを再接続した場合、旧通知や旧提案を拒否し、新しい接続の改訂を一度だけ取得することを確認した。両SDKの保存ZIPメンバーとUndoも一致した。各言語で図4点とローカルリンク20件を照合し、未収録翻訳は282件から246件に減った。 [通知の振り分け](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#route-native-notices-by-attachment) · [再接続後の提案](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#apply-an-edit-proposal-after-reconnecting)

## 手元の編集を破棄して保存済みOSTFPを開く手順を揃える

developの `324aafec` から、Project Syncの明示的な破棄と再読込を4言語版に反映した。再読込の成功時に既存の購読へ公開し、以前のUndo・Redo履歴を消去して、その読み取りの保存トークンを引き継ぐ条件を記載した。古い確認やビュー生成の失敗ではセッションを維持する。WindowsのVST3参照例と別プロセスのNode.js例を含め、各言語でシーケンス図3点、API・コマンド表記3件、ローカルリンク21件を照合した。未収録翻訳は312件から282件に減った。 [破棄と再読込の仕様](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#discard-local-edits-and-reload-the-stored-ostfp)

## 保存管理プロセスの停止からの復旧を4言語で揃える

developの `166c5252` から、管理プロセス停止後に元の操作の保存結果と現在のOSTFPを別々に照会する手順と、保持ZIPを元の操作ID・保存改訂で再送する条件を4言語に反映した。各言語で2つのシーケンス図と21件のローカルリンクを照合した。Windowsで両SDKの参照試験を実行し、停止後の8ケース、保持ZIPの5ケース、同じZIPを別操作IDで再送する2通りの順序が一致した。Project Sync文書の未収録翻訳は333件から312件に減った。 [停止後の復旧](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-after-the-ostfp-manager-stops) · [保持ZIPでの再試行](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#retry-with-the-retained-ostfp)

## Project Syncの再読込と保存応答の回復を4言語で揃える

developの `921d6da3` から、OSTFP再読込で保存改訂を引き継ぐ手順と、保存応答を失った場合の復旧手順を4言語版に反映した。保存が確定して応答が届かなかった場合と、別の操作IDだけが同じZIPを保存した場合を区別した。各言語で3点のシーケンス図、22件のローカルリンク、既存の見出し参照先を照合した。Project Sync文書の未収録翻訳は360件から333件に減った。直前のAUv3と保存記録の再検証は通過した。 [再読込の仕様](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#reload-an-ostfp-and-carry-its-storage-revision-forward) · [保存応答の回復](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#recover-a-save-response-after-reload)

## Project Syncの購読切り替えと外部DAWの検証手順を揃える

developの `e9e6276a` から、購読の置き換え、新しいVST3読み取り元への接続、待機中の旧通知の破棄と、外部DAWが保存・再読込した記録を比較する手順を4言語の読者版に反映した。既存の見出し参照先を保持し、各言語で2つのシーケンス・検証図と24件のローカルリンクを照合した。Project Sync文書の未収録翻訳は384件から360件に減った。直前のAUv3と保存記録の再検証は通過した。 [購読切り替えの検証](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change) · [外部DAWの検証](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#check-an-external-daws-project-sync-trace)

## Parameter Catalog全体を4言語で再生成できるようにする

developの `395d4408` から、型付き提案、複数デバイスへの振り分け、ブロック単位のオートメーション、保存後の同期ビューを4言語に反映した。対象文書の未収録翻訳177件を解消し、4言語すべてを再生成した。各言語で15の見出し、169個のAPI・JSON表記、31件のローカルリンクを照合し、ほかのページからの21件の見出し参照も確認した。前回のAUv3と保存記録の再検証は通過し、Ubuntu配布はリポジトリ全体の翻訳検査で停止した。 [Parameter Catalog日本語版](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

## パラメーターの識別と値の変換を4言語で揃える

developの `edcdece3` から、Parameter Catalogの冒頭を仕様本文に揃えた。プロジェクト改訂とカタログ改訂の使い分け、読み取り・書き込み・オートメーション・モジュレーションの4権限、数値・真偽値・選択式、線形変換と65,536バイトの入力上限を説明した。4言語で38個のAPI・JSON表記、10行の表、言語切り替えと参照リンクを照合した。未収録翻訳は264件から177件に減った。直前のAUv3と保存記録の再検証は通過した。 [識別情報と対応機能](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#identity-and-capabilities)

## 保存点の置き換えとVST3提案の7項目を4言語で揃える

developの `462e862b` から、Parameter Catalogの読者版で保存点の置き換えを仕様本文と揃えた。正の10進数を表す改訂文字列、小文字のSHA-256、置き換え前後の正規化値など7項目を表にした。VST3のToolに送る6項目と、返る7項目、ホストの確定とUndoの条件を明記した。4言語で13個のインライン表記と4件の再現手順リンクを照合し、同文書の未収録翻訳は336件から264件に減った。直前のAUv3と保存記録の再検証は通過した。 [置き換えの仕様](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-edit)

## 保存済みオートメーションの挿入と削除を4言語で参照できるようにする

developの `375f75e6` から、Parameter Catalogの読者版に保存点の挿入・削除の専用節を設け、空きTickと保持値の違い、条件付き保存、競合、Undo後の同期ビューを仕様本文と揃えた。4言語で25個のAPI・JSON表記と4件の再現手順リンクを照合した。同文書の未収録翻訳は438件から336件に減った。直前のAUv3試験と保存記録の再検証は通過した。 [挿入の仕様](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-insertion) · [削除の仕様](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#negotiating-a-persisted-removal)

## 時間指定レンダーとPCM取得の契約を4言語で読めるようにする

developの `2a96d7ac` から、Parameter Catalogの線形ランプ、時間指定オファーの照会、インライン上限を超えるPCMの3節を4言語の読者版に反映した。既存節を保持し、62件のAPI・JSONのインライン表記、3つの見出し参照先、参照試験へのリンクを各言語で照合した。Parameter Catalog全体の翻訳検査では438件が未収録。前回のAUv3とWindows・macOS記録の再検証は通過した。 [日本語の線形ランプ仕様](../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block)

## OSTF Toolsの保存と再起動の手順を4言語で更新する

developの `b08cfe9f` から、承認中の競合、操作結果の再取得、保存済みデバイスの照合、同じ保存版を開く2回の起動を収録する記録を、英語・日本語・スペイン語・簡体字中国語のガイドに反映した。4言語とも試験コマンドを保持し、ガイドの翻訳検査で未収録は0件だった。macOSの実AUv3と、Windows・macOSの記録をLinuxで再検証するCIが通過した。 [日本語の試験手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [AUv3 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47599898774/job/145925459254) · [保存記録の再検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47599898774/job/145925797418)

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

developの `21d5e8e3` から、開発記録1901〜2000を4言語の索引につないだ。日本語は原文、英語は作成時の検証記録を掲載した。スペイン語・簡体字中国語は各項目の要約と、同じコミットの検証記録へのリンクを掲載した。次は未生成の履歴ページと既存の参照先を照合する。 [履歴索引](PROGRESS.md)

## 最近の開発記録を4言語で復元する

developの `784500a1` から、既存履歴の番号を保ちながら指定した範囲だけを再生成できるようにし、記録2001〜2023を4言語の索引につないだ。Portable DSP、生成フレーズの試聴、Toolsの保存確認の記録を対象にした。過去の索引行は保持した。次は未生成の履歴ページを同じ手順で照合する。 [履歴索引](PROGRESS.md)

## Portable DSPの4言語マニュアルを揃える

developの `d87902be` から、バンドパス、ノッチ、ピーキングEQ、24ビットWAVとMCPの形式照会、OSTFP再生の説明を既存の4言語マニュアルに反映した。321件のコードブロックは各言語で原文と一致し、231件の原文アンカー、言語切り替え、351件のローカルリンクも確認した。既存の訳文を維持するマニュアルとして登録し、コードとアンカーの一致を全体検査で必須にした。直前のCIはWindows・macOS配布とPortable DSPが通過し、Ubuntuは全体の翻訳検査で止まった。全体収集では49,503件中14,365件が未収録。次は生成対象の進捗記録などを既存資料と照合する。 [Portable DSPマニュアル](../sdk/portable-dsp/README.md) · [Ubuntu配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47595295605/job/145910742462)

## SDKの4言語APIリファレンスを再生成する

developの `02e56c56` から、保存済みデバイスのオートメーション、生成Provider、拍子と候補検証に関する説明を補い、言語別APIリファレンスを再生成した。対象164ページの翻訳不足は0件で、公開API名、コード例、言語切り替えと63,331件のローカルリンクを照合した。操作別ガイドにはフリーズの6操作の短い説明を4言語で追加し、詳しい契約と実行例を原文へつないだ。直前のCIではPortable DSPとWindows・macOSの配布が通過し、Ubuntuはリポジトリ全体の翻訳検査で止まった。操作別ガイド全体の翻訳と開発履歴などの再生成は残る。次はPortable DSPマニュアルの既存訳と不足箇所を照合する。 [言語別APIリファレンス](../../../../sdk/reference/README.ja.md) · [Ubuntu配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47594242484/job/145907410127)

## Music Generation Engineの4言語資料を文書索引につなぐ

developの `2f07cc3a` から、Music Generation Engineの既存4言語版を同じ資料として登録した。生成側で言語ごとの原稿を重複収集しなくなり、翻訳カタログの不足件数は18,802件から15,946件になった。4言語索引、言語ボタン、共通アンカー10件と各ページのリンクを確認し、生成側のAPIリンクからも対応言語へ移動できることを検証した。全体検査には未収録翻訳、古いコード例、未生成の履歴ページが残る。次はカタログ収集結果を基に、生成対象の資料を順次復元する。 [設計資料](../../../MUSIC_GENERATION_ENGINE.ja.md)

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

developの `13dff15f` から、従来のリリースに収まらないノートがある場合に、選択範囲の最短ノートに合わせて試聴音源の共通リリースとアタックを調整する。Windowsの12件の試聴テストが通過した。6/8の第2小節に200フレームのベース音を置くと、アタックとリリースは各100フレーム。直接実行とMCPの90000フレームのWAVは全バイト一致し、終端以降の無音も確認した。既存のWAVハッシュは全て一致した。次は `portable-dsp-standalone` で短いノートの再現を確認する。 [試聴手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [前回のUbuntuパート試聴](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588490936/job/145889058506)

## 生成したフレーズのパートを選んで試聴する

developの `39614b13` から、通常の試聴とMCP試聴に `--part` を加えた。Windowsの11件の試聴テストが通過し、選択したパートが存在しない場合は出力を生成しなかった。テンポ変更を含む6/8の第2小節のベースだけを選び、ベロシティーを反映した90000ステレオフレームが両経路で一致した。全パートの通常・ベロシティー付きWAVは従来と同じハッシュだった。既存図の小節や各トラックの対応はソロ試聴にも使える。前回のUbuntu CIはベロシティー付き試聴を検証した。次は `portable-dsp-standalone` でパート指定付き試聴を確認する。 [試聴手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [前回のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588077514/job/145887749312)

## 試聴でノートのベロシティーを反映する

developの `b270a5d8` から、通常の試聴とMCP試聴に `--note-velocity` を追加した。Windowsで10件の試聴テストが通過した。テンポ変更のある6/8の第2小節を、すべてのベロシティーを64にして48 kHzのステレオPCM16にレンダーし、257フレームずつのMCPと4096フレームずつの直接実行で90000フレームが全バイト一致した。通常ゲインのWAVは従来のハッシュと一致した。オプションが触れるのは発音ゲインなので既存の小節図を使える。前回のLinux CIはWindowsとmacOSの保存デバイス証跡を両方再検証した。次は `portable-dsp-standalone` で同じ試聴を照合する。 [試聴手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [ToolsのLinux照合](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587740191/job/145887014969)

## 再起動後に保存済みデバイスとの対応を照合する

developの `b3569871` から、ネイティブ参照ホストの試験用一覧に、インスタンスが対応する保存済みチャンネルとデバイスのIDを載せる。`--require-device-bindings` 付きのWindows実VST3・CLAP試験で保存と再起動、Undoと証跡再検証が通過した。製品IDを維持したまま、保存先を共有、入れ替え、欠落させた再起動証跡を拒否した。前回のLinux CIはWindowsとmacOSの両方で作成コミットと検証ツールの一致を確認した。次は同じ製品を2台使うmacOSのAUv3試験とLinux再検証を確認する。 [前回のLinux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587477776/job/145886186704) · [検証手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## 公開した検証記録を作成コミットと照合する

developの `7884dc3a` から `--source-commit` を追加し、CIは双方で作成時のGit SHAを保存する。LinuxではそのSHAと実際に実行する検証ツールのファイル識別情報も照合する。Windowsの実VST3・CLAP参照で試験用SHAの記録と照合が通過し、異なるSHAや検証ツールのハッシュを差し替えた記録は拒否された。従来の記録も既定のモードで照合できた。前回のLinuxジョブはWindowsとmacOSから取得した両方の証跡を再検証した。次は今回のGit SHA付きCI結果を確認し、同じ手順を別実装のホストに適用する。 [前回のLinuxジョブ](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587252208/job/145885437189)
