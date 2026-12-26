<a id="ostfpの素材結合を検証する"></a>
# Verificar la unión de material OSTFP

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md) [![Español](../../../images/nav/lang-es.svg)](PROJECT_BINDING_DIAGNOSTICS.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../sdk/PROJECT_BINDING_DIAGNOSTICS.ja.md)


El Manifiesto `bindings[]` El camino del documento`documentPath`), tipo de recurso(s)`resourceKind`), ID de recursos()`resourceId`Identifica un par. Declara cada par una vez. Múltiples recursos pueden referirse a los mismos medios.

| operaciones | Contratos duplicados |
|---|---|
| Lea el OSTFP soportado | `SDK.INVALID_MANIFEST` JSON Pointer `/bindings/<index>` Devolveré |
| Verificar OSTFP 2.0.0 | `validate_edition_ostfp` / `validateEditionOstfp` código,`manifest.json`Devuelve el mismo Pointer.En la versión de desarrollo `error_target_id` / `errorTargetId` Obtenga el ID de recursos de destino |
| Check before opening OSTFP 2.0.0 | `preflight_edition_ostfp` / `preflightEditionOstfp` y `findings` El ID y la posición de destino están incluidos.La retención descargada y original está disponible |

Mostrar la explicación al usuario. Rama en códigos de error y campos estructurados. `None` TipoScript y JavaScript `errorTargetId` omitido.

Las pruebas de regresión leen el legado OSTFP 1.4.0 y validan y preflight OSTFP 2.0.0. Verifique el apoyo nativo de ABI por separado contra su contrato público y evidencia ambiental.

- [Prueba de regresión de Python](../../../../sdk/python/tests/test_bytes.py)
- [TipoScript y pruebas de regresión de JavaScript](../../../../sdk/typescript/tests/bytes.test.mjs)
- [APIs abiertas](API_REFERENCE.md#ostfp-host-inventory)
