<a id="c--preview--retain-bytes-and-inspect-diagnostics"></a>
# C++（预览） · 保留原始字节并查看诊断

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/cpp/bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](bytes.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/cpp/bytes.md)



保留原始字节并查看诊断

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [ArtifactIdentity](#artifactidentity) | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 |
| [ByteError](#byteerror) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |
| [ByteSequence](#bytesequence) | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 |
| [IProjectSyncSource](#iprojectsyncsource) | 我想从 VST 3 工具中获取最新的允许视图 | 获得指定修改以上的阅读专用视图。 |
| [IProjectSyncTool](#iprojectsynctool) | 我想将订阅连接到 VST 3 工具,并通知修改。 | 可以连接或解除阅读源,并在确认后通知修改。 |
| [IProjectSyncView](#iprojectsyncview) | 我想把大同期视图分成几次阅读。 | 从同一修正的视图中查看字段范围。 |
| [project_sync_source_iid](#project_sync_source_iid) | 我想看到订阅的界面。 | 获取阅读专用SnapShot获得的试用作用ID。 |
| [project_sync_tool_iid](#project_sync_tool_iid) | 我想在VST3的实例中找到同步响应。 | 获取使用同期界面视图的试用作用ID。 |
| [project_sync_view_iid](#project_sync_view_iid) | 我想看到修正的视图界面。 | 获取试用身份证,以阅读视图的长度和范围。 |

## ArtifactIdentity

[EN](../../../../en/sdk/reference/cpp/bytes.md#artifactidentity) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#artifactidentity) · [ES](../../../../es/sdk/reference/cpp/bytes.md#artifactidentity)

**使用场景**　核对保存或传输后的字节与原件是否一致。

**可以获得什么**　可比较 SHA-256 摘要；成果物标识还包含总字节数。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

~~~cpp
struct ArtifactIdentity final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `std::uint64_t byteLength` | — |
| `std::string sha256` | — |

[声明](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L19) · [操作约定](../../API_REFERENCE.md#identity-value)

## ByteError

[EN](../../../../en/sdk/reference/cpp/bytes.md#byteerror) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#byteerror) · [ES](../../../../es/sdk/reference/cpp/bytes.md#byteerror)

**使用场景**　按读取失败原因分别处理错误。

**可以获得什么**　用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

~~~cpp
class ByteError final : public std::runtime_error
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `explicit ByteError(const char* code)` | — |
| `const char* code() const noexcept` | 通过应用程序识别错误代码获取处理失败的原因。 |

[声明](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L13) · [操作约定](../../API_REFERENCE.md#ostfp-host-inventory)

## ByteSequence

[EN](../../../../en/sdk/reference/cpp/bytes.md#bytesequence) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#bytesequence) · [ES](../../../../es/sdk/reference/cpp/bytes.md#bytesequence)

**使用场景**　调用方修改输入缓冲区后仍可复用初次读取的原件。

**可以获得什么**　在指定上限内保留原始字节，以后可按区间读取。

**所属规范领域**　[SDK 通用功能](../../../../../OVERVIEW.zh.md#sdk)

一个独特的原始字符串截图为控制带读者和编辑。

~~~cpp
class ByteSequence final
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `using Bytes = std::vector<std::uint8_t>` | — |
| `static ByteSequence capture(const Bytes& source, std::uint64_t maxByteLength)` | 获得输入的字符在上限内,随后编辑保持独立的原文。 |
| `std::uint64_t byteLength() const noexcept` | 查看资产和原始字符的数量,并确定要阅读的范围。 |
| `Bytes copyBytes() const` | 将保留的内容视为用于叙利亚列或比较的字符串。所有权遵守宣言。 |
| `ArtifactIdentity identify() const` | 以便随后可以相同的原件或相同的长度和哈什。 使用链接托管平台实施计算完整身份。 |
| `Bytes copyRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` | 取出原件指定范围,用来部分阅读和转让资产。 复制一个半开放间隔,没有粘贴,包括空的范围在结尾。 |
| `ByteSequence snapshotRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` | 取出原件指定范围,用来部分阅读和转让资产。 |

**使用的** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) · [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) · [inspectOstfpPrefix](archive.md#inspectostfpprefix) · [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip)

[声明](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L25) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## IProjectSyncSource

[EN](../../../../en/sdk/reference/cpp/bytes.md#iprojectsyncsource) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#iprojectsyncsource) · [ES](../../../../es/sdk/reference/cpp/bytes.md#iprojectsyncsource)

**使用场景**　我想从 VST 3 工具中获取最新的允许视图。

**可以获得什么**　获得指定修改以上的阅读专用视图。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
class IProjectSyncSource : public Steinberg::FUnknown
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API capture( Steinberg::uint64 minimumRevision, IProjectSyncView** view) = 0` | 获得输入的字符在上限内,随后编辑保持独立的原文。 成功将返回一个拥有的Snapshot参考。被取消的消息来源拒绝捕获。 |

[声明](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L24)

## IProjectSyncTool

[EN](../../../../en/sdk/reference/cpp/bytes.md#iprojectsynctool) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#iprojectsynctool) · [ES](../../../../es/sdk/reference/cpp/bytes.md#iprojectsynctool)

**使用场景**　我想将订阅连接到 VST 3 工具,并通知修改。

**可以获得什么**　可以连接或解除阅读源,并在确认后通知修改。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
class IProjectSyncTool : public Steinberg::FUnknown
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API setProjectSyncSource(IProjectSyncSource* source) = 0` | 成功的附件保留源;零分开并释放它。 |
| `virtual Steinberg::tresult PLUGIN_API projectChanged(Steinberg::uint64 revision) = 0` | 等待新的修订。回归后,阅读控制路线的视图。 |

[声明](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L31)

## IProjectSyncView

[EN](../../../../en/sdk/reference/cpp/bytes.md#iprojectsyncview) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#iprojectsyncview) · [ES](../../../../es/sdk/reference/cpp/bytes.md#iprojectsyncview)

**使用场景**　我想把大同期视图分成几次。

**可以获得什么**　从同一修正的视图中查看字段范围。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
class IProjectSyncView : public Steinberg::FUnknown
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API describe( Steinberg::uint64* revision, Steinberg::uint64* byteLength) = 0` | 可读,不可改变的授权视野。召唤者拥有输出泡沫。 |
| `virtual Steinberg::tresult PLUGIN_API copy( Steinberg::uint64 offset, char* buffer, Steinberg::uint32 length) = 0` | — |

[声明](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L15)

## project_sync_source_iid

[EN](../../../../en/sdk/reference/cpp/bytes.md#project_sync_source_iid) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#project_sync_source_iid) · [ES](../../../../es/sdk/reference/cpp/bytes.md#project_sync_source_iid)

**使用场景**　我想看到订阅的界面。

**可以获得什么**　获取阅读专用SnapShot获得的试用作用ID。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
inline constexpr Steinberg::TUID project_sync_source_iid = INLINE_UID(0x4989CF30, 0xE7E24DFA, 0xA912795D, 0x70123C11)
~~~

[声明](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L10)

## project_sync_tool_iid

[EN](../../../../en/sdk/reference/cpp/bytes.md#project_sync_tool_iid) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#project_sync_tool_iid) · [ES](../../../../es/sdk/reference/cpp/bytes.md#project_sync_tool_iid)

**使用场景**　我想在VST3的实例中找到同步响应。

**可以获得什么**　获取使用同期界面视图的试用作用ID。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

实验审查 1 ABI。在现场组件上确认 IID。

~~~cpp
inline constexpr Steinberg::TUID project_sync_tool_iid = INLINE_UID(0xC1531D84, 0x9FA94391, 0x8EC71719, 0x05C48301)
~~~

[声明](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L8)

## project_sync_view_iid

[EN](../../../../en/sdk/reference/cpp/bytes.md#project_sync_view_iid) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#project_sync_view_iid) · [ES](../../../../es/sdk/reference/cpp/bytes.md#project_sync_view_iid)

**使用场景**　我想看到修正的视图界面。

**可以获得什么**　获取试用身份证,以阅读视图的长度和范围。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~cpp
inline constexpr Steinberg::TUID project_sync_view_iid = INLINE_UID(0x8F6737F4, 0x47A54AF3, 0x91CF36B9, 0xB940AF19)
~~~

[声明](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L12)
