<a id="javascript--open-packages-and-resolve-resources"></a>
# JavaScript · Abrir proyectos y resolver recursos

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/archive.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/javascript/archive.md)



Abrir proyectos y resolver recursos

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [addCandidateProductionHostExtension](#addcandidateproductionhostextension) | Guarda una nueva extensión del anfitrión en una sesión de producción existente. | Obtén el paquete con la extensión añadida al documento Production compatible. |
| [addOstfpScoreSubtitle](#addostfpscoresubtitle) | Añade un subtítulo a una partitura que aún no lo tiene. | Obtén los bytes de la partitura o del proyecto con el subtítulo añadido. |
| [appendCandidateHistorySnapshotAndReissueEvidence](#appendcandidatehistorysnapshotandreissueevidence) | Guarda un punto de control para recuperar el proyecto actual. | Guarda el ZIP de entrada como historial con nombre. Las operaciones que reemiten pruebas actualizan también los materiales correspondientes. |
| [assessOstfpNativeRestore](#assessostfpnativerestore) | Comprobar los requisitos antes de restaurar el estado de un complemento en otro host | Comprueba el OSTFP original, el dispositivo, el motor y el estado guardado, y comunica el motivo de rechazo o la próxima comprobación. |
| [attachDraftPackageEvidence](#attachdraftpackageevidence) | Adjunta pruebas al proyecto e identifica el material al que se refieren. | Vincula la evidencia a su fuente e indica su función al añadirla al paquete. |
| [AudioModelPlaybackError](#audiomodelplaybackerror) | Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas. | Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio. |
| [bindOstfpProductionWave](#bindostfpproductionwave) | Volver a usar en el paquete el WAV original sin vincular | Obtener un OSTFP con el vínculo de Manifest tras cotejar el ZIP y el WAV originales y conservar las referencias de Production. |
| [clearOstfpAudioVisitCompSelection](#clearostfpaudiovisitcompselection) | Volver al Comp predeterminado del Take Group en una Visit | Prepara un candidato que quita la selección de una Visit y conserva las otras selecciones. |
| [extractOstfpInterchangeOriginal](#extractostfpinterchangeoriginal) | Recupera el archivo externo original conservado al importar. | Obtén los bytes y la identidad de la fuente elegida en su formato original. |
| [insertOstfpDeviceAutomationPoint](#insertostfpdeviceautomationpoint) | Añade un punto de automatización escalonada de un dispositivo en un Source Tick libre. | Devuelve un OSTFP tras comprobar el ZIP original y añadir un valor normalizado en la posición indicada, conservando los puntos existentes. |
| [inspectCandidateAudioCompSelection](#inspectcandidateaudiocompselection) | Identifica qué renders dependen de la toma vocal seleccionada. | Obtén el ID del montaje guardado y las referencias de render que requieren revisión. |
| [inspectDraftOstfpTrackFreezes](#inspectdraftostfptrackfreezes) | Comprobar si una congelación guardada coincide con su intervalo de reproducción | Compara las referencias del Manifest y los cuadros del PCM incrustado con los derivados del tempo, y devuelve las discrepancias. |
| [inspectDraftTrackFreezes](#inspectdrafttrackfreezes) | Mostrar la congelación guardada en un DAW y comprobar referencias rotas | Obtén la pista congelada, el ID del recurso, el tick final y problemas de frescura del Score o de las declaraciones. |
| [inspectEditionOstfp](#inspecteditionostfp) | Abre un proyecto del formato publicado 6.0 con sus documentos asociados. | Accede al proyecto tras comprobar el Manifest 2.0.0 y sus vínculos con los documentos compatibles. |
| [inspectNativeOstfpCandidate](#inspectnativeostfpcandidate) | Abre un proyecto de una versión candidata o de borrador concreta. | Examina el contenido compatible y accede al paquete original y sus documentos. |
| [inspectNativeOstfpDraft](#inspectnativeostfpdraft) | Abre un proyecto de una versión candidata o de borrador concreta. | Examina el contenido compatible y accede al paquete original y sus documentos. |
| [inspectOstfp](#inspectostfp) | Explora la partitura y los recursos de un proyecto. | Abre el proyecto con la operación de su versión para examinar partitura, miembros y referencias conservando los bytes originales. |
| [inspectOstfpAudioCompSelection](#inspectostfpaudiocompselection) | Identifica qué renders dependen de la toma vocal seleccionada. | Obtén el ID del montaje guardado y las referencias de render que requieren revisión. |
| [inspectOstfpHostInventory](#inspectostfphostinventory) | Enumera los documentos y recursos que debe manejar el anfitrión antes de cargar el proyecto. | Enumera el contenido del paquete. El anfitrión obtiene los recursos externos. |
| [inspectOstfpMigrationSource](#inspectostfpmigrationsource) | Evalúa un proyecto antiguo antes de migrarlo. | Examina el original, las versiones de partitura y paquete, los documentos, los recursos y los impedimentos. |
| [inspectOstfpPrefix](#inspectostfpprefix) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [inspectOstfpProductionHostExtension](#inspectostfpproductionhostextension) | Entrega los datos de una extensión del anfitrión a un adaptador compatible. | Identifica los datos de la extensión y su documento. El adaptador interpreta el formato interno. |
| [inspectOstfpToolsEditScope](#inspectostfptoolseditscope) | Comprobar los documentos adjuntos antes de solicitar cambios de velocidad, escala o división de notas | Obtén la identidad del OSTFP y la ruta, función y motivo de cada documento que requiere revisión. |
| [inspectOstfpVelocityEditScope](#inspectostfpvelocityeditscope) | Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete. | Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo. |
| [inspectSuppliedOstfpExternalAsset](#inspectsuppliedostfpexternalasset) | Verifica si un recurso de audio obtenido por separado es el que pide el proyecto. | Compara los bytes ya obtenidos por el anfitrión con la declaración. La aplicación controla la descarga. |
| [materializeOstfpHarmonyCandidate](#materializeostfpharmonycandidate) | Quiero aplicar un candidato de acordes a una copia de un OSTFP existente | Comprueba las identidades del OSTFP y del Core y devuelve los bytes con las referencias de producción y los hashes del manifiesto actualizados. |
| [materializeOstfpMelodyCandidate](#materializeostfpmelodycandidate) | Aplicar un candidato de melodía a un clip de un proyecto existente | Verifica las identidades del OSTFP y del Core originales, y recibe un OSTFP nuevo que conserva las rutas compatibles y los adjuntos. |
| [materializeOstfpPhraseCandidate](#materializeostfpphrasecandidate) | Aplicar una frase de tres partes a un proyecto existente en una sola edición | Comprueba el OSTFP y el Core originales, adopta las tres propuestas y devuelve otro OSTFP que conserva las rutas del mezclador compatibles y los adjuntos vinculados. |
| [openProject](#openproject) | Abrir una partitura o proyecto conservando sus bytes originales. | Detecta el formato y la versión en los bytes. Accede a la partitura suelta o usa el identificador del paquete para consultar la partitura y los recursos internos. |
| [OstfpVelocityEditReviewError](#ostfpvelocityeditreviewerror) | Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete. | Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo. |
| [packageScore](#packagescore) | Entrega una partitura suelta en formato de proyecto. | Obtén un OSTFP releído que conserva la partitura original e incorpora un Manifest. |
| [preflightEditionOstfp](#preflighteditionostfp) | Consultar operaciones disponibles y verificaciones antes de abrir un OSTFP | Evaluar por separado la conservación, la lectura, la preescucha, la edición, el renderizado y la ejecución en tiempo real. |
| [previewOstfpScoreSubtitleAddition](#previewostfpscoresubtitleaddition) | Revisa la adición de un subtítulo a una canción que no lo tiene. | Obtén una vista previa que puedes contrastar con la identidad del original. |
| [previewOstfpScoreSubtitleEdit](#previewostfpscoresubtitleedit) | Revisa la sustitución de un subtítulo existente. | Compara el original con la vista previa del nuevo subtítulo. |
| [previewOstfpScoreSubtitleRemoval](#previewostfpscoresubtitleremoval) | Revisa cómo quedaría la partitura al añadir o quitar el subtítulo. | Compara el campo antes y después del cambio propuesto. |
| [previewOstfpScoreTitleEdit](#previewostfpscoretitleedit) | Revisa un cambio de título antes de confirmarlo. | Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados. |
| [readCoreSourceFramePositions](#readcoresourceframepositions) | Convertir eventos de la partitura con cambios de tempo en posiciones de audio | Integra los fotogramas a partir de los BPM originales y devuelve fracciones exactas y posiciones redondeadas. |
| [readCoreSourceTickPositions](#readcoresourcetickpositions) | Situar las notas WAV en el score desde el origen del audio | Convierte las posiciones de audio en fracciones reducidas de ticks de origen a través de cambios de tempo. |
| [readOstfpDocumentBytes](#readostfpdocumentbytes) | Extrae una partitura o documento auxiliar tal como se guardó. | Obtén sus bytes tras cotejar la ruta y la huella declaradas. |
| [removeCandidateProductionHostExtension](#removecandidateproductionhostextension) | Elimina del proyecto una extensión concreta del anfitrión. | Obtén el paquete sin la extensión identificada de forma inequívoca. |
| [removeOstfpDeviceAutomationPoint](#removeostfpdeviceautomationpoint) | Elimina un punto de automatización escalonada de un dispositivo. | Devuelve un OSTFP tras comprobar el ZIP original y eliminar el punto del Source Tick indicado, conservando los demás puntos. |
| [removeOstfpScoreSubtitle](#removeostfpscoresubtitle) | Elimina un subtítulo guardado. | Obtén el resultado sin el campo de subtítulo. |
| [replaceCandidatePackageTitleAndReissueEvidence](#replacecandidatepackagetitleandreissueevidence) | Mantén las pruebas vinculadas al Manifest actual después de renombrar un proyecto. | Obtén el paquete renombrado con los vínculos de las pruebas afectadas actualizados. |
| [replaceCandidateProductionHostExtension](#replacecandidateproductionhostextension) | Aplica al proyecto la configuración revisada de una extensión del anfitrión. | Obtén un paquete con los datos de la extensión actualizados. El anfitrión los interpreta y determina su compatibilidad. |
| [replaceCandidateScoreTitle](#replacecandidatescoretitle) | Cambia el título de la canción en la partitura. | Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente. |
| [replaceDraftPackageTitleAndReissueEvidence](#replacedraftpackagetitleandreissueevidence) | Mantén las pruebas vinculadas al Manifest actual después de renombrar un proyecto. | Obtén el paquete renombrado con los vínculos de las pruebas afectadas actualizados. |
| [replaceDraftScoreTitleAndReissueEvidence](#replacedraftscoretitleandreissueevidence) | Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes. | Aplica las ediciones de metadatos compatibles y reemite las pruebas. Las opciones de edición determinan el tratamiento de los renders asociados. |
| [replaceMinimalOstfpScoreTitle](#replaceminimalostfpscoretitle) | Cambia el título de la canción en la partitura. | Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente. |
| [replaceOstfpDeviceAutomationPoint](#replaceostfpdeviceautomationpoint) | Edita un punto guardado de la automatización escalonada de un dispositivo. | Devuelve un OSTFP tras comprobar el ZIP original y actualizar el valor normalizado del Source Tick indicado y el hash del documento Production. |
| [replaceOstfpPluginState](#replaceostfppluginstate) | Guarda el estado editado en una ranura de plug-in existente. | Devuelve un OSTFP tras comprobar el ZIP original y la identidad del dispositivo y reemplazar solo el recurso de estado exclusivo de esa ranura. |
| [replaceOstfpScoreSubtitle](#replaceostfpscoresubtitle) | Corrige el texto de un subtítulo existente. | Obtén el resultado con el subtítulo sustituido. |
| [replaceOstfpScoreTitle](#replaceostfpscoretitle) | Cambia el título de la canción en la partitura. | Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente. |
| [replaceOstfpSidechainGain](#replaceostfpsidechaingain) | Guardar la ganancia estática de la señal que llega al detector de un compresor u otro procesador | Verifique el ZIP de origen, el ID de conexión y el ID del dispositivo de destino para obtener un OSTFP con la ganancia de la conexión y el hash del documento Production actualizados. |
| [setCandidateScoreSubtitle](#setcandidatescoresubtitle) | Establece un subtítulo en una partitura 6.0 suelta o un paquete compatible. | Obtén el resultado editado por separado de la entrada original. |
| [setDraftScoreSubtitleAndReissueEvidence](#setdraftscoresubtitleandreissueevidence) | Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes. | Aplica las ediciones de metadatos compatibles y reemite las pruebas. Las opciones de edición determinan el tratamiento de los renders asociados. |
| [stageDraftTrackFreeze](#stagedrafttrackfreeze) | Guardar un render verificado como audio de congelación | Conserva los recursos originales y recibe un OSTFP candidato con el audio, las referencias del Manifest y el registro de Production. |
| [stageDraftTrackRerender](#stagedrafttrackrerender) | Cambiar una pista congelada a un render nuevo | Recibe un OSTFP candidato con la congelación reemplazada en la pista seleccionada y conserva el WAV anterior y las demás pistas. |
| [stageDraftTrackUnfreeze](#stagedrafttrackunfreeze) | Descongelar una pista y conservar los ajustes actuales de mezcla | Recibe un OSTFP candidato con un registro de congelación retirado y conserva los renders y las demás congelaciones. |
| [stageDraftTrackUnfreezeAll](#stagedrafttrackunfreezeall) | Descongelar todas las pistas del proyecto de una vez | Verifica todas las entradas originales y recibe un candidato de descongelación y una lista de pistas que conserva renders y ajustes. |
| [stageOstfpAudioVisitCompSelection](#stageostfpaudiovisitcompselection) | Usar otra toma o silencio en una repetición del tramo | Prepara un candidato que guarda el Comp de una Visit y conserva la selección predeterminada y las demás selecciones. |
| [stageOstfpNativeAudioRegionCrop](#stageostfpnativeaudioregioncrop) | Cambiar el cuadro inicial y la longitud reproducida de un WAV enlazado | Comprueba el identificador de origen y el rango de cuadros para preparar un candidato OSTFP. El anfitrión controla la confirmación y deshacer. |
| [stageOstfpNativeAudioRegionMove](#stageostfpnativeaudioregionmove) | Mover una región de audio enlazada a otra posición de la canción | Prepara un candidato OSTFP que empieza en el Tick de origen indicado. Se conservan la duración de la región y el recorte WAV. |
| [transferReviewedProductionHostExtension](#transferreviewedproductionhostextension) | Aplica al proyecto la configuración revisada de una extensión del anfitrión. | Obtén un paquete con los datos de la extensión actualizados. El anfitrión los interpreta y determina su compatibilidad. |
| [validateCandidateAudioModel](#validatecandidateaudiomodel) | Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas. | Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio. |
| [validateCandidateAudioTakeGroups](#validatecandidateaudiotakegroups) | Detecta referencias rotas a grupos de tomas o montajes antes de reproducir. | Localiza problemas de pertenencia y selección en un documento Production compatible. |
| [validateDraftAudioModel](#validatedraftaudiomodel) | Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas. | Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio. |
| [validateEditionOstfp](#validateeditionostfp) | Abrir un proyecto 6.0 y localizar problemas en tomas o documentos complementarios | Usar el informe para localizar el miembro del paquete y el JSON Pointer. |
| [validateOstfp](#validateostfp) | Explica en qué paso falló la apertura de un proyecto. | Consulta los diagnósticos para saber hasta dónde llegó la inspección del ZIP, Manifest y referencias. |
| [validateOstfpAudioModel](#validateostfpaudiomodel) | Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas. | Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio. |
| [validateOstfpAudioTakeGroups](#validateostfpaudiotakegroups) | Detecta referencias rotas a grupos de tomas o montajes antes de reproducir. | Localiza problemas de pertenencia y selección en un documento Production compatible. |
| [validateOstfpCoreResourceStructure](#validateostfpcoreresourcestructure) | Encuentra declaraciones de recursos inválidas en una partitura incluida. | Usa el miembro y la ubicación del diagnóstico para encontrar la declaración que debes corregir. |
| [validateOstfpManifestAssetStructure](#validateostfpmanifestassetstructure) | Detecta errores en listas de recursos y vínculos antes de cargarlos. | Localiza errores estructurales en las entradas de recursos y vínculos del Manifest. |
| [validateOstfpManifestStructure](#validateostfpmanifeststructure) | Valida el documento Manifest por separado. | Localiza problemas estructurales del Manifest por separado de la validación del paquete. |
| [validateOstfpResourceStructure](#validateostfpresourcestructure) | Examina las entradas de recursos de partituras y documentos DSP en conjunto. | Obtén los problemas estructurales agrupados por documento compatible. |
| [writeCandidateAudioCompSelection](#writecandidateaudiocompselection) | Cambia el montaje de audio que estará seleccionado al reabrir el proyecto. | Obtén el paquete con la selección actualizada. El motor de reproducción se encarga de ensamblar el audio. |
| [writeOstfpAudioCompSelection](#writeostfpaudiocompselection) | Cambia el montaje de audio que estará seleccionado al reabrir el proyecto. | Obtén el paquete con la selección actualizada. El motor de reproducción se encarga de ensamblar el audio. |
| [writeOstfpCompOutputVelocities](#writeostfpcompoutputvelocities) | Ajusta las velocidades de las notas de salida de un montaje aceptado. | Obtén una partitura o paquete con las velocidades de salida correspondientes actualizadas. |
| [writeOstfpNoteSplits](#writeostfpnotesplits) | Guarda divisiones de notas en un proyecto OSTFP que contiene recursos. | Comprueba la identidad y la estructura compatible del ZIP y obtén un ZIP con las notas divididas y sus vínculos actualizados. |
| [writeOstfpNoteVelocities](#writeostfpnotevelocities) | Guarda cambios de velocidad MIDI en un proyecto OSTFP. | Obtén un ZIP con las velocidades elegidas y los vínculos afectados actualizados para una disposición de paquete compatible. |
| [writeOstfpScaleAdditions](#writeostfpscaleadditions) | Guarda la escala acordada para que otra aplicación la lea sin la herramienta. | Obtén la partitura o paquete compatible con la escala añadida en el intervalo seleccionado. |
| [writeOstfpVelocityBatch](#writeostfpvelocitybatch) | Aplica cambios de velocidad MIDI en varios clips a la vez. | Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura. |

## addCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#addcandidateproductionhostextension) · [JA](../../../../ja/sdk/reference/javascript/archive.md#addcandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#addcandidateproductionhostextension)

**Cuándo usarla**　Guarda una nueva extensión del anfitrión en una sesión de producción existente.

**Qué se obtiene**　Obtén el paquete con la extensión añadida al documento Production compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Añadir una nueva extensión de alojamiento a un miembro de Producción candidato existente.

~~~js
await addCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6850) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1672)

## addOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/javascript/archive.md#addostfpscoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/archive.md#addostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#addostfpscoresubtitle)

**Cuándo usarla**　Añade un subtítulo a una partitura que aún no lo tiene.

**Qué se obtiene**　Obtén los bytes de la partitura o del proyecto con el subtítulo añadido.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Añadir un subtitulo de puntuación perdido y reincorporar a compañeros de OSTFP apoyados.

~~~js
await addOstfpScoreSubtitle(source, expected, subtitle, limits)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6055) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## appendCandidateHistorySnapshotAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [JA](../../../../ja/sdk/reference/javascript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#appendcandidatehistorysnapshotandreissueevidence)

**Cuándo usarla**　Guarda un punto de control para recuperar el proyecto actual.

**Qué se obtiene**　Guarda el ZIP de entrada como historial con nombre. Las operaciones que reemiten pruebas actualizan también los materiales correspondientes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Añadir un punto de verificación del candidato y revisar explícitamente la evidencia afectada.

~~~js
await appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)
~~~

**Devuelve** `Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3564) · [Contrato de la operación](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## assessOstfpNativeRestore

[EN](../../../../en/sdk/reference/javascript/archive.md#assessostfpnativerestore) · [JA](../../../../ja/sdk/reference/javascript/archive.md#assessostfpnativerestore) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#assessostfpnativerestore)

**Cuándo usarla**　Comprueba los requisitos antes de restaurar el estado de un complemento en otro host.

**Qué se obtiene**　Comprueba el OSTFP original, el dispositivo, el motor y el estado guardado, y comunica el motivo de rechazo o la próxima comprobación.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Vincula el motor observado por el host con un dispositivo guardado activo y un archivo exacto.

~~~js
await assessOstfpNativeRestore(project, request)
~~~

**Devuelve** `Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...`

[Declaración](../../../../../../sdk/typescript/src/ostfp-native-restore.ts#L18) · [Contrato de la operación](../../API_REFERENCE.md#assess-native-restoration-before-applying-state) · [Ejemplo de uso](../../../../../../examples/sdk/check-native-restore-preflight.mjs#L17)

## attachDraftPackageEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#attachdraftpackageevidence) · [JA](../../../../ja/sdk/reference/javascript/archive.md#attachdraftpackageevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#attachdraftpackageevidence)

**Cuándo usarla**　Adjunta pruebas al proyecto e identifica el material al que se refieren.

**Qué se obtiene**　Vincula la evidencia a su fuente e indica su función al añadirla al paquete.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Autor y añadir un proyecto de prueba activo sin vincular su propia identidad ZIP.

~~~js
await attachDraftPackageEvidence(source, limits, role, id, path, maxDocumentBytes)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3519) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3753)

## AudioModelPlaybackError

[EN](../../../../en/sdk/reference/javascript/archive.md#audiomodelplaybackerror) · [JA](../../../../ja/sdk/reference/javascript/archive.md#audiomodelplaybackerror) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#audiomodelplaybackerror)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~js
AudioModelPlaybackError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `new AudioModelPlaybackError(reason, renderId, editPlanId, sourceTick, interval)` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L5750) · [Contrato de la operación](../../API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## bindOstfpProductionWave

[EN](../../../../en/sdk/reference/javascript/archive.md#bindostfpproductionwave) · [JA](../../../../ja/sdk/reference/javascript/archive.md#bindostfpproductionwave) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#bindostfpproductionwave)

**Cuándo usarla**　Volver a usar en el paquete el WAV original sin vincular.

**Qué se obtiene**　Obtener un OSTFP con el vínculo de Manifest tras cotejar el ZIP y el WAV originales y conservar las referencias de Production.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara el PCM WAVE original verificado para un recurso de audio Production sin vincular.

~~~js
await bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, wav, review)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/production-audio.ts#L66) · [Contrato de la operación](../../API_REFERENCE.md#bind-the-original-production-wav) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L61)

## clearOstfpAudioVisitCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#clearostfpaudiovisitcompselection) · [JA](../../../../ja/sdk/reference/javascript/archive.md#clearostfpaudiovisitcompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#clearostfpaudiovisitcompselection)

**Cuándo usarla**　Volver al Comp predeterminado del Take Group en una Visit.

**Qué se obtiene**　Prepara un candidato que quita la selección de una Visit y conserva las otras selecciones.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Elimina una selección para una Visit finita y reproduce la selección guardada del Take Group.

~~~js
await clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, maxChecks, review)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/production-audio.ts#L160) · [Contrato de la operación](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L50)

## extractOstfpInterchangeOriginal

[EN](../../../../en/sdk/reference/javascript/archive.md#extractostfpinterchangeoriginal) · [JA](../../../../ja/sdk/reference/javascript/archive.md#extractostfpinterchangeoriginal) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#extractostfpinterchangeoriginal)

**Cuándo usarla**　Recupera el archivo externo original conservado al importar.

**Qué se obtiene**　Obtén los bytes y la identidad de la fuente elegida en su formato original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Extraer uno explicitamente conservado Interchange original sin transformar sus bytes.

~~~js
await extractOstfpInterchangeOriginal(source, limits, sourceId)
~~~

**Devuelve** `Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3208) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1298)

## insertOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/javascript/archive.md#insertostfpdeviceautomationpoint) · [JA](../../../../ja/sdk/reference/javascript/archive.md#insertostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#insertostfpdeviceautomationpoint)

**Cuándo usarla**　Añade un punto de automatización escalonada de un dispositivo en un Source Tick libre.

**Qué se obtiene**　Devuelve un OSTFP tras comprobar el ZIP original y añadir un valor normalizado en la posición indicada, conservando los puntos existentes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un nuevo punto normalizado en un Source Tick libre de un carril de automatización escalonada guardado para un dispositivo.

~~~js
await insertOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6744) · [Contrato de la operación](../../API_REFERENCE.md#insert-a-saved-device-automation-point) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L31)

## inspectCandidateAudioCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectcandidateaudiocompselection) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectcandidateaudiocompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectcandidateaudiocompselection)

**Cuándo usarla**　Identifica qué renders dependen de la toma vocal seleccionada.

**Qué se obtiene**　Obtén el ID del montaje guardado y las referencias de render que requieren revisión.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Inspectar las referencias de Render salvas antes de cambiar la selección de Audio Comp por defecto.

~~~js
await inspectCandidateAudioCompSelection(source, limits, groupId, compId)
~~~

**Devuelve** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6514) · [Contrato de la operación](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1179)

## inspectDraftOstfpTrackFreezes

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectdraftostfptrackfreezes) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectdraftostfptrackfreezes) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectdraftostfptrackfreezes)

**Cuándo usarla**　Comprobar si una congelación guardada coincide con su intervalo de reproducción.

**Qué se obtiene**　Compara las referencias del Manifest y los cuadros del PCM incrustado con los derivados del tempo, y devuelve las discrepancias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Comprueba el render incrustado y el número de cuadros esperado de un borrador de congelación sin reproducir ni reescribir el proyecto.

~~~js
await inspectDraftOstfpTrackFreezes(source, limits, externalAssets)
~~~

**Devuelve** `Promise<DraftOstfpTrackFreezeInspection>`

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L149) · [Contrato de la operación](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L82)

## inspectDraftTrackFreezes

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectdrafttrackfreezes) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectdrafttrackfreezes) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectdrafttrackfreezes)

**Cuándo usarla**　Mostrar la congelación guardada en un DAW y comprobar referencias rotas.

**Qué se obtiene**　Obtén la pista congelada, el ID del recurso, el tick final y problemas de frescura del Score o de las declaraciones.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Contrasta los registros de congelación guardados con las entradas de Production declaradas y un resumen del Score conocido de forma independiente.

~~~js
inspectDraftTrackFreezes(source, maxByteLength, activeScoreSha256)
~~~

**Devuelve** `DraftTrackFreezeInspection`

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L93) · [Contrato de la operación](../../API_REFERENCE.md#inspect-draft-track-freeze-declarations) · [Ejemplo de uso](../../../../../../examples/sdk/track-freeze/inspect.mjs#L9)

## inspectEditionOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#inspecteditionostfp) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspecteditionostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspecteditionostfp)

**Cuándo usarla**　Abre un proyecto del formato publicado 6.0 con sus documentos asociados.

**Qué se obtiene**　Accede al proyecto tras comprobar el Manifest 2.0.0 y sus vínculos con los documentos compatibles.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Abre un paquete de edición para inspección solo de lectura, incluyendo todos los formularios de compañero apoyados.

~~~js
await inspectEditionOstfp(source, limits, externalAssets)
~~~

**Devuelve** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3404) · [Contrato de la operación](../../API_REFERENCE.md#inspect-the-active-generation-snapshot) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-adoption.mjs#L18)

## inspectNativeOstfpCandidate

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectnativeostfpcandidate) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectnativeostfpcandidate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectnativeostfpcandidate)

**Cuándo usarla**　Abre un proyecto de una versión candidata o de borrador concreta.

**Qué se obtiene**　Examina el contenido compatible y accede al paquete original y sus documentos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Abre el paquete de candidatos M5 dentro del contrato de compañero despojado.

~~~js
await inspectNativeOstfpCandidate(source, limits)
~~~

**Devuelve** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3398) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/check_candidate_score_roundtrip.mjs#L69)

## inspectNativeOstfpDraft

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectnativeostfpdraft) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectnativeostfpdraft) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectnativeostfpdraft)

**Cuándo usarla**　Abre un proyecto de una versión candidata o de borrador concreta.

**Qué se obtiene**　Examina el contenido compatible y accede al paquete original y sus documentos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Abre un paquete de proyecto 1 y conserve los bytes exatos de miembros externos y históricos.

~~~js
await inspectNativeOstfpDraft(source, limits)
~~~

**Devuelve** `Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3392) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1040)

## inspectOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfp) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfp)

**Cuándo usarla**　Explora la partitura y los recursos de un proyecto.

**Qué se obtiene**　Abre el proyecto con la operación de su versión para examinar partitura, miembros y referencias conservando los bytes originales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Inspectar un paquete limitado Manifest 1.4.0 / Score 5.4.0 sin escribir en el disco.

~~~js
await inspectOstfp(source, limits)
~~~

**Devuelve** `Promise<OpenedOstfp>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3146) · [Contrato de la operación](../../API_REFERENCE.md#read-a-retained-dsp-alternative) · [Ejemplo de uso](../../../../../../examples/sdk/check-adoption.mjs#L41)

## inspectOstfpAudioCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpaudiocompselection) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpaudiocompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpaudiocompselection)

**Cuándo usarla**　Identifica qué renders dependen de la toma vocal seleccionada.

**Qué se obtiene**　Obtén el ID del montaje guardado y las referencias de render que requieren revisión.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Inspeccione una selección de OSTFP 1.4.0 Audio Comp fijo antes de salvarlo.

~~~js
await inspectOstfpAudioCompSelection(source, limits, groupId, compId)
~~~

**Devuelve** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6521) · [Contrato de la operación](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1043)

## inspectOstfpHostInventory

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfphostinventory) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfphostinventory) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfphostinventory)

**Cuándo usarla**　Enumera los documentos y recursos que debe manejar el anfitrión antes de cargar el proyecto.

**Qué se obtiene**　Enumera el contenido del paquete. El anfitrión obtiene los recursos externos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Devolver la combinación de versión salvada y los objetivos vinculantes locales de un OSTFP inspeccionado.

~~~js
await inspectOstfpHostInventory(project)
~~~

**Devuelve** `Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>`

[Declaración](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L17) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L124)

## inspectOstfpMigrationSource

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpmigrationsource) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpmigrationsource) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpmigrationsource)

**Cuándo usarla**　Evalúa un proyecto antiguo antes de migrarlo.

**Qué se obtiene**　Examina el original, las versiones de partitura y paquete, los documentos, los recursos y los impedimentos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Inspecciona la entrada de migración sin cambiar los bajos o versiones del paquete original.

~~~js
await inspectOstfpMigrationSource(source, limits)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L4871) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L840)

## inspectOstfpPrefix

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpprefix) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpprefix) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpprefix)

**Cuándo usarla**　Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.

**Qué se obtiene**　Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Reconocer los dos primeros registros locales. Mantenga la entrada sin extraer a los miembros.

~~~js
inspectOstfpPrefix(source, maxByteLength)
~~~

**Devuelve** `OstfpPrefixInspection`

[Declaración](../../../../../../sdk/typescript/src/ostfp.ts#L11) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspectOstfpProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpproductionhostextension) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpproductionhostextension)

**Cuándo usarla**　Entrega los datos de una extensión del anfitrión a un adaptador compatible.

**Qué se obtiene**　Identifica los datos de la extensión y su documento. El adaptador interpreta el formato interno.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Lea una extensión de host de Producción opaca sin cambiar el paquete o sus bytes de fuente.

~~~js
await inspectOstfpProductionHostExtension(source, limits, namespace, version, options)
~~~

**Devuelve** `Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6341) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1622)

## inspectOstfpToolsEditScope

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfptoolseditscope) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfptoolseditscope) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfptoolseditscope)

**Cuándo usarla**　Comprueba los documentos adjuntos antes de solicitar cambios de velocidad, escala o división de notas.

**Qué se obtiene**　Obtén la identidad del OSTFP y la ruta, función y motivo de cada documento que requiere revisión.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Inspecciona las dependencias de edición y admite bytes externos autorizados para los paquetes de edición.

~~~js
await inspectOstfpToolsEditScope(source, limits, options)
~~~

**Devuelve** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6309) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L616)

## inspectOstfpVelocityEditScope

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectostfpvelocityeditscope) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectostfpvelocityeditscope) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectostfpvelocityeditscope)

**Cuándo usarla**　Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete.

**Qué se obtiene**　Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

Inspectar el paquete y los requisitos de revisión del compañero antes de proponer una edición de velocidad.

~~~js
await inspectOstfpVelocityEditScope(source, limits, options)
~~~

**Devuelve** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6331) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L619)

## inspectSuppliedOstfpExternalAsset

[EN](../../../../en/sdk/reference/javascript/archive.md#inspectsuppliedostfpexternalasset) · [JA](../../../../ja/sdk/reference/javascript/archive.md#inspectsuppliedostfpexternalasset) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#inspectsuppliedostfpexternalasset)

**Cuándo usarla**　Verifica si un recurso de audio obtenido por separado es el que pide el proyecto.

**Qué se obtiene**　Compara los bytes ya obtenidos por el anfitrión con la declaración. La aplicación controla la descarga.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Bytes de verificación suministrados por un anfitrión después de la autorización, sin capturar el URI.

~~~js
await inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>`

[Declaración](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L41) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-map.mjs#L78)

## materializeOstfpHarmonyCandidate

[EN](../../../../en/sdk/reference/javascript/archive.md#materializeostfpharmonycandidate) · [JA](../../../../ja/sdk/reference/javascript/archive.md#materializeostfpharmonycandidate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#materializeostfpharmonycandidate)

**Cuándo usarla**　Quiero aplicar un candidato de acordes a una copia de un OSTFP existente.

**Qué se obtiene**　Comprueba las identidades del OSTFP y del Core y devuelve los bytes con las referencias de producción y los hashes del manifiesto actualizados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Devuelve un OSTFP 2.0 nuevo tras comprobar el candidato de armonía y la identidad del ZIP original.

~~~js
await materializeOstfpHarmonyCandidate(source, expected, limits, request, candidate)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6161) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.mjs#L125)

## materializeOstfpMelodyCandidate

[EN](../../../../en/sdk/reference/javascript/archive.md#materializeostfpmelodycandidate) · [JA](../../../../ja/sdk/reference/javascript/archive.md#materializeostfpmelodycandidate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#materializeostfpmelodycandidate)

**Cuándo usarla**　Aplicar un candidato de melodía a un clip de un proyecto existente.

**Qué se obtiene**　Verifica las identidades del OSTFP y del Core originales, y recibe un OSTFP nuevo que conserva las rutas compatibles y los adjuntos.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Devuelve un OSTFP 2.0 nuevo con las notas de melodía en un clip y actualiza los vínculos de Production con solo rutas de mezcla.

~~~js
await materializeOstfpMelodyCandidate(source, expected, limits, request, candidate)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6174) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-melody.mjs#L21)

## materializeOstfpPhraseCandidate

[EN](../../../../en/sdk/reference/javascript/archive.md#materializeostfpphrasecandidate) · [JA](../../../../ja/sdk/reference/javascript/archive.md#materializeostfpphrasecandidate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#materializeostfpphrasecandidate)

**Cuándo usarla**　Aplicar una frase de tres partes a un proyecto existente en una sola edición.

**Qué se obtiene**　Comprueba el OSTFP y el Core originales, adopta las tres propuestas y devuelve otro OSTFP que conserva las rutas del mezclador compatibles y los adjuntos vinculados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Devuelve un OSTFP 2.0 con las tres partes verificadas y actualiza la referencia de Production cuando solo contiene enrutamiento.

~~~js
await materializeOstfpPhraseCandidate(source, expected, limits, request, candidate)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6187) · [Contrato de la operación](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.mjs#L160)

## openProject

[EN](../../../../en/sdk/reference/javascript/archive.md#openproject) · [JA](../../../../ja/sdk/reference/javascript/archive.md#openproject) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#openproject)

**Cuándo usarla**　Abre en el editor el archivo .ostf o .ostfp elegido por el usuario.

**Qué se obtiene**　Detecta el formato y la versión en los bytes. Accede a la partitura suelta o usa el identificador del paquete para consultar la partitura y los recursos internos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Abre un puntuación independiente o un OSTFP por sus bytes y edición declarada.

~~~js
await openProject(source, limits)
~~~

**Devuelve** `Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3174) · [Contrato de la operación](../../API_REFERENCE.md#edition-companion-resources) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.mjs#L105)

## OstfpVelocityEditReviewError

[EN](../../../../en/sdk/reference/javascript/archive.md#ostfpvelocityeditreviewerror) · [JA](../../../../ja/sdk/reference/javascript/archive.md#ostfpvelocityeditreviewerror) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#ostfpvelocityeditreviewerror)

**Cuándo usarla**　Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete.

**Qué se obtiene**　Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

~~~js
OstfpVelocityEditReviewError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `new OstfpVelocityEditReviewError(reviews)` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6301) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## packageScore

[EN](../../../../en/sdk/reference/javascript/archive.md#packagescore) · [JA](../../../../ja/sdk/reference/javascript/archive.md#packagescore) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#packagescore)

**Cuándo usarla**　Entrega una partitura suelta en formato de proyecto.

**Qué se obtiene**　Obtén un OSTFP releído que conserva la partitura original e incorpora un Manifest.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Crea un OSTFP de tres miembros de una puntuación independiente, preservando sus bajetas originales.

~~~js
await packageScore(source, limits, projectId, title)
~~~

**Devuelve** `Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3153) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-adoption.mjs#L17)

## preflightEditionOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#preflighteditionostfp) · [JA](../../../../ja/sdk/reference/javascript/archive.md#preflighteditionostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#preflighteditionostfp)

**Cuándo usarla**　Consultar operaciones disponibles y verificaciones antes de abrir un OSTFP.

**Qué se obtiene**　Evaluar por separado la conservación, la lectura, la preescucha, la edición, el renderizado y la ejecución en tiempo real.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Evalúa la apertura y la preservación exacta de los bytes. Puede solicitar de forma opcional un resumen de la partitura verificada por separado.

~~~js
await preflightEditionOstfp(source, limits, externalAssets, options)
~~~

**Devuelve** `Promise<EditionOstfpPreflight>`

[Declaración](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L147) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L161)

## previewOstfpScoreSubtitleAddition

[EN](../../../../en/sdk/reference/javascript/archive.md#previewostfpscoresubtitleaddition) · [JA](../../../../ja/sdk/reference/javascript/archive.md#previewostfpscoresubtitleaddition) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#previewostfpscoresubtitleaddition)

**Cuándo usarla**　Revisa la adición de un subtítulo a una canción que no lo tiene.

**Qué se obtiene**　Obtén una vista previa que puedes contrastar con la identidad del original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Preview el impacto del paquete de la inserción de un subtitulo de puntuación ausente.

~~~js
await previewOstfpScoreSubtitleAddition(source, subtitle, limits)
~~~

**Devuelve** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L5966) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleEdit

[EN](../../../../en/sdk/reference/javascript/archive.md#previewostfpscoresubtitleedit) · [JA](../../../../ja/sdk/reference/javascript/archive.md#previewostfpscoresubtitleedit) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#previewostfpscoresubtitleedit)

**Cuándo usarla**　Revisa la sustitución de un subtítulo existente.

**Qué se obtiene**　Compara el original con la vista previa del nuevo subtítulo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

El inventario digestiona los vínculos afectados por la sustitución de un subtitulo de puntuación existente.

~~~js
await previewOstfpScoreSubtitleEdit(source, subtitle, limits)
~~~

**Devuelve** `Promise<Readonly<OstfpScoreSubtitleEditPreview>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L5957) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleRemoval

[EN](../../../../en/sdk/reference/javascript/archive.md#previewostfpscoresubtitleremoval) · [JA](../../../../ja/sdk/reference/javascript/archive.md#previewostfpscoresubtitleremoval) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#previewostfpscoresubtitleremoval)

**Cuándo usarla**　Revisa cómo quedaría la partitura al añadir o quitar el subtítulo.

**Qué se obtiene**　Compara el campo antes y después del cambio propuesto.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Preview el impacto del paquete de la eliminación de un subtitulo de puntuación existente.

~~~js
await previewOstfpScoreSubtitleRemoval(source, limits)
~~~

**Devuelve** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L5975) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreTitleEdit

[EN](../../../../en/sdk/reference/javascript/archive.md#previewostfpscoretitleedit) · [JA](../../../../ja/sdk/reference/javascript/archive.md#previewostfpscoretitleedit) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#previewostfpscoretitleedit)

**Cuándo usarla**　Revisa un cambio de título antes de confirmarlo.

**Qué se obtiene**　Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Inventario de los vínculos digestivos nativos verificados afectados por un título de puntuación.

~~~js
await previewOstfpScoreTitleEdit(source, title, limits)
~~~

**Devuelve** `Promise<Readonly<OstfpScoreTitleEditPreview>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L5948) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1150)

## readCoreSourceFramePositions

[EN](../../../../en/sdk/reference/javascript/archive.md#readcoresourceframepositions) · [JA](../../../../ja/sdk/reference/javascript/archive.md#readcoresourceframepositions) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#readcoresourceframepositions)

**Cuándo usarla**　Convertir eventos de la partitura con cambios de tempo en posiciones de audio.

**Qué se obtiene**　Integra los fotogramas a partir de los BPM originales y devuelve fracciones exactas y posiciones redondeadas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Convierte Source Ticks ordenados en fracciones exactas e índices de muestreo a la frecuencia elegida. Redondea los empates al par.

~~~js
readCoreSourceFramePositions(source, sourceTicks, sampleRateHz, maxInputBytes, maxChecks)
~~~

**Devuelve** `readonly CoreSourceFramePosition[]`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L1569) · [Contrato de la operación](../../API_REFERENCE.md#map-saved-source-ticks-to-sample-frames) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-adoption.mjs#L30)

## readCoreSourceTickPositions

[EN](../../../../en/sdk/reference/javascript/archive.md#readcoresourcetickpositions) · [JA](../../../../ja/sdk/reference/javascript/archive.md#readcoresourcetickpositions) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#readcoresourcetickpositions)

**Cuándo usarla**　Situar las notas WAV en el score desde el origen del audio.

**Qué se obtiene**　Convierte las posiciones de audio en fracciones reducidas de ticks de origen a través de cambios de tempo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Convierte marcos de audio en orden no decreciente a partir de un tick de origen explícito mediante el mapa de tempo escrito.

~~~js
readCoreSourceTickPositions(source, audioFrames, sampleRateHz, originSourceTick, maxInputBytes, maxChecks)
~~~

**Devuelve** `readonly CoreSourceTickPosition[]`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L1602) · [Ejemplo de uso](../../../../../../examples/sdk/preview-audio-note-alignment.mjs#L100)

## readOstfpDocumentBytes

[EN](../../../../en/sdk/reference/javascript/archive.md#readostfpdocumentbytes) · [JA](../../../../ja/sdk/reference/javascript/archive.md#readostfpdocumentbytes) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#readostfpdocumentbytes)

**Cuándo usarla**　Extrae una partitura o documento auxiliar tal como se guardó.

**Qué se obtiene**　Obtén sus bytes tras cotejar la ruta y la huella declaradas.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Lea uno de los resultados o compañeros únicamente declarados por su camino y digestión exactos almacenados.

~~~js
await readOstfpDocumentBytes(source, limits, path)
~~~

**Devuelve** `Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L4847) · [Contrato de la operación](../../API_REFERENCE.md#read-a-declared-ostfp-document) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L60)

## removeCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#removecandidateproductionhostextension) · [JA](../../../../ja/sdk/reference/javascript/archive.md#removecandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#removecandidateproductionhostextension)

**Cuándo usarla**　Elimina del proyecto una extensión concreta del anfitrión.

**Qué se obtiene**　Obtén el paquete sin la extensión identificada de forma inequívoca.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Remover una extensión de host únicamente identificada de la Producción candidato.

~~~js
await removeCandidateProductionHostExtension(source, expected, limits, namespace, version)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6880) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1679)

## removeOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/javascript/archive.md#removeostfpdeviceautomationpoint) · [JA](../../../../ja/sdk/reference/javascript/archive.md#removeostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#removeostfpdeviceautomationpoint)

**Cuándo usarla**　Elimina un punto de automatización escalonada de un dispositivo.

**Qué se obtiene**　Devuelve un OSTFP tras comprobar el ZIP original y eliminar el punto del Source Tick indicado, conservando los demás puntos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara la eliminación de un punto de un carril de automatización escalonada guardado que contiene al menos dos puntos.

~~~js
await removeOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6752) · [Contrato de la operación](../../API_REFERENCE.md#remove-a-saved-device-automation-point) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L46)

## removeOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/javascript/archive.md#removeostfpscoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/archive.md#removeostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#removeostfpscoresubtitle)

**Cuándo usarla**　Elimina un subtítulo guardado.

**Qué se obtiene**　Obtén el resultado sin el campo de subtítulo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Remove un subtitulo de puntuación existente y reúne a compañeros de OSTFP apoyados.

~~~js
await removeOstfpScoreSubtitle(source, expected, limits)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6062) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidatePackageTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#replacecandidatepackagetitleandreissueevidence) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replacecandidatepackagetitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacecandidatepackagetitleandreissueevidence)

**Cuándo usarla**　Mantén las pruebas vinculadas al Manifest actual después de renombrar un proyecto.

**Qué se obtiene**　Obtén el paquete renombrado con los vínculos de las pruebas afectadas actualizados.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Redigir el título del candidato Manifest y revisar explícitamente su evidencia incorporada.

~~~js
await replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3555) · [Contrato de la operación](../../API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_tempo_save.mjs#L201)

## replaceCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#replacecandidateproductionhostextension) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replacecandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacecandidateproductionhostextension)

**Cuándo usarla**　Aplica al proyecto la configuración revisada de una extensión del anfitrión.

**Qué se obtiene**　Obtén un paquete con los datos de la extensión actualizados. El anfitrión los interpreta y determina su compatibilidad.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Reemplazar una carga de pago opaca existente en un candidato OSTFP sin reincorporar Score.

~~~js
await replaceCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6842) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1684)

## replaceCandidateScoreTitle

[EN](../../../../en/sdk/reference/javascript/archive.md#replacecandidatescoretitle) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replacecandidatescoretitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacecandidatescoretitle)

**Cuándo usarla**　Cambia el título de la canción en la partitura.

**Qué se obtiene**　Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Redigir el título de la puntuación en un candidato OSTFP dentro del contrato de reescritura de metadatos descifrados.

~~~js
await replaceCandidateScoreTitle(source, limits, title)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3574) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L20)

## replaceDraftPackageTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#replacedraftpackagetitleandreissueevidence) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replacedraftpackagetitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacedraftpackagetitleandreissueevidence)

**Cuándo usarla**　Mantén las pruebas vinculadas al Manifest actual después de renombrar un proyecto.

**Qué se obtiene**　Obtén el paquete renombrado con los vínculos de las pruebas afectadas actualizados.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Redigir el título del Manifiesto y reescrever explícitamente cada evidencia vinculante incorporada.

~~~js
await replaceDraftPackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3539) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4079)

## replaceDraftScoreTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#replacedraftscoretitleandreissueevidence) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replacedraftscoretitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replacedraftscoretitleandreissueevidence)

**Cuándo usarla**　Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes.

**Qué se obtiene**　Aplica las ediciones de metadatos compatibles y reemite las pruebas. Las opciones de edición determinan el tratamiento de los renders asociados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Redigir el título de la puntuación, reprimir a los compañeros permitidos y reescribir las pruebas.

~~~js
await replaceDraftScoreTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes, options)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3546) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3755)

## replaceMinimalOstfpScoreTitle

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceminimalostfpscoretitle) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replaceminimalostfpscoretitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceminimalostfpscoretitle)

**Cuándo usarla**　Cambia el título de la canción en la partitura.

**Qué se obtiene**　Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Produce un nuevo OSTFP mínimo con un título de puntuación cambiado y que se ajusta a la digestión del Manifiesto.

~~~js
await replaceMinimalOstfpScoreTitle(source, expected, title, limits)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6034) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfpdeviceautomationpoint) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfpdeviceautomationpoint)

**Cuándo usarla**　Edita un punto guardado de la automatización escalonada de un dispositivo.

**Qué se obtiene**　Devuelve un OSTFP tras comprobar el ZIP original y actualizar el valor normalizado del Source Tick indicado y el hash del documento Production.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un cambio de valor normalizado en un Source Tick existente de un carril de automatización escalonada guardado para un dispositivo.

~~~js
await replaceOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6736) · [Contrato de la operación](../../API_REFERENCE.md#replace-a-saved-device-automation-point) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L16)

## replaceOstfpPluginState

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfppluginstate) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfppluginstate) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfppluginstate)

**Cuándo usarla**　Guarda el estado editado en una ranura de plug-in existente.

**Qué se obtiene**　Devuelve un OSTFP tras comprobar el ZIP original y la identidad del dispositivo y reemplazar solo el recurso de estado exclusivo de esa ranura.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara el reemplazo de un estado de plug-in nativo vinculado exclusivamente a una ranura en OSTFP 2.0.

~~~js
await replaceOstfpPluginState(source, expected, limits, channelId, deviceId, pluginFormat, pluginId, state)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6606) · [Contrato de la operación](../../API_REFERENCE.md#replace-saved-plug-in-state) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_opaque_plugin_state.mjs#L16)

## replaceOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfpscoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfpscoresubtitle)

**Cuándo usarla**　Corrige el texto de un subtítulo existente.

**Qué se obtiene**　Obtén el resultado con el subtítulo sustituido.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Reemplaza un subtitulo de puntuación existente y reúne a compañeros de OSTFP apoyados.

~~~js
await replaceOstfpScoreSubtitle(source, expected, subtitle, limits)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6048) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpScoreTitle

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfpscoretitle) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfpscoretitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfpscoretitle)

**Cuándo usarla**　Cambia el título de la canción en la partitura.

**Qué se obtiene**　Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Substituir un título de puntuación en OSTFP mientras se mantienen todos los activos y obligaciones locales declarados.

~~~js
await replaceOstfpScoreTitle(source, expected, title, limits)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6041) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1163)

## replaceOstfpSidechainGain

[EN](../../../../en/sdk/reference/javascript/archive.md#replaceostfpsidechaingain) · [JA](../../../../ja/sdk/reference/javascript/archive.md#replaceostfpsidechaingain) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#replaceostfpsidechaingain)

**Cuándo usarla**　Guardar la ganancia estática de la señal que llega al detector de un compresor u otro procesador.

**Qué se obtiene**　Verifique el ZIP de origen, el ID de conexión y el ID del dispositivo de destino para obtener un OSTFP con la ganancia de la conexión y el hash del documento Production actualizados.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un cambio de ganancia estática en una conexión de cadena lateral de Production guardada.

~~~js
await replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, gainDb)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6679) · [Contrato de la operación](../../API_REFERENCE.md#edit-a-saved-sidechain-connection-gain) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check-shared-sidechain-hosts.mjs#L26)

## setCandidateScoreSubtitle

[EN](../../../../en/sdk/reference/javascript/archive.md#setcandidatescoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/archive.md#setcandidatescoresubtitle) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#setcandidatescoresubtitle)

**Cuándo usarla**　Establece un subtítulo en una partitura 6.0 suelta o un paquete compatible.

**Qué se obtiene**　Obtén el resultado editado por separado de la entrada original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Configure un subtitulo de puntuación del candidato, o elimine agregando nulo.

~~~js
await setCandidateScoreSubtitle(source, limits, subtitle)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3580) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/edit_candidate_subtitle_with_local_asset.mjs#L24)

## setDraftScoreSubtitleAndReissueEvidence

[EN](../../../../en/sdk/reference/javascript/archive.md#setdraftscoresubtitleandreissueevidence) · [JA](../../../../ja/sdk/reference/javascript/archive.md#setdraftscoresubtitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#setdraftscoresubtitleandreissueevidence)

**Cuándo usarla**　Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes.

**Qué se obtiene**　Aplica las ediciones de metadatos compatibles y reemite las pruebas. Las opciones de edición determinan el tratamiento de los renders asociados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Configure un proyecto de subtitulo Score, o eliminarlo al suministrar null.

~~~js
await setDraftScoreSubtitleAndReissueEvidence(source, limits, subtitle, newIds, maxDocumentBytes, options)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3586) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3760)

## stageDraftTrackFreeze

[EN](../../../../en/sdk/reference/javascript/archive.md#stagedrafttrackfreeze) · [JA](../../../../ja/sdk/reference/javascript/archive.md#stagedrafttrackfreeze) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stagedrafttrackfreeze)

**Cuándo usarla**　Guardar un render verificado como audio de congelación.

**Qué se obtiene**　Conserva los recursos originales y recibe un OSTFP candidato con el audio, las referencias del Manifest y el registro de Production.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un PCM WAVE renderizado externamente como borrador explícito de congelación. El host controla el guardado condicional.

~~~js
await stageDraftTrackFreeze(source, limits, request, render, externalAssets)
~~~

**Devuelve** `Promise<DraftTrackFreezeStaging>`

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L205) · [Contrato de la operación](../../API_REFERENCE.md#stage-an-externally-rendered-track-freeze) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L94)

## stageDraftTrackRerender

[EN](../../../../en/sdk/reference/javascript/archive.md#stagedrafttrackrerender) · [JA](../../../../ja/sdk/reference/javascript/archive.md#stagedrafttrackrerender) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stagedrafttrackrerender)

**Cuándo usarla**　Cambiar una pista congelada a un render nuevo.

**Qué se obtiene**　Recibe un OSTFP candidato con la congelación reemplazada en la pista seleccionada y conserva el WAV anterior y las demás pistas.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Reemplaza una congelación guardada con un render nuevo del host y conserva el WAVE anterior para las referencias existentes.

~~~js
await stageDraftTrackRerender(source, limits, request, render, externalAssets)
~~~

**Devuelve** `Promise<DraftTrackFreezeStaging>`

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L213) · [Contrato de la operación](../../API_REFERENCE.md#replace-an-existing-freeze-render) · [Ejemplo de uso](../../../../../../examples/sdk/track-freeze/check-host.mjs#L152)

## stageDraftTrackUnfreeze

[EN](../../../../en/sdk/reference/javascript/archive.md#stagedrafttrackunfreeze) · [JA](../../../../ja/sdk/reference/javascript/archive.md#stagedrafttrackunfreeze) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stagedrafttrackunfreeze)

**Cuándo usarla**　Descongelar una pista y conservar los ajustes actuales de mezcla.

**Qué se obtiene**　Recibe un OSTFP candidato con un registro de congelación retirado y conserva los renders y las demás congelaciones.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara la retirada de un registro de congelación y conserva el render y todos los ajustes de mezcla existentes.

~~~js
await stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256, externalAssets)
~~~

**Devuelve** `Promise<DraftTrackUnfreezeStaging>`

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L311) · [Contrato de la operación](../../API_REFERENCE.md#stage-an-unfreeze-without-deleting-the-render) · [Ejemplo de uso](../../../../../../examples/sdk/check-mpe-frozen-handoff.mjs#L138)

## stageDraftTrackUnfreezeAll

[EN](../../../../en/sdk/reference/javascript/archive.md#stagedrafttrackunfreezeall) · [JA](../../../../ja/sdk/reference/javascript/archive.md#stagedrafttrackunfreezeall) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stagedrafttrackunfreezeall)

**Cuándo usarla**　Descongelar todas las pistas del proyecto de una vez.

**Qué se obtiene**　Verifica todas las entradas originales y recibe un candidato de descongelación y una lista de pistas que conserva renders y ajustes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Valida todas las pistas congeladas guardadas y limpia sus registros en un candidato que conserva todos los renders.

~~~js
await stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256, externalAssets)
~~~

**Devuelve** `Promise<DraftTrackUnfreezeAllStaging>`

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L323) · [Contrato de la operación](../../API_REFERENCE.md#unfreeze-all-tracks-in-one-candidate) · [Ejemplo de uso](../../../../../../examples/sdk/track-freeze/check-host.mjs#L158)

## stageOstfpAudioVisitCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#stageostfpaudiovisitcompselection) · [JA](../../../../ja/sdk/reference/javascript/archive.md#stageostfpaudiovisitcompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stageostfpaudiovisitcompselection)

**Cuándo usarla**　Usar otra toma o silencio en una repetición del tramo.

**Qué se obtiene**　Prepara un candidato que guarda el Comp de una Visit y conserva la selección predeterminada y las demás selecciones.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara una selección para una Visit finita en un OSTFP con enrutamiento y documentos adjuntos de Production admitidos.

~~~js
await stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, maxChecks, review)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/production-audio.ts#L149) · [Contrato de la operación](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L51)

## stageOstfpNativeAudioRegionCrop

[EN](../../../../en/sdk/reference/javascript/archive.md#stageostfpnativeaudioregioncrop) · [JA](../../../../ja/sdk/reference/javascript/archive.md#stageostfpnativeaudioregioncrop) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stageostfpnativeaudioregioncrop)

**Cuándo usarla**　Cambia el cuadro inicial y la longitud reproducida de un WAV enlazado.

**Qué se obtiene**　Comprueba el identificador de origen y el rango de cuadros para preparar un candidato OSTFP. El anfitrión controla la confirmación y deshacer.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara el recorte en cuadros de origen de una región de audio nativa enlazada en un OSTFP revisado.

~~~js
await stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, sourceStartFrame, sourceFrameCount, maxChecks, review)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/production-audio.ts#L126) · [Contrato de la operación](../../API_REFERENCE.md#stage-a-native-audio-region-crop) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L25)

## stageOstfpNativeAudioRegionMove

[EN](../../../../en/sdk/reference/javascript/archive.md#stageostfpnativeaudioregionmove) · [JA](../../../../ja/sdk/reference/javascript/archive.md#stageostfpnativeaudioregionmove) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#stageostfpnativeaudioregionmove)

**Cuándo usarla**　Mueve una región de audio enlazada a otra posición de la canción.

**Qué se obtiene**　Prepara un candidato OSTFP que empieza en el Tick de origen indicado. Se conservan la duración de la región y el recorte WAV.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un movimiento en la línea temporal de una región de audio nativa enlazada en un OSTFP revisado.

~~~js
await stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, startTick, maxChecks, review)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/production-audio.ts#L138) · [Contrato de la operación](../../API_REFERENCE.md#stage-a-native-audio-region-move) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L35)

## transferReviewedProductionHostExtension

[EN](../../../../en/sdk/reference/javascript/archive.md#transferreviewedproductionhostextension) · [JA](../../../../ja/sdk/reference/javascript/archive.md#transferreviewedproductionhostextension) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#transferreviewedproductionhostextension)

**Cuándo usarla**　Aplica al proyecto la configuración revisada de una extensión del anfitrión.

**Qué se obtiene**　Obtén un paquete con los datos de la extensión actualizados. El anfitrión los interpreta y determina su compatibilidad.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Aplique una carga de pago revisada por el anfitrión desde una fuente de OSTFP 1.4 fija a un candidato.

~~~js
await transferReviewedProductionHostExtension(source, expectedSource, target, expectedTarget, limits, namespace, version, reviewedPayload)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6858) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1660)

## validateCandidateAudioModel

[EN](../../../../en/sdk/reference/javascript/archive.md#validatecandidateaudiomodel) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validatecandidateaudiomodel) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validatecandidateaudiomodel)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Reporta los hallazgos del modelo de audio en un paquete OSTFP candidato.

~~~js
await validateCandidateAudioModel(source, limits)
~~~

**Devuelve** `Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3490) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3230)

## validateCandidateAudioTakeGroups

[EN](../../../../en/sdk/reference/javascript/archive.md#validatecandidateaudiotakegroups) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validatecandidateaudiotakegroups) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validatecandidateaudiotakegroups)

**Cuándo usarla**　Detecta referencias rotas a grupos de tomas o montajes antes de reproducir.

**Qué se obtiene**　Localiza problemas de pertenencia y selección en un documento Production compatible.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

El informe salvó los diagnósticos de selección de Production Audio Take Group para un paquete OSTFP candidato.

~~~js
await validateCandidateAudioTakeGroups(source, limits, maxChecks)
~~~

**Devuelve** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L4931) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1085)

## validateDraftAudioModel

[EN](../../../../en/sdk/reference/javascript/archive.md#validatedraftaudiomodel) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validatedraftaudiomodel) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validatedraftaudiomodel)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Reporta los hallazgos del modelo de audio del lector de paquetes nativos.

~~~js
await validateDraftAudioModel(source, limits)
~~~

**Devuelve** `Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3485) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3003)

## validateEditionOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#validateeditionostfp) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateeditionostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateeditionostfp)

**Cuándo usarla**　Abrir un proyecto 6.0 y localizar problemas en tomas o documentos complementarios.

**Qué se obtiene**　Usar el informe para localizar el miembro del paquete y el JSON Pointer.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Comprueba los miembros vinculados, los grupos de tomas, el contexto de generación y el grafo de reproducibilidad de un OSTFP 6.0.

~~~js
await validateEditionOstfp(source, limits, externalAssets)
~~~

**Devuelve** `Promise<EditionOstfpValidationReport>`

[Declaración](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L27) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory) · [Ejemplo de uso](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L523)

## validateOstfp

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfp) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfp) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfp)

**Cuándo usarla**　Explica en qué paso falló la apertura de un proyecto.

**Qué se obtiene**　Consulta los diagnósticos para saber hasta dónde llegó la inspección del ZIP, Manifest y referencias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Ejecutar los controles de paquete de base limitados, manteniendo los bytes capturados cuando una etapa fallan.

~~~js
await validateOstfp(source, limits)
~~~

**Devuelve** `Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3292) · [Contrato de la operación](../../API_REFERENCE.md#ostfpの段階別validator) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1247)

## validateOstfpAudioModel

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpaudiomodel) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpaudiomodel) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpaudiomodel)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Inspecciona la semántica del modelo de audio apoyado de un proyecto de base OSTFP.

~~~js
await validateOstfpAudioModel(source, limits)
~~~

**Devuelve** `Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3495) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3785)

## validateOstfpAudioTakeGroups

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpaudiotakegroups) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpaudiotakegroups) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpaudiotakegroups)

**Cuándo usarla**　Detecta referencias rotas a grupos de tomas o montajes antes de reproducir.

**Qué se obtiene**　Localiza problemas de pertenencia y selección en un documento Production compatible.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

El informe salvó los diagnósticos de selección de Production Audio Take Group para un paquete OSTFP.

~~~js
await validateOstfpAudioTakeGroups(source, limits, maxChecks)
~~~

**Devuelve** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L4926) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L993)

## validateOstfpCoreResourceStructure

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpcoreresourcestructure) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpcoreresourcestructure) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpcoreresourcestructure)

**Cuándo usarla**　Encuentra declaraciones de recursos inválidas en una partitura incluida.

**Qué se obtiene**　Usa el miembro y la ubicación del diagnóstico para encontrar la declaración que debes corregir.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Reporta los hallazgos de la estructura de los recursos en el verdadero camino de miembro del Manifest Score.

~~~js
await validateOstfpCoreResourceStructure(source, limits)
~~~

**Devuelve** `Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3257) · [Contrato de la operación](../../API_REFERENCE.md#ostfpのscore資源行の構造診断) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1207)

## validateOstfpManifestAssetStructure

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpmanifestassetstructure) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpmanifestassetstructure) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpmanifestassetstructure)

**Cuándo usarla**　Detecta errores en listas de recursos y vínculos antes de cargarlos.

**Qué se obtiene**　Localiza errores estructurales en las entradas de recursos y vínculos del Manifest.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Manifiesto de los activos y la estructura vinculante sin resolver las declaraciones.

~~~js
await validateOstfpManifestAssetStructure(source, limits)
~~~

**Devuelve** `Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3227) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1211)

## validateOstfpManifestStructure

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpmanifeststructure) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpmanifeststructure) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpmanifeststructure)

**Cuándo usarla**　Valida el documento Manifest por separado.

**Qué se obtiene**　Localiza problemas estructurales del Manifest por separado de la validación del paquete.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Report limitado Manifest 1.4.0 estructura antes de miembro o resolución de recursos.

~~~js
await validateOstfpManifestStructure(source, limits)
~~~

**Devuelve** `Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3234) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-manifest-140の構造診断) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1212)

## validateOstfpResourceStructure

[EN](../../../../en/sdk/reference/javascript/archive.md#validateostfpresourcestructure) · [JA](../../../../ja/sdk/reference/javascript/archive.md#validateostfpresourcestructure) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#validateostfpresourcestructure)

**Cuándo usarla**　Examina las entradas de recursos de partituras y documentos DSP en conjunto.

**Qué se obtiene**　Obtén los problemas estructurales agrupados por documento compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Reporta el puntuación de base y los resultados de la estructura de los recursos de compañeros apoyados.

~~~js
await validateOstfpResourceStructure(source, limits)
~~~

**Devuelve** `Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3265) · [Contrato de la operación](../../API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1424)

## writeCandidateAudioCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#writecandidateaudiocompselection) · [JA](../../../../ja/sdk/reference/javascript/archive.md#writecandidateaudiocompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writecandidateaudiocompselection)

**Cuándo usarla**　Cambia el montaje de audio que estará seleccionado al reabrir el proyecto.

**Qué se obtiene**　Obtén el paquete con la selección actualizada. El motor de reproducción se encarga de ensamblar el audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Cambiar la selección salvada entre los Comps de audio existentes en un candidato OSTFP.

~~~js
await writeCandidateAudioCompSelection(source, expected, limits, groupId, compId, retirement)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6384) · [Contrato de la operación](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1116)

## writeOstfpAudioCompSelection

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpaudiocompselection) · [JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpaudiocompselection) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpaudiocompselection)

**Cuándo usarla**　Cambia el montaje de audio que estará seleccionado al reabrir el proyecto.

**Qué se obtiene**　Obtén el paquete con la selección actualizada. El motor de reproducción se encarga de ensamblar el audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Cambiar la selección salvada mientras se mantiene OSTFP 1.4.0 y Core 5.4.0.

~~~js
await writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6395) · [Contrato de la operación](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1000)

## writeOstfpCompOutputVelocities

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpcompoutputvelocities) · [JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpcompoutputvelocities) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpcompoutputvelocities)

**Cuándo usarla**　Ajusta las velocidades de las notas de salida de un montaje aceptado.

**Qué se obtiene**　Obtén una partitura o paquete con las velocidades de salida correspondientes actualizadas.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

Prepare un editar de velocidad de OSTFP restringido a las notas de salida del llamado Comp.

~~~js
await writeOstfpCompOutputVelocities(source, expected, limits, maxChecks, groupId, compId, selectedNoteIds, changes, options)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6128) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L491)

## writeOstfpNoteSplits

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpnotesplits) · [JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpnotesplits) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpnotesplits)

**Cuándo usarla**　Guarda divisiones de notas en un proyecto OSTFP que contiene recursos.

**Qué se obtiene**　Comprueba la identidad y la estructura compatible del ZIP y obtén un ZIP con las notas divididas y sus vínculos actualizados.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

![El piano roll divide el sonido de pitch 60 en dos sonidos de la misma altura.](../../../../../images/api/es/note-split.svg)

En este Core independiente, la nota sostenida de los ticks 800 a 1040 se divide en dos de la misma altura, de 800 a 900 y de 920 a 1040. Entre las dos quedan 20 ticks de silencio.

Prepara un reparto de notas en un paquete OSTFP 1.4 con rotación opcional-sólo Producción.

~~~js
await writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6200) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L372)

## writeOstfpNoteVelocities

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpnotevelocities) · [JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpnotevelocities) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpnotevelocities)

**Cuándo usarla**　Guarda cambios de velocidad MIDI en un proyecto OSTFP.

**Qué se obtiene**　Obtén un ZIP con las velocidades elegidas y los vínculos afectados actualizados para una disposición de paquete compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

![Comparar las velocidades de 3 sonidos. Sólo los dos sonidos que elegimos cambian.](../../../../../images/api/es/velocity.svg)

En este Core independiente, la velocidad de la primera nota pasa de 60 a 70. La segunda no tenía velocidad guardada y recibe 50. La nota fuera de la selección conserva 55.

Escribe los cambios de velocidad de nota de puntuación directa con la rotación opcional-sólo Producción.

~~~js
await writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6076) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L46)

## writeOstfpScaleAdditions

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpscaleadditions) · [JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpscaleadditions) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpscaleadditions)

**Cuándo usarla**　Guarda la escala acordada para que otra aplicación la lea sin la herramienta.

**Qué se obtiene**　Obtén la partitura o paquete compatible con la escala añadida en el intervalo seleccionado.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

Añadir Escalas a un puntuación OSTFP 1.4 con rotación opcional-sólo Producción.

~~~js
await writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6146) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L376)

## writeOstfpVelocityBatch

[EN](../../../../en/sdk/reference/javascript/archive.md#writeostfpvelocitybatch) · [JA](../../../../ja/sdk/reference/javascript/archive.md#writeostfpvelocitybatch) · [ZH](../../../../zh/sdk/reference/javascript/archive.md#writeostfpvelocitybatch)

**Cuándo usarla**　Aplica cambios de velocidad MIDI en varios clips a la vez.

**Qué se obtiene**　Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

Prepara una base o salida de candidato OSTFP para múltiples editoriales directas de clip.

~~~js
await writeOstfpVelocityBatch(source, expected, limits, edits, options)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6113) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L575)
