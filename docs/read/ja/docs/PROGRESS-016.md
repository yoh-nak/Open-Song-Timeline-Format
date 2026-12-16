<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-016.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-016.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-016.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-016.md)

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

[記録一覧](PROGRESS.md) · 1501–1600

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
