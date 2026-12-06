# 实现协作与 AI 音乐工作流

[![English](../../images/nav/lang-en.svg)](../en/sessions.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/sessions.md) [![Español](../../images/nav/lang-es.svg)](../es/sessions.md) [![简体中文](../../images/nav/lang-zh.svg)](sessions.md)

[![安装 SDK](../../images/nav/install-zh.svg)](start.md) [![用 AI 开发](../../images/nav/build-zh.svg)](build.md)

合奏、提交并行编辑和采纳 AI 输出，对状态与权限有不同要求。下面分别说明主机或服务如何实现这些体验。

已有歌曲时，合作者要约定从哪一拍进入、保留哪一版录音。只有一个意境时，作曲引擎可以为大家提供第一个候选版本。请从下面选择应用要负责的部分。

[![乐谱与歌声](../../images/nav/score-zh.svg)](score.md) [![音频编辑](../../images/nav/audio-zh.svg)](audio.md) [![动手试听](../../images/nav/lab-zh.svg)](workshop.md#exchange)

## 选择用途

- [在分布式演奏中回到同一播放位置](#session)
- [和其他乐手共同编曲](#coedit)
- [在云端 DAW 中按需载入素材](#cloud)
- [根据当前和弦自动即兴](#adlib)
- [请 AI 只重写副歌的贝斯](#arrange)
- [从一种意境开始创作整首歌](#compose)

安装 SDK 0.6.0 的 npm 压缩包或 wheel，在当前仓库工作副本的根目录运行示例。JavaScript 使用 Node.js ES 模块。 [安装 SDK](score.md#setup)

草案示例使用各自注明的版本。

<a name="session"></a>

## 在分布式演奏中回到同一播放位置

乐手掉线后，可以找回大家正在演奏的曲目和位置。

![A、B 跟随有权限的主机 H，按相同顺序重放事件。](../../images/workflows/zh/session.svg)

*A、B 跟随有权限的主机 H，按相同顺序重放事件。*

**实现**　按项目隔离会话，记录 Score 哈希、成员、控制权和时钟锚点。用 `open_project` 读取 6.0 项目的 Distributed Session 0.8 附属文档。`verifyBaselineSessionStateHistory` 可检查其支持的固定 0.7 历史。主机负责传输、时钟同步与播放缓冲。恢复时先核对检查点与事件顺序。

![主机提供乐谱标识与控制权归属 + 重连者提供最后确认的事件 → 在同一版本上重放后续事件 → 按主机时钟在约定的下一拍加入](../../images/implementation/zh/session.svg)

[在本地重放重复发送的事件](workshop.md#exchange)

### 动手试一试 · Python

使用未占用的文件名创建独立示例项目，再读取示例声明的成员路径，查看谁有控制权。

```sh
python examples/sdk/full_companions.py session-demo.ostfp
ostf-validate --auto session-demo.ostfp
```

```python
import json
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project

limits = OstfpLimits(max_archive_bytes=2_000_000, max_members=100,
                     max_expanded_bytes=4_000_000)
project = open_project(Path("session-demo.ostfp").read_bytes(), limits)
state = json.loads(project.read_member("distributedSession.json").copy_bytes())
print(state["sessionId"], state["sessionStatus"], state["authorityParticipantId"])
```

`ensemble prepared lead`

[full_companions.py](../../../examples/sdk/full_companions.py) · [baseline-session-checkpoint.json](../../../sdk/fixtures/baseline-session-checkpoint.json)

<a name="session-save-recovery"></a>

### 保存响应丢失后的恢复

固定 Distributed Session 0.7 的检查点示例将已提交的历史保存在 SQLite 中。重连后先读取已保存的历史，再使用同一事件 ID 和相同 JSON 内容重试。仅空白不同的 JSON 仍视为同一事件。在同一 ID 下更改轨道分配会返回 `SDK.IDEMPOTENCY_CONFLICT`，已保存的字节与修订保持不变。两个写入者基于同一修订提交不同候选时，仅一方成功。另一方需重新加载记录的状态，再准备后续编辑。

[使用已安装 SDK 的检查点示例](../../../tools/check_installed_session_checkpoint.mjs)

<a name="coedit"></a>

## 和其他乐手共同编曲

贝斯手和编曲者可以试听同一小节的两种方案，并保留已经确认的版本。

![两个贝斯修改都基于 S0；采纳一个后，当前状态更新为 S1。](../../images/workflows/zh/coedit.svg)

*两个贝斯修改都基于 S0；采纳一个后，当前状态更新为 S1。*

**实现**　对两个依赖完整的 5.4 快照，可用 `makeEfficientProposal` 写出限定范围的提案。获取缺少的素材，核对权限与当前清单，在一个事务内保存编辑、撤销状态与回执。第二个仍指向 S0 的修改应提示冲突。已提交的事务再次送达时返回原回执。

![两位音乐人都基于 S0 提交编辑 → 主机核对编辑范围和当前版本 → 匹配时提交并保存撤销信息与回执 / 版本冲突时对照新录音重新选择](../../images/implementation/zh/coedit.svg)

[试听原版和合作编曲版](workshop.md#song)

[efficient-inventory-request.md](../../read/zh/examples/sdk/efficient-inventory-request.md) · [SDK Contract](../../read/zh/sdk/API_REFERENCE.md#sdk-contract-coverage)

<a name="cloud"></a>

## 在云端 DAW 中按需载入素材

浏览器可以先显示歌曲结构，用户试听时再下载所选录音。

![一个 8 KiB 音频资源已缓存一半，读取后 4096 字节再校验整体。](../../images/workflows/zh/cloud.svg)

*一个 8 KiB 音频资源已缓存一半，读取后 4096 字节再校验整体。*

**实现**　服务端验证用户和项目权限，再提供固定快照的清单。用 `resolveEfficientFragment` 读取支持的文档范围，使用 `makeEfficientBlobChunk` 返回已授权的不可变资源片段。重组后校验完整长度和 SHA-256。应用负责账号、网络、存储和浏览器界面，可在服务端运行 Node.js SDK。

![在浏览器中选择录音 → 服务器检查权限与素材标识 → 只获取缺失的字节范围 → 核对总长度与 SHA-256 后试听](../../images/implementation/zh/cloud.svg)

[分两次取回选中的工程](workshop.md#exchange)

[efficient-blob-cases.json](../../../sdk/fixtures/efficient-blob-cases.json) · [efficient-inventory-request.md](../../read/zh/examples/sdk/efficient-inventory-request.md)

<a name="adlib"></a>

## 根据当前和弦自动即兴

每次循环都可以试听不同的应答句，再决定要保留哪一次。

![生成器为第四小节的 G 和弦提出一句填充旋律。](../../images/workflows/zh/adlib.svg)

*生成器为第四小节的 G 和弦提出一句填充旋律。*

**实现**　将和弦、调性、音域、节拍窗口和目标轨道传给外部规则引擎或模型。检查返回音符的音高、起点和时长，在临时缓冲区试听。错过演奏时限就播放原句；用户选择保留时，再向已固定的原状态提交音符提案。

![SDK 读取第 4 小节的 G 和可用拍数 → 生成器在选区内提出五个音 → 及时返回时从试听缓冲区演奏 / 超时时播放原伴奏](../../images/implementation/zh/adlib.svg)

[在原曲中听贝斯的加花](workshop.md#song)

### 试奏第 4 小节的加花

这个小生成器用 SDK 读取 Lite。在第 4 小节为四拍 G 和弦时，它给出 G、B、D、B、G 五个和弦音。每个试听事件包含从曲首算起的 tick、时长和 MIDI 音高，原和弦谱可继续用于伴奏。

```python
from pathlib import Path
from ostf_sdk import expand_lite_bytes

source = Path("examples/sdk/four-bars.ostfl").read_bytes()
score = expand_lite_bytes(source, 65536, 128).core
beat = score["ppq"]
bar_start = 12 * beat  # fourth bar of the example in 4/4
chord = next((c for c in score["harmony"]["chords"] if c["start"] == bar_start), None)
preview = []
if chord and chord["label"] == "G" and chord["duration"] == 4 * beat:
    offset = bar_start
    for pitch, duration in [(67, beat), (71, beat), (74, beat // 2),
                            (71, beat // 2), (67, beat)]:
        preview.append((offset, duration, pitch))
        offset += duration
print(preview)
```

```text
[(11520, 960, 67), (12480, 960, 71), (13440, 480, 74), (13920, 480, 71), (14400, 960, 67)]
```

末音恰好在第 15360 tick 结束，不会跨入下一小节。在输入文件的副本中把最后的 G 改为 F，这个只支持 G 的示例会返回空列表。

[four-bars.ostfl](../../../examples/sdk/four-bars.ostfl) · [draft-note-candidate-adoption.md](../../read/zh/examples/sdk/draft-note-candidate-adoption.md)

<a name="arrange"></a>

## 请 AI 只重写副歌的贝斯

用户可以只说“让后半段更有律动”，同时保护人声旋律和歌词。

![选区内的一音改为两音，选区外的音符保持原样。](../../images/workflows/zh/arrange.svg)

*选区内的一音改为两音，选区外的音符保持原样。*

**实现**　把轨道 ID、tick 区间、受保护声部和原始快照绑定到请求。外部引擎返回候选后，检查实际差异是否越界、原状态是否过期，再试听和采纳。链接中的 SDK 示例以确定性的单音修改演示请求和候选的关联。

![固定副歌贝斯的版本与指令 + 保护人声、其他轨道和选区外的音符 → 将外部 AI 候选与原乐谱比较 → 试听范围内的修改并采纳选中的版本](../../images/implementation/zh/arrange.svg)

[对比只改第四小节的两个版本](workshop.md#song)

[generation_from_history.mjs](../../../examples/sdk/generation_from_history.mjs) · [draft-note-candidate-adoption.md](../../read/zh/examples/sdk/draft-note-candidate-adoption.md)

<a name="compose"></a>

## 从一种意境开始创作整首歌

用户可以只描述“黎明时安静的钢琴曲”。提供这种体验的应用需要支持整曲创作的生成引擎。

![一段 6/8 拍、72 BPM 的钢琴构想形成带段落和旋律的候选曲。](../../images/workflows/zh/compose.svg)

*一段 6/8 拍、72 BPM 的钢琴构想形成带段落和旋律的候选曲。*

**实现**　用 `packageScore` / `package_score` 封装空白 Score，固定原状态，准备以整个项目为目标的请求。引擎可返回含曲式、和声、旋律的 Score，或音频素材。只返回音频时，把它作为录音呈现。验证候选的来源与输出，让用户采纳后另存项目。

![一句风格描述与空乐谱 → 主机向外部作曲引擎请求整曲 → 乐谱输出可编辑结构、和声与旋律 / 音频输出可作为素材试听和采纳](../../images/implementation/zh/compose.svg)

[打开“黎明”主题的整首候选曲](workshop.md#song)

[empty-score.ostf](../../../examples/sdk/empty-score.ostf) · [full_companions.py](../../../examples/sdk/full_companions.py)

## 参考资料

[![API 索引](../../images/nav/api-zh.svg)](../../read/zh/sdk/API_REFERENCE.md) [![下载](../../images/nav/download-zh.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

[OSTF 6.0.0](../../read/zh/spec/6.0/SPECIFICATION.md) · [本分支的 SDK 支持范围](../../../sdk/SCOPE.json)
