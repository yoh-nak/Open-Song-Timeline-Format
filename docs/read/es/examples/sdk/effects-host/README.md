# Portable DSP · WASAPI

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/effects-host/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/effects-host/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/effects-host/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/effects-host/README.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted reading guide

[Portable DSP 2026.12.20-rc.5 ZIP](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/portable-dsp-v2026.12.20-rc.5/portable-dsp-2026.12.20-rc.5-3c28cec634e9.zip) · [SHA-256](../../../../../releases/receipts/portable-dsp-v2026.12.20-rc.5.json)

[Ping Pong Delay · C99 / WASAPI · C ABI 1](C-INSERT.md)

<a id="ja"></a>
## ゲインとラウドネスの再生試験

公開版の静的ライブラリを使う独立したC++17ホストです。ゲイン変更をフレーム単位で適用し、1、7、64、127、257、512フレームの順でパケットを分割します。最後のブロックは残りの長さに合わせます。オフラインでは44.1/48 kHzでリセットして曲頭から再生し、変更を1件落とした対照で差を検出します。ゲインは別計算の波形と全サンプルを比較し、メーターは同じSDKに分割前のパケットを渡した結果と照合します。

Windows x64、Clang 23.1.6、WASAPI共有出力、48 kHz。デバイスには無音だけを送ります。通常の5秒分で497パケットを2988ブロックに分けました。DSP時間の99パーセンタイルは407.3 µs、最大は2433.1 µsで、各パケットの再生時間以内でした。一方、前回の供給完了から次の通知を受けるまで約33.05 ms空き、キューが1回空になりました。容量は30 msです。遅延試験では1秒経過後にホスト側で意図的に供給を止め、約134.36 ms後に空のキューを検出しました。通知間隔には待機とOSのスケジューリングが含まれます。原因、欠落フレーム数、聴感、実DAWの処理期限は判定できません。

デバイス時計を追加した別の測定では、通常の500パケットでキューは空になりませんでした。遅延対照では、原音位置48000の直前から次の計測までにQPCが138.2144 ms進み、IAudioClockは2337フレーム進みました。デバイス位置の単位は毎秒384000です。遅延直前を起点に、再開から200 ms以上たった最初の計測で時計差は4798.552フレーム相当でした。途中で再びキューが空になる場合や記録が短い場合は再開後の差を報告しません。差は欠落サンプル数を示すものではありません。

**ステレオエコーの履歴を保って再開する**　--repeat はゲイン変更後の原音と約125 ms前の音を半分ずつ混ぜます。遅延は48 kHzで6000フレーム、44.1 kHzで5513フレームです。末尾に遅延と同じ長さの無音を確保して最後の反射まで比較します。原音の1、2、4秒を越えた最初のパケット境界で供給を止めます。停止中は曲の位置を固定し、再開後もディレイを保持します。実デバイスに送るのは無音だけです。下表は48 kHzの494パケット、2982ブロックの実測です。再開後の遅延音ピークは最初の6000フレームの混合音から原音成分を引いて求めました。各停止の直前を起点に再開から200 ms以上たった時点の時計差を示します。全サンプルと各パケットのメーター履歴は基準と一致しました。オフラインで履歴を消した対照は2レート計6件すべてで差を検出しました。実際に聴こえる復帰や欠落数は未検証です。

**曲が進む場合の再開**　--advance は停止前の状態を保ったまま、ホストが指定した再開フレームの直前まで原音とゲイン変更を処理し、その区間を出力しません。原音全体と変更履歴が必要です。ラウドネスは出力から除いた区間も含む曲全体を測ります。キュー残量やデバイス時計から再開位置は推定しません。停止中の処理は通常のコールバック外で行います。

48 kHzで全240000フレームの波形とメーター履歴が基準に一致しました。うち16800フレームを内部で処理し、223200フレーム分を無音で供給しました。下表の3回のほかにもキューが2回空になりましたが、明示された移動がないため曲の位置は飛ばしていません。44.1/48 kHzで各8件の境界を検査し、区間内のゲイン変更の欠落と履歴の消去を検出しました。聴感とDAWの処理期限は未検証です。

「--feedback」は左右独立の125 msディレイを原音と等量で混ぜ、遅延音の50%を入力に戻す。SDKのDelayを512フレーム短く設定し、残りはホスト側で保持する。短いブロックの端数は次回に引き継ぐ。原音の出力は待たない。50、125、175 ms分の入力とゲイン変更を順に再処理し、再開後125 msの反復音のピークを照合する。末尾は原音を止めて4周期だけ測定し、まだ音が残る。listen.py は新規フォルダーに同じ弦のような合成音の原音、単発、反復の順でWAVを作る。試聴音はオフライン生成で、無音のWASAPI試験の録音ではない。実DAWでの処理期限は未検証。

引数なしで、5秒分のディレイ単体を旧版と比較する。1回の予備実行後、順番を交互にして11回測定した中央値を下表に示す。全サンプルがビット単位で一致した。新版の無音試験では意図した停止3回に加え、供給間隔36.05 msでキューが1回空になった。原因は未特定。

連続再生では同じ反復音を48 kHzで30秒ずつ、停止を入れずに処理する。--continuous はデバイス周期の3倍、--buffered は6倍の容量を要求する。実測容量は下表の通り。wait_us は書き込み間の通知待ちの合計で、スレッドの再開までを含む。acquire_us は最後の通知からDSP開始までで、時計、残量、バッファ取得を含む。release_us はDSP終了から返却完了まで。30 msではキューが空の2回とも通知待ちが容量を超えた。60 msでは空にならなかったが、通知後の処理が1回12.2002 msに達した。うち12.125 msはDSP開始前だった。容量を増やすと出力待ちも増えうる。各1回の無音試験から原因や音切れは断定できない。

交互試験では、同じ30秒の入力を3周期、6周期の順に3組再生する。各回の開始時にホストを起動し直す。新規フォルダーを指定し、6件の記録を保存する。--check は保存済み記録だけで再集計できる。サンプルレート、周期、時計周波数が同じで、実容量が要求値から1フレーム以内かつ時計の記録順が正しい場合に限り比較する。empty は残量ゼロの観測数で、empty_after_long_wait はそのうち通知待ちが容量の時間を超えた回数。待ちが短くても、通知のタイミングによっては残量ゼロを観測する。欠落した音声の長さは推定しない。

交互試験だけを集計すると30 msで15回、60 msで0回の残量ゼロを観測した。どちらもDSPがパケットの再生時間を1回超えた。60 msでも処理期限は保証できない。

CPU診断は --cpu（3周期）と --cpu-buffered（6周期）で各30秒。DSPの経過時間を測る区間のすぐ外側で、処理スレッドのカーネル時間とユーザー時間の合計、サイクル数を読む。照会の負荷は取得と返却の時間に含まれ、通常の交互試験とは分ける。CPU時間は100 ns単位だが、今回の最小の正の差は15.625 msだった。差がゼロでもCPUは動いている。60 ms設定で10 msを超えた2件は同じ480フレームの中央値139111サイクルを上回った。サイクル数を時間に換算したり、経過時間との差をOSの待機時間とみなしたりはできない。

処理別の測定は前のCPU診断からパケット長を順に読み、同じ30秒の音源とゲイン変更をオフラインで再生成する。ゲインには原音、ディレイにはゲイン適用後、メーターには反復音を含む波形を渡す。chain は全段、packet_meter は全段のうちメーター入力だけをパケット単位にまとめる。どちらもパケット末で履歴を読む。準備と照合を除き、予備実行後に順番を変えて5回測った中央値を示す。全サンプルとメーター履歴を照合した。各段の測定は独立しており、経過時間は加算できない。メーターのサイクル数が最も多く、まとめ処理の短縮効果は再現しなかった。実機の待ち時間や処理期限は再現しない。

メーター単体の測定では、反復音を含む30秒のステレオ信号を使う。48 kHzは過去の実測パケット長、44.1 kHzは合成した10 ms固定分割。push は入力のみ、read_live は測定前にコピーした各パケット末の状態から1回ずつ読み出し、push_live は入力しながら各末尾で読み出す。状態のコピーはオフライン専用で最大4096件。予備実行後に順番を変えて6回測定し、ライブ値の全項目、最終的な統合ラウドネスと範囲を照合した。入力のサイクル数は読み出しの約33～37倍。コピーによるキャッシュ条件の違いがあり、実機で読み出しを省いた場合の短縮量は示さない。

