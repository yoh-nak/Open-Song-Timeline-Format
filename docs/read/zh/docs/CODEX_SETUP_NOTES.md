<a id="codex-setup-notes-and-sources"></a>
# Codex 设置说明与来源

[![English](../../../images/nav/lang-en.svg)](../../en/docs/CODEX_SETUP_NOTES.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/CODEX_SETUP_NOTES.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/CODEX_SETUP_NOTES.md) [![简体中文](../../../images/nav/lang-zh.svg)](CODEX_SETUP_NOTES.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../CODEX_SETUP_NOTES.md)



此存储库使用根 `AGENTS.md` 可持续的项目指导和明确的任务促使第一次工作和重复。详细的决策仍在版本控制的规格和开发文件中。它不安装代理,选择模型,设置认证,启用插件,更改沙盒或授予外部许可。

打开包含的本地文件夹 `AGENTS.md` 使用 `prompts/START_CODEX.ja.txt`是的没有准确的桌面按钮标签被处方,因为表面不同。文件夹本身包含所有基本音乐格式的来源,需要为初始工作; SDK 构建依赖性是单独的,并且不被包围。

<a id="primary-codex-guidance-consulted"></a>
## 首席编码指南咨询

- [OpenAI — 最佳实践](https://learn.chatgpt.com/guides/best-practices.md)使用可持续存储指示、具体任务背景、范围和完成标准。通过目前的官方文档手册于2026年11月26日至26日进行咨询。
- [OpenAI — 主持人:MD指南](https://learn.chatgpt.com/docs/agent-configuration/agents-md): 由最佳实践指南引用存储库指南和更具体的目录指南。

这些来源支持存储库指示文件的选择;它们不设置任何帐户特定的可用性,当前屏幕布局或GitHub授权。项目指南是 OSTF 的原始指南,而不是 OpenAI 手册的副本。

<a id="intentionally-absent-configuration"></a>
## 故意缺乏配置

有没有 `.codex/config.toml` 强迫模型、执行政策或信任设置。在现有环境中保持个人/客户设置。如果一个具体的后续任务需要项目配置,则在用户的指示下添加最小的相关设置和主机允许的控制。

没有工作流会自动进行测试或发布上传时的包。SDK 包含命令和后续使用的案例。目前的验证按照活跃发展任务的指示,并与经授权的期望分开记录。
