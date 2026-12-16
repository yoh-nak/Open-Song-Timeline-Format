<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-020.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-020.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-020.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-020.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)



SDK 1.1.16を公開候補として準備した。1.1.15の配布物を直近の互換性基準にし、候補自身の3環境で配布と受入を確認する。

公開済みSDK 1.1.15の配布物と現行SDKを照合し、Pythonの呼び出し形式592件と、旧版・開発版をまたぐチェックポイントの保存・復元を確認した。配布CIが検出したScore APIの翻訳不足を補い、4言語版を再生成した。

3環境の受入報告に保存済みコンプの候補IDの検証を加えた。実測したWindows報告を受理し、候補やケースの欠落、リージョンIDの差し替え、重複した原本ID、復号前の試聴許可など7種類の改変を拒否した。

GitHub ActionsのLinux・Windowsで、移設したPackage C SDKを使うOSTFP素材復旧試験と保存済みコンプの照合が通った。配布検証が検出したAPIリファレンスのずれを、現行のSDK宣言から再生成して修正した。macOSのネイティブ試験は実行待ち。

Package C ABIが、所属とミュートが整合する保存済みテイクグループについて、採用コンプの出力を保持レンダー候補の保存リージョンIDに含めるようになった。Windowsでは未変更のSDK 1.1.15 Cクライアントで採用・未採用をPythonとJavaScriptに照合し、重複所属のある入力では一覧を保留した。コンプ区間とVisitの評価はエディション対応リーダーで行う。

Package C ABIの開封レポートに、通常リージョンの保持レンダー候補を特定する情報を追加した。Windowsの未変更1.1.15 Cクライアントで16ケースを検証し、確認できた候補の情報がPython・JavaScriptと一致すること、テイクグループでは一覧の確定を保留することを照合した。

保存済みレンダーが未採用のミュートされたコンプだけを参照する場合は試聴候補なしと判定する。採用済みのコンプは追加確認が必要な候補に残る。Windowsで未変更のSDK 1.1.15 Cクライアントを使い、採用・未採用を含む16ケースをPython・JavaScriptと照合した。

保存済みレンダーがミュートされた通常リージョンだけを参照する場合に、Package C・Python・JavaScriptが同じ試聴不可の理由を返すことを確認した。Windowsの未変更1.1.15 Cクライアントから新DLLを呼び、14ケースとミュートしていない対照を照合した。

開発版JavaScript CLIは、新規出力をハードリンクで確定できない場合に、ハードリンク対応の書き込み可能な出力先を案内します。WindowsでexFATへの新規保存、入力欠落、NTFSの既存出力をそれぞれ試験し、入力の診断と上書き拒否を確認しました。

開発版のPython変換CLIでWindowsのexFATに新規保存できるようにした。出力と原本を照合し、既存出力の保持、同時保存の片方だけが成功すること、一時出力が残らないことを確認した。SDK 1.1.15の候補とJavaScript CLIの出力条件は従来どおり。

SDK 1.1.15のCI配布物を隔離したWindows x64環境で使い、Linux・macOS・Windowsが保存したCLAPサイドチェーンの試験入力を再生した。44.1 kHzと48 kHzの全6ケースで、各8点のカーブと8ステレオフレームのPCMが一致した。カーブを変更した対照入力は拒否した。

SDK 1.1.15のCI配布物をWindowsの隔離環境に導入した。JavaScript CLIの新規保存はexFATでハードリンク作成を拒否され、同じ操作はNTFSで成功した。出力先の条件を4言語のガイドに追記した。

必須付随文書付きのOSTFPを照合し、Windows Media Foundationで48 kHzの30,000フレームを読み取った。PCMはTransitの受入証拠と一致した。付随文書の識別情報が異なる証拠と古い照合値を拒否し、既存出力を保持した。

照合済みOSTFPと受入記録の2つのSHA-256を適合マトリクスに保存し、再検証時に同じ値を使うようにした。Windows x64でTransitの実収録をマトリクスに取り込み、48ファイルの照合と受入結果の再計算を確認した。

Transitの実収録を、事前に確認したOSTFPと受入記録のSHA-256を指定して再検証できるようにした。保存した素材、Undoと再読込の配置、左右の書き出しを照合した。この経路の検証結果には、ネイティブリーダーの観測に代わりOSTFPと受入記録から再計算した旨を記録する。

Transitへ渡したDAWprojectの元OSTFPを、Windows x64のC ABI 1、Python、JavaScriptで照合した。必須付随文書の位置、試聴に追加確認が必要な理由、古い承認の拒否、原本保持の判定が一致した。C ABIの文書読込には追加検証が必要で、PythonとJavaScriptでは検証範囲内の読込が可能だった。

別のWindows x64試験では、Transit 0.7.6のヌルオーディオ環境で今回のDAWprojectを直接開いた。クリップを12,000〜42,000フレームから0〜30,000フレームへ移動し、Undoで元の位置に戻した。保存したプロジェクトを別プロセスで再読込した。48 kHzの保存済みモノラル素材は参照PCMと一致し、ステレオ書き出しは想定の-3 dB適用後に左右とも最大誤差1.12e-8以内だった。

必須の受入記録付きの出力を、Windowsの独立DAW 2実装で過去に収録したDAWprojectと照合した。Applicationの版だけを比較から除くと、WAV、配置、ルーティングが一致した。既存の保存・再読込の証跡を再検証し、48 kHzの12,000〜42,000フレームを確認した。

DAWproject変換で必須の受入記録を照合し、変換レビューにその文書が原本に残ることを記録した。同じ音声を使う従来のDAWprojectとZIP全体がバイト一致し、48 kHzの12,000〜42,000フレームの配置を確認した。

SQLite参照ホストで必須付随文書の照合結果と復旧音声の選択を同じ改訂に保存した。別接続で30,000フレームのPCMを照合し、Undoで音声と照合結果が消えることを確認した。原本は保持し、未承認・古い承認・プリセットの欠落を拒否した。

同じ必須の受入記録付きOSTFPをPythonとJavaScriptの参照ホストで開き、保存済みWAV、PCM、Tickからフレームへの対応が一致した。JavaScript側で古いアーカイブ承認、異なる受入記録、未対応の文書種別、既存の出力先を拒否することも確認した。

参照ホストで必須の受入記録を解釈し、OSTFPと外部で確認した記録のSHA-256が揃った場合に保存済み音声を再評価できるようにした。承認範囲のWAVが一致し、古い承認、埋め込み文書との差異、範囲外のリクエストでは既存出力を保持した。

未知の付随文書とメタデータが必須の場合、C・Python・JavaScriptの開封診断が文書ID、ZIP内のパス、Manifestのrequired欄を返すようにした。任意と必須を3言語で照合した。意味を確認できない参照ホストは試聴を拒否し、入力OSTFPと既存WAVを維持した。

埋め込み素材のsizeBytesが実データ長と異なる場合に、C・Python・JavaScriptで素材ID、ZIP内のパス、Manifest内の欄を揃えた。長さとSHA-256が両方異なる場合は長さを先に報告する。原本は保持でき、検証済みスコアの概要も読み取れる。

同じOSTFPのスコア・付随文書・素材でSHA-256不一致を個別に作り、C・Python・JavaScriptで照合した。既存のZIPメンバーパスに加え、manifestPointerでManifestの宣言位置を返す。3言語で原本保持と読込拒否が一致し、スコアが正常なケースではスコア概要も照合した。

HPSSの共有・静的ライブラリをCMakeでインストールできるようにした。Windows x64のMSVC Releaseで、移動したインストール先から別のCプロジェクトを構成し、両構成でPCMの再構成を確認した。Linux・macOSでの導入試験は未実施。

両SDKで2小節にまたがる旋律の保存結果がバイト単位で一致し、再編集と対応外入力の拒否を確認した。

Pythonのオフライン例で単音の指定区間を移調できる。付属WAVの中央300 msを300セント上げ、出力を523.28 Hzと測定した。前後のPCMは原音と一致した。

SDK 1.1.15を正式公開した。Windows・Ubuntu・macOSで配布とネイティブ受入を検証し、再取得した配布物7点のサイズとSHA-256が一致した。 [正式リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.15) · [公開証跡](../../../releases/receipts/SDK-1.1.15.json) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49766046306)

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

[記録一覧](PROGRESS.md) · 1901–2000

## WindowsとmacOSの保存記録をLinuxで再検証する

developの `5c466cd5` から、macOSでAUv3の証跡も公開し、別Linuxジョブが両方をダウンロードして厳密モードで再検証するようにした。最初のWindows CIで公開された `windows-tools-checkpoint` を取得し、実VST3・CLAPの操作、PCM、保存・Undoの記録をローカルで再照合した。新しい `--expect-fixture` で同じ記録をAUとして渡した場合の拒否も確認した。前回のmacOSジョブは実AUv3の厳密検証を通過。今回追加したLinuxジョブは未実行。次は `tools-checkpoint-evidence` が両方の公開記録を受け取ったことを確認する。 [Windows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586907802/job/145883959592) · [Windowsの証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586907802/artifacts/15960598863)

## Windows CIでVST3・CLAPの保存とUndoを照合する

developの `d56489a9` から、Windowsの配布CIにVST3・CLAPの保存・再起動・Undoの照合を追加した。SteinbergのMITヘッダーとCLAPヘッダーのコミットを固定し、ローカルのVisual Studio 2022 Releaseで両方をビルドした。厳密モードで保存OSTFPとPCMの照合が通り、4バイナリの識別情報もオフラインで再検証した。`actionlint` は通過した。前回のmacOS CIでは実AUv3の保存記録を必須にした試験が通過した。次はGitHubのWindowsジョブが出力する `windows-tools-checkpoint` を再検証する。 [Windowsの再現手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOS CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47586323707/job/145882077366)

## 保存の証跡を必須にして実VST3・CLAPを照合する

