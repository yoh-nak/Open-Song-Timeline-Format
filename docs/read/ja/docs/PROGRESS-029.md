<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-029.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-029.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-029.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-029.md)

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

[記録一覧](PROGRESS.md) · 2801–2900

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

Windowsで配布の一括検証を再実行し、隔離インストール、候補スキーマ、単体ScoreとOSTFPの往復を確認した。同じ配布物のハッシュ、パッケージ情報、記録した診断も再照合した。 [実行記録](../../../../STATUS.json)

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
