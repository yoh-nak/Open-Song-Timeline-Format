# OSTF Source Separation

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/source-separation/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/source-separation/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/source-separation/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../sdk/source-separation/README.md)



<a id="planar"></a>

<a id="offline-clip-integration--20261221-rc4"></a>
## オフラインクリップの統合・2026.12.21-rc.4

Run [ostf_separation_planar_v1](../../../../../sdk/source-separation/include/ostf_separation.h) 選択したクリップのホストワーカーで。 クリップの最初のタイムラインフレーム、1つまたは2つの連続フロート平面と2セットの目的地平面を渡します。 クリップ相対的なメモで、null ガイドまたはピッチコンブで HPSS を選択します。 方法記述子は2つのロールを供給します。 楽器の茎は使用できません。

進行中のコールバックは、ステージブロックごとにゼロで実行されます。 最後のブロックに含めてキャンセルするnonzeroを返します。 ステータス 0 以降にのみ、両方のトラックを公開します。 バッファをプライベートに保ち、全体で有効にして下さい。 このオフライン ルートは、メモリ内のフル アウトプットの両方を段階的に設定します。 長いセッションでは、既存のブロックコールバックを使用します。 古いバイナリは、このシンボルが欠けています。

~~~c
ostf_separation_planes_v1 pcm = {
    {left, right}, {{harmonicL, harmonicR}, {percussiveL, percussiveR}}, frames
};
ostf_separation_result_v1 result;
int status = ostf_separation_planar_v1(
    OSTF_SEPARATION_COMPONENTS, "hpss", NULL, 0, origin, frames, 2, rate,
    4096, &pcm, NULL, NULL, &result);
~~~

[planar_host](../../../../../sdk/source-separation/examples/installed-c/planar.c) → [clip_worker](../../../../../sdk/source-separation/examples/installed-c/worker.c) → [C ABI](../../../../../sdk/source-separation/include/ostf_separation.h) → 出力[インフォメーション][チャンネル]

安定した選択と編集のリビジョンをキャプチャします。 ワーカーが返されるまで読み込まれたモジュールを保ち、借りたロール文字列をコピーしました。 エディタスレッドでは、ソースが変更された場合、ストール結果を拒否します。 result.input_start で両方を追跡します。 たとえば、 DAW や プラグイン 形式の依存関係がないネイティブ モジュールを読み込みます。

容量の≥フレームが付いているdisjointの出力平面を使用して下さい. 提供サービス 1–65536 ブロックごとのフレームおよびfiniteの入力 [−1, 1]. ステータス 1 無効な入力を意味します。 2 割り当ての失敗, 3 キャンセル、 4 I/O 故障と故障 5 サポートされていない方法. 故障時 accepted_frames クリップの長さを等しい場合でも、破棄された作業をカウントします。

<a id="whole-clip-hpss"></a>
## 全クリップ HPSS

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

Python --refine-harmonics の例では、偽の変更は 16 から 64 の合成混合物を渡るゼロに 80–200 ms を持続させます。 全 16 個の単独の腐食制御は ±25 の cent のオフセットを訂正しました。

部分的なconsensus/3は各ノートの中の5つの窓の調和的な広さそして段階を点検します。 測定されたエネルギーの2%を上回る候補とガイドのバリエーションが半分以上のバリエーションを記述した場合、ガイドを保持します。 44.1 および 48 kHz では、6 個の隣接したノートが連結された単一ノートのレンダリングにマッチした出力の両方が出力されます。 連続的な追跡無し。 デフォルトとC ABIは変更されません。 以前の結果を再再生します。 保存されたガイド配列を --guide で絞り込みます。

```text
220 Hz + (216.8 or 223.2 Hz)    × 4 phases
ms                   80  100  120  150  159  160  175  200
rc.2 changes / 8      2    2    4    4    2    2    0    0
rc.3 changes / 8      0    0    0    0    0    0    0    0
```

`python tests/check_short.py LIBRARY`

[Python](../../../../../sdk/source-separation/tests/check_short.py) · [rc.2 JSON(ジェイソン)](../../../../../sdk/source-separation/tests/short-rc2.json) · [rc.3 JSON(ジェイソン)](../../../../../sdk/source-separation/tests/short.json)

### 2026.12.21-rc.2

Python --refine-harmonics の例では、16 から 0 までの誤ったガイドが 32 の合成混合物で変更されます。 別の歌手によって4を渡って、ターゲット誤ったガイドと比較して、8の解読されたケースの7で落ちた。

部分的なconsensus/2 は、2 つ以上の要求された調和が少なくとも 2 つの頻度の bins を少なくとも 1/16 の力とピークから残っているときガイドを保ちます。 未解決または弱い競合他社は、検出をエスケープすることができます。 デフォルトとC ABIは変更されません。 --guide と refinement を経由して保存されたガイド配列で古い結果を再生します。

Arithmetic 手段で dB 8つの±のため25 cent の場合と 277 Hzの裏付け. 全4つの基準ガイドが変更されていないまま. バックアップ漏れが最大で増加 0.54 dB. リストされているフォルダを渡す WAVs --takes へ。

