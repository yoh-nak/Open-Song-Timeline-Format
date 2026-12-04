<a id="portable-dsp-for-c"></a>
# C++向けPortable DSP

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/portable-dsp/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/portable-dsp/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/portable-dsp/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../sdk/portable-dsp/README.md)


この単体プレビューは、アプリケーションから渡された音声バッファーに一定のゲインを適用します。CMake 3.20以降とC++17対応コンパイラでビルドできます。ソースはこのディレクトリで完結し、インストール済みライブラリは次のCMakeターゲットを提供します。 `PortableDSP::portable_dsp`.

<a id="build-and-run"></a>
## ビルドと実行

このディレクトリを作業ディレクトリにします。ビルドし、単体テストを実行して、ローカルのインストール先に配置します。

```sh
cmake -S . -B build -DPORTABLE_DSP_BUILD_TESTS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
cmake --install build --config Release --prefix ./install
```

独立したサンプルアプリは、インストール済みのライブラリを見つけ、左右を交互に格納したステレオ2フレームを検証します。期待するサンプル値は `0.25`, `-0.25`, `0.5`, `-0.5`.

```sh
cmake -S examples/standalone -B example-build -DCMAKE_PREFIX_PATH="$PWD/install" -DCMAKE_BUILD_TYPE=Release
cmake --build example-build --config Release
ctest --test-dir example-build -C Release --output-on-failure
```

<a id="apply-gain-to-a-block"></a>
## ブロックにゲインを適用

```cpp
#include <portable_dsp/gain.hpp>

float samples[] = {0.5f, -0.5f, 1.0f, -1.0f};
const bool applied = portable_dsp::process_gain(samples, 4, 0.5f);
```

各サンプルに同じ線形ゲインを掛け、元のバッファーに書き戻します。個数はサンプル単位です。チャンネル別のバッファーを使う場合はチャンネルごとに呼び出します。ゲインが非有限値の場合、またはサンプル数が正でバッファーがnullの場合は、書き込み前にfalseを返します。有限の入力を渡し、結果が有限になるゲインを選んでください。処理は状態を持たず、メモリー確保、クリップ、ゲインのスムージングを行いません。

<a id="compatibility-and-distribution"></a>
## 互換性と配布

APIはソースプレビューです。利用側と同じコンパイラとランタイムでライブラリをビルドしてください。ツールチェーンをまたぐC++ ABIや浮動小数点結果の一致は保証の対象外です。APIを変更したときは利用側も再ビルドし、配布物にコミット識別子を記録してください。

このディレクトリ全体をコピーすれば、別のプロジェクトでソースからビルドできます。ビルドとインストール済みライブラリはOSTFファイルやプラグインSDKに依存しません。VST3、CLAP、AUは別のアダプターとして開発する計画です。このプレビューには、ゲイン処理、ブロックの処理関数、独立したC++サンプルが含まれます。

コードとサンプルはMITライセンスです。ライブラリやソースを配布するときは、ライセンス通知を含めてください。 [License](../../../../../sdk/portable-dsp/LICENSE)
