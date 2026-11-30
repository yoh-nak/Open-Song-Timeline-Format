<a id="project-a-standalone-draft-score-to-54"></a>
# Proyectar una partitura independiente de borrador a 5.4

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/draft-core-baseline-projection.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/draft-core-baseline-projection.md) [![Español](../../../../images/nav/lang-es.svg)](draft-core-baseline-projection.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/draft-core-baseline-projection.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/draft-core-baseline-projection.md)



Ofrece los actuales bajos de puntuación y un límite de bajos de entrada y salida. Almacenar la producción como un artefacto separado 5.4.

```js
import { projectDraftCoreToBaseline } from "../../sdk/typescript/dist/index.js";
const result = await projectDraftCoreToBaseline(draftBytes, 4 * 1024 * 1024);
const baselineBytes = result.output.copyBytes();
```

```python
from ostf_sdk import project_draft_core_to_baseline

result = project_draft_core_to_baseline(draft_bytes, 4 * 1024 * 1024)
baseline_bytes = result.output.copy_bytes()
```

El token de la versión 5.4 utiliza el jSON normal. El proyecto actual permanece disponible como el artefato original.

<a id="project-a-package"></a>
## Proyecto un paquete

Utilice projectDraftOstfpToBaseline(draftBytes, límites) en TypeScript o project_draft_ostfp_to_baseline(draft_bytes, límites) en Python con límites de archivo normales. Escribe su salida en un archivo OSTFP separado. El resultado incluye los ID de las entradas de historia omitidas del archivo de base. El proyecto original ZIP con esas entradas permanece disponible en el original.

Cuando se proyecta un Render guardado, lea su extensión de proyección org.ostf.render-baseline para localizar el Render fuente en el proyecto conservado ZIP. Utilice la identidad de archivo para seleccionar el archivo exacto. El pin de base activo Score pertenece al nuevo registro Render.

Para verificar un Render proyectado, pasa los bajos de base, los límites de base, el ID de Render proyectado, los bajos de diseño exactos y los límites de diseño para verificarBaselineAudioRenderProjection o verify_baseline_audio_render_projection. Esto verifica la proyección contra el proyecto suministrado incluso cuando la línea de base ZIP ha sido reembolsada con miembros idénticos.

Para varias declaraciones de Render en el mismo paquete, llame validateBaselineAudioRenderProjections o validate_baseline_audio_render_projections con los mismos dos archivos y límites, omitiendo el ID de Render seleccionado. Inspeccionar tanto las pruebas verificadas como los diagnósticos.

Antes de proyectar un paquete, llame inspectDraftOstfpBaselineCompanions o inspect_draft_ostfp_baseline_companions con los bajos del proyecto y los límites ZIP. Reportar cada bloqueador utilizando su camino, papel y razón de miembro, luego conservar el diseño original para la herramienta compatible.

Para archivar los documentos bloqueados, llame extractDraftOstfpBaselineBlockedCompanions(draftBytes, límites, maxExtractedBytes) o extract_draft_ostfp_baseline_blocked_companions(draft_bytes, límites, max_extracted_bytes). Mantenga la identidad ZIP original con cada entrada devuelta y escriba entry.bytes a un destino elegido por el llamador. Verifique la identidad de entrada contra los bajos después del almacenamiento.

Para autorizar un standalone Distributed 0.7 preparado snapshot, proporcionar el proyecto retenido ZIP y snapshot, los exactos proyectados 5.4 bytes de puntuación, y un registro participante como { participanteId: "host", tipo: "human", asignadoTrackIds: ["lead"] }. Utilice el ID de autoridad del proyecto y un ID de seguimiento que existe en el resultado proyectado. Mantenga el ancho de visita devuelto con las identidades de fuente para la referencia futura.

Para los paquetes con un proyecto anexado para la sesión preparada, pasa { preparadoSesión: { participantes, maxDocumentBytes: 4096 } } a projectDraftOstfpToBaseline, o preparado_session=BaselinePreparedSessionProjection(participantes, 4096) a project_draft_ostfp_to_baseline. Leer preparadoSesión o preparado_sesión en el resultado para conservar la fuente Visit anchor.