```text
dB (8)                 guide    partial-consensus/2
target error           -7.35         -13.85
target → residual      -7.35         -14.14
backing → target      -27.27         -27.23
```

`python tests/check_competing.py LIBRARY --takes takes`

[Python](../../../../../sdk/source-separation/tests/check_competing.py) · [rc.1 JSONの特長](../../../../../sdk/source-separation/tests/competing-rc1.json) · [rc.2 JSON(ジェイソン)](../../../../../sdk/source-separation/tests/competing.json) · [ヒューマンボイスデータセット WAV/MIT](../../../../../sdk/source-separation/tests/other-voices.json)

### 2026.12.21-rc.1

Python の例は --refine-harmonics を追加します。 ターゲットエラーは、VocalSet の 4 つに全 24 個の減衰症例で落ちました。 2.49 dB までのバックアップ漏れが増加しました。

持続的なメモを弱体で試してみましょう. --guide を要求し、除外して下さい --refine-guide. 最多で 200 ノートセンターのms、調和をチェック 2–8. 少なくとも3つの見積りが必要です。 8 最高の共通のディバイザーが付いているcentの範囲そして調和的な徴候 1. 媒体のオフセットをmagnitudesだけ適用して下さい 6–50 恋物癖. より少数の入力を保って下さい 16 期間または不十分な証拠. でん result.json, requested_guide 入力は、適用された価値を導き、 guide_refinement は、 partial-consensus/1. デフォルトとC ABI 変更されていない. 連続的な追跡か器械の同一証明無し。

277 Hz の裏付けおよび 0、9 または 18 dB/s の ±25 cents のための dB の価値の有利な平均。 溶接の参照ガイドは変更されないままにしました。 これらの条件は4つの短い抜粋を再利用します。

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

Python の例は、安定したフェーズ/3 は、指数関数の decay で安定したピッチを受け入れます。 合成 220 Hz トーンの +25 センチメートルオフセットの補正は、6 から 12 の場合の 12 まで上昇します。 隣接する96個の検査では、誤った補正が発生しません。

--refine-guide を使うと、拒否された定数のトーンが9つのポジションで2番目のチェックを取得します。 どちらのチャネルは、少なくとも25%の振幅の残量と各ポジションの4%の相対的な複雑な振幅の誤差で共有指数の減衰に合わなければなりません。 例は、1秒あたり277 Hzで9 dB/s のデッケーを混合します。 連続的な追跡か器械の同一証明無し。 以前の結果を再再生するには、--refine-guide なしで --guide を介して保存されたガイド配列を供給します。

```text
220 Hz + 277 Hz      guide (Hz)    target error (dB)
steady-phase/2         223.20          -10.94
steady-phase/3         220.00          -25.51
```

`python tests/check_decay.py LIBRARY` · [Python](../../../../../sdk/source-separation/tests/check_decay.py) · [JSON](../../../../../sdk/source-separation/tests/decay.json)

### 2026.12.20 rc.5

Python の例では、偽の修正を削減するために、安定したフェーズ/2 を使用します。 220 Hz の目標と 218 または 222 Hz 隣接して、正しいガイドの変更は 30 から 0 に 48 のケースで落ちました。

Nineウィンドウは、提案されたトーンの振幅とフェーズを最大半分の秒で確認しました。 2%以上のエネルギーは、入力ガイドを維持します。 3つの振幅比と8相を試験しました。 ±6 Hz/s は供給されたピッチを保ちました。 連続して追跡せず、レベル変更ノートをスキップできます。 rc.4 を再再生するには、保存されたガイド配列を --refine-guide なしで --guide に渡します。

```text
220 Hz + 222 Hz   (2:1, 0°)
steady-phase/1    +12.9892 cent
steady-phase/2      0.0000 cent
```

[Python](../../../../../sdk/source-separation/tests/check_nearby.py) · [JSON](../../../../../sdk/source-separation/tests/nearby.json)

<a id="--refine-guide"></a>
### --refineガイド

使用 --refine-guide 持続可能なノートのための --guide を使って. steady-phase/3 各ノートセンター付近の4つのオーバーラップウィンドウ間で相を比較. それはほとんどので調節します 50 cents は 1 つのピッチを 1 つのノートごとに保ち、. 短く、弱い、または不安定な証拠は、ガイドが変更されていないまま. どちらのチャンネルも修正を共有. result.json 保存する requested_guide 効果的なガイド. フラグを省略すると、前の挙動が保存されます。. 近距離の強烈なトーンで、お見積りを誤ってもらえます。

Python の例のオプションガイドの改良。 277 Hz の伴奏との 220 Hz 調子のために、目標誤差は ±25 および ±50 の cents で落ちました。 残留ストライキは、フレーム72000に95.83%のピーク振幅で滞在しました。 +25セントのVocalSetの4個のVocalsetのVowelsは変更されませんでした。 連続的な追跡か器械の同一証明無し。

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