Ping Pong Delay の試聴ではヘッドホンで最初の音を追ってください。原音は左に残り、125 ms後に右、次は左へ戻ります。原音と初回の反復音は入力の50%で、その後は毎回半減します。--ping で同じ演奏の原音、左右独立の反復音、左右交互の反復音を出力します。--ping-tail の測定は別の信号を使います。最初から無音、1秒後に出力を切る、1秒後に原音だけ止めて反復音を残す、の3条件です。先頭1秒で履歴を作り、続く4秒間だけ10 msずつメーターへ入力します。無音でもフィルターと時間軸は進むため処理を省きません。各条件6回の中央値で、実DAWでの負荷は未検証です。

--ping-seek は停止中に原音とゲイン変更を再生成できる場合のオフライン例です。target は再開時に出力する最初のフレームです。前進では [from, target) を出力せず処理し、後退では状態を初期化して [0, target) を再処理します。同じ位置は何もせず、終端以降は拒否します。巻き戻しの処理量は曲頭からの距離に比例します。左右別に各12地点で、再開後257フレームとメーター履歴を照合します。Python はCSVの位置、先頭の左右振幅、メーターの終了位置を検算します。実DAWやコールバック内でのシークは未検証です。

ループ試聴では reset.wav と carry.wav の1、2、3秒直後を聴き比べます。1秒のフレーズを4回再生し、最後に原音を止めて1秒収録します。carry は選択区間 [begin, end) の原音だけを折り返し、左右に返る音とメーター履歴を保ちます。reset は折り返しでディレイを消す対照です。--ping-loop では音を区間末の1フレームに置き、8周後に4周期分の余韻を記録します。全波形とメーターを展開済みの基準と照合し、Python では各周の初回反復位置で重なる音を合算します。オフライン専用で、原音の継ぎ目にクロスフェードは加えません。

--automation の試聴では2周目の最初の音に注目します。原音は1周目の25%に下がり、前の周の反復音はそのまま返ります。dry.wav はゲイン適用後、reset.wav は折り返しでディレイだけを消す対照、carry.wav は履歴を保つ版です。各周の中点でゲインを1に戻し、末尾4096フレーム手前から8192フレームかけて0.25へ下げます。--ping-automation の境界試験では64フレームの変化を前後32フレームずつに分けます。最初の変化はイベント位置からです。反復音には入力時のゲインが反映され、次の周のゲインはかけ直しません。

--redirect の carry.wav と --automation の carry.wav を1.125秒から聴き比べます。新しい試聴例では2周目以降、折り返しでフェードを中断し、直前のゲイン0.625から2048フレームで1に戻します。反復音は前の入力レベルを保ちます。--ping-redirect のオフライン試験は折り返しから0、1、31フレーム後に64フレームの下降を中断し、16フレームで1に戻します。イベント位置が最初の1ステップです。4周分の左右の音とメーター履歴を照合し、最後に4周期の余韻を収録します。

--mix は同じ演奏から原音 dry.wav、50%固定の fixed.wav、Dry/Wet を変える automated.wav を作ります。1秒で右に鳴る原音と、1.125秒で左に返る音を聴き比べてください。2秒の音は原音が消え、2.125秒に反復音が返ります。混合比は直線的に64フレームかけて変更し、原音だけの区間も内部への入力と50%のフィードバックを維持します。--ping-mix は別の検査信号を使い、固定64フレームと1～1025フレームの可変分割で、出力とメーター履歴を照合します。オフラインの実装例です。

--returns の fixed.wav と automated.wav はどちらもDry/Wetを50%に固定します。固定版のフィードバックは50%です。自動版では1秒の音は1回だけ返り、2秒の音は振幅が前回の75%ずつ残ります。3.5秒付近で25%へ下げると、次の反復から速く減衰します。各変更は64フレームです。フィードバックは戻ってきた音を次に送る量なので、0%でも今の反復音は消えません。係数は有限の0以上1未満に限定し、不正値があればブロック全体を処理前に拒否します。出力のクリッピング防止機能はありません。

--both の automated.wav では、1秒の右の音に注目してください。Wetを0%に下げながらフィードバックを75%に上げます。1.125秒の反復音は聞こえませんが、内部では減衰が続き、Wetが100%に戻る1.25秒で右に、1.375秒で左に反復音が現れます。次はフィードバックを0%へ下げ、その32フレーム後からWetを25%へ下げます。3秒で両方とも50%に戻ります。各変更は64フレームの直線補間です。Wetは0～100%、フィードバックは0%以上100%未満の有限値に限ります。--ping-both は試聴音と別の検査信号で各設定と次の反復を検算します。出力リミッターなしのオフライン例です。

停止中のシークを --ping-both-seek で再現します。5秒の入力と両方のイベント列を保持し、前進時は現在位置から、巻き戻し時はディレイ、両ランプ、メーターをリセットして先頭から、移動先の直前まで出力せずに処理します。移動先を含む最大257フレームの左右波形とメーター履歴を連続再生と照合します。巻き戻しの負荷は移動先までの長さに比例します。実DAWの処理期限は未検証です。

--ping-time-seek は短い反復と長い反復を切り替える停止中のシーク例です。短い間隔 L はサンプルレートを8で割って四捨五入したフレーム数、長い間隔は 2L です。両方のフィードバックを常に独立して処理し、出力だけを64フレームで直線的に混ぜます。long_mix は長い方の比率です。途中で巻き戻しても両方の履歴を先頭から復元します。任意の長さへの連続変化や実DAWでの期限は未検証です。

--ping-time-reverse はエコーの間隔を切り替える途中で操作を戻す例です。長い方へ32フレーム進め、短い方へ16フレーム戻し、再び長い方へ切り替えます。GainSmoother は直前の混合比から新しい目標へ64フレームで進み、イベントのフレームで最初の1ステップを適用します。両方の反復音を保持し、停止中のシークで履歴を再構築します。音声の逆再生は行いません。

<a id="en"></a>
## Gain and loudness playback probe

This C++17 reference host links the public static library. Frame-based gain events run across repeating 1, 7, 64, 127, 257 and 512 frame blocks clipped at packet ends. Offline replay resets to the start at 44.1/48 kHz and detects an omitted event. Every sample is checked against independently calculated gain. Meter readings are checked against the same SDK processing unsplit packets.

Windows x64, Clang 23.1.6, shared WASAPI at 48 kHz. Only silence reaches the endpoint. The normal five seconds of source audio used 497 packets and 2988 blocks. DSP p99 was 407.3 µs and maximum 2433.1 µs, always within packet duration. The queue was empty once after a 33.05 ms gap between release and the next serviced notification. Capacity was 30 ms. The delayed run intentionally paused supply after one source second and observed empty padding after 134.36 ms. Gaps include waiting and scheduling. These observations cannot identify the cause, missing frames, audible glitches or DAW deadline compliance.

A separate clock run had no empty queue in 500 normal packets. Across the forced gap at source frame 48000, QPC advanced 138.2144 ms while IAudioClock advanced 2337 frames at 384000 clock units/s. Keep the pre-gap anchor and compare again at the first observation at least 200 ms after resuming. The difference was 4798.552 frame equivalents. A second empty queue or insufficient history suppresses that comparison. Clock divergence alone cannot establish missing samples.

**Resume a stereo echo**　--repeat mixes equal parts of the automated dry signal and its single echo after 6000 frames at 48 kHz or 5513 at 44.1 kHz. Reserve one delay of silence for the final reflection. At the first packet boundary at or after 1, 2 and 4 seconds, pause supply and freeze source time without clearing delay memory. Only silence reaches the endpoint. The table covers 494 packets and 2982 blocks at 48 kHz. Subtract the dry contribution over the first 6000 frames after each stall to measure the wet peak. Each clock difference uses its own pre-stall anchor and the first observation at least 200 ms after resuming. All samples and per-packet meter readings matched. Clearing delay history was detected in six offline controls across both rates. Audible recovery and missing frames remain unverified.

**Resume with advancing source time**　--advance keeps the pre-gap state and silently processes the complete input and gain events up to the exclusive resume frame supplied by the host. This requires retained audio and automation. The meter covers the source including skipped output. Queue depth and device time never set the target. Catch-up runs outside the regular callback.

