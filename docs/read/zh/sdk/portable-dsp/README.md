<a id="portable-dsp-for-c"></a>
# C++ Portable DSP

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/portable-dsp/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/portable-dsp/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/portable-dsp/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../sdk/portable-dsp/README.md)


此独立预览版对应用程序提供的音频缓冲区应用固定增益。构建需要 CMake 3.20 或更高版本与支持 C++17 的编译器。源码目录可独立使用，安装后的库提供以下 CMake 目标： `PortableDSP::portable_dsp`.

<a id="build-and-run"></a>
## 构建与运行

请以此目录为工作目录。构建并运行单元测试，然后安装到本地前缀目录。

```sh
cmake -S . -B build -DPORTABLE_DSP_BUILD_TESTS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
cmake --install build --config Release --prefix ./install
```

独立示例查找已安装的软件包，并验证两个交错存储的立体声帧。预期采样值为 `0.25`, `-0.25`, `0.5`, `-0.5`.

```sh
cmake -S examples/standalone -B example-build -DCMAKE_PREFIX_PATH="$PWD/install" -DCMAKE_BUILD_TYPE=Release
cmake --build example-build --config Release
ctest --test-dir example-build -C Release --output-on-failure
```

<a id="apply-gain-to-a-block"></a>
## 对音频块应用增益

```cpp
#include <portable_dsp/gain.hpp>

float samples[] = {0.5f, -0.5f, 1.0f, -1.0f};
const bool applied = portable_dsp::process_gain(samples, 4, 0.5f);
```

函数在原缓冲区中对每个采样值乘以相同的线性振幅系数。长度以采样点计。使用分声道缓冲区时，每个声道调用一次。增益为非有限值，或缓冲区为空指针且长度大于零时，函数在写入前返回 false。请提供有限的采样值，并选择使结果保持有限的增益。函数无状态，不分配内存，不削波，也不平滑增益变化。

<a id="compatibility-and-distribution"></a>
## 兼容性与分发

API 目前以源码预览形式提供。请使用消费端的编译器和运行时构建库。预览版不保证跨工具链的 C++ ABI 或浮点结果一致。API 变更时请重新构建消费端，并随分发版本记录提交标识。

复制整个目录即可在其他项目中从源码构建。构建过程和已安装的软件包不依赖 OSTF 文件或插件 SDK。VST3、CLAP 和 AU 适配器另有开发计划。此预览版包含增益算法、音频块处理入口和独立的 C++ 示例。

代码和示例使用 MIT 许可证。分发库或源码时，请保留许可证声明。 [License](../../../../../sdk/portable-dsp/LICENSE)
