<a id="adopt-an-sdk-authored-note-candidate"></a>
# Adoptar una propuesta de notas creada con el SDK

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/draft-note-candidate-adoption.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/draft-note-candidate-adoption.md) [![Español](../../../../images/nav/lang-es.svg)](draft-note-candidate-adoption.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/draft-note-candidate-adoption.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/draft-note-candidate-adoption.md)



Crea un candidato con autorDraftGenerationCandidate o autor_draft_generation_candidate utilizando el proyecto de proyecto y el contexto de generación existente, un documento de solicitud exacto y los bytes de puntuación propuestos. Seleccione un contexto de resultado distinto y las IDs de resultado.

Iniciar un punto de verificación con el proyecto actual. Cuando un llamador selecciona explícitamente al candidato, pasa a su candidato ZIP y contexto como artefactos de producción, y sus bajetas de resultado como resultado de adopción. Utilice un ID de adopción estable para las jubilaciones. Lea el punto de verificación para obtener el ZIP comprometido y la recepción.

Un retrio con el mismo ID y artefactos devolve el mismo recibo. Un nuevo ID de adopción basado en un ZIP que ya no es actual informes de un conflicto.

Para un proyecto que contiene evidencias de generación y reproductividad incorporadas, proporcione nuevos IDs bajo evidenciaIds (TypeScript) o evidencia_ids (Python). Reissuance sigue la actualización de la nota propuesta y utiliza las mismas vías de evidencia.

Si el proyecto tiene un Render de Modelo de Audio salvado, llame inspectDraftCandidateRenderDependencies o inspect_draft_candidate_render_dependencies antes de que el candidato se autorice. Mantenga el ZIP original y utilice el ID de Render y la identidad del activo para identificar el material anterior.

Para un candidato de reemplazo de un solo Render suministrado por separado, llame explicitamente adoptDraftRenderReplacementCandidate o adopt_draft_render_replacement_candidate y proporcione tanto los ID de Render anteriores como de reemplazo. La recepción registra esos IDs junto con las identidades exactas de artefactos.