At 48 kHz the waveform and meter history matched the reference across 240000 frames. The host processed 16800 frames internally and supplied 223200 frames of silence. Two additional empty queues had no explicit source jump. Eight boundary cases per rate at 44.1/48 kHz passed. Controls detected a missing gain step and cleared delay history. Audible recovery and DAW deadlines are unverified.

With --feedback each channel mixes dry and delayed audio equally and feeds half the delayed signal back. The host holds 512 frames of the 125 ms delay and carries partial batches across calls. SDK Delay handles the rest. Dry audio is immediate. Replay retained input and gain events across 50, 125 and 175 ms advances. Check the wet peak over the next period. The four measured tail periods still contain audio. In a new directory listen.py renders the same synthetic plucks dry, with one echo and with feedback. These offline WAVs are separate from silent WASAPI testing. DAW deadlines remain unverified.

Run without arguments to compare five seconds of delay alone. The table gives medians of 11 alternating runs after one warm-up. All samples matched bit for bit. Besides three forced stalls, the new silent run had one empty queue after a 36.05 ms service gap. Cause unknown.

Process the same feedback signal for 30 seconds without injected stalls at 48 kHz. --continuous requests three device periods and --buffered requests six. The table shows actual capacity. wait_us sums event waits including scheduling until return. acquire_us spans the last wake through clock, padding and buffer acquisition up to DSP. release_us covers buffer return after DSP. Both empty queues at 30 ms followed waits exceeding capacity. At 60 ms the queue stayed nonempty, but one service took 12.2002 ms including 12.125 ms before DSP. Extra buffering may increase output latency. One silent run each cannot establish cause or audible dropout.

For three pairs, start a new host for each 30 s input, alternating three and six device periods. Use a new folder for capture or --check to recompute from six existing traces. Require matching sample rates, periods and clock frequencies, actual capacities within one frame of the request and strictly ordered clock intervals. The empty count records zero padding observations. The empty_after_long_wait subset counts waits longer than the buffer duration. Zero padding can also occur after shorter waits. Neither count measures lost audio.

In the alternating set alone, empty counts totaled 15 at 30 ms and zero at 60 ms. DSP exceeded packet duration once per setting. The larger buffer does not guarantee deadlines.

Use --cpu (three periods) and --cpu-buffered (six) for separate 30 s diagnostics. Sample thread kernel plus user time and cycles just outside the DSP wall timer. Queries add overhead to acquisition and release, so keep these runs separate from alternating trials. CPU units are 100 ns but the smallest positive delta observed was 15.625 ms. Zero deltas can accompany CPU work. Both 60 ms overruns exceeded the 480-frame median of 139111 cycles. Do not convert cycles to time or infer OS wait by subtraction.

Offline replay uses the packet sizes from each CPU trace and regenerates the same 30 s signal and automation. Gain receives dry input, delay receives gained audio, and the meter receives the feedback mix. Both full chains read live history at packet ends. Only packet_meter groups meter input by packet. Medians cover five rotations after warm-up, excluding preparation and verification of samples and meter history. Independent elapsed times are not additive. Meter cycles dominated. Grouping did not consistently save time. Device waits and deadlines are outside this replay.

Meter replay uses 30 s of stereo feedback. The 48 kHz packet sizes come from recorded runs. At 44.1 kHz the schedule is synthetic with fixed 10 ms packets. push feeds audio only. read_live reads each saved packet-end state once. push_live feeds audio and reads every packet end. Copies are prepared offline only, up to 4096 packets. Six rotations after warm-up check all live fields and final integrated loudness and range. Input took about 33–37 times the cycles of isolated reads. Cache conditions differ for copies, so this cannot predict savings from skipping reads on a device.

Follow the first note of Ping Pong Delay on headphones. Dry stays left. The echo moves right after 125 ms, then left. Dry and the first echo each use half the input amplitude. Later echoes halve each time. --ping renders dry, independent feedback and alternating echoes. --ping-tail uses separate signals for silence throughout, a hard cut after one second and a continuing tail after the source stops. Prime one second, then time only four seconds of meter input in 10 ms blocks. Silence still advances filters and the timeline. Medians cover six runs each, with no DAW timing claim.

--ping-seek is an offline example with a stopped transport and reproducible input and gain events. The first emitted frame is target. Process [from, target) silently when advancing. Reset and replay [0, target) when rewinding. The current position is a no-op and the end or beyond is rejected. Rewind cost grows with the prefix length. For 12 targets per input side the host checks 257 resumed frames and meter history. Python checks CSV positions, first stereo samples and meter ends. No DAW or callback seek qualification.

Compare reset.wav and carry.wav just after 1, 2 and 3 seconds. Four passes of a one-second phrase end with one second of tail. Only the source wraps over [begin, end). Carry preserves alternating echoes and meter history. Reset clears the delay at each wrap as a control. --ping-loop places an impulse on the last selected frame, runs eight passes and captures four more delay periods. Compare audio and meter history with the expanded reference. Python sums overlapping taps at the first return of each impulse. Offline only, without a source crossfade.

With --automation, listen for the first note on pass two at 25% amplitude while the previous echo continues. dry.wav includes input gain. reset.wav clears only the delay at each wrap and carry.wav preserves it. Restore unity at each midpoint. Start an 8192-frame fade to 0.25 with 4096 frames left. The --ping-automation test uses 32 frames on each side of the wrap, starting on the event frame. Each echo retains its original input gain.

Compare carry.wav from --redirect and --automation at 1.125 s. From pass two the new audition interrupts the fade at each wrap and rises from the previous gain of 0.625 to unity in 2048 frames. Echoes keep their original input levels. The offline --ping-redirect test interrupts a 64-frame fade at offsets 0, 1 and 31 from the wrap. A 16-frame rise takes its first step on the event frame. Check stereo audio and meter history across four passes plus four delay periods of tail.

--mix renders dry.wav, fixed.wav at 50% wet and automated.wav from one performance. Listen for the right note at 1 s returning on the left at 1.125 s. The direct note at 2 s is muted but its echo arrives at 2.125 s. Linear mix ramps last 64 frames. Input and 50% feedback continue while dry. --ping-mix uses separate test signals and compares output and meter history for fixed 64-frame and variable 1–1025-frame blocks. Offline example only.

Compare fixed.wav and automated.wav from --returns. Both keep Dry/Wet at 50%. The fixed version uses 50% feedback. In the automated version the 1 s note echoes once. The 2 s note retains 75% amplitude per repeat. Around 3.5 s the amount drops to 25%, shortening later echoes. Each ramp takes 64 frames. Zero feedback still plays the current return. Only finite values in [0, 1) are accepted. Invalid blocks fail before processing. No output limiter.

In automated.wav from --both, follow the right note at 1 s. Wet falls to 0% as feedback rises to 75%. The 1.125 s return is silent but continues to decay internally. With Wet back at 100%, echoes appear on the right at 1.25 s and left at 1.375 s. Feedback then falls to zero and Wet starts moving to 25% 32 frames later. Both reach 50% at 3 s. Ramps are linear over 64 frames. Finite Wet values include both endpoints of [0, 1]. Feedback excludes 1. --ping-both checks controls and subsequent echoes on a separate test signal. Offline example without limiting.

Run --ping-both-seek with transport stopped. Keep five seconds of PCM and both event lists. Advance silently from the cursor or, for a backward seek, reset the delay, both ramps and meter and replay from zero. Stop before the target. Compare up to 257 stereo frames starting there and meter history with uninterrupted playback. Backward work grows with target time. DAW deadlines are untested.

--ping-time-seek switches between two fixed echo spacings with playback stopped for seeks. L is the sample rate divided by eight, rounded half up to whole frames. Keep independent feedback histories for L and 2L, including the inaudible path. Crossfade only the outputs linearly over 64 frames. long_mix is the share of 2L. Rewind rebuilds both histories from zero. Continuous delay sweeps and DAW deadlines are untested.

--ping-time-reverse changes direction mid-fade. Move toward the longer echo for 32 frames, toward the shorter one for 16, then back toward the longer one. GainSmoother starts each 64-frame ramp from the previous sample’s mix and takes its first step on the event frame. Both echoes keep running. Stopped seeks rebuild their histories. Audio plays forward throughout.

<a id="es"></a>
## Prueba de ganancia y sonoridad

