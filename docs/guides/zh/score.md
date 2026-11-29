# 传递和弦谱与人声数据

[![English](../../images/nav/lang-en.svg)](../en/score.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/score.md) [![Español](../../images/nav/lang-es.svg)](../es/score.md) [![简体中文](../../images/nav/lang-zh.svg)](score.md)

键盘应用可以只读四小节 Lite 和弦谱；歌声编辑器可以接收带有音素和音符关联的 Score。按用途选择一个示例即可。

[![协作与 AI](../../images/nav/sessions-zh.svg)](sessions.md) [![音频编辑](../../images/nav/audio-zh.svg)](audio.md)

## 选择用途

- [只传一张四小节和弦谱](#lite)
- [让吉他和钢琴共享同一套和声](#harmony)
- [把歌词和音符交给歌声编辑器](#handoff)

<a name="setup"></a>

### 运行示例前的准备

将所用语言的发行包下载到仓库工作副本的根目录，在该目录执行对应的命令。使用 Node.js 22 或更高版本，或者使用 Python 3.11 或更高版本的虚拟环境。 [下载发行包](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

**JavaScript / TypeScript**

```sh
npm install --offline ./ostf-sdk-development-0.1.0.tgz
```

**Python**

```sh
python -m pip install --no-index ./ostf_sdk_development-0.1.0-py3-none-any.whl
```

在工作副本的根目录运行示例。将 JavaScript 示例保存为 Node.js ES 模块（`.mjs`）。安装 Python 版即可使用本指南中的 `ostf-validate` 命令。

<a name="lite"></a>

## 只传一张四小节和弦谱

排练前，只需用一个 Lite 文件把歌名、拍号和四个和弦发给乐手。

![Am、F、C、G 在 Core 中分别从第 0、3840、7680、11520 tick 开始。](../../images/workflows/lite.svg)

*Am、F、C、G 在 Core 中分别从第 0、3840、7680、11520 tick 开始。*

**实现**　可直接读取 `sections[0].chords`。需要精确位置时，调用 `expandLite` / `expand_lite` 并设置事件上限。Lite 1.0.0 展开为 Core 5.4.0。如果接收方需要 6.0，再显式迁移。反向转换时查看损失报告。

### 动手试一试 · JavaScript / Python

```js
import { readFile } from "node:fs/promises";
import { expandLiteBytes } from "ostf-sdk-development";

const bytes = await readFile("examples/sdk/four-bars.ostfl.json");
const { core } = expandLiteBytes(bytes, 65536, 128);
console.log(core.harmony.chords.map(({ start, label }) => [start, label]));
```

```python
from pathlib import Path
from ostf_sdk import expand_lite_bytes

data = Path("examples/sdk/four-bars.ostfl.json").read_bytes()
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

[four-bars.ostfl.json](../../../examples/sdk/four-bars.ostfl.json) · [lite-expansion.md](../../../examples/sdk/lite-expansion.md)

<a name="harmony"></a>

## 让吉他和钢琴共享同一套和声

两种乐器可以同时换和弦，又各自选择合适的指法和伴奏。

![和弦符号与位置一起传递，具体的音符排列由演奏方决定。](../../images/workflows/harmony.svg)

*和弦符号与位置一起传递，具体的音符排列由演奏方决定。*

**实现**　读取 `harmony.chords` 的 `id`、`start`、`duration`、`label`，以及 `ppq`、拍号和速度。保留作者写入的调性、音阶和段落边界。需要重现特定转位或节奏时，把实际音符写进轨道。单个和弦名可以对应多种排列。

[four-bars.ostfl.json](../../../examples/sdk/four-bars.ostfl.json)

<a name="handoff"></a>

## 把歌词和音符交给歌声编辑器

示例中的人声从第二小节开始唱三个元音。编辑器可以同时导入文字、IPA 音素和音高。

![歌词单元 u1 通过 ID 关联到音符 n1；音符的起点相对于片段。](../../images/workflows/handoff.svg)

*歌词单元 u1 通过 ID 关联到音符 n1；音符的起点相对于片段。*

**实现**　用 `openProject` / `open_project` 打开 Score，并解析 `lyrics.alignments` 中的 `unitIds` 和 `noteIds`。有 `voiceId` 时检查其轨道和歌词文档。交付文字、音标体系、音高、时值和相对曲首的位置。一字多音应保留多对多关联。

### 动手试一试 · Python

```python
import json
from pathlib import Path
from ostf_sdk import inspect_native_core_candidate

source = Path("examples/sdk/three-vowels.ostf").read_bytes()
handle = inspect_native_core_candidate(source, 65536)
score = json.loads(handle.original.copy_bytes())
units = {u["id"]: u for u in score["lyrics"]["units"]}
notes = {n["id"]: (clip["start"] + n["start"], n["duration"], n["pitch"])
         for track in score["tracks"] for clip in track["clips"] for n in clip["notes"]}
for link in score["lyrics"]["alignments"]:
    print([units[u]["phonetics"][0]["symbols"] for u in link["unitIds"]],
          [notes[n] for n in link["noteIds"]])
```

第一行是元音 `a`、距曲首 3840 tick、时长 960 tick、MIDI 音高 60。这些是传给歌声编辑器的数据。

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf)

## 参考资料

[![API 索引](../../images/nav/api-zh.svg)](../../../sdk/API_REFERENCE.md) [![下载](../../images/nav/download-zh.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

[OSTF 6.0.0](../../../spec/6.0/SPECIFICATION.md) · [SDK 0.1.0](../../../sdk/SCOPE.json)
