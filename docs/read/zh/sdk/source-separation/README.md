# OSTF Source Separation

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/source-separation/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/source-separation/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/source-separation/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../sdk/source-separation/README.md)



此 C++17 预览版可在练习时降低打击音量。在编辑器或插件的工作线程中对每个片段调用一次 C 函数。请勿在音频回调中调用。无需 OSTF 文件或模型。

```c
#include "ostf_hpss.h"
int ostf_hpss_v1(const float *input, size_t frames, unsigned channels,
                 unsigned sample_rate_hz, float *harmonic, float *percussive);
```

三个互不重叠的缓冲区各含帧数乘以声道数个交错 float。帧数和采样率须为正，限单声道或立体声，输入为 −1 到 1 的有限值。输出保留原始时钟和长度，峰值可能超过 1。返回值 0 表示成功，1 表示参数无效，2 表示内存分配失败。出错时两路输出保持不变。

所有采样率均使用 1024 点 Hann 窗，步长 256。对各声道功率之和沿时间和频率各取九点中值，得到共享软掩码。余量包含打击音和串音。短片段上下文有限。此功能无法单独提取人声或某一种乐器。

```text
PCM ──┬── HPSS ────────── H ──────┬── H + P ≈ PCM
      └── PCM − H ─────── P ──────┘
                                    H + 0.3 × P
```

在此目录构建。Python 示例在新文件夹中以相同增益写入三个 PCM16 WAV。省略输入可合成四秒音频。请按构建结果调整库路径，Windows 运行库可通过 --dll-dir 指定。

```sh
cmake -S . -B build -DBUILD_SHARED_LIBS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
ctest --test-dir build -C Release -V
python examples/separate.py build/libostf_separation.so demo
python examples/separate.py build/libostf_separation.so stems input.wav
```

HPSS 按顺序返回两路估计结果，即 harmonic（持续音）和 percussive（打击音及残差）。从零开始枚举方法和各路输出，直到返回 NULL。未知方法返回 NULL。目前只有 hpss。缺少新符号的旧版仍可整段处理。

```c
const char *ostf_separation_method_v1(size_t index);
const char *ostf_separation_role_v1(const char *method, size_t output);
int ostf_hpss_blocks_v1(uint64_t frames, unsigned channels, unsigned sample_rate_hz,
    size_t block_frames, void *user, ostf_hpss_read_v1 read_pcm,
    ostf_hpss_write_v1 write_pcm, ostf_hpss_cancel_v1 cancel, uint64_t *written_frames);
```

在工作线程中使用可随机访问且不变的音源。PCM 布局同上，每块输出 1 到 65536 帧，位置从零开始。读取区间会重叠，必须返回所请求的帧数。写入方同时接收两个临时缓冲区，成功返回零。已接收帧数与用户数据分开存放。

取消回调可选。在读取前后或写入前返回非零值以代码 3 停止。短读或拒绝写入返回 4。必需的 written_frames 只统计已接收的成对帧。失败时丢弃部分结果。成功时两路输出与输入等长。

```text
read    [context | 65521 frames | context]
write            [H + P aligned] [next ...]
```

MIT 示例以 48 kHz 自行合成和弦和八个衰减打击音。单独输入时以错误输出能量与输入能量之比衡量泄漏。混合时将各估计与干净参考比较。测量起音前 5 ms 至后 20 ms 的峰值变化及前 10 ms 能量变化。

```sh
python examples/measure_hpss.py install/lib/libostf_separation.so
```

Windows x64 合成测试中，漏入打击音为 −12.20 dB，漏入持续音为 −3.69 dB。八个峰值位置均未改变，但峰值降低 2.33 至 2.94 dB，初始能量降低 4.88 至 5.81 dB。尚未评估实际录音。

将来的模型须单独定义方法 ID、输出角色顺序和授权参考音源，逐角色测量泄漏、失真及瞬态。HPSS 结果不能代表人声、鼓或贝斯分离质量。

[C](../../../../../sdk/source-separation/examples/installed-c/main.c) · [Python](../../../../../sdk/source-separation/examples/measure_hpss.py) · [JSON](../../../../../sdk/source-separation/tests/quality.json)

<a id="install-for-an-external-c-project"></a>
## 为外部 C 项目安装

构建预览版并安装到指定目录，然后使用该目录配置独立 C 示例。链接静态库时须启用 C++。在 Windows 上，共享库示例会将 DLL 复制到可执行文件所在目录。

```sh
cmake --install build --config Release --prefix install
cmake -S examples/installed-c -B build-client -DCMAKE_PREFIX_PATH="$PWD/install"
cmake --build build-client --config Release
ctest --test-dir build-client -C Release --output-on-failure
```

链接 CMake 导入目标 OSTFSeparation::ostf_separation，并将 PCM 缓冲区传给 ostf_hpss_v1。安装内容包括 C 头文件和 MIT 许可证。 [外部 C 示例](../../../../../sdk/source-separation/examples/installed-c/CMakeLists.txt)

[C](../../../../../sdk/source-separation/tests/hpss.c) · [Python](../../../../../sdk/source-separation/examples/separate.py) · [ostf_hpss.h](../../../../../sdk/source-separation/include/ostf_hpss.h)
