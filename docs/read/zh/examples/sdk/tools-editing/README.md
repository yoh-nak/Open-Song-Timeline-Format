<a id="compare-ostf-tools-edits-in-two-hosts"></a>
# 比较 OSTF 工具编辑器在两个主机

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/tools-editing/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/tools-editing/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/tools-editing/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../examples/sdk/tools-editing/README.md)



JavaScript 和 Python 样品运行相同的测试工具。每个主机从相同的分数和选择中构建自己的请求,通过其SDK验证回复,执行编辑,重新打开保存的文件,并与 Undo 恢复原始字符串。选择以逆点击顺序到达,每个主机重建保存的Clip顺序。

```mermaid
flowchart LR
  js["Node.js host"] --> request["Revision 1 JSON request"]
  py["Python host"] --> request
  request --> tool["One test tool"]
  tool --> reply["Proposal"]
  reply --> result["Commit → reopen → Undo in both hosts"]
```

从存储库根,使用其文档的本地构建前提条件创建 TypeScript SDK 并运行比较。Python 主机在此支票中输入 SDK 来源。

```sh
npm --prefix sdk/typescript run build
python examples/sdk/tools-editing/check.py
```

| Operation | 重新开放后检查结果 |
|---|---|
| Velocity | 首先选择的笔记从 100 到 90 变化;所有其他字段和笔记都保留。 |
| Split | 在 Score Tick 30720 的 Clip 中,一分数变成 0 和 960 的 2 个 Clip 相关分数,并且有一个差距。原始 ID 留在第一笔记中。每个主持人将另一个ID分配给第二个。 |
| Scale | 该工具将 Am 字符串交叉到选项中,并在所选择范围中添加一个 A 小规模。 `[480, 960)`. |

比较检查每个结果与预期的分数数据。它比较请求和提议 JSON 值,验证 Manifest 插件,检查字节准确的 Undo 以及在两种文件格式中进行失败或拒绝的编辑。工作发生在临时副本的 [demo](../../../../../../examples/6.0/a-path-into-the-chorus.ostf)是的测试通过排除语法参考来产生一个单纯的分数输入。

在移动运行中,测试工具作为标准输入和输出的子过程运行。两家移动主机使用单写的存储,并在承诺进行拒绝之前注入竞争对手审查。真正的 DAW 必须将相同的交易与其自己的原子存储和 UI Undo 联系起来。Runtime 音频在比较之外。

<a id="run-the-windows-vst3-comparison"></a>
## 运行 Windows VST3 比较

使用现有的 LLVM-MinGW,VST3 SDK 标题根和 jsoncons 1.5.0 包括根。设置 `$vstSdk` 和 `$jsoncons` 其中包括路径。首先要创建 TypeScript SDK。

```powershell
New-Item -ItemType Directory -Force artifacts/tools-vst3-profile | Out-Null
clang++ -std=c++17 -O2 -static -shared -DOSTF_TOOLS_PROFILE_FIXTURE -I sdk/cpp/include -isystem $vstSdk -isystem $jsoncons sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/tools-vst3-profile/editing-profile.vst3
clang++ -std=c++17 -O2 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/tools-vst3-profile/probe.exe
python examples/sdk/tools-editing/check.py --vst3 artifacts/tools-vst3-profile/probe.exe artifacts/tools-vst3-profile/editing-profile.vst3
```

加载器打开了内置模块,并召唤了常见的提议界面。对于每个操作和文件格式,比较检查一个成功的编辑,一个停车前的修订,一个冲突的编辑之前的 Undo,一个下降和一个不提供的主机功能。Python 主机在承诺和 Undo 后重新打开 SQLite 数据库。检查员检查存储的审查,并确认未相关项目正在保存。JavaScript 主机使用文件更换。

[OSTF 工具编辑个人资料](../../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
