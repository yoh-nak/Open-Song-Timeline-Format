<a id="ostfp-audio-model-validator"></a>
# Validar el Audio Model de un proyecto OSTFP

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/ostfp-audio-model.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/ostfp-audio-model.md) [![Español](../../../../images/nav/lang-es.svg)](ostfp-audio-model.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/ostfp-audio-model.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/ostfp-audio-model.md)



<a id="fixed-ostfp-54"></a>
## Página de inicio OSTFP 5.4

Utilice los mismos bytes de archivo y límites ZIP que el lector de paquetes.

```js
import { validateOstfpAudioModel } from "../../sdk/typescript/dist/index.js";
const { diagnostics, deferredRenders } = await validateOstfpAudioModel(source, limits);
```

```python
from ostf_sdk import validate_ostfp_audio_model

audit = validate_ostfp_audio_model(source, limits)
diagnostics, deferred_renders = audit.diagnostics, audit.deferred_renders
```

La auditoría informó de los caminos de miembro de la producción y JSON Pointers. Una pinza de puntuación está informada en el campo de puntuación de RenderSha256. Un Render deferido lleva su diagnóstico de bloqueo. Los errores de apertura de paquetes ZIP y no relacionados pueden provocar errores de SDK.

<a id="candidate-ostfp-200"></a>
## Candidato OSTFP 2.0.0

Ejecutar el CLI desde un entorno SDK instalado.

```sh
ostf-validate --audio-model --auto candidate.ostfp
```

En un alojamiento que ya tiene los bytes de archivo, envíenos a la API del candidato SDK. El ejemplo TypeScript utiliza el SDK integrado en un checkout.

```js
import { validateCandidateAudioModel } from "../../sdk/typescript/dist/index.js";

const audit = await validateCandidateAudioModel(source, limits);
for (const { documentPath, pointer, code } of audit.diagnostics) {
  console.log(documentPath, pointer, code);
}
for (const { renderId, blockedBy } of audit.deferredRenders) {
  console.log(renderId, blockedBy.pointer);
}
```

```python
from ostf_sdk import validate_candidate_audio_model

audit = validate_candidate_audio_model(source, limits)
for finding in audit.diagnostics:
    print(finding.document_path, finding.pointer, finding.code)
for render in audit.deferred_renders:
    print(render.render_id, render.blocked_by.pointer)
```

Para una representación STFT estructuralmente válida con ninguna vinculación local, el informe lista dos `SDK.UNRESOLVED_RESOURCE` Los hallazgos . El JSON Pointers termina en `/assetId` y `/stft/windowAssetId`En ese orden. El dependiente Render `blockedBy` La entrada se refiere al primer descubrimiento. El CLI devolve el código de salida 1. Los errores de ZIP y Manifest pueden detener la inspección antes de que se recogen los diagnósticos de Audio Model.

<a id="checking-saved-render-selection-across-a-visit"></a>
## Verificar la selección de Render salvado a través de una visita

En un proyecto de vista OSTFP, llame el método con el plan autorizado y los IDs de visita. Por ejemplo, utilice un límite de trabajo de 1000 y un límite de intervalo de 32.

```js
const { checkedIntervals, visitEndTick } =
  draft.validateVisitAudioModel("linear", "first", 1000, 32);
```

```python
checked_intervals, visit_end_tick = draft.validate_visit_audio_model("linear", "first", 1000, 32)
```

Una Comp puede activar una sustitución después del primer Tick de la Visita. El control de intervalo informa de un conflicto si el original cubierto sigue jugando al comienzo del reemplazo.

Para un reemplazo que comienza en Visit Tick 1 y termina en Tick 2, un sobrelap con el original se informa como un AudioModelPlaybackError con razón selección-conflicto y intervalo [1, 2]. Una Comp inactiva puede mantener una salida de plan de edición no resuelto. Si una visita la activa durante el mismo intervalo, la razón del error es un plan no resuelto.

Si una línea de mutación de paso abre una salida Render ordinaria salvada en Tick 1 y la mute de nuevo en Tick 2, el auditorio de intervalos informará de la automatización de mutación de participante para [1, 2]. Una línea que deja la salida mutada a lo largo de la Visita no activa el Render.
