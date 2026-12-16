<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-015.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-015.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-015.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-015.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)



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

[記録一覧](PROGRESS.md) · 1401–1500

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

developの59c7aa0bから、TypeScript版の外部セッションが編集・再読込時に行うOSTFPのバイト比較を、最大64 KiBずつに分けた。別々に読み込んだ同一データでは再読込通知が出ず、末尾の1バイトだけ違う編集は確定でき、Undoで元の内容に戻ることを確認した。TypeScriptビルド、対象回帰試験、Windows VST3の音声付きOSTFPとCore単体の参照試験が通過した。公開APIと規格の変更はなく、正式リリースは保留。同期の第三者DAW試験は対応アダプター待ち。 [再読込の実行例](../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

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
