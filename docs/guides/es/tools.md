# Cómo funciona OSTF Tools

[![English](../../images/nav/lang-en.svg)](../en/tools.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/tools.md) [![Español](../../images/nav/lang-es.svg)](../es/tools.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/tools.md)

Sigue una edición desde el descubrimiento hasta el guardado, la reversión y la sincronización. La herramienta A añade una escala de La menor. La B sigue mostrando las notas seleccionadas mientras actualiza la armonía en segundo plano.

[Abrir, compartir y guardar OSTF en un DAW sin integración OSTF](external-ostf.md)

<a id="discovery"></a>

## El DAW determina qué ediciones puede ofrecer

![El DAW determina qué ediciones puede ofrecer](../../images/tools/es/discovery.svg)

Una vez cargado el VST3, el DAW consulta el IID compartido de OSTF Tools en el componente activo. El descriptor indica las revisiones, operaciones, destinos y capacidades necesarias. Editar una escala requiere un tramo armónico y un host que pueda confirmar la edición y deshacerla. La lectura de partituras y el alojamiento de herramientas tienen requisitos propios.

<a id="transaction"></a>

## El DAW valida la propuesta y aplica el cambio

![El DAW valida la propuesta y aplica el cambio](../../images/tools/es/transaction.svg)

Para añadir una escala en `[480, 960)`, el DAW envía el PPQ de la partitura original, el tramo y los acordes y escalas que lo cruzan. La herramienta propone una adición. El DAW verifica el proyecto, la revisión, el alcance y las referencias antes de confirmar una sola edición. Rechaza las propuestas obsoletas y los cambios fuera de la selección. El DAW gestiona el guardado y la reversión.

<a id="sync"></a>

## Otra herramienta actualiza sus datos en segundo plano

![Otra herramienta actualiza sus datos en segundo plano](../../images/tools/es/sync.svg)

Un DAW con Project Sync notifica la nueva revisión a todas las herramientas suscritas al mismo proyecto tras confirmar el cambio en memoria. La herramienta B lee la armonía autorizada aunque quede fuera de su vista. El aviso contiene la revisión y los datos se solicitan por separado. Si al deshacer se llega a la revisión 43, se descarta una respuesta tardía de la 42.

Mientras espera una lectura nueva o está desconectada, la herramienta no puede confirmar una edición basada en datos antiguos.

<a id="transport"></a>

## Qué se intercambia por la interfaz VST3

![Qué se intercambia por la interfaz VST3](../../images/tools/es/transport.svg)

El JSON común contiene revisión, operación, destino y datos de entrada. La interfaz de propuestas consulta el tamaño y copia la respuesta. El DAW valida el resultado. La sincronización usa otra interfaz experimental. Tras la notificación, la herramienta obtiene una vista inmutable autorizada. Los eventos de interpretación en tiempo real siguen otra vía.

La solicitud del diagrama se codifica así.

```json
{
  "revision": 1,
  "operation": "edit-scale",
  "target": "harmony-range",
  "input": {
    "ppq": 960,
    "startTick": 480,
    "endTick": 960,
    "chords": [
      {
        "id": "chord.1",
        "start": 0,
        "duration": 3840,
        "label": "Am"
      }
    ],
    "scales": []
  }
}
```

Para sincronizar, el DAW comunica la revisión por `IProjectSyncTool.projectChanged`. La herramienta solicita esa revisión o una posterior mediante `IProjectSyncSource.capture`. Puede leer una vista grande por tramos con `IProjectSyncView.copy`, siempre desde la misma instantánea.

<a id="storage"></a>

## Qué se conserva al guardar y volver a abrir

![Qué se conserva al guardar y volver a abrir](../../images/tools/es/storage.svg)

La escala aceptada se guarda en `harmony.scales[]` de Core y la edición develocidad actualiza `velocity` en la nota seleccionada. En un OSTFP, el DAW actualiza el manifiesto y los vínculos afectados. Production Session puede conservar la configuración y el estado compatibles. Otro DAW puede leer los campos Core que admita sin instalar la herramienta original.

## Alcance actual y referencias

El perfil de edición exige cambios de velocidad, división de notas y adición de escalas. Los hosts de referencia comprobaron guardado, reapertura y reversión. El VST3 de prueba de Windows comprobó descubrimiento, propuestas y sincronización entre dos instancias. La integración con DAW de terceros, la detección de paquetes VST3 y el procesamiento en tiempo real tienen su propio alcance de verificación.

[Perfil de edición](../../read/es/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) · [Especificación de Project Sync](../../read/es/spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md) · [Reproducir la prueba VST3](../../read/es/examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) · [Interfaz C++](../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp)
