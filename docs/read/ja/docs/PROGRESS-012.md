<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-012.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-012.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-012.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-012.md)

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

[記録一覧](PROGRESS.md) · 1101–1200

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