Utilice verifyBaselinePreparedSessionProjection o verify_baseline_prepared_session_projection con ambos ZIPs, sus límites y las opciones de roster originales para comprobar independientemente el paquete. Una tarea de seguimiento cambiada produce un error en el miembro de la sesión.

Después de la proyección, llame al autorBaselineProjectionProvenance o autor_baseline_projection_provenance con los dos ZIPs y sus límites. Configure locadores distintos como draft.ostfp y baseline.ostfp, y utilice las mismas opciones de sesión preparada si es aplicable. Salva el informe de resultados separadamente junto con los ZIPs.

Para un snapshot musical cerrado, llame al autorBaselineGenerationContext con { id: "generation.new", contextId: "activo", snapshotUri: "snapshot.ostfp", maxDocumentBytes: 4096 }. En Python utiliza autor_baseline_generation_context con identificador, context_id, snapshot_uri y max_document_bytes. Mantenga los bajos de snapshot devueltos junto al documento de contexto independiente.

Para añadir un nuevo contexto a un parent 5.4, llame attachBaselineGenerationContext o attach_baseline_generation_context con una snapshot independiente de ZIP. Seleccione los caminos distintos no utilizados como generación/context.json y generación/snapshot.ostfp y un ID de activos como generación-snapshot. Salva el ZIP de la madre devuelta separadamente.

Para comprobar independientemente a un padre de 5.4, llame validateBaselineActiveGenerationContext o validate_baseline_active_generation_context con límites separados de parent y snapshot. Utilice los caminos de diagnóstico de los miembros y los indicadores para reportar referencias de contexto quebradas.

Para proyectar a pesar de la generación del proyecto y la evidencia de reproductividad, opte por maxArchivedEvidenceBytes o max_archived_evidence_bytes. Almacenar las entradas archivadas devueltas con el ZIP original. Utilice el mismo límite de archivo al emitir un informe de origen de la proyección de base.

Transmitir el mismo límite de archivo al Render o Verificador de sesión preparada. Verificar y conservar el ZIP proyectado antes de añadir la prueba de generación recientemente autorada al padre, para que el snapshot conservado y el padre permanezcan identificables por separado.
<a id="distributed-session-lifecycle"></a>
## Ciclo de vida de sesiones distribuidas

Después de proyectar el puntuación, pasar sus bajos exactos a `projectDraftSessionLifecycleToBaseline`. Para un ciclo de vida con un comienzo y una parada, una serie de pruebas puede tener esta forma cuando el anfitrión tiene ambas observaciones.

```json
[
  {"eventId": "start", "uncertaintyMs": 2},
  {"eventId": "stop", "effectivePerformanceTick": 960}
]
```

Las fotos y eventos preparados devueltos comparte el nuevo ID de sesión. Los registros originales correspondientes permanecen disponibles para la auditoría.

Para inspeccionar un evento estatal reexpuesto antes de aplicarlo, llame `inspectBaselineSessionStateEvent(scoreBytes, trustedSnapshotBytes, eventBytes, scoreLimit, documentLimit, authorityId, currentRevision)`. Pasar la identidad autenticada del anfitrión y la revisión actual. Utilice la inspección de envelope resultante como entrada a la validación del estado del anfitrión.

Para el almacenamiento local duradero, inicia un espacio de nombre con la snapshot preparada y el puntuación exacta. Entonces, envíe un evento autenticado a la vez.

```js
await initializeBaselineSessionHistory(storage, namespace, storageLimit, baselineScore,
  projected.output.copyBytes(), limits, documentLimit, authorityId);
const result = await commitBaselineSessionStateEvent(storage, namespace, storageLimit,
  projected.events[0].output.copyBytes(), limits, documentLimit, authorityId);
```

Utilice el resultado de almacenamiento antes de reconocer el evento a un llamador. Si vuelve `conflict`, lea el historial actual para evaluar la actualización ganadora.
