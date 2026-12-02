# DAW 扩展的 OSTF 互操作

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

**开发草案阅读指南。** 歌声乐器、音频效果器或 Max for Live 设备可以导入文件、读取宿主工程的授权范围、跟踪已确认的修订或提出编辑。这些能力按需协商。实时同步和编辑提案需要读取能力。扩展可仅使用所需能力，无须声明符合 OSTF Tools 编辑配置。

| 操作 | 结果 |
| --- | --- |
| 导入文件 | 在扩展中使用本地数据。通过显式导出共享修改。 |
| 读取或跟踪工程 | 使用绑定到指定修订的授权视图。支持同步时，在确认、撤销或重做后刷新。 |
| 提出编辑 | DAW 检查具体工程、基准修订、权限和操作。用户明确应用后，由 DAW 整体提交、保存并管理撤销。 |

歌声乐器为每个声部选择唯一的音符触发来源，并把声音输出到混音器。效果器使用宿主的音频和获准读取的速度、曲式段落等数据。两者均在实时音频处理路径之外准备数据。正常音频输出不会改写已保存的工程。安装 VST3 或共享 JSON 本身无法保证实时连接。草案定义运行行为，具体的连接方式与独立实现之间的互操作仍待验证。

[完整日语草案及流程图](../../../../../spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)
