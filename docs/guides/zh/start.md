# 安装 OSTF SDK

[![English](../../images/nav/lang-en.svg)](../en/start.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/start.md) [![Español](../../images/nav/lang-es.svg)](../es/start.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/start.md)

[按应用用途选择 SDK，并运行 C++ 和 Rust 示例](../../OVERVIEW.zh.md#choose-sdk)

选择 Node.js（JavaScript 或 TypeScript）或 Python，安装 SDK 0.12.0，然后核对已安装的版本。

[选择安装包](#download) · [Node.js](#node) · [Python](#python) · [按用途选功能](#choose) · [使用 Codex 或 Claude Code 开发](build.md)

<a name="download"></a>

## 下载 SDK 安装包

![Node.js 对应 .tgz，Python 对应 .whl，按运行环境选择一个安装包。](../../images/onboarding/assets-zh.svg)

打开应用的项目目录。首次试用时，可以新建一个空目录，例如 `ostf-lab`。从下表下载对应语言的安装包，保存到该目录并在其中打开终端。保留安装包的压缩格式。

| 运行环境 | 在 Assets 中选择的文件 |
| --- | --- |
| Node.js 22+ | [`ostf-sdk-development-0.12.0.tgz`](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.12.0/ostf-sdk-development-0.12.0.tgz) |
| Python 3.11+ | [`ostf_sdk_development-0.12.0-py3-none-any.whl`](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.12.0/ostf_sdk_development-0.12.0-py3-none-any.whl) |

若尚未安装运行环境，请从对应语言的官方下载页获取。在 Windows 中若找不到 `py`，但 `python --version` 为 3.11 或更高版本，第一条 Python 命令可用 `python -m venv .venv`。 [Node.js](https://nodejs.org/en/download) · [Python](https://www.python.org/downloads/)

[发布文件](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.12.0)

如需校验下载文件，将其哈希与同一版本 [SHA256SUMS.txt](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.12.0/SHA256SUMS.txt) 中同名文件的记录比较。Windows 使用 `Get-FileHash 文件名`，macOS 使用 `shasum -a 256 文件名`，Linux 使用 `sha256sum 文件名`。

<a name="node"></a>

## Node.js（JavaScript 和 TypeScript）

运行 `node --version` 确认版本至少为 22。在新文件夹中执行以下命令；已有 `package.json` 的应用从第二行开始。如果 PowerShell 无法启动 `npm`，可使用 `npm.cmd`。

```sh
npm init -y
npm install --offline ./ostf-sdk-development-0.12.0.tgz
node --input-type=module -e "import {SDK_VERSION} from 'ostf-sdk-development'; console.log(SDK_VERSION)"
```

<a name="python"></a>

## Python

使用 Python 3.11 或更高版本。在工作目录创建虚拟环境，并使用该环境的解释器安装和运行。以下命令无需激活虚拟环境。

**Windows · PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index ./ostf_sdk_development-0.12.0-py3-none-any.whl
.\.venv\Scripts\python.exe -c "from ostf_sdk import SDK_VERSION; print(SDK_VERSION)"
```

**macOS / Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --no-index ./ostf_sdk_development-0.12.0-py3-none-any.whl
.venv/bin/python -c "from ostf_sdk import SDK_VERSION; print(SDK_VERSION)"
```

## 确认安装成功

![Node.js 和 Python 安装包的安装记录，两个 SDK 的版本检查均显示 0.6.0。](../../images/onboarding/install-output.svg)

图中是 SDK 0.6.0 的安装示例。本指南中的命令应显示 0.12.0。

最后一条命令会导入 SDK。如果输出 `0.12.0`，即表示安装完成。

[选做练习：读取四小节和弦谱](score.md#first-chart)

### 遇到问题时

- **找不到文件。** 核对下载包的文件名与安装命令中的路径。
- **无法导入包。** 在安装 Node.js 包的目录执行版本检查；对于 Python，使用安装 wheel 时的同一个 `.venv` 解释器。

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
