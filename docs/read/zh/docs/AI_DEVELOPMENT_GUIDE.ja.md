<a id="ai開発ツールでostf対応dawostf-toolsを作る"></a>
# 使用编程助手开发 DAW 和 OSTF Tools

[![English](../../../images/nav/lang-en.svg)](../../en/docs/AI_DEVELOPMENT_GUIDE.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/AI_DEVELOPMENT_GUIDE.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/AI_DEVELOPMENT_GUIDE.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](AI_DEVELOPMENT_GUIDE.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../AI_DEVELOPMENT_GUIDE.ja.md)



它是与Codex和Claude Code等一起开发的输入。DAW 和工具开发的例子,请参见相同的 OSTF 存储库的规格、SDK、样品和兼容性测试。OSTF Tools 主机和插件代码也由此存储库的 SDK 管理。

**OSTF 6.0.0／SDK 0.1.0** 它可以从GitHub发布。首先,打开4bar的分数,并检查您使用的API和输出。 [图像与安装程序](../../../guides/zh/start.md) · [使用Codex和Claude Code](../../../guides/zh/build.md)

<a id="1-作りたいものを選ぶ"></a>
## 1、选择你想做的事情

| 目的 | 首先要做的事情 | 第一次检查 |
|---|---|---|
| OSTF 兼容 DAW 编辑器 | 打开核心,显示PPQ、Track和Note。接下来,阅读OSTFP的Score和本地资产。 | 固定 5.4.0 例子打开。在未编辑时保存时,确保原始工作符合。 |
| OSTF Tools 主持人 | 查看 VST3 的共同 IID,并进行谈判,以便为选项笔记进行速度操作。 | 检测响应工具,除必要功能不足时外,检查所接受的变更。 |
| OSTF Tools 插件 | SDK 的 C++ 试用例将返回选项笔记中的 velocity 提议。 | 在最小的 Windows 主机中尝试查找和提议,并确保保存后未选择的笔记不会改变。 |

DAW 的音频发动机、播放、屏幕、Undo 等在应用程序侧实施。OSTF SDK 的使用范围包括文件的阅读和检查,编辑候选人的准备,主机和工具的合同。 [SDK 接收范围](SDK_COVERAGE_PLAN.md) · [OSTF 工具](../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

<a id="2-ソースから始める"></a>
## 2、从源头开始。

1. 使用 AI 开发工具打开工作对象的存储库,并查看该项目的指南和使用OSTF 的重新视图。
2. 在 SDK 开发者手册的步骤中,准备 TypeScript 或 Python 并运行 Core 阅读例子。如果您正在创建 VST3,请按照 C++ 步骤构建匿名模块和最小主机。
3. 将执行的命令、SDK 版本、对象文件格式和确认结果留在创作记录中。

[SDK开发者手册](../sdk/DEVELOPER_GUIDE.ja.md) · [SDK 样品](../../../../examples/sdk) · [C++ VST3的构建和测试](../sdk/cpp/README.md)

<a id="3-ai開発ツールに渡す作業依頼の例"></a>
## 3、AI开发工具的要求

首先,通过目标、输入文件和合并条件,实现和验证范围更容易匹配。请将下列文本调整到目标项目。

<a id="dawエディターの場合"></a>
### 对于 DAW 编辑

> 查看您所使用的OSTF 版本和 SDK 命令,并阅读对项目的指南、OSTF 响应范围和 SDK API 参考。首先,打开固定 5.4.0 核心,然后显示 PPQ、Track 和 Notes。接下来,请从OSTFP中显示评分,并检查对本地资产的参考。阅读和未编辑保存,请记录您使用的样品和SHA-256接收结果。

<a id="ostf-toolsの場合"></a>
### 在 OSTF 工具中

> 请阅读 OSTF Tools 草案和 C++ SDK 的匿名 VST 3 例。请在选项笔记中的速度中添加 10 并创建一个工具,以127 设置顶限。保持速度未设置的笔记,并将仅变值的笔记纳入明确的提示中。请在最小主机中确认您的 IID 发现和提议,然后在主机侧检查原值和选择,然后保存。重新下载后,请确保选外笔记的值相同。

上面的速度处理是教学材料的行为。修正、永久化和Undo由主持人负责。 [SDK API 参考](../sdk/API_REFERENCE.md)

<a id="実装を試す"></a>
## 试着实施。

使用 Codex 或 Claude Code,您可以创建一个工具,从相同的 Lite 字符串中显示和音的开始和结束Tick。练习中有请求文、原点得分、修改复制、错误输入的3个案例和预期结果。 [AI开发的图形实践](../../../guides/zh/build.md) · [其它目的的实施和验证](../../../guides/zh/start.md#choose)
