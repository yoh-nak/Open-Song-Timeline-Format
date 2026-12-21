# OSTF Source Separation

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/source-separation/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/source-separation/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/source-separation/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](README.md)

<a id="planar"></a>

## 离线片段集成 · 2026.12.21-rc.4

在宿主的工作线程中调用 [ostf_separation_planar_v1](../../../../../sdk/source-separation/include/ostf_separation.h)。传入片段在时间线上的首帧、一个或两个独立的 float 声道数组和两组输出缓冲区。HPSS 的引导参数为空，pitch-comb 按相对片段起点的音符位置处理。可查询两个输出的角色。暂不支持按乐器分离。

开始时和每块处理后会报告进度。回调返回非零值即可取消，包括最后一块。调用期间独占缓冲区，仅在返回 0 时写入两条音轨。此方法暂存两份完整输出，长音频可使用原有的分块接口。旧版本不含此符号。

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

固定所选音频并记录编辑版本。复制输出角色名称后再卸载模块。若源音频已变更则丢弃结果，否则在 result.input_start 同时插入两条音轨。示例使用独立动态模块，不依赖特定插件格式。

输入必须是 −1 到 1 之间的有限值，每块 1 到 65536 帧。每个输出至少容纳全部帧，缓冲区不得重叠。错误码 1 表示参数无效，2 表示内存不足，3 表示取消，4 表示输入输出错误，5 表示方法不可用。即使 accepted_frames 等于总帧数，失败时也要丢弃全部结果。

## 整段音频的 HPSS

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../sdk/source-separation/README.md)



此 C++17 预览版可在练习时降低打击音量。在编辑器或插件的工作线程中对每个片段调用一次 C 函数。请勿在音频回调中调用。无需 OSTF 文件或模型。

```c
#include "ostf_hpss.h"
int ostf_hpss_v1(const float *input, size_t frames, unsigned channels,
                 unsigned sample_rate_hz, float *harmonic, float *percussive);
```

三个互不重叠的缓冲区各含帧数乘以声道数个交错 float。帧数和采样率须为正，限单声道或立体声，输入为 −1 到 1 的有限值。输出保留原始时钟和长度，峰值可能超过 1。返回值 0 表示成功，1 表示参数无效，2 表示内存分配失败。出错时两路输出保持不变。

1024 点 Hann 窗步长为 256，左右共享掩码。仅当九个时间窗完整且功率中位数超过下四分位数的八倍时，才采用下四分位数。超过持续音估计功率四倍的部分增强打击音。短片段上下文有限。C ABI 和输出顺序不变，但波形不同，请保留旧版输出以精确重放。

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

<a id="pitch-guided"></a>

## pitch-guided

### 2026.12.21-rc.3

Python 示例 --refine-harmonics 在 64 种 80 至 200 毫秒合成混音中将误校正从 16 次减至 0 次。单独衰减音的 16 种 ±25 音分偏差均得到校正。

partial-consensus/3 在每个音的五个窗口中检查谐波振幅和相位。相对候选音的变化超过测量能量的 2% 且原引导值能解释其中一半以上时，保留原值。44.1 和 48 kHz 下，六个相邻音的两路输出均与单独处理后拼接的结果一致。不支持连续追踪。默认行为和 C ABI 不变。复现旧结果时用 --guide 传入保存的 guide 数组并省略校正。

```text
220 Hz + (216.8 or 223.2 Hz)    × 4 phases
ms                   80  100  120  150  159  160  175  200
rc.2 changes / 8      2    2    4    4    2    2    0    0
rc.3 changes / 8      0    0    0    0    0    0    0    0
```

`python tests/check_short.py LIBRARY`

[Python](../../../../../sdk/source-separation/tests/check_short.py) · [rc.2 JSON](../../../../../sdk/source-separation/tests/short-rc2.json) · [rc.3 JSON](../../../../../sdk/source-separation/tests/short.json)

### 2026.12.21-rc.2

Python 示例 --refine-harmonics 在 32 种合成混音中将误校正从 16 次减至 0 次。另一位歌手的四次录音中，8 种偏调条件有 7 种比未校正时的目标误差更低。

partial-consensus/2 在至少两个原引导谐波与候选峰相隔至少两个频率格且功率不低于对应峰的 1/16 时保留原值。过近或过弱的竞争音仍可能漏检。默认处理和 C ABI 不变。复现旧结果时用 --guide 传入已保存的 guide 数组并省略校正。

下表是 277 Hz 伴奏下 ±25 音分共八种条件的 dB 算术平均值。四个参考音高均未改变。伴奏泄漏最多增加 0.54 dB。用 --takes 指定含清单中 WAV 的目录。

```text
dB (8)                 guide    partial-consensus/2
target error           -7.35         -13.85
target → residual      -7.35         -14.14
backing → target      -27.27         -27.23
```

