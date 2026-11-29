# 安装 SDK，读出第一份四小节和弦谱

[![English](../../images/nav/lang-en.svg)](../en/start.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/start.md) [![Español](../../images/nav/lang-es.svg)](../es/start.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/start.md)

先做一个小工具，显示 Am、F、C、G 在何时进入。只需选择一种语言的 SDK 和一份 Lite 谱例，就可以在接入 DAW 或音源前试用。

[选择下载文件](#download) · [Node.js](#node) · [Python](#python) · [按用途选功能](#choose) · [使用 Codex 或 Claude Code 开发](build.md)

<a name="download"></a>

## 把安装包和曲谱放入同一文件夹

![从 GitHub Releases 的 Assets 选择 Node.js 压缩包或 Python wheel，与和弦谱放入同一目录。](../../images/onboarding/assets-zh.svg)

新建空文件夹 `ostf-lab`，在其中打开终端。在 OSTF 6.0.0 发布页的 **Assets** 中选择对应语言的安装包，保留压缩格式。将 `four-bars.ostfl.json` 以及所选语言的 `chart.mjs` 或 `chart.py` 保存到同一目录。在 GitHub 文件页可用 **Download raw file** 下载原文件。

| 运行环境 | 在 Assets 中选择的文件 |
| --- | --- |
| Node.js 22+ | [`ostf-sdk-development-0.1.0.tgz`](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/ostf-sdk-development-0.1.0.tgz) |
| Python 3.11+ | [`ostf_sdk_development-0.1.0-py3-none-any.whl`](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/ostf_sdk_development-0.1.0-py3-none-any.whl) |

若尚未安装运行环境，请从对应语言的官方下载页获取。在 Windows 中若找不到 `py`，但 `python --version` 为 3.11 或更高版本，第一条 Python 命令可用 `python -m venv .venv`。 [Node.js](https://nodejs.org/en/download) · [Python](https://www.python.org/downloads/)

[发布文件](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0) · [四小节 Lite 谱](../../../examples/sdk/four-bars.ostfl.json) · [JavaScript 示例](../../../examples/sdk/first-chart/chart.mjs) · [Python 示例](../../../examples/sdk/first-chart/chart.py)

如需校验下载文件，将其哈希与同一版本 [SHA256SUMS.txt](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/SHA256SUMS.txt) 中同名文件的记录比较。Windows 使用 `Get-FileHash 文件名`，macOS 使用 `shasum -a 256 文件名`，Linux 使用 `sha256sum 文件名`。

<a name="node"></a>

## 用 Node.js 读谱（JavaScript 与 TypeScript 共用一个包）

运行 `node --version` 确认版本至少为 22。在新文件夹中执行以下命令；已有 `package.json` 的应用从第二行开始。如果 PowerShell 无法启动 `npm`，可使用 `npm.cmd`。

```sh
npm init -y
npm install --offline ./ostf-sdk-development-0.1.0.tgz
node --input-type=module -e "import {SDK_VERSION} from 'ostf-sdk-development'; console.log(SDK_VERSION)"
node chart.mjs four-bars.ostfl.json
```

<a name="python"></a>

## 用 Python 读谱

使用 Python 3.11 或更高版本。在工作目录创建虚拟环境，并使用该环境的解释器安装和运行。以下命令无需激活虚拟环境。

**Windows · PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index ./ostf_sdk_development-0.1.0-py3-none-any.whl
.\.venv\Scripts\python.exe -c "from ostf_sdk import SDK_VERSION; print(SDK_VERSION)"
.\.venv\Scripts\python.exe chart.py four-bars.ostfl.json
```

**macOS / Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --no-index ./ostf_sdk_development-0.1.0-py3-none-any.whl
.venv/bin/python -c "from ostf_sdk import SDK_VERSION; print(SDK_VERSION)"
.venv/bin/python chart.py four-bars.ostfl.json
```

## 核对输出

![两次全新安装的实测输出。SDK 版本均为 0.1.0，最后一个 G 和弦位于第 11520 Tick。](../../images/onboarding/install-output.svg)

版本命令应输出 `0.1.0`，示例程序应输出以下四行。左列表示从乐曲开头算起的 Tick。两个示例都把 Lite 展开为 Core 5.4.0，仅读取和弦的起点与标签。

```text
0 Am
3840 F
7680 C
11520 G
```

[使用 Codex 或 Claude Code 开发](build.md) · [试听处理前后对比](workshop.md)

### 遇到问题时

- **找不到文件。** 检查当前目录、安装包全名以及谱例和代码的扩展名。如果文件内容是 HTML，请重新下载 Raw 原文件。
- **无法导入包。** 在安装 Node 包的目录运行 `.mjs`；运行 `chart.py` 时使用安装 wheel 的同一个 `.venv` 解释器。

<a name="choose"></a>

## 只选择应用需要的功能

![从一句意境到可以交给他人继续制作的曲子](../../images/onboarding/routes-zh.svg)

Daybreak 是人工编写的整曲候选示例。可以只共享和弦谱，让合作者只改第四小节的贝斯，再把选好的版本交给远程演奏者。

每个链接都通向用途图解和相应的实现图。最后一列列出第一次试做时可以核对的结果。

| 想开发什么 | 首先处理的数据或操作 | 如何确认效果 |
| --- | --- | --- |
| [Lite 和弦谱阅读器](score.md#lite) | `sections[].chords` | 四小节依次显示 Am、F、C、G。 |
| [共享和声与曲式](score.md#harmony) | 段落、和弦起点与时值 | 钢琴和吉他可选择不同的排列，但换和弦的位置相同。 |
| [交给歌声编辑器](score.md#handoff) | 歌词单元、IPA 与音符 ID 对齐 | あ 对应的 C4 从 2.500 秒开始，持续 625 毫秒。 |
| [分布式会话](sessions.md#session) | 乐谱标识、已接受事件和宿主时钟 | 重连并重发同一条分轨事件只生效一次。时钟同步由宿主实现。 |
| [多人协作](sessions.md#coedit) | 基于同一版本的提案、当前版本、回执 | 保留先确定的版本，另一个作为冲突候选比较。 |
| [云端 DAW](sessions.md#cloud) | 有权读取的字节范围、素材整体 SHA-256 | 先取后半段，再拼接校验，打开的素材与原件相同。 |
| [自动即兴](sessions.md#adlib) | 当前和弦与剩余拍数 | G 和弦上的加花在本小节内结束，原谱保持不变。 |
| [AI 局部编曲](sessions.md#arrange) | 原版本、目标轨和区间、外部生成器候选 | 对比贝斯第四小节，保留歌声及其他小节。 |
| [从一句意境创作整曲](sessions.md#compose) | 简短描述、外部作曲引擎、整曲候选 | 返回曲谱即可编辑段落、和声与旋律；返回音频则可试听录音。 |
| [只移调和弦中的一个音](audio.md#pitch) | 多音分析、可独立处理的目标、移调量 | 将 E 升高半音，比较 C、G 的串音和起音变化。 |
| [选择杂音并修补缺口](audio.md#repair) | 源音频区间、两侧上下文、替换素材 | 试听拼接点的咔嗒声，检查应保留的发音。 |
| [按乐器估计分轨](audio.md#stems) | 单一混音、外部分离器、估计的分轨 | 独奏各乐器，再听残差中是否有串音。 |
| [独立控制五种歌声要素](audio.md#timbre) | 音高、泛音、共振峰、辅音和气息 | 每次只调一个参数，比较目标时段及音色变化。 |
| [保留音高和起音的时间伸缩](audio.md#warp) | 原始采样帧、固定边界、持续段 | 440 Hz 的单音从 0.5 秒延长到 0.75 秒，两端采样一致。 |
| [合成自然歌声](audio.md#singing) | 向歌声引擎传递歌词、音高、发音、力度和表情 | 用实际音色试听时值、吐字和句尾气息。 |

各练习会说明能试听的范围。渲染通过 OSTF 交换的编辑计划需要相应的引擎。和弦、修复和歌声试听使用可控的合成信号。