Este anfitrión C++17 enlaza la biblioteca estática publicada. Aplica eventos por fotograma en bloques de 1, 7, 64, 127, 257 y 512, recortados al final de cada paquete. La prueba sin conexión a 44,1/48 kHz reinicia desde el principio y detecta un evento omitido. Cada muestra se compara con una ganancia calculada por separado. El medidor se compara con el mismo SDK sin subdividir los paquetes.

Windows x64, Clang 23.1.6, WASAPI compartido a 48 kHz. Solo se envía silencio. En cinco segundos de audio se procesaron 497 paquetes en 2988 bloques. El percentil 99 fue 407,3 µs y el máximo 2433,1 µs, dentro de la duración del paquete. La cola de 30 ms se vació una vez tras un intervalo de 33,05 ms. Una pausa deliberada tras el primer segundo dejó la cola vacía tras 134,36 ms. El intervalo incluye espera y planificación. No determina la causa, fotogramas perdidos, sonido ni plazos de una DAW.

Otra medición con reloj no registró vacíos en 500 paquetes normales. En la pausa provocada en el fotograma 48000, QPC avanzó 138,2144 ms e IAudioClock avanzó 2337 fotogramas a 384000 unidades por segundo. Desde la misma referencia anterior a la pausa, la primera lectura tras al menos 200 ms de reanudación mostró una diferencia equivalente a 4798,552 fotogramas. Si la cola vuelve a vaciarse o falta historial, se omite esa comparación. La diferencia no permite determinar las muestras perdidas.

**Reanudar el eco estéreo**　--repeat mezcla a partes iguales la señal automatizada y su eco tras 6000 fotogramas a 48 kHz o 5513 a 44,1 kHz. Se reserva silencio al final para la última reflexión. Al alcanzar 1, 2 y 4 segundos se pausa el suministro en el siguiente límite de paquete, conservando el tiempo de la fuente y el historial. Solo se envía silencio. La tabla cubre 494 paquetes y 2982 bloques a 48 kHz. Se resta la señal directa durante los primeros 6000 fotogramas tras cada pausa. La diferencia de reloj se mide desde antes de cada pausa hasta al menos 200 ms después de reanudar. Coincidieron muestras y lecturas. Se detectaron seis borrados de historial sin conexión. Sin verificación audible ni recuento de pérdidas.

**Reanudar con avance de la fuente**　--advance conserva el estado y procesa sin salida el audio y los eventos de ganancia hasta el fotograma de reanudación indicado por el anfitrión, sin incluirlo. Se necesitan el audio y la automatización completos. El medidor incluye los intervalos omitidos. La cola y el reloj del dispositivo no determinan el destino. La recuperación ocurre fuera del callback.

A 48 kHz coincidieron las muestras y el historial de 240000 fotogramas. Se procesaron 16800 internamente y se enviaron 223200 en silencio. Dos vaciados adicionales no provocaron saltos. Pasaron ocho casos por frecuencia a 44,1/48 kHz. Se detectaron un cambio omitido y el borrado del retardo. Sin verificación audible ni de plazos en DAW.

Con --feedback cada canal mezcla por igual la señal directa y la retardada y realimenta el 50 % de la retardada. El anfitrión conserva 512 cuadros de los 125 ms entre llamadas y Delay cubre el resto. La señal directa sale de inmediato. Tras reconstruir la entrada y los cambios de ganancia de 50, 125 y 175 ms, se compara el pico del eco del periodo siguiente. Los cuatro periodos finales aún contienen sonido. En una carpeta nueva listen.py genera la misma pulsación sintética seca, con un eco y con repeticiones. Los WAV se generan sin conexión. WASAPI funciona en silencio y faltan pruebas de plazos en DAW.

Sin argumentos se comparan cinco segundos de retardo aislado. La tabla muestra medianas de 11 ejecuciones alternadas tras un calentamiento. Todas las muestras coincidieron bit a bit. Además de tres pausas forzadas, la cola se vació tras 36,05 ms en silencio. Causa desconocida.

Se procesa la misma señal durante 30 s a 48 kHz sin pausas forzadas. --continuous solicita tres periodos y --buffered seis. La tabla muestra la capacidad real. wait_us suma las esperas hasta reanudar el hilo. acquire_us incluye reloj, cola y adquisición antes del DSP. release_us mide la devolución. Con 30 ms las dos colas vacías siguieron a esperas superiores a la capacidad. Con 60 ms no se vació, pero un servicio duró 12,2002 ms, incluidos 12,125 ms antes del DSP. Más búfer puede añadir latencia. Una prueba silenciosa por ajuste no identifica la causa ni cortes audibles.

Se alternan tres y seis periodos en tres pares, iniciando un proceso por cada entrada de 30 s. Use una carpeta nueva o --check para recalcular con seis registros. Se comprueban frecuencia de muestreo, periodo y frecuencia de reloj comunes, capacidad con tolerancia de un cuadro e intervalos en orden estricto. empty cuenta observaciones de cola vacía. empty_after_long_wait cuenta el subconjunto con esperas superiores a la duración del búfer. También se observan colas vacías con esperas menores. No se deduce la duración del audio perdido.

En la serie alternada se observaron 15 colas vacías con 30 ms y ninguna con 60 ms. El DSP superó la duración del paquete una vez por ajuste. El búfer mayor no garantiza los plazos.

Use --cpu (tres periodos) y --cpu-buffered (seis) durante 30 s por separado. Se miden tiempo de núcleo más usuario y ciclos del hilo justo fuera del intervalo DSP. Las consultas afectan a la adquisición y devolución. No mezcle con la serie alternada. La unidad es 100 ns pero el menor incremento positivo fue 15,625 ms. Un cero no descarta trabajo. Con 60 ms los dos excesos superaron la mediana de 139111 ciclos para 480 cuadros. No convierta ciclos a tiempo ni deduzca la espera del sistema por resta.

La prueba sin conexión regenera 30 s con la automatización y los tamaños de paquete de cada registro. La ganancia recibe el original, el retardo la señal con ganancia y el medidor la mezcla con ecos. Ambas cadenas leen el historial al final del paquete. Solo packet_meter agrupa la entrada del medidor. Se muestran medianas de cinco rotaciones tras el calentamiento, sin preparación ni verificación de muestras e historial. Los tiempos independientes no se suman. El medidor consumió más ciclos. Agrupar no redujo el tiempo de forma consistente. No se reproducen esperas ni plazos del dispositivo.

Se usan 30 s de eco estéreo. A 48 kHz los paquetes proceden de registros y a 44,1 kHz son sintéticos de 10 ms. push solo introduce audio. read_live lee una vez cada estado de fin de paquete copiado previamente. push_live combina ambas operaciones. Se preparan hasta 4096 copias sin conexión. Tras el calentamiento se realizan seis rotaciones y se verifican los campos en vivo, la sonoridad integrada y el rango finales. La entrada consumió entre 33 y 37 veces los ciclos de la lectura. Las copias cambian las condiciones de caché y no predicen el ahorro en el dispositivo.

Con auriculares siga la primera nota de Ping Pong Delay. El original queda a la izquierda y el eco pasa a la derecha a los 125 ms y vuelve a la izquierda. Ambos empiezan al 50 % y cada repetición posterior se reduce a la mitad. --ping genera original, ecos independientes y alternos. --ping-tail usa otras señales con silencio total, corte al segundo o cola activa. Tras un segundo inicial se miden cuatro segundos de entrada al medidor en bloques de 10 ms. El silencio mantiene filtros y reloj. Medianas de seis pruebas, sin validar plazos en DAW.

--ping-seek funciona sin conexión con transporte detenido, entrada y cambios de ganancia reproducibles. target es el primer cuadro emitido. Al avanzar se procesa [from, target) sin emitir. Al retroceder se reinicia y se procesa [0, target). La posición actual no cambia nada y se rechaza el final o más allá. El coste crece con el prefijo. El anfitrión compara 257 cuadros e historial en 12 destinos por canal. Python verifica posiciones, primer par estéreo y fin del medidor. Sin pruebas en DAW ni en callback.

Compare reset.wav y carry.wav justo después de 1, 2 y 3 segundos. La frase de un segundo suena cuatro veces y queda un segundo de cola. Solo la fuente repite [begin, end). Carry conserva ecos e historial. Reset borra el retardo en cada vuelta. --ping-loop usa un impulso en el último cuadro, ocho vueltas y cuatro periodos de cola. Se comparan audio e historial con la referencia expandida. Python suma los ecos superpuestos en cada primer retorno. Solo sin conexión y sin fundido de la fuente.

