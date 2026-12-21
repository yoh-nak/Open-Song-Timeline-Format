# OSTF Source Separation

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/source-separation/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/source-separation/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/source-separation/README.md)

<a id="planar"></a>

## ソフトやプラグインへの組み込み · 2026.12.21-rc.4

選択したクリップをホストのワーカースレッドで [ostf_separation_planar_v1](../../../../../sdk/source-separation/include/ostf_separation.h) に渡します。タイムライン上の先頭フレーム、左右別のfloat配列（モノラルは1本）、2出力分の書き込み先を指定します。HPSSではガイドをNULLにし、pitch-combではクリップ先頭からの相対位置で音を指定します。2出力の役割は能力照会で確認できます。楽器別分離は未対応です。

開始時と各ブロックの処理後に進捗が通知されます。最終ブロックを含め、コールバックが0以外を返すとキャンセルできます。呼び出し中はバッファを占有し、戻り値が0のときだけ両トラックを反映してください。2出力全体を一時保持するため、長尺では既存のブロックAPIを利用できます。旧版にはこの関数がありません。

~~~c
ostf_separation_planes_v1 pcm = {
    {left, right}, {{harmonicL, harmonicR}, {percussiveL, percussiveR}}, frames
};
ostf_separation_result_v1 result;
int status = ostf_separation_planar_v1(
    OSTF_SEPARATION_COMPONENTS, "hpss", NULL, 0, origin, frames, 2, rate,
    4096, &pcm, NULL, NULL, &result);
~~~

[planar_host](../../../../../sdk/source-separation/examples/installed-c/planar.c) → [clip_worker](../../../../../sdk/source-separation/examples/installed-c/worker.c) → [C ABI](../../../../../sdk/source-separation/include/ostf_separation.h) → outputs[role][channel]

選択範囲と編集時点を記録し、入力を固定します。処理終了後に必要な役割名をコピーしてからモジュールを解放します。編集側で元音声の変更を確認し、変更があれば結果を破棄します。変更がなければ result.input_start に2トラックを一緒に配置します。サンプルは特定のDAWやプラグイン形式に依存しない動的モジュールです。

入力は−1〜1の有限値、ブロックは1〜65536フレームです。各出力は入力や他の出力と重ならない領域に、入力フレーム数以上を確保します。戻り値は1が引数不正、2がメモリ不足、3がキャンセル、4が入出力エラー、5が未対応です。失敗時の accepted_frames は全長でも破棄対象です。

## クリップ全体のHPSS

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../sdk/source-separation/README.md)



練習用に打音を小さくするためのC++17プレビューです。エディターやプラグインのワーカースレッドでクリップごとに一度、C関数を呼びます。オーディオコールバック内では使えません。OSTFファイルやモデルは不要です。

```c
#include "ostf_hpss.h"
int ostf_hpss_v1(const float *input, size_t frames, unsigned channels,
                 unsigned sample_rate_hz, float *harmonic, float *percussive);
```

重ならない3領域に各フレーム数×チャンネル数のfloatを交互配置します。フレーム数とHzは正、モノラルかステレオで、入力は有限の−1～1です。出力は原音と同じ時刻と長さで、振幅は1を超える場合があります。戻り値は成功0、引数不正1、メモリ確保失敗2です。失敗時は両出力を保持します。

1024サンプルのHann窓を256サンプルずつ移動し、左右に共通のマスクを使います。前後を含む9区間がそろい、パワーの中央値が第1四分位数の8倍を超えるときだけ第1四分位数を使います。持続音の推定パワーの4倍を超える部分を打音側に寄せます。短い素材では前後の情報が不足します。C ABIと出力順は従来どおりですが、波形は変わるため、完全な再現には旧版の出力を保存してください。

```text
PCM ──┬── HPSS ────────── H ──────┬── H + P ≈ PCM
      └── PCM − H ─────── P ──────┘
                                    H + 0.3 × P
```

このディレクトリでビルドします。Python例は新規フォルダーに共通ゲインで3つのPCM16 WAVを書き出します。入力を省略すると4秒の音を合成します。ライブラリのパスを環境に合わせ、Windowsでランタイムの指定が必要なら --dll-dir を使います。

```sh
cmake -S . -B build -DBUILD_SHARED_LIBS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
ctest --test-dir build -C Release -V
python examples/separate.py build/libostf_separation.so demo
python examples/separate.py build/libostf_separation.so stems input.wav
```

<a id="pitch-guided"></a>

