<a id="開発引き継ぎ記録"></a>
# 開発・検証の引き継ぎ記録

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-021.md) [![日本語](../../../images/nav/lang-ja.svg)](PROGRESS-021.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-021.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-021.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../PROGRESS.md)

[記録一覧](PROGRESS.md) · 2001–2024

## 開発記録1901〜2000を参照できるようにする

developの `21d5e8e3` から、開発記録1901〜2000を4言語の索引につないだ。日本語は原文、英語は作成時の検証記録を掲載した。スペイン語・簡体字中国語は各項目の要約と、同じコミットの検証記録へのリンクを掲載した。次は未生成の履歴ページと既存の参照先を照合する。 [履歴索引](PROGRESS.md)

## 最近の開発記録を4言語で復元する

developの `784500a1` から、既存履歴の番号を保ちながら指定した範囲だけを再生成できるようにし、記録2001〜2023を4言語の索引につないだ。Portable DSP、生成フレーズの試聴、Toolsの保存確認の記録を対象にした。過去の索引行は保持した。次は未生成の履歴ページを同じ手順で照合する。 [履歴索引](PROGRESS.md)

## Portable DSPの4言語マニュアルを揃える

developの `d87902be` から、バンドパス、ノッチ、ピーキングEQ、24ビットWAVとMCPの形式照会、OSTFP再生の説明を既存の4言語マニュアルに反映した。321件のコードブロックは各言語で原文と一致し、231件の原文アンカー、言語切り替え、351件のローカルリンクも確認した。既存の訳文を維持するマニュアルとして登録し、コードとアンカーの一致を全体検査で必須にした。直前のCIはWindows・macOS配布とPortable DSPが通過し、Ubuntuは全体の翻訳検査で止まった。全体収集では49,503件中14,365件が未収録。次は生成対象の進捗記録などを既存資料と照合する。 [Portable DSPマニュアル](../sdk/portable-dsp/README.md) · [Ubuntu配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47595295605/job/145910742462)

## SDKの4言語APIリファレンスを再生成する

developの `02e56c56` から、保存済みデバイスのオートメーション、生成Provider、拍子と候補検証に関する説明を補い、言語別APIリファレンスを再生成した。対象164ページの翻訳不足は0件で、公開API名、コード例、言語切り替えと63,331件のローカルリンクを照合した。操作別ガイドにはフリーズの6操作の短い説明を4言語で追加し、詳しい契約と実行例を原文へつないだ。直前のCIではPortable DSPとWindows・macOSの配布が通過し、Ubuntuはリポジトリ全体の翻訳検査で止まった。操作別ガイド全体の翻訳と開発履歴などの再生成は残る。次はPortable DSPマニュアルの既存訳と不足箇所を照合する。 [言語別APIリファレンス](../../../../sdk/reference/README.ja.md) · [Ubuntu配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47594242484/job/145907410127)

## Music Generation Engineの4言語資料を文書索引につなぐ

developの `2f07cc3a` から、Music Generation Engineの既存4言語版を同じ資料として登録した。生成側で言語ごとの原稿を重複収集しなくなり、翻訳カタログの不足件数は18,802件から15,946件になった。4言語索引、言語ボタン、共通アンカー10件と各ページのリンクを確認し、生成側のAPIリンクからも対応言語へ移動できることを検証した。全体検査には未収録翻訳、古いコード例、未生成の履歴ページが残る。次はカタログ収集結果を基に、生成対象の資料を順次復元する。 [設計資料](../../../MUSIC_GENERATION_ENGINE.ja.md)

## WAVツールの対応形式をMCPから取得する

