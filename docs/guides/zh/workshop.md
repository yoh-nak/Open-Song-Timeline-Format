# OSTF 动手听：从和弦谱到可交换的编曲

[![English](../../images/nav/lang-en.svg)](../en/workshop.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/workshop.md) [![Español](../../images/nav/lang-es.svg)](../es/workshop.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/workshop.md)

[![安装 SDK](../../images/nav/install-zh.svg)](start.md) [![用 AI 开发](../../images/nav/build-zh.svg)](build.md)

作曲者交来一首安静的钢琴小曲，贝斯手只想改一个小节，网页应用只需下载选中的版本。下面可以沿用同一首曲子完成整个过程，也可以单独尝试一项音频或歌声练习。

[曲谱与局部编曲](#song) · [重连与分段获取](#exchange) · [音频对比](#sound) · [歌声交接](#voice)

可以先保存 WAV 并用常用播放器试听。听音频、看谱例都无需安装 SDK。

<a name="song"></a>

## 共享一首六小节的曲子，只改第四小节

创作要求是“黎明时的一首安静钢琴曲”。Daybreak 是人工编写的固定范例，演示外部作曲引擎可以交回怎样的完整曲谱。全曲分为 A–B–A′ 三段，每段两小节，6/8 拍，四分音符每分钟 72 拍。练习可在本地重复，无需调用模型。

![六小节的和弦和钢琴卷帘图。两种贝斯版本仅在第四小节 G 和弦处不同。](../../images/workshop/zh/daybreak.svg)

从 7.5 秒开始对比。A 版持续弹奏 G，B 版则弹 G–B–D–B，10 秒后两版重新一致。横条长度代表音符时值。图顶端的 A–B–A′ 表示曲式。

[试听 A](../../../examples/sdk/workshop/song/base.wav) · [试听 B](../../../examples/sdk/workshop/song/variation.wav) · [和弦谱（Lite）](../../../examples/sdk/workshop/daybreak.ostfl.json) · [原曲谱（OSTF）](../../../examples/sdk/workshop/song/base.ostf) · [选定版本（OSTFP）](../../../examples/sdk/workshop/song/variation.ostfp)

1. **只显示和弦。** 按顺序读取 Lite 的 `sections[].name` 和 `chords`，就能显示 Am–F | C–G | F–Am。吉他和钢琴可以各自决定和弦排列；若要准确传递旋律，还要读取 `notes`。
2. **只编一个声部。** `arrange.py` 用 SDK 展开并迁移 Lite，再用宿主代码加入贝斯。B 版只改 `bass-bar-4` 片段的音符，范围为全曲 Tick `[8640, 11520)`。接入 AI 时也可按此范围比较候选版本，由演奏者决定是否采用。仅在播放时加花的流程见[自动即兴](sessions.md#adlib)。
3. **交付选中的版本。** `package_score` 将曲谱打包，`open_project` 重新读取相同的字节，其他编辑器就能打开已确定的音符。另见[整曲创作](sessions.md#compose)、[局部编曲](sessions.md#arrange)和[多人编辑](sessions.md#coedit)的实现图。

安装 Python SDK 0.6.0 后，在仓库根目录运行下列命令。每次练习请选择一个新的输出目录。 [安装 SDK](score.md#setup) · [arrange.py](../../../examples/sdk/workshop/arrange.py)

```sh
python examples/sdk/workshop/arrange.py my-daybreak
ostf-validate --auto-core my-daybreak/base.ostf
ostf-validate --auto my-daybreak/variation.ostfp
```

**只使用和声的 JavaScript 应用。** 在 Node.js 中分别读取两个文件，输出每段的名称、起止 Tick 和段内和弦。虽然贝斯不同，两个版本都会输出以下三行。 [read-chart.mjs](../../../examples/sdk/workshop/read-chart.mjs)

```sh
node examples/sdk/workshop/read-chart.mjs examples/sdk/workshop/song/base.ostf
node examples/sdk/workshop/read-chart.mjs examples/sdk/workshop/song/variation.ostfp
```

```text
A 0 5760 Am F
B 5760 11520 C G
A′ 11520 17280 F Am
```

<a name="exchange"></a>

## 恢复远程会话，分段取回选中的版本

![重连的演奏者对照当前曲谱、版本和最后确认的事件。](../../images/implementation/zh/session.svg)

**断线重连。** 同一编辑事件重发时只能生效一次。练习向 Distributed Session 0.7 的固定快照两次传入同一条轨道分配事件。SDK 记录一条已接受事件，状态版本变为 1。播放位置和宿主时钟的同步见[分布式会话图](sessions.md#session)。

![云端 DAW 请求有权访问的文件区间，再校验组装的完整文件。](../../images/implementation/zh/cloud.svg)

**只取所需字节。** 本地解析器只允许读取 Daybreak 工程包，用 `read_blob_range` 先取后半段，再取前半段。按原始请求核对各响应，最后用 `assemble_efficient_blob` 校验总长度和 SHA-256。在线服务的登录、授权、存储和传输见[云端 DAW 图](sessions.md#cloud)。

```sh
python examples/sdk/workshop/exchange.py
```

输出应包含 `prepared revision: 1 accepted events: 1` 和重建包的 SHA-256。 [exchange.py](../../../examples/sdk/workshop/exchange.py)

### 在 JavaScript 与 Python 之间交换同一个工程

![后半部分先到，两个经核对的区间覆盖整个原文件。](../../images/workshop/zh/exchange-ranges.svg)

接收端先请求第 3558–7115 字节，再请求第 0–3557 字节（从 0 开始），并将每条响应与原请求核对。两个方向都能恢复原始的 7116 字节 Daybreak 工程，SHA-256 一致。原样重发一个区间也能还原相同内容。区间缺失、响应对应其他请求或任一字节被改动时，接收端会报错。

在同一工程安装 npm 包和 Python wheel，将 workshop 文件夹放在 npm 工程下。激活 Python 环境后，在 workshop 文件夹中运行以下命令。示例使用本地管道传递消息。

```sh
python exchange-pair.py
```

[Python](../../../examples/sdk/workshop/exchange-pair.py) · [JavaScript](../../../examples/sdk/workshop/exchange-peer.mjs)

继续接收前，将所选工程的 SHA-256 和字节数与保留区间中的标识比较。把歌曲标题从 Daybreak 改为 Daylight 后，新旧两个有效工程均为 7116 字节。即便偏移和请求 ID 相同，两个 SDK 都会拒绝旧版本的区间。使用新标识重新请求所需区间后，即可恢复新工程。

<a name="sound"></a>

## 听出一次音频处理改动了什么

只需一种功能的插件可以任选一行。前三项采用可控的 12 kHz 合成音，最后一项采用 48 kHz 的持续音。点开对应功能即可看到面向真实录音的素材引用、编辑计划和外部引擎实现图。

![左侧是移调前后的频率分量，右侧是修复 480 至 520 毫秒缺口前后的波形。](../../images/workshop/zh/components.svg)

左图中青色 A 在 E4 处有明显能量，橙色 B 则在 F4 处。两边的 C4 和 G4 仍在。右图 A 中间有 40 毫秒静音，B 中已补足。图中的数据取自下面的试听 WAV。

| 功能 | 试听 | 实现与听辨要点 |
| --- | --- | --- |
| [仅改变和弦中的一个音](audio.md#pitch) | [原和弦](../../../examples/sdk/workshop/sound/mix.wav) · [中间音升高半音](../../../examples/sdk/workshop/sound/retuned.wav) | 搜索候选频率可检测到 262、330、392 Hz。只将 330 Hz 分量替换为约 349.6 Hz，试听两侧音符是否仍在。 |
| [分离混音供单独试听](audio.md#stems) | [中间音](../../../examples/sdk/workshop/sound/middle.wav) · [其余两个音](../../../examples/sdk/workshop/sound/remainder.wav) | 分别听估出的分量和残差。真实乐器的泛音彼此重叠，需要使用分轨估计引擎，并试听其他声部的串音。 |
| [利用前后声音修补缺口](audio.md#repair) | [有缺口](../../../examples/sdk/workshop/sound/damaged.wav) · [修复后](../../../examples/sdk/workshop/sound/repaired.wav) | 定位连续的零采样，从两侧完好的波形估出 40 帧周期再填补。在这段固定周期信号上，修复结果逐采样等于原音。 |
| [拉长持续段](audio.md#warp) | [A](../../../examples/sdk/anchored-sustain/source.wav) · [B](../../../examples/sdk/anchored-sustain/extended.wav) | 将 440 Hz 单音从 0.5 秒延长到 0.75 秒。对比各长 0.25 秒的起音和收音，听延长的持续段。 |

`components.py` 只需 Python 标准库。这里的数据反映可控合成音的结果。真实录音的质量要结合目标素材和实际引擎试听。 [components.py](../../../examples/sdk/workshop/components.py)

```sh
python examples/sdk/workshop/components.py my-components
```

<a name="voice"></a>

## 把三个音节交给歌声引擎，只减弱辅音

Core 曲谱将 さ・い・う、国际音标 `/s a/ /i/ /u/` 与 C4、E4、G4 对齐。接收端按 ID 解析 `lyrics.alignments` 并加上片段起点。WAV 从全曲 2.500 秒处开始，时长 1.875 秒。

![三个歌声音符的振幅包络，A 与 B 仅在开头的 /s/ 段不同。](../../images/workshop/zh/syllables.svg)

听两段开头 85 毫秒的摩擦音。B 中 `/s/` 的增益为 A 的 0.18 倍，随后的元音、音高和呼吸声采样完全一致。

[带发音的曲谱](../../../examples/sdk/workshop/syllables.ostf) · [歌声 A](../../../examples/sdk/workshop/voice/base.wav) · [辅音减弱 B](../../../examples/sdk/workshop/voice/consonant.wav) · [歌声适配示例](../../../examples/sdk/workshop/voice.py)

```sh
python examples/sdk/workshop/voice.py my-voice --control consonant
```

换一个输出目录，把 `--control` 依次设为 `pitch`（音高）、`brightness`（泛音倾斜度）、`formants`（共振峰）或 `breath`（音尾气声），每次只比较一项。这些参数属于教学合成器。产品要生成自然歌声，应把发音、强弱、表情映射到歌声引擎，并试听吐字与乐句。参见[独立控制](audio.md#timbre)、[歌声合成](audio.md#singing)和[歌声软件的数据交接](score.md#handoff)。