Con --automation la primera nota de la segunda vuelta suena al 25 % mientras continúa el eco anterior. dry.wav incluye la ganancia. reset.wav borra solo el retardo al volver y carry.wav lo conserva. A mitad de cada vuelta se vuelve a 1. A 4096 cuadros del final comienza una bajada de 8192 cuadros hasta 0,25. --ping-automation usa 32 cuadros a cada lado del límite, desde el cuadro del evento. Cada eco conserva su ganancia original.

Compare carry.wav de --redirect y --automation desde 1,125 s. A partir de la segunda vuelta, el nuevo ejemplo interrumpe la bajada en el límite y vuelve de 0,625 a 1 en 2048 cuadros. Los ecos conservan su nivel original. --ping-redirect interrumpe una bajada de 64 cuadros a 0, 1 y 31 cuadros del límite. La subida de 16 cuadros empieza en el evento. Se comparan estéreo e historial durante cuatro vueltas y cuatro periodos de cola sin conexión.

--mix genera dry.wav, fixed.wav con 50 % de efecto y automated.wav. La nota derecha de 1 s vuelve a la izquierda a 1,125 s. La señal directa de 2 s se silencia pero vuelve a 2,125 s. La mezcla cambia linealmente en 64 cuadros. La entrada y la realimentación del 50 % siguen activas incluso en seco. --ping-mix usa otras señales para comparar audio e historial con bloques fijos de 64 cuadros y variables de 1 a 1025. Solo sin conexión.

Compare fixed.wav y automated.wav de --returns con Dry/Wet al 50 %. La versión fija usa realimentación del 50 %. En la automática la nota de 1 s vuelve una vez. La de 2 s conserva el 75 % de amplitud por eco. Cerca de 3,5 s baja al 25 % y los ecos siguientes decaen más rápido. Cada rampa dura 64 cuadros. Con 0 % aún se oye el retorno actual. Solo se aceptan valores finitos en [0, 1). Se rechaza el bloque inválido antes de procesarlo. Sin limitador de salida.

En automated.wav de --both, siga la nota derecha de 1 s. Wet baja al 0 % y la realimentación sube al 75 %. El eco de 1,125 s se oculta pero sigue decayendo. Con Wet al 100 % vuelve por la derecha a 1,25 s y por la izquierda a 1,375 s. La realimentación baja a cero y 32 cuadros después Wet comienza a bajar al 25 %. Ambos alcanzan el 50 % a los 3 s. Las rampas lineales duran 64 cuadros. Wet admite valores finitos en [0, 1], la realimentación en [0, 1). --ping-both usa otra señal para comprobar los controles y los ecos siguientes. Ejemplo sin conexión ni limitador.

Con el transporte detenido, --ping-both-seek conserva cinco segundos de PCM y ambas listas de eventos. Avanza sin emitir audio desde el cursor. Al retroceder reinicia el retardo, ambas rampas y el medidor y procesa desde cero hasta justo antes del destino. Compara hasta 257 cuadros estéreo desde el destino y el historial del medidor con la reproducción continua. El coste al retroceder crece con la posición de destino. Sin pruebas de plazos en un DAW.

--ping-time-seek cambia entre dos intervalos y realiza los saltos con la reproducción detenida. L es la frecuencia de muestreo dividida entre ocho y redondeada al entero más próximo, con empates hacia arriba. Mantiene historiales independientes para L y 2L y mezcla solo las salidas durante 64 cuadros de forma lineal. long_mix indica la proporción de 2L. Al retroceder reconstruye ambos historiales desde cero. Sin pruebas de barrido continuo ni de plazos en un DAW.

--ping-time-reverse cambia de dirección durante la transición. Avanza hacia el eco largo durante 32 cuadros, vuelve hacia el corto durante 16 y retoma el largo. GainSmoother inicia cada rampa de 64 cuadros desde la mezcla anterior y aplica el primer paso en el cuadro del evento. Conserva ambos ecos y reconstruye su historial al saltar con la reproducción detenida. El audio siempre se reproduce hacia delante.

<a id="zh"></a>
## 增益与响度播放测试

独立 C++17 宿主链接公开静态库。按帧应用增益事件，依次以 1、7、64、127、257、512 帧分块，在包末截短。离线测试在 44.1/48 kHz 下重置并从头播放，能检测缺失事件。逐样本与独立计算的增益比较。响度读数与同一 SDK 不拆包时的结果比较。

Windows x64，Clang 23.1.6，WASAPI 共享模式 48 kHz。设备仅收到静音。正常五秒源音频共 497 包、2988 块。DSP 时间第 99 百分位为 407.3 µs，最大 2433.1 µs，均在包时长内。容量 30 ms 的队列在一次 33.05 ms 的供给间隔后为空。延迟对照在一秒后故意暂停供给，134.36 ms 后检测到空队列。间隔包含等待及系统调度，不能判断原因、丢帧数、听感或 DAW 期限。

另一次时钟测量中，正常播放的 500 个包均未出现空队列。在源帧 48000 处人为延迟时，QPC 前进 138.2144 ms，IAudioClock 以每秒 384000 个单位前进了相当于 2337 帧的位置。从暂停前同一时刻算起，恢复至少 200 ms 后的首次测量显示时钟差相当于 4798.552 帧。若队列再次为空或历史不足，则不报告该差值。时钟差不能确定实际丢失的采样数。

**恢复立体声回声**　--repeat 等量混合自动增益后的原音和延迟音。48 kHz 延迟 6000 帧，44.1 kHz 延迟 5513 帧，末尾预留同样长度的静音。源时间达到 1、2、4 秒后的首个包边界暂停供给，冻结源位置并保留延迟历史。设备仅收到静音。下表为 48 kHz 的 494 包、2982 块实测。每次恢复后前 6000 帧减去干声分量，测得回声峰值。每次从暂停前计算至恢复至少 200 ms 后的首次时钟差。全部采样和逐包读数一致。两个采样率下共六次清空历史的离线对照均检测到差异。未验证听觉恢复和丢帧数。

**源时间继续前进时恢复**　--advance 保留暂停前的状态，在常规回调外处理到宿主指定的恢复帧之前，不输出该区间。需要完整原音与增益事件。响度历史包含跳过的源区间。恢复位置不从队列或设备时钟推算。

48 kHz 下全部 240000 帧波形和响度历史与基准一致。内部处理 16800 帧，向设备提供 223200 帧静音。另两次队列为空时没有明确的跳转指令，未跳过源帧。44.1/48 kHz 各通过八个边界测试，并检测到增益事件缺失和延迟历史清空。未验证听感和 DAW 期限。

--feedback 对左右声道分别等量混合原声与延迟声，并将延迟声的 50% 反馈到输入。宿主缓存 512 帧，不足一批的部分保留到下次调用，SDK Delay 补足 125 ms 的其余帧。原声立即输出。依次补算 50、125、175 ms 的输入与增益事件，再核对下一周期的回声峰值。末尾只测四个周期，仍有余音。listen.py 在新目录中用同一合成拨弦声生成原声、单次回声和反馈回声 WAV。试听文件为离线生成，WASAPI 测试静音，尚未验证 DAW 处理时限。

不带参数运行可单独比较五秒延迟处理。下表为预热一次后交替运行 11 次的中位数，所有采样逐位一致。新版静音测试除三次强制暂停外，另一次供给间隔为 36.05 ms，队列为空，原因未知。

同一反馈信号以 48 kHz 连续处理 30 秒，不强制暂停。--continuous 请求三个设备周期，--buffered 请求六个。下表为实际容量。wait_us 合计事件等待至线程恢复的时间。acquire_us 包含最后一次唤醒后查询时钟、队列和获取缓冲区的时间。release_us 为 DSP 后归还缓冲区的时间。30 ms 下两次队列为空前的等待均超过容量。60 ms 下队列未空，但一次服务耗时 12.2002 ms，其中 DSP 前耗时 12.125 ms。增加缓冲可能增加输出延迟。每种设置仅静音测量一次，无法确定原因或可闻断音。