developの `2e2545ae` から、フィルターと独立WAVツールの `tools/list` に入力と出力の形式情報を追加した。Windowsでは両サーバーの試験が通過し、32ビット枠の24ビットPCMを入力専用の形式として照会できること、検査ツールの形式情報に出力欄がないことを確認した。前回の24-in-32処理もUbuntuのPortable DSP CIで通過した。配布はAPI参照の修正後にWindowsとmacOSで通過し、Ubuntuではパッケージ検証の後に4言語カタログの不足18,715件で止まった。次はカタログの不足を既存差分と今回の変更で照合する。 [対応形式の取得](../sdk/portable-dsp/README.md#discover-input-and-output-wav-formats) · [Ubuntu配布チェック](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593450748/job/145904919802)

## 32ビット枠に格納された24ビットWAVを処理する

developの `b9d4fe74` から、5種類のWAVフィルターで、24有効ビットを32ビット枠に格納したWAVE_FORMAT_EXTENSIBLE PCMを受け付けるようにした。出力は3バイト格納のPCM24で、結果に `sourceContainerBits: 32` が入る。WindowsのPython 3.12では、同じ試験音を3バイト格納で入力した結果と全バイト一致し、CLIとMCPでも一致した。32ビットPCM、未使用ビットが非ゼロの入力、途中で切れた入力は出力を残さず拒否した。既存の新旧DLL試験も通過した。次はGitHub Actionsでフィルターと配布チェックを確認し、利用可能な音声形式を記述する項目を既存WAVツールと照合する。 [利用手順](../sdk/portable-dsp/README.md#filter-24-bit-recordings-stored-in-a-32-bit-wav)

## Python APIリファレンスのサンプル参照を更新する

developの `3e684023` から、Biquad比較例の行移動に合わせてPythonリファレンスを再生成した。変更は `inspect_native_ostfp_candidate` と `render_portable_dsp_serial` のサンプルリンク2件。配布CIと同じ検査をWindowsで再現し、再生成後は `tools/check_public_api_index.mjs` の読み取り専用検査が通過した。次は配布CIで索引とPCM24の検証結果を確認する。 [配布CIでの検出](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

## ハイパスとローパスで24ビットWAVを処理する

developの `d7f8a48f` から、ハイパスとローパスにも3バイト格納のPCM24入出力を追加した。Windowsの481フレームのステレオ試験では、ローパスが16ビットの最小刻みより小さい正負の直流値を保ち、ハイパスはその値を除去した。CLIの256フレーム処理とMCPの127フレーム処理は新旧DLLとも全バイト一致した。前回のPortable DSP CIは通過した。配布チェックではPython音声APIリファレンスの生成差分が検出されたため、次は `tools/check_public_api_index.mjs` で差分の原因を確認する。 [利用手順](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav) · [Portable DSP CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463708) · [配布チェック](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

## 3種類のフィルターで24ビットWAVを処理する

developの `2d9cb5e6` から、ピーキングEQ・ノッチ・バンドパスのCLIとローカルMCPを3バイト格納のPCM24に対応させた。Windowsのモノラル試験では、バンドパスが16ビットの最小刻みより小さい信号を保ち、257・1024フレームで処理した出力が一致した。奇数長のRIFFデータのパディング、0 dBのピーキングEQの全バイト一致、ノッチの減衰、途中で切れたファイルで出力が残らないことを確認した。新旧DLLのPCM16試験も通過した。前回のバンドパスOSTFP再生はUbuntu CIで通過した。次はハイパスとローパスで同じ入出力を使えるようにする。 [PCM24の利用手順](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [OSTFPのUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47592487054/job/145901833356)

## バンドパスをOSTFPに保存して再生する

developの `45ca264b` から、既存のBiquad比較例に `--band-pass` を追加した。Windowsでは48 kHz・4,800ステレオフレームがPythonとJavaScriptのFloat64で全バイト一致し、Float32に丸めた結果は独立C ABIとも一致した。Q 5の試験で1200 Hzは0.000 dB、6000 Hzは−28.092 dBだった。両Validatorの診断は0件で、既存3フィルターのPython比較も通過した。次はUbuntu CIを確認し、既存のPCM24の読み書きを設計済みフィルターで共有できるか調べる。独立DAWでの検証は未実施。 [比較手順](../sdk/portable-dsp/README.md#band-pass-biquad-project)

## バンドパスをWAVとローカルMCPから使う

developの `c40c753e` から、指定した周波数帯を取り出すPCM16 WAVのCLIと、ローカルMCPの `portable_dsp_wav_band_pass` を追加した。Windowsの48 kHzステレオ試験では1200 Hzが0.000 dB、6000 Hzが−28.099 dBだった。CLIの1024フレーム処理とMCPの257フレーム処理はWAV全体で一致した。不正な値、既存ファイルの上書き拒否、旧DLLでの機能非公開も確認した。前回のネイティブ版はUbuntu、Windows、macOSのCIが通過した。次は今回のCI結果を確認し、`examples/sdk/compare-high-pass-biquad.py` にバンドパスのOSTFP再生比較を追加する。 [WAVとMCP](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [ネイティブ版CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591945506)

## Portable DSPで周波数帯を取り出す

developの `7ccea7f8` から、バンドパスの係数設計をC++、C ABIプレビュー、Python利用例に追加した。Windows Releaseのネイティブ14件と、新旧DLLのPython各9件が通過した。48 kHz、Q 5の試験で、中心の1200 Hzは許容差内で0 dB、6000 Hzの振幅は入力の5%未満だった。257・1024フレームでFloat32出力は全バイト一致した。Cの試験は不正設定で既存の係数が保たれることを確認した。前回のノッチはUbuntuでOSTFPとMCPの照合が通過し、WindowsとmacOSのWAVジョブも完了した。次は今回のCIを確認し、既存のWAV処理にバンドパスを接続する。 [バンドパスの利用例](../sdk/portable-dsp/README.md#isolate-a-frequency-band) · [ノッチのUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591538708/job/145898831804)

## ノッチフィルターをOSTFプロジェクトに保存して再生する

developの `2ac10d54` から、既存のBiquad比較例に `--notch` を追加した。Windowsでは48 kHzステレオの4800フレームがPythonとJavaScriptのFloat64出力で全バイト一致し、Float32に丸めると独立C ABIの再生結果と一致した。Q 1で末尾50 msの変化は60 Hz側で−92.133 dB、120 Hz側で−1.597 dBだった。両Validatorの診断は0件で、既存のハイパスとピーキングEQの比較も通過した。次はUbuntuの `portable-dsp-standalone` で両OSTFPの照合結果を確認する。独立DAWでの再生は未確認。 [OSTFPの比較手順](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

## ノッチフィルターをWAVとローカルMCPから使う

developの `053fd2e4` から、PCM16 WAVを処理するCLIと、同じ処理を呼ぶ `portable_dsp_wav_notch` を追加した。Windowsの48 kHzステレオ試験では、末尾100 msで60 Hz側のRMSが75 dBを超えて低下し、120 Hz側の変化は−0.076 dBだった。CLIは1024フレーム、MCPは257フレームずつ処理し、出力WAVは全バイト一致した。不正な設定、出力の上書き拒否、旧DLLでのノッチ非公開も確認した。旧DLLの既存機能の検証と、前回のネイティブ版のUbuntu・Windows・macOS CIも通過した。今回のホストCIと独立DAWでの検証は残っている。次はCIを確認し、`examples/sdk/compare-high-pass-biquad.py` と対応するJavaScriptの例で、ノッチ係数を保存したOSTFPの再生を比較する。 [WAVとMCPの利用例](../sdk/portable-dsp/README.md#apply-the-notch-to-a-wav-or-over-local-mcp) · [ネイティブ版CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590570483)

## Portable DSPでノッチフィルターの係数を作る

developの `a6281992` から、周波数とQを指定するノッチ設計をC++、C ABIプレビュー、Pythonの利用例に追加した。Windows Releaseでネイティブ14件とPython 8件が通過した。旧DLLでノッチが未対応と分かることも確認した。48 kHzのステレオ試験音の末尾100 msでは、60 Hzは−153.6281 dB、別チャンネルの120 Hzは−0.0765 dBだった。257・1024フレームの処理結果は全バイト一致した。新しいDLLでも従来のピーキングEQ OSTFP再生ハッシュは一致した。前回のUbuntu CIでは両SDKのOSTFP再生とValidatorが通過した。次は今回のCIを確認し、ノッチをWAVとMCPから使えるようにする。 [ノッチの利用例](../sdk/portable-dsp/README.md#remove-a-narrow-tone-with-a-notch-filter) · [前回のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590128450/job/145894312007)

## ピーキングEQをOSTFプロジェクトに保存して再生する

developの `757ed729` から、既存のBiquad比較例に `--peaking-eq` を追加した。独立ライブラリで設計した係数を既存ノードに書き込み、48 kHzのOSTFPを作る。Windowsでは2回の実行でOSTFPと入出力が一致し、PythonとJavaScriptの4800ステレオフレームはFloat64で全バイト一致した。Float32に丸めると独立C ABIとも全バイト一致した。両Validatorの診断は0件で、従来のハイパス比較も通過した。前回のUbuntu CIではWAVとMCPのEQが通過した。次は新しいプロジェクト再生をUbuntu CIで確認する。 [再現手順](../sdk/portable-dsp/README.md#peaking-eq-biquad-project) · [前回のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589739274/job/145893052590)

## ピーキングEQをWAVとローカルMCPから使う

developの `5161b52b` から、PCM16 WAVのCLIとローカルMCPにピーキングEQを接続した。Windowsの48 kHzステレオ音で、1,200 Hzは+6.000 dB、6,000 Hzは+0.241 dBを実測した。257フレームのMCPと1024フレームのCLIは全バイト一致した。0 dBでは試験入力とバイト一致し、不正な周波数やQでは出力を生成せず、既存ファイルの上書きも拒否した。旧DLLではピーキングEQを公開せず、ハイパスの公開を確認した。次はLinux上のMCP検証を確認し、同じ係数をOSTFのBiquadで利用する例を検討する。 [WAVとMCPの入力例](../sdk/portable-dsp/README.md#apply-a-bell-eq-to-a-pcm16-wav) · [前回のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589370819/job/145891864809)

## Portable DSPでピーキングEQの係数を作る

developの `ea60f838` から、中心周波数・Q・増減量を指定してBiquad係数を作る `design_peaking_eq` を、独立したC++ API、共有C ABIプレビューとPythonの利用例に追加した。Windows Releaseで14件のネイティブテストと7件のPythonテストが通過した。48 kHzで1,200 Hzの+6 dBは入力の約1.995倍になり、257・1024フレームの処理でFloat32出力が一致した。極が丸めで安定範囲を外れる入力や不正な設定も確認した。前回の短いノートのUbuntu試聴は通過済み。次はLinux・macOSのCIと、独立したWAV入出力・MCPからの接続を確認する。 [EQ利用例](../sdk/portable-dsp/README.md#boost-or-cut-one-frequency-band) · [前回のUbuntu試聴](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588841263/job/145890187282)

## 短いノートを元の長さの中で試聴する

developの `13dff15f` から、従来のリリースに収まらないノートがある場合に、選択範囲の最短ノートに合わせて試聴音源の共通リリースとアタックを調整する。Windowsの12件の試聴テストが通過した。6/8の第2小節に200フレームのベース音を置くと、アタックとリリースは各100フレーム。直接実行とMCPの90000フレームのWAVは全バイト一致し、終端以降の無音も確認した。既存のWAVハッシュは全て一致した。次は `portable-dsp-standalone` で短いノートの再現を確認する。 [試聴手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [前回のUbuntuパート試聴](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588490936/job/145889058506)

## 生成したフレーズのパートを選んで試聴する

developの `39614b13` から、通常の試聴とMCP試聴に `--part` を加えた。Windowsの11件の試聴テストが通過し、選択したパートが存在しない場合は出力を生成しなかった。テンポ変更を含む6/8の第2小節のベースだけを選び、ベロシティーを反映した90000ステレオフレームが両経路で一致した。全パートの通常・ベロシティー付きWAVは従来と同じハッシュだった。既存図の小節や各トラックの対応はソロ試聴にも使える。前回のUbuntu CIはベロシティー付き試聴を検証した。次は `portable-dsp-standalone` でパート指定付き試聴を確認する。 [試聴手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [前回のUbuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588077514/job/145887749312)

## 試聴でノートのベロシティーを反映する

developの `b270a5d8` から、通常の試聴とMCP試聴に `--note-velocity` を追加した。Windowsで10件の試聴テストが通過した。テンポ変更のある6/8の第2小節を、すべてのベロシティーを64にして48 kHzのステレオPCM16にレンダーし、257フレームずつのMCPと4096フレームずつの直接実行で90000フレームが全バイト一致した。通常ゲインのWAVは従来のハッシュと一致した。オプションが触れるのは発音ゲインなので既存の小節図を使える。前回のLinux CIはWindowsとmacOSの保存デバイス証跡を両方再検証した。次は `portable-dsp-standalone` で同じ試聴を照合する。 [試聴手順](../../../MUSIC_GENERATION_ENGINE.ja.md#audition-four-composed-bars) · [ToolsのLinux照合](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587740191/job/145887014969)

## 再起動後に保存済みデバイスとの対応を照合する

developの `b3569871` から、ネイティブ参照ホストの試験用一覧に、インスタンスが対応する保存済みチャンネルとデバイスのIDを載せる。`--require-device-bindings` 付きのWindows実VST3・CLAP試験で保存と再起動、Undoと証跡再検証が通過した。製品IDを維持したまま、保存先を共有、入れ替え、欠落させた再起動証跡を拒否した。前回のLinux CIはWindowsとmacOSの両方で作成コミットと検証ツールの一致を確認した。次は同じ製品を2台使うmacOSのAUv3試験とLinux再検証を確認する。 [前回のLinux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587477776/job/145886186704) · [検証手順](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

## 公開した検証記録を作成コミットと照合する

developの `7884dc3a` から `--source-commit` を追加し、CIは双方で作成時のGit SHAを保存する。LinuxではそのSHAと実際に実行する検証ツールのファイル識別情報も照合する。Windowsの実VST3・CLAP参照で試験用SHAの記録と照合が通過し、異なるSHAや検証ツールのハッシュを差し替えた記録は拒否された。従来の記録も既定のモードで照合できた。前回のLinuxジョブはWindowsとmacOSから取得した両方の証跡を再検証した。次は今回のGit SHA付きCI結果を確認し、同じ手順を別実装のホストに適用する。 [前回のLinuxジョブ](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587252208/job/145885437189)
