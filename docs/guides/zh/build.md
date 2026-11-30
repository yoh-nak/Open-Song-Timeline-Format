# 使用 Codex 或 Claude Code 开发和弦工具

[![English](../../images/nav/lang-en.svg)](../en/build.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/build.md) [![Español](../../images/nav/lang-es.svg)](../es/build.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/build.md)

为了让演奏者找到想练的那一小节，开发一个显示各和弦起止位置的小工具。任选一个编程助手，两条路径使用相同的输入、SDK 和验收条件。

[用 Codex 开发](#codex) · [用 Claude Code 开发](#claude) · [可直接粘贴的任务](#task) · [在自己的终端核对](#check)

## 准备项目

先[安装 SDK](start.md)，再完成[读取四小节和弦谱](score.md#first-chart)的练习，准备输入文件和示例程序。将下面的两份资料也保存到 `ostf-lab` 并命名为 `API_REFERENCE.md` 和 `SCOPE.json`。

[SDK 安装实习](start.md) · [API 参考](../../read/zh/sdk/API_REFERENCE.md) · [SDK 支持范围](../../../sdk/SCOPE.json)

<a name="codex"></a>

## 用 Codex 开发

![在 ostf-lab 中启动 Codex，引用已发布的 API 和 Lite 谱，要求添加每个和弦的结束 Tick。](../../images/onboarding/codex-zh.svg)

在 `ostf-lab` 中打开终端，运行下面的命令，首次使用时按提示登录。输入下方的任务。查看改动时，找到从参数读取文件名，以及由 `start + duration` 计算结束 Tick 的位置。 [Codex CLI 官方安装与启动说明](https://developers.openai.com/codex/cli/)

```sh
codex
```

[可直接粘贴的任务](#task)

<a name="claude"></a>

## 用 Claude Code 开发

![在项目目录启动 Claude Code，扩展读谱工具，然后与更改最后一个和弦的副本比较。](../../images/onboarding/claude-zh.svg)

在 `ostf-lab` 的终端中运行下面的命令，首次按提示登录。粘贴相同任务。检查改动后，可以继续要求“把副本的最后一个 G 换成 Dm，运行同样的命令，展示发生变化的那一行”。 [Claude Code 官方安装与启动说明](https://code.claude.com/docs/en/quickstart)

```sh
claude
```

<a name="task"></a>

## 可直接粘贴的任务

> 请阅读当前目录的 API_REFERENCE.md、SCOPE.json 和 chart 示例。使用已安装的 OSTF SDK 0.6.0，沿用该示例的语言，保留原示例，新建 rehearsal.mjs 或 rehearsal.py。通过参数接收 Lite 1.0.0 文件，用 SDK 展开，按全曲 Tick 逐行打印“[起点,终点) 和弦标签”。沿用 65536 字节、128 个事件的上限。输入只读。对 four-bars.ostfl.json、最后一个 G 改为 Dm 的副本以及无效输入分别运行。报告改动的文件、命令、标准输出和退出码。

<a name="check"></a>

## 在自己的终端核对

运行对应语言的命令。`[起点,终点)` 的右端表示该和弦结束的位置。此谱每四分音符 960 Tick，因此每个 4/4 小节长 3840 Tick。

**Node.js**

```sh
node rehearsal.mjs four-bars.ostfl.json
```

**Python · Windows**

```powershell
.\.venv\Scripts\python.exe rehearsal.py four-bars.ostfl.json
```

**Python · macOS / Linux**

```sh
.venv/bin/python rehearsal.py four-bars.ostfl.json
```

```text
[0,3840) Am
[3840,7680) F
[7680,11520) C
[11520,15360) G
```

<details>
<summary>查看参考改动</summary>

在 rehearsal 副本中，将循环内的输出语句替换为对应语言的这一行。

```js
console.log(`[${chord.start},${chord.start + chord.duration}) ${chord.label}`);
```

```python
print(f"[{chord['start']},{chord['start'] + chord['duration']}) {chord['label']}")
```

</details>

| 输入 | 预期结果 |
| --- | --- |
| 原始四小节 | 输出下方四行，输入字节保持一致。 |
| 将副本中的 `sections[0].chords[3]` 改为 `Dm` | 只有最后一行变为 `[11520,15360) Dm`。 |
| 仅包含 `{}` 的 JSON 文件 | 报告错误并以非零退出码结束。 |

这个读谱工具可以接入第三方 DAW 或插件的和弦视图。若还要处理演奏或音频，可继续选择对应功能的输入契约与试听示例。

[选择功能实现图](start.md#choose) · [试听处理前后对比](workshop.md) · [DAW 与 VST3 开发手册（日语）](../../read/zh/docs/AI_DEVELOPMENT_GUIDE.ja.md)