## pitch-guided

### 2026.12.21-rc.3

Python例の --refine-harmonics で、80～200 msの合成音64条件の誤補正が16件から0件に減りました。単独の減衰音は±25セントのずれを16条件すべてで補正しました。

partial-consensus/3 は各音の範囲内の5か所で倍音の振幅と位相を測ります。補正候補を基準にした変動が全エネルギーの2%を超え、その半分を超える部分を元の指定音高で説明できるときは補正を見送ります。44.1 kHzと48 kHzで連続する6音を一括処理した結果は、個別処理をつないだ結果と両出力とも一致しました。音高の連続追従は未対応です。C ABIと既定動作は変わりません。旧版の再現には保存した guide を --guide で渡し、補正を省きます。

```text
220 Hz + (216.8 or 223.2 Hz)    × 4 phases
ms                   80  100  120  150  159  160  175  200
rc.2 changes / 8      2    2    4    4    2    2    0    0
rc.3 changes / 8      0    0    0    0    0    0    0    0
```

`python tests/check_short.py LIBRARY`

[Python](../../../../../sdk/source-separation/tests/check_short.py) · [rc.2 JSON](../../../../../sdk/source-separation/tests/short-rc2.json) · [rc.3 JSON](../../../../../sdk/source-separation/tests/short.json)

### 2026.12.21-rc.2

Python例の --refine-harmonics で競合する倍音を確認し、合成音32条件で誤補正を16件から0件に減らしました。別の歌手の4テイクでは、音高をずらした8条件中7件で補正前より抽出誤差が減りました。

partial-consensus/2 は、指定音高の倍音が2つ以上残っていると補正を見送ります。判定には候補ピークとの間隔が周波数ビン2個分以上で、そのピークの1/16以上のパワーを持つ成分を使います。分解できない近接音や弱い成分には限界があります。既定の処理とC ABIは変更していません。旧版の結果を再現するには保存した guide を --guide に渡し、補正を省略します。

下表は277 Hzの伴奏を加え、±25セントずらした8条件のdB値の算術平均です。基準音高の4条件は変更なし。伴奏の漏れは最大0.54 dB増えました。--takes には下記の録音一覧にあるWAVを置いたフォルダーを指定します。

```text
dB (8)                 guide    partial-consensus/2
target error           -7.35         -13.85
target → residual      -7.35         -14.14
backing → target      -27.27         -27.23
```

`python tests/check_competing.py LIBRARY --takes takes`

[Python](../../../../../sdk/source-separation/tests/check_competing.py) · [rc.1 JSON](../../../../../sdk/source-separation/tests/competing-rc1.json) · [rc.2 JSON](../../../../../sdk/source-separation/tests/competing.json) · [Human Voice Dataset WAV / MIT](../../../../../sdk/source-separation/tests/other-voices.json)

### 2026.12.21-rc.1

Python例に倍音から音高を補正する --refine-harmonics を追加。VocalSetの母音4例で±25セントずらした24条件すべてで対象音の誤差が減り、伴奏の漏れは最大2.49 dB増えました。

基音が弱い持続音に使います。--guide が必須で、--refine-guide とは併用できません。各音の中央200 ms以内で第2～8倍音を調べ、3つ以上の推定値が8セント幅に収まり、倍音番号の最大公約数が1なら、ずれの中央値が6～50セントのときだけ補正します。16周期未満や判定不能時は指定値を保ちます。result.json の requested_guide が指定値、guide が適用値、guide_refinement が partial-consensus/1 です。既定の処理とC ABIは変わりません。楽器識別や連続追従には未対応です。

下表は277 Hzの伴奏を加え、減衰を毎秒0、9、18 dBとした24条件のdB値の算術平均です。基準音高の12条件では変更なし。4人の短い抜粋を繰り返し使用しました。

```text
dB (24)               steady-phase/3    partial-consensus/1
target error               -2.82              -10.84
target → residual          -2.92              -11.02
backing → target          -25.91              -26.10
```

```sh
python examples/result.py LIBRARY out input.wav --guide notes.json --refine-harmonics
python tests/check_partials.py LIBRARY --voices voices
```

[Python](../../../../../sdk/source-separation/tests/check_partials.py) · [JSON](../../../../../sdk/source-separation/tests/partials.json) · [VocalSet CC BY 4.0](../../../../../sdk/source-separation/tests/voice-sources.json)

### 2026.12.20-rc.6