`python tests/check_competing.py LIBRARY --takes takes`

[Python](../../../../../sdk/source-separation/tests/check_competing.py) · [rc.1 JSON](../../../../../sdk/source-separation/tests/competing-rc1.json) · [rc.2 JSON](../../../../../sdk/source-separation/tests/competing.json) · [Human Voice Dataset WAV / MIT](../../../../../sdk/source-separation/tests/other-voices.json)

### 2026.12.21-rc.1

Python 示例新增 --refine-harmonics。四段 VocalSet 元音的 24 种偏调条件下，目标误差均降低，伴奏泄漏最多增加 2.49 dB。

适用于基频较弱的持续音。必须提供 --guide，不能与 --refine-guide 同用。在音符中央最多 200 ms 内分析第 2 至第 8 次谐波。至少三个估计值须位于 8 音分范围内，谐波序号的最大公约数须为 1。仅在偏差中位数的绝对值为 6 至 50 音分时校正。少于 16 个周期或证据不足时保留指定值。result.json 中 requested_guide 为输入，guide 为应用值，guide_refinement 为 partial-consensus/1。默认处理和 C ABI 不变。不支持连续追踪或乐器识别。

下表为 ±25 音分、277 Hz 伴奏及每秒 0、9、18 dB 衰减条件下的 dB 算术平均值。12 个基准引导值未变。测试重复使用四段短录音。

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

Python 示例 steady-phase/3 支持音高稳定且呈指数衰减的声音。对 220 Hz 合成音的 +25 音分偏差，12 种条件中的成功校正数从 6 增至 12。96 种近邻音条件均无误校正。

使用 --refine-guide 时，若恒定振幅检查未通过，则在九个位置检查双声道是否符合共同的指数衰减。末端振幅须至少保留 25%，每处复振幅相对误差不得超过 4%。下例将每秒衰减 9 dB 的音与 277 Hz 混合一秒。不支持连续追踪或乐器识别。复现旧结果时请将保存的 guide 数组传给 --guide，并省略 --refine-guide。

```text
220 Hz + 277 Hz      guide (Hz)    target error (dB)
steady-phase/2         223.20          -10.94
steady-phase/3         220.00          -25.51
```

`python tests/check_decay.py LIBRARY` · [Python](../../../../../sdk/source-separation/tests/check_decay.py) · [JSON](../../../../../sdk/source-separation/tests/decay.json)

### 2026.12.20-rc.5

Python 示例采用 steady-phase/2 减少误校正。将 220 Hz 与 218 或 222 Hz 混合时，48 种条件中改动正确引导值的次数从 30 降至 0。

在最长半秒内取九个窗口检查候选音的振幅和相位。变化部分的能量超过 2% 时保留指定值。测试覆盖三种振幅比和八种相位。每秒 ±6 Hz 的扫频也保留指定值。不支持连续跟踪，音量变化时也可能跳过校正。要复现 rc.4，请将已保存的 guide 数组传给 --guide，并省略 --refine-guide。

```text
220 Hz + 222 Hz   (2:1, 0°)
steady-phase/1    +12.9892 cent
steady-phase/2      0.0000 cent
```

[Python](../../../../../sdk/source-separation/tests/check_nearby.py) · [JSON](../../../../../sdk/source-separation/tests/nearby.json)

### --refine-guide

对持续音可同时使用 --refine-guide 和 --guide。steady-phase/3 比较每个音中央四个重叠窗口的相位，每个音最多校正 50 音分，左右声道共用一个频率。时长不足、证据弱或不稳定时保留原值。result.json 用 requested_guide 保存原值，用 guide 保存实际值。省略该选项时行为不变。附近较强的音可能导致误判。

Python 示例新增可选音高校正。混合 220 和 277 Hz 时，±25 和 ±50 音分的目标误差均降低。残差信号的瞬态峰值仍位于第 72000 帧，保留 95.83% 的幅度。四段 VocalSet 元音在 +25 音分时无变化。不支持连续跟踪或乐器识别。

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

2026.12.20-rc.3 增加音高引导提取。独立 C++17 库和 Python 标准库示例不依赖 OSTF SDK 软件包。仅测试 Windows x64，未测试实际 DAW 或听感。

练习已知旋律时，为每个音指定基频。离线 CPU 方法 pitch-comb/1 在各声道内对同相位采样取平均，无需训练模型。同音高及其谐波上的其他声源也会通过。清辅音可能留在余量中。

```text
0                    96000                  192000 frames @ 48000 Hz
|------ 220 Hz -------|------- 330 Hz -------|
PCM → pitched-target + residual ≈ PCM
```

查询 OSTF_SEPARATION_PITCH 的索引 0。缺失时禁用引导提取。按时间顺序传入至少一个相对片段起点且不重叠的区间。无引导参数的旧接口对 pitch-comb 返回 5。HPSS 及乐器分轨可用性不变。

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

