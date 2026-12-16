<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-014.md)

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

[記録一覧](PROGRESS.md) · 1301–1400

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

developのb268f869から、JavaScriptとPythonの共有セッションに再読込APIを追加した。未保存・古い改訂は拒否し、同じバイト列では通知も履歴も変わらない。新しい保存内容を取り込むと既存の購読に新改訂を知らせ、以前のUndo履歴を終了する。SQLite参照例で、ビュー生成失敗時の状態維持と、再読込した内容を基準に次の保存が成功することを検証した。TypeScriptビルド、JavaScript 83件・Python 72件のテスト、独立プロセス例とWindowsの素材付きOSTFPの保存競合試験、4言語のAPI照合が通過した。次は音声付きOSTFPで再読込と保存先の改訂トークンを連携する。実DAWと一般ファイルは未検証。SDKの正式リリースは保留。 [図とAPI](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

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

developの2388fb69から、JavaScriptのSQLite参照例で、編集中の参加者を接続したままセクション情報の読み取り専用へ変更した。同じ通信経路からの旧購読による読み取り・通知・編集と、別の参加者による新しい購読IDの利用を拒否した。Undo後は、遅延した曲名の応答を退け、許可されたセクションだけを再取得した。SQLiteの保存改訂は進まなかった。JavaScriptの独立プロセス試験が通過した。次はWindowsのVST3参照試験を保存済みスコアから得たビューと接続する。第三者DAWは未検証。SDKの正式リリースは保留。 [図と手順](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

## SDKで読み取り範囲と編集権限を同時に切り替え

developのe56fcf78から、JavaScriptとPythonのProject Syncホストと共有セッション管理役に購読差し替えAPIを追加した。SQLiteに保存した曲名を再読込した後、編集許可をセクションの読み取り専用へ切り替えた。旧購読による参照・通知・編集を拒否し、Undo後には遅延した曲名の応答を捨ててセクションだけを再取得した。無効な範囲を指定すると切り替え前の購読が維持された。TypeScriptビルド、JavaScript 83件とPython 72件のテスト、両言語の参照例、4言語のAPI資料の照合が通過した。第三者DAWは未検証。次は別プロセスの参加者を接続したまま差し替えを検証する。SDKの正式リリースは保留。 [図と手順](../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

## 実VST3の購読を切り替えたときに旧通知を破棄

developの3f421ebfから、WindowsのVST3参照試験に、旧プロジェクトの改訂4の通知を待機させたまま、新しいプロジェクトの読み取り許可へ切り替えるケースを追加した。ホストが旧通知を破棄し、失効済みの読み取り元が取得を拒否した。Toolは新しいセクション情報を改訂1で読み、改訂2の通知後に更新した。LLVM-MinGWで再ビルドした実VST3とC++の単体試験が通過した。第三者DAWは未検証。実ホストの制御経路、保存、Undoを使った相互運用確認が残る。SDKの正式リリースは保留。 [通知の流れと再現手順](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#verify-a-queued-notice-across-a-subscription-change)

## 管理役が停止しても保存前の記録から結果を照会

developの51072729から、JavaScriptとPythonでSHA-256とバイト長を使う保存記録照会を追加した。保存前に操作情報をSQLiteへ記録し、JavaScriptの管理役を確定直前または直後に停止させて、別プロセスで復帰を検証した。確定済みなら元の保存改訂を取得でき、記録のない操作は、別の管理役が後から同じバイト列を保存しても未確認のままだった。TypeScriptビルド、両言語の対象テストと相互照会例、JavaScriptのプロセス間例を実行した。実DAWと一般ファイルの保存復帰は未検証。次は `sdk/cpp/tests/tools_project_sync_vst3.cpp` のネイティブ読み取り・同期試験で、許可範囲の差し替えを確認する。SDKの正式リリースは保留。 [図と手順](../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)

## JavaScriptとPythonで同じSQLiteの保存記録を照合

developのcc5d0a7dから、JavaScriptとPythonの別プロセスが同じSQLiteファイルを順に開く実行例を追加した。同じスコアを異なる操作IDで保存し、両方向で相手の保存改訂を確認した。操作を同じ内容で繰り返しても保存先の改訂は2のままだった。実DAWと一般ファイルの保存復帰は未検証。次は `examples/sdk/daw-extensions/shared-session-processes.mjs` で保存前に操作情報を永続化し、応答を受け取る前に管理役が停止しても保存を照会できるか検証する。SDKの正式リリースは保留。 [図と手順](../../../../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

## 保存応答を失ってもSQLiteの操作記録から確定を確認

developの1dc96a70から、JavaScriptとPythonのSQLiteアダプターに、チェックポイントと保存操作の記録を同時に確定する機能を追加した。JavaScript参照例では応答を落とし、書き込みを再送せず1回の照会で元の保存を確認した。別の管理役が後から保存しても、その操作の改訂を参照できた。両言語で操作IDの不一致と記録作成失敗時の一括ロールバックを検証した。TypeScriptビルド、JavaScript 83件・Python 72件と4言語のリファレンス照合が通過した。実DAWと一般ファイルは未検証。次はJavaScriptとPythonで同じSQLiteファイルを開き、保存操作の記録を相互に照合する。SDKの正式リリースは保留。 [図と手順](../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

## 管理役が同じ保存先を使うときの上書き競合を検証

developの5f856bc8から、別の管理役がSQLiteに先に保存すると、古い管理役による上書きを拒否する試験を追加した。別プロセスがスコアを元のバイト列へ戻した後も、保存先の改訂が先に進んでいるため競合を検知した。編集中の改訂3と保存先の新しい内容・改訂はいずれも保持された。JavaScriptの独立プロセス例と両言語の共有セッション例を実行した。実DAWと一般ファイルの条件付き保存は未検証。次は保存確定直後の応答喪失を再現し、再送前に保存済みかを確認する。SDKの正式リリースは保留。 [図と手順](../../../../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

## 管理役の再起動後に保存済みスコアから復帰

developの452f9f8eから、JavaScriptの共有セッション例を別々の管理役プロセスで実行した。SQLiteに保存した改訂2のスコアをバイト単位で復元し、保存していない改訂3の編集は復帰後に現れなかった。旧購読IDを拒否し、新しい購読で改訂1から開始した。復帰前後でSQLiteの改訂は同じだった。JavaScriptのプロセス間例と両言語の既存の共有セッション例が通過した。実DAWは未検証。次は同じSQLite保存先を開いた別の管理役が先に保存した場合の競合を確認する。SDKの正式リリースは保留。 [図と手順](../../../../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

## DAW拡張機能の共有セッションを独立プロセスで検証

developの0a728950から、JavaScriptの参照例で編集側とエフェクト側を別プロセスに分けた。エフェクト側は曲名編集後にセクション時刻だけを最新改訂で読み直し、別のプロセスの購読IDによる取得、未許可の編集、遅延した旧ビューは拒否された。セッションを開き直すと新しい購読が必要になった。JavaScriptのプロセス間試験と、両言語の既存の共有セッション例を実行した。新セッションはメモリ内で開き直した。次は管理役を別プロセスで再起動し、SQLiteの保存済みスコアから復帰を検証する。実DAWと正式リリースは保留。 [図と手順](../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

## 取消応答を失っても状態照会で受付を復元

developのeb613209から、TypeScript／JavaScriptとPythonの接続SDKに、提供元が記録した取消受付を返す項目を追加した。JavaScriptは認証付きローカルHTTP、Pythonはローカルアダプターで、SQLite保存直後の応答喪失を再現した。再接続後の照会で受付が分かり、生成や取消は再送されず、保存先の改訂も変化しなかった。TypeScriptビルド、Generation ExchangeのJavaScript 9件・Python 5件、両言語のAI接続例3本ずつを実行した。実サービス、実DAW、分散保存先は未検証。次は `examples/sdk/daw-extensions/shared-session.mjs` の参加者を独立プロセスに分けて検証する。SDKの正式リリースは保留。 [図と手順](../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)

## 復帰した生成ジョブの状態照会と取消を認証付きHTTPで検証

developの6a906c54から、JavaScript参照提供元に状態照会と取消の経路を接続した。取消権限なし・範囲外・別利用者を拒否し、SQLiteへの書き込み直前に失効した場合も改訂が変わらないことを確認した。有効な取消では受付を記録し、処理側が確定した後の照会で初めて `cancelled` が返った。両言語の再起動例とGeneration Exchangeのテストを実行した。実サービス・実DAW・分散保存先は未検証。次はSQLiteへの取消保存後に応答を喪失させ、再認可後の状態照会で受付を復元できるか検証する。SDKの正式リリースは保留。 [図と手順](../../../../examples/sdk/daw-extensions/README.md#check-and-cancel-the-recovered-job)

## 認証付きHTTPで再起動後の生成ジョブに復帰

developの31a2f7cfから、TypeScript／JavaScriptとPythonの提供元用SDKに復帰認可を確認するコールバックを追加した。TypeScriptのビルド、Generation ExchangeテストのJavaScript 9件・Python 5件、両言語の再起動例が通過した。JavaScriptのローカルHTTPでは、新しい認可で同じジョブを取得し、期限切れ、照会中の失効、別の提供元・曲の範囲・利用者、異なる依頼バイト列を拒否した。復帰による再送とSQLiteの改訂変化はなかった。実サービスの認証と実DAWは未検証。次は `examples/sdk/daw-extensions/generation-ai-restart.mjs` に認証付きの状態照会と取消を接続し、失効後に取消が保存されないことを確かめる。SDKの正式リリースは保留。 [図と手順](../../../../examples/sdk/daw-extensions/README.md#authenticated-recovery-over-http)

## クライアント再起動後も生成依頼を再送せずに復帰

developの55969c55から、送信前に依頼の識別情報を保存し、新しい認可と元のバイト列で既存ジョブを照会するSDK機能を追加した。TypeScript／JavaScriptとPythonの例は別々のクライアントプロセスを起動して、受理応答を失っても二度目の送信や保存先の更新なしで同じジョブへ戻れることを確認した。認証主体や送信バイト列が異なる復帰と、保存済みの依頼の二重送信は拒否された。次は、認証付き搬送で失効と再認可を検証する。SDKの正式リリースは保留。 [図と手順](../../../../examples/sdk/daw-extensions/README.md#resume-after-a-client-process-restart)

## APIリファレンスの一覧を表に統一

developの32f69639から、TypeScript、JavaScript、Python、C++、Rustの分類別・A–Z・分野別ページのAPI一覧を、API名・使う場面・得られるものの表に統一した。公開メンバーと宣言への索引も表にした。4言語の閲覧版を再生成し、GFMで分類別とA–Zの説明が一致することを確認した。日本語版のLite分類をPC幅とモバイル幅で描画した。今回の変更は資料と生成処理のみ。SDKの開発はAI接続のプロセス再起動からの復帰を継続する。 [APIリファレンス](../../../../sdk/reference/README.ja.md)

## 受理応答を失った生成依頼を再送せずに復帰

developの7dd51505から、TypeScript／JavaScriptとPythonに保存済みのSubmissionを読み取り専用で照会する経路を追加した。SQLite参照提供元が依頼を受理した直後に応答を落とし、再接続後に同じジョブへ復帰した。元のSubmitと異なる内容・別依頼者・別メッセージの応答を拒否し、復帰時に二度目のSubmitも保存先の更新も発生しないことを確認した。次はクライアントの再起動後に認可と依頼の対応を復元する手順。実サービスと実DAWでの接続は未検証。SDKの正式リリースは保留。 [復帰の図と再現手順](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

## SDKのAI接続管理をGeneration Exchange 1.1へ接続

developのc30c1448から、TypeScript／JavaScriptとPythonに固定Submit用アダプターを追加。SQLiteの参照提供元で実メッセージを使い、承認済みバイトとの不一致、別の応答ID・依頼者の拒否、再接続後の再送防止、取消拒否・受付・確定の区別を両言語で確認した。実サービスの認証、ネットワーク搬送、実DAWと管理役の再起動は未検証。次は参照例で、受理後に応答を失った依頼を同じ仕事として確認する手順を検証する。SDKの正式リリースは保留。 [メッセージの流れと再現手順](../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

## OverviewのAI接続図とSDKの共通接続管理

developの6788d9a5から、Overview冒頭に4言語のAI接続図へのリンクを置き、TypeScript／JavaScriptとPythonに同一プロセス用の接続管理役を追加した。模擬提供元で範囲外送信、別の呼び出し元、切断後の応答、重複送信、再接続時の同じ仕事の照会、取消未確認と取消済みの区別を検証した。次は参照アダプターを既存のGeneration Exchangeの実メッセージに接続する。提供元の認証、実DAW接続、プロセス再起動後の復帰は未検証。SDKの正式リリースは保留。 [図](../../../OVERVIEW.ja.md#generation) · [参照例](../../../../examples/sdk/daw-extensions/README.md#connect-to-a-mock-ai-provider)

## AI接続・切断を共通仕様として草案化

developの3d466939から、DAWと拡張機能のAI接続、送信権限、候補の採用、切断と取消、既存ジョブへの再接続を図解付き草案に追加した。4言語の図と案内リンクを確認。SDK変更と実サービスへの接続はこの工程の対象外。次は模擬提供元で接続の失効、遅延応答の破棄、取消確認、同じジョブへの再接続を再現する。 [AI接続・切断仕様案](../../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

## Overviewの全体図にOSTF非対応DAWでの利用経路を追加

developの95535fa3から、4言語の全体像と関連図に「外部Core／OSTFP → 対応プラグイン → DAWに音声出力」の経路を追加し、複数参加時の管理役と、OSTF Toolsを確定する対応ホストの役割を示した。全体図5枚をブラウザーで描画し、図中の文字の収まりと案内リンクを確認した。今回の変更は資料のみ。製品間通信の参照試験を継続する。 [OSTFの全体像](../../../OVERVIEW.ja.md#daw-extensions)

## OSTF非対応DAWで使うプラグインの動作を図解

developの145ac026から、外部OSTFから歌声を出す経路、共有セッションでの改訂通知とUndo、保存先の競合を図解した。日本語・英語・スペイン語・簡体字中国語の図12枚をブラウザーで描画し、文字のはみ出しと重なりを確認した。仕様草案、全体像、Toolsガイドから図解へ案内する。今回の変更は資料のみ。製品間通信と一般ファイルの条件付き上書きは前工程からの継続項目。 [図解ガイド](../../../guides/ja/external-ostf.md)

## OSTF非対応DAW向けの共有セッションをSDKに実装

developのb6f74bd2から、TypeScript／JavaScriptとPythonに共有セッション管理役を追加した。Coreスコアを使い、権限別の取得、古い提案・重複提案の拒否、確定・Undo・Redo、SQLiteの別接続による保存競合、単体 .ostf の別名出力を両言語で検証した。仕様のシーケンス図、公開API索引、リファレンス、再現例を更新した。実DAW、製品間通信、一般ファイルの条件付き上書きは未検証。次は共有セッションの参照例を独立プロセスに分け、購読を接続へ結び付けて失効と再接続を検証する。SDKの正式リリースは保留。 [図と再現手順](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

TypeScriptのビルド、既存のToolsテスト14件、PythonのToolsテスト12件、読み取り・同期の参照例、公開API索引の再生成と照合、仕様・例のリンク確認が通過した。

## OSTF非対応DAWでのファイル保存とプラグイン間共有を策定

developの7009b07fから、独立取込・ファイル交換・共有セッションの違いと、管理役への明示参加、編集・Undo、保存競合、参照素材の保持を草案に追加した。4言語の案内先と進捗JSONを確認。SDK・搬送・外部保存の実装は未検証。次は仕様案の適合試験に沿って二つの参照クライアントと管理役の保存競合を再現する。 [共有セッション仕様案](../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)

## DAW拡張機能の読み取り・同期プロファイルを具体化

`develop` の `02997877` から、改訂1の要求・許可・取得・終了、Source Tickの時間範囲、部分ビューと権限失効を定義した。TypeScript SDK 0.12.0-dev.0をビルドし、`node examples/sdk/daw-extensions/read-sync.mjs` でファイル取込の分離、歌詞とセクションの個別取得、確定とUndo、旧応答の破棄、権限失効、再接続、正当な空ビューを確認。既存のTools同期サンプルも通過した。

実際の歌声・音声処理、VST3・M4Lの搬送、ホストへの書き戻しは未検証。次は `sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp` の読み出し契約を確認し、スコープ、旧応答、失効の試験を独立したネイティブ参照クライアントで再現する。 [図と手順](../../../../examples/sdk/daw-extensions/README.md)

## DAW拡張機能のOSTF相互運用を草案化

`develop` の `a5d84237` から、ファイル取込、ホスト取得、同期、編集提案を定義した。歌唱音源、エフェクト、M4Lを対象に、読み取り権限、再生時の状態切替、ホストによる確定・Undoを記載した。4言語の導線、仕様案と解説の相対リンク、STATUS.jsonの構文を確認。SDK変更や新しい接続の実行検証はこの工程の対象外。次は仕様案の適合試験表を基に、歌唱音源とエフェクトの取得・同期を同じプロジェクトで検証する。

[DAW拡張機能の相互運用仕様案](../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

## OSTF Toolsの仕組みを5枚の図で解説

発見と合意、編集の確定、別Toolへの同期、VST3の搬送、保存先を4言語で図解した。

[OSTF Toolsの仕組み](../../../OVERVIEW.ja.md#tools)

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

[JSON全項目図への入口](../../../OVERVIEW.ja.md#schema-trees)

## 全JSONパラメーターを仕様書の画像として図示

全階層、スキーマの説明、参照先の番号を画像内に配置した。索引から形式別の全項目図とファイル間の参照図を開ける。

[JSON仕様の全項目図](../../../images/schema-diagrams/README.md)

## 全JSONパラメーターの参照ツリーを生成

スキーマから現行版の項目ツリーを生成するようにした。追加のオフライン版には、OSTF Liteなど5.4で固定した全スキーマも収録する。

[JSONパラメーターのツリー](../../../OVERVIEW.ja.md#schema-trees)

## MIDI・楽譜の変換とプラグイン状態を図解

MIDI 2.0、表現制御、DAWproject、MusicXML、楽譜記号、プラグイン状態を6枚で図示した。楽譜記号を保持し、再生値の生成過程を記録する変換設計を追加した。

[変換と再生の設計](../../../guides/ja/score.md#format-exchange)

## 歌唱データと歌唱ソフトへの受け渡しを図解

声部と歌詞の時間関係、歌唱表現の保存、Synthesizer VとVOCALOIDへの受け渡し設計を3枚の図で説明した。製品別のプロジェクト変換と実機での往復は未検証。

[DAW](../../../guides/ja/score.md#vocal-arrangement)

## 曲とDAWの保存項目を図示

実際のデモを使って、曲のtick、クリップ内のノート位置、原音のフレーム、ZIP内の素材参照を図示した。再生中のトランスポートと、反復演奏・テイク・オートメーションの保存項目も追加した。

[DAW](../../../OVERVIEW.ja.md#song-storage)

## トラックからミキサーへの接続を図示

トラック、MIDIイベント、歌唱情報、音源、録音入力、ミキサー設定、バスのつながりを4言語で図示した。配布例で同じチャンネルの通常出力とセンドを確認できる。

[DAW](../../../OVERVIEW.ja.md#track-connections)

## 2つのチャンネルから同じバスへ送る

メロディーと録音から同じパラレルバスへ送れます。センドIDは、無効なセンドも含めてミキサー全体で一意にします。同じIDが現れると、後から現れたセンドの位置を duplicate-send-id で示します。

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp)

## 歌唱レーンとサーバーでの呼び出しを図示

全体像の図にメロディー・コーラス・表示歌詞・発音歌詞と保存先を追加した。C++でOSTFP、RustでCoreを開き、どちらも曲名とトラック名をブラウザーに返す流れを示した。

[DAWのトラック](../../../OVERVIEW.ja.md#daw-tracks) · [サーバーの経路](../../../OVERVIEW.ja.md#choose-sdk)

## DAWのトラックとマスターの保存先

DAWの5つのレーンをLite・Core・Production Sessionの保存項目と対応させた。制作文書付きの例ではメロディーと録音が同じmasterへ送られ、スコアだけの例には制作文書がない。Windowsの画面を使わないC++・Rustの使用例で同じ曲名とトラック名を読み取った。Webの窓口はアプリ側が用意する。

2枚の図を4言語で描画し、文字が枠内に収まることを確認した。Core原本の時計を読む実装は、Windows、Linux、macOSでCI全5ジョブが合格した。

[DAW](../../../OVERVIEW.ja.md#daw-tracks) · [SDK](../../../OVERVIEW.ja.md#choose-sdk) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46472468393)

## スコアに保存したテンポでオーディオの境界を求める

Windows上で、元の十進数から独立に計算した分数との比較と不正入力の拒否を含む65件に、C++とRustの使用例がそれぞれ合格した。ファイル読み込みを共通化したC++の録音素材の照合例も54件すべて合格した。

`develop` · `e4a6a75c3bdd380332c337fc57b7b6444ac57fe6` · [selection_frames.cpp](../../../../examples/sdk/selection_frames.cpp) · [check_native_sample_frames.py](../../../../tools/check_native_sample_frames.py)

## オーディオの選択境界で端数フレームを保持する

Rustで原本の十進テンポを読み、44100 Hzで最初の1 tickが441/10フレーム、2拍全体が63504/1フレームになることを確認した。Windowsのライブラリ試験は22件合格し、外部フィクスチャ用の10件をスキップした。実行例はC++用の参照ベクトル112件と、独立に分数計算した72件に一致した。

Lite拡張子改訂のCIはWindows・Linux・macOSで全5ジョブが合格した。 [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46464967447)

`sdk/rust/src/score_frames.rs` · [selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

C++の概要APIはBPMをdoubleで保持し、その格納値に対する正確なフレーム数を返します。480 PPQ・44100 Hz・120.1 BPMの1 tickでは、C++の概要からは64651283713228800/1408547695956241、Rustで原本を読むと55125/1201です。120 BPMならどちらも735/16です。

## Liteの曲を .ostfl で保存する

6.0系のdevelopでは、新規Liteの曲を `.ostfl` で保存します。5.4の例で使われた `.ostfl.json` も引き続き開けます。変わるのはファイル名だけです。

改名した5曲と5.4の原典例1曲を両SDKで展開し、曲の内容が一致した。6曲ともPython CLIでLiteに書き戻して再展開し、同じ内容を確認した。改名した5ファイルのSHA-256は元の値と一致した。

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

## Rustで選択区間の秒数を読む

Rustプレビューで、62.5 BPMと125 BPMにまたがる2拍を1.44秒と計測した。Windowsのライブラリ試験は20件合格し、別途フィクスチャを要する10件はスキップした。

`sdk/rust/examples/selection_time.rs` · `examples/sdk/decimal-clocks.candidate.ostf`

## 3拍子の2小節を試す

3拍子の2小節を図示し、導入済みの両SDKで展開と逆変換を実行した。復元した演奏データが一致し、Python CLIのレポートは入出力の実バイトに一致した。重複キー、丸められる数値、変更されたID、セクション外のノート長、曲の言語一覧と歌詞の言語の区別を含む追加の9ケースも各SDKで確認した。

`develop` · `cd759baa2ef54e38246f9b3a2e241b51262030c1` · [practice.ostfl.json](../../../../examples/sdk/practice.ostfl) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46456710895)

## 曲を切り替えても変換元を特定する

JavaScriptの公開変換API 5種と、プロジェクトの書き出しを拒否する場合を試験した。ホストの選択ファイルを呼び出し直後に切り替えても、継承したgetterで渡したURI、エラー時の元ファイル、プロジェクト内のスコアの位置が書き出し開始時の値に一致した。

`develop` · `a7fa0b1357a765890fa2a7adc82e9144454a4bf3` · [CoreからLiteへ](../../../guides/ja/score.md#lite-projection)

## 開いたファイルから書き出し操作を選ぶ

単体スコアとスコアだけのプロジェクトを区別する対応宣言を両SDKに追加した。宣言と選択を確認する試験は各言語2件とも合格した。前工程で時間切れになったCLI試験は同じ配布物を使った再実行で合格した。別のJavaScript試験で、書き出し中にファイル選択を変えると、元のスコアの識別情報に変更後のURIが付くことを確認した。次は呼び出した時点の入出力URIを保持する。

`develop` · `b536d10f874b7bba55a964ae67b3ff1cef4998c7` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46454156801)

## スコアだけのプロジェクトから4つのコードを渡す

JavaScriptとPythonで music/rehearsal.ostf に置いたスコアから4つのコードを書き出し、許可した省略項目を1件ずつ記録した。言語一覧の省略が未許可の場合、プロジェクトIDが違う場合、付随文書がある場合の拒否を確認した。出力のSHA-256は各SDKが実際に生成したバイトから求める。TypeScriptの厳密な型検査でも成功レポートの省略項目を読めるようにした。

`develop` · `2729f05d02fe1c08832d94bfa01b1fd300c4d8b7` · [rehearsal.ostfp](../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../../../../examples/sdk/lite-projection/list-omissions.mts)

## Liteに書き出せないときに元の曲を残す

副題だけを省略する設定では、以前の両SDKは言語一覧の位置だけを返し、拒否レポートがなかった。開発版は元データ全体の識別情報、指定された方針、残った拒否理由を記録する。JavaScript・Pythonで既存の厳密変換を含む対象試験各3件が通った。4言語の手順は同じコード進行の図を共用する。次はスコアだけを収録したOSTFPで明示的に省略項目を選べるようにし、元のパッケージの識別情報とスコアのメンバーパスを検証する。

Windowsで導入したnpmパッケージとwheelは同じ拒否レポートを返した。サンプルのスコアとレポートはそれぞれのスキーマに適合した。スコアだけを収録したプロジェクトでも両方の厳密変換はアーカイブを識別し、サブフォルダにあるスコアの副題と言語一覧を指した。

`develop` · `50329c68d0b4109ec9e783446480d2a85db77d4f` · [CoreからLiteへ](../../../guides/ja/score.md#lite-projection) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46446500277)

## 候補版の回帰試験でインストール先のValidatorを使う

混在PCMの例と監査記録の交換はd15fae7cで全5ジョブに合格した。9b6edad0では候補版に追加した隔離試験がソース側のValidatorを呼び出し、ソースをビルドしていないLinux環境で停止した。グラフと監査記録の両方を、検証対象のnpmパッケージが提供するValidatorで調べるように修正した。

修正後のWindows配布試験では、npmとwheelの隔離インストールから回帰試験まで完了した。今回は所有者の指定によりdevelopでの開発を継続し、正式公開は保留する。

次のLite工程に向け、曲の副題と言語一覧を両方持つスコアで、副題だけを省略するよう指定した。言語一覧の位置は返ったが、入力を識別する拒否レポートは得られなかった。次は入力の識別情報、省略方針、拒否理由、Lite出力がないことを両SDKで検証する。

`develop` · `9b6edad0e4ed9ebae31e96e31db6348b0e4b2523` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46442330128) · [SDK 0.11.0](releases/SDK-0.11.0.md)

## RMSで小さな差を保持し、候補版の配布範囲を確定

d15fae7cでは、最大振幅差33個の後に最小差34個を並べると、RMSが1.4036199695327995に丸められた。許容値1.4036199695328では、サンプル対を逆順にするだけで合否が変わった。修正後の両SDKはどちらの順序でも1.4036199695328022を返し、整数とDecimalによる独立計算と一致した。観測の回帰試験をパッケージ導入後にも実行するようにした。

候補版SDK 0.11.0はクリーンなコミットに対して検証する。3つのCI環境でインストール後の版・対応宣言、単体とプロジェクトのPCM例、監査記録の双方向交換を確認し、配布用ソースZIPの収録内容とチェックサムを照合する。候補版の収録内容を固定した後は、残っている共通操作の開発に進む。

`develop` · `d15fae7cbd2784ecee85140c40f5e756a5c8617b` · [SDK 0.11.0](releases/SDK-0.11.0.md) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

## チャンネル数が違う録音の監査記録をSDK間で交換

WindowsにインストールしたJavaScript・Python SDKで、24ビットのステレオと16ビットのモノラルを使うテスト用プロジェクトからそれぞれ監査記録を出力した。各Validatorは相手が保存した記録を読み、プロジェクトと両録音の識別情報を照合し、入力に問題のある6ケースも正しく拒否した。ピーク差・RMSの計算結果は生成していない。4言語のガイドに、2フレームの値から比較を中止する理由を読み取れる図を追加した。

dedc7a76の配布CIでは、新しい実行例を追加した3つの言語別APIページが以前のテストを指していたため、生成物の一致確認で停止した。APIページと各言語版を再生成した。次は修正後の配布CIを確認し、録音比較の範囲で候補版を固定する。

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/ja/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
