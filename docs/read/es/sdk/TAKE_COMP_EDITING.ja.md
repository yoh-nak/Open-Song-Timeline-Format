<a id="反復ごとのテイク選択コンピング"></a>
# Tomar selección y computación por repetición

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/TAKE_COMP_EDITING.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/TAKE_COMP_EDITING.ja.md) [![Español](../../../images/nav/lang-es.svg)](TAKE_COMP_EDITING.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/TAKE_COMP_EDITING.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../sdk/TAKE_COMP_EDITING.ja.md)


OSTFP almacena grabaciones en Audio Take Groups. Cada grupo de Comp seleccionó intervalos y sus Regiones Audio. Los SDK Python, TypeScript y JavaScript pueden asignar un Comp guardado a una visita en el orden de reproducción.

| operaciones | Especificación de SDK | Operación de recarga |
|---|---|---|
| Utilice un Comp diferente sólo para esta repetición | `stage_ostfp_audio_visit_comp_selection` Identificación de comp en | Utilice ese Comp en la visita seleccionada |
| Esta iteración sólo es insonorizada | Python a la misma API `None`, JavaScript `null` | Hacer silencio al grupo destinatario en la visita especificada |
| No especificada | `clear_ostfp_audio_visit_comp_selection` | Volver a la selección predeterminada guardada en el grupo |

TipoScript y JavaScript `stageOstfpAudioVisitCompSelection` y `clearOstfpAudioVisitCompSelection` Usar: Necesitarás el identificador OSTFP, Audio Take Group ID, Performance Plan ID y Visit ID.Mantenga diferentes especificaciones de iteración, predeterminados de grupo, puntuaciones de núcleo, material de audio original.Repetición de la misma especificación o visita no especificada devolverá el OSTFP original.

```mermaid
flowchart LR
  A["Audio Take Groupと既定のComp"] --> B["対象のVisit"]
  B --> C["別のComp、無音、または指定の解除"]
  C --> D["変更後のVisitで使う素材を照合"]
  D --> E["ホストが候補を確認して保存・Undoを管理"]
  D --> F["不足素材を診断"]
  F --> G["正しい素材を結合し再検査"]
  G --> D
```

Si desea cambiar el Comp y volver a la zona horaria predeterminada mediante la cancelación, compruebe la combinación de los materiales necesarios para la sección de regeneración de la nueva zona horaria seleccionada por el objetivo. `SDK.UNRESOLVED_RESOURCE` devolver.Si puede desactivar el PCM original WAV `bind_ostfp_production_wave` comprueba la información de los medios guardados antes de encuadernar y verifica el resultado contra la nueva identidad OSTFP.

Estabilidad cubre la selección finita de Visitas bajo condiciones documentadas de Producción, Expresión y DSP portátiles. Grabación, construcción de nuevos Comps, edición de límites, creación de crossfades y reproducción externa DAW en tiempo real son tareas separadas.

Después de construir la versión TipoScript, puede seleccionar y soltar Python y JavaScript para el mismo OSTFP, recuperar materiales, guardar y recargar, y comparar Undo y 48 kHz referencia PCM.

```sh
python -B tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
```

[APIs abiertas](API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [Mature by Function](../../../../sdk/features/maturity.es.md#scope-audio-visit-comp-selection) · [Examen de Reproducción](../../../../tools/check_production_wave_binding.py)
