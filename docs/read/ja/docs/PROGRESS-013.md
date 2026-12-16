<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-013.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-013.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-013.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-013.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)



両SDKで2小節にまたがる旋律の保存結果がバイト単位で一致し、再編集と対応外入力の拒否を確認した。

Pythonのオフライン例で単音の指定区間を移調できる。付属WAVの中央300 msを300セント上げ、出力を523.28 Hzと測定した。前後のPCMは原音と一致した。

SDK 1.1.15候補にOSTFPの開封照合と3言語の診断をまとめた。正式版1.1.14との隔離環境での互換性と、候補コミットの3環境での配布を確認する。

埋め込みスコアのハッシュ照合後に、C・Python・JavaScriptでスコアの版と形式を検査する。3言語とも、版の不一致はスコア内の /version、形式の不一致は /format を指す。原本はそのまま保全できる。

未対応のOSTFPパッケージ版と、パッケージに適合しないスコア版の宣言を、C・Python・JavaScriptの参照ホストで照合した。診断の位置はそれぞれ `/packageVersion` と `/score/version`。どちらも保存済み原本の保全を許可し、読込と編集などの操作を止める。

同じOSTFPをC・Python・JavaScriptで照合した。必須プリセットの欠落、同じ長さでハッシュが異なるプリセット、評価後に差し替わったZIP、壊れたZIPで診断と原本保持が一致した。復旧後、Cは付随文書の追加検証を要求し、PythonとJavaScriptは読込可能を返す。

Package C ABI 1の同じ呼び出しで、評価済みのOSTFPのSHA-256と開封結果を照合できる入口を追加した。古い承認はアーカイブ展開前に診断し、正しい承認で従来と同じ開封結果になることをWindowsで確認した。参照クライアントの既存オプションから新しい入口を呼び、指定した素材がなくても古い承認を先に診断することを確認した。CIに3環境で診断と保全可否を照合する証跡を追加し、旧版の証跡は従来どおり検証できることを確認した。

SDK 1.1.14を正式公開した。Windows・Ubuntu・macOSで配布とネイティブ受入を検証し、再取得した配布物7点のサイズとSHA-256が一致した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.14) · [公開証跡](../../../releases/receipts/SDK-1.1.14.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49748253548)

承認済みの復旧音声をWindowsの独立DAWに配置し、適用・別プロセスでの再読込・DAWのUndoをマスター出力で照合した。適用と再読込の収録が一致し、Undo後は無音の許容差内だった。

復旧音声をホストの現在の改訂から読み取り、48 kHzと96 kHzのプロジェクトフレームに配置した。3種類のブロック分割でPCMが一致し、Undo後の改訂では無音になった。

SQLite参照ホストで復旧音声の承認とプロジェクト改訂を結び付けた。音声選択とUndoを一度の保存で確定し、別接続の同時適用やUndo前の承認を拒否する。

JavaScript参照ホストでPythonが承認した書き出し内容を照合し、素材や出力のバイト列が変わると適用前に拒否する。新しい出力だけを作るため、既存ファイルを保持する。

復旧した音声やネイティブ状態の書き出しに確認ハッシュを追加した。受信側一覧や認可した素材が評価後に変わった場合、既存出力とOSTFP原本を保持し、必要素材の欠落と古い評価を区別できる。

公開SDK 1.1.13で再生コールバックの待機照合を共通化した。Windowsの別プロセスから取得した44件は、89回のコールバックの内側に完全に収まらなかったため、観測範囲外として保存した。カーネルの独立収録はWindowsのプロファイル権限で拒否された。

SDK 1.1.13を正式公開した。Windows・Ubuntu・macOSで配布とネイティブ受入を検証し、GitHubから再取得した配布物6点のサイズとSHA-256が一致した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.13) · [公開証跡](../../../releases/receipts/SDK-1.1.13.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49734225156)

復旧音声を途中で有効化する同じ受入素材で、計測用CLAPを使った資源カウンターの証跡を追加した。Transitで97コールバック中88回の再生をPCMと照合し、再生中はDebug CRTの確保・解放とホストプロセスI/Oの増加が0件だった。未校正の対照を拒否し、活動がある対照は検出した。

第二のDAWでも同じOSTFPの必須プリセット復旧を再生中に適用し、取り消し、再オープン、遅延適用を独立したプロセスで収録した。Transitの無音デバイスを48 kHzで動作させ、4回とも43,000ステレオフレームを照合した。遅延適用ではフレーム18,432で音声が現れ、それ以降が別途取得したオフラインPCMと一致した。

必須プリセットの復旧、取り消し、再オープンを独立DAWのマスターで収録した。Windows x64、WASAPI 48 kHzで各43,000ステレオフレームを照合し、復旧と再読込では対象の30,000フレームの非ゼロPCMが完全に一致した。取り消し時は全区間で無音判定の上限内だった。

同じOSTFPを第二のDAWに直接渡すと拒否され、開いていたセッションは保持された。SDKで復旧しDAWprojectとして渡すと1トラックを取り込めた。Windows x64で43,000フレームを書き出し、−3 dBのセンターパンを適用した期待値と最大約1.09e-8の差で一致した。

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

[記録一覧](PROGRESS.md) · 1201–1300

## プロジェクト内の基準音と外部テイクを照合

SDK 0.10.0候補の99f62ce7はmacOS配布ジョブの再試行を含め全5ジョブに合格した。3環境でインストールしたSDKのサチュレーション測定は許容範囲内だった。npmパッケージ、wheel、対象コミットのソースZIP、検証記録、チェックサムをartifacts/sdk0100-preflight/assetsに準備した。ソースZIPはクリーンな作業ツリーの生成記録と一致した。候補版の正式公開は対象版の承認待ち。

0.11.0開発版では、16ビットの基準音をOSTFPに収録し、24ビットのテイクだけをホストから渡した。Windowsに導入した両SDKで2フレームの最大差は量子化の1段階、外部素材のIDはsubjectだった。素材の欠落・変更、3種類の上限、同梱素材の置換の計6ケースも両言語で確認した。音声が単体サンプルと同じなので、4言語のガイドでは実測済みのステレオ図を共用した。次はCIで配布物を確認し、同じプロジェクトと外部素材で保存済みの監査記録を再検証する。

f255e85fのCIは全5ジョブに合格した。Windows・Ubuntu・macOSの各配布記録で、検証開始・終了時のクリーンなコミット、単体サンプルの出力、両SDKのwave-pcm-comparison対応宣言を確認した。

`develop` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46438199951) · `f255e85fb657ee14473ae59cfebbcf50f036a7d3` · [0.10.0 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46432159756) · [PCM](../../../guides/ja/audio.md#pcm-depth) · [OSTFP](../../../../examples/sdk/pcm-depth/reference-project.ostfp)

## 16ビットと24ビットのテイクの最小差を測定

実例の2フレーム目の右チャンネルで、両SDKが1/8,388,608の最大誤差を再計算した。Windowsに導入したnpmとwheelでサンプルの出力はともに「unmet 2 1」だった。共有試験は2指標、正負の極値、モノラルのパディング、区間指定、異なるビット深度、デコーダー宣言の矛盾を扱う。図解には実測サンプル値を示した。

次はLinuxとmacOSの導入済みSDKで出力を照合し、新しいデコーダーと対応宣言を両配布物から取得できることを確認する。先行するサチュレーション候補版のmacOS配布ジョブはランナーが工程を実行する前にキャンセルされたため、そのジョブだけを再実行した。

`develop` · `31cc1a6fbdb6e44dc307cbf114674b1eb22d887f` · [PCM](../../../guides/ja/audio.md#pcm-depth) · [JSON](../../../../examples/sdk/pcm-depth/report.json)

## 24ビット録音と参照用PCMを比較する

0.10.0候補版のソースでは7ケースを2指標で照会し、両SDKで未対応を確認した。期待値を持つ5ケースの最大誤差とRMSは有理数で独立検算した。次は既存のPCM比較操作の対応範囲を拡張する。サチュレーションの候補コミットは先にプッシュ済み。

`develop` · `99f62ce7979d5e2dae3bdc07cd1462c9fcbe5983` · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46432159756)

## SDK 0.10.0候補版の配布物を検証する

候補版のパッケージ番号を確定した。npmアーカイブとwheelを導入して実行時の版とDSPの対応宣言を照合し、ステレオの精度を再測定する。ソースZIPを再度開いてサンプル、試験値、マニュアル、API索引の収録も確かめる。比較の基準となる公開版はSDK 0.6.0。

`develop` · `4bfceefc92678d64d3ff5d63944cbddd0231dbc0` · [SDK 0.10.0](releases/SDK-0.10.0.md) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46429663098)

