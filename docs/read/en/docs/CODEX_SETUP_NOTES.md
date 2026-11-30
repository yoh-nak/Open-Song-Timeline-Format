# Codex setup notes and sources

[![English](../../../images/nav/lang-en.svg)](CODEX_SETUP_NOTES.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/CODEX_SETUP_NOTES.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/CODEX_SETUP_NOTES.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/CODEX_SETUP_NOTES.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../CODEX_SETUP_NOTES.md)



This repository uses a root `AGENTS.md` for durable project guidance and explicit task prompts for first work and resumption. Detailed decisions remain in version-controlled specification and development documents. It does not install an agent, select a model, configure credentials, enable a plugin, alter a sandbox or grant external permissions.

Open the local folder containing `AGENTS.md` and use `prompts/START_CODEX.ja.txt`. No exact desktop button label is prescribed because surfaces differ. The folder itself contains all baseline music-format sources needed for the initial work; SDK build dependencies are separate and are not bundled.

## Primary Codex guidance consulted

- [OpenAI — Best practices](https://learn.chatgpt.com/guides/best-practices.md): use durable repository instructions, concrete task context, scope and completion criteria. Consulted through the current official documentation manual on 2026-11-26.
- [OpenAI — AGENTS.md guidance](https://learn.chatgpt.com/docs/agent-configuration/agents-md): referenced by the best-practices guide for repository instructions and more specific directory guidance.

These sources support the choice of a repository instruction file; they do not establish any account-specific availability, current screen layout or GitHub authorization. The project instructions are original OSTF guidance, not copies of the OpenAI manual.

## Intentionally absent configuration

There is no `.codex/config.toml` forcing a model, execution policy or trust setting. Keep personal/client settings in the existing environment. If a concrete later task requires a project configuration, add the smallest relevant setting under the user's instructions and the host's permitted controls.

No workflow automatically runs tests or publishes packages on upload. The SDK includes commands and cases for later use. Actual verification follows the instructions in the active development task and is recorded separately from authored expectations.