Python例の steady-phase/3 は音高が安定したまま減衰する音も補正します。220 Hzの合成音で、+25セントのずれを補正できた条件は12件中6件から12件に増えました。近接音96条件で誤補正はありませんでした。

--refine-guide を使うと、従来の判定で補正を見送った場合に、9か所の振幅と位相が左右共通の指数減衰に合うかを調べます。最後の振幅が最初の25%以上で、各点の複素振幅の相対誤差が4%以内なら候補を採用します。下図は毎秒9 dB減衰する音に277 Hzを混ぜた1秒間の測定です。連続的な音高変化や楽器識別には未対応です。旧版の結果を再現するには保存した guide 配列を --guide に渡し、--refine-guide を省略します。

```text
220 Hz + 277 Hz      guide (Hz)    target error (dB)
steady-phase/2         223.20          -10.94
steady-phase/3         220.00          -25.51
```

`python tests/check_decay.py LIBRARY` · [Python](../../../../../sdk/source-separation/tests/check_decay.py) · [JSON](../../../../../sdk/source-separation/tests/decay.json)

### 2026.12.20-rc.5

Python例の steady-phase/2 は近接音による誤補正を抑えます。220 Hzに218 Hzまたは222 Hzを重ねた48条件で、正しいガイドを変更した件数が30件から0件に減りました。

補正候補の振幅と位相を最大0.5秒の範囲に等間隔で置いた9か所で調べます。変動成分のエネルギーが2%を超えた場合は指定値を保ちます。振幅比3通り、位相8通りで測定しました。毎秒±6 Hzの変化でも補正を見送りました。連続追従には未対応で、音量が変わる持続音でも補正を見送る場合があります。rc.4の結果を再現するには保存済みの guide を --guide に渡し、--refine-guide を省略します。

```text
220 Hz + 222 Hz   (2:1, 0°)
steady-phase/1    +12.9892 cent
steady-phase/2      0.0000 cent
```

[Python](../../../../../sdk/source-separation/tests/check_nearby.py) · [JSON](../../../../../sdk/source-separation/tests/nearby.json)

### --refine-guide

持続音には --guide と --refine-guide を併用できます。steady-phase/3 は音の中央付近で重なり合う4区間の位相を比べ、各音を最大50セント補正します。短い音や、根拠が弱い場合、推定が安定しない場合は変更しません。左右共通で1音につき1つの音高を使います。result.json の requested_guide に指定値、guide に適用値を保存します。省略時は従来どおりです。近くの強い音に引き寄せられる場合があります。

Python例に任意の音高補正を追加。220 Hzに277 Hzを混ぜた合成音では±25、±50セントの指定ずれで抽出誤差が減少。残差の打音は72000フレーム目でピーク振幅95.83%を維持。+25セントのVocalSet母音4例は変化なし。連続追従と楽器識別は未対応。

```sh
python examples/result.py LIBRARY corrected --guide examples/pitch.json --refine-guide
python tests/check_nearby.py
python tests/check_refinement.py LIBRARY --voices voices
```

```text
220 Hz + 277 Hz     target error (dB)
guide (cent)       -50      -25       0      +25      +50
pitch-comb/1      -2.89   -11.55   -27.16   -11.10    -2.70
steady-phase/3   -27.16   -27.16   -27.16   -27.16   -27.16
```

[Python](../../../../../sdk/source-separation/tests/check_refinement.py) · [JSON](../../../../../sdk/source-separation/tests/refinement.json)

2026.12.20-rc.3で音高ガイドによる抽出を追加。独立したC++17ライブラリとPython標準ライブラリの例で、OSTF SDKパッケージへの依存はありません。検証はWindows x64のみで、実DAWと聴感評価は未実施です。

メロディーの練習には、各音の基本周波数を指定します。オフラインCPU方式 pitch-comb/1 はチャンネルごとに同じ位相のサンプルを平均します。学習モデルは不要です。同じ高さや倍音に重なる別の音も通ります。音高を持たない子音は残りの音声に入ることがあります。

```text
0                    96000                  192000 frames @ 48000 Hz
|------ 220 Hz -------|------- 330 Hz -------|
PCM → pitched-target + residual ≈ PCM
```

OSTF_SEPARATION_PITCH の索引0を照会し、未対応ならガイド抽出を無効にします。クリップ先頭を0とし、重ならない区間を時刻順に1件以上指定して下の関数を呼びます。ガイドを渡せない従来の関数は pitch-comb に5を返します。HPSSの関数と楽器別ステムの提供状況は変わりません。