## SDKの案内から公開済みのインストーラーを開く

SDKの案内に未公開タグへのリンクと古い版の表示があった。GitHub ReleasesでSDK 0.6.0のnpmアーカイブとwheelを確認し、案内の配布先を修正した。開発版の対応範囲表にはその版の検証記録を結び、ガイドでもどのブランチの範囲表を開くか明記した。

3つのCI環境で同じ4,098サンプルを照合し、両SDKが許容誤差を満たした。JavaScriptとPythonの出力バイトはUbuntuで一致し、WindowsとmacOSではハッシュが異なった。CI全5ジョブが成功した。次は候補版の配布物を対象コミットと照合する。

`develop` · `b66fa4661eafdbf8634eb304d8b9e7cda7ba3f89` · [SDK](../sdk/README.md) · [GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46429663098)

## インストールしたSDKでソフトサチュレーションの精度を測定

Windowsで2,049ステレオフレームを処理し、100桁の十進演算で求めた基準値と照合した。最大絶対誤差はJavaScriptで1.39 × 10⁻¹⁶、Pythonで7.04 × 10⁻¹⁷。両者のPCMハッシュは異なり、どちらも許容誤差2⁻⁴⁸を満たした。

配布検証で入力と出力のハッシュ、実行環境、誤差が最大になったチャンネルとフレームを記録する。候補版を確定する前に3つのOSのCI記録を照合する。

