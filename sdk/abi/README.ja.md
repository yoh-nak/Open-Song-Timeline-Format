# OSTF SDK C ABIリファレンス

[![English](../../docs/images/nav/lang-en.svg)](README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](README.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](README.zh.md)

[APIリファレンス](../reference/README.ja.md) · [Cの関数宣言](#c-abi)

C ABIは、アプリからビルド済みのライブラリを呼び出すための取り決めです。表の「使う場面」から目的に合う関数を探し、関数名を選ぶと引数と戻り値の型を確認できます。

- [OSTFPプロジェクトを開く前に確認する](#ostfp) · OSTFP (6)
- [音声を加工する・音を合成する](#portable-dsp) · Portable DSP (70)
- [音声を調波成分と打撃成分に分ける](#hpss) · HPSS (4)
- [分離方式を探す・指定した音高の成分を取り出す](#separation) · Separation (3)

## OSTFP

[`package_c.h`](../cpp/include/ostf/package_c.h) · [Cの実行例](../../examples/sdk/check_ostfp_package_c.c)

DSPとは別に `ostf_package_c_abi_version()` が1を返すことを確認します。事前確認では出力先をNULL、容量を0にして、終端文字を含まないJSONのバイト数を取得します。呼び出し側で領域を確保し、入力を変えずに再実行します。OKでも、開く操作を妨げる問題が報告されていないか確認してください。

| C関数 | 使う場面 | 得られる結果 |
|---|---|---|
| [`ostf_package_c_abi_version`](#ostf_package_c_abi_version) | プロジェクト読込ライブラリを読み込む | ヘッダーと照合するABI番号が分かります。 |
| [`ostf_package_status_code_v1`](#ostf_package_status_code_v1) | エラー番号をログに残す | 数値に対応する診断名を文字列で取得できます。 |
| [`ostf_package_check_archive_sha256_v1`](#ostf_package_check_archive_sha256_v1) | 素材を読む前に確認済みのファイルか調べる | ZIPを展開せずに照合し、違えば OSTF_PACKAGE_C_STALE_ARTIFACT を返します。 |
| [`ostf_package_preflight_external_assets_v1`](#ostf_package_preflight_external_assets_v1) | 録音素材の不足を調べる | URIにはアクセスせず、問題点と未解決の任意素材のIDをJSONで確認できます。 |
| [`ostf_package_preflight_opening_v1`](#ostf_package_preflight_opening_v1) | プロジェクトを開く画面で使える操作を選ぶ | 操作ごとの可否と、読める場合はスコアの概要が分かります。 |
| [`ostf_package_preflight_reviewed_opening_v1`](#ostf_package_preflight_reviewed_opening_v1) | 確認済みのプロジェクトを再度開く | ハッシュが違うと開く操作を止め、JSONに SDK.STALE_ARTIFACT を記録します。 |

## Portable DSP

[`c_api.h`](../portable-dsp/include/portable_dsp/c_api.h) · [Cの実行例](../portable-dsp/examples/c-api/main.c)

`portable_dsp_c_abi_version()` が1を返すことを確認します。機能IDを0番からNULLまで列挙し、`offline-pitch-v1` などの対応を調べます。同じハンドルへの呼び出しは直列に行い、最後のブロックを処理したら破棄します。ゲイン処理に渡すのはサンプル数です。ステレオ512フレームなら1024を渡します。

[ライブラリとオフライン処理](#dsp-abi_version) · [音量と歪み](#dsp-process_gain) · [ディレイ](#dsp-delay_create) · [フィルターとEQ](#dsp-low_pass_create) · [コンプレッサー](#dsp-compressor_preflight) · [ピーク制御](#dsp-sample_peak_limiter_create) · [正弦波音源](#dsp-sine_voice_create)

<a id="dsp-abi_version"></a>
### ライブラリとオフライン処理

| C関数 | 使う場面 | 得られる結果 |
|---|---|---|
| [`portable_dsp_c_abi_version`](#portable_dsp_c_abi_version) | DSPライブラリを読み込む | 音声処理を始める前にDSPのABI番号を確認できます。 |
| [`portable_dsp_c_capability_id`](#portable_dsp_c_capability_id) | 使えるエフェクトだけを表示する | 番号ごとに機能IDを取得できます。NULLで一覧の終わりです。 |
| [`portable_dsp_c_pitch_render`](#portable_dsp_c_pitch_render) | 短い単旋律の音程をオフラインで直す | 指定した音高カーブを反映した、元と同じ長さのモノラルPCM16が得られます。 |
| [`portable_dsp_c_reverb_inspect`](#portable_dsp_c_reverb_inspect) | 残響を加える前に出力領域を確保する | 処理後の長さ、残響の余韻、遅延がフレーム数で分かります。 |
| [`portable_dsp_c_reverb_render`](#portable_dsp_c_reverb_render) | 録音に部屋の響きを加える | 選んだ残響を加えた48 kHzのステレオ音声を左右交互に書き出します。 |

<a id="dsp-process_gain"></a>
### 音量と歪み

| C関数 | 使う場面 | 得られる結果 |
|---|---|---|
| [`portable_dsp_c_process_gain`](#portable_dsp_c_process_gain) | クリップ全体の音量を一定の倍率で変える | 元のバッファーを直接更新します。倍率0.5で振幅が半分になります。 |
| [`portable_dsp_c_gain_smoother_create`](#portable_dsp_c_gain_smoother_create) | 音量を徐々に変える（準備） | 複数ブロックにわたって使うゲインスムーザーを作ります。 |
| [`portable_dsp_c_gain_smoother_process`](#portable_dsp_c_gain_smoother_process) | 音量を徐々に変える（インターリーブ） | イベントの位置に合わせてゲインを滑らかに変えます。入力バッファーを直接更新します。 |
| [`portable_dsp_c_gain_smoother_process_planar`](#portable_dsp_c_gain_smoother_process_planar) | 音量を徐々に変える（チャンネル別） | イベントの位置に合わせてゲインを滑らかに変えます。出力先はチャンネルごとに指定します。 |
| [`portable_dsp_c_gain_smoother_reset`](#portable_dsp_c_gain_smoother_reset) | フェードを途中で止める | 次のフレームから指定のゲインに切り替わります。 |
| [`portable_dsp_c_gain_smoother_destroy`](#portable_dsp_c_gain_smoother_destroy) | ゲインスムーザーの使用を終える | 確保した領域を解放します。以後このハンドルは使えません。 |
| [`portable_dsp_c_process_hard_clip`](#portable_dsp_c_process_hard_clip) | ドラムに硬い歪みを加える | 増幅した信号を上限で切り、原音と混ぜます。 |
| [`portable_dsp_c_process_tanh_saturation`](#portable_dsp_c_process_tanh_saturation) | ピークを丸めて歪みを加える | tanh曲線で山をなだらかにしてから原音と混ぜます。 |

<a id="dsp-delay_create"></a>
### ディレイ

| C関数 | 使う場面 | 得られる結果 |
|---|---|---|
| [`portable_dsp_c_delay_create`](#portable_dsp_c_delay_create) | 音を一定時間遅らせる（準備） | 複数ブロックにわたって使うディレイを作ります。 |
| [`portable_dsp_c_delay_process`](#portable_dsp_c_delay_process) | 音を一定時間遅らせる（インターリーブ） | 各チャンネルを設定したフレーム数だけ遅らせます。入力バッファーを直接更新します。 |
| [`portable_dsp_c_delay_process_planar`](#portable_dsp_c_delay_process_planar) | 音を一定時間遅らせる（チャンネル別） | 各チャンネルを設定したフレーム数だけ遅らせます。出力先はチャンネルごとに指定します。 |
| [`portable_dsp_c_delay_reset`](#portable_dsp_c_delay_reset) | 再生位置の移動後にディレイをリセットする | 前の区間の状態を消去し、同じハンドルで次の区間を始められます。 |
| [`portable_dsp_c_delay_destroy`](#portable_dsp_c_delay_destroy) | ディレイの使用を終える | 確保した領域を解放します。以後このハンドルは使えません。 |

<a id="dsp-low_pass_create"></a>
### フィルターとEQ

| C関数 | 使う場面 | 得られる結果 |
|---|---|---|
| [`portable_dsp_c_low_pass_create`](#portable_dsp_c_low_pass_create) | 耳に刺さる高音を抑える（準備） | 複数ブロックにわたって使うローパスフィルターを作ります。 |
| [`portable_dsp_c_low_pass_process`](#portable_dsp_c_low_pass_process) | 耳に刺さる高音を抑える（インターリーブ） | 遮断周波数より上の成分を弱めます。入力バッファーを直接更新します。 |
| [`portable_dsp_c_low_pass_process_planar`](#portable_dsp_c_low_pass_process_planar) | 耳に刺さる高音を抑える（チャンネル別） | 遮断周波数より上の成分を弱めます。出力先はチャンネルごとに指定します。 |
| [`portable_dsp_c_low_pass_set_cutoff`](#portable_dsp_c_low_pass_set_cutoff) | 再生中に音の明るさを変える | フィルターの履歴を保ち、次のフレームから新しい遮断周波数を使います。 |
| [`portable_dsp_c_low_pass_reset`](#portable_dsp_c_low_pass_reset) | 再生位置の移動後にローパスフィルターをリセットする | 前の区間の状態を消去し、同じハンドルで次の区間を始められます。 |
| [`portable_dsp_c_low_pass_destroy`](#portable_dsp_c_low_pass_destroy) | ローパスフィルターの使用を終える | 確保した領域を解放します。以後このハンドルは使えません。 |
| [`portable_dsp_c_design_first_order_high_pass`](#portable_dsp_c_design_first_order_high_pass) | 低い振動音を弱める | 音声を変えずに biquad_create に渡す係数を求めます。 |
| [`portable_dsp_c_design_peaking_eq`](#portable_dsp_c_design_peaking_eq) | 狙った周波数の周辺を強調または抑制する | 音声を変えずに biquad_create に渡す係数を求めます。 |
| [`portable_dsp_c_design_notch`](#portable_dsp_c_design_notch) | 特定の周波数で鳴る共振を抑える | 音声を変えずに biquad_create に渡す係数を求めます。 |
| [`portable_dsp_c_design_band_pass`](#portable_dsp_c_design_band_pass) | 特定の周波数帯を通す | 音声を変えずに biquad_create に渡す係数を求めます。 |
| [`portable_dsp_c_design_low_shelf`](#portable_dsp_c_design_low_shelf) | 低音域全体の量感を調整する | 音声を変えずに biquad_create に渡す係数を求めます。 |
| [`portable_dsp_c_design_high_shelf`](#portable_dsp_c_design_high_shelf) | 高音域全体の明るさを調整する | 音声を変えずに biquad_create に渡す係数を求めます。 |
| [`portable_dsp_c_biquad_create`](#portable_dsp_c_biquad_create) | 設計したEQを音声に適用する（準備） | 複数ブロックにわたって使うバイクアッドフィルターを作ります。 |
| [`portable_dsp_c_biquad_process`](#portable_dsp_c_biquad_process) | 設計したEQを音声に適用する（インターリーブ） | コピーした係数で各チャンネルを処理します。入力バッファーを直接更新します。 |
| [`portable_dsp_c_biquad_process_planar`](#portable_dsp_c_biquad_process_planar) | 設計したEQを音声に適用する（チャンネル別） | コピーした係数で各チャンネルを処理します。出力先はチャンネルごとに指定します。 |
| [`portable_dsp_c_biquad_reset`](#portable_dsp_c_biquad_reset) | 再生位置の移動後にバイクアッドフィルターをリセットする | 前の区間の状態を消去し、同じハンドルで次の区間を始められます。 |
| [`portable_dsp_c_biquad_destroy`](#portable_dsp_c_biquad_destroy) | バイクアッドフィルターの使用を終える | 確保した領域を解放します。以後このハンドルは使えません。 |
| [`portable_dsp_c_fir_create`](#portable_dsp_c_fir_create) | 有限長のインパルス応答を適用する（準備） | 複数ブロックにわたって使うFIRフィルターを作ります。 |
| [`portable_dsp_c_fir_process`](#portable_dsp_c_fir_process) | 有限長のインパルス応答を適用する（インターリーブ） | 各チャンネルに指定した係数列を畳み込みます。入力バッファーを直接更新します。 |
| [`portable_dsp_c_fir_process_planar`](#portable_dsp_c_fir_process_planar) | 有限長のインパルス応答を適用する（チャンネル別） | 各チャンネルに指定した係数列を畳み込みます。出力先はチャンネルごとに指定します。 |
| [`portable_dsp_c_fir_reset`](#portable_dsp_c_fir_reset) | 再生位置の移動後にFIRフィルターをリセットする | 前の区間の状態を消去し、同じハンドルで次の区間を始められます。 |
| [`portable_dsp_c_fir_destroy`](#portable_dsp_c_fir_destroy) | FIRフィルターの使用を終える | 確保した領域を解放します。以後このハンドルは使えません。 |

<a id="dsp-compressor_preflight"></a>
### コンプレッサー

| C関数 | 使う場面 | 得られる結果 |
|---|---|---|
| [`portable_dsp_c_compressor_preflight`](#portable_dsp_c_compressor_preflight) | コンプレッサーの準備に必要なメモリーを見積もる | 本体を作らずに作業領域のバイト数や不正な設定項目を確認できます。 |
| [`portable_dsp_c_compressor_create`](#portable_dsp_c_compressor_create) | 歌の音量差を小さくする（準備） | 複数ブロックにわたって使うコンプレッサーを作ります。 |
| [`portable_dsp_c_compressor_create_with_curve`](#portable_dsp_c_compressor_create_with_curve) | ブロックの途中で圧縮特性を変える | ブロックごとに最大 max_events 件の変更を扱えるよう準備します。 |
| [`portable_dsp_c_compressor_process`](#portable_dsp_c_compressor_process) | 歌の音量差を小さくする（インターリーブ） | 全チャンネル共通のゲインで大きい音を抑えます。入力バッファーを直接更新します。 |
| [`portable_dsp_c_compressor_process_planar`](#portable_dsp_c_compressor_process_planar) | 歌の音量差を小さくする（チャンネル別） | 全チャンネル共通のゲインで大きい音を抑えます。出力先はチャンネルごとに指定します。 |
| [`portable_dsp_c_compressor_process_sidechain`](#portable_dsp_c_compressor_process_sidechain) | キックに合わせてベースの音量を下げる | 別入力の音量に応じて、左右交互に並んだベース音のゲインを調整します。 |
| [`portable_dsp_c_compressor_process_sidechain_planar`](#portable_dsp_c_compressor_process_sidechain_planar) | チャンネル別の音声を別入力に合わせて抑える | 検出信号から求めた共通のゲイン変化を各チャンネルに適用します。 |
| [`portable_dsp_c_compressor_process_sidechain_curve_planar`](#portable_dsp_c_compressor_process_sidechain_curve_planar) | 拍に合わせてサイドチェイン圧縮の特性を変える | チャンネル別の音声で、指定フレームを処理する直前に曲線を切り替えます。 |
| [`portable_dsp_c_compressor_reset`](#portable_dsp_c_compressor_reset) | 新しいテイクの圧縮を始める | 圧縮曲線を保ち、前のテイクのゲイン変化を消去します。 |
| [`portable_dsp_c_compressor_destroy`](#portable_dsp_c_compressor_destroy) | コンプレッサーの使用を終える | 確保した領域を解放します。以後このハンドルは使えません。 |

<a id="dsp-sample_peak_limiter_create"></a>
### ピーク制御

| C関数 | 使う場面 | 得られる結果 |
|---|---|---|
| [`portable_dsp_c_sample_peak_limiter_create`](#portable_dsp_c_sample_peak_limiter_create) | サンプルのピークを抑える（準備） | 複数ブロックにわたって使う先読みなしのサンプルピークリミッターを作ります。 |
| [`portable_dsp_c_sample_peak_limiter_process`](#portable_dsp_c_sample_peak_limiter_process) | サンプルのピークを抑える（インターリーブ） | チャンネル間でゲインを連動させてピークを抑えます。入力バッファーを直接更新します。 |
| [`portable_dsp_c_sample_peak_limiter_process_planar`](#portable_dsp_c_sample_peak_limiter_process_planar) | サンプルのピークを抑える（チャンネル別） | チャンネル間でゲインを連動させてピークを抑えます。出力先はチャンネルごとに指定します。 |
| [`portable_dsp_c_sample_peak_limiter_reset`](#portable_dsp_c_sample_peak_limiter_reset) | 再生位置の移動後にサンプルピークリミッターをリセットする | 前の区間の状態を消去し、同じハンドルで次の区間を始められます。 |
| [`portable_dsp_c_sample_peak_limiter_destroy`](#portable_dsp_c_sample_peak_limiter_destroy) | サンプルピークリミッターの使用を終える | 確保した領域を解放します。以後このハンドルは使えません。 |
| [`portable_dsp_c_sample_peak_limiter_max_lookahead_frames`](#portable_dsp_c_sample_peak_limiter_max_lookahead_frames) | メモリーの上限に合わせて先読み幅を決める | 先読み可能な最大フレーム数が分かります。0なら先読みできません。 |
| [`portable_dsp_c_sample_peak_limiter_create_lookahead`](#portable_dsp_c_sample_peak_limiter_create_lookahead) | 出力前にピークを検出する | 履歴用メモリーの範囲で、指定した先読み時間のリミッターを作ります。 |
| [`portable_dsp_c_sample_peak_limiter_latency_frames`](#portable_dsp_c_sample_peak_limiter_latency_frames) | 処理したトラックのタイミングを他のトラックに合わせる | 遅延補正に使うフレーム数が分かります。 |
| [`portable_dsp_c_sample_peak_limiter_drain`](#portable_dsp_c_sample_peak_limiter_drain) | 先読み処理後の曲末を書き出す | 残った音声をインターリーブ形式で取り出し、書き込んだフレーム数を確認できます。 |
| [`portable_dsp_c_sample_peak_limiter_drain_planar`](#portable_dsp_c_sample_peak_limiter_drain_planar) | 曲末をチャンネル別に受け取る | 残った音声を各バッファーに書き込み、実際のフレーム数を返します。 |

<a id="dsp-sine_voice_create"></a>
### 正弦波音源

| C関数 | 使う場面 | 得られる結果 |
|---|---|---|
| [`portable_dsp_c_sine_voice_create`](#portable_dsp_c_sine_voice_create) | 単音のメロディーを鳴らす（準備） | 複数ブロックにわたって使う単音の正弦波音源を作ります。 |
| [`portable_dsp_c_sine_voice_render`](#portable_dsp_c_sine_voice_render) | 単音のメロディーを鳴らす（インターリーブ） | ノートイベントに合わせて正弦波を書き込みます。出力バッファーを上書きします。 |
| [`portable_dsp_c_sine_voice_render_planar`](#portable_dsp_c_sine_voice_render_planar) | 単音のメロディーを鳴らす（チャンネル別） | ノートイベントに合わせて正弦波を書き込みます。出力先はチャンネルごとに指定します。 |
| [`portable_dsp_c_sine_voice_reset`](#portable_dsp_c_sine_voice_reset) | 再生位置の移動後に単音の正弦波音源をリセットする | 前の区間の状態を消去し、同じハンドルで次の区間を始められます。 |
| [`portable_dsp_c_sine_voice_destroy`](#portable_dsp_c_sine_voice_destroy) | 単音の正弦波音源の使用を終える | 確保した領域を解放します。以後このハンドルは使えません。 |
| [`portable_dsp_c_sine_voice_pool_create`](#portable_dsp_c_sine_voice_pool_create) | 和音を鳴らす（準備） | 複数ブロックにわたって使う複音の正弦波音源を作ります。 |
| [`portable_dsp_c_sine_voice_pool_render`](#portable_dsp_c_sine_voice_pool_render) | 和音を鳴らす（インターリーブ） | 用意した同時発音数の範囲で複数の正弦波を合成します。出力バッファーを上書きします。 |
| [`portable_dsp_c_sine_voice_pool_render_planar`](#portable_dsp_c_sine_voice_pool_render_planar) | 和音を鳴らす（チャンネル別） | 用意した同時発音数の範囲で複数の正弦波を合成します。出力先はチャンネルごとに指定します。 |
| [`portable_dsp_c_sine_voice_pool_reset`](#portable_dsp_c_sine_voice_pool_reset) | 再生位置の移動後に複音の正弦波音源をリセットする | 前の区間の状態を消去し、同じハンドルで次の区間を始められます。 |
| [`portable_dsp_c_sine_voice_pool_destroy`](#portable_dsp_c_sine_voice_pool_destroy) | 複音の正弦波音源の使用を終える | 確保した領域を解放します。以後このハンドルは使えません。 |

## HPSS

[`ostf_hpss.h`](../source-separation/include/ostf_hpss.h) · [Cの実行例](../source-separation/examples/installed-c/main.c)

オフライン専用です。入力と出力2系統に、それぞれフレーム数×チャンネル数のfloatをインターリーブ形式で用意します。領域は重ねず、入力は有限値で範囲を[−1, 1]に収めます。ブロック処理に失敗したら、written_framesが正でも途中の出力を破棄してください。

| C関数 | 使う場面 | 得られる結果 |
|---|---|---|
| [`ostf_hpss_v1`](#ostf_hpss_v1) | 短い録音をメモリー上で分ける | 原音と同じ長さの調波成分と打撃成分を別々に受け取れます。 |
| [`ostf_separation_method_v1`](#ostf_separation_method_v1) | 分離方式の一覧を作る | 番号ごとに方式名が分かります。NULLで終了します。 |
| [`ostf_separation_role_v1`](#ostf_separation_role_v1) | 分離後のトラックに名前を付ける | 方式と出力番号から役割名が分かります。該当しない場合はNULLです。 |
| [`ostf_hpss_blocks_v1`](#ostf_hpss_blocks_v1) | 長い録音を小分けにして処理する | コールバックで両成分を同時に受け取り、受け入れたフレーム数を確認できます。 |

## Separation

[`ostf_separation.h`](../source-separation/include/ostf_separation.h) · [Cの実行例](../source-separation/examples/installed-c/pitch.c)

機能ごとに0番からNULLまで問い合わせます。メタデータはライブラリが所有します。調波成分と打撃成分に分けても、楽器ごとの音源は特定できません。音高を指定する場合は呼び出し中にガイドを変更しないでください。指定区間の外では対象音が無音になり、残差に入力音がそのまま残ります。

| C関数 | 使う場面 | 得られる結果 |
|---|---|---|
| [`ostf_separation_query_v1`](#ostf_separation_query_v1) | 必要な出力を得られる方式を探す | 機能別に方式の版、モデル情報、各出力の役割を確認できます。 |
| [`ostf_separation_run_v1`](#ostf_separation_run_v1) | 選択した区間をオフラインで分離する | 時間のそろった音声を役割ごとに受け取れます。状態コードが0のときだけ採用します。 |
| [`ostf_separation_run_pitch_v1`](#ostf_separation_run_pitch_v1) | 音ごとの周波数を指定して旋律を追う | 指定音高に沿って抽出した音と残差を、原音と同じ時間軸で受け取れます。 |

<a id="c-abi"></a>
## Cの関数宣言

目的を選ぶとCの関数一覧に移動します。関数名から宣言を開き、型、呼び出し規約、戻り値を確認できます。開発版の一覧です。導入した版で使えるシンボルを確認してください。本文の作成には機械支援を使用しています。

### `ostf_package_c_abi_version`

プロジェクト読込ライブラリを読み込む — ヘッダーと照合するABI番号が分かります。

```c
OSTF_PACKAGE_C_API uint32_t OSTF_PACKAGE_C_CALL ostf_package_c_abi_version(void);
```

[`package_c.h L58`](../cpp/include/ostf/package_c.h#L58) · [↑ OSTFP](#ostfp)

### `ostf_package_status_code_v1`

エラー番号をログに残す — 数値に対応する診断名を文字列で取得できます。

```c
OSTF_PACKAGE_C_API const char* OSTF_PACKAGE_C_CALL ostf_package_status_code_v1(int32_t status);
```

[`package_c.h L61`](../cpp/include/ostf/package_c.h#L61) · [↑ OSTFP](#ostfp)

### `ostf_package_check_archive_sha256_v1`

素材を読む前に確認済みのファイルか調べる — ZIPを展開せずに照合し、違えば OSTF_PACKAGE_C_STALE_ARTIFACT を返します。

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_check_archive_sha256_v1(
    const uint8_t* archive, uint64_t archive_size, uint64_t max_archive_bytes,
    const char* expected_sha256, uint64_t expected_size);
```

[`package_c.h L69`](../cpp/include/ostf/package_c.h#L69) · [↑ OSTFP](#ostfp)

### `ostf_package_preflight_external_assets_v1`

録音素材の不足を調べる — URIにはアクセスせず、問題点と未解決の任意素材のIDをJSONで確認できます。

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_external_assets_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size);
```

[`package_c.h L85`](../cpp/include/ostf/package_c.h#L85) · [↑ OSTFP](#ostfp)

### `ostf_package_preflight_opening_v1`

プロジェクトを開く画面で使える操作を選ぶ — 操作ごとの可否と、読める場合はスコアの概要が分かります。

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_opening_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size);
```

[`package_c.h L104`](../cpp/include/ostf/package_c.h#L104) · [↑ OSTFP](#ostfp)

### `ostf_package_preflight_reviewed_opening_v1`

確認済みのプロジェクトを再度開く — ハッシュが違うと開く操作を止め、JSONに SDK.STALE_ARTIFACT を記録します。

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_reviewed_opening_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, const char* expected_sha256, uint64_t expected_size,
    uint8_t* report, uint64_t report_capacity, uint64_t* report_size);
```

[`package_c.h L115`](../cpp/include/ostf/package_c.h#L115) · [↑ OSTFP](#ostfp)

### `portable_dsp_c_abi_version`

DSPライブラリを読み込む — 音声処理を始める前にDSPのABI番号を確認できます。

```c
PORTABLE_DSP_C_API uint32_t PORTABLE_DSP_C_CALL portable_dsp_c_abi_version(void);
```

[`c_api.h L41`](../portable-dsp/include/portable_dsp/c_api.h#L41) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_capability_id`

使えるエフェクトだけを表示する — 番号ごとに機能IDを取得できます。NULLで一覧の終わりです。

```c
PORTABLE_DSP_C_API const char* PORTABLE_DSP_C_CALL portable_dsp_c_capability_id(size_t index);
```

[`c_api.h L64`](../portable-dsp/include/portable_dsp/c_api.h#L64) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_pitch_render`

短い単旋律の音程をオフラインで直す — 指定した音高カーブを反映した、元と同じ長さのモノラルPCM16が得られます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_pitch_render(
    const portable_dsp_c_pitch_plan* plan, const int16_t* source, size_t frames,
    int16_t* destination, size_t capacity);
```

[`c_api.h L100`](../portable-dsp/include/portable_dsp/c_api.h#L100) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_reverb_inspect`

残響を加える前に出力領域を確保する — 処理後の長さ、残響の余韻、遅延がフレーム数で分かります。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_reverb_inspect(
    const char* text, size_t bytes, portable_dsp_c_reverb_info* result);
```

[`c_api.h L122`](../portable-dsp/include/portable_dsp/c_api.h#L122) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_reverb_render`

録音に部屋の響きを加える — 選んだ残響を加えた48 kHzのステレオ音声を左右交互に書き出します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_reverb_render(
    const char* text, size_t bytes, const portable_dsp_c_reverb_input* source,
    const portable_dsp_c_reverb_input* key, float* stereo, size_t capacity);
```

[`c_api.h L128`](../portable-dsp/include/portable_dsp/c_api.h#L128) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_process_gain`

クリップ全体の音量を一定の倍率で変える — 元のバッファーを直接更新します。倍率0.5で振幅が半分になります。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_gain(
    float* samples, size_t sample_count, float linear_gain);
```

[`c_api.h L136`](../portable-dsp/include/portable_dsp/c_api.h#L136) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_create`

音量を徐々に変える（準備） — 複数ブロックにわたって使うゲインスムーザーを作ります。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_create(
    size_t max_block_frames, size_t channels, size_t max_events, float initial_gain,
    portable_dsp_c_gain_smoother** result);
```

[`c_api.h L154`](../portable-dsp/include/portable_dsp/c_api.h#L154) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_process`

音量を徐々に変える（インターリーブ） — イベントの位置に合わせてゲインを滑らかに変えます。入力バッファーを直接更新します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_process(
    portable_dsp_c_gain_smoother* smoother, float* interleaved, size_t frames, size_t sample_count,
    const portable_dsp_c_gain_event* events, size_t event_count);
```

[`c_api.h L166`](../portable-dsp/include/portable_dsp/c_api.h#L166) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_process_planar`

音量を徐々に変える（チャンネル別） — イベントの位置に合わせてゲインを滑らかに変えます。出力先はチャンネルごとに指定します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_process_planar(
    portable_dsp_c_gain_smoother* smoother, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const portable_dsp_c_gain_event* events, size_t event_count);
```

[`c_api.h L176`](../portable-dsp/include/portable_dsp/c_api.h#L176) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_reset`

フェードを途中で止める — 次のフレームから指定のゲインに切り替わります。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_reset(
    portable_dsp_c_gain_smoother* smoother, float linear_gain);
```

[`c_api.h L182`](../portable-dsp/include/portable_dsp/c_api.h#L182) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_destroy`

ゲインスムーザーの使用を終える — 確保した領域を解放します。以後このハンドルは使えません。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_destroy(
    portable_dsp_c_gain_smoother* smoother);
```

[`c_api.h L184`](../portable-dsp/include/portable_dsp/c_api.h#L184) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_process_hard_clip`

ドラムに硬い歪みを加える — 増幅した信号を上限で切り、原音と混ぜます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_hard_clip(
    float* samples, size_t sample_count, float drive, float ceiling, float mix);
```

[`c_api.h L191`](../portable-dsp/include/portable_dsp/c_api.h#L191) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_process_tanh_saturation`

ピークを丸めて歪みを加える — tanh曲線で山をなだらかにしてから原音と混ぜます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_tanh_saturation(
    float* samples, size_t sample_count, float drive, float ceiling, float mix);
```

[`c_api.h L197`](../portable-dsp/include/portable_dsp/c_api.h#L197) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_delay_create`

音を一定時間遅らせる（準備） — 複数ブロックにわたって使うディレイを作ります。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    size_t delay_frames, portable_dsp_c_delay** result);
```

[`c_api.h L207`](../portable-dsp/include/portable_dsp/c_api.h#L207) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_process`

音を一定時間遅らせる（インターリーブ） — 各チャンネルを設定したフレーム数だけ遅らせます。入力バッファーを直接更新します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process(
    portable_dsp_c_delay* delay, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L214`](../portable-dsp/include/portable_dsp/c_api.h#L214) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_process_planar`

音を一定時間遅らせる（チャンネル別） — 各チャンネルを設定したフレーム数だけ遅らせます。出力先はチャンネルごとに指定します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process_planar(
    portable_dsp_c_delay* delay, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L224`](../portable-dsp/include/portable_dsp/c_api.h#L224) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_reset`

再生位置の移動後にディレイをリセットする — 前の区間の状態を消去し、同じハンドルで次の区間を始められます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_reset(portable_dsp_c_delay* delay);
```

[`c_api.h L229`](../portable-dsp/include/portable_dsp/c_api.h#L229) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_destroy`

ディレイの使用を終える — 確保した領域を解放します。以後このハンドルは使えません。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_delay_destroy(portable_dsp_c_delay* delay);
```

[`c_api.h L232`](../portable-dsp/include/portable_dsp/c_api.h#L232) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_low_pass_create`

耳に刺さる高音を抑える（準備） — 複数ブロックにわたって使うローパスフィルターを作ります。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    double cutoff_hz, portable_dsp_c_low_pass** result);
```

[`c_api.h L240`](../portable-dsp/include/portable_dsp/c_api.h#L240) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_process`

耳に刺さる高音を抑える（インターリーブ） — 遮断周波数より上の成分を弱めます。入力バッファーを直接更新します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_process(
    portable_dsp_c_low_pass* filter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L246`](../portable-dsp/include/portable_dsp/c_api.h#L246) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_process_planar`

耳に刺さる高音を抑える（チャンネル別） — 遮断周波数より上の成分を弱めます。出力先はチャンネルごとに指定します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_process_planar(
    portable_dsp_c_low_pass* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L251`](../portable-dsp/include/portable_dsp/c_api.h#L251) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_set_cutoff`

再生中に音の明るさを変える — フィルターの履歴を保ち、次のフレームから新しい遮断周波数を使います。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_set_cutoff(
    portable_dsp_c_low_pass* filter, double cutoff_hz);
```

[`c_api.h L258`](../portable-dsp/include/portable_dsp/c_api.h#L258) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_reset`

再生位置の移動後にローパスフィルターをリセットする — 前の区間の状態を消去し、同じハンドルで次の区間を始められます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_reset(portable_dsp_c_low_pass* filter);
```

[`c_api.h L262`](../portable-dsp/include/portable_dsp/c_api.h#L262) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_destroy`

ローパスフィルターの使用を終える — 確保した領域を解放します。以後このハンドルは使えません。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_destroy(portable_dsp_c_low_pass* filter);
```

[`c_api.h L263`](../portable-dsp/include/portable_dsp/c_api.h#L263) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_first_order_high_pass`

低い振動音を弱める — 音声を変えずに biquad_create に渡す係数を求めます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_first_order_high_pass(
    double sample_rate_hz, double cutoff_hz, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L278`](../portable-dsp/include/portable_dsp/c_api.h#L278) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_peaking_eq`

狙った周波数の周辺を強調または抑制する — 音声を変えずに biquad_create に渡す係数を求めます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_peaking_eq(
    double sample_rate_hz, double center_hz, double quality_factor, double gain_db,
    portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L283`](../portable-dsp/include/portable_dsp/c_api.h#L283) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_notch`

特定の周波数で鳴る共振を抑える — 音声を変えずに biquad_create に渡す係数を求めます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_notch(
    double sample_rate_hz, double center_hz, double quality_factor, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L289`](../portable-dsp/include/portable_dsp/c_api.h#L289) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_band_pass`

特定の周波数帯を通す — 音声を変えずに biquad_create に渡す係数を求めます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_band_pass(
    double sample_rate_hz, double center_hz, double quality_factor, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L294`](../portable-dsp/include/portable_dsp/c_api.h#L294) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_low_shelf`

低音域全体の量感を調整する — 音声を変えずに biquad_create に渡す係数を求めます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_low_shelf(
    double sample_rate_hz, double center_hz, double gain_db, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L300`](../portable-dsp/include/portable_dsp/c_api.h#L300) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_high_shelf`

高音域全体の明るさを調整する — 音声を変えずに biquad_create に渡す係数を求めます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_high_shelf(
    double sample_rate_hz, double center_hz, double gain_db, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L305`](../portable-dsp/include/portable_dsp/c_api.h#L305) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_create`

設計したEQを音声に適用する（準備） — 複数ブロックにわたって使うバイクアッドフィルターを作ります。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_biquad_coefficients* coefficients, portable_dsp_c_biquad** result);
```

[`c_api.h L312`](../portable-dsp/include/portable_dsp/c_api.h#L312) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_process`

設計したEQを音声に適用する（インターリーブ） — コピーした係数で各チャンネルを処理します。入力バッファーを直接更新します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_process(
    portable_dsp_c_biquad* filter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L319`](../portable-dsp/include/portable_dsp/c_api.h#L319) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_process_planar`

設計したEQを音声に適用する（チャンネル別） — コピーした係数で各チャンネルを処理します。出力先はチャンネルごとに指定します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_process_planar(
    portable_dsp_c_biquad* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L323`](../portable-dsp/include/portable_dsp/c_api.h#L323) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_reset`

再生位置の移動後にバイクアッドフィルターをリセットする — 前の区間の状態を消去し、同じハンドルで次の区間を始められます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_reset(portable_dsp_c_biquad* filter);
```

[`c_api.h L326`](../portable-dsp/include/portable_dsp/c_api.h#L326) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_destroy`

バイクアッドフィルターの使用を終える — 確保した領域を解放します。以後このハンドルは使えません。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_biquad_destroy(portable_dsp_c_biquad* filter);
```

[`c_api.h L327`](../portable-dsp/include/portable_dsp/c_api.h#L327) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_create`

有限長のインパルス応答を適用する（準備） — 複数ブロックにわたって使うFIRフィルターを作ります。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const double* coefficients, size_t tap_count, portable_dsp_c_fir** result);
```

[`c_api.h L335`](../portable-dsp/include/portable_dsp/c_api.h#L335) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_process`

有限長のインパルス応答を適用する（インターリーブ） — 各チャンネルに指定した係数列を畳み込みます。入力バッファーを直接更新します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_process(
    portable_dsp_c_fir* filter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L342`](../portable-dsp/include/portable_dsp/c_api.h#L342) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_process_planar`

有限長のインパルス応答を適用する（チャンネル別） — 各チャンネルに指定した係数列を畳み込みます。出力先はチャンネルごとに指定します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_process_planar(
    portable_dsp_c_fir* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L346`](../portable-dsp/include/portable_dsp/c_api.h#L346) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_reset`

再生位置の移動後にFIRフィルターをリセットする — 前の区間の状態を消去し、同じハンドルで次の区間を始められます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_reset(portable_dsp_c_fir* filter);
```

[`c_api.h L349`](../portable-dsp/include/portable_dsp/c_api.h#L349) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_destroy`

FIRフィルターの使用を終える — 確保した領域を解放します。以後このハンドルは使えません。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_fir_destroy(portable_dsp_c_fir* filter);
```

[`c_api.h L350`](../portable-dsp/include/portable_dsp/c_api.h#L350) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_compressor_preflight`

コンプレッサーの準備に必要なメモリーを見積もる — 本体を作らずに作業領域のバイト数や不正な設定項目を確認できます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_preflight(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t detector_channels,
    size_t max_events, size_t max_scratch_bytes, const portable_dsp_c_compressor_settings* settings,
    portable_dsp_c_compressor_preflight_result* result);
```

[`c_api.h L398`](../portable-dsp/include/portable_dsp/c_api.h#L398) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_create`

歌の音量差を小さくする（準備） — 複数ブロックにわたって使うコンプレッサーを作ります。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result);
```

[`c_api.h L405`](../portable-dsp/include/portable_dsp/c_api.h#L405) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_create_with_curve`

ブロックの途中で圧縮特性を変える — ブロックごとに最大 max_events 件の変更を扱えるよう準備します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create_with_curve(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t max_events,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result);
```

[`c_api.h L412`](../portable-dsp/include/portable_dsp/c_api.h#L412) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process`

歌の音量差を小さくする（インターリーブ） — 全チャンネル共通のゲインで大きい音を抑えます。入力バッファーを直接更新します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L419`](../portable-dsp/include/portable_dsp/c_api.h#L419) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_planar`

歌の音量差を小さくする（チャンネル別） — 全チャンネル共通のゲインで大きい音を抑えます。出力先はチャンネルごとに指定します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L429`](../portable-dsp/include/portable_dsp/c_api.h#L429) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_sidechain`

キックに合わせてベースの音量を下げる — 別入力の音量に応じて、左右交互に並んだベース音のゲインを調整します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count,
    const float* detector, size_t detector_channels, size_t detector_sample_count);
```

[`c_api.h L440`](../portable-dsp/include/portable_dsp/c_api.h#L440) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_sidechain_planar`

チャンネル別の音声を別入力に合わせて抑える — 検出信号から求めた共通のゲイン変化を各チャンネルに適用します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels);
```

[`c_api.h L449`](../portable-dsp/include/portable_dsp/c_api.h#L449) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_sidechain_curve_planar`

拍に合わせてサイドチェイン圧縮の特性を変える — チャンネル別の音声で、指定フレームを処理する直前に曲線を切り替えます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain_curve_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels,
    const portable_dsp_c_compressor_curve_event* events, size_t event_count);
```

[`c_api.h L461`](../portable-dsp/include/portable_dsp/c_api.h#L461) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_reset`

新しいテイクの圧縮を始める — 圧縮曲線を保ち、前のテイクのゲイン変化を消去します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_reset(portable_dsp_c_compressor* compressor);
```

[`c_api.h L466`](../portable-dsp/include/portable_dsp/c_api.h#L466) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_destroy`

コンプレッサーの使用を終える — 確保した領域を解放します。以後このハンドルは使えません。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_compressor_destroy(portable_dsp_c_compressor* compressor);
```

[`c_api.h L467`](../portable-dsp/include/portable_dsp/c_api.h#L467) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_sample_peak_limiter_create`

サンプルのピークを抑える（準備） — 複数ブロックにわたって使う先読みなしのサンプルピークリミッターを作ります。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels, double ceiling_db,
    size_t release_frames, portable_dsp_c_sample_peak_limiter** result);
```

[`c_api.h L474`](../portable-dsp/include/portable_dsp/c_api.h#L474) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_process`

サンプルのピークを抑える（インターリーブ） — チャンネル間でゲインを連動させてピークを抑えます。入力バッファーを直接更新します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_process(
    portable_dsp_c_sample_peak_limiter* limiter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L481`](../portable-dsp/include/portable_dsp/c_api.h#L481) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_process_planar`

サンプルのピークを抑える（チャンネル別） — チャンネル間でゲインを連動させてピークを抑えます。出力先はチャンネルごとに指定します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_process_planar(
    portable_dsp_c_sample_peak_limiter* limiter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L488`](../portable-dsp/include/portable_dsp/c_api.h#L488) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_reset`

再生位置の移動後にサンプルピークリミッターをリセットする — 前の区間の状態を消去し、同じハンドルで次の区間を始められます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_reset(
    portable_dsp_c_sample_peak_limiter* limiter);
```

[`c_api.h L491`](../portable-dsp/include/portable_dsp/c_api.h#L491) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_destroy`

サンプルピークリミッターの使用を終える — 確保した領域を解放します。以後このハンドルは使えません。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_destroy(
    portable_dsp_c_sample_peak_limiter* limiter);
```

[`c_api.h L493`](../portable-dsp/include/portable_dsp/c_api.h#L493) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_max_lookahead_frames`

メモリーの上限に合わせて先読み幅を決める — 先読み可能な最大フレーム数が分かります。0なら先読みできません。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_max_lookahead_frames(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t max_history_bytes, size_t* result);
```

[`c_api.h L500`](../portable-dsp/include/portable_dsp/c_api.h#L500) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_create_lookahead`

出力前にピークを検出する — 履歴用メモリーの範囲で、指定した先読み時間のリミッターを作ります。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_create_lookahead(
    double sample_rate_hz, size_t max_block_frames, size_t channels, double ceiling_db,
    size_t release_frames, size_t lookahead_frames, size_t max_history_bytes,
    portable_dsp_c_sample_peak_limiter** result);
```

[`c_api.h L507`](../portable-dsp/include/portable_dsp/c_api.h#L507) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_latency_frames`

処理したトラックのタイミングを他のトラックに合わせる — 遅延補正に使うフレーム数が分かります。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_latency_frames(
    const portable_dsp_c_sample_peak_limiter* limiter, size_t* result);
```

[`c_api.h L511`](../portable-dsp/include/portable_dsp/c_api.h#L511) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_drain`

先読み処理後の曲末を書き出す — 残った音声をインターリーブ形式で取り出し、書き込んだフレーム数を確認できます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_drain(
    portable_dsp_c_sample_peak_limiter* limiter, float* interleaved, size_t capacity_frames,
    size_t sample_count, size_t* written);
```

[`c_api.h L519`](../portable-dsp/include/portable_dsp/c_api.h#L519) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_drain_planar`

曲末をチャンネル別に受け取る — 残った音声を各バッファーに書き込み、実際のフレーム数を返します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_drain_planar(
    portable_dsp_c_sample_peak_limiter* limiter, float* const* outputs, size_t capacity_frames,
    size_t channel_count, size_t* written);
```

[`c_api.h L528`](../portable-dsp/include/portable_dsp/c_api.h#L528) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sine_voice_create`

単音のメロディーを鳴らす（準備） — 複数ブロックにわたって使う単音の正弦波音源を作ります。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    size_t attack_frames, size_t release_frames, size_t max_events, portable_dsp_c_sine_voice** result);
```

[`c_api.h L550`](../portable-dsp/include/portable_dsp/c_api.h#L550) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_render`

単音のメロディーを鳴らす（インターリーブ） — ノートイベントに合わせて正弦波を書き込みます。出力バッファーを上書きします。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_render(
    portable_dsp_c_sine_voice* voice, float* output, size_t frames, size_t sample_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L565`](../portable-dsp/include/portable_dsp/c_api.h#L565) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_render_planar`

単音のメロディーを鳴らす（チャンネル別） — ノートイベントに合わせて正弦波を書き込みます。出力先はチャンネルごとに指定します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_render_planar(
    portable_dsp_c_sine_voice* voice, float* const* outputs, size_t frames, size_t channel_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L574`](../portable-dsp/include/portable_dsp/c_api.h#L574) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_reset`

再生位置の移動後に単音の正弦波音源をリセットする — 前の区間の状態を消去し、同じハンドルで次の区間を始められます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_reset(portable_dsp_c_sine_voice* voice);
```

[`c_api.h L577`](../portable-dsp/include/portable_dsp/c_api.h#L577) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_destroy`

単音の正弦波音源の使用を終える — 確保した領域を解放します。以後このハンドルは使えません。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_destroy(portable_dsp_c_sine_voice* voice);
```

[`c_api.h L578`](../portable-dsp/include/portable_dsp/c_api.h#L578) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_create`

和音を鳴らす（準備） — 複数ブロックにわたって使う複音の正弦波音源を作ります。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_sine_voice_pool_settings* settings, portable_dsp_c_sine_voice_pool** result);
```

[`c_api.h L593`](../portable-dsp/include/portable_dsp/c_api.h#L593) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_render`

和音を鳴らす（インターリーブ） — 用意した同時発音数の範囲で複数の正弦波を合成します。出力バッファーを上書きします。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_render(
    portable_dsp_c_sine_voice_pool* pool, float* output, size_t frames, size_t sample_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L601`](../portable-dsp/include/portable_dsp/c_api.h#L601) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_render_planar`

和音を鳴らす（チャンネル別） — 用意した同時発音数の範囲で複数の正弦波を合成します。出力先はチャンネルごとに指定します。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_render_planar(
    portable_dsp_c_sine_voice_pool* pool, float* const* outputs, size_t frames, size_t channel_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L606`](../portable-dsp/include/portable_dsp/c_api.h#L606) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_reset`

再生位置の移動後に複音の正弦波音源をリセットする — 前の区間の状態を消去し、同じハンドルで次の区間を始められます。

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_reset(portable_dsp_c_sine_voice_pool* pool);
```

[`c_api.h L609`](../portable-dsp/include/portable_dsp/c_api.h#L609) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_destroy`

複音の正弦波音源の使用を終える — 確保した領域を解放します。以後このハンドルは使えません。

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_destroy(portable_dsp_c_sine_voice_pool* pool);
```

[`c_api.h L610`](../portable-dsp/include/portable_dsp/c_api.h#L610) · [↑ Portable DSP](#dsp-sine_voice_create)

### `ostf_hpss_v1`

短い録音をメモリー上で分ける — 原音と同じ長さの調波成分と打撃成分を別々に受け取れます。

```c
int ostf_hpss_v1(const float *input, size_t frames, unsigned channels,
                 unsigned sample_rate_hz, float *harmonic, float *percussive);
```

[`ostf_hpss.h L13`](../source-separation/include/ostf_hpss.h#L13) · [↑ HPSS](#hpss)

### `ostf_separation_method_v1`

分離方式の一覧を作る — 番号ごとに方式名が分かります。NULLで終了します。

```c
const char *ostf_separation_method_v1(size_t index);
```

[`ostf_hpss.h L18`](../source-separation/include/ostf_hpss.h#L18) · [↑ HPSS](#hpss)

### `ostf_separation_role_v1`

分離後のトラックに名前を付ける — 方式と出力番号から役割名が分かります。該当しない場合はNULLです。

```c
const char *ostf_separation_role_v1(const char *method, size_t output);
```

[`ostf_hpss.h L19`](../source-separation/include/ostf_hpss.h#L19) · [↑ HPSS](#hpss)

### `ostf_hpss_blocks_v1`

長い録音を小分けにして処理する — コールバックで両成分を同時に受け取り、受け入れたフレーム数を確認できます。

```c
int ostf_hpss_blocks_v1(uint64_t frames, unsigned channels, unsigned sample_rate_hz,
                        size_t block_frames, void *user, ostf_hpss_read_v1 read_pcm,
                        ostf_hpss_write_v1 write_pcm, ostf_hpss_cancel_v1 cancel,
                        uint64_t *written_frames);
```

[`ostf_hpss.h L31`](../source-separation/include/ostf_hpss.h#L31) · [↑ HPSS](#hpss)

### `ostf_separation_query_v1`

必要な出力を得られる方式を探す — 機能別に方式の版、モデル情報、各出力の役割を確認できます。

```c
const ostf_separation_info_v1 *ostf_separation_query_v1(const char *capability, size_t index);
```

[`ostf_separation.h L36`](../source-separation/include/ostf_separation.h#L36) · [↑ Separation](#separation)

### `ostf_separation_run_v1`

選択した区間をオフラインで分離する — 時間のそろった音声を役割ごとに受け取れます。状態コードが0のときだけ採用します。

```c
int ostf_separation_run_v1(const char *capability, const char *method,
                           uint64_t input_start, uint64_t frames, unsigned channels,
                           unsigned sample_rate_hz, size_t block_frames, void *user,
                           ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                           ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

[`ostf_separation.h L57`](../source-separation/include/ostf_separation.h#L57) · [↑ Separation](#separation)

### `ostf_separation_run_pitch_v1`

音ごとの周波数を指定して旋律を追う — 指定音高に沿って抽出した音と残差を、原音と同じ時間軸で受け取れます。

```c
int ostf_separation_run_pitch_v1(const ostf_pitch_span_v1 *guide, size_t count,
                                 uint64_t input_start, uint64_t frames, unsigned channels,
                                 unsigned sample_rate_hz, size_t block_frames, void *user,
                                 ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                                 ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

[`ostf_separation.h L76`](../source-separation/include/ostf_separation.h#L76) · [↑ Separation](#separation)
