<a id="ostf-6-codex開始セット--作成報告"></a>
# OSTF 6 初始开发套件报告

[![English](../../../images/nav/lang-en.svg)](../../en/docs/STARTER_REPORT.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/STARTER_REPORT.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/STARTER_REPORT.md) [![简体中文](../../../images/nav/lang-zh.svg)](STARTER_REPORT.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../STARTER_REPORT.md)



**Starter 0.1.0 · 2026-11-26 · 開發開始**

<a id="完成した範囲"></a>
## 完成的范围

该套件是代码中的OSTF 6.0 规格和 SDK 继续开发的转换式。创建了原始 5.4 分布、6.0 开发拖拉机、实施顺序、TypeScript/Python 的小实源、项目指南、初步和重新启动插图、辅助工具。

6.0 的正式规格,原始的 6.0 图表,完成的 SDK,未发布的 GitHub 存档没有创建。目标版本为 6.0.0,SDK 是独立的 0.1.0-dev.0(Python 表格为 0.1.0.dev0)。

<a id="同梱資料"></a>
## 相同包装文件

| 項目 | 内容 |
|---|---|
| 标准标准 | 5.4.0 正式分配 ZIP,保持原始 6177,555 位元 |
| 5.4 内心 | 89 个文件,现有 19 个计划,全部 44 个计划,日本语 30 章,集成手册,13 个现有案例,旧版资料 |
| 6.0 的设计 | 宪章、建筑、兼容性和转型、兼容性和版管理、11个判断记录 |
| 机械可读的设计指数 | 19 现有家庭的准确斯基马识别人、哈什版、继承意义、判断候选人 |
| SDK | TypeScript 和 Python 的 Bounded ByteSequence, 比特同步性, 范围复制, 局部诊断 |
| 火灾资料 | 模型API参考和17概念API所有未实施、阶段规划 |
| 使用例、验证材料 | 二种语言使用例子、共用字体维克特、后续开发未进行的测试 |
| Codex 資料 | AGENTS.md,Windows启动步骤,初步和重新启动提示,开发计划,进展记录 |
| 援助工具 | 固定 5.4 分布,源 ZIP 创建 |

<a id="最初の実装"></a>
## 第一次实施

用 M0 编制同包标准文件,从 M1 正式规格的 5.4 Core 加载、保存和写出开始。向 OSTFP 的 Manifest 和 Asset 保持前进,扩展到意义测试、限制编辑、Lite 和交换。6.0 所需的更改将同时考虑,并根据原始标准和具体 I/O 决定采纳。

6.0 字符串的单一转换、全语言、全 DSP 和全 AI 功能的一次完成声明、未经确认的 Studio 结构的预测转换不包括在计划中。此分類上一篇: Open Song Timeline Format

<a id="実行したことしていないこと"></a>
## 做过的,做不到的。

經常資料閱讀、作文・來源創作、獲得原始ZIP和收錄檔案的比特識別資訊、檔案列表、檢查和分配ZIP創作。这些是分配物的制作处理。

依赖的包装安装、SDK 构建、型测试、架构验证、单位集成测试、使用案例执行、DSP AI 交换服务执行、Studio 集成、相互操作测试没有进行。bootstrap 工具在此启动文件夹中也未运行。未完成的结果不成功。

SDK 的所有 17 個概念 API 都未實施。目前的源是原始字符串的所有权、身份和范围的一小共同基础,而不是Core 或OSTFP 下载的完成API。

<a id="配布と保存"></a>
## 分配和保存

在 ZIP 中 `OSTF6_Codex_Starter/` 有一个名为Folders。将包含AGENTS.md的文件夹分布为代码的对象。外部的准确文件列表和内容数量 [FILE_INDEX.md](../FILE_INDEX.md) 是的。

標準 5.4 ZIP 為 1 個外部檔案包裝,並在初步準備中將內部 89 個檔案組成。 `reference/ostf-5.4.0/` 以展开。安装的依赖关系和建筑输出不相同。SDK 开发文件的数量不限于 100 个。

SHA256SUMS.txt 将其自己的黑客排除在该分布的 ZIP 中包含的来源的比特识别信息中。在创建新源分布时,在package_source.py 中重新创建。

Git 的初步化、远程连接、Commit Push、GitHub Releases 或 npm/PyPI 没有发布。原始 5.4 以前的存储和 OSTF Studio 没有更改。

<a id="利用先"></a>
## 使用先

开始:[START_HERE.ja.md](../START_HERE.ja.md)

第一個指示:[START_CODEX.ja.txt](../../../../prompts/START_CODEX.ja.txt)

發展計劃:[DEVELOPMENT_PLAN.ja.md](DEVELOPMENT_PLAN.ja.md)

进展:[STATUS.json](../../../../STATUS.json)・[SDK 功能目录](../../../../sdk/features/README.zh.md)
