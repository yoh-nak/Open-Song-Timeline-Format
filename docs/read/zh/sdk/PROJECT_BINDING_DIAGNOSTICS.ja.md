<a id="ostfpの素材結合を検証する"></a>
# 验证 OSTFP 材料装订

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](PROJECT_BINDING_DIAGNOSTICS.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md)


宣言的 `bindings[]` 文档路径`documentPath`),资源类型`resourceKind`), ResourcesID（`resourceId`识别一对。 宣说一对一相. 多种资源可以指: 同一媒体.

| 操作 | 重复的合同 |
|---|---|
| 读取支持的 OSTFP | `SDK.INVALID_MANIFEST` JSON 指针 `/bindings/<index>` 返回 |
| 验证 OSTFP 2.0.0 | `validate_edition_ostfp` / `validateEditionOstfp` 代码,`manifest.json`返回相同的指针。在开发版本中 `error_target_id` / `errorTargetId` 获取目标资源ID |
| OSTFP 2.0.0Before 打开 | `preflight_edition_ostfp` / `preflightEditionOstfp` 是的 `findings` 目标ID和位置包含在内.▁未装入并有原始保留 |

向用户显示解释 。 ▁关于错误代码和结构化字段的分行. `None` 类型脚本和 JavaScript `errorTargetId` 省略。

后退测试读取遗留的 OSTFP 1.4.0并验证和飞行前 OSTFS 2.0.0. 对照其公共合同和环境证据分别检查本地ABI支持.

- [Python 回归测试](../../../../sdk/python/tests/test_bytes.py)
- [类型脚本和 JavaScript 回归测试](../../../../sdk/typescript/tests/bytes.test.mjs)
- [公开API](API_REFERENCE.md#ostfp-host-inventory)
