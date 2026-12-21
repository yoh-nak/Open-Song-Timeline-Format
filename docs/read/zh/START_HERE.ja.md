<a id="ostf-60をcodexで開始する手順"></a>
# 开始 OSTF 开发

[![English](../../images/nav/lang-en.svg)](../en/START_HERE.ja.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/START_HERE.ja.md) [![Español](../../images/nav/lang-es.svg)](../es/START_HERE.ja.md) [![简体中文](../../images/nav/lang-zh.svg)](START_HERE.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../START_HERE.ja.md)



这个记录。 `develop` 在 6.0 标准和 SDK 开发。第一次阅读的人[標準本文](spec/6.0/SPECIFICATION.md)、[SDK 插入图像](../../guides/zh/start.md)・[AI 使用的开发实习](../../guides/zh/build.md)、[SDK 功能目录](../../../sdk/features/README.zh.md)请打开。下面是初步启动初步启动的步骤。

<a id="1-zipを展開する"></a>
## 1。将ZIP部署。

在Windows的Explorer,我收到了 `OSTF6_Codex_Starter_0.1.0.zip` 把“一切都展开”。

發展後,`AGENTS.md`、`README.md`、`START_HERE.ja.md`、`sdk`、`spec` 它直接进来。 **OSTF6_Codex_Starter** 请将文件夹转向开发目标。内在 `baseline` 请不要只针对 ZIP 打开的虚拟文件夹。

使用方的应用程序与另一个文件夹开发。

<a id="2-codexの作業対象にする"></a>
## 二、以 Codex 为目的。

在使用的代码中,您将打开上述文件夹作为本地项目/工作对象。屏幕上的按钮名称因使用的客户端而异。

从一开始就没有GitHub连接。如果你把它放在已经创建的存储库的克隆上,请检查与现有文件的差异,并将其插入到现有文件中。 `.git` 请不要替换用户的工作。

此套件不包含验证信息、个人环境设置、模型指定、拒绝批准设置、更改执行权限的设置。

<a id="3-最初の指示文を貼り付ける"></a>
## 3、把第一条指示写下来。

[首頁 / 開始 / CODEX.ja.txt](../../../prompts/START_CODEX.ja.txt) 将全文插入代码并运行。

此指南不只是阅读文件并返回计划,而且可以继续前进到第一次SDK实施。用户添加的条件、开发环境的限制和当前指南仍然优先。

指南包含下一个初步准备。

```powershell
python tools/bootstrap_baseline.py
```

在Windows `python` 如果你不使用Python,那么 `py -3 tools/bootstrap_baseline.py` 但同样的处理。macOS/Linux 以环境为基础 `python3` 我用它。该工具是Python 3.11 或更高版本的本地部署处理,无法从网络中获得标准。

標準資料 `reference/ostf-5.4.0/` 它将扩展。如果相同的文件已经存在,则将重复使用,如果内容不同,则将停止不上写。这是一个处理,以免错误参考元,而不是OSTF的操作验证。

<a id="4-最初に進める開発"></a>
## 四、先进发展

第一個目標是使用 5.4 的正式規格的閱讀、保存和寫出。

- 阅读核心文档,并保留原始数据,包括不符合的内容。
- 将 OSTFP 的组成和资产列入明确的上限范围。
- 未改變的資料的原始字符,不失去。
- 回应范围之外,参考失去、资产不足等与成功区分而返回。
- 使用 TypeScript 和 Python 可以实现相同输入的含义和故障条件。

在这个阶段,你不需要一次创建音频合成,DSP,直到完整的乐观转换。详细的顺序 [發展計劃](docs/DEVELOPMENT_PLAN.ja.md) 是的。

<a id="5-開発を再開するとき"></a>
## 5、重新开始发展时

[标签 / 回复_CODEX.ja.txt](../../../prompts/RESUME_CODEX.ja.txt) 说明如何恢复工作。SDK 当前支持状态在 [SDK 功能目录](../../../sdk/features/README.zh.md) 随支持情况变化更新。恢复工作时以文件和实际改动为依据。

<a id="6-規格とsdkの番号"></a>
## 6、标准和SDK号码

| 目标 | 初步状态 |
|---|---|
| 继承人的标准 | OSTF 5.4.0 |
| 目标标准 | OSTF 6.0.0 开发拖拉机 |
| 这个开始设置 | 0.1.0 |
| TypeScript SDK 编辑 | 0.1.0-dev.0 |
| Python SDK 编辑 | 0.1.0.dev0(在Python格式中标记相同的开发版) |

6.0 的正式文件识别器和个人资料号尚未发布。SDK 修正不需要升级标准号码。

<a id="7-githubへ配置する場合"></a>
## 7。如果您在 GitHub 中使用

作为持续发展 `Open-Song-Timeline-Format` 可以使用无号码的存储器。现有 5.4 记录将留在历史上。SDK 是 `sdk/` 放置在它开始,需要后可以分离到另一个存储库。

在源管理中,将此文件夹的内容放在部署状态下。您也可以将交付的ZIP作为一个附件发布。接下来的分配后,ZIP `tools/package_source.py` 你可以创造。

```powershell
python tools/package_source.py
```

出力先 `artifacts/` 是的。这个命令只包装源,不会发送到GitHub,创建标签,并将其发布到npm/PyPI。當正式公開時,請指定該資料庫和將公開的版本,並向Codex尋求。

<a id="8-検証の扱い"></a>
## 8、对待检查

此套件创建时,SDK的构建测试、类型测试、DSP执行、AI执行没有。SDK 中的命令和测试例子被记录用于后续开发。

在后续开发中,按照当时的用户指示进行验证。如果有指示不检查,请记录错过的范围,不要写作已测试。标准的公开可用性和SDK的实施和验证状态分别记录。
