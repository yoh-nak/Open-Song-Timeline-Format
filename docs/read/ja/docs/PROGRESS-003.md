<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-003.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-003.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-003.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-003.md)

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

[記録一覧](PROGRESS.md) · 201–300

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

<a id="2026-11-27--ostfp-validator-cli"></a>
## 2026-11-27 — OSTFP バリダター CLI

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
