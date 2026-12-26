# OSTF Source Separation

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/source-separation/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/source-separation/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/source-separation/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../sdk/source-separation/README.md)



<a id="planar"></a>

<a id="offline-clip-integration--20261221-rc4"></a>
## 离线夹集成 − 2026.12.21-rc.4.

Run [ostf_separation_planar_v1](../../../../../sdk/source-separation/include/ostf_separation.h) 在一个主机上工作,以获得一个选中的剪辑。 传出片段的第一个时间框架,一到两架相接相接的浮点飞机和两组目的地飞机. 选择带无向导的 HPSS 或带剪接相接注释的 pitch-comb 。 方法描述器提供了这两个角色. 仪器源源未出。

进度回调为0并在每个相接区块后运行. 返回非零以取消, 包括在最后一个区块 。 仅在状态 0后发布两首曲目. 在整个过程中保持缓冲装置的私人性和有效性. ▁这个离线路由阶段 都完全输出为内存。 ▁对于长会话,使用现有的块回调. 更古老的二进制缺少这个符号.

~~~c
ostf_separation_planes_v1 pcm = {
    {left, right}, {{harmonicL, harmonicR}, {percussiveL, percussiveR}}, frames
};
ostf_separation_result_v1 result;
int status = ostf_separation_planar_v1(
    OSTF_SEPARATION_COMPONENTS, "hpss", NULL, 0, origin, frames, 2, rate,
    4096, &pcm, NULL, NULL, &result);
~~~

[planar_host](../../../../../sdk/source-separation/examples/installed-c/planar.c) → [clip_worker](../../../../../sdk/source-separation/examples/installed-c/worker.c) → [C ABI](../../../../../sdk/source-separation/include/ostf_separation.h) ▁• 产出[角色][频道]

获取一个稳定的选择及其编辑版本. 将模块加载到工人返回为止,▁您已经复制了任何借用的角色串. ▁在编辑器线索上,▁如果源头改变, 拒绝▁stale▁结果. 将两个音轨一起插入 result.input_start. 示例加载本地模块,▁无 DAW ▁或者说 plug-in 格式依赖。

使用容量为% 1 帧的断接输出平面. 提供 1–65536 ▁每个区块和有限输入的帧 [−1, 1]. 状态 1 表示无效输入, 2 分配失败, 3 取消, 4 I/O 失败和 5 ▁不支持的方法. 失败时 accepted_frames 计算被丢弃的工作,即使它等于剪辑长度。

<a id="whole-clip-hpss"></a>
## ▁全剪 HPSS 系统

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

<a id="20261221-rc3"></a>
### 2026.12.21-rc.3 (中文(简体) ).

▁在Python-refine-homonics的例子中,64个合成混合物的假变化从16个下降到了零,持续了80-200毫秒。 ▁所有16个单独衰变控制器都纠正了±25%的抵消率。

部分共识/3检查口琴振幅和相相,每个音符内有5个窗口. ▁如果与候选人相比的变化超过所测量能量的2%,则该指南将保留该指南,而该指南将解释该变化的一半以上。 ▁在44.1和48克赫兹时,6个相相邻的音符的输出都与同音单音符相匹配。 ▁没有连续追踪。 默认和C ABI不变. ▁通过 -- guide 重放较早的结果和保存的向导阵列,而不作改进。

```text
220 Hz + (216.8 or 223.2 Hz)    × 4 phases
ms                   80  100  120  150  159  160  175  200
rc.2 changes / 8      2    2    4    4    2    2    0    0
rc.3 changes / 8      0    0    0    0    0    0    0    0
```

`python tests/check_short.py LIBRARY`

[Python](../../../../../sdk/source-separation/tests/check_short.py) · [rC.2 JSON 数据](../../../../../sdk/source-separation/tests/short-rc2.json) · [rC.3. JSON号](../../../../../sdk/source-separation/tests/short.json)

<a id="20261221-rc2"></a>
### 2026.12.21-rc.2 (韩语).

Python-refine-homonics的例子将32个合成混合物中的假向导变化从16个降低到0个. 与未修正的指南相比,在8个变形案件中,目标出错在7个。

▁当两个或两个以上要求的口琴从至少拥有1/16个功率的候选峰值中至少保留两个频率箱时,部分共识/2保留了向导. ▁未解或弱竞争者可以逃避被检测. 默认和C ABI不变. 重放一个旧结果,通过 -- guide 而不进行精细化保存的引导阵列。

算术在dB中指有277个Hz支持的8个±25%的病例. ▁所有四份参考指南都保持不变。 后退渗出增加可达0.54分贝. 将包含列出的WAVs的文件夹传递至 -- takes 。