`develop` · `762fb2dcb04b6c434873627989e8f4861346d65c` · [PCM](../../../guides/ja/audio.md#soft-saturation) · [Python](../../../../tools/measure_serial_tanh.py)

## インストールした両SDKでtanhサチュレーションを検証

Windowsで開発版npmとwheelを隔離導入し、両SDKでDSPの2つの文書版それぞれについて独立計算した基準11ケースに合格した。サンプルが表示する左右の値は小数点以下6桁で一致した。検証済みの0.9.0配布物では同じグラフに対して未対応の診断を確認した。規格と公開版は従来どおり。

次は入力範囲を広げて入出力曲線の最大絶対誤差を実測し、実行環境とともに記録する。先行のC++工程はLinux・macOSの録音照合を含むCI全5ジョブが成功した。

`develop` · `671934f0f2e8406e6236d7d289f3a1038bf2fc56` · [PCM](../../../guides/ja/audio.md#soft-saturation) · [JSON](../../../../sdk/fixtures/serial-tanh.json) · [C++ CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46424876437)

## C++とRustで同じ単体スコアの録音を照合

WindowsのC++17ホストでRustと共通の54ケースが成功した。Daybreakの元テイク（360,044バイト）はスコアと一致し、同じ長さの別テイクはSDK.STALE_ARTIFACTになった。どちらの操作でも元ファイルは保持された。先行のRustコミットはLinux・macOS両方のネイティブCIにも合格した。

次はC++ホストをLinux・macOSでも検証する。並行して固定設定のtanhサチュレーターの基準PCMを用意し、Portable DSP規格の許容誤差に照らして測定する。

`develop` · `be83812e4b6ae87d46ca696eaff6461e3172de78` · [C++](../sdk/cpp/README.md) · [RustのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46423114115)

## Rustで選択した録音を単体スコアと照合

WindowsのRustプレビューでJavaScript・Pythonと共通の素材照合50ケースとDaybreakの4ケースが成功した。両方のスコア版で元のWAVを特定し、同じ長さの別テイクを検出した。ファイルはホストが選択する。スコアにハッシュがない場合は実測値を返す。

次はLinux・macOSで同じ試験を実行し、C++プレビューでも同じDaybreakの2つの録音を照合する。

`develop` · `4f5e69c30b68c30bfa177d0d25d6dc4ef33b5ced` · [Rust](../sdk/rust/README.md) · [check_native_core_resource.py](../../../../tools/check_native_core_resource.py)

## SDK 0.9.0候補の配布物を照合

候補版のCI全5ジョブが成功した。3 OSの記録が同じクリーンなコミットを指し、npmとwheelから実行したサンプルの左右出力も一致した。npmパッケージ、wheel、ソースZIP、検証記録、チェックサムの5点を準備し、Windows上の新しいフォルダに導入して音声出力、MIDI、素材移行、双方向転送を再確認した。公開中のSDKは0.6.0。後続のRustカタログ試験はLinuxとmacOSでも成功した。

`6b8e6d23b2698a26e3863dca76f75ca1b1b60e32` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46418855954) · [SDK 0.9.0](releases/SDK-0.9.0.md) · [RustのCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46420105408)

## Rustプレビューで単体スコアの曲名を確認

WindowsでRustの楽曲カタログ例を実行し、Core 5.4と6.0のDaybreakで、WAVなし・同サイズの別テイク・元のWAVの6ケースを確認した。すべてで曲名とトラック一覧が得られ、スコアと存在するWAVのバイトは保持された。録音がオフラインでも曲を一覧に載せられる。次は、ホストが選んだ録音を素材IDとハッシュで特定する操作をネイティブ環境で調べる。

`develop @ 6b8e6d23b2698a26e3863dca76f75ca1b1b60e32` · [Rust](../sdk/rust/README.md) · [Daybreak](../../../OVERVIEW.ja.md#standalone-media)

## 3 OSでハードクリップの出力が一致

実装コミットのCIは全5ジョブが成功した。公開版0.6.0でもJavaScript・Pythonの両方が同じプロジェクトを開き、ハードクリップのレンダリングには未対応を返した。候補版の配布試験で両サンプルの出力をパッケージの識別情報と一緒に記録するようにした。次は配布物を候補コミットと照合する。

`develop @ 9c0ab617708649d0a30986203e4dbab36b959bbe` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46417660895) · [SDK 0.9.0](releases/SDK-0.9.0.md)

## 開発版SDKでハードクリップをレンダリング

JavaScript・Pythonの両方で2つのDSP文書版から期待どおりのPCMバイト列を得た。各実装で入力8ケースと設定・接続17ケースを検証し、モノラル、ステレオ、クリップ後のディレイも確認した。数値エラー時は完了フレームまでを返す。新しい対応宣言は設定値が固定のハードクリップを対象とする。オートメーションとtanhは未対応。

Windowsではnpmパッケージとwheelを個別に導入して配布試験に合格した。図解に掲載したサンプルの出力は、いずれも左が0.625、右が−0.625だった。4言語のAPIリファレンス5,136項目を索引と照合した。次は同一コミットを3 OSのクリーンなCI環境で検証する。

`develop @ 8347f0cd70f1478de1bde24ae6784146b9e76d74` · [PCM](../../../guides/ja/audio.md#hard-clip) · [API](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

## ハードクリップの適合試験を準備

導入済みのSDK 0.8.0でステレオの例を開き、2つのDSP文書版と8種類の入力で、JavaScript・Pythonの双方が未対応を返すことを確認した。次の実装と照合するため、期待する出力と数値エラーが最初に起きる位置を記録した。

`develop @ 9bc50fceb9270b69358905cbb06075536b5b61d3` · [PCM](../../../guides/ja/audio.md#hard-clip) · [JSON](../../../../sdk/fixtures/serial-hard-clip.json)

## SDK 0.8.0候補の配布物を検証

同一コミットのCI全5ジョブが成功し、3 OSの配布試験がクリーンなチェックアウトを記録した。npmパッケージ、wheel、ソースZIP、検証記録、チェックサムをローカルに準備した。別環境へのオフライン導入でMIDI、素材照合、移行、双方向転送、TypeScriptのstrict型検査が成功した。公開中のSDKは0.6.0で、後続2版は対象版を指定した公開承認待ち。

`develop @ 06c2a8948be4b9f8d0c188ff0a3828fb86330a98` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46411938875) · [SDK 0.8.0](releases/SDK-0.8.0.md)

## 上限ぴったりのスコアを移行する

開発版の両SDKで、6,288バイトのDaybreakを上限6,288で移行できた。上限6,287では両方がエラーになり、成功時には360,044バイトのWAVが元のまま返った。入力と最終出力を指定上限で検査し、中間の草案に必要な領域は入力サイズから計算する。次は同じ候補コミットから作られた配布物、ソース、CIの記録を照合する。

`develop @ 22beca8dbe208a980565ce3c2172ff028e2852a7` · [SDK 0.8.0](releases/SDK-0.8.0.md)

## プロジェクト更新後に転送を再開する

両言語の受信側が、バイト数の同じ旧版プロジェクトの区間を拒否し、新しい応答から更新版を復元した。公開版0.6.0と開発版0.8.0の全組み合わせで合格した。別の境界試験で、6,288バイトの単体Coreを移行する際に内部草案のため上限に余分な8バイトを要することが判明した。次はこの境界を修正し、上限ぴったりと1バイト超過を検証する。

`develop @ 6091bb440a0dadf1d38859a700b507d24d131e92` · [Daybreak](../../../guides/ja/workshop.md#exchange)

## JavaScriptとPythonでプロジェクトを受け渡す

公開版と開発版の全4組み合わせで、インストール済みのJavaScriptとPythonが同じ7,116バイトのプロジェクトを双方向に復元した。逆順到着と同一区間の再送に成功し、区間欠落、別の要求への応答、内容改変はエラーになった。今回の検証はローカルのパイプでメッセージを受け渡す範囲。実ネットワーク、認証、切断からの復帰は別途検証する。

`develop @ 98803f005cfb51cb41d04fa4ef2ae578f546f8e2` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46407575316) · [Daybreak](../../../guides/ja/workshop.md#exchange)

## 録音フォルダを保ってスコアを移行

インストール済みの両SDKでDaybreakをCore 5.4から6.0へ移行した。スコアは配布済みの例とバイト単位で一致し、360,044バイトのWAVも一致した。各言語で移行22ケースと既存の素材照合50ケースが合格した。両スコアはそれぞれの公式スキーマに適合し、TypeScriptのstrict型検査も通過した。次は2分割したプロジェクトをJavaScriptとPythonで双方向に受け渡す。

`develop @ 14ccc0407b49cdb81e97d3dcc960d9e511363b1e` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46404963276) · [API](../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings)

## 録音を参照する単体Coreの移行条件

5.4のスコア単体移行を導入済みの両SDKで確認した。ハッシュ付きとハッシュなしのWAVのどちらでも、素材宣言があれば移行は未検証の参照を報告した。別操作の素材照合は成功し、スコアの元バイトは保持された。素材を持たない基準例は既存の経路で移行できた。次の対象は、移行時に素材を明示的に渡し、欠落や変更を変換前に診断する経路。

`develop @ 3c6445e9da03143c8cea9a1ae4888589807fc9fe` · [Core](../../../OVERVIEW.ja.md#edition-and-file-versions) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46404326145)

## 単体Coreの素材をIDで照合する

開発版の両SDKに、単体Coreの素材IDと受け取った全バイトを照合するAPIを追加した。2つの版でID重複、ハッシュ省略、別テイク、上限を含む各50ケースが合格した。両版の公式スキーマでも25組の素材リストを照合した。導入済みサンプルはDaybreakの元テイクに一致し、TypeScriptのstrict型検査も通過した。先行の曲名編集コミットはCI全5ジョブが合格した。

`develop @ 833dfd8eb3c7d11f80e50ffee27609716b738cb8` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46402454722) · [API](../sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id)

## 曲名を変えたスコアから同じ録音を開く

JavaScriptとPythonの保存結果はバイト単位で一致し、曲名以外のバイト、元のスコア、WAVを保持した。保存したスコアの相対URIから元のWAVを開いて照合できた。同名で再保存するとエラーになり、既存ファイルも保持した。先行例のCIで自動生成APIリファレンスのリンクの更新漏れを検出し、該当項目を再生成した。

`develop @ 8fd9e43f373dbcec48792d5c36afe6cc2d39b7e6` · [Daybreak](../../../OVERVIEW.ja.md#standalone-media)

## 単体Coreと一緒に届いた録音を照合

同じ長さの元テイクと別テイクを導入済みの両SDKで区別した。ハッシュ省略、ファイル欠落、存在しない素材IDを含む各5ケースを確認した。図解とサンプルは既存のバイト照合APIを使う。次はスコアだけを編集して保存したときのURIとハッシュの保持を確認する。

`develop @ 625956fcf29cc61c065a9acd1732c09e2151b6ff` · [Daybreak](../../../OVERVIEW.ja.md#standalone-media)

## インストール済みCLIとスキーマの検証

MIDI区間読取はWindows、Ubuntu、macOSのCI全5ジョブで合格した。Windowsで同じ導入済みパッケージを使ってCLI試験も単独で完走した。素材参照試験でPythonの起動をまとめ、変更前後で208項目の合格と順序が一致した。次は単体Coreと一緒に受け渡すWAVを照合する。

`develop @ e4658330ed65b43920336a0ce9428a32366ae484` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46398574228)

## 開発版SDKでMIDIコントローラーレーンを表示

両SDKで6種のメッセージ、半開区間、クリップ開始前の位置、ベンドの保存値と診断を共通50ケースで確認した。既存の音素30ケースも両言語で合格した。D4を伸ばしたサンプルからCC・AT・ベンドを読み、図と実行例を整備した。API索引はTypeScript 390、JavaScript 276、Python 486、C++ 89、Rust 37項目。

作成したnpmパッケージとwheelを別環境にオフライン導入し、両言語で図の4イベントを再現した。TypeScriptのstrict型検査も成功した。各言語のインストール後の50ケースが通った後、ローカル一括試験は既存CLI試験で3分の上限に達し、CLIを個別に再検証中。

`develop @ 9379a295d8c807719596e9e7e1d2d2ec633b5f4b` · [MIDI](../../../guides/ja/score.md#midi-messages) · [API](../sdk/API_REFERENCE.md#read-the-midi-messages-under-a-held-note)

## クリップに記録されたMIDIメッセージを読む

macOS再試験後にCI全5ジョブが成功し、配布物5点を照合してローカルタグを作成した。自動承認レビューがmainとタグのプッシュを拒否したため、SDK 0.7.0を明示した公開承認を待つ。

次工程では、保存されたMIDIメッセージのスキーマ28ケースと、持続音サンプルの元のスコア位置・選択区間の期待値7ケースを照合した。

`develop @ 939b7eff69bf72608fc67f3c12c682296a213386` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46389287698) · [JSON](../../../../sdk/fixtures/core-midi-event-window.json)

## SDK 0.7.0 の配布検証

初回のmacOS配布試験は、継承スキーマの検証中に15分の上限に達した。Windows・Ubuntuの配布試験と両ネイティブプレビュー試験は通過した。失敗したジョブのみ再実行した。

`develop @ 939b7eff69bf72608fc67f3c12c682296a213386` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46389287698)

## 2026-11-30　SDK 0.7.0 音素区間の実装と資料

両SDKで共通30ケースに合格し、サンプルはCore 6.0.0正式スキーマに適合した。4言語の図解と実装由来のAPI索引を更新した。TypeScript 388、JavaScript 275、Python 484、C++ 89、Rust 37項目。次はCIでインストール後の検証を行い、公開ファイルを照合する。

`develop @ 424ae04079db5be92cd8473c80e972fffd5b4cc4` · [.github/workflows/sdk-distribution.yml](../../../../.github/workflows/sdk-distribution.yml) · [API](../sdk/API_REFERENCE.md#read-the-consonant-before-a-note)

## 2026-11-30　SDK 0.6.0 正式公開

Windows・macOS・Ubuntuで、インストール済みの両SDKが歌詞の共通16ケースに合格した。ネイティブプレビュー2ジョブも成功した。Windowsで配布物を別途オフライン導入し、掲載サンプルの出力とTypeScriptのstrict型検査を確認した。公開ファイル5点を再取得し、検証済み成果物と全バイトおよびSHA-256が一致した。

発行コミット `0258b7f5c0b54965588183e8330a7696a8a4578c`

[GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46379308278) · [SHA-256](../../../releases/receipts/SDK-0.6.0.json)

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

READMEで選んだ言語のまま、OSTFの全体図、使い方、規格の閲覧版、プログラミング言語別のAPI項目に進めるようにした。英語・日本語・スペイン語・簡体字中国語の全体図では図中の説明も切り替わる。API項目の言語リンクは同じ識別子を指し、各版から共通の宣言とサンプルに移動できる。 [資料一覧](../README.md) · [全体像](../../../OVERVIEW.ja.md) · [APIリファレンス](../../../../sdk/reference/README.ja.md)

各言語に共通の例、コードブロック、公開名、参照先、図を照合する検査を追加した。機械翻訳を含む閲覧版には対応する原文へのリンクを付けた。対象は現行のリポジトリ資料で、公開済みの規格とSDKの配布ファイルは発行時の内容を保つ。今後のAPI変更時も各言語の該当項目を同時に更新する。

4言語の閲覧経路472ページで、延べ5,044件のAPI項目（各言語1,261件）、内部リンク58,185件、翻訳図87点を照合した。別途、4種類の全体図を含む91点をブラウザーで描画し、文字のはみ出しがないことを確認した。

## 2026-11-30　SDK 0.5.0 正式公開

タグ `sdk-v0.5.0` の発行コミットは `706fd8395183b200f1551cae15e13e27e636ff02`。Windows、Ubuntu、macOSの配布試験と、Ubuntu・macOSのネイティブプレビューの計5ジョブが成功した。各配布環境のインストール済みパッケージで演奏順43ケース、譜面位置24ケース、Lite 13ケースが両言語で通過した。Windowsの新規導入先でも、従来の反復譜は5音、2回目の伴奏を休ませた譜面は4音という掲載例をJavaScriptとPythonで確認し、TypeScriptの公開型をstrict設定でコンパイルした。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46349240209) · [再現用の譜面とプログラム](../../../../examples/sdk/visit-note-window)

GitHub Releasesの全5ファイルを公開URLから取得し、配布前のファイルと全バイト・長さ・SHA-256を照合した。タグの日本語・英語マニュアル、演奏図、サンプル譜、全体図、API総合索引とPython索引も公開URLで発行コミットと一致した。次回は歌唱ソフト向けに、保存済みの歌詞とノートを譜面の指定区間で引き渡す要件を整理する。 [公開照合記録](../../../releases/receipts/SDK-0.5.0.json) · [図解](../../../guides/ja/score.md#visit-parts)

## 2026-11-30　SDK 0.5.0 発行候補

Core 6.0.0 の有限演奏プランで、各 Visit の Part がトラックの固定演奏・無音を切り替える例を追加した。演奏順検索のシグネチャを維持し、TypeScript／JavaScript と Python の両方で同じ43ケース、従来の譜面位置検索24ケースを確認。外部演奏が必要な場合と未指定のトラックが残る場合は、範囲外の Visit も含めて診断する。 [変更したAPI](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window) · [共通ケース](../../../../sdk/fixtures/core-visit-note-window.json)

SDK出力から、反復時に伴奏が休み、メロディーの別テイクが鳴る図を生成した。4言語の操作例・導入ガイド・配布名を更新。API宣言と索引を照合し、42ページ・1,261項目・内部リンク7,902件・音楽図10点と、マニュアル・サンプル135ページの545の参照先を確認した。規格・フィールド定義は6.0.0の既存のPart規則で足りる。次に発行候補コミットの隔離配布試験を行う。 [図解と操作例](../../../guides/ja/score.md#visit-parts) · [リリースノート](releases/SDK-0.5.0.md)

## 2026-11-30　SDK 0.4.0 正式公開

発行コミットは `e5d1349362e521b0b485b79b09baf6e4d7215999`、タグは `sdk-v0.4.0`。Windows・Ubuntu・macOSの配布試験とUbuntu・macOSのネイティブ検証が成功した。macOSの配布試験は初回にスキーマ検査が15分でタイムアウトし、同一コミットの該当ジョブを再実行した。両言語のインストール済みSDKで、新しい演奏順検索27ケース、既存の譜面位置検索24ケース、Lite検索13ケースが通った。言語別APIリファレンス42ページの1,261項目、内部リンク7,899件、音楽的な挙動を示す9図の参照を確認した。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46344595467) · [サンプル譜面と読み込み例](../../../../examples/sdk/visit-note-window)

公開URLから5ファイルを取得し、検証済みの配布物と全バイト、長さ、SHA-256が一致した。タグ上の全体図・解説ページ・API総合索引・Pythonの索引も認証なしで取得し、発行コミットの内容と照合した。Windowsの新規導入先では、掲載したJavaScript・Pythonの例が同じ5音を出し、TypeScriptの公開型をstrict設定でコンパイルできた。次回は同じVisit内で固定演奏と無音のトラックが混在するケースを両言語に追加する。 [公開ファイルの照合記録](../../../releases/receipts/SDK-0.4.0.json)

## 2026-11-30　OSTF全体図と仕様分野別API索引

Liteの短いコード譜、Coreの演奏用Score、素材を含むOSTFP、ホストとツールが交わす提案を一つの図に整理した。言語別リファレンスは各公開項目に対象文書・契約を付け、変換のように複数にまたがる操作を両方の索引に載せる。これは既存仕様の読者案内で、規格・APIの適合要件は既刊の定義に従う。5言語の全1,261項目に分類を付与し、APIリファレンス42ページの内部リンク7,899件と全体図への11の参照先、マニュアル・例134ページからのリンク先540件を確認した。Web表示用に全体図をローカルで描画して確認。SDK 0.4.0のソース配布に収録する。 [全体図](../../../OVERVIEW.ja.md) · [APIリファレンス](../../../../sdk/reference/README.ja.md)

## 2026-11-30　SDK 0.4.0 発行候補

元コミット `3d424fd`。単体Core 6.0.0の固定有限プランを対象に、TypeScript/JavaScriptの `readCoreVisitNoteWindow` とPythonの `read_core_visit_note_window`、両言語の `CoreVisitNote` を追加。既存のSource Tick APIを維持した。共通27ケースで反復、Visit別Comp・明示的無音、Section連続・ギャップ・ゲート切断・上限・診断を両言語で検証し、既存のCore 24ケースも両言語で通過した。[譜面](../../../../examples/sdk/visit-note-window/repeat.ostf) · [契約とパラメーター](../sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

図は同じ譜面位置から出る2回のメロディーをSDK実行結果から作図する。目的別索引、言語別API、導入資料、日英ほか4言語の譜面マニュアルと実行例を更新。規格および全フィールドの定義は既存のノート・カット・Compの規則で足りるため6.0.0を維持。C++・Rustの宣言は既存プレビューの範囲。リリース候補コミットの隔離配布試験と公開ダウンロードの照合に進む。

## 2026-11-30　SDK 0.3.0のAPIを音楽制作の目的から選ぶ

5言語の索引に「したいこと → 最初に呼ぶAPI」を追加した。各公開項目の冒頭に用途と得られる結果を記し、引数・戻り値・型メンバーは検索可能なテキストで掲載する。C++のコード区間では、譜面を開く関数からコード譜の表示に使う区間をたどれる。[目的別APIリファレンス](../../../../sdk/reference/README.ja.md)

分割前後のノート、ベロシティ、テンポと秒、コードの区間、表情カーブ、直列DSPの入力・出力を図示し、Core・Liteの範囲選択図も該当操作に掲載した。ノート分割では同じ音高で20 tickの休符、DSPでは左チャンネルの先頭サンプル +1 が2フレーム後に −2 となることをPython SDKの出力で確認。テンポ図はC++のクロック検証例を用いた計算例。全8図をローカルで描画して確認した。[作図の入力と計算](../../../../tools/api_reference_music.py)

公開宣言との再生成比較、5言語の42ページ・1,256項目の用途・結果、図と相互参照のリンク先を確認した。SDK本体の変更、配布物の再構築、公開済みタグの更新は行っていない。次のAPI追加時も用途と結果を記し、有限Visitで同じ小節を再訪するときの再生順と保存位置を説明する図を、対応する実装例と一緒に整備する。

## 2026-11-30　SDK 0.3.0 正式公開と図解リファレンスの検証

発行コミット `34e9873cfacbd09ce21e701a5977a63fda7b70a5`、タグ `sdk-v0.3.0`。TypeScript 381宣言、JavaScript 272実行時エクスポート、Python 477公開名、C++プレビュー89宣言（オーバーロードを含む）、Rustプレビュー37公開項目を掲載。42ページのリンク5,994件と参照SVG 1,142点を検査した。宣言との再生成比較を3環境の配布CIで実施。C++の型と同じ綴りを含む関数にも別の画像・節を割り当てた。 [言語別リファレンス](../../../../sdk/reference/README.ja.md)

Windows・Ubuntu・macOSの配布と、Ubuntu・macOSのネイティブ検証の計5ジョブが成功。Windowsでも発行用npm・wheelを新規導入し、掲載したTypeScript・JavaScript・Pythonの入門例、Coreの24ケース・Liteの13ケースを両実装で確認。区間図の再生成結果はコミットと同一。C++17・Rust 1.85.1の入門例もコンパイル・実行した。GitHub Releasesの全5ファイルを公開URLから再取得し、配布前の長さ・SHA-256・全バイトと一致した。 [検証記録](../../../releases/receipts/SDK-0.3.0.json) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46335619232)

次回は、同じ区間を繰り返す有限VisitとVisit別Compを含む譜面で、演奏順とSource Tickの対応を決める。規格は6.0.0。高度な音声処理・外部エンジン連携等はSDK対応表で継続する。

## 2026-11-30　SDK 0.3.0 発行候補と全公開APIの図解

単体Coreの区間検索を両言語で実装し、境界・スコープ・採用Comp・打楽器・不正値等を共通24ケースで確認。5言語のAPI索引に宣言、利用例、入出力図を対応付けた。候補コミットで配布検証を行い、発行後に公開物を照合する。 [図解リファレンス](../../../../sdk/reference/README.ja.md) · [使用例](../../../../examples/sdk/core-note-window)

## 2026-11-30　SDK 0.2.0 正式公開と規格・楽曲ライブラリ

発行コミット `0b35ca83e6264ce060f213eda53320a97cf42434`、タグ `sdk-v0.2.0`。Windows・Ubuntu・macOSで両言語の配布パッケージとスキーマを検証し、Ubuntu・macOSのネイティブプレビューを含めたCI全5ジョブが成功した。Lite区間検索は共通入力13ケースと能力照会を各言語で検証。Windowsで発行対象npm・wheelを新規導入し、読譜例の音高列 `[60, 67, 64]` と再生成図のバイト一致を確認した。規格本文は6.0.0を継承する。

ソースZIPに規格案内、図解、5.4の原例13点、6.0の譜面・プロジェクト、Daybreakの試聴音源を収録。5.4の13点は旧公式リポジトリのGit blobとも一致した。公開URLから全5ファイルを再取得し、検証済みファイルとのバイト一致・長さ・SHA-256を確認した。次はCoreの複数トラックと有効Takeをまたぐ区間検索の契約・共通入力を作る。 [公開版](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.2.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46331487998) · [公開ファイルの照合記録](../../../releases/receipts/SDK-0.2.0.json)

## 2026-11-30　正式規格・デモ曲をリポジトリの入口に配置

4言語のトップから6.0.0本文、正式規格ZIP、楽曲一覧、試聴音源へ直接進める。5.4と同じ `docs/SPECIFICATION.md` には版別の読み順と継承資料を掲載した。旧公式リポジトリの `examples/` と固定配布ZIPを照合し、13ファイルを `examples/5.4/` に原本のまま収録した。旧デモ曲「A path into the chorus」はSDKの移行経路で6.0.0に変換し、単体Scoreと同一のScoreを内包するManifest 2.0.0のプロジェクトを `examples/6.0/` に収録した。「Daybreak」では元譜と部分編曲の違いを2本のWAVで聴き比べられる。規格とSDKの機能変更はない。 [規格案内](SPECIFICATION.md) · [デモ曲](../examples/README.md)

Windowsで旧版13点のSHA-256とバイト長、6.0曲の単体・内包Scoreの完全一致を確認。6.0の2曲4ファイルをTypeScript・Pythonの両Validatorで読み、89ページから439のローカル参照先を確認した。次にこの配置を含むコミットの配布物を検証する。

## 2026-11-30　公開済み規格の出典リンクを配布検査で扱う

SDK 0.2.0の配布候補の3環境試験で、6.0.0本文に記録済みの正式リリースページをZIP内のファイルとして検査し、失敗した。出典を示す当該版の公式URLを識別し、ローカル依存資料の存在、目録・スキーマのハッシュ検査を継続する。失敗した候補の配布物は発行に使用しない。規格本文、SDK、マニュアルのリンク先や図の内容に変更はない。

## 2026-11-30　区間検索の能力宣言

区間検索をImplementation Profileの `lite-note-window` として照会できるようにした。両言語の能力照会で、Liteへの要求は制限確認を要する `unknown`、Coreへの要求は `unsupported`。この区別を配布試験にも組み込んだ。上の操作に対応する図は同じ検索結果を表示するため変更不要。0.2.0の配布には能力宣言を含むコミットを使用する。

## 2026-11-30　SDK 0.2.0 配布候補

0.1.0版の配布と最新のガイド修正 `fd938ea` を起点に、単体Lite旋律の区間検索を両言語に実装した。全曲の既存の次数・単位・イベント上限を継承し、空範囲でも入力を検査する。仕様原典は固定5.4の `docs/OSTF_LITE.md` §5–7、6.0.0本文のD6-102。規範とスキーマの変更はない。

WindowsでTypeScriptのビルド、両言語で各13ケース（境界、同時音、入力保持、拒否等）を確認した。実データから描くピアノロールと再生成コード、4言語の操作例、両SDKのリファレンス、導入図のパッケージ名を更新した。全API索引を生成し、ローカルのマニュアル・サンプル87ページの参照を検査した。次に候補コミットで3環境の隔離配布検証を行い、成功した配布物をGitHub Releasesに掲載して再取得する。 [使用例](../../../guides/ja/score.md#note-window) · [リリースノート](releases/SDK-0.2.0.md)

## 2026-11-30　SDKのインストールとコード譜の実習

4言語のインストールガイドを更新した。配布パッケージの選択とバージョン確認を図で示し、4小節のコード譜と読み取り用スクリプトは音楽データを扱う任意の実習に移した。AI開発ガイドからもこの実習を参照できる。 [インストールガイド](../../../guides/ja/start.md) · [コード譜の実習](../../../guides/ja/score.md#first-chart)

Windowsの新規Node.jsプロジェクトとPython仮想環境で、譜面やサンプルスクリプトを置かずに導入し、どちらもSDKを読み込んで `0.1.0` を表示することを確認した。案内ページの内部リンクとアンカーを確認し、更新した5点のSVGをレンダリングした。

## 2026-11-30　配布版SDKの導入とAI開発の図解実習

4言語で、GitHub Releasesのファイル選択からLiteコード譜の表示までを案内する実習と、Codex・Claude Codeで同じ譜面のリハーサル用ツールを作る実習を追加。SDKの導入成功例には実行出力の抜粋、AI開発には手順図・依頼文・参考差分・合否条件を掲載した。旧AIガイドの「配布準備中」を発行済み0.1.0への導線に改めた。目的別の15項目は入力・処理・確認方法から既存の利用図と実装図に進める。 [インストール・目的別索引](../../../guides/ja/start.md) · [AI開発](../../../guides/ja/build.md) · [読譜のソース](../../../../examples/sdk/first-chart)

検証では公式Releaseのnpm・wheelのSHA-256と手元の記録を照合。新規フォルダーでNode.js 24.19.0／npm 11.17.0、Python 3.12.14の仮想環境にそれぞれオフライン導入し、両方ともSDKの版は0.1.0。元譜の4行、コピーの最後のGをDmにした差分、不正入力での失敗、入力バイトの保持を、両言語の読譜例と参考差分で確認した。終端を加えた出力は最終行が `[11520,15360) G`。ライブラリの配布内容に変更なし。

4言語28ページのローカルリンク1278件（節リンク338件）と、各言語15項目の利用図・実装図への接続を検査。配布マニュアルの既存リンク検査も通過した。Codexの起動方法はローカルCLIヘルプと公式文書、Claude Codeの起動方法は公式文書を照合。両製品の対話セッションや生成コードの品質を測定したものではない。今後実機の操作画面を掲載する場合は、クライアント版・対象言語・確認した作例をともに記録する。

## 2026-11-30　図・譜面・音で追える6小節の制作実習

4言語のREADMEと目的別マニュアルに試聴実習を追加。6/8の曲「Daybreak」で、Liteによるコード共有、Core 6.0.0への移行、特定小節の編曲、OSTFPへの保存を追える。JavaScriptのコード譜表示とPythonによる生成・読込をSDK 0.1.0の配布版で実行した。別の固定例でDistributed Session 0.7の重複イベントが1件として受理されること、Daybreakの2分割逆順取得で元の7116バイトとSHA-256が一致することを確認。 [実習](../../../guides/ja/workshop.md) · [入力と処理コード](../../../../examples/sdk/workshop)

人工音による移調・分離・欠損の修復と、歌声ソフトに音節を渡して音高、倍音、共鳴、子音、息の各設定を変える例を収録。新規WAV 10点、元のScoreと編曲後のOSTFP、実データから描く図3点の再生成がバイト単位で一致。伴奏の2テイクは指定範囲外のPCMが一致し、曲の差分は第4小節のベースノートのみ。40 msの欠損は左右から求めた40フレーム周期で原音と一致し、歌声2テイクは冒頭1020フレーム以降が一致した。

両言語の配布版Validatorで元譜・編曲譜・歌詞付きScoreと編曲後のパッケージを確認。Lite 1.0／Core 6.0のスキーマ、4言語20ページのローカル参照962件（節リンク230件）と配布マニュアルの既存リンク検査も通過した。次に実演奏や歌唱製品を使った例を追加する際は、許諾済みの素材、エンジンの版、原音、処理結果を対応付ける。AI作曲・実楽器の分離品質・自然な歌唱・実ネットワークの同期精度は本教材の測定対象外。

## 2026-11-30　制作例と単機能の組み込み手順を図で対応付けた

READMEから、3人で同じ4小節を作る例と各章の実装手順に進める。15の制作例に入力・処理・出力または分岐の図を追加した。日本語・英語・スペイン語・簡体字中国語ごとにSVGを同梱し、歌声の5つの制御項目には個別に試聴する箇所を示した。[SDKの部分導入と歌声受け渡し](../../../guides/ja/score.md) · [自動アドリブの実行例](../../../guides/ja/sessions.md#adlib) · [時間伸縮の試聴](../../../guides/ja/audio.md#warp)

配布版SDK 0.1.0でLite変換の能力宣言、4小節の和声、ボーカル3音の発音・音高・開始時刻（2500／3125／3750 ms）、セッションの権限者、DSPの出力を照合。Gの小節で5音が境界内に収まり、Fに変更すると対象外として空の候補を返した。両ValidatorおよびLite・Core・Audio Model断片のスキーマ検査も成功した。4言語の16ページでローカル参照666件・節リンク90件を確認し、実装図60点を描画した。

48 kHz・440 Hzの合成単音のWAVを再生成して全バイトを照合。フレーム数は24000と36000、正方向のゼロ交差は220回と330回。先頭・末尾の各12000フレームは一致した。図は両ファイルの5 msごとのRMSから作成した。[WAVの生成例](../../../../examples/sdk/anchored_sustain.py)

この試聴結果は既知の周期を持つ単音の例で、実演や歌唱の品質は未測定。次回実エンジンの例を追加する場合は、対象素材、エンジンの版、変更区間と比較音源を対応させて記録する。

## 2026-11-30　4言語の目的別マニュアルと単機能の実装例

GitHubのREADMEと3冊のマニュアルで英語、日本語、スペイン語、簡体字中国語を選べる。各章から言語を切り替えると同じ題材に移る。15枚の図でLite譜・コード進行・歌声受け渡し、共同制作・分散セッション・クラウドDAW・AI生成、単機能の音声ツールを解説した。[楽譜と歌声](../../../guides/ja/score.md) · [共同制作とAI](../../../guides/ja/sessions.md) · [音声編集](../../../guides/ja/audio.md)

配布版SDK 0.1.0で、Liteの4和音を両言語で展開し、歌詞とノートの対応、セッションの権限者、ゲイン・ディレイの出力を掲載例と照合した。両言語のValidatorでScoreとセッションを検査した。新しいLiteとCoreのサンプルおよびAudio ModelのJSON断片5件を各スキーマと照合した。リンク検査では74資料から283の参照先を確認し、図とナビゲーションはSVGを描画して確認した。[Liteの4小節](../../../../examples/sdk/four-bars.ostfl) · [3母音のScore](../../../../examples/sdk/three-vowels.ostf)

次に実エンジンを統合する際は、今回の設計例に対して入出力、対象区間外の保持、試聴結果をそのエンジンの版とともに記録する。今回の検証範囲は文書とSDKサンプルで、歌声の自然さ、ステム分離の精度、ネットワーク越しの同期は未測定。

## 2026-11-30　OSTF 6.0.0 と汎用SDK 0.1.0を正式発行

規格・SDKに独立したタグ `ostf-v6.0.0`、`sdk-v0.1.0` を付け、どちらも検証済みコミット `d64393976ac76e5874f2ac4789f5e077de8994b3` に結び付けた。前回の検証済みnpm、wheel、ソースZIPをそのまま配布した。規格ZIPは同じ監査記録の目録と全52ファイルを照合して梱包し、再展開して検査した。

GitHub Releasesの公開URLから5ファイルすべてを認証なしで取得し、全バイト・長さ・SHA-256を照合した。各ファイルの識別情報は `STATUS.json` の `publication.githubRelease` に保存した。SDKコードの変更や再ビルドは行っていない。次の開発対象はC++・Rustのプレビュー拡充、追加DSP、高度なオーディオ編集、外部エンジン連携。npm・PyPIへの登録は別工程。 [GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

## 2026-11-30　OSTF 6.0とSDK 0.1.0の発行準備完了

発行対象コミット `d64393976ac76e5874f2ac4789f5e077de8994b3` で、Windows Server 2022、Ubuntu 24.04、macOS 15にnpmとwheelを隔離導入し、SDKの能力宣言、CLI、適合試験、配布ファイルの照合に成功した。C++・RustのプレビューもUbuntu・macOSで試験した。 [3環境の配布試験と2環境のネイティブ試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46314573220)

同じコミットから作ったソースZIP 2個がバイト単位で一致した。Windowsで展開した291ファイルのCRCと目録の290件のハッシュを照合し、固定5.4の89ファイルを復元した。マニュアルとサンプル61件から226の参照先を確認した。ローカルのnpm、wheel、ソースZIPの名前・長さ・SHA-256は[検証記録](../../../../STATUS.json)の `releasePreparation` にある。

正式発行は所有者の指示を待つ。追加のDSP処理、C++・Rustの操作拡充、実製品同士のOSTF Tools相互運用は今後の開発として追跡する。

## 発行準備対象のSDK 0.1.0と公開API索引

SDKの配布版を0.1.0にそろえ、版に合う導入例と変更履歴を用意した。[公開API索引](../sdk/PUBLIC_API_INDEX.md)はTypeScriptの公開宣言376件、SQLiteの追加入口1件、Pythonの公開名473件を各定義に結び付ける。配布試験が索引をソースと照合する。生成文書で外側のProduction pinを省略した場合も、有効なコンテキストのProduction pinを内側の実文書と照合する。

RC5の[3環境の隔離配布・ネイティブ試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46313275334)が成功した。Windowsの0.1.0でTypeScriptの76試験、Pythonの66試験、18スキーマと両CLIの試験、61資料から226参照先へのリンク照合が成功した。新規に検査した公開名と宣言元も一致した。Validator変更後の[RC5配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46313873041)も成功した。0.1.0の正確な配布ファイルとクリーン環境での実測は次の工程で記録する。

## Validatorで入れ子の生成スナップショットと再現性グラフを検査

両言語に版を指定したOSTFP読込と生成コンテキスト検査を追加した。独立した上限で内側のOSTFPを開き、親の音楽状態と比較する。両Validatorが新しい形式を自動判別し、再現性1.1.0の主張・観測・資源・処理の参照を調べる。[APIと戻り値](../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot)

WindowsでTypeScriptのビルドと18スキーマを含む両SDKの適合試験が成功。正常なZIPの終了値は0。内側に別のScoreを格納して全メンバーのダイジェストを更新した例と、存在しない主張を指す観測は、両CLIとも終了値1で同じ文書・JSON Pointerを返した。入力ZIPのバイトを再照合した。次は発行対象となる資料と、指定したSDK配布物の隔離インストールを照合する。

## 分散・生成・再現性の全構造を持つ6.0文書

D6-103で3種の付随文書の版を採用した。原典5.4スキーマとの差分を許可した箇所に限定し、軽量な準備済みセッション・証拠文書も受理する。両SDKの一般読込に版結合、権限者とアクティブID、資源束縛の検査を追加した。[独立した作成例](../../../../examples/sdk/full_companions.py)

WindowsでTypeScriptのビルドと76試験、Pythonの66試験、全18スキーマのコンパイル、59資料・158参照先の照合、両SDKによる公開配置との適合試験、19系列・89原典の照合、旧目録版6の再読込に成功した。新規ZIPで共有するスナップショット資源、セッションイベント、Scoreの保持、権限者・対象ID・pinの不一致を確認した。SDKはRC5。次は候補Validatorが新しい役割の組み合わせを扱う経路と、隔離インストールでの配布検証を確認する。

## 未知の補足文書と必須指定の保持

配布目録版6のManifestとSDK RC4の一般読込で、第三者の補足・メタデータ文書を扱えるようにした。Windowsで両SDKが任意・必須文書のバイナリをそのまま取り出し、ZIP原本と必須指定を保持した。既知のLite本文との不一致、予約済み系列を別の役割へ置く入力、対応範囲外の曲名編集を拒否した。15スキーマのコンパイル、版5の既存配布物の再読込、59資料・157参照先の照合が成功。[追加文書の規則](../spec/6.0/NATIVE_MIGRATION_DRAFT.md#任意補足文書)

RC3の[隔離配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46310922639)が成功した。次に5.4の生成・再現性・分散セッションの全構造を新しい6.0プロジェクトに束縛する方法を策定する。

## 自作のScoreからOSTFPを作成する

SDK RC3に `packageScore` / `package_score` を追加した。ホストが指定するIDと題名でManifestを作成し、Scoreの原本バイトを格納し、ZIPを読み直した結果を返す。固定5.4と6.0に対応する。[空のScore](../../../../examples/sdk/empty-score.ostf)と[両言語の保存手順](../sdk/DEVELOPER_GUIDE.ja.md#自作スコアを新規プロジェクトとして保存する)を追加した。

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

Core `6.0.0` とManifest `2.0.0` の結合、付随6役割の版、新規スキーマ10件のURIを規格側で決定した。候補版を読み書きしている利用先では、採用に伴うデータの再書き出しは不要。固定5.4と初期草案には、それぞれ従来の版結合を適用する。[規格の判断](../spec/6.0/DECISIONS.md#5-d6-101--60-のネイティブ識別子)・[機械可読の版](../../../../registry/native-migration-draft-1.json)

Windowsで採用前後の配布目録を比較し、スキーマ15件とライセンス1件の全記録が一致した。両方の配置でスキーマ15件をオフラインコンパイルした。継承19系列の台帳検査、草案の18スキーマ・外部参照65件の照合、両SDKの候補版結合試験が成功。試験には6役割を同時に使うOSTFP、5.4への投影、元ZIPの復元、採用した付随文書の版を改変した目録の拒否を含む。先行する[DSP](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46301752100)と[SDKの5つのoffer](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46302412589)の配布CIも成功。次は、5.4の19系列の規範と6.0の差分を、オフラインで読める配布物の入口から辿れるようにする。

## 利用先から照会できるSDKの操作と制限

両SDKのImplementation Profileで、単体Lite変換、ExpressionのSource Tickレーン取得、ノートvelocity提案、Portable DSP直列レンダリング、固定OSTFPの比較観測作成を別々のofferとして照会できる。ホストは系列・版・操作に加え、各claimの制限も読める。Windowsのソース版で両宣言が固定スキーマに適合し、5件のofferと全claim・依存宣言が一致した。[操作の一覧](../sdk/API_REFERENCE.md#describe-this-implementation)

TypeScriptのビルドと全74試験、Python全64試験、継承19系列の台帳検査が成功した。隔離インストール後の宣言一致も配布監査に追加した。この時点で新しい配布監査結果は未取得。次工程はCore・Manifestと付随文書の版結合を規範本文、台帳、スキーマ生成で照合し、発行前に決定できる識別子を確定する。

## Portable DSPのゲインと整数遅延から音声を出力

48 kHz・ステレオの3フレームに、逆相の2倍ゲインと2フレームの遅延を適用した。テール込みの5フレームが固定版・移行した候補版ともに期待バイトと一致した。出力補正量は1、サブノーマルは正のゼロ。入力が非有限の場合と乗算オーバーフローでは、失敗したフレーム・チャンネルを報告し、それ以前に完了したフレームだけを返した。固定例04の複合グラフは対応範囲外として拒否した。[入力グラフ](../../../../examples/sdk/serial-delay.dsp.json)・[両SDKの呼出規約](../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

WindowsでTypeScriptビルド・全74試験、Python全64試験、固定資料と契約台帳の照合、サンプルDSPの固定スキーマ検査が成功。固定版の17契約すべてに限定した実装経路がある。モジュール全体の適合、Productionのミックス、楽器や他のDSPノードは別途検証する。次は、測定した操作と制限をSDKのImplementation Profileから利用先が読み取れるようにする。観測作成工程の配布CIは成功した。[配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46301049029)

## 保存結果の比較から新規Observationを作成

固定例09で、25バイトの素材が宣言どおり保持されていること、参照の36バイトとは一致しないこと、両方のJSON値が等しいことをTypeScript・Pythonで測定した。新規Observationには実行時刻、観測者、環境、比較した素材IDと真偽値を記録した。合計61バイトの上限を60に下げた比較は両SDKが拒否した。原本に収録された3件の `not-run` を維持し、実行結果1件を加えた両サンプルの出力が固定スキーマに通った。[TypeScript/Nodeの例](../../../../examples/sdk/observe_equality.mjs)・[Pythonの例](../../../../examples/sdk/observe_equality.py)

WindowsでTypeScriptビルド・全73試験、Python全63試験が成功。固定5.4 SDK Contractで部分実装は16操作となった。次はPortable DSPの対応プリミティブで、明示的なクロックとサンプル列を入力して実際の音声出力を計算する。条件付き比較や生成プロセスの再実行は残る。先行するExpression解釈の配布CIも成功した。[配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46300401463)

## Expressionのノート提案と競合を実行レポートに記録

固定例03と6.0候補版の両方で、ホストが許可した先頭ノートのvelocity提案は60、保存された値は80となった。同順位で値が異なる2レーンは `priority-tie` として両方のIDを報告し、数値を返さなかった。共通の派生例14件で必須レーンの優先、重み付き平均、偶数丸め、クランプ、所有Clipと発音位置などを確認した。[試験入力](../../../../sdk/fixtures/expression-velocity.json)

WindowsでTypeScriptビルドと全72試験、Python全62試験、固定資料と契約台帳の照合が成功。17契約のうち15操作に部分実装がある。次はReproducibilityの保存結果のバイト一致を実際に測定し、観測記録を作る。Portable DSPの実レンダリング、Expressionの演奏時計と他の宛先も残る。先行するレーン計算の配布CIは成功した。[配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46299582278)

## 固定版と候補版のMusical Expressionレーンを計算

固定例03と移行した候補版で、Source Tickの7例を両SDKで計算した。線形レーンでは15,360で0.5、46,080で0.825となり、終端61,440では値がない。段階レーンは終端直前まで0.5を保持した。未知の語彙、予約語彙と矛盾する下限、後続点の時刻重複・値域超過も検出した。Scoreのvelocityは80のまま。WindowsでTypeScriptビルド・全71試験、Python全61試験、固定資料19系列・89ファイルの索引検査が成功した。[共通入力](../../../../sdk/fixtures/expression-source-lanes.json)

次は固定例03のノート所属、発音位置、複数レーンの優先順位、数値マッピングを使ってノートへの提案を求める。先行する提案作成工程の配布CIはUbuntu・macOSで成功した。Source Tick上限工程の過去の実行ではmacOSの配布ジョブが失敗し、後続の音声時計・契約台帳・提案作成工程で配布検査が成功している。[提案作成のCI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46298442609)・[過去の実行](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46296755749)

## 閉じた音楽スナップショットから編集提案を作成

両SDKで固定例08から、曲名とリビジョンだけを変更する747バイトの提案を作成した。提案原本のSHA-256は `349cdf46b53eeea51122260a04f05f19b9ab2174678b696e894b5b906a346ce1` で一致し、受信側は保持した二つの目録と素材から提案を再構築し、文書の変更範囲を確認できた。保護された曲名の変更、未宣言の変更、上限より1バイト大きいメッセージは拒否した。歌詞のテキスト素材を追加・削除する別例では、素材の宣言と文書側の参照を両SDKで照合した。[使い方と送信例](../sdk/DEVELOPER_GUIDE.ja.md#編集前後のスナップショットから提案を作る)

WindowsでTypeScriptビルド・全70試験、Python全60試験が成功した。素材の差分レシピ作成は残作業。17契約のうち14操作に部分実装があり、Expression解釈、Portable DSPレンダリング、観測文書作成の3操作は未実装。次は固定例03の語彙・レーン・解釈規則を使い、実際に計算した値と競合の証拠を扱う。先行する音声時計の配布CIは成功。[配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46297334499)

## 17のSDK契約と公開APIの対応を照合

素材の範囲読み出し、目録、フラグメント、トランザクションの準備・照会・確定・破棄、生成ジョブの受け付けについて、公開APIと実行試験を照合した。台帳には13操作の部分実装を記録した。編集提案の作成、Expressionの解釈、Portable DSPのレンダリング、Reproducibility観測文書の作成の4操作には実装が残る。SDKの対象範囲と進捗記録が食い違えば、固定版の17操作を照合する検査が失敗する。[操作別の実装と制限](../sdk/API_REFERENCE.md#sdk-contract-coverage)

WindowsでTypeScript全69試験、Python全59試験、固定資料19系列・89ファイルと契約台帳の照合が成功した。次は閉じた二つの音楽スナップショットから、文書の編集許可範囲と保護範囲を照合してEfficient Exchangeの提案原本を作成する。原典は固定配布物内の `docs/SDK_CONTRACT.md` §3。[固定版の展開手順](../baseline/README.md)

## 音声素材の時計で秒数上限を照合

固定例04を候補版に移行し、Productionの `source-audio` に束縛された48,000 HzのPCM WAVEで、末尾14,400フレームが十進値0.3秒と一致することを確認した。末尾の1フレームでは、1/48,000秒を挟む二つの十進上限を両SDKが区別した。範囲外の終端、空区間、上限ゼロ、Manifest側の素材IDを渡した場合も共通ケースで検査した。[開発者向け使用例](../sdk/DEVELOPER_GUIDE.ja.md#音声素材の末尾から03秒を選ぶ)・[8件の共通ケース](../../../../sdk/fixtures/source-frame-limits.json)

WindowsでTypeScriptのビルド、バイト契約46試験とGeneration Exchange 9試験、Pythonのバイト契約42試験とGeneration Exchange 5試験が成功した。固定資料19系列・89ファイルの参照検査も成功した。候補APIの範囲は、パッケージに束縛された整数PCMの素材内時刻。前工程の配布CIはこの記録の時点で実行中。次はSDK Contractの17操作について、機械可読の実装状態と既存の実行証拠の食い違いを解消する。[前工程の配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46296755749)

## 元の譜面と演奏順で異なる長さを比較

候補Core 6.0.0のSource Tickと単一の有限VisitのPerformance Tickについて、元のJSONに書かれたBPMと秒数上限を整数比で比較する規則をD6-104に採用した。両SDKで同じ入力を使い、逆順のVisitでは冒頭480 Tickが譜面上で0.48秒、演奏順で0.24秒になることを確認した。テンポ変更をまたぐ0.72秒について、上限ちょうどと `0.719999999999999999` の超過も識別した。[入力例](../../../../examples/sdk/decimal-clocks.candidate.ostf)・[仕様判断](../spec/6.0/DECISIONS.md#8-d6-104--id時間変換)

WindowsでTypeScriptビルドと45試験、Pythonの41試験、初期草案と候補版のスキーマ・SDK統合検証が成功。128区間と129区間の境界、譜面末尾、未宣言の長さ、固定5.4への誤適用を検査した。19系列・89ファイルの固定資料参照も照合した。次の工程は、音声素材の実サンプルレートと素材内のSource Frame範囲を同じ秒数上限に照合すること。前工程の音楽スナップショット投影は配布CIで成功した。[配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46295585170)

## 親プロジェクトから音楽スナップショットを作成

両SDKに固定5.4の投影を実装した。Score、Production、Expression、DSPとその束縛を保持し、生成・再現性・交換履歴と履歴専属の素材を除く。結果には元のZIPと省略パスを返す。音楽文書と履歴が同じDSP係数を参照する場合に、係数の完全バイトと音楽側の束縛が残ることを確認した。所属不明の補助文書や、意味を判定できない拡張を含む親の投影は保留する。[サンプル](../../../../examples/sdk/musical_snapshot.mjs)・[4つの照合値](../../../../sdk/fixtures/musical-snapshot-projection.json)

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

両SDKに `selectOffer`・`select_offer` を実装した。ホストはモジュール契約版、文書版、操作、機能IDと上限を同時に指定できる。宣言に記録された依存関係も確認し、条件を満たす最初のofferと、それまでに調べた候補の診断を返す。対応が不明な私有機能は未解決になる。固定例では、ローカルで縮約できるofferと閲覧だけのofferを併せて初めて満たせる要求は選択されない。[4つのofferのサンプル](../../../../examples/sdk/implementation-offers.json)・[ホスト側のコード](../sdk/DEVELOPER_GUIDE.ja.md#複数のofferから選ぶ)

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

同じノートを保持できても、Liteには楽譜のパート・譜表やサステインペダルのCC64を記録できない。両SDKが `/notation` に `notation-data`、`/tracks/0/clips/0/midiEvents` に `midi-expression` を返すよう修正した。Windowsで両言語の単体・パッケージ厳密変換試験が通過した。入力例は公開移行APIを経て候補Coreとなり、ローカル配置・公開予定配置の15スキーマを用いる検査も完走した。[共通試験入力](../../../../sdk/fixtures/lite-collapse-cases.json)

直前の `ade0410` で追加した隔離npm・wheelのLite試験は、Ubuntu 24.04とmacOS 15の配布ジョブで成功した。ネイティブ候補の2ジョブも成功。`STATUS.json` のGitHub保存状態をリモートdevelopの実態に合わせ、正式リリースの有無を明示した。[CI実行記録](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46281624693)

次は、OSTFPでProductionやExpressionを含むとき、パッケージ全体の拒否報告から対象の文書と意味を特定できる範囲を固定版のLite変換規則と照合する。正式リリースの残作業は規範本文と版の確定、公開SDKの対応範囲の決定、対象配布物の検証。

## OSTFP全体のLite書き出しで失われる位置を照合

Manifestにだけ存在する別タイトルを `manifest.json` の `/title` に `unsupported-field` として報告するよう、両SDKを修正した。同じ報告書で `arrangement/melody.ostf` の複数トラック、または歌詞文書・フレーズの損失を位置付きで取得できた。拒否報告書のSHA-256とバイト長は入力ZIP全体と一致した。WindowsでTypeScriptビルドと厳密変換2試験、Pythonの対応2試験に成功した。

配布監査ではnpmとwheelからこの4試験を実行する。Python試験は実際にロードしたモジュールの場所も照合する。前段の `d4ec448` はUbuntu・macOSの4ジョブで成功した。[CI実行記録](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46280953809)

次の確認は、この変更を含むコミットからの隔離配布監査と、厳密なLite書き出しで記譜やMIDI表現を含む場合の損失分類。正式規格の版結合とSDKのリリース対象操作の確定は継続する。

## Liteで保持できないトラック・歌詞・サブタイトルを特定

両SDKの厳密なLite変換で、2本のトラックは `/tracks` に `multiple-tracks`、日本語の歌詞と対訳を別文書にした例は `/lyrics/documents` と `/lyrics/phrases` に `lyrics-structure` を返すよう修正した。以前はいずれも `unknown-required-semantics` だった。既存の構造上の拒否、入力の識別情報、出力を作らない条件を維持した。[両言語共通の試験入力](../../../../sdk/fixtures/lite-collapse-cases.json)

候補Coreの編集APIでサブタイトルを追加し、5.4へ投影してから厳密なLite変換を試した。両言語の拒否報告書は全項目が一致し、固定版スキーマの `$defs/ConversionReport` を通過した。対象は投影後の固定Core、位置は `/song/subtitle`。WindowsでTypeScriptのビルドと該当する厳密変換試験、Pythonの `test_bytes.py` 34件、候補スキーマ検査が成功した。一つ前の `dc02dd2` はUbuntu・macOSの配布とネイティブ候補の計4ジョブが成功した。[CI実行記録](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46279527128)

次は、同じLite損失分類をOSTFPのScoreメンバーに対して検証し、同時に生じるManifest側の損失と各文書の位置が独立に残ることを確認する。

## 19系列の候補対応表とLiteからの往復

固定5.4.0から継承する19系列について、候補で用いる文書版、固定版で交換する範囲、保存・移行の扱いを互換性資料にまとめた。`tools/check_conformance_inventory.mjs` で全19系列の版、系列の過不足、固定配布物89メンバーを照合した。[互換性資料](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

日本語歌詞と分数時刻を持つ固定Lite例 `examples/01-song.ostfl.json` を両SDKで展開・移行し、候補Core 2,459バイトが両言語で一致した。逆投影した固定Coreと、厳密なLite変換後に再展開したCoreもバイト一致。Windowsで15スキーマの候補検査を実行し、ローカル配置と公開予定配置の両方で成功した。移行修正 `f6f51a0` の隔離配布とネイティブ候補はUbuntu・macOSとも成功した。[配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46278913014)

次は、候補で編集したScoreにLiteで表現できない項目がある場合について、厳密な逆変換の診断位置と原本保持を両言語で照合する。正式リリース判定には各系列の規範差分、公開識別子とSDKの対応操作の確定が残る。
