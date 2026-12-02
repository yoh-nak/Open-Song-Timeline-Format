# OSTF 的 AI 连接与断开草案

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

OSTF 兼容 DAW、OSTF Tools、其他 DAW 中的 OSTF 插件和独立应用可共用连接流程。连接管理器先确认提供方、授权和能力，再发送已批准范围内的音乐数据。若提供方支持，可通过登录或托管连接免去手动输入密钥。DAW 或外部会话管理器负责确认采纳并保存歌曲。

![DAW 与插件共用的 AI 连接约定](../../../../images/ai-connection/zh.svg)

断开连接后停止新请求并丢弃迟到的回复，但任务可能仍在运行。取消需要提供方确认。重新连接后先查询同一获准访问的任务。

[完整日语草案](../../../../../spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)
