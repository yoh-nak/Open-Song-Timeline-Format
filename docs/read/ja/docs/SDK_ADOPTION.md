<a id="ostf-sdk-adoption-and-acceptance"></a>
# OSTF SDKの導入と受入試験

[![English](../../../images/nav/lang-en.svg)](../../en/docs/SDK_ADOPTION.md) [![日本語](../../../images/nav/lang-ja.svg)](SDK_ADOPTION.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/SDK_ADOPTION.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/SDK_ADOPTION.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../SDK_ADOPTION.md)



SDK 1.0.0とOSTF 6.0.0を基準とする開発資料です。選択範囲、画面、オーディオコールバック、出力機器はホストが管理します。DAW、楽譜アプリ、独立オーディオアプリ、プラグインに共通の契約です。 [SDK 1.0.0の正式公開](releases/SDK-1.0.0.md) · [SDK対応範囲の機械可読データ](../../../../sdk/SCOPE.json) · [開発者ガイド](../sdk/DEVELOPER_GUIDE.ja.md)

<a id="run-and-share-the-reference-acceptance-matrix"></a>
## 参照受入試験を実行して結果を共有する

ソースツリーでPython SDK環境とビルド済みのTypeScript SDKを使うか、インストール済みのPythonとnpmパッケージを指定します。能力選択、オフラインPCM、Toolsの発見と編集、MIDIの準備、OSTFPの引き継ぎを個別に記録します。ローカルのC ABIライブラリやCLAP参照バイナリーを指定すると、対応するネイティブ試験も実行します。

```sh
python examples/sdk/check-sdk-adoption.py artifacts/adoption
python examples/sdk/check-sdk-adoption.py artifacts/adoption-installed --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-sdk-adoption.py artifacts/adoption-native --native DSP_LIBRARY --sidechain --clap CLAP_HOST POLYPHONIC_MODULE --clap-notes NATIVE_NOTE_MODULE
python examples/sdk/check-sdk-adoption.py artifacts/adoption-native --verify
python examples/sdk/check-sdk-adoption.py artifacts/adoption-installed --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

出力先にはマトリクス、実行記録、受入素材が保存されます。結果の合否と省略、環境、SDK版、観測したネイティブABI、ファイルのハッシュを記録します。検証ではハッシュを再計算し、合格したOSTFP引き継ぎ試験を保存済みアーカイブ、プリセット、WAVから再判定します。保持レンダーの記録がある場合はDSPグラフを再レンダーし、紐付く音声、遅延、テンポ、素材オフセット、1 Tickの範囲超過の拒否も照合します。報告書に記録されたJavaScript SDK版を使います。第三者DAW、機器I/O、コールバック締切は別の証拠として記録します。

合格したOSTF Toolsの試験も、保存した編集提案、プロジェクト、Undo後の出力、発見時のトレースから再検証します。再検証したケースの集計を収録時の集計と照合します。記録にソースの識別情報があれば照合し、発見試験ではSDKパッケージのハッシュも確認します。再検証は証拠を読み取るだけで、DAW、Tool、参照ホストは起動しません。

[参照受入試験ランナー](../../../../examples/sdk/check-sdk-adoption.py)

<a id="render-saved-gain-steps-before-a-filter-and-delay"></a>
### 保存済みゲインをフィルターとディレイの手前で処理する

参照用OSTFPはProduction Sessionの正規化されたステップレーンをゲインパラメーターに紐付けます。処理順はゲイン、2タップの平均化バイクワッド、3フレームのディレイです。各変化点はSource Tick以降の最初の音声フレームに適用されます。同じフレームに複数の変化点が重なる場合は、後のTickの値を使います。レンダーの終了位置に等しい変化点は対象外です。

Tick 8にテンポ変更を置き、48 kHzと96 kHzを検証します。48 kHzではTick 1と2がフレーム1に、Tick 9と12がフレーム5に対応します。96 kHzではそれぞれ別々のフレームに対応します。C ABIで連続処理したステレオFloat32出力は、4通りのブロックサイズと末尾の4フレームを含め、独立に計算した期待値に一致します。ゲインをフィルターの後に移すとフレーム4で出力が変わり、検証器はその保存順を拒否します。

44.1 kHzではTick 8と9がともにフレーム4に対応します。そのフレームのゲインにはTick 9の値を使います。終端は正確にはフレーム25.725で、終端自体は含まないため、入力は26フレームです。その後にフィルターとディレイのテールが4フレーム続きます。C ABIの再検証では、有理数で求めた参照結果と全30フレームを照合します。従来の48 kHzと96 kHzだけの試験記録も再検証できます。

```sh
python examples/sdk/check-saved-gain-series.py DSP_LIBRARY --export EVIDENCE
python examples/sdk/check-saved-gain-series.py --verify EVIDENCE
```

C ABIライブラリを指定すると、ネイティブの適合試験にこの結果を記録します。資料にはOSTFP、入力、期待値、計測値のFloat32データが含まれます。再検証ではネイティブライブラリを読み込まずに保存済みレーンを変換し直し、保存された出力と照合します。測定対象は、合成したステレオ入力をチャンネルフェーダーの手前でオフライン処理する経路です。

<a id="replay-the-saved-gain-steps-in-a-clap-callback"></a>
### 保存済みゲインの変化点をCLAPコールバックで再生する

Basic Graph CLAP例のビルド時に有効にするオプションは `PORTABLE_DSP_CLAP_NOTE_TRACE=ON`。次に `dry.wav` をステレオトラックのフレーム0に配置し、Portable DSP Basic Graph Previewを挿入します。ホストの起動時には `OSTF_CLAP_PREPARED_GAIN_STEPS` の参照先を `gain-steps.txt`, `OSTF_CLAP_NOTE_TRACE_DIR` の参照先を既存の記録フォルダーに設定し、 `OSTF_CLAP_CALLBACK_TIMING=1` そして、 `OSTF_CLAP_CALLBACK_PCM=1`。48 kHzでフレーム0から2秒以上連続再生します。例は有効化時に上限付きの変化点一覧を読みます。コールバックはCLAPの秒位置からブロック内の相対フレームを求め、フィルターとディレイの前でゲインを更新します。

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --prepare INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --capture TRACE_JSON CALLBACK_PCM
```

Windows x64の2つのDAWで、フィルターとディレイの末尾を含む96,000フレームのステレオFloat32が一致しました。ブロックは144、480、1,024フレームでした。144フレームの試行では第2ブロック冒頭に変化点を適用しました。検証ツールはPCMと処理時間を別々に確認します。この試験は連続再生とブロック先頭の再生位置を対象とします。

シーク試験では別の入力を用意し、フレーム0から再生します。48 kHzで64,797フレームに達する前に、再生したまま64,800フレーム（1.35秒）へ移動します。フィルターとディレイの履歴が初期化され、移動先より前の最後の保存済みゲインが適用されます。Windows x64の2ホストで一致しました。一方はCLAPリセットを通知し、もう一方は再生位置だけを更新しました。

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --seek --prepare SEEK_INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --seek --capture TRACE_JSON CALLBACK_PCM
```

計測付きのCLAP例をWindowsの共有Debug CRTでビルドし、校正付き参照ホスト試験を実行します。各サンプルレートで前後へのシーク、明示的なリセット、512ブロックの連続処理の音声を厳密に比較します。共有CRTでは確保と解放、プロセスI/Oでは同期読み取りを行って計測器を校正します。コールバック中にどちらかのカウンターが増えた場合は失敗です。今回の計測範囲はWindows参照ホストです。実DAWでの確保とI/Oの計測、および保存済み変化点のループ動作は未検証です。

```sh
ctest --test-dir CLAP_BUILD -C Debug -R portable_dsp_clap_basic_graph_saved_gain -V
```

DAWの96 kHzオフライン試験では、そのレートの連続再生用入力を用意します。WAVをフレーム0に配置して同じCLAP例を挿入し、ディザー、ノーマライズ、追加テールを無効にして最初の2秒をステレオPCM24で書き出します。書き出したWAVとコールバックの記録を渡すと、それぞれを保存済みOSTFP由来の期待値と照合します。この比較は全サンプル値をPCM24で正確に表せる試験素材が対象です。

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --rate 96000 --prepare INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --rate 96000 --capture TRACE_JSON CALLBACK_PCM --rendered-wave EXPORT.wav
```

Windows x64のDAWで、96 kHzのステレオ192,000フレームが期待値に一致しました。実測のブロックは144と1,024フレームでした。オフライン計測では、144フレームの試行で公称処理周期を超えたコールバックが5回あり、PCMの一致とは別に記録しました。WASAPI共有モードは48 kHzで動作したため、96 kHzの音声機器での再生は未検証です。

同じ準備・採取コマンドに `--rate 44100` を付けると44.1 kHzの素材を検証できます。Windows x64のREAPER 7.86とTransit 0.7.6で、Float32コールバックとPCM24書き出しを復号した全88,200ステレオフレームが、各ホストで参照結果と一致しました。両ホストは同じCLAPバイナリを使いました。REAPERのブロックは144と1,024フレーム、Transitは通常1,024フレームで、境界に短いブロックもありました。144フレームの試験ではフレーム144のゲイン変更が次のブロックの先頭に当たりました。書き出しを1フレームずらすと、プロジェクトのフレーム143で差を検出しました。別のWindows Debug参照ホストでは、520回のコールバックで共有CRTの割り当てと解放、プロセスI/Oを観測しませんでした。確認範囲はDAWのオフライン書き出しと参照ホストの資源計測です。この保存済みスケジュールの44.1 kHz音声デバイス再生は未検証です。

Transitで別途行った44.1 kHzのリアルタイム試験では、CLAPの挿入点で同じ88,200 Float32フレームが一致しました。採取した441フレームのコールバック253回すべてが10 ms以内でした。この試験ではトラック出力を切り離しました。音声デバイスが動作中のプラグインコールバックを確認しており、デバイス出力の採取は別の検証です。

音声を出力経路に送って検証するときは、連続再生用素材を `--origin 22050` と44.1 kHzを指定して準備します。試験入力の前に0.5秒の無音が入ります。CLAPコールバックに加えて、WASAPIのプロセスと分離したエンドポイントを同時に採取します。両WASAPIストリームには動作中のエンドポイントのミックスレートを使います。採取記録は同じプロセスと同じ採取準備時刻を示す必要があります。デバイス検証器はパケットの時刻で二つの出力を照合し、コールバックは引き続きプロジェクトレートで参照結果と比較します。

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --rate 44100 --origin 22050 --prepare INPUT
python examples/sdk/check-saved-gain-device.py EVIDENCE CAPTURE ENDPOINT_CONTROL.json --rate 44100 --origin 22050
```

今回のWindows試験では、別に動かした参照ストリームが共有エンドポイントを48 kHz、クライアントを44.1 kHzと報告し、レート変換も確認しました。出力経路を有効にしたTransitのコールバックは、プロジェクトレートの全88,200フレームで一致しました。48 kHzのプロセス採取には95フレームの信号がありました。パケット時刻を照合した既定エンドポイントの採取には、同じ区間のPCMが無音で記録されていました。比較区間に欠落はなく、95フレームすべての差を報告しました。デバイス出力の一致は確認できず、無音の原因は未確定です。

既知の信号をエンドポイントで採取できるか確認するには、ミックスレートと同じステレオPCM16 WAVを再生して、両方のWASAPIストリームを採取します。検証器は各信号の立ち上がりをそろえて元のWAVと照合し、パケット時刻の連続性も別に確認します。Windowsの48 kHz対照試験では、どちらのループバックにも信号がありました。どちらも元のPCM全体とは一致せず、プロセス採取では不連続フラグが0件でも信号区間内のパケット時刻に欠落がありました。既定エンドポイントに信号が現れることは確認できましたが、デバイス出力の完全な一致は未検証です。

```sh
python examples/sdk/check-saved-gain-device.py --control CAPTURE CONTROL.wav
```

用途 `--control-stream process` あるいは `--control-stream endpoint` を付けると、単独で採取したストリームを検証できます。今回は同じ48 kHzの対照WAVを9つの別プロセスで再生し、毎回、採取準備の通知から1秒待ちました。プロセス単独採取の3回はすべて元のPCMとパケット時刻が一致しました。エンドポイント単独採取の3回はすべてPCMが異なりました。同時採取の3回では、プロセス側にもPCMの差があり、不連続フラグの報告が0件でもパケット時刻に欠落がありました。採取経路を評価するときは、これらの方式を分けて検証してください。

```sh
python examples/sdk/check-saved-gain-device.py --control PROCESS_ONLY CONTROL.wav --control-stream process
python examples/sdk/check-saved-gain-device.py --control ENDPOINT_ONLY CONTROL.wav --control-stream endpoint
```

用途 `--process-only` を指定すると、CLAPコールバックとプロセスループバックだけを採取した場合に検証できます。プロジェクトのレート、準備した入力の起点、別に採取したエンドポイントの対照記録を渡します。採取レートとプロジェクトのレートが異なる場合は、その差を報告してパケット時刻の連続性を調べます。サンプル単位の照合は同じレートの場合に行います。 `--callback-index 1` を指定すると、ホストが別のアクティベーションの後に保存したbasic-graph-1.jsonを検証に使えます。

Windows x64のTransit 0.7.6で、44.1 kHzのプロジェクトを44.1 kHzで2回採取しました。CLAPコールバックは参照結果と一致しましたが、プロセスPCMは信号の立ち上がり位置をそろえても異なりました。別の2回は48 kHzで採取し、有音区間のパケット時刻は連続していました。48 kHzの共有エンドポイント上でプロジェクトと採取を48 kHzに揃えると、2回ともCLAPとプロセスの有音区間29フレームすべてが参照結果と一致しました。この48 kHz構成でのプロセス単独経路を確認できました。デバイスのエンドポイントは別の検証です。

```sh
python examples/sdk/check-saved-gain-device.py EVIDENCE CAPTURE ENDPOINT_CONTROL.json --rate 48000 --origin 24000 --process-only --callback-index 1
```

追加 `--peer` を付けると、二つのプロセス単独採取を同じ参照結果に照らして検証し、有音区間のPCMを比較できます。別のコールバック番号が必要な場合は、比較先に個別に指定します。Windows x64で、同じCLAPバイナリと48 kHzのスケジュールを使うREAPER 7.86とTransit 0.7.6の結果が一致しました。実測したREAPERの144フレームと1,024フレームのブロックで、プロセスPCMの有音区間29フレームすべてがTransitとバイト単位で一致しました。両ホストのコールバックはプロジェクト全体の参照結果に一致し、有音区間のパケット時刻も連続していました。この試験の範囲はプロセスループバックです。デバイスのエンドポイントは別に計測します。

```sh
python examples/sdk/check-saved-gain-device.py EVIDENCE REAPER_CAPTURE ENDPOINT_CONTROL.json --rate 48000 --origin 24000 --process-only --peer TRANSIT_CAPTURE --peer-callback-index 1
```

用途 `--endpoint-only` を指定し、別途採取した48 kHzの共有エンドポイントのデータと対応するコールバックトレースを渡します。レポートに採取記録を残します。判定が `no-signal` 波形やパケットの位置を合わせるための信号の開始位置を検出できなかったことを示します。REAPERでの2回の試験ではコールバックの全PCMが一致し、エンドポイントで採取したサンプルは両方とも全てゼロでした。同じDAWでエフェクトを外して250 msの対照音を別に再生すると、一部を採取できました。ブロックが144フレームの場合はパケット時刻に欠落が、1,024フレームの場合は重複がありました。デバイス出力の波形の一致は未確認です。

```sh
python examples/sdk/check-saved-gain-device.py EVIDENCE REAPER_CAPTURE ENDPOINT_CONTROL.json --rate 48000 --origin 24000 --endpoint-only
```

ネイティブ採取では、音声セッション照会の最長時間を `longestSessionCheckQpcTicks`に記録します。この値を `packetClock.qpcFrequencyHz` で割ると秒になります。DAWを使わない3回の単独対照試験では、各試行の最長照会時間は46〜141 msで、いずれも波形または時刻の検証に通りませんでした。

音声セッションの照会を別スレッドに移すと、3回とも対照音を最後まで採取できました。デバイスのフレーム位置は連続しましたが、QPCによる時刻の対応には重複が残りました。REAPERでの2回の試験では同じ29有音フレームを採取し、パケットの欠落はありませんでした。対照音とREAPERの波形はともに参照振幅の約7.15%でした。検証ツールは推定した振幅倍率と残差を別々に記録し、同等性の判定には引き続きPCMの完全一致を要求します。採取前または採取中に別の再生セッションを検出すると、ツールはPCMを保存せずに終了しました。音声セッションの稼働状態は定期的に確認します。

再生音量の比較では、有音区間の前後で値が変わらなかった観測記録を使います。エンドポイントのdB値を線形倍率に直し、アプリ別音量を掛けて、採取PCMとサンプルごとに比較します。WAV対照試験3回とREAPER、Transitのいずれでも、エンドポイントは−22.918 dB、アプリ別音量は1.0で、ミュートはありませんでした。予測の最大絶対誤差は全試行で4×10⁻¹⁰未満でした。48 kHzの有音29フレームは両DAWのエンドポイント採取でバイト単位で一致しました。元のPCMと時刻の判定も保持します。

サンプルレートを変換する再生試験では、プロジェクトと同じレートのDSP参照結果からFloat32 WAVを作ります。別のDAWプロセスでエフェクトを外し、同じ出力経路にそのWAVをプロジェクトのレートで再生します。両方ともエンドポイントのミックスレートで採取します。採取ツールはホストを開いたまま、指定時間で記録を終えられます。検証ツールは対照WAVにプロジェクトの参照PCM全体が含まれることを確認し、共通のレートで採取した2つの波形を比較します。

```sh
python examples/sdk/check-saved-gain-rate-control.py prepare EVIDENCE CONTROL.wav --rate 44100 --origin 22050
portable_dsp_c_wasapi --capture-isolated-endpoint PID endpoint.f32le 48000 --duration-ms 4200 > endpoint.json
python examples/sdk/check-saved-gain-rate-control.py verify EVIDENCE CONTROL.wav ACTIVE_CAPTURE CONTROL_CAPTURE ENDPOINT_CONTROL.json --rate 44100 --origin 22050
```

Windows x64のTransit 0.7.6では、44.1 kHzのコールバックがプロジェクト全88,200フレームで参照と一致しました。48 kHzの採取2回では、有音95フレームをパケットの欠落なく取得しました。最大絶対差は4.66×10⁻¹⁰でした。44.1 kHzの参照PCMと48 kHzのエンドポイントPCMの直接比較は拒否しました。

独立したWASAPI参照ホストでも44.1 kHzで同じCLAP試験素材を処理し、照合済みの出力を48 kHz共有エンドポイントに送れます。ネイティブ用の素材を生成し、前述のゲインステップとコールバック記録の環境変数を設定します。各試行で新しい開始ファイル名を指定し、先にプロセスIDを指定して採取を始めてから、そのファイルを作成します。対照試験では用意した参照PCMを直接再生します。両方の採取を同じ検証コマンドで照合し、WAVの代わりに対照用の生PCMを渡して生PCM入力を指定します。

```sh
python examples/sdk/check-saved-gain-rate-control.py prepare-native EVIDENCE PREPARED --rate 44100 --origin 22050
portable_dsp_c_wasapi --clap-graph MODULE --sample-rate 44100 --saved-graph-pcm PREPARED/input.f32le PREPARED/expected.f32le ACTIVE_START_FILE --blocks 480
portable_dsp_c_wasapi --sample-rate 44100 --play-reference-pcm PREPARED/control.f32le CONTROL_START_FILE --blocks 480
python examples/sdk/check-saved-gain-rate-control.py verify EVIDENCE PREPARED/control.f32le ACTIVE_CAPTURE CONTROL_CAPTURE ENDPOINT_CONTROL.json --rate 44100 --origin 22050 --control-raw
```

参照ホストのコールバックは同じ88,200フレームで一致しました。48 kHz出力と直接再生した対照PCMはともに有音40フレームで、最大絶対差は9.32×10⁻¹⁰でした。Transitの対照試験とは出力区間の長さが異なったため、再生経路ごとに一致を判定します。

<a id="retain-rate-conversion-routes-in-the-adoption-matrix"></a>
#### レート変換経路を受入マトリクスに保存する

束のルートにエンドポイントの計測結果とバージョン1の経路マニフェストを置きます。プロジェクトのサンプルレートと開始フレームは束に1回記録します。各経路にはホストの種類、バージョン、OS、アーキテクチャ、ホストとCLAPモジュールの識別情報、コールバックの番号、対照素材の形式を記録します。エフェクトを通した採取と対照のエンドポイント記録およびPCMは、経路内の別々のディレクトリーに置きます。コールバックの記録とPCMはエフェクトを通した採取に、対照素材は経路のルートに置きます。参照ホストでは両方のネイティブ記録も保持します。

```text
ROUTE_BUNDLE/
  endpoint-probe.json
  routes.json                         # version, projectRateHz, origin, routes
  ROUTE_ID/                           # id, host, hostVersion, hostKind,
                                      # os, architecture, hostBinary, moduleBinary,
                                      # callbackIndex, controlFormat
    control.wav                       # use control.f32le for raw
    active/
      basic-graph-0.json
      basic-graph-0.f32
      endpoint.json
      endpoint.f32le
    control/
      endpoint.json
      endpoint.f32le
```

ホストの種類には `daw` あるいは `reference-host`、対照素材の形式には `wave` あるいは `raw`を指定し、各バイナリの識別情報にはSHA-256とバイト数を記録します。参照ホストの場合は `native.json` をエフェクトを通した採取と対照の両ディレクトリーに追加します。受入マトリクスの検証では、記録したSDK、ネイティブABI、ゲインの参照結果と各経路を照合します。ホストを起動せずに、経路ごとの波形とパケットの検証を再実行します。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --saved-gain-rate-control-evidence ROUTE_BUNDLE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

OS間の比較でも、保存したレート変換の対照データを再検証します。結果は採取データを保存したマトリクスごとに、記録されたホストのOSと検証結果を併記します。共通の検証項目として一覧に載るには、各OSで結果が一致する必要があります。

ループ試験では `OSTF_CLAP_LOOP_TRACE=1` を設定し、プロジェクトのフレーム0から次の範囲を再生します `[0, 46080)` を48 kHzで少なくとも2回折り返します。検証ツールは各コールバックの再生位置と、各折り返しがブロックの先頭にあることを確認し、ゲインを復元してフィルターとディレイの履歴を初期化した期待値と照合します。Windows x64の2つのDAWで144、480、1,024フレームのブロックが期待波形に一致しました。折り返しでCLAPリセットを通知したホストはありませんでした。ブロック途中の折り返しはこの試験の対象外です。

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --loop --prepare LOOP_INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --loop --capture TRACE_JSON CALLBACK_PCM
```

通常のコールバック長と異なるループを調べるには、 `--loop-end` で終端フレームを指定し、 `--clock-only` を指定して各折り返しの通知を調べます。記録にはCLAPのブロック先頭フラグと秒単位の範囲、ブロック内のトランスポートイベントが含まれます。レポートは折り返しごとに時刻の根拠を示します。 `--clock-only` を外すと、すべての折り返しがブロック先頭で通知された場合にPCMを照合できます。

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --loop --loop-end 24144 --clock-only --capture TRACE_JSON CALLBACK_PCM
```

48 kHzの24,144フレームのループで、Windows x64の2つのDAWが折り返し位置でコールバックを分割し、PCMが期待値と一致しました。一方は秒単位のループ範囲も通知し、もう一方は次のコールバックの先頭で折り返した再生位置を通知しました。両方の記録でブロック内イベントは不要でした。

ゲインの参照例はブロック内の明示的なCLAPトランスポートイベントを受け付けます。音声を書き出す前にイベント一覧全体を検証し、イベントの位置で処理を分割します。再生位置が飛ぶと、保存済みゲインを復元してフィルターとディレイの履歴を消去します。位置が連続していれば履歴を引き継ぎます。ブロック外の位置通知は、サンプルやDSP状態を変える前に拒否します。

Windows参照ホストから、48 kHzと96 kHzで8フレームの途中に前後への位置ジャンプを送り、PCMの厳密な一致と校正済みのメモリー確保・I/Oカウンターを確認しました。2つの独立DAWでも、ホストが分割したコールバックの波形が一致しました。ブロック途中の折り返しをPCM検証するには、明示的なトランスポートイベントが必要です。レポートでは秒単位のループ範囲も別に確認できます。

<a id="retain-independent-daw-captures-in-the-adoption-matrix"></a>
### 独立したDAWの記録を受入マトリクスに保存する

下記の構成で記録を配置します。マニフェストには記録IDごとに1件、合計2〜8件を記載します。PCMファイルはトレースに記録された名前を使います。オフライン書き出しを含める場合はPCM24のWAVをexport.wavに保存します。

```text
CAPTURES/
  captures.json
  CAPTURE_ID/
    dry.wav
    trace.json
    basic-graph-0.f32
    export.wav
```

各記録は次の形式を使い、例のラベル、ダイジェスト、長さを実測値に置き換えます。元のパッケージのダイジェストは試験素材の準備コマンドから取得します。ライブはcontinuous、seek、loopに対応し、オフライン書き出しはcontinuousを指定します。loopの終端フレームは範囲に含めず、その他のモードではnullを指定します。

```json
{
  "version": 1,
  "captures": [
    {
      "id": "example-host-loop",
      "host": "Example host",
      "hostVersion": "1.0",
      "os": "Windows",
      "architecture": "AMD64",
      "hostBinary": {"sha256": "HOST_SHA256", "byteLength": 1},
      "moduleBinary": {"sha256": "CLAP_SHA256", "byteLength": 1},
      "project": {"sha256": "PROJECT_SHA256", "byteLength": 1},
      "sourceOstfpSha256": "OSTFP_SHA256",
      "execution": "live-callback",
      "mode": "loop",
      "sampleRateHz": 48000,
      "loopEnd": 24144
    }
  ]
}
```

少なくとも2つの異なるホストバイナリについて、モード、サンプルレート、ループ設定、CLAPバイナリが一致する記録を用意します。再検証は入力WAV、コールバックの再生位置、PCMを保存済みOSTFPから得た期待値と照合します。マトリクスは、その期待値をSDKとC ABIの版および計算に使ったライブラリのダイジェストに結び付けます。ホスト、モジュール、プロジェクトのダイジェストは計測時の識別情報です。処理時間はPCMの一致と個別に扱います。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --saved-gain-callback-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="check-the-published-sdk-10-ostfp-reader"></a>
### 公開済みSDK 1.0のOSTFPリーダーを確認する

公開済み1.0.0のPythonパッケージとnpmパッケージを指定し、公開版の読み込み契約を選びます。5.4からの移行、原本の完全保持、代替音声、任意プリセットのダイジェスト、必須の外部プリセットが欠落した場合の拒否を確認します。適合試験は読み込み契約を記録し、公開済みJavaScript SDKで拒否を再検証します。開発版では、構造化された事前診断、許可した素材での再読込、外部音声の配置を別に検証します。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --released-handoff-contract --omit-tools
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

<a id="replay-from-an-edition-source-zip"></a>
### エディションのソースZIPから再現する

エディションのソースZIPを展開し、ハッシュを照合してから、展開先でベースラインを準備します。ZIPの索引からこの手順を開けます。配布ジョブはアーカイブ検証時に `--require-adoption` を指定して、再実行スクリプト、参照ホスト、試験素材、期待するPCMと診断も確認します。同じSDKビルドのPythonとnpmの配布物を使って、上のインストール済みパッケージ用コマンドを実行し、結果を再検証します。Ubuntuの配布ジョブは展開先から両ホストの保存、Undo、再読込までを実行します。ネイティブと実機の試験は別のジョブまたは記録にあります。

渡す `--edition-source ZIP RECEIPT` と `--distribution` を受入試験の実行時と再検証時に指定します。試験前に、展開したファイルをZIPと照合し、ZIPと配布記録のハッシュを受入マトリクスに保存します。集約ジョブはソースZIPを検証したうえで、これらのハッシュ、npmアーカイブ、Python wheel、試験結果を照合します。

<a id="replay-the-retained-audio-opening-bundle"></a>
### 保存済み代替音声の開封試験を再現

`expected-retained-render-opening.json` を含むSDK 1.1.26以降のOSTFP受入試験ZIPを使います。ZIPのハッシュはリリースの `SHA256SUMS.txt` から取得します。このソースツリーから、インストール済みPython SDKで再現スクリプトを実行し、JavaScript SDKのエントリーポイントを指定します。Package Cの参照実行ファイルを `--native-consumer` で指定すると3つの読み取り実装を照合できます。

```sh
python examples/sdk/replay-retained-opening-acceptance.py OSTFP-ACCEPTANCE.zip --sha256 ZIP_SHA256 --javascript-sdk NPM_PACKAGE/dist/index.js
```

レポートは元のZIP、診断項目、照合済みのスコア概要を検証します。さらに一時的な再生チェックポイントでプリセットの欠落、不一致、復旧を再現し、再読込後とUndo後に同じWAVが得られることを確認します。受入試験ZIPと元のプロジェクトは読み取り専用です。

ネイティブ復元の事前判定APIを含む開発版をインストールした場合は `--check-native-restore` を加えます。参照ホストはレンダラー不在、一致、古いOSTFPを照合します。正しいプリセットを指定すると、再オープンとUndo後に同じ保存済みWAVを再現します。使用済みの保存先には `HANDOFF_OUTPUT_EXISTS` を返し、元のバイトを保持します。

<a id="compare-portable-captures-across-operating-systems"></a>
### OS間で移植可能な試験結果を比較する

配布ワークフローはLinux、macOS、Windowsでインストール済みSDKと各環境でビルドしたC ABIを使います。各収録を保存し、能力の判定、PCMの完全一致、MIDI、OSTFPの引き継ぎ、トランスポートを含む6群を比較します。収録ごとにOS、アーキテクチャー、ライブラリーの識別情報を記録します。同じSDKを使い、独立したJavaScriptとPythonのToolsホストで発見、プレビュー、適用、保存、Undo、再読込が通ることも確認します。CLAP、VST3、AUのネイティブ試験は別に記録します。

ソースのコミットIDと、OSごとの記録ディレクトリを指定します。比較時にファイルのハッシュを再確認し、SDKとABIの版、および記録された結果を照合します。結果の欠落や相違、別のライブラリを参照するネイティブ報告があれば拒否します。

CIの配布物を使う場合は、 `--distribution` に配布記録、npmアーカイブ、Python wheelが入ったディレクトリを指定します。両方のインストール先とソースのコミットも指定します。受入試験の実行時と再検証時に、インストールされたSDKファイルをアーカイブと照合します。集約CIは各実行環境の受入結果を、その環境のパッケージのハッシュと配布記録に対応付けます。

```sh
python examples/sdk/check-sdk-adoption.py comparison.json --source-commit COMMIT \
  --capture Linux LINUX_CAPTURE --capture Darwin MACOS_CAPTURE --capture Windows WINDOWS_CAPTURE
```

`handoffOpening` は同じアーカイブの識別情報を使い、プリセットの欠落・不一致・照合成功を記録します。`operations` はScript SDKの操作別の状態と理由を、`packageCRead` はPackage Cの読込判定を保持します。診断コード、対象ID、位置も保持します。Package Cが `edition-companion-validation-required` を返した場合は、同じバイト列、上限、照合済み素材をScript SDKで検証してから読込判定を更新します。

再現結果の `stateRestore` は、保存バイトの照合、受け側との一致、ホストによる適用、適用後の検証を分けます。ネイティブ状態の適用にはホストアダプターが必要です。適用後は、状態の読み戻しや対象信号の測定で検証します。検証済みの代替WAVは審査した試聴経路を裏付けます。編集やリアルタイム処理にはそれぞれ固有の確認条件があります。

<a id="check-native-restore-before-loading-a-plug-in"></a>
### プラグインを読み込む前に復元条件を確認する

Plugin APIの `assessOstfpNativeRestore` または `assess_ostfp_native_restore` に、照合済みのOSTFPとそのハッシュ、チャンネルID、デバイスID、受信ホストが確認したレンダラーを渡します。スキャンが完了して該当がなければ `renderer: null` を指定します。保存状態のハッシュとバイト長をデバイスに結び付け、拒否時は安定したコードとリクエスト上の位置を返します。

レンダラーが一致したときは `requires-check` と `apply-and-verify-native-state` を返します。保存時の版があり、受信側の版が不明または異なるときは `renderer-version-review-required` を返します。ホストはこの結果から復元を試みるか判断し、状態の再取得や試聴で結果を確認します。保存済み音声はレンダーと入力の対応を別途照合します。

```sh
python examples/sdk/check-native-restore-preflight.py
```

<a id="capability-and-diagnostic-contract"></a>
## 能力照会と診断の契約

ファイル形式と版、Implementation Profileの版、操作契約の改訂、読み込んだネイティブABIを個別に読みます。Core 6.0.0、OSTFP Manifest 2.0.0、Portable DSP 1.0.0または1.1.0、Toolsの提案改訂1、Portable DSP C ABI 1はそれぞれ別の版です。 [バージョンとプロファイル](../spec/6.0/CONFORMANCE_AND_VERSIONING.md) · [C ABI宣言](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

導入済みSDKへの照会では `describeCapabilities` あるいは `describe_capabilities` で導入済みSDKのImplementation Profileを取得します。次に `selectOffer` あるいは `select_offer` で読み取り、保持、編集、レンダーをそれぞれ要求します。操作ごとに文書の種類と版を指定します。範囲を限定したOfferは `unknown` を返すことがあり、操作固有の追加確認が必要です。ネイティブ処理を準備する前に、読み込んだC ABIと能力IDを個別に調べます。リアルタイムの適合には実際の処理とコールバック経路の証拠が必要です。

依存関係の診断では、targetId が依存先IDを、profilePointer が元のプロファイルJSONにある availability の位置を示します。依存先の配列を並べ替えても、既存の path は変わりません。例えば配列のインデックス1は /dependencies/1/availability と報告されます。

PythonとJavaScriptで同じ要求を再現します。読み取りだけならビューアーを選びます。読み取り・保持・編集をまとめて求めると、保持に対応するエディターを選びます。対象範囲を限定した48 kHzステレオのレンダーは追加確認が必要です。44.1 kHzモノラルを要求すると、 `limit-not-met` がサンプルレートとチャンネル数それぞれに返ります。再実行ではオファーID、診断コード、位置、プロファイルの元のバイト列を照合します。 [ワークフローの試験素材](../../../../examples/sdk/adoption-offer-workflows.json)

Offerの所見ごとに状態、コード、JSON Pointerを保持します。SDK例外では診断コード、メッセージ、取得できる場合はポインターを保持します。要求から分かる対象IDと入力位置を添えます。直列処理の数値失敗には取得できるフレーム、チャンネル、ノードが入ります。不明な位置やIDは推測で補いません。 [診断と変換結果](../sdk/API_REFERENCE.md)

グラフレンダラーは、指定グラフが見つからない場合、レートやチャンネル幅が一致しない場合、検出入力がない場合やポート名が異なる場合に、要求内の位置を返します。受入レポートではホストがグラフIDを付け、位置と原因はSDKの診断を使います。以前のSDKでは位置が空の場合があります。

準備済みのネイティブ経路の事前照会では、グラフの文書版とネイティブABIを別々に返します。検証済みの出力先の観測記録があれば、クライアントレート、出力ミックスのレート、共有モードの変換、実測ブロック幅も示します。ホストがレート維持を要求する場合は、測定された変換を実行前に拒否できます。観測記録がない場合や、古い記録に必要な情報がない場合は追加確認が必要です。レート維持が観測できても、実際に使うホストのコールバックは別途検証します。この要件は要求したリアルタイム経路に適用し、オフラインレンダーの判定には影響しません。

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay --library DSP_DLL --processor gain-filter-delay --client-rate 44100 --endpoint-probe WASAPI_EXE --endpoint-report OBSERVATION.json --require-rate-preserving-endpoint
```

拒否・中止と保存候補の成功を区別します。原本と既存出力を保持します。変換結果の保存前に、対応する損失・代替の報告を提示し、採用はホストが決めます。

<a id="ostfp-opening-preflight"></a>
## OSTFPを開く前の事前判定

用途 `preflightEditionOstfp` あるいは `preflight_edition_ostfp` でバージョン1の事前判定を取得します。範囲を限定した読み取り、原本バイトの保持、編集、保存済み音声の試聴、オフラインレンダー、リアルタイム実行を個別に示します。パッケージ、スコア、付随文書の各バージョンは、実行時のABIとは独立して報告します。

必須素材が欠けている場合や対応外の版でも、Manifestが宣言するパッケージ版とスコア版を declaredVersions で確認できます。OSTFP Manifestから版の組を取得できない場合はnullです。スクリプトAPIでは、対応範囲内の開封に成功すると検証済みの文書の版が documentVersions に入ります。

入力を取得できた場合は、読み取りを拒否しても正確なバイト識別情報を返します。呼び出し側はその原本バイトを保持します。読み取り可の判定は、バリデーターが検証した範囲に適用されます。編集、試聴、レンダーには操作ごとの確認が必要です。試聴の判定は保存済みの代替音声を対象とし、対応する依存関係とデコーダーを確認します。リアルタイム実行には、使用するABIとホスト経路の実証が必要です。

各所見にはコードと原因があり、判明している場合はメンバーパス、JSON Pointer、対象IDも含みます。コード、位置、IDは構造化データとして扱い、原因は表示用に使います。任意のプリセットが未解決でも、その状態を示したまま限定された読み取りを続けられます。

宣言された外部素材が不足している場合、OSTFPのマニフェストにある素材IDと、0から始まる配列位置を返します。必須素材が不足すると読み取りは拒否されますが、取り込んだアーカイブの識別情報は返ります。外部素材へのアクセスはホストが管理します。

ホストはOSTFP確認時に記録したSHA-256を、JavaScriptではexpectedArchiveSha256、Pythonではexpected_archive_sha256で渡せます。SDKはZIPを解析したり提供素材を調べたりする前に、取り込んだ原本のハッシュを照合します。差し替えがあれば実際の原本識別情報を保持し、/originalIdentity/sha256にSDK.STALE_ARTIFACTを返します。ホストが新しい原本を確認するまで、開封は拒否されます。

```javascript
const opening = await preflightEditionOstfp(source, limits, suppliedAssets, {
  expectedArchiveSha256: reviewed.sha256,
});
```

```python
opening = preflight_edition_ostfp(
    source, limits, external_assets=supplied_assets, expected_archive_sha256=reviewed["sha256"]
)
```

JavaScriptではincludeScoreOverview、Pythonではinclude_score_overview、参照ホストでは--score-overviewで、スコア概要を個別に要求できます。スコアのハッシュとCoreの対象範囲を検証すると、scoreOverviewにパス、版、曲名、PPQ、バイト列の識別情報が入ります。素材欠落でプロジェクト全体を読めなくてもreadScoreは利用可能になります。スコアが破損している場合は概要を返さず、オプションを省略した場合は従来の形式を返します。

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --score-overview
node examples/sdk/read-ostfp-preflight.mjs PROJECT.ostfp --score-overview
```

```json
{
  "code": "SDK.UNRESOLVED_RESOURCE",
  "targetId": "required-audio",
  "memberPath": "manifest.json",
  "pointer": "/externalAssets/1",
  "cause": "Required external asset was not supplied."
}
```

```sh
python examples/sdk/read-ostfp-preflight.py artifacts/handoff/handoff.ostfp
node examples/sdk/read-ostfp-preflight.mjs artifacts/handoff/handoff.ostfp
```

[TypeScriptの宣言](../sdk/reference/typescript/archive.md#preflighteditionostfp) · [Pythonの宣言](../sdk/reference/python/archive.md#preflight_edition_ostfp)

<a id="locate-incompatible-format-and-version-fields"></a>
### 互換性のない形式と版を特定する

現行版の読み込み処理が古いManifestを拒否すると、診断は次のメンバーと位置を示します。 `manifest.json` そして、 `/packageVersion`。Manifestのスコア記述子が必要なCore版と異なると、診断が示す位置は `/score/version` （Manifest内）です。記述子は一致していて、格納されたスコア自身の版が異なる場合は `/version` （スコアのメンバー内）です。形式が異なる場合は対応する形式フィールドを示します。従来のSDKでは位置が省かれることがあります。取得したアーカイブは、原本の保持や、明示的に選んだ移行に引き続き使えます。

```sh
python examples/sdk/read-ostfp-preflight.py examples/sdk/serial-delay.ostfp
node examples/sdk/read-ostfp-preflight.mjs examples/sdk/serial-delay.ostfp
```

補助文書の宣言が対応範囲外の場合は、Manifestの文書配列の位置と対象の文書IDを返します。格納された文書側の不一致は、そのメンバー内のプロファイル版やスコア参照の版など、該当するフィールドを示します。診断コードは従来のSDK.INVALID_MANIFESTです。読み込み時に保持できる未知の任意補助文書は、元のバイトのまま利用できます。

<a id="open-a-project-with-authorized-external-bytes"></a>
### 許可済みの外部素材でプロジェクトを開く

開発中のSDKでは、ホストがアクセスを許可したあと、Manifestの素材IDとバイト列の対応を渡せます。取得元はホストが管理し、SDKはManifestのSHA-256と照合します。外部素材には、ZIPのメンバー数と展開サイズと同じ上限値を別枠で適用します。両言語とも、アーカイブを検証する前に入力バイト列を固定します。

```ts
const assets = new Map([["required-audio", authorizedBytes]]);
const report = await preflightEditionOstfp(archive, limits, assets);
```

```python
assets = {"required-audio": authorized_bytes}
report = preflight_edition_ostfp(archive, limits, external_assets=assets)
```

エディションの検査と検証でも同じ入力を使えます。ハッシュが一致すれば素材が解決され、対応範囲内の読み取りに進みます。SDK 1.0と同じ呼び方ではマップを省略します。元のアーカイブと内部束縛はそのまま保持され、SDKはネットワークに接続しません。許可済みのバイト列はホストで管理し、レンダー対応は別途確認してください。

開封結果の verifiedExternalAssets には、ManifestのSHA-256と一致した外部素材が入ります。項目はManifestの順に並び、id、pointer、照合したバイト列の sha256 と byteLength を返します。許可した素材を渡した後にこの情報を照合し、対象操作の可否を再確認してください。欠落や不一致の素材は一覧に入りません。検証済み素材がない場合は項目自体が省略されます。

規格版パッケージでは、照合済みの素材のバイト列をToolsの編集範囲検査に渡します。原本の同一性と、パッケージや依存文書で必要なレビューが返ります。必須素材を解決すると検査を進められます。編集を要求または確定する前には、報告されたレビューが引き続き必要です。

```ts
const scope = await inspectOstfpToolsEditScope(archive, limits, { candidate: true, externalAssets: assets });
```

```python
scope = inspect_ostfp_tools_edit_scope(archive, limits, candidate=True, external_assets=assets)
```

独立したTools参照ホストには、読み込み時に確認したアーカイブのハッシュと、利用者が指定したローカル素材を渡せます。選択内容の記録と既存の出力先ディレクトリを用意し、どちらかのコマンドを実行します。

```sh
node examples/sdk/tools-editing/host.mjs SONG.ostfp SELECTION.json OUTPUT --project-sha256 HASH --external-asset required-preset=FILE
python examples/sdk/tools-editing/host.py --sqlite SONG.ostfp SELECTION.json OUTPUT --project-sha256 HASH --external-asset required-preset=FILE
```

素材の指定を省くと必須素材の欠落を再現できます。両ホストは `asset-recovery-required` を素材の欠落時や内容の不一致時に返します。素材を照合できると、 `opening.operations.read.status` は `ready` そして、 `dependency-review-required` が編集提案前の条件として残ります。いずれの場合も、両ホストはアーカイブのバイト列を保持し、Undo履歴と出力先は空のままです。

両参照ホストはToolに接続する前に、選択されたプロジェクトを最大1,000,001バイトまで読みます。1,000,000バイトの上限を超えた場合や読めない場合は /project に診断を返します。作業ファイル、既存のSQLiteチェックポイント、Undoの状態は保持されます。

Toolが提案を作成している間に選択されたプロジェクトが削除・変更された場合、両参照ホストはプレビューを書き出す前に /project/sha256 に SDK.STALE_ARTIFACT を返します。競合した状態は保持されます。

復旧と確認を経て保存したOSTFPを、もう一方の参照ホストの新しいプロセスで開きます。保存後のアーカイブのSHA-256を指定し、必須プリセットを渡して2回目の編集をプレビューします。両ホストは1回目の編集後の値を出発点とし、同じ2回目のアーカイブを書き出して、Undoで1回目の保存状態に戻します。編集前のSHA-256を指定すると開封後の編集は拒否されます。

保存した試験用OSTFPを別のnpm版SDKで照合するには、OSTF_TEST_INSTALLED_NPMにそのパッケージのディレクトリを指定して、下の読込専用チェックを実行します。復旧した試験用ファイルを開く場合は、ホストから渡す素材に対応したSDKを使い、プリセットのパスも指定します。アーカイブ、スコア、添付ファイルのSHA-256を比較します。

```sh
node examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs --verify-saved SAVED.ostfp
node examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs --verify-saved RECOVERED.ostfp PRESET.bin
```

別のDAWで確認するには、試験用のMIDIテイクと内容が分かるUndo履歴を1件用意します。編集を適用する前に、ホストから参照検査を呼び出します。編集が保留されるたびに、テイクのイベントのバイト列、プロジェクトの改訂、UndoとRedoの表示を確認します。既存のUndoとRedoを実行してDAW固有のプロジェクトを保存し、新しいプロセスで再読込してMIDIイベントをもう一度照合します。

Windows x64のDAWで、プリセットの欠落、不一致、照合成功後のレビュー待ち、古いアーカイブ、読み込めないファイルを確認しました。5ケースでプロジェクトの改訂とUndo・Redoの表示が保たれました。UndoとRedoは動作し、DAW固有のプロジェクトを再読込した後もMIDIイベントのバイト列が一致しました。検査にはPython参照ホストとのブリッジを使いました。素材復旧後に受理したToolの提案を適用する工程は別途検証します。

| Finding | Condition |
| --- | --- |
| `SDK.STALE_ARTIFACT` | 入力バイト列のハッシュがManifestと一致しません |
| `SDK.UNRESOLVED_RESOURCE` | 素材IDが未宣言か、Manifestにハッシュがありません |
| `SDK.RESOURCE_LIMIT` | 入力件数または合計バイト数が上限を超えています |

ホスト例は利用者が選んだときのアーカイブのSHA-256を、許可済みファイルを開く前に照合します。素材は上限付きで読み取り、エディションの事前確認を出力します。読込が拒否された場合の終了コードは1です。引き継ぎ試験では選択が一致する場合と別のアーカイブに変わった場合を確認します。OS間比較には記録済みの必須プリセットの報告も含めます。

```sh
node examples/sdk/check_host_external_asset.mjs edition SONG.ostfp SELECTED_ARCHIVE_SHA256 required-preset AUTHORIZED_FILE
node examples/sdk/check_host_external_asset.mjs edition SONG.ostfp SELECTED_ARCHIVE_SHA256 required-preset PRESET_FILE --asset required-audio WAV_FILE
```

許可されたファイルごとに別々の素材IDを指定します。editionモードでは複数の素材IDとファイルを指定でき、入力の合計上限は8 MiBです。重複IDは読み取り前に拒否し、ローカルファイルの読み込みに失敗した場合は対象IDを返します。引き継ぎ試験では、必須プリセットとともにWAVを正しく渡した場合、省略した場合、別のファイルを渡した場合を確認します。PythonとJavaScriptの診断を照合し、OSTFPと提供した2ファイルが維持されたことを確認します。

事前確認では、確認できた外部素材の阻害要因を一度に報告します。必須ファイルが2つとも欠落している場合は、プリセットと音声を個別に示します。ハッシュの不一致や未宣言のIDがある場合は、対象IDとManifest内の位置を同じ結果に返します。宣言済み素材はManifest順です。必須の確認に失敗すると読み込みとレンダーは拒否され、原本のバイトは保持できます。版別の読込と検証では、最初の拒否を返します。

共通の試験素材では、正しいファイルを両方渡すと同じアーカイブが開き、保存済みのWAVも保持されます。試聴では、保存済みのProduction文書で区間が重なる外部リージョンが報告されます。ホストは再生を提供する前に、要求区間と保存済みレンダーの依存関係を確認します。

C++プレビューの `preflightOstfpExternalAssets` は、アーカイブ内のメンバーを照合してから、外部素材の宣言と呼び出し元が渡したバイト列を確認します。原本の識別情報、欠落した任意素材のID、構造化された診断を返します。 `--cpp-reader` で、5ケースを同じレポートと照合できます。文書内の紐付けと再生の可否は別途確認します。

```sh
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --cpp-reader PATH_TO_CPP_READER
```

Rustプレビューも、非圧縮ZIPの試験素材で同じ照合に参加できます。サンプルをビルドし、実行ファイルを `--rust-reader`で指定します。2つのネイティブ読込サンプルは同じコマンドで実行できます。

```sh
cargo build --offline --manifest-path sdk/rust/Cargo.toml --example check_ostfp_external_assets
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --cpp-reader PATH_TO_CPP_READER --rust-reader PATH_TO_RUST_READER
```

CパッケージABIは、書き込み先同士が重なる場合や、上限、素材記述子、素材ID、素材バイト列を含む入力と重なる場合に拒否します。拒否時は出力に書き込みません。有効なアーカイブと素材を使い、Cサンプルの重複チェックを有効にして確認できます。

```sh
check_ostfp_package_c PROJECT.ostfp --check-overlap --external-assets ASSET_ID LOCAL_FILE
```

Cから宣言版と操作別の可否を調べるには、同じサンプルの開封検査を使います。必須素材を渡す前と後に実行し、アーカイブの識別情報、診断コード、対象、JSON Pointer、および次の操作の状態を比較します。 `preserve` そして、 `readScore`。エディション全体の読み取りと後続の操作には、引き続き個別の検査が必要です。既存のC素材照合コマンドも利用できます。

Package CではreadScoreが利用可能なときにscoreOverviewを返します。このプレビュー項目には照合済みスコアのパス、形式の版、曲名、PPQ、バイト列の識別情報が入ります。スコアの照合に失敗した場合、この項目は含まれません。

```sh
check_ostfp_package_c PROJECT.ostfp --opening --external-assets
check_ostfp_package_c PROJECT.ostfp --check-overlap --opening --external-assets ASSET_ID LOCAL_FILE
```

インストール済みのCサンプルを使ってPythonの照合を実行し、その報告をJavaScriptの再現コマンドに渡します。任意プリセットの欠落、不一致、照合成功について、3つのSDKで同じアーカイブの識別情報と診断項目を比較します。

ネイティブリーダーの受入試験では、確認済みの同じOSTFPで任意プリセットの4状態を照合します。未指定のときはスコア概要を保持し、エディションを読み込めます。同じサイズでハッシュが異なるファイルを指定すると、プリセットのSHA-256を示して読込を拒否します。正常な素材で復旧したあとに指定を撤回すると、最初の診断と操作可否に戻ります。

外部素材のSHA-256欄が所定の形式に合わないと、`SDK.INVALID_MANIFEST` に素材ID、`manifest.json`、`/externalAssets/<index>/sha256` が入ります。版の読込が止まっても、元のOSTFPと照合済みのスコア概要は保持できます。ファイルを渡した時にSHA-256が未記載なら `SDK.UNRESOLVED_RESOURCE`、有効なSHA-256とファイルの内容が一致しなければ `SDK.STALE_ARTIFACT` です。宣言を直したら、新しいアーカイブの識別情報を確認してから素材を渡し直します。

```sh
python examples/sdk/tools-editing/check_native_asset_edit_recovery.py PATH_TO_C_READER --require-opening --retained-handoff artifacts/handoff --handoff-report-sha256 HANDOFF_REPORT_SHA256 > opening.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --opening-report opening.json
```

ネイティブの復旧試験では、別のOSTFPに対して明示的に修復する手順も検証します。制作文書のハッシュを照合し、DSPの参照とManifest内のハッシュを更新して、許可済みのプリセットで修復済みコピーを開き直します。処理を拒否した原本と無関係な同梱ファイルはバイト単位で照合します。

修復済みアーカイブの再読込では、構造と参照の整合性を確認します。再現試験では試聴レシートの鮮度も確認します。古いDSPのレシートでは試聴を拒否し、出力を作成しません。変更後のDSPを明示的に確認したレシートがあれば、同じ保存済みWAVを書き出せます。

ZIP内の時刻を変更すると、アーカイブの識別情報は変わります。確認対象のファイルのバイト列は保持されるため、再照合を通過すれば同じレシートで保存済みWAVを書き出せます。

現行の配布マトリクスでは、各環境のPackage Cレシートに重複試験2件を求めます。1件は素材なし、もう1件は承認済みのプリセットと録音を使います。旧リーダーは従来の素材試験で再生できます。require-overlap-controls を指定する場合は、重複チェックを備えた呼び出し側が必要です。

Cのサンプルはパッケージ検査ライブラリを読み込み、同じ外部素材レポートを出力します。C++の読込サンプルとCパッケージABIのビルドオプションを両方有効にし、共通の引き継ぎ試験で `--c-reader`で指定します。3つのネイティブサンプルは同じコマンドで実行できます。

```sh
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --cpp-reader PATH_TO_CPP_READER --rust-reader PATH_TO_RUST_READER --c-reader PATH_TO_C_READER
```

[ローカル素材を使うホスト例](../../../../examples/sdk/check_host_external_asset.mjs)

<a id="reassess-the-same-ostfp-after-locating-required-files"></a>
#### 必須ファイルを見つけた後に同じOSTFPを再判定する

いずれかの参照ホストを素材指定なしで起動し、最初の操作判定を取得します。出力の `originalIdentity.sha256` を2番目のコマンドに指定します。許可されたローカルファイルはManifestの素材IDを付けて渡します。ファイルを開く前にプロジェクトのハッシュを照合します。

指定したファイルを読めない場合やホストの容量上限を超える場合、両方の参照コマンドは host-input-refused を返し、素材IDと入力位置を示します。assessmentWithoutSuppliedAssets には、ローカル素材を指定しない状態での原本の識別情報と操作別の判定が入ります。スコア概要を要求した場合は概要も入ります。ファイルを指定し直し、同じ原本のハッシュで再検査できます。

Package Cの参照コマンドも --opening を指定すると、同じ入力エラーと、素材を指定しない状態での開封診断を返します。原本のハッシュが変わっている場合は、指定された素材を開く前に拒否します。復旧を試す前に、その原本を改めて確認します。

新しいWindows x64向けPackage C参照ホストを含む受入試験パッケージでは、次のコマンドで、ローカル音声が見つからない場合、原本ハッシュが古い場合の拒否、必須素材2点を別フォルダで照合する手順を再現できます。原本とスコアの識別情報を照合し、操作ごとに追加検査が必要かを示します。

配布の検証では、ネイティブリーダーのジョブを集約し、3環境から同じローカル素材の復旧結果を得られたことを確認します。原本と両素材の識別情報を収録済みの試験素材の一覧と照合し、復旧前後の操作別の判定を比較します。

```sh
python -B examples/sdk/replay-adoption-bundle.py --live-package-c --require-package-c-local-recovery
```

```sh
node examples/sdk/read-ostfp-preflight.mjs artifacts/handoff/required-assets.ostfp
node examples/sdk/read-ostfp-preflight.mjs artifacts/handoff/required-assets.ostfp --expected-archive-sha256 ARCHIVE_SHA256 --asset required-preset=artifacts/handoff/external-preset.bin --asset required-audio=artifacts/handoff/external-audio.wav
python examples/sdk/read-ostfp-preflight.py artifacts/handoff/required-assets.ostfp
python examples/sdk/read-ostfp-preflight.py artifacts/handoff/required-assets.ostfp --expected-archive-sha256 ARCHIVE_SHA256 --asset required-preset=artifacts/handoff/external-preset.bin --asset required-audio=artifacts/handoff/external-audio.wav
```

両方のファイルを照合すると、 `operations.read` は `ready` になり、原本の同一性が保たれます。編集、保存済み音声の試聴、オフラインレンダー、リアルタイム処理にはそれぞれの検査が必要です。必須の素材指定を取り消すと読み込みは再び止まります。古い原本指定の場合は `SDK.STALE_ARTIFACT` を返してから終了し、素材を開きません。開けないファイルは指定されたIDと位置を返します。両ホストは原本を保持し、呼び出すたびに新しい判定を返します。

Manifestに宣言した同梱ファイルがZIP内にないときは、開封レポートから宣言の位置とIDを確認できます。スコアが欠けた場合は /score/path を指します。付随文書や素材が欠けた場合は宣言したパスの位置とそのIDが入ります。付随文書や素材が欠けていても、Cの開封プレビューで検証済みのスコア概要を確認できます。復旧のために元のアーカイブを保持してください。

ManifestにProductionの素材参照がなければ、Package Cの開封プレビューは保存済み音声を試聴できないと判定し、no-bound-retained-audio-candidate を返します。参照がある場合は、レンダー対象とデコーダーを引き続き確認します。

ManifestのJSONや版宣言に不備がある場合、Package Cの開封レポートは元のアーカイブの識別情報を返し、declaredVersions を null にしてプロジェクト操作を不可と判定します。版宣言の診断には該当するJSON Pointerが入ります。従来の素材検査用C APIは従来どおりエラーのステータスを返します。

ZIP自体が破損している場合、開封レポートは SDK.INVALID_PACKAGE_HEADER と、上限内で受け取った原本のSHA-256を返します。読込と後続操作を不可と判定するため、ホストはバイト列を保持して正常なアーカイブを再取得できます。

版宣言が読める場合、Package Cの開封レポートは未対応のパッケージ版と、対応するパッケージ版が要求するスコア版との不一致を区別します。診断位置はそれぞれ /packageVersion と /score/version です。移行を検討できるよう元の版の組み合わせも保持します。

参照先があるWAVリージョンは、通常の制作入力として使われることがあります。Portable DSPの代替レンダー宣言がない場合、Package Cは試聴できる保存済みレンダーがないと報告します。

保存済みレンダーを宣言する既知のPortable DSP文書にProductionのSHA-256がない場合、開封レポートはプロジェクトの読込と試聴を止めます。Package CはDSP文書と /productionSha256 を示します。原本の識別情報と照合済みスコア概要は取得できます。

両参照ホストは相手が最初に保存したアーカイブを開き直し、古いアーカイブのハッシュを拒否してから、確認した2回目の編集を適用します。配布CIは元のアーカイブ、2回の保存結果、Undo後の出力を保持します。比較では両方向の編集、プリセットと添付ファイル、Undo後のアーカイブの完全一致を確認します。

保存済みPortable DSPレンダーは、宣言した音声素材を参照するProductionのリージョンを使います。リージョンがない場合や別の素材を参照している場合、Package Cが代替レンダーのIDとregionIdsの位置を返します。個別に照合したスコアは引き続き読めます。

代替レンダーがProductionに未宣言の音源を指す場合、開封診断はaudioAssetIdの位置と代替レンダーIDを返す。照合済みスコアと原本アーカイブは引き続き取得できる。

Productionに宣言した音源には、その音源専用のManifestバインディングも必要になる。対応するバインディングがなければ、他の音源にバインディングがあっても、開封診断は代替レンダーを特定し、試聴を止める。

バインディング先の素材は音源として宣言されている必要がある。開封時には、代替レンダーが参照する機器、Portable DSPグラフ、Productionの入力チャンネルも確認する。参照先がなければ、該当項目を示す。照合済みスコアと原本アーカイブは引き続き取得できる。

代替レンダー内では、同じリージョンIDを複数回指定できない。範囲の開始Tickは0以上の整数で、長さは1 Tick以上、終了Tickは2^53 − 1以下とする。開封診断は、重複したregionIds要素または範囲外のcoverageを示す。

開封プレビューは、relationshipがunassessedでbasisがauthored-fixtureの試作範囲を扱う。近似や著者申告には別途確認が必要になる。リージョン一覧が空の代替レンダーは読み取れるが、保存済み音声の試聴候補にはならない。

このリージョン参照の不整合とProduction照合値の欠落について、PythonとJavaScriptの開封レポートはPackage Cと同じ診断を返します。診断にはDSP文書パス、JSON Pointer、対象IDが含まれます。ホストはプロジェクトの素材を開き直す前に具体的な原因を表示できます。

C参照ホストでは確認済みのSHA-256を `--expected-archive-sha256` に渡してから素材を指定する。同じ原本では従来の開封レポートが返る。ZIPコメントだけを変更した場合も `SDK.STALE_ARTIFACT` で、 `/originalIdentity/sha256` を返して、指定されたファイルの読込を止める。

```sh
check_ostfp_package_c artifacts/handoff/required-assets.ostfp --opening --expected-archive-sha256 ARCHIVE_SHA256 --external-assets required-preset artifacts/handoff/external-preset.bin required-audio artifacts/handoff/external-audio.wav
python examples/sdk/tools-editing/check_native_asset_edit_recovery.py PACKAGE_C_CONSUMER --require-opening --require-freshness --reference-node node
```

未対応のパッケージ版を開くと、3言語のSDKが manifest.json で指す位置は `/packageVersion`。パッケージ版が認識でき、スコアの宣言版と互換性がなければ、指す位置は `/score/version`。どちらも返すコードは `SDK.UNSUPPORTED_FORMAT`。宣言された版を診断に使え、ホストは原本を保全できます。

Manifestのハッシュと一致する埋め込みスコアでも、版や形式が適合しない場合があります。開封結果は SDK.UNSUPPORTED_FORMAT と、実際のメンバーパスおよび /version または /format を返します。Manifestの宣言版とアーカイブの識別情報を保持し、スコア概要は取得できません。

同一のOSTFPを使ってC、Python、JavaScriptの開封照合を比較します。プリセットの復旧、欠落、同じ長さでハッシュが異なる場合、アーカイブの差し替え、壊れたZIPについて、原本の識別情報、スコア概要、操作の可否、診断コード、対象ID、位置を確認します。復旧後、Package Cはエディション読込に付随文書の追加検証を求めます。PythonとJavaScriptは対応範囲のエディションを読込可能と報告します。

必須の2ファイルを指定すると、宣言されたダイジェストを照合します。Production文書の素材にローカルManifestの紐付けがなければ、Package Cの開封評価、Python、JavaScriptはいずれもProductionのメンバーパスと素材IDを伴う `unbound-resource` を返します。照合済みの外部素材の識別情報も結果に残ります。ホストはこの2つを使い、素材の利用許可と再リンクを別々に扱えます。Package Cで版全体を読めると判断するには、付随文書の検証も必要です。

ローカルの紐付けには、文書のパスと素材の種別が含まれます。Package Cの開封評価は、Coreの素材宣言と、現行パッケージ版で認識するPortable DSP・Musical Expressionの素材宣言も確認します。3文書に同じ素材IDがあり、DSPだけを紐付けた場合、DSPの診断だけが解消します。CoreとMusical Expressionには、それぞれの文書パスを伴う診断が残ります。

ローカルの紐付けがあっても、素材宣言とパッケージ内の素材が食い違うことがあります。検証対象の素材でダイジェスト、メディア形式、用途、バイト長のいずれかが一致しなければ、`manifest.json` の `/bindings/{index}` と文書側の素材IDを伴う `SDK.INVALID_MANIFEST` を返します。照合済みのスコア概要と原本の識別情報は参照できます。紐付けを直して再検査するまでは、版全体の読込、編集、試聴、レンダーを拒否します。

既知の文書の素材台帳では、素材種別が違う紐付けも拒否します。たとえばDSP文書にはDSP素材の紐付けが必要です。診断にManifestの行と素材IDを含めるため、ホストは誤った宣言と紐付け自体の欠落を区別できます。

素材宣言の欠落、文書の素材台帳の欠落、紐付けの重複は、該当するManifestの行にそれぞれ異なる理由を返します。照合済みスコアの概要は引き続き参照できます。編集やレンダーには、修正したパッケージの事前検査が必要です。

内容を解釈しない supplement と metadata の文書も、パッケージ内に保持できます。これらの内容はローカルの紐付けに使う標準の素材台帳にはなりません。開封診断は誤ったManifestの紐付けを特定し、原本と個別に照合したスコア概要を参照できるようにします。

保存済みレンダーの範囲には、対応範囲内の整数の開始Tickと正の整数の長さが必要です。Tickの項目が欠けているか文字列の場合、試聴は拒否されます。開封診断は代替音声の範囲を指し、原本と照合済みスコア概要を保持します。

試聴範囲のオブジェクト自体が欠落している場合やJSONの型が違う場合は、同じ代替音声IDと範囲のフィールドを示し、Manifestの不正として報告します。試聴は拒否されますが、照合済みのスコア概要は表示できます。

`renderAlternatives` の一覧や項目の型が不正な場合は、DSP文書のIDと `SDK.INVALID_MANIFEST` を返します。JSON Pointerには一覧そのものか、正常な項目の後にある場合も含めて該当項目の位置が入ります。

[受入試験のスクリプト](../../../../examples/sdk/test_package_c_reviewed_opening.py)

C・Python・JavaScriptの参照ホストでは、ローカル素材ファイルを開けないときやホストの読込上限に達したとき、素材IDと0から数えた入力位置を返す。ファイルを開く前に原本の識別情報を照合し、拒否時は原本を保持して開封判定の前に戻る。

固定したベースラインのサンプルから必須プリセットとWAVを生成します。JavaScriptの受入コマンドに信頼済みのPython実行ファイルを指定すると、両参照ホストを同じ期待結果と照合できます。古い原本指定とローカルファイルの欠落も確認します。

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/handoff
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --python-reader python
```

C開封レポートでは、同梱の音声や付随文書が変わって全体の読込を拒否しても、独立して検証したスコア概要を参照できる。受入試験ではスコアのハッシュが違う場合と、ハッシュは合うが構造が不正な場合も確認する。どちらも概要の読込を拒否する。

Production文書のチャンネルに不正な値があると、SDK.INVALID_MANIFESTがproduction.jsonの/channels/1など、対象項目の位置を返す。C・Python・JavaScriptの参照ホストは同じOSTFPでこの診断を照合する。Cホストでは独立に検証したスコア概要を引き続き読める。

```sh
python examples/sdk/tools-editing/check_native_asset_edit_recovery.py PACKAGE_C_CONSUMER --require-opening --retained-handoff artifacts/handoff --handoff-report-sha256 REPORT_SHA256
```

同じ素材を使い、JavaScript参照ホストでも必須プリセット付きのOSTFPを開き直し、照合済みの保存済みWAVを書き出せます。スコア、Production・DSP文書、入力音声、設定、プリセット、保存済みWAV、対象Tick区間をレビュー済みレシートと照合します。Python参照ホストの出力と比較し、新しい出力先に保存します。受入試験を再実行すると、一時ディレクトリでWAVを作り直して記録済みのハッシュを照合します。

```sh
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --python-reader python --export-required-preview artifacts/required-preset-peer.wav
```

<a id="place-an-authorized-external-wav-in-a-receiving-host"></a>
### 許可済み外部WAVを受け側のホストに配置

参照例は外部素材の宣言と、リージョンが指定するProduction素材を読み取ります。URI、用途、SHA-256の一致とWAVの形式を確認し、保存したSource Tickから配置区間を求めます。許可済みのWAV全体を読み込み、素材内の開始位置を設定して、ゲイン1のモノラル経路に配置します。この例では48 kHzで素材の17以上12017未満を曲の12000以上24000未満に配置します。フレーム0からクリップ後の無音までモノラルPCM16で書き出すと、検証コマンドが最初に異なる絶対フレームを返します。

```sh
python examples/sdk/place-external-ostfp-audio.py required-assets.ostfp ARCHIVE_SHA256 external-audio.wav external-preset.bin --render RECEIVING_HOST.wav
```

Windows x64のREAPER 7.86で、変換したネイティブプロジェクトを新しいプロセスで2回開き、復号したPCMの一致を確認しました。出力を1フレームずらすと拒否されました。この例ではOSTFP、WAV、プリセットを読み取り専用で扱います。プリセットのハッシュはWAVとは別に照合します。プラグインへのロードは別の受け側試験で確認します。

<a id="reopen-a-native-effect-with-the-external-wav"></a>
#### 外部WAVとネイティブエフェクトを再読込

下のコマンドで試験素材を生成します。参照例はモノラルクリップを中央に置いたステレオ経路で、試験用CLAP Gain Previewを1つ使います。許可済みプリセットは、OSTFPに束縛されたエフェクト状態と同一の場合に適用します。この照合はこの参照例の方針です。対照では取得済みプリセットのバイト列が保存済み状態と異なり、受け側がエフェクトを開く前に拒否します。

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/effect-handoff --with-preset-playback
python examples/sdk/place-external-ostfp-audio.py effect-half.ostfp ARCHIVE_SHA256 effect-audio.wav effect-half.bin --preset-playback --reopened-state EXPORTED_STATE.bin --render RECEIVING_HOST.wav
```

受け側のアプリでレポートの配置区間と素材区間を設定し、照合済みのバイト列を指定されたエフェクトに読み込ませ、プロジェクトを保存して開き直します。再読込したインスタンスが書き出した状態と、フレーム0から前後の無音を含めて48 kHzのモノラルPCM16で書き出した音声を渡します。ゲイン0.5と1.0は個別に照合します。Undoを確認するには0.5のエフェクトをバイパスして書き出し、バイパスをUndoして保存した後、0.5の検証を再実行します。

Windows x64のREAPER 7.86では、両ゲインで再読込後の状態とPCMが一致しました。バイパス時は等倍のPCMとなり、ホストのUndoで半分のゲインのPCMが戻りました。別の状態ファイルや半分のゲインの試験に渡した等倍レンダーは拒否しました。受け側には変換済みのプロジェクトを渡しています。プラグイン形式や状態バイト列の表現は受け側ごとの契約に従います。

<a id="verify-a-vst3-preset-container-and-its-component-state"></a>
#### VST3プリセットとコンポーネント状態を照合

VST3の試験素材は、外部プリセット全体のハッシュと、束縛されたコンポーネント状態のハッシュを個別に記録します。プリセットにはクラスIDと固定の2チャンクがあります。状態を適用する前にクラスIDと、コンポーネントとコントローラーのバイト列の一致を照合します。試験用エフェクトは検出入力に接続しないステレオのゲインです。モノラルWAVを左に振り、右を無音にします。保存したコンポーネントのバイト列とステレオPCM16を検証に渡します。

```sh
python examples/sdk/place-external-ostfp-audio.py effect-vst3-half.ostfp ARCHIVE_SHA256 effect-audio.wav effect-vst3-half.vstpreset --preset-playback --effect-format vst3 --reopened-state COMPONENT.bin --render RECEIVING_HOST.wav --render-stereo-left
```

Windows x64のTransit 0.7.6はWAV全体を含むDAWprojectを読み込み、素材内の開始位置を維持しました。接続処理はプリセット読み取り側が返した状態を使って保存済みネイティブプロジェクトを開きました。別プロセスでの再読込後も、両ゲインでコンポーネントのバイト列と左の24500サンプルが一致しました。右は無音でした。クラス違い、古いコンポーネント状態、右の信号を拒否しました。このパーサーは試験素材の固定チャンク構造を対象にしています。

<a id="capture-an-auv3-preset-with-externally-placed-audio"></a>
#### 外部WAVを配置してAUv3プリセットを収録

macOSの参照プローブは、試験用エフェクトの文書状態をバイナリプロパティリストとして取り出し、許可済みのWAVを入力できます。送信側はWAV全体とプリセットを保持します。受信側は両方のハッシュを照合し、新しいAUv3プロセスでプリセットを復元して、保存位置にリージョンを置いてレンダーします。プロパティリスト全体の値、GainとOther gainの読み戻し、前後の無音を含むモノラルFloat32の全24500サンプルを照合します。別インスタンスのパラメーターも確認します。

```sh
PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_au_external_preset.py EVIDENCE --probe AU_PROBE --baseline reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp
PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_au_external_preset.py EVIDENCE
```

最初のコマンドはmacOSで実収録します。2番目はプローブを実行せずに保管済みの証拠を照合します。Windowsでは模擬プローブを使い、1フレームずれと2番目のパラメーターの変更が拒否されることを確認しました。この経路の実収録は未実施です。

音声の確認では、参照ホストで必須のOSTFP素材としてハッシュを照合してから、独立したFluidSynthで合成SoundFontを読み込みます。両方の実行で同じMPE計画を使い、Float32 PCMのハッシュと、外部素材が欠けている場合や一致しない場合の診断を確認します。音源の読み込み方法はホストが選びます。この例はローカル素材のオフライン再生を検証します。

```sh
python examples/sdk/check-mpe-fluidsynth.py MPE_PLAN FLUIDSYNTH_LIBRARY OUTPUT_EXTERNAL --require-external-soundfont
python examples/sdk/check-mpe-fluidsynth.py MPE_PLAN FLUIDSYNTH_LIBRARY OUTPUT_CONTROL
```

ファイルの引き継ぎを確認するには、同じ準備済みMPE計画を独立プレーヤー例に渡します。SoundFontと標準MIDIファイルを渡してステレオWAVを書き出し、プレッシャーイベントを省いた場合と比較します。この試験では48 kHzの1フレームをMIDIの1 Tickとし、同じフレームのメッセージ順を維持します。発音・消音と対象チャンネルのプレッシャーを確認します。ファイル音声ドライバーではブロックサイズを指定して同じ試験を繰り返せます。報告にはドライバー方式、ブロックサイズ、計測PCMのハッシュが入ります。実機の処理期限とDAWの動作は別に測定します。

```sh
python examples/sdk/check-mpe-player.py MPE_PLAN FLUIDSYNTH_EXE OUTPUT_FAST
python examples/sdk/check-mpe-player.py MPE_PLAN FLUIDSYNTH_EXE OUTPUT_FILE_128 --file-driver-block 128
python examples/sdk/check-mpe-player.py MPE_PLAN FLUIDSYNTH_EXE OUTPUT_FILE_512 --file-driver-block 512
python examples/sdk/check-sdk-adoption.py OUTPUT_MATRIX --mpe-player FLUIDSYNTH_EXE
```

[独立プレーヤーの受入試験](../../../../examples/sdk/check-mpe-player.py)

Windowsでは、別プロセスで動作するプレーヤーのWASAPIストリームを48 kHzステレオFloat32として取得します。許可済みのSoundFontと、先頭に無音を入れた2つのMIDIデータを使い、プレーヤーのPIDに取得範囲を絞ります。時刻とパケットの連続性、発音間隔、両音の消音、対象チャンネルのプレッシャーによる減衰を確認します。既定の出力で短いテスト音を小音量で鳴らします。計測対象はWindowsのプロセスミックスです。物理出力での変換、DAWでの実行、コールバックの処理期限は別に検証します。

```sh
python examples/sdk/check-mpe-player-loopback.py MPE_PLAN FLUIDSYNTH_EXE WASAPI_PROBE OUTPUT_LOOPBACK
```

[WASAPI計測器のソース](../../../../sdk/portable-dsp/examples/c-api/wasapi.cpp) · [プロセス音声の取得例](../../../../examples/sdk/check-mpe-player-loopback.py)

<a id="combine-opening-diagnostics-with-a-native-runtime-inquiry"></a>
### OSTFPの事前診断とネイティブ実行環境の照会をまとめる

Pythonの参照コマンドは、OSTFPの事前診断とともに、信頼できるローカルC ABIライブラリーを調べます。指定した準備済み処理経路について、実際のABI番号と能力ID、欠けている関数を報告します。WASAPIの観測記録は、実行ファイルとライブラリーのバイト列、処理経路、クライアントレート、チャンネル数が一致する場合に受理します。この照会はインストール済みの処理経路を確認するものです。プロジェクト内のグラフとの結び付けや受け取り側ホストのリアルタイム適合は、個別に確認します。

```sh
python examples/sdk/read-ostfp-preflight.py SONG.ostfp --library DSP_DLL --processor mono-sidechain-compressor --client-rate 44100 --channels 2 --endpoint-probe WASAPI_PROBE --endpoint-report OBSERVATION.json
```

<a id="verify-runtime-refusal-with-compiled-controls"></a>
#### コンパイルした対照ライブラリでランタイムの拒否を確認

インストール済みライブラリを使うCのサンプルから、ロード可能な対照ライブラリを5つビルドできます。古いABI、新しいABI、能力宣言の欠落、関数エクスポートの欠落、能力IDの重複を検証します。照会では診断コード、プロセッサーID、ポインターを照合します。Windowsの参照試験では、同じOSTFPを各対照で開くと、選んだネイティブのリアルタイム経路だけが拒否されました。読み取りは成功し、オフラインレンダーの事前判定と元のアーカイブのハッシュは維持されました。既存のABI 1クライアントも、現行のWindowsライブラリに置き換えた前後で同じ出力を返しました。

```sh
cmake -S sdk/portable-dsp/examples/c-api -B inventory-build -DCMAKE_PREFIX_PATH=DSP_INSTALL_PREFIX -DPORTABLE_DSP_CHECK_RUNTIME_INVENTORY=ON
cmake --build inventory-build --config Release
ctest --test-dir inventory-build -C Release -R portable_dsp_runtime_inventory_controls -V
```

[Cランタイム照会の試験](../../../../sdk/portable-dsp/examples/c-api/check_runtime_inventory_controls.py)

<a id="match-the-selected-graph-to-the-prepared-path"></a>
#### 選択したグラフを準備済み処理経路と照合する

開発版の事前診断では、選択したグラフを2種類の準備済み参照経路と照合できます。レート、チャンネル幅、ノード、設定、リセット、ポート、接続を確認し、結び付けたDSP文書の識別情報を返します。グラフが一致しない場合は、選んだ経路をブロックし、観測記録を関連付けません。この照合の対象は処理構成です。宣言上のFloat64演算とネイティブコールバックで使うFloat32は区別され、受け取り側ホストのリアルタイム適合は別途検証します。

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/native-preflight --native-preflight-rate 44100
python examples/sdk/read-ostfp-preflight.py artifacts/native-preflight/native-preflight.ostfp --graph-id mono-sidechain-compressor --library DSP_DLL --processor mono-sidechain-compressor --client-rate 44100 --endpoint-probe WASAPI_PROBE --endpoint-report OBSERVATION.json
```

<a id="require-reference-callback-evidence-before-selecting-a-native-path"></a>
#### ネイティブ処理経路を選ぶ前に参照コールバックの観測を確認する

選択したグラフには任意の参照コールバック条件を指定できる。ネイティブライブラリのバイト、参照プロセッサー、サンプルレート、チャンネル構成を照合し、処理時間、校正済みヒープ監視、プロセスI/Oを同じ観測で確認する。結果は観測済み、証拠不足、観測された条件違反を区別する。時間超過、ヒープ活動、I/O活動にはそれぞれコード、対象プロセッサー、位置、理由が付く。I/Oカウンターは観測区間中のプロセス全体を対象とするため、増加を生じさせた呼び出しは特定できない。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_PROBE DSP_DLL OBSERVATION.json \
  --fixture gain-filter-delay --sample-rate 48000 --blocks 150 --observe-heap --observe-io
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay \
  --library DSP_DLL --processor gain-filter-delay --client-rate 48000 \
  --endpoint-probe WASAPI_PROBE --endpoint-report OBSERVATION.json --require-reference-callback
```

Windows x64のDebugビルドでゲイン・フィルター・ディレイとモノラルサイドチェイン付きコンプレッサーを各150処理窓測定した。両経路に、処理時間が周期内に収まり、ヒープとプロセスI/O活動が観測されなかった記録がある。別のゲイン経路の記録ではプロセスI/Oのカウンターが1増え、指定した参照条件が不合格になった。記録がない場合と別経路の記録では確認待ちになった。選択したプロジェクトのバイト列は保たれた。実ホストのコールバックは別途検証する。オフラインレンダーとプロジェクト読み込みは独立した判定を維持する。

<a id="attach-independent-playback-evidence-to-the-selected-graph"></a>
#### 独立ホストの再生記録を選択したグラフに関連付ける

固定ステレオのゲイン・フィルター・ディレイでは、ドライ、処理済み、再読込後のFloat32 WAVをそれぞれdry.wav、graph.wav、reopened.wavとする。保存したホストプロジェクトはproject.bin、インターリーブしたステレオのプロセス出力はlive.f32le、連続キャプチャの記録はcapture.jsonとして配置する。キャプチャ内でWAVの比較が始まるフレームを指定する。報告書は入力ファイル、ホスト実行ファイル、DSPモジュールのSHA-256を記録する。

```sh
python examples/sdk/check-basic-graph-host-playback.py CAPTURE/report.json HOST_EXE GRAPH_MODULE \
  --host-build "Recorded host version and platform" --start-frame CAPTURE_START --rate 48000
python examples/sdk/check-basic-graph-host-playback.py CAPTURE/report.json HOST_EXE GRAPH_MODULE --rate 48000 --verify
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay \
  --library DSP_DLL --processor gain-filter-delay --client-rate 48000 \
  --host-playback-report CAPTURE/report.json --host-executable HOST_EXE --host-module GRAPH_MODULE
```

ドライ出力と直前4フレームの履歴から期待される処理済み波形を求め、再読込後の波形を完全一致で、実再生の指定区間を許容誤差内で比較する。事前診断は構成が一致するグラフに観測を関連付ける。C ABI照会は独立した診断項目として残す。Windows x64の独立DAWでは48 kHzの96000ステレオフレームがすべて完全一致した。別のモジュールを指定した検証は拒否した。

キャプチャとホスト、プロジェクト、モジュールの対応は記録者が明示する。再検証はファイルの識別値と波形比較を確認する。対象はプロセス出力PCM。コールバックの期限、メモリー確保、ブロッキングI/O、実機出力は個別に検証する。

<a id="compare-live-clap-callbacks-in-independent-hosts"></a>
#### 独立したホストのCLAPコールバックを比較する

Basic Graphの例を次のオプションでビルドする `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON`。ホストのプロセスごとに `OSTF_CLAP_NOTE_TRACE_DIR` をそれぞれ別の空ディレクトリに設定し、 `OSTF_CLAP_CALLBACK_TIMING=1` そして、 `OSTF_CLAP_CALLBACK_PCM=1`。試験素材を再生し、プラグインを無効化すると、トレースとステレオのインターリーブFloat32 PCMを書き出す。挿入点のドライWAVを使う。後段のパン、ゲイン、ルーティングは適用前とする。通常の利用では記録オプションを無効にする。

```sh
python examples/sdk/check-basic-graph-callback.py DRY.wav TRACE.json PCM.f32 PROJECT HOST_EXE GRAPH_MODULE \
  --peer PEER_TRACE.json PEER_PCM.f32 PEER_PROJECT --peer-host PEER_EXE --require-within-period
portable_dsp_clap_host_test --basic-graph-process-check GRAPH_MODULE
```

検査は記録の完全性を確かめ、最初の非ゼロサンプルで共通の入力に合わせ、DSPのテールまで照合する。この方法でブロック境界をまたぐ信号を確認できる。絶対位置には別に計測したタイムラインマーカーを使う。ペアでは同一の入力とモジュール、整列後のPCMの完全一致、異なるブロックサイズを求める。 `--peer-host` を付けた場合はホストの実行ファイルも互いに異なる必要がある。時間の検査では、プラグインの各実測値をブロック周期と比較する。

試験素材のフレーム0に対応する収録フレームを `--start-frame` で指定する。比較側の収録には `--peer-start-frame`を使う。オフセットは処理後の波形とは独立に測る。レポートには、指定フレームと検出した立ち上がりのどちらを使ったかが記録される。

試験素材をプロジェクトのフレーム0に置き、 `--timeline --peer-timeline` で両ホストのCLAPトランスポートから開始フレームを求める。Q31の秒を最も近いサンプルフレームに丸め、素材全体が一つの連続したクロックの再生コールバックで覆われていることを確認する。区間の欠落、シーク、ループがある場合は位置照合を拒否する。位置はプラグインの挿入点で測る。

REAPER 7.86とTransit 0.7.6で、ホストが報告した再生位置にある48 kHzの96,000ステレオフレームが基準と一致した。Windows x64で144、1,024、480フレームのコールバックを検証した。プロジェクトのフレーム0から連続再生して収録した。

WindowsのDebug参照ホストで、すべてのトレースを有効にし、44.1と48 kHzそれぞれで144フレームの処理を512回連続実行した。準備用と連続処理の呼び出しをすべて記録した。計測した1,038回で、校正済みのカウンターに共有CRTのヒープ操作やプロセスI/Oの増加はなかった。

<a id="verify-a-forward-seek-with-and-without-a-host-reset"></a>
#### 前方シーク時のリセットとDSP履歴を検証する

生成したWAVをプロジェクトのフレーム0に置く。0から再生し、最初の信号が出ている間にフレーム64,800へ移動する。次の信号が始まるまで再生を続け、同じオプションでプラグインの出力とトランスポートを収録する。ホストがモノラル素材を両入力チャンネルに供給する場合は、 `--channels 1` で生成したモノラル版をプロジェクトに置き、ステレオ版を照合に使う。

```sh
python examples/sdk/prepare-basic-graph-seek-fixture.py SEEK.wav
python examples/sdk/check-basic-graph-callback.py SEEK.wav TRACE.json PCM.f32 PROJECT HOST_EXE GRAPH_MODULE \
  --seek --require-within-period
```

検査では、一度の前方シークの前後でホストのクロックをたどり、測定した波形を二つの基準と照合する。片方は4フレーム分のDSP履歴を保ち、もう片方は消去する。試験素材は、二つの基準の違いを測定できるものを使う。 `--require-seek-reset` は、シーク境界でのリセットが必要な場合に指定する。

Windows x64の48 kHzで、REAPER 7.86は144と1,024フレームの両方でシーク境界にリセットをかけた。Transit 0.7.6は480フレームで履歴を保持した。各収録は観測した挙動に対応する基準と完全一致した。リセットを必須にするとTransitの記録を拒否し、境界フレームを報告した。

<a id="verify-repeated-playback-over-a-loop-boundary"></a>
#### ループの折り返しを含む反復再生を検証する

同じWAVを使い、フレーム0から24,144の直前までをループに設定する。フレーム0から再生し、少なくとも1回折り返すまで続ける。実行時間とPCMの記録オプションに加えて `OSTF_CLAP_LOOP_TRACE=1`。トランスポートイベントとサンプル単位のオフセットが記録される。

```sh
python examples/sdk/check-basic-graph-callback.py SEEK.wav TRACE.json PCM.f32 PROJECT HOST_EXE GRAPH_MODULE \
  --loop-range 0 24144 --require-within-period
```

レポートでは折り返しごとに、ブロック先頭での観測、ブロック内イベントによる通知、指定範囲と周囲のブロック時刻からの推定を示す。観測したリセットに対応するDSP状態で基準を作り、収録したPCMと照合する。クロックの欠落や矛盾するイベントがあれば照合を拒否する。

Windows x64の48 kHzで、REAPER 7.86とTransit 0.7.6は折り返し位置でブロックを分割し、DSP履歴を保持した。いずれも3回の折り返しを含む出力が基準と一致した。REAPERの2回の試験で、アクティベーション時に通知した最小サイズを下回るブロックが計10回あった。Basic Graphの例では事前確保した最大サイズ以下の非空ブロックを処理し、この差を報告する。ブロック内のサンプル位置を持つイベントは合成入力で検証した。

<a id="verify-host-bypass-with-a-downstream-tap"></a>
#### 下流の計測点でホストのバイパスを検証する

WAVをプロジェクトのフレーム0に置き、Basic Graphの後段にトレース有効のCLAP Gain Previewを等倍で挿入する。48 kHzのフレーム19,200と33,600の近くで、Basic Graphだけをホスト側でバイパスし、解除する。前段のプラグインが停止している間も、後段のトレースとPCMで出力を記録する。

```sh
python examples/sdk/prepare-basic-graph-seek-fixture.py BYPASS.wav --bypass
python examples/sdk/check-basic-graph-callback.py BYPASS.wav TAP.json TAP.f32 PROJECT HOST_EXE TAP_MODULE \
  --bypass-window 19200 33600 --bypass-tolerance 1500 --effect-module GRAPH_MODULE --require-within-period
```

探索の許容幅はプロジェクトのフレーム単位で指定する。ホストの操作方法に合う範囲を使い、実測のドライ区間とは別に扱う。検査では4フレームのテールを含む出力全体を、履歴の継続、一時停止、リセットの各基準と照合する。クロスフェードなどの挙動には個別の基準が必要になる。

Windows x64の収録では、REAPER 7.86はリセット、Transit 0.7.6は履歴を一時停止した場合の基準と一致した。どちらもバイパス中にドライPCMをそのまま出力した。REAPERではエンベロープの指定位置と実測位置に差があり、Transitではライブ操作で切り替えた。対象はホストが管理する参照エフェクトのバイパスである。

<a id="replay-retained-clap-captures-without-the-daw-or-plug-ins"></a>
#### DAWやプラグインを起動せずにCLAP収録を再検証する

各ケースで、挿入点のWAVをdry.wav、トレースをtrace.json、単一収録の検査結果をreport.jsonとして保存する。Float32のPCMは元のファイル名で残す。timeline、seek、loop、bypassの各ディレクトリに配置する。再検証にはPython SDK、マトリクス全体の実行にはNode.jsとJavaScript SDKも使う。

```sh
python examples/sdk/replay-basic-graph-callback.py bypass CAPTURES/bypass
python examples/sdk/check-sdk-adoption.py MATRIX --clap-graph-evidence CAPTURES --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

再検証では3つの入力ファイルを照合し、フレーム位置、PCM、コールバック時間を再計算して記録済みの結果と比べる。DAW、プラグイン、プロジェクトのハッシュは元のレポートに基づく。収録元を確認するには、収録したホストの別の証拠が必要になる。各ケースには独立したマトリクスの状態があり、収録を指定しない場合は未実行となる。

同じプラグインと同じ入力サンプル値で、異なるサンプルレートを使った2つのタイムライン記録を比較します。それぞれの記録のクロックと処理期限を使います。フレーム単位でPCMが一致すれば、固定ディレイのフレーム数が一致しています。秒単位の長さはサンプルレートによって変わります。

```sh
python examples/sdk/replay-basic-graph-callback.py timeline CAPTURE_44100 --rate-peer CAPTURE_48000
```

Windows x64のTransit 0.7.6では、整列したステレオ96,000フレームが両レートでバイト一致しました。44.1 kHzで441フレームを処理した320回と、48 kHzで480フレームを処理した274回はすべて周期内でした。測定点はプラグイン挿入点で、両レートで同じホスト実行ファイルとCLAPモジュールを使いました。

同じ再検証コマンドに `--host-peer` を指定すると、実測したレートが同じ2つのホストを比較できます。両記録でモジュールと入力サンプル値が一致している必要があります。

```sh
python examples/sdk/replay-basic-graph-callback.py timeline FIRST_HOST --host-peer SECOND_HOST
```

44.1 kHzでは、REAPER 7.86のDummy AudioとTransit 0.7.6で、ステレオ96,000フレームがすべて一致しました。REAPERでは256フレームを634回、1,024フレームを189回処理しました。Transitでは441フレームを320回処理しました。すべてのコールバックが周期内でした。この比較は、プラグインのコールバックと挿入点PCMを対象にしています。REAPERの処理クロックにはDummy Audioを使用しました。

元のDAW実行ファイル、CLAPモジュール、プロジェクトファイルがある場合は、この順で最初の収録には --source、二つ目には --peer-source で渡します。PCM比較の前に、各ファイルのバイト長とSHA-256を収録記録と照合します。元ファイルが手元になくても、収録済みの証拠は再照合できます。元ファイルの一致は記録したファイルの同一性を確認するものです。再照合には記録済みのコールバックとPCMを使用します。

展開した収録資料は、元のZIPと別途確認したSHA-256を使い、bundleコマンドで照合できます。各ファイルを目録とZIPの両方に照合し、44.1 kHzと48 kHzの計3比較をやり直します。DAW本体、モジュール、DAWプロジェクトはこの配布資料と分けて扱います。

```sh
python examples/sdk/replay-basic-graph-callback.py bundle EXTRACTED --archive CAPTURE.zip --archive-sha256 REVIEWED_SHA256
```

SDK受入マトリクスでは、ホスト間比較とサンプルレート間比較をそれぞれ実行できます。選択した組ごとに、2本のWAV、コールバック記録、Float32のPCM、測定報告を保存します。別の場所へ移動したあとも、保存したファイルから比較を再実行します。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --clap-graph-host-pair HOST_A HOST_B \
  --clap-graph-rate-pair RATE_A RATE_B --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

<a id="use-retained-clap-evidence-in-the-project-preflight"></a>
#### プロジェクトの事前検査で保存済みのCLAP収録を使う

固定ステレオの参照構成に、同じサンプルレートの保存済み収録を関連付ける。受信アプリの事前検査で再検証を必須にするには、該当ケースごとに必須オプションを指定する。

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay \
  --library DSP_DLL --processor gain-filter-delay --client-rate 48000 \
  --clap-callback-evidence loop CAPTURES/loop --require-clap-callback-case loop
```

再検証結果には、選択したグラフ文書と収録時に記録した識別情報が含まれる。必須の収録が足りない場合は要確認となり、サンプルレートの不一致や結果の改変は必須条件を満たせない。再検証が通過すればその条件を満たし、実行先ホストについては別途、実際のコールバックを検証する。

Windows x64のREAPER 7.86とTransit 0.7.6で48 kHzの96,000ステレオフレームが基準と一致した。実際のブロックサイズはREAPERが144と1,024、Transitが480だった。計測した1,487回は各周期内に終了した。別途、WindowsのDebug参照ホストでは、44.1と48 kHzの14回で共有CRTの確保・解放とプロセスI/Oの増加を観測しなかった。対照試験でヒープ操作と同期読み取りを検出した。実DAWではプラグインの実行時間と挿入点のPCMを測った。CRTとI/Oの計測範囲は参照ホストに限る。

<a id="verify-the-saved-dsp-graph-against-the-exported-sidechain"></a>
### 保存済みDSPグラフで書き出したサイドチェインを検証する

ステレオのCLAP参照ルートを書き出すとき、オプションでDSPグラフIDを指定できます。プレビューは保存済みのチャンネルマッピングとコンプレッサーのパラメーターを、紐付いたプラグイン状態に照合します。検出入力ありと無音の2通りをレンダーし、両方のPCMハッシュを記録します。受信側は同じレンダーを実行し、DAWで取得した音声を両方の波形と照合します。

```sh
python examples/sdk/export-sidechain-dawproject.py SOURCE.ostfp ROUTE DEVICE clap PLUGIN PORT --frames FRAMES --dsp-graph GRAPH_ID
```

<a id="offline-dsp-acceptance"></a>
## オフラインDSPの受入試験

ホストの起動前判定は、JSONの真偽値と数値を区別します。ノードや入力を拒否した場合、detailPointerは保存された並びを基準に詳細位置を指し、pointerは従来どおりその項目を含むフィールドを指します。選んだグラフが準備済みの構成に一致してから、エンドポイントを確認します。

OSTFPを読めない場合や選んだDSPグラフが構成に合わない場合は、ライブラリを読み込む前に起動判定を止めます。端末のサンプルレート、保存済みホスト記録のPCM、コールバック中のリソース活動は別々に報告します。保存済みの観測が一致しても、受信ホストでの実行確認は未完了です。

オフラインレンダラーは保存済みの構造を拒否すると、該当するグラフ、入力、ノード、接続へのJSON Pointerを返します。不正なノードID、重複ノード、チャンネル幅の不一致、未対応フィールドを含みます。未知フィールドが一つならエスケープしたフィールド名を、複数ならそのフィールドを含むオブジェクトを指します。

対象の [静的グラフのパラメーターカタログ](../../../../examples/sdk/dsp-parameter-contract.json) では、直列レンダラーが扱うゲイン、整数ディレイ、正規化済みバイクアッドについて、保存フィールド名、単位、必須項目を確認できます。ゲインは符号付きの線形振幅比、ディレイは音声フレーム数で表します。ディレイには設定した履歴容量の上限も適用されます。バイクアッドは5つの係数すべてが必須で、分母全体が安定条件を満たす必要があります。ゲインの参照コントロールは線形変換を使い、整数ディレイのコントロールはちょうど中間の値を上に丸めます。個々のバイクアッド係数にUI用の正規化は定義していません。

このカタログはPortable DSPプロファイル1.0.0の静的レンダラー対応範囲を対象にしています。この試験の保存フィールドに暗黙の既定値、補間、スムージングはありません。ホストのコントロールは変換後の値をファイルに保存します。同じプロファイル版でこれらの解釈を維持します。実行中に補間やスムージングを行うコントロールは、準備済みプロセッサーやオートメーションの契約に従います。

```sh
python -B examples/sdk/check-dsp-parameter-contract.py
python -B examples/sdk/check-dsp-parameter-contract.py --native PORTABLE_DSP_C_LIBRARY
```

チェッカーは保存済みのOSTFP例から一時的な試験データを作成し、マニフェストのダイジェストを更新して、PythonとTypeScriptのSDKに同じ入力を渡します。6件は期待PCMに一致し、9件は不正なフィールドを拒否し、1件はディレイ履歴が上限を超えたため拒否します。任意のネイティブ試験では、分母の安定境界に近いバイクアッドを照合し、安定境界上または不安定な3件を拒否します。SDKの受入試験ZIPからは、同梱のSDKをインストールして言語間の照合を再実行できます。

現行のSDKビルドでは `--require-pointers` を指定すると、エラーコードに加え位置も照合します。試験では、保存したDSP文書の2番目のグラフを選択します。そのグラフの2番目のノードに無効なゲインがあると `/graphs/1/nodes/1/gain`を返します。無効なバイクアッド係数や欠けている係数は該当するフィールドを指します。係数の組み合わせで安定条件を満たさない場合は、ノード全体を指します。ホストはそのノードからIDと両方の分母係数を確認できます。JSON Pointerを追加する前のSDKでも、従来の出力と拒否結果を比較できます。

同じコマンドで、モノのサイドチェインを持つ保存済みのステレオコンプレッサーを検証できます。検出入力への直接接続と、明示的なユニティ複製行列は、同じ期待PCMに一致します。任意のサイドチェインにストリームが渡されない場合は、検出器に無音を渡します。チェッカーは保存された入力・接続のエラーと、呼び出し引数のエラーを区別します。たとえば、保存された検出入力のチャンネル幅が不正な場合は `/graphs/1/inputs/1/channels`を指し、呼び出し側が渡した検出バッファーの長さが合わない場合は `/invocation/sidechain/inputF64le`を指します。任意のC ABI試験では、同じモノの検出信号をブロックの分割方法を変えて照合します。

<a id="compare-the-clap-reference-host-with-the-sdks"></a>
### CLAP参照ホストとSDKの出力を照合する

ソースからSDKをビルドしたら、次の手順を参照します。 [CLAP例のビルドを構成](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect) ABIライブラリ、参照ホスト、サイドチェインモジュールを指定して、同じ検証ツールを実行します。

```sh
python -B examples/sdk/check-dsp-parameter-contract.py --require-pointers --native PORTABLE_DSP_C_LIBRARY --clap CLAP_HOST SIDECHAIN_MODULE
```

CLAPホストの試験では、共通の検出信号を次の値に正規化します。 `[0, 1, 0.25, 1]` しきい値を−12 dBFS、レシオを2:1、リリースを50 msに設定します。44.1 kHzと48 kHzで、ステレオの原音とモノの検出信号を別々のポートに送り、オフラインの両SDKおよびC ABIの試験と同じ計算式で出力を照合します。別プロセスでプラグインの設定を復元して、4フレームを一度に処理した場合と1・2・1に分割した場合を比較します。検出が無音なら原音と一致する必要があります。JSONレポートにはポート、バイナリのハッシュ、期待サンプル、最大誤差を記録します。Windows x64の参照試験でのネイティブ最大誤差は1.416 × 10⁻⁸でした。試験の対象はCLAP参照プロセスと波形の一致です。

SDK受入試験ZIPでも、同梱のSDKと手元でビルドしたネイティブバイナリを同じ条件で照合できます。ZIPの展開先で、ABIライブラリ、参照ホスト、CLAPモジュールのパスを指定します。

```sh
python -B examples/sdk/replay-adoption-bundle.py --clap-sidechain PORTABLE_DSP_C_LIBRARY CLAP_HOST SIDECHAIN_MODULE
```

数値比較では、44.1 kHzのステレオグラフに、PythonとJavaScriptのFloat64レンダラーとネイティブFloat32処理のそれぞれで同じ257フレームを渡します。コンプレッサーは宣言されたモノ検出入力を使います。ネイティブ処理はリセット後に不均等なブロックでも繰り返し、音声サンプルの差を報告します。音声機器の締切時間は別途観測します。

```sh
python examples/sdk/check_prepared_dsp_pcm.py artifacts/native-preflight/native-preflight.ostfp DSP_LIBRARY mono-sidechain-compressor artifacts/mono-key-pcm
node examples/sdk/check-prepared-dsp-pcm.mjs artifacts/native-preflight/native-preflight.ostfp artifacts/mono-key-pcm
```

両スクリプトは同じ試験素材を読み、OSTFPに束縛されたグラフを検証し、Float64の出力バイトを照合します。ステレオのゲインと遅延には全サンプルを、モノラルのバイクワッドには左チャンネルを使います。テール、遅延補正の宣言値、異なるサンプルレートの拒否を確認します。Offerの判定は `unknown` を保持し、モジュールの版、文書の版、操作が異なる要求を拒否します。 [期待するサンプル値](../../../../examples/sdk/adoption-vectors.json) · [Pythonの試験スクリプト](../../../../examples/sdk/check-adoption.py) · [JavaScriptの試験スクリプト](../../../../examples/sdk/check-adoption.mjs)

```sh
npm --prefix sdk/typescript run build
python examples/sdk/check-adoption.py
node examples/sdk/check-adoption.mjs
```

公開済みのグラフ契約は、ポートの型、単位、初期状態、遅延補正とテールのフレーム数を定めています。参照レンダラーはリセット状態から固定のサンプルレートとチャンネル数で処理します。配置には既存のSource Tick、有限Visit、音声フレームのAPIを使います。シーク後の状態復元、オートメーションの連続性、実ホストでのコールバック時間は別途検証します。 [DSPの使用方法とネイティブの実行例](../sdk/portable-dsp/README.md) · [オーディオガイド](../../../guides/ja/audio.md)

<a id="check-overlapping-notes-in-an-independent-host"></a>
### 独立ホストで同音高の重なりを検証する

ネイティブノートイベントを受け取るCLAPサイン波音源を開きます。48 kHz、120 BPMでMIDIノート69をフレーム0〜4800と2400〜7200に置き、ベロシティを64と96にします。一つの音源インスタンスを使い、リリースは480フレームです。両方のソロ、同時演奏、保存したプロジェクトを開き直した後の同時演奏を、それぞれ24,000ステレオフレームで書き出します。トラックゲイン、音色、書き出し設定をそろえます。この音源は各発音を線形に加算するので、ソロ波形の和を比較に使えます。各ノートに別々のインスタンスを割り当てた版を成功対照にします。

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480
```

レポートには最初に差が出たフレームとチャンネル、最大絶対誤差、再読込後のサンプル完全一致が表示されます。最初のノートのリリース後に、二つ目が鳴り続けているかを個別に判定します。既存のWAVデコーダーを使い、SDKやファイル形式の追加要件はありません。 [試験用スコア](../../../../examples/sdk/stacked-notes.ostf) · [WAV判定ツール](../../../../examples/sdk/tools-editing/check_stacked_note_daw.py)

保存プロジェクトと観測記録を渡すと、WAVの結果を受信側が保存したノートに紐付けられます。チャンネル番号は0から数えます。受信側の保存プロジェクトにノートIDが記録されている場合は、その値も記載します。実行時のノートIDの伝達は、別途観測します。

<a id="observe-the-hosts-clap-note-input"></a>
### ホストから受け取るCLAPノートを観測する

独立CLAPサンプルを次のオプションで構成します `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON`。テスト用ホストを次の環境変数付きで起動します `OSTF_CLAP_NOTE_TRACE_DIR` で既存の空ディレクトリを指定し、保存済みプロジェクトを開いてレンダーしてから音源をアンロードします。CLAPネイティブノートのサイン波音源はイベント種別、ノートID、ポート、チャンネル、キー、サンプルオフセットを記録します。非アクティブ化のとき、記録があったアクティブ化ごとにJSONを一つ書き出します。プロセスごとに別のディレクトリを使用し、次の値が0以外の記録は除外します `omitted`。コールバックは固定バッファーにコピーします。ファイル書き込みはありません。通常のビルドではこのオプションを無効にします。

Windows x64のオフライン収録では、単一インスタンスの2構成でフレーム0–4800と2400–7200のゲートが保存されていました。ホストはフレーム2400でID 0のNote OffとID 1のNote Onを送り、4800でID 1のNote Offを送りました。保存時にチャンネル0と1を使用した場合も、4イベントはすべてチャンネル0でした。別インスタンスの対照では各音源に4800フレームのゲートが届きました。再読込後のPCMは3構成とも観測を無効にしたビルドと完全一致しました。

別のMIDI取り込み試験では、保存されたPoly Pressureの対象はチャンネル0とキー69でした。フレーム3600で音源が受け取ったCLAP Pressureは値32/127で、ID 0のNote Off後に2音目のID 1を対象にしていました。この観測は独立ホスト1ビルドのオフライン経路を対象とします。参照ホストではID 2の発音中に、試験固有のVolume表現をID 1へ渡すことを別途確認しました。

音源インスタンスごとに観測記録を一つ渡します。書き出しの境界か独立したタイミングマーカーで、WAVのフレーム0に対応する観測位置を測ります。各記録の最初のNote Onを原点にすると、発音開始のずれを検出できなくなります。JSONの結果には記録のハッシュ、実測ゲート、コールバック側の診断と、独立したPCM診断が入ります。MIDI取り込み試験の表現はCLAP PressureのID 6と値32/127を指定します。オプションの表現検査では、重なり区間で先のノートへ届いたかを検証します。音への作用は別途WAVで比較します。

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480 --saved-notes SAVED_PROJECT OBSERVATION.json --clap-trace track-1 192000 TRACE.json --clap-expression 3600 6 0.25196850393700787
```

楽曲のフレーム0から連続再生し、ホストがCLAPの秒単位タイムラインを提供する場合は `--clap-trace track-1 transport TRACE.json` を使います。固定小数点の位置を音声フレームに換算し、最後のトランスポート更新からのオフセットを加えます。この試験では位置データの欠落、ループ、プリロール、位置の後退を拒否します。

Windows x64の48 kHzリアルタイム再生4構成は、早期消音や表現の対象違いも含めてオフライン時と同じイベント結果でした。最初のNote Onに頼らず、トランスポートの時刻でコールバックを曲中の位置に対応付けました。WASAPIで別途プロセス収録した音声は、波形の位置を揃えるとオフラインのPCMと完全一致しました。収録の不連続とタイムスタンプエラーはいずれも0件でした。確認範囲は独立ホスト1ビルドのイベント伝達と収録音声です。複数ホストのリアルタイム処理におけるメモリー確保やブロッキングは未測定です。

<a id="check-saved-gates-and-addressed-note-delivery-after-reopen"></a>
#### 保存したノート区間と再読込後のノート宛先を検証する

48 kHzの固定A4素材で、同じ保存プロジェクトを再読込する前後のネイティブノート行と、トレース有効のCLAPインストラメント出力を収録する。CSVの各行には開始フレーム、区間に含まれない終了フレーム、0起算のチャンネル、音高、ベロシティーを入れる。C ABIレンダラーの表現付きWAVと重複ノートの基準WAVを使う。別チャンネルの対照では2音目をチャンネル1、プレッシャーをチャンネル0に置く。

PCM収録は両方の実行で `OSTF_CLAP_CALLBACK_PCM=1` を有効にする。

```sh
python examples/sdk/check-addressed-note-reopen.py PROJECT expressed.wav --plain-wave stacked.wav \
  --before BEFORE.csv BEFORE.json BEFORE.f32 --reopened REOPENED.csv REOPENED.json REOPENED.f32 \
  --second-channel 1
```

レポートは保存したノート区間、届いた宛先、収録PCMを個別に照合する。再読込時はイベントの役割でノートを対応付けるため、宛先の関係を保ったIDの再割り当てに対応する。ゲートのみの基準に一致する場合はノート区間の結果を確認できる。対象付き表現には、正しいイベントと表現を反映した波形が必要になる。

Windows x64のREAPER 7.86では、同一チャンネルで保存したノートの観測結果で2音目の終端が7200ではなく4800だった。チャンネルを分けると両ノートの区間が保たれ、ゲートのみのPCMと完全一致した。どちらの収録でも個別のCLAPノートIDと対象付きプレッシャーは届かなかった。各試験のノート、イベント、PCMは再読込前後で一致した。

<a id="compare-an-mpe-route-for-the-same-two-notes"></a>
#### 同じ2音を送るMPE経路を比較する

元のCore試験素材から試聴用MIDIを生成します。重なる2音は別のMPEメンバーチャンネルに割り当て、元のTickをフレームに変換して試聴用に時間を1200倍します。MIDIをメディアソースとして読み込み、保存したプロジェクトと一緒に保持します。収録機能付きMPE音源で、保存前と再読込後のイベントとコールバックPCMを記録します。

```sh
python examples/sdk/check-addressed-note-mpe-route.py --write-midi intent.mid
python examples/sdk/check-addressed-note-mpe-route.py --midi intent.mid --project PROJECT --reference expressed.wav --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32 --native-capture NATIVE_CAPTURE --native-second-channel 1
```

メッセージの順序、フレーム、メンバーチャンネルを照合し、8,000フレームのステレオ音声をC ABIの基準波形と比べます。再読込前後のPCMもバイト単位で比較します。イベントと音声の両方が基準を満たすと経路を選択します。ネイティブ経路の収録を指定した場合はその拒否理由も確認できます。試聴経路は手動で設定し、結果は指定の素材と受信側に適用されます。

Windows x64上のREAPER 7.86では、3600フレーム目の1音目へのプレッシャーを含む7メッセージが2回とも届きました。両方のPCMは基準波形と誤差ゼロで、相互にバイト一致しました。プレッシャーを2音目のチャンネルに変えると、検査結果は `mpe-message-channel` となり、経路は選択されませんでした。

読み取り専用で再検証するには、次の構成でファイルを保存します。ネイティブ対照の2音目にはゼロ始まりのチャンネル1を使います。受入マトリクスは検証済み入力をコピーし、マトリクスの検証時にも比較を再計算します。

```text
CAPTURE/
  intent.mid
  captured.rpp
  expressed.wav
  route-comparison.json
  before/notes-0.json
  before/notes-0.f32
  after/notes-0.json
  after/notes-0.f32
  native/captured.rpp
  native/before-notes.csv
  native/after-notes.csv
  native/before/notes-0.json
  native/before/notes-0.f32
  native/after/notes-0.json
  native/after/notes-0.f32
```

```sh
python examples/sdk/check-addressed-note-mpe-route.py --evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --addressed-note-route-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="measure-heap-and-io-in-the-clap-reference-callback"></a>
### CLAP参照コールバックでヒープとI/Oを測る

Portable DSP、CLAP参照ホスト、CLAPネイティブノート音源を共有のMSVC Debug CRTでビルドします。既存の実行例で重なりを含むノートの計画を書き出し、参照ホストへ渡します。試験は最初に、ロードしたモジュールのメモリー確保と解放、およびモジュールファイルの同期読み取りを観測できることを確認します。対照を検出できない場合、またはコールバック内でヒープ操作やプロセスI/Oを検出した場合、コマンドは失敗します。

```sh
python examples/sdk/check-clap-note-adoption.py CLAP_HOST NATIVE_NOTE_CLAP --export KEEP_RESULTS
CLAP_HOST NATIVE_NOTE_CLAP --sine-native-process-check KEEP_RESULTS/stacked.txt
```

Windows x64の参照実行で、モジュールの生成と破棄に伴う確保・解放を各5件、校正用の読み取りを1件観測しました。48 kHzで599回のコールバックを計測し、対象カウンターはいずれも0件でした。重なったノートと特定ノートのVolumeイベントを使って、停止処理を再検証しました。ステレオ出力と反復時のPCMを、ヒープおよびI/Oのカウンターと合わせて照合します。測定対象は参照コールバック中の共有Debug CRTとWindowsのプロセスI/Oです。カーネル待機、独立DAWのスレッド、ほかのアロケーターは別途測定します。

<a id="translate-vst3-events-to-portable-dsp-voices"></a>
### VST3のイベントをPortable DSPの発音へ変換

スタンドアロンのVST3例は1つのイベントバスを受け付け、既存のPortable DSPのボイスプールでステレオのFloat32音声を出力する。Note On、Note Off、Volume、TuningはVST3のノートIDに従う。正規化Volumeの0.25は等倍、0.125はゲイン0.5になる。IDの欠落、ノートアドレスの競合、未対応の表現種別は診断を返し、現在の音声ブロックとボイスの状態を保持する。

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build-vst3-notes -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL -DVST3_SDK_ROOT=VST3_HEADERS_ROOT
cmake --build build-vst3-notes --config Release
ctest --test-dir build-vst3-notes -C Release --output-on-failure
```

直接実行する参照試験では、44.1・48 kHzと257・509フレームのブロックで、重なったノート、表現、個別消音を別々に生成した2音のサイン波に照合します。拒否とリセットも個別に検証します。 [VST3のNote Expressionイベント](https://steinbergmedia.github.io/vst3_doc/vstinterfaces/structSteinberg_1_1Vst_1_1NoteExpressionValueEvent.html) · [実行例のソース](../../../../sdk/portable-dsp/examples/vst3/note_events.hpp)

WindowsではVST3インストラメントもビルドする。別のCTestがファクトリーを見つけてコンポーネントを開き、Note On、Volume、Tuning、Note OffをVST3のイベントリストから渡す。オフラインとリアルタイムの処理モードでPCMを照合する。モジュールはイベント入力1つとステレオ出力1つを持つ。ホストはNote Expressionコントローラーを通じてバス0のTuningを照会できる。独立DAWでのTuningの保存と再読込は今後の検証対象である。

VST3 Tuningは、正規化値と0.5との差を240倍した半音数を適用する。例えば0.55は指定ノートを1オクターブ上げ、0.5はセントの補正を含む発音時の音程に戻す。位相を保ち、イベントが指定するサンプル位置で変更する。同じMIDI音高で保持中の別ノートは自身の周波数を保つ。変更後の周波数がナイキスト周波数以上になる場合は音声を書き込む前に拒否する。 [VST3 Note Expressionの値の範囲](https://steinbergmedia.github.io/vst3_doc/vstinterfaces/namespaceSteinberg_1_1Vst.html)

VST3参照ホストは、フレーム4000でのオフライン再開も試験する。同じコンポーネントで処理を停止・再開し、対象位置より前の処理結果を破棄して、フレーム4000から7299までを連続レンダーのステレオPCMと照合する。再開時には同じ音高A4の2音が発音中。ホストはVST3のイベントリストを作る前に、ノートID 17宛ての古いNote OffとVolumeをそれぞれ破棄する。IDが欠けているか未知の場合は音源が検出する。古いイベントでもIDが再び有効になっている場合は音源の検証を通過し得ることを、2つの対照で確認した。イベントは送達までキューに入った時点の再生世代を保持する。試験結果には再開フレーム、ノートID、旧世代イベントの診断コードを記録する。検証範囲は参照モジュールの処理の停止・再開とオフライン音声。

Windows上の独立DAWはモジュールを音源として検出し、6構成を再読込前後で書き出しました。すべて再読込前後のPCMが一致しました。単一インスタンスの2構成では2音目が早く消音し、別インスタンスの構成はVST3のソロ波形の和と許容差内で一致しました。MIDIから取り込んだプレッシャーでPCMに差が出ましたが、波形からホストが送ったVST3イベントや対象ノートは特定できません。

<a id="observe-events-received-at-the-vst3-process-boundary"></a>
### VST3音源が受信したイベントを観測する

次のオプションでモジュールをビルドします `-DPORTABLE_DSP_VST3_NOTE_TRACE=ON`」セット `OSTF_VST3_NOTE_TRACE_DIR` で既存の空ディレクトリを指定してから、プロジェクトを開いて書き出し、音源をアンロードします。ホストプロセスごとに別のディレクトリを使います。観測記録にはサンプルオフセット、ホストが提供したプロジェクト上のブロック位置、レンダーを拒否した原因イベントが入ります。省略件数が0でない記録は照合に使用できません。

48 kHzの試験で、独立DAWはフレーム2400にID 0のNote OffとID 1のNote Onを送りました。保存データでチャンネルを分けても、両方ともチャンネル0でした。保存時のPoly Pressureはチャンネル0の先のノートを対象としていましたが、フレーム3600にID 1へ届きました。旧音源は未対応イベントを含むブロックを拒否しました。参照音源はID・音高・チャンネルを照合し、対象のサイン波にプレッシャーの値を線形ゲイン比として適用するようにしました。この応答は参照音源固有です。再収録ではホストの対象違いは残りましたが、イベントは受理され、フレーム3600からPCMが変化し、その後のNote Offも届きました。

同じ保存済みプロジェクトを経路ごとに一度だけ連続してレンダーします。レンダーごとに、各音源のアクティブ化につき観測記録を一つ選びます。検査では楽曲上のフレーム、イベント順、ノートの宛先、値、ブロックの拒否結果を照合します。結果には記録のハッシュと、VST3が申告した処理モードも含まれます。これは経路間のイベント伝達の比較です。音楽上の意図との一致は、保存済みノートとPCMの別の受入試験で判断します。

```sh
python examples/sdk/tools-editing/check_vst3_note_trace.py --offline OFFLINE_TRACE.json --playback PLAYBACK_TRACE.json --sample-rate 48000
```

Windows上の独立DAWで、48 kHz再生の4構成は対応する書き出しとイベントが一致し、波形整列後のPCMも一致しました。VST3の処理モード値は両経路とも0でした。実再生は別途WASAPIのプロセス収録で確認し、収録の不連続やタイムスタンプエラーは0件でした。同一インスタンス内の早期消音と、フレーム3600でID 1に向けられたプレッシャーも実再生で再現しました。

VST3参照インストラメントにパラメーターなしのコントローラーと空の保存状態を追加すると、別のWindows DAWで読み込めました。チャンネルを分けたプロジェクトは再読込後も2音の開始・終了位置を保持しました。同一チャンネルの観測では保存上の2音ともフレーム4800で終了しました。両ライブ収録においてVST3のNote On、Note Off、Poly Pressureが持つノートIDは次の未指定値でした。 `-1`再読込前後でプロジェクト位置とアドレスは一致しました。参照インストラメントはこれらのイベントを拒否し、機器出力前の収録に可聴な楽器音はありませんでした。試験した経路では、ノートIDを伴わないイベント配信が再現しました。

参照インストラメントには明示的に有効化するアドレス互換モードがあります。ホスト起動前に以下の変数を設定します。ID未指定のNote Onは、空いているチャンネルと音高の組に内部の音を割り当てられます。ID未指定のNote OffまたはPoly Pressureは、その組で発音中の音が1つのときに適用できます。重複して対象が曖昧な場合には次の診断を返します。 `ambiguous_note_address` （トレースのブロックエラー11）。拒否されたブロックでは音の状態と出力バッファーを保持します。Volume表現にはネイティブIDが必要で、既定モードではすべてのノートイベントにネイティブIDが必要です。互換モードはアクティベーション時に試験環境の設定から選びます。

```text
OSTF_VST3_NOTE_ADDRESS_FALLBACK=1
```

独立Windowsホストでは、別チャンネルの2音を48 kHzでレンダーし、フレーム3600のプレッシャーをチャンネル0に適用しました。計算したステレオ基準との最大誤差は1.31e-8でした。同一チャンネルの対照ではフレーム2400でアドレスの曖昧さが報告され、拒否した音を終えるフレーム7200のイベントには該当音がありませんでした。1万フレームの各収録は再読込後の収録とバイト一致しました。この試験はチャンネルと音高による識別を検証します。

受入マトリクスを作る際に以下のVST3収録オプションを使うと、2件のホスト収録と判定を保存できます。報告ではネイティブのノートID、チャンネルと音高による互換動作、同一アドレスの重複、保存・再読込を個別に記録します。別チャンネルはPCMの全範囲、重複の対照は先頭1024フレームを計算した基準と比較します。マトリクス検証ではファイルのハッシュを照合してから比較を再実行します。結果は指定したホスト収録に適用されます。

```text
CAPTURES/{split,same}/
    project.bin                  # Copy of the DAW's saved project
    stored-notes.txt             # startFrame endFrame channel pitch velocity
    audio.f32le                  # Stereo at 48 kHz, project frames 0 through 9999
    trace/notes-0.json
    reopen/stored-notes.txt
    reopen/audio.f32le
    reopen/trace/notes-0.json
```

```sh
python examples/sdk/tools-editing/check_vst3_address_fallback.py CAPTURES
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-address-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py OUTPUT --verify
```

停止やプレビューのイベントを含む収録では、以下の終了フレーム指定を使います。プロジェクトのフレーム0に対応する最初のイベントでアクティベーション時計を合わせ、範囲内で2つの時間軸を照合し、範囲外のイベント数を報告します。トレース比較は再現性の確認です。演奏内容の適合は下記の保存ノートとアドレスの検証で確認します。

```sh
python examples/sdk/tools-editing/check_vst3_note_trace.py --offline PLAY.json --playback REOPEN.json \
  --sample-rate 48000 --project-end-frame 10000
```

ネイティブIDの試験用アダプターは、CLAPホストのサンプル時計を使い、別にロードしたVST3インストラメントを呼び出します。固定のスケジュールから、チャンネル0で重なる2つのA4にID 17と23を渡します。フレーム3600のVolumeはID 17を対象とし、フレーム4800と7200で各音を終了します。Windows x64のDAWでは、VST3のトレースが5イベントをすべて受信し、機器出力前のステレオPCMが計算基準に最大1.12e-8の誤差で一致しました。別プロセスでプロジェクトを再読込すると1万フレームのPCMがバイト一致しました。検証対象はアダプター経路です。DAWはアダプターと出力経路をプロジェクトに保存し、試験用アダプターがイベントをVST3へ直接渡します。

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build/vst3 \
  -DPORTABLE_DSP_VST3_LIVE_ID_FIXTURE=ON -DPORTABLE_DSP_VST3_NOTE_TRACE=ON \
  -DVST3_SDK_ROOT="PATH_TO_VST3_HEADERS" -DCLAP_INCLUDE_DIR="PATH_TO_CLAP_HEADERS" \
  -DPortableDSP_DIR="PATH_TO_PORTABLE_DSP_CONFIG"
cmake --build build/vst3 --config Release
```

同じビルドでTuning専用アダプターportable_dsp_vst3_live_tuning_fixture.clapも生成する。フレーム3600、4200、4600で正規化Tuning値0.55、0.45、0.5をノートID 17に送る。2音目のA4はノートID 23と元の音程を保持する。各ホストで10000フレームのステレオ出力を位相が連続する参照波形と照合し、再読込後のPCMのバイト一致を確認する。

同じビルドで次のWindowsデジタル再生用アダプターを生成します `portable_dsp_vst3_device_id_fixture.clap`。先頭の12,000フレームを無音にし、再生開始時の音量変化がノートにかからないようにします。1つのVST3音源に同じ音高のA4を重ねて送り、ノートID 17にだけVolumeを適用します。アダプターと音源のバイナリを収録フォルダーの直下に置きます。試行ごとに `first` そして、 `reopen` の各フォルダーに、開いたプロジェクト、保存したプロジェクト、ホストの観測記録、VST3ノートの記録、両方のWASAPI収録を保存します。新しいプロセスが保存済みのプロジェクトをそのまま開いたこと、プロセス別に収録した10,000フレームがバイト一致すること、デバイスのデジタル出力が観測レベルで計算上のステレオ参照と一致することを検証します。

2つのDAWを照合する場合は、それぞれのフォルダーを `primary` そして、 `peer`に置きます。各試行で使ったプロジェクトの元バイト列は `saved.project` そして、 `opened.project` として、各再生フェーズのフォルダーに保存します。バイナリはそれぞれ1つにまとめて共通フォルダーの直下に置きます。再検証では、異なる2つのDAW実行ファイルと、別々の4プロセスを照合します。バイト一致と、デジタル出力ごとの収録レベルを考慮した許容差の結果を個別に報告します。

VST3音源内部の処理を測るには、両方のバイナリを共有MSVC Debug CRTでビルドします。環境変数 `OSTF_VST3_DEVICE_PROCESS_TRACE_DIR` に収録フォルダーの絶対パスを設定してから、各ホストを起動します。 `trace/device-process-0.json` を各再生フェーズに保存し、単独の検証コマンドに `--require-activity` を付けます。WASAPIの収録と同じプロセスの記録を使い、音声の先頭と末尾をQPCの観測値に照合し、各呼び出し時間をそのブロックの再生時間と比較します。メモリーの対照試験ではVST3コンポーネントを生成して解放し、I/Oの対照試験では再生前に音源モジュールを読み取ります。Debug CRTの計数対象は、観測したスレッドでの音源内部の処理です。I/Oカウンターはその処理中のホストプロセス全体が対象で、操作の発生元やブロッキングの有無までは判定できません。

再生中の停止と再開を検証するときは、アダプターを読み込んだままにします。先頭から再生し、Volumeイベントの後で少なくとも1音が鳴っている間に停止します。無音の間隔を置き、先頭に戻って最後まで再生します。各DAWのフォルダーにプロジェクトの元データ、連続したノート記録、処理の計測記録、2種類の連続WASAPI収録を保存します。検証器は音源処理が実際に止まったフレームと、その時点で鳴っていたノートIDを確認します。2回の処理の間にリセットが入ったことを照合し、初回はVolume変更直後まで、再開後は10,000フレーム全体を独立に計算した波形と比較します。リセットの計測範囲は、実際に観測した呼び出しです。

```sh
python examples/sdk/check-vst3-native-id-restart.py RESTART_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-device-restart RESTART_BUNDLE
```

デバイスIDアダプターは44.1 kHzにも対応します。起動時に、48 kHzで記述された各イベントの絶対位置を最寄りのフレームに変換し、端数が0.5なら切り上げます。250 msの無音に続き、11,025と13,230フレームで発音、14,333フレームでVolume変更、15,435と17,640フレームで消音します。44.1 kHzでは、無音の後の9,188フレームを比較します。

ホストのミックスやデバイス変換より前の音源出力を検証するには、環境変数 `OSTF_VST3_DEVICE_PROCESS_PCM=1` を設定し、 `trace/device-process-0.f32le` をノート記録と処理計測の記録と一緒に保存します。ホストの観測記録には実際のオーディオバックエンドを記載します。再検証には `--callback-only` を指定します。検証器は無音の区間を含め、停止までの全区間と再開後の比較区間を照合します。音源の出力とWASAPIの結果は個別に報告します。

```sh
python examples/sdk/check-vst3-native-id-restart.py CALLBACK_BUNDLE --callback-only
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-callback-restart CALLBACK_BUNDLE
```

指定位置の状態を事前に準備するには `OSTF_VST3_DEVICE_PREPARED_SEEK=1` を設定してから参照アダプターを開きます。アクティブ化中に、1回あたり最大128フレームの作業領域でVST3音源を進め、そこで出た音声を破棄します。ホストは44.1 kHzなら14,700フレーム、48 kHzなら16,000フレームから再生します。この時点で2つのA4が発音中で、ノート17にはVolumeが適用済みです。サンプルレート別のフォルダーに `primary` そして、 `peer` を置き、それぞれに `continuous` そして、 `seek` の収録を同じプロジェクトから作成して保存します。実際に再生したアクティベーションのVST3記録と、校正済みのコールバック収録を使います。両方の消音を含め、44.1 kHzの5,513フレームと48 kHzの6,000フレームを連続再生と照合します。この参照試験は、指定した1つの再生開始位置を対象にしています。

```sh
python examples/sdk/check-vst3-prepared-seek.py SEEK_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-prepared-seek SEEK_BUNDLE
```

再生中の切り替えを試すには、環境変数 `OSTF_VST3_DEVICE_LIVE_HANDOFF=1` をコールバック記録とPCMの設定に加え、48 kHzで先頭から1回再生します。試験用アダプターは音源の16,000フレームへの前方移動と14,400フレームへの後方移動を要求します。別スレッドで待機音源を固定長のブロックで準備します。DAWのコールバックはブロック境界で切り替えられるまで元の音源を再生します。DAWの再生位置は連続したまま、アダプター内部の音源位置が切り替わります。

開いたプロジェクトと保存したプロジェクト、2つのネイティブノート記録、切り替えの記録、コールバックPCM、両方のWASAPI収録を、各DAWに対応するフォルダーに保存します。フォルダーは `primary` そして、 `peer`。検証器は2回の待機区間と旧音源の返却応答を照合します。各DAWで実際に切り替わった位置から参照波形を計算し、音源出力、プロセスのループバック、デバイスのデジタル出力を個別に比較します。後方への切り替え後は、同じ音源区間をDAW間でバイト単位に照合できます。

```sh
python examples/sdk/check-vst3-live-handoff-device.py LIVE_HANDOFF_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-live-handoff LIVE_HANDOFF_BUNDLE
```

DAW本体からの再生位置移動を試すには、 `OSTF_VST3_DEVICE_HOST_SEEK=1` を同じトレースおよびPCMのオプションと併用します。48 kHzでフレーム0から再生し、DAWのプロジェクト位置を17,760フレームへ、最初の準備が終わる前に10,128フレームへ移動します。参照実装のワーカーは最初の準備を意図的に遅らせます。音声コールバックは、最新の準備結果を指定のホストブロック境界で採用できるまで現在の音源を処理し続けます。この例では要求時の12ブロック分を準備時間とし、連続した出力クロックを別途記録します。要求が上書きされたり境界に間に合わなかったりした場合、待機スロットをワーカーに返します。

スクリプトによる切り替えと同じ構成で両DAWの証拠を保存し、判断記録には `trace/host-seek-handoff.json` を使います。受入試験では両ホストのコールバックとノートトレースを独立に計算したスケジュールと照合します。プロセス収録とデジタル出力の一致はDAWごとに報告します。最初のWindowsでの試験では、両コールバックが誤差1.115e-8以内で一致しました。片方のホストでは両方のデジタル収録が一致し、もう片方では位置移動後に両方で差が観測されました。確認範囲は48 kHzの参照音源と記録した2回の移動です。

```sh
python examples/sdk/check-vst3-host-seek-device.py HOST_SEEK_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-host-seek HOST_SEEK_BUNDLE
```

出力差が生じる場所を確認するには、コールバックサイズを256、512、1,024フレームに設定して同じ位置移動を再現します。ユニティゲインのマスターに [マスター収録用JSFX](../../../../examples/sdk/tools-editing/ostf_host_seek_master.jsfx) を挿入します。共有領域 `OSTF_Host_Seek_Master` に接続し、再生前にセル0をクリアします。停止後に [Luaエクスポーター](../../../../examples/sdk/tools-editing/export_host_seek_master.lua) を呼び出して、出力先に次のファイルを指定します。 `master-tap.f32le`。各収録のホストのバージョン、WASAPIモード、サンプルレート、報告されたブロックサイズを、タブ区切りの4項目として次のファイルに記録します。 `device.tsv`。収録を次の名前のディレクトリに保存します。 `256`, `512` そして、 `1024` に保存し、共通の2つの参照バイナリと同じ場所に置きます。チェッカーはマスターの全区間を対応するコールバック出力と比較し、差が生じた範囲と対応するパケット位置をプロセスとエンドポイントの収録ごとに報告します。

256フレームの場合、12ブロックの準備時間は64 msです。参照実装は `seek-target-missed-boundary` を報告し、現在の音源で再生を続けます。準備時間を延ばす場合は、アクティブ化の前に `OSTF_VST3_HOST_SEEK_MIN_PREPARATION_MS` を設定します。指定時間はコールバックブロック単位で切り上げ、最低12ブロックを使います。最低240 msの設定では、同じ256フレームの試験で最新の位置移動を採用できました。再試験の収録は任意で `recovery-256` に2つのバイナリとともに追加できます。この場合、チェッカーは元の収録で境界に間に合わず、再試験で採用されたことを確認します。

Enable `OSTF_VST3_HOST_SEEK_CANCEL_SUPERSEDED=1` を有効にすると、従来の12ブロックの準備時間でワーカーによる中止を試せます。参照実装は12,288フレームを処理したところで最初の準備を一時停止します。ワーカーは処理ブロックの間に最新の世代を確認し、次の移動が届いたら途中の状態を破棄して、待機音源をリセットし新しい位置を準備します。中止を記録した収録と2つのバイナリは `cancel-256`に保存します。再照合では、最初の準備が途中で中止されて音声処理側に公開されず、2回目の準備が完了してDAWの指定境界で採用されたことを確認します。両方のネイティブノートログは、実際に準備した区間に基づいて照合します。

別のDAWでもキャンセルを試験し、両方のデジタル収録が期待波形に一致した場合は、そのDAWの証拠を `cancel-peer`に保存します。この試験ではキャンセル収録と同じ2つのバイナリを使います。再照合ツールは別のホストとプロセスで実行されたことを確認します。

```sh
python examples/sdk/check-vst3-host-seek-master.py HOST_SEEK_MASTER_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-host-seek-master HOST_SEEK_MASTER_BUNDLE
```

```sh
python examples/sdk/check-vst3-native-id-device.py CAPTURE_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-device-playback CAPTURE_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --verify
```

比較にはprimaryとpeerの採取フォルダーを渡す。各フォルダーには保存したプロジェクト、元の採取と再読込時のイベント記録とPCM、ホストのビルド、OS、アーキテクチャ、採取方式、ホスト・アダプター・VST3実行ファイルのハッシュを記録したorigin.jsonが入る。両ホストは同じアダプターとVST3モジュールを使う。Float32の誤差とバイト一致は個別に報告する。Windowsで採取した出力機器の手前の再生音と別ホストのオフライン書き出しの差は最大1.51e-16だった。両ホストで再読込後にアダプター経路が復元した。Tuningイベントを送るのはアダプターである。DAW内で編集したTuningの保存と再読込は別途検証する。

```text
primary/ and peer/
  origin.json         hostBuild, os, architecture, captureMode
                      hostExecutableSha256, adapterSha256, vst3ModuleSha256
  project.bin
  audio.f32le
  trace/notes-0.json
  reopen/audio.f32le
  reopen/trace/notes-0.json
```

```sh
python examples/sdk/tools-editing/check_vst3_native_identity.py CAPTURE --tuning
python examples/sdk/tools-editing/check_vst3_native_identity.py PAIR --tuning-pair
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-tuning-pair PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

CLAP試験モジュールを48 kHzのホストにロードします。ホストの起動前に以下の環境変数を設定し、最初と再読込後で収録先とトレース先を分けます。プロジェクトのフレーム0から再生し、アドレス互換の検証例と同じファイル名でトレースとPCMを保存します。検証には保存済みプロジェクトも指定します。

```text
OSTF_VST3_REFERENCE_MODULE=ABSOLUTE_PATH_TO_TEST_VST3_MODULE
OSTF_VST3_NOTE_TRACE_DIR=TRACE_DIRECTORY
```

```sh
python examples/sdk/tools-editing/check_vst3_native_identity.py CAPTURE_DIRECTORY --project SAVED_PROJECT
```

受入マトリクスには、ネイティブアダプターの収録と、project.binという名前でコピーした保存済みプロジェクトをまとめて渡します。アドレス互換の収録と併せて指定できます。マトリクスはホストの時計で動くアダプターでのネイティブIDの成功と、アドレス互換経路でのID欠落を区別して記録します。検証時は保存したファイルから両方を再判定します。ネイティブアダプターでは、再読込のPCMと、第1音のVolume変化を含む計算基準の波形を照合します。

```sh
python examples/sdk/check-sdk-adoption.py OUTPUT \
  --vst3-address-evidence ADDRESS_CAPTURES --vst3-native-evidence NATIVE_CAPTURE
python examples/sdk/check-sdk-adoption.py OUTPUT --verify
```

実測した受信経路が意図した演奏を維持するか、交換を受け入れる前に確認できます。保存済みプロジェクトの観測記録と、インスタンスごとのVST3記録を渡します。参照試験は正確なフレーム位置、チャンネル、音高、発音区間、先頭ノートの任意のプレッシャーまたはVolumeを照合します。VST3のVolumeはバスとノートIDで特定し、Poly Pressureではチャンネルと音高も確認します。再生と書き出しのイベントが一致していても、保存データとの照合には失敗することがあります。

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480 --saved-notes SAVED_PROJECT OBSERVATION.json --vst3-trace track-1 TRACE.json --vst3-expression 3600 pressure 0.25196850393700787
```

実測したVST3経路の4構成では、保存位置がフレーム0のNote Onがフレーム1で届きました。別インスタンスの構成では保持区間とPCMは波形試験を通過し、フレームを厳密に照合するイベント試験が発音位置のずれを検出しました。単一インスタンスの構成では、該当する消音位置、チャンネル、表現の宛先の差も検出しました。

<a id="save-a-score-derived-tuning-schedule"></a>
#### スコアから作ったTuningの設定を保存する

同じビルドで生成したportable_dsp_vst3_score_tuning_fixture.clapを使う。生成コマンドはSDKで指定のCoreクリップを読み、テンポマップからSource Tickをフレームに変換し、ノート指定の14ビットPitch Bendを明示した受信側範囲に従ってVST3 Tuningへ変換する。状態には試験用のノートID、イベントのフレーム、正規化値が入る。アダプターは再生開始時に検証済みの状態を適用する。再生中の変更は、次にフレーム0から再生するときに反映する。

```sh
python examples/sdk/prepare-vst3-score-tuning.py examples/sdk/stacked-tuning.ostf SCORE_STATE.bin --bend-range 6
python examples/sdk/replay-vst3-score-tuning.py examples/sdk/stacked-tuning.ostf CAPTURE --bend-range 6
```

生成したバイト列をアダプターのCLAP状態としてプロジェクトに与える。ホストが保存した後と、別プロセスでプロジェクトを開き直した後に、アダプターの状態を抽出する。各段階で状態、VST3イベント記録、10000フレームのステレオFloat32 PCMを保存する。検証ツールは状態のバイト列とイベント順をスコアと照合し、独立した各声部の和をPCMと比べ、再読込前後のPCMのバイト一致を確認する。

```text
CAPTURE/
  first/state.bin
  first/trace/notes-0.json
  first/audio.f32le
  reopen/state.bin
  reopen/trace/notes-0.json
  reopen/audio.f32le
```

この試験は48 kHzの線形Source Tick経路で、最大8音の確定した有音程ノートと128イベントを扱う。チャンネル全体のPitch Bend、未対応の制御、発音区間外のベンドは拒否する。サンプルは120から150 BPMに変化し、フレーム4520で元の音程に戻る。WindowsのDAWでは、プロジェクトにある状態からアダプターを復元した。この状態形式は参照アダプター専用で、OSTFや一般のプリセットとは独立している。

2つのホストを比較するときは、共通のスコアと受信側の範囲を比較フォルダーに置く。ホストごとに、元のプロジェクトと再読込時のネイティブプロジェクトを抽出した状態と一緒に保存する。ホストと参照アダプターの識別情報には、固定のTuning試験と同じorigin.jsonの項目を使う。capture.jsonにはスコア内の選択範囲と受信側の範囲を記録する。受入マトリクスはこれらを保持し、スコアから状態への変換を再検証してからホスト間のPCMを比較する。

```text
PAIR/
  score.ostf
  capture.json        {"trackId":"lead","clipId":"stacked","bendRangeSemitones":6}
  primary/ and peer/
    origin.json
    first/project.bin, first/state.bin, first/trace/notes-0.json, first/audio.f32le
    reopen/project.bin, reopen/state.bin, reopen/trace/notes-0.json, reopen/audio.f32le
```

```sh
python examples/sdk/replay-vst3-score-tuning.py PAIR --pair
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-score-tuning-pair PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

2つのWindowsホストで、それぞれ再読込後の状態と10000フレームのステレオPCMがバイト単位で一致した。再生経路から取得した音声とオフライン書き出しの最大差は1.51e-16以下だった。最初のホストのネイティブCLAP状態インターフェースに不正な状態を渡すと拒否し、直前の状態とPCMを保った。試験範囲は共通のスコア駆動アダプターと2つのホストの保存経路である。マトリクスはネイティブプロジェクトの内部形式を解釈せずに保存する。

<a id="compare-direct-clap-tuning-with-the-saved-vst3-captures"></a>
#### CLAPに直接渡したTuningを保存済みVST3出力と比較する

CLAPの参照ホストは同じ演奏データを読み、CLAPのNote On、Note Off、TuningをノートIDごとに送る。257と509フレームを交互に処理する試行と、113フレームに固定した試行で、Float32 PCMのバイト一致を確かめる。480フレームのリリースを含め、各ノートのNOTE_END通知も確認する。このホストはVST3モジュールを使わず、CLAPノート表現を直接処理する。

```sh
python examples/sdk/check-clap-score-tuning.py PAIR --native CLAP_HOST NATIVE_NOTE_CLAP --export CLAP_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-score-tuning-pair PAIR --clap-score-tuning-evidence CLAP_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

CLAP出力をスコアと保存済みのVST3採取2件に照らし合わせる。Windowsの試験ではCLAPの出力とオフライン書き出しがバイト単位で一致した。別ホストの再生中の採取との差は最大約1.5e-16だった。参照ホストは途中で切れた演奏データを拒否した。試験範囲は同じスコア由来のノート表現と参照インストラメントである。独立したDAWで作成・保存したCLAP Tuningは別途検証する。

<a id="reopen-a-host-authored-midi-clip-and-check-clap-channel-bend"></a>
#### DAWで作成したMIDIクリップを開き直してCLAPのチャンネルベンドを確認する

検証用の隔離されたREAPER環境を用意し、イベント採取を有効にした `portable_dsp_sine_poly_clap` モジュールを使います。 [JSFXの採取用タップ](../../../../examples/sdk/tools-editing/ostf_clap_channel_bend_tap.jsfx) をその環境のEffectsフォルダーに置きます。WASAPIを48 kHz、1024フレームに設定します。 [ReaScriptの試験スクリプト](../../../../examples/sdk/tools-editing/capture_clap_channel_bend.lua) を、120 BPMで4分音符あたり960 MIDI Tickの空プロジェクトで実行します。 `OSTF_REAPER_WORK` には新しい作業フォルダーを指定します。 `OSTF_CLAP_CAPTURE` にはその `first` フォルダーを、 `OSTF_CLAP_NOTE_TRACE_DIR` に `first/trace`。起動前に両方のフォルダーを作ります。再読込は別インスタンスを起動し、 `OSTF_CLAP_REOPEN=1` に加え、対応する保存先を `reopen` そして、 `reopen/trace` に設定します。採取後はスクリプトが各試験インスタンスを閉じます。

```sh
python examples/sdk/tools-editing/check_clap_channel_bend.py CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --clap-channel-bend-evidence CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

マトリクスは保持したファイルを使い、保存位置の読取結果、CLAPトレース、PCMを再検証します。ホストとドライバーは、他の検査で使用したSDKの版と区別して記録します。保存済みプロジェクトはハッシュ付きの資料として保持し、オフライン検証ではDAWが書き出した保存位置を読みます。

REAPER 7.86 x64では、重なった2つのA4と3つのPitch Bendが、保存されたMIDI位置でCLAP入力に届きました。要求した4680、4520フレームはホストで量子化され、最初のノート終了は4675、ベンドのリセットは4500フレームに保存されました。受信側はMIDIチャンネル3に固定レンジの±2半音を適用し、チャンネル2は元の音高を保ちました。デバイス出力前に採取したステレオFloat32の10000フレームは、再読込後もバイト単位で一致しました。2声の数式による参照との最大誤差は1.31e-8で、許容差は2e-7です。検証対象はMIDI 1.0のチャンネル単位のベンドです。CLAPネイティブのTuning、MIDI 2.0の実行、MPEゾーンの交渉は別途検証します。

<a id="check-for-pitch-expression-loss-between-saving-and-playback"></a>
#### 保存から再生までの音程表現の欠落を調べる

同じA4の2音と3点のベンドを1つのMIDIファイルにまとめます。別のDAWに取り込み、イベント採取付きの参照音源を順に割り当て、保存後に別プロセスでもバウンスします。再検証では各プロジェクトを入力と照合し、受信側ごとに初回と再読込後のトレースとPCMを比較します。

```sh
python examples/sdk/check-clap-bend-delivery-contrast.py --write-midi bend.mid
python examples/sdk/check-clap-bend-delivery-contrast.py CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --clap-bend-delivery-contrast CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

マトリクスには元のMIDI、保存時と再読込時のプロジェクトを各2件、CLAPトレース4件、書き出したWAV4件を保持します。対応記録には、データの保持、ノートを指定した再生で観測した欠落、ネイティブTuningの未検出をそれぞれ記録します。検査の合格は、保持した記録から同じ結果を再現できたことを示します。

Windows x64のTransit 0.7.6では、MIDI位置、チャンネル、ベンド値が保存されました。プラグイン入力では両方ともチャンネル1に集約され、Note Offの順序と位置が変わりました。MIDI対応の受信側には3点のベンドが届き、ネイティブCLAPの受信側には対応するノートIDが届きましたが、Tuningは届きませんでした。各音源のPCMは再読込前後でバイト単位に一致しました。ホストはこの対照例を使い、プロジェクトの保持と演奏中のノートや表現の配信を個別に検証できます。

<a id="verify-addressed-tuning-against-the-clap-transport"></a>
#### ノート単位のTuningをCLAPの再生位置で検証する

2音を使ったスコア試聴には、トレース採取を有効にしたネイティブノート受信音源を使います。CLAPの生トレース、ステレオFloat32 PCM、採取開始時のアクティベーションフレームを渡してください。検証器はプロジェクト位置とコールバック内の位置を照合し、Note OnでホストのノートIDを対応付け、半音単位のTuningと2音それぞれの発音・消音を検証します。再読込後の採取記録を渡す場合は、両方のイベントとPCMが同じ検証に通る必要があります。再読込後にホストが別のノートIDを割り当てても照合できます。

```sh
python examples/sdk/check-clap-transport-tuning.py examples/sdk/stacked-tuning.ostf TRACE.json AUDIO.f32le --bend-range 6 --trace-origin FRAME
python examples/sdk/check-clap-transport-tuning.py examples/sdk/stacked-tuning.ostf FIRST.json FIRST.f32le --bend-range 6 --trace-origin FIRST_FRAME --reopen REOPEN.json REOPEN.f32le --reopen-origin REOPEN_FRAME
```

スタンドアロン参照ホストから正しく配信されたトレースを取得でき、測定の準備を確認できます。DAW固有のノート表現編集を検証するには、そのDAWで編集・保存したプロジェクトを開き直し、そこで採取した記録が必要です。

有限反復の素材を準備・検証するときはPerformance PlanのIDを指定します。参照実装は解決後のVisit順に従い、各ソース範囲の記譜テンポから累積時間を求め、最後に音声フレームへ丸めます。同じ記譜ノートでも演奏回ごとに固有のネイティブIDを持ちます。この例はソース範囲が明示された固定Visitを扱い、途中で切れるノートは拒否します。

```sh
python examples/sdk/prepare-vst3-score-tuning.py examples/sdk/stacked-tuning-repeat.ostf SCHEDULE.bin --bend-range 6 --performance-plan repeat
CLAP_HOST NATIVE_NOTE_CLAP --sine-native-score-tuning SCHEDULE.bin > OUTPUT.json
python -c "import json,struct; pcm=json.load(open('OUTPUT.json', encoding='utf-8-sig'))['pcm']; open('AUDIO.f32le','xb').write(struct.pack('<%sf' % len(pcm), *pcm))"
python examples/sdk/check-clap-transport-tuning.py examples/sdk/stacked-tuning-repeat.ostf TRACE.json AUDIO.f32le --bend-range 6 --performance-plan repeat
```

第2回のVisitは6600フレームで始まります。音程変化は10200、10800、11120フレームで第2回のノートに届きます。参照ホストでは2種類のブロック分割で4音すべての終了を計測します。第1回のIDを指すトレースを渡すと、第2回のVisitとPerformance Tickを示す診断が返ります。

同じ有限Visitのスケジュールを、参照アダプターの状態として2つのDAWで保存できます。ペアの採取設定には `"performancePlanId": "repeat"` を含めます。オフライン再検証では、各DAWで保存したスケジュール、VST3イベント、再読込前後のPCMを確認します。直接CLAPに渡した経路との比較では、同じPCMと4件のNOTE_ENDも検証します。

```sh
python examples/sdk/replay-vst3-score-tuning.py PAIR --pair
python examples/sdk/check-clap-score-tuning.py PAIR --verify CLAP_CAPTURE
```

受入試験のZIPには、2ホストの採取記録、直接CLAPとの比較、検証スクリプト、公開済みPython wheelをまとめられます。作成時にwheelを公開時の記録と照合し、オフラインで再検証してから書き出します。同梱のREADMEに、隔離したPython環境で実行するコマンドを記載しています。

```sh
python tools/package_tuning_acceptance.py PAIR CLAP_CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Tuning-Acceptance.zip
```

<a id="measure-heap-and-io-in-the-vst3-reference-callback"></a>
### VST3参照コールバックでヒープとI/Oを測る

Portable DSPのDebug版をインストールして処理試験を有効にし、VST3モジュールと参照ホストを同じ共有MSVC Debug CRTでビルドします。試験を成立させるには、モジュールの確保・解放と校正用の同期読み取りを検出できる必要があります。重なったノートを繰り返し処理したPCMを照合し、VST3の処理呼び出しだけを計測します。

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build-vst3-debug -DCMAKE_PREFIX_PATH=PORTABLE_DSP_DEBUG_INSTALL -DVST3_SDK_ROOT=VST3_HEADERS_ROOT -DPORTABLE_DSP_VST3_PROCESS_CHECK=ON
cmake --build build-vst3-debug --config Debug
ctest --test-dir build-vst3-debug -C Debug --output-on-failure
```

Windows x64の参照ホストで1,586回のVST3処理を計測しました。共有CRTの確保・解放とプロセスI/Oはいずれも0件でした。オフラインモードでは48 kHz・257フレーム、リアルタイムモードでは44.1 kHz・509フレームを使いました。対照は確保・解放を各5件、同期読み取りを1件検出しました。この試験は参照ホストと共有CRTが対象です。音声機器を使ったスケジューリング、カーネル待機、ほかのメモリー管理手段は別途検証します。

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480 --saved-notes SAVED_PROJECT OBSERVATION.json
```

```json
{
  "format": "OSTF-DAWSavedStackedNotes-1",
  "hostBuild": "Receiver version, OS and architecture",
  "projectIdentity": {"sha256": "PROJECT_SHA256", "byteLength": 10000},
  "sampleRateHz": 48000,
  "exports": {
    "stacked": {"sha256": "STACKED_SHA256", "byteLength": 192116},
    "reopened": {"sha256": "REOPENED_SHA256", "byteLength": 192116}
  },
  "notes": [
    {"pitch": 69, "channel": 0, "startFrame": 0, "endFrame": 4800, "instanceId": "voice", "noteId": "a"},
    {"pitch": 69, "channel": 1, "startFrame": 2400, "endFrame": 7200, "instanceId": "voice", "noteId": "b"}
  ]
}
```

Windows x64の受信ホストでは、先のノートを離すと二つの発音が終了しました。MIDIチャンネルを分けても、保存後の再読込とWASAPIのプロセス収録でも同じ結果でした。別インスタンスの対照は最大絶対誤差7.46 × 10⁻⁹で合格し、再読込後もサンプルが完全に一致しました。ゲイン0.5のネイティブプリセットを保存し、0.75に変えてから復元しました。復元した状態バイトと再読込後の波形は保存したプリセットと一致しました。同一インスタンスでのノートID維持は独立ホストでの実証が残っています。

最初のノートだけに、フレーム3600で線形比32 ÷ 127のネイティブCLAP Volumeを送ります。このサイン波音源は変更を即時に適用し、リリース中も維持します。プロジェクトの保存前と再読込後に表現付きの演奏を書き出します。判定ツールは二つのソロ波形を使い、指定フレームから最初のノートだけを減衰させた期待結果と照合します。イベントの欠落、両方のノートへの適用、対象外のノートへの適用を検出できます。スコアのプレッシャーを音源ごとのゲインに変換する方法はアプリが決めます。

```sh
python examples/sdk/tools-editing/render_stacked_note_reference.py DSP_LIBRARY REFERENCE
python examples/sdk/tools-editing/check_stacked_note_daw.py REFERENCE/first.wav REFERENCE/second.wav REFERENCE/stacked.wav REFERENCE/stacked-block509.wav --first-off 4800 --second-off 7200 --release 480 --expression-wavs REFERENCE/expressed.wav REFERENCE/expressed-block509.wav --expression-frame 3600 --expression-ratio 0.25196850393700787
```

参照生成ツールは既存のC ABIを257フレームと509フレームのブロックで呼び出します。Windowsでは二つの表現付きWAVがサンプル単位で完全一致し、期待するゲインとの最大誤差は7.46 × 10⁻⁹でした。このWAVはオフライン比較の参照です。DAWの保存・再読込は別途検証します。 [参照WAV生成ツール](../../../../examples/sdk/tools-editing/render_stacked_note_reference.py)

<a id="replay-auv3-gain-automation-at-a-tempo-boundary"></a>
### テンポ境界をまたぐAUv3ゲインのオートメーションを再検証する

AUv3のオフライン参照試験では、保存済みのOSTFP、プローブの識別情報、2つの新規プロセスが48 kHzで出力したモノラルFloat32 PCMを保存します。再読込時にScoreとProductionのレーンからゲインの各点を読み直します。2つの512フレームブロックにわたり、フレーム256、511、512、768でゲインを切り替えます。試験は2つの出力を取り、別インスタンスのPCMと、ブロックごとのゲインの読み戻しも確認します。PCMから直前のゲインを1サンプル延長した対照を作り、フレーム512で拒否されることを確認します。対象は試験用のAUv3ゲイン実装です。

```sh
xcrun clang++ -std=c++17 -fobjc-arc -Wall -Wextra -Werror examples/sdk/tools-editing/au_parameter_tree_probe.mm -framework AudioToolbox -framework AVFoundation -framework Foundation -o AU_PROBE
python examples/sdk/tools-editing/check_au_timed_evidence.py AU_EVIDENCE --capture --probe AU_PROBE
python examples/sdk/tools-editing/check_au_timed_evidence.py AU_EVIDENCE
```

収録はmacOSで実行します。最後のコマンドは保存済みの証拠をオフラインで検証し、SDKをインストールした他のOSでも使えます。プローブの識別情報も検証する場合は、プローブ指定オプションでコンパイル済みファイルを渡します。

<a id="check-an-independent-hosts-sidechain-export"></a>
### 独立ホストが書き出したサイドチェイン音声を照合

ステレオの主入力とモノラルの検出信号をFloat32 WAVとして生成します。元のOSTFPに保存したグラフは、検出信号を同じレベルのままコンプレッサーの左右へ複製します。2つのWAVをフレーム0に読み込み、振幅1を超える検出信号も含めてサンプル値を保持し、保存グラフの設定を使います。ステレオ出力を正確に257フレーム書き出します。次にホストで保存して開き直し、再度書き出します。最後に配線とコンプレッサーを有効にしたまま検出信号だけを無音にして、3回目を書き出します。書き出しにはFloat32またはパック形式のPCM24を使います。

```sh
python examples/sdk/tools-editing/check_prepared_sidechain_host.py artifacts/native-preflight/native-preflight.ostfp DSP_LIBRARY artifacts/sidechain-wave prepare
python examples/sdk/tools-editing/check_prepared_sidechain_host.py artifacts/native-preflight/native-preflight.ostfp DSP_LIBRARY artifacts/sidechain-wave compare ACTIVE.wav REOPENED.wav SILENT_DETECTOR.wav HOST_PROJECT "Host version, OS and architecture"
```

照合器は保存グラフに対する基準素材を再生成し、サンプルレートとフレーム数の一致を確認します。書き出しごとに最大サンプル誤差と、誤差が2⁻²²を最初に超えた位置を報告します。提出されたホストのプロジェクトはハッシュを記録します。ホストの識別情報と収録条件は作業者の申告です。既存のSDKとC ABIを使うオフラインPCMの受入試験例です。

無効な書き出しやPCMの不一致には、診断コード、収録の種別、JSON Pointer、原因が付きます。1つの収録に問題があっても、他の比較結果は確認できます。

<a id="native-processor-acceptance"></a>
### ネイティブ処理の受入試験

共有ライブラリーは次のオプションでビルドします。 `PORTABLE_DSP_BUILD_C_API=ON` 生成したライブラリーのパスを実行時に指定します。ストリームを準備する前に、ABI 1とゲイン、遅延、バイクワッドの能力を照会します。既存のC関数とPythonサンプルを使うため、同じ能力を宣言する過去のABI 1バイナリーにも使えます。 [ネイティブ再実行のスクリプト](../../../../sdk/portable-dsp/examples/c-api/check_adoption_native.py)

```sh
python sdk/portable-dsp/examples/c-api/check_adoption_native.py PATH_TO_SHARED_LIBRARY examples/sdk/adoption-vectors.json
```

44.1 kHzと48 kHzで、一括、不均等な分割、1フレーム刻みのFloat32出力をバイト単位で照合します。ネイティブのゲイン反転で生じる2つの負のゼロは試験素材に記載しています。リセットして再実行し、上限を超えるブロックを拒否しても呼び出し元のバッファーと後続の出力が保たれることを確認します。ディレイのフレーム数とバイクワッドの係数は固定です。報告にはライブラリーのハッシュと実行環境を記録します。この試験ではネイティブ処理のPCMを照合します。OSTFP検証と遅延メタデータは上のグラフ試験で確認します。

WASAPIの再検証ではQPC記録から2つの処理時間の基準を計算する。DSP処理時間は、クライアントのサンプルレートで換算した送出フレームの長さと照合する。キューの推定余裕は、キューにあるフレームの長さから、パディング取得開始からバッファーを送出するまでの時間を引いて求める。空キューと、DSPが予算内でもキューの警告が出たブロックを分けて報告する。生成PCMは送出前に検証し、デバイスには無音として送出する。実際のアンダーランや可聴信号の連続性は別途検証する。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_deadlines.py WASAPI_EXE DSP_DLL OBSERVATION_JSON
```

同じ実行の処理時間とPCMの連続性を比較するには、48 kHzのステレオマーカーを収録し、Float32ファイルとレポートを照合します。送出を遅らせる対照は別フォルダーで実行します。通常試験はマーカーの全96,000フレームと前後のガードを確認します。対照は、意図的な送出停止が該当ブロック付近でサンプル差を生むことを確認し、その前後のハードウェアクロックを記録します。プロセスループバックはWindowsのミックスを計測します。物理出力には別途収録が必要です。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL MARKER_DIR --sample-rate 48000 --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL CONTROL_DIR --sample-rate 48000 --observe-device-clock --stall-control
python sdk/portable-dsp/examples/c-api/check_wasapi_deadlines.py WASAPI_EXE DSP_DLL MARKER_DIR/report.json --marker-pcm MARKER_DIR/capture.f32le
python sdk/portable-dsp/examples/c-api/check_wasapi_deadlines.py WASAPI_EXE DSP_DLL CONTROL_DIR/report.json --marker-pcm CONTROL_DIR/capture.f32le
```

オプションの受入ZIPには両方の収録、測定に使ったWindows用プローブとDLL、Pythonの再検証手順を収録します。再検証はバイナリを読み取ってハッシュを照合するため、別のOSでも音声機器を開かずに実行できます。通常試験と対照を逆順に指定すると、梱包は拒否されます。

```sh
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --wasapi-marker-evidence BINARIES_DIR MARKER_DIR CONTROL_DIR
```

モノラルのサイドチェインを持つコンプレッサーでは、通常試験と対照で同じ試験グラフを選びます。入力はステレオのパルス列です。検出入力は127フレーム周期で繰り返し、各周期のフレーム37から90までパルスの振幅を半分にします。Pythonの参照比較では、振幅が変化しないパルスも含め、すべてのパルスの位置と振幅を確認します。上記の時間計測と梱包のコマンドに、サイドチェインの収録先を指定してください。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL SIDECHAIN_DIR --fixture mono-sidechain-compressor --sample-rate 48000 --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL SIDECHAIN_CONTROL_DIR --fixture mono-sidechain-compressor --sample-rate 48000 --observe-device-clock --stall-control
```

共有モードのレート変換で収録サンプルが変化した場合、完全一致の照合は、観測記録、収録PCM、最初の差を不一致の証拠として保持します。再検証では、報告された差を元の収録から照合します。オプションを指定すると、同じ試験グラフの通常試験と送出遅延の対照に、この不一致記録を加えて梱包できます。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL CONVERTED_DIR --verify-mismatch
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --wasapi-marker-evidence BINARIES_DIR SIDECHAIN_DIR SIDECHAIN_CONTROL_DIR --wasapi-mismatch-evidence CONVERTED_DIR
```

Windowsのインストール済みC ABI DLLでは、ゲイン・バイクワッド・ディレイを直列につないだ16回のコールバックを独立したステレオPCM参照値と照合した。48と96 kHzの両方で、各ブロック分割がゲインランプをまたぎ、フィルターの残りの信号も保持した。検出対照を確認した共有Debug CRTで確保・解放は0件、処理中のプロセスI/Oカウンターの増分も0件だった。計測の対象は単体試験のプロセスで、他のアロケーター、スレッド待機、DAWのスケジューリングは別途検証する。

Windowsの別の待機チェーン試験では、インストール済みC ABIの同じ直列処理を1回につき32,768ブロック連続で動かし、呼び出しスレッドを観測した。反復5回すべての校正で既知のミューテックスとその所有者を検出した。処理中の観測115点で待機や不明状態はなく、最終PCMは全回で期待値と一致した。別スレッドの観測器はWindowsが対応する待機チェーンを観測する。対象は観測時点であり、デバイスの締切や、短い待機・非対応の待機の有無は別途確認する。

受入ZIPは、Windowsで採取したこの記録を観測行から再検証できる。梱包前に元のCTestログ、待機を挿入した対照ログ、DLLのハッシュを計測結果と照合する。そのうえで端末固有のパスを除いた観測行とDLLの識別情報を保存する。再検証ではWindowsの観測器を起動せずに、観測件数、検出の校正と対照の拒否を再計算できる。

```sh
python examples/sdk/check_portable_dsp_wait_chain.py stage STAGED MEASUREMENT_JSON REPEAT_LOG CONTROL_LOG PORTABLE_DSP_C_DLL
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --dsp-wait-chain-evidence STAGED
```

追加 `--sidechain` を付けると、インターリーブ形式のコンプレッサーの外部サイドチェインを試験します。しきい値0 dB、レシオ2で、振幅4のモノラル検出信号はステレオの主信号を半分にします。2通りの分割で出力を照合し、検出信号と主信号に同じバッファーを渡すと拒否することを確認します。 [コンプレッサーのポートとパラメーター](../sdk/portable-dsp/README.md#c-abi-compressor-sidechain)

ビルドオプション `PORTABLE_DSP_BUILD_TESTS=ON` を指定すると、準備済み処理のヒープ試験を実行できます。メモリー確保のカウンターはC++テストプロセス内の試験範囲を測定します。リアルタイムの適合には、実ホストでのコールバック時間、I/O、連続再生の観測も必要です。

```sh
ctest --test-dir BUILD_DIRECTORY -C Release -R "^portable_dsp_prepared_heap$" --output-on-failure
```

CLAP参照アダプターはOSTFPを保存し、別プロセスで開き直します。結果の記録で、復元した設定、経路、PCMを照合します。コールバックの計測ではブロック周期を超えた呼び出しを数えます。この件数とPCMの一致を別々に示し、サンプルレート、ブロックサイズ、ホストのビルドを記録します。 [CLAPの保存・再読込・時間計測手順](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

48 kHzのWindows x64参照ホストで、ブロックサイズごとにCLAPと直接DSPを各20,000回計測し、Float32の出力が一致することを確認しました。64フレームではCLAPで4回、直接DSPで6回、ブロック周期を超えました。1024フレームでは両経路とも今回の観測で超過はありませんでした。音声デバイスを使わず、呼び出し元スレッドで計測しました。

<a id="observe-a-windows-audio-endpoint"></a>
### Windowsの音声出力で処理を観測する

MSVCとWindows SDKを使い、インストール済みPortable DSP C ABIに対して任意のWASAPI例をビルドします。ゲイン、2タップの平均化フィルター、3フレームの遅延はストリーム開始前に準備します。出力バッファーごとにサンプルを照合した後、無音フラグを付けて送信するため、試験音は聞こえません。

CLAP例は同じ固定グラフをステレオFloat32のポートで処理します。各チャンネルにゲイン0.5、2タップの平均化、3フレームのディレイを順に適用します。振幅0.5のインパルスに対し、フレーム3と4に振幅0.125が出力されます。テールは4フレームで、3フレームのずれは信号に含まれます。リセットはフィルターとディレイの履歴を消去します。有効化時に最大65,536フレーム分の作業バッファーを確保します。調整パラメーターやプロジェクト形式への依存はありません。

次の手順で [CLAP例のビルドを構成](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)し、グラフをビルドして試験します。参照ホストは44.1と48 kHzの両方で、一括処理と分割したインプレース処理を同じインパルスで照合します。独立検証器を指定した場合は同じCTestから動きます。

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_basic_graph_clap portable_dsp_clap_test
ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_basic_graph --output-on-failure
```

受け側のDAWでは、ステレオトラックにモジュールを挿入し、適用前後のインパルスを同じサンプルレートと位置で比較します。再生PCMは受け側のDAWプロセスから収録して確認します。コールバック時間、メモリー確保、ブロッキングI/Oは個別に記録します。 [CLAPグラフのソース](../../../../sdk/portable-dsp/examples/clap/basic_graph_plugin.cpp)

新しい2ホストの記録をコールバック中の活動を許さない条件で確認すると、拒否時に最初の観測区間の位置とカウンター値を返します。プロセス全体のI/Oカウンターから活動があった時間帯は分かりますが、活動元のスレッドは特定できません。

<a id="measure-the-clap-callback-on-a-windows-endpoint"></a>
### Windowsの出力デバイスでCLAPコールバックを計測する

WASAPIサンプルのビルドオプションを有効にし、両方のビルドで同じCLAPヘッダーを指定します。参照ホストはステレオ出力を開き、計算したPCMを照合して無音を送信します。測定区間はCLAPのprocess呼び出しの前後です。入力バッファー準備、出力のコピー、WASAPIへの送信は別の区間です。

```sh
cmake -S sdk/portable-dsp/examples/c-api -B WASAPI_BUILD -DCMAKE_PREFIX_PATH=DSP_INSTALL_PREFIX -DPORTABLE_DSP_BUILD_WASAPI_EXAMPLE=ON -DPORTABLE_DSP_WASAPI_CLAP=ON -DCLAP_INCLUDE_DIR=CLAP_HEADERS
cmake --build WASAPI_BUILD --config Release --target portable_dsp_c_wasapi
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE GRAPH_CLAP REPORT.json --fixture clap-gain-filter-delay --sample-rate 48000 --blocks 300 --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE GRAPH_CLAP REPORT.json --verify
```

ヒープを観測するにはDSPライブラリ、CLAPモジュール、WASAPIプローブを共有MSVC Debug CRTでビルドします。対照試験はモジュールの有効化・無効化で確保と解放を検出します。I/Oの対照試験はストリーム開始前にモジュールから1バイトを読み込みます。WindowsのプロセスI/Oカウンターはコールバック区間の操作を記録します。スレッドの待機を識別するには別途トレースが必要です。

<a id="measure-the-clap-sidechain-with-the-same-endpoint-probe"></a>
#### 同じ出力プローブでCLAPサイドチェインを計測する

サイドチェインのプレビューを読み込み、ステレオの主入力と独立したモノラルの検出入力を使います。ホストは検出入力にバーストと無音を送り、入力サンプルが変わらないことを確認します。CLAPの呼び出しを計測した後、同じしきい値・レシオ・リリースのC ABIコンプレッサーとステレオサンプルを照合します。記録にはプローブ、CLAPモジュール、参照用C ABIライブラリのハッシュを含めます。

```sh
WASAPI_EXE --clap-sidechain SIDECHAIN_CLAP --self-test
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE SIDECHAIN_CLAP REPORT.json --fixture clap-mono-sidechain-compressor --reference-library DSP_DLL --sample-rate 48000 --blocks 300 --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE SIDECHAIN_CLAP REPORT.json --reference-library DSP_DLL --verify
```

```sh
cmake -S sdk/portable-dsp/examples/c-api -B wasapi-build -DCMAKE_PREFIX_PATH=DSP_INSTALL_PREFIX -DPORTABLE_DSP_BUILD_WASAPI_EXAMPLE=ON
cmake --build wasapi-build --config Release --target portable_dsp_c_wasapi
ctest --test-dir wasapi-build -C Release -R portable_dsp_c_wasapi_samples --output-on-failure
wasapi-build/Release/portable_dsp_c_wasapi.exe --blocks 3000
```

サイドチェインモードではリンクコンプレッサーを実行します。独立したモノ検出信号は127フレーム周期で、フレーム37から90が高レベルです。閾値は0 dBFS、比率は2:1とし、アタックとリリースは即時です。高レベル区間では主入力の振幅が全チャンネルで半分になります。無音送信の直前に、出力と読み取り専用の検出信号を照合します。下記のパターンは音声出力なしで2件のサンプル試験を実行します。

```sh
ctest --test-dir wasapi-build -C Release -R 'portable_dsp_c_wasapi_.*samples' --output-on-failure
wasapi-build/Release/portable_dsp_c_wasapi.exe --sidechain --blocks 3000
```

JSONには出力のサンプルレート、バッファー長、システム報告のタイミング、音声クロックの進み、送信フレーム数、出力イベントの最大間隔、処理時間を記録します。パディングが0になった回数はキューの観測値です。処理時間にはサンプルの準備とDSP呼び出しを含めます。証拠を共有する際は機器とドライバーの情報も記録します。サンプルだけの試験は音声出力を必要としません。既定の出力がない場合やミックス形式が対応外の場合は未実施と報告します。

[WASAPI試験のソース](../../../../sdk/portable-dsp/examples/c-api/wasapi.cpp)

<a id="bind-clap-endpoint-observations-to-a-saved-graph"></a>
#### CLAPの端末観測を保存グラフに結び付ける

端末観測に使った観測器、CLAPモジュール、C ABI参照ライブラリを指定します。事前判定は3つのバイナリの識別情報に加え、処理の種類、クライアントレート、チャンネル数を照合します。合格の範囲は参照端末で、独立ホストの適合確認は別途行います。

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id GRAPH_ID --processor mono-sidechain-compressor --library DSP_DLL --client-rate 48000 --endpoint-probe PROBE --endpoint-report CLAP_REPORT.json --endpoint-clap-module SIDECHAIN_CLAP --require-rate-preserving-endpoint --require-reference-callback
```

<a id="verify-the-loaded-wasapi-library-and-endpoint-observation"></a>
### WASAPIでロードしたライブラリーと測定結果を照合する

Windowsの参照プローブは、音声エンドポイントを開く前に、プロセスが実際にロードしたDLLのパス、ABI、試験に必要な能力を確認します。ラッパーはホストとDLLの識別情報を保存し、処理時間がブロック自体の音声時間を超えたかを記録します。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL observation.json --fixture mono-sidechain-compressor
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL observation.json --verify
```

再照合ではバイナリーのハッシュと、保存された時間計測の判定を確認します。参照プローブは送信前のPCMを確認し、エンドポイントには無音を送ります。メモリー確保、ブロッキングI/O、独立したホストでの試験はリアルタイム適合の確認に残っています。

任意のヒープ観測を使う場合は、DLLとWASAPIの例をどちらもMSVCの動的デバッグCRTでビルドします。プローブはまず、ディレイの準備と破棄でDLLのメモリー確保と解放を検出できることを確認します。その後、レンダースレッドのDSP処理中に観測された確保、再確保、解放を数えます。件数の対象はこのデバッグCRTの経路です。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py DEBUG_PROBE DEBUG_DLL heap-observation.json --fixture mono-sidechain-compressor --observe-heap
```

<a id="measure-render-submission-separately-from-dsp"></a>
#### DSP処理とバッファー提出の時間を別々に測る

QPCトレースを有効にすると、検査器は各ブロックの処理再開時刻、キュー残量の問い合わせ開始時刻、提出完了時刻、キューに残っていたフレーム数を記録します。処理再開から提出完了までの99パーセンタイルと最大値を算出します。キューが空だった回と、非空キューの推定残り時間を提出までに使い切った回を分けて数えます。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL submission.json --sample-rate 48000 --blocks 6000 --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL submission.json --verify
```

キュー残量の推定には、サンプル照合やWASAPIへの提出など、ホスト側の処理も含まれます。DSPの分析には短い処理区間の記録を使えます。この推定だけでは、デバイスのアンダーランやリアルタイム動作の保証は判定できません。 [WASAPIのキューの仕組み](https://learn.microsoft.com/en-us/windows/win32/coreaudio/rendering-a-stream)

<a id="match-render-warnings-to-windows-audio-engine-events"></a>
#### レンダーの警告をWindows音声エンジンのイベントと照合

同じ無音出力試験中にMicrosoft-Windows-Audioプロバイダーを記録します。試験ごとに新しいトレースセッションとファイルを使い、トレースを開始できる権限のあるシェルで実行します。

```powershell
$session = 'OSTF-WasapiAudioCheck'
logman create trace $session -p Microsoft-Windows-Audio 0x0600000000000000 0x5 -ct perf -o engine.etl -ets
if ($LASTEXITCODE -ne 0) { throw 'Trace did not start' }
try {
  python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL submission.json --blocks 1800 --trace-windows
  if ($LASTEXITCODE -ne 0) { throw 'Endpoint check failed' }
} finally {
  logman stop $session -ets
}
tracerpt engine.etl -o engine.xml -of XML -rts
tracerpt engine.etl -summary engine-summary.txt
python sdk/portable-dsp/examples/c-api/check_wasapi_engine_trace.py PROBE DLL submission.json engine.xml engine-summary.txt correlation.json
```

検査器はクライアントへの処理通知を用いて、試験プロセスを音声エンジン内の1つのオブジェクトに紐づけます。生のQPCクロック、報告された欠落、2つのtracerpt出力での対象イベント件数を照合します。同じオブジェクトのグリッチ・ドロップを提出区間に対応づけます。キュー警告が出ても、対応するイベントが見つからない場合があります。音の連続性はレポートで未検証とします。 [tracerptのオプション](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tracerpt)

<a id="compare-the-process-loopback-waveform"></a>
#### プロセスループバックの波形を照合

この任意のWindows試験では、2秒間の小さな照合信号をゲイン・フィルター・ディレイに通します。Windowsのプロセスループバックから試験プロセスの音声だけを取得します。48 kHzステレオの共有出力を使い、照合信号の前後にある短い無音も含めて、両チャンネルをサンプル単位で比較します。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL marker-capture
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL marker-capture --verify
```

レポートには取得したフレーム数、不連続とタイムスタンプのフラグ、提出時刻、バイナリのハッシュを記録します。検証対象は取得したプロセスのミックスです。物理出力と実DAWのコールバックには別途測定が必要です。通常の出力試験では引き続き無音を提出します。 [Windowsのアプリケーションループバック取得](https://learn.microsoft.com/en-us/samples/microsoft/windows-classic-samples/applicationloopbackaudio-sample/)

<a id="compare-an-intentional-buffer-stall-with-captured-samples"></a>
#### 意図的に提出を遅らせて取得サンプルを照合

検出器を確認するには `--stall-control` を指定し、新しいディレクトリで照合信号の試験を実行します。第80ブロックの提出だけを一度保留し、その間もループバックの取得を続けます。キューが空になり、予定したブロックの境界付近で最初のPCM差が出ることを確認します。それより先に差が出た試行は拒否します。試験のために意図的な遅延を入れます。

```powershell
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL stall-capture --stall-control
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL stall-capture --verify
```

同じ試行を比較するには、前の手順に従って照合信号の試験中にWindowsの音声トレースを取得します。保存したレポートとFloat32ファイルを音声エンジンの検査器に渡します。検査器は試験プロセスに紐づく再生とキャプチャーの両方のオブジェクトを対象にし、対象イベントとPCMの比較結果を別々に報告します。

```powershell
python sdk/portable-dsp/examples/c-api/check_wasapi_engine_trace.py PROBE DLL stall-capture/report.json engine.xml engine-summary.txt correlation.json --marker-pcm stall-capture/capture.f32le
```

<a id="observe-hardware-position-and-loopback-pcm-in-one-run"></a>
#### ハードウェア位置とループバックPCMを同じ実行で観測

このオプションは、音声を送信したウィンドウごとにWASAPIデバイスクロックを1回記録します。照会はバッファの残量を読む前に行い、DSP呼び出しの測定には含めません。記録するのはハードウェアフレーム、100 ns単位のQPCタイムスタンプと呼び出し結果です。検証時は順序を確認し、同じQPC基準で送信ウィンドウと照合します。失敗した照会は件数を記録し、位置の系列から除きます。レポートはデバイス位置、キューの時間とプロセスループバックのPCMを個別に示します。 [Microsoftのデバイス位置リファレンス](https://learn.microsoft.com/en-us/windows/win32/api/audioclient/nf-audioclient-iaudioclock2-getdeviceposition)

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL position.json --trace-windows --observe-device-clock --sample-rate 48000
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL position.json --verify
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL marker-clock --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL stalled-clock --observe-device-clock --stall-control
```

Windows x64の48 kHzの検査では、通常の実行で250回の有効なハードウェア位置を記録し、プロセスループバックの96,000フレームと前後の無音が完全に一致しました。意図的に送信を止めた実行も有効な測定が250回あり、停止区間を越えてハードウェア位置は進みました。パケットの不連続やタイムスタンプのエラーはゼロでしたが、プロセスループバックのPCMは検査音の33,123フレーム目で差が出ました。位置はデバイスの時間を表します。物理出力のサンプルを確認するには別の測定が必要です。

同じオプションで、検査プログラムはループバックの全パケットについて、コピー先のフレーム位置、長さ、フラグ、QPC時刻も記録します。チェッカーはパケット内の位置を使って、最初の検査パルス、または停止対照で最初に異なったPCMサンプルのQPC時刻を推定します。その前後の最も近いハードウェア位置を報告し、片側の観測がなければnullを返します。ハードウェア位置は推定時刻を挟む観測値です。PCMの測定点はプロセスループバックです。

48 kHzの送信停止対照では、最初に異なったサンプルの推定QPC時刻が記録された停止区間に入りました。その前後で最も近いハードウェア観測はデバイスの37,920フレームと41,760フレームでした。そのサンプルを含むパケットに不連続フラグやタイムスタンプエラーはありませんでした。保存済みレポートから同じ結果を再現でき、パケット記録の途中や末尾が欠けたケースは拒否されました。

<a id="repeat-the-endpoint-check-at-different-client-sample-rates"></a>
#### クライアントのサンプルレートを変えて共有出力を検証する

参照ホストは44100、48000、96000 Hzをクライアントレートに指定できます。クライアントと共有ミックスのレート、DSP処理ブロックの最小・最大フレーム数を記録します。レートが異なる場合はWASAPIが共有ミックスの形式に変換します。参照ホストは変換前のPCMを照合し、各DSP呼び出しの処理時間をクライアントに渡された実際のブロックの音声時間と比較します。 [WASAPIのストリームフラグ](https://learn.microsoft.com/en-us/windows/win32/coreaudio/audclnt-streamflags-xxx-constants)

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL client-44100.json --sample-rate 44100
```

<a id="observe-io-in-the-dsp-processing-window"></a>
#### DSP処理区間のI/Oを測定する

任意のI/O試験では、各DSP処理区間の前後でWindowsのプロセスI/Oカウンターを取得します。エンドポイント開始前にロード済みDLLを同期読み取りし、カウンターが読み取りを捉えることを確認します。読み取り、書き込み、その他の操作は別々に記録します。カウンターはプロセス全体を対象とするため、増分だけでは呼び出し元スレッドや同期・非同期の区別はわかりません。 [WindowsのプロセスI/Oカウンター](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-io_counters)

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL io-observation.json --fixture mono-sidechain-compressor --observe-io
```

<a id="match-dsp-windows-to-an-external-windows-trace"></a>
#### DSP処理区間をWindowsの外部トレースと照合する

2つの観測オプションで、描画スレッドのQPC区間と音声ストリーム開始前の既知の待機・同期ファイル読み取りを記録します。独立した収集処理は同じQPCクロックにトレースを揃え、収集範囲、消失イベント数、スレッド別区間を渡します。照合処理は実行ファイルとDLLを照合し、両方の対照を要求し、半開区間のDSP処理窓に重なるイベントを数えます。0件の結果は渡されたトレースの範囲に限られます。ETWの収集とデコードは別途行います。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL observation.json --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_trace.py PROBE DLL observation.json trace.json
```

```text
format = "OSTF-Windows-QPC-Spans-1"
clock = "windows-qpc"
frequencyHz, startQpc, endQpc, lostEvents
events[] = {kind: "wait" | "file-io", processId, threadId, startQpc, endQpc}
```

実トレースを使う前に、下の音声機器不要の適合試験を実行します。待機とファイルI/Oの検出、境界だけの接触、別スレッド、対照の欠落、イベント消失、バイナリーの差し替えを確認できます。照合処理はQPC分解能で測れない区間を `unresolvedDspWindows` に数え、測定可能な区間が一つもない観測を拒否します。

```sh
python -B sdk/portable-dsp/examples/c-api/test_wasapi_trace.py
```

<a id="retain-independent-clap-validation-with-sidechain-replay"></a>
### 独立したCLAP検証をサイドチェイン再現と一緒に保存する

OSTFPのサイドチェイン再現で使用するモジュールを、指定版のclap-validatorでも検証します。記述子、ブロック長とサンプルレートを変えた処理、リセットと再有効化、パラメーターイベント、状態の復元を確認します。必須ケースはすべて合格が必要です。検証ツールとモジュールのダイジェスト、元の結果、任意試験を省略した理由を保存します。

```sh
python examples/sdk/tools-editing/verify_clap_sidechain_distribution.py CLAP_HOST SIDECHAIN_MODULE artifacts/sidechain-evidence --host-build HOST_BUILD --validator CLAP_VALIDATOR
python examples/sdk/tools-editing/clap_validator_evidence.py CLAP_VALIDATOR artifacts/sidechain-evidence/sidechain-replay/reference-binaries/module artifacts/sidechain-evidence/independent-clap-validator --verify
```

参照再現では宣言された検出経路を確認し、OSTFPを保存して再読込した後のPCMを照合します。独立検証ツールではモジュールのライフサイクルとネイティブ状態を確認します。これらの観測は、製品DAWでの試験と音声デバイスのタイミング測定と個別に記録します。

x86-64のサイドチェインアダプターは、DSPの処理中に非正規化数の入力値とアンダーフローした値をゼロとして扱います。試験では、呼び出し側のホストでこのゼロ化を無効にして16ブロックを連続処理します。出力がゼロになり、主入力と検出入力のバイト列を保持でき、呼び出し側の浮動小数点設定が復元されることを確認します。ブロック後半の検出入力に非有限値がある場合は、両方の出力を保持し、呼び出し側の設定を復元します。

独立validatorの測定区間には、音声スレッドの準備、入力バッファーの生成、処理が含まれます。タイミングの合否は引き続き必須です。警告や失敗で終了した場合、Windows CIは調査用のJSONと標準エラーを保持します。すべての必須試験に成功した場合に合格の証跡を生成します。 [validatorの計測コード](https://github.com/free-audio/clap-validator/blob/152b982/src/tests/plugin_instance/processing.rs#L157-L206)

x86-64参照ホストでCLAPの処理コールバックだけを計測できます。計測前にステレオ主入力とモノラル検出入力のバッファーを用意し、1行につき2万ブロックを処理します。2巡目では正規化数と非正規化数の順序を反転します。PCMと浮動小数点設定の復元を確認し、経過時間と音声ブロックの周期を超えた回数をCSVに出力します。

```sh
CLAP_HOST SIDECHAIN_MODULE --sidechain-denormal-benchmark 48000 256
CLAP_HOST SIDECHAIN_MODULE --sidechain-denormal-benchmark 44100 64
```

ネイティブ圧縮器は、検出エンベロープが既存の計算下限以下の間、ブロック内で同じゲインを再利用し、曲線が変わると再計算します。PCMと呼び出し側の浮動小数点設定も照合します。Windows x64の参照試験1回では、48 kHz・256フレームの非正規化数入力の処理中央値が13.9 µsから6.2 µsになりました。同じ測定で処理期間を超えたブロックもありました。独立バリデーターは別の必須検査です。

Gain CLAPの例では、ゲイン処理中に同じ浮動小数点の保護処理を使います。ホスト試験では正負のサブノーマル入力を確認し、処理が成功した場合と拒否された場合の両方で、呼び出し元の浮動小数点設定が元に戻ることを検証します。

保存済みグラフの再現には、同じリリースのPythonとJavaScriptのSDKを使います。JavaScriptは音声を処理したプロセスで読み込んだ版を報告します。再現ツールは音声の一致を判定する前に、その版をPythonが読み込んだSDKの版と照合します。ネイティブ再生はC ABIの版とライブラリのハッシュを個別に報告します。

<a id="check-sidechain-wav-exports-from-another-host"></a>
### 別のホストのサイドチェインWAVを書き出して照合する

検証済みのネイティブ検出再現から、ステレオの主入力とモノの検出入力のWAVを準備します。アーカイブ、機器の状態、サンプルレート、正確なフレーム数、コンプレッサー設定を記録します。Windowsの配布検証では、この素材と参照ホストのWAVを別々に保存します。

受信側ホストで両方のWAVをフレーム0に配置します。ステレオの主入力をエフェクトの主入力ポートへ、モノの検出信号を検出ポートへ、ユニティゲインで接続します。指定どおりの範囲とサンプルレートで、処理済みのステレオ主出力だけをFloat32またはパックされたPCM24のWAVに書き出します。タイムストレッチ、ノーマライズ、ディザーを無効にします。

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py prepare NATIVE_DETECTOR_REPLAY artifacts/daw-wave
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave HOST_EXPORT.wav --host-name HOST --host-build BUILD
```

チェッカーは入力素材を元のネイティブ再現と照らし合わせ、左右のサンプルを順番に比較します。最大絶対誤差と、最初に差が出たフレームおよびチャンネルを報告します。サンプルレートやフレーム数が異なる場合は拒否します。検証対象は書き出されたPCMです。書き出しの経路を示すため、ホストのプロジェクトとルーティングの記録も保存します。

保存と再読込の受入試験では、検出ルートを有効にして書き出し、DAWプロジェクトを保存して閉じます。開き直して再度書き出し、検出ルートだけを無効にした状態でもう一度書き出します。追加の2ファイルを下記のオプションで渡します。最初の2つは処理済みの参照音声、対照用は同じ素材の未処理の主入力と一致する必要があります。レポートには各WAVの識別情報と最初の差分が個別に記録されます。

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav
```

Windowsの配布検証では、48 kHzと44.1 kHzの両方で、検出ルート有効時、再読込後、無効時の参照WAVを用意します。検出ルートを無効にした際、保存済みOSTFPの変更がルートの有効フラグとProduction文書のダイジェストに限られることを確認します。

再生を確認する場合は、受け側のプロセスを試験素材と同じレートのステレオFloat32 PCMとして収録します。収録記録と、素材のフレーム0に当たる収録フレームを指定します。検証器はパケットの連続性とPCMのバイト数を確認し、指定区間を処理済み参照と比較します。コールバック時間とメモリー確保は個別に記録します。

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav --playback-pcm LIVE.f32le --playback-receipt CAPTURE.json --playback-start-frame START
```

<a id="verify-the-saved-detector-route-and-imported-media"></a>
#### 保存した検出経路と取り込んだ素材を照合する

3種類の書き出しとプロセス再生の記録に加え、保存したホストプロジェクトの経路宣言を指定する。元のアーカイブ、デバイス、状態、経路の識別子を照合し、ホストに取り込まれた本線ステレオと検出用モノラルを準備済みの入力波形と比較する。保存プロジェクト、実行ファイル、DSPモジュールはハッシュで結び付ける。本線を自己キーにする指定や検出元の取り違えは拒否する。

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY DAW_FIXTURE ACTIVE.wav \
  --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav \
  --saved-project NATIVE_PROJECT --routing-record ROUTE.json --playback-pcm LIVE.f32le \
  --playback-receipt CAPTURE.json --playback-start-frame START \
  --bind-route IMPORTED_PROGRAM.wav IMPORTED_DETECTOR.wav HOST_EXE PROCESSOR_MODULE
```

識別オブジェクトではbyteLengthにバイト長、sha256にSHA-256を記録する。保存したプラグイン状態には、デコード後のバイト列に対する同じ形式の識別値を使う。

| Field | 記録する内容 |
| --- | --- |
| format | OSTF-Sidechain-DAW-Route-1 |
| source | 照合済みOSTFP観測のarchive識別値、programChannelId、detectorChannelId、routeId、deviceId、portId、pluginId |
| savedProject, pluginState | 保存したネイティブプロジェクトと紐付いたDSP状態の識別値 |
| binaries, hostMedia | hostExecutable、processorModuleと、program、detectorの各WAVの識別値 |
| hostRoute | ホスト識別子の文字列programTrackId、detectorTrackId、keyFromTrackId、keyToTrackIdと、keyToPortId |
| hostRoute | enabledはtrue、tapPointはpreFaderまたはpostFader、detectorGainDbは有限のdB値。detectorTrimDbとkeyGainDbは0、detectorMutedとdetectorDirectOutputはfalse |

検出用WAVにはOSTFPの経路から解決済みの信号が入る。検証では受信ホストに保存した固定フェーダー値を反映し、検出トラックが直接ミックスに入らないことを確認する。プリフェーダーでは検出信号をそのまま使う。ポストフェーダーでは保存したゲインを反映した後に、参照コンプレッサーのエンベロープを進める。受信側の宣言は保存したネイティブ経路を示し、検証では対応する素材と音声も照合する。

Windows x64の独立DAWで、−6.0206 dBのプリフェーダー出力は0 dBの参照波形と完全一致した。ポストフェーダーでは波形が変化し、3000ステレオフレームでポスト用の参照波形との差はフルスケール基準で最大1.49e-8だった。両方の保存セッションは再読込とプロセスキャプチャで波形を再現した。Undoではポストの経路と波形が完全に戻った。キャプチャを据え置いたままタップの宣言だけを反転した対照は不合格となった。検出入力を外すとドライの本線信号に完全一致した。

<a id="check-saved-detector-fader-automation-in-offline-and-live-modes"></a>
#### 保存済みの検出フェーダーのオートメーションを書き出しと実再生で照合する

ブロックごとの補間規則を測定できた受信ホストでは、照合用の経路宣言のhostRouteに以下のオブジェクトを追加する。ブレークポイントは、準備した素材と同じクロックの0始まりの音声フレームで指定し、最初の点はフレーム0に置く。ホストは各ブロックの先頭と末尾でdB曲線を評価し、その値を線形振幅に換算してブロック内を補間する。比較では検出信号の全サンプルにわたりコンプレッサーのエンベロープを連続させる。

```json
{
  "faderAutomation": {
    "interpolation": "linear-amplitude-per-block",
    "blockFrames": {"offline": 1024, "playback": 480},
    "points": [
      {"frame": 0, "gainDb": 0},
      {"frame": 503, "gainDb": 0},
      {"frame": 997, "gainDb": -6.0206},
      {"frame": 1463, "gainDb": -6.0206},
      {"frame": 1753, "gainDb": 0},
      {"frame": 2999, "gainDb": 0}
    ]
  }
}
```

Windows x64の独立DAWで検出信号だけを書き出してプロセス再生も取得したところ、書き出し1024フレーム、実再生480フレームの区切りで、このモデルと一致した。区切りは観測された補間を表し、OSTFのオートメーション規則やコールバックの期限を定めるものではない。3000ステレオフレームでプリは変更前の検出信号と完全一致し、ポストは方式ごとの参照波形とフルスケール基準で最大7.46e-9の差だった。再読込とUndoで出力を復元できた。実再生に書き出しの区切りを指定した対照は、実再生の比較だけが不合格だった。

<a id="replay-a-variable-callback-partition"></a>
##### 可変ブロック列で参照処理を実行する

可変ブロックでは、方式ごとに処理順のフレーム数を列挙する。すべて正の値で、比較対象全体を過不足なく覆う必要がある。整数を1つ指定すれば、同じ長さで分割し、末尾だけ短くできる。下のコマンドでは3000フレームの検出素材を257、1、480、512、257、699、1、793フレームに分けてPortable DSPのC ABIに渡す。各ブロックの端点ゲインから検出サンプルを独立に生成し、呼び出し間で圧縮状態を保持する。

```sh
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py NATIVE_DETECTOR_REPLAY DSP_LIBRARY
```

Windows x64のネイティブ試験では、同じ検出サンプルを一括で渡しても出力がバイト単位で一致した。可変ブロック出力とオートメーション参照の最大絶対誤差は7.46e-9だった。総フレーム数を保ったまま参照のブロック順序を反転した対照と、境界ごとに圧縮状態をリセットした対照は、それぞれ不合格になった。この結果はオフラインのネイティブ参照経路のもの。独立ホストでは、そのホストで観測したブロック列を使って比較できる。

配布ワークフローでは、Linux・macOS・WindowsでCLAPのサイドチェイン再現と合わせて可変ブロックを検証する。検出PCM、可変ブロック出力、一括出力、状態リセット対照、実行したネイティブライブラリのバイト列を保存する。受け取った環境では、ライブラリをロードせずにPCMを再検証し、不一致になるべき2つの対照を確認する。同一環境の可変ブロックと一括処理は全バイト一致を必須にする。環境間の比較には定められたPCMの許容値を使う。

```sh
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py NATIVE_DETECTOR_REPLAY DSP_LIBRARY \
  --output CAPTURE_DIRECTORY
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py NATIVE_DETECTOR_REPLAY \
  --verify CAPTURE_DIRECTORY
```

ローカル再検証では、Windows x64の異なるネイティブビルド2つで可変ブロック出力が完全一致した。記録を省いたものとWindowsの記録をLinuxとしたものは拒否した。Linux・macOSはワークフローに組み込んでおり、CIでの実行確認が残る。

<a id="compare-actual-processor-spans-during-daw-playback"></a>
##### DAW実再生時のDSP処理区間を照合する

DSP呼び出しのプロジェクト開始フレームと長さ、親となるホストコールバックの開始フレームと長さ、処理時間のナノ秒を記録する。記録はsampleRateHz、omitted、spansを持つ。spansの各区間はこの順序の5整数を並べる。音声を同じプロジェクト区間に切り出して開始位置を指定する。検証は区間の連続性と親コールバックの境界を確認し、観測したDSP呼び出しからオートメーションの分割を導く。

```sh
python examples/sdk/tools-editing/check_sidechain_callback_clock.py NATIVE_DETECTOR_REPLAY POINTS.json TRACE.json LIVE.f32le \
  --host-executable HOST_EXE --processor-module DSP_MODULE --host-project SAVED_PROJECT \
  --project-origin 4096 --scope adapter-sub-block
```

記録者がバイナリ、プロジェクト、キャプチャの対応を示す。コマンドはハッシュを記録し、サイドチェイン参照との一致とDSP呼び出しの処理時間を別々に報告する。比較区間内で各DSP呼び出しが親コールバック全体を覆う場合に、host-callbackを指定する。

追加 `--require-processor-budget` を加えると、同じホストコールバックに含まれるDSP呼び出しの測定時間を合計し、そのフレーム数に対応する周期と比較します。全区間と一部だけを観測したコールバックは別に数えます。一部だけの測定でも、その時間が全周期を超えれば超過を確定できます。通過には全区間を観測したコールバックが少なくとも1つ必要です。対象は記録したDSP呼び出しです。ホスト処理、デバイスのスケジューリング、呼び出し外のブロッキング待機には別の観測が必要です。

Windows x64で2つの独立したホストの収録を再検証した結果、48 kHzでTransitの480フレームの5回とREAPERの1024フレームの2回が判定を通過しました。DSPの測定時間を親コールバックの周期より1ナノ秒長くした対照は、PCMが一致していても拒否されました。

Windows x64の48 kHz実再生で、DAWはテスト用CLAPアダプターに固定長の1024フレームまたは144フレームのコールバックを渡した。アダプターは同じ3000フレームの比較区間をそれぞれ9回、30回のDSP呼び出しに分けた。両キャプチャはフルスケール基準で7.46e-9以内の誤差だった。長さを保ったまま開始位置を1フレームずらした対照を拒否した。アダプターはキャプチャの後段で無音を送った。可変なのは実再生中のアダプター内DSP呼び出しで、各実行のホストコールバック長は固定だった。

<a id="observe-heap-and-io-in-recorded-processor-spans"></a>
##### 記録したDSP処理区間のヒープとI/Oを観測する

オプションのトレース項目 `activity` には、観測方法と範囲、陽性対照の検出数、DSP処理区間ごとの観測行を格納します。各行はプロジェクト上の開始フレーム、区間長、確保、解放、読み取り、書き込み、その他のI/O操作の順です。コマンドは区間の座標を照合し、波形の一致と観測結果を別々に報告します。 `--require-no-activity` を追加すると、対照試験で校正した観測で検出が0件の場合に限り合格します。フラグを省略すれば従来のトレースも比較できます。

Windows x64では、デバッグCRTフックがDSPスレッドで対象となるヒープ操作を観測しました。WindowsのI/Oカウンターは測定区間中のプロセス全体が対象です。再生前の対照で確保・解放・ファイル読み取りを各1件検出しました。2回の再生で得た9区間と30区間の検出はともに0件で、PCMの最大誤差はフルスケール比7.46e-9以内でした。他のアロケーター、ブロッキング待機、I/Oの発生元、ホスト全体のリアルタイム安全性は未検証です。

<a id="replay-observations-from-two-host-applications"></a>
##### 2つのホストで取得した記録を再検証する

2つ目のトレース、収録PCM、ホスト実行ファイル、DSPモジュール、保存プロジェクトを --peer で渡します。両方に同じ素材、オートメーション、プロジェクト開始位置、観測範囲を使います。コマンドは各処理区間列の参照出力を個別に再計算し、参照との一致、収録バイトの一致、DSPモジュールのバイト一致を報告します。厳密な観測条件は両方に適用します。入力を保管し、--verify-report で再検証時の変化を検出できます。

```sh
python examples/sdk/tools-editing/check_sidechain_callback_clock.py NATIVE_DETECTOR_REPLAY POINTS.json TRACE.json LIVE.f32le \
  --host-executable HOST_EXE --processor-module DSP_MODULE --host-project SAVED_PROJECT \
  --project-origin 4096 --scope adapter-sub-block --require-no-activity \
  --peer PEER_TRACE.json PEER_LIVE.f32le PEER_HOST_EXE PEER_DSP_MODULE PEER_SAVED_PROJECT > comparison.json
# Repeat the command with --verify-report comparison.json and without the output redirection.
```

2つ目のWindows x64 DAWで保存したプロジェクトを開き直し、同じモジュールで同じ検出信号と主入力PCMを再生しました。WASAPIのプロセス収録は最初の非ゼロサンプルで位置を合わせ、処理区間の時刻はホストのトランスポートから別途取得しました。480フレームのコールバックからアダプターがDSPを15回呼び出しました。この収録と1024フレームのホストの収録はそれぞれの参照とフルスケール比7.46e-9以内で一致し、PCMバイトは異なりました。両方とも測定範囲内で厳密な観測条件を満たしました。同一の実行ファイルは拒否します。実装が独立している根拠は、検証したホストの情報です。

対象の [C++のスカラー参照実装](../../../../examples/sdk/tools-editing/sidechain_reference.hpp) は、Portable DSP SDKへのリンクなしで、この試験の処理を実装します。すべてのブロックにわたり同じインスタンスに主入力の各フレームとゲインを適用した検出サンプルを渡し、新しい再生の前にエンベロープをリセットします。サンプルレートは48 kHz、しきい値は−18 dBFS、圧縮比は4:1、リリース時定数は2400フレームです。

--require-distinct-modules を付けると、2つのモジュールに異なるバイト列を要求できます。Windows x64の一方のホストでは試験アダプターからスカラー参照実装を、もう一方ではSDKのコンプレッサーを使いました。両方とも各処理区間列の参照波形とフルスケール比7.46e-9以内で一致し、測定範囲内でメモリーとI/Oの判定に合格しました。このオプション指定時には同一モジュールの再提出を拒否します。ハッシュでバイナリを識別し、使用した実装はソースとビルド設定で確認します。

<a id="retain-sidechain-playback-in-the-adoption-matrix"></a>
##### サイドチェイン再生を受入マトリクスに保存する

2ホスト比較が成功したときのレポート、オートメーションの点、検出入力を再現する3つのファイルを保存します。各ホストのトレースと範囲を切り出したステレオPCMを対応するサブフォルダーに置きます。ホストの名前、版、プラットフォームをマニフェストに記録します。

```text
CAPTURES/
  comparison.json
  automation.json
  hosts.json
  source/
    project.ostfp
    observation.json
    output.f32le
  primary/
    trace.json
    live.f32le
  peer/
    trace.json
    live.f32le
```

```json
{
  "primary": {"name": "First host", "version": "1.0", "os": "Windows", "architecture": "AMD64"},
  "peer": {"name": "Second host", "version": "1.0", "os": "Windows", "architecture": "AMD64"}
}
```

再検証では元のOSTFPから検出入力を読み、実測した処理区間ごとに開始サンプルの期待値とオートメーションのゲインを再計算します。2件の記録は、それぞれ実測された分割に基づいて照合します。マトリクスはSDKとC ABIの版、および成功したネイティブサイドチェイン試験の結果に結び付けます。ホスト、プロセッサー、プロジェクトのダイジェストは元の比較記録に由来します。保存するのは再検証に必要なデータです。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --sidechain --sidechain-daw-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="observe-the-detector-at-an-automation-boundary"></a>
##### オートメーションの境界で検出入力を計測する

参照アダプターに検出タップを組み込み、ホストから受け取ったモノラル入力とコンプレッサーに渡すゲイン適用後の入力を記録します。再生前に容量固定のバッファーを初期化し、音声スレッドで連続する区間を記録します。処理停止後にリトルエンディアンのFloat32ペアを書き出します。そのファイルとオートメーション点のソース相対フレームを検証コマンドに渡します。検証ではその位置が処理区間の先頭であることを確認し、親コールバックの先頭とも一致するかを表示します。 [検出タップのソース](../../../../examples/sdk/tools-editing/sidechain_detector_tap.hpp)

```sh
python examples/sdk/tools-editing/check_sidechain_callback_clock.py NATIVE_DETECTOR_REPLAY POINTS.json TRACE.json LIVE.f32le \
  --host-executable HOST_EXE --processor-module DSP_MODULE --host-project SAVED_PROJECT \
  --project-origin 4096 --scope adapter-sub-block --detector-tap DETECTOR.f32le --automation-boundary 1024
```

2ホストを比較するには、相手ホストの引数と検出タップを追加します。マトリクスに保存する際は、各タップを対応するサブフォルダーのdetector.f32leに配置します。48 kHzで、SDKコンプレッサーと独立したスカラー実装の記録は、各3,000フレームのゲイン適用前後で期待値に一致しました。ソースフレーム1,024の点は、一方では親コールバックの先頭、もう一方ではアダプターの処理区間の先頭に当たりました。ステレオ出力もそれぞれの分割に応じた期待値に一致しました。

用途 `--require-callback-budget` を指定すると、素材に重なるCLAPコールバック全体の処理時間を確認できます。計測対象には検出器のゲイン調整、コンプレッサー、メモリー内のサンプル記録を含めます。各計測区間はDSP処理を含み、親ブロックの周期内に収まる必要があります。メモリー割り当てとプロセスI/Oのカウンターの対象はコンプレッサーの処理区間です。従来の記録は従来の範囲で再検証できます。

48 kHzで同じDebugビルドのCLAPモジュールをREAPER 7.86とTransit 0.7.6で実行しました。144フレームの22回と480フレームの7回はすべて処理周期内で、各3,000ステレオフレームがそれぞれのブロック分割の参照値に一致しました。コンプレッサーの処理区間では、校正済みカウンターによるDebug CRTの割り当て・解放とプロセスI/Oの増分はゼロでした。ホスト全体の処理時間とブロッキング待ちには別の計測が必要です。

観測を有効にしたWindowsのDebugビルドでは、次を設定します。 `OSTF_SIDECHAIN_ACTIVITY_SCOPE=callback` そしてポイント `OSTF_SIDECHAIN_ACTIVITY_MODULE` には読み込んだモジュールのパスを指定します。このモードではプラグインの処理全体でリソースカウンターを計測します。次のオプションで確認します。 `--require-no-callback-activity` そして、 `--require-callback-budget`。再検証では観測範囲と、校正でカウンターが反応した回数を確認します。

48 kHzで再試験した29回はすべて周期内で、両方の出力が参照PCMと一致しました。校正したDebug CRTフックでは、コールバックスレッドで割り当て・解放は観測されませんでした。計測窓内のWindowsプロセスI/Oカウンターの増分はゼロでした。他のアロケーターやブロッキング待ちは別途計測が必要です。

Windowsのコールバック記録では、処理時間とリソースのカウンターに加えてQPC時刻を記録できます。各行にはプロジェクトフレーム、ブロックサイズ、コールバックのスレッドID、開始・終了のQPC値が入ります。記録全体にはプロセスIDとクロック周波数も含まれます。再検証では、時刻の行が計測対象のコールバックを順番に網羅しているか確かめます。この区間を使い、独立したスレッドトレースの照合箇所を特定できます。

別途取得したWindowsトレースを `OSTF-Windows-QPC-Spans-1`形式に変換します。記録IDと `windows-qpc` クロック、周波数、終了点を含まない記録区間、欠落イベント数、対象プロセスIDとイベント種別を指定します。待ちとファイルI/Oの各イベントには、プロセスID、スレッドID、終了点を含まないQPC区間を持たせます。エクスポート時は取得時のQPC時刻を保持します。

意図的に発生させた待ちとファイルI/Oの区間は、次の形式の文書に記録します。 `OSTF-Windows-QPC-Controls-1` 文書には外部トレースと同じ記録ID、クロック、周波数を指定します。校正用のイベントにはプロセスIDとスレッドIDを付け、測定対象のコールバック区間外で発生させます。検査は両方の校正用イベントがあり、イベント欠落がゼロで、コールバックのプロセスと時間全体を記録していることを確認します。

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json CONTROLS.json
```

照合結果には、同じスレッドのコールバックと重なるイベントの件数と、該当するプロジェクトフレームを出力します。同梱の試験素材は、実測したコールバック区間と合成した外部イベントを使います。件数がゼロの場合も、結果の範囲は入力したトレースとその観測範囲に限られます。実ホストの判断には外部トレースを取得します。

デコード済みのWindowsカーネルイベントは、待機とファイル読込を区間に変換してから既存のコールバック検証に渡します。`OSTF-Windows-Kernel-QPC-Events-1` には、生のQPCの周波数、収集区間、欠落ゼロの記録、`threads` に重複しないスレッドの生存区間を入れます。`events` は `qpc` 順に並べ、`thread-waiting` と `thread-ready` に `threadId`、`read-start` と `read-complete` に `requestId` を指定します。読込開始には開始側の `threadId` も必要です。待機区間の終点は実行可能になった時刻です。読込は完了処理のスレッドにかかわらず、開始側に関連付けます。待機と読込の対照操作、および各コールバックを覆うスレッドの生存区間を用意します。入力はデコード済みJSONです。ETLの取得とデコードは別工程です。

```sh
python examples/sdk/tools-editing/normalize_windows_kernel_qpc.py DECODED_KERNEL.json > EXTERNAL.json
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json CONTROLS.json
```

<a id="read-an-existing-windows-etl-on-its-original-qpc-clock"></a>
###### 既存のWindows ETLを元のQPCクロックで読む

Windowsの参照デコーダーは既存ETLを生のタイムスタンプで読み、スレッドの所属、待機と実行可能への遷移、読み込み要求と完了を出力します。要求IDは出力内の通し番号です。ファイルパスやカーネルのポインター値は出力しません。

```cmd
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_kernel_etl.cpp /Fe:windows-kernel-etl.exe advapi32.lib tdh.lib
windows-kernel-etl.exe CAPTURE.etl > RAW_KERNEL.json
python examples/sdk/tools-editing/normalize_windows_kernel_qpc.py RAW_KERNEL.json --selection SELECTION.json > EXTERNAL.json
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json CONTROLS.json
```

```json
{
  "format": "OSTF-Windows-Kernel-Selection-1",
  "captureId": "capture-example",
  "startQpc": 1000000,
  "endQpc": 1800000,
  "threads": [
    {"processId": 1200, "threadId": 3400},
    {"processId": 1200, "threadId": 3500}
  ]
}
```

正の対照試験の採取IDを指定します。例のQPC tick、プロセスID、スレッドIDを実測値に置き換え、コールバックと対照試験の両方のスレッドを指定します。変換時にスレッドの所属を照合し、終了のない区間、必要な種別の不足、記録の欠損があれば拒否します。既存の照合では引き続き、両方の正の対照と各コールバック全体の記録が必要です。

Windowsで公開ETLを使い、生の時刻とスレッド所属の読み出しを確認しました。そのサンプルには必要なスケジューラと読み込みイベントがなく、選択処理が拒否しました。試験用に作成したデータではイベントの対合せからコールバックとの照合まで検証しました。実DAWのシステム記録は引き続き検証が必要です。

WindowsのETW試験例をビルドして実行し、収集から照合までを確認できます。専用の試験アプリは実際の待機とファイル読込の前後にイベントを記録します。ETWの生のQPC時刻を使い、アプリが別に計測した対照区間と照合します。期待結果はコールバックスレッド上の待機1件と読込1件、および別スレッドで同時に起きた読込1件です。検証範囲は計測を組み込んだ試験例です。実DAWの検証には独立したシステムトレースが必要です。

```sh
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_wait_etw_control.cpp /Fe:windows-wait-etw.exe advapi32.lib
python examples/sdk/tools-editing/check_windows_wait_etw_control.py windows-wait-etw.exe --scratch SCRATCH_DIRECTORY
```

<a id="capture-the-controlled-callback-with-windows-kernel-events"></a>
###### Windowsカーネルイベントで対照用コールバックを記録する

Windowsの受入試験は、短時間のWPRプロファイルで試験用コールバック1回と別のワーカースレッドを記録します。独立して記録したスケジューラとファイルのイベントを、アプリケーション側のマーカーと照合します。システム性能の記録が許可されたWindowsアカウントで実行してください。

```cmd
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_wait_etw_control.cpp /Fe:windows-wait-etw.exe advapi32.lib
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_kernel_etl.cpp /Fe:windows-kernel-etl.exe advapi32.lib tdh.lib
python examples/sdk/tools-editing/check_windows_kernel_callback.py windows-wait-etw.exe windows-kernel-etl.exe --scratch SCRATCH_DIRECTORY
```

ホストされたWindowsで、記録の欠損ゼロで5,913件の情報を取得しました。試験用コールバックのスレッドでは待機2件と読み込み1件が範囲に重なり、別のスレッドでは待機1件と読み込み1件が同時に発生しました。この素材は対照用コールバックの実測です。実DAWと連続リアルタイム処理の安全性は引き続き検証が必要です。

[対照試験のカーネル証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49966961983) · [実測の再現素材](../../../../examples/sdk/fixtures/windows-kernel-callback-control.json)

<a id="run-the-sidechain-fixture-continuously"></a>
##### サイドチェイン素材を連続処理する

検証済みのステレオ主入力とモノ検出器の素材を連結します。アダプターは48 kHzで最大32回の連結に対応します。 `OSTF_SIDECHAIN_REPEAT_COUNT`に同じ回数を指定し、2本のWAVをプロジェクトの4,096フレーム目に配置して、検出器をサイドチェイン入力へ送ります。素材の境目でもコンプレッサーの内部状態は引き継ぎます。再検証では連結した入力を再構成し、全記録に欠落がないことを確認します。

```sh
python examples/sdk/tools-editing/prepare_sustained_sidechain.py NATIVE_DETECTOR_REPLAY INPUTS --repeats 32
```

2つのWindows DAWで同じCLAPモジュールを使い、それぞれ96,000フレームを処理しました。REAPERの668回とTransitの201回はすべて周期内で、両方の出力がブロック分割ごとの参照PCMに一致しました。Transitでは観測窓内にプロセスのその他I/Oカウンターが4増えたため、ゼロ増分を求める検査は拒否しました。カウンターから発生元のスレッドやブロッキングの有無は分かりません。

連続試験をSDK受入マトリクスに含めるには、厳格なリソース検査の出力を strict-activity.json として comparison.json と同じ場所に置きます。両方の実行で処理時間、PCM、検出器のオプションを揃えます。マトリクスは保存したコールバックのカウンターから厳格な判定を再計算します。再検証が成功した場合も、リソース検査の拒否を記録として保持できます。

Windows Debugのサイドチェイン試験では、観測スレッドから待機チェーンを照会できます。コールバック全体の活動計測に加えてOSTF_SIDECHAIN_WAIT_SAMPLESを有効にします。まず実際のミューテックス待ちを観測できることを確認します。リプレイでは、照会の開始から終了までが同じスレッドのQPCコールバック窓に入った場合だけ、サンプルをその窓に割り当てます。結果が空か未判定なら、待機がないという条件を満たしません。WindowsのWait Chain Traversalが対象とする同期オブジェクトの範囲で観測します。

[MicrosoftのWait Chain Traversal](https://learn.microsoft.com/en-us/windows/win32/debug/wait-chain-traversal)

連続収録のリプレイでは、保存済みPortable DSP圧縮グラフも検証できます。グラフを格納したプロジェクトとグラフIDを別途指定します。基準となる主入力、検出入力、プラグイン状態が実測元と一致することを確認し、各ホストでフェーダーオートメーション適用後に測定した検出入力を使います。C ABIライブラリを指定すると、実測の処理分割でブロック間の状態を保ったまま再生します。保存グラフとC ABIを実測のインサート出力と照合します。実機コールバックの資源使用は別に判定します。

```sh
python examples/sdk/replay-sidechain-daw-captures.py CAPTURES NATIVE_REPORT.json --sustained --saved-graph GRAPH.ostfp GRAPH_ID --native-library LIBRARY --retain RELOCATED
```

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --sidechain \
  --sidechain-sustained-evidence CAPTURES --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

<a id="check-the-sustained-evidence-when-opening-its-source-ostfp"></a>
##### 元のOSTFPを開く際に連続試験の記録を照合する

保存グラフを含むOSTFPを開くとき、PythonとJavaScriptの受信例で、選択したグラフが長時間収録に対応することを確認できます。そのプロジェクトの保存済み圧縮器、展開した主入力と検出入力、および記録済みプラグイン状態を照合します。パラメーターが変わっていれば、DSP文書内の位置を返します。収録と一致した後も、受信ホスト自身のリアルタイム動作は別途確認します。厳格な資源条件では、スコアを読み取れる場合にもリアルタイム実行が拒否されます。

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --sustained-sidechain-evidence CAPTURES NATIVE_REPORT.json --sustained-sidechain-graph GRAPH_ID --require-sustained-sidechain replay
node examples/sdk/read-ostfp-preflight.mjs PROJECT.ostfp --sustained-sidechain-capture CAPTURES --sustained-sidechain-native-report NATIVE_REPORT.json --sustained-sidechain-graph GRAPH_ID --python PYTHON_EXE --require-sustained-sidechain replay
```

受信例は、元のアーカイブと一致する場合に、記録したDSP処理を再検証します。再検証を必須にする判定ではPCMとコールバックの処理周期を確認します。受信側ホストでの実測は別途必要です。ゼロ増分を求める判定では、記録したリソース活動も確認します。この条件で拒否した場合はリアルタイム処理を止め、ファイルの読み取りとオフライン処理の判定を保持します。

```sh
python examples/sdk/read-ostfp-preflight.py SOURCE.ostfp \
  --sustained-sidechain-evidence CAPTURES NATIVE_REPORT.json --require-sustained-sidechain replay
python examples/sdk/read-ostfp-preflight.py SOURCE.ostfp \
  --sustained-sidechain-evidence CAPTURES NATIVE_REPORT.json --require-sustained-sidechain zero-callback-activity
```

版の読込が拒否された場合、PythonとJavaScriptの受け取り例は、指定された収録資料やネイティブ報告を開きません。`sustainedSidechainReplay.status` は `not-checked`、理由は `edition-unreadable` です。再生検証を必須にした場合は `/operations/read` で拒否し、選択されたグラフがあればそのIDを返します。原本保持と、個別に照合済みのスコア概要は引き続き利用できます。

JavaScriptの例はNode.jsでOSTFPを読み込み、受け入れ条件を判定します。PCM、処理時間、リソースの記録は共通のローカルPython検証器で再検証します。OSTF SDKを利用できる、信頼済みのPython実行ファイルのパスを指定してください。ゼロ増分を必須にする場合は、同じコマンドのreplayをzero-callback-activityに置き換えます。

```sh
node examples/sdk/read-ostfp-preflight.mjs SOURCE.ostfp \
  --sustained-sidechain-capture CAPTURES --sustained-sidechain-native-report NATIVE_REPORT.json \
  --python PYTHON_EXE --require-sustained-sidechain replay
```

<a id="build-the-detector-adapter-from-source"></a>
##### 検出入力の参照アダプターをソースからビルドする

CLAPヘッダーの場所を指定し、SDK版ではインストール済みPortable DSPのCMakeパッケージも指定します。両方ともostf_sidechain_detector_clap.clapを生成します。同じ参照プラグインIDを使うため、1つのDAWインスタンスにはどちらか一方を読み込みます。独立したスカラー実装版は、アダプターのソース、2つの補助ヘッダー、CLAPヘッダーだけでビルドできます。

```sh
cmake -S examples/sdk/tools-editing/sidechain-detector-clap -B build/detector-sdk \
  -DCLAP_INCLUDE_DIR=CLAP_HEADERS -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL
cmake --build build/detector-sdk
cmake -S examples/sdk/tools-editing/sidechain-detector-clap -B build/detector-scalar \
  -DCLAP_INCLUDE_DIR=CLAP_HEADERS -DOSTF_SIDECHAIN_SCALAR_REFERENCE=ON
cmake --build build/detector-scalar
```

サイドチェイン配布試験のdaw-wave-fixtureフォルダーにあるプログラムWAVと検出WAVを使います。両方をプロジェクトフレーム4,096に置き、ゲインを等倍、フェードを無効にします。ステレオのプログラムをOSTF Test Sidechain Partitionのメイン入力に、モノラルの検出信号をサイドチェイン入力に送ります。48 kHzで素材の手前から再生します。起動前に下記の環境変数へ新しい出力パスを指定します。アダプターは無効化後に記録を書き出します。付属のautomation.jsonをオートメーション点に、配布試験のsidechain-host-run/native-regions-gainフォルダーを保存済みOSTFPの参照元に使います。

```text
OSTF_SIDECHAIN_WITNESS=TRACE.json
OSTF_SIDECHAIN_DETECTOR_TAP=DETECTOR.f32le
OSTF_SIDECHAIN_OUTPUT_TAP=LIVE.f32le
```

処理区間のカウンターを校正して計測する場合は、OSTF_SIDECHAIN_WINDOWS_OBSERVATIONを有効にし、MSVCの共有Debug CRTでビルドします。OSTF_SIDECHAIN_ACTIVITY_MODULEには実際のモジュールのパスを指定し、試験プロセスごとに1つのインスタンスを使います。出力はプラグインの出力端子で記録します。Windowsの2つのDAWで別途記録した下流の出力も、この記録とバイト単位で一致し、経路を独立に確認できました。

<a id="check-that-compression-state-survives-processor-boundaries"></a>
##### 処理区間をまたいで圧縮状態が保たれるか確認する

--compare-reset-model を付けると、最初の区間を除いて各DSP処理区間の直前にエンベロープを初期化した参照波形とも比較できます。検出側のオートメーション、入力、区間列は同じ条件です。報告にはプロジェクト上のリセット位置と対照波形との比較を含めます。終了コードは圧縮状態を継続した参照との一致を求めます。リセットを仮定した波形との一致は、この試験条件での状態消失を調べる手がかりになります。

同じWindows x64ホストで同一のスカラー処理モジュールを使って2回再生しました。両方で15区間を記録しました。通常再生は状態を継続した参照とフルスケール比7.46e-9以内で一致しました。意図的に境界で初期化した再生は、プロジェクトの4800フレーム目で最初に許容差を超え、最大誤差はフルスケール比0.08818でした。この収録はリセットを仮定した参照には1.50e-8以内で一致し、状態継続の検証では不合格でした。

<a id="reconstruct-compression-state-before-a-seek"></a>
##### シーク前の信号から圧縮状態を復元する

--seek-frame と --history-trace を併用します。連続再生のトレースを指定し、試験素材の開始位置を保ったままシーク位置からの収録とトレースを渡してください。移動先が過去の処理区間の途中なら、その区間の元のゲイン変化を計算し、移動先より前のサンプルだけを使います。移動先以降のゲインは実際に観測した処理区間で計算します。エンベロープを初期化した場合とも比較します。波形の差が生じた位置は収録先頭からの相対フレームです。

試験アダプターは有効化時にゲイン適用済みの検出信号704サンプルを処理して状態を用意し、プロジェクトの4800フレーム目で読み込みました。測定したDSP呼び出し中にファイルアクセスはありませんでした。Windows x64のWASAPIホストで、それ以降の2296ステレオフレームは連続再生の該当区間と全バイトで一致しました。同一モジュールでエンベロープを初期状態から開始した対照は最初のサンプルで不合格になり、最大誤差はフルスケール比0.025585でした。両方とも11区間を観測しました。

4750フレーム目は元の4354～4799フレームの区間内にあります。移動前のゲイン変化を元の区間のまま保つと、収録した2346フレームの最大誤差は7.46e-9でした。途中で短く切った区間で過去のゲインを再計算した対照は、最初のサンプルから不合格となり最大誤差は0.000193でした。シーク後のブロック境界が変わるため、正しい収録も連続再生の波形とは差があります。

<a id="verify-seek-history-in-the-native-distribution-test"></a>
##### ネイティブ配布試験でシーク前の履歴を検証する

配布試験では、素材の先頭から654フレーム目へのシークをC ABIで検証します。シーク後の出力、区間を短縮した対照、エンベロープを初期化した対照と、ライブラリの正確なバイト列を保存します。シーク前は元のゲイン変化、シーク後は分割した処理区間から参照波形を計算します。プラットフォーム間比較は3種類の収録を必須とし、失敗例を検証した上で、復元後のPCMを比較します。

```sh
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py FIXTURE NATIVE_LIBRARY --output CAPTURE_DIRECTORY
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py FIXTURE --verify CAPTURE_DIRECTORY
```

Windows x64のReleaseとDebugでは、シーク後の出力と対照が全バイトで一致しました。復元後の出力と参照の差はフルスケール比7.46e-9以内でした。ゲイン変化を切り詰めた対照と空のエンベロープは、どちらも最初のサンプルから不合格でした。配布工程はWindows・Linux・macOS向けに設定しており、LinuxとmacOSでの実行は未確認です。

Undoの試験では、検出入力を外して原音と一致することを確認します。配線のUndo後、ネイティブプロジェクトに検出トラックとタップが戻ったことを確認し、もう一度書き出して処理済み参照と比較します。検出音は全工程でメイン出力に送らないようにします。

<a id="retain-the-host-project-and-routing-record"></a>
#### DAWプロジェクトと配線記録を残す

3つのWAVを比較するときに、保存済みプロジェクトと配線記録を指定します。比較結果に加えて、両ファイルのバイト数とSHA-256ハッシュを記録します。原本を保管し、保存した比較結果を指定して比較を再実行すると変更を検出できます。主入力、検出入力、出力の接続はDAWで確認し、配線記録と照合してください。検証ツールはプロジェクトと配線記録をバイト列として扱います。

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav --saved-project PROJECT --routing-record ROUTING.json > comparison.json
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav --saved-project PROJECT --routing-record ROUTING.json --verify-report comparison.json
```

保存したモノラルの検出信号は、同じレベルのまま左右へ複製するマトリクスを明示して、ステレオのコンプレッサーへ送れます。Productionの送信チャンネルとサイドチェイン入力はどちらもモノラルのままです。Visitの選択や解除でも、接続とマトリクスを保持します。参照試験では反復前後の検出信号とステレオPCMを比較し、改訂を確認した保存とUndoを検証します。ステレオの送信元をモノラルのポートへ直接つなぐ構成は拒否します。

<a id="replay-the-saved-visit-detector-with-the-c-abi"></a>
### 保存したVisitの検出信号をC ABIで再生

信頼できるライブラリーのパスを設定すると、Production WAVの受入試験でネイティブ処理も検証できます。各OSTFPから保存済みのコンプレッサー設定と、同じレベルのまま左右へ複製するマトリクスを読み取ります。SDKの試験では反復区間にわたって検出信号と処理後のPCMを比較します。ネイティブ試験ではモノ検出と明示的に左右へ複製した検出入力を比較し、一括処理、Visit境界での分割、境界をまたぐ不均等な分割を使います。各分割方式はリセットから開始します。任意のレポートにアーカイブ、グラフ、PCM、ライブラリーのハッシュを記録できます。この試験はオフラインでサンプルの一致を測定します。

```sh
OSTF_VISIT_SIDECHAIN_C_LIBRARY=PATH_TO_SHARED_LIBRARY OSTF_VISIT_SIDECHAIN_REPORT=NEW_REPORT.json python -I tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
```

リリースを8フレームに設定し、反復Visitでは検出入力だけを無音にします。主入力は前のVisitの圧縮を引き継ぎ、検出エンベロープが減衰するとゲインが1に戻ります。フレーム55で明示的にリセットすると、反復の先頭からゲインは1になります。どちらも入力区間内の比較で、入力終了後のテールは要求しません。

任意のWAV素材ディレクトリーを指定すると、照合済みのOSTFP、解決済みのモノ検出とステレオ主入力のWAV、2種類の基準出力を保存できます。基準出力の再生成に使う正確なFloat64検出信号も含まれます。受け側のホストではフレーム0に入力WAVを読み込み、保存された設定で処理し、48 kHzのステレオ110フレームをFloat32またはパック形式のPCM24として書き出します。状態を維持した出力を取得して保存済みプロジェクトを再読込し、もう一度書き出します。最後にフレーム55の直前でコンプレッサーを一度だけ明示的にリセットして書き出します。

```sh
OSTF_VISIT_SIDECHAIN_WAV_BUNDLE=artifacts/visit-wave python -I tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
python examples/sdk/tools-editing/check_visit_sidechain_wave.py artifacts/visit-wave CONTINUOUS.wav REOPENED.wav RESET_AT_VISIT.wav HOST_PROJECT "Host version, OS and architecture"
```

検査器は添付のアーカイブと解決済み検出信号から基準出力を再生成し、素材のハッシュを確認して、3つの書き出しを個別に比較します。提出物にはホストの保存済みプロジェクトと申告されたビルド情報が対応します。相互運用を検証するには、受け側のホストが生成した書き出しを使います。

WAVの基準出力は、実際に渡すFloat32入力サンプルから計算します。共通試験でFloat64の検出信号を使った出力との差も最大値を素材に記録します。

<a id="share-a-saved-detector-between-vst3-and-clap"></a>
### VST3とCLAPで保存済みの検出入力を共有する

このWindowsの例では、一つのOSTFPを別々のネイティブ参照ホストで開きます。同じモノWAVを、それぞれの検出ポートからVST3のモノゲイン試験用プラグインとCLAPのステレオコンプレッサーに送ります。出力はそれぞれの期待値と照合します。

```sh
python examples/sdk/tools-editing/check_shared_sidechain_hosts.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE artifacts/shared-sidechain
node examples/sdk/tools-editing/check-shared-sidechain-hosts.mjs artifacts/shared-sidechain
```

受入試験ではVST3の検出ゲインだけを編集し、一致しないデバイスIDを拒否します。元のアーカイブを開き直して、両方のPCMがバイト単位で復元されることを確認します。SDK 1.0.0のパッケージ検査と対象を限定したサイドチェインゲイン編集APIを使用します。実製品DAWでの配線と音声デバイスのタイミングには別途測定が必要です。

オプションのWAV書き出しで、受け側の入力と比較用の参照出力を用意できます。VST3の主入力はモノラル、CLAPの主入力はステレオです。検出入力は同じモノラルWAVを使います。マニフェストにはアーカイブ、デバイス状態、ポート、各WAVの識別情報を記録します。主入力と検出音をフレーム0に配置し、検出音をメイン出力から外したうえで、各出力を対応する参照WAVと照合します。

Windows COM順の生TUIDを受け取るアダプターは、先頭3フィールドをVST3の標準クラスIDに変換してOSTFPと照合できます。変換はホストがこのバイト順で返す場合に適用します。検証器は指定された生の値を、同じモジュールから読み込んだクラスと照合します。

VST3参照プラグインは起動時にモノラル主入出力を提示し、ホストとの合意でステレオ主入出力も使用できます。いずれも補助検出入力はモノラルです。ステレオで書き出すホストでは、モノラル主信号をユニティゲインで左へ送り、右を無音にして両チャンネルを照合します。ネイティブのプリセットとプロジェクトを保存し、ゲインを変えてからプリセットを復元し、検出経路を保持したままプロジェクトを開き直します。

```sh
python examples/sdk/tools-editing/check_shared_sidechain_hosts.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE OUTPUT --daw-waves
python examples/sdk/tools-editing/check_vst3_sidechain_binding.py VST3_HOST VST3_MODULE VST3_GAIN_MODULE --windows-tuid RAW_WINDOWS_TUID
```

<a id="retain-sidechain-evidence-by-plug-in-format"></a>
#### プラグイン形式別にサイドチェインの記録を保存する

CLAPとVST3の共有キャプチャをsharedフォルダーに、AUの参照キャプチャをauフォルダーに置きます。sharedには編集前、編集後、復元後の各アーカイブ、各アーカイブの2形式のPCM、report.jsonを含めます。auには参照キャプチャのproject.ostfp、observation.json、capture.f32leを含めます。

```sh
python examples/sdk/replay-sidechain-format-evidence.py CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --sidechain-format-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

レポートは形式ごとにポートID、チャンネル数、紐付けの拒否理由、保存状態の識別情報、出力を記録します。WindowsのCLAPとVST3の参照ホストは同じ512フレームの検出信号を処理しました。出力のチャンネル数と信号処理は形式ごとに異なります。VST3のゲインを変更してもCLAPは変わらず、元のファイルを開き直すと両方が復元されました。別のAU試験素材では4フレームのキャプチャと保存されたルートを再検証します。これらの記録は参照処理と素材の解決を対象とします。次の例では両方の記録を使って3形式を含むプロジェクトを作ります。

<a id="share-one-detector-between-clap-vst3-and-au"></a>
#### CLAP・VST3・AUで1つの検出素材を共有

モノラルの検出用WAVを1個、ルートを3本、デバイスごとの処理対象WAVを収めたOSTFPを作ります。Pythonの例は前のキャプチャフォルダーから保存済みの状態を読み、元のアーカイブ、VST3の検出ゲインを編集した版、AUの検出ゲインを編集した版、元のバイト列を復元した版の4つを作ります。各編集で、そのルートの検出信号の振幅が半分になります。JavaScriptの例はアーカイブを開き直し、紐付けの拒否理由、変更対象外のファイル、制作データの変更範囲、保存済みWAVから計算した出力を確認します。

```sh
python examples/sdk/tools-editing/check_three_format_sidechain.py SHARED_CAPTURE AU_CAPTURE OUTPUT
node examples/sdk/tools-editing/check-three-format-sidechain.mjs OUTPUT
python examples/sdk/check-sdk-adoption.py MATRIX --combined-sidechain-evidence OUTPUT
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

追加 `--clap HOST MODULE` そして、 `--vst3 HOST MODULE` を加えると、前の例の参照ホストで新しく計測します。macOSでは `--au-probe HOST` で別のキャプチャ例と同じAUプローブを使えます。ネイティブ実行の指定を省いた形式は、レポートにネイティブ出力を載せません。今回はWindows x64でCLAPとVST3を計測しました。AUは正負のゼロを同値として扱うと、既存のmacOSキャプチャと全サンプルが一致します。共有プロジェクトでのAU実行と独立したDAWでのコールバック時刻は別途検証します。

マトリクスには既存のAU観測記録と対応するプロジェクト・PCMに加え、共有プロジェクトの出力を別々に保存します。計測したOSとアーキテクチャ、ネイティブの実行ファイルのハッシュも記録します。保存先を移動してから再検証すると、プラグインを起動せずに入力、マニフェスト、PCMを確認できます。共有プロジェクトと形式別のキャプチャを同じマトリクスに収録できます。合格は収録した証拠の範囲に限られます。実際に実行した形式はネイティブ形式の一覧で確認できます。

macOSの参照ホストは4つのOSTFPを保存します。Windows側はそのアーカイブをそのまま開き、CLAPとVST3のプローブで計測できます。比較処理は双方のキャプチャを再検証し、各OSTFPと過去のAUの証拠をバイト単位で照合します。CLAPの実測サンプルの絶対差は0.0000002以内とし、PCMのバイト一致は別に記録します。WindowsとmacOSの検証条件を有効にすると、WindowsでCLAPとVST3、macOSでCLAPとAUのネイティブ計測が必要です。

```sh
python examples/sdk/tools-editing/check_three_format_sidechain.py MAC_CAPTURE WINDOWS_CAPTURE --reopen --clap CLAP_HOST CLAP_MODULE --vst3 VST3_HOST VST3_MODULE
python examples/sdk/replay-sidechain-format-evidence.py MAC_CAPTURE --combined --peer WINDOWS_CAPTURE --windows-macos
```

<a id="measure-the-projected-clap-route-in-two-daws"></a>
##### CLAPルートから作成した入力を2つのDAWで計測

共有OSTFPに保存された4フレームのCLAP用プログラム入力と検出入力から、3,000フレームの再生素材を作ります。元の4フレームを繰り返し、検出側に137フレームの無音区間を1箇所入れることで、4フレームのずれを検出できます。WAVをプロジェクトフレーム4,096に配置し、前述の検出アダプターの設定を使います。処理出力と検出入力を記録するアダプターのタップに加え、後段の別の録音も用意します。この試験ではDAWにWAVを読み込んで参照アダプターを計測します。元のOSTFP、VST3、AUは別の参照ホスト試験で確認します。

```sh
python examples/sdk/tools-editing/check_combined_sidechain_daw.py prepare SOURCE.ostfp BUNDLE
python examples/sdk/tools-editing/check_combined_sidechain_daw.py check SOURCE.ostfp BUNDLE TRACE.json DETECTOR.f32le PROCESSOR.f32le DOWNSTREAM.f32le HOST_EXE MODULE HOST_PROJECT \
  --peer PEER_TRACE.json PEER_DETECTOR.f32le PEER_PROCESSOR.f32le PEER_DOWNSTREAM.f32le PEER_HOST_EXE PEER_MODULE PEER_PROJECT
```

Windows x64の2つのDAWで、別々にビルドしたアダプターを使って48 kHzで再生しました。プロジェクトフレーム5,120のオートメーション点は、一方で1,024フレームのホストコールバックの先頭、他方で480フレームのコールバック内の処理区間の先頭に当たりました。後段の録音は両方でプロセッサー出力とバイト一致し、各参照出力との絶対差はフルスケールに対して最大0.000000015でした。

<a id="retain-the-projected-daw-captures-in-the-acceptance-matrix"></a>
###### DAW計測を受入マトリクスに収録

作成済みのWAV一式に元のproject.ostfp、2ホストのcomparison.json、hosts.jsonを追加します。primaryとpeerのメタデータは、前述のDAWコールバック試験と同じ形式です。それぞれのホスト用フォルダーにtrace.json、detector.f32le、processor.f32le、downstream.f32leを保存します。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --combined-sidechain-evidence COMBINED_CAPTURE --combined-sidechain-daw-evidence DAW_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

再検証には3形式の確認で使った元のOSTFPと同一のバイト列が必要です。2つのWAVを再生成して実測したコールバック境界を確かめ、検出入力のゲイン適用前後、プロセッサー出力、後段の録音を照合します。提出時のホスト、モジュール、保存プロジェクトはハッシュで識別します。保存先の移動後は記録済みの識別情報を使うため、ホストやプラグインの実行ファイルは不要です。

<a id="open-a-saved-native-sidechain-directly"></a>
##### 保存済みのネイティブ・サイドチェインを直接開く

参照ホストはOSTFPを開き、SDKで対象のデバイスチェーンと検出ポートの紐付けを確認します。保存状態とWAV素材を解決し、ネイティブのオーディオリージョンをスコアの時間軸に配置します。アダプターが報告したルートと検出ポートを指定してください。CLAPのホストとモジュールを指定すると、対象のステレオ参照コンプレッサーを試聴できます。実際のポートを再確認し、保存状態を元のバイト列で復元して、スコアのフレーム0からメモリー内で処理します。

```sh
python examples/sdk/tools-editing/receive_ostfp_sidechain.py PROJECT.ostfp ROUTE_ID DEVICE_ID clap PLUGIN_ID PORT_ID --frames 3000
python examples/sdk/tools-editing/receive_ostfp_sidechain.py PROJECT.ostfp ROUTE_ID DEVICE_ID clap PLUGIN_ID PORT_ID --frames 3000 --clap HOST MODULE --output-pcm NEW.f32le
```

この例ではproduction.jsonから、44.1 kHzまたは48 kHzのPCM16ネイティブリージョンを最長1秒分準備します。対象は選択したデバイスの試聴です。CLAP参照コンプレッサー、WindowsのVST3参照エフェクト、macOSのAU参照エフェクト用のアダプターがあります。無効なルートには素材がなくても無音が入ります。有効なルートで紐付けがない場合、検出ポートが違う場合、fitリージョンの場合は、それぞれの理由を試聴前に返します。元のアーカイブはバイト単位で保持します。

外部プラグインプリセットを照合して試聴する場合は、コマンドに `--expected-sha256 ARCHIVE_SHA256 --external-preset ASSET_ID LOCAL_FILE` を追加します。参照ホストはローカルファイルを読む前にOSTFPを照合します。プリセットの宣言ハッシュと対象デバイスの保存状態を確認してからデバイスを読み込みます。報告にはOSTFPの識別情報、プリセットとデバイスのID、位置、ハッシュを記録します。プリセットが欠落するか保存状態と異なる場合は試聴を停止します。

VST3アダプターは処理前にメインバスと補助バスを交渉し、保存状態を読み戻して確認します。127フレームのブロックで最大8,192フレームを処理します。受入試験では48 kHzのモノラルと44.1 kHzのステレオに、モノラルの検出入力を使います。元のOSTFP、検出ゲインを編集したOSTFP、インターリーブFloat32出力、各実行の記録が生成されます。

```sh
python examples/sdk/tools-editing/receive_ostfp_sidechain.py PROJECT.ostfp ROUTE_ID DEVICE_ID vst3 PLUGIN_ID PORT_ID --frames 720 --program-channels 1 --vst3 VST3_HOST VST3_MODULE --output-pcm NEW.f32le
python examples/sdk/tools-editing/check_vst3_archive_receiver.py VST3_HOST VST3_MODULE OUTPUT
```

VST3の再読込試験では、有効な主入力、補助入力、主出力を記録し、レンダー後にコンポーネントの状態を読み戻します。保存したOSTFPを2つの参照ホストプロセスで開きます。再検証ではプロセスIDが異なり、バス構成、保存状態のバイト列、Float32出力が一致することを条件にします。ステレオ試験では、実際にモジュールを使って3種類の配線対照も測定します。主入力の左右入れ替え、検出入力の切断、1フレームの遅延はいずれも出力を変えます。

```sh
python examples/sdk/tools-editing/check_vst3_archive_receiver.py VST3_HOST VST3_MODULE OUTPUT --reopen
python examples/sdk/replay-direct-sidechain-auditions.py OUTPUT --require-vst3-reopen --retain RELOCATED_EVIDENCE
```

AUアダプターは44.1 kHzと48 kHzで、モノの主入力・検出入力・出力を照合する。復元したプロパティリストを読み戻し、意味の一致とバイトの一致を個別に記録する。以前のmacOS実測と4フレームの参照値を比較し、両レートで元版と編集版の720フレームのプロジェクトを用意する。macOSプローブを指定すると512フレームと257フレームで新たにレンダーし、分割を変えたPCMのバイトを比較する。以前のmacOS実測と新たな参照計算のPCMは別々に記録する。

2レートの厳密検証には、AUのネイティブ採取が9件必要です。2つの入力バスと出力のレートを確認し、読み戻したプロパティリストを保存済みのAU状態と比較します。元のアーカイブから検出側ゲインだけを変更する編集も再実行します。各レートと編集状態について、2種類のブロック分割で同じプロジェクトと同じPCMバイト列が得られることを要求します。macOSのワークフローは使用したコミットを記録し、Windowsのジョブがダウンロードした証拠をそのコミットと元の検証レポートに照合します。

```sh
python examples/sdk/replay-direct-sidechain-auditions.py DIRECT_AU_EVIDENCE --require-au-two-rate-native --source-commit COMMIT
python examples/sdk/check-sdk-adoption.py MATRIX --native-au-two-rate-evidence DIRECT_AU_EVIDENCE --source-commit COMMIT
```

```sh
python examples/sdk/tools-editing/check_au_archive_receiver.py PRIOR_AU_CAPTURE OUTPUT
python examples/sdk/tools-editing/check_au_archive_receiver.py PRIOR_AU_CAPTURE NEW_OUTPUT --probe AU_PROBE
python examples/sdk/replay-direct-sidechain-auditions.py OUTPUT
```

同じAUの試験で、外部プリセットを必須にできます。収録したバイナリのプロパティリストをSHA-256で宣言し、機器の保存状態もOSTFP内に保持します。試聴前に未指定とハッシュ不一致を拒否します。`--probe` を指定するとmacOSの参照ホストで許可済みの状態を復元し、読み戻したプロパティリストと2つのサンプルレートのPCMを照合します。保存済み結果を再検証する場合は、対象とするケースごとに `authorized-preset.plist` を明示的に指定します。保存状態とプリセット宣言は合成の受入試験素材です。

```sh
python examples/sdk/tools-editing/check_au_archive_receiver.py PRIOR_AU_CAPTURE OUTPUT --required-external-preset --probe AU_PROBE
```

<a id="replay-retained-direct-auditions"></a>
###### 保存した直接試聴を再検証

元のOSTFPと受信結果をケースごとのフォルダーに入れます。受信側のJSONをreceipt.json、実測PCMをoutput.f32leとして保存します。準備のみのケースでは準備結果とreference.f32leを保存します。AUのケースでは、検証済みの過去のproject.ostfp、observation.json、capture.f32leもau-priorに保存します。

```json
{
  "format": "OSTF-Direct-Sidechain-Auditions-1",
  "cases": ["clap-48000", "vst3-stereo", "au-reference"]
}
```

ケース一覧をcases.jsonとして保存します。再検証では元のOSTFPからポート、時刻、素材の切り出し範囲、状態、検出ゲインを再構成し、PCMを試験素材の参照値と照合します。ネイティブの実測と計算による参照PCMは別々に表示します。実測には記録済みの環境とバイナリの識別情報も残します。

```sh
python examples/sdk/replay-direct-sidechain-auditions.py CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --direct-sidechain-audition-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="reconstruct-the-selected-sidechain-through-native-host-apis"></a>
###### DAWのネイティブAPIで選択したサイドチェインを組み直す

連携アプリはSDKでOSTFPを開き、ホストのセッションを編集する前に、選択した主入力、検出入力、プラグイン状態のバイト列を準備できます。準備例には照合済みのアーカイブハッシュと、ホストで観測した検出ポートを渡します。記録には、同じ時間位置にそろえた2つのFloat32 WAV、状態のバイト列、元のルートの識別情報が入ります。準備完了後に記録を読み、各ファイルの識別情報を照合してから読み込みます。

```sh
python examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py SOURCE.ostfp ROUTE DEVICE clap PLUGIN PORT --sha256 ARCHIVE_SHA256 --frames 3000 --output PREPARED
```

報告されたフレーム位置とサンプルレートで両入力を読み込みます。検出入力の可聴出力を切り離し、デバイス状態を復元して、検出入力を選択した補助入力だけに接続します。検出ゲインはWAVに反映済みです。確定とUndoはホストが管理します。プロジェクト全体は元のOSTFPに保持します。

Windows x64のホストで、音声の読み込み、プラグイン状態の復元、ルーティング用のネイティブAPIからセッションを作成しました。接続中、解除後、Undo後、新しいプロセスでの再読込後の書き出しは、元のOSTFPから計算した参照PCMと、同条件のDAWproject経由の書き出しに一致しました。ホストの標準ファイル読み込みはOSTFPを拒否し、連携アプリがSDKで読み込みました。検証範囲は選択ルートのオフライン処理です。 [準備のサンプル](../../../../examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py)

編集用の復元計画には、トラック・デバイス・ポートの安定したID、準備済みの2つの音声入力、デバイス状態の原本、補助入力への経路が含まれます。計画のクロックに合わせ、両方の音声を等倍ゲインで取り込んでください。検出トラックのメイン出力を切り、補助入力が指定されている場合はその経路だけを接続します。検出信号のゲイン補正とリージョン配置は準備済みWAVに反映されています。ネイティブセッションを編集する前に、確認済みのOSTFPと受信ホストで実際に取得したポート情報を使って計画と素材を照合してください。

```sh
python -B examples/sdk/tools-editing/stage_native_sidechain_restore.py SOURCE.ostfp ROUTE PORT_OBSERVATION.json STAGED --sha256 ARCHIVE_SHA256 --frames 3000
python -B examples/sdk/tools-editing/stage_native_sidechain_restore.py SOURCE.ostfp ROUTE PORT_OBSERVATION.json STAGED --sha256 ARCHIVE_SHA256 --frames 3000 --verify
```

受信ホストで元のデバイスや補助ポートを使えない場合は、対象範囲のサイドチェインをレンダー済み音声で再生できます。レビューでは、例が出力する対象情報で元のOSTFP、ルーティング計画、2つの入力WAV、デバイス状態、フレーム範囲を結び付け、承認済みのレンダーWAVの識別情報を加えます。レビューのハッシュは別途指定してください。受信側はデータの識別情報、WAVの形式と長さを照合し、単一の再生音源を指定した一式を書き出します。対応ホストで後から復元できるよう、元のOSTFPとネイティブ入力も保持します。この例では、確認済みのレビューを元のOSTFPに添えます。

```sh
python -B examples/sdk/tools-editing/stage_native_sidechain_fallback.py SOURCE.ostfp PORT_OBSERVATION.json REVIEW.json RETAINED.wav STAGED --route ROUTE --sha256 ARCHIVE_SHA256 --review-sha256 REVIEW_SHA256 --unavailable device-unavailable --frames 3000
```

ネイティブ経路に戻す前に、その経路だけを試聴します。復帰の確認では、保存した受信一式、受信側で確認したポート、読み戻したデバイス状態を照合し、試聴音声を代替WAVと比較します。承認は試聴したプロジェクトのバイト列に結び付きます。そのプロジェクトが現在も有効な場合に、ホストが1回のUndoで戻せる編集として切り替えます。確定までは代替WAVを再生対象のまま保持します。比較は選択した経路と範囲についてオフラインで行います。

```sh
python -B examples/sdk/tools-editing/review_native_sidechain_resume.py STAGED PORT_OBSERVATION.json NATIVE_OBSERVATION.json PREPARED_PROJECT STATE_READBACK.bin NATIVE_AUDITION.wav --sha256 ARCHIVE_SHA256 --review-sha256 REVIEW_SHA256
```

再生中も、試聴で確認した経路へ指定フレームで切り替えられます。制御側の例は、試聴したプロジェクト、再生の世代番号、準備完了フレームを照合します。セレクターには位置を揃えた2つのステレオ入力を渡し、現在の世代の準備完了が事前に届いた場合だけ指定フレームでネイティブ側を選びます。REAPERでの順方向再生では両入力を常に駆動し、144フレームと1,024フレームのコールバックで同じ位置から切り替わりました。旧世代や遅延した通知では代替経路を維持しました。各フレームで選ばれた入力は、マスターPCMと別に記録します。

再生位置が連続しなくなると、オーディオセレクターはそれまでの再生世代を失効させます。シーク後は、切り替えフレームより前に新しい世代で準備完了を通知します。後方シークの例では、旧世代の通知を残した場合と、新しい世代で通知し直した場合を比較します。検証ツールは移設した収録から、ホストで観測したシーク、各フレームで選ばれた入力、保存済みのマスター音声参照を照合します。

```sh
python -B examples/sdk/replay_sidechain_seek_boundary.py STAGED HOST_CAPTURE
```

ネイティブC++のサイドチェインセレクターは、制御スレッドから音声スレッドへの容量制限付きキューで準備完了を受信します。コールバックのブロック途中でも、指定したプロジェクトフレームで切り替えます。新しい世代番号がないままシークすると承認は失効します。単体ヒープ試験では、同じ素材を144フレームと1,024フレームに分割してコンプレッサーとセレクターを実行し、全出力フレームを参照と照合して処理スレッドのC++ヒープ呼び出しを数えます。処理時間は計測環境での単体プロセスの値です。DAW内のコールバック期限とCヒープの直接利用は個別に測定します。

```sh
cmake -S sdk/portable-dsp -B BUILD -DPORTABLE_DSP_BUILD_TESTS=ON
cmake --build BUILD
ctest --test-dir BUILD -R portable_dsp_prepared_heap --output-on-failure -V
```

CLAPの独立した参照アダプターは、DAWのコールバック内でC++セレクターを実行します。ホストが渡すプロジェクト秒クロックを使い、クロックが得られないときは代替経路を維持します。制御側の承認後にパラメーターで切り替え先のフレームを指定し、再生世代が変わるとその指定は失効します。ネイティブアダプターは任意のデバッグCRTとQPCのプローブで計測できます。I/Oの差分は、計測区間におけるホストプロセス全体の値です。上流コンプレッサーと音声エンジン全体の時間は別途測定します。

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED HOST_CAPTURE --start-frame 48000 --boundary-frame 49333
```

同じCLAPバイナリで、マスターの収録と2つ目のホストのセレクター直後のトラック収録を比較します。48 kHzでは、1,024フレームと480フレームのコールバックがどちらもプロジェクトの49,333フレームでネイティブ音声を選択しました。準備要求がなければ、どちらも代替音声を維持しました。比較対象の3,000フレームでは両観測点のFloat32 PCMが一致しました。コールバック時間とプロセスのI/O回数は個別の実測値です。

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED MASTER_CAPTURE --peer-track-capture TRACK_CAPTURE --start-frame 48000 --boundary-frame 49333
```

後方シークの収録では、ホストのシーク記録が観測されたコールバック時刻と新しい世代に一致するかを検証します。480フレームのホストで12,000フレームにシークすると、以前の要求は無効になりました。新しい世代で要求すると49,333フレームでネイティブ音声に切り替わりました。再要求なしでは代替音声が継続しました。両ケースとも参照PCMと一致しました。

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED SEEK_CAPTURE --post-selector-trace --require-backward-seek --start-frame 48000 --boundary-frame 49333
```

切り替え予約を撤回するには、参照プラグインの予約フレームをゼロにします。切り替え済みの音声は現在の再生世代でネイティブのまま再生されます。

撤回を検証するには、予約を維持する連続再生と、切り替え境界の前に予約を取り消す連続再生を収録します。再検証では、ホストの操作記録、予約と撤回の判定、再生世代、収録PCMを照合します。

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED CANCELLATION_CAPTURE --post-selector-trace --require-cancellation --start-frame 48000 --boundary-frame 49333
```

スケジューラーの待機を照合するには、別途取得して読み解いた待機区間を各収録ケースの scheduler-waits.json に保存します。スケジューラー上で待機状態だった区間だけを含めます。実行可能状態の時間とバックグラウンドスレッドの待機は集計から除きます。検証器は、コールバックと計測確認用のスレッドをすべて覆い、イベント欠損がゼロで、既知のスリープと重なる待機があることを確認します。収録がなければ not-measured を返します。照合で分かるのはコールバックスレッドの待機時間で、原因の特定には別の証拠が必要です。

```text
format          "OSTF-SchedulerWaits-1"
clock           "windows-qpc"
frequencyHz     integer
processId       integer
capturedQpc     [firstTick, lastTick]
coveredThreads  [threadId, ...]
lostEvents      0
waits           [[threadId, startTick, endTickExclusive], ...]
```

<a id="replay-the-native-host-saves"></a>
###### 外部DAWの保存記録を再検証する

元のOSTFP、準備したファイル、準備記録を同じ場所に置きます。各段階のホストプロジェクトとFloat32 WAVを追加し、再読込時は新しいホストプロセスを使います。観測記録の各段階には、下記のDAWproject受信例と同じフィールドを使います。今回は4段階すべてでデバイスを使い、検出入力のメイン出力は切り離した状態です。

```text
source.ostfp
{program,detector}.wav
device-state.bin
receipt.json
routing.json
{active,detached,undo,reopened}.project
{active,detached,undo,reopened}.wav

routing.json:
  format = "OSTF-NativeSidechainHostRouting-1"
  preparation = {byteLength, sha256} of receipt.json
  archive, clock = values from receipt.json
  host = {name, version, os, architecture}
  phases = {active, detached, undo, reopened}
```

```sh
python examples/sdk/replay-native-sidechain-host.py CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --native-sidechain-host-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

OSTFPから2つのWAV、状態、準備記録を再生成します。外部DAWの4つの書き出しを、エフェクト前またはサイドチェイン有効時の参照値と比較し、各観測記録が該当する保存プロジェクトとWAVを識別するか確認します。検証器はホスト固有の保存形式をバイト列のまま扱います。 [再検証サンプル](../../../../examples/sdk/replay-native-sidechain-host.py)

照合済みの外部プリセットを使う場合は、準備コマンドと再検証コマンドの両方で `--external-preset ASSET_ID LOCAL_FILE` を指定します。準備記録にはプリセットID、デバイスID、位置、ハッシュを記録します。許可したファイルのパスは受け取り側のローカル設定に置きます。準備済みのファイルにはデバイスの保存状態と2つの音声入力が入ります。再検証ではManifest、保存状態、準備記録、音声入力を改めて照合したうえで、ホストの収録を評価します。

[サイドチェーンの収録済み試験素材](../../../../examples/sdk/fixtures/reviewed-sidechain-preset-host-acceptance.zip)には、Windows DAWでオフライン収録した接続あり、切断、Undo、別プロセスでの再読込が入っています。各段階で48 kHzのステレオ2,400フレームが一致しました。WAVファイル全体のハッシュには差がありました。合成の試験素材を再検証するには、ZIPを展開し、`--external-preset reviewed-preset DIRECTORY/device-state.bin` を指定します。この素材では、明示的に選んだプリセットと保存状態のバイト列が同じです。

[VST3のDAW試験素材](../../../../examples/sdk/fixtures/reviewed-vst3-preset-host-acceptance.zip)は、モノの主入力と検出器を使い、モノ出力をステレオ収録の左に割り当てます。48 kHzの2,400フレームで接続あり・切断・Undo・別プロセスでの再読込が一致しました。同じホスト再検証コマンドに、合成素材の `device-state.bin` を承認済みプリセットとして明示指定できます。[VST3参照試聴の記録](../../../../examples/sdk/fixtures/reviewed-vst3-preset-audition.zip)には、ステレオ主入力とモノ検出器での2プロセス分の状態とPCMが入っています。試聴の再検証では `--external-preset CASE ASSET_ID LOCAL_FILE` でケースごとにファイルを指定します。

参照CLAPのサイドチェインでは、ネイティブ入力準備コマンドのオプションで保存済みDSPグラフのIDを指定できます。リプレイは元のOSTFPから同じ付随文書を解決し、検出入力ありと無音時の参照音声を再計算します。Windows x64のDAWで48 kHzの3,000ステレオフレームが、接続時、切断時、Undo後、再読込後の四段階すべてで完全一致しました。SDKがOSTFPの入力を準備し、受信側がネイティブプロジェクトを再構築します。実測箇所は端末出力前のマスターです。

左右で異なる信号を使うVST3試験では、各時点で独立ホストが観測したステレオ主入力とモノラル検出入力、コンポーネントとコントローラーの状態バイトを保存します。厳密な再検証では、保存したタップ位置と再読込が別プロセスで行われたことを確認し、有効・Undo・再読込で書き出した音声を、対応する参照ホストの実測出力と直接比較します。レポートには両ホストが使用したモジュールの正確な識別情報を記録します。この比較には保存済みプロジェクトとオフライン書き出しを使用します。

```sh
python examples/sdk/replay-native-sidechain-host.py CAPTURES --require-vst3-stereo --retain RELOCATED_EVIDENCE
```

主入力と補助入力に同じチャンネル数を要求するVST3ホストがあります。試験用モジュールは、ステレオ補助入力の1番目にモノラル検出信号、2番目に無音を受け取れます。補助入力のパディングを有効にしてビルドし、2番目のピンは未接続にします。このピンに信号が入ると、モジュールは出力を書き換える前に処理を拒否します。OSTFP上の検出入力はモノラル1本なので、2つの受信プロジェクトで同じ主入力と検出入力のファイルを使えます。再検証では、ホストごとに使用モジュールで別々に計測した参照出力を確認し、4段階のステレオ収録を比較します。

```sh
cmake -S sdk/cpp -B BUILD -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON -DOSTF_CPP_VST3_SDK_ROOT=VST3_HEADERS -DOSTF_CPP_VST3_SIDECHAIN_PADDED_DETECTOR=ON -DOSTF_CPP_VST3_SIDECHAIN_HOST_TRACE=ON
python examples/sdk/replay-native-sidechain-host.py MONO_RECEIVER --peer PADDED_RECEIVER --compare-detector-transports
```

同一バイナリーで試験する場合は、検出入力の複製を許可するビルドオプションを有効にします。補助入力の2番目は、ブロック全体が無音か、1番目と全サンプルが一致する場合に受け入れます。独立した信号は処理前に拒否します。試行ごとにOSTF_VST3_SIDECHAIN_INPUT_DIRへ新しいディレクトリーを指定し、インターリーブした主入力・検出入力のPCMとコールバック記録を保持します。再検証では入力を保存済みOSTFPと照合し、両方の受信ホストについて保存した4段階を比較します。収録には計測機能付きの試験ビルドを使います。

コールバックの資源使用を個別に確認するためのビルド設定は次のとおりです。 `OSTF_CPP_VST3_SIDECHAIN_DUPLICATED_DETECTOR` そして、 `OSTF_CPP_VST3_SIDECHAIN_PROCESS_CHECK`を有効にし、 `OSTF_CPP_VST3_SIDECHAIN_HOST_TRACE`を無効にします。共有のMSVC Debug CRTでビルドします。 `ctest -C Debug -R ostf_vst3_sidechain_detector_process --output-on-failure` をビルドディレクトリで実行します。Windows x64参照ホストでは、無音と複製のどちらの検出入力も、モノラル検出時のPCMにバイト単位で一致しました。44.1 kHzと48 kHzの両方で、コールバックスレッドのDebug CRTの確保・解放とプロセスI/Oカウンターの増加は0でした。校正では各レートで確保・解放・同期読み込みを各1回検出しました。実DAWのスケジューリング、ブロッキング待機、物理出力は別途検証が必要です。

Windowsのソフトウェア再生の受入ZIPには、同じVST3バイナリーを44.1 kHzで動かした2つのDAWの記録が入っています。ステレオのプログラム入力と検出信号を参照と照合し、各記録の再生位置の連続性を確認します。共通区間の28,669フレームでは、プラグインの左出力が参照とバイト単位で一致しました。処理本体の最長時間は、補助入力の2番目が無音の場合に3.3マイクロ秒、検出信号を複製した場合に10.0マイクロ秒でした。測定範囲はソフトウェア再生中の処理本体です。デバイスの処理期限と物理出力は別途検証が必要です。

ステレオ収録では、左と同じブロック境界を使って右出力のPCMも保存します。受入ZIPでは、44.1 kHzのソフトウェア再生と48 kHzのデバイス再生で左右を照合します。48 kHzでは両ホストとも先頭から32,765フレームが参照にバイト一致しました。検証器は音声デバイスの記録を確認し、右出力の欠落、切り詰め、改変を拒否します。採取地点はホストのミキサーと音声デバイスに渡す前のプラグイン出力です。

Windowsのプロセスループバック受入ZIPには、同じホストプロセスの同じ再生から得たプラグイン出力とWASAPIの録音が入っています。48 kHzのTransitでは左右32,765フレームのサンプル値と左チャンネルのバイトが一致しました。REAPERではマスターのサンプル値はプラグイン出力に一致しましたが、ループバックには差がありました。再測定では先頭512フレームが線形ゲイン、その後がゲイン1のモデルに一致しました。検証器はこの形状を診断として報告し、完全一致の判定では不合格とします。パケットのフラグ、サンプル値、バイト一致はそれぞれ確認できます。

```sh
cmake -S sdk/cpp -B BUILD -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON -DOSTF_CPP_VST3_SDK_ROOT=VST3_HEADERS -DOSTF_CPP_VST3_SIDECHAIN_DUPLICATED_DETECTOR=ON -DOSTF_CPP_VST3_SIDECHAIN_HOST_TRACE=ON
python examples/sdk/replay-native-sidechain-host.py FIRST_RECEIVER --peer SECOND_RECEIVER
```

<a id="reopen-a-native-vst3-sidechain"></a>
###### ネイティブVST3のサイドチェインを再読込する

同じ準備・再検証コマンドで、ステレオVST3の参照用プラグインを扱えます。ホストのアダプターは正規のクラスIDをホスト内の表記に対応付け、コンポーネント状態を復元し、保存後のバイト列を照合します。ホスト独自のプロジェクト形式ではコンポーネントとコントローラーのバイト列をまとめて保存できます。ルートの観測記録には元のコンポーネントのバイト識別情報を記録します。

```sh
python examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py SOURCE.ostfp ROUTE DEVICE vst3 CLASS_ID PORT --sha256 ARCHIVE_SHA256 --frames 720 --output PREPARED
python examples/sdk/replay-native-sidechain-host.py CAPTURES
```

VST3の接続解除時の参照では、保存済みゲインを維持し、検出入力に無音を渡します。Windows x64のホストで48 kHzの720フレームを照合し、接続中と解除後の参照値にFloat32の許容差内で一致しました。同じ検証をUndo後と新しいプロセスでの再読込後にも実施しました。各段階でVST3コンポーネントの識別情報とリアルタイムのプロセス収録を保持しました。

<a id="prepare-a-reference-preset-and-verify-a-mono-vst3-host"></a>
###### 参照プリセットを作り、VST3のモノ入力を検証する

ホストがプリセットAPIで状態を取り込む場合は、参照用VST3プラグインのプリセットファイルを生成できます。準備済み入力には元のコンポーネントのバイト列を保持します。プリセットは参照用プラグインで同一の2つの状態チャンクを格納し、そのハッシュを準備記録に含めます。

```sh
python examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py SOURCE.ostfp ROUTE DEVICE vst3 CLASS_ID PORT --sha256 ARCHIVE_SHA256 --frames 720 --channels 1 --reference-vst3-preset --output PREPARED
```

ホストがモノ入力で動作する場合はモノ素材を使います。ステレオ収録の左にモノ出力を配置するときは、以下の割り当てを宣言し、右側は無音にします。Undoと再読込の後も、保存済みのパンとルーティングが維持されることを確認します。

```text
routing.json:
  hostOutputLayout = "mono-to-left"
```

2つ目のWindows x64外部DAWでは、ステレオ試験と同じVST3コンポーネント状態を持つモノ入力の試験用OSTFPを使いました。ホストアダプターは取り込んだ設定を一つのUndo操作として確定し、その後、別の操作で検出入力を切り離しました。保存した各段階について、状態の読み戻し、マスターPCM、プロセスPCMを確認しました。

<a id="compare-real-time-process-output-with-the-same-ostfp"></a>
###### リアルタイムのプロセス出力を同じOSTFPと照合する

各段階のプロセス出力と収録記録に加え、保存したルートを識別する再生記録を用意します。これらのファイルは一式を任意で追加できます。開始フレームは先頭の無音も含む収録内の位置です。曲のクロックはそのままです。

```text
{active,detached,undo,reopened}-process.f32le
{active,detached,undo,reopened}-process.json
playback.json:
  format = "OSTF-NativeSidechainHostPlayback-1"
  routing = {byteLength, sha256} of routing.json
  phases.{active,detached,undo,reopened}:
    project = {byteLength, sha256} of saved native project
    pcm = {byteLength, sha256} of process Float32 PCM
    capture = {byteLength, sha256} of process JSON receipt
    startFrame = index of the first selected song frame in captured PCM
process JSON receipt:
  {processId, sampleRateHz, channels, frames, packets, discontinuities, timestampErrors}
```

外部DAWの保存記録と同じ再検証コマンドを実行します。指定のサンプルレートで連続したステレオPCMが得られたか確認し、位置をそろえた4つの区間をOSTFPの参照値と比較します。再読込後の収録には別のプロセスIDを要求します。このWindows x64のループバック試験はリアルタイム出力を検証します。コールバック内のメモリー確保、ブロッキングI/O、処理期限には別途計測が必要です。

収録記録にWASAPIのパケットクロックが含まれる場合は、パケットの各行がPCM全体を覆うか確認し、比較区間の両端をパケットのタイムスタンプに対応付けます。デバイスのフレーム位置が取得できない場合と、タイムスタンプが進む場合を区別して記録します。パケット時刻と実際の音声は別々に検証します。 [パケット時刻の検証器](../../../../examples/sdk/check-wasapi-packet-clock.py)

Windows x64で再読込を試し、新しい3プロセスで収録準備の通知直後に再生しました。2件の収録はすべてゼロで、もう1件も参照値と一致しませんでした。同じ通知から1秒待った3件は一致しました。6件ともパケットの連続性とタイムスタンプのエラーフラグはゼロでした。この結果は試験したホストと収録構成での観測です。

<a id="replay-a-second-host-with-a-timeline-aligned-master-capture"></a>
###### タイムライン位置を指定して2つ目のホストを再検証する

ホストのアダプターは、タイムライン上の既知の位置からマスターPCMを収録できます。同じ準備済み入力と4段階のネイティブ保存プロジェクトを保持します。マスターの比較区間は、ホストで報告した配置フレームから始まるステレオFloat32の生PCMにします。プロセス収録には独自の記録と開始オフセットを保存します。

```text
{active,detached,undo,reopened}-master.f32le
routing.json:
  format = "OSTF-NativeSidechainLiveRouting-1"
  hostStartFrame = host placement in frames
  phases.*.pcm = {byteLength, sha256} of the timeline-aligned master PCM
```

その他のルーティングと再生フィールドには前の例を使います。マスターの全区間をOSTFP参照値と直接照合し、プロセス収録も個別に検証します。

```sh
python examples/sdk/replay-native-sidechain-live-import.py CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --native-sidechain-live-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

Windows x64の独立した2つのDAWで、同じOSTFPのステレオCLAPサイドチェインをネイティブ操作で復元しました。2つ目のホストではクリップをフレーム4096に保存しました。マスターとプロセスの収録は、各段階で3,000フレームすべてが参照値と一致しました。検証範囲は選択ルートの音声一致とホストが報告したルーティングです。

<a id="observe-clap-sidechain-callback-resources"></a>
###### CLAPサイドチェインのコールバックで資源使用を確認する

CLAPサンプルと参照ホストを共有Debug CRTを使うMSVC Debug構成でビルドする。構成時に `PORTABLE_DSP_CLAP_SIDECHAIN_PROCESS_CHECK=ON` を有効にし、次の試験を実行する。

```sh
ctest --test-dir CLAP_BUILD -C Debug -V -R portable_dsp_clap_sidechain_process
```

参照ホストは、読み込んだモジュールの有効化と無効化でメモリの確保と解放を観測できることを確認する。モジュールを同期読み込みし、プロセスのI/Oカウンターも校正する。その後、ステレオの主入力、モノの検出入力、ブロック内のパラメーター変更を使い、各条件で連続する512回の出力をコンプレッサーの直接処理と比較する。観測はコールバックごとに行う。対象はコールバックスレッドの共有Debug CRTとプロセスI/Oカウンターの増分。実機の処理期限、独立DAWのコールバック、他のアロケーター、カウンターに表れないブロッキングには別の試験が必要。

<a id="observe-vst3-sidechain-callback-resources"></a>
###### VST3サイドチェインのコールバックで資源使用を確認する

C++のVST3テストモジュールと検証ツールを、共有Debug CRTを使うMSVC Debug構成でビルドする。CMakeの構成時にテストモジュールと処理の検証を有効にする。

```sh
cmake -S sdk/cpp -B VST3_BUILD -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON -DOSTF_CPP_VST3_SIDECHAIN_PROCESS_CHECK=ON -DOSTF_CPP_VST3_SDK_ROOT=VST3_SDK
cmake --build VST3_BUILD --config Debug --target ostf_vst3_fixture_probe ostf_vst3_sidechain_fixture
ctest --test-dir VST3_BUILD -C Debug -V -R ostf_vst3_sidechain
```

検証ツールは選択したオーディオクラスの生成と解放でヒープカウンターを校正し、同期読み込みでI/Oカウンターを校正する。次にステレオの主入力、モノの検出入力、短い末尾ブロックを使ってVST3テストモジュールを実行する。44.1 kHzと48 kHzで各512回の結果を期待するゲインと検出入力への応答と照合し、入力バッファの保持と資源使用の件数を確認する。テストモジュールは単純なゲイン応答でVST3のバスと処理の契約を検証する。実機の処理期限、独立DAWのコールバック、カウンターの範囲外の資源は別途測定する。

追加した分割試験では、同じコンポーネントを停止し、同じサンプルレートで再準備します。2回目はブロック長だけを127フレームに変更します。Windows x64では、44.1 kHzの32,765フレームが64と127フレームの分割でバイト一致しました。48 kHzの131,069フレームは256と127フレームの分割で一致しました。両方の処理で共有Debug CRTのヒープ操作とプロセスI/Oの増分はゼロでした。Windowsの配布ジョブは、サンプルレートごとに両方のPCMと計測値を保存します。

```sh
ctest --test-dir VST3_DEBUG_BUILD -C Debug -R '^ostf_vst3_sidechain_partition_' --no-tests=error --verbose
```

<a id="verify-the-windows-callback-evidence-bundle"></a>
###### Windowsコールバックの証跡一式を検証する

Windowsの配布ジョブは44.1 kHzと48 kHzで両方の参照プローブを実行します。検証記録にはソースコミット、環境、ビルド設定、コールバック数、観測したリソース、プローブ2本とプラグイン2本および各結果のSHA-256を保存します。 `--vst3-partitions`を指定すると、期待するプレーナーFloat32のPCMを独立に計算し、保存した各分割の波形、リソース計測値、コールバック数を照合します。従来の検証記録はこのオプションなしで確認できます。

```sh
python examples/sdk/check-sidechain-process-evidence.py EVIDENCE --clap-bin CLAP_DEBUG --vst3-bin VST3_DEBUG --source-commit COMMIT --vst3-partitions
python examples/sdk/check-sidechain-process-evidence.py EVIDENCE --verify --vst3-partitions
```

<a id="compare-independent-daw-exports-against-the-vst3-partition-reference"></a>
###### 独立DAWの書き出しをVST3の分割試験の参照結果と照合

参照プローブと同じ左チャンネルのプログラム音声とモノの検出信号を準備します。プログラム音声をモノのVST3に通し、検出信号は補助入力だけに送ります。ステレオのマスターに対してモノ出力のパンを左端に設定します。ゲインはユニティに保ち、素材のサンプルレートと正確なフレーム範囲で、フェード・ディザ・正規化なしのFloat32 WAVを書き出します。別々のホストプロセスでプロジェクトを開いて書き出します。

```sh
python examples/sdk/check-vst3-sidechain-host-exports.py FIXTURE --evidence EVIDENCE --rate 44100
python examples/sdk/check-vst3-sidechain-host-exports.py FIXTURE --evidence EVIDENCE --rate 44100 --exports FIRST.wav REOPENED.wav
```

渡す `--peer` に別の試験素材ディレクトリとその2つの書き出しを指定すると、ホスト間でデコード後のPCMを比較できます。入力と4つのWAVを同じ参照と照合してから、PCMのハッシュを比較します。

```sh
python examples/sdk/check-vst3-sidechain-host-exports.py FIXTURE --evidence EVIDENCE --rate 44100 \
  --exports FIRST.wav REOPENED.wav --peer PEER_FIXTURE PEER_FIRST.wav PEER_REOPENED.wav
```

Windows x64の独立した2つのDAWで同じVST3バイナリを使用し、44.1 kHzの32,765フレームと48 kHzの131,069フレームで左出力が参照と完全に一致しました。右は無音でした。両レートとも、再読込前後およびホスト間で、デコード後のPCMがバイト一致しました。第2ホストは48 kHzで検出ルートを外して保存し、編集をUndoして復元した経路を書き出しました。そのPCMは再読込した有効なプロジェクトと一致しました。対象はオフライン音声です。コールバック期限、メモリー割り当て、物理出力は別の試験で扱います。

両ホストの識別情報、読み込んだモジュール、観測した経路、ネイティブプロジェクトとWAVのハッシュを記録するファイルは `capture.json`です。再検証例では `first` そして、 `peer` の各フォルダーに、2つのサンプルレートの入力・プロジェクト・書き出しを置きます。検証済みの参照記録の格納先は `probe` です。切断・復元したプロジェクトと復元後のWAVの格納先は `undo`です。ホストが報告した経路を対応するプロジェクトのバイト列に結び付け、DAWを起動せずに音声を再照合します。

```sh
python examples/sdk/replay-vst3-sidechain-host-pair.py CAPTURE --retain RETAINED
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-host-pair RETAINED --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

ローカル変更を含むビルドでは、基点のコミットを指定して下記のフラグを付ける。再検証ではプラグインをロードせず、保存したログとバイナリを証跡と照合する。証跡の対象は2つの参照用モジュールと観測したカウンター。

```text
--local-changes
```

SDKの適合試験マトリクスに含めるには、マトリクスの作成時に証跡のディレクトリを指定する。作成後にマトリクスを移動しても、4件の観測結果とファイルの照合情報は保持される。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --windows-sidechain-process-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

OS横断の配布比較では、Windowsの証跡を別途取得し、そのチェックアウトのコミットとアーキテクチャをWindowsマトリクスと照合する。受理した結果はWindowsの収録結果に記録する。全OS共通の可搬性試験とWindows固有のコールバック資源測定は、それぞれ再検証できる。

<a id="trace-the-vst3-processor-during-daw-playback"></a>
###### DAWの再生中にVST3プロセッサーを計測する

Windowsのサイドチェイン試験用モジュールを `OSTF_CPP_VST3_SIDECHAIN_HOST_TRACE=ON`」セット `OSTF_VST3_SIDECHAIN_TRACE_DIR` に既存の空ディレクトリを指定します。モジュールを読み込み、ソフトウェア音声バックエンドでプロジェクトのフレーム0からモノラル経路を再生します。停止後にプロセッサーをアンロードします。試験用モジュールは処理中に所定の上限内で呼び出し記録とチャンネル0のPCMを保持し、無効化後に両方を書き出します。

```sh
python examples/sdk/check-vst3-sidechain-callback-trace.py EVIDENCE HOST_OBSERVATION TRACE_MODULE TRACE.json TRACE.f32le
```

Windows x64のDAWでソフトウェア再生し、44.1 kHzの32,765フレームと48 kHzの131,069フレームが参照PCMとバイト単位で一致しました。プロジェクト位置は連続し、44.1 kHzでは470または471フレームの呼び出しが70回、48 kHzでは512フレームの呼び出しが256回ありました。処理時間の最長はそれぞれ25.0 µsと27.6 µsで、全呼び出しが各ブロックの時間内に収まりました。測定対象はプロセッサー本体です。呼び出し開始間隔は処理時間と分けて記録します。ホスト全体のコールバック、ヒープやI/Oの活動、物理出力は別途検証が必要です。

両方のサンプルレートを持ち運べるマトリクスに保存するには、計測用モジュールを記録フォルダーの直下に置き、各レートのプロジェクトの原本を `first.project`とします。ホストの観測記録、入力WAV 2本、トレースを下の構成にそろえます。参照用の検証記録と元ファイルの格納先は `probe/`.

```text
CAPTURE/
  ostf_vst3_sidechain_fixture.vst3
  probe/
    receipt.json
    ...
  44100/ and 48000/ (same layout)
    first.project
    host-observation.json
    program.wav
    detector.wav
    trace/
      vst3-sidechain-0.json
      vst3-sidechain-0.f32le
```

```sh
python examples/sdk/replay-vst3-sidechain-playback.py CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-playback CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

保存済みプロジェクトとモジュールの識別情報、参照素材と入力WAVの一致、トレースの時刻と参照PCMの一致を検証します。処理時間がブロックの長さを超えた呼び出しがあれば失敗します。ホストの起動やモジュールの読み込みは不要です。オフラインの書き出しとUndoはマトリクス内の別項目で検証します。

<a id="compare-device-playback-with-wasapi-loopback"></a>
###### デバイス再生をWASAPIループバックで照合する

同じ試験素材を48 kHzで実際の出力デバイスに再生します。再生前にDAWのPIDを対象にWASAPI観測ツールを起動し、パケットの時刻も記録します。試験素材の終端を過ぎてから停止します。プロセッサーのトレース、ホストの観測記録、ネイティブプロジェクト、プロセス収録の記録とステレオPCMを保管します。出力デバイスを分離できる場合は、同じツールでデバイス側のループバックも収録し、別に比較できます。

```sh
portable_dsp_c_wasapi --capture-process PID CAPTURE/process.f32le 48000 --packet-clock --event-wait --announce-ready --duration-ms 5800 > CAPTURE/process.json
python examples/sdk/check-vst3-sidechain-wasapi.py CAPTURE REFERENCE TRACE_MODULE NATIVE_PROJECT
```

```text
CAPTURE/
  host-observation.json
  process.json
  process.f32le
  endpoint.f32le (with --isolated-endpoint-output)
  trace/
    vst3-sidechain-0.json
    vst3-sidechain-0.f32le
```

先行無音の後にある最初の非ゼロフレームを起点に、右チャンネルの無音と出力の末尾を含む参照区間全体を照合します。ホストのPID、サンプルクロック、プロジェクトの識別情報、比較区間に重なるパケットのフラグも確認します。左のPCMがバイト単位で一致し、右が無音で、試験区間全体を収録し、各処理呼び出しがブロック時間内に収まった場合にプロセス収録は合格です。デバイス側の差は別に報告します。

Windows x64のDAWでは、48 kHzの参照PCMの131,069フレームすべてが、VST3本体とプロセス別ループバックの両方で一致しました。480フレームずつ274回処理し、最長は17.3 µsでした。初回はプロセッサー出力が一致しても、プロセス別ループバックの末尾8,544フレームが不足しました。プロセス収録が合格した試行でも、デバイス側の収録には参照との差があり、試験区間内にパケットの不連続がありました。測定対象はデジタル信号とプロセッサーの処理時間です。音響出力とホスト全体の処理期限は別途測定します。

<a id="distinguish-endpoint-level-from-missing-frames"></a>
###### デバイス出力レベルとフレーム欠落を分けて調べる

位置を識別できるWAVを生成し、48 kHzの同じモノラル主入力と検出入力に使います。試験用プロセッサーのゲインは0.35にします。プロセス別ループバック、分離したデバイス側ループバック、VST3のトレース、デバイスとセッションのレベル観測を同時に記録します。128フレーム分の符号の並びから、デバイス側の出力レベルに関係なく参照位置を特定できます。

```sh
python examples/sdk/check-vst3-sidechain-marked-wasapi.py CAPTURE --prepare
python examples/sdk/check-vst3-sidechain-marked-wasapi.py CAPTURE --verify TRACE_MODULE NATIVE_PROJECT
```

両方の収録について、マーカーの位置を報告します。デバイス側で位置の差が一定なら、記録したレベルを反映し、絶対許容差2⁻²⁴で全フレームを照合します。Windows x64の48 kHzで合格した試行では、−21.6058 dBを反映すると全フレームが一致し、最大絶対誤差は1.21 × 10⁻⁹でした。再試行でもVST3本体は参照と一致しましたが、プロセス別ループバックで−960フレーム、デバイス側で−864フレームの位置変化がありました。この区間にはデバイス側の不連続フラグがありました。プロセス側とデバイス側は個別に判定します。測定からデジタル収録の位置ずれを確認でき、これが生じた原因は未確定です。

比較結果を保管するには、収録フォルダーを `intact` そして、 `shifted`に分けます。生成したWAV、2種類のループバック、収録記録、ホストの観測記録、プロセッサーのトレースを各フォルダーに保存します。元のプロジェクトは `first.project` として各収録フォルダーに保存します。計測用モジュールは2つのフォルダーの親に置きます。

```sh
python examples/sdk/replay-vst3-sidechain-marked-wasapi.py PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-marked-wasapi PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

再検証では両方の結果を照合します。位置がずれた試行では、プロセス側のパケット時刻が直前のパケット長を超えて960フレーム分飛びましたが、不連続フラグはありませんでした。デバイス側では不連続フラグが立ち、デバイス位置が864フレーム飛びました。いずれも収録波形の位置ずれと対応しています。両区間のVST3呼び出しの開始間隔は約10 msで、プロセッサーのPCMは参照と一致しました。再検証の合格は、再生が不合格だった試行も含めて、保存された測定結果を再現できたことを示します。

<a id="compare-the-same-device-fixture-in-two-daws"></a>
###### 同じデバイス再生試験を2つのDAWで比較する

両DAWで同じ計測用モジュールと試験用WAVを使います。元のネイティブプロジェクトと、DAW実行ファイルの識別情報を記録します。再生開始時にフェードがかかる場合は、素材の前に無音を置き、最初の素材フレームの位置をホスト観測の `projectStartFrame` に記録します。参照区間内ではプロセッサーの位置が連続して進む必要があります。区間終了後の呼び出しには停止状態が含まれる場合があります。

```sh
python examples/sdk/compare-vst3-sidechain-marked-wasapi-hosts.py TRACE_MODULE \
  --first FIRST_CAPTURE FIRST_PROJECT FIRST_DAW_EXE \
  --peer PEER_CAPTURE PEER_PROJECT PEER_DAW_EXE
```

素材をフレーム0に置いた場合、2つ目のDAWではVST3本体は参照と一致しましたが、両方のループバックに512フレームの直線フェードが現れました。そのDAWで4,096フレームの無音を先に置くと、Windows x64の両DAWで、プロセッサーとプロセス別ループバックの全131,069フレームが一致しました。デバイス側のデジタル収録も、観測レベルを適用すると許容差内に収まりました。レベルをそろえた比較では参照区間全体の一致が必要です。1ブロックのランプで説明できるフェードも不合格として記録します。結果は今回のデバイスと再生設定に対応し、一般的なリアルタイム保証には追加の検証が必要です。

別の環境で再検証するには、一致した2つの収録を `first` そして、 `peer`に、片方のDAWで開始フェードが出た別試行を `start-fade`に保存します。上の2試行の例と同じ構成を使い、各ネイティブプロジェクトの原本は `first.project`. DAW実行ファイルは各環境に置いたままで、再検証には収録時に記録した識別情報を使います。

```sh
python examples/sdk/replay-vst3-sidechain-marked-wasapi.py HOST_CAPTURES --two-hosts
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-marked-wasapi-hosts HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

この項目の合格には、別々のDAWで一致した2つの収録と、片方のDAWで開始フェードが出た別の試行が必要です。再検証では一致した2試行に加え、開始フェードによる不一致と、1ブロックのランプで波形を説明できることを確認します。

<a id="compare-marked-clap-sidechain-playback"></a>
###### 位置マーカー付きCLAPサイドチェイン再生を照合する

生成したステレオ主入力とモノラル検出入力を48 kHzで使います。検出トラックの直接出力を止め、コンプレッサーの検出入力に送ります。しきい値は−18 dBFS、レシオは4:1です。無音を置いてから素材を再生し、プロセス別と分離したデバイス側の収録を、元のプロジェクトと収録記録とともに保管します。

```sh
python examples/sdk/check-clap-sidechain-marked-wasapi.py CAPTURE --prepare
python examples/sdk/check-clap-sidechain-marked-wasapi.py CAPTURE --verify CLAP_MODULE NATIVE_PROJECT
```

Windows x64の両DAWで、プロセス別ループバックの全131,069フレームがバイト単位で一致しました。デバイス側のデジタル出力も、観測レベルを反映すると最大絶対誤差1.94 × 10⁻⁹で一致しました。各経路で274個の位置マーカーが一致しました。圧縮前の音声でもマーカー位置は一致するため、圧縮後の波形全体も照合します。ここで確認するのはデジタルループバックです。プロセッサーの呼び出し時間と資源使用量は別途測定します。

CLAPの実機記録を移して検証する場合は、確認済みモジュールを最上位に置き、収録記録を `first` そして、 `peer`に分けます。各ネイティブプロジェクトは `first.project`とします。試験用WAV、ホストの観測記録、収録記録と両方のループバックを保管します。再検証では両方のプロセス収録のPCMをバイト単位で照合し、各デバイス収録は記録したレベルで確認します。

```sh
python examples/sdk/replay-clap-sidechain-marked-wasapi.py HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --clap-sidechain-marked-wasapi-hosts HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="measure-clap-sidechain-processing-on-a-device"></a>
###### CLAPサイドチェインのデバイス再生で処理を測定する

CLAPサイドチェインの試験用モジュールを、共有Debug CRTと以下の設定を使ってMSVC Debugでビルドします。トレースの保存先を設定し、計測の校正にはホストが読み込むCLAPモジュールそのものを指定します。位置マーカー付きの素材の前に無音を置き、素材の最初のプロジェクトフレームをホスト観測に記録します。

```text
PORTABLE_DSP_CLAP_NOTE_TRACE=ON
PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY=ON
OSTF_CLAP_NOTE_TRACE_DIR=TRACE_DIRECTORY
OSTF_CLAP_CALLBACK_TIMING=1
OSTF_CLAP_CALLBACK_PCM=1
OSTF_CLAP_CALLBACK_ACTIVITY_MODULE=CLAP_MODULE
OSTF_CLAP_CALLBACK_QPC_SPANS=1
```

```sh
python examples/sdk/check-clap-sidechain-device-callback.py CAPTURE CLAP_MODULE NATIVE_PROJECT TRACE_JSON
```

**必須の外部CLAPプリセット**を復旧する再生試験では、参照ホストと計測なしのCLAPモジュールで1秒のOSTFP試験素材を生成します。ステレオの主入力、モノの検出入力、許可するプリセット、照合済みの状態、参照PCMが得られます。各ファイルの識別情報と経路は `receipt.json` にあります。独立したホストで両方のWAVをフレーム0に配置し、`device-state.bin` を復元して検出入力を `clap-port.2` につなぎます。プロジェクトを保存して開き直し、音声デバイスの起動を待って48 kHzで再生します。フレーム48,000を過ぎてから再生を止め、計測モジュールが記録を書き出すまで待ちます。

```sh
python examples/sdk/tools-editing/prepare_restored_sidechain_callback.py CLAP_REFERENCE_HOST CLAP_MODULE FIXTURE_OUTPUT
python examples/sdk/check-restored-sidechain-callback.py TRACE_JSON FIXTURE_OUTPUT/reference.f32le --rate 48000
```

別のOSでオフライン復旧を再現するには、生成した `source.ostfp`、`receipt.json`、`reference.f32le`、`authorized-preset.bin` をまとめて移し、そのOS向けのCLAP参照ホストとモジュールで以下を実行します。プリセット未指定、バイト列不一致、古い原本ハッシュを拒否したうえで、明示的に指定したプリセットで試聴を再実行します。同じホストでは256フレームと509フレームの分割でPCMが完全に一致する必要があります。別OSから持ち込んだ参照PCMとは絶対誤差2⁻²²以内で照合し、バイト一致の有無も記録します。配布CIはLinuxで素材を作り、同じOSTFPをWindowsとmacOSで開き直します。対象は参照ホストのオフライン処理です。

```sh
python examples/sdk/tools-editing/replay_restored_sidechain_callback.py CLAP_REFERENCE_HOST CLAP_MODULE FIXTURE_OUTPUT FIXTURE_OUTPUT/authorized-preset.bin
```

`--verify-reset` を付けると、CLAPの明示的なリセットを検証できます。参照ホストはサイドチェイン入力が最大のフレームまで処理し、リセットせず冒頭のブロックを再処理して、検出器の履歴が出力に影響することを確認します。その後、リセットして両方のブロックサイズで全区間を再処理します。PCMと保存済みプリセットのバイト列は検査前と一致する必要があります。このオフライン検査はプロセッサーのリセット動作を対象とします。実DAWのトランスポートとコールバックの安全性は個別に検証します。

Windows x64のWASAPIホストでは、フレーム0〜47,999のPCMが完全に一致しました。対象範囲に重なる334回の処理は144フレーム単位で、最長305.1 µsでした。校正済みのDebug CRT計測では確保と解放が0件でした。ホストプロセス全体では書き込み1件とその他のI/Oが1件記録されました。この試験で計測したのはプロセッサーの出力です。I/Oの発生元とブロッキングは未検証です。

2つのホストのトレースを1つの参照PCMと照合するには --peer-trace を指定します。2台目のホストでクリップの開始位置が異なる場合は --peer-start で指定します。両方のトレースに比較区間全体が必要です。一方でもコールバックがブロック時間を超えるとコマンドは失敗します。レポートにはホストごとの処理時間と資源の実測値を記録します。各トレースと一緒にホストのビルド、ネイティブプロジェクト、モジュールの識別情報を保管してください。

```sh
python examples/sdk/check-restored-sidechain-callback.py PRIMARY_TRACE REFERENCE_PCM --rate 48000 --start 0 --peer-trace PEER_TRACE --peer-start 4096
```

コールバックZIPの再検証では、2つのホストの初回と再読込後を、同じステレオFloat32の参照音声と比較します。ZIP内のWAVの識別情報、サンプルクロック、必須プリセットの紐付けも照合します。ホストごとのコールバック区間と資源の観測値を取得できます。

```sh
python examples/sdk/replay-restored-sidechain-bundle.py CAPTURES_ZIP --expected-sha256 REVIEWED_SHA256
```

復旧済みサイドチェーンの再開検査では、先頭フレームから始まる2回の再生を分けて照合します。素材途中での停止、素材の開始が先頭より後にある場合の無音、再開後の参照音声との完全一致、コールバックの期限内完了を確認します。Windows x64のNull Audioでは48回のコールバック後に停止し、再開後の112回で参照音声の全48,000フレームが一致しました。CLAPのリセット呼び出しは記録されていません。ブロッキングI/Oとデバイス出力は未計測です。

```sh
python examples/sdk/check-restored-sidechain-restart.py TRACE_JSON REFERENCE_PCM --rate 48000 --start 4096
```

再生中に先頭へ戻るシークを確認するには、検証済みの48 kHzプロジェクト `reviewed.rpp` を新しい計測用ディレクトリに置きます。復旧した主入力と検出器入力をプロジェクトのフレーム0に置き、照合済みのCLAPプリセットとサイドチェイン配線を使います。隔離した48 kHzのWASAPIホストで `OSTF_SIDECHAIN_PEER` に計測ディレクトリ、`OSTF_CLAP_NOTE_TRACE_DIR` にそのトレース用ディレクトリを指定し、`OSTF_CLAP_CALLBACK_PCM=1` と `OSTF_CLAP_CALLBACK_TIMING=1` を設定します。リンク先のLuaスクリプトを実行し、生成された `transport.txt` をプロセッサーのトレースと一緒に渡します。検証器はシーク前後の再生状態、計測時刻上で隣り合うコールバック、シーク前後のPCM一致を確認します。

[ホスト操作用のLuaスクリプト](../../../../examples/sdk/tools-editing/reaper-restored-sidechain-live-seek.lua)

```sh
python examples/sdk/check-restored-sidechain-restart.py TRACE_JSON REFERENCE_PCM --rate 48000 --start 0 --live-seek-log TRANSPORT_LOG
```

別のWindows x64ホストでも、Null Audioと同じ復旧済みプリセットで再生中のシークを再現しました。このプロジェクトでは両方の入力をフレーム4096から配置しています。先頭に戻る操作は移動先を返し、ホストの位置カウンターは進み続けました。プロジェクト時刻が先頭へ戻ったこととコールバックが隣接していたことは、CLAPトレースで確認しました。この配置では同じ検証器に `--start 4096` を指定します。両ホストでシーク後の48,000フレームが参照と一致しました。

負荷を計測する場合は `OSTF_CLAP_CALLBACK_ACTIVITY_MODULE` に計測用CLAPモジュールのパスを指定し、`OSTF_CLAP_CALLBACK_QPC_SPANS=1` を設定します。`--require-activity` を付けると、校正済みカウンターのないトレースを拒否します。シーク前の最後とシーク後の最初のコールバックについて、両側の全再生区間とは別に集計します。ホストのログでは要求した `seekTarget` と、ホストが示す任意の `seekAfter` を個別に記録できます。実際に戻った位置はCLAPのタイムラインで確認します。QPCの差はコールバック間の経過時間です。I/Oはホストプロセス全体の計数で、スケジューラーの待機と機器出力には個別の計測が必要です。

独立したWindowsの待機サンプルを照合するには、シーク中に `callback-wct HOST_PID DURATION_MS` を実行してJSON出力を保存します。シークのホストログとコールバックのQPC記録に加えて、`--wait-samples WCT_JSON` を指定します。同一スレッドのコールバックに完全に収まるサンプルを数え、前後の区間と境界の2コールバックについて観測範囲を個別に返します。Null Audioの試験では校正済み観測器が35件を採取しました。対象コールバックに収まるサンプルがなく、スケジューラーの待機は未確認です。

特定のコールバックスレッドを観測するときは、同じ起動中のホストで行ったリハーサルのトレースからスレッドIDを特定し、`callback-wct` の第3引数に指定します。検証器は計測した再生に対象スレッドが含まれることを確認します。別のスレッドで処理された区間は観測対象外です。スレッドを絞った試験では、最短の問い合わせは約29 ms、最長のコールバックは約0.30 msでした。検証結果には両方の時間と、コールバックに収まり得る長さの問い合わせ件数を出します。スケジューラーの待機を確認するには、より細かい時刻での計測が必要です。

WASAPIを使う別のWindows x64ホストでも、素材をプロジェクトの先頭に置き、先頭から再開した後の48,000フレームすべてが参照と一致しました。コールバックは停止前164回、再開後374回でした。CLAPのリセット呼び出しと、演奏中に計測したメモリ確保・I/Oのカウンター増加はありませんでした。ブロッキングと物理出力は未計測です。

出力を照合するときは、冒頭に無音を確保するため両方のクリップをプロジェクトのフレーム4,096に置きます。`OSTF_CLAP_CALLBACK_QPC_SPANS=1` を有効にし、WASAPIで対象プロセスとデジタル出力を個別に取得します。パケットの時計情報と音量の観測値も記録します。保存前後の結果を比較できるよう、初回の再生と、保存したプロジェクトを別プロセスで開き直した後の再生で、以下をそれぞれ実行します。プロセス出力は参照PCMとバイト単位で照合します。デジタル出力は観測されたデバイス音量を反映して比較し、両端のQPC時刻を記録します。

```sh
python examples/sdk/check-restored-sidechain-callback.py TRACE_JSON FIXTURE_OUTPUT/reference.f32le --rate 48000 --start 4096 --wasapi RECEIPT_JSON PROCESS_PCM ENDPOINT_PCM
```

2つ目の独立したWindows x64ホストでは、初回と別プロセスでの再オープン後の両方で、プロセッサーとプロセスの出力が48,000フレームすべて一致しました。デジタル出力は観測音量の−20.398 dBを反映して一致し、最大絶対誤差はフルスケール比で1.93 × 10⁻⁹でした。いずれも480フレームのコールバック101回が対象で、最長は初回179.4 µs、再オープン後240.8 µsでした。Debug CRTで観測されたメモリー確保と解放は0件です。ホスト全体のI/Oの発生元、ブロッキング、アナログ出力は未検証です。

同じプロジェクト区間で待機を調べるには、待機とファイルI/Oの校正イベントを含む欠落のない記録を `--wait-trace NORMALIZED_QPC_JSON` で指定するか、別プロセスのWCTサンプラーの記録を `--wait-samples WCT_RECEIPT_JSON` で指定します。WCTの照会は、同じスレッドのコールバック内に照会の開始から終了までが収まる場合に限り、そのコールバックに関連付けます。独立ホストでは両試験とも校正用ミューテックスの待機を検出しました。初回48件、再オープン後50件の照会のうち、各101回の対象コールバックに収まった照会は0件で、結果は `no-attributed-samples` でした。音声の照合は通過しました。待機とファイルI/Oの発生元を確認するには、対象区間をカバーする独立したイベント計測が必要です。

イベント記録では、`matchedEvents` と `affectedProjectFrames` がコールバックと同じスレッドのイベントを示します。`otherThreadsInHost` には、同じホストの別スレッドでコールバックと時刻が重なったイベントが入ります。別スレッドでの同時発生だけでは、コールバックがそれを待ったかは分かりません。複数スレッドの処理区間にまたがるイベントは両方の集計に現れる場合があります。今回の環境では、対象プロセスを指定してもWindowsのファイルイベントの取得がアクセス拒否になり、独立したファイルI/Oの実測結果は得られませんでした。

48 kHzで独立した2つのWindows x64 DAWを測定しました。CLAP本体は全131,069フレームが参照PCMとバイト単位で一致し、デジタルループバックの照合も通過しました。480フレームずつ274回の処理では最長354.2 µs、512フレームずつ256回では最長184.9 µsでした。校正済みのコールバックスレッドのDebug CRTでは、両試行とも確保・解放は0件でした。ホストプロセスのI/Oカウンターは最初の試行でその他の操作を17件記録し、2回目は増加しませんでした。これらのカウンターで分かる範囲はプロセス全体の件数です。プラグインへの帰属とブロッキングの有無は未確定です。処理時間の測定対象は記録区間のプロセッサー本体です。

両方の処理計測を保存するには、上記のCLAP再生記録と同じ構成で、計測用モジュールを用います。各DAWのフォルダーに `trace/callback.json` と、そのJSONが指定するPCMファイルを同じ場所に入れます。トレースのバイト列とPCMのファイル名は原本を保ちます。再検証では、校正済みの資源計測、測定したブロック長に対応する時間内での処理成功、対応するデジタル収録を照合します。

```sh
python examples/sdk/replay-clap-sidechain-marked-wasapi.py CALLBACK_CAPTURES --callbacks
python examples/sdk/check-sdk-adoption.py MATRIX --clap-sidechain-device-callback-hosts CALLBACK_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

両方のSDKとネイティブC ABIライブラリをビルドし、保存済みの同じ収録をPortable DSPの保存グラフと照合します。

```sh
python -B examples/sdk/replay-clap-sidechain-marked-wasapi.py CALLBACK_CAPTURES --callbacks \
  --native PORTABLE_DSP_C_LIBRARY --save-graph compared-sidechain.ostfp
```

グラフには収録用のステレオ音声と直接接続したモノ検出信号を渡し、しきい値を−18 dBFS、レシオを4:1、リリースを50 msに設定します。測定したブロック境界を素材の区間に切り詰め、各ホストの分割をC ABIで再現します。保存済みのWindows試験では、両SDKの出力をFloat32に丸めるとバイト一致しました。C ABIの両分割も、CLAP出力側で照合済みの131,069フレームと一致しました。レポートには完全一致と最大絶対誤差を個別に記録します。この照合は48 kHzの収録済みコールバックを使います。

<a id="verify-stereo-routing-at-441-khz"></a>
###### 44.1 kHzでステレオのルーティングを検証する

8,191フレームの素材を生成して、44.1 kHzで保存グラフ、C ABI、CLAP参照ホストを照合します。素材には左右で異なるステレオ音声と、有音・無音区間のあるモノ検出信号が含まれます。準備コマンドは入力と期待出力のWAV、OSTFPグラフ、ハッシュを書き出します。参照試験はチャンネルごとの最大誤差を報告し、ブロック分割を変えてもFloat32出力が一致することを確認します。

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --prepare
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE \
  --reference PORTABLE_DSP_C_LIBRARY CLAP_HOST SIDECHAIN_MODULE
```

DAWでコールバックを収録するときは、両方のWAVをプロジェクトのフレーム4,096に配置し、フェードを無効にします。ステレオ音声はメイン入力に、モノの検出信号はサイドチェインに等倍で送り、検出信号は聴取用ミックスに送りません。コンプレッサーは−18 dBFS、4:1、リリース50 msに設定します。CLAPのタイミングとPCMを収録しながら、プロジェクトのフレーム0から再生します。保存済みプロジェクト、モジュール、ホストの識別情報を収録と一緒に残します。CLAP処理出力を44.1 kHzで比較し、出力デバイスの周波数が異なるときは個別に記録します。

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON
```

追加 `--device-capture CAPTURE_DIRECTORY` を指定すると、同じ再生で収録したWASAPIの2経路を比較できます。次のファイルを `ready.json`, `process.json` （出力デバイスの収録記録を含む）、 `process.f32le` そして、 `endpoint.f32le` ひとつのフォルダーに保存してください。検証ツールは、3つの観測を同じプロセスと収録開始時刻に結び付けます。経路ごとの実測サンプルレート、信号の始端と終端に対応するパケットの位置、共有クロックでそろえたデジタル2経路の比較結果を報告します。48 kHzの収録を44.1 kHzの参照と比較すると、レート不一致を報告します。信号の始端だけをそろえた波形の差は、クロックによる照合結果と個別に記録します。

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON \
  --device-capture CAPTURE_DIRECTORY
```

再生対照では、新しいプロセスを起動し、期待出力のWAVをフレーム4,096に置いて、等倍のゲインでエフェクトを使わずに再生します。デバイスとWASAPIのペア収録手順をそろえます。対照のフォルダーに収録結果、検証済みの素材WAVを複製した `program.wav`、保存済みプロジェクト、 `control.json`を保存します。対照の記録には、観測したプロセス、素材のサンプルレートと範囲、エフェクト数、選択したデバイス、保存済みプロジェクトのファイル名とハッシュを記載します。検証ツールは、時刻の重なりが実処理と対照の両方にあるかを調べ、プロセス同士とデバイス同士を、それぞれ実測された収録レートで比較します。

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON \
  --device-capture CAPTURE_DIRECTORY --playback-control CONTROL_DIRECTORY
```

Windowsでエフェクトをロードせずに行った2回の対照試験でも、48 kHzのタイムスタンプの重なりが再現しました。信号の開始位置をそろえた実処理と対照の収録は各経路で8,982フレームでした。最大絶対差はプロセス側で1.79 × 10⁻⁷、デバイス側で2.24 × 10⁻⁸でした。44.1 kHzの処理出力は引き続き参照とバイト一致しました。

レポートは、パケットごとのデバイス位置を使って収録済みの信号区間も検査します。連続と判定するには、区間に含まれるパケットのデバイス位置が進み、区間内の境界に欠落、重複、無効な位置がないことが必要です。デバイスのフレーム範囲は終端を含まず、収録側のサンプルレートで記録します。Windowsでの試験では、実処理と対照2回のすべてで、出力デバイス側の8,982フレームが連続しました。プロセス位置は進まなかったため、位置による検証は未確定です。共有クロックでの照合では引き続きタイムスタンプの重なりが検出されます。

用途 `--peer-callback PEER_TRACE_JSON` を指定すると、同じプロジェクトレートと再生区間の2つ目の処理出力を比較できます。検証では、クロックを観測した別プロセスの収録を要求し、Float32出力の一致を報告します。独立した2つのWindowsホストで、44.1 kHzの8,191フレームがすべて一致しました。ブロックサイズはそれぞれ441と1,024フレームです。1台目は音声デバイス、2台目はソフトウェア出力を使いました。収録ごとにホストとプラグインの識別情報、再生方式を保存してください。

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON \
  --peer-callback PEER_TRACE_JSON
```

ローカルのPortable DSP C ABIライブラリーを指定すると、収録済みのCLAPサンプルと直接比較できます。C ABIには各ホストの試験区間内にある実測ブロック境界を渡します。チャンネル別の誤差、Float32の完全一致、3種類の配線対照で最初に差が生じた位置を報告します。対照は、主入力の左右入れ替え、検出入力の切断、検出入力の1フレーム遅延です。C ABIは同じ入力から対照を生成し、各試行の前に状態をリセットします。

```sh
python -B examples/sdk/replay-clap-stereo-host-pair.py HOST_CAPTURES --native ABI_LIBRARY
python -B examples/sdk/replay-adoption-bundle.py --stereo-sidechain-library ABI_LIBRARY
```

PCMを読み込む前に、フレーム数、主入力のチャンネル数、サイドチェーンのポートIDとチャンネル数を指定してpreflightPortableDspSerialまたはpreflight_portable_dsp_serialを呼びます。オフラインレンダーと同じグラフ、配線、資源上限を確認し、照合した原本とDSP文書の識別情報、要求した出力フレーム数、検出入力を使うか無音を使うかを返します。readyは予定した入出力構成と資源上限の検査結果です。サンプル値はレンダー時に検査します。

```sh
python -B examples/sdk/check-dsp-parameter-contract.py --require-pointers --require-preflight
```

ライブラリがcompressor-preflightを宣言する場合、ネイティブホストはハンドルを作成する前に、主入力と検出入力のチャンネル数、クロック、ブロック長、カーブイベント数と作業領域の上限を照合できます。診断は拒否した項目を返します。上限を超える場合は必要な作業領域を確認できます。構成が有効でも、メモリー確保や音声処理の段階で失敗することがあります。

この照会の対象は準備前のC ABIコンプレッサーです。スクリプト側の事前診断は、保存されたOSTFPのグラフ、関連する参照、予定するオフライン処理を検査します。ネイティブ照会にはホストが選んだプロセッサー設定を渡します。

正式配布のSDK 1.0.0では、検出入力と主入力のチャンネル数を揃える必要があります。このステレオ主入力とモノラル検出入力の素材では、1.0.0の両SDKがSDK.INVALID_ARGUMENTを返します。検出入力もステレオにした対照は、1.0.0と1.1.10の両方で基準のFloat32 PCMと一致します。原本の素材を再現するには、1.1.10などモノラル検出入力に対応した版を使います。

<a id="verify-two-overlapping-instrument-voices-through-device-playback"></a>
###### 重なる2声部をデバイス再生で検証する

認可済みの2インスタンスの試奏を、プロジェクトの12,000フレーム分の無音を付けて開き直します。元のプロジェクト、再生時のノートとパラメーターの記録、復元されたプリセットのバイト列、オフラインのミックス、2声部目のソロを保管します。同じ実行で、プロセス別とデバイス側のループバックも収録します。

```sh
python examples/sdk/check-instrument-pressure-device-playback.py CAPTURE CLAP_MODULE NATIVE_PROJECT \
  PRESET_OSTFP PRESET_BYTES SECOND_SOLO_WAV OFFLINE_MIX_WAV FIRST_TRACE SECOND_TRACE
```

Windows x64の2つのDAWで、確認済みの発音・消音位置を維持し、試奏開始から3,600フレームで最初の声部だけを変化させました。一方はノートへのPressureを送り、もう一方は分離した最初の音源に認可済みのゲイン変換を適用しました。2声部目は、どちらのDAWでもソロ参照と一致しました。各12,000フレームのプロセス収録はそれぞれのオフライン参照とバイト一致し、デバイス側の最大絶対誤差は観測レベルで4.77 × 10⁻¹⁰でした。検証範囲は指定のプリセットと再生設定で動く2つの独立した音源インスタンスです。

デバイス再生の比較資料は、ネイティブPressureの試行を `first`、分離した音源にゲインを適用した試行を `peer`、同じDAWでPressureをそのまま送る対照試行を `loss`に保存します。認可済みのOSTFP、プリセットのバイト列、計測したモジュールは共通の親フォルダに置きます。対照試行には、保存したPressureの観測記録と無加工のオフラインミックスを含めます。

```sh
python examples/sdk/replay-instrument-pressure-device-playback.py HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-pressure-device-playback HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

2つ目のDAWの対照試行では、3,600フレーム目のPressureイベントがプロジェクトに保存され、両方のノートが発音・消音しました。どちらの音源にもPressureは届かず、プロセス収録とデジタル出力は無加工のミックスと一致しました。再検証では、Pressure未伝達と、Pressure・分離ゲイン経路の出力一致を個別に確認します。

<a id="verify-a-master-capture-at-a-second-sample-rate"></a>
###### 第2サンプルレートでマスター収録を検証する

受け側DAWが報告したレートでOSTFPとWAVを準備する。マスターのみを収録した場合は、ルーティングの証跡に次の項目を追加する。

```text
routing.json:
  captureScope = "master-only"
  masterClock.audioBackend = observed backend
  masterClock.phases.{active,detached,undo,reopened} = {sampleRateHz, frames, processId}
```

再検証では各段階の実測レートとフレーム数を準備時の値と比較し、再読込には別プロセスを要求する。結果には収録範囲が明示される。従来の証跡では引き続きプロセスPCMが必須。

Windows x64のDAWはDummy Audioで44.1 kHz、256フレームを報告した。接続中・解除後・Undo後・別プロセスでの再読込後の各720フレームは参照値と一致し、最大絶対誤差は `3.725290298461914e-09`。試験素材は48 kHz版と同じVST3状態を保持し、クリップを同じスコア上のTickに置く。DAW上の収録開始位置はフレーム4096。44.1 kHzで収録したのはマスターのみ。WASAPI共有エンドポイントは48 kHzを報告した。物理出力とコールバック内の資源使用は今回の検証範囲外。

<a id="compare-two-observed-master-block-partitions"></a>
###### 実測した2種類のマスターブロック分割を比較する

タイムラインに合わせた各収録にブロックの観測記録を追加します。ホストが報告したブロックサイズと、比較区間に重なるすべてのマスターブロックの全範囲を記録します。再検証では両端のブロックを比較区間に合わせ、欠落や重複を確認して、観測した分割を比較します。

```text
first/blocks.json
second/blocks.json
blocks.json:
  format = "OSTF-NativeSidechainHostBlocks-1"
  routing = {byteLength, sha256} of routing.json
  phases.{active,detached,undo,reopened}:
    project = {byteLength, sha256} of the saved project
    master = {byteLength, sha256} of the timeline-aligned master PCM
    nominalBlockFrames = host-reported block size
    rows = [[hostStartFrame, frameCount], ...]
```

2つの収録フォルダを同じ親フォルダに保存します。OSTFPの原本、準備済みの入力、ホストのビルド、配置位置が完全に同じ収録を比較します。4段階のマスターとプロセスPCMを個別に報告します。

```sh
python examples/sdk/compare-native-sidechain-live-blocks.py PAIR
python examples/sdk/check-sdk-adoption.py EVIDENCE --native-sidechain-block-evidence PAIR
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

Windows x64のホストで48 kHzのとき、128フレームの要求に対して144フレームのマスターブロックが得られ、1,024の要求に対して1,024フレームが得られました。どちらの分割でもマスターとプロセス収録の全段階で同じ3,000ステレオフレームが得られました。ブロック記録の観測点はマスターです。プラグインの個々のコールバックの処理時間やメモリー確保は別途計測します。

<a id="compare-the-master-tap-and-the-process-capture"></a>
###### マスター出力とプロセス収録を照合する

マスターにゲイン1の観測点を置き、デバイスへの出力前にステレオFloat32を収録します。そのコールバック記録と、同じ再生のプロセス収録を保存します。各ストリームを最初の非ゼロフレームでOSTFP参照値と個別に位置合わせし、信号がない場合や、値が異なる区間を記録します。この位置合わせは音声の一致を測ります。観測点間の絶対遅延の測定には共通クロックが必要です。

```sh
python examples/sdk/check-native-sidechain-master-playback.py VERIFIED_CAPTURES MASTER.json MASTER.f32 PROCESS.json PROCESS.f32le HOST.project
```

マスターの観測点を追加して新規プロセスで6回再読込し、マスターPCMは全件で一致しました。収録準備通知の直後に再生した3回ではプロセス収録全体が無音でした。1秒後に再生した3回では両観測点で一致しました。今回の差はマスターの観測点より後ろで生じています。デバイスへの出力経路とループバック収録のどちらに起因するかは未特定です。このタイミング結果は今回の構成での観測です。 [照合スクリプト](../../../../examples/sdk/check-native-sidechain-master-playback.py)

<a id="observe-the-shared-endpoint-in-the-same-run"></a>
###### 同じ試行で共有モードの音声出力先を観測する

Windowsの隔離した試験用出力では、WASAPIプローブがプロセスの収録と同時に既定の再生エンドポイントのPCMを保存できます。指定サンプルレートのステレオFloat32共有モードを使います。観測したアクティブな再生セッションを調べ、対象プロセスのセッションがあることを確認します。他のアクティブなセッションを検出すると保存を拒否します。

```sh
portable_dsp_c_wasapi --capture-process PID PROCESS.f32le --packet-clock --event-wait --announce-ready --isolated-endpoint-output ENDPOINT.f32le
python examples/sdk/check-native-sidechain-master-playback.py VERIFIED_CAPTURES MASTER.json MASTER.f32 PROCESS.json PROCESS.f32le HOST.project --endpoint-receipt ENDPOINT.json --endpoint-pcm ENDPOINT.f32le
```

プローブは、プロセス収録の記録内にエンドポイントの記録を出力します。照合コマンドにはそのオブジェクトを別ファイルに保存して渡します。3つの音声を照合し、各収録のパケットフラグを調べます。不一致、全区間ゼロ、パケットの不連続も観測結果として保存できます。エンドポイントは物理出力の手前にある音声エンジンの観測点として扱います。

<a id="run-the-two-observers-independently"></a>
###### 2つのループバックを個別に実行する

音声出力先の基準を取るには専用コマンドを使います。マスターと照合するときは音声出力先の収録種別を指定します。プロセスだけを収録する試験では、プロセス収録コマンドと既定の照合モードを使います。観測プロセスを分けて同時収録を試す場合は、同じDAWプロセスを指定して両コマンドを起動し、それぞれの準備通知を待ってから再生します。

```sh
portable_dsp_c_wasapi --capture-isolated-endpoint PID ENDPOINT.f32le
python examples/sdk/check-native-sidechain-master-playback.py VERIFIED_CAPTURES MASTER.json MASTER.f32 ENDPOINT.json ENDPOINT.f32le HOST.project --capture-kind endpoint
```

<a id="hand-the-selected-sidechain-inputs-to-a-dawproject-receiver"></a>
###### 選択したサイドチェイン入力をDAWprojectで引き継ぐ

DAWprojectを書き出す前にプレビューを確認します。2つのFloat32 WAVは、プログラム入力と検出入力を同じサンプル時刻に配置します。検出トラックはミュート状態で読み込まれます。プレビューには元のルートとネイティブ状態の識別情報、元のOSTFPに保持される項目が記録されます。このプレビューを承認してからファイルを書き出します。 [DAWprojectの仕様とスキーマ](https://github.com/bitwig/dawproject#format-specification)

```sh
python examples/sdk/export-sidechain-dawproject.py PROJECT.ostfp ROUTE DEVICE clap PLUGIN PORT --frames 3000 > preview.json
python examples/sdk/export-sidechain-dawproject.py PROJECT.ostfp ROUTE DEVICE clap PLUGIN PORT --frames 3000 --accept preview.json --output HANDOFF.dawproject > export.json
```

受信側のDAWでは、検出トラックを音が出るミックスから外し、ミュートを解除してエフェクトの補助入力だけに接続します。書き出した検出用WAVには保存済みの検出ゲインが適用済みです。Windows x64の1つのDAWでは、ミュートした読み込み直後とルート切断後の出力がドライ入力に一致しました。ホストでルートを設定した後は、有効時、Undoで復元した後、別プロセスでの再読込後のWAVが3,000フレームにわたり参照値と一致し、互いにバイト単位でも一致しました。

```sh
python examples/sdk/check-sidechain-dawproject-receiver.py PROJECT.ostfp export.json HANDOFF.dawproject \
  --host-build "Name, version, OS and architecture" --muted-import MUTED.wav --active ACTIVE.wav --detached DETACHED.wav \
  --undo UNDO.wav --reopened REOPENED.wav --saved-project ACTIVE_PROJECT --undo-project UNDO_PROJECT --reopened-project REOPENED_PROJECT
```

<a id="replay-the-saved-dawproject-sidechain-route"></a>
###### 保存したDAWprojectのサイドチェインルートを再検証する

以下のファイルを一つのディレクトリに集めます。各プロジェクトには受信ホストが保存したバイト列を格納し、Float32 WAVと対にします。再読込時の記録は新しいホストプロセスで取得します。

```text
source.ostfp
handoff.dawproject
export.json
routing.json
{muted-import,active,detached,undo,reopened}.project
{muted-import,active,detached,undo,reopened}.wav
```

ルートの観測記録には以下のフィールドを使います。各ファイルをバイト長とSHA-256で識別します。OSTFPとDAWprojectの識別情報、およびサンプルクロックは書き出しレポートから取得します。5段階すべてで両トラックのIDを維持します。

```text
format = "OSTF-SidechainDawprojectRouting-1"
archive, dawproject = {byteLength, sha256}
clock = {sampleRateHz, startFrame, frames}
host = {name, version, os, architecture}
phases.{mutedImport,active,detached,undo,reopened}:
    project, pcm = {byteLength, sha256}
    tracks = {program, detector}
    detector = {output, muted, faderGainDb, pan, otherDestinations}
    device = {format, pluginId, state: {byteLength, sha256}} | null
    route = {sourceTrackId, destination, tapPoint} | null
```

読み込み直後は検出トラックをミュートし、メイン出力に接続します。その後はメイン出力を切り離し、ミュートを解除します。5段階すべてでフェーダーは0 dB、パンは中央で、追加の出力先はありません。読み込み直後にエフェクトは未挿入です。有効化、Undo、再読込では、同じ検出トラックIDからフェーダー後段（postFader）の信号をエフェクトのサイドチェイン（device-sidechain）に送ります。読み込み直後と接続解除後のルートはnullです。

```sh
python examples/sdk/replay-sidechain-dawproject-receiver.py CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --sidechain-dawproject-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

元のOSTFPからエフェクト適用前と適用後の参照PCMを再計算し、5つのWAVを照合します。ルートの観測記録が、各段階で保存したプロジェクトとWAVを正確に識別することも確認します。プロジェクトのバイト列はそのまま証拠として保存します。観測記録を出した受信ホストで、検証者は元の保存ファイルを独立に確認できます。 [再検証スクリプト](../../../../examples/sdk/replay-sidechain-dawproject-receiver.py)

<a id="seek-latency-matched-bypass-and-tail"></a>
### シーク・遅延を揃えたバイパス・末尾の残響

2回のVisitを持つスコアで、テンポ変更を挟む同じ区間を繰り返します。48 kHzと96 kHzで各フレームの元位置を確かめ、再生計画の直後のフレームを拒否します。取得したVisitの時刻に基づいてゲインを変更します。

バイパス中は原音に同じ遅延をかけ、処理経路も動かし続けます。シーク位置まで再処理し、そこまでの出力を捨てると状態を再現できます。リセット試験では同じフレームから遅延とゲインを初期化して開始します。計画の終端以降はゼロを入力して遅延の残響を出力します。

Pythonから既存のABI 1のゲイン平滑化と固定遅延を呼び出します。JavaScriptはOSTFPを再読込し、期待するPCMを独立に計算します。連続処理、再処理した区間の出力、リセット後の出力、末尾の残響を個別に比較します。この例ではホストが即時切替を選び、オフラインPCMを検証します。連続コールバックの所要時間と独立したDAWの動作には別の検証が必要です。

```sh
python sdk/portable-dsp/examples/c-api/check_transport_seek.py PATH_TO_SHARED_LIBRARY examples/sdk --export artifacts/transport-seek
node examples/sdk/check-transport-seek.mjs artifacts/transport-seek
```

[Score](../../../../examples/sdk/transport-seek.ostf) · [入力ベクトル](../../../../examples/sdk/transport-seek-vectors.json) · [ネイティブのシーク試験](../../../../sdk/portable-dsp/examples/c-api/check_transport_seek.py) · [JavaScriptのシーク検証](../../../../examples/sdk/check-transport-seek.mjs)

事前確保するC++ヒープ試験では、ゲインと2つの固定遅延を組み合わせ、バイパスの切替、遅延の末尾、コールバック外でリセットした直後のブロックを処理します。Windows x64では、これらの処理ブロック中にC++のメモリー確保や解放は観測されませんでした。

<a id="tools-acceptance"></a>
## Toolsの受入試験

TypeScript SDKをビルドし、リポジトリのルートから付随文書の編集試験を実行します。公開例から試験データを生成し、プレビュー、保存、再読込、Undo、同時保存の結果を報告します。記録にはSDKとホストのハッシュ、プロジェクトのハッシュ、拒否理由が含まれます。

```sh
npm run build --prefix sdk/typescript
python examples/sdk/tools-editing/check_companion_edits.py --artifacts artifacts/tools-companion
python examples/sdk/tools-editing/check_companion_edits.py --verify artifacts/tools-companion
```

参照例は、添付素材を紐付けたProductionルート、有効なExpression、歌詞付きスコアでのノート分割を扱います。受入試験では、JSONリクエストの意味が一致することと、添付素材と復元後のプロジェクトのバイト列が一致することをそれぞれ確認します。

再照合コマンドは、保存したレポートとプロジェクトのファイルを使って、Toolやホストを起動せずに編集結果を確認します。ディレクトリは移動できます。 `--summary`を指定すると、取得レポートのハッシュ、取得環境、照合環境、検証した件数をJSONで返します。

プロジェクト事前照会にはホストとToolの記述子、選択範囲、ユーザーが対象を選んだときに記録したプロジェクトの正確なSHA-256を渡します。結果はスコア版、該当する場合はパッケージ版、編集提案版1、準備した入力とリクエストの識別情報を示します。プロジェクトの変更、選択範囲の解決失敗、実行時の能力取り下げには、構造化された理由を返します。成功結果は準備ができたこと、または提案を要求できることを示します。返答の検証と適用・Undoはホストが担当します。

ベロシティ変更、音階の追加、ノート分割を依頼する前に、参照ホストはSDKの共通パッケージ検査を使います。添付素材が紐付いた単純なProductionルートは検査を通ります。有効なExpressionがあれば、対象の文書パスと理由コード `expression-state` を、ホストがToolに接続する前に返します。

ノート分割では、メモリー上で空の分割提案を使い、元のスコアと選択範囲も検証します。たとえば、現在の書き込み処理では歌詞を含むスコアに追加確認が必要です。この検査で分かるのは、元データと選択範囲の制約です。実際の分割区間、拡張データへの影響、改訂の一致は、返答を編集に反映する処理で検査します。Pythonの事前照会は、Pythonでエンコードしたリクエストのハッシュを返します。

同じToolとこのProductionルートを含むOSTFPを使い、JavaScriptとPythonの参照ホストで準備したリクエストを発行し、ノートのベロシティを100から90に変え、保存と再読込を確認しました。どちらもスコアとProductionの結び付きを更新し、添付素材のバイトをそのまま保持し、Undoで元のOSTFPと完全に一致する状態に戻りました。依存関係の確認が必要な場合は、両参照ホストともToolと通信する前に停止します。読み取り専用の事前照会と同じ文書パスと理由を返し、プロジェクトのバイト列とUndoの状態を保持します。

```sh
python examples/sdk/tools-editing/preflight_project_edit.py SCORE.ostf SELECTION.json HOST.json TOOL.json --project-sha256 PROJECT_SHA256 --host-feature edit-transaction
python examples/sdk/tools-editing/preflight_project_edit.py SCORE.ostfp SELECTION.json HOST.json TOOL.json --project-sha256 PROJECT_SHA256 --host-feature edit-transaction --runtime-description CAPTURED_DESCRIPTION.json
```

既存のEditing Profile検証器で、同じPython ToolをJavaScriptとPythonの参照ホストに接続します。単体CoreとOSTFPについて、選択、編集の受入・拒否、適用前の出力、保存、再読込、ホスト管理のUndoを確認します。記述子のスキャン、起動前と起動後の交渉、起動拒否にはフレーム付き標準I/Oの起動試験を使います。 [編集プロファイル](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) · [2ホストでの実行手順](../examples/sdk/tools-editing/README.md) · [発見からの引き継ぎ](../examples/sdk/tools-editing/README.md#reproduce-the-reference-reports)

```sh
python examples/sdk/tools-editing/check.py --stdio-tool python --require-preview --require-preview-apply --require-preview-stale --require-undo-conflict --require-capability-refusal --evidence artifacts/adoption-tools.json --artifacts artifacts/adoption-tools
python examples/sdk/tools-editing/check.py --stdio-tool python --require-preview --require-preview-apply --require-preview-stale --require-undo-conflict --require-capability-refusal --verify-evidence artifacts/adoption-tools.json --artifacts artifacts/adoption-tools
```

プレビュー後の競合試験では、有効な候補を表示してから、適用前に別の編集を保存します。ファイルを使う参照ホストは原本ハッシュの変化を、SQLiteホストはプロジェクト改訂の変化を報告します。どちらも適用を拒否し、競合側のプロジェクトのバイトとUndoの深さを保持します。再検証用の報告には提案された候補、プレビュー時点の作業中データ、診断位置が含まれます。

SQLiteの改訂試験では、適用前に競合側で2回保存します。1回目でプロジェクトを変更し、2回目で元のバイト列に戻します。それでもホストは改訂3のストアに対して、改訂1で取得したプレビューの適用を拒否します。ストアを開き直し、最新状態から同じ提案を作れば適用でき、Undoで改訂5の原本バイトに戻ります。この確認は永続的なプロジェクト改訂を提供するホストが対象です。

```sh
python examples/sdk/tools-editing/check_sqlite_preview_revision.py artifacts/preview-revision
python examples/sdk/tools-editing/check_sqlite_preview_revision.py artifacts/preview-revision --verify
```

<a id="check-a-tools-velocity-proposal-in-a-native-project"></a>
### ネイティブプロジェクトでToolのベロシティ提案を検証する

接続スクリプトは、Coreのクリップと2つのノートIDを、ネイティブテイクの固定IDと960 PPQのスナップショットに対応づけます。ホストのネイティブ編集APIとUndoを使います。書き込む前に、テイクID、ノートの位置、チャンネル、音高、ベロシティをプレビュー時の記録と比較します。適用後に保存し、新しいプロセスで開き直して再観測します。Undoと、適用前に対象を変更する競合編集も測定します。保存したネイティブプロジェクトと観測スナップショットの両方のハッシュを記録します。

検証器は合意済みのEditing Profile要求を再エンコードし、SDKで提案を候補にします。対象ノートの100から90への変化と、2つ目のノートの96、保存・再読込時の値、Undoと競合編集後の保持を照合します。接続スクリプトはこの限定されたノート操作を担当します。ネイティブDAWはプロジェクトとUndoを、接続スクリプトはOSTFの対応づけとToolとの合意を担当します。

```text
source.ostf, preview.ostf, preview-working.ostf
description.json, request.json, proposal.json
before.csv, before-apply.csv, applied.csv, reopened.csv, undone.csv, stale.csv, stale-after.csv
before.project, applied.project, undone.project, stale.project, stale-diagnostic.json

CSV line 1: stable native take ID
CSV lines 2–3: start tick,end tick,channel,pitch,velocity
```

```sh
python examples/sdk/tools-editing/check_native_velocity_edit.py CAPTURE_DIRECTORY HOST_EXE
python examples/sdk/tools-editing/check_native_velocity_edit.py CAPTURE_DIRECTORY HOST_EXE --verify-report REPORT.json
python examples/sdk/tools-editing/check_native_velocity_edit.py FIRST_DIRECTORY FIRST_EXE --peer SECOND_DIRECTORY SECOND_EXE
```

2ホストの比較では実行バイナリがそれぞれ異なり、原本、Tool記述子、要求、提案、プレビューが完全バイトで一致することを確認します。各ホストのネイティブプロジェクトと観測したノートを個別に照合します。対照ファイル `stale-undone-control.csv`があれば、適用拒否後のネイティブUndo一回で競合編集が取り消されることを確認します。

<a id="verify-a-native-note-split-as-one-undoable-edit"></a>
### ネイティブのノート分割をUndo 1回の編集として確認

切り離した提案と、適用前後のノート一覧を作ります。選択したノートは960 PPQで2つに分かれ、Tick 480から960までは休符になります。2音の適用はネイティブのUndo 1回にまとめます。ベロシティ試験と同じ形式で観測結果を保存し、適用と再読込後は3音を記録します。競合した長さ変更をUndoした結果も保存します。休符、各音のベロシティ、編集対象外のノート、古い提案の拒否、元の2音への復元を照合します。

```sh
python examples/sdk/tools-editing/check_native_note_split.py CAPTURE_DIRECTORY --prepare
python examples/sdk/tools-editing/check_native_note_split.py CAPTURE_DIRECTORY HOST_EXE
python examples/sdk/tools-editing/check_native_note_split.py CAPTURE_DIRECTORY HOST_EXE --atomicity-control CONTROL_DIRECTORY SECOND_HOST_EXE
```

Windows x64のREAPER 7.86は保存・再読込後も分割を維持し、Undo 1回で元に戻りました。古い分割提案を拒否したときは、先行した長さ変更を維持しました。Transit 0.7.6で試したノート編集と追加の個別コマンドでも同じ配置になりましたが、1回目のUndoは短くなったノートを残し、2回目で元に戻りました。対照では途中の状態も記録し、Undo 1回の受入条件と照合します。この例ではCoreのプレビューをネイティブ編集に渡します。

独立ホストには、対象とは別の場所で編集済みクリップを準備し、ネイティブの1操作で置き換える方法もあります。準備前、適用後、再読込後、編集セッションでのUndo後に、対象トラック、クリップ、配置範囲、ノート一覧、ネイティブのUndo履歴を記録します。置き換え時に新しいネイティブクリップIDが割り当てられる場合があります。クリップの識別子と依存参照に影響を与えずに置き換えられるときだけ、この経路を選びます。

```sh
python examples/sdk/tools-editing/check_native_note_split.py IN_PLACE_CAPTURE FIRST_HOST_EXE --replacement-peer REPLACEMENT_CAPTURE SECOND_HOST_EXE
```

置き換えの記録には、同一の入力、プレビュー、通信データを含めます。記録にはホスト実行ファイルの識別情報、各段階の観測値、保存したネイティブプロジェクトとホストログのダイジェストを含めます。Transit 0.7.6では、別トラックで準備したクリップを対象に貼り付け、Undo履歴にはPasteが1件だけ追加されました。別プロセスで再読込しても置き換え結果は保持され、編集セッションで1回Undoすると元のクリップIDと2音が戻りました。別のモノラルWAVのクリップ位置も維持され、取り込み後のFloat32サンプルは元のPCM16と完全一致しました。この試験はOSTFの提案を変換してネイティブの置き換えとUndoを確認しています。

```text
clip-replacement.json
  hostExecutable, nativeArtifacts
  phases[before, copy, applied, reopened, undone, stale, stale-after, stale-undone]
    ppq, sampleRateHz, undoHistory, canRedo
    target, staged = {trackId, clipId, name, start, end, notes}
    audio = {trackId, clipId, start, end}
stale-diagnostic.json
native-audio.wav, imported-audio.wav
```

置き換えの事前判定には、ホストが記録したプロジェクト・トラック・クリップのIDと、対象や依存関係が変わるたびに変化する状態トークンを使います。現在の依存参照の一覧と、その確認範囲も渡します。参照例は、トークンが一致し、完全な確認で依存参照が見つからない場合に置き換えを許可します。ホストは自身のトランザクション境界を使ってネイティブ書き込みまでこの条件を保ちます。依存参照を一括更新できるホストは、その経路を別途検証できます。

```text
SELECTION_JSON = {projectId, stateToken, trackId, clipId}
CURRENT_JSON = {projectId, stateToken, trackId, clipId, referenceCoverage, references}
referenceCoverage = complete | partial | unavailable
references[] = {kind, id}
```

```sh
python examples/sdk/tools-editing/preflight_clip_replacement.py SELECTION_JSON CURRENT_JSON
python -m unittest discover -s examples/sdk/tools-editing -p test_preflight_clip_replacement.py
```

Transitの試験では、事前判定なしで貼り付けると、従来のグループ相手は残ったまま新しいクリップがグループ外になりました。事前判定は、既知のグループ、依存参照を確認できない場合、プレビュー後に追加されたグループを拒否しました。いずれも適用直前のクリップとUndo履歴を維持しました。

ネイティブグループを保持した分割の検証では、対象のMIDIと音声クリップを同じグループに入れます。プレビュー・適用・再読込・Undo時に、両アイテムのネイティブID、テイクID、グループIDを記録します。競合試験ではプレビュー後に音声クリップのグループだけを変えます。アダプターはノートを編集する前にグループを確認します。適用を拒否した場合、先に行われた所属変更とUndo履歴を維持します。

```text
group-{before,before-apply,applied,reopened,undone,stale,stale-after,stale-undone}.csv
Each file has two rows: target or peer, item ID, take ID, group ID
group-stale-notes.csv, group-stale-diagnostic.json, group-stale.rpp
audio-{before,applied,reopened,undone}.csv, native-audio.wav
```

```sh
python examples/sdk/tools-editing/check_native_note_split.py GROUPED_CAPTURE HOST_EXE --grouped
```

Windows x64のREAPER 7.86は、保存、別プロセスでの再読込、編集セッションでのUndo 1回を通して、編集対象と音声アイテムのIDおよびグループを保持しました。同じグループに属する48 kHz音声の配置と素材の切り出し範囲も維持されました。ノートがプレビュー時と同じでも、グループ変更が先に行われた場合は適用を拒否しました。

グループ付きの試験では、必要になった時点で実際のEditing Profile VST3から提案を取得できます。DAWアダプターは提案を要求する前に、ネイティブのノート、グループ、プロジェクトの変更カウンターを記録します。編集処理から別プロセスを起動し、モジュールと能力を合意して検証済みのノート配置を受け取ります。アダプターは現在のカウンター、ノート、グループを記録時の選択と照合し、Undo単位を1件だけ開きます。検証時には実機の記録と返されたノート配置を、記述子、要求、提案、バイナリのダイジェストに結び付けます。

```sh
python examples/sdk/tools-editing/check_native_note_split.py PROPOSAL_DIRECTORY --prepare --vst3 PROFILE_LOADER PROFILE_MODULE --selection-folder HOST_SNAPSHOTS
python examples/sdk/tools-editing/check_native_note_split.py GROUPED_CAPTURE HOST_EXE --grouped --vst3 PROFILE_LOADER PROFILE_MODULE
```

```text
HOST_SNAPSHOTS: selected-notes.csv, selected-group.csv, selected-revision.txt
PROPOSAL_DIRECTORY: source.ostf, preview.ostf, preview-working.ostf, description.json, request.json,
                    proposal.json, split-projection.csv, vst3-selection.json
GROUPED_CAPTURE: all of the above plus the native group evidence,
                 host-transport.txt, before-apply-revision.txt, applied-revision.txt
```

<a id="project-a-bounded-scale-addition-onto-a-native-key-lane"></a>
### 範囲を限定したスケール追加をネイティブのキーレーンに反映

範囲を限定したキー変更の例では、検証済みの `edit-scale` によるスケール追加を既存のキーレーンに反映します。48 kHzの保存済みプロジェクトには、先行するC majorと終了境界のG majorがあります。120 BPM、960 PPQでは、参照Toolが提案したA natural minorのスコア範囲[480, 960)は、フレーム範囲[12,000, 24,000)に対応します。Transitは12,000フレームにA minorを保存し、終了境界のG majorと無関係なノートを保持します。ネイティブUndo一回、Redo、別プロセスでの再読込で同じ状態を確認できます。Core候補は別ファイルとして保存します。アダプターは、変更済みの保存状態、終了キーのない範囲、検証した投影の対象外のスケールを拒否します。

```sh
python -B examples/sdk/tools-editing/check_bounded_key_projection.py CAPTURE_DIRECTORY
```

2つのホストで同じリクエスト、Toolの提案、保存済みのCore候補を比較します。Transitではプロジェクト全体のキー変更レーンに、REAPER 7.86では専用MIDIテイクのキー署名に反映します。どちらも先行するC major、範囲終了位置のG major、対象外のMIDIノートを、保存・Undo・Redo・別プロセスでの再読込を通じて保持します。共通処理は、各アダプターが宣言した主音・変化記号・音階の組み合わせが完全に一致する場合に適用でき、フレームの途中にある範囲境界を拒否します。同時編集に対応するには、確定時にホストが改訂を確認する必要があります。

```sh
python -B examples/sdk/tools-editing/compare_bounded_native_keys.py TRANSIT_CAPTURE REAPER_CAPTURE
```

REAPERの参照実装は、Undoトランザクションを始める直前に、プロジェクト、ホストの改訂番号、テイクID、MIDIのバイト列を照合します。A minorの提案を承認した後にD majorへの変更が入ると、ホストは古い提案を拒否し、先に行われた変更と履歴を保持します。D majorへの変更をUndoするとMIDIは元に戻りますが、改訂番号は進むため、同じ提案は引き続き拒否されます。プレビューを取り直せば、1回のUndoで戻せる編集として適用・保存できます。ホストは照合と適用の間に処理を中断しません。

```sh
python -B examples/sdk/tools-editing/compare_bounded_native_keys.py TRANSIT_CAPTURE REAPER_CAPTURE --require-commit-guard
```

プレビューしたキー変更の確定には、ホストが管理する改訂付きトランザクションが必要です。共通処理は、プロジェクトID、改訂番号、スナップショットのダイジェスト、変更後のキーを1回のコールバックに渡します。ホストは同じトランザクション内で照合と確定を行います。確定後、共通処理は別途保存できるCore候補を返します。対応機能がなければ編集要求を送らず、機械可読な診断を返します。Transit 0.7.6の通常のキー変更コマンドは追加の期待改訂を無視し、競合するキーを上書きしました。保護付き経路では先に行われた変更とUndo履歴を保持しました。

```sh
python -B examples/sdk/tools-editing/check_unguarded_key_host.py CAPTURE_DIRECTORY
```

Pythonの参照実装は、隔離したローカル収録ディレクトリを使って、プレビュー済みのキー変更をREAPERに送ります。ネイティブ編集とUndoの後は、キー署名のバイト列が元に戻っていても改訂が進んでいるため、ホストは古い要求を拒否します。新しい要求は1回のUndoで戻せる編集として確定し、新しい改訂を返します。再現チェックでは、Pythonの要求、ホストの応答、拒否後のキーと履歴の保持、適用後のMIDIの保存と再読込を照合します。検証対象は範囲を限定したMIDIキー署名の変更です。

```sh
python -B examples/sdk/tools-editing/compare_bounded_native_keys.py TRANSIT_CAPTURE REAPER_CAPTURE --require-bridge
```

SDK受入マトリクスには、収録した2つのディレクトリを次のオプションで渡します。 `--tools-native-key-bridge-evidence`。マトリクスは再現に必要な入力を保存し、別ディレクトリでの検証時にネイティブの要求と応答を再照合します。収録を指定しない場合、この任意の検証項目は次の結果になります。 `not-run`.

```sh
python -B examples/sdk/check-sdk-adoption.py OUTPUT --omit-tools --released-handoff-contract --python-site PYTHON_SITE --npm NPM_PACKAGE --tools-native-key-bridge-evidence TRANSIT_CAPTURE REAPER_CAPTURE
python -B examples/sdk/check-sdk-adoption.py OUTPUT --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

<a id="discover-an-installed-tool-from-a-native-selection"></a>
### ネイティブの選択からインストール済みToolを発見する

ベロシティの参照例には、ネイティブのノート記録と、可搬なTool参照、明示した検索先、ローカル承認を持つホスト設定を渡します。記述子を走査して保存された互換バージョンの範囲を解決し、フレーム付き標準入出力で実行時の能力を確認します。DAWアダプターは候補を適用する前にネイティブ選択を再確認します。ネイティブプロジェクトの保存とUndoはDAWが管理します。

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare CAPTURE LOCAL_CONFIG SELECTED_NOTES_CSV
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE
```

```text
LOCAL_CONFIG = {reference, approval, toolDiscovery: {roots, target}}
SELECTED_NOTES_CSV = take ID on the first row, then start, end, channel, pitch, velocity
CAPTURE = native note and project evidence plus tool-preview, native-history.json,
          after-preview.csv, approval-before.csv, approval-after.csv and changed-package
```

Transit 0.7.6では、保存された参照に対して記述子3件から承認済みのToolを選び、提案を受け取ってベロシティを1回のネイティブ編集で100から90に変えました。別プロセスで保存したベロシティを読み戻し、編集セッションでUndoを1回実行すると100に戻りました。インストール済みパッケージのバイト列が変わった場合は起動前にローカル再承認を求め、拒否中もネイティブのノートとUndo履歴を維持しました。

再読込の試験では、ネイティブプロジェクトの状態から可搬なTool参照を読みます。検索先と承認はローカル設定から別に取得します。同じ保存済みプロジェクトを別フォルダーから開き、元の場所とは異なるインストール先から互換Toolを見つけます。アダプターは適用・再読込・Undo後の参照を照合します。承認がない場合は記述子を解決し、保存済み参照を読み出せても、Toolの起動とネイティブ編集を拒否します。

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare CAPTURE LOCAL_CONFIG SELECTED_NOTES_CSV --project-reference EXPORTED_REFERENCE_JSON
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE --reopened-reference
```

```text
LOCAL_CONFIG = {approval, toolDiscovery: {roots, target}}
CAPTURE also includes relocated.project, discovery-response.txt, approval-response.txt,
  reference-{saved,before-apply,applied,reopened,undone,approval-before,approval-after}.json,
  approval-{notes,undo}-{before,after}.txt and no-approval/tool-preview
```

<a id="hand-off-a-draft-tool-reference-in-ostfp"></a>
### ドラフトのTool参照をOSTFPで引き継ぐ

引き継ぎの参照例は、任意のドラフトTool参照文書からインスタンスIDで対象を読みます。インストール済みパッケージを解決する前に、メンバーのダイジェストと外側のプロジェクトIDを照合します。Windows x64で2つのホストアダプターを使って検証しました。参照は保存済みのREAPERプロジェクトから取得し、受け側でOSTFP内のスコアをそのまま使い、ローカル検索先と承認を用いてTransitの編集提案を取得しました。互換性のない版しかない場合は、参照を未解決のまま保持し、ノートとネイティブのUndo履歴も維持しました。

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare CAPTURE LOCAL_CONFIG SELECTED_NOTES_CSV --ostfp-reference PACKAGE INSTANCE_ID
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE --ostfp-handoff PACKAGE INSTANCE_ID
```

このドラフトの随伴文書は任意の不透明なメタデータとして扱います。引き継ぎアダプターはアーカイブを読み、選んだスコアに対する提案を準備します。DAWはネイティブの編集を適用して保存します。Toolが見つかった場合も見つからなかった場合も、OSTFP原本、参照先の音声、Production文書とTool参照のバイト列は維持されます。

草案のパッケージライターは既定で、ベロシティ編集の候補を新しいOSTFPとして生成します。入力アーカイブの識別情報と宣言済みの操作、プロジェクトに紐付いた参照文書を確認します。対象のスコアと関連するProductionの紐付けをSDKの対応範囲内で更新し、参照文書と素材のバイト列を保持します。他の未知の依存関係もSDKが確認します。ベロシティに変更がなければ元のアーカイブのバイト列を返します。

```sh
python examples/sdk/tools-editing/stage_ostfp_reference_velocity.py SOURCE_OSTFP SELECTION_JSON PROPOSAL_JSON CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --expected-sha256 SOURCE_SHA256
node examples/sdk/tools-editing/stage-ostfp-reference-velocity.mjs SOURCE_OSTFP SELECTION_JSON PROPOSAL_JSON CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --expected-sha256 SOURCE_SHA256
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE --ostfp-handoff SOURCE_OSTFP TOOL_INSTANCE --staged-candidate CANDIDATE_OSTFP
```

独立したPythonとJavaScriptの例に同じ入力と提案を渡すと、Manifestの内容が一致し、スコア、Production、Tool参照、素材のバイト列も一致します。ZIP全体のバイト列とは別に、解析済みのManifestと各メンバーを比較します。古い入力ハッシュ、存在しないインスタンス、または別の不透明な依存文書があると候補が作られないことを確認します。実行ごとに新しい出力パスを指定します。

参照トランザクションはチェックポイントの改訂を照合して候補アーカイブを保存します。別のPythonプロセスでJavaScriptが生成した候補を再読込しました。確定済みの改訂が一致するときはUndoで元のアーカイブを厳密に復元でき、後続の編集が確定した場合は古いUndoを拒否して後続の編集を保持しました。

両方の候補生成コマンドで使えるオプションは `--operation split-notes`です。両方のコマンドに同じ選択と提案を渡します。ホストは予約したIDを選択の `newNoteIds` 配列に分割ライターが使う順序で記録できます。SDKはIDの衝突や個数の不一致を拒否します。同じIDを使えば、ZIPのシリアライズが異なってもメンバー単位で照合できます。ネイティブで適用するときは、そのホスト向けに生成した候補のハッシュを照合します。

外部ホストは確認、トランザクション、Undoを管理します。ホストとToolのビルド、SDK版、OS、アーキテクチャ、搬送方式、プロファイル改訂を記録します。入力、提案、保存した出力、Undoの証拠を保持します。音楽上の内容とバイト単位の保持は別に照合します。形式固有の検証にはネイティブ試験を、第三者の証拠には独立ホストアダプターを使います。

ホストはOSTFP全体をプロジェクトのデータとして埋め込み、ネイティブのノート編集と同じUndo項目に含められます。Windows x64で、編集後とUndo後のネイティブプロジェクトを保存し、別プロセスで開き直しました。編集後のプロジェクトには候補アーカイブがバイト単位で保持され、Undoでは原本のアーカイブとノートが復元されました。埋め込みアーカイブだけが変わった場合も、アダプターは古いプレビューを拒否しました。ハードリンクに対応したファイルシステムでは、検証ツールから再読込したアーカイブを新しい単体ファイルに書き出せます。

```sh
python examples/sdk/tools-editing/check_embedded_archive_velocity.py CAPTURE HANDOFF SOURCE_OSTFP CANDIDATE_OSTFP COMPETING_OSTFP --instance-id TOOL_INSTANCE
python examples/sdk/tools-editing/check_embedded_archive_velocity.py CAPTURE HANDOFF SOURCE_OSTFP CANDIDATE_OSTFP COMPETING_OSTFP --instance-id TOOL_INSTANCE --export-reopened EXPORTED_OSTFP
```

記録用ディレクトリに工程ごとのCSVとOSTFPを置きます。ファイル名の拡張子を除く部分は before、applied、reopened-applied、undone、reopened-undone、stale にそろえます。CSVの1行目にネイティブテイクの安定IDを書き、続く各行にノートの開始、終了、チャンネル、音高、ベロシティを記録します。staleの記録では競合側のアーカイブと元のネイティブノートを保持します。

保存時に未認識のプロジェクト項目が落ちるDAWでは、OSTFPを単体ファイルとして保持します。受け取り側のアダプターは、保存済みのTool参照を読み、新しい編集提案を取得して、候補OSTFPを別途作成します。ホストはネイティブのノート編集を適用し、Undoを管理します。検証ツールは別プロセスで再読込したノートと候補を照合し、新しいファイルに書き出します。ネイティブのUndo後も元のOSTFPを利用できます。書き出したOSTFPは、照合した保存時点の内容です。

```sh
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --export-reopened EXPORTED_OSTFP
```

同じCSV形式で before、preview-native、applied、reopened-applied、undone、reopened-undone の各段階を記録します。selection.json に加え、preview ディレクトリにToolの提案と2つのプレビュースコアを置きます。receipt.json には、入力と候補のアーカイブの対応情報、および before、applied、undone の履歴リストを記録します。

書き出しを特定のネイティブ保存状態に結び付けるには、再読込の観測時にホストが開いたプロジェクトファイルを記録する。別ファイルとしてOSTFPを書き出す前に、現在の保存ファイルと新たに取得したノート情報を渡す。

```sh
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP \
  --instance-id TOOL_INSTANCE --record-native-save SAVED_PROJECT > NATIVE_SAVE_JSON
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP \
  --instance-id TOOL_INSTANCE --require-native-save NATIVE_SAVE_JSON CURRENT_PROJECT CURRENT_NOTES_CSV \
  --export-reopened EXPORTED_OSTFP
```

ネイティブ保存ファイルと観測したノートの対応はホストが示す。任意の事前検査は保存ファイルと現在のノートを照合する。Undoでノートが元に戻っても、再保存でファイルの同一性が変わることがある。検査は書き出し前に違いを報告し、書き出し中の編集の調整はホストが担う。

<a id="replay-independent-daw-save-and-export-evidence"></a>
#### 独立DAWの保存・書き出し証跡を再検証する

下記のファイルを一つの証跡ディレクトリにまとめる。持ち運ぶ選択情報には operation、mode、target、noteIds、startTick、endTick だけを含める。

| Location | Contents |
| --- | --- |
| Root | source.ostfp、candidate.ostfp、exported.ostfp、native-save.json、および単体書き出しの archiveEditPreflight オブジェクトを保存した preflight.json |
| capture/ | 6つのネイティブCSV、selection.json、receipt.json、および preview/ 内の提案と2つのスコア |
| accepted/ | 観測した保存済みプロジェクトを project.bin、観測したノートを notes.csv として保存 |
| notes-changed/ と project-changed/ | 各ケースの project.bin と notes.csv、書き出し拒否結果の refusal.json |
| origin.json | 収録したホストの instanceId、hostBuild、os、architecture、hostExecutableSha256 を含むバージョン1の記録 |

```sh
python examples/sdk/tools-editing/replay_native_save_export.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --tools-native-save-evidence EVIDENCE --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

再検証では、Toolの提案、記録したネイティブUndoと再読込後のノート、単体OSTFP書き出しのバイト一致を照合する。古い保存状態の2種類の診断を再現し、拒否ケースに書き出しファイルがないことを確認する。収録元の識別情報は収録時の記録に基づく。元のDAWを起動せず、インストール済みPython SDKで再検証できる。

2つの受信ホストを照合するには、2つ目の収録先を `--peer`で指定する。受入マトリクスでは `--tools-native-save-peer-evidence PEER` を追加する。両方の収録を再検証し、異なるホストバイナリが記録され、選択、提案、ベロシティー、OSTFPのバイト列が一致することを確認する。各ホストのプロジェクトとテイクの識別情報は個別に保持する。

UndoとRedoの先頭だけを取得できるホストでは、historyScopeに observed-native-undo-head-and-redo を指定し、redoTopに取り消した編集を記録できる。この場合、beforeには観測した編集前のUndoの先頭だけを入れる。REAPERとTransitでは取得できる履歴が異なるが、書き出したOSTFPはバイト単位で一致した。

参照アダプターはToolの起動前に保存方法を指定できます。利用できる能力はホストのローカル設定にある archiveEditFeatures 配列に記述します。どちらの方法にも edit-transaction が必要です。embedded-project には project-owned-ostfp と shared-archive-note-undo が、standalone-export には standalone-ostfp-export が必要です。不足している能力を返し、保存方法は切り替えません。受け取り側のホストで検証した動作に基づいて能力を記述します。

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare OUTPUT HOST_CONFIG SELECTED_NOTES_CSV --ostfp-reference SOURCE_OSTFP TOOL_INSTANCE --archive-edit-mode standalone-export
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --archive-preflight PREFLIGHT_JSON --export-reopened EXPORTED_OSTFP
```

プレビューは tool-preview/staged.ostfp と tool-preview/archive-edit-preflight.json を出力します。書き出し検証では、記録した編集と入力・候補の対応が一致する standalone-export の事前判定を条件にできます。事前判定には選択した保存方法とバイト列の識別情報が入ります。ホストは適用直前に新しさを照合し、確定とUndoを管理します。

<a id="replay-audited-project-sync-captures"></a>
#### 監査付きProject Sync採取の再検証

受入例では、ネイティブ通信の出力、保存改訂の記録、ホスト処理の監査を有効にする。生成した報告書、出力フォルダー、元のホストログを受入マトリクスに渡す。 [Project Syncのホスト受入例](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --tools-project-sync-evidence REPORT EXPORTS HOST_LOG
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

マトリクスはToolの記述子、要求、提案、Project Syncの記録、7件のOSTFP、ホストの処理ログを保持する。再検証では、選択した編集、監視側のビュー、保存時の改訂、Undo、Redo、再読込の結果を照合する。古い改訂からの提案、権限外の提案、終了したセッションからの提案も確認する。ホスト実行ファイルのハッシュは報告書に記録される。独立DAWの適合性を評価する場合は、実行ファイルとログの出所を別途確認する。マトリクスでの再検証はデータだけで実行できる。

隔離環境にインストールしたSDKを検証するときは、 `--python-site` そして、 `--npm` を両方のマトリクスコマンドに指定する。配布ワークフローでは、監査付きのWindows参照ホストで採取し、Linuxでそのデータを再検証するように設定している。単独の再検証コマンドでは、採取時と同じソースコミットと検証ツールを要求できる。

```sh
python examples/sdk/tools-editing/replay_project_sync_capture.py REPORT EXPORTS HOST_LOG --source-commit COMMIT
```

<a id="publish-project-sync-from-native-daw-transactions"></a>
#### DAWのネイティブ操作からProject Syncの変更を通知する

Pythonの受入ドライバーは既存のProject Syncホストとクライアントを購読に使います。バックエンドがDAWの編集、Undo、Redo、保存、再読込を実行し、ネイティブ改訂、埋め込みOSTFP、選択クリップから読み戻した音高とベロシティを返します。ドライバーは通知前にネイティブノートと対応するスコアを照合します。保存チェックポイントにはDAWの保存に基づくストレージ改訂が付き、開いているプロジェクトのProject Sync改訂とは別に管理されます。

```mermaid
flowchart LR
  T["VST3 Tool"] -->|"Negotiated velocity proposal"| B["DAW backend"]
  B -->|"Edit, Undo, Redo or reopen"| P["Native notes and embedded OSTFP"]
  P -->|"Observed notes and archive"| H["Project Sync host"]
  H -->|"Revision notice and scoped reply"| E["Editor Tool client"]
  H -->|"Revision notice and scoped reply"| O["Observer Tool client"]
  P -->|"Saved checkpoint"| S["OSTFP export and storage revision"]
```

Windows x64のREAPER 7.86の試験では、Toolのメッセージは別のVST3ローダーで扱い、ネイティブ操作は隔離したDAWプロセスで実行しました。MIDIのベロシティと埋め込みアーカイブは履歴の1項目で変わり、Undoで両方が戻り、Redoで編集が復元されました。別のDAWプロセスで保存したプロジェクトを開きました。監視側は閲覧範囲を音高に絞った後も改訂通知を受け取りました。旧範囲への返信と、再読込前のプロジェクトインスタンスからの編集は拒否しました。閲覧範囲ごとの読み取りにはPythonのToolクライアントを使い、編集、Undo、Redoを直列に1回ずつ観測しました。

アダプターからドライバーを使うには次を呼び出します。 `native_project_sync.capture` 引数には作業用OSTFPのバイト列、試験条件、チェッカーが渡す出力フォルダーを指定します。バックエンドのメソッドはドライバーに記載しています。再読込時には新しいインスタンスIDを使い、編集や履歴変更と同じ直列操作の中でネイティブ改訂を確認します。上のチェッカーコマンドで出力とホストの操作記録を検証できます。

<a id="replay-a-native-edit-made-after-a-tool-preview"></a>
#### Toolのプレビュー後にDAW側で行った編集を再検証する

試験用プロジェクトをベロシティ100で開きます。Toolは90を提案しますが、最初の提案を送信する前にDAW側で75に変更して保存します。ネイティブ操作にはプレビュー時の改訂が渡され、拒否時の診断コードは `SDK.STALE_ARTIFACT`です。拒否の前後で、ノート、埋め込みOSTFP、UndoとRedoの先頭項目、ストレージ改訂は一致します。新しいVST3要求は75を読み、65を提案します。Undoでは75に戻り、Redoでは65に戻ります。保存したプロジェクトを別プロセスで開いても65を読み取れます。

この試験では、OSTF SDKに依存しない別プロセスのJavaScript Toolクライアントが標準入出力経由で音高だけを読み取ります。音高が77のままでも、競合編集、再提案による編集、Undo、Redoの後にDAW側から改訂通知を受け取ります。要求した改訂より古い返信は拒否し、再読込で終了した購読へのメッセージは無視します。拒否された編集による更新はありません。

同じSDKと独立クライアントで記録を再検証します。2つのVST3要求と提案、ネイティブ改訂、保存チェックポイントのバイト列、音高に限定したメッセージを確認します。これは別の受入シナリオで、Project Syncのバージョン5の記録項目はこれまでどおりです。

```sh
python examples/sdk/tools-editing/native_project_conflict.py CAPTURE --observer node examples/sdk/tools-editing/project-sync-pitch-observer.mjs
```

<a id="verify-two-editors-working-from-the-same-revision"></a>
#### 同じ改訂から作業する2つの編集Toolを検証する

2編集者の試験では、VST3 Toolをローダー経由で接続し、別のJavaScript編集クライアントを標準入出力で接続します。両方がプロジェクト改訂1から提案を用意します。JavaScript側には最初のノートだけを許可し、VST3 Toolには選択クリップのノートを渡します。アダプターは購読をクライアントの通信チャネルに結び付け、DAWに編集を要求する前に操作、ノートID、改訂を検証します。

```mermaid
sequenceDiagram
  participant A as VST3 Tool
  participant H as DAW adapter
  participant B as JavaScript Tool
  H->>A: Revision 1, selected notes
  H->>B: Revision 1, first note
  Note over A,B: Both prepare a proposal for velocity 100
  B->>H: Apply 75 from revision 1
  H-->>B: Committed native edit, revision 2
  A->>H: Apply 90 from revision 1
  H-->>A: SDK.STALE_ARTIFACT
  H->>A: Refresh revision 2, velocity 75
  A->>H: Apply 65 from revision 2
  H-->>B: Revision 3, refresh to velocity 65
```

REAPER 7.86の試験では、読み取り専用チャネルからの編集要求と、編集者の購読IDを使った要求をアダプターが拒否しました。JavaScript側から2音目を変更する要求も拒否しました。古い提案はProject Sync側で拒否し、すでに送られていた場合を再現した要求もDAWのネイティブ改訂チェックで拒否しました。Undoでは先に確定した75に戻り、Redoで65を復元しました。別プロセスで開き直しても65が読み取れ、再読込前の購読からの編集は拒否されました。

VST3 Toolは最新の改訂を使い、JavaScript Toolがすでに確定した提案IDを再送する試験も行いました。アダプターは `SDK.IDEMPOTENCY_CONFLICT` を返し、DAWの履歴に新しい項目は作られませんでした。

独立した再検証コマンドは、2つの提案メッセージ、権限による拒否、ネイティブの保存チェックポイントを照合します。編集クライアントのコマンドを指定すると、JavaScriptのメッセージ交換も再現します。両方の提案を保留でき、DAW側では確定操作を順番に処理します。

```sh
python examples/sdk/tools-editing/native_project_two_editors.py CAPTURE --editor node examples/sdk/tools-editing/project-sync-velocity-editor.mjs
```

このケースを受入マトリクスに登録する際は、記録時のDAW実行ファイルのハッシュとビルド情報を添えます。検証ツールは移設可能な書き出し、Toolのメッセージ、編集クライアントとの通信記録、ネイティブの観測ログを保存します。オフライン再検証ではDAW側が拒否した提案、Undo・Redoの先頭項目、別プロセスで読み戻した内容を確認します。検証結果には、記録時のホストと再検証に使った環境をそれぞれ記載します。

```sh
python examples/sdk/tools-editing/replay_native_two_editors.py CAPTURE --host-evidence HOST_EXECUTABLE --host-build "DAW name, version, OS and architecture" --retain EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --tools-native-two-editors-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="require-a-revision-check-inside-native-apply"></a>
#### ネイティブApplyの中で改訂照合を必須にする

埋め込み編集の草案例では `native-revision-guard` をホストの `archiveEditFeatures`に必須として指定できます。この能力を持つホストは、ノートとプロジェクト内のOSTFPを書く処理の中で、期待されたプロジェクト改訂を照合します。共有Undoに対応するホストは従来の直列編集例を使えます。プレビューと確定の間にプロジェクトが変わり得る場合は改訂照合を必須にします。

渡す `--require-native-revision-guard` を、ネイティブプロジェクトに紐付ける埋め込み編集のプレビューで指定します。能力がない場合、アダプターがTool起動前に返す診断コードは `TOOLS.ARCHIVE_HOST_FEATURE_UNAVAILABLE` です。対象Tool、能力項目の位置、不足機能も返します。プレビューで選んだ要件はApplyのために保持します。現在の改訂が一致しない場合は `SDK.STALE_ARTIFACT` で、 `/project/revision`が診断の位置に入ります。Applyを事前確認できた場合も、実際の照合と確定はDAWのネイティブ処理が行います。

範囲を明記したImplementation Profileのオファーには、草案の機能名 `org.ostf.draft.archive-edit.native-revision-guard.v1`を宣言できます。一致する宣言があれば実行時の確認へ進みます。既存のオファー、単体書き出し、改訂照合を必須にしないプレビューは従来どおりです。試験ではREAPERが改訂を照合して確定し、Transitの公開コマンドを使うアダプターは必要な能力がないためプレビュー前に中止しました。

公開済みのPython SDK 1.0.0で再検証します。SHA-256を別途確認する対象は `guarded-apply-capture.json`。記録には元と候補のOSTFP、ネイティブの選択、改訂との紐付け、フレーム化した標準入出力でのToolとの通信が含まれます。1音のベロシティー変更、無関係なファイルのバイト一致、ScoreとProductionの参照更新、ホストの許可と拒否を照合します。古い改訂を指定したときは、確定前の検査が `SDK.STALE_ARTIFACT` を返すことを確認します。 `SDK.STALE_ARTIFACT`.

```sh
python examples/sdk/tools-editing/replay_guarded_archive_apply.py CAPTURE --manifest-sha256 REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --tools-guarded-archive-apply-evidence CAPTURE REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

再検証の対象は、記録したプレビューと確定前の判定です。ネイティブの確定、Undo、Redoは別途ホストのトランザクション記録で検証します。この参照試験では既存のSDK 1.0.0 APIを使用します。

2編集者のアダプターは、権限を接続時のネイティブプロジェクトインスタンスに結び付けます。同じネイティブ改訂の別インスタンスが有効になった場合は、変更を送る前にApply、Undo、Redoが改訂失効の診断を返します。選択したノートのベロシティがすべて既存値と一致する提案では、履歴とProject Syncの改訂を維持します。確定する際は、受信DAWがネイティブ改訂を不可分な処理で確認します。

インスタンス照合付きの収録では require_instance_guard を有効にします。受信側が mutate_project を提供するときに native-project-instance-guard を宣言します。このメソッドは操作、接続時のインスタンス、期待する改訂をまとめて受け取り、編集や履歴の操作と同じネイティブ処理で照合します。事前確認後にプロジェクトが切り替わった場合は、切り替え先のプロジェクト、アーカイブ、履歴を保持します。

SQLite参照ホストは、プラグイン形式に依存しない確定の例です。既存のOSTFP書き込みAPIで候補を作り、期待する改訂を条件にホストのチェックポイントを一括更新します。チェックポイントには、ホストのノート、OSTFPのバイト列、UndoとRedoの履歴を含めます。2つの接続は同じ改訂を確認してから別々の候補を作成し、確定を競合させます。更新が成功するのは片方だけです。失敗した側のリクエストには `SDK.STALE_ARTIFACT` が返り、Undo履歴は更新されません。

```sh
python -m unittest discover -s examples/sdk/tools-editing -p test_sqlite_guarded_archive_host.py -v
```

試験では、標準入出力で動作する別プロセスのToolと能力を交渉し、候補の不一致を拒否し、Undo、Redo、別プロセスでの再読込を確認します。ホストは既存のPython SDK 1.0.0のチェックポイントとパッケージAPIを使います。DAWアダプターには同じ振る舞いを実現するネイティブトランザクションが必要です。

参照ホストの改訂トークンは、その内容を解釈せずに渡します。チェックポイントの改訂をプロジェクト識別子とローカルデータベースの場所に結び付けます。データベースのコピーは履歴を保持したまま再読込できます。元のデータベースで保留中だった提案はコピー上では失効します。選択したノートのベロシティがすべて同じなら改訂と両方の履歴は維持されます。既存のチェックポイントも読み込め、最初の保存成功時に識別子が付与されます。

SDK受入マトリクスでは、この参照試験を `tools-sqlite-revision-guard`として実行します。Editing Profileの全試験を別ジョブに任せる場合も対象です。保存したマトリクスは、移動後の照合に使う試験スクリプトとログのハッシュを記録します。動作を再現するには、インストール済みSDKと2音のOSTFPを使って試験をもう一度実行します。

Project Syncの参照例では、曲の改訂を維持したまま、編集者の購読をノートだけの読み取り専用購読に置き換えます。ホストは無効になった購読で保留中だった提案と、新しい購読からの編集を拒否します。作業データを保持し、変更通知を送らず、直前の編集をRedoできます。受入ZIPではインストール済みの両SDKで照合します。

ネイティブアダプターでも、Redoが利用できる状態で購読権限を差し替える。Windows x64で各拒否の前後にDAWのノートと保存済み改訂を照合し、Redoと再読込後のOSTFPを確認した。任意の出力ファイル `project-sync-grant-replacement.json` に拒否コードと保存データのハッシュを記録する。オフライン検証器は従来の記録も読み込める。

Windows x64の第2のDAWで、逐次処理する編集アダプターを通じて同じ提案を再生した。両ホストが同じ改訂で同じ拒否コードを返し、拒否時にDAWのノートと保存済みデータを保持した。適用・Undo・Redo・再読込後のOSTFPもバイト単位で一致した。第2ホストは保存済み提案を用い、ノートとアーカイブを1件のUndo項目にまとめた。権限確認はアダプターがDAWへの書き込み前に実行した。実Toolとの能力交渉と、同時編集時のDAW側の確定処理は別途検証する。

```sh
python examples/sdk/tools-editing/compare_project_sync_grants.py REFERENCE_CAPTURE PEER_CAPTURE
```

プレビュー確認後に、別の制御プロセスが先頭のノートを編集する。Transitの再確認なしの対照では、競合する編集がベロシティを90から103に変え、古いコマンドが80で上書きした。DAWのUndoを1回実行すると103に戻った。送信前に再確認すると変更された選択を拒否した。ベロシティを103から90に戻した場合も、DAWの履歴が進んだことを検出して拒否した。いずれの拒否でもノート・履歴・保存済みファイルを保持した。DAW側で改訂確認と編集適用を原子的に実行する機能が必要な操作は拒否した。

```sh
python examples/sdk/tools-editing/check_native_apply_interleave.py CAPTURE
```

受入ZIPでは、同時編集の対照と、別に採取したDAW内での改訂確認をまとめて再検証できる。各試験は元の素材と検証範囲を維持する。一方では再確認なしの上書きと再確認による2件の拒否を照合し、もう一方ではDAW内での古い改訂の拒否、新しい提案の適用、Undo、Redo、再読込を照合する。

```sh
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --native-edit-safety INTERLEAVED_CAPTURE GUARDED_CAPTURE
```

2つのDAWの記録と比較器を受入ZIPに同梱できる。同梱SDKで索引、保存したトランザクションログ、各保存時点のデータを照合する。どちらのDAWもインストールされていない環境で再検証できる。

第2ホストのアダプターはフレーム化標準入出力で別プロセスのToolも起動した。互換パッケージを発見し、ローカル承認と実際の操作能力を照合した。最初の編集とUndo後に保留した編集では、それぞれ新しいToolプロセスを起動して提案を取得した。初期化中に操作を取り下げたToolは提案要求前に拒否した。オフライン再検証では通信記録とDAWの履歴を確認できる。アダプターはDAWコマンドを逐次実行するため、同時編集にはDAW側で改訂を確認して確定する仕組みが必要になる。

```sh
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --project-sync-native-pair REFERENCE_CAPTURE PEER_CAPTURE
# From the extracted bundle:
python -B examples/sdk/replay-adoption-bundle.py
```

ネイティブアダプターでも、Redoが利用できる状態で購読権限を差し替える。Windows x64で各拒否の前後にDAWのノートと保存済み改訂を照合し、Redoと再読込後のOSTFPを確認した。任意の出力ファイル `project-sync-grant-replacement.json` に拒否コードと保存データのハッシュを記録する。オフライン検証器は従来の記録も読み込める。

フレーム付き通信の参照ホストはSQLiteプロジェクトを開き直すとき、発見したToolを起動する前に作業用ファイルを保存状態と照合します。別の書き手が同じ内容を保存した場合も、初期化とプレビューで起動前と同じ改訂かを確認します。ファイルや改訂が古ければ、作業ファイルとUndoを保持します。現行のファイルを開き直すと、発見、プレビュー、Apply、再読込、Undoを実行できます。

<a id="replay-native-history-with-an-embedded-ostfp"></a>
#### 埋め込みOSTFPを含むネイティブ履歴を再検証する

プロジェクト内にOSTFPを保持する場合は、編集とホストのUndo・Redoを同じセッションで採取します。適用後、Undo後、Redo後の各状態を保存し、新しいプロセスで開き直します。続いて編集をUndoして別のホスト編集を確定し、その履歴の分岐を保存・再読込します。以前のRedoが消え、ネイティブノートと埋め込んだOSTFPの両方がUndo後の状態を保つことを確認します。

再検証ではTool提案、選択範囲、プレビュー、Applyの正確な紐付け情報を読む。各段階でホストのノートCSVと抽出したOSTFPを保存する。編集前、適用後、Undo後、Redo後、別編集後のネイティブプロジェクトは内部形式を解釈せずに.binとして保存し、そのハッシュと記録したホストの識別情報をorigin.jsonに記録する。history.tsvの列は段階、Undoの先頭、Redoの先頭。ホストがUndoの履歴全体とRedoの可否だけを返す場合は、版1のhistory.jsonを使う。observationsの6段階それぞれにundoのラベルを古い順に並べ、Redoの可否をcanRedoに記録する。検証ツールは候補の生成とApply結果の計算をやり直し、記録された履歴と再読込結果を照合する。

```sh
python examples/sdk/tools-editing/replay_embedded_archive_history.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --tools-embedded-history-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Windows x64のREAPER 7.86では、編集でベロシティが90から80に変わりました。Undoで90と元のOSTFPが、Redoで80と候補OSTFPがバイト単位で復元されました。再びUndoしてトラック名を変えるとRedoが消え、再読込後もベロシティ90と元のOSTFPが保持されました。

同じホストで行った2回目の採取では、Editing Profileの `split-notes` 提案とPython SDKの `write_ostfp_note_splits` ライターを使いました。四分音符あたり960 Tickの例で、0〜1920 Tickのノートを0〜480と960〜1920 Tickの2ノートに分割します。対象外のノートは元の位置に残ります。保存済みのTool参照は `split-notes` のために `note-selection`再検証では埋め込みアーカイブのバイト列と、各ノートの開始・終了位置、チャンネル、音高、ベロシティを照合します。Undoで元のノートとアーカイブを復元し、Redoで間隔のある分割を復元します。Undo後に別の編集を確定するとRedoは破棄されます。参照例ではアーカイブ編集後も紐付いた音声とTool設定が保持されることを確認します。

同じ元のOSTFP、Toolインスタンス、選択、提案、予約済みノートIDを使って2ホストの記録を比較します。各記録は適用と履歴の再検証に合格する必要があります。比較では各段階のノートと候補パッケージの内容を照合します。ZIPのハッシュはホスト間で異なる場合があります。報告には両方の履歴と、記録された実行ファイルの識別情報を保持します。独立した実装かどうかを評価するときは、採取元も確認してください。

```sh
python examples/sdk/tools-editing/replay_embedded_archive_history.py FIRST --peer SECOND
python examples/sdk/check-sdk-adoption.py MATRIX --tools-embedded-history-evidence FIRST --tools-embedded-history-peer SECOND
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Windows x64で、Transit 0.7.6はREAPER 7.86用に記録したTool提案を再現した。2つのホストでノートの位置、ベロシティ、OSTFPのバイト列が一致した。TransitのネイティブUndoは1回でノートとOSTFPを復元し、Redoは分割を再適用した。Undo後にトラック名を変更するとRedoが消えた。適用後、Undo後、Redo後、別編集後の各プロジェクトを新しいTransitプロセスで開き、期待どおりのノートとOSTFPを復元した。

最初のTransit試験では、再読込時に単一のトラックコメントが4,096文字で切り詰められ、OSTFPデータが欠落した。成功した試験では、非公開のテストデータを20個のコメント欄に分割した。試験範囲は記録済み提案の再現と、編集を直列に実行した場合のネイティブ履歴1件である。ライブでの能力交渉や並行編集には別のホスト実測が必要となる。

プレビューを適用操作に結び付けるには、ノート取得時にホストのプロジェクトIDと現在の改訂を渡します。プロジェクトIDはホストセッション内で区別できる値を使い、プロジェクトの変更に応じて改訂を進めます。適用直前に選択、入力アーカイブ、候補、ホストの能力を取得します。提案を適用するホスト側のトランザクションや直列化された編集処理の中で、それらの値を照合します。

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare OUTPUT HOST_CONFIG SELECTED_NOTES_CSV --ostfp-reference SOURCE_OSTFP TOOL_INSTANCE --archive-edit-mode embedded-project --native-project-id PROJECT_ID --native-revision REVISION
python examples/sdk/tools-editing/verify_archive_edit_apply.py OUTPUT/tool-preview/archive-apply-binding.json CURRENT_HOST_CONFIG CURRENT_NOTES_CSV CURRENT_OSTFP STAGED_OSTFP --mode embedded-project --native-project-id CURRENT_PROJECT_ID --native-revision CURRENT_REVISION
```

照合に失敗すると、一致しない項目とToolインスタンスIDを返します。ホストの能力が不足している場合も適用を拒否します。適用可能という結果は、取得した状態を読み取り専用で確認したものです。ホストは書き込みまでその状態を保ち、Undo項目を管理します。

アダプターは、いずれかの保存経路をImplementation Profile 1.0で宣言できます。参照例では、OSTFPを埋め込む経路に限定範囲の edit Claim、単体書き出しに限定範囲の write Claimを使います。どちらにもOSTFP Manifest 2.0.0と、経路を特定するドラフトの機能IDを記載します。汎用SDKは限定条件を不明として返します。アダプターはTool起動前に機能、バイト上限、依存関係を照合し、実行時のホスト状態は別途確認します。

```sh
python examples/sdk/tools-editing/archive_edit_profile.py declare HOST_CONFIG --implementation-id org.example.host --implementation-name "Example Host" --implementation-version 1.0.0
python examples/sdk/tools-editing/archive_edit_profile.py assess PROFILE_JSON --offer standalone-export --mode standalone-export --package-size OSTFP_BYTES
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare OUTPUT HOST_CONFIG SELECTED_NOTES_CSV --ostfp-reference SOURCE_OSTFP TOOL_INSTANCE --archive-edit-mode standalone-export --archive-profile-offer PROFILE_JSON standalone-export --native-project-id PROJECT_ID --native-revision REVISION
python examples/sdk/tools-editing/verify_archive_edit_apply.py OUTPUT/tool-preview/archive-apply-binding.json CURRENT_HOST_CONFIG CURRENT_NOTES_CSV CURRENT_OSTFP STAGED_OSTFP --mode standalone-export --native-project-id CURRENT_PROJECT_ID --native-revision CURRENT_REVISION --archive-profile PROFILE_JSON
```

宣言コマンドの出力を PROFILE_JSON として保存します。適用時には候補の準備に使ったProfileと同じバイト列が必要です。機能IDはドラフトの参照アダプター用で、宣言はホストの指定経路を記述します。インストール済みSDKが返す能力一覧とは独立しています。

インストール済みのPythonおよびJavaScript SDKを使い、ソースツリーからOSTFP編集の受入試験を実行します。試験は入力OSTFPとローカルの検証用Toolを生成し、両方の保存経路で2つのSDKの書き込み結果を比較します。Tool参照、WAV、添付ファイルはバイト単位で照合します。埋め込みの例ではSQLite接続を開き直して保存とUndoを確認します。単体の例では新規ファイルに書き出し、既存の出力があれば拒否します。古いProfileや改訂は適用時に、Offerの不一致や能力不足はTool起動前に拒否することも確認します。

```sh
python examples/sdk/tools-editing/check_archive_edit_acceptance.py NEW_CAPTURE_DIRECTORY
python examples/sdk/tools-editing/check_archive_edit_acceptance.py CAPTURE_DIRECTORY --verify
```

検証は保存済みアーカイブのバイト列を照合し、一時ディレクトリで参照ホストを再実行します。SDK採用マトリクスではToolsの試験が有効な場合にこの項目も実行します。試験では参照用ストレージとフレーム化通信のToolプロセスを使います。実DAWの互換性には個別の検証記録が必要です。

複数のOSで結果を取得する場合は、各実行に使ったGitコミットを指定します。環境記録にはOS、アーキテクチャ、ランタイム、両SDKのバージョン、試験データとレポートのハッシュを保存します。比較では保存済みアーカイブを検証し、解析したManifestの内容と、その他のメンバーのバイト列を照合します。OSごとのZIPヘッダーの違いを許容するため、元のZIPのハッシュはそれぞれ記録します。

```sh
python examples/sdk/tools-editing/check_archive_edit_acceptance.py NEW_CAPTURE_DIRECTORY --source-commit SOURCE_COMMIT
python examples/sdk/tools-editing/compare_archive_edit_acceptance.py --source-commit SOURCE_COMMIT --capture Windows WINDOWS_DIRECTORY --capture Linux LINUX_DIRECTORY --capture Darwin MACOS_DIRECTORY
```

Toolsのランナー間比較ジョブは、3つの収集ディレクトリを照合します。レポートは参照ホストと参照ストレージを対象とし、各収集結果に個別の検証記録が残ります。

<a id="verify-a-note-split-alongside-bound-ostfp-audio"></a>
### 同梱音声を参照するOSTFPでノート分割を検証する

参照例は既存のEditing Profileの提案、OSTFPのノート分割書き込み、ネイティブAudio Regionの配置取得APIを使います。分割を保存・再読込し、WAV、任意形式の添付ファイル、音声チャンネルと素材の切り出し範囲を保持します。変更はスコア、Production Session内のスコアのダイジェスト、およびManifest内で影響を受けるダイジェストに限られます。Undoは元のZIPをバイト単位で復元します。プレビュー後に参照先の音声だけが変わった場合は適用を拒否し、新しいパッケージをディスク上に保持します。

```sh
python examples/sdk/tools-editing/check_split_package_audio.py PACKAGE_CAPTURE
python examples/sdk/tools-editing/check_split_package_audio.py PACKAGE_CAPTURE --verify
python examples/sdk/tools-editing/check_split_package_audio.py PACKAGE_CAPTURE --verify --native NATIVE_CAPTURE HOST_EXE
python examples/sdk/tools-editing/check_split_package_audio.py PAIRED_CAPTURE --javascript
python examples/sdk/tools-editing/check_split_package_audio.py PAIRED_CAPTURE --javascript --verify
```

変換してDAWに渡す試験では、同じ要求と提案を照合し、MIDIノートとオーディオクリップを個別に確認します。適用前、適用後、再読込後、Undo後の音声記録には、サンプルレート、タイムラインの開始フレーム、終端を含まない終了フレーム、素材の開始フレームを記録します。Windows x64のREAPER 7.86ではすべて48000、0、11250、19で、Undo 1回でノートが元に戻りました。DAWはネイティブのMIDIと音声配置を扱い、OSTFPの入出力は参照SDKが担当しました。

オフラインレンダーの検証では、48 kHzのプロジェクトでタイムラインの先頭から11750フレームのモノラルPCM16を出力します。クリップ両端の10 msのフェードは保持します。適用前・適用後・Undo後のレンダーと、素材の開始位置を1フレームずらした対照を記録フォルダー内のaudio-rendersに保存します。3つのレンダーのPCMが完全一致すること、フェード間のサンプルが素材と一致すること、末尾の無音と対照のずれをそれぞれ確認します。

```text
NATIVE_CAPTURE/audio-renders/{before,applied,undone,offset-control}.wav
```

```sh
python examples/sdk/tools-editing/check_split_package_audio.py PAIRED_CAPTURE --javascript --verify --native NATIVE_CAPTURE HOST_EXE --rendered-audio
```

WindowsのC++参照ローダーは、Editing Profile対応のVST3試験モジュールから同じ分割提案を直接取得できます。Python参照ホストは宣言された操作を合意し、応答をプレビューして、SQLiteに編集を確定します。Undo後にストアを開き直すと、改訂3に元のZIPが残ります。プレビュー後に参照先のWAVが変わると、新しい接続でも競合した改訂2が保持され、古い提案でUndo履歴は増えません。再検証ではローダーとモジュールのハッシュ、記録した提案、別プロジェクトの内容、同梱音声を照合します。

```sh
python examples/sdk/tools-editing/check_split_package_audio.py VST3_CAPTURE --javascript --vst3 PROFILE_LOADER PROFILE_MODULE
python examples/sdk/tools-editing/check_split_package_audio.py VST3_CAPTURE --javascript --vst3 PROFILE_LOADER PROFILE_MODULE --verify
```

<a id="match-an-independent-host-transaction-log"></a>
### 独立ホストの操作ログを照合する

起動チェッカーで、発見と初期化の記録に加えてホストの操作ログ監査を有効にします。アダプターからDAWの実行ファイル、ビルド情報、DAWが出力したログ、保存した成果物を渡します。単体CoreとOSTFPについて、発見後の編集を含むプレビュー、保存、再読込、Undoを比較します。編集要求と提案、プレビューと保存後のファイル、再読込したスコア、Undo後のプロジェクト、Undo履歴の件数を成果物と照合します。

JSONログの第1版にはホストのビルド情報と、採取した順に監査対象ケースを記録します。各ケースには形式、ケース名、初期化トレースのダイジェスト、順序を持つ4イベントが入ります。以下のフィールドを使い、ファイル原本や通信記録のバイト列をSHA-256で照合します。

```text
format = OSTF-Tools-Editing-Host-Transactions
version = 1
hostBuild
cases[] = {format, case, initializeSha256, events}
events[0] = {stage: preview, requestSha256, proposalSha256, candidateSha256, workingSha256, undoDepth}
events[1] = {stage: save, projectSha256, undoDepth}
events[2] = {stage: reopen, scoreSha256}
events[3] = {stage: undo, workingSha256, undoDepth}
```

```sh
python examples/sdk/tools-editing/check_draft_startup_adapter.py --host-adapter DAW_ADAPTER --host-build DAW_BUILD --require-discovery --require-initialize-trace --require-host-transactions --evidence artifacts/daw-report.json --artifacts artifacts/daw-exports --daw-executable DAW_EXECUTABLE --daw-log DAW_TRANSACTIONS
python examples/sdk/tools-editing/check_draft_startup_adapter.py --verify-evidence artifacts/daw-report.json --artifacts artifacts/daw-exports --daw-executable DAW_EXECUTABLE --daw-log DAW_TRANSACTIONS --require-host-transactions
```

監査では、受け取ったログの記録を検証済みの成果物と照合します。第三者との相互運用を示すには、独立したDAWで採取した記録の出所が必要です。DAWのビルド、実行ファイルの識別情報、ネイティブログを結果と一緒に保存します。

<a id="stacked-note-instrument-acceptance"></a>
## 同じ音高を重ねるインストラメントの受入試験

試験スコアでは、1つのトラックに2つのA4を重ね、圧力イベントで最初のノートを指定します。PythonとJavaScriptでOSTFPを開き直し、スコアのバイト列、Visitの発音区間、圧力イベントの対象、Source Tickとフレームの対応を照合します。ネイティブ試聴では各スコアIDに別々の発音IDを割り当て、試験用のルールで最初のノートの圧力をゲインに変換し、各ノートを個別に消音します。一括と分割の出力を照合し、期待PCMとの誤差とリセット後の無音を確認します。

固定のMIDI 1.0チャンネルへの変換は事前に拒否します。チャンネルとキーの重複、および圧力イベントの対象指定について、Source Tickと該当IDを個別に報告します。診断コードは参照例で使用します。汎用の変換、MPE、MIDI 2.0出力にはそれぞれ能力とルーティングの確認が必要です。

[同音ノートのスコア](../../../../examples/sdk/stacked-notes.ostf) · [ネイティブのインストラメント試験](../../../../sdk/portable-dsp/examples/c-api/check_instrument_adoption.py) · [JavaScriptでの照合](../../../../examples/sdk/check-instrument-adoption.mjs)

```sh
python sdk/portable-dsp/examples/c-api/check_instrument_adoption.py PATH_TO_SHARED_LIBRARY examples/sdk/stacked-notes.ostf > instrument.json
node examples/sdk/check-instrument-adoption.mjs instrument.json
```

<a id="clap-note-identity-and-scoped-cancellation"></a>
### CLAPノートの識別と対象を限定した途中停止

スタンドアロンのCLAP参照ホストは、SDKのVisitとMIDIウィンドウから作成した試聴計画を読み込みます。試験ではSource Tickからサンプルフレームへの対応を256倍に延ばします。保存された圧力値は、指定ノートのCLAP Volume比率に対応させます。出力は別にレンダーしたPortable DSPの各ボイスと照合します。

途中停止の試験では、1つ目の発音が終了した後、2つ目のノートだけをCLAPノートIDで停止します。同じチャンネルと音高で別に発音したノートは、自分の停止時刻まで発音します。ホストはNote Endの識別子と時刻、最後の発音終了後の無音、ブロック分割によるPCMの一致を確認します。

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_native_clap
python examples/sdk/check-clap-note-adoption.py CLAP_HOST NATIVE_CLAP_MODULE --export artifacts/clap-note
```

[ネイティブノート対応CLAP音源のビルド](../sdk/portable-dsp/README.md#address-stacked-notes-by-clap-note-id) · [SDKからCLAPまでの受入試験](../../../../examples/sdk/check-clap-note-adoption.py)

<a id="compare-midi-routes-before-export"></a>
### 書き出し前にMIDI経路を比較する

同じ高さのラが重なるスコアで参照例を実行します。同一チャンネルのMIDI 1.0を拒否すると、JSONにイベントID、元のTick、理由が出ます。MPEは別々のメンバーチャンネルを使います。MIDI 2.0 UMPは別々のNote Indexを使い、パケットにOSTFノートIDが含まれないことを報告します。

```sh
python examples/sdk/check-midi-expression-preflight.py
```

選んだ経路で使えるメンバーチャンネルまたはインデックスが1つの場合は、2つ目のノートを診断に示し、出力を空にします。この参照例ではオフラインでパケットをメモリー上に準備します。実際の受信と発音は、受信側のホストと音源に依存します。

<a id="replay-both-routes-from-the-same-score"></a>
#### 同じスコアで2経路を再生する

ローカルのFluidSynthライブラリと、Portable DSPのサンプルからビルドしたMIDI 2.0受信器を指定します。事前判定と同じスコアをOSTFPから開き直し、成立した経路のメッセージを同じ48 kHzのフレーム位置でそれぞれの受信器に送ります。

```sh
python examples/sdk/check-midi-expression-receivers.py FLUIDSYNTH_LIBRARY UMP_RECEIVER
```

MPEはプレッシャーあり・なしのPCMを比較し、もう一方の声部がバイト一致することを確認します。MIDI 2.0は独立に計算した波形と照合し、リセットの欠落を拒否してNote Indexの変更を検出します。両経路で再読込後のPCM一致を確認します。受信器はそれぞれの発音モデルを使い、検証範囲はオフライン音声です。


<a id="compare-host-delivery-and-retained-captures"></a>
#### ホストへの配信と保存済み記録を照合する

CLAP参照ホストとMIDI 2.0モジュールを指定すると、コールバック音声を比較できます。MPEの分離検証とUMPの比較検証で保存した記録を指定すると、同じ事前判定スコアで再検証します。UMPパケットが異なる場合は、位置、フレーム、対象のNote Index、期待したワードと実際のワードをJSONで返します。

```sh
python examples/sdk/check-midi-expression-receivers.py FLUIDSYNTH_LIBRARY UMP_RECEIVER --clap CLAP_HOST CLAP_MODULE --host-evidence MPE_ISOLATION UMP_CONTRAST
```


<a id="check-a-native-daw-export-against-the-same-audition"></a>
#### 同じ試験素材でDAWの書き出しを照合する

元のClip File、保存前と再読込後の書き出し、ネイティブのプロジェクトファイル、対応する場合はプレッシャーを別ノートに向けた対照を含むディレクトリを指定します。検証器は元のClip Fileが同じ試験素材に対応することを確認してから、2つの書き出しを比較します。厳格モードでは、書き出しによる変更が見つかるとJSONレポートを返して失敗終了します。コールバックへの配信は別に測定します。

```sh
python examples/sdk/check-midi-expression-receivers.py FLUIDSYNTH_LIBRARY UMP_RECEIVER --host-export-evidence CAPTURE --require-lossless-host-export
```


<a id="mpe-note-identity-and-channel-reuse"></a>
### MPEでのノートの識別とチャンネルの再利用

参照実装は、ホストが指定したMPE Profile経路で、重なったA4を別々のメンバーチャンネルに割り当てます。保存されたノート対象付きの圧力を、発音中のメンバーへのChannel Pressureに変換します。MIDI受信側のシミュレーションで、Note Offが対象のノートだけを終了し、同じメンバーを再利用するときに次のNote Onの前に圧力がゼロになることを確認します。

Profile未確認、不正なゾーン、メンバーチャンネル不足、保存された旧Upper Zone、対応する変換がない表現、消音済みノートへの圧力は、対象IDを返して計画全体を拒否します。時刻のあるイベントで失敗した場合はSource Tickも返します。MIDI-CI MPE Profileでは最も番号の小さいチャンネルがManagerになるため、旧Upper Zoneには個別の割り当てが必要です。 [MIDI-CI MPE Profileの仕様](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-120-UM_v2-0-3_MIDI_Polyphonic_Expression_Profile.pdf)

試験素材のスコアを格納したOSTFPと順序付きのバイト列を出力します。JavaScriptでOSTFPを再読込し、MIDIメッセージをメモリー上で再現します。例ではホストから渡されたProfile情報を使います。機器との交渉、実機とのMIDI入出力、汎用MPE変換は試験範囲外です。

```sh
python examples/sdk/check-mpe-adoption.py artifacts/mpe-adoption
node examples/sdk/check-mpe-adoption.mjs artifacts/mpe-adoption
```

[PythonのMPE計画例](../../../../examples/sdk/check-mpe-adoption.py) · [JavaScriptのMIDI受信シミュレーション](../../../../examples/sdk/check-mpe-adoption.mjs)

<a id="confirm-the-mpe-route-before-sending-notes"></a>
#### ノート送信前にMPE経路を確認

開始側と参照レスポンダーは、ローカルの別プロセス間でMIDI-CI v2のSysExを交換する。1つの接続上で両方のMUIDが既知の状態から始める。開始側はチャンネルのプロファイル一覧を確認し、使用可能なチャンネル数とプレッシャー対応を問い合わせる。Manager 1本とMember 2本を要求し、有効化のブロードキャストを確認する。相手を指定した問い合わせで現在の割当も照合した後、既存の処理でノートを生成する。

```sh
python examples/sdk/check-mpe-profile-negotiation.py MPE_PLAN --midi-output negotiated.mid
```

この例は各要求と応答を記録する。相手の識別子が異なる、プレッシャーに非対応、ゾーンが有効済み、応答がない、要求と割当が異なる場合は診断を返し、演奏イベントを生成しない。正常な交渉で生成したMIDIは、実測した音源復元例で使ったものと同じだった。この試験はDiscovery後のメッセージを隔離された接続上で検証する。

[交渉のサンプル](../../../../examples/sdk/check-mpe-profile-negotiation.py) · [参照レスポンダー](../../../../examples/sdk/mpe-ci-reference-responder.py) · [MIDI-CI v1.2のプロファイル構成](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-101-UM_v1-2_MIDI-CI_Specification.pdf#page=39) · [MPEプロファイルの構成](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-120-UM_v2-0-3_MIDI_Polyphonic_Expression_Profile.pdf#page=13)

<a id="check-discovery-and-stop-when-the-route-is-withdrawn"></a>
#### Discoveryを確認し、経路の無効化で送信を停止

ローカルセッションの例では新しいMUIDを生成し、Discoveryをブロードキャストする。応答の宛先と返されたOutput Path IDを確認してからMPEを交渉する。専用接続では使用できる応答が1件であることを求める。試験側は送られたMIDIを独立して確認し、2音の発音後にプロファイルを無効化したりチャンネル数を変えたりできる。通信が途絶える、プロファイルが無効化・変更される、いずれかのMUIDが無効になると残りのイベントを送信しない。別チャンネルの通知では予定どおり送信が続く。

```sh
python examples/sdk/check-mpe-ci-session.py MPE_PLAN
```

停止時は発音指示を送信済みで消音していないノートを報告する。残っている音への対応と、再発見・再交渉を行うかの判断はホストが担う。このローカル試験では停止位置を再現するため、パケットごとに通信上の確認用マーカーを使う。実際のMIDI通信では、演奏パケットにこの確認応答は付かない。

[セッション検査](../../../../examples/sdk/check-mpe-ci-session.py) · [MIDI-CI v1.2のDiscoveryとMUID](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-101-UM_v1-2_MIDI-CI_Specification.pdf#page=27)

<a id="re-establish-a-fresh-route-after-invalidation"></a>
#### MUIDの無効化後に経路を再確立

同じ専用接続の検査を復旧モードで実行する。いずれかのMUIDが無効になると演奏を停止する。開始側がDiscoveryをやり直すには、参照エンドポイントから発音中だった2音の解除確認が必要になる。無効化された側は新しいMUIDを使い、開始側は新しい割当を確認してから先頭から再生する。解除確認がない場合や、応答が古い相手側MUIDを使っている場合は再開しない。

```sh
python examples/sdk/check-mpe-ci-session.py MPE_PLAN --recovery
python examples/sdk/check-mpe-clap-playback.py MPE_PLAN CLAP_HOST MPE_CLAP_MODULE
```

この例での音の解除は専用試験接続に固有の操作である。MIDI-CIの無効化は、受信側にプロファイルを無効にすることを要求しない。別の音声試験では、CLAP参照ホストが同じ箇所まで演奏し、2音が発音中の状態で音源をリセットして、無音と旧Note Off 2件の拒否を確認した。先頭から再演奏すると、中断なしのPCMをサンプル単位で再現した。

SDKの配布ジョブは、インストール済みパッケージの受入試験で作成したMPE計画を再利用する。Linux、macOS、Windowsで参照経路の接続と回復を試し、両方の結果をMIDI-CIの成果物に保存する。WindowsではWinMMの検査プログラムもビルドし、 `portable_dsp_winmm_ci_parser` をCTestで実行する。参照レスポンダーと合成SysExを使うため、MIDI機器の接続なしで検証できる。

成果物にはMPE計画、試験用OSTFP、2種類の結果が含まれる。記録に使ったPython SDKで、展開したファイルを照合する。

```sh
python examples/sdk/check-mpe-ci-session.py CAPTURE/plan --verify CAPTURE/session.json CAPTURE/recovery.json
```

検証プログラムはOSTFPを開き直し、保存したDiscoveryとプロファイルのメッセージを再生して、演奏イベント、保持中のノート、MUIDの変化を照合する。経路の確立前や再開前の拒否は、記録された結果コードで確認する。JSONの要約にはスコアと2種類の結果のハッシュ値、ケース数が入る。

配布時の比較では、Linux、macOS、Windowsの記録を開き直す。各記録のファイルとソースコミットを照合し、再取得したスコアと演奏イベントの順序を比較する。Discoveryでは新しいMUIDを使うため、結果ファイルごとにハッシュ値を保持する。比較の要約は配布試験の成果物に含まれる。

```sh
python examples/sdk/compare-mpe-ci-captures.py --source-commit COMMIT \
  --capture Linux LINUX_CAPTURE --capture Darwin MACOS_CAPTURE --capture Windows WINDOWS_CAPTURE
```

<a id="select-a-windows-midi-connection"></a>
#### WindowsのMIDI接続先を選ぶ

Windowsのスタンドアロンターゲット `portable_dsp_mpe_winmm_probe`をビルドする。WinMMポートを一覧表示し、入出力の名前を指定する。ドライランはポートを開かずに指定を検証する。Discoveryは両ポートを開いてMIDI-CI SysExを送る。専用機器のMPEプロファイルを変更する場合は、別の有効化オプションを使う。

```sh
python examples/sdk/check-mpe-ci-winmm.py PROBE --list
python examples/sdk/check-mpe-ci-winmm.py PROBE --dry-run --input "INPUT PORT" --output "OUTPUT PORT"
python examples/sdk/check-mpe-ci-winmm.py PROBE --discover --input "INPUT PORT" --output "OUTPUT PORT"
python examples/sdk/check-mpe-ci-winmm.py PROBE --enable-profile --input "INPUT PORT" --output "OUTPUT PORT"
```

ネイティブの検査プログラムはポートを開く直前に名前を再照合する。SysExのバッファーに上限を設け、タイムアウト時の未完のメッセージ、不正なデータ、容量超過をエラーとする。Windowsでのビルド、ポートの列挙、ネイティブパーサーの自己テスト、プロセス間通信をポートを開かずに確認した。実機でのMIDI-CI Discoveryとプロファイルの有効化は、専用機器での検証が必要。

[WinMMアダプター](../../../../examples/sdk/check-mpe-ci-winmm.py) · [WinMMのSysEx入力バッファー](https://learn.microsoft.com/en-us/windows/win32/api/mmeapi/nf-mmeapi-midiinaddbuffer) · [WinMMのSysEx出力](https://learn.microsoft.com/en-us/windows/win32/api/mmeapi/nf-mmeapi-midioutlongmsg)

<a id="compare-an-imported-mpe-midi-file-at-the-clap-input"></a>
#### 取り込んだMPE MIDIファイルをCLAP入力で照合する

次のオプションでポリフォニックMIDIサイン波音源をビルドし `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON` 、CLAP MIDIの受信記録を使います。独立プレーヤーの例で生成した元のMIDIファイルを読み込み、観測用音源を割り当て、保存して開き直し、レンダーします。検査は取り込んだMIDIバイトを再読込したOSTFPの演奏計画と照合したうえで、メッセージの順序、MIDIチャンネル、楽曲上の絶対フレームを比較します。JSON診断上のチャンネルは0から数えます。

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_sine_poly_clap
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN performance.mid TRACE.json
```

Windows上の独立DAWでは、保存時にMIDIメンバーチャンネル2・3が維持されました。内部経路では観測したすべてのノートとプレッシャーがMIDIチャンネル1に届き、2音目のNote Onと同時に1音目の早いNote Offが届きました。フレーム3072に予定したプレッシャーは、フレーム3075にチャンネル1で届きました。ポリフォニック音源の観測機能は受信したプレッシャーを記録しますが、MIDI Channel Pressureによる音声変化は実装していません。同一のMIDIバイトをFluidSynthで別途再生すると、対象チャンネルのピークは下がり、対象外のチャンネルとプレッシャー前の区間は変わりませんでした。この結果は検証した2経路に限ります。MIDI-CIの交渉は今回の範囲外です。

<a id="replay-the-same-plan-in-a-clap-mpe-instrument"></a>
#### 同じプランをCLAPのMPE音源で再生する

このCLAP音源のマネージャーは1、メンバーは2と3です。ホストは発音ごとにプレッシャーを0で初期化します。発音後のChannel Pressureは、そのメンバーで発音中の音の線形ゲインに適用します。チャンネルを再利用すると新しいボイスが発音し、前のボイスはリリースを続けます。

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_mpe_clap
python examples/sdk/check-mpe-clap-playback.py MPE_PLAN CLAP_HOST MPE_CLAP_MODULE
```

再読込したOSTFPを検査し、計画された10個のMIDIパケットを正確なフレーム位置に送ります。Windows x64の参照試験では、48 kHzのステレオ10,240フレームを、別々に生成した3音のPCMと比較します。257・509フレーム分割でPCMが一致すること、発音中にリセットすると無音になること、チャンネルがまとめられたブロックを拒否することを検証します。この例では指定されたMPEのチャンネル割り当てをホストが維持します。経路は固定で、MIDI-CIの交渉は対象外です。

MPE処理を観測するには、Portable DSP、CLAPモジュール、参照ホストをWindowsの共有Debug CRTでビルドする。計測モードは、音源によるメモリー確保と同期読み取りを検出できることを先に確認する。その後、MIDI入力が拒否される対照を含め、処理コールバックを計測する。

```sh
python examples/sdk/check-mpe-clap-playback.py MPE_PLAN DEBUG_CLAP_HOST DEBUG_MPE_MODULE --observe-process
```

Windows x64では48 kHzで257・509フレーム分割を使い、980回の処理呼び出しを計測した。処理中は共有Debug CRTのメモリー確保・解放とプロセスI/Oが各0件だった。校正では確保・解放を各5件、同期読み取りを1件検出した。PCMとリセットの検査も通過した。音声デバイスのスケジューリング、スレッド待機、観測範囲外のアロケーターには別の検証が必要になる。

用途 `--midi-output performance.mid` を再生コマンドに指定すると、SoundFont用のパン制御を除いた同じイベントを書き出せる。DAWに読み込み、トレースを有効にしたMPE音源を割り当て、保存・再読込して48 kHzのステレオ10,240フレームをレンダーする。任意のWAV照合では、Float32またはディザなしPCM24を独立に計算した波形と比較する。

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN performance.mid TRACE.json --without-stereo-pan --reference-instrument-wave RENDER.wav
```

Windows x64の別のDAWは、再読込の前後ともメンバーチャンネルと全10イベントの位置を保持した。フレーム4096では、先に終わる音のNote Offより前にChannel Pressure 0を送った。試験素材では、先に終わる音のリリースと次の音の初期化を両立させるため、Note Offを先に届ける必要がある。両方のトレースが報告した診断は `mpe-reuse-pressure-before-release`。再読込前後のPCMは一致し、参照波形との最初の差はフレーム4096で発生した。

追加 `--reuse-delay-control` をMIDI書き出しと受入検査の両方に指定すると、別の対照ファイルを検証できる。先に終わる音のNote Offはフレーム4096に置き、次の音の初期化とNote Onを4097に移す。同じDAWで再読込の前後とも全10メッセージが対照の計画と一致した。両方のPCMは一致し、対照波形との最大差は7e-8未満だった。この1フレームの変更は対照ファイルに明示的に適用する。

同じDAWでMIDIイベントを順番に渡す処理段を設け、フレームをずらさない元の素材が通過した。この素材に限り、メンバー2のプレッシャー0を次のパケットまで保留した。次が同じメンバー・フレームのA4のNote Offなら、Note Off、プレッシャー0の順で送った。その後に次のNote Onを渡した。パケットとフレーム位置はすべて保持され、2回のPCMはサンプル単位で一致した。元の参照波形との最大差は7e-8未満だった。

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN performance.mid FIRST_TRACE.json --without-stereo-pan --reference-instrument-wave FIRST.wav --after-reopen REOPENED_TRACE.json REOPENED.wav
```

一括検査では、両方の記録が元の計画と参照波形に一致し、デコード後のPCMも同一であることを求める。ホストがフレーム位置やパケット順序を変えた場合、再読込前後のレンダーが互いに一致していても不合格になる。一般用途では、どのプレッシャーが次の音の初期化を示すか、ホストが明示的に把握する必要がある。値0のプレッシャーは、発音中の音を意図的に編集する場合にも使われる。

使用するもの `--state-package STATE.ostfp`を指定すると、同じ検査がOSTFPから比較用のゲインを取得する。同一のスコア、完全に一致するCLAP音源ID、Production Sessionで結び付けられハッシュが一致した状態が必要になる。状態のデコードは参照音源専用。ローカルの引き継ぎ試験では、インストール済みSDKが取り出した状態のバイト列をDAWのネイティブプロジェクトに渡した。再読込後もゲイン0.5が保たれ、両方のレンダーがその設定の参照波形に一致した。既定ゲインで同じレンダーを照合すると不合格になった。

<a id="recover-the-measured-render-without-the-instrument"></a>
#### 音源なしで実測レンダーを回収

トラック凍結の草案では、この試聴をミキサー入力の代替音声として渡せる。送信側は試聴のクロックに合わせて別の直線スコアを作り、ノートとプレッシャーのTickを1024倍し、1回のVisitをそのまま直線再生に対応させる。元のスコアと音源状態のパッケージはそのまま保持する。送信側はステレオWAVをステージする前に、取得したイベント順序と波形を結び付け済みのゲインに照合する。

```sh
python examples/sdk/check-mpe-frozen-handoff.py stage MPE_PLAN STATE.ostfp TRACE.json RENDER.wav HANDOFF
python examples/sdk/check-mpe-frozen-handoff.py receive HANDOFF/linear.ostfp HANDOFF/frozen.ostfp AUTHORIZED_FROZEN_SHA256 recovered.wav
node examples/sdk/check-mpe-frozen-handoff.mjs HANDOFF/linear.ostfp HANDOFF/frozen.ostfp recovered.wav AUTHORIZED_FROZEN_SHA256
```

受け取り側は、承認済みの転送記録から凍結版のSHA-256を受け取り、スコアと音源状態を含む凍結前のデータを照合する。音源を読み込まずにWAVを回収し、音源状態はパッケージに保持する。この受け取り例は元のデータや範囲が変わった場合に拒否する。インストール済みのPythonとJavaScript SDKが生成した凍結版はバイト単位で一致した。DAWではFXなしのトラックで回収音声を開き、再読込前後で同じ10,240フレームをレンダーした。この例では凍結草案とDAWの音声取込機能を使う。

[Track Freeze草案](../spec/6.0/TRACK_FREEZE_DRAFT.md) · [Python受け渡し例](../../../../examples/sdk/check-mpe-frozen-handoff.py) · [JavaScript再検証](../../../../examples/sdk/check-mpe-frozen-handoff.mjs)

ホストが対応するCLAP音源を発見したら、凍結解除候補を作り、復帰した直線スコアからMIDIを再生成する。サンプルは結び付け済みの音源状態の原本と、再生成したMIDIを書き出す。解除後のパッケージにはスコアと保存レンダーのWAVが残る。音源IDが異なる場合は解除候補を作らない。

```sh
python examples/sdk/check-mpe-frozen-handoff.py unfreeze HANDOFF/linear.ostfp HANDOFF/frozen.ostfp AUTHORIZED_FROZEN_SHA256 RESTORED --instrument-id org.ostf.portable-dsp.sine-mpe-reference
node examples/sdk/check-mpe-frozen-handoff.mjs HANDOFF/linear.ostfp HANDOFF/frozen.ostfp recovered.wav AUTHORIZED_FROZEN_SHA256 RESTORED/unfrozen.ostfp
```

JavaScriptによる検査でも同じ凍結解除ZIPを再現する。実測では、ローカルの変換処理が再生成したMIDIと保存された音源状態を、イベント順序を明示的に維持する処理段を介してDAWのCLAP音源に渡した。再読込の前後で音源に届いた全10メッセージが元の試聴と一致し、PCMも凍結WAVと完全に一致した。検査はオフラインレンダーで行った。ホストでの音源発見、プロジェクトの変更、Undoは各実装が担う。

実時間再生では、試聴開始位置を既知のプロジェクトフレームに置く。CLAP入力を記録しながら、ホストプロセスのWASAPIループバックを48 kHzステレオで収録する。検査は指定した配置を使ってMIDIの時刻を照合し、波形は最初の有音サンプルで位置を合わせて比較する。波形の位置合わせでMIDIの期待時刻は移動しない。

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN replay.mid TRACE.json --without-stereo-pan --project-start-frame 12000 --state-package STATE.ostfp --process-loopback RECEIPT.json CAPTURE.f32le
```

順序を保つ処理段を導入したWindows DAWでは、元の10パケットが予定の位置に届いた。ループバックの不連続とタイムスタンプ異常は0件で、収録波形とゲイン0.5の参照波形の最大差は6.4e-9未満だった。処理段が利用できない場合は、Note Offより前にプレッシャー0が届き、波形の照合にも失敗した。この試験で計測したのはプロジェクト上の受信時刻と音声出力である。メモリー確保・解放とI/Oは参照ホストで別に計測した。

処理時間を計測するには `OSTF_CLAP_CALLBACK_TIMING=1` を有効にした環境でトレース対応モジュールをホストに読み込み、同じ検査に `--require-callback-timing` を渡す。観測では、イベント記録を含む音源コールバックの経過時間を測り、非アクティブ化時に計測値を書き出す。検査は実フレーム数で処理を集計し、処理エラー、計測漏れ、ブロック周期より長い呼び出しを検出する。

48 kHzの同じDAW経路で、実測144フレームと1,024フレームのブロックを調べた。最初の設定では128フレームを要求した。計測した1,438回と181回で最大時間はそれぞれ0.285 msと0.154 msで、各ブロックの時間枠を超える呼び出しはなかった。両方の収録で全10パケットが一致し、位置合わせ後のPCMも同一だった。計測対象は音源の処理コールバックであり、ホスト全体の期限とスレッド待機の原因は別の検査で調べる。

<a id="render-mpe-member-messages-with-a-standalone-receiver"></a>
#### スタンドアロンの参照音源でMPEメッセージをレンダー

インストール済みのPortable DSPを使ってC++の例をビルドします。音源はメンバーチャンネル2と3のMIDIバイトと、音声フレームの絶対位置を受け取ります。ドライバーはSDKのSource Tickを用い、試聴できるようテストイベントの間隔を256倍にします。音源はチャンネルプレッシャーを該当する声部のゲインに反映します。音源には永続的なOSTFノートIDを渡しません。

```sh
cmake -S sdk/portable-dsp/examples/standalone -B BUILD -DCMAKE_PREFIX_PATH=INSTALL
cmake --build BUILD --config Release --target portable_dsp_mpe_members
node examples/sdk/check-mpe-adoption.mjs artifacts/mpe-adoption PATH_TO_RECEIVER
```

48 kHzのモノラル2,112サンプルを独立に計算した波形と比較します。最大絶対誤差は2e-7以内で、2通りのブロック分割で完全に一致し、発音中にリセットすると無音になります。再利用前の初期化忘れ、誤ったNote Offのキー、余分なMIDIバイトは音声を出力せずに拒否します。 `--mpe-receiver PATH_TO_RECEIVER` を指定すると任意の受入試験として結果を記録できます。オフライン受信機は既存の公開時計APIとPortable DSPのサンプルAPIを使います。デバイスとの交渉とリアルタイム送信は別途検証します。

[C++ MPE受信機](../../../../sdk/portable-dsp/examples/standalone/play_mpe_members.cpp) · [受入試験の実行スクリプト](../../../../examples/sdk/check-sdk-adoption.py)

<a id="compare-mpe-playback-in-an-independent-synthesizer"></a>
#### 独立したソフト音源でMPEの再生を照合

ローカルのFluidSynth共有ライブラリを指定してオフラインで検証します。OSTFPを開き直して送信予定のバイト列を照合し、検証用の正弦波SoundFontを生成します。プリセットはチャンネルプレッシャーを減衰量に割り当て、2つのメンバーを左右に振り分けます。プレッシャーの有無、初期化の有無による再利用の違い、重ねて発音中のAll Sound Offを比較します。

```sh
python examples/sdk/check-mpe-adoption.py artifacts/mpe-adoption
python examples/sdk/check-mpe-fluidsynth.py artifacts/mpe-adoption PATH_TO_FLUIDSYNTH_LIBRARY artifacts/mpe-fluidsynth
```

影響を受けないチャンネルではPCMが完全に一致する必要があります。リリース音が収まった後は、再利用したチャンネルと、もう一方のメンバーを同じ条件で鳴らした新規発音とが一致することを確かめます。プレッシャーの初期化を省く対照試験では減衰が残ります。レポートには受信機の版、ホスト環境、フレーム位置、ハッシュを記録します。明示的に構成したオフライン経路を使います。MIDI-CI交渉とリアルタイム送信は別途検証します。FluidSynthは独自のライセンスを持つ任意の外部依存関係です。

[独立した受信機での検査](../../../../examples/sdk/check-mpe-fluidsynth.py) · [FluidSynthの入手先とライセンス](https://www.fluidsynth.org/download/) · [SoundFont仕様書](https://www.synthfont.com/sfspec24.pdf#page=39)

<a id="capture-mpe-timing-on-a-dedicated-winmm-loopback"></a>
#### 専用WinMMループバックでMPEの送受信時刻を記録

Windows用検査器をビルドし、ポート一覧を表示します。専用の試験用ループバックで接続された入力と出力だけを指定します。実行スクリプトは同じOSTFPを開き直し、検証済みのノートとプレッシャーのバイト列を送ります。WinMMドライバーのタイムスタンプから、順序と時刻を照合します。既定の25 msは診断用の許容値で、音声処理のリアルタイム要件とは別です。

```sh
cmake --build BUILD --config Release --target portable_dsp_mpe_winmm_probe
PATH_TO_PROBE --list
python examples/sdk/check-mpe-winmm.py artifacts/mpe-adoption PATH_TO_PROBE artifacts/winmm-mpe.json --dedicated-loopback INPUT_ID OUTPUT_ID
```

レポートには、送信予定時刻、ホストの送信時刻、ドライバーの受信時刻の範囲を記録します。この範囲には、受信開始呼び出しの計測幅とタイムスタンプのミリ秒分解能が含まれます。欠落、内容の相違、遅延がある場合は検査が失敗します。指定したMPE経路でMIDI 1.0メッセージが届くことを確認します。MIDI-CI交渉と音声コールバックの時刻には別途検証が必要です。

[記録用スクリプト](../../../../examples/sdk/check-mpe-winmm.py) · [WinMMドライバーのタイムスタンプ](https://learn.microsoft.com/en-us/windows/win32/multimedia/mim-data)

<a id="midi-20-note-index-rotation"></a>
### MIDI 2.0のNote Index割り当てと再利用

ホストはPitch 7.9、Per-Note Management、Poly Pressureに対応する専用のMIDI 2.0 GroupとChannelを指定します。参照例ではNote Numberを一時的なNote Indexとし、A4の音高はPitch 7.9属性で送ります。後から鳴らした音を先に止め、そのIndexを再利用しても最初の音の発音とプレッシャーは続きます。再利用前にはDetachとResetを指定したPer-Note Managementを送ります。 [UMPのNote Number RotationとPitch 7.9](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-104-UM_v1-1-2_UMP_and_MIDI_2-0_Protocol_Specification.pdf#page=91) · [MIDIの値のビットスケーリング](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-115-U_v1-0-2_MIDI%202.0%20Bit%20Scaling%20and%20Resolution.pdf#page=12)

経路の対応を確認できない場合、Indexが不足した場合、または対象ノートの発音区間外にプレッシャーがある場合は、計画全体を拒否します。結果には対象IDと、UMP自体にはOSTFの永続ノートIDが入らないことを記録します。Pythonが保存済みCoreスコアからパケットを組み立て、JavaScriptが再読込したスコアと音高・プレッシャー・消音を照合します。この例の対象はメモリー内の受信側と、ホストが指定した能力です。

```sh
python examples/sdk/check-midi2-note-rotation.py artifacts/ump-note-rotation
node examples/sdk/check-midi2-note-rotation.mjs artifacts/ump-note-rotation
```

<a id="render-the-ump-with-the-standalone-receiver"></a>
#### スタンドアロンのレシーバーでUMPをレンダー

インストール済みのPortable DSPでスタンドアロンのC++レシーバーをビルドし、直前の検証コマンドに渡します。JavaScriptは再読込したスコアの時計からフレーム位置を求め、3つのA4が聞き取れるよう例の時間を256倍に延ばします。C++に渡るのは2ワードのUMPとフレーム位置です。音の周波数はPitch属性から決まり、Note Indexは現在の声部の指定に使います。この試聴例ではPoly Pressureを対象声部の線形ゲインに変換します。

```sh
cmake -S sdk/portable-dsp/examples/standalone -B BUILD -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL
cmake --build BUILD --config Release --target portable_dsp_ump_rotation
node examples/sdk/check-midi2-note-rotation.mjs artifacts/ump-note-rotation PATH_TO_RECEIVER
```

一括処理と分割処理を比較し、全サンプルを独立に計算した正弦波と照合します。発音中のリセットで音が止まり、別経路宛てのメッセージやPer-Note Managementを欠く入力は音声生成前に拒否されることを確認します。この例はホストが指定した経路を使うオフライン試験です。

配布物の受入ワークフローでは、各OSでインストール済みのC++パッケージを使ってこのレシーバーをビルドします。比較時にSDK、OS、アーキテクチャ、実行ファイルのダイジェストを照合し、各OSでPCM、リセット、拒否の試験が通過していることを確認します。

<a id="replay-the-same-two-notes-through-midi-20"></a>
#### 同じ2音をMIDI 2.0で再生する

この試聴では元の2音のCore素材をそのままOSTFPにまとめ、開き直します。MPE試験と同じ48 kHzの時間軸と試聴用の時間倍率を使用します。どちらも0と2400フレーム目で発音し、3600で1音目にプレッシャーを適用し、4800と7200で消音します。MPEでは2つのメンバーチャンネルを使います。MIDI 2.0の受信機は専用のGroupとChannel上の2つのNote Indexを使います。永続的なOSTFノートIDはスコアに保持されます。

```sh
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER
```

受信機はブロック分割前後の出力が一致し、リセット後は無音となることを確認します。検証プログラムはMIDI 2.0の値のスケーリングを反映した独立の正弦波基準と8,000のモノラルサンプルを照合します。再読込後のパケットワードとPCMは完全一致が条件です。Per-Note Managementが欠けていればPCMを出力する前に拒否します。プレッシャーを発音中の別のインデックスに向けた有効なストリームでも、波形の違いを検出します。受信機は経路を設定したオフラインの例で、基準波形はMPEとの値の符号化の違いを反映します。

<a id="exchange-the-audition-as-a-midi-20-clip-file"></a>
#### 試聴素材をMIDI 2.0 Clip Fileで交換する

2音の試聴素材を書き出し、別のMIDI 2.0 Clip File実装で開いて保存します。四分音符あたり24,000 Tickと120 BPMを使い、48 kHzの1フレームをクリップの1 Tickに対応させます。検証プログラムは試験素材のタイミングヘッダーを読み、時刻付きUMPを順番に照合します。プレッシャーの宛先が変わった場合は、再生前にパケット位置、フレーム、期待するGroup・Channel・Note Indexを示します。OSTFノートIDはスコアに保持されます。 [MIDI Clip File仕様](https://amei.or.jp/midistandardcommittee/MIDI2.0/MIDI2.0-DOCS/M2-116-U_v1-0_MIDI_Clip_File_Specification.pdf)

プロジェクトの時刻を確かめる場合は、試聴クリップを作り直します。修正後のSet Tempoは四分音符あたり50,000,000単位で、1単位は10ナノ秒です。初期の比較収録に付属するクリップは、ヘッダーに1,200 BPMを記録していました。その収録では、参照ホストがフレーム位置を直接指定して処理しました。比較収録の再検証は引き続き可能です。現在の保存クリップ検証には修正後のテンポが必要です。 [UMPのSet Tempo](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-104-UM_v1-1-2_UMP_and_MIDI_2-0_Protocol_Specification.pdf#page=63)

クリップを独自のプロジェクト形式に取り込むDAWでは、保存前に対象トラックを書き出します。ネイティブプロジェクトと付随ファイルを保存し、新しいプロセスで開き直して同じトラックを再度書き出します。各ファイルのティック解像度とテンポを使って、書き出された演奏内容を比較します。

```sh
python examples/sdk/check-addressed-ump-file-reopen.py audition.midi2 before.midi2 reopened.midi2
```

レポートではバイト一致、再読込前後の演奏内容の一致、元データからの情報保持をそれぞれ確認できます。元のチャンネル・ボイスのデータと時刻、試聴区間の終端を維持する必要がある場合は、無損失を必須とするオプションを指定します。対象は一定テンポの試聴素材で、書き出しファイルを読み取り専用で検査します。

採用前に書き出し候補を調べるには、パケット損失のオプションを付ける。レポートはPitch 7.9属性の省略、Per-Note Managementの省略・変更、チャンネルボイスパケットの追加・省略を示す。同じ時刻付きパケットの順序変更も報告する。各診断にはパケットまたは演奏イベントの位置、正確なフレーム、GroupとChannelを記録し、対象がノートを指定する場合はNote Indexを記す。取得できる元データと書き出しデータのワードも示す。適合試験マトリクスでは新規証跡にこの診断を含め、以前のレポートも引き続き検証できる。

```sh
python examples/sdk/check-addressed-ump-file-reopen.py audition.midi2 before.midi2 reopened.midi2 --packet-losses --require-lossless
```

この観測をSDKの受入証跡として保持するには、CAPTUREの直下に `source.midi2`, `before.midi2` そして、 `reopened.midi2`を置きます。保存済みのプロジェクトと付随ファイルは `native/` サブディレクトリに置きます。書き出しに両方のノートアドレスとプレッシャーイベントが残っている場合は `retargeted.midi2`を用意します。再読込後の書き出しを複製し、プレッシャーのNote Indexだけをもう一方の試験ノートに変更します。安定した書き出しの組は検証に合格し、対象を変更した対照は拒否される必要があります。レポートにはネイティブファイルの識別情報と、元の内容が保持されたかを記録します。

書き出しに対照試験で必要なアドレスがなければ、対象を変更したファイルは省略します。書き出しの組が安定していれば、変換による情報損失を記録できます。レポートとインストラメントの能力照会に、対照試験が成立しなかった理由を表示します。コールバックへの配送は別途検証します。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --ump-file-reopen-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Windows x64の試験では、独立DAWで保存プロジェクトと付随MIDIを別のフォルダーに移したコピーを開き直しました。どちらの書き出しも120 BPMと同じ演奏内容を保持しました。書き出し名によりバイト列には差がありました。元データと比べると、書き出しはグループ0を使用し、2つのNote Onのピッチ属性を省略し、3つのイベント位置を48 kHzの1フレーム未満の範囲で丸めていました。クリップはどちらも最後のNote Offで終わりました。再読込後のプレッシャー宛先だけを変更した対照は拒否されました。CLAPへの配送はコールバックの手順で別に測定します。

Pressureの対照には、イベントと同じGroup・チャンネルで両方のNote Indexが発音中である必要があります。別経路または消音後のPressureは対照に使えず、イベントの宛先と位置を報告します。

Run `compare-addressed-ump-boundaries.py` にファイル収録、未配信の対照、2つのコールバック収録を渡します。再読込で再現する情報損失、ブロック分割が異なる参照コールバックでの7パケットとPCMの一致、別ホストでの未配信診断を報告します。

同じファイルを詳細レポート付きで再検証したところ、各書き出しでPer-Note Managementの変更2件とチャンネルボイスパケットの追加8件が見つかった。これらの変更は保存と再読込の前後で同じだった。

```sh
python examples/sdk/check-addressed-note-ump-route.py --write-clip audition.midi2
# Open and save audition.midi2 in another implementation as reopened.midi2.
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2
```

JZZ 1.9.6とJZZ-midi-SMF 1.9.9で別々のプロセスを通しても、クリップのバイト列は完全一致しました。読み込んだクリップをオフラインのC++受信機に渡すと音声が一致しました。発音中の別インデックスにプレッシャーを割り当てても外部ライブラリで読み取れますが、OSTF側の照合で差が出ます。この試験の範囲はファイル交換とオフラインレンダーです。 [JZZ-midi-SMFのClip API](https://jazz-soft.net/doc/JZZ/midifile.html)

<a id="send-the-reopened-clip-file-to-a-clap-midi-20-instrument"></a>
#### 再読込したClip FileをCLAP MIDI 2.0音源に送る

参照ホストはプラグインのMIDI 2.0ノートポートを確認し、7個のUMPを各コールバック内のオフセットで配送します。48 kHzでは左右の出力が一致し、1ブロックと509フレーム分割のPCMも一致します。単体受信機と直接比較するため、出力ゲインは8分の1で、アタックとリリースの長さはゼロです。Per-Note Managementが欠ける場合は拒否し、別の発音中インデックスへのプレッシャーで出力が変わることを確認します。

```sh
cmake -S sdk/portable-dsp/examples/clap -B CLAP_BUILD -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL -DCLAP_INCLUDE_DIR=CLAP_INCLUDE
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_ump_clap
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2 --clap PATH_TO_HOST PATH_TO_MODULE
```

Windowsでは、共有Debug CRTのビルドでヒープとI/Oを計測できます。校正でモジュールの確保・解放とプロセスの同期読み取りを検出します。17回のコールバック内では、CRTの確保・解放とプロセスI/Oはいずれもゼロでした。計測範囲はこの参照ホストと入力です。他社DAWのネイティブプロジェクト再読込と実時間の配送には別の収録が必要です。

```sh
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2 --clap DEBUG_HOST DEBUG_MODULE --clap-observe
```

<a id="check-the-host-declaration-and-delivered-ump-independently"></a>
#### ホストの宣言と実際のUMP配送を個別に検証する

CLAP音源を `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON`を指定してビルドします。ホストのプロジェクトを再読込する前後で、ノートポートの宣言、コールバックのタイミング、イベントとPCMを収録します。各回で別の収録フォルダーを `OSTF_CLAP_NOTE_TRACE_DIR` に設定し、 `OSTF_CLAP_CALLBACK_TIMING=1` そして、 `OSTF_CLAP_CALLBACK_PCM=1`.

```sh
python examples/sdk/check-addressed-note-ump-capture.py reopened.midi2 --project PROJECT --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32
```

検証ツールはホストの宣言と、実際に届いたイベントの種類を別々に報告する。音声コールバックが動いていても、UMPの未配送を検出する。配送の確認には、UMPのワードと順序、トランスポート上の位置、実際のブロック境界と一致するオフセット、参照と一致するPCM、2回の収録でのPCMバイト一致を求める。複数の形式が混在した場合や、プロジェクトの開始位置が矛盾した場合は診断を返す。MIDI 1.0を観測した場合は各メッセージのバイトとコールバック内の位置を記録する。MIDI 1.0やネイティブノートを配送するホストでは、MPE例のように別途適合を確認した経路を選べる。

再読込前後の収録を保存済みプロジェクトに結び付けるには、OSTF-ClapMidi2ReopenCapture-1レシート、ホスト実行ファイル、プラグインバイナリ、プロジェクト内のClip Fileを指定します。ホスト名、版、OS、アーキテクチャを記録します。各ファイルの識別にはバイト数とSHA-256を使います。ルートにプロジェクトと二つのバイナリの識別値を、各観測に個別のセッションID、操作、プロジェクト、トレース、PCMの識別値を保存します。セッションと操作は収録者が報告し、リプレイはファイルの内容とコールバック記録を照合します。

```sh
python examples/sdk/check-addressed-note-ump-capture.py intent.midi2 --project PROJECT --project-clip-member clips/notes.midi2 --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32 --capture-receipt capture.json --host-binary HOST --module INSTRUMENT.clap
```

```text
format = OSTF-ClapMidi2ReopenCapture-1
host = {name, version, os, architecture}
project, hostBinary, module = {byteLength, sha256}
observations.before = {sessionId, action: before-save, project, trace, pcm}
observations.reopened = {sessionId, action: opened-saved-project, project, trace, pcm}
```

MIDI 2.0 Clip Fileを含むZIP形式の保存プロジェクトでは、ホストのプロジェクト構造で示されたクリップのパスを指定します。UMPの順序と時刻を試聴用クリップと照合し、バイト列が同一かも報告します。保存前と再読込後の両方のコールバック収録を指定すると、同じ実行で配送を確認できます。下のコマンド単体では保存クリップの検証結果を返します。

```sh
python examples/sdk/check-addressed-note-ump-capture.py reopened.midi2 --project PROJECT --project-clip-member clips/notes.midi2
```

移設用の収録フォルダーには、capture.json、intent.midi2、saved.projectと、before・reopenedの各フォルダーに対応するトレースとPCMを入れます。レシートのprojectClipMemberにZIP内の正確なメンバーパスを書きます。同じチェッカーの再読込資料オプションか、SDK受入マトリクスにフォルダーを渡して照合します。収録セットには実行バイナリを含めません。リプレイは個別に指定した手元のバイナリと識別値を照合したかどうかを出力します。

```sh
python examples/sdk/check-addressed-note-ump-capture.py --reopen-evidence CAPTURE --retain RELOCATED
python examples/sdk/check-sdk-adoption.py MATRIX --ump-callback-reopen-evidence RELOCATED
```

```text
CAPTURE/
  capture.json
  intent.midi2
  saved.project
  before/notes-0.json
  before/notes-0.f32
  reopened/notes-0.json
  reopened/notes-0.f32
```

収録手順全体を確認するには、参照ホストを別々のプロセスで起動し、収録を2回作成します。

```sh
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2 --clap PATH_TO_HOST PATH_TO_MODULE --capture-reference CAPTURE
python examples/sdk/check-addressed-note-ump-capture.py reopened.midi2 --before CAPTURE/before/notes-0.json CAPTURE/before/notes-0.f32 --reopened CAPTURE/reopened/notes-0.json CAPTURE/reopened/notes-0.f32
```

Windows x64での収録では、REAPER 7.86は保存済みプロジェクトを開く前後でMIDI 2.0音源をロードしました。ホストが宣言したのはCLAPノートとMIDI 1.0です。MIDIファイル対照の2音の発音区間は保たれ、両回で数百回の処理コールバックが動きました。MIDI 2.0専用音源にはどちらの回もUMPが届きませんでした。観測の範囲はこのホストの版と経路です。

MIDI 1.0の対照試験では、Windows x64のDAWでNull Audioドライバーを選び、両方の形式を受けられるテスト音源を使った。ネイティブプロジェクトを再読込する前後で、コントローラーリセット、Note On、Note Offを各1件記録した。ホストから形式の宣言は得られなかった。両段階ともMIDI 1.0の配送を観測し、MIDI 2.0の配送判定では拒否された。入力にはホスト上で作成したMIDI 1.0クリップを使った。MIDI 2.0 Clip Fileからの変換は別途収録して検証する。

この対照試験はイベント未配送の試験とは別に保持する。ネイティブプロジェクトをproject.native、コールバックトレースの原本をbefore.jsonとreopened.jsonとして保存する。host.jsonには、native-midi1-controlの範囲、ホスト名、バージョン、OS、アーキテクチャ、ドライバー、実測時に記録したホストとプラグインのバイナリの識別値、保存プロジェクトとトレースの正確な識別値を記録する。再検証では同じチャンネルとキーのMIDI 1.0 Note OnとNote Offを求め、コールバックのオフセットと再読込前後のメッセージバイトを照合する。音源の能力照会はイベント配送の観測として扱い、処理の拒否があれば診断に表示する。

```text
host.json
  scope = "native-midi1-control"
  host = {name, version, os, architecture, driver}
  hostBinary, module = {byteLength, sha256}
  savedProject = {byteLength, sha256} of project.native
  observations.before = {byteLength, sha256} of before.json
  observations.reopened = {byteLength, sha256} of reopened.json
```

```sh
python examples/sdk/check-addressed-note-ump-capture.py --midi1-control CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --midi1-callback-control CAPTURE
python examples/sdk/check-instrument-adoption.py MATRIX --operation midi1-independent-callback-control
```

両方の観測を比較できるようSDK受入マトリクスに保持します。入力の `intent.midi2` と独立DAWの保存プロジェクト `captured.rpp` をCAPTUREの直下に置きます。収録ごとの `notes-0.json` そして、 `notes-0.f32` の組を次のディレクトリに置きます。 `reference/before`, `reference/reopened`, `independent/before` そして、 `independent/reopened`。参照ホストは同じクリップを別々のプロセスで2回収録します。独立DAWは保存前と新しいプロセスで再読込した後に収録します。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --clap-ump-contrast-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

両方の参照収録でUMPの順序とPCMが一致することを再確認します。独立DAWの両収録では、MIDI 2.0が宣言されずUMPも届かないことを確認します。マトリクスは保存済みプロジェクトとPCMファイルの同一性も照合します。収録を読み取り専用で再検証する手順です。独立DAWで保存と再読込をまたいで実際にUMPが届くことは、別の受入条件です。

<a id="check-ump-in-a-host-library-without-a-song-timeline"></a>
#### ソングタイムラインを持たないホストライブラリでUMPを検証する

単体のホストライブラリには、フレームオフセットと2語のUMPで試験入力を渡せます。検証では明示したレンダー開始位置（既定値0）を基準に、ポートの宣言、コールバック内のオフセット、パケット順、PCMを照合します。レポートには1回のコールバックレンダーとして記録します。保存と再読込には、プロジェクトの保存前後を比較する検証を使います。

Windows x64の独立実装のCLAPホストライブラリが、48 kHzで7パケットすべてを配送しました。509フレームと257フレームの分割でPCMはバイト単位で一致し、参照ホストの結果とも一致しました。ライブラリ標準のハンドラーでは、検証器はパケットとPCMを証跡として保持し、次の診断を報告しました `CLAP_HOST_DIALECT_UNKNOWN`。アプリがMIDI 2.0の配送に対応する場合、CLAPホストのノートポート拡張で宣言できます。宣言と配送パケットは個別に記録します。

2回目の試験では、ホストバインディングをローカルで修正すると、アクティベーション中にノートポート拡張がMIDI 2.0対応宣言を返しました。同じプラグインのバイナリを使い、両方の分割で宣言、イベント、PCMの検証を通過しました。これは試験対象のホストライブラリのビルドで得た結果です。DAWプロジェクトの再読込とデバイス出力は、それぞれ別の受入試験で扱います。

```sh
python examples/sdk/check-addressed-note-ump-route.py --write-clip intent.midi2
python examples/sdk/check-addressed-note-ump-route.py --write-packets packets.txt
# Use a trace-enabled CLAP build and set OSTF_CLAP_NOTE_TRACE_DIR to CAPTURE.
# Enable OSTF_CLAP_CALLBACK_TIMING=1 and OSTF_CLAP_CALLBACK_PCM=1.
CLAP_HOST CLAP_MODULE --sine-ump-callback-render < packets.txt
python examples/sdk/check-addressed-note-ump-capture.py intent.midi2 --callback-render CAPTURE/notes-0.json CAPTURE/notes-0.f32
```

<a id="use-one-instrument-with-configured-midi-20-and-mpe-routes"></a>
#### 同じ音源でMIDI 2.0とMPEの設定済み経路を使う

参照音源は1つのポートでraw MIDIとMIDI 2.0を宣言し、MIDI 2.0を優先します。ホストは利用可能な形式を選び、対応する経路を用意します。MPEでは2音をメンバーチャンネル2と3に割り当て、プレッシャーの初期化を送ります。MIDI 2.0では専用のGroup 4とChannel 3、2つのNote Indexを使います。音源はリセットまで1つの設定済み経路を維持します。両経路を対象とするイベントが同じブロックにある場合は、音声やボイス状態を更新する前に拒否します。

割り当て外のチャンネルから届いたraw MIDIは、設定済みの発音や処理の上限に影響しません。初期化されていないメンバーはプレッシャーの初期化を受け取るまでNote Onを無視します。MPEの収録報告では割り当て外のraw MIDIを示し、受理したノートを期待するパケットとPCMに照合します。

同じ入力で発音する対照として、通常のMIDI 1.0サイン波音源を使います。48 kHz・1コールバック512フレームのWindows x64 Null Audioホストで、A4を2音重ねたクリップを保存し、開き直します。このホストはコールバックでは2音をチャンネル1に連続して送りました。両回ともホストは再生開始時にCC121を送り、ベロシティ64と96のノートをフレーム2400で切り替え、フレーム4800で最後のNote Offを送りました。通常の音源ではリリースを含む6,000ステレオフレームのPCMが保存前と再読込後で一致しました。対象を限定した音源は全コールバックを完了しました。この試験ではチャンネル1がMPEのメンバーチャンネル外のため無音でした。測定したのはコールバックのPCMとMIDI 1.0の経路です。デバイス出力とネイティブMIDI 2.0配送は別の受入試験で扱います。

両方のサイン波モジュールを次のオプション付きでビルドします。 `PORTABLE_DSP_CLAP_NOTE_TRACE=ON`」セット `OSTF_CLAP_NOTE_TRACE_DIR` には実行ごとに新しいディレクトリを指定し、次のオプションを有効にします。 `OSTF_CLAP_CALLBACK_TIMING=1` そして、 `OSTF_CLAP_CALLBACK_PCM=1`。動作中のインスタンスのJSONトレースを渡し、同じ名前の `.f32` を同じディレクトリに置きます。

```sh
python examples/sdk/check-clap-midi1-route-control.py --plain PLAIN_BEFORE.json PLAIN_REOPENED.json --scoped SCOPED_BEFORE.json SCOPED_REOPENED.json
```

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_ump_mpe_clap
python examples/sdk/tools-editing/render_stacked_note_reference.py C_ABI_LIBRARY REFERENCE --no-envelope
python examples/sdk/check-addressed-note-mpe-route.py --midi intent.mid --project PROJECT --reference REFERENCE/expressed.wav --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32 --require-dual
```

Windows x64の収録では、REAPER 7.86は設定済みMPE経路でraw MIDIを使いました。保存前と再読込後で7メッセージが一致し、ステレオ8,000フレームすべてがMPEの独立基準と完全一致しました。同じモジュールで、参照ホストからのMIDI 2.0パケット7個も受信しました。各経路をそれぞれの値の符号化に沿った基準で照合します。

REAPERの別の収録では、別トラックからMIDIチャンネル9のノートを同じポートに送りました。保存前と再読込後の報告は設定外の2イベントを示し、PCMは元の結果と一致しました。参照ホストでも、MIDI 2.0の発音中に割り当て外のMIDIメッセージ257件を混ぜてPCMの一致を確認します。Windowsの独立CLAP検証器は33件成功、失敗0件、スキップ11件でした。

<a id="replay-the-saved-gates-and-pressure-refusal"></a>
#### 保存済みの発音区間とプレッシャー拒否の証跡を再検証する

元のノートと音声の収録を、ネイティブプロジェクト、試聴用MIDI、独立した基準WAVと一緒に保存します。正常な比較結果と、1音目のプレッシャーのチャンネルだけを2から9に変えた対照を保持します。対照には元のPCMを使います。再検証では保存された発音区間を個別に照合し、別のチャンネル9の発音と消音が両方の収録にあること、宛先を変えたプレッシャーではMPE経路が選ばれないことを確認します。

```text
CAPTURE/
  intent.mid
  captured.rpp
  expressed.wav
  before-notes.csv
  after-notes.csv
  before/notes-0.json
  before/notes-0.f32
  after/notes-0.json
  after/notes-0.f32
  dual-mpe-route.json
  before-retargeted.json
  retargeted-refusal.json
```

```sh
python examples/sdk/check-addressed-note-mpe-route.py --isolation-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --dual-mpe-isolation-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

受入マトリクスの検証は、保持した入力から両方の結果を再計算します。プロジェクトのバイト列を収録の識別に使い、保存ノートの一覧から発音区間を確認します。証跡の再検証ではDAWを起動しません。

<a id="bank-and-program-at-a-visit-entry"></a>
### Visit入口のBankとProgram

試験素材はSource Tick 3840から再生を始めます。同じ論理バスとチャンネルで、Program Changeより前に明示された最新のBank Select MSBとLSBを対応付けます。別のTickにある先行イベントは個別に報告し、Program Changeより後に並ぶBank Selectは、そのProgramには適用しません。

参照ホストは、設定された送り先に応じて、MIDI 1.0のBank SelectとProgram Changeの列、またはBank Valid付きのMIDI 2.0 Program Changeパケットを1つ生成します。UMPのGroupはホストの接続設定から取得します。試験では各規格用のメモリー内出力を使います。 [MIDI 2.0 Program Changeの仕様](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-104-UM_v1-1-2_UMP_and_MIDI_2-0_Protocol_Specification.pdf#page=56)

Bank Selectの不足、順序の曖昧さ、チャンネルの未解決がある場合は、Programメッセージを生成しません。OSTF上でProgramが確定していても、使用する規格のホスト経路が未設定の場合は生成を保留します。経路設定だけが異なるケースは同じOSTFPバイト列で試験します。

```sh
python examples/sdk/check-midi-entry.py artifacts/midi-entry
node examples/sdk/check-midi-entry.mjs artifacts/midi-entry
```

[Python試験素材と実行例](../../../../examples/sdk/check-midi-entry.py) · [JavaScriptでの照合](../../../../examples/sdk/check-midi-entry.mjs)

<a id="ostfp-handoff-with-retained-audio"></a>
## 代替音声を含むOSTFPの引き継ぎ

参照ホストはネイティブプラグインを利用できない状態でOSTFPを開きます。設定データの束縛を保持し、任意の外部プリセットを未解決として示します。ホストからプリセットのデータを受け取った場合は、宣言済みのハッシュと照合します。プリセットは汎用の外部素材として宣言し、照合できたデータを対象のアプリに渡せます。

参照ホストは、保存済み音声の試聴に必要な受入記録を照合できます。OSTFPと外部で確認した受入記録のSHA-256を両方指定します。例専用のorg.example.ostf.handoff-receipt 1.0.0付随文書は、確認済み記録と完全に一致している必要があります。ホストは保存された対象データと要求されたTick範囲を確認してから、新しいWAVを書き出します。 [参照ホストの受入試験](../../../../examples/sdk/test_ostfp_handoff_preview.py)

report.jsonを含む受入素材のフォルダーを指定し、JavaScript参照ホストで同じOSTFPを開きます。確認済みの2つのSHA-256と、新しいWAVの出力先を指定します。ホストが必須付随文書と保存済み音声の対象データを再確認し、スコアからフレーム境界を計算します。WAVとPCMのハッシュをPythonの結果と直接比較できます。

```sh
node examples/sdk/check-ostfp-handoff.mjs FIXTURES --reviewed-companion-archive PROJECT.ostfp --expected-archive-sha256 ARCHIVE_SHA256 --receipt-sha256 RECEIPT_SHA256 --export-reviewed-companion-preview NEW.wav
```

確認済みの保存音声を参照プロジェクトに適用するには、再生の承認を取るときと適用するときにアーカイブのSHA-256を指定します。SQLiteホストは必須付随文書の照合結果と音声の選択を同じ改訂に保存します。別のホスト接続から保存音声と照合結果を読み直せます。Undoは音声と照合結果をまとめて取り消し、OSTFPの原本を保持します。

例では、スコア、Production、DSPグラフ文書、入力、設定、保存済みWAVを期待する識別情報と照合します。PCMをデコードする前に、宣言済みのソースチャンネルとTick範囲も確認します。入力、グラフ、設定、要求範囲が違うと、PCMをデコードする前に拒否します。試験素材には別途作成した波形が入っているため、元の処理との関係は未評価です。

Pythonのスクリプトは受理したOSTFP、3種類の変更済みアーカイブ、報告書を書き出します。JavaScriptで各アーカイブを開き、代替素材、経路、設定、外部プリセット、依存関係の不一致を照合します。固定された5.4の試験素材を既存の移行手順でOSTFP 2.0に変換します。 [Pythonの引き継ぎ試験](../../../../examples/sdk/check-ostfp-handoff.py) · [JavaScriptのアーカイブ確認](../../../../examples/sdk/check-ostfp-handoff.mjs)

メンバーのSHA-256が一致しない場合、版に対応するバリデーターはエラーコードとメンバーパスを返します。バイト列の整合性エラーにはJSON Pointerがありません。

宣言されたメンバーがない場合や同じパスを二重に宣言した場合は、事前照会でManifestのパスフィールドと、該当する素材または文書のIDを返します。エラーコードは従来の無効なManifestと同じです。DAWprojectへの引き継ぎは書き込み前に拒否し、元のアーカイブと書き出し済みプロジェクトを保持します。

```sh
python tools/bootstrap_baseline.py
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/handoff --with-missing-members
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff
```

<a id="transfer-instrument-state-between-hosts"></a>
### ホスト間で音源の状態を引き継ぐ

保存されたプラグイン形式とIDで音源を照合し、OSTFPリーダーでProductionに束縛された状態を読み取ります。CLAP参照ホストがゲイン0.5の状態を保存し、検証スクリプトがその状態をOSTFPに格納して別プロセスで復元します。受信側は48 kHzでA4の試験音64フレームを生成し、左右両方を期待波形と照合します。再保存した状態のバイト列も元と一致することを確認します。

音源が未導入、IDが異なる、または導入済み音源が状態の版を受け付けない場合も、元のアーカイブを保持します。診断には音源、状態メンバー、Productionのフィールドを記録します。メンバーのダイジェストが一致しなければ、音源を開く前にSDKが拒否します。任意の外部プリセットは、ホストが渡したバイト列を宣言済みダイジェストと照合できます。参照ホストではBankとProgramは未割り当てで、外部プリセットに保存済みのネイティブ状態を置き換える権限はありません。

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_poly_clap
python examples/sdk/check-instrument-preset-transfer.py CLAP_HOST POLYPHONIC_CLAP_MODULE artifacts/instrument-transfer
node examples/sdk/check-instrument-preset-transfer.mjs artifacts/instrument-transfer
```

[音源状態の検証スクリプト](../../../../examples/sdk/check-instrument-preset-transfer.py) · [JavaScriptの引き継ぎ検証](../../../../examples/sdk/check-instrument-preset-transfer.mjs)

同じ検査例で、参照音源のシリアライズ済み状態を含む必須外部プリセットを試す。受け取り側では、アクセスを許可したバイト列をManifestに照合し、保存済みのネイティブ状態と完全に一致していることを確認してから音源を生成する。未提供、ハッシュ不一致、別のハッシュで正しく宣言されていても保存状態と異なるプリセットは、ホストの呼び出し前に拒否する。許可された場合、別プロセスで外部のバイト列から音源を復元する。JavaScriptの検査でこの記録を必須にするには `--require-external-recall` を指定する。

プリセットの提供を求める前に、最初の検査で得たアーカイブの識別情報を保持します。選択したOSTFPが変わった場合、参照ホストは音源を起動する前に /originalIdentity/sha256 に SDK.STALE_ARTIFACT を返します。試験ではZIPのコメントだけを変更して、正しいプリセットを渡します。JavaScriptの検証コマンドでは --require-archive-freshness でこの試験結果を必須にできます。

独立ホストでは、許可済み状態を読み込んだあとネイティブプロジェクトを保存する。別プロセスで開き直し、再度保存する。ホストの形式に従って両方から音源の状態バイト列を取り出し、再読込前後で同じ区間を48 kHz・ステレオFloat32で書き出す。同じノートと範囲で別プリセットの対照も書き出す。検査プログラムは抽出した状態をOSTFPのプリセットと照合し、再読込前後のPCMが完全一致し、対照の波形に差があることを確認する。

```sh
python examples/sdk/check-instrument-recall-capture.py REQUIRED_OSTFP AUTHORIZED_PRESET SAVED_PROJECT REOPENED_PROJECT SAVED_STATE REOPENED_STATE RECALLED_WAV REOPENED_WAV CONTROL_WAV --instrument-id CLAP_ID
```

2つの独立したホストのオフライン復元記録を残すには `source.ostfp`, `preset.bin` そして、 `capture.json` を受入セットの先頭のディレクトリに置きます。ホストごとのファイルは `primary` そして、 `peer`に置きます。各ディレクトリには `saved-project`, `reopened-project`, `saved-state.bin`, `reopened-state.bin`, `control-state.bin`, `recalled.wav`, `reopened.wav` そして、 `control.wav`を置きます。音源ID、イベントの範囲、ホスト・音源・プロジェクト・対照の状態のハッシュを収録記録に保存します。検証ツールは開発版SDKのプリセット認可処理を使い、供給された状態と取り出した状態のバイト列を照合します。

```sh
python examples/sdk/check-instrument-recall-capture.py --evidence EVIDENCE --archive-sha256 REVIEWED_SHA256 --retain COPIED_EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-native-recall-evidence EVIDENCE
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-native-state-recall
```

採取記録を確認済みのOSTFPに結び付けるには、前回の検査で記録したSHA-256を --archive-sha256 に渡します。ZIPコメントだけが変わった場合も、検証器はDAWプロジェクトとPCMを読む前に拒否します。TransitとREAPERの採取記録が、採取時に記録したOSTFPの識別情報と一致することを確認しました。

JavaScriptの検証ツールは、保存済みプリセットとオフラインPCMを別のSDK実装で照合します。プリセットやホストの収録データを読む前に、確認済みのOSTFPかを検査します。各ホストの再オープン後のPCMは、そのホストの元のPCMと一致する必要があります。ホスト間で音声が初めて異なるフレームも報告します。

```sh
node examples/sdk/check-instrument-recall-capture.mjs EVIDENCE --archive-sha256 REVIEWED_SHA256
```

JavaScriptで確認する範囲はプリセット状態の復元とオフラインでの保存・再オープンです。ノートイベントの伝達、リアルタイム処理、物理出力にはそれぞれ別の証跡が必要です。

配布試験では2ホスト分の合成データを生成し、隔離導入したPython wheelとnpmパッケージで照合します。6件の拒否対照を含む試験結果をハッシュで固定します。実DAWの結果を再現する場合は、収録したデータを使用します。


音源証跡の照会でも、preset-native-state-recall操作に事前確認したOSTFPのSHA-256を指定できる。一致した場合は結果に原本の識別情報が含まれる。不一致の場合はホストのキャプチャを再検証する前にSDK.STALE_ARTIFACTを返す。

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-native-state-recall --archive-sha256 REVIEWED_SHA256
```

2つの独立したホストで、許可された同じ12バイトのCLAP状態を保存・復元しました。各ホストは別プロセスで再読込した後も、48 kHzのステレオFloat32の24,000フレームが一致しました。異なるプリセットを使う対照では書き出しが変わりました。ホスト間の波形は、同じ音高の2音目のMIDI 1.0ノートが始まるフレーム2,400から差が出ました。照会では復元の成功とホスト間のPCM差を確認できます。PCM差の診断コードは `REFERENCE.HOST_PCM_DIFFERS`. [2ホストでの状態復元を照合するツール](../../../../examples/sdk/check-instrument-recall-capture.py)

同音高の重なりを検証するには、トレースを有効にした音源で保存前後のプロジェクトを再生します。CLAPノートのトレースとFloat32 WAVをdeliveryディレクトリに格納します。ファイル名の例はsame-channel-primary-saved.jsonとsame-channel-primary-saved.wavです。ケース名はsame-channelまたはseparate-channels、ホストはprimaryまたはpeer、段階はsavedまたはreopenedです。delivery/capture.jsonのinstrumentExecutableSha256に、トレースに使用した音源のSHA-256を記録します。検証ツールはCLAPの秒タイムラインを使い、再読込前後のイベントとPCMを照合します。

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-overlap-delivery
```

作成した2音の範囲はフレーム0〜4,800と2,400〜7,200です。同じチャンネルでは、一方のホストがノートIDを付けずに4件すべてを指定位置で送りました。もう一方はフレーム2,400で1音目を消音してから2音目を開始し、2音目を4,800で消音しました。イベントは再読込後も同じでした。チャンネルを分けた対照では、前者が両方の発音期間を保ち、別々のチャンネルで送りました。後者の配送は両音とも最初のチャンネルとなり、発音期間は短くなりました。能力照会はこれらの観測とプリセットの復元を個別に返します。

インスタンスを分ける試験では、同じ音源の2つのインスタンスに1音ずつ割り当て、許可されたプリセットを両方に復元します。ミックスと対照用のソロを書き出し、保存済みプロジェクトを別プロセスで開いてミックスをもう一度書き出します。両ホストの記録を受入セットのsplit-instancesに保存し、ファイル名の先頭をprimaryとpeerで区別します。

| ホストごとのファイル | Evidence |
| --- | --- |
| primary-saved-projectとprimary-reopened-project | primaryの収録記録にあるsavedProjectSha256とreopenedProjectSha256で照合するネイティブプロジェクトのバイト列 |
| primary-saved-1.jsonとprimary-saved-1-state.bin、インスタンス2と再読込時の対応ファイル | 各インスタンスのCLAPトレースと抽出したプリセットのバイト列 |
| primary-saved.wav、primary-reopened.wav、primary-solo-first.wav、primary-solo-second.wav | 48 kHzの同じ24,000フレームを対象とするステレオFloat32のミックス・ソロ書き出し |

primaryとpeerの測定記録とinstrumentExecutableSha256をsplit-instances/capture.jsonに保存します。各インスタンスの状態と発音区間、再読込前後のPCMの完全一致、ソロを足した参照波形を照合します。両ホストとも24,000フレームのミックスはバイト単位で一致しました。各ホストでミックスとソロの合算との差は、Float32の振幅で最大3.73 × 10⁻⁹でした。

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-split-instances
```

分けた2音のうち1音目に、スコアが指定した位置と値でプレッシャーを適用します。保存済みプロジェクトを別プロセスで開き直し、両方のCLAP入力と音源状態、ミックス、対象外のソロを採取します。同じ受入セットのsplit-pressureに、split-instancesと同じファイル名とcapture.jsonの項目で保存します。solo-firstの書き出しは省きます。試験はプレッシャー未適用のソロを参照し、2音目のソロが変わらないこと、届いたプレッシャーの位置、発音の残りとリリース中のミックスを照合します。

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-split-pressure
```

48 kHzの試験では、スコアのプレッシャー値32をフレーム3,600の1音目のA4に指定しました。一方のホストではCLAP Pressureがその位置に届き、1音目を32/127のゲインにした期待ミックスとの差は最大3.73 × 10⁻⁹でした。もう一方では発音・消音イベントが届き、CLAP Pressureはトレースに現れず、ミックスは未適用時と一致しました。両ホストで再読込後も同じ結果が得られ、対象外のソロは未適用時の参照と一致しました。測定した経路でプレッシャーが届かない場合の診断コードは `REFERENCE.CLAP_PRESSURE_NOT_DELIVERED` です。

参照用の正弦波音源では、対象ノート専用のインスタンスで、オフライン処理時にプレッシャーを出力ゲインに変換できます。照合済みプリセットのゲインにプレッシャーの比率を掛けます。48 kHzの試験では、フレーム3,600の手前まで0.5を維持し、そこから0.5 × 32/127に切り替えます。スコアの他のノートが同じインスタンスを使う場合は `REFERENCE.GAIN_TARGET_NOT_ISOLATED` と両方のノートIDを返します。この試聴方針は参照音源とその状態の構造に対応します。

チェックアウトのPython SDKでオフライン試験素材を生成します。ホストでの採取と同じOSTFP・照合済みプリセット、フレーム単位の再生計画、正弦波の式から計算したステレオFloat32の期待WAV4本が得られます。計画には発音・消音位置、ベロシティ、対象ノート、ゲイン変更、共有インスタンスを拒否する条件と各素材のハッシュが入ります。生成されたWAVは期待値です。

```sh
python examples/sdk/check-isolated-gain-audition.py CAPTURE
```

ホストを単独で検証するには、計画を適用し、プロジェクトを保存して再読込します。生成したディレクトリにネイティブプロジェクトをsaved-projectとreopened-projectとして置きます。保存時のトレースはsaved-first.jsonとsaved-second.json、再読込時も同じ命名に従います。状態バイト列はsaved-first-state.binの形式で、両音源・両段階分を保存します。saved.wav、reopened.wav、solo-second.wavを追加します。capture.jsonにはhost、hostVersion、os、architecture、hostExecutableSha256、instrumentExecutableSha256、savedProjectSha256、reopenedProjectSha256を記録します。検証器は期待値を再計算し、受信イベントとデコード済みPCMを照合します。他OSで独立した記録を採取できたら、比較オプションを使えます。

```sh
python examples/sdk/check-isolated-gain-audition.py CAPTURE --verify-capture
python examples/sdk/check-isolated-gain-audition.py CAPTURE --compare-hosts OTHER_CAPTURE
python examples/sdk/check-isolated-gain-audition.py CAPTURE --compare-captures OTHER_CAPTURE
```

ホスト比較では、異なる2つのホストの実行バイナリを確認します。同じOSで同じ音源ビルドを使えます。Windows x64のREAPER 7.86とTransit 0.7.6で、同じCLAP音源ビルドにフレーム3,600のゲイン変更が届きました。各ホストは両インスタンスの照合済み状態を保持して、それぞれのプロジェクトを保存・再読込しました。4本のステレオ書き出しをデコードしたPCMは全24,000フレームでバイト一致し、対象外のソロもバイト一致しました。測定したWindowsのオフライン経路を2ホストで確認できました。

ノートイベントを受け取るCLAPサンプルを次の設定でビルドします `PORTABLE_DSP_CLAP_NOTE_TRACE=ON` 。さらに次の環境変数を設定します `OSTF_CLAP_PARAMETER_TRACE=1` 。相手ホストの保存時と再読込時のプロジェクト、各段階での両インスタンスの状態とコールバック記録、両ミックスおよび2音目のソロを次のディレクトリに保存します `split-gain`。インスタンス分割試験のファイル名からホスト名の接頭辞を外し、プロジェクトと音源バイナリのハッシュ、hostRole、instanceByNote、sharedInstanceByNoteをcapture.jsonに記録します。同じ一式に、プレッシャー未適用とネイティブプレッシャーの対照を含めます。検証器は受信したゲイン変更と状態、対象外のソロ、再読込後のPCMの完全一致、およびネイティブプレッシャー出力との許容差を確認します。

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-isolated-gain
```

Windows x64での採取では、代替経路が保存時と再読込時の両方でフレーム3,600にゲイン0.12598425を届けました。書き出した音声と別ホストのネイティブプレッシャー出力との差は最大3.73 × 10⁻⁹でした。ネイティブプレッシャーの照会では、引き続き相手ホストでの配送欠落が報告されます。

このオフライン経路を異なるOSで比較するには、同じOSTFP、プリセット、SDK版を使い、OSごとに独立して取得した試験記録を用意します。比較処理は両方の記録を再検証し、別のネイティブバイナリであること、経路、および共有インスタンスを拒否することを確認します。PCMのバイト一致と最大サンプル差は個別に報告します。絶対許容差2⁻²²を超えた場合は、最初に該当したフレームとチャンネルを返します。対象はオフラインレンダーです。

```sh
python examples/sdk/check-instrument-adoption.py FIRST_MATRIX --compare-isolated-gain SECOND_MATRIX
```

再生中のゲイン変更を調べるには、コールバックの時間とPCMの記録を次の環境変数で有効にします `OSTF_CLAP_CALLBACK_TIMING=1` そして、 `OSTF_CLAP_CALLBACK_PCM=1`。2種類のコールバックサイズで、保存時と再読込時のプロジェクトをそれぞれ新しいプロセスで開きます。ミュートしたマスターより前の両音源の出力を採取し、各音源の状態バイト列、イベント記録、インターリーブFloat32出力を次のディレクトリに置きます `gain-playback`。接頭辞はshort-saved、short-reopened、long-saved、long-reopenedを使います。プロジェクトをPREFIX-project、各音源のファイルをPREFIX-N-state.bin、PREFIX-N.json、PREFIX-N.f32として保存します。Nは1または2です。capture.jsonには音源バイナリのハッシュと、各実行のドライバー、サンプルレート、報告されたブロックサイズ、最後に取得した再生位置を記録します。

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-isolated-gain-playback
```

検証器は受信イベントで各音源のPCMをプロジェクト時刻に合わせます。ゲイン変更の位置を確認し、各音源の12,000フレームを実行間で照合し、合算をオフラインミックスと比較します。Windows x64のREAPER 7.86では、48 kHzで144フレームと1,024フレームのブロックを観測しました。合算とオフラインミックスの差は最大3.73 × 10⁻⁹で、実測した全コールバックはブロックの音声時間内に収まりました。検証範囲はマスター前のプラグインコールバックです。メモリー割り当て、ブロッキングI/O、機器への出力は別途実測が必要です。

単独ホストの実再生を確認するには、オフライン検証の記録にplaybackディレクトリを追加します。同じ保存時・再読込時のプロジェクトを別プロセスで開きます。saved-first.jsonとsaved-first.f32に加え、2音目と再読込時の対応ファイルを保持します。playback/capture.jsonにhostExecutableSha256、instrumentExecutableSha256と、各段階のprojectSha256、device、observedPositionFramesを記録します。再生位置が進んでも音源の記録とPCMが空の場合は、段階とインスタンスIDを付けてobserved-unavailableを返します。

```sh
python examples/sdk/check-isolated-gain-audition.py CAPTURE --verify-playback
python examples/sdk/check-isolated-gain-audition.py CAPTURE --compare-playback OTHER_CAPTURE
```

停止後は音源を終了させるか、空のプロジェクトを開いて、トレースの書き出しが終わるまで待ちます。Transitの最初の採取には、音声処理を行っていない起動時の記録だけが含まれていました。音源を明示的に終了させて採取し直すと、48 kHzの480フレームのコールバックで、フレーム3,600のゲイン変更が記録されました。REAPER 7.86とTransit 0.7.6で、保存・再読込の両方において、2つの音源出力が12,000フレームにわたってバイト一致しました。比較範囲は音源コールバックです。

WindowsのDebug参照ホストでは、単独音源のゲイン経路について、コールバック内の割り当て、解放、プロセスI/Oを別途計測します。ランタイム、ホスト、CLAP音源はMSVCの共有Debug CRTでビルドします。計測前に、音源モジュール内の割り当て・解放と同期読み取りを対照として検出します。処理外で参照プリセットを復元し、フレーム3,600で出力ゲインを変えます。未加工の波形に指定の比率を掛けた期待値と、ネイティブプレッシャーの出力の両方を使って照合します。ブロックサイズを変えたPCMの一致と、2つ目の音源が対照と一致することを確認します。検証範囲は参照ホストで呼び出した音源コールバックです。

```sh
cmake -S sdk/portable-dsp/examples/clap -B CLAP_BUILD -DCMAKE_PREFIX_PATH=PORTABLE_DSP_DEBUG_INSTALL -DCLAP_INCLUDE_DIR=CLAP_INCLUDE -DCMAKE_BUILD_TYPE=Debug -DPORTABLE_DSP_CLAP_ISOLATED_GAIN_PROCESS_CHECK=ON
cmake --build CLAP_BUILD --config Debug --target portable_dsp_clap_test portable_dsp_sine_native_clap
ctest --test-dir CLAP_BUILD -C Debug -R portable_dsp_clap_sine_isolated_gain_process -V
```

マスターとプロセス出力を検証するには、トレースを有効にした等倍のCLAPゲインをマスターに挿し、ホストのPIDを指定してWASAPIでパケット時刻つきの収録を行います。各再生設定で即時発音と、試聴前に12,000フレームの無音を置くケースを実行します。無音ありのケースでは、両ノートとゲイン変更を同じ分だけ後ろへ移します。再生の証拠と同様に、プロジェクト・状態・音源トレースを保持します。gain-masterでは各再生ファイルの接頭辞にimmediateまたはprerollを付け、PREFIX-master.json、PREFIX-master.f32、PREFIX-process.json、PREFIX-process.f32leを追加します。capture.jsonには音源、マスター測定点、プロセス収録ツールの各バイナリのハッシュを記録します。

```sh
portable_dsp_c_wasapi --capture-process PID PROCESS.f32le 48000 --packet-clock --event-wait --announce-ready
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-isolated-gain-master
```

検証器は音源のPCMをマスターの測定点と照合し、ゲイン変更後の一意な波形区間でプロセスPCMを整列して、パケット時刻が比較区間を覆うことを確認します。Windows x64のREAPER 7.86で48 kHzを測定したところ、即時発音では最初のコールバック内に線形フェードがありました。144フレーム設定で143フレーム、1,024フレーム設定で1,023フレームに差が出ました。無音のプリロールを入れると、保存時と再読込時の両方で全24,000フレームがバイト一致しました。検証範囲はWindowsのプロセスループバックまでです。

重なったノートのプレッシャー試験では、復元済みCLAP音源の別々のインスタンスに2音を割り当てる。先のノートのプレッシャーは、そのノートのインスタンスへ渡す。参照サイン波音源は、最後に受け取った有効なVolumeまたはPressureを線形ゲインとして使う。検査ではスコアの時計と試験用の1,200倍の時間伸長を使う。ノートの開始・終了とプレッシャーの宛先を照合してから、2つの単音書き出しを基にPCMを比較する。

```text
CAPTURE/
  saved-project.bin           reopened-project.bin
  saved-first-state.bin      reopened-first-state.bin
  saved-second-state.bin     reopened-second-state.bin
  saved-first-trace.json     reopened-first-trace.json
  saved-second-trace.json    reopened-second-trace.json
  first.wav  second.wav  expressed.wav  reopened.wav
```

```sh
python examples/sdk/check-instrument-pressure-capture.py REQUIRED_OSTFP AUTHORIZED_PRESET CAPTURE --instrument-id CLAP_ID
```

単一インスタンスのMPE試験では、MIDIイベント検査に必須プリセットを渡す。検査は認可済みのバイト列でOSTFPを開き直し、保存時と再読込後のネイティブプロジェクトから抽出した状態と照合してから、2つのイベント記録と書き出し音声を確認する。ホスト側の処理はメンバーチャンネルと、同一フレーム内の消音・初期化順を保持する。状態の比較にはMPE試験素材と同じスコアを使う。

<a id="send-events-in-the-exported-frame-order"></a>
#### フレームごとに書き出した順番でイベントを送る

サンプルの検証ツールは、再読込した試験素材からパケットの順序を書き出す。OSTFPとスコアのハッシュ、サンプルレート、試聴用のフレーム倍率、各パケットのフレーム、ノートID、役割、MIDIバイトを含む。ホスト側の処理は、配列の順にブロック内の相対位置へパケットを送る。フレーム4096ではNote Off、初期チャンネルプレッシャー、Note Onの順になる。プレッシャー0の意図や個別の音高を推測する必要はない。

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan --export-schedule > schedule.json
python examples/sdk/check-mpe-clap-delivery.py prepared-plan schedule.json observer.json --ordered-schedule
```

標準出力をUTF-8で保存できるシェルを使う。出力したファイルを保持し、書き出しと検証で同じフレーム倍率を指定する。同一フレーム内のパケットを入れ替えた場合、音源側の記録が正しくても検証ツールは拒否する。従来のStandard MIDI Fileモードも利用できる。このスケジュールは試験用の形式で、SDK APIやOSTFスキーマの版とは独立する。

Windows x64の独立DAWでは、単一のCLAPインスタンスの前に小さなイベント送出処理を置いた。トラックには無音のオーディオクリップを置き、MIDIクリップは取り込まなかった。48 kHzのオフラインレンダーでは、プロジェクトを開き直す前後とも全10件のパケットが届いた。必須プリセットの状態とデコード後のステレオPCMは完全一致し、独立した参照波形との最大絶対誤差は6.46e-8未満だった。検証した範囲はフレーム0からの連続オフライン処理1回分。シーク、ループ、実機再生、他のプラグイン形式は個別に検証する。

ブロック分割の違いを検証するには `--require-repartition` を使い、比較資料を指定する `--after-reopen TRACE WAV` そして、 `--reference-instrument-wave WAV`。検証では、パケットの曲中のフレーム位置、順序、デコード後のPCMが一致し、少なくとも1件のブロック内位置が変わっていることを確認する。位置の列が同じ場合の診断コードは `mpe-event-block-offsets-unchanged`。特定のブロックサイズを検証する際は、受信側プラグインが記録したコールバックの長さも別途確認する。

同じ独立DAWで、試験用に先読みFX処理を無効にし、実測256フレームと480フレームのコールバックでレンダーした。プロジェクトのフレーム4096の3件は、ブロック内の位置が0から256に変わっても同じ順に届いた。各条件で保存と再読込の前後を合わせた4回のレンダーすべてで、10件のパケットとデコード後のPCMが完全一致した。検証範囲はオフライン処理。

<a id="rebuild-the-instrument-state-before-a-seek"></a>
#### シーク前に音源の状態を再構成する

参照ホストでサンプル単位のシークを実現するには、音源をリセットし、初期状態からパケットを順に再送して、対象フレーム前の音声を破棄する。対象位置では音源の状態をそのまま引き継ぎ、そこにあるパケットを音を出す最初のブロックで送る。試験では、ノートとプレッシャーが重なるフレーム3120、チャンネルを再利用する4096、リリース中の4301へ移動する。各位置からのステレオ出力は、連続レンダーとサンプル単位で一致することが条件。発音中のノートと現在のプレッシャーだけを送る対照では、発振器とエンベロープが最初から動くため出力が変わる。

ネイティブのシーク試験では、再生位置の移動と発音状態の復元を個別に確認します。48 kHzでA4をフレーム0から47999、C5を48000から71999まで鳴らし、12000を過ぎてA4が鳴っている間に12000へ戻します。実時間のCLAP記録とステレオのプロセス出力に加え、フレーム96000で終わる連続レンダーとシーク位置から新規に開始したFloat32レンダーを渡します。曲位置とプラグイン稼働時の両方の時刻で、最初の発音、シーク時の消音、その後のC5を照合します。リリース後の無音と残りのサンプルが新規開始の波形と一致する場合、保持中のノートが復元されなかったことを確認できます。この結果だけでは、音を連続させるシークへの適合は確認できません。

```sh
python examples/sdk/check-held-note-seek-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE
```

無音で事前処理するには、インストラメントの後段に信号スイッチを置き、曲の先頭から再生します。スイッチの値をフレーム0で0、出音を始めたいフレームで1に設定します。ゲートを通さない書き出し音声は次の名前で保存します。 `reference.wav`。保存したプロジェクトの名前は `gated.project`、オフライン出力の名前は `gated-bounce.wav` そして、 `gated-reopened.wav`とし、ゲートを使った実時間再生の記録とプロセス音声を渡します。検証器は波形ごとに出音開始を調べます。厳密タイミングを指定すると、出音開始後の波形が一致していても、出音が遅れた場合は不合格になります。実測したホストでは、ブロック途中を指定したミキサーのミュート解除が遅れ、CLAP信号スイッチは実時間とオフラインの両方で指定サンプルから出音しました。

```sh
python examples/sdk/check-held-note-seek-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE --muted-prefix-frame 12001 --gate-module SWITCH_MODULE --require-exact-prefix
```

2インスタンスの切り替え試験では、2つ目のノートクリップを30025フレーム後へずらし、参照波形の12001フレーム相当まで無音で処理します。曲位置42026フレームの同じサンプルで、前の出力を閉じて次の出力を開きます。前のA4はNote Offが45000フレームに届くよう短くします。両インスタンスでA4のローカルIDは同じです。切替先のA4は78025フレームまで鳴ります。

実時間・オフライン・再読込後のステレオPCMを、切り替え前は連続再生、切り替え後は切替先の参照位置からのPCMと照合します。両インスタンスの記録と2つのオフライン出力をネイティブプロジェクトとともに保持します。切替先に45000フレームでNote Offを送る対照は、イベントとPCMの両方で不合格になります。この試験では再生中のタイムラインに切り替えを予約します。ループと改訂に応じたイベント受付は別の受入試験で確認します。

```sh
python examples/sdk/check-instrument-switch-capture.py CAPTURE_DIRECTORY OUTGOING_TRACE.json INCOMING_TRACE.json HOST_EXE CLAP_MODULE SWITCH_MODULE
```

同じ素材でネイティブのループを確認するには、曲位置12001フレームから60001の直前までの半開区間を設定します。ループ先頭から再生して3周分を記録します。ホストが設定したループ区間、実時間のステレオ音声とCLAPの記録、連続再生とループ先頭から新規に始めたFloat32出力、入力プロジェクトを渡します。曲位置と稼働フレームの両方で、48000フレームのC5 Note Onと折り返しでのNote Offを照合し、イベントで観測したループフラグを返します。状態を復元しない対照では、折り返しの短いリリースの後、連続再生ならA4が鳴る区間も次のC5まで無音になります。

```sh
python examples/sdk/check-held-note-loop-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE
```

実測したホストでは曲位置が設定どおりループ先頭へ戻っても、イベントのCLAPループフラグは設定されませんでした。2回の収録はサンプル単位で一致しました。別の収録はイベントの検証に通りましたが、第2周のPCM検査で不合格になりました。PCMが一致しない場合は、比較項目、周回と、最初の相違がある曲位置と収録位置を返します。

インストラメント出力とプロセス音声を同時に測るには、記録機能が有効なビルドを使い、OSTF_CLAP_CALLBACK_PCMを1に設定します。実時間のイベント記録が指す付随PCMファイルを、コールバックPCMのオプションで検証器に渡します。参照インストラメントは有効化時に524288フレーム分のステレオ領域を事前に確保し、無効化時にインターリーブFloat32を書き出します。記録に空白があったり上限に達したりした場合は不完全になります。検証器はインストラメントとプロセスの時刻をそれぞれ照合して、相違を観測した箇所を返します。

```sh
python examples/sdk/check-held-note-loop-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE --callback-pcm CALLBACK.f32
```

3つ目の測定点を得るには、記録機能を有効にしたCLAP Gain Previewをゲイン1でマスタートラックの最後に挿します。コールバックPCM記録を有効にすると、ゲイン例がミックスの記録と付随PCMを別に書き出します。両ファイルとゲインモジュールを検証器に渡します。同じループに対してインストラメント、マスター挿入、プロセス収録を個別に位置合わせして照合します。不一致の場合は該当する測定点で最初に異なるフレームを返します。この測定点はマスター挿入エフェクトの出力で、ホストの最終出力と収録経路より前にあります。

```sh
python examples/sdk/check-held-note-loop-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE --callback-pcm CALLBACK.f32 --master-tap MIX_TRACE.json MIX.f32 GAIN_MODULE
```

WASAPIのプロセス収録では各パケットの時刻も記録できます。各行には、連結したPCM上の開始位置、フレーム数、フラグ、デバイス位置の報告値、100ナノ秒単位のQPC時刻を格納します。検証器は繰り返し現れる音の目印を、連結したPCMとパケット時刻の両方で比較します。同時に収録したマスターと目印を揃えると、マスターで未観測の区間と、受信したPCMの相違を別々に報告します。測定したプロセスループバックではデバイス位置が一定だったため、時刻照合にはQPCを使いました。 [MicrosoftのGetBufferリファレンス](https://learn.microsoft.com/windows/win32/api/audioclient/nf-audioclient-iaudiocaptureclient-getbuffer)

```sh
portable_dsp_c_wasapi --capture-process PID LOOPBACK.f32le 48000 --packet-clock > PACKETS.json
python examples/sdk/check-wasapi-packet-clock.py PACKETS.json LOOPBACK.f32le --anchor FIRST --anchor SECOND --anchor-period-frames 48000 --master MIX.f32 --master-alignment MASTER_ANCHOR MASTER_START MASTER_END
```

<a id="check-master-window-continuity"></a>
##### マスター出力の比較区間の連続性を検証

マスター出力の比較区間で全フレームの観測を必須にするには、下の厳密比較を使います。未観測フレーム、PCMの差、区間内のパケット境界で報告された不連続フラグには、それぞれ診断コードが付き、終了コードは失敗を示します。区間外の開始時や収録終了時の挙動はパケット診断で確認できます。対象はホストのマスター出力タップとWindowsのプロセスループバックです。物理デバイスへの出力とホストのスケジューリングの締切は別途測定します。

```sh
python examples/sdk/check-wasapi-packet-clock.py PACKETS.json LOOPBACK.f32le --anchor FIRST --master MIX.f32 --master-alignment MASTER_ANCHOR MASTER_START MASTER_END --require-continuous-master
```

イベント待機を指定すると、一定間隔のポーリングの代わりにWASAPIのバッファ通知を使います。パケット時刻の記録の版2では、取得時のQPC生値と周波数、音声通知の回数も保存します。検証器はパケット時刻が飛んだ箇所で、取得までの経過時間と前回取得からの間隔を照合します。版1の記録も引き続き読み込めます。始動時と終了時の読み取りが異なる区間を含むことがあるため、比較対象の楽曲区間を揃えます。 [MicrosoftのSetEventHandleリファレンス](https://learn.microsoft.com/windows/win32/api/audioclient/nf-audioclient-iaudioclient-seteventhandle)

```sh
portable_dsp_c_wasapi --capture-process PID LOOPBACK.f32le 48000 --packet-clock --event-wait > PACKETS.json
```

取得を意図的に中断する対照では、標準エラーの収録準備完了JSON行を待ってから再生を指示します。指示の直前と応答の直後に、準備完了行と同じWindows QPCの生値を記録します。オプションで、指定数のフレームをコピーした後に収録処理を一度だけ待機させます。待機中は取得済みのパケットバッファを保持しません。収録記録に待機前後の時刻を格納します。マスターの測定を続け、待機前後のパケットを時刻で照合します。待機による欠落と波形差を観測すれば、この素材で取得遅延が同じパターンを引き起こせると分かります。過去の計測で同じパターンがあっても、それだけでは当時の原因を特定できません。

```sh
portable_dsp_c_wasapi --capture-process PID LOOPBACK.f32le --packet-clock --event-wait --announce-ready --pause-drain 85000 120 > PACKETS.json
python examples/sdk/check-wasapi-packet-clock.py PACKETS.json LOOPBACK.f32le --launch-clock LAUNCH.json
```

```json
{
  "captureReadyQpc": 2201315103845,
  "qpcFrequencyHz": 10000000,
  "playSentQpc": 2201315606747,
  "playReplyQpc": 2201316088780
}
```

```sh
python examples/sdk/check-mpe-clap-playback.py prepared-plan CLAP_HOST MPE_MODULE
```

検証結果にはシーク先のフレームと、その前後で使ったブロックサイズを記録する。他の音源で同じ波形を再現するには、初期状態を再現し、状態の再構成に関わる入力をすべて渡す必要がある。今回の受入試験は参照音源のオフライン処理が対象。DAWの対話的なシーク、実機再生、長い履歴を再生する際の処理負荷は個別に検証する。

同じ参照試験では、CLAP音源を起動したままフレーム4096から6500の直前までの区間を3回再開する。ホストは再開ごとに再生の世代を進め、音源の状態を再構成する。イベントはキューに入った時点の世代を保持する。ホストは旧世代のNote OffをCLAPにブロックを渡す前に破棄し、同じMIDIバイト列を持つ現世代のNote Offは正しいフレーム6144で渡す。検証結果には旧世代イベントの診断コード、ノートID、関連フレームを記録する。3回とも同じ区間の連続レンダーとPCMが一致することが受入条件。照合を省いた対照では、MIDI入力が旧世代のNote Offを受理し、保持中の音が早くリリースされる。この試験は参照ホストでスクリプトによるオフラインの再開を検証する。

<a id="prepare-the-next-instrument-instance-ahead-of-a-held-note-loop"></a>
#### 発音中のノートをまたぐループに次の音源を事前準備する

ロードしたVST3モジュールの参照試験では、2つのインスタンスを使います。待機側は最大113フレームのブロックで最初の4000フレームを再生します。境界の前は稼働中のインスタンス、境界の後は待機側の出力を使います。切り替え時、ホストは古いNote Offを次のコードで拒否します。 `stale-transport-event`両チャンネルの波形はフレーム4800と7200の予定の消音を含めて連続再生と完全一致します。同じイベントを現世代として届けると、最初のブロックで左右の波形が変わります。この試験はオフラインで行い、結果を次の項目に記録します。 `preparedInstanceSwitch`.

以下のCMakeオプションで、VST3のリアルタイム処理モードとWindowsの共有Debug CRT計測を有効にし、波形比較を繰り返します。Portable DSPも同じDebug CRTにリンクしたビルドを使います。このCTestは同じサンプル比較を行い、この試験に限った計測値を報告します。Windows x64で131回の処理呼び出しを計測し、呼び出し中のCRT割り当て・解放とプロセスI/Oカウンターの増分はゼロでした。計測確認用の割り当てと読み取りは検出されました。呼び出しは参照ホストが駆動します。外部オーディオ機器での締切やホスト全体のスケジューリングは別途計測します。

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build/vst3 -DPORTABLE_DSP_VST3_PROCESS_CHECK=ON -DCMAKE_BUILD_TYPE=Debug \
  -DVST3_SDK_ROOT="PATH_TO_VST3_HEADERS" -DPortableDSP_DIR="PATH_TO_DEBUG_PORTABLE_DSP_CONFIG"
cmake --build build/vst3 --config Debug
ctest --test-dir build/vst3 -C Debug -R portable_dsp_vst3_prepared_switch_process --output-on-failure -V
```

VST3の再開試験では同じ固定容量のキューを4つのシークケースで使います。フレーム4000までのイベントをリセット済みの1インスタンスに再生します。古いNote Offまたはノート表現を除外すると、左右とも連続再生と一致します。取得時の世代を外した各対照では最初のブロックが変わります。Windows x64でVST3モジュールをロードした経路とインストラメントの直接実行を確認しています。

この参照例では、移動要求の再生世代と、演奏中の音源の位置を別々に管理します。制御側で待機中のVST3音源を準備し、経路、世代、移動先のフレーム、処理スロット、サンプルレートを提示します。オーディオ処理側はブロック境界で要求に合う登録済みの待機音源を採用します。準備が遅れたり提示内容が違ったりした場合は、現在のフレームから再生を続けます。制御側は処理結果を受け取ってからスロットを再利用します。

44.1 kHzと48 kHzで、移動を拒否した前後の継続出力512フレームを照合し、切り替え後の両チャンネルを移動先での連続再生と比較します。古い要求を受けても正しい移動先の準備結果がキューに残り、切り替え後は旧世代の消音が拒否されることを確かめます。単体のネイティブ参照ホストと読み込んだVST3音源で実行します。

```sh
ctest --test-dir build/vst3 -R portable_dsp_vst3_ready_seek_handoff --output-on-failure -V
ctest --test-dir build/vst3 -C Debug -R portable_dsp_vst3_ready_seek_process --output-on-failure -V
```

スレッドを分けた参照例では、制御側が準備済み音源を渡すキューと、音声処理側が結果を返すキューを固定容量で用意します。制御側は提示したスロットへの書き込みを止め、応答を受け取ってから再利用します。拒否された場合は提示したスロットが戻ります。採用された場合は、それまで発音していたスロットが戻り、制御側が次の移動に向けてリセットと準備を行えます。試験では準備が途中の段階で制御側を一時停止し、演奏中の音源の出力を照合します。その後、両サンプルレートで前方と後方へ切り替えます。試験の待ち合わせは音声処理側の受け入れ判定と音源処理の外で行います。

```sh
ctest --test-dir build/vst3 -R portable_dsp_vst3_threaded_seek_handoff --output-on-failure -V
ctest --test-dir build/vst3 -C Debug -R portable_dsp_vst3_threaded_seek_process --output-on-failure -V
```

CLAP参照ホストは、境界に到達する前に状態を再構成した別インスタンスで次の周回を開始できる。準備中は対象位置より前のイベントを処理し、その区間の音声は出力へ送らない。境界では出力ブロックを分割して準備済みの音源に切り替え、引退したインスタンスを次の準備に使う。終了フレーム上のイベントはループ範囲外。プリセットが保存する状態と、再生位置に応じて復元する音源状態には別々の役割がある。

同じ再生検証ツールは、この試験を preparedLoop に記録する。区間は2音が発音中のフレーム3120から6143まで。509フレームのホストブロックでは、3周の間に生じた2回の切り替えがいずれもブロック途中で、3回のステレオPCMが対応する連続レンダーと一致した。対象位置より前を処理せずにリセットした音源は、ループ開始時に無音となり、照合に失敗した。

ワーカーは待機音源をリセットし、対象位置より前の処理が成功してから返す。試験ではワーカーの開始を保留し、準備中のインスタンスを取得せずに切り替え要求が戻ることを確認する。オフラインの検証用処理は、ループ境界で終わるブロックをレンダーする前に準備完了を待つ。切り替え時の確認には待ち時間を設けない。検証結果には2回のワーカー準備のうち遅い方を記録する。計測範囲はワーカー開始後のリセットと事前処理で、キューの待ち時間、機器の処理期限、独立DAWのスケジューリングは含まない。

次の音源の準備が遅れた場合、参照実装は要求された再生経路と世代を、利用可能な入力と照合する。準備済みで照合に通った音源を優先する。該当する音源がなければ、ホストがその元データと区間に対して利用を確認したデコード済みPCMを使う。どちらも一致しなければ無音を選ぶ。その選択は次のループ境界まで保持し、前の世代の準備が遅れて完了しても、周回の途中で切り替えない。

CLAP参照試験では、ループ境界で準備を意図的に止めた。照合済みの連続レンダーを代替PCMに使い、ワーカーを待たずに3024フレームの1周全体を再現した。次の境界では、新しく準備した音源に戻った。準備済み音源と代替PCMが両方とも旧世代の対照では無音を選んだ。結果は lateLoopFallback に記録する。ファイルを代替音声に使う場合は、境界に到達する前に読み込みと照合を済ませる。この試験はオフラインの参照ホストで音源選択とPCMを検証する。

再生の検証結果には次の項目も含まれる。項目名は `workerPublication`。ワーカーは待機音源への最後のアクセスを終え、準備に成功した場合に、世代と次のイベント番号を一度だけ書き込む。境界処理はその通知を読み取り、音源状態を引き継ぐ。オフラインの試験ドライバーがワーカーを進める時点を制御する。試験では代替PCMを出力中に旧世代の準備を完了させ、続いてソースの範囲を次の値に変更する。 `[4096, 6500)` 。旧世代の準備結果が残っていても、新しい範囲用に照合済みの代替PCMが選ばれる。新しい世代の準備が通知された後は音源が優先され、新しい範囲の波形がサンプル単位で一致する。この参照例では既存のPortable DSP ABIとOSTFP形式を使う。独立DAWでの通知とホスト全体のリアルタイム動作は別途検証する。

再生結果の `preparedLoopAdmission` フィールドは、フレーム4096で新しいインスタンスへ切り替えたときに遅れて届くNote Offを追跡します。送信側はスケジュール時の世代を保持します。送受信が各1スレッドの固定容量キューでは、満杯なら書き込みを拒否します。受信側は古いイベントを次のコードで拒否します。 `stale-transport-event` 経路・チャンネル・音高が同じ場合にも除外します。切り替え位置の現世代の3イベントは順序を保ち、フレーム6144の現世代のNote Offは発音を終了します。ステレオFloat32 PCMは連続再生と完全に一致します。古いイベントの世代を外すと最初のブロックが変わります。参照ホストはオフラインの試験コードでレンダー呼び出しの外から送信タイミングを制御します。コールバックの締切と独立DAWとの接続は別途検証します。

<a id="reject-events-from-a-previous-transport-before-adapter-delivery"></a>
#### 旧世代の再生イベントをアダプターに渡す前に拒否する

CLAPとVST3の参照ホストは、同じイベント受け入れ処理を使う。ホストは受信側のアクティベーションごとに受け取り先のIDを割り当て、同じ受け取り先の内側で再生世代を管理する。キューに入れる時点で、イベントに両方を記録する。シークやループ再開時には、世代を進め、必要な音源の状態を再構成してから新しい世代のイベントを渡す。遅れて到着した処理も元の世代情報を保持する。値を再利用せずに世代を進められなくなった場合は、受け取り先のIDを廃止してから次のイベントを受け付ける。

参照例は、受け入れたイベントを元の順序のまま、呼び出し側が持つ固定容量のブロックに追加する。受け取り先の不一致、旧世代、未開始の世代、空き容量不足の場合は、ブロックも件数も変更しない。イベントの時刻、スレッド間の調整、リセット、状態再構成、容量不足時の対応はホストが管理する。送出ブロックに書き込む担当は1つとし、形式別の変換や送達の前に共通の診断コードを使う。

```text
wrong-transport-route
stale-transport-event
future-transport-event
transport-event-block-full
```

ネイティブ試験では、受け入れたイベントの順序が保たれ、拒否したイベントがブロックを変更しないことを確認する。両アダプターの結果には共通の旧世代イベント診断コードが記録され、再開したPCMを連続レンダーと比較する。この参照例はホスト側のC++で提供し、SDKの公開APIやOSTFのファイル項目の追加は伴わない。 [共通の受け入れ判定の参照実装](../../../../sdk/portable-dsp/examples/common/transport_event_admission.hpp)

<a id="verify-event-delivery-across-actual-daw-loop-wraps"></a>
#### DAWの実再生でループ周回ごとのイベント送達を検証する

0フレーム始まりのループを数周させ、CLAP音源を1回起動した間の記録を採取する。検証ツールはループフラグ付きのCLAP秒タイムラインで曲中の位置を求め、単調に増える起動後のフレームで各周を識別する。周回間隔が指定どおりであることを求め、各周を順序付きイベント列と照合する。診断は周回数、周回間隔、パケットの不一致を区別する。通常の連続キャプチャの検証では引き続きループ再生を対象外とする。

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan schedule.json loop-trace.json \
  --ordered-schedule --loop-cycles 16384 3
```

Windows x64の独立DAW試験では、MPEフレーズの全体とリリースの余韻をループに収めた。48 kHz、実測1024フレームのコールバックで採取した3周は、毎周10件のパケットが届いた。ホスト側の処理は、試験のために加えた旧世代のNote Offを毎周1件ずつ破棄した。世代を照合しない対照は毎周11件を送達し、検証で拒否された。音源の後段で出力を無音にした。本試験はフレーズ全体を周回する実再生でのイベント送達が対象。音声のサンプル単位での一致と、発音中の音をまたいで戻る場合の再構成は個別に検証する。

<a id="check-whether-a-loop-boundary-needs-instrument-reconstruction"></a>
#### ループ境界で音源の状態復元が必要か判定する

イベント列を送る前に、開始フレーム、範囲に含めない終了フレーム、受信側の音源のリリース長を試聴用フレームで指定する。参照のサイン波音源では48 kHzで480フレーム。不明な場合は unknown を指定する。ready はイベント列と指定した余韻長から、どちらの境界にも持ち越す音がないと判断できたことを示す。

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan --preflight-loop 0 16384 480
python examples/sdk/check-mpe-clap-delivery.py prepared-plan --preflight-loop 3120 6144 480
```

各境界のイベントを処理する直前の音源状態を調べる。範囲に含めない終了フレーム上のNote Offはループの外になる。拒否の場合は境界、ノートID、Note OnとNote Offのフレームを返し、発音中、余韻が残る場合、余韻長が不明な場合を区別する。境界でそれ以前の状態が必要になる場合は、境界を移動するか、音源状態を明示的に復元できるホストの経路を使う。参照素材では終了フレーム8671は最後のリリース区間内にあり、8672ならその区間を含む。このチェックは照合済みOSTFPのイベント計画を読み、音源を起動する前に診断を返す。検証範囲はこのMPEイベント列と指定された余韻長。

<a id="recover-a-rendered-loop-window-when-the-instrument-is-unavailable"></a>
#### 音源が使えない環境でレンダー済みのループ区間を取り出す

MPE引き継ぎ例で作ったトラック全体のフリーズと、利用を確認したフリーズ済みパッケージのハッシュを使う。受け取り側は元のスナップショットとフリーズの紐付けを照合し、終了フレームを含まない指定区間だけをWAVに書き出す。サンプルレート、ビット深度、チャンネル配置を保持したまま整数PCMをコピーする。結果には入力と出力のハッシュと元の正確なフレーム区間を記録する。2つのOSTFPには元のスコア、音源状態、完全なフリーズ音声が保持される。

```sh
python examples/sdk/check-mpe-frozen-handoff.py receive-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 window.wav --start-frame 3120 --end-frame 6144

node examples/sdk/check-mpe-frozen-handoff.mjs receive-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 window-js.wav --start-frame 3120 --end-frame 6144
```

検証した区間は2音が発音中の位置から始まり、48 kHz・ステレオで3024フレームある。フレーム3119まで音源状態を再構成してから出力を有効にしたレンダーとPCMが一致する。独立DAWはプラグインやフェードを介さず、オーディオトラックに区間を3回連続配置した。再読込前後のオフラインレンダーは、期待する9072フレームを完全に再現した。この例は元の位置を明示した代替音声の利用を対象とする。ループ境界で発音中の音源をリセットする動作は未検証。

インストール済みのPython／JavaScript SDKを使った参照例は、実測PCM24の区間と別のPCM16素材に対して、同一のWAVと照合結果を生成した。JavaScriptの例は、リポジトリのフリーズ草案用リーダーと、読み込み量を制限したPCM検査を使う。両例とも、信頼済みの値と異なるフリーズのハッシュ、元スナップショットの変更、保存済みレンダーの範囲外、既存の出力先を拒否する。

受け取り側DAWの書き出しを確かめるには、書き出しのフレーム単位で区間の配置位置を指定する。検証ツールは元の区間を開き直して照合し、その配置ですべてのサンプルを比較する。範囲外は完全無音を求める。許容誤差は受け取り側WAVの最下位ビット（LSB）を単位に明示する。既定では共通スケールに丸めずに変換した値が完全一致することを求める。

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 host-render.wav --start-frame 3120 --end-frame 6144 \
  --placement-frame 12000 --max-error-lsb 1
```

2つ目の独立DAWは元のPCM24 WAVを相対パスで参照し、移設可能なプロジェクトに全バイトを保持した。保存前・再読込後・移設後のPCM16出力は同一で、音のある範囲はフレーム12000から15023までだった。いずれも指定位置で比較すると最大差がPCM16の121 LSBを超え、元の波形との照合は拒否された。内部区間を1フレームずらすと差は小さくなったが、検証ツールは指定位置を動かさずに比較する。保存バンドルでの素材保持と、レンダーを繰り返したときの一致は個別に確認した。

<a id="compare-a-prepared-instrument-retained-pcm-and-a-second-prepared-instrument"></a>
#### 準備済み音源、代替PCM、別の準備済み音源を比較する

独立DAWが共通のフレーム時刻で隣り合う3区間をレンダーした。最初と最後は同じ音源状態を復元して個別に準備した2つのCLAPインスタンス、中央は照合済みのフリーズPCMを使う。各インスタンスは出力区間の前に必要な事前処理を行った。開始位置は最初の音源が3120、代替音声が6144、2つめの音源が9168。保存したプロジェクトに各出力区間を明示した。

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 host-render.wav --start-frame 3120 --end-frame 6144 \
  --placement-frame 3120 --repeat-count 3
```

検証ツールは各区間を所定の位置で個別に比較する。再読込前後のPCM24計9072フレームは、照合済みの区間を3回繰り返した結果と完全一致し、最初の区間の前は無音だった。中央区間の先頭1フレームを置き換えた対照は2周目の照合に失敗した。検証したのはDAW内のあらかじめ配置したオフラインの切り替え。実再生のコールバック中に準備の遅れを検出し、代替音声を自動で選択する動作は個別に検証する。

<a id="verify-readiness-based-routing-during-live-playback"></a>
#### 実再生で準備状態に応じた経路選択を検証する

Windows x64のDAWを48 kHz・1024フレームで動かし、テスト信号で2つ目のCLAP音源の準備状態を通知した。ルーターは3120で最初の音源を、6144で照合済みの代替PCMを選んだ。8000で準備通知を受けても代替PCMを保持し、9168で2つ目の音源に切り替えた。経路選択とミュート前の音声は個別に記録した。テスト信号はワーカーの準備完了を模擬している。このDAWでの実際のワーカー通知と期限は未検証。

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 live.f32le --start-frame 3120 --end-frame 6144 \
  --placement-frame 3120 --repeat-count 3 --max-absolute-error 0.0000002384185791015625
```

48 kHz、ステレオのチャンネルを交互に並べたリトルエンディアンFloat32を記録する。ヘッダーがないため、ホストはサンプルレートを別途記録する。比較では宣言範囲の外側の無音を確認し、区間ごとのフルスケール基準の最大絶対誤差を求める。代替PCMは完全一致した。音源の2区間はそれぞれ照合済みPCM24との最大絶対誤差が5.960464477539063e-8だった。従来の整数WAV比較はキャプチャのLSBを使い、既存の結果項目を維持する。

前後の音源区間には丸め誤差を許容し、代替PCMの区間だけ完全一致を求める場合は、以下の1始まりのオプションを使う。結果は不一致の区間番号とその開始フレームを返す。同じ指定を整数WAVの比較にも使える。

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 live.f32le --start-frame 3120 --end-frame 6144 \
  --placement-frame 3120 --repeat-count 3 --max-absolute-error 0.0000002384185791015625 \
  --require-exact-pass 2
```

次の実再生試験では、待機CLAP音源にソースの冒頭3120フレームを処理させたワーカーが、実際の準備完了を通知した。6144で代替PCMに切り替えた。周回途中で通知が届いても出力を維持し、9168で待機音源に切り替えた。144・1024フレームの両方で中央区間は完全一致し、音源区間の最大誤差は照合済みPCM24に対し5.960464477539063e-8だった。試験音源のコールバック最大時間はそれぞれ13.1・60.1マイクロ秒で、観測範囲ではタイムラインに欠落がなく、いずれのコールバックもブロック周期内に収まった。

対照ではワーカーが9168より後に通知した。この区間には使用可能な代替PCMを用意していないため、第3区間全体が無音になり、その区間だけが波形比較で拒否された。音声は出力をミュートする前に取得した。時間計測は試験音源のコールバックが対象。実機出力、ホスト全体の処理期限、別のライブホストは未検証。

次のコマンドでワーカーの試験を再検証できます。ワーカーの観測値は1個のJSONオブジェクトに、経路の観測値はフレーム整数と経路名を持つオブジェクトの配列に記録します。フレーム3120にライブ経路、6144と9000に保持音声、9168に準備済み経路を記録します。フレーム0から12191のミュート前ステレオFloat32収録を渡します。遅延対照では9168に無音を記録し、遅延対照オプションを指定します。検証はOSTFPで許可された音声、準備時刻、経路、PCMを照合し、入力ハッシュで照合したファイルを識別します。経路は記録地点、コールバックの計数はインストラメントが対象です。

```json
[
  {"frame": 3120, "route": "live"},
  {"frame": 6144, "route": "retained"},
  {"frame": 9000, "route": "retained"},
  {"frame": 9168, "route": "prepared"}
]
```

```sh
python examples/sdk/check-mpe-worker-handoff.py linear.ostfp frozen.ostfp worker.json routes.json live.f32le \
  --frozen-sha256 AUTHORIZED_FROZEN_SHA256
```

古いNote Offの対照試験には、オプションのCLAPターゲットをビルドし、2組のステレオ出力をルーティングできるホストを使います。第1出力が準備済みインストラメント、第2出力が準備完了マーカーです。先ほどの第1区間のライブ音声と第2区間の保持音声を使い、準備完了ならフレーム9168で待機側を選びます。同じホスト設定で通常の世代チェックと試験用の上書きを各1回収録します。各回の記録変数には新しいJSONファイルを指定します。検証では旧世代と現世代、経路の観測値、左右のPCMが最初に異なった位置を照合します。Windows x64の対照では両チャンネルとも採否を記録したフレーム9168から差が出ました。

```sh
cmake -S sdk/portable-dsp/examples/clap -B build/clap -DPORTABLE_DSP_CLAP_WORKER_HANDOFF_TEST=ON \
  -DCLAP_INCLUDE_DIR="PATH_TO_CLAP_HEADERS" -DPortableDSP_DIR="PATH_TO_PORTABLE_DSP_CONFIG"
cmake --build build/clap --config Release --target portable_dsp_worker_handoff_clap
```

```text
OSTF_WORKER_RECEIPT=worker.json
OSTF_WORKER_UNFILTERED_RELEASE=1
```

```sh
python examples/sdk/check-mpe-worker-handoff.py linear.ostfp frozen.ostfp worker.json routes.json live.f32le \
  --frozen-sha256 AUTHORIZED_FROZEN_SHA256 --unfiltered-control control.json control-routes.json control.f32le
```

インストラメントの外で採否を試験するには、以下の外部入力モードを有効にし、試験用インストラメントの前にホスト側のMIDI処理を置きます。そこで取得した世代1を、フレーム9168で現世代3と照合します。通常系では送信せず、対照では同じ位置にMIDI Note Offの3バイト129、69、0を送ります。各ホストプロジェクトに判定設定と経路を保存し、判定記録をプラグインの受信記録と別々に取得します。独立したWindows x64ホストでは、通常系は受信0件、対照は9168で1件でした。新規プロセスでプロジェクトを読み直すと、どちらも元のPCMとバイト一致しました。ここではホスト側の試験用MIDI処理と固定の試験スケジュールを検証します。

```text
OSTF_WORKER_EXTERNAL_RELEASE=1
```

```json
{"admissionFrame":9168,"blockStartFrame":8192,"sampleOffset":976,"queuedGeneration":1,"activeGeneration":3,"forwarded":false}
```

```sh
python examples/sdk/check-mpe-worker-handoff.py linear.ostfp frozen.ostfp worker.json routes.json live.f32le \
  --frozen-sha256 AUTHORIZED_FROZEN_SHA256 --unfiltered-control control.json control-routes.json control.f32le \
  --host-decisions decision.json control-decision.json
```

<a id="verify-a-muted-reconstruction-in-a-daw"></a>
#### DAWで無音の事前処理を検証する

同じイベント列をフレーム0から2回レンダーする。2回目は、入力イベントと音源処理を動かしたまま、対象フレームの直前まで音源から出た音だけを無音にする。対象フレーム自体は出力する。検証ツールは2回分の全イベント記録を比較し、2回目のWAVが対象フレーム前まで完全なデジタル無音であることと、その位置からのデコード済みPCMが一致することを確認する。以下はフレーム3120の例。2回目のレンダーで設定した対象フレームを指定する。

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan schedule.json continuous-trace.json \
  --ordered-schedule --without-stereo-pan --reference-instrument-wave continuous.wav \
  --after-reopen muted-trace.json muted.wav --muted-prefix-frames 3120
```

必須プリセットを使う場合は、下記のオプションでOSTFP、利用を確認した外部プリセット、両方のプロジェクトから取得した音源状態を指定する。Windows x64の独立DAW試験では、復元した単一CLAPインスタンスに、MIDIクリップをインポートせず全10件のパケットが届いた。フレーム3120、4096、4301のいずれも、対象位置前は無音で、それ以降は連続レンダーと完全一致した。無音化していない出力と、境界が1フレーム遅い出力は拒否した。この手順はフレーム0から開始するオフラインレンダーを使う。

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN IMPORTED_MIDI SAVED_TRACE --without-stereo-pan --reference-instrument-wave SAVED_WAV --after-reopen REOPENED_TRACE REOPENED_WAV --state-package REQUIRED_OSTFP --external-preset PRESET --host-states SAVED_STATE REOPENED_STATE
```

ネイティブノートモードでは、同じ音高のA4を重ね、片方だけにプレッシャーを指定したスコアを引き継ぎます。受信側は保存済みスコアからイベントを組み立て、紐付けられたゲインプリセットを復元してから再生します。二つの参照プロセスで48 kHzの2,080フレームのハッシュ値を比較します。それぞれで両チャンネルの一致と、消音と強弱が個別のノートIDに従うことを確認します。別のMIDIサイン波音源は、状態バイトが同じでもIDが違うため拒否します。この手順はスタンドアロンホストを使い、既存のパッケージ仕様とSDK契約を維持します。

収録記録には、ネイティブのノート計画、両プロセスのPCM、提供した外部プリセットが含まれます。JavaScriptの検証処理は、再読込したOSTFPから計画を再構成し、2つのPCMファイルをバイト単位で照合します。対象ノートを指定するアフタータッチを同一チャンネルのMIDI 1.0に変換する場合は、参照例の判定が変換を拒否し、そのtickで発音中の2音を示します。

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_native_clap
python examples/sdk/check-instrument-preset-transfer.py CLAP_HOST NATIVE_CLAP_MODULE artifacts/native-note-handoff --native-notes
node examples/sdk/check-instrument-preset-transfer.mjs artifacts/native-note-handoff --native-notes --require-native-pcm
```

<a id="resolve-a-midi-patch-in-the-receiving-host"></a>
### 受信側ホストでMIDIの音色を割り当てる

固定Visitの公開再生照会で、論理バス、チャンネル、Bank SelectのMSBとLSB、Program Changeを読み取ります。この例では、受信側でこの組をローカル音源の形式、ID、状態のダイジェストへ明示的に割り当てます。音声用バスのチャンネル3でBankの上位0・下位5とProgram 17が指定されると、受信側の試験音源の状態が選ばれます。

割り当てが1件に確定し、音源が利用でき、状態のバイト列が一致する場合だけ、別プロセスで音源を開いて試験音を確認します。割り当てがない場合や重複、音源の利用不可、状態の欠落・変更、スコア側の指定が解決できない場合は、試聴前に診断を返します。診断にはスコアメンバー、Track、Clip、イベント、Visit、Source Tickを含めます。スコアと受信側の状態アーカイブはバイト単位で保持します。

この割り当て表は、Visit入口の単一Program Changeを対象とした参照ホストの方針です。どのローカル状態が適用されたかを確認します。送信元との音響的な同等性、実MIDI送信、移植可能な割り当て表の形式は今後の対象です。OSTFPのネイティブ状態と別に宣言された外部プリセットには、それぞれ既存の束縛と照合の規則を適用します。

```sh
python examples/sdk/check-midi-entry.py artifacts/midi-entry
python examples/sdk/check-instrument-preset-transfer.py CLAP_HOST POLYPHONIC_CLAP_MODULE artifacts/instrument-transfer
python examples/sdk/check-midi-patch-map.py artifacts/midi-entry artifacts/instrument-transfer/matching.ostfp CLAP_HOST POLYPHONIC_CLAP_MODULE artifacts/patch-report.json
node examples/sdk/check-midi-patch-map.mjs artifacts/midi-entry artifacts/instrument-transfer/matching.ostfp artifacts/patch-report.json
```

[音色割り当ての試験ベクトル](../../../../examples/sdk/midi-patch-vectors.json) · [Pythonの音色割り当て試験](../../../../examples/sdk/check-midi-patch-map.py) · [JavaScriptの音色割り当て検証](../../../../examples/sdk/check-midi-patch-map.mjs)

<a name="instrument-preset-map-draft-v1"></a>

<a id="instrument-preset-map-draft"></a>
#### Instrument Preset Mapの草案

従来の参照例はプラグイン状態と外部音源素材にそれぞれローカルの割り当てを使っていました。草案1は任意の付随JSONとして共通の書式を定めます。Core、OSTFP、SDK 1.0の既存インターフェースに変更はありません。既存プロジェクトは現在の割り当てを利用でき、草案を試す場合はProgram Changeを選び、対応する受け側と束縛を指定します。 [草案のJSON Schema](../../../../spec/6.0/instrument-preset-map.draft-1.schema.json)

元データにはスコアの正確なバイト列、固定Visit、Visit開始位置にあるトラックとクリップ内のProgram Change一つを指定します。論理バス、チャンネル、Bank Selectの上位・下位値をスコアから解決します。Program Changeの欠落、曖昧さ、未解決の経路、不完全なBankは、受け側を準備する前に拒否します。

受け側はOSTFPの正確なSHA-256と、ホストが明示的に提供するレンダラーを指定します。bound-stateではProductionチャンネル、インストラメントのデバイス、状態素材を指定し、保存状態のダイジェストを照合します。external-bank-programではManifestの外部素材IDとダイジェスト、受け側のBankとProgramを指定します。ホストが認可したバイトを渡します。参照例が開くのは渡されたデータで、レンダラーは明示指定に従います。スコア、パッケージ、状態が変わったら割り当てを見直します。

```sh
python examples/sdk/check-instrument-preset-map.py SOURCE.ostfp RECEIVER.ostfp MAP.json --renderer KIND ID
python examples/sdk/check-instrument-preset-map.py SOURCE.ostfp RECEIVER.ostfp MAP.json --renderer KIND ID --asset AUTHORIZED_ASSET
python examples/sdk/test_instrument_preset_map.py
```

Windowsの参照検査では、同じVoice Bus、チャンネル3、Bank 0:5、Program 17から、ネイティブ状態または外部音源素材のBank 3、Program 42を準備できました。結果には解決した束縛と素材の同一性を記録します。素材内のプリセットの有無、状態の適用、出力音は受け側の処理で検証します。

インストール済みのPython SDKで試験素材を生成し、インストール済みのJavaScript SDKで検査結果を独立に照合します。両方の例で既存のパッケージ、Visit、素材のAPIを使います。

```sh
python examples/sdk/check-midi-entry.py MIDI_ENTRY
python examples/sdk/build-instrument-preset-map-fixture.py MIDI_ENTRY/explicit.ostfp PRESET
node examples/sdk/check-instrument-preset-map.mjs PRESET/source.ostfp PRESET/native.ostfp PRESET/native.map.json PRESET/native.receipt.json --kind clap --renderer org.ostf.portable-dsp.sine-poly-preview
node examples/sdk/check-instrument-preset-map.mjs PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.receipt.json --kind soundfont2 --renderer local-soundfont-receiver --asset PRESET/instrument.sf2
```

試聴前にPythonで検査結果を再計算し、照合済みのバイト列を選択したローカルの音源に渡します。Windows x64の参照ホストはゲイン0.5のCLAP状態を復元し、試験レンダーを照合しました。FluidSynth 2.6.3はBank 3とProgram 42で発音と消音を行い、既存のFloat32 PCMハッシュを再現しました。このオフライン試験には信頼できるローカルのホストとライブラリを使用します。

```sh
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/native.ostfp PRESET/native.map.json PRESET/native.receipt.json --clap CLAP_HOST SINE_CLAP_MODULE > PRESET/native.playback.json
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.receipt.json --fluidsynth FLUIDSYNTH_LIBRARY --asset PRESET/instrument.sf2 --pcm-output PRESET/external.channel-major.f32le > PRESET/external.playback.json
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.stale-receipt.json --fluidsynth FLUIDSYNTH_LIBRARY --asset PRESET/instrument.sf2 > PRESET/stale.playback.json
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.receipt.json --fluidsynth FLUIDSYNTH_LIBRARY > PRESET/missing.playback.json
```

外部音源の試聴でexternal.stale-receipt.jsonを指定するとSDK.STALE_ARTIFACT、--assetを省くとSDK.UNRESOLVED_RESOURCEになります。どちらも音源をロードする前に終了コード1を返します。DAWへの適用とプラグインへのリアルタイム配送は別途検証が必要です。

4種類の結果を保存したら証跡を検査できます。パッケージと検査結果を再生成し、収録PCMの長さ、ハッシュ、消音とチャンネル分離、2件の拒否を照合します。受入マトリクスに追加でき、別のPCでも再検査できます。証跡の確認にはプラグインやFluidSynthライブラリは不要です。

```sh
python examples/sdk/check-instrument-preset-map-evidence.py --evidence PRESET
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence PRESET
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Windows x64の別のDAW試験では、外部変換で照合済みのCLAP状態12バイトをテストプロジェクトに移しました。再読込でゲイン0.5を確認し、再保存後も状態はバイト一致しました。CLAPの探索先を空にすると音源は利用できず、再保存したプロジェクトには同じ状態が残りました。自動マップ取り込みは未検証です。

単一トラックに移した音源を使ってオフライン音声を確認します。MIDIノート69をベロシティ80で配置し、1000フレームで発音、4075フレームでNote Offを送ります。トラックとマスターのゲインを1とし、フェード、ディザ、ノーマライズを省いて、先頭から10240フレームを48 kHzのステレオPCM24で書き出します。再読込前後に収録し、プラグインゲイン1と音源なしの対照も収録します。

```sh
python examples/sdk/check-instrument-preset-map-audio.py PRESET/before.wav PRESET/after.wav PRESET/unity-render.wav PRESET/missing-render.wav
```

独立したホストから復元済みプリセットのWAVが2点だけ得られた場合は、次のコマンドで再読込を検証します。ステレオPCM24の10,240フレームすべてが再読込後に一致し、基準波形との差がPCM24の1量子以内であることを確認します。ユニティゲインとインストラメントが利用できない場合も確認するには、上の全体試験を使います。

```sh
python examples/sdk/check-instrument-preset-map-audio.py PRESET/before.wav PRESET/after.wav --reopened-only
```

検査は再読込前後のPCMを完全一致で照合し、波形とリリースを計算した正弦波と比較します。ゲイン比と音源なしでの無音も確認します。Windows x64の収録はPCM24の1刻み以内で基準と一致しました。4本のWAVを証跡フォルダーに置くと、受入マトリクスで再検証できます。単音のオフライン試験であり、リアルタイム配送は別途検証が必要です。

同じ照合済みの状態を使って、もう一方のホストでも同じ試験を行います。各ホストの再読込前後でPCMの完全一致を求め、ホスト間の対応する収録にはPCM24の1刻みまで差を許容します。Windows x64の両ホストで、音源が利用できない場合も含めて、再保存後に状態12バイトを保持できました。ゲイン0.5とゲイン1の書き出しは最大1刻みの差で、音源なしの収録は両方とも無音でした。

```sh
python examples/sdk/check-instrument-preset-map-audio.py PRESET/before.wav PRESET/after.wav PRESET/unity-render.wav PRESET/missing-render.wav --peer PEER/before.wav PEER/after.wav PEER/unity-render.wav PEER/missing-render.wav
```

受入マトリクスで再検証するには、最初の4本の名前を保持したまま、もう一方のホストのWAVをファイル名の先頭にpeer-を付けて証跡フォルダーにコピーします。比較は提出された音声を対象とします。各収録の由来を確認できるように、ホストのビルド、プラグインの識別子、検査済み状態のハッシュ、保存したネイティブプロジェクトを別途記録します。

<a id="use-retained-audio-if-the-mapped-instrument-is-unavailable"></a>
##### 割り当てた音源が利用できないときに代替音声を使う

2つのホストで検証した収録を用意し、既存のトラックフリーズ草案APIで試聴用の保存データを作ります。試聴用スコアでは観測したノートを48 kHzの1フレームが1 tickに対応する線形時間に配置します。照合済みの音源状態を持ち、試聴区間は10240フレームです。引き継ぎ記録には元のVisitと音色の束縛、試聴用パッケージ、WAVとPCMの識別値を記録します。元の音色マップ付きプロジェクトも保管します。

```sh
python examples/sdk/check-instrument-preset-map-fallback.py EVIDENCE HANDOFF
python examples/sdk/check-instrument-preset-map-fallback.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --receive retained.wav
```

レビュー時に記録した検査記録のハッシュをREVIEWED_SHA256に指定します。受け取り側の例は、現在のマップ、線形スコア、元の音源状態バイト、フリーズ草案を照合してからWAVを取り出します。ネイティブ音源を利用できる場合は--native-availableを指定すると、WAV出力先には書き込みません。音声素材の欠落・変更や音源状態の変更は拒否されます。明示的にフリーズを解除しても音源状態と音声素材は残ります。

Windows x64の受け取り試験では、CLAP音源がない独立DAWに検証済みのステレオWAVを先頭フレームで取り込みました。プロジェクトの保存・再読込前後のオフライン書き出しは、元のPCM24の10240フレームすべてと一致しました。代替音声の選択とWAVの取り出しは参照手順で行いました。DAW内での自動選択とリアルタイム切り替えは別途検証が必要です。

<a id="select-the-retained-audition-from-a-receiver-scan"></a>
###### 受信ホストのスキャン結果から代替試聴音を選ぶ

アダプターは、割り当てたレンダラー形式のスキャンが完了した時点で、その結果を受信処理へ渡せます。一覧にはレンダラーの安定IDを使います。一致するIDがあればネイティブ経路を選択してWAVの出力先には変更を加えません。一致するIDがなければ検証済みの代替WAVを選択し、元のアーカイブを保持します。異なる形式の一覧は拒否します。検出の一致で確認できるのは利用可否です。状態の読み込み、プロジェクトの復元、再生はホストが担当します。

```json
{
  "format": "OSTF-PresetFallbackRendererInventory-1",
  "rendererKind": "clap",
  "rendererIds": ["org.example.unrelated-instrument"]
}
```

```sh
python examples/sdk/check-instrument-preset-map-fallback.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --native-inventory INVENTORY.json --receive retained.wav
```

Windows x64のDAWで分離したCLAPスキャンを使い、両方の経路を試しました。対象IDがない場合は選択された代替音声を読み込み、新しいプロセスで保存済みのネイティブセッションを開き直しました。書き出したPCM24は、どちらも全10,240フレームで一致しました。対象IDがある場合は、既存のネイティブ試験セッションで確認済みの状態を復元し、代替音声との差はPCM24の最大1コードでした。選択はDAWの外でアダプターが行います。DAWでOSTFPを直接開く経路は別の試験対象です。

受け取り試験を再検証するには、DAWから書き出した2本をHANDOFFにimport-fallback.wavとreopen-fallback.wavの名前で保存します。JavaScriptの検査例は音色マップを独立に照合し、線形スコアからフリーズを再構成して、両方の書き出しをOSTFPに束縛されたPCMと比較します。受入マトリクスに検査済みファイルを保存すれば、DAWやプラグインなしで再検証できます。

```sh
node examples/sdk/check-instrument-preset-map-fallback.mjs --evidence EVIDENCE --handoff HANDOFF --receipt-sha256 REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence EVIDENCE --instrument-preset-map-fallback HANDOFF REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="replay-the-receiver-scan-with-the-adoption-matrix"></a>
###### 適合試験で受信側のスキャンを再検証

検出結果の収録を追加すると、観測した3件の選択を保存できます。代替音声の2件とネイティブ音声の1件を、下記のフェーズ名で保存してください。再読込後に受信ホストが公開した状態バイト列を取得します。ネイティブプロジェクトの中身は解釈せず、そのまま保存します。再検証ではファイルの識別情報、抽出した状態のハッシュ、検出一覧に基づく選択と両方の音声経路を確認します。元のDAWやプラグインのバイナリは不要です。

```text
DISCOVERY/
  report.json
  native-state.bin
  fallback-inventory.json, fallback.project, fallback.wav
  reopen-inventory.json,   reopen.project,   reopen.wav
  native-inventory.json,   native.project,   native.wav
```

レポートには、申告されたホストと以下の検証資料を記録します。任意のnativeAuditionフィールドをprimaryまたはpeerに設定すると、ネイティブ出力が完全一致すべき検証済みのホスト試聴音を指定できます。peerを使う既存の資料では省略できます。代替出力は各回ともOSTFPの保存済み素材と完全一致する必要があります。

```text
format = OSTF-PresetFallbackDiscoveryEvidence-1
host, sampleRateHz, frozenSha256, nativeStateSha256
nativeAudition (optional) = primary | peer
runs.{fallback,reopen,native}:
  selection = retained-audio | native-available
  nativeDiscovery: status = not-listed | listed
                   renderer: kind, id
                   inventorySha256
  nativeStateRestored, pcmSha256, frames, projectSha256
```

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence EVIDENCE --instrument-preset-map-fallback HANDOFF REVIEWED_SHA256 --instrument-preset-map-discovery DISCOVERY
python examples/sdk/check-sdk-adoption.py MATRIX --verify
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-inventory-fallback
```

Windows x64の別のDAWでも同じアダプターを試しました。分離したCLAPスキャンはEnumInstalledFXで安定IDを返しました。両DAWで、代替音声の読み込みと別プロセスでの再読込後の全10,240フレームのステレオPCM24が一致しました。ネイティブ出力はそれぞれのDAWで検証済みの試聴音と一致し、元の状態を復元しました。両DAWのネイティブPCMの差は最大1コードでした。 [REAPER ReaScript関数リファレンス](https://www.reaper.fm/sdk/reascript/reascripthelp.html#EnumInstalledFX)

<a id="open-the-frozen-audition-directly-from-ostfp"></a>
###### 凍結済みの試聴データをOSTFPから直接開く

SDKを使う受信処理には凍結済みOSTFP、レビュー済み受領情報、現時点の受信ホストの検出一覧を渡します。レビュー時に確定した受領情報のハッシュを指定してください。アーカイブの識別情報、凍結範囲、音源の紐付け、設定バイト列、保存済みWAVを検証します。メモリ内で一時的に凍結を解除して音源を調べるため、保存済みの入力は保持されます。出力を指定すると、音源がない場合は代替WAV、ある場合は正確なネイティブ状態を新しいファイル1つに書き出します。ネイティブ経路ではJSONに音高、ベロシティ、試聴のフレーム範囲も返します。

```sh
python examples/sdk/open-preset-fallback.py FROZEN.ostfp HANDOFF.json INVENTORY.json --receipt-sha256 REVIEWED_SHA256 --output ROUTE_BYTES
```

この受信サンプルは試験素材にある単音の試聴範囲を扱います。元のVisitとプリセットの対応はレビュー済みの受領情報に基づきます。元のスコアとプリセットからその対応を再検証する場合は、引き継ぎ全体の検証手順を使います。Windows x64のDAW試験では、検証した音源状態とノートから新規のネイティブセッションを作成しました。代替音声の初回・再読込とネイティブ出力は全10,240フレームのPCM24が一致しました。DAWへの入力は、アダプターが作ったDAW固有のプロジェクトです。

<a id="choose-a-route-for-each-frozen-track"></a>
###### 凍結したトラックごとに経路を選ぶ

レビュー済みの直線的なプロジェクトに凍結済みのスコアトラックが複数ある場合、受信側は保存済みの音源とレンダーを各トラックで検証します。レンダラー形式ごとに完了したスキャンを1つ渡します。IDが一致したトラックでは紐付け済みのネイティブ状態、一致しないトラックでは検証済みのレンダーを選びます。対応形式のスキャンがなければ引き継ぎを拒否します。任意の出力ZIPには元のスコア、経路の計画、各トラックの選択済みデータを入れます。元のOSTFPをプロジェクトの原本として保持します。

```text
format = OSTF-FrozenTrackReceiveReview-1
archiveSha256
tracks[]:
  channelId, renderId, endTick, inputSha256
  renderer: kind, id
  stateSha256, waveSha256
```

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --output routes.zip
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --retain-channel lead-channel --output retained-routes.zip
```

特定チャンネルで確認済みのWAVを再現する必要があるときは、明示的に保持レンダーを選択します。計画には音源の検出結果と、保存されたネイティブ状態の素材IDとハッシュが記録されます。これにより音源が見つかった環境でも確認済みの音声を使えます。元のOSTFPと編集可能な状態は後から開き直せます。レビュー、素材、フレーム範囲には同じ照合が適用されます。

受け手がトラックごとに保存音声を明示的に選ぶ場合、プラグインをスキャンせずにレビュー済みWAVを使えます。スキャンのない形式のトラックは、それぞれ retain-channel で指定します。未指定なら、チャンネルとレンダラーを示して処理を拒否します。計画では not-scanned と not-listed を区別します。include-original-ostfp を指定すると、受け渡しZIPに元の source.ostfp をバイト列のまま収録でき、元の設定と参照を承認済み音声と一緒に渡せます。素材の再配布が許可されている場合に原本を同梱してください。

```sh
python examples/sdk/open-frozen-tracks.py SONG.ostfp REVIEW.json --review-sha256 REVIEW_SHA256 --retain-channel lead-channel --retain-channel peer-channel --include-original-ostfp --output HANDOFF.zip
```

開発版のPythonとTypeScriptでは、凍結の検査・作成・再レンダー・解除に、許可済みの外部素材をManifestのIDで渡せます。指定したハッシュと照合し、外部バイト列は保存候補に埋め込みません。外部素材の宣言は保持します。凍結トラックの受信コマンドは external-asset でローカル素材を受け取り、検証済みのIDを報告します。必須素材がない場合やSHA-256が異なる場合は、出力を書き込む前に拒否します。

許可済みの外部バイト列を渡してOSTFPを開くと、検査結果の resolveExternalAsset（TypeScript）または resolve_external_asset（Python）で、Manifest IDに対応する検証済みのバイト列を取得できます。このバイト列はZIPメンバーとリソースのバインディングから分離して保持します。必須素材の欠落やSHA-256の不一致は、候補を作る前に拒否します。受信例は各素材のSHA-256とバイト数を表示するので、ホストは音源に読み込ませる前にレビュー済みのプリセットと照合できます。

SDKのエディション読み取り結果では外部素材取得メソッドを利用できます。TypeScriptの既存の検査インターフェースでは、利用者側が作成した外部素材取得メソッドのない実装も引き続き受け入れます。

ネイティブ音源を復元する場合は、 `--external-asset ID=FILE` でローカルのプリセットを渡し、 `--external-preset CHANNEL=ID`でレビュー済みチャンネルを指定します。受信側は宣言されたプリセットの用途と、レビュー済みの音源状態とのバイト一致を確認します。一致を確認したManifest IDは `verifiedExternalPresetId`に記録します。SHA-256が正しくても、別の音源状態、別のレンダラー、または代替音声で開くチャンネルへの適用は出力前に拒否します。

Windows x64の引き継ぎ例では、DAWが検証済みのプリセットをレビュー対象のCLAP音源に読み込ませ、DAWのプロジェクトとして保存します。別プロセスで開き直すと、音源から同じ状態のバイト列を読み戻せます。もう一方のトラックには代替WAVを使い、2回とも48 kHzのステレオPCM24がレビュー済みミックスとバイト単位で一致しました。

```sh
python examples/sdk/open-frozen-tracks.py SONG.ostfp REVIEW.json --review-sha256 REVIEW_SHA256 --retain-channel lead-channel --retain-channel peer-channel --external-asset preset=PRESET.bin --output HANDOFF.zip
```

検出済みのレンダラーが保存状態の復元を拒否した場合は、受け取り側が結果をハッシュで固定した復元記録として渡せます。記録は拒否をレビュー済みのアーカイブ、チャンネル、レンダラー、完了済みの検出結果、状態の正確なバイト列に結び付けます。一致する拒否記録があれば、そのチャンネルの確認済みWAVを選び、元の設定を保持したまま切替理由を記録します。別のプロジェクト、検出結果、設定を指す記録は拒否します。

```text
format = OSTF-FrozenTrackNativeRestore-1
status = state-refused
channelId, archiveSha256, reviewSha256, inventorySha256
renderer: kind, id
state: assetId, sha256, byteLength
```

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --native-restore-receipt RESTORE.json --native-restore-receipt-sha256 RESTORE_SHA256 --output retained-routes.zip
```

ホストが要求を受理しても、別途読み戻した設定が異なる場合は、 `state-readback-mismatch` と、観測した `readbackState` のハッシュとバイト数で報告できます。ネイティブ設定をバイト単位で正確に復元する必要があるときに使います。受け取り側は両方の設定の識別情報を保持し、確認済みのWAVを選択します。両者が同じハッシュなら、この結果としては受理しません。読み戻しが一致した場合も、実際の音声への適用は音声出力を照合して確認します。

読み戻した設定が一致するのに音声が異なる場合は、 `audition-mismatch` を記録し、対象トラックだけを書き出したネイティブWAVを渡します。プリフェーダーで採取し、開始フレームを0としてハッシュを記録します。受け取り側はレビューで確認したサンプルレートと長さのステレオPCM24を比較します。差がPCM24の1コードを超える場合に、確認済みWAVへ切り替えられます。計画には最初に許容差を超えたフレームとチャンネル、サンプルの最大差を記録します。

```text
status = audition-mismatch
readbackState: sha256, byteLength
audition: waveSha256, tap = preFader, startFrame = 0
```

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --native-restore-receipt RESTORE.json --native-restore-receipt-sha256 RESTORE_SHA256 --native-audition NATIVE.wav --output retained-routes.zip
```

複数のチャンネルで復元に失敗した場合は、ネイティブ復元の試行をチャンネルごとに指定します。各試行には個別にハッシュを確認したレシートを渡し、試聴音声が一致しなかった場合はそのWAVも渡します。受信側は経路ZIPを書き出す前に、各試行を対象チャンネル、レビュー済みアーカイブ、検出結果、保存状態と照合します。拒否されたチャンネルにはレビュー済みWAVを使い、ほかのチャンネルはそれぞれの選択を保持します。拒否が重複するか、別チャンネルの状態が渡された場合は書き出しを止め、該当する試行を示します。

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --native-restore-attempt LEAD.json LEAD_SHA256 --native-restore-attempt PEER.json PEER_SHA256 PEER_AUDITION.wav --output retained-routes.zip
```

2つのDAWを使った受入試験では、一方のトラックに試聴音声の不一致、もう一方に保存状態の復元拒否を適用します。試聴記録を2トラックのパッケージへ引き継ぐには、そのトラックの保存済みプリセット、レビュー済みWAV、ノート、時間軸が一致している必要があります。再実行ではそれらの入力、DAWの保存済みメディア参照、再読込前後のオフライン書き出しを照合します。REAPERとTransitの全10,240フレームがレビュー済みのステレオ合成と一致しました。

```sh
python examples/sdk/check-frozen-multi-preset-receive.py CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

マスター直結経路のライブ試験では、混合ケースで承認された2つのWAVから再生を始めます。REAPERはもう一方のWAVを再生し続け、指定の境界で保存状態を正しく復元できたときだけリードを切り替えます。保存済みプロジェクト、再生世代、準備完了の記録をレビュー済みのアーカイブと照合します。準備が遅い、準備されていない、世代が古い、または別経路に対する準備である場合はリードのWAVを維持します。保存済みセッションの再読込を含め、各ケースの3周期のマスター出力を照合します。

```sh
python examples/sdk/check-frozen-mixed-live.py OFFLINE_CAPTURE LIVE_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

Windows x64のTransit 0.7.6でも、同じレビュー済みの2トラックをヌル音声バックエンドで再生します。コールバックは48 kHz・512フレームです。参照アダプターは保存済みの音源状態と共通の準備レシートを検証し、無音区間で音源の切り替えを要求します。検証器は保存済みの経路を調べ、リードとマスターのコールバックを承認済みの2つのWAVと照合します。準備の遅延、未提示、旧世代、別経路の場合は、両方のWAVが完全に一致します。初回再生と準備済みセッションの再読込後は、ネイティブのリードが1フレーム早く鳴ります。実測した時差を比較に反映すると、最大差はPCM24の1コードで、もう一方のWAVの時刻も一致します。サンプル単位で一致する切り替えと実機出力の時刻は、この記録の検証範囲外です。

```sh
python examples/sdk/check-frozen-transit-mixed-live.py OFFLINE_CAPTURE TRANSIT_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

オプション `--note-origin` オプションの `--note-origin` を使うと、セレクターに入る前の音源入力を確認できます。スコアの発音と消音はフレーム25,576と28,651です。ホストが音源へイベントを渡したのは3ケースとも25,575と28,650でした。マスターが代替WAVを再生し続ける遅延の対照でも同じです。3ケースの音源出力は一致しました。時刻差はMIDI入力の時点ですでに生じています。

サンプル単位の時刻一致を求めるホストは、参照判定に expected_frames を指定できます。ネイティブ再生には、同じ経路・保存状態・世代に結び付いた時刻の証拠が、切り替え境界より前に必要です。不一致があれば最初に異なるイベントの期待値と観測値を返します。--strict-timing は音源状態が一致し、事前の時刻証明がないTransitの対照を再検証します。両方の代替WAVは完全一致し、source-timing-unavailable が返ります。参照例の既定動作は従来どおり準備確認を使います。

WindowsのWASAPI実デバイスでは128フレームのバッファーを要求し、実測では480フレームのコールバックが届きました。MIDIの発音と消音は同じく1フレーム早く、照合したステレオ36,864フレームでは両方の代替WAVが完全一致しました。計測点はホスト内のコールバックです。物理出力は今回の計測範囲外です。

44.1 kHzで再生するには、デバイス設定と保存済みプロジェクトの両方でレートを指定します。プラグインの記録で441フレームのコールバックを確認しました。保存されたクリップの開始位置を基準に、スコアの発音・消音までの相対時間を処理レートで換算すると、MIDIイベントの期待値はフレーム25,495と28,320になります。初回と再読込後の両方で、音源へのイベント到着はこの時刻と完全に一致しました。それより前の切り替え境界では時刻の証拠がまだ取得できなかったため、両方の代替WAVを維持しました。セレクターとマスターのPCMはそれぞれ再読込後にビット一致しました。この試験はホストのレート変換の再現性とイベントの時刻を確認します。

```sh
python examples/sdk/check-frozen-transit-mixed-live.py OFFLINE_CAPTURE TRANSIT_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --resampled-rate 44100 --device-label DEVICE_LABEL
```

44.1 kHzの参照アダプターは、事前試聴の実測値を使い、再生境界より前にネイティブ音源の利用を認められます。保存先に由来するタイトル以外のプロジェクト設定が事前試聴時と一致することを確認し、観測したイベントフレームを現在の経路に結び付けます。WindowsのWASAPI収録では441フレームのコールバックを使用しました。初回と別プロセスでの再読込後とも、境界後のセレクター出力は音源のコールバックと一致し、もう一方の音声経路はPCM24の1コード以内でした。3種類のコールバック音声は再読込前後でそれぞれビット一致しました。保存した証拠は参照アダプターが生成しており、計測範囲はホストのコールバックまでです。

```sh
python examples/sdk/check-frozen-transit-qualified-live.py OFFLINE_CAPTURE REHEARSAL_CAPTURE SWITCH_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --device-label DEVICE_LABEL
```

Windowsのプロセスループバック再検証では、条件を満たした切り替え前後の二つの有音区間を確認します。収録準備の通知を受けて再生し、44.1 kHzのホストのコールバックを、別々に収録した44.1 kHzと48 kHzのループバックと照合します。48 kHzでは線形レート変換した参照と比較し、波形差を報告します。受理した録音では、二つの区間のフレームオフセットが各録音内で一致しました。WASAPIが不連続を報告していなくても、二つの区間の間隔が変化した録音は拒否します。比較範囲はプロセスループバックで、相対フレーム位置を用います。

```sh
python examples/sdk/check-frozen-transit-qualified-loopback.py OFFLINE_CAPTURE REHEARSAL_CAPTURE CAPTURE_44100 --separate-48000 CAPTURE_48000 --suite-sha256 REVIEWED_SUITE_SHA256 --device-label DEVICE_LABEL
```

2つ目の参照アダプターでは、48 kHzのREAPERで同じ時刻条件を適用します。事前試聴と本番セッションでは、MIDIの発音がプロジェクトのフレーム25,576、消音が28,651に届きます。有効な時刻情報があると、初回再生でも別プロセスでの再読込後でもフレーム24,576でネイティブ音源を選択します。事前試聴の時刻証拠が1フレームずれた場合と、証拠がない場合には、両方の代替WAVを維持します。収録範囲は音源とホストのコールバックです。

```sh
python examples/sdk/check-frozen-reaper-qualified-live.py OFFLINE_CAPTURE REHEARSAL_CAPTURE SWITCH_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

REAPERのマスター測定用エフェクトは既定で出力を消音します。出力の受入試験では明示的に音声を通し、Windowsの出力デバイスを分離収録します。48 kHzの三つの再生区間とそれらの間の無音を通じて、デバイスの時計は連続しています。ガードを含む範囲は24,289ステレオフレームです。別に収録したプロセスループバックは、同じ範囲のホスト音声とビット単位で一致します。ホスト音声にWindowsの実測音量を適用すると、デバイス収録との最大絶対差は8.36×10⁻¹⁰です。この試験はデジタル出力を対象とします。

```sh
python examples/sdk/check-frozen-reaper-qualified-endpoint.py OFFLINE_CAPTURE REHEARSAL_CAPTURE ENDPOINT_CAPTURE --process-capture PROCESS_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

切り替えの一括再検証では元のZIPを4点受け取り、SDK 1.0.0で収録時の報告を再計算します。受入プロファイルに各アーカイブのSHA-256、圧縮時のサイズ、メンバー数を記載し、収録したホスト、アダプター、出力の測定範囲も明示します。検証器は範囲ごとの結果を個別に確認し、検証した環境を記録します。収録ZIPは一つずつ一時展開し、再検証が終わったら展開済みファイルを削除します。入力はローカルの試験記録で、収録時のマシン上のパスが含まれる場合があります。

```sh
python examples/sdk/replay-frozen-source-switch-acceptance.py REVIEW_ZIP REAPER_TIMING_ZIP REAPER_OUTPUT_ZIP TRANSIT_OUTPUT_ZIP
```

移設用の再検証パッケージには、同じ比較器と相対メディア参照に変換した4つの収録アーカイブを同梱します。移設前後のプロジェクトのハッシュを記録し、OSTFPとPCMのバイト列を保持し、保存済みプロジェクトが参照する位置にWAVを配置しています。外側のZIPを展開し、インストール済みのPython SDK 1.0.0と付属READMEで再検証できます。DAWの起動や元のリポジトリのチェックアウトを必要とせず、収録済みのWindowsでの結果を照合します。

採取フォルダーを移動した後も、保持レンダーを使う4つのケースをまとめて再検証できます。試験スイートは元のOSTFPとレビューをハッシュで固定し、各ケースには検出結果、選択計画、保存プロジェクトのハッシュ、取り込んだ素材、書き出したWAVを含めます。検証器は選択を再計算し、取り込んだ各PCM素材と再読込前後のWAVを確認済みのトラックと照合します。対象はユニティゲインのミックスです。DAWの保存ファイルはバイト列として照合します。

試験スイートには、特定ケースについて別のホストの採取記録も保持できます。そのホストの検出結果、復元の判断、保存プロジェクトを個別に確認します。ネイティブ復元の試験記録を含む場合は、拒否された試行と互換状態の対照を採取したWAVと照合します。両ホストで保持レンダーを使ったミックスの差は、PCM24の1コード以内である必要があります。

用途 `OSTF-FrozenRoutedRestoreCapture-1` は、ネイティブ設定の復元が拒否された後に固定のバス経路を保存するRPPの例に使います。承認済みのプリフェーダーWAV 2本を元のチャンネル経路に入力し、一方からはポストフェーダー、もう一方からはプリフェーダーでバスへ送ります。検証では保存されたセンドの位置とゲインを確認し、承認済みのWAVからPCM24のミックスを再計算して、両方の書き出しを1 PCM24コード以内で照合します。初回と再読込後の書き出しには同一のサンプルが必要です。この受入例では保存済みのステレオ経路をオフラインでレンダーします。

同じ経路の検証にTransitの記録も追加できます。この例では、ホストがプリセットの要求を受け付けて要求時のバイト列を返しましたが、保存し直した音源の状態と単独試聴の音は初期値のままでした。読取結果の記録は要求時と実測時の状態を元のOSTFPに紐付けます。検証は同じ試験条件で保存状態と試聴を確認し、両ホストの素材参照、バス、センドの設定を照合します。両ホストの書き出しは差が1 PCM24コード以内である必要があります。

ライブ処理のテスト用CLAPは、レビュー済みのプリフェーダーWAV 2本と、同じバスおよびセンドから求めた固定ゲインを使います。最初の周回はリードの保持音声を再生します。次の周回では古いリード音源の状態を拒否して、もう一方のトラックを再生し続けます。最後の周回では準備完了した音源を再生し、復元を保留する対照試験ではもう一方のトラックだけを再生し続けます。テスト用モジュールの出力を全サンプル比較し、各ホストで保存したセッションを開き直した後も同じ音声が出ることを確認します。

下のライブ記録手順に沿って、任意のテスト用モジュールをビルドして実行します。設定する環境変数は `OSTF_PRESET_AUDITION_INPUT` に `approved.bin` そして、 `OSTF_PRESET_AUDITION_ROUTED_PEER` に `peer.bin`。準備済みのもう一方のトラックのファイルのSHA-256を、各ホストのキャプチャ情報に追加する欄は `peerSha256`です。両ホストのキャプチャを同じレビュー済みの試験セットのハッシュで検証します。ライブの例ではテスト用CLAPの出力を測定し、オフライン試験では各DAWが保存したミキサーを個別に検査します。

```sh
python examples/sdk/check-frozen-routed-live.py EVIDENCE --suite-sha256 REVIEWED_SUITE_SHA256 --prepare INPUT_DIRECTORY
python examples/sdk/check-frozen-routed-live.py EVIDENCE --suite-sha256 REVIEWED_SUITE_SHA256 --verify PRIMARY PEER
```

レビュー済みのキャプチャを、他の開発者がオフラインで再検証するためにまとめます。キャプチャフォルダーに置くサブディレクトリは `evidence`, `reaper` そして、 `transit` です。ZIPには検証に使ったファイル、期待結果、リリース記録と照合した公開済みのPython wheelが入ります。ZIP内のREADMEに従い、空のPython環境で記録を再検証し、2本目のトラックを無音にした場合に拒否されることを確認できます。

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256
```

REAPERの例では、保持音声と復元した音源を別々のトラックに置き、同じリードチャンネルへ送ります。保存したアイテムに沿って、リードの保持音声、リードの無音区間、復元した音源の順に再生します。もう一方のトラックは全区間で再生します。REAPERは元のチャンネルゲインとプリ／ポストフェーダーのセンドを適用します。JSFXはステレオのマスターを記録し、計測点より後段を無音にします。この試験では保存した再生順を実測します。再生中に復元の準備完了に応じて切り替える経路は別途検証します。

互換のポリフォニック正弦波CLAPと付属のJSFXを使い、JSFXはEffectsフォルダーに置きます。REAPERは48 kHzの隔離プロファイルで実行します。収録先フォルダーを用意して、 `OSTF_FROZEN_RUN` にその絶対パスを設定します。Luaの例を新しい3つのプロセスで実行し、 `OSTF_FROZEN_PHASE` は順に `first`, `reopen` そして、 `withheld`を指定します。最後は音源を再生する区間を空けます。再検証では保存済みの経路とマスター出力の全サンプルをレビュー済みOSTFPに照らして確認します。

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --prepare
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

[REAPERの計測スクリプト](../../../../examples/sdk/frozen-track-live/reaper-capture.lua) · [マスター出力の計測用JSFX](../../../../examples/sdk/frozen-track-live/reaper-master-tap.jsfx)

任意の復元切替機能は再生中に音源の切替を判断します。ホストは保持WAVで再生を始め、承認済みのネイティブ状態を読み戻せた場合にだけ準備完了を通知します。次の予定境界までに通知が届けば、4入力のリードチャンネルが復元済み音源を選びます。遅延の対照試験では境界の後で同じ状態を読み込み、計測区間の終わりまで保持WAVを使います。もう一方のトラックと保存済みミキサー経路は全区間で継続します。

復元切替用JSFXをマスター計測用JSFXと同じ場所に置きます。同じ計測スクリプトを `OSTF_FROZEN_DYNAMIC=1` で実行し、 `late` を計測条件に加えます。検証では初期と完了時のプロジェクト状態、ゲートで観測した選択、マスター出力を比較します。復元が遅れた場合と復元を行わなかった場合で、音声が一致する必要があります。

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --dynamic
```

[4入力の復元切替用JSFX](../../../../examples/sdk/frozen-track-live/reaper-restore-gate.jsfx)

参照契約ではホストが再生経路を有効にするたびに新しい `routeId` を割り当てます。以前の処理が無効になったときは `generation` を進めます。準備完了の記録には、アーカイブとレビュー、チャンネル、レンダラー、承認済み状態とWAV、対象フレームとサンプルレートが紐付きます。読み戻した状態のハッシュと `readyFrame` を、プロジェクト上の切替位置である `boundaryFrame`と同じ時間軸で記録します。境界に達してからの通知は遅延扱いです。保持音声の記録も、検証済みのWAVを同じ条件に紐付けます。

参照APIは再生元とともに、チャンネルID、JSON Pointer、原因を含む機械可読な診断を返します。境界前に検証できたネイティブ状態を選び、使えなければ検証済みの保持WAVを選びます。どちらも使えないときはそのチャンネルを無音にします。オーディオコールバックは、制御側が紐付けを検証した後に割り当てたトークンを使えます。境界で選択を確定し、計測区間中は維持します。

```text
OSTF-FrozenRestoreBoundary-1
  archiveSha256, reviewSha256, channelId, rendererKind, rendererId
  stateSha256, waveSha256, routeId, generation, sampleRateHz, boundaryFrame
OSTF-FrozenNativeReady-1
  binding, readyFrame, readbackSha256
OSTF-FrozenRetainedSource-1
  binding, verifiedWaveSha256
```

Set `OSTF_FROZEN_TICKETS=1` を動的計測オプションと併用して、 `stale` そして、 `foreign` の試験を追加します。同じ承認済み状態を読み戻した後で、古い世代のトークンと別の再生経路のトークンを渡します。再検証では各選択が参照APIの判定と一致し、マスター出力が復元を行わなかった対照と一致することを確認します。

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --tickets
```

前方シークの例では、次のオーディオブロックが異なるプロジェクト上のフレームから始まったとき、リードの切替処理がトークンの世代を進めます。REAPERで再生中に実際にシークします。シーク前に発行したトークンでは音源に切り替わりません。2番目の計測では、ホストが同じ承認済みの状態を読み直し、次の境界までに新しい世代の準備完了を通知します。

Set `OSTF_FROZEN_SEEK=1` を動的計測とトークン計測のオプションに加え、 `seek-stale` そして、 `seek-current`を計測します。再検証では、切替処理とマスター計測が同じ範囲を飛び越したことを確認します。キャプチャーファイル内で飛び越した位置はゼロで埋めています。フレーム数とサンプルの照合を使って、実際に再生した音声と区別します。

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --seek
```

シークの記録フォルダーとレビュー済みレポートのハッシュを指定すると、検証済みのシーク記録を単独で再検証できるZIPに追加できます。パッケージ生成時に元の報告を検証したうえで、REAPERのローカル素材参照を書き換えます。ZIPには変更前と相対パス化後のプロジェクトのハッシュを記録します。ローカルの書き出し先を除き、相対パス化したコピーで同じマスター音声と切替結果を検証します。

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --daw-seek SEEK_CAPTURE REVIEWED_SEEK_REPORT_SHA256
```

JavaScriptを使うホストも、制御側で同じ準備完了の記録を評価できます。独立した選択処理で、再生元と診断の全項目をREAPERの計測記録と照合します。受信した記録の読み込みには `parseFrozenBoundaryJson` を使います。小数部や指数を含むカウンターは丸める前に拒否します。シークとトークンの実測記録の再検証にはNode.js 24を使用しました。

```sh
node examples/sdk/replay-frozen-boundary.mjs VERIFIED_RESULT.json
```

<a id="replay-a-retained-mix-across-a-seek-in-transit"></a>
#### Transitでシークした保持音声のミックスを再検証する

この例は、音源の設定を読み返した結果が期待値と一致しなかった受入ケースを使います。2つの保持WAV、それぞれのトラックゲイン、フェーダー前後のセンド、バスを引き継ぎます。下の最初のコマンドで検証済みの素材からTransit用のセッションを作成します。スキップする範囲の前、中、後に同じ2つのWAVを配置します。

```sh
python examples/sdk/check-frozen-transit-seek.py EVIDENCE SETUP_DIR --suite-sha256 REVIEWED_SUITE_SHA256 --prepare
python examples/sdk/check-frozen-transit-seek.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

Transitで `setup.transit` を48 kHzの物理デバイスを使わないモードで開き、リポジトリのCLAPゲインサンプルをマスターに挿してゲインを1倍にします。ホスト起動前に `OSTF_CLAP_NOTE_TRACE_DIR`, `OSTF_CLAP_CALLBACK_TIMING=1` そして、 `OSTF_CLAP_CALLBACK_PCM=1` を指定します。フレーム0から再生し、18432以降で再生中と報告されたら、32768に達する前に61440へ移動します。フレーム100800まで再生し、 `first.transit`を保存し、新しいホストインスタンスで開き直して同じ操作を行います。再読込後の保存名は `reopen.transit`です。2つの保存ファイルは、変更していない `Audio Files` フォルダーと同じ階層に置きます。各実行で測定用プラグインの `mix-*.json` そして、 `mix-*.f32` 内 `first/` あるいは `reopen/` とのこと `before-locate.json`, `after-locate.json` そして、 `before-stop.json` の応答を保存し、 `transport.status`, `locate.json` の応答を保存し、 `transport.locate`そして、 `device.json` に報告されたオーディオデバイス名を保存します。

Windows x64のTransit 0.7.6では、両方の実行でフレーム20480から61440に移動しました。シーク後の音も含め、再生中のすべてのステレオコールバックで期待した保持音声のミックスとの差がPCM24の最小刻み1以内でした。検証スクリプトはセンドの取り出し位置を変更した保存データを拒否しました。この結果は、物理デバイスを使わないオーディオエンジンで、ホストが管理するルーティングを通じて保持音声を前方シーク後も再生できることを示します。シーク後の音源の動的復元と物理出力は別の受入項目です。

<a id="select-a-preloaded-instrument-after-a-seek"></a>
#### シーク後に事前読み込み済みの音源を選択する

2つ目のTransit試験では、受信アダプターが2つのセッションを用意しました。どちらにも同じ2つの保持WAVと、第1のWAVと同じ経路を通るミュート済みの音源を配置しました。一方の音源は承認済みの状態で、もう一方は既定の状態で起動しました。シーク後、再生を続けたまま音源の状態を保存して読み戻しました。次のキューの前に、バイト単位で一致した場合だけ第1チャンネルを音源に切り替えました。第2チャンネルは両方ともWAVとミキサー経路を維持しました。

検証スクリプトは承認済み状態、保存した再生経路、状態の読み戻しを照合します。マスター出力は、2つのWAVとオシレーターから計算した参照値で検証します。この例では音源のノートが同じ位置のWAVより8フレーム後に発音します。120 BPM、48 kHzでクリップの開始を最も近いTickに丸めた結果と一致します。両試験で期待値との差はPCM24の最小刻み1以内でした。別の試験ではプリセット読み込みの応答に要求値が返りましたが、読み戻しでは以前の状態でした。ここで確認したのは後続のキュー前に読み込み済みの音源を選ぶ動作です。再生中のプリセット適用、発音中に1回の操作で切り替える動作、物理出力は個別の検証項目です。

```sh
python examples/sdk/check-frozen-transit-native-selection.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

Audio Filesと同じ階層に、状態読み戻し時と最終状態のセッションをそれぞれ保存します。各試験のフォルダーには、マスターのトレースとPCMの全体、および再生位置、承認済み状態と読み戻したバイト列、選択した再生元の記録を置きます。

<a id="switch-audible-sources-at-a-callback-boundary"></a>
#### 発音中の再生元を音声ブロックの境界で切り替える

オプションのCLAP音源選択サンプルは、2つのステレオ入力を受け取ります。主入力は承認済みの保持WAVの一部を繰り返し、副入力は事前読み込み済みの音源で長いノートを鳴らします。音源の状態が承認済みの値と一致した後に、受信アダプターが副入力への切替を要求します。ブロック内のフレーム0のイベントはそのブロック全体に適用し、ほかの位置のイベントは次のブロックに反映します。検証スクリプトは、選択段とマスターの出力をそれぞれ独立したWAVとオシレーターの参照値に照合します。比較範囲では、発音中の各ブロックに片方の入力だけが含まれます。

```sh
cmake -S sdk/portable-dsp/examples/clap -B BUILD -DPortableDSP_DIR=PORTABLE_DSP_CONFIG -DCLAP_INCLUDE_DIR=CLAP_HEADERS -DPORTABLE_DSP_CLAP_NOTE_TRACE=ON
cmake --build BUILD --target portable_dsp_source_selector_clap
python examples/sdk/check-frozen-transit-active-switch.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

Windows x64のTransit 0.7.6で、初回はフレーム52224、再読込後は77824で切り替わりました。どちらも切替ブロック内では両入力に音がありました。状態が一致しない場合は最初から最後まで保持WAVを使用しました。3回のマスター出力は参照値とPCM24の最小刻み1以内で一致しました。この試験では物理デバイスを使わず、即時切替を計測しました。クリック音を抑える切替、再生中のプリセット適用、実デバイス負荷時のリアルタイム動作には別途検証が必要です。

承認済みの切替レポートのハッシュを指定すると、Transitで計測した3ケースを受入ZIPに追加できます。ZIPには相対パスで素材を参照する保存プロジェクトと、実際の再生トレースが入ります。同梱のSDK wheelを使ってオフラインで再生元の判定を照合できます。2か所の計測出力を同じように改変しても、どちらの入力にも一致しないサンプルは拒否されます。

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --transit-switch SWITCH_CAPTURE REVIEWED_SWITCH_REPORT_SHA256
python -B examples/sdk/replay-frozen-acceptance.py EXTRACTED_BUNDLE
```

<a id="check-the-switch-on-a-windows-audio-device"></a>
#### Windowsのオーディオデバイスで切替を検証する

マスターと入力選択段のトレースを、イベント駆動のWASAPIプロセスループバックと一緒に記録します。DAWの保存や終了で記録が途中で切れないよう、観測時間を固定します。既定のエンドポイントも同時に観測する場合は、分離エンドポイント出力のオプションを追加します。検証スクリプトは切替前後の一意なステレオ波形を基準に、再生区間内のすべてのパケットを対応付けます。共有エンドポイントではプロセスループバックのクロックとは独立して、出力音量を反映したPCMの比較とデバイスフレーム位置の確認を行います。

```sh
portable_dsp_c_wasapi --capture-process PID CAPTURE/switch/process.f32le 48000 --packet-clock --event-wait --announce-ready --duration-ms 5500 --isolated-endpoint-output CAPTURE/switch/endpoint.f32le
python examples/sdk/check-frozen-transit-wasapi.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

観測開始の記録をready.json、終了時の観測結果をprocess.jsonとしてswitchフォルダーに保存します。MiniFuse 4を48 kHzで使用した2回のイベント駆動計測では、再生区間の55,232フレームすべてでプロセスループバックが一致しました。共有エンドポイントの出力は、測定した出力レベルを反映した参照値とFloat32の最大絶対誤差2.4 × 10⁻¹⁰以内で一致しました。デバイス位置の384フレームのずれは再生区間より前にありました。実デバイス使用時のコールバックは480フレームでした。この結果の対象は1つのデバイスと1つの実機ブロックサイズです。

<a id="audit-source-selection-inside-the-reference-callback"></a>
#### 参照コールバック内の音源切替を計測する

WASAPIプローブはCLAP対応を有効にしてビルドし、音源選択モジュールと同じMSVC Debug CRTを使います。参照ホストは2つのステレオ入力を使い、フレーム0の切替と、次のコールバックで発効するブロック途中のイベントを検証します。準備済みの音声を参照と全サンプル照合した後、無音のバッファを送出してハードウェアのスケジュールで連続処理します。ヒープフックはコールバックのスレッドで共有Debug CRTを観測します。WindowsのプロセスI/Oカウンターはコールバック前後の差分を見ます。計測区間外でモジュールの動作開始と同期読み込みを行い、両方の計測が検出できることを確認します。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py DEBUG_PROBE DEBUG_SELECTOR REPORT.json --fixture clap-stereo-source-selector --sample-rate 48000 --blocks 384 --observe-heap --observe-io --trace-windows --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py DEBUG_PROBE DEBUG_SELECTOR REPORT.json --verify
```

48 kHzのハードウェア出力を使い、クライアントレート44.1・48・96 kHzでそれぞれ384回計測しました。3条件で観測したブロックサイズは216～1,920フレームです。合計1,152回の計測区間で、校正済みのカウンターはメモリー確保・解放とプロセスI/Oの増分を一度も記録しませんでした。すべてのコールバックが各ブロックの時間内に完了しました。レンダー待機から戻った時点でパディングがゼロだった6回は、別のスケジューリング観測です。今回のDebug参照ホストの計測範囲には、カーネル待機、ほかのアロケーター、商用DAWの挙動は含まれません。

<a id="replay-a-second-daw-at-two-callback-sizes"></a>
#### 2つ目のDAWで2種類のブロックサイズの切替を検証する

Windows x64のREAPER 7.86で、同じCLAP選択モジュールに2つのステレオ入力を個別に送りました。前方シークの後、承認済みの音源状態を読み戻して一致を確認し、両入力の発音中に切り替えを要求しました。デバイス設定が128フレームのとき、実測の処理ブロックは144フレームでした。1,024フレームの設定では実測も1,024フレームでした。両方のマスター出力は参照値とPCM24の最小刻み1以内で一致し、切替は音声ブロックの境界で発生しました。

48 kHzのWASAPI出力を使うREAPERで、空のプロジェクトから切替計測を開始します。ゲイン、音源選択、ポリフォニックサイン波音源のCLAP試験モジュールをインストールします。トレースと選択モジュールの計測フォルダーを同じ場所に指定し、コールバックの時刻とPCMの記録を有効にします。そのフォルダーに承認済みのリードWAVとBase64の音源状態を置いてからスクリプトを実行します。2つの条件は1つの計測フォルダーの下の128と1024に個別に保存します。

```text
OSTF_SELECTOR_DIR=CAPTURE/128
OSTF_CLAP_NOTE_TRACE_DIR=CAPTURE/128
OSTF_CLAP_CALLBACK_TIMING=1
OSTF_CLAP_CALLBACK_PCM=1
CAPTURE/128/lead.wav
CAPTURE/128/native-state.b64
examples/sdk/frozen-track-live/reaper-source-selector.lua
```

```sh
python examples/sdk/check-frozen-reaper-clap-switch.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

検証スクリプトは、保存したルーティングと音源状態、デバイスの設定値と実測ブロックサイズ、マスター出力と音源選択モジュールの出力を照合します。この試験で確認したのは、2種類のブロックサイズでの音声とコールバックの時刻です。現在のWindowsプロファイル権限では、カーネル待機とファイルI/Oを記録する独立トレースは取得できませんでした。

承認済みレポートのハッシュを指定して、REAPERの2回の計測をZIPに含めます。元の記録を照合し、WAV参照を相対パスに変換して、変換前後のハッシュを記録します。展開先から同じ再生元の切替を再検証でき、2つの入力を1組のチャンネルにまとめてしまったプロジェクトは拒否されます。REAPERとTransitの切替記録は同じZIPに同梱できます。

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --reaper-switch REAPER_CAPTURE REVIEWED_REAPER_REPORT_SHA256
```

<a id="check-the-same-source-selection-through-vst3"></a>
#### 同じ音源切替をVST3で検証する

CLAP試験モジュールと同じブロック単位の規則を使う、オプションのVST3音源選択モジュールをビルドします。独立参照ホストがステレオの主入力と副入力を供給し、実機なしで44.1・48 kHz、13・257フレームのコールバックを試験します。オフラインとリアルタイムの両処理モードでステレオ出力全体を照合し、フレーム0の指示は直ちに反映され、ブロック途中の指示は次のブロックに反映されることと、保存した選択状態の復元を確認します。範囲外のオフセット、選択したバスの欠落、未対応の選択状態を受けた場合は、それまでの選択を維持します。

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B BUILD -DVST3_SDK_ROOT=VST3_SDK -DPortableDSP_DIR=PORTABLE_DSP_CONFIG -DPORTABLE_DSP_VST3_SOURCE_SELECTOR=ON
cmake --build BUILD
ctest --test-dir BUILD -R portable_dsp_vst3_source_selector_host --output-on-failure
portable_dsp_vst3_note_example portable_dsp_vst3_source_selector.vst3 --observe-source-selector
```

任意の計測コマンドを使う場合は、モジュールと参照ホストを同じMSVC Debug CRTでビルドします。独立ホストはコールバックのスレッドでメモリー確保と解放を、コールバック前後でWindowsのプロセスI/Oを調べます。検出できることは計測区間外の対照操作で確認します。

Windows x64のTransit 0.7.6でホストのスキャナーがVST3試験モジュールを検出し、隔離プロファイルからクラスIDで読み込みました。保持WAVはステレオ主入力に、音源は直接出力を切ったうえでステレオ副入力に送ります。48 kHzの無音デバイスで、CLAPと同じくフレーム24,576へシークし、切替要求の前に音源の状態を確認しました。各コールバックのマスター出力は、片方の音源全体とPCM24の最小刻み1以内で一致しました。音源の状態が変わっていた場合はWAVの再生を維持しました。別プロセスで切替後の保存プロジェクトを開くと、切替要求なしで最初に音が出るブロックから保存済みの音源選択が反映されました。

同じハッシュで固定した入力一式で4ケースを再検証します。マスターのコールバック記録と操作の観測値は次のフォルダーに置きます。 `switch/`, `retained/`, `reopened/` そして、 `restored/`。対応する `PHASE-readback.transit` そして、 `PHASE-saved.transit` プロジェクトファイルは記録フォルダーの直下に置きます。VST3の検証ではホストが保存したコンポーネントとコントローラー両方の状態を調べ、マスター出力を2つの独立した参照音源と比較します。

```sh
python examples/sdk/check-frozen-transit-active-switch.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --selector-format vst3
```

MiniFuse 4を使った48 kHzのWASAPI試験では、実測480フレームのコールバックで処理しました。切替を含む55,232フレームのプロセスループバックはマスターと完全に一致しました。測定した出力レベル適用後のエンドポイントの最大絶対誤差は2.4 × 10⁻¹⁰でした。デバイス位置のずれは比較区間より前でした。再検証には同じ入力一式と、プロセスおよびエンドポイントのパケット記録を含む実機キャプチャーを使います。

```sh
python examples/sdk/check-frozen-transit-wasapi.py EVIDENCE HARDWARE_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --selector-format vst3
```

Windows x64の隔離プロファイルでREAPER 7.86が同じVST3モジュールを検出しました。48 kHzでの実測コールバックは144フレームと1,024フレームでした。両方で切替時と再読込後のマスター出力が参照音源とPCM24の最小刻み1以内で一致しました。別プロセスで開いた各プロジェクトは最初の発音ブロックから保存した音源を使いました。再検証は保存されたVST3クラスと両方の状態を確認します。プラグイン内の処理時間は別の参照ホストで測定します。

```sh
python examples/sdk/check-frozen-reaper-clap-switch.py EVIDENCE REAPER_VST3_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --selector-format vst3
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --reaper-vst3-switch REAPER_VST3_CAPTURE REVIEWED_REAPER_VST3_REPORT_SHA256
```

このZIPオプションはマスターの記録と保存プロジェクトを収録し、素材のパスを相対化して、同梱のSDK wheelで両ブロックサイズの記録を再検証します。ステレオ入力の混線とVST3コントローラーの状態破損を検出して拒否します。REAPERの記録と再検証の既定はCLAPです。

```sh
python examples/sdk/check-frozen-restore-routes.py EVIDENCE --suite-sha256 REVIEWED_SUITE_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --frozen-restore-routes-evidence EVIDENCE REVIEWED_SUITE_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

この参照実装は、凍結されたスコアトラックに紐付け済みの音源が1つある場合を扱います。再生を組み立てる際に、ホストはスコアと報告されたTick区間を使います。設定、ルーティングと未変更の素材は元のプロジェクトに保持します。任意の外部プリセットが欠落している場合は、Manifest内の位置を報告します。必須の外部素材が欠落している場合は、既存出力を置き換えずに処理を拒否します。

2トラックの試験では、第1トラックにネイティブ音源、第2トラックに代替PCMを選択しました。受信DAWは選択済みのデータとスコアからアレンジを構成しました。初回と再読込後のステレオPCM24ミックスは、検証済みの2素材の合計に全10,240フレームで一致しました。

DAWを起動せずに再検証できます。資料フォルダーには元のOSTFP、レビュー、検出一覧、選択結果のZIP、2件のDAWプロジェクトとミックス、音源単体の書き出し、代替WAV、ホストの観測記録を収めます。検証器は選択を再計算し、保存済みCLAP状態とユニティゲインの2経路を確認して、REAPERの両ミックスを素材のPCMの正確な合計と照合します。

同じレビュー済みOSTFPを使った2つ目のDAWの試験資料として、Transitの記録を追加できます。各アダプターは自分のDAWのプラグイン検出一覧を使い、ネイティブプロジェクトを保存します。検証器は選択した素材、ノート位置、保存済みCLAP状態、出力経路、DAWが取り込んだFloat32音声を照合します。各ホスト内の初回と再読込後のPCMは完全一致します。Windows x64のREAPERとTransitでは48 kHzの全10,240フレームがPCM24の最小刻みで1以内の差でした。対象は2トラックのユニティゲインミックスとオフライン書き出しです。

同じ報告に2つ目のDAWを含める場合は、資料フォルダーに次のファイルを追加します。

| File | Contents |
| --- | --- |
| `transit-inventory.json`, `transit-plan.json`, `transit-report.json` | 受信側のスキャン、選択結果、保存・書き出しの観測記録 |
| `transit-mixed.transit`, `transit-reopen.transit` | 初回保存と再読込後のネイティブプロジェクト |
| `transit-mixed.wav`, `transit-reopen.wav` | ステレオPCM24のミックス書き出し |
| `transit-native-stem.wav`, `transit-media.wav` | 音源単体の書き出しと、DAWが取り込んだ代替WAVのFloat32コピー |

バスまたは等倍以外のゲインがある場合は `OSTF-FrozenTrackReceivePlan-2`を出力します。 `mixer.channels` にはProduction SessionのチャンネルID、 `gainDb` そして、 `outputChannelId`を記録します。ネイティブ音源と代替WAVはどちらもチャンネルのフェーダー手前に入ります。受信アダプターは入力にチャンネルとバスのゲインを適用します。この参照実装は、凍結済みのスコアトラックをステレオの固定ゲインで扱い、マスターの手前にバスを最大1つ置けます。対応外の経路ではZIPの書き出し前に診断を返します。全経路がマスターへ直接つながり、ゲインがすべて等倍なら従来の計画形式を使います。

```mermaid
flowchart LR
  lead["lead-channel · CLAP"] --> bus["submix · ×0.5"]
  bus --> master["master · ×1"]
  peer["peer-channel · WAV · ×0.25"] --> master
```

ゲインを保存した試験資料では、等倍の試験と同じフェーダー手前の音声を使います。REAPERとTransitはバス経路とゲインを保存し、再読込後も維持しました。各DAW内でPCMは完全に一致し、DAW間の差も全10,240フレームでPCM24の最小刻み1以内でした。再検証は前述のファイル名を使い、経路とゲインを計画と照合します。

受信計画の形式は `OSTF-FrozenTrackReceivePlan-3` です。トラックに固定センドがある場合に使います。凍結したトラックはメイン出力を保ったまま、保存済みのバスへ信号を送れます。センドにはID、バスID、ゲイン、取り出し位置、有効状態を記録します。プリフェーダーではチャンネル入力にセンドゲインを適用します。ポストフェーダーではチャンネルフェーダーも反映します。バスは各入力を合計してからバスゲインを適用します。無効なセンドは設定を保持し、音声を送りません。

```mermaid
flowchart LR
  peer["peer-channel · WAV"] --> pf["pre-fader send · ×0.5"] --> bus["submix · ×0.5"]
  peer --> pvol["peer fader · ×0.25"] --> master["master · ×1"]
  lead["lead-channel · CLAP"] --> lvol["lead fader · ×0.5"] --> master
  lvol --> post["post-fader send · ×0.25"] --> bus
  bus --> master
```

センドの試験と、フェーダーを下げた対照は、同一の音声素材とセンドゲインを使います。両チャンネルのフェーダーを動かすと、それぞれの直接出力とポストフェーダーのセンドが変わります。プリフェーダーのセンドは同じレベルを保ちます。再検証では両ホストに保存された取り出し位置、宛先、ゲインと書き出しミックスを照合します。このサンプルはステレオバス1つに対し、各トラックから1つずつセンドを割り当てます。

```sh
python examples/sdk/check-frozen-track-replay.py EVIDENCE --review-sha256 REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --frozen-track-receive-evidence EVIDENCE REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="check-the-same-fallback-in-the-reference-audio-callback"></a>
##### 同じ代替音声を参照オーディオコールバックで検証する

CLAPの参照ホストとポリフォニック正弦波モジュールをビルドします。Pythonの実行例は引き継ぎを照合し、処理開始前に確認済みの状態とPCMをホストへ渡します。ホストは境界でその周期の再生元を選びます。ネイティブの準備結果の公開が遅れた場合、照合済みPCMを次の境界まで使用します。両候補が古い場合は無音を出力し、次の境界で有効な準備結果があればネイティブ音源を選びます。

```sh
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF CLAP_HOST SINE_POLY_CLAP --receipt-sha256 REVIEWED_SHA256
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF CLAP_HOST SINE_POLY_CLAP --receipt-sha256 REVIEWED_SHA256 --observe
```

Windows x64の参照ホストでは、48 kHzの257フレームと509フレームのブロックで、4箇所の周期境界でブロックを分割しました。代替PCMは完全一致し、古い周期は無音、復帰したネイティブ波形はPCM24の1刻み以内でした。共有Debug CRTの測定では、185回のコールバック中にヒープ割り当て、解放、プロセスI/Oは観測されませんでした。これは模擬スケジュールによる参照ホストのコールバック試験です。実機の処理期限と独立DAWでのライブ切り替えには別の測定が必要です。

<a id="capture-the-same-transition-in-a-daw"></a>
##### 同じ切り替えをDAWで収録する

PORTABLE_DSP_CLAP_WORKER_HANDOFF_TESTを有効にし、任意のportable_dsp_preset_handoff_clapターゲットをビルドします。DAWの外で照合済み入力を作り、そのパスをOSTF_PRESET_AUDITION_INPUTに設定します。OSTF_PRESET_AUDITION_REPORTとOSTF_PRESET_AUDITION_PCMには新規の出力先を設定します。試験モジュールは起動時に入力を読み、停止後にステレオFloat32 PCMと経路レポートを書き出します。48 kHzのステレオトラックにOSTF Test Preset Handoffを挿入し、トラックの先読み処理を無効にして、0から30719フレームまで連続再生します。収録中に音が出ないよう、試験モジュールの後段でミュートします。

```sh
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --prepare INPUT.bin
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --capture CALLBACK.json CALLBACK.f32le
```

検査は代替周期の完全一致、古い周期の無音、ネイティブ音源が復帰した周期を確認します。復帰を保留する対照では、ホスト環境にOSTF_PRESET_AUDITION_WITHHOLD_NATIVEを設定し、検査コマンドに--withhold-nativeを渡します。この場合は最後の周期も無音である必要があります。

Windows x64のREAPER 7.86では、48 kHzのWASAPIで214回のコールバックがあり、報告されたブロックサイズは144フレームでした。2箇所の周期境界はコールバックの途中にありました。保存済みプロジェクトを別プロセスで開き直しても収録は完全一致しました。復帰後の波形は確認済み音声とPCM24の1刻み以内で一致し、復帰を保留した対照は最後まで無音でした。測定対象は試験モジュールの出力とコールバック時間です。一般のDAWルーティング、物理出力、DAW標準のOSTFP代替音声対応は別途検証が必要です。

同じ試験モジュールのバイナリとレビュー済み入力を使い、別のDAWでライブ収録を繰り返します。各ホストのrestore、fresh、withheldフォルダーにcallback.jsonとcallback.f32leを保存します。ホストのフォルダーには、名前と版、OS、アーキテクチャ、オーディオドライバー、ホスト、モジュール、準備済み入力のSHA-256を記録したhost.jsonを置きます。Transit 0.7.6のNull Audioライブエンジンは48 kHzで60回コールバックを実行しました。3件とも対応するREAPERの収録とバイト一致しました。

```json
{
  "host": "Host name",
  "version": "Host version",
  "os": "Host operating system",
  "architecture": "x64",
  "audioDriver": "Observed audio driver and sample rate",
  "hostSha256": "64 lowercase hexadecimal characters",
  "moduleSha256": "64 lowercase hexadecimal characters",
  "inputSha256": "64 lowercase hexadecimal characters"
}
```

```sh
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --suite PRIMARY PEER
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence EVIDENCE --instrument-preset-map-fallback HANDOFF REVIEWED_SHA256 --instrument-preset-map-live PRIMARY PEER
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

マトリクスは保存した検査記録と6件すべての収録を再検証します。各DAWで再読込前後のFloat32の完全一致を求め、DAW間はPCM24の1刻みまで差を許容します。ホストの識別情報は測定時の記録を使います。保存済みの証跡を検証するため、DAWの起動は不要です。

<a id="query-instrument-evidence-by-operation"></a>
##### 音源の検証結果を操作別に照会する

照会コマンドは保存済みの受入マトリクスを再検証し、測定した操作ごとのJSONを返します。結果にはSDK版、環境、検証範囲と証跡ファイルの識別値が含まれます。アプリで提供する操作を選ぶときに検証範囲を確認してください。メッセージの準備、ネイティブファイルの書き出し、ライブ配送はそれぞれ別の操作です。

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation midi2-independent-ump-delivery
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation clap-bend-saved-readback
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation clap-bend-addressed-playback
```

Windows x64の複合マトリクスでは、MIDI 1.0の演奏開始時メッセージの準備、ノートを指定したMPE配送、試験モジュールでのライブ代替再生を確認しました。MIDI 2.0のファイルは再読込後も安定していましたが、入力から変換する際に一部の情報が失われました。CLAP参照ホストではUMPが届きました。独立ホストでは試験した経路でUMPが届かず、照会結果はobserved-unavailableとし、ポートとイベントの診断を返します。DAW標準のOSTFP代替音声選択と物理出力は未検証です。

ベンドに関する3つの実測結果を個別に返します。DAWで編集したMIDI 1.0のチャンネル別ベンドは、検証したCLAP経路で再読込後も再現されました。もう一方のホストは取り込んだノートとベンドをファイルに保持しましたが、ネイティブノート経路ではノートの長さが変わり、Tuningが届きませんでした。再生の照会では、期待するNote Offのフレーム、実際に届いたフレーム、採取した経路の診断を返します。対応する採取記録がないマトリクスでは未検証と表示します。

<a id="compare-a-profile-offer-with-its-observed-operation"></a>
##### プロファイルのオファーと実測した操作を照合する

Implementation Profile 1.0の文書、オファーID、照合する操作を指定します。照会はSDKのオファー事前検査で申告を確認し、受入マトリクスを再検証して観測結果を取得します。例のプロファイルは範囲を限定したローカル機能を申告します。汎用SDK検査ではこれらの機能IDの意味は確認されず、照会で対応する申告と参照先を確認できます。 [プロファイルの例](../../../../examples/sdk/instrument-adoption-profile.example.json)

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation midi2-independent-ump-delivery --profile examples/sdk/instrument-adoption-profile.example.json --offer ump-offer
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation clap-bend-addressed-playback --profile examples/sdk/instrument-adoption-profile.example.json --offer addressed-bend-offer
```

申告に観測結果を関連付けるには、対応するclaimのevidenceにexternal-reportを追加します。recordIdには正確な操作IDを指定し、再検証済み証跡のsha256とbyteLengthを転記し、mediaTypeにはapplication/jsonを指定します。照会は操作IDと証跡の両方を確認します。同じレポートでも別の操作は関連付けず、古いハッシュはSDK.STALE_ARTIFACTを返します。関連付けた結果は、独立DAWのUMP試験のような未配送と、2つのホストで試したCLAP代替音声のような検証済み結果の両方を示せます。

展開したDAWproject受入ZIPにも同じ音源証跡照会を使えます。インベントリの検証と採取データの再照合後、5つの操作を返します。確認できたCLAPゲートとPCM、欠けていたネイティブノートID、VST3の発音位置の差、観測されなかったVST3オフラインモードを個別に報告します。証跡は拒否結果の裏付けにも使えます。Implementation Profileの引用は、操作IDとハッシュの両方が一致した証跡に結び付きます。

```sh
python examples/sdk/check-instrument-adoption.py EXTRACTED_BUNDLE --dawproject-acceptance-bundle --operation dawproject-vst3-offline-mode
```

<a id="map-the-same-program-to-an-external-instrument-preset"></a>
#### 同じProgramを外部音源のプリセットに対応付ける

受け側は、元のBankとProgramを自分の音源で使う別の番号に対応付けられます。参照JSONにVisit、元のバスとチャンネル、2つのBank Select値、Program Changeを記録します。受け側はレンダラーID、Manifestの素材IDとハッシュ、開くBankとプリセット番号を記録します。ホストは許可済みのバイト列を提供し、再生前に宛先を検査します。このマップは単一Visit向けの参照例です。公開済みのOSTF・OSTFPスキーマの範囲外です。

| 保存した選択 | 受け側の音源 | 束縛した状態または素材 |
| --- | --- | --- |
| ボイスバス、チャンネル3、Bank 0:5、Program 17 | CLAPの参照音源 | パッケージに束縛した状態のバイト列 |
| ボイスバス、チャンネル3、Bank 0:5、Program 17 | SoundFontのBank 3・プリセット42 | SHA-256を記録した必須外部素材 |

SoundFontの例では、対応付けた音色を再生し、元のBankとProgramを直接指定した場合の拒否も確認します。マップが欠けていればスコアのイベントを伴う診断、素材が欠けているか一致しなければManifestの診断を返します。TypeScript側では同じプロジェクトを開き直し、Visit、マップ、取得したPCMの識別値を照合します。各受け側の挙動を個別に記録します。音響的な同一性は検証範囲に含まれません。

```sh
python examples/sdk/check-soundfont-patch-handoff.py MIDI_ENTRY/explicit.ostfp FLUIDSYNTH_LIBRARY OUTPUT
node examples/sdk/check-soundfont-patch-handoff.mjs OUTPUT
```

保存した参照ホストのデータを別プロセスで開き、音色選択と再生を確認します。初回の記録とアーカイブ、対応表、音源バンク、受け側ライブラリーのハッシュを照合し、Visitを解決し直してFloat32 PCMを比較します。入力に差し替えや欠落があれば試聴前に拒否し、指定した出力先は変更しません。比較に使う元の報告を保存済みの入力と一緒に保管してください。

独立したDAWでネイティブプロジェクトへの保存を確認するには、レポートに従って保存済みのBankとProgramを対応付け、ハッシュを照合した音色バンクを読み込み、試験用のA4を追加します。DAWでプロジェクトを保存し、別プロセスで開き直します。ネイティブプロジェクトと素材のハッシュを記録し、再読込の前後で復号したPCMを比較します。元の番号をそのまま使った対照も書き出し、素材の移動は別に試します。ホストが素材をコピーしたか、相対参照を使ったか、明示的な再リンクが必要だったかを記録します。この受入試験ではDAW独自のプロジェクトにおける音色の再現を確認します。OSTFPの直接取込、Undo、リアルタイム動作は個別に検証します。

```sh
python examples/sdk/check-soundfont-patch-handoff.py SAVED FLUIDSYNTH_LIBRARY REOPENED --replay-saved
node examples/sdk/check-soundfont-patch-handoff.mjs SAVED REOPENED
python examples/sdk/check-sdk-adoption.py MATRIX --soundfont-library FLUIDSYNTH_LIBRARY
```

<a id="export-the-checked-retained-wav"></a>
### 検証済みの代替WAVを書き出す

試聴コマンドに、信頼できる引き継ぎ報告書、ソースチャンネル、Tick範囲を渡します。事前判定後に、保存済みの経路、期待するすべての依存関係、PCMを確認します。成功時は保存済みWAVをバイト単位でそのまま書き出し、WAVとPCMのハッシュを返します。

入力、グラフ、設定、要求範囲が変わると書き出しを拒否します。読み取れないアーカイブには構造化診断を返します。出力先がすでに存在する場合はそのまま保持します。同じ出力先を複数の処理が同時に指定した場合、完全なファイルを1件だけ公開できます。

書き出しと受入試験には、OSTFPの事前判定APIを含むSDK開発版を使います。

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/handoff.ostfp artifacts/handoff/report.json artifacts/retained.wav --channel source --start-tick 0 --duration-ticks 960
python examples/sdk/test_ostfp_handoff_preview.py
```

引き継ぎレポートの正確なSHA-256を信頼できる経路で受け取った場合は、任意のSHA-256引数で照合できます。不一致ならプロジェクトを読む前に書き出しを拒否し、WAVを作成しません。空白だけの変更でもハッシュは変わります。

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/handoff.ostfp artifacts/handoff/report.json artifacts/retained.wav --channel source --start-tick 0 --duration-ticks 960 --receipt-sha256 EXPECTED_RECEIPT_SHA256
```

2つの代替WAVコマンドでは、利用者が選んだファイルごとに external-asset オプションを指定できます。出力作成前にManifestの素材ID、合計サイズ、素材の同一性を照合します。素材の照合結果と文書の未解決の束縛は個別に報告します。任意音声の例では、ファイル2件を渡した場合も確認済み範囲のWAVはバイト単位で一致します。

```sh
python examples/sdk/ostfp_handoff_preview.py PROJECT RECEIPT OUTPUT --channel source --start-tick START --duration-ticks DURATION --external-asset optional-audio AUDIO_FILE --external-asset optional-preset PRESET_FILE --check-portable-render
```

導入試験の再検証では、単体書き出しと誤ったファイルの拒否結果をTypeScript SDKで照合します。誤ったファイルを指定する操作には、成功時と同じ出力先を渡します。代替WAVの一致を再確認し、診断コード、素材ID、Manifest内の位置、レシートとプロジェクトの同一性を検証します。

[代替WAVの書き出し例](../../../../examples/sdk/ostfp_handoff_preview.py) · [書き出しの受入試験](../../../../examples/sdk/test_ostfp_handoff_preview.py)

<a id="verify-a-locally-supplied-preset-during-handoff"></a>
#### ローカルで渡されたプリセットを引き継ぎ時に照合する

ホストがアクセスを許可したローカルファイルを、任意の外部プリセットとして渡します。受け取り側は宣言済みハッシュと照合し、確認したプリセットの識別情報を記録します。パッケージと代替WAVはそのまま保ち、元の一覧には外部プリセットとして残ります。ハッシュがない場合、バイト列が異なる場合、上限を超える場合は書き出しを拒否します。ネイティブ機器の状態復元は別の操作です。

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/handoff.ostfp artifacts/handoff/report.json artifacts/retained-local.wav --channel source --start-tick 0 --duration-ticks 960 --external-preset artifacts/handoff/external-preset.bin > artifacts/handoff/preview-report.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff artifacts/retained-local.wav --preview-report artifacts/handoff/preview-report.json --supplied-preset artifacts/handoff/external-preset.bin
```

JavaScriptの受け側では、書き出し結果を引き継ぎレポートの原本、開いたOSTFP、コピーされたWAV、独立にデコードしたPCMと照合できます。書き出し結果にプリセットの検証が記録されている場合は、同じローカルで許可済みのプリセットを受け側にも渡します。これらの確認で各資料を同じ引き継ぎに結び付けます。ネイティブデバイスの実行は未検証です。

必須プリセットは、ホストがアクセスを許可したバイト列をOSTFPの読み込み時に渡す。ファイルの欠落やハッシュの不一致がある場合、プレビューを拒否し、WAVを作成しない。Pythonの試験素材作成例が必須プリセット用の引き継ぎ報告書とWAVを書き出し、JavaScriptの受け取り側が同じバイト列を渡してOSTFPを開き直す。元のアーカイブ、書き出したWAVとPCM、プリセットの宣言済みハッシュ値を確認する。

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/required-preset.ostfp artifacts/handoff/required-preset-report.json artifacts/retained-required.wav --channel source --start-tick 0 --duration-ticks 960 --external-preset artifacts/handoff/external-preset.bin
```

代替音声の確認では、再読込したスコアからSource Tickの境界も計算します。グラフを実行せずに保存済み音声をコピーする場合も同じです。この試験では区間の両端が48 kHzの整数フレームに対応し、切り出したWAVの長さが区間と一致する必要があります。確認結果にはスコアの境界と素材のフレーム範囲を記録します。ずれがあれば、書き出し前に代替音声とcoverageフィールドの位置を返します。JavaScriptの検証側は、以前の確認結果に境界の観測値が含まれていない場合も、スコアから再計算します。

受入試験マトリクスにretained-previewオプションを追加すると、Pythonによる書き出しとJavaScriptによる照合を通して実行できます。事前診断APIを公開するPython SDKを使用します。

採用試験では、保存済みの960 tick分の音声をPortable DSPで再現し、インストールした両SDKでWAVとPCMの一致を確認します。961 tickを要求すると、WAVを書き出す前に対象区間の診断を返すことを検証します。配布検証では両方の記録を保存し、環境間で結果を比較します。

同じ採用試験で、固定ディレイ、テンポ変更、素材オフセットの例も実行します。各記録には、スコアの時間境界、入力素材、保存済み素材、遅延補償後のグラフのフレーム範囲が含まれます。配布検証で環境間を比較するときは、4ケースすべての記録が必要です。

```sh
python examples/sdk/check-sdk-adoption.py artifacts/adoption-preview --retained-preview
```

提供されたプリセットが宣言済みSHA-256と異なる場合は、マニフェストのハッシュ項目のJSON Pointerを返します。未宣言の素材IDの場合は、外部素材の一覧を指します。素材IDは呼び出し元が渡した値です。

<a id="compare-a-retained-wav-with-a-portable-dsp-render"></a>
#### 代替WAVをPortable DSPの再レンダーと照合する

この試験素材には48 kHz・モノラルの1秒間の音声と0.75倍のゲインを使います。期待WAVは整数演算で作成します。受け取り側は原本の識別情報と要求されたTick範囲を確認し、紐付けられたPortable DSPグラフを実行します。出力を最近接整数（中間値は偶数側）に丸め、PCM16を照合します。不一致の場合は最初のフレームを示し、書き出しを拒否します。JavaScriptでもFloat64出力を再計算し、書き出したWAVをパッケージ内の原本と照合します。ネイティブプラグインとの音響的な関係は未評価です。

ゲイン、フィルター、ディレイの参照例は、開発版SDKでレビュー済みのDSPグラフを実行し、別の代替WAVを照合します。入力と出力の切り出し位置および3フレームの補償を反映し、テンポ変更をまたぐ30,000フレームのPCM16を検証します。受信側のCLAPスキャンに保存済みエフェクトのIDがなければ、代替音声を選びます。報告はProduction Session内のエフェクトの位置と、元の状態バイトの識別情報を示します。復元に備えて元のアーカイブを保持します。波形の一致を確認する対象はPortable DSPグラフの出力と代替WAVです。

受信例では、代替グラフが公開する入力ゲインを対象に、正規化したステップまたは直線レーンを1本検証できます。最初のSource Tickの保存値から始め、フィルターとディレイの前にゲインを適用します。対応外のレーンには書き出し前にIDとJSON Pointerを返します。検証に失敗した場合は元のアーカイブと既存の出力を保持します。

次のコマンドでオートメーション付きの試験素材を生成します。 `check-ostfp-handoff.py --with-portable-replay`。生成された `portable-automated-replay.ostfp` そして、 `portable-automated-replay-report.json` を受信コマンドに渡し、新しい出力先を指定します。Source Tick 480と720の変化は、切り出し位置から数えて12,000と18,000フレームに対応します。半開区間の終端にある点はサンプルに作用しません。2つ目の値を0.5に変えた状態で古いWAVを指定すると、ディレイと補正を経た出力の18,005フレーム目で差を検出します。2つ目の変化点のソースサンプルはゼロです。

JavaScriptの検証器は保存済みレーンを独立に読み取り、ゲインの段階変化を計算してFloat64の処理結果と位置を合わせたPCM16を照合します。オートメーションを含む収録の組を渡すと、数値検証に加え、各DAWのネイティブ保存と再読込の結果を適合試験に収録できます。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --automated-effect-reopen-evidence REAPER_CAPTURE TRANSIT_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

直線ゲインの試験素材では、Source Tick上で補間します。テンポが変わる位置でもゲインは連続し、サンプルあたりの変化量が2倍になります。終点の値で切り出し区間の終わりに向かう傾きが決まります。終点を変更して古いWAVを使うと、出力フレーム18,010で最初の差が出ます。同じコマンドで試験素材を生成し、生成された次のファイルを使います。 `portable-linear-replay.ostfp` そして、 `portable-linear-replay-report.json`.

同じコマンドで `portable-linear-replay-96000.ostfp` そして、 `portable-linear-refused-44100.ostfp` とそれぞれの照合用レポートを生成します。受け取り側は紐付けられた素材のレートを確認し、そのレートで位置をフレームに換算します。96 kHzでは同じ対象区間とゲイン境界がフレーム24,000、48,000、60,000、84,000に対応します。保存済みPCM16の60,000サンプルを検証し、その件数を処理可能と申告したネイティブアダプターへ60,000件のゲイン値を用意します。44.1 kHzの例はフレーム38,587.5で終わるため、受け取り側は `HANDOFF_FRAME_COVERAGE_MISMATCH` を返し、既存の出力を保持します。

Windows x64の独立DAWで、96 kHzのゲイン値をすべて保存し、別プロセスで再読込しました。処理区間外の無音を含むステレオFloat32の84,128フレームがバイト単位で一致し、対象区間もFloat32のゲインの期待値に完全に一致しました。検証範囲はオフライン書き出しです。DAWprojectの引き継ぎ例の対応レートは48 kHzです。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --linear-effect-reopen-evidence REAPER_CAPTURE TRANSIT_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="observe-dense-gain-in-the-clap-reference-callback"></a>
##### CLAP参照ホストでフレームごとのゲイン通知を計測

CLAPの例はMSVC Debugでビルドし、Portable DSP、ゲインモジュール、参照ホストで同じ共有Debug CRTを使います。設定では `PORTABLE_DSP_CLAP_NOTE_TRACE=OFF` を指定し、次の試験オプションを有効にします。 `CLAP_BUILD` は設定済みのCLAP例のビルドディレクトリです。各試験のプロセスI/Oを識別できるよう、試験は順に実行します。

```sh
cmake -S sdk/portable-dsp/examples/clap -B CLAP_BUILD -DPORTABLE_DSP_CLAP_DENSE_GAIN_PROCESS_CHECK=ON -DPORTABLE_DSP_CLAP_NOTE_TRACE=OFF
cmake --build CLAP_BUILD --config Debug --target portable_dsp_gain_clap portable_dsp_clap_test
ctest --test-dir CLAP_BUILD -C Debug -R portable_dsp_clap_dense_gain_process -V
```

ホストは独立したゲインの例に30,000件のイベントを1フレームにつき1件渡します。各フレームの入力サンプルとゲインの積を、両チャンネルのFloat32の期待値にします。48 kHz、96 kHzともに、256フレームの分割では118回、480フレームの分割では63回のコールバックを実行しました。短い最終ブロックも含め、全サンプルが一致しました。測定中、共有Debug CRTの確保・解放はゼロで、プロセスI/Oカウンターに増分はありませんでした。各校正では2回の確保、2回の解放、1回の同期読み取りを検出しました。

試験ではWindows x64の参照ホストから既存のCLAP処理を呼び出します。OSによる音声処理のスケジューリング、処理期限、カウンターの範囲外のブロッキング、共有Debug CRT以外のアロケーターは個別の測定が必要です。 [実行できる参照ホスト](../../../../sdk/portable-dsp/examples/clap/host_test.cpp)

<a id="compare-live-gain-playback-with-the-offline-reference"></a>
##### 連続再生したゲインをオフラインの参照と照合

フレームごとに直線ゲインを適用する保存済みプロジェクトをDAWで開き直します。CLAPゲインのコールバック時刻とPCMのトレースを有効にし、プロジェクトのフレーム0から再生する前に、パケット時刻を含む48 kHzステレオWASAPIプロセス収録を開始します。対象区間の先頭に対応する収録フレームを指定します。検証ツールは再生中のコールバックのプロジェクト上の位置、オフラインの検証報告に含まれるハッシュ、WASAPIパケット時刻上の各収録フレームを照合します。

```sh
python examples/sdk/check-native-linear-gain-playback.py OFFLINE_REPORT.json TRACE.json CALLBACK.f32 PACKETS.json LOOPBACK.f32le CAPTURE_START_FRAME
```

Windows x64のREAPER 7.86で48 kHzの再生を2回行いました。対象区間と重なるコールバックは256フレームの条件で119回、480フレームの条件で63回でした。両条件でステレオ30,000フレームがオフラインの参照とデジタル収録に一致し、区間内のパケット時刻に欠落はありませんでした。対象区間の最大コールバック時間はそれぞれ50.3、81.9マイクロ秒でした。計測値は今回のトレースを有効にしたモジュールと実行条件に対応します。CLAPトレースとデジタル収録は、共有Debug CRTの計測とは別の検証結果です。 [再生結果の検証ツール](../../../../examples/sdk/check-native-linear-gain-playback.py)

再生と併せてネイティブ保存と復元を照合するには、別プロセスで開き直す前後の48 kHzステレオFloat32の書き出しを指定します。プロジェクトのフレーム0から処理区間の後の無音まで書き出します。検証ツールは両方のWAVの対象区間をオフラインのハッシュと照合し、区間外の無音も確認します。

```sh
python examples/sdk/check-native-linear-gain-playback.py OFFLINE_REPORT.json TRACE.json CALLBACK.f32 PACKETS.json LOOPBACK.f32le CAPTURE_START_FRAME --exports BEFORE.wav REOPENED.wav
```

Windows x64の別のDAWでも、同じCLAPパラメーターに1フレームずつ割り当てた30,000件の値を保存できました。別プロセスで再読込した後も、Float32の書き出しは42,128フレームで一致しました。連続再生では480フレームのコールバック63回が対象区間に重なり、デジタルPCMは参照と一致し、区間内のパケット時刻に欠落はありませんでした。境界の4点のみを保存・復元した対照では、検証済みの参照との差が最大0.007804となり、検証ツールは再読込後の書き出しを拒否しました。

<a id="match-kernel-events-to-reviewed-native-gain-playback"></a>
###### カーネルイベントを検証済みのネイティブゲイン再生と照合する

ゲインプラグインの有効化より前にWindowsカーネル記録を始めます。有効化では待機と読み込みの正の対照が記録されます。同じ記録中に、準備したOSTFPプロジェクトをホストで開き直して再生します。保存したコールバックPCMを検証し、2リージョンのネイティブ検証器のレポートを保存します。元のOSTFPと承認済みレポートのSHA-256を保持します。

```cmd
wpr -start examples/sdk/tools-editing/windows_callback_kernel.wprp!OSTFKernel -instancename OSTFLive
```

ホストを記録内で起動するには、既存の一時作業先と、準備済みプロジェクトを再生して終了する起動引数を記録スクリプトに渡します。実際に再生する実行ファイルを指定します。出力には採取ID、プロセスID、実行ファイルのSHA-256、QPC区間が含まれます。照合時には異なる起動情報や範囲外の区間を拒否します。Windowsカーネル記録の権限が必要です。

```cmd
python examples/sdk/tools-editing/record_windows_kernel_playback.py --scratch SCRATCH windows-kernel-etl.exe HOST.exe HOST_ARGUMENTS > RAW_KERNEL.json
```

名前付き記録セッションを使い、Windowsの対照試験とフォアグラウンドのホストを同じ手順で採取します。ホストが失敗したり時間切れになったりした場合は、自分の記録セッションを取り消します。外部での記録と連続リアルタイムの適合性は別途検証します。

生のカーネルイベントを省略したコマンドは、対照と再生コールバックに必要なスレッドとQPC区間を表示します。イベントを渡す場合は、両方の対照と全再生ウィンドウを含み、重なる待機や読み込みを最後まで収められる区間を指定します。採取時のIDを使用し、同じホストプロセスのバックグラウンドスレッドを追加で指定できます。独立ホストは saved または reopened、参照再生のブロック長は 256 または 1024 を指定します。

```cmd
wpr -stop CAPTURE.etl "OSTF gain playback" -skipPdbGen -instancename OSTFLive
windows-kernel-etl.exe CAPTURE.etl > RAW_KERNEL.json
python examples/sdk/tools-editing/check_restored_gain_kernel_playback.py SONG.ostfp REVIEWED_PLAYBACK.json --report-sha256 APPROVED_SHA256 --run reopened
python examples/sdk/tools-editing/check_restored_gain_kernel_playback.py SONG.ostfp REVIEWED_PLAYBACK.json RAW_KERNEL.json --report-sha256 APPROVED_SHA256 --run reopened --capture-id CAPTURE_ID --from-qpc START --to-qpc END
```

検証済みレポートを照合元にします。新しい再生を直接確認するには、プロジェクトのスナップショット、記録対応のCLAPバイナリ、コールバックJSON、同じ再生のPCMを指定します。プロジェクト・素材・バイナリのハッシュ、再生区間の完全性、挿入PCMの一致と区間外の無音を検査します。

```cmd
python examples/sdk/tools-editing/check_restored_gain_kernel_playback.py SONG.ostfp REVIEWED_PLAYBACK.json RAW_KERNEL.json --report-sha256 APPROVED_SHA256 --run 256 --live-project PLAYBACK_PROJECT --live-plugin TRACED_PLUGIN.clap --live-trace CALLBACK.json --live-pcm CALLBACK.f32
```

新しい再生ファイルとカーネルイベントを渡すと、採取時のプロセスID・実行ファイル・QPC区間を再生記録と照合します。既定の照合区間は、記録ツールの区間と実測タイムスタンプが重なる範囲です。イベントを省略すると、新しいPCMを照合し、カーネル照合に必要な時間範囲を表示します。

比較では検証済みレポートと元のアーカイブを照合し、コールバックスレッドと同じプロセスの指定済みバックグラウンドスレッドの活動を区別します。独立した2つのDAWの既存記録で、区間選択とPCMの同一性を確認しました。カーネルイベントの帰属試験は、その記録に合わせた試験用イベントで実施しました。実DAWを動かした同じセッションのシステムイベントと、連続リアルタイムの安全性は引き続き検証が必要です。

96 kHzでは、試験素材の生成時にゲインの期待波形をステレオFloat32で用意します。この参照を使って、DAWのコールバックと再読込前後の書き出しを照合します。期待波形の対象はネイティブゲイン単体です。代替PCM16の試験素材ではゲイン・フィルター・ディレイを含むグラフを別に検証します。

```sh
python examples/sdk/check-native-linear-gain-playback.py portable-linear-replay-96000-native-reference.json TRACE.json CALLBACK.f32 --callback-only --exports BEFORE.wav REOPENED.wav
WASAPI_PROBE --capture-process PROCESS_ID LOOPBACK.f32le 96000 --packet-clock > PACKETS.json
```

2つ目のDAWで96 kHzを再生し、448または512フレームの125コールバックで参照の60,000フレームと一致しました。96 kHzのプロセス収録は同じ区間でパケット時刻に欠落がありませんでした。収録PCMには差があり、完全一致の検査で拒否されました。別のデバイス測定では共有エンドポイントが48 kHzで、96 kHzのストリームにレート変換が有効でした。

この受入試験の記録を残すには、元のOSTFP、照合用レポート、アダプターの対応表、スキャン結果、ネイティブゲイン計画、期待波形の参照を一つのディレクトリにまとめます。保存済みのネイティブプロジェクトのバイト列、2つのオフラインWAV、コールバックのトレースとPCM、パケット時刻とループバックPCMも追加します。別途測定した出力形式は収録記録と一緒に置きます。検証ツールは保存したファイルから計画と期待波形を再計算し、DAWを起動せずに照合します。

| ファイル | Evidence |
| --- | --- |
| `source.ostfp`, `receipt.json`, `automation-map.json`, `scan.json`, `plan.json`, `native-reference.json` | 照合済みの入力と再計算したゲイン計画 |
| `native-project`, `before.wav`, `reopened.wav`, `trace.json`, `callback.f32le` | 保存プロジェクトの識別情報、オフライン書き出し、再生コールバックのPCM |
| `packet-clock.json`, `loopback.f32le`, `endpoint-control.json`, `capture.json` | 収録の比較、別途測定した出力形式、使用したホスト、収録開始フレーム、照合用レポートとネイティブプロジェクトのSHA-256 |

```sh
python examples/sdk/check-native-linear-playback-evidence.py EVIDENCE --retain COPIED_EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --native-linear-playback-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

収録が拒否されることも期待する結果に含まれます。パケット時刻が対象フレームをすべてカバーし、記録した位置で収録PCMに差があることを確認します。書き出しとコールバックは、生成した期待波形に一致する必要があります。 [検証ツール](../../../../examples/sdk/check-native-linear-playback-evidence.py)

この受入試験には開発版SDKを使います。公開済みSDK 1.0.0の読み取りと引き継ぎの互換性は、公開版向けの試験で確認します。

```sh
python examples/sdk/receive-retained-effect.py FILTER.ostfp RECEIPT.json --receipt-sha256 SHA256 --inventory SCAN.json --output retained.wav
python examples/sdk/check-retained-effect-reopen.py FILTER.ostfp RECEIPT.json REAPER_CAPTURE TRANSIT_CAPTURE --receipt-sha256 SHA256
```

復旧結果を保存済みDAWの証跡と照合するには、引き継ぎ素材の生成コマンドにポータブル再現オプションを付け、線形オートメーションの素材を2種類生成します。収録に対応する素材には任意プリセット版を、復旧には必須プリセット版を使います。開く際に取得したアーカイブのSHA-256、対応するレシートのハッシュ、利用者が指定したローカルプリセットを渡します。

```sh
python examples/sdk/check-retained-effect-reopen.py portable-linear-replay.ostfp portable-linear-replay-report.json REAPER_CAPTURE TRANSIT_CAPTURE \
  --receipt-sha256 CAPTURE_RECEIPT_SHA256 \
  --required-preset-recovery portable-linear-required-preset.ostfp ARCHIVE_SHA256 portable-linear-required-preset-report.json RECOVERY_RECEIPT_SHA256 external-preset.bin \
  --native-recovery-report PACKAGE_C_REPORT.json PACKAGE_C_REPORT_SHA256
```

試聴前にプリセットの欠落・内容不一致を拒否します。復旧後はレンダーの元データの識別情報、フレーム範囲、WAVのバイト列を、確認済みの各収録と比較します。指定したプリセットは収録ディレクトリーの外に保持します。結果には両DAWの保存済み収録との照合を記録します。

確認済みのネイティブ復旧レポートとそのSHA-256を指定すると、Package Cの開封結果とスクリプトのDSP事前診断を、保存済みのDAWセッションと照合できます。再検証では原本、レシート、プリセット、配置範囲、WAVの識別情報が一致することを確認します。取り消し時の拒否と再指定後のWAVも照合した上で、保存済みのプロジェクトを比較します。

DAW復旧の受入ZIPには、公開Python wheel、確認済みのPackage Cレポート、二つのDAWの保存済み収録が入ります。作成時に元のセッションを照合し、REAPERの素材と書き出し先のパスだけを別環境で使えるように調整して、移動後のセッションも再検証します。展開先からファイルの照合とオフライン比較を再実行でき、リポジトリやDAWのインストールは不要です。

```sh
python -B examples/sdk/replay-daw-recovery-acceptance.py --archive ../OSTF-DAW-Recovery-Acceptance.zip --archive-sha256 REVIEWED_SHA256
```

<a id="check-recovered-preset-playback-at-the-host-master"></a>
###### 必須プリセット復旧後のマスター再生を照合する

同じ検証済みOSTFP、受領記録、インベントリーとローカルで指定したプリセットを使います。復旧、取り消し、再オープンを個別プロセスで実行し、タイムライン位置に合わせたステレオFloat32をホストのマスターで収録します。準備完了が選択処理に届いたフレーム、選択結果、ホストが報告したサンプルレートとブロック長、途切れ、保存プロジェクトの識別情報を記録します。収録PCMとレポートのSHA-256を一緒に保持します。

```text
capture.json: format = OSTF-RetainedPresetMaster-1
source: archive, review, preset, wave (byte length and SHA-256), targetId, range [first, end)
host, audioBackend, sampleRateHz, channels = 2, frames
phases.restored / withdrawn / reopened:
  processId, readyFrame (-1 if withheld), admitted, sampleRateHz, blockFrames,
  frames, discontinuities, project and pcm (byte length and SHA-256)
recovered.project plus restored.f32le, withdrawn.f32le and reopened.f32le
```

```sh
python -B examples/sdk/replay-retained-preset-live.py CAPTURES \
  --archive-sha256 OSTFP_SHA256 --receipt-sha256 REVIEW_SHA256 --capture-sha256 CAPTURE_SHA256 \
  --callback-sha256 CALLBACK_SHA256
```

リプレイではSDKの準備を再実行し、同じプロジェクトフレームにある非ゼロのFloat32サンプルが完全に一致することを確認します。無音区間は絶対振幅1e-15以下を条件とし、最大値をレポートに記録します。

Windows x64の参照試験は、REAPER 7.86と48 kHzのWASAPIで実施し、報告されたブロック長は144フレームでした。復旧、取り消し、再オープンは別プロセスで実行し、それぞれマスターを43,000ステレオフレーム収録しました。復旧と再オープンでは、選択したWAVが対象の30,000フレームで再現され、無音区間の最大振幅は約1.5e-16でした。取り消し時は全区間で同じ振幅以下でした。ホストアダプターがSDKの準備結果を再生選択処理に伝えています。ネイティブのOSTFPインポート、物理出力、コールバックの資源使用には個別の検証が必要です。

Windows x64版のTransit 0.7.6は同じOSTFPの直接読み込みを拒否し、開いていたセッションを保持しました。SDKで用意したDAWprojectを取り込み、43,000ステレオフレームを書き出せました。復旧した音声は同じプロジェクト位置から始まり、ホストで確認した−3 dBのセンターパンを適用した期待値との差はFloat32で最大約1.09e-8でした。この測定はオフライン書き出しです。

同じTransitプロジェクトを48 kHzの無音デバイスで再生しました。復旧、取り消し、再オープン、意図的な遅延適用は別プロセスで収録しました。復旧と再オープンのゲイン有効化イベントはプロジェクトのフレーム4,096と6,656です。遅延適用ではフレーム18,431まで無音で、18,432から独立したオフラインのマスター出力と一致しました。取り消しでは有効化イベントがなく、無音を保ちました。リプレイはコールバック時刻の連続性と、4回の43,000ステレオフレームが基準と一致することを確認します。 [マスターの実測データ](../../../../examples/sdk/fixtures/retained-preset-host-acceptance.zip) · [収録の回帰試験](../../../../examples/sdk/test_retained_preset_live.py)

遅延適用時の追加収録では、資源計測を有効にした別のゲインバイナリを使いました。校正でWindowsは確保、解放、読み取りを各1件検出しました。リプレイは43,000ステレオフレームを再照合し、収録した97コールバックのうち再生中の88回を検査します。再生中に、コールバックスレッドのDebug CRT確保・解放カウンターとホストプロセスのI/Oカウンターで増加は観測されませんでした。ブロッキング待機、計測対象外のCRTでの確保、物理出力は個別の計測が必要です。

出力先を選ぶ前に、検査専用モードで代替WAVを確認できます。レポートには元のアーカイブ、入力音声、DSPグラフ文書、保存済みの設定、対象フレーム範囲、検証済みWAVのハッシュ、未提供の任意外部素材が表示されます。スキャンでエフェクトが見つからず、照合記録とPCMの検証が通れば、任意プリセットが欠けていても代替WAVを使えます。必須プリセットが欠けているか、提示したプリセットのハッシュが異なる場合は拒否します。検査ではファイルを書き込まず、保存済みプロジェクトを再度開けます。

<a id="bind-the-reviewed-delivery-to-its-current-inputs"></a>
###### 受け渡しの評価を現在の入力と結び付ける

評価専用モードでは、検証後に受け渡しの確認ハッシュを返します。書き出す際に --expected-assessment-sha256 で指定します。参照レシーバーはOSTFP、受領記録、受信側一覧、指定されたプリセットと素材のバイト列、任意のネイティブオートメーション対応表、操作、SDK版、出力内容を照合します。同一バイト列のファイルを別パスに移しても評価は有効です。必須素材の欠落は専用の診断を返します。書き出し可能な内容が変わった場合は、出力先を作る前にSDK.STALE_ARTIFACTを返します。

```sh
python examples/sdk/receive-retained-effect.py SONG.ostfp REVIEW.json \
  --receipt-sha256 REVIEW_SHA256 --inventory SCAN.json \
  --external-preset PRESET.bin --assess-only
python examples/sdk/receive-retained-effect.py SONG.ostfp REVIEW.json \
  --receipt-sha256 REVIEW_SHA256 --inventory SCAN.json \
  --external-preset PRESET.bin --expected-assessment-sha256 ASSESSMENT_SHA256 --output RECOVERED.wav
```

ネイティブ状態を書き出さずに評価するには --assess-only --assess-native を指定します。その後のネイティブ状態の書き出しも同じ確認ハッシュを照合します。状態の読み込みとルーティングはホストが担当します。

<a id="assess-native-state-and-retained-audio-from-the-same-reviewed-project"></a>
###### 同じ審査済みプロジェクトでネイティブ状態と代替音声を判定

開発版の受け取り例では、`--assess-routes` で同じアーカイブ、受け渡し記録、インベントリ、指定済み素材から `nativeState` と `retainedAudio` を個別に確認できます。このコマンドは出力ファイルを作りません。必須プリセットが欠けている場合は両方を拒否します。承認済み素材を渡すと、エフェクトが見つからない環境では承認済みの代替WAVを使え、対応するエフェクトとマッピングがそろう環境では保存状態を渡せます。その状態の読込とルーティングは受け取り側ホストが行います。ネイティブ用オートメーションマップを読めない場合は、その状態の受け渡しにだけ診断が付きます。

ネイティブ状態の経路では、照合済みの入力音声、保存状態、ホスト側のオートメーション対応を、代替レンダーの波形照合と別に確認します。承認済みのオートメーション編集で古い代替WAVがPortable DSPの再レンダーと一致しなくなった場合、`retainedAudio` は `HANDOFF_PORTABLE_RENDER_MISMATCH` を返します。必須プリセットを復旧し、対象エフェクトをホストが検出していれば、ネイティブ側は照合済みの入力区間と更新後のゲイン計画を伴う `native-state-ready` を返せます。ホストによる状態の読込、計画の適用、再生の検証が必要です。

```sh
python examples/sdk/receive-retained-effect.py SONG.ostfp REVIEW.json \
  --expected-archive-sha256 ARCHIVE_SHA256 --receipt-sha256 REVIEW_SHA256 \
  --inventory SCAN.json --external-preset PRESET.bin --assess-routes
```

利用できる経路の `assessment.sha256` を保持し、その経路の受け渡しを確定する操作で `--expected-assessment-sha256` に渡します。レポートの `assessed` は両方の検査が終わったことを表します。可否は各経路の結果を参照します。

エフェクトが見つかってもロード、状態復元、ルーティングができなかった場合、受信ホストはローカルのインベントリに `nativeEffectFailure` オブジェクトを追加できます。`archiveSha256` は審査済みOSTFPのハッシュ、`deviceId` は保存済みデバイスのID、`reason` は `load-failed`、`state-restore-failed`、`routing-unsupported` のいずれかです。ホストで実際に得られた結果を使います。入力が一致すると `HANDOFF_NATIVE_EFFECT_UNUSABLE` を返し、別途照合した代替WAVを利用できます。一致しなければ `SDK.STALE_ARTIFACT` を返します。どちらの参照ホストでも、審査時と受け渡し時に同じインベントリを使います。

審査済みOSTFP、受け渡し記録、スキャン結果、承認済みの2つのハッシュを `examples/sdk/assess-retained-clap-state.py` に渡します。`--host` と `--module` にはローカルでビルドしたCLAP参照ホストとモジュールを指定します。ゲインエフェクトの状態復元が拒否された場合は、新しい `--observed-inventory` を保存し、代替経路の審査ハッシュを返します。そのインベントリとハッシュを受け取り例に渡してWAVを確定します。状態復元が成功した場合は結果だけを返します。ホストを起動できない場合は復元結果を返しません。この検査の対象は状態復元です。

静的なゲインのオフライン処理を状態復元と個別に確認するには `--check-offline` を指定します。審査済みの入力WAVを解決し、承認済みの入力フレーム範囲を切り出して、CLAPゲインの左右に同じ信号を送ります。127フレームと256フレームに分けて処理し、左右のサンプルを入力にゲインを掛けた期待値と照合します。検証に成功すると `offlineObservation` に結果、フレーム数、サンプルレート、PCMの識別情報が入ります。オートメーション付きの場合、この確認は `unsupported` となり、状態復元の成功は別に報告できます。検証の範囲は切り出した素材へのゲイン処理です。プロジェクト全体のルーティングと再生は受け取り側のDAWが担当します。

別のホストでの処理を確認するには、同じ審査済み素材の切り出しと保存状態を、報告されたフレーム範囲に配置します。同じサンプルレートで、プロジェクトのフレーム0からステレオFloat32 WAVを書き出し、`--peer-wav` で指定します。照合では対象区間の左右と、その前後の無音を確認します。ホスト側のプロジェクトを保存して開き直した後も同じ確認を行います。不一致時は最初のフレームとチャンネル（左は0、右は1）を返します。別ホストの結果は `peerObservation` に、参照ホストの結果は `offlineObservation` に入ります。

同じ参照CLAPゲインを複数並べる場合は、`examples/sdk/assess-ostfp-clap-chain.py` に `--expected-archive-sha256`、`--region`、`--host`、`--module` を指定します。受け取り側は保存されたチャンネル順に、デバイスIDと状態を照合して有効なスロットを処理します。無効化・バイパスされたスロットは実行を飛ばしたことを記録します。復元に失敗すると該当スロットを示して処理を停止します。別のホストと比較する場合は、プロジェクトのフレーム0からのステレオFloat32書き出しを `--peer-wav` に渡します。この例の対象は48または96 kHzのゲインが等倍のネイティブリージョン1つと、ミキサー前の最大8スロットです。オートメーション、サイドチェーン、テイク選択にはそれぞれに対応した受け取り側が必要です。

指定したAudio Regionが見つからない場合、参照ホストはリージョンID、Productionメンバーのパス、`/audioRegions` を返します。Production文書がない場合は `manifest.json` の `/documents` を示します。どちらの診断にも照合済みアーカイブの識別情報を残し、ネイティブデバイスを読み込む前に停止します。

審査済みの外部CLAPプリセットは `--external-asset ASSET_ID FILE` と `--match-preset DEVICE_ID ASSET_ID` で指定します。ホストが許可したファイルを宣言済みSHA-256と照合し、指定デバイスに同梱された保存状態ともバイト一致を確認します。`--assess-only` では、ファイルの欠落、ハッシュ違い、別デバイスへの割り当てをホスト起動前に検査できます。正しいファイルを指定した後は同じアーカイブのハッシュで再判定します。同梱状態と外部宣言は元のアーカイブに保持されます。

<a id="commit-the-reviewed-payload-from-a-javascript-host"></a>
###### JavaScriptホストで承認済みの内容を書き出す

Pythonの参照レシーバーで評価し、一時出力を用意します。JavaScriptホストは同じ確認ハッシュを独立に再計算し、一時出力のバイト列を指定した出力先にコピーできます。承認済みハッシュは信頼できるホスト状態に保存します。ホストは現在の入力と一時出力を読み取り、公開前にハッシュを検証して、新規ファイルだけを作成します。出力先のファイルシステムにはハードリンクの対応が必要です。

JavaScriptホストでは、審査済みOSTFPのSHA-256を `--expected-archive-sha256` で指定します。OSTFPが変わっていれば、準備済みファイルや他の受け渡し用入力を読む前に、対象 `archive`、位置 `/originalIdentity/sha256` の `SDK.STALE_ARTIFACT` を返します。OSTFPが同じ場合も、審査結果のハッシュで承認済み素材と準備済みファイルを照合します。Pythonの受け取り例も同じアーカイブ診断を返します。

JavaScript CLIは、一時ファイルからハードリンクを作成して、既存の出力先を上書きせずに新規ファイルを確定します。出力先には、WindowsのNTFSなどハードリンクに対応したファイルシステムを指定してください。WindowsでSDK 1.1.15のCI配布物を試したところ、exFATではリンクを作成できず、同じ保存操作はNTFSで成功しました。配布物や入力ファイルは外部ドライブに置いたまま実行できます。

開発版JavaScript CLIは、新規出力をハードリンクで確定できない場合に、ハードリンク対応の書き込み可能な出力先を案内します。WindowsでexFATへの新規保存、入力欠落、NTFSの既存出力をそれぞれ試験し、入力の診断と上書き拒否を確認しました。

開発版SDKのPython版 ostf-convert は、WindowsのexFATにも新規出力できます。出力先と同じディレクトリに完全なファイルを一時保存し、既存の宛先を拒否するWindowsの名前変更で確定します。Windowsの試験では、OSTFスコアの保存と再読込、既存ファイルのバイト単位の保持、2プロセスによる同時保存で片方だけが成功することを確認しました。JavaScript CLIにはハードリンク対応の出力先が必要です。

JavaScriptの受信側は、承認済みのデータを保存する直前に、読み込んだOSTFPと外部素材を開封APIで再照合します。プリセットの欠落や不一致がある場合は、書き込み前にManifestの該当箇所を示す診断を返します。SDKが verifiedExternalAssets を返す場合、保存結果には照合済みの素材の識別情報が従来の受け渡し確認結果とともに入ります。ホストは事前に確認したレンダーまたはネイティブ状態を使います。

```sh
node examples/sdk/commit-retained-delivery.mjs SONG.ostfp REVIEW.json STAGED.wav \
  --inventory SCAN.json --external-preset PRESET.bin \
  --expected-archive-sha256 ARCHIVE_SHA256 \
  --expected-assessment-sha256 ASSESSMENT_SHA256 --output RECOVERED.wav
```

Windowsでは、受け渡しコマンドに `--python-publisher PYTHON_EXE`、試聴コマンドに `--python-reader PYTHON_EXE` を指定すると、exFATなどにも保存できます。指定したPythonは完成したファイルを同じ保存先ディレクトリ内で移動し、既存ファイルの上書きを拒否します。オプションを省略した場合はハードリンクを使います。

どちらのコマンドも、保存先にファイルがある場合は `HANDOFF_OUTPUT_EXISTS`、原子的に保存できない場合は `HANDOFF_OUTPUT_UNAVAILABLE` を返します。作業用ファイルの移動後に応答を確認できなかった場合は `HANDOFF_OUTPUT_UNCERTAIN` を返します。再試行前に、保存先のバイト列と承認済みのバイト列を照合します。

この例では評価時と同じSDK版を使い、ファイルの受け渡しを確認します。プロジェクトに取り込むホストは、承認と最新リビジョンの照合およびUndoを管理します。ネイティブ状態では --operation native-state を指定し、評価で対応表を使った場合は同じものを渡します。

<a id="apply-retained-playback-to-a-host-revision-and-undo-it"></a>
###### ホストの現在の改訂に復旧音声を適用し、Undoする

SQLite参照ホストはOSTFP原本とホスト側の復旧音声選択を一つのチェックポイントに保持します。評価結果は受信側プロジェクトの改訂、レンダー対象、確認ハッシュに結び付きます。適用時は現在の入力を照合し、選択したフレーム範囲、WAVの原バイト、Undoの項目を、改訂が一致した場合に一度で保存します。競合した適用やUndo前の承認にはSDK.STALE_ARTIFACTを返します。別プロセスでチェックポイントを開くと保存済みの選択を確認できます。

インストール済みのPython SDKと展開済みのベースラインで受入試験を実行します。必須プリセットの試験素材で、素材欠落、一覧の変更、二つの同時書き込み、再読込、Undoを確認します。参照ホストは一つの復旧音声選択を管理し、WAVをホストに渡します。再生タイミングと音声機器への接続は利用側アプリが管理します。

```sh
python -B examples/sdk/test_ostfp_handoff_preview.py \
  RetainedPreviewTests.test_retained_playback_approval_is_guarded_by_host_revision_and_undo
```

<a id="render-the-saved-playback-selection-on-the-project-timeline"></a>
###### 保存済みの復旧音声をプロジェクトのタイムラインに配置する

ホストの現在の改訂と一致するサンプルレートを使ってタイムラインを準備します。参照アダプターは選択済みの経路とWAVを一緒に読み取り、モノラルPCM16を保存済みの開始フレーム以上、終了フレーム未満の区間に配置します。区間外は無音です。上限内のオフライン区間を任意の順序で処理できます。Undoのあとに新しいタイムラインを準備すると現在の状態を取得できます。古い改訂からの準備は拒否されます。

試験では48 kHzと96 kHzでPCMを照合し、3種類のブロック長とUndo後の無音を確認します。別の出力レートには別途レート変換が必要です。準備済みタイムラインは固定された読み取り結果です。無効化、コールバックの安全性、機器への出力は実ホストが管理します。

```sh
python -B examples/sdk/test_ostfp_handoff_preview.py \
  RetainedPreviewTests.test_guarded_retained_timeline_renders_absolute_pcm_and_removes_it_after_undo
```

<a id="replay-an-independent-host-capture-after-apply-reopening-and-undo"></a>
###### 独立ホストの適用・再読込・Undoの収録を検証する

Windowsの実測素材には、受信DAWのマスターコールバックで取得した48 kHz・43,000ステレオフレームが入っています。プロジェクトは承認済みの復旧クリップをフレーム12,000から41,999に配置しました。適用時と別プロセスで再読込した収録はバイト単位で一致しました。DAWのUndoでクリップが消え、出力は無音の許容差内に収まりました。

再検証ではインストールしたSDKで承認済みOSTFPの経路を再現し、無音以外のサンプルを厳密に比較します。許容差1e-12は無音にだけ適用します。この素材の対象はマスターコールバックと一つのチャンネル構成です。機器への出力とタイミングの保証には別の観測が必要です。

参照ホストは保存済み音声の再生選択を保存する際、元のOSTFP、承認済みの受け渡し、スコア、制作文書、DSP、入力、設定、保存済みWAVの識別情報を記録します。再読込ではアーカイブ・再生経路・音声バイトを記録と照合します。識別情報を持たない旧チェックポイントも、従来の検査で再生できます。

チェックポイントには、開封時にSDKが照合した外部素材の識別情報も保存します。再読込やUndoの後に原本を再確認するには、利用を許可した手元の素材をManifestのIDで指定します。再照合は読み取り専用で、最新の開封結果を保存済みの確認結果と突き合わせます。素材が欠けている場合や内容が変わった場合も、試聴の選択、PCM、改訂番号は保持されます。素材の識別情報を保存する前のチェックポイントで再照合するには、試聴設定の再確認が必要です。

```sh
python -B examples/sdk/retained_playback_host.py PLAYBACK.sqlite --recheck-assets --external-asset required-preset PRESET.bin
```

JavaScriptの参照リーダーは、Pythonで保存した試聴設定をSQLiteの読み取り専用接続で再検査します。保存済みアーカイブとWAVを照合し、クリップ範囲を返し、今回照合した外部素材の識別情報を保存済みの確認結果と比較します。以前に読み取った改訂番号を --expected-checkpoint-revision に渡すと、その後の保存やUndoによる変更を検出できます。

```sh
node examples/sdk/check-retained-playback.mjs PLAYBACK.sqlite --external-asset required-preset=PRESET.bin
```

後で同じ保存を照合するには、成功結果の checkpointIdentity.sha256 を記録し、--expected-checkpoint-sha256 に渡します。保存時に得た checkpointRevision を --expected-checkpoint-revision に指定すると、その後の保存やUndoを検出できます。SHA-256はプロジェクトID、OSTFP原本、選択したWAVを含むチェックポイントの正確なバイト列を識別します。照合は外部素材を開く前に行います。再梱包したOSTFPを個別に確認すると、同じ素材とPCMを使う場合でも別のSHA-256になります。

両方のチェックポイントリーダーは、モノラルPCM16のサンプルレート、フレーム数、PCMバイト列のSHA-256を playbackAudio で返します。ルートのハッシュが一致していても、保存した配置範囲の長さとWAVのフレーム数が異なれば拒否します。参照ホストでクリップをタイムラインに配置する際も、同じ検査を使います。

PythonとJavaScriptのチェックポイントリーダーは、SQLiteを読み取り専用で開きます。DBまたは保存済み試聴行が欠落していれば、/project に SDK.UNRESOLVED_RESOURCE を返します。別のSQLite、SQLiteとして開けないデータ、壊れたチェックポイントには、同じ位置で SDK.INVALID_STRUCTURE を返します。再検査時に新しいDBやテーブルは作成しません。

照合済みのチェックポイントから区間を再現するには、--pcm-window FIRST:COUNT と --sample-rate-hz HZ を加えます。pcmWindow は末尾を含まないフレーム範囲、バイト列の識別情報、Base64で表したモノラルのリトルエンディアンPCM16を返します。クリップ外のフレームは無音で、指定できる上限は96,000フレームです。サンプルレートはクリップと一致させます。

```sh
node examples/sdk/check-retained-playback.mjs PLAYBACK.sqlite --external-asset required-preset=PRESET.bin --pcm-window 11998:7 --sample-rate-hz 48000
```

受信アプリのレンダーを検査するには、照合済みのチェックポイント区間の報告を保存し、フレーム0からオフラインで書き出したモノラルPCM16 WAVを渡します。照合には先に記録したチェックポイントのSHA-256を指定します。最初に異なる絶対フレームと、そのフレームが保存済みクリップ内にあるかを返します。PCMをバイト単位で比べるには、同じサンプルレートで指定区間をすべて含むWAVが必要です。

```sh
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json MIXDOWN.wav --expected-checkpoint-sha256 SHA256
```

ウィンドウ報告書を別のホストに渡す場合は、承認時にファイルのSHA-256を記録し、--expected-window-report-sha256 に指定します。比較器はミックスダウンや変換済み素材を読む前に報告書を照合し、比較が成功すると windowReportIdentity を返します。確認済みチェックポイントと報告書の正確なバイト列の両方を固定できます。

```sh
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json MIXDOWN.wav --expected-checkpoint-sha256 CHECKPOINT_SHA256 --expected-window-report-sha256 REPORT_SHA256
```

サンプルレートを変える受信アプリでは、変換したクリップを別に書き出し、--converted-media に渡します。--expected-converted-sha256 でそのWAVのSHA-256を指定し、--end-rounding に up または down を指定します。開始位置は受信側の整数フレームに一致させます。丸めたクリップ末尾より後にも出力があれば、そのサンプルを変換WAVに含めて --tail-frames で正確な長さを指定します。クリップと末尾の実測PCM、およびその外側の無音を受信側の全体書き出しと比較します。

```sh
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json MIXDOWN.wav --expected-checkpoint-sha256 SHA256 --converted-media CLIP_AND_TAIL.wav --expected-converted-sha256 SHA256 --end-rounding up --tail-frames 41
```

ネイティブPackage Cの受入試験でも、同じ試聴確認結果を使えます。開封を再検査するテストコマンドに --playback-receipt と確認結果のJSONを渡します。再読込とUndo後に、C ABIの診断と操作判定をPythonの保存済み試聴設定で得た結果と比較し、両時点で保存済みWAVのバイトを照合します。

必須プリセットと必須WAVを含むOSTFPを試すには、同じ受入試験に --required-assets-project と --required-audio を追加します。両方が欠落、片方ずつ供給、WAV不一致、両方復旧の5ケースを確認します。一部だけ復旧したときは原本を保持し、試聴とオフラインレンダーを止めます。両方が一致した後も、試聴では保存済み音声の検査が、オフラインレンダーでは実行条件と資源の検査が必要です。Cの開封検査でパッケージ全体を読み取るには、付随文書の検証も必要です。

```sh
python -B examples/sdk/replay-retained-revision-host.py
```

<a id="check-a-reviewed-archive-from-package-c"></a>
###### Package Cで評価済みのアーカイブを再確認する

Package Cのホストは評価済みのSHA-256と開封結果を一度の呼び出しで確認できます。アーカイブが変わっている場合は現在のバイト識別子を保持し、ZIPの展開や供給済み素材の読み取り前に古い判定を報告します。

読み込み時の判定を引き継ぐには、その `originalIdentity.sha256` の値は `--expected-archive-sha256`。受け取り側は、許可されたファイル、レシート、インベントリーを開く前に、対象のアーカイブを照合します。選んだレンダーに対する現在の依存関係とPCMも確認します。

```sh
python examples/sdk/receive-retained-effect.py FILTER.ostfp RECEIPT.json --expected-archive-sha256 ARCHIVE_SHA256 --receipt-sha256 RECEIPT_SHA256 --inventory SCAN.json --assess-only
```

受入試験用のportable-optional-audio.ostfpには、代替レンダーの対象区間より後に始まる別トラック上の任意外部WAVが含まれます。引き継ぎ素材の生成コマンドでPortable DSP再検証用のオプションを指定し、対応する照合記録を検査コマンドに渡します。レポートは未提供のWAVのManifest上の位置を示し、保存済みのPCMを照合します。そのWAVが必須ならプロジェクトを開く処理を拒否します。参照実装は、途中から始まるものも含め、対象区間と重複する別のオーディオリージョンがあれば拒否します。

external-assetオプションを繰り返し、Manifestの素材IDごとにローカルでアクセスを許可したファイルを1つ指定します。レポートでは、照合済みのバイト列の識別情報と、未提供の素材や文書内で参照が未解決の素材を別々に確認できます。この試験の外部WAVはハッシュが一致した後も、Productionのリソースをホスト側で紐付ける必要があります。WAVの指定の有無で、検証済みの代替レンダーの対象区間とPCMは変わりません。

```sh
python examples/sdk/receive-retained-effect.py portable-optional-audio.ostfp portable-optional-audio-report.json \
  --receipt-sha256 SHA256 --inventory SCAN.json --assess-only \
  --external-asset optional-audio external-audio.wav --external-asset optional-preset external-preset.bin
```

受信側のスキャンで保存済みのエフェクトが検出されたら、対応する状態データを明示的に要求できます。報告には元の音声、切り出し範囲、配置先の範囲が含まれます。状態の読み込みとチャンネルの配線は受信ホストが行います。プラグインが見つからない場合や、保存されたオートメーションやサイドチェインを受信側で割り当てられない場合は、ネイティブ経路の要求を拒否します。代替WAVは別の検証済みレンダーとして保持します。

```sh
python examples/sdk/receive-retained-effect.py FILTER.ostfp RECEIPT.json --receipt-sha256 SHA256 --inventory SCAN.json --native-state-output state.bin
```

参照CLAPゲインエフェクトでステップオートメーションを準備するには、確認済みのネイティブパラメーターマップを渡します。保存された入力ゲインは、線形ゲインの範囲が0〜2のパラメーター0に対応します。報告には絶対フレーム位置、実際のゲイン値、正規化値が入ります。ホストはエンベロープを保存する前に、読み込んだプラグインのパラメーターを照合します。REAPERの試験ではフレーム24,000と30,000でゲインが切り替わり、再読込後も同じステレオPCM24が得られました。この例はステップオートメーションに対応します。

```json
{"renderer":{"kind":"clap","id":"org.ostf.portable-dsp.gain-preview"},"sourceParameterId":"input-level","parameterId":0,"unit":"linearGain","minimum":0,"maximum":2,"interpolation":"step"}
```

```text
EVIDENCE/
  source.ostfp  receipt.json  scan.json  dry.wav
  automation-map.json        plan.json
  before.project  before-observation.json  before.wav
  after.project   after-observation.json   after.wav
```

```sh
python examples/sdk/receive-retained-effect.py STEPS.ostfp RECEIPT.json --receipt-sha256 SHA256 --inventory SCAN.json --native-automation-map automation-map.json --native-state-output state.bin
python examples/sdk/check-retained-native-automation-recall.py EVIDENCE
```

テンポ変更をまたぐ直線ゲインでは、直線補間、フレームごとの値保持、イベント数の上限を指定します。計画には区間をまとめて記録し、受信側アダプターが申告した上限の範囲内でフレームごとに値を送ります。REAPERの試験では30,000イベントを使い、再読込後のPCM24は参照と最大1コード差でした。同じ制御点を通常の直線エンベロープに設定した試験は差が大きく、この参照試験の許容範囲を超えました。

再保存したOSTFPを再現するには --saved-archive と --expected-saved-sha256 を指定します。参照実装はネイティブホストの起動前に、新しいアーカイブの識別情報と各メンバーを確認済みの原本と照合します。プリセットはローカルから指定し、保存状態との一致も確認します。オフライン再現では256・509フレームのブロックでPCMを照合します。リアルタイムのコールバックは実ホストで個別に計測します。

必須の外部プリセットを含む再読込記録では、許可したバイト列を `preset.bin` として添えます。最初に保存したプロジェクトを `restored.project`、そこから取り出したネイティブ状態を `restored-state.bin` として出力し、両方のSHA-256を `restored-observation.json` の `projectSha256` と `stateSha256` に記録します。ゲイン適用後と再読込後は `before-state.bin`、`after-state.bin` を出力し、それぞれの観測記録に `stateSha256` を入れます。初回の状態は承認済み入力と一致する必要があります。オートメーションを適用すると、プラグインの保存状態が変わる場合があります。適用後の2つの状態を照合し、保存したゲイン値とPCMも検証します。

同じOSTFP、受入レシート、必須プリセット、ゲイン計画について、別ホストのFloat32再読込記録をPCM24の記録と照合するには `--peer` を使います。各記録ディレクトリに、ホストの `name` と `binarySha256` を含む `host.json` を用意します。ゲイン値もFloat32で保持するホストでは、`audio-profile.json` の `mixdownEncoding` と `automationValueEncoding` を両方 `float32` にします。先に各ホストの状態、ゲイン値、PCMを検証し、Float32出力をPCM24に丸めてホスト間の差が最大1コードであることを確認します。同じホスト内の再読込前後はバイト一致が必要です。

```sh
python examples/sdk/check-retained-native-automation-recall.py PCM24_EVIDENCE --peer FLOAT32_EVIDENCE
```

コールバックの分割が変わっても直線ゲインを再現できることを確認するには、2種類のオフライン処理の記録を添えます。それぞれで再生時のコールバック記録、インターリーブされたFloat32出力、PCM24の書き出しを保存します。検証では、観測されたプロジェクトのクロックとブロック長、両方の書き出しの完全一致、参照ゲインとの一致を確認します。参照試験で観測したブロック長は256フレームと480フレームです。リアルタイム安全性は別の受入試験で扱います。

```text
EVIDENCE/blocks/primary/  trace.json  callback.f32le  render.wav
EVIDENCE/blocks/peer/     trace.json  callback.f32le  render.wav
```

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native-automation-recall-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

```json
{"renderer":{"kind":"clap","id":"org.ostf.portable-dsp.gain-preview"},"sourceParameterId":"input-level","parameterId":0,"unit":"linearGain","minimum":0,"maximum":2,"interpolation":"linear","delivery":"sample-hold-per-frame","maxEvents":30000}
```

固定ゲインの復元試験では、同じ素材の切り出し範囲と保存済みゲインを使って2つのホストを照合します。元のアーカイブ、受領記録、未処理WAVを証跡フォルダの直下に置きます。primaryとpeerには、それぞれのスキャン結果、選択報告、ホストの観測記録、保存前後のプロジェクト、取り出した状態、書き出した音声を置きます。検証ツールはPCM24とFloat32を同じゲインの参照信号と照合し、各ホストの再読込前後を比較します。

```text
source.ostfp  receipt.json  dry.wav
primary/ and peer/:
  scan.json     selection.json    host.json
  before.project  before-state.bin  before.wav
  after.project   after-state.bin   after.wav
```

```sh
python examples/sdk/check-retained-native-recall.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --retained-native-recall-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

必須の外部プリセットと直線ゲインを同じ受け渡しで検証するには、 `portable-linear-required-preset.ostfp` を生成します。使うオプションは `--with-portable-replay`です。対応する受領記録を使い、 `--external-preset` をPythonの受信ツールに、 `--supplied-preset` をJavaScriptの検証ツールに渡します。プリセットがない場合はプレビューを拒否し、診断コードは `SDK.UNRESOLVED_RESOURCE`、内容が異なる場合は `SDK.STALE_ARTIFACT`です。正しいバイト列を渡すと、両SDKが代替PCMの30,000フレームを照合します。WAVを提示するかは受信側のスキャン結果で決まります。プリセットはプロジェクトの依存素材として照合し、ネイティブ環境で復元できるよう保持します。

適合試験マトリクスには、プリセットを拒否した2件の報告を保存します。再検証では診断を再現し、アーカイブと受領記録の同一性を照合して、どちらの拒否でもWAVが作られていないことを確認します。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --retained-preview
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

保存済み資料の再検証では、エフェクトの有無を確認したスキャン、選択報告、代替WAV、DAWの観測報告、初回と再読込後のプロジェクト、および両方の書き出しを使います。TransitではDAWがコピーした音声も確認します。Windows x64では、REAPERとTransitで48 kHzのフレーム12,000から41,999に同じ音声を置きました。両DAWとも再読込前後の出力は一致しました。REAPERのPCMは期待値に完全一致し、TransitのステレオFloat32出力もモノラルパンの実測ゲインを加味した期待値と許容差内で一致しました。

2つのDAWの資料を適合試験に保存するには、両方の資料フォルダーを指定します。適合試験は最初にPortable DSPの試験素材を作り直し、PythonとJavaScriptで数値レンダーを照合します。その後、各DAWの検証に使うファイルを照合して、数値レンダーとは別の結果としてそのまま保存します。適合試験を別の場所へ移しても、保存した資料と合成試験素材からDAWを起動せずに再検証できます。プロジェクトの絶対パスを含む資料はローカルに保持してください。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --retained-effect-reopen-evidence REAPER_CAPTURE TRANSIT_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/handoff-replay --with-portable-replay
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-replay.ostfp artifacts/handoff-replay/portable-replay-report.json artifacts/handoff-replay/measurement.wav --channel source --start-tick 0 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/measurement.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/measurement.wav artifacts/handoff-replay/measurement.json
```

オフライン再現では、切り出した素材を浮動小数点入力に変換する前に事前診断を記録します。確認済みのOSTFP原本、ProductionとDSPの文書、入力WAV、指定された素材をSHA-256とバイト数で識別します。PythonとJavaScriptは、同じグラフに対して処理のフレーム構成、遅延補正とテールを照合します。オートメーション用に静的なグラフを準備した場合は、その使用を記録し、元の文書の識別情報も保持します。

配布試験では、必須プリセットの指定を取り消したあと、同じWAVへの書き出しを再試行します。再判定では、同じOSTFP原本が使われていることを確認し、オフライン処理を拒否します。書き出し済みのWAVは保持され、独立したJavaScriptの再検証でも拒否の判定と両ファイルのバイト識別情報を照合します。

もう一つの試験素材では、7フレームの遅延、3フレームの補償オフセット、入力をゼロにした7フレームのテールを使います。48,007フレームを再生成し、補償前の3番から48,002番までの48,000フレームを照合します。残りのテールは保存されたTick範囲の外にあります。補償後の照合区間に対して宣言されたテールが短すぎる場合は書き出しを拒否します。

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-delay-replay.ostfp artifacts/handoff-replay/portable-delay-replay-report.json artifacts/handoff-replay/delay.wav --channel source --start-tick 0 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/delay.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/delay.wav artifacts/handoff-replay/delay.json artifacts/handoff-replay/portable-delay-replay.ostfp
```

テンポ変化の試験素材では、ソースTick 480まで120 BPM、その後は240 BPMです。48 kHzではソースTick 0、480、960がそれぞれフレーム0、24,000、36,000に対応します。受け取り側はスコアから位置を計算し、保存された両方のWAVが36,000フレームの区間に対応するか照合します。スコアのテンポを変更して文書ハッシュを更新した場合でも、音声区間の長さが合わなければ拒否します。

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-tempo-replay.ostfp artifacts/handoff-replay/portable-tempo-replay-report.json artifacts/handoff-replay/tempo.wav --channel source --start-tick 0 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/tempo.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/tempo.wav artifacts/handoff-replay/tempo.json artifacts/handoff-replay/portable-tempo-replay.ostfp
```

<a id="receive-the-fallback-wav-and-an-authorized-external-wav-together"></a>
#### 代替WAVと許可済みの外部WAVをまとめて受信

2リージョンのDAWproject例では、48 kHzのフレーム12,000から41,999までに検証済みの代替クリップを置きます。許可済みの外部WAVは元のフレーム17から6,016までを切り出し、フレーム48,000から53,999までに置きます。受信レポートには2つの埋め込みファイルとクリップ間の無音区間を記録します。元のデバイス、設定、編集可能なトラックはOSTFPで保持してください。

```sh
python examples/sdk/receive-two-region-dawproject.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav \
  --receipt-sha256 SHA256 --asset-id optional-audio --region-id external-region \
  --output two-region.dawproject
```

browserオプションにローカルのChromium実行ファイルを指定すると、保存したZIPを別々のプロセスで読み込んで、Web Audioのオフラインレンダーを2回確認します。受信アプリで保存時と再読込後の音声を確認するには、フレーム0から書き出したモノラルPCM16 WAVを2本、rendersオプションに指定します。差があれば、最初に異なったフレームと、それを含むクリップまたは無音区間を報告します。

以前に書き出したDAWprojectを確認するには、ファイルのパスを `--verify-project` で渡し、現在のOSTFP、ハッシュを指定したレシート、利用を許可した外部WAVも指定します。受け取り側は期待する交換用ZIPを再生成し、ブラウザーを開いたり受け取ったレンダーを評価したりする前にバイトを比較します。不一致の場合は `SDK.STALE_ARTIFACT` で、 `/receivingProject` で両方のハッシュを返します。この確認は書き出した交換用ZIPそのものを対象にします。DAWのネイティブセッションとレンダー音声は、以下の収録手順で照合できます。

```sh
python examples/sdk/receive-two-region-dawproject.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav \
  --receipt-sha256 SHA256 --asset-id optional-audio --region-id external-region \
  --verify-project two-region.dawproject --browser PATH_TO_CHROMIUM
```

Windows x64上でTransit 0.7.6はDAWprojectを直接開き、外部クリップを移動してUndoした後、別プロセスでネイティブセッションを再度開きました。REAPER 7.86には、ローカルの配置スクリプトを通じて埋め込みWAVと配置情報を渡しました。保存時と再読込後に両DAWで48 kHz、54,128フレームを書き出しました。それぞれのDAWで、2回の書き出しは記録した精度で一致しました。再検証では保存されたクリップ境界、2つのメディア、クリップ間の6,000フレームの無音を照合します。

```sh
python examples/sdk/check-two-region-native.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav TRANSIT_CAPTURE \
  --receipt-sha256 SHA256 --reaper REAPER_CAPTURE
```

Transitでは、初回保存と再読込後のネイティブ保存をnativeフォルダに置き、相対パスで参照するメディアを同梱します。取得データのルートには、ホスト情報、4時点のタイムライン観測、ステレオFloat32 WAVを2本置きます。REAPERでは、保存時と再読込後のRPP、参照先のメディア、ステレオPCM24 WAVを2本保持します。書き出しは48 kHz、フレーム0開始、ディザなしです。ネイティブデバイスは元のOSTFPに保持されます。

次回の再試験に備え、確認済みのネイティブ収録レポートと、そのSHA-256をホストの確認記録に残します。 `--reviewed-native-report` そして、 `--reviewed-native-report-sha256` を指定すると、DAWの収録ファイルを読む前に、現在のOSTFPと引き継ぎレシートを確認します。その後、保存時と再読込時のプロジェクト、素材、レンダーの識別情報をレポートと比較します。古い確認記録には `SDK.STALE_ARTIFACT` を返し、既存の出力を保持します。受入マトリクスも保存済みレポートの再試験に同じ確認を使います。

受け取り側ホストを起動する前に、 `--assess-only` と現在のアーカイブ、レシート、スキャン結果、利用を許可したWAVを指定して確認します。準備ができた場合は、固定したレビュー、現在のアーカイブ、再生成したDAWprojectのハッシュを返します。レンダー前にネイティブセッションのクリップと素材はホストが照合します。

追加 `--host-slot primary` あるいは `--host-slot secondary` と `--host-executable PATH` を組み合わせると、起動前にローカルの実行ファイルを選択した記録と照合できます。このサンプルでは primary がTransit、secondary がREAPERの記録に対応します。実行ファイルは起動せず、ハッシュを計算します。ファイルが見つからないと `SDK.UNRESOLVED_RESOURCE` が返り、ファイルの内容が異なると `SDK.STALE_ARTIFACT`.

保存した起動時の証拠を受入ZIPに含めるには、 `--native-launch-evidence` を指定します。展開後はOSTFP、引き継ぎレシート、ネイティブ検証レポートの識別情報を照合し、起動可否を判定します。保存直後と再読込後のプロジェクト、各54,128フレームのステレオFloat32波形、クリップ間の無音を照合します。書き出しとPCMが同一の再梱包済みOSTFPに対して `SDK.STALE_ARTIFACT` が返ることと、両方のWAVのハッシュが保持されることも確認します。波形はWindows x64のTransitで、ヌル音声デバイスを使用して取得しました。展開先での再検証にはDAWや音声デバイスが不要です。

受け取りアプリからゲインを変えずに48 kHzのステレオPCM16を書き出した場合は、2つのWAVを `receive-two-region-dawproject.py` とのこと `--stereo-renders`を指定します。元の配置に対して左右両チャンネルを照合し、最初に異なるフレームとチャンネルを示します。最後のクリップ以降に無音が続く書き出しも扱えます。

別のWindows x64試験では、LMMSが検証済みの2つのWAVをネイティブのサンプルトラックとして同梱しました。素材は相対パスで参照され、同梱前のプロジェクト、再読込後のバンドル、移動後のバンドルから得たステレオPCM各96,000フレームが一致しました。3つの無音区間も一致しました。両クリップとも期待されるフレーム位置で基準波形と異なりました。各クリップの内部で最もよく一致したのは1フレーム遅い位置で、位置を揃えた後の最大差はPCM16の1単位でした。指定位置で厳密に照合すると、これらの書き出しは拒否されました。

独立ホストの収録を同梱するには、 `--independent-receiver-evidence` を起動前判定の入力と一緒に指定します。受入ZIPには、相対パスの素材を含むネイティブプロジェクト、3つのWAV、厳密照合レポートが入ります。展開後はホストを起動せず、素材をOSTFP由来の書き出しと照合し、波形同士の一致と配置検査の拒否を再計算します。

Package Cの参照コンシューマーと起動前確認の試験素材を用意すると、 `--live-package-c` はPythonの受け取り例と外部素材の判定も照合します。任意WAVが未提供の場合、その区間は未解決になり、保存済みレンダーは引き続き使えます。確認済みWAVを渡すと区間が解決します。改変WAVはManifestのダイジェスト位置を示して拒否します。再梱包後は素材確認を通過しても、アーカイブの識別情報を再確認する必要があります。

用途 `--instrument-pressure-evidence` でインストラメントの実測記録を同梱します。展開後は承認済みプリセット、同音高のノートゲート、1音目へのPressure、変化していない2音目、3経路のデジタルPCMを照合します。独立インスタンスのゲイン経路とPressure直接伝達の経路は許容差内で一致する必要があります。Pressureが届かなかった対照では測定済みのPCM差を再現します。ネイティブプロジェクトにはPressureイベントが残っています。再検証にはWindowsで収録したデジタル波形を使います。

用途 `--vst3-native-id-evidence` で、同一インスタンス内のVST3経路の実測記録を同梱します。再検証では2音の発音・消音、ID 17へのVolume、影響を受けていない2音目、再読込後のプロセスとデジタル出力のPCMを照合します。試験はホストのクロックを使うアダプターからID 17と23を送ります。実行ファイルのハッシュが同じ場合、申告サイズを変えても別ホストとしては扱いません。

```sh
python examples/sdk/check-two-region-native.py PROJECT.ostfp RECEIPT.json SCAN.json EXTERNAL.wav \
  --receipt-sha256 RECEIPT_SHA256 --reviewed-native-report NATIVE_REVIEW.json \
  --reviewed-native-report-sha256 NATIVE_REVIEW_SHA256 --assess-only
```

Windows x64では、この確認を通してからTransitの保存直後と再読込後のプロジェクトを別々のプロセスで開きました。ダミー音声装置でオフラインレンダーし、2回とも54,128フレームのステレオFloat32が一致しました。同じDAWprojectとPCMを生成するように詰め直したOSTFPは3回目の起動前に拒否され、既存のWAVのハッシュは変わりませんでした。

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --two-region-native-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="verify-the-installed-clap-gain-separately-from-the-retained-render"></a>
##### インストール済みのCLAPゲインと代替レンダーを個別に照合

任意のrestored-gainキャプチャでは、保存済みのCLAPゲインをREAPERにロードし、同じ2リージョンを検証します。再検証では両方のネイティブ保存からエフェクトID、有効状態、状態バイトを読み取ります。先頭のクリップを元のドライWAVに線形ゲイン0.75を適用して再構成し、外部クリップをユニティゲインで照合します。2回のネイティブ書き出しは、間の無音を含めてこのステレオPCM24参照と一致する必要があります。ゲイン、フィルター、ディレイを含む代替WAVは別の比較結果を持ちます。

直接再検証するには、ネイティブ検査コマンドにrestored-gainオプションを追加します。エフェクトを検出したスキャン、ホスト情報、保存時と再読込後のRPPとWAV、および参照先メディアを含むフォルダを指定します。受入マトリクスでは、キャプチャ内にメディアを相対パスで参照するrestored-gainフォルダがある場合にこの検証を実施します。

```sh
python examples/sdk/check-two-region-native.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav TRANSIT_CAPTURE \
  --receipt-sha256 SHA256 --reaper REAPER_CAPTURE --restored-gain RESTORED_GAIN_CAPTURE
```

<a id="verify-the-restored-gain-during-playback"></a>
###### 再生時に復元したゲインを照合する

コールバックの記録と2設定分のトレースを、復元ゲインのキャプチャ内のcallbacksフォルダに置きます。再読込した同一プロジェクトとCLAP状態に記録を結び付け、再生中の全ブロックで報告された演奏位置を読み取ります。エフェクト出力は元のWAVに線形ゲイン0.75を適用した参照で照合します。クリップ外の無音を確認し、各コールバックの処理時間をそのフレーム周期と比較します。Windows x64上のREAPERのダミー音声デバイスでは、256フレームと1024フレームの両方でPCMが一致しました。この記録の範囲はエフェクトの出力までです。マスター出力、コールバック内のメモリー割り当て、ブロッキングI/Oには別の観測が必要です。

callbacksフォルダにはhost.json、256と1024のサブフォルダを置きます。各サブフォルダには元のトレースをtrace.jsonとして、ステレオFloat32サンプルをcallback.f32leとして保存します。受入マトリクスはこれらを保持し、オフラインでの状態照合とともに再検証します。

Windows用のゲイン検証プラグインでは、再読込後の再生中に資源使用を記録できます。共有MSVC Debug CRTでCLAPサンプルをビルドし、 `PORTABLE_DSP_CLAP_NOTE_TRACE=ON` そして、 `PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY=ON`」セット `OSTF_CLAP_CALLBACK_ACTIVITY_MODULE` には読み込んだ検証用バイナリを指定し、処理時間とPCMの記録を有効にして、ゲインのインスタンスを1つ動かします。処理前に割り当て・解放・同期読み込みを検出できることを校正します。以前の記録も資源使用の数値なしで再検証できます。

レポートは、コールバックスレッドでのDebug CRTの割り当てと解放、および各コールバック中のホストプロセス全体のI/Oカウンター増分を集計します。I/Oにはホストのほかのスレッドも影響します。ブロッキング待機、実機のスケジューリング、Debug CRT外の割り当ては未計測です。

Set `OSTF_CLAP_CALLBACK_QPC_SPANS=1` を指定すると、同じ再生コールバックのWindows QPC時刻とスレッドIDを記録します。検証用プラグインは処理前に同期読み込みと短い待機を実行し、起動スレッド上で両方のQPC区間を記録します。独立したシステムトレースには両方の校正イベントが必要で、イベントの欠落なしに再生区間を含める必要があります。検査ツールは正規化済みのWindows QPC区間を受け取り、影響を受けた演奏位置をフレーム番号で報告します。ETWの取得とデコードは外部の収集ツールが担当します。

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py gain-replay.json external-qpc.json --gain-block-frames 256
```

<a id="correlate-independent-observations-with-a-recorded-playback-callback"></a>
###### 収録した再生コールバックと独立観測を照合する

収録したCLAPコールバックのJSON、ステレオFloat32 PCM、正規化した外部Windowsイベントトレースを指定します。ブロック長が変化する場合も実測のプロジェクトフレーム区間を使います。ファイルI/Oや待機を対応付ける前に、QPC周波数、プロセス、スレッド、連続した観測範囲、イベント欠落、2種類の校正対照を検証します。

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json --playback-pcm CALLBACK.f32
```

独立したWait Chain TraversalサンプラーはMSVCとAdvapi32でビルドできます。専用テストホストのプロセスIDとミリ秒単位の測定時間を指定します。問い合わせの開始から終了までが同じスレッドのコールバック内に収まったときだけ、状態を対応付けます。イベントの連続収録の照合には外部イベントモードを使います。

同じ実行中のホストで特定したコールバックスレッドだけを観測するには、プロセスIDと観測時間の後に `THREAD_ID` を渡します。観測側はスレッドの所属と生存を確認します。再検査では `targetThreadId` を対象コールバックと照合し、別スレッドの観測行を拒否します。以下のネイティブ試験では専用のプロセスで実際に待機するスレッドを作り、2つの観測モードを確認します。

```text
cl /std:c++17 /EHsc examples/sdk/tools-editing/windows_callback_wct.cpp /Fe:callback-wct.exe advapi32.lib
python examples/sdk/tools-editing/check_windows_callback_wct.py callback-wct.exe
callback-wct.exe PROCESS_ID DURATION_MS THREAD_ID
callback-wct.exe PROCESS_ID 1850
```

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py callback.json samples.json --playback-pcm callback.f32 --wait-samples
```

Windows x64の受入試験では、外部サンプラーでブロックされたミューテックスを校正し、ホストプロセスから44件の問い合わせ結果を取得しました。89回の再生コールバックの内側に完全に収まったものはありませんでした。リプレイは対応付け可能なサンプルがないと報告し、リアルタイム適合は未判定のままです。Windows Performance Recorderはこのアカウントでのカーネル収録を拒否したため、独立したカーネルイベントは含まれていません。 [独立サンプリングのフィクスチャ](../../../../examples/sdk/fixtures/retained-preset-independent-wct.zip)

サンプリングで判定に使えなかった問い合わせは `unattributedByReason` に理由別の件数が出ます。`other-thread` は選んだコールバックを実行していないスレッドです。実行スレッドでは、`outside-playback` は選択時間範囲の外、`crosses-callback-boundary` はコールバックと一部だけ重なる場合、`between-callbacks` は範囲内で同じスレッドのどのコールバックとも重ならない場合です。保存済み素材の再検査では別スレッドが43件、再生範囲外が1件でした。待機の判定結果とリアルタイム確認の条件は従来どおりです。

<a id="compare-restored-gain-across-two-native-hosts"></a>
###### 2つのホストで復元したゲインを比較する

別ホストのネイティブ保存、オフラインWAV書き出し、連続再生の記録を渡すには `--restored-gain-peer`を使います。受入試験マトリクスでは、これらのファイルを `restored-gain-peer/` に配置します。工程ごとに別のプロセスで再生し、オフライン書き出しも別工程で行うと、再生と書き出しのコールバックを区別できます。検査ツールは、両ホストのゲインバイナリと保存状態の一致、プロジェクトのルーティング、素材パスを検査します。エフェクト挿入出力を参照ホストとサンプル単位で比較し、マスターのオフライン書き出しに両クリップが正しく配置されていることも確認します。

Transitはホストが報告した実機デバイスを使い、48 kHz・480フレームで再生しました。両工程の挿入PCMは参照値と一致し、オフラインのマスターも前後で一致しました。再読込後にはホストプロセスのその他I/Oカウンターが2回増えました。I/Oの発生元、ブロッキング待機、実機出力とマスターの再生波形は未検証です。

<a id="compare-sustained-playback-with-the-windows-process-mix"></a>
###### 連続再生をWindowsプロセスミックスと比較する

オプションのマスターループバック計測では、検証済みの第2ホストのプロジェクトを再読込します。WASAPIがプロセスミックスを収録し、別のトレースがゲインの挿入出力を記録します。ポーリング方式とイベント通知方式は別々に実行します。計測レポートと方式ごとの元のCLAPトレース、Float32サンプル、パケット時刻、プロセスミックスPCMを、第2ホストの master-loopback ディレクトリに保存します。再検証時にWASAPIとプラグインの記録が同じプロセスとクロックを指していることを確認します。最初の有音フレームを合わせ、両方のクリップと前後・間の無音を含む216,000フレームをパケット時刻に沿って比較します。

Windows x64のTransitでは、両方の取得方式で全フレームが一致しました。各方式で680パケットを取得し、不連続やタイムスタンプエラーのフラグはなく、パケット時刻は比較区間全体を覆っていました。挿入出力もサンプル単位で一致し、計測した処理時間はすべてコールバック周期内でした。検証範囲はWindowsのプロセスミックスです。物理出力とプロセス単位で観測したI/Oの発生元は未検証です。

<a id="diagnose-shared-endpoint-differences-with-the-same-pcm"></a>
###### 同じPCMでWindows共有端点の差を調べる

独立したネイティブプレーヤーが、オフラインのFloat32マスターをそのままWindowsへ出力します。プレーヤーのプロセスミックスと共有端点を別々の実行で収録し、DAWを単独で再生したときの端点記録と比較します。3件の記録と収録レポートは、master-loopback 配下のオプションの endpoint-diagnostics ディレクトリに保存します。再検証ではまず、独立プレーヤーのプロセスミックスをオフラインマスターと照合します。次に、端点波形、端点とセッションの音量、デバイス位置、QPCの連続性をそれぞれ報告します。

```text
Player: portable_dsp_c_wasapi --sample-rate 48000 --play-reference-pcm MASTER.f32le START_FILE --blocks 520
Process observer: portable_dsp_c_wasapi --capture-process PLAYER_PID capture.f32le 48000 --packet-clock --event-wait --announce-ready
Endpoint observer: portable_dsp_c_wasapi --capture-isolated-endpoint PLAYER_PID capture.f32le 48000
```

Windows x64では、端点で得られた2つの有音PCMが完全一致しました。いずれも端点マスター音量の実測値は約−21.61 dBで、セッションゲインは1でした。計測したゲインを基準PCMに適用した場合、最大サンプル誤差はフルスケール比で3.42e-9でした。両方の有音区間でデバイス位置は連続していましたが、厳密なパケット時刻の対応付けではフレームが重なりました。端点での完全再現と物理出力は未検証です。

<a id="replay-with-installed-sdk-packages"></a>
###### インストール済みSDKパッケージで再検証する

再検証スクリプトと試験素材だけを置いた、SDKソースのない作業ディレクトリを用意します。両SDKと依存関係を隔離した場所にインストールし、それぞれのパスを検査コマンドに渡します。同じ場所で、配布形式のTypeScript SDKとPython SDKを使って能力照会とオフラインDSPグラフを再検証できます。

```sh
python -B examples/sdk/check-sdk-adoption.py evidence --verify --npm NODE_INSTALL/node_modules/ostf-sdk-development --python-site PYTHON_INSTALL
```

欠落素材3件の検証では、アーカイブのバイト列を保持し、SDK.INVALID_MANIFESTを返します。プレビューは拒否されます。以前ローカルで作成したTypeScriptパッケージは欠落の一般的な理由を返していました。現行のTypeScriptとPythonパッケージでは、欠落パス、JSON Pointer、対象素材のIDまで一致します。診断の比較記録には、この検証で使用したパッケージと試験素材の識別情報を記載しています。

<a id="replay-the-detached-adoption-bundle"></a>
###### 独立した受入試験セットで再検証する

受入試験ZIPには検証済みのSDKパッケージとオフライン依存関係、Toolsの参照ホスト、保存済みの証拠が入っています。空のディレクトリに展開してください。同梱コマンドはファイルのハッシュを照合してからSDKを一時的にインストールし、能力照会とDSPの素材、保存済みToolsトランザクション、および異なるホスト間の音声比較を再検証します。live-toolsオプションで2つの参照ホストを再実行できます。リポジトリでは、隔離環境での検証が完了したディレクトリからパッケージ化コマンドでZIPを作成できます。

```sh
python -B examples/sdk/replay-adoption-bundle.py
python -B examples/sdk/replay-adoption-bundle.py --live-tools
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip
```

収録済みのVST3トランスポートとマスターを同梱するには、2つの再生位置移動の検証が通過したマトリクスを、移動先のディレクトリから指定します。検証結果、ホスト収録、Pythonの再照合スクリプトがZIPに入ります。別の端末でも、同じコマンドで保存済みノート、波形、パケットの記録を独立に確認できます。

```sh
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip --host-seek-evidence HOST_SEEK_MATRIX
```

44.1 kHzのステレオ処理試験を同梱するには、生成した素材を `fixture/`、記録した識別情報は `hosts.json`、各トレースと同じフォルダーに置くPCMの組は `first/` あるいは `peer/`」利用 `callback.json` をトレースのファイル名にします。ホスト記録には、各ホストのビルド、保存済みプロジェクト、トレース、再生方式、共通のCLAPモジュールの識別情報を載せます。インストールしたPythonとnpmのSDKでマトリクスを実行し、検証済みの組をZIPに収録します。

```sh
python -B examples/sdk/check-sdk-adoption.py STEREO_MATRIX \
  --python-site PYTHON_SITE --npm NPM_PACKAGE --clap-stereo-processor-host-pair HOST_PAIR
python -B examples/sdk/check-sdk-adoption.py STEREO_MATRIX --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip \
  --stereo-sidechain-evidence STEREO_MATRIX
```

この証跡を含むZIPを通常どおり再照合すると、2つの処理区間の収録を確認し、同梱の両SDKで保存グラフを実行します。Windowsの音声デバイスとソフトウェア出力の区別はホスト記録に残ります。

Windows x64用のPackage C ABIプレビューを含める場合は、インストールしたDLL、独立したCサンプル、インポートライブラリ、ヘッダーを、共通のOSTFP引き継ぎ試験素材や第三者ライセンスの通知とともに準備します。受入ZIPの通常の検証でそれぞれのハッシュを照合します。Windows x64でネイティブサンプルを明示的に実行すると、外部素材5ケースと、任意素材の欠落・素材IDの重複の対照を照合できます。

```sh
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip --package-c-evidence PACKAGE_C_STAGE
python -B examples/sdk/replay-adoption-bundle.py --live-package-c
```

ネイティブ読込のCIでは、Windows・Linux・macOSで、インストール先を移したパッケージを使って独立したCサンプルをビルドします。それぞれのランナーで同じ外部素材5ケースと2つの対照を実行します。マトリクスで試験素材のSHA-256を照合し、各実行のABI版、OS、アーキテクチャ、Cサンプルの識別情報を記録します。

素材の復旧から編集レビューまでの判定を確認するには、リポジトリのルートで、インストール済みのCコンシューマーを指定してPythonの参照試験を実行します。

```sh
python -B examples/sdk/tools-editing/check_native_asset_edit_recovery.py PATH_TO_CHECK_OSTFP_PACKAGE_C
```

試験では、デモスコアの一時コピーに必須プリセットを追加します。欠落時と不一致時は、診断コード、対象、ポインター、原因が一致することを確認します。プリセットの照合に成功すると読み込みが可能になり、編集には依存関係のレビューが引き続き必要です。Toolへの要求とUndoの追加を防ぎ、アーカイブのバイト列を保持します。ネイティブリーダーの検証で3 OSの結果を比較します。

JavaScriptの参照実行環境を指定すると、統合ネイティブ受入試験でJavaScriptからも元のOSTFPを開き、必須素材の検査を繰り返し、保存済みWAVをPython出力とバイト単位で照合します。宣言版を記録していない従来のバージョン1の受入報告でも原本と判定を照合します。宣言版を記録した報告では、その版も一致する必要があります。

同じコマンドに、書き出した引き継ぎ素材とレビュー済みレポートのSHA-256を渡すと、プリセット復旧後の試聴を確認できます。CコンシューマーとPythonホストは同じ原本についてプリセットの欠落、不一致、照合成功の判定を比較します。素材が解決できない場合は試聴を拒否します。照合後に選択したWAVのハッシュはレビュー済みの値と一致する必要があります。古いレシートでは既存のWAVを保持します。JavaScriptの再現手順も同じ素材を独立して確認します。

```sh
python -B examples/sdk/tools-editing/check_native_asset_edit_recovery.py PATH_TO_CHECK_OSTFP_PACKAGE_C --retained-handoff HANDOFF_DIR --handoff-report-sha256 REPORT_SHA256
node examples/sdk/check-ostfp-handoff.mjs HANDOFF_DIR
```

復旧後の書き出しでは、前回の確認で得たOSTFP原本のSHA-256を指定します。受信側はホストが指定した素材を開く前に照合します。ZIPが変わった場合や必須プリセットの指定が取り消された場合は、書き出しを拒否して既存のWAVを保持します。

```sh
python -B examples/sdk/ostfp_handoff_preview.py SONG.ostfp RECEIPT.json NEW.wav --channel source --start-tick 0 --duration-ticks 960 --receipt-sha256 RECEIPT_SHA256 --expected-archive-sha256 ARCHIVE_SHA256 --external-preset PRESET.bin
```

Portable DSPの再現素材を使い、ネイティブリーダーの受入試験で、線形オートメーション付きの同じプロジェクトをプリセットの指定時、取り消し時、再指定時に確認します。素材を照合すると、Package Cは対象操作ごとの確認に進めることを返します。スクリプトホストはオフライン処理を検査し、再指定後に書き出した30,000フレームのWAVを最初のWAVとバイト単位で照合します。

ノートのベロシティを編集するときは、正確なCore出力をプレビューし、その識別情報と元のアーカイブの識別情報を記録します。ホストが編集範囲とプレビューを承認した後、利用を許可された外部素材のバイト列とレビュー済みスコアの識別情報を、対象版の書き込みAPIへ渡します。

```ts
const staged = await writeOstfpNoteVelocities(archive, archiveIdentity, limits, target, selection, changes, {
  candidate: true, externalAssets: assets, reviewedScore,
});
```

```python
staged = write_ostfp_note_velocities(
    archive, archive_identity, limits, track_id=track_id, clip_id=clip_id, selected_note_ids=selection,
    changes=changes, candidate=True, external_assets=assets, reviewed_score=reviewed_score,
)
```

この経路では、宣言されたすべての外部素材を呼び出し元が渡します。書き込みAPIはアーカイブ、素材、生成されたスコアを照合し、ホストの保存処理で使うバイト列を返します。外部参照と編集していないメンバーのバイト列は保持されます。ルーティングのみのProductionでは参照を更新し、不透明なManifest項目や追加レビューが必要な付随文書は拒否します。参照ホストの既定の提案前レビューは引き続き適用されます。

両方の参照ホストで2段階の操作ができます。最初の選択ファイルではモードを preview にします。ホストはチェックポイントを書き込まずに、プレビューしたスコアとそのSHA-256を記録します。スコアを確認したら、モードを preview-apply にして同じ選択を使い、承認したハッシュと提案ファイルを渡します。各コマンドには、作成済みの別々の出力フォルダを指定してください。

```sh
python examples/sdk/tools-editing/host.py --sqlite SONG.ostfp PREVIEW.json PREVIEW_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies
python examples/sdk/tools-editing/host.py --sqlite SONG.ostfp APPLY.json APPLY_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies --reviewed-score-sha256 SCORE_HASH --reviewed-proposal PREVIEW_OUTPUT/proposal.json
```

```sh
node examples/sdk/tools-editing/host.mjs SONG.ostfp PREVIEW.json PREVIEW_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies
node examples/sdk/tools-editing/host.mjs SONG.ostfp APPLY.json APPLY_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies --reviewed-score-sha256 SCORE_HASH --reviewed-proposal PREVIEW_OUTPUT/proposal.json
```

適用時は保存済みの提案を使い、スコアが承認したハッシュと一致することを確認します。PythonホストはSQLiteの改訂番号で保存とUndoを保護します。JavaScriptホストは作業ファイルを書き換える前に、ステージファイルを排他的に確保して作業ファイルのバイト列を比較します。そのファイルに対しては書込手順を統一し、DAWへの組み込みにはDAW側の改訂付きトランザクションを使います。受入試験ではホスト間で提案を交換し、保存されたOSTFPのバイト列を比較してスコアを再読込し、Undoを実行します。プレビューが変わった場合や保存が競合した場合は、新しい状態を保持します。 [受入試験](../../../../examples/sdk/tools-editing/test_preflight_project_edit.py)

Windows x64の実DAW試験で、素材復旧後にPythonホストが生成した出力を使い、承認したベロシティをMIDIテイクに反映しました。プレビューではテイクが変化せず、適用すると対象ノートのベロシティだけが変わりました。編集済みプロジェクトを再読込してMIDIのバイト列が一致しました。DAWのUndoで元のMIDIバイト列を復元し、復元したプロジェクトの再読込後も一致しました。競合編集の後に古い条件でUndoしようとすると、試験用ブリッジは拒否しました。SQLiteのOSTFP保存とDAWのMIDI編集は、ローカルのブリッジを通してそれぞれ検証しました。

配布候補を確認するには、Linux上でZIPを展開し、元のZIPと配布候補の `verification.json`を指定します。展開されたファイルを元のZIPと照合し、再照合結果を配布候補のnpm・Pythonパッケージのダイジェストに結び付けます。版番号が同じでもバイトが異なるパッケージは拒否します。

```sh
python -B examples/sdk/replay-adoption-bundle.py --bind-distribution ACCEPTANCE_ZIP VERIFICATION_JSON > bundle-replay.json
```

Append `--adoption-bundle ACCEPTANCE_ZIP bundle-replay.json` を、版の引数に続けて `verify_sdk_distribution_matrix.mjs` に渡すと、照合結果を版の再照合と一緒に記録できます。この追加検証では、保存した2種類の位置移動試験と、通常の能力照会、オフラインDSP、保存済みTools取引の再照合を確認します。版のビルドでは、ソースZIPに再照合スクリプト、パッケージ作成ツールとその入力が含まれることをチェックします。

<a id="replay-a-detached-portable-dsp-installation"></a>
###### 独立したPortable DSPインストールを再検証する

Portable DSPの受入試験ZIPには、対象環境用のインストール一式、Cヘッダー、CMakeのメタデータ、利用側のサンプル、SDKと共通のグラフ素材が入っています。同梱ライブラリを読み込んでABIと公開シンボルを調べ、44.1 kHzと48 kHzでゲイン・フィルター・ディレイ・サイドチェインのPCMを比較できます。CMakeの利用側サンプルで、古いABI、新しいABI、能力の不足、公開シンボルの不足、能力IDの重複をそれぞれ検証できます。検証の範囲はオフライン処理と読込時の事前確認です。

```sh
# Run from the extracted Portable DSP acceptance ZIP.
python -B examples/sdk/replay-portable-dsp-acceptance.py
# Build the ZIP from an installed prefix, from the repository.
python -B tools/package_portable_dsp_acceptance.py INSTALL_PREFIX INSTALLED_LIBRARY Portable-DSP-C-ABI-Acceptance.zip
# Replay the ZIP from a fresh extraction, including both CMake consumer checks.
python -B tools/verify_portable_dsp_acceptance.py Portable-DSP-C-ABI-Acceptance.zip
```

独立したC ABI適合試験パッケージには、コンプレッサーの時間検証も同梱します。同梱の共有ライブラリを指定し、44.1、48、96 kHzのステレオ出力を検証できます。ホストはアタック10 msとリリース20 msを各レートの整数フレーム数に換算し、20 msでカーブを変更します。各レートで一括処理と不均等な分割処理のFloat32バイトが一致し、全フレームがエンベロープの解析解と合うことを確認します。事前準備済みC ABIのオフライン試験です。

```sh
python -B consumer/test_portable_dsp_compressor.py INSTALLED_LIBRARY
```

CLAPサイドチェーンのプレビューは、アタック0 ms、リリース50 msです。参照ホストは20 msでしきい値を変え、30 msで検出入力を無音にします。44.1、48、96 kHzで一括コールバックと不均等なコールバックを比較し、全ステレオフレームをエンベロープの解析解で照合します。WindowsのDebugビルドでは、別のコマンドでコールバックのヒープとI/Oを計測でき、既知の操作を検出できることも確かめます。

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_timing.py CLAP_HOST SIDECHAIN_MODULE
CLAP_HOST SIDECHAIN_MODULE --sidechain-process-check 48000 256
```

独立ホスト試験を再現するには、生成したステレオの主入力WAVとモノの検出入力WAVを48 kHzでプロジェクトのフレーム0に配置します。検出入力はサイドチェーンにだけ送ります。比率を3:1に設定し、しきい値をフレーム10560で -12 から -24 dBFS に段階的に切り替えます。OSTF_CLAP_NOTE_TRACE_DIR を指定し、OSTF_CLAP_CALLBACK_TIMING、OSTF_CLAP_CALLBACK_PCM、OSTF_CLAP_PARAMETER_TRACE を有効にします。フレーム14400まで再生し、保存したセッションを別プロセスで開き直して再収録します。検証器はホストの再生位置とパラメーターイベントを読み、フレーム11040で検出入力が無音になった後も含めて、Float32 PCMとリリースの解析解を照合します。

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --prepare FIXTURE_DIRECTORY
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace FIRST_TRACE.json --reopened REOPENED_TRACE.json
```

別レートの試験素材を生成して検証するときは、両方のコマンドに --rate 44100 または --rate 96000 を指定します。秒単位の位置は共通です。比較区間は150〜300 ms、しきい値の変更は220 ms、検出入力が無音になるのは230 msです。フレーム0からオフラインで書き出したステレオFloat32 WAVを --rendered-wav に渡すと、同じ区間をコールバックPCMとバイト単位で照合します。指定レートはコールバックで実測したレートと一致する必要があります。

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --prepare FIXTURE_44100 --rate 44100
python -B examples/sdk/check-clap-sidechain-automation-capture.py --rate 44100 --trace RENDER_TRACE.json --reopened REOPENED_RENDER_TRACE.json --rendered-wav RENDER.wav
```

同じ実測レートの第2の受信ホストを比較するには --peer-trace を指定します。CLAPに渡すしきい値の単位はdBFSです。正規化した操作値を使うホストでは、プラグインに届いた値を照合してください。96 kHzで実測した2ホストのオフライン書き出しは144フレームと1024フレームのブロックを使い、いずれもプロジェクトのフレーム21120で変更を伝えました。比較区間のステレオ14,400フレームはバイト単位で一致しました。第2のホストで無音デバイスを使用した別の再生では512フレーム単位で同じPCMが得られました。

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --rate 96000 --trace FIRST_HOST.json --reopened REOPENED_TRACE.json --peer-trace SECOND_HOST.json
```

48 kHzで8秒の連続再生を検証するには --rate 48000 と --cycles 8 を指定します。毎秒の境界から220 ms後にしきい値を切り替え、次の秒の境界で -12 dBFS に戻します。生成した検出入力は、各境界から230 ms後に無音になります。フレーム0からの全区間を照合し、リリースと次の立ち上がりも確認します。結果にはイベントのオフセット、コールバックの最大実測時間、ブロック周期を超えた実測回数を出力します。

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --prepare SUSTAINED_FIXTURE --rate 48000 --cycles 8
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace FIRST_TRACE.json --reopened REOPENED_TRACE.json --rate 48000 --cycles 8
```

同じ再生を独立して収録したWindowsの待ち観測JSONを --wait-samples に渡します。検証器はPCM照合で選んだコールバックと同じ区間を使い、プロセスとQPCの周波数を照合します。記録されたスレッドで、観測の全区間がコールバック内に収まる場合だけ帰属させます。再生の停止後にPCM収録が上限に達しても、再生区間が完全なら照合できます。再生中の欠落や一部しか残っていないコールバックは拒否されます。

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace TRACE_WITH_QPC.json --cycles 8 --wait-samples WINDOWS_WAIT_SAMPLES.json
```

同じ再生をイベントで検証するには、正規化したWindowsカーネルのスケジューラー待ちとファイル読み取りを --kernel-events に渡します。両方の正の対照、選択した全コールバックスレッドの完全な記録範囲、イベント欠落ゼロが必要です。該当するプロジェクトフレームとイベント入力のSHA-256を返します。観測したイベントの範囲を超えるリアルタイム実行は別途検証が必要です。

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace TRACE_WITH_QPC.json --cycles 8 --kernel-events NORMALIZED_KERNEL.json
```

新規収録では、record_windows_kernel_playback.py が出力したJSONを --raw-kernel に渡します。収録したプロセスと時刻範囲、コールバックと対照試験のスレッドから対象範囲を決めます。同じプロセスに属することを確認済みのバックグラウンドスレッドは --observe-thread で追加できます。生入力のハッシュを結果に残します。カーネル収録にはWindowsでWPRのシステムイベント収集を許可されたアカウントを使います。

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace TRACE_WITH_QPC.json --cycles 8 --raw-kernel RAW_KERNEL.json
```

Windows x64の無音デバイスで2回測定しました。各回750コールバックはブロック周期内で、再読込前後でステレオ384,000フレームすべてのPCMが一致しました。コールバックスレッドのDebug CRTで観測した確保・解放は0件でした。計測区間中、ホストプロセス全体ではその他のI/Oを19件と45件観測しました。どのスレッドで生じたか、処理を待たせたかは別途測定が必要です。

96 kHzの実測結果はコールバック収録ZIPから再検証できます。コールバック収録5件とFloat32書き出し4件を収めています。コマンドは別途取得したZIPのSHA-256、イベント位置、比較区間のPCMを照合します。記録には元のホストビルド、プラグイン、プロジェクトの識別情報が入っています。ZIPの収録データだけで再検証できます。

```sh
python -B examples/sdk/replay-clap-sidechain-automation-bundle.py examples/sdk/fixtures/clap-sidechain-automation-captures.zip --expected-sha256 973a44bc2821b0f0e0c1afb248221f06721d2b6db5fc56976a987314b44a995f
```

[コールバック収録ZIP](../../../../examples/sdk/fixtures/clap-sidechain-automation-captures.zip)

独立したWindowsホストでは、初回再生と再読込後の両方で、144フレームのコールバック内のオフセット48に段差が届きました。比較したステレオ7,200フレームはバイト単位で一致しました。再読込後に測定したDSP区間では、コールバックスレッドのDebug CRTの確保・解放とプロセスのI/O操作は0件でした。トレース収集処理、カーネル待機、より長時間の再生は別途測定が必要です。

SDKの配布ワークフローはLinux、macOS、WindowsでこのZIPを個別に作成・検証します。成功したジョブはZIPを保存し、SHA-256、確認したランタイムの機能一覧、CTestの結果を記録します。対象は展開先のC ABI、オフラインPCM、非互換入力の拒否です。リアルタイムホストの検証結果は別途記録します。

比較ジョブは同じソースを使った3つのOSの検証記録を必要とします。各ZIPと再実行記録の対応を確認し、試験素材のハッシュ、公開Cシンボル名、能力ID、ABI版、オフラインPCM、拒否結果を照合します。アーキテクチャとライブラリのハッシュはOSごとに記録します。

Windowsの別の参照ホストでも、共有Debug CRTを使って密なゲイン変更を試験しました。48 kHzで256フレームと480フレームのブロックごとに30,000フレームを検証しました。割り当て・解放・読み込みを校正で検出し、処理区間ではDebug CRTの割り当て・解放とプロセスのI/Oカウンターの増分はいずれもゼロでした。

```sh
portable_dsp_clap_test portable_dsp_gain_clap.clap --gain-dense-process-check 48000 256
portable_dsp_clap_test portable_dsp_gain_clap.clap --gain-dense-process-check 48000 480
```

<a id="export-a-retained-window-placed-later-in-the-score"></a>
#### 譜面の途中に配置された代替音声を書き出す

オフセット付きの素材では、代替音声をSource Tick 240に配置し、Tick 480のテンポ変更を保持します。元入力と代替音声には異なる非ゼロの開始フレームを設定しています。受け側は保存済みリージョンの範囲を読んでレンダーし、出力を代替音声の指定範囲だけと比較します。メンバー全体を書き出す場合は元のWAVバイト列を保持します。切り出す場合は選んだサンプルからPCM16 WAVを作成し、OSTFP内のメンバーはそのまま保持します。

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-offset-replay.ostfp artifacts/handoff-replay/portable-offset-replay-report.json artifacts/handoff-replay/offset.wav --channel source --start-tick 240 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/offset.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/offset.wav artifacts/handoff-replay/offset.json artifacts/handoff-replay/portable-offset-replay.ostfp
```

<a id="check-the-retained-waveform-with-an-independent-windows-media-reader"></a>
#### Windowsのメディア読み取り機能で代替WAVを照合

任意のWindows検証プログラムは、Media FoundationのSource Readerで書き出したWAVを開きます。元の形式がモノラル48 kHz PCM16であることを確認し、フォーマット変換を無効にして、メディア時刻0からストリーム終端までのPCMを取得します。受入試験では提供されたWAVをOSTFPに紐付いた代替音声と照合し、OSの読み取り結果を期待バイト列と比較します。譜面上のTick境界、代替音声のフレーム範囲、遅延補償を反映したグラフ出力の範囲を記録します。音声デバイスを開かずにオフラインのファイル読み取りを測定する試験です。 [Media FoundationのSource Reader](https://learn.microsoft.com/en-us/windows/win32/medfound/processing-media-data-with-the-source-reader)

```bat
cl /nologo /std:c++17 /EHsc /W4 /WX /O2 examples\sdk\windows-media-foundation-wav.cpp /Foartifacts\media-reader.obj /Feartifacts\media-reader.exe mfplat.lib mfreadwrite.lib mfuuid.lib ole32.lib
python examples/sdk/check-retained-wav-native-reader.py artifacts/media-reader.exe artifacts/handoff-replay/portable-tempo-replay.ostfp artifacts/handoff-replay/portable-tempo-replay-report.json artifacts/handoff-replay/tempo.wav artifacts/tempo-media-observation
```

必須の受入記録を含むOSTFPでは、ネイティブリーダーの検証に --expected-archive-sha256 と --receipt-sha256 を指定します。参照ホストが付随文書と対象音声を照合したうえで、検証済みWAVをネイティブデコーダーに渡します。読込の観測には照合した付随文書の識別情報が残ります。PCMが一致する場合も、DAWprojectの変換レポートは同じ付随文書を示す必要があります。

保存済みレンダーが参照するProductionのオーディオリージョンがすべてミュートされている場合、未採用のコンプに所属していても試聴候補はありません。ミュートされていない採用コンプは、追加確認が必要な候補として残り得ます。試験したケースではPackage C・Python・JavaScriptの判定が一致しました。テイクグループの選択全体はエディション対応リーダーが検査します。

Package C ABI 1の開封レポートは、検証済みのProduction SessionとPortable DSPから範囲内の保持レンダー候補をすべて特定できた場合に retainedAudioCandidates を返します。候補ID、デバイスID、グラフID、紐付けた音声素材ID、保存リージョンIDを確認できます。テイクグループへの所属とミュートが整合する場合、保存時に採用されたコンプの実体化済み出力も保存リージョンIDに含みます。所属を確定できない場合や未知のプロファイルではこの項目が省略されることがあります。コンプ区間の時刻やVisitごとの上書きはエディション対応リーダーで確認します。試聴の可否は操作ステータスで判断します。

開封時の検査では、保存済みテイクグループの所属を確定できず、保持レンダー候補一覧を省略した理由を確認できます。重複参照は conflicting-region、参照先リージョンの欠落は missing-region、採用コンプの欠落は missing-active-comp、グループの所属先として使えないチャンネルは invalid-take-group-channel を返します。所見には照合済みProduction文書のパス、参照のJSON Pointer、リージョンまたはテイクグループのIDが入ります。エディションの読込とレンダーにはそれぞれ別の検査があります。

リージョンの重複参照、所属チャンネルの不一致、保存済み選択とミュート設定の矛盾には conflicting-region を返します。診断の位置は、該当する参照またはリージョンの mute フィールドです。

保持レンダーが参照するリージョンの mute が欠落しているか真偽値でない場合、C・Python・JavaScriptは同じProductionメンバー、項目、リージョンIDで SDK.INVALID_MANIFEST を返します。エディション読込、編集、試聴、レンダーはブロックされます。検証済みのスコア概要とOSTFP原本は利用できます。

WindowsのPython参照ホストは、出力と同じドライブにOSTFPを一時保存し、既存ファイルを上書きしない移動で確定します。JavaScriptの受け渡し例では、明示的に指定したPythonリーダーを使ってWAVを同じ方法で保存できます。どちらもexFATで利用できます。Pythonリーダーを指定しないJavaScript実行では、ハードリンクを使います。

<a id="hand-the-retained-region-to-a-dawproject-timeline"></a>
#### 代替音声をDAWprojectのタイムラインへ渡す

別のWindows x64試験では、Transit 0.7.6のヌルオーディオ環境で今回のDAWprojectを直接開いた。クリップを12,000〜42,000フレームから0〜30,000フレームへ移動し、Undoで元の位置に戻した。保存したプロジェクトを別プロセスで再読込した。48 kHzの保存済みモノラル素材は参照PCMと一致し、ステレオ書き出しは想定の-3 dB適用後に左右とも最大誤差1.12e-8以内だった。

必須の受入記録付きの出力を、Windowsの独立DAW 2実装で過去に収録したDAWprojectと照合した。Applicationの版だけを比較から除くと、WAV、配置、ルーティングが一致した。既存の保存・再読込の証跡を再検証し、48 kHzの12,000〜42,000フレームを確認した。

参照用の受入記録が必須のOSTFPでは、DAWprojectのプレビューと書き出しの両方に --expected-archive-sha256 と --receipt-sha256 を指定します。レビューは文書を特定し、元のOSTFPに残ることを記録します。検証済みのDAWprojectは同じ音声と絶対フレーム範囲を保持します。

この例は、照合済みの代替音声クリップを1つ含むDAWproject ZIPを出力します。Source Tickから導いたフレーム位置を秒で指定し、照合済みのPCM16 WAVを同梱します。元のOSTFPは別途保持します。省略したミュート済みの元経路、ネイティブデバイスとプリセット、Scoreとテンポマップをレポートに記録します。クリップはテンポ変更をまたいでも元の絶対位置に配置されます。

```sh
python examples/sdk/export-retained-dawproject.py artifacts/handoff-replay/portable-offset-replay.ostfp artifacts/handoff-replay/portable-offset-replay-report.json artifacts/retained-offset.dawproject
```

必須プリセット付きのオフセット試験素材も同じ時刻に配置される。アクセスを許可したプリセットと、信頼済みの報告書のハッシュを渡す。プリセットが欠落または不一致の場合は書き出しを止める。報告書には照合済みのプリセットを記録し、DAWprojectには代替クリップとそのWAVを格納する。同じ出力先に再度書き出しても、既存ファイルを保持する。

必須プリセット付きの直線ゲインの試験素材にも、同じ書き出しと受入手順を使えます。書き出し時に保存されたオートメーションを適用してPCMを照合し、音声に反映したレーンのIDと、編集用オートメーションを省略したことを報告に記録します。元のレーンとプリセット参照はOSTFPから復元できます。ネイティブ音声リーダーと受け取り側の検証ツールは、レーンIDとプリセットの両方を照合します。

保存前に変換内容を確認します。プレビューには移行先のクリップと音声、元のOSTFPに残る項目、レンダーに反映済みのオートメーションが表示されます。省略項目ごとにメンバーのパスとJSON Pointerを返します。書き出し時にプレビューのハッシュを指定すると、確認済みの入力や出力が変わった場合に拒否します。プレビューを conversion-review.json として保存すると、受入記録と一緒に再検証できます。

```sh
python examples/sdk/export-retained-dawproject.py SOURCE.ostfp RECEIPT.json --external-preset PRESET --preview > conversion-review.json
python examples/sdk/export-retained-dawproject.py SOURCE.ostfp RECEIPT.json OUTPUT.dawproject --external-preset PRESET --review-sha256 REVIEW_SHA256
```

```sh
python examples/sdk/export-retained-dawproject.py artifacts/handoff-replay/portable-offset-required-preset.ostfp artifacts/handoff-replay/portable-offset-required-preset-report.json artifacts/required-offset.dawproject --external-preset artifacts/handoff-replay/external-preset.bin --receipt-sha256 EXPECTED_RECEIPT_SHA256
```

受け取り側DAWの試験では、ネイティブWAVリーダーの照合にも必須プリセットを渡す。受け取り側の検査にはDAWprojectの書き出し報告書を指定する。元のOSTFP、引き継ぎ報告書、WAV、PCM、プリセットの識別値を比較するため、同じ音を持つ別のOSTFPの記録をこの測定結果に流用できない。

```sh
python examples/sdk/check-retained-wav-native-reader.py READER REQUIRED_OSTFP HANDOFF_RECEIPT WAV SOURCE_OBSERVATION_DIR --external-preset PRESET
python examples/sdk/check-retained-dawproject-capture.py DAWPROJECT TIMELINE_JSON SOURCE_OBSERVATION_DIR/report.json SAVED_PROJECT EXPORT_WAV --export-start-frame 0 --host-build HOST --receiving-timeline RECEIVING_TIMELINE --handoff-report DAWPROJECT_EXPORT_REPORT --float-render-gain-db -3 --float-render-channel left
```

直接読み込みの試験をオフラインで再検証するには、下記のファイル名で記録をそろえます。音声リーダーの報告には読み込み前のWAVが記録され、受信側のタイムラインには読み込み、移動、Undo、再読込が記録されます。保存メディアはホストがコピーしたモノラルFloat32ファイルです。再読込後のWAVはフレーム0から書き出したステレオFloat32のミックスで、各チャンネルの経路ゲインは−3 dBです。検証ツールはDAWprojectを再生成し、ホストを起動せずに保存済みの記録を照合します。

異なる録音構成では音声プロファイルを指定します。ゲイン一覧には、比較前に確定したFloat32出力のチャンネルごとのゲインを入れます。PCM16のミックスダウンでは一覧を空にすると、モノラルPCMの完全一致を確認します。再検証時に旧形式のトラック参照を正規化した場合も、ホストが開いたファイルは元のDAWprojectのハッシュで識別します。

```json
{"mediaEncoding":"pcm16","mixdownEncoding":"float32","gainsDb":[-3]}
```

```text
source.ostfp              preset.bin
receipt.json              handoff.dawproject
export.json               project-timeline.json
source-reader.json        receiving-timeline.json
saved.project             saved-media.wav
reopened.wav              audio-profile.json (optional)
```

```sh
python examples/sdk/check-retained-dawproject-evidence.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --retained-dawproject-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

照合済みOSTFPから受入証拠を再検証する場合は、事前に確認したハッシュを --expected-archive-sha256 と --receipt-sha256 の両方に指定します。検証ツールがDAWprojectを再生成し、DAWの保存素材、Undoと再読込の観測、ミックス書き出しを照合します。この経路では source-reader.json は任意です。検証結果には照合済みOSTFPと受入記録を使って再検証したことが表示されます。

照合済みの受入証拠を適合マトリクスに含める場合は、--retained-dawproject-evidence とともに --retained-dawproject-review ARCHIVE_SHA256 RECEIPT_SHA256 を指定します。マトリクスは2つのハッシュを検証結果と一緒に保持し、--verify でも同じ値を使います。ネイティブリーダーの観測を含む既存の証拠は従来のコマンドで収録・再検証できます。

2つのホストを比較するには、受け取り側の記録をもう1件指定します。両方が同じOSTFP、受領記録、内蔵WAV、現行形式に揃えた配置を指している必要があります。片方が旧形式を使った場合も、結果には各ホストが実際に開いたDAWprojectのハッシュが出ます。旧配置で読み込みが拒否された記録も、成功した記録と一緒に保存します。

```sh
python examples/sdk/check-retained-dawproject-evidence.py PRIMARY --peer PEER
python examples/sdk/check-sdk-adoption.py MATRIX --retained-dawproject-evidence PRIMARY --retained-dawproject-peer PEER
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

書き出し記録には、スコア、制作文書、DSPグラフ、元の入力、エフェクト設定、保存済みWAVのSHA-256とバイト数が入ります。受信記録の検査では、元のOSTFPと照合記録からこれらの識別情報を再計算し、保存済みプロジェクトと録音PCMも照合します。ネイティブの読み取り報告だけで検査した場合、レンダー元の照合は保留になります。再検証時には、保存済みDAWprojectに記録された書き出し側の版を使います。

保存した照合記録を使うと、別のプロセスで受信側プロジェクトの検証をやり直せます。別途確認した元のOSTFPと照合記録のSHA-256を指定します。保存した照合記録は、DAWの保存ファイル、保存済み音声、ミックスダウン、原本を特定します。プロジェクトに添えて保管し、別の保存ファイルを使う場合は改めて検証します。

```sh
python examples/sdk/check-retained-dawproject-evidence.py PRIMARY --expected-archive-sha256 ARCHIVE_SHA --receipt-sha256 RECEIPT_SHA --save-binding BINDING.json
python examples/sdk/check-retained-dawproject-evidence.py PRIMARY --expected-archive-sha256 ARCHIVE_SHA --receipt-sha256 RECEIPT_SHA --reopen-binding BINDING.json
```

DAWの保存ファイルを差し替えるときは、新しい検証記録に加えて、以前の検証ディレクトリと照合記録を指定します。受信側は前後の保存ファイルと以前の照合記録を確認します。原本、レンダー元の識別情報、サンプルレート、クリップのフレーム範囲は一致が必要です。ミックスダウンはそれぞれの音声プロファイルに従って検査するため、DAWの保存ファイルやミックスダウンのバイト列は異なる場合があります。

```sh
python examples/sdk/check-retained-dawproject-evidence.py NEW --expected-archive-sha256 ARCHIVE_SHA --receipt-sha256 RECEIPT_SHA --save-binding NEW-BINDING.json --previous-save PRIMARY BINDING.json
```

DAW内で編集して再保存する場合は、以前のプロジェクトを開いた時点、編集直後、新しい保存ファイルを再読込した時点で対象クリップの位置を記録します。受信タイムラインの inputMode に native-resave を指定し、以前のDAW保存のダイジェストを previousSavedHostProjectSha256 に入れます。ステージは open、edit、reopen の順に記録します。上のコマンドに前の検証記録と照合記録を渡すと、新しい照合記録を書き出す前に前の保存を検査します。

DAWで対象クリップを移動して再保存すると、HANDOFF_CLIP_RANGE_CHANGED が変更を検出したステージとフレーム範囲の項目を示します。申告した範囲が一致していても、再読込後のミックスダウンが異なる場合は HANDOFF_RENDER_CHANGED が最初に異なるタイムラインのフレームを示します。以前の照合記録を保管し、Undoで承認した位置に戻して再保存・再読込します。以前の照合記録を再度渡し、新しい保存と音声を照合します。

DAWに取り出したWAVを渡す場合は、inputMode を audio-media にし、実際に取り込んだWAVのSHA-256を inputWaveSha256 に記録します。import、place、undo、redo、reopen の順に記録します。検証では、取り込んだWAVをDAWproject内のWAVと照合してから、配置とミックスダウンを確認します。以後のDAW内での編集と再保存には、最初に検証した照合記録を使います。

Python SDKをインストールし、リポジトリの基準ファイルを展開して受入試験を実行します。試験は作業用ディレクトリに受信プロジェクトの試験データを作成します。必須プリセットの欠落と不一致、復旧、クリップ移動、Undo、新しい照合記録の再読込を、元のOSTFPとPCMを使って確認します。受信プロジェクトには試験用に作成したデータを使います。SDKの事前検査、DSPの再実行、照合は実際に行います。

```sh
python tools/bootstrap_baseline.py
python -B examples/sdk/test_ostfp_handoff_preview.py RetainedPreviewTests.test_retained_binding_replay_recovers_required_preset_and_undo
```

書き出しでは、トラック参照をアレンジメントのLanesに置き、その下にクリップ一覧を保存します。スキーマ検証とブラウザー検証は、トラック参照がClipsにある以前のファイルも読み込めます。どちらの構造でも、内蔵WAVとクリップの絶対位置・長さは同じです。

以前の単一リージョンの例で受信側がクリップを省略する場合、変換例はトラック参照をClipsから親のLanesへ移します。保存したタイムラインとOSTFP音声の観測記録を照合してから、新しいアーカイブを書き出します。内蔵WAV、メタデータ、クリップの配置は保持されます。既に現行の配置なら、アーカイブをバイト単位でそのままコピーします。Windowsの受信DAWでは、変換済みの配置を開き、Undoで位置を復元し、ネイティブ保存と再読込後も照合済み波形を再現しました。直接読み込みは、それまでのセッションが44.1 kHzでも48 kHzで開きます。

```sh
python examples/sdk/upgrade-retained-dawproject.py LEGACY.dawproject REOPENED.json NATIVE_READER.json UPGRADED.dawproject
```

例の検査器と上流のProject・MetaDataスキーマを使ってアーカイブを開き直します。クリップの境界、マスターへ向かう唯一の代替音声経路、同梱WAVの識別情報を確認します。対応DAWへの読み込み・再生は別途記録が必要です。 [DAWprojectの形式とスキーマ](https://github.com/bitwig/dawproject#format-specification)

```powershell
./examples/sdk/check-retained-dawproject.ps1 -Project artifacts/retained-offset.dawproject -ProjectSchema Project.xsd -MetadataSchema MetaData.xsd -ReferenceWave artifacts/handoff-replay/offset.wav -FirstFrame 12000 -EndFrame 42000
```

<a id="render-the-saved-dawproject-clip-in-a-browser"></a>
#### 保存したDAWprojectのクリップをブラウザーでレンダー

任意のChromium試験は、DAWprojectのXMLと同梱WAVを開き直します。Web Audioで音声をデコードし、保存済みの経路とクリップの時刻に従って配置します。クリップ内の各サンプルを最も近いPCM16値に戻して比較し、前後に音がないことを確認します。PCM16へ戻す前のFloat32の最大差も記録します。ローカル試験サーバーはループバックだけで待ち受けます。 [Web Audioのオフラインレンダー](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/startRendering)

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE artifacts/retained-offset.dawproject artifacts/offset-media-observation/report.json artifacts/offset-web-audio
```

出力レートを指定すると、受信ブラウザーでのリサンプリングを試験できます。受信処理の前に、元の48 kHz WAVとPCMのハッシュを確認します。この例では開始位置が出力の整数フレームに合うことを要求し、終端は完全なフレームだけを含むように切り捨てます。変換後のFloat32バッファーと配置後の音声を照合し、前後の無音も確認します。WindowsのChromiumでは、元の12000〜42000フレームが44.1 kHzの11025〜38587フレームに対応しました。終端は出力の半フレームだけ早まりました。これはオフライン受信側の方針で、保存済みアーカイブと内蔵WAVは元のレートを保持します。

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE artifacts/retained-offset.dawproject artifacts/offset-media-observation/report.json artifacts/offset-web-audio-44100 --output-rate 44100
```

もう一つの受信経路で照合するには、Web Audioの例を --pcm16-window 付きで実行します。フレーム0から2秒をレンダーし、最も近い整数に丸め、中間値は偶数に丸めて、PCM16の mixdown.wav と clip.wav を出力します。--output-rate 44100 の場合は、元のチェックポイントに対して --end-rounding down で照合します。Windows x64での実測では、48 kHzの [12000,42000) が末尾なしの [11025,38587) に対応しました。DAWの例では [11025,38588) と41フレームの末尾を観測しました。それぞれの受信側が変換した音声を基準に再生結果を照合します。

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE PROJECT.dawproject SOURCE_OBSERVATION.json WEB_CAPTURE --output-rate 44100 --pcm16-window
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json WEB_CAPTURE/mixdown.wav --expected-checkpoint-sha256 CHECKPOINT_SHA256 --converted-media WEB_CAPTURE/clip.wav --expected-converted-sha256 CLIP_SHA256 --end-rounding down
```

別のPCで保存済みDAWprojectを検証するには、プロジェクト、PCM報告書、チェックポイントの信頼できるSHA-256を指定します。受け取り側はプロジェクトを開く前に照合し、オフライン出力を同じOSTFPの確認済みPCMウィンドウと比較します。結果は reviewedWindow に記録されます。

受け取り側はブラウザー起動前に、報告書とチェックポイントのハッシュ、元のOSTFPの識別情報、素材のサンプルレートとクリップの配置範囲を照合します。不一致の場合は対象項目を示す診断を返し、出力ディレクトリを作りません。レンダーしたPCMの比較時に報告書を再照合します。

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE PROJECT.dawproject SOURCE_OBSERVATION.json VERIFIED_CAPTURE --output-rate 44100 --pcm16-window --reviewed-window WINDOW.json --expected-project-sha256 PROJECT_SHA256 --expected-window-report-sha256 WINDOW_SHA256 --expected-checkpoint-sha256 CHECKPOINT_SHA256
```

参照例は、原本のOSTFPと明示的に指定された素材を照合してから、新規OSTFPを書き出します。ZIP内の各ファイルはバイト単位で保持し、Manifestの外部参照も保持します。受け取り側には検査用に保存後の opening.originalIdentity.sha256 を渡します。受け取り側は自分で承認したローカル素材を指定して再検査します。プリセットが一致しない場合や保存先が既にある場合は、原本と以前の保存内容が保持されます。

```sh
python examples/sdk/repack-reviewed-ostfp.py SOURCE.ostfp SAVED.ostfp --expected-archive-sha256 SOURCE_SHA256 --external-asset required-preset PRESET.bin
```

--native-reader PACKAGE_C_CONSUMER を追加すると、同じ保存バイト列と承認済み素材をPackage Cの参照コンシューマーでも照合できます。レポートにはネイティブ側とEdition検証の判定を記録します。Package Cが付随文書の検証を求めた場合は、スクリプト側が同じアーカイブと素材の範囲限定Edition検証を完了したときに保存します。試聴、レンダー、リアルタイム実行には個別の検査が必要です。

--dawproject を指定すると、照合済みの外部音声リージョンを新しい受け取り用プロジェクトに書き出せます。許可された切り出し範囲を保存済みの位置に配置します。結果には新しいDAWprojectと切り出したWAVのSHA-256が含まれます。別のプロセスで保存済みセッションを開き直し、各WAVを --render で比較すると配置と無音区間を確認できます。他のトラック、デバイス、設定は元のOSTFPで保持します。

```sh
python examples/sdk/place-external-ostfp-audio.py SAVED.ostfp ARCHIVE_SHA256 SOURCE.wav PRESET.bin --dawproject RECEIVED.dawproject
```

Windows x64のTransit 0.7.6は同じDAWprojectを直接開けました。移動後のUndoでフレーム12,000から23,999の配置が戻りました。初回と別プロセスで開き直したFloat32出力は全36,000フレームで一致しました。パン則を考慮した期待値との差は各チャンネルで最大2.5e-8でした。

移動したセッションを開く前に、ミックス前の保存用WAVを --native-media で指定します。参照ツールは48 kHzモノラルのPCM16またはFloat32サンプルを、承認済みOSTFP音声の切り出し範囲と厳密に照合します。ファイルの欠落、サンプルの変更、フレーム数の違いを検出した場合は、新しいDAWprojectを書き出す前に診断を返します。

```sh
python examples/sdk/place-external-ostfp-audio.py SAVED.ostfp ARCHIVE_SHA256 SOURCE.wav PRESET.bin --native-media SAVED_REGION.wav
```

<a id="compare-a-wav-export-from-a-receiving-daw"></a>
#### 受け側DAWで書き出したWAVを照合

受け側のDAWで保存済みプロジェクトを開き直し、クリップの前後に無音を含めてモノラル48 kHz PCM16として書き出します。書き出し開始位置の絶対フレームを指定します。検査器はDAWprojectアーカイブ、再読込レポート、元のOSTFPの観測記録を照合し、最初に異なる絶対フレームを報告します。保存済みプロジェクトのハッシュと作業者が申告したホスト情報も記録します。

```sh
python examples/sdk/check-retained-dawproject-capture.py artifacts/retained-offset.dawproject REOPENED_TIMELINE.json OSTFP_MEDIA_OBSERVATION.json SAVED_DAW_PROJECT EXPORT.wav --export-start-frame 0 --host-build "Host version, OS and architecture"
```

浮動小数点のミックスやステムを照合する場合は、モノラル48 kHzのIEEE Float32 WAVを書き出します。--float-render-gain-dbには、比較前に配線から確定したゲインをdBで指定します。元のタイムライン位置で、ゲインを適用した参照波形とフルスケールの1e-7以内で一致することを確かめます。クリップ外は完全に無音である必要があります。JSONにはゲイン、最大誤差、許容差、最初に不一致になったフレームが入ります。サンプルの完全一致には既定のPCM16試験を使います。

ステレオのFloat32ミックスは、--float-render-channel leftまたは--float-render-channel rightで照合できます。左右それぞれを照合するには2回実行します。結果は元のインターリーブWAVに紐付き、照合したチャンネルが記録されます。

連続したデジタル再生を検証するには、保存済みの受信プロジェクトを開いてWASAPIのプロセス収録を行います。同じ範囲をステレオFloat32 WAVに書き出し、収録の前置無音や識別できる発音を使って、書き出しの開始位置に対応する収録フレームを特定します。再生オプションの第3引数にそのフレームを指定します。まず書き出しの両チャンネルを代替素材と指定ゲインに照らして確認し、次に同じ範囲の収録をステレオ書き出しと照合します。測定範囲は選択した機器へ送られる受信プロセスの出力です。アナログ出力とプラグインコールバックの安全性には別の測定が必要です。

```sh
WASAPI_PROBE --capture-process PROCESS_ID LOOPBACK.f32le > CAPTURE.json
python examples/sdk/check-retained-dawproject-capture.py PROJECT.dawproject REOPENED.json NATIVE_READER.json SAVED_PROJECT EXPORT.wav --export-start-frame 0 --host-build "Host version, OS and architecture" --float-render-gain-db -3 --process-playback LOOPBACK.f32le CAPTURE.json CAPTURE_START_FRAME
```

異なるレートでのDAW試験では、プロセス収録コマンドの最後に44100を指定し、その収録をレート変換用の照合ツールに渡します。収録形式とプロジェクトの書き出しレートは一致している必要があります。44.1 kHzで連続して収録できても、オフラインの書き出しと差が出ることがあります。Windowsで調べた中で最も近い整数フレームの位置でも、最大絶対誤差は約0.00116でした。照合結果には最初に差が出たフレームが表示され、保存・Undo・再読込後のオフライン結果は別途確認できます。

既知のマーカーを、同じレートで出力・収録してWindowsの経路をDAWから分けて調べます。試験機の既定出力は48 kHzでミックスされていました。48 kHzのマーカーは96,000フレームすべてが一致しました。44.1 kHzのクライアントではWASAPIが共有モードのレート変換を報告しました。送信したサンプルは一致しましたが、収録したマーカーには差が出ました。不一致時は収録を残し、最初に異なったサンプルを示して失敗を返します。この対照ではWindowsの経路だけでもPCMが変わることを確認できます。DAW自身が交渉した出力形式は別途観測します。

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_PROBE DSP_DLL MARKER_OUTPUT --sample-rate 44100
```

```sh
WASAPI_PROBE --capture-process PROCESS_ID LOOPBACK.f32le 44100 > CAPTURE.json
python examples/sdk/check-retained-rate-conversion.py PROJECT.dawproject REOPENED.json NATIVE_READER.json SAVED_PROJECT CONVERTED.wav BEFORE.wav UNDONE.wav REOPENED.wav --output-rate 44100 --end-rounding up --export-origin 0 --stereo-gain 0.7079457843841379 --host-build "Host version, OS and architecture" --converter "Receiver import" --process-playback LOOPBACK.f32le CAPTURE.json CAPTURE_START_FRAME
```

<a id="check-the-receiving-applications-placement-and-undo"></a>
#### 受け側アプリでの配置とUndoを照合

DAWで異なるレートを検証するには、照合済みの元WAVを受信レートのプロジェクトに取り込みます。DAWが変換したモノラルFloat32素材を保持し、ネイティブプロジェクトを保存します。保存前、Undo後、再読込後のステレオFloat32をそれぞれ書き出します。受信ホストで確認したルーティングのゲインを使います。この例は各書き出しの両チャンネルを変換済み素材と照合し、前後の無音と3段階のPCM完全一致を確認します。終端の丸めは受信側で採用した方式を指定します。この比較は変換済み音声の配置と再生を測定します。変換品質や別の変換器との同等性は個別の測定が必要です。

```sh
python examples/sdk/check-retained-rate-conversion.py PROJECT.dawproject REOPENED.json NATIVE_READER.json SAVED_PROJECT CONVERTED.wav BEFORE.wav UNDONE.wav REOPENED.wav --output-rate 44100 --end-rounding up --export-origin 0 --stereo-gain 0.7079457843841379 --host-build "Host version, OS and architecture" --converter "Native rate conversion on import"
```

DAWprojectを直接取り込めない音声エディター向けに、内部の元WAV、書き出し範囲を確保する別の無音WAV、想定する位置を用意できます。ファイルを作る前にDAWprojectと2つの照合記録を確認します。音声クリップを時刻ゼロに取り込み、受け側のアプリで配置してください。配置JSONは試験手順を示します。タイムラインの記録にはアプリで実際に観測した位置を使います。

```sh
python examples/sdk/check-retained-dawproject-capture.py --prepare-receiving-media RECEIVING_MEDIA PROJECT.dawproject REOPENED.json NATIVE_READER.json
```

受け取り用の素材を準備するときは、内蔵WAVを読む前にDAWprojectの識別情報を照合します。古いタイムライン報告には識別情報の不一致を返します。報告が入力アーカイブと一致していてWAVがない場合は、素材の未解決をメンバーパスとともに返します。どちらも終了コード2で標準エラーにJSONを出し、入力と準備済みの素材を保持します。

用途 `--receiving-timeline RECEIPT.json` を指定すると、受け側アプリの観測結果と書き出したWAVを一緒に検査できます。最初にクリップをフレーム0に置きます。目的の位置への移動後、Undo、Redo、保存したプロジェクトの再読込後にそれぞれの位置を記録します。範囲は48 kHzのフレームで始点を含み、終点を含まない区間として記録します。WAV照合と同じハッシュ値とホストビルドを使います。

```json
{
  "format": "OSTF-RetainedReceivingTimeline-1",
  "hostBuildDeclared": "Host version, OS and architecture",
  "dawprojectSha256": "DAWPROJECT_SHA256",
  "savedHostProjectSha256": "SAVED_PROJECT_SHA256",
  "exportWaveSha256": "EXPORT_WAVE_SHA256",
  "sampleRateHz": 48000,
  "exportFrameRange": [0, 43200],
  "stages": [
    {"stage": "import", "clipFrameRange": [0, 30000]},
    {"stage": "place", "clipFrameRange": [12000, 42000]},
    {"stage": "undo", "clipFrameRange": [0, 30000]},
    {"stage": "redo", "clipFrameRange": [12000, 42000]},
    {"stage": "reopen", "clipFrameRange": [12000, 42000]}
  ]
}
```

検査器は不一致の段階を示し、書き出されたPCMを別途比較します。記録はホストまたは操作者の観測内容を表します。独立したアプリで実行した証拠として、ホストの操作記録やキャプチャーを別に保存してください。

DAWprojectを直接開けるホストでは、記録のinputModeをdawprojectにします。取り込んだクリップの範囲を記録し、フレーム0へ移動してからUndoします。復元したセッションを保存して開き直します。import、move、undo、reopenの順で記録します。この試験素材での範囲は順に[12000, 42000]、[0, 30000]、[12000, 42000]、[12000, 42000]です。inputModeがない場合は、WAVを個別に取り込む試験として扱います。

<a id="coverage-and-open-work"></a>
## 対応範囲と今後の課題

- 能力照会。共有プロファイルでは読み取り・保持・編集を区別します。隔離導入したTypeScriptとPythonのSDKで、能力交渉4件、版・操作の拒否3件、診断位置が一致しました。ホストの実行時依存関係とリアルタイム適合を一つの照会結果にまとめる作業が残っています。
- Portable DSP。共通のオフライン素材はゲイン、バイクアッド、固定ディレイ、条件を限定したサイドチェインに対応します。C ABIではリセット、シーク、遅延補償、残響も確認しました。WindowsのCLAP収録は測定したホスト経路のPCMとコールバック周期を確認したものです。複数の形式とOSでグラフ全体のリアルタイム適合を確認する作業が残っています。
- Toolsとインストルメント。草案の参照ホストで発見、編集提案、保存、Undo、再読込を確認しました。音源プレビューは同じ音高のノートが重なってもIDを保持します。VST3とCLAPのネイティブ結果の適用範囲は、記録したホスト経路です。AUの厳密な再現試験にはmacOSでの実収録が残っています。音色の一般的な等価性と、MIDI 1.0、MPE、MIDI 2.0間で失われる情報の網羅も検証中です。
- OSTFPの受け渡し。受信側は元のバイト列を保持し、素材とハッシュを検証します。凍結トラックの例では、提供されたプリセットと確認済みの音源状態を照合し、別トラックには確認済みのWAVを使えます。Windowsの独立ホストの収録とCのみの利用例は、それぞれ資料で示した入力を対象としています。一般的なプラグイン状態の移行と、これらのケース以外の代替音声選択は未対応です。
- 再現可能な受入試験。公開済みSDK 1.0.0にはWindows、Ubuntu、macOSの配布記録があります。開発版ではバイトの同一性、音楽状態、オフラインPCM、個別に計測したコールバックの結果を再照合できるファイルを揃えました。次の正式版では対象コミットの検証が必要で、複数メーカーでの適合確認全体も継続中です。

[SDKの対応範囲と証拠](SDK_COVERAGE_PLAN.md) · [開発状況](../../../../STATUS.json)

<a id="audition-and-adopt-midi-takes"></a>
## オーディションと MIDI の採用

[2つのツールの利用側を実行](../examples/sdk/tool-session/README.md). 実行から発見を個別にチェックし、一時的なMIDIを選択した機器にルートし、保存されたCompスイッチを1つのUndoで確認します。 オプションのリビジョン1の例では、SDK 1.1.27パッケージを使用します。