developの `f9a39675` から、`--require-saved-ostfp` を追加した。WindowsでVST3、Portable DSP、CLAPの試験用プラグインとプローブを再ビルドし、revision 2の一覧・個別カタログ、両方のPCM、SQLiteに保存したOSTFP、Undo後のアーカイブを照合した。オフライン再検証では保存記録のない音声のみの証跡、初回一覧時の保存記録の欠落、初回適用でアーカイブまたは保存改訂が変わらない証跡を拒否した。前回のmacOS CIでは実AUv3のrevision 2が通過した。次は `tools-au-reference` で必須モードを確認し、独立DAWの試験でも全工程の保存記録を照合する。 [検証手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [前回のmacOS CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585811976/job/145880439336)

## 外部ホストの一覧から再起動後のプラグインを照合する

developの `dabc4bac` から、初回と再起動後に `list-instances` を呼び、個別カタログの形式・製品IDと照合する。WindowsのJavaScript参照ホストで既定と固有のインスタンスIDを試し、revision 1と2の証跡を再検証した。重複ID、一覧とカタログの食い違い、再起動後に両方の応答をそろえて製品を差し替えた証跡を拒否した。手元の既存ネイティブバイナリでの試行は、読み込みまたはネイティブ状態の取得で止まった。前回のmacOS CIでは固有IDのJavaScript経路と実AUv3の保存・編集が通過した。次は今回の `tools-au-reference` で実AUv3のrevision 2を照合する。 [前回のmacOS CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47585316510/job/145878877954) · [再現手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## 外部ホスト独自のインスタンスIDで保存とUndoを照合する

developの `ba23b10a` から、保存・再起動チェッカーに `--instance-ids` を追加した。WindowsのJavaScript参照ホストで、既定IDとホスト固有の2つのIDについて保存失敗、適用と再送、再起動、Undo後の値と両方のPCMを確認した。両形式の証跡をオフラインで再検証し、証跡内のIDの入れ替えとコマンドの重複IDが拒否されることも確認した。次は独立DAWが提供するテスト用プロジェクトで、`check_parameter_checkpoint.py --instance-ids` に実際の2台のIDを指定し、保存とUndo後の停止・再起動を照合する。独立DAW、AAX、今回の変更に対するホスト上のCIは未確認。 [試験手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## スコアの表示小節番号で試聴区間を選ぶ

developのf6551427から、直接試聴とMCP試聴に `--display-bar` を追加した。保存済みの `timeline.barOrigin` からSource Tick位置を決める。Windowsで表示小節0と、起点10の表示小節11が対応する順番指定と同じ発音プログラムになることを確認した。MCPでは起点12の表示小節13を選び、直接実行で選んだ第2小節と90000フレームのWAVが一致した。前回のUbuntu配布試験でMCP試聴が通過し、総合配布試験は翻訳カタログの未登録17839件で停止した。次は区間指定の結果を使って生成例の試聴手順を整え、配布結果を確認する。 [試聴手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [UbuntuのMCP試聴](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47584219815/job/145875377731)

## 選んだ小節をローカルMCPでレンダーする

developの9b695f21から、Coreの小節範囲を既存のPortable DSPローカルMCPへ渡すアプリ例を追加した。Windowsで、テンポ変更のある6/8の第2小節をMCPでは257、直接実行では4096フレームずつ処理し、90000フレームのステレオPCM16 WAVが全バイト一致した。再実行で既存WAVが保たれ、空の範囲からはファイルが作られないことも確認した。前回のLinux配布試験では小節範囲の8試験が通過した。総合配布試験を止めていたPython APIリファレンスのAUv3実行例リンク2件を再生成し、索引チェックを通した。ローカルの翻訳カタログ検査は未登録17821件を報告した。次はLinuxのMCP試聴と総合配布試験を確認する。 [試聴手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [Linuxの区間試聴試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47583775152/job/145873974365)

## 作曲済みCoreから選んだ小節だけを試聴する

developのd506e582から、Phrase試聴例に `--start-bar` を追加した。選んだ小節の開始時刻を分数計算のまま引いてから、試聴内の位置をフレームに丸める。Windowsで試聴の8試験が通過し、境界をまたぐノートの拒否も確認した。6/8の第2小節途中を120 BPMから90 BPMに変えた例は48 kHzで90000ステレオフレーム。実Portable DSPの257・4096フレーム処理でWAVの全バイトが一致した。macOSの実AUv3証跡を生成後に再検証する試験も通過した。次は選んだ生成区間の試聴を、既存のローカルMCPの発音プログラム経路に接続して照合する。 [生成した4小節の試聴](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [macOSの証跡再検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47583355349/job/145872644453)

## 保存・再起動の証跡をホストなしで再検証する

developの2fd23d7cから、証跡JSONだけで操作を照合する `--verify-evidence` を追加した。Windowsの実VST3・CLAPとJavaScript試験ホストの証跡が通過し、要求、応答、PCM、OSTFPのSHA-256、工程順、入力実ファイルを意図的に変えた場合は拒否された。macOSの実AUv3でも証跡の生成が通過した。次はmacOSの配布試験で生成直後の証跡を再検証し、独立DAWから受け取る記録にも同じ手順を使う。 [オフライン照合](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [macOSの証跡生成](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582947717/job/145871365846)

## 外部ホストのPCMと保存の証跡を出力する

developの60acb564から、保存・再起動チェッカーの証跡オプションを追加した。Windowsで実VST3・CLAPとJavaScript試験ホストを使い、5工程の要求・応答、PCM、保存ファイルの識別情報を記録した。実VST3・CLAPではSQLite内のOSTFPも照合し、再読込とUndoで保存済みデータを復元したことをSHA-256と長さで確認した。失敗時に証跡を作らず、既存の証跡を上書きしないことも確認した。共通化したアダプターの実AUv3試験がmacOSで通過し、次は同じAUv3経路から証跡ファイルを作る試験を確認する。 [証跡の出力手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls) · [macOSの外部アダプター検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47582525454/job/145870043648)

## VST3とCLAPの保存・再起動後のPCMを照合する

developの2467b16cから、WindowsのVST3・CLAP試験ホストを保存・再起動チェッカーへ接続した。VST3のモノラルとCLAPのステレオについて、各チャンネル4サンプルのFloat32出力を確認した。保存失敗、読み直したあとの値とPCM、古いセッションの拒否、Undoで直前のOSTFPがバイト単位で復元されることを実プラグインで照合した。macOSでは実AUv3の保存失敗直後のPCMも別の配布試験で確認した。次は同じチェッカーの結果を、独立DAW側の出力・保存ログと合わせて記録できるようにする。 [Windowsの再現アダプター](../../../../examples/sdk/tools-editing/vst3_clap_checkpoint_adapter.py) · [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581993082/job/145868310582)

## AUv3のOSTFP保存を外部チェッカーに接続する

developのb8b815deから、実AUv3を使う参照ホストを保存・再起動チェッカーにつないだ。ネイティブ状態をOSTFPに格納し、SQLiteの改訂とProject Syncの改訂を別々に追う。macOSで実AUv3を2台使い、保存・再起動、古い提案の拒否、2台のPCM、Undo後のOSTFPのバイト一致を確認した。保存失敗時はゲイン・改訂・操作結果を保持し、失敗直後に2台の音声を直接照合する確認もWindowsの代替DSPで通過した。次はVST3・CLAPのネイティブ参照経路で、保存・再起動後の音声を同じように測る。 [アダプター](../../../../examples/sdk/tools-editing/au_parameter_checkpoint_adapter.py) · [macOSの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47581791624/job/145867670213)

## 外部アダプターの保存と再起動を共通手順で照合する

developのaa5e1ec8から、保存・再起動チェッカーが指定したアダプターを起動できるようにした。保存先を渡し、ゲインの公開ID・プロジェクトID・開始改訂は各カタログから取得する。WindowsのJavaScript試験ホストでIDと開始改訂を変え、再起動時にカタログ改訂も更新した。再読込後のカタログで新しい変更提案を作り、2台のPCMを確認した。次は独立DAW側で同じ2台の信号を用意し、実際の保存とPCMの記録を比較する。 [アダプターの要求と観測項目](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E5%8D%B3%E6%99%82%E5%A4%89%E6%9B%B4%E3%82%92%E5%86%8D%E7%8F%BE%E3%81%99%E3%82%8B)

## JavaScript試験ホストを再起動して保存値と音声を照合する

developのb083499cから、JavaScript試験ホストに保存と再読込を追加した。変更とUndoの保存結果を別プロセスで読み、2台のゲイン・改訂・Float32 PCMが一致することをWindowsとmacOSで確認した。保存先が使えない場合、改訂・ゲイン・結果照会は変化しない。接続が変わると以前の操作結果とUndo履歴は失効し、古い提案も拒否する。保存には試験用JSONを使用した。 [再現コード](../../../../examples/sdk/tools-editing/check_parameter_checkpoint.py) · [macOSの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580689410/job/145864194431)

## JavaScriptの別実装へ共通ゲイン要求を送る

developの2f40ceaeから、TypeScript SDKを使うJavaScriptの別実装を追加した。Pythonの外部チェッカーから互いに異なる公開IDのゲインを操作し、誤った宛先の拒否、適用とUndoの再送、カタログの復元を照合した。WindowsとmacOSで各デバイスへの書き込みが2回で、適用・Undoの全段階で2台のFloat32音声が期待値と一致した。 [JavaScriptの試験ホスト](../../../../examples/sdk/tools-editing/parameter-pipe-host.mjs) · [macOSの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47580262620/job/145862861923)

## 外部ホストを指定して共通ゲイン操作を検証する

developの2e598308から、パイプの共通チェッカーが指定したホストを別プロセスで起動できるようにした。2台の公開カタログを変更前に確認し、意味IDで見つけたゲインと開発者が指定した公開IDの両方をWindowsの実VST3・CLAP参照ホストで照合した。参照ホストは各対象でネイティブの書き込みが2回に収まり、Undo後に元の状態に戻ったことも確認した。次は別実装のホストから同じテスト専用プロジェクトを用意し、クライアントの観測内容とホスト側のPCM・保存状態を突き合わせる。 [外部ホストの実行方法](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## JSONパイプとMCPでUndoの再送を照合する

developの45875da0から、ApplyとUndoの結果を同じ接続から再照会する共通手順を追加した。Windowsの実VST3・CLAPを使い、JSONパイプとMCPでUndoの再送が元と同じ値・改訂を返し、追加の承認や書き込みが発生しないことを確認した。macOSの配布試験では、同じ再送を含むAUv3のパイプ試験で2台のPCMが期待値と一致した。 [ローカルのMCP試験](../../../../examples/sdk/tools-editing/check_parameter_mcp.py) · [macOSの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579490334/job/145860427208)

## 別プロセスからAUv3を操作し、2台の音声を照合する

developのa72b713dから、別プロセスの共通試験をAUv3の2インスタンスに接続した。クライアントはカタログで64ビットのアドレスを文字列のまま取得し、変更と再送を行う。macOSの配布試験で、Applyの承認前、Undoの承認前、終了後に2台の実AUv3のPCMが期待値と一致した。WindowsでもVST3・CLAPのパイプ回帰とOSTFPの再読込を確認した。 [AUv3の再現試験](../../../../examples/sdk/tools-editing/check_au_parameter_tree.py) · [macOSの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47579210436/job/145859536667)

## 共通のゲイン操作を別プロセスから実行する

developの56681fecから、同じクライアント手順をローカルJSONパイプ経由で再現した。WindowsのVST3・CLAPで各デバイスの承認と書き込みがApplyとUndoの2回に収まり、元のネイティブ状態が復元された。別実装と照合するため、要求と応答を設計資料に追記した。次はmacOSのAUv3でも別プロセスから同じ手順を実行し、ホストが確認した実音声を照合する。 [別プロセスの再現試験](../../../../examples/sdk/tools-editing/check_parameter_pipe.py) · [要求と結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#%E5%88%A5%E3%83%97%E3%83%AD%E3%82%BB%E3%82%B9%E3%81%8B%E3%82%89%E5%8D%B3%E6%99%82%E5%A4%89%E6%9B%B4%E3%82%92%E5%86%8D%E7%8F%BE%E3%81%99%E3%82%8B)

## 3形式の即時ゲイン操作を共通の手順で照合する

developの023f09a6から、VST3・CLAP・AUv3の参照ホスト試験で同じクライアント手順を使うようにした。対象を選んで25%への変更を確認し、読み戻しと再送の結果、別インスタンスへの誤適用の拒否、Undoでの復元を照合する。Windowsで実VST3・CLAPと既存の保存・同期試験が通過した。macOSの配布試験で、AUv3のPCMと別インスタンスが変化しないことを確認した。 [共通試験](../../../../examples/sdk/tools-editing/immediate_parameter_replay.py) · [macOSの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47578678462/job/145857856669)

## ホストが用意したステレオ信号でランプを試聴する

developのa24be929から、ホストが保持する入力をC ABIのランプ処理に渡す再現試験を追加した。左右の入力は周期が異なり、無音と正負の振幅を含む。WindowsとLinuxで511フレームのインターリーブと512フレームのチャンネル別処理を実行し、どちらもMCP応答取消し後に768000バイトをサンプル単位で照合した。 [再現試験](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [Linuxの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47578128849/job/145856131692)

## Pythonでチャンネル別のバッファーを借用する

developのd84983fbから、Pythonに `supports_planar` と `process_planar` を追加した。Windowsで、入力への書き戻しと別領域への出力を混在させ、重複を拒否した後もランプが元の状態から続くことを確認した。a24be929の配布試験でWindowsとmacOSのインストール済みライブラリに対するPythonの5試験が通過した。WindowsとLinuxのMCPでは、512フレームずつC ABIで処理したチャンネル別PCMを、応答取消し後に768000バイトすべて照合した。 [Pythonの使用例](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks) · [配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47577866860)

## C ABIでチャンネル別の音声にランプを引き継ぐ

developの5c27793aから、チャンネル別の入出力を扱う `portable_dsp_c_gain_smoother_process_planar` を追加した。WindowsとLinuxの独立C利用側で、インターリーブ音声で始めたランプがチャンネル別の音声で継続し、入力への書き戻しと別バッファーへの出力が混在できることを確認した。部分的な重複や別チャンネルと共有する出力は音声と状態を保持して拒否された。 [C ABIの宣言](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [Linuxの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47577157751/job/145853017107)

## PythonでPortable DSPのランプを実行し、MCPで回復する

developの3d610367から独立したctypes例に `GainSmoother` と `GainEvent` を追加した。Windowsで旧ABI 1ライブラリの機能照会、無効なイベントを拒否した後のランプの継続と、ハンドルの解放を検証した。LinuxとmacOSでもインストールしたライブラリのPython試験が通過した。WindowsとLinuxのMCP試験では511フレームずつ処理し、取消し後に回復したステレオ768000バイトを照合した。 [Pythonの使用例](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-python-audio-blocks) · [LinuxのMCP試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47576908058/job/145852210317)

## Portable DSPのC ABIでランプをブロック間に引き継ぐ

developの10d798f4から、ABI 1に任意の `portable_dsp_c_gain_smoother` を追加した。WindowsとLinuxで、インストールしたライブラリをリンクするCの試験を実行した。不正なイベントで音声と状態が変わらず、次のブロックで元のランプを完走することを確認した。Windowsでは旧・新のABI 1ライブラリで既存の固定ゲイン試験も通過した。 [Cの使用例](../sdk/portable-dsp/README.md#carry-a-gain-ramp-across-c-audio-blocks) · [Linuxの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47576440187/job/145850704100)

## Portable DSPの処理ブロック幅を変えてもランプのPCMが一致する

developのbffb582bから、独立C++例で1、257、511、512、1024、48000フレームの処理幅を比較した。WindowsとLinuxのMCP試験でも511と512の両方で、試聴結果の768000バイトを照合した。次は `sdk/portable-dsp/include/portable_dsp/c_api.h` と `sdk/portable-dsp/src/c_api.cpp` を起点に、処理状態を維持する任意のC ABIを実装し、ブロックをまたぐ補間と旧ライブラリとの互換性を検証する。 [独立C++例](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [Linuxの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575605533/job/145848084822)

## Portable DSPで線形ランプを処理し、MCPで音声を回復する

developの5a01c8e2から、独立したC++の `GainTimeline` と `GainSmoother` を使う例を追加した。参照ホストはOSTFのランプ開始フレームの次から補間を始めるよう変換する。WindowsとLinuxで512フレームのブロック境界をまたぐ2本のランプを処理し、MCP応答を取り消した後にステレオ768000バイトを照合した。 [独立C++例](../../../../sdk/portable-dsp/examples/standalone/render_gain_timeline.cpp) · [Linuxの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47575336138/job/145847247582)

## 独立したPortable DSPの試聴音声をMCPで回復する

developの6ebafd1cから、既存の固定ゲインC ABIをOSTF Toolsの参照ホストで使用した。WindowsとLinuxの別プロセスのMCPサーバーに共有ライブラリを読み込み、48 kHz・ステレオの48000フレームで、フレーム1と47997のゲイン変化を検証した。応答を取り消した後に再レンダーせず、インターリーブされた768000バイトとSHA-256を照合した。 [再現試験](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [Linuxの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574815923/job/145845614831)

## 長い試聴結果をAUv3の連続ブロックで生成する

developのd093e39dから、49152フレームの試聴を96個のAUv3ブロックに分けて生成する試験を追加した。macOSの実AUv3で、冒頭と最終ブロックのゲイン変化、別インスタンスの出力、元の応答を取り消した後に取得した393216バイトとSHA-256を照合した。Windowsで独立Portable DSPのC ABIにも48000フレームのステレオを渡し、位置1と47997のゲイン変化を照合した。次は固定ゲインのC ABI例を `examples/sdk/tools-editing/check_timed_audio_mcp.py` のホスト側へ接続し、MCPでPCMを回復できることを確認する。 [長い試聴の再現試験](../../../../examples/sdk/tools-editing/check_timed_audio_mcp.py) · [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574272185/job/145843937062)

## レンダー完了後に失われた音声IDを照会し直す

developのd8ff842bから、元のインスタンスIDとブロックIDで、同じ接続の保存済み音声IDを照会できるようにした。WindowsとmacOSの別プロセスMCP試験で、レンダー完了後の応答を取り消し、音声IDを回復して768000バイトとSHA-256を照合した。再照会と分割取得を繰り返してもレンダーは1回だった。 [音声IDの照会契約](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47574012118/job/145843094818)

## 1件の応答に収まらない試聴PCMを分割取得する

developの51bef891から、一時音声IDを同じ接続で分割取得できるようにした。WindowsとmacOSの別プロセスMCP試験で、48 kHz・ステレオ・1秒分の768000バイトを元どおり結合し、SHA-256を照合した。ローカル試験では、別接続、インスタンス違い、権限の取消し、期限切れと範囲外を拒否し、再読みによってレンダーが繰り返されないことを確認した。実VST3・CLAP・AUv3の短い応答も通過した。 [分割取得の契約](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#pcm-that-exceeds-the-inline-limit) · [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47573698804/job/145842095672)

## 外部クライアントが時間指定操作の応答を検証できるようにする

developのee11b3dfから、時間指定の照会・プレビュー・レンダーの出力スキーマを、ローカルパイプの `describe` とMCPの `tools/list` の両方で公開した。Windowsの実VST3・CLAPを別プロセスから操作し、応答が両経路の同じスキーマに適合し、形式情報を省いたPCM応答は不適合になることを確認した。macOSでも6d461024のAUv3応答を照合した。48 kHz・ステレオ・1秒の無音でもインライン上限を超えることを確認したので、次は `examples/sdk/tools-editing/parameter_pipe.py` を起点に同じ接続で分割取得できる返却方法を検証する。 [出力スキーマの契約](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572949960/job/145839732615)

## MCPのレンダー応答からPCMの並び順を読めるようにする

developのf9b00639から、時間指定オファーと成功応答に `audioFormat` を追加した。Windowsの実VST3はモノ、実CLAPはステレオのplanar形式とPCMを別プロセスのMCPで照合した。macOSの実AUv3でもモノの形式と512サンプルを照合した。独立した試験でinterleaved形式と不正なサンプルの拒否を検証した。 [PCM応答の契約](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47572640777/job/145838740860)

## VST3・CLAPのステップを別プロセスのMCPからレンダーする

developの0f2adc94から、Windowsの実VST3・CLAPを別プロセスのMCP経由で照会・プレビュー・承認・レンダーした。48 kHzの4フレームで、VST3のモノ出力4サンプル、CLAPのステレオ出力8サンプルと保持値25%を照合した。クライアントが渡した確認フラグと再送は拒否され、確認拒否後に改めて承認した1回だけが実行された。Avidの公開資料を再確認し、AAXの独立ホスト組み込みは未確認とした。次は新しいレンダーの応答に音声のチャンネル数とフレーム配置を明示できるよう、各参照アダプターの返り値を照合する。 [再現試験](../../../../examples/sdk/tools-editing/check_timed_step_mcp.py) · [形式別の検証範囲](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md#%E6%99%82%E5%88%BB%E3%82%92%E6%8C%87%E5%AE%9A%E3%81%99%E3%82%8B%E6%93%8D%E4%BD%9C%E3%81%AE%E5%85%AC%E9%96%8B)

## VST3・CLAPのステップを同じ時間指定契約で再生する

developの29a28c8cから、VST3とCLAPの既存ネイティブ試験を、発行した接続だけが使える時間指定パイプにも接続した。Windowsで両形式のゲインがフレーム1と3で変わり、最終値が25%になることを確認した。別接続と再送は実行されず、OSTFPの連続ブロックとサンプル2へのシークも従来どおり照合できた。試験対象はリポジトリのステップ対応プラグイン。次は別プロセスのstdioクライアントから、この形式別のランタイム経路を再現する。 [ステップの再現試験](../../../../examples/sdk/tools-editing/check_native_automation.py)

## 照会したブロックを別プロセスから一度だけレンダーする

developのa8738030から、参照パイプとMCPに時間指定のプレビューとレンダーを追加した。照会した接続をブロックに結び付け、ホスト確認後に権限とブロックを再検査する。Windowsの試験では、同じオファーを参照する別接続、対象違い、確認中の取消し、再送でレンダーが始まらなかった。macOSの実AUv3でも、別プロセスのMCPから承認付きでレンダーし、音声512サンプルが一致した。 [時間指定の共通契約](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#reference-timed-offer-discovery) · [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571709281/job/145835811385)

## 外部のローカルクライアントが時刻指定の許可を照会する

developの09c11d4eから、ホストが有効にした接続で `read-timed-offer` またはMCPの `ostf_read_timed_offer` を使えるようにした。許可された対象・操作・パラメーターとブロックのサンプルレート、フレーム数を返し、失効後は空を返す。Windowsで、別接続や別インスタンスの範囲、失効と従来のVST3・CLAPのローカルパイプとMCPの編集・Undoを確認した。macOSでも実AUv3を別プロセスのMCPから照会し、失効後にオファーが返らないことを確認した。 [macOSの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47571099333/job/145833858263)

## 前のブロックから続くランプの途中に新しい操作を予約しない

developのf5d00d3eから、AUv3参照アダプターがランプの終了位置を保持し、次のブロックで終了より前に始まるステップとランプを拒否するようにした。Windowsの模擬処理と069c7cd7の実AUv3試験で、終了位置と同じフレームから始まるランプだけが予約され、1024サンプルが一致した。現行の参照パイプとMCPの `describe` は即時変更を広告する。次は `examples/sdk/tools-editing/parameter_pipe.py` の照会と参照クライアントを起点に、接続とブロックを限定した時刻指定用の能力照会を検証する。 [草案の契約](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47570284976/job/145831312430)

## 確認中に取り消したランプ権限でレンダーを開始しない

developの5ab84e84から、ホストの確認中にランプの権限を取り消すケースを追加した。Windowsの模擬処理とmacOSの実AUv3試験で、要求が拒否されてレンダーが始まらず、権限を戻して改めて承認した場合だけ、3種類のカーブそれぞれで1回だけレンダーされた。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569976619/job/145830331465)

## 共通提案でオフラインの線形ランプを許可する

developの767afabbから、ステップ操作と独立した草案操作 `ramp-typed-plugin-parameter` を追加した。ホストがブロックごとに数値パラメーターを許可し、両SDKが開始位置・長さ・値・重複を検査する。Windowsでビルド、両SDKの判定照合、OSTFP読込、模擬レンダー、API索引と読者ガイド4言語を検証した。macOSで5ab84e84の共通提案をAUv3に渡し、一定テンポ、ブロック境界のテンポ変更、ブロック途中のテンポ変更で各1024サンプルが保存曲線と一致した。SQLiteとMCPも通過。正式リリースは保留。 [草案の契約](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/21d5e8e3baf1df7d520d1872e8b1286707e13a91/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#linear-ramps-in-an-issued-block) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47569769465/job/145829663450)

## 同じAUv3ブロックにテンポ変更前後のランプを予約する

developの94bd4343をmacOSのジョブ145826598408で検証した。1ブロック目のサンプル510でテンポが変わる線形ゲインを、506から510、510から512の2本に変換して同時に予約した。1024サンプルが保存曲線に一致し、読み戻しは25%、もう片方の出力は75%だった。2本目が範囲外または重なる入力では一部だけ予約されることもなかった。次は既存のステップ提案と独立した線形ランプの許可条件を共通操作で検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568799687/job/145826598408)

## テンポ変更をまたぐ線形ゲインをAUv3で再生する

developのc1948ee4をmacOSのジョブ145825181873で検証した。OSTFPの線形ゲインをテンポ変更位置で分割し、サンプル508から512、512から514の2本のAUv3ランプに変換した。境界は50%、最終値は25%で、元のSource Tick曲線から計算した1024サンプルと実ユニットの出力が一致した。もう片方は75%のままだった。Windowsのパッケージ・模擬試験とAPI索引照合も通過。次はテンポが1ブロックの途中で変わる場合の予約と再生を確認する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47568344087/job/145825181873)

## OSTFPの線形ゲイン区間をAUv3のランプへ渡す

developのc1e19069をmacOSのジョブ145823880694で検証した。OSTFPの線形ゲイン区間の両端から、サンプル508から516までのAUv3ランプを組み立てた。各Source Tickの保存値から計算した期待波形と、実機の1024サンプルが一致した。テンポ変更を含む単一ランプと、端数のあるサンプル端点は拒否した。次はテンポ変更位置で区間を分割し、テンポが変わっても保存曲線に沿うことを確認する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567939033/job/145823880694)

## AUv3のゲインランプを2つのブロックで試す

developのdbc0b751をmacOSのジョブ145822365727で検証した。サンプル508から516までのネイティブランプは、最初のブロック末尾で56.25%、次の先頭512で50%、516で25%に到達した。2ブロック全1024サンプルと最後の25%の読み戻しが一致し、もう片方は75%を維持した。初回試験で見つかった古い値のキャッシュは、オフラインのホストスレッドでレンダー状態を反映するよう修正した。次は一定テンポのOSTFP線形ゲイン区間からランプの開始位置と長さを組み立てる。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47567459244/job/145822365727) · [Appleのランプ予約API](https://developer.apple.com/documentation/audiotoolbox/auscheduleparameterblock)

## AUv3のブロック境界と丸め後の衝突を検証する

developの50f037d7をmacOSのジョブ145820330487で検証した。テンポが切り替わる試験用OSTFPから、サンプル511を前ブロックの末尾、512を次の先頭に配置した。1024サンプルと値の読み戻しはすべて期待値に一致した。Source Tick 512と513が偶数丸めで同じサンプル512に重なる入力は、予約前に拒否された。Windowsのパッケージ・模擬試験とAPI索引照合も通過。次はブロックをまたぐAUv3のゲインランプを検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566815528/job/145820330487)

## AUv3の時刻指定を連続する2ブロックで検証する

developのde969d41をmacOSのジョブ145817965317で検証した。最初の512サンプル後にAUv3のパラメーターツリーから50%を読み戻し、次のTypeScript提案の前提に使った。古い75%を前提にした提案を拒否した。2ブロック目は50%で始まり、曲頭からのサンプル516と1008で87.5%、12.5%へ変わった。1024サンプルはすべて期待波形と一致し、最後の読み戻しは12.5%、もう片方は75%だった。Windowsの模擬試験、TypeScript回帰33件、API索引照合も通過した。次は前ブロック末尾と次の先頭にある点、および丸め後に同じ位置となる点を検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47566064106/job/145817965317)

## AUv3の1ブロックに時刻指定の2点を渡す

developの6d782465をmacOSのジョブ145816567105で検証した。OSTFPのSource Tick 8を48 kHzのサンプル188、Source Tick 16を375へ変換し、TypeScript SDKの1つの提案で2点を渡した。512サンプルすべてが75%・25%・50%の期待波形と一致し、次のブロックは50%、もう片方は75%を維持した。逆順、同じ位置、上限超過、範囲外の点は拒否された。次は最後のゲインをパラメーターツリーから読み戻し、次のブロックの提案に使う。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565610749/job/145816567105)

## TypeScript SDKの時刻指定提案をAUv3に渡す

developの46f5e087をmacOSのジョブ145815430212で検証した。Node.jsのクライアントが許可済みカタログとホスト発行のブロックを読み、TypeScript SDKで作った時刻指定提案はPython SDKの提案と内容が一致した。PythonホストはNode.jsの提案で実ユニットをレンダーし、サンプル375の切り替えと全PCMを照合した。ブロックの再利用は拒否。次は同じブロック内の2点を渡し、順序と衝突の処理を確認する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47565253237/job/145815430212)

## AUv3の時刻指定をホストが発行したブロックへ限定する

developのf9dc791cをmacOSのジョブ145814269214で検証した。共通提案 `automate-typed-plugin-parameter` で許可されたゲインと1ブロックだけを操作し、サンプル375で切り替わるPCMを照合した。違うブロック、範囲外の点、未許可のパラメーター、確認中の権限取り消し、同じブロックの再利用を拒否した。Windowsの模擬試験とAPI索引照合も通過。次はTypeScript SDKが組み立てた時刻指定提案を同じホストで実ユニットに渡す。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564884233/job/145814269214)

## AUv3試験用ユニットでサンプル位置を指定する

developのf4173496をmacOSのジョブ145812821276で検証した。OSTFPのSource Tick 16を48 kHzのサンプル375に変換し、AUv3の予約APIへ渡した。試験用ユニットは指定位置で75%から25%に切り替わり、512サンプルをすべて照合できた。次のブロックでは25%を維持し、もう片方は75%のままだった。Apple標準ミキサーでは平滑化が入るため、次は確認した試験用パラメーターと対象ブロックだけに時刻指定の許可を与える経路を検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564420518/job/145812821276) · [Appleのサンプル時刻API](https://developer.apple.com/documentation/audiotoolbox/aueventsampletime)

## AUv3のMCP確定結果を接続権限で制限する

developの8efaecc0をmacOSのジョブ145811765690で検証した。アクセス権を取り消したAUの確定結果とカタログは取得できず、同じ要求の再送も拒否された。もう片方のAUは引き続き照会できた。別プロセスが新しいプロジェクトIDで同じSQLiteを開くと、過去の確定結果とUndoは引き継がれず、古い提案が拒否された。OSTFPとPCMは同一で、Windowsの模擬試験も通過した。次は試験用AUv3でフレーム位置を指定してレンダーし、Apple標準ミキサーで観測した平滑化と区別して対応範囲を記録する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47564082507/job/145811765690)

## 外部MCPクライアントからAUv3の確定結果を読み直す

developのc490654cをmacOSのジョブ145810443670で検証した。別プロセスのMCPクライアントがSQLiteの改訂2と3を確認してからApplyとUndoの応答を中断し、同じ接続でそれぞれの確定結果を取得した。同じ要求IDを再送しても改訂は進まず、もう片方のAU状態は変わらなかった。Undoで元のOSTFPとPCMが戻り、Windowsの模擬試験も通過した。次はアクセス権を取り消した場合と、新しい接続から過去の確定結果を求めた場合を検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563661073/job/145810443670)

## AUv3のSQLite確定後に応答が失われた場合を検証する

developの9207961eをmacOSのジョブ145809342418で検証した。別のSQLite接続で確定済みの改訂と保存記録を確認した後、ホスト内部の保存呼び出しで応答消失を模擬した。ApplyとUndoは記録から結果を復旧し、同じ要求IDを送っても改訂と両方の音声は変わらなかった。最終Undoでは元のOSTFPがバイト単位で復元された。SQLiteのDELETE・WAL両モードとWindowsの模擬試験が通過。次は外部MCPクライアントとの接続で同様の復旧を検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563320967/job/145809342418)

## AUv3のApplyとUndoを確定前に中断する

developの6e82dcd1をmacOSのジョブ145808336589で検証した。Applyは音声が25%になりUndo計画が保存された後に止め、75%のPCMと改訂1の原本に戻った。Undoは音声が75%に戻った直後に止め、25%のPCMと改訂2の保存内容を維持した。どちらも中断した要求の確定記録は作られず、同じ要求IDで再試行できた。完了したUndoは元のOSTFPをバイト単位で復元した。SQLiteのDELETE・WAL両モードとWindowsの模擬試験が通過。次はSQLiteの確定には成功しても応答が失われた場合を検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47563000763/job/145808336589)

## AUv3の保存とUndoをSQLiteで照合する

developの59d9d56bをmacOSのジョブ145807082618で検証した。SQLiteのDELETE・WAL両モードで、別接続から改訂2の変更済みOSTFPを読み、Undo後の改訂3では原本と同じバイト列を確認した。Project Syncのビュー生成時に実際のAUv3出力を測定し、対象は75%から25%になった後に75%へ戻り、もう片方は75%のままだった。Windowsの模擬試験も通過。次は実ユニットへの値変更後、SQLite確定前に中断した場合を検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562598306/job/145807082618)

## OSTFPのAU状態素材を両SDKで差し替える

developの3963e438で既存の状態置換APIが `au` に対応した。macOSのジョブ145805911324では、同一製品2個のうち1個だけを更新し、TypeScriptとPythonがバイト単位で同じOSTFPを返した。別プロセスで対象の2パラメーターとPCMを復元でき、もう片方の状態素材、スコアとWAVを保持した。古いZIP識別子と異なる製品IDの拒否、同じ状態の再指定でZIPを保持するケースも通過。Windowsのパッケージ試験、VST3置換とCLAP保持の模擬試験、API索引の再生成と照合も通過した。次はSQLite保存とホストのUndoを実際のAUv3に接続する。 [API契約](../sdk/API_REFERENCE.md#replace-saved-plug-in-state) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47562233292/job/145805911324)

## AUv3固有のドキュメント状態を別プロセスで復元する

developの050ad870をmacOSのジョブ145804337211で検証した。試験用AUv3の `fullStateForDocument` をOSTFPに保存し、各デバイスのバイナリプロパティリストを元と同じバイト列で読み戻した。別プロセスで新しく開いた対象はゲイン25%と別パラメーター37.5%を復元し、25%のPCMを出力した。もう片方は初期値と75%のPCMを維持した。Windowsの模擬素材試験も通過した。次は同一製品2個の片方の状態素材だけをSDKで置換し、開き直して検証する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561739861/job/145804337211) · [Appleのドキュメント状態API](https://developer.apple.com/documentation/audiotoolbox/auaudiounit/fullstatefordocument)

## AUv3の開始ゲインをOSTFPに保存して読み戻す

developのa265bd62をmacOSのジョブ145803270777で検証した。同じ64ビットのパラメーターIDを持つ2個のAUv3を別のProductionデバイスとして保存した。OSTFPを開き直し、Undo後のユニットに開始ゲイン25%を再適用すると対象の音声だけが25%になり、もう片方は75%のままだった。Windowsで対象外メンバーのバイト保持と、入れ替えたインスタンス対応の拒否も確認した。次はAUv3固有のドキュメント状態を取得し、新しいインスタンスで復元を調べる。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561401633/job/145803270777)

## AUv3の編集とUndoをオフライン音声で照合する

developの7b513f0fをmacOSのジョブ145802106374で検証した。48 kHz・モノラルFloat32の出力は75%時に `[0.375, -0.1875, 0.09375, -0.375]`、確定後の25%時に `[0.125, -0.0625, 0.03125, -0.125]` となった。Undoで元の出力に戻り、プレビュー中ともう片方の出力は変わらなかった。Windowsの模擬試験とAudioToolboxミキサーの回帰試験も通過した。次は64ビットのパラメーターIDをOSTFPに保存し、開き直して出力を再現する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47561031584/job/145802106374) · [AppleのレンダーAPI](https://developer.apple.com/documentation/audiotoolbox/auaudiounit/renderblock)

## 同一のAUv3を2個開いたときの編集先を検証する

developの21b28f90をmacOSのジョブ145800942206で検証した。同じプロセスで開いた2つのAUv3は同じ製品ID・パラメーターIDと初期値を持つ。誤ったインスタンスへのApplyを拒否し、片方の確定結果やUndoがもう片方に現れず、値も変わらなかった。Windowsの模擬試験と従来のAudioToolboxミキサー試験も通過。次は参照AUv3にオフライン音声を通し、確定とUndoが実際の出力に反映されるか照合する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560670324/job/145800942206)

## TypeScript SDKの編集提案をAUv3へ渡す

developの82b2813aをmacOSのジョブ145800053616で検証した。参照ホストのAUv3カタログを読み取ったTypeScript SDKとPython SDKは同じ内容の提案を生成した。Node.jsから受け取った提案で実ユニットのアドレス `9007199254740993` を変更し、読み戻しとUndoを行ってもアドレス `1` は変わらなかった。Windowsの模擬試験とTypeScriptのパラメーターカタログ試験19件も通過。次は同じアドレスを公開するAUv3を2個開き、片方への操作がもう片方に影響しないことを確認する。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560386833/job/145800053616)

## AUv3のパラメーターツリーを共通カタログに接続する

developの87a7ce3aをmacOSのジョブ145799127402で検証した。同じプロセス内に登録した試験用AUv3は、下位32ビットが同じアドレス `9007199254740993` と `1` をグループ内に公開する。Python SDKは両方のIDを文字列で保持し、前者のみ75%から25%へ変更してUndoできた。後者は50%のままだった。初回のビルド引数の誤りは修正済み。次は同じカタログをNode.jsのTypeScript SDKで読み取り、生成された提案を実ユニットに戻す。 [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47560092243/job/145799127402) · [AUの登録API](https://developer.apple.com/documentation/audiotoolbox/auaudiounit/registersubclass(_:as:name:version:))

## AUゲインの即時変更と時刻指定を区別する

developのfa321eedをmacOSのジョブ145797702785で検証した。実際のミキサーから得たカタログでは、25%への即時変更の提案が通り、サンプル375を指定した変更は拒否された。オートメーション権限だけを有効にした対照カタログでは、同じ時刻指定の提案が通った。OSTFPの読み戻し、平滑化の再計測、Undoも通過した。次はAUv3のパラメーターツリーを検証できる再現可能な試験用ユニットとmacOSのビルド手順を絞る。 [AUの再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559643775/job/145797702785)

## Audio Unitのゲインが落ち着く位置を測る

developの558a2b51で、macOSのジョブ145796785973が通過した。予約は1回、測定は連続4096サンプル。サンプル375を指定すると376で出力が変化し、1536から測定末尾まで25%の期待波形と絶対誤差100万分の1以内で一致した。WindowsのOSTFP読み戻しも通過。次は共通操作のカタログと提案検証で、即時ゲイン変更を許可し時刻指定を拒否する境界を確かめる。 [AUの再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559359603/job/145796785973)

## OSTFPの曲中ゲインをAudio Unitのサンプル位置へ渡す

developの15cd75bdで、OSTFPのSource Tick 16に保存したゲイン25%を48 kHzのサンプル375に対応付けた。macOSのジョブ145796031956では、Apple標準ミキサーが予約を受理し、パラメーターの読み戻しは25%だった。PCMはサンプル376から徐々に変化し、そのブロックの137サンプルが指定位置で切り替わるステップ波形と異なった。開始ゲインの再適用とUndoは通過。次は追加の操作を行わずに後続ブロックを測り、25%に落ち着く位置を確認する。正式リリースは保留。 [AUの試験手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47559121591/job/145796031956)

## AUの開始ゲインをOSTFPで保持する

developのf459f625から、既存のProduction数値ステップ点を使用してAudio Unitの開始時ゲインを保存する参照例を追加した。Windowsのパッケージ試験ではSource Tick 0の点を0.25に更新し、OSTFPを開き直してデバイスとスコープ付きパラメーターIDを照合した。異なる製品とスコープは拒否し、スコアを含む他のメンバーは保持された。macOSのジョブ145794180770では、音声デバイスを使わずに、OSTFPから読み戻した値を新しいApple標準ミキサーに適用した。出力は変更直後と一致し、Undo後は初期出力に戻った。次は開始点より後のAUオートメーションを、保存したイベント位置と実際のオフライン出力に照らして検証する。正式リリースは保留。 [AUの試験手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47558519598/job/145794180770)

## macOSのAudio Unitでオフライン出力を照合する

developのe7ed6fe5から、Apple標準ミキサーの試験に48 kHz・モノラルFloat32の固定入力を追加した。macOSのジョブ145792404162で、入力 `[0.5, -0.25, 0.125, -0.5]` に対する25%時の出力 `[0.125, -0.0625, 0.03125, -0.125]` を照合した。保存値を別インスタンスに明示的に再適用した後も同じ出力となり、Undoで初期出力に戻った。ネイティブプロパティリストのみを読み込むと、ゲインは100%のままだった。次はProductionのデバイス設定を確認し、AUのパラメーター値と対象をOSTFPに保存できる範囲を検討する。外部AU、独立DAW、時刻指定のオートメーションは未検証。正式リリースは保留。 [AUの試験手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557949853/job/145792404162)

## macOSのAudio Unitを共通操作で検証する

developの4e6c63e2から、Apple標準のMultichannel MixerをAudioToolboxで開く試験ホストを追加した。macOSのジョブ145791075705では、出力音量の列挙、OSTF Toolsから25%に変更し読み戻す操作、対象を特定した値を新しいインスタンスに明示的に再適用する操作、Undoによる100%への復元が通過した。初回試験で見つけた初期値の前提は、基準値を明示設定して解消した。macOSで取得したネイティブプロパティリストのみで復元すると、同じ試験のゲインは100%のままだった。このミキサーでネイティブ状態だけによるゲイン復元は確認できなかった。次は同じミキサーでオフラインの音声出力を測り、保存済みのパラメーター値を再適用した後も出力が一致することを照合する。外部AU、音声レンダー、独立DAWは未検証。正式リリースは保留。 [AUの試験手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) · [macOS実行結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47557529637/job/145791075705)

## 返信を失ったUndoの確定結果を照会する

developのbded839dから、Undoへ任意の `requestId` と確認対象の `projectRevision` を渡し、確定結果を元の接続から照会できるようにした。WindowsのVST3・CLAPとSQLiteの両ジャーナル方式で、保存前に取り消したUndoには結果がなく、保存確定後の応答を取り消してもUndoの結果が取得できることを確認した。編集直前のOSTFPを完全に復元し、後続のCLAP編集後に古いUndoを再送しても、新しい保存と音は保持された。改訂の変更やApplyへのID再利用は競合となり、権限が失効した接続からの照会は拒否した。標準MCP、Python・Node.jsのパイプと制御スレッドの回帰試験が通過した。次はmacOSのAUで同じ共通操作を照合できる環境を確認する。正式リリースは保留。 [Undo結果の照会手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## MCPからOSTFPに保存し、取り消しとUndoを照合する

developのa1f44a88から、MCPでの取り消しを保存アダプターにも伝え、ネイティブ側で変更を準備した後でもSQLiteの保存を開始する前なら元に戻せるようにした。WindowsのVST3・CLAPで、保存開始前のApplyとUndoの取り消し、確定後のApply結果の照会、両形式の25%への再読込とUndoでのアーカイブ完全復元を照合した。スコアとWAVは元と一致し、同じ入力からロールバックジャーナルとWALで同じOSTFPを生成した。既存の保存・同期とMCP制御スレッドの試験も通過した。次はUndoの確定後に応答を失った場合の照会を実装する。独立DAW、ネットワーク、AU、AAXは未検証。正式リリースは保留。 [MCPと保存の再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## MCPの操作をホスト指定の制御スレッドで実行する

developのc2948f47から、利用側のDAWが `run_on_host(operation, is_cancelled)` を渡して、MCPの操作と接続終了処理を自分の制御スレッドに割り当てられるようにした。専用スレッドの参照試験は、カタログ用の読み取り、ネイティブ状態の取得、書き込み、確認、接続終了が指定スレッドで実行されたことを検証した。WindowsのVST3・CLAPで待機中の要求、書き込み前、確定後、Undoの取り消しと、並行する同じ要求、適用前の切断を照合した。6ケースは従来のMCPワーカー経路でも通過した。次はこの接続と既存のOSTFP・SQLite保存を組み合わせ、MCPからの変更が実際の保存とUndoに反映されることを照合する。独立DAW、ネットワーク、AU、AAXは未検証。正式リリースは保留。 [制御スレッドでの再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## MCPの取り消しと重複要求を照合する

developの0e8a8899から、ホストがネイティブ書き込みの直前にMCPの取り消しと切断を確認するようにした。WindowsのVST3では確認中のApply・Undoの取り消し、CLAPではApply前の切断と確定後の取り消しを照合した。確定後の取り消しを初めて試した際に同じMCP要求への重複応答が見つかり、アダプターが結果を返す直前にも取り消し状態を確認するよう修正した。確定済みの値は変わらず、元の接続で結果を照会できた。同じID・提案バイト列の並行呼び出しは1回の書き込みを共有した。次は実DAWが自分の制御スレッドに処理を渡すための接続点を検証する。独立DAW、ネットワーク、AU、AAXは未検証。正式リリースは保留。 [取り消しと並行要求の再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## MCPからVST3・CLAPの共通操作を試す

developの4a80eb5aから、OSTF Toolsの操作をMCPの標準入出力で公開する任意の参照アダプターを追加した。別プロセスのJSON-RPCクライアントがMCP 2025-11-25で接続し、VST3・CLAPで操作発見、プレビュー、ホスト確認、適用と結果照会、Undoを確認した。ホストの拒否、読み取り専用権限、確認フラグの混入、操作IDと異なる提案の再送を拒否し、Undo後のネイティブ状態は元のバイト列と一致した。MCP終了後は接続の権限が失効し、既存のPython・Node.jsパイプ試験も通過した。4言語の資料に接続図を加えた。独立DAW、実エージェント製品、ネットワーク、AU、AAXは未検証。正式リリースは保留。次は確認中や確定直後の切断を含む、実ホスト連携に向けた境界を検証する。 [MCPの参照試験](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 別プロセスのクライアントが操作と入力を発見する

developの04671dc7から、ローカルの参照パイプに `describe` を追加した。ホストはプロトコル識別子と版、フレーム上限、各リクエストのJSON Schema、ホスト確認が必要な操作、SDKに渡せる提案能力を返す。WindowsのVST3・CLAP試験では、PythonとNode.jsが操作を発見し、Node.jsは返された能力を使って提案を作成した。読み取り専用クライアントは変更操作の入力を取得できるが、変更要求は確認も書き込みも行わず拒否された。TypeScriptの関連33件が通過し、4言語の再現資料を更新した。外部エージェント、ネットワーク、独立DAW、AU、AAXは未検証。正式リリースは保留。次はホストが権限と確認を担当する任意のローカルエージェント接続を検討する。 [ローカル接続の発見手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## Node.jsから同じVST3・CLAPセッションを操作する

developのaf5faf0bから、PythonとNode.jsの別プロセスを同一のホスト・VST3・CLAPに順に接続した。Node.jsはTypeScript SDKでカタログを解釈し、25%への変更提案を作成した。両クライアントの確認拒否・適用・Undoの順序とネイティブの書き込み回数が一致し、Undoで双方の元の状態バイト列を復元した。操作IDは両者で共通に使った。Node.jsからは自分の応答だけを回収し、同じ提案を再送しても追加適用せず、内容の異なる再送は競合になった。TypeScriptの交渉・カタログ試験33件が通過し、4言語の資料を更新した。ネットワーク接続、独立DAW、AU、AAXは未検証。正式リリースは保留。次は汎用クライアントが操作と入力を機械可読で発見できるようにする。 [共通クライアントの再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 別プロセスから共通のプラグイン操作を試す

developの9b409bc2から、ホストが起動した別プロセスと1行ずつJSONを交換するローカル参照搬送を追加した。Windowsの実VST3とCLAPへ同じ手順で接続し、ゲイン変更、結果照会、Undo、接続を替えた後の権限と結果の分離を確認した。不正なJSON、クライアントが送った確認フラグ、128 KiB超の行を拒否した。ホストの確認中に対象プロセスを終了させた試験でもプラグインの状態とプロジェクト改訂が保たれた。4言語のガイドを更新した。試験はホストが管理するローカルの子プロセスが対象で、ネットワーク接続、独立DAW、AU、AAXは未検証。正式リリースは保留。次は別言語のクライアントから同じ搬送を検証する。 [共通クライアントの再現手順](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 応答が失われたパラメーター変更を照会する

developの852643d8から、共通のローカル参照クライアントでApplyの確定結果を照会できるようにした。WindowsのVST3・CLAP試験ではApplyの応答を破棄し、同じ操作IDから確定時の値と改訂を回収した。照会と同じ要求の再送で、追加の確認・ネイティブ書き込み・ビュー公開の再試行が発生しないことを照合した。異なるバイト列でのID再利用、他クライアントからの照会、権限失効と切断も確認した。Undo後も確定結果は残り、ビュー公開の保留と復旧が照会に反映される。OSTFP、SQLite、両SDKと実VST3の同期試験も通過した。外部接続、独立DAW、AU、AAXは未検証。正式リリースは保留。次は1接続を1つのホスト付与権限に紐付けるローカルのプロセス間搬送を検討する。 [共通操作と結果照会](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## ホストが確認する共通のパラメーター操作を試す

developのe6f28d6fから、Python参照ホストに `ReferenceParameterClient` を追加した。VST3とCLAPを同じ列挙・カタログ照会・プレビュー・適用・Undoで操作する。確認はホスト側の処理で行い、承認後に権限と提案を再検査する。Windowsの実プラグイン試験では25%への変更、正確な状態復元、確認の拒否、確認中の切断、並行編集後の古いUndoの拒否を照合した。OSTFP・SQLite・両SDKのProject Syncと実VST3の同期試験も通過した。4言語の再現資料を更新した。独立DAW、外部接続、AU、AAXは未検証。正式リリースは保留。次はこのクライアントから操作結果を安全に再照会できるようにする。 [共通のクライアント操作](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## VST3・CLAPのオートメーションと保存レーンを照合する

developのd360e7aaから、ブロック内の提案、実プラグインの出力、保存レーンの再生とシークの手順を4言語で再生成した。共通提案試験、Windowsの両形式の実プラグイン試験、保存済みOSTFPの試験が通過した。フレーム1と3の変化、隣接ブロックの保持ゲイン、サンプル2へシークしたときの50%の開始値を照合した。編集ガイドの未登録翻訳はゼロで、全31件のコードブロックは原文と一致する。全体の構造検査ではガイド外に230件の既存の指摘が残る。次は参照ホストからクライアントの通信方式に依存しない操作入口を切り出せる範囲を確認する。独立DAW、AU、AAXは未検証。正式リリースは保留。 [オートメーションの再現手順](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

## VST3・CLAPの真偽値と選択肢を照合する

developのfda20353から、真偽値スイッチと選択式ゲインの再現手順を4言語で再生成した。Windowsの既存フィクスチャーを使い `examples/sdk/tools-editing/check_native_switch.py` の4実行が通過した。両SDKの判定が一致し、Undoで元のサンプルと状態バイト列が復元された。別インスタンスは保存したスイッチの無音と、選択肢の200%ゲインを再現した。全31件のコードブロックは原文と一致し、ガイド全体の未登録翻訳は117件。次はブロック内オートメーションと保存済みレーンの手順を参照試験と照合する。独立DAW、AU、AAXは未検証。正式リリースは保留。 [真偽値と選択肢の試験](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

## OSTFPに保存した実プラグイン状態の復元を照合する

developの69cc2739から、VST3とCLAPの保存状態の復元、VST3だけの差し替え、保存競合後のUndo、別のToolによるビュー更新を4言語で再生成した。Windowsの参照試験では、両SDKが同じ差し替えZIPを生成し、新規インスタンスでVST3は62.5%、CLAPは25%に復元された。スコアとWAVのバイト列は保持された。SQLiteのロールバックジャーナルとWALでUndo後の改訂3と競合後の改訂6のZIPが一致し、別のToolに届く8段階のProject Syncも実VST3で照合した。編集ガイドの未登録翻訳は216件から192件に減った。独立DAWでの試験は未実施。正式リリースは保留。 [状態の復元と差し替え](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

## CLAPとVST3の値・メタデータ通知を照合する

developの66c7650eから、CLAPの値とメタデータの通知、VST3の名前変更通知、デバイスごとのカタログ照会を4言語で再生成した。WindowsでVST3のメタデータ試験モジュールを現行ソースからビルドし、両形式の4試験が通過した。値だけを復元すると両改訂は変わらず、現在値の前提がずれた提案は拒否される。名前が変わると通知元デバイスのカタログ改訂だけが進み、他方の提案は引き続き適用できる。読み取り失敗後の再試行と購読切り替えも照合した。編集ガイドの未登録翻訳は267件から216件に減った。独立DAWでの試験は未実施。正式リリースは保留。 [値とメタデータの通知試験](../examples/sdk/tools-editing/README.md#clap-value-rescan)

## 最初のパラメーター編集とVST3・CLAPの共通クライアントを照合する

developの2fcf7e69から、最初のパラメーター編集とVST3・CLAP共通クライアントの手順を4言語で再生成した。JavaScriptとPythonで共通の19工程を照合した。WindowsのVST3単体では25.5%を新しいインスタンスで復元し、両形式では37.5%から25%への適用と37.5%へのUndo、カタログ改訂後の古いUndoの拒否、読み取り中に切断したクライアントの拒否、Project Syncの公開保留からの復旧を確認した。編集ガイドの未登録翻訳は327件から267件に減った。独立DAWでの試験は未実施。正式リリースは保留。 [最初の編集](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit) · [1つのクライアントで両形式を操作](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

## 型付きカタログと提案の事前照合を再検証する

developの0c7e8a39から、VST3の同期ビューの再生、型付きパラメーターカタログ、適用前の提案照合を4言語で再生成した。古い件数を、試験コードと一致する即時23件・ブロック内オートメーション26件に修正した。Windowsで両SDKの共通試験とVST3・CLAPの実機フィクスチャー試験が通過し、適用前・適用後・Undo後の値、呼び出し元ごとの適用結果、失効した権限の拒否、8段階の同期ビューを照合した。編集ガイドの未登録翻訳は405件から327件に減った。前回の配布試験はWindows・macOSが通過し、Ubuntuは翻訳カタログで停止した。独立DAWでの試験は未実施。正式リリースは保留。 [型付き提案の試験手順](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

## 第三者DAW用の検証コマンドを参照ホストで試す

developのa52fbec8から、アダプターに渡す3つのパス、編集の5つの結果、Undo履歴と保存ファイルの記録方法を4言語でそろえた。Node.js参照ホストをアダプターとして起動するコマンドを追加し、WindowsのVST3で各結果6ケース、計30ケースが通過した。レポートに参照ホストであることが記録され、Undoの件数と保存・再読込ファイルが結果に対応することを照合した。Project Syncの検証器も試験用アダプターで4件が通過した。編集ガイドの未登録翻訳は他の節に405件残る。独立DAWでの試験は未実施。正式リリースは保留。 [参照ホストを使った確認手順](../examples/sdk/tools-editing/README.md#check-the-adapter-command-with-the-reference-host)

## WALの保存再試行と同じ操作IDの競合を確認する

developのcd8d579aから、WALでの再試行、保存済みベロシティー編集の再オープン、同じ操作IDの保存競合の手順を4言語で再生成した。Windowsで音声付きOSTFPのVST3参照試験を実行し、ロールバック後の再試行、別プロセスの先行保存による古い再試行の拒否、Undo・RedoによるZIPの完全復元を確認した。同じ操作ID・基準改訂・OSTFPを使った要求は1回だけ書き込み、異なるOSTFPを同じ操作IDで同時に要求すると1件だけが確定する。記録は確定したZIPと一致した。編集ガイドの未登録翻訳は459件から405件に減った。前回の配布試験はWindowsとmacOSで完了し、Ubuntuは翻訳カタログで停止した。独立DAWでの試験は未実施。正式リリースは保留。 [WALの再試行と操作ID](../examples/sdk/tools-editing/README.md#recover-a-wal-save-after-rollback-and-retry)

## WALの通知順序とProject Syncの権限切り替えを説明する

developのb0302caaから、Undo通知がRedoより遅れて届く場合、保留中のノート読み取りを音高だけの購読に替える場合、開き直した後に新しい権限で曲名を編集する場合の手順を4言語で再生成した。前回のWindows実VST3と両SDKの試験記録に照らし、改訂ごとに各Toolが1回だけ更新されること、失効した権限や適用済み提案の再送では追加の読み取りや保存が発生しないことを確認した。保存競合後に開き直して編集してもWAVは保たれる。編集ガイドの未登録翻訳は495件から459件に減った。独立DAWでの試験は未実施。正式リリースは保留。 [WALの通知順序](../examples/sdk/tools-editing/README.md#refresh-wal-views-after-delayed-notifications) · [購読権限を変更した後の編集](../examples/sdk/tools-editing/README.md#apply-an-edit-after-changing-project-sync-grants)

## 保存応答の回収とSQLiteの読み取りを照合する

developの1cebf608から、操作IDでSaveの確定記録を回収する手順と、ロールバックジャーナルとWALそれぞれの読み取り試験を4言語で再生成した。WindowsのVST3参照試験で、応答の喪失後に読み取りだけで保存結果を回収できること、書き込み前に中断した操作に確定記録がないこと、同じZIPを別の操作IDで保存しても元の操作は確定しないことを確認した。WALでは既存の読み取りが旧版を保持し、新規接続は更新後のOSTFPと確定記録を読めた。確定記録の追加に失敗した場合のロールバック、再試行、Undo・Redoによるバイト単位の復元も通過した。編集ガイドの未登録翻訳は528件から495件に減った。独立DAWでの試験は未実施。正式リリースは保留。 [操作IDからの回収](../examples/sdk/tools-editing/README.md#recover-a-lost-save-response-by-operation-id) · [SQLiteの読み取り試験](../examples/sdk/tools-editing/README.md#verify-sqlite-save-and-read-isolation)

## VST3のUndo後の通知と別プロセスからの再読込を確認する

developの758197d4から、遅延通知とUndoの再試行、ベロシティー編集の分岐、別プロセスで開き直す手順を4言語で再生成した。Windowsで音声付きOSTFPのVST3試験とPython・JavaScriptの相互読込を再実行した。改訂14を待つToolによる改訂13の拒否、ビュー不足時のUndo・Redoの再試行、開き直した後の購読とWAVの保持、別ホストが先に保存した場合の古い保存改訂の拒否を確認した。全30個のコード例は原文に一致し、編集ガイドの未登録翻訳は585件から528件に減った。独立DAWでの試験は未実施。正式リリースは保留。 [遅延通知とUndo](../examples/sdk/tools-editing/README.md#handle-delayed-notifications-and-retry-undo) · [別プロセスで再オープン](../examples/sdk/tools-editing/README.md#open-the-saved-velocity-edit-in-a-new-process)

## 実VST3で保存・再読込・購読権限を照合する

developのe54a18f9から、WindowsのVST3同期プローブと試験モジュールを現行ソースからビルドした。単体OSTFと音声付きOSTFPを実行し、JavaScriptとPythonの両方で保存データ、UndoによるZIPの復元、WAVと参照の保持、別プロセスでの再オープン、旧購読の通知と提案の拒否を確認した。最初の保存・再読込・権限検証の手順を4言語で再生成し、各言語の仕様ガイドにリンク先を補った。編集ガイドの未登録翻訳は639件から585件に減り、新しい参照リンク12件がすべて解決した。閲覧版全体では別ページの構造指摘230件が残る。前回のGitHub配布試験ではWindowsとmacOSが通過し、Ubuntuは翻訳カタログで停止した。独立DAWでの試験は未実施。正式リリースは保留。 [Windowsの同期検証手順](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

## スコア編集の両SDK比較と背景和声の同期を確認する

developのf1e96e3bから、単体OSTFとOSTFPのベロシティー変更・ノート分割・スケール追加を参照ホストで再実行した。標準入出力は40組80結果、WindowsのVST3共通提案インターフェースは30組60結果が通過した。背景和声の例では両SDKがノート選択 `lite.note.2.1` を維持し、改訂2で `sync.scale` を読んでUndo後の改訂3で元の和声を復元した。4言語の編集ガイドに改訂ごとの表を追加し、比較・背景和声・Windowsの試験手順を翻訳不足なしで再生成した。編集ガイドの他の節には未登録翻訳639件、閲覧版全体には別ページの構造指摘230件が残る。独立DAWでの試験は未実施。正式リリースは保留。 [スコア編集と背景和声の手順](../examples/sdk/tools-editing/README.md#compare-score-edits)

## VST3の保存編集提案とProject Syncを一度に検証する

developの710ca34bから、VST3から保存編集の提案を受け取る手順と、保存確定後のProject Sync通知を4言語で再生成した。各表の改訂、ゲイン、監視側の値、通知を照合し、両方を一度に確認するWindowsコマンドを追加した。参照ホストで実行し、Undo後にZIPが以前と同一でも古い提案が拒否されること、先に確定したCLAPの値と音声が残ること、実VST3 Toolが許可範囲内のビューを再生することを確認した。編集ガイドの未登録翻訳は732件から639件に減り、閲覧版全体には別ページの構造指摘230件が残る。独立DAWでの試験は未実施。正式リリースは保留。 [保存編集と同期の手順](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

## 保存済みオートメーション点の変更・挿入・削除を4言語で照合する

developのeb04c623から、保存済みの点の変更・挿入・削除、提案、Undo後の同期を4言語で再生成した。検証では通常のVST3ゲイン試験モジュールがオートメーションのセッションを拒否したため、`OSTF_VST3_AUTOMATION_FIXTURE` を有効にして現行ソースからビルドし直した。この準備条件をガイドに明記した。WindowsでVST3・CLAPの実音声とZIPの復元、挿入時の13段階、競合した削除後の再提案、実VST3の提案・同期経路を照合した。編集ガイドの未登録翻訳は840件から732件に減り、全体の構造検証には別ページの230件が残る。GitHubの配布試験47545902566はWindows・macOSで完了し、Ubuntuは翻訳カタログの確認で停止した。独立DAWでの試験は未実施。正式リリースは保留。 [保存済みオートメーションの実行例](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

## 型付きパラメーターの保存・Undoと再読込の手順を再生成する

developの99aa1b89から、保存競合、確定応答の回収、VST3とCLAPを同じOSTFPに保存する手順、外部保存の再読込と失敗処理を4言語で再生成した。対象3節で訳文の不足がなく、見出しへの既存リンクと全28個のコード例を維持している。再生成時に原文と同じ見出しIDが直前にある場合は重複させない。編集ガイドを対象にした未登録翻訳は900件から840件に減った。閲覧版全体は別ページの230件が残る。GitHubの配布試験47545583394はmacOS・Windowsで通過し、Ubuntuは翻訳カタログ確認で停止した。独立DAWでの試験は未実施で、正式リリースは保留。 [保存・Undoの手順](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

## 外部DAWの同期記録の書き方を翻訳データに登録する

developのb1999626から、外部DAWでのProject Sync検証手順とWindowsでのVST3準備手順を `tools/reader_text.json` に登録した。通知・購読・改訂・編集結果のJSONフィールドを原文どおりに保ち、4言語で再生成した対象部分が掲載内容と一致することと、全28個のコードブロックを照合した。編集ガイドの未登録翻訳は1008件から900件に減った。全閲覧版の構造検証には別ページの230件が残る。独立DAWでの実行と正式リリースは保留。 [同期手順と記録項目](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

## OSTF Toolsの保存と外部DAWの同期手順を4言語でそろえる

developの1a774631から、4言語のOSTF Tools編集ガイドに、型付きパラメーターの保存・Undoと、外部DAWでProject Syncを確かめる9段階の手順を補った。Windowsで現行ソースからVST3の試験用ローダーとフィクスチャーをビルドし、VST3・CLAPそれぞれ17段階でPythonとJavaScriptの記録が一致した。2台の再読込と競合、UndoによるZIPの復元も確認した。外部DAW用の検証器は試験用アダプターで4件が通過し、独立DAWでの接続試験は未実施。閲覧版の構造検証は別ページの230件が残る。前回のGitHub配布試験ではUbuntuとmacOSで隔離パッケージとスキーマを検証でき、macOSとWindowsの配布ジョブは完了した。Ubuntuは翻訳カタログの不足17023件で停止した。編集ガイドに絞った集計では、日本語・スペイン語・簡体字中国語に各336件の未登録項目がある。正式リリースは保留。 [4言語の編集ガイド](../examples/sdk/tools-editing/README.md#saved-typed-parameter) · [前回の配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47544920129)

## 配布SDKの6/8拍子試験とPortable DSPガイドをそろえる

developの64b2d1b4で、GitHub Actionsの独立Portable DSPとCLAPの試験が通過した。Ubuntu・macOS・WindowsのSDK配布ジョブは、隔離した利用側のディレクトリに6/8拍子のスコア2件がなく、既存の作曲試験で停止した。ステージング処理に2件を加え、Windowsで新しくビルドしたnpmパッケージとwheelを使って、作曲サンプルの試験7件が通過した。4言語のPortable DSPガイドにはノートゲインの例と、ハイパスのC・Python・WAV・MCPの実行例、測定表、OSTFPとの連携図を補った。4言語ともコードブロックの順序と内容が原文に一致し、WindowsでハイパスWAVの3試験が通過した。閲覧版全体の構造検証には別ページの234件が残る。正式リリースは保留。 [Ubuntuの配布試験](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47544105724/job/145748722760) · [Portable DSPガイド](../sdk/portable-dsp/README.md#streaming-dc-block)

## Ubuntuで24ビットWAVの取り込みを照合し、配布検証の停止箇所を修正する

developの3ea4320cを対象にしたUbuntu 24.04のGitHub Actionsで、GNU C++ 13.3.0を使い、ソース配布物から独立WAVツールをビルドした。利用側のCTestは14件すべて通過し、拡張PCM24と32ビット格納PCM24のCLIケースを含む。MCPの標準入出力試験も通過。別ジョブで確認したWindowsのCLAPホストのビルドエラーと、Python・C++ APIリファレンスの古いサンプル行番号を修正した。ローカルMSVCのC++17コンパイル、CLAPホスト試験4件と128イベントの音量処理、Python 3.13.9でのAPIリファレンス再照合が通過。翻訳カタログの全体検証はローカルで不足項目を報告しており、次はCIを確認したうえでファイル別の不足件数から対象を選ぶ。正式リリースは保留。 [Ubuntuの検証結果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47543538585/job/145746952747)

## 32ビット幅に格納された24ビットPCMを取り込む

developのc9e6b453から、独立WAVツールで有効24ビット・格納32ビットの拡張WAVを解析し、指定区間を3バイトPCM24に変換できる。Windows CLIで通常のPCM24と同じ解析値、符号付き端点、モノラルの奇数バイト、複数ブロックのステレオ、空区間を照合。読み取ったサンプルの下位バイトが非ゼロなら拒否し、途中の失敗でも出力を残さない。MCPで `sourceContainerBits` と `sampleBits` の両方、および出力の全バイトを検証。次は独立WAVツールのクロスプラットフォーム検証へ同じ入出力ケースを通す。正式リリースは保留。 [対応条件と取り込みの手順](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

## WAVE_FORMAT_EXTENSIBLEのPCMを読み取る

developのcab41422から、独立WAVツールが有効ビット数と格納幅が同じPCM16・PCM24の拡張ヘッダーに対応する。対象は中央モノラルと前方左右ステレオ。Windows CLIで各ビット深度とチャンネル数の組み合わせの解析、等倍書き出し、区間抽出を照合し、非PCM、別配置、格納幅と有効ビットの違い、不正な拡張長を拒否した。MCPのPCM24処理を拡張ヘッダーの入力で確認。出力は従来のPCMヘッダー。次は32ビット格納の有効24ビットPCMを取り込む場合のサンプル配置と書き出し方針を検討する。正式リリースは保留。 [対応条件](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)