按三个、六个设备周期交替播放三组，每次启动新进程处理同一段 30 秒输入。指定新目录录制，或用 --check 重新汇总已有的六份记录。要求采样率、周期和时钟频率一致，实际容量与请求相差不超过一帧，且各次时钟区间严格有序。empty 为队列为空的观测次数，其中等待超过缓冲时长的次数记为 empty_after_long_wait。较短的等待后也可能出现空队列。不能据此推断丢失的音频时长。

仅统计交替测试，30 ms 下队列为空共 15 次，60 ms 下为零。两种设置下 DSP 耗时各有一次超过包时长。较大缓冲区也不能保证处理时限。

--cpu（三周期）与 --cpu-buffered（六周期）各诊断 30 秒。在 DSP 计时区间外紧邻两端读取线程内核与用户时间之和及周期数。查询开销计入获取与归还，不能与交替测试混合。CPU 时间单位为 100 ns，但实测最小正增量为 15.625 ms。增量为零仍可能执行了计算。60 ms 设置下两次超时的周期数均高于 480 帧的中位数 139111。不能把周期换算为时间，也不能相减推算系统等待时间。

离线重放按 CPU 记录中的包长重新生成 30 秒信号和自动化。增益接收原声，延迟接收增益处理后的信号，表头接收含回声的混音。两条完整链均在包末读取历史，仅 packet_meter 按包合并表头输入。预热后轮换顺序测量五次，取中位数，排除准备和采样及历史核对时间。各项独立耗时不能相加。表头周期数最高，合并输入未能稳定缩短时间。不重现设备等待和处理时限。

使用 30 秒立体声回声。48 kHz 采用实测包长，44.1 kHz 采用合成的固定 10 ms 分包。push 仅输入音频，read_live 对预先复制的每个包末状态读取一次，push_live 在输入时逐包读取。仅离线准备最多 4096 份副本。预热后轮换六次，核对全部实时读数及最终综合响度和响度范围。输入周期数约为读取的 33 至 37 倍。副本的缓存条件不同，不能据此推算设备上省去读取的收益。

戴耳机听 Ping Pong Delay 的首音。原声留在左侧，125 ms 后回声到右侧，再回到左侧。原声与首次回声均为输入振幅的一半，后续逐次减半。--ping 输出原声、独立反馈与交替回声。--ping-tail 另用三种信号测量，全程静音、一秒后切断输出、一秒后停止原声并保留尾音。先建立一秒历史，再按 10 ms 分块测量四秒表头输入。静音时仍推进滤波器和时间轴。各取六次中位数，未验证 DAW 处理时限。

--ping-seek 是停止播放后可重建输入与增益事件的离线示例。target 是恢复输出的首帧。前进时静默处理 [from, target)，后退时重置并重放 [0, target)。当前位置不做处理，拒绝终点及更远的位置。回退成本随前缀长度增加。宿主逐输入声道在 12 个位置核对恢复后的 257 帧及表头历史。Python 核对 CSV 位置、首帧左右振幅和表头结束位置。未验证 DAW 或回调内跳转。

比较 reset.wav 和 carry.wav 在第 1、2、3 秒刚过时的效果。一秒乐句重复四次，末尾保留一秒尾音。仅原声在 [begin, end) 循环。carry 保留交替回声与表头历史，reset 在折返时清空延迟。--ping-loop 在选区末帧放置脉冲，播放八遍并保留四个延迟周期。将波形与表头历史同展开的参考结果比较。Python 在每次首次回声处叠加所有重合回声。仅限离线，不对原声交叉淡化。

使用 --automation 试听第二遍的首音，振幅降至 25%，上一遍的回声继续。dry.wav 已应用输入增益，reset.wav 仅在折返时清空延迟，carry.wav 保留历史。每遍中点恢复增益 1，在末尾前 4096 帧开始用 8192 帧降至 0.25。--ping-automation 测试在折返前后各用 32 帧，从事件帧开始变化。回声保留原输入增益。

从 1.125 秒开始比较 --redirect 与 --automation 的 carry.wav。新示例从第二遍开始在折返处中断渐弱，从前一帧的增益 0.625 用 2048 帧恢复到 1，已有回声保留原输入电平。--ping-redirect 离线测试在折返后第 0、1、31 帧中断 64 帧渐弱，从事件帧开始用 16 帧恢复到 1。核对四遍立体声音频和表头历史，末尾保留四个延迟周期。

--mix 使用同一演奏生成原声 dry.wav、固定 50% 湿声的 fixed.wav 和自动混合的 automated.wav。第 1 秒的右声道原声在 1.125 秒从左侧返回。第 2 秒的原声静音，但回声在 2.125 秒出现。混合比例在 64 帧内线性变化。纯干声时仍保持输入与 50% 反馈。--ping-mix 另用测试信号，以固定 64 帧和可变 1 至 1025 帧核对输出和表头历史。仅离线示例。

比较 --returns 生成的 fixed.wav 和 automated.wav，两者的 Dry/Wet 均为 50%。固定版反馈为 50%。自动版第 1 秒的音只返回一次，第 2 秒的音每次保留前一次振幅的 75%。约 3.5 秒时降至 25%，后续回声衰减加快。每次渐变持续 64 帧。反馈为零时仍能听到当前回声。仅接受 [0, 1) 内的有限值，处理前拒绝含非法值的整块。无输出限幅器。

试听 --both 的 automated.wav，注意第 1 秒的右声道音符。Wet 降至 0%，反馈升至 75%。1.125 秒的回声听不见，但内部仍在衰减。Wet 恢复至 100% 后，1.25 秒从右侧、1.375 秒从左侧返回。随后反馈降至零，32 帧后 Wet 开始降至 25%。第 3 秒两者均回到 50%。线性渐变持续 64 帧。Wet 接受 [0, 1] 内有限值，反馈接受 [0, 1) 内有限值。--ping-both 另用测试信号核对参数及后续回声。仅离线示例，无输出限幅器。

停止播放后运行 --ping-both-seek，保留五秒 PCM 和两组事件。前进时从当前位置静默处理，后退时重置延迟、两条渐变曲线和电平表，从零开始处理到目标帧之前。将从目标帧开始的最多 257 帧立体声及电平表历史与连续播放比较。后退的计算量随目标位置增加。未验证实际 DAW 的处理时限。

--ping-time-seek 在两种固定延迟间切换，跳转时停止播放。L 为采样率除以八再四舍五入得到的帧数。持续独立处理 L 和 2L 的反馈，只将输出做 64 帧线性交叉淡化。long_mix 为 2L 的比例。后退时从头重建两条路径的历史。未测试连续扫动延迟时间或实际 DAW 的处理时限。

--ping-time-reverse 在交叉淡化途中改变方向。先向长延迟过渡 32 帧，再向短延迟返回 16 帧，然后再次转向长延迟。GainSmoother 从上一帧的混合比例开始新的 64 帧渐变，在事件帧应用第一步。两条路径持续运行，停止播放后跳转时重建历史。音频始终正向播放。

[ping-time-reverse.csv](../../../../../../examples/sdk/effects-host/ping-time-reverse.csv) · 25 × 2 · 44.1/48 kHz

| 48 kHz · target | long_mix | L channel | R channel | meter end |
|---|---:|---:|---:|---:|
| 59999 | 0.5 | 0 | 0 | 60256 |
| 60000 | 0.4921875 | 0.190429688 | 0.24609375 | 60257 |
| 60015 | 0.375 | 0 | 0 | 60272 |
| 60016 | 0.384765625 | 0 | 0 | 60273 |

[ping-time-seek.csv](../../../../../../examples/sdk/effects-host/ping-time-seek.csv) · 22 × 2 · 44.1/48 kHz · L = 5513 / 6000

| 48 kHz · target | long_mix | L channel | R channel | meter end |
|---|---:|---:|---:|---:|
| 59999 | 0.5 | 0 | 0 | 60256 |
| 60000 | 0.515625 | 0.181640625 | 0.2578125 | 60257 |
| 66000 | 1 | 0 | 0 | 66257 |
| 72000 | 1 | 0.375 | 0 | 72257 |

[ping-both-seek.csv](../../../../../../examples/sdk/effects-host/ping-both-seek.csv) · 18 × 2 · 44.1/48 kHz

