<a id="typescript--open-packages-and-resolve-resources"></a>
# TypeScript · Abrir proyectos y resolver recursos

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/archive.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/typescript/archive.md)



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
| [CoreSourceFramePosition](#coresourceframeposition) | Comprobar la posición entera de un evento próximo a medio fotograma | Conserva el Source Tick y la fracción reducida, con los empates redondeados al entero par. |
| [CoreSourceTickPosition](#coresourcetickposition) | Encontrar el tick exacto de un evento de audio | Devuelve el marco de audio y el tick de origen exacto con numerador y denominador como cadenas. |
| [DraftAudioModelDeferredRender](#draftaudiomodeldeferredrender) | Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas. | Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio. |
| [DraftAudioModelDiagnostic](#draftaudiomodeldiagnostic) | Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas. | Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio. |
| [DraftBoundTrackFreeze](#draftboundtrackfreeze) | Comprobar si una congelación guardada coincide con su intervalo de reproducción | Compara las referencias del Manifest y los cuadros del PCM incrustado con los derivados del tempo, y devuelve las discrepancias. |
| [DraftOstfpTrackFreezeInspection](#draftostfptrackfreezeinspection) | Comprobar si una congelación guardada coincide con su intervalo de reproducción | Compara las referencias del Manifest y los cuadros del PCM incrustado con los derivados del tempo, y devuelve las discrepancias. |
| [DraftScoreMetadataEditOptions](#draftscoremetadataeditoptions) | Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes. | Aplica las ediciones de metadatos compatibles y reemite las pruebas. Las opciones de edición determinan el tratamiento de los renders asociados. |
| [DraftTrackFreezeInspection](#drafttrackfreezeinspection) | Mostrar la congelación guardada en un DAW y comprobar referencias rotas | Obtén la pista congelada, el ID del recurso, el tick final y problemas de frescura del Score o de las declaraciones. |
| [DraftTrackFreezeRecordInspection](#drafttrackfreezerecordinspection) | Mostrar la congelación guardada en un DAW y comprobar referencias rotas | Obtén la pista congelada, el ID del recurso, el tick final y problemas de frescura del Score o de las declaraciones. |
| [DraftTrackFreezeRequest](#drafttrackfreezerequest) | Guardar un render verificado como audio de congelación | Conserva los recursos originales y recibe un OSTFP candidato con el audio, las referencias del Manifest y el registro de Production. |
| [DraftTrackFreezeStaging](#drafttrackfreezestaging) | Guardar un render verificado como audio de congelación | Conserva los recursos originales y recibe un OSTFP candidato con el audio, las referencias del Manifest y el registro de Production. |
| [DraftTrackUnfreezeAllStaging](#drafttrackunfreezeallstaging) | Descongelar todas las pistas del proyecto de una vez | Verifica todas las entradas originales y recibe un candidato de descongelación y una lista de pistas que conserva renders y ajustes. |
| [DraftTrackUnfreezeStaging](#drafttrackunfreezestaging) | Descongelar una pista y conservar los ajustes actuales de mezcla | Recibe un OSTFP candidato con un registro de congelación retirado y conserva los renders y las demás congelaciones. |
| [EditionOstfpPreflight](#editionostfppreflight) | Consultar operaciones disponibles y verificaciones antes de abrir un OSTFP | Evaluar por separado la conservación, la lectura, la preescucha, la edición, el renderizado y la ejecución en tiempo real. |
| [EditionOstfpValidationReport](#editionostfpvalidationreport) | Abrir un proyecto 6.0 y localizar problemas en tomas o documentos complementarios | Usar el informe para localizar el miembro del paquete y el JSON Pointer. |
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
| [OpenedOstfp](#openedostfp) | Inspeccionar fotogramas de audio o cadenas laterales en un proyecto abierto | Mantiene disponibles los bytes originales y las referencias, y expone los mapas de fotogramas de audio y las rutas de cadena lateral en el resultado de lectura. |
| [openProject](#openproject) | Abrir una partitura o proyecto conservando sus bytes originales. | Detecta el formato y la versión en los bytes. Accede a la partitura suelta o usa el identificador del paquete para consultar la partitura y los recursos internos. |
| [OstfpAudioCropCheck](#ostfpaudiocropcheck) | Verifica el recorte, la ganancia y los fundidos de una toma del montaje. | Compara las regiones candidatas y de salida con sus ID, el resultado del cotejo y los intervalos de frames esperados. |
| [OstfpAudioSelectionDiagnostic](#ostfpaudioselectiondiagnostic) | Verifica el recorte, la ganancia y los fundidos de una toma del montaje. | Compara las regiones candidatas y de salida con sus ID, el resultado del cotejo y los intervalos de frames esperados. |
| [OstfpAudioVisitInspection](#ostfpaudiovisitinspection) | Averigua qué toma y pasaje suenan durante repeticiones o saltos. | Asocia cada Visit con su intervalo en la partitura y sigue el montaje elegido y los tramos de los recursos usados. |
| [OstfpAudioVisitSegment](#ostfpaudiovisitsegment) | Averigua qué toma y pasaje suenan durante repeticiones o saltos. | Asocia cada Visit con su intervalo en la partitura y sigue el montaje elegido y los tramos de los recursos usados. |
| [OstfpAudioVisitSlice](#ostfpaudiovisitslice) | Averigua qué toma y pasaje suenan durante repeticiones o saltos. | Asocia cada Visit con su intervalo en la partitura y sigue el montaje elegido y los tramos de los recursos usados. |
| [OstfpAutomationValue](#ostfpautomationvalue) | Muestra qué valor de parámetro se aplica en la posición del cursor. | Relaciona el carril y el destino de control con el origen del valor y el resultado evaluado. |
| [OstfpFitAudioRegionFrame](#ostfpfitaudioregionframe) | Relacionar la posición de reproducción de una región fit con el cursor de la forma de onda | Leer el fotograma exacto como fracción y consultar la política de tono guardada. |
| [OstfpFixedVisitEvents](#ostfpfixedvisitevents) | Programa notas y eventos MIDI que cruzan límites de Visits finitas. | Relaciona el inicio y fin de notas y los eventos discretos de la Visit con las pistas, clips y notas originales. |
| [OstfpInspection](#ostfpinspection) | Explora la partitura y los recursos de un proyecto. | Abre el proyecto con la operación de su versión para examinar partitura, miembros y referencias conservando los bytes originales. |
| [OstfpLimits](#ostfplimits) | Limita el consumo de memoria al abrir un proyecto grande. | Fija límites adecuados para el tamaño del archivo, número de miembros y volumen descomprimido. |
| [OstfpLiveAudioInspection](#ostfpliveaudioinspection) | Elige una toma durante la ejecución según la selección manual o el orden de activación. | Indica las condiciones de selección en vivo y consulta el montaje, la región elegida y los motivos de cualquier alternativa. |
| [OstfpLiveAudioOptions](#ostfpliveaudiooptions) | Elige una toma durante la ejecución según la selección manual o el orden de activación. | Indica las condiciones de selección en vivo y consulta el montaje, la región elegida y los motivos de cualquier alternativa. |
| [OstfpMidiEntryOrder](#ostfpmidientryorder) | Determina el estado MIDI al saltar a un punto de la canción. | Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada. |
| [OstfpMidiEntryProgram](#ostfpmidientryprogram) | Determina el estado MIDI al saltar a un punto de la canción. | Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada. |
| [OstfpMidiEntryState](#ostfpmidientrystate) | Determina el estado MIDI al saltar a un punto de la canción. | Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada. |
| [OstfpMidiEntryWarning](#ostfpmidientrywarning) | Determina el estado MIDI al saltar a un punto de la canción. | Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada. |
| [OstfpNativeAudioRegionPlacement](#ostfpnativeaudioregionplacement) | Colocar una región guardada con su audio original y tiempo exacto | Leer el audio referenciado, el intervalo de recorte, la frecuencia de muestreo y las posiciones exactas de inicio y fin. |
| [OstfpNativePhase](#ostfpnativephase) | Localiza el punto de lectura al empezar a reproducir dentro de una región de audio. | Consulta las fases inicial y final y las fracciones de frame para decidir el redondeo y cómo tratar el final del recurso. |
| [OstfpNativeRestoreRequest](#ostfpnativerestorerequest) | Comprobar los requisitos antes de restaurar el estado de un complemento en otro host | Comprueba el OSTFP original, el dispositivo, el motor y el estado guardado, y comunica el motivo de rechazo o la próxima comprobación. |
| [OstfpNativeSidechainBindingStatus](#ostfpnativesidechainbindingstatus) | Comprobar si una cadena lateral guardada coincide con un puerto observado por el anfitrión | Compara la identidad del dispositivo y del plug-in, el ID del puerto y el número de canales para distinguir la causa de una discrepancia. |
| [OstfpNativeSidechainPort](#ostfpnativesidechainport) | Comprobar si una cadena lateral guardada coincide con un puerto observado por el anfitrión | Compara la identidad del dispositivo y del plug-in, el ID del puerto y el número de canales para distinguir la causa de una discrepancia. |
| [OstfpNativeStateInspection](#ostfpnativestateinspection) | Busca el recurso necesario para restaurar el estado guardado de un complemento. | Relaciona el recurso de estado con el dispositivo y comprueba su disponibilidad antes de entregarlo al anfitrión. |
| [OstfpPlanSourceTick](#ostfpplansourcetick) | Encontrar el origen de un fotograma de salida en una repetición o salto | Identificar la Visit y el segmento y obtener el Source Tick original sin redondeo. |
| [OstfpPlaybackAtInspection](#ostfpplaybackatinspection) | Muestra las regiones candidatas y el estado de silencio en un tick concreto. | Sigue la selección y las rutas para determinar qué regiones y canales pueden sonar. |
| [OstfpPlaybackAtRegion](#ostfpplaybackatregion) | Muestra las regiones candidatas y el estado de silencio en un tick concreto. | Sigue la selección y las rutas para determinar qué regiones y canales pueden sonar. |
| [OstfpPlaybackInspection](#ostfpplaybackinspection) | Enumera el recurso de audio seleccionado para cada región de la canción. | Usa las selecciones guardadas y los problemas detectados para identificar regiones reproducibles. |
| [OstfpPlaybackRegionInspection](#ostfpplaybackregioninspection) | Enumera el recurso de audio seleccionado para cada región de la canción. | Usa las selecciones guardadas y los problemas detectados para identificar regiones reproducibles. |
| [OstfpPlaybackRouteAt](#ostfpplaybackrouteat) | Sigue la ruta de audio de un canal hasta la salida principal. | Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados. |
| [OstfpPlaybackRoutingAt](#ostfpplaybackroutingat) | Sigue la ruta de audio de un canal hasta la salida principal. | Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados. |
| [OstfpPortableDeviceInspection](#ostfpportabledeviceinspection) | Examina el grafo y las conexiones necesarios para ejecutar un dispositivo con Portable DSP. | Identifica nodos de salida, recursos referenciados y cadenas laterales necesarias para preparar la ejecución. |
| [OstfpPortableRoutingInspection](#ostfpportableroutinginspection) | Examina el grafo y las conexiones necesarios para ejecutar un dispositivo con Portable DSP. | Identifica nodos de salida, recursos referenciados y cadenas laterales necesarias para preparar la ejecución. |
| [OstfpPrefixInspection](#ostfpprefixinspection) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [OstfpProductionDeviceSlot](#ostfpproductiondeviceslot) | Muestra el orden y el estado guardados de los efectos de la mesa de mezclas. | Consulta los dispositivos activos o en bypass y el complemento y estado declarados para cada ranura. |
| [OstfpProductionRoute](#ostfpproductionroute) | Sigue la ruta de audio de un canal hasta la salida principal. | Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados. |
| [OstfpProductionRoutingInspection](#ostfpproductionroutinginspection) | Sigue la ruta de audio de un canal hasta la salida principal. | Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados. |
| [OstfpProductionSidechain](#ostfpproductionsidechain) | Leer el origen, la ganancia y el panorama de la cadena lateral | El ID de conexión permite leer el canal y panorama de origen, el dispositivo y puerto de destino, la ganancia, la toma y los controles de silencio. |
| [OstfpRenderAlternativeInspection](#ostfprenderalternativeinspection) | Busca audio de respaldo cuando un complemento no esté disponible. | Identifica el dispositivo o región asociados al recurso y consulta su disponibilidad. |
| [OstfpResourceMetadataIssue](#ostfpresourcemetadataissue) | Averigua por qué no se puede usar un recurso referenciado por un grafo o documento auxiliar. | Sigue el origen, el destino, el estado de resolución y los problemas de metadatos. |
| [OstfpResourceUseInspection](#ostfpresourceuseinspection) | Averigua por qué no se puede usar un recurso referenciado por un grafo o documento auxiliar. | Sigue el origen, el destino, el estado de resolución y los problemas de metadatos. |
| [OstfpScoreSubtitleEditPreview](#ostfpscoresubtitleeditpreview) | Revisa la sustitución de un subtítulo existente. | Compara el original con la vista previa del nuevo subtítulo. |
| [OstfpScoreSubtitlePresenceEditPreview](#ostfpscoresubtitlepresenceeditpreview) | Revisa cómo quedaría la partitura al añadir o quitar el subtítulo. | Compara el campo antes y después del cambio propuesto. |
| [OstfpScoreTitleEditPreview](#ostfpscoretitleeditpreview) | Revisa un cambio de título antes de confirmarlo. | Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados. |
| [OstfpScoreTitleImpact](#ostfpscoretitleimpact) | Revisa un cambio de título antes de confirmarlo. | Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados. |
| [OstfpSidechainInspection](#ostfpsidechaininspection) | Comprueba qué rutas de señal siguen activas con solo o cadena lateral. | Examina los canales fuente seleccionados, las conexiones de cadena lateral y su estado de activación. |
| [OstfpSoloInspection](#ostfpsoloinspection) | Comprueba qué rutas de señal siguen activas con solo o cadena lateral. | Examina los canales fuente seleccionados, las conexiones de cadena lateral y su estado de activación. |
| [OstfpStoredRenderersInspection](#ostfpstoredrenderersinspection) | Busca audio de respaldo cuando un complemento no esté disponible. | Identifica el dispositivo o región asociados al recurso y consulta su disponibilidad. |
| [OstfpVelocityEditReview](#ostfpvelocityeditreview) | Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete. | Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo. |
| [OstfpVelocityEditReviewError](#ostfpvelocityeditreviewerror) | Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete. | Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo. |
| [OstfpVisitPlaybackInspection](#ostfpvisitplaybackinspection) | Determina si cada pista suena al repetirse un compás. | Examina la realización de la Visit, el estado de solo y la ruta a la salida principal en esa pasada. |
| [OstfpVisitScoreTrackInspection](#ostfpvisitscoretrackinspection) | Determina si cada pista suena al repetirse un compás. | Examina la realización de la Visit, el estado de solo y la ruta a la salida principal en esa pasada. |
| [packageScore](#packagescore) | Entrega una partitura suelta en formato de proyecto. | Obtén un OSTFP releído que conserva la partitura original e incorpora un Manifest. |
| [preflightEditionOstfp](#preflighteditionostfp) | Consultar operaciones disponibles y verificaciones antes de abrir un OSTFP | Evaluar por separado la conservación, la lectura, la preescucha, la edición, el renderizado y la ejecución en tiempo real. |
| [previewOstfpScoreSubtitleAddition](#previewostfpscoresubtitleaddition) | Revisa la adición de un subtítulo a una canción que no lo tiene. | Obtén una vista previa que puedes contrastar con la identidad del original. |
| [previewOstfpScoreSubtitleEdit](#previewostfpscoresubtitleedit) | Revisa la sustitución de un subtítulo existente. | Compara el original con la vista previa del nuevo subtítulo. |
| [previewOstfpScoreSubtitleRemoval](#previewostfpscoresubtitleremoval) | Revisa cómo quedaría la partitura al añadir o quitar el subtítulo. | Compara el campo antes y después del cambio propuesto. |
| [previewOstfpScoreTitleEdit](#previewostfpscoretitleedit) | Revisa un cambio de título antes de confirmarlo. | Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados. |
| [ProductionWaveEvidenceReview](#productionwaveevidencereview) | Guardar en el historial el proyecto revisado antes de vincular un WAV | Indicar dónde guardar el historial y los nuevos ID de evidencia y recuperar la evidencia anterior desde el historial. |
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
| [UnboundOstfpResource](#unboundostfpresource) | Localiza el recurso del paquete al que apunta un ID en un documento. | Sigue los vínculos por documento, tipo e ID para detectar recursos sin resolver. |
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

[EN](../../../../en/sdk/reference/typescript/archive.md#addcandidateproductionhostextension) · [JA](../../../../ja/sdk/reference/typescript/archive.md#addcandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#addcandidateproductionhostextension)

**Cuándo usarla**　Guarda una nueva extensión del anfitrión en una sesión de producción existente.

**Qué se obtiene**　Obtén el paquete con la extensión añadida al documento Production compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Añadir una nueva extensión de alojamiento a un miembro de Producción candidato existente.

~~~typescript
addCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, payload: Uint8Array): Promise<ByteSequence>
~~~

**Llamada** `await addCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6850) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1672)

## addOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/typescript/archive.md#addostfpscoresubtitle) · [JA](../../../../ja/sdk/reference/typescript/archive.md#addostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#addostfpscoresubtitle)

**Cuándo usarla**　Añade un subtítulo a una partitura que aún no lo tiene.

**Qué se obtiene**　Obtén los bytes de la partitura o del proyecto con el subtítulo añadido.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Añadir un subtitulo de puntuación perdido y reincorporar a compañeros de OSTFP apoyados.

~~~typescript
addOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**Llamada** `await addOstfpScoreSubtitle(source, expected, subtitle, limits)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6055) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## appendCandidateHistorySnapshotAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [JA](../../../../ja/sdk/reference/typescript/archive.md#appendcandidatehistorysnapshotandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#appendcandidatehistorysnapshotandreissueevidence)

**Cuándo usarla**　Guarda un punto de control para recuperar el proyecto actual.

**Qué se obtiene**　Guarda el ZIP de entrada como historial con nombre. Las operaciones que reemiten pruebas actualizan también los materiales correspondientes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Añadir un punto de verificación del candidato y revisar explícitamente la evidencia afectada.

~~~typescript
appendCandidateHistorySnapshotAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, historyId: string, path: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**Llamada** `await appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)`

**Devuelve** `Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3564) · [Contrato de la operación](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## assessOstfpNativeRestore

[EN](../../../../en/sdk/reference/typescript/archive.md#assessostfpnativerestore) · [JA](../../../../ja/sdk/reference/typescript/archive.md#assessostfpnativerestore) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#assessostfpnativerestore)

**Cuándo usarla**　Comprueba los requisitos antes de restaurar el estado de un complemento en otro host.

**Qué se obtiene**　Comprueba el OSTFP original, el dispositivo, el motor y el estado guardado, y comunica el motivo de rechazo o la próxima comprobación.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Vincula el motor observado por el host con un dispositivo guardado activo y un archivo exacto.

~~~typescript
assessOstfpNativeRestore(project: OstfpInspection<CoreReadVersion>, request: OstfpNativeRestoreRequest): Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...
~~~

**Llamada** `await assessOstfpNativeRestore(project, request)`

**Devuelve** `Promise<{ status: "blocked"; reason: string; findings: { code: string; pointer: string; targetId: string; cause: string; }[]; channelId: string; deviceId: string; archiveIdentity: Readonly<ArtifactIdentity>; onUnavailable?: string | null; savedRenderer?: Record<string, unknown>; savedState?: { assetId: string; sha25...`

[Declaración](../../../../../../sdk/typescript/src/ostfp-native-restore.ts#L18) · [Contrato de la operación](../../API_REFERENCE.md#assess-native-restoration-before-applying-state) · [Ejemplo de uso](../../../../../../examples/sdk/check-native-restore-preflight.mjs#L17)

## attachDraftPackageEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#attachdraftpackageevidence) · [JA](../../../../ja/sdk/reference/typescript/archive.md#attachdraftpackageevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#attachdraftpackageevidence)

**Cuándo usarla**　Adjunta pruebas al proyecto e identifica el material al que se refieren.

**Qué se obtiene**　Vincula la evidencia a su fuente e indica su función al añadirla al paquete.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Autor y añadir un proyecto de prueba activo sin vincular su propia identidad ZIP.

~~~typescript
attachDraftPackageEvidence(source: Uint8Array, limits: OstfpLimits, role: PackageEvidenceRole, id: string, path: string, maxDocumentBytes: number): Promise<ByteSequence>
~~~

**Llamada** `await attachDraftPackageEvidence(source, limits, role, id, path, maxDocumentBytes)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3519) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3753)

## AudioModelPlaybackError

[EN](../../../../en/sdk/reference/typescript/archive.md#audiomodelplaybackerror) · [JA](../../../../ja/sdk/reference/typescript/archive.md#audiomodelplaybackerror) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#audiomodelplaybackerror)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
AudioModelPlaybackError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `constructor(readonly reason: "selection-conflict" \| "unresolved-plan" \| "participant-mute-automation", readonly renderId: string, readonly editPlanId: string, readonly sourceTick: number, readonly interval?: Readonly<{ planId: string; visitId: string; startTick: number; endTick: number }>): AudioModelPlaybackError` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L5750) · [Contrato de la operación](../../API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## bindOstfpProductionWave

[EN](../../../../en/sdk/reference/typescript/archive.md#bindostfpproductionwave) · [JA](../../../../ja/sdk/reference/typescript/archive.md#bindostfpproductionwave) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#bindostfpproductionwave)

**Cuándo usarla**　Volver a usar en el paquete el WAV original sin vincular.

**Qué se obtiene**　Obtener un OSTFP con el vínculo de Manifest tras cotejar el ZIP y el WAV originales y conservar las referencias de Production.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara el PCM WAVE original verificado para un recurso de audio Production sin vincular.

~~~typescript
bindOstfpProductionWave(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, resourceId: string, assetId: string, memberPath: string, wav: Uint8Array, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**Llamada** `await bindOstfpProductionWave(source, expected, limits, resourceId, assetId, memberPath, wav, review)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/production-audio.ts#L66) · [Contrato de la operación](../../API_REFERENCE.md#bind-the-original-production-wav) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L61)

## clearOstfpAudioVisitCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#clearostfpaudiovisitcompselection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#clearostfpaudiovisitcompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#clearostfpaudiovisitcompselection)

**Cuándo usarla**　Volver al Comp predeterminado del Take Group en una Visit.

**Qué se obtiene**　Prepara un candidato que quita la selección de una Visit y conserva las otras selecciones.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Elimina una selección para una Visit finita y reproduce la selección guardada del Take Group.

~~~typescript
clearOstfpAudioVisitCompSelection(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, groupId: string, planId: string, visitId: string, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**Llamada** `await clearOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, maxChecks, review)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/production-audio.ts#L160) · [Contrato de la operación](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L50)

## CoreSourceFramePosition

[EN](../../../../en/sdk/reference/typescript/archive.md#coresourceframeposition) · [JA](../../../../ja/sdk/reference/typescript/archive.md#coresourceframeposition) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#coresourceframeposition)

**Cuándo usarla**　Comprobar la posición entera de un evento próximo a medio fotograma.

**Qué se obtiene**　Conserva el Source Tick y la fracción reducida, con los empates redondeados al entero par.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Un Source Tick, la fracción exacta reducida del fotograma y el índice redondeado con empates al par.

~~~typescript
CoreSourceFramePosition
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `sourceTick: number` | — |
| `numerator: string` | Numerador y denominador reducidos del fotograma exacto, expresados como cadenas decimales. |
| `denominator: string` | — |
| `sampleFrame: number` | Índice de muestreo más cercano, redondeado al par cuando coincide con medio fotograma. |

**Usado por** [readCoreSourceFramePositions](archive.md#readcoresourceframepositions)

[Declaración](../../../../../../sdk/typescript/src/package.ts#L1527)

## CoreSourceTickPosition

[EN](../../../../en/sdk/reference/typescript/archive.md#coresourcetickposition) · [JA](../../../../ja/sdk/reference/typescript/archive.md#coresourcetickposition) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#coresourcetickposition)

**Cuándo usarla**　Encontrar el tick exacto de un evento de audio.

**Qué se obtiene**　Devuelve el marco de audio y el tick de origen exacto con numerador y denominador como cadenas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Desplazamiento del marco de audio y fracción reducida exacta de su tick de origen.

~~~typescript
CoreSourceTickPosition
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `audioFrame: number` | — |
| `numerator: string` | — |
| `denominator: string` | — |

**Usado por** [readCoreSourceTickPositions](archive.md#readcoresourcetickpositions)

[Declaración](../../../../../../sdk/typescript/src/package.ts#L1595)

## DraftAudioModelDeferredRender

[EN](../../../../en/sdk/reference/typescript/archive.md#draftaudiomodeldeferredrender) · [JA](../../../../ja/sdk/reference/typescript/archive.md#draftaudiomodeldeferredrender) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftaudiomodeldeferredrender)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
DraftAudioModelDeferredRender
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `renderId: string` | — |
| `documentPath: string` | — |
| `pointer: string` | — |
| `blockedBy: DraftAudioModelDiagnostic` | — |

**Usado por** [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) · [validateDraftAudioModel](archive.md#validatedraftaudiomodel) · [validateOstfpAudioModel](archive.md#validateostfpaudiomodel)

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3457)

## DraftAudioModelDiagnostic

[EN](../../../../en/sdk/reference/typescript/archive.md#draftaudiomodeldiagnostic) · [JA](../../../../ja/sdk/reference/typescript/archive.md#draftaudiomodeldiagnostic) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftaudiomodeldiagnostic)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
DraftAudioModelDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `documentPath: string` | — |
| `pointer: string` | — |

**Usado por** [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) · [validateDraftAudioModel](archive.md#validatedraftaudiomodel) · [validateOstfpAudioModel](archive.md#validateostfpaudiomodel)

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3452)

## DraftBoundTrackFreeze

[EN](../../../../en/sdk/reference/typescript/archive.md#draftboundtrackfreeze) · [JA](../../../../ja/sdk/reference/typescript/archive.md#draftboundtrackfreeze) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftboundtrackfreeze)

**Cuándo usarla**　Comprobar si una congelación guardada coincide con su intervalo de reproducción.

**Qué se obtiene**　Compara las referencias del Manifest y los cuadros del PCM incrustado con los derivados del tempo, y devuelve las discrepancias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
DraftBoundTrackFreeze
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `declaration: DraftTrackFreezeRecordInspection` | — |
| `issues: readonly ("unbound-render" \| "unsupported-pcm" \| "pcm-declaration-mismatch" \| "timing-unavailable" \| "render-length-mismatch")[]` | — |
| `observedFrameCount: number \| null` | — |
| `expectedFrameCount: number \| null` | — |

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L36)

## DraftOstfpTrackFreezeInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#draftostfptrackfreezeinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#draftostfptrackfreezeinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftostfptrackfreezeinspection)

**Cuándo usarla**　Comprobar si una congelación guardada coincide con su intervalo de reproducción.

**Qué se obtiene**　Compara las referencias del Manifest y los cuadros del PCM incrustado con los derivados del tempo, y devuelve las discrepancias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
DraftOstfpTrackFreezeInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `productionPath: string` | — |
| `records: readonly DraftBoundTrackFreeze[]` | — |

**Usado por** [inspectDraftOstfpTrackFreezes](archive.md#inspectdraftostfptrackfreezes)

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L44)

## DraftScoreMetadataEditOptions

[EN](../../../../en/sdk/reference/typescript/archive.md#draftscoremetadataeditoptions) · [JA](../../../../ja/sdk/reference/typescript/archive.md#draftscoremetadataeditoptions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#draftscoremetadataeditoptions)

**Cuándo usarla**　Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes.

**Qué se obtiene**　Aplica las ediciones de metadatos compatibles y reemite las pruebas. Las opciones de edición determinan el tratamiento de los renders asociados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

~~~typescript
DraftScoreMetadataEditOptions
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `reissueAudioRenders?: boolean` | — |

**Usado por** [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) · [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence)

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3594)

## DraftTrackFreezeInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackfreezeinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackfreezeinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackfreezeinspection)

**Cuándo usarla**　Mostrar la congelación guardada en un DAW y comprobar referencias rotas.

**Qué se obtiene**　Obtén la pista congelada, el ID del recurso, el tick final y problemas de frescura del Score o de las declaraciones.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
DraftTrackFreezeInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `records: readonly DraftTrackFreezeRecordInspection[]` | — |

**Usado por** [inspectDraftTrackFreezes](archive.md#inspectdrafttrackfreezes)

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L31)

## DraftTrackFreezeRecordInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackfreezerecordinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackfreezerecordinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackfreezerecordinspection)

**Cuándo usarla**　Mostrar la congelación guardada en un DAW y comprobar referencias rotas.

**Qué se obtiene**　Obtén la pista congelada, el ID del recurso, el tick final y problemas de frescura del Score o de las declaraciones.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
DraftTrackFreezeRecordInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `channelId: string` | — |
| `renderAssetId: string` | — |
| `endTick: number` | — |
| `scoreSha256: string` | — |
| `inputProjectSha256: string` | — |
| `issues: readonly ( "missing-channel" \| "ambiguous-channel" \| "ineligible-channel" \| "stale-score" \| "missing-render-asset" \| "ambiguous-render-asset" \| "invalid-render-declaration" \| "channel-count-mismatch" )[]` | — |

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L19)

## DraftTrackFreezeRequest

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackfreezerequest) · [JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackfreezerequest) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackfreezerequest)

**Cuándo usarla**　Guardar un render verificado como audio de congelación.

**Qué se obtiene**　Conserva los recursos originales y recibe un OSTFP candidato con el audio, las referencias del Manifest y el registro de Production.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
DraftTrackFreezeRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `channelId: string` | — |
| `renderAssetId: string` | — |
| `endTick: number` | — |
| `inputProjectSha256: string` | — |

**Usado por** [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) · [stageDraftTrackRerender](archive.md#stagedrafttrackrerender)

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L50)

## DraftTrackFreezeStaging

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackfreezestaging) · [JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackfreezestaging) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackfreezestaging)

**Cuándo usarla**　Guardar un render verificado como audio de congelación.

**Qué se obtiene**　Conserva los recursos originales y recibe un OSTFP candidato con el audio, las referencias del Manifest y el registro de Production.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
DraftTrackFreezeStaging
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `freeze: DraftBoundTrackFreeze` | — |

**Usado por** [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) · [stageDraftTrackRerender](archive.md#stagedrafttrackrerender)

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L57)

## DraftTrackUnfreezeAllStaging

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackunfreezeallstaging) · [JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackunfreezeallstaging) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackunfreezeallstaging)

**Cuándo usarla**　Descongelar todas las pistas del proyecto de una vez.

**Qué se obtiene**　Verifica todas las entradas originales y recibe un candidato de descongelación y una lista de pistas que conserva renders y ajustes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
DraftTrackUnfreezeAllStaging
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: readonly DraftTrackFreezeRecordInspection[]` | — |

**Usado por** [stageDraftTrackUnfreezeAll](archive.md#stagedrafttrackunfreezeall)

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L69)

## DraftTrackUnfreezeStaging

[EN](../../../../en/sdk/reference/typescript/archive.md#drafttrackunfreezestaging) · [JA](../../../../ja/sdk/reference/typescript/archive.md#drafttrackunfreezestaging) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#drafttrackunfreezestaging)

**Cuándo usarla**　Descongelar una pista y conservar los ajustes actuales de mezcla.

**Qué se obtiene**　Recibe un OSTFP candidato con un registro de congelación retirado y conserva los renders y las demás congelaciones.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
DraftTrackUnfreezeStaging
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: DraftTrackFreezeRecordInspection \| null` | — |

**Usado por** [stageDraftTrackUnfreeze](archive.md#stagedrafttrackunfreeze)

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L63)

## EditionOstfpPreflight

[EN](../../../../en/sdk/reference/typescript/archive.md#editionostfppreflight) · [JA](../../../../ja/sdk/reference/typescript/archive.md#editionostfppreflight) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#editionostfppreflight)

**Cuándo usarla**　Consultar operaciones disponibles y verificaciones antes de abrir un OSTFP.

**Qué se obtiene**　Evaluar por separado la conservación, la lectura, la preescucha, la edición, el renderizado y la ejecución en tiempo real.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Evaluación de apertura portable. La preescucha se refiere al audio conservado en el proyecto.

~~~typescript
EditionOstfpPreflight
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `version: 1` | — |
| `originalIdentity: ArtifactIdentity \| null` | — |
| `declaredVersions: Readonly<{ package: string; score: string }> \| null` | Par de versiones declarado en el Manifest. Consulta el resultado de cada operación para conocer la compatibilidad y la verificación. |
| `documentVersions: Readonly<{ package: string; score: string; documents: readonly Readonly<{ path: string; family: string; version: string }>[]; }> \| null` | — |
| `scoreOverview?: Readonly<{ memberPath: string; version: "6.0.0"; title: string; ppq: number; identity: Readonly<ArtifactIdentity>; }> \| null` | Metadatos verificados de la partitura, incluidos solo si se solicitan explícitamente. |
| `verifiedExternalAssets?: readonly Readonly<{ id: string; pointer: string; identity: Readonly<ArtifactIdentity>; }>[]` | Recursos cuyos bytes suministrados coincidieron con una declaración del Manifest, en el orden de declaración. |
| `operations: Readonly<Record<"read" \| "preserve" \| "edit" \| "preview" \| "offlineRender" \| "realTime", Operation> & { readScore?: Operation }>` | — |
| `retainedAudioCandidates: readonly Readonly<{ id: string; deviceId: string; graphId: string; assetId: string; assetStatus: string; savedRegionIds: readonly string[]; relationship: string \| null; issues: readonly string[]; }>[]` | — |
| `findings: readonly Finding[]` | — |

**Usado por** [preflightEditionOstfp](archive.md#preflighteditionostfp)

[Declaración](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L109)

## EditionOstfpValidationReport

[EN](../../../../en/sdk/reference/typescript/archive.md#editionostfpvalidationreport) · [JA](../../../../ja/sdk/reference/typescript/archive.md#editionostfpvalidationreport) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#editionostfpvalidationreport)

**Cuándo usarla**　Abrir un proyecto 6.0 y localizar problemas en tomas o documentos complementarios.

**Qué se obtiene**　Usar el informe para localizar el miembro del paquete y el JSON Pointer.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Resultado y ubicaciones disponibles de las comprobaciones acotadas de un paquete 6.0.

~~~typescript
EditionOstfpValidationReport
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `project: OstfpInspection<"6.0.0"> \| null` | — |
| `diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string }>[]` | — |
| `error: Readonly<Diagnostic> \| null` | — |
| `errorMemberPath: string \| null` | — |
| `errorPointer: string \| null` | — |
| `errorTargetId?: string` | Identifica el recurso, el activo o el documento nombrado por el error primario, cuando esté disponible. |

**Usado por** [validateEditionOstfp](archive.md#validateeditionostfp)

[Declaración](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L16)

## extractOstfpInterchangeOriginal

[EN](../../../../en/sdk/reference/typescript/archive.md#extractostfpinterchangeoriginal) · [JA](../../../../ja/sdk/reference/typescript/archive.md#extractostfpinterchangeoriginal) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#extractostfpinterchangeoriginal)

**Cuándo usarla**　Recupera el archivo externo original conservado al importar.

**Qué se obtiene**　Obtén los bytes y la identidad de la fuente elegida en su formato original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Extraer uno explicitamente conservado Interchange original sin transformar sus bytes.

~~~typescript
extractOstfpInterchangeOriginal(source: Uint8Array, limits: OstfpLimits, sourceId: string): Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>
~~~

**Llamada** `await extractOstfpInterchangeOriginal(source, limits, sourceId)`

**Devuelve** `Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3208) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1298)

## insertOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/typescript/archive.md#insertostfpdeviceautomationpoint) · [JA](../../../../ja/sdk/reference/typescript/archive.md#insertostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#insertostfpdeviceautomationpoint)

**Cuándo usarla**　Añade un punto de automatización escalonada de un dispositivo en un Source Tick libre.

**Qué se obtiene**　Devuelve un OSTFP tras comprobar el ZIP original y añadir un valor normalizado en la posición indicada, conservando los puntos existentes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un nuevo punto normalizado en un Source Tick libre de un carril de automatización escalonada guardado para un dispositivo.

~~~typescript
insertOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number, value: number): Promise<ByteSequence>
~~~

**Llamada** `await insertOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6744) · [Contrato de la operación](../../API_REFERENCE.md#insert-a-saved-device-automation-point) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L31)

## inspectCandidateAudioCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectcandidateaudiocompselection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectcandidateaudiocompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectcandidateaudiocompselection)

**Cuándo usarla**　Identifica qué renders dependen de la toma vocal seleccionada.

**Qué se obtiene**　Obtén el ID del montaje guardado y las referencias de render que requieren revisión.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Inspectar las referencias de Render salvas antes de cambiar la selección de Audio Comp por defecto.

~~~typescript
inspectCandidateAudioCompSelection(source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>
~~~

**Llamada** `await inspectCandidateAudioCompSelection(source, limits, groupId, compId)`

**Devuelve** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6514) · [Contrato de la operación](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1179)

## inspectDraftOstfpTrackFreezes

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectdraftostfptrackfreezes) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectdraftostfptrackfreezes) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectdraftostfptrackfreezes)

**Cuándo usarla**　Comprobar si una congelación guardada coincide con su intervalo de reproducción.

**Qué se obtiene**　Compara las referencias del Manifest y los cuadros del PCM incrustado con los derivados del tempo, y devuelve las discrepancias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Comprueba el render incrustado y el número de cuadros esperado de un borrador de congelación sin reproducir ni reescribir el proyecto.

~~~typescript
inspectDraftOstfpTrackFreezes(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftOstfpTrackFreezeInspection>
~~~

**Llamada** `await inspectDraftOstfpTrackFreezes(source, limits, externalAssets)`

**Devuelve** `Promise<DraftOstfpTrackFreezeInspection>`

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L149) · [Contrato de la operación](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L82)

## inspectDraftTrackFreezes

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectdrafttrackfreezes) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectdrafttrackfreezes) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectdrafttrackfreezes)

**Cuándo usarla**　Mostrar la congelación guardada en un DAW y comprobar referencias rotas.

**Qué se obtiene**　Obtén la pista congelada, el ID del recurso, el tick final y problemas de frescura del Score o de las declaraciones.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Contrasta los registros de congelación guardados con las entradas de Production declaradas y un resumen del Score conocido de forma independiente.

~~~typescript
inspectDraftTrackFreezes(source: Uint8Array, maxByteLength: number, activeScoreSha256: string): DraftTrackFreezeInspection
~~~

**Llamada** `inspectDraftTrackFreezes(source, maxByteLength, activeScoreSha256)`

**Devuelve** `DraftTrackFreezeInspection`

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L93) · [Contrato de la operación](../../API_REFERENCE.md#inspect-draft-track-freeze-declarations) · [Ejemplo de uso](../../../../../../examples/sdk/track-freeze/inspect.mjs#L9)

## inspectEditionOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#inspecteditionostfp) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspecteditionostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspecteditionostfp)

**Cuándo usarla**　Abre un proyecto del formato publicado 6.0 con sus documentos asociados.

**Qué se obtiene**　Accede al proyecto tras comprobar el Manifest 2.0.0 y sus vínculos con los documentos compatibles.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Abre un paquete de edición para inspección solo de lectura, incluyendo todos los formularios de compañero apoyados.

~~~typescript
inspectEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<OstfpWithExternalAssets<"6.0.0">>
~~~

**Llamada** `await inspectEditionOstfp(source, limits, externalAssets)`

**Devuelve** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3404) · [Contrato de la operación](../../API_REFERENCE.md#inspect-the-active-generation-snapshot) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-adoption.mjs#L18)

## inspectNativeOstfpCandidate

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectnativeostfpcandidate) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectnativeostfpcandidate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectnativeostfpcandidate)

**Cuándo usarla**　Abre un proyecto de una versión candidata o de borrador concreta.

**Qué se obtiene**　Examina el contenido compatible y accede al paquete original y sus documentos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Abre el paquete de candidatos M5 dentro del contrato de compañero despojado.

~~~typescript
inspectNativeOstfpCandidate(source: Uint8Array, limits: OstfpLimits): Promise<OstfpWithExternalAssets<"6.0.0">>
~~~

**Llamada** `await inspectNativeOstfpCandidate(source, limits)`

**Devuelve** `Promise<OstfpWithExternalAssets<"6.0.0">>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3398) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/check_candidate_score_roundtrip.mjs#L69)

## inspectNativeOstfpDraft

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectnativeostfpdraft) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectnativeostfpdraft) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectnativeostfpdraft)

**Cuándo usarla**　Abre un proyecto de una versión candidata o de borrador concreta.

**Qué se obtiene**　Examina el contenido compatible y accede al paquete original y sus documentos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Abre un paquete de proyecto 1 y conserve los bytes exatos de miembros externos y históricos.

~~~typescript
inspectNativeOstfpDraft(source: Uint8Array, limits: OstfpLimits): Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>
~~~

**Llamada** `await inspectNativeOstfpDraft(source, limits)`

**Devuelve** `Promise<OstfpWithExternalAssets<"6.0.0-draft.1">>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3392) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1040)

## inspectOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfp) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfp)

**Cuándo usarla**　Explora la partitura y los recursos de un proyecto.

**Qué se obtiene**　Abre el proyecto con la operación de su versión para examinar partitura, miembros y referencias conservando los bytes originales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Inspectar un paquete limitado Manifest 1.4.0 / Score 5.4.0 sin escribir en el disco.

~~~typescript
inspectOstfp(source: Uint8Array, limits: OstfpLimits): Promise<OpenedOstfp>
~~~

**Llamada** `await inspectOstfp(source, limits)`

**Devuelve** `Promise<OpenedOstfp>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3146) · [Contrato de la operación](../../API_REFERENCE.md#read-a-retained-dsp-alternative) · [Ejemplo de uso](../../../../../../examples/sdk/check-adoption.mjs#L41)

## inspectOstfpAudioCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpaudiocompselection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpaudiocompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpaudiocompselection)

**Cuándo usarla**　Identifica qué renders dependen de la toma vocal seleccionada.

**Qué se obtiene**　Obtén el ID del montaje guardado y las referencias de render que requieren revisión.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Inspeccione una selección de OSTFP 1.4.0 Audio Comp fijo antes de salvarlo.

~~~typescript
inspectOstfpAudioCompSelection(source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>
~~~

**Llamada** `await inspectOstfpAudioCompSelection(source, limits, groupId, compId)`

**Devuelve** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6521) · [Contrato de la operación](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1043)

## inspectOstfpHostInventory

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfphostinventory) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfphostinventory) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfphostinventory)

**Cuándo usarla**　Enumera los documentos y recursos que debe manejar el anfitrión antes de cargar el proyecto.

**Qué se obtiene**　Enumera el contenido del paquete. El anfitrión obtiene los recursos externos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Devolver la combinación de versión salvada y los objetivos vinculantes locales de un OSTFP inspeccionado.

~~~typescript
inspectOstfpHostInventory(project: OstfpInspection<CoreReadVersion>): Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>
~~~

**Llamada** `await inspectOstfpHostInventory(project)`

**Devuelve** `Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>`

[Declaración](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L17) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L124)

## inspectOstfpMigrationSource

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpmigrationsource) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpmigrationsource) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpmigrationsource)

**Cuándo usarla**　Evalúa un proyecto antiguo antes de migrarlo.

**Qué se obtiene**　Examina el original, las versiones de partitura y paquete, los documentos, los recursos y los impedimentos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Inspecciona la entrada de migración sin cambiar los bajos o versiones del paquete original.

~~~typescript
inspectOstfpMigrationSource(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>
~~~

**Llamada** `await inspectOstfpMigrationSource(source, limits)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L4871) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L840)

## inspectOstfpPrefix

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpprefix) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpprefix) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpprefix)

**Cuándo usarla**　Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.

**Qué se obtiene**　Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Reconocer los dos primeros registros locales. Mantenga la entrada sin extraer a los miembros.

~~~typescript
inspectOstfpPrefix(source: Uint8Array, maxByteLength: number): OstfpPrefixInspection
~~~

**Llamada** `inspectOstfpPrefix(source, maxByteLength)`

**Devuelve** `OstfpPrefixInspection`

[Declaración](../../../../../../sdk/typescript/src/ostfp.ts#L11) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspectOstfpProductionHostExtension

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpproductionhostextension) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpproductionhostextension)

**Cuándo usarla**　Entrega los datos de una extensión del anfitrión a un adaptador compatible.

**Qué se obtiene**　Identifica los datos de la extensión y su documento. El adaptador interpreta el formato interno.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Lea una extensión de host de Producción opaca sin cambiar el paquete o sus bytes de fuente.

~~~typescript
inspectOstfpProductionHostExtension(source: Uint8Array, limits: OstfpLimits, namespace: string, version: string, options: { readonly candidate?: boolean } = {}): Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>
~~~

**Llamada** `await inspectOstfpProductionHostExtension(source, limits, namespace, version, options)`

**Devuelve** `Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6341) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1622)

## inspectOstfpToolsEditScope

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfptoolseditscope) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfptoolseditscope) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfptoolseditscope)

**Cuándo usarla**　Comprueba los documentos adjuntos antes de solicitar cambios de velocidad, escala o división de notas.

**Qué se obtiene**　Obtén la identidad del OSTFP y la ruta, función y motivo de cada documento que requiere revisión.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Inspecciona las dependencias de edición y admite bytes externos autorizados para los paquetes de edición.

~~~typescript
inspectOstfpToolsEditScope(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; } = {}): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>
~~~

**Llamada** `await inspectOstfpToolsEditScope(source, limits, options)`

**Devuelve** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6309) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L616)

## inspectOstfpVelocityEditScope

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectostfpvelocityeditscope) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectostfpvelocityeditscope) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectostfpvelocityeditscope)

**Cuándo usarla**　Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete.

**Qué se obtiene**　Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

Inspectar el paquete y los requisitos de revisión del compañero antes de proponer una edición de velocidad.

~~~typescript
inspectOstfpVelocityEditScope(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; } = {}): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>
~~~

**Llamada** `await inspectOstfpVelocityEditScope(source, limits, options)`

**Devuelve** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6331) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L619)

## inspectSuppliedOstfpExternalAsset

[EN](../../../../en/sdk/reference/typescript/archive.md#inspectsuppliedostfpexternalasset) · [JA](../../../../ja/sdk/reference/typescript/archive.md#inspectsuppliedostfpexternalasset) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#inspectsuppliedostfpexternalasset)

**Cuándo usarla**　Verifica si un recurso de audio obtenido por separado es el que pide el proyecto.

**Qué se obtiene**　Compara los bytes ya obtenidos por el anfitrión con la declaración. La aplicación controla la descarga.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Bytes de verificación suministrados por un anfitrión después de la autorización, sin capturar el URI.

~~~typescript
inspectSuppliedOstfpExternalAsset(project: OstfpInspection<CoreReadVersion>, assetId: string, source: Uint8Array, maxByteLength: number): Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>
~~~

**Llamada** `await inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)`

**Devuelve** `Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>`

[Declaración](../../../../../../sdk/typescript/src/ostfp-host-inventory.ts#L41) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-map.mjs#L78)

## materializeOstfpHarmonyCandidate

[EN](../../../../en/sdk/reference/typescript/archive.md#materializeostfpharmonycandidate) · [JA](../../../../ja/sdk/reference/typescript/archive.md#materializeostfpharmonycandidate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#materializeostfpharmonycandidate)

**Cuándo usarla**　Quiero aplicar un candidato de acordes a una copia de un OSTFP existente.

**Qué se obtiene**　Comprueba las identidades del OSTFP y del Core y devuelve los bytes con las referencias de producción y los hashes del manifiesto actualizados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Devuelve un OSTFP 2.0 nuevo tras comprobar el candidato de armonía y la identidad del ZIP original.

~~~typescript
materializeOstfpHarmonyCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: HarmonyGenerationRequest, candidate: HarmonyCandidate): Promise<ByteSequence>
~~~

**Llamada** `await materializeOstfpHarmonyCandidate(source, expected, limits, request, candidate)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6161) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.mjs#L125)

## materializeOstfpMelodyCandidate

[EN](../../../../en/sdk/reference/typescript/archive.md#materializeostfpmelodycandidate) · [JA](../../../../ja/sdk/reference/typescript/archive.md#materializeostfpmelodycandidate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#materializeostfpmelodycandidate)

**Cuándo usarla**　Aplicar un candidato de melodía a un clip de un proyecto existente.

**Qué se obtiene**　Verifica las identidades del OSTFP y del Core originales, y recibe un OSTFP nuevo que conserva las rutas compatibles y los adjuntos.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Devuelve un OSTFP 2.0 nuevo con las notas de melodía en un clip y actualiza los vínculos de Production con solo rutas de mezcla.

~~~typescript
materializeOstfpMelodyCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: MelodyGenerationRequest, candidate: MelodyCandidate): Promise<ByteSequence>
~~~

**Llamada** `await materializeOstfpMelodyCandidate(source, expected, limits, request, candidate)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6174) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-melody.mjs#L21)

## materializeOstfpPhraseCandidate

[EN](../../../../en/sdk/reference/typescript/archive.md#materializeostfpphrasecandidate) · [JA](../../../../ja/sdk/reference/typescript/archive.md#materializeostfpphrasecandidate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#materializeostfpphrasecandidate)

**Cuándo usarla**　Aplicar una frase de tres partes a un proyecto existente en una sola edición.

**Qué se obtiene**　Comprueba el OSTFP y el Core originales, adopta las tres propuestas y devuelve otro OSTFP que conserva las rutas del mezclador compatibles y los adjuntos vinculados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Devuelve un OSTFP 2.0 con las tres partes verificadas y actualiza la referencia de Production cuando solo contiene enrutamiento.

~~~typescript
materializeOstfpPhraseCandidate(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, request: PhraseGenerationRequest, candidate: PhraseCandidate): Promise<ByteSequence>
~~~

**Llamada** `await materializeOstfpPhraseCandidate(source, expected, limits, request, candidate)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6187) · [Contrato de la operación](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.mjs#L160)

## OpenedOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#openedostfp) · [JA](../../../../ja/sdk/reference/typescript/archive.md#openedostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#openedostfp)

**Cuándo usarla**　Inspeccionar fotogramas de audio o cadenas laterales en un proyecto abierto.

**Qué se obtiene**　Mantiene disponibles los bytes originales y las referencias, y expone los mapas de fotogramas de audio y las rutas de cadena lateral en el resultado de lectura.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Resultado de lectura del paquete con cálculo de fotogramas de origen e inspección de rutas de detección.

~~~typescript
OpenedOstfp
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `inspectFitAudioRegionFrame(regionId: string, sourceTick: number, maxChecks: number): OstfpFitAudioRegionFrame` | Leer la posición exacta de origen y la política de tono de una región fit en el Source Tick solicitado. Leer el fotograma exacto de origen de una región fit enlazada en un Source Tick dentro de su intervalo. |
| `inspectPlanSourceTicks(planId: string, outputFrames: readonly number[], sampleRateHz: number, maxChecks: number): readonly OstfpPlanSourceTick[]` | Asignar los fotogramas de salida de un Plan finito a su Visit y Source Tick original. Asignar fotogramas desde el inicio de un Plan finito ordenado a los Source Ticks de origen exactos. |
| `inspectFitAudioRegionFrames(regionId: string, sourceTicks: readonly (number \| readonly [number, number] \| OstfpPlanSourceTick["sourceTick"])[], maxChecks: number): readonly OstfpFitAudioRegionFrame["sourceFrame"][]` | Solicitar Source Ticks enteros o fraccionarios juntos y obtener los fotogramas de la región fit en el orden de entrada. Convertir Source Ticks enteros o racionales en orden con una única búsqueda de la región enlazada. |
| `inspectNativeAudioRegionFrames(regionId: string, sourceTicks: readonly (number \| readonly [number, number] \| OstfpPlanSourceTick["sourceTick"])[], maxChecks: number): readonly (OstfpPlanSourceTick["sourceTick"] \| null)[]` | Mapea los Source Ticks al recorte nativo y devuelve null para las posiciones sin trama de origen. |
| `inspectNativeAudioRegionPlacement(regionId: string, maxChecks: number): OstfpNativeAudioRegionPlacement` | — |
| `inspectNativeAudioRegionPlacements(regionIds: readonly string[], maxChecks: number): readonly OstfpNativeAudioRegionPlacement[]` | — |
| `inspectProductionSidechain(connectionId: string): OstfpProductionSidechain` | — |
| `inspectProductionSidechains(deviceId: string): readonly OstfpProductionSidechain[]` | — |
| `inspectNativeSidechainBinding(connectionId: string, port: OstfpNativeSidechainPort): OstfpNativeSidechainBindingStatus` | — |

**Usado por** [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) · [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) · [inspectOstfp](archive.md#inspectostfp) · [makeFullProjectInventory](exchange.md#makefullprojectinventory) · [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory)

[Declaración](../../../../../../sdk/typescript/src/package.ts#L429)

## openProject

[EN](../../../../en/sdk/reference/typescript/archive.md#openproject) · [JA](../../../../ja/sdk/reference/typescript/archive.md#openproject) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#openproject)

**Cuándo usarla**　Abre en el editor el archivo .ostf o .ostfp elegido por el usuario.

**Qué se obtiene**　Detecta el formato y la versión en los bytes. Accede a la partitura suelta o usa el identificador del paquete para consultar la partitura y los recursos internos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Abre un puntuación independiente o un OSTFP por sus bytes y edición declarada.

~~~typescript
openProject(source: Uint8Array, limits: OstfpLimits): Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>
~~~

**Llamada** `await openProject(source, limits)`

**Devuelve** `Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3174) · [Contrato de la operación](../../API_REFERENCE.md#edition-companion-resources) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.mjs#L105)

## OstfpAudioCropCheck

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudiocropcheck) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudiocropcheck) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudiocropcheck)

**Cuándo usarla**　Verifica el recorte, la ganancia y los fundidos de una toma del montaje.

**Qué se obtiene**　Compara las regiones candidatas y de salida con sus ID, el resultado del cotejo y los intervalos de frames esperados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpAudioCropCheck
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `groupId: string` | — |
| `compId: string` | — |
| `outputRegionId: string` | — |
| `candidateRegionId: string \| null` | — |
| `status: "exact" \| "differs" \| "unresolved"` | — |
| `gainStatus: "exact" \| "differs" \| "unresolved"` | — |
| `fadeStatus: "exact" \| "differs" \| "unrepresentable" \| "unresolved"` | — |
| `idealFrameRange: Readonly<{ start: Readonly<{ numerator: string; denominator: string }>; end: Readonly<{ numerator: string; denominator: string }>; }> \| null` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L239)

## OstfpAudioSelectionDiagnostic

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudioselectiondiagnostic) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudioselectiondiagnostic) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudioselectiondiagnostic)

**Cuándo usarla**　Verifica el recorte, la ganancia y los fundidos de una toma del montaje.

**Qué se obtiene**　Compara las regiones candidatas y de salida con sus ID, el resultado del cotejo y los intervalos de frames esperados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpAudioSelectionDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `code: "missing-region" \| "conflicting-region" \| "invalid-take-group-channel" \| "missing-active-comp" \| "managed-region-automation" \| "duplicate-visit-override" \| "unresolved-finite-visit" \| "invalid-visit-source" \| "visit-override-outside-group" \| "unresolved-visit-comp" \| AudioTransitionCode \| AudioMemberCode \| AudioCropDiagnosticCode \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode` | — |
| `documentPath: string` | — |
| `pointer: string` | — |
| `subjectId: string` | — |
| `cropCheck?: OstfpAudioCropCheck` | — |

**Usado por** [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups) · [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups)

[Declaración](../../../../../../sdk/typescript/src/package.ts#L158)

## OstfpAudioVisitInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudiovisitinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudiovisitinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudiovisitinspection)

**Cuándo usarla**　Averigua qué toma y pasaje suenan durante repeticiones o saltos.

**Qué se obtiene**　Asocia cada Visit con su intervalo en la partitura y sigue el montaje elegido y los tramos de los recursos usados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpAudioVisitInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `cropChecks: readonly OstfpAudioCropCheck[]` | — |
| `groups: readonly { readonly groupId: string; readonly compId: string \| null; readonly source: "saved" \| "visit" }[]` | — |
| `segments: readonly OstfpAudioVisitSegment[]` | — |
| `slices: readonly OstfpAudioVisitSlice[]` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L253)

## OstfpAudioVisitSegment

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudiovisitsegment) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudiovisitsegment) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudiovisitsegment)

**Cuándo usarla**　Averigua qué toma y pasaje suenan durante repeticiones o saltos.

**Qué se obtiene**　Asocia cada Visit con su intervalo en la partitura y sigue el montaje elegido y los tramos de los recursos usados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpAudioVisitSegment
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `sourceStartTick: number` | — |
| `sourceEndTick: number` | — |
| `visitStartTick: number` | — |
| `visitEndTick: number` | — |
| `entry: "visit-entry" \| "continuous" \| "hard-cut"` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L205)

## OstfpAudioVisitSlice

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpaudiovisitslice) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpaudiovisitslice) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpaudiovisitslice)

**Cuándo usarla**　Averigua qué toma y pasaje suenan durante repeticiones o saltos.

**Qué se obtiene**　Asocia cada Visit con su intervalo en la partitura y sigue el montaje elegido y los tramos de los recursos usados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpAudioVisitSlice
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `regionId: string` | — |
| `assetId: string` | — |
| `segmentIndex: number` | — |
| `startTick: number` | — |
| `endTick: number` | — |
| `visitStartTick: number` | — |
| `visitEndTick: number` | — |
| `regionStartOffsetTicks: number` | — |
| `regionEndOffsetTicks: number` | — |
| `regionDurationTicks: number` | — |
| `phase: Readonly< OstfpNativePhase \| { mode: "fit"; denominator: string; startNumerator: string; endNumerator: string } >` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L222)

## OstfpAutomationValue

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpautomationvalue) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpautomationvalue) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpautomationvalue)

**Cuándo usarla**　Muestra qué valor de parámetro se aplica en la posición del cursor.

**Qué se obtiene**　Relaciona el carril y el destino de control con el origen del valor y el resultado evaluado.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpAutomationValue
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `laneId: string` | — |
| `targetKind: string` | — |
| `targetId: string` | — |
| `parameter: string` | — |
| `source: "static" \| "point" \| "linear" \| "held" \| "unresolved-baseline" \| "outside-region"` | — |
| `value: number \| boolean \| null` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L274)

## OstfpFitAudioRegionFrame

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpfitaudioregionframe) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpfitaudioregionframe) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpfitaudioregionframe)

**Cuándo usarla**　Relacionar la posición de reproducción de una región fit con el cursor de la forma de onda.

**Qué se obtiene**　Leer el fotograma exacto como fracción y consultar la política de tono guardada.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Fotograma exacto de origen de una región fit con audio enlazado en un Source Tick guardado.

~~~typescript
OstfpFitAudioRegionFrame
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `regionId: string` | — |
| `channelId: string` | — |
| `documentPath: string` | — |
| `sourceAssetId: string` | — |
| `sourceTick: number` | — |
| `sourceFrame: Readonly<{ numerator: string; denominator: string }>` | — |
| `pitchPolicy: "followRate" \| "preserve"` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L1545) · [Contrato de la operación](../../API_REFERENCE.md#read-the-source-frame-of-a-fit-audio-region)

## OstfpFixedVisitEvents

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpfixedvisitevents) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpfixedvisitevents) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpfixedvisitevents)

**Cuándo usarla**　Programa notas y eventos MIDI que cruzan límites de Visits finitas.

**Qué se obtiene**　Relaciona el inicio y fin de notas y los eventos discretos de la Visit con las pistas, clips y notas originales.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
OstfpFixedVisitEvents
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `midiEntryPrograms: readonly OstfpMidiEntryProgram[]` | — |
| `midiEntryState: readonly OstfpMidiEntryState[]` | — |
| `midiEntryOrder: readonly OstfpMidiEntryOrder[]` | — |
| `midiEntryWarnings: readonly OstfpMidiEntryWarning[]` | — |
| `gates: readonly { readonly trackId: string; readonly clipId: string; readonly noteId: string; readonly sourceAttackTick: number; readonly sourceReleaseTick: number; readonly onset: boolean; readonly cut: boolean; readonly conditional: boolean }[]` | — |
| `midiEvents: readonly { readonly trackId: string; readonly clipId: string; readonly eventId: string; readonly targetNoteId: string \| null; readonly status: "untargeted" \| "target-not-active" \| "conditional-target" \| "target-active" }[]` | — |
| `unsupportedTrackIds: readonly string[]` | — |
| `clipChoiceDependencyDiagnostics: readonly CoreTakeGroupDiagnostic[]` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L371)

## OstfpInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpinspection)

**Cuándo usarla**　Explora la partitura y los recursos de un proyecto.

**Qué se obtiene**　Abre el proyecto con la operación de su versión para examinar partitura, miembros y referencias conservando los bytes originales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
OstfpInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `inspectPreparedSessionRoute(): Readonly<{ planId: string; visitId: string; anchorIndex: number; route: ReturnType<typeof inspectBoundScorePerformancePlanRoute> }> \| null` | Verificar las condiciones de inicio y los caminos de juego almacenados en la sesión preparada. |
| `inspectPerformancePlanRoute(planId: string): ReturnType<typeof inspectBoundScorePerformancePlanRoute>` | Siga un plan de juego limitado y vea cuáles son las zonas de la puntuación que se jugarán en qué orden. |
| `inspectProductionDeviceChain(channelId: string): readonly OstfpProductionDeviceSlot[]` | Obtener el espacio de la herramienta del canal y el estado almacenado en orden de configuración. |
| `inspectAudioVisitOverrideDiagnostics(maxChecks: number, includeSavedSelection?: boolean): readonly OstfpAudioSelectionDiagnostic[]` | Visit muestra el problema de elección de voz que surge con otra especificación de take junto con el objeto. |
| `inspectVisitPlayback(planId: string, visitId: string, visitTick: number, maxChecks: number): OstfpVisitPlaybackInspection` | Consulte las opciones de la localización de la carcasa en Visit y el estado de Production. |
| `inspectPlaybackAt(sourceTick: number): OstfpPlaybackAtInspection` | Con el marcador indicado en la puntuación, verás los materiales y la preparación necesarios para la reproducción. |
| `inspectProductionAutomation(sourceTick: number): readonly OstfpAutomationValue[]` | En el marcador indicado sobre la puntuación, se evalúa el valor de la línea automática almacenada. |
| `inspectLiveAudioComp(groupId: string, options?: OstfpLiveAudioOptions): OstfpLiveAudioInspection` | Verificar el Comp seleccionado en condiciones de inicio en vivo y mantener las opciones almacenadas. |
| `validateVisitAudioModel(planId: string, visitId: string, maxChecks: number, maxIntervals: number): { readonly checkedIntervals: number; readonly visitEndTick: number }` | Verificar el modelo de voz dentro de Visit y obtener el número de zonas confirmadas y el final de Visit. |
| `inspectAudioVisit(planId: string, visitId: string, maxChecks: number): OstfpAudioVisitInspection` | En esta visita de reproducción repetida, veremos cuáles son las zonas sonoras de la compa que utilizamos. |
| `storedRenderers: OstfpStoredRenderersInspection \| null` | — |
| `playback: OstfpPlaybackInspection \| null` | — |
| `productionRouting: OstfpProductionRoutingInspection \| null` | — |
| `portableDeviceDependencies: readonly OstfpPortableDeviceInspection[]` | — |
| `scope: "manifest-member-bindings"` | — |
| `original: ByteSequence` | — |
| `score: CoreInspection<Version>` | — |
| `history?: Awaited<ReturnType<typeof validateNativeOstfpHistory>>` | — |
| `scorePath: string` | — |
| `memberPaths: readonly string[]` | — |
| `opaqueDocumentPaths: readonly string[]` | — |
| `requiredOpaqueDocumentPaths: readonly string[]` | — |
| `dspGraphIds: readonly string[]` | — |
| `resourceUses: readonly OstfpResourceUseInspection[]` | — |
| `unboundResources: readonly UnboundOstfpResource[]` | — |
| `unresolvedExternalAssetIds: readonly string[]` | — |
| `resolveExternalAsset(assetId: string): ByteSequence` | Devuelve la copia verificada del recurso externo del Manifest que entregó el host. |
| `readMember(path: string): ByteSequence` | Lea los archivos dentro del paquete en el paso especificado. |
| `resolveResource(documentPath: string, resourceKind: string, resourceId: string): ByteSequence` | Identificar y utilizar los activos que se refieren a los documentos. |

**Usado por** [assessOstfpNativeRestore](archive.md#assessostfpnativerestore) · [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) · [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject) · [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot) · [inspectEditionGenerationContext](generation.md#inspecteditiongenerationcontext)

[Declaración](../../../../../../sdk/typescript/src/package.ts#L394) · [Contrato de la operación](../../API_REFERENCE.md#open-a-score-or-project)

## OstfpLimits

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfplimits) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfplimits) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfplimits)

**Cuándo usarla**　Limita el consumo de memoria al abrir un proyecto grande.

**Qué se obtiene**　Fija límites adecuados para el tamaño del archivo, número de miembros y volumen descomprimido.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
OstfpLimits
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `maxArchiveBytes: number` | — |
| `maxMembers: number` | — |
| `maxExpandedBytes: number` | — |

**Usado por** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate)

[Declaración](../../../../../../sdk/typescript/src/zip.ts#L18) · [Contrato de la operación](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project)

## OstfpLiveAudioInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpliveaudioinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpliveaudioinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpliveaudioinspection)

**Cuándo usarla**　Elige una toma durante la ejecución según la selección manual o el orden de activación.

**Qué se obtiene**　Indica las condiciones de selección en vivo y consulta el montaje, la región elegida y los motivos de cualquier alternativa.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpLiveAudioInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `groupId: string` | — |
| `compId: string \| null` | — |
| `source: "saved" \| "manual" \| "cycle" \| "random" \| "weighted" \| "fallback"` | — |
| `fallbackReason: "unknown-manual-comp" \| "missing-launch-index" \| "missing-unit-draw" \| null` | — |
| `regionIds: readonly string[]` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L266)

## OstfpLiveAudioOptions

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpliveaudiooptions) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpliveaudiooptions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpliveaudiooptions)

**Cuándo usarla**　Elige una toma durante la ejecución según la selección manual o el orden de activación.

**Qué se obtiene**　Indica las condiciones de selección en vivo y consulta el montaje, la región elegida y los motivos de cualquier alternativa.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpLiveAudioOptions
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `manualCompId?: string \| null` | — |
| `launchIndex?: number` | — |
| `unitDraw?: number` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L260)

## OstfpMidiEntryOrder

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpmidientryorder) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpmidientryorder) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpmidientryorder)

**Cuándo usarla**　Determina el estado MIDI al saltar a un punto de la canción.

**Qué se obtiene**　Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
OstfpMidiEntryOrder
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `event: OstfpMidiEntryWarning` | — |
| `controller: number \| null` | — |
| `order: number` | — |
| `value: number` | — |
| `orderStatus: "unique-key" \| "tied-key" \| "unresolved-route"` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L346)

## OstfpMidiEntryProgram

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpmidientryprogram) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpmidientryprogram) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpmidientryprogram)

**Cuándo usarla**　Determina el estado MIDI al saltar a un punto de la canción.

**Qué se obtiene**　Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
OstfpMidiEntryProgram
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `program: OstfpMidiEntryOrder` | — |
| `bankMsb: number \| null` | — |
| `bankLsb: number \| null` | — |
| `status: "explicit" \| "missing-bank" \| "ambiguous-order"` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L364)

## OstfpMidiEntryState

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpmidientrystate) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpmidientrystate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpmidientrystate)

**Cuándo usarla**　Determina el estado MIDI al saltar a un punto de la canción.

**Qué se obtiene**　Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
OstfpMidiEntryState
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `busId: string` | — |
| `channel: number` | — |
| `eventType: OstfpMidiEntryWarning["eventType"]` | — |
| `controller: number \| null` | — |
| `sourceEntryTick: number` | — |
| `value: number \| null` | — |
| `status: "explicit" \| "tied-key"` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L354)

## OstfpMidiEntryWarning

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpmidientrywarning) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpmidientrywarning) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpmidientrywarning)

**Cuándo usarla**　Determina el estado MIDI al saltar a un punto de la canción.

**Qué se obtiene**　Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
OstfpMidiEntryWarning
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `eventId: string` | — |
| `eventType: "controlChange" \| "programChange" \| "pitchBend"` | — |
| `channel: number \| null` | — |
| `sourceEventTick: number` | — |
| `sourceEntryTick: number` | — |
| `busId: string \| null` | — |
| `busStatus: "resolved" \| "undeclared" \| "missing" \| "ambiguous"` | — |
| `effectiveChannel: number \| null` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L333)

## OstfpNativeAudioRegionPlacement

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativeaudioregionplacement) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativeaudioregionplacement) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativeaudioregionplacement)

**Cuándo usarla**　Colocar una región guardada con su audio original y tiempo exacto.

**Qué se obtiene**　Leer el audio referenciado, el intervalo de recorte, la frecuencia de muestreo y las posiciones exactas de inicio y fin.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Posiciones exactas de una región de audio nativa guardada y su recorte de origen vinculado.

~~~typescript
OstfpNativeAudioRegionPlacement
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `regionId: string` | — |
| `channelId: string` | — |
| `documentPath: string` | — |
| `sourceAssetId: string` | — |
| `sampleRateHz: number` | — |
| `sourceStartFrame: number` | — |
| `sourceFrameCount: number` | — |
| `start: CoreSourceFramePosition` | — |
| `end: CoreSourceFramePosition` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L1556) · [Contrato de la operación](../../API_REFERENCE.md#read-a-saved-native-audio-region-placement)

## OstfpNativePhase

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativephase) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativephase) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativephase)

**Cuándo usarla**　Localiza el punto de lectura al empezar a reproducir dentro de una región de audio.

**Qué se obtiene**　Consulta las fases inicial y final y las fracciones de frame para decidir el redondeo y cómo tratar el final del recurso.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
type OstfpNativePhase = Readonly<{ mode: "native"; sourceStartFrame: number; sourceFrameCount: number; } & ( { status: "missing-sample-rate" | "invalid-tempo-map" | "missing-tempo" | "precision-limit" } | { status: "integrated"; start: { readonly numerator: string; readonly denominator: string }; end: { readonly numerator: string; readonly denominator: string }; exhaustion: "exhausted-at-entry" | "reaches-window-end" | "within-window" } )>
~~~

[Declaración](../../../../../../sdk/typescript/src/package.ts#L213)

## OstfpNativeRestoreRequest

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativerestorerequest) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativerestorerequest) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativerestorerequest)

**Cuándo usarla**　Comprueba los requisitos antes de restaurar el estado de un complemento en otro host.

**Qué se obtiene**　Comprueba el OSTFP original, el dispositivo, el motor y el estado guardado, y comunica el motivo de rechazo o la próxima comprobación.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpNativeRestoreRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `channelId: string` | — |
| `deviceId: string` | — |
| `expectedArchiveSha256: string` | — |
| `renderer: { readonly format: string; readonly pluginId: string; readonly version?: string; readonly namespace?: string; } \| null` | — |

**Usado por** [assessOstfpNativeRestore](archive.md#assessostfpnativerestore)

[Declaración](../../../../../../sdk/typescript/src/ostfp-native-restore.ts#L5)

## OstfpNativeSidechainBindingStatus

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativesidechainbindingstatus) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativesidechainbindingstatus) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativesidechainbindingstatus)

**Cuándo usarla**　Comprobar si una cadena lateral guardada coincide con un puerto observado por el anfitrión.

**Qué se obtiene**　Compara la identidad del dispositivo y del plug-in, el ID del puerto y el número de canales para distinguir la causa de una discrepancia.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
type OstfpNativeSidechainBindingStatus = "device-mismatch" | "port-mismatch" | "width-mismatch" | "disabled" | "matched"
~~~

[Declaración](../../../../../../sdk/typescript/src/package.ts#L459)

## OstfpNativeSidechainPort

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativesidechainport) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativesidechainport) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativesidechainport)

**Cuándo usarla**　Comprobar si una cadena lateral guardada coincide con un puerto observado por el anfitrión.

**Qué se obtiene**　Compara la identidad del dispositivo y del plug-in, el ID del puerto y el número de canales para distinguir la causa de una discrepancia.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Una entrada de cadena lateral observada por un adaptador de anfitrión en un dispositivo cargado.

~~~typescript
OstfpNativeSidechainPort
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `deviceId: string` | — |
| `format: "clap" \| "vst3" \| "au"` | — |
| `pluginId: string` | — |
| `portId: string` | — |
| `channels: number` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L451) · [Contrato de la operación](../../API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input)

## OstfpNativeStateInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpnativestateinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpnativestateinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpnativestateinspection)

**Cuándo usarla**　Busca el recurso necesario para restaurar el estado guardado de un complemento.

**Qué se obtiene**　Relaciona el recurso de estado con el dispositivo y comprueba su disponibilidad antes de entregarlo al anfitrión.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpNativeStateInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `deviceId: string` | — |
| `assetId: string` | — |
| `requiredBySavedSelection: boolean` | — |
| `status: OstfpStoredAssetStatus \| "missing-plugin"` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L180)

## OstfpPlanSourceTick

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplansourcetick) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplansourcetick) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplansourcetick)

**Cuándo usarla**　Encontrar el origen de un fotograma de salida en una repetición o salto.

**Qué se obtiene**　Identificar la Visit y el segmento y obtener el Source Tick original sin redondeo.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Source Tick original de un fotograma de salida en un Plan finito ordenado.

~~~typescript
OstfpPlanSourceTick
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `outputFrame: number` | — |
| `visitId: string` | — |
| `segmentIndex: number` | — |
| `sourceTick: Readonly<{ numerator: string; denominator: string }>` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L1537) · [Contrato de la operación](../../API_REFERENCE.md#map-plan-output-frames-to-source-positions)

## OstfpPlaybackAtInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackatinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackatinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackatinspection)

**Cuándo usarla**　Muestra las regiones candidatas y el estado de silencio en un tick concreto.

**Qué se obtiene**　Sigue la selección y las rutas para determinar qué regiones y canales pueden sonar.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpPlaybackAtInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `routing: OstfpPlaybackRoutingAt` | — |
| `sourceTick: number` | — |
| `regions: readonly OstfpPlaybackAtRegion[]` | — |
| `deviceStates: readonly { readonly deviceId: string; readonly enabled: boolean; readonly bypass: boolean }[]` | — |
| `portableDevices: readonly OstfpPortableDeviceInspection[]` | — |
| `nativeStateRequirements: readonly Pick<OstfpNativeStateInspection, "deviceId" \| "assetId" \| "status">[]` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L311)

## OstfpPlaybackAtRegion

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackatregion) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackatregion) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackatregion)

**Cuándo usarla**　Muestra las regiones candidatas y el estado de silencio en un tick concreto.

**Qué se obtiene**　Sigue la selección y las rutas para determinar qué regiones y canales pueden sonar.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpPlaybackAtRegion
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `channelId: string` | — |
| `assetId: string` | — |
| `selection: AudioRegionSelection` | — |
| `regionMuted: boolean` | — |
| `channelMuted: boolean \| null` | — |
| `status: OstfpPlaybackRegionInspection["status"]` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L283)

## OstfpPlaybackInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackinspection)

**Cuándo usarla**　Enumera el recurso de audio seleccionado para cada región de la canción.

**Qué se obtiene**　Usa las selecciones guardadas y los problemas detectados para identificar regiones reproducibles.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpPlaybackInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `selectionDiagnostics: readonly OstfpAudioSelectionDiagnostic[]` | — |
| `regions: readonly OstfpPlaybackRegionInspection[]` | — |
| `selectionIssues: readonly string[]` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L172)

## OstfpPlaybackRegionInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackregioninspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackregioninspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackregioninspection)

**Cuándo usarla**　Enumera el recurso de audio seleccionado para cada región de la canción.

**Qué se obtiene**　Usa las selecciones guardadas y los problemas detectados para identificar regiones reproducibles.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpPlaybackRegionInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `channelId: string` | — |
| `sourceAssetId: string` | — |
| `selection: AudioRegionSelection` | — |
| `status: "not-required" \| "selection-conflict" \| "invalid-channel" \| "undeclared" \| "wrong-kind" \| "source-frame-range" \| "bound" \| "unbound"` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L150)

## OstfpPlaybackRouteAt

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackrouteat) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackrouteat) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackrouteat)

**Cuándo usarla**　Sigue la ruta de audio de un canal hasta la salida principal.

**Qué se obtiene**　Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpPlaybackRouteAt
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `gate: "passes" \| "disabled" \| "muted" \| "unresolved"` | — |
| `tapPoint: "preFader" \| "postFader" \| null` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L293)

## OstfpPlaybackRoutingAt

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpplaybackroutingat) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpplaybackroutingat) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpplaybackroutingat)

**Cuándo usarla**　Sigue la ruta de audio de un canal hasta la salida principal.

**Qué se obtiene**　Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpPlaybackRoutingAt
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `solo: OstfpSoloInspection \| null` | — |
| `edges: readonly OstfpPlaybackRouteAt[]` | — |
| `masterPathChannelIds: readonly string[] \| null` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L305)

## OstfpPortableDeviceInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpportabledeviceinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpportabledeviceinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpportabledeviceinspection)

**Cuándo usarla**　Examina el grafo y las conexiones necesarios para ejecutar un dispositivo con Portable DSP.

**Qué se obtiene**　Identifica nodos de salida, recursos referenciados y cadenas laterales necesarias para preparar la ejecución.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

~~~typescript
OstfpPortableDeviceInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `routing: OstfpPortableRoutingInspection \| null` | — |
| `deviceId: string` | — |
| `enabled: boolean` | — |
| `bypass: boolean` | — |
| `graphId: string \| null` | — |
| `status: "disabled" \| "missing-graph" \| "role-mismatch" \| "missing-production-pin" \| "invalid-connections" \| "instantaneous-cycle" \| "mapped"` | — |
| `outputNodeIds: readonly string[]` | — |
| `resourceUses: readonly OstfpResourceUseInspection[]` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L123)

## OstfpPortableRoutingInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpportableroutinginspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpportableroutinginspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpportableroutinginspection)

**Cuándo usarla**　Examina el grafo y las conexiones necesarios para ejecutar un dispositivo con Portable DSP.

**Qué se obtiene**　Identifica nodos de salida, recursos referenciados y cadenas laterales necesarias para preparar la ejecución.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

~~~typescript
OstfpPortableRoutingInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `channelId: string \| null` | — |
| `slotStatus: "missing-slot" \| "ambiguous-slot" \| "slot-width-mismatch" \| "mapped"` | — |
| `sidechains: readonly OstfpSidechainInspection[]` | — |
| `missingRequiredSidechainPortIds: readonly string[]` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L116)

## OstfpPrefixInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpprefixinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpprefixinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpprefixinspection)

**Cuándo usarla**　Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.

**Qué se obtiene**　Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
OstfpPrefixInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `scope: "local-header-prefix"` | — |

**Usado por** [inspectOstfpPrefix](archive.md#inspectostfpprefix)

[Declaración](../../../../../../sdk/typescript/src/ostfp.ts#L3)

## OstfpProductionDeviceSlot

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpproductiondeviceslot) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpproductiondeviceslot) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpproductiondeviceslot)

**Cuándo usarla**　Muestra el orden y el estado guardados de los efectos de la mesa de mezclas.

**Qué se obtiene**　Consulta los dispositivos activos o en bypass y el complemento y estado declarados para cada ranura.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpProductionDeviceSlot
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `deviceId: string` | — |
| `role: string` | — |
| `enabled: boolean` | — |
| `bypass: boolean` | — |
| `onUnavailable: "reportAndPreserve" \| "preserveAndBypass" \| "preserveAndSilence" \| null` | — |
| `plugin: Readonly<RecordValue> \| null` | — |
| `state: OstfpNativeStateInspection \| null` | — |
| `stateBytes: ByteSequence \| null` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L479)

## OstfpProductionRoute

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpproductionroute) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpproductionroute) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpproductionroute)

**Cuándo usarla**　Sigue la ruta de audio de un canal hasta la salida principal.

**Qué se obtiene**　Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpProductionRoute
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `kind: "output" \| "send" \| "sidechain"` | — |
| `sourceChannelId: string` | — |
| `targetChannelId: string` | — |
| `enabled: boolean` | — |
| `id?: string` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L134)

## OstfpProductionRoutingInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpproductionroutinginspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpproductionroutinginspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpproductionroutinginspection)

**Cuándo usarla**　Sigue la ruta de audio de un canal hasta la salida principal.

**Qué se obtiene**　Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpProductionRoutingInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `edges: readonly OstfpProductionRoute[]` | — |
| `issues: readonly { readonly path: string; readonly code: string }[]` | — |
| `cycleStatus: "detected" \| "indeterminate" \| "not-detected"` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L142)

## OstfpProductionSidechain

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpproductionsidechain) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpproductionsidechain) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpproductionsidechain)

**Cuándo usarla**　Leer el origen, la ganancia y el panorama de la cadena lateral.

**Qué se obtiene**　El ID de conexión permite leer el canal y panorama de origen, el dispositivo y puerto de destino, la ganancia, la toma y los controles de silencio.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Conexión guardada, destino y controles de origen en un grafo de Production resuelto.

~~~typescript
OstfpProductionSidechain
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `sourceChannelId: string` | — |
| `sourceChannels: 1 \| 2` | — |
| `sourceGainDb: number` | — |
| `sourcePan?: number` | El panorama guardado de origen si se declara en el canal de Production. |
| `sourceMuted: boolean` | — |
| `targetChannelId: string` | — |
| `targetDeviceId: string` | — |
| `targetPortId: string` | — |
| `tapPoint: "preFader" \| "postFader"` | — |
| `followMute: boolean` | — |
| `gainDb: number` | — |
| `enabled: boolean` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L462) · [Contrato de la operación](../../API_REFERENCE.md#read-saved-sidechain-controls)

## OstfpRenderAlternativeInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfprenderalternativeinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfprenderalternativeinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfprenderalternativeinspection)

**Cuándo usarla**　Busca audio de respaldo cuando un complemento no esté disponible.

**Qué se obtiene**　Identifica el dispositivo o región asociados al recurso y consulta su disponibilidad.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpRenderAlternativeInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `relationship?: "unassessed" \| "approximation"` | — |
| `basis?: "author-declaration" \| "authored-fixture"` | — |
| `deviceId: string` | — |
| `graphId: string` | — |
| `assetId: string` | — |
| `assetStatus: OstfpStoredAssetStatus` | — |
| `regionIds: readonly string[]` | — |
| `savedRegionIds: readonly string[]` | — |
| `issues: readonly string[]` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L187)

## OstfpResourceMetadataIssue

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpresourcemetadataissue) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpresourcemetadataissue) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpresourcemetadataissue)

**Cuándo usarla**　Averigua por qué no se puede usar un recurso referenciado por un grafo o documento auxiliar.

**Qué se obtiene**　Sigue el origen, el destino, el estado de resolución y los problemas de metadatos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
type OstfpResourceMetadataIssue = | "coefficient-byte-length" | "sample-rate" | "audio-channels" | "source-frame-range" | "sample-loop-range"
~~~

[Declaración](../../../../../../sdk/typescript/src/package.ts#L90)

## OstfpResourceUseInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpresourceuseinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpresourceuseinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpresourceuseinspection)

**Cuándo usarla**　Averigua por qué no se puede usar un recurso referenciado por un grafo o documento auxiliar.

**Qué se obtiene**　Sigue el origen, el destino, el estado de resolución y los problemas de metadatos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpResourceUseInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `dspGraphId: string \| null` | — |
| `metadataIssues: readonly OstfpResourceMetadataIssue[]` | — |
| `documentPath: string` | — |
| `sourcePointer: string` | — |
| `targetDocumentPath: string \| null` | — |
| `resourceKind: string` | — |
| `resourceId: string` | — |
| `status: "bound" \| "unbound" \| "undeclared" \| "wrong-kind" \| "missing-production" \| "missing-production-pin"` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L97)

## OstfpScoreSubtitleEditPreview

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpscoresubtitleeditpreview) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpscoresubtitleeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpscoresubtitleeditpreview)

**Cuándo usarla**　Revisa la sustitución de un subtítulo existente.

**Qué se obtiene**　Compara el original con la vista previa del nuevo subtítulo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Previsión para un Subtitle de puntuación.

~~~typescript
OstfpScoreSubtitleEditPreview
~~~

**Usado por** [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit)

[Declaración](../../../../../../sdk/typescript/src/package.ts#L4965)

## OstfpScoreSubtitlePresenceEditPreview

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpscoresubtitlepresenceeditpreview) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpscoresubtitlepresenceeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpscoresubtitlepresenceeditpreview)

**Cuándo usarla**　Revisa cómo quedaría la partitura al añadir o quitar el subtítulo.

**Qué se obtiene**　Compara el campo antes y después del cambio propuesto.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Previsión para añadir o eliminar el subtitulo de los resultados.

~~~typescript
OstfpScoreSubtitlePresenceEditPreview
~~~

**Usado por** [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) · [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval)

[Declaración](../../../../../../sdk/typescript/src/package.ts#L4967)

## OstfpScoreTitleEditPreview

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpscoretitleeditpreview) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpscoretitleeditpreview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpscoretitleeditpreview)

**Cuándo usarla**　Revisa un cambio de título antes de confirmarlo.

**Qué se obtiene**　Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Previsión para una sustitución de título de puntuación.

~~~typescript
OstfpScoreTitleEditPreview
~~~

**Usado por** [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit)

[Declaración](../../../../../../sdk/typescript/src/package.ts#L4964)

## OstfpScoreTitleImpact

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpscoretitleimpact) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpscoretitleimpact) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpscoretitleimpact)

**Cuándo usarla**　Revisa un cambio de título antes de confirmarlo.

**Qué se obtiene**　Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
OstfpScoreTitleImpact
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `documentPath: string` | — |
| `pointer: string` | — |
| `targetPath: string` | — |
| `kind: "score-digest" \| "companion-digest" \| "production-digest"` | — |
| `currentSha256: string` | — |
| `resultingSha256?: string` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L4945)

## OstfpSidechainInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpsidechaininspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpsidechaininspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpsidechaininspection)

**Cuándo usarla**　Comprueba qué rutas de señal siguen activas con solo o cadena lateral.

**Qué se obtiene**　Examina los canales fuente seleccionados, las conexiones de cadena lateral y su estado de activación.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpSidechainInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `sourceChannelId: string` | — |
| `targetPortId: string` | — |
| `enabled: boolean` | — |
| `status: "unknown-port" \| "duplicate-target" \| "invalid-target" \| "missing-source" \| "invalid-source" \| "width-mismatch" \| "disabled" \| "mapped"` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L108)

## OstfpSoloInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpsoloinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpsoloinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpsoloinspection)

**Cuándo usarla**　Comprueba qué rutas de señal siguen activas con solo o cadena lateral.

**Qué se obtiene**　Examina los canales fuente seleccionados, las conexiones de cadena lateral y su estado de activación.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpSoloInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `active: boolean` | — |
| `selectedSourceChannelIds: readonly string[]` | — |
| `sourceChannelIdsWithMasterPath: readonly string[]` | — |
| `eligibleSidechainIds: readonly string[]` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L298)

## OstfpStoredRenderersInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpstoredrenderersinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpstoredrenderersinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpstoredrenderersinspection)

**Cuándo usarla**　Busca audio de respaldo cuando un complemento no esté disponible.

**Qué se obtiene**　Identifica el dispositivo o región asociados al recurso y consulta su disponibilidad.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
OstfpStoredRenderersInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `nativeStates: readonly OstfpNativeStateInspection[]` | — |
| `alternatives: readonly OstfpRenderAlternativeInspection[]` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L200)

## OstfpVelocityEditReview

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpvelocityeditreview) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpvelocityeditreview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpvelocityeditreview)

**Cuándo usarla**　Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete.

**Qué se obtiene**　Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
OstfpVelocityEditReview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `documentPath: string` | — |
| `role: string` | — |
| `reasons: readonly string[]` | — |

**Usado por** [inspectOstfpToolsEditScope](archive.md#inspectostfptoolseditscope) · [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope)

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6295)

## OstfpVelocityEditReviewError

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpvelocityeditreviewerror) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpvelocityeditreviewerror) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpvelocityeditreviewerror)

**Cuándo usarla**　Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete.

**Qué se obtiene**　Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
OstfpVelocityEditReviewError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `constructor(readonly reviews: readonly OstfpVelocityEditReview[]): OstfpVelocityEditReviewError` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6301) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## OstfpVisitPlaybackInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpvisitplaybackinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpvisitplaybackinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpvisitplaybackinspection)

**Cuándo usarla**　Determina si cada pista suena al repetirse un compás.

**Qué se obtiene**　Examina la realización de la Visit, el estado de solo y la ruta a la salida principal en esa pasada.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
OstfpVisitPlaybackInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `fixedEvents: OstfpFixedVisitEvents` | — |
| `scoreTracks: readonly OstfpVisitScoreTrackInspection[]` | — |
| `visitTick: number` | — |
| `segmentIndex: number` | — |
| `visit: OstfpAudioVisitInspection` | — |
| `playback: OstfpPlaybackAtInspection` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L385)

## OstfpVisitScoreTrackInspection

[EN](../../../../en/sdk/reference/typescript/archive.md#ostfpvisitscoretrackinspection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#ostfpvisitscoretrackinspection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#ostfpvisitscoretrackinspection)

**Cuándo usarla**　Determina si cada pista suena al repetirse un compás.

**Qué se obtiene**　Examina la realización de la Visit, el estado de solo y la ruta a la salida principal en esa pasada.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
OstfpVisitScoreTrackInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `trackId: string` | — |
| `channelId: string \| null` | — |
| `enabled: boolean` | — |
| `realization: "fixed" \| "open" \| "silent" \| "unspecified"` | — |
| `realizationSource: "part" \| "plan-default"` | — |
| `playingRole: string \| null` | — |
| `playingRoleSource: "visit-part" \| "direction" \| "track" \| null` | — |
| `status: "track-disabled" \| "fixed-input" \| "requires-realization" \| "silent" \| "unspecified"` | — |
| `soloSelected: boolean \| null` | — |
| `masterPath: boolean \| null` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L320)

## packageScore

[EN](../../../../en/sdk/reference/typescript/archive.md#packagescore) · [JA](../../../../ja/sdk/reference/typescript/archive.md#packagescore) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#packagescore)

**Cuándo usarla**　Entrega una partitura suelta en formato de proyecto.

**Qué se obtiene**　Obtén un OSTFP releído que conserva la partitura original e incorpora un Manifest.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Crea un OSTFP de tres miembros de una puntuación independiente, preservando sus bajetas originales.

~~~typescript
packageScore(source: Uint8Array, limits: OstfpLimits, projectId: string, title: string): Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>
~~~

**Llamada** `await packageScore(source, limits, projectId, title)`

**Devuelve** `Promise<OstfpWithExternalAssets<"6.0.0" | "5.4.0">>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3153) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-adoption.mjs#L17)

## preflightEditionOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#preflighteditionostfp) · [JA](../../../../ja/sdk/reference/typescript/archive.md#preflighteditionostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#preflighteditionostfp)

**Cuándo usarla**　Consultar operaciones disponibles y verificaciones antes de abrir un OSTFP.

**Qué se obtiene**　Evaluar por separado la conservación, la lectura, la preescucha, la edición, el renderizado y la ejecución en tiempo real.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Evalúa la apertura y la preservación exacta de los bytes. Puede solicitar de forma opcional un resumen de la partitura verificada por separado.

~~~typescript
preflightEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>, options: Readonly<{ includeScoreOverview?: boolean; expectedArchiveSha256?: string }> = {}): Promise<EditionOstfpPreflight>
~~~

**Llamada** `await preflightEditionOstfp(source, limits, externalAssets, options)`

**Devuelve** `Promise<EditionOstfpPreflight>`

[Declaración](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L147) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-transfer.mjs#L161)

## previewOstfpScoreSubtitleAddition

[EN](../../../../en/sdk/reference/typescript/archive.md#previewostfpscoresubtitleaddition) · [JA](../../../../ja/sdk/reference/typescript/archive.md#previewostfpscoresubtitleaddition) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#previewostfpscoresubtitleaddition)

**Cuándo usarla**　Revisa la adición de un subtítulo a una canción que no lo tiene.

**Qué se obtiene**　Obtén una vista previa que puedes contrastar con la identidad del original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Preview el impacto del paquete de la inserción de un subtitulo de puntuación ausente.

~~~typescript
previewOstfpScoreSubtitleAddition(source: Uint8Array, subtitle: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>
~~~

**Llamada** `await previewOstfpScoreSubtitleAddition(source, subtitle, limits)`

**Devuelve** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L5966) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleEdit

[EN](../../../../en/sdk/reference/typescript/archive.md#previewostfpscoresubtitleedit) · [JA](../../../../ja/sdk/reference/typescript/archive.md#previewostfpscoresubtitleedit) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#previewostfpscoresubtitleedit)

**Cuándo usarla**　Revisa la sustitución de un subtítulo existente.

**Qué se obtiene**　Compara el original con la vista previa del nuevo subtítulo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

El inventario digestiona los vínculos afectados por la sustitución de un subtitulo de puntuación existente.

~~~typescript
previewOstfpScoreSubtitleEdit(source: Uint8Array, subtitle: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitleEditPreview>>
~~~

**Llamada** `await previewOstfpScoreSubtitleEdit(source, subtitle, limits)`

**Devuelve** `Promise<Readonly<OstfpScoreSubtitleEditPreview>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L5957) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleRemoval

[EN](../../../../en/sdk/reference/typescript/archive.md#previewostfpscoresubtitleremoval) · [JA](../../../../ja/sdk/reference/typescript/archive.md#previewostfpscoresubtitleremoval) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#previewostfpscoresubtitleremoval)

**Cuándo usarla**　Revisa cómo quedaría la partitura al añadir o quitar el subtítulo.

**Qué se obtiene**　Compara el campo antes y después del cambio propuesto.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Preview el impacto del paquete de la eliminación de un subtitulo de puntuación existente.

~~~typescript
previewOstfpScoreSubtitleRemoval(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>
~~~

**Llamada** `await previewOstfpScoreSubtitleRemoval(source, limits)`

**Devuelve** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L5975) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreTitleEdit

[EN](../../../../en/sdk/reference/typescript/archive.md#previewostfpscoretitleedit) · [JA](../../../../ja/sdk/reference/typescript/archive.md#previewostfpscoretitleedit) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#previewostfpscoretitleedit)

**Cuándo usarla**　Revisa un cambio de título antes de confirmarlo.

**Qué se obtiene**　Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Inventario de los vínculos digestivos nativos verificados afectados por un título de puntuación.

~~~typescript
previewOstfpScoreTitleEdit(source: Uint8Array, title: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreTitleEditPreview>>
~~~

**Llamada** `await previewOstfpScoreTitleEdit(source, title, limits)`

**Devuelve** `Promise<Readonly<OstfpScoreTitleEditPreview>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L5948) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1150)

## ProductionWaveEvidenceReview

[EN](../../../../en/sdk/reference/typescript/archive.md#productionwaveevidencereview) · [JA](../../../../ja/sdk/reference/typescript/archive.md#productionwaveevidencereview) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#productionwaveevidencereview)

**Cuándo usarla**　Guardar en el historial el proyecto revisado antes de vincular un WAV.

**Qué se obtiene**　Indicar dónde guardar el historial y los nuevos ID de evidencia y recuperar la evidencia anterior desde el historial.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~typescript
ProductionWaveEvidenceReview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `historyId: string` | — |
| `historyPath: string` | — |
| `newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>` | — |
| `maxDocumentBytes: number` | — |

**Usado por** [bindOstfpProductionWave](archive.md#bindostfpproductionwave) · [clearOstfpAudioVisitCompSelection](archive.md#clearostfpaudiovisitcompselection) · [stageOstfpAudioVisitCompSelection](archive.md#stageostfpaudiovisitcompselection) · [stageOstfpNativeAudioRegionCrop](archive.md#stageostfpnativeaudioregioncrop) · [stageOstfpNativeAudioRegionMove](archive.md#stageostfpnativeaudioregionmove)

[Declaración](../../../../../../sdk/typescript/src/production-audio.ts#L11) · [Contrato de la operación](../../API_REFERENCE.md#bind-the-original-production-wav)

## readCoreSourceFramePositions

[EN](../../../../en/sdk/reference/typescript/archive.md#readcoresourceframepositions) · [JA](../../../../ja/sdk/reference/typescript/archive.md#readcoresourceframepositions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#readcoresourceframepositions)

**Cuándo usarla**　Convertir eventos de la partitura con cambios de tempo en posiciones de audio.

**Qué se obtiene**　Integra los fotogramas a partir de los BPM originales y devuelve fracciones exactas y posiciones redondeadas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Convierte Source Ticks ordenados en fracciones exactas e índices de muestreo a la frecuencia elegida. Redondea los empates al par.

~~~typescript
readCoreSourceFramePositions(source: Uint8Array, sourceTicks: readonly number[], sampleRateHz: number, maxInputBytes: number, maxChecks: number): readonly CoreSourceFramePosition[]
~~~

**Llamada** `readCoreSourceFramePositions(source, sourceTicks, sampleRateHz, maxInputBytes, maxChecks)`

**Devuelve** `readonly CoreSourceFramePosition[]`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L1569) · [Contrato de la operación](../../API_REFERENCE.md#map-saved-source-ticks-to-sample-frames) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-adoption.mjs#L30)

## readCoreSourceTickPositions

[EN](../../../../en/sdk/reference/typescript/archive.md#readcoresourcetickpositions) · [JA](../../../../ja/sdk/reference/typescript/archive.md#readcoresourcetickpositions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#readcoresourcetickpositions)

**Cuándo usarla**　Situar las notas WAV en el score desde el origen del audio.

**Qué se obtiene**　Convierte las posiciones de audio en fracciones reducidas de ticks de origen a través de cambios de tempo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Convierte marcos de audio en orden no decreciente a partir de un tick de origen explícito mediante el mapa de tempo escrito.

~~~typescript
readCoreSourceTickPositions(source: Uint8Array, audioFrames: readonly number[], sampleRateHz: number, originSourceTick: number, maxInputBytes: number, maxChecks: number): readonly CoreSourceTickPosition[]
~~~

**Llamada** `readCoreSourceTickPositions(source, audioFrames, sampleRateHz, originSourceTick, maxInputBytes, maxChecks)`

**Devuelve** `readonly CoreSourceTickPosition[]`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L1602) · [Ejemplo de uso](../../../../../../examples/sdk/preview-audio-note-alignment.mjs#L100)

## readOstfpDocumentBytes

[EN](../../../../en/sdk/reference/typescript/archive.md#readostfpdocumentbytes) · [JA](../../../../ja/sdk/reference/typescript/archive.md#readostfpdocumentbytes) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#readostfpdocumentbytes)

**Cuándo usarla**　Extrae una partitura o documento auxiliar tal como se guardó.

**Qué se obtiene**　Obtén sus bytes tras cotejar la ruta y la huella declaradas.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Lea uno de los resultados o compañeros únicamente declarados por su camino y digestión exactos almacenados.

~~~typescript
readOstfpDocumentBytes(source: Uint8Array, limits: OstfpLimits, path: string): Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>
~~~

**Llamada** `await readOstfpDocumentBytes(source, limits, path)`

**Devuelve** `Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L4847) · [Contrato de la operación](../../API_REFERENCE.md#read-a-declared-ostfp-document) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L60)

## removeCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/typescript/archive.md#removecandidateproductionhostextension) · [JA](../../../../ja/sdk/reference/typescript/archive.md#removecandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#removecandidateproductionhostextension)

**Cuándo usarla**　Elimina del proyecto una extensión concreta del anfitrión.

**Qué se obtiene**　Obtén el paquete sin la extensión identificada de forma inequívoca.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Remover una extensión de host únicamente identificada de la Producción candidato.

~~~typescript
removeCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string): Promise<ByteSequence>
~~~

**Llamada** `await removeCandidateProductionHostExtension(source, expected, limits, namespace, version)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6880) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1679)

## removeOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/typescript/archive.md#removeostfpdeviceautomationpoint) · [JA](../../../../ja/sdk/reference/typescript/archive.md#removeostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#removeostfpdeviceautomationpoint)

**Cuándo usarla**　Elimina un punto de automatización escalonada de un dispositivo.

**Qué se obtiene**　Devuelve un OSTFP tras comprobar el ZIP original y eliminar el punto del Source Tick indicado, conservando los demás puntos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara la eliminación de un punto de un carril de automatización escalonada guardado que contiene al menos dos puntos.

~~~typescript
removeOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number): Promise<ByteSequence>
~~~

**Llamada** `await removeOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6752) · [Contrato de la operación](../../API_REFERENCE.md#remove-a-saved-device-automation-point) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L46)

## removeOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/typescript/archive.md#removeostfpscoresubtitle) · [JA](../../../../ja/sdk/reference/typescript/archive.md#removeostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#removeostfpscoresubtitle)

**Cuándo usarla**　Elimina un subtítulo guardado.

**Qué se obtiene**　Obtén el resultado sin el campo de subtítulo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Remove un subtitulo de puntuación existente y reúne a compañeros de OSTFP apoyados.

~~~typescript
removeOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits): Promise<ByteSequence>
~~~

**Llamada** `await removeOstfpScoreSubtitle(source, expected, limits)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6062) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidatePackageTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#replacecandidatepackagetitleandreissueevidence) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replacecandidatepackagetitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacecandidatepackagetitleandreissueevidence)

**Cuándo usarla**　Mantén las pruebas vinculadas al Manifest actual después de renombrar un proyecto.

**Qué se obtiene**　Obtén el paquete renombrado con los vínculos de las pruebas afectadas actualizados.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Redigir el título del candidato Manifest y revisar explícitamente su evidencia incorporada.

~~~typescript
replaceCandidatePackageTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**Llamada** `await replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3555) · [Contrato de la operación](../../API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_tempo_save.mjs#L201)

## replaceCandidateProductionHostExtension

[EN](../../../../en/sdk/reference/typescript/archive.md#replacecandidateproductionhostextension) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replacecandidateproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacecandidateproductionhostextension)

**Cuándo usarla**　Aplica al proyecto la configuración revisada de una extensión del anfitrión.

**Qué se obtiene**　Obtén un paquete con los datos de la extensión actualizados. El anfitrión los interpreta y determina su compatibilidad.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Reemplazar una carga de pago opaca existente en un candidato OSTFP sin reincorporar Score.

~~~typescript
replaceCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, payload: Uint8Array): Promise<ByteSequence>
~~~

**Llamada** `await replaceCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6842) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1684)

## replaceCandidateScoreTitle

[EN](../../../../en/sdk/reference/typescript/archive.md#replacecandidatescoretitle) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replacecandidatescoretitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacecandidatescoretitle)

**Cuándo usarla**　Cambia el título de la canción en la partitura.

**Qué se obtiene**　Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Redigir el título de la puntuación en un candidato OSTFP dentro del contrato de reescritura de metadatos descifrados.

~~~typescript
replaceCandidateScoreTitle(source: Uint8Array, limits: OstfpLimits, title: string): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**Llamada** `await replaceCandidateScoreTitle(source, limits, title)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3574) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L20)

## replaceDraftPackageTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#replacedraftpackagetitleandreissueevidence) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replacedraftpackagetitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacedraftpackagetitleandreissueevidence)

**Cuándo usarla**　Mantén las pruebas vinculadas al Manifest actual después de renombrar un proyecto.

**Qué se obtiene**　Obtén el paquete renombrado con los vínculos de las pruebas afectadas actualizados.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Redigir el título del Manifiesto y reescrever explícitamente cada evidencia vinculante incorporada.

~~~typescript
replaceDraftPackageTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**Llamada** `await replaceDraftPackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3539) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4079)

## replaceDraftScoreTitleAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#replacedraftscoretitleandreissueevidence) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replacedraftscoretitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replacedraftscoretitleandreissueevidence)

**Cuándo usarla**　Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes.

**Qué se obtiene**　Aplica las ediciones de metadatos compatibles y reemite las pruebas. Las opciones de edición determinan el tratamiento de los renders asociados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Redigir el título de la puntuación, reprimir a los compañeros permitidos y reescribir las pruebas.

~~~typescript
replaceDraftScoreTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number, options: DraftScoreMetadataEditOptions = {}): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**Llamada** `await replaceDraftScoreTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes, options)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3546) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3755)

## replaceMinimalOstfpScoreTitle

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceminimalostfpscoretitle) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replaceminimalostfpscoretitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceminimalostfpscoretitle)

**Cuándo usarla**　Cambia el título de la canción en la partitura.

**Qué se obtiene**　Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Produce un nuevo OSTFP mínimo con un título de puntuación cambiado y que se ajusta a la digestión del Manifiesto.

~~~typescript
replaceMinimalOstfpScoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**Llamada** `await replaceMinimalOstfpScoreTitle(source, expected, title, limits)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6034) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpDeviceAutomationPoint

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfpdeviceautomationpoint) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfpdeviceautomationpoint) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfpdeviceautomationpoint)

**Cuándo usarla**　Edita un punto guardado de la automatización escalonada de un dispositivo.

**Qué se obtiene**　Devuelve un OSTFP tras comprobar el ZIP original y actualizar el valor normalizado del Source Tick indicado y el hash del documento Production.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un cambio de valor normalizado en un Source Tick existente de un carril de automatización escalonada guardado para un dispositivo.

~~~typescript
replaceOstfpDeviceAutomationPoint(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number, value: number): Promise<ByteSequence>
~~~

**Llamada** `await replaceOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, value)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6736) · [Contrato de la operación](../../API_REFERENCE.md#replace-a-saved-device-automation-point) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/write-saved-automation.mjs#L16)

## replaceOstfpPluginState

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfppluginstate) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfppluginstate) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfppluginstate)

**Cuándo usarla**　Guarda el estado editado en una ranura de plug-in existente.

**Qué se obtiene**　Devuelve un OSTFP tras comprobar el ZIP original y la identidad del dispositivo y reemplazar solo el recurso de estado exclusivo de esa ranura.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara el reemplazo de un estado de plug-in nativo vinculado exclusivamente a una ranura en OSTFP 2.0.

~~~typescript
replaceOstfpPluginState(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, channelId: string, deviceId: string, pluginFormat: "vst3" | "clap" | "au", pluginId: string, state: Uint8Array): Promise<ByteSequence>
~~~

**Llamada** `await replaceOstfpPluginState(source, expected, limits, channelId, deviceId, pluginFormat, pluginId, state)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6606) · [Contrato de la operación](../../API_REFERENCE.md#replace-saved-plug-in-state) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_opaque_plugin_state.mjs#L16)

## replaceOstfpScoreSubtitle

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfpscoresubtitle) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfpscoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfpscoresubtitle)

**Cuándo usarla**　Corrige el texto de un subtítulo existente.

**Qué se obtiene**　Obtén el resultado con el subtítulo sustituido.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Reemplaza un subtitulo de puntuación existente y reúne a compañeros de OSTFP apoyados.

~~~typescript
replaceOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**Llamada** `await replaceOstfpScoreSubtitle(source, expected, subtitle, limits)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6048) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpScoreTitle

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfpscoretitle) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfpscoretitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfpscoretitle)

**Cuándo usarla**　Cambia el título de la canción en la partitura.

**Qué se obtiene**　Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Substituir un título de puntuación en OSTFP mientras se mantienen todos los activos y obligaciones locales declarados.

~~~typescript
replaceOstfpScoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**Llamada** `await replaceOstfpScoreTitle(source, expected, title, limits)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6041) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1163)

## replaceOstfpSidechainGain

[EN](../../../../en/sdk/reference/typescript/archive.md#replaceostfpsidechaingain) · [JA](../../../../ja/sdk/reference/typescript/archive.md#replaceostfpsidechaingain) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#replaceostfpsidechaingain)

**Cuándo usarla**　Guardar la ganancia estática de la señal que llega al detector de un compresor u otro procesador.

**Qué se obtiene**　Verifique el ZIP de origen, el ID de conexión y el ID del dispositivo de destino para obtener un OSTFP con la ganancia de la conexión y el hash del documento Production actualizados.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un cambio de ganancia estática en una conexión de cadena lateral de Production guardada.

~~~typescript
replaceOstfpSidechainGain(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, connectionId: string, targetDeviceId: string, gainDb: number): Promise<ByteSequence>
~~~

**Llamada** `await replaceOstfpSidechainGain(source, expected, limits, connectionId, targetDeviceId, gainDb)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6679) · [Contrato de la operación](../../API_REFERENCE.md#edit-a-saved-sidechain-connection-gain) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check-shared-sidechain-hosts.mjs#L26)

## setCandidateScoreSubtitle

[EN](../../../../en/sdk/reference/typescript/archive.md#setcandidatescoresubtitle) · [JA](../../../../ja/sdk/reference/typescript/archive.md#setcandidatescoresubtitle) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#setcandidatescoresubtitle)

**Cuándo usarla**　Establece un subtítulo en una partitura 6.0 suelta o un paquete compatible.

**Qué se obtiene**　Obtén el resultado editado por separado de la entrada original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Configure un subtitulo de puntuación del candidato, o elimine agregando nulo.

~~~typescript
setCandidateScoreSubtitle(source: Uint8Array, limits: OstfpLimits, subtitle: string | null): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**Llamada** `await setCandidateScoreSubtitle(source, limits, subtitle)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3580) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/edit_candidate_subtitle_with_local_asset.mjs#L24)

## setDraftScoreSubtitleAndReissueEvidence

[EN](../../../../en/sdk/reference/typescript/archive.md#setdraftscoresubtitleandreissueevidence) · [JA](../../../../ja/sdk/reference/typescript/archive.md#setdraftscoresubtitleandreissueevidence) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#setdraftscoresubtitleandreissueevidence)

**Cuándo usarla**　Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes.

**Qué se obtiene**　Aplica las ediciones de metadatos compatibles y reemite las pruebas. Las opciones de edición determinan el tratamiento de los renders asociados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Configure un proyecto de subtitulo Score, o eliminarlo al suministrar null.

~~~typescript
setDraftScoreSubtitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, subtitle: string | null, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number, options: DraftScoreMetadataEditOptions = {}): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**Llamada** `await setDraftScoreSubtitleAndReissueEvidence(source, limits, subtitle, newIds, maxDocumentBytes, options)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3586) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3760)

## stageDraftTrackFreeze

[EN](../../../../en/sdk/reference/typescript/archive.md#stagedrafttrackfreeze) · [JA](../../../../ja/sdk/reference/typescript/archive.md#stagedrafttrackfreeze) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stagedrafttrackfreeze)

**Cuándo usarla**　Guardar un render verificado como audio de congelación.

**Qué se obtiene**　Conserva los recursos originales y recibe un OSTFP candidato con el audio, las referencias del Manifest y el registro de Production.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un PCM WAVE renderizado externamente como borrador explícito de congelación. El host controla el guardado condicional.

~~~typescript
stageDraftTrackFreeze(source: Uint8Array, limits: OstfpLimits, request: DraftTrackFreezeRequest, render: Uint8Array, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackFreezeStaging>
~~~

**Llamada** `await stageDraftTrackFreeze(source, limits, request, render, externalAssets)`

**Devuelve** `Promise<DraftTrackFreezeStaging>`

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L205) · [Contrato de la operación](../../API_REFERENCE.md#stage-an-externally-rendered-track-freeze) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-map-fallback.mjs#L94)

## stageDraftTrackRerender

[EN](../../../../en/sdk/reference/typescript/archive.md#stagedrafttrackrerender) · [JA](../../../../ja/sdk/reference/typescript/archive.md#stagedrafttrackrerender) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stagedrafttrackrerender)

**Cuándo usarla**　Cambiar una pista congelada a un render nuevo.

**Qué se obtiene**　Recibe un OSTFP candidato con la congelación reemplazada en la pista seleccionada y conserva el WAV anterior y las demás pistas.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Reemplaza una congelación guardada con un render nuevo del host y conserva el WAVE anterior para las referencias existentes.

~~~typescript
stageDraftTrackRerender(source: Uint8Array, limits: OstfpLimits, request: DraftTrackFreezeRequest, render: Uint8Array, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackFreezeStaging>
~~~

**Llamada** `await stageDraftTrackRerender(source, limits, request, render, externalAssets)`

**Devuelve** `Promise<DraftTrackFreezeStaging>`

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L213) · [Contrato de la operación](../../API_REFERENCE.md#replace-an-existing-freeze-render) · [Ejemplo de uso](../../../../../../examples/sdk/track-freeze/check-host.mjs#L152)

## stageDraftTrackUnfreeze

[EN](../../../../en/sdk/reference/typescript/archive.md#stagedrafttrackunfreeze) · [JA](../../../../ja/sdk/reference/typescript/archive.md#stagedrafttrackunfreeze) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stagedrafttrackunfreeze)

**Cuándo usarla**　Descongelar una pista y conservar los ajustes actuales de mezcla.

**Qué se obtiene**　Recibe un OSTFP candidato con un registro de congelación retirado y conserva los renders y las demás congelaciones.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara la retirada de un registro de congelación y conserva el render y todos los ajustes de mezcla existentes.

~~~typescript
stageDraftTrackUnfreeze(source: Uint8Array, limits: OstfpLimits, channelId: string, expectedProjectSha256: string, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackUnfreezeStaging>
~~~

**Llamada** `await stageDraftTrackUnfreeze(source, limits, channelId, expectedProjectSha256, externalAssets)`

**Devuelve** `Promise<DraftTrackUnfreezeStaging>`

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L311) · [Contrato de la operación](../../API_REFERENCE.md#stage-an-unfreeze-without-deleting-the-render) · [Ejemplo de uso](../../../../../../examples/sdk/check-mpe-frozen-handoff.mjs#L138)

## stageDraftTrackUnfreezeAll

[EN](../../../../en/sdk/reference/typescript/archive.md#stagedrafttrackunfreezeall) · [JA](../../../../ja/sdk/reference/typescript/archive.md#stagedrafttrackunfreezeall) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stagedrafttrackunfreezeall)

**Cuándo usarla**　Descongelar todas las pistas del proyecto de una vez.

**Qué se obtiene**　Verifica todas las entradas originales y recibe un candidato de descongelación y una lista de pistas que conserva renders y ajustes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Valida todas las pistas congeladas guardadas y limpia sus registros en un candidato que conserva todos los renders.

~~~typescript
stageDraftTrackUnfreezeAll(source: Uint8Array, limits: OstfpLimits, expectedProjectSha256: string, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<DraftTrackUnfreezeAllStaging>
~~~

**Llamada** `await stageDraftTrackUnfreezeAll(source, limits, expectedProjectSha256, externalAssets)`

**Devuelve** `Promise<DraftTrackUnfreezeAllStaging>`

[Declaración](../../../../../../sdk/typescript/src/track-freeze.ts#L323) · [Contrato de la operación](../../API_REFERENCE.md#unfreeze-all-tracks-in-one-candidate) · [Ejemplo de uso](../../../../../../examples/sdk/track-freeze/check-host.mjs#L158)

## stageOstfpAudioVisitCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#stageostfpaudiovisitcompselection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#stageostfpaudiovisitcompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stageostfpaudiovisitcompselection)

**Cuándo usarla**　Usar otra toma o silencio en una repetición del tramo.

**Qué se obtiene**　Prepara un candidato que guarda el Comp de una Visit y conserva la selección predeterminada y las demás selecciones.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara una selección para una Visit finita en un OSTFP con enrutamiento y documentos adjuntos de Production admitidos.

~~~typescript
stageOstfpAudioVisitCompSelection(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, groupId: string, planId: string, visitId: string, compId: string | null, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**Llamada** `await stageOstfpAudioVisitCompSelection(source, expected, limits, groupId, planId, visitId, compId, maxChecks, review)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/production-audio.ts#L149) · [Contrato de la operación](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L51)

## stageOstfpNativeAudioRegionCrop

[EN](../../../../en/sdk/reference/typescript/archive.md#stageostfpnativeaudioregioncrop) · [JA](../../../../ja/sdk/reference/typescript/archive.md#stageostfpnativeaudioregioncrop) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stageostfpnativeaudioregioncrop)

**Cuándo usarla**　Cambia el cuadro inicial y la longitud reproducida de un WAV enlazado.

**Qué se obtiene**　Comprueba el identificador de origen y el rango de cuadros para preparar un candidato OSTFP. El anfitrión controla la confirmación y deshacer.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara el recorte en cuadros de origen de una región de audio nativa enlazada en un OSTFP revisado.

~~~typescript
stageOstfpNativeAudioRegionCrop(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, regionId: string, sourceStartFrame: number, sourceFrameCount: number, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**Llamada** `await stageOstfpNativeAudioRegionCrop(source, expected, limits, regionId, sourceStartFrame, sourceFrameCount, maxChecks, review)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/production-audio.ts#L126) · [Contrato de la operación](../../API_REFERENCE.md#stage-a-native-audio-region-crop) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L25)

## stageOstfpNativeAudioRegionMove

[EN](../../../../en/sdk/reference/typescript/archive.md#stageostfpnativeaudioregionmove) · [JA](../../../../ja/sdk/reference/typescript/archive.md#stageostfpnativeaudioregionmove) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#stageostfpnativeaudioregionmove)

**Cuándo usarla**　Mueve una región de audio enlazada a otra posición de la canción.

**Qué se obtiene**　Prepara un candidato OSTFP que empieza en el Tick de origen indicado. Se conservan la duración de la región y el recorte WAV.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un movimiento en la línea temporal de una región de audio nativa enlazada en un OSTFP revisado.

~~~typescript
stageOstfpNativeAudioRegionMove(source: Uint8Array, expected: ArtifactIdentity, limits: OstfpLimits, regionId: string, startTick: number, maxChecks: number, review?: ProductionWaveEvidenceReview): Promise<ByteSequence>
~~~

**Llamada** `await stageOstfpNativeAudioRegionMove(source, expected, limits, regionId, startTick, maxChecks, review)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/production-audio.ts#L138) · [Contrato de la operación](../../API_REFERENCE.md#stage-a-native-audio-region-move) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L35)

## transferReviewedProductionHostExtension

[EN](../../../../en/sdk/reference/typescript/archive.md#transferreviewedproductionhostextension) · [JA](../../../../ja/sdk/reference/typescript/archive.md#transferreviewedproductionhostextension) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#transferreviewedproductionhostextension)

**Cuándo usarla**　Aplica al proyecto la configuración revisada de una extensión del anfitrión.

**Qué se obtiene**　Obtén un paquete con los datos de la extensión actualizados. El anfitrión los interpreta y determina su compatibilidad.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Aplique una carga de pago revisada por el anfitrión desde una fuente de OSTFP 1.4 fija a un candidato.

~~~typescript
transferReviewedProductionHostExtension(source: Uint8Array, expectedSource: Readonly<ArtifactIdentity>, target: Uint8Array, expectedTarget: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, reviewedPayload: Uint8Array): Promise<ByteSequence>
~~~

**Llamada** `await transferReviewedProductionHostExtension(source, expectedSource, target, expectedTarget, limits, namespace, version, reviewedPayload)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6858) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1660)

## UnboundOstfpResource

[EN](../../../../en/sdk/reference/typescript/archive.md#unboundostfpresource) · [JA](../../../../ja/sdk/reference/typescript/archive.md#unboundostfpresource) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#unboundostfpresource)

**Cuándo usarla**　Localiza el recurso del paquete al que apunta un ID en un documento.

**Qué se obtiene**　Sigue los vínculos por documento, tipo e ID para detectar recursos sin resolver.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
UnboundOstfpResource
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `documentPath: string` | — |
| `resourceKind: string` | — |
| `resourceId: string` | — |

[Declaración](../../../../../../sdk/typescript/src/package.ts#L84)

## validateCandidateAudioModel

[EN](../../../../en/sdk/reference/typescript/archive.md#validatecandidateaudiomodel) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validatecandidateaudiomodel) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validatecandidateaudiomodel)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Reporta los hallazgos del modelo de audio en un paquete OSTFP candidato.

~~~typescript
validateCandidateAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**Llamada** `await validateCandidateAudioModel(source, limits)`

**Devuelve** `Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3490) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3230)

## validateCandidateAudioTakeGroups

[EN](../../../../en/sdk/reference/typescript/archive.md#validatecandidateaudiotakegroups) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validatecandidateaudiotakegroups) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validatecandidateaudiotakegroups)

**Cuándo usarla**　Detecta referencias rotas a grupos de tomas o montajes antes de reproducir.

**Qué se obtiene**　Localiza problemas de pertenencia y selección en un documento Production compatible.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

El informe salvó los diagnósticos de selección de Production Audio Take Group para un paquete OSTFP candidato.

~~~typescript
validateCandidateAudioTakeGroups(source: Uint8Array, limits: OstfpLimits, maxChecks = 100000): Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>
~~~

**Llamada** `await validateCandidateAudioTakeGroups(source, limits, maxChecks)`

**Devuelve** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L4931) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1085)

## validateDraftAudioModel

[EN](../../../../en/sdk/reference/typescript/archive.md#validatedraftaudiomodel) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validatedraftaudiomodel) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validatedraftaudiomodel)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Reporta los hallazgos del modelo de audio del lector de paquetes nativos.

~~~typescript
validateDraftAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**Llamada** `await validateDraftAudioModel(source, limits)`

**Devuelve** `Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3485) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3003)

## validateEditionOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#validateeditionostfp) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateeditionostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateeditionostfp)

**Cuándo usarla**　Abrir un proyecto 6.0 y localizar problemas en tomas o documentos complementarios.

**Qué se obtiene**　Usar el informe para localizar el miembro del paquete y el JSON Pointer.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Comprueba los miembros vinculados, los grupos de tomas, el contexto de generación y el grafo de reproducibilidad de un OSTFP 6.0.

~~~typescript
validateEditionOstfp(source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>): Promise<EditionOstfpValidationReport>
~~~

**Llamada** `await validateEditionOstfp(source, limits, externalAssets)`

**Devuelve** `Promise<EditionOstfpValidationReport>`

[Declaración](../../../../../../sdk/typescript/src/edition-ostfp-validation.ts#L27) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory) · [Ejemplo de uso](../../../../../../examples/sdk/check-ostfp-handoff.mjs#L523)

## validateOstfp

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfp) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfp) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfp)

**Cuándo usarla**　Explica en qué paso falló la apertura de un proyecto.

**Qué se obtiene**　Consulta los diagnósticos para saber hasta dónde llegó la inspección del ZIP, Manifest y referencias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Ejecutar los controles de paquete de base limitados, manteniendo los bytes capturados cuando una etapa fallan.

~~~typescript
validateOstfp(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>
~~~

**Llamada** `await validateOstfp(source, limits)`

**Devuelve** `Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3292) · [Contrato de la operación](../../API_REFERENCE.md#ostfpの段階別validator) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1247)

## validateOstfpAudioModel

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpaudiomodel) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpaudiomodel) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpaudiomodel)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Inspecciona la semántica del modelo de audio apoyado de un proyecto de base OSTFP.

~~~typescript
validateOstfpAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**Llamada** `await validateOstfpAudioModel(source, limits)`

**Devuelve** `Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3495) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3785)

## validateOstfpAudioTakeGroups

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpaudiotakegroups) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpaudiotakegroups) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpaudiotakegroups)

**Cuándo usarla**　Detecta referencias rotas a grupos de tomas o montajes antes de reproducir.

**Qué se obtiene**　Localiza problemas de pertenencia y selección en un documento Production compatible.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

El informe salvó los diagnósticos de selección de Production Audio Take Group para un paquete OSTFP.

~~~typescript
validateOstfpAudioTakeGroups(source: Uint8Array, limits: OstfpLimits, maxChecks = 100000): Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>
~~~

**Llamada** `await validateOstfpAudioTakeGroups(source, limits, maxChecks)`

**Devuelve** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L4926) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L993)

## validateOstfpCoreResourceStructure

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpcoreresourcestructure) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpcoreresourcestructure) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpcoreresourcestructure)

**Cuándo usarla**　Encuentra declaraciones de recursos inválidas en una partitura incluida.

**Qué se obtiene**　Usa el miembro y la ubicación del diagnóstico para encontrar la declaración que debes corregir.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Reporta los hallazgos de la estructura de los recursos en el verdadero camino de miembro del Manifest Score.

~~~typescript
validateOstfpCoreResourceStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>
~~~

**Llamada** `await validateOstfpCoreResourceStructure(source, limits)`

**Devuelve** `Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3257) · [Contrato de la operación](../../API_REFERENCE.md#ostfpのscore資源行の構造診断) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1207)

## validateOstfpManifestAssetStructure

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpmanifestassetstructure) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpmanifestassetstructure) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpmanifestassetstructure)

**Cuándo usarla**　Detecta errores en listas de recursos y vínculos antes de cargarlos.

**Qué se obtiene**　Localiza errores estructurales en las entradas de recursos y vínculos del Manifest.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Manifiesto de los activos y la estructura vinculante sin resolver las declaraciones.

~~~typescript
validateOstfpManifestAssetStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>
~~~

**Llamada** `await validateOstfpManifestAssetStructure(source, limits)`

**Devuelve** `Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3227) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1211)

## validateOstfpManifestStructure

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpmanifeststructure) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpmanifeststructure) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpmanifeststructure)

**Cuándo usarla**　Valida el documento Manifest por separado.

**Qué se obtiene**　Localiza problemas estructurales del Manifest por separado de la validación del paquete.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Report limitado Manifest 1.4.0 estructura antes de miembro o resolución de recursos.

~~~typescript
validateOstfpManifestStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>
~~~

**Llamada** `await validateOstfpManifestStructure(source, limits)`

**Devuelve** `Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3234) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-manifest-140の構造診断) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1212)

## validateOstfpResourceStructure

[EN](../../../../en/sdk/reference/typescript/archive.md#validateostfpresourcestructure) · [JA](../../../../ja/sdk/reference/typescript/archive.md#validateostfpresourcestructure) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#validateostfpresourcestructure)

**Cuándo usarla**　Examina las entradas de recursos de partituras y documentos DSP en conjunto.

**Qué se obtiene**　Obtén los problemas estructurales agrupados por documento compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Reporta el puntuación de base y los resultados de la estructura de los recursos de compañeros apoyados.

~~~typescript
validateOstfpResourceStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>
~~~

**Llamada** `await validateOstfpResourceStructure(source, limits)`

**Devuelve** `Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OpenedOstfp<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L3265) · [Contrato de la operación](../../API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1424)

## writeCandidateAudioCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#writecandidateaudiocompselection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#writecandidateaudiocompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writecandidateaudiocompselection)

**Cuándo usarla**　Cambia el montaje de audio que estará seleccionado al reabrir el proyecto.

**Qué se obtiene**　Obtén el paquete con la selección actualizada. El motor de reproducción se encarga de ensamblar el audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Cambiar la selección salvada entre los Comps de audio existentes en un candidato OSTFP.

~~~typescript
writeCandidateAudioCompSelection(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, groupId: string, compId: string | null, retirement?: { readonly renderIds: readonly string[]; readonly historyId: string }): Promise<ByteSequence>
~~~

**Llamada** `await writeCandidateAudioCompSelection(source, expected, limits, groupId, compId, retirement)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6384) · [Contrato de la operación](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1116)

## writeOstfpAudioCompSelection

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpaudiocompselection) · [JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpaudiocompselection) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpaudiocompselection)

**Cuándo usarla**　Cambia el montaje de audio que estará seleccionado al reabrir el proyecto.

**Qué se obtiene**　Obtén el paquete con la selección actualizada. El motor de reproducción se encarga de ensamblar el audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Cambiar la selección salvada mientras se mantiene OSTFP 1.4.0 y Core 5.4.0.

~~~typescript
writeOstfpAudioCompSelection(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, groupId: string, compId: string | null): Promise<ByteSequence>
~~~

**Llamada** `await writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6395) · [Contrato de la operación](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1000)

## writeOstfpCompOutputVelocities

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpcompoutputvelocities) · [JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpcompoutputvelocities) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpcompoutputvelocities)

**Cuándo usarla**　Ajusta las velocidades de las notas de salida de un montaje aceptado.

**Qué se obtiene**　Obtén una partitura o paquete con las velocidades de salida correspondientes actualizadas.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

Prepare un editar de velocidad de OSTFP restringido a las notas de salida del llamado Comp.

~~~typescript
writeOstfpCompOutputVelocities(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, maxChecks: number, groupId: string, compId: string, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**Llamada** `await writeOstfpCompOutputVelocities(source, expected, limits, maxChecks, groupId, compId, selectedNoteIds, changes, options)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6128) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L491)

## writeOstfpNoteSplits

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpnotesplits) · [JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpnotesplits) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpnotesplits)

**Cuándo usarla**　Guarda divisiones de notas en un proyecto OSTFP que contiene recursos.

**Qué se obtiene**　Comprueba la identidad y la estructura compatible del ZIP y obtén un ZIP con las notas divididas y sus vínculos actualizados.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

![El piano roll divide el sonido de pitch 60 en dos sonidos de la misma altura.](../../../../../images/api/es/note-split.svg)

En este Core independiente, la nota sostenida de los ticks 800 a 1040 se divide en dos de la misma altura, de 800 a 900 y de 920 a 1040. Entre las dos quedan 20 ticks de silencio.

Prepara un reparto de notas en un paquete OSTFP 1.4 con rotación opcional-sólo Producción.

~~~typescript
writeOstfpNoteSplits(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, trackId: string, clipId: string, selectedIds: readonly string[], proposal: Uint8Array, newNoteIds: readonly string[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**Llamada** `await writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6200) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L372)

## writeOstfpNoteVelocities

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpnotevelocities) · [JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpnotevelocities) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpnotevelocities)

**Cuándo usarla**　Guarda cambios de velocidad MIDI en un proyecto OSTFP.

**Qué se obtiene**　Obtén un ZIP con las velocidades elegidas y los vínculos afectados actualizados para una disposición de paquete compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

![Comparar las velocidades de 3 sonidos. Sólo los dos sonidos que elegimos cambian.](../../../../../images/api/es/velocity.svg)

En este Core independiente, la velocidad de la primera nota pasa de 60 a 70. La segunda no tenía velocidad guardada y recibe 50. La nota fuera de la selección conserva 55.

Escribe los cambios de velocidad de nota de puntuación directa con la rotación opcional-sólo Producción.

~~~typescript
writeOstfpNoteVelocities(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, target: Pick<DraftToolTake, "trackId" | "clipId">, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[], options: { readonly candidate?: boolean; readonly externalAssets?: ReadonlyMap<string, Uint8Array>; readonly reviewedScore?: Readonly<ArtifactIdentity>; } = {}): Promise<ByteSequence>
~~~

**Llamada** `await writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6076) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L46)

## writeOstfpScaleAdditions

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpscaleadditions) · [JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpscaleadditions) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpscaleadditions)

**Cuándo usarla**　Guarda la escala acordada para que otra aplicación la lea sin la herramienta.

**Qué se obtiene**　Obtén la partitura o paquete compatible con la escala añadida en el intervalo seleccionado.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

Añadir Escalas a un puntuación OSTFP 1.4 con rotación opcional-sólo Producción.

~~~typescript
writeOstfpScaleAdditions(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, startTick: number, endTick: number, proposal: Uint8Array, options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**Llamada** `await writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6146) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.mjs#L376)

## writeOstfpVelocityBatch

[EN](../../../../en/sdk/reference/typescript/archive.md#writeostfpvelocitybatch) · [JA](../../../../ja/sdk/reference/typescript/archive.md#writeostfpvelocitybatch) · [ZH](../../../../zh/sdk/reference/typescript/archive.md#writeostfpvelocitybatch)

**Cuándo usarla**　Aplica cambios de velocidad MIDI en varios clips a la vez.

**Qué se obtiene**　Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

Prepara una base o salida de candidato OSTFP para múltiples editoriales directas de clip.

~~~typescript
writeOstfpVelocityBatch(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, edits: readonly DraftClipVelocityEdit[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**Llamada** `await writeOstfpVelocityBatch(source, expected, limits, edits, options)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/package.ts#L6113) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L575)
