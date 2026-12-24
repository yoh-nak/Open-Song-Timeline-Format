<a id="portable-dsp-for-c"></a>
# C++向けPortable DSP

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/portable-dsp/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/portable-dsp/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/portable-dsp/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../sdk/portable-dsp/README.md)


Portable DSPのライブラリをC++アプリに組み込むと、音声処理とサイン波音源を利用できます。CMake 3.20以降とC++17対応コンパイラでビルドし、`PortableDSP::portable_dsp` をリンクします。C ABIとCLAPの実行例は任意です。

OSTFリポジトリのルートで `python tools/package_source.py --portable-dsp` を実行すると、現在のコミットのPortable DSPソースを単独ZIPにまとめられます。展開先から下記の手順でビルドできます。`SOURCE.json` は元コミット、`SHA256SUMS.txt` は収録ファイルのチェックサムです。

<a id="reverb-c"></a>
**C ABI 1でオフラインプランを再現する**

単体ソースZIPを展開し、Ninjaと新しいインストール先を使います。独立したC99の例がリンクするのはインストール済みのC共有ライブラリだけです。動的に関数を取得する前に offline-reverb-v1 を照会します。この機能がない旧ライブラリでは利用できません。従来の6プランはそのまま使えます。追加の REVERB_WINDOWS_GOLDEN=ON は Windows x64 Clang 23.1.6 Release（641dae018）とのバイト比較用です。

[c_api.h](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [main.c](../../../../../sdk/portable-dsp/examples/reverb-c/main.c)

```sh
cmake -G Ninja -S . -B build-c -DCMAKE_BUILD_TYPE=Release -DPORTABLE_DSP_BUILD_C_API=ON -DPORTABLE_DSP_BUILD_TESTS=ON
cmake --build build-c --target portable_dsp_c portable_dsp_prepared_heap_tests portable_dsp_loudness_tests
cmake --install build-c --prefix "$PWD/install-c"
cmake -G Ninja -S examples/reverb-c -B replay -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH="$PWD/install-c"
cmake --build replay
ctest --test-dir replay -V
```

終端文字を含まないASCII列を渡し、inspectで設定と出力長を読み取ります。renderの出力は output_frames × 2 個のfloatです。原音とキーにはそれぞれ全体のサンプル数、チャンネル数、レートを渡します。下図は48 kHzでの交互配置です。キーはduck_wetが有効なときだけ渡します。不正な入力や容量不足はINVALID_ARGUMENT、表現できない長さはRESOURCE_LIMIT、メモリ不足はOUT_OF_MEMORYを返し、失敗時は出力を保持します。コールバック内では使用できません。

```text
int32_t portable_dsp_c_reverb_inspect(const char*, size_t, portable_dsp_c_reverb_info*)
int32_t portable_dsp_c_reverb_render(const char*, size_t, const portable_dsp_c_reverb_input*, const portable_dsp_c_reverb_input*, float*, size_t)
M0 M1 ... / L0 R0 L1 R1 ... -> wet <- key M / L R
dry + wet -> L0 R0 L1 R1 ...
```

<a id="playback-probes"></a>
**再生処理とラウドネスの検証**

準備とリセットはコールバック外で行い、シーク後はリセットしてイベントを再適用します。GainSmootherの交互配置では1/0/3/3/5/17/3フレームに分割し、段階変更、ランプ、不正な更新の拒否を照合します。メーターは1/7/64/127/512/3/257で検証します。ヒープ試験はC++のnew/deleteを観測します。Windows x64 LLVM-MinGWのオブジェクト検査では未知の外部呼び出しと間接分岐を拒否します。ランタイム内部の待機やOSによる停止は除外できず、実DAWでの動作や処理期限は保証しません。

どちらも portable-dsp.loudness/1 で44100 Hzと48000 Hzのモノラル・ステレオを検証しました。固定区間は先頭でリセットし [start,end) を入力します。readは履歴を走査して統合値を求め、read_rangeはメモリを確保して並べ替え、LRAを求めます。ライブのpushとread_liveはリセット以降に受理した範囲のピークと10 ms刻みの最大値を保持します。瞬時値と短時間値は100 ms刻みで400 msと3秒の窓が揃ってから表示します。ライブでは統合値とLRAは返しません。容量超過時はブロック全体を拒否し、リセットで履歴を消去します。

打音のあとに無音が続くと、K特性フィルターの内部に極小値が残り、処理負荷が増える場合があります。各フィルターの入力がゼロで内部状態2つの絶対値がともに1e−200未満になったとき、そのフィルターだけをクリアします。ホストの浮動小数点設定、測定窓、API、プランは維持します。C++アプリは再ビルドしてください。

Windows x64のClang 23.1.6で44100/48000 Hz、モノラル・ステレオ、64/256フレームを測定しました。4秒以上の準備後、各条件でpushとread_liveを2048回実行しました。打音後の無音8条件でスレッドのCPUサイクル数の中央値が74〜81%低下し、24条件の読み値の集計値がrc.3と一致しました。各49152回中、ブロックの再生時間を超えた回数は変更前92回、変更後46回でした。サイクル数には計測負荷を含み、待機時間は特定できません。実DAWでの処理期限は未検証です。

[probe_meter_cost.cpp](../../../../../sdk/portable-dsp/examples/probe_meter_cost.cpp) · [rc.3 CSV](../../../../../sdk/portable-dsp/examples/meter-tail-before.csv) · [CSV](../../../../../sdk/portable-dsp/examples/meter-tail-after.csv)

```text
48 kHz L/R 256     median thread cycles after hit
rc.3               ###################### 340316
updated            ####                    63040
```

```sh
clang++ -std=c++17 -O2 -Iinclude examples/probe_meter_cost.cpp -o probe.exe
./probe.exe > meter.csv
```

[loudness-v1.json](../../../../../sdk/portable-dsp/loudness-v1.json) · [playback_callbacks.cpp](../../../../../sdk/portable-dsp/tests/playback_callbacks.cpp)

```sh
ctest --test-dir build-c -R "contract_|prepared_heap|^portable_dsp_loudness$" -V
# Windows x64 LLVM-MinGW
python tests/check_callback_objects.py build-c
```

<a id="offline-reverb"></a>
<a id="reproduce-hall-and-reverse-reverb-offline"></a>
## 通常リバーブとReverse Reverbをオフラインで再現する

ドラムに近い壁からの反射を加えるには plan.space = ReverbSpace::room を、左右に広がる残響には ReverbSpace::plate を選びます。既定は ReverbSpace::hall です。ReverbPlan のサイズが変わるためC++アプリを再ビルドしてください。Hallの保存形式はバイト単位で維持します。RoomとPlateは同じ項目を portable-dsp.offline-room/1 と portable-dsp.offline-plate/1 で保存します。旧版はこれらの識別子を拒否します。未知の空間を指定すると出力を変更せず失敗します。全3種類ともオフラインで通常と逆方向に対応します。

試聴例は room.wav、plate.wav、reverse-room.wav、reverse-plate.wav も作成します。下図は最初の残響から末尾方向、逆方向では先頭方向に数えたフレーム数です。打音を入れるとRoomでは次の反射が明瞭に現れ、Plateでは左右で異なる時刻に音が広がります。

```text
48 kHz       0       17    19                          146
Room L/R     |------------------------------------------|
Plate L      |--------|
Plate R      |----------|
```

開発版ZIPの展開先で、空のインストール先とNinjaを使います。独立した例はインストール済みのCoreだけをリンクします。任意の最終行はPython 3で新しいフォルダーにdry.wav、hall.wav、reverse.wavを作ります。Windowsではreverb_checkに.exeを付けます。

[offline_reverb.hpp](../../../../../sdk/portable-dsp/include/portable_dsp/offline_reverb.hpp) · [main.cpp](../../../../../sdk/portable-dsp/examples/reverb-consumer/main.cpp) · [listen.py](../../../../../sdk/portable-dsp/examples/reverb-consumer/listen.py)

```sh
cmake -G Ninja -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build
cmake --install build --prefix "$PWD/install"
cmake -G Ninja -S examples/reverb-consumer -B check -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH="$PWD/install"
cmake --build check
ctest --test-dir check -V
python examples/reverb-consumer/listen.py check/reverb_check listen
```

```cpp
#include <portable_dsp/offline_reverb.hpp>
// namespace portable_dsp
bool render_offline_reverb(const ReverbPlan&, ReverbInput, ReverbOutput&, ReverbInput key = {});
bool save_reverb_plan(const ReverbPlan&, std::string&);
bool restore_reverb_plan(std::string_view, ReverbPlan&);
```

<a id="input-and-output"></a>
### 入出力

48 kHzのモノラルまたはステレオを交互配置のfloatで渡します。全体のうち事前に読み込んだ区間 [first, first+count) だけを使い、値域は [−1,1] です。モノラルは左右に複製し、出力はクリップせずステレオで返します。空区間、範囲外、不正な値や接続では出力を変えずfalseを返します。メモリ確保の例外は呼び出し側に伝わります。

<a id="sidechain"></a>
### サイドチェーン

duck_wetが有効なときだけ、入力と同じレート・総フレーム数のモノラルまたはステレオのキーを渡します。逆方向でもキーは原音の時間軸で進みます。選択区間の残響だけを圧縮します（−24 dBFS、4対1、アタックとリリースはゼロ）。最大振幅のキーで残響は18 dB下がり、原音成分は0.0875のままです。

<a id="latency-and-dry-placement"></a>
### レイテンシーと原音位置

どちらも入力区間全体を先に確保します。Reverse Reverbは残響経路だけを反転します。出力開始位置は符号付きで first − dry_offset_frames とし、負の開始位置を確保できない場合はkeep_lengthで選択区間に切り詰めます。配置後の原音の遅れはゼロです。反射音との距離は25 msです。下表は [97,9698) の4897に打音を置いた実測値です。

```text
48 kHz        dry_offset_frames   dry    nearest wet   tail_frames
Hall                          0    4800         6000         78030
Reverse                   78030   82830        81630             0
Reverse keep_length           0    4800         3600             0
```

<a id="tail-length"></a>
### 残響の長さ

B = decay_cs × 480 + pre_ms × 48 + 4830 フレームを通常は末尾、逆方向は先頭に加えます。keep_length指定時またはミックスがゼロならBはゼロです。150/25/650で出力は87631フレームです。左の残響の100 msごとの実効値は反射の始まりで0.00354002、遠端で0.000000505でした。書き出し範囲の端にわずかな音が残るため、無音になる時刻や厳密なRT60は示しません。

<a id="save-and-restore"></a>
### 保存と復元

ASCIIのportable-dsp.offline-hall/1にfirst、count、reverse、keep、duck、decay_cs（20〜600）、pre_ms（0〜200）、mix_permille（0〜1000）を空白区切りの整数で保存します。原音とキーは再度渡します。処理途中の状態は保存しません。同じビルドの別プロセスで復元し、各方向701048バイトが一致しました。

**両方ともオフライン専用です。リアルタイム対応を示すにはブロック分割、オートメーション、リセット、シーク、処理期限の実ホスト試験が別途必要です。これらは未実施です。**

<a id="shift-a-steady-note-in-a-wav"></a>
## WAVの持続音を移調する

Pythonのオフライン例では、16〜48 kHzのモノラルPCM16を±600セントまで移調できます。基本周波数が80〜1000 Hzで安定した50ミリ秒から1秒の区間を指定します。推定が不確かな窓や中央値から15セントを超える変動がある場合は処理を中止します。フレーム数と区間外のPCMは変わりません。付加チャンクの複製、フォルマントの保持、Audio Modelの編集計画の実行には未対応です。

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_shift_wav.py examples/sdk/anchored-sustain/source.wav shifted.wav --start-frame 4800 --frame-count 14400 --cents 300
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py shifted.wav --start-frame 10000 --frame-count 4096
```

48 kHzの例では中央の300ミリ秒が440.02 Hzから523.28 Hzに上がりました。前後各100ミリ秒は全サンプルが一致しました。JSONの目標値は予測値です。出力を別途測定してください。

<a id="pitch-shift-v1--preview-and-apply-a-vocal-range"></a>
<a id="pitch-range-v1"></a>
### pitch-shift v1 — 単音歌唱の範囲編集をプレビューして適用する

DAWから `pitch_range.py` をオフラインで起動し、標準入力にUTF-8のJSONオブジェクトを1個渡します。上限4096バイトでキーの重複は拒否します。プレビューでは原音WAVのパスだけを指定します。適用時は新しい出力先を追加し、`action` を `apply` に変え、返された `previewId` を追加します。他の項目は固定です。`sourceSha256` は原音ファイル全体のSHA-256の小文字16進表記です。毎回同じ作業用コピーからハッシュと音声を読みます。DAWは採用直前にクリップと原音の対応を再確認してください。IDは測定値、編集条件、出力PCMの一致確認に使い、権限を付与しません。

原音の先頭を0とし、整数で `[startFrame, startFrame + frameCount)` を指定します。モノラルPCM16、標本化周波数 R は16000〜48000 Hz。ファイル内で W = 4 × ceil(R/80) 以上 R 以下のフレームを選びます。有限の `cents` は−600〜600で、周波数比は 2^(cents/1200) です。0でも音程を検査します。標本化周波数、総フレーム数、区間外のPCM、区間両端のサンプルを保持します。周期の中央値を P フレームとして、加工音の混合比は min(1, 近い側の端からの距離 / (2P)) です。付加チャンクとフォルマントは保持しません。

共通の `analyze_pcm_window` でチャンネル0を測定します。先頭から末尾まで幅Wの窓を間隔W/2以下で均等配置します。平均を引いたRMSが0.001未満、周期候補なし、80〜1000 Hzの範囲外、周期性0.95未満、R/Pからの偏差が15セント超のいずれかで拒否します。`windows` は共通測定値、`targetPitchHz` は予測値です。プレビューは標準出力にメタデータと選択範囲の `pcm16leBase64` を返します。適用は再計算とID照合後に全長WAVを新規作成します。失敗時は終了値2で標準エラーにJSONを返します。`stale-source`、`stale-preview`、`destination-exists`、または解析理由と `window` を確認できます。

```python
import hashlib, json, pathlib, subprocess, sys
source = pathlib.Path("examples/sdk/anchored-sustain/source.wav")
command = [sys.executable, "sdk/portable-dsp/examples/c-api/pitch_range.py", str(source)]
request = dict(operation="pitch-shift", version=1, action="preview",
               sourceSha256=hashlib.sha256(source.read_bytes()).hexdigest(),
               startFrame=4800, frameCount=14400, cents=300)
preview = json.loads(subprocess.check_output(command, input=json.dumps(request).encode()))
print(preview["sourcePitchHz"], preview["targetPitchHz"])
if input("Apply? [y/N] ") == "y":
    request.update(action="apply", previewId=preview["previewId"])
    subprocess.run(command + ["reviewed.wav"], input=json.dumps(request).encode(), check=True)
```

歌手1名の4テイクから各7728フレームを選び、44.1 kHzで±200セント移調しました。内部16窓の移調誤差は絶対値平均0.792セント、最大3.489セントでした。境界8か所の段差は変化せず、フェード中の最大隣接差の前後比は最大1.08倍でした。聴感上のクリックの有無は未評価です。検証JSONの `sourceDirectory` から4ファイルを用意して再測定できます。

[PCM / JSON](../../../../../sdk/portable-dsp/examples/c-api/pitch_range_voice.json) · [Human Voice Dataset](https://github.com/vocobox/human-voice-dataset/tree/77248fc69fd93c40a69d49c0cade4144c5d7a9f4)

```sh
python sdk/portable-dsp/examples/c-api/measure_pitch_range.py artifacts/pitch-voice-v1
```

<a id="pitch-listen"></a>

VocalSetの歌手4名から安定した区間を選び、原音と移調音をランダムに並べた8組を作ります。測定JSONの `sourceDirectory` から記載のWAV 4本を入力フォルダーに保存します。内部32窓の絶対誤差は平均0.713セント、最大2.767セントでした。境界16か所の段差と区間外PCMは変化しませんでした。試聴者には `listen/` だけを渡します。`index.html` で250ミリ秒と425ミリ秒付近のクリックを評価し、CSV保存後に `key.json` と照合します。音程の変化から編集音を推測できるため、完全な盲検ではありません。聴感評価は未実施です。

[VocalSet](https://zenodo.org/records/1442513) · [JSON](../../../../../sdk/portable-dsp/examples/c-api/pitch_listen.json)

```sh
python sdk/portable-dsp/examples/c-api/pitch_listen.py artifacts/pitch-listen-v1 artifacts/pitch-listen-v1/review
```

<a id="pitch-session-v1"></a>

**解析を保存し、カーブを変えて再レンダーする**

Python 3.12のオフライン参考例です。16〜48 kHzのモノラルPCM16 WAVで、原音の先頭を0とする半開区間 `[開始,終了,種別]` を連続して最大64個、合計2秒以内で指定します。`mono` は共通の `analyze_pcm_window` で幅 W = 4 × ceil(標本化周波数/80) の窓を W/4 間隔で測り、末尾の窓も含めます。`unvoiced` はホスト指定の無声音です。F0未検出、周期性0.95未満、幅W未満の区間は `undetected` とします。どちらも原音を保持します。区間の隙間、重複、複数音の申告は拒否します。未申告の混音を自動判別する保証はありません。

`analysis.json` はWAV全体のSHA-256、標本化周波数、総フレーム数を記録します。別ファイルの `pitch-curve-v1` は `analysisSha256` で解析ファイルの全バイトと結び付けます。始点から終了境界まで `[原音フレーム,整数セント]` を昇順に2〜256点指定し、±600セント以内で線形補間します。カーブのコピーを変更して同じ原音から再レンダーできます。有声区間ごとに位相差をリセットし、境界を越えて読みません。両端1周期は原音、内側2周期で混合します。有声区間がなければ出力しません。出力は同じ標本化周波数、同じ長さで、配置の遅延と末尾余韻は0フレームです。処理時間は別です。付加チャンクとフォルマントは保持しません。

別のNodeホストで同じPythonレンダラーを呼び、原音、解析、カーブ、範囲、区間PCM、WAV全体の照合を必須とします。照合用の記録は信頼できる場所に別途保管します。不一致時は出力を作りません。試聴には `pitch_session.html` のコピーと同じ場所に2つのデモフォルダーを置き、移調、ビブラート、無声音と継ぎ目を比較します。ミュートの操作確認は聴感評価に含めません。

`examples/c-api/` · [VocalSet WAV](https://raw.githubusercontent.com/mblackman/vocalset-vowel-voicebanks/c48ab544e94e9788fec11be52b365026bb4a017c/source/vocalset/f1_long_straight_a.wav) · [JSON](../../../../../sdk/portable-dsp/examples/c-api/pitch_session_results.json)

```sh
python pitch_session_demo.py controlled
python verify_pitch_reopen.py controlled
python pitch_session_demo.py vocal --vocal f1_long_straight_a.wav
python verify_pitch_reopen.py vocal
python pitch_session.py render controlled/source.wav controlled/analysis.json controlled/ramp.curve.json changed.wav
python pitch_session.py analyze controlled/source.wav repeated.json '[[1600,17600,"mono"],[17600,20800,"unvoiced"],[20800,24000,"mono"],[24000,30400,"mono"]]'
python pitch_session.py render controlled/source.wav repeated.json controlled/up.curve.json repeated.wav
```

`controlled/ramp.curve.json` · `analysisSha256` = SHA-256(`controlled/analysis.json`)

```json
{"format":"pitch-curve-v1","analysisSha256":"260ba7604480208e6c013d51682df941ef85c5ab27ed504b4455ad1778ea7ab3","points":[[1600,-100],[16000,100],[30400,0]]}
```

<a id="pitch-node"></a>

**2026.12.20-rc.6 · Node単独でピッチを再レンダー**

Node 24ではPythonやSDKを起動せずに、Pythonで保存した編集を開けます。`examples/c-api/` で上記の制御音を使います。`reopen` は別途保管した信頼できる記録と原音、区間、選択PCM、WAV全体のハッシュを含む全項目を照合してから新規出力します。`render` は新しいカーブを受け取り、標準出力に新しい記録をJSONで返します。記録は別途保存してください。既存ファイルは上書きしません。失敗時は標準エラーにJSONを返し、終了値は2です。従来のPython版も利用できます。

対象は44バイトの標準RIFFヘッダーと単一のモノラルPCM16データチャンクを持つ16〜48 kHzのWAVです。WAVは64 MiB、各JSONは1 MiBまで。付加チャンクは拒否し、出力先にはハードリンク対応が必要です。v1のフレーム位置、原音保持区間、カーブの制限は同じです。任意のPython検証コマンドで保存済みセッションと48 kHzの未検出区間を検査します。バイト一致の確認は検証素材に限ります。独自の音程検出、DAW実機、実時間処理、聴感は対象外です。

```sh
node pitch_render.cjs reopen controlled/source.wav controlled/analysis.json controlled/up.curve.json recalled.wav controlled/up.receipt.json
node pitch_render.cjs render controlled/source.wav controlled/analysis.json controlled/ramp.curve.json new.wav
python verify_pitch_node.py controlled vocal
```

開発中のNode 24用サンプルです。元WAVと pitch-history/1 の履歴、別途保存した履歴の照合値を渡します。版番号は0始まりで、省略すると現在版です。選んだ版だけを再レンダーして記録と照合します。履歴は変更しません。

```sh
node pitch_render.cjs history source.wav history.json HISTORY_SHA256 preview.wav 0
```

C++で再レンダーするには history の前に --native と信頼する pitch_pcm の絶対パスを指定します。実行ファイルはホストが選び、失敗時は処理を中止します。

<a id="pitch-cpp"></a>

**2026.12.20-rc.7 · C++17によるオフラインのピッチ編集**

歌声の選択区間で子音を残し、有声音を移調できます。`portable_dsp/offline_pitch.hpp` を読み込み、原音の絶対フレーム `first` から始まるモノラルPCM16の選択区間だけを渡します。`rate_hz` は16000〜48000、最長2秒です。`curve` は始点から終了境界まで昇順に2〜256点、整数で±600セントです。`voiced` は重ならない有声区間を昇順に並べ、各区間に絶対フレーム順の80〜1000 Hzの測定点を指定します。最短区間は 4 × ceil(rate_hz/80) フレームです。測定点間は線形補間し、両端は最寄りの値を使います。原音の照合と無声音・未検出・重複音の除外はホストが担当します。指定外は原音を保持します。区間ごとに位相をリセットし、両端の1周期は原音、その内側2周期で混合します。出力は同じ長さで、配置遅延と末尾の余韻は0フレームです。不正な計画は出力を変更せずfalseを返します。メモリ確保時は例外が発生し得ます。フォルマント保持は保証しません。

上記の制御音を使い、Portable DSPのルートで実行します。`--native` には信頼できるローカル実行ファイルの絶対パスだけを指定します。指定時はC++が波形処理を、Nodeが原音と記録の照合およびWAV保存を担当します。省略時は従来通りJavaScriptで処理します。内部の入出力形式は公開ABIの対象外です。SDKパッケージや拡張は不要です。検証はWindowsのテスト素材に限り、実DAW・リアルタイム動作・聴感は未確認です。

[portable_dsp::render_offline_pitch](../../../../../sdk/portable-dsp/include/portable_dsp/offline_pitch.hpp) · [C++17](../../../../../sdk/portable-dsp/tests/offline_pitch.cpp)

```cpp
#include <portable_dsp/offline_pitch.hpp>

// bool portable_dsp::render_offline_pitch(const OfflinePitchPlan& plan,
//     const std::vector<std::int16_t>& input, std::vector<std::int16_t>& output);
bool transpose(const std::vector<std::int16_t>& selection, std::vector<std::int16_t>& edited) {
    // [4800,14400) at 48 kHz. Keep [8400,10800) dry.
    portable_dsp::OfflinePitchPlan plan{48000, 4800, {{4800, 200}, {14400, 200}},
        {{4800, 8400, {{6000, 220.0}}}, {10800, 14400, {{12000, 330.0}}}}};
    return portable_dsp::render_offline_pitch(plan, selection, edited);
}
```

```sh
clang++ -std=c++17 -O2 -ffp-contract=off -fno-fast-math -Iinclude examples/pitch_pcm.cpp -o pitch_pcm.exe
node examples/c-api/pitch_render.cjs --native "$PWD/pitch_pcm.exe" reopen examples/c-api/controlled/source.wav examples/c-api/controlled/analysis.json examples/c-api/controlled/up.curve.json native.wav examples/c-api/controlled/up.receipt.json
python examples/c-api/verify_pitch_node.py --native ./pitch_pcm.exe examples/c-api/controlled examples/c-api/vocal
```

<a id="pitch-c-abi"></a>

### C99 · offline-pitch-v1 · 2026.12.20-rc.8

保存した編集を別バッファで試聴し、適用前にホストが原音のダイジェストを再照合します。ABI 1 の既存関数を維持し、`offline-pitch-v1` を追加しました。動的に読み込む場合は機能IDと関数の両方を確認します。C99の例は新版に直接リンクします。上のC++版と同じ処理境界と単位を使い、有声区間を1〜40個指定します。毎回原音から開始し、作業用コピーには同一バッファで書き戻せます。容量はサンプル数です。成功時（0）は `frames` サンプルを書き込みます。引数不正（1）、メモリ不足（2）、内部エラー（3）、上限超過（5）では出力を変更しません。Windows x64でのオフライン検証のみで、実DAWと聴感は未確認です。

[portable_dsp_c_pitch_render](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [C99](../../../../../sdk/portable-dsp/examples/c-api/pitch_worker.c) · [CTest](../../../../../sdk/portable-dsp/examples/c-api/test_pitch_c.c)

```c
#include <portable_dsp/c_api.h>

// int32_t portable_dsp_c_pitch_render(const portable_dsp_c_pitch_plan* plan,
//     const int16_t* source, size_t frames, int16_t* destination, size_t capacity);
int32_t preview(const int16_t source[9600], int16_t output[9600]) {
    const portable_dsp_c_pitch_cent curve[] = {{4800, 200}, {14400, 200}};
    const portable_dsp_c_pitch_hz hz[] = {{6000, 220.0}, {12000, 330.0}};
    const portable_dsp_c_pitch_span spans[] = {{4800, 8400, hz, 1}, {10800, 14400, hz+1, 1}};
    const portable_dsp_c_pitch_plan plan = {48000, 4800, curve, 2, spans, 2};
    return portable_dsp_c_pitch_render(&plan, source, 9600, output, 9600);
}
```

```sh
cmake -S . -B pitch-build -G Ninja -DPORTABLE_DSP_BUILD_C_API=ON -DPORTABLE_DSP_BUILD_TESTS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build pitch-build --target pitch_worker test_pitch_c
ctest --test-dir pitch-build -R "^portable_dsp_c_pitch$" --no-tests=error
python examples/c-api/verify_pitch_node.py --native ./pitch-build/examples/c-api/pitch_worker.exe examples/c-api/controlled examples/c-api/vocal
```

<a id="build-and-run"></a>
## ビルドと実行

このディレクトリを作業ディレクトリにします。ビルドし、単体テストを実行して、ローカルのインストール先に配置します。

```sh
cmake -S . -B build -DPORTABLE_DSP_BUILD_TESTS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
cmake --install build --config Release --prefix ./install
```

MSVCでは、DebugとReleaseでインストール先を分け、利用側のプロジェクトは自身の構成と同じインストール先を参照してください。既定ではライブラリのファイル名が共通なので、同じ場所に導入すると後から導入した構成のバイナリに置き換わります。

`ctest --test-dir build -C Release -R portable_dsp_prepared_heap --output-on-failure` で、準備済み処理中のC++の割り当てと解放を調べられます。試験ではDelayが履歴を置き換える処理で計測が働くことを確認し、ゲインランプ、Delay、biquad・FIRフィルター、サイドチェイン圧縮、先読みリミッターと残りのフレーム、正弦波ボイスプールを検査します。静的にリンクした試験の実行スレッドで、インターリーブとプレーナーのブロックを測定します。ホストの実行時間や共有ライブラリ・プラグインをまたぐ処理は別途測定します。

独立したサンプルアプリは、インストール済みのライブラリを見つけ、左右を交互に格納したステレオ2フレームを検証します。期待するサンプル値は `0.25`, `-0.25`, `0.5`, `-0.5`.

```sh
cmake -S examples/standalone -B example-build -DCMAKE_PREFIX_PATH="$PWD/install" -DCMAKE_BUILD_TYPE=Release
cmake --build example-build --config Release
ctest --test-dir example-build -C Release --output-on-failure
```

アプリは、インストール済みパッケージのどの部分を必要とするかを宣言できます。`Core` は `PortableDSP::portable_dsp` を提供します。`PORTABLE_DSP_BUILD_C_API=ON` でビルドした場合は、`C` が `PortableDSP::portable_dsp_c` を提供します。必須コンポーネントが見つからない場合は、CMakeの設定時にエラーになります。

```cmake
find_package(PortableDSP CONFIG REQUIRED COMPONENTS Core OPTIONAL_COMPONENTS C)
```

C ABIの共有ライブラリが必須の場合は `find_package(PortableDSP CONFIG REQUIRED COMPONENTS C)` を使います。既存の `find_package(PortableDSP CONFIG REQUIRED)` でも、インストール済みのターゲットを読み込めます。

独自のディレクトリ構成でインストールした場合は、`PortableDSPConfig.cmake` のあるディレクトリを `PortableDSP_DIR` に指定します。`tests/cmake-package` の検査では、移設先のルートを `EXPECTED_INSTALL_PREFIX` に指定すると、ヘッダーとライブラリがその配下から読み込まれることを確認できます。

<a id="call-fixed-gain-through-the-c-abi-preview"></a>
## C ABIプレビューで固定ゲインを呼び出す

CやCの共有ライブラリを読み込める言語からPortable DSPを使うには、オプションの共有ライブラリをビルドします。例はC99コンパイラーでビルドし、インストール先の PortableDSP::portable_dsp_c ターゲットをリンクします。このディレクトリから以下を実行します。

```sh
cmake -S . -B c-abi-build -DPORTABLE_DSP_BUILD_C_API=ON -DCMAKE_BUILD_TYPE=Release
cmake --build c-abi-build --config Release
cmake --install c-abi-build --config Release --prefix ./c-abi-install
cmake -S examples/c-api -B c-example-build -DCMAKE_PREFIX_PATH="$PWD/c-abi-install" -DCMAKE_BUILD_TYPE=Release
cmake --build c-example-build --config Release
ctest --test-dir c-example-build -C Release --output-on-failure
```

C ABIをインストールすると、pkg-config用の `portable-dsp-c` も入ります。インストール先が標準の検索範囲外なら、ライブラリのインストールディレクトリ内の `pkgconfig` を `PKG_CONFIG_PATH` で指定します。`pkg-config --cflags --libs portable-dsp-c` でヘッダーとリンクのオプションを取得でき、`--modversion` はC ABIのバージョンを返します。インストール先がプレフィックスからの相対パスで構成されていれば、移動後もその配置を参照します。 pkg-configを使う場合は空白のないパスにインストールします。空白を含む場合はCMakeパッケージを使います。

処理を始める前に、読み込んだライブラリのABI版を PORTABLE_DSP_C_ABI_VERSION と照合します。ABI版はネイティブインターフェースを表し、SDKの版とは別です。

旧版ABI 1でリンクしたC実行ファイル、リンクに使った共有ライブラリ、入れ替え先の共有ライブラリを `check_abi_replacement.py` に渡します。Linuxでは `$ORIGIN`、macOSでは `@loader_path` をリンク時に指定すると、実行ファイルと同じフォルダを検索します。隔離した場所で共有ライブラリがないと起動できないことを確かめ、同じ実行ファイルで旧版と現行版の出力を比較し、SHA-256を記録します。配布CIではワークフローで指定した公開SDKと過去の開発時点のCサンプルを再実行します。公開版との比較では `--allow-identical-library` を指定すると、ライブラリのバイト列が同じ場合も検査を実行し、`sameLibraryBytes: true` を記録します。

Windowsでファイル名が異なるMSVC版とMinGW版のDLLを比較するときは、`--stage-replacement-as-imported` を指定します。検証用の一時フォルダーに限り、交換するDLLを元のインポート名でコピーし、両方のファイル名を記録します。

Appleプラットフォームでは、CMakeが構成時に `c_api.h` の公開宣言から共有ライブラリの公開シンボルを生成します。

```c
#include <portable_dsp/c_api.h>

uint32_t portable_dsp_c_abi_version(void);
int32_t portable_dsp_c_process_gain(float* samples, size_t sample_count, float linear_gain);
```

書き込み可能なネイティブIEEE 754 Float32のサンプルバッファーを渡します。sample_count はサンプルの総数なので、左右を交互に並べたステレオ2フレームは4です。ゲイン0.5なら [0.5, −0.5, 1, −0.25] は同じバッファー内で [0.25, −0.25, 0.5, −0.125] になります。

PORTABLE_DSP_C_OK は0です。PORTABLE_DSP_C_INVALID_ARGUMENT は1で、入力バッファーを変更しません。件数が0以外でポインターがnullの場合や、ゲインが有限値でない場合が該当します。ゲインが有限で件数が0なら、nullポインターを渡せます。サンプルは有限値を使い、結果も有限になるゲインを指定してください。呼び出し中のメモリー確保、クリッピング、ファイル入出力はありません。

このライブラリはプレビューです。対象のアーキテクチャー向けにヘッダーとライブラリを同じ版でビルドし、検証してください。共有ライブラリの関数はCの呼び出し規約と環境の size_t を使って呼び出します。既定のビルドでもC++ターゲットを利用できます。

ホストはCハンドルと書き込み先バッファーを分けて、別々のスレッドで処理できます。同じハンドルをリセット、設定変更、破棄するときは、処理を終えてから行ってください。インストール済みライブラリのディレイ試験では、3つのスレッドでインターリーブとチャンネル別バッファーを交互に渡し、それぞれの出力を照合します。

WindowsでLLVM-MinGWを使ってビルド側のテストを実行する場合は、ツールチェーンのランタイムDLLをPATHに含めます。導入用のC共有ライブラリはツールチェーンのC++ランタイムを静的リンクします。

WindowsでDLLをまたぐ処理を確認するには、DLLとCサンプルをMSVCの動的デバッグCRTでDebugビルドします。DLLをインストールし、Cサンプルの構成に `-DPORTABLE_DSP_CHECK_DEBUG_HEAP=ON` を追加して、`ctest --test-dir c-example-build -C Debug -R portable_dsp_c_prepared_heap --output-on-failure` を実行します。DLLがディレイを準備・破棄する際の確保と解放を観測できることを確かめたうえで、ディレイ、ゲインランプ、チャンネル別FIR、オートメーション付きサイドチェーン、先読みリミッターの処理と末尾の取り出しを調べます。測定対象はテストスレッドのCRTヒープ呼び出しです。実機のコールバック時間とReleaseのランタイムは別途測定します。

準備済みのサイン波ボイスプールも、プレーナーとインターリーブのバッファーでレンダーして検査します。インターリーブではノートの即時消音後のボイス枠の再利用と、発音中のゲイン・周波数の変更を確認します。

インストール済みDLLの試験では、事前準備したゲイン・バイクワッド・ディレイを直列に処理する。48と96 kHzで、4フレーム分割と7フレーム分割のステレオ出力を、独立して計算した参照値と比較する。ゲインランプはブロック境界をまたぎ、終盤には遅延したフィルターの残りの信号と短い最終コールバックがある。同期読み取りの検出を校正し、処理スレッドのヒープ操作と、各コールバック前後のWindowsプロセスI/Oカウンターを確認する。スレッドの待機と音声デバイスの締切は別途計測する。

同じDebugのCサンプルには待機チェーン専用の試験もある。48 kHz・128フレームの連続ブロックを処理するスレッドを、別スレッドから観測する。最初に、競合させた既知のミューテックスとその所有者をWindowsが報告できることを確認する。観測対象はWindowsが対応する待機チェーンで、観測点の間の短い待機、非対応の待機、音声デバイスの締切は別途確認する。

```sh
ctest --test-dir c-example-build -C Debug -R portable_dsp_c_wait_chain --verbose
```

<a id="run-the-planar-chain-in-wasapi"></a>

#### WASAPIで平面DSPチェーンを動かす

WindowsのWASAPI参照ホストは、インストール済みの平面C ABIで、同じステレオのゲイン、1ポール・ローパス、ディレイを実行できる。入力とゲインイベントを繰り返し、フィルターとディレイの状態はコールバック間で引き継ぐ。計算値とPCMを照合してから無音を出力先に送る。3種類のクライアントレートは、ミックスレート48 kHzの共有モードの出力先1台で計測した。計測対象は送信前のホストバッファで、物理出力、他のホスト、計測対象外の待機は別途確認する。

インストール済みのDebug版CサンプルでWASAPIビルドを有効にする。出力デバイスなしで回帰試験を実行し、次にWindowsのステレオFloat32共有モード出力で観測スクリプトを実行する。PROBEとDLLをそのビルドのファイルに置き換え、レートごとに別の記録先を指定する。

```sh
ctest --test-dir c-example-build -C Debug -R portable_dsp_c_wasapi_planar_chain_samples --output-on-failure
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL report-48000.json --fixture planar-gain-filter-delay --sample-rate 48000 --blocks 64 --observe-heap --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL report-48000.json --verify
```

インストール済みのReleaseライブラリで処理時間を測るには、Cサンプルを `-DPORTABLE_DSP_BUILD_TIMING_EXAMPLE=ON` で構成し、`ctest --test-dir c-example-build -C Release -R portable_dsp_c_timing -V` を実行します。48 kHzのチャンネル別ステレオバッファーを、FIR、モノラルの検出信号を使うオートメーション付きサイドチェーンコンプレッサー、先読みリミッターに通します。64、256、1024フレームごとに128ブロックのウォームアップ後、20,000ブロックの中央値、p95、p99、最大値とブロック周期を超えた回数を記録します。測定には呼び出し側スレッドの実行待ちが含まれます。初期化、バッファーへの入力、音声機器との入出力は計測対象外です。

共有ライブラリを配布する場合は、Portable DSPのMITライセンス通知と、バイナリに組み込まれるコンパイラーのランタイムが求める通知を同梱してください。

<a id="carry-a-gain-ramp-across-c-audio-blocks"></a>
<a id="discover-processing-in-the-loaded-c-library"></a>

### 読み込んだCライブラリで使える処理を調べる

オフラインエディターは `sample-peak-limiter-lookahead` があれば先読みリミッターを選択肢に表示できます。まずABI版を確認します。`portable_dsp_c_capability_id(size_t index)` は0から始まる番号に対応するIDを返し、範囲外なら `NULL` を返します。返るASCII文字列はライブラリが所有し、アンロードまで有効です。比較や保存にはIDの文字列を使います。列挙順は変わることがあります。

旧ABI 1では列挙関数がない場合があります。動的ロード時は最初に関数を検索し、見つからなければ必要な処理の各シンボルを確認します。既存のレンダー関数に加わったイベント種別は、対応が不明なら操作欄を表示しません。

```c
#include <portable_dsp/c_api.h>
#include <stdio.h>

int main(void) {
    if (portable_dsp_c_abi_version() != PORTABLE_DSP_C_ABI_VERSION) {
        return 1;
    }
    for (size_t index = 0; ; ++index) {
        const char* id = portable_dsp_c_capability_id(index);
        if (id == NULL) {
            return 0;
        }
        puts(id);
    }
}
```

[Cヘッダー](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)に現行のIDと対応する宣言があります。[インストール済みライブラリの確認例](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_exports.py)で、公開シンボルとIDを照合できます。

<a id="preflight-a-native-sidechain-compressor"></a>

### サイドチェインコンプレッサーを事前診断する

ライブラリに compressor-preflight があれば、ハンドルを作成する前に主入力と検出入力のチャンネル数、クロック、ブロック長、カーブのイベント数、作業領域を確認できます。診断は問題の項目を返し、作業領域の上限を超えたときは必要なバイト数を返します。実際のメモリー確保や音声処理はそれぞれの呼び出しで確認します。

[C ABIの宣言と診断項目](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [C99の実行例](../../../../../sdk/portable-dsp/examples/c-api/compressor_preflight.c)

インストール済みの実行例は、ステレオ主入力にモノラル検出入力を組み合わせる場合と、ステレオ検出入力にカーブイベントを渡す場合を確認します。作業領域の不足と不正な項目を確認した後、分平面の音声ブロックを処理します。

```sh
ctest --test-dir c-example-build -C Release -R portable_dsp_c_compressor_preflight -V
```

### Cの音声ブロックをまたいでゲインを変える

ストリームごとに `portable_dsp_c_gain_smoother` を作成します。最大ブロック幅とイベント数で処理範囲と作業領域を指定します。`portable_dsp_c_gain_smoother_process` は指定フレームのイベントを、チャンネルが交互に並ぶFloat32音声に適用します。指定フレームで補間が始まり、最後のフレームで目標値に達します。

```c
#include <portable_dsp/c_api.h>

int main(void) {
    portable_dsp_c_gain_smoother* gain = NULL;
    if (portable_dsp_c_gain_smoother_create(3, 2, 1, .75f, &gain) != PORTABLE_DSP_C_OK) return 1;
    float first[] = {1, -1, 1, -1};
    float next[] = {1, -1, 1, -1, 1, -1};
    const portable_dsp_c_gain_event ramp = {1, .25f, 4};
    int32_t status = portable_dsp_c_gain_smoother_process(gain, first, 2, 4, &ramp, 1);
    if (status == PORTABLE_DSP_C_OK) {
        status = portable_dsp_c_gain_smoother_process(gain, next, 3, 6, NULL, 0);
    }
    portable_dsp_c_gain_smoother_destroy(gain);
    return status == PORTABLE_DSP_C_OK ? 0 : 1;
}
```

最初のブロックのゲインは0.75、0.625です。次のブロックはイベントを送り直さずに0.5、0.375、0.25と続きます。不正な要求でも音声とランプの状態は保たれます。`portable_dsp_c_gain_smoother_reset` はランプを解除して次のフレームのゲインを指定します。作成、リセット、破棄は音声コールバックの外で行い、動的に読み込む場合はABI 1の確認後に4つの関数を照会します。 [C宣言](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

チャンネルごとの入力・出力ポインターを `portable_dsp_c_gain_smoother_process_planar` に渡します。同じチャンネルの入力に書き戻すことも、別の出力領域を使うこともできます。部分的に重なるバッファーや異なるチャンネル間の共有は、音声とランプの状態を変更する前に拒否します。同じハンドルでインターリーブとチャンネル別の処理を切り替えられます。たとえば4フレームのランプをインターリーブで始め、残りをチャンネル別の出力に書き込めます。この関数はABI 1の任意シンボルです。 [C利用例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="carry-a-gain-ramp-across-python-audio-blocks"></a>
### Pythonの音声ブロックをまたいでゲインを変える

単独のctypes例はABI 1の共有ライブラリを読み込みます。以前の配布物もサポートする場合は `supports_gain_smoother` で任意の関数を照会できます。`GainSmoother` をコンテキストマネージャーとして使い、書き込み可能なインターリーブFloat32と、位置順の `GainEvent` を渡します。 [Python例](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_gain_smoother.py)

```python
from array import array
from portable_dsp_gain_smoother import GainEvent, GainSmoother

with GainSmoother(library_path, max_block_frames=3, channels=2, max_events=1, initial_gain=.75) as gain:
    first = array("f", [1, -1] * 2)
    next_block = array("f", [1, -1] * 3)
    gain.process(first, [GainEvent(1, .25, 4)])
    gain.process(next_block)
    assert list(next_block) == [.5, -.5, .375, -.375, .25, -.25]
```

ctypesモジュールのあるディレクトリから実行し、`library_path` にインストール済み共有ライブラリを指定します。ラッパーとネイティブ処理は音声を変更する前にサイズとイベントを検査します。同じハンドルの呼び出しは直列化し、Pythonのラッパーはリアルタイム音声コールバックの外で使います。

Pythonでチャンネル別の音声を扱うときは `gain.supports_planar` を確認し、`gain.process_planar(inputs, outputs, events=events)` を使います。チャンネルごとに、同じフレーム数の連続したネイティブFloat32バッファーを渡します。`outputs` を省くと入力へ書き戻します。Pythonは書き込み可能なバッファーを借用し、Cの処理側が重複を検査します。インターリーブとチャンネル別の処理で、同じハンドルとランプ状態を共有できます。 [チャンネル別の試験](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_gain_smoother.py)

Pythonのチャンネル別処理では、書き込み可能な出力バッファーを渡すと、読み取り専用のネイティブFloat32を入力に使えます。各入力のフレーム数が準備時の上限内であることを確かめてから、読み取り専用の入力をコピーします。書き込み可能なバッファーは借用し、入力へ書き戻す場合は書き込み可能な入力が必要です。このコピーはPython側で行われます。

<a id="process-a-fixed-delay-across-c-audio-blocks"></a>
### Cで音声ブロックをまたいで固定ディレイをかける

ストリームごとにディレイハンドルを1つ作ります。準備時にサンプルレート（Hz）、ブロックの最大フレーム数、チャンネル数、ディレイのフレーム数を渡します。準備時に履歴を確保してゼロで初期化します。作成、リセット、破棄は音声コールバックの外で行い、同じハンドルへの呼び出しは直列化します。

```c
#include <portable_dsp/c_api.h>

int main(void) {
    portable_dsp_c_delay* delay = NULL;
    int32_t status = portable_dsp_c_delay_create(48000, 3, 2, 2, &delay);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }

    float first[] = {1, -1};
    float next[] = {2, -2, 3, -3, 4, -4};
    status = portable_dsp_c_delay_process(delay, first, 1, 2);
    if (status == PORTABLE_DSP_C_OK) {
        status = portable_dsp_c_delay_process(delay, next, 3, 6);
    }
    portable_dsp_c_delay_destroy(delay);
    return status == PORTABLE_DSP_C_OK ? 0 : 1;
}
```

最初のブロックの出力は [0, 0] です。次のブロックは同じ履歴を使い、出力は [0, 0, 1, −1, 2, −2] になります。処理関数にはチャンネルを交互に並べた書き込み可能なFloat32バッファー、フレーム数、サンプル数を渡します。サンプル数はフレーム数とチャンネル数の積です。

処理呼び出しではメモリーを確保しません。無効な引数はサンプルや履歴を変更する前に PORTABLE_DSP_C_INVALID_ARGUMENT を返します。リセットは設定を保ったまま履歴を消去し、破棄はハンドルを解放します。作成時のメモリー確保失敗は PORTABLE_DSP_C_OUT_OF_MEMORY (2)、それ以外の例外は PORTABLE_DSP_C_INTERNAL_ERROR (3) です。作成に失敗した場合、結果を受け取るポインターの値は変わりません。

<a id="process-a-one-pole-low-pass-through-the-c-abi"></a>
<a id="use-separate-c-delay-input-and-output-channels"></a>

#### Cのディレイを左右別のバッファで処理する

ホストがチャンネルごとにFloat32バッファを持つ場合は、`portable_dsp_c_delay_process_planar` を使います。準備時と同じ数の入力・出力バッファを渡し、それぞれに `frames` サンプル以上を確保します。同じチャンネルの入力をその場で書き換えられます。別チャンネルや一部だけが重なる出力を渡すと、音声と履歴を保ったまま `PORTABLE_DSP_C_INVALID_ARGUMENT` を返します。

```c
#include <portable_dsp/c_api.h>

int32_t delay_stereo(portable_dsp_c_delay* delay, const float* left, const float* right,
                     float* delayed_left, float* delayed_right, size_t frames) {
    const float* inputs[] = {left, right};
    float* outputs[] = {delayed_left, delayed_right};
    return portable_dsp_c_delay_process_planar(delay, inputs, outputs, frames, 2);
}
```

2フレームのステレオディレイは、インターリーブ入力から左右別の処理に切り替え、再びインターリーブに戻しても同じハンドルで遅延履歴を引き継ぎます。動的ロードでは `delay-planar` または対応する関数を確認できます。旧ABI 1ではホストの作業バッファを使って既存のインターリーブ処理を呼び出せます。 [インストール済みライブラリを使うCの例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

### C ABIで1次ローパスフィルターをかける

サンプルレート（Hz）、最大ブロックフレーム数、チャンネル数、カットオフ周波数（Hz）を指定してローパスのハンドルを作ります。チャンネルを交互に並べた連続するFloat32ブロックに同じハンドルを使うと、各チャンネルの履歴が保持されます。

```c
#include <portable_dsp/c_api.h>

int main(void) {
    portable_dsp_c_low_pass* filter = NULL;
    int32_t status = portable_dsp_c_low_pass_create(48000, 2, 2, 12000, &filter);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float first[] = {1, 0};
    float next[] = {0, 0, 0, 0};
    status = portable_dsp_c_low_pass_process(filter, first, 1, 2);
    if (status == PORTABLE_DSP_C_OK) {
        status = portable_dsp_c_low_pass_process(filter, next, 2, 4);
    }
    portable_dsp_c_low_pass_destroy(filter);
    return status == PORTABLE_DSP_C_OK ? 0 : 1;
}
```

ハンドルの作成、状態コード、所有権はCの固定ディレイと同じ扱いです。処理関数にはフレーム数とサンプル数を渡します。リセットで履歴を消去し、破棄でハンドルを解放します。この例の左チャンネルの出力は2ブロックを通して約 [0.732051, 0.196152, 0.052559] です。右チャンネルはゼロです。

<a id="process-a-normalized-biquad-through-the-c-abi"></a>
### C ABIで正規化係数の2次フィルターをかける

portable_dsp_c_biquad_create に正規化した係数の構造体を渡します。関数は係数をコピーして処理用ハンドルを作ります。同じハンドルでインターリーブFloat32の連続ブロックを処理し、ストリーム終了時に解放します。

```c
#include <portable_dsp/c_api.h>

int main(void) {
    const portable_dsp_c_biquad_coefficients coefficients = {0.25, 0.5, 0.25, -0.5, 0.25};
    portable_dsp_c_biquad* filter = NULL;
    int32_t status = portable_dsp_c_biquad_create(48000, 4, 1, &coefficients, &filter);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float first[] = {1, 0};
    float next[] = {0, 0, 0, 0};
    status = portable_dsp_c_biquad_process(filter, first, 2, 2);
    if (status == PORTABLE_DSP_C_OK) {
        status = portable_dsp_c_biquad_process(filter, next, 4, 4);
    }
    portable_dsp_c_biquad_destroy(filter);
    return status == PORTABLE_DSP_C_OK ? 0 : 1;
}
```

例の出力は1ブロック目が [0.25, 0.625]、2ブロック目が [0.5, 0.09375, −0.078125, −0.0625] です。有限でない入力やFloat32の有限範囲を超える出力は PORTABLE_DSP_C_NUMERIC_ERROR (4) を返します。無効なブロックサイズは PORTABLE_DSP_C_INVALID_ARGUMENT (1) です。いずれもブロックとフィルターの履歴を保ちます。リセットで履歴を消去できます。

<a id="shape-the-low-end-with-a-shelf"></a>
### 低域シェルフで低音を調整する

低音を持ち上げるには、サンプルレート48 kHz、中心周波数1200 Hz、ゲイン6 dBで低域シェルフの係数を設計します。応答は直流で6 dB、1200 Hzで3 dB、ナイキスト周波数で等倍です。既存のバイクワッドを同じサンプルレートで準備します。C ABIの機能IDはbiquad-design-low-shelfです。無効な設定ではCの出力構造体を保持します。

[設計関数の宣言](../../../../../sdk/portable-dsp/include/portable_dsp/biquad.hpp) · [C ABI](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_biquad.py)

`portable_dsp::design_low_shelf(48000, 1200, 6)` · `portable_dsp_c_design_low_shelf(48000, 1200, 6, &coefficients)` · `portable_dsp_biquad.design_low_shelf(library_path, sample_rate_hz=48000, center_hz=1200, gain_db=6)`

Portable DSPのディレクトリで次のコマンドを実行すると、WAVに低域シェルフを適用できます。出力先を省いて `--preview` を付けると、ファイルを書き出さずにピークとRMSを測定します。ローカルMCPでは、対応ライブラリを読み込むと `portable_dsp_wav_low_shelf` と `portable_dsp_wav_preview_low_shelf` が使えます。

```sh
python examples/c-api/portable_dsp_low_shelf_wav.py SHARED_LIBRARY input.wav output.wav --center-hz 1200 --gain-db 6
```

<a id="shape-the-high-end-with-a-shelf"></a>
### 高域シェルフで高音を調整する

`portable_dsp::design_high_shelf(48000, 1200, 6)` で高音を持ち上げられます。直流では等倍、1200 Hzで+3 dB、ナイキスト周波数で+6 dBです。戻り値の係数を既存のバイクワッドに渡します。C ABIでは `portable_dsp_c_design_high_shelf` を使い、機能ID `biquad-design-high-shelf` で対応を確認できます。Pythonでは `portable_dsp_biquad.design_high_shelf`、ローカルMCPでは `portable_dsp_wav_high_shelf` と `portable_dsp_wav_preview_high_shelf` が使えます。

```sh
python examples/c-api/portable_dsp_high_shelf_wav.py SHARED_LIBRARY input.wav output.wav --center-hz 1200 --gain-db 6
```

<a id="isolate-a-frequency-band"></a>
### 周波数帯を取り出す

`portable_dsp::design_band_pass(sample_rate_hz, center_hz, quality_factor)` は特定の周波数帯の試聴や測定に使えます。中心周波数のゲインは0 dBで、直流とナイキスト周波数の応答は0です。Qを上げると通過帯域が狭くなります。設計と同じサンプルレートで `Biquad` を準備し、ブロック間で同じインスタンスを使います。C ABIの `portable_dsp_c_design_band_pass` は既存の係数レコードに結果を書き込み、不正な引数ならそのレコードを保持します。Pythonでは不正な引数は `ValueError`、関数を持たない共有ライブラリは `RuntimeError` になります。

```python
from portable_dsp_biquad import Biquad, design_band_pass

coefficients = design_band_pass(library_path, sample_rate_hz=48000, center_hz=1200, quality_factor=5)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024, channels=2,
            coefficients=coefficients) as band:
    band.process(block)
```

<a id="apply-the-band-pass-to-a-wav-or-over-local-mcp"></a>
#### WAVやローカルMCPでバンドパスを使う

独立したPortable DSPのディレクトリで実行します。

```console
python examples/c-api/portable_dsp_band_pass_wav.py SHARED_LIBRARY voice.wav voice-band.wav --center-hz 1200 --quality-factor 5
```

`--describe` でライブラリを読み込まずに入出力のスキーマを確認できます。[ローカルMCP](#apply-high-pass-over-local-mcp) では `portable_dsp_wav_band_pass` を呼び出します。

```json
{"source":"voice.wav","destination":"voice-band.wav","centerHz":1200,"qualityFactor":5}
```

インストールしたライブラリが係数設計と `Biquad` に対応すると操作が表示されます。CLIとMCPはモノラル・ステレオのPCM16と3バイト格納PCM24に対応し、ビット深度、サンプルレート、フレーム数を保持します。PCM24の結果には `sampleBits: 24` が入ります。

バンドパス、ノッチ、ピーキングEQでは、入力WAVの指定区間だけを書き出せます。CLIは `--start-frame` と `--frame-count`、Pythonは `start_frame` と `frame_count`、MCPは `startFrame` と `frameCount` を使います。区間より前のフレームも処理するため、全体処理から切り出した区間と一致します。CLIでは `--include-clipping` でクリップ数を報告し、`--reject-clipping` でクリップ時の書き出しを止めます。Pythonでは `include_clipping` と `reject_clipping`、MCPでは `includeClipping` と `rejectClipping` を使います。

測定だけ行う場合は、出力先の代わりに `--preview` を指定します。`--frames-per-window` で測定窓を分け、`--describe-preview` でJSON契約を確認できます。Pythonでは `preview_band_pass_wav`、`preview_notch_wav`、`preview_peaking_eq_wav` を使います。ローカルMCPでは `portable_dsp_wav_preview_band_pass`、`portable_dsp_wav_preview_notch`、`portable_dsp_wav_preview_peaking_eq` を使います。入出力のピークとRMSに加え、書き出し時にクリップするサンプル数も任意で取得できます。

プレビューに `--include-input-identities` を追加すると、WAVのダイジェスト、フィルター種別、中心周波数、Q、該当するゲイン、区間が返ります。`inputIdentities` をJSONとして保存し、書き出し時に `--expected-input-identities` で指定します。Pythonでは `include_input_identities` と `expected_input_identities`、ローカルMCPでは `includeInputIdentities` と `expectedInputIdentities` を使います。条件が不一致の場合は書き出さず、出力の公開直前にも入力が変わっていないか確認します。

<a id="filter-24-bit-recordings-stored-in-a-32-bit-wav"></a>
#### 32ビット枠に格納された24ビットWAVを処理する

Python 3.12以降では、バンドパス、ノッチ、ピーキングEQ、ハイパス、ローパスが、32ビット枠に24有効ビットを格納したWAVE_FORMAT_EXTENSIBLE PCMを受け付けます。出力は3バイト格納のPCM24で、チャンネル数、サンプルレート、フレーム数を保ちます。結果には `sampleBits: 24` と `sourceContainerBits: 32` が入ります。各入力サンプルの下位8ビットは0である必要があります。

<a id="discover-input-and-output-wav-formats"></a>
#### 対応するWAVの入出力形式を調べる

CLIの `--describe` は入力形式を `audio`、出力形式を `outputAudio` に載せます。ローカルMCPでは `tools/list` の `_meta["io.github.yoh-nak/portable-dsp-audio"]` で同じ識別子が得られます。

| 項目 | 確認できること |
|---|---|
| `input.container` と `input.channels` | コンテナとチャンネル数。 |
| `input.encodings` | `pcm-s16le` や `pcm-s24le` などの入力符号化。単一形式の場合は `input.encoding` に入ることがあります。 |
| `input.inputOnlyEncodings` | `pcm-s24-in-s32le` など入力専用の形式。 |
| `output` | 書き出し形式。検査専用ツールは入力形式のみを返します。 |

<a id="remove-a-narrow-tone-with-a-notch-filter"></a>
### ノッチフィルターで狭い帯域を抑える

`portable_dsp::design_notch(sample_rate_hz, center_hz, quality_factor)` は、既知のハムなどを抑えます。中心は直流とナイキスト周波数の間に指定し、Qを上げると抑える帯域が狭くなります。同じサンプルレートで `Biquad` を準備します。C ABIの `portable_dsp_c_design_notch` は5係数を返し、無効な設定では `PORTABLE_DSP_C_INVALID_ARGUMENT` を返してレコードを保持します。

```python
from portable_dsp_biquad import Biquad, design_notch

coefficients = design_notch(library_path, sample_rate_hz=48000, center_hz=60, quality_factor=5)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024, channels=2,
            coefficients=coefficients) as notch:
    notch.process(block)
```

テストでは60 Hzと120 Hzを別チャンネルに入れ、最後の0.1秒を測定し、異なるブロック長の出力を照合します。

<a id="apply-the-notch-to-a-wav-or-over-local-mcp"></a>
#### WAVやローカルMCPでノッチを使う

この例は60 Hzのハムを抑えます。PCM16と3バイト格納PCM24は、入力と同じビット深度、サンプルレート、チャンネル数、フレーム数で書き出します。

```console
python examples/c-api/portable_dsp_notch_wav.py SHARED_LIBRARY voice.wav voice-notch.wav --center-hz 60 --quality-factor 5
```

`--describe` でスキーマを確認できます。[ローカルMCP](#apply-high-pass-over-local-mcp) では `portable_dsp_wav_notch` に同じ設定を渡します。

```json
{"source":"voice.wav","destination":"voice-notch.wav","centerHz":60,"qualityFactor":5}
```

<a id="boost-or-cut-one-frequency-band"></a>
### 特定の周波数帯をブースト・カットする

`portable_dsp::design_peaking_eq(sample_rate_hz, center_hz, quality_factor, gain_db)` でマイクや楽器用のピーキングEQを設計できます。中心周波数はナイキスト周波数未満の正の値で、Qは高いほど帯域が狭くなります。正のゲインはブースト、負のゲインはカット、0 dBはバイパスです。設計と準備は同じサンプルレートで、オーディオコールバックの外で行います。

```cpp
const auto coefficients = portable_dsp::design_peaking_eq(48000, 1200, 1, 6);
portable_dsp::Biquad filter;
if (!coefficients || !filter.prepare({48000, 1024, 1}, *coefficients)) return 1;
```

C ABIの `portable_dsp_c_design_peaking_eq` が返した係数を `portable_dsp_c_biquad_create` に渡します。不正な設定では係数レコードを保持します。

```python
from portable_dsp_biquad import Biquad, design_peaking_eq

coefficients = design_peaking_eq(library_path, sample_rate_hz=48000, center_hz=1200,
                                 quality_factor=1, gain_db=6)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024, channels=1,
            coefficients=coefficients) as eq:
    eq.process(block)
```

テストでは1,200 Hzで振幅が約1.995倍になり、異なるブロック長でもFloat32出力が一致します。

<a id="apply-a-bell-eq-to-a-pcm16-wav"></a>
<a id="apply-a-bell-eq-to-a-pcm16-or-pcm24-wav"></a>
### PCM16やPCM24のWAVにピーキングEQをかける

入力のサンプルレートで係数を設計し、ビット深度と長さを維持します。次の例では1,200 Hzを中心に6 dB下げます。

```console
python examples/c-api/portable_dsp_peaking_eq_wav.py SHARED_LIBRARY voice.wav voice-eq.wav --center-hz 1200 --quality-factor 2 --gain-db -6
```

`--describe` でスキーマを確認できます。[ローカルMCP](#apply-high-pass-over-local-mcp) では `portable_dsp_wav_peaking_eq` に設定済みの音声ディレクトリ内のファイル名を渡します。不正な中心周波数の場合は出力を作成せず、既存の出力も上書きしません。

```json
{"source":"voice.wav","destination":"voice-eq.wav","centerHz":1200,"qualityFactor":2,"gainDb":-6}
```

<a name="c-abi-fir"></a>
<a id="apply-a-fixed-impulse-response-through-the-c-abi"></a>
### C ABIで固定のインパルス応答を適用する

チャンネル数、最大ブロック長、遅れの小さい順に並べた有限な係数を渡してFIRのハンドルを作ります。ハンドルは係数をコピーします。末尾の無音を含むインターリーブ形式のFloat32音声は呼び出し側が渡します。

```c
#include <portable_dsp/c_api.h>

int main(void) {
    const double kernel[] = {0.5, 0.25, -0.125};
    portable_dsp_c_fir* filter = 0;
    if (portable_dsp_c_fir_create(48000, 3, 1, kernel, 3, &filter) != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float impulse[] = {1, 0, 0};
    int32_t status = portable_dsp_c_fir_process(filter, impulse, 3, 3);
    portable_dsp_c_fir_destroy(filter);
    return status == PORTABLE_DSP_C_OK &&
           impulse[0] == 0.5f && impulse[1] == 0.25f && impulse[2] == -0.125f ? 0 : 1;
}
```

サイズが無効なら INVALID_ARGUMENT、有限でない入力やFloat32の有限範囲を超える出力には NUMERIC_ERROR が返ります。どちらの場合もバッファーとフィルター履歴は保たれます。リセットするとゼロ履歴から再生できます。FIRの関数はABIバージョン1への追加です。

<a id="filter-separate-channels-through-the-c-abi"></a>

#### Cのフィルターを左右別のバッファで処理する

`portable_dsp_c_low_pass_process_planar`、`portable_dsp_c_biquad_process_planar`、`portable_dsp_c_fir_process_planar` には、準備時と同じ数のチャンネルの入出力バッファを渡します。バッファごとに `frames` 個以上のFloat32サンプルを用意します。同じチャンネルの入力はその場で書き換えられます。それ以外の出力の重なりは拒否します。どのフィルターも、出力形式を切り替えてもチャンネルごとの履歴を保持します。

```c
#include <portable_dsp/c_api.h>

int32_t filter_stereo(portable_dsp_c_fir* filter, const float* left, const float* right,
                      float* output_left, float* output_right, size_t frames) {
    const float* inputs[] = {left, right};
    float* outputs[] = {output_left, output_right};
    return portable_dsp_c_fir_process_planar(filter, inputs, outputs, frames, 2);
}
```

動的ロード時は `low-pass-planar`、`biquad-planar`、`fir-planar` で対応を確認できます。1次ローパスには有限のサンプルを渡します。バイクアッドとFIRは、非有限の入力や範囲外の出力がある場合に `PORTABLE_DSP_C_NUMERIC_ERROR` を返し、出力と履歴を保ちます。Cサンプルでは処理形式を切り替え、左右のインパルス応答を照合します。 [インストール済みライブラリを使うCの例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="c-abi-compressor"></a>

<a id="compress-a-stereo-block-through-the-c-abi"></a>
### C ABIからステレオをコンプレッサーに通す

サンプルレート、ブロックの最大長、チャンネル数、固定設定を渡してコンプレッサーのハンドルを作ります。設定はライブラリ内にコピーされます。Float32の各フレームで左右に同じゲインを掛けます。入力から求めた検出レベルは呼び出し間で引き継ぎます。

```c
#include <portable_dsp/c_api.h>
#include <stdio.h>

int main(void) {
    const portable_dsp_c_compressor_settings settings = {0, 2, 0, 0, 0, 0};
    portable_dsp_c_compressor* compressor = 0;
    if (portable_dsp_c_compressor_create(48000, 1, 2, &settings, &compressor) != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float stereo[] = {4, -2};
    int32_t status = portable_dsp_c_compressor_process(compressor, stereo, 1, 2);
    portable_dsp_c_compressor_destroy(compressor);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }
    printf("%g %g\n", stereo[0], stereo[1]);
    return 0;
}
```

例では2と−1を出力します。フレーム数とインターリーブされた正確なサンプル数を渡します。サイズ不正はINVALID_ARGUMENT、有限でない入力やFloat32の範囲外の出力はNUMERIC_ERRORです。どちらの場合もバッファと内部の検出レベルを維持します。resetで検出レベルをクリアします。同じハンドルへの呼び出しは直列化し、使用後は破棄します。

コンプレッサーの関数はABIバージョン1に追加されています。以前のライブラリを動的に読み込む場合は4つのシンボルがあることを確認します。 [設定と図解](#stereo-compression) · [インストール済みライブラリを使うCの例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="compress-separate-stereo-channels-through-the-c-abi"></a>

#### C ABIで左右別のバッファをコンプレッサーに通す

`portable_dsp_c_compressor_process_planar` に、準備時と同じ数の入力・出力バッファを渡します。それぞれに `frames` 個以上のFloat32サンプルを確保します。同じチャンネルの入出力には同じバッファも使えます。別チャンネルや一部だけの重なりは `PORTABLE_DSP_C_INVALID_ARGUMENT`、非有限の入力やFloat32の有限範囲を超える出力は `PORTABLE_DSP_C_NUMERIC_ERROR` になります。どちらの場合も出力とエンベロープを保ちます。

```c
#include <portable_dsp/c_api.h>

int32_t compress_stereo(portable_dsp_c_compressor* compressor,
                        const float* left, const float* right,
                        float* output_left, float* output_right, size_t frames) {
    const float* inputs[] = {left, right};
    float* outputs[] = {output_left, output_right};
    return portable_dsp_c_compressor_process_planar(compressor, inputs, outputs, frames, 2);
}
```

左右別のバッファとインターリーブ出力を切り替えても、同じ検出器とリリースの状態を使います。しきい値0 dBFS、比率2:1、即時アタックなら、左右の1フレーム `4, −2` は `2, −1` になります。動的ロード時は `compressor-planar` または対応する関数を確認できます。 [インストール済みライブラリを使うCの例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="c-abi-compressor-sidechain"></a>

<a id="use-a-separate-detector-through-the-c-abi"></a>
#### C ABIから外部検出信号を使う

処理対象のチャンネル数でコンプレッサーを準備し、同じハンドルを使います。インターリーブの呼び出しでは、処理対象と検出信号それぞれの正確なFloat32サンプル数を指定します。チャンネル別の呼び出しでは各チャンネルのポインターを渡します。検出信号はモノまたはステレオで、処理対象とフレームを揃えます。検出バッファーと処理対象の書き込み先は分離します。

```c
int32_t portable_dsp_c_compressor_process_sidechain(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count,
    const float* detector, size_t detector_channels, size_t detector_sample_count);
int32_t portable_dsp_c_compressor_process_sidechain_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels);
```

動的に読み込む場合は `compressor-sidechain` または `compressor-sidechain-planar` と対応シンボルを確認できます。どちらもABI 1に追加された関数で、同じハンドルの検出状態を引き継いで形式を切り替えられます。サンプル数や経路が不正なら `PORTABLE_DSP_C_INVALID_ARGUMENT`、サンプルや演算結果が不正なら `PORTABLE_DSP_C_NUMERIC_ERROR` を返します。いずれも出力と検出状態を保持します。

しきい値0 dBFS、比率2:1の例では、モノの検出値−4がゲイン0.5を作り、ステレオの (0.5, −0.25) が (0.25, −0.125) になります。 [C](../../../../../sdk/portable-dsp/examples/c-api/main.c) · [API](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

サンプル位置を指定してしきい値とレシオを変更するには、`portable_dsp_c_compressor_create_with_curve` で最大イベント数を指定して準備します。ブロック内の位置順に並べた `portable_dsp_c_compressor_curve_event` を `portable_dsp_c_compressor_process_sidechain_curve_planar` に渡します。最後に成功した設定は次の呼び出しに引き継がれます。イベント用メモリは作成時に確保します。動的にロードする場合は `compressor-sidechain-curve-planar` を確認し、両関数を解決できます。 [Cの実行例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="c-abi-sample-peak-limiter"></a>

<a id="limit-sample-peaks-through-the-c-abi"></a>
### C ABIでサンプルピークを制限する

上限をdBFS、リリースをフレーム数で指定してハンドルを作ります。連続するブロックには同じハンドルを使うと、リリースの途中経過が引き継がれます。関数はABIバージョン1に追加されています。古いライブラリも動的に読み込む場合は、4つの関数があるか確認します。

```c
#include <portable_dsp/c_api.h>
#include <stdio.h>

int main(void) {
    portable_dsp_c_sample_peak_limiter* limiter = 0;
    if (portable_dsp_c_sample_peak_limiter_create(48000, 1, 2, 0, 2, &limiter) != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float stereo[] = {2, -4};
    int32_t status = portable_dsp_c_sample_peak_limiter_process(limiter, stereo, 1, 2);
    portable_dsp_c_sample_peak_limiter_destroy(limiter);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }
    printf("%g %g\n", stereo[0], stereo[1]);
    return 0;
}
```

例は0.5と−1を出力します。フレーム数と、左右を交互に並べたFloat32の総サンプル数を渡します。配置・サイズの不正は `PORTABLE_DSP_C_INVALID_ARGUMENT`、有限でない入力は `PORTABLE_DSP_C_NUMERIC_ERROR` です。どちらも音声とゲインを保持します。`reset` でゲインを1に戻します。同じハンドルへの呼び出しは直列化します。 [インストール済みライブラリを使うCの例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="query-the-lookahead-budget-from-c"></a>

#### Cで先読みフレーム数の上限を取得する

Cアプリから `portable_dsp_c_sample_peak_limiter_max_lookahead_frames` を呼ぶと、選んだストリーム構成と履歴用メモリ上限で利用できる最大先読みフレーム数が得られます。問い合わせ時にリミッターを生成する必要はありません。`PORTABLE_DSP_C_OK` で結果が0の場合、そのストリームやメモリ上限では先読みを有効にできません。結果ポインターがNULLなら `PORTABLE_DSP_C_INVALID_ARGUMENT` を返します。

```c
size_t maximum = 0;
int32_t status = portable_dsp_c_sample_peak_limiter_max_lookahead_frames(
    48000, 64, 2, 1024, &maximum);
```

動的ロードするホストは、シンボルを取得する前に `sample-peak-limiter-lookahead-budget` を確認できます。この問い合わせはC ABI 1への追加です。

<a name="c-abi-limiter-lookahead"></a>

<a id="use-a-c-lookahead-limiter"></a>
#### Cから先読みリミッターを使う

`portable_dsp_c_sample_peak_limiter_create_lookahead` に履歴メモリの上限を渡して作成し、`portable_dsp_c_sample_peak_limiter_latency_frames` で冒頭の遅延を取得します。最後の入力の後は `portable_dsp_c_sample_peak_limiter_drain` に正のフレーム容量と `capacity_frames * channels` 個分のバッファを渡し、`written` が0になるまで残りの音を取り出します。書き込んだ範囲だけが変わります。排出を始めた後で次のストリームを処理するには、ハンドルをリセットします。動的に読み込むアプリは追加された3つのシンボルで先読み対応を確認できます。ABIはバージョン1です。 [インストール済みライブラリを使うCの例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="drain-a-c-lookahead-limiter-into-separate-channels"></a>

##### Cの先読みリミッターから末尾を左右別に取り出す

左右別のFloat32入出力には `portable_dsp_c_sample_peak_limiter_process_planar` を使います。入力が終わったら `portable_dsp_c_sample_peak_limiter_drain_planar` で末尾を取り出します。出力バッファごとに `capacity_frames` サンプル分を確保し、バッファ同士を重ねません。同じハンドルで末尾の一部をインターリーブで取り出し、残りを左右別に受け取れます。

```c
#include <portable_dsp/c_api.h>

int32_t read_stereo_tail(portable_dsp_c_sample_peak_limiter* limiter,
                         float* left, float* right, size_t capacity, size_t* written) {
    float* outputs[] = {left, right};
    return portable_dsp_c_sample_peak_limiter_drain_planar(limiter, outputs, capacity, 2, written);
}
```

各バッファで変わるのは先頭の `written` サンプルだけです。正の容量を渡し、`written` が0になるまで読み出します。1フレームでも取り出した後に新しい入力を渡す場合は先にリセットします。対応はチャンネル別処理の `sample-peak-limiter-planar` と、末尾読み出しの `sample-peak-limiter-lookahead-planar` で確認できます。C++では `SamplePeakLimiter::drain_planar` を使います。 [インストール済みライブラリを使うCの例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="c-abi-sine-voice"></a>

<a id="render-an-instrument-voice-from-c"></a>
#### Cから単音音源を鳴らす

`portable_dsp_c_sine_voice_create` にサンプルレート、最大ブロック長、チャンネル数、アタック・リリースのフレーム数、イベント容量を指定します。イベント容量は0〜65,536件で、作成時に確保します。`portable_dsp_c_sine_voice_render` にはフレーム順のイベントと、`frames * channels` 個の書き込み可能なFloat32サンプル領域を渡します。音源は出力を書き換えます。不正なイベントがあれば出力全体を保持します。

`portable_dsp_c_sine_voice_reset` で発音を止め、`portable_dsp_c_sine_voice_destroy` で解放します。ABI 1の共有ライブラリを動的に読むアプリは追加4シンボルで対応を確認できます。 [インストール済みCライブラリを使う例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="call-the-installed-c-library-from-python"></a>
### Pythonからインストール済みのCライブラリを呼び出す

標準ライブラリの ctypes で、指定したパスのライブラリを読み込み、処理前にABI版を照合します。LinuxとmacOSではインストール先の lib にある共有ライブラリ、Windowsでは bin にあるDLLを指定します。

```sh
python examples/c-api/portable_dsp_gain.py ./c-abi-install/lib/libportable_dsp_c.so
```

```text
[0.25, -0.25, 0.5, -0.125]
```

自分のプログラムで再利用するには、モジュールの検索パスに examples/c-api を加え、FixedGain をインポートします。呼び出し中はほかの処理が同じバッファーにアクセスしないようにします。

```python
from array import array
from portable_dsp_gain import FixedGain

gain = FixedGain("./c-abi-install/lib/libportable_dsp_c.so")
samples = array("f", [0.5, -0.5, 1.0, -0.25])
gain.apply(samples, 0.5)
```

FixedGain.apply は、書き込み可能で連続し、適切に整列したネイティブFloat32バッファーをその場で更新し、None を返します。サンプル数はバッファーから取得します。レイアウトが不適合なら TypeError、C関数がゲインを拒否した場合は ValueError、ABI版が合わない場合はライブラリ読み込み時に RuntimeError になります。

<a id="keep-delay-state-across-python-blocks"></a>
#### Pythonでブロック間のディレイ履歴を保つ

連続したブロックが同じストリームに属する場合は FixedDelay を使います。インストール済みのCディレイインターフェースを使い、FixedGain と同じ書き込み可能なネイティブFloat32バッファーを受け取ります。コンテキストマネージャーは、例外が発生した場合も含め、Pythonのコードブロックを抜けるとハンドルを解放します。

```python
from array import array
from portable_dsp_delay import FixedDelay

with FixedDelay("./c-abi-install/lib/libportable_dsp_c.so", sample_rate_hz=48000,
                max_block_frames=3, channels=2, delay_frames=2) as delay:
    first = array("f", [1, -1])
    next_block = array("f", [2, -2, 3, -3, 4, -4])
    delay.process(first)
    delay.process(next_block)
    print(list(first), list(next_block))
```

```text
[0.0, 0.0] [0.0, 0.0, 1.0, -1.0, 2.0, -2.0]
```

FixedDelay.process はブロックをその場で書き換え、None を返します。フレーム数はサンプル数と設定したチャンネル数から求めます。端数のフレームや最大値を超えるブロックでは ValueError が発生し、サンプルとディレイ履歴は保たれます。履歴を消すには reset、コンテキストマネージャーを使わずに作ったハンドルを解放するには close を使います。

<a id="filter-consecutive-float32-blocks-from-python"></a>
<a id="use-separate-delay-channels-from-python"></a>

##### Pythonでディレイをチャンネル別に処理する

読み込んだライブラリの対応は `delay.supports_planar` で確認します。`delay.process_planar(inputs, outputs=None)` には、同じフレーム数の、連続したネイティブFloat32バッファをチャンネルごとに渡します。`outputs` を省略すると入力をその場で更新します。戻り値は `None` です。`process` と同じ履歴を使い、不正なバッファの割り当てでは `ValueError` が発生します。旧ABI 1では `process` のインターリーブ処理を使えます。

```python
from array import array
from portable_dsp_delay import FixedDelay

with FixedDelay("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=2,
                channels=2, delay_frames=2) as delay:
    if delay.supports_planar:
        delay.process(array("f", [1, -1, 2, -2]))
        left, right = array("f", [3, 4]), array("f", [-3, -4])
        delay.process_planar((left, right))
        print(list(left), list(right))  # [1.0, 2.0] [-1.0, -2.0]
```

#### Pythonで連続するFloat32ブロックにフィルターをかける

OnePoleLowPass の例では、インストール済みの共有ライブラリを読み込み、Cの例と同じフィルターを準備します。カットオフの単位はHzです。ストリームごとにコンテキストマネージャーを1つ使うと、連続ブロック間で履歴が保持され、終了時にハンドルが解放されます。

```python
from array import array
from portable_dsp_low_pass import OnePoleLowPass

with OnePoleLowPass("./c-abi-install/lib/libportable_dsp_c.so", sample_rate_hz=48000,
                    max_block_frames=2, channels=2, cutoff_hz=12000) as low_pass:
    for block in (array("f", [1, 0]), array("f", [0, 0, 0, 0])):
        low_pass.process(block)
        print([round(value, 6) for value in block])
```

```text
[0.732051, 0.0]
[0.196152, 0.0, 0.052559, 0.0]
```

フィルターは FixedDelay と同じく、書き込み可能なインターリーブFloat32バッファーを使い、process、reset、close を備えます。カットオフ周波数やブロックサイズが無効なら ValueError が発生します。

<a id="process-normalized-biquad-coefficients-from-python"></a>
#### Pythonで正規化係数の2次フィルターを使う

Biquad の例では正規化係数を b0、b1、b2、a1、a2 の順で渡します。インストール済みのCフィルターを使い、ストリームをディレイやローパスの例と同じ方法で管理します。

```python
from array import array
from portable_dsp_biquad import Biquad

with Biquad("./c-abi-install/lib/libportable_dsp_c.so", sample_rate_hz=48000,
            max_block_frames=4, channels=1,
            coefficients=(0.25, 0.5, 0.25, -0.5, 0.25)) as biquad:
    for block in (array("f", [1, 0]), array("f", [0, 0, 0, 0])):
        biquad.process(block)
        print(list(block))
```

```text
[0.25, 0.625]
[0.5, 0.09375, -0.078125, -0.0625]
```

ブロックに有限でないサンプルがある場合や結果がFloat32の有限範囲を超える場合は ArithmeticError になります。ブロックサイズが無効なら ValueError です。いずれも渡した音声とフィルター履歴を保ちます。

<a name="python-fir"></a>

<a id="filter-separate-channels-from-python"></a>

#### Pythonで左右別のバッファをフィルターに通す

独立サンプルの `OnePoleLowPass`、`Biquad`、`Fir` では `supports_planar` と `process_planar(inputs, outputs=None)` が使えます。連続したネイティブFloat32バッファを同じフレーム数でチャンネルごとに渡します。`outputs` を省略すると入力をその場で更新します。`process` と切り替えてもチャンネルごとの履歴が続きます。

```python
from array import array
from portable_dsp_fir import Fir

with Fir("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=2,
         channels=2, coefficients=(.5, .25, -.125)) as fir:
    if fir.supports_planar:
        impulse = array("f", [1, -2])
        fir.process(impulse)
        left, right = array("f", [0, 0]), array("f", [0, 0])
        fir.process_planar((left, right))
        print(list(left), list(right))  # [0.25, -0.125] [-0.5, 0.25]
```

旧ABI 1で `supports_planar` が偽の場合は `process` でインターリーブ処理を使います。バイクアッドとFIRでは不正なバッファの割り当てで `ValueError`、数値エラーで `ArithmeticError` が発生します。ローパスには有限の入力を渡します。 [現行版と旧版のテスト](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_planar_filters.py)

<a name="python-compressor"></a>

<a id="compress-a-stereo-buffer-from-python"></a>
#### Pythonからステレオバッファをコンプレッサーに通す

単体のCompressorコンテキストマネージャーはインストール済みC ABIを使います。書き込み可能なインターリーブのネイティブFloat32バッファをその場で処理し、コンテキスト終了時にハンドルを解放します。処理に失敗したブロックでは、バッファと内部の検出レベルを維持します。

```sh
python examples/c-api/portable_dsp_compressor.py ./c-abi-install/lib/libportable_dsp_c.so
```

```python
from array import array
from portable_dsp_compressor import Compressor

with Compressor("./c-abi-install/lib/libportable_dsp_c.so",
                sample_rate_hz=48000, max_block_frames=2, channels=2, ratio=2) as compressor:
    frames = array("f", [4, -2, 0.5, -2])
    compressor.process(frames)
    print(list(frames))
```

最初の出力は(2, −1)、次は約(0.3535534, −1.4142135)です。設定やサイズの不正はValueError、書き込めないバッファや形式の不一致はTypeError、数値異常はArithmeticErrorになります。以前のバージョン1にシンボルがなければ、コンプレッサーAPIを利用できないことをローダーが報告します。

[Pythonクライアント](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_compressor.py) · [C APIと設定](#c-abi-compressor)

<a id="compress-separate-channels-from-python"></a>

##### Pythonで左右別のバッファをコンプレッサーに通す

読み込んだライブラリの対応は `compressor.supports_planar` で確認します。`compressor.process_planar(inputs, outputs=None)` には、同じフレーム数の、連続したネイティブFloat32バッファをチャンネルごとに渡します。`outputs` を省略すると入力をその場で更新します。`process` へ切り替えても、左右共通の検出器とリリース状態を引き継ぎます。

```python
from array import array
from portable_dsp_compressor import Compressor

with Compressor("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=2,
                channels=2, ratio=2, release_frames=3) as compressor:
    if compressor.supports_planar:
        left, right = array("f", [4]), array("f", [-2])
        compressor.process_planar((left, right))
        print(list(left), list(right))  # [2.0] [-1.0]
```

バッファの重なりなどの割り当てエラーでは `ValueError`、非有限の入力やFloat32の有限範囲を超える出力では `ArithmeticError` が発生します。いずれの場合も出力とエンベロープを保ちます。旧ABI 1でコンプレッサーを備えるライブラリでは、`process` でインターリーブ処理を使えます。

<a id="python-compressor-sidechain"></a>

<a id="duck-audio-with-a-separate-detector-from-python"></a>
##### Pythonで別の信号を使って音量を下げる

`process_sidechain(samples, detector, detector_channels=1)` は `supports_sidechain`、`process_sidechain_planar(inputs, detector, outputs=None)` は `supports_sidechain_planar` で利用可否を確認できます。モノまたはステレオの検出信号は、処理対象と同じフレーム数を渡します。

```python
from array import array
from portable_dsp_compressor import Compressor

with Compressor("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=2,
                channels=2, ratio=2) as compressor:
    music = array("f", [0.5, -0.25, 0.5, -0.25])
    if compressor.supports_sidechain:
        compressor.process_sidechain(music, array("f", [0, -4]))
    else:
        compressor.process(music)
```

すべて連続したネイティブFloat32バッファーを使います。書き込み可能な検出バッファーは内容を変えずに参照し、読み取り専用なら呼び出し中だけコピーします。出力先は書き込み可能で、参照中の検出バッファーと重ならないようにします。両形式は同じハンドルで検出状態を共有します。旧ライブラリでは対応プロパティを調べて通常の圧縮を選べます。

```sh
python examples/c-api/portable_dsp_compressor.py SHARED_LIBRARY --sidechain
```

`Compressor` を作成するときに `max_events` を指定して、オートメーションイベント用の領域を確保します。`process_sidechain_planar(..., events=...)` に `CompressorCurveEvent(frame_offset, threshold_db, ratio)` を渡します。位置は処理中のブロックの先頭を基準にします。`supports_sidechain_curve` でイベントを受け取れるように準備したかを確認できます。`max_events` を省略すると、旧ライブラリのチャンネル別サイドチェイン処理も使えます。

```sh
python examples/c-api/portable_dsp_compressor.py SHARED_LIBRARY --curve
```

<a name="python-sample-peak-limiter"></a>

<a id="limit-sample-peaks-from-standalone-python"></a>
#### 独立したPythonプログラムでサンプルピークを制限する

インストール済みのPortable DSP Cライブラリを読み込み、書き込み可能なFloat32のインターリーブ配列を渡します。複数ブロックで同じリミッターを使うとリリースの状態が続きます。コンテキストを出るとハンドルが解放されます。

```python
from array import array
from portable_dsp_sample_peak_limiter import SamplePeakLimiter

with SamplePeakLimiter("./c-abi-install/lib/libportable_dsp_c.so",
                       sample_rate_hz=48000, max_block_frames=2, channels=2, release_frames=2) as limiter:
    stereo = array("f", [2, -4, 0.25, -0.5])
    limiter.process(stereo)
    print(list(stereo))
```

最初の左右サンプルは (0.5, −1)、次は約 (0.136276, −0.272551) になります。設定や配置の不正は `ValueError`、配列形式の不一致は `TypeError` です。有限でない入力は `ArithmeticError` となり、ブロックとゲインを保持します。以前のABIバージョン1のライブラリにリミッターが含まれていない場合、読み込み時に `RuntimeError` を返します。 [Pythonの実行例](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sample_peak_limiter.py) · [SamplePeakLimiter](#sample-peak-limiter)

<a name="python-limiter-lookahead"></a>

<a id="use-lookahead-from-standalone-python"></a>
#### 独立したPythonアプリから先読みを使う

Cの実行例のディレクトリで `python portable_dsp_sample_peak_limiter.py SHARED_LIBRARY --lookahead` を実行します。`LookaheadSamplePeakLimiter` には正の `lookahead_frames` と履歴容量 `max_history_bytes` を指定します。`latency_frames` で遅延を読み、`process(samples)` で入力を処理し、最後に書き込み可能なインターリーブFloat32バッファを `drain(samples)` に渡します。戻り値は書き込んだフレーム数です。排出で音を取り出した後、新しく入力する前にリセットします。例では遅延も排出も2フレームです。以前のABI 1でも、ゼロ先読みのシンボルがあれば `SamplePeakLimiter` を使えます。 [独立したPythonの実行例](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sample_peak_limiter.py)

<a id="process-and-drain-separate-limiter-channels-from-python"></a>

##### Pythonの先読みリミッターを左右別に処理して末尾を取り出す

Pythonの両リミッタークラスで `supports_planar` と `process_planar(inputs, outputs=None)` が使えます。チャンネルごとに、同じフレーム数の、連続したネイティブFloat32バッファを渡します。`outputs` を省略すると入力をその場で更新します。出力形式を切り替えても、同じ遅延とリリース状態を引き継ぎます。

```python
from array import array
from portable_dsp_sample_peak_limiter import LookaheadSamplePeakLimiter

with LookaheadSamplePeakLimiter("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=3,
                                channels=2, lookahead_frames=2, max_history_bytes=1024) as limiter:
    if limiter.supports_planar and limiter.supports_planar_drain:
        left, right = array("f", [.5, .5, 4]), array("f", [.25, -.25, 2])
        limiter.process_planar((left, right))
        tail_left, tail_right = array("f", [0, 0]), array("f", [0, 0])
        written = limiter.drain_planar((tail_left, tail_right))
        print(list(tail_left[:written]), list(tail_right[:written]))
```

`LookaheadSamplePeakLimiter` では `supports_planar_drain` を確認してから `drain_planar(outputs)` を呼び出します。戻り値は書き出したフレーム数で、各チャンネルの先頭からその数だけを書き換えます。出力バッファ同士を重ねず、戻り値が0になるまで呼び出します。`drain` と `drain_planar` は同じ末尾の読み出しを引き継ぎます。1フレームでも取り出した後に入力を再開する場合はリセットします。旧ABI 1では `process` と、先読み対応版なら `drain` を使えます。

<a id="run-a-standalone-stereo-filter-and-limiter-chain"></a>

##### 単体Pythonでステレオフィルターとリミッターをつなぐ

48 kHzのステレオ音声に、12 kHzの1次ローパスと2フレームの先読みリミッターをかけます。両処理で同じ左右バッファのビューを借用します。入力終了後に先読みで保留された音声を末尾へ足し、先頭から遅延分を取り除きます。入力が先読みより短い場合も、仕上がりは入力と同じフレーム数です。

```sh
python examples/c-api/portable_dsp_planar_chain.py SHARED_LIBRARY --block-frames 3
```

コマンドは各チャンネル7フレームと線形ピーク1.0を表示します。検証したライブラリではブロック長を1、2、3、5、8フレームに変えてもFloat32出力は同一でした。テストでは、同じ設定でインターリーブ処理した結果とも左右を照合します。 [独立Pythonの例](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_planar_chain.py) · [テスト](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_planar_chain.py)

<a name="query-the-limiters-memory-budget-from-python"></a>

##### Pythonで先読みのメモリ上限を問い合わせる

`LookaheadSamplePeakLimiter` に渡す先読みフレーム数は、準備前に `max_lookahead_frames` で確認できます。正の整数は設定できる最大フレーム数です。0はストリーム構成や予算のため先読みを有効にできない状態、`None` は読み込んだABI 1ライブラリが問い合わせに未対応であることを表します。問い合わせが未対応のライブラリでも、既存の先読み設定で処理を続けられます。負の整数や `size_t` の範囲を超える整数は `ValueError` になります。

```python
from portable_dsp_sample_peak_limiter import max_lookahead_frames

maximum = max_lookahead_frames(
    "./c-abi-install/lib/libportable_dsp_c.so",
    sample_rate_hz=48000, max_block_frames=64, channels=2, max_history_bytes=256,
)
```

<a name="run-the-planar-chain-on-a-wav-file"></a>

##### WAVファイルにローパスと先読みリミッターを適用する

```bash
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --ceiling-db -12 --lookahead-frames 6 --max-history-bytes 256 --block-frames 1024
```

低域は `--low-shelf HZ DB`、高域は `--high-shelf HZ DB` で設定します。片方だけでも両方でも使えます。処理順はローパス → 低域シェルフ → 高域シェルフ → リミッターです。中心周波数は 0 Hz より大きく、入力 WAV のナイキスト周波数未満にします。Python の `low_shelf` と `high_shelf` には `centerHz` と `gainDb` の辞書を渡します。MCP では、読み込んだライブラリが対応する設定を `lowShelf` と `highShelf` として受け取ります。書き出し結果には指定したシェルフの設定も含まれます。

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9
```

`--preview` を付け、出力先を指定せずに実行すると、書き出し前に結果を測定できます。書き出しと同じ先読み補償・丸め・PCM の上限を使い、チャンネル別の最大値 `outputPeakLinear`、出力フレーム数、処理設定を返します。Python では `preview_planar_chain_wav(library_path, source, **settings)` を呼び出せます。読み取り専用の MCP ツール `portable_dsp_wav_preview_planar_chain` は同じ処理設定を受け取り、レポートを直接返します。`--describe-preview` でスキーマを確認できます。

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav --preview --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9
```

書き出し時にプレビューと照合するには、プレビューに `--include-input-identities` を付け、保存した JSON を書き出し時の `--expected-input-identities` に渡します。WAV のバイト列、シェルフ、ピーク上限、先読み、履歴バッファーの上限を照合します。ブロック長は変更できます。Python では `include_input_identities=True` と `expected_input_identities` を使います。MCP では `includeInputIdentities: true` を指定し、返された `inputIdentities` を書き出しツールの `expectedInputIdentities` に渡します。

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav --preview --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9 --include-input-identities > preview.json
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9 --expected-input-identities preview.json
```

モノラルまたはステレオのPCM16・3バイトPCM24を読み込みます。ローパスのカットオフ周波数はサンプルレートの4分の1です。`--ceiling-db` またはPythonのキーワード引数 `ceiling_db` で、サンプルピークの上限を−120から0 dBFSの範囲で指定できます。既定値は−6 dBFSです。書き出し時は上限に相当するPCMの絶対値を整数に切り下げ、指定した上限を超えないようにします。CLIでは `--lookahead-frames` と `--max-history-bytes`、Pythonでは `lookahead_frames` と `max_history_bytes`、MCPでは `lookaheadFrames` と `maxHistoryBytes` を指定できます。既定値は2フレームと1,024バイトです。遅延補正後もサンプルレート、チャンネル数、フレーム数は入力と同じです。先読みフレーム数が既定値と異なる場合は、補正したフレーム数を `latencyFrames` に返します。問い合わせに対応するライブラリでは、CLIとPythonのエラーに最大値が含まれます。MCPは `invalid_input` を返します。旧版でも生成時に予算を検証します。Python 3.12以降では、下位のパディングビットがゼロの24-in-32 PCMも読み込めます。出力は3バイトPCM24になります。未作成の出力パスを指定すると、処理後にJSONで結果を表示します。

JSONの `outputPeakLinear` は、WAVに保存されたチャンネル順に並びます。各値は丸めと上限の適用後、実際に書き込んだPCMサンプルの絶対値の最大をフルスケールで割った値です。空のファイルでは全チャンネルが0になります。

PythonのWAV書き出しは保存先のディレクトリに一時ファイルを作り、RIFFのパディングを加える前にPCMのバイト数を検査します。宣言したバイト数と一致した場合に出力を確定します。その間に別の処理が保存先を作った場合は、そのファイルを保持します。

`python examples/c-api/portable_dsp_planar_chain_wav.py --describe` で、ライブラリを読み込む前に入出力のスキーマを確認できます。[ローカルのWAV用MCPアダプター](#run-the-wav-delay-as-a-local-mcp-tool)は、チャンネル別のローパス処理と、先読みリミッターのチャンネル別処理・末尾取り出しに対応するライブラリで、このツールを一覧に表示します。設定した音声ディレクトリ内のWAVファイル名を指定すると、新しいファイル名と `audioResult.outputPeakLinear` が返ります。

```json
{"name":"portable_dsp_wav_planar_chain","arguments":{"source":"input.wav","destination":"filtered.wav","ceilingDb":-12}}
```

処理前後のWAVを比較するには、サンプルクライアントを使って解析用のローカルMCPにも接続します。書き出したWAVを区間ごとに測定し、チャンネルごとの最大値を処理時の報告と照合します。`comparison` には区間ごとの処理前後のピークとRMSが入り、`inspectionPeakLinear` には解析側で実測した出力のピークが入ります。値が一致しなければエラーを報告します。

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio input.wav inspected.wav --planar-chain-ceiling-db -12 --lookahead-frames 6 --max-history-bytes 256 --frames-per-window 1024
```

解析サーバーが一度に返せる区間数をクライアントが取得し、上限を超えるWAVは複数の範囲に分けて測定します。結果の `comparison.windows` には指定した区間幅とファイル先頭からのフレーム位置が入り、最後の区間が短い場合もその長さを保持します。

`--summary-only` を付けると、処理前後のファイル全体のピーク、RMS、差分をチャンネル別に `comparisonSummary` で取得できます。解析サーバーが範囲サマリーを公開していればそれを呼び出します。従来の解析サーバーでは、全範囲を1つの窓として計測して同じ結果を返します。空のファイルでは各値が0になります。

比較CLIでも `--planar-chain-ceiling-db` と一緒に `--lookahead-frames` と `--max-history-bytes` を指定できます。指定どおりに処理したWAVを、区間ごとの比較と `--summary-only` のどちらでも解析できます。既定値と異なる先読みを使う場合、補正したフレーム数は `audioResult.latencyFrames` に入ります。

どちらかのオプションを指定すると、比較クライアントは書き出しを依頼する前に上限を問い合わせます。設定した先読みが予算を超える場合は、使用できる最大フレーム数を表示します。ライブラリが上限の問い合わせに未対応の場合は、書き出し側でリミッターを準備できるか確認します。

プラナー比較では、書き出しと計測の前後に元のWAVのファイル識別子、サイズ、時刻情報を照合します。差が見つかった場合は比較結果を返さず終了します。書き出し後に変更を検出した場合、出力WAVはすでにディスクにあります。

<a name="check-the-wavs-lookahead-budget-before-rendering"></a>

##### WAVを書き出す前に先読み上限を調べる

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav --inspect-budget --max-history-bytes 256 --block-frames 1024
```

書き出しに使うブロック長と履歴用メモリ上限を指定します。入力 WAV を一定量ずつ読み、音声形式、フレーム数、先読みできる最大のフレーム数 `maxLookaheadFrames` を JSON で返します。`0` は予算内で先読みを確保できない状態、`null` は読み込んだライブラリが上限の問い合わせに未対応の状態です。出力先の指定は不要で、ファイルは作成しません。Python からはサンプルの `inspect_planar_chain_wav_budget(library_path, source, *, block_frames=4096, max_history_bytes=1024) -> dict` を使えます。 事前確認ではPCMのバイト列を一定量ずつ読み、宣言されたフレーム数の分だけデータがあることと、24-in-32 PCMのパディングビットがゼロであることを確認します。

ローカル MCP で同じ事前確認を行うには、サーバーの音声ディレクトリにある WAV のファイル名を `portable_dsp_inspect_planar_wav_budget` に渡します。CLI と同じ項目を構造化された結果で返します。カタログではプラナー処理ツールと並んで読み取り専用として表示されます。

```json
{"name":"portable_dsp_inspect_planar_wav_budget","arguments":{"source":"input.wav","maxHistoryBytes":256,"blockFrames":1024}}
```

<a name="python-sine-voice"></a>

<a id="render-the-instrument-from-standalone-python"></a>
#### 独立したPythonアプリから単音音源を鳴らす

Cの実行例のディレクトリで `python portable_dsp_sine_voice.py SHARED_LIBRARY` を実行します。`SineVoice` に書き込み可能なインターリーブFloat32と `SineEvent` の列を渡します。ノートオンはブロック内フレーム、`note-on`、符号なしノートID、周波数（Hz）、ゲインを指定します。ノートオフには `note-off`、同じID、周波数・ゲインとも0を指定します。コンテキストマネージャーでネイティブハンドルを解放できます。

例は左右2チャンネルで、アタック・リリース各4フレームの出力から左8サンプルを表示します。以前のABI 1ライブラリに音源がなければ、作成時にその旨を報告します。 [Pythonの音源実行例](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice.py)

`SineEvent(frame, "note-choke", note_id)` を渡すと、リリース中でも指定フレームで発音を止められます。プールでは同じフレームの後続イベントでボイスを再利用できます。旧ライブラリを使うと `render()` が `ValueError` を返し、サンプルと音源の状態を保持します。

単音やボイスプールに `SineEvent(frame, "note-gain", note_id, linear_gain=.25)` を渡すと、発音中の指定ノートだけがそのフレームで振幅0.25に変わります。イベント追加前のDLLでは `ValueError` が返り、音声バッファーを保持します。

`SineEvent(frame, "note-frequency", note_id, frequency_hz=6000)` で発音中の該当ノートの周波数を指定できます。位相と音量エンベロープは連続します。イベント追加前のライブラリでは `ValueError` が返り、出力が保持されます。

<a name="c-abi-sine-voice-pool"></a>

<a id="use-the-voice-pool-from-c"></a>
#### Cから複数ボイスを使う

C ABI 1に `portable_dsp_c_sine_voice_pool_create`、`render`、`reset`、`destroy` を追加しました。設定には `portable_dsp_c_sine_voice_pool_settings`、イベントには単音と共通の `portable_dsp_c_sine_event` を渡します。メモリ上限にはCイベント変換用の領域も含みます。ブロックを拒否した場合、インターリーブ音声と発音状態を保持します。Cの実行例では2音を同時発音し、片方のリリース後に次の音を受け付けます。 [Cの宣言](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

`portable_dsp_c_sine_event.kind` に `PORTABLE_DSP_C_SINE_NOTE_CHOKE` を指定すると、ノートIDに一致する音を指定フレームで即座に止められます。周波数とゲインは0です。Cの実行例では、同じフレームで空きボイスを再利用することも確認します。以前のABI 1ライブラリはこのイベントを `PORTABLE_DSP_C_INVALID_ARGUMENT` として拒否し、出力を保持します。

`PORTABLE_DSP_C_SINE_NOTE_GAIN` の周波数を0にし、`linear_gain` を0〜1で渡すと、発音中のノートの振幅が指定フレームで変わります。Cの実行例ではフレーム1で0.250、リリース中のフレーム5で0.125になります。イベント追加前のABI 1ライブラリはこのイベントを拒否して、出力を保持します。

`PORTABLE_DSP_C_SINE_NOTE_FREQUENCY` に0より大きくナイキスト周波数未満の周波数とゲイン0を渡します。Cの実行例ではフレーム1で6000 Hzに切り替わり、フレーム2で0.5303301になります。追加前のABI 1ライブラリはこのイベントを拒否して、出力を保持します。

<a id="render-directly-into-separate-c-audio-channels"></a>
#### Cの左右チャンネルバッファに直接レンダーする

左右が別々のFloat32バッファになっているホストは、そこに音声を直接レンダーできます。準備時に指定したチャンネル数だけ、`frames` サンプル以上を書き込めるバッファを渡します。チャンネルバッファ、ポインター配列、イベントは別々に置きます。途中でインターリーブ出力からチャンネル別出力に切り替えても、同じ音源ハンドルが発音中の状態を引き継ぎます。

単音には `portable_dsp_c_sine_voice_render_planar`、複音には下の関数を使います。動的ロード時はCの機能一覧で `sine-voice-planar` または `sine-voice-pool-planar` を確認できます。旧ABI 1のライブラリは、既存のインターリーブ出力をホストの作業バッファで受け取れます。

```c
#include <portable_dsp/c_api.h>

int32_t render_pool_stereo(portable_dsp_c_sine_voice_pool* pool,
                          float* left, float* right, size_t frames,
                          const portable_dsp_c_sine_event* events, size_t event_count) {
    float* outputs[] = {left, right};
    return portable_dsp_c_sine_voice_pool_render_planar(pool, outputs, frames, 2, events, event_count);
}
```

Cの例では、2音を鳴らしたままインターリーブ出力からチャンネル別出力に切り替えます。バッファの重複や未定義イベントが拒否されても出力と発音状態が保たれることを確認します。 [Cの検証例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="python-sine-voice-pool"></a>

<a id="use-multiple-voices-from-standalone-python"></a>
#### Pythonから同時発音する

`SineVoicePool` に書き込み可能なインターリーブFloat32と、単音と同じ `SineEvent` を渡します。準備時に `max_voices`、`max_events`、`max_storage_bytes` を指定します。単音のみ対応する旧ABI 1ライブラリを選んだ場合は、複数ボイスのAPIが利用できないことが通知されます。

```python
from array import array
from portable_dsp_sine_voice import SineEvent, SineVoicePool

samples = array("f", [0]) * 16
with SineVoicePool("libportable_dsp_c.so", sample_rate_hz=48000, max_block_frames=8,
                   channels=2, max_voices=2, max_events=2, max_storage_bytes=4096) as instrument:
    instrument.render(samples, (
        SineEvent(0, "note-on", 1, 440, .25),
        SineEvent(0, "note-on", 2, 660, .25),
    ))
```

<a name="sine-voice-program-wav"></a>

<a id="render-a-json-note-program-to-pcm16-wav"></a>
#### JSONの発音リストからPCM16 WAVを書き出す

発音位置は0起点の整数サンプルフレームです。`programVersion` はこの独立音源の入力契約を識別します。サンプルレート、チャンネル、出力の総フレーム数、アタックとリリース、フレーム順のイベントを指定します。ノートオンはノートID、周波数、リニアゲインを持ち、ノートオフは同じIDを使います。出力の総フレーム数にはリリースを収める長さも含めます。

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py --describe
python examples/c-api/portable_dsp_sine_voice_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  examples/c-api/sine_voice_program.json voice.wav
```

実行例は48 kHzステレオ、48,000フレームに4イベントを反映します。検証した2つのブロック長で同じWAVになりました。コマンドは音声の寸法とイベント数を返し、処理が完了したファイルを出力します。 [発音リストの例](../../../../../sdk/portable-dsp/examples/c-api/sine_voice_program.json)

`--describe` にインストール済み共有ライブラリのパスを渡すと、JSONに `{"frame": 3, "kind": "note-choke", "noteId": 7}` を書けるか確認できます。コマンドはC ABIから音源の種類とイベントの機能IDを読み取ります。このとき音声のレンダーは行いません。機能一覧を持たない旧ABI 1では、独立した音源で短い音声試験を行います。WAV書き出しにも同じライブラリを使います。`--describe-voice-pool LIBRARY` は複音のプール、`--describe-delay-send LIBRARY` はセンド付き処理が使う単音を確認します。ライブラリの指定を省略した場合は共通のノートオンとノートオフを表示します。

ノート単位の音量変更に対応するライブラリは、`{"frame": 1, "kind": "note-gain", "noteId": 7, "linearGain": 0.25}` も表示します。ノートオンとノートオフの間に置くと、発音中の振幅が変わります。比較例でPCM16のフレーム1は8192、リリース中のフレーム5は4096です。

ノート単位の音程変更に対応するライブラリでは、`{"frame": 1, "kind": "note-frequency", "noteId": 7, "frequencyHz": 6000}` が表示されます。ナイキスト周波数未満のHzを指定します。12000 Hzから切り替える例では位相が続き、フレーム2のPCM16は17378になります。

単音、ディレイセンド、複数ボイスともに既定はPCM16です。CLIで `--sample-bits 24`、MCPの要求で `"sampleBits": 24` を指定するとパック形式のPCM24で書き出せます。指定は出力形式に適用され、ノートプログラムやフレーム数は維持されます。PCM24の結果には `sampleBits: 24` が入ります。48 kHzで周波数12 kHz、線形ゲイン2⁻¹⁸のノートを鳴らすと、ピークはPCM24の整数値32になります。書き出したWAVはPCM24対応のディレイやFIRなどにそのまま渡せます。

<a name="render-sine-voice-pool-wav"></a>

<a id="render-overlapping-notes-to-pcm16-wav"></a>
#### 重なるノートをPCM16 WAVにする

`--voice-pool` に最大同時発音数とネイティブメモリの上限を指定します。JSONの絶対サンプル位置とノートIDは単音と共通です。各音を個別にリリースでき、後半で同時発音数を超えた場合も処理全体を拒否します。全ブロックの処理に成功した時点でWAVを書き出します。 [3音の発音リスト](../../../../../sdk/portable-dsp/examples/c-api/sine_chord_program.json)

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py --describe-voice-pool
python examples/c-api/portable_dsp_sine_voice_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  examples/c-api/sine_chord_program.json chord.wav --voice-pool 3 4096
```

ネイティブのイベント領域は、ノートイベントが最も多いブロックに合わせて確保します。JSON全体のイベント数にも上限があります。時間的に分散したイベントは `--block-frames` を小さくすると、同じメモリ上限で処理できる場合があります。同一フレームのイベントは同じブロックに入ります。

<a name="render-sine-delay-send-wav"></a>

<a id="write-the-voice-and-its-delayed-send-to-wav"></a>
#### 直接音とディレイの戻りを一つのWAVにする

`--delay-send` に遅延フレーム数、直接音のゲイン、ディレイ音のゲインを順に渡します。両ゲインは0〜1です。2経路を足し合わせてからPCM16に変換します。出力の長さは `frames` の指定どおりです。発音の余韻とディレイの戻りを残す場合は、その時間も `frames` に含めます。

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py --describe-delay-send
python examples/c-api/portable_dsp_sine_voice_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  examples/c-api/sine_voice_program.json voice-send.wav --delay-send 1920 0.5 0.25
```

<a name="sine-voice-program-over-mcp"></a>

<a id="render-the-note-program-through-local-mcp"></a>
#### ローカルMCPで発音リストをWAVにする

`portable_dsp_wav_sine_voice` の `destination` に設定済みの音声フォルダ内で未使用のWAVファイル名を指定し、`program` に下記の例のJSONオブジェクトを直接渡します。`blockFrames` で処理単位を指定できます。読み込んだCライブラリが単音音源のAPIを公開している場合に、ツール一覧に表示されます。結果にはWAVファイル名と `audioResult.outputFrames`（フレーム数）、`audioResult.eventCount`（イベント数）が入ります。WindowsではMCPと直接実行で処理単位を変え、WAVの全バイトが一致することを確認しました。 [発音リストの例](../../../../../sdk/portable-dsp/examples/c-api/sine_voice_program.json)

アダプターは起動時にC ABIの機能一覧を読み込みます。一覧がない旧版ではCLIと同じ音声試験を行います。単音、ディレイセンド、複音プールのツールは、対応する音源がサポートする場合に `note-choke` を公開します。呼び出す前に `tools/list` のスキーマで確認できます。未対応のライブラリでは `invalid_request` が返り、WAVは作成されません。

3つの音源ツールは、ノート単位の音量変更に対応する場合に `note-gain` も一覧へ載せます。フレーム、ノートID、`linearGain` を渡すと、WAVのファイル名と音声情報が返ります。イベント追加前のライブラリでは `invalid_request` が返り、指定先にWAVは作られません。

ノート単位の音程変更に対応する音源は `note-frequency` も表示します。ノートIDとフレームに加え、Hzで `frequencyHz` を渡します。MCPの例はフレーム3で6 kHzに変更し、フレーム4でPCM16の−11585を確認します。

<a name="render-sine-voice-pool-over-mcp"></a>

<a id="render-a-chord-through-local-mcp"></a>
#### ローカルMCPで和音をWAVにする

`portable_dsp_wav_sine_voice_pool` に `program` を直接渡し、未使用のWAV名 `destination`、最大同時発音数 `maxVoices`、メモリ上限 `maxStorageBytes` を指定します。Cライブラリが複数ボイスのAPIを公開している場合にツール一覧に表示されます。Windowsでは、1秒の和音のWAVが直接コマンドの出力と全バイト一致しました。

<a name="mix-sine-delay-send-over-mcp"></a>

<a id="mix-a-delayed-send-through-local-mcp"></a>
#### ローカルMCPでディレイをミックスする

音源とディレイを一度の呼び出しでミックスする場合は `portable_dsp_wav_sine_delay_send` を選びます。同じ `program` オブジェクトと未使用のWAV名 `destination` に加えて、`delayFrames`、`dryGain`、`sendGain` を渡します。結果にはファイル名、出力フレーム数、3つのミックス設定が入ります。Windowsでは直接コマンドとWAVの全バイトが一致しました。

<a name="inspect-sine-voice-over-mcp"></a>

<a id="measure-the-rendered-note-program"></a>
#### 別のMCP接続で発音と無音の区間を測る

```sh
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  ./example-build/portable_dsp_wav_gain ./audio examples/c-api/sine_voice_program.json \
  measured-voice.wav --sine-program --frames-per-window 2400
```

クライアントはレンダー側が返したWAV名を独立したローカル検査サーバーに渡します。JSON結果には窓ごとのチャンネル別ピーク、ピーク位置、RMSが入ります。付属の例ではフレーム21,600〜23,999と45,600〜47,999のピークとRMSがゼロで、2つの音のピークは最大0.25でした。

![50ミリ秒ごとに測定した左チャンネルのピークとRMS](../../../../../sdk/portable-dsp/examples/c-api/sine-mcp-measurement.svg)

`--sine-program` と `--sample-bits 24` を指定すると、パック形式のPCM24を書き出して計測します。`audioResult` と `inspection` の両方に `sampleBits: 24` が入ります。48 kHzでピークがPCM24の整数値32になる小さな音でも、独立した検査サーバーがPCMサンプルのピーク位置とRMSを再現しました。

<a name="compress-pcm16-wav"></a>

<a id="write-a-compressed-pcm16-wav"></a>
#### 圧縮したPCM16 WAVを書き出す

インストール済みライブラリと未使用の出力先を指定します。モノラルまたはステレオのPCM16 WAVをブロック単位で読み、検出レベルをブロック間で引き継ぎます。サンプルレートとフレーム数は入力と同じです。出力時は最近接整数に丸め、PCM16の上下限に収めます。全フレームの処理が成功してから出力ファイルを配置します。

```sh
python examples/c-api/portable_dsp_compressor_wav.py --describe
python examples/c-api/portable_dsp_compressor_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  input.wav compressed.wav --threshold-db=-12.041199826559248 --ratio 2 --release-frames 3
```

記述子では、しきい値、レシオ、ニー、アタック、リリース、メイクアップを機械可読のフィールドで取得できます。結果は適用した設定、チャンネル数、サンプルレート、フレーム数を返します。内部ピークを検出し、テールフレームは0です。

![ステレオPCM16の3フレームで、リリース中も減衰が続くことを示す。](../../../../../sdk/portable-dsp/examples/c-api/compressor-wav.svg)

例の設定では、最初のステレオサンプル(16384, −8192)は(11585, −5793)になります。検出レベルが下がる間に、次の(4096, 2048)は(3264, 1632)になります。1フレームずつ処理しても、まとめて処理しても同じPCMになります。 [コマンドのソース](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_compressor_wav.py)

CLIとMCPはパック形式のPCM24にも対応します。Python 3.12以降では、32ビットコンテナに24有効ビットを持ち、下位のパディングがゼロのWAVE_FORMAT_EXTENSIBLEも読み取れます。どちらの入力も元のサンプルレートとフレーム数を保ち、パック形式のPCM24を出力します。結果には `sampleBits: 24` が入り、拡張形式では `sourceContainerBits: 32` も返ります。

<a id="compress-wav-with-sidechain"></a>

<a id="duck-one-wav-with-another-wav-as-the-detector"></a>
#### 別のWAVを検出信号にして音量を下げる

`--sidechain` に、処理対象と位置を揃えたモノまたはステレオWAVを指定します。両方のサンプルレートとフレーム数を揃えます。対応するブロックを読み、検出WAVのピークでゲインを決め、処理対象の音だけを書き出します。

ステレオの検出信号では、各フレームの左右のうち絶対値が大きいサンプルでゲインを決め、処理対象の両チャンネルに同じゲインを適用します。WAV試験では最大振幅のパルスを検出信号の右から左へ切り替え、同じピークを持つモノ検出信号と出力を照合します。

自動化の試験では、ピークが左右を移るフレームでしきい値と圧縮比も変えます。両方の検出信号で出力の4フレームが一致し、処理ブロック長を1・2・3フレームに変えても同じ結果になります。

`--sidechain` と `--detector-gain-db=-6.020599913279624` を指定すると、ピークを検出する前に検出信号の振幅を半分にします。MCPでは固定設定・自動化の両ツールで `detectorGainDb` を使います。範囲は−120〜+24 dB、既定値は0 dBです。Float32の検出信号にゲインを掛けるため、PCMの最大振幅でクリップせず、入力WAVも保持します。0以外の値は `audioResult.detectorGainDb` に記録し、再レンダーで使います。初期ゲインの省略と0 dBはいずれも等倍です。

`curvePlan.events` の各イベントに、絶対位置の `frame` と、`thresholdDb`、`ratio`、`detectorGainDb` のうち少なくとも1つを指定します。指定した項目はそのフレームの処理前に切り替わり、省略した項目は直前の値または初期値を保持します。たとえば `{"frame":12000,"detectorGainDb":0}` は、しきい値と圧縮比を維持して検出ゲインを等倍に戻します。

配布試験では、両方の検出WAV、固定設定と自動化のレポート、ネイティブライブラリでの再レンダー記録を残します。`portable_dsp_compare_sidechain_measurements.py --require-detector-handoff CAPTURE` で、4フレームのサンプル値と保存ファイルを照合できます。

`--replay-handoff-library LIBRARY` を加えると、保存済み設定から4通りを1・2・3フレームのブロックで再レンダーします。再レンダーに使ったライブラリの識別情報は、各成果物を生成したライブラリと別に記録されます。

`--replay-library LIBRARY` ですべての保存済みレポートを再レンダーします。短いPCM16の試験は1・2フレーム、8,201フレームのPCM24の試験は257・4,096フレームで処理します。`--require-detector-gain` は減衰・増幅の2例を必須にし、それぞれ1・3フレームで照合します。`--require-detector-gain-curve` は切り替え・保持・等倍復帰を含む5フレームの例を必須にし、1・2・5フレームで照合します。`--require-sparse-detector-curve` は変更項目だけを書いた曲線と全項目を明示した曲線のWAVを照合し、省略形式のレポートを1・5フレームで再レンダーします。 `--require-split-detector-curve` は同じフレームに分けて書いた入力イベントを残すレポートも必須にし、1・5フレームの分割で明示形式と同じWAVになることを確認します。すべてを含む成果物では計29回です。レポート別のブロック長は `freshReplayBlocks` に記録します。

```sh
python examples/c-api/portable_dsp_compressor_wav.py SHARED_LIBRARY music.wav ducked.wav --sidechain key.wav --threshold-db=-18 --ratio 4 --release-frames 2400
python examples/c-api/portable_dsp_compressor_wav.py --describe-sidechain
```

入力はPCM16とパック済みPCM24を組み合わせられます。Python 3.12以降は有効24ビットの32ビットPCMコンテナも扱えます。出力は処理対象のサンプルレート、チャンネル数、フレーム数を引き継ぎ、24ビットは3バイトに詰めて保存します。結果には検出WAVのチャンネル数とビット深度が入ります。サイドチェーンには `compressor-sidechain` 対応ライブラリが必要です。サンプルレートや長さの不一致、未対応ライブラリ、不正な入力では出力を作成しません。

<a id="compress-wav-with-sidechain-curve"></a>
<a id="apply-a-sidechain-curve-to-a-wav"></a>

#### WAVにサイドチェインの設定変更を適用する

`--curve-plan` には入力WAVの先頭から数えたフレーム番号を昇順に指定します。変更する項目が異なれば、同じフレームのイベントを分けて書けます。たとえば `{"frame":2,"thresholdDb":-18}` と `{"frame":2,"detectorGainDb":-6}` は、フレーム番号2の処理前にまとめて適用されます。同じフレームで同じ項目を複数回指定すると拒否されます。必要なC ABI機能は記述子で確認でき、`eventCount` はまとめる前の入力件数です。

レンダー前に `python portable_dsp_compressor_wav.py --check-sidechain-curve program.wav key.wav plan.json` で入力と曲線を検査できます。DSPライブラリや出力先は不要です。MCPの `portable_dsp_wav_check_sidechain_curve` は `source`、`sidechain`、`curvePlan` を受け取り、同じJSONを返します。どちらもPCM、サンプルレートと長さの一致、イベントの範囲を確認します。結果には元の件数 `eventCount`、統合後の変更フレーム数 `changeFrameCount`、最初と最後の変更フレームが入ります。

CLIで `--include-merged-events`、MCPで `includeMergedEvents: true` を指定すると、変更フレームごとに1件にまとめた `mergedCurvePlan` が返ります。元のdB値を保ち、省略した項目は埋めません。そのまま `curvePlan` に渡すか、`--curve-plan` で読むJSONとして保存できます。

CLIで `--include-input-identities`、MCPで `includeInputIdentities: true` を指定すると、入力WAVごとの名前・バイト数・SHA-256が返ります。`curvePlanSha256` は元のイベント列を、キー順をそろえた空白なしのUTF-8 JSONとして計算します。整形だけなら同じ値になり、WAVやイベントの値が変わると対応するハッシュが変わります。

検査した入力でレンダーするには、結果の `inputIdentities` オブジェクトをJSONに保存して `--expected-input-identities` で渡します。MCPでは `portable_dsp_wav_sidechain_curve` の `expectedInputIdentities` に同じオブジェクトを指定します。曲線やWAVが違えばレンダー前に拒否し、出力の確定前にも入力を照合します。`mergedCurvePlan` を使う場合は、統合後の曲線で検査し直してそのチェックサムを使います。

固定設定のサイドチェイン圧縮では、Pythonで `portable_dsp_compressor_wav.py --check-sidechain PROGRAM.wav DETECTOR.wav` を実行するか、MCPの `portable_dsp_wav_check_sidechain` に `source` と `sidechain` を渡します。出力WAVを作らずにPCM・サンプルレート・フレーム数を検査します。返された `inputIdentities` は `--expected-input-identities`、または `portable_dsp_wav_sidechain_compressor` の `expectedInputIdentities` に渡せます。`program` と `detector` の2項目だけを含み、測定レポートの同じ項目も使えます。

```json
{"events":[{"frame":2,"thresholdDb":-24,"ratio":6}]}
```

```sh
python examples/c-api/portable_dsp_compressor_wav.py SHARED_LIBRARY music.wav ducked.wav --sidechain key.wav --curve-plan plan.json --threshold-db=-18 --ratio 4
python examples/c-api/portable_dsp_compressor_wav.py --describe-sidechain-curve
```

<a name="compress-wav-over-mcp"></a>

<a id="compress-pcm16-wav-over-local-mcp"></a>
#### ローカルMCPでPCM16 WAVにコンプレッサーをかける

追加のPCM16サーバーは、インストール済みCライブラリにコンプレッサーのAPIがあるときに `portable_dsp_wav_compressor` を公開します。起動時にライブラリと、処理対象の音声フォルダーを指定します。WAVの処理はコマンドラインと共通です。

```sh
python -B examples/c-api/portable_dsp_delay_wav_mcp.py ./c-abi-install/lib/libportable_dsp_c.so ./audio
```

`tools/list` で単位・範囲・既定値を確認します。音声フォルダー内の `dry.wav` を加工するには、次の引数で `tools/call` を送ります。

```json
{
  "name": "portable_dsp_wav_compressor",
  "arguments": {
    "source": "dry.wav",
    "destination": "compressed.wav",
    "thresholdDb": -12.041199826559248,
    "ratio": 2,
    "releaseFrames": 3
  }
}
```

`artifact.name` が出力ファイル名です。`audioResult` から適用した設定、サンプルレート、チャンネル数、フレーム数を読めます。下の試験は異なるブロックサイズでMCPとCLIを実行し、WAV全体を照合します。出力名が使用済みなら `output_open` を返します。拒否された呼び出しは既存ファイルを保持します。 [MCP試験](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_delay_wav_mcp.py)

外部検出に対応するライブラリでは、`tools/list` に `portable_dsp_wav_sidechain_compressor` が表示されます。オートメーション対応版には `portable_dsp_wav_sidechain_curve` も表示されます。処理対象と検出用のWAVは、設定した音声フォルダー内のファイル名で指定します。変更点は `curvePlan` に直接渡し、フレーム番号は入力WAVの先頭から数えます。

```json
{
  "name": "portable_dsp_wav_sidechain_curve",
  "arguments": {
    "source": "dry.wav",
    "sidechain": "key.wav",
    "destination": "ducked.wav",
    "thresholdDb": -18,
    "ratio": 4,
    "curvePlan": {"events": [{"frame": 2, "thresholdDb": -24, "ratio": 6}]}
  }
}
```

<a name="measure-wav-compression"></a>

<a id="measure-compression-with-a-second-mcp-connection"></a>
#### 2つのMCP接続で圧縮前後を測る

まずコンプレッサーに処理を依頼し、次に元ファイル名と出力名をWAV検査ツールへ渡します。2つの接続には同じ音声フォルダーを指定します。JSON結果には、対応する区間ごとに左右のピークとRMSが入ります。

```sh
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  example-build/portable_dsp_wav_gain ./audio dry.wav compressed.wav \
  --threshold-db=-12.041199826559248 --ratio 2 --release-frames 3 --frames-per-window 2
```

サイドチェインのレポートの `fileIdentities` には、処理対象・検出用・出力WAVの名前、バイト数、ファイル全体のSHA-256が入ります。クライアントは入力の識別情報をレンダーに渡し、測定後に3ファイルを再照合します。レンダーは処理前にチェックサムを、WAVの確定前に入力ファイルの変化を確認します。変更を検出した場合はレポートを返しません。

曲線付きレポートには `curvePlanSha256` も記録します。`sidechain.curvePlan` のイベント順を保ち、JSONのキーを並べ替えて空白を省いたUTF-8表現で計算するため、レポートの整形で値は変わりません。再レンダーの前にこの値を確認します。この項目を持たない旧レポートも、対応するWAVを使って検証できます。

採取したすべての曲線付きレポートにこの項目を必須とするには、`portable_dsp_compare_sidechain_measurements.py` に `--require-curve-digest` を指定します。配布試験では新しい記録にこのオプションを使います。

保存したレポートと3つのWAVをPythonの標準ライブラリだけで照合できます。第2引数にはWAVを置いたディレクトリを指定します。照合の対象はWAVのバイト列です。

```sh
python examples/c-api/portable_dsp_wav_identity.py report.json ./audio
```

`--verify-levels` を付けると、処理対象と出力のWAVから、区間ごとのピーク・RMSとその差を再計算してレポートと照合します。PCM16、パックされたPCM24、およびPythonのWAVリーダーで扱える24-in-32 PCMに対応します。

この照合では、検出用WAVと処理対象のサンプルレート・フレーム数が一致し、出力が想定どおりのパックされたPCM形式で、報告された音声情報が実ファイルと一致することも確認します。

`--replay-library` を指定すると、インストール済みのPortable DSPライブラリで保存済みのコンプレッサー設定と変化計画を使って再レンダーします。測定値を照合した後、一時フォルダへ書き出したWAVを保存済みのWAVとバイト単位で比較します。

```sh
python -S examples/c-api/portable_dsp_wav_identity.py report.json ./audio --replay-library LIBRARY
```

`--replay-block-frames` を複数指定すると、同じ保存済みの出力を異なる処理ブロック長で照合できます。ブロックの境界でも、設定変更は指定されたサンプル位置で適用されます。

```sh
python -S examples/c-api/portable_dsp_wav_identity.py report.json ./audio --replay-library LIBRARY \
  --replay-block-frames 257 --replay-block-frames 4096
```

WAV配布試験では、2種類のPCM24コンテナで同じ8,201フレームのモノラル音声を処理し、4,100フレームの区間を2つと最後の1フレームを照合します。出力のパックされたPCM24がバイト単位で一致し、RMSを書き換えた場合と最後のフレームを省いた場合は検証に失敗することを確認します。

同じ測定を再現するには、新しいフォルダに3フレームのステレオ音声とモノラル検出音声を作ります。2番目のフレーム（番号は1）で、左チャンネルのピークとRMSが0.5から0.0625になります。

```sh
python -S examples/c-api/portable_dsp_sidechain_fixture.py ./sidechain-fixture
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  example-build/portable_dsp_wav_gain ./sidechain-fixture program.wav ducked.wav \
  --threshold-db=-12.041199826559248 --ratio 2 --frames-per-window 1 \
  --sidechain detector.wav --curve-plan ./sidechain-fixture/curve.json > ./sidechain-fixture/report.json
python -S examples/c-api/portable_dsp_wav_identity.py ./sidechain-fixture/report.json ./sidechain-fixture
```

SDK配布CIは保存したWAVを再照合し、`curve.json`、`fixed.json`、`automated.json` と一緒に、Linux・Windows・macOSごとの `portable-dsp-sidechain-measurement-*` アーティファクトに保存します。

`portable-dsp-sidechain-comparison` ジョブは3環境の成果物を読み、PCM16から各フレームのピークとRMSを計算し直し、環境間で出力サンプルを照合します。展開した成果物のフォルダを渡せば、オフラインでも同じ検証を実行できます。

```sh
python -S examples/c-api/portable_dsp_compare_sidechain_measurements.py ./linux ./windows ./macos
```

現在のCI成果物の `pcm24-automation/` には、8,201フレームの入出力と検出用WAV、6件の変更を含む計画、257・4,096フレームのブロックでの再レンダー結果が入ります。`--require-pcm24-automation` を付けると、この記録も必須として照合します。

`producer.json` にはGitコミット、OS、CPUアーキテクチャ、使用したDSPライブラリとWAV検査ツールのSHA-256を記録します。CIの照合では、すべての成果物が同じコミットを報告し、Linux・Windows・macOSの結果が各1件ずつあることを確認します。

`--require-producer-library` に `producer.json` のパスを渡すと、再レンダー用ライブラリを読み込む前に、バイト数とSHA-256が記録と一致するか検証します。ライブラリの名前や配置場所を変更しても照合できます。

CIの成果物の `library-replays/` には3件の再レンダー結果が入ります。照合ジョブは、再レンダーに使ったライブラリのハッシュ、ブロック長、出力WAVの識別情報を、バイナリの記録と保存済みの測定結果に照らして確認します。

```sh
python -S examples/c-api/portable_dsp_wav_identity.py ./capture/fixed.json ./capture \
  --replay-library LIBRARY --require-producer-library ./capture/producer.json
```

サイドチェインを測る場合は `--sidechain key.wav` を追加します。フレーム位置を指定した設定変更も測るには `--curve-plan plan.json` を加えます。`--frames-per-window 1` を指定すると、しきい値とレシオが変わるサンプルを確認できます。レポートには検出用WAV名、渡した設定変更、処理対象の前後のピークとRMSが入ります。

元と出力の同じフレーム範囲を比較します。出力WAVは測定の前に完成します。測定に失敗した場合も、指定した名前で出力WAVを開けます。

検証用音源では、先頭2フレームの左チャンネルのピークが圧縮前の1から0.5に下がりました。

![圧縮前後の左チャンネルのピークとRMS](../../../../../sdk/portable-dsp/examples/c-api/compressor-mcp-measurement.svg)

<a name="limit-peak-in-pcm16-wav"></a>

<a id="limit-peaks-in-a-pcm16-wav"></a>
#### PCM16 WAVのピークを制限する

モノラルまたはステレオのPCM16 WAVと、未使用の出力先を指定します。出力WAVは元のサンプルレートとフレーム数を保持します。結果の `ceilingPcm16` は整数サンプルの上限です。

```sh
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py --describe
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  input.wav limited.wav --ceiling-db=-1 --release-frames 3
```

−1 dBFSでは整数振幅を29,204までに制限し、フルスケールの左右 (32767, −32768) を (29204, −29204) にします。丸めたサンプルにも上限を適用します。0 dBFSではPCM16の最大・最小値を維持し、−120 dBFSでは出力の全サンプルが0です。全処理が成功すると出力ファイルを配置します。 [WAVリミッターのソース](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sample_peak_limiter_wav.py)

先読みの有無にかかわらず、CLIとMCPはパック形式のPCM24を処理できます。Python 3.12以降では、32ビットコンテナに24有効ビットを格納し、下位のパディングがゼロのWAVE_FORMAT_EXTENSIBLEも入力できます。どちらも元のサンプルレートとフレーム数を保ち、パック形式のPCM24で出力します。結果は `sampleBits: 24` と整数の上限 `ceilingPcm24` を返し、拡張形式を入力した場合は `sourceContainerBits: 32` も返します。振幅を半分に制限すると、整数の上限は4,194,304です。指定した上限が整数の間にある場合は、出力が超えないよう絶対値を切り下げます。

<a name="limit-wav-lookahead"></a>

<a id="compensate-lookahead-in-a-pcm16-wav"></a>
#### 先読みの遅延を補正してPCM16 WAVに書き出す

2フレーム先読みすると、処理結果の冒頭に2フレームの無音が入ります。WAVコマンドはこの無音を取り除き、入力終了後に取り出した2フレームをファイル末尾に収めます。サンプルレートと総フレーム数は入力と同じです。`latencyFrames` は補正した遅延、`tailFrames` はファイルに追加したフレーム数で、この操作では0です。

```sh
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py --describe-lookahead
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  input.wav limited.wav --ceiling-db=-1 --lookahead-frames 2 --max-history-bytes 1024
```

上限をフルスケールの半分に設定したステレオ3フレームの試験では、ブロック分割を変えても出力は `(4096, −2048)`、`(2048, −2048)`、`(-16384, 8192)` でした。 [WAVリミッターのソース](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sample_peak_limiter_wav.py)

<a name="limit-wav-over-mcp"></a>

<a id="limit-pcm16-sample-peaks-over-local-mcp"></a>
#### ローカルMCPでPCM16 WAVのピークを制限する

既存のPCM16標準入出力サーバーを、共有ライブラリと音声フォルダーを指定して起動します。リミッターの関数があれば、`tools/list` に `portable_dsp_wav_sample_peak_limiter` が表示されます。引数には指定したフォルダー内のファイル名を使います。

```json
{
  "name": "portable_dsp_wav_sample_peak_limiter",
  "arguments": {
    "source": "dry.wav",
    "destination": "limited.wav",
    "ceilingDb": -1,
    "releaseFrames": 3
  }
}
```

結果の `artifact.name` に出力名、`audioResult` に `ceilingPcm16`、フレーム数、設定が入ります。音声処理はCLIと共通で、既存ファイルを保持します。

<a name="limit-wav-lookahead-over-mcp"></a>

<a id="limit-a-wav-with-lookahead-over-local-mcp"></a>
#### ローカルMCPで先読みリミッターを使う

先読みでの作成・遅延取得・排出に対応するライブラリを使うと、ローカルPCM16サーバーの一覧に `portable_dsp_wav_sample_peak_limiter_lookahead` が表示されます。ゼロ先読みは対応ライブラリで引き続き使えます。

```json
{
  "name": "portable_dsp_wav_sample_peak_limiter_lookahead",
  "arguments": {
    "source": "dry.wav",
    "destination": "limited.wav",
    "ceilingDb": -1,
    "lookaheadFrames": 2,
    "maxHistoryBytes": 1024
  }
}
```

結果は設定した音声フォルダ内のWAV名を返します。`audioResult` の `latencyFrames` は補正した遅延で、`sourceFrames` と `outputFrames` は同じ、`tailFrames` は0です。試験では設定をそろえるとCLIとWAVのバイト列が一致しました。 [MCPサーバーのソース](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_delay_wav_mcp.py)

<a id="apply-a-fixed-impulse-response-from-python"></a>
#### Pythonから固定のインパルス応答を適用する

Firはインストール済みの共有ライブラリを読み込み、準備済みのプロセッサーに係数をコピーし、書き込み可能なネイティブFloat32バッファーに適用します。Python例では同じプロセッサーで2ブロックを処理します。

```python
from array import array
from portable_dsp_fir import Fir

with Fir("./c-abi-install/lib/libportable_dsp_c.so", sample_rate_hz=48000,
         max_block_frames=2, channels=1, coefficients=(0.5, 0.25, -0.125)) as fir:
    impulse = array("f", [1])
    tail = array("f", [0, 0])
    fir.process(impulse)
    fir.process(tail)
    print([*impulse, *tail])
```

```text
[0.5, 0.25, -0.125]
```

古いABIバージョン1のライブラリにFIRの関数が含まれない場合、作成時に RuntimeError が発生します。ブロックサイズが無効なら ValueError、有限でない入力やFloat32の有限範囲を超える出力では ArithmeticError が発生します。ブロックの処理に失敗した場合は、サンプルと履歴を保ちます。

<a name="fir-wav"></a>

<a id="apply-a-fixed-impulse-response-to-a-pcm16-wav"></a>
#### PCM16 WAVに固定のインパルス応答を適用する

有限な係数をタップの昇順に並べたJSON配列を渡します。CLIはモノラルまたはステレオのPCM16 WAVを読み、同じサンプルレートで新しいファイルを書き出します。最後の応答まで含めるにはテールのオプションを指定します。入力がある場合は係数数より1つ少ないフレーム数が加わり、空の入力は空のままです。

```sh
python -B examples/c-api/portable_dsp_fir_wav.py --describe
python -B examples/c-api/portable_dsp_fir_wav.py c-abi-install/lib/libportable_dsp_c.so \
  input.wav filtered.wav --coefficients-json '[0.5, 0.25, -0.125]' --include-tail
```

操作定義ではファイルを開いたり共有ライブラリを読み込んだりせず、係数配列、テールのオプション、結果の項目を確認できます。入力がモノラルPCM16の16384の1サンプルなら、出力は8192、4096、−2048です。結果JSONは入力1フレーム、出力3フレーム、テール2フレーム、係数3つを報告します。

保存先にファイルがある場合は処理を拒否します。デコードや数値処理の失敗時は作業中の出力を取り除き、入力を保ちます。

CLIとMCPはパック形式のPCM24に対応します。Python 3.12以降では、32ビットコンテナに24有効ビットを格納し、下位のパディングがゼロのWAVE_FORMAT_EXTENSIBLEも入力できます。どちらも指定したFIRのテールを含めてパック形式のPCM24で出力します。結果には `sampleBits: 24` が加わり、拡張形式の入力では `sourceContainerBits: 32` も返ります。

<a id="discover-and-apply-wav-fir-over-mcp"></a>
#### MCPでWAV用FIRを見つけて実行する

PCM16の標準入出力アダプターは、共有ライブラリがFIRの関数を公開しているときに portable_dsp_wav_fir を提供します。クライアントは tools/list で係数とテールの項目を確認し、設定した音声ディレクトリ内のWAVファイル名を渡します。

```json
{
  "name": "portable_dsp_wav_fir",
  "arguments": {
    "source": "input.wav",
    "destination": "filtered.wav",
    "coefficients": [0.5, 0.25, -0.125],
    "includeTail": true
  }
}
```

応答には新しいファイル名、フレーム数、係数数が入ります。数値エラーでは processing_failed が返り、出力ファイルは残りません。FIRに対応していないライブラリでは一覧に表示されません。

<a name="fir-mcp-analysis"></a>

<a id="measure-the-original-range-and-the-fir-tail"></a>
#### 入力と同じ区間とFIRのテールを測る

クライアントは2つのMCPセッションを使います。処理側は新しいWAVの名前を返します。解析側は入力と長さが同じ区間のピークとRMSを比較し、追加されたテールを別に測ります。テールがなければ tailInspection は null です。

```sh
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  example-build/portable_dsp_wav_gain ./audio input.wav filtered.wav \
  --coefficients-json '[0.5, 0.25, -0.125]' --frames-per-window 2
```

モノラルPCM16で16384の次にゼロを入れると、出力は8192、4096、−2048、ゼロになります。表は線形振幅を小数点以下6桁に丸めた値です。

```text
                 Frames    Peak       RMS
Input prefix       0–1     0.500000   0.353553
Output prefix      0–1     0.250000   0.197642
Output tail        2–3     0.062500   0.044194
```

<a id="delay-a-pcm16-wav-from-python"></a>
#### PythonでPCM16 WAVにディレイをかける

このオフライン例は、モノラルまたはステレオのPCM16 WAVを区切って読み、インストール済みのCディレイで処理して、サンプルレートとチャンネル数が同じ新しいWAVを書き出します。既定では入力と同じフレーム数です。空でない入力に --include-tail を指定すると、ディレイの末尾まで含めます。

```python
import struct
import wave

with open("delay-input.wav", "xb") as file, wave.open(file, "wb") as audio:
    audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    audio.writeframes(struct.pack("=6h", -32768, 32767, 16384, -1200, 1, -1))
```

```sh
python examples/c-api/portable_dsp_delay_wav.py ./c-abi-install/lib/libportable_dsp_c.so delay-input.wav delayed.wav --delay-frames 2 --block-frames 2
python examples/c-api/portable_dsp_delay_wav.py ./c-abi-install/lib/libportable_dsp_c.so delay-input.wav delayed-with-tail.wav --delay-frames 2 --block-frames 2 --include-tail
```

```text
Input              (-32768, 32767)  (16384, -1200)    (1, -1)
Same length        (0, 0)           (0, 0)            (-32768, 32767)
Tail included      (0, 0)           (0, 0)            (-32768, 32767)  (16384, -1200)  (1, -1)
```

出力を作成した後にフレーム数をJSONで返します。入力は元のバイト列を保持し、WAVを最後まで書き終えてから出力先に置きます。既存の出力先は上書きできません。出力は標準PCMヘッダーを持ち、付随メタデータを省略します。

同じCLIとMCP操作はパック形式のPCM24にも対応します。Python 3.12以降では、32ビットコンテナ中に24有効ビットを持ち、下位のパディングがゼロのWAVE_FORMAT_EXTENSIBLEも入力できます。どちらの24ビット入力も、指定したテールを含めてパック形式のPCM24を出力します。結果には `sampleBits: 24` が加わり、拡張形式を入力した場合は `sourceContainerBits: 32` も入ります。32有効ビットのPCMは対象外です。

<a id="discover-the-wav-delay-parameters"></a>
#### WAVディレイのパラメーターを取得する

ライブラリを選んだりWAVを開いたりする前に、--describe で機能記述をJSONとして取得できます。操作名、必要なABI、扱える音声形式に加え、入力パラメーターを表す inputSchema と、成功時のフレーム数を表す outputSchema を含みます。

```sh
python examples/c-api/portable_dsp_delay_wav.py --describe
```

delayFrames は正の整数フレーム数です。blockFrames の既定値は4096、includeTail の既定値は false です。共有ライブラリのパスは処理を起動する際に指定し、リクエストのスキーマには含まれません。処理開始時にABI版とディレイ関数を確認します。

<a id="run-the-wav-delay-as-a-local-mcp-tool"></a>
#### WAVディレイをローカルMCPツールとして実行する

オプションのstdioアダプターが同じWAVディレイの機能記述と処理を公開します。Python 3.12の環境に指定版のMCP依存関係を入れ、インストール済みの共有ライブラリと自分で管理する既存の音声フォルダーを渡して、クライアントからアダプターを起動します。

```sh
python -m pip install --only-binary=:all: -r examples/standalone/requirements-mcp.txt
python examples/c-api/portable_dsp_delay_wav_mcp.py ./c-abi-install/lib/libportable_dsp_c.so ./audio
```

例の delay-input.wav を音声フォルダーに置きます。ツールには設定したフォルダーを基準にWAVのファイル名だけを渡し、出力には未使用の名前を指定します。

```json
{"name":"portable_dsp_wav_delay","arguments":{"source":"delay-input.wav","destination":"delayed-with-tail.wav","delayFrames":2,"blockFrames":2,"includeTail":true}}
```

```json
{"artifact":{"name":"delayed-with-tail.wav","mediaType":"audio/wav"},"audioResult":{"sampleRateHz":48000,"channels":2,"sourceFrames":3,"outputFrames":5,"delayFrames":2,"tailFrames":2}}
```

artifact.name を使って、設定した音声フォルダー内の新しいWAVを見つけます。出力先が既に存在する場合、名前が不正な場合、入力を読めない場合は構造化エラーを返します。

<a id="measure-the-peak-shift-after-a-delay"></a>
#### ディレイによるピーク位置の移動を測る

クライアントの例ではローカルMCPセッションを2つ開きます。余韻を含むWAVを生成し、返された artifact.name と audioResult.outputFrames をWAV検査ツールに渡します。スタンドアロンのWAV実行ファイルをビルドし、先ほどの delay-input.wav を共有の音声フォルダーに置きます。

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio delay-input.wav inspected-delay.wav --delay-frames 2
```

フレームの集計と、両ファイルの各チャンネルで最初に最大振幅となるフレームを返します。この例では元のピークはフレーム0、ディレイ後はフレーム2です。空のファイルや無音チャンネルのピーク位置と差分は null です。

```json
{"sourcePeakFrames":[0,0],"outputPeakFrames":[2,2],"peakFrameDelta":[2,2]}
```

<a id="filter-a-float32-stream-with-a-one-pole-low-pass"></a>
## Float32ストリームに1次ローパスフィルターをかける

音声ストリームに単純なローパスフィルターをかけるには OnePoleLowPass を使います。サンプルレート、最大ブロックフレーム数、チャンネル数、カットオフ周波数（Hz）を指定して準備します。カットオフは0より大きくサンプルレートの半分未満を指定し、その周波数でゲインが約−3 dBになります。直流ゲインは1です。

```cpp
#include <portable_dsp/one_pole_low_pass.hpp>

int main() {
    portable_dsp::OnePoleLowPass low_pass;
    if (!low_pass.prepare({48000, 2, 2}, 12000)) {
        return 1;
    }

    float block_a[]{1, 0};
    float block_b[]{0, 0, 0, 0};
    return low_pass.process(block_a, 1) && low_pass.process(block_b, 2) ? 0 : 1;
}
```

この例では左チャンネルにインパルスを、右チャンネルには無音を入力します。左は両ブロックにわたって減衰し、独立した右はゼロのままです。

```text
Frame              0           1           2
Left output        0.732051    0.196152    0.052559
Right output       0           0           0
```

連続するFloat32ブロックでは同じインスタンスを使います。チャンネルを交互に並べたサンプルには process、チャンネル別のバッファーには process_planar を使います。入力と出力を別々に指定する場合、出力に同じチャンネルの入力バッファーをそのまま使えます。それ以外の入出力の重なりや、出力同士の重なりは無効です。

準備とリセットは音声コールバックの外で行います。処理中にメモリーを確保せず、無効なブロック引数を受けた場合はサンプルや履歴を更新する前に false を返します。有限のサンプル値を渡し、同じインスタンスへの呼び出しは直列化します。

<a id="change-the-low-pass-cutoff-while-processing-a-stream"></a>

### ストリーム処理中にローパスのカットオフを変更する

C++の音源やエフェクトでカットオフを変更する位置でブロックを分け、準備済みインスタンスの `OnePoleLowPass::set_cutoff(double cutoff_hz) noexcept` を処理呼び出しの間に呼びます。戻り値は真偽値です。次のフレームから新しいカットオフを使い、チャンネルごとの履歴を保持します。更新でメモリーを確保しません。サンプル位置と呼び出し順はホストが管理します。

カットオフは0より大きく、準備時のサンプルレートの半分未満にします。準備前や無効な値では `false` を返し、状態を保持します。`reset()` は現在のカットオフを保ったまま履歴を消去します。ストリームの構成を変えるときは `prepare()` を使います。このメソッドはC++ APIにあります。

```sh
portable_dsp_planar_effect_chain --retune
```

48 kHzのインパルスで、最初のフレームを12 kHz、残りを6 kHzで処理し、減衰が連続することを確認できます。 [C++サンプル](../../../../../sdk/portable-dsp/examples/standalone/filter_and_limit_stereo.cpp)

<a id="change-the-cutoff-through-c-and-python"></a>

#### CとPythonからローパスのカットオフを変更する

C ABI 1のオプション機能 `low-pass-retune` を使います。動的に読み込むホストは機能IDを調べ、`portable_dsp_c_low_pass_set_cutoff` を取得します。処理ブロックの間に呼ぶと、次のフレームから新しいカットオフを使用します。どちらのバッファー形式でもチャンネルの履歴を保持します。無効な値やヌルハンドルは `PORTABLE_DSP_C_INVALID_ARGUMENT` を返します。

```c
int32_t portable_dsp_c_low_pass_set_cutoff(portable_dsp_c_low_pass* filter, double cutoff_hz);
```

Pythonでは `low_pass.supports_retune` を確認してから、ブロックの間で `low_pass.set_cutoff(6000)` を呼びます。旧ライブラリでは準備時の固定カットオフで処理できます。例では最初のサンプルの後で12 kHzから6 kHzに変更し、次の左チャンネルのサンプルは約0.346551になります。

```sh
python examples/c-api/portable_dsp_low_pass.py SHARED_LIBRARY --retune
```

[`portable_dsp_low_pass.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_low_pass.py)

<a id="change-the-low-pass-cutoff-at-a-wav-frame"></a>

#### WAVの指定フレームでローパスのカットオフを変更する

WAVの例では、`--change-frame` の直前まで初期カットオフで処理します。0から数えた指定フレームから `--target-cutoff-hz` を使い、フィルターの履歴を保持します。変更フレームは入力WAVの範囲内に指定します。無効な入力の場合は出力ファイルを作成しません。

```sh
python examples/c-api/portable_dsp_low_pass_wav.py SHARED_LIBRARY input.wav output.wav --cutoff-hz 12000 --change-frame 24000 --target-cutoff-hz 6000
```

`--describe-retune` で要求と結果のスキーマを確認できます。ローカルMCPは、ライブラリが `low-pass-retune` を公開しているときに `portable_dsp_wav_low_pass_retune` を提示します。指定項目は `cutoffHz`、`changeFrame`、`targetCutoffHz` です。結果には実際に使った値とWAVの情報が入ります。

<a id="schedule-cutoff-changes-in-a-wav"></a>

#### WAVに複数のカットオフ変更を指定する

`--cutoff-plan` に変更予定をJSON配列で渡します。各項目には0から数えた入力フレームとHz単位のカットオフを指定します。フレームは入力範囲内とし、小さい順に重複なく並べます。指定フレームから新しいカットオフを使い、前のフィルター履歴を保持します。この例では48 kHzのWAVが48,001フレーム以上必要です。

```json
[
  {"frame": 24000, "cutoffHz": 6000},
  {"frame": 48000, "cutoffHz": 3000}
]
```

```sh
python examples/c-api/portable_dsp_low_pass_wav.py SHARED_LIBRARY input.wav output.wav --cutoff-hz 12000 --cutoff-plan changes.json
```

ローカルMCPの `portable_dsp_wav_low_pass_plan` でも、同じ配列を `changes` に渡せます。CLIの `--describe-plan` でスキーマを確認できます。どちらの結果にも実際に適用した変更とWAVの情報が入ります。

選択区間を書き出すには、`--cutoff-plan` のコマンドに `--start-frame` と `--frame-count` を追加するか、MCPに `startFrame` と `frameCount` を渡します。周波数の変更は入力WAVの元のフレーム位置で適用します。選択区間の手前も処理するので、全体をレンダーしてから切り出した場合と同じ音になります。`sourceFrames` は入力全体、`outputFrames` は書き出した区間のフレーム数です。

読み取り専用のMCPツール `portable_dsp_wav_preview_low_pass_plan` は、フィルターの前後でチャンネルごとのピークとRMSを線形値で返します。書き出しと同じカットオフ計画と入力フレーム範囲を指定できます。`framesPerWindow` で最大256区間に分け、`includeClipping` で出力のクリップ数を取得できます。WAV書き出しと同じPCM丸めを使い、ファイルは生成しません。

CLIでは出力先を指定せずに実行します。`--describe-preview` でスキーマを表示できます。

```sh
python examples/c-api/portable_dsp_low_pass_wav.py SHARED_LIBRARY input.wav --preview --cutoff-hz 12000 --cutoff-plan changes.json --start-frame 2400 --frame-count 2400 --frames-per-window 1200
```

プレビューと同じ条件で書き出すには、MCPの `includeInputIdentities` またはCLIの `--include-input-identities` を指定します。返された `inputIdentities` をMCPでは `expectedInputIdentities` に渡し、CLIではJSONに保存して `--expected-input-identities` にそのパスを渡します。WAVのファイル名と内容、初期カットオフと変更計画、実際に選んだ入力フレーム範囲を照合します。一致しなければ出力ファイルは作成されません。

カットオフ計画とゲイン計画のプレビューでは、3バイトのPCM24も、32ビット容器に24ビットの有効データを持つWAVも `sampleBits: 24` になります。32ビット容器の場合は `sourceContainerBits: 32` も返します。測定値はどちらも24ビットのサンプル値を基準にします。

区間の書き出しを検証するには、次の例を実行します。出力PCMを全体レンダーの同じフレームと照合し、WAVのサンプルからプレビューの測定値を再計算します。JSONには測定値と両方の書き出しのハッシュが入ります。照合用の一時WAVは処理後に削除されます。全体レンダーに別ビルドのC ABIライブラリを使う場合は `--reference-library PATH` を指定します。

```sh
python examples/c-api/verify_low_pass_excerpt.py SHARED_LIBRARY input.wav changes.json --cutoff-hz 12000 --start-frame 2400 --frame-count 2400 --frames-per-window 1200 > comparison.json
```

SDKの配布検証は、Linux・Windows・macOSで `source.wav`、`plan.json`、`comparison.json` を保存します。ダウンロードした `portable-dsp-low-pass-excerpt-*` のフォルダーを、手元のライブラリで再検証できます。再検証では2つの書き出しのハッシュと、各区間のピーク・RMSを照合します。

```sh
python examples/c-api/low_pass_excerpt_evidence.py replay SHARED_LIBRARY portable-dsp-low-pass-excerpt-linux
```

<a id="measure-a-cutoff-plan-and-plot-the-result"></a>

### カットオフ変更前後の音量を図にする

入力WAV、同じJSONの変更予定、インストールした共有ライブラリ、ビルド済みの `portable_dsp_wav_gain` を使います。各測定窓のピーク値が棒、RMS値が横線です。処理後のオレンジ色の線はカットオフの適用位置を示します。PCM16 WAVを使用でき、入力ファイルはそのまま保持します。

[ステレオ音声の実測例](../../../../../sdk/portable-dsp/examples/c-api/low-pass-plan-preview.svg)。48 kHzで測定すると、第1チャンネルの200 Hzは元の音量に近いままです。第2チャンネルの8 kHzは、カットオフを16 kHzから3 kHz、さらに1 kHzへ下げるにつれて小さくなります。

```sh
python examples/c-api/preview_low_pass_plan.py SHARED_LIBRARY WAV_INSPECTOR input.wav changes.json levels.svg --cutoff-hz 12000 --window-frames 1200
```

<a id="apply-a-frame-gain-plan-to-a-wav"></a>

### フレーム単位のゲイン計画をWAVに適用する

`initialGain` と、昇順の `events` を持つJSONを渡します。各イベントには0から始まる入力フレーム `frame`、目標ゲイン `linearGain`、ランプ長 `rampFrames` を指定します。長さ0なら指定フレームで切り替えます。長さが正なら指定フレームから変化し、ランプの最後のフレームで目標値に達します。途中で次のイベントを適用することもできます。

```json
{"initialGain":0.25,"events":[{"frame":2,"linearGain":0.5,"rampFrames":0},{"frame":3,"linearGain":1,"rampFrames":4}]}
```

```sh
python examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY input.wav output.wav --gain-plan gain.json
```

MCPでは `portable_dsp_wav_gain_plan` を呼び、同じJSONオブジェクトを `gainPlan` に渡します。インストール済みCライブラリが `gain-ramp` に対応しているときに一覧へ表示されます。CLIの `--describe` では、ライブラリをロードせずにパラメーターの構造を確認できます。

```json
{"source":"input.wav","destination":"output.wav","gainPlan":{"initialGain":0.25,"events":[{"frame":2,"linearGain":0.5,"rampFrames":0},{"frame":3,"linearGain":1,"rampFrames":4}]}}
```

レンダー前の検査には、MCPの `portable_dsp_wav_check_gain_plan` に `source` と `gainPlan` を渡すか、以下のコマンドを使います。PCMを読み、WAVに対して予定を検査し、入力の仕様と `lastEventEndFrameExclusive` を返します。この値は最後のステップまたはランプが適用される最終フレームの次を指し、イベントがなければ0です。

```sh
python examples/c-api/portable_dsp_gain_plan_wav.py --check input.wav --gain-plan gain.json
```

保存前に音量の変化を測るには、`portable_dsp_wav_preview_gain_plan` に `source` と `gainPlan` を渡すか、以下のコマンドを使います。ネイティブ処理を実行し、前後のサンプルピークとRMSをチャンネルごとに返します。処理後の値にはWAV書き出しと同じPCM丸めとクリッピングが反映されます。出力ファイルは作りません。

```sh
python examples/c-api/portable_dsp_gain_plan_wav.py --preview SHARED_LIBRARY input.wav --gain-plan gain.json
```

時間ごとの変化を見るには、`--frames-per-window 2400` を追加するか、MCPで `framesPerWindow` に `2400` を指定します。48 kHzでは50 msごとの測定になります。`windows` には測定開始フレームから連続する区間が最大256件入り、端数があれば最後の区間だけ短くなります。ファイル全体の値も同じ結果に入ります。

WAVの一部だけを測るには、`--start-frame 48000 --frame-count 24000` を渡すか、MCPに `startFrame: 48000` と `frameCount: 24000` を指定します。元の時間軸で処理するので、開始位置より前のランプも続きから反映されます。各区間の位置は入力WAVの絶対フレームです。フレーム数を省略すると末尾まで測定します。

選んだ音声を書き出すには、レンダーのコマンドや `portable_dsp_wav_gain_plan` に同じ範囲を指定します。結果の `sourceFrames` は入力全体、`outputFrames` は書き出した区間のフレーム数です。`rejectClipping` は出力WAVに入るフレームに適用します。

プレビューで `--include-input-identities` を追加するか、MCPの `includeInputIdentities` を指定すると、`inputIdentities` が返ります。このオブジェクトを保存し、レンダーに `--expected-input-identities` または `expectedInputIdentities` で渡します。処理前にWAVと計画のSHA-256、実際の開始フレームとフレーム数を照合し、出力確定前にも入力ファイルを確認します。

`--include-clipping` を追加するか、MCPで `includeClipping` を `true` にすると、出力のクリップ数 `clippedSamples` をチャンネル別に返します。ファイル全体と指定した各区間で確認できます。丸めた値が符号付きPCMの範囲外にあり、書き出し時に上下限へ収められたサンプルだけを数えます。

書き出し時にクリップを拒否するには、CLIのレンダーに `--reject-clipping` を追加するか、MCPの `portable_dsp_wav_gain_plan` で `rejectClipping` を `true` にします。上下限に収める必要のあるサンプルがあれば、出力を確定する前に処理を中止します。MCPは `clipping_detected` を返します。

単体ツールはWAVの長さとPCM16・PCM24のビット深度を維持します。計画に `sampleRateHz`、`channels`、`frames` がある場合は入力と一致する必要があります。イベントや最後のランプが入力範囲を超える場合、WAVは生成されません。スコア由来の参照情報はDSP設定と一緒に計画に含められます。

<a id="listen-to-and-measure-a-gain-plan"></a>

#### ゲイン変更を聴き比べ、フレームごとの効果を確認する

1秒のステレオコードにゲインを適用します。初期値0.25からフレーム7200で0.75に切り替え、フレーム19200からランプを開始して、33599で0.125に達します。フレーム34200では0.5に切り替えます。両WAVとも48 kHzで48,000フレームです。棒はピーク、横線は2,400フレームごとのRMSの実測値です。

[処理前の音を聴く](../../../../../sdk/portable-dsp/examples/c-api/gain-before.wav) · [処理後の音を聴く](../../../../../sdk/portable-dsp/examples/c-api/gain-after.wav) · [ゲイン計画を開く](../../../../../sdk/portable-dsp/examples/c-api/gain_preview_plan.json)

![ゲイン計画の処理前後のピークとRMS実測図](../../../../../sdk/portable-dsp/examples/c-api/gain-plan-preview.svg)

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY examples/c-api/sine_chord_program.json gain-before.wav --voice-pool 3 4096
python examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY gain-before.wav gain-after.wav --gain-plan examples/c-api/gain_preview_plan.json
python examples/c-api/preview_gain_plan.py SHARED_LIBRARY WAV_INSPECTOR gain-before.wav examples/c-api/gain_preview_plan.json gain-levels.svg --window-frames 2400
```

<a id="apply-a-low-pass-to-a-pcm16-wav"></a>
<a id="apply-a-low-pass-to-a-pcm16-or-pcm24-wav"></a>
#### PCM16やPCM24のWAVにローパスをかける

ローパスとハイパスはモノラルとステレオのPCM16、および3バイト格納のPCM24に対応します。指定がなければ全フレームを書き出します。

```python
import struct
import wave

with open("filter-input.wav", "xb") as file, wave.open(file, "wb") as audio:
    audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    audio.writeframes(struct.pack("=6h", 32767, 0, 0, 0, -32768, 0))
```

```sh
python examples/c-api/portable_dsp_low_pass_wav.py ./c-abi-install/lib/libportable_dsp_c.so filter-input.wav filtered.wav --cutoff-hz 12000 --block-frames 2
```

```text
Frame              0           1          2
Left input         32767           0     -32768
Left output        23987        6427     -22266
Right output           0           0          0
```

出力値は入力と同じビット深度で最も近い整数に丸め、中間値は0から遠い側へ丸めます。PCM24の結果には `sampleBits: 24` が入ります。未使用の出力先を指定してください。

固定カットオフで指定範囲を出力するには、ローパスまたはハイパスに `--start-frame` と `--frame-count` を指定します。Pythonでは `start_frame` と `frame_count`、ローカルMCPでは `startFrame` と `frameCount` を使います。指定範囲より前の音声も処理するため、全体処理から切り出した結果と一致します。範囲外の指定では出力を作成しません。Windowsでは3バイト格納と32ビット容器の両方のPCM24を確認しました。

<a id="measure-a-fixed-filter-before-export"></a>
##### 固定フィルターを出力前に測定

出力する予定の入力、カットオフ、フレーム範囲を指定し、出力先の代わりに `--preview` を使います。測定窓は入力のフレーム位置を示します。`--include-clipping` は出力時にクリップするサンプル数をチャンネルごとに報告します。

```sh
python examples/c-api/portable_dsp_high_pass_wav.py ./c-abi-install/lib/libportable_dsp_c.so vocals.wav --cutoff-hz 80 --preview --start-frame 48000 --frame-count 48000 --frames-per-window 12000 --include-clipping
```

`--describe-fixed-preview` でJSON契約を確認できます。Pythonでは `preview_low_pass_wav` と `preview_high_pass_wav`、ローカルMCPでは `portable_dsp_wav_preview_low_pass` と `portable_dsp_wav_preview_high_pass` を使います。入力PCMと、フィルター処理後に量子化したPCMのピークとRMSをチャンネルごとに返します。ローパスのカットオフが途中で変わる場合は `--cutoff-plan` と `--preview` を併用し、`--describe-preview` で契約を確認します。

クリップする出力を拒否するには、書き出し時に `--reject-clipping` を指定します。Pythonでは `reject_clipping=True`、ローカルMCPでは `rejectClipping: true` を使います。ローパスのカットオフ計画を含むローパスとハイパスに対応します。書き出す区間のサンプルを検査し、区間外のサンプルもフィルターの状態には反映されます。既定では、サンプルをPCMの範囲に収めて書き出します。

書き出し時に `--include-clipping` を指定すると、JSONの結果に `clippedSamples` が追加されます。Pythonでは `include_clipping=True`、ローカルMCPでは `includeClipping: true` を使います。各値は、丸めた後にPCMの範囲に収めたサンプルのチャンネル別件数です。拒否オプションも有効にした場合、書き出しが成功すれば全チャンネルが0になります。

`--include-input-identities` を付けてプレビューすると、WAVのファイル名とSHA-256、フィルター種別、カットオフ、確定したフレーム範囲が返ります。返された `inputIdentities` をJSONファイルに保存し、書き出し時に `--expected-input-identities` で指定します。Pythonでは `include_input_identities` と `expected_input_identities`、ローカルMCPでは `includeInputIdentities` と `expectedInputIdentities` を使います。条件が一致しない場合や処理中にWAVが変わった場合は、出力を作成しません。照合するのは入力と処理設定で、ネイティブライブラリのビルドは照合対象外です。

別のプロセスで確認するには、`inputIdentities` を含むプレビュー結果のJSON全体を保存します。`verify_fixed_filter_preview.py` は入力・出力WAVから、指定区間と各窓のピークとRMSを再計算します。`--replay-library` を指定すると、そのPortable DSPのCライブラリで再レンダーし、出力WAVの全バイトを照合します。極性を反転した場合など、ピークとRMSが同じ音声同士を区別するときに使えます。

```sh
python examples/c-api/verify_fixed_filter_preview.py vocals.wav filtered.wav preview.json
```

PythonからC ABIを使うWAV処理例では、宣言された音声データ長がフレーム途中で終わる入力を拒否します。たとえばステレオPCM16では1フレームに4バイト必要なため、6バイトを宣言するデータチャンクは処理前に拒否されます。入力ファイルを保持し、出力ファイルは作成しません。ヘッダーの毎秒バイト数と1フレームのバイト数も照合します。拡張形式のPCM16と3バイト格納PCM24は格納幅と有効ビット数が一致する必要があります。24-in-32は32ビットの格納幅に24有効ビットを認めます。

<a id="discover-and-apply-the-wav-low-pass-over-mcp"></a>
#### MCPでWAVローパスを発見して使う

`--describe` で、WAVを開かずにリクエストと出力のスキーマを確認できます。`cutoffHz` は必須で、入力サンプルレートの半分未満です。

```sh
python examples/c-api/portable_dsp_low_pass_wav.py --describe
```

ディレイの例と同じローカルMCPサーバーを使います。指定したライブラリにCのローパス関数がある場合は portable_dsp_wav_low_pass が一覧に出ます。ディレイ対応のライブラリでは portable_dsp_wav_delay を使えます。

```json
{"name":"portable_dsp_wav_low_pass","arguments":{"source":"filter-input.wav","destination":"filtered.wav","cutoffHz":12000,"blockFrames":2}}
```

例の入力WAVをサーバーの音声フォルダーに置きます。結果には出力ファイル名とフレーム数が含まれます。

<a id="measure-peak-and-rms-changes-after-a-low-pass"></a>
#### ローパス前後のピークとRMSの変化を測る

2つのセッションを使うMCPクライアントに --cutoff-hz を指定すると、ローパスを処理して両ファイルの同じ範囲を比較します。生成WAVの名前を既存のピーク・RMSツールに渡し、指定した幅で区間を検査します。

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio filter-input.wav measured-filter.wav --cutoff-hz 12000 --frames-per-window 2
```

この例は、出力ファイルの情報と比較結果を返します。下は左チャンネルの測定値を小数点以下6桁に丸めたものです。右チャンネルは全区間で無音です。

```text
File frames    Peak before    Peak after    RMS before    RMS after
0–1            0.999969       0.732025      0.707085      0.535878
2              1.000000       0.679504      1.000000      0.679504
```

<a id="apply-a-normalized-biquad-to-a-float32-stream"></a>
## 正規化係数でFloat32ストリームに2次フィルターをかける

正規化された5つの係数から2次フィルターを使う場合は Biquad を使います。a0 を1とし、b0、b1、b2、a1、a2 をこの順で渡します。2つのフィードバック項を引き、各チャンネルの履歴はゼロから始まります。

分母の極は単位円の内側にある必要があります。たとえば a1 = 1、a2 = 1e-16 は有効です。a1 = 1、a2 = 0 の場合は −1 に極があるため、準備に失敗します。

```cpp
#include <portable_dsp/biquad.hpp>

int main() {
    portable_dsp::Biquad filter;
    if (!filter.prepare({48000, 4, 1}, {0.25, 0.5, 0.25, -0.5, 0.25})) {
        return 1;
    }
    float first[]{1, 0};
    float next[]{0, 0, 0, 0};
    return filter.process(first, 2) && filter.process(next, 4) ? 0 : 1;
}
```

```text
Frame            0       1       2       3         4          5
Input            1       0       0       0         0          0
Output           0.25    0.625   0.5     0.09375  -0.078125  -0.0625
```

準備時にすべての係数が有限で、分母が安定であることを確認します。音声コールバックの外で履歴と作業用バッファーを確保します。漸化式はbinary64で履歴を保持し、1ブロック全体を検査してからFloat32のサンプルを書き込みます。入力が有限値でない場合や結果がFloat32の有限範囲を超える場合は、サンプルと保存した履歴を変えずにブロックを拒否します。

同じインスタンスがインターリーブとチャンネル別の音声バッファーに対応します。連続ブロックに同じインスタンスを使い、履歴をゼロに戻す場合は音声コールバックの外で reset を呼び出します。

<a name="standalone-fir"></a>

<a id="apply-a-fixed-impulse-response-in-a-c-application"></a>
## C++アプリで固定のインパルス応答を適用する

Firを使うと、測定または設計したインパルス応答をFloat32音声に適用できます。有限な係数を遅れの小さい順に渡します。準備時に係数をコピーし、チャンネル別の履歴と処理用バッファーを確保します。処理では係数を共用し、履歴はチャンネル別に保持します。

![単位インパルスに対し、連続したフレームに0.5、0.25、−0.125が出力されます。](../../../../images/workshop/ja/inline-fir-impulse.svg)

```cpp
#include <portable_dsp/fir.hpp>
#include <array>

int main() {
    const std::array<double, 3> kernel{0.5, 0.25, -0.125};
    std::array<float, 3> impulse{1, 0, 0};
    portable_dsp::Fir fir;
    if (!fir.prepare({48000, impulse.size(), 1}, kernel.data(), kernel.size()) ||
        !fir.process(impulse.data(), impulse.size())) {
        return 1;
    }
    return impulse == std::array<float, 3>{0.5f, 0.25f, -0.125f} ? 0 : 1;
}
```

最後の入力の後も応答を得るには、アプリが無音のフレームを続けて渡します。同じストリームにインターリーブ形式とプレーナー形式の両方を渡せます。処理に失敗したブロックはサンプルと履歴を保ちます。積和はタップの昇順でbinary64演算を行います。処理時間は係数数とチャンネル数に応じて増えます。

[インストール済みライブラリを使う例](../../../../../sdk/portable-dsp/examples/standalone/main.cpp)

<a name="stereo-compression"></a>

<a id="compress-stereo-audio-in-a-standalone-c-application"></a>
## C++の単体アプリでステレオをコンプレッサーに通す

PortableDSP::portable_dspにリンクし、portable_dsp/compressor.hppをインクルードします。単体ステレオ例ではFloat32の2フレームを渡し、オーディオ入力そのものを検出に使って左右に同じゲインを適用します。しきい値0 dBFS、レシオ2:1では、入力(4, −2)が(2, −1)になります。

![ステレオ入力の大きい方の振幅で左右共通のゲインを決めます。](../../../../../sdk/portable-dsp/examples/standalone/linked-compressor.svg)

CompressorSettingsではthreshold_dbとmakeup_dbが−120〜24 dB、ratioが1〜1000、knee_dbが0〜48 dB、attack_framesとrelease_framesが0〜16777216です。時間の単位はprepareに渡したサンプルレートでのフレームです。0フレームでは検出値を即時更新します。

prepareはオーディオコールバックの外で実行します。処理はインターリーブまたはチャンネル別のFloat32バッファに対応し、メモリを確保しません。検出レベルは呼び出し間で引き継ぎます。resetで検出レベルをクリアします。処理に失敗すると、そのブロックの出力と検出レベルが維持されます。C++の例では固定設定と入力検出を使います。

インストール済みライブラリを使うサンプルのビルドでportable_dsp_stereo_compressorターゲットを実行します。 [実行例のソース](../../../../../sdk/portable-dsp/examples/standalone/compress_stereo.cpp) · [公開ヘッダー](../../../../../sdk/portable-dsp/include/portable_dsp/compressor.hpp)

<a id="standalone-sidechain"></a>

<a id="duck-program-audio-from-a-separate-sidechain"></a>
### 別の信号を使って音量を下げる

声やキックを検出に使って、音楽の音量を下げられます。検出信号はミックスせず、処理対象と同じサンプルレートのモノまたはステレオFloat32を渡します。各フレームで検出信号の絶対値が最大のサンプルを使い、全チャンネルに同じゲインを適用します。

```mermaid
flowchart LR
    Program["音楽"] --> Apply["音楽にゲインを適用"]
    Key["声やキック"] --> Detector["ピーク検出とゲイン計算"] --> Apply
    Apply --> Out["音量を下げた音楽"]
```

```cpp
bool process_sidechain(float* interleaved, std::size_t frames,
                       const float* detector, std::size_t detector_channels) noexcept;
```

処理対象のチャンネル数と最大ブロック長でコンプレッサーを準備します。処理対象と検出信号のバッファーは分離し、同じフレーム数をそれぞれのチャンネル数でインターリーブします。検出信号は読み取り専用です。ブロック境界をまたいだり内部検出に切り替えたりしても、アタック・リリースの状態を引き継ぎます。不正なブロックでは処理対象と状態を保持します。準備後の処理でメモリーの追加確保は発生しません。

インストール済みライブラリのサンプル `portable_dsp_sidechain` を実行できます。比率2:1、しきい値約−12.04 dBFSの例で、モノのパルスが鳴る1フレームだけステレオの (0.5, −0.25) が (0.25, −0.125) になります。このプレビューのサイドチェーンは単体C++から利用できます。 [C++](../../../../../sdk/portable-dsp/examples/standalone/duck_stereo.cpp) · [API](../../../../../sdk/portable-dsp/include/portable_dsp/compressor.hpp)

<a id="standalone-planar-sidechain"></a>

<a id="use-channel-separated-sidechain-buffers"></a>
#### チャンネル別バッファーでサイドチェーンを使う

ホストからチャンネルごとにバッファーを受け取る場合は、処理対象の入力・出力バッファーと、モノまたはステレオの検出バッファーを渡します。すべてのチャンネルでフレーム数を揃えます。

```cpp
bool process_sidechain_planar(const float* const* inputs, float* const* outputs,
                              std::size_t frames, std::size_t channels,
                              const float* const* detector, std::size_t detector_channels) noexcept;
```

出力先には、同じチャンネルの入力バッファーか独立したバッファーを指定できます。上書き処理時も、検出バッファーと出力先は重ならないようにします。読み取り専用の処理対象入力を検出に兼用する場合は、独立した出力先を指定します。インターリーブとチャンネル別の処理を連続して呼んでも、同じコンプレッサーが検出状態を引き継ぎます。

インストール済みの例を `portable_dsp_sidechain --planar` で実行します。左は独立した出力先、右は入力バッファーへの上書きを使い、インターリーブの例と同じように音量を下げます。

<a name="standalone-hard-clip"></a>

<a id="hard-clip-a-wet-signal"></a>
### ウェット信号をハードクリップする

`process_hard_clip` は入力を `drive` 倍したウェット信号を±`ceiling` に収め、`mix` の比率で原音と混ぜます。`drive` は0〜64、`ceiling` は0より大きく16以下、`mix` は0〜1です。原音を混ぜる場合、合成後の値はウェット信号の上限を超えることがあります。インストールしたC++の例では、drive 2、ceiling 0.5、mix 0.5で、入力±1が±0.75、±0.25が±0.375になります。インターリーブとチャンネル別のAPIは、非有限値が1つでもあればブロック全体を書き換えずに拒否します。 [C++ API](../../../../../sdk/portable-dsp/include/portable_dsp/hard_clip.hpp) · [C++ example](../../../../../sdk/portable-dsp/examples/standalone/clip_stereo.cpp)

Cからは `portable_dsp_c_process_hard_clip` にFloat32のサンプル数、drive、ceiling、mixを渡します。不正な設定や非有限値を含むと `PORTABLE_DSP_C_INVALID_ARGUMENT` を返し、バッファーを保持します。ABI 1への追加で、新しくリンクする場合はこの宣言を含む共有ライブラリを使います。 [C](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

Pythonでは、書き込み可能で連続したFloat32バッファーを `HardClip(library_path).apply(samples, drive=2, ceiling=0.5, mix=0.5)` に渡します。新しいC関数を備える前のライブラリを使うと初期化で `RuntimeError` が発生します。実行例はC++と同じ3組のステレオサンプルを表示します。 [Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_hard_clip.py)

<a name="standalone-hard-clip-wav"></a>

WAVを処理するときは、モノラルまたはステレオのPCM16を読み、インストール済みCライブラリで処理し、同じ長さの新規WAVに書き出します。`--describe` で入力と結果のスキーマを確認できます。ウェットの上限を0.5、混合比を0.5とした試験では、フルスケールのステレオ入力がPCM16で±24,576になりました。 [WAV CLI](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_hard_clip_wav.py)

```sh
python examples/c-api/portable_dsp_hard_clip_wav.py --describe
python examples/c-api/portable_dsp_hard_clip_wav.py /path/to/libportable_dsp_c.so input.wav clipped.wav --drive 2 --ceiling 0.5 --mix 0.5
```

ハードクリップとtanhのCLI・MCPは、モノラルまたはステレオのパック形式PCM24にも対応します。Python 3.12以降では、32ビットコンテナに24有効ビットを持ち、下位のパディングがゼロのWAVE_FORMAT_EXTENSIBLEも入力できます。どちらもフレーム数を保ち、パック形式のPCM24を出力します。結果には `sampleBits: 24` が入り、拡張形式の入力では `sourceContainerBits: 32` も返ります。

<a name="standalone-hard-clip-over-mcp"></a>

ローカルMCPでは、インストール済みライブラリにハードクリップ関数がある場合に `portable_dsp_wav_hard_clip` が表示されます。設定した音声ディレクトリ内のファイル名を使います。新規WAVの名前、入力と出力のフレーム数、適用したdrive・ceiling・mixが返ります。

```json
{"name":"portable_dsp_wav_hard_clip","arguments":{"source":"input.wav","destination":"clipped.wav","drive":2,"ceiling":0.5,"mix":0.5}}
```

<a name="compare-standalone-hard-clip"></a>

アプリから別プロセスのWAV検査ツールに結果を渡し、同じ位置のピークとRMSを比較できます。ステレオ試験の最初の2フレームでは、左のピークが1.0から0.75、RMSが約0.79057から0.63738になりました。全3フレームの入力では、2フレームの比較窓と最後の1フレームの窓が返ります。

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py LIBRARY examples/standalone/wav_gain_mcp.py \
  WAV_TOOL audio-directory input.wav clipped.wav --hard-clip 2 0.5 0.5 --frames-per-window 2
```

<a name="standalone-tanh-saturation"></a>

<a id="apply-tanh-saturation"></a>
### tanhでサチュレーションをかける

`process_tanh_saturation` は入力を `drive` 倍してから `ceiling * tanh(driven / ceiling)` でウェット信号を求め、`mix` の比率で原音と混ぜます。設定範囲はハードクリップと同じです。インストールしたC++の例では、drive 2、ceiling 0.5、mix 0.5で入力±0.25が約±0.3153985になりました。チャンネル別の処理も同じ式を使い、書き込み前に全サンプルを検証します。 [C++ API](../../../../../sdk/portable-dsp/include/portable_dsp/tanh_saturator.hpp) · [C++ example](../../../../../sdk/portable-dsp/examples/standalone/saturate_stereo.cpp)

CのFloat32バッファーでは `portable_dsp_c_process_tanh_saturation` を呼びます。drive、ceiling、mixの範囲と不正入力時の扱いはハードクリップと共通です。ABI 1の追加関数で、インストール先からCの実行例で確認できます。 [C](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

独立Pythonでは `TanhSaturator(library_path).apply(samples, drive=2, ceiling=0.5, mix=0.5)` を使います。Float32バッファーの条件は `HardClip` と共通です。tanhの追加前のABI 1ライブラリでは、`TanhSaturator` の初期化時に対応する関数がないことを通知します。 [Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_tanh_saturator.py)

<a name="standalone-tanh-saturation-wav"></a>

tanhのCLIは、同じ処理をモノラル・ステレオのPCM16 WAVに適用します。機械可読の説明では、必要なネイティブ機能を `tanh-saturation` と示します。drive 2、ceiling 0.5、mix 0.5では、PCM16の入力±8,192が±10,335になります。 [WAV CLI](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_tanh_wav.py)

```sh
python examples/c-api/portable_dsp_tanh_wav.py --describe
python examples/c-api/portable_dsp_tanh_wav.py /path/to/libportable_dsp_c.so input.wav saturated.wav --drive 2 --ceiling 0.5 --mix 0.5
```

<a name="standalone-tanh-saturation-over-mcp"></a>

ローカルMCPでは、インストール済みライブラリがtanh関数を提供する場合に `portable_dsp_wav_tanh_saturation` を表示します。新しいWAVの名前、適用した設定、入力・出力のフレーム数が返ります。

```json
{"name":"portable_dsp_wav_tanh_saturation","arguments":{"source":"input.wav","destination":"saturated.wav","drive":2,"ceiling":0.5,"mix":0.5}}
```

<a name="compare-standalone-tanh-saturation"></a>


独立WAV検査のコマンドで `--tanh-saturation 2 0.5 0.5 --frames-per-window 2` を選ぶと、tanh処理前後のピークとRMSを測れます。ハードクリップ試験と同じ3フレームのステレオ入力を使い、tanh処理後の最初の2フレームでは左ピークが約0.74985、左RMSが約0.63378でした。

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py LIBRARY examples/standalone/wav_gain_mcp.py \
  WAV_TOOL audio-directory input.wav saturated.wav --tanh-saturation 2 0.5 0.5 --frames-per-window 2
```

<a name="measured-saturation-curves"></a>

<a id="measured-transfer-curves"></a>
#### 実測した入出力カーブ

インストール済みのFloat32ライブラリに−1から＋1まで257点を入力しました。入力0.25でハードクリップは0.375、tanhは約0.3153985でした。灰色の破線は原音の入出力です。

![ハードクリップ、tanh、原音の入出力を比較した実測図](../../../../../sdk/portable-dsp/examples/c-api/figures/saturation-curves.svg)

```sh
python examples/c-api/measure_saturation_curves.py /path/to/libportable_dsp_c.so saturation-curves.svg
```

<a name="sample-peak-limiter"></a>

<a id="limit-sample-peaks-in-a-standalone-c-application"></a>
## 独立C++アプリでサンプルピークを制限する

`SamplePeakLimiter` はフレーム内で絶対値が最大のサンプルを検出し、全チャンネルに同じゲインをかけます。そのフレームから減衰し、入力ピークが下がると後続のフレームでゲインが1へ戻ります。上限は出力のFloat32サンプルに適用します。

`ceiling_db` は−120〜0 dBFS、`release_frames` は0〜16,777,216フレームです。リリースが0なら、次のフレームで上限が許すゲインにすぐ戻ります。`prepare` でチャンネル数と最大ブロック幅を決め、`reset` でゲインを1に戻します。交互配置とチャンネル別配置のどちらも処理中にメモリーを確保しません。拒否したブロックはバッファーとゲインを保持します。

インストール済みライブラリを使うビルドで `portable_dsp_stereo_limiter` を実行できます。上限0 dBFS、リリース2フレームの場合、(2, −4) は (0.5, −1) になります。続く (0.25, −0.5) はリリースの途中なので約 (0.136276, −0.272551) になります。 [実行例のソース](../../../../../sdk/portable-dsp/examples/standalone/limit_stereo.cpp) · [公開ヘッダー](../../../../../sdk/portable-dsp/include/portable_dsp/sample_peak_limiter.hpp)

<a name="standalone-limiter-lookahead"></a>

<a id="limit-sample-peaks-with-lookahead"></a>
### 先読みでサンプルピークを抑える

初期設定で `prepare_lookahead(spec, settings, lookahead_frames, max_history_bytes)` を呼びます。先読みは1〜16,777,216フレームで、保存するサンプルとピークのキューに使えるバイト数を指定します。出力するフレームから先読み区間の末尾までのピークを使って、全チャンネル共通のゲインを決めます。各ブロックの入出力フレーム数は同じで、ストリームの冒頭に `latency_frames()` フレーム分の無音が入ります。

入力が終わったら、容量とチャンネル数に合ったインターリーブバッファで `drain(interleaved, capacity_frames, written)` を呼び、書き込みが0フレームになるまで残りの音を取り出します。入力が1フレーム以上なら、取り出す合計は遅延と同じフレーム数です。冒頭の無音を除くと入力と同じ長さになります。次の入力を処理する前に `reset()` を呼びます。処理と排出ではメモリを確保しません。先読みAPIはC++で利用できます。

インストール済みライブラリを使った実行例で `portable_dsp_stereo_limiter --lookahead` を実行します。2フレーム先読みした場合のステレオ出力は次のとおりです。

```text
process  (0, 0)  (0, 0)  (0.125, 0.0625)
drain    (0.125, -0.0625)  (1, 0.5)
```

[実行例のソース](../../../../../sdk/portable-dsp/examples/standalone/limit_stereo.cpp)

<a name="chain-planar-effects-in-standalone-c"></a>

### 独立したC++アプリで左右別にエフェクトをつなぐ

インストール済みライブラリを使うC++の例では、ホストが所有する左右のFloat32バッファを `OnePoleLowPass` と `SamplePeakLimiter` に順に渡します。48 kHzで一度準備し、左右のバッファをその場で処理します。入力の末尾ではリミッターに残る処理済みサンプルを取り出し、先頭の遅延2フレームを除いて入力と同じ長さにそろえます。

```sh
ctest --test-dir example-build -C Release -R '^portable_dsp_planar_effect_chain$' -V
```

CTestでは1・2・3・5・8フレームに分割し、1ブロックのインターリーブ処理とFloat32サンプルを照合します。空の入力と1フレームの入力も確認します。7フレームの入力ではリニアピークが1.0になります。 [実行例のソース](../../../../../sdk/portable-dsp/examples/standalone/filter_and_limit_stereo.cpp)

<a name="inspect-c-preparation-parameters"></a>

### C++で準備パラメーターの範囲を取得する

処理の準備前に、コントロールに単位と入力範囲を表示するためのパラメーター記述を取得できます。各記述にはID、単位、型付きの上下限、境界値を含むかどうかが入ります。処理側も準備時に同じ境界を使います。

```cpp
const auto cutoff = portable_dsp::OnePoleLowPass::cutoff_parameter(48000.0);
const auto ceiling = portable_dsp::SamplePeakLimiter::ceiling_parameter();
const auto release = portable_dsp::SamplePeakLimiter::release_parameter();
const auto lookahead = portable_dsp::SamplePeakLimiter::lookahead_parameter();
const bool supported_cutoff = cutoff && cutoff->contains(12000.0);
```

サンプルレートの半分が正の有限値にならない場合、カットオフの問い合わせは `std::nullopt` を返します。48 kHzの場合、カットオフは0 Hzより大きく24 kHz未満です。リミッターの上限は−120〜0 dBFS、リリースは0〜16,777,216フレーム、先読みは1〜16,777,216フレームです。リミッターの各範囲は両端を含みます。`prepare`・`prepare_lookahead` は、ストリーム構成や先読み履歴用のメモリ上限も確認します。 [パラメーター記述のヘッダー](../../../../../sdk/portable-dsp/include/portable_dsp/parameter_descriptor.hpp)

独立サンプルでは、音声処理を始める前にC++ホストの入力範囲を表示できます。44.1 kHzの場合、カットオフは0 Hzより大きく22,050 Hz未満です。丸括弧は境界値を含まない範囲、角括弧は両端を含む範囲です。サンプルレートを変えるとカットオフの範囲も変わります。

```text
portable_dsp_planar_effect_chain --parameters 44100
cutoffHz (0, 22050) Hz
ceilingDb [-120, 0] dBFS
releaseFrames [0, 16777216] frames
lookaheadFrames [1, 16777216] frames
```

ホストは `SamplePeakLimiter::max_lookahead_frames(spec, max_history_bytes)` で、選択中のストリームと履歴用メモリ上限に合わせて先読みの入力範囲を絞れます。戻り値は設定可能な最大フレーム数です。ストリーム構成やメモリ上限のため先読みを有効にできない場合は0を返します。問い合わせ時のメモリ確保は不要です。`prepare_lookahead` は同じ上限で検証し、設定を確定する準備処理で履歴領域を確保します。

```cpp
const portable_dsp::ProcessSpec spec{48000, 64, 2};
const auto maximum = portable_dsp::SamplePeakLimiter::max_lookahead_frames(spec, 1024);
```

<a name="standalone-sine-voice"></a>

<a id="render-a-standalone-sine-instrument-voice"></a>
### 独立したサイン波音源でノートを鳴らす

`SineVoice` はノートイベントを受け取り、インターリーブFloat32の音声を書き出します。`prepare` にサンプルレート、最大ブロック長、チャンネル数、アタックとリリースのフレーム数を渡します。ノートオンにはブロック内の位置、ノートID、周波数（Hz）、リニアゲインを指定します。同じIDのノートオフでリリースし、そのイベントの周波数とゲインは0です。

同じフレームのイベントは記載順に処理します。発音中に次のノートが来ると、位相とゲインを引き継いで周波数を切り替えます。ゲインが0まで下がった後の発音は位相0から始めます。音声処理中のメモリ確保はありません。不正なイベントがある場合はブロック全体を拒否します。`reset` で発音を止め、状態を初期化します。

インストール済みライブラリの例では、48 kHzで12 kHzの波を8フレーム生成します。アタック・リリースは各4フレームです。1サンプルずつ確認するための例で、左右に同じ値を出します。

```text
portable_dsp_sine_voice
[0, 0.5, 0, -1, 0, 0.5, 0, 0]
```

[音源の実行例](../../../../../sdk/portable-dsp/examples/standalone/play_sine_voice.cpp)

<a name="standalone-sine-note-gain"></a>

<a id="change-a-held-notes-gain-at-a-sample-frame"></a>
### 発音中のノートのゲインを変える

`SineVoiceEventKind::note_gain` に発音中のノートID、周波数0、0〜1のゲインを渡します。指定フレームで音量が切り替わり、立ち上がりは終了します。オシレーターの位相は連続し、リリースは変更後の音量から始まります。`portable_dsp_sine_voice --note-gain` の例ではフレーム1で0.25、フレーム5で0.125になります。 [C++](../../../../../sdk/portable-dsp/examples/standalone/play_sine_voice.cpp)

```cpp
{1, portable_dsp::SineVoiceEventKind::note_gain, 1, 0, 0.25f}
```


<a name="standalone-sine-note-frequency"></a>

<a id="retune-a-held-note"></a>
### 発音中のノートの周波数を変える

`SineVoiceEventKind::note_frequency` にノートID、0より大きくナイキスト周波数未満の周波数、`linear_gain` に0を渡します。指定フレームから新しい周波数で進み、オシレーターの位相と音量エンベロープは連続します。プールでは発音中の該当ボイスだけに反映します。

```cpp
{1, portable_dsp::SineVoiceEventKind::note_frequency, 1, 6000, 0}
```

`portable_dsp_sine_voice --note-frequency` の48 kHzの例はフレーム1で12000 Hzから6000 Hzに切り替えます。フレーム1・2・5の左右出力はそれぞれ0.500・0.530・−0.500です。 [C++](../../../../../sdk/portable-dsp/examples/standalone/play_sine_voice.cpp)

<a name="standalone-sine-planar"></a>

<a id="render-an-instrument-to-separate-channels"></a>
#### 音源をチャンネル別バッファーに出力する

`process_planar(outputs, frames, channels, events, event_count)` は各チャンネルのFloat32バッファーに直接書き込みます。各バッファーに `frames` 個のサンプル領域を用意し、領域は重ねません。インターリーブの `process` と途中で切り替えても位相、ノート、包絡を引き継ぎます。実行例 `portable_dsp_sine_voice --planar` はインターリーブと同じ8フレームを表示します。

<a id="apply-gain-to-a-wav-file"></a>
<a name="mix-a-voice-with-delay"></a>

<a id="mix-the-direct-sound-with-a-delayed-send"></a>
#### 音源とディレイの戻りをミックスする

ホストが `SineVoice` のステレオ出力を2経路に分けます。直接音のゲインは0.5。もう片方は `Delay` で2フレーム遅らせてゲインを0.25にし、ホストが両経路を足し合わせます。8フレームをまとめて処理しても、3・3・2フレームに分けても、全サンプルが一致します。フレーム7ではディレイの戻りが左右に0.125ずつ残ります。

```mermaid
flowchart LR
    Voice[SineVoice] --> Dry["× 0.5"]
    Voice --> Delay["2-frame delay"] --> Wet["× 0.25"]
    Dry --> Mix["Stereo sum"]
    Wet --> Mix
```

`./example-build/portable_dsp_voice_delay` [独立C++の実行例](../../../../../sdk/portable-dsp/examples/standalone/mix_voice_delay.cpp)

<a name="mix-three-instrument-voices"></a>

<a id="mix-three-voices-and-release-each-note-separately"></a>
#### 3音を同時に鳴らし、音ごとにリリースする

C・E・Gそれぞれに `SineVoice` とノートIDを割り当てます。ホストは各ノートオフを対応する音源だけに送り、3つのステレオ出力を足し合わせます。Eが先に消えてもCとGは鳴り続けます。128フレームを一括で処理した結果と17フレームずつ処理した結果は完全に一致し、各音の正弦波とエンベロープから計算した振幅とも照合しました。

同じイベント列を `SineVoicePool` にも渡し、128フレームを一括で処理した場合と、8フレームおよび17フレームずつ処理した場合を比較します。ホストは各イベントの位置からブロックの開始位置を引きます。ブロックの終了位置と同じフレームのイベントは、次のブロックのオフセット0で処理します。3つの処理結果はいずれも、各ボイスを個別に合成した結果とサンプル単位で一致します。

![128フレーム上で独立して発音とリリースを行う3つの音](../../../../../sdk/portable-dsp/examples/standalone/three-voice-timeline.svg)

`./example-build/portable_dsp_chord` [独立C++の実行例](../../../../../sdk/portable-dsp/examples/standalone/play_chord.cpp)

和音を聴くには、未使用の出力先を指定して `./example-build/portable_dsp_chord --output chord.wav` を実行します。C・E・Gを48 kHzステレオのPCM16 WAVに書き出し、末尾に短い無音を残します。既存ファイルは保持します。

出力パスの後に `--sample-bits 24` を指定すると、1サンプルを3バイトに格納するPCM24で書き出します。両形式でノートイベント、エンベロープ、49,152ステレオフレームは共通です。`--sample-bits 16` は既定の出力と一致します。

両方のビット深度をインストール済みのC ABIと比較するには、ビルドした和音サンプル、Pythonレンダラー、共有ライブラリを `test_chord_wav.py` に渡します。C ABIは257フレームずつ処理し、全ステレオフレームの差が量子化の1段階以内であることを確認します。

```sh
python examples/standalone/test_chord_wav.py "$chord" --c-abi examples/c-api/portable_dsp_sine_voice_wav.py "$library"
```

ノート単位の演奏表現を聴くには `portable_dsp_chord --expression --output expression.wav --sample-bits 24` を実行します。C4とG4が鳴り続ける間に、E4だけがフレーム8,192でリニアゲイン0.25から0.125に下がり、フレーム8,224でF4に上がります。位相とエンベロープはそのまま続きます。2つのイベントがブロック境界に来る位置はC++とC ABIで異なります。

<a name="sine-voice-pool"></a>

<a id="allocate-voices-by-note-id"></a>
#### ノートIDに応じて空きボイスを割り当てる

`SineVoicePool` は、同時発音数、ブロックあたりのイベント数、メモリの上限を指定して準備します。新しいIDを最初の空きボイスに割り当て、同じIDなら同じボイスを再発音します。ノートオフを受けたボイスはリリース終了まで使用中です。既定では、空きがない状態で新しい発音を要求した場合はブロック全体を拒否し、出力と各ボイスの状態を保持します。インターリーブとチャンネル別の出力は同じ状態を共有します。

ライブ再生で既存の音を続けたい場合は `SineVoiceLimitBehavior::drop_note_on` を指定できます。空きがない時点の新規ノートオンだけを省き、処理したブロックで省いた件数を `dropped_note_ons()` で取得できます。C ABIではブロック全体を拒否します。

`SineVoiceEventKind::note_choke` を使うと、発音中やリリース中のノートを指定したフレームで即座に止められます。ノートIDを指定し、周波数とゲインは0にします。プールでは同じフレームの後続イベントで空いたボイスを再利用できます。このイベントは独立C++ APIで使えます。

```cpp
portable_dsp::SineVoicePool pool;
if (!pool.prepare({48000, 128, 2}, {{8, 16}, 3, 6, 4096})) return 1;
```

[C++ API](../../../../../sdk/portable-dsp/include/portable_dsp/sine_voice_pool.hpp)

## WAVファイルにゲインを適用する

単体サンプルをビルドすると、 `portable_dsp_wav_gain`が生成されます。入力WAV、未使用の出力先、線形ゲインを指定します。ゲイン `0.5` でサンプルの振幅は半分になります。

```sh
./example-build/portable_dsp_wav_gain input.wav output.wav 0.5
```

モノラル・ステレオのRIFF WAVEに対応します。PCM16と1サンプル3バイトのPCM24で、ビット深度、サンプルレート、チャンネル数を維持します。PCM24の結果には `sampleBits: 24` が入ります。処理した音声と標準のPCMヘッダーを新しいWAVに書き出します。マーカーやメタデータなどの補助チャンクは省略します。既存の出力先は上書きできません。

独立WAVツールの各操作は、従来のPCMに加え、`WAVE_FORMAT_EXTENSIBLE` の整数PCMを受け付けます。有効ビット数と格納幅がともに16または24ビットで、チャンネル配置が中央モノラル（`0x4`）か前方左右ステレオ（`0x3`）の入力が対象です。出力は従来のPCMヘッダーで書き出します。ほかのチャンネル配置では `unsupported_wave` を返します。 [MicrosoftのWAVEFORMATEXTENSIBLE仕様](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/ksmedia/ns-ksmedia-waveformatextensible)

WAVE_FORMAT_EXTENSIBLEで有効24ビット・格納32ビットの場合、`--inspect` は有効サンプルを計測し、`--extract` は選択したフレームを3バイト格納のPCM24に書き出します。ゲインのCLIとMCPの `portable_dsp_wav_gain` には、このWAVを直接渡せます。出力はサンプルレート、チャンネル数、フレーム数を保った3バイト格納のPCM24です。各操作は `sampleBits: 24` と `sourceContainerBits: 32` を返します。読み取るサンプルの下位1バイトはゼロである必要があります。

単体WAVツールは、各操作が対応するチャンネル構成でこの24有効ビット入力を受け付けます。PCM24の出力は3バイト格納です。MCPでは `_meta["io.github.yoh-nak/portable-dsp-audio"].input.inputOnlyEncodings` で入力専用の形式を、`output` で書き出し形式を確認できます。WAVだけで処理をつなぐには、CLIで `--trim input.wav trimmed.wav 0` を実行し、出力をMCPサーバーの音声ディレクトリに置きます。`portable_dsp_wav_remove_dc_offset`、`portable_dsp_wav_gain`、`portable_dsp_wav_inspect` の順に呼び出し、前の処理が返した `artifact.name` を次の `source` に指定します。

成功すると標準出力にJSONオブジェクトを1個出力します。この例では48 kHzのステレオ1フレームが (8192, -4096) から (4096, -2048) に変わります。

```json
{"operation":"gain","resultVersion":1,"linearGain":0.5,"sampleRateHz":48000,"channels":2,"frames":1,"clippedSamples":0}
```

`linearGain` には有限かつ非負のfloat32値を指定します。float32で乗算した後に最も近い整数へ丸め、中間値はゼロから遠い側へ丸めます。丸めた値が入力ビット深度の範囲を超える場合は端の値に制限し、`clippedSamples` に数えます。PCM24の上下限は −8,388,608 と +8,388,607 です。たとえば (−4,194,304, +4,194,304) を2倍すると (−8,388,608, +8,388,607) になり、クリップ数は1です。エラーは標準エラー出力に表示し、終了コードは非ゼロになります。Python 3がある環境では、CTestが別のWAV実装で出力バイトとJSONを照合します。

ファイルを渡す前に、次のコマンドで処理内容を確認できます。JSONには定義自体の版、結果の版、対応音声形式とチャンネル数、ゲインの単位・数値表現・範囲が含まれます。

```sh
./example-build/portable_dsp_wav_gain --describe
```

<a id="call-the-wav-tool-from-python"></a>
### PythonからWAVツールを呼び出す

サンプルクライアントはPythonの標準ライブラリを使い、実行ファイルを別プロセスとして起動して機能を確認します。機能の照会と音声処理には同じ実行ファイルのパスを指定します。

```sh
python examples/standalone/wav_gain_client.py ./example-build/portable_dsp_wav_gain describe
python examples/standalone/wav_gain_client.py ./example-build/portable_dsp_wav_gain render input.wav output.wav 0.5
```

ネイティブコマンドでは位置引数の前にエラー出力のオプションを指定できます。有効にすると、失敗時に標準エラー出力へJSONを1個書き、標準出力は空になります。機能定義でエラー形式のバージョンを確認できます。オプションを省略した直接呼び出しでは、人が読めるメッセージを表示します。Pythonクライアントは処理時にJSONを受け取り、バージョンとコードをそのまま返します。

```sh
./example-build/portable_dsp_wav_gain --json-errors input.wav output.wav 0.5
```

| エラーコード | 意味 |
| --- | --- |
| `usage`, `invalid_gain` | 必須の引数が不足しているか、ゲイン値が無効です。 |
| `input_open`, `invalid_wave`, `unsupported_wave` | 入力を開けない、入力が壊れている、または音声の符号化方式やチャンネル数が未対応です。 |
| `output_open`, `output_write` | 新しいファイルを作成できないか、書き込みに失敗しました。 |
| `processing_failed`, `internal_error` | 音声処理に失敗したか、実行ファイルで予期しないエラーが発生しました。 |
| `backend_unavailable`, `backend_failed`, `incompatible_descriptor`, `invalid_backend_response` | Pythonクライアントが実行ファイルを起動できない、構造化されていない失敗を受け取った、または機能定義や実行結果を利用できない状態です。 |

<a id="use-the-local-json-tool"></a>
### ローカルJSONツールを使う

WAVツールの実行ファイルと、既存の音声フォルダーを指定してアダプターを起動します。標準入力からUTF-8のJSONを1件受け取り、標準出力にJSONを1件返します。音声フォルダーは起動時に選び、リクエストにはその中のWAVのファイル名を指定します。

```sh
python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain ./audio < request.json
```

```powershell
Get-Content -Raw request.json | python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain.exe ./audio
```

コマンドラインで `compare` に2つのWAVのファイル名を渡すと、同じ位置の区間どうしを比較できます。測定範囲を指定する場合は `--start-frame` と `--frame-count` を組み合わせます。`--include-rms` は範囲全体のRMS、`--include-window-rms` は区間ごとのRMSを追加します。結果はJSONの `compare` リクエストと同じです。対応する機能は、同じコマンド位置に `describe-comparison` を指定して確認できます。

```sh
python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain ./audio compare before.wav after.wav --frames-per-window 1024 --include-rms
```

長い区間では `compare` がツールの窓数上限に合わせて計測を分割し、元のフレーム位置と末尾の短い窓を保った1つの結果を返します。範囲全体のRMSは、指定範囲を通しで測定した値です。標準入力から送るJSONリクエストには、ツールが示す1リクエストあたりの窓数上限が適用されます。

分割比較では、範囲全体の計測後と各分割区間の計測後に、両方の入力のファイル識別子、サイズ、時刻情報を照合します。変更を検出すると、測定結果の代わりに `input_changed` を返します。

`--summary-only` を使うと、測定範囲全体のチャンネル別ピーク・RMSとそれぞれの差を取得できます。JSONの `comparePeaksSummary` には窓ごとの一覧がありません。フレーム範囲を省略するとファイル全体を比較します。

```sh
python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain ./audio compare before.wav after.wav --summary-only
```

ローカルJSONクライアントでは `describe_comparison_summary` で対応項目を確認し、`compare_summary` で実行します。ローカルMCPでは `portable_dsp_wav_compare_summary` を検索して呼び出します。いずれも `before` と `after` にファイル名を渡し、必要に応じて `startFrame` と `frameCount` を組み合わせます。

```json
{"method":"compare_summary","arguments":{"before":"before.wav","after":"after.wav"}}
```

次のリクエストでツール名、入力スキーマ、対応音声形式、結果とエラーの形式の版を確認できます。

```json
{"method":"describe"}
```

次のリクエストで既存のWAVを読み、同じフォルダーに新しいWAVを作ります。

```json
{"method":"render","arguments":{"source":"input.wav","destination":"output.wav","linearGain":0.5}}
```

成功時の応答には出力ファイル名、メディアタイプ、処理結果が入ります。失敗時はエラー形式の版とコードを返し、終了コードは1です。絶対パス、親フォルダーへのパス、デバイス名、シンボリックリンクは拒否されます。呼び出し側が管理する音声フォルダーを使ってください。

<a id="connect-a-local-mcp-client"></a>
### ローカルMCPクライアントを接続する

任意のアダプターを使うと、同じWAVゲイン処理をModel Context Protocol（MCP）の標準入出力から呼び出せます。バージョンを固定したMCP Python SDKと依存ライブラリを、独立したPython 3.12環境にインストールします。

```sh
python -m pip install --only-binary=:all: -r examples/standalone/requirements-mcp.txt
```

MCPクライアントからサーバーを起動するときに、次のコマンドと引数を指定します。WAVツールの実行ファイルと既存の音声フォルダーが必要です。相対パスはクライアントの起動フォルダーを基準に解決します。

```sh
python examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio
```

クライアントはMCPのツール一覧でWAVのゲイン処理と入力スキーマを確認できます。呼び出すと出力WAVのファイル名、メディアタイプ、処理結果が返ります。失敗時は既存の版付きエラーコードとMCPのエラーフラグが返ります。音声ファイルは指定したローカルフォルダーに保存されます。

MCPのツール一覧には、WAVの両機能が成功時に返すデータのスキーマも載ります。クライアントは、そのスキーマで結果の版、音声情報、解析値や出力ファイル情報を検証できます。

次の試験をビルド済み実行ファイルに対して実行すると、独立した標準入出力クライアントで初期化、機能の発見、音声処理、エラーを確認できます。

```sh
python -B examples/standalone/test_wav_gain_mcp.py ./example-build/portable_dsp_wav_gain
```

<a id="measure-peak-and-rms-in-a-wav-file"></a>
### WAVのピークとRMSを測る

RIFF WAVのモノラルまたはステレオの整数PCMを解析し、サンプルレート、フレーム数、チャンネル順のピークとRMSを返します。線形振幅はPCM16なら32,768、3バイトで格納されたPCM24なら8,388,608でサンプルを割った値です。空のファイルではピークとRMSは0です。

PCM24では `--inspect` と `portable_dsp_wav_inspect` の結果に `sampleBits: 24` が入ります。たとえば −8,388,608 の絶対振幅は1、+8,388,607 は 1 − 2⁻²³ です。範囲指定と区間ごとの測定でも同じ尺度を使います。サンプルレートや区間がそろっていれば、PCM16とPCM24を比較できます。PCM24はゲイン、ピーク正規化、フェード、トリム、区間の切り出し、逆再生用の書き出し、前後の無音追加、連結、左右チャンネルの分離・結合、モノラル変換、極性反転、DCオフセット除去にも使えます。PCM16の端点カウントにはPCM16入力が必要です。

```sh
./example-build/portable_dsp_wav_gain --inspect recording24.wav --frames-per-window 2400 --include-window-rms
```

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav
```

48 kHzのステレオ4フレームを使った照合結果です。コマンドは入力ファイルを読み取り、測定値を標準出力に返します。

```json
{"operation":"inspect","resultVersion":1,"sampleRateHz":48000,"channels":2,"frames":4,"levels":[{"peakLinear":0.5,"rmsLinear":0.3535533905932738},{"peakLinear":1,"rmsLinear":0.5}]}
```

ローカルJSONツールからは、指定した音声フォルダー内のWAVを対象に解析を依頼します。MCPでは `portable_dsp_wav_inspect` が同じ引数を受け付けます。

```json
{"method":"inspect","arguments":{"source":"input.wav"}}
```

WAVの一部を測るには、0から数えた開始フレームとフレーム数を指定します。下の例では4095〜4097の3フレームを測ります。両方を省略すると、従来と同じ形式でファイル全体の測定値が返ります。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4095 3
```

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4095,"frameCount":3}}
```

MCPの解析ツールにも同じ3つの引数を渡します。範囲を指定した場合は、解析したフレーム数に加え、開始フレームと入力WAVの総フレーム数を返します。0フレームの範囲はファイル終端を含めて指定できます。入力の範囲を超えると、次のエラーコードが返ります。

```json
{"errorVersion":1,"code":"invalid_frame_range"}
```

<a id="get-peaks-for-a-waveform-preview"></a>
### 波形プレビュー用のピークを取得する

1区間あたりのフレーム数を指定すると、区間ごとのピーク配列も返ります。配列はファイル内のチャンネル順です。この例では5フレームを2・2・1フレームに分け、短い最後の区間には実際の長さが入ります。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4095 5 --frames-per-window 2
```

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4095,"frameCount":5,"framesPerWindow":2}}
```

MCPの解析ツールでも同じ引数を指定できます。以下は参照用ステレオWAVの結果から、区間の部分を抜き出したものです。

```json
{
  "framesPerWindow": 2,
  "windows": [
    {"startFrame": 4095, "frames": 2, "peakLinear": [0.5, 1]},
    {"startFrame": 4097, "frames": 2, "peakLinear": [0.5, 0]},
    {"startFrame": 4099, "frames": 1, "peakLinear": [0, 0]}
  ]
}
```

空の範囲では空配列が返ります。1回に返せるのは最大4096区間です。上限を超える場合は、区間を広げるか、解析範囲を短くしてください。区間の長さを省略すると、従来の結果形式で返ります。

<a id="draw-the-waveform-preview"></a>
### 波形プレビューを描く

Pythonサンプルは解析結果を読み込み、SVGを作成します。棒の高さは各区間の絶対ピークです。この例では最後の区間が短いため、幅は前の各区間の半分になります。SVGをブラウザーで開くと、左右のチャンネルを確認できます。

![フレーム4095〜4099の2チャンネルの区間ピーク](../../../../../sdk/portable-dsp/examples/standalone/wav-preview-example.svg)

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4095 5 --frames-per-window 2 > inspection.json
python examples/standalone/wav_preview.py inspection.json preview.svg
```

```powershell
./example-build/portable_dsp_wav_gain.exe --inspect input.wav 4095 5 --frames-per-window 2 | Set-Content -Encoding utf8 inspection.json
python examples/standalone/wav_preview.py inspection.json preview.svg
```

入力JSONには解析結果そのものを使います。MCPの応答を使う場合は、構造化結果を保存してください。SVGごとに未使用の出力先を指定します。

<a id="compare-original-and-processed-waveforms"></a>
### 加工前後の波形を比較する

加工前と加工後のWAVを、同じフレーム範囲・同じ区間幅で解析します。最初に加工前の解析JSONを指定し、比較オプションに加工後の解析JSONを渡します。上下のパネルは同じフレーム軸と線形振幅スケールを使います。サンプルレートとチャンネル数も一致している必要があります。

```sh
python examples/standalone/wav_preview.py before.json comparison.svg --compare after.json
```

この例は、線形ゲイン0.5を適用する前後で同じ5フレームを比較しています。加工後のピークは同じフレーム位置で、棒の高さが半分です。

![ゲイン0.5を適用する前後の2チャンネルの区間ピーク](../../../../../sdk/portable-dsp/examples/standalone/wav-preview-comparison.svg)

<a id="export-the-peak-differences-as-json"></a>
### ピーク差をJSONで出力する

同じ2つの解析結果から、外部プログラムで読める比較結果を出力します。結果にはサンプルレート、チャンネル数、フレーム範囲、区間幅が入ります。各区間では、加工前後の線形ピークをチャンネル順に並べ、加工後から加工前を引いた符号付きの差を返します。

```sh
python examples/standalone/wav_preview.py before.json comparison.json --compare after.json --format json
```

ゲイン0.5を適用した参照例の最初の区間です。差が負なら減少、正なら増加を示します。加工前後ともに無音なら差は0です。

```json
{"startFrame":4095,"frames":2,"beforePeakLinear":[0.5,1],"afterPeakLinear":[0.25,0.5],"peakDeltaLinear":[-0.25,-0.5]}
```

ローカルJSONとMCPのアダプターから、2つのWAVを直接比較することもできます。起動時に指定した音声フォルダー内のファイル名を渡します。区間幅を指定し、必要なら両ファイルに共通するフレーム範囲も指定します。音声を読み取り、比較結果をJSONで返します。

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","startFrame":4095,"frameCount":5,"framesPerWindow":2}}
```

MCPでは、下記のツールに同じ引数を渡します。出力スキーマにはフレーム位置、チャンネル別ピーク、符号付きの差が定義されています。

```text
portable_dsp_wav_compare_peaks
```

どちらかの入力が24有効ビットの場合、比較結果に `beforeSampleBits` と `afterSampleBits` が入ります。32ビットコンテナ内の24有効ビットを読み取った側には、`beforeSourceContainerBits: 32` または `afterSourceContainerBits: 32` も入ります。処理後にパック形式のPCM24を書き出した場合でも、どちらが32ビットコンテナだったかを確認できます。ピークとRMSは、各ファイルのフルスケールを基準に同じフレーム区間で計算します。

<a id="include-the-change-in-rms-for-the-selected-range"></a>
### 指定範囲のRMSの変化を比較する

RMSを指定すると、加工前・加工後のRMSと符号付きの差が、チャンネル順の配列で加わります。RMSは指定範囲全体で計算し、差はピークと同じ線形振幅の単位で返します。区間ごとの結果と、オプション省略時の結果は従来どおりです。

```sh
python examples/standalone/wav_preview.py before.json comparison-rms.json --compare after.json --format json --include-rms
```

ローカルJSONとMCPでは、同じ比較リクエストにRMSのオプションを指定します。

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","startFrame":4095,"frameCount":5,"framesPerWindow":2,"includeRms":true}}
```

ゲイン0.5の参照例では、範囲全体を測った左右の値は次のようになります。

```json
{
  "beforeRmsLinear": [0.31622776601683794, 0.4472135954999579],
  "afterRmsLinear": [0.15811388300841897, 0.22360679774997896],
  "rmsDeltaLinear": [-0.15811388300841897, -0.22360679774997896]
}
```

<a id="compare-the-change-in-rms-across-successive-windows"></a>
### 区間ごとのRMSの変化を比較する

区間ごとのRMSを使うと、録音のどこで信号レベルが変わったかを確認できます。2つのWAVでは、サンプルレート、チャンネル数、検査範囲をそろえます。各区間に加工前、加工後、加工後から加工前を引いたRMSの値が、ファイルのチャンネル順で入ります。

```text
Frames   Before PCM16     After PCM16     Before RMS      After RMS
0–1      8192, 0           8192, 8192     0.25 / sqrt(2)   0.25
2–3      16384, 0          8192, 8192     0.5 / sqrt(2)    0.25
4        0                    0           0                0
```

スタンドアロンのプレビュースクリプトを使う場合、同じ範囲・区間幅で両方を検査し、それぞれで区間RMSを有効にします。比較結果はJSONに書き出されます。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav --frames-per-window 2 --include-window-rms > before.json
./example-build/portable_dsp_wav_gain --inspect output.wav --frames-per-window 2 --include-window-rms > after.json
python examples/standalone/wav_preview.py before.json delta.json --compare after.json --format json --include-window-rms
```

ローカルJSONまたはMCPでは includeWindowRms を指定します。includeRms も指定すると、選択範囲全体の結果も取得できます。

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","framesPerWindow":2,"includeWindowRms":true}}
```

```json
{"beforeRmsLinear":[0.1767766952966369],"afterRmsLinear":[0.25],"rmsDeltaLinear":[0.0732233047033631]}
```

<a id="compare-a-selected-range-after-applying-gain"></a>
#### ゲイン処理後に指定範囲を比較する

ローカルMCPの音声フォルダーにステレオWAVを作ります。この例ではゲインを半分にし、末尾の5フレームを比較します。先頭の5フレームは比較範囲の外です。

```python
import struct
import wave

with wave.open("gain-rms-stereo.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<2h", 1, -1) * 5
                       + struct.pack("<10h", 8192, -16384, -8192, 0, 16384, 0, 0, 8192, 1024, -1024))
```

MCPでゲインを適用し、返されたWAVのファイル名を比較に渡します。元のWAVと加工後のWAVで同じフレーム範囲を指定します。

```json
{"name":"portable_dsp_wav_gain","arguments":{"source":"gain-rms-stereo.wav","destination":"gain-rms-half.wav","linearGain":0.5}}
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"gain-rms-stereo.wav","after":"gain-rms-half.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeWindowRms":true}}
```

```text
Source frames    Before RMS (Left, Right)   After RMS (Left, Right)
5–6              0.25, 0.353553             0.125, 0.176777
7–8              0.353553, 0.176777         0.176777, 0.088388
9                0.03125, 0.03125           0.015625, 0.015625
```

最後の区間は1フレームです。その区間で両チャンネルのRMS差分は−0.015625です。

<a id="compare-midside-rms-across-aligned-windows"></a>
### 対応する区間ごとにMid/Side RMSを比較する

各ステレオ区間で、モノラル化したときに残る成分と、左右の差の成分を比較します。Midは (L + R) / 2、Sideは (L − R) / 2 です。どちらもPCM16の整数に丸める前の線形振幅で測ります。

```python
import struct
import wave

before = [(8192, 8192), (-8192, -8192), (8192, 0), (0, 8192), (0, 0)]
after = [(8192, -8192), (-8192, 8192), (16384, 0), (0, 0), (32767, -32768)]
for name, frames in (("mid-side-before.wav", before), ("mid-side-after.wav", after)):
    with open(name, "xb") as file, wave.open(file, "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(8) + b"".join(struct.pack("<hh", *frame) for frame in frames))
```

ローカルJSONまたはMCPの比較リクエストで includeMidSideWindowRms を有効にします。検査結果をファイルに保存して比較する場合は、両方のWAVの検査時とJSONの比較時に区間別のMid/Side RMSを有効にします。

```json
{"method":"compare","arguments":{"before":"mid-side-before.wav","after":"mid-side-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowRms":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"mid-side-before.wav","after":"mid-side-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowRms":true}}
```

```sh
./example-build/portable_dsp_wav_gain --inspect mid-side-before.wav 2 5 --frames-per-window 2 --include-mid-side-window-rms > before.json
./example-build/portable_dsp_wav_gain --inspect mid-side-after.wav 2 5 --frames-per-window 2 --include-mid-side-window-rms > after.json
python examples/standalone/wav_preview.py before.json mid-side-rms-delta.json --compare after.json --format json --include-mid-side-window-rms
```

| ファイル内のフレーム | beforeMidSideRms | afterMidSideRms | midSideRmsDelta |
| --- | --- | --- | --- |
| 2–3 | `(0.25, 0)` | `(0, 0.25)` | `(-0.25, 0.25)` |
| 4–5 | `(0.125, 0.125)` | `(0.176777, 0.176777)` | `(0.051777, 0.051777)` |
| 6 | `(0, 0)` | `(1/65536, 65535/65536)` | `(1/65536, 65535/65536)` |

表はMid、Sideの順で、2行目は小数点以下6桁に丸めています。JSONではそれぞれ midLinear と sideLinear です。符号付き差分は加工後のRMSから加工前のRMSを引いた値です。無音のステレオ区間では両成分が0、モノラル区間では前後と差分の3項目がすべて null になります。

<a id="compare-midside-peaks-and-rms-together"></a>
#### Mid/SideのピークとRMSを同時に比較する

同じWAVを使い、各区間のRMSに加えて振幅の最大絶対値も比較します。フレーム4〜5では、加工後のMidとSideのピークは1フレームだけで0.25になります。もう一方のフレームが無音なので、どちらのRMSも約0.176777です。

```json
{"method":"compare","arguments":{"before":"mid-side-before.wav","after":"mid-side-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowPeaks":true,"includeMidSideWindowRms":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"mid-side-before.wav","after":"mid-side-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowPeaks":true,"includeMidSideWindowRms":true}}
```

```sh
./example-build/portable_dsp_wav_gain --inspect mid-side-before.wav 2 5 --frames-per-window 2 --include-mid-side-window-peaks --include-mid-side-window-rms > before.json
./example-build/portable_dsp_wav_gain --inspect mid-side-after.wav 2 5 --frames-per-window 2 --include-mid-side-window-peaks --include-mid-side-window-rms > after.json
python examples/standalone/wav_preview.py before.json mid-side-level-delta.json --compare after.json --format json --include-mid-side-window-peaks --include-mid-side-window-rms
```

| ファイル内のフレーム | beforeMidSidePeak | afterMidSidePeak | midSidePeakDelta |
| --- | --- | --- | --- |
| 2–3 | `(0.25, 0)` | `(0, 0.25)` | `(-0.25, 0.25)` |
| 4–5 | `(0.125, 0.125)` | `(0.25, 0.25)` | `(0.125, 0.125)` |
| 6 | `(0, 0)` | `(1/65536, 65535/65536)` | `(1/65536, 65535/65536)` |

表はMid、Sideの順で、ピークと加工後から加工前を引いた差分を線形振幅で示します。モノラル区間では加工前のピーク、加工後のピーク、差分ともに null です。

<a id="compare-stereo-similarity-across-aligned-windows"></a>
### 対応する区間ごとに左右チャンネルの類似度を比較する

2つのWAVの同じフレーム範囲で、左右チャンネルの正規化内積を比較します。1は波形が同じ極性で比例していること、−1は逆極性で比例していること、0は内積がゼロであることを表します。

```python
import struct
import wave

before = [(4096, 4096), (4096, 4096), (4096, 0), (0, 4096), (4096, 0)]
after = [(4096, -4096), (4096, -4096), (4096, 4096), (4096, 4096), (4096, 4096)]
for name, frames in (("stereo-before.wav", before), ("stereo-after.wav", after)):
    with open(name, "xb") as file, wave.open(file, "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(8) + b"".join(struct.pack("<hh", *frame) for frame in frames))
```

ローカルJSONまたはMCPの比較リクエストで includeStereoWindowSimilarity を有効にします。検査結果をファイルに保存して比較する場合は、両方のWAVの検査時とJSONの比較時に区間別のステレオ類似度を有効にします。

```json
{"method":"compare","arguments":{"before":"stereo-before.wav","after":"stereo-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeStereoWindowSimilarity":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"stereo-before.wav","after":"stereo-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeStereoWindowSimilarity":true}}
```

```sh
./example-build/portable_dsp_wav_gain --inspect stereo-before.wav 2 5 --frames-per-window 2 --include-stereo-window-similarity > before.json
./example-build/portable_dsp_wav_gain --inspect stereo-after.wav 2 5 --frames-per-window 2 --include-stereo-window-similarity > after.json
python examples/standalone/wav_preview.py before.json stereo-delta.json --compare after.json --format json --include-stereo-window-similarity
```

| ファイル内のフレーム | beforeStereoSimilarity | afterStereoSimilarity | stereoSimilarityDelta |
| --- | --- | --- | --- |
| 2–3 | 1 | −1 | −2 |
| 4–5 | 0 | 1 | 1 |
| 6 | `null` | 1 | `null` |

差分は加工後の値から加工前の値を引いたもので、範囲は−2から2です。モノラルや、片側が無音のステレオ区間では類似度は null になります。前後のどちらかが null なら差分も null です。

<a id="compare-peak-frame-positions-across-aligned-windows"></a>
### 対応する区間ごとにピーク位置を比較する

同じフレーム範囲と区間サイズで2つのWAVを比較し、チャンネル内のピーク位置が変わったかを調べます。振幅の絶対値が最大のサンプルが複数ある場合は、最初のサンプルを採用します。位置は各WAVの先頭を0とするフレーム番号です。

```python
import struct
import wave

before = [(500, -500), (-500, 100), (0, 0), (0, 0), (100, 100)]
after = [(0, 500), (500, -500), (0, 700), (0, 0), (100, 0)]
for name, frames in (("peak-before.wav", before), ("peak-after.wav", after)):
    with open(name, "xb") as file, wave.open(file, "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(12) + b"".join(struct.pack("<hh", *frame) for frame in frames))
```

ローカルJSONまたはMCPの比較リクエストで includeWindowPeakFrames を有効にします。検査結果をファイルに保存して比較する場合は、両方のWAVの検査時とJSONの比較時にピーク位置のオプションを有効にします。

```json
{"method":"compare","arguments":{"before":"peak-before.wav","after":"peak-after.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowPeakFrames":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"peak-before.wav","after":"peak-after.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowPeakFrames":true}}
```

```sh
./example-build/portable_dsp_wav_gain --inspect peak-before.wav 3 5 --frames-per-window 2 --include-window-peak-frames > before.json
./example-build/portable_dsp_wav_gain --inspect peak-after.wav 3 5 --frames-per-window 2 --include-window-peak-frames > after.json
python examples/standalone/wav_preview.py before.json peak-frame-delta.json --compare after.json --format json --include-window-peak-frames
```

| ファイル内のフレーム | beforePeakFrames | afterPeakFrames | peakFrameDelta |
| --- | --- | --- | --- |
| 3–4 | `[3, 3]` | `[4, 3]` | `[1, 0]` |
| 5–6 | `[null, null]` | `[null, 5]` | `[null, null]` |
| 7 | `[7, 7]` | `[7, null]` | `[0, null]` |

各組の値は左、右の順です。差分は加工後の位置から加工前の位置を引いた値です。無音チャンネルの位置は null になり、前後のどちらかが null のときは差分も null になります。

<a id="extract-excerpts-centered-on-both-peaks"></a>
#### 加工前後のピークを中心に切り出す

上の2つのWAVとMCPの比較結果を使います。最初の区間では、左チャンネルのピークが加工前はフレーム3、加工後はフレーム4にあります。それぞれピークの1フレーム前から3フレームを切り出します。どちらのWAVも2番目のフレームがピークになり、位置をそろえて比較できます。

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"peak-before.wav","destination":"peak-excerpt-before.wav","startFrame":2,"frameCount":3}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"peak-after.wav","destination":"peak-excerpt-after.wav","startFrame":3,"frameCount":3}}
```

```text
Excerpt         First stereo frame    Peak frame (L, R)    Last stereo frame
Before          (0, 0)                (500, -500)         (-500, 100)
After           (0, 500)              (500, -500)         (0, 700)
```

この例では左チャンネルのピーク位置を使い、切り出したWAVには左右両方を残します。比較区間の外側にあるフレームも切り出せます。別のWAVで同じ操作を行う場合は、両方にピークがあり、前後1フレームを含む3フレーム全体が元のファイルの範囲内に収まることを確認してください。

<a id="compare-pcm16-limit-counts-across-aligned-windows"></a>
### 対応する区間ごとにPCM16の上下限の件数を比較する

ゲインを変えた後、どの区間でPCM16の上下限に達するサンプルが増減したかを調べます。−32768と32767を個別に数え、ファイルのチャンネル順に返します。符号付きの差分は加工後の件数から加工前の件数を引いた値です。

同じフレーム範囲と区間サイズで両方のWAVを検査し、保存した結果をJSONモードで比較します。ローカルJSONとMCPでは1回のリクエストで両方の測定と比較ができます。

```python
import struct
import wave

before = [(-32768, 32767), (0, -32768), (32767, 0), (32766, -32767), (0, 32767)]
after = [(0, 32767), (32767, -32768), (32767, 32767), (32767, -32768), (0, 32766)]
for name, frames in (("input.wav", before), ("output.wav", after)):
    with open(name, "xb") as file, wave.open(file, "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(3 * 4) + b"".join(struct.pack("<hh", *frame) for frame in frames))
```

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 3 5 --frames-per-window 2 --include-window-pcm16-limits > before.json
./example-build/portable_dsp_wav_gain --inspect output.wav 3 5 --frames-per-window 2 --include-window-pcm16-limits > after.json
python examples/standalone/wav_preview.py before.json limits-delta.json --compare after.json --format json --include-window-pcm16-limits
```

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowPcm16Limits":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"input.wav","after":"output.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowPcm16Limits":true}}
```

このステレオの実測例では、最終区間は1フレームです。各組は下限、上限の順に件数の変化を示します。

| ファイル内のフレーム | 左チャンネル | 右チャンネル |
| --- | --- | --- |
| 3–4 | −1, +1 | 0, 0 |
| 5–6 | 0, +1 | +1, +1 |
| 7 | 0, 0 | 0, −1 |

各区間に beforePcm16Limits、afterPcm16Limits、pcm16LimitsDelta が加わります。上下限の件数は保存済みファイル内のサンプルを数えた値です。ゲイン処理中にクリップしたサンプル数は処理結果のクリップ数で確認できます。

<a id="compare-dc-offset-across-aligned-windows"></a>
### 対応する区間ごとのDCオフセットを比較する

同じフレーム範囲で、加工前後の各チャンネルの符号付き平均振幅を比較します。両WAVのサンプルレートとチャンネル数をそろえます。各区間の値はファイルのチャンネル順です。

```text
File frames   Before stereo means   After stereo means   DC offset change
3–4           -1, 32767/32768       32767/32768, -1       65535/32768, -65535/32768
5–6            0.25, -0.125         0, 0                 -0.25, 0.125
7              1/32768, -1/32768    0, 0                 -1/32768, 1/32768
```

差分は加工後のオフセットから加工前のオフセットを引いた値です。−32768から32767への変化は、線形振幅の差分で65535/32768になります。最後の区間が短ければ、実際のフレーム数で計算します。

保存済みの検査結果を比較する場合、両方で区間別DCオフセットを有効にし、プレビュースクリプトのJSONモードを使います。ローカルJSONまたはMCPでは比較のリクエストで includeWindowDcOffset を有効にします。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 3 5 --frames-per-window 2 --include-window-dc-offset > before.json
./example-build/portable_dsp_wav_gain --inspect output.wav 3 5 --frames-per-window 2 --include-window-dc-offset > after.json
python examples/standalone/wav_preview.py before.json dc-delta.json --compare after.json --format json --include-window-dc-offset
```

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowDcOffset":true}}
```

```json
{"beforeDcOffsetLinear":[0.25,-0.125],"afterDcOffsetLinear":[0,0],"dcOffsetDeltaLinear":[-0.25,0.125]}
```

<a id="check-local-bias-after-removing-the-whole-file-offset"></a>
#### 全体のDCを除去した後に残る区間の偏りを確認する

ローカルMCPの音声フォルダーに、この5フレームのステレオWAVを作ります。最初と次の区間には異なるDCオフセットがあります。WAV全体のDCを除去し、元のWAVと処理後のWAVを対応する区間ごとに比較します。

```python
import struct
import wave

with wave.open("changing-offset.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<10h", 9216, -3072, 7168, -5120, 17408, -7168, 15360, -9216, 12288, -6144))
```

```json
{"name":"portable_dsp_wav_remove_dc_offset","arguments":{"source":"changing-offset.wav","destination":"centered.wav"}}
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"changing-offset.wav","after":"centered.wav","framesPerWindow":2,"includeWindowDcOffset":true}}
```

```text
File frames    Before DC (Left, Right)    After DC (Left, Right)
0–1              0.25,  -0.125             -0.125,  0.0625
2–3              0.5,   -0.25               0.125, -0.0625
4                0.375, -0.1875             0,      0
Whole WAV        0.375, -0.1875             0,      0
```

ファイル全体の平均は左右ともゼロになります。最初の2区間には符号が反対の偏りが残ります。最後の1フレームの区間では、値がちょうどゼロになります。

<a id="extract-a-pcm-frame-range-to-a-new-wav"></a>
### PCMの指定範囲を新しいWAVに切り出す

モノラルまたはステレオのPCM16と、1サンプル3バイトのPCM24から指定区間を切り出せます。サンプルのバイト列、ビット深度、サンプルレート、チャンネル順を保ちます。標準のPCMヘッダーを付け、補助チャンクは省略します。音声データが奇数バイトの場合は、データの外に1バイトのパディングを付けます。PCM24の結果にはCLI・ローカルJSON・MCPともに `sampleBits: 24` が入ります。

```sh
./example-build/portable_dsp_wav_gain --extract input.wav excerpt.wav 4095 3
```

0から数えた開始フレームとフレーム数を指定します。この例では4095〜4097を切り出します。終端から0フレームを指定することもできます。範囲外の指定や、既存ファイルへの書き込みは拒否されます。

```json
{"operation":"extract","resultVersion":1,"sampleRateHz":48000,"channels":2,"frames":3,"startFrame":4095,"sourceFrames":4100}
```

対応する音声形式とフレーム指定の情報は、次の照会コマンドで取得できます。

```sh
./example-build/portable_dsp_wav_gain --describe-extraction
```

ローカルJSONで切り出すには、指定済みの音声フォルダー内の入力と出力のファイル名を渡します。MCPではリクエストの下に示したツールに同じ引数を渡します。どちらも新規WAVのファイル名と切り出し結果を返します。

```json
{"method":"extract","arguments":{"source":"input.wav","destination":"excerpt.wav","startFrame":4095,"frameCount":3}}
```

```text
portable_dsp_wav_extract
```

<a id="normalize-a-wav-to-a-target-peak"></a>
### WAVのピークを指定値にそろえる

CLIとMCPは、有効24ビットを32ビットコンテナに格納し、各サンプルの下位1バイトがゼロのWAVE_FORMAT_EXTENSIBLEも読み込めます。ピークは24有効ビットすべてを使って測ります。出力は、元のサンプルレート・チャンネル数・フレーム数を保った3バイト格納のPCM24です。結果には `sampleBits: 24` と `sourceContainerBits: 32` が入ります。

独立コマンドは全チャンネルのPCMサンプルの絶対値の最大を測り、同じ線形ゲインをファイル全体に適用します。目標は0〜1で指定します。PCMへの丸めやクリッピングによる変化を除き、チャンネル間の相対レベルを維持します。

```sh
./example-build/portable_dsp_wav_gain --normalize input.wav normalized.wav 0.75
./example-build/portable_dsp_wav_gain --describe-normalization
```

結果には目標ピーク、実測した入力と出力のピーク、ゲイン、クリップしたサンプル数が入ります。無音や空の入力ではゲインを1とし、出力ピークは0です。モノラル・ステレオのPCM16と1サンプル3バイトのPCM24に対応し、出力も同じビット深度です。目標を1にした場合、PCM16の端点は −32,768 と +32,767、PCM24の端点は −8,388,608 と +8,388,607 です。正のサンプルだけのPCM24では、目標が1でも実測ピークの上限は 1 − 2⁻²³ です。PCM24の結果には `sampleBits: 24` が入ります。

```json
{"operation":"normalize","resultVersion":1,"sampleRateHz":48000,"channels":2,"frames":4100,"targetPeakLinear":0.75,"sourcePeakLinear":0.5,"outputPeakLinear":0.75,"linearGain":1.5,"clippedSamples":0}
```

ローカルJSONアダプターには `describe_normalization` を送ると入力スキーマを取得できます。ファイルを処理するには、以下のリクエストを送ります。

```json
{"method":"normalize","arguments":{"source":"input.wav","destination":"normalized.wav","targetPeakLinear":0.75}}
```

ローカルMCPサーバーは `portable_dsp_wav_normalize` を、実行ファイルが対応している場合に公開します。どちらのアダプターも、設定した音声フォルダー内のWAVファイル名を受け取り、新しいファイル名を `artifact` に、実測したレベルを `audioResult`に入れて返します。目標値が無効な場合は `invalid_target_peak`を返します。出力先がすでに存在する場合は `output_open` を返し、既存ファイルの内容を保持します。

<a id="compare-levels-after-normalization"></a>
### 正規化の前後でレベルを比較

MCPの例を再現するには、設定した音声フォルダーに次の4フレームのステレオWAVを作ります。出力先には未使用のファイル名を指定します。

```python
import struct
import wave

with wave.open("normalize-source.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<8h", 16384, -32768, -16384, 0, 0, 0, 0, 0))
```

ローカルMCP接続を初期化したら、最初のツール呼び出しに次のパラメーターを渡します。

```json
{"name":"portable_dsp_wav_normalize","arguments":{"source":"normalize-source.wav","destination":"normalized.wav","targetPeakLinear":0.5}}
```

処理に成功したら、構造化された結果から出力ファイル名を読み取り、比較の2番目の入力に指定します。この例では2フレームごとにピークを比較し、ファイル全体のRMSレベルも取得します。

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"normalize-source.wav","after":"normalized.wav","framesPerWindow":2,"includeRms":true}}
```

最初の区間では、左チャンネルのピークが0.5から0.25に、右チャンネルが1から0.5に下がります。2番目の区間は無音です。ファイル全体のRMSレベルは左右とも半分になります。

<a id="fade-the-beginning-and-end-of-a-wav"></a>
### WAVの先頭と末尾にフェードをかける

CLIとMCPは、有効24ビットを32ビットのコンテナに格納し、各サンプルの下位1バイトがゼロのWAVE_FORMAT_EXTENSIBLEを直接読み込めます。サンプルレート・チャンネル数・フレーム位置を保ったまま、3バイト格納のPCM24を書き出します。結果には `sampleBits: 24` と `sourceContainerBits: 32` が入ります。同じフェード長なら、どちらの格納形式のPCM24を入力しても同じサンプル値が得られます。

モノラルまたはステレオのPCM16と、1サンプル3バイトのPCM24に線形フェードを適用できます。ステレオでは各フレームで左右に同じゲインを適用し、出力のビット深度を保持します。PCM24の結果には `sampleBits: 24` と、書き出したサンプルの実測ピークが入ります。

```sh
./example-build/portable_dsp_wav_gain --fade input.wav faded.wav 5 9
./example-build/portable_dsp_wav_gain --describe-fade
```

指定するフレーム数にはフェードの両端を含めます。0を指定すると、その側のフェードは省略されます。フェードには2フレーム以上が必要で、先頭と末尾に指定するフレーム数の合計は入力の長さ以内です。下図は4,100フレームのWAVの先頭と末尾のゲインです。

```text
frame   0     1     2     3     4   …   4091  4092  …  4095  4096  …  4099
gain    0     0.25  0.50  0.75  1   …   1     0.875 …  0.50  0.375 …  0
```

コマンドは新しいWAVを作り、フレーム数と出力の実測ピークを返します。フレーム数が無効な場合は `invalid_fade_frames`を返します。出力先がすでに存在する場合は `output_open` を返し、既存ファイルの内容を保持します。

ローカルJSONアダプターには `describe_fade` を送ると入力スキーマを取得できます。ファイルを処理するには、以下のリクエストを送ります。

```json
{"method":"fade","arguments":{"source":"input.wav","destination":"faded.wav","fadeInFrames":5,"fadeOutFrames":9}}
```

ローカルMCPサーバーは `portable_dsp_wav_fade` を、実行ファイルが対応している場合に公開します。生成したファイル名は `artifact.name` に、実測ピークは `audioResult.outputPeakLinear`に入ります。返されたファイル名を使って出力を解析したり、元のWAVと比較したりできます。

<a id="extract-a-clip-and-fade-its-edges"></a>
### WAVを切り出して両端にフェードをかける

設定した音声フォルダーに、以下の8フレームのステレオPCM16 WAVを作ります。切り出し結果とフェード後の出力には、それぞれ未使用のファイル名を指定します。

```python
import struct
import wave

samples = (30000, -30000, 16000, -8000, 12000, -4000, 8000, -12000,
           4000, -16000, -8000, 12000, -12000, 8000, -30000, 30000)
with wave.open("excerpt-source.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<16h", *samples))
```

ローカルMCP接続を初期化したら、次の呼び出しで元のWAVのフレーム1から6までを切り出します。フレーム番号は0から始まります。

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"excerpt-source.wav","destination":"excerpt.wav","startFrame":1,"frameCount":6}}
```

切り出しに成功したら、 `structuredContent.artifact.name` から出力ファイル名を読み取り、フェードの入力に指定します。フェードの長さは切り出した6フレームに対して指定します。

```json
{"name":"portable_dsp_wav_fade","arguments":{"source":"excerpt.wav","destination":"faded-excerpt.wav","fadeInFrames":3,"fadeOutFrames":3}}
```

切り出した音声の最初と最後のフレームは無音になります。左右ともゲインは0、0.5、1、1、0.5、0の順に変化します。元のWAVと切り出し結果は、別々のファイルとして残ります。

<a id="convert-a-stereo-wav-to-mono"></a>
### ステレオWAVをモノラルに変換する

CLIとMCPは、有効24ビットを32ビットコンテナに格納し、各サンプルの下位1バイトがゼロのステレオWAVも読み込めます。左右の24ビットのサンプル値を平均し、モノラルの3バイト格納PCM24を書き出します。結果には `sampleBits: 24` と `sourceContainerBits: 32` が入ります。

ステレオのPCM16または1サンプル3バイトのPCM24をモノラルに変換します。ビット深度、サンプルレート、フレーム数を保ちます。PCM24の結果には `sampleBits: 24` が入ります。

```sh
./example-build/portable_dsp_wav_gain --downmix input.wav mono.wav
./example-build/portable_dsp_wav_gain --describe-downmix
```

各出力サンプルは左右のサンプルの平均です。平均が整数のちょうど中間なら、0から遠い方の整数に丸めます。左右が同じ値なら音量を保ち、絶対値が同じで符号が逆なら打ち消し合います。

```text
 L      R       (L + R) / 2  →  PCM16
 8192    8192       8192        8192
 8192       0       4096        4096
 8192   -8192          0           0
 2000    2001       2000.5      2001
-2000   -2001      -2000.5     -2001
```

新しいWAVを作成し、変換前後のチャンネル数と出力の実測ピークを返します。入力がモノラルの場合は `unsupported_wave`を返します。出力先がすでに存在する場合は `output_open` を返し、既存ファイルの内容を保持します。

ローカルJSONアダプターには `describe_downmix` を送ると入力スキーマを取得できます。ファイルを処理するには、以下のリクエストを送ります。

```json
{"method":"downmix","arguments":{"source":"input.wav","destination":"mono.wav"}}
```

ローカルMCPサーバーは `portable_dsp_wav_downmix` を、実行ファイルが対応している場合に公開します。結果には入力2チャンネルと出力1チャンネルの情報、生成したファイル名、出力の実測ピークが含まれます。

<a id="export-one-channel-of-a-stereo-wav"></a>
### ステレオWAVの片側を取り出す

片チャンネルの抽出でも、両チャンネルの各サンプルの下位1バイトがゼロであれば、32ビットコンテナに格納された24有効ビットを読み込めます。選んだチャンネルのサンプル値はそのまま3バイト格納PCM24に書き出し、結果に `sourceContainerBits: 32` を記録します。

ステレオのPCM16または1サンプル3バイトのPCM24から、左か右を指定してモノラルWAVを書き出します。選んだチャンネルのサンプル値、ビット深度、サンプルレート、フレーム数を保ちます。PCM24の結果には `sampleBits: 24` が入ります。

```sh
./example-build/portable_dsp_wav_gain --select-channel stereo.wav left.wav left
./example-build/portable_dsp_wav_gain --select-channel stereo.wav right.wav right
./example-build/portable_dsp_wav_gain --describe-channel-selection
```

```text
stereo PCM16   (8192, -4096)    (-8192, 1024)
left.wav        8192           -8192
right.wav      -4096            1024
```

結果には選択したチャンネルと実測ピークが含まれます。存在しないチャンネル名を指定した場合は `invalid_channel`を返します。モノラルを入力した場合は `unsupported_wave`.

ローカルJSONアダプターには `describe_channel_selection` を送ると入力スキーマを取得できます。ファイルを処理するには、以下のリクエストを送ります。

```json
{"method":"selectChannel","arguments":{"source":"stereo.wav","destination":"left.wav","sourceChannel":"left"}}
```

MCPでも同じ引数を `portable_dsp_wav_select_channel` に渡します。結果には出力ファイル名と選択したチャンネルが含まれます。チャンネル名のフィールドは `audioResult.sourceChannel`.

<a id="join-two-mono-wav-files-as-stereo"></a>
### モノラルWAV 2本をステレオに組み立てる

サンプルレートとフレーム数が同じモノラルのPCM16同士、またはPCM24同士を結合します。PCM24は、左右それぞれに3バイト格納または32ビットコンテナ内の24有効ビットを使えます。32ビットコンテナでは各サンプルの下位1バイトがゼロである必要があります。1本目を左、2本目を右として、サンプル値と位置を保ちます。PCM24は3バイト格納で出力し、`sampleBits: 24` と、該当する入力側の `leftSourceContainerBits: 32` または `rightSourceContainerBits: 32` を返します。

```sh
./example-build/portable_dsp_wav_gain --join-stereo left.wav right.wav stereo.wav
./example-build/portable_dsp_wav_gain --describe-stereo-join
```

```text
left.wav       8192   -8192
right.wav     -4096    1024
stereo.wav    (8192, -4096)   (-8192, 1024)
```

出力のサンプルレート、チャンネル数、フレーム数を返します。入力のサンプルレート、フレーム数、ビット深度のいずれかが異なる場合は `incompatible_waves`を返します。ステレオのWAVを入力した場合は `unsupported_wave`を返します。出力先には未使用のファイル名を指定します。ステレオ出力がRIFFヘッダーの上限を超える場合は `output_limit` を返します。

ローカルJSONアダプターには `describe_stereo_join` を送ると入力スキーマを取得できます。2本を結合するには、以下のリクエストを送ります。

```json
{"method":"joinStereo","arguments":{"left":"left.wav","right":"right.wav","destination":"stereo.wav"}}
```

MCPでも同じ引数を `portable_dsp_wav_join_stereo` に渡します。2つの入力と出力は、設定した音声フォルダー内のファイル名で指定します。

<a id="split-and-rejoin-a-stereo-wav-with-mcp"></a>
### MCPでステレオWAVを左右に分けて再結合する

入力には [正規化の実行例](#compare-levels-after-normalization)の4フレームのステレオWAVを作ります。ローカルMCP接続を初期化し、3つの出力にはそれぞれ未使用のファイル名を指定します。

```json
{"name":"portable_dsp_wav_select_channel","arguments":{"source":"normalize-source.wav","destination":"split-left.wav","sourceChannel":"left"}}
```

```json
{"name":"portable_dsp_wav_select_channel","arguments":{"source":"normalize-source.wav","destination":"split-right.wav","sourceChannel":"right"}}
```

各呼び出しに成功したら、左右の区別は `structuredContent.audioResult.sourceChannel` から、ファイル名は `structuredContent.artifact.name`から取得します。取得した左右に応じて、再結合の引数に対応するファイル名を指定します。

```json
{"name":"portable_dsp_wav_join_stereo","arguments":{"left":"split-left.wav","right":"split-right.wav","destination":"rejoined.wav"}}
```

再結合に成功したら、チャンネル数、サンプル幅、サンプルレート、フレーム数とPCMサンプルを照合します。

```python
import wave

with wave.open("normalize-source.wav", "rb") as source, wave.open("rejoined.wav", "rb") as rejoined:
    assert source.getparams()[:4] == rejoined.getparams()[:4] == (2, 2, 48000, 4)
    assert source.readframes(source.getnframes()) == rejoined.readframes(rejoined.getnframes())
```

<a id="append-one-wav-after-another"></a>
### WAVを再生順につなぐ

サンプルレートとチャンネル数が同じPCM16同士、またはPCM24同士を再生順に連結します。PCM24は入力ごとに3バイト格納または32ビットコンテナ内の24有効ビットを使えます。32ビットコンテナでは各サンプルの下位1バイトがゼロである必要があります。PCM24の出力はサンプル値を保持して3バイト格納とし、`sampleBits: 24` と該当側の `firstSourceContainerBits: 32` または `secondSourceContainerBits: 32` を返します。`firstFrames` が2本目の開始フレームです。

```sh
./example-build/portable_dsp_wav_gain --concatenate first.wav second.wav combined.wav
./example-build/portable_dsp_wav_gain --describe-concatenation
```

```text
first.wav      [0  …  4096]
second.wav                  [0  …  5]
combined.wav   [0  …  4096][4097 … 4102]
```

結果には両方の入力と出力全体のフレーム数が含まれます。この例では、出力のフレーム番号4097から2本目が始まります。入力のサンプルレート、チャンネル数、ビット深度のいずれかが異なる場合は `incompatible_waves`.

ローカルJSONアダプターには `describe_concatenation` を送ると入力スキーマを取得できます。2本を結合するには、以下のリクエストを送ります。

```json
{"method":"concatenate","arguments":{"first":"first.wav","second":"second.wav","destination":"combined.wav"}}
```

MCPでも同じ引数を `portable_dsp_wav_concatenate` に渡します。出力ファイル名は `artifact.name`に入ります。 `audioResult.firstFrames` は2本目が始まる出力フレーム番号（0始まり）です。0フレームの入力を指定した側からは、サンプルは追加されません。

<a id="reverse-a-wav-in-time"></a>
### WAVを逆再生用に書き出す

モノラルまたはステレオのPCM16・PCM24のフレーム順を反転し、各フレームのサンプル値、チャンネル順、サンプルレート、フレーム数を保ちます。PCM24は3バイト格納、または各サンプルの下位1バイトがゼロの32ビットコンテナを入力できます。出力は3バイト格納PCM24で、`sampleBits: 24` と、該当する入力では `sourceContainerBits: 32` を返します。音声データが奇数バイトの場合は、データの外にRIFFのパディングを付けます。

```sh
./example-build/portable_dsp_wav_gain --reverse input.wav reversed.wav
./example-build/portable_dsp_wav_gain --describe-reverse
```

```text
input.wav      (8192, -4096)  (-8192, 1024)  (0, 0)
reversed.wav   (0, 0)         (-8192, 1024)  (8192, -4096)
```

書き出したWAVをもう一度反転すると、元のPCMサンプルの並びに戻ります。0フレームのWAVも処理できます。

ローカルJSONアダプターには `describe_reverse` を送ると入力スキーマを取得できます。ファイルを処理するには、以下のリクエストを送ります。

```json
{"method":"reverse","arguments":{"source":"input.wav","destination":"reversed.wav"}}
```

MCPでも同じ引数を `portable_dsp_wav_reverse` に渡します。元のサンプルの並びに戻すには、生成されたWAVのファイル名を入力にして、もう一度反転を実行します。

<a id="add-silence-to-the-ends-of-a-wav"></a>
### WAVの先頭と末尾に無音を追加する

モノラルまたはステレオのPCM16・PCM24の前後に無音フレームを追加します。0を指定した側には追加しません。元のサンプル値、サンプルレート、チャンネル順を保ちます。PCM24の入力には、3バイト格納と、各サンプルの下位1バイトがゼロの32ビットコンテナを使えます。出力は3バイト格納PCM24で、結果には `sampleBits: 24` と、該当する場合は `sourceContainerBits: 32` が入ります。`prefixFrames` から `sourceFrames` フレームを切り出すと、元のサンプル値を取り出せます。

```sh
./example-build/portable_dsp_wav_gain --pad-silence input.wav padded.wav 7 4100
./example-build/portable_dsp_wav_gain --describe-padding
```

```text
input.wav         [source PCM]
padded.wav   [7 silent][source PCM][4100 silent]
```

結果には元のフレーム数、追加した前後のフレーム数、合計が含まれます。先頭に追加したフレーム数から、元の先頭フレームの出力位置（0始まり）が分かります。空の入力を使うと、無音だけのWAVを作れます。

ローカルJSONアダプターには `describe_padding` を送ると入力スキーマを取得できます。ファイルを処理するには、以下のリクエストを送ります。

```json
{"method":"padSilence","arguments":{"source":"input.wav","destination":"padded.wav","prefixFrames":7,"suffixFrames":4100}}
```

MCPでも同じ引数を `portable_dsp_wav_pad_silence` に渡します。結果には新しいファイル名、その中で元の音声が始まるフレーム番号、元のフレーム数が入ります。

<a id="recover-the-original-frames-after-adding-silence"></a>
### 無音を追加したWAVから元のフレームを取り出す

入力には [正規化の実行例](#compare-levels-after-normalization)の4フレームのステレオWAVを作ります。ローカルMCP接続を初期化し、先頭に2フレーム、末尾に1フレームの無音を追加します。

```json
{"name":"portable_dsp_wav_pad_silence","arguments":{"source":"normalize-source.wav","destination":"padded.wav","prefixFrames":2,"suffixFrames":1}}
```

無音追加後のファイル名は `structuredContent.artifact.name`から取得します。切り出しの開始フレームは `audioResult.prefixFrames` 、長さは `audioResult.sourceFrames`に設定します。これで元の音声に含まれていた無音フレームも取り出せます。

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"padded.wav","destination":"restored.wav","startFrame":2,"frameCount":4}}
```

切り出し結果は、無音追加後の7フレームのうちフレーム番号2から始まる4フレームです。取り出したPCMと音声形式を元のWAVと照合します。

```python
import wave

with wave.open("normalize-source.wav", "rb") as source, wave.open("restored.wav", "rb") as restored:
    assert source.getparams()[:4] == restored.getparams()[:4] == (2, 2, 48000, 4)
    assert source.readframes(source.getnframes()) == restored.readframes(restored.getnframes())
```

<a id="invert-the-polarity-of-a-wav"></a>
### WAVの極性を反転する

選択したチャンネルのPCM16・PCM24の符号を反転します。`all` は全チャンネル、`left` と `right` はステレオの片側を指定します。出力はサンプルレート、フレーム数、チャンネル順を保ちます。PCM24は3バイト格納、または各サンプルの下位1バイトがゼロの32ビットコンテナで入力できます。PCM24は3バイト格納で書き出し、結果に `sampleBits: 24` と、該当する場合は `sourceContainerBits: 32` が入ります。

```sh
./example-build/portable_dsp_wav_gain --invert-polarity input.wav inverted.wav right
./example-build/portable_dsp_wav_gain --describe-polarity
```

```text
input.wav      (8192, -32768)   (-8192, 1024)
inverted.wav   (8192,  32767)   (-8192, -1024)
```

PCM16の範囲は正負で非対称です。−32768を反転した結果は上限の32767に収まり、結果にはこのように飽和したサンプル数が入ります。もう一度反転すると、その値は−32767になります。PCM24で同じ操作をすると −8,388,608 → +8,388,607 → −8,388,607 となります。

ローカルJSONアダプターでは `describe_polarity` で入力スキーマを確認できます。次のリクエストは右チャンネルを反転します。

```json
{"method":"invertPolarity","arguments":{"source":"input.wav","destination":"inverted.wav","sourceChannel":"right"}}
```

MCPでは `portable_dsp_wav_invert_polarity` に同じ引数を渡すと、新しいWAVの名前が返ります。 `audioResult.saturatedSamples` には飽和したサンプル数が入ります。

<a id="check-cancellation-after-a-polarity-inversion"></a>
#### 極性を反転して打ち消しを確認する

下の3フレームを含む48 kHzのステレオPCM16 WAVを equal-channels.wav という名前で作ります。右チャンネルを反転して、最初のツールが返したファイル名を次のツールの入力に使います。

```text
equal-channels.wav   (8192, 8192)   (-32768, -32768)   (-1024, -1024)
opposite.wav         (8192,-8192)   (-32768,  32767)   (-1024,  1024)
residual.wav          0             -1                 0
```

```json
{"name":"portable_dsp_wav_invert_polarity","arguments":{"source":"equal-channels.wav","destination":"opposite.wav","sourceChannel":"right"}}
```

```json
{"name":"portable_dsp_wav_downmix","arguments":{"source":"opposite.wav","destination":"residual.wav"}}
```

第1・第3フレームでは左右が打ち消し合います。PCM16の上限に達した第2フレームは左右の和が−1になり、モノラル化で平均値−0.5を丸めると−1が残ります。

<a id="measure-dc-offset-in-a-wav"></a>
### WAVのDCオフセットを測る

DCオフセットは、チャンネルごとの振幅の符号付き平均です。信号の中心が0からどの程度ずれているかを調べるのに使います。PCM16の解析では、サンプル値の合計をフレーム数と32768で割ります。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav --include-dc-offset
./example-build/portable_dsp_wav_gain --inspect input.wav 4094 5 --frames-per-window 2 --include-dc-offset
```

このオプションは `dcOffsetLinear` を `levels`内の各チャンネルに追加します。範囲を指定するとその範囲を、指定を省くとファイル全体を測定します。0フレームの範囲では0を返します。例の区間ごとの値はピークです。

```text
PCM16       -4096      0     8192    16384
linear     -0.125      0    0.250    0.500
mean         0.15625
```

ローカルJSONでは、解析の引数に `includeDcOffset` を指定します。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4094,"frameCount":5,"framesPerWindow":2,"includeDcOffset":true}}
```

MCPでも同じ引数を `portable_dsp_wav_inspect` に渡します。実行ファイルがDCオフセット測定に対応している場合、このオプションが入力スキーマに表示されます。trueを指定すると、各チャンネルの符号付き平均を取得できます。

<a id="measure-dc-offset-across-successive-windows"></a>
#### 区間ごとのDCオフセットを測る

録音のある部分の正の偏りと、別の部分の負の偏りは、範囲全体の平均では打ち消し合うことがあります。区間ごとに測ると、偏りがどこで変わるかを確認できます。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4 5 --frames-per-window 2 --include-dc-offset --include-window-dc-offset
```

```text
File frames   Left samples     Right samples     dcOffsetLinear (Left, Right)
4–5            8192, 8192      -4096, -4096                [0.25, -0.125]
6–7           -8192, -8192      4096, 4096                [-0.25, 0.125]
8                 0                0                      [0, 0]
4–8 (whole range)                                         [0, 0]
```

各区間には、符号付きの平均線形振幅がファイルのチャンネル順に入ります。短い最終区間は実際のフレーム数で計算します。空範囲では区間を返しません。

ローカルJSONまたはMCPでは、framesPerWindow に正の整数を指定し、includeWindowDcOffset を有効にします。includeDcOffset も有効にすると、指定範囲全体の平均も得られます。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4,"frameCount":5,"framesPerWindow":2,"includeDcOffset":true,"includeWindowDcOffset":true}}
```

<a id="center-an-excerpt-with-a-local-dc-offset"></a>
#### DCオフセットのある区間だけを補正する

ローカルMCPサーバーの音声フォルダーに、このステレオWAVを作ります。最初と次の区間ではDCオフセットの符号が逆で、ファイル全体を測ると平均が打ち消し合います。

```python
import struct
import wave

with wave.open("varying-bias.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<10h", 9216, -3072, 7168, -5120, -7168, 5120, -9216, 3072, 0, 0))
```

区間を検査し、左チャンネルのオフセットが正の区間を選びます。開始位置と長さを指定して切り出し、返されたファイル名をDCオフセット除去に渡します。最後に補正後のWAVを検査します。

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"varying-bias.wav","framesPerWindow":2,"includeDcOffset":true,"includeWindowDcOffset":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"varying-bias.wav","destination":"biased-clip.wav","startFrame":0,"frameCount":2}}
{"name":"portable_dsp_wav_remove_dc_offset","arguments":{"source":"biased-clip.wav","destination":"centered-clip.wav"}}
{"name":"portable_dsp_wav_inspect","arguments":{"source":"centered-clip.wav","includeDcOffset":true}}
```

```text
Whole-file DC    [0, 0]
Selected DC      [0.25, -0.125]
Corrected DC     [0, 0]
Corrected PCM16  (1024, 1024), (-1024, -1024)
```

補正後の区間では、波形がゼロを中心に変化し、クリップしたサンプルはありません。元のWAVと補正前の切り出しはそれぞれ別ファイルで残ります。

<a id="count-pcm16-limit-samples-in-a-wav"></a>
### WAVでPCM16の端点に達したサンプルを数える

録音がPCM16の正負の端点に何回達したかを確認できます。端点の値も有効な音声サンプルです。この件数だけで、以前の処理でクリッピングが起きたかは判定できません。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 3 --include-pcm16-limits
```

```text
Frame        0        1        2         -32768 count    32767 count
Left    -32768    32767    32766              1              1
Right        0   -32768   -32767              1              0
```

指定範囲を集計し、範囲を省略するとファイル全体を集計します。結果はファイル内のチャンネル順で並びます。空の範囲では件数はゼロです。各ウィンドウには従来どおりピークが入ります。

```json
[{"negativeSamples":1,"positiveSamples":1},{"negativeSamples":1,"positiveSamples":0}]
```

上の各項目は、対応するチャンネルの `levels[].pcm16Limits` の値です。ローカルJSONアダプターには次のリクエストを送ります。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":3,"includePcm16Limits":true}}
```

MCPのWAV検査にも同じ引数を使います。どちらのアダプターでも旧版の実行ファイルを使うときは、入力スキーマでこのオプションに対応しているか確認してください。

<a id="count-pcm16-endpoint-samples-across-successive-windows"></a>
#### 区間ごとのPCM16端点のサンプルを数える

区間ごとに検査すると、PCM16の端点に達したサンプルがどこに集中するか分かります。件数は保存済みサンプルを数えた値です。端点の値も有効な音声サンプルです。処理によるクリッピングを確認する場合は、その処理の結果を参照します。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 5 --frames-per-window 2 --include-window-pcm16-limits
```

```text
Frames   Left samples       Right samples       Left (−,+)   Right (−,+)
0–1      -32768, 32767      32766, -32768          (1, 1)       (1, 0)
2–3           0, -32767         0, 32767           (0, 0)       (0, 1)
4        -32768             32767                  (1, 0)       (0, 1)
```

各区間のオプション項目 pcm16Limits はファイルのチャンネル順です。各チャンネルで negativeSamples は−32768、positiveSamples は32767の件数です。最後の区間が短い場合は残りのフレームだけを数えます。

ローカルJSONまたはMCPで framesPerWindow に正の整数を指定し、includeWindowPcm16Limits を有効にします。includePcm16Limits も指定すると、選択範囲全体の合計も取得できます。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":5,"framesPerWindow":2,"includeWindowPcm16Limits":true}}
```

<a id="compare-pcm16-endpoints-by-window-after-applying-gain"></a>
#### ゲイン処理前後のPCM16端点を区間ごとに比較する

ローカルMCPの音声フォルダーにこのモノラルWAVを作ります。ゲインを適用し、元のWAVと加工後のWAVを3フレームずつの2区間で比較します。

```python
import struct
import wave

with open("gain-windows.wav", "xb") as file, wave.open(file, "wb") as output:
    output.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<6h", 16384, 0, 0, 20000, -32768, 0))
```

ゲイン処理で返された artifact.name を、比較リクエストの after に渡します。加工前後でPCM16の上下限に達したサンプルの件数と、符号付きの差分が返ります。

```json
{"name":"portable_dsp_wav_gain","arguments":{"source":"gain-windows.wav","destination":"gain-windows-output.wav","linearGain":1.99993896484375}}
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"gain-windows.wav","after":"gain-windows-output.wav","framesPerWindow":3,"includeWindowPcm16Limits":true}}
```

```text
Frames   Input PCM16          Output PCM16          Endpoints (−,+) before → after   Delta
0–2      16384,     0, 0      32767,     0, 0             (0,0) → (0,1)               (0,+1)
3–5      20000, -32768, 0     32767, -32768, 0            (1,0) → (1,1)               (0,+1)
```

ゲイン処理でクリップしたサンプルはファイル全体で2個です。保存したWAVにはPCM16の上下限に達したサンプルが3個あります。最初の区間では、ゲインをかけた16384が32767にちょうど達します。次の区間では、20000と−32768が上下限を超えてクリップされます。

<a id="inspect-before-and-after-applying-gain"></a>
#### ゲイン処理の前後を検査する

両方の件数を比較するため、3フレームのモノラルPCM16 WAVを作り、ローカルのMCP接続を初期化します。

```python
import struct
import wave

with wave.open("gain-limits.wav", "wb") as output:
    output.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<3h", -32768, 16384, 20000))
```

WAVを検査し、ゲインを適用してから、生成されたWAVをもう一度検査します。ゲイン処理が返したファイル名を最後の検査の入力に指定します。

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"gain-limits.wav","includePcm16Limits":true}}
{"name":"portable_dsp_wav_gain","arguments":{"source":"gain-limits.wav","destination":"gain-limits-output.wav","linearGain":1.99993896484375}}
{"name":"portable_dsp_wav_inspect","arguments":{"source":"gain-limits-output.wav","includePcm16Limits":true}}
```

```text
Input sample     After gain and PCM16 conversion    Clipped by gain
     -32768                  -32768                       yes
      16384                   32767                       no
      20000                   32767                       yes
```

入力には端点のサンプルが1個、出力には3個あります。ゲイン処理で実際にクリップしたのは2個です。16384はこの倍率でちょうど32767になるため、クリップされません。

<a id="compare-the-left-and-right-channels-of-a-wav"></a>
### WAVの左右チャンネルを比較する

モノラル化する前に、ステレオPCM16の左右を同じフレーム位置で比較します。測定の対象は指定した範囲全体です。範囲を省略するとファイル全体を対象にします。ウィンドウごとの結果には各区間のピークが入ります。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 2 --include-stereo-similarity
```

```text
Left samples       Right samples      stereoSimilarity
 8192, -8192         8192, -8192             1
 8192, -8192        -8192,  8192            -1
 8192, -8192         8192,  8192             0
 8192, -8192            0,     0          null
```

左右のサンプルをフレームごとに掛け合わせて合計し、左右それぞれのエネルギーの積の平方根で割ります。各チャンネルのエネルギーはサンプル値の二乗和です。DCオフセットを含むサンプル値を使います。

−1に近い値は、似た波形が逆極性になっていて、モノラル化で打ち消し合う可能性を示します。0は測定範囲内の積の合計がゼロであることを示します。モノラル入力、空の範囲、片側が無音のいずれかでは null を返します。

ローカルJSONアダプターに次のリクエストを送ります。MCPの検査ツールにも同じ引数を使います。実行ファイルが対応している場合は、どちらの入力スキーマにもオプションが載ります。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":2,"includeStereoSimilarity":true}}
```

<a id="compare-stereo-similarity-across-successive-windows"></a>
#### 区間ごとにステレオの相似度を調べる

録音の途中で、左右が同じ極性から逆極性に切り替わるかを調べます。各区間では、範囲全体の測定と同じ正規化内積を、ファイル内の同じフレーム位置のサンプルに使います。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 5 5 --frames-per-window 2 --include-stereo-similarity --include-stereo-window-similarity
```

```text
File frames    Left samples     Right samples    stereoSimilarity
5–6            8192, -8192      8192, -8192               1
7–8            8192, -8192     -8192,  8192              -1
9              8192                 0                   null
5–9 (whole range)                                         0
```

各区間のオプション項目 stereoSimilarity は−1から1までです。片側が無音、または入力がモノラルなら null になります。空の範囲には区間がありません。最後の区間は実際に含まれるフレームだけで測定します。

次の検査では範囲全体と区間ごとの値を同時に取得します。ローカルJSONとMCPには同じ引数を指定できます。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeStereoSimilarity":true,"includeStereoWindowSimilarity":true}}
```

<a id="preview-an-opposite-polarity-window-in-mono"></a>
#### 逆極性の区間をモノラルで試聴する

ローカルMCPサーバーの音声フォルダーに、次の5フレームのステレオWAVを作ります。最初の2フレームは左右が同じ波形、次の2フレームは逆極性、最後の1フレームは左だけにサンプル値があります。

```python
import struct
import wave

with wave.open("polarity-change.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<10h", 8192, 8192, -8192, -8192, 8192, -8192, -8192, 8192, 8192, 0))
```

ファイル全体を検査し、相似度が負の区間を見つけます。その区間の開始フレームと長さを指定して切り出し、返されたステレオWAVの名前をモノラル化に渡します。

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"polarity-change.wav","framesPerWindow":2,"includeStereoSimilarity":true,"includeStereoWindowSimilarity":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"polarity-change.wav","destination":"negative-window.wav","startFrame":2,"frameCount":2}}
{"name":"portable_dsp_wav_downmix","arguments":{"source":"negative-window.wav","destination":"mono-preview.wav"}}
```

```text
Similarity, whole file       0
Similarity, by window        [1, -1, null]
Stereo excerpt, PCM16        (8192, -8192), (-8192, 8192)
Mono preview, PCM16          [0, 0]
```

全体の結果には同じ極性と逆極性の両方が反映されます。試聴では、左右を平均すると打ち消し合う2フレームを取り出します。ステレオの切り出しとモノラルの試聴用音声は別ファイルに保存します。

<a id="verify-a-polarity-correction-before-mixing-to-mono"></a>
#### モノラル化する前に極性の補正を確認する

同じ信号を左右にコピーし、右だけを意図的に反転した例です。別の素材では録音時の設定や試聴をもとに、どちらの極性を反転するか判断します。

```python
import struct
import wave

with open("opposed-pair.wav", "xb") as file, wave.open(file, "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<6h", 8192, -8192, -4096, 4096, 0, 0))
```

MCPで右チャンネルを指定して反転し、元のWAVと補正後のWAVを2フレームずつ比較します。反転処理で返る artifact.name を、比較の after と補正後のモノラル化の入力に使います。

```json
{"name":"portable_dsp_wav_invert_polarity","arguments":{"source":"opposed-pair.wav","destination":"aligned-pair.wav","sourceChannel":"right"}}
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"opposed-pair.wav","after":"aligned-pair.wav","framesPerWindow":2,"includeStereoWindowSimilarity":true}}
{"name":"portable_dsp_wav_downmix","arguments":{"source":"opposed-pair.wav","destination":"opposed-mono.wav"}}
{"name":"portable_dsp_wav_downmix","arguments":{"source":"aligned-pair.wav","destination":"aligned-mono.wav"}}
```

```text
File frames    Similarity before    Similarity after    Delta
0–1                    -1                    1             2
2                     null                 null          null

Source WAV          Mono WAV            PCM16 samples
opposed-pair.wav    opposed-mono.wav    [0, 0, 0]
aligned-pair.wav    aligned-mono.wav    [8192, -4096, 0]
```

<a id="measure-mid-and-side-rms-in-a-wav"></a>
### WAVのMid/Side RMSを測る

ステレオを左右の平均でモノラル化したときに残る成分と、左右の差に含まれる成分の大きさを確認できます。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 2 --include-mid-side-rms
```

```text
Left samples       Right samples      midLinear    sideLinear
 8192, -8192          8192, -8192          0.25          0
 8192, -8192         -8192,  8192          0             0.25
    1                    0                 1/65536       1/65536
```

各フレームでMidは左右の和の半分、Sideは左から右を引いた値の半分です。32,768で割って線形振幅にし、PCM16に丸める前の値でRMSを計算します。指定範囲全体について2つの値を返します。

ステレオの範囲が無音または空なら、どちらの値もゼロです。モノラル入力では null を返します。オプション結果の名前は midSideRms です。

ローカルJSONアダプターには次のリクエストを送り、MCPの検査ツールには同じ引数を渡します。実行ファイルが対応している場合にオプションが表示されます。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":2,"includeMidSideRms":true}}
```

<a id="compare-mid-with-the-written-mono-wav"></a>
#### Midと書き出したモノラルWAVを比較する

左右の平均がPCM16で表せる2つの整数のちょうど中間に来る場合を、3フレームで示します。

```python
import struct
import wave

with wave.open("half-step-stereo.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<6h", 1, 0, -1, 0, -32768, 32767))
```

ローカルMCPで原本を検査してモノラル化し、返されたファイル名を使って、書き出されたモノラルWAVを検査します。

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"half-step-stereo.wav","includeMidSideRms":true}}
{"name":"portable_dsp_wav_downmix","arguments":{"source":"half-step-stereo.wav","destination":"half-step-mono.wav"}}
{"name":"portable_dsp_wav_inspect","arguments":{"source":"half-step-mono.wav","includeMidSideRms":true}}
```

```text
Left       Right      Exact average     Written mono sample
    1          0            0.5                  1
   -1          0           -0.5                 -1
-32768      32767           -0.5                 -1
```

MidのRMSは線形振幅で1/65536です。モノラル化では中間値をゼロから遠い整数に丸めるため、書き出したWAVのRMSは1/32768になります。書き出した音声は、モノラルチャンネルのRMSで確認します。

<a id="find-each-channels-peak-frame-within-a-window"></a>
### 区間ごとに各チャンネルのピーク位置を調べる

peakFrames には peakLinear のピークが現れた位置が、ファイル内のチャンネル順に入ります。途中から検査しても、WAVの先頭フレームが0です。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 5 5 --frames-per-window 2 --include-window-peak-frames
```

```text
File frames   Left samples   Right samples    peakFrames (Left, Right)
5–6            8192,-8192       0, 8192               [5, 6]
7–8               0,    0       0,-4096               [null, 8]
9                 0             0                     [null, null]
```

同じチャンネルに絶対振幅が同じゼロ以外のピークが複数ある場合、符号にかかわらず最初のフレームを返します。無音のチャンネルの位置は null です。空範囲では区間を返しません。

ローカルJSONまたはMCPで検査するには、framesPerWindow に正の整数を指定して includeWindowPeakFrames を有効にします。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeWindowPeakFrames":true}}
```

<a id="export-the-audio-around-one-channels-peak"></a>
#### 片チャンネルのピーク前後を書き出す

冒頭5フレームが無音で、続く5フレームで左右のピーク位置が異なるステレオWAVを作ります。フレーム5から8までを検査します。

```python
import struct
import wave

with wave.open("right-peak-source.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(bytes(5 * 4) + struct.pack("<10h", 8192, 0, -8192, 0, 4096, -16384, 2048, 0, 0, 0))
```

右チャンネルの位置は peakFrames の2番目です。そのフレームを基準に、元のWAV内でピークと前後のフレームを切り出します。返されたステレオWAVをチャンネル選択ツールに渡します。

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"right-peak-source.wav","startFrame":5,"frameCount":4,"framesPerWindow":4,"includeWindowPeakFrames":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"right-peak-source.wav","destination":"right-peak-stereo.wav","startFrame":6,"frameCount":3}}
{"name":"portable_dsp_wav_select_channel","arguments":{"source":"right-peak-stereo.wav","destination":"right-peak-mono.wav","sourceChannel":"right"}}
```

```text
Peak positions     [5, 7]
Stereo excerpt     (-8192, 0), (4096, -16384), (2048, 0)
Right channel      [0, -16384, 0]
```

最後のWAVには右チャンネルのサンプルが元の順序で入ります。ステレオの切り出しは別ファイルで残ります。

<a id="measure-per-channel-rms-across-successive-windows"></a>
### 区間ごとのチャンネル別RMSを測る

チャンネル別のRMSで、録音中の信号レベルの変化を確認できます。値は線形振幅で、ファイル内のチャンネル順です。短い最終区間も含め、各区間に実際に入っているフレーム数で計算します。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 2 5 --frames-per-window 2 --include-window-rms
```

```text
File frames   Left samples      Right samples       rmsLinear (Left, Right)
2–3           8192, -8192            0, 0                 [0.25, 0]
4–5              0, 0            16384, 0                 [0, 0.5 / sqrt(2)]
6               -1                  1                     [1/32768, 1/32768]
```

モノラルとステレオのPCM16 WAVに対応します。同じ結果から、ファイル全体または指定範囲全体のレベルも取得できます。空範囲では区間を返しません。

ローカルJSONまたはMCPでは、framesPerWindow に正の整数を指定し、includeWindowRms を有効にします。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeWindowRms":true}}
```

<a id="extract-the-window-with-the-highest-channel-rms"></a>
#### チャンネルのRMSが最も高い区間を切り出す

ローカルMCPの音声フォルダーにこのステレオWAVを作ります。最初の区間には一瞬のピークがあり、次の区間にはそれより小さいピークの音が3フレーム続きます。

```python
import struct
import wave

with wave.open("impulse-and-sustain.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<12h", 16384, 0, 0, 0, 0, 0, 12288, 2048, -12288, -2048, 12288, 2048))
```

MCPでファイルを検査して、各区間の左チャンネルのRMSを比較します。左チャンネルには各チャンネル配列の最初の値を使います。選んだ区間の開始位置と実際のフレーム数を切り出しに渡します。

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"impulse-and-sustain.wav","framesPerWindow":3,"includeWindowRms":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"impulse-and-sustain.wav","destination":"sustained.wav","startFrame":3,"frameCount":3}}
```

```text
Source frames    Left peak    Left RMS
0–2                0.5         0.5 / sqrt(3)
3–5                0.375       0.375
```

2番目の区間のRMSが高く、sustained.wav に書き出されます。その3フレームの左右両チャンネルをコピーします。

<a id="measure-mid-and-side-peaks-in-a-wav"></a>
<a id="measure-per-channel-crest-factor"></a>
### チャンネルごとにクレストファクターを測る

クレストファクターは、同じ区間のピーク値をRMSで割った比です。無音や長さ0の区間は `null` を返します。`includeCrestFactor` は `levels` の各チャンネルに `crestFactorLinear` を追加します。`includeWindowCrestFactor` は各ウィンドウにチャンネル順の配列を返します。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav --frames-per-window 2 --include-crest-factor --include-window-crest-factor
```

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"input.wav","includeCrestFactor":true,"framesPerWindow":2,"includeWindowCrestFactor":true}}
```

<a id="compare-crest-factor-before-and-after-processing"></a>
### 処理前後のクレストファクターを比較する

処理前後のWAVを同じフレーム範囲とウィンドウ長で比較します。差分は処理後の比から処理前の比を引いた値です。片方が無音なら差分は `null` です。24576、8192、0、0の4サンプルでは、ゲインを半分にしても比は約1.8974のままです。ゲインを2倍にして最初のサンプルが32767でクリップすると、比は約1.7888に下がります。

```sh
./example-build/portable_dsp_wav_gain --inspect before.wav --frames-per-window 2 --include-crest-factor --include-window-crest-factor > before.json
./example-build/portable_dsp_wav_gain --inspect after.wav --frames-per-window 2 --include-crest-factor --include-window-crest-factor > after.json
python examples/standalone/wav_preview.py before.json crest-delta.json --compare after.json --format json --include-crest-factor --include-window-crest-factor
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"before.wav","after":"after.wav","framesPerWindow":2,"includeCrestFactor":true,"includeWindowCrestFactor":true}}
```

### WAVのMid/Sideピークを測る

左右の平均であるMidと、左右の差に由来するSideに、一瞬だけ大きな振幅があるかを調べます。短い音では、同じ区間でピークが高くてもRMSが低いことがあります。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 3 --include-mid-side-peak --include-mid-side-rms
```

```text
Frame    Left     Right       Mid amplitude    Side amplitude
  0      8192      8192           0.25               0
  1      4096     -4096           0                  0.125
  2         0         0           0                  0
Peak                              0.25               0.125
```

オプション結果の midSidePeak は、PCM16へ丸める前の指定範囲から、MidとSideそれぞれの線形振幅の絶対値の最大を返します。2つのピークが出るフレームは別々の場合があります。ステレオの無音または空範囲では両方ゼロ、モノラル入力では null を返します。

次のローカルJSONリクエストでは、ピークとRMSを同時に取得します。MCPの検査ツールにこのオプションが表示されていれば、同じ引数を使えます。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":3,"includeMidSidePeak":true,"includeMidSideRms":true}}
```

<a id="measure-mid-and-side-peaks-across-successive-windows"></a>
#### 区間ごとのMid/Sideピークを測る

区間ごとにMidとSideのピークを調べると、ステレオの成分が時間とともにどう変わるか分かります。最初の区間は指定した開始フレームから始まります。残りが指定した区間幅より短い場合、最後の区間には実際のフレーム数が入ります。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 5 5 --frames-per-window 2 --include-mid-side-window-peaks
```

```text
Frames in the file   Left samples   Right samples    Mid peak    Side peak
5–6                  8192, 0         8192, 0           0.25        0
7–8                  4096, 0        -4096, 0           0           0.125
9                       1                0             1/65536     1/65536
```

各区間のオプション項目 midSidePeak は、PCM16へ丸める前のMidとSideそれぞれの最大絶対振幅です。モノラルの区間では null、範囲が空なら windows は空配列です。

ローカルJSONまたはMCPで検査するには、includeMidSideWindowPeaks を有効にして framesPerWindow に正の整数を指定します。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowPeaks":true}}
```

<a id="measure-mid-and-side-rms-across-successive-windows"></a>
#### 区間ごとのMid/Side RMSを測る

同じ区間のピークとRMSを比較すると、瞬間的なピークと持続する音を区別できます。最後の区間が短い場合も、RMSはその区間に実際に含まれるフレーム数で計算します。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4 5 --frames-per-window 2 --include-mid-side-window-peaks --include-mid-side-window-rms
```

```text
Frames   Left samples   Right samples    Side samples      Side peak    Side RMS
4–5      8192, 8192     -8192, -8192      0.25, 0.25        0.25         0.25
6–7      8192, 0        -8192, 0          0.25, 0           0.25         0.25 / sqrt(2)
8          -1               0           -1/65536           1/65536      1/65536
```

区間ごとのオプション項目 midSideRms は、PCM16に丸める前の線形振幅を返します。モノラル区間では null、空の範囲では区間がありません。

ローカルJSONまたはMCPで、両方を一度に取得できます。framesPerWindow に正の整数を指定します。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowPeaks":true,"includeMidSideWindowRms":true}}
```

<a id="open-an-excerpt-around-the-strongest-side-peak"></a>
#### Sideピークが最も強い箇所を切り出す

10フレームのステレオWAVを作ります。最初の5フレームは無音です。この例では残りを3フレームと2フレームの2区間に分けて検査します。

```python
import struct
import wave

with wave.open("window-to-clip.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(bytes(5 * 4) + struct.pack("<10h", 8192, 8192, 0, 0, 4096, -4096, 2048, 2048, 16384, -16384))
```

ローカルMCPで範囲を検査し、Sideピークが最も大きい区間を選びます。その区間を再検査して正確なフレームを取得し、ファイル範囲内でピークと隣接フレームを切り出します。区間が空か、ピーク位置が null の場合は省きます。

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"window-to-clip.wav","startFrame":5,"frameCount":5,"framesPerWindow":3,"includeMidSideWindowPeaks":true}}
{"name":"portable_dsp_wav_inspect","arguments":{"source":"window-to-clip.wav","startFrame":8,"frameCount":2,"includeMidSidePeakFrames":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"window-to-clip.wav","destination":"loud-side.wav","startFrame":8,"frameCount":2}}
```

```text
Scan             [5, 8) Side peak 0.125  |  [8, 10) Side peak 0.5
Inspect [8, 10)                             sideFrame = 9
Extract [8, 10)                             (2048, 2048), (16384, -16384)
```

第2区間はフレーム8から始まり、ピークはフレーム9にあります。出力にはピークの直前のフレームが含まれます。ファイルはピークの直後で終わります。

<a id="find-the-first-frame-of-each-mid-and-side-peak"></a>
#### MidとSideのピークが最初に現れるフレームを調べる

ピーク付近の短い区間を開くときに、フレーム位置を使います。途中から検査するときも、ファイル先頭のフレームを0とします。正負にかかわらず、ゼロ以外の同じ大きさが複数あれば、最初のフレームを返します。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 480 3 --include-mid-side-peak-frames
```

```text
File frame      Left      Right      Mid amplitude    Side amplitude
   480          8192       8192          0.25              0
   481         -8192      -8192         -0.25              0
   482          4096      -4096          0                 0.125
```

```json
{"midSidePeakFrames":{"midFrame":480,"sideFrame":482}}
```

位置だけを指定して取得できます。無音の成分の位置は null です。ステレオの空範囲は両方の位置が null、モノラル入力では結果全体が null になります。

このリクエストをローカルJSONアダプターに送るか、同じ引数をMCPの検査ツールに渡します。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":480,"frameCount":3,"includeMidSidePeakFrames":true}}
```

<a id="extract-audio-around-a-mid-or-side-peak"></a>
#### MidまたはSideのピーク前後を切り出す

先頭フレームにMidのピーク、末尾フレームにSideのピークがある6フレームのステレオWAVを作ります。ローカルMCPサーバーに設定した音声フォルダーを使います。

```python
import struct
import wave

with wave.open("edge-peaks.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<12h", 8192, 8192, 0, 0, 1024, 1024, -256, 256, 0, 0, 16384, -16384))
```

ファイル全体を検査します。結果にはピーク位置の0と5、全体のフレーム数6が返ります。

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"edge-peaks.wav","includeMidSidePeakFrames":true}}
```

ピークの前後1フレームを含めるには、開始位置と、範囲に含めない終了位置を次のように求めます。ファイル全体のフレーム数を使います。選択範囲を検査した場合は、結果にある元ファイルのフレーム数を使います。ピーク位置が null の場合は切り出しを省きます。

```python
start = max(0, peak_frame - 1)
end = min(source_frames, peak_frame + 2)
frame_count = end - start
```

以下のリクエストは、それぞれ別のステレオWAVを作ります。どちらも前後の片方がファイル範囲外なので、出力は2フレームです。

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"edge-peaks.wav","destination":"mid-peak.wav","startFrame":0,"frameCount":2}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"edge-peaks.wav","destination":"side-peak.wav","startFrame":4,"frameCount":2}}
```

```text
File frame       0       1       2       3       4       5
Mid peak         ^
Side peak                                                ^
mid-peak.wav     [-------]
side-peak.wav                                    [-------]
```

<a id="center-a-wav-around-zero"></a>
### WAVのDCオフセットを補正する

モノラルまたはステレオのPCM16・PCM24で、各チャンネルの平均値を差し引いてDCオフセットを補正します。PCM24は3バイト格納、または下位1バイトがゼロの32ビットコンテナで入力できます。24有効ビットのサンプル値で補正し、元のサンプルレートとフレーム数で3バイト格納PCM24を書き出します。結果には `sampleBits: 24` と、該当する場合は `sourceContainerBits: 32` が入ります。

```sh
./example-build/portable_dsp_wav_gain --remove-dc-offset input.wav centered.wav
./example-build/portable_dsp_wav_gain --describe-dc-removal
```

補正後の値を整数に丸めます。ちょうど中間の値は0から遠い方に丸めます。下の例では、補正前のサンプルの平均は2.5です。

```text
PCM16          1     2     3     4
− mean      -1.5  -0.5   0.5   1.5
output        -2    -1     1     2
```

丸めたサンプルが入力ビット深度の範囲を超える場合、近い方の上限または下限に収め、クリップしたサンプルとして数えます。結果にはチャンネルごとの補正前後の実測値が入ります。丸めやクリッピングによってオフセットが残る場合があります。

ローカルJSONアダプターには `describe_dc_removal` を送ると入力スキーマを取得できます。ファイルを処理するには、以下のリクエストを送ります。

```json
{"method":"removeDcOffset","arguments":{"source":"input.wav","destination":"centered.wav"}}
```

ローカルMCPサーバーは `portable_dsp_wav_remove_dc_offset` を、実行ファイルが対応している場合に公開します。生成したファイル名は `artifact.name`に入ります。 `audioResult` には `sourceDcOffsetLinear` そして、 `outputDcOffsetLinear` がチャンネル順で記録され、さらに `clippedSamples` に全チャンネルのクリップ数が入ります。補正後の値を再測定するには、生成したファイル名をWAV解析ツールに渡します。

<a id="trim-quiet-audio-from-the-ends-of-a-wav"></a>
### WAVの先頭と末尾から小さな音を取り除く

CLIとMCPは、有効24ビットを32ビットコンテナに格納し、各サンプルの下位1バイトがゼロのWAVE_FORMAT_EXTENSIBLEを直接読み込めます。しきい値との比較には24有効ビットのサンプル値を使い、残した範囲を3バイト格納のPCM24として書き出します。結果には `sampleBits: 24` と `sourceContainerBits: 32` が入り、`startFrame` は元のWAVでの開始位置を示します。

線形振幅のしきい値を0から1で指定します。いずれかのチャンネルの絶対振幅がしきい値を超える最初と最後のフレームを探し、その両端を含む範囲のPCMを新しいWAVにコピーします。範囲内の小さな音は保持されます。PCM16と1サンプル3バイトのPCM24に対応し、出力でも元のビット深度を保ちます。PCM24の結果には `sampleBits: 24` が入ります。後続の加工で元のタイムライン上の位置を記録する場合は、0始まりの `startFrame` を使います。

```sh
./example-build/portable_dsp_wav_gain --trim input.wav trimmed.wav 0.125
./example-build/portable_dsp_wav_gain --describe-trim
```

```text
frame        4094   4095   4096   4097   4098
linear peak  .125   .250   .125   .500   .125
             trim   keep   keep   keep   trim
```

この例では開始フレーム番号が4095、長さが3フレームと報告されます。元のサンプルレートとチャンネル数を引き継ぎます。すべてのフレームがしきい値以下の場合、出力は0フレームで、開始フレーム番号は元のフレーム数と同じになります。

ローカルJSONアダプターには `describe_trim` を送ると入力スキーマを取得できます。ファイルを処理するには、以下のリクエストを送ります。

```json
{"method":"trim","arguments":{"source":"input.wav","destination":"trimmed.wav","thresholdLinear":0.125}}
```

MCPでも同じ引数を `portable_dsp_wav_trim` に渡します。結果には出力WAVのファイル名、元のWAV内の開始フレーム番号（0始まり）、変換前後のフレーム数が含まれます。0フレームの結果もWAVとして解析ツールに渡せます。

<a id="fade-a-trimmed-clip-and-keep-its-source-position"></a>
### トリム後にフェードをかけて元の位置を記録する

設定した音声フォルダーに、以下の9フレームのステレオPCM16 WAVを作ります。2つの出力ファイルにはそれぞれ未使用の名前を指定します。

```python
import struct
import wave

samples = (0, 0, -4096, 4096, 8192, -8192, -8192, 4096, 0, 0,
           16384, 4096, 0, -8192, 4096, 0, 0, 0)
with wave.open("trim-fade-source.wav", "wb") as output:
    output.setparams((2, 2, 44100, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<18h", *samples))
```

ローカルMCP接続を初期化したら、先頭と末尾からしきい値以下のフレームを2つずつ取り除きます。

```json
{"name":"portable_dsp_wav_trim","arguments":{"source":"trim-fade-source.wav","destination":"trimmed.wav","thresholdLinear":0.125}}
```

処理後のクリップを元のタイムラインに配置するには、返された開始フレーム番号とフレーム数をアプリで記録します。この例では出力のフレーム0が元のフレーム2に対応し、元のフレーム7の直前までがクリップの範囲です。

返されたWAVファイル名をフェードの入力にします。指定したフェードが残りの5フレームに収まることを確認します。両端を3フレームずつにすると重なってエラーになります。

```json
{"name":"portable_dsp_wav_fade","arguments":{"source":"trimmed.wav","destination":"faded-trim.wav","fadeInFrames":3,"fadeOutFrames":2}}
```

フェードは5フレームをゲイン0、0.5、1、1、0で書き出します。元のフレームとの対応は、最終出力の各フレームにも適用できます。

<a id="measure-the-mono-wav-after-conversion"></a>
### 変換後のモノラルWAVのレベルを測る

入力には [正規化の実行例](#compare-levels-after-normalization)の4フレームのステレオWAVを使います。ローカルMCP接続を初期化したら、次の呼び出しで新しいモノラルWAVに変換します。

```json
{"name":"portable_dsp_wav_downmix","arguments":{"source":"normalize-source.wav","destination":"mono.wav"}}
```

生成したファイル名は `structuredContent.artifact.name` から取得し、解析の入力に指定します。次の呼び出しでは2フレームごとのピークと、ファイル全体のRMSを取得します。

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"mono.wav","framesPerWindow":2}}
```

出力は1チャンネルです。最初の2フレームのピークは0.25で、残りの2フレームは無音です。ファイル全体のRMSは約0.1768です。解析では新しいファイルは作成されません。

<a id="apply-gain-to-a-block"></a>
## ブロックにゲインを適用

```cpp
#include <portable_dsp/gain.hpp>

float samples[] = {0.5f, -0.5f, 1.0f, -1.0f};
const bool applied = portable_dsp::process_gain(samples, 4, 0.5f);
```

各サンプルに同じ線形ゲインを掛け、元のバッファーに書き戻します。個数はサンプル単位です。チャンネル別のバッファーを使う場合はチャンネルごとに呼び出します。ゲインが非有限値の場合、またはサンプル数が正でバッファーがnullの場合は、書き込み前にfalseを返します。有限の入力を渡し、結果が有限になるゲインを選んでください。処理は状態を持たず、メモリー確保、クリップ、ゲインのスムージングを行いません。

<a id="change-gain-at-a-frame-within-a-block"></a>
## 指定フレームでゲインを変更する

```cpp
#include <portable_dsp/gain.hpp>

float gain = 1.0f;
float stereo[] = {1.0f, -1.0f, 0.5f, -0.5f};
const portable_dsp::GainEvent change{1, 0.5f};
if (!portable_dsp::process_gain_events(stereo, 2, 2, &change, 1, gain)) {
    return 1;
}
// stereo: (1, -1) | (0.25, -0.25). Next block starts with gain 0.5.
```

```mermaid
flowchart LR
    A["(1, −1) | (0.5, −0.5)"] --> B["×1.0 | ×0.5"] --> C["(1, −1) | (0.25, −0.25)"]
```

オフセットはブロックの先頭を0とするフレーム位置です。指定したフレームから全チャンネルに新しい値を適用します。イベントはオフセットの昇順で渡し、同じ位置のイベントは重複させません。ブロック境界の変更は次のブロックのオフセット0に置き、前の呼び出しで更新されたゲインの状態を引き継ぎます。

書き込む前にイベント列全体を検査します。オフセットが重複または範囲外の場合や、ゲインが非有限値の場合は、バッファーとゲインの状態を変更しません。空のブロックにはイベントを渡せません。イベント列、ゲインの状態、音声バッファーには別々のメモリを使います。設定値は即座に切り替わり、スムージングとメモリ割り当ては行いません。有限のサンプルを渡し、出力も有限になるゲインを選んでください。

<a id="ramp-gain-across-block-boundaries"></a>
## ブロックをまたいでゲインを滑らかに変える

```cpp
#include <portable_dsp/gain.hpp>

portable_dsp::GainSmoother smoother;
float stereo[] = {1.0f, -1.0f, 1.0f, -1.0f};
const portable_dsp::GainRampEvent fade{0, 0.0f, 4};
if (!smoother.process(stereo, 2, 2, &fade, 1)) {
    return 1;
}
// The gain applied to these two frames is 0.75, then 0.5.
// The same instance applies 0.25 and 0 to the next two frames.
```

```mermaid
flowchart LR
    A["1.0"] --> B["0.75 | 0.5"] --> C["0.25 | 0.0"]
```

ランプは前のフレームのゲインから目標値まで、線形振幅で変化します。イベントがあるフレームで最初の一段階を進み、ランプの最後のフレームで目標値を適用します。変化の途中に新しいイベントが来ると、直前のフレームで適用した値から新しい変化を始めます。ランプ長が0なら即座に目標値を適用します。

ストリームごとに1つのスムーサーを使い、ブロックをまたいで保持します。イベントはブロック先頭を0とするフレーム位置の昇順で、重複なく渡します。境界上のイベントは次のブロックのオフセット0に置きます。空のブロックでは進行しません。リセットすると変化を取り消し、次のフレームのゲインを設定します。処理はメモリを割り当てず、書き込む前に全イベントを検査します。

<a id="map-scheduled-gain-to-audio-blocks"></a>
## 予定したゲイン変更を音声ブロックに割り当てる

```cpp
#include <portable_dsp/gain_timeline.hpp>

portable_dsp::GainTimeline timeline;
const portable_dsp::GainPoint points[] = {{100, 0.5f, 0}, {102, 1.0f, 2}};
if (!timeline.set_points(points, 2)) {
    return 1;
}
portable_dsp::GainRampEvent events[2]{};
const auto block = timeline.events_for_block(102, 2, events, 2);
if (block.status != portable_dsp::GainBlockStatus::ok) {
    return 2;
}
// One event at offset zero, with a target of 1.0 and a two-frame ramp.
```

```mermaid
flowchart LR
    A["100 → 0.5 | 102 → 1.0"] --> B["[100, 102) → offset 0 · gain 0.5"]
    A --> C["[102, 104) → offset 0 · gain 1.0"]
```

音声コールバックの外で、フレーム位置が重複しない昇順の予定点を登録します。位置はホストの同じクロック上の絶対フレーム番号で、符号なし64ビット整数を使います。各呼び出しはブロックの先頭を含む範囲内の点を取り出します。ブロックの終端と同じ位置にある点は次のブロックに入ります。

書き出したイベントをスムーサーに渡します。この処理ではメモリを確保しません。容量が不足すると必要なイベント数を返し、出力配列は変更しません。容量を増やして同じブロックを再試行できます。出力ポインタをnull、容量を0にすると、必要な数を調べられます。

予定表の差し替えとブロックの取得は、重ならないようホスト側で同期します。同じブロックの再取得や順序を変えた取得も可能です。ブロックの最終フレームが64ビットの範囲を超える場合は引数エラーを返します。

<a id="restore-gain-after-a-seek"></a>
## シーク後のゲインを復元する

```cpp
portable_dsp::GainTimeline timeline;
portable_dsp::GainSmoother smoother;
const portable_dsp::GainPoint fade{100, 0.0f, 4};
if (!timeline.set_points(&fade, 1) || !timeline.restore_before(102, 1.0f, smoother)) {
    return 1;
}
float block[] = {1.0f, 1.0f};
portable_dsp::GainRampEvent events[1]{};
const auto query = timeline.events_for_block(102, 2, events, 1);
if (query.status != portable_dsp::GainBlockStatus::ok ||
    !smoother.process(block, 2, 1, events, query.event_count)) {
    return 2;
}
// block: 0.25, 0.0, as in continuous playback.
```

```mermaid
flowchart LR
    A["100: 0.75"] --> B["101: 0.5"] --> C["102: 0.25"] --> D["103: 0.0"]
    Seek["restore_before(102)"] --> C
```

再生する最初のフレームの直前まで、フレーム0より前に有効だったゲインを初期値として復元します。シーク先と同じ位置のイベントは、通常どおりブロックの取得時に渡ります。復元ではそれより前のゲイン変更点を処理し、変更点の間は音声を再生せずに飛ばします。音声コールバックの外で実行し、予定表の変更とスムーサーへのアクセスは再生処理と同期させます。復元の対象はゲインのスムーサーです。

<a id="delay-a-stream-across-blocks"></a>
## ブロックをまたいで音声を遅らせる

```cpp
#include <portable_dsp/delay.hpp>

portable_dsp::Delay delay;
if (!delay.prepare({48000.0, 256, 2}, 1)) {
    return 1;
}
float block[] = {0.5f, -0.5f, 1.0f, -1.0f};
if (!delay.process(block, 2)) {
    return 2;
}
// The two output frames are (0, 0) and (0.5, -0.5).
delay.reset();
```

```mermaid
flowchart LR
    A["(0.5, −0.5) | (1, −1)"] --> B["Delay · 1 frame"] --> C["(0, 0) | (0.5, −0.5)"]
```

ストリームごとにインスタンスを作り、音声コールバックの外で準備します。サンプルレートはHz、最大ブロック長はフレーム単位で渡し、チャンネル数も指定します。最後の引数は整数フレームで指定する遅延量です。準備では履歴のメモリを確保し、無音で初期化します。設定が不正ならfalseを返し、確保に失敗すると例外が伝わります。どちらの場合も既存の設定と履歴は維持されます。

チャンネルを交互に格納したFloat32フレームを、そのバッファー上で処理します。履歴は呼び出しをまたいで残るので、同じ入力ならブロックの分割が違っても出力は一致します。先頭は無音です。処理中のメモリ確保はありません。準備前の呼び出し、上限を超えるブロック、長さが正でバッファーがnullの場合は、バッファーや履歴を変更せずfalseを返します。準備済みなら空のnullブロックも渡せます。

リセットは履歴を無音にし、設定は維持します。音声コールバックの外でリセットし、同じインスタンスへのアクセスは直列化します。遅延の末尾を取り出すにはホストがゼロを入力し、遅延後の信号をどこに送るかもホストが決めます。

<a id="process-separate-channel-buffers"></a>
## チャンネルごとに分かれたバッファーを処理する

```cpp
#include <portable_dsp/gain.hpp>

portable_dsp::GainSmoother smoother;
float left[] = {1.0f, 1.0f};
float right[] = {-1.0f, -1.0f};
float* channels[] = {left, right};
const portable_dsp::GainRampEvent fade{0, 0.0f, 2};
if (!smoother.process_planar(channels, 2, 2, &fade, 1)) {
    return 1;
}
// left: {0.5, 0.0}; right: {-0.5, 0.0}
```

```mermaid
flowchart LR
    L["L · 1 | 1"] --> G["process_planar"] --> LO["L · 0.5 | 0"]
    R["R · −1 | −1"] --> G --> RO["R · −0.5 | 0"]
```

チャンネルごとに書き込み可能なFloat32配列を1つ渡します。各配列のフレーム数は同じにし、メモリ領域は重ねないでください。空でないブロックにnullのチャンネルポインタがある場合は、音声や処理状態を変更する前に失敗します。長さが0のブロックではチャンネル配列をnullにできます。

Gain SmootherとDelayのインプレース処理では、同じバッファーや一部が重なるバッファーを複数チャンネルに渡すと、音声、ランプ状態、ディレイ履歴を更新する前に拒否します。

スムーサーとディレイは、バッファーの並べ方を切り替えても処理状態を引き継ぎます。ブロック間で並べ方を切り替える場合は、チャンネルの順番をそろえてください。ディレイのチャンネル数は準備時の設定と一致させます。音声の並べ替えやメモリの確保を行わず、渡された配列の上で処理します。

<a id="write-to-separate-output-buffers"></a>
## 別の出力バッファーに書き込む

```cpp
#include <portable_dsp/gain.hpp>

portable_dsp::GainSmoother smoother;
const float dry[] = {1.0f, -1.0f};
float wet[2]{};
const float* inputs[] = {dry};
float* outputs[] = {wet};
const portable_dsp::GainRampEvent fade{0, 0.0f, 2};
if (!smoother.process_planar(inputs, outputs, 2, 1, &fade, 1)) {
    return 1;
}
// dry: {1.0, -1.0}; wet: {0.5, 0.0}
```

```mermaid
flowchart LR
    A["dry · 1 | −1"] --> B["process_planar"] --> C["wet · 0.5 | 0"]
```

ゲインスムーサーとディレイの両方に、入力用と出力用のチャンネルポインタ配列を渡せます。各ポインタは指定したフレーム数のバッファーを参照します。同じチャンネルの入出力は同じバッファーでもよく、1ブロック内でインプレース処理と別出力を混在させられます。入出力の一部だけが重なる場合や、別チャンネルを参照する場合は拒否します。出力チャンネル同士は互いに重ならないようにしてください。

ポインタ配列やイベント列は音声データと別の領域に置きます。書き込みや処理状態の更新の前に入力を検査します。出力と分かれた入力サンプルは変更せず、処理中にメモリを割り当てません。空のブロックではポインタ配列をnullにできます。

<a id="build-the-optional-clap-gain-effect"></a>
## 任意のCLAPゲインエフェクトをビルドする

上の手順で先にコアをビルドしてインストールします。CLAPサンプルは別のCMakeプロジェクトで、公式CLAPヘッダーとインストール済みPortable DSPを使います。検証したヘッダーのタグは [CLAP 1.2.7](https://github.com/free-audio/clap/tree/1.2.7).

CLAPサンプルを別の作業フォルダーにコピーするときは、参照ホストの試験が使う `examples/common` も同じ階層に置きます。

```sh
git clone --depth 1 --branch 1.2.7 https://github.com/free-audio/clap.git clap-sdk
cmake -S examples/clap -B clap-build -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_PREFIX_PATH="$PWD/install" -DCLAP_INCLUDE_DIR="$PWD/clap-sdk/include"
cmake --build clap-build --config Release
ctest --test-dir clap-build -C Release --output-on-failure
```

CLAP参照ホストで共通のステレオ処理チェーンを再現できる。読み込んだモジュールからGainのパラメーターIDを取得し、フレーム位置を指定してオートメーションを渡す。プラグインの出力は、ホスト側でインストール済みPortable DSPのローパスとディレイに通す。44.1・48・96 kHzと1・3・7・16フレームのブロック分割で、同じ期待波形とリセット後の無音を照合する。独立DAWとオーディオデバイスのタイミングは個別に検証する。

```sh
ctest --test-dir clap-build -C Release -R "^portable_dsp_clap_planar_chain_host$" --output-on-failure
```

<a id="check-a-traced-planar-chain-in-a-host"></a>

### トランスポート位置で平面DSPチェーンの収録を照合する

トレースを有効にしてビルドすると、同じステレオのローパスとディレイを収録用CLAPで実行できる。検証ツールはホストのタイムライン上のフレーム0を基準に、48 kHzの96,000ステレオフレームを照合する。コールバックの処理時間とPCMの許容誤差は別々に報告する。DAWでは生成したWAVをフレーム0に置き、収録用CLAPを挿してシークせずに2秒以上再生する。プラグインを閉じるか無効化するとトレースが書き出される。

`PORTABLE_DSP_CLAP_NOTE_TRACE=ON` でビルドし、`PYTHONPATH` に `sdk/python/src` を指定する。空の収録先を作り、同じ環境変数を使って参照ホストまたはDAWを起動する。

```sh
python examples/sdk/check-planar-chain-callback.py --prepare FIXTURE
export OSTF_CLAP_PREPARED_GAIN_STEPS=FIXTURE/gain-steps.txt
export OSTF_CLAP_NOTE_TRACE_DIR=CAPTURE
export OSTF_CLAP_CALLBACK_TIMING=1 OSTF_CLAP_CALLBACK_PCM=1
CLAP_BUILD/portable_dsp_clap_test CLAP_BUILD/portable_dsp_planar_chain_clap_fixture.clap --planar-chain-transport
python examples/sdk/check-planar-chain-callback.py --capture TRACE.json PCM.f32
```

SDKリポジトリ全体からサンプルをビルドする場合、CTestで入力生成からコールバック収録、波形比較までを実行できる。`CLAP_VALIDATOR_EXECUTABLE` を指定すると第三者のCLAP検証も登録される。

```sh
ctest --test-dir clap-build -C Debug -R "portable_dsp_clap_planar_chain_(transport|validator)" --output-on-failure
```

WindowsのMinGWビルドでは、コンパイラーのランタイムをCLAPモジュールに静的リンクします。ホストの `PATH` にコンパイラーのDLLがなくても読み込めます。バイナリーを配布する場合は、ツールチェーンのランタイムに適用されるライセンス通知も含めてください。

MinGWでビルドした参照ホストも、コンパイラーのランタイムを静的リンクします。CTestは、参照ホストと独立バリデーターの実行時に `PATH` をWindowsのシステムディレクトリだけに限定します。バリデーターは絶対パスで指定します。

テストホストはビルド済みモジュールを読み込み、ステレオFloat32の処理、別々の入出力、インプレース処理を確認します。Gainパラメーターは線形振幅です。オートメーションは指定フレームに適用され、同じフレームに複数の変更があると最後の値を使います。

プレビューにはゲインパラメーター1つとステレオの音声ポートがあります。DAWでの検証と専用画面は後続工程です。モジュールを配布する場合は、Portable DSPとCLAP SDKのMITライセンス通知を含めてください。

<a id="save-and-restore-the-clap-gain"></a>
## CLAPゲインを保存・復元する

CLAPの状態拡張は現在のゲインを保存し、ホストがプロジェクトを再読込したときやインスタンスを複製したときに復元します。読込に成功するとホストのゲイン表示が更新され、次の音声ブロックの先頭から復元値を使います。そのブロック内では、ホストのオートメーションでさらに値を変更できます。

プレビューは12バイトのレコードを使います。識別子と版に続けて、線形振幅をリトルエンディアンのIEEE Float32で保存します。テストホストは数バイトずつの読込と書き込みを検証します。未対応の版、不正ゲイン、途中で切れたレコード、末尾の余分なバイトは現在のゲインを変更する前に拒否します。

テストホストは処理中のオーディオブロックを一時停止し、メインスレッドで保存済みのゲインを読み直してから、そのブロックを再開します。処理中だったオートメーションはそのブロックに適用され、復元したゲインは次のブロックの先頭から反映されます。

```text
0..3   PDSG
4      1
5..7   00 00 00
8..11  gain as Float32 LE
```

<a name="clap-lookahead-limiter"></a>

<a id="report-lookahead-latency-to-a-clap-host"></a>
## CLAPホストに先読み遅延を通知する

同じビルドで独立したステレオFloat32エフェクト `portable_dsp_limiter_clap.clap` も生成します。プレビューのサンプル上限は0 dBFS、先読みは1 msをフレーム単位で切り上げ、リリースは10 msです。稼働中はこれらの設定を固定します。

| サンプルレート | 先読み |
| ---: | ---: |
| 48 kHz | 48 フレーム |
| 44.1 kHz | 45 フレーム |

有効化時にPortable DSPを準備し、`clap.latency.get` で遅延を返します。遅延が変わったときはホストの `changed` を呼びます。ホストは通知されたフレーム数で他トラックの位置を合わせられます。Windowsのテストホストで通知とステレオ出力位置、リセットを確認しました。clap-validator 0.4.1は18件通過、26件スキップ、失敗・警告とも0件でした。制作で使うDAWとリアルタイム性能は未検証です。 [リミッターモジュールのソース](../../../../../sdk/portable-dsp/examples/clap/limiter_plugin.cpp)

参照ホストは、48 kHzと44.1 kHzで同じステレオ入力を64フレームずつ3回、または不揃いな長さで9回に分けて処理します。先読みが有効な状態で、入出力が別々の場合と同じバッファーを使う場合の両方で、出力がサンプル単位で一致することを照合します。

x86-64版のCLAPリミッターは、音声処理中にFloat32の非正規化数をゼロとして扱います。処理が成功しても失敗しても、ホストのスレッドの浮動小数点設定を復元します。この処理はCLAPアダプター内に限定されます。Windowsでは正負の微小サンプルが遅延後も無音であり、無限大を拒否した場合も設定が復元されることを確認しました。

<a id="clap-sidechain-compressor"></a>

<a id="try-the-optional-clap-sidechain-compressor"></a>
## CLAPのサイドチェーンコンプレッサーを試す

音楽をステレオの主入力に、声やドラムのトリガーをモノのSidechain入力につなぎます。左右の出力には同じゲインが掛かります。検出入力が無音になると音量が戻ります。

```mermaid
flowchart LR
    Music["ステレオの音楽"] --> Compressor["左右連動コンプレッサー"]
    Sidechain["モノの検出入力"] --> Compressor --> Output["ステレオ出力"]
```

Float32を使用し、既定のしきい値−18 dBFS、比率4:1、即時アタック、50 msリリースに設定した例です。ステレオの主入出力は同じバッファーを使えます。検出用には独立した読み取り専用バッファーを渡します。コンプレッサーは有効化時に準備し、オーディオコールバックから直接呼び出します。

上の独立したCLAP用CMakeプロジェクトでビルドします。参照ホストは検出入力の宣言を確認し、ブロックを通した処理と分割処理をC++コンプレッサーと照合します。 [C++](../../../../../sdk/portable-dsp/examples/clap/sidechain_plugin.cpp)

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_sidechain_clap portable_dsp_clap_test
ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain --output-on-failure
```

`ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain_benchmark -V` でコールバックの計測結果を表示できます。参照ホストは48 kHz・256フレームのステレオFloat32を使い、モノの検出信号で処理した出力をC++直接呼び出しと比較します。ウォームアップ後に各経路を20,000回測り、中央値、p95、p99、最大値と、1ブロックの約5.33 msを超えた回数を表示します。値は試験機上の参照ホストでの実測です。

44.1 kHz・64フレームは `ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain_benchmark_44100 -V` で確認できます。別の条件では、参照ホストにモジュールのパスと `--sidechain-benchmark RATE_HZ BLOCK_FRAMES` を渡します。両経路で同じサンプルレートとブロックサイズを使います。

`ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain_automation_benchmark -V` でオートメーション込みの処理時間を確認できます。64フレームの試験は −18 dBFS・4:1 から始め、フレーム16で −24 dBFS・6:1 に同時に切り替えます。直前と切り替えフレームのゲインを調べ、等価なカーブを使うC++直接呼び出しと両チャンネルの出力を照合します。条件を変える場合は、参照ホストで `--sidechain-automation-benchmark RATE_HZ BLOCK_FRAMES` を指定します。ブロックは4フレーム以上です。

参照ホストの通常試験では、準備済みの8フレームの各フレームに両パラメーターを送ります。同じ変更を3・1・4フレームに分けた場合も、全Float32出力サンプルをC++の圧縮カーブと照合します。メイン入力と検出信号のバッファーも検査します。

保存したしきい値とレシオのステップを再生するには、`python -B examples/sdk/tools-editing/check_clap_sidechain_parameter.py CLAP_HOST SIDECHAIN_MODULE --saved-automation` を実行します。48 kHzの試験では両方のWAV素材を開き直し、テンポ変化を反映してSource Tickをサンプル位置に換算します。Tick 5は厳密には3.5フレームにあたり、フレーム4に丸めます。8フレームの一括処理と3・1・4フレームの分割処理で、どちらもC++のFloat32出力に一致します。再生後にOSTFPのバイト列も照合します。

`npm --prefix sdk/typescript run build` でTypeScript SDKをビルドし、保存済みオートメーションの試験コマンドに `--compare-js` を加えると、PythonとTypeScriptでサンプル位置とネイティブのパラメーター値を照合できます。別々のCLAPプロセスで再生し、ステレオFloat32のPCMをバイト単位で比較します。

同じコマンドで44.1 kHzのネイティブ配置も確認します。モノの検出信号は厳密には2.5フレームから始まり、最初の補間サンプルはフレーム3で使います。両SDKで保存済みのWAV切り出しとデバイスのカーブを解決し、検出信号と出力PCMをバイト単位で比較します。

`--export-automation DIRECTORY` で再生証跡を保存できます。サンプルレートごとのフォルダーに `source.ostfp`、`curve.json`、`output.f32le` が入ります。同じスクリプトにCLAP参照ホストとモジュールを渡し、`--verify-automation DIRECTORY` を指定すると、別プロセスでOSTFPを開き直し、イベントの配置とPCMを照合します。参照ホストが状態の復元に成功したことを確認してから、レンダーを要求します。

配布SDKで検証するには、`OSTF_TEST_INSTALLED_PYTHON` にwheelを隔離インストールしたディレクトリ、`OSTF_TEST_INSTALLED_NPM` に隔離インストールしたnpmパッケージのディレクトリを指定します。指定を省略すると、作業ツリーのPythonソースとビルド済みTypeScriptを使います。

配布時のプラットフォーム間比較では両方のサンプルレートを必須とします。変更フレーム、しきい値、レシオを照合し、出力PCMはプラットフォーム間の許容誤差内かを確認します。

<a id="clap-sidechain-controls"></a>

<a id="automate-and-save-the-sidechain-settings"></a>
### しきい値と圧縮比をオートメーション・保存する

| ID | パラメーター | 範囲 | 分解能 |
| --- | --- | --- | --- |
| 0 | しきい値 | −120〜24 dBFS | 1/256 dB |
| 1 | 圧縮比 | 1:1〜1000:1 | 1/64 |

ホストは変更をサンプル位置付きで渡せます。同じ位置の変更はイベント順に適用し、そのフレームから新しい設定で処理します。検出エンベロープは引き継ぎます。プラグインの状態には両方の設定を保存し、再読込すると次の処理ブロックから反映します。壊れた保存状態や処理に失敗したブロックでは設定を保持します。

参照ホストは、しきい値 −12 dBFS と圧縮比 2:1 を保存し、新しいインスタンスが有効になる前に読み込みます。同じステレオ主入力とモノ検出信号を渡すと、ブロックを分割した場合も、両インスタンスの出力がC++の直接処理とサンプル単位で一致します。

音声処理中に保存状態を読み込むと、処理中のブロックは受け取ったオートメーションを最後まで適用でき、次のブロックは読み込んだ設定で始まります。参照ホストは検出レベルを 0 dBFS に固定し、オートメーションを適用したブロックで 3 dB、次のブロックで 6 dB の減衰を確認します。

OSTF Tools の例では、ホストのパラメーターカタログから、しきい値を dBFS、圧縮比を `:1` の値として読みます。プレビューでは設定と音声を保持し、適用と Undo では選択した設定と、検出信号があるときの音声が変化します。検出信号が無音なら主入力はそのまま出力されます。 [参照サンプル](../../../../../examples/sdk/tools-editing/check_clap_sidechain_parameter.py)

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_parameter.py CLAP_HOST SIDECHAIN_MODULE --checkpoint
```

`--checkpoint` を付けると、編集した CLAP の状態を OSTFP に保存し、新しいプロセスで、同じミキサーチャンネルの2つのインスタンスをデバイスIDで復元します。Production Session のサイドチェーン接続からモノ WAV をたどり、保存済みポートIDを CLAP の実入力と照合します。もう一方の検出入力には無音を渡します。Undo では元の ZIP が戻ります。

この試験は、検出入力を1フレーム処理する6種類の設定を保存して開き直します。音源フェーダーのゲインを半分にすると、プリフェーダーの検出値は −0.5、ポストフェーダーでは −0.25 です。接続側で約 +6.02 dB を加えると −0.5 に戻り、ミュート追従と接続の有効設定によって無音になる条件も確認できます。

リリースの試験では、ステレオ主入力とモノ検出入力を OSTFP 内の別々の WAV リージョンから復元します。各素材の異なる開始位置から4,500フレームずつ読み込みます。検出信号が最初に無音になる位置で区切り、以降を127フレームずつ処理した結果は、一括処理とサンプル単位で一致します。回復後の出力は復元したステレオ主入力と一致します。

JavaScript SDK とも比較する場合は `npm --prefix sdk/typescript run build` でビルドし、上のコマンドに `--compare-js` を加えます。両 SDK が解決したチャンネル、デバイス、ポート、WAV の切り出し範囲を照合します。別々の CLAP プロセスで処理したステレオの Float32 出力はバイト単位で一致します。

保存した CLAP プラグインを利用できない場合、参照ホストは不在を報告します。`preserveAndBypass` は主入力をそのまま再生し、`preserveAndSilence` は無音を再生し、`reportAndPreserve` はプレビューを実行せず設定を保持します。候補は形式とプラグイン ID の両方で照合します。いずれの設定でも、スコアのタイトルを変更して保存した後、元のプラグインが利用できると元の処理音を再現できます。

`--export-replay NEW_DIR` を加えると、`release.ostfp`、`reference.f32le`、`receipt.json` が出力されます。検証ツールは保存済みの経路、状態、WAV の切り出し区間と音声をオフラインで照合します。別のホストの出力は、4,500フレームのヘッダーなし、左右交互のリトルエンディアン Float32 PCM として `--host-pcm` で指定します。GitHub の自動検証では参照ファイルを `portable-dsp-clap-sidechain-replay` に収録します。

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_evidence.py NEW_DIR --host-pcm HOST_OUTPUT.f32le
```

比較結果を新しい JSON に保存するには、`--write-host-receipt` と `--opened-archive`、`--host-name`、`--host-build` を指定します。`--verify-host-receipt` で、PCM と提出された入力 OSTFP を使って照合をやり直せます。ホスト名、ビルド、入力ファイルは出力を提出する側が指定します。DAW 内部の経路復元は「未検証」と記録されます。

ホストから接続時の記録も提出する場合は `--host-routing-observation` を指定します。実際に使った検出ポート、送信元チャンネル、デバイスの状態、2つの WAV の切り出し範囲を保存内容と比較し、記録を採取した PCM に結び付けます。この照合は検証セットとの一致を示します。実際の DAW 内部の復元は別途確認します。

再生検証セットには、編集後の `after-save` も含まれます。参照ホストは OSTF Tools でしきい値 −12 dBFS、圧縮比 2:1 を OSTFP に保存し、新しいプロセスで開き直します。検査ツールに `--verify-saved-reopen` を指定すると、変更前後の音声、状態の変更、保持された接続と音声素材を照合できます。

別のホストで検証するときは `release.ostfp` を開き、同じ2項目を設定して別の OSTFP に保存し、開き直してから PCM を書き出します。照合記録を作る際は、元のファイルを `--opened-archive`、再読込したファイルを `--host-saved-archive`、書き出した PCM を `--host-pcm` に指定します。ZIP 内の並び順は異なっても構いません。状態、接続、両入力、編集対象外のファイルと再読込後の PCM を照合します。

自動化するには `run_clap_sidechain_host.py` の末尾で `--host-adapter` に実行ファイルと引数を指定します。ランナーは `save INPUT SAVED CHANNEL DEVICE` と `reopen SAVED PCM ROUTING CHANNEL DEVICE` を別々のプロセスで呼びます。アダプターは最初の呼び出しで編集後の OSTFP を、次の呼び出しで Float32 PCM と接続記録を書き出します。JavaScript 参照アダプターには、操作名の前に CLAP プローブとモジュールのパスを渡します。

```sh
python -B examples/sdk/tools-editing/run_clap_sidechain_host.py REPLAY_DIR NEW_DIR \
  --host-name "JavaScript CLAP reference adapter" --host-build BUILD \
  --host-adapter node examples/sdk/tools-editing/clap-sidechain-reference-adapter.mjs CLAP_HOST SIDECHAIN_MODULE
```

共通の検査手順で、Linux・macOS・Windows のCIが同じ保存、再読込、照合を実行します。macOSとWindowsの成果物には、参照データとアダプターが実際に保存した結果が入ります。 `macos-clap-sidechain-evidence` · `windows-clap-sidechain-evidence`

OS 間の比較ジョブは、各成果物を再検査し、変更前・保存後・アダプターでの再読込について、保存内容とステレオ PCM を照合します。`clap-sidechain-cross-platform-comparison` には、各 OS の実行ファイルの識別情報と、各出力の最大サンプル差が記録されます。

参照試験では、Production Session の検出入力の接続ゲインを約 6.02 dB 下げる編集も保存します。開き直すと検出信号の振幅が半分になり、主入力にかかる圧縮が弱まります。プラグイン状態、スコア、WAV はバイト単位で照合します。

独立C++では、チャンネル別のサイドチェーン処理に時刻順の `CompressorCurveEvent` を渡せます。最後に適用した設定は次の呼び出しまで引き継ぎます。リセットでは検出エンベロープを消去し、設定を保持します。 [C++](../../../../../sdk/portable-dsp/include/portable_dsp/compressor.hpp)

`portable_dsp_sidechain --curve` を実行すると、2つのブロックのサンプル値を確認できます。モノラルの検出信号を1.0に保ち、最初のブロックの2サンプル目の直前にしきい値とレシオを変更すると、左出力は0.25から0.0625に下がります。次のブロックではイベントを渡さず、0.0625を維持します。 [単体C++サンプル](../../../../../sdk/portable-dsp/examples/standalone/duck_stereo.cpp)

<a name="clap-sine-instrument"></a>

<a id="build-a-standalone-clap-sine-instrument"></a>
## 独立CLAPインストラメントでサイン波を鳴らす

同じ任意ビルドで `portable_dsp_sine_clap.clap` を生成します。入力はMIDI 1.0ノートポート1つ、出力はステレオFloat32です。インストール済みPortable DSPの `SineVoice` を直接使います。

MIDIキー69を440 Hzとし、他のキーは半音刻みで対応します。ベロシティーで振幅を最大0.25まで変えます。最後に発音したノートが優先され、チャンネルとキーが一致するノートオフでリリースします。MIDIのベロシティー0のノートオンもノートオフとして扱います。アタックは1 ms、リリースは10 msで、フレーム単位に切り上げます。

ホストがオートメーションできるパラメーターは `Output Gain`（ID 0）です。0〜1の線形ゲインで、既定の1ではベロシティーで決まる音量をそのまま出力します。値はイベントのサンプル位置から左右に適用し、同じ位置では最後の値を採用します。1ブロックに異なる位置を最大256個指定できます。処理外の `flush` で渡した値は次のブロックから適用します。CLAPの状態ストリームに現在の出力ゲインを保存し、新しいインスタンスで稼働前に復元できます。MIDIノート、位相、エンベロープは再生中だけの状態です。復元後はホストにパラメーターの再取得を通知し、処理中だったブロックからの古い値の書き戻しを防ぎます。

```text
0..3   PDSS
4      1
5..7   00 00 00
8..11  Output Gain · Float32 LE
```

対応範囲は1 Hz〜768 kHzで、1ブロックに最大256件のMIDI 1.0ノートメッセージを処理します。低いサンプルレートではナイキスト周波数以上の音を省き、折り返しを防ぎます。テストホストでは48 kHzの発音位置とステレオ出力、8 kHzの範囲外ノートの除外を確認しました。制作で使うDAWとリアルタイム性能は未検証です。 [CLAP音源のソース](../../../../../sdk/portable-dsp/examples/clap/sine_plugin.cpp)

<a name="clap-polyphonic-sine-instrument"></a>

<a id="build-the-eight-voice-clap-instrument"></a>
## 8ボイスの独立CLAP音源をビルドする

同じビルドで、固有ID `org.ostf.portable-dsp.sine-poly-preview` の `portable_dsp_sine_poly_clap.clap` を生成します。MIDIのチャンネルとキーの組にノートを割り当て、リリース中もボイスを確保します。8ボイス使用中は追加ノートオンを省きます。1ボイスあたりの振幅上限は0.125で、その後に共通の `Output Gain` を適用します。状態ストリームは先頭4バイトが `PDSP` で、残りの配置は単音版と共通です。Windowsのホストでは同時発音、個別ノートオフ、9音目の扱いとゲイン復元を確認しました。

<a name="clap-sine-pitch-bend"></a>

<a id="send-midi-pitch-bend-to-the-standalone-clap-instruments"></a>
### CLAP音源にMIDI Pitch Bendを送る

単音・複音のCLAP音源は、既存のMIDIポートでMIDI 1.0のPitch Bendを受け取ります。ホイール位置はチャンネルごとに保持し、14ビットの両端は上下2半音です。発音中はイベントのフレームで周波数を変え、位相と音量エンベロープを引き継ぎます。リセットすると全チャンネルが中央に戻ります。

参照ホストでは、第1チャンネルが約493.88・440・392.00 Hzと変化し、複音の例では第2チャンネルが440 Hzを維持しました。CLAPの出力を独立DSPのサンプルと照合しています。1ブロック256件の入力は、複音時にチャンネル内の対象キーへ展開する領域をあらかじめ確保します。 [C++](../../../../../sdk/portable-dsp/examples/clap/host_test.cpp)

<a id="clap-sine-note-volume"></a>
<a id="change-the-volume-of-one-held-midi-note"></a>
### 発音中のMIDIノートの音量を変える

単音版と8音版は、CLAPのノート音量イベントをPortable DSPの `note_gain` に渡します。MIDI入力のポート0でチャンネルとキーを明示し、`note_id: -1` を指定します。発音中のノートに、元のベロシティーから求めたゲインの0超〜4倍を指定フレームで適用します。チャンネル・キー・ポートのワイルドカードやホストのノートIDを使う指定は、このMIDI参照実装の対象外です。 [CLAPのイベント定義](https://github.com/free-audio/clap/blob/1.2.7/include/clap/events.h#L189)

同じキーを別チャンネルで鳴らしても、その音量は変わりません。128フレームと64フレーム×2の出力は、独立DSPの出力とサンプル単位で一致します。不正値を含むブロックは、出力と発音状態を更新せずに拒否します。

<a id="clap-sine-note-tuning"></a>

<a id="retune-one-held-midi-note"></a>
### 発音中のMIDIノートの音程を変える

音量変更と同じMIDIアドレスで `CLAP_NOTE_EXPRESSION_TUNING` を送ります。値はキーを基準にした−120〜+120半音のオフセットで、イベントごとに置き換わります。A4にチャンネルのピッチベンド+2半音とノートの音程補正+0.5半音があれば、合計+2.5半音です。指定フレームで `note_frequency` を適用し、位相とエンベロープを保ちます。ノートオンではノート単位の補正をゼロに戻します。発音中の対象音の周波数がナイキスト周波数に達する指定は、ブロック全体を拒否します。 [CLAP](https://github.com/free-audio/clap/blob/1.2.7/include/clap/events.h#L180-L183)

<a id="clap-native-note-id"></a>

<a id="address-stacked-notes-by-clap-note-id"></a>
### 同じキーで発音した音をCLAPノートIDで区別する

`portable_dsp_sine_native_clap` をビルドすると、CLAPネイティブのノートイベントを使う8音の参照音源を試せます。ポート0で同じチャンネル・キーの `NOTE_ON` を2件送り、異なるノートIDを指定します。最初のIDに+1半音、次のIDに音量倍率0.5を送ります。参考ホストは合成した波形を独立した2ボイスの出力と照合します。ノートオンと同じフレームの音程・音量は、送信順にかかわらず、発音開始時の音程とアタックの音量に反映します。同じ項目に複数の値があれば、対象に一致する最後の有効な値を使います。

リリース完了時、チョーク時、8ボイスが使用中で新しい音を受け入れられない時に、元のアドレスを付けた `NOTE_END` を返します。ホストの出力キューが満杯なら、後続の処理のフレーム0で通知を再送します。範囲外の演奏表現やナイキスト周波数以上の音程指定では、現在の発音を保ちます。 [CLAP](https://github.com/free-audio/clap/blob/1.2.7/include/clap/events.h#L47-L83)

ブロック境界の試験を再現するには、`ctest --test-dir clap-build -C Release -R portable_dsp_clap_sine_native_host --output-on-failure` を実行します。参考ホストは640ステレオフレームを、個別にレンダーした5ボイスと照合します。リリース完了やチョークの前後でブロックを分け、5件の `NOTE_END` を確認します。同時に届く2件のうちホストが一時的に受け取れなかった通知だけを、次のブロックで再送します。

実際のCLAP出力を独立したC ABIレンダラーと比べるには、CLAPのサンプルをビルドし、`PORTABLE_DSP_BUILD_C_API=ON` でPortable DSPをインストールします。Portable DSPのソースディレクトリから、ビルドしたホスト、ネイティブノート音源、インストールした共有ライブラリを比較スクリプトに渡します。`--output comparison` を指定すると、両経路のPCM16・3バイト格納PCM24のWAVとC ABI用のノートプログラムを新しいディレクトリに保存します。

```sh
python examples/clap/compare_native_wav.py "$host" "$module" "$library" --output comparison
```

`--audition` を加えると、1.408秒の試聴版を書き出します。音源のアタックとリリースはそのままで、ノートの間隔や長さを伸ばします。発音中の音程変化、和音の後の短い間、最後の持続音がチョークで止まるところを聴けます。試聴版のWAVを残すには、上の例の `--output comparison` を `--audition --output audition` に置き換えます。

出力先の `notes.svg` は、C ABI用のノートプログラムから描いたタイムラインです。各行は1つのノートIDに対応します。音程・ゲインの変更は指定フレームに示し、ノートオフ後のリリース区間は淡色、すぐに消音するチョークは赤で示します。

下段は、保存したCLAPのPCM24 WAVから区間ごとに求めた、両チャンネルの最大絶対振幅です。試聴版は384フレーム（8 ms）ごとに集計します。正確なPCM値は `peaks.json` に保存し、図ではフルスケールに対する線形の比率を丸めて表示します。

![試聴版の5音とPCM24 WAVの実測ピークを並べたフレーム軸](../../../../../sdk/portable-dsp/examples/clap/audition-note-timeline.svg)

<a id="clap-audition-effects"></a>

<a id="apply-an-effect-chain-to-the-audition"></a>
### 試聴版にエフェクトを順に適用する

試聴版を書き出してから、`clap-24.wav` を渡します。インストール済みのC ABIで880 Hzのハイパスを適用し、独立WAVツールで線形ゲイン0.5を掛けます。処理前後を同じ384フレーム区間で測り、中間と最終のWAVに加えて `before-after.svg` を書き出します。

```sh
python examples/clap/process_audition_wav.py "$library" "$wavTool" audition/clap-24.wav effects
```

ハイパスのブロックサイズを変えてもサンプルが一致し、次の段でPCMの丸めを含めて振幅が半分になることを検証します。最後のA4の出力RMSは入力の22.28%で、フィルターの周波数応答とゲインからの計算値は22.35%です。

![ハイパスとゲイン0.5を適用する前後のPCM24実測ピーク](../../../../../sdk/portable-dsp/examples/clap/audition-effect-peaks.svg)

<a name="measure-polyphonic-clap"></a>

<a id="measure-the-eight-voice-callback"></a>
### 8ボイスの処理時間を測る

参照ホストで48 kHz、256フレームに設定し、通常のスレッド上で各条件を128ブロックならしてから20,000回測ります。計測対象は1回の処理呼び出しの経過時間です。直接APIとCLAP経由の出力サンプルも照合します。

```sh
./clap-build/portable_dsp_clap_test \
  ./clap-build/portable_dsp_sine_poly_clap.clap --sine-poly-benchmark
```

WindowsのCore i5-6600で3回実行した結果、8音発音中の中央値は直接処理で24.1〜24.3 µs、CLAPで23.8〜24.0 µsでした。CLAPの99パーセンタイルは62.2〜148.3 µsです。各回で20,000回中29〜34回が、256フレームの周期5.333 msを超えました。実DAWの処理時間は未検証です。

<a id="run-independent-clap-validation"></a>
## 独立したCLAP検証を実行する

CTestで独立検証を有効にするには、 [clap-validator 0.4.1 配布版](https://github.com/free-audio/clap-validator/releases/tag/0.4.1)から取得してハッシュを確認した実行ファイルのパスを指定します。設定済みのCLAPビルドディレクトリを再利用します。

```sh
cmake -S examples/clap -B clap-build -DCLAP_VALIDATOR_EXECUTABLE="/path/to/clap-validator"
ctest --test-dir clap-build -C Release -R portable_dsp_clap_validator --verbose
```

Windowsでは検証ツールの全テストを実行し、32件が通過、12件が対象外、失敗は0件でした。通過した項目にはパラメーターのオートメーション、不正な状態データの処理、状態の保存と再読込後の再現性が含まれます。実DAWでの検証は別途行います。

<a id="compatibility-and-distribution"></a>
## 互換性と配布

APIはソースプレビューです。利用側と同じコンパイラとランタイムでライブラリをビルドしてください。ツールチェーンをまたぐC++ ABIや浮動小数点結果の一致は保証の対象外です。APIを変更したときは利用側も再ビルドし、配布物にコミット識別子を記録してください。

このディレクトリを丸ごとコピーすれば、別のプロジェクトでソースからビルドできます。コアのビルドとインストール済みコアはOSTFファイルやプラグインSDKに依存しません。プレビューにはゲイン、状態を持つ固定長ディレイ、独立したC++サンプルが含まれます。CLAPサンプルは必要に応じて別途ビルドします。VST3とAUのアダプターは今後の対象です。

コードとサンプルはMITライセンスです。ライブラリやソースを配布するときは、ライセンス通知を含めてください。 [License](../../../../../sdk/portable-dsp/LICENSE)

<a name="streaming-dc-block"></a>

<a id="remove-dc-from-a-live-stream"></a>
## 入力を受け取りながらDC成分を抑える

`design_first_order_high_pass` にサンプルレートとカットオフを渡し、得られた係数で同じサンプルレートの `Biquad` を準備します。カットオフでの振幅は約−3 dB、DCでのゲインは0です。カットオフは0より大きく、ナイキスト周波数より低くします。周波数の指定や丸め後の係数が安定条件を満たさなければ、空の `optional` が返ります。配信やプラグインでは同じインスタンスで連続したブロックを処理できます。WAV全体が手元にある場合は、ファイル全体の平均を引く既存の方法も使えます。例では48 kHz、カットオフ20 Hzで、一定値のステレオ入力を257または1024フレームずつ処理します。 [C++ API](../../../../../sdk/portable-dsp/include/portable_dsp/biquad.hpp) · [C++ example](../../../../../sdk/portable-dsp/examples/standalone/remove_dc.cpp)

100 ms後の信号は左が約＋8.73×10⁻⁷、右が約−4.36×10⁻⁷でした。処理単位を257と1024フレームで比べ、全サンプルが一致しました。

CではABI 1の追加関数 `portable_dsp_c_design_first_order_high_pass` で係数を取得し、既存のBiquadに渡せます。不正な指定では `PORTABLE_DSP_C_INVALID_ARGUMENT` が返り、渡した係数の領域は保持されます。 [C API](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [C example](../../../../../sdk/portable-dsp/examples/c-api/main.c)

```c
portable_dsp_c_biquad_coefficients coefficients;
portable_dsp_c_biquad* filter = NULL;
int32_t status = portable_dsp_c_design_first_order_high_pass(48000, 20, &coefficients);
if (status == PORTABLE_DSP_C_OK) {
    status = portable_dsp_c_biquad_create(48000, 1024, 2, &coefficients, &filter);
}
```

独立したPythonアプリでは、`design_first_order_high_pass(library_path, sample_rate_hz=48000, cutoff_hz=20)` の戻り値を、同じサンプルレートで準備する `Biquad` の `coefficients` に渡します。 [Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_biquad.py)

```python
from array import array
from portable_dsp_biquad import Biquad, design_first_order_high_pass

coefficients = design_first_order_high_pass(library_path, sample_rate_hz=48000, cutoff_hz=20)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024,
            channels=2, coefficients=coefficients) as biquad:
    block = array("f", [0.25, -0.125]) * 1024
    biquad.process(block)
```

<a name="standalone-high-pass-wav"></a>

<a id="filter-a-pcm16-wav"></a>
<a id="apply-a-high-pass-to-a-pcm16-or-pcm24-wav"></a>
### PCM16やPCM24のWAVにハイパスをかける

モノラル・ステレオのPCM16と3バイト格納PCM24に対応します。ブロック間でフィルターの状態を保ち、出力のビット深度とフレーム数も維持します。PCM24の結果には `sampleBits: 24` が入ります。`--describe` だけを渡すとJSONで引数を確認できます。 [WAV CLI](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_high_pass_wav.py)

```sh
python examples/c-api/portable_dsp_high_pass_wav.py --describe
python examples/c-api/portable_dsp_high_pass_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --cutoff-hz 20
```

<a name="standalone-high-pass-over-mcp"></a>

<a id="apply-high-pass-over-local-mcp"></a>
### ローカルMCPからハイパスをかける

共有ライブラリがハイパスの係数設計とBiquadを備えていれば、ローカルMCPに `portable_dsp_wav_high_pass` が表示されます。`source`、`destination`、`cutoffHz` を渡すと、新しいWAVの名前と処理結果を取得できます。 [MCP](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_delay_wav_mcp.py)

カットオフは入力のサンプルレートの半分より低くします。入出力のファイル名はサーバーの音声ディレクトリからの相対パスで指定します。

```json
{"name":"portable_dsp_wav_high_pass","arguments":{"source":"input.wav","destination":"filtered.wav","cutoffHz":20}}
```

<a name="standalone-high-pass-measurement"></a>

<a id="measure-the-before-and-after-wavs"></a>
### 処理前後のWAVを測る

2つのMCPサーバーをつなぐ例で `--high-pass-hz 20 --frames-per-window 1200` を使うと、WAVのピークとRMSを測れます。48 kHzで左入力を0.25に固定した例では、25 msと75 msからの窓の出力ピークは約0.010803と0.000031でした。最後の1フレームのPCMは0でした。 [WAV comparison](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_delay_inspect_mcp.py)

測定を再現するには、48 kHzのステレオPCM16で4801フレームの `constant.wav` を用意します。左の全サンプルを `8192`、右を `-4096` にします。

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py \
  SHARED_LIBRARY examples/standalone/wav_gain_mcp.py WAV_TOOL \
  AUDIO_DIR constant.wav filtered.wav --high-pass-hz 20 --frames-per-window 1200
```

| 窓の開始 (ms) | 左入力ピーク | 左出力ピーク | 左出力RMS |
| ---: | ---: | ---: | ---: |
| 0 | 0.25 | 0.249664 | 0.099642 |
| 25 | 0.25 | 0.010803 | 0.004306 |
| 50 | 0.25 | 0.000458 | 0.000186 |
| 75 | 0.25 | 0.000031 | 0.000009 |
| 100 | 0.25 | 0 | 0 |

最初の4つの窓は各1200フレームで、最後の窓は1フレームです。フィルター出力が小さい場合、PCM16への量子化で0になることがあります。

<a name="peaking-eq-biquad-project"></a>

<a id="reuse-a-peaking-eq-in-an-ostf-project"></a>
### ピーキングEQをOSTFプロジェクトで再利用する

既存の比較例に `--peaking-eq` を渡すと、独立ライブラリで設計した5個の係数が既存の `biquad` ノードに入った6.0のOSTFPを作ります。グラフは48 kHzです。1,200 Hzと6,000 Hzの試験音を再生し、両SDKの出力と独立ランタイムを照合できます。

```console
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --peaking-eq --output-directory peaking-eq-check
node examples/sdk/compare-high-pass-biquad.mjs peaking-eq-check
```

`--notch` と新しい出力先を指定すると、中心60 Hz・Q 1のノッチを比較できます。両SDKがOSTFPに保存した同じ係数で60 Hzと120 Hzの試験音を処理します。

<a name="band-pass-biquad-project"></a>
<a id="reuse-a-band-pass-in-an-ostf-project"></a>

### OSTFプロジェクトでバンドパスを再利用する

`--band-pass` は1,200 Hz・Q 5の係数を既存のSerial Biquadに保存します。1,200 Hzと6,000 Hzの別々のチャンネルで通過帯域と減衰を測定します。

```console
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --band-pass --output-directory band-pass-check
node examples/sdk/compare-high-pass-biquad.mjs band-pass-check
```

Windowsでは4,800ステレオフレームのFloat64出力が両SDKで一致し、Float32に丸めた結果は独立ランタイムとも一致しました。両Validatorの診断は0件でした。

<a name="high-pass-biquad-project"></a>

<a id="reuse-a-designed-high-pass-in-an-ostf-project"></a>
### 設計したハイパスをOSTFプロジェクトで再利用する

Pythonの連携例は、独立ライブラリで設計した係数をOSTFの `biquad` ノードに入れ、48 kHzで4800ステレオフレームを処理します。JavaScriptも同じプロジェクトと入力を読み、Float64の出力が全バイト一致しました。Float32に丸めると、独立ネイティブ版の結果とも一致しました。 [Python](../../../../../examples/sdk/compare-high-pass-biquad.py) · [JavaScript](../../../../../examples/sdk/compare-high-pass-biquad.mjs)

```mermaid
flowchart LR
    Design["Portable DSP · 20 Hz at 48 kHz"] --> Coefficients["Five coefficients"]
    Coefficients --> Native["Independent Biquad · Float32 output"]
    Coefficients --> Project["OSTFP · biquad node"]
    Project --> Serial["JavaScript / Python · Float64 output"]
    Serial --> Compare["Round to Float32 and compare bytes"]
    Native --> Compare
```

```sh
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --output-directory high-pass-check
node examples/sdk/compare-high-pass-biquad.mjs high-pass-check
```

<a id="clap-audition-ostfp"></a>

<a id="reopen-the-audition-and-its-effect-chain-from-ostfp"></a>
### OSTFPから試聴WAVとエフェクトを再現する

試聴の元WAV `clap-24.wav` と、単体で処理した `high-pass-half-gain.wav` を渡します。元WAVを `assets/audition.wav` に保存してCoreのリソースに結び付け、880 Hzのハイパスと線形ゲイン0.5をPortable DSPの付随文書に保存します。

```sh
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --audition clap-24.wav high-pass-half-gain.wav --output-directory audition-project
node examples/sdk/compare-high-pass-biquad.mjs audition-project --audition
```

両SDKを利用できる状態でリポジトリのルートから実行します。Pythonの例は `filter.ostfp` を開き直し、同梱WAVをFloat64 PCMにしてグラフの `main` 入力へ渡します。JavaScriptの例は同梱WAVと比較ファイルを `receipt.json` に照合し、処理結果を比較します。Windowsでは67,584ステレオフレームのFloat64が全バイト一致しました。PCM24へ丸めると、単体WAV処理との差は最大1コードでした。単体処理は段の間でもPCM24に丸め、グラフは2段ともFloat64で処理します。

JavaScriptも、Coreリソースに紐付いたPCM24 WAVをデコードしてから処理し、Float64入力をPythonの入力と比較します。比較用PCMの改変は、確認用のハッシュが更新されていても拒否します。同梱WAVがPCM16の場合と、Coreリソースの紐付けがない場合も処理を止めます。

比較用ディレクトリの `output.wav` を試聴できます。保存したグラフを処理した48 kHzのステレオPCM24です。照合記録にWAVのSHA-256を保存し、JavaScriptは自分のFloat64出力を丸めて、WAVの全サンプルと照合します。Linuxの検証が通ると、成果物 `portable-dsp-ostfp-audition` にWAV・OSTFP・照合記録が入ります。

<a id="clap-audition-ostfp-levels"></a>

<a id="compare-the-archived-source-and-the-rendered-wav"></a>
### 同梱した元WAVと再処理後のWAVを比較する

単体のWAV検査ツールで両方を計測します。元WAVはCoreの紐付けから取得し、両WAVのSHA-256を処理時の照合記録と突き合わせます。

```sh
python examples/sdk/preview-ostfp-audition.py audition-project WAV_TOOL audition-levels
```

元WAVは `source.wav` に保存されます。`levels.svg` は同じ時間軸と振幅スケールで、棒にピーク、線にRMSを示します。`levels.json` には384フレーム区間ごとの両チャンネルの計測値と、プロジェクト・WAVのハッシュが入ります。Windowsで計測した各チャンネルの全区間RMSは、0〜1の線形スケールで処理前が0.08593、処理後が0.02150でした。

<a name="measure-polyphonic-clap-bends"></a>

<a id="find-active-regions-and-attacks"></a>
## 音のある区間と立ち上がりを探す

8〜48 kHzのモノまたはステレオPCM16 WAVから1チャンネル、最長60秒を調べます。区間は10ミリ秒ごとの実効値で判定します。releaseを下げると弱い語尾が残ります。gap_ms未満の休止はつなぎますが、min_active_msに休止時間は含めません。既知の歌詞を割り当てる場合にも同じ設定が使えます。既定値では従来の歌詞境界を保ちます。

```sh
cd sdk/portable-dsp/examples/c-api
python -c "from pathlib import Path; from itertools import chain, repeat; from transient_demo import drums, write; write(Path('eight-hits.wav'), chain(repeat(0, 4800), drums()))"
python portable_dsp_activity.py eight-hits.wav --gap-ms 100
python -m unittest test_portable_dsp_activity
```

```text
analyze_activity_wav(source, *, channel=0, start_frame=0, frame_count=None,
    threshold=0.01, release=None, gap_ms=300, min_active_ms=0,
    rise_db=9.0, spacing_ms=30) -> dict
lyric_candidates_wav(..., lines=lines, release=None, min_active_ms=0) -> dict
ValueError outside: 0 < release <= threshold <= 1 (linear RMS, None = threshold)
                    0 < rise_db <= 120
                    gap_ms 10..60000, min_active_ms 0..60000, spacing_ms 5..60000
regions / attacks: [startFrame, endFrameExclusive) on the source clock
attacks: peakFrame, peak, rms, referenceRms, riseDb (null after silence)
48 kHz    0.10  0.60  1.10  1.60  2.10  2.60  3.10  3.60 s
           |     |     |     |     |     |     |     |
frames   4800 28800 52800 76800 100800 124800 148800 172800
```

立ち上がりは5ミリ秒ごとの実効値と直前20ミリ秒を比較し、最初の20ミリ秒は判定しません。thresholdとrise_dbを両方満たす最初の窓を採用し、spacing_msの間は次の候補を抑えます。直前が無音なら上昇量は未定義です。末尾は短い窓も含めます。peakFrameは窓内のピーク位置です。クリック、打音、子音の区別には別の判定が必要です。

<a id="preview-a-timed-lyric-track-from-a-wav"></a>
## WAVから時間付きの歌詞トラック候補を作る

ボーカルのチャンネルと歌詞の取得方法を選びます。テキストなしの場合は次節のWindows音声認識を使い、発話と単語の候補を得ます。歌唱時の精度は未検証です。歌詞がある場合は休止で分かれた区間ごとにUTF-8で1行ずつ用意します。認識器なしで10ミリ秒ごとの実効値から区間を検出し、順番に行を当てます。歌詞の内容は照合しません。伴奏が続くと休止を判別できないことがあります。

```sh
cd sdk/portable-dsp/examples/c-api
python portable_dsp_lyrics.py vocal.wav --layer-id lead --language ja-JP --lines lyrics.txt --lrc guide.lrc
python portable_dsp_lyrics.py vocal.wav --layer-id lead --language ja-JP --lrc recognized.lrc
python -m unittest test_portable_dsp_lyrics
```

```text
lyric_candidates_wav(source, *, layer_id, language, provider=None, lines=None,
    channel=0, start_frame=0, frame_count=None, threshold=0.01, gap_ms=300,
    release=None, min_active_ms=0) -> dict
lyric_lrc(track) -> str

16 kHz     [2400,9600)      [14400,21600)
              220+330 Hz        220+330 Hz
lyrics.txt    空                空
LRC           [00:00.15]空      [00:00.90]空
```

対象は8〜48 kHz、最長60秒のモノまたはステレオPCM16です。providerとlinesのいずれかを指定します。thresholdは0より大きく1以下の実効値、gap_msは10〜60000の整数です。区間数と行数が違うとValueErrorになります。一致しても境界は確認してください。元のフレーム位置、終端、繰り返しの行、単語の信頼度、PCMハッシュは候補JSONで保持します。LRCは百分の一秒に丸めた開始時刻と本文だけです。時刻の重複、角括弧、100分以降の開始は拒否します。既存ファイルやスコアを変更しません。

<a id="locate-spoken-words-in-a-wav"></a>
## 録音中の発話と単語の位置を調べる

ナレーションの録音で話し始めや特定の単語を探します。対象言語の音声認識が使えるWindowsで、Windows PowerShellと.NET Frameworkを使ってローカル認識の実行例をビルドし、Python 3.11以降で実行します。8〜48 kHzのモノまたはステレオPCM16 WAVから1チャンネル、最長60秒を選び、テイクごとにレイヤー名を指定します。マイクや外部サービスは使いません。

```powershell
cd sdk/portable-dsp/examples/c-api
Add-Type -AssemblyName System.Speech
$speech = [System.Speech.Recognition.SpeechRecognitionEngine].Assembly.Location
& "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /nologo "/reference:$speech" /reference:System.Web.Extensions.dll SpeechProvider.cs
$voice = New-Object System.Speech.Synthesis.SpeechSynthesizer
$voice.SelectVoice("Microsoft Haruka Desktop")
$env:OSTF_SPEECH_TEST_WAV = Join-Path $env:TEMP ([guid]::NewGuid().ToString() + ".wav")
$voice.SetOutputToWaveFile($env:OSTF_SPEECH_TEST_WAV)
$voice.Speak("今日はいい天気です。明日は音楽を聞きます。")
$voice.Dispose()
python portable_dsp_transcribe.py $env:OSTF_SPEECH_TEST_WAV --language ja-JP --layer-id narration
python -m unittest test_portable_dsp_transcribe
```

```text
transcribe_wav(source, *, layer_id, language, provider, channel=0,
               start_frame=0, frame_count=None) -> dict
provider(pcm16le_bytes, sample_rate_hz, language) -> {engine, language, phrases}
phrase: text, pcm (base64 of exact mono samples), words
word: text, confidence [0,1], startTicks, durationTicks (100 ns from phrase start)

22,050 Hz | [0, 30800)             [49280, 89980)
          | 今日はいい天気です        明日は音楽を聴きます
          |                              音楽 [61380, 70620)
```

JSONのwordsから目的の単語を探します。時刻は元音声の0始まりのフレームで、終端は含みません。レイヤー名は呼び出し側が指定します。単語境界と信頼度は推定値です。選択したPCMのハッシュも返します。発話の位置が一意に決まらない場合や時刻が不正な場合はValueError、認識結果が空ならno-recognitionを返します。認識器がない場合や言語が未対応の場合は失敗します。音声とスコアは変更せず、編集前に候補を確認できます。

<a id="compare-a-take-with-background-noise"></a>
## 録音と背景ノイズの帯域差を測る

環境音だけの区間と演奏を含む区間を選びます。区間とチャンネルごとに別のプロファイルを作り、選択範囲に収まる解析窓だけを追加します。ゲインとサンプルレートをそろえると、エフェクト前後の同じ帯域を比較したり、特定の周波数でパワーが最大になった最初の窓を探したりできます。基準区間に演奏音が混ざると、その音も平均に含まれます。

```text
#include <portable_dsp/spectral_profile.hpp>
portable_dsp::SpectralProfile
  bool add(const SpectrumAnalyzer::Frame&)    ready frames, hop 256
  void reset()                              discard the entire selection
  uint64_t windows(), start_frame(), end_frame_exclusive()
  double bin_hz()
  optional<Bin> bin(size_t index)            0..512
    mean_power, max_power, max_start_frame
  optional<Band> compare(const SpectralProfile& measured,
                         size_t first_bin, size_t end_bin)
    reference_power, measured_power         sum of means over [first_bin,end_bin)
    change_db                               10 log10(measured / reference)

add -> false, unchanged: invalid power, wrong grid, gap or duplicate
bin / compare -> nullopt: empty, incompatible grid or invalid range
change_db -> nullopt: either power is zero

48 kHz       noise        noise + 750 Hz       change
[15,18)    1.6880e-7  ->    7.8079e-3        +46.6515 dB
[63,66)    1.9058e-7  ->    1.9058e-7         +0.0000 dB
```

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/noise_profile.cpp -o noise_profile
./noise_profile
```

例では同一の合成ノイズに750 Hzの音を加え、中心とその両隣の3ビンを合算します。正の値は比較区間のパワーが大きいことを示します。この差だけでは音源や信号対雑音比は判定できません。音声は加工しません。最大値の位置は窓の先頭で、音が発生した正確な時刻とは異なります。

<a id="check-an-independent-meter-and-measure-playback-cost"></a>
## 別実装との照合と再生処理の負荷測定

sdk/portable-dspでPythonとNumPy 2.3.5を使用します。参照例はPCM16の選択区間に対し、K特性をフィルターの設計値から求め、直接畳み込みでピークを測り、ゲートとパーセンタイルを計算します。レポート比較器は共通です。次節のCC0音源がない場合は--recordingと--emitを省き、比較コマンドを飛ばします。出力には新規のファイル名を指定してください。

```sh
c++ -std=c++17 -O2 -Iinclude examples/loudness_meter.cpp -o loudness_meter
python examples/c-api/check_independent_loudness.py ./loudness_meter --recording timp_snare.wav --emit independent.json
python examples/c-api/compare_loudness.py examples/c-api/timp-snare.loudness.json independent.json
c++ -std=c++17 -O2 -Iinclude examples/loudness_playback_cost.cpp -o playback_cost
./playback_cost
```

```text
Windows x64 · Clang 23.1.6 -O2 · push + read_live
48000 Hz LR     p50 us    p99 us     max us   > interval / 4096
 32               2.9       3.3      3670.5      1
 64               5.0      71.8      7943.8      6
128               9.2      35.4      4480.2      6
256              17.8      98.7      5010.4      0
512              34.9     190.2      4612.1      0
```

両レートと両チャンネル構成で、生成した12区間と録音1件の差は1e−7 LUまたはdB以内でした。位置、件数、線形ピークは完全一致しました。単体ループで3秒以上処理してから各条件4096ブロックの経過時間を単調時計で測りました。全20条件はexamples/loudness-playback-windows.csvに収録しています。81920回中35回はブロックの再生時間を超えました。経過時間にはOSの待ち時間も含まれ、DAWでの音切れは判定できません。

<a id="compare-loudness-reports-between-hosts"></a>
## DAW間でラウドネスの測定結果を比較する

同じモノまたは左右ステレオのPCMを使い、44100または48000 Hzで同じ区間を指定します。区間の先頭でフィルターを初期化し、レート変換やダウンミックスは行いません。--reportを付けると測定条件と、選択したPCMをチャンネル交互のリトルエンディアンfloat32にしたSHA-256が加わります。音声、時間軸、区間、単位が一致する処理済みレポート同士で、比較対象から基準値を引いた差を表示します。欠測は両方が欠測の場合だけ比較でき、合否のしきい値は設けません。

再ビルド後、sdk/portable-dspから実行します。最初の例では1秒分を、次の例では録音全体を測定します。ピーク検証にはNumPy 2.3.5を使いました。録音は配布元から別途取得します。

```sh
python examples/c-api/portable_dsp_loudness_wav.py timp_snare.wav ./loudness_meter --report --start-frame 441 --frame-count 44100
python examples/c-api/portable_dsp_loudness_wav.py timp_snare.wav ./loudness_meter --report > candidate.json
python examples/c-api/compare_loudness.py examples/c-api/timp-snare.loudness.json candidate.json
python examples/c-api/check_peak_44100.py ./loudness_meter timp_snare.wav
python examples/c-api/check_legacy_loudness.py ./previous_meter ./loudness_meter
```

```text
portable-dsp.loudness/1    loudness-v1.json
portable_dsp::LoudnessMeter
  static capabilities(uint32_t hz, unsigned channels) -> Capabilities { playback, offline }
  reset_selection(uint32_t rate_hz, unsigned channels, uint64_t start_frame, uint32_t max_frames) -> bool
  progress() const -> optional<Progress>
  read_live() const -> optional<Reading>
  read() const -> optional<Reading>
  read_range() const -> Range

bit    1 M    2 S    4 maxima    8 sample_peak    16 true_peak    32 I    64 LRA
       |------------ playback 31 ---------------------------|
       |---------------------- offline 127 ---------------------------------|

timp_snare.wav     44100 Hz   LR   [0,101788)
[0 ------------------------ 101430)       100 ms / 10 ms
[0 -------------------------------- 101788) PCM
M -94.3993 LUFS    I -19.5549 LUFS    S null    LRA null
sample 0.798859 linearFS    true 0.800568 linearFS    -1.932035 dBTP
```

[VSCO-2-CE · timp_snare.wav](https://raw.githubusercontent.com/sgossner/VSCO-2-CE/440300901dfe9275fd84e0b7763af1f8443ae62e/Miscellania%20Raw/Misc%201/timp_snare.wav) · [CC0 1.0](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/LICENSE)

未対応のレートやチャンネル数では両マスクが0になります。再生前に準備し、再生中はメモリを確保しないpushとread_liveを同じスレッドで順番に呼びます。ピークはフィルターのコピーで末尾を処理し、現時点で区間が終わった場合の値を示します。再生中の統合値とゲート通過数は取得できません。統合値はread、LRAはread_rangeでオフライン集計します。各DAWの処理期限は未検証です。

Progressは元の音源のフレーム単位で、開始位置start_frameから指定上限limit_endまでと、受理済みの末尾processed_endまでを返します。末尾は含みません。拒否したブロックでは進みません。loudness_endとmaxima_endは100ミリ秒と10ミリ秒の完了位置です。従来のReadingの位置は選択区間の先頭から数えます。入力前は読み値なし、空のWAV区間はエラーです。無音の線形ピークは0、dBTPはnullです。無音または長さ不足の窓では音量と該当位置がnullです。MとIは400ミリ秒、SとLRAは3秒必要です。ゲート通過なしなら集計値はnull、LRAの対象が1窓なら0 LUです。独立した64倍FFT補間との差は、この録音で0.005879 dB、位置をずらしたパルス5件で最大0.137762 dBでした。

<a id="measure-at-the-source-sample-rate"></a>
## 音源のサンプルレートで測る

44.1 kHzのミックスは、ワーカーを再ビルドして元のモノまたはステレオWAVを渡します。WAVのヘッダーからサンプルレートを読み取り、変換せずに測定します。最大音量区間の開始フレームをsampleRateHzで割ると秒数になります。従来の48 kHzの例も使えます。

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/loudness_meter.cpp -o loudness_meter
python examples/c-api/portable_dsp_loudness_wav.py mix44100.wav ./loudness_meter
```

```text
LoudnessMeter::reset(rate_hz, channels, max_frames) -> bool
rate_hz       10 ms      100 ms     400 ms      3 s      997 Hz S (mono, -20 dBFS)
44100           441        4410      17640   132300      -23.007524 LUFS
48000           480        4800      19200   144000      -23.010286 LUFS
44100 Hz   |-- 1323 frames --|------- 132300 frames -------|
           0               0.03 s                        3.03 s
```

44100または48000 Hz、1または2チャンネル、正のフレーム上限を指定します。ほかのレートではresetは状態を保ってfalseを返し、WAV読み込みはValueErrorになります。--native-floatと--traceの末尾でレートを省略すると48000です。44.1 kHzでは4相補間で176.4 kHz相当のピークを推定します。振幅1、11025 Hz、位相45度の正弦波では+0.0453 dBTPでした。周波数と位相を変えた合成信号4組では、推定値は−0.2924～+0.0453 dBTPでした。

<a id="compare-loudness-range-across-mixes"></a>
## ミックスの音量の変化幅を比べる

同じ曲の同じ範囲で、コンプレッサーをかける前後の音量の変化幅を比べます。LRAが小さいほど、静かな部分と大きな部分の差が小さくなります。集計に残った窓が1つだけの場合も0 LUになるので、窓の数も確認してください。

```cpp
// After reset() and push(), outside the audio callback
const auto range = meter.read_range();
if (range.range_lu) std::printf("%.2f LU", *range.range_lu);
```

```text
LoudnessMeter::Range read_range() const
  std::uint32_t windows, gated_windows
  std::optional<double> low_lufs, high_lufs, range_lu
WAV JSON
  lraWindows, lraGatedWindows, lraLowLufs, lraHighLufs, loudnessRangeLu

1 kHz stereo, 20 s x 5             627 / 971
-20 LUFS                 +-----+              P95  -19.99330 LUFS
-35 LUFS          +------+     +------+       P10  -34.99330 LUFS
-50 LUFS   -------+                   +------ LRA   15.00000 LU
```

[EBU Tech 3342 (2023), §§3–5](https://tech.ebu.ch/docs/tech/tech3342.pdf) · [EBU Loudness test set v05 © EBU](https://tech.ebu.ch/publications/ebu_loudness_test_set)

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/loudness_meter.cpp -o loudness_meter
python examples/c-api/portable_dsp_loudness_wav.py mix.wav ./loudness_meter
python examples/c-api/check_loudness_reference.py --range-only /path/to/ebu-loudness-test-setv05.zip ./loudness_meter
```

ワーカーを再ビルドしてください。オフライン集計では、100ミリ秒刻みで3秒間そろった窓を取り出し、作業メモリを確保して並べ替えます。−70 LUFS以上の窓で平均パワーを求め、そこから20 LU下までを集計に残します。順位の端数を四捨五入し、95パーセンタイルから10パーセンタイルを引きます。対象がなければ上下の値とLRAは空です。最後のコマンドは非商用の内部研究用で、Python 3.11以降と利用許諾を得たZIPが必要です。

<a id="locate-the-loudest-windows"></a>
## 最も音量の大きい区間を探す

ドラムの一打や音の大きいフレーズを確認するときは、開始フレームをsampleRateHzで割った秒数に移動します。下の例を再ビルドすると、Readingの新しい4項目を取得できます。リセットから10ミリ秒刻みで完全な窓を比較し、同値なら最初の区間を残します。無音や長さ不足では値を返しません。直近値とゲートの更新は従来どおり100ミリ秒刻みです。

```text
LoudnessMeter::Reading
  std::optional<double>        max_momentary_lufs, max_short_term_lufs
  std::optional<std::uint32_t> max_momentary_start_frame, max_short_term_start_frame
WAV JSON
  maxMomentaryLufs, maxMomentaryStartFrame, maxShortTermLufs, maxShortTermStartFrame
drums.wav (48 kHz)
  M          [1.10 ---- 1.50) s    -26.3174 LUFS
  S   [0.70 ----------------------------- 3.70) s    -27.8772 LUFS
```

[EBU Loudness test set v05 © EBU](https://tech.ebu.ch/publications/ebu_loudness_test_set) · [EBU Tech 3341 (2023), Table 1](https://tech.ebu.ch/docs/tech/tech3341.pdf#page=8)

```sh
python examples/c-api/check_loudness_reference.py /path/to/ebu-loudness-test-setv05.zip ./loudness_meter
```

検証例は非商用の内部研究用です。Python 3.11以降と、利用条件に同意して別途取得したZIPを使います。SHA-256を確認し、再生せずに読み込みます。ステレオ60ファイルで試験1～5、7～23の絶対値を照合しました。多チャンネルの試験6、相対表示、ラウドネスレンジは対象外です。

<a id="measure-loudness-and-true-peak-at-48-khz"></a>
## 48 kHzのラウドネスとTrue Peakを測る

書き出し前のモノまたはステレオのミックスを調べます。C++17の例を実行すると2種類の合成音を測定できます。手元の48 kHzのPCM16またはPCM24 WAVを測るには、Pythonの読み込み例にビルドした実行ファイルのパスを渡します。Windowsでは拡張子.exeを付けます。元の音声やサンプルレートは変更しません。

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/loudness_meter.cpp -o loudness_meter
./loudness_meter
python examples/c-api/portable_dsp_loudness_wav.py mix.wav ./loudness_meter
```

```text
#include <portable_dsp/loudness_meter.hpp>
portable_dsp::LoudnessMeter
  bool reset(uint32_t rate_hz, unsigned channels, uint32_t max_frames)
  bool push(const float* pcm, size_t frames)
  optional<Reading> read() const
  reset: 48000 Hz, 1 or 2 channels, max_frames > 0, allocation may throw
  push: finite interleaved floats, 1..remaining frames, headroom allowed
  false -> invalid input, no samples consumed
  read: nullopt before input
  Reading: frames, loudness_end_frame, blocks, gated_blocks, sample_peak,
           true_peak, true_peak_dbtp, momentary_lufs, short_term_lufs, integrated_lufs
  measure_wav(source, executable) -> dict

997 Hz mono    |---- -20 dBFS ----| -60 dBFS |
               0 s               2 s        3 s
M (400 ms)                         [--------]   -63.0107 LUFS
S (3 s)        [----------------------------]   -24.7710 LUFS
I (-70 LUFS, -10 LU)       20 / 27 blocks       -23.3489 LUFS
12 kHz, 45 deg   sample -3.0103 dBFS   4x +0.0447 dBTP
```

[ITU-R BS.1770-5, Annexes 1–2](https://www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.1770-5-202311-I%21%21PDF-E.pdf) · [EBU Tech 3341](https://tech.ebu.ch/loudness)

直近の400ミリ秒と3秒の完全な窓を100ミリ秒刻みで測ります。全体値には2段階のゲートを通った400ミリ秒の窓を使います。無音、通過窓なし、長さ不足は値なしで区別します。ピークは末尾の端数も含め、補間器のコピーにゼロを与えて残りを計算します。理論ピークが0 dBの12 kHz正弦波で得た+0.0447 dBTPには補間誤差が含まれます。resetでメモリを確保し、履歴全体を調べるreadは音声コールバックの外で実行します。正式な規格適合は未検証です。

<a id="track-a-frequency-band-over-time"></a>
## 帯域レベルの変化とピーク保持を確認する

帯域ごとにメーターを用意します。モノはSpectrumAnalyzer、Mid、Side、ステレオはStereoAnalyzerのreadyフレームを順番に渡します。ステレオのパワーはMidとSideの合計で、左右のパワーの平均に相当します。ビンの中心周波数で帯域を選びます。上端を含まない周波数範囲では、両端をbin_hzで割ってそれぞれ切り上げます。

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/band_meter.cpp -o band_meter
./band_meter
```

```text
#include <portable_dsp/band_meter.hpp>
portable_dsp::BandMeter
  bool reset(uint32_t rate_hz, Source source, size_t first_bin, size_t end_bin,
             double attack_ms=10, double release_ms=150, uint32_t hold_ms=500)
  bool push(const SpectrumAnalyzer::Frame&, Reading&)
  bool push(const StereoAnalyzer::Frame&, Reading&)
  Reading: start_frame, end_frame_exclusive, peak_start_frame, rms, smoothed_rms, held_rms
  Source: mono | mid | side | stereo
  rate_hz > 0, 0 <= first_bin < end_bin <= 513, 0..60000 ms
  false -> invalid settings, clock, sequence, source or selected power
           state and output unchanged

48 kHz   Side [63,66)   3000 Hz   attack 0 ms   release 40 ms   hold 30 ms
start_frame    rms       smoothed_rms    held_rms
       1024    0.176777      0.176777    0.176777
       2048    0.000000      0.148304    0.176777
       2560    0.000000      0.129792    0.000000
```

![Side帯域の実効値、平滑値、保持値](../../../../../sdk/portable-dsp/examples/band_meter.svg)

初回の測定値で表示を初期化します。パワーの上昇時と下降時に別々の時定数で平滑化してから平方根を取ります。0を指定した方向は平滑化しません。保持するのは平滑化前の帯域実効値です。同じ値以上になると保持時間が更新されます。期限に達した最初の測定値で置き換えるため、保持値が平滑値を下回ることもあります。シーク後はリセットしてください。True Peakの測定には使えません。

<a id="check-stereo-cancellation-in-mono"></a>
## モノ再生で消える成分を調べる

ステレオ幅を広げた後にバスの音を確認します。再生前に左右の組ごとにC++17解析器を用意し、ブロックをまたいで左右同時刻の値を渡します。シーク時はリセットします。最初の1024サンプルがそろうと、以後256サンプルごとに結果が更新されます。全体の相関が正でも特定の周波数で音が打ち消される場合があります。

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/stereo_meter.cpp -o stereo_meter
./stereo_meter
```

```text
#include <portable_dsp/stereo_analyzer.hpp>
portable_dsp::StereoAnalyzer
  bool reset(uint32_t sample_rate_hz, uint64_t first_frame = 0)
    false: zero rate or first_frame > UINT64_MAX - 1024, state unchanged
  Status push(float left, float right, Frame& output)
    invalid: no reset, nonfinite sample or clock overflow, neither input consumed
    collecting: output unchanged
    ready: [start_frame, end_frame_exclusive), bin_hz, left_rms, right_rms,
           mid_rms, side_rms, optional<double> correlation
           spectrum[0..512]: mid_power, side_power, optional<double> phase_rad

48 kHz       L         R       |phase|     Mid=(L+R)/2    Side=(L-R)/2
 750 Hz    +0.50     +0.50        0°         +0.50             0
3000 Hz    +0.25     -0.25      180°           0              +0.25
correlation +0.600000                RMS    0.353553         0.176777
```

実効値と時間差ゼロの正規化相関は窓関数を掛けず、直流成分も含めます。片側が無音なら相関は未定義です。位相差は右から左の位相を引いたラジアン値で、どちらかの補正済みビン振幅が0.000001未満なら未定義です。帯域ではHann窓の片側パワーを合算します。この例では左右の平均を取ると3000 Hzの音が消えます。単一周波数の位相差だけでは遅延時間を一意に決められません。

<a id="monitor-a-continuous-audio-spectrum"></a>
## 連続する音声のスペクトルを測る

エフェクトの入出力比較、トラックやバスのスペクトル表示、音源の倍音の確認に使えます。処理前にチャンネルごとにC++17の解析器を作り、ブロックをまたいで使います。シーク時はリセットします。最初の1024サンプル以降は256サンプルごとに結果を取得できます。フレームが更新されるのはreadyのときだけです。表示に必要な値を別のバッファにコピーします。

```cpp
#include <portable_dsp/spectrum_analyzer.hpp>
using Meter = portable_dsp::SpectrumAnalyzer;
Meter meter;
Meter::Frame frame;
if (!meter.reset(48000, 0)) return 1;
for (float sample : samples) {
    const auto state = meter.push(sample, frame);
    if (state == Meter::Status::invalid) return 1;
    if (state == Meter::Status::ready) consume(frame);
}
```

```text
bool reset(uint32_t sample_rate_hz, uint64_t first_frame = 0)
  false -> rate == 0 or first_frame > UINT64_MAX - 1024 (state unchanged)
Status push(float sample, Frame& output)
  invalid -> no reset, nonfinite input or clock overflow (no advance)
  collecting -> incomplete window or hop
  ready -> [start_frame, end_frame_exclusive), peak, rms, bin_hz,
           spectrum[513], amplitude[513], power[513]

48 kHz   750 Hz       3000 Hz
           |             |
        0.500000      0.250000      amplitude
           |             |
        0.353553      0.176777      band RMS
           +---sqrt(a²+b²)---+
                0.395285            RMS
```

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/spectrum_meter.cpp -o spectrum_meter
./spectrum_meter
```

ピークと実効値は元のサンプルから計算します。複素FFTには周期的なHann窓を使います。周波数はビン番号にbin_hzを掛けた値です。amplitudeはビン中心にある単独の正弦波のピーク振幅を示します。帯域内のpowerの合計の平方根が窓で重み付けしたレベルです。例では1500 Hzで分けています。音程やノートの検出は不要です。

<a id="measure-pitch-and-level-in-a-pcm-window"></a>
## PCMの一区間で音程と音量を調べる

c-api の実行例ディレクトリで試せるPythonの試作です。正規化した1チャンネル分のサンプルを渡します。チャンネル番号と先頭フレームは元の録音上の位置を示します。

```python
from portable_dsp_analysis import analyze_pcm_window
import math

pcm = [0.5 * math.sin(math.tau * 440 * i / 16000) for i in range(1600)]
result = analyze_pcm_window(pcm, sample_rate_hz=16000, start_frame=3200)
print(result["pitchHz"], result["peak"], result["rms"])
```

```text
analyze_pcm_window(samples, *, sample_rate_hz, start_frame, channel=0,
                   min_hz=80.0, max_hz=1000.0, cache=None) -> dict
ValueError: 1 <= min_hz < max_hz <= sample_rate_hz / 4  (required)
            L = ceil(sample_rate_hz / min_hz) <= 1024
            3L + 1 <= len(samples) <= 4096
PCM 16 kHz   3200 |~~~~ 440 Hz ~~~~| 4800 (exclusive)
                  +-> pitchHz 440.108   peak 0.5   rms 0.353553
```

サンプルは−1から1の有限値、位置は0始まりの整数です。ピークと実効値には直流成分を含め、音程の推定時には取り除きます。推定できない場合は音程をnullとし、理由を返します。周期性から音源の分離状態は判断できません。

<a id="reuse-unchanged-pcm-windows"></a>
## 変更のないPCM区間を再利用する

PCM解析、WAVの音程推定、ピッチカーブ、ノート候補の実行例で、オフライン処理のワーカーごとにメモリ内のキャッシュを共有できます。毎回入力を検査し、選択チャンネルのサンプルをリトルエンディアンの倍精度浮動小数点数にしてSHA-256を計算します。ハッシュ、フレーム範囲、チャンネル、サンプルレート、音程の探索範囲、エンジンが一致したときに再利用します。WAVは毎回読み込みます。キャッシュを破棄すると記録も消えます。

```python
from portable_dsp_analysis import PcmWindowCache, analyze_pcm_window

cache = PcmWindowCache(capacity=64)
pcm = [0.0] * 1024
options = dict(sample_rate_hz=16000, start_frame=0, cache=cache)
first = analyze_pcm_window(pcm, **options)
assert analyze_pcm_window(pcm.copy(), **options) == first
pcm[0] = 0.25
assert analyze_pcm_window(pcm, **options)["peak"] == 0.25
assert (cache.hits, cache.misses) == (1, 2)
```

```text
WAV     [440 Hz] [440 Hz] [440 Hz]
           |        |        |
edit    [440 Hz] [silence] [440 Hz]
         reuse    compute   reuse
```

容量は解析窓の数で指定します。1〜4096の整数以外はValueErrorです。最後に使ってから最も時間が経った窓から外します。cacheを省略すると従来どおり毎回解析します。戻り値は毎回独立した辞書です。

<a id="estimate-a-pitch-contour-from-a-pcm-wav"></a>
## 単音WAVのピッチ推移とノート候補を確認する

[Pythonの実行例](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py)は、選択した1チャンネルをオフラインで解析します。区間ごとに元のフレーム位置、ピッチ（Hz）、周期性をJSONで返します。推定できなかった区間にも位置と理由が残ります。

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py examples/sdk/anchored-sustain/source.wav --start-frame 0 --frame-count 2048 --hop-frames 2048 --window-count 8
```

<a id="preview-note-candidates-on-the-source-frame-grid"></a>
### 元のフレーム位置でノート候補を確認する

`--min-note-windows 2` を使うと、A4を440 Hzとした最も近いMIDI音高が2区間以上続く箇所をノート候補にまとめます。無音や音高の変化で候補を区切ります。終了フレームは候補の範囲に含めず、時刻の精度は区間長に従います。

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py examples/sdk/anchored-sustain/source.wav --start-frame 0 --frame-count 2048 --window-count 8 --min-note-windows 2
```

<a id="align-wav-note-candidates-to-the-score"></a>
### WAVのノート候補をスコアのTickに合わせる

この実行例には、新しいCoreのSource Tick APIを含む開発版が必要です。このチェックアウトのPython SDKを使い、同じソースからJavaScript SDKをビルドしてください。APIはスコアの記述順で分数の位置を返し、最後のテンポ変更より先もそのテンポで計算します。グリッドへの丸めやクリップへの配置は呼び出し側が指定します。

Python SDKをインストールした環境で、リポジトリのルートから実行します。1つ目のコマンドでノート候補を作り、2つ目でスコア上の位置を確認します。`--wav-origin-tick` はWAVのフレーム0に対応させるSource Tickです。スコアのテンポに従い、境界のTickを分数で返します。

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py examples/sdk/anchored-sustain/source.wav --start-frame 0 --frame-count 2048 --window-count 8 --min-note-windows 2 > note-candidates.json
python examples/sdk/preview-audio-note-alignment.py examples/6.0/a-path-into-the-chorus.ostf note-candidates.json --wav-origin-tick 960 --snap-ticks 120
```

`--snap-ticks 120` は120 Tick間隔のグリッドに丸めた場合の位置と、元の位置との差を表示します。ちょうど中間なら偶数番目のグリッドを選びます。両端が同じ位置に丸まった候補には専用の状態を返し、元の境界を保持します。プレビューはスコアの記述順で計算し、入力ファイルは読み取り専用です。

<a id="stage-wav-note-candidates-in-an-empty-clip"></a>
### WAVのノート候補を空のクリップに保存する

上のWAV実行例で作ったノート候補のJSONを使います。最初のコマンドでグリッドに合わせた位置を確認してから、2つ目を実行します。スコアと解析の原本を使って位置を再計算し、候補がすべて収まる場合にだけ別ファイルを作ります。開発版SDKの公開Core APIで保存候補を作成します。

```sh
python examples/sdk/preview-audio-note-alignment.py examples/sdk/composition-with-intro.ostf note-candidates.json --wav-origin-tick 1440 --snap-ticks 120 > reviewed-alignment.json
python examples/sdk/preview-audio-note-alignment.py examples/sdk/composition-with-intro.ostf note-candidates.json --review reviewed-alignment.json --track lead --clip lead-1 --stage-output candidate.ostf
```

対象はテイクグループがない有効なメロディートラック内の、有効で空のクリップです。同じトラックに重なる既存ノートがある場合は保存候補の作成を拒否します。対象のノート配列だけを書き換え、ベロシティは未設定です。この例ではMIDI音高69をSource Tick 1440から1800までのノートとして再読込できます。

<a id="review-and-stage-wav-note-candidates-in-javascript"></a>
<a id="stage-wav-note-candidates-in-javascript"></a>
### JavaScriptでWAVのノート候補を確認して保存する

同じWAV解析JSONを使います。リポジトリのルートで `npm ci --prefix sdk/typescript` と `npm run build --prefix sdk/typescript` を実行してください。配布済みのnpmパッケージを使う場合は、導入先のパッケージディレクトリを `OSTF_TEST_INSTALLED_NPM` で指定できます。

```sh
node examples/sdk/preview-audio-note-alignment.mjs examples/sdk/composition-with-intro.ostf note-candidates.json --wav-origin-tick 1440 --snap-ticks 120 > reviewed-alignment-js.json
node examples/sdk/preview-audio-note-alignment.mjs examples/sdk/composition-with-intro.ostf note-candidates.json --review reviewed-alignment-js.json --track lead --clip lead-1 --stage-output candidate-js.ostf
```

PythonとJavaScriptは互いに作成したプレビューを読み込んで保存候補を作れます。両方の参照例が公開Core APIで保存候補を作成します。Windowsでは、JSONの値、拒否する入力、候補スコアのバイト列を照合しました。WAV自体のピッチ推定はPythonで行います。

<a id="measure-128-pitch-bends-per-block"></a>
## 1ブロック128件のPitch Bendを測る

同じ実行例に `--sine-poly-bend-benchmark` を指定します。48 kHzの256フレームごとに、8チャンネルへ各16件のPitch Bendを送ります。ウォームアップ後に各経路の2万回の処理時間を測り、独立DSPとCLAPのFloat32出力が一致することを確認します。

Windows x64、Clang 23.1.6のReleaseビルドでの測定です。スレッドの待ち時間も含みます。1ブロックの周期は約5333 µsです。

| 処理経路 | 中央値 µs | P99 µs | 最大 µs | 周期超過 |
| --- | ---: | ---: | ---: | ---: |
| Portable DSP | 26.2 | 130.7 | 27710.1 | 9 |
| CLAP | 43.9 | 308.1 | 7653.6 | 11 |

<a id="measure-polyphonic-clap-note-volume"></a>
<a id="measure-128-held-note-volume-events-per-block"></a>
## 1ブロックあたり128件のノート音量イベントを測る

48 kHzの256フレームに、異なる音程の8ノートへ16件ずつ音量イベントを送ります。倍率は0.5と2を交互に使います。独立DSPとCLAPで連続128ブロックのステレオ出力が一致することを確認し、ウォームアップ後に各経路2万回の処理時間を測ります。

```sh
./clap-build/portable_dsp_clap_test \
  ./clap-build/portable_dsp_sine_poly_clap.clap --sine-poly-volume-benchmark
```

Windows x64、Core i5-6600、Clang 23.1.6のReleaseビルドで3回測定しました。経過時間にはOSのスケジューリングが含まれ、バッファ時間は5.33 msです。

| 経路 | 中央値 µs | P99 µs | 5.33 ms超過の回数 |
| --- | ---: | ---: | ---: |
| Portable DSP | 29.8–31.1 | 104.8–142.6 | 5、0、1 |
| CLAP | 30.4–31.8 | 108.7–157.2 | 4、4、1 |

<a name="score-pitch-bend-audition"></a>

<a id="audition-a-saved-score-pitch-bend"></a>
## CoreのPitch Bendを独立DSPで試聴する

CoreはMIDIの `value14` を保存し、8192が中央です。試聴側は受信側のベンド幅を明示し、0を下限、16383を上限に対応させます。SDKでクリップと対象ノートを照合し、曲中のSource Tickをテンポに従ってサンプル位置に直します。独立DSPに渡すのは変換後のHzです。

| イベント | Source Tick | サンプルフレーム | Hz |
| --- | ---: | ---: | ---: |
| 基準音 | 240 | 12000 | 440.00 |
| 上限 | 480 | 24000 | 493.88 |
| 下限 | 720 | 36000 | 392.00 |
| 中央 | 960 | 52000 | 440.00 |
| ノートオフ | 1200 | 68000 | |

```sh
python examples/sdk/preview-pitch-bend.py examples/sdk/pitch-bend-audition.ostf bend.json --bend-range 2
node examples/sdk/preview-pitch-bend.mjs examples/sdk/pitch-bend-audition.ostf bend-js.json --bend-range 2
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY bend.json bend.wav
```

この例は発音中の1音に明示的に結び付いたベンドを試聴します。MIDI受信側の状態やプラグインの再生はホストが扱います。 [Coreの例](../../../../../examples/sdk/pitch-bend-audition.ostf) · [Pythonの処理](../../../../../examples/sdk/preview-pitch-bend.py)

両言語でSDKのサンプル位置APIを使い、元の小数BPMから計算します。ちょうど半フレームなら偶数側を選びます。このサンプルでは両言語のイベント値とWAVが一致しました。 [JavaScript](../../../../../examples/sdk/preview-pitch-bend.mjs)

<a name="c-api-for-resetting-processors-and-rendering-a-voice-pool"></a>
<a id="c-processor-lifecycle"></a>

## C APIで履歴をリセットし、複数のボイスをレンダリングする

[Cヘッダー](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

| API | 用途 |
|---|---|
| `portable_dsp_c_capability_id` | インストール済みライブラリの機能IDを列挙する。 |
| `portable_dsp_c_delay_process_planar` | ディレイをチャンネル別のFloat32入出力で処理する。 |
| `portable_dsp_c_delay_reset` | ディレイの履歴を消去する。 |
| `portable_dsp_c_low_pass_reset` | ローパスフィルターの履歴を消去する。 |
| `portable_dsp_c_biquad_reset` | バイクワッドフィルターの履歴を消去する。 |
| `portable_dsp_c_low_pass_process_planar` | 1次ローパスをチャンネル別に処理する。 |
| [`portable_dsp_c_low_pass_set_cutoff`](#change-the-cutoff-through-c-and-python) | 処理中のローパスのカットオフを変更する。 |
| `portable_dsp_c_biquad_process_planar` | バイクアッドをチャンネル別に処理する。 |
| `portable_dsp_c_fir_process_planar` | FIRをチャンネル別に処理する。 |
| `portable_dsp_c_fir_reset` | FIRフィルターの履歴を消去する。 |
| `portable_dsp_c_compressor_process_planar` | 左右別のFloat32バッファを1つの検出器で圧縮する。 |
| `portable_dsp_c_compressor_reset` | コンプレッサーのエンベロープを初期化する。 |
| `portable_dsp_c_sample_peak_limiter_process_planar` | 左右別のFloat32バッファを同じ連動リミッターで処理する。 |
| `portable_dsp_c_sample_peak_limiter_drain_planar` | 先読みで保留した出力をチャンネル別バッファに取り出す。 |
| `portable_dsp_c_sample_peak_limiter_reset` | サンプルピークリミッターのエンベロープを初期化する。 |
| `portable_dsp_c_sine_voice_pool_render` | 指定の出力バッファーに1ブロックをレンダリングする。イベントを処理する空きボイスがない場合、出力とボイス状態は呼び出し前の値を保つ。 |
| `portable_dsp_c_sine_voice_render_planar` | 単音をチャンネル別のFloat32バッファに出力する。 |
| `portable_dsp_c_sine_voice_pool_render_planar` | 複音をチャンネル別のFloat32バッファに出力する。 |
| `portable_dsp_c_sine_voice_pool_reset` | 確保済みのプールを再利用できるよう、動作中のボイスを初期化する。 |
| `portable_dsp_c_sine_voice_pool_destroy` | オーディオのコールバック外でプールとメモリーを解放する。 |

<a id="parametric-eq-wav"></a>
<a id="offline-parametric-eq"></a>
## オフラインのパラメトリックEQ

250 Hzのこもりを抑え、3 kHzの輪郭を強めます。--band に周波数（Hz）、Q、ゲイン（dB）を順に指定し、固定のベル型フィルターを1～8段使えます。保存先は新規ファイルに限り、クリッピング時は書き出しを中止します。 モノラルとステレオのPCM16・PCM24に対応。32ビット容器の24ビット音声は3バイト詰めで保存します。メタデータの複製とリアルタイム制御は対象外です。

[`portable_dsp_parametric_eq_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_parametric_eq_wav.py) · [`parametric_eq_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/parametric_eq_demo.py)

```sh
cd sdk/portable-dsp/examples/c-api
python parametric_eq_demo.py LIBRARY eq-demo
python portable_dsp_parametric_eq_wav.py LIBRARY eq-demo/dry.wav result.wav --band 250 1 -6 --band 3000 1.2 5
```

`LIBRARY` = Portable DSP C ABI 1 (.dll / .so / .dylib) · `dry.wav` → `wet.wav` · 48 kHz · 4 s

![20周波数のゲイン実測値](../../../../../sdk/portable-dsp/examples/c-api/eq-response.svg)

250 Hz → −5.975 dB · 3 kHz → +4.956 dB

<a id="crossfade-two-eq-settings"></a>
## 2つのEQ設定を滑らかに切り替える

インストール済みのライブラリを使うC++例に新しいWAVの保存先を渡します。2組の8バンドEQでステレオの全フレームを処理し、500ミリ秒かけて暗い音から明るい音に移ります。2.25秒付近で方向を2回変え、そのつど現在の混合比から切り替えを続けます。操作対象は混合比のみで、個々のバンドの変更やホストとの連携は含みません。

[`eq_morph.cpp`](../../../../../sdk/portable-dsp/examples/standalone/eq_morph.cpp)

```sh
cmake --build example-build --target portable_dsp_eq_morph
ctest --test-dir example-build -R eq_morph --output-on-failure
./example-build/portable_dsp_eq_morph morph.wav
```

```text
A ── EQ × 8 ── × (1 − mix) ──┐
                              + ── morph.wav
B ── EQ × 8 ── × mix ─────────┘
mix   0 → 1 → 0.75 → 1 → 0
```

<a id="stereo-and-ping-pong-delay"></a>
## ステレオディレイとピンポンディレイ

同じフレーズを6秒ずつ聴き比べます。ステレオでは左が250ミリ秒、右が375ミリ秒の間隔で独立して響きます。ピンポンでは250ミリ秒ごとに反対側へ音が移ります。原音と反響を半分ずつ混ぜ、反響の振幅は繰り返すたびに半分になります。保存先には新しいファイル名を指定してください。図は左だけに振幅1の信号を1フレーム入れたときの出力です。

[`stereo_echo.cpp`](../../../../../sdk/portable-dsp/examples/standalone/stereo_echo.cpp) · 48 kHz · PCM16

```text
ms                0       250       500       750
Stereo     L    0.500    0.500     0.250     0.125
           R    0        0         0         0
Ping-pong  L    0.500    0         0.250     0
           R    0        0.500     0         0.125
```

```sh
cmake --build example-build --target portable_dsp_stereo_echo
ctest --test-dir example-build -R stereo_echo --output-on-failure
./example-build/portable_dsp_stereo_echo dry dry.wav
./example-build/portable_dsp_stereo_echo stereo stereo.wav
./example-build/portable_dsp_stereo_echo ping-pong ping-pong.wav
```

<a id="set-delay-time-by-note-value"></a>
### 音符の長さで反響の間隔を決める

新しいWAVの保存先に続けて、四分音符を1拍とする固定テンポ（20～400 BPM、小数第3位まで）と音符を指定します。1/4、1/8、1/16の末尾にピリオドを付けると付点、tを付けると三連符になります。ステレオでは右用の音符を追加でき、ピンポンでは左右共通の間隔を使います。48 kHzのフレーム数に四捨五入します。テンポに合わせて変わるのは反響の間隔だけです。原音は同じで、反響が残っていても6秒で書き出しを終了します。

```text
120 BPM     0 ms     166.67 ms     250 ms     333.33 ms     375 ms     500 ms
1/8t        L          R                        L                        R
1/8         L                        R                                   L
1/8.        L                                                 R
```

```sh
./example-build/portable_dsp_stereo_echo ping-pong eighth.wav 120 1/8
./example-build/portable_dsp_stereo_echo ping-pong dotted.wav 120 1/8.
./example-build/portable_dsp_stereo_echo ping-pong triplet.wav 120 1/8t
./example-build/portable_dsp_stereo_echo stereo split.wav 123.456 1/4t 1/16.
```

<a id="tape-delay"></a>
## テープディレイ

同じ6秒のフレーズを120 BPMで聴き比べます。最初の2例は8分音符で、原音と反響が半分ずつです。テープモードは音符の長さを中心に反響の間隔を揺らし、繰り返すたびに飽和処理とローパスフィルターで音を丸くします。左右の揺れは共通で、音声の履歴は別々です。最後の例は付点8分音符で反響を長く残します。

```text
          0.7 Hz ±48 frames + 6.1 Hz ±4 frames
                         ↓
in ──┬── (+) ── delay ── tanh ── LP 3.2 kHz ──┬── × wet ──┐
     │    ↑                                   │           │
     │    └──────────── × feedback ────────────┘           (+) ── out
     └──────────────────── × (1 − wet) ───────────────────┘
```

BPMと音符の後に、フィードバック（0～95%）と反響の割合（0～100%）を整数で順に指定します。両方を省略すると各50%です。反響を0%にすると原音のサンプルがそのまま残ります。新しいファイル名を使ってください。48 kHzのWAVは反響が残っていても6秒で終了します。

```sh
./example-build/portable_dsp_stereo_echo stereo clean.wav 120 1/8
./example-build/portable_dsp_stereo_echo tape tape.wav 120 1/8
./example-build/portable_dsp_stereo_echo tape long.wav 120 1/8. 75 65
```

<a id="stereo-chorus"></a>
## ステレオコーラス

中央に定位する同じ和音を原音、標準、広がりを強めた設定で聴き比べます。各チャンネルで原音に15ミリ秒を中心に揺れる遅延音を混ぜ、右の揺れを指定した角度だけ進めます。新しい保存先を使い、4つの整数をすべて指定するか、すべて省略します。速さの40は0.40 Hzです。

```text
L ── dry + delay (15 ms ± depth, 0°)    ── L
R ── dry + delay (15 ms ± depth, phase) ── R

          rate (0.01 Hz)   depth (ms)   phase (°)   wet (%)
          1–500            0–10         0–180       0–100
chorus    40               3            90          40
wide      65               5            180         45
```

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo chorus chords.wav 40 3 90 0
./example-build/portable_dsp_stereo_echo chorus chorus.wav
./example-build/portable_dsp_stereo_echo chorus wide.wav 65 5 180 45
```

この6秒の和音（48 kHz、PCM16）で左右を平均すると、ステレオ両チャンネルの実効値に比べて標準で0.71 dB、広がりを強めた設定で0.98 dB下がりました。変化量は素材によって異なります。

<a id="stereo-flanger"></a>
## ステレオフランジャー

同じ6秒の和音でフィードバックの正負を聴き比べます。遅延時間は2.5ミリ秒を中心に揺れ、負の設定では戻す信号の極性が反転します。ループに入れる原音の倍率は1からフィードバック係数の絶対値を引いた値です。直接出力する原音にはこの補正をかけません。

新しいファイル名を使い、5つの整数をすべて指定するか、省略して下記の標準値を使います。深さとフィードバックを0、混合比を50%にすると、48 kHzで最初の120フレームを過ぎてから200 Hzの音が打ち消され、400 Hzの音は元の振幅で残ります。

```text
          rate (0.01 Hz)   depth (0.1 ms)   phase (°)   feedback (%)   wet (%)
          1–500            0–24             0–180       −95…95         0–100
default   25               20               90          55             50

L delay   0.5 ms ←──── 2.5 ms ────→ 4.5 ms
R delay   0.5 ms ←──── 2.5 ms ────→ 4.5 ms   (+90°)
```

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo flanger dry-chords.wav 25 20 90 55 0
./example-build/portable_dsp_stereo_echo flanger flanger.wav
./example-build/portable_dsp_stereo_echo flanger negative.wav 25 20 90 -55 50
```

<a id="stereo-phaser"></a>
## ステレオフェイザー

原音の和音に、オールパスフィルターを直列に通した音を混ぜます。各段の周波数は1 kHzを中心に動き、標準の深さ（上下24半音）では250 Hzから4 kHzまで変化します。右の揺れが左より90度先行します。保存先は新規ファイルにし、6つの整数はまとめて指定するか、すべて省略します。

```text
          stages    rate (0.01 Hz)   depth (semitones)   phase (°)   feedback (%)   wet (%)
          2/4/6/8   1–500            0–36                0–180       −90…90         0–100
default   4         30               24                  90          25             50

250 Hz ←──── 1 kHz ────→ 4 kHz
         −24       +24
```

段数の違いを聴くには最初の数値だけを変えます。深さとフィードバックを0、混合比を50%に固定すると、1 kHzの音は2段と6段で打ち消され、4段と8段では元の振幅で残ります。

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo phaser dry-phaser.wav 4 30 24 90 25 0
./example-build/portable_dsp_stereo_echo phaser four.wav
./example-build/portable_dsp_stereo_echo phaser eight.wav 8 30 24 90 25 50
./example-build/portable_dsp_stereo_echo phaser negative-six.wav 6 30 24 90 -35 50
```

<a id="tremolo-and-auto-pan"></a>
## トレモロとオートパン

同じ6秒の和音で聴き比べます。トレモロは左右の音量を同時に変えます。オートパンは中央から右へ動き始めます。左右に同じ音が入るときは、片側のゲインを最大で√2倍にして左右の信号の二乗和を保ちます。左右の信号は混ぜません。

```text
120 BPM · 1/4 · 100%
ms              0       125       250       375       500
Tremolo L+R     1       0.5       0         0.5       1
Auto Pan L      1       0         1         √2        1
Auto Pan R      1       √2        1         0         1
```

新しい保存先に続けて波形（sineは正弦波、triangleは三角波）、深さ（0～100%）、速さ（0.01 Hz単位で1～999）を指定します。速さの代わりに固定BPMと音符を指定すると、音符1つが1周期になり、フレーム未満の端数も保持します。標準は正弦波で、トレモロが75%・4 Hz、オートパンが100%・0.5 Hzです。

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo tremolo chords.wav sine 0 400
./example-build/portable_dsp_stereo_echo tremolo tremolo.wav
./example-build/portable_dsp_stereo_echo auto-pan auto-pan.wav
./example-build/portable_dsp_stereo_echo tremolo tremolo-sync.wav triangle 85 123.456 1/8.
./example-build/portable_dsp_stereo_echo auto-pan auto-pan-sync.wav triangle 85 123.456 1/8.
```

<a id="room-and-hall-reverb"></a>
## ルームとホールの残響

同じ6秒のフレーズを小部屋とホールで聴き比べます。プリディレイの後に最初の反射音が届き、続く初期反射に8本の遅延線で作る残響が重なります。新規ファイル名を使い、5つの整数をまとめて指定するか、すべて省略します。減衰時間は低域の設計値を0.01秒単位で指定します。カットオフは反響が戻るたびに適用され、幅を0にすると残響だけが中央に集まります。

```text
        pre (ms)   decay (0.01 s)   cutoff (kHz)   width (%)   wet (%)
        0–200      20–600           1–20           0–100       0–100
room    8          90               9              100         40
hall    35         300              6              100         40

−60 dB    0         0.5        1.0        1.5        2.0 s
room      ├────────────┤ 0.58
hall      ├─────────────────────────────────────┤ 1.75
```

インパルスモードは左に振幅0.5の信号を1フレーム入れ、標準では残響だけを書き出します。48 kHzのステレオPCM16のエネルギーを末尾から積算し、−5 dBから−25 dBまでの時間を3倍した60 dB減衰時間の推定値は、ルームが0.58秒、ホールが1.75秒でした。原音の後に設定した減衰時間と0.5秒を加えて保存します。

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo dry dry.wav
./example-build/portable_dsp_stereo_echo room room.wav
./example-build/portable_dsp_stereo_echo hall hall.wav
./example-build/portable_dsp_stereo_echo room-ir room-ir.wav
./example-build/portable_dsp_stereo_echo hall-ir hall-ir.wav
./example-build/portable_dsp_stereo_echo room-ir mono-ir.wav 0 90 9 0 100
```

<a id="plate-reverb"></a>
## プレートリバーブ

ルーム、ホールと同じ6秒のフレーズで聴き比べます。左右それぞれ6段のオールパスフィルターで音を拡散し、8本の遅延線に送ります。標準設定はプリディレイ15ミリ秒、低域の減衰時間2.2秒、カットオフ12 kHz、幅100%、残響の割合40%です。インパルス応答は標準で残響だけを書き出します。

左だけに振幅0.5のインパルスを入れ、プリディレイ後の50ミリ秒を1ミリ秒ずつ区切りました。下図は左右どちらかが−60 dBFSに達した区間数です。エネルギーが−5 dBから−25 dBに下がる時間から推定した60 dB減衰時間は1.51秒でした。特定の金属板の実測データは使用していません。

```text
Room    24/50  ████████████████████████
Hall     7/50  ███████
Plate   50/50  ██████████████████████████████████████████████████
```

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo plate plate.wav
./example-build/portable_dsp_stereo_echo plate-ir plate-ir.wav
./example-build/portable_dsp_stereo_echo plate-ir narrow-plate.wav 0 220 12 0 100
```

<a id="overdrive-distortion-and-fuzz"></a>
## オーバードライブ、ディストーション、ファズ

単体のC ABIライブラリと16～96 kHzのモノラルまたはステレオPCM16・PCM24 WAVを使います。最初のコマンドは新規フォルダーに実効値を揃えた4音源を作り、次のコマンドは手持ちの音源を処理します。既存ファイルへの上書きとクリッピングを伴う書き出しは拒否します。元のフレーム数を維持し、メタデータは複製しません。32ビット容器の24ビット音声は3バイト詰めで保存します。

[`drive_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/drive_demo.py) · [`portable_dsp_drive_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_drive_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python drive_demo.py LIBRARY drive-demo
python portable_dsp_drive_wav.py LIBRARY input.wav output.wav fuzz --drive 24 --tone-hz 6000 --level 0.22 --mix 1
```

加工音は4倍のレートに補間し、歪みを加え、直流成分を除去して高域を抑えてから元のレートに戻します。原音の位相補償はありません。driveは入力倍率、tone-hzはナイキスト周波数未満のカットオフ、levelは加工音の倍率、mixは加工音の割合です。図は48 kHz、振幅0.25の500 Hz正弦波を各標準設定で処理したときの基本波に対する第3倍音です。

```text
                drive (0,64]    H3 (dBc)       −30                      0
overdrive       4               −23.50         ██████
distortion      10              −11.57         ██████████████████
fuzz            24               −9.78         ████████████████████

tone-hz [20, Fs/2)     level [0,1]     mix [0,1]     block-frames [1,65536]
```

<a id="bit-crusher"></a>
## ビットクラッシャー

48 kHzのリフで、6ビット化、12フレームずつのサンプル保持、両方を組み合わせた音を聴き比べます。6ビットで表現できる64段階のうち、このリフが使ったのは17段階です。サンプル保持による折り返し音も効果に含めています。出力WAVのサンプルレートとフレーム数は変わりません。

```text
48 kHz → 4,000 Hz × 12
frame      0   1   …  11  12  13  …  23  24
dry        A   B   …   L   M   N  …   X   Y
hold       A   A   …   A   M   M  …   M   Y
```

新しいフォルダーか出力ファイル名を指定します。ビット深度（2～24）と保持時間は片方だけでも指定できます。保持時間は正の整数フレーム数か、1 Hzから元のサンプルレートまでの整数の更新周波数で指定します。先頭フレームから左右同時に各チャンネルの値を取り込みます。量子化の中間値はゼロから遠い側に丸めます。mixは0が原音、1が加工音のみ（標準）です。モノラルとステレオのPCM16・PCM24に対応し、32ビット容器の24ビット音声は3バイト詰めで保存します。メタデータは複製しません。Pythonから実行でき、ネイティブライブラリは不要です。

[`bitcrusher_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/bitcrusher_demo.py) · [`portable_dsp_bitcrusher_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_bitcrusher_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python bitcrusher_demo.py crusher
python portable_dsp_bitcrusher_wav.py crusher/dry.wav result.wav --bits 6 --hold-frames 12
python portable_dsp_bitcrusher_wav.py crusher/dry.wav blend.wav --update-hz 4000 --mix 0.5
```

<a id="dynamic-eq-for-one-band"></a>
## 1バンドのダイナミックEQ

原音、2 kHzを常に9 dB下げる固定EQ、同じ帯域を必要なときに抑えるダイナミックEQを聴き比べます。どちらもQは5です。対象帯域の直近10ミリ秒の実効値が大きい側で左右を連動させます。しきい値を超えた分を比率に応じて上限まで抑え、アタックとリリースで抑制量の変化を滑らかにします。原音から抽出帯域の一部を差し引く方式です。最大抑制量の表示は制御値です。

[`dynamic_eq_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/dynamic_eq_demo.py) · [`portable_dsp_dynamic_eq_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_dynamic_eq_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python dynamic_eq_demo.py LIBRARY dynamic-eq
python portable_dsp_dynamic_eq_wav.py LIBRARY dynamic-eq/dry.wav result.wav --center-hz 2000 --q 5 --threshold-dbfs -24 --ratio 4 --max-cut-db 9 --attack-ms 10 --release-ms 100
```

出力先には新しいフォルダーかファイル名を指定します。LIBRARYはPortable DSP C ABI 1のライブラリです。16～96 kHzのモノラルまたはステレオPCM16・PCM24に対応し、中心周波数はナイキスト周波数未満にします。フレーム数を保ち、32ビット容器の24ビット音声は3バイト詰めで保存します。メタデータは複製しません。クリッピングや上書きは拒否します。下表は別の48 kHz測定音源で、1 kHz、Q 4に設定し、一定の250 Hzを重ねて100ミリ秒ずつ測った結果です。

```text
Q 0.1–100    threshold −120…0 dBFS    ratio 1–100    max cut 0–48 dB
attack / release 0.1–5000 ms          block 1–65536 frames

               0.3–0.4 s       1.2–1.3 s       2.3–2.4 s
 250 Hz          0.00 dB        −0.02 dB         0.00 dB
1000 Hz          0.00 dB        −8.33 dB         0.00 dB
```

<a id="three-band-compressor"></a>
## 3バンドコンプレッサー

同じループで低域・中域・高域を1つずつ圧縮した音と、全帯域を圧縮した音を比べます。帯域ごとに左右のピークを連動して検出します。しきい値（dBFS）、圧縮比、アタック（ミリ秒）、リリース（ミリ秒）の順に指定し、圧縮比を1にするとその帯域は変わりません。2つの直線位相FIRフィルターで帯域を分け、約6ミリ秒の遅延を書き出し時に補正してフレーム数を保ちます。

[`multiband_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/multiband_demo.py) · [`portable_dsp_multiband_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_multiband_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python multiband_demo.py LIBRARY multiband
python portable_dsp_multiband_wav.py LIBRARY multiband/dry.wav result.wav --crossovers 300 3000 --low -24 4 5 80 --mid -24 4 5 80 --high -24 4 5 80
```

新しい出力先とPortable DSP C ABI 1のライブラリを使います。16～96 kHzのモノラル・ステレオPCM16とPCM24に対応します。2つの分割周波数は互いに200 Hz以上離し、0 Hzとナイキスト周波数からも200 Hz以上離します。境界付近では隣接帯域が重なります。表は48 kHzの音源で3音を同時に鳴らし、1帯域ずつ圧縮した結果です。上書きとクリッピングは拒否します。付加チャンクは複製せず、32ビット容器の24ビット音声は3バイト詰めで保存します。

```text
threshold −96…0 dBFS    ratio 1–20    attack / release 0–5000 ms
low ─── 300 Hz ─── mid ─── 3000 Hz ─── high

             100 Hz       1000 Hz       6000 Hz
low         −8.36 dB       0.00 dB       0.00 dB
mid         +0.01 dB      −8.32 dB       0.00 dB
high         0.00 dB       0.00 dB      −8.40 dB
```

<a id="noise-gate-and-expander"></a>
## Noise Gate と Expander

音の合間を静かにするには Gate、弱音を緩やかに抑えるには Expander を使います。直近5 msの全チャンネルのピークを共有します。Gate は閉じた状態から −32 dBFS で開き、−37 dBFS を下回っても40 msは開いたままです。Expander は −32 dBFS を1 dB下回るごとに1 dB減衰させます。両方とも減衰量の上限は48 dBで、開くときは2 ms、閉じるときは80 msの時定数で減衰量をdB単位で滑らかに変えます。出力先には新しいパスを指定してください。

[gate_demo.py](../../../../../sdk/portable-dsp/examples/c-api/gate_demo.py) · [portable_dsp_gate_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_gate_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python gate_demo.py gate
python portable_dsp_gate_wav.py gate/dry.wav tight.wav --mode gate --hold-ms 15
python portable_dsp_gate_wav.py gate/dry.wav soft.wav --mode expander --ratio 1.5
```

48 kHz、PCM24の試聴例で、各音の開始から同じ区間を8音分まとめて測ったRMSです。

```text
RMS dBFS     50–150 ms   520–620 ms   850–950 ms
dry             -17.36       -41.34       -43.19
gate            -17.36       -41.34       -87.43
expander        -17.36       -42.30       -49.46
```

## De-esser

dry.wav と wet.wav を比べ、removed.wav で声の成分まで削っていないかを確認します。試聴例は倍音とノイズを合成したものです。同じチャンネルで4.5～9.5 kHzのレベルが −32 dBFS を超え、全帯域との差が12 dB未満になると、左右共通で最大8 dB抑えます。新しい出力先と Portable DSP C ABI 1 ライブラリを指定してください。

[deesser_demo.py](../../../../../sdk/portable-dsp/examples/c-api/deesser_demo.py) · [portable_dsp_deesser_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_deesser_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python deesser_demo.py LIBRARY deesser
python portable_dsp_deesser_wav.py LIBRARY deesser/dry.wav check.wav --listen
```

48 kHzの2音テストで、6500 Hzの振幅を0.08に保ち、250 Hzの振幅を0.42から0.08に下げたときの各成分の音量変化です。

```text
PCM16/24    1–2 ch    16–96 kHz    FIR 2 ms
1000 Hz ≤ --low-hz ≤ --high-hz − 500 Hz    --high-hz ≤ Nyquist − 500 Hz
--threshold-dbfs −120…0    --relative-db −60…0    --max-cut-db 0…24
                150–250 ms    450–550 ms
 250 Hz            0.00 dB       0.00 dB
6500 Hz            0.00 dB      −7.07 dB
```

## Transient Shaper

打音の輪郭を強めるには punch.wav、余韻を短くするには short.wav、立ち上がりを柔らかくして余韻を強めるには soft-long.wav を参考にしてください。ピークを速く追うカーブとゆっくり追うカーブの差に応じて、左右に同じゲインを適用します。初期値はすべて0 dBです。新しい出力先を指定し、クリッピングで書き出せない場合は trim を下げてください。

[transient_demo.py](../../../../../sdk/portable-dsp/examples/c-api/transient_demo.py) · [portable_dsp_transient_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_transient_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python transient_demo.py transient
python portable_dsp_transient_wav.py transient/dry.wav check.wav --attack-db -6 --sustain-db 6
```

48 kHzの合成ドラム8打で、各打音の開始から同じ区間をまとめて測った dry.wav に対するRMSの変化です。

```text
PCM16/24    1–2 ch    16–96 kHz
--attack-db / --sustain-db −18…+18    --trim-db −36…0

                attack   sustain     0–10 ms    120–220 ms
punch              +6         0     +4.69 dB       0.00 dB
short               0        −9      0.00 dB      −6.47 dB
soft-long          −6        +6     −4.50 dB      +4.34 dB
```

## Sidechain Ducker

同じメロディーを重ねた before.wav と after.wav を聴き比べます。処理コマンドは伴奏だけを書き出します。サンプルレートとフレーム数が一致するモノラルまたはステレオのWAVを2つ用意し、新しい出力先を指定します。合図の左右どちらかが −30 dBFS に達すると伴奏の両側を最大12 dB下げ、検出するたびに100 msの保持時間を数え直します。最大まで下げる時間は5 ms、戻す時間は250 msで、dB単位で直線的に変化します。

[ducker_demo.py](../../../../../sdk/portable-dsp/examples/c-api/ducker_demo.py) · [portable_dsp_ducker_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_ducker_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python ducker_demo.py ducker
python portable_dsp_ducker_wav.py ducker/bed.wav ducker/key.wav check.wav --depth-db 12
```

48 kHzで合成した2秒のフレーズ4つについて、各区間の伴奏のRMS変化をまとめて測定しました。音符の切れ目（760〜790 ms）でも伴奏は下がったままです。

```text
PCM16/24    --threshold-dbfs −120…0    --depth-db 0…96
--attack-ms / --hold-ms / --release-ms 0…10000
ms      100–200   400–600   760–790   1400–1450   1700–1900
dB         0.00    −12.00    −12.00       −8.24        0.00
```

## Stereo Imager

ヘッドホンで dry.wav と wide.wav、narrow.wav を聴き比べ、mono.wav で中央に残る音を確認します。各帯域の左右の差分を0で抑え、1で維持し、2で倍にします。初期設定では200 Hz付近で両帯域が重なります。書き出し時にFIRの遅延10 msを補正し、クリッピングがあれば出力を中止します。Portable DSP C ABI 1 ライブラリと新しい出力先を指定してください。

[imager_demo.py](../../../../../sdk/portable-dsp/examples/c-api/imager_demo.py) · [portable_dsp_imager_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_imager_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python imager_demo.py LIBRARY imager
python portable_dsp_imager_wav.py LIBRARY imager/dry.wav check.wav --low-width 0 --high-width 1.5
```

中央に440 Hz、左右の差分に2つの周波数を含む48 kHzのPCM24信号で測定しました。左右の平均値の変化は最大でPCM24の最小刻みの半分でした。

```text
Stereo PCM16/24    16–96 kHz    100 Hz ≤ --crossover-hz ≤ Nyquist − 200 Hz
--low-width / --high-width    0…2
Side = (L − R) / 2       60 Hz       2000 Hz
wide (0 / 1.5)        −46.15 dB     +3.52 dB
```

## WAV Auto Pan

ヘッドホンで center.wav（中央固定）、sweep.wav（4拍で一往復、深さ100%）、pulse.wav（1拍で一往復、深さ55%）を聴き比べます。速度はHz、または固定BPMと一往復の拍数（四分音符単位）で指定します。初期設定では中央から右へ正弦波に沿って移動します。モノラルは左右のパワーの合計を保ちます。ステレオは反対側の音を移動先に混ぜるため、音が強まったり打ち消し合ったりします。クリッピングで書き出せない場合は trim を下げます。出力先には新しいパスを指定してください。

[autopan_demo.py](../../../../../sdk/portable-dsp/examples/c-api/autopan_demo.py) · [portable_dsp_autopan_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_autopan_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python autopan_demo.py autopan
python portable_dsp_autopan_wav.py autopan/arp.wav check.wav --bpm 120 --beats 4
```

48 kHzのPCM24で一定値0.5のモノラル信号を入力し、120 BPMで4拍ごとに一往復させたときの左右のサンプル値です。

```text
PCM16/24   1–2 ch → 2 ch
--rate-hz 0.005…60    |    --bpm 20…400   --beats 0.125…64
--depth 0…1     --phase-deg −360…360     --trim-db −36…0
s       0.0      0.5      1.0      1.5      2.0
L     0.35355   0.000   0.35355   0.500   0.35355
R     0.35355   0.500   0.35355   0.000   0.35355
```

## Auto Wah

弦をはじく音を合成した dry.wav、up.wav、down.wav を聴き比べます。up では音量の検出値が −36 から −15 dBFS に上がると、通過帯域の中心が400 Hzから2400 Hzへ移ります。down は逆向きです。左右の大きい方の音に合わせ、立ち上がり5 ms、戻り65 msで両側を制御します。Qを上げると帯域が狭まります。初期設定では処理音を75%混ぜます。新しい出力先を指定してください。クリッピング時は書き出しを中止します。

[wah_demo.py](../../../../../sdk/portable-dsp/examples/c-api/wah_demo.py) · [portable_dsp_wah_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_wah_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python wah_demo.py wah
python portable_dsp_wah_wav.py wah/dry.wav check.wav --direction down
```

48 kHzのPCM24で2音を同時に鳴らし、0.5秒で両方の振幅を0.004から0.32に上げたときの音量変化を測りました。

```text
PCM16/24   1–2 ch   16–96 kHz
20 Hz ≤ --low-hz < --high-hz ≤ 0.45 × Fs
−120 ≤ --floor-dbfs < --ceiling-dbfs ≤ 0
--q 0.5…20   --mix 0…1   --attack-ms / --release-ms 0.1…5000

             0.30–0.40 s             0.80–0.90 s
          400 Hz     2400 Hz      400 Hz     2400 Hz
up        0.00 dB   −11.84 dB   −11.84 dB     0.00 dB
down    −11.84 dB     0.00 dB     0.00 dB   −11.84 dB
```

## Ring Modulator

dry.wav を基準に、metal.wav（317 Hz）、blend.wav（原音50%）、sweep.wav（外部WAVで40 Hzから640 Hzへ変化）を聴き比べます。出力先は新しいパスにします。外部WAVは入力とサンプルレートとフレーム数をそろえます。モノラルの変調信号は左右共通です。ステレオの変調信号はステレオ入力の左右それぞれに掛けます。周波数の和がナイキスト周波数を超えると折り返しが生じます。

[ringmod_demo.py](../../../../../sdk/portable-dsp/examples/c-api/ringmod_demo.py) · [portable_dsp_ringmod_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_ringmod_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python ringmod_demo.py ringmod
python portable_dsp_ringmod_wav.py ringmod/dry.wav check.wav --carrier-wav ringmod/carrier.wav
```

48 kHzのPCM24で振幅0.5の1000 Hzの音に250 Hzの正弦波を掛け、原音を混ぜずに各周波数のピーク振幅を測りました。

```text
PCM16/24    1–2 ch    16–96 kHz    --mix 0…1
0 < --carrier-hz < Fs/2    --phase-deg −360…360
Hz          250        750       1000       1250
Peak     <0.000001    0.250    <0.000001    0.250
```

## Frequency Shifter

dry.wav を基準に up.wav（+75 Hz）、down.wav（−75 Hz）、ring.wav（両方向のリング変調）を聴き比べます。各成分を同じHz数だけ動かすため、倍音の周波数比が変わります。ヒルベルト変換用FIRの遅延10 msを補正します。0 Hzとナイキスト周波数の付近では逆方向の成分が残りやすく、境界を越えると折り返しが生じます。Portable DSP C ABI 1 ライブラリと新しい出力先を指定してください。クリッピングで書き出せないときは trim を下げます。

[frequency_shift_demo.py](../../../../../sdk/portable-dsp/examples/c-api/frequency_shift_demo.py) · [portable_dsp_frequency_shift_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_frequency_shift_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python frequency_shift_demo.py LIBRARY shift
python portable_dsp_frequency_shift_wav.py LIBRARY shift/dry.wav check.wav --shift-hz 75
```

48 kHzのPCM24で1000 Hzと1600 Hzをそれぞれ振幅0.2で同時に鳴らし、開始後50〜150 msのピーク振幅を測定しました。

```text
PCM16/24   1–2 ch   16–96 kHz   |--shift-hz| < Fs/2
--mix 0…1    --trim-db −36…0
Hz           800        1200        1400        1800
−200        0.200     <0.000001    0.200     <0.000001
+200      <0.000001    0.200     <0.000001    0.200
```

## Vocoder

chord.wav（音色の元になるコード）と vowels.wav（制御用の合成母音）を聴いてから、vocoder.wav と blend.wav（元のコードを25%混合）を比べます。18帯域それぞれで制御音の左右の大きい方に合わせ、コードの同じ帯域の音量を変えます。出力はコードのチャンネル数を保ちます。2つのWAVのサンプルレートとフレーム数をそろえ、Portable DSP C ABI 1 ライブラリと新しい出力先を指定してください。クリッピング時は処理音のゲインを下げます。

[vocoder_demo.py](../../../../../sdk/portable-dsp/examples/c-api/vocoder_demo.py) · [portable_dsp_vocoder_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_vocoder_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python vocoder_demo.py LIBRARY vocoder
python portable_dsp_vocoder_wav.py LIBRARY vocoder/chord.wav vocoder/vowels.wav check.wav
```

48 kHzで振幅0.16の2音を同時に鳴らし、0.5秒で制御音を切り替えたときの出力のピーク振幅を測りました。

```text
PCM16/24   1–2 ch   16–96 kHz   18 × 1/3 octave   125–6350 Hz
--attack-ms 0.1…500    --release-ms 0.1…2000    --gain-db −36…36    --mix 0…1
                         500 Hz     2000 Hz
0.30–0.40 s   500 Hz →   0.1676     0.0323
0.80–0.90 s  2000 Hz →   0.0319     0.1661
```

## Granular Delay

dry.wav を基準に、fixed.wav（300 msの固定ディレイ）、scatter.wav（粒ごとに最大140 msの遅れを追加）、reverse.wav（さらに粒ごとに逆再生）を聴き比べます。100 msの粒を半分ずつ重ね、左右で同じ乱数シードから決めたタイミングを使います。逆再生では遅延を粒の長さ以上に設定してください。最大遅延分まで書き出すため、末尾に無音が残る場合があります。出力には新しいパスを指定します。

[granular_delay_demo.py](../../../../../sdk/portable-dsp/examples/c-api/granular_delay_demo.py) · [portable_dsp_granular_delay_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_granular_delay_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python granular_delay_demo.py granular
python portable_dsp_granular_delay_wav.py granular/dry.wav check.wav --reverse --scatter-ms 140 --seed 42 --mix .65
```

48 kHzのPCM24で遅延300 ms、粒の長さ100 ms、遅れのばらつきなし、処理音100%に設定し、パルスの位置をフレーム単位で測りました。

```text
PCM16/24   1–2 ch   16–96 kHz   --seed 0…4294967295    --mix 0…1
--delay-ms 0…3000    --grain-ms 5…500    --scatter-ms 0…1000
             frame    amplitude
dry           1200      0.50000
fixed        15600      0.50000
reverse      13199      0.24984
             17999      0.25016
```

## Spectral Freeze

dry.wav、freeze.wav、blend.wav（持続音55%）を聴き比べます。最初の和音を0.3秒で取り込み、4.3秒まで伸ばします。各チャンネルで直前1280フレームから位相の進み方を推定します。指定区間の前後で原音と持続音を滑らかに切り替え、必要に応じて末尾を延長します。開始時のフェードは原音の範囲内に収め、各フェードの長さは持続時間の半分以下にします。新しい出力先を指定してください。以下はWindows用のビルド手順です。

[freeze_synth.cpp](../../../../../sdk/portable-dsp/examples/c-api/freeze_synth.cpp) · [freeze_demo.py](../../../../../sdk/portable-dsp/examples/c-api/freeze_demo.py) · [portable_dsp_freeze_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_freeze_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
clang++ -std=c++17 -O2 -static -I../../include freeze_synth.cpp -o freeze_synth.exe
python freeze_demo.py freeze_synth.exe freeze
python portable_dsp_freeze_wav.py freeze_synth.exe freeze/dry.wav check.wav --start-frame 14400 --hold-ms 4000 --fade-ms 150
```

48 kHzのPCM24で0.5秒で終わる音を0.25秒の位置から2秒間持続させ、各成分の振幅を測りました。

```text
PCM16/24   1–2 ch   16–96 kHz   --start-frame ≥ 1280
--hold-ms 10…30000   --fade-ms 1…15000   --mix 0…1
             0.1–0.2 s    1.0–1.1 s    2.0–2.1 s
 440 Hz       0.25000      0.24999      0.24998
1230 Hz       0.12500      0.12499      0.12497
```

## Spectral Delay

dry.wav、rising.wav（低音から）、falling.wav（ベルから）を聴き比べます。遅延は低域、中域、高域の順に指定します。初期設定ではFFTの周波数成分を500 Hzと3000 Hzで分けます。遅延が異なるときは最長の遅延に加えて末尾に1023フレーム分の余韻を確保します。境界付近では音の立ち上がりがにじむことがあります。新しい出力先を指定し、クリッピング時は trim を下げてください。以下はWindows用のビルド手順です。

[spectral_delay.cpp](../../../../../sdk/portable-dsp/examples/c-api/spectral_delay.cpp) · [spectral_delay_demo.py](../../../../../sdk/portable-dsp/examples/c-api/spectral_delay_demo.py) · [portable_dsp_spectral_delay_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_spectral_delay_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
clang++ -std=c++17 -O2 -static -I../../include spectral_delay.cpp -o spectral_delay.exe
python spectral_delay_demo.py spectral_delay.exe spectral
python portable_dsp_spectral_delay_wav.py spectral_delay.exe spectral/dry.wav check.wav --delays-ms 300 150 0
```

48 kHzのPCM24で150 msの3音を同時に鳴らし、遅延を0、150、300 msに設定して各成分のピーク振幅を測りました。

```text
PCM16/24   1–2 ch   16–96 kHz   FFT 1024   hop 256
--delays-ms 0…3000 × 3   --crossovers 500 3000   --mix 0…1   --trim-db −36…0
ms               200 Hz       1200 Hz       4800 Hz
 25–125          0.150       <0.000001     <0.000001
175–275         <0.000001     0.150        <0.000001
325–425         <0.000001    <0.000001      0.150
```

## Shimmer Reverb

dry.wav、hall.wav、shimmer.wav、octave.wav を聴き比べます。原音の音程を保ち、ホールに送る音のうち1オクターブ上げる割合を0%、65%、100%に変えました。出力に混ぜる残響の割合は3例とも45%です。100 msの音の断片を重ねて音程を上げるため、立ち上がりの音色が変わる場合があります。新しい出力先を指定し、クリッピング時は trim を下げてください。以下のWindows向け手順では LIBRARY を同じツールチェーンでビルドした Portable DSP 静的ライブラリのパスに置き換えます。

[shimmer.cpp](../../../../../sdk/portable-dsp/examples/c-api/shimmer.cpp) · [shimmer_demo.py](../../../../../sdk/portable-dsp/examples/c-api/shimmer_demo.py) · [portable_dsp_shimmer_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_shimmer_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
clang++ -std=c++17 -O2 -static -I../../include shimmer.cpp LIBRARY -o shimmer.exe
python shimmer_demo.py shimmer.exe shimmer
python portable_dsp_shimmer_wav.py shimmer.exe shimmer/dry.wav check.wav --shimmer 65
```

400 Hzを1秒間鳴らし、停止後100〜200 msの左チャンネルのピーク振幅を測りました。測定時は残響のみを出力し、残響時間を1秒に設定しました。

```text
PCM16/24   48 kHz   1–2 ch → 2 ch
--shimmer 0…100 %   --decay-cs 20…600 (0.2–6 s)   --pre-ms 0…200
--mix 0…1   --trim-db −36…0
                400 Hz       800 Hz
  0 %          0.033261     0.000027
100 %          0.000064     0.040530
```

## Reverse Reverb

dry.wav、hall.wav、reverse.wav、rise.wav（ホールに送る音の65%を1オクターブ上げる）を聴き比べます。上の Shimmer Reverb 用プログラムを使います。逆向きに膨らむのは残響だけです。原音は順方向に再生され、開始位置は leadFrames（試聴例では78030フレーム）だけ後ろに移ります。--keep-length を加えると元の発音位置と長さを保ち、先頭より前の残響は切り落とします。プリディレイは単発音の直前に空ける間隔です。新しい出力先を指定してください。

[shimmer.cpp](../../../../../sdk/portable-dsp/examples/c-api/shimmer.cpp) · [reverse_reverb_demo.py](../../../../../sdk/portable-dsp/examples/c-api/reverse_reverb_demo.py) · [portable_dsp_shimmer_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_shimmer_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python reverse_reverb_demo.py shimmer.exe reverse
python portable_dsp_shimmer_wav.py shimmer.exe reverse/dry.wav check.wav --reverse --shimmer 0 --decay-cs 150 --mix .65
```

振幅0.5のインパルスを使い、残響のみ、残響時間1.5秒、発音直前の間隔25 msで左チャンネルのRMSを測定しました。負の時刻は原音の発音前を示します。

```text
48 kHz   PCM16/24    1–2 ch → 2 ch    --reverse [--keep-length]
ms         −1000…−900     −500…−400     −125…−25
RMS dBFS      −99.52         −77.22       −51.43
```
