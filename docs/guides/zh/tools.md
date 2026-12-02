# OSTF Tools 如何工作

[![English](../../images/nav/lang-en.svg)](../en/tools.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/tools.md) [![Español](../../images/nav/lang-es.svg)](../es/tools.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/tools.md)

以一项编辑为例，从发现工具追踪到保存、撤销与同步。工具 A 添加 A 小调音阶。工具 B 继续显示原选区的音符，同时在后台读取新和声。

[在未集成 OSTF 的 DAW 中打开、共享和保存 OSTF](external-ostf.md)

<a id="discovery"></a>

## DAW 确定可以提供哪些编辑

![DAW 确定可以提供哪些编辑](../../images/tools/zh/discovery.svg)

加载 VST3 后，DAW 在当前组件实例中查询 OSTF Tools 的共享 IID。描述符列出修订号、操作、目标和必需的宿主能力。音阶编辑需要和声选区，且宿主必须能提交编辑和执行撤销。读取乐曲和托管 Tools 分别有各自的支持要求。

<a id="transaction"></a>

## DAW 验证提案并应用到工程

![DAW 验证提案并应用到工程](../../images/tools/zh/transaction.svg)

在 `[480, 960)` 添加音阶时，DAW 会传入原始乐曲的 PPQ、目标范围，以及与范围相交的和弦和音阶。工具返回新增提案。DAW 核对项目、修订、范围和引用后一次提交。过期提案和超出选区的更改会被拒绝。保存和撤销由 DAW 管理。

<a id="sync"></a>

## 另一个窗口中的工具刷新后台数据

![另一个窗口中的工具刷新后台数据](../../images/tools/zh/sync.svg)

支持 Project Sync 的 DAW 在内存中提交后，向同一工程的所有订阅工具通知修订号。即使工具 B 的界面不显示和声，也会更新获准读取的后台和声数据。通知只带修订号，工具另行读取数据。撤销产生修订 43 后，迟到的修订 42 响应会被丢弃。

断开连接或等待新视图时，工具不能提交基于旧后台数据的编辑。

<a id="transport"></a>

## VST3 接口交换什么

![VST3 接口交换什么](../../images/tools/zh/transport.svg)

共享编辑 JSON 包含修订、操作、目标和输入。VST3 提案接口先查询响应大小，再复制同一请求的响应。DAW 验证结果。同步使用单独的实验接口。通知返回后，工具获取获准的不可变视图。实时演奏事件走另一条路径。

图中的编辑请求使用以下 JSON。

```json
{
  "revision": 1,
  "operation": "edit-scale",
  "target": "harmony-range",
  "input": {
    "ppq": 960,
    "startTick": 480,
    "endTick": 960,
    "chords": [
      {
        "id": "chord.1",
        "start": 0,
        "duration": 3840,
        "label": "Am"
      }
    ],
    "scales": []
  }
}
```

同步时，DAW 通过 `IProjectSyncTool.projectChanged` 通知修订。工具通过 `IProjectSyncSource.capture` 获取该修订或更新的视图。大型视图可用 `IProjectSyncView.copy` 分块读取，各块来自同一快照。

<a id="storage"></a>

## 保存后可以重新读取什么

![保存后可以重新读取什么](../../images/tools/zh/storage.svg)

已接受的音阶保存在 Core 的 `harmony.scales[]`，力度编辑更新目标音符的 `velocity`。保存 OSTFP 时，DAW 更新 Manifest 和受影响的绑定。Production Session 可以保留受支持的工具配置与状态。其他 DAW 即使未安装原工具，也能读取自身支持的已保存 Core 字段。

## 当前覆盖范围与实现资料

编辑配置要求力度调整、音符拆分和音阶添加。参考宿主验证了保存、重新打开和撤销。Windows VST3 测试验证了发现、提案及两个实例间的同步。第三方 DAW 集成、插件包扫描和通用实时演奏处理具有独立的验证范围。

[编辑配置](../../read/zh/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) · [Project Sync 规范](../../read/zh/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) · [复现 VST3 测试](../../read/zh/examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) · [C++ 接口](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp)
