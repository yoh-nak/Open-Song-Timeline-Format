<a id="c--preview--discover-tools-and-propose-edits"></a>
# C++（预览） · 发现工具并提出编辑建议

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/tools.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](tools.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/cpp/tools.md)



发现工具并提出编辑建议

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [discovery_iid](#discovery_iid) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [DiscoveryStage](#discoverystage) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [INoteSplitProposal](#inotesplitproposal) | 请 VST3 工具为选中音符提出拆分方案。 | 发送音符拆分请求，宿主接收包含各次起音区间的提案。 |
| [IScaleProposal](#iscaleproposal) | 请 VST3 工具为和弦进行提出合适的音阶。 | 获得针对宿主所提供和声区间的音阶提案。 |
| [IToolDiscovery](#itooldiscovery) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [IToolProposal](#itoolproposal) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [IVelocityProposal](#ivelocityproposal) | 请 VST3 工具为选中音符提出力度修改。 | 取得力度提案，由宿主在保存前检查。 |
| [max_description_bytes](#max_description_bytes) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [note_split_proposal_iid](#note_split_proposal_iid) | 请 VST3 工具为选中音符提出拆分方案。 | 发送音符拆分请求，宿主接收包含各次起音区间的提案。 |
| [readNoteSplitProposal](#readnotesplitproposal) | 请 VST3 工具为选中音符提出拆分方案。 | 发送音符拆分请求，宿主接收包含各次起音区间的提案。 |
| [readScaleProposal](#readscaleproposal) | 请 VST3 工具为和弦进行提出合适的音阶。 | 获得针对宿主所提供和声区间的音阶提案。 |
| [readToolDescription](#readtooldescription) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [readToolProposal](#readtoolproposal) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [readVelocityProposal](#readvelocityproposal) | 请 VST3 工具为选中音符提出力度修改。 | 取得力度提案，由宿主在保存前检查。 |
| [scale_proposal_iid](#scale_proposal_iid) | 请 VST3 工具为和弦进行提出合适的音阶。 | 获得针对宿主所提供和声区间的音阶提案。 |
| [tool_proposal_iid](#tool_proposal_iid) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [velocity_proposal_iid](#velocity_proposal_iid) | 请 VST3 工具为选中音符提出力度修改。 | 取得力度提案，由宿主在保存前检查。 |
| [writeToolDescription](#writetooldescription) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |

## discovery_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#discovery_iid) · [JA](../../../../ja/sdk/reference/cpp/tools.md#discovery_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#discovery_iid)

**使用场景**　通过公共接口 ID 发现支持 OSTF 的工具。

**可以获得什么**　获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
inline constexpr Steinberg::TUID discovery_iid = INLINE_UID(0x20FDA269, 0x4A5644E5, 0x97495EF6, 0x91965433)
~~~

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L13)

## DiscoveryStage

[EN](../../../../en/sdk/reference/cpp/tools.md#discoverystage) · [JA](../../../../ja/sdk/reference/cpp/tools.md#discoverystage) · [ES](../../../../es/sdk/reference/cpp/tools.md#discoverystage)

**使用场景**　通过公共接口 ID 发现支持 OSTF 的工具。

**可以获得什么**　获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
enum class DiscoveryStage
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `queryInterface` | — |
| `descriptionSize` | — |
| `descriptionCopy` | — |

**使用的** [readToolDescription](tools.md#readtooldescription)

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L132)

## INoteSplitProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#inotesplitproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#inotesplitproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#inotesplitproposal)

**使用场景**　请 VST3 工具为选中音符提出拆分方案。

**可以获得什么**　发送音符拆分请求，宿主接收包含各次起音区间的提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
class INoteSplitProposal : public Steinberg::FUnknown
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getNoteSplitProposal( const char* selection, Steinberg::uint32 selectionSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | 将您所选择的笔记分为哪个点,或者获得插件提议。 在 Score 字符串中选择的笔记间隔的控制线请求。 |

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L49)

## IScaleProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#iscaleproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#iscaleproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#iscaleproposal)

**使用场景**　请 VST3 工具为和弦进行提出合适的音阶。

**可以获得什么**　获得针对宿主所提供和声区间的音阶提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
class IScaleProposal : public Steinberg::FUnknown
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getScaleProposal( const char* context, Steinberg::uint32 contextSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | 获得插件为 Harmony 区域提供的扩展尺寸。 控制三条请求。主机提供一个有限的和谐背景。 |

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L41) · [操作约定](../../API_REFERENCE.md#note-split-editing)

## IToolDiscovery

[EN](../../../../en/sdk/reference/cpp/tools.md#itooldiscovery) · [JA](../../../../ja/sdk/reference/cpp/tools.md#itooldiscovery) · [ES](../../../../es/sdk/reference/cpp/tools.md#itooldiscovery)

**使用场景**　通过公共接口 ID 发现支持 OSTF 的工具。

**可以获得什么**　获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
class IToolDiscovery : public Steinberg::FUnknown
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getToolDescription( char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* written_or_required) = 0` | 决定如何在主机上阅读和显示工具发布的功能和相关版本。 控制三条通话一个零容量的泡沫需要尺寸。该工具在写_or_required 中报告没有终端的比特长度。 |

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L25) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## IToolProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#itoolproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#itoolproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#itoolproposal)

**使用场景**　使用同一约定向不同工具请求编辑提案。

**可以获得什么**　将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
class IToolProposal : public Steinberg::FUnknown
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getProposal( const char* request, Steinberg::uint32 requestSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | 收取合意操作的编辑草案,并将其交给主持人检查。 共享控制线运输。适配器验证 JSON 请求。 |

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L57)

## IVelocityProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#ivelocityproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#ivelocityproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#ivelocityproposal)

**使用场景**　请 VST3 工具为选中音符提出力度修改。

**可以获得什么**　取得力度提案，由宿主在保存前检查。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
class IVelocityProposal : public Steinberg::FUnknown
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getVelocityProposal( const char* selection, Steinberg::uint32 selectionSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | 关于您选择的笔记的强度,请获得插件提出的变更。 控制线,纯要求。重复相同的输入,以便大小和复制。 |

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L33)

## max_description_bytes

[EN](../../../../en/sdk/reference/cpp/tools.md#max_description_bytes) · [JA](../../../../ja/sdk/reference/cpp/tools.md#max_description_bytes) · [ES](../../../../es/sdk/reference/cpp/tools.md#max_description_bytes)

**使用场景**　通过公共接口 ID 发现支持 OSTF 的工具。

**可以获得什么**　获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
inline constexpr Steinberg::uint32 max_description_bytes = 65536
~~~

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L23)

## note_split_proposal_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#note_split_proposal_iid) · [JA](../../../../ja/sdk/reference/cpp/tools.md#note_split_proposal_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#note_split_proposal_iid)

**使用场景**　请 VST3 工具为选中音符提出拆分方案。

**可以获得什么**　发送音符拆分请求，宿主接收包含各次起音区间的提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
inline constexpr Steinberg::TUID note_split_proposal_iid = INLINE_UID(0xC05C4ED0, 0x50BE4BC6, 0x88BBB72A, 0x6FE8DAD0)
~~~

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L19)

## readNoteSplitProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#readnotesplitproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#readnotesplitproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#readnotesplitproposal)

**使用场景**　请 VST3 工具为选中音符提出拆分方案。

**可以获得什么**　发送音符拆分请求，宿主接收包含各次起音区间的提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
inline Steinberg::tresult readNoteSplitProposal(Steinberg::FUnknown& component, std::string_view selection, std::string& proposal)
~~~

**返回值** `Steinberg::tresult`

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L113) · [调用示例](../../../../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L255)

## readScaleProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#readscaleproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#readscaleproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#readscaleproposal)

**使用场景**　请 VST3 工具为和弦进行提出合适的音阶。

**可以获得什么**　获得针对宿主所提供和声区间的音阶提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
inline Steinberg::tresult readScaleProposal(Steinberg::FUnknown& component, std::string_view context, std::string& proposal)
~~~

**返回值** `Steinberg::tresult`

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L107) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L249)

## readToolDescription

[EN](../../../../en/sdk/reference/cpp/tools.md#readtooldescription) · [JA](../../../../ja/sdk/reference/cpp/tools.md#readtooldescription) · [ES](../../../../es/sdk/reference/cpp/tools.md#readtooldescription)

**使用场景**　通过公共接口 ID 发现支持 OSTF 的工具。

**可以获得什么**　获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

阅读一个组件的发现描述。呼叫者仍然证实JSON声明。

~~~cpp
inline Steinberg::tresult readToolDescription(Steinberg::FUnknown& component, std::string& description, DiscoveryStage* stage = nullptr)
~~~

**返回值** `Steinberg::tresult`

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L135) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [调用示例](../../../../../../sdk/cpp/tests/tools_vst3_discovery.cpp#L86)

## readToolProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#readtoolproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#readtoolproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#readtoolproposal)

**使用场景**　使用同一约定向不同工具请求编辑提案。

**可以获得什么**　将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
inline Steinberg::tresult readToolProposal(Steinberg::FUnknown& component, std::string_view request, std::string& proposal)
~~~

**返回值** `Steinberg::tresult`

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L95) · [操作约定](../../API_REFERENCE.md#共通のツール提案要求) · [调用示例](../../../../../../sdk/cpp/tests/tools_project_sync_vst3.cpp#L143)

## readVelocityProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#readvelocityproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#readvelocityproposal) · [ES](../../../../es/sdk/reference/cpp/tools.md#readvelocityproposal)

**使用场景**　请 VST3 工具为选中音符提出力度修改。

**可以获得什么**　取得力度提案，由宿主在保存前检查。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
inline Steinberg::tresult readVelocityProposal(Steinberg::FUnknown& component, std::string_view selection, std::string& proposal)
~~~

**返回值** `Steinberg::tresult`

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L101) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L270)

## scale_proposal_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#scale_proposal_iid) · [JA](../../../../ja/sdk/reference/cpp/tools.md#scale_proposal_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#scale_proposal_iid)

**使用场景**　请 VST3 工具为和弦进行提出合适的音阶。

**可以获得什么**　获得针对宿主所提供和声区间的音阶提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
inline constexpr Steinberg::TUID scale_proposal_iid = INLINE_UID(0xB0C2B047, 0x58984963, 0xB3F84338, 0xBD236222)
~~~

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L17)

## tool_proposal_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#tool_proposal_iid) · [JA](../../../../ja/sdk/reference/cpp/tools.md#tool_proposal_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#tool_proposal_iid)

**使用场景**　使用同一约定向不同工具请求编辑提案。

**可以获得什么**　将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
inline constexpr Steinberg::TUID tool_proposal_iid = INLINE_UID(0x3F0C1B63, 0x0C314662, 0x8D38F14A, 0xFC3E2453)
~~~

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L21)

## velocity_proposal_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#velocity_proposal_iid) · [JA](../../../../ja/sdk/reference/cpp/tools.md#velocity_proposal_iid) · [ES](../../../../es/sdk/reference/cpp/tools.md#velocity_proposal_iid)

**使用场景**　请 VST3 工具为选中音符提出力度修改。

**可以获得什么**　取得力度提案，由宿主在保存前检查。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
inline constexpr Steinberg::TUID velocity_proposal_iid = INLINE_UID(0x78219BE3, 0xBD454255, 0x8BA1A3C4, 0x39356FC8)
~~~

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L15)

## writeToolDescription

[EN](../../../../en/sdk/reference/cpp/tools.md#writetooldescription) · [JA](../../../../ja/sdk/reference/cpp/tools.md#writetooldescription) · [ES](../../../../es/sdk/reference/cpp/tools.md#writetooldescription)

**使用场景**　通过公共接口 ID 发现支持 OSTF 的工具。

**可以获得什么**　获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

提供稳定的 UTF-8 声明,由插件编制。

~~~cpp
inline Steinberg::tresult writeToolDescription(std::string_view declaration, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) noexcept
~~~

**返回值** `Steinberg::tresult`

[声明](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L120) · [调用示例](../../../../../../sdk/cpp/tests/tools_vst3_discovery.cpp#L66)