支持 8000 至 192000 Hz 的单声道或立体声。每段基频 50 至 1600 Hz，至少六个周期，两端各渐变约 3 ms。空白处余量保留原音。前后最多各读 100 ms。分块及错误规则见下文。无效引导在读取前返回 1。

```sh
python examples/result.py build/libostf_separation.so guided --guide examples/pitch.json
python tests/check_pitch.py build/libostf_separation.so
```

指定 220 Hz 时，277 Hz 的泄漏为 −38.77 dB，同音和高八度均约为 −0.02 dB。将四段 VocalSet 持续元音与 277 Hz 混合，含渐变的提取误差相对于各原始元音为 −16.64 至 −8.16 dB。基频取自独唱录音。此测试不能判定乐器分轨合格。

[C](../../../../../sdk/source-separation/examples/installed-c/pitch.c) · [JSON](../../../../../sdk/source-separation/examples/pitch.json) · [Python](../../../../../sdk/source-separation/tests/check_pitch.py) · [VocalSet](../../../../../sdk/source-separation/tests/voice-sources.json) · [JSON](../../../../../sdk/source-separation/tests/pitch-measurements.json)

## HPSS

原有 HPSS 枚举仅返回 hpss 以及 harmonic 和 percussive 两路。其他方法请使用能力查询。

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
python examples/measure_hpss.py build/libostf_separation.so
```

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

<a id="separation-result"></a>

## separation-result/1

通过安装的 C 头文件从索引零开始按能力查询方法。描述符归库所有，结束时返回 NULL。只有 harmonic-percussive 提供 hpss。乐器分轨尚无合格方法。未知组合返回 5，不读取 PCM。旧库请沿用原有函数。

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

方法版本 2 指瞬态加权算法。模型、模型版本及模型许可均为 null。MIT 仅适用于代码。离线 CPU 构建目标与已测试的 Windows x64 环境分开记录。两路保持输入采样率及声道数，共享已接收帧数。

input_start 指首帧位置。回调以片段起点为零，遵循上文的分块规则。单独提供结果指针。缺少必填参数或终点溢出返回 1。仅当状态为 0 时提交，失败时即使已接收部分帧也要丢弃两轨。

Python 示例在内存中保留片段，全部写入成功后才提交含 result.json 和两个 PCM16 WAV 的新目录。有符号采样值除以 pcm16_scale 即可还原。在目录后指定 WAV，省略则使用演示音频。该 JSON 是独立于 OSTF 文档的交换示例。

```sh
python examples/result.py install/lib/libostf_separation.so result --origin 4294967313
python tests/check_result.py install/lib/libostf_separation.so
```

[C ABI](../../../../../sdk/source-separation/include/ostf_separation.h) · [C](../../../../../sdk/source-separation/examples/installed-c/main.c) · [Python](../../../../../sdk/source-separation/examples/result.py) · [JSON](../../../../../sdk/source-separation/tests/result.json)

Windows x64 测量中，和弦漏入打击音从 −12.20 降至 −21.03 dB，打击音漏入持续音从 −3.69 降至 −10.94 dB。八次峰值时间均一致。初始能量损失从 4.88–5.81 降至 1.47–1.98 dB。

```text
                         2026.12.18-rc.1    2026.12.20-rc.1
H → P (dB)                 −12.20      →       −21.03
P → H (dB)                  −3.69      →       −10.94
```

如需测试歌声，将 voice-sources.json 所列四个原始 WAV 放在 voices/。校验哈希后按 44.1 kHz 各取 7728 帧，加入合成宽带打击音。四段持续元音漏入打击音降低了 2.46–7.60 dB。这是开发用样本测量，未做盲听或人声分离。省略 --voices 可仅测合成音。

```sh
python tests/check_quality.py install/lib/libostf_separation.so --voices voices
python examples/compare_hpss.py old/libostf_separation.so install/lib/libostf_separation.so --voices voices
```

[VocalSet](../../../../../sdk/source-separation/tests/voice-sources.json) · [Python](../../../../../sdk/source-separation/examples/compare_hpss.py) · [JSON](../../../../../sdk/source-separation/tests/comparison.json)

乐器分轨按方法、模型版本、输出角色组合和运行环境分别判定。须使用已授权的独立参考轨与固定混音，并在测量前规定对齐及各角色的泄漏、失真和瞬态判据。缺少参考素材时保持未评估状态，不能套用 HPSS 结果。

[C](../../../../../sdk/source-separation/examples/installed-c/main.c) · [Python](../../../../../sdk/source-separation/examples/measure_hpss.py) · [JSON](../../../../../sdk/source-separation/tests/quality.json)

[C](../../../../../sdk/source-separation/tests/hpss.c) · [Python](../../../../../sdk/source-separation/examples/separate.py) · [ostf_hpss.h](../../../../../sdk/source-separation/include/ostf_hpss.h)
