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