```c
#include <ostf_separation.h>
typedef struct {
    uint64_t start_frame;
    uint64_t frames;
    double frequency_hz;
} ostf_pitch_span_v1;

int ostf_separation_run_pitch_v1(const ostf_pitch_span_v1 *guide, size_t count,
                                 uint64_t input_start, uint64_t frames, unsigned channels,
                                 unsigned sample_rate_hz, size_t block_frames, void *user,
                                 ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                                 ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

モノラルまたはステレオ、8000～192000 Hzに対応。各区間は50～1600 Hzの音を6周期以上含めます。両端で約3 msのフェードをかけ、空白区間は残りの音声にそのまま渡します。読み取りは前後最大100 msまで広がります。分割と失敗時の扱いは下記と共通です。不正なガイドは読取前に1を返します。

```sh
python examples/result.py build/libostf_separation.so guided --guide examples/pitch.json
python tests/check_pitch.py build/libostf_separation.so
```

220 Hzを指定したとき、277 Hzの音の混入は−38.77 dB、同音と1オクターブ上では約−0.02 dBでした。VocalSetの持続母音4件に277 Hzを重ねた試験で、フェードを含む抽出誤差は各原音に対し−16.64～−8.16 dBでした。音高は独唱から指定しました。楽器別分離の適合判定には使えません。

[C](../../../../../sdk/source-separation/examples/installed-c/pitch.c) · [JSON](../../../../../sdk/source-separation/examples/pitch.json) · [Python](../../../../../sdk/source-separation/tests/check_pitch.py) · [VocalSet](../../../../../sdk/source-separation/tests/voice-sources.json) · [JSON](../../../../../sdk/source-separation/tests/pitch-measurements.json)

## HPSS

従来のHPSS列挙関数が返すのは hpss と、順に harmonic（調波成分）、percussive（打楽器成分）の2出力です。ほかの方式は能力照会を使います。

```c
const char *ostf_separation_method_v1(size_t index);
const char *ostf_separation_role_v1(const char *method, size_t output);
int ostf_hpss_blocks_v1(uint64_t frames, unsigned channels, unsigned sample_rate_hz,
    size_t block_frames, void *user, ostf_hpss_read_v1 read_pcm,
    ostf_hpss_write_v1 write_pcm, ostf_hpss_cancel_v1 cancel, uint64_t *written_frames);