| 48 kHz · from → target | replayed | Wet | feedback | L | R | meter end |
|---|---:|---:|---:|---:|---:|---:|
| 48257 → 54000 | 5743 | 0 | 0.75 | 0 | 0 | 54257 |
| 60224 → 60000 | 60000 | 1 | 0.75 | 0.375 | 0 | 60257 |
| 60257 → 66000 | 5743 | 1 | 0.75 | 0 | 0.28125 | 66257 |
| 144257 → 60000 | 60000 | 1 | 0.75 | 0.375 | 0 | 60257 |

[ping-both.csv](../../../../../../examples/sdk/effects-host/ping-both.csv) · 44.1/48 kHz · 72 checks + 72 delayed returns

    automated.wav · 48 kHz · absolute PCM24 peaks over 100 ms
    start (s)    1.000    1.125    1.250    1.375    1.500
    L                0        0    16583  2193900     9328
    R          3900266        0  2925200    12437  1645425

[ping-returns.csv](../../../../../../examples/sdk/effects-host/ping-returns.csv) · 44.1/48 kHz · 36 positions + 36 delayed returns

    output = 0.5 × dry + 0.5 × delayed
    send   = dry + feedback × delayed
    48 kHz · automated.wav · PCM24 absolute peaks
    note       direct      +125 ms    +250 ms    +375 ms    +500 ms    +625 ms
    1 s        1950133     1950133          0          0          0          0
    2 s        1933594     1933594    1450195    1087646     815735     611801
    3 s        1982494     1982494    1486871    1115153     836365     209091

[ping-mix.csv](../../../../../../examples/sdk/effects-host/ping-mix.csv) · 44.1/48 kHz · 19 positions × 2 rates

    output = (1 - wet) × dry + wet × delayed
    send   = dry + 0.5 × delayed
    48 kHz · frame      0     47999     53999     54031    143999
    wet                50%       0%       50%      100%       50%

[ping-redirect.csv](../../../../../../examples/sdk/effects-host/ping-redirect.csv) · 44.1/48 kHz · 2 channels × 3 offsets × 3 wraps × 7 positions × 2 rates

    44.1 kHz · 5514 frames · left input 0.5 · event at first wrap
    frame           5513        5514          5515        5529
    dry L           0.3125      0.32421875    0.3359375   0.5
    echo R          0.25        0.25          0.25        0.25

[ping-automation.csv](../../../../../../examples/sdk/effects-host/ping-automation.csv) · 44.1/48 kHz · 2 channels × 3 lengths × 7 wraps × 5 positions × 2 rates

    44.1 kHz · 5514 frames · left input 0.5 · delay 5513
    frame              5513         5514         5545
    dry L              0.3125       0.306640625  0.125
    carry R            0.25         0.25         0.25
    reset R            0.25         0            0

[ping-loop.csv](../../../../../../examples/sdk/effects-host/ping-loop.csv) · 44.1/48 kHz · 2 channels × 4 lengths × 8 passes × 2 rates

    48 kHz · L input 0.5 · loop = delay = 6000 frames
    output frame     11999     17999     23999     29999
    L                0.250     0.375     0.375     0.40625
    R                0.250     0.250     0.3125    0.3125
    R (reset)        0         0         0         0

[ping-seek.csv](../../../../../../examples/sdk/effects-host/ping-seek.csv) · 44.1/48 kHz · 2 input channels × 12 targets × 2 rates

    44.1 kHz · left impulse 44099 · delay 5513 frames
    target          49611     49612     49613     55125
    left                0         0         0      0.25
    right               0       0.5         0         0

### Ping Pong Delay · stereo PCM24 · 48 kHz

    dry.wav → feedback.wav → ping-pong.wav

    ms        0       125       250       375       500
    L       0.500      ·       0.250       ·       0.0625
    R         ·      0.500       ·       0.125       ·

[ping-tail.csv](../../../../../../examples/sdk/effects-host/ping-tail.csv) · LoudnessMeter.push · median million cycles / 4 s

| Hz | Delay frames | Silence | Cut | Tail |
|---:|---:|---:|---:|---:|
| 44100 | 5513 | 39.386 | 42.262 | 40.244 |
| 48000 | 6000 | 43.987 | 44.077 | 43.537 |

### LoudnessMeter · 30 s · median million cycles

| Schedule | Packets | push | read_live | push_live |
|---|---:|---:|---:|---:|
| [44.1 kHz · 441 frames](../../../../../../examples/sdk/effects-host/44100-meter.csv) | 3000 | 299.892 | 9.070 | 307.719 |
| [48 kHz · cpu.csv](../../../../../../examples/sdk/effects-host/cpu-meter.csv) | 2973 | 326.633 | 8.794 | 335.749 |
| [48 kHz · cpu-buffered.csv](../../../../../../examples/sdk/effects-host/cpu-buffered-meter.csv) | 2959 | 325.906 | 9.023 | 334.577 |

[stages.py](../../../../../../examples/sdk/effects-host/stages.py) · 48 kHz · 1,440,000 frames · median ms / million cycles

| Stage | [cpu-stages.csv](../../../../../../examples/sdk/effects-host/cpu-stages.csv) | [cpu-buffered-stages.csv](../../../../../../examples/sdk/effects-host/cpu-buffered-stages.csv) | [cpu-buffered-repeat-stages.csv](../../../../../../examples/sdk/effects-host/cpu-buffered-repeat-stages.csv) |
|---|---:|---:|---:|
| gain | 1.486 / 4.644 | 1.409 / 4.513 | 1.279 / 4.248 |
| delay | 9.485 / 15.613 | 4.753 / 15.612 | 9.580 / 16.564 |
| meter | 195.840 / 336.582 | 147.886 / 340.237 | 203.709 / 337.844 |
| chain | 167.429 / 362.146 | 167.623 / 356.316 | 249.245 / 353.663 |
| packet_meter | 190.701 / 355.897 | 168.063 / 358.884 | 155.427 / 353.947 |