```text
dB (8)                 guide    partial-consensus/2
target error           -7.35         -13.85
target → residual      -7.35         -14.14
backing → target      -27.27         -27.23
```

`python tests/check_competing.py LIBRARY --takes takes`

[Python](../../../../../sdk/source-separation/tests/check_competing.py) · [rC.1 JSON 数据](../../../../../sdk/source-separation/tests/competing-rc1.json) · [rC.2 JSON 数据](../../../../../sdk/source-separation/tests/competing.json) · [人类之声数据集 WAV / MIT](../../../../../sdk/source-separation/tests/other-voices.json)

<a id="20261221-rc1"></a>
### 2026.12.21-rc.1 (韩语).

Python的例子加-refine-谐音. 目标出错在四个VocalSet元音的所有24个调试病例中都下降了. 后退渗出增加至2.49分贝.

试试这个 持续纸条 基础薄弱. 要求 -- -- 指南并排除 -- --refine-guide. 最多结束 200 ▁在音符中心,检查口琴 2–8. 要求至少三个估计数在 8 百分率范围及口琴指数,常见指数最大 1. 仅对下列数值适用中位数: 6–50 百分点. 将输入保留在小于 16 期限或证据不足. 单位 result.json, requested_guide ▁是输入,引导应用值,以及 guide_refinement 实值 partial-consensus/1. 默认和 C ABI 不变. ▁没有持续跟踪或仪器识别。

dB值的算术手段为±25美分,有277Hz后卫和0,9或18dB/s等. 12份参考指南保持不变。 ▁这些条件重新利用了四个简短的节录.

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

[Python](../../../../../sdk/source-separation/tests/check_partials.py) · [JSON](../../../../../sdk/source-separation/tests/partials.json) · [VocalSet CC BY 4.0 (英语).](../../../../../sdk/source-separation/tests/voice-sources.json)

<a id="20261220-rc6"></a>
### 2026.12.20-rc.6 (英语).

Python的例子平相/3接受有指数衰减的稳定发球. 合成220赫兹语调后加25%的更正从12个案件中的6个增加到12个。 ▁在96个邻国的测试中,没有出现错误的更正。

使用 --refine-guide,一个被拒绝的常调在9个位置得到第二次检查. ▁两个通道必须匹配一个共享的指数衰变,每个位置至少还剩下25%的振幅和最多4%的相对复杂的振幅误差. 示例将9分贝/秒衰变与277赫兹相混合一秒. ▁没有持续跟踪或仪器识别。 ▁要重放早先的结果,▁请通过 -- guide 而不使用 -- refine-guide 提供保存的向导阵列 。

```text
220 Hz + 277 Hz      guide (Hz)    target error (dB)
steady-phase/2         223.20          -10.94
steady-phase/3         220.00          -25.51
```

`python tests/check_decay.py LIBRARY` · [Python](../../../../../sdk/source-separation/tests/check_decay.py) · [JSON](../../../../../sdk/source-separation/tests/decay.json)

<a id="20261220-rc5"></a>
### 2026.12.20-rc.5 (中文(简体) ).

Python的例子使用平相/2来减少错误的校正. ▁由于目标为220赫兹和218或222赫兹相邻,对正确向导的修改从30个下降到了48个案例的0个.

9个窗口间隔长达半秒,检查拟议音调的振幅和相位。 超过2%的变能保持了输入向导. ▁我们测试了三个振幅比和八个阶段。 ±6 Hz/s的扫射都保持了供给的投出. ▁这不会连续跟踪投出,并且可以跳过水平变化的音符. ▁要重放rc 4. 将所保存的导线阵列传入 -- -- guide 而不是 -- refine-guide 。

```text
220 Hz + 222 Hz   (2:1, 0°)
steady-phase/1    +12.9892 cent
steady-phase/2      0.0000 cent
```

[Python](../../../../../sdk/source-separation/tests/check_nearby.py) · [JSON](../../../../../sdk/source-separation/tests/nearby.json)

<a id="--refine-guide"></a>
### --refine-指针

使用 -- --refine-guide ▁有持续注释的 -- -- 指南. steady-phase/3 比较每个音符中心附近四个相重叠窗口的相位. 最多可以调整一下 50 ▁一分钱,每分一分. 短、弱或不稳定的证据使向导保持不变. ▁两个频道共享更正. result.json 保留 requested_guide 和有效指南. 刻出旗帜保留了先前的行为. 相邻的更强烈的语气会误导估计.

Python 例子中的可选指南改进. ▁对于220赫兹音与277赫兹辅音,目标误差为±25分和±50分. 余下打击仍停留在72000帧,峰值振幅为95.83%. 以+25美分计的4个VocalSet元音不变. ▁没有持续跟踪或仪器识别。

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