```

ワーカーから同じ位置を再読できる固定音源を使います。PCM配置は上記と同じで、出力単位は1～65536フレームです。位置は先頭を0とするフレーム数です。読み取り区間は前後で重なり、要求数を正確に返す必要があります。書き込み側は一時バッファ2本を同時に受け取り、成功時に0を返します。受理済みフレーム数の格納先はユーザーデータと分けます。

キャンセル関数は省略できます。読取前、読取後、書込前の照会で非ゼロを返すとコード3で停止します。読取不足や書込拒否は4です。必須の written_frames は受理済みの対だけを数えます。失敗時は途中の結果を破棄してください。完了時の両出力の長さは入力と一致します。

```text
read    [context | 65521 frames | context]
write            [H + P aligned] [next ...]
```

MITの測定例は48 kHzで和音と減衰する打音8回を自前で合成します。単独入力時の漏れは、反対側の出力エネルギーと入力エネルギーの比です。混合時の誤差は各推定と元の成分を比較します。各打音の開始5 ms前から20 ms後までのピーク変化と、開始10 msのエネルギー変化を測ります。

```sh
python examples/measure_hpss.py build/libostf_separation.so
```

<a id="install-for-an-external-c-project"></a>
## 外部Cプロジェクトへの導入

プレビューをビルドして指定先にインストールし、その場所を指定して外部Cサンプルを構成します。静的ライブラリを使う場合は、リンクのためにC++を有効にします。Windowsの共有ライブラリ版では、サンプルが実行ファイルと同じ場所にDLLをコピーします。

```sh
cmake --install build --config Release --prefix install
cmake -S examples/installed-c -B build-client -DCMAKE_PREFIX_PATH="$PWD/install"
cmake --build build-client --config Release
ctest --test-dir build-client -C Release --output-on-failure
```

インポートしたCMakeターゲットOSTFSeparation::ostf_separationをリンクし、PCMバッファーをostf_hpss_v1に渡します。インストールにはCヘッダーとMITライセンスが含まれます。 [外部Cサンプル](../../../../../sdk/source-separation/examples/installed-c/CMakeLists.txt)

<a id="separation-result"></a>

## separation-result/1

インストールしたCヘッダーで能力ごとに方式を照会します。0から順に問い合わせ、ライブラリ所有の記述子かNULLを受け取ります。harmonic-percussive だけが hpss を提供します。楽器別ステムに適合した方式はありません。未対応の組み合わせはPCMを読まずに5を返します。旧版には従来の関数を使用してください。

```c
#include <ostf_separation.h>
const ostf_separation_info_v1 *ostf_separation_query_v1(const char *capability, size_t index);
int ostf_separation_run_v1(const char *capability, const char *method,
                           uint64_t input_start, uint64_t frames, unsigned channels,
                           unsigned sample_rate_hz, size_t block_frames, void *user,
                           ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                           ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

```text
harmonic-percussive → hpss/2 → [0] harmonic     i → input_start + i
                             → [1] percussive   i → input_start + i
instrument-stems    → NULL
```

方式の版2は過渡音の判定方法を示します。モデル名・モデル版・モデルライセンスはnullです。MITはコードだけに適用されます。オフラインCPU処理のビルド先と検証済み環境のWindows x64を区別します。両出力は入力のサンプルレートとチャンネル数を保ち、受理フレーム数を共有します。

input_start は先頭フレームの配置位置です。コールバックの位置はクリップ先頭を0とし、前述の分割規則に従います。結果の格納先は別途指定します。必須引数の欠落や終端の桁あふれは1です。status が0の場合だけ確定し、失敗時は accepted_frames が正でも両トラックを破棄します。

Python例はクリップをメモリに保持し、全書き込み成功後に result.json と2本のPCM16 WAVを新規フォルダーにまとめて確定します。符号付きサンプルは pcm16_scale で割ってください。フォルダーの後にWAVを指定し、省略するとデモを使います。このJSONはOSTF文書とは独立した受け渡し例です。

```sh
python examples/result.py install/lib/libostf_separation.so result --origin 4294967313
python tests/check_result.py install/lib/libostf_separation.so
```

[C ABI](../../../../../sdk/source-separation/include/ostf_separation.h) · [C](../../../../../sdk/source-separation/examples/installed-c/main.c) · [Python](../../../../../sdk/source-separation/examples/result.py) · [JSON](../../../../../sdk/source-separation/tests/result.json)

Windows x64で和音から打楽器側への漏れは−12.20 dBから−21.03 dB、打音から持続音側への漏れは−3.69 dBから−10.94 dBになりました。ピーク時刻は8回とも一致し、初期エネルギーの低下は4.88～5.81 dBから1.47～1.98 dBに縮まりました。

```text
                         2026.12.18-rc.1    2026.12.20-rc.1
H → P (dB)                 −12.20      →       −21.03
P → H (dB)                  −3.69      →       −10.94
```

歌声も確認する場合は voice-sources.json に記載した4つの元WAVを voices/ に置きます。ハッシュ照合後に44.1 kHzで7728フレームずつ取り出し、合成した広帯域の打音を加えます。4人の持続母音から打楽器側への漏れは2.46～7.60 dB減りました。開発用の素材での測定です。ブラインド試聴やボーカル分離は行っていません。合成音だけの試験では --voices を省略します。

```sh
python tests/check_quality.py install/lib/libostf_separation.so --voices voices
python examples/compare_hpss.py old/libostf_separation.so install/lib/libostf_separation.so --voices voices
```

[VocalSet](../../../../../sdk/source-separation/tests/voice-sources.json) · [Python](../../../../../sdk/source-separation/examples/compare_hpss.py) · [JSON](../../../../../sdk/source-separation/tests/comparison.json)

楽器別ステムは方式・モデル版・出力役割の組・実行環境ごとに判定します。権利を確認した独立トラックと固定ミックスを用い、入力との整列と役割別の漏れ・歪み・過渡音の判定基準を測定前に定めます。参照素材が欠ける組は未評価とし、HPSSの結果を流用しません。

[C](../../../../../sdk/source-separation/examples/installed-c/main.c) · [Python](../../../../../sdk/source-separation/examples/measure_hpss.py) · [JSON](../../../../../sdk/source-separation/tests/quality.json)

[C](../../../../../sdk/source-separation/tests/hpss.c) · [Python](../../../../../sdk/source-separation/examples/separate.py) · [ostf_hpss.h](../../../../../sdk/source-separation/include/ostf_hpss.h)
