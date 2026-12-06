# OSTF 6.0.0 · OSTF SDK 0.1.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/OSTF-6.0.0-SDK-0.1.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/OSTF-6.0.0-SDK-0.1.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/OSTF-6.0.0-SDK-0.1.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](OSTF-6.0.0-SDK-0.1.0.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/OSTF-6.0.0-SDK-0.1.0.md)



Open Song Timeline Format 6.0.0 配对 Core 6.0.0 与 OSTFP Manifest 2.0.0。它包含了第 19 个格式的字面规格 5.4.0 的家庭。产品独立的 TypeScript/JavaScript 和 Python SDK 分别版本。两者都为支持的文件提供分布式阅读、比特保存、资产分辨、编辑、验证和转换。

发行 OSTF 6.0.0 的标准和多功能 SDK 0.1.0。原始保留、资产解决、编辑、转换的响应范围可随时查看。C++ 和 Rust 是源的预览。额外的 DSP 处理、先进的音频编辑、外部发动机协作和实用产品之间的任何OSTF 工具相互操作,都是持续开发的。

<a id="download-and-use--配布物の使い方"></a>
## Download and use · 配件的使用方式

| 素材 | 内容和入口点 |
|---|---|
| `OSTF-6.0.0-specification.zip` | 离线规格、18个方案、领域参考和粘贴基线。提取 ZIP 并打开 `reference/index.html`是的该目录以 URI 和 SHA-256 识别每个图表。 |
| `Open-Song-Timeline-Format-6.0.0-source-d64393976ac7.zip` | 手册、示例、完整来源、测试和C++/Rust预览 `sdk/cpp/` 和 `sdk/rust/`是的开放 `FILE_INDEX.md`是的跑步 `python tools/bootstrap_baseline.py` 扩展包含的 5.4 个参考。 |
| `ostf-sdk-development-0.1.0.tgz` | 面向 Node.js 22 及更高版本的 TypeScript/JavaScript SDK。请在应用目录中使用已下载的文件进行安装。 |
| `ostf_sdk_development-0.1.0-py3-none-any.whl` | Python SDK 为 Python 3.11 或更高版本。从下载的文件安装在虚拟环境中。 |
| `SHA256SUMS.txt` | SHA-256 对上述四个档案的哈希。在一个目录中的文件,运行 `sha256sum -c SHA256SUMS.txt`是的在 PowerShell 中,使用 `Get-FileHash -Algorithm SHA256 <file>` 和这个字符串相比较。 |

```sh
npm install --offline ./ostf-sdk-development-0.1.0.tgz
python -m pip install --no-index ./ostf_sdk_development-0.1.0-py3-none-any.whl
```

GitHub 发布资产是本版的分销渠道. npm 和 PyPI 注册表发布是一个单独的步骤。GitHub 也从标签中创建源档案。查克斯马尼格包含四个名为发布档案。

<a id="provenance--検証範囲"></a>
## Provenance · 验证范围

版本标签 `ostf-v6.0.0` 和 `sdk-v0.1.0` 确定已验证的来源承诺 `d64393976ac76e5874f2ac4789f5e077de8994b3`是的此出版物提交了该承诺的规格和计划。存档的来源内部的准备标签记录了他们的状态。发布的 SDK 包和源 ZIP 保留了准确的比特从准备记录。ZIP 规格包含已验证的离线目录及其文件。

源套件通过了76个TypeScript测试和66个Python测试。隔离的 npm 和轮子安装在 Windows Server 2022, Ubuntu 24.04 和 macOS 15 上进行。C++ 和 Rust 预览通过了 Ubuntu 和 macOS 的检查。SDK 范围记录支持的操作和限制。 [⁇  结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46314573220) · [验证来源](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/d64393976ac76e5874f2ac4789f5e077de8994b3) · [API 参考](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d64393976ac76e5874f2ac4789f5e077de8994b3/sdk/API_REFERENCE.md) · [SDK 范围](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/d64393976ac76e5874f2ac4789f5e077de8994b3/sdk/SCOPE.json)
