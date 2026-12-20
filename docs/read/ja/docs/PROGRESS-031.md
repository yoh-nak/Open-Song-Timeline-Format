<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-031.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-031.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-031.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-031.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)


[五線・小節位置検出 0.1.0-rc.1 プレビュー](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[記録一覧](PROGRESS.md) · 3001–3100

## CLAPサイドチェインのコールバックを3つのレートで計測

WASAPI参照ホストでステレオ主入力とモノラル検出入力を分けて配線した。44.1／48／96 kHzのReleaseビルドと48 kHzのDebugビルドで、計3,900ブロックの出力はC ABIの参照PCMと一致し、検出入力は書き換わらなかった。48 kHzの連続3,000ブロックの最大処理時間は2.389 msで、全試験でブロック時間の超過とプロセスI/Oは0件だった。Debug CRTでは計測範囲内の確保・解放が0件で、対照では各6件を検出した。音声デバイス不要の試験をWindowsの配布ワークフローに追加した。

## 独立DAWでサイドチェインの保存・再生・Undoを検証

Windows x64の独立DAWへ既存のステレオ素材とモノラル検出音を取り込み、検出音のメイン出力を切ってCLAPコンプレッサーへ送った。48 kHzの3,000フレームは、保存前、再読込後、配線を外してUndoした後のすべてで参照波形と完全一致した。配線なしでは原音と一致し、保存されたプラグイン状態のハッシュも参照と一致した。WASAPIのプロセス再生を照合する検証を追加し、収録から切り出した両チャンネルも完全一致した。Windows Performance Recorderはシステム計測の開始を拒否したため、スレッド待機は未計測。

## CLAPコールバックの時間・メモリー確保・I/Oを実測

Windowsの48 kHz出力でCLAPの固定グラフを計測した。44.1／48／96 kHzのクライアント各300ブロックと、48 kHzの連続3,000ブロックで参照PCMが一致し、処理時間がブロック時間を超えた回は0件だった。3,000ブロック試験のコールバック最大値は3.7654 msで、ホストの出力キュー見積もりの超過は1件だった。Debug CRTで測定した48 kHzの300ブロックは確保・解放とも0件で、有効化・無効化の対照は各15件を検出した。WindowsのプロセスI/Oカウンターは全測定で0件だった。個々のスレッド待機と他のアロケーターは未計測。

## 独立DAWでゲイン・平均化フィルター・ディレイを照合

Portable DSPの固定グラフをCLAP参照例として追加した。44.1／48 kHzの分割処理とリセットが通過し、独立CLAP検証器は18件合格、26件スキップだった。Windows x64の独立DAWでは、48 kHzのインパルスを入力したステレオ書き出しの全96,000フレームが期待波形と一致した。ネイティブ保存・再読込後も完全一致し、WASAPIプロセス出力は収録起点を合わせると同じ波形になった。コールバックの所要時間、メモリー確保、ブロッキングI/Oは引き続き未計測。

## 独立DAWでPortable DSPのCLAPゲインを保存・再読込

分離した試験設定でTransitがCLAPゲインを検出し、ゲイン0.5の設定を保存した。無音バックエンドで再生位置の進行を確認した。保存前と再読込後の48 kHz・ステレオFloat32書き出しは、対照の半分の振幅と96,000フレームすべてで一致した。WASAPIで実機を開いてプロセス出力を収録し、収録起点を揃えた96,000フレームも両チャンネルで完全一致した。アナログ出力とコールバックの時間・メモリー・I/Oは未計測。

## 同一のDAWprojectを2つの独立DAWで保存・再読込・書き出し

新しいトラック構造の同じDAWprojectをWindows x64の2つの独立DAWで検証した。どちらも12,000〜42,000フレームに配置し、移動、Undo、ネイティブ保存と再読込を確認した。セッションと書き出しを48 kHzに揃えた再試験では、Float32出力が−3 dBの期待波形と最大絶対誤差1.12×10⁻⁸で一致し、クリップ外は無音だった。44.1 kHzから48 kHzへの書き出しは許容差を超えた。配布ワークフローにトラック参照とWAV保持の回帰試験を追加した。ローカルの15件が通過した。

## 同じDAWprojectを別のDAWで取り込めるトラック構造に変更

Transit v0.7.6は旧配置のファイルを開くと音声クリップの省略を報告した。トラック参照を親のLanesへ置く形で書き出し直すと、同じWAVを12,000〜42,000フレームに取り込んだ。保存、先頭への移動、Undo、ネイティブプロジェクトの再読込を確認した。ネイティブ保存時のFloat32素材は変換後の元PCMと完全一致した。ステレオの書き出しは左右とも−3 dBを適用した期待波形と最大絶対誤差1.12×10⁻⁸で一致し、クリップ外は無音だった。旧配置と新配置はどちらも公式スキーマとブラウザーで再検証した。

## 独立DAWのFloat32書き出しを配線ゲイン込みで照合

試験セッションと書き出しを48 kHzに揃え、マスターと単体トラックのPCM16を比較した。いずれも元のWAVに完全一致しなかった。マスターのFloat32出力は、あらかじめ指定した−3 dBを元の波形に適用すると、シフトなしで最大絶対誤差1.12×10⁻⁸に収まり、前後は完全に無音だった。受入スクリプトで−3 dBは通過し、0 dBの指定はフレーム12,005で不一致を報告した。既存のPCM16照合と8件の単体試験も通過した。

## DAWprojectの直接取込で配置とUndoを照合する試験を追加

Windows x64のFender Studio Pro 8.0.0.110141でDAWprojectを直接開き、取り込まれたWAVのハッシュが元の素材と一致した。保存されたイベントから、元の配置、先頭への移動、Undo後の復元を照合し、保存したセッションを開き直した。48 kHzのモノラルPCM16書き出しは元の波形と一致せず、先頭側の無音区間でもフレーム1から差があった。受入スクリプトは配置の記録を受理し、PCMの不一致を報告した。6件の単体試験と既存のWAV単体の試験も通過した。

## 保持済みWAVを独立DAWのネイティブバンドルに保存

照合済みの保持済みWAVをLMMSのサンプルトラックに配置した。ホストが作成したバンドルはWAVを同梱し、相対パスで参照した。別プロセスで開き直し、フォルダを移動しても48 kHz・ステレオの書き出しPCMは完全一致した。目標の12,000〜42,000フレームの外は無音だった。元の素材との比較では最大355 PCM16値の差があり、内部の比較区間を1フレームずらした場合の最大差は1だった。サンプル単位の配置一致、DAWprojectの直接取込、ホストのUndoは未確認。

## 独立DAWのプロジェクトで保存した音色を再現

Windows x64のLMMS 1.3.0-alpha.2で、Visitから解決済みのBank 3・プリセット42を設定し、試験用のA4を加えてネイティブプロジェクトとして保存した。別プロセスで再読込し、48 kHz・ステレオのPCM16全192,000フレームが保存前の書き出しに完全一致した。元のBank 5・Program 17を使う対照は無音だった。素材の移動後はコピー先を明示すると同じPCMを再現した。ネイティブ保存は絶対パスを残し、相対参照の試行はホストが拒否した。OSTFPの直接取込、ホストのUndo、リアルタイム動作は未検証。 [受入手順](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

## 保存した音色の対応表を別プロセスで再読込

対応表、OSTFP、外部SoundFontを参照ホストの別プロセスで開き直し、Visitから同じプリセットを選び、Float32 PCMを完全一致で再現した。対応表・素材・OSTFPの差し替え、素材の欠落、不正なBank番号を拒否し、失敗時には指定の出力先を作らないことを確認した。 [再現手順](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

## 保存されたBank／Programを外部音源の別の音色に対応付ける

同じVisitのBank 0:5・Program 17から、従来のCLAP状態と、外部SoundFontのBank 3・プリセット42を個別の受け側で選べることを確認した。SoundFontのIDとハッシュを照合してからFluidSynthで発音・消音を検査し、元の番号を直接渡した場合は受け側が拒否した。マップ、素材、スコア、PCMの識別値を保存し、JavaScript SDKから再照合した。 [試験手順](SDK_ADOPTION.md#map-the-same-program-to-an-external-instrument-preset)

## Project Syncの読み直し中に不正な応答を診断

JavaScriptとPythonのProject Syncクライアントで、読み直し中の不正な応答を受け取ると診断コードを返し、保留中の要求を維持するようにした。別の購読、古い改訂、読み直しが済んだ後と切断後の応答は引き続き無視する。前のnpmとwheelで発生した実行時例外を再現し、修正後は同じ参照例で改訂2の読み直しと改訂3のUndoを照合した。 [APIリファレンス](../sdk/API_REFERENCE.md#read-after-a-project-sync-notice)

## 受け側のプロジェクト試験用に照合済みのWAVと配置を用意

DAWprojectの内部WAVを照合したうえで、元の48 kHz WAV、書き出し範囲を確保する無音WAV、配置情報を出せるようにした。既存の受け渡し素材では30,000フレームの音声と対象範囲を再現し、ブラウザー対照の照合も通過した。隔離版Audacityではファイル関連付けの確認とプラグイン検索を確認したが、再起動後の操作用パイプは時間内に開かなかった。Audacityで保存・再読込した結果は取得できていない。 [再現手順](SDK_ADOPTION.md#check-the-receiving-applications-placement-and-undo)

## 独立プレーヤーのWASAPI出力を別プロセスで照合

WindowsでFluidSynth 2.6.3のWASAPI出力をプロセス単位で48 kHzのFloat32 PCMとして取得した。外部SoundFontのハッシュと演奏データを照合し、発音の間隔と消音を確認した。プレッシャーありの左ピークは対照の約50.4%で、右ピークは一致した。両試行で捕捉パケットの不連続と時刻エラーはゼロだった。 [再現手順](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

## 独立プレーヤーで外部SoundFontとMPEを再生

OSTFPから準備した演奏を標準MIDIファイルでFluidSynthの独立プロセスに渡した。必須の外部SoundFontを事前に照合し、発音・消音と片側チャンネルのプレッシャーをPCMで確認した。高速書き出しと、128・512フレーム指定のファイルドライバーで同じ試験を実行した。実機への出力とDAWのコールバックは未検証。 [再現手順](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

## 配布SDKから外部プリセットの引き継ぎを確認

参照ホストに、利用者が選んだOSTFPの識別値を再照合してから許可済みプリセットを読む手順を追加した。照合に成功した場合と、別のZIPに差し替わった場合を別プロセスで試験した。OS間比較には必須プリセットの欠落・照合不一致・一致の報告を追加した。 [手順と受入条件](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

Windowsで、照合済みの外部SoundFontをFluidSynth 2.6.3で鳴らした。48 kHzの10,240フレームは、同じ素材を直接読み込んだ対照とFloat32 PCMのハッシュが一致した。素材の欠落と不一致を拒否し、譜面とアーカイブのバイト列も保持した。

## 必須外部素材をホストから渡してOSTFPを開く

開発中のTypeScript・Python SDKで、ホストが渡した外部素材をManifestのSHA-256で照合し、必須素材があるOSTFPを読み込めるようにした。両言語で欠落・照合成功・ハッシュ不一致・ハッシュなし・未宣言ID・上限超過を検査し、アーカイブの識別値と元のメンバーが保たれることを確認した。実製品での素材アクセスや音声処理は未検証。次は第三者アプリのOSTFP取り込みで素材照合結果を記録する。 [APIと使用例](SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

## 受け側の配置・Undo・再読込をWAV照合に追加

配置・Undo・Redo・再読込の範囲を記録し、元のDAWproject、保存したプロジェクト、書き出しWAVのハッシュと照合できるようにした。既存のブラウザー対照音声と作成したホスト記録で検査し、Undoで配置が戻らない記録を拒否した。独立アプリでの保存と書き出しは未確認。 [再現手順](SDK_ADOPTION.md#check-the-receiving-applications-placement-and-undo)

## WASAPIの遅延対照で波形と音声イベントを同時確認

第80ブロックの送信を意図的に遅らせたところ、空キューを記録し、照合信号の第33,123フレームで両チャンネルが無音になった。同じ試行のETWでは、試験プロセスに紐づく2つのオブジェクトを照合したが、対象のグリッチ・ドロップ通知はなかった。遅延より先に波形差が出た試行は対照として拒否した。 [再現手順](SDK_ADOPTION.md#compare-an-intentional-buffer-stall-with-captured-samples)

## WASAPIのプロセスループバックで波形を照合

Windows x64のプロセス専用ループバックで、ゲイン・フィルター・ディレイを通した48 kHzステレオ96,000フレームと前後各64フレームの無音が全サンプルで一致した。1フレーム欠落、チャンネルの改変、無音不足を拒否する対照試験も通過した。物理出力は未検証。 [再現手順](SDK_ADOPTION.md#compare-the-process-loopback-waveform)

## WASAPIのキュー警告を音声エンジンのイベントと照合

Windowsの実出力で無音の1,800ブロックを処理し、同じクライアントに紐づく通知1,805件を照合した。第851ブロックのキュー警告に重なった通知は1件で、対象のグリッチ・ドロップイベントは記録されなかった。音の連続性は未検証。 [再現手順](SDK_ADOPTION.md#match-render-warnings-to-windows-audio-engine-events)

## WASAPIのDSP処理時間とバッファー提出時間を分けて確認

Windows x64の実出力経路で、48 kHzのゲイン・フィルター・ディレイを6,000ブロック、44.1 kHzのサイドチェーンを3,000ブロック実行した。送信前のPCMはすべて一致した。前者は非空キューの推定時間超過1回と空キュー3回を観測し、後者はどちらも0回だった。デバイスのアンダーランはこの測定からは判定できない。 [再現手順](SDK_ADOPTION.md#measure-render-submission-separately-from-dsp)

## WinMMのMPE送受信時刻を照合する試験を追加

Windows x64で検査器をビルドし、ポート一覧、無効なポートと不完全なノート列の拒否、受信記録の判定8件を確認した。このPCではMIDI Servicesが利用できず、専用ループバックも見つからなかったため、実際の送受信は行っていない。 [再現手順](SDK_ADOPTION.md#capture-mpe-timing-on-a-dedicated-winmm-loopback)

## 独立音源でMPEのプレッシャーとチャンネル再利用を検証

Windows x64のFluidSynth 2.6.3に、OSTFPから再確認したMIDIバイトを渡した。片方のプレッシャーを加えても反対側のPCMは完全一致し、再利用時の初期化ありでは新規発音と一致した。初期化を省くと再利用した音も減衰した。発音中のAll Sound Offでフレーム5,120から無音になった。MIDI-CIと実機へのリアルタイム送信は未検証。 [再現手順](SDK_ADOPTION.md#compare-mpe-playback-in-an-independent-synthesizer)

## MPEのメンバーチャンネルを参照音源で検証

Windows x64のC++参照音源に、フレーム位置とMIDIバイトだけを渡した。重ねたA4の一方へのプレッシャー、片方だけの消音、チャンネル再利用、リセット後の無音を48 kHzのPCMで照合した。再利用前の初期化忘れ、誤ったノート番号、余分なバイトを拒否した。MIDI-CI交渉と実デバイスへの送信は未検証。 [再現手順](SDK_ADOPTION.md#render-mpe-member-messages-with-a-standalone-receiver)

## 受け側DAWのWAV書き出しを絶対フレームで照合

書き出しの起点を指定して、代替音声とその前後の無音を照合できるようにした。Chromeオフラインの対照素材では、開始フレーム0と250の書き出しを受理し、1フレーム遅れと末尾無音の不足を拒否した。REAPERでは専用設定と既存プラグイン索引を使用してもVSTスキャンを抜けられず、保存と再読込は未確認。

## DAWprojectの保存位置でWeb Audioの出力を照合

Chromeのオフライン処理で保存済みDAWprojectの代替クリップを配置し、前後の無音と、PCM16へ戻した30,000フレームの一致を確認した。Float32の最大差を記録し、クリップの開始をずらした場合は境界が一致しないため拒否した。

## 代替音声をDAWprojectに配置して再読込を検証

30,000フレームの代替WAVを同梱し、譜面から計算したフレーム12,000から42,000の区間に配置した。開き直したZIPを公式のProject・MetaDataスキーマで検証し、秒単位の位置、マスターへの経路、同梱WAVの一致を確認した。位置・送り先・照合用WAVを差し替えた例は拒否した。

## 曲の途中に置いた代替音声をWAVの部分範囲から書き出す

開始Tick 240の代替音声で、譜面上のフレーム12,000から42,000、元入力の11から30,011、代替素材の19から30,019、遅延補償したDSP出力の3から30,003を個別に照合した。30,000フレームの出力はPython、JavaScript、Windowsのメディア読み取りで一致し、境界外の目印サンプルは含まれなかった。

## Windowsのメディア読み取り結果をOSTFPの代替音声と照合

Media Foundationで書き出したWAVを読み取り、テンポ変更のある36,000フレームと固定テンポの48,000フレームが、マニフェストで結び付けた代替音声とバイト単位で一致することを確認した。譜面のTick、保存WAVの区間、3フレームの遅延補償後のグラフ区間を記録した。公開済みのPython SDKでも同じPCMを取得できた。

## 代替WAVの書き出し結果をJavaScriptの受け側で照合

Pythonで書き出した代替WAVとその結果を、JavaScriptで元のOSTFP、引き継ぎレポート、WAVとPCM、提供されたプリセットに照合した。5種類の識別情報の差し替えを個別に拒否し、公開済みnpm版でも同じ受け渡しを検証できた。

## 外部素材のハッシュ不一致と引き継ぎレポートの変更を検出

ホストから渡された外部素材のSHA-256が宣言と違う場合、マニフェストの該当フィールドの位置を返す。代替WAVの書き出し例では、別途指定したSHA-256で引き継ぎレポートの原本を照合できる。同じJSON内容でも空白が変われば拒否し、既存のWAVを保持する。

## 不足している外部素材をOSTFPの事前診断で特定

PythonとTypeScriptで外部素材のID、マニフェストのメンバーパス、配列内のJSON Pointerを返すようにした。必須素材の不足で読み取りを拒否しても、原本のハッシュとバイト数を返す。任意素材の不足は警告として確認できる。

## 反復境界を照合するOSTFPとWAV受入素材を生成

PythonとJavaScriptで照合したOSTFP、検出信号、主入力、連続処理とリセットの基準WAVをまとめた。WAVの検出信号をFloat32で渡した際の参照出力差を記録し、連続出力をリセット結果として提出する誤りをフレーム55で検出した。受け側のホストによる書き出しは確認待ち。

## 反復境界でコンプレッサーの状態維持とリセットを比較

保存した8フレームのリリース設定で、反復区間の検出信号を無音にした。Python、JavaScript、C ABI 1はいずれも、状態を維持した場合は反復の先頭で圧縮が残り、明示的にリセットすると先頭からゲインが1になることを確認した。指定解除とUndoは同じ設定を保持する。

## 反復するVisitのモノ検出をネイティブABIで照合

48 kHz、110フレームのステレオ出力を、保存したComp選択、反復区間の無音指定、指定解除の3ケースで照合した。モノ検出と同じ信号を左右に複製したステレオ検出は、C ABI 1で同じFloat32バイト列になった。反復境界を前後する分割でも一致し、SDKのFloat64出力との最大絶対誤差は約1.59×10⁻⁸だった。

## 独立ホスト向けのサイドチェインWAV受入素材を追加

保存済みグラフを照合して主入力とモノ検出信号をWAVで生成し、処理結果・再読込後・検出信号を無音にした結果を個別に比較できるようにした。Windows x64で44.1 kHzと48 kHzの基準WAVを受理し、誤った無音比較と変更された入力素材を拒否した。独立DAWで実際に保存・再読込・書き出しした結果は確認待ち。

書き出しの形式違いとPCM不一致を機械可読な診断で返すようにした。無音比較のサンプルレートが違う場合も、ほかの書き出しの比較結果を維持する。

## Visitのモノ検出配線を明示マトリクスで保持

保存されたモノ検出の信号をDSPグラフ内のマトリクスで左右へ複製し、ステレオコンプレッサーへ渡す経路を追加した。Visitの選択・解除と再読込で配線を維持し、PythonとJavaScriptで反復後の検出信号と出力PCMを照合した。ステレオの送信元をモノ入力ポートへ直接つないだ構成は拒否した。

## モノ検出のFloat64レンダーとネイティブFloat32出力を比較

ステレオ主入力と幅の異なるモノ検出入力を、Portable DSPの直列レンダーで利用できるようにした。44.1 kHzの2経路で257フレームを比較し、ゲイン・フィルター・ディレイの最大絶対誤差は0、サイドチェインは約1.49×10⁻⁸だった。ネイティブの一括処理とリセット後の不均等分割は両経路で同じFloat32バイト列になった。

## 選択DSPグラフと実測したネイティブ経路を照合

44.1 kHzのゲイン・フィルター・ディレイとモノ検出サイドチェインについて、OSTFP内の構成が参照ホストの設定と一致することを確認してからWASAPI実測記録を照合した。異なるグラフ、レート、存在しないIDを各2件拒否した。グラフの照合は公開済みSDK 1.0.0の読み取りAPIでも同じ結果になった。

## OSTFPの事前診断に実行時ABIの照会を接続

Pythonの事前診断例で、保存形式の版に加えて実DLLのABI番号、能力ID、必要なエクスポートを照会できるようにした。44.1 kHzのWASAPI実測記録2件を照合し、異なるレート・処理経路の記録4件を拒否した。ライブラリーが見つからない場合も原本保持は可能で、準備済みネイティブ経路を利用できないことを報告する。

## テンポが変わるOSTFPの代替WAVを照合

120 BPMから240 BPMに変わる960 Tickの範囲をSDKで36,000フレームに換算し、保存範囲と3フレーム補償後のPCM16を照合した。PythonとJavaScriptの開発版および公開済みSDK 1.0.0が同じ結果を返した。テンポだけ変更してハッシュを更新したOSTFPは、フレーム範囲が変わるため拒否した。

## 代替WAVの再レンダーで遅延補償とテールを検証

7フレームの遅延とテール、3フレームの補償を持つグラフで48,007フレームを再生成した。出力の先頭から3フレームを除き、保存Tick範囲に対応する48,000フレームが期待WAVと一致した。JavaScriptも同じ範囲のPCMを照合した。テールを2フレームにした資料は拒否され、既存WAVは維持された。

## OSTFPの代替WAVをPortable DSPの再レンダーと照合

固定テンポのソース960 Tickに対応する48 kHz・モノラル48,000フレームを、保存されたPortable DSPグラフから再生成した。PythonのPCM16は独立に作成したWAVと全フレーム一致した。JavaScriptからも同じグラフを実行し、Float64出力のハッシュと書き出したWAVの原本一致を確認した。旧来の別音声は再レンダー比較で拒否した。

## OSTFPの代替音声を書き出すときに外部プリセットを照合

ホストが渡す外部プリセットのバイト列を宣言済みハッシュで照合し、OSTFPと代替WAVの内容を維持した。誤ったバイト、上限超過、ハッシュ欠落、必須外部素材の未解決を拒否した。Pythonが書き出したWAVをJavaScriptからパッケージ内の原本とバイト単位で照合した。

## 別環境のサイドチェイン検証で保存プロジェクトと配線記録を照合

WAVの比較に保存済みプロジェクトと配線記録のハッシュを追加し、以前の比較記録を再計算できるようにした。44.1 kHz・48 kHzの参照ホスト資料で旧記録と新記録の再照合が通過し、配線記録の差し替えを拒否した。独立DAWは分離したプロファイルで2回ともプラグインのスキャン中に停止し、この環境での書き出しは未取得。

## WASAPIのクライアントレートと実際のブロック長を比較

Windows x64の48 kHz共有出力で、ゲイン・フィルター・ディレイとモノ検出入力のサイドチェインを44.1、48、96 kHzで各150ブロック観測した。各実行で提出前のPCMが期待値と一致し、処理時間が実際のブロック音声時間を超えた観測は0件だった。44.1 kHzのブロックはゲイン経路が441〜889フレーム、サイドチェインが441〜448フレーム、48 kHzは両方480フレーム、96 kHzは両方960〜972フレームだった。

## WASAPIトレース照合の適合試験を配布工程に追加

外部トレース照合用の模擬素材を単独で実行できる5件の試験にまとめ、Portable DSPソースZIPの展開後に実行するようWindowsの配布ワークフローを更新した。照合結果にはQPC分解能で測れなかった処理区間の数を追加した。全区間が測れなかった場合は照合を拒否する。

## WASAPIの処理窓を外部トレースと照合できるようにした

Windows x64で48 kHz・ステレオの2経路を各150ブロック観測し、処理スレッドIDとQPC区間を記録した。CTests 3件、新旧の測定記録4件の照合、模擬トレースを使った各経路8件の確認が通過した。Windows Performance Recorderはシステムトレースの開始権限を有効にできず、実ETWによる待機と同期I/Oの観測は未実施。

## DSP処理区間のWindowsプロセスI/Oを測定

Windows x64のReleaseビルドで、48 kHzの2経路を各300ブロック観測した。事前の同期読み取りを各1件検出し、処理区間内の読み取り、書き込み、その他のI/O操作はいずれも0件だった。2件の自己試験と測定記録の再照合が通過した。

## WASAPIのDSP処理中にデバッグCRTのヒープ操作を測定

Windows x64のDebugビルドでは、DLLの準備と破棄で確保系操作と解放を各4件検出した。48 kHzで各300ブロック処理したゲイン・フィルター・ディレイとサイドチェインでは、このCRTで確保系操作と解放は各0件だった。3件のデバイス不要の試験と測定結果の再照合が通過した。

## WASAPI観測を実際にロードしたDLLに紐付け

Windows x64の共有出力で、ゲイン・フィルター・ディレイとモノ検出入力のサイドチェインを48 kHz・ステレオで各300ブロック測定した。PCMは期待値に一致し、処理時間がブロックの音声時間を超えた観測は0件だった。キューパディングが0の観測はサイドチェインで1件あった。別DLLの指定、改変した観測、適合判定の書き換えを拒否した。

## オフラインDSPの拒否理由を要求内の位置に紐付け

PythonとTypeScriptの公開レンダーAPIで、レート、チャンネル幅、グラフID、必須検出入力、検出ポートの拒否に要求内の位置を付けた。受入例はSDKが返した位置と原因を記録する。

## MIDI 2.0レシーバーをSDK配布時の適合試験に追加

Windows x64で公開済みSDK 1.0.0を使い、ネイティブレシーバーを含む適合試験を実行した。53ファイルの証跡を照合した。比較処理の5試験は通過し、バイナリーの不一致、誤差超過、リセット失敗を拒否した。GitHub上の3環境での実行は未確認。

## MIDI 2.0のUMPをC++レシーバーで鳴らす

Windows x64のC++レシーバーで、48 kHz・2112フレームを一括と分割でレンダーした。両方のPCMは一致し、独立計算との最大誤差は約5.34×10⁻⁸だった。発音中のリセットは無音となり、別チャンネルと初期化欠落を拒否した。

## MIDI 2.0で重なる同音を別々に消音する参照例を追加

同じA4の後発音を先に止め、そのNote Indexを再利用しても先発音のプレッシャーが続くことを確認した。開発版と公開済みSDK 1.0.0で、10パケットと4件の拒否を照合した。実機出力は未検証。

## 両サンプルレートで検出ルートだけを無効にしたOSTFPを照合

Windows x64のCLAP配布試験で、44.1 kHzと48 kHzの両方について、検出ルートの有効フラグだけを変えたOSTFPを別プロセスで開き直した。有効、再読込、無効の各3000フレームはすべて期待値と完全一致した。ルート変更のない対照と主入力WAVを変更した対照は拒否した。独立DAWの起動画面では既存VST3のスキャンが応答停止となった。

## サイドチェインの配布試験に44.1 kHzと無効ルートの対照を追加

Windows x64でCLAPの配布検証を実行した。48 kHzでは元の参照音声、再読込後、検出ルート無効の3つ、44.1 kHzでは再読込後の参照音声を各3000フレーム比較し、最大絶対誤差はすべて0だった。REAPERの別設定での再試行もVSTスキャンの段階で止まったため、独立DAWの書き出しは引き続き未確認。

## サイドチェインの再読込と検出ルート無効時のWAVを個別に照合

Windows x64で48 kHz・3000フレームのCLAP参照出力を照合した。経路有効時、再読込後、ゼロ検出入力の3つが期待値と完全一致し、対照用に処理済みWAVを渡した場合は拒否した。WAVの4試験も通過した。独立DAWでの起動試験はVSTのスキャンで止まり、DAWの書き出しは未確認。

## 同じOSTFPのサイドチェインをVST3とCLAPで照合

Windows x64で、同じOSTFPに保存したモノ検出素材をVST3とCLAPの別プロセスで再生した。48 kHz・512フレームで各処理の期待値を照合し、VST3側だけのゲイン編集と元のPCMの完全復元を確認した。開発版と公開済みSDK 1.0.0のPythonとJavaScriptで通過し、従来のVST3配線試験も通過した。

[VST3とCLAPで検出入力を共有する再現手順](SDK_ADOPTION.md#share-a-saved-detector-between-vst3-and-clap)

## 他社DAW向けのサイドチェインWAV素材と照合を追加

検証済みOSTFPからステレオ主入力とモノ検出入力をWAVにし、書き出しを照合できるようにした。44.1 kHzと48 kHzの両方で、別プロセスの参照ホストが再読込した3000フレームが完全一致した。1フレームのずれを検出し、PCM24への量子化後の出力も許容差内だった。第三者DAWによる書き出しは未検証。

[サイドチェインWAVの再現手順](SDK_ADOPTION.md#check-sidechain-wav-exports-from-another-host)

配布手順の再検証では、独立CLAP検証で非正規化数の処理が遅くなる警告を再現した。x86-64のサイドチェイン処理中だけ非正規化数をゼロとして扱い、正常終了と入力拒否の両方でホストの浮動小数点設定が復元されることを確認した。

## 同じCLAPバイナリーの独立検証とOSTFP再現を照合

Windowsでclap-validator 0.4.1によるサイドチェインエフェクトのライフサイクル検証を採取し、32項目が合格した。未実施の12項目は理由を保存した。同じモジュールでOSTFPを保存・再読込し、別プロセスで4500フレームのPCMと検出経路を照合した。

[独立CLAP検証とOSTFP再現の手順](SDK_ADOPTION.md#retain-independent-clap-validation-with-sidechain-replay)

## 独立ホストの編集ログを成果物と照合

Tools起動チェッカーに、DAWの操作ログをCoreとOSTFPのプレビュー、保存、再読込、Undoの成果物と照合する任意モードを追加した。Windowsの参照ホストで4ケース・16イベントをライブ採取とオフライン再照合の両方で確認した。再読込の記録を書き換えてログのハッシュを再計算した場合も拒否した。第三者DAWによる採取は未実施。

[独立ホストの操作ログ照合手順](SDK_ADOPTION.md#match-an-independent-host-transaction-log)

## Windowsの音声出力でモノのサイドチェインを照合

Windowsの共有出力で48 kHz・ステレオを3000ブロック検証した。独立したモノ検出信号に応じて左右を同じ比率で減衰し、出力と検出信号は全サンプルで期待値と一致した。処理がブロックの音声時間を超えた観測は1回、キューのパディングが0だった観測は2回。音声デバイスなしの基本処理とサイドチェインの試験も通過した。

[WASAPIサイドチェイン試験の再現手順](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

## Windowsの共有音声出力で連続処理を観測

WASAPIの既定出力で48 kHz・ステレオを3000ブロック処理し、ゲイン、フィルター、遅延のサンプルがすべて期待値と一致した。音声クロックは約30秒進んだ。無音を送信し、処理時間が各ブロックの音声時間を超えた回数と、キューが空だった観測回数はいずれも0だった。イベント間隔の最大値は約29.05 msだった。

[WASAPI試験の再現手順](SDK_ADOPTION.md#observe-a-windows-audio-endpoint)

## 3つのOSで受入試験を比較するCI経路を追加

配布CIで各OSのインストール済みSDKとC ABIを使用し、6項目の結果を保存して照合する構成にした。Windowsでは公開済みSDK 1.0.0で6項目が合格し、44ファイルの整合性を確認した。OSとソースの不一致、試験の未実施、PCMの変化、ライブラリの取り違えを比較時に拒否することを単体試験で確認した。LinuxとmacOSのCIは未実行。

[OS間での比較手順](SDK_ADOPTION.md#compare-portable-captures-across-operating-systems)

## 参照受入試験の結果と成果物をまとめて保存

既存の能力照会、Portable DSP、Tools、MIDI、OSTFPの試験を一つの入口にまとめた。各試験の合格・失敗・未実施と、実行環境・ログ・成果物のハッシュを記録する。保存ファイルの改変、欠落、追加を再照合で検出できることを確認した。

[参照受入試験の検証表](SDK_ADOPTION.md#run-and-share-the-reference-acceptance-matrix)

## Bank／Programを受信側の音色に割り当て

同じOSTFPで受信側の割り当て表を変え、Bus・チャンネル・Bank・Programが一致する場合だけ別プロセスで音色を復元した。割り当て不足・重複、音源や状態の不足、状態の変更、スコア側の指定不足など9件は診断付きで拒否し、スコアと状態のOSTFPを保持した。開発版と公開済みSDK 1.0.0のPython・JavaScriptで確認した。

[音色割り当ての再現手順](SDK_ADOPTION.md#resolve-a-midi-patch-in-the-receiving-host)

## OSTFPから音源の保存状態を復元

Windows x64のCLAP参照ホストで音源の状態を保存し、OSTFPから別プロセスに読み戻した。48 kHzで試験音の左右64サンプルを照合し、再保存した状態が元と一致した。未導入・ID不一致・状態版非対応は元のOSTFPを保持し、改変された素材は読込時に拒否した。開発版と公開済みSDK 1.0.0のPython・JavaScriptで確認した。

[音源状態の引き継ぎ手順](SDK_ADOPTION.md#transfer-instrument-state-between-hosts)

## 反復とテンポ変更をまたぐDSPシークを照合

Windows x64の48 kHz・96 kHzで、連続出力と途中まで再生し直した場合の出力がバイト単位で一致した。同じ位置で履歴をリセットした場合は、遅延とゲインの状態が初期化されることを確認した。遅延を揃えたバイパスと末尾の残響も照合した。公開済みSDK 1.0.0と以前のABI 1ライブラリでもそれぞれ再現した。実ホストでのコールバック性能は未検証。

[DSPシークの再現手順](SDK_ADOPTION.md#seek-latency-matched-bypass-and-tail)

ゲインと固定遅延を組み合わせたC++ヒープ試験も通過した。バイパス切替、末尾の処理、コールバック外でリセットした直後の処理で、C++のメモリー確保と解放は観測されなかった。

別途、CLAPサイドチェーン参照ホストを48 kHzで計測した。64フレームではCLAPが20,000回中4回ブロック周期を超え、1024フレームでは超過がなかった。両サイズで直接DSPとPCMが一致した。

## CLAP参照音源で同音ノートの途中停止を検証

OSTFのノートをCLAPノートIDに割り当て、同じ音高の別ノートが発音中でも対象だけを停止できることを確認した。Windows x64の参照ホストで独立に計算したPCMと照合し、分割サイズを変えても同じ出力を確認した。

[CLAPノートの再現手順](SDK_ADOPTION.md#clap-note-identity-and-scoped-cancellation)

## MPEの独立した発音とチャンネル再利用を照合

同じA4を重ね、指定ノートの圧力、個別の消音、チャンネル再利用時の初期化を確認した。確保できるチャンネルの不足や旧Upper Zoneなど6種類の入力を拒否した。開発版と公開済みSDK 1.0.0のPython・JavaScriptで再現した。

[MPEの再現手順](SDK_ADOPTION.md#mpe-note-identity-and-channel-reuse)

## Visit入口の音色選択をMIDI 1.0とMIDI 2.0で照合

入口のBank SelectとProgram Changeを6ケースで比較した。PythonとJavaScriptは開発版と公開済みSDK 1.0.0で一致した。ホストの対応経路が確定した場合はMIDI 1.0のメッセージ列またはMIDI 2.0のUMPを生成し、不足・同順序・経路未解決の場合は生成を保留した。

[Visit入口の再現手順](SDK_ADOPTION.md#bank-and-program-at-a-visit-entry)

## OSTFP事前判定から代替WAVの書き出しまで検証

信頼済みの引き継ぎ報告書と要求範囲を使い、元の代替WAVをそのまま出力した。依存関係の変更、ハッシュ不一致、不完全な報告書を拒否した。同じ出力先への同時実行では1件だけが成功し、OSTFPと既存の出力は保持された。

[代替WAVの書き出し手順](SDK_ADOPTION.md#export-the-checked-retained-wav)

## OSTFPの読み取りと原本保持を個別に判定

開発版のPythonとTypeScriptに事前判定APIを追加した。正常なOSTFPとWAVのハッシュが不一致のOSTFPで、両言語の判定結果が一致した。プレビュー、オフラインレンダー、リアルタイム実行には個別の追加検証が必要。

[事前判定の契約と実行例](SDK_ADOPTION.md#ostfp-opening-preflight)

## OSTFP引き継ぎで保存済み設定と代替音声を照合

Windows x64で開発版と公開済みSDK 1.0.0のPython・JavaScriptを照合した。例示プラグインが利用できない場合の設定保持、外部プリセットの未解決とハッシュ照合、48,000フレームの代替音声を確認した。入力、グラフ、設定、要求範囲の差異でPCMのデコード前に拒否した。

メンバーのSHA-256が一致しない場合、版に対応するバリデーターはエラーコードとメンバーパスを返します。バイト列の整合性エラーにはJSON Pointerがありません。

[OSTFP引き継ぎの再現手順](SDK_ADOPTION.md#ostfp-handoff-with-retained-audio)

## 同じ音高のノートを個別に制御する受入試験を追加

公開済みSDK 1.0.0と開発ツリーのPython・JavaScriptで、OSTFP再読込後のノートID、圧力イベントの対象、音声フレームを照合した。Windows x64のC ABI 1で、個別の制御、消音、リセットとブロック分割を確認した。固定MIDI 1.0チャンネルで保持できない情報をIDとTick付きで報告する。

[同音ノートの再現手順](SDK_ADOPTION.md#stacked-note-instrument-acceptance)

## Portable DSPの受入試験をC ABIに拡張

Windows x64で新規ビルドと既存のC ABI 1 DLLを使い、ゲイン・遅延・バイクワッド・サイドチェインの出力を44.1 kHzと48 kHzで照合した。ブロック分割、リセット、不正入力の拒否を確認した。事前確保済み処理のメモリー確保試験は別に通過した。独立した実ホストでの連続処理、コールバック時間、I/Oは未検証。

CLAP参照ホストでは別プロセスで再読込した4,500フレームと保存設定、経路を確認した。コールバック計測ではブロック周期を超えた呼び出しがあった。

[C ABIの再現手順](SDK_ADOPTION.md#native-processor-acceptance)

## 第三者向けのSDK受入試験を整備

能力照会とDSP素材をJavaScriptとPythonで照合した。限定Offer、不一致の拒否、ゲイン・遅延・フィルターの出力を確認した。Toolsは2ホストの62組と発見・起動の18件をWindowsで採取し、保存した証拠を別工程で再検証した。

[第三者向けの導入と受入試験](SDK_ADOPTION.md)

## 空のクリップにノートを保存する公開Core APIを追加

開発版SDKのTypeScript／JavaScriptとPythonに、確認済みのスコアからノートの保存候補を作るAPIを追加した。対象クリップと原本のSHA-256を確認し、ノート配列だけを編集する。WAVの実行例を切り替え、Windowsで18試験が通過した。

[WAVから保存候補を作る実行例](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

## 音声フレームをSource Tickに変換するCore APIを追加

TypeScript／JavaScriptとPythonに、開始Tickとサンプルレートを指定して音声フレームをSource Tickの既約分数に変換するAPIを追加した。WAVのノート候補を扱う参照例はこの公開APIを使う。

[音声フレームとスコアを合わせる実行例](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

## WAVからCoreへの保存候補をJavaScriptとPythonで照合

公開済みSDK 1.0.0を両言語で隔離導入し、位置合わせと保存候補の14試験をWindowsで実施した。小数テンポを含む分数結果が一致し、互いのプレビューを使ったCoreの保存候補もバイト単位で一致した。

[JavaScriptで保存候補を作る例](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-javascript)

## 単音WAVからCoreスコアの保存候補を作成

確認済みのグリッド位置を使い、空のメロディークリップのノート配列だけを編集した。公開済みPython SDK 1.0.0で位置合わせと保存候補の11試験を通過し、同梱WAVから作ったCoreは検証CLIで診断ゼロだった。

[Coreの保存候補を作る例](../sdk/portable-dsp/README.md#stage-wav-note-candidates-in-an-empty-clip)

## WAVのノート候補をテンポマップに合わせる

公開済みPython SDK 1.0.0を使い、WAVの開始位置を指定してノート候補の境界をSource Tickの分数に変換した。テンポ変更、グリッドへの丸めで長さがゼロになる候補、入力の保持を含め、Windowsで7試験が通過した。

[ノート候補をTickに合わせる例](../sdk/portable-dsp/README.md#align-wav-note-candidates-to-the-score)

## 単音WAVのピッチ推定を追加

Pythonの解析例で、PCM WAVの指定チャンネルから1区間または複数区間のピッチを推定し、音程を特定できなかった区間も元のフレーム位置とともにJSONに残す。隣接区間をノート候補にまとめ、無音で区切れることを含め、Windowsで6試験が通過した。同梱の持続音WAVは8区間で約440.02〜440.48 Hzを返した。

[WAVピッチ解析例](../sdk/portable-dsp/README.md#estimate-a-pitch-contour-from-a-pcm-wav)

## SDK 1.0.0を正式公開

同じコミットのWindows・Ubuntu・macOSで配布と最小ランタイムの9操作を検証した。Portable DSPのC ABIを照合し、公開したnpm、Python wheel、ソースZIP、検証報告、SHA-256一覧を再取得して一致を確認した。OSTF規格は6.0.0。

[公開照合記録](../../../releases/receipts/SDK-1.0.0.json) · [GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.0.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48756368171)

## SDK 1.0.0の正式公開候補を作成

Windowsの隔離環境でnpmとwheelの配布試験を通過した。公開済みSDK 0.15.0と比較し、安定化対象の既存APIに差分がなく、TypeScriptのOSTFP反復API 2件が追加されていることを確認した。正式公開には候補コミット自身の3環境の検証が必要。

[公開判定と配布手順](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

## OSTFPの反復APIをSDK 1.0の安定化候補に追加

公開SDK 0.15.0を基準に、TypeScriptのOSTFP反復API 2件を追加として照合した。Windowsでは最小ランタイムで9操作を再実行し、静的ルーティングと録音レビューの候補ZIPがPythonと一致した。

[安定化候補の対応表](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

## SDK 0.15.0を互換性検証の基準に採用

公開npmとwheelを受領記録のハッシュで照合した。単体Coreの反復取り込みを安定化候補に加え、９操作のTypeScript 16項目とPython 18項目に宣言や呼び出し形式の差分がないことを確認した。Windowsでは最小ランタイムでMusicXMLの変換を再実行し、Portable DSPのCクライアントを候補DLLと照合した。

[SDK 0.15.0公開照合記録](../../../releases/receipts/SDK-0.15.0.json)

## OSTFPの反復プレビューで録音のフレームを確認

TypeScriptとJavaScriptでネイティブPCM WAVEの区間をレビューできるようにした。共通例では、各Visitのソースフレーム、素材のSHA-256、候補ZIPがPythonと一致した。変更したレビューを拒否し、既存プランの再利用ではZIP原本を返すことを確認した。

[録音レビュー付きの取り込み例](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

## TypeScriptとJavaScriptでOSTFPにMusicXMLの反復を取り込む

静的なProductionルーティングを持つOSTFPの反復プレビューと保存候補が、隔離導入したnpmとPython wheelでバイト単位まで一致した。素材を保持し、古いアーカイブや小節対応、変更されたプレビューを拒否することを確認した。録音レビューは引き続きPythonで扱う。ホスト上のCIは未実行。

[OSTFPへの取り込み例](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

## SDK 0.15.0を正式公開

同じコミットのWindows・Ubuntu・macOSの配布検証を完了し、npm、Python wheel、ソースZIP、検証報告、SHA-256一覧を公開した。5点をGitHub Releasesから再取得し、公開前のバイト列と照合した。規格はOSTF 6.0.0。

[公開照合記録](../../../releases/receipts/SDK-0.15.0.json) · [GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.15.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48741472230)

## SDK 0.15.0の公開判定

SDK 0.15.0の対象は、単体CoreへのMusicXML有限反復の取り込みと、Portable DSPのWAV処理例です。規格はOSTF 6.0.0。SDK 0.14.0を基準に、候補コミットの配布物と動作をWindows・Ubuntu・macOSで照合します。

## TypeScriptとJavaScriptで単体CoreにMusicXMLの反復を取り込む

MusicXMLの有限反復を、小節対応で既存のCore 6.0.0の再生順に落とし込む。TypeScriptとJavaScriptのConversionにプレビューと保存候補のAPIを追加し、Pythonの既存例とプレビューおよび候補バイトが一致した。整理済みの安定化候補９操作の範囲は維持した。

[小節対応と使用例](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

## SDK 1.0に向けて配布物と最低ランタイムを照合

ローカルで作成したSDK 0.14.0のnpmとwheelをWindows上のNode.js 22.0.0・Python 3.11.0で再確認し、９操作が通過した。ソースZIPの検証にはSDK対応表・npmロックファイル・パッケージの版の照合を追加した。正式候補は候補自身のコミットと３環境で検証する。

[SDK 1.0候補の公開判定](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

## SDK 1.0の安定化候補を言語別の対応表に掲載

安定化候補９操作の入力条件とTypeScript／JavaScript・Pythonの公開APIを対応表に記載した。４言語版にある32件のAPIリンクと操作を機械可読の対応範囲と照合する。公開SDK 0.14.0で確認した内容と、1.0候補の配布物で再確認する条件を記載した。

[SDK 1.0の安定化候補一覧](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

## 安定API候補の差分を配布検証で確認

TypeScriptの公開宣言やPythonの呼び出し形式が変わった場合に、操作・公開名・変更前後のハッシュ・互換性の根拠を照合する。SDK 0.14.0の公開検証記録と開発中の比較レポートは差分なしで通過した。試験では未確認・重複・古い差分の記録を拒否した。

## SDK 0.14.0を互換性検証の基準に採用

公開SDK 0.14.0のnpm・wheelを受領記録と照合し、Windowsで再ビルドした配布物と比較した。安定化候補9項目のTypeScript宣言とPython呼び出し形式は一致した。公開ソースからビルドしたCクライアントも、作業中のABI 1ライブラリに差し替えて同じ結果になった。

[SDK 0.14.0の公開検証報告](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.14.0/SDK-0.14.0-verification.json)
