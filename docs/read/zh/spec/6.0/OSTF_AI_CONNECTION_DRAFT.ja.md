# OSTF 的 AI 连接与断开草案

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

OSTF 兼容 DAW、OSTF Tools、其他 DAW 中的 OSTF 插件和独立应用可共用连接流程。连接管理器先确认提供方、授权和能力，再发送已批准范围内的音乐数据。若提供方支持，可通过登录或托管连接免去手动输入密钥。DAW 或外部会话管理器负责确认采纳并保存歌曲。

<a id="ai-connection-diagram"></a>

![DAW 与插件共用的 AI 连接约定](../../../../images/ai-connection/zh.svg)

断开连接后停止新请求并丢弃迟到的回复，但任务可能仍在运行。取消需要提供方确认。重新连接后先查询同一获准访问的任务。

[完整日语草案](../../../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

TypeScript/JavaScript 与 Python SDK 提供进程内连接管理器，已用模拟提供方验证。 [API 与支持范围](../../../../../sdk/API_REFERENCE.md#manage-a-shared-ai-connection)

两个 SDK 也用本地提供方验证了 Generation Exchange 1.1 消息，包括响应关联、重连和确认取消。 [消息流程图及示例](../../../../../examples/sdk/daw-extensions/README.md#exercise-generation-exchange-with-a-local-provider)

如果提交已被接受但回复丢失，适配器可以按请求者身份和原始 Submit 字节进行只读查询，恢复同一任务。

客户端重启后，两个 SDK 均可使用提交前记录的尝试、已批准的原始字节和新的授权来恢复同一任务。 [重启示例](../../../../../examples/sdk/daw-extensions/README.md#resume-after-a-client-process-restart)

提供方根据经过身份验证的授权确定请求者，并在读取检查点前和返回回执前确认授权仍然有效。JavaScript 本机 HTTP 示例验证了查询期间撤销授权的情况。 [认证恢复流程图](../../../../../examples/sdk/daw-extensions/README.md#authenticated-recovery-over-http)

如果取消响应丢失，请重新连接并查询同一任务。`cancellationRequested` 表示提供方已记录取消请求，任务状态 `cancelled` 表示取消已确认。两个 SDK 都会在恢复的任务快照中提供这些值。 [流程图和示例](../../../../../examples/sdk/daw-extensions/README.md#recover-after-losing-the-cancellation-reply)
