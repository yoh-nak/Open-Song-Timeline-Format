# OSTF Source Separation

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/source-separation/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/source-separation/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/source-separation/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../sdk/source-separation/README.md)



練習用に打音を小さくするためのC++17プレビューです。エディターやプラグインのワーカースレッドでクリップごとに一度、C関数を呼びます。オーディオコールバック内では使えません。OSTFファイルやモデルは不要です。

```c
#include "ostf_hpss.h"
int ostf_hpss_v1(const float *input, size_t frames, unsigned channels,
                 unsigned sample_rate_hz, float *harmonic, float *percussive);
```

重ならない3領域に各フレーム数×チャンネル数のfloatを交互配置します。フレーム数とHzは正、モノラルかステレオで、入力は有限の−1～1です。出力は原音と同じ時刻と長さで、振幅は1を超える場合があります。戻り値は成功0、引数不正1、メモリ確保失敗2です。失敗時は両出力を保持します。

全サンプルレートで1024サンプルのHann窓を256サンプルずつ移動します。左右の合計パワーから時間・周波数方向に各9点の中央値を求め、共通のマスクで持続音を推定します。残りには打音と漏れが含まれ、短い素材では前後の情報が不足します。歌声や個別の楽器を取り出す機能はありません。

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

HPSSの出力は順に harmonic（持続音成分）と percussive（打楽器成分。打音と残差を含む）の2つです。方式と各出力をそれぞれ0からNULLまで列挙します。未知の方式にはNULLを返します。現在は hpss のみです。新しい関数がない旧版では従来の一括処理を利用できます。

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
python examples/measure_hpss.py install/lib/libostf_separation.so
```

Windows x64の合成音試験では打楽器側への漏れが−12.20 dB、持続音側への漏れが−3.69 dBでした。8回ともピーク位置は一致しましたが、ピークは2.33～2.94 dB、初期エネルギーは4.88～5.81 dB低下しました。実録音の評価は未実施です。

将来モデル方式を追加する場合は別ID、順序付きの出力役割、権利確認済みの参照音源、役割別の漏れ・歪み・過渡音評価を定義します。HPSSの結果からボーカル、ドラム、ベースの分離精度は判断できません。

[C](../../../../../sdk/source-separation/examples/installed-c/main.c) · [Python](../../../../../sdk/source-separation/examples/measure_hpss.py) · [JSON](../../../../../sdk/source-separation/tests/quality.json)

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

[C](../../../../../sdk/source-separation/tests/hpss.c) · [Python](../../../../../sdk/source-separation/examples/separate.py) · [ostf_hpss.h](../../../../../sdk/source-separation/include/ostf_hpss.h)
