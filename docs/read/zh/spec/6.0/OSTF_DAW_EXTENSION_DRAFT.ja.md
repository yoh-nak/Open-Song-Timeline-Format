# DAW 扩展的 OSTF 互操作

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

**开发草案阅读指南。** 歌声乐器、音频效果器或 Max for Live 设备可以导入文件、读取宿主工程的授权范围、跟踪已确认的修订或提出编辑。这些能力按需协商。实时同步和编辑提案需要读取能力。扩展可仅使用所需能力，无须声明符合 OSTF Tools 编辑配置。

<a id="external-session"></a>

在没有 OSTF 集成的 DAW 中，扩展可以独立打开或保存外部 OSTF 文件。不同产品要实时共享修改，须显式加入同一会话管理器，并实现兼容的连接。管理器负责提交修改、通知获准的参与者并防止覆盖外部修改。在此模式下，DAW 工程和共享 OSTF 文件分别保存。 [外部文件与共享会话草案](../../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md#external-session)

TypeScript/JavaScript 与 Python SDK 已提供进程内会话管理器，支持按权限读取、按修订提交、撤销与重做、条件保存。示例使用第二个 SQLite 连接模拟并验证保存冲突。跨产品通信与实际 DAW 插件连接仍待实现。 [实现与示例](../../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

| 操作 | 结果 |
| --- | --- |
| 导入文件 | 在扩展中使用本地数据。通过显式导出共享修改。 |
| 读取或跟踪工程 | 使用绑定到指定修订的授权视图。支持同步时，在确认、撤销或重做后刷新。 |
| 提出编辑 | DAW 检查具体工程、基准修订、权限和操作。用户明确应用后，由 DAW 整体提交、保存并管理撤销。 |

歌声乐器为每个声部选择唯一的音符触发来源，并把声音输出到混音器。效果器使用宿主的音频和获准读取的速度、曲式段落等数据。两者均在实时音频处理路径之外准备数据。正常音频输出不会改写已保存的工程。安装 VST3 或共享 JSON 本身无法保证实时连接。草案定义运行行为，具体的连接方式与独立实现之间的互操作仍待验证。

读取与同步配置第 1 修订版定义了授权范围、源 Tick 区间、响应大小限制、绑定修订的视图以及权限撤销。参考示例将歌词交给歌声乐器，将段落时长交给效果器，并验证两者在宿主编辑和撤销后都能刷新。 [完整日语草案及流程图](../../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) · [参考示例](../../../../../examples/sdk/daw-extensions/README.md)

JavaScript 进程间通信示例将编辑器和效果器分别放在不同进程中。曲名修改后，效果器只刷新段落时间信息。重新打开会话时需要新订阅。 [流程图和示例](../../../../../examples/sdk/daw-extensions/README.md#connect-independent-participants)

参与者保持连接时，管理器可以更换该通信通道的授权。撤销操作后，参与者会丢弃旧订阅的延迟响应，只刷新新授权的段落视图。 [权限切换流程图](../../../../../examples/sdk/daw-extensions/README.md#replace-the-read-and-edit-grant)

新的管理进程从 SQLite 打开乐曲数据，恢复已保存的字节，并开始新的修订序列。未保存的编辑及旧订阅属于原会话。 [重启流程图和示例](../../../../../examples/sdk/daw-extensions/README.md#reopen-a-saved-score-after-restarting-the-manager)

SQLite 示例通过检查存储修订来检测保存冲突，即使其他管理进程恢复了相同字节也能检测。保存失败时，本地编辑仍会保留。 [保存冲突流程图和示例](../../../../../examples/sdk/daw-extensions/README.md#detect-a-save-conflict-between-managers)

SQLite 适配器可在同一事务中保存乐曲数据与特定操作的回执。如果响应丢失，管理器可读取回执来确认哪次操作已提交。 [保存响应丢失流程图](../../../../../examples/sdk/daw-extensions/README.md#confirm-a-save-when-the-reply-is-lost)

JavaScript 和 Python 参考进程打开同一个 SQLite 文件，并读取彼此保存的回执。 [跨语言示例](../../../../../examples/sdk/daw-extensions/README.md#read-receipts-across-javascript-and-python)

会话没有未保存的更改时，管理器可从同一存储显式重新加载经过验证的乐曲。乐曲内容改变时，现有订阅者会收到新修订，撤销和重做历史将重置。 [重新加载流程图](../../../../../examples/sdk/daw-extensions/README.md#reload-an-externally-saved-score)

管理器可在保存前记录操作 ID、基准修订和确切的字节标识。重启后可凭这些记录确认原始操作，日志中无需保留乐曲数据的字节。 [保存中断流程图](../../../../../examples/sdk/daw-extensions/README.md#recover-a-save-after-the-manager-stops)
