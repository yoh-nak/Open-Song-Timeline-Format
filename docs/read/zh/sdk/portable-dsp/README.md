<a id="portable-dsp-for-c"></a>
# C++ Portable DSP

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/portable-dsp/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/portable-dsp/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/portable-dsp/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../sdk/portable-dsp/README.md)


独立的 Portable DSP 库可为 C++ 应用提供信号处理与正弦音源。构建需要 CMake 3.20 或更高版本与 C++17 编译器，安装后提供 `PortableDSP::portable_dsp`。C ABI 和 CLAP 示例为可选组件。

在 OSTF 仓库根目录执行 `python tools/package_source.py --portable-dsp`，可将已提交的 Portable DSP 源码打包为独立 ZIP。解压后从其根目录按下文构建。`SOURCE.json` 记录源提交，`SHA256SUMS.txt` 记录成员文件的校验值。

<a id="reverb-c"></a>
**通过 C ABI 1 复现离线方案**

解压独立源码 ZIP，使用 Ninja 和全新安装目录。独立 C99 客户端仅链接已安装的 C 共享库。动态查找函数前请查询 offline-reverb-v1。旧库没有此功能，六个旧版 v1 方案无需迁移。REVERB_WINDOWS_GOLDEN=ON 用于与 Windows x64 Clang 23.1.6 Release（641dae018）逐字节比较。

[c_api.h](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [main.c](../../../../../sdk/portable-dsp/examples/reverb-c/main.c)

```sh
cmake -G Ninja -S . -B build-c -DCMAKE_BUILD_TYPE=Release -DPORTABLE_DSP_BUILD_C_API=ON -DPORTABLE_DSP_BUILD_TESTS=ON
cmake --build build-c --target portable_dsp_c portable_dsp_prepared_heap_tests portable_dsp_loudness_tests
cmake --install build-c --prefix "$PWD/install-c"
cmake -G Ninja -S examples/reverb-c -B replay -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH="$PWD/install-c"
cmake --build replay
ctest --test-dir replay -V
```

传入不带终止符的 ASCII 字节。inspect 读取参数和输出长度，render 需要 2 × output_frames 个 float。原音与侧链各自提供完整样本数、声道数和采样率。下图为 48 kHz 交错排列。仅启用 duck_wet 时传入侧链。失败时保留原输出。非法数据或容量不足返回 INVALID_ARGUMENT，长度超限返回 RESOURCE_LIMIT，内存不足返回 OUT_OF_MEMORY。不可用于回调。

```text
int32_t portable_dsp_c_reverb_inspect(const char*, size_t, portable_dsp_c_reverb_info*)
int32_t portable_dsp_c_reverb_render(const char*, size_t, const portable_dsp_c_reverb_input*, const portable_dsp_c_reverb_input*, float*, size_t)
M0 M1 ... / L0 R0 L1 R1 ... -> wet <- key M / L R
dry + wet -> L0 R0 L1 R1 ...
```

<a id="playback-probes"></a>
**播放与响度验证**

在回调外准备和重置。跳转后重置并重新应用事件。交错 GainSmoother 按 1/0/3/3/5/17/3 帧分块，检查阶跃、渐变和拒绝错误更新。电平表使用 1/7/64/127/512/3/257 帧。堆测试观测 C++ new/delete。Windows x64 LLVM-MinGW 对象检查拒绝未知外部调用和间接跳转。无法排除运行库内部等待或系统调度暂停。未保证 DAW 或处理期限。

两者均使用 portable-dsp.loudness/1，验证了 44100 和 48000 Hz 的单声道和立体声。固定区间在 [start,end) 起点重置，read 扫描历史计算综合响度，read_range 分配内存并排序计算 LRA。实时 push 和 read_live 记录重置后已接受的前缀，包括峰值和每 10 ms 更新的最大值。瞬时和短时值使用每 100 ms 更新的完整 400 ms 和 3 秒窗口。实时不返回综合响度和 LRA。超出容量时拒绝整个块。重置清除历史。

打击声后的静音可能让 K 加权滤波器持续处理极小残值。仅当该滤波器输入为零且两个状态的绝对值都小于 1e−200 时才清空该滤波器。宿主浮点设置、测量窗口、API 和方案均不变。请重新编译 C++ 客户端。

在 Windows x64 Clang 23.1.6 下测试 44100/48000 Hz、单声道和立体声、64/256 帧。预热至少四秒后每组调用 push 和 read_live 共 2048 次。八组打击后静音的线程周期中位数下降 74–81%。24 组读数汇总值与 rc.3 相同。两轮各 49152 次，超时分别为 92 和 46 次。周期数包含测量开销，无法确定等待时间。未验证真实 DAW 的处理期限。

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
## 离线复现普通混响与 Reverse Reverb

要为鼓声添加近距离反射，请设置 plan.space = ReverbSpace::room。要获得扩散的立体声混响，请使用 ReverbSpace::plate。默认仍为 ReverbSpace::hall。ReverbPlan 大小有变化，请重新编译 C++ 客户端。Hall 的保存字节不变。Room 和 Plate 使用相同字段，标识分别为 portable-dsp.offline-room/1 和 portable-dsp.offline-plate/1。旧版读取器会拒绝新标识。未知空间将返回失败并保留原输出。三种空间均支持离线正向和反向处理。

试听示例还生成 room.wav、plate.wav、reverse-room.wav 和 reverse-plate.wav。下图从第一个混响采样向尾部计帧，反向时向开头计帧。Room 产生清晰的第二次反射，Plate 的左右声道在不同时刻扩散。

```text
48 kHz       0       17    19                          146
Room L/R     |------------------------------------------|
Plate L      |--------|
Plate R      |----------|
```

解压开发版 ZIP 后使用 Ninja 和新的安装目录。独立示例仅链接已安装的 Core。最后一行可选，用 Python 3 在新目录中生成 dry.wav、hall.wav 和 reverse.wav。Windows 下请给 reverb_check 加上 .exe。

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
### 输入与输出

提供完整的 48 kHz 单声道或立体声交错 float 缓冲区，取值 [−1,1]。只处理预先读取的区间 [first, first+count)。单声道复制到左右声道，输出为不限幅的立体声。空区间、越界、非法采样或接线错误返回 false 并保留原输出。内存分配异常会向上传递。

<a id="sidechain"></a>
### 侧链

仅在启用 duck_wet 时传入采样率和总帧数相同的单声道或立体声控制信号。反向处理时控制信号仍沿原时间轴前进。仅压低选区内的混响（−24 dBFS，4 比 1，启动和释放均为零）。满幅控制信号使混响降低 18 dB，干声保持 0.0875。

<a id="latency-and-dry-placement"></a>
### 延迟和干声位置

两种模式均需预先取得完整区间。仅反转混响路径。用有符号时间把输出放在 first − dry_offset_frames。允许负起点，或用 keep_length 裁剪至选区。对齐后干声延迟为零，反射相距 25 ms。下表在 [97,9698) 的 4897 帧放置脉冲测得。

```text
48 kHz        dry_offset_frames   dry    nearest wet   tail_frames
Hall                          0    4800         6000         78030
Reverse                   78030   82830        81630             0
Reverse keep_length           0    4800         3600             0
```

<a id="tail-length"></a>
### 混响长度

B = decay_cs × 480 + pre_ms × 48 + 4830 帧。普通模式加在末尾，反向模式加在开头。启用 keep_length 或混合量为零时 B 为零。150/25/650 时输出 87631 帧。左侧混响在 100 ms 窗口内的均方根从 0.00354002 降至远端的 0.000000505。导出范围不保证完全静音或精确的 RT60。

<a id="save-and-restore"></a>
### 保存与恢复

ASCII 格式 portable-dsp.offline-hall/1 用空格分隔整数 first、count、reverse、keep、duck、decay_cs（20–600）、pre_ms（0–200）、mix_permille（0–1000）。请重新提供音频与侧链。未保存运行中的状态。同一构建的独立进程在每个方向均复现了完全相同的 701048 字节。

**仅支持离线处理。实时支持需要另行在真实宿主中测试分块、自动化、重置、跳转和处理期限。这些测试尚未进行。**

<a id="shift-a-steady-note-in-a-wav"></a>
## 移调 WAV 中的持续音

Python 离线示例可将 16–48 kHz 单声道 PCM16 选区移调 ±600 音分。请选择基频稳定在 80–1000 Hz 的 50 毫秒至 1 秒片段。若分析窗不可靠或偏离中位数超过 15 音分，程序会拒绝处理。总帧数及选区外的 PCM 保持不变。不复制附加块，不保留共振峰，也不执行 Audio Model 编辑计划。

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_shift_wav.py examples/sdk/anchored-sustain/source.wav shifted.wav --start-frame 4800 --frame-count 14400 --cents 300
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py shifted.wav --start-frame 10000 --frame-count 4096
```

在 48 kHz 示例中，中间 300 毫秒从 440.02 Hz 升至 523.28 Hz。首尾各 100 毫秒的采样值完全相同。JSON 目标值是预测值，请单独测量输出。

<a id="pitch-shift-v1--preview-and-apply-a-vocal-range"></a>
<a id="pitch-range-v1"></a>
### pitch-shift v1 — 预听并应用单音歌唱选区移调

离线启动 `pitch_range.py`，传入原始 WAV 路径，从标准输入读取一个 UTF-8 JSON 对象（最多 4096 字节，键不可重复）。应用时追加新的输出路径，将 `action` 改为 `apply` 并添加返回的 `previewId`，其他字段保持不变。`sourceSha256` 是整个原文件的 SHA-256 小写十六进制值。每次调用都对同一份私有副本计算哈希并处理。采纳前应核对片段绑定。ID 绑定测量值、编辑条件和 PCM，不授予权限。

从零开始以整数帧指定 `[startFrame, startFrame + frameCount)`。单声道 PCM16，采样率 R 为 16000–48000 Hz。在文件内选取 W = 4 × ceil(R/80) 至 R 帧。`cents` 是 −600 至 600 的有限数，频率比为 2^(cents/1200)。零音分也检查音高。保留采样率、总帧数、选区外 PCM 及两端样本。处理信号权重为 min(1, 距最近端点的帧数 / (2P))，P 为周期帧数中位数。不保留附加块或共振峰。

共用 `analyze_pcm_window` 对声道 0 测量，宽度 W 的窗口从头到尾均匀分布，步长不超过 W/2。去均值 RMS < 0.001、无周期、基频超出 80–1000 Hz、周期性 < 0.95 或偏离 R/P 超过 15 音分均拒绝。`windows` 保留原测量值，`targetPitchHz` 是预测值。预听通过标准输出返回元数据和选区 `pcm16leBase64`。应用时重新计算并核对 ID 后新建完整 WAV。失败时退出码 2，标准错误 JSON 返回 `stale-source`、`stale-preview`、`destination-exists` 或分析原因及 `window`。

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

一位歌手的四次录音，每段 7728 帧，44.1 kHz，移调 ±200 音分。16 个内部窗口的平均绝对误差为 0.792 音分，最大 3.489。8 处接缝的阶跃均无变化。淡入淡出区相邻差峰值比最高为 1.08。未做听感评估。可用验证 JSON 中 `sourceDirectory` 的四个文件重测。

[PCM / JSON](../../../../../sdk/portable-dsp/examples/c-api/pitch_range_voice.json) · [Human Voice Dataset](https://github.com/vocobox/human-voice-dataset/tree/77248fc69fd93c40a69d49c0cade4144c5d7a9f4)

```sh
python sdk/portable-dsp/examples/c-api/measure_pitch_range.py artifacts/pitch-voice-v1
```

<a id="pitch-listen"></a>

选取 VocalSet 四名歌手的稳定片段，随机排列为八组原音与移调音。将测量 JSON 中列出的四个 WAV 从 `sourceDirectory` 下载至输入目录。32 个内部窗口的平均绝对误差为 0.713 音分，最大 2.767。16 处接缝阶跃和选区外采样值均未改变。仅向听者提供 `listen/`，用 `index.html` 评价 250 和 425 毫秒处的点击声并导出 CSV，再核对 `key.json`。音高变化可能暴露编辑结果。尚无听感评价。

[VocalSet](https://zenodo.org/records/1442513) · [JSON](../../../../../sdk/portable-dsp/examples/c-api/pitch_listen.json)

```sh
python sdk/portable-dsp/examples/c-api/pitch_listen.py artifacts/pitch-listen-v1 artifacts/pitch-listen-v1/review
```

<a id="pitch-session-v1"></a>

**保存分析并按不同曲线重新渲染**

Python 3.12 离线示例。单声道 PCM16 WAV，16–48 kHz。最多 64 个连续区间 `[起始帧,结束帧,类型]`，总长不超过两秒，以原始第零帧为基准，右端不含。`mono` 使用共用的 `analyze_pcm_window`，窗长 W = 4 × ceil(采样率/80)，步长 W/4，包含末窗。`unvoiced` 由宿主标记，保留原音。无 F0、周期性低于 0.95 或长度不足 W 的区间按 `undetected` 保留。拒绝区间空隙、重叠和已声明的多音。不能保证识别未声明混音。

`analysis.json` 记录完整 WAV 的 SHA-256、采样率和帧数。每份 `pitch-curve-v1` 用 `analysisSha256` 绑定分析文件原始字节。在起点和结束边界间按升序指定 2–256 个 `[原始帧,整数音分]` 点，在 ±600 音分内线性插值。修改曲线副本即可从原音重新渲染。各有声段独立重置相位，不跨界读取。两端各保留一个周期，在内侧两个周期混合。无有声段时拒绝输出。采样率和长度不变，对齐延迟和尾音为零帧。不保留附加块或共振峰。

另一 Node 宿主调用相同 Python 渲染器，对照可信记录核对原音、分析、曲线、范围、选区 PCM 和完整 WAV。不匹配时不输出。将两个演示目录放在 `pitch_session.html` 旁，试听移调、颤音、清音及边界。静音操作测试不算听感评价。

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

**2026.12.20-rc.6 · 独立 Node 音高渲染器**

Node 24 无需启动 Python 或安装 SDK 即可重开 Python 保存的编辑。请在 `examples/c-api/` 中使用上面的测试会话。`reopen` 在创建文件前核对独立保存的可信记录的全部字段，包括原音、区间、选区 PCM 和完整 WAV 摘要。`render` 接受新曲线并向标准输出返回 JSON 记录。请单独保存。不会覆盖已有文件。失败时通过标准错误返回 JSON，退出码为 2。原 Python 版本仍可用。

仅支持标准 44 字节 RIFF 头及单个数据块的单声道 PCM16 WAV，16–48 kHz。每个 WAV 上限 64 MiB，每个 JSON 上限 1 MiB。拒绝附加块，目标文件系统须支持硬链接。沿用 v1 帧时钟、原音保留区间和曲线限制。可选 Python 验证命令检查已保存会话与 48 kHz 未检测区间。字节一致仅在测试素材上验证。未实现独立音高检测，未做实际 DAW、实时或听感评估。

```sh
node pitch_render.cjs reopen controlled/source.wav controlled/analysis.json controlled/up.curve.json recalled.wav controlled/up.receipt.json
node pitch_render.cjs render controlled/source.wav controlled/analysis.json controlled/ramp.curve.json new.wav
python verify_pitch_node.py controlled vocal
```

Node 24 开发示例。提供原 WAV、pitch-history/1 历史及单独保存的历史摘要。版本从 0 开始，省略时使用当前版本。仅重新渲染所选版本并核对记录，不修改历史。

```sh
node pitch_render.cjs history source.wav history.json HISTORY_SHA256 preview.wav 0
```

用 C++ 重渲染时，在 history 前添加 --native 和受信任的 pitch_pcm 绝对路径。由宿主选择可执行文件，失败时停止处理。

<a id="pitch-cpp"></a>

**2026.12.20-rc.7 · C++17 离线音高编辑**

要保留辅音并移调人声，请包含 `portable_dsp/offline_pitch.hpp`，仅传入从原始绝对帧 `first` 开始的单声道 PCM16 选区。`rate_hz` 为 16000–48000 Hz，最长两秒。`curve` 从起点到右侧不含的结束边界，按升序包含 2–256 个整数音分点（±600）。`voiced` 指定按顺序排列且不重叠的有声区间，每段至少 4 × ceil(rate_hz/80) 帧，并提供按绝对帧升序排列的 80–1000 Hz 测量值。点间线性插值，端点保持最近值。宿主核对原音并排除清音、未检测和多音重叠区间。未指定部分保留原音。各段重置相位，两端保留一个周期，再混合两个周期。长度不变，无对齐延迟或尾音。计划无效时返回 false 且不修改输出。分配内存可能抛出异常。不保证保留共振峰。

从 Portable DSP 根目录使用上述测试会话。`--native` 仅接受可信本地程序的绝对路径。C++ 处理 PCM，Node 核对记录并保存 WAV。省略此参数仍用 JavaScript。内部数据流不是公开 ABI。无需 SDK 包或扩展。仅验证 Windows 测试素材，未验证实际 DAW、实时处理或听感。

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

用独立缓冲区试听已保存的编辑，应用前由宿主重新核对原音摘要。ABI 1 保留原有函数，新增 `offline-pitch-v1`。动态加载时须同时检查功能 ID 和函数符号。C99 示例直接链接新版库。沿用上文 C++ 的范围限制与示意图，指定 1–40 个有声区间。每次从原音开始，可在工作副本上原地处理。容量以采样点计。成功（0）写入 `frames` 个采样点。参数无效（1）、内存不足（2）、内部错误（3）或超出资源上限（5）均保持输出不变。仅在 Windows x64 上离线验证，尚未进行实际 DAW 测试或听感评估。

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
## 构建与运行

请以此目录为工作目录。构建并运行单元测试，然后安装到本地前缀目录。

```sh
cmake -S . -B build -DPORTABLE_DSP_BUILD_TESTS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
cmake --install build --config Release --prefix ./install
```

使用 MSVC 时，请为每种构建配置设置独立的安装前缀，并让使用方项目指向相同配置的安装前缀。Debug 和 Release 默认使用相同的库文件名，安装到同一个前缀时，后安装的配置会覆盖二进制文件。

运行 `ctest --test-dir build -C Release -R portable_dsp_prepared_heap --output-on-failure`，可检查准备完成后的处理过程中是否发生 C++ 内存分配或释放。测试先观察延迟历史缓冲区的替换，再检查增益渐变、延迟、biquad 和 FIR 滤波、侧链压缩、前瞻限幅及尾音、正弦波复音池。测量在静态链接测试的当前线程上进行，覆盖交错和分平面音频块。宿主回调耗时、共享库及插件边界需另行测量。

独立示例查找已安装的软件包，并验证两个交错存储的立体声帧。预期采样值为 `0.25`, `-0.25`, `0.5`, `-0.5`.

```sh
cmake -S examples/standalone -B example-build -DCMAKE_PREFIX_PATH="$PWD/install" -DCMAKE_BUILD_TYPE=Release
cmake --build example-build --config Release
ctest --test-dir example-build -C Release --output-on-failure
```

应用可声明所需的已安装组件。`Core` 提供 `PortableDSP::portable_dsp`。在使用 `PORTABLE_DSP_BUILD_C_API=ON` 构建时，`C` 提供 `PortableDSP::portable_dsp_c`。缺少必需组件时，CMake 会在配置阶段报错。

```cmake
find_package(PortableDSP CONFIG REQUIRED COMPONENTS Core OPTIONAL_COMPONENTS C)
```

如果应用必须使用共享 C ABI，请使用 `find_package(PortableDSP CONFIG REQUIRED COMPONENTS C)`。原有的 `find_package(PortableDSP CONFIG REQUIRED)` 仍可加载已安装的目标。

使用自定义安装布局时，请将 `PortableDSP_DIR` 设为包含 `PortableDSPConfig.cmake` 的目录。向 `tests/cmake-package` 中的检查传入 `EXPECTED_INSTALL_PREFIX`，指定移动后的安装根目录，即可验证头文件和二进制文件均从该目录内解析。

<a id="call-fixed-gain-through-the-c-abi-preview"></a>
## 通过 C ABI 预览调用固定增益

构建可选的共享库，即可从 C 或能加载 C 库的语言调用 Portable DSP。示例使用 C99 编译器并链接已安装的目标 PortableDSP::portable_dsp_c。请在当前目录执行以下命令。

```sh
cmake -S . -B c-abi-build -DPORTABLE_DSP_BUILD_C_API=ON -DCMAKE_BUILD_TYPE=Release
cmake --build c-abi-build --config Release
cmake --install c-abi-build --config Release --prefix ./c-abi-install
cmake -S examples/c-api -B c-example-build -DCMAKE_PREFIX_PATH="$PWD/c-abi-install" -DCMAKE_BUILD_TYPE=Release
cmake --build c-example-build --config Release
ctest --test-dir c-example-build -C Release --output-on-failure
```

C ABI 安装包含名为 `portable-dsp-c` 的 pkg-config 模块。若前缀不在工具的搜索路径内，请将 `PKG_CONFIG_PATH` 指向已安装库目录中的 `pkgconfig` 子目录。使用 `pkg-config --cflags --libs portable-dsp-c` 获取头文件和链接选项，`--modversion` 返回 C ABI 版本。安装目录相对于前缀时，移动后的安装仍能解析元数据。 使用 pkg-config 时，请选择不含空格的安装路径。路径含空格时，请使用 CMake 软件包。

调用处理器之前，请将加载的 ABI 版本与 PORTABLE_DSP_C_ABI_VERSION 比较。ABI 版本描述原生接口，与 SDK 版本独立。

将链接到旧版 ABI 1 的 C 可执行文件、链接时使用的共享库和替换库传给 `check_abi_replacement.py`。链接时使用 Linux 的 `$ORIGIN` 或 macOS 的 `@loader_path` 在可执行文件所在目录查找共享库。测试要求隔离后的程序在缺少共享库时无法启动，再对比同一程序使用两份库的输出并记录 SHA-256。分发 CI 重放 工作流固定的 SDK 发布版 和更早的开发快照。与发布版比较时，`--allow-identical-library` 会在两个库的字节完全相同的情况下继续执行检查，并记录 `sameLibraryBytes: true`。

在 Windows 上比较文件名不同的 MSVC 和 MinGW DLL 时，请传入 `--stage-replacement-as-imported`。检查会仅在临时测试目录按原导入名称复制替换 DLL，并记录两个文件名。

在 Apple 平台上，CMake 会在配置阶段根据 `c_api.h` 的公开声明生成共享库的导出符号。

```c
#include <portable_dsp/c_api.h>

uint32_t portable_dsp_c_abi_version(void);
int32_t portable_dsp_c_process_gain(float* samples, size_t sample_count, float linear_gain);
```

传入可写的原生 IEEE 754 Float32 采样缓冲区。sample_count 计算的是单个采样，两帧交错排列的立体声包含四个采样。例如增益 0.5 会在同一缓冲区内将 [0.5, −0.5, 1, −0.25] 变为 [0.25, −0.25, 0.5, −0.125]。

PORTABLE_DSP_C_OK 为 0。PORTABLE_DSP_C_INVALID_ARGUMENT 为 1，且保持输入缓冲区不变。后者包括计数非零但指针为空，以及增益不是有限数的情况。若增益有限，计数为零时允许空指针。请提供有限的采样和能使结果保持有限的增益。调用不会分配内存、执行削波或进行文件读写。

该库为预览版。请针对目标架构使用配套的头文件和库进行构建和测试。使用 C 调用约定和原生 size_t 调用共享库的 C 入口。默认构建仍可使用核心 C++ 目标。

宿主可以在不同线程中处理不同的 C 句柄，并使用独立的可写缓冲区。重置、修改设置或销毁句柄前，请先结束该句柄上的处理。已安装库的延迟测试在三个线程中交替使用交错和分平面音频块，并核对每路音频的延迟采样。

在 Windows 上用 LLVM-MinGW 运行构建测试时，将工具链运行时 DLL 加入 PATH。安装得到的 C 共享库静态链接工具链 C++ 运行时。

若要验证跨越已安装 Windows DLL 的预备处理调用，请使用 MSVC 的动态调试 CRT 以 Debug 模式构建 DLL 和 C 示例。安装 DLL 后，配置 C 示例时加入 `-DPORTABLE_DSP_CHECK_DEBUG_HEAP=ON`，再运行 `ctest --test-dir c-example-build -C Debug -R portable_dsp_c_prepared_heap --output-on-failure`。探针先确认可观察到 DLL 分配和释放延迟缓冲区，再检查延迟、增益渐变、分平面 FIR、自动化侧链压缩，以及前瞻限幅器处理和排空期间的 CRT 堆调用。测量仅涉及测试线程。音频回调耗时和 Release 运行时需要另外测量。

探针还检查预先准备的正弦复音池在平面缓冲区和交错缓冲区中的渲染。交错块检查立即停止后的复音槽位复用，以及发声中的增益和频率更新。

已安装 DLL 的探针还串联运行预先准备的增益、双二阶滤波器和延迟。它在 48 与 96 kHz 下，使用 4 帧和 7 帧分块，将立体声输出与独立计算的参考比较。增益斜坡跨越块边界，最后几块包括延迟后的滤波尾音和一个较短的最后回调。探针校准同步读取检测，并在每次串联回调前后检查 Windows 进程 I/O 计数和回调线程的堆操作。线程等待和音频设备的截止时间需要单独测量。

同一个 Debug C 示例还注册了独立的等待链测试。另一个线程在工作线程以 48 kHz 连续处理 128 帧块时进行观测。首先确认 Windows 能报告已知的竞争互斥锁及其所有者。观测针对 Windows 支持的等待链。采样间隙中的短暂等待、不受支持的等待以及音频设备截止时间需另行验证。

```sh
ctest --test-dir c-example-build -C Debug -R portable_dsp_c_wait_chain --verbose
```

<a id="run-the-planar-chain-in-wasapi"></a>

#### 在 WASAPI 上运行平面 DSP 处理链

Windows WASAPI 参考宿主通过已安装的平面 C ABI 运行同一条立体声增益、单极点低通滤波和延迟处理链。输入和增益事件重复播放，滤波器和延迟状态在回调之间延续。宿主先比对计算得到的 PCM，再向设备提交静音。三个客户端采样率均在混音采样率为 48 kHz 的同一共享模式设备上测量。实际音频输出、其他宿主和计数范围之外的等待需要另行验证。

在已安装的 Debug C 示例中启用 WASAPI 构建选项。先执行无需设备的回归测试，再使用 Windows 的立体声 Float32 共享模式设备运行观测脚本。将 PROBE 和 DLL 替换为构建生成的文件，每个采样率使用独立的报告路径。

```sh
ctest --test-dir c-example-build -C Debug -R portable_dsp_c_wasapi_planar_chain_samples --output-on-failure
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL report-48000.json --fixture planar-gain-filter-delay --sample-rate 48000 --blocks 64 --observe-heap --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL report-48000.json --verify
```

若要测量已安装 Release 库的处理时间，请配置 C 示例时加入 `-DPORTABLE_DSP_BUILD_TIMING_EXAMPLE=ON`，再运行 `ctest --test-dir c-example-build -C Release -R portable_dsp_c_timing -V`。测试测量 48 kHz 分平面立体声处理链，其中包括 FIR、使用独立单声道检测信号的自动化侧链压缩器和前瞻限幅器。对于 64、256 和 1024 帧的每种块大小，预热 128 块后测量 20,000 块，记录中位数、p95、p99、最大值及超过音频块周期的次数。测量包含调用线程的调度耗时。初始化、填充缓冲区和设备输入输出不在测量范围内。

分发共享库时，请随附 Portable DSP 的 MIT 许可声明，以及二进制文件所含工具链运行库要求的声明。

<a id="carry-a-gain-ramp-across-c-audio-blocks"></a>
<a id="discover-processing-in-the-loaded-c-library"></a>

### 查看已加载 C 库提供的处理能力

离线编辑器可在库列出 `sample-peak-limiter-lookahead` 时提供前瞻限幅器。先检查 ABI 版本。`portable_dsp_c_capability_id(size_t index)` 返回从零开始的索引对应的 ID，若超出范围则返回 `NULL`。ASCII 字符串由库持有，在卸载前有效。请用 ID 文本进行比较或保存，枚举顺序可能变化。

较早的 ABI 1 库可能没有枚举函数。动态加载时先查找该函数，若未找到，则检查所需函数的符号。已有渲染函数中后来加入的事件类型在支持情况未知时不提供相关控件。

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

[C 头文件](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)列出了当前 ID 及相关声明。[安装库校验示例](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_exports.py)核对导出符号，并枚举这些 ID。

<a id="preflight-a-native-sidechain-compressor"></a>

### 预检原生侧链压缩器

库公布 compressor-preflight 后，宿主可在创建句柄前核对时钟、块长、主输入和检测输入的声道数、曲线事件容量及临时空间预算。诊断会指出被拒绝的字段，预算不足时会报告所需字节数。内存是否能分配以及样本是否有效，由各自的调用确认。

[C ABI 声明和诊断字段](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [C99 处理示例](../../../../../sdk/portable-dsp/examples/c-api/compressor_preflight.c)

安装后的示例测试立体声主输入加单声道检测，以及带曲线事件的立体声检测。它验证临时空间上限和拒绝字段，然后处理一个分平面音频块。

```sh
ctest --test-dir c-example-build -C Release -R portable_dsp_c_compressor_preflight -V
```

### 在 C 音频块之间延续增益渐变

每个音频流创建一个 `portable_dsp_c_gain_smoother`。最大块大小和事件数决定处理上限及预分配空间。`portable_dsp_c_gain_smoother_process` 将基于块内帧位置的事件应用于交错 Float32 采样。渐变在事件帧开始推进，在最后一帧达到目标值。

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

第一块的增益为 0.75 和 0.625。下一块无需重发事件，增益继续变化为 0.5、0.375 和 0.25。无效请求会保留采样与当前渐变状态。`portable_dsp_c_gain_smoother_reset` 取消渐变并设置下一帧的增益。请在音频回调之外创建、重置和销毁句柄。动态客户端确认 ABI 1 后可检查四个渐变符号。 [C 声明](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

将各声道的输入和输出指针传给 `portable_dsp_c_gain_smoother_process_planar`。每个声道可以写回自身的输入，也可以写入独立缓冲区。部分重叠或跨声道别名将在更改音频和渐变状态之前被拒绝。交错和分声道调用可以共享同一句柄。例如，在交错块中开始四帧的渐变，然后用两个独立的输出缓冲区完成。分声道函数是 ABI 1 的可选符号。 [C 调用示例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="carry-a-gain-ramp-across-python-audio-blocks"></a>
### 在 Python 音频块之间延续增益渐变

独立 ctypes 示例加载 ABI 1 共享库。若支持旧发行版，可用 `supports_gain_smoother` 检查可选符号。将 `GainSmoother` 用作上下文管理器，传入可写的交错 Float32 采样和按帧排序的 `GainEvent`。 [Python 示例](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_gain_smoother.py)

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

请在 ctypes 模块所在目录中运行示例，并将 `library_path` 指向已安装的共享库。封装和原生处理器会在更改音频前验证大小与事件。请串行调用同一对象，并在实时音频回调之外使用 Python 封装。

Python 按声道处理时，先检查 `gain.supports_planar`，再调用 `gain.process_planar(inputs, outputs, events=events)`。每个声道提供连续的原生 Float32 缓冲区，各声道帧数相同。省略 `outputs` 会写回输入平面。Python 借用可写缓冲区，由 C 处理器检查重叠。交错和分声道调用可共享句柄及渐变状态。 [分声道测试](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_gain_smoother.py)

提供可写输出平面时，Python 分声道适配器可以接收只读原生 Float32 输入。适配器先检查每个输入的帧数是否在准备时设置的上限内，再复制只读输入。可写缓冲区仍直接借用。原地处理要求输入可写。复制在 Python 一侧进行。

<a id="process-a-fixed-delay-across-c-audio-blocks"></a>
### 在 C 中跨音频块处理固定延迟

为每条流创建一个延迟句柄。准备参数包括以赫兹为单位的采样率、最大块帧数、声道数和以帧为单位的延迟长度。准备时分配历史缓冲区并清零。在音频回调之外创建、重置和销毁，同一句柄上的调用应串行进行。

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

第一个块输出 [0, 0]。下一个块沿用同一历史，输出 [0, 0, 1, −1, 2, −2]。处理函数接收按声道交错排列的可写 Float32 缓冲区、帧数和采样数。采样数必须等于帧数乘以声道数。

处理调用不分配内存。参数无效时，在更改采样或延迟历史前返回 PORTABLE_DSP_C_INVALID_ARGUMENT。重置清除历史并保留设置，销毁则释放句柄。创建时内存分配失败返回 PORTABLE_DSP_C_OUT_OF_MEMORY (2)，其他异常返回 PORTABLE_DSP_C_INTERNAL_ERROR (3)。创建失败时，结果指针的值保持不变。

<a id="process-a-one-pole-low-pass-through-the-c-abi"></a>
<a id="use-separate-c-delay-input-and-output-channels"></a>

#### 从 C 使用分离的延迟输入和输出声道

C 宿主每个声道有一个 Float32 缓冲区时，可调用 `portable_dsp_c_delay_process_planar`。传入准备时的声道数以及每个声道的输入和输出缓冲区。每个缓冲区至少容纳 `frames` 个采样。一个声道的输出可以与自身输入使用同一个缓冲区。跨声道或部分重叠会返回 `PORTABLE_DSP_C_INVALID_ARGUMENT`，并保留音频和延迟历史。

```c
#include <portable_dsp/c_api.h>

int32_t delay_stereo(portable_dsp_c_delay* delay, const float* left, const float* right,
                     float* delayed_left, float* delayed_right, size_t frames) {
    const float* inputs[] = {left, right};
    float* outputs[] = {delayed_left, delayed_right};
    return portable_dsp_c_delay_process_planar(delay, inputs, outputs, frames, 2);
}
```

两帧的立体声延迟可以先处理交错输入，再使用分声道缓冲区，最后用同一个句柄切回交错处理。动态加载器可查询 `delay-planar` 或查找可选函数。对于旧版 ABI 1，宿主可使用自己的临时缓冲区调用交错处理。 [使用已安装库的 C 示例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

### 通过 C ABI 处理一阶低通滤波

创建低通滤波句柄时指定以赫兹为单位的采样率、最大块帧数、声道数和以赫兹为单位的截止频率。连续的交错 Float32 块复用同一句柄，可保留各声道的历史。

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

创建过程沿用 C 延迟的状态码与所有权规则。处理时传入帧数和采样数。重置会清除滤波历史，销毁会释放句柄。此例中左声道跨两个块的输出约为 [0.732051, 0.196152, 0.052559]。右声道输出为零。

<a id="process-a-normalized-biquad-through-the-c-abi"></a>
### 通过 C ABI 使用归一化双二阶滤波器

将归一化系数结构传给 portable_dsp_c_biquad_create，函数会复制系数并创建已准备好的句柄。连续的交错 Float32 块复用同一句柄，流结束时释放。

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

示例的两个输出块为 [0.25, 0.625] 和 [0.5, 0.09375, −0.078125, −0.0625]。输入非有限值或结果超出 Float32 有限范围时返回 PORTABLE_DSP_C_NUMERIC_ERROR (4)。块的维度无效时返回 PORTABLE_DSP_C_INVALID_ARGUMENT (1)。这两种错误都会保留音频块和滤波历史。重置可清除历史。

<a id="shape-the-low-end-with-a-shelf"></a>
### 使用低频搁架滤波器调整低音

要提升低音，以 48 kHz 采样率、1200 Hz 中心频率和 6 dB 增益设计低频搁架滤波器。其直流增益为 6 dB，1200 Hz 处为 3 dB，奈奎斯特频率处为单位增益。用相同采样率准备现有双二阶滤波器。C ABI 功能 ID 为 biquad-design-low-shelf。无效设置会保留 C 输出结构。

[设计函数声明](../../../../../sdk/portable-dsp/include/portable_dsp/biquad.hpp) · [C ABI](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_biquad.py)

`portable_dsp::design_low_shelf(48000, 1200, 6)` · `portable_dsp_c_design_low_shelf(48000, 1200, 6, &coefficients)` · `portable_dsp_biquad.design_low_shelf(library_path, sample_rate_hz=48000, center_hz=1200, gain_db=6)`

在独立 Portable DSP 目录中运行下方命令即可处理 WAV。省略输出路径并添加 `--preview` 可测量峰值和 RMS。加载支持该滤波器的库后，本地 MCP 提供 `portable_dsp_wav_low_shelf` 和 `portable_dsp_wav_preview_low_shelf`。

```sh
python examples/c-api/portable_dsp_low_shelf_wav.py SHARED_LIBRARY input.wav output.wav --center-hz 1200 --gain-db 6
```

<a id="shape-the-high-end-with-a-shelf"></a>
### 用高频搁架滤波器调整高音

用 `portable_dsp::design_high_shelf(48000, 1200, 6)` 提升高音。直流为单位增益，1200 Hz 为 +3 dB，奈奎斯特频率为 +6 dB。将返回的系数传给现有双二阶滤波器。C 可调用 `portable_dsp_c_design_high_shelf` 并核对功能 ID `biquad-design-high-shelf`。Python 提供 `portable_dsp_biquad.design_high_shelf`。本地 MCP 工具为 `portable_dsp_wav_high_shelf` 与 `portable_dsp_wav_preview_high_shelf`。

```sh
python examples/c-api/portable_dsp_high_shelf_wav.py SHARED_LIBRARY input.wav output.wav --center-hz 1200 --gain-db 6
```

<a id="isolate-a-frequency-band"></a>
### 提取一个频段

用 `portable_dsp::design_band_pass(sample_rate_hz, center_hz, quality_factor)` 试听或测量频段。中心增益为 0 dB，直流和奈奎斯特频率处的响应为零。Q 越大，通带越窄。按设计采样率准备 `Biquad`，并在各处理块之间复用。C ABI 的 `portable_dsp_c_design_band_pass` 写入现有系数记录，参数无效时保留记录。Python 用 `ValueError` 报告无效参数，用 `RuntimeError` 报告库缺少该函数。

```python
from portable_dsp_biquad import Biquad, design_band_pass

coefficients = design_band_pass(library_path, sample_rate_hz=48000, center_hz=1200, quality_factor=5)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024, channels=2,
            coefficients=coefficients) as band:
    band.process(block)
```

<a id="apply-the-band-pass-to-a-wav-or-over-local-mcp"></a>
#### 用 WAV 命令或本地 MCP 应用带通滤波

在独立的 Portable DSP 目录中运行命令。

```console
python examples/c-api/portable_dsp_band_pass_wav.py SHARED_LIBRARY voice.wav voice-band.wav --center-hz 1200 --quality-factor 5
```

用 `--describe` 查看输入和结果模式。[本地 MCP](#apply-high-pass-over-local-mcp) 的工具为 `portable_dsp_wav_band_pass`。

```json
{"source":"voice.wav","destination":"voice-band.wav","centerHz":1200,"qualityFactor":5}
```

库支持系数设计函数和 Biquad 时才会显示该工具。CLI 与 MCP 支持单声道或立体声 PCM16 和每个采样占 3 字节的 PCM24，并保留位深、采样率和帧数。PCM24 结果含 `sampleBits: 24`。

带通、陷波和峰值均衡均可导出源 WAV 中的指定区间。CLI 使用 `--start-frame` 和 `--frame-count`，Python 使用 `start_frame` 和 `frame_count`，MCP 使用 `startFrame` 和 `frameCount`。滤波器也会处理区间之前的帧，因此导出片段与完整渲染中的对应区间一致。CLI 用 `--include-clipping` 报告削波数，或用 `--reject-clipping` 在发生削波时停止导出。Python 对应 `include_clipping` 和 `reject_clipping`，MCP 对应 `includeClipping` 和 `rejectClipping`。

仅测量时，用 `--preview` 代替输出路径。`--frames-per-window` 可指定测量窗口，`--describe-preview` 显示 JSON 契约。Python 提供 `preview_band_pass_wav`、`preview_notch_wav` 和 `preview_peaking_eq_wav`。本地 MCP 提供 `portable_dsp_wav_preview_band_pass`、`portable_dsp_wav_preview_notch` 和 `portable_dsp_wav_preview_peaking_eq`。返回输入和输出的峰值及 RMS，也可报告导出时会削波的采样数。

预览时添加 `--include-input-identities`，即可获得 WAV 摘要、滤波器类型、中心频率、Q 值、适用的增益以及区间。将 `inputIdentities` 保存为 JSON 并在导出时通过 `--expected-input-identities` 指定。Python 使用 `include_input_identities` 和 `expected_input_identities`，本地 MCP 使用 `includeInputIdentities` 和 `expectedInputIdentities`。条件不一致时拒绝导出，并在发布输出前再次检查源文件有无变化。

<a id="filter-24-bit-recordings-stored-in-a-32-bit-wav"></a>
#### 处理 32 位容器中的 24 位 WAV

Python 3.12 或更高版本的带通、陷波、峰值均衡、高通和低通示例支持 32 位容器中的 24 有效位 WAVE_FORMAT_EXTENSIBLE PCM。输出为每个采样占 3 字节的 PCM24，保留声道数、采样率和帧数。结果包含 `sampleBits: 24` 和 `sourceContainerBits: 32`。每个输入样本的低八位必须为零。

<a id="discover-input-and-output-wav-formats"></a>
#### 查询 WAV 的输入和输出格式

CLI 的 `--describe` 在 `audio` 中列出输入格式，在 `outputAudio` 中列出输出格式。MCP 可通过 `tools/list` 的 `_meta["io.github.yoh-nak/portable-dsp-audio"]` 查询相同的标识符。

| 字段 | 信息 |
|---|---|
| `input.container` 和 `input.channels` | 容器和声道数。 |
| `input.encodings` | `pcm-s16le`、`pcm-s24le` 等编码。单一编码也可由 `input.encoding` 指定。 |
| `input.inputOnlyEncodings` | `pcm-s24-in-s32le` 等仅作输入的编码。 |
| `output` | 输出格式。仅检查输入的工具只报告输入格式。 |

<a id="remove-a-narrow-tone-with-a-notch-filter"></a>
### 用陷波滤波器抑制窄带信号

用 `portable_dsp::design_notch(sample_rate_hz, center_hz, quality_factor)` 抑制已知的嗡声。中心频率介于直流和奈奎斯特频率之间。Q 越大，抑制的频带越窄。使用相同采样率准备 `Biquad`。`portable_dsp_c_design_notch` 写入五个系数，无效参数返回 `PORTABLE_DSP_C_INVALID_ARGUMENT` 并保留原记录。

```python
from portable_dsp_biquad import Biquad, design_notch

coefficients = design_notch(library_path, sample_rate_hz=48000, center_hz=60, quality_factor=5)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024, channels=2,
            coefficients=coefficients) as notch:
    notch.process(block)
```

测试在不同声道输入 60 和 120 Hz，比较最后 0.1 秒并检查不同块大小的结果。

<a id="apply-the-notch-to-a-wav-or-over-local-mcp"></a>
#### 用 WAV 命令或本地 MCP 应用陷波

下例抑制 60 Hz 嗡声。PCM16 和每个采样占 3 字节的 PCM24 会保留位深、采样率、声道数和帧数。

```console
python examples/c-api/portable_dsp_notch_wav.py SHARED_LIBRARY voice.wav voice-notch.wav --center-hz 60 --quality-factor 5
```

用 `--describe` 查看模式，或通过[本地 MCP](#apply-high-pass-over-local-mcp) 向 `portable_dsp_wav_notch` 传入同样的参数。

```json
{"source":"voice.wav","destination":"voice-notch.wav","centerHz":60,"qualityFactor":5}
```

<a id="boost-or-cut-one-frequency-band"></a>
### 提升或衰减一个频段

用 `portable_dsp::design_peaking_eq(sample_rate_hz, center_hz, quality_factor, gain_db)` 设计峰值均衡。中心频率大于零且低于奈奎斯特频率。Q 越大，频带越窄。正增益提升，负增益衰减，0 dB 直通。在音频回调之外使用相同采样率设计并准备滤波器。

```cpp
const auto coefficients = portable_dsp::design_peaking_eq(48000, 1200, 1, 6);
portable_dsp::Biquad filter;
if (!coefficients || !filter.prepare({48000, 1024, 1}, *coefficients)) return 1;
```

将 `portable_dsp_c_design_peaking_eq` 的系数传给 `portable_dsp_c_biquad_create`。无效设置会保留系数记录。

```python
from portable_dsp_biquad import Biquad, design_peaking_eq

coefficients = design_peaking_eq(library_path, sample_rate_hz=48000, center_hz=1200,
                                 quality_factor=1, gain_db=6)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024, channels=1,
            coefficients=coefficients) as eq:
    eq.process(block)
```

测试中 1,200 Hz 的振幅约为原来的 1.995 倍，并比较了两种块大小的 Float32 字节。

<a id="apply-a-bell-eq-to-a-pcm16-wav"></a>
<a id="apply-a-bell-eq-to-a-pcm16-or-pcm24-wav"></a>
### 为 PCM16 或 PCM24 WAV 应用峰值均衡

使用输入文件的采样率设计系数，保留位深和时长。下例将 1,200 Hz 附近衰减 6 dB。

```console
python examples/c-api/portable_dsp_peaking_eq_wav.py SHARED_LIBRARY voice.wav voice-eq.wav --center-hz 1200 --quality-factor 2 --gain-db -6
```

用 `--describe` 查看模式。通过[本地 MCP](#apply-high-pass-over-local-mcp) 调用 `portable_dsp_wav_peaking_eq`，文件名需位于配置的音频目录内。中心频率无效时不创建输出，已有文件会保留。

```json
{"source":"voice.wav","destination":"voice-eq.wav","centerHz":1200,"qualityFactor":2,"gainDb":-6}
```

<a name="c-abi-fir"></a>
<a id="apply-a-fixed-impulse-response-through-the-c-abi"></a>
### 通过 C ABI 应用固定脉冲响应

使用声道数、最大块长度和按延迟升序排列的有限系数创建 FIR 句柄。句柄复制系数。调用方提供交错 Float32 采样，包括末尾静音。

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

尺寸无效时返回 INVALID_ARGUMENT。输入为非有限值或结果超出 Float32 有限范围时返回 NUMERIC_ERROR。两种失败都保留缓冲区和滤波历史。使用重置从零历史重新处理。FIR 符号是 ABI 版本 1 的新增功能。

<a id="filter-separate-channels-through-the-c-abi"></a>

#### 通过 C ABI 处理分离的滤波声道

使用 `portable_dsp_c_low_pass_process_planar`、`portable_dsp_c_biquad_process_planar` 或 `portable_dsp_c_fir_process_planar` 时，为配置过的每个声道传入一个输入和一个输出缓冲区。每个缓冲区至少容纳 `frames` 个 Float32 采样。同一声道可以原地写入自己的输入；其他输出重叠会被拒绝。切换布局时，三个滤波器均保留各声道的独立历史。

```c
#include <portable_dsp/c_api.h>

int32_t filter_stereo(portable_dsp_c_fir* filter, const float* left, const float* right,
                      float* output_left, float* output_right, size_t frames) {
    const float* inputs[] = {left, right};
    float* outputs[] = {output_left, output_right};
    return portable_dsp_c_fir_process_planar(filter, inputs, outputs, frames, 2);
}
```

动态加载器可查询 `low-pass-planar`、`biquad-planar` 或 `fir-planar`。一阶低通滤波器需要有限采样。双二阶与 FIR 在输入非有限或结果超出范围时返回 `PORTABLE_DSP_C_NUMERIC_ERROR`，并保留输出与历史。C 示例检查切换布局前后两声道的脉冲响应。 [使用已安装库的 C 示例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="c-abi-compressor"></a>

<a id="compress-a-stereo-block-through-the-c-abi"></a>
### 通过 C ABI 压缩立体声音频块

用采样率、最大块长度、声道数和固定设置创建不透明的压缩器句柄。库会复制设置。Float32 每帧的左右声道使用相同增益。检测器跟随音频输入，其包络会保留到下一次调用。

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

示例输出 2 和 −1。请传入帧数及交错后的精确采样数。尺寸无效时返回 INVALID_ARGUMENT，输入不是有限值或输出超出有限 Float32 范围时返回 NUMERIC_ERROR。两类错误都会保留缓冲区和包络。reset 清除包络。对同一句柄的调用应串行进行，使用完毕后销毁。

压缩器函数扩展 ABI 版本 1。动态加载较早版本的库时，请检查四个符号是否存在。 [设置与示意图](#stereo-compression) · [使用已安装库的 C 示例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="compress-separate-stereo-channels-through-the-c-abi"></a>

#### 通过 C ABI 压缩分声道立体声缓冲区

调用 `portable_dsp_c_compressor_process_planar`，为准备时的每个声道提供一个输入和一个输出缓冲区。每个缓冲区至少容纳 `frames` 个 Float32 样本。一个声道的输出可与自身输入完全重合。跨声道或部分重叠会返回 `PORTABLE_DSP_C_INVALID_ARGUMENT`。输入非有限或输出超出 Float32 有限范围时返回 `PORTABLE_DSP_C_NUMERIC_ERROR`。两种故障都会保留输出和包络。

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

在分声道和交错样本之间切换时会保留检测器与释放状态。阈值为 0 dBFS、比率为 2:1 且立即起音时，左右一帧 `4, −2` 会变为 `2, −1`。动态加载器可查询 `compressor-planar` 或查找可选符号。 [使用已安装库的 C 示例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="c-abi-compressor-sidechain"></a>

<a id="use-a-separate-detector-through-the-c-abi"></a>
#### 通过 C ABI 使用独立检测信号

按主信号的声道数准备压缩器并复用该句柄。交错调用传入主信号和检测信号各自准确的 Float32 采样数。平面调用传入每个声道的指针。单声道或立体声检测信号与主信号共用帧时钟，检测缓冲区与主信号的写入区分离。

```c
int32_t portable_dsp_c_compressor_process_sidechain(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count,
    const float* detector, size_t detector_channels, size_t detector_sample_count);
int32_t portable_dsp_c_compressor_process_sidechain_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels);
```

动态加载时可查询 `compressor-sidechain` 或 `compressor-sidechain-planar`，再解析对应符号。两个调用均扩展 ABI 1。切换缓冲区布局时，可复用句柄并保留包络。无效的采样数或路由返回 `PORTABLE_DSP_C_INVALID_ARGUMENT`，无效的采样或运算结果返回 `PORTABLE_DSP_C_NUMERIC_ERROR`。两类失败均保留输出和包络。

阈值为 0 dBFS、压缩比为 2:1 时，单声道检测采样 −4 得到 0.5 的增益，立体声帧 (0.5, −0.25) 因此变成 (0.25, −0.125)。 [C](../../../../../sdk/portable-dsp/examples/c-api/main.c) · [API](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

如需在指定样本位置调整阈值和压缩比，可通过 `portable_dsp_c_compressor_create_with_curve` 创建句柄并预留事件容量。将排序后的 `portable_dsp_c_compressor_curve_event` 传给 `portable_dsp_c_compressor_process_sidechain_curve_planar`。偏移量以当前块为基准，最后成功应用的设置会延续到下一次调用。事件内存在创建句柄时分配。动态加载时可查询 `compressor-sidechain-curve-planar` 并解析两个函数。 [C 示例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="c-abi-sample-peak-limiter"></a>

<a id="limit-sample-peaks-through-the-c-abi"></a>
### 通过 C ABI 限制采样峰值

用 dBFS 上限和释放帧数创建句柄。连续处理时保留同一个句柄，让增益在块间继续恢复。这四个函数扩展 ABI 版本 1。动态加载旧库时可检查这些符号。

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

示例输出 0.5 和 −1。传入帧数以及交错 Float32 样本的总数。布局或长度错误返回 `PORTABLE_DSP_C_INVALID_ARGUMENT`，非有限输入返回 `PORTABLE_DSP_C_NUMERIC_ERROR`。两种错误都保留样本和增益。`reset` 将增益重置为 1。同一句柄的调用应串行执行。 [使用已安装库的 C 示例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="query-the-lookahead-budget-from-c"></a>

#### 从 C 查询前瞻帧数上限

C 应用可用 `portable_dsp_c_sample_peak_limiter_max_lookahead_frames` 查询给定音频流和历史内存预算允许的最大前瞻帧数。查询无需创建限幅器。返回 `PORTABLE_DSP_C_OK` 且结果为零表示该音频流或预算无法支持正前瞻。输出指针为空则返回 `PORTABLE_DSP_C_INVALID_ARGUMENT`。

```c
size_t maximum = 0;
int32_t status = portable_dsp_c_sample_peak_limiter_max_lookahead_frames(
    48000, 64, 2, 1024, &maximum);
```

动态加载的宿主可先检查 `sample-peak-limiter-lookahead-budget` 能力，再解析符号。该查询是 ABI 1 的新增接口。

<a name="c-abi-limiter-lookahead"></a>

<a id="use-a-c-lookahead-limiter"></a>
#### 通过 C 使用前瞻限制器

调用 `portable_dsp_c_sample_peak_limiter_create_lookahead` 创建限制器并指定字节预算。用 `portable_dsp_c_sample_peak_limiter_latency_frames` 查询起始延迟。最后一个输入块结束后，以正帧容量和恰好 `capacity_frames * channels` 个样本调用 `portable_dsp_c_sample_peak_limiter_drain`，直到 `written` 为零。只有实际写入的帧会改变。开始排出后，处理新音频流前须重置句柄。动态加载方可检查新增的三个符号。ABI 仍为版本 1。 [使用已安装库的 C 示例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="drain-a-c-lookahead-limiter-into-separate-channels"></a>

##### 从 C 将前瞻限幅器尾音读入独立声道

独立的 Float32 声道输入与输出使用 `portable_dsp_c_sample_peak_limiter_process_planar`。最后一块输入之后调用 `portable_dsp_c_sample_peak_limiter_drain_planar`。各输出缓冲区须容纳 `capacity_frames` 个采样，且彼此不重叠。可先用交错布局读取一部分尾音，再用分声道布局读取余下部分。

```c
#include <portable_dsp/c_api.h>

int32_t read_stereo_tail(portable_dsp_c_sample_peak_limiter* limiter,
                         float* left, float* right, size_t capacity, size_t* written) {
    float* outputs[] = {left, right};
    return portable_dsp_c_sample_peak_limiter_drain_planar(limiter, outputs, capacity, 2, written);
}
```

每个输出缓冲区只修改开头的 `written` 个采样。使用正数容量持续调用，直到 `written` 为零。读取了至少一帧尾音后，需要重置句柄才能再次提供输入。通过 `sample-peak-limiter-planar` 查询分声道处理能力，通过 `sample-peak-limiter-lookahead-planar` 查询分声道尾音读取能力。C++ 使用 `SamplePeakLimiter::drain_planar` 读取尾音。 [使用已安装库的 C 示例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="c-abi-sine-voice"></a>

<a id="render-an-instrument-voice-from-c"></a>
#### 在 C 中渲染单音音源

调用 `portable_dsp_c_sine_voice_create` 时指定采样率、最大块帧数、声道数、起音、释放及事件容量。时间使用整数帧，创建时可预留 0 至 65,536 个事件。向 `portable_dsp_c_sine_voice_render` 传入按帧排序的事件与恰好 `frames * channels` 个可写 Float32 样本。无效事件会保留整个输出块。

用 `portable_dsp_c_sine_voice_reset` 停止当前音符，用 `portable_dsp_c_sine_voice_destroy` 释放句柄。动态加载程序可通过 ABI 1 库的四个新增符号检查支持情况。 [使用已安装 C 库的示例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="call-the-installed-c-library-from-python"></a>
### 从 Python 调用已安装的 C 库

Python 示例使用标准库的 ctypes 从指定路径加载库，并在处理之前检查 ABI 版本。Linux 或 macOS 使用安装目录 lib 中的共享库，Windows 使用 bin 中的 DLL。

```sh
python examples/c-api/portable_dsp_gain.py ./c-abi-install/lib/libportable_dsp_c.so
```

```text
[0.25, -0.25, 0.5, -0.125]
```

要在程序中复用示例，请将 examples/c-api 加入模块搜索路径并导入 FixedGain。调用期间应独占访问调用方的缓冲区。

```python
from array import array
from portable_dsp_gain import FixedGain

gain = FixedGain("./c-abi-install/lib/libportable_dsp_c.so")
samples = array("f", [0.5, -0.5, 1.0, -0.25])
gain.apply(samples, 0.5)
```

FixedGain.apply 原地修改可写、连续且已对齐的原生 Float32 缓冲区，并返回 None。采样数由缓冲区确定。布局不符会引发 TypeError，C 函数拒绝增益时会引发 ValueError，ABI 版本不匹配则在加载库时引发 RuntimeError。

<a id="keep-delay-state-across-python-blocks"></a>
#### 在 Python 音频块之间保留延迟状态

连续的块属于同一流时，使用 FixedDelay。它调用已安装的 C 延迟接口，并使用与 FixedGain 相同的可写原生 Float32 缓冲区布局。退出 Python 代码块时，上下文管理器会释放延迟句柄，即使发生异常也是如此。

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

FixedDelay.process 原地更新音频块并返回 None。帧数由采样数和配置的声道数计算。帧不完整或块过长时引发 ValueError，并保留采样和延迟历史。使用 reset 清除历史，使用 close 释放未通过上下文管理器创建的句柄。

<a id="filter-consecutive-float32-blocks-from-python"></a>
<a id="use-separate-delay-channels-from-python"></a>

##### 从 Python 处理分声道延迟

用 `delay.supports_planar` 检查当前加载的库。`delay.process_planar(inputs, outputs=None)` 为每个声道接收一个连续的原生 Float32 缓冲区，所有缓冲区的帧数一致。省略 `outputs` 时原地更新输入。方法返回 `None`，与 `process` 共享历史，并在缓冲区路由无效时抛出 `ValueError`。较早的 ABI 1 库可通过 `process` 执行交错处理。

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

#### 在 Python 中对连续 Float32 块进行滤波

OnePoleLowPass 示例加载已安装的共享库，并准备与 C 示例相同的滤波器。截止频率以赫兹为单位。每条流使用一个上下文管理器，以便在连续块之间保留历史，并在结束时释放句柄。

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

滤波器与 FixedDelay 使用相同的可写交错 Float32 缓冲区规则，以及 process、reset 和 close 方法。截止频率或块大小无效时引发 ValueError。

<a id="process-normalized-biquad-coefficients-from-python"></a>
#### 从 Python 使用归一化双二阶系数

Biquad 示例按 b0、b1、b2、a1、a2 的顺序接收五个归一化系数。它使用已安装的 C 双二阶滤波器，流所有权规则与延迟和低通示例相同。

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

块中存在非有限采样或结果超出 Float32 有限范围时，引发 ArithmeticError。块大小无效时引发 ValueError。两种情况都保留传入的音频与滤波历史。

<a name="python-fir"></a>

<a id="filter-separate-channels-from-python"></a>

#### 从 Python 滤波独立声道缓冲区

独立示例中的 `OnePoleLowPass`、`Biquad` 和 `Fir` 提供 `supports_planar` 与 `process_planar(inputs, outputs=None)`。每个声道传入连续、帧数相等的原生 Float32 缓冲区。省略 `outputs` 时原地更新输入。与 `process` 来回切换时，各声道保留自身历史。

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

较早的 ABI 1 库若 `supports_planar` 为假，则可用 `process` 处理交错音频。双二阶及 FIR 遇到路由无效时抛出 `ValueError`，遇到数值错误时抛出 `ArithmeticError`。低通滤波器需要有限输入。 [当前与旧版库的测试](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_planar_filters.py)

<a name="python-compressor"></a>

<a id="compress-a-stereo-buffer-from-python"></a>
#### 从 Python 压缩立体声缓冲区

独立 Compressor 上下文管理器使用已安装的 C ABI。它原地处理可写的本机交错 Float32 缓冲区，并在上下文结束时释放句柄。块处理失败会保留缓冲区和检测包络。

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

第一对输出为 (2, −1)，第二对约为 (0.3535534, −1.4142135)。设置或块尺寸无效时抛出 ValueError。缓冲区不可写或布局不兼容时抛出 TypeError。数值错误抛出 ArithmeticError。较早的版本 1 库若缺少符号，加载器会报告压缩器 API 不可用。

[Python 客户端](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_compressor.py) · [C API 与设置](#c-abi-compressor)

<a id="compress-separate-channels-from-python"></a>

##### 从 Python 压缩分离的声道缓冲区

用 `compressor.supports_planar` 查询加载的库是否支持分声道处理。`compressor.process_planar(inputs, outputs=None)` 为每个声道接收一个连续的原生 Float32 缓冲区。各声道帧数相同。省略 `outputs` 时原地更新输入。切换到 `process` 后仍沿用同一检测器和释放包络。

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

无效的缓冲区路由抛出 `ValueError`，非有限输入或超出 Float32 有限范围的结果抛出 `ArithmeticError`。两种错误均保留输出与包络。带压缩器的较早 ABI 1 库仍可通过 `process` 处理交错音频。

<a id="python-compressor-sidechain"></a>

<a id="duck-audio-with-a-separate-detector-from-python"></a>
##### 在 Python 中用独立检测信号降低音量

用 `supports_sidechain` 检查 `process_sidechain(samples, detector, detector_channels=1)`，用 `supports_sidechain_planar` 检查 `process_sidechain_planar(inputs, detector, outputs=None)`。单声道或立体声检测信号与主信号的帧数必须一致。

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

所有缓冲区须为连续的本机 Float32。可写检测缓冲区会被直接借用，采样保持不变。只读检测缓冲区在调用期间复制。主信号输出必须可写，并与借用的检测内存分离。两种布局在同一句柄上共享包络。旧版库可通过可用性属性选择普通压缩。

```sh
python examples/c-api/portable_dsp_compressor.py SHARED_LIBRARY --sidechain
```

创建 `Compressor` 时通过 `max_events` 预留事件空间。将 `CompressorCurveEvent(frame_offset, threshold_db, ratio)` 传给 `process_sidechain_planar(..., events=...)`。偏移量以当前处理块的起点为基准。`supports_sidechain_curve` 表示当前句柄已准备好接受事件。省略 `max_events` 时，可以继续调用旧版库的分声道侧链接口。

```sh
python examples/c-api/portable_dsp_compressor.py SHARED_LIBRARY --curve
```

<a name="python-sample-peak-limiter"></a>

<a id="limit-sample-peaks-from-standalone-python"></a>
#### 从独立 Python 程序限制采样峰值

加载已安装的 Portable DSP C 库，传入可写的交错 Float32 样本。各块使用同一实例可保留释放状态，退出上下文时关闭句柄。

```python
from array import array
from portable_dsp_sample_peak_limiter import SamplePeakLimiter

with SamplePeakLimiter("./c-abi-install/lib/libportable_dsp_c.so",
                       sample_rate_hz=48000, max_block_frames=2, channels=2, release_frames=2) as limiter:
    stereo = array("f", [2, -4, 0.25, -0.5])
    limiter.process(stereo)
    print(list(stereo))
```

第一对立体声样本变为 (0.5, −1)，第二对约为 (0.136276, −0.272551)。设置或布局错误引发 `ValueError`，缓冲区不兼容引发 `TypeError`，非有限输入引发 `ArithmeticError` 并保留缓冲区和增益。旧 ABI 1 库缺少限制器符号时，加载会引发 `RuntimeError`。 [Python 示例](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sample_peak_limiter.py) · [SamplePeakLimiter](#sample-peak-limiter)

<a name="python-limiter-lookahead"></a>

<a id="use-lookahead-from-standalone-python"></a>
#### 通过独立 Python 使用前瞻

在 C 示例目录中运行 `python portable_dsp_sample_peak_limiter.py SHARED_LIBRARY --lookahead`。创建 `LookaheadSamplePeakLimiter` 时指定正值 `lookahead_frames` 和字节预算 `max_history_bytes`。通过 `latency_frames` 查询延迟，通过 `process(samples)` 处理输入，最后用可写的交错 Float32 缓冲区调用 `drain(samples)`。返回值是写入的帧数。排出音频后，继续输入前需要重置。示例报告两帧延迟和两帧尾部。保留零前瞻符号的旧 ABI 1 库仍可使用 `SamplePeakLimiter`。 [独立 Python 源码](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sample_peak_limiter.py)

<a id="process-and-drain-separate-limiter-channels-from-python"></a>

##### 从 Python 分声道处理限幅并读出尾音

两个 Python 限幅器类均提供 `supports_planar` 和 `process_planar(inputs, outputs=None)`。为各声道传入连续、帧数相同的原生 Float32 缓冲区。省略 `outputs` 时原地更新输入。在分声道和交错处理之间切换时保留延迟和释放状态。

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

使用 `LookaheadSamplePeakLimiter` 时，先检查 `supports_planar_drain`，再调用 `drain_planar(outputs)`。返回值是写入帧数，各声道仅修改相应数量的采样。输出缓冲区须彼此不重叠；持续调用直到返回零。`drain` 与 `drain_planar` 共用同一尾音队列。读出任意帧后，重新输入前先重置。旧 ABI 1 库仍可用 `process`，支持前瞻的版本还可用 `drain`。

<a id="run-a-standalone-stereo-filter-and-limiter-chain"></a>

##### 在独立 Python 中运行立体声滤波与限幅链

示例对 48 kHz 立体声音频应用 12 kHz 一阶低通和两帧前瞻限幅器。两个处理阶段借用同一组左右声道缓冲区视图。输入结束后收集限幅器的待输出数据，再从开头移除启动延迟。即使输入短于前瞻，输出帧数也与输入一致。

```sh
python examples/c-api/portable_dsp_planar_chain.py SHARED_LIBRARY --block-frames 3
```

命令输出每声道七帧及 1.0 的线性峰值。使用经验证的库时，1、2、3、5 和 8 帧的分块产生相同的 Float32 输出。测试将两个声道与相同设置的单块交错处理结果进行比较。 [独立 Python 示例](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_planar_chain.py) · [测试](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_planar_chain.py)

<a name="query-the-limiters-memory-budget-from-python"></a>

##### 从 Python 查询限幅器的前瞻内存预算

在为 `LookaheadSamplePeakLimiter` 选择前瞻帧数之前，可调用 `max_lookahead_frames`。正数是本机允许的最大帧数。零表示流配置或预算不支持正前瞻。`None` 表示已加载的 ABI 1 库未提供此查询，应用仍可使用已有前瞻设置。负整数和超出本机 `size_t` 范围的整数会引发 `ValueError`。

```python
from portable_dsp_sample_peak_limiter import max_lookahead_frames

maximum = max_lookahead_frames(
    "./c-abi-install/lib/libportable_dsp_c.so",
    sample_rate_hz=48000, max_block_frames=64, channels=2, max_history_bytes=256,
)
```

<a name="run-the-planar-chain-on-a-wav-file"></a>

##### 用分声道处理链处理 WAV

```bash
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --ceiling-db -12 --lookahead-frames 6 --max-history-bytes 256 --block-frames 1024
```

可分别或同时使用 `--low-shelf HZ DB` 和 `--high-shelf HZ DB`。处理顺序为低通 → 低架滤波 → 高架滤波 → 限幅。中心频率须大于零且低于输入 WAV 的奈奎斯特频率。Python 的 `low_shelf` 和 `high_shelf` 接收含 `centerHz` 和 `gainDb` 的字典。加载的库提供相应的平面处理功能时，MCP 接收同样的 `lowShelf` 和 `highShelf` 对象。输出报告会记录请求的滤波设置。

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9
```

添加 `--preview` 并省略输出路径，即可在写入之前测量结果。预览与写入采用相同的前瞻补偿、舍入和 PCM 上限，返回各声道的 `outputPeakLinear`、输出帧数及处理设置。Python 提供 `preview_planar_chain_wav(library_path, source, **settings)`。只读 MCP 工具 `portable_dsp_wav_preview_planar_chain` 接收相同的设置并直接返回报告。可用 `--describe-preview` 查看架构。

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav --preview --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9
```

要在导出时核对预览，请在预览中添加 `--include-input-identities`，再把保存的 JSON 传给导出命令的 `--expected-input-identities`。核对范围包括 WAV 字节、架式滤波设置、峰值上限、前瞻和历史缓冲预算。块长可以更改。Python 使用 `include_input_identities=True` 和 `expected_input_identities`。使用 MCP 时，设置 `includeInputIdentities: true`，将返回的 `inputIdentities` 作为导出工具的 `expectedInputIdentities` 参数。

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav --preview --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9 --include-input-identities > preview.json
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9 --expected-input-identities preview.json
```

此独立示例读取单声道或立体声 PCM16 和紧凑的 PCM24。低通截止频率为采样率的四分之一。可以用 `--ceiling-db` 或 Python 关键字参数 `ceiling_db` 将采样峰值上限设为 −120 至 0 dBFS，默认值为 −6 dBFS。写入时将上限向下取整到 PCM 整数幅度，确保实际写入的样本不越过指定上限。可在 CLI 指定 `--lookahead-frames` 和 `--max-history-bytes`，在 Python 指定 `lookahead_frames` 和 `max_history_bytes`，或在 MCP 指定 `lookaheadFrames` 和 `maxHistoryBytes`。默认值为两帧和 1,024 字节。延迟补偿保留原采样率、声道数和帧数。前瞻帧数不同于默认值时，报告返回 `latencyFrames`。支持本机预算查询的库会在 CLI 和 Python 错误中给出最大值，MCP 适配器返回 `invalid_input`。旧库仍会在创建限幅器时检查预算。Python 3.12 及以上版本也可读取填充位为零的可扩展 24-in-32 PCM，并输出紧凑的 PCM24。命令打印 JSON 报告，输出路径必须尚不存在。

JSON 报告按 WAV 存储声道的顺序给出 `outputPeakLinear`。每个值是舍入和限幅后实际写入的 PCM 样本绝对值最大值除以满量程。空文件的各声道均报告 0。

Python WAV 写入器在目标目录创建暂存文件，并在添加 RIFF 对齐字节前核对精确的 PCM 字节数。检查通过后才发布 WAV。若另一进程已创建目标文件，写入器会保留该文件。

运行 `python examples/c-api/portable_dsp_planar_chain_wav.py --describe` 可在加载库之前查看请求和结果的 schema。当库支持分声道低通、分声道前瞻限幅和尾部排空时，[本地 WAV MCP 适配器](#run-the-wav-delay-as-a-local-mcp-tool)会列出此工具。请求使用配置的音频目录中的 WAV 文件名，返回新文件名及 `audioResult.outputPeakLinear`。

```json
{"name":"portable_dsp_wav_planar_chain","arguments":{"source":"input.wav","destination":"filtered.wav","ceilingDb":-12}}
```

要比较处理前后的 WAV，可让示例客户端连接第二个本地 MCP 服务执行检查。客户端分窗口测量写出的音频，并将各声道最大值与处理报告核对。`comparison` 包含每个窗口处理前后的峰值和 RMS，`inspectionPeakLinear` 列出独立测得的输出峰值。峰值不一致时，客户端会报告错误。

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio input.wav inspected.wav --planar-chain-ceiling-db -12 --lookahead-frames 6 --max-history-bytes 256 --frames-per-window 1024
```

客户端读取检查服务公布的窗口数量上限，并对更长的 WAV 依次请求多个范围。汇总后的 `comparison.windows` 保留所请求的窗口大小与相对于文件开头的帧位置，最后一个不足整窗的区间也保持实际长度。

添加 `--summary-only` 可在 `comparisonSummary` 中获取处理前后整个文件的峰值、RMS 及其差值。检查服务若公布了范围摘要工具，客户端会调用它。旧版检查服务通过一个窗口得到相同的统计值。空文件的各声道均返回零。

将 `--lookahead-frames` 和 `--max-history-bytes` 与 `--planar-chain-ceiling-db` 一起传入，即可比较指定前瞻写出的 WAV。分窗口和 `--summary-only` 模式均适用。前瞻不同于默认值时，`audioResult.latencyFrames` 表示已补偿的起始帧数。

指定任一选项时，比较客户端会在请求写入文件前查询 WAV 的预算上限。若所选预读帧数超出上限，CLI 会显示最大值。若库无法查询上限，渲染器会检查能否初始化限幅器。

平面比较在渲染和检测前后核对源 WAV 的文件标识、大小与时间戳。若发现变化，客户端会结束且不返回比较测量结果。若在渲染后发现变化，输出 WAV 此时已写入磁盘。

<a name="check-the-wavs-lookahead-budget-before-rendering"></a>

##### 在导出 WAV 前查询预读上限

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav --inspect-budget --max-history-bytes 256 --block-frames 1024
```

请使用计划用于导出的块大小和历史内存预算。命令分块校验输入 WAV，并以 JSON 返回音频格式、帧数和预读帧数上限 `maxLookaheadFrames`。`0` 表示预算无法容纳任何预读帧，`null` 表示加载的库不提供原生上限查询。命令无需输出路径，也不会创建文件。Python 调用方可使用示例模块中的 `inspect_planar_chain_wav_budget(library_path, source, *, block_frames=4096, max_history_bytes=1024) -> dict`。 预检分块读取原始 PCM，确认数据达到声明的帧数，并检查 32 位容器内的 24 位 PCM 填充位是否为零。

如需通过本地 MCP 执行同一预检，请将服务器音频目录中的 WAV 文件名传给 `portable_dsp_inspect_planar_wav_budget`。结构化响应与 CLI 的 JSON 字段一致。工具目录在平面渲染工具旁将其标记为只读。

```json
{"name":"portable_dsp_inspect_planar_wav_budget","arguments":{"source":"input.wav","maxHistoryBytes":256,"blockFrames":1024}}
```

<a name="python-sine-voice"></a>

<a id="render-the-instrument-from-standalone-python"></a>
#### 在独立 Python 中渲染单音音源

在 C 示例目录运行 `python portable_dsp_sine_voice.py SHARED_LIBRARY`。`SineVoice` 接收可写的交错 Float32 缓冲区和 `SineEvent` 序列。`note-on` 包含块内帧位置、无符号音符 ID、频率（Hz）及增益。`note-off` 使用相同 ID，频率与增益为零。上下文管理器释放原生句柄。

示例设置双声道、四帧起音与释放，并输出左声道的八个样本。较早的 ABI 1 库缺少音源符号时，会在创建时报告。 [独立 Python 源码](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice.py)

传入 `SineEvent(frame, "note-choke", note_id)` 可在指定帧立即停止发声，包括仍处于释放阶段的音符。声部池可以让同一帧的后续事件复用空出的声部。旧版库在渲染此事件时抛出 `ValueError`，并保留原采样及音源状态。

向单音或音色池传入 `SineEvent(frame, "note-gain", note_id, linear_gain=.25)`，可在指定帧将该持续发声音符的振幅改为 0.25。较早的库会引发 `ValueError` 并保留缓冲区中的采样。

传入 `SineEvent(frame, "note-frequency", note_id, frequency_hz=6000)` 可改变对应持续音符的频率，同时保持相位和振幅包络。较早的库会引发 `ValueError` 并保留输出。

<a name="c-abi-sine-voice-pool"></a>

<a id="use-the-voice-pool-from-c"></a>
#### 从 C 调用多声部音源

可选 C ABI 1 库新增 `portable_dsp_c_sine_voice_pool_create`、`render`、`reset` 和 `destroy`。传入 `portable_dsp_c_sine_voice_pool_settings` 与单声部共用的 `portable_dsp_c_sine_event`。内存预算也包含 C 事件转换缓冲区。处理被拒绝时保留交错输出和音符状态。C 示例验证两个音符同时发声，并在其中一个释放后接收第三个音符。 [C 声明](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

将 `portable_dsp_c_sine_event.kind` 设为 `PORTABLE_DSP_C_SINE_NOTE_CHOKE`，可在指定帧立即停止 ID 匹配的音符。频率和增益设为零。C 示例也验证了在同一帧重用空出的声部。旧版 ABI 1 库对此事件返回 `PORTABLE_DSP_C_INVALID_ARGUMENT`，并保留原输出。

使用 `PORTABLE_DSP_C_SINE_NOTE_GAIN` 时，将频率设为零，并将 `linear_gain` 设为 0 至 1，即可在指定帧改变持续发声的音符振幅。安装后的 C 示例验证第 1 帧为 0.250，释放阶段的第 5 帧为 0.125。较早的 ABI 1 库会拒绝该事件并保留输出。

使用 `PORTABLE_DSP_C_SINE_NOTE_FREQUENCY` 时，将频率设为大于零且低于奈奎斯特频率，并将增益设为零。安装后的 C 示例在帧 1 改变频率，并验证帧 2 为 0.5303301。较早的 ABI 1 库会拒绝该事件并保留音频缓冲区。

<a id="render-directly-into-separate-c-audio-channels"></a>
#### 从 C 直接渲染到分离的声道缓冲区

宿主可直接渲染到独立的左右 Float32 缓冲区。为预先配置的每个声道提供至少容纳 `frames` 个采样的可写缓冲区。声道缓冲区、指针表和事件分别存放。在交错输出与分声道输出之间切换时，预先准备的音源会保留跨块音符状态。

单声部使用 `portable_dsp_c_sine_voice_render_planar`，多声部使用下方函数。动态加载时可在 C 能力列表中检查 `sine-voice-planar` 或 `sine-voice-pool-planar`。较早的 ABI 1 库可使用宿主的临时缓冲区接收交错输出。

```c
#include <portable_dsp/c_api.h>

int32_t render_pool_stereo(portable_dsp_c_sine_voice_pool* pool,
                          float* left, float* right, size_t frames,
                          const portable_dsp_c_sine_event* events, size_t event_count) {
    float* outputs[] = {left, right};
    return portable_dsp_c_sine_voice_pool_render_planar(pool, outputs, frames, 2, events, event_count);
}
```

C 示例验证两音持续发声时的布局切换，并检查重叠缓冲区或未知事件被拒绝后输出与音符状态仍保持原样。 [C 验证示例](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="python-sine-voice-pool"></a>

<a id="use-multiple-voices-from-standalone-python"></a>
#### 在独立 Python 程序中同时发出多个音符

`SineVoicePool` 接受可写的交错 Float32 缓冲区，以及与 `SineVoice` 共用的 `SineEvent`。渲染前设置 `max_voices`、`max_events` 和 `max_storage_bytes`。仅支持单声部的旧 ABI 1 库会提示多声部 API 不可用。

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
#### 将 JSON 发音列表渲染为 PCM16 WAV

事件位置用从零开始的整数采样帧。`programVersion` 标识示例输入协议。指定采样率、声道、总帧数、起音、释放及按帧排序的事件。发音事件包含标识、频率与线性增益，释放事件使用相同标识。总帧数需留出希望保留的释放时长。

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py --describe
python examples/c-api/portable_dsp_sine_voice_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  examples/c-api/sine_voice_program.json voice.wav
```

示例在 48 kHz 下生成 48,000 帧立体声并处理四个事件。测试过的两个分块宽度生成相同 WAV。命令返回音频参数及事件数量，成功后才发布文件。 [发音列表示例](../../../../../sdk/portable-dsp/examples/c-api/sine_voice_program.json)

向 `--describe` 传入安装好的共享库路径，可查询 JSON 程序是否支持 `{"frame": 3, "kind": "note-choke", "noteId": 7}`。命令从 C ABI 读取音源类别和事件 ID，无需渲染音频。对于没有能力列表的早期 ABI 1 库，则运行简短的独立音频验证。渲染时使用同一共享库。`--describe-voice-pool LIBRARY` 检测声部池，`--describe-delay-send LIBRARY` 检测延迟发送所使用的单声部。省略共享库时，描述器列出通用的 note-on 和 note-off 事件。

如果库支持逐音符增益，描述符也会列出 `{"frame": 1, "kind": "note-gain", "noteId": 7, "linearGain": 0.25}`。将事件插入音符开启与关闭之间即可调整持续音。示例的 PCM16 帧 1 为 8192，释放阶段的帧 5 为 4096。

支持逐音符调音的库会列出 `{"frame": 1, "kind": "note-frequency", "noteId": 7, "frequencyHz": 6000}`。频率使用低于奈奎斯特频率的绝对赫兹值。示例在不中断相位的情况下从 12000 Hz 切换，第 2 帧 PCM16 值为 17378。

单音、延迟发送和复音默认都输出 PCM16。在 CLI 指定 `--sample-bits 24`，或在 MCP 请求中指定 `"sampleBits": 24`，即可写出紧凑 PCM24。该选项用于输出文件，保留音符程序和帧数。PCM24 结果包含 `sampleBits: 24`。在 48 kHz 采样率下，频率为 12 kHz、线性增益为 2⁻¹⁸ 的音符，其 PCM24 峰值为 32。所得 WAV 可直接交给支持 PCM24 的延迟、FIR 或其他处理器。

<a name="render-sine-voice-pool-wav"></a>

<a id="render-overlapping-notes-to-pcm16-wav"></a>
#### 将同时发声的音符渲染为 PCM16 WAV

用 `--voice-pool` 设置最大声部数和原生内存预算。程序沿用绝对采样帧和音符 ID，各声部可以独立释放。即使后续块才超过声部容量，也会拒绝整次渲染。全部处理成功后才发布 WAV。 [三音符程序](../../../../../sdk/portable-dsp/examples/c-api/sine_chord_program.json)

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py --describe-voice-pool
python examples/c-api/portable_dsp_sine_voice_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  examples/c-api/sine_chord_program.json chord.wav --voice-pool 3 4096
```

原生事件内存按音符事件最多的块分配，JSON 程序仍有事件总数上限。对于时间上分散的事件，减小 `--block-frames` 可能有助于在同一内存预算内完成处理。同一帧上的事件始终留在同一个块中。

<a name="render-sine-delay-send-wav"></a>

<a id="write-the-voice-and-its-delayed-send-to-wav"></a>
#### 将音源和延迟发送写入同一个 WAV

为 `--delay-send` 依次指定延迟帧数、直通增益和延迟增益。两个线性增益均为 0 至 1。工具先叠加两路声音，再转换为 PCM16。输出长度由 `frames` 决定，可将需要保留的释放段和延迟余音计入其中。

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py --describe-delay-send
python examples/c-api/portable_dsp_sine_voice_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  examples/c-api/sine_voice_program.json voice-send.wav --delay-send 1920 0.5 0.25
```

<a name="sine-voice-program-over-mcp"></a>

<a id="render-the-note-program-through-local-mcp"></a>
#### 通过本地 MCP 将音符程序渲染为 WAV

调用 `portable_dsp_wav_sine_voice` 时，将 `destination` 设为已配置的音频目录中尚未使用的 WAV 文件名，将示例中的 JSON 对象直接作为 `program` 传入。可选的 `blockFrames` 指定处理块大小。C 库导出正弦音源 API 时，工具列表才会显示此工具。结构化结果包含文件名、`audioResult.outputFrames` 和 `audioResult.eventCount`。Windows 测试以不同块大小执行 MCP 和直接命令，验证了输出逐字节一致。 [音符程序示例](../../../../../sdk/portable-dsp/examples/c-api/sine_voice_program.json)

适配器启动时读取已安装 C ABI 的能力列表。早期库若无列表，则运行与 CLI 相同的独立音频验证。单声部、延迟发送和声部池工具在对应音源支持时才公布 `note-choke`。发送该事件前，可通过 `tools/list` 查看是否支持。库不支持时，服务器返回 `invalid_request`，且不会生成 WAV。

在对应音源支持逐音符增益时，三个正弦音源工具会列出 `note-gain`。调用时提供帧、音符 ID 和 `linearGain`，结果包括 WAV 文件及音频信息。较早的库会返回 `invalid_request`，且输出路径保持未使用。

同样的工具在对应音源支持逐音符调音时会列出 `note-frequency`。请提供音符 ID、帧和绝对频率 `frequencyHz`。MCP 测试在帧 3 调至 6 kHz，并验证帧 4 的 PCM16 值为 −11585。

<a name="render-sine-voice-pool-over-mcp"></a>

<a id="render-a-chord-through-local-mcp"></a>
#### 通过本地 MCP 将和弦渲染为 WAV

工具 `portable_dsp_wav_sine_voice_pool` 接收内联 `program`、未占用的 WAV 文件名 `destination`、`maxVoices` 和 `maxStorageBytes`。安装的 C 库提供多声部函数时，工具才会出现在列表中。Windows 测试确认一秒和弦输出与直接命令逐字节一致。

<a name="mix-sine-delay-send-over-mcp"></a>

<a id="mix-a-delayed-send-through-local-mcp"></a>
#### 通过本地 MCP 混合延迟发送

使用 `portable_dsp_wav_sine_delay_send` 可以一次生成并混合。传入相同的 `program` 对象、未占用的 WAV 文件名 `destination`，以及 `delayFrames`、`dryGain` 和 `sendGain`。结果返回文件名、输出帧数和三项混音设置。Windows 测试验证了输出与直接命令逐字节一致。

<a name="inspect-sine-voice-over-mcp"></a>

<a id="measure-the-rendered-note-program"></a>
#### 测量渲染后的音符程序

```sh
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  ./example-build/portable_dsp_wav_gain ./audio examples/c-api/sine_voice_program.json \
  measured-voice.wav --sine-program --frames-per-window 2400
```

客户端将渲染工具返回的 WAV 文件名交给独立的本地检测服务。JSON 报告包含每个窗口内各声道的峰值、峰值帧位置和 RMS。示例在第 21,600 至 23,999 帧和第 45,600 至 47,999 帧的峰值与 RMS 均为零。两段音符的峰值均达到 0.25。

![左声道每 50 毫秒窗口的实测峰值和 RMS](../../../../../sdk/portable-dsp/examples/c-api/sine-mcp-measurement.svg)

在 `--sine-program` 后加上 `--sample-bits 24`，即可渲染并测量紧凑 PCM24。`audioResult` 与 `inspection` 都会返回 `sampleBits: 24`。在 48 kHz 测试中，独立检测器测得峰值仅为 PCM24 整数值 32 的弱音，峰值帧位置和 RMS 均与 PCM 样本一致。

<a name="compress-pcm16-wav"></a>

<a id="write-a-compressed-pcm16-wav"></a>
#### 写出压缩后的 PCM16 WAV

提供已安装的库和尚未使用的输出路径。工具分块读取单声道或立体声 PCM16，检测包络会跨块保留。保留输入的采样率和帧数。转换时取最近整数并限制在 PCM16 的取值范围内。全部帧处理成功后才发布输出。

```sh
python examples/c-api/portable_dsp_compressor_wav.py --describe
python examples/c-api/portable_dsp_compressor_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  input.wav compressed.wav --threshold-db=-12.041199826559248 --ratio 2 --release-frames 3
```

描述符以机器可读字段提供阈值、压缩比、拐点、启动、释放和补偿增益。结果包含已应用的设置、声道数、采样率和帧数。示例使用内部峰值检测器，尾音帧数为零。

![三帧立体声 PCM16 展示释放期间的持续增益衰减。](../../../../../sdk/portable-dsp/examples/c-api/compressor-wav.svg)

按示例设置，首对采样 (16384, −8192) 变为 (11585, −5793)。检测包络下降时，下一对 (4096, 2048) 变为 (3264, 1632)。每块处理一帧或多帧均输出相同 PCM。 [命令源代码](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_compressor_wav.py)

CLI 和 MCP 也支持紧凑 PCM24。Python 3.12 或更高版本可以读取 WAVE_FORMAT_EXTENSIBLE，其中 32 位容器包含 24 个有效位，低位填充为零。两种输入均输出紧凑 PCM24，并保留原始采样率和帧数。结果含 `sampleBits: 24`，扩展格式输入还会返回 `sourceContainerBits: 32`。

<a id="compress-wav-with-sidechain"></a>

<a id="duck-one-wav-with-another-wav-as-the-detector"></a>
#### 用另一个 WAV 作为检测信号降低音量

通过 `--sidechain` 传入对齐的单声道或立体声检测 WAV。两个文件的采样率及帧数必须一致。压缩器按对齐的块读取两者，使用检测信号的联动峰值计算增益，并输出处理后的主信号。

检测信号为立体声时，每帧取左右声道中绝对值较大的采样，并将所得增益应用到主信号的两个声道。WAV 测试将满幅脉冲从检测信号右声道移到左声道，并核对输出是否与具有相同峰值的单声道检测信号一致。

自动化用例在峰值切换声道的同一帧改变阈值与压缩比。两种检测信号生成相同的四帧输出，以一帧、两帧和三帧为块重放时结果也一致。

与 `--sidechain` 一起使用 `--detector-gain-db=-6.020599913279624`，可在峰值检测前把检测信号振幅减半。两个 MCP 侧链工具均使用 `detectorGainDb`。范围为 −120 至 +24 dB，默认为 0 dB。增益应用于 Float32 检测样本，无 PCM 削波，并保留两个输入 WAV。非零值记录在 `audioResult.detectorGainDb` 中供重放使用。省略初始增益与设为 0 dB 都使用单位增益。

`curvePlan.events` 中每个事件都需要绝对 `frame`，以及 `thresholdDb`、`ratio` 或 `detectorGainDb` 中至少一项。所指定的值在处理该帧前生效。省略的项目保留上一次值或初始值。例如 `{"frame":12000,"detectorGainDb":0}` 会恢复检测信号的单位增益，阈值和压缩比维持原值。

分发测试保留两种检测信号的 WAV、固定设置与自动化报告，以及原生库的重放记录。使用 `portable_dsp_compare_sidechain_measurements.py --require-detector-handoff CAPTURE` 可核对四帧样本及保存的文件。

加入 `--replay-handoff-library LIBRARY`，从保存的设置按 1、2、3 帧分块重新渲染四种组合。摘要分别记录用于此次重放的库和最初生成各份产物的库。

使用 `--replay-library LIBRARY` 重新渲染所有保存的报告。短 PCM16 用例的分块为 1、2 帧，8,201 帧 PCM24 用例的分块为 257、4,096 帧。`--require-detector-gain` 要求包含衰减和放大用例，并按 1、3 帧核对。`--require-detector-gain-curve` 要求包含切换、保持及恢复单位增益的五帧用例，并按 1、2、5 帧核对。`--require-sparse-detector-curve` 比较只填写变动参数的曲线与完整曲线所生成的 WAV，并按 1、5 帧重放部分参数报告。 加入 `--require-split-detector-curve` 可核对保留同帧独立输入事件的报告。两种分块长度下，它均须重现完整曲线的 WAV。完整产物共重新渲染 29 次。每份报告的分块长度记录在 `freshReplayBlocks` 中。

```sh
python examples/c-api/portable_dsp_compressor_wav.py SHARED_LIBRARY music.wav ducked.wav --sidechain key.wav --threshold-db=-18 --ratio 4 --release-frames 2400
python examples/c-api/portable_dsp_compressor_wav.py --describe-sidechain
```

输入可以混用 PCM16、打包 PCM24，以及由 Python 3.12 以上版本读取的 32 位容器内的有效 24 位 PCM。输出保留主信号的采样率、声道数和帧数，以三字节打包 PCM24。结果会报告检测信号的声道数和采样位深。此方式需要 `compressor-sidechain` 能力。时钟不匹配、库不支持或输入损坏时不会发布输出。

<a id="compress-wav-with-sidechain-curve"></a>
<a id="apply-a-sidechain-curve-to-a-wav"></a>

#### 将侧链曲线应用于 WAV

通过 `--curve-plan` 按升序指定相对输入 WAV 起点的绝对帧号。不同事件可以共用帧号，只要它们更新的参数不同。例如 `{"frame":2,"thresholdDb":-18}` 和 `{"frame":2,"detectorGainDb":-6}` 会在处理帧 2 前一并应用。同一帧内重复设置同一参数会被拒绝。描述符列出所需的 C ABI 功能，`eventCount` 按合并前的输入条目计数。

渲染前可运行 `python portable_dsp_compressor_wav.py --check-sidechain-curve program.wav key.wav plan.json` 核对输入和曲线。该命令无需 DSP 库或输出路径。MCP 工具 `portable_dsp_wav_check_sidechain_curve` 接收 `source`、`sidechain` 和 `curvePlan`，返回相同的 JSON。两者都会检查 PCM、采样率和长度是否同步，以及事件是否在范围内。结果包含原始条目数 `eventCount`、不同变更帧数 `changeFrameCount`，以及首尾变更帧。

在 CLI 中加上 `--include-merged-events`，或在 MCP 中设置 `includeMergedEvents: true`，即可返回 `mergedCurvePlan`。每个变化帧只有一条事件，原有 dB 值和省略的参数保持原样。可直接传给 `curvePlan`，也可保存为 `--curve-plan` 读取的 JSON。

在 CLI 中加上 `--include-input-identities`，或在 MCP 中设置 `includeInputIdentities: true`，将返回各输入 WAV 的名称、字节数及 SHA-256。`curvePlanSha256` 根据原始事件列表计算，编码为对象键排序的紧凑 UTF-8 JSON。仅修改格式时哈希不变，修改 WAV 或事件值会改变相应的哈希。

要渲染已检查的输入，请将返回的 `inputIdentities` 对象保存为 JSON，并用 `--expected-input-identities` 传入。MCP 中则将该对象作为 `expectedInputIdentities` 传给 `portable_dsp_wav_sidechain_curve`。曲线或 WAV 不同时，会在渲染前拒绝。输出写入完成后、发布前还会再次检查。若改用 `mergedCurvePlan`，须先检查该计划以取得其校验值。

对固定设置的侧链压缩，用 Python 运行 `portable_dsp_compressor_wav.py --check-sidechain PROGRAM.wav DETECTOR.wav`，或在 MCP 中用 `source` 和 `sidechain` 调用 `portable_dsp_wav_check_sidechain`。两者都会检查 PCM、采样率和帧数，无需生成 WAV。将返回的 `inputIdentities` 保存后通过 `--expected-input-identities` 传入，也可以作为 `expectedInputIdentities` 传给 `portable_dsp_wav_sidechain_compressor`。它只包含 `program` 和 `detector`，也可以从测量报告获取这两项。

```json
{"events":[{"frame":2,"thresholdDb":-24,"ratio":6}]}
```

```sh
python examples/c-api/portable_dsp_compressor_wav.py SHARED_LIBRARY music.wav ducked.wav --sidechain key.wav --curve-plan plan.json --threshold-db=-18 --ratio 4
python examples/c-api/portable_dsp_compressor_wav.py --describe-sidechain-curve
```

<a name="compress-wav-over-mcp"></a>

<a id="compress-pcm16-wav-over-local-mcp"></a>
#### 通过本地 MCP 压缩 PCM16 WAV

已安装的 C 库导出压缩器 API 时，可选的 PCM16 服务器会列出 `portable_dsp_wav_compressor`。启动时指定共享库和可信音频目录。服务器和命令行示例使用同一个 WAV 处理器。

```sh
python -B examples/c-api/portable_dsp_delay_wav_mcp.py ./c-abi-install/lib/libportable_dsp_c.so ./audio
```

调用 `tools/list` 查看参数单位、限制和默认值。在音频目录中准备 `dry.wav` 后，发送以下 `tools/call` 请求。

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

`artifact.name` 是输出文件名。`audioResult` 返回实际设置、采样率、声道数及帧数。以下测试分别通过 MCP 和命令行以不同分块大小处理，并比较整个 WAV 文件。输出名已被占用时返回 `output_open`。拒绝请求时会保留现有文件。 [MCP 测试](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_delay_wav_mcp.py)

库支持外部检测时，`tools/list` 会列出 `portable_dsp_wav_sidechain_compressor`，支持曲线时还会列出 `portable_dsp_wav_sidechain_curve`。处理用 WAV 和检测用 WAV 均使用已配置音频目录内的文件名。通过 `curvePlan` 直接传入变更，帧号从输入 WAV 的起点开始计算。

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
#### 通过第二个 MCP 连接测量压缩效果

流程先调用压缩器，再把输入文件名和返回的输出文件名传给 WAV 检查器。JSON 报告给出对齐窗口中每个声道的峰值和 RMS。两个连接使用同一个音频目录。

```sh
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  example-build/portable_dsp_wav_gain ./audio dry.wav compressed.wav \
  --threshold-db=-12.041199826559248 --ratio 2 --release-frames 3 --frames-per-window 2
```

侧链报告的 `fileIdentities` 记录主输入、检测输入和输出 WAV 的名称、字节数及整个文件的 SHA-256。客户端将两个输入标识交给渲染器，并在测量后再次核对三个文件。渲染器先验证校验值，发布 WAV 前再次检查文件是否变化。检测到变更时，客户端不会返回报告。

带曲线的报告还记录 `curvePlanSha256`。校验值涵盖 `sidechain.curvePlan` 中按原顺序排列的事件，按键排序并使用紧凑的 UTF-8 JSON，因此重排报告格式不会改变校验值。验证器会在重新渲染前检查它。旧报告仍可使用对应的 WAV 进行验证。

向 `portable_dsp_compare_sidechain_measurements.py` 传入 `--require-curve-digest`，即可要求采集目录中的每份曲线报告都包含此字段。发行测试会对新记录启用此选项。

仅使用 Python 标准库即可核对保存的报告和三个 WAV。第二个参数指定 WAV 所在目录。该检查验证 WAV 的字节标识。

```sh
python examples/c-api/portable_dsp_wav_identity.py report.json ./audio
```

添加 `--verify-levels` 可从处理用和输出 WAV 重新计算各个窗口的峰值、RMS 及差值，并与报告核对。支持 PCM16、紧凑存储的 PCM24，以及 Python WAV 读取器能够处理的 24-in-32 PCM。

同一检查还确认检测用 WAV 的采样率和帧数与处理用 WAV 一致、输出为预期的紧凑 PCM 位宽，并核对报告中的音频元数据与实际文件。

使用 `--replay-library` 可用已安装的 Portable DSP 库按保存的压缩器设置和曲线计划重新渲染。核对保存的电平后，工具会将渲染写入临时目录，并逐字节比较重新生成的 WAV。

```sh
python -S examples/c-api/portable_dsp_wav_identity.py report.json ./audio --replay-library LIBRARY
```

重复传入 `--replay-block-frames` 可用不同处理块长度核对同一份保存的输出。位于块边界的变更也必须在同一个采样位置生效。

```sh
python -S examples/c-api/portable_dsp_wav_identity.py report.json ./audio --replay-library LIBRARY \
  --replay-block-frames 257 --replay-block-frames 4096
```

WAV 分发测试用两种 PCM24 容器处理相同的 8,201 帧单声道音频，核对两个各 4,100 帧的窗口及最后一帧。输出的紧凑 PCM24 必须逐字节一致，验证器必须拒绝改动 RMS 或省略最后一帧的报告。

要复现测量，请在新目录中创建三帧立体声输入与单声道检测音频。在第二帧（编号 1），左声道峰值与 RMS 均从 0.5 降至 0.0625。

```sh
python -S examples/c-api/portable_dsp_sidechain_fixture.py ./sidechain-fixture
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  example-build/portable_dsp_wav_gain ./sidechain-fixture program.wav ducked.wav \
  --threshold-db=-12.041199826559248 --ratio 2 --frames-per-window 1 \
  --sidechain detector.wav --curve-plan ./sidechain-fixture/curve.json > ./sidechain-fixture/report.json
python -S examples/c-api/portable_dsp_wav_identity.py ./sidechain-fixture/report.json ./sidechain-fixture
```

SDK 分发 CI 会重新核对保存的 WAV，并将它们与 `curve.json`、`fixed.json`、`automated.json` 一同保存到 Linux、Windows 和 macOS 各自的 `portable-dsp-sidechain-measurement-*` 构件。

`portable-dsp-sidechain-comparison` 作业读取三个平台的构件，从 PCM16 重新计算每一帧的峰值和 RMS，并核对各平台渲染后的采样。解压构件后，将各目录传给验证器即可离线运行相同的检查。

```sh
python -S examples/c-api/portable_dsp_compare_sidechain_measurements.py ./linux ./windows ./macos
```

当前 CI 构件还包含 `pcm24-automation/`。使用 `--require-pcm24-automation` 核对 8,201 帧的输入、检测与输出 WAV，包含六个事件的曲线，以及块长为 257 与 4,096 帧的重放记录。

`producer.json` 记录 Git 提交、操作系统、CPU 架构，以及安装的 DSP 库和 WAV 检查工具的 SHA-256。CI 核对各份结果报告的提交是否一致，并确认 Linux、Windows 和 macOS 各有一份结果。

通过 `--require-producer-library` 指定 `producer.json`，即可在加载重放库前验证其字节数和 SHA-256。库文件可改名或移动。

CI 构件的 `library-replays/` 包含三个重放结果。核对作业会将各结果的库哈希、块长和输出 WAV 标识与生成记录和保存的测量结果核对。

```sh
python -S examples/c-api/portable_dsp_wav_identity.py ./capture/fixed.json ./capture \
  --replay-library LIBRARY --require-producer-library ./capture/producer.json
```

测量侧链处理时添加 `--sidechain key.wav`。如需测量按帧指定的曲线，再添加 `--curve-plan plan.json`。使用 `--frames-per-window 1` 可以查看阈值和压缩比改变的确切样本。报告包含检测文件名、提交的曲线以及处理前后的峰值和 RMS。

比较两个文件中的同一帧范围。WAV 在测量前已写出。如果测量失败，仍可按指定的输出文件名打开 WAV。

实测样本的前两帧中，左声道的峰值从 1 降到 0.5。

![压缩前后的左声道峰值和 RMS](../../../../../sdk/portable-dsp/examples/c-api/compressor-mcp-measurement.svg)

<a name="limit-peak-in-pcm16-wav"></a>

<a id="limit-peaks-in-a-pcm16-wav"></a>
#### 限制 PCM16 WAV 的峰值

传入单声道或立体声 PCM16 WAV 和尚未使用的输出路径。输出保留原采样率和帧数。结果中的 `ceilingPcm16` 是实际整数采样上限。

```sh
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py --describe
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  input.wav limited.wav --ceiling-db=-1 --release-frames 3
```

−1 dBFS 的整数振幅上限为 29,204。满幅的 (32767, −32768) 变为 (29204, −29204)。取整后的采样也受此上限约束。0 dBFS 保留 PCM16 的正负端点，−120 dBFS 的输出样本全为 0。处理成功后才发布输出文件。 [WAV 峰值限制器源码](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sample_peak_limiter_wav.py)

两种限幅模式的 CLI 和 MCP 都支持紧凑 PCM24。Python 3.12 或更高版本还支持 WAVE_FORMAT_EXTENSIBLE，其中 32 位容器包含 24 个有效位，低位填充为零。两种输入均输出紧凑 PCM24，并保留原始采样率和帧数。PCM24 结果返回 `sampleBits: 24` 与整数上限 `ceilingPcm24`，扩展格式输入还会返回 `sourceContainerBits: 32`。半幅时上限为 4,194,304。上限落在相邻整数之间时，对绝对值向下取整，确保输出样本不超出限制。

<a name="limit-wav-lookahead"></a>

<a id="compensate-lookahead-in-a-pcm16-wav"></a>
#### 在 PCM16 WAV 中补偿前瞻延迟

前瞻两帧时，处理器开始输出两帧静音。WAV 命令跳过这些静音，并把排出的两帧写到文件末尾。输入和输出采样率及帧数一致。`latencyFrames` 表示补偿的延迟，`tailFrames` 为 0，因为文件没有增加帧。

```sh
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py --describe-lookahead
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  input.wav limited.wav --ceiling-db=-1 --lookahead-frames 2 --max-history-bytes 1024
```

在半满幅上限的三帧立体声测试中，各分块大小都获得 `(4096, −2048)`、`(2048, −2048)` 和 `(-16384, 8192)`。 [WAV 限制器源码](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sample_peak_limiter_wav.py)

<a name="limit-wav-over-mcp"></a>

<a id="limit-pcm16-sample-peaks-over-local-mcp"></a>
#### 通过本地 MCP 限制 PCM16 WAV 峰值

将已安装的共享库和音频目录传给现有 PCM16 标准输入输出服务器。库导出限制器函数时，`tools/list` 返回 `portable_dsp_wav_sample_peak_limiter`。参数使用已配置目录内的文件名。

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

结果包含 `artifact.name` 和 `audioResult`。后者提供 `ceilingPcm16`、帧数和设置。音频处理与 CLI 共用，现有文件保持原样。

<a name="limit-wav-lookahead-over-mcp"></a>

<a id="limit-a-wav-with-lookahead-over-local-mcp"></a>
#### 通过本地 MCP 前瞻限制 WAV 峰值

库支持创建前瞻限制器、查询延迟及排出时，本地 PCM16 服务会列出 `portable_dsp_wav_sample_peak_limiter_lookahead`。支持零前瞻的旧库仍可使用对应工具。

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

结果返回配置的音频目录中的 WAV 名称。 `audioResult` 的 `latencyFrames` 为已补偿的延迟，`sourceFrames` 与 `outputFrames` 相等，`tailFrames` 为 0。测试中，相同参数经 MCP 和 CLI 得到逐字节一致的 WAV。 [MCP 服务源码](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_delay_wav_mcp.py)

<a id="apply-a-fixed-impulse-response-from-python"></a>
#### 从 Python 应用固定脉冲响应

Fir 加载已安装的共享库，将系数复制到准备好的处理器，并对可写的原生 Float32 缓冲区应用卷积核。Python 示例复用同一个处理器处理两个块。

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

较旧的 ABI 版本 1 库可能缺少 FIR 符号，此时构造会抛出 RuntimeError。块大小无效时抛出 ValueError。输入为非有限值或输出超出 Float32 有限范围时抛出 ArithmeticError。两类块错误都保留采样和历史。

<a name="fir-wav"></a>

<a id="apply-a-fixed-impulse-response-to-a-pcm16-wav"></a>
#### 对 PCM16 WAV 应用固定脉冲响应

传入按抽头升序排列的有限系数 JSON 数组。CLI 读取单声道或立体声 PCM16 WAV，并以相同采样率写入新文件。使用尾部选项包含最后的卷积响应。非空输入会增加比系数数量少一帧的尾部。空输入保持为空。

```sh
python -B examples/c-api/portable_dsp_fir_wav.py --describe
python -B examples/c-api/portable_dsp_fir_wav.py c-abi-install/lib/libportable_dsp_c.so \
  input.wav filtered.wav --coefficients-json '[0.5, 0.25, -0.125]' --include-tail
```

描述符无需打开文件或加载共享库即可列出系数数组、尾部选项和结果字段。输入一个值为 16384 的单声道 PCM16 采样时，输出为 8192、4096、−2048。JSON 结果报告一帧输入、三帧输出、两帧尾部及三个系数。

工具拒绝已被占用的目标。解码失败或发生数值错误时，删除临时输出并保留输入。

CLI 和 MCP 也支持紧凑 PCM24。Python 3.12 或更高版本还支持 WAVE_FORMAT_EXTENSIBLE，其中 32 位容器包含 24 个有效位，低位填充为零。两种输入均输出紧凑 PCM24，可包含请求的 FIR 尾音。结果增加 `sampleBits: 24`，扩展格式输入另有 `sourceContainerBits: 32`。

<a id="discover-and-apply-wav-fir-over-mcp"></a>
#### 通过 MCP 发现并应用 WAV FIR

当本机库导出 FIR 函数时，PCM16 标准输入输出适配器会提供 portable_dsp_wav_fir。客户端通过 tools/list 查看系数和尾部的模式，并传入配置的音频目录中的 WAV 文件名。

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

响应包含新文件名、帧数和系数数量。发生数值错误时返回 processing_failed，并且不留下输出文件。库缺少 FIR 时，发现列表中不会出现此操作。

<a name="fir-mcp-analysis"></a>

<a id="measure-the-original-range-and-the-fir-tail"></a>
#### 测量原始区间和 FIR 尾部

客户端使用两个 MCP 会话。处理器返回新 WAV 文件名。分析会话比较原始帧范围的峰值和 RMS，再单独测量附加尾部。没有尾部时，tailInspection 为 null。

```sh
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  example-build/portable_dsp_wav_gain ./audio input.wav filtered.wav \
  --coefficients-json '[0.5, 0.25, -0.125]' --frames-per-window 2
```

单声道 PCM16 输入为 16384 后接零时，文件包含 8192、4096、−2048 和零。表中的线性值四舍五入到六位小数。

```text
                 Frames    Peak       RMS
Input prefix       0–1     0.500000   0.353553
Output prefix      0–1     0.250000   0.197642
Output tail        2–3     0.062500   0.044194
```

<a id="delay-a-pcm16-wav-from-python"></a>
#### 从 Python 为 PCM16 WAV 添加延迟

此离线示例按块读取单声道或立体声 PCM16 WAV，使用已安装的 C 延迟处理，并输出采样率和声道数相同的新 WAV。默认保留原始帧数。对于非空输入，使用 --include-tail 可追加延迟尾部。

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

输出创建成功后，命令以 JSON 返回帧数报告。它保留输入字节，在完整写入 WAV 后才发布到目标路径。已有的目标会被拒绝。输出使用标准 PCM 头并省略附加元数据。

同一 CLI 和 MCP 操作也支持紧凑 PCM24。Python 3.12 或更高版本还支持 WAVE_FORMAT_EXTENSIBLE，其中 32 位容器包含 24 个有效位，且低位填充为零。两种 24 位输入均输出紧凑 PCM24，可包含请求的尾音。结果增加 `sampleBits: 24`，扩展格式输入另有 `sourceContainerBits: 32`。具有 32 个有效位的 PCM 不在支持范围内。

<a id="discover-the-wav-delay-parameters"></a>
#### 查询 WAV 延迟参数

在选择库或打开 WAV 之前，可运行 --describe 获取 JSON 描述。描述包含操作名称、所需后端 ABI 及支持的音频格式，并用 inputSchema 表示请求参数、用 outputSchema 表示成功时的帧数报告。

```sh
python examples/c-api/portable_dsp_delay_wav.py --describe
```

delayFrames 为正整数帧数。blockFrames 默认为 4096，includeTail 默认为 false。共享库路径在启动处理时指定，不属于请求模式。加载处理库时会检查 ABI 版本和延迟函数。

<a id="run-the-wav-delay-as-a-local-mcp-tool"></a>
#### 将 WAV 延迟作为本地 MCP 工具运行

可选的 stdio 适配器公开相同的 WAV 延迟描述与处理功能。在 Python 3.12 环境中安装固定版本的 MCP 依赖，然后配置客户端，使用已安装的共享库及你控制的现有音频目录启动适配器。

```sh
python -m pip install --only-binary=:all: -r examples/standalone/requirements-mcp.txt
python examples/c-api/portable_dsp_delay_wav_mcp.py ./c-abi-install/lib/libportable_dsp_c.so ./audio
```

将示例 delay-input.wav 放入该目录。请求工具时使用相对于配置目录的文件名。只传入普通 WAV 文件名，并选择新的输出名称。

```json
{"name":"portable_dsp_wav_delay","arguments":{"source":"delay-input.wav","destination":"delayed-with-tail.wav","delayFrames":2,"blockFrames":2,"includeTail":true}}
```

```json
{"artifact":{"name":"delayed-with-tail.wav","mediaType":"audio/wav"},"audioResult":{"sampleRateHz":48000,"channels":2,"sourceFrames":3,"outputFrames":5,"delayFrames":2,"tailFrames":2}}
```

使用 artifact.name 在配置的目录中找到新 WAV。若输出已存在、名称无效或输入无法读取，适配器会返回结构化错误。

<a id="measure-the-peak-shift-after-a-delay"></a>
#### 测量延迟后的峰值帧移动

客户端示例打开两个本地 MCP 会话。它生成包含尾部的延迟 WAV，再把返回的 artifact.name 和 audioResult.outputFrames 传给 WAV 检查工具。请构建独立的 WAV 可执行文件，并将前面的 delay-input.wav 放入共享音频目录。

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio delay-input.wav inspected-delay.wav --delay-frames 2
```

报告包含帧数统计，以及两个文件各声道首次达到峰值的帧。示例中原始峰值在第 0 帧，延迟后在第 2 帧。空文件或静音声道的峰值和差值均为 null。

```json
{"sourcePeakFrames":[0,0],"outputPeakFrames":[2,2],"peakFrameDelta":[2,2]}
```

<a id="filter-a-float32-stream-with-a-one-pole-low-pass"></a>
## 用一阶低通滤波器处理 Float32 流

需要简单音频流低通滤波时使用 OnePoleLowPass。准备实例时指定采样率、最大块帧数、声道数和以赫兹为单位的截止频率。截止频率必须大于零且小于采样率的一半，在该频率处增益约为 −3 dB。直流增益为一。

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

示例向左声道输入冲激，向右声道输入静音。左声道在两个块中持续衰减，独立的右声道保持为零。

```text
Frame              0           1           2
Left output        0.732051    0.196152    0.052559
Right output       0           0           0
```

连续 Float32 块应复用同一实例。交错采样调用 process，每声道独立缓冲区调用 process_planar。分离的平面输入和输出中，某个输出可以完全复用自己的输入缓冲区。其他输入输出重叠或输出之间的重叠均为无效。

在音频回调之外进行准备和重置。处理不会分配内存，块参数无效时会在更新采样和历史前返回 false。请传入有限值采样，并串行调用同一实例。

<a id="change-the-low-pass-cutoff-while-processing-a-stream"></a>

### 在流处理期间改变低通滤波器的截止频率

在 C++ 乐器或效果器中，在参数变更位置分割音频块。两次处理调用之间，在准备好的实例上调用 `OnePoleLowPass::set_cutoff(double cutoff_hz) noexcept`。它返回布尔值。新截止频率从下一帧生效，并保留各声道的滤波历史。更新不分配内存。宿主选择采样偏移并按顺序调用。

截止频率须大于零且低于准备时采样率的一半。未准备的实例或无效截止频率返回 `false` 并保留状态。`reset()` 清除历史并保留当前截止频率。流配置发生变化时请调用 `prepare()`。该方法属于 C++ API。

```sh
portable_dsp_planar_effect_chain --retune
```

示例以 48 kHz 处理一个脉冲，首帧的截止频率为 12 kHz，之后使用 6 kHz，脉冲响应继续衰减。 [C++ 示例](../../../../../sdk/portable-dsp/examples/standalone/filter_and_limit_stereo.cpp)

<a id="change-the-cutoff-through-c-and-python"></a>

#### 从 C 和 Python 改变截止频率

可选能力 `low-pass-retune` 扩展了 C ABI 1。动态宿主可以查询能力 ID，解析 `portable_dsp_c_low_pass_set_cutoff`，并在两次分块处理调用之间调用。新的截止频率从下一帧生效，两种缓冲区布局都保留各声道历史。截止频率无效或句柄为空时返回 `PORTABLE_DSP_C_INVALID_ARGUMENT`。

```c
int32_t portable_dsp_c_low_pass_set_cutoff(portable_dsp_c_low_pass* filter, double cutoff_hz);
```

在 Python 中，先检查 `low_pass.supports_retune`，再在块之间调用 `low_pass.set_cutoff(6000)`。旧版库仍可使用准备时的固定截止频率。示例在首个样本之后从 12 kHz 切换到 6 kHz，下一个左声道样本约为 0.346551。

```sh
python examples/c-api/portable_dsp_low_pass.py SHARED_LIBRARY --retune
```

[`portable_dsp_low_pass.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_low_pass.py)

<a id="change-the-low-pass-cutoff-at-a-wav-frame"></a>

#### 在指定 WAV 帧改变低通截止频率

WAV 示例在 `--change-frame` 指定的帧之前使用初始截止频率。从该帧开始使用 `--target-cutoff-hz`，并保留滤波历史。帧编号从零开始，变更位置必须位于输入 WAV 内。输入无效时不会发布输出文件。

```sh
python examples/c-api/portable_dsp_low_pass_wav.py SHARED_LIBRARY input.wav output.wav --cutoff-hz 12000 --change-frame 24000 --target-cutoff-hz 6000
```

使用 `--describe-retune` 查看请求与结果的架构。库提供 `low-pass-retune` 时，本地 MCP 服务器公布 `portable_dsp_wav_low_pass_retune`。工具接受 `cutoffHz`、`changeFrame` 和 `targetCutoffHz`，并随 WAV 元数据返回实际使用的值。

<a id="schedule-cutoff-changes-in-a-wav"></a>

#### 在 WAV 中安排多次截止频率变更

通过 `--cutoff-plan` 传入变更的 JSON 数组。每项包括从零开始的输入帧号和以 Hz 为单位的截止频率。帧号须严格递增且位于输入范围内。每个截止频率从指定帧生效，并保留滤波历史。本例需要至少 48,001 帧的 48 kHz WAV。

```json
[
  {"frame": 24000, "cutoffHz": 6000},
  {"frame": 48000, "cutoffHz": 3000}
]
```

```sh
python examples/c-api/portable_dsp_low_pass_wav.py SHARED_LIBRARY input.wav output.wav --cutoff-hz 12000 --cutoff-plan changes.json
```

本地 MCP 工具 `portable_dsp_wav_low_pass_plan` 可在 `changes` 中接收同一数组。使用 CLI 的 `--describe-plan` 查看架构。两个接口都将实际应用的变更与 WAV 元数据一同返回。

要保存选中区间，请向 `--cutoff-plan` 命令添加 `--start-frame` 和 `--frame-count`，或向 MCP 工具传入 `startFrame` 和 `frameCount`。截止频率变更沿用源帧位置。滤波器会处理区间之前的音频，因此导出的片段与完整渲染的对应帧一致。`sourceFrames` 表示完整输入长度，`outputFrames` 表示片段长度。

只读 MCP 工具 `portable_dsp_wav_preview_low_pass_plan` 返回滤波前后各声道的线性峰值和均方根。它接受与导出相同的截止频率计划和源帧区间。用 `framesPerWindow` 设置测量窗口，最多 256 个。用 `includeClipping` 统计削波样本。测量采用与 WAV 导出相同的 PCM 舍入方式，不生成文件。

运行 CLI 时无需指定输出路径。使用 `--describe-preview` 可查看架构。

```sh
python examples/c-api/portable_dsp_low_pass_wav.py SHARED_LIBRARY input.wav --preview --cutoff-hz 12000 --cutoff-plan changes.json --start-frame 2400 --frame-count 2400 --frames-per-window 1200
```

若要在导出时核对预览条件，请在 MCP 中指定 `includeInputIdentities`，或在 CLI 中使用 `--include-input-identities`。将返回的 `inputIdentities` 对象传给 MCP 的 `expectedInputIdentities`，或将对象保存为 JSON 并把路径传给 CLI 的 `--expected-input-identities`。核对内容包括 WAV 文件名及字节、归一化后的初始截止频率和变更计划，以及实际选定的源帧区间。若不匹配，则不会创建目标文件。

截止频率计划和增益计划的预览对紧凑 PCM24 以及 32 位 WAV 容器内的 24 位有效数据均返回 `sampleBits: 24`。后者还返回 `sourceContainerBits: 32`。两种输入的电平均按 24 位样本量程计算。

运行以下示例可验证片段。它将输出 PCM 与完整渲染中相同的帧进行比较，并从 WAV 样本重新计算预览电平。JSON 报告包含测量值和两份渲染结果的哈希。比较结束后会清理临时 WAV。可用 `--reference-library PATH` 指定独立构建的 C ABI 库来生成完整 WAV。

```sh
python examples/c-api/verify_low_pass_excerpt.py SHARED_LIBRARY input.wav changes.json --cutoff-hz 12000 --start-frame 2400 --frame-count 2400 --frames-per-window 1200 > comparison.json
```

SDK 分发验证会为 Linux、Windows 和 macOS 保存 `source.wav`、`plan.json` 与 `comparison.json`。下载 `portable-dsp-low-pass-excerpt-*` 目录后，可用本地安装的库重放验证。重放会检查两份 WAV 的哈希以及每个测量窗口的峰值和均方根。

```sh
python examples/c-api/low_pass_excerpt_evidence.py replay SHARED_LIBRARY portable-dsp-low-pass-excerpt-linux
```

<a id="measure-a-cutoff-plan-and-plot-the-result"></a>

### 测量并绘制截止频率计划的效果

使用 WAV、同一份 JSON 计划、已安装的共享库和已构建的 `portable_dsp_wav_gain`。条形显示每个窗口的实测峰值，水平线显示实测 RMS。橙色标记显示处理后面板中的截止频率切换点。示例支持 PCM16 WAV，并保留原始文件。

[立体声实测示例](../../../../../sdk/portable-dsp/examples/c-api/low-pass-plan-preview.svg)。在 48 kHz 下，第 1 声道的 200 Hz 音调接近原电平。截止频率从 16 kHz 降至 3 kHz 和 1 kHz 时，第 2 声道的 8 kHz 音调逐步减弱。

```sh
python examples/c-api/preview_low_pass_plan.py SHARED_LIBRARY WAV_INSPECTOR input.wav changes.json levels.svg --cutoff-hz 12000 --window-frames 1200
```

<a id="apply-a-frame-gain-plan-to-a-wav"></a>

### 将按帧设置的增益计划应用于 WAV

使用包含 `initialGain` 和严格按顺序排列的 `events` 的 JSON 对象。每个事件须指定从零开始的输入 `frame`、目标 `linearGain` 以及 `rampFrames`。长度为零会在事件帧直接切换。长度为正会从事件帧开始变化，在斜坡最后一帧达到目标值。后续事件可中断正在进行的斜坡。

```json
{"initialGain":0.25,"events":[{"frame":2,"linearGain":0.5,"rampFrames":0},{"frame":3,"linearGain":1,"rampFrames":4}]}
```

```sh
python examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY input.wav output.wav --gain-plan gain.json
```

在 MCP 中调用 `portable_dsp_wav_gain_plan`，将同一 JSON 对象放入 `gainPlan`。仅当已安装的 C 库支持 `gain-ramp` 时才会列出该工具。CLI 的 `--describe` 无需加载库即可查看参数结构。

```json
{"source":"input.wav","destination":"output.wav","gainPlan":{"initialGain":0.25,"events":[{"frame":2,"linearGain":0.5,"rampFrames":0},{"frame":3,"linearGain":1,"rampFrames":4}]}}
```

渲染前，可用 `source` 和 `gainPlan` 调用 `portable_dsp_wav_check_gain_plan`，或运行下面的命令。它读取 PCM 并对照源 WAV 验证计划，返回输入规格与 `lastEventEndFrameExclusive`。该值为最后一次跳变或最后一段渐变结束后的下一帧，无事件时为零。

```sh
python examples/c-api/portable_dsp_gain_plan_wav.py --check input.wav --gain-plan gain.json
```

如需在保存前测量效果，请使用 `source` 和 `gainPlan` 调用 `portable_dsp_wav_preview_gain_plan`，或运行下面的命令。它执行原生增益计划，返回各声道处理前后的样本峰值和 RMS。处理后的值采用与 WAV 写出相同的 PCM 舍入和削波。操作不会创建输出文件。

```sh
python examples/c-api/portable_dsp_gain_plan_wav.py --preview SHARED_LIBRARY input.wav --gain-plan gain.json
```

要查看随时间的变化，可添加 `--frames-per-window 2400`，或在 MCP 中将 `framesPerWindow` 设为 `2400`。在 48 kHz 下，每段为 50 ms。`windows` 从首个测量帧起返回最多 256 个连续区间，余下不足一段时最后一个区间较短。结果也包含整个文件的电平数据。

若只测量 WAV 的一部分，请传入 `--start-frame 48000 --frame-count 24000`，或在 MCP 中使用 `startFrame: 48000` 和 `frameCount: 24000`。报告覆盖选中的源文件区间，并按原时间轴处理，因此之前开始的渐变会在区间内继续。窗口位置是输入 WAV 的绝对帧。省略帧数即可测量到末尾。

要保存选中的音频，请把同一帧范围传给渲染命令或 `portable_dsp_wav_gain_plan`。结果中的 `sourceFrames` 是整个输入的长度，`outputFrames` 是导出片段的长度。`rejectClipping` 只检查写入输出 WAV 的帧。

在预览中添加 `--include-input-identities`，或在 MCP 中设置 `includeInputIdentities`。保存返回的 `inputIdentities` 对象，并在渲染时通过 `--expected-input-identities` 或 `expectedInputIdentities` 传入。处理前会核对 WAV 和计划的 SHA-256、实际起始帧及帧数，发布前还会再次检查输入文件。

添加 `--include-clipping`，或在 MCP 中设置 `includeClipping: true`，即可获取每个输出声道的 `clippedSamples`，包括整个文件和各个请求区间。仅当舍入后的样本超出有符号 PCM 范围并被限制到上下限时计数。原本就在边界上的样本无需计数。

要在保存时拒绝削波，请在 CLI 渲染命令中添加 `--reject-clipping`，或在 `portable_dsp_wav_gain_plan` 中将 `rejectClipping` 设为 `true`。出现需要限制到 PCM 上下限的样本时，渲染会在发布输出前终止。MCP 会返回 `clipping_detected`。

独立工具保留 WAV 长度及 PCM16 或 PCM24 位深。如果计划包含 `sampleRateHz`、`channels` 或 `frames`，这些值须与输入匹配。事件或最后一段斜坡超出输入时，工具不会创建 WAV。从乐曲生成的计划可以附带来源信息。

<a id="listen-to-and-measure-a-gain-plan"></a>

#### 试听并测量增益计划

这个一秒钟的立体声和弦从增益 0.25 开始，在第 7200 帧跳到 0.75，第 19200 帧开始斜坡，在第 33599 帧达到 0.125，之后在第 34200 帧跳到 0.5。两个 WAV 均为 48 kHz、48,000 帧。柱形和水平线分别显示每 2400 帧的实测峰值和 RMS。

[试听处理前](../../../../../sdk/portable-dsp/examples/c-api/gain-before.wav) · [试听处理后](../../../../../sdk/portable-dsp/examples/c-api/gain-after.wav) · [打开增益计划](../../../../../sdk/portable-dsp/examples/c-api/gain_preview_plan.json)

![应用增益计划前后的实测峰值和 RMS](../../../../../sdk/portable-dsp/examples/c-api/gain-plan-preview.svg)

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY examples/c-api/sine_chord_program.json gain-before.wav --voice-pool 3 4096
python examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY gain-before.wav gain-after.wav --gain-plan examples/c-api/gain_preview_plan.json
python examples/c-api/preview_gain_plan.py SHARED_LIBRARY WAV_INSPECTOR gain-before.wav examples/c-api/gain_preview_plan.json gain-levels.svg --window-frames 2400
```

<a id="apply-a-low-pass-to-a-pcm16-wav"></a>
<a id="apply-a-low-pass-to-a-pcm16-or-pcm24-wav"></a>
#### 为 PCM16 或 PCM24 WAV 应用低通

低通和高通支持单声道或立体声 PCM16 与打包 PCM24。默认导出全部源帧。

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

输出按源位深舍入到最近的整数，中点向远离零的方向舍入。PCM24 的结果包含 `sampleBits: 24`。请选择尚未使用的目标路径。

使用固定截止频率导出选区时，可为低通或高通命令添加 `--start-frame` 和 `--frame-count`。Python 使用 `start_frame` 和 `frame_count`，本地 MCP 使用 `startFrame` 和 `frameCount`。滤波器会处理选区之前的音频，使结果与完整渲染中的同一区间一致。超出范围时不会创建输出。Windows 测试覆盖了打包 PCM24 和 32 位容器中的 PCM24。

<a id="measure-a-fixed-filter-before-export"></a>
##### 导出前测量固定滤波器

使用计划导出的源文件、截止频率和帧范围，以 `--preview` 代替输出路径。测量窗口使用源帧位置。`--include-clipping` 报告各声道写入 PCM 时会被削波的采样数。

```sh
python examples/c-api/portable_dsp_high_pass_wav.py ./c-abi-install/lib/libportable_dsp_c.so vocals.wav --cutoff-hz 80 --preview --start-frame 48000 --frame-count 48000 --frames-per-window 12000 --include-clipping
```

`--describe-fixed-preview` 显示 JSON 契约。Python 使用 `preview_low_pass_wav` 或 `preview_high_pass_wav`，本地 MCP 使用 `portable_dsp_wav_preview_low_pass` 或 `portable_dsp_wav_preview_high_pass`。两种接口都返回输入 PCM 和滤波后量化 PCM 的逐声道峰值与 RMS。低通截止频率有变化时，将 `--cutoff-plan` 与 `--preview` 一起使用，并通过 `--describe-preview` 查看契约。

若要拒绝会发生削波的导出，请在渲染时使用 `--reject-clipping`。Python 使用 `reject_clipping=True`，本地 MCP 使用 `rejectClipping: true`。此选项适用于低通和高通，包括低通截止频率计划。检查覆盖将写入的采样，选区外的采样仍参与更新滤波器状态。默认情况下，写入器会将采样限制在 PCM 可表示范围内。

导出时使用 `--include-clipping` 可在 JSON 结果中添加 `clippedSamples`。Python 使用 `include_clipping=True`，本地 MCP 使用 `includeClipping: true`。每个值统计一个输出声道中舍入后被限制到 PCM 范围的采样数。若同时开启拒绝削波并成功导出，则各声道的计数均为零。

预览时添加 `--include-input-identities`，即可取得 WAV 文件名和 SHA-256、滤波器类型、截止频率及解析后的帧范围。将返回的 `inputIdentities` 对象保存为 JSON 文件，导出时通过 `--expected-input-identities` 指定。Python 使用 `include_input_identities` 和 `expected_input_identities`，本地 MCP 使用 `includeInputIdentities` 和 `expectedInputIdentities`。参数不一致或处理期间源文件发生变化时，不会发布输出。标识涵盖输入与滤波设置，原生库构建不在核对范围内。

要在另一进程中检查结果，请保存包括 `inputIdentities` 在内的完整预览 JSON。`verify_fixed_filter_preview.py` 会从两个 WAV 重新计算所测区间及各窗口的峰值和 RMS。`--replay-library` 还会使用指定的 Portable DSP C 库重新渲染并核对输出 WAV 的所有字节。重新渲染可区分峰值和 RMS 相同的音频，例如极性反转后的音频。

```sh
python examples/c-api/verify_fixed_filter_preview.py vocals.wav filtered.wav preview.json
```

通过 Python 使用 C ABI 的 WAV 示例会拒绝声明的音频数据长度在帧中间结束的输入。例如，立体声 PCM16 每帧需要四字节，因此在渲染前会拒绝声明为六字节的数据块。输入文件会保留，且不会生成输出文件。格式头中声明的字节率和帧大小也必须正确。扩展格式的 PCM16 和紧凑 PCM24 要求容器中的所有位均有效。24-in-32 输入允许在 32 位容器中使用 24 个有效位。

<a id="discover-and-apply-the-wav-low-pass-over-mcp"></a>
#### 通过 MCP 发现并应用 WAV 低通滤波

用 `--describe` 查看请求和输出模式，无需打开 WAV。`cutoffHz` 为必填项，且必须低于输入采样率的一半。

```sh
python examples/c-api/portable_dsp_low_pass_wav.py --describe
```

沿用延迟示例中的本地 MCP 服务器。如果配置的库具备 C 低通函数，则会列出 portable_dsp_wav_low_pass。支持延迟的库仍会列出 portable_dsp_wav_delay。

```json
{"name":"portable_dsp_wav_low_pass","arguments":{"source":"filter-input.wav","destination":"filtered.wav","cutoffHz":12000,"blockFrames":2}}
```

将示例输入放入服务器的音频目录。结果包含输出文件名及其帧数。

<a id="measure-peak-and-rms-changes-after-a-low-pass"></a>
#### 测量低通滤波后的峰值和 RMS 变化

为双会话 MCP 客户端指定 --cutoff-hz，即可滤波并比较两个文件中相同的帧范围。客户端将输出 WAV 文件名传给现有的峰值和 RMS 工具，并使用指定的检查窗口大小。

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio filter-input.wav measured-filter.wav --cutoff-hz 12000 --frames-per-window 2
```

示例返回生成文件的信息和比较对象。下表为保留六位小数的左声道测量值，右声道全程静音。

```text
File frames    Peak before    Peak after    RMS before    RMS after
0–1            0.999969       0.732025      0.707085      0.535878
2              1.000000       0.679504      1.000000      0.679504
```

<a id="apply-a-normalized-biquad-to-a-float32-stream"></a>
## 将归一化双二阶滤波器应用于 Float32 流

已有五个归一化系数并需要二阶滤波时使用 Biquad。假设 a0 为 1，按 b0、b1、b2、a1、a2 的顺序传入。滤波器减去两个反馈项，各声道的历史初始为零。

分母极点必须严格位于单位圆内。例如，a1 = 1、a2 = 1e-16 有效。若 a1 = 1、a2 = 0，位于 −1 的极点会使准备失败。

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

准备时检查所有系数是否有限以及分母是否稳定，并在音频回调之外分配历史缓冲区与工作缓冲区。递推以 binary64 保存历史，在整个块验证完成后才写入 Float32 采样。输入非有限值或结果超出 Float32 有限范围时，拒绝此块并保留原始采样和历史。

同一实例支持交错和逐声道缓冲区。连续的音频块复用同一实例，要清零历史时在音频回调之外调用 reset。

<a name="standalone-fir"></a>

<a id="apply-a-fixed-impulse-response-in-a-c-application"></a>
## 在 C++ 应用中应用固定脉冲响应

使用 Fir 对 Float32 音频应用测量或设计的脉冲响应。按采样延迟递增顺序提供有限卷积核。准备阶段复制卷积核，并分配每声道的历史和临时缓冲区。各声道共用卷积核，历史相互独立。

![单位脉冲在连续帧中输出 0.5、0.25 和 −0.125。](../../../../images/workshop/zh/inline-fir-impulse.svg)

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

应用补充尾部静音以取得最后一个输入采样后的响应。可以向同一处理流传入交错或平面块。失败的块保留采样及历史。累加采用 binary64 并按抽头升序进行。处理时间随系数和声道数量增长。

[使用已安装库的示例](../../../../../sdk/portable-dsp/examples/standalone/main.cpp)

<a name="stereo-compression"></a>

<a id="compress-stereo-audio-in-a-standalone-c-application"></a>
## 在独立 C++ 应用中压缩立体声音频

链接 PortableDSP::portable_dsp 并包含 portable_dsp/compressor.hpp。独立立体声示例传入两帧 Float32 采样，并以自身音频输入作为联动压缩器的检测信号。在 0 dBFS 阈值和 2:1 压缩比下，输入 (4, −2) 变为 (2, −1)。

![立体声输入中较大的振幅决定两个声道的共享增益。](../../../../../sdk/portable-dsp/examples/standalone/linked-compressor.svg)

CompressorSettings 中 threshold_db 和 makeup_db 的范围为 −120 至 24 dB、ratio 为 1 至 1000、knee_db 为 0 至 48 dB，attack_frames 和 release_frames 为 0 至 16777216。时间以传给 prepare 的采样率所对应的帧计数。时间为零时会立即更新包络。

请在音频回调之外调用 prepare。处理支持交错或分声道的 Float32 缓冲区，且无需分配内存。联动检测包络会保留到下一次调用。reset 清除包络。处理失败时，整个块的输出和包络保持原样。C++ 示例采用固定设置与内部输入检测。

在使用已安装库构建的示例中运行 portable_dsp_stereo_compressor 目标。 [示例源代码](../../../../../sdk/portable-dsp/examples/standalone/compress_stereo.cpp) · [公共头文件](../../../../../sdk/portable-dsp/include/portable_dsp/compressor.hpp)

<a id="standalone-sidechain"></a>

<a id="duck-program-audio-from-a-separate-sidechain"></a>
### 用独立侧链衰减主信号

人声或底鼓可以压低音乐，检测信号与音乐分开。向检测输入提供与主信号同采样率的单声道或立体声 Float32。检测输入每帧的最大绝对采样值为主信号所有声道计算同一个增益。

```mermaid
flowchart LR
    Program["音乐"] --> Apply["对音乐应用增益"]
    Key["人声或底鼓"] --> Detector["联动峰值和增益"] --> Apply
    Apply --> Out["衰减后的音乐"]
```

```cpp
bool process_sidechain(float* interleaved, std::size_t frames,
                       const float* detector, std::size_t detector_channels) noexcept;
```

按主信号的声道数与最大块长初始化压缩器。两个缓冲区相互独立，帧数相同，并按各自的声道数交错排列。检测信号只读。起音和释放状态在跨块期间以及在内置检测和外部检测之间切换时连续。无效块会保留音频和包络状态。准备后处理无需分配内存。

使用已安装的库构建并运行 `portable_dsp_sidechain`。压缩比 2:1、阈值约 −12.04 dBFS 时，一个单声道脉冲使对应立体声帧从 (0.5, −0.25) 变为 (0.25, −0.125)。本预览通过独立 C++ 接口提供侧链。 [C++](../../../../../sdk/portable-dsp/examples/standalone/duck_stereo.cpp) · [API](../../../../../sdk/portable-dsp/include/portable_dsp/compressor.hpp)

<a id="standalone-planar-sidechain"></a>

<a id="use-channel-separated-sidechain-buffers"></a>
#### 使用分声道侧链缓冲区

如果宿主为每个声道提供单独缓冲区，请传入主信号的输入和输出平面，以及单声道或立体声检测平面。所有平面的帧数应一致。

```cpp
bool process_sidechain_planar(const float* const* inputs, float* const* outputs,
                              std::size_t frames, std::size_t channels,
                              const float* const* detector, std::size_t detector_channels) noexcept;
```

各声道输出可以复用同声道输入或使用单独缓冲区。检测平面须与所有输出分离，原地处理时也如此。输出独立时，检测信号可复用只读的主信号输入。交错处理与分声道处理可以连续使用同一个已初始化的压缩器，并延续包络状态。

运行已安装库的示例 `portable_dsp_sidechain --planar`。左声道使用独立的输出缓冲区，右声道原地处理，衰减量与交错示例一致。

<a name="standalone-hard-clip"></a>

<a id="hard-clip-a-wet-signal"></a>
### 对湿信号做硬削波

`process_hard_clip` 将湿路乘以 `drive`，限制到 ±`ceiling`，再按 `mix` 与原始采样混合。drive 为 0–64，ceiling 大于 0 且不超过 16，mix 为 0–1。混入原始信号时，混合输出可以超过湿路上限。安装后的 C++ 示例使用 drive 2、ceiling 0.5 和 mix 0.5，输入 ±1 变为 ±0.75，输入 ±0.25 变为 ±0.375。如果任何采样不是有限值，交错及平面接口都会在改写前拒绝整个块。 [C++ API](../../../../../sdk/portable-dsp/include/portable_dsp/hard_clip.hpp) · [C++ example](../../../../../sdk/portable-dsp/examples/standalone/clip_stereo.cpp)

在 C 中调用 `portable_dsp_c_process_hard_clip`，传入 Float32 采样数、drive、ceiling 和 mix。参数无效或采样含非有限值时返回 `PORTABLE_DSP_C_INVALID_ARGUMENT`，缓冲区保持原样。此函数是 ABI 1 的新增入口。请将新调用方链接到包含该声明的共享库。 [C](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

在 Python 中，可将连续、可写的 Float32 缓冲区传给 `HardClip(library_path).apply(samples, drive=2, ceiling=0.5, mix=0.5)`。若共享库早于此可选 C 函数，构造效果器时会抛出 `RuntimeError`。示例打印与安装后的 C++ 示例相同的三组立体声采样。 [Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_hard_clip.py)

<a name="standalone-hard-clip-wav"></a>

CLI 读取单声道或立体声 PCM16 WAV，调用已安装的 C 效果器，输出时长相同的新 WAV。`--describe` 显示输入与结果模式。在湿路上限为 0.5 且混合比例为 0.5 的测试中，满幅立体声输入处理为 PCM16 值 ±24576。 [WAV CLI](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_hard_clip_wav.py)

```sh
python examples/c-api/portable_dsp_hard_clip_wav.py --describe
python examples/c-api/portable_dsp_hard_clip_wav.py /path/to/libportable_dsp_c.so input.wav clipped.wav --drive 2 --ceiling 0.5 --mix 0.5
```

硬削波和 tanh 饱和的 CLI 与 MCP 均支持单声道或立体声紧凑 PCM24。Python 3.12 或更高版本还支持 WAVE_FORMAT_EXTENSIBLE，其中 32 位容器包含 24 个有效位，低位填充为零。两种输入都保留原始帧数并输出紧凑 PCM24。结果含 `sampleBits: 24`，扩展格式输入还会返回 `sourceContainerBits: 32`。

<a name="standalone-hard-clip-over-mcp"></a>

安装的共享库导出该效果时，本地 MCP 适配器会公布 `portable_dsp_wav_hard_clip`。请使用已配置音频目录中的文件名。工具返回新文件名、输入和输出帧数，以及所用的 drive、ceiling 和 mix。

```json
{"name":"portable_dsp_wav_hard_clip","arguments":{"source":"input.wav","destination":"clipped.wav","drive":2,"ceiling":0.5,"mix":0.5}}
```

<a name="compare-standalone-hard-clip"></a>

应用可将结果交给独立 WAV 检查器，对齐窗口后比较峰值和 RMS。立体声测试的前两帧中，左声道峰值从 1.0 降至 0.75，RMS 从约 0.79057 降至 0.63738。输入包含三帧时，结果包括一个两帧窗口及最后一个单帧窗口。

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py LIBRARY examples/standalone/wav_gain_mcp.py \
  WAV_TOOL audio-directory input.wav clipped.wav --hard-clip 2 0.5 0.5 --frames-per-window 2
```

<a name="standalone-tanh-saturation"></a>

<a id="apply-tanh-saturation"></a>
### 应用 tanh 饱和

`process_tanh_saturation` 先将输入乘以 `drive`，用 `ceiling * tanh(driven / ceiling)` 计算湿路，再按 `mix` 与原始信号混合。各参数的范围与硬削波相同。在安装后的 C++ 示例中，drive 为 2、ceiling 为 0.5、mix 为 0.5 时，输入 ±0.25 得到约 ±0.3153985。平面接口采用同一曲线，并在写入前验证全部采样。 [C++ API](../../../../../sdk/portable-dsp/include/portable_dsp/tanh_saturator.hpp) · [C++ example](../../../../../sdk/portable-dsp/examples/standalone/saturate_stereo.cpp)

C 的 Float32 缓冲区可调用 `portable_dsp_c_process_tanh_saturation`。参数范围和拒绝不合法输入的规则与硬削波相同。这是 ABI 1 的新增入口，安装后的 C 示例可验证其行为。 [C](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

独立 Python 应用可调用 `TanhSaturator(library_path).apply(samples, drive=2, ceiling=0.5, mix=0.5)`。Float32 缓冲区规则与 `HardClip` 相同。如果 ABI 1 共享库早于 tanh 函数的加入，构造此效果器时会报告可选函数缺失。 [Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_tanh_saturator.py)

<a name="standalone-tanh-saturation-wav"></a>

tanh CLI 可将同一效果应用于单声道或立体声 PCM16 WAV。描述器将所需原生功能标记为 `tanh-saturation`。当 drive 为 2、ceiling 为 0.5、mix 为 0.5 时，PCM16 输入 ±8192 变为 ±10335。 [WAV CLI](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_tanh_wav.py)

```sh
python examples/c-api/portable_dsp_tanh_wav.py --describe
python examples/c-api/portable_dsp_tanh_wav.py /path/to/libportable_dsp_c.so input.wav saturated.wav --drive 2 --ceiling 0.5 --mix 0.5
```

<a name="standalone-tanh-saturation-over-mcp"></a>

已安装的共享库导出 tanh 函数时，本地 MCP 适配器会列出 `portable_dsp_wav_tanh_saturation`。工具返回生成的 WAV 文件名、应用的参数以及输入和输出帧数。

```json
{"name":"portable_dsp_wav_tanh_saturation","arguments":{"source":"input.wav","destination":"saturated.wav","drive":2,"ceiling":0.5,"mix":0.5}}
```

<a name="compare-standalone-tanh-saturation"></a>


在独立检查连接中使用 `--tanh-saturation 2 0.5 0.5 --frames-per-window 2`，可测量处理前后的峰值和 RMS。对硬削波测试使用的同一段三帧立体声输入，tanh 输出前两帧的左声道峰值约为 0.74985，RMS 约为 0.63378。

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py LIBRARY examples/standalone/wav_gain_mcp.py \
  WAV_TOOL audio-directory input.wav saturated.wav --tanh-saturation 2 0.5 0.5 --frames-per-window 2
```

<a name="measured-saturation-curves"></a>

<a id="measured-transfer-curves"></a>
#### 实测传输曲线

用已安装的 Float32 库测量 −1 至 +1 的 257 个输入点。输入为 0.25 时，硬削波输出 0.375，tanh 输出约 0.3153985。灰色虚线表示原始信号。

![硬削波、tanh 与原始信号的实测输入输出曲线](../../../../../sdk/portable-dsp/examples/c-api/figures/saturation-curves.svg)

```sh
python examples/c-api/measure_saturation_curves.py /path/to/libportable_dsp_c.so saturation-curves.svg
```

<a name="sample-peak-limiter"></a>

<a id="limit-sample-peaks-in-a-standalone-c-application"></a>
## 在独立 C++ 应用中限制采样峰值

`SamplePeakLimiter` 以每帧绝对值最大的样本为准，对所有声道施加相同的增益。衰减从当前帧开始。输入峰值下降时，增益在后续帧逐步恢复至 1。上限适用于输出的 Float32 样本。

`ceiling_db` 范围为 −120 到 0 dBFS，`release_frames` 范围为 0 到 16777216 帧。释放为 0 时，下一帧上限允许即恢复增益。`prepare` 设置声道数和最大块大小，`reset` 将增益重置到 1。交错与分声道处理都不分配内存。块被拒绝时，缓冲区和增益保持原样。

从链接到已安装库的示例构建中运行 `portable_dsp_stereo_limiter`。上限为 0 dBFS、释放为两帧时，(2, −4) 变为 (0.5, −1)，随后 (0.25, −0.5) 约变为 (0.136276, −0.272551)。 [示例源代码](../../../../../sdk/portable-dsp/examples/standalone/limit_stereo.cpp) · [公共头文件](../../../../../sdk/portable-dsp/include/portable_dsp/sample_peak_limiter.hpp)

<a name="standalone-limiter-lookahead"></a>

<a id="limit-sample-peaks-with-lookahead"></a>
### 使用前瞻限制采样峰值

初始化时调用 `prepare_lookahead(spec, settings, lookahead_frames, max_history_bytes)`。前瞻范围为 1 到 16,777,216 帧，字节预算覆盖延迟样本和峰值队列。处理器根据输出帧及其前瞻窗口的峰值，为所有声道应用同一增益。每个块输出的帧数与输入相同，输出开头有 `latency_frames()` 帧静音。

输入结束后，用足以容纳指定帧数和所有声道的交错缓冲区调用 `drain(interleaved, capacity_frames, written)`，直到写入零帧。如果处理过输入，排出的总帧数等于延迟帧数。去掉开头的静音即可恢复输入时长。开始新的音频流前调用 `reset()`。处理和排出均不分配内存。前瞻 API 可在 C++ 中使用。

在使用已安装库构建的示例中运行 `portable_dsp_stereo_limiter --lookahead`。前瞻两帧时，立体声输出如下。

```text
process  (0, 0)  (0, 0)  (0.125, 0.0625)
drain    (0.125, -0.0625)  (1, 0.5)
```

[示例源码](../../../../../sdk/portable-dsp/examples/standalone/limit_stereo.cpp)

<a name="chain-planar-effects-in-standalone-c"></a>

### 在独立 C++ 中串联分声道效果

使用已安装库的 C++ 示例依次将宿主拥有的左右 Float32 缓冲区传给 `OnePoleLowPass` 和 `SamplePeakLimiter`。两个处理器为 48 kHz 音频准备一次并原地处理同一组声道缓冲区。输入结束后从限幅器排出已滤波的剩余样本，移除开头两帧延迟以保持输入时长。

```sh
ctest --test-dir example-build -C Release -R '^portable_dsp_planar_effect_chain$' -V
```

测试将 1、2、3、5、8 帧分块处理的 Float32 样本与单块交错处理结果核对，并覆盖空输入与单帧输入。七帧片段的线性样本峰值为 1.0。 [示例源码](../../../../../sdk/portable-dsp/examples/standalone/filter_and_limit_stereo.cpp)

<a name="inspect-c-preparation-parameters"></a>

### 查询 C++ 准备参数

可在准备音频流之前读取参数描述，用于标注控件和检查数值范围。每个描述提供 ID、单位、带类型的上下界及是否包含边界。处理器准备时使用同一组边界。

```cpp
const auto cutoff = portable_dsp::OnePoleLowPass::cutoff_parameter(48000.0);
const auto ceiling = portable_dsp::SamplePeakLimiter::ceiling_parameter();
const auto release = portable_dsp::SamplePeakLimiter::release_parameter();
const auto lookahead = portable_dsp::SamplePeakLimiter::lookahead_parameter();
const bool supported_cutoff = cutoff && cutoff->contains(12000.0);
```

如果采样率的一半不是正的有限值，截止频率查询返回 `std::nullopt`。在 48 kHz 下，截止频率须大于 0 且小于 24 kHz。限幅器上限为 −120 至 0 dBFS，释放为 0 至 16,777,216 帧，前瞻为 1 至 16,777,216 帧，这三个范围均包含边界。`prepare` 或 `prepare_lookahead` 还会检查音频流配置以及适用的历史数据内存限额。 [参数描述头文件](../../../../../sdk/portable-dsp/include/portable_dsp/parameter_descriptor.hpp)

独立示例也可在准备音频流之前打印原生宿主的控件范围。采样率为 44.1 kHz 时，截止频率大于 0 且小于 22,050 Hz。圆括号表示不含边界，方括号表示包含边界。改变采样率会相应改变截止频率范围。

```text
portable_dsp_planar_effect_chain --parameters 44100
cutoffHz (0, 22050) Hz
ceilingDb [-120, 0] dBFS
releaseFrames [0, 16777216] frames
lookaheadFrames [1, 16777216] frames
```

宿主可调用 `SamplePeakLimiter::max_lookahead_frames(spec, max_history_bytes)`，根据所选音频流和历史缓冲预算限制前瞻控件。返回值是可设置的最大前瞻帧数；流配置或预算无法支持正前瞻时返回 0。查询无需分配内存。`prepare_lookahead` 使用同一上限，并在准备所选设置时分配历史缓冲区。

```cpp
const portable_dsp::ProcessSpec spec{48000, 64, 2};
const auto maximum = portable_dsp::SamplePeakLimiter::max_lookahead_frames(spec, 1024);
```

<a name="standalone-sine-voice"></a>

<a id="render-a-standalone-sine-instrument-voice"></a>
### 用独立正弦音源渲染音符

`SineVoice` 根据音符事件写入交错 Float32 音频。`prepare` 设置采样率、最大块大小、声道数、起音和释放帧数。发音事件包含块内帧位置、音符 ID、频率（Hz）和线性增益。相同 ID 的释放事件开始释放，频率和增益填写为零。

同一帧的事件按提供顺序执行。发音过程中有新音符时保持相位与当前包络并切换频率。振幅降为零后再发音时从零相位开始。处理期间不分配内存。无效事件会拒绝整个块。调用 `reset` 停止发音并清除状态。

使用已安装库运行示例，在 48 kHz 下生成 12 kHz 正弦波的八个立体声帧。起音和释放均为四帧，两声道相同，可逐个检查样本。

```text
portable_dsp_sine_voice
[0, 0.5, 0, -1, 0, 0.5, 0, 0]
```

[音源示例源码](../../../../../sdk/portable-dsp/examples/standalone/play_sine_voice.cpp)

<a name="standalone-sine-note-gain"></a>

<a id="change-a-held-notes-gain-at-a-sample-frame"></a>
### 调整持续发音的音符增益

向 `SineVoiceEventKind::note_gain` 传入持续发音的音符 ID、频率 0 和 [0, 1] 内的线性增益。增益在指定帧生效，同时结束起音阶段并保持振荡器相位。释音从新的电平开始。`portable_dsp_sine_voice --note-gain` 示例在第 1 帧获得 0.25，第 5 帧获得 0.125。 [C++](../../../../../sdk/portable-dsp/examples/standalone/play_sine_voice.cpp)

```cpp
{1, portable_dsp::SineVoiceEventKind::note_gain, 1, 0, 0.25f}
```


<a name="standalone-sine-note-frequency"></a>

<a id="retune-a-held-note"></a>
### 改变持续音符的频率

用 `SineVoiceEventKind::note_frequency` 提供音符 ID、大于零且低于奈奎斯特频率的目标频率，并令 `linear_gain` 为零。振荡器相位和振幅包络连续。音色池只改变匹配 ID 的持续音。

```cpp
{1, portable_dsp::SineVoiceEventKind::note_frequency, 1, 6000, 0}
```

运行安装的 C++ 示例 `portable_dsp_sine_voice --note-frequency`。在 48 kHz 下，频率在第 1 帧从 12000 Hz 变为 6000 Hz。左右声道第 1、2、5 帧分别为 0.500、0.530、−0.500。 [C++](../../../../../sdk/portable-dsp/examples/standalone/play_sine_voice.cpp)

<a name="standalone-sine-planar"></a>

<a id="render-an-instrument-to-separate-channels"></a>
#### 将音源输出到分离声道

用 `process_planar(outputs, frames, channels, events, event_count)` 写入各声道独立的 Float32 缓冲区。每个缓冲区须容纳 `frames` 个互不重叠的样本。切换 `process` 和 `process_planar` 时相位、音符门控与包络保持连续。运行 `portable_dsp_sine_voice --planar` 会输出相同的八帧。

<a id="apply-gain-to-a-wav-file"></a>
<a name="mix-a-voice-with-delay"></a>

<a id="mix-the-direct-sound-with-a-delayed-send"></a>
#### 混合直通音源与延迟发送

宿主将 `SineVoice` 渲染到立体声缓冲区，再分成两路。直通路径的增益为 0.5，另一路用 `Delay` 延迟 2 帧并应用 0.25 增益，最后由宿主叠加。将 8 帧作为一块处理，或分成 3、3、2 帧处理，所得采样完全一致。第 7 帧的延迟路径在每个声道仍输出 0.125。

```mermaid
flowchart LR
    Voice[SineVoice] --> Dry["× 0.5"]
    Voice --> Delay["2-frame delay"] --> Wet["× 0.25"]
    Dry --> Mix["Stereo sum"]
    Wet --> Mix
```

`./example-build/portable_dsp_voice_delay` [独立 C++ 示例源码](../../../../../sdk/portable-dsp/examples/standalone/mix_voice_delay.cpp)

<a name="mix-three-instrument-voices"></a>

<a id="mix-three-voices-and-release-each-note-separately"></a>
#### 混合三个声部并分别释放音符

示例为 C、E、G 各准备一个 `SineVoice` 实例和独立音符 ID。宿主将每个 note-off 发送给相应声部，再叠加三路立体声输出。E 先结束，C 和 G 继续发声。测试分别一次处理 128 帧和按 17 帧分块，比较完整输出并与各正弦波及包络的计算结果核对。

同一示例还会将排序后的事件交给 `SineVoicePool`，分别一次处理 128 帧、按 8 帧分块和按 17 帧分块。宿主用事件位置减去当前块的起始位置。恰好落在块结束位置的事件归入下一块，偏移为零。三次输出均与独立声部混音逐样本一致。

![128 帧内分别触发和释放的三个声部](../../../../../sdk/portable-dsp/examples/standalone/three-voice-timeline.svg)

`./example-build/portable_dsp_chord` [独立 C++ 源码](../../../../../sdk/portable-dsp/examples/standalone/play_chord.cpp)

若要试听示例，请指定一个尚未使用的路径并运行 `./example-build/portable_dsp_chord --output chord.wav`。C++ 程序会将 C、E、G 渲染为 48 kHz 立体声 PCM16 WAV，并保留一小段结尾静音。已有文件会保留。

在输出路径后添加 `--sample-bits 24`，即可写入每个样本占 3 字节的 PCM24。两种位深使用相同的音符事件、包络和 49,152 个立体声帧。`--sample-bits 16` 生成与默认设置相同的输出。

要与已安装的 C ABI 比较两种位深，请将构建好的和弦程序、Python 渲染器和共享库传给 `test_chord_wav.py`。C ABI 每次处理 257 帧。测试检查各立体声帧的差值是否在一个量化级以内。

```sh
python examples/standalone/test_chord_wav.py "$chord" --c-abi examples/c-api/portable_dsp_sine_voice_wav.py "$library"
```

要试听逐音符演奏表情，请运行 `portable_dsp_chord --expression --output expression.wav --sample-bits 24`。C4 和 G4 持续发声时，E4 在第 8192 帧将线性增益从 0.25 降至 0.125，并在第 8224 帧升至 F4，相位和包络保持连续。两个事件分别落在 C++ 和 C ABI 不同的块边界上。

<a name="sine-voice-pool"></a>

<a id="allocate-voices-by-note-id"></a>
#### 按音符 ID 分配声部

`SineVoicePool` 初始化时接收最大声部数、每块事件数和内存预算。新 ID 使用第一个空闲声部，重复 ID 会重新触发同一个声部。note-off 后，声部在释放结束前保持占用。默认情况下，没有空闲声部时，整个输入块会被拒绝，输出和声部原有状态均得以保留。交错与分离声道接口共享状态。

实时播放可选择 `SineVoiceLimitBehavior::drop_note_on`。该模式只跳过此时无法分配空闲声部的新 note-on，继续执行其他有效事件，并通过 `dropped_note_ons()` 报告跳过数量。C ABI 保持整块拒绝。

使用 `SineVoiceEventKind::note_choke` 可在指定采样帧立即停止正在发声或释放中的音符。填写音符 ID，并将频率和增益设为零。声部池中，同一帧的后续事件可以复用空出的声部。此事件可通过独立 C++ API 使用。

```cpp
portable_dsp::SineVoicePool pool;
if (!pool.prepare({48000, 128, 2}, {{8, 16}, 3, 6, 4096})) return 1;
```

[C++ API](../../../../../sdk/portable-dsp/include/portable_dsp/sine_voice_pool.hpp)

## 为 WAV 文件应用增益

构建独立示例也会生成 `portable_dsp_wav_gain`。请指定源 WAV、尚未使用的输出路径和线性增益。增益 `0.5` 会将样本振幅减半。

```sh
./example-build/portable_dsp_wav_gain input.wav output.wav 0.5
```

工具支持单声道和立体声的 PCM16 或三字节 PCM24 RIFF WAVE，并保留位深、采样率和声道数。PCM24 的结果包含 `sampleBits: 24`。输出文件包含处理后的音频和标准 PCM 头。标记和元数据等附加块会被省略。输出路径必须未被占用。

独立 WAV 工具的各项操作支持传统整数 PCM，以及有效位数和存储位宽同为 16 或 24 位的 `WAVE_FORMAT_EXTENSIBLE` 整数 PCM。声道掩码须为前方中央单声道（`0x4`）或前方左右立体声（`0x3`）。输出使用传统 PCM 文件头。其他声道布局返回 `unsupported_wave`。 [Microsoft WAVEFORMATEXTENSIBLE 文档](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/ksmedia/ns-ksmedia-waveformatextensible)

对于存储宽度为 32 位、有效位深为 24 位的 WAVE_FORMAT_EXTENSIBLE，`--inspect` 测量有效样本，`--extract` 将选定帧复制为紧凑 PCM24。增益命令和 MCP 工具 `portable_dsp_wav_gain` 可直接读取这种输入，输出紧凑 PCM24，并保留原采样率、声道数和帧数。这些操作返回 `sampleBits: 24` 和 `sourceContainerBits: 32`。读取的每个样本的低字节都须为零。

独立 WAV 工具均可在各自支持的声道布局下接受这种 32 位容器中的 24 位有效数据。PCM24 输出采用紧凑格式。在 MCP 中，通过 `_meta["io.github.yoh-nak/portable-dsp-audio"].input.inputOnlyEncodings` 查看仅输入的格式，通过 `output` 查看输出格式。只用 WAV 串联处理时，先运行 `--trim input.wav trimmed.wav 0`，再将输出放入 MCP 服务器的音频目录，依次调用 `portable_dsp_wav_remove_dc_offset`、`portable_dsp_wav_gain` 和 `portable_dsp_wav_inspect`。将上一步的 `artifact.name` 作为下一步的 `source`。

成功时会向标准输出写入一个 JSON 对象。在此示例中，48 kHz 的一个立体声帧从 (8192, -4096) 变为 (4096, -2048)。

```json
{"operation":"gain","resultVersion":1,"linearGain":0.5,"sampleRateHz":48000,"channels":2,"frames":1,"clippedSamples":0}
```

`linearGain` 是有限的非负 float32 值。用 float32 相乘后，样本舍入到最接近的整数，恰好在中间时向远离零的方向舍入。超出输入位深范围的值被限制到边界，并计入 `clippedSamples`。PCM24 边界为 −8,388,608 和 +8,388,607。错误写入标准错误流，退出码为非零。如果安装了 Python 3，CTest 会使用独立的 WAV 读写实现验证输出字节和 JSON。

在提供文件之前，可运行以下命令查询处理操作。JSON 描述包含描述版本、结果版本、支持的音频格式和声道数，以及增益参数的单位、数值表示和范围。

```sh
./example-build/portable_dsp_wav_gain --describe
```

<a id="call-the-wav-tool-from-python"></a>
### 从 Python 调用 WAV 工具

示例客户端使用 Python 标准库查询可执行文件的能力，并将其作为子进程运行。查询能力和处理音频时，请传入同一个可执行文件路径。

```sh
python examples/standalone/wav_gain_client.py ./example-build/portable_dsp_wav_gain describe
python examples/standalone/wav_gain_client.py ./example-build/portable_dsp_wav_gain render input.wav output.wav 0.5
```

原生命令可在位置参数之前启用可选的错误模式。启用后，失败时会向标准错误流输出一个 JSON 对象，标准输出保持为空。能力描述中包含错误格式的版本。直接调用时若省略该选项，则仍显示供人阅读的错误消息。Python 客户端处理音频时会使用 JSON 模式并转发版本和代码。

```sh
./example-build/portable_dsp_wav_gain --json-errors input.wav output.wav 0.5
```

| 错误代码 | 含义 |
| --- | --- |
| `usage`, `invalid_gain` | 缺少必填参数，或增益值无效。 |
| `input_open`, `invalid_wave`, `unsupported_wave` | 无法打开输入、输入格式有误，或其编码或声道数不受支持。 |
| `output_open`, `output_write` | 无法创建新文件，或写入失败。 |
| `processing_failed`, `internal_error` | 音频处理失败，或可执行文件遇到了意外错误。 |
| `backend_unavailable`, `backend_failed`, `incompatible_descriptor`, `invalid_backend_response` | Python 客户端无法启动可执行文件、收到非结构化的错误，或无法使用其能力描述或结果。 |

<a id="use-the-local-json-tool"></a>
### 使用本地 JSON 工具

启动适配器时传入 WAV 可执行文件及现有音频目录。适配器从标准输入读取一条 UTF-8 JSON 请求，并向标准输出写入一条 JSON 响应。启动时选定音频目录，请求使用此目录内的 WAV 文件名。

```sh
python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain ./audio < request.json
```

```powershell
Get-Content -Raw request.json | python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain.exe ./audio
```

在命令行中用 `compare` 指定两个 WAV 文件名，即可比较对齐的窗口。可同时指定 `--start-frame` 和 `--frame-count` 来限定测量范围。`--include-rms` 添加整段 RMS，`--include-window-rms` 添加逐窗口 RMS。命令返回与 JSON `compare` 请求相同的结果。可在同一命令位置使用 `describe-comparison` 查询支持的功能。

```sh
python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain ./audio compare before.wav after.wav --frames-per-window 1024 --include-rms
```

范围较长时，`compare` 按窗口数上限分批测量，返回一份保留原始帧位置及末尾较短窗口的结果。整段 RMS 来自对完整选定范围的测量。通过标准输入发送的 JSON 请求适用工具公布的单次窗口数上限。

分批比较时，CLI 会在整段测量后和每批结束后核对两个输入文件的标识、大小和时间戳。若检测到变化，返回 `input_changed`，并省略测量结果。

用 `--summary-only` 获取选定范围内各声道的峰值、RMS 及其差值。命令返回 `comparePeaksSummary` 结果，省去窗口列表。省略帧范围时比较完整文件。

```sh
python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain ./audio compare before.wav after.wav --summary-only
```

本地 JSON 客户端使用 `describe_comparison_summary` 查询摘要功能，并通过 `compare_summary` 执行。本地 MCP 客户端可发现并调用 `portable_dsp_wav_compare_summary`。两者都接收 `before` 和 `after` 文件名，可选地同时指定 `startFrame` 和 `frameCount`。

```json
{"method":"compare_summary","arguments":{"before":"before.wav","after":"after.wav"}}
```

使用此请求查询工具名称、输入架构、受支持的音频格式以及结果和错误格式的版本。

```json
{"method":"describe"}
```

使用此请求读取现有 WAV，并在同一目录创建一个新的 WAV。

```json
{"method":"render","arguments":{"source":"input.wav","destination":"output.wav","linearGain":0.5}}
```

成功时，响应包含输出文件名、媒体类型和处理结果。失败时，响应包含错误格式版本和代码，进程以状态码 1 退出。绝对路径、父目录路径、设备名称和符号链接会被拒绝。请使用由调用方控制的音频目录。

<a id="connect-a-local-mcp-client"></a>
### 连接本地 MCP 客户端

可选适配器通过 Model Context Protocol（MCP）的 stdio 提供同一个 WAV 增益工具。请在独立的 Python 3.12 环境中安装固定版本的 MCP Python SDK 及其依赖。

```sh
python -m pip install --only-binary=:all: -r examples/standalone/requirements-mcp.txt
```

在 MCP 客户端中使用以下命令及参数启动服务器。请提供 WAV 可执行文件和现有的音频目录。相对路径以客户端的启动目录为基准。

```sh
python examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio
```

客户端通过 MCP 的工具列表发现 WAV 增益工具及其输入架构。调用后会返回输出 WAV 的文件名、媒体类型和处理结果。失败时返回相同的版本化错误代码，并设置 MCP 错误标志。音频文件保存在所选的本地目录。

两个 WAV 工具都在 MCP 工具列表中发布成功结果的架构。客户端可以据此验证结果版本、音频字段，以及测量值或输出文件信息。

对已构建的可执行文件运行此测试，通过独立的 stdio 客户端验证初始化、工具发现、音频处理和错误。

```sh
python -B examples/standalone/test_wav_gain_mcp.py ./example-build/portable_dsp_wav_gain
```

<a id="measure-peak-and-rms-in-a-wav-file"></a>
### 测量 WAV 的峰值和均方根

分析工具接受单声道或立体声 RIFF WAVE 整数 PCM。结果按文件中的声道顺序提供采样率、帧数、峰值和 RMS。PCM16 样本除以 32,768，三字节 PCM24 样本除以 8,388,608。空文件的峰值和 RMS 均为零。

读取三字节 PCM24 时，`--inspect` 和 `portable_dsp_wav_inspect` 的结果包含 `sampleBits: 24`。−8,388,608 的线性绝对幅度为 1，+8,388,607 的幅度为 1 − 2⁻²³。区间和窗口采用相同的尺度。对齐比较可同时使用 PCM16 和 PCM24。增益、峰值归一化、淡入淡出、首尾裁剪、片段提取、时间倒序、首尾添加静音、拼接、声道选取、混合为单声道、立体声合并、极性反转和直流偏移校正也支持 PCM24。PCM16 端点计数要求 PCM16 输入。

```sh
./example-build/portable_dsp_wav_gain --inspect recording24.wav --frames-per-window 2400 --include-window-rms
```

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav
```

这是 48 kHz、四帧立体声参考样本的结果。命令读取源文件并将测量值写入标准输出。

```json
{"operation":"inspect","resultVersion":1,"sampleRateHz":48000,"channels":2,"frames":4,"levels":[{"peakLinear":0.5,"rmsLinear":0.3535533905932738},{"peakLinear":1,"rmsLinear":0.5}]}
```

通过本地 JSON 工具发送分析请求，输入为配置的音频目录内的 WAV。MCP 工具 `portable_dsp_wav_inspect` 接受相同的参数。

```json
{"method":"inspect","arguments":{"source":"input.wav"}}
```

要测量 WAV 的一部分，请指定从零开始编号的起始帧和帧数。示例测量第 4095 至 4097 帧。省略这两个值时，将按原有结果格式测量整个文件。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4095 3
```

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4095,"frameCount":3}}
```

通过 MCP 调用分析工具时，传入相同的三个参数。显式指定范围时，结果会同时给出起始帧、源文件的总帧数和实际测量的帧数。允许在文件末尾及之前指定零长度范围。超出源文件的范围将返回以下错误代码。

```json
{"errorVersion":1,"code":"invalid_frame_range"}
```

<a id="get-peaks-for-a-waveform-preview"></a>
### 获取波形预览的峰值

指定窗口包含的帧数，即可获得每个窗口的峰值数组。峰值按文件中的声道顺序排列。此例将五帧分为两个两帧窗口和一个单帧窗口。末尾的短窗口返回其实际长度。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4095 5 --frames-per-window 2
```

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4095,"frameCount":5,"framesPerWindow":2}}
```

MCP 分析工具接受相同的参数。以下是立体声参考 WAV 的窗口结果。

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

空范围返回空数组。每次响应最多包含 4096 个窗口。如果请求超过此限制，请使用更宽的窗口或更短的帧范围。省略窗口大小时，结果仍使用原有格式。

<a id="draw-the-waveform-preview"></a>
### 绘制波形预览

Python 示例读取分析结果并创建 SVG。每个柱形表示对应帧区间的绝对峰值。在此示例中，最后一个较短区间的宽度是前两个区间各自宽度的一半。在浏览器中打开 SVG 即可查看两个声道。

![第 4095 至 4099 帧的双声道峰值包络](../../../../../sdk/portable-dsp/examples/standalone/wav-preview-example.svg)

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4095 5 --frames-per-window 2 > inspection.json
python examples/standalone/wav_preview.py inspection.json preview.svg
```

```powershell
./example-build/portable_dsp_wav_gain.exe --inspect input.wav 4095 5 --frames-per-window 2 | Set-Content -Encoding utf8 inspection.json
python examples/standalone/wav_preview.py inspection.json preview.svg
```

以分析结果本身作为输入 JSON。如果使用 MCP 响应，请保存其结构化内容。为每个 SVG 指定一个尚未使用的输出路径。

<a id="compare-original-and-processed-waveforms"></a>
### 比较原始与处理后的波形

使用相同的帧范围和窗口大小分析原始 WAV 和处理后的 WAV。先传入原始分析 JSON，再通过比较选项传入处理后的分析 JSON。两个面板共用帧轴和线性振幅刻度。采样率和声道数也必须一致。

```sh
python examples/standalone/wav_preview.py before.json comparison.svg --compare after.json
```

示例展示应用 0.5 线性增益前后的同一组五帧。处理后的峰值柱形在相同帧位置的高度减半。

![应用一半线性增益前后的双声道峰值包络](../../../../../sdk/portable-dsp/examples/standalone/wav-preview-comparison.svg)

<a id="export-the-peak-differences-as-json"></a>
### 将峰值差导出为 JSON

使用同一对分析结果生成供程序读取的比较。输出包含采样率、声道数、帧范围和窗口宽度。每个窗口按声道顺序列出原始与处理后的线性峰值，并给出处理后峰值减去原始峰值得到的有符号差值。

```sh
python examples/standalone/wav_preview.py before.json comparison.json --compare after.json --format json
```

这是 0.5 线性增益参考示例的第一个窗口。负值表示峰值降低，正值表示升高。处理前后均为静音时，差值为零。

```json
{"startFrame":4095,"frames":2,"beforePeakLinear":[0.5,1],"afterPeakLinear":[0.25,0.5],"peakDeltaLinear":[-0.25,-0.5]}
```

本地 JSON 和 MCP 适配器也可以直接比较两个 WAV 文件。两个名称都指向所配置音频目录中的文件。请提供窗口大小，并可为两个文件指定相同的帧范围。比较会读取音频并返回 JSON 结果。

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","startFrame":4095,"frameCount":5,"framesPerWindow":2}}
```

在 MCP 中，将这些参数传给下方的工具。其输出架构描述了帧位置、各声道峰值和有符号差值。

```text
portable_dsp_wav_compare_peaks
```

只要任一输入含 24 个有效位，对比结果就包含 `beforeSampleBits` 和 `afterSampleBits`。对于以 32 位容器存储的 24 位 PCM，对应一侧还会报告 `beforeSourceContainerBits: 32` 或 `afterSourceContainerBits: 32`。处理后写成紧凑 PCM24 时，仍可识别使用过 32 位容器的输入。峰值和 RMS 以各文件自身的满幅值为基准，并使用相同的帧窗口。

<a id="include-the-change-in-rms-for-the-selected-range"></a>
### 比较所选范围内的均方根变化

请求 RMS 后会增加按声道顺序排列的数组，分别表示处理前的 RMS、处理后的 RMS 和有符号差值。RMS 按整个所选范围计算，差值使用与峰值相同的线性振幅单位。窗口数据和默认结果保持原有格式。

```sh
python examples/standalone/wav_preview.py before.json comparison-rms.json --compare after.json --format json --include-rms
```

使用本地 JSON 和 MCP 适配器时，在同一个比较请求中启用 RMS 选项。

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","startFrame":4095,"frameCount":5,"framesPerWindow":2,"includeRms":true}}
```

在线性增益为 0.5 的参考示例中，整个范围的左右声道测量值如下。

```json
{
  "beforeRmsLinear": [0.31622776601683794, 0.4472135954999579],
  "afterRmsLinear": [0.15811388300841897, 0.22360679774997896],
  "rmsDeltaLinear": [-0.15811388300841897, -0.22360679774997896]
}
```

<a id="compare-the-change-in-rms-across-successive-windows"></a>
### 比较连续窗口内的 RMS 变化

按窗口比较 RMS，可以查看录音中各位置的信号电平变化。两个 WAV 的采样率、声道数和检查区间必须一致。每个窗口都按文件声道顺序报告处理前、处理后以及处理后减去处理前的 RMS。

```text
Frames   Before PCM16     After PCM16     Before RMS      After RMS
0–1      8192, 0           8192, 8192     0.25 / sqrt(2)   0.25
2–3      16384, 0          8192, 8192     0.5 / sqrt(2)    0.25
4        0                    0           0                0
```

使用独立预览脚本时，以相同区间和窗口宽度检查两个文件，并在两次检查中开启窗口 RMS。脚本将比较结果写入 JSON。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav --frames-per-window 2 --include-window-rms > before.json
./example-build/portable_dsp_wav_gain --inspect output.wav --frames-per-window 2 --include-window-rms > after.json
python examples/standalone/wav_preview.py before.json delta.json --compare after.json --format json --include-window-rms
```

使用本地 JSON 或 MCP 时启用 includeWindowRms。可以同时启用 includeRms 以获取整个选定区间的数值。

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","framesPerWindow":2,"includeWindowRms":true}}
```

```json
{"beforeRmsLinear":[0.1767766952966369],"afterRmsLinear":[0.25],"rmsDeltaLinear":[0.0732233047033631]}
```

<a id="compare-a-selected-range-after-applying-gain"></a>
#### 比较应用增益后的选定区间

在本地 MCP 音频目录中创建一个立体声 WAV。示例将增益减半后比较最后五帧。最初五帧位于比较区间之外。

```python
import struct
import wave

with wave.open("gain-rms-stereo.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<2h", 1, -1) * 5
                       + struct.pack("<10h", 8192, -16384, -8192, 0, 16384, 0, 0, 8192, 1024, -1024))
```

通过 MCP 应用增益，再将返回的 WAV 文件名用于比较。在原文件和处理后的 WAV 中选择相同的源帧范围。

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

最后一个窗口仅有一帧。两个声道在该窗口中的 RMS 变化均为 −0.015625。

<a id="compare-midside-rms-across-aligned-windows"></a>
### 比较对齐窗口中的 Mid/Side RMS

比较各立体声窗口中混为单声道后保留的成分，以及左右声道的差值成分。Mid 为 (L + R) / 2，Side 为 (L − R) / 2。测量使用四舍五入为 PCM16 整数之前的线性振幅。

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

在本地 JSON 或 MCP 比较请求中启用 includeMidSideWindowRms。若先保存检查报告，请在检查两个 WAV 及比较 JSON 报告时都启用窗口 Mid/Side RMS 选项。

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

| 文件帧 | beforeMidSideRms | afterMidSideRms | midSideRmsDelta |
| --- | --- | --- | --- |
| 2–3 | `(0.25, 0)` | `(0, 0.25)` | `(-0.25, 0.25)` |
| 4–5 | `(0.125, 0.125)` | `(0.176777, 0.176777)` | `(0.051777, 0.051777)` |
| 6 | `(0, 0)` | `(1/65536, 65535/65536)` | `(1/65536, 65535/65536)` |

表中按 Mid、Side 顺序给出数值，第二行保留六位小数。JSON 用 midLinear 和 sideLinear 标记这两个值。带符号差值为处理后 RMS 减去处理前 RMS。静音立体声窗口的两项 RMS 都为零，单声道窗口的处理前、处理后和差值三项均为 null。

<a id="compare-midside-peaks-and-rms-together"></a>
#### 同时比较 Mid/Side 峰值与 RMS

使用相同的 WAV 比较每个窗口的最大绝对振幅及 RMS。第 4–5 帧中，处理后的信号仅在一帧的 Mid 和 Side 达到 0.25 的峰值。另一帧为静音，因此两个成分的 RMS 都约为 0.176777。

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

| 文件帧 | beforeMidSidePeak | afterMidSidePeak | midSidePeakDelta |
| --- | --- | --- | --- |
| 2–3 | `(0.25, 0)` | `(0, 0.25)` | `(-0.25, 0.25)` |
| 4–5 | `(0.125, 0.125)` | `(0.25, 0.25)` | `(0.125, 0.125)` |
| 6 | `(0, 0)` | `(1/65536, 65535/65536)` | `(1/65536, 65535/65536)` |

峰值和处理后减去处理前的差值都使用线性振幅，按 Mid、Side 顺序列出。单声道窗口的处理前峰值、处理后峰值和差值均为 null。

<a id="compare-stereo-similarity-across-aligned-windows"></a>
### 比较对齐窗口中的立体声相似度

比较两个 WAV 的同一帧范围内左右声道的归一化点积。1 表示波形等比例且极性相同，−1 表示极性相反，0 表示点积为零。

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

在本地 JSON 或 MCP 比较请求中启用 includeStereoWindowSimilarity。若先保存检查报告，请在检查两个 WAV 及比较 JSON 报告时都启用窗口立体声相似度选项。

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

| 文件帧 | beforeStereoSimilarity | afterStereoSimilarity | stereoSimilarityDelta |
| --- | --- | --- | --- |
| 2–3 | 1 | −1 | −2 |
| 4–5 | 0 | 1 | 1 |
| 6 | `null` | 1 | `null` |

差值为处理后数值减去处理前数值，范围为 −2 到 2。单声道窗口或任一声道静音的立体声窗口，其相似度为 null。任一数值为 null 时，差值也为 null。

<a id="compare-peak-frame-positions-across-aligned-windows"></a>
### 比较对齐窗口中的峰值帧位置

对两个 WAV 使用相同的帧范围和窗口大小，查看声道的最大振幅采样是否移动。绝对振幅相同且为最大值时，选择最早的采样。位置是从各 WAV 开头从零计数的帧编号。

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

在本地 JSON 或 MCP 比较请求中启用 includeWindowPeakFrames。若先保存检查报告，请在检查两个 WAV 及比较 JSON 报告时都启用峰值帧选项。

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

| 文件帧 | beforePeakFrames | afterPeakFrames | peakFrameDelta |
| --- | --- | --- | --- |
| 3–4 | `[3, 3]` | `[4, 3]` | `[1, 0]` |
| 5–6 | `[null, null]` | `[null, 5]` | `[null, null]` |
| 7 | `[7, 7]` | `[7, null]` | `[0, null]` |

每组按左声道、右声道排列。差值等于处理后的位置减去处理前的位置。静音声道的位置为 null，任一位置为 null 时差值也为 null。

<a id="extract-excerpts-centered-on-both-peaks"></a>
#### 以处理前后的峰值为中心截取片段

使用上面的两个 WAV 和 MCP 比较结果。第一个窗口的左声道峰值分别位于第 3 帧和第 4 帧。从各自峰值的前一帧开始截取三帧。这样两个新 WAV 的第二帧都是检测到的峰值，可以对齐峰值比较片段。

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"peak-before.wav","destination":"peak-excerpt-before.wav","startFrame":2,"frameCount":3}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"peak-after.wav","destination":"peak-excerpt-after.wav","startFrame":3,"frameCount":3}}
```

```text
Excerpt         First stereo frame    Peak frame (L, R)    Last stereo frame
Before          (0, 0)                (500, -500)         (-500, 100)
After           (0, 500)              (500, -500)         (0, 700)
```

本例使用左声道确定峰值位置，截取的 WAV 保留两个声道，也可包含比较窗口之外的帧。使用其他 WAV 时，请先确认两个峰值都存在，且每个源文件都能容纳完整的三帧截取范围。

<a id="compare-pcm16-limit-counts-across-aligned-windows"></a>
### 比较对齐窗口中的 PCM16 边界计数

用此比较找出增益改变后哪些窗口到达 PCM16 边界的采样有所增减。−32768 和 32767 分开计数，结果按文件的声道顺序排列。带符号差值为处理后计数减去处理前计数。

使用相同的帧范围和窗口大小检查两个 WAV，再用 JSON 模式比较保存的报告。本地 JSON 和 MCP 可在一次请求中测量并比较两个 WAV。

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

在此立体声实测示例中，最后一个窗口只有一帧。每组依次显示下限与上限的计数变化。

| 文件帧 | 左声道 | 右声道 |
| --- | --- | --- |
| 3–4 | −1, +1 | 0, 0 |
| 5–6 | 0, +1 | +1, +1 |
| 7 | 0, 0 | 0, −1 |

每个窗口会增加 beforePcm16Limits、afterPcm16Limits 和 pcm16LimitsDelta。这些边界计数描述已保存文件中的采样。增益处理时有多少采样被削波，可查看处理报告中的削波计数。

<a id="compare-dc-offset-across-aligned-windows"></a>
### 比较对齐窗口的直流偏移

在相同源帧内比较各声道处理前后的带符号平均振幅。两个 WAV 的采样率和声道数必须一致。每个窗口的数值按文件内的声道顺序排列。

```text
File frames   Before stereo means   After stereo means   DC offset change
3–4           -1, 32767/32768       32767/32768, -1       65535/32768, -65535/32768
5–6            0.25, -0.125         0, 0                 -0.25, 0.125
7              1/32768, -1/32768    0, 0                 -1/32768, 1/32768
```

差值为处理后的偏移减去原始偏移。由 −32768 变为 32767 时，线性差值为 65535/32768。较短的最后一个窗口按实际帧数计算。

比较已保存的检查结果时，请对两边都启用窗口直流偏移，并以 JSON 模式运行预览脚本。使用本地 JSON 或 MCP 时，请在比较请求中启用 includeWindowDcOffset。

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
#### 检查去除全文件直流偏移后的局部偏移

在本地 MCP 音频目录中创建这个五帧立体声 WAV。前两个窗口的直流偏移不同。先去除整个 WAV 的直流偏移，再按对齐的窗口比较原始 WAV 和返回的 WAV。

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

整个文件的左右声道均值都变为零。前两个窗口仍有方向相反的偏移。最后一个窗口只有一帧，数值恰好为零。

<a id="extract-a-pcm-frame-range-to-a-new-wav"></a>
### 将 PCM 帧范围提取到新 WAV

独立命令可以从单声道或立体声 PCM16 或三字节 PCM24 WAV 中提取指定区间。它保留样本字节、位深、采样率和声道顺序，写入标准 PCM 文件头并省略附加块。音频数据长度为奇数时，在数据之外补一个字节。CLI、本地 JSON 和 MCP 在提取 PCM24 时均返回 `sampleBits: 24`。

```sh
./example-build/portable_dsp_wav_gain --extract input.wav excerpt.wav 4095 3
```

命令接收从零开始的起始帧与帧数。此例提取第 4095 至 4097 帧。可以从文件末尾提取零帧。超出范围的请求和已存在的输出文件会被拒绝。

```json
{"operation":"extract","resultVersion":1,"sampleRateHz":48000,"channels":2,"frames":3,"startFrame":4095,"sourceFrames":4100}
```

使用描述命令查询支持的音频格式和帧参数。

```sh
./example-build/portable_dsp_wav_gain --describe-extraction
```

通过本地 JSON 适配器提取时，请传入所配置的音频目录内的源文件名和目标文件名。使用 MCP 时，将相同的参数传给请求下方所列的工具。两个适配器都会返回新 WAV 文件名和提取结果。

```json
{"method":"extract","arguments":{"source":"input.wav","destination":"excerpt.wav","startFrame":4095,"frameCount":3}}
```

```text
portable_dsp_wav_extract
```

<a id="normalize-a-wav-to-a-target-peak"></a>
### 将 WAV 的峰值归一化到目标值

CLI 和 MCP 也可读取 32 位容器中有效位深为 24 位的 WAVE_FORMAT_EXTENSIBLE，前提是每个样本的低字节为零。峰值测量使用全部 24 个有效位。输出为紧凑 PCM24，并保留原采样率、声道数和帧数。结果包含 `sampleBits: 24` 和 `sourceContainerBits: 32`。

独立命令测量所有声道中 PCM 样本的最大绝对幅值，并对整个文件应用统一的线性增益。目标可设为 0 至 1。各声道使用相同增益，除 PCM 舍入和削波之外，其相对电平得以保留。

```sh
./example-build/portable_dsp_wav_gain --normalize input.wav normalized.wav 0.75
./example-build/portable_dsp_wav_gain --describe-normalization
```

结果包括所请求的目标峰值、实测的输入和输出峰值、增益以及削波的样本数。静音或空输入使用 1 倍增益，输出峰值为零。单声道或立体声的 PCM16 和三字节 PCM24 输出均保留原位深。目标为 1 时，PCM16 的边界是 −32,768 和 +32,767，PCM24 的边界是 −8,388,608 和 +8,388,607。只有正样本的 PCM24 文件即使目标为 1，实际输出峰值最高也只有 1 − 2⁻²³。PCM24 结果包含 `sampleBits: 24`。

```json
{"operation":"normalize","resultVersion":1,"sampleRateHz":48000,"channels":2,"frames":4100,"targetPeakLinear":0.75,"sourcePeakLinear":0.5,"outputPeakLinear":0.75,"linearGain":1.5,"clippedSamples":0}
```

对于本地 JSON 适配器，发送 `describe_normalization` 可查看输入架构，也可以发送以下请求来处理文件。

```json
{"method":"normalize","arguments":{"source":"input.wav","destination":"normalized.wav","targetPeakLinear":0.75}}
```

本地 MCP 服务器会发布 `portable_dsp_wav_normalize` （需要可执行文件支持此操作）。两个适配器都接收所配置音频目录中的 WAV 文件名，并将新文件名放入 `artifact` 中，并将实测电平放入 `audioResult`中。如果目标峰值无效，则返回 `invalid_target_peak`。如果目标文件已存在，则返回 `output_open` ，并保留现有文件的内容。

<a id="compare-levels-after-normalization"></a>
### 比较归一化前后的电平

要复现此 MCP 示例，请在所配置的音频目录中创建下面这个包含四个采样帧的立体声 WAV 文件。请使用尚未占用的输出文件名。

```python
import struct
import wave

with wave.open("normalize-source.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<8h", 16384, -32768, -16384, 0, 0, 0, 0, 0))
```

初始化本地 MCP 连接后，请在第一次工具调用中传入以下参数。

```json
{"name":"portable_dsp_wav_normalize","arguments":{"source":"normalize-source.wav","destination":"normalized.wav","targetPeakLinear":0.5}}
```

调用成功后，从结构化结果中读取返回的文件名，将其用作比较的第二个输入。本例的第二次调用每两个采样帧比较一次峰值，并请求整个文件的 RMS 电平。

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"normalize-source.wav","after":"normalized.wav","framesPerWindow":2,"includeRms":true}}
```

在第一个窗口中，左声道峰值从 0.5 降至 0.25，右声道峰值从 1 降至 0.5。第二个窗口保持静音。两个声道在整个文件中的 RMS 电平都减半。

<a id="fade-the-beginning-and-end-of-a-wav"></a>
### 对 WAV 的开头和结尾应用淡入淡出

CLI 和 MCP 可直接读取 32 位容器中有效位深为 24 位的 WAVE_FORMAT_EXTENSIBLE，前提是每个样本的低字节为零。淡入淡出保留采样率、声道数和帧位置，并输出紧凑 PCM24。结果包含 `sampleBits: 24` 和 `sourceContainerBits: 32`。对两种 PCM24 输入使用相同的淡入淡出长度会得到相同的样本值。

可对单声道或立体声 PCM16 或三字节 PCM24 WAV 进行线性淡入或淡出。每帧对两个声道应用相同的增益，并保留输出位深。PCM24 结果包含 `sampleBits: 24` 和写入样本的实测峰值。

```sh
./example-build/portable_dsp_wav_gain --fade input.wav faded.wav 5 9
./example-build/portable_dsp_wav_gain --describe-fade
```

两个帧数各自包含对应淡入或淡出的两个端点。设为 0 会跳过该侧的处理。启用时至少需要两帧，且两个帧数之和不得超过输入长度。下图展示了一个 4,100 帧 WAV 开头与结尾各帧的增益。

```text
frame   0     1     2     3     4   …   4091  4092  …  4095  4096  …  4099
gain    0     0.25  0.50  0.75  1   …   1     0.875 …  0.50  0.375 …  0
```

此命令会创建一个新的 WAV 文件，并返回帧数与实测输出峰值。如果帧数无效，则返回 `invalid_fade_frames`。如果目标文件已存在，则返回 `output_open` ，并保留现有文件的内容。

对于本地 JSON 适配器，发送 `describe_fade` 可查看输入架构，也可以发送以下请求来处理文件。

```json
{"method":"fade","arguments":{"source":"input.wav","destination":"faded.wav","fadeInFrames":5,"fadeOutFrames":9}}
```

本地 MCP 服务器会提供 `portable_dsp_wav_fade` （需要可执行文件支持此操作）。响应会将生成的文件名放在 `artifact.name` 中，将实测峰值放在 `audioResult.outputPeakLinear`中。可以使用返回的文件名检查输出，或将其与原始文件比较。

<a id="extract-a-clip-and-fade-its-edges"></a>
### 截取音频片段并在两端应用淡入淡出

请在所配置的音频目录中创建以下包含 8 帧的立体声 PCM16 WAV 文件。请为截取结果和淡入淡出输出分别使用尚未占用的文件名。

```python
import struct
import wave

samples = (30000, -30000, 16000, -8000, 12000, -4000, 8000, -12000,
           4000, -16000, -8000, 12000, -12000, 8000, -30000, 30000)
with wave.open("excerpt-source.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<16h", *samples))
```

初始化本地 MCP 连接后，使用以下调用截取源文件的第 1 至第 6 帧。帧索引从 0 开始。

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"excerpt-source.wav","destination":"excerpt.wav","startFrame":1,"frameCount":6}}
```

截取成功后，从 `structuredContent.artifact.name` 中读取文件名，并将其作为淡入淡出操作的输入。淡入淡出的长度以截取后的 6 帧为准。

```json
{"name":"portable_dsp_wav_fade","arguments":{"source":"excerpt.wav","destination":"faded-excerpt.wav","fadeInFrames":3,"fadeOutFrames":3}}
```

片段的第一帧和最后一帧变为静音。两个声道均使用 0、0.5、1、1、0.5、0 的增益序列。原始音频和截取结果分别保留为独立文件。

<a id="convert-a-stereo-wav-to-mono"></a>
### 将立体声 WAV 转换为单声道

CLI 和 MCP 也可读取 32 位容器中有 24 个有效位的立体声 WAVE_FORMAT_EXTENSIBLE，前提是每个样本的低字节为零。它们对左右 24 位样本求平均，生成紧凑单声道 PCM24。结果包含 `sampleBits: 24` 和 `sourceContainerBits: 32`。

将立体声 PCM16 或三字节 PCM24 WAV 混合为单声道。输出保留位深、采样率和帧数。PCM24 结果包含 `sampleBits: 24`。

```sh
./example-build/portable_dsp_wav_gain --downmix input.wav mono.wav
./example-build/portable_dsp_wav_gain --describe-downmix
```

每个输出采样值是左右声道采样值的算术平均值。正好处于两个整数中间时，向远离零的方向舍入。左右信号相同则保持电平，大小相等且符号相反则相互抵消。

```text
 L      R       (L + R) / 2  →  PCM16
 8192    8192       8192        8192
 8192       0       4096        4096
 8192   -8192          0           0
 2000    2001       2000.5      2001
-2000   -2001      -2000.5     -2001
```

该命令会创建一个新的 WAV 文件，并返回转换前后的声道数与实测输出峰值。如果输入是单声道，则返回 `unsupported_wave`。如果目标文件已存在，则返回 `output_open` ，并保留现有文件的内容。

对于本地 JSON 适配器，发送 `describe_downmix` 可查看输入架构，也可以发送以下请求来处理文件。

```json
{"method":"downmix","arguments":{"source":"input.wav","destination":"mono.wav"}}
```

本地 MCP 服务器会提供 `portable_dsp_wav_downmix` （需要可执行文件支持此操作）。返回结果包含输入的两个声道、输出的一个声道、生成的文件名以及实测输出峰值。

<a id="export-one-channel-of-a-stereo-wav"></a>
### 导出立体声 WAV 的单个声道

如果两个声道的样本低字节都为零，声道选择也可读取 32 位容器中的 24 个有效位。选中的声道按原样本值写为紧凑 PCM24，结果包含 `sourceContainerBits: 32`。

从立体声 PCM16 或三字节 PCM24 WAV 中选取左声道或右声道。单声道输出保留选中的样本值、位深、采样率和帧数。PCM24 结果包含 `sampleBits: 24`。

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

结果会报告所选声道及其实测峰值。声道名无效时返回 `invalid_channel`。若输入为单声道，则返回 `unsupported_wave`.

对于本地 JSON 适配器，发送 `describe_channel_selection` 可查看输入架构，也可以发送以下请求来处理文件。

```json
{"method":"selectChannel","arguments":{"source":"stereo.wav","destination":"left.wav","sourceChannel":"left"}}
```

通过 MCP 将相同的参数传给 `portable_dsp_wav_select_channel` 。结果包含生成的 WAV 文件名，所选声道记录在 `audioResult.sourceChannel`.

<a id="join-two-mono-wav-files-as-stereo"></a>
### 将两个单声道 WAV 合并为立体声

将两个采样率和帧数相同的单声道 PCM16 或两个单声道 PCM24 合并为立体声。每路 PCM24 可以使用紧凑格式，也可以使用 32 位容器中的 24 个有效位，低字节须为零。第一路对应左声道，第二路对应右声道，保留样本值及其位置。紧凑 PCM24 输出返回 `sampleBits: 24`，并按输入侧报告 `leftSourceContainerBits: 32` 或 `rightSourceContainerBits: 32`。

```sh
./example-build/portable_dsp_wav_gain --join-stereo left.wav right.wav stereo.wav
./example-build/portable_dsp_wav_gain --describe-stereo-join
```

```text
left.wav       8192   -8192
right.wav     -4096    1024
stereo.wav    (8192, -4096)   (-8192, 1024)
```

命令返回输出的采样率、声道数和帧数。若输入采样率、帧数或位深不同，则返回 `incompatible_waves`。若输入为立体声，则返回 `unsupported_wave`。该命令使用新的输出文件名，并在立体声输出超出 RIFF 文件头限制时返回 `output_limit` 。

对于本地 JSON 适配器，发送 `describe_stereo_join` 可查看输入架构，也可以发送以下请求来处理两个文件。

```json
{"method":"joinStereo","arguments":{"left":"left.wav","right":"right.wav","destination":"stereo.wav"}}
```

通过 MCP 将相同的参数传给 `portable_dsp_wav_join_stereo` 。两个输入和输出都必须使用所配置音频目录内的文件名。

<a id="split-and-rejoin-a-stereo-wav-with-mcp"></a>
### 使用 MCP 拆分并重新合并立体声 WAV

请创建 [归一化示例](#compare-levels-after-normalization)中的四帧立体声 WAV。初始化本地 MCP 连接，并为三个输出文件分别选用尚未使用的文件名。

```json
{"name":"portable_dsp_wav_select_channel","arguments":{"source":"normalize-source.wav","destination":"split-left.wav","sourceChannel":"left"}}
```

```json
{"name":"portable_dsp_wav_select_channel","arguments":{"source":"normalize-source.wav","destination":"split-right.wav","sourceChannel":"right"}}
```

每次调用成功后，从 `structuredContent.audioResult.sourceChannel` 中读取左右标识，再从 `structuredContent.artifact.name`中读取文件名。按左右声道将文件名填入合并调用的对应参数。

```json
{"name":"portable_dsp_wav_join_stereo","arguments":{"left":"split-left.wav","right":"split-right.wav","destination":"rejoined.wav"}}
```

合并成功后，核对声道数、采样位宽、采样率、帧数和 PCM 采样值。

```python
import wave

with wave.open("normalize-source.wav", "rb") as source, wave.open("rejoined.wav", "rb") as rejoined:
    assert source.getparams()[:4] == rejoined.getparams()[:4] == (2, 2, 48000, 4)
    assert source.readframes(source.getnframes()) == rejoined.readframes(rejoined.getnframes())
```

<a id="append-one-wav-after-another"></a>
### 按播放顺序拼接 WAV

按播放顺序拼接两个采样率和声道数相同的 PCM16 WAV 或两个 PCM24 WAV。每个 PCM24 输入可采用紧凑格式，也可使用低字节为零、有效位深为 24 位的 32 位容器。输出按紧凑 PCM24 保存样本值，返回 `sampleBits: 24` 和适用输入的 `firstSourceContainerBits: 32` 或 `secondSourceContainerBits: 32`。`firstFrames` 表示第二个文件的起始帧。

```sh
./example-build/portable_dsp_wav_gain --concatenate first.wav second.wav combined.wav
./example-build/portable_dsp_wav_gain --describe-concatenation
```

```text
first.wav      [0  …  4096]
second.wav                  [0  …  5]
combined.wav   [0  …  4096][4097 … 4102]
```

结果报告两个输入各自的帧数和总帧数。本例中，第二个文件从输出第 4097 帧开始。若输入采样率、声道数或位深不同，则返回 `incompatible_waves`.

对于本地 JSON 适配器，发送 `describe_concatenation` 可查看输入架构，也可以发送以下请求来处理两个文件。

```json
{"method":"concatenate","arguments":{"first":"first.wav","second":"second.wav","destination":"combined.wav"}}
```

通过 MCP 将相同的参数传给 `portable_dsp_wav_concatenate` 。输出文件名位于 `artifact.name`中。 `audioResult.firstFrames` 是第二个文件在输出中的起始帧，索引从 0 开始。零帧输入不会添加采样值。

<a id="reverse-a-wav-in-time"></a>
### 将 WAV 按时间倒序播放

反转单声道或立体声 PCM16 或 PCM24 WAV 的帧顺序，保留每帧的样本值、声道顺序、采样率和帧数。PCM24 输入可采用紧凑格式，也可使用每个样本低字节为零的 32 位容器。输出为紧凑 PCM24，结果包含 `sampleBits: 24`，32 位容器输入还包含 `sourceContainerBits: 32`。音频数据长度为奇数时，在音频数据之外添加 RIFF 填充字节。

```sh
./example-build/portable_dsp_wav_gain --reverse input.wav reversed.wav
./example-build/portable_dsp_wav_gain --describe-reverse
```

```text
input.wav      (8192, -4096)  (-8192, 1024)  (0, 0)
reversed.wav   (0, 0)         (-8192, 1024)  (8192, -4096)
```

将结果再次反转即可恢复原始 PCM 采样序列。也可处理零帧 WAV。

对于本地 JSON 适配器，发送 `describe_reverse` 可查看输入架构，也可以发送以下请求来处理文件。

```json
{"method":"reverse","arguments":{"source":"input.wav","destination":"reversed.wav"}}
```

通过 MCP 将相同的参数传给 `portable_dsp_wav_reverse` 。将所生成的 WAV 文件名作为下一次反转的输入，即可还原原有采样顺序。

<a id="add-silence-to-the-ends-of-a-wav"></a>
### 在 WAV 的两端添加静音

在单声道或立体声 PCM16 或 PCM24 WAV 的两端添加静音帧。某侧设为 0 时跳过该侧。输出保留样本值、采样率和声道顺序。PCM24 可采用紧凑格式，也可使用每个样本低字节为零的 32 位容器。输出为紧凑 PCM24，结果包含 `sampleBits: 24`，32 位容器输入还包含 `sourceContainerBits: 32`。从 `prefixFrames` 开始提取 `sourceFrames` 个帧即可恢复原始样本。

```sh
./example-build/portable_dsp_wav_gain --pad-silence input.wav padded.wav 7 4100
./example-build/portable_dsp_wav_gain --describe-padding
```

```text
input.wav         [source PCM]
padded.wav   [7 silent][source PCM][4100 silent]
```

结果报告源帧数、两端补齐的帧数以及总帧数。开头添加的帧数就是源音频首帧在输出中的位置，索引从 0 开始。空输入可以生成只含静音的 WAV。

对于本地 JSON 适配器，发送 `describe_padding` 可查看输入架构，也可以发送以下请求来处理文件。

```json
{"method":"padSilence","arguments":{"source":"input.wav","destination":"padded.wav","prefixFrames":7,"suffixFrames":4100}}
```

通过 MCP 将相同的参数传给 `portable_dsp_wav_pad_silence` 。结果给出新文件名、原始音频在其中的起始帧以及原始帧数。

<a id="recover-the-original-frames-after-adding-silence"></a>
### 从添加静音后的 WAV 中取回原始帧

请创建 [归一化示例](#compare-levels-after-normalization)中的四帧立体声 WAV。初始化本地 MCP 连接，并在片段前添加两帧静音、末尾添加一帧静音。

```json
{"name":"portable_dsp_wav_pad_silence","arguments":{"source":"normalize-source.wav","destination":"padded.wav","prefixFrames":2,"suffixFrames":1}}
```

从 `structuredContent.artifact.name`中读取文件名。将截取起始帧设为 `audioResult.prefixFrames` ，帧数设为 `audioResult.sourceFrames`。这样可以保留源音频本来就有的静音帧。

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"padded.wav","destination":"restored.wav","startFrame":2,"frameCount":4}}
```

截取结果报告从补齐后七帧 WAV 的第 2 帧起截取 4 帧。将解码得到的 PCM 和音频格式与源文件进行比较。

```python
import wave

with wave.open("normalize-source.wav", "rb") as source, wave.open("restored.wav", "rb") as restored:
    assert source.getparams()[:4] == restored.getparams()[:4] == (2, 2, 48000, 4)
    assert source.readframes(source.getnframes()) == restored.readframes(restored.getnframes())
```

<a id="invert-the-polarity-of-a-wav"></a>
### 反转 WAV 的极性

反转所选声道中 PCM16 或 PCM24 样本的符号。`all` 处理所有声道，`left` 或 `right` 处理立体声的一个声道。输出保留采样率、帧数和声道顺序。PCM24 可采用紧凑格式，也可使用每个样本低字节为零的 32 位容器。输出为紧凑 PCM24，结果包含 `sampleBits: 24`，32 位容器输入还包含 `sourceContainerBits: 32`。

```sh
./example-build/portable_dsp_wav_gain --invert-polarity input.wav inverted.wav right
./example-build/portable_dsp_wav_gain --describe-polarity
```

```text
input.wav      (8192, -32768)   (-8192, 1024)
inverted.wav   (8192,  32767)   (-8192, -1024)
```

PCM16 的取值范围不对称。反转 −32768 时，结果会限幅为 32767，并计入饱和采样数。再次反转会得到 −32767。PCM24 对应的变化为 −8,388,608 → +8,388,607 → −8,388,607。

在本地 JSON 适配器中， `describe_polarity` 会返回输入架构。以下请求会反转右声道。

```json
{"method":"invertPolarity","arguments":{"source":"input.wav","destination":"inverted.wav","sourceChannel":"right"}}
```

通过 MCP， `portable_dsp_wav_invert_polarity` 接受相同参数并返回新 WAV 的文件名。 `audioResult.saturatedSamples` 记录饱和采样数。

<a id="check-cancellation-after-a-polarity-inversion"></a>
#### 验证极性反转后的抵消

用下面的三帧创建名为 equal-channels.wav 的 48 kHz 立体声 PCM16 WAV。先反转右声道，再将第一个工具返回的文件名作为第二个工具的输入。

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

第一帧和第三帧完全抵消。达到 PCM16 上限的第二帧左右声道之和为 −1，混成单声道后平均值为 −0.5，舍入结果为 −1。

<a id="measure-dc-offset-in-a-wav"></a>
### 测量 WAV 的直流偏移

直流偏移是每个声道振幅的带符号平均值，可用于检查信号中心偏离零点的程度。对于 PCM16，测量时将采样值的总和除以帧数，再除以 32768。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav --include-dc-offset
./example-build/portable_dsp_wav_gain --inspect input.wav 4094 5 --frames-per-window 2 --include-dc-offset
```

该选项将 `dcOffsetLinear` 添加到各声道的 `levels`中。该选项测量指定的范围；省略范围时则测量整个文件。若选区为零帧，则返回零。示例中的每个窗口仍报告峰值。

```text
PCM16       -4096      0     8192    16384
linear     -0.125      0    0.250    0.500
mean         0.15625
```

在本地 JSON 的检查参数中设置 `includeDcOffset` 。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4094,"frameCount":5,"framesPerWindow":2,"includeDcOffset":true}}
```

通过 MCP 将相同的参数传给 `portable_dsp_wav_inspect` 。如果可执行文件支持直流偏移测量，输入架构会列出此选项。将其设为 true 即可取得各声道的带符号平均值。

<a id="measure-dc-offset-across-successive-windows"></a>
#### 测量连续窗口内的直流偏移

录音中一段的正偏移可能与另一段的负偏移在整个区间的均值中抵消。逐窗口测量可以发现偏移在哪些位置发生变化。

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

每个窗口按文件中的声道顺序报告带符号的平均线性振幅。较短的最后一个窗口使用实际帧数。空区间不返回窗口。

通过本地 JSON 或 MCP，将 framesPerWindow 设为正整数并启用 includeWindowDcOffset。启用 includeDcOffset 还可获得整个选定区间的均值。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4,"frameCount":5,"framesPerWindow":2,"includeDcOffset":true,"includeWindowDcOffset":true}}
```

<a id="center-an-excerpt-with-a-local-dc-offset"></a>
#### 校正局部存在直流偏移的片段

在本地 MCP 服务器的音频目录中创建这个立体声 WAV。前两个窗口的直流偏移方向相反，因此在整个文件的测量中均值互相抵消。

```python
import struct
import wave

with wave.open("varying-bias.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<10h", 9216, -3072, 7168, -5120, -7168, 5120, -9216, 3072, 0, 0))
```

检查各窗口并选择左声道偏移为正的窗口。使用其起始帧和长度提取片段。将返回的文件名传给去除直流偏移的工具，再检查校正后的文件。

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

校正后的片段保留了围绕零点的波形变化，没有削波采样。原始文件与校正前的片段分别保留为 WAV 文件。

<a id="count-pcm16-limit-samples-in-a-wav"></a>
### 统计 WAV 中达到 PCM16 边界的采样

此检查可统计录音采样达到 PCM16 两个边界的次数。处于边界的采样也可以是有效音频，单凭计数无法判断录音是否曾在处理时发生削波。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 3 --include-pcm16-limits
```

```text
Frame        0        1        2         -32768 count    32767 count
Left    -32768    32767    32766              1              1
Right        0   -32768   -32767              1              0
```

统计范围为选定区间，省略区间时统计整个文件。结果按文件内的声道顺序排列，空区间的计数均为零。窗口数据仍报告峰值。

```json
[{"negativeSamples":1,"positiveSamples":1},{"negativeSamples":1,"positiveSamples":0}]
```

上面的每一项都是对应声道的 `levels[].pcm16Limits` 字段值。本地 JSON 适配器接受以下请求。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":3,"includePcm16Limits":true}}
```

MCP 检查工具使用相同参数。通过任一适配器调用旧版可执行文件之前，请先查看输入架构中是否有此选项。

<a id="count-pcm16-endpoint-samples-across-successive-windows"></a>
#### 统计连续窗口内达到 PCM16 边界的采样

检查各窗口，找出达到两个数值边界的采样主要集中在哪里。计数反映已保存的采样。位于边界的采样也可以有效。要确认某次处理是否发生削波，请查看该操作的结果。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 5 --frames-per-window 2 --include-window-pcm16-limits
```

```text
Frames   Left samples       Right samples       Left (−,+)   Right (−,+)
0–1      -32768, 32767      32766, -32768          (1, 1)       (1, 0)
2–3           0, -32767         0, 32767           (0, 0)       (0, 1)
4        -32768             32767                  (1, 0)       (0, 1)
```

每个窗口的可选数组 pcm16Limits 按文件的声道顺序排列。对于每个声道，negativeSamples 统计 −32768，positiveSamples 统计 32767。末尾的短窗口只统计剩余帧。

在本地 JSON 或 MCP 中，将 framesPerWindow 设为正整数并启用 includeWindowPcm16Limits。若还需整个选定区间的总数，可同时启用 includePcm16Limits。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":5,"framesPerWindow":2,"includeWindowPcm16Limits":true}}
```

<a id="compare-pcm16-endpoints-by-window-after-applying-gain"></a>
#### 按窗口比较应用增益前后的 PCM16 边界采样

在本地 MCP 音频目录中创建这个单声道 WAV。应用增益后，在两个三帧窗口中比较原始 WAV 和处理后的 WAV。

```python
import struct
import wave

with open("gain-windows.wav", "xb") as file, wave.open(file, "wb") as output:
    output.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<6h", 16384, 0, 0, 20000, -32768, 0))
```

将增益响应中的 artifact.name 作为比较请求的 after。比较结果给出处理前后的边界采样数及其带符号差值。

```json
{"name":"portable_dsp_wav_gain","arguments":{"source":"gain-windows.wav","destination":"gain-windows-output.wav","linearGain":1.99993896484375}}
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"gain-windows.wav","after":"gain-windows-output.wav","framesPerWindow":3,"includeWindowPcm16Limits":true}}
```

```text
Frames   Input PCM16          Output PCM16          Endpoints (−,+) before → after   Delta
0–2      16384,     0, 0      32767,     0, 0             (0,0) → (0,1)               (0,+1)
3–5      20000, -32768, 0     32767, -32768, 0            (1,0) → (1,1)               (0,+1)
```

增益报告显示整个文件有 2 个采样被削波。保存的 WAV 有 3 个采样处在 PCM16 边界。第一个窗口中，增益使 16384 恰好达到 32767。第二个窗口中，20000 和 −32768 经增益后超出边界并被削波。

<a id="inspect-before-and-after-applying-gain"></a>
#### 检查应用增益前后的 WAV

要比较这两种计数，请创建一个三帧的单声道 PCM16 WAV，并初始化本地 MCP 连接。

```python
import struct
import wave

with wave.open("gain-limits.wav", "wb") as output:
    output.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<3h", -32768, 16384, 20000))
```

先检查 WAV，再应用增益，最后检查生成的 WAV。将增益工具返回的文件名用作最后一次检查的输入。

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

输入中有一个边界采样，输出中有三个。增益操作报告两个削波采样，因为 16384 在这一增益下恰好等于 32767。

<a id="compare-the-left-and-right-channels-of-a-wav"></a>
### 比较 WAV 的左右声道

将混音转为单声道之前，可以检查对齐的立体声 PCM16 采样。测量覆盖选定的整个区间，默认覆盖整个文件。各窗口仍提供各自的峰值。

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

计算方法是将每帧左右采样的乘积求和，再除以两个声道能量乘积的平方根。每个声道的能量是其采样值的平方和。测量保留直流偏移，并比较同一帧的采样。

接近 −1 表示相似的波形极性相反，混为单声道时可能抵消。零表示此区间内的乘积之和为零。输入为单声道、区间为空或任一声道静音时返回 null。

向本地 JSON 适配器发送以下请求。MCP 检查工具使用相同参数。可执行文件支持该功能时，两个适配器都会公开此选项。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":2,"includeStereoSimilarity":true}}
```

<a id="compare-stereo-similarity-across-successive-windows"></a>
#### 比较连续窗口中的立体声相似度

检查录音中左右声道是否从同极性变为反极性。各窗口使用与整个区间相同的归一化点积，比较文件中同一帧的采样。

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

每个窗口的可选字段 stereoSimilarity 取值为 −1 到 1。任一声道静音或输入为单声道时返回 null。空区间没有窗口。最后一个窗口仅使用实际包含的帧。

以下检查同时返回整个区间的值和各窗口的值。本地 JSON 与 MCP 使用相同参数。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeStereoSimilarity":true,"includeStereoWindowSimilarity":true}}
```

<a id="preview-an-opposite-polarity-window-in-mono"></a>
#### 以单声道试听反极性窗口

在本地 MCP 服务器的音频目录中创建下面的五帧立体声 WAV。前两帧左右一致，接下来的两帧极性相反，最后一帧只有左声道有信号。

```python
import struct
import wave

with wave.open("polarity-change.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<10h", 8192, 8192, -8192, -8192, 8192, -8192, -8192, 8192, 8192, 0))
```

检查整个文件并找出相似度为负的窗口。使用窗口的起始帧和长度提取片段，然后将返回的立体声片段文件名传给单声道混音工具。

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

整个文件的结果合并了两种极性。试听单独使用左右平均时相互抵消的两帧。立体声片段和单声道试听分别保存为文件。

<a id="verify-a-polarity-correction-before-mixing-to-mono"></a>
#### 混成单声道前验证极性修正

此示例将同一信号复制到两个声道，并特意反转右声道。对其他素材，应根据录音设置和试听来决定反转哪个声道。

```python
import struct
import wave

with open("opposed-pair.wav", "xb") as file, wave.open(file, "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<6h", 8192, -8192, -4096, 4096, 0, 0))
```

通过 MCP 指定反转右声道，再以两帧为一个窗口比较原始 WAV 和修正后的 WAV。将反转操作返回的 artifact.name 用作比较的 after 文件，以及修正后单声道混音的输入。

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
### 测量 WAV 的 Mid 和 Side RMS

这些电平可用于了解立体声平均混成单声道后保留多少信号，以及左右声道之差中包含多少信号。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 2 --include-mid-side-rms
```

```text
Left samples       Right samples      midLinear    sideLinear
 8192, -8192          8192, -8192          0.25          0
 8192, -8192         -8192,  8192          0             0.25
    1                    0                 1/65536       1/65536
```

在每一帧中，Mid 是左右声道和的一半，Side 是左声道减右声道所得差值的一半。工具将其除以 32768，并在舍入为 PCM16 之前计算 RMS。结果覆盖所选的整个区间。

静音或空的立体声区间返回两个零。单声道输入返回 null。可选结果名为 midSideRms。

向本地 JSON 适配器发送以下请求，或将相同参数用于 MCP 检查工具。可执行文件支持此功能时会公开该选项。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":2,"includeMidSideRms":true}}
```

<a id="compare-mid-with-the-written-mono-wav"></a>
#### 比较 Mid 与写出的单声道 WAV

这个三帧示例说明了左右声道的精确平均值恰好处于两个 PCM16 采样值中点时的情况。

```python
import struct
import wave

with wave.open("half-step-stereo.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<6h", 1, 0, -1, 0, -32768, 32767))
```

通过本地 MCP 连接检查原文件，再将其混成单声道，并用返回的文件名检查写出的单声道 WAV。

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

Mid RMS 的线性振幅为 1/65536。混成单声道时，中点值向远离零的方向舍入，因此写出的 WAV 的 RMS 为 1/32768。用单声道的 RMS 测量写出的文件。

<a id="find-each-channels-peak-frame-within-a-window"></a>
### 查找各窗口中每个声道的峰值帧

使用 peakFrames 定位 peakLinear 报告的峰值。数组按文件中的声道顺序排列。即使从文件中间开始检查，第 0 帧仍为 WAV 的第一帧。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 5 5 --frames-per-window 2 --include-window-peak-frames
```

```text
File frames   Left samples   Right samples    peakFrames (Left, Right)
5–6            8192,-8192       0, 8192               [5, 6]
7–8               0,    0       0,-4096               [null, 8]
9                 0             0                     [null, null]
```

当同一声道的多个非零峰值绝对值相同时，无论正负，都返回最早的帧。静音声道的位置为 null。空区间没有窗口。

使用本地 JSON 或 MCP 检查时，将 framesPerWindow 设为正整数并启用 includeWindowPeakFrames。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeWindowPeakFrames":true}}
```

<a id="export-the-audio-around-one-channels-peak"></a>
#### 导出一个声道的峰值附近音频

创建一个立体声 WAV，前五帧静音，随后五帧的左右峰值位置不同。只检查第 5 至第 8 帧。

```python
import struct
import wave

with wave.open("right-peak-source.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(bytes(5 * 4) + struct.pack("<10h", 8192, 0, -8192, 0, 4096, -16384, 2048, 0, 0, 0))
```

右声道对应 peakFrames 的第二项。以该文件帧为中心，在源文件范围内提取峰值及相邻帧。然后将提取工具返回的立体声片段传给声道选择工具。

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

最终 WAV 按原顺序包含右声道采样。立体声片段仍保留为单独的文件。

<a id="measure-per-channel-rms-across-successive-windows"></a>
### 测量连续窗口中各声道的 RMS

使用各声道的 RMS 测量录音中的电平变化。数值为线性振幅，并按文件中的声道顺序排列。每个窗口都使用其实际帧数，包括较短的最后一个窗口。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 2 5 --frames-per-window 2 --include-window-rms
```

```text
File frames   Left samples      Right samples       rmsLinear (Left, Right)
2–3           8192, -8192            0, 0                 [0.25, 0]
4–5              0, 0            16384, 0                 [0, 0.5 / sqrt(2)]
6               -1                  1                     [1/32768, 1/32768]
```

此选项支持单声道和立体声 PCM16 WAV。同一结果还包含整个文件或选定区间的电平。空区间不返回窗口。

通过本地 JSON 或 MCP，将 framesPerWindow 设为正整数并启用 includeWindowRms。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeWindowRms":true}}
```

<a id="extract-the-window-with-the-highest-channel-rms"></a>
#### 提取声道 RMS 最高的窗口

在本地 MCP 音频目录中创建这个立体声 WAV。第一个窗口含有短脉冲。下一个窗口的峰值较低，但信号持续了全部三帧。

```python
import struct
import wave

with wave.open("impulse-and-sustain.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<12h", 16384, 0, 0, 0, 0, 0, 12288, 2048, -12288, -2048, 12288, 2048))
```

通过 MCP 检查文件，并比较各窗口的左声道 RMS。按左声道选择时，使用每个声道数组的第一项。将选中窗口的起始帧和实际帧数传给提取工具。

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"impulse-and-sustain.wav","framesPerWindow":3,"includeWindowRms":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"impulse-and-sustain.wav","destination":"sustained.wav","startFrame":3,"frameCount":3}}
```

```text
Source frames    Left peak    Left RMS
0–2                0.5         0.5 / sqrt(3)
3–5                0.375       0.375
```

第二个窗口的 RMS 较高，写入 sustained.wav。该窗口的三帧会保留两个立体声声道。

<a id="measure-mid-and-side-peaks-in-a-wav"></a>
<a id="measure-per-channel-crest-factor"></a>
### 测量每个声道的峰均比

峰均比是同一范围内的采样峰值除以 RMS。静音或空范围返回 `null`。`includeCrestFactor` 为 `levels` 中的每个声道添加 `crestFactorLinear`，`includeWindowCrestFactor` 则为每个窗口返回按文件声道顺序排列的数组。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav --frames-per-window 2 --include-crest-factor --include-window-crest-factor
```

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"input.wav","includeCrestFactor":true,"framesPerWindow":2,"includeWindowCrestFactor":true}}
```

<a id="compare-crest-factor-before-and-after-processing"></a>
### 比较音频处理前后的峰均比

两个文件使用相同的帧范围和窗口宽度。差值是处理后的峰均比减去处理前的峰均比。任一侧的声道为静音时，差值为 `null`。对于 24576、8192、0、0 四个采样，增益减半后峰均比仍约为 1.8974。增益加倍使第一个采样削波到 32767，峰均比降至约 1.7888。

```sh
./example-build/portable_dsp_wav_gain --inspect before.wav --frames-per-window 2 --include-crest-factor --include-window-crest-factor > before.json
./example-build/portable_dsp_wav_gain --inspect after.wav --frames-per-window 2 --include-crest-factor --include-window-crest-factor > after.json
python examples/standalone/wav_preview.py before.json crest-delta.json --compare after.json --format json --include-crest-factor --include-window-crest-factor
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"before.wav","after":"after.wav","framesPerWindow":2,"includeCrestFactor":true,"includeWindowCrestFactor":true}}
```

### 测量 WAV 的 Mid 和 Side 峰值

峰值可用于检测左右声道的平均信号或差值信号中短暂出现的高振幅。同一区间内，短脉冲的峰值可能很高，而 RMS 较低。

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

可选结果 midSidePeak 返回所选区间内各分量在舍入为 PCM16 之前的最大绝对线性振幅。两个峰值可能出现在不同帧。静音或空的立体声区间返回两个零。单声道输入返回 null。

以下本地 JSON 请求同时获取峰值和 RMS。如果 MCP 检查工具的输入架构中列出了该选项，可使用相同的参数。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":3,"includeMidSidePeak":true,"includeMidSideRms":true}}
```

<a id="measure-mid-and-side-peaks-across-successive-windows"></a>
#### 测量连续窗口内的 Mid 和 Side 峰值

按窗口获取 Mid 和 Side 峰值，可以查看立体声内容随时间的变化。窗口从所选的首帧开始。若剩余帧数少于指定宽度，最后一个窗口会报告实际长度。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 5 5 --frames-per-window 2 --include-mid-side-window-peaks
```

```text
Frames in the file   Left samples   Right samples    Mid peak    Side peak
5–6                  8192, 0         8192, 0           0.25        0
7–8                  4096, 0        -4096, 0           0           0.125
9                       1                0             1/65536     1/65536
```

每个窗口的可选字段 midSidePeak 表示舍入为 PCM16 之前的 Mid 和 Side 最大绝对振幅。单声道窗口返回 null。空区间返回空的 windows 数组。

使用本地 JSON 或 MCP 检查时，请启用 includeMidSideWindowPeaks，并将 framesPerWindow 设为正整数。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowPeaks":true}}
```

<a id="measure-mid-and-side-rms-across-successive-windows"></a>
#### 测量连续窗口内的 Mid 和 Side RMS

比较同一窗口的峰值和 RMS，可以区分短促尖峰与持续信号。RMS 使用窗口中的实际帧数，包括较短的最后一个窗口。

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4 5 --frames-per-window 2 --include-mid-side-window-peaks --include-mid-side-window-rms
```

```text
Frames   Left samples   Right samples    Side samples      Side peak    Side RMS
4–5      8192, 8192     -8192, -8192      0.25, 0.25        0.25         0.25
6–7      8192, 0        -8192, 0          0.25, 0           0.25         0.25 / sqrt(2)
8          -1               0           -1/65536           1/65536      1/65536
```

每个窗口的可选字段 midSideRms 返回舍入为 PCM16 前的线性振幅。单声道窗口返回 null。空区间没有窗口。

可以在同一次本地 JSON 或 MCP 检查中请求这两种测量。请将 framesPerWindow 设为正整数。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowPeaks":true,"includeMidSideWindowRms":true}}
```

<a id="open-an-excerpt-around-the-strongest-side-peak"></a>
#### 截取最强 Side 峰值附近的音频

创建一个十帧的立体声文件。前五帧为静音。示例将其余帧分为三帧和两帧的两个窗口进行扫描。

```python
import struct
import wave

with wave.open("window-to-clip.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(bytes(5 * 4) + struct.pack("<10h", 8192, 8192, 0, 0, 4096, -4096, 2048, 2048, 16384, -16384))
```

通过本地 MCP 扫描区间，并选择 Side 峰值最高的窗口。检查该窗口以获取确切帧，再提取文件内的峰值帧及其相邻帧。扫描为空或峰值位置为 null 时跳过。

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

第二个窗口从第 8 帧开始，峰值位于第 9 帧。输出包含峰值的前一帧。文件在峰值之后立即结束。

<a id="find-the-first-frame-of-each-mid-and-side-peak"></a>
#### 查找 Mid 和 Side 峰值首次出现的帧

可根据帧位置打开峰值附近的一小段音频。即使从文件中间开始检查，第 0 帧仍指文件的第一帧。多个非零峰值的绝对值相同时，无论正负，都返回最早的帧。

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

可单独请求峰值位置。静音分量的位置为 null。立体声空区间返回两个 null 位置，单声道输入的整个结果为 null。

将此请求发送给本地 JSON 适配器，或将相同参数用于 MCP 检查工具。

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":480,"frameCount":3,"includeMidSidePeakFrames":true}}
```

<a id="extract-audio-around-a-mid-or-side-peak"></a>
#### 提取 Mid 或 Side 峰值附近的音频

创建一个六帧立体声 WAV，第一帧为 Mid 峰值，最后一帧为 Side 峰值。使用本地 MCP 服务器配置的音频目录。

```python
import struct
import wave

with wave.open("edge-peaks.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<12h", 8192, 8192, 0, 0, 1024, 1024, -256, 256, 0, 0, 16384, -16384))
```

检查整个文件。结果会返回峰值位置第 0 帧和第 5 帧，以及总帧数 6。

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"edge-peaks.wav","includeMidSidePeakFrames":true}}
```

若要包含峰值前后各一帧，按下式计算起始位置和不包含的结束位置。使用整个文件的帧数。若检查的是选定区间，则使用结果中报告的源文件总帧数。如果所选的峰值位置为 null，跳过提取。

```python
start = max(0, peak_frame - 1)
end = min(source_frames, peak_frame + 2)
frame_count = end - start
```

以下两个请求分别生成立体声片段。每个片段包含两帧，因为另一侧的相邻帧位于文件之外。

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
### 校正 WAV 的直流偏移

对单声道或立体声 PCM16 或 PCM24 WAV，从各声道的样本中减去该声道均值。PCM24 可以采用紧凑格式，也可以使用低字节为零且有效位深为 24 位的 32 位容器。校正采用 24 位样本值，以原采样率和帧数写出紧凑 PCM24。结果包含 `sampleBits: 24`，32 位容器输入还包含 `sourceContainerBits: 32`。

```sh
./example-build/portable_dsp_wav_gain --remove-dc-offset input.wav centered.wav
./example-build/portable_dsp_wav_gain --describe-dc-removal
```

校正后的采样值会舍入为整数。正好位于两个整数中间时，向远离零的方向舍入。下面的示例在校正前的均值为 2.5。

```text
PCM16          1     2     3     4
− mean      -1.5  -0.5   0.5   1.5
output        -2    -1     1     2
```

若舍入后的采样值超出输入位深的范围，输出会限制到最近的端点，并将该采样计为削波。结果报告各声道校正前后的实测偏移。舍入和削波可能留下残余偏移。

对于本地 JSON 适配器，发送 `describe_dc_removal` 可查看输入架构，也可以发送以下请求来处理文件。

```json
{"method":"removeDcOffset","arguments":{"source":"input.wav","destination":"centered.wav"}}
```

本地 MCP 服务器会提供 `portable_dsp_wav_remove_dc_offset` （需要可执行文件支持此操作）。响应会将生成的文件名放在 `artifact.name`中。 `audioResult` 记录 `sourceDcOffsetLinear` 和 `outputDcOffsetLinear` ，并按声道顺序列出这两组数据。 `clippedSamples` 则统计所有声道的削波样本数。若需重新测量输出，请将生成的文件名传给 WAV 检查工具。

<a id="trim-quiet-audio-from-the-ends-of-a-wav"></a>
### 修剪 WAV 两端的低电平音频

CLI 和 MCP 可直接读取 32 位容器中有 24 个有效位的 WAVE_FORMAT_EXTENSIBLE，前提是每个样本的低字节为零。阈值与 24 位样本值比较，保留的范围写为紧凑 PCM24。结果包含 `sampleBits: 24` 和 `sourceContainerBits: 32`，`startFrame` 表示在原始 WAV 中的起始帧。

明确指定 0 到 1 之间的线性振幅阈值。命令找出任一声道的绝对振幅超过阈值的首帧和末帧，并将包含这两个端点的 PCM 数据复制到新的 WAV 文件。区间内部的低电平帧会保留。输出保持 PCM16 或三字节 PCM24 的原位深。PCM24 结果包含 `sampleBits: 24`。用从零开始的 `startFrame` 在原时间线上定位剪出的片段。

```sh
./example-build/portable_dsp_wav_gain --trim input.wav trimmed.wav 0.125
./example-build/portable_dsp_wav_gain --describe-trim
```

```text
frame        4094   4095   4096   4097   4098
linear peak  .125   .250   .125   .500   .125
             trim   keep   keep   keep   trim
```

在此示例中，结果报告起始帧为 4095、长度为 3 帧。输出沿用源文件的采样率和声道数。如果所有帧都等于或低于阈值，输出将有 0 帧，报告的起始帧等于源文件的总帧数。

对于本地 JSON 适配器，发送 `describe_trim` 可查看输入架构，也可以发送以下请求来处理文件。

```json
{"method":"trim","arguments":{"source":"input.wav","destination":"trimmed.wav","thresholdLinear":0.125}}
```

通过 MCP 将相同的参数传给 `portable_dsp_wav_trim` 。结果包含输出 WAV 文件名、源文件中从 0 开始的起始帧，以及输入和输出各自的帧数。零帧输出也是有效的 WAV，可传给检查工具。

<a id="fade-a-trimmed-clip-and-keep-its-source-position"></a>
### 为修剪后的片段添加淡入淡出并记录原始位置

请在所配置的音频目录中创建以下包含 9 帧的立体声 PCM16 WAV。请为两个输出文件分别使用尚未占用的文件名。

```python
import struct
import wave

samples = (0, 0, -4096, 4096, 8192, -8192, -8192, 4096, 0, 0,
           16384, 4096, 0, -8192, 4096, 0, 0, 0)
with wave.open("trim-fade-source.wav", "wb") as output:
    output.setparams((2, 2, 44100, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<18h", *samples))
```

初始化本地 MCP 连接后，分别修剪两端的两个低电平帧。

```json
{"name":"portable_dsp_wav_trim","arguments":{"source":"trim-fade-source.wav","destination":"trimmed.wav","thresholdLinear":0.125}}
```

如果需要将最终片段放回源时间线，请在应用中记录返回的起始帧和帧数。此处输出第 0 帧对应源文件第 2 帧，片段结束于源文件第 7 帧之前。

使用返回的 WAV 文件名作为淡入淡出操作的输入。确认指定的淡入淡出长度之和不超过保留的 5 帧。若两端都设置为 3 帧，将因重叠而报错。

```json
{"name":"portable_dsp_wav_fade","arguments":{"source":"trimmed.wav","destination":"faded-trim.wav","fadeInFrames":3,"fadeOutFrames":2}}
```

淡入淡出会写出 5 帧，增益依次为 0、0.5、1、1、0。与源文件的帧对应关系适用于最终输出中的每一帧。

<a id="measure-the-mono-wav-after-conversion"></a>
### 测量转换后的单声道 WAV

请使用 [归一化示例](#compare-levels-after-normalization)中的四帧立体声 WAV。初始化本地 MCP 连接后，使用以下调用将其转换为新的单声道文件。

```json
{"name":"portable_dsp_wav_downmix","arguments":{"source":"normalize-source.wav","destination":"mono.wav"}}
```

从 `structuredContent.artifact.name` 中读取生成的文件名，并将其用作检查操作的输入。此调用会返回每两个采样帧的峰值以及整个文件的 RMS。

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"mono.wav","framesPerWindow":2}}
```

结果只有一个声道。前两帧的峰值为 0.25，后两帧为静音。整个文件的 RMS 约为 0.1768。检查过程不生成新文件。

<a id="apply-gain-to-a-block"></a>
## 对音频块应用增益

```cpp
#include <portable_dsp/gain.hpp>

float samples[] = {0.5f, -0.5f, 1.0f, -1.0f};
const bool applied = portable_dsp::process_gain(samples, 4, 0.5f);
```

函数在原缓冲区中对每个采样值乘以相同的线性振幅系数。长度以采样点计。使用分声道缓冲区时，每个声道调用一次。增益为非有限值，或缓冲区为空指针且长度大于零时，函数在写入前返回 false。请提供有限的采样值，并选择使结果保持有限的增益。函数无状态，不分配内存，不削波，也不平滑增益变化。

<a id="change-gain-at-a-frame-within-a-block"></a>
## 在音频块的指定帧更改增益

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

偏移量是从零开始计算的块内帧位置。从指定帧起，所有声道都使用新值。请按严格递增的偏移量排列事件。位于块边界上的更改应放在下一个块的偏移量零处，并沿用上一次调用更新的增益状态。

函数在写入前验证整个事件列表。偏移量重复或越界，或增益为非有限值时，缓冲区和增益状态均保持不变。空块不能包含事件。事件数组、增益状态和音频缓冲区应存放在不同的内存中。增益立即切换，无平滑处理，也不分配内存。请提供有限的采样值，并选择使输出保持有限的增益。

<a id="ramp-gain-across-block-boundaries"></a>
## 跨音频块渐变增益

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

增益从上一帧的值按线性振幅变化到目标值。事件所在的帧完成第一步，渐变的最后一帧应用目标值。如果渐变期间收到新事件，则从上一帧实际应用的增益开始新的渐变。长度为零帧时立即应用目标值。

每个音频流使用一个平滑器，并在块之间保留该实例。事件按严格递增的帧偏移量传入，块内偏移从零开始。位于块边界的事件应移至下一个块的零偏移处。空块不会推进渐变。重置会取消渐变并指定下一帧的增益。处理不分配内存，并会在写入前验证全部事件。

<a id="map-scheduled-gain-to-audio-blocks"></a>
## 将计划的增益变更映射到音频块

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

请在音频回调之外注册按帧位置严格递增的计划点。位置使用同一宿主时钟中的无符号 64 位绝对帧编号。每次查询都会提取块内的计划点，包括首帧。位于块结束边界的点归入下一个块。

将写出的事件传给平滑器。查询不分配内存。容量不足时会返回所需的事件数，并保持输出数组不变。增大容量后可重新查询同一块。使用空指针和零容量可查询所需事件数。

替换计划表时，请与块查询操作同步。查询可以重复，也可以按不同的顺序执行。如果块的最后一帧超出 64 位范围，将返回参数无效状态。

<a id="restore-gain-after-a-seek"></a>
## 跳转播放位置后恢复增益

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

在即将播放的首帧之前恢复状态，初始值取帧零之前有效的增益。恰好位于跳转目标帧的事件由正常的块查询返回。恢复过程处理此前的增益点，直接跳过点与点之间的区间，无需重放音频。请在音频回调之外调用，并将计划表修改和平滑器访问与播放同步。恢复范围是增益平滑器。

<a id="delay-a-stream-across-blocks"></a>
## 跨块延迟音频流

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

在音频回调之外为每个音频流准备一个实例。提供以 Hz 为单位的采样率、以帧为单位的最大块长度以及声道数。最后一个参数是以整帧计的延迟。准备操作会分配内存并清空历史。设置无效时返回 false，内存分配失败时传递异常。两种失败均保留原有配置和历史。

就地处理交错存储的 Float32 帧。延迟会跨调用保留历史，因此将相同音频流分成不同长度的块，输出也相同。开头的帧为静音。处理阶段不分配内存。未经准备、块过大或块非空但指针为空时，返回 false，并保留缓冲区和历史。准备完成后，可传入空指针表示的空块。

重置操作清空历史并保留配置。请在音频回调之外重置，并按顺序访问同一个实例。宿主可输入零值以读出尾部信号，并自行决定延迟信号的路由。

<a id="process-separate-channel-buffers"></a>
## 处理分声道缓冲区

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

每个声道传入一个可写 Float32 数组。各数组包含相同的帧数，且内存区域不得重叠。非空块中存在空声道指针时，会在修改音频或处理状态前返回失败。空块可以使用空的声道数组指针。

Gain Smoother 和 Delay 的原地处理在遇到声道缓冲区重复或部分重叠时，也会在修改音频、渐变状态或延迟历史之前拒绝调用。

增益平滑器和延迟在不同缓冲区布局之间共享处理状态。如果在块之间切换布局，请保持声道顺序一致。延迟的声道数还必须与准备时的设置相同。处理会在原缓冲区中完成，无需分配内存或重新排列音频。

<a id="write-to-separate-output-buffers"></a>
## 写入独立输出缓冲区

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

增益平滑器和延迟均接受一组输入声道指针和一组输出声道指针。每个指针指向包含指定帧数的缓冲区。同一声道的输出可以与其输入完全相同，因此一个块可以混合原地处理与独立输出。其他重叠会被拒绝，包括部分重叠和跨声道重叠。各输出声道必须互不重叠。

请将指针数组和事件列表与音频采样内存分开。写入或改变处理状态之前会执行验证。独立输入的采样值保持不变，处理时不分配内存。空块可以使用空的指针数组。

<a id="build-the-optional-clap-gain-effect"></a>
## 构建可选的 CLAP 增益效果器

先按上述命令构建和安装核心库。CLAP 示例是独立的 CMake 项目，使用官方 CLAP 头文件与已安装的 Portable DSP 目标。已验证的头文件标签是 [CLAP 1.2.7](https://github.com/free-audio/clap/tree/1.2.7).

如果把 CLAP 示例复制到另一个工作目录，请保留相邻的 `examples/common` 目录，供参考宿主测试使用。

```sh
git clone --depth 1 --branch 1.2.7 https://github.com/free-audio/clap.git clap-sdk
cmake -S examples/clap -B clap-build -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_PREFIX_PATH="$PWD/install" -DCLAP_INCLUDE_DIR="$PWD/clap-sdk/include"
cmake --build clap-build --config Release
ctest --test-dir clap-build -C Release --output-on-failure
```

CLAP 参考宿主可复现共用的立体声处理链。宿主从加载的模块读取 Gain 参数 ID，按采样帧位置自动化控制增益，然后将插件输出送入已安装的 Portable DSP 低通滤波器与延迟。在 44.1、48 和 96 kHz 下使用 1、3、7、16 帧分块，比对相同的波形计算结果与复位后的静音。独立 DAW 与音频设备时序需另行验证。

```sh
ctest --test-dir clap-build -C Release -R "^portable_dsp_clap_planar_chain_host$" --output-on-failure
```

<a id="check-a-traced-planar-chain-in-a-host"></a>

### 在宿主中核对平面处理链的跟踪录音

启用跟踪后，CLAP 模块运行同一立体声低通和延迟处理链。验证工具从宿主时间线的第 0 帧开始比对 48 kHz 的 96,000 个立体声帧，分别报告回调耗时和 PCM 容差。在 DAW 中将生成的 WAV 放在第 0 帧，插入模块，连续播放至少两秒。关闭或停用插件以写出跟踪记录。

以 `PORTABLE_DSP_CLAP_NOTE_TRACE=ON` 构建，将 `PYTHONPATH` 指向 `sdk/python/src`，并创建空录音目录。启动参考宿主与 DAW 时使用相同环境变量。

```sh
python examples/sdk/check-planar-chain-callback.py --prepare FIXTURE
export OSTF_CLAP_PREPARED_GAIN_STEPS=FIXTURE/gain-steps.txt
export OSTF_CLAP_NOTE_TRACE_DIR=CAPTURE
export OSTF_CLAP_CALLBACK_TIMING=1 OSTF_CLAP_CALLBACK_PCM=1
CLAP_BUILD/portable_dsp_clap_test CLAP_BUILD/portable_dsp_planar_chain_clap_fixture.clap --planar-chain-transport
python examples/sdk/check-planar-chain-callback.py --capture TRACE.json PCM.f32
```

从完整 SDK 仓库构建示例时，CTest 可一次生成输入、捕获回调并比对波形。设置 `CLAP_VALIDATOR_EXECUTABLE` 后还会注册独立 CLAP 验证。

```sh
ctest --test-dir clap-build -C Debug -R "portable_dsp_clap_planar_chain_(transport|validator)" --output-on-failure
```

在 Windows 上使用 MinGW 构建时，编译器运行库会静态链接到 CLAP 模块中。宿主的 `PATH` 无需包含编译器的 DLL 即可加载模块。分发二进制文件时，请附上适用的工具链运行库许可声明。

使用 MinGW 构建的参考宿主也会静态链接编译器运行库。运行参考宿主测试和独立验证器时，CTest 将 `PATH` 限制为 Windows 系统目录。请使用绝对路径配置验证器。

测试宿主加载已构建的模块，并检查立体声 Float32 处理，包括独立输入输出和原地处理。Gain 参数使用线性振幅。自动化在指定帧生效，同一帧有多个变更时采用最后一个值。

此预览包含一个增益参数和立体声音频端口。真实 DAW 验证和自定义界面有待后续实现。分发模块时，请保留 Portable DSP 与 CLAP SDK 的 MIT 许可证声明。

<a id="save-and-restore-the-clap-gain"></a>
## 保存并恢复 CLAP 增益

CLAP 状态扩展保存当前增益，并在宿主重新加载工程或复制实例时恢复。加载成功后，宿主显示的增益会更新，并从下一个音频块的起点开始生效。宿主自动化仍可在该块内设置新的值。

预览版使用 12 字节记录。记录先保存标识符和版本，再将线性振幅保存为小端 IEEE Float32。测试宿主验证分段读取和写入。不支持的版本、无效的增益、不完整的记录或尾部多余字节都会在更改当前增益之前被拒绝。

测试宿主还会暂停正在处理的音频块，在主线程重新载入已保存的增益，然后继续处理该块。已经开始的自动化仍作用于当前块，恢复的增益从下一个音频块开始生效。

```text
0..3   PDSG
4      1
5..7   00 00 00
8..11  gain as Float32 LE
```

<a name="clap-lookahead-limiter"></a>

<a id="report-lookahead-latency-to-a-clap-host"></a>
## 向 CLAP 宿主报告前瞻延迟

同一构建会生成独立立体声 Float32 效果器 `portable_dsp_limiter_clap.clap`。预览中的采样峰值上限为 0 dBFS，前瞻约 1 ms 并向上取整到帧，释放时间为 10 ms。模块处于激活状态时配置保持固定。

| 采样率 | 前瞻 |
| ---: | ---: |
| 48 kHz | 48 帧 |
| 44.1 kHz | 45 帧 |

激活时模块准备 Portable DSP 处理器，通过 `clap.latency.get` 报告延迟，并在值变化时调用宿主的 `changed`。宿主可据此对齐其他轨道。Windows 测试宿主验证了通知、输出位置和重置。clap-validator 0.4.1 的结果为 18 项通过、26 项跳过、零失败、零警告。制作 DAW 和实时性能尚待验证。 [限制器模块源码](../../../../../sdk/portable-dsp/examples/clap/limiter_plugin.cpp)

参考宿主还在 48 kHz 和 44.1 kHz 下处理相同的立体声峰值，分别使用三个 64 帧块和九个大小不一的块。启用前瞻延迟时，测试会检查输入输出缓冲区分离和原位处理两种方式能否得到完全一致的输出。

x86-64 上的 CLAP 适配器会在音频回调中将 Float32 次正规数当作零，并在处理成功或失败后恢复宿主线程的浮点状态。Windows 测试确认正负次正规采样通过延迟后均为静音，拒绝无穷大输入时也会恢复状态。

<a id="clap-sidechain-compressor"></a>

<a id="try-the-optional-clap-sidechain-compressor"></a>
## 试用可选的 CLAP 侧链压缩器

将音乐接到立体声主输入，并将人声或鼓的触发信号送入单声道 Sidechain。两个输出声道共用一个增益。检测信号静音后，增益逐渐恢复。

```mermaid
flowchart LR
    Music["立体声音乐"] --> Compressor["联动压缩器"]
    Sidechain["单声道检测"] --> Compressor --> Output["立体声输出"]
```

示例使用 Float32，默认阈值为 −18 dBFS、压缩比 4:1、立即起音和 50 ms 释放。立体声主输入和输出支持原地处理。检测信号使用独立的只读缓冲区。模块在激活时准备压缩器，并从音频回调直接调用。

使用上面的独立 CLAP CMake 项目。参考宿主会检查检测端口，并将整块和分块处理结果与 C++ 压缩器对照。 [C++](../../../../../sdk/portable-dsp/examples/clap/sidechain_plugin.cpp)

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_sidechain_clap portable_dsp_clap_test
ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain --output-on-failure
```

运行 `ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain_benchmark -V` 可查看回调测量结果。参考宿主使用单声道侧链，在 48 kHz 和每块 256 帧的条件下对照直接调用 C++ 的立体声 Float32 输出。预热后每条路径测量 20,000 次，输出中位数、p95、p99、最大值及超过约 5.33 ms 块周期的次数。这些是测试机上参考宿主的观察值。

要测量 44.1 kHz、每块 64 帧，请运行 `ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain_benchmark_44100 -V`。要选择其他配置，请在参考宿主的模块路径后传入 `--sidechain-benchmark RATE_HZ BLOCK_FRAMES`。两条路径使用相同的采样率与块大小。

运行 `ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain_automation_benchmark -V` 可测量带自动化的处理时间。64 帧测试以 −18 dBFS 和 4:1 开始，在第 16 帧同时切换为 −24 dBFS 和 6:1。测试检查切换前一帧和切换帧的增益，再与使用等效曲线的 C++ 直接调用对照两个声道。若要指定其他配置，可在参考宿主中使用 `--sidechain-automation-benchmark RATE_HZ BLOCK_FRAMES`，每块至少四帧。

参考宿主的功能测试在已准备的 8 帧块内每帧发送两个参数。测试也将同一自动化拆成 3、1、4 帧三块，并逐个核对 Float32 输出样本是否与直接 C++ 曲线匹配。同时检查主输入与检测信号缓冲区是否被改动。

运行 `python -B examples/sdk/tools-editing/check_clap_sidechain_parameter.py CLAP_HOST SIDECHAIN_MODULE --saved-automation` 可回放保存的阈值与压缩比阶跃曲线。48 kHz 样例重新打开两个 WAV，并根据变速后的时间轴换算 Source Tick。Tick 5 的精确位置为 3.5 帧，舍入到第 4 帧。完整 8 帧块以及 3、1、4 帧的分块输出均匹配直接 C++ 的 Float32 输出。回放后也核对 OSTFP 字节。

用 `npm --prefix sdk/typescript run build` 构建 TypeScript SDK，再向已保存自动化的测试命令添加 `--compare-js`。Python 和 TypeScript 会核对采样帧位置及原生参数值。两者分别打开 CLAP 进程，并逐字节对照立体声 Float32 PCM。

同一命令还检查 44.1 kHz 的原生放置。单声道检测信号从精确的 2.5 帧开始，在第 3 帧使用首个插值样本。两套 SDK 解析已保存的 WAV 裁剪范围和设备曲线，并逐字节核对检测信号与输出 PCM。

用 `--export-automation DIRECTORY` 保存回放证据。两个采样率目录各包含 `source.ostfp`、`curve.json` 和 `output.f32le`。使用同一脚本，传入 CLAP 参考宿主和模块并指定 `--verify-automation DIRECTORY`，即可在新进程中重新打开每个 OSTFP 并核对事件与 PCM。探针须确认状态恢复成功，之后才会收到渲染请求。

使用已安装的 SDK 验证时，将 `OSTF_TEST_INSTALLED_PYTHON` 设为隔离安装的 wheel 目录，将 `OSTF_TEST_INSTALLED_NPM` 设为隔离安装的 npm 软件包目录。未设置时，检查器使用工作树中的 Python 源文件和 TypeScript 构建。

发行验证会比较两种采样率下的变更帧位置、阈值和压缩比，并检查输出 PCM 是否在跨平台容差内。

<a id="clap-sidechain-controls"></a>

<a id="automate-and-save-the-sidechain-settings"></a>
### 自动化并保存侧链设置

| ID | 参数 | 范围 | 分辨率 |
| --- | --- | --- | --- |
| 0 | 阈值 | −120 至 24 dBFS | 1/256 dB |
| 1 | 压缩比 | 1:1 至 1000:1 | 1/64 |

宿主按采样偏移发送变更。同一偏移的变更按事件顺序合并，新曲线在该帧生效，检测包络保持连续。保存插件状态时会记录两项设置，加载后从下一处理块开始生效。损坏的状态或失败的音频块会保留当前设置。

参考宿主保存 −12 dBFS 的阈值和 2:1 的压缩比，并在激活新实例之前载入设置。使用相同的立体声主输入和单声道检测信号时，两个实例的输出都与直接调用 C++ 压缩器的输出逐样本一致，分块处理时也一样。

处理音频时载入状态，正在处理的块可以继续使用已接收的自动化事件，下一个块则以载入的设置开始。参考宿主将检测电平固定为 0 dBFS，确认自动化块衰减 3 dB，下一个块衰减 6 dB。

OSTF Tools 示例从宿主参数目录读取以 dBFS 表示的阈值和以 `:1` 表示的压缩比。预览保留设置和 PCM。检测信号有效时，应用与撤销会改变选中的参数和 PCM。检测信号静音时，立体声主输入原样输出。 [参考示例](../../../../../examples/sdk/tools-editing/check_clap_sidechain_parameter.py)

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_parameter.py CLAP_HOST SIDECHAIN_MODULE --checkpoint
```

使用 `--checkpoint` 时，宿主将修改后的 CLAP 状态保存到 OSTFP，在新进程中按设备 ID 恢复同一混音通道上的两个实例。宿主沿 Production Session 侧链连接找到绑定的单声道 WAV，并核对保存的端口 ID 与实际 CLAP 输入。另一实例的检测输入接收静音。撤销将恢复原始 ZIP。

测试重新打开六种已保存的检测设置，每种处理一帧。源通道推子增益减半时，推子前样本为 −0.5，推子后为 −0.25。连接增益约为 +6.02 dB 时恢复为 −0.5。静音跟随与连接启用设置决定检测输入何时收到静音。

释放测试从 OSTFP 中分别恢复立体声主输入和单声道检测输入的 WAV 区域。两个素材从各自不同的源偏移处读取 4,500 帧。在检测信号首次变为静音时切分，随后按 127 帧处理，结果与整块处理逐样本一致。释放结束后，输出与恢复的立体声主输入一致。

如需使用 JavaScript SDK 比较同一个保存的工程，运行 `npm --prefix sdk/typescript run build` 构建 SDK，再在命令后加上 `--compare-js`。两个 SDK 解析出相同的通道、设备、端口和 WAV 裁剪区间。独立的 CLAP 进程产生逐字节一致的 Float32 立体声输出。

保存的 CLAP 插件不可用时，参考宿主报告插件缺失，并按保存的策略处理预听。`preserveAndBypass` 播放未经处理的主输入，`preserveAndSilence` 播放静音，`reportAndPreserve` 保留设置并停用预听。选择插件时同时核对格式和 ID。三种策略均可在修改乐曲标题并保存工程后，使用重新可用的原插件复现处理音频。

添加 `--export-replay NEW_DIR` 可保存 `release.ostfp`、`reference.f32le` 和 `receipt.json`。离线检查器验证保存的路由、状态、WAV 裁剪区间和音频采样。验证其他宿主时，可通过 `--host-pcm` 提供其 4,500 帧无头交错立体声 Float32 小端 PCM 输出。GitHub 验证任务将参考文件上传为 `portable-dsp-clap-sidechain-replay`。

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_evidence.py NEW_DIR --host-pcm HOST_OUTPUT.f32le
```

使用 `--write-host-receipt` 以及 `--opened-archive`、`--host-name` 和 `--host-build`，将比较结果保存到新的 JSON 文件。`--verify-host-receipt` 可用 PCM 和提交的输入 OSTFP 重新核对记录。宿主的名称、构建版本和输入文件由提交方提供。DAW 内部路由恢复会标记为未验证。

宿主还可通过 `--host-routing-observation` 提交运行时路由记录。检查器将实际检测端口、源通道、设备状态和两个 WAV 裁剪区间与保存的工程核对，并将记录与采集的 PCM 绑定。回执记录其与参考工程是否一致。DAW 内部恢复仍需另行验证。

回放验证材料包含 `after-save` 采集。参考宿主通过 OSTF Tools 在 OSTFP 中保存 −12 dBFS 阈值和 2:1 压缩比，并在新进程中重新打开工程。使用 `--verify-saved-reopen` 检查前后两次采集、状态变化以及保留的路由和音频素材。

验证其他宿主时，打开 `release.ostfp`，应用相同的两个值，另存为新的 OSTFP，再重新打开后导出 PCM。生成记录时，用 `--opened-archive` 指定原文件、用 `--host-saved-archive` 指定重新打开的文件、用 `--host-pcm` 指定导出的 PCM。ZIP 成员的顺序可以不同。检查器核对状态、路由、两个输入、未编辑的成员及重新打开后导出的 PCM。

如需自动化，请在 `run_clap_sidechain_host.py` 命令的末尾使用 `--host-adapter` 指定适配器程序和参数。运行器在独立进程中调用 `save INPUT SAVED CHANNEL DEVICE` 和 `reopen SAVED PCM ROUTING CHANNEL DEVICE`。适配器在第一次调用时写出编辑后的 OSTFP，第二次调用时写出 Float32 PCM 和路由记录。JavaScript 参考适配器在操作名称之前接收 CLAP 探针和模块的路径。

```sh
python -B examples/sdk/tools-editing/run_clap_sidechain_host.py REPLAY_DIR NEW_DIR \
  --host-name "JavaScript CLAP reference adapter" --host-build BUILD \
  --host-adapter node examples/sdk/tools-editing/clap-sidechain-reference-adapter.mjs CLAP_HOST SIDECHAIN_MODULE
```

Linux、macOS 和 Windows 的 CI 使用同一个检查程序进行保存、重新打开和验证。macOS 和 Windows 的产物同时包含参考数据与适配器保存的结果。 `macos-clap-sidechain-evidence` · `windows-clap-sidechain-evidence`

跨平台任务重新验证各平台的结果，并比较编辑前、保存后和适配器重新打开后的工程内容和立体声 PCM。`clap-sidechain-cross-platform-comparison` 报告保留各平台的二进制文件标识，并记录每次采集的最大采样差值。

参考测试还保存一项 Production 编辑，将检测输入的连接增益降低约 6.02 dB。重新打开后，检测信号的振幅减半，压缩器对立体声主输入的衰减减弱。测试逐字节核对插件状态、乐曲和 WAV 文件。

独立 C++ 可以在分声道侧链重载中传入排序后的 `CompressorCurveEvent`。最后一条曲线在下一次成功调用时延续。重置清空检测包络并保留曲线。 [C++](../../../../../sdk/portable-dsp/include/portable_dsp/compressor.hpp)

运行 `portable_dsp_sidechain --curve` 可以查看两个处理块的样本值。单声道检测信号保持为 1.0。在第一个块的第二个样本之前改变阈值和压缩比，左声道输出从 0.25 降至 0.0625。第二个块没有新事件，左声道输出仍为 0.0625。 [独立 C++ 示例](../../../../../sdk/portable-dsp/examples/standalone/duck_stereo.cpp)

<a name="clap-sine-instrument"></a>

<a id="build-a-standalone-clap-sine-instrument"></a>
## 构建独立 CLAP 正弦音源

同一可选构建会生成 `portable_dsp_sine_clap.clap`。模块提供一个 MIDI 1.0 音符输入及立体声 Float32 输出，直接使用已安装 Portable DSP 的 `SineVoice`。

MIDI 键 69 对应 440 Hz，其他键按半音计算。力度将振幅缩放到最高 0.25。较新的音符替换旧音符，只有匹配频道与键的 note-off 才释放当前音符。MIDI 零力度 note-on 也作为 note-off 处理。起音 1 ms，释放 10 ms，均向上取整为整帧。

宿主提供可自动化的 `Output Gain`，ID 为 0，线性范围为 0 至 1。默认值 1 保留力度设定的音量。全局参数事件在其采样位置应用到两个声道；同一位置以最后一个值为准。每个块最多支持 256 个不同的增益位置。处理之外通过 `flush` 提交的值会在下一块生效。CLAP 状态流保存当前输出增益，可在新实例激活之前加载。MIDI 音符、振荡器相位和包络是播放期间的临时状态。成功恢复后会请求宿主重新读取参数，已经开始处理的旧块无法覆盖恢复后的值。

```text
0..3   PDSS
4      1
5..7   00 00 00
8..11  Output Gain · Float32 LE
```

预览支持 1 Hz 至 768 kHz，每块最多处理 256 个 MIDI 1.0 音符消息。低采样率下跳过达到奈奎斯特频率的音符以避免混叠。测试宿主核验了 48 kHz 的时序与立体声输出，以及 8 kHz 下超出频率范围的音符过滤。制作 DAW 和实时性能尚待验证。 [CLAP 音源源码](../../../../../sdk/portable-dsp/examples/clap/sine_plugin.cpp)

<a name="clap-polyphonic-sine-instrument"></a>

<a id="build-the-eight-voice-clap-instrument"></a>
## 构建八声部 CLAP 音源

同一可选构建还生成 `portable_dsp_sine_poly_clap.clap`，其独立 ID 为 `org.ostf.portable-dsp.sine-poly-preview`。MIDI 通道与琴键的组合标识单个音符，声部在释放期间仍占用；八个声部均占用时会跳过额外的 note-on。每个声部的峰值最高为 0.125，再应用全局 `Output Gain`。状态流前四字节为 `PDSP`，其余布局与单声部相同。Windows 宿主验证了同时发声、独立释放、超限音符和增益恢复。

<a name="clap-sine-pitch-bend"></a>

<a id="send-midi-pitch-bend-to-the-standalone-clap-instruments"></a>
### 向独立 CLAP 乐器发送 MIDI Pitch Bend

两个音源通过现有 MIDI 端口接收 MIDI 1.0 Pitch Bend。弯音轮位置按通道保留，14 位值的两个端点分别对应上下两个半音。持续音在事件帧改变频率，并保持相位和振幅包络连续。重置会将所有通道恢复到中心。

测试中，弯音通道依次约为 493.88、440、392.00 Hz。复音测试的另一个通道保持 440 Hz。CLAP 输出与独立 DSP 的采样逐个比较。 [C++](../../../../../sdk/portable-dsp/examples/clap/host_test.cpp)

<a id="clap-sine-note-volume"></a>
<a id="change-the-volume-of-one-held-midi-note"></a>
### 调整正在发声的单个 MIDI 音符音量

两个模块通过 CLAP 音符音量事件控制端口 0 上正在发声的 MIDI 音符。明确指定通道、键和 `note_id: -1`，将大于 0 且不超过 4 的倍率应用到由原始力度决定的增益。通道、键或端口通配符及宿主音符 ID 不在此 MIDI 示例的范围内。

一次处理 128 帧与两次处理 64 帧的输出相同，也与独立 DSP 的输出一致。其他通道的增益保持原样。

<a id="clap-sine-note-tuning"></a>

<a id="retune-one-held-midi-note"></a>
### 调整持续发声的单个 MIDI 音符

使用相同的显式 MIDI 地址发送 `CLAP_NOTE_EXPRESSION_TUNING`。每个事件会替换相对按键的音高偏移，范围为 −120 到 +120 半音。偏移与通道弯音叠加，例如 A4 的通道弯音为 +2 半音、音符偏移为 +0.5 半音时，总偏移为 +2.5 半音。`note_frequency` 在事件所在帧改变频率，并保留相位和包络。音符开启时清零该音符的偏移。如果持续发声音符的目标频率达到奈奎斯特频率，整个块会被拒绝。 [CLAP](https://github.com/free-audio/clap/blob/1.2.7/include/clap/events.h#L180-L183)

<a id="clap-native-note-id"></a>

<a id="address-stacked-notes-by-clap-note-id"></a>
### 用 CLAP 音符 ID 区分重叠音符

构建 `portable_dsp_sine_native_clap`，即可测试使用 CLAP 原生音符事件的八复音参考乐器。通过端口 0 发送两个 `NOTE_ON`，使用相同的通道和按键以及不同的音符 ID。向第一个 ID 发送 +1 半音的调音事件，向第二个 ID 发送 0.5 倍的音量事件。参考宿主将混合输出与两个独立 DSP 声部逐样本对比。与音符开启位于同一帧的调音和音量事件决定起始音高与起音电平，宿主发送事件的先后顺序无关。若同一属性有多个值，则采用匹配该音符的最后一个有效值。

释放结束、强制停止或因八复音上限无法接收新音符时，乐器会发送带原地址的 `NOTE_END`。宿主队列已满时，将在后续回调的第 0 帧重试。超出范围的表情值或达到奈奎斯特频率的调音请求会保留声部当前的发声。 [CLAP](https://github.com/free-audio/clap/blob/1.2.7/include/clap/events.h#L47-L83)

要重放块边界场景，请运行 `ctest --test-dir clap-build -C Release -R portable_dsp_clap_sine_native_host --output-on-failure`。参考宿主将 640 个立体声帧与五个独立渲染的声部对比，改变释放结束和强制停止附近的块边界，并检查全部五条 `NOTE_END` 消息。宿主暂时拒绝同一时刻的两条通知之一时，仅在下一次回调重发被拒绝的通知。

要将实际 CLAP 输出与独立 C ABI 渲染器对比，请构建 CLAP 示例，并以 `PORTABLE_DSP_BUILD_C_API=ON` 安装 Portable DSP。从 Portable DSP 源码目录将构建好的宿主、原生音符模块及已安装的共享库传给对比脚本。添加 `--output comparison` 可在新目录中保留两条路径的 PCM16、紧凑 PCM24 WAV 和 C ABI 音符程序。

```sh
python examples/clap/compare_native_wav.py "$host" "$module" "$library" --output comparison
```

添加 `--audition` 可以渲染 1.408 秒的试听版本。该选项延长音符时序，并保留乐器的起音和释放设置。可以听到持续音的音高变化、和弦后的短暂停顿，以及末尾持续音被强制停止。要保留此版本的 WAV，请将 `--output comparison` 替换为 `--audition --output audition`。

输出目录还包含根据 C ABI 音符程序生成的 `notes.svg`。每行对应一个音符 ID。音高和增益变化标在指定帧上。浅色区段表示音符关闭后的释放，红色标记表示立即停止。

底行显示已保存的 CLAP PCM24 WAV 在每个窗口内跨两个声道的最大绝对样本。试听版本每个窗口为 384 帧（8 ms）。`peaks.json` 保存精确的 PCM 整数值，图中显示四舍五入后的线性满刻度比值。

![同一帧轴上的五个试听音符和实测 PCM24 峰值](../../../../../sdk/portable-dsp/examples/clap/audition-note-timeline.svg)

<a id="clap-audition-effects"></a>

<a id="apply-an-effect-chain-to-the-audition"></a>
### 为试听版本应用效果链

导出试听 WAV 后，将其中的 `clap-24.wav` 传给此示例。通过已安装的 C ABI 应用 880 Hz 高通，再用独立 WAV 工具应用 0.5 倍线性增益。对输入和输出采用相同的 384 帧窗口测量，并与中间及最终 WAV 一起保存 `before-after.svg`。

```sh
python examples/clap/process_audition_wav.py "$library" "$wavTool" audition/clap-24.wav effects
```

示例验证不同块大小的滤波样本一致，以及第二级按 PCM 舍入将振幅减半。最后的 A4 音符中，实测输出 RMS 为输入的 22.28%，根据滤波响应与增益得到的理论值为 22.35%。

![高通和 0.5 倍增益处理前后实测的 PCM24 峰值](../../../../../sdk/portable-dsp/examples/clap/audition-effect-peaks.svg)

<a name="measure-polyphonic-clap"></a>

<a id="measure-the-eight-voice-callback"></a>
### 测量八声部音频回调

可选计时模式在参考宿主的普通线程上运行，采样率为 48 kHz，每块 256 帧。每种情况先预热 128 块，再计量 20,000 次处理调用的实际用时，同时核对直接调用与 CLAP 输出的采样是否一致。

```sh
./clap-build/portable_dsp_clap_test \
  ./clap-build/portable_dsp_sine_poly_clap.clap --sine-poly-benchmark
```

在搭载 Core i5-6600 的 Windows 上运行三次，八声部直接处理的中位数为 24.1 至 24.3 µs，CLAP 为 23.8 至 24.0 µs。CLAP 的第 99 百分位为 62.2 至 148.3 µs。每次 20,000 个调用中有 29 至 34 次超过 5.333 ms 的缓冲周期。生产 DAW 中的用时尚未验证。

<a id="run-independent-clap-validation"></a>
## 运行独立 CLAP 验证

如需将独立验证添加到 CTest，请指定已核验的可执行文件路径。可执行文件来自 [clap-validator 0.4.1 发行版](https://github.com/free-audio/clap-validator/releases/tag/0.4.1)。继续使用已配置的 CLAP 构建目录。

```sh
cmake -S examples/clap -B clap-build -DCLAP_VALIDATOR_EXECUTABLE="/path/to/clap-validator"
ctest --test-dir clap-build -C Release -R portable_dsp_clap_validator --verbose
```

Windows 上运行了完整的验证套件。32 项通过，12 项跳过，无失败。通过的测试包括参数自动化、无效状态输入，以及保存和重新加载状态后的可复现性。实际 DAW 中的验证是独立的步骤。

<a id="compatibility-and-distribution"></a>
## 兼容性与分发

API 目前以源码预览形式提供。请使用消费端的编译器和运行时构建库。预览版不保证跨工具链的 C++ ABI 或浮点结果一致。API 变更时请重新构建消费端，并随分发版本记录提交标识。

复制整个目录即可在其他项目中从源码构建。核心库的构建与安装包不依赖 OSTF 文件或插件 SDK。预览版包含增益、有状态的固定延迟和独立的 C++ 示例。可选的 CLAP 示例需单独构建。VST3 和 AU 适配器仍在开发计划中。

代码和示例使用 MIT 许可证。分发库或源码时，请保留许可证声明。 [License](../../../../../sdk/portable-dsp/LICENSE)

<a name="streaming-dc-block"></a>

<a id="remove-dc-from-a-live-stream"></a>
## 抑制实时输入中的直流分量

用 `design_first_order_high_pass` 获取系数，在同一采样率下准备 `Biquad`，并在连续块之间复用。截止处为 −3 dB，直流增益为 0。截止频率须大于 0 且小于奈奎斯特频率。参数无效或舍入后不稳定时返回空 `optional`。独立示例以 48 kHz 处理恒定立体声输入，截止频率为 20 Hz。已有 WAV 工具还可按整个文件的均值去除偏移。 [C++ API](../../../../../sdk/portable-dsp/include/portable_dsp/biquad.hpp) · [C++ example](../../../../../sdk/portable-dsp/examples/standalone/remove_dc.cpp)

100 毫秒后，左右声道分别约为 +8.73 × 10⁻⁷ 和 −4.36 × 10⁻⁷。分别用 257 帧和 1024 帧处理，所得采样完全一致。

可选 ABI 1 函数 `portable_dsp_c_design_first_order_high_pass` 为现有 C Biquad 填写系数记录。设计无效时返回 `PORTABLE_DSP_C_INVALID_ARGUMENT` 并保留原记录。 [C API](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [C example](../../../../../sdk/portable-dsp/examples/c-api/main.c)

```c
portable_dsp_c_biquad_coefficients coefficients;
portable_dsp_c_biquad* filter = NULL;
int32_t status = portable_dsp_c_design_first_order_high_pass(48000, 20, &coefficients);
if (status == PORTABLE_DSP_C_OK) {
    status = portable_dsp_c_biquad_create(48000, 1024, 2, &coefficients, &filter);
}
```

独立 Python 应用可调用 `design_first_order_high_pass(library_path, sample_rate_hz=48000, cutoff_hz=20)`，并以相同采样率将返回值传给 `Biquad` 的 `coefficients`。 [Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_biquad.py)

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
### 对 PCM16 或 PCM24 WAV 应用高通滤波

支持单声道或立体声 PCM16 及每个样本占 3 字节的 PCM24。滤波器状态在各块间延续，输出保留位深和帧数。PCM24 的结果包含 `sampleBits: 24`。用 `--describe` 可查看 JSON 描述。 [WAV 命令](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_high_pass_wav.py)

```sh
python examples/c-api/portable_dsp_high_pass_wav.py --describe
python examples/c-api/portable_dsp_high_pass_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --cutoff-hz 20
```

<a name="standalone-high-pass-over-mcp"></a>

<a id="apply-high-pass-over-local-mcp"></a>
### 通过本地 MCP 应用高通滤波

共享库提供高通设计和 Biquad 时，本地 MCP 会列出 `portable_dsp_wav_high_pass`。传入 `source`、`destination` 和 `cutoffHz` 后，可获得新 WAV 的文件名和处理报告。 [MCP](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_delay_wav_mcp.py)

截止频率须低于输入采样率的一半。输入和输出文件名采用相对于服务器音频目录的路径。

```json
{"name":"portable_dsp_wav_high_pass","arguments":{"source":"input.wav","destination":"filtered.wav","cutoffHz":20}}
```

<a name="standalone-high-pass-measurement"></a>

<a id="measure-the-before-and-after-wavs"></a>
### 测量滤波前后的 WAV

在双服务器客户端中使用 `--high-pass-hz 20 --frames-per-window 1200`。48 kHz PCM16 样例的左声道输入恒为 0.25。25 毫秒和 75 毫秒起始的窗口中，输出峰值约为 0.010803 和 0.000031。最后一个单帧窗口测得 0。 [WAV comparison](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_delay_inspect_mcp.py)

要复现测量，请以 48 kHz 的立体声 PCM16 格式创建包含 4801 帧的 `constant.wav`。左声道的所有采样设为 `8192`，右声道设为 `-4096`。

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py \
  SHARED_LIBRARY examples/standalone/wav_gain_mcp.py WAV_TOOL \
  AUDIO_DIR constant.wav filtered.wav --high-pass-hz 20 --frames-per-window 1200
```

| 窗口起点 (ms) | 左声道输入峰值 | 左声道输出峰值 | 左声道输出 RMS |
| ---: | ---: | ---: | ---: |
| 0 | 0.25 | 0.249664 | 0.099642 |
| 25 | 0.25 | 0.010803 | 0.004306 |
| 50 | 0.25 | 0.000458 | 0.000186 |
| 75 | 0.25 | 0.000031 | 0.000009 |
| 100 | 0.25 | 0 | 0 |

前四个窗口各有 1200 帧，最后一个窗口只有 1 帧。滤波输出较小时，PCM16 量化可能将其舍入为零。

<a name="peaking-eq-biquad-project"></a>

<a id="reuse-a-peaking-eq-in-an-ostf-project"></a>
### 在 OSTF 项目中复用钟形均衡

用 `--peaking-eq` 运行比较示例可生成 6.0 项目，并将独立库设计的五个系数写入现有的 `biquad` 节点。处理图使用 48 kHz，分别处理 1,200 Hz 与 6,000 Hz 的测试信号，并比较两个 SDK 与独立原生运行时的输出。

```console
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --peaking-eq --output-directory peaking-eq-check
node examples/sdk/compare-high-pass-biquad.mjs peaking-eq-check
```

用 `--notch` 和新的输出目录比较中心频率为 60 Hz、Q 为 1 的陷波滤波器。两个 SDK 使用 OSTFP 中保存的相同系数处理 60 Hz 和 120 Hz 测试音。

<a name="band-pass-biquad-project"></a>
<a id="reuse-a-band-pass-in-an-ostf-project"></a>

### 在 OSTF 项目中复用带通滤波器

`--band-pass` 将中心 1,200 Hz、Q 为 5 的系数保存到现有 Serial Biquad。不同声道的 1,200 Hz 和 6,000 Hz 信号用于测量通带和衰减。

```console
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --band-pass --output-directory band-pass-check
node examples/sdk/compare-high-pass-biquad.mjs band-pass-check
```

在 Windows 上，两个 SDK 的 4,800 个立体声 Float64 帧完全一致，舍入为 Float32 后也与独立运行时相同。两个校验器均未报告诊断。

<a name="high-pass-biquad-project"></a>

<a id="reuse-a-designed-high-pass-in-an-ostf-project"></a>
### 在 OSTF 项目中复用高通滤波器

Python 示例将系数保存到 OSTF 的 `biquad` 节点，并以 48 kHz 处理 4800 个立体声帧。JavaScript 读取同一工程和输入。两者的 Float64 字节完全一致，舍入为 Float32 后也与原生 Biquad 相同。 [Python](../../../../../examples/sdk/compare-high-pass-biquad.py) · [JavaScript](../../../../../examples/sdk/compare-high-pass-biquad.mjs)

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
### 从 OSTFP 复现试听音频和效果

向示例传入原始试听文件 `clap-24.wav` 和独立处理后的 `high-pass-half-gain.wav`。原始 WAV 保存在 `assets/audition.wav` 并绑定到 Core 资源，880 Hz 高通滤波与 0.5 线性增益保存在 Portable DSP 附属文档中。

```sh
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --audition clap-24.wav high-pass-half-gain.wav --output-directory audition-project
node examples/sdk/compare-high-pass-biquad.mjs audition-project --audition
```

配置好两个 SDK 后，从仓库根目录运行。Python 重新打开 `filter.ostfp`，将包内 WAV 解码为 Float64 PCM 并送入处理图的 `main` 输入。JavaScript 根据 `receipt.json` 核对包内 WAV 和比较文件，再逐字节比较输出。在 Windows 上，两者的 67,584 个立体声帧完全一致。舍入为 PCM24 后，与独立 WAV 流程的最大差异为一个采样码值。独立流程在两个阶段之间也执行量化，处理图在两个阶段始终使用 Float64。

JavaScript 也会在渲染前解码绑定的 PCM24 WAV，并将 Float64 输入与 Python 的输入对照。即使更新了校验记录，示例也会拒绝被修改的对照 PCM。绑定的是 PCM16 WAV 或缺少 Core 资源绑定时，示例同样会停止处理。

可以试听对照目录中的 `output.wav`。这是从已保存处理图渲染出的 48 kHz 立体声 PCM24。校验记录保存它的 SHA-256，JavaScript 将 WAV 采样与自己的 Float64 输出舍入后的值逐一核对。Linux 检查通过后，`portable-dsp-ostfp-audition` 产物包含 WAV、OSTFP 和校验记录。

<a id="clap-audition-ostfp-levels"></a>

<a id="compare-the-archived-source-and-the-rendered-wav"></a>
### 比较包内原始 WAV 和渲染后的 WAV

使用独立的 WAV 检查工具测量两个文件。从 Core 绑定获取原始录音，并用渲染记录核对两个 WAV 的哈希。

```sh
python examples/sdk/preview-ostfp-audition.py audition-project WAV_TOOL audition-levels
```

包内原始录音保存为 `source.wav`。`levels.svg` 使用统一的时间轴和振幅刻度，柱形表示峰值，线条表示 RMS。`levels.json` 记录各声道每 384 帧区间的测量值，以及项目和 WAV 的哈希。在 Windows 上，处理前后每个声道的全文件 RMS 分别为 0.08593 和 0.02150，使用归一化线性刻度。

<a name="measure-polyphonic-clap-bends"></a>

<a id="find-active-regions-and-attacks"></a>
## 查找有声区间和起音

检查 8–48 kHz 单声道或立体声 PCM16 WAV 的一个声道，最长 60 秒。按 10 毫秒均方根窗口判断区间。降低 release 可保留轻弱尾音。短于 gap_ms 的间隙会合并，但不计入 min_active_ms。已有歌词对齐支持相同设置，默认保留原有边界。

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

起音检测将每个 5 毫秒窗口的均方根与前 20 毫秒比较。最初 20 毫秒不判定。必须同时达到 threshold 和 rise_db。前段为静音时分贝比值无定义。保留首个合格窗口，间隔内不重复触发。末尾可为短窗口。peakFrame 为窗口内峰值位置。标记不能区分爆点、鼓声和辅音。

<a id="preview-a-timed-lyric-track-from-a-wav"></a>
## 从 WAV 预览带时间的歌词轨道

选择人声声道和一种文本来源。不提供文本时用下一节的 Windows 语音识别器生成语句和词语候选。演唱识别精度尚未验证。已有歌词时用 UTF-8 文件，每个由停顿分开的片段一行。该模式无需识别器，按 10 毫秒均方根窗口检测区间并依次分配歌词，不核对词义。持续伴奏可能掩盖停顿。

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

支持 8–48 kHz、最长 60 秒的单声道或立体声 PCM16。provider 和 lines 二选一。均方根阈值范围为 (0,1]，gap_ms 为 10 到 60000 的整数。区间数与行数不同会引发 ValueError。即使一致也需审核边界。候选 JSON 保存源帧、结束位置、重复行、词置信度和 PCM 哈希。LRC 只保留文本及四舍五入到百分之一秒的开始时间。拒绝重复时间、方括号和从第 100 分钟开始的行。不覆盖已有文件或修改乐曲。

<a id="locate-spoken-words-in-a-wav"></a>
## 定位 WAV 中的语句和词语

在旁白录音中定位语句和词语。预先安装相应的听写语言，用 Windows PowerShell 和 .NET Framework 编译本地识别示例，再用 Python 3.11 或更高版本运行。选择单声道或立体声 PCM16 WAV 的一个声道，采样率 8–48 kHz，最长 60 秒。为每个录音片段指定图层名称。无需麦克风或网络服务。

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

在 JSON 的 words 中查找目标词。位置采用源音频从零开始的帧号，不含结束帧。图层名由调用方指定。词边界和置信度为估计值。结果包含所选 PCM 的哈希。无法唯一匹配语句或时间无效时引发 ValueError。没有识别结果时返回 no-recognition。缺少识别器或不支持该语言时操作失败。请在编辑前复核候选结果。音频和乐曲文件保持不变。

<a id="compare-a-take-with-background-noise"></a>
## 比较录音与背景噪声

选择一段纯环境声和一段含乐器的录音。每个片段的每个声道分别建立一个配置，只添加完全落在选区内的窗口。保持增益和采样率一致。可以比较效果器处理前后的同一频带，也可定位某频点首次达到最大功率的窗口。参考段中的音乐也会计入平均值。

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

示例在相同的合成噪声上加入 750 Hz 单音，每个频带汇总三个频点。正值表示测量段功率更大。差值无法单独确定声源或信噪比。音频保持不变。峰值位置表示窗口起点，无法精确定位事件样本。

<a id="check-an-independent-meter-and-measure-playback-cost"></a>
## 核对独立实现并测量播放开销

在 sdk/portable-dsp 中使用 Python 和 NumPy 2.3.5。参考实现根据滤波器参数计算 K 加权，直接卷积计算峰值，并对 PCM16 选区计算门限和百分位数。两者共用报告比较器。若无下一节的 CC0 录音，省略 --recording 和 --emit，并跳过比较命令。输出路径必须是新文件。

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

两种采样率和声道配置下，12 个生成选区与一段录音的差异均在 1e−7 LU 或 dB 以内。位置、计数、线性峰值完全一致。独立循环预热至少 3 秒后使用单调时钟测量每种设置的 4096 个块。全部 20 组数据见 examples/loudness-playback-windows.csv。81920 次调用中有 35 次超过块时长。结果受系统调度影响，不能据此判断 DAW 中是否发生音频中断。

<a id="compare-loudness-reports-between-hosts"></a>
## 在不同工作站之间比较响度报告

使用相同的单声道或左右立体声 PCM，在 44100 或 48000 Hz 下选择相同的源帧区间。区间起点重置滤波器，不重采样或混合声道。--report 添加测量条件和所选交错小端 float32 PCM 的 SHA-256。比较完整报告时音频、时钟、区间和单位必须一致。示例输出候选值减去参考值。仅允许双方同时缺失，不自动判定合格。

重新编译后从 sdk/portable-dsp 运行。第一条命令测量一秒，第二条测量整段录音。峰值检查使用 NumPy 2.3.5。录音需另行获取。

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

不支持的采样率或声道数返回两个零掩码。播放前完成准备，同一线程依次调用不分配内存的 push 和 read_live。快照将当前位置视作末尾，在滤波器副本上补零计算峰值。播放中不提供整体响度及通过门限的块数。离线使用 read 获取整体响度，read_range 获取 LRA。未验证宿主的实时期限。

Progress 以源帧表示从 start_frame 到 limit_end（指定上限）和 processed_end（已接收末尾）的左闭右开区间。拒绝输入不推进位置。loudness_end 和 maxima_end 表示完成的 100 和 10 毫秒步长末尾。Reading 仍使用选区相对位置。输入前无读数，空 WAV 选区报错。静音时线性峰值为零，dBTP 为空。静音或不足一窗时响度及对应位置为空。M 和 I 至少需要 400 毫秒，S 和 LRA 至少需要 3 秒。没有窗口通过门限时汇总值为空，只有一个有效窗口时 LRA 为 0 LU。与独立的 64 倍 FFT 插值相比，录音差值为 0.005879 dB，五个偏移脉冲的最大差值为 0.137762 dB。

<a id="measure-at-the-source-sample-rate"></a>
## 按原始采样率测量

分析 44.1 kHz 混音时，请重新编译程序并传入单声道或立体声 WAV 原件。读取文件头中的采样率，无需重采样。用最高响度区间的起始帧除以 sampleRateHz 即可得到秒数。原有的 48 kHz 示例仍可使用。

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

指定 44100 或 48000 Hz、一个或两个声道及正数帧上限。其他采样率会使 reset 返回 false 并保留原状态，WAV 读取器抛出 ValueError。--native-float 和 --trace 的末尾采样率参数默认为 48000。44.1 kHz 下四相插值以 176.4 kHz 估算峰值。单位振幅、11025 Hz、45° 的正弦波测得 +0.0453 dBTP。四组不同频率和相位的合成信号估算值介于 −0.2924 和 +0.0453 dBTP 之间。

<a id="compare-loudness-range-across-mixes"></a>
## 比较混音的响度范围

对同一首歌的相同区间比较压缩前后的响度范围。LRA 越小，安静与响亮段落之间的差异越小。请同时检查保留的窗口数。只剩一个窗口时结果也为 0 LU，难以反映整首歌的变化。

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

请重新编译程序。离线计算每 100 毫秒选取完整的 3 秒窗口，分配内存并排序。先对不低于 −70 LUFS 的窗口求平均功率，再剔除低于该平均值超过 20 LU 的窗口。百分位索引四舍五入，LRA 等于 P95 减 P10。没有有效窗口时上下限和范围均为空。最后一条命令需要 Python 3.11 或以上版本和单独授权的 ZIP，仅限内部非商业研究。

<a id="locate-the-loudest-windows"></a>
## 定位响度最高的区间

要复查鼓点或持续乐句，请将起始帧除以 sampleRateHz 得到秒数。重新编译下方示例即可读取 Reading 的四个新字段。自重置起，每 10 毫秒比较完整窗口，相同最大值取最早位置。静音或时长不足时无值。当前读数和门限仍按 100 毫秒更新。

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

仅供内部非商业研究。请使用 Python 3.11 或更高版本以及另行获得许可的 ZIP。程序核对 SHA-256 后读取数据，不播放音频。60 个立体声文件通过了第 1–5、7–23 项的绝对值检查。未检查多声道第 6 项、相对显示及响度范围。

<a id="measure-loudness-and-true-peak-at-48-khz"></a>
## 测量 48 kHz 音频的响度和真峰值

导出前检查单声道或立体声混音。运行 C++17 示例可测量两个合成信号。测量自己的 48 kHz PCM16 或 PCM24 WAV 时，将已编译程序的路径传给 Python 读取示例。Windows 下请加上 .exe 扩展名。分块读取，不改变原音或采样率。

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

以 100 毫秒为步长测量最近完整的 400 毫秒和 3 秒窗口。整体响度只计算通过两道门限的完整窗口。静音、没有合格窗口或时长不足时对应值为空。峰值包含尾段，并在插值器副本上补零计算尾部。理论峰值为 0 dB 的 12 kHz 正弦波测得 +0.0447 dBTP，差值来自插值误差。reset 分配内存，read 遍历全部历史，应在音频回调之外执行。尚未验证正式标准符合性。

<a id="track-a-frequency-band-over-time"></a>
## 跟踪频带电平与峰值保持

每个频带使用一个电平表。单声道传入 SpectrumAnalyzer 的连续 ready 帧，中、侧和立体声使用 StereoAnalyzer。立体声功率为中侧功率之和，等于左右声道功率的平均值。按频点中心选择频带，两端分别除以 bin_hz 后向上取整，不含上界。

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

![侧声道频带的均方根、平滑值与保持值](../../../../../sdk/portable-dsp/examples/band_meter.svg)

首帧初始化显示。先按上升和下降时间常数平滑功率，再开平方。设为零可关闭对应方向的平滑。保持的是未平滑的频带均方根。相同或更高的值会重新计时。到期后用当前读数替换，即使低于平滑值。跳转后请重置。此功能不测量真峰值。

<a id="check-stereo-cancellation-in-mono"></a>
## 检查单声道混合时的抵消

拓宽立体声后检查总线。播放前为每对声道创建一个 C++17 分析器，跨块传入同步的左右样本。跳转后重置。收满 1024 个样本后每 256 个样本更新一次。整体相关性为正时，个别频率仍可能抵消。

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

未加窗的均方根和归一化零延迟相关性包含直流分量。任一声道静音时相关性未定义。相位差为右减左，以弧度表示。任一声道校正后的频点振幅低于 0.000001 时不返回相位差。按频带累加 Hann 窗单边功率。此例中左右取平均后 3000 Hz 音消失。单个频率的相位差无法唯一确定延迟。

<a id="monitor-a-continuous-audio-spectrum"></a>
## 测量连续音频的频谱

为每个声道预先创建一个 C++17 分析器，用于比较效果器输入输出、显示轨道或总线频谱，以及检查振荡器谐波。跨块保留状态，跳转后重置。收满 1024 个样本后每 256 个样本输出一次。仅 ready 更新结果。将显示所需的值复制到独立缓冲区。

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

峰值和均方根取自原始样本。复数 FFT 使用周期 Hann 窗。频率为频点编号乘以 bin_hz。amplitude 估计位于频点中心的单一正弦波峰值。将频带内的 power 相加后开方即可得到加窗电平。示例以 1500 Hz 分频，无需先检测音高或音符。

<a id="measure-pitch-and-level-in-a-pcm-window"></a>
## 测量 PCM 窗口的音高和电平

在 c-api 示例目录中运行此 Python 原型。传入单声道归一化样本。声道号和起始帧标明所选片段在原录音中的位置。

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

样本须为 −1 到 1 的有限值，位置为从零开始的整数。峰值和均方根包含直流分量，音高估计会去除该分量。无法估计音高时返回 null 和原因。周期性不能证明音源已分离。

<a id="reuse-unchanged-pcm-windows"></a>
## 复用未变化的 PCM 窗口

每个离线工作线程可在 PCM、WAV 音高、音高曲线和候选音符示例之间共享一个内存缓存。每次调用都验证输入，并对所选声道的小端双精度浮点样本计算 SHA-256。仅在摘要、帧范围、声道、采样率、音高范围和引擎均相同时复用。每次仍会读取 WAV。丢弃缓存即释放记录。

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

容量以窗口数计，必须是 1 到 4096 的整数，否则引发 ValueError。优先淘汰最久未使用的窗口。省略 cache 时保持原有行为。每次返回独立字典。

<a id="estimate-a-pitch-contour-from-a-pcm-wav"></a>
## 估算单音 WAV 音高轨迹和音符候选

[Python 示例](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py)离线分析一个选定声道。每个完整窗口报告其源帧位置、以 Hz 表示的音高和周期性。无法估算的窗口连同原因保留在 JSON 中。

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py examples/sdk/anchored-sustain/source.wav --start-frame 0 --frame-count 2048 --hop-frames 2048 --window-count 8
```

<a id="preview-note-candidates-on-the-source-frame-grid"></a>
### 在源帧网格上预览音符候选

使用 `--min-note-windows 2` 将至少两个相邻且最接近同一 MIDI 音高的窗口归入一个音符候选，基准为 A4 = 440 Hz。静音或音高变化会断开分组。结束帧不包含在候选内，时间分辨率由窗口长度决定。

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py examples/sdk/anchored-sustain/source.wav --start-frame 0 --frame-count 2048 --window-count 8 --min-note-windows 2
```

<a id="align-wav-note-candidates-to-the-score"></a>
### 将 WAV 音符候选对齐到乐曲的 Tick

这些命令需要包含新版 Core 源 Tick API 的开发版本。请使用此检出中的 Python SDK，并由相同源码构建 JavaScript SDK。API 按乐曲记录顺序返回分数位置，并在最后一次速度变化后沿用该速度。网格量化和片段放置由调用方决定。

安装 Python SDK 后，在仓库根目录运行以下命令。第一个命令生成音符候选，第二个命令预览其在乐曲中的位置。`--wav-origin-tick` 指定 WAV 第 0 帧对应的源 Tick。预览依据速度图计算精确的分数边界。

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py examples/sdk/anchored-sustain/source.wav --start-frame 0 --frame-count 2048 --window-count 8 --min-note-windows 2 > note-candidates.json
python examples/sdk/preview-audio-note-alignment.py examples/6.0/a-path-into-the-chorus.ostf note-candidates.json --wav-origin-tick 960 --snap-ticks 120
```

`--snap-ticks 120` 额外预览对齐到最近的 120 Tick 网格时的位置与误差。正好居中时选择偶数网格索引。若两个边界舍入到同一个位置，结果会标记该候选并保留原始边界。预览按乐曲记录的顺序计算，输入文件以只读方式打开。

<a id="stage-wav-note-candidates-in-an-empty-clip"></a>
### 将 WAV 音符候选保存到空片段

使用上一示例生成的音符候选 JSON。检查第一条命令生成的网格预览后，再执行第二条命令。它依据乐曲和分析结果的原始字节重新计算，仅在所有候选都合适时创建单独的乐曲文件。示例调用开发版 SDK 的公共 Core API 创建候选。

```sh
python examples/sdk/preview-audio-note-alignment.py examples/sdk/composition-with-intro.ostf note-candidates.json --wav-origin-tick 1440 --snap-ticks 120 > reviewed-alignment.json
python examples/sdk/preview-audio-note-alignment.py examples/sdk/composition-with-intro.ostf note-candidates.json --review reviewed-alignment.json --track lead --clip lead-1 --stage-output candidate.ostf
```

目标是启用的旋律轨道中的一个启用的空片段，轨道没有录音组。候选音符如果与该轨道已有音符重叠，就无法生成保存候选。只改写目标音符数组，力度保持未设置。重新打开示例文件可得到源 Tick 1440 到 1800 的 MIDI 音高 69。

<a id="review-and-stage-wav-note-candidates-in-javascript"></a>
<a id="stage-wav-note-candidates-in-javascript"></a>
### 使用 JavaScript 预览并保存 WAV 音符候选

复用同一个 WAV 分析 JSON。先在仓库根目录执行 `npm ci --prefix sdk/typescript` 和 `npm run build --prefix sdk/typescript` 构建 TypeScript SDK。也可用 `OSTF_TEST_INSTALLED_NPM` 指定隔离安装后的软件包目录。

```sh
node examples/sdk/preview-audio-note-alignment.mjs examples/sdk/composition-with-intro.ostf note-candidates.json --wav-origin-tick 1440 --snap-ticks 120 > reviewed-alignment-js.json
node examples/sdk/preview-audio-note-alignment.mjs examples/sdk/composition-with-intro.ostf note-candidates.json --review reviewed-alignment-js.json --track lead --clip lead-1 --stage-output candidate-js.ostf
```

Python 和 JavaScript 均可使用对方生成的预览来保存候选。两个示例均调用公共 Core API 创建候选。Windows 测试比较了 JSON 值、拒绝情况和所得 Core 字节。WAV 音高估算仍由 Python 示例执行。

<a id="measure-128-pitch-bends-per-block"></a>
## 测量每块 128 个 Pitch Bend 事件

为同一测试程序和模块使用 `--sine-poly-bend-benchmark`。48 kHz 下，每个 256 帧块的八个通道分别收到 16 个交替弯音事件。预热后测量每种路径的 20000 次回调，并逐采样比较直接 DSP 与 CLAP 的 Float32 输出。

Windows x64，Clang 23.1.6 的 Release 构建。实测用时包含线程调度延迟。块周期为 5333 µs。

| 路径 | 中位数 µs | P99 µs | 最大值 µs | 超过周期 |
| --- | ---: | ---: | ---: | ---: |
| Portable DSP | 26.2 | 130.7 | 27710.1 | 9 |
| CLAP | 43.9 | 308.1 | 7653.6 | 11 |

<a id="measure-polyphonic-clap-note-volume"></a>
<a id="measure-128-held-note-volume-events-per-block"></a>
## 测量每个块的 128 个音符音量事件

每个 48 kHz、256 帧的块向八个不同音高的音符各发送 16 个音量事件。连续 128 个立体声块与直接 DSP 输出一致，预热后分别测量两条路径的 20,000 次回调。

```sh
./clap-build/portable_dsp_clap_test \
  ./clap-build/portable_dsp_sine_poly_clap.clap --sine-poly-volume-benchmark
```

在 Core i5-6600 的 Windows x64 Release 环境中测量三次。经过时间包含操作系统调度，缓冲周期为 5.33 ms。

| 路径 | 中位数 µs | P99 µs | 超过 5.33 ms 的次数 |
| --- | ---: | ---: | ---: |
| Portable DSP | 29.8–31.1 | 104.8–142.6 | 5、0、1 |
| CLAP | 30.4–31.8 | 108.7–157.2 | 4、4、1 |

<a name="score-pitch-bend-audition"></a>

<a id="audition-a-saved-score-pitch-bend"></a>
## 试听 Core 中保存的 Pitch Bend

Core 保存 MIDI 的 `value14`，中心值为 8192。试听程序使用显式指定的接收端弯音幅度，并核对音符与关联事件。速度映射将 Source Tick 转为采样帧，再将绝对频率交给独立渲染器。

| 事件 | Source Tick | 采样帧 | Hz |
| --- | ---: | ---: | ---: |
| 基础音符 | 240 | 12000 | 440.00 |
| 上限 | 480 | 24000 | 493.88 |
| 下限 | 720 | 36000 | 392.00 |
| 中心 | 960 | 52000 | 440.00 |
| 音符结束 | 1200 | 68000 | |

```sh
python examples/sdk/preview-pitch-bend.py examples/sdk/pitch-bend-audition.ostf bend.json --bend-range 2
node examples/sdk/preview-pitch-bend.mjs examples/sdk/pitch-bend-audition.ostf bend-js.json --bend-range 2
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY bend.json bend.wav
```

示例只试听一个确定发声的音符及其关联弯音。MIDI 接收端状态和完整插件播放由宿主处理。 [Core 示例](../../../../../examples/sdk/pitch-bend-audition.ostf) · [Python 源码](../../../../../examples/sdk/preview-pitch-bend.py)

两个示例都使用 SDK 对原有十进制 BPM 进行积分，半帧时取偶数。示例的事件值和 WAV 完全一致。 [JavaScript](../../../../../examples/sdk/preview-pitch-bend.mjs)

<a name="c-api-for-resetting-processors-and-rendering-a-voice-pool"></a>
<a id="c-processor-lifecycle"></a>

## 用于重置处理器和渲染声部池的 C API

[C 头文件](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

| 操作 | 用途 |
|---|---|
| `portable_dsp_c_capability_id` | 枚举已安装库的原生处理能力 ID。 |
| `portable_dsp_c_delay_process_planar` | 处理分离的 Float32 延迟输入与输出。 |
| `portable_dsp_c_delay_reset` | 清除延迟历史。 |
| `portable_dsp_c_low_pass_reset` | 清除低通滤波器历史。 |
| `portable_dsp_c_biquad_reset` | 清除双二阶滤波器历史。 |
| `portable_dsp_c_low_pass_process_planar` | 对分离的声道应用一阶低通。 |
| [`portable_dsp_c_low_pass_set_cutoff`](#change-the-cutoff-through-c-and-python) | 改变正在处理的低通滤波器的截止频率。 |
| `portable_dsp_c_biquad_process_planar` | 对分离的声道应用双二阶滤波。 |
| `portable_dsp_c_fir_process_planar` | 对分离的声道应用 FIR。 |
| `portable_dsp_c_fir_reset` | 清除 FIR 滤波器历史。 |
| `portable_dsp_c_compressor_process_planar` | 使用共享检测器压缩分离的 Float32 声道。 |
| `portable_dsp_c_compressor_reset` | 重置压缩器包络。 |
| `portable_dsp_c_sample_peak_limiter_process_planar` | 使用联动限幅器处理分离的 Float32 声道。 |
| `portable_dsp_c_sample_peak_limiter_drain_planar` | 将前瞻保留的输出读入独立声道缓冲区。 |
| `portable_dsp_c_sample_peak_limiter_reset` | 重置样本峰值限制器包络。 |
| `portable_dsp_c_sine_voice_pool_render` | 将一个音频块渲染到输出缓冲区。如果事件没有可用声部，调用会保留输出和声部状态。 |
| `portable_dsp_c_sine_voice_render_planar` | 将单声部渲染到分离的 Float32 声道。 |
| `portable_dsp_c_sine_voice_pool_render_planar` | 将声部池渲染到分离的 Float32 声道。 |
| `portable_dsp_c_sine_voice_pool_reset` | 清除活跃声部并保留已分配的声部池。 |
| `portable_dsp_c_sine_voice_pool_destroy` | 在音频回调之外释放声部池及其内存。 |

<a id="parametric-eq-wav"></a>
<a id="offline-parametric-eq"></a>
## 离线参数均衡器

衰减 250 Hz 并提升 3 kHz。每个 --band 依次指定频率（Hz）、Q 和增益（dB），可串联一至八个固定钟形滤波器。请使用新文件名，发生削波时会取消导出。 支持单声道及立体声 PCM16 和 PCM24。32 位容器内的 24 位输入按三字节保存。不复制元数据，不支持实时自动化。

[`portable_dsp_parametric_eq_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_parametric_eq_wav.py) · [`parametric_eq_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/parametric_eq_demo.py)

```sh
cd sdk/portable-dsp/examples/c-api
python parametric_eq_demo.py LIBRARY eq-demo
python portable_dsp_parametric_eq_wav.py LIBRARY eq-demo/dry.wav result.wav --band 250 1 -6 --band 3000 1.2 5
```

`LIBRARY` = Portable DSP C ABI 1 (.dll / .so / .dylib) · `dry.wav` → `wet.wav` · 48 kHz · 4 s

![20 个频率的实测增益](../../../../../sdk/portable-dsp/examples/c-api/eq-response.svg)

250 Hz → −5.975 dB · 3 kHz → +4.956 dB

<a id="crossfade-two-eq-settings"></a>
## 在两组均衡设置之间交叉淡化

使用新 WAV 路径运行链接已安装库的 C++ 示例。两组八段均衡器持续处理每一帧立体声。音色在 500 毫秒内从暗变亮，在约 2.25 秒处两次改变方向，每次从当前混合比例继续。只改变混合比例，不涉及单段参数编辑或宿主集成。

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
## 立体声延迟与乒乓延迟

对比同一乐句的三个六秒版本。立体声模式下左右声道分别每隔 250 和 375 毫秒独立重复。乒乓模式下回声每隔 250 毫秒移到另一侧。原声与回声各占一半，每次重复的振幅减半。请使用新文件名。下图显示仅在左声道输入单位脉冲时的输出。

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
### 按音符时值设置延迟

在新 WAV 路径后输入以四分音符为一拍的固定速度（20 至 400 BPM，最多三位小数）和音符时值。使用 1/4、1/8 或 1/16，末尾加英文句点表示附点，加 t 表示三连音。立体声模式可为右声道追加一个时值，乒乓模式共用一个间隔。按 48 kHz 四舍五入到整帧。只有回声间隔随速度变化，原始乐句保持不变，即使仍有回声也会在六秒时结束导出。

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
## 磁带延迟

以 120 BPM 对比相同的六秒乐句。前两例使用八分音符，原声和回声各占一半。磁带模式围绕音符时值调制延迟，通过饱和处理和低通滤波让每次回声更柔和。左右声道共享调制，各自保存音频历史。最后一例使用附点八分音符并增加反馈。

```text
          0.7 Hz ±48 frames + 6.1 Hz ±4 frames
                         ↓
in ──┬── (+) ── delay ── tanh ── LP 3.2 kHz ──┬── × wet ──┐
     │    ↑                                   │           │
     │    └──────────── × feedback ────────────┘           (+) ── out
     └──────────────────── × (1 − wet) ───────────────────┘
```

在速度与时值后依次输入两个整数百分比，或同时省略。反馈范围为 0 至 95，湿声为 0 至 100，默认均为 50。湿声为零时保留原始采样。请使用新文件名。48 kHz WAV 在六秒时结束，即使还有回声。

```sh
./example-build/portable_dsp_stereo_echo stereo clean.wav 120 1/8
./example-build/portable_dsp_stereo_echo tape tape.wav 120 1/8
./example-build/portable_dsp_stereo_echo tape long.wav 120 1/8. 75 65
```

<a id="stereo-chorus"></a>
## 立体声合唱

对比同一段居中的和弦原声、默认合唱和加宽效果。每个声道将原声与围绕 15 毫秒变化的延迟声混合，右侧振荡器按指定角度超前。请使用新文件名，四个整数参数必须全部指定或全部省略。速度 40 表示 0.40 Hz。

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

将这六秒和弦（48 kHz、PCM16）的左右声道取平均后，与立体声双声道均方根电平相比，默认设置降低 0.71 dB，加宽设置降低 0.98 dB。实际变化取决于音源。

<a id="stereo-flanger"></a>
## 立体声镶边效果

用同一段六秒和弦对比正反馈与负反馈。延迟时间围绕 2.5 毫秒变化，负反馈会反转返回信号的极性。进入回路的原声乘以一减反馈系数绝对值，直达原声不受该调整影响。

请使用新文件名。输入全部五个整数，或全部省略以使用下列默认值。深度和反馈均为零、湿声为 50% 时，在 48 kHz 下经过前 120 帧后，200 Hz 音被抵消，400 Hz 音保持原振幅。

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
## 立体声移相器

将原始和弦与经过串联全通滤波器的声音混合。各级频率围绕 1 kHz 扫动，默认深度为上下 24 个半音，范围为 250 Hz 至 4 kHz。右侧振荡器超前 90 度。请使用新文件名，六个整数参数须全部指定或全部省略。

```text
          stages    rate (0.01 Hz)   depth (semitones)   phase (°)   feedback (%)   wet (%)
          2/4/6/8   1–500            0–36                0–180       −90…90         0–100
default   4         30               24                  90          25             50

250 Hz ←──── 1 kHz ────→ 4 kHz
         −24       +24
```

只改变第一个数值即可比较级数。深度和反馈均为零、湿声为 50% 时，1 kHz 信号在两级和六级时抵消，在四级和八级时保持原振幅。

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo phaser dry-phaser.wav 4 30 24 90 25 0
./example-build/portable_dsp_stereo_echo phaser four.wav
./example-build/portable_dsp_stereo_echo phaser eight.wav 8 30 24 90 25 50
./example-build/portable_dsp_stereo_echo phaser negative-six.wav 6 30 24 90 -35 50
```

<a id="tremolo-and-auto-pan"></a>
## 震音与自动声像

对比相同的六秒和弦。震音同步改变左右音量。自动声像从中央向右移动。左右输入相同时，单侧增益最高为 √2 倍以保持总功率。声道之间不混音。

```text
120 BPM · 1/4 · 100%
ms              0       125       250       375       500
Tremolo L+R     1       0.5       0         0.5       1
Auto Pan L      1       0         1         √2        1
Auto Pan R      1       √2        1         0         1
```

在新文件名后指定波形（sine 正弦波或 triangle 三角波）、深度（0–100%）和速度（1–999，单位为 0.01 Hz），也可用固定 BPM 和音符代替速度。一个音符对应一个完整周期，保留不足一帧的小数部分。默认使用正弦波，震音为 75% 和 4 Hz，自动声像为 100% 和 0.5 Hz。

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo tremolo chords.wav sine 0 400
./example-build/portable_dsp_stereo_echo tremolo tremolo.wav
./example-build/portable_dsp_stereo_echo auto-pan auto-pan.wav
./example-build/portable_dsp_stereo_echo tremolo tremolo-sync.wav triangle 85 123.456 1/8.
./example-build/portable_dsp_stereo_echo auto-pan auto-pan-sync.wav triangle 85 123.456 1/8.
```

<a id="room-and-hall-reverb"></a>
## 房间与大厅混响

对比同一段六秒乐句在小房间和大厅中的效果。预延迟后出现早期反射，八条延迟线产生后续混响。请使用新文件名，五个整数参数须全部指定或全部省略。低频标称衰减时间以 0.01 秒为单位。每次反馈均进行低通滤波。宽度为零时仅将湿声居中。

```text
        pre (ms)   decay (0.01 s)   cutoff (kHz)   width (%)   wet (%)
        0–200      20–600           1–20           0–100       0–100
room    8          90               9              100         40
hall    35         300              6              100         40

−60 dB    0         0.5        1.0        1.5        2.0 s
room      ├────────────┤ 0.58
hall      ├─────────────────────────────────────┤ 1.75
```

脉冲模式在左声道输入一帧振幅为 0.5 的信号，默认只输出湿声。对 48 kHz 立体声 PCM16 能量反向积分，将 −5 至 −25 dB 的时长乘以三，估算的 60 dB 衰减时间分别为 0.58 秒和 1.75 秒。原声后另保留标称衰减时间加 0.5 秒。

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
## 板式混响

用同一段六秒乐句与房间、大厅混响对比。左右声道各经过六级全通滤波器扩散，再进入八条延迟线组成的网络。默认预延迟为 15 毫秒，标称低频衰减时间为 2.2 秒，截止频率为 12 kHz，宽度为 100%，湿声为 40%。脉冲响应默认仅输出湿声。

左声道输入振幅 0.5 的脉冲，将预延迟后的 50 毫秒按每毫秒分段。下图统计任一声道达到 −60 dBFS 的区间数。根据能量从 −5 dB 降至 −25 dB 的时间估算，衰减 60 dB 需要 1.51 秒。未使用实体金属板的测量数据。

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
## 过载、失真与法兹

使用独立 C ABI 库处理 16 至 96 kHz 的单声道或立体声 PCM16、PCM24 WAV。第一个命令在新目录中生成四个均方根电平匹配的文件。第二个命令处理自己的音频。拒绝覆盖已有文件或导出削波结果。保留帧数，不复制元数据。32 位容器内的 24 位音频按三字节保存。

[`drive_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/drive_demo.py) · [`portable_dsp_drive_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_drive_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python drive_demo.py LIBRARY drive-demo
python portable_dsp_drive_wav.py LIBRARY input.wav output.wav fuzz --drive 24 --tone-hz 6000 --level 0.22 --mix 1
```

湿声路径先插值至四倍采样率，施加失真，去除直流并衰减高频，再降采样。干声不做相位补偿。drive 为输入增益，tone-hz 为低于奈奎斯特频率的截止频率，level 为湿声增益，mix 为湿声比例。下图为默认设置下 48 kHz、峰值 0.25 的 500 Hz 正弦波的三次谐波相对基频的电平。

```text
                drive (0,64]    H3 (dBc)       −30                      0
overdrive       4               −23.50         ██████
distortion      10              −11.57         ██████████████████
fuzz            24               −9.78         ████████████████████

tone-hz [20, Fs/2)     level [0,1]     mix [0,1]     block-frames [1,65536]
```

<a id="bit-crusher"></a>
## 比特破碎效果

用 48 kHz 乐句对比六位量化、每次保持 12 帧以及两者组合的效果。六位可表示 64 个电平，本段乐句实际使用 17 个。采样保持有意引入混叠。输出 WAV 采样率与帧数保持不变。

```text
48 kHz → 4,000 Hz × 12
frame      0   1   …  11  12  13  …  23  24
dry        A   B   …   L   M   N  …   X   Y
hold       A   A   …   A   M   M  …   M   Y
```

请使用新目录或新文件名。可单独或同时指定位深（2 至 24 位）和保持时间。保持时间可选正整数帧数，或 1 Hz 至源采样率的整数更新频率。从第零帧开始两声道同步采集，各自保持独立的值。中点向远离零的方向舍入。mix 从 0（原声）到 1（全湿，默认）。支持单声道或立体声 PCM16、PCM24。32 位容器中的 24 位音频按三字节保存。不复制元数据。Python 无需原生库。

[`bitcrusher_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/bitcrusher_demo.py) · [`portable_dsp_bitcrusher_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_bitcrusher_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python bitcrusher_demo.py crusher
python portable_dsp_bitcrusher_wav.py crusher/dry.wav result.wav --bits 6 --hold-frames 12
python portable_dsp_bitcrusher_wav.py crusher/dry.wav blend.wav --update-hz 4000 --mix 0.5
```

<a id="dynamic-eq-for-one-band"></a>
## 单频段动态均衡

对比原声、固定衰减 9 dB 和动态衰减，中心频率为 2 kHz，Q 为 5。取左右声道最近 10 毫秒内较大的频段均方根值控制两侧。超出阈值的部分按比例衰减，受最大衰减量限制。起音与释放时间平滑分贝控制值。从原声中减去部分滤波信号。最大衰减读数为控制值。

[`dynamic_eq_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/dynamic_eq_demo.py) · [`portable_dsp_dynamic_eq_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_dynamic_eq_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python dynamic_eq_demo.py LIBRARY dynamic-eq
python portable_dsp_dynamic_eq_wav.py LIBRARY dynamic-eq/dry.wav result.wav --center-hz 2000 --q 5 --threshold-dbfs -24 --ratio 4 --max-cut-db 9 --attack-ms 10 --release-ms 100
```

请使用新目录或文件名。LIBRARY 为 Portable DSP C ABI 1 库。支持 16 至 96 kHz 单声道或立体声 PCM16 和 PCM24，中心频率须低于奈奎斯特频率。保留帧数，32 位容器中的 24 位音频按三字节保存。不复制元数据，拒绝削波和覆盖已有文件。下表使用单独的 48 kHz 测试音源，中心频率为 1 kHz，Q 为 4，叠加恒定的 250 Hz 音，每次测量 100 毫秒。

```text
Q 0.1–100    threshold −120…0 dBFS    ratio 1–100    max cut 0–48 dB
attack / release 0.1–5000 ms          block 1–65536 frames

               0.3–0.4 s       1.2–1.3 s       2.3–2.4 s
 250 Hz          0.00 dB        −0.02 dB         0.00 dB
1000 Hz          0.00 dB        −8.33 dB         0.00 dB
```

<a id="three-band-compressor"></a>
## 三频段压缩器

对比原始循环、分别压缩低中高频的版本以及同时压缩三段的版本。每个频段独立进行立体声联动峰值检测。依次指定阈值（dBFS）、压缩比、起音和释放时间（毫秒）。压缩比为 1 时该频段保持不变。两个线性相位 FIR 滤波器负责分频，导出时补偿约 6 毫秒延迟并保留帧数。

[`multiband_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/multiband_demo.py) · [`portable_dsp_multiband_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_multiband_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python multiband_demo.py LIBRARY multiband
python portable_dsp_multiband_wav.py LIBRARY multiband/dry.wav result.wav --crossovers 300 3000 --low -24 4 5 80 --mid -24 4 5 80 --high -24 4 5 80
```

使用新输出路径和 Portable DSP C ABI 1 库。支持 16 至 96 kHz 单声道和立体声 PCM16、PCM24。两个分频点之间以及与零频和奈奎斯特频率之间至少相隔 200 Hz。分频点附近相邻频段会重叠。下表为 48 kHz 下同时播放三个测试音、每次仅压缩一个频段的结果。拒绝覆盖和削波。省略附加数据块，32 位容器中的 24 位音频按三字节保存。

```text
threshold −96…0 dBFS    ratio 1–20    attack / release 0–5000 ms
low ─── 300 Hz ─── mid ─── 3000 Hz ─── high

             100 Hz       1000 Hz       6000 Hz
low         −8.36 dB       0.00 dB       0.00 dB
mid         +0.01 dB      −8.32 dB       0.00 dB
high         0.00 dB       0.00 dB      −8.40 dB
```

<a id="noise-gate-and-expander"></a>
## 噪声门与扩展器

用噪声门降低停顿时的噪声，或用扩展器更轻柔地衰减弱音。所有声道共享最近 5 ms 的峰值。噪声门初始关闭，在 −32 dBFS 时打开，低于 −37 dBFS 后保持 40 ms。扩展器在低于 −32 dBFS 后每下降 1 dB 就额外衰减 1 dB。两者最大衰减均为 48 dB，在分贝域平滑处理，开启和关闭时间常数分别为 2 和 80 ms。请使用新的输出路径。

[gate_demo.py](../../../../../sdk/portable-dsp/examples/c-api/gate_demo.py) · [portable_dsp_gate_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_gate_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python gate_demo.py gate
python portable_dsp_gate_wav.py gate/dry.wav tight.wav --mode gate --hold-ms 15
python portable_dsp_gate_wav.py gate/dry.wav soft.wav --mode expander --ratio 1.5
```

在 48 kHz PCM24 示例中，合并八个音符相对起点的相同时间段测得 RMS。

```text
RMS dBFS     50–150 ms   520–620 ms   850–950 ms
dry             -17.36       -41.34       -43.19
gate            -17.36       -41.34       -87.43
expander        -17.36       -42.30       -49.46
```

## De-esser

比较 dry.wav 和 wet.wav，再听 removed.wav，检查是否削弱了人声。示例使用合成谐波和噪声。当同一声道的 4.5–9.5 kHz 频段超过 −32 dBFS 且与全频电平相差不到 12 dB 时，两声道联动衰减，最多 8 dB。请使用新路径和 Portable DSP C ABI 1 库。

[deesser_demo.py](../../../../../sdk/portable-dsp/examples/c-api/deesser_demo.py) · [portable_dsp_deesser_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_deesser_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python deesser_demo.py LIBRARY deesser
python portable_dsp_deesser_wav.py LIBRARY deesser/dry.wav check.wav --listen
```

48 kHz 双音测试的实测增益。6500 Hz 振幅保持 0.08，250 Hz 振幅从 0.42 降至 0.08。

```text
PCM16/24    1–2 ch    16–96 kHz    FIR 2 ms
1000 Hz ≤ --low-hz ≤ --high-hz − 500 Hz    --high-hz ≤ Nyquist − 500 Hz
--threshold-dbfs −120…0    --relative-db −60…0    --max-cut-db 0…24
                150–250 ms    450–550 ms
 250 Hz            0.00 dB       0.00 dB
6500 Hz            0.00 dB      −7.07 dB
```

## Transient Shaper

听 punch.wav 可比较增强的起音，short.wav 缩短余音，soft-long.wav 柔化起音并增强余音。快慢峰值包络之差决定两个声道共用的增益。所有控制默认均为 0 dB。请使用新输出路径，若因削波无法导出，请调低 trim。

[transient_demo.py](../../../../../sdk/portable-dsp/examples/c-api/transient_demo.py) · [portable_dsp_transient_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_transient_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python transient_demo.py transient
python portable_dsp_transient_wav.py transient/dry.wav check.wav --attack-db -6 --sustain-db 6
```

在 48 kHz 下合并八次合成鼓声从起音开始的相同区间，测量相对于 dry.wav 的 RMS 变化。

```text
PCM16/24    1–2 ch    16–96 kHz
--attack-db / --sustain-db −18…+18    --trim-db −36…0

                attack   sustain     0–10 ms    120–220 ms
punch              +6         0     +4.69 dB       0.00 dB
short               0        −9      0.00 dB      −6.47 dB
soft-long          −6        +6     −4.50 dB      +4.34 dB
```

## Sidechain Ducker

比较带有相同旋律的 before.wav 和 after.wav。处理命令只导出伴奏。使用新输出路径和两个采样率及帧数相同的单声道或立体声 WAV。控制信号任一声道达到 −30 dBFS 时，伴奏双声道最多衰减 12 dB。每次触发重新计时保持 100 ms。完整衰减和恢复分别用时 5 和 250 ms，按分贝线性变化。

[ducker_demo.py](../../../../../sdk/portable-dsp/examples/c-api/ducker_demo.py) · [portable_dsp_ducker_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_ducker_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python ducker_demo.py ducker
python portable_dsp_ducker_wav.py ducker/bed.wav ducker/key.wav check.wav --depth-db 12
```

合并四段 48 kHz、每段两秒的合成乐句，测量伴奏 RMS 变化。在 760–790 ms 的音符间隙仍保持衰减。

```text
PCM16/24    --threshold-dbfs −120…0    --depth-db 0…96
--attack-ms / --hold-ms / --release-ms 0…10000
ms      100–200   400–600   760–790   1400–1450   1700–1900
dB         0.00    −12.00    −12.00       −8.24        0.00
```

## Stereo Imager

用耳机比较 dry.wav、wide.wav 和 narrow.wav，再用 mono.wav 检查中间声像。各频段宽度为 0 时抑制左右差分，1 保持原样，2 加倍。默认在 200 Hz 附近交叠。导出时补偿 10 ms FIR 延迟，若发生削波则停止输出。请使用 Portable DSP C ABI 1 库和新输出路径。

[imager_demo.py](../../../../../sdk/portable-dsp/examples/c-api/imager_demo.py) · [portable_dsp_imager_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_imager_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python imager_demo.py LIBRARY imager
python portable_dsp_imager_wav.py LIBRARY imager/dry.wav check.wav --low-width 0 --high-width 1.5
```

使用 48 kHz PCM24 测试信号，中间分量为 440 Hz，差分包含两个频率。左右平均值的最大变化为 PCM24 最小步长的一半。

```text
Stereo PCM16/24    16–96 kHz    100 Hz ≤ --crossover-hz ≤ Nyquist − 200 Hz
--low-width / --high-width    0…2
Side = (L − R) / 2       60 Hz       2000 Hz
wide (0 / 1.5)        −46.15 dB     +3.52 dB
```

## WAV Auto Pan

用耳机比较 center.wav（居中）、sweep.wav（四拍往返，深度 100%）和 pulse.wav（一拍往返，深度 55%）。用 Hz 或固定 BPM 和每周期四分音符数指定速度。正弦运动默认从中央向右开始。单声道输入采用等功率声像调节。立体声输入将另一侧信号混入目标声道，可能增强或抵消。若因削波停止导出，请调低 trim。请使用新路径。

[autopan_demo.py](../../../../../sdk/portable-dsp/examples/c-api/autopan_demo.py) · [portable_dsp_autopan_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_autopan_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python autopan_demo.py autopan
python portable_dsp_autopan_wav.py autopan/arp.wav check.wav --bpm 120 --beats 4
```

以 48 kHz PCM24 输入恒定值 0.5 的单声道信号，在 120 BPM 下每四拍往返一次，测得以下左右声道采样值。

```text
PCM16/24   1–2 ch → 2 ch
--rate-hz 0.005…60    |    --bpm 20…400   --beats 0.125…64
--depth 0…1     --phase-deg −360…360     --trim-db −36…0
s       0.0      0.5      1.0      1.5      2.0
L     0.35355   0.000   0.35355   0.500   0.35355
R     0.35355   0.500   0.35355   0.000   0.35355
```

## Auto Wah

比较合成拨弦音 dry.wav、up.wav 和 down.wav。在 up 模式下，包络从 −36 升到 −15 dBFS 时，通带中心从 400 Hz 升到 2400 Hz。down 模式方向相反。两个声道跟随较强的输入，起动时间为 5 ms，释放时间为 65 ms。增大 Q 可缩窄频带。默认混入 75% 的滤波信号。请使用新输出路径，发生削波时停止导出。

[wah_demo.py](../../../../../sdk/portable-dsp/examples/c-api/wah_demo.py) · [portable_dsp_wah_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_wah_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python wah_demo.py wah
python portable_dsp_wah_wav.py wah/dry.wav check.wav --direction down
```

在 48 kHz PCM24 下测量两个同时发声的测试音的增益。两者振幅在 0.5 秒时从 0.004 升到 0.32。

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

比较 dry.wav、metal.wav（317 Hz）、blend.wav（50% 原声）和 sweep.wav（外部载波从 40 Hz 扫至 640 Hz）。使用新输出路径。外部载波必须与输入的采样率和帧数一致。单声道载波用于两个声道。立体声载波要求立体声输入，按对应声道相乘。和频超过奈奎斯特频率时会产生混叠。

[ringmod_demo.py](../../../../../sdk/portable-dsp/examples/c-api/ringmod_demo.py) · [portable_dsp_ringmod_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_ringmod_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python ringmod_demo.py ringmod
python portable_dsp_ringmod_wav.py ringmod/dry.wav check.wav --carrier-wav ringmod/carrier.wav
```

在 48 kHz PCM24 下，将振幅为 0.5 的 1000 Hz 正弦波与 250 Hz 正弦波相乘，不混入原声，测得各频率的峰值振幅。

```text
PCM16/24    1–2 ch    16–96 kHz    --mix 0…1
0 < --carrier-hz < Fs/2    --phase-deg −360…360
Hz          250        750       1000       1250
Peak     <0.000001    0.250    <0.000001    0.250
```

## Frequency Shifter

比较 dry.wav、up.wav（+75 Hz）、down.wav（−75 Hz）和 ring.wav（双向环形调制）。每个分量移动相同的赫兹数，因此谐波频率比会改变。导出时补偿希尔伯特 FIR 的 10 ms 延迟。接近零频和奈奎斯特频率时反向分量抑制减弱，越界时会产生频率折叠。请使用 Portable DSP C ABI 1 库和新的输出路径。若因削波停止导出，请调低 trim。

[frequency_shift_demo.py](../../../../../sdk/portable-dsp/examples/c-api/frequency_shift_demo.py) · [portable_dsp_frequency_shift_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_frequency_shift_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python frequency_shift_demo.py LIBRARY shift
python portable_dsp_frequency_shift_wav.py LIBRARY shift/dry.wav check.wav --shift-hz 75
```

在 48 kHz PCM24 下同时输入振幅均为 0.2 的 1000 Hz 和 1600 Hz 正弦波，测量 50 至 150 ms 内的峰值振幅。

```text
PCM16/24   1–2 ch   16–96 kHz   |--shift-hz| < Fs/2
--mix 0…1    --trim-db −36…0
Hz           800        1200        1400        1800
−200        0.200     <0.000001    0.200     <0.000001
+200      <0.000001    0.200     <0.000001    0.200
```

## Vocoder

先听 chord.wav（载波和弦）和 vowels.wav（合成元音调制信号），再比较 vocoder.wav 和 blend.wav（混入 25% 原和弦）。在 18 个频段中分别取调制信号左右声道的较强值，控制和弦对应频段的音量。输出保留载波声道数。两个 WAV 的采样率和帧数必须相同。请使用 Portable DSP C ABI 1 库和新输出路径。若发生削波，请降低湿声增益。

[vocoder_demo.py](../../../../../sdk/portable-dsp/examples/c-api/vocoder_demo.py) · [portable_dsp_vocoder_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_vocoder_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python vocoder_demo.py LIBRARY vocoder
python portable_dsp_vocoder_wav.py LIBRARY vocoder/chord.wav vocoder/vowels.wav check.wav
```

在 48 kHz 下同时输入两个振幅均为 0.16 的载波音，在 0.5 秒切换控制音，测量输出峰值振幅。

```text
PCM16/24   1–2 ch   16–96 kHz   18 × 1/3 octave   125–6350 Hz
--attack-ms 0.1…500    --release-ms 0.1…2000    --gain-db −36…36    --mix 0…1
                         500 Hz     2000 Hz
0.30–0.40 s   500 Hz →   0.1676     0.0323
0.80–0.90 s  2000 Hz →   0.0319     0.1661
```

## Granular Delay

比较 dry.wav、fixed.wav（固定延迟 300 ms）、scatter.wav（每个颗粒额外延迟最多 140 ms）和 reverse.wav（再将每个颗粒反向播放）。100 ms 的颗粒重叠一半，左右声道使用相同随机种子生成的时序。反向播放时延迟至少要达到颗粒长度。导出保留最大延迟的尾音，末尾可能有静音。请使用新的输出路径。

[granular_delay_demo.py](../../../../../sdk/portable-dsp/examples/c-api/granular_delay_demo.py) · [portable_dsp_granular_delay_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_granular_delay_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python granular_delay_demo.py granular
python portable_dsp_granular_delay_wav.py granular/dry.wav check.wav --reverse --scatter-ms 140 --seed 42 --mix .65
```

在 48 kHz PCM24 下设置延迟 300 ms、颗粒长度 100 ms、无随机延迟、全湿声，测得脉冲所在帧。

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

比较 dry.wav、freeze.wav 和 blend.wav（持续音占 55%）。在 0.3 秒捕捉第一个和弦并延长至 4.3 秒。每个声道用之前的 1280 帧估计相位变化。持续音通过交叉淡化替换选定区间，必要时延长文件。起始淡化必须位于原音范围内，每次淡化不超过持续时间的一半。请使用新输出路径。以下命令用于在 Windows 上构建辅助程序。

[freeze_synth.cpp](../../../../../sdk/portable-dsp/examples/c-api/freeze_synth.cpp) · [freeze_demo.py](../../../../../sdk/portable-dsp/examples/c-api/freeze_demo.py) · [portable_dsp_freeze_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_freeze_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
clang++ -std=c++17 -O2 -static -I../../include freeze_synth.cpp -o freeze_synth.exe
python freeze_demo.py freeze_synth.exe freeze
python portable_dsp_freeze_wav.py freeze_synth.exe freeze/dry.wav check.wav --start-frame 14400 --hold-ms 4000 --fade-ms 150
```

在 48 kHz PCM24 下，原音于 0.5 秒结束，从 0.25 秒开始保持两秒，测得以下振幅。

```text
PCM16/24   1–2 ch   16–96 kHz   --start-frame ≥ 1280
--hold-ms 10…30000   --fade-ms 1…15000   --mix 0…1
             0.1–0.2 s    1.0–1.1 s    2.0–2.1 s
 440 Hz       0.25000      0.24999      0.24998
1230 Hz       0.12500      0.12499      0.12497
```

## Spectral Delay

比较 dry.wav、rising.wav（低音先响）和 falling.wav（铃声先响）。按低、中、高频顺序指定延迟。默认以 500 和 3000 Hz 划分 FFT 频点。延迟不同时，在最长延迟之外再保留 1023 帧尾音。分频点附近的起音可能变得模糊。请使用新输出路径，发生削波时调低 trim。以下为 Windows 构建命令。

[spectral_delay.cpp](../../../../../sdk/portable-dsp/examples/c-api/spectral_delay.cpp) · [spectral_delay_demo.py](../../../../../sdk/portable-dsp/examples/c-api/spectral_delay_demo.py) · [portable_dsp_spectral_delay_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_spectral_delay_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
clang++ -std=c++17 -O2 -static -I../../include spectral_delay.cpp -o spectral_delay.exe
python spectral_delay_demo.py spectral_delay.exe spectral
python portable_dsp_spectral_delay_wav.py spectral_delay.exe spectral/dry.wav check.wav --delays-ms 300 150 0
```

在 48 kHz PCM24 下同时播放三个 150 ms 的音，延迟分别设为 0、150 和 300 ms，测得各分量的峰值振幅。

```text
PCM16/24   1–2 ch   16–96 kHz   FFT 1024   hop 256
--delays-ms 0…3000 × 3   --crossovers 500 3000   --mix 0…1   --trim-db −36…0
ms               200 Hz       1200 Hz       4800 Hz
 25–125          0.150       <0.000001     <0.000001
175–275         <0.000001     0.150        <0.000001
325–425         <0.000001    <0.000001      0.150
```

## Shimmer Reverb

比较 dry.wav、hall.wav、shimmer.wav 和 octave.wav。原声音高不变，送入大厅混响的信号中升高一个八度的比例分别为 0%、65% 和 100%。三种输出的混响比例均为 45%。移调时叠加 100 ms 的片段，可能改变起音音色。请使用新路径，若发生削波则调低 trim。以下 Windows 命令中的 LIBRARY 需替换为使用相同工具链构建的 Portable DSP 静态库路径。

[shimmer.cpp](../../../../../sdk/portable-dsp/examples/c-api/shimmer.cpp) · [shimmer_demo.py](../../../../../sdk/portable-dsp/examples/c-api/shimmer_demo.py) · [portable_dsp_shimmer_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_shimmer_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
clang++ -std=c++17 -O2 -static -I../../include shimmer.cpp LIBRARY -o shimmer.exe
python shimmer_demo.py shimmer.exe shimmer
python portable_dsp_shimmer_wav.py shimmer.exe shimmer/dry.wav check.wav --shimmer 65
```

播放一秒 400 Hz 测试音，在停止后 100 至 200 ms 测量左声道峰值振幅。测试仅输出混响，标称衰减时间为一秒。

```text
PCM16/24   48 kHz   1–2 ch → 2 ch
--shimmer 0…100 %   --decay-cs 20…600 (0.2–6 s)   --pre-ms 0…200
--mix 0…1   --trim-db −36…0
                400 Hz       800 Hz
  0 %          0.033261     0.000027
100 %          0.000064     0.040530
```

## Reverse Reverb

比较 dry.wav、hall.wav、reverse.wav 和 rise.wav（送入大厅的信号中 65% 升高一个八度）。使用上面的 Shimmer Reverb 辅助程序。仅混响反向渐强，原声正向播放并后移 leadFrames 帧（示例为 78030 帧）。添加 --keep-length 可保留原始时间位置和长度，并截去零帧之前的混响。预延迟决定单次发声前的间隔。请使用新输出路径。

[shimmer.cpp](../../../../../sdk/portable-dsp/examples/c-api/shimmer.cpp) · [reverse_reverb_demo.py](../../../../../sdk/portable-dsp/examples/c-api/reverse_reverb_demo.py) · [portable_dsp_shimmer_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_shimmer_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python reverse_reverb_demo.py shimmer.exe reverse
python portable_dsp_shimmer_wav.py shimmer.exe reverse/dry.wav check.wav --reverse --shimmer 0 --decay-cs 150 --mix .65
```

以振幅 0.5 的脉冲、全湿声、1.5 秒衰减和 25 ms 间隔测量左声道 RMS。负时间表示原声起音之前。

```text
48 kHz   PCM16/24    1–2 ch → 2 ch    --reverse [--keep-length]
ms         −1000…−900     −500…−400     −125…−25
RMS dBFS      −99.52         −77.22       −51.43
```