[GetThreadTimes](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-getthreadtimes) · [QueryThreadCycleTime](https://learn.microsoft.com/en-us/windows/win32/api/realtimeapiset/nf-realtimeapiset-querythreadcycletime)

| 48 kHz · 30 s | Capacity (ms) | CPU Δ = 0 / packets | Empty | DSP > packet | Max DSP (ms) |
|---|---:|---:|---:|---:|---:|
| [cpu.csv](../../../../../../examples/sdk/effects-host/cpu.csv) | 30 | 2970 / 2973 | 3 | 0 | 9.2097 |
| [cpu-buffered.csv](../../../../../../examples/sdk/effects-host/cpu-buffered.csv) | 60 | 2956 / 2959 | 0 | 2 | 13.9539 |

    480 frames · 10 ms       DSP (ms)     cycles    CPU Δ (100 ns)
    start 881760              10.9478     433484                 0
    start 941280              13.9539     616546                 0

[alternate.py](../../../../../../examples/sdk/effects-host/alternate.py) · [6 × 30 s · 48 kHz · summary.csv](../../../../../../examples/sdk/effects-host/alternating/summary.csv)

| Run | Capacity (ms) | Packets | Max wait (ms) | Empty | Empty after wait > capacity | DSP > packet | Service > 10 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| [01-continuous.csv](../../../../../../examples/sdk/effects-host/alternating/01-continuous.csv) | 30 | 2983 | 50.0773 | 3 | 1 | 1 | 1 |
| [02-buffered.csv](../../../../../../examples/sdk/effects-host/alternating/02-buffered.csv) | 60 | 2962 | 57.4738 | 0 | 0 | 0 | 0 |
| [03-continuous.csv](../../../../../../examples/sdk/effects-host/alternating/03-continuous.csv) | 30 | 2985 | 25.8712 | 1 | 0 | 0 | 2 |
| [04-buffered.csv](../../../../../../examples/sdk/effects-host/alternating/04-buffered.csv) | 60 | 2976 | 39.5383 | 0 | 0 | 1 | 1 |
| [05-continuous.csv](../../../../../../examples/sdk/effects-host/alternating/05-continuous.csv) | 30 | 2959 | 58.0731 | 11 | 10 | 0 | 0 |
| [06-buffered.csv](../../../../../../examples/sdk/effects-host/alternating/06-buffered.csv) | 60 | 2986 | 50.8031 | 0 | 0 | 0 | 1 |

| WASAPI · 48 kHz | Capacity (ms) | Packets | Max wait (ms) | DSP p99 (µs) | Empty | Service > 10 ms |
|---|---:|---:|---:|---:|---:|---:|
| [continuous.csv](../../../../../../examples/sdk/effects-host/continuous.csv) | 30 | 2990 | 52.8858 | 845.9 | 2 | 0 |
| [buffered.csv](../../../../../../examples/sdk/effects-host/buffered.csv) | 60 | 2985 | 49.5489 | 853.6 | 0 | 1 |

    gap_us ≥ wait_us
    service_us = acquire_us + dsp_us + release_us

| Hz | Frames | 1 frame (µs) | 512 frames (µs) |
|---:|---:|---:|---:|
| 44100 | 220500 | 3072.7 | 772.4 |
| 48000 | 240000 | 3395.9 | 818.5 |

[feedback-block.csv](../../../../../../examples/sdk/effects-host/feedback-block.csv) · 48 kHz · 455 packets · 2750 output blocks + 112 catch-up blocks · DSP p99 365.2 µs · max 1003.9 µs

[feedback.csv](../../../../../../examples/sdk/effects-host/feedback.csv) · 48 kHz · 458 packets · 2762 output blocks + 112 catch-up blocks

| Source advance (ms) | Resume frame | Wet peak | Catch-up (µs) |
|---:|---:|---:|---:|
| 50 | 50400 | 0.189872 | 216.5 |
| 125 | 102000 | 0.044535 | 532.2 |
| 175 | 200640 | 0.231002 | 717.8 |

    125 ms × 4    0.187080 → 0.093540 → 0.046770 → 0.023385

[listen.py](../../../../../../examples/sdk/effects-host/listen.py) · dry.wav → single.wav → feedback.wav · stereo PCM24 · 48 kHz · 5 s

[advance.csv](../../../../../../examples/sdk/effects-host/advance.csv) · 48 kHz · 453 packets · 2744 output blocks + 112 catch-up blocks

| Source [first, resume) | Skipped frames | Catch-up (µs) | Wet peak (linear) |
|---|---:|---:|---:|
| [48000, 50400) | 2400 | 173.1 | 0.2500 |
| [96000, 102000) | 6000 | 489.3 | 0.0625 |
| [192240, 200640) | 8400 | 617.4 | 0.2500 |

[repeat.csv](../../../../../../examples/sdk/effects-host/repeat.csv) · 48 kHz · DSP p99 404.9 µs · max 830.7 µs

| Source frame | Supply gap (ms) | Wet peak (linear) | QPC − device (frames, ≥200 ms) |
|---:|---:|---:|---:|
| 48000 | 142.700 | 0.2500 | 5279.770 |
| 96000 | 134.049 | 0.0625 | 4802.088 |
| 192000 | 130.739 | 0.0625 | 4798.330 |

[host.cpp](../../../../../../examples/sdk/effects-host/host.cpp) · [check.py](../../../../../../examples/sdk/effects-host/check.py) · [normal.csv](../../../../../../examples/sdk/effects-host/normal.csv) · [delayed.csv](../../../../../../examples/sdk/effects-host/delayed.csv)

```text
ReleaseBuffer            next service
0 ms ├──────────────┤ 30 ms capacity
     ├────────────────┤ 33.05 ms normal
     ├──────────────────────────────────────────────────────────────────┤ 134.36 ms delayed
```

[clock-normal.csv](../../../../../../examples/sdk/effects-host/clock-normal.csv) · [clock-delayed.csv](../../../../../../examples/sdk/effects-host/clock-delayed.csv)

    QPC frames    = Δqpc_100ns × hz / 10000000
    device frames = Δposition × hz / clock_hz
    6634.2912 − 2337 = 4297.2912 frames
    ≥ 200 ms          4798.552 frames

Windows x64 · LLVM-MinGW · PowerShell 7 · Python 3 · Ninja
($env:DSP_SOURCE = extracted Portable DSP root, working directory = examples/sdk/effects-host)

```powershell
cmake -G Ninja -S "$env:DSP_SOURCE" -B build -DCMAKE_CXX_COMPILER=clang++ -DCMAKE_BUILD_TYPE=Release
cmake --build build
cmake --install build --prefix "$PWD/install"
clang++ -std=c++17 -O2 -static -Iinstall/include host.cpp install/lib/libportable_dsp.a -lole32 -luuid -o host.exe
./host.exe
./host.exe --wasapi > run.csv
./host.exe --delayed > control.csv
python check.py run.csv control.csv
python check.py clock-normal.csv clock-delayed.csv
./host.exe --repeat > echo.csv
python check.py --repeat echo.csv
./host.exe --advance > resumed.csv
python check.py --advance resumed.csv
python check.py --advance advance.csv
./host.exe --feedback > loop.csv
python check.py --feedback loop.csv
python check.py --feedback feedback.csv
python check.py --feedback feedback-block.csv
python listen.py ./host.exe listen
./host.exe --continuous > three.csv
./host.exe --buffered > six.csv
python check.py --continuous three.csv
python check.py --continuous six.csv
python -B alternate.py ./host.exe new-runs
python -B alternate.py --check alternating
./host.exe --cpu > profile3.csv
./host.exe --cpu-buffered > profile6.csv
python -B check.py --cpu profile3.csv
python -B check.py --cpu profile6.csv
python -B stages.py ./host.exe cpu.csv new-stages.csv
python -B stages.py ./host.exe cpu-buffered.csv new-buffered-stages.csv
python -B stages.py --check cpu.csv cpu-stages.csv
python -B stages.py --check cpu-buffered.csv cpu-buffered-stages.csv
python -B stages.py --check cpu-buffered.csv cpu-buffered-repeat-stages.csv
python -B stages.py --meter ./host.exe fixed44100 new-44100-meter.csv
python -B stages.py --meter ./host.exe cpu.csv new-cpu-meter.csv
python -B stages.py --meter ./host.exe cpu-buffered.csv new-buffered-meter.csv
python -B stages.py --meter --check fixed44100 44100-meter.csv
python -B stages.py --meter --check cpu.csv cpu-meter.csv
python -B stages.py --meter --check cpu-buffered.csv cpu-buffered-meter.csv
./host.exe --ping-tail > new-ping-tail.csv
python -B listen.py ./host.exe ping-listen --ping
./host.exe --ping-seek > new-ping-seek.csv
python -B check.py --ping-seek new-ping-seek.csv
python -B check.py --ping-seek ping-seek.csv
./host.exe --ping-loop > new-ping-loop.csv
python -B check.py --ping-loop new-ping-loop.csv
python -B check.py --ping-loop ping-loop.csv
python -B listen.py ./host.exe loop-listen --loop
./host.exe --ping-automation > new-ping-automation.csv
python -B check.py --ping-automation new-ping-automation.csv
python -B check.py --ping-automation ping-automation.csv
python -B listen.py ./host.exe automated-listen --automation
./host.exe --ping-redirect > new-ping-redirect.csv
python -B check.py --ping-redirect new-ping-redirect.csv
python -B check.py --ping-redirect ping-redirect.csv
python -B listen.py ./host.exe redirect-listen --redirect
./host.exe --ping-mix > new-ping-mix.csv
python -B check.py --ping-mix new-ping-mix.csv
python -B check.py --ping-mix ping-mix.csv
python -B listen.py ./host.exe mix-listen --mix
./host.exe --ping-returns > new-ping-returns.csv
python -B check.py --ping-returns new-ping-returns.csv
python -B check.py --ping-returns ping-returns.csv
python -B listen.py ./host.exe returns-listen --returns
./host.exe --ping-both > new-ping-both.csv
python -B check.py --ping-both new-ping-both.csv
python -B check.py --ping-both ping-both.csv
python -B listen.py ./host.exe both-listen --both
./host.exe --ping-both-seek > new-ping-both-seek.csv
python -B check.py --ping-both-seek new-ping-both-seek.csv
python -B check.py --ping-both-seek ping-both-seek.csv
./host.exe --ping-time-seek > new-ping-time-seek.csv
python -B check.py --ping-time-seek new-ping-time-seek.csv
python -B check.py --ping-time-seek ping-time-seek.csv
./host.exe --ping-time-reverse > new-ping-time-reverse.csv
python -B check.py --ping-time-reverse new-ping-time-reverse.csv
python -B check.py --ping-time-reverse ping-time-reverse.csv
python -B test_check.py
```
