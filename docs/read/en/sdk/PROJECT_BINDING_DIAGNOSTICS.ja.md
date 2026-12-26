<a id="ostfpの素材結合を検証する"></a>
# Verify OSTFP material binding

[![English](../../../images/nav/lang-en.svg)](PROJECT_BINDING_DIAGNOSTICS.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md)


The Manifesto. `bindings[]` The document path`documentPath`), resource type(s)`resourceKind`), Resource ID()`resourceId`identifies a pair. Declare each pair once. Multiple resources may refer to the same media.

| Operations | Duplicated contracts |
|---|---|
| Read the supported OSTFP | `SDK.INVALID_MANIFEST` JSON Pointer `/bindings/<index>` I return it. |
| Verify OSTFP 2.0.0 | `validate_edition_ostfp` / `validateEditionOstfp` code,`manifest.json`Returns the same Pointer.In the development version `error_target_id` / `errorTargetId` Get the target resource ID |
| Check before opening OSTFP 2.0.0 | `preflight_edition_ostfp` / `preflightEditionOstfp` The `findings` The target ID and position are included.Unloaded and original retention is available |

Show the explanation to the user. Branch on error codes and structured fields. `None` TypeScript and JavaScript `errorTargetId` omitted.

Regression tests read legacy OSTFP 1.4.0 and validate and preflight OSTFP 2.0.0. Check native ABI support separately against its public contract and environment evidence.

- [Python regression test](../../../../sdk/python/tests/test_bytes.py)
- [TypeScript and JavaScript regression tests](../../../../sdk/typescript/tests/bytes.test.mjs)
- [Open API](API_REFERENCE.md#ostfp-host-inventory)
