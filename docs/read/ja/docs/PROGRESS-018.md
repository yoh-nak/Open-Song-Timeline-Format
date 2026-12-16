<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-018.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-018.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-018.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-018.md)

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

[記録一覧](PROGRESS.md) · 1701–1800

## 6/8の八分音符にキックとスネアを置く

developの1c2fde2aから、両SDKのRhythmで6/8のドラム8打を生成できるようにした。WindowsでJavaScriptとPythonの生成試験が27件ずつ通過。480 PPQの例ではSource Tick 1440にキック、2160にスネア、八分音符の全6か所にハイハットを再読込した。外部Providerは6/8を受け取り、範囲外の位置6は拒否された。両SDKの1388バイトのCoreは一致し、Validatorの診断は0件。正式リリースは保留。 [RhythmのAPI](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

次は6/8のMelodyで付点四分音符を2つ作り、各拍のTickとProvider文脈を照合する。

## 3/4と6/8の拍を同じ進行で聞き比べる

developの1d53efb5から、同じC・F・G・Cに3/4または6/8のクリックを付ける例を追加した。Windowsで試聴試験5件が通過。120 BPM、48 kHzで小節は各72000フレーム。3/4は小節内0・24000・48000、6/8は0・36000でクリックが鳴る。各モードの6秒のステレオWAVは257・4096フレームの処理単位で全バイト一致した。正式リリースは保留。 [試聴手順と拍の比較](../../../MUSIC_GENERATION_ENGINE.ja.md)

次はRhythm Generatorで6/8の八分音符位置0・3にキックとスネアを置き、両SDKのProvider文脈とノート保存を照合する。

## 固定6/8に1小節ずつコードを生成する

developのddfcee59から、両SDKで固定6/8の4小節にコードを生成できるようにした。WindowsでJavaScriptとPythonの生成試験が26件ずつ通過。481 PPQではProviderに1小節1443 Tickが渡り、保存後も6/8を保持した。960 PPQの例ではC・F・G・Cの開始は0・2880・5760・8640。両SDKの807バイトは一致し、Validatorの診断は0件。正式リリースは保留。 [6/8のHarmony API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

次は、同じ四分音符テンポでも異なる6/8と3/4の拍のまとまりを、独立DSPで聞き比べる例を検証する。

## 8音に対する128件のPitch Bendを測定する

developの49d14ee4から、CLAP参照ホストに密なベンドの測定を追加した。Windows x64のReleaseビルドで8件のCLAP試験が通過。48 kHzの256フレームに8音で計128件のベンドを送り、独立DSPとCLAPのステレオFloat32は一致した。2万回の測定で中央値とP99は独立DSPが26.2・130.7 µs、CLAPが43.9・308.1 µs。約5333 µsの周期を超えたのはそれぞれ9回と11回。正式リリースは保留。 [測定手順と値](../sdk/portable-dsp/README.md#measure-polyphonic-clap-bends)

次はオフラインHarmonyに固定6/8を追加し、拍子を保持したまま4小節の位置と長さを照合する。

## 独立CLAP音源でMIDI Pitch Bendを再生する

developの50e4d314から、単音と複音のCLAP音源にチャンネル別のPitch Bendを追加した。Windowsの参照ホスト4件、clap-validator 0.4.1の4件が通過。第1チャンネルの周波数を約493.88・440・392.00 Hzへ変え、第2チャンネルの440 Hzを保持した出力が独立DSPと一致した。最初の適合検査では複音のイベント展開で上限に達した。展開用の領域を事前に確保した後、全検査と複音の再検査3回が通過した。実DAWと密なベンドの処理時間は未検証。正式リリースは保留。 [独立CLAPの資料](../sdk/portable-dsp/README.md#clap-sine-pitch-bend)

次は密なベンドを処理する検証用のCLAPホストで、出力が一致することと処理時間を測定する。

## Coreの小数BPMからサンプル位置を正確に求める

developの8ceb273dから、CoreのSource Tickを分数のフレーム位置と整数のサンプル位置に変換する両SDKのAPIを追加した。既存のAudio Model用の積分を共用し、JSONに保存されたBPMを計算に使う。WindowsでJavaScript 121件、Python 108件、試聴例5件が通過。120.5 BPMの試聴例は両言語でフレーム11950・23900・35851・51851・67851になり、WAVは両言語と異なる処理単位で一致した。Core Validatorの診断は0件。正式リリースは保留。 [サンプル位置API](../sdk/API_REFERENCE.md#map-core-source-ticks-to-sample-frames)

次は独立Portable DSPの周波数変更を任意のCLAPアダプターへつなぎ、MIDI Pitch Bendの受信と音声を参照ホストで照合する。

## 両SDKで同じPitch Bend試聴用データを作る

developの60124564から、同じCoreをJavaScriptで読み、独立DSP用JSONを作る例を追加した。Windowsで5件が通過。120から90 BPMに変わる例と160 BPMで18112.5フレームを18112に丸める例は、Pythonとイベント値が一致した。JavaScriptの1024フレーム処理とPythonの257・4096フレーム処理でWAVは全バイト一致。JavaScriptの例は整数BPMに対応する。正式リリースは保留。 [両言語の試聴例](../sdk/portable-dsp/README.md#score-pitch-bend-audition)

次は現在の音声位相計算が使う元BPMトークンの積分を再利用し、小数BPMでも両SDKが正確にサンプル位置を求められる入口を作る。

## CoreのPitch Bendを独立DSPで試聴する

developのd476bf2cから、1音とそれを対象とするPitch Bendを読み、受信側の幅を上下2半音とした独立DSP用JSONを作る例を追加した。Windowsで3試験が通過し、Core Validatorの診断は0件。周波数変化はフレーム24000・36000・52000。48 kHzの測定は約440.024・493.870・392.012・440 Hzで、257・4096フレームの処理単位でWAVは全バイト一致した。正式リリースは保留。 [CoreからWAVまでの手順](../sdk/portable-dsp/README.md#score-pitch-bend-audition)

次は同じCoreをJavaScript SDKで読み、Pythonと同じイベントプログラム・WAVになることを照合する。

## ローカルMCPからノートの周波数を変える

developのd42d3a94から、単音・ディレイセンド・複音プールのローカルMCPが `note-frequency` を公開する。Windowsで新旧DLLを使い、独立WAV検査まで通過。3つの音源でフレーム3の周波数変更によりフレーム4のPCM16が−11585になった。旧DLLはイベントを一覧に出さず、実行要求を `invalid_request` で拒否してWAVを作らなかった。正式リリースは保留。 [ローカルMCPの資料](../sdk/portable-dsp/README.md)

次はOSTFのPitch Bendを読み、曲のTickを独立DSPのフレームに変換する試聴例を検証する。

## WAVのJSONプログラムで発音中の周波数を指定する

developのac3e2ae9から、3つのWAVプログラム記述に `note-frequency` を追加した。Windowsで新旧のライブラリを使った14件が通過。1・8フレームの処理単位で出力が一致し、フレーム2のPCM16は左右とも17378。旧DLLでは操作が一覧に現れず、要求した場合もWAVを作成せずに拒否した。正式リリースは保留。 [独立WAVプログラムの資料](../sdk/portable-dsp/README.md)

次はローカルMCPで同じ機能確認を行い、ツールの出力と旧DLLの拒否を検証する。

## 独立Pythonから発音中のノートを調律する

developの7300ffa4から、単音と複音のPython音源で `note-frequency` を使えるようにした。Windowsで単音10件、プール6件、既存WAV12件が通過。周波数を変える位置で処理を分割してもFloat32が一致した。旧DLLでは音声バッファーと発音状態を維持したまま拒否される。正式リリースは保留。 [独立Pythonのガイド](../sdk/portable-dsp/README.md)

次はWAVのJSONと機能一覧にこのイベントを追加し、新旧のライブラリで確認する。

## Cから発音中のノートを調律する

developのe1aa94e7から、従来のCイベントに `PORTABLE_DSP_C_SINE_NOTE_FREQUENCY` を追加した。Windowsでランタイム14件とインストール済みCの実行例1件が通過。単音と複音プールで周波数変更後のサンプルを照合した。新旧のDLLの公開関数40件は一致。旧DLLは種別4を拒否してバッファーと発音状態を保持した。正式リリースは保留。 [Cイベント宣言](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

次は独立Pythonから周波数を変更し、分割実行と旧DLLの拒否時の動作を照合する。

## 独立C++音源で発音中のノートの周波数を変える

developのb5167bf6から、発音中のノートに `note_frequency` を適用できるようにした。Windowsでランタイム14件とインストール済みC++の音源例4件が通過。48 kHzでフレーム1から12000 Hzを6000 Hzに切り替え、位相と立ち上がりを保った。フレーム1・2・5は左右とも0.500・0.530・−0.500。処理単位による差はなく、ポリフォニック試験では指定したボイスだけが変化した。正式リリースは保留。 [独立C++の周波数変更例](../sdk/portable-dsp/README.md#standalone-sine-note-frequency)

次は同じ操作を既存のC ABIに追加し、旧DLLの互換性と独立Cの出力を照合する。

## 別プロセスのProviderで和声的短音階を生成する

developのde211496から、両言語のローカルProvider例に `--harmonic-minor` を追加した。Windowsでプロセス間試験5件が通過。3/4とシード9を渡すと、エンジン版3の第7度を含む応答からAm・Bdim・G♯dim・Eを保存し、CoreのSHA-256が一致した。従来の既定出力、相関ID、サイズ上限、タイムアウトの試験も通過。正式リリースは保留。 [ローカルProviderの説明](../../../MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

次は独立DSPに戻り、発音中のノートの周波数をサンプル位置で変える操作を検証する。

## 4小節の編曲でGとG♯を聞き比べる

developのc19dc140から、両方の作曲例に和声的短音階を追加した。Windowsで相互試験6件が通過。各モードで両SDKのCoreが全バイト一致し、Validatorの診断は0件。第3小節のEmがEになり、リードの2音目がMIDI 67から68へ移った。ベースとドラムは同一。独立DSPで48 kHzのWAVを257・4096フレームの処理単位で比較して一致を確認した。2つのモード間の出力差はフレーム180002〜205712の範囲内だった。正式リリースは保留。 [4小節の作曲例](../../../MUSIC_GENERATION_ENGINE.ja.md#compose-four-bars-offline)

次は別プロセスのローカルHarmony Providerにこのモードを渡し、第7度の応答を両ホストで照合する。

## 和声的短音階のコードを生成する

developの1e76a11dから、両SDKのHarmonyリクエストに `harmonic-minor` を追加した。WindowsでTypeScriptビルド、JavaScript 120件、Python 107件が通過。Aの例を開き直すとAm・F・Bdim・Eになった。外部Providerの度数も同じ検査を通り、CaugとG♯dimの音程を照合した。既存の短調Keyと明示のScaleは保持し、衝突する音階は拒否する。両SDKが保存した1000バイトのCoreは完全に一致し、Validatorの診断は0件。正式リリースは保留。 [Harmonyの操作契約](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

次は4小節の作曲例からこのモードを選び、コードに応じて書き出されたノートとドラムの位置を比較する。

## ローカルMCPから発音中のノートのゲインを変える

developの6035bfe2から、単音・ディレイセンド・ボイスプールのツールが、対応するDLLで `note-gain` を公開する。WindowsのローカルMCPと別プロセスのWAV検査を新旧DLLで完走。新DLLの各ツールでフレーム3は−8192、フレーム5は8192だった。旧DLLは `note-choke` に対応し、ゲイン操作は `invalid_request` で拒否してWAVを作らなかった。正式リリースは保留。 [ローカルMCPの説明](../sdk/portable-dsp/README.md)

次はMusic GenerationのHarmonyに和声的短音階を加え、既存の調と音階との整合性を照合する。

## ゲインの変更をWAVのJSONプログラムで指定する

developのbdd982acから、`note-gain` をWAVレンダラーの3つの記述モードに追加した。Windowsで新旧3種類のライブラリを使い、12件が通過した。対応ライブラリのPCM16はフレーム1で8192、リリース中のフレーム5で4096。1フレームと8フレームの処理単位でWAVは全バイト一致した。旧ライブラリや不正なイベントではWAVを公開しない。正式リリースは保留。 [WAVプログラムの説明](../sdk/portable-dsp/README.md)

次はローカルMCPにも同じ対応確認をつなぎ、ツール一覧と実行結果を新旧ライブラリで比較する。

## 独立Pythonから発音中のノートのゲインを変える

developの1d9e5949から、単音とボイスプールで `SineEvent(..., "note-gain", ..., linear_gain=.25)` を使えるようにした。Windowsで単音8件、プール5件、既存WAV9件が通過。オプションの旧ライブラリを用いるWAV比較1件は今回の実行では省略。変更フレームで処理を分割してもプールのFloat32が完全に一致した。イベント追加前のDLLでは拒否後も音声と発音状態を保持した。正式リリースは保留。 [PythonのStandaloneガイド](../sdk/portable-dsp/README.md)

次は、ライブラリでゲイン操作を検証してから、WAVのJSON入力に使えるイベントとして公開する。

## Cから発音中のノートのゲインを変える

developの16c37610から、既存のCイベントの `kind` に `PORTABLE_DSP_C_SINE_NOTE_GAIN` を追加した。Windowsでランタイム14件とインストール済みライブラリを使う独立Cプロジェクト1件が通過。新旧のDLLで公開関数40件が一致した。旧ABI 1 DLLで新イベントを試すと拒否され、バッファーと音源状態を保持した。正式リリースは保留。 [Cのイベント宣言](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

次はPythonの独立音源とボイスプールで同じ操作を使い、処理単位を変えた場合と旧DLLを照合する。

## 発音中のノートのゲインをサンプル位置で変える

developの3950f536から、独立C++のSine VoiceとVoice Poolに `note_gain` を追加した。指定したノートの振幅を発音中に変更し、他の声部と発振器の位相を保持する。Windowsでランタイム14件とインストール済みC++サンプル3件が通過。実測はフレーム1・3・5で0.250・−0.250・0.125。従来の4小節の試聴WAVも全バイト一致した。正式リリースは保留。 [独立C++の実測例](../sdk/portable-dsp/README.md#standalone-sine-note-gain)

次はC ABIから同じイベントを送り、インストール済みCの例とDLLの公開シンボルを照合する。

## 主音とモードを指定して4小節を作る

developの4accfa17から、作曲例で `--key` と `--mode` を選べるようにした。Windowsのソースと隔離済みnpm・wheelで各5件が通過。D♭メジャーはD♭・B♭m・G♭・D♭、EナチュラルマイナーはEm・C・Am・Emになり、ルートの変化をMIDI音高で照合した。両SDKで各Coreが全バイト一致し、Validatorの診断は0件。既存の調と衝突する場合は出力を作らず、入力を保持した。正式リリースは保留。 [調を指定する作曲例](../../../MUSIC_GENERATION_ENGINE.ja.md#compose-four-bars-offline)

次は、独立C++ランタイムで発音中のノートだけにゲインを指定できるようにし、他の声部や位相への影響を照合する。

## 生成した2つのスコアを図で比較する

developのe942586bから、保存済みのCoreを読み、コードと3トラックのイベントを描く例を追加した。Windowsで2回生成したSVGが全バイト一致。両方のコード名8件、メロディーとベースの音名40件、ドラム72打を照合し、第2・第3小節のコードの違いを確認した。実際にレンダリングして表示を確認し、四言語の資料に掲載した。正式リリースは保留。 [比較図と再生成手順](../../../MUSIC_GENERATION_ENGINE.ja.md#compose-four-bars-offline)

次は4小節作曲例で主音とモードを選べるようにし、フラット系の調とナチュラルマイナーを照合する。

## 既定とシード付きの4小節を試聴する

developの206ed578から、試聴例に `--bars 4` を追加した。Windowsで試聴試験4件が通過。既定・シード付きとも、3パートの計112イベントを48 kHzの308571ステレオフレームに書き出した。各バージョンを257と4096フレームの処理単位で比較し、WAVが全バイト一致した。各小節の末尾1フレームはPCM16で無音。正式リリースは保留。 [4小節をWAVにする手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars)

次は、実際に生成した2つのCoreからコード・メロディー・ベース・ドラムの位置を読み、変わった小節を図で比較する。

## コード進行から4小節をオフラインで編曲する

developの7204ddfdから、Harmonyが生成したコードを保存し、その位置とルートをMelody・Bass・Rhythmに渡す例を追加した。関連試験4件はWindowsでソースと隔離済みnpm・wheelのそれぞれで通過。既定ではC・F・G・C、`--seed 4 --ending plagal` ではC・Dm・F・C。どちらも両SDKでCoreが全バイト一致し、Validatorの診断は0件。最後のドラムクリップを無効にした場合は途中結果を出さず、入力も保持した。正式リリースは保留。 [4小節の作曲例と処理図](../../../MUSIC_GENERATION_ENGINE.ja.md#compose-four-bars-offline)

次は、同じ4小節を独立Portable DSPで試聴できるようにする。

## 独立DSPで設計した係数をOSTFでも使う

developの6e83bd5dから、独立ライブラリで設計した20 Hzの一次ハイパスを既存の `biquad` ノードに入れる例を追加した。Windowsで48 kHzのステレオ4800フレームを処理し、両SDKのFloat64出力は全バイト一致。Float32に丸めた出力はC ABIの独立Biquadとも全バイト一致した。2回の実行でOSTFPと前後のPCMが一致し、Validatorの診断は0件。正式リリースは保留。 [連携例と処理図](../sdk/portable-dsp/README.md#high-pass-biquad-project)

次は、Harmonyの4小節を生成してから、そのコードをもとにMelody・Bass・Rhythmをまとめて作る例を続ける。

## 制作セッション付きOSTFPに3/4のPhraseを保存する

developの0567f4b9から、ルーティングを含む3/4の入力サンプルを追加した。Windowsの生成試験がJavaScriptとPythonで24件ずつ通過。保存後はSource Tick 1440に始まるメロディー3音、ベース2音、ドラム9打を再読込し、全3トラックのマスターへのルート、添付の `settings.txt`、ZIP内のパスを照合した。両SDKのOSTFPは6219バイトで一致し、入力・出力のValidatorの診断は0件。正式リリースは保留。 [3/4のOSTFPサンプル](../../../../examples/sdk/phrase-routing-waltz.ostfp)

次は独立ライブラリで得た一次ハイパス係数を既存のPortable DSP Biquadノードに渡し、ネイティブと両SDKの処理結果を照合する。

## ドラムの確認音を加えて3パートを試聴する

developの9ced72a1から、`--drum-cues` でSound Slot IDに対応する確認音を追加できるようにした。Windowsで試聴試験3件が通過し、3/4の2小節のドラム18打をサンプル位置と照合した。メロディー6音・ベース4音・ドラム18打を含む48 kHzのステレオWAVは、257と4096フレームの処理単位で全バイト一致した。割り当てのないSound Slotは出力を作る前に拒否する。前工程のnpm・wheelを隔離したローカル検証も通過した。正式リリースは保留。 [ドラムの試聴例](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-three-parts-with-drums)

次は、3/4のPhraseを制作セッション付きのOSTFPに反映し、ミキサーのルートと素材の保存結果を照合する。

## 固定3/4の2小節を生成して試聴する

developのc02091d1から、表示用の小節番号が1の3/4スコアを追加した。Windowsの2小節生成試験と試聴試験で、既存の4/4と新しい3/4を確認。3/4では両SDKが同じCoreを保存し、Validatorの診断は0件。音程のある2パートを48 kHzでレンダリングすると第2小節は77143フレームから始まり、全体は154286フレームだった。257・4096フレームの処理単位でPCM16ステレオWAVが全バイト一致した。正式リリースは保留。 [3/4の入力スコア](../../../../examples/sdk/phrase-two-bars-waltz.ostf)

同じ2小節生成試験を、作業ツリーのSDKを外して個別にインストールしたnpmパッケージとPython wheelでも実行し、2件の成功を確認した。

次は、生成されたドラム3スロットにデモ用の音を明示的に割り当て、3パートを一緒に確認できる試聴例を作る。

## 固定3/4のドラムを生成し、3パートを一度に保存する

developの2c89650aから、固定3/4で八分音符6枠のRhythmと、Melody・Bass・RhythmをまとめるPhraseに対応した。WindowsでJavaScript 118件とPython 105件が通過。480 PPQの例を読み直すと、Source Tick 1440にメロディー3音、ベース2音、ドラム9打が始まる。範囲外の8分音符位置6は拒否した。両SDKの出力Coreは2134バイト、スコアのみのOSTFPは2759バイトでそれぞれ一致し、両Validatorの診断は0件。ルーティングを含む3/4のプロジェクトは今回未確認。正式リリースは保留。 [Rhythm API](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Phrase API](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

次は固定3/4の2小節を続けて生成し、Portable DSPでの試聴まで接続する。

## 固定3/4のBassに2つのノートを置く

developのe933b2e8から、480 PPQでルートを1440から2400、第5音を2400から2880に置く例を追加した。WindowsでTypeScriptビルド、JavaScript 117件、Python 104件が通過。外部Providerが2枠に音高を割り当てることと、3枠の応答が拒否されることを確認した。両言語のCoreは970バイトで一致し、Validatorの診断は0件。正式リリースは保留。 [Bass APIと実行例](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

次は同じ固定3/4で、既存のドラムキットを使うRhythmを生成できるようにする。

## 固定3/4のメロディーを既存クリップに生成する

developの464734a5から、Melodyは固定3/4で1拍に1ノートを提案できるようになった。WindowsでJavaScript 116件とPython 103件が通過。960 PPQの例では、Source Tick 2880・3840・4800にド・ミ・ソが入り、クリップ内の開始位置は480・1440・2400。Providerの3つの音高選択を受理し、4つ渡された場合は拒否した。両言語のCoreは1039バイトで一致し、Validatorの診断は0件だった。正式リリースは保留。 [Melody APIと実行例](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

次は固定3/4のBassで、ルート音を2拍、5度を1拍に置くレシピを検証する。

## 固定3/4をローカルHarmony Providerに渡す

developのd228c51cから、JavaScriptとPythonのホスト例に `--waltz` を追加した。Windowsで4件のProvider試験が通過。試験用ワーカーは960 PPQ、1小節2880 Tick、シード9を確認した。付属ワーカーでも両ホストが、0・2880・5760・8640にC・Dm・F・Gを保存し、CoreのSHA-256が一致した。正式リリースは保留。 [Providerの実行例](../../../MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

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

developの8f99b9e1から、Pythonで独立Cライブラリに係数を問い合わせ、既存のBiquadに渡せるようにした。Windowsの新DLLで試験6件が通過し、4800フレームのFloat32出力は257と1024フレームの処理単位で一致した。旧DLLでは追加関数がない旨を報告し、係数を直接渡す従来の処理は通過した。旧DLLの試験は5件通過、1件は対象外。正式リリースは保留。 [Pythonバインディング](../../../../sdk/portable-dsp/examples/c-api/portable_dsp_biquad.py)

次は独立PCM16 WAVコマンドでカットオフを指定し、ファイルの読み書きとブロック間の連続性を検証する。

## 独立C APIから一次ハイパスを設定する

developの492ff6beから、Cで一次ハイパスの係数を取得し、既存のBiquadへ渡せるようにした。Windowsでネイティブ試験14件とインストール済みのC使用例が通過。不正な指定では出力の係数が保持された。DLLの公開関数は従来の39個を保持し、追加は1個。ABI 1の範囲で、ほかの環境での確認は未実施。正式リリースは保留。 [C APIの呼び出し方](../sdk/portable-dsp/README.md#streaming-dc-block)

次は独立Python使用例から係数を取得し、現在と従来の両方のDLLで動作を確認する。

## ストリーミング音声のDC成分を抑える

developの73939c58から、既存のBiquadで使える一次ハイパスの係数設計を独立C++ APIに追加した。WindowsのClang 23.1.6でネイティブ試験14件と、インストール済みライブラリを使う例が通過。48 kHz、カットオフ20 Hzで一定のステレオ入力を処理し、100 ms後の左右は約8.73×10⁻⁷と−4.36×10⁻⁷だった。257と1024フレームの処理単位で全サンプルが一致した。仕様上のDSPグラフには変更を加えていない。ほかのツールチェーンでの確認は今後の工程。正式リリースは保留。 [C++の使用例](../sdk/portable-dsp/README.md#streaming-dc-block)

次は係数設計をC ABIの追加関数で公開し、既存のBiquad処理でそのまま利用できることを確認する。

## 3/4のHarmonyを独立Portable DSPで試聴する

developの0b27a57eから、3/4の第2小節の途中で120 BPMから90 BPMに変わる試聴例を追加した。Windowsで試聴例の試験4件が通過。48 kHzで開始フレーム0・72000・156000・252000を確認し、インストール済みのC ABIで348000フレームのPCM16ステレオWAVを生成した。257と4096フレームの処理単位で全バイトが一致した。他環境での試聴は未確認。正式リリースは保留。 [WAVの再現手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-generated-harmony)

次は独立ランタイムのストリーミング向けDC除去を調査し、WAV全体の平均を引く既存処理との用途の違いを確認する。

## 固定3/4のHarmonyを4小節生成する

developの7bb0c278から、Harmony生成はSource Tick 0の拍子を読み、固定3/4または4/4の小節を4つ使う。WindowsでTypeScriptビルド、JavaScript 115件、Python 102件が通過。480・960 PPQでコードの長さと保存後の位置を照合し、途中で拍子が変わるケースと小節先頭からずれる依頼を拒否した。両言語の `--waltz` の例で、960 PPQの0・2880・5760・8640にC・F・G・Cを再読込した。Melody・Bass・Rhythm・Phraseは固定4/4の範囲。正式リリースは保留。 [Harmony API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

次は3/4のコード進行を独立Portable DSPで試聴し、処理単位を変えてもWAVのバイト列が一致することを確認する。

## 生成位置と表示用の小節番号を分ける

developの7e334414から、継承するComplete Manual第26節に合わせ、Harmonyと各パートの生成位置をSource Tick 0から計算した。WindowsでTypeScriptビルド、JavaScript 114件、Python 101件が通過。小節番号を1に設定したCoreで、Harmonyは0、Phraseの3パートは1920に生成され、1 Tickずらした依頼は拒否された。生成済みCoreを読み直して小節番号も保持されたことを確認した。API索引と対象の4言語版も検証した。他環境での実行は未確認。正式リリースは保留。 [生成位置と小節番号](../../../MUSIC_GENERATION_ENGINE.ja.md#generation-bar-numbering)

次はHarmonyの四小節生成を固定3/4へ拡張し、既存の4/4と照合する。

## 両言語のホストからローカルProviderへシードを渡す

developの91b85cc9から、JavaScriptとPythonのホスト例で `--seed 9` を指定し、同じワーカーにシードを渡せるようにした。WindowsでProvider試験3件が通過。両方の出力はC・Dm・F・Gで、CoreのSHA-256も一致した。シードを省略した従来例と、相関ID不一致などの拒否も確認した。正式リリースは保留。 [ローカルProviderの実行例](../../../MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

次は生成時の拍子の対応を広げる前に、`barOrigin` の扱いを修正する。継承仕様のComplete Manual第26節では表示用の小節番号を表すが、Windowsの両SDKで `barOrigin: 1` のときにSource Tick 0が拒否され、1が小節の先頭として受理される不一致を再現した。

## Harmonyのコード進行をシードで選ぶ

developの726c1ccfから、Harmonyの依頼とProviderの入力に任意の32ビットシードを追加した。Cメジャーの `--plagal-ending --seed 4` はC・Dm・F・C。WindowsでJavaScript 113件とPython 100件が通過し、TypeScriptの追加確認で負のゼロから0への正規化も照合した。同じ設定のCoreは両SDKで879バイトが一致、Validatorの診断は0件。既存OSTFPでも同じ進行を再読込できた。両SDKで不正なシードと採用時の不一致を拒否した。Coreの保存形式は従来どおり。正式リリースは保留。 [シード指定の使い方](../../../MUSIC_GENERATION_ENGINE.ja.md)

次はローカルの別プロセスProviderへもシードを渡し、2言語のホストが同じ結果を確認できるようにする。

## tanh処理前後を独立WAV検査で照合する

developの26ae1c00から、ローカルMCPのtanh処理と独立WAV検査をつなげた。Windowsで新DLLとハードクリップのみの旧DLLを使う試験が通過した。新DLLの処理結果は、3フレームを2と1フレームの窓で比較できる。最初の窓の左ピークは約0.74985、RMSは約0.63378で、WAVから読んだPCMで照合した。元WAVは全バイト一致。GitHub Actions 47486504937で前工程のDSP・CLAPジョブを確認した。正式リリースは保留。 [独立検査の例](../sdk/portable-dsp/README.md#compare-standalone-tanh-saturation)

次はMusic Generation EngineのHarmonyで、同じシードから同じ候補を生成し、候補の採用時にもシードを照合する。

## ローカルMCPにtanhサチュレーションを追加する

developの2a6b768dから、インストール済みライブラリが提供する場合に `portable_dsp_wav_tanh_saturation` を公開した。Windowsでtanh対応・ハードクリップのみ・両方を備える前の3種類のDLLを使って試験した。新しいtanh経路は、処理単位を変えた直接CLIと全バイト一致。旧ライブラリでの非公開、不正な上限の拒否、既存WAVの非上書きも確認した。正式リリースは保留。 [MCPの呼び出し例](../sdk/portable-dsp/README.md#standalone-tanh-saturation-over-mcp)

次はtanhの出力を独立WAV検査につなぎ、ピークとRMSをPCMの実測値と照合する。

## tanhサチュレーションをPCM16 WAVに適用する

developの9beb5812から、独立tanh処理をPCM16 WAVに適用するCLIと機械可読の説明を追加した。WindowsでtanhのWAV試験2件、既存ハードクリップWAV 3件、ローカルMCPの回帰試験が通過した。設定drive 2、ceiling 0.5、mix 0.5で±20,439・±10,335・±5,834を測定し、1と2フレームの処理単位で全バイトが一致した。tanhを備える前のDLLや不正な混合比ではWAVを作らなかった。正式リリースは保留。 [tanh WAV CLIの手順](../sdk/portable-dsp/README.md#standalone-tanh-saturation-wav)

次は、ライブラリが対応する場合にだけローカルMCPからtanhのWAV処理を利用できるようにする。

## ハードクリップとtanhの入出力を図で比較する

developの686ed2a8から、同じインストール済みFloat32ライブラリで−1〜＋1の257点を実測し、原音・ハードクリップ・tanhのSVGを作成する手順を追加した。入力0.25はハードクリップで0.375、tanhで約0.315398544だった。tanhの独立した指数式との最大絶対誤差は約2.97×10⁻⁸。Windowsで同じSVGを2回生成して全バイト一致、3本の曲線に各257点を確認した。5つのREADMEから図へのリンクを照合し、レンダリングも確認した。正式リリースは保留。 [実測カーブと再現コマンド](../sdk/portable-dsp/README.md#measured-saturation-curves)

次は既存のPCM16処理を再利用して、tanhのWAV CLIと機械可読の入出力を追加する。

## 独立Pythonからtanhサチュレーションを使う

developの6baa8c43から、Pythonの `TanhSaturator` を追加した。Windowsで新旧のインストール済みDLLを使い、tanh 3件・ハードクリップ3件・WAV 3件が通過した。作例の設定で入力±0.25に対して約±0.315398544を確認。旧DLLではtanhを利用できないことを通知し、ハードクリップは実行できた。GitHub Actions 47485400039の独立DSPとCLAPジョブも成功している。全資料チェックには別途未翻訳が残る。正式リリースは保留。 [Pythonの利用方法](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

次は同じインストール済みライブラリで両処理の入出力を測り、カーブをSVGで比較できるようにする。

## 独立C APIからtanhサチュレーションを呼ぶ

developの0ba6b21eから、`portable_dsp_c_process_tanh_saturation` をABI 1へ追加した。WindowsでネイティブCTest 14件と、独立インストールしたCのCTest 1件が通過。入力±0.25の対称性、空バッファーの扱い、非有限値を含むときの入力保持を確認した。既存の38公開関数を維持し、新関数だけを追加した。正式リリースは保留。 [Cで使う手順](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

次はPythonから実行し、インストールしたハードクリップとtanhの入出力カーブを実測する。

## 独立C++ライブラリにtanhサチュレーションを追加する

developの158df102から、ウェット信号にtanhカーブを適用し、原音の混合比を指定できる処理を追加した。Windows Clang 23.1.6でネイティブCTest 14件、独立インストールしたハードクリップとtanhのCTest 2件が通過。tanhのステレオ試聴用サンプル値は±0.7498323、±0.3153985、±0.1780293だった。同一ビルド内の分割処理、チャンネル別のバッファー、非有限値を含むときの処理停止も確認した。正式リリースは保留。 [C++の設定と実行例](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

次は独立tanh処理をC ABIに追加し、既存の利用側との互換性を照合する。

## ハードクリップ前後のピークとRMSを別のツールで比較する

developの116936e7から、ハードクリップで作ったWAVを別プロセスの検査ツールに渡し、同じフレーム範囲のピークとRMSを返す作例を追加した。Windowsで新旧DLLのローカルMCP試験が通過。新DLLのステレオ試験では先頭2フレームの左ピークが1.0から0.75、RMSが0.790569から0.637377に変化し、最後の1フレームも別窓で比較した。元WAVは全バイト一致。GitHub Actions 47484790251では直前のPythonバインディングを含む3 OSの独立DSPジョブが通過した。正式リリースは保留。 [処理・計測の実行例](../sdk/portable-dsp/README.md#compare-standalone-hard-clip)

次はFloat32の入出力検証と原音の混合処理を再利用し、独立C++のtanhサチュレーションを追加する。

## ローカルMCPからハードクリップを呼ぶ

developのe75a9e06から、独立Cライブラリがハードクリップを提供する場合に、ローカルMCPの `portable_dsp_wav_hard_clip` が使えるようになった。Windowsで新旧3種類のDLLを試し、新DLLは処理単位を変えた直接CLIと同じWAVとメタデータを返した。不正な上限、既存ファイルの上書き拒否、旧DLLでツールを公開しないことも確認した。正式リリースは保留。 [ローカルMCPによる呼び出し](../sdk/portable-dsp/README.md#standalone-hard-clip-over-mcp)

次は処理前後を独立のWAV検査ツールに渡し、ピークとRMSの変化を照合する。

## PCM16 WAVにハードクリップをかける

developのfb5bc8afから、PCM16 WAVを独立Portable DSPでハードクリップし、設定と結果をJSONで確認できるCLIを追加した。WindowsでWAV試験3件と基礎ラッパー試験3件が通過した。drive 2、ceiling 0.5、mix 0.5で±24,576・±12,288・±6,144のサンプルが、1・2・4,096フレームの3種類の処理単位で一致した。途中で切れたWAVを拒否した場合の出力なし、元ファイルの保持、既存出力の非上書きも確認した。正式リリースは保留。 [WAV CLIの使い方](../sdk/portable-dsp/README.md#standalone-hard-clip-wav)

次は、インストール済みライブラリに該当関数がある場合だけ、この処理をローカルMCPの機能一覧に出す。

## 独立Pythonからハードクリップを使う

developの675b2d3fから、Python標準ライブラリだけでインストール済みPortable DSPのハードクリップを呼ぶ例を追加した。Windowsのハードクリップ3件・ゲイン4件が通過した。Float32バッファーの指定部分だけが変わり、不正な入力では書き換えず、既存DLLでは関数がないことを明示して、従来のゲインは使えた。正式リリースは保留。 [Pythonの利用例](../sdk/portable-dsp/README.md#standalone-hard-clip)

次はPCM16 WAVを処理するCLIを追加し、同じ処理の出力と説明を外部ツールから利用できるようにする。

## 独立C APIにハードクリップを追加する

developの4e14884cから、Cの `portable_dsp_c_process_hard_clip` を追加した。WindowsでネイティブCTest 13件と、独立インストールしたCコンシューマーのCTest 1件が通過した。ステレオ出力、不正な上限、非有限値を含むときの入力保持を確認した。既存の37公開関数を維持し、新関数だけを追加した。ABIは引き続き1。PythonバインディングとホストCIは別途確認する。正式リリースは保留。 [C APIと設定](../sdk/portable-dsp/README.md#standalone-hard-clip)

次は独立Pythonラッパーから呼び出し、旧ライブラリの扱いとバッファー境界を確認する。

## 独立Portable DSPでウェット信号をハードクリップする

developのa5cc9622から、ドライブ、ウェット上限、原音との混合を指定できるC++処理を追加した。WindowsのClang 23.1.6でネイティブCTest 13件と、インストールしたライブラリを使う単体C++のCTestが通過した。しきい値、ブロック分割、チャンネル別の入出力、非有限値を含むときの入力保持を確認した。試験例の設定では入力±1が±0.75になった。別途、参照リンク再生成後のGitHub Actions 47483668296で3 OSの独立SDKパッケージ試験が成功した。Ubuntuの全資料チェックには未翻訳項目が残る。正式リリースは保留。 [ハードクリップの利用手順](../sdk/portable-dsp/README.md#standalone-hard-clip)

次は同じ処理をC ABIから利用できるようにし、既存エクスポートとの互換性を照合する。

## 生成した2小節のメロディーとベースを試聴する

developの5542fba9から、生成後のCoreのリード8音・ベース6音をサンプル位置に変換し、独立Portable DSPでWAVにする作例を追加した。112 BPMで2小節目は102,857フレームから始まり、48 kHzステレオPCM16で全205,714フレーム。257・4,096フレームの処理単位で全バイトが一致し、各小節末は無音だった。WindowsでHarmonyとPhraseの試聴テスト5件が通過し、空のCoreでは出力しないことを確認した。実DAWと他のOSは未検証。正式リリースは保留。 [2パートの試聴手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-generated-phrase)

次は独立Portable DSPのハードクリップを実装し、Float32のしきい値と分割処理を検証する。

## MCPがライブラリごとに即時停止を公開する

developのfeb5940cから、ローカルMCPの単音・ディレイセンド・複音のツールが、共有ライブラリの実際の停止動作を調べて `note-choke` を公開する。Windowsで新DLL、停止イベント追加前の複音DLL、単音のみの旧DLLを照合した。新DLLの3ツールはフレーム3から無音のPCM16を返し、旧DLLではスキーマに出さず、要求を `invalid_request` としてWAVを作らず拒否した。リモート接続、実DAW、他OSは未検証。正式リリースは保留。 [ローカルMCPの利用手順](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

次は再生成後の配布CIを確認し、生成したPhraseのメロディーとベースを独立Portable DSPで試聴する作例を進める。

## Phrase APIリファレンスから2小節の実行例を開く

developの8e306e67から、JavaScript・TypeScript・PythonのPhrase APIリファレンスと4言語版を再生成した。作例の追加後、CIでは索引に残っていた旧サンプルへのリンクを検出していた。ローカルでAPI索引の照合と、対象168ページ・195図・2,538翻訳項目の検証が通過した。このコミットのホストCIは確認待ち。正式リリースは保留。 [2小節の作例](../../../MUSIC_GENERATION_ENGINE.ja.md#sequence-two-phrase-bars)

次はMCPの機能一覧を、共有ライブラリが実際に処理できる即時停止イベントに合わせる。

## WAVの発音プログラムで即時停止を使う

developの715593a5から、発音JSONの `note-choke` をWAV出力に反映し、`--describe LIBRARY` で実際の共有ライブラリが処理できるイベントを確認できるようにした。WindowsのWAV試験10件と既存MCP回帰が通過した。新DLLではフレーム3から停止し、旧DLLを指定した説明は従来のイベントだけを表示し、処理を拒否したときもWAVを作らなかった。MCPでの動的公開は後続。2小節作例を追加した後のCIでは参照索引の再生成が必要と判明した。正式リリースは保留。 [WAVの利用手順](../sdk/portable-dsp/README.md#sine-voice-program-wav)

次は新しい作例を含めてAPI参照を再生成し、続けてMCPの機能一覧にライブラリごとの対応を反映する。

## 独立Python音源からノートを即時停止する

developの5154f817から、Pythonの `SineEvent` に `note-choke` を追加した。Windowsで単音6件・複音4件・既存WAV 8件が通過した。リリース中の音を指定フレームで止め、1ボイスのプールでは同じフレームで次の音を鳴らせることを確認した。旧ABI 1 DLLは出力を変更せずに拒否し、その後は従来のノートで処理を続けられた。WAVのJSONとMCPでのイベント公開、CLAPへの接続は後続。正式リリースは保留。 [独立Pythonの利用手順](../sdk/portable-dsp/README.md#python-sine-voice)

次は、別途インストールされた共有ライブラリがこのイベントを扱えるかを、利用中の音源に触れずに判定できるようにする。

## インストール済みSDKで2小節の作例を検証する

developのd2fd1badから、2小節の実行例をnpmパッケージとPython wheelの独立インストール先で動かす試験を配布検証に追加した。Windowsのローカル配布検証は最後まで通過し、出力バイトの一致と2小節目が失敗したときの出力停止を確認した。前工程のGitHub Actions 47481816902ではWindows CLAP検証と3 OSの独立SDKパッケージ試験が成功した。今回追加した作例のホストCIは結果待ちで、Ubuntuの全資料チェックには別途未翻訳項目が残る。正式リリースは保留。 [CIの結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47481816902)

次は独立Portable DSPのPythonラッパーでノート即時停止を検証する。

## C ABIからもノートを即時停止する

developのc5acbae0から、Cの単音・複音音源に `PORTABLE_DSP_C_SINE_NOTE_CHOKE` を追加した。WindowsでネイティブCTest 12件とPythonの既存WAV試験8件が通過した。Cの例で指定位置からの無音化、同じフレームでの空きボイス再利用、ゲインが0以外の入力の拒否を確認した。新旧DLLの公開関数37個は一致した。以前のDLLは新イベントを出力を書き換えずに拒否し、更新版では3フレーム目から停止した。PythonラッパーとCLAPアダプターへの接続、他OSの検証は後続。正式リリースは保留。 [Cで音源を使う手順](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

次は独立Pythonラッパーに同じイベントを追加する。

## 独立C++音源にノートの即時停止を追加する

developのf3e9f611から、音源の `note_choke` で指定したノートを発音中・リリース中ともサンプルフレーム単位で即座に止められる。プールは空いたボイスを同じフレームの後続イベントで再利用する。WindowsのClang 23.1.6でC ABIの既存例を含むCTest 12件が通過し、停止位置、別IDの扱い、不正入力時の保持、1ボイスの再利用を確認した。C ABIとCLAPでの即時停止、他OSの結果は別工程。正式リリースは保留。 [独立C++ APIの使い方](../sdk/portable-dsp/README.md#sine-voice-pool)

次は既存のC ABIと互換性を保ったまま、このイベントを追加する。

## 1小節のPhraseを2小節のアレンジにつなぐ

developの14891bd2から、CとFの小節を順に生成するCore用の実行例を追加した。各小節のリード・ベース・ドラムは別の空クリップに入り、1小節目の検証済みCoreから2小節目を生成する。Windowsで両SDKの出力は4,311バイトで一致し、Core Validatorは診断0件。両言語を使う試験2件で、合計38イベントの位置と、2小節目の無効なクリップでは途中のCoreが出力されないことを確認した。複数小節のOSTFPトランザクションとライブ外部Providerは別工程。正式リリースは保留。 [2小節の実行例](../../../MUSIC_GENERATION_ENGINE.ja.md#sequence-two-phrase-bars)

次はWindowsのCLAP・SDK配布CIを確認し、2小節の作例を独立インストールしたSDKでも検証する。

## WindowsのCLAPビルドとHarmonyの改行別照合を修正する

developのcebae3aeで、GitHub ActionsのUbuntu・Windows・macOSの独立WAVジョブがすべて成功した。以前のWindows CIで見つかったCLAP参照ホストのコンパイル失敗は、Windowsヘッダーのマクロ展開を無効にして修正した。手元のWindows ClangでCLAP CTest 8件と、8ボイス音源の独立検証33件が通過し、独立検証は11件スキップ、警告0件。Harmonyのバイト照合は、改行を保存するSDKの動作に合わせ、LFの879バイトとCRLFの895バイトを両方確認するようにした。JavaScriptとPythonの対象試験は各17件通過した。修正後のホストCIは確認中。別の全言語資料チェックには未翻訳項目が残る。正式リリースは保留。 [独立WAVのCI結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47481581072)

次は修正後のWindowsの結果を確認し、1小節のPhrase候補を複数小節に安全につなぐ条件を既存APIで調べる。

## WindowsとmacOSのCIで単体ZIPからWAV合成を検証する

developの0b07f9d5から、WindowsとmacOSにも単体ソースZIPを展開し、インストールしたC ABIでWAV合成を検証するジョブを追加した。Windowsの手元環境ではClang 23.1.6とMinGW向けDLL名を使い、ワークフローと同じ工程で8件が通過した。GitHub Actionsの47479999418では既存Ubuntuの単体ZIP・WAV・MCPジョブの成功を確認した。追加したホスト側MSVC・macOSは結果待ち。別のWindows CLAP検証では `windows.h` を含む参照ホストの `std::min` 3箇所でコンパイルに失敗している。正式リリースは保留。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47479999418/job/145548411275)

次は `sdk/portable-dsp/examples/clap/host_test.cpp` のWindowsビルドを修正し、GitHub ActionsのWAVとCLAPの結果を確認する。

## WAV合成のイベント領域をブロック単位で確保する

developのdd5d55d7から、独立Portable DSPのWAVレンダラーが発音イベントの最も多いブロックに合わせてネイティブ領域を確保するようにした。Windowsで、分散した1,024イベントが4,096バイトでは旧実装で拒否されることを再現した。修正後は16と64フレームの処理単位で期待どおりのPCMが一致し、同じイベントを1ブロックに詰めると出力を作らず拒否した。WAVテスト8件とローカルMCPの回帰試験が通過した。2種類の試聴WAVも4,096バイトで以前と同じSHA-256になった。他のOSと実DAWは未検証。正式リリースは保留。 [独立DSPのWAV合成手順](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

次は各OSのCIでインストール済みPortable DSPから同じWAV試験が実行されているかを調べ、未設定の箇所を補う。

## 終止形と調を選んでPortable DSPで試聴する

developの9438ecedから、試聴サンプルに `--ending` と `--mode` を追加した。Windowsの試聴テスト3件が通過し、独立Portable DSPのC ABIでC・Am・F・CとAm・F・Dm・Amをそれぞれ48 kHz、8秒のステレオPCM16 WAVにした。各WAVは257と4,096フレーム処理で全バイト一致し、全小節末で無音を確認した。既定のC・F・G・Cも以前と同じSHA-256だった。旧手順の4,096バイト制限ではこの環境のプール初期化が失敗したため、動作確認した65,536バイトに手順を更新した。他のOSと実DAWは未検証。正式リリースは保留。 [試聴の再現手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-generated-harmony)

次は `sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py` で、1ブロックに実際に集中するイベント数を求め、長く疎な発音プログラムを同じメモリ制限で処理できるようにする。

## 和声候補で下属和音から主和音に着地する

developの4225d969から、Harmonyの `ending` に `plagal` を追加した。内蔵の進行はCメジャーでC・Am・F・C、AナチュラルマイナーでAm・F・Dm・Am。内蔵・カスタムProviderとも、候補生成時と適用時に第3小節の下属和音、第4小節の主和音を確認する。WindowsでTypeScriptのビルドとJavaScript 112件、Python 99件が通過した。両SDKのCore出力は879バイトで一致し、Validatorの診断は0件。既存OSTFPの実行例でも両言語で同じ和音と位置を再読込した。ライブAI接続と実DAWは未検証。正式リリースは保留。 [和声生成の手順](../../../MUSIC_GENERATION_ENGINE.ja.md)

次は `examples/sdk/preview-generated-harmony.py` で終止形とモードを選び、独立Portable DSPのWAVで聴き比べられるようにする。

## 単体ソースZIPからCLAPのビルドまで検証する

developの7b9e8d47から作った単体ZIPは107ファイル。収録ファイルのチェックサムとREADMEの31種類のローカルリンクを展開先で照合した。Windowsでチェックアウト外のソースからライブラリと任意のCLAPモジュールをビルドし、ライブラリ11件、CLAP 8件のCTestが通過した。Ubuntuの独立ビルドCIも、作業ツリーのコピーから単体ZIPの生成・展開・チェックサム照合へ切り替えた。変更後のUbuntu CIは未確認。正式リリースは保留。 [単体ZIPとビルド手順](../sdk/portable-dsp/README.md)

次はMusic Generation Engineの和声候補に、既存の終止指定と互換性を保ちながら下属和音から主和音に着地する終止を加える。

## Portable DSPの単体ソースZIPを作る

developの9ee7d19fから、`python tools/package_source.py --portable-dsp` でコミット済みPortable DSPのソース、MITライセンス、実行例を単体ZIPにまとめられるようにした。同じコミットから2回作ったZIPのハッシュは一致。Windowsでチェックアウト外へ展開し、ライブラリCTest 12件、独立C++のCTest 8件、独立CのCTest 1件が通過した。同じコミットの既存 `--edition` ZIPも変更前のパッケージャーと全バイト一致。単体READMEのローカルリンク38件を照合した。今回の作成先はローカルのみ。正式リリースは保留。 [単体ビルドの手順](../sdk/portable-dsp/README.md)

次はこの変更を含むコミットから単体ZIPを作り直し、READMEに含めたFIR図もアーカイブ内だけで読めることを確認する。

## テンポが途中で変わるコード進行を試聴する

developの3eab2eb4から、テンポ区間ごとの長さを分数で積算するようにした。2小節目の途中に120から90 BPMへ変化を入れても、コードの開始位置0・96,000・208,000・336,000を正確に求められた。Windowsで時計の試験2件が通過し、境界がサンプルの間にある場合の拒否も確認した。464,000フレームのステレオWAVは257・4,096フレームの処理単位で全バイト一致。正式リリースは保留。 [試聴例とテンポ変更の手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-generated-harmony)

次は独立配布用のPortable DSPソースZIPをローカルに作り、OSTFリポジトリ外からビルドと利用ができることを検証する。

## 8ボイス音源の処理時間を参照ホストで測る

developのe09fcfe1から、48 kHz・256フレームで、独立APIとCLAP経由の同じ音を20,000ブロックずつ測る機能を追加した。WindowsのCore i5-6600で3回実行し、CLAPの8音発音中は中央値23.8〜24.0 µs、99パーセンタイル62.2〜148.3 µsだった。各回29〜34ブロックはバッファ周期5.333 msを超え、発音中のCLAPの最大は17.456 ms。直接APIとCLAPの出力は照合済み。CLAP CTest 8件が通過した。計測は参照ホストの通常スレッドで、実DAWは未検証。正式リリースは保留。 [4言語の再現手順と観測値](../sdk/portable-dsp/README.md#measure-polyphonic-clap)

次はHarmonyの試聴アプリにテンポ変更を含む時計の照合を加え、OSTFのSource Tickと独立DSPのサンプルフレームの対応を検証する。

## 独立した8ボイスのCLAP音源を追加する

developのc2235cf1から、既存の単音版とは別のCLAP IDで、インストール済みPortable DSPの8ボイスを使うモジュールを追加した。Windowsでは最初のビルドにモジュールの静的リンク指定が足りず、読み込みに失敗した。指定をそろえて再実行し、CLAP CTest 8件が通過した。ホスト試験ではA4とE5の同時発音、片方だけのリリース、9音目を追加した場合の既存波形、ゲイン復元を照合。ポリフォニー版の独立Validatorは33件通過、11件スキップ、失敗・警告は0件。実DAWでの操作・負荷は未測定。正式リリースは保留。 [8ボイス音源の仕様](../sdk/portable-dsp/README.md#clap-polyphonic-sine-instrument)

次は256フレーム単位の処理を繰り返し、音源単体とCLAPアダプターの処理時間を参照ホストで測定する。

## 同時発音数を超えたときの処理を選べるようにする

developの1f41902eから、C++のボイス割当で、上限に達したときに既存の音を維持して新規ノートオンだけを省く選択肢を追加した。省いた件数を取得できる。WindowsのCTest 12件が通過し、1ボイスの試験で2要求を省いた音声が、受理したイベントだけを単音音源で描画した結果と完全に一致した。不正なイベントで拒否したブロックは件数と出力を保持した。既定設定とC ABIは引き続きブロック全体を拒否する。正式リリースは保留。 [ボイス上限時のAPI](../sdk/portable-dsp/README.md#sine-voice-pool)

次はこの処理をCLAPポリフォニー音源に接続し、既存の単音プレビューとは別のモジュールとして読み込みと発音を検証する。

## 生成したコード進行を独立DSPで試聴する

developの4dab0eecから、Music Generation Engineで採用したCoreのC・F・G・Cを、アプリ側で試聴用のノートオン・ノートオフ24件にした。120 BPM、PPQ 960、48 kHzの実行例でコード開始位置をサンプルフレームへ正確に換算し、コード末尾の無音を照合した。Windowsで3ボイスの独立DSPが作ったステレオWAVは384,000フレーム、1,536,044バイトで、処理単位257と4,096で完全に一致。変速のある曲と実DAWでの再生は検証範囲外。正式リリースは保留。 [4言語の再生経路と試聴手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-generated-harmony)

次は用意した複数ボイスを既存の単音CLAPプレビューと別のモジュールとしてホストへ接続する範囲を検討する。

## ローカルMCPから複数ボイスで和音を鳴らす

developの97e8bc12から、音源のツール一覧に `portable_dsp_wav_sine_voice_pool` を追加した。Windowsの現行DLLで1秒の和音を作り、直接コマンドとのバイト一致と入出力スキーマを確認した。同時発音数・メモリ不足をエラーにし、上書きの拒否も照合。単音までのDLLと音源のないDLLではこのツールを表示しない。正式リリースは保留。 [MCPの項目と実行例](../sdk/portable-dsp/README.md#render-sine-voice-pool-over-mcp)

次はMusic Generation Engineのコード進行をアプリ側で発音イベントへ変換して、独立DSPで試聴できる経路を検証する。

## JSONの複数ノートを一つのPCM16 WAVにする

developのab8aca1fから、絶対フレームの発音リストを `--voice-pool` で複数ボイスとして処理できるようにした。48 kHzステレオの1秒例はC・E・Gのノートオン3件と個別のノートオフ3件を含む。Windowsでは257フレームと4,096フレームの処理でWAVが全バイト一致した。直接WAV試験7件と現行MCP回帰が通過し、3音目の割当が途中で失敗した場合にも出力ファイルが残らないことを確認した。正式リリースは保留。 [JSONとコマンドの実行例](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

次はポリフォニー対応DLLをローカルMCPが見分けられるようにし、既存の単音コマンドと別のツールとして公開する。

## Pythonの独立アプリから複数ボイスを呼び出す

developのeff80eb7から、Python標準のctypesで `SineVoicePool` を利用できるようにした。Windowsではプール試験3件、単音試験4件、WAV試験6件と現行DLLのローカルMCP回帰が通過。2音が発音中に片方をリリースしてボイスを再利用でき、空き不足で拒否したブロックでは出力と状態を保持した。単音のみの旧ABI 1 DLLで単音を利用でき、プール機能の不在を明示することも確認した。正式リリースは保留。 [4言語のPython実行例](../sdk/portable-dsp/README.md#python-sine-voice-pool)

次はJSONの絶対フレームに重なるノートを指定し、複数ボイスでPCM16 WAVを作るコマンドと検証例を追加する。

## 複数ボイスの音源をC ABIから使う

developのd4076e03から、C ABI 1に複数ボイス用の作成・描画・リセット・解放を追加した。WindowsのライブラリCTest 12件と独立Cのインストール試験1件が通過。Cの例で2音の同時発音とリリース終了時のボイス再利用を照合し、容量・メモリ上限を超えた場合に出力が変わらないことも確認した。Windows DLLは従来の33公開関数を保持し、4関数が増えた。正式リリースは保留。 [C ABIと実行例](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

次は同じ複数ボイスをPythonから呼び出し、単音までの旧DLLを区別できることを確認する。

## C++の音源に同時発音数とノートIDによるボイス割当を追加する

developの4bfd664fから、`SineVoicePool` がノートIDで空きボイスを割り当て、リリース終了後に再利用できるようにした。発音数・イベント数・メモリを準備時に指定し、空き不足や不正イベントのブロックは再生状態と出力を変更せず拒否する。WindowsのライブラリCTest 12件、独立インストールを使うアプリのCTest 8件が通過。固定で3声を割り当てた実行例と全サンプルが一致し、チャンネル別出力、ブロックをまたいだリリース、同じIDでの再発音も確認した。処理時間の上限は未測定。正式リリースは保留。 [C++ APIと使い方](../sdk/portable-dsp/README.md#sine-voice-pool)

次は独立C ABIで同じボイス割当を利用できるようにし、既存のABI 1シンボルを保持していることを確認する。

## 独立したC++アプリで3音の和音を鳴らす

developのa96cbd0bから、C4・E4・G4を3つの `SineVoice` で発音し、個別のノートIDでリリースさせる実行例を加えた。48 kHzの128フレームで、一括処理と17フレームずつの処理が全サンプルで一致し、各音の振幅とエンベロープ式にも一致した。Windowsの独立アプリCTestは8件通過。今回はWAVの回帰を省略した。音源の自動割当とボイスの再利用は後続。正式リリースは保留。 [和音の発音・リリース図と実行例](../sdk/portable-dsp/README.md#mix-three-instrument-voices)

次は固定した音ごとの割当を置き換えられる、複数ボイスの割当・解除時の振る舞いを設計する。

## 2言語のホストから同じHarmony Providerを使う

developのf9e9cef3から、Pythonホストでも別プロセスの同じHarmony Providerを利用できるようにした。Windowsのホスト間試験2件が通過。C・F・Dm・Gの候補を採用したCoreは両言語で同じSHA-256になった。返信IDの不一致、異なる終止、上限を超える出力、タイムアウトを各ホストで拒否した。Pythonは別プロセスの標準出力を上限まで読み、超過時にプロセスを終了する。実AI接続と他OSの実行は未検証。正式リリースは保留。 [4言語の実行例](../../../MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

次は独立Portable DSPの複数の音源をC++アプリで組み合わせ、和音の発音とノートオフを個別に扱う手順を検証する。

## CLAP音源の出力ゲインを保存・復元する

developの954ab220から、独立CLAP音源が出力ゲインを12バイトの状態ストリームに保存し、別インスタンスに復元できるようにした。短い読み書き、途中で切れた入力、別モジュールの識別、値の異常と余分な末尾を照合。処理中のオートメーションが復元値を上書きしないことと、再度発音したA4に復元値が反映されることを確認した。既存ゲインエフェクトの状態バイトも元どおり一致。WindowsのCLAP CTestは6件通過。独立Validatorは33件通過、11件スキップ、失敗・警告0件だった。実DAWへの保存は未検証。正式リリースは保留。 [4言語の状態形式](../sdk/portable-dsp/README.md#clap-sine-instrument)

次はMusic Generation Engineに戻り、外部Harmony Providerの同じJSONをPythonホストからも利用する範囲と検証条件を確認する。

## CLAP音源にホストから操作できる出力ゲインを追加する

developのc5c8297aから、独立CLAP音源に0〜1の `Output Gain` を公開した。MIDI発音とゲイン変更を同じブロックに送り、左右同じ位置で値が変わること、同位置の最後の値が有効なこと、処理外の値更新、範囲外イベントの拒否、ミュート解除後の位相を動的ホストで確認した。WindowsのCLAP CTestは6件通過。clap-validator 0.4.1では28件通過、16件スキップ、失敗・警告は0件だった。実DAWとプリセット保存は未検証。正式リリースは保留。 [音源と出力ゲイン](../sdk/portable-dsp/README.md#clap-sine-instrument)

次は出力ゲインをCLAPの状態ストリームに保存し、新しい音源インスタンスへの復元を動的ホストで確認する。

## 別プロセスのHarmony候補を既存のSDKで検証する

developの9a758baaから、JavaScriptホストから独立Pythonプロセスに調・拍の小さなコンテキストを渡し、返った4つの度数を既存のHarmony Providerとして検証する例を追加した。元スコアのバイト、識別情報、保護範囲はホスト内で管理する。Windowsで実行例と回帰試験2件が通過し、C・F・Dm・Gの4コードを生成した。相関IDの不一致、終止先の不一致、4 KiB超の出力、3秒のタイムアウトを拒否した。公開APIや規格スキーマの変更は不要だった。実サービスの接続と別OSでの実行は未検証。正式リリースは保留。 [4言語の設計図と再現手順](../../../MUSIC_GENERATION_ENGINE.ja.md#local-harmony-provider)

次は独立Portable DSPのCLAP音源のパラメーター公開を調べ、ホストで設定できる単音音源の最初の操作を検証する。

## ローカルMCPで音源とディレイを一度に処理する

developの3107789bから、ローカルMCPで発音リストとディレイ設定をまとめて渡せる `portable_dsp_wav_sine_delay_send` を追加した。Windowsで現行DLLのstdio回帰と独立WAV検査、旧DLL2種類の試験が通過した。8フレームの例で、1フレームずつ処理するMCPと3フレームずつ処理する直接コマンドのWAVが全バイト一致。範囲外の遅延・ゲイン、出力先の上書き、音声フォルダ外へのパスを拒否し、旧ライブラリではツールを表示しないことを確認した。正式リリースは保留。 [4言語の引数と実行手順](../sdk/portable-dsp/README.md#mix-sine-delay-send-over-mcp)

次はMusic Generation Engineの外部Providerについて、既存の生成・候補検証を再利用できるローカルプロセス接続の範囲を調べる。

## Pythonから音源とディレイを一つのWAVへ書き出す

developのff5b2ca3から、C ABIの音源と固定ディレイを使い、直接音と戻りを加算してからPCM16に書き出せるようにした。Windowsの直接レンダー試験6件と既存のMCP回帰が通過。8フレームの出力をC++実行例の値と照合し、加算後のクリップ処理、不正なゲインと上書きの拒否を確認した。1,920フレーム遅延の1秒ステレオ例は、処理単位257と4,096で同じWAVになった。別OSのCIは未確認。正式リリースは保留。 [機械可読の入出力と実行手順](../sdk/portable-dsp/README.md#render-sine-delay-send-wav)

次は同じ処理をローカルMCPの個別ツールとして公開し、音源だけの処理とディレイを混ぜる処理をツール一覧から選べるようにする。

## 独立アプリで音源とディレイをミックスする

developの89400a3aから、インストール済みPortable DSPを使って直接音とディレイの戻りをミックスするC++例を追加した。48 kHzステレオの8フレームを一括と3・3・2フレームで処理し、全サンプルが一致。フレーム3は左右とも−0.375、フレーム7ではディレイの戻りだけが左右に0.125残った。Windows Clang 23.1.6の独立アプリCTestはWAV回帰を含む8件が通過した。他環境のCIは未確認。正式リリースは保留。 [信号経路の図と実行例](../sdk/portable-dsp/README.md#mix-a-voice-with-delay)

次はこの構成をMCPコマンドから拡張する前に、同じ処理をインストール済みC ABIとPythonの既存WAVツールを組み合わせて再現できるか確認する。

## CLAPリミッターで非正規化数を処理し、ホスト設定を復元する

developのff33986dから、x86-64の音声コールバック内だけでFloat32の非正規化数をゼロとして扱うようにした。Windowsのclap-validator 0.4.1で修正前の5回中1回に3.22倍の警告が再現し、修正後の5回に警告は出なかった。新しいホスト試験は修正前に失敗し、修正後は遅延後の無音と成功・エラー両方での浮動小数点設定の復元を確認した。CLAPのCTest 6件と独立ライブラリのCTest 11件が通過した。別のCPUアーキテクチャと実DAWの負荷は未測定。正式リリースは保留。 [CLAPリミッターの仕様](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

次はPortable DSPの独立開発として、音源を既存のエフェクトやミキサーに接続する例と、その処理境界を確認する。

## OSTFPにリード・ベース・ドラムをまとめて反映する

developの41fe89beから、TypeScript／JavaScriptとPythonのPhrase候補を既存OSTFPにまとめて採用するAPIを追加した。3本のミキサー経路と添付ファイルを保持し、ScoreとProductionに関係するManifestのハッシュ参照を更新する。入力ZIPと内蔵Coreの照合に失敗した場合、3つ目の候補が改変された場合、Audio Modelがある場合は適用を拒否した。WindowsではTypeScriptビルドとJavaScript 111件、Python 98件が通過した。出力OSTFPは両SDKで5,975バイトが一致し、Validatorの診断は0件。正式リリースは保留。 [実行例と4言語のAPIガイド](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

次は独立CLAPリミッターの微小信号処理をclap-validatorで再測定し、以前の警告が再現する条件を確認する。外部Providerの通信と複数小節のPhraseは後続。

## 別のローカルMCP接続で発音と無音の区間を測る

developの2b0078abから、レンダー側が返したWAV名を独立した検査サーバーに渡す実行例を追加した。WindowsでMCPの全回帰試験と直接レンダー4件が通過した。8フレームの試験でチャンネル別のピーク・ピーク位置・RMSを照合。1秒の実行例は直接CLIと同じWAVになり、50ミリ秒窓20個のうち450〜500ミリ秒と950〜1,000ミリ秒はピークとRMSがゼロだった。両方の発音区間のピークは最大0.25。Linux CIの実行結果は未確認。正式リリースは保留。 [4言語の実行手順と測定図](../sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp)

次は `sdk/typescript/src/package.ts` と `sdk/python/src/ostf_sdk/_package.py` のMelody採用処理を照合し、既存のルーティングを保持しながらPhraseの3パートを一度にOSTFPへ採用する範囲を決める。

## ローカルMCPから発音リストをWAVにする

developの60ef12a6から、既存のstdioアダプターで発音リストをJSON引数として受け取る `portable_dsp_wav_sine_voice` を追加した。Windowsでは現行DLLと旧ABI 1 DLL 2種類のMCP試験が通過。8フレームのステレオ出力が直接CLIのWAVと全バイト一致し、出力先の上書きと音声フォルダ外へのパスを拒否した。旧DLLのツール一覧には音源が現れない。正式リリースは保留。 [ローカルMCPの使い方](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

次は既存の独立WAV検査サーバーとつなぎ、音源を呼び出したクライアントが生成結果のサンプルを別接続で測定できる例を追加する。

## JSONの発音リストを単独でWAVに書き出す

developの6d2b2353から、絶対サンプルフレームの発音イベントを受け取り、PCM16 WAVと機械可読の結果を返す独立CLIを追加した。Windowsの対象試験4件、既存PCM16処理27件、MCPの回帰が通過。1秒のサンプルは48 kHzステレオ、48,000フレーム、4イベント、192,044バイトで、ブロック長257と4,096で同じWAVになった。イベントの順序、空WAV、不正な計画、JSONキーの重複、既存ファイルを保持することを確認した。 [4言語のコマンドとJSON例](../sdk/portable-dsp/README.md#sine-voice-program-wav)

次は同じJSONをローカルMCPの引数から渡せるようにし、CLIと同じバイト列になるか検証する。正式リリースは保留。

## 独立したPythonアプリで単音音源を使う

developのf8658da6から、Python標準のctypesでPortable DSPの単音音源を呼び出す実行例を追加した。Windowsの音源試験4件が通過し、旧ABI 1で音源シンボルを見つけられない場合の通知も確認した。インストール済みDLLから8フレームを生成し、想定した振幅と一致した。共通ラッパーを使う既存エフェクト31件とMCPの回帰試験が通過。別の旧DLL向け任意試験2件をスキップした。 [PythonのAPIと実行手順](../sdk/portable-dsp/README.md#python-sine-voice)

次は絶対フレーム位置を持つ機械可読の発音リストから、単体でPCM16 WAVを書き出す導線を作る。正式リリースは保留。

## 独立したCアプリから単音音源を呼ぶ

developの3c60d6c4から、C ABI 1に音源の作成・描画・リセット・解放を追加した。Windows Clang 23.1.6でライブラリCTest 11件と、インストール済みライブラリだけを使うCのCTest 1件が通過。DLLは既存29シンボルを保持し、新しい4シンボルを公開した。Cの実行例ではステレオの発音とリリース、ナイキスト周波数の拒否、イベント容量の境界、不正イベントで出力を保持することを確認した。 [4言語のC APIと実行例](../sdk/portable-dsp/README.md#c-abi-sine-voice)

次は同じ音源をPythonから使い、古いABI 1で音源機能を見分けられることを検証する。正式リリースは保留。

## 独立CLAPインストラメントでMIDIから発音する

developのd5562c4aから、インストール済みPortable DSPで動く独立ステレオCLAP音源を追加した。Windows Clang 23.1.6とCLAP 1.2.7でCTest 6件が通過。48 kHzのA4、チャンネルの異なるノートオフの無視、ベロシティー0でのリリース、リセットを検証した。最初のValidator検証では音源が低いレートで有効化できなかったため、8 kHzでも利用でき、ナイキスト周波数以上の音だけを省くようにした。修正後の音源はclap-validator 0.4.1で19件通過、25件スキップ、失敗・警告0件。 [4言語のMIDI入力と音源ソース](../sdk/portable-dsp/README.md#clap-sine-instrument)

制作で使うDAWとリアルタイム性能は未検証。既存CLAPリミッターは今回もCTestを通過し、独立Validatorでは非正規化数の入力で遅くなる警告が1件出た。次は独立音源のC ABIを追加し、この速度差は別工程で確認する。正式リリースは保留。

## 単音音源をチャンネル別バッファーに出力する

developの81811b6eから、`SineVoice` にチャンネル別Float32出力を追加した。Windows Clang 23.1.6でライブラリCTest 11件、インストール済みライブラリの独立アプリCTest 6件が通過。2種類のレイアウトで出力が一致し、ブロック間で切り替えても位相と発音・リリースを引き継いだ。重複バッファー、チャンネル数の不一致、ヌルチャンネルを拒否して出力を保持した。 [チャンネル別出力の実行例](../sdk/portable-dsp/README.md#standalone-sine-planar)

次はこの出力を使う独立CLAPインストラメントを作り、ホストからのMIDIイベントで発音を検証する。正式リリースは保留。
