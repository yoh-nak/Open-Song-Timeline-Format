<a id="musicxml-notation-and-playback-fixture"></a>
# MusicXML 记谱与播放示例

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/musicxml-playback/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/musicxml-playback/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/musicxml-playback/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../examples/sdk/musicxml-playback/README.md)


[MusicXML → OSTF → 交互式 → Intercambio →▁多相](roundtrip.md)

[▁导出旋律](export.md)

[进口相容性 进口相相容性](stable-import.md)


[MusicXML 记谱与播放指南](../../../../../guides/zh/score.md#exchange-notation-control)

[两个结尾](../../../../../../examples/sdk/musicxml-playback/two-endings.musicxml)是供长笛和大提琴使用的三小节 MusicXML 4.0 乐谱。[预期结果](../../../../../../examples/sdk/musicxml-playback/expected.json)记录导入器应保留的区别，请与原谱对照阅读。

```mermaid
flowchart LR
    T["Dotted quarter = 90"] --> M["Notation mark: quarter, one dot, 90"]
    T --> Q["Calculated: 90 × 3/2 = 135"]
    S["MusicXML sound tempo = 135"] --> B["Core playback: 135 quarter-note BPM"]
    H["Flute wedge: first beat only"] --> N["Notation span: flute, staff 1, voice 1"]
    N --> A["Playback intensity pending a mapping"]
    R["Written measures: common bar, 1st ending, 2nd ending"] --> V["Core Visits: 1 → 2 → 1 → 3"]
```

| MusicXML 输入 | 要核对的 OSTF 映射 |
| --- | --- |
| `metronome` 和 `sound tempo` | 在 `notation.marks[].tempo` 中保留显示的拍单位。将显式播放速度用于 `timeline.tempoChanges[].bpm`。单独记录换算为四分音符速度的结果。 |
| 长笛 `wedge` 的起止 | 在 `notation.spans[]` 保留声部和谱表锚点，大提琴不在范围内。映射提供起止值和目标之前，播放力度保持未确定。 |
| `repeat` 和编号 `ending` | 在 `notation.navigation[]` 保留写入的小节线，包括未闭合的第二结尾括号。使用 `performancePlans[].visits[]` 展开演奏顺序，并保留各 Visit 的源位置。 |

验证器还运行两个内存变体。三者均保留谱面上的附点四分音符 = 90，折算后为每分钟 135 个四分音符。映射建议优先用显式的正 `sound tempo`，否则换算谱面速度。

| MusicXML 播放指令 | 选定的四分音符 BPM | 2/4 拍的第一小节 |
| --- | ---: | ---: |
| `sound tempo="135"` | 135 | 8/9 s |
| `sound tempo="108"` | 108 | 10/9 s |
| 无 `sound` 元素 | 135 | 8/9 秒 |

安装本仓库的 Python SDK 后运行。

```sh
python examples/sdk/musicxml-playback/check.py
```

检查读取了这个固定的XML,并将其与作者的期望相提并论. ▁它还比较了由衍生回放顺序所构建的核心计划中具有代表性的音符门. 密码 [Python▁导出命令](export.md) 写单人SDK的分数和钢琴大分 ▁一般分数转换和回放渲染仍然是今后的工作。 [W3C MusicXML 4.0 参考](https://www.w3.org/2021/06/musicxml40/musicxml-reference/)

<a id="notation-app-export"></a>

<a id="replay-a-notation-application-export"></a>
## 复现制谱应用的导出结果

 [制谱输入](../../../../../../examples/sdk/musicxml-playback/notation-app-input.musicxml) 包含七个四分音符及两个反复结尾。 [捕获的 MusicXML](../../../../../../examples/sdk/musicxml-playback/notation-app-export.musicxml) 是在 Windows x64 上用 MuseScore Studio 4.7.8 原样导出的文件，由 `-o` 转换选项生成。它包含标准 Partwise 声明，SHA-256 为 `f544ad5ce1b39a031d796ab3488cb49f577bc423708d9ceeee69f552dd7b500e`.

Python 和 Node.js 的转换检查验证了四分音符每分钟 108 拍，以及小节顺序 0、1、2、3、1、4、5、6。严格模式会在转换将省略节拍器布局或第 2、4 小节的反复结尾格式时停止。明确批准省略后，转换会写入开头速度或有限反复计划。转换报告记录未改动的导出文件的哈希。

制谱应用的 [MIDI 导出](../../../../../../examples/sdk/musicxml-playback/notation-app-playback.mid) 来自重新打开导出的 MusicXML 后进行的独立回放检查。分辨率为 480 PPQ，共有八次音符起音，每个四分音符一次，音高依次是 60、62、64、65、62、67、69、71。开头速度为每个四分音符 555,556 微秒，是 108 BPM 在 MIDI 中取整后的数值。

```sh
python -m unittest discover -s examples/sdk/musicxml-playback -p "test_*.py" -k notation_app_export
```

<a id="notation-multipart-export"></a>

<a id="compare-repeats-across-two-parts"></a>
### 比较两个声部的反复

MuseScore Studio 4.7.8 导出了一份钢琴与大提琴乐谱，两个声部具有相同的反复和结尾指示。将其导入准备好的 Core 乐谱副本后，两个 SDK 得出的 16 个音高与起音 tick 均与制谱软件的 MIDI 导出一致。反复转换保留 Core 中已有的速度。测试分别删除大提琴的反复标记，或将其左反复记号提前一个小节。两个用例都会报告 `navigation-conflict` 并指出 P2。 [制谱输入](../../../../../../examples/sdk/musicxml-playback/notation-multipart/input.musicxml) · [原始 MusicXML 导出](../../../../../../examples/sdk/musicxml-playback/notation-multipart/export.musicxml) · [原始 MIDI 导出](../../../../../../examples/sdk/musicxml-playback/notation-multipart/playback.mid) · [准备好的 Core 乐谱](../../../../../../examples/sdk/musicxml-playback/notation-multipart/score.ostf) · [实测音符起音与哈希](../../../../../../examples/sdk/musicxml-playback/notation-multipart/expected.json)

```sh
python -m unittest discover -s examples/sdk/musicxml-playback -p test_stage_repeat_plan.py -k multipart_notation_export
```

<a id="notation-dawproject-handoff"></a>

<a id="hand-off-expanded-visit-notes-in-dawproject"></a>
### 用 DAWproject 交接已展开的 Visit 音符

参考导出器接受仅含乐谱的 OSTFP，要求固定的有限计划，以及开头各一项速度和拍号。它为每条命名轨道提出一个按拍定位的 MIDI 片段。预览会标识原始归档、解析音符起止、记录补入的默认力度，并列出省略的乐谱结构。请在写入新的 DAWproject 文件前批准预览。若要编辑反复指示和书面乐谱，请保留原始 OSTFP。

```sh
python examples/sdk/export-visit-dawproject.py two-part-repeat.ostfp --plan-id from-musicxml > visit-preview.json
python examples/sdk/export-visit-dawproject.py two-part-repeat.ostfp --plan-id from-musicxml --accept visit-preview.json --output two-part-repeat.dawproject
```

保存前可在标准输出中查看不支持的 MIDI 事件或音符字段的结构化拒绝结果，包括原始乐谱中的 ID 和 JSON Pointer。成功的预览按轨道和演奏 Tick 报告同音高重叠。DAWproject 保留两个音符的时长，接收方仍需验证能否分别播放。

预览和导出时都指定 isolate-overlaps，可将同音高重叠分配到额外的可编辑音轨。预览会列出新增音轨。请为每条音轨分配使用同一音色的独立乐器实例。Windows 上的 Transit 对照保留了两个音符时长，但单轨时首音在第 6667 帧提前消音。分轨后，首音在第 26667 帧消音，第二音在第 20000 帧消音。重新打开后，事件与各自的立体声 WAV 一致。

两个独立的 Windows x64 宿主导入、保存并重新打开了同一个拆分重叠同音高音符的 DAWproject。两者都保留了三条轨道上的 17 个音符以及 108 BPM 和 1/4 拍号。在 PPQ 为 480 时，重叠的 C4 音符位于不同轨道，起止位置分别为 0 至 480 和 120 至 360 tick。复核会拒绝将第二个音符的结束位置改动 1 tick 的结果。此次比较涵盖保存的演奏数据。乐器事件传递与音频另在一个宿主中测量。

在完成两个宿主的保存和重新打开检查后，可使用音符事件传递验证器。它将所选重叠音高的事件与已审核乐谱对照，并按每个宿主的采样率将 Tick 换算为帧。采集文件把每个跟踪序号关联到乐谱轨道，验证保存文件的哈希后再比较音符 ID、起止位置和力度。CLAP 使用实测乐器事件验证，VST3 使用合成输入检查。此验证仅涵盖事件传递。

在事件采集目录中放置 capture.json。其中包含 dawprojectSha256、sourceTrackId、pitch 与以 primary 或 peer 为键的 hosts 对象。每个宿主声明 protocol、sampleRate、instrumentSha256、按审核顺序排列的 tracks，以及以 before 和 after 为键的 nativeSha256。在宿主子目录内按轨道和阶段存放跟踪文件，第一条轨道的文件名为 before-0.json 和 after-0.json。

```sh
python examples/sdk/check-dawproject-note-delivery.py REOPEN_CAPTURE DELIVERY_CAPTURE
```

VST3 采集清单可以通过 requiredProcessMode 指定处理模式。0 为实时、1 为预取、2 为离线。每个跟踪报告观测到的模式。本次宿主导出时使用模式 0，两个 C4 的消音帧均符合预期。重新打开前后，首个 Note On 都晚一帧，渲染脉冲也在该帧。精确事件检查会独立于所要求的处理模式报告时间差异。

验证器也支持省略音符 ID 的 CLAP 宿主。仅在每条轨道使用独立乐器实例时，将 addressing 设为 isolated-instance。每组音符必须包含一对端口、通道和音高均匹配的 Note On 与 Note Off。音符 ID 与逐音符表情仍是独立能力。

可选 PCM 对照要求两个宿主使用相同的 CLAP 二进制和采样率。将主宿主的立体声 Float32 混音放在 primary/before.wav 与 primary/after.wav。将对端每个实例的 Float32 回调输出保存为与 JSON 同名的 .f32 文件。验证器按项目时间对齐并叠加回调音频。其他轨道应静音。48 kHz 下，重新打开前后，离线混音与回调输出之和的 30000 帧均完全一致。对端通过 DAWproject 导入桥接。加入额外乐器的对照产生了差异。

```sh
python examples/sdk/check-dawproject-note-delivery.py REOPEN_CAPTURE DELIVERY_CAPTURE --compare-pcm
```

DAWproject 音符验收包可与复核所用的同一套 SDK 包一起提供。它检查已保留的 CLAP 音符事件及 PCM 一致性，以及 VST3 时间和处理模式不符时的预期拒绝。复核离线安装随附的 SDK 并读取采集文件，无需启动原始宿主。输出在其他 SDK 采用检查之外包含 dawprojectNoteReplay。

```sh
python tools/package_adoption_acceptance.py SDK_ADOPTION_RUN OUTPUT.zip --dawproject-note-evidence MATRIX
python -B examples/sdk/replay-adoption-bundle.py
```

如需单独验证音频，将拆分前后的两条轨道分别接到左声道和右声道的测试脉冲乐器。其余轨道保持静音，关闭响度归一化，并以会话采样率将完整演奏范围导出为立体声 Float32 或 PCM24 WAV。重新打开后再次导出。在第二个 Windows x64 宿主上，44.1 kHz 下两个 C4 的起点位于帧 0 和 6125。重新打开后，九个脉冲和全部 196000 帧 PCM 均一致。脉冲乐器用于测量起音位置。请通过乐器事件跟踪验证消音位置与力度。

```sh
python examples/sdk/check-dawproject-pulse-render.py REOPEN_CAPTURE BEFORE.wav AFTER.wav --sample-rate 44100 --left-track piano --right-track piano.overlap.2
```

使用已审阅乐谱模式比较两个原生宿主保存并重新打开分轨导出的记录。复验会重新生成 DAWproject，并逐轨检查音高、力度和起止位置。它还合并分轨以核对原始音符是否全部保留。该检查验证已保存的音符，播放结果应另行记录宿主送达的事件。

```sh
python examples/sdk/check-dawproject-reopen.py CAPTURE --reviewed-score
```

导出器会拒绝不支持的音符字段、伴随媒体和无法精确表示的拍点位置。Transit 0.7.6 导入了两轨文件，并在新进程中重新打开保存的项目。重开后的 16 个音高、起止位置、108 BPM 和 1/4 拍号均一致。本次检查涵盖可编辑的 MIDI 片段和项目时序。 [DAWproject 格式与模式](https://github.com/bitwig/dawproject#format-specification)

在 Windows x64 上，Fender Studio Pro 8.0.0.110141 打开了完全相同的 DAWproject。保存、关闭、在同一进程中重新打开并另存一份后，两个具名片段均得到保留。两款 DAW 的全部 16 个音符的起止位置、音高、换算为 7 位的力度以及项目时钟均一致。制谱应用独立导出的 MIDI 的起音位置和音高也一致。初次打开时，项目中的两个乐器均未分配。

在 Transit 中，为导入的两轨分配了参考 CLAP 脉冲乐器。Piano 在左声道产生脉冲，Cello 在右声道产生脉冲。原生保存和在新进程中重新打开后得到的 48 kHz 立体声 PCM24 全部 213,333 帧一致。16 个起音位置与制谱 MIDI 一致，播放验证拒绝了延迟一帧的 WAV。这是显式分配测试乐器后的离线渲染。导出的 DAWproject 包含可编辑的音符和时间。

<a id="measure-onsets-with-a-vst3-test-instrument"></a>
#### 用 VST3 测试乐器测量起音位置

Windows 上的可选 VST3 构建会生成 OSTF Test Pulse Left 和 OSTF Test Pulse Right。测试乐曲用左音源处理 Piano、右音源处理 Cello，增益设为一倍并保持立体声平衡居中。每个 Note On 在对应块内偏移处输出一个采样点，振幅为 MIDI 音高除以 128。该测试面向示例中每轨每个起音位置只有一个音符的情况。保存并重新打开后，关闭归一化和抖动，导出立体声 PCM24 WAV。现有的播放检查器将脉冲与制谱 MIDI 对照。

指定 VST3 SDK 的头文件根目录以及已安装 Portable DSP 的 CMake 包目录。

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B BUILD -DPortableDSP_DIR=PORTABLE_DSP_CMAKE -DVST3_SDK_ROOT=VST3_SDK -DPORTABLE_DSP_VST3_TEST_PULSES=ON
cmake --build BUILD --config Release
ctest --test-dir BUILD -C Release --output-on-failure
```

参考宿主验证了 44.1 和 48 kHz 下的块内偏移 0 和 3。Transit 0.7.6 使用 VST3 乐器渲染直接导入的项目时，两声道的起始脉冲都落在第 1 帧，使用 CLAP 时则落在第 0 帧。其余 14 个起音和第 2 帧起的所有采样均一致。重新打开原生项目后差异仍然存在，因此未通过起音精确校验。VST3 输入跟踪显示，两轨的首个 Note On 都由宿主在项目第 0 帧对应音频块内的偏移 1 处送出。接收到的全部起音位置均与实测输出一致。

Fender Studio Pro 使用相同的 VST3 脉冲乐器，在 44.1 kHz 下渲染直接导入的项目。两声道的首个脉冲均位于第 0 帧，全部 16 个音符的音高和起音帧与制谱 MIDI 一致。初次保存和在同一进程中重新打开后的 196,000 帧立体声 Float32 PCM 完全一致。精确换算为 PCM24 后，数值与 44.1 kHz 下经 MIDI 桥接的已有 Transit CLAP 渲染一致。上文的 Transit 直接导入 VST3 路径测量使用的是 48 kHz。

对于此测试素材，播放检查器支持立体声 IEEE Float32 或 PCM24 WAVE。它按帧比较脉冲位置，并以精确的 PCM24 值比较振幅。它拒绝需要舍入或削波的 Float32 采样值，要求 WAV 采样率与指定值一致，并单独记录原始 WAV 的标识。比较宿主调度时，两次采集应使用相同的原生会话采样率和导出采样率。Studio Pro 测试副本的会话设置只提供 44.1 kHz，所以两条直接导入的 VST3 路径仍缺少同一原生采样率下的观测。

```sh
python examples/sdk/musicxml-playback/check_notation_daw_playback.py SCORE.ostfp CAPTURE --sample-rate 44100 --peer-capture PEER
```

在诊断构建中用下列 CMake 选项启用输入跟踪，通过环境变量为宿主进程指定已有且可写的采集目录。测试乐器在处理期间缓存事件，在停用时分别写出左、右声道的 JSON。每次运行宿主时使用不同的采集目录。

```text
PORTABLE_DSP_VST3_NOTE_TRACE=ON
OSTF_VST3_NOTE_TRACE_DIR=CAPTURE_DIR
```

<a id="replay-saved-observations"></a>
#### 复核保存的观察记录

请使用以下目录结构。在根目录保留原始 OSTFP、导出的 DAWproject 和导出命令生成的 JSON。原生项目用于比较哈希。宿主或采集工具将对音乐数据的观察写入 JSON。

```text
CAPTURE/
  source.ostfp
  handoff.dawproject
  review.json
  primary/
    before.project
    after.project
    observation.json
  peer/
    before.project
    after.project
    observation.json
```

```json
{
  "implementation": "Host Name and version, OS and architecture",
  "dawprojectSha256": "<imported file SHA-256>",
  "ppq": 960,
  "phases": {
    "before": {
      "nativeSha256": "<before.project SHA-256>",
      "tempoBpm": 108,
      "meter": [1, 4],
      "noteGates": { "Piano": [[0, 960, 60, 80]], "Cello": [[0, 960, 48, 80]] }
    }
  }
}
```

此片段展示初次保存时每轨的一个音符。请填写两个阶段的全部音符，before 对应初次保存，after 对应重新打开后另存。每行依次包含起音 Tick、结束 Tick、MIDI 音高和 7 位力度。使用采集所用的 PPQ 和与导出一致的轨道名称。重新生成相同字节时使用与原始导出相同的 SDK 版本。

```sh
python examples/sdk/check-dawproject-reopen.py CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --dawproject-reopen-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

复核将核对已审阅的导出字节、原生文件哈希，并将归一化观察结果与 SDK 预览和制谱 MIDI 的起音位置比对。测试拒绝时，可在第二款 DAW 的观察副本中修改一个音符的结束 Tick。无需启动 DAW 即可复核观察记录和文件身份。采集新记录时需要相应宿主或采集工具。

<a id="notation-daw-playback"></a>

<a id="check-daw-playback-after-reopening-a-project"></a>
### 重新打开项目后核对 DAW 播放

将准备好的 Core 乐谱打包，然后根据已捕获的 MusicXML 和 [小节映射](../../../../../../examples/sdk/musicxml-playback/repeat-measure-map.json)准备有限反复。在 DAW 中以 108 BPM 将解析后的 Visit 音符导入两个命名的 MIDI 轨道。保存项目并用新进程重新打开。在重新打开前后，以 480 PPQ 的 tick 为单位导出音符启停数据，CSV 字段为 `track,pitch,start,end`.

使用测试乐器，每次起音输出一个振幅为 `pitch / 128` 的采样。钢琴使用左声道，大提琴使用右声道。将八拍导出为 48 kHz 立体声 PCM24，并用以下文件名放在同一个目录中 `before.csv`, `after.csv`, `before.wav` 和 `after.wav`.

```sh
python examples/sdk/musicxml-playback/check_notation_daw_playback.py two-part-repeat.ostfp capture
```

验证工具检查保存的音符启停，将渲染中的 16 个起音与制谱应用的 MIDI 对照，并分别记录 WAV 与 PCM 的哈希。Windows x64 上的参考试验中，重新打开前后的 213,333 帧 PCM 完全一致。在单独的 DAW 项目中修改大提琴最后一个音符后，音符检查与音频检查均拒绝该捕获。

`--peer-capture` 接受第二个 DAW 的捕获目录。验证工具分别检查两个项目重新打开后的结果，并比较两个 DAW 的 PCM。Windows x64 上的 REAPER 7.86 和 Transit 0.7.6 在重开各自项目的前后，16 个音符的起止位置以及全部 213,333 个立体声采样帧均一致。两个 DAW 使用同一个 OSTFP 到 MIDI 的桥接流程，并各自使用测试脉冲乐器。汇总报告分别保留每个 WAV 的哈希。

对于 44.1 kHz 的捕获，请使用 `--sample-rate 44100`。两个 DAW 在保存和重新打开后都保留了同样的 16 个音符，196,000 个立体声 PCM 帧完全一致。验证工具会拒绝采样率错误的捕获，并在所选采样率内比较 PCM。

要保留两个采样率的证据，请将 `two-part-repeat.ostfp` 放在捕获集的根目录。将第一个和第二个 DAW 的捕获分别存放在 `44100/primary`, `44100/peer`, `48000/primary` 和 `48000/peer`。每个捕获目录都包含两个 CSV、两个 WAV 以及原生项目文件，项目文件名为 `before.project` 和 `after.project`。采用验证矩阵可保留这套捕获，并在无需启动 DAW 的情况下重新检查。

```sh
python examples/sdk/musicxml-playback/check_notation_daw_playback.py --suite CAPTURE_SET
python examples/sdk/check-sdk-adoption.py OUTPUT --notation-repeat-evidence CAPTURE_SET --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-sdk-adoption.py OUTPUT --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

<a id="repeat-order-reader"></a>

<a id="inspect-the-playback-order-of-written-measures"></a>
## 查看书写小节的播放顺序

在 MusicXML 4.0 乐谱上运行反复读取器。该示例包含引入小节、一个共用小节、两个分别跨两小节的结尾，以及最后一个收束小节。

```sh
python examples/sdk/musicxml-playback/read_repeat_order.py examples/sdk/musicxml-playback/repeat-order.musicxml
```

结果保留书写编号，播放顺序为 0、1、2、3、1、4、5、6，只有共用小节会重播。读取器支持线性乐谱、一组显式前进和后退反复，以及连续的第一和第二结尾。无结尾的反复默认播放两轮，也可读取后退反复上 1 至 16 轮的次数。输出最多包含 4096 次小节访问。所有声部的小节编号及导航指令必须一致。

读取器会拒绝嵌套或隐式反复、跳转、声部之间不一致，以及超出支持模式的结尾。它使用结尾编号确定各轮的播放。已发布的 two-endings.musicxml 在第一结尾的后退反复标记上带有 times 属性。示例验证先在内存副本中删除该属性，再取得播放顺序并用现有 Core Visit 播放 API 进行核对。 [MusicXML 反复记号](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/repeat/) · [MusicXML 反复结尾](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/ending/)

<a id="repeat-order-core-visits"></a>

<a id="derive-core-visit-source-ranges"></a>
### 计算 Core Visit 的源 tick 范围

```sh
python examples/sdk/musicxml-playback/read_repeat_order.py examples/sdk/musicxml-playback/repeat-order.musicxml --ppq 480
```

当 PPQ 为 480 时，第二次访问小节 1 仍指向从 tick 480 开始、长度为 480 tick 的源范围。在此示例中，其播放起点为 tick 1920。结果新增每个小节的源范围、两种总时长和候选 Core orderedFinite Performance Plan。请将候选用于采用同一源时间轴的 Core 乐曲文件。

读取器使用 MusicXML 的 divisions 和 duration 进行精确计算。音符、休止符和 forward 推进光标。backup 将光标移回，最远位置决定小节长度。和弦中的附加音和装饰音不会增加书写时长。divisions 可以在小节间变化。各声部的小节范围必须一致，且在所选 PPQ 下能用整数 tick 精确表达。独立小节线、小节内 divisions 变化以及未对齐 tick 网格的时长会得到诊断。 [MusicXML duration](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/duration/) · [MusicXML divisions](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/divisions/)

<a id="repeat-order-core-stage"></a>

<a id="preview-and-stage-a-repeat-in-an-existing-core-score"></a>
### 预览并生成现有 Core 乐曲的反复候选

按 MusicXML 的书写顺序，把各小节映射到稳定的 Notation 小节 ID 和 Core 时间线段落 ID。预览会比较三处时长，并按 Core 的 tick 时钟核对各段起点。本例的目标范围在 480 tick 的前奏之后开始。每个 Visit 引用 Core 中的绝对源范围。

```sh
python examples/sdk/musicxml-playback/stage_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml examples/sdk/musicxml-playback/repeat-target.ostf examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml > repeat-preview.json
python examples/sdk/musicxml-playback/stage_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml examples/sdk/musicxml-playback/repeat-target.ostf examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml --accept-preview repeat-preview.json > repeat-candidate.ostf
```

生成候选前请查看小节范围、Visit 及操作类型。工具会验证三个输入的摘要并重新计算预览，追加获准的 Performance Plan 或复用相同计划。它重新打开候选并确认 SDK 能读取 Visit 路径。候选写入标准输出。请指定其他输出路径来保留原始文件。 [小节映射](../../../../../../examples/sdk/musicxml-playback/repeat-measure-map.json) · [目标 Core 乐曲文件](../../../../../../examples/sdk/musicxml-playback/repeat-target.ostf)

这些命令调用已安装的独立 Core Python Conversion API。应用可以直接使用预览和 ConversionResult，无需运行参考命令。 [Python API 契约](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

TypeScript 和 JavaScript 的 Conversion 入口也能预览并暂存独立 Core 的反复。在示例目录中将三个文件读为字节，并在暂存时传入已审阅的预览。候选保留在内存，由调用方保存。 [TypeScript 反复导入参考](../../../sdk/reference/typescript/migrate.md#previewmusicxmlrepeat)

```javascript
import { readFile } from "node:fs/promises";
import { previewMusicXmlRepeat, stageMusicXmlRepeat } from "ostf-sdk-development/conversion";

const [xml, score, mapping] = await Promise.all(
  ["repeat-order.musicxml", "repeat-target.ostf", "repeat-measure-map.json"].map(path => readFile(path)),
);
const planId = "from-musicxml";
const accepted = await previewMusicXmlRepeat(xml, score, mapping, { planId });
const result = await stageMusicXmlRepeat(xml, score, mapping, { planId, accepted });
console.log(result.status, accepted.performanceDurationTicks);
```

带翼反复记号或第一反复房的自定义文字会生成诊断，指出声部、小节及小节线位置。暂存的 Performance Plan 保留播放顺序。存在此类诊断时，Core 和 OSTFP 的暂存 API 默认拒绝转换。检查诊断并传入 `allow_omissions=True` 即可获得部分候选，损失报告将包含相同的诊断。 [MusicXML 反复记号](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/repeat/) · [MusicXML 反复结尾](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/ending/)

<a id="repeat-order-ostfp-stage"></a>

<a id="stage-a-repeat-in-an-ostfp-project"></a>
### 为 OSTFP 项目生成反复候选

[火灾合同](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

将同一小节映射用于 OSTFP 内的 Core 乐曲文件。包预览列出变更成员和归档摘要。若项目含纯路由 Production，候选会更新 Manifest 和 Production 的 Score 摘要并原样保留绑定音频。其他附属文档及时间相关的 Production 需要单独审查。

对于静态路由，TypeScript 和 JavaScript 的 Conversion API 返回与 Python 相同的预览及候选 ZIP。以字节形式读取三项输入，核对受影响的成员后再保存候选文件。

```js
import { readFile } from "node:fs/promises";
import { previewMusicXmlOstfpRepeat, stageMusicXmlOstfpRepeat } from "ostf-sdk-development/conversion";

const xml = await readFile("repeat-order.musicxml");
const project = await readFile("your-project.ostfp");
const map = await readFile("repeat-measure-map.json");
const planId = "from-musicxml";
const accepted = await previewMusicXmlOstfpRepeat(xml, project, map, { planId });
console.log(accepted.changedMembers, accepted.plan.visits);
// In an app, confirm the preview before staging.
const result = await stageMusicXmlOstfpRepeat(xml, project, map, { planId, accepted });
```

```sh
python examples/sdk/musicxml-playback/stage_ostfp_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml your-project.ostfp examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml > repeat-package-preview.json
python examples/sdk/musicxml-playback/stage_ostfp_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml your-project.ostfp examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml --accept-preview repeat-package-preview.json > repeat-candidate.ostfp
```

预览后若 XML 或小节映射发生变化，暂存会指出具体变化的输入，并拒绝生成候选结果。发行检查使用 Python wheel 生成 Core 和 OSTFP 候选结果。已安装的 JavaScript SDK 会重新打开两者，核对反复处的音符顺序、未变的 WAV 字节和更新后的包摘要。

生成候选文件时，会在打开项目之前核对原始归档的摘要。如果归档已更改，或预览包含无法用 JSON 表示的值，则返回诊断信息，不生成候选文件。如果已存在获批的播放顺序方案，则返回原始归档的字节。

对于包含原速 PCM WAVE 录音的项目，请在两个命令中都加上 `reviewRecordings: true` 用于两次 JavaScript 调用，或将 `--review-recordings` 用于两条 Python 命令。预览包括源帧区间、理想帧位置，以及 Visit 是否到达区间末尾。暂存时会重新计算录音审阅，并要求与已确认的预览完全一致。此审阅范围不包括 Fit 播放、淡入淡出、音高策略、Comp 和自动化。

在录音示例中，两次 Visit 使用相同的源片段与 WAV 帧。演奏时间线的位置表明每遍何时播放。

| Visit | 源 tick | 演奏 tick | WAV 理想帧位置 |
| --- | --- | --- | --- |
| 第一遍 | 960–1440 | 480–960 | 4000–8000 |
| 反复播放 | 960–1440 | 1920–2400 | 4000–8000 |

<a id="initial-tempo-reader"></a>

<a id="inspect-the-initial-tempo-before-importing"></a>
## 导入前检查初始速度

Python 参考读取器提取源 tick 0 的速度，并说明结果来自哪条 MusicXML 指示。请使用 Python 3.11 或更高版本，并安装 OSTF Python SDK。

```sh
python examples/sdk/musicxml-playback/read_initial_tempo.py examples/sdk/musicxml-playback/two-endings.musicxml
python examples/sdk/musicxml-playback/test_initial_tempo.py
```

JSON 结果标识声部、小节编号及小节内从 1 开始的子元素位置。`printedMark` 保留拍单位、附点和十进制原文；若有显式播放速度，`soundQuarterBpm` 保留该值。`quarterBpmFromPrintedMark` 与 `selectedQuarterBpm` 使用精确有理数字符串，如 `"135"` 或 `"865/8"`。`selectedFrom` 记录选择来自 `sound` 还是节拍器换算。调用方可保留原始 XML，之后映射至 Notation 与 Core。

此示例接受未经压缩、不使用命名空间的 MusicXML 4.0 `score-partwise` 文档。文档须采用 UTF-8 编码，大小上限为 1 MiB。仅支持第一个声部首小节中的一条速度指示，且须位于首个 note、backup 或 forward 元素之前。该指示可包含一个 `sound tempo`、一个可见的 `metronome` 标记，也可同时包含两者。节拍单位可以是全音符、二分音符、四分音符、八分音符或十六分音符，最多带三个附点。速度值为最多 32 个字符的正十进制数。“Allegro”等文字保留在原 XML 中。此次提取范围不含排版、乐谱其余部分及完整的 MusicXML 架构验证。

当前开发版 SDK 接受可选的 MusicXML 4.0 Partwise `PUBLIC` 声明。它位于根元素前，紧跟可选的 XML 声明及其后的空白字符。速度与反复预览计算整个原始 XML 的哈希。解析器跳过已识别的声明，无需查找 DTD。其他声明、内部子集和自定义实体定义会返回 `unsupported-document`。SDK 1.0.0 的这些操作接受不带此声明的文件。 [MusicXML 4.0 示例](https://www.w3.org/2021/06/musicxml40/tutorial/hello-world/)

| 诊断 | 触发条件 |
| --- | --- |
| `input-limit`, `input-read` | 输入超出参考上限，或命令无法读取文件。 |
| `unsupported-document`, `invalid-xml` | 编码、根元素、版本或声明不在范围内，或 XML 解析失败。 |
| `tempo-absent` | 没有节拍器标记或显式播放速度。 |
| `tempo-outside-scope` | 速度在其他位置声明，或指示指定了偏移、声部、谱表或遍次。小节下独立 `sound` 也超出范围。 |
| `tempo-multiple` | 起始指示有冲突，或初始指示中有多个同类声明。 |
| `invalid-location` | 速度来源缺少声部 ID 或小节编号。 |
| `unsupported-metronome`, `unsupported-sound-tempo` | 读取器无法应用速度，例如节拍器范围、节拍调制或请求暂停的 `sound tempo="0"`。 |

失败时以状态码 2 退出，将 JSON 诊断写入标准错误。读取器为一条速度提供参考数据，后续适配器负责写入项目。[MusicXML direction](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/direction/) · [Metronome](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/metronome/) · [Sound](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/sound/)

<a id="tempo-placement"></a>

<a id="see-where-the-two-values-live-in-core"></a>
## 两个速度值在 Core 中的位置

[速度放置示例](../../../../../../examples/sdk/musicxml-playback/tempo-placement.ostf)是显式指定 108.125 BPM 的 Core 样例。验证器将其与读取器报告对照，并使用 Python SDK 打开。

| 用途 | 在乐曲数据中的位置 | 值 |
| --- | --- | --- |
| 源时间起点的播放速度 | `timeline.tempoChanges[0]` | `at: 0`、`bpm: 108.125`（精确为 865/8） |
| 谱面拍单位与速度 | `notation.marks[0].tempo` | 附点四分音符，每分钟 90 |
| 谱面位置 | `notation.marks[0].anchor` | `opening-measure` 开头，四分音符偏移 0/1 |

```sh
python examples/sdk/musicxml-playback/check_tempo_placement.py
```

参考报告记录 MusicXML 位置及选择 108.125 BPM 的理由。Core 示例显示两个目标字段。

<a id="tempo-import-preview"></a>

<a id="preview-an-import-into-an-existing-score"></a>
## 预览导入到已有乐曲数据

预览会列出 `direction-element-not-imported` 诊断，涵盖 `direction-type` 中与所选起始速度处于同一指示的其他元素，例如 `words` 或 `dynamics`。每条诊断都标明声部、小节及从 1 开始的 XML 子元素位置。这些元素保留在原始 MusicXML 中。准备候选结果时要求源文件的 SHA-256 一致，应用可据此将诊断对应到确切的输入文件。诊断范围为选定的指示。

预览会报告 `sound-content-not-imported` ，条件是所选指示中的 `sound` 元素还带有播放力度或延音踏板等指示。诊断位置指向 `sound` 元素本身，并标记为 `typeChild: 0`。严格暂存时拒绝生成候选结果。允许省略时，则返回部分转换的速度候选结果与相同诊断。

预览会报告 `metronome-content-not-imported` ，指出所选标记中省略的括号或字体等细节，例如 `per-minute`上的字体设置。严格暂存会拒绝转换。允许省略后，返回数值速度和基本标记，状态为部分转换。显式指定默认值 `parentheses="no"` 和 `print-object="yes"` 本身会保留基本标记，不会产生损失。 [MusicXML metronome 属性](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/metronome/) · [MusicXML per-minute 属性](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/per-minute/)

使用源 MusicXML 和目标 Core 6.0.0 运行 Python 预览。源包含谱面速度时，传入映射到 Notation 的开头小节 ID。插入新标记时提供未使用的 Notation ID。

```sh
python examples/sdk/musicxml-playback/plan_initial_tempo.py examples/sdk/musicxml-playback/two-endings.musicxml examples/sdk/musicxml-playback/tempo-placement.ostf --measure-id opening-measure --mark-id imported-tempo
python examples/sdk/musicxml-playback/test_tempo_plan.py
```

第一个命令演示冲突：源要求 135 BPM，目标 tick 0 已有 108.125 BPM。命令以状态码 2 退出，向标准错误写入 JSON `playback-conflict`。测试也覆盖速度相符时成功复用和插入。

```mermaid
flowchart LR
    X["MusicXML: playback value and printed mark"] --> P["Preview reads the two values"]
    C["Existing Core: tick 0 and mapped measure ID"] --> P
    P --> N["Missing → propose insertion"]
    P --> S["Equivalent → reuse"]
    P --> F["Different or ambiguous → diagnose"]
```

| 目标 | 提议的处理 |
| --- | --- |
| tick 0 的 Core | 复用一条完全相等的 BPM，缺失时插入。不同 BPM 或多个 tick 0 事件会触发诊断。后续速度不在编辑范围。 |
| 映射开头小节中的 Notation | 复用一条同小节偏移锚点、可见且无范围限制的等效节拍器标记。不同、带范围或锚定于事件的开头标记会触发诊断。没有速度标记时，用所提供的未用 ID 插入。 |
| 仅含播放速度的 MusicXML | 规划 Core 速度，跳过 Notation。 |

调用方提供小节绑定。预览核对 ID 及其为该声部首小节。不从声部名、小节标签或数组顺序推断标识。保留源出处，记录两个输入的 SHA-256 并输出提议数值的精确十进制字符串。JSON 说明计划。打开乐曲数据和模拟插入是独立验证步骤。命令不会写入任一输入或替换 Core。

<a id="tempo-import-staging"></a>

<a id="generate-and-reopen-a-core-candidate"></a>
## 生成并重新打开 Core 候选

在仓库检出中准备好 Python SDK 后运行暂存示例。传入成功预览的 `sourceSha256` 和 `baseSha256`，以及相同的小节和标记 ID。命令向标准输出写出候选的 UTF-8 字节。

```sh
python examples/sdk/musicxml-playback/stage_initial_tempo.py SOURCE.musicxml BASE.ostf \
  --source-sha256 SOURCE_SHA256 --base-sha256 BASE_SHA256 \
  --measure-id MEASURE_ID --mark-id NEW_MARK_ID
python examples/sdk/musicxml-playback/test_tempo_stage.py
```

暂存核对两个原始字节序列、重新检测冲突，只插入缺少的项目。BPM 和谱面速度写为精确 JSON 十进制标记，已有速度事件、记谱内容及无关 JSON 字节均保留。两值均可复用时返回原始 Core 字节。

命令先使用 Python SDK 重新打开候选再输出。源或基准已变更时返回 `source-changed` 或 `base-changed`，以状态码 2 退出，标准输出为空。候选为独立 Core 乐曲数据。

Python 参考函数 `stage_initial_tempo_result` 将候选结果与 `ConversionResult` 报告配对。严格模式会拒绝有省略项的候选结果。传入 `allow_omissions=True` 可获得带有相同损失位置的部分转换候选结果。完整状态仅覆盖起始速度操作。报告记录源 XML、基础 Core 以及输出 Core 的 SHA-256 和字节长度。输入变化或速度冲突仍会报错。该示例调用已安装 Python 包的内部实现。

SDK 分发检查使用已安装的 Python 包生成五种起始速度结果。JavaScript 读取相同的 XML 原始字节，并通过 Conversion API 处理相同的输入。检查比较预览、遗漏位置、结果报告和候选文件的精确字节。其中一个用例使用具有 108.125 BPM 的有效 Core 乐曲，复用播放速度并添加附点四分音符每分钟 90 拍的速度标记。提供架构包时，检查验证该输入和全部生成的 Core 候选文件。检查还覆盖转换为浮点数会损失精度的十进制数。另用一个 NodeNext 项目验证已安装的 Conversion 声明。 [起始速度 API](../../../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

TypeScript 读取器使用 saxes 6.0.0 和其依赖 xmlchars 2.2.0。锁文件记录两个版本，npm SDK 内含许可声明。离线分发检查会打包由锁文件安装的依赖。 [依赖许可声明](../../../../../../sdk/typescript/THIRD-PARTY-NOTICES)

```sh
python examples/sdk/musicxml-playback/emit_tempo_conversion_cases.py > outcomes.json
node examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs sdk/typescript/dist/index.js outcomes.json
```

<a id="tempo-import-save"></a>

<a id="follow-a-competing-save-then-undo-and-redo"></a>
## 观察保存竞争以及撤销与重做

Python 参考宿主使用两个临时 SQLite 连接，将初始播放速度和谱面标记暂存为一次编辑。在第一连接预读和条件更新之间，第二连接保存标题修改。

```sh
python examples/sdk/musicxml-playback/check_tempo_save.py
```

```mermaid
sequenceDiagram
    participant A as Tempo editor
    participant S as SQLite checkpoint
    participant B as Second editor
    A->>A: Stage the tempo and mark against the current Core
    A->>S: Read saved revision 1
    B->>S: Save the title at revision 2
    A->>S: Check revision 1 and attempt Save
    S-->>A: Reject the outdated Save
    A->>S: Reload revision 2 and stage a fresh candidate
    A->>S: Save tempo and mark together at revision 3
    A->>S: Undo and save exact title-only bytes at revision 4
    A->>S: Redo and save exact imported bytes at revision 5
```

验证器确认落败的保存不会生成回执，重新加载后即使使用新项目修订，旧提案仍被拒绝。撤销精确恢复第二编辑方保存的字节。即使这些字节再次与导入基准相同，带旧项目修订的提案仍过期。重做恢复导入后的字节，包含第二编辑方的标题和后续速度变更。新的 SQLite 连接重新打开最终检查点。此例使用独立 Core 和临时数据库。

构建 TypeScript SDK 后，用提供 `node:sqlite` 的 Node.js 在 JavaScript 参考宿主执行同一序列。Python 提供暂存候选字节；JavaScript 宿主独立执行标题编辑、保存竞争、重新加载、撤销和重做。运行器比较两者记录，并用 Python 重新打开 JavaScript 数据库校验保存回执。

```sh
python examples/sdk/musicxml-playback/check_tempo_save.py --compare-javascript
```

<a id="tempo-import-ostfp"></a>

<a id="stage-the-import-inside-an-ostfp"></a>
## 暂存导入到 OSTFP

Python 参考命令接受内嵌 Core 6.0 的 OSTFP 2.0。用 `--preview` 获取整个 ZIP、内嵌 Core 和 MusicXML 的 SHA-256，以及会变化的成员路径。传入三项摘要与相同的小节和标记 ID，即可输出新的 OSTFP 候选。

```sh
python examples/sdk/musicxml-playback/stage_ostfp_initial_tempo.py SOURCE.musicxml BASE.ostfp --preview \
  --measure-id MEASURE_ID --mark-id NEW_MARK_ID
python examples/sdk/musicxml-playback/stage_ostfp_initial_tempo.py SOURCE.musicxml BASE.ostfp \
  --package-sha256 PACKAGE_SHA256 --base-sha256 CORE_SHA256 --source-sha256 MUSICXML_SHA256 \
  --measure-id MEASURE_ID --mark-id NEW_MARK_ID
python examples/sdk/musicxml-playback/test_ostfp_tempo_stage.py
```

```mermaid
flowchart LR
    C["Core: initial tempo and Notation mark"] --> H["New Score SHA-256"]
    H --> M["Manifest score.sha256"]
    H --> P["Routing-only Production score.sha256"]
    P --> D["Manifest documents[].sha256"]
    A["Local WAV and its resource binding"] --> K["Same member bytes and binding"]
```

| 包内容 | 处理结果 |
| --- | --- |
| Core、本地素材，以及可选的一个仅含静态路由的 Production Session | 暂存 Core 更改，更新受支持的哈希绑定，保留本地素材和资源绑定，再重新打开新 ZIP。 |
| 所有现有值均可复用 | 返回原始 ZIP 字节。 |
| 音频编排、自动化、Production 使用的插件状态、其他配套文档、带版本的 Core 标识、Manifest 历史、未声明成员或外部素材 | 若请求变更，则停止并报告需要复核的依赖。 |

输出 ZIP 使用不压缩的成员。即使 ZIP 打包方式变更，未变成员的内容仍逐字节保留。命令通过标准输出写候选，并保留输入。

<a id="tempo-import-ostfp-save"></a>

<a id="save-the-ostfp-candidate-and-restore-it-with-undo"></a>
## 保存 OSTFP 候选并通过撤销恢复

运行 Python 参考宿主，在临时 SQLite 数据库中使用两个独立连接。

```sh
python examples/sdk/musicxml-playback/check_ostfp_tempo_save.py
```

```mermaid
flowchart LR
    A["Stage tempo against the original ZIP"] --> B["Peer saves a new Manifest title"]
    B --> C["Reject the old ZIP candidate"]
    C --> D["Reload and stage against the peer's ZIP"]
    D --> E["Save tempo and mark together"]
    E --> F["Undo restores the peer's exact ZIP"]
    F --> G["Redo restores the imported ZIP"]
```

竞争编辑改变 Manifest 而保留内嵌 Core 字节。旧提案仍因绑定旧 ZIP 标识而被拒绝。导入、撤销、重做后，验证器打开已保存包，解析同一 WAV 字节与同一路长笛到主输出的路由，并将 Core、Production 哈希与 Manifest 对照，检查 Production 的乐曲引用。此测试使用临时存储与静态路由。DAW 集成和涉及时间依赖配套文档的包需另行验证。

构建 TypeScript SDK 后，使用提供 `node:sqlite` 的 Node.js 运行两个宿主。

```sh
python examples/sdk/musicxml-playback/check_ostfp_tempo_save.py --compare-javascript
```

JavaScript 宿主独立编辑 Manifest 标题，并在单独数据库保存 Python 暂存的候选。运行器比较修订、ZIP、Core、Production、WAV 摘要和输出路由。Python 也读取 JavaScript 数据库，检查四条成功保存回执及被拒保存没有回执。

<a id="native-region-tempo"></a>

<a id="compare-tempo-changes-with-a-native-audio-region"></a>
## 比较原生音频区域中的速度变更

OSTFP 示例都将同一个 8,000 Hz WAV 区域放在源 tick `[480, 1440)`，每四分音符 480 tick。选取源帧 `[2000, 10400)`，以 WAV 原生采样率播放。速度决定编排时钟上的区域起止，源窗口决定 WAV 的可用范围。

```mermaid
flowchart LR
    T["Saved region: ticks 480–1440"] --> S["120 BPM: 0.500–1.500 s"]
    T --> R["108.125 BPM: 0.555–1.665 s"]
    W["Same WAV: frames 2000–10399"] --> S
    W --> R
    R --> E["Source window runs out before the region ends"]
```

| 保存速度 | 编排起点 | 编排终点 | 区域结束时理想源帧 | 源窗口 |
| --- | ---: | ---: | ---: | --- |
| 120 BPM | 1/2 秒 | 3/2 秒 | 10,000 | 播放结束时仍有可用帧。 |
| 108.125 BPM | 96/173 秒 | 288/173 秒 | 1,882,000/173 | 所选窗口在帧 10,400 结束。按原生播放规则，剩余 207/3460 秒为静音。 |
| 120.1 BPM | 600/1201 秒 | 1800/1201 秒 | 12,002,000/1201 | 播放结束时仍有可用帧。 |

```sh
python examples/sdk/musicxml-playback/check_native_region_tempo.py
python examples/sdk/musicxml-playback/check_native_region_tempo.py --compare-javascript
```

检查通过 SDK 读取理想帧坐标，并用精确运算另算编排秒数。原生 Visit 相位和 Comp 裁切检查使用原 Core JSON 的十进制速度。另一个 9,608 Hz、120.1 BPM 示例每 tick 恰好推进十帧，因此 tick 720 至 840 的裁切对应 `[4400, 5600)`。JavaScript 对比使用已构建的 TypeScript SDK。检查还验证含已写入 Audio Region 的 OSTFP 在预览和暂存时均需复核。使用临时素材，描述预期原生播放，不渲染音频。

<a id="native-region-tempo-review"></a>

<a id="review-timing-before-changing-a-project-with-a-recording"></a>
## 修改带录音的项目之前复核时序

只读复核比较已保存的初始速度和从 MusicXML 选出的速度，假定区域保持原有 tick 和源帧窗口，并保留时间轴上的后续速度变更，包括区域内部的变更。

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py SOURCE.musicxml BASE.ostfp
python examples/sdk/musicxml-playback/test_native_region_tempo_review.py
```

报告通过 SHA-256 标识原始 OSTFP、内嵌 Core、MusicXML 和 WAV，提供原 BPM、提议 BPM、区域 tick 和声明的源窗口。开始和结束秒数、最后到达的源帧边界、源音频覆盖时长及静音尾段均给出变更前后的精确有理数。这些值描述混音前的理想时序。

| 复核项目 | 120 → 108.125 BPM 示例 |
| --- | --- |
| 编排位置 | 首个样本从 1/2 秒移到 96/173 秒。 |
| 可用源窗口 | 声明范围保持 `[2000, 10400)`。变更前到区域结束时抵达帧 10,000；变更后在帧 10,400 耗尽，留下 207/3460 秒静音尾段。 |

复核适用于一个未静音的原生区域、一个本地绑定的 PCM WAVE 素材、静态路由及 tick 0 的有效已保存速度。淡变、音高策略、自动化、Takes/Comps、其他配套文档和未解析的源声明需单独复核。工具核对 WAVE 采样率、声道和可用帧。若采用该时序，须明确决定保留 tick 与帧锚点并接受计算得到的位置和静音尾段。报告不会暂存项目或替换输入。

<a id="native-region-tempo-acceptance"></a>

<a id="record-acceptance-of-the-reviewed-timing"></a>
## 记录对已复核时序的接受

复核位置及静音尾段后，传入显示的 `reviewSha256` 记录决定。执行后续操作前，用同一组源文件验证此记录。

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py SOURCE.musicxml BASE.ostfp \
  --accept-review-sha256 REVIEW_SHA256 > acceptance.json
python examples/sdk/musicxml-playback/review_native_region_tempo.py SOURCE.musicxml BASE.ostfp \
  --verify-acceptance acceptance.json
```

记录固定完整复核和 OSTFP、内嵌 Core、MusicXML、WAV 字节。验证用当前文件重新计算报告。即使提议 BPM 不变，只修改 Manifest 或重新序列化 MusicXML 也需要新复核。记录将决定绑定到已复核内容，应用负责用户身份和授权。参考工具验证接受，不写 OSTFP 或发布候选。

<a id="native-region-tempo-candidate"></a>

<a id="stage-the-accepted-recording-tempo"></a>
## 暂存已接受的录音速度

将原始文件和接受记录传给独立的暂存命令，它向标准输出写出 OSTFP 候选字节。

```sh
python examples/sdk/musicxml-playback/stage_reviewed_native_region_tempo.py SOURCE.musicxml BASE.ostfp acceptance.json
python examples/sdk/musicxml-playback/test_reviewed_native_region_tempo_stage.py
```

```mermaid
flowchart LR
    R["Current files and accepted timing"] --> V["Verify the review and input digests"]
    V --> T["Replace playback BPM at tick 0"]
    T --> P["Update the Score and Production hashes"]
    P --> C["Reopen the OSTFP and recheck timing"]
    W["Same WAV, region ticks and source frames"] --> C
```

候选修改 Core tick 0 的播放 BPM，并更新受影响的 Manifest 和 Production 哈希。后续速度、书面速度标记、录音的 tick 与帧锚点、资源绑定和 WAV 字节均保留。重新打开候选后，参考命令核对新保存速度下的时序是否符合已接受的比较。BPM 相同则返回原 ZIP。过期或无效接受只产生诊断。覆盖项目保存和接入实际 DAW 是独立步骤。

<a id="native-region-tempo-save"></a>

<a id="save-accepted-recording-timing-and-undo-it"></a>
## 保存已接受的录音时序并撤销

Python 参考宿主使用临时 SQLite 数据库的两个连接演练竞争保存。

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py
```

第一连接持有候选时，第二连接保存 Manifest 标题变更。条件写入失败，旧接受也无法用于新 ZIP。示例明确接受新复核再生成候选。撤销精确恢复带另一编辑方标题及旧录音时序的 ZIP，重做精确恢复已导入 ZIP 与已接受时序。检查重开每个已保存 OSTFP，对比 WAV、区域锚点、时序及谱面速度标记。保留原始输入。

构建 TypeScript SDK 后，用含 `node:sqlite` 的 Node.js 比较参考宿主。

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --compare-javascript
```

```mermaid
flowchart LR
    A["Two accepted reviews and Python-staged ZIPs"] --> P["Python host and SQLite"]
    A --> J["JavaScript host and separate SQLite"]
    P --> R["ZIP identity, Save receipts, Undo and Redo"]
    J --> R
    J --> T["Native Visit frame phase and silent tail"]
    T --> C["Compare with accepted timing"]
```

JavaScript 检查每条接受记录均标识精确的输入 ZIP、Core、MusicXML 和 WAV，并从 SDK 的原生 Visit 相位重算录音时序。两宿主独立运行竞争保存，比较已保存 ZIP 的哈希和时序。各语言重新打开另一方数据库，检查成功保存回执以及被拒保存没有回执。

对录音内部存在后续速度变更的情况运行同一检查。

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --inside-region --compare-javascript
```

```mermaid
flowchart LR
    A["Tick 480 · recording starts"] -->|"108.125 BPM · 96/173 s"| B["Tick 960 · later tempo change"]
    B -->|"144 BPM · 5/12 s"| C["Tick 1440 · recording ends"]
```

保存后区域从 `96/173` 秒开始，到 `3169/2076` 秒结束。两种时长均在 WAV 源窗口内，无静音尾段。撤销恢复歌曲开头的 120 BPM，使录音结束回到 `17/12` 秒。保存、撤销和重做保留 144 BPM 事件、源锚点和 WAV 字节。测试测量已保存项目及 SDK 帧位置。尚未验证 DAW 音频输出。

录音区域从 tick 480 到 1440。保存后到 tick 960 以 108.125 BPM 计算，其后用 144 BPM。录音结束在保存后为 `3169/2076` 秒，撤销后为 `17/12` 秒。两参考宿主在保留后续速度、源帧范围和 WAV 内容的同时核对保存及恢复。

<a id="multiple-recordings"></a>

<a id="preview-the-effect-on-several-recordings"></a>
## 预览对多段录音的影响

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py tempo.musicxml song.ostfp --all-recordings
```

`recordings` 数组遵循 Production Session 的区域顺序。每项标识音频通道、tick 和源帧窗口、WAV 摘要及变更前后的时序。示例使用本地绑定的 PCM WAV，原生区域未静音且没有淡变或音高策略。

```mermaid
flowchart LR
    A["Initial BPM changes at tick 0"] --> B["Recording · ticks 480–1440"]
    A --> C["Overdub · ticks 1440–1920"]
    B --> D["Crosses the 144 BPM boundary at tick 960"]
    C --> E["Both ends move on the time axis"]
    E --> F["Still 5/12 s · same source end frame"]
```

可在不编辑项目的情况下比较多段录音。复核显示各区域的通道、秒位置、WAV 和源帧窗口。图中的第二段原本就位于 144 BPM 区间，因此改变初始速度不会改变读取的帧范围。

构建 TypeScript SDK 后，运行与 JavaScript 原生 Visit 检查的比较。

```sh
python examples/sdk/musicxml-playback/check_native_region_tempo.py --compare-javascript
```

示例将不同 WAV 绑定到各通道。两套 SDK 对各素材摘要及变速前后时序达成一致。11,025 Hz 加录仍播放源帧 `[1000,5000)`，随后静音 `95/1764` 秒。8,000 Hz 录音没有静音尾段。检查比较帧位置与 WAV 头。

该命令在两个 SDK 中为各通道解析不同 WAV，并核对播放位置和静音区间。11,025 Hz 录音在帧 5000 用完素材，区域末尾静音 `95/1764` 秒。8,000 Hz 录音无静音尾段。

<a id="multiple-recordings-acceptance"></a>

<a id="accept-and-recheck-all-reviewed-recordings"></a>
## 接受并复核所有已检查的录音

复核所有录音后，用报告中的摘要替换 `REVIEW_SHA256`，并保存结果回执。

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py tempo.musicxml song.ostfp --all-recordings --accept-review-sha256 REVIEW_SHA256 > accepted.json
python examples/sdk/musicxml-playback/review_native_region_tempo.py tempo.musicxml song.ostfp --all-recordings --verify-acceptance accepted.json
```

```mermaid
flowchart LR
    A["OSTFP + MusicXML"] --> B["Review every region and bound WAV"]
    B --> C["User accepts the exact report"]
    C --> D["Recompute against current inputs"]
    D -->|Same report and WAVs| E["Return verified report"]
    D -->|Any input changed| F["Review again"]
```

版本 1 记录使用类型 `OSTF-Native-Recordings-Tempo-Review-Acceptance`。`recordingWavSha256` 数组按区域顺序排列，共用 WAV 时包含重复项。核验输入和报告 SHA-256 及有序列表。仅变更一个 WAV 样本或 Manifest 标题也需要复核。

复核所有区域后，传入报告的 `reviewSha256` 创建接受记录。若仅替换第二个 WAV 或仅改变 Manifest 标题，重新验证也要求重新复核。

<a id="multiple-recordings-stage"></a>

<a id="stage-a-candidate-for-all-reviewed-recordings"></a>
## 为所有已复核录音暂存候选

```sh
python examples/sdk/musicxml-playback/stage_reviewed_native_region_tempo.py tempo.musicxml song.ostfp accepted.json --all-recordings > candidate.ostfp
```

使用保留原生命令字节的 shell 将二进制输出重定向至单独文件。暂存命令验证回执、更新初始播放 BPM 和必要摘要，再重开候选核对所有区域的已接受时序。两个 WAV 和谱面速度标记均逐字节保留。

使用多录音接受记录将候选写入单独文件。重新打开并核对每个已复核区域的时序和 WAV。

<a id="multiple-recordings-save"></a>

<a id="save-the-tempo-change-and-restore-both-recordings"></a>
## 保存速度变更并恢复两段录音

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --all-recordings --compare-javascript
```

```mermaid
sequenceDiagram
    participant Editor
    participant Peer
    participant SQLite
    Peer->>SQLite: Save the new Manifest title
    Editor->>SQLite: Try to save the older candidate
    SQLite-->>Editor: Reject the older package revision
    Editor->>Editor: Review both recordings and accept again
    Editor->>SQLite: Save the candidate from the new revision
    Editor->>SQLite: Undo to the peer's exact OSTFP
    Editor->>SQLite: Redo to the accepted OSTFP
```

Python 和 JavaScript 宿主保留同样的两个 WAV 与后续速度事件。11,025 Hz 加录在保存后从 `3169/2076` 秒开始，撤销后回到 `17/12` 秒，重做后再次前移。源终点仍为帧 5000，静音尾段仍为 `95/1764` 秒。宿主核对各保存修订的完整 ZIP 和双方的成功回执，并确认被拒保存不创建回执。

若另一编辑者先保存标题，保存速度变更之前重新复核两段录音。撤销恢复对方标题和此前的播放位置，重做恢复已复核的位置。尚未验证 DAW 音频输出。

<a id="multiple-recordings-replacement"></a>

<a id="keep-a-wav-replaced-by-the-other-editor"></a>
### 保留另一编辑者替换的 WAV

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --replace-overdub --compare-javascript
```

另一编辑者修改加录源窗口第 1200 帧的一个 PCM 样本，并更新 Production 与 Manifest 摘要。Core 和第一个 WAV 字节不变。虽然两段时序不变，第二个 WAV 的摘要已变化。新的接受覆盖更改后的 WAV；导入、撤销和重做均保留对方替换的 WAV。

修改第二个 WAV 的一个样本，即使播放位置不变也会使旧复核失效。重新复核后保存速度，撤销时仍保留对方替换的 WAV。

<a id="multiple-recordings-move"></a>

<a id="keep-the-other-editors-placement-when-undoing-tempo"></a>
### 撤销速度变更时保留另一编辑者的位置

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --move-overdub --compare-javascript
```

另一编辑者将加录从 tick 1440 移到 720，跨过 tick 960 的 144 BPM 变更。WAV 和源帧窗口不变。新复核更改加录起点和静音尾段。保存初始 108.125 BPM 后，加录起点为 `144/173` 秒。撤销恢复开头的 120 BPM，且保留对方的 tick 720，起点为 `3/4` 秒。重做恢复已接受的时序。两 SDK 比较完整 ZIP 和双方的 SQLite 回执。

将第二段录音移到 tick 720 会使其跨越后续速度变更，因此须重新核对秒位置及静音尾段。撤销速度变更仍保留对方选择的 tick 720 和 WAV。

<a id="daw-tempo-capture"></a>

<a id="check-a-daws-saved-ostfps-and-isolated-audio"></a>
## 核验 DAW 保存的 OSTFP 与隔离音频

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py prepare tempo-input
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture --compare-javascript
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py self-check --compare-javascript
```

`prepare` 写出输入 OSTFP、开头为 100 BPM 的 MusicXML 和采集请求。`verify` 读取单独目录的 DAW 输出，通过 Python 检查原生 Visit。构建 TypeScript SDK 后加 `--compare-javascript`，在同一 ZIP 上比较窗口边界和哈希。`self-check` 使用合成声道音频和从参考宿主 SQLite 读出的 ZIP。`referenceStorageTrace` 记录竞争保存遭拒及其后的保存、撤销和重做。

```mermaid
flowchart LR
    A["seed · open the original OSTFP"] --> B["peer · move the overdub to tick 720"]
    B --> C["saved · confirm 100 BPM and save"]
    C --> D["undo · restore 120 BPM and keep tick 720"]
    D --> E["redo · restore 100 BPM"]
    B --> F["Each stage · OSTFP + 2 isolated WAVs"]
    E --> F
```

每个阶段保存 `<stage>.ostfp`，导出 `<stage>-recording.wav` 和 `<stage>-overdub.wav`。各声道从 tick 0 在推子前导出，以源采样率 12,000 Hz、单声道 PCM16 保存恰好 28,800 帧（2.4 秒）。保留开头和末尾静音，增益为 1，关闭归一化和抖动。测试速度编辑时，用另一编辑者的 OSTFP 重新复核 MusicXML 并接受新时序。走带、混音播放与应用界面不在采集范围内。

在输出目录的 `capture.json` 中记录 `"profile": "OSTF-Native-Tempo-DAW-Capture-1"`、`"source": "daw-export"`，并在字符串 `"producer"` 中填写 DAW 名称与版本。核验器检查已保存乐曲状态、两个原 WAV、源帧偏移、位置和静音，报告摘要及 PCM 峰值误差。超差时指出首个不匹配帧、播放区段及两个样本值。帧从零开始。来源和生产者字段描述所提交的文件。独立 DAW 采集待完成。

每阶段提供已保存 OSTFP 及两个独立推子前 WAV。从开头导出 12,000 Hz、单声道 PCM16 的 28,800 帧。撤销恢复 120 BPM 并保留对方选定的 tick 720 和原音频。自动试验使用合成音频，尚未检验 DAW 音频输出。

<a id="capture-at-48-khz"></a>
### 按 48 kHz 采集

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py prepare tempo-input-48k --sample-rate 48000
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py self-check --sample-rate 48000 --compare-javascript
```

使用 48 kHz 初始项目，每声道写出 115,200 帧单声道 PCM16。按导出的 `request.json` 将 `capture.json` 配置设为 `OSTF-Native-Tempo-DAW-Capture-2`。时长仍为 2.4 秒。两个源 WAV 本身均为 48 kHz，可直接逐样本比较。保存后的加录可听范围为 `[43200,59200)`。

对于 48 kHz DAW，打开相应 OSTFP 并从开头导出 115,200 帧。按 `request.json` 设置 `capture.json` 配置。仍核验从曲首起的 2.4 秒。

在一次跨实现测试中，SDK 的 SQLite 参考宿主生成了五个归档文件，另一款 DAW 的离线片段引擎渲染了十条独立音轨。验证器测得每条音轨的 PCM 误差均为零。DAW 使用自身项目编辑和导出命令生成的实测文件还有待验证。

自检保存与重做使用 SDK 暂存的 OSTFP。DAW 可重新压缩 ZIP，但须保留项目内容和顺序：`mimetype` 无压缩且为首成员，`manifest.json` 第二。结果分别记录提交 ZIP、各声道原 WAV 和渲染 WAV 的 SHA-256。即使新摘要声明有效，也拒绝替换了源音频的项目。

自检拒绝旧候选后重新复核并读取 SQLite 中保存的 OSTFP。撤销与重做也核对 SQLite 读出的文件。允许保持首成员规则和内容的重新压缩。结果分别包含 ZIP、各声道源 WAV 和输出 WAV 的 SHA-256。

<a id="submitted-save-trace"></a>

<a id="compare-a-submitted-save-trace"></a>
### 比较提交的保存轨迹

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture --save-trace daw-capture/save-trace.json --compare-javascript
```

JSON 对象包含 `kind: "OSTF-Tempo-Capture-Save-Trace"`、`version: 1` 及 `steps` 数组。表中采集自存储修订 11 开始。两个 SHA-256 列填所列 OSTFP 文件哈希；指明处用 JSON `null`。

| `step` | `outcome` | `expectedStorageRevision` | `storageRevision` | `baseSha256` | `ostfpSha256` |
| --- | --- | ---: | ---: | --- | --- |
| `seed` | `saved` | `null` | 11 | `null` | `seed.ostfp` |
| `peer` | `saved` | 11 | 12 | `seed.ostfp` | `peer.ostfp` |
| `conflict` | `rejected` | 11 | 12 | `seed.ostfp` | `peer.ostfp` |
| `saved` | `saved` | 12 | 13 | `peer.ostfp` | `saved.ostfp` |
| `undo` | `saved` | 13 | 14 | `saved.ostfp` | `undo.ostfp` |
| `redo` | `saved` | 14 | 15 | `undo.ostfp` | `redo.ostfp` |

提交轨迹显示为 `reportedSaveTrace`，合成测试单独报告 `referenceStorageTrace`。可从任意非负整数修订开始，每次成功写入推进一次。被拒写入保留对方修订与 ZIP。检查点重新压缩时，应使用实际提交文件的 SHA-256。

按表中顺序记录操作。竞争遭拒后仍保留对方修订与 OSTFP。撤销指定保存后的修订和 ZIP。若重新压缩，记录实际提交文件的 SHA-256。

<a id="submitted-review-proof"></a>

<a id="verify-the-review-receipts-from-before-and-after-the-conflict"></a>
### 核验竞争前后的复核回执

将两次复核使用的 MusicXML 以 `tempo.musicxml` 放入采集目录。`review-proof.json` 的 `kind` 为 `OSTF-Tempo-Capture-Review-Proof`，`version` 为 1。在 `beforeConflict` 和 `afterConflict` 放入完整的全录音接受对象，分别须属于 `seed.ostfp` 和 `peer.ostfp`。验证器重算两次复核，将接受的位置与源范围和保存、重做比较。

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture \
  --save-trace daw-capture/save-trace.json --review-proof daw-capture/review-proof.json --compare-javascript
```

将竞争前和重新复核后的接受记录与对应 OSTFP 和导入的 MusicXML 核对。若复核后的任一原始文件变化，须重新复核。接受记录与保存历史均可选，同一命令可同时核验。

<a id="export-the-reference-capture"></a>

<a id="export-the-reference-capture"></a>
### 导出参考采集结果

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py self-check \
  --sample-rate 48000 --compare-javascript --output reference-capture
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify reference-capture \
  --save-trace reference-capture/save-trace.json --review-proof reference-capture/review-proof.json --compare-javascript
```

新目录含 19 个文件：5 个 OSTFP 来自 SQLite，10 个 WAV 是合成数据。其余为 `capture.json`、`tempo.musicxml`、`save-trace.json` 和 `review-proof.json`。保留 `reference` 来源标签。每次运行使用新目录。

一并导出参考宿主保存的 OSTFP、合成 WAV、MusicXML、保存历史与接受记录。用和外部提交相同的命令重新核验。请指定新输出目录。

<a id="capture-adapter-request"></a>

<a id="read-the-capture-request-in-a-daw-adapter"></a>
### 在 DAW 适配器中读取采集请求

`prepare` 生成 `request.json`，类型为 `OSTF-Tempo-Capture-Request`，版本为 1。`inputs` 路径相对于请求文件。打开前核对各输入的 SHA-256。`captureMetadata` 与 `operations[].capture` 的输出路径相对于适配器采集目录。

| 操作 | 预期结果 |
| --- | --- |
| `open-input-and-stage-tempo` | 采集输入并保留基于其已保存修订的候选。 |
| `move-audio-region` | 由另一编辑者将加录保存到 tick 720 并采集其状态。 |
| `save-stale-candidate` | 拒绝旧候选并保留对方已保存状态。此步为 `capture: null`。 |
| `review-and-save-tempo` | 复核对方的保存状态，接受 tick 0 的 100 BPM，随后保存并采集。 |
| `undo-tempo` | 采集对方的位置和原初始速度。 |
| `redo-tempo` | 再次采集已接受速度与对方的位置。 |

每个采集步骤指定 OSTFP 文件名和各通道 ID 的 WAV 文件名。使用请求中的 PCM 设置。可选轨迹与复核证明记录所对应的保存状态。

`request.json` 包含操作顺序与各阶段输出名。仅冲突步骤没有输出，并保留对方上次保存的状态。输入 SHA-256 与输出路径分别记录。

<a id="run-a-local-capture-adapter"></a>

<a id="run-a-local-capture-adapter"></a>
### 运行本地采集适配器

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py run-adapter tempo-input-48k daw-capture \
  --adapter ./my-daw-adapter.py --compare-javascript
```

命令用两个位置参数运行指定的 Python 脚本或本地可执行文件。第一个参数是已验证的 `request.json` 路径，输入文件在其旁边；第二个是新输出目录。将输入原始字节保留为 `seed.ostfp`。若写 `review-proof.json`，还须附上未改动的 `tempo.musicxml`。输出 `save-trace.json` 时验证器会自动核对轨迹。

默认超时 900 秒，可用 `--timeout SECONDS` 修改。报告包含适配器和请求的 SHA-256，来源标签取自 `capture.json`。运行器使用合成输出进行了测试。

适配器收到已核验的请求和新输出目录。随后核验 OSTFP、WAV 和随附的保存历史或接受记录。即使适配器成功退出，旧接受记录仍会导致核验失败。

若适配器成功退出但输出不完整，错误会列出所有缺失文件。超时或退出码非零时报告失败，并保留已写入输出目录的文件。

[要求适配器提供保存和时序证据](DAW_DIAGNOSTICS.md#require-adapter-evidence)

输出不完整时会一次列出所有缺失文件。即使超时或异常退出，已写文件仍留在输出目录。

<a id="capture-mismatch-diagnostics"></a>

<a id="identify-a-mismatched-channel-or-stage"></a>
### 定位不匹配的通道或阶段

OSTFP 内源 WAV 变更时报告成员路径、通道及预期和观测 SHA-256；若与其他通道的源一致，会指出该通道。分轨不匹配时报告最先偏离的 PCM 帧，并列出全帧均在容差内的其他参考分轨。不同操作可能产生相同声音，例如对方保存和撤销，因而可能匹配多项。

源 WAV 被替换时可查看文件路径、通道及两个 SHA-256。输出音频不同时显示首个偏离帧和全程匹配的其他输出。对方保存与撤销等声音相同的阶段会全部列出。

有效 OSTFP 被放到错误阶段时，即使重新压缩，也会报告匹配的参考状态。区域指向错误源素材时，即使两个原 WAV 完好，也会报告两个素材 ID。

提交其他阶段的 OSTFP 时，即使重新压缩也会显示内容匹配的阶段。若源 WAV 不变而只改了区域指向，则报告对应区域及预期和实际素材 ID。

<a id="capture-json-diagnostics"></a>

<a id="read-a-json-diagnostic"></a>
### 读取 JSON 诊断

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture --diagnostics-json
```

启用此选项时，`verify` 和 `run-adapter` 在核验失败时返回状态码 2，并向 stderr 写一个 JSON 对象，始终含 `code` 和 `message`。适配器自己的 stderr 不混入诊断。

| 代码 | 详情 |
| --- | --- |
| `archive-state-mismatch` | `stage` 及不匹配的 `part` |
| `source-wav-mismatch` | `stage`、`channelId`、`memberPath` 及预期和观测 SHA-256 |
| `region-source-mismatch` | `stage`、`regionId`、`channelId` 及两个素材 ID |
| `stem-pcm-mismatch` | `stage`、`channelId`、`stemPath`、首个不匹配 `frame`、样本值及误差限制 |
| `wav-format-mismatch` | `wavPath` 及采样率、声道数、位深和帧数的 `expected`、`observed`、`mismatchedFields` |
| `wav-invalid` / `wav-truncated` | `wavPath`；PCM 截断时还报告预期和观测字节数 |
| `capture-files-missing` | `missingFiles` |
| `adapter-exit` / `adapter-timeout` | `exitStatus` 或 `timeoutSeconds` |
| `save-trace-invalid` / `review-proof-invalid` | 证据的形状、类型或版本无效 |
| `save-trace-mismatch` | `step`、`field` 及修订、哈希或结果的 `expected` 和 `observed` |
| `review-acceptance-failed` | 回执 `step`、采集 `stage`、`reason` 及 OSTFP 与 MusicXML 的预期和观测哈希 |
| `review-timing-mismatch` | `stage` 及已接受和实际观测的速度与录音时序 |
| `capture-json-invalid` | `file`；语法错误还包括 `line`、`column` 和 `characterOffset` |
| `capture-json-encoding` | `file`、`encoding` 和 `byteOffset` |
| `capture-file-too-large` | `file`、`limitBytes` 和 `observedAtLeastBytes` |
| `capture-verification-failed` | 其他核验错误 |

不匹配输出若与其他参考匹配，会出现 `referenceMatches`。OSTFP 或 PCM 不匹配时列出文件名，源 WAV 不匹配时列出通道 ID。

用 JSON 错误代码识别导出问题。PCM 偏离时可获取第一处不一致帧，其他匹配输出列在 `referenceMatches`。

WAV 设置不同时，`expected` 和 `observed` 含四项设置，`mismatchedFields` 仅含差异项。无法读取头部与 PCM 截断使用不同错误代码。

保存历史不一致会返回失败操作和字段。例如撤销引用旧修订时，`step` 为 `undo`，`field` 为 `expectedStorageRevision`，并报告所需和已提交修订。

JSON 行号和列号从 1 起，字符及字节偏移从 0 起。确定超过上限即停止读取，因此 `observedAtLeastBytes` 是整个文件大小的下界。

<a id="diagnostic-fixture"></a>

<a id="try-the-diagnostics-without-a-daw"></a>
### 无需 DAW 试用诊断

[用四种语言阅读 DAW 采集诊断](DAW_DIAGNOSTICS.md)

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics --check
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify tempo-diagnostics/stale-undo \
  --save-trace tempo-diagnostics/stale-undo/save-trace.json --diagnostics-json
```

版本 1 测试素材导出六个 12 kHz 合成采集。每个目录只含一种缺陷：缺失分轨、采样率错误、OSTFP 检查点错误、撤销修订过期、重复使用接受记录或 JSON 格式错误。`expectations.json` 给出退出状态及必需字段。存在相应标志时加 `--save-trace` 或 `--review-proof`。预期字段是返回诊断的子集。

可用合成数据试用诊断，无需启动 DAW。每个目录仅含一个异常。用 `expectations.json` 中的退出码和必需字段核对适配器收到的 JSON。

`--check` 对每个导出用例运行核验器，检查预期退出状态、空 stdout 和 stderr 上含必需字段的单一 JSON 诊断。测试运行器本身向 stdout 返回一份报告。若任一结果不符，包括缺陷已修复而验证成功的情况，退出码为 1。

`--check` 为所有示例返回一个 JSON 报告。任一用例未触发预期错误时退出码为 1。

develop SDK 一致性流程的独立 Ubuntu 诊断任务使用合成参考采集检验两种采样率。12 kHz 保留 `ostf-tempo-diagnostic-report`，48 kHz 保留 `ostf-tempo-diagnostic-report-48k`。
