# 传递和弦谱与人声数据

[![English](../../images/nav/lang-en.svg)](../en/score.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/score.md) [![Español](../../images/nav/lang-es.svg)](../es/score.md) [![简体中文](../../images/nav/lang-zh.svg)](score.md)

[![安装 SDK](../../images/nav/install-zh.svg)](start.md) [![用 AI 开发](../../images/nav/build-zh.svg)](build.md)

键盘应用可以只读四小节 Lite 和弦谱；歌声编辑器可以接收带有音素和音符关联的 Score。按用途选择一个示例即可。

和弦查看器只需读取 Lite 的和弦名称；发音编辑器可只读取歌词与音符的对应关系。这两种用途都不需要录音素材。

[![协作与 AI](../../images/nav/sessions-zh.svg)](sessions.md) [![音频编辑](../../images/nav/audio-zh.svg)](audio.md) [![动手试听](../../images/nav/lab-zh.svg)](workshop.md#song)

## 选择用途

- [只传一张四小节和弦谱](#lite)
- [让吉他和钢琴共享同一套和声](#harmony)
- [把歌词和音符交给歌声编辑器](#handoff)
- [读取所选唱段的音符和歌词](#lyric-window)
- [读取提前进入的辅音](#phoneme-window)
- [读取持续音期间的 MIDI 消息](#midi-messages)

<a name="setup"></a>

### 运行示例前的准备

安装实习图解展示了在独立的 `ostf-lab` 文件夹中下载、创建虚拟环境和核对输出的过程。本章使用 `examples/sdk/` 路径的示例请按下方仓库工作副本的步骤运行。 [安装图解](start.md#download)

将所用语言的发行包下载到仓库工作副本的根目录，在该目录执行对应的命令。使用 Node.js 22 或更高版本，或者使用 Python 3.11 或更高版本的虚拟环境。 [下载发行包](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

**JavaScript / TypeScript**

```sh
npm install --offline ./ostf-sdk-development-0.6.0.tgz
```

**Python**

```sh
python -m pip install --no-index ./ostf_sdk_development-0.6.0-py3-none-any.whl
```

在工作副本的根目录运行示例。将 JavaScript 示例保存为 Node.js ES 模块（`.mjs`）。安装 Python 版即可使用本指南中的 `ostf-validate` 命令。

<a name="note-window"></a>

### 读取钢琴卷帘选区内的音符

在两个小节交界处选择一段旋律。SDK 按原始顺序返回 MIDI 音高 60、67、64。55 在选区起点结束，72 在选区终点开始，因此均未选中。在仓库根目录运行以下示例。返回的起止位置从乐曲起点计算，并保留音符的完整时值。

![绿色的三个音符与 3600 至 4320 tick 的选区重叠。](../../images/api/zh/lite-note-window.svg)

```js
import { readFileSync } from 'node:fs';
import { readLiteNoteWindow } from 'ostf-sdk-development';
const data = readFileSync('examples/sdk/note-window/phrase.ostfl');
const notes = readLiteNoteWindow(data, 3600, 4320, 65536, 128);
console.log(notes.map(n => n.pitch));
```

```python
from pathlib import Path
from ostf_sdk import read_lite_note_window
data = Path('examples/sdk/note-window/phrase.ostfl').read_bytes()
notes = read_lite_note_window(data, 3600, 4320, 65536, 128)
print([n.pitch for n in notes])
```

[Lite JSON](../../../examples/sdk/note-window/phrase.ostfl) · [SVG / Python](../../../examples/sdk/note-window/draw.py) · [API](../../read/zh/sdk/API_REFERENCE.md#read-a-lite-note-window)

<a name="first-chart"></a>

### 选做练习：读取四小节和弦谱

安装后可以尝试读取和弦进行。通过以下链接将和弦谱及所选语言的示例程序保存到 `ostf-lab`。在 GitHub 文件页面选择 **Download raw file**。

[四小节 Lite 谱](../../../examples/sdk/four-bars.ostfl) · [JavaScript 示例](../../../examples/sdk/first-chart/chart.mjs) · [Python 示例](../../../examples/sdk/first-chart/chart.py)

**Node.js**

```sh
node chart.mjs four-bars.ostfl
```

**Python · Windows**

```powershell
.\.venv\Scripts\python.exe chart.py four-bars.ostfl
```

**Python · macOS / Linux**

```sh
.venv/bin/python chart.py four-bars.ostfl
```

最后一行应为 `11520 G`。若和弦谱位于其他目录，请将 `four-bars.ostfl` 换成对应文件的路径。

<a name="lite"></a>

## 只传一张四小节和弦谱

排练前，只需用一个 Lite 文件把歌名、拍号和四个和弦发给乐手。

![Am、F、C、G 在 Core 中分别从第 0、3840、7680、11520 tick 开始。](../../images/workflows/zh/lite.svg)

*Am、F、C、G 在 Core 中分别从第 0、3840、7680、11520 tick 开始。*

**实现**　可直接读取 `sections[0].chords`。需要精确位置时，调用 `expandLite` / `expand_lite` 并设置事件上限。Lite 1.0.0 展开为 Core 5.4.0。如果接收方需要 6.0，再显式迁移。反向转换时查看损失报告。

![四小节 Lite 和弦谱 → sections\[\].chords → 和弦谱应用直接显示名称 / 用 SDK 展开为带时间的 Core 事件](../../images/implementation/zh/lite.svg)

[打开六小节的 Lite 和展开后的曲谱](workshop.md#song)

### 动手试一试 · JavaScript / Python

```js
import { readFile } from "node:fs/promises";
import { expandLiteBytes } from "ostf-sdk-development";

const bytes = await readFile("examples/sdk/four-bars.ostfl");
const { core } = expandLiteBytes(bytes, 65536, 128);
console.log(core.harmony.chords.map(({ start, label }) => [start, label]));
```

```python
from pathlib import Path
from ostf_sdk import expand_lite_bytes

data = Path("examples/sdk/four-bars.ostfl").read_bytes()
core = expand_lite_bytes(data, 65536, 128).core
print([(c["start"], c["label"]) for c in core["harmony"]["chords"]])
```

两个语言版本返回相同的四个位置和和弦名。

```text
0  Am
3840  F
7680  C
11520  G
```

[four-bars.ostfl](../../../examples/sdk/four-bars.ostfl) · [lite-expansion.md](../../read/zh/examples/sdk/lite-expansion.md)

### 只接入 Lite 转换

和弦查看器可以直接读取 `sections[].chords` 中的名称。若应用需要带时间的音符或和弦，可先查询已安装 SDK 声明的 Lite 转换能力。

```python
import json
from ostf_sdk import describe_capabilities

profile = json.loads(describe_capabilities())
offer = next(o for o in profile["offers"] if o["id"] == "standalone-lite")
for claim in profile["claims"]:
    if claim["id"] in offer["claimIds"]:
        print(claim["module"], claim["moduleVersion"], claim["featureIds"])
```

SDK 0.6.0 的输出为 `lite 1.0.0 ['lite.expand', 'lite.collapse']`。这项声明适用于独立 Lite 与 Core 文件。示例无需加载 OSTFP 素材或歌声引擎。

[试用两个 3/4 拍小节](../../read/zh/examples/sdk/lite-expansion.md) · [practice.ostfl](../../../examples/sdk/practice.ostfl)

<a name="lite-projection"></a>

### Lite 导出被拒绝时保留原曲

Am、F、C、G 四个和弦都能用 Lite 表示。排练用的 Core 还含有副标题和歌曲语言列表。若音乐人只允许省略副标题，SDK 将在 /song/languages 处停止导出。报告记录原始 Core 的 URI、字节数和 SHA-256，策略为 allow-loss、状态为 rejected，且没有输出文件记录。音乐人决定可省略哪些信息前，仍可继续使用原始文件。

[rehearsal.ostf](../../../examples/sdk/lite-projection/rehearsal.ostf) · [JavaScript](../../../examples/sdk/lite-projection/inspect.mjs) · [Python](../../../examples/sdk/lite-projection/inspect.py)

### 从仅含 Score 的项目导出四个和弦

乐队需要项目中的四个和弦。打开示例并允许省略歌曲副标题和语言列表。SDK 返回带和弦进行的 Lite 文件，报告中列出被省略的两个字段在 Score 中的位置。源文件的 SHA-256 对应整个项目。如果项目包含录音或制作文档，请保留项目并查看拒绝报告。

![源项目保留排练副标题和语言列表。四个和弦出现在两个文件中。](../../images/workflows/zh/lite-projection.svg)

[rehearsal.ostfp](../../../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../../../examples/sdk/lite-projection/list-omissions.mts) · [JavaScript](../../../examples/sdk/lite-projection/project.mjs) · [Python](../../../examples/sdk/lite-projection/project.py)

显示导出操作前，先读取已安装 SDK 的能力声明。独立 Score 使用 Core 对应的声明，项目使用 OSTFP 对应的声明。两者均有输入条件。实际转换文件并检查报告后，再分享和弦进行。

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

在 JavaScript 编辑器中，用户可以在导出 Lite 时打开另一首歌。报告保留导出开始时的输入和输出 URI，包括宿主通过 getter 提供 URI 的情况。可用报告中的源文件指纹确认导出的和弦进行属于哪首歌。

### 在 Rust 编辑器中显示选区时长

示例文件每四分音符有 960 tick。第一拍为 62.5 BPM，时长 0.96 秒；下一拍为 125 BPM，时长 0.48 秒。Rust 预览中选择这两拍会得到 1.44 秒。计算使用源 Score 的 tick。演奏计划中反复段落每次播放的位置单独计算。

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1920
```

```text
1.440000 s
```

![两拍各占 960 tick。第一拍为 62.5 BPM，时长是 125 BPM 下一拍的两倍。](../../images/workflows/zh/selection-time.svg)

[selection_time.rs](../../../sdk/rust/examples/selection_time.rs) · [Core](../../../examples/sdk/decimal-clocks.candidate.ostf)

#### 以音频帧数衡量选区

在 44,100 Hz 下，此文件的第一拍占 42,336 帧，第二拍占 21,168 帧，共计 63,504 帧。仅选择第一个 tick 得到 441/10 帧（44.1 帧）。宿主可以保留分数，直到需要确定波形或缓冲区的整数边界。

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1 44100
```

```text
441/10 frames
```

将波形与保存的作品对齐时，把 Core 原始字节传给 ostfElapsedSourceSampleFrames。每四分音符 480 tick、速度 120.1 BPM、采样率 44,100 Hz 时，第一个 tick 恰好持续 55125/1201 个采样帧。Rust 的 elapsed_sample_frames 得到相同分数。如果 C++ 编辑器已在内存中修改速度，请用 ostfElapsedSampleFrames 计算编辑后的值。

```sh
selection_frames examples/sdk/decimal-clocks.candidate.ostf 0 1 44100
```

[selection_frames.cpp](../../../examples/sdk/selection_frames.cpp)


<a name="harmony"></a>

## 让吉他和钢琴共享同一套和声

两种乐器可以同时换和弦，又各自选择合适的指法和伴奏。

![和弦符号与位置一起传递，具体的音符排列由演奏方决定。](../../images/workflows/zh/harmony.svg)

*和弦符号与位置一起传递，具体的音符排列由演奏方决定。*

**实现**　读取 `harmony.chords` 的 `id`、`start`、`duration`、`label`，以及 `ppq`、拍号和速度。保留作者写入的调性、音阶和段落边界。需要重现特定转位或节奏时，把实际音符写进轨道。单个和弦名可以对应多种排列。

![Core 和声与段落 → 读取小节位置与和弦 ID → 吉他选择自己的指法 / 用实际音符传递指定转位](../../images/implementation/zh/harmony.svg)

[听钢琴和贝斯如何共享和弦进行](workshop.md#song)

[four-bars.ostfl](../../../examples/sdk/four-bars.ostfl)

<a name="handoff"></a>

## 把歌词和音符交给歌声编辑器

示例中的人声从第二小节开始唱三个元音。编辑器可以同时导入文字、IPA 音素和音高。

![歌词单元 u1 通过 ID 关联到音符 n1；音符的起点相对于片段。](../../images/workflows/zh/handoff.svg)

*歌词单元 u1 通过 ID 关联到音符 n1；音符的起点相对于片段。*

**实现**　用 `openProject` / `open_project` 打开 Score，并解析 `lyrics.alignments` 中的 `unitIds` 和 `noteIds`。有 `voiceId` 时检查其轨道和歌词文档。交付文字、音标体系、音高、时值和相对曲首的位置。一字多音应保留多对多关联。

![歌词单元 u1 与国际音标 a + 音符 n1 与片段起始 tick → alignment1 连接两个 ID → 向歌声编辑器传入音素、音高和起音时间](../../images/implementation/zh/handoff.svg)

[对比三个音节的曲谱和试听音频](workshop.md#voice)

### 动手试一试 · Python

```python
import json
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project

source = Path("examples/sdk/three-vowels.ostf").read_bytes()
limits = OstfpLimits(max_archive_bytes=65536, max_members=10, max_expanded_bytes=65536)
score = json.loads(open_project(source, limits).original.copy_bytes())
tempo = score["timeline"]["tempoChanges"]
if len(tempo) != 1 or tempo[0]["at"] != 0:
    raise ValueError("This example requires a constant tempo from tick zero.")
ms_per_tick = 60000 / (tempo[0]["bpm"] * score["ppq"])

lyrics = score["lyrics"]
voice = next(v for v in lyrics["voices"] if v["id"] == "voice1")
track = next(t for t in score["tracks"] if t["id"] == voice["trackId"])
phrases = {p["id"] for p in lyrics["phrases"] if p["documentId"] == voice["documentId"]}
units = {u["id"]: u for u in lyrics["units"] if u["phraseId"] in phrases}
notes = {n["id"]: (clip["start"] + n["start"], n["duration"], n["pitch"])
         for clip in track["clips"] for n in clip["notes"]}
for link in lyrics["alignments"]:
    if link.get("voiceId") == voice["id"]:
        words = [(units[u]["text"], units[u]["phonetics"]) for u in link["unitIds"]]
        events = [(pitch, round(start * ms_per_tick), round(length * ms_per_tick))
                  for start, length, pitch in (notes[n] for n in link["noteIds"])]
        print(words, events)
```

本例速度恒定。第一行是「あ」、国际音标 `a`、MIDI 音高 60、起音 2500 ms、时长 625 ms。歌词单元和音符保留原有分组，也能保留一个字跨多个音的对应关系。遇到变速时，应按各区间的速度分段换算。

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf)

## 参考资料

[![API 索引](../../images/nav/api-zh.svg)](../../read/zh/sdk/API_REFERENCE.md) [![下载](../../images/nav/download-zh.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

[OSTF 6.0.0](../../read/zh/spec/6.0/SPECIFICATION.md) · [SDK](../../../sdk/SCOPE.json)

## 读取 Core 选区

在两轨 Core 6.0.0 乐谱中查询 [360, 600)。已选 Comp 的旋律音符从 240 延续至 720，结果还包含两个节奏音符。

![原始音符范围与选区](../../images/api/zh/core-note-window.svg)

[JavaScript](../../../examples/sdk/core-note-window/read.mjs) · [Python](../../../examples/sdk/core-note-window/read.py) · [API](../../../sdk/reference/README.zh.md)

<a id="visit-note-window"></a>

## 显示每次反复演奏时选用的录音片段

两次旋律在原谱中都从第240 tick开始。第一次采用保存的Comp，MIDI音高67从演奏位置240持续到720，跨过480处的段落边界。第二次采用该Visit指定的Comp，音高60从演奏位置960持续到本次Visit的终点1200。

![在演奏时间轴上比较两次反复的音高和时长](../../images/api/zh/visit-notes.svg)

[JavaScript](../../../examples/sdk/visit-note-window/read.mjs) · [Python](../../../examples/sdk/visit-note-window/read.py) · [Core](../../../examples/sdk/visit-note-window/repeat.ostf) · [API](../../read/zh/sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

<a id="visit-parts"></a>

## 在第二遍让节奏轨休止

第一遍有一个旋律音符和两个候选节奏音符。第二遍将节奏轨的 Part 设为 `silent`，替代旋律仍在第 960 至 1200 tick 之间演奏。浅色鼓点的概率为 0.5。

![第二遍只保留旋律，节奏轨休止](../../images/api/zh/visit-parts.svg)

~~~sh
node examples/sdk/visit-note-window/read.mjs examples/sdk/visit-note-window/rest-on-repeat.ostf
python examples/sdk/visit-note-window/read.py examples/sdk/visit-note-window/rest-on-repeat.ostf
~~~

[Score](../../../examples/sdk/visit-note-window/rest-on-repeat.ostf) · [API](../../read/zh/sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

<a id="format-exchange"></a>

## 与 MIDI 2.0、DAWproject 和 MusicXML 交换

<a id="exchange-midi2"></a>

### OSTF 与 MIDI 2.0 双向转换

![OSTF 与 MIDI 2.0 双向转换](../../images/structure/zh/exchange-midi2.svg)

适配器设计。把 Core 的时刻转换为 Note On/Off，分配 Group 和 Channel。导入时配对消息并记录精度与属性损失。MIDI Clip File 保存带时间的 UMP。

[MIDI Association · UMP / MIDI 2.0](https://midi.org/midi-2-0-protocol) · [Bit scaling](https://midi.org/midi-2-0-bit-scaling-and-resolution) · [MIDI Clip File / Profiles](https://midi.org/the-state-of-midi-2-0-high-resolution-performance-and-the-rise-of-profiles-update-feb-2026)

<a id="exchange-expression"></a>

### 从演奏指令到输出

![从演奏指令到输出](../../images/structure/zh/exchange-expression.svg)

先解析 Visit、声部和音符，再使用接收端支持的力度或控制消息。音素、呼吸和唱法可由兼容歌声引擎处理，并记录近似项。

<a id="exchange-dawproject"></a>

### 从 OSTFP 到 DAWproject

![从 OSTFP 到 DAWproject](../../images/structure/zh/exchange-dawproject.svg)

将轨道与片段映射到 Arrangement，借助 Manifest 解析通道、发送、自动化、WAV 与插件状态。换算 tick 与源音频偏移，验证 project.xml 并重新打开核对。

[DAWproject format](https://github.com/bitwig/dawproject) · [Project.xsd](https://github.com/bitwig/dawproject/blob/main/Project.xsd)

<a id="exchange-musicxml"></a>

### 从 OSTF 到 MusicXML

![从 OSTF 到 MusicXML](../../images/structure/zh/exchange-musicxml.svg)

按 Notation 映射声部、小节、音符与指示。以 divisions 精确表示有理时值。导入时保留原件并记录损失。SDK 转换尚未验证。

[MusicXML 4.0 · Notation basics](https://www.w3.org/2021/06/musicxml40/tutorial/notation-basics/)

<a id="exchange-notation-control"></a>

### 记谱符号与播放

![记谱符号与播放](../../images/structure/zh/exchange-notation-control.svg)

共享速度和反复可显示在全局轨道，力度可限定到声部。提案保留印刷符号，另行解析播放值，不改变模式。

三小节示例验证了仅作用于长笛的渐强、两个反复结尾和显式播放速度。即使文件指定按每分钟 108 个四分音符播放，谱面仍显示附点四分音符等于 90。 [MusicXML 示例与播放示意图](../../../examples/sdk/musicxml-playback/README.md)

参考读取工具会说明初始播放速度取自哪条指令，并为超出范围的输入提供诊断。 [初始速度读取与诊断](../../../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

导入预览会显示可新增或复用的速度信息，以及与现有 Core 数据冲突的值。 [速度导入预览](../../../examples/sdk/musicxml-playback/README.md#tempo-import-preview)

核对预览记录的两个原始文件摘要后，可以生成独立的 Core 候选文件。 [生成并重新读取 Core 候选文件](../../../examples/sdk/musicxml-playback/README.md#tempo-import-staging)

参考宿主在导入速度时会保留另一位编辑者保存的曲名，并通过撤销和重做恢复相应的保存状态。 [条件保存与撤销](../../../examples/sdk/musicxml-playback/README.md#tempo-import-save)

对于包含本地素材和静态路由的 OSTFP，速度导入预览会列出需要更新的成员。 [OSTFP 候选文件与引用示意图](../../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp)

OSTFP 参考宿主会检测 Manifest 的并发修改，并在撤销和重做后重新验证相同的 WAV 和路由。 [OSTFP 保存、撤销和重做](../../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

降低速度后，原速播放的录音片段在秒时间轴上的起点可能推迟，而引用的源音频帧范围保持一致。 [录音片段与速度对照](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo)

导入速度之前，可以用只读报告对比录音的起点、实际读取的帧边界和末尾静音时长。 [导入速度前检查录音片段](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

可以一次检查项目中的所有录音，并记录已确认的时间报告及对应的 WAV 文件。 [检查并确认多段录音](../../../examples/sdk/musicxml-playback/README.md#multiple-recordings-acceptance)

保存和撤销速度变更后，可以核对 DAW 保存的 OSTFP 及逐通道导出的音频。 [验证 DAW 速度变更的保存结果与音频](../../../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

确认录音的时间位置后，可以生成保留原始 tick 和音频帧范围的 OSTFP 候选。 [从已接受的速度审查生成候选](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo-candidate) · [对比两个宿主的保存与撤销](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

[MusicXML · Wedge](https://www.w3.org/2021/06/musicxml40/musicxml-reference/examples/wedge-element/) · [MusicXML · Sound](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/sound/)

<a id="exchange-plugin-state"></a>

### 恢复第三方插件状态

![恢复第三方插件状态](../../images/structure/zh/exchange-plugin-state.svg)

Production 保存设备顺序、身份和 stateAssetId。Manifest 关联实际状态字节。加载前核对兼容插件，缺失时保留状态并遵循声明的策略。

<a id="vocal-arrangement"></a>

## OSTF 如何描述主旋律、和声、歌词与唱法

![OSTF 如何描述主旋律、和声、歌词与唱法](../../images/structure/zh/vocal-data-lanes.svg)

主旋律以 D4 和 F4 延续同一个“Sa”，和声拥有自己的音符、歌词和表情。 `lyrics.units[].text` 保存显示文字，`lyrics.alignments[]` 关联歌词、声部和音符。Chorus 声明用 `memberTrackIds` 汇集 Vocal 声部声明。 `phonemeEvents[]` 以相对片段的 tick 指定发音，允许辅音先于音符。

<a id="vocal-expression-controls"></a>

## 可以描述哪些演唱方式？

![可以描述哪些演唱方式？](../../images/structure/zh/vocal-expression-controls.svg)

`pitchCurves[]` 以音分记录相对音高。 `expressionCurves[]` 以 0～1 分别描述力度、气声、张力、明亮度和有声性。 `techniques[]` 标注颤音、连唱、假声、耳语等唱法。 `breathEvents[]` 标记独立的吸气或呼气。兼容的歌声引擎解释这些数据。SDK 示例读取歌词对齐及音素时序。

[lyric-window](#lyric-window) · [phoneme-window](#phoneme-window)

<a id="vocal-editor-exchange"></a>

## 如何传给 Synthesizer V 或 VOCALOID

![如何传给 Synthesizer V 或 VOCALOID](../../images/structure/zh/vocal-editor-exchange.svg)

这是适配器设计，原生项目生成和来回转换尚未验证。Synthesizer V Studio 2 Pro 可导入 MIDI，也可借公开脚本 API 创建音符组并传递 blick 时间、歌词和兼容的音素。VOCALOID6/7 可导入 MIDI 并设置速度、拍号与编码。检查发音和表情后在编辑器保存 `.svp`、`.vpr`（6）或 `.vprx`（7）。产品可导入兼容的 `.vsqx`。按源 ID 记录无法传递的字段，并保留 OSTF 原件。

[Synthesizer V Studio 2 Pro](https://sv2.docs.dreamtonics.com/en/project) · [Dreamtonics Note API](https://resource.dreamtonics.com/scripting/Note.html) · [VOCALOID6](https://rsc-net.vocaloid.com/assets/pdf_files/bb/VOCALOID_Reference_Manual_ENG.pdf#page=15) · [VOCALOID7](https://rsc-net.vocaloid.com/assets/pdf_files/cc/VOCALOID_Reference_Manual_ENG.pdf#page=15)

<a id="lyric-window"></a>

## 读取所选唱段的音符和歌词

歌唱编辑器可以显示副歌中哪些音符共用一个音节。示例中的“Ah”从 D4 延续到 F4，接下来的 E4 没有歌词。

![D4 和 F4 共用“Ah”，E4 没有歌词。](../../images/api/zh/lyric-window.svg)

选择 4800–6720 tick 会得到 F4 和 E4。对齐组仍包含 D4 和 F4，因此能看出 F4 在延唱“Ah”。用单元 ID 查找歌词文本。单元数和音符数可能不同。

依次传入独立 Core 6.0.0 文件的字节、轨道 ID、源时间轴上的起止 tick、输入字节上限与遍历预算。区间含起点、不含终点。相交的音符保留原始起止位置。

```js
const { notes, alignments, unitText } =
  readCoreLyricWindow(score, "lead", 4800, 6720, 65536, 2000);
console.log(notes.map(n => n.id));                  // ["lead.f", "lead.e"]
console.log(unitText[alignments[0].unitIds[0]]);    // "Ah"
```

```python
part = read_core_lyric_window(score, "lead", 4800, 6720, 65536, 2000)
print([n.id for n in part.notes])                  # ['lead.f', 'lead.e']
print(part.unit_text[part.alignments[0].unit_ids[0]])  # Ah
```

此只读查询使用源时间轴中保存的 Comp，暂不支持 Clip Choices。区间无效、引用缺失和超限会返回各自的 SDK 诊断。发音推断和歌声生成由歌唱引擎负责。

[chorus.ostf](../../../examples/sdk/lyric-window/chorus.ostf) · [JavaScript / TypeScript](../../../examples/sdk/lyric-window/read.mjs) · [Python](../../../examples/sdk/lyric-window/read.py)

<a id="phoneme-window"></a>

## 读取提前进入的辅音

歌手在副歌强拍前发出“Sa”的辅音。片段始于 3840 tick。s 提前 120 tick，从 3720 延续到 3880。元音 a 的区间是 3880–4440。

![读取提前进入的辅音](../../images/api/zh/phoneme-window.svg)

选择 [3800, 3960) 可找到两个事件。每行保留完整区间、相对片段的有符号偏移、音标体系、符号、歌词单元 ID，以及已写入的音符 ID、命名空间和顺序。片段起点加偏移量即为源时间轴上的起点。

```js
const events = readCorePhonemeWindow(score, "voice.lead", "chorus", 3800, 3960, 65536, 2000);
console.log(events.map(e => [e.symbol, e.startTick]));  // [["s", 3720], ["a", 3880]]
```

```python
events = read_core_phoneme_window(score, "voice.lead", "chorus", 3800, 3960, 65536, 2000)
print([(e.symbol, e.start_tick) for e in events])  # [('s', 3720), ('a', 3880)]
```

结果按源时间轴起点排序。同刻事件只要有一个指定顺序，其余也必须指定且互不重复。全部省略时保留文件顺序供显示，实际发音顺序未定。即使歌词有读音，片段未写入定时音素时也返回空列表。

[phrase.ostf](../../../examples/sdk/phoneme-window/phrase.ostf) · [JavaScript](../../../examples/sdk/phoneme-window/read.mjs) · [Python](../../../examples/sdk/phoneme-window/read.py)

<a name="midi-messages"></a>

### 读取持续音期间的 MIDI 消息

此示例使用 0.7.0 候选版或之后的开发构建。

开发版 SDK 可绘出指定 Core 片段中保存的控制点。CC11 控制表情，通道压力作用于整个通道，复音键压带有键号。弯音的中点为 8192，具体音程由接收音源决定。

![持续 D4 期间的 MIDI 消息](../../images/api/zh/midi-messages.svg)

选取源时间轴 [4800, 6720) 时，可见 CC11 为 96、通道压力为 64、D4 键压为 80、弯音为 10240。回到中点 8192 的消息恰在右端，属于下一区间。音符起音力度仍为 80。

[Core](../../../examples/sdk/score-expression/hold-the-d.ostf) · [JavaScript](../../../examples/sdk/score-expression/read-midi.mjs) · [Python](../../../examples/sdk/score-expression/read-midi.py)
