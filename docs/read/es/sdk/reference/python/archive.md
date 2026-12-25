<a id="python--open-packages-and-resolve-resources"></a>
# Python · Abrir proyectos y resolver recursos

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/archive.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/python/archive.md)



Abrir proyectos y resolver recursos

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [add_candidate_production_host_extension](#add_candidate_production_host_extension) | Guarda una nueva extensión del anfitrión en una sesión de producción existente. | Obtén el paquete con la extensión añadida al documento Production compatible. |
| [add_ostfp_score_subtitle](#add_ostfp_score_subtitle) | Añade un subtítulo a una partitura que aún no lo tiene. | Obtén los bytes de la partitura o del proyecto con el subtítulo añadido. |
| [append_candidate_history_snapshot_and_reissue_evidence](#append_candidate_history_snapshot_and_reissue_evidence) | Guarda un punto de control para recuperar el proyecto actual. | Guarda el ZIP de entrada como historial con nombre. Las operaciones que reemiten pruebas actualizan también los materiales correspondientes. |
| [assess_ostfp_native_restore](#assess_ostfp_native_restore) | Comprobar los requisitos antes de restaurar el estado de un complemento en otro host | Comprueba el OSTFP original, el dispositivo, el motor y el estado guardado, y comunica el motivo de rechazo o la próxima comprobación. |
| [attach_draft_package_evidence](#attach_draft_package_evidence) | Adjunta pruebas al proyecto e identifica el material al que se refieren. | Vincula la evidencia a su fuente e indica su función al añadirla al paquete. |
| [AudioModelPlaybackError](#audiomodelplaybackerror) | Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas. | Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio. |
| [bind_ostfp_production_wave](#bind_ostfp_production_wave) | Volver a usar en el paquete el WAV original sin vincular | Obtener un OSTFP con el vínculo de Manifest tras cotejar el ZIP y el WAV originales y conservar las referencias de Production. |
| [CandidateAudioCompRenderReference](#candidateaudiocomprenderreference) | Identifica qué renders dependen de la toma vocal seleccionada. | Obtén el ID del montaje guardado y las referencias de render que requieren revisión. |
| [CandidateAudioCompSelectionInspection](#candidateaudiocompselectioninspection) | Identifica qué renders dependen de la toma vocal seleccionada. | Obtén el ID del montaje guardado y las referencias de render que requieren revisión. |
| [clear_ostfp_audio_visit_comp_selection](#clear_ostfp_audio_visit_comp_selection) | Volver al Comp predeterminado del Take Group en una Visit | Prepara un candidato que quita la selección de una Visit y conserva las otras selecciones. |
| [CoreSourceFramePosition](#coresourceframeposition) | Comprobar la posición entera de un evento próximo a medio fotograma | Conserva el Source Tick y la fracción reducida, con los empates redondeados al entero par. |
| [CoreSourceTickPosition](#coresourcetickposition) | Encontrar el tick exacto de un evento de audio | Devuelve el marco de audio y el tick de origen exacto con numerador y denominador como cadenas. |
| [DraftAudioModelDeferredRender](#draftaudiomodeldeferredrender) | Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas. | Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio. |
| [DraftAudioModelDiagnostic](#draftaudiomodeldiagnostic) | Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas. | Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio. |
| [DraftAudioModelValidation](#draftaudiomodelvalidation) | Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas. | Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio. |
| [DraftBoundTrackFreeze](#draftboundtrackfreeze) | Comprobar si una congelación guardada coincide con su intervalo de reproducción | Compara las referencias del Manifest y los cuadros del PCM incrustado con los derivados del tempo, y devuelve las discrepancias. |
| [DraftOstfpTrackFreezeInspection](#draftostfptrackfreezeinspection) | Comprobar si una congelación guardada coincide con su intervalo de reproducción | Compara las referencias del Manifest y los cuadros del PCM incrustado con los derivados del tempo, y devuelve las discrepancias. |
| [DraftTrackFreezeInspection](#drafttrackfreezeinspection) | Mostrar la congelación guardada en un DAW y comprobar referencias rotas | Obtén la pista congelada, el ID del recurso, el tick final y problemas de frescura del Score o de las declaraciones. |
| [DraftTrackFreezeRecordInspection](#drafttrackfreezerecordinspection) | Mostrar la congelación guardada en un DAW y comprobar referencias rotas | Obtén la pista congelada, el ID del recurso, el tick final y problemas de frescura del Score o de las declaraciones. |
| [DraftTrackFreezeStaging](#drafttrackfreezestaging) | Guardar un render verificado como audio de congelación | Conserva los recursos originales y recibe un OSTFP candidato con el audio, las referencias del Manifest y el registro de Production. |
| [DraftTrackUnfreezeAllStaging](#drafttrackunfreezeallstaging) | Descongelar todas las pistas del proyecto de una vez | Verifica todas las entradas originales y recibe un candidato de descongelación y una lista de pistas que conserva renders y ajustes. |
| [DraftTrackUnfreezeStaging](#drafttrackunfreezestaging) | Descongelar una pista y conservar los ajustes actuales de mezcla | Recibe un OSTFP candidato con un registro de congelación retirado y conserva los renders y las demás congelaciones. |
| [EditionOstfpValidationReport](#editionostfpvalidationreport) | Abrir un proyecto 6.0 y localizar problemas en tomas o documentos complementarios | Usar el informe para localizar el miembro del paquete y el JSON Pointer. |
| [extract_ostfp_interchange_original](#extract_ostfp_interchange_original) | Recupera el archivo externo original conservado al importar. | Obtén los bytes y la identidad de la fuente elegida en su formato original. |
| [insert_ostfp_device_automation_point](#insert_ostfp_device_automation_point) | Añade un punto de automatización escalonada de un dispositivo en un Source Tick libre. | Devuelve un OSTFP tras comprobar el ZIP original y añadir un valor normalizado en la posición indicada, conservando los puntos existentes. |
| [inspect_candidate_audio_comp_selection](#inspect_candidate_audio_comp_selection) | Identifica qué renders dependen de la toma vocal seleccionada. | Obtén el ID del montaje guardado y las referencias de render que requieren revisión. |
| [inspect_draft_ostfp_track_freezes](#inspect_draft_ostfp_track_freezes) | Comprobar si una congelación guardada coincide con su intervalo de reproducción | Compara las referencias del Manifest y los cuadros del PCM incrustado con los derivados del tempo, y devuelve las discrepancias. |
| [inspect_draft_track_freezes](#inspect_draft_track_freezes) | Mostrar la congelación guardada en un DAW y comprobar referencias rotas | Obtén la pista congelada, el ID del recurso, el tick final y problemas de frescura del Score o de las declaraciones. |
| [inspect_edition_ostfp](#inspect_edition_ostfp) | Abre un proyecto del formato publicado 6.0 con sus documentos asociados. | Accede al proyecto tras comprobar el Manifest 2.0.0 y sus vínculos con los documentos compatibles. |
| [inspect_native_ostfp_candidate](#inspect_native_ostfp_candidate) | Abre un proyecto de una versión candidata o de borrador concreta. | Examina el contenido compatible y accede al paquete original y sus documentos. |
| [inspect_native_ostfp_draft](#inspect_native_ostfp_draft) | Abre un proyecto de una versión candidata o de borrador concreta. | Examina el contenido compatible y accede al paquete original y sus documentos. |
| [inspect_ostfp](#inspect_ostfp) | Explora la partitura y los recursos de un proyecto. | Abre el proyecto con la operación de su versión para examinar partitura, miembros y referencias conservando los bytes originales. |
| [inspect_ostfp_audio_comp_selection](#inspect_ostfp_audio_comp_selection) | Identifica qué renders dependen de la toma vocal seleccionada. | Obtén el ID del montaje guardado y las referencias de render que requieren revisión. |
| [inspect_ostfp_host_inventory](#inspect_ostfp_host_inventory) | Enumera los documentos y recursos que debe manejar el anfitrión antes de cargar el proyecto. | Enumera el contenido del paquete. El anfitrión obtiene los recursos externos. |
| [inspect_ostfp_migration_source](#inspect_ostfp_migration_source) | Evalúa un proyecto antiguo antes de migrarlo. | Examina el original, las versiones de partitura y paquete, los documentos, los recursos y los impedimentos. |
| [inspect_ostfp_prefix](#inspect_ostfp_prefix) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [inspect_ostfp_production_host_extension](#inspect_ostfp_production_host_extension) | Entrega los datos de una extensión del anfitrión a un adaptador compatible. | Identifica los datos de la extensión y su documento. El adaptador interpreta el formato interno. |
| [inspect_ostfp_tools_edit_scope](#inspect_ostfp_tools_edit_scope) | Comprobar los documentos adjuntos antes de solicitar cambios de velocidad, escala o división de notas | Obtén la identidad del OSTFP y la ruta, función y motivo de cada documento que requiere revisión. |
| [inspect_ostfp_velocity_edit_scope](#inspect_ostfp_velocity_edit_scope) | Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete. | Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo. |
| [inspect_supplied_ostfp_external_asset](#inspect_supplied_ostfp_external_asset) | Verifica si un recurso de audio obtenido por separado es el que pide el proyecto. | Compara los bytes ya obtenidos por el anfitrión con la declaración. La aplicación controla la descarga. |
| [materialize_ostfp_harmony_candidate](#materialize_ostfp_harmony_candidate) | Quiero aplicar un candidato de acordes a una copia de un OSTFP existente | Comprueba las identidades del OSTFP y del Core y devuelve los bytes con las referencias de producción y los hashes del manifiesto actualizados. |
| [materialize_ostfp_melody_candidate](#materialize_ostfp_melody_candidate) | Aplicar un candidato de melodía a un clip de un proyecto existente | Verifica las identidades del OSTFP y del Core originales, y recibe un OSTFP nuevo que conserva las rutas compatibles y los adjuntos. |
| [materialize_ostfp_phrase_candidate](#materialize_ostfp_phrase_candidate) | Aplicar una frase de tres partes a un proyecto existente en una sola edición | Comprueba el OSTFP y el Core originales, adopta las tres propuestas y devuelve otro OSTFP que conserva las rutas del mezclador compatibles y los adjuntos vinculados. |
| [open_project](#open_project) | Abrir una partitura o proyecto conservando sus bytes originales. | Detecta el formato y la versión en los bytes. Accede a la partitura suelta o usa el identificador del paquete para consultar la partitura y los recursos internos. |
| [OstfpAudioCropCheck](#ostfpaudiocropcheck) | Verifica el recorte, la ganancia y los fundidos de una toma del montaje. | Compara las regiones candidatas y de salida con sus ID, el resultado del cotejo y los intervalos de frames esperados. |
| [OstfpAudioSelectionDiagnostic](#ostfpaudioselectiondiagnostic) | Verifica el recorte, la ganancia y los fundidos de una toma del montaje. | Compara las regiones candidatas y de salida con sus ID, el resultado del cotejo y los intervalos de frames esperados. |
| [OstfpAudioTakeGroupValidation](#ostfpaudiotakegroupvalidation) | Detecta referencias rotas a grupos de tomas o montajes antes de reproducir. | Localiza problemas de pertenencia y selección en un documento Production compatible. |
| [OstfpAudioVisitGroup](#ostfpaudiovisitgroup) | Averigua qué toma y pasaje suenan durante repeticiones o saltos. | Asocia cada Visit con su intervalo en la partitura y sigue el montaje elegido y los tramos de los recursos usados. |
| [OstfpAudioVisitInspection](#ostfpaudiovisitinspection) | Averigua qué toma y pasaje suenan durante repeticiones o saltos. | Asocia cada Visit con su intervalo en la partitura y sigue el montaje elegido y los tramos de los recursos usados. |
| [OstfpAudioVisitSegment](#ostfpaudiovisitsegment) | Averigua qué toma y pasaje suenan durante repeticiones o saltos. | Asocia cada Visit con su intervalo en la partitura y sigue el montaje elegido y los tramos de los recursos usados. |
| [OstfpAudioVisitSlice](#ostfpaudiovisitslice) | Averigua qué toma y pasaje suenan durante repeticiones o saltos. | Asocia cada Visit con su intervalo en la partitura y sigue el montaje elegido y los tramos de los recursos usados. |
| [OstfpAutomationValue](#ostfpautomationvalue) | Muestra qué valor de parámetro se aplica en la posición del cursor. | Relaciona el carril y el destino de control con el origen del valor y el resultado evaluado. |
| [OstfpCoreResourceStructureDiagnostic](#ostfpcoreresourcestructurediagnostic) | Encuentra declaraciones de recursos inválidas en una partitura incluida. | Usa el miembro y la ubicación del diagnóstico para encontrar la declaración que debes corregir. |
| [OstfpCoreResourceStructureInspection](#ostfpcoreresourcestructureinspection) | Encuentra declaraciones de recursos inválidas en una partitura incluida. | Usa el miembro y la ubicación del diagnóstico para encontrar la declaración que debes corregir. |
| [OstfpDocumentBytes](#ostfpdocumentbytes) | Extrae una partitura o documento auxiliar tal como se guardó. | Obtén sus bytes tras cotejar la ruta y la huella declaradas. |
| [OstfpFitAudioRegionFrame](#ostfpfitaudioregionframe) | Relacionar la posición de reproducción de una región fit con el cursor de la forma de onda | Leer el fotograma exacto como fracción y consultar la política de tono guardada. |
| [OstfpFitPhase](#ostfpfitphase) | Localiza el punto de lectura al empezar a reproducir dentro de una región de audio. | Consulta las fases inicial y final y las fracciones de frame para decidir el redondeo y cómo tratar el final del recurso. |
| [OstfpFixedVisitEvents](#ostfpfixedvisitevents) | Programa notas y eventos MIDI que cruzan límites de Visits finitas. | Relaciona el inicio y fin de notas y los eventos discretos de la Visit con las pistas, clips y notas originales. |
| [OstfpFixedVisitGate](#ostfpfixedvisitgate) | Programa notas y eventos MIDI que cruzan límites de Visits finitas. | Relaciona el inicio y fin de notas y los eventos discretos de la Visit con las pistas, clips y notas originales. |
| [OstfpFixedVisitMidiEvent](#ostfpfixedvisitmidievent) | Programa notas y eventos MIDI que cruzan límites de Visits finitas. | Relaciona el inicio y fin de notas y los eventos discretos de la Visit con las pistas, clips y notas originales. |
| [OstfpFrameFraction](#ostfpframefraction) | Localiza el punto de lectura al empezar a reproducir dentro de una región de audio. | Consulta las fases inicial y final y las fracciones de frame para decidir el redondeo y cómo tratar el final del recurso. |
| [OstfpInspection](#ostfpinspection) | Explora la partitura y los recursos de un proyecto. | Abre el proyecto con la operación de su versión para examinar partitura, miembros y referencias conservando los bytes originales. |
| [OstfpInterchangeOriginal](#ostfpinterchangeoriginal) | Recupera el archivo externo original conservado al importar. | Obtén los bytes y la identidad de la fuente elegida en su formato original. |
| [OstfpLimits](#ostfplimits) | Limita el consumo de memoria al abrir un proyecto grande. | Fija límites adecuados para el tamaño del archivo, número de miembros y volumen descomprimido. |
| [OstfpLiveAudioInspection](#ostfpliveaudioinspection) | Elige una toma durante la ejecución según la selección manual o el orden de activación. | Indica las condiciones de selección en vivo y consulta el montaje, la región elegida y los motivos de cualquier alternativa. |
| [OstfpManifestAssetStructureInspection](#ostfpmanifestassetstructureinspection) | Detecta errores en listas de recursos y vínculos antes de cargarlos. | Localiza errores estructurales en las entradas de recursos y vínculos del Manifest. |
| [OstfpManifestStructureInspection](#ostfpmanifeststructureinspection) | Valida el documento Manifest por separado. | Localiza problemas estructurales del Manifest por separado de la validación del paquete. |
| [OstfpMidiEntryOrder](#ostfpmidientryorder) | Determina el estado MIDI al saltar a un punto de la canción. | Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada. |
| [OstfpMidiEntryProgram](#ostfpmidientryprogram) | Determina el estado MIDI al saltar a un punto de la canción. | Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada. |
| [OstfpMidiEntryState](#ostfpmidientrystate) | Determina el estado MIDI al saltar a un punto de la canción. | Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada. |
| [OstfpMidiEntryWarning](#ostfpmidientrywarning) | Determina el estado MIDI al saltar a un punto de la canción. | Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada. |
| [OstfpMigrationSource](#ostfpmigrationsource) | Evalúa un proyecto antiguo antes de migrarlo. | Examina el original, las versiones de partitura y paquete, los documentos, los recursos y los impedimentos. |
| [OstfpNativeAudioRegionPlacement](#ostfpnativeaudioregionplacement) | Colocar una región guardada con su audio original y tiempo exacto | Leer el audio referenciado, el intervalo de recorte, la frecuencia de muestreo y las posiciones exactas de inicio y fin. |
| [OstfpNativePhase](#ostfpnativephase) | Localiza el punto de lectura al empezar a reproducir dentro de una región de audio. | Consulta las fases inicial y final y las fracciones de frame para decidir el redondeo y cómo tratar el final del recurso. |
| [OstfpNativeSidechainBindingStatus](#ostfpnativesidechainbindingstatus) | Comprobar si una cadena lateral guardada coincide con un puerto observado por el anfitrión | Compara la identidad del dispositivo y del plug-in, el ID del puerto y el número de canales para distinguir la causa de una discrepancia. |
| [OstfpNativeSidechainPort](#ostfpnativesidechainport) | Comprobar si una cadena lateral guardada coincide con un puerto observado por el anfitrión | Compara la identidad del dispositivo y del plug-in, el ID del puerto y el número de canales para distinguir la causa de una discrepancia. |
| [OstfpNativeStateInspection](#ostfpnativestateinspection) | Busca el recurso necesario para restaurar el estado guardado de un complemento. | Relaciona el recurso de estado con el dispositivo y comprueba su disponibilidad antes de entregarlo al anfitrión. |
| [OstfpPlanSourceTick](#ostfpplansourcetick) | Encontrar el origen de un fotograma de salida en una repetición o salto | Identificar la Visit y el segmento y obtener el Source Tick original sin redondeo. |
| [OstfpPlaybackAtInspection](#ostfpplaybackatinspection) | Muestra las regiones candidatas y el estado de silencio en un tick concreto. | Sigue la selección y las rutas para determinar qué regiones y canales pueden sonar. |
| [OstfpPlaybackAtRegion](#ostfpplaybackatregion) | Muestra las regiones candidatas y el estado de silencio en un tick concreto. | Sigue la selección y las rutas para determinar qué regiones y canales pueden sonar. |
| [OstfpPlaybackDeviceState](#ostfpplaybackdevicestate) | Muestra el orden y el estado guardados de los efectos de la mesa de mezclas. | Consulta los dispositivos activos o en bypass y el complemento y estado declarados para cada ranura. |
| [OstfpPlaybackInspection](#ostfpplaybackinspection) | Enumera el recurso de audio seleccionado para cada región de la canción. | Usa las selecciones guardadas y los problemas detectados para identificar regiones reproducibles. |
| [OstfpPlaybackNativeState](#ostfpplaybacknativestate) | Busca el recurso necesario para restaurar el estado guardado de un complemento. | Relaciona el recurso de estado con el dispositivo y comprueba su disponibilidad antes de entregarlo al anfitrión. |
| [OstfpPlaybackRegionInspection](#ostfpplaybackregioninspection) | Enumera el recurso de audio seleccionado para cada región de la canción. | Usa las selecciones guardadas y los problemas detectados para identificar regiones reproducibles. |
| [OstfpPlaybackRouteAt](#ostfpplaybackrouteat) | Sigue la ruta de audio de un canal hasta la salida principal. | Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados. |
| [OstfpPlaybackRoutingAt](#ostfpplaybackroutingat) | Sigue la ruta de audio de un canal hasta la salida principal. | Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados. |
| [OstfpPortableDeviceInspection](#ostfpportabledeviceinspection) | Examina el grafo y las conexiones necesarios para ejecutar un dispositivo con Portable DSP. | Identifica nodos de salida, recursos referenciados y cadenas laterales necesarias para preparar la ejecución. |
| [OstfpPortableRoutingInspection](#ostfpportableroutinginspection) | Examina el grafo y las conexiones necesarios para ejecutar un dispositivo con Portable DSP. | Identifica nodos de salida, recursos referenciados y cadenas laterales necesarias para preparar la ejecución. |
| [OstfpPrefixInspection](#ostfpprefixinspection) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [OstfpProductionDeviceSlot](#ostfpproductiondeviceslot) | Muestra el orden y el estado guardados de los efectos de la mesa de mezclas. | Consulta los dispositivos activos o en bypass y el complemento y estado declarados para cada ranura. |
| [OstfpProductionHostExtension](#ostfpproductionhostextension) | Entrega los datos de una extensión del anfitrión a un adaptador compatible. | Identifica los datos de la extensión y su documento. El adaptador interpreta el formato interno. |
| [OstfpProductionRoute](#ostfpproductionroute) | Sigue la ruta de audio de un canal hasta la salida principal. | Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados. |
| [OstfpProductionRoutingInspection](#ostfpproductionroutinginspection) | Sigue la ruta de audio de un canal hasta la salida principal. | Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados. |
| [OstfpProductionRoutingIssue](#ostfpproductionroutingissue) | Sigue la ruta de audio de un canal hasta la salida principal. | Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados. |
| [OstfpProductionSidechain](#ostfpproductionsidechain) | Leer el origen, la ganancia y el panorama de la cadena lateral | El ID de conexión permite leer el canal y panorama de origen, el dispositivo y puerto de destino, la ganancia, la toma y los controles de silencio. |
| [OstfpRenderAlternativeInspection](#ostfprenderalternativeinspection) | Busca audio de respaldo cuando un complemento no esté disponible. | Identifica el dispositivo o región asociados al recurso y consulta su disponibilidad. |
| [OstfpResourceMetadataIssue](#ostfpresourcemetadataissue) | Averigua por qué no se puede usar un recurso referenciado por un grafo o documento auxiliar. | Sigue el origen, el destino, el estado de resolución y los problemas de metadatos. |
| [OstfpResourceStructureInspection](#ostfpresourcestructureinspection) | Examina las entradas de recursos de partituras y documentos DSP en conjunto. | Obtén los problemas estructurales agrupados por documento compatible. |
| [OstfpResourceUseInspection](#ostfpresourceuseinspection) | Averigua por qué no se puede usar un recurso referenciado por un grafo o documento auxiliar. | Sigue el origen, el destino, el estado de resolución y los problemas de metadatos. |
| [OstfpScoreSubtitleEditPreview](#ostfpscoresubtitleeditpreview) | Revisa la sustitución de un subtítulo existente. | Compara el original con la vista previa del nuevo subtítulo. |
| [OstfpScoreSubtitlePresenceEditPreview](#ostfpscoresubtitlepresenceeditpreview) | Revisa cómo quedaría la partitura al añadir o quitar el subtítulo. | Compara el campo antes y después del cambio propuesto. |
| [OstfpScoreTitleEditPreview](#ostfpscoretitleeditpreview) | Revisa un cambio de título antes de confirmarlo. | Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados. |
| [OstfpScoreTitleImpact](#ostfpscoretitleimpact) | Revisa un cambio de título antes de confirmarlo. | Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados. |
| [OstfpSidechainInspection](#ostfpsidechaininspection) | Comprueba qué rutas de señal siguen activas con solo o cadena lateral. | Examina los canales fuente seleccionados, las conexiones de cadena lateral y su estado de activación. |
| [OstfpSoloInspection](#ostfpsoloinspection) | Comprueba qué rutas de señal siguen activas con solo o cadena lateral. | Examina los canales fuente seleccionados, las conexiones de cadena lateral y su estado de activación. |
| [OstfpStoredRenderersInspection](#ostfpstoredrenderersinspection) | Busca audio de respaldo cuando un complemento no esté disponible. | Identifica el dispositivo o región asociados al recurso y consulta su disponibilidad. |
| [OstfpValidationReport](#ostfpvalidationreport) | Explica en qué paso falló la apertura de un proyecto. | Consulta los diagnósticos para saber hasta dónde llegó la inspección del ZIP, Manifest y referencias. |
| [OstfpVelocityEditReview](#ostfpvelocityeditreview) | Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete. | Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo. |
| [OstfpVelocityEditReviewError](#ostfpvelocityeditreviewerror) | Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete. | Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo. |
| [OstfpVelocityEditScope](#ostfpvelocityeditscope) | Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete. | Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo. |
| [OstfpVisitPlaybackInspection](#ostfpvisitplaybackinspection) | Determina si cada pista suena al repetirse un compás. | Examina la realización de la Visit, el estado de solo y la ruta a la salida principal en esa pasada. |
| [OstfpVisitScoreTrackInspection](#ostfpvisitscoretrackinspection) | Determina si cada pista suena al repetirse un compás. | Examina la realización de la Visit, el estado de solo y la ruta a la salida principal en esa pasada. |
| [package_score](#package_score) | Entrega una partitura suelta en formato de proyecto. | Obtén un OSTFP releído que conserva la partitura original e incorpora un Manifest. |
| [preflight_edition_ostfp](#preflight_edition_ostfp) | Consultar operaciones disponibles y verificaciones antes de abrir un OSTFP | Evaluar por separado la conservación, la lectura, la preescucha, la edición, el renderizado y la ejecución en tiempo real. |
| [preview_ostfp_score_subtitle_addition](#preview_ostfp_score_subtitle_addition) | Revisa la adición de un subtítulo a una canción que no lo tiene. | Obtén una vista previa que puedes contrastar con la identidad del original. |
| [preview_ostfp_score_subtitle_edit](#preview_ostfp_score_subtitle_edit) | Revisa la sustitución de un subtítulo existente. | Compara el original con la vista previa del nuevo subtítulo. |
| [preview_ostfp_score_subtitle_removal](#preview_ostfp_score_subtitle_removal) | Revisa cómo quedaría la partitura al añadir o quitar el subtítulo. | Compara el campo antes y después del cambio propuesto. |
| [preview_ostfp_score_title_edit](#preview_ostfp_score_title_edit) | Revisa un cambio de título antes de confirmarlo. | Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados. |
| [ProductionWaveEvidenceReview](#productionwaveevidencereview) | Guardar en el historial el proyecto revisado antes de vincular un WAV | Indicar dónde guardar el historial y los nuevos ID de evidencia y recuperar la evidencia anterior desde el historial. |
| [read_core_source_frame_positions](#read_core_source_frame_positions) | Convertir eventos de la partitura con cambios de tempo en posiciones de audio | Integra los fotogramas a partir de los BPM originales y devuelve fracciones exactas y posiciones redondeadas. |
| [read_core_source_tick_positions](#read_core_source_tick_positions) | Situar las notas WAV en el score desde el origen del audio | Convierte las posiciones de audio en fracciones reducidas de ticks de origen a través de cambios de tempo. |
| [read_ostfp_document_bytes](#read_ostfp_document_bytes) | Extrae una partitura o documento auxiliar tal como se guardó. | Obtén sus bytes tras cotejar la ruta y la huella declaradas. |
| [remove_candidate_production_host_extension](#remove_candidate_production_host_extension) | Elimina del proyecto una extensión concreta del anfitrión. | Obtén el paquete sin la extensión identificada de forma inequívoca. |
| [remove_ostfp_device_automation_point](#remove_ostfp_device_automation_point) | Elimina un punto de automatización escalonada de un dispositivo. | Devuelve un OSTFP tras comprobar el ZIP original y eliminar el punto del Source Tick indicado, conservando los demás puntos. |
| [remove_ostfp_score_subtitle](#remove_ostfp_score_subtitle) | Elimina un subtítulo guardado. | Obtén el resultado sin el campo de subtítulo. |
| [replace_candidate_package_title_and_reissue_evidence](#replace_candidate_package_title_and_reissue_evidence) | Mantén las pruebas vinculadas al Manifest actual después de renombrar un proyecto. | Obtén el paquete renombrado con los vínculos de las pruebas afectadas actualizados. |
| [replace_candidate_production_host_extension](#replace_candidate_production_host_extension) | Aplica al proyecto la configuración revisada de una extensión del anfitrión. | Obtén un paquete con los datos de la extensión actualizados. El anfitrión los interpreta y determina su compatibilidad. |
| [replace_candidate_score_title](#replace_candidate_score_title) | Cambia el título de la canción en la partitura. | Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente. |
| [replace_draft_package_title_and_reissue_evidence](#replace_draft_package_title_and_reissue_evidence) | Mantén las pruebas vinculadas al Manifest actual después de renombrar un proyecto. | Obtén el paquete renombrado con los vínculos de las pruebas afectadas actualizados. |
| [replace_draft_score_title_and_reissue_evidence](#replace_draft_score_title_and_reissue_evidence) | Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes. | Aplica las ediciones de metadatos compatibles y reemite las pruebas. Las opciones de edición determinan el tratamiento de los renders asociados. |
| [replace_minimal_ostfp_score_title](#replace_minimal_ostfp_score_title) | Cambia el título de la canción en la partitura. | Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente. |
| [replace_ostfp_device_automation_point](#replace_ostfp_device_automation_point) | Edita un punto guardado de la automatización escalonada de un dispositivo. | Devuelve un OSTFP tras comprobar el ZIP original y actualizar el valor normalizado del Source Tick indicado y el hash del documento Production. |
| [replace_ostfp_plugin_state](#replace_ostfp_plugin_state) | Guarda el estado editado en una ranura de plug-in existente. | Devuelve un OSTFP tras comprobar el ZIP original y la identidad del dispositivo y reemplazar solo el recurso de estado exclusivo de esa ranura. |
| [replace_ostfp_score_subtitle](#replace_ostfp_score_subtitle) | Corrige el texto de un subtítulo existente. | Obtén el resultado con el subtítulo sustituido. |
| [replace_ostfp_score_title](#replace_ostfp_score_title) | Cambia el título de la canción en la partitura. | Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente. |
| [replace_ostfp_sidechain_gain](#replace_ostfp_sidechain_gain) | Guardar la ganancia estática de la señal que llega al detector de un compresor u otro procesador | Verifique el ZIP de origen, el ID de conexión y el ID del dispositivo de destino para obtener un OSTFP con la ganancia de la conexión y el hash del documento Production actualizados. |
| [set_candidate_score_subtitle](#set_candidate_score_subtitle) | Establece un subtítulo en una partitura 6.0 suelta o un paquete compatible. | Obtén el resultado editado por separado de la entrada original. |
| [set_draft_score_subtitle_and_reissue_evidence](#set_draft_score_subtitle_and_reissue_evidence) | Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes. | Aplica las ediciones de metadatos compatibles y reemite las pruebas. Las opciones de edición determinan el tratamiento de los renders asociados. |
| [stage_draft_track_freeze](#stage_draft_track_freeze) | Guardar un render verificado como audio de congelación | Conserva los recursos originales y recibe un OSTFP candidato con el audio, las referencias del Manifest y el registro de Production. |
| [stage_draft_track_rerender](#stage_draft_track_rerender) | Cambiar una pista congelada a un render nuevo | Recibe un OSTFP candidato con la congelación reemplazada en la pista seleccionada y conserva el WAV anterior y las demás pistas. |
| [stage_draft_track_unfreeze](#stage_draft_track_unfreeze) | Descongelar una pista y conservar los ajustes actuales de mezcla | Recibe un OSTFP candidato con un registro de congelación retirado y conserva los renders y las demás congelaciones. |
| [stage_draft_track_unfreeze_all](#stage_draft_track_unfreeze_all) | Descongelar todas las pistas del proyecto de una vez | Verifica todas las entradas originales y recibe un candidato de descongelación y una lista de pistas que conserva renders y ajustes. |
| [stage_ostfp_audio_visit_comp_selection](#stage_ostfp_audio_visit_comp_selection) | Usar otra toma o silencio en una repetición del tramo | Prepara un candidato que guarda el Comp de una Visit y conserva la selección predeterminada y las demás selecciones. |
| [stage_ostfp_native_audio_region_crop](#stage_ostfp_native_audio_region_crop) | Cambiar el cuadro inicial y la longitud reproducida de un WAV enlazado | Comprueba el identificador de origen y el rango de cuadros para preparar un candidato OSTFP. El anfitrión controla la confirmación y deshacer. |
| [stage_ostfp_native_audio_region_move](#stage_ostfp_native_audio_region_move) | Mover una región de audio enlazada a otra posición de la canción | Prepara un candidato OSTFP que empieza en el Tick de origen indicado. Se conservan la duración de la región y el recorte WAV. |
| [transfer_reviewed_production_host_extension](#transfer_reviewed_production_host_extension) | Aplica al proyecto la configuración revisada de una extensión del anfitrión. | Obtén un paquete con los datos de la extensión actualizados. El anfitrión los interpreta y determina su compatibilidad. |
| [UnboundOstfpResource](#unboundostfpresource) | Localiza el recurso del paquete al que apunta un ID en un documento. | Sigue los vínculos por documento, tipo e ID para detectar recursos sin resolver. |
| [validate_candidate_audio_model](#validate_candidate_audio_model) | Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas. | Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio. |
| [validate_candidate_audio_take_groups](#validate_candidate_audio_take_groups) | Detecta referencias rotas a grupos de tomas o montajes antes de reproducir. | Localiza problemas de pertenencia y selección en un documento Production compatible. |
| [validate_draft_audio_model](#validate_draft_audio_model) | Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas. | Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio. |
| [validate_edition_ostfp](#validate_edition_ostfp) | Abrir un proyecto 6.0 y localizar problemas en tomas o documentos complementarios | Usar el informe para localizar el miembro del paquete y el JSON Pointer. |
| [validate_ostfp](#validate_ostfp) | Explica en qué paso falló la apertura de un proyecto. | Consulta los diagnósticos para saber hasta dónde llegó la inspección del ZIP, Manifest y referencias. |
| [validate_ostfp_audio_model](#validate_ostfp_audio_model) | Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas. | Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio. |
| [validate_ostfp_audio_take_groups](#validate_ostfp_audio_take_groups) | Detecta referencias rotas a grupos de tomas o montajes antes de reproducir. | Localiza problemas de pertenencia y selección en un documento Production compatible. |
| [validate_ostfp_core_resource_structure](#validate_ostfp_core_resource_structure) | Encuentra declaraciones de recursos inválidas en una partitura incluida. | Usa el miembro y la ubicación del diagnóstico para encontrar la declaración que debes corregir. |
| [validate_ostfp_manifest_asset_structure](#validate_ostfp_manifest_asset_structure) | Detecta errores en listas de recursos y vínculos antes de cargarlos. | Localiza errores estructurales en las entradas de recursos y vínculos del Manifest. |
| [validate_ostfp_manifest_structure](#validate_ostfp_manifest_structure) | Valida el documento Manifest por separado. | Localiza problemas estructurales del Manifest por separado de la validación del paquete. |
| [validate_ostfp_resource_structure](#validate_ostfp_resource_structure) | Examina las entradas de recursos de partituras y documentos DSP en conjunto. | Obtén los problemas estructurales agrupados por documento compatible. |
| [write_candidate_audio_comp_selection](#write_candidate_audio_comp_selection) | Cambia el montaje de audio que estará seleccionado al reabrir el proyecto. | Obtén el paquete con la selección actualizada. El motor de reproducción se encarga de ensamblar el audio. |
| [write_ostfp_audio_comp_selection](#write_ostfp_audio_comp_selection) | Cambia el montaje de audio que estará seleccionado al reabrir el proyecto. | Obtén el paquete con la selección actualizada. El motor de reproducción se encarga de ensamblar el audio. |
| [write_ostfp_comp_output_velocities](#write_ostfp_comp_output_velocities) | Ajusta las velocidades de las notas de salida de un montaje aceptado. | Obtén una partitura o paquete con las velocidades de salida correspondientes actualizadas. |
| [write_ostfp_note_splits](#write_ostfp_note_splits) | Guarda divisiones de notas en un proyecto OSTFP que contiene recursos. | Comprueba la identidad y la estructura compatible del ZIP y obtén un ZIP con las notas divididas y sus vínculos actualizados. |
| [write_ostfp_note_velocities](#write_ostfp_note_velocities) | Guarda cambios de velocidad MIDI en un proyecto OSTFP. | Obtén un ZIP con las velocidades elegidas y los vínculos afectados actualizados para una disposición de paquete compatible. |
| [write_ostfp_scale_additions](#write_ostfp_scale_additions) | Guarda la escala acordada para que otra aplicación la lea sin la herramienta. | Obtén la partitura o paquete compatible con la escala añadida en el intervalo seleccionado. |
| [write_ostfp_velocity_batch](#write_ostfp_velocity_batch) | Aplica cambios de velocidad MIDI en varios clips a la vez. | Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura. |

## add_candidate_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#add_candidate_production_host_extension) · [JA](../../../../ja/sdk/reference/python/archive.md#add_candidate_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#add_candidate_production_host_extension)

**Cuándo usarla**　Guarda una nueva extensión del anfitrión en una sesión de producción existente.

**Qué se obtiene**　Obtén el paquete con la extensión añadida al documento Production compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Añadir una nueva extensión de alojamiento a un miembro de Producción candidato existente.

~~~python
add_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, payload: bytes) -> ByteSequence
~~~

**Llamada** `add_candidate_production_host_extension(source, expected, limits, namespace, version, payload)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7147) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1720)

## add_ostfp_score_subtitle

[EN](../../../../en/sdk/reference/python/archive.md#add_ostfp_score_subtitle) · [JA](../../../../ja/sdk/reference/python/archive.md#add_ostfp_score_subtitle) · [ZH](../../../../zh/sdk/reference/python/archive.md#add_ostfp_score_subtitle)

**Cuándo usarla**　Añade un subtítulo a una partitura que aún no lo tiene.

**Qué se obtiene**　Obtén los bytes de la partitura o del proyecto con el subtítulo añadido.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Añadir un subtitulo de puntuación perdido y reincorporar a compañeros de OSTFP apoyados.

~~~python
add_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, limits: OstfpLimits) -> ByteSequence
~~~

**Llamada** `add_ostfp_score_subtitle(source, expected, subtitle, limits)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6615) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## append_candidate_history_snapshot_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#append_candidate_history_snapshot_and_reissue_evidence) · [JA](../../../../ja/sdk/reference/python/archive.md#append_candidate_history_snapshot_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#append_candidate_history_snapshot_and_reissue_evidence)

**Cuándo usarla**　Guarda un punto de control para recuperar el proyecto actual.

**Qué se obtiene**　Guarda el ZIP de entrada como historial con nombre. Las operaciones que reemiten pruebas actualizan también los materiales correspondientes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Añadir un punto de verificación del candidato y revisar explícitamente la evidencia afectada.

~~~python
append_candidate_history_snapshot_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, history_id: str, path: str, new_ids: Mapping[str, str], max_document_bytes: int)
~~~

**Llamada** `append_candidate_history_snapshot_and_reissue_evidence(source, limits, history_id, path, new_ids, max_document_bytes)`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3898) · [Contrato de la operación](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## assess_ostfp_native_restore

[EN](../../../../en/sdk/reference/python/archive.md#assess_ostfp_native_restore) · [JA](../../../../ja/sdk/reference/python/archive.md#assess_ostfp_native_restore) · [ZH](../../../../zh/sdk/reference/python/archive.md#assess_ostfp_native_restore)

**Cuándo usarla**　Comprueba los requisitos antes de restaurar el estado de un complemento en otro host.

**Qué se obtiene**　Comprueba el OSTFP original, el dispositivo, el motor y el estado guardado, y comunica el motivo de rechazo o la próxima comprobación.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Vincula el motor observado por el host con un dispositivo guardado activo y un archivo exacto.

~~~python
assess_ostfp_native_restore(project: OstfpInspection, request: Mapping[str, object]) -> dict[str, object]
~~~

**Llamada** `assess_ostfp_native_restore(project, request)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_ostfp_native_restore.py#L10) · [Contrato de la operación](../../API_REFERENCE.md#assess-native-restoration-before-applying-state) · [Ejemplo de uso](../../../../../../examples/sdk/check-native-restore-preflight.py#L79)

## attach_draft_package_evidence

[EN](../../../../en/sdk/reference/python/archive.md#attach_draft_package_evidence) · [JA](../../../../ja/sdk/reference/python/archive.md#attach_draft_package_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#attach_draft_package_evidence)

**Cuándo usarla**　Adjunta pruebas al proyecto e identifica el material al que se refieren.

**Qué se obtiene**　Vincula la evidencia a su fuente e indica su función al añadirla al paquete.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Añadir un documento de evidencia activo vinculado al proyectado Manifiesto.

~~~python
attach_draft_package_evidence(source: bytes | bytearray, limits: OstfpLimits, role: Literal['generation', 'reproducibility'], identifier: str, path: str, max_document_bytes: int) -> ByteSequence
~~~

**Llamada** `attach_draft_package_evidence(source, limits, role, identifier, path, max_document_bytes)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3865) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## AudioModelPlaybackError

[EN](../../../../en/sdk/reference/python/archive.md#audiomodelplaybackerror) · [JA](../../../../ja/sdk/reference/python/archive.md#audiomodelplaybackerror) · [ZH](../../../../zh/sdk/reference/python/archive.md#audiomodelplaybackerror)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
AudioModelPlaybackError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, reason: Literal['selection-conflict', 'unresolved-plan', 'participant-mute-automation'], render_id: str, edit_plan_id: str, source_tick: int, interval: tuple[str, str, int, int] \| None=None)` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6413) · [Contrato de la operación](../../API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## bind_ostfp_production_wave

[EN](../../../../en/sdk/reference/python/archive.md#bind_ostfp_production_wave) · [JA](../../../../ja/sdk/reference/python/archive.md#bind_ostfp_production_wave) · [ZH](../../../../zh/sdk/reference/python/archive.md#bind_ostfp_production_wave)

**Cuándo usarla**　Volver a usar en el paquete el WAV original sin vincular.

**Qué se obtiene**　Obtener un OSTFP con el vínculo de Manifest tras cotejar el ZIP y el WAV originales y conservar las referencias de Production.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara el PCM WAVE original verificado para un recurso de audio Production sin vincular.

~~~python
bind_ostfp_production_wave(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, resource_id: str, asset_id: str, member_path: str, wav: bytes | bytearray, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**Llamada** `bind_ostfp_production_wave(source, expected, limits, resource_id, asset_id, member_path, wav, review=review)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L65) · [Contrato de la operación](../../API_REFERENCE.md#bind-the-original-production-wav) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_clap_sidechain_parameter.py#L895)

## CandidateAudioCompRenderReference

[EN](../../../../en/sdk/reference/python/archive.md#candidateaudiocomprenderreference) · [JA](../../../../ja/sdk/reference/python/archive.md#candidateaudiocomprenderreference) · [ZH](../../../../zh/sdk/reference/python/archive.md#candidateaudiocomprenderreference)

**Cuándo usarla**　Identifica qué renders dependen de la toma vocal seleccionada.

**Qué se obtiene**　Obtén el ID del montaje guardado y las referencias de render que requieren revisión.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
CandidateAudioCompRenderReference
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `render_id: str` | — |
| `region_id: str` | — |
| `pointer: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7048)

## CandidateAudioCompSelectionInspection

[EN](../../../../en/sdk/reference/python/archive.md#candidateaudiocompselectioninspection) · [JA](../../../../ja/sdk/reference/python/archive.md#candidateaudiocompselectioninspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#candidateaudiocompselectioninspection)

**Cuándo usarla**　Identifica qué renders dependen de la toma vocal seleccionada.

**Qué se obtiene**　Obtén el ID del montaje guardado y las referencias de render que requieren revisión.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
CandidateAudioCompSelectionInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `archive_identity: ArtifactIdentity` | — |
| `document_path: str` | — |
| `existing_comp_id: str \| None` | — |
| `requires_review: bool` | — |
| `render_references: tuple[CandidateAudioCompRenderReference, ...]` | — |

**Usado por** [inspect_candidate_audio_comp_selection](archive.md#inspect_candidate_audio_comp_selection) · [inspect_ostfp_audio_comp_selection](archive.md#inspect_ostfp_audio_comp_selection)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7055)

## clear_ostfp_audio_visit_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#clear_ostfp_audio_visit_comp_selection) · [JA](../../../../ja/sdk/reference/python/archive.md#clear_ostfp_audio_visit_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#clear_ostfp_audio_visit_comp_selection)

**Cuándo usarla**　Volver al Comp predeterminado del Take Group en una Visit.

**Qué se obtiene**　Prepara un candidato que quita la selección de una Visit y conserva las otras selecciones.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Elimina una selección para una Visit finita y reproduce la selección guardada del Take Group.

~~~python
clear_ostfp_audio_visit_comp_selection(source: bytes, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, plan_id: str, visit_id: str, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**Llamada** `clear_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, max_checks, review=review)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L158) · [Contrato de la operación](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit)

## CoreSourceFramePosition

[EN](../../../../en/sdk/reference/python/archive.md#coresourceframeposition) · [JA](../../../../ja/sdk/reference/python/archive.md#coresourceframeposition) · [ZH](../../../../zh/sdk/reference/python/archive.md#coresourceframeposition)

**Cuándo usarla**　Comprobar la posición entera de un evento próximo a medio fotograma.

**Qué se obtiene**　Conserva el Source Tick y la fracción reducida, con los empates redondeados al entero par.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Un Source Tick, la fracción exacta reducida del fotograma y el índice redondeado con empates al par.

~~~python
CoreSourceFramePosition
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `source_tick: int` | — |
| `numerator: str` | — |
| `denominator: str` | — |
| `sample_frame: int` | — |

**Usado por** [read_core_source_frame_positions](archive.md#read_core_source_frame_positions)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1794)

## CoreSourceTickPosition

[EN](../../../../en/sdk/reference/python/archive.md#coresourcetickposition) · [JA](../../../../ja/sdk/reference/python/archive.md#coresourcetickposition) · [ZH](../../../../zh/sdk/reference/python/archive.md#coresourcetickposition)

**Cuándo usarla**　Encontrar el tick exacto de un evento de audio.

**Qué se obtiene**　Devuelve el marco de audio y el tick de origen exacto con numerador y denominador como cadenas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Desplazamiento del marco de audio y fracción reducida exacta de su tick de origen.

~~~python
CoreSourceTickPosition
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `audio_frame: int` | — |
| `numerator: str` | — |
| `denominator: str` | — |

**Usado por** [read_core_source_tick_positions](archive.md#read_core_source_tick_positions)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1872)

## DraftAudioModelDeferredRender

[EN](../../../../en/sdk/reference/python/archive.md#draftaudiomodeldeferredrender) · [JA](../../../../ja/sdk/reference/python/archive.md#draftaudiomodeldeferredrender) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftaudiomodeldeferredrender)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
DraftAudioModelDeferredRender
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `render_id: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `blocked_by: DraftAudioModelDiagnostic` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3803)

## DraftAudioModelDiagnostic

[EN](../../../../en/sdk/reference/python/archive.md#draftaudiomodeldiagnostic) · [JA](../../../../ja/sdk/reference/python/archive.md#draftaudiomodeldiagnostic) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftaudiomodeldiagnostic)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
DraftAudioModelDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3795)

## DraftAudioModelValidation

[EN](../../../../en/sdk/reference/python/archive.md#draftaudiomodelvalidation) · [JA](../../../../ja/sdk/reference/python/archive.md#draftaudiomodelvalidation) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftaudiomodelvalidation)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
DraftAudioModelValidation
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `diagnostics: tuple[DraftAudioModelDiagnostic, ...]` | — |
| `deferred_renders: tuple[DraftAudioModelDeferredRender, ...]` | — |
| `scope: str` | — |

**Usado por** [validate_candidate_audio_model](archive.md#validate_candidate_audio_model) · [validate_draft_audio_model](archive.md#validate_draft_audio_model) · [validate_ostfp_audio_model](archive.md#validate_ostfp_audio_model)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3811)

## DraftBoundTrackFreeze

[EN](../../../../en/sdk/reference/python/archive.md#draftboundtrackfreeze) · [JA](../../../../ja/sdk/reference/python/archive.md#draftboundtrackfreeze) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftboundtrackfreeze)

**Cuándo usarla**　Comprobar si una congelación guardada coincide con su intervalo de reproducción.

**Qué se obtiene**　Compara las referencias del Manifest y los cuadros del PCM incrustado con los derivados del tempo, y devuelve las discrepancias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~python
DraftBoundTrackFreeze
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `declaration: DraftTrackFreezeRecordInspection` | — |
| `issues: tuple[str, ...]` | — |
| `observed_frame_count: int \| None` | — |
| `expected_frame_count: int \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L40)

## DraftOstfpTrackFreezeInspection

[EN](../../../../en/sdk/reference/python/archive.md#draftostfptrackfreezeinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#draftostfptrackfreezeinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#draftostfptrackfreezeinspection)

**Cuándo usarla**　Comprobar si una congelación guardada coincide con su intervalo de reproducción.

**Qué se obtiene**　Compara las referencias del Manifest y los cuadros del PCM incrustado con los derivados del tempo, y devuelve las discrepancias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~python
DraftOstfpTrackFreezeInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `production_path: str` | — |
| `records: tuple[DraftBoundTrackFreeze, ...]` | — |

**Usado por** [inspect_draft_ostfp_track_freezes](archive.md#inspect_draft_ostfp_track_freezes)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L48)

## DraftTrackFreezeInspection

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackfreezeinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#drafttrackfreezeinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackfreezeinspection)

**Cuándo usarla**　Mostrar la congelación guardada en un DAW y comprobar referencias rotas.

**Qué se obtiene**　Obtén la pista congelada, el ID del recurso, el tick final y problemas de frescura del Score o de las declaraciones.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
DraftTrackFreezeInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `records: tuple[DraftTrackFreezeRecordInspection, ...]` | — |

**Usado por** [inspect_draft_track_freezes](archive.md#inspect_draft_track_freezes)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L34)

## DraftTrackFreezeRecordInspection

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackfreezerecordinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#drafttrackfreezerecordinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackfreezerecordinspection)

**Cuándo usarla**　Mostrar la congelación guardada en un DAW y comprobar referencias rotas.

**Qué se obtiene**　Obtén la pista congelada, el ID del recurso, el tick final y problemas de frescura del Score o de las declaraciones.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
DraftTrackFreezeRecordInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `channel_id: str` | — |
| `render_asset_id: str` | — |
| `end_tick: int` | — |
| `score_sha256: str` | — |
| `input_project_sha256: str` | — |
| `issues: tuple[str, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L24)

## DraftTrackFreezeStaging

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackfreezestaging) · [JA](../../../../ja/sdk/reference/python/archive.md#drafttrackfreezestaging) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackfreezestaging)

**Cuándo usarla**　Guardar un render verificado como audio de congelación.

**Qué se obtiene**　Conserva los recursos originales y recibe un OSTFP candidato con el audio, las referencias del Manifest y el registro de Production.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~python
DraftTrackFreezeStaging
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `freeze: DraftBoundTrackFreeze` | — |

**Usado por** [stage_draft_track_freeze](archive.md#stage_draft_track_freeze) · [stage_draft_track_rerender](archive.md#stage_draft_track_rerender)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L55)

## DraftTrackUnfreezeAllStaging

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackunfreezeallstaging) · [JA](../../../../ja/sdk/reference/python/archive.md#drafttrackunfreezeallstaging) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackunfreezeallstaging)

**Cuándo usarla**　Descongelar todas las pistas del proyecto de una vez.

**Qué se obtiene**　Verifica todas las entradas originales y recibe un candidato de descongelación y una lista de pistas que conserva renders y ajustes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~python
DraftTrackUnfreezeAllStaging
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: tuple[DraftTrackFreezeRecordInspection, ...]` | — |

**Usado por** [stage_draft_track_unfreeze_all](archive.md#stage_draft_track_unfreeze_all)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L69)

## DraftTrackUnfreezeStaging

[EN](../../../../en/sdk/reference/python/archive.md#drafttrackunfreezestaging) · [JA](../../../../ja/sdk/reference/python/archive.md#drafttrackunfreezestaging) · [ZH](../../../../zh/sdk/reference/python/archive.md#drafttrackunfreezestaging)

**Cuándo usarla**　Descongelar una pista y conservar los ajustes actuales de mezcla.

**Qué se obtiene**　Recibe un OSTFP candidato con un registro de congelación retirado y conserva los renders y las demás congelaciones.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~python
DraftTrackUnfreezeStaging
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `removed: DraftTrackFreezeRecordInspection \| None` | — |

**Usado por** [stage_draft_track_unfreeze](archive.md#stage_draft_track_unfreeze)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L62)

## EditionOstfpValidationReport

[EN](../../../../en/sdk/reference/python/archive.md#editionostfpvalidationreport) · [JA](../../../../ja/sdk/reference/python/archive.md#editionostfpvalidationreport) · [ZH](../../../../zh/sdk/reference/python/archive.md#editionostfpvalidationreport)

**Cuándo usarla**　Abrir un proyecto 6.0 y localizar problemas en tomas o documentos complementarios.

**Qué se obtiene**　Usar el informe para localizar el miembro del paquete y el JSON Pointer.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Resultado y ubicaciones disponibles de las comprobaciones acotadas de un paquete 6.0.

~~~python
EditionOstfpValidationReport
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `project: OstfpInspection \| None` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `error: Diagnostic \| None` | — |
| `error_member_path: str \| None` | — |
| `error_pointer: str \| None` | — |
| `error_target_id: str \| None` | — |

**Usado por** [validate_edition_ostfp](archive.md#validate_edition_ostfp)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L22)

## extract_ostfp_interchange_original

[EN](../../../../en/sdk/reference/python/archive.md#extract_ostfp_interchange_original) · [JA](../../../../ja/sdk/reference/python/archive.md#extract_ostfp_interchange_original) · [ZH](../../../../zh/sdk/reference/python/archive.md#extract_ostfp_interchange_original)

**Cuándo usarla**　Recupera el archivo externo original conservado al importar.

**Qué se obtiene**　Obtén los bytes y la identidad de la fuente elegida en su formato original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Extraer uno explicitamente conservado Interchange original sin transformar sus bytes.

~~~python
extract_ostfp_interchange_original(source: bytes | bytearray, limits: OstfpLimits, source_id: str) -> OstfpInterchangeOriginal
~~~

**Llamada** `extract_ostfp_interchange_original(source, limits, source_id)`

**Devuelve** `OstfpInterchangeOriginal`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3560) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1055)

## insert_ostfp_device_automation_point

[EN](../../../../en/sdk/reference/python/archive.md#insert_ostfp_device_automation_point) · [JA](../../../../ja/sdk/reference/python/archive.md#insert_ostfp_device_automation_point) · [ZH](../../../../zh/sdk/reference/python/archive.md#insert_ostfp_device_automation_point)

**Cuándo usarla**　Añade un punto de automatización escalonada de un dispositivo en un Source Tick libre.

**Qué se obtiene**　Devuelve un OSTFP tras comprobar el ZIP original y añadir un valor normalizado en la posición indicada, conservando los puntos existentes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un nuevo punto normalizado en un Source Tick libre de un carril de automatización escalonada guardado para un dispositivo.

~~~python
insert_ostfp_device_automation_point(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, lane_id: str, at_tick: int, value: float) -> ByteSequence
~~~

**Llamada** `insert_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7441) · [Contrato de la operación](../../API_REFERENCE.md#insert-a-saved-device-automation-point) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_points_contract.py#L64)

## inspect_candidate_audio_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#inspect_candidate_audio_comp_selection) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_candidate_audio_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_candidate_audio_comp_selection)

**Cuándo usarla**　Identifica qué renders dependen de la toma vocal seleccionada.

**Qué se obtiene**　Obtén el ID del montaje guardado y las referencias de render que requieren revisión.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Inspectar las referencias de Render salvas antes de cambiar la selección de Audio Comp por defecto.

~~~python
inspect_candidate_audio_comp_selection(source: bytes | bytearray, limits: OstfpLimits, group_id: str, comp_id: str | None) -> CandidateAudioCompSelectionInspection
~~~

**Llamada** `inspect_candidate_audio_comp_selection(source, limits, group_id, comp_id)`

**Devuelve** `CandidateAudioCompSelectionInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7063) · [Contrato de la operación](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1190)

## inspect_draft_ostfp_track_freezes

[EN](../../../../en/sdk/reference/python/archive.md#inspect_draft_ostfp_track_freezes) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_draft_ostfp_track_freezes) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_draft_ostfp_track_freezes)

**Cuándo usarla**　Comprobar si una congelación guardada coincide con su intervalo de reproducción.

**Qué se obtiene**　Compara las referencias del Manifest y los cuadros del PCM incrustado con los derivados del tempo, y devuelve las discrepancias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Comprueba el render incrustado y el número de cuadros esperado de un borrador de congelación sin reproducir ni reescribir el proyecto.

~~~python
inspect_draft_ostfp_track_freezes(source: bytes, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftOstfpTrackFreezeInspection
~~~

**Llamada** `inspect_draft_ostfp_track_freezes(source, limits, external_assets=external_assets)`

**Devuelve** `DraftOstfpTrackFreezeInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L164) · [Contrato de la operación](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-map-fallback.py#L113)

## inspect_draft_track_freezes

[EN](../../../../en/sdk/reference/python/archive.md#inspect_draft_track_freezes) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_draft_track_freezes) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_draft_track_freezes)

**Cuándo usarla**　Mostrar la congelación guardada en un DAW y comprobar referencias rotas.

**Qué se obtiene**　Obtén la pista congelada, el ID del recurso, el tick final y problemas de frescura del Score o de las declaraciones.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Inspecciona los registros de congelación guardados usando las declaraciones y el resumen del Score activo del llamante.

~~~python
inspect_draft_track_freezes(source: bytes, max_byte_length: int, active_score_sha256: str) -> DraftTrackFreezeInspection
~~~

**Llamada** `inspect_draft_track_freezes(source, max_byte_length, active_score_sha256)`

**Devuelve** `DraftTrackFreezeInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L98) · [Contrato de la operación](../../API_REFERENCE.md#inspect-draft-track-freeze-declarations) · [Ejemplo de uso](../../../../../../examples/sdk/track-freeze/check.py#L48)

## inspect_edition_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#inspect_edition_ostfp) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_edition_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_edition_ostfp)

**Cuándo usarla**　Abre un proyecto del formato publicado 6.0 con sus documentos asociados.

**Qué se obtiene**　Accede al proyecto tras comprobar el Manifest 2.0.0 y sus vínculos con los documentos compatibles.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Inspecciona OSTFP 2.0.0 con datos externos opcionales autorizados por el host y verificados mediante hash.

~~~python
inspect_edition_ostfp(source: bytes | bytearray, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None) -> OstfpInspection
~~~

**Llamada** `inspect_edition_ostfp(source, limits, external_assets=external_assets)`

**Devuelve** `OstfpInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L4136) · [Contrato de la operación](../../API_REFERENCE.md#inspect-the-active-generation-snapshot) · [Ejemplo de uso](../../../../../../examples/sdk/assess-ostfp-clap-chain.py#L34)

## inspect_native_ostfp_candidate

[EN](../../../../en/sdk/reference/python/archive.md#inspect_native_ostfp_candidate) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_native_ostfp_candidate) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_native_ostfp_candidate)

**Cuándo usarla**　Abre un proyecto de una versión candidata o de borrador concreta.

**Qué se obtiene**　Examina el contenido compatible y accede al paquete original y sus documentos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Abre el paquete de candidatos M5 dentro del contrato de compañero despojado.

~~~python
inspect_native_ostfp_candidate(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**Llamada** `inspect_native_ostfp_candidate(source, limits)`

**Devuelve** `OstfpInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L4130) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/compare-high-pass-biquad.py#L121)

## inspect_native_ostfp_draft

[EN](../../../../en/sdk/reference/python/archive.md#inspect_native_ostfp_draft) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_native_ostfp_draft) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_native_ostfp_draft)

**Cuándo usarla**　Abre un proyecto de una versión candidata o de borrador concreta.

**Qué se obtiene**　Examina el contenido compatible y accede al paquete original y sus documentos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Abre un paquete de proyecto 1 y conserva los bajetas exatos de la historia y el exterior.

~~~python
inspect_native_ostfp_draft(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**Llamada** `inspect_native_ostfp_draft(source, limits)`

**Devuelve** `OstfpInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3788) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1709)

## inspect_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp)

**Cuándo usarla**　Explora la partitura y los recursos de un proyecto.

**Qué se obtiene**　Abre el proyecto con la operación de su versión para examinar partitura, miembros y referencias conservando los bytes originales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Inspectar un paquete limitado Manifest 1.4.0 / Score 5.4.0 sin acceso al sistema de archivos.

~~~python
inspect_ostfp(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**Llamada** `inspect_ostfp(source, limits)`

**Devuelve** `OstfpInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3494) · [Contrato de la operación](../../API_REFERENCE.md#read-a-retained-dsp-alternative) · [Ejemplo de uso](../../../../../../examples/sdk/check-adoption.py#L62)

## inspect_ostfp_audio_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_audio_comp_selection) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_audio_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_audio_comp_selection)

**Cuándo usarla**　Identifica qué renders dependen de la toma vocal seleccionada.

**Qué se obtiene**　Obtén el ID del montaje guardado y las referencias de render que requieren revisión.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Inspeccione una selección de OSTFP 1.4.0 Audio Comp fijo antes de salvarlo.

~~~python
inspect_ostfp_audio_comp_selection(source: bytes | bytearray, limits: OstfpLimits, group_id: str, comp_id: str | None) -> CandidateAudioCompSelectionInspection
~~~

**Llamada** `inspect_ostfp_audio_comp_selection(source, limits, group_id, comp_id)`

**Devuelve** `CandidateAudioCompSelectionInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7072) · [Contrato de la operación](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1012)

## inspect_ostfp_host_inventory

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_host_inventory) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_host_inventory) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_host_inventory)

**Cuándo usarla**　Enumera los documentos y recursos que debe manejar el anfitrión antes de cargar el proyecto.

**Qué se obtiene**　Enumera el contenido del paquete. El anfitrión obtiene los recursos externos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Devolver un inventario host sin descargar o reescribir el contenido del proyecto.

~~~python
inspect_ostfp_host_inventory(project: OstfpInspection) -> dict[str, object]
~~~

**Llamada** `inspect_ostfp_host_inventory(project)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_ostfp_host_inventory.py#L8) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-map.py#L80)

## inspect_ostfp_migration_source

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_migration_source) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_migration_source) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_migration_source)

**Cuándo usarla**　Evalúa un proyecto antiguo antes de migrarlo.

**Qué se obtiene**　Examina el original, las versiones de partitura y paquete, los documentos, los recursos y los impedimentos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Inspecciona la entrada de migración sin cambiar los bajos o versiones del paquete original.

~~~python
inspect_ostfp_migration_source(source: bytes | bytearray, limits: OstfpLimits) -> OstfpMigrationSource
~~~

**Llamada** `inspect_ostfp_migration_source(source, limits)`

**Devuelve** `OstfpMigrationSource`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5328) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L902)

## inspect_ostfp_prefix

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_prefix) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_prefix) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_prefix)

**Cuándo usarla**　Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.

**Qué se obtiene**　Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Reconocer los dos primeros registros locales y conservar los bytes suministrados.

~~~python
inspect_ostfp_prefix(source: bytes | bytearray, max_byte_length: int) -> OstfpPrefixInspection
~~~

**Llamada** `inspect_ostfp_prefix(source, max_byte_length)`

**Devuelve** `OstfpPrefixInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_ostfp.py#L18) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## inspect_ostfp_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_production_host_extension) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_production_host_extension)

**Cuándo usarla**　Entrega los datos de una extensión del anfitrión a un adaptador compatible.

**Qué se obtiene**　Identifica los datos de la extensión y su documento. El adaptador interpreta el formato interno.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Lea una extensión de producción opaca y conserve los bajos de fuente.

~~~python
inspect_ostfp_production_host_extension(source: bytes | bytearray, limits: OstfpLimits, namespace: str, version: str, *, candidate: bool=False) -> OstfpProductionHostExtension | None
~~~

**Llamada** `inspect_ostfp_production_host_extension(source, limits, namespace, version, candidate=candidate)`

**Devuelve** `OstfpProductionHostExtension | None`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6885) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1658)

## inspect_ostfp_tools_edit_scope

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_tools_edit_scope) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_tools_edit_scope) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_tools_edit_scope)

**Cuándo usarla**　Comprueba los documentos adjuntos antes de solicitar cambios de velocidad, escala o división de notas.

**Qué se obtiene**　Obtén la identidad del OSTFP y la ruta, función y motivo de cada documento que requiere revisión.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core) · [herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Inspecciona las dependencias de edición y admite bytes externos autorizados para los paquetes de edición.

~~~python
inspect_ostfp_tools_edit_scope(source: bytes | bytearray, limits: OstfpLimits, *, candidate: bool=False, external_assets: Mapping[str, bytes | bytearray] | None=None) -> OstfpVelocityEditScope
~~~

**Llamada** `inspect_ostfp_tools_edit_scope(source, limits, candidate=candidate, external_assets=external_assets)`

**Devuelve** `OstfpVelocityEditScope`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6849) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/check-ostfp-handoff.py#L540)

## inspect_ostfp_velocity_edit_scope

[EN](../../../../en/sdk/reference/python/archive.md#inspect_ostfp_velocity_edit_scope) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_ostfp_velocity_edit_scope) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_ostfp_velocity_edit_scope)

**Cuándo usarla**　Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete.

**Qué se obtiene**　Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

Inspectar el paquete y los requisitos de revisión del compañero antes de proponer una edición de velocidad.

~~~python
inspect_ostfp_velocity_edit_scope(source: bytes | bytearray, limits: OstfpLimits, *, candidate: bool=False, external_assets: Mapping[str, bytes | bytearray] | None=None) -> OstfpVelocityEditScope
~~~

**Llamada** `inspect_ostfp_velocity_edit_scope(source, limits, candidate=candidate, external_assets=external_assets)`

**Devuelve** `OstfpVelocityEditScope`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6868) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/check-ostfp-handoff.py#L542)

## inspect_supplied_ostfp_external_asset

[EN](../../../../en/sdk/reference/python/archive.md#inspect_supplied_ostfp_external_asset) · [JA](../../../../ja/sdk/reference/python/archive.md#inspect_supplied_ostfp_external_asset) · [ZH](../../../../zh/sdk/reference/python/archive.md#inspect_supplied_ostfp_external_asset)

**Cuándo usarla**　Verifica si un recurso de audio obtenido por separado es el que pide el proyecto.

**Qué se obtiene**　Compara los bytes ya obtenidos por el anfitrión con la declaración. La aplicación controla la descarga.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Bytes de verificación suministrados por un anfitrión después de la autorización, sin capturar el URI.

~~~python
inspect_supplied_ostfp_external_asset(project: OstfpInspection, asset_id: str, source: bytes | bytearray, max_byte_length: int) -> dict[str, object]
~~~

**Llamada** `inspect_supplied_ostfp_external_asset(project, asset_id, source, max_byte_length)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_ostfp_host_inventory.py#L46) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-map.py#L85)

## materialize_ostfp_harmony_candidate

[EN](../../../../en/sdk/reference/python/archive.md#materialize_ostfp_harmony_candidate) · [JA](../../../../ja/sdk/reference/python/archive.md#materialize_ostfp_harmony_candidate) · [ZH](../../../../zh/sdk/reference/python/archive.md#materialize_ostfp_harmony_candidate)

**Cuándo usarla**　Quiero aplicar un candidato de acordes a una copia de un OSTFP existente.

**Qué se obtiene**　Comprueba las identidades del OSTFP y del Core y devuelve los bytes con las referencias de producción y los hashes del manifiesto actualizados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Devuelve un OSTFP 2.0 nuevo tras comprobar el candidato de armonía y la identidad del ZIP original.

~~~python
materialize_ostfp_harmony_candidate(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, request: HarmonyGenerationRequest, candidate: HarmonyCandidate) -> ByteSequence
~~~

**Llamada** `materialize_ostfp_harmony_candidate(source, expected, limits, request, candidate)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6729) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.py#L81)

## materialize_ostfp_melody_candidate

[EN](../../../../en/sdk/reference/python/archive.md#materialize_ostfp_melody_candidate) · [JA](../../../../ja/sdk/reference/python/archive.md#materialize_ostfp_melody_candidate) · [ZH](../../../../zh/sdk/reference/python/archive.md#materialize_ostfp_melody_candidate)

**Cuándo usarla**　Aplicar un candidato de melodía a un clip de un proyecto existente.

**Qué se obtiene**　Verifica las identidades del OSTFP y del Core originales, y recibe un OSTFP nuevo que conserva las rutas compatibles y los adjuntos.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Devuelve un OSTFP 2.0 nuevo con las notas de melodía en un clip y actualiza los vínculos de Production con solo rutas de mezcla.

~~~python
materialize_ostfp_melody_candidate(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, request: MelodyGenerationRequest, candidate: MelodyCandidate) -> ByteSequence
~~~

**Llamada** `materialize_ostfp_melody_candidate(source, expected, limits, request, candidate)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6743) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-melody.py#L25)

## materialize_ostfp_phrase_candidate

[EN](../../../../en/sdk/reference/python/archive.md#materialize_ostfp_phrase_candidate) · [JA](../../../../ja/sdk/reference/python/archive.md#materialize_ostfp_phrase_candidate) · [ZH](../../../../zh/sdk/reference/python/archive.md#materialize_ostfp_phrase_candidate)

**Cuándo usarla**　Aplicar una frase de tres partes a un proyecto existente en una sola edición.

**Qué se obtiene**　Comprueba el OSTFP y el Core originales, adopta las tres propuestas y devuelve otro OSTFP que conserva las rutas del mezclador compatibles y los adjuntos vinculados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Devuelve un OSTFP 2.0 con las tres partes verificadas y actualiza la referencia de Production cuando solo contiene enrutamiento.

~~~python
materialize_ostfp_phrase_candidate(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, request: PhraseGenerationRequest, candidate: PhraseCandidate) -> ByteSequence
~~~

**Llamada** `materialize_ostfp_phrase_candidate(source, expected, limits, request, candidate)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6757) · [Contrato de la operación](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.py#L110)

## open_project

[EN](../../../../en/sdk/reference/python/archive.md#open_project) · [JA](../../../../ja/sdk/reference/python/archive.md#open_project) · [ZH](../../../../zh/sdk/reference/python/archive.md#open_project)

**Cuándo usarla**　Abre en el editor el archivo .ostf o .ostfp elegido por el usuario.

**Qué se obtiene**　Detecta el formato y la versión en los bytes. Accede a la partitura suelta o usa el identificador del paquete para consultar la partitura y los recursos internos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Abre un puntuación independiente o un OSTFP por sus bytes y edición declarada.

~~~python
open_project(source: bytes | bytearray, limits: OstfpLimits) -> CoreInspection | OstfpInspection
~~~

**Llamada** `open_project(source, limits)`

**Devuelve** `CoreInspection | OstfpInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3525) · [Contrato de la operación](../../API_REFERENCE.md#edition-companion-resources) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.py#L75)

## OstfpAudioCropCheck

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiocropcheck) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiocropcheck) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiocropcheck)

**Cuándo usarla**　Verifica el recorte, la ganancia y los fundidos de una toma del montaje.

**Qué se obtiene**　Compara las regiones candidatas y de salida con sus ID, el resultado del cotejo y los intervalos de frames esperados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpAudioCropCheck
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `group_id: str` | — |
| `comp_id: str` | — |
| `output_region_id: str` | — |
| `candidate_region_id: str \| None` | — |
| `status: Literal['exact', 'differs', 'unresolved']` | — |
| `gain_status: Literal['exact', 'differs', 'unresolved']` | — |
| `ideal_frame_range: tuple[OstfpFrameFraction, OstfpFrameFraction] \| None` | — |
| `fade_status: Literal['exact', 'differs', 'unrepresentable', 'unresolved']` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L367)

## OstfpAudioSelectionDiagnostic

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudioselectiondiagnostic) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudioselectiondiagnostic) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudioselectiondiagnostic)

**Cuándo usarla**　Verifica el recorte, la ganancia y los fundidos de una toma del montaje.

**Qué se obtiene**　Compara las regiones candidatas y de salida con sus ID, el resultado del cotejo y los intervalos de frames esperados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpAudioSelectionDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `code: Literal['missing-region', 'conflicting-region', 'invalid-take-group-channel', 'missing-active-comp', 'managed-region-automation', 'duplicate-visit-override', 'unresolved-finite-visit', 'invalid-visit-source', 'visit-override-outside-group', 'unresolved-visit-comp'] \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode \| _AudioTransitionCode \| _AudioMemberCode \| _AudioCropDiagnosticCode` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `subject_id: str` | — |
| `crop_check: 'OstfpAudioCropCheck \| None'` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L237)

## OstfpAudioTakeGroupValidation

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiotakegroupvalidation) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiotakegroupvalidation) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiotakegroupvalidation)

**Cuándo usarla**　Detecta referencias rotas a grupos de tomas o montajes antes de reproducir.

**Qué se obtiene**　Localiza problemas de pertenencia y selección en un documento Production compatible.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpAudioTakeGroupValidation
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `production_present: bool` | — |
| `diagnostics: tuple[OstfpAudioSelectionDiagnostic, ...]` | — |
| `scope: Literal['ostfp-audio-take-group-selection']` | — |

**Usado por** [validate_candidate_audio_take_groups](archive.md#validate_candidate_audio_take_groups) · [validate_ostfp_audio_take_groups](archive.md#validate_ostfp_audio_take_groups)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5229)

## OstfpAudioVisitGroup

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiovisitgroup) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiovisitgroup) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiovisitgroup)

**Cuándo usarla**　Averigua qué toma y pasaje suenan durante repeticiones o saltos.

**Qué se obtiene**　Asocia cada Visit con su intervalo en la partitura y sigue el montaje elegido y los tramos de los recursos usados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpAudioVisitGroup
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `group_id: str` | — |
| `comp_id: str \| None` | — |
| `source: Literal['saved', 'visit']` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L289)

## OstfpAudioVisitInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiovisitinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiovisitinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiovisitinspection)

**Cuándo usarla**　Averigua qué toma y pasaje suenan durante repeticiones o saltos.

**Qué se obtiene**　Asocia cada Visit con su intervalo en la partitura y sigue el montaje elegido y los tramos de los recursos usados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpAudioVisitInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `groups: tuple[OstfpAudioVisitGroup, ...]` | — |
| `segments: tuple[OstfpAudioVisitSegment, ...]` | — |
| `slices: tuple[OstfpAudioVisitSlice, ...]` | — |
| `crop_checks: tuple[OstfpAudioCropCheck, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L379)

## OstfpAudioVisitSegment

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiovisitsegment) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiovisitsegment) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiovisitsegment)

**Cuándo usarla**　Averigua qué toma y pasaje suenan durante repeticiones o saltos.

**Qué se obtiene**　Asocia cada Visit con su intervalo en la partitura y sigue el montaje elegido y los tramos de los recursos usados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpAudioVisitSegment
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `source_start_tick: int` | — |
| `source_end_tick: int` | — |
| `visit_start_tick: int` | — |
| `visit_end_tick: int` | — |
| `entry: Literal['visit-entry', 'continuous', 'hard-cut']` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L296)

## OstfpAudioVisitSlice

[EN](../../../../en/sdk/reference/python/archive.md#ostfpaudiovisitslice) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpaudiovisitslice) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpaudiovisitslice)

**Cuándo usarla**　Averigua qué toma y pasaje suenan durante repeticiones o saltos.

**Qué se obtiene**　Asocia cada Visit con su intervalo en la partitura y sigue el montaje elegido y los tramos de los recursos usados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpAudioVisitSlice
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `region_id: str` | — |
| `asset_id: str` | — |
| `segment_index: int` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `visit_start_tick: int` | — |
| `visit_end_tick: int` | — |
| `region_start_offset_ticks: int` | — |
| `region_end_offset_ticks: int` | — |
| `region_duration_ticks: int` | — |
| `phase: OstfpNativePhase \| OstfpFitPhase` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L352)

## OstfpAutomationValue

[EN](../../../../en/sdk/reference/python/archive.md#ostfpautomationvalue) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpautomationvalue) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpautomationvalue)

**Cuándo usarla**　Muestra qué valor de parámetro se aplica en la posición del cursor.

**Qué se obtiene**　Relaciona el carril y el destino de control con el origen del valor y el resultado evaluado.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpAutomationValue
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `lane_id: str` | — |
| `target_kind: str` | — |
| `target_id: str` | — |
| `parameter: str` | — |
| `source: _AutomationSource` | — |
| `value: float \| bool \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L403)

## OstfpCoreResourceStructureDiagnostic

[EN](../../../../en/sdk/reference/python/archive.md#ostfpcoreresourcestructurediagnostic) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpcoreresourcestructurediagnostic) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpcoreresourcestructurediagnostic)

**Cuándo usarla**　Encuentra declaraciones de recursos inválidas en una partitura incluida.

**Qué se obtiene**　Usa el miembro y la ubicación del diagnóstico para encontrar la declaración que debes corregir.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpCoreResourceStructureDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `member_path: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3581)

## OstfpCoreResourceStructureInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpcoreresourcestructureinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpcoreresourcestructureinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpcoreresourcestructureinspection)

**Cuándo usarla**　Encuentra declaraciones de recursos inválidas en una partitura incluida.

**Qué se obtiene**　Usa el miembro y la ubicación del diagnóstico para encontrar la declaración que debes corregir.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpCoreResourceStructureInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `project: OstfpInspection` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**Usado por** [validate_ostfp_core_resource_structure](archive.md#validate_ostfp_core_resource_structure)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3636)

## OstfpDocumentBytes

[EN](../../../../en/sdk/reference/python/archive.md#ostfpdocumentbytes) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpdocumentbytes) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpdocumentbytes)

**Cuándo usarla**　Extrae una partitura o documento auxiliar tal como se guardó.

**Qué se obtiene**　Obtén sus bytes tras cotejar la ruta y la huella declaradas.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpDocumentBytes
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `package_version: str` | — |
| `score_version: str` | — |
| `declaration: MigrationProfileDeclaration` | — |
| `member: ByteSequence` | — |
| `scope: str` | — |

**Usado por** [read_ostfp_document_bytes](archive.md#read_ostfp_document_bytes)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5293)

## OstfpFitAudioRegionFrame

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfitaudioregionframe) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpfitaudioregionframe) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfitaudioregionframe)

**Cuándo usarla**　Relacionar la posición de reproducción de una región fit con el cursor de la forma de onda.

**Qué se obtiene**　Leer el fotograma exacto como fracción y consultar la política de tono guardada.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Fotograma exacto de origen de una región fit con audio enlazado en un Source Tick guardado.

~~~python
OstfpFitAudioRegionFrame
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `region_id: str` | — |
| `channel_id: str` | — |
| `document_path: str` | — |
| `source_asset_id: str` | — |
| `source_tick: int` | — |
| `source_frame: OstfpFrameFraction` | — |
| `pitch_policy: Literal['followRate', 'preserve']` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1814) · [Contrato de la operación](../../API_REFERENCE.md#read-the-source-frame-of-a-fit-audio-region)

## OstfpFitPhase

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfitphase) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpfitphase) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfitphase)

**Cuándo usarla**　Localiza el punto de lectura al empezar a reproducir dentro de una región de audio.

**Qué se obtiene**　Consulta las fases inicial y final y las fracciones de frame para decidir el redondeo y cómo tratar el final del recurso.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpFitPhase
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `denominator: str` | — |
| `start_numerator: str` | — |
| `end_numerator: str` | — |
| `mode: Literal['fit']` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L344)

## OstfpFixedVisitEvents

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfixedvisitevents) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpfixedvisitevents) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfixedvisitevents)

**Cuándo usarla**　Programa notas y eventos MIDI que cruzan límites de Visits finitas.

**Qué se obtiene**　Relaciona el inicio y fin de notas y los eventos discretos de la Visit con las pistas, clips y notas originales.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpFixedVisitEvents
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `gates: tuple[OstfpFixedVisitGate, ...]` | — |
| `midi_events: tuple[OstfpFixedVisitMidiEvent, ...]` | — |
| `unsupported_track_ids: tuple[str, ...]` | — |
| `midi_entry_warnings: tuple[OstfpMidiEntryWarning, ...]` | — |
| `midi_entry_order: tuple[OstfpMidiEntryOrder, ...]` | — |
| `midi_entry_state: tuple[OstfpMidiEntryState, ...]` | — |
| `midi_entry_programs: tuple[OstfpMidiEntryProgram, ...]` | — |
| `clip_choice_dependency_diagnostics: tuple[CoreTakeGroupDiagnostic, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L558)

## OstfpFixedVisitGate

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfixedvisitgate) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpfixedvisitgate) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfixedvisitgate)

**Cuándo usarla**　Programa notas y eventos MIDI que cruzan límites de Visits finitas.

**Qué se obtiene**　Relaciona el inicio y fin de notas y los eventos discretos de la Visit con las pistas, clips y notas originales.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpFixedVisitGate
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `note_id: str` | — |
| `source_attack_tick: int` | — |
| `source_release_tick: int` | — |
| `onset: bool` | — |
| `cut: bool` | — |
| `conditional: bool` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L495)

## OstfpFixedVisitMidiEvent

[EN](../../../../en/sdk/reference/python/archive.md#ostfpfixedvisitmidievent) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpfixedvisitmidievent) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpfixedvisitmidievent)

**Cuándo usarla**　Programa notas y eventos MIDI que cruzan límites de Visits finitas.

**Qué se obtiene**　Relaciona el inicio y fin de notas y los eventos discretos de la Visit con las pistas, clips y notas originales.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpFixedVisitMidiEvent
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `event_id: str` | — |
| `target_note_id: str \| None` | — |
| `status: Literal['untargeted', 'target-not-active', 'conditional-target', 'target-active']` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L507)

## OstfpFrameFraction

[EN](../../../../en/sdk/reference/python/archive.md#ostfpframefraction) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpframefraction) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpframefraction)

**Cuándo usarla**　Localiza el punto de lectura al empezar a reproducir dentro de una región de audio.

**Qué se obtiene**　Consulta las fases inicial y final y las fracciones de frame para decidir el redondeo y cómo tratar el final del recurso.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpFrameFraction
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `numerator: str` | — |
| `denominator: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L305)

## OstfpInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpinspection)

**Cuándo usarla**　Explora la partitura y los recursos de un proyecto.

**Qué se obtiene**　Abre el proyecto con la operación de su versión para examinar partitura, miembros y referencias conservando los bytes originales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `stored_renderers: OstfpStoredRenderersInspection \| None` | — |
| `playback: OstfpPlaybackInspection \| None` | — |
| `production_routing: OstfpProductionRoutingInspection \| None` | — |
| `portable_device_dependencies: tuple[OstfpPortableDeviceInspection, ...]` | — |
| `original: ByteSequence` | — |
| `score: CoreInspection` | — |
| `score_path: str` | — |
| `member_paths: tuple[str, ...]` | — |
| `opaque_document_paths: tuple[str, ...]` | — |
| `required_opaque_document_paths: tuple[str, ...]` | — |
| `unresolved_external_asset_ids: tuple[str, ...]` | — |
| `unbound_resources: tuple[UnboundOstfpResource, ...]` | — |
| `resource_uses: tuple[OstfpResourceUseInspection, ...]` | — |
| `dsp_graph_ids: tuple[str, ...]` | — |
| `scope: str` | — |
| `history: NativeHistoryValidation \| None` | — |
| `resolve_external_asset(self, asset_id: str) -> ByteSequence` | Devuelve la copia verificada del recurso externo del Manifest que entregó el host. |
| `inspect_prepared_session_route(self) -> dict[str, object] \| None` | Verificar las condiciones de inicio y los caminos de juego almacenados en la sesión preparada. Devolver el ancho de snapshot verificado y finalizar la ruta de puntuación, si está presente. |
| `inspect_performance_plan_route(self, plan_id: str) -> dict[str, object]` | Siga un plan de juego limitado y vea cuáles son las zonas de la puntuación que se jugarán en qué orden. Inspecciona la ruta final del miembro de los resultados verificados. |
| `inspect_production_device_chain(self, channel_id: str) -> tuple[OstfpProductionDeviceSlot, ...]` | Obtener el espacio de la herramienta del canal y el estado almacenado en orden de configuración. Lea los slots salvos y el estado local opaco en orden de canal. |
| `inspect_production_sidechain(self, connection_id: str) -> OstfpProductionSidechain` | Lee el origen, destino y controles guardados de una conexión de cadena lateral. |
| `inspect_fit_audio_region_frame(self, region_id: str, source_tick: int, max_checks: int) -> 'OstfpFitAudioRegionFrame'` | Leer la posición exacta de origen y la política de tono de una región fit en el Source Tick solicitado. Leer el fotograma exacto de origen de una región fit enlazada en un Source Tick dentro de su intervalo. |
| `inspect_plan_source_ticks(self, plan_id: str, output_frames: Sequence[int], sample_rate_hz: int, max_checks: int) -> tuple['OstfpPlanSourceTick', ...]` | Asignar los fotogramas de salida de un Plan finito a su Visit y Source Tick original. Asignar fotogramas desde el inicio de un Plan finito ordenado a los Source Ticks de origen exactos. |
| `inspect_fit_audio_region_frames(self, region_id: str, source_ticks: Sequence[int \| tuple[int, int] \| OstfpFrameFraction], max_checks: int) -> tuple[OstfpFrameFraction, ...]` | Solicitar Source Ticks enteros o fraccionarios juntos y obtener los fotogramas de la región fit en el orden de entrada. Convertir Source Ticks enteros o racionales en orden con una única búsqueda de la región enlazada. |
| `inspect_native_audio_region_frames(self, region_id: str, source_ticks: Sequence[int \| tuple[int, int] \| OstfpFrameFraction], max_checks: int) -> tuple[OstfpFrameFraction \| None, ...]` | Mapea los Source Ticks al recorte nativo y devuelve None para las posiciones sin trama de origen. |
| `inspect_native_audio_region_placement(self, region_id: str, max_checks: int) -> 'OstfpNativeAudioRegionPlacement'` | Leer la posición exacta en ticks de origen y el recorte nativo vinculado. |
| `inspect_native_audio_region_placements(self, region_ids: Sequence[str], max_checks: int) -> tuple['OstfpNativeAudioRegionPlacement', ...]` | Leer varias posiciones nativas guardadas con un presupuesto de comprobación compartido. |
| `inspect_production_sidechains(self, device_id: str) -> tuple[OstfpProductionSidechain, ...]` | Leer las cadenas laterales guardadas de un dispositivo en el orden de Production. |
| `inspect_native_sidechain_binding(self, connection_id: str, port: OstfpNativeSidechainPort) -> OstfpNativeSidechainBindingStatus` | Compara una conexión guardada con un puerto de cadena lateral observado por un adaptador. |
| `inspect_audio_visit_override_diagnostics(self, max_checks: int, include_saved_selection: bool=False) -> tuple[OstfpAudioSelectionDiagnostic, ...]` | Visit muestra el problema de elección de voz que surge con otra especificación de take junto con el objeto. |
| `validate_visit_audio_model(self, plan_id: str, visit_id: str, max_checks: int, max_intervals: int) -> tuple[int, int]` | Verificar el modelo de voz dentro de Visit y obtener el número de zonas confirmadas y el final de Visit. Devolver el número de intervalos verificados y exclusivo Visit end Tick. |
| `inspect_visit_playback(self, plan_id: str, visit_id: str, visit_tick: int, max_checks: int) -> OstfpVisitPlaybackInspection` | Consulte las opciones de la localización de la carcasa en Visit y el estado de Production. Combinar una decisión de visita final con el estado de producción en un Tick relativo a la visita. |
| `inspect_playback_at(self, source_tick: int) -> OstfpPlaybackAtInspection` | Con el marcador indicado en la puntuación, verás los materiales y la preparación necesarios para la reproducción. Reporta los requisitos de reproducción limitados en una fuente original Tick. |
| `inspect_production_automation(self, source_tick: int) -> tuple[OstfpAutomationValue, ...]` | En el marcador indicado sobre la puntuación, se evalúa el valor de la línea automática almacenada. Evaluar las líneas de automatización autorizadas en una fuente original Tick. |
| `inspect_live_audio_comp(self, group_id: str, *, manual_comp_id: object=_ABSENT, launch_index: object=_ABSENT, unit_draw: object=_ABSENT) -> OstfpLiveAudioInspection` | Verificar el Comp seleccionado en condiciones de inicio en vivo y mantener las opciones almacenadas. Inspeccionar un lanzamiento gratuito sin actualizar el transporte o la selección salgada. |
| `inspect_audio_visit(self, plan_id: str, visit_id: str, max_checks: int) -> OstfpAudioVisitInspection` | En esta visita de reproducción repetida, veremos cuáles son las zonas sonoras de la compa que utilizamos. Inspectar las flechas de fuente finite-Visit sin mutar la selección salvada. |
| `read_member(self, path: str) -> ByteSequence` | Lea los archivos dentro del paquete en el paso especificado. |
| `resolve_resource(self, document_path: str, resource_kind: str, resource_id: str) -> ByteSequence` | Identificar y utilizar los activos que se refieren a los documentos. |

**Usado por** [assess_ostfp_native_restore](archive.md#assess_ostfp_native_restore) · [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance) · [inspect_draft_history_project](migrate.md#inspect_draft_history_project) · [inspect_draft_history_snapshot](migrate.md#inspect_draft_history_snapshot) · [inspect_edition_generation_context](generation.md#inspect_edition_generation_context)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L629) · [Contrato de la operación](../../API_REFERENCE.md#open-a-score-or-project)

## OstfpInterchangeOriginal

[EN](../../../../en/sdk/reference/python/archive.md#ostfpinterchangeoriginal) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpinterchangeoriginal) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpinterchangeoriginal)

**Cuándo usarla**　Recupera el archivo externo original conservado al importar.

**Qué se obtiene**　Obtén los bytes y la identidad de la fuente elegida en su formato original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpInterchangeOriginal
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `source_id: str` | — |
| `resource_id: str` | — |
| `media_type: str` | — |
| `output: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |

**Usado por** [extract_ostfp_interchange_original](archive.md#extract_ostfp_interchange_original)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3552)

## OstfpLimits

[EN](../../../../en/sdk/reference/python/archive.md#ostfplimits) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfplimits) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfplimits)

**Cuándo usarla**　Limita el consumo de memoria al abrir un proyecto grande.

**Qué se obtiene**　Fija límites adecuados para el tamaño del archivo, número de miembros y volumen descomprimido.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpLimits
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `max_archive_bytes: int` | — |
| `max_members: int` | — |
| `max_expanded_bytes: int` | — |

**Usado por** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_zip.py#L12) · [Contrato de la operación](../../API_REFERENCE.md#check-the-embedded-render-in-a-draft-freeze-project)

## OstfpLiveAudioInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpliveaudioinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpliveaudioinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpliveaudioinspection)

**Cuándo usarla**　Elige una toma durante la ejecución según la selección manual o el orden de activación.

**Qué se obtiene**　Indica las condiciones de selección en vivo y consulta el montaje, la región elegida y los motivos de cualquier alternativa.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpLiveAudioInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `group_id: str` | — |
| `comp_id: str \| None` | — |
| `source: _LiveAudioSource` | — |
| `fallback_reason: _LiveAudioFallback \| None` | — |
| `region_ids: tuple[str, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L391)

## OstfpManifestAssetStructureInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmanifestassetstructureinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpmanifestassetstructureinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmanifestassetstructureinspection)

**Cuándo usarla**　Detecta errores en listas de recursos y vínculos antes de cargarlos.

**Qué se obtiene**　Localiza errores estructurales en las entradas de recursos y vínculos del Manifest.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpManifestAssetStructureInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `manifest: ByteSequence` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**Usado por** [validate_ostfp_manifest_asset_structure](archive.md#validate_ostfp_manifest_asset_structure)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3586)

## OstfpManifestStructureInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmanifeststructureinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpmanifeststructureinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmanifeststructureinspection)

**Cuándo usarla**　Valida el documento Manifest por separado.

**Qué se obtiene**　Localiza problemas estructurales del Manifest por separado de la validación del paquete.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpManifestStructureInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `manifest: ByteSequence` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**Usado por** [validate_ostfp_manifest_structure](archive.md#validate_ostfp_manifest_structure)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3604)

## OstfpMidiEntryOrder

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmidientryorder) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpmidientryorder) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmidientryorder)

**Cuándo usarla**　Determina el estado MIDI al saltar a un punto de la canción.

**Qué se obtiene**　Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpMidiEntryOrder
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `event: OstfpMidiEntryWarning` | — |
| `controller: int \| None` | — |
| `order: int` | — |
| `order_status: Literal['unique-key', 'tied-key', 'unresolved-route']` | — |
| `value: int \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L530)

## OstfpMidiEntryProgram

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmidientryprogram) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpmidientryprogram) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmidientryprogram)

**Cuándo usarla**　Determina el estado MIDI al saltar a un punto de la canción.

**Qué se obtiene**　Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpMidiEntryProgram
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `program: OstfpMidiEntryOrder` | — |
| `bank_msb: int \| None` | — |
| `bank_lsb: int \| None` | — |
| `status: Literal['explicit', 'missing-bank', 'ambiguous-order']` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L550)

## OstfpMidiEntryState

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmidientrystate) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpmidientrystate) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmidientrystate)

**Cuándo usarla**　Determina el estado MIDI al saltar a un punto de la canción.

**Qué se obtiene**　Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpMidiEntryState
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `bus_id: str` | — |
| `channel: int` | — |
| `event_type: Literal['controlChange', 'programChange', 'pitchBend']` | — |
| `controller: int \| None` | — |
| `source_entry_tick: int` | — |
| `value: int \| None` | — |
| `status: Literal['explicit', 'tied-key']` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L539)

## OstfpMidiEntryWarning

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmidientrywarning) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpmidientrywarning) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmidientrywarning)

**Cuándo usarla**　Determina el estado MIDI al saltar a un punto de la canción.

**Qué se obtiene**　Consulta el orden de eventos, banco, programa, valores heredados e incertidumbres en el punto de entrada.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpMidiEntryWarning
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `event_id: str` | — |
| `event_type: Literal['controlChange', 'programChange', 'pitchBend']` | — |
| `channel: int \| None` | — |
| `source_event_tick: int` | — |
| `source_entry_tick: int` | — |
| `bus_id: str \| None` | — |
| `bus_status: Literal['resolved', 'undeclared', 'missing', 'ambiguous']` | — |
| `effective_channel: int \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L516)

## OstfpMigrationSource

[EN](../../../../en/sdk/reference/python/archive.md#ostfpmigrationsource) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpmigrationsource) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpmigrationsource)

**Cuándo usarla**　Evalúa un proyecto antiguo antes de migrarlo.

**Qué se obtiene**　Examina el original, las versiones de partitura y paquete, los documentos, los recursos y los impedimentos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpMigrationSource
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `archive_identity: ArtifactIdentity` | — |
| `package_version: str` | — |
| `score_version: str` | — |
| `member_paths: tuple[str, ...]` | — |
| `profiles: tuple[MigrationProfileDeclaration, ...]` | — |
| `assets: tuple[MigrationAssetDeclaration, ...]` | — |
| `inventory_status: str` | — |
| `package_diagnostic: Diagnostic \| None` | — |
| `inspection: OstfpInspection \| None` | — |
| `blockers: tuple[MigrationBlocker, ...]` | — |
| `special_track_diagnostic: Diagnostic \| None` | — |

**Usado por** [inspect_ostfp_migration_source](archive.md#inspect_ostfp_migration_source) · [plan_native_ostfp_migration](migrate.md#plan_native_ostfp_migration)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5261)

## OstfpNativeAudioRegionPlacement

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativeaudioregionplacement) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativeaudioregionplacement) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativeaudioregionplacement)

**Cuándo usarla**　Colocar una región guardada con su audio original y tiempo exacto.

**Qué se obtiene**　Leer el audio referenciado, el intervalo de recorte, la frecuencia de muestreo y las posiciones exactas de inicio y fin.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Posiciones exactas de una región de audio nativa guardada y su recorte de origen vinculado.

~~~python
OstfpNativeAudioRegionPlacement
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `region_id: str` | — |
| `channel_id: str` | — |
| `document_path: str` | — |
| `source_asset_id: str` | — |
| `sample_rate_hz: int` | — |
| `source_start_frame: int` | — |
| `source_frame_count: int` | — |
| `start: CoreSourceFramePosition` | — |
| `end: CoreSourceFramePosition` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1827) · [Contrato de la operación](../../API_REFERENCE.md#read-a-saved-native-audio-region-placement)

## OstfpNativePhase

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativephase) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativephase) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativephase)

**Cuándo usarla**　Localiza el punto de lectura al empezar a reproducir dentro de una región de audio.

**Qué se obtiene**　Consulta las fases inicial y final y las fracciones de frame para decidir el redondeo y cómo tratar el final del recurso.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpNativePhase
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `source_start_frame: int` | — |
| `source_frame_count: int` | — |
| `status: Literal['integrated', 'missing-sample-rate', 'invalid-tempo-map', 'missing-tempo', 'precision-limit']` | — |
| `start: OstfpFrameFraction \| None` | — |
| `end: OstfpFrameFraction \| None` | — |
| `exhaustion: Literal['exhausted-at-entry', 'reaches-window-end', 'within-window'] \| None` | — |
| `mode: Literal['native']` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L333)

## OstfpNativeSidechainBindingStatus

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativesidechainbindingstatus) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativesidechainbindingstatus) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativesidechainbindingstatus)

**Cuándo usarla**　Comprobar si una cadena lateral guardada coincide con un puerto observado por el anfitrión.

**Qué se obtiene**　Compara la identidad del dispositivo y del plug-in, el ID del puerto y el número de canales para distinguir la causa de una discrepancia.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpNativeSidechainBindingStatus = Literal['device-mismatch', 'port-mismatch', 'width-mismatch', 'disabled', 'matched']
~~~

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L590)

## OstfpNativeSidechainPort

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativesidechainport) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativesidechainport) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativesidechainport)

**Cuándo usarla**　Comprobar si una cadena lateral guardada coincide con un puerto observado por el anfitrión.

**Qué se obtiene**　Compara la identidad del dispositivo y del plug-in, el ID del puerto y el número de canales para distinguir la causa de una discrepancia.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Una entrada de cadena lateral observada por un adaptador de anfitrión en un dispositivo cargado.

~~~python
OstfpNativeSidechainPort
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `device_id: str` | — |
| `format: Literal['clap', 'vst3', 'au']` | — |
| `plugin_id: str` | — |
| `port_id: str` | — |
| `channels: int` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L580) · [Contrato de la operación](../../API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input)

## OstfpNativeStateInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpnativestateinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpnativestateinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpnativestateinspection)

**Cuándo usarla**　Busca el recurso necesario para restaurar el estado guardado de un complemento.

**Qué se obtiene**　Relaciona el recurso de estado con el dispositivo y comprueba su disponibilidad antes de entregarlo al anfitrión.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpNativeStateInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `device_id: str` | — |
| `asset_id: str` | — |
| `required_by_saved_selection: bool` | — |
| `status: _StoredAssetStatus \| Literal['missing-plugin']` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L261)

## OstfpPlanSourceTick

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplansourcetick) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplansourcetick) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplansourcetick)

**Cuándo usarla**　Encontrar el origen de un fotograma de salida en una repetición o salto.

**Qué se obtiene**　Identificar la Visit y el segmento y obtener el Source Tick original sin redondeo.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Source Tick original de un fotograma de salida en un Plan finito ordenado.

~~~python
OstfpPlanSourceTick
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `output_frame: int` | — |
| `visit_id: str` | — |
| `segment_index: int` | — |
| `source_tick: OstfpFrameFraction` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1804) · [Contrato de la operación](../../API_REFERENCE.md#map-plan-output-frames-to-source-positions)

## OstfpPlaybackAtInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackatinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackatinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackatinspection)

**Cuándo usarla**　Muestra las regiones candidatas y el estado de silencio en un tick concreto.

**Qué se obtiene**　Sigue la selección y las rutas para determinar qué regiones y canales pueden sonar.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpPlaybackAtInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `routing: OstfpPlaybackRoutingAt` | — |
| `source_tick: int` | — |
| `regions: tuple[OstfpPlaybackAtRegion, ...]` | — |
| `device_states: tuple[OstfpPlaybackDeviceState, ...]` | — |
| `portable_devices: tuple[OstfpPortableDeviceInspection, ...]` | — |
| `native_state_requirements: tuple[OstfpPlaybackNativeState, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L467)

## OstfpPlaybackAtRegion

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackatregion) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackatregion) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackatregion)

**Cuándo usarla**　Muestra las regiones candidatas y el estado de silencio en un tick concreto.

**Qué se obtiene**　Sigue la selección y las rutas para determinar qué regiones y canales pueden sonar.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpPlaybackAtRegion
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `channel_id: str` | — |
| `asset_id: str` | — |
| `selection: _AudioRegionSelection` | — |
| `region_muted: bool` | — |
| `channel_muted: bool \| None` | — |
| `status: _AudioRegionStatus` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L413)

## OstfpPlaybackDeviceState

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackdevicestate) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackdevicestate) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackdevicestate)

**Cuándo usarla**　Muestra el orden y el estado guardados de los efectos de la mesa de mezclas.

**Qué se obtiene**　Consulta los dispositivos activos o en bypass y el complemento y estado declarados para cada ranura.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpPlaybackDeviceState
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `device_id: str` | — |
| `enabled: bool` | — |
| `bypass: bool` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L424)

## OstfpPlaybackInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackinspection)

**Cuándo usarla**　Enumera el recurso de audio seleccionado para cada región de la canción.

**Qué se obtiene**　Usa las selecciones guardadas y los problemas detectados para identificar regiones reproducibles.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpPlaybackInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `regions: tuple[OstfpPlaybackRegionInspection, ...]` | — |
| `selection_issues: tuple[str, ...]` | — |
| `selection_diagnostics: tuple[OstfpAudioSelectionDiagnostic, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L251)

## OstfpPlaybackNativeState

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybacknativestate) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybacknativestate) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybacknativestate)

**Cuándo usarla**　Busca el recurso necesario para restaurar el estado guardado de un complemento.

**Qué se obtiene**　Relaciona el recurso de estado con el dispositivo y comprueba su disponibilidad antes de entregarlo al anfitrión.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpPlaybackNativeState
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `device_id: str` | — |
| `asset_id: str` | — |
| `status: _StoredAssetStatus \| Literal['missing-plugin']` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L431)

## OstfpPlaybackRegionInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackregioninspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackregioninspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackregioninspection)

**Cuándo usarla**　Enumera el recurso de audio seleccionado para cada región de la canción.

**Qué se obtiene**　Usa las selecciones guardadas y los problemas detectados para identificar regiones reproducibles.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpPlaybackRegionInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `channel_id: str` | — |
| `source_asset_id: str` | — |
| `selection: _AudioRegionSelection` | — |
| `status: _AudioRegionStatus` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L210)

## OstfpPlaybackRouteAt

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackrouteat) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackrouteat) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackrouteat)

**Cuándo usarla**　Sigue la ruta de audio de un canal hasta la salida principal.

**Qué se obtiene**　Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpPlaybackRouteAt
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `kind: Literal['output', 'send', 'sidechain']` | — |
| `source_channel_id: str` | — |
| `target_channel_id: str` | — |
| `enabled: bool` | — |
| `id: str \| None` | — |
| `gate: _PlaybackRouteGate` | — |
| `tap_point: Literal['preFader', 'postFader'] \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L441)

## OstfpPlaybackRoutingAt

[EN](../../../../en/sdk/reference/python/archive.md#ostfpplaybackroutingat) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpplaybackroutingat) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpplaybackroutingat)

**Cuándo usarla**　Sigue la ruta de audio de un canal hasta la salida principal.

**Qué se obtiene**　Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpPlaybackRoutingAt
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `edges: tuple[OstfpPlaybackRouteAt, ...]` | — |
| `master_path_channel_ids: tuple[str, ...] \| None` | — |
| `solo: OstfpSoloInspection \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L460)

## OstfpPortableDeviceInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpportabledeviceinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpportabledeviceinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpportabledeviceinspection)

**Cuándo usarla**　Examina el grafo y las conexiones necesarios para ejecutar un dispositivo con Portable DSP.

**Qué se obtiene**　Identifica nodos de salida, recursos referenciados y cadenas laterales necesarias para preparar la ejecución.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

~~~python
OstfpPortableDeviceInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `routing: OstfpPortableRoutingInspection \| None` | — |
| `device_id: str` | — |
| `enabled: bool` | — |
| `bypass: bool` | — |
| `graph_id: str \| None` | — |
| `status: Literal['disabled', 'missing-graph', 'role-mismatch', 'missing-production-pin', 'invalid-connections', 'instantaneous-cycle', 'mapped']` | — |
| `output_node_ids: tuple[str, ...]` | — |
| `resource_uses: tuple[OstfpResourceUseInspection, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L169)

## OstfpPortableRoutingInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpportableroutinginspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpportableroutinginspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpportableroutinginspection)

**Cuándo usarla**　Examina el grafo y las conexiones necesarios para ejecutar un dispositivo con Portable DSP.

**Qué se obtiene**　Identifica nodos de salida, recursos referenciados y cadenas laterales necesarias para preparar la ejecución.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

~~~python
OstfpPortableRoutingInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `channel_id: str \| None` | — |
| `slot_status: Literal['missing-slot', 'ambiguous-slot', 'slot-width-mismatch', 'mapped']` | — |
| `sidechains: tuple[OstfpSidechainInspection, ...]` | — |
| `missing_required_sidechain_port_ids: tuple[str, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L161)

## OstfpPrefixInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpprefixinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpprefixinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpprefixinspection)

**Cuándo usarla**　Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.

**Qué se obtiene**　Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpPrefixInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `scope: str` | — |

**Usado por** [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_ostfp.py#L13)

## OstfpProductionDeviceSlot

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductiondeviceslot) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductiondeviceslot) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductiondeviceslot)

**Cuándo usarla**　Muestra el orden y el estado guardados de los efectos de la mesa de mezclas.

**Qué se obtiene**　Consulta los dispositivos activos o en bypass y el complemento y estado declarados para cada ranura.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpProductionDeviceSlot
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `device_id: str` | — |
| `role: str` | — |
| `enabled: bool` | — |
| `bypass: bool` | — |
| `on_unavailable: Literal['reportAndPreserve', 'preserveAndBypass', 'preserveAndSilence'] \| None` | — |
| `plugin: Mapping[str, object] \| None` | — |
| `state: OstfpNativeStateInspection \| None` | — |
| `state_bytes: ByteSequence \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L613)

## OstfpProductionHostExtension

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionhostextension) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionhostextension) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionhostextension)

**Cuándo usarla**　Entrega los datos de una extensión del anfitrión a un adaptador compatible.

**Qué se obtiene**　Identifica los datos de la extensión y su documento. El adaptador interpreta el formato interno.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpProductionHostExtension
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `document_path: str` | — |
| `production: ByteSequence` | — |
| `original: ByteSequence` | — |
| `data: object` | — |
| `inspection_scope: str` | — |

**Usado por** [inspect_ostfp_production_host_extension](archive.md#inspect_ostfp_production_host_extension)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6877)

## OstfpProductionRoute

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionroute) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionroute) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionroute)

**Cuándo usarla**　Sigue la ruta de audio de un canal hasta la salida principal.

**Qué se obtiene**　Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpProductionRoute
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `kind: Literal['output', 'send', 'sidechain']` | — |
| `source_channel_id: str` | — |
| `target_channel_id: str` | — |
| `enabled: bool` | — |
| `id: str \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L181)

## OstfpProductionRoutingInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionroutinginspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionroutinginspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionroutinginspection)

**Cuándo usarla**　Sigue la ruta de audio de un canal hasta la salida principal.

**Qué se obtiene**　Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpProductionRoutingInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `edges: tuple[OstfpProductionRoute, ...]` | — |
| `issues: tuple[OstfpProductionRoutingIssue, ...]` | — |
| `cycle_status: Literal['detected', 'indeterminate', 'not-detected']` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L196)

## OstfpProductionRoutingIssue

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionroutingissue) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionroutingissue) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionroutingissue)

**Cuándo usarla**　Sigue la ruta de audio de un canal hasta la salida principal.

**Qué se obtiene**　Sigue las conexiones de entrada y salida para localizar rutas ausentes y otros problemas detectados.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpProductionRoutingIssue
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `path: str` | — |
| `code: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L190)

## OstfpProductionSidechain

[EN](../../../../en/sdk/reference/python/archive.md#ostfpproductionsidechain) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpproductionsidechain) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpproductionsidechain)

**Cuándo usarla**　Leer el origen, la ganancia y el panorama de la cadena lateral.

**Qué se obtiene**　El ID de conexión permite leer el canal y panorama de origen, el dispositivo y puerto de destino, la ganancia, la toma y los controles de silencio.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Conexión guardada, destino y controles de origen en un grafo de Production resuelto.

~~~python
OstfpProductionSidechain
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `source_channel_id: str` | — |
| `source_channels: int` | — |
| `source_gain_db: float` | — |
| `source_muted: bool` | — |
| `target_channel_id: str` | — |
| `target_device_id: str` | — |
| `target_port_id: str` | — |
| `tap_point: Literal['preFader', 'postFader']` | — |
| `follow_mute: bool` | — |
| `gain_db: float` | — |
| `enabled: bool` | — |
| `source_pan: float \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L594) · [Contrato de la operación](../../API_REFERENCE.md#read-saved-sidechain-controls)

## OstfpRenderAlternativeInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfprenderalternativeinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfprenderalternativeinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfprenderalternativeinspection)

**Cuándo usarla**　Busca audio de respaldo cuando un complemento no esté disponible.

**Qué se obtiene**　Identifica el dispositivo o región asociados al recurso y consulta su disponibilidad.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpRenderAlternativeInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `device_id: str` | — |
| `graph_id: str` | — |
| `asset_id: str` | — |
| `asset_status: _StoredAssetStatus` | — |
| `region_ids: tuple[str, ...]` | — |
| `saved_region_ids: tuple[str, ...]` | — |
| `issues: tuple[str, ...]` | — |
| `relationship: Literal['unassessed', 'approximation'] \| None` | — |
| `basis: Literal['author-declaration', 'authored-fixture'] \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L269)

## OstfpResourceMetadataIssue

[EN](../../../../en/sdk/reference/python/archive.md#ostfpresourcemetadataissue) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpresourcemetadataissue) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpresourcemetadataissue)

**Cuándo usarla**　Averigua por qué no se puede usar un recurso referenciado por un grafo o documento auxiliar.

**Qué se obtiene**　Sigue el origen, el destino, el estado de resolución y los problemas de metadatos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpResourceMetadataIssue = Literal['coefficient-byte-length', 'sample-rate', 'audio-channels', 'source-frame-range', 'sample-loop-range']
~~~

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L130)

## OstfpResourceStructureInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpresourcestructureinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpresourcestructureinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpresourcestructureinspection)

**Cuándo usarla**　Examina las entradas de recursos de partituras y documentos DSP en conjunto.

**Qué se obtiene**　Obtén los problemas estructurales agrupados por documento compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpResourceStructureInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `project: OstfpInspection` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**Usado por** [validate_ostfp_resource_structure](archive.md#validate_ostfp_resource_structure)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3654)

## OstfpResourceUseInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpresourceuseinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpresourceuseinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpresourceuseinspection)

**Cuándo usarla**　Averigua por qué no se puede usar un recurso referenciado por un grafo o documento auxiliar.

**Qué se obtiene**　Sigue el origen, el destino, el estado de resolución y los problemas de metadatos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpResourceUseInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `dsp_graph_id: str \| None` | — |
| `metadata_issues: tuple[OstfpResourceMetadataIssue, ...]` | — |
| `document_path: str` | — |
| `source_pointer: str` | — |
| `target_document_path: str \| None` | — |
| `resource_kind: str` | — |
| `resource_id: str` | — |
| `status: Literal['bound', 'unbound', 'undeclared', 'wrong-kind', 'missing-production', 'missing-production-pin']` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L134)

## OstfpScoreSubtitleEditPreview

[EN](../../../../en/sdk/reference/python/archive.md#ostfpscoresubtitleeditpreview) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpscoresubtitleeditpreview) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpscoresubtitleeditpreview)

**Cuándo usarla**　Revisa la sustitución de un subtítulo existente.

**Qué se obtiene**　Compara el original con la vista previa del nuevo subtítulo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Previsión para un Subtitle de puntuación.

~~~python
OstfpScoreSubtitleEditPreview
~~~

**Usado por** [preview_ostfp_score_subtitle_edit](archive.md#preview_ostfp_score_subtitle_edit)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5427)

## OstfpScoreSubtitlePresenceEditPreview

[EN](../../../../en/sdk/reference/python/archive.md#ostfpscoresubtitlepresenceeditpreview) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpscoresubtitlepresenceeditpreview) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpscoresubtitlepresenceeditpreview)

**Cuándo usarla**　Revisa cómo quedaría la partitura al añadir o quitar el subtítulo.

**Qué se obtiene**　Compara el campo antes y después del cambio propuesto.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Previsión para añadir o eliminar el subtitulo de los resultados.

~~~python
OstfpScoreSubtitlePresenceEditPreview
~~~

**Usado por** [preview_ostfp_score_subtitle_addition](archive.md#preview_ostfp_score_subtitle_addition) · [preview_ostfp_score_subtitle_removal](archive.md#preview_ostfp_score_subtitle_removal)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5432)

## OstfpScoreTitleEditPreview

[EN](../../../../en/sdk/reference/python/archive.md#ostfpscoretitleeditpreview) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpscoretitleeditpreview) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpscoretitleeditpreview)

**Cuándo usarla**　Revisa un cambio de título antes de confirmarlo.

**Qué se obtiene**　Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Previsión para una sustitución de título de puntuación.

~~~python
OstfpScoreTitleEditPreview
~~~

**Usado por** [preview_ostfp_score_title_edit](archive.md#preview_ostfp_score_title_edit)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5422)

## OstfpScoreTitleImpact

[EN](../../../../en/sdk/reference/python/archive.md#ostfpscoretitleimpact) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpscoretitleimpact) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpscoretitleimpact)

**Cuándo usarla**　Revisa un cambio de título antes de confirmarlo.

**Qué se obtiene**　Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpScoreTitleImpact
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `document_path: str` | — |
| `pointer: str` | — |
| `target_path: str` | — |
| `kind: Literal['score-digest', 'companion-digest', 'production-digest']` | — |
| `current_sha256: str` | — |
| `resulting_sha256: str \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5398)

## OstfpSidechainInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpsidechaininspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpsidechaininspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpsidechaininspection)

**Cuándo usarla**　Comprueba qué rutas de señal siguen activas con solo o cadena lateral.

**Qué se obtiene**　Examina los canales fuente seleccionados, las conexiones de cadena lateral y su estado de activación.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpSidechainInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `source_channel_id: str` | — |
| `target_port_id: str` | — |
| `enabled: bool` | — |
| `status: _SidechainStatus` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L152)

## OstfpSoloInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpsoloinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpsoloinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpsoloinspection)

**Cuándo usarla**　Comprueba qué rutas de señal siguen activas con solo o cadena lateral.

**Qué se obtiene**　Examina los canales fuente seleccionados, las conexiones de cadena lateral y su estado de activación.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpSoloInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `active: bool` | — |
| `selected_source_channel_ids: tuple[str, ...]` | — |
| `source_channel_ids_with_master_path: tuple[str, ...]` | — |
| `eligible_sidechain_ids: tuple[str, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L452)

## OstfpStoredRenderersInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpstoredrenderersinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpstoredrenderersinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpstoredrenderersinspection)

**Cuándo usarla**　Busca audio de respaldo cuando un complemento no esté disponible.

**Qué se obtiene**　Identifica el dispositivo o región asociados al recurso y consulta su disponibilidad.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

~~~python
OstfpStoredRenderersInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `native_states: tuple[OstfpNativeStateInspection, ...]` | — |
| `alternatives: tuple[OstfpRenderAlternativeInspection, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L283)

## OstfpValidationReport

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvalidationreport) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpvalidationreport) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvalidationreport)

**Cuándo usarla**　Explica en qué paso falló la apertura de un proyecto.

**Qué se obtiene**　Consulta los diagnósticos para saber hasta dónde llegó la inspección del ZIP, Manifest y referencias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpValidationReport
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `stage: Literal['zip', 'manifest', 'members', 'resources', 'reproducibility-graph', 'take-groups', 'special-tracks', 'core-vocal-references', 'interchange', 'generation-context']` | — |
| `original: ByteSequence` | — |
| `manifest: ByteSequence \| None` | — |
| `project: OstfpInspection \| None` | — |
| `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]` | — |
| `error: Diagnostic \| None` | — |
| `unbound_evidence: tuple[UnboundOstfpResource, ...]` | — |
| `unbound_evidence_truncated: bool` | — |

**Usado por** [validate_ostfp](archive.md#validate_ostfp)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3683)

## OstfpVelocityEditReview

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvelocityeditreview) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpvelocityeditreview) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvelocityeditreview)

**Cuándo usarla**　Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete.

**Qué se obtiene**　Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
OstfpVelocityEditReview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `document_path: str` | — |
| `role: str` | — |
| `reasons: tuple[str, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6830)

## OstfpVelocityEditReviewError

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvelocityeditreviewerror) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpvelocityeditreviewerror) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvelocityeditreviewerror)

**Cuándo usarla**　Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete.

**Qué se obtiene**　Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
OstfpVelocityEditReviewError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, reviews: tuple[OstfpVelocityEditReview, ...])` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6836) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## OstfpVelocityEditScope

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvelocityeditscope) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpvelocityeditscope) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvelocityeditscope)

**Cuándo usarla**　Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete.

**Qué se obtiene**　Obtén la identidad del paquete y los documentos que requieren revisión, junto con el motivo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
OstfpVelocityEditScope
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `archive_identity: ArtifactIdentity` | — |
| `package_review_required: bool` | — |
| `reviews: tuple[OstfpVelocityEditReview, ...]` | — |

**Usado por** [inspect_ostfp_tools_edit_scope](archive.md#inspect_ostfp_tools_edit_scope) · [inspect_ostfp_velocity_edit_scope](archive.md#inspect_ostfp_velocity_edit_scope)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6843)

## OstfpVisitPlaybackInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvisitplaybackinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpvisitplaybackinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvisitplaybackinspection)

**Cuándo usarla**　Determina si cada pista suena al repetirse un compás.

**Qué se obtiene**　Examina la realización de la Visit, el estado de solo y la ruta a la salida principal en esa pasada.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpVisitPlaybackInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `fixed_events: OstfpFixedVisitEvents` | — |
| `score_tracks: tuple[OstfpVisitScoreTrackInspection, ...]` | — |
| `visit_tick: int` | — |
| `segment_index: int` | — |
| `visit: OstfpAudioVisitInspection` | — |
| `playback: OstfpPlaybackAtInspection` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L570)

## OstfpVisitScoreTrackInspection

[EN](../../../../en/sdk/reference/python/archive.md#ostfpvisitscoretrackinspection) · [JA](../../../../ja/sdk/reference/python/archive.md#ostfpvisitscoretrackinspection) · [ZH](../../../../zh/sdk/reference/python/archive.md#ostfpvisitscoretrackinspection)

**Cuándo usarla**　Determina si cada pista suena al repetirse un compás.

**Qué se obtiene**　Examina la realización de la Visit, el estado de solo y la ruta a la salida principal en esa pasada.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
OstfpVisitScoreTrackInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `track_id: str` | — |
| `channel_id: str \| None` | — |
| `enabled: bool` | — |
| `realization: _VisitRealization` | — |
| `realization_source: Literal['part', 'plan-default']` | — |
| `status: _VisitTrackStatus` | — |
| `solo_selected: bool \| None` | — |
| `master_path: bool \| None` | — |
| `playing_role: str \| None` | — |
| `playing_role_source: Literal['visit-part', 'direction', 'track'] \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L481)

## package_score

[EN](../../../../en/sdk/reference/python/archive.md#package_score) · [JA](../../../../ja/sdk/reference/python/archive.md#package_score) · [ZH](../../../../zh/sdk/reference/python/archive.md#package_score)

**Cuándo usarla**　Entrega una partitura suelta en formato de proyecto.

**Qué se obtiene**　Obtén un OSTFP releído que conserva la partitura original e incorpora un Manifest.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Crea y reabre un OSTFP solo sin reserializar su puntuación.

~~~python
package_score(source: bytes | bytearray, limits: OstfpLimits, project_id: str, title: str) -> OstfpInspection
~~~

**Llamada** `package_score(source, limits, project_id, title)`

**Devuelve** `OstfpInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3501) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Ejemplo de uso](../../../../../../examples/sdk/check-addressed-note-ump-route.py#L264)

## preflight_edition_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#preflight_edition_ostfp) · [JA](../../../../ja/sdk/reference/python/archive.md#preflight_edition_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#preflight_edition_ostfp)

**Cuándo usarla**　Consultar operaciones disponibles y verificaciones antes de abrir un OSTFP.

**Qué se obtiene**　Evaluar por separado la conservación, la lectura, la preescucha, la edición, el renderizado y la ejecución en tiempo real.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Evalúa la apertura y conservación exacta, con una comprobación previa opcional del hash del archivo revisado.

~~~python
preflight_edition_ostfp(source: bytes | bytearray, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None, include_score_overview: bool=False, expected_archive_sha256: str | None=None) -> dict[str, object]
~~~

**Llamada** `preflight_edition_ostfp(source, limits, external_assets=external_assets, include_score_overview=include_score_overview, expected_archive_sha256=expected_archive_sha256)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L111) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory) · [Ejemplo de uso](../../../../../../examples/sdk/assess-ostfp-clap-chain.py#L36)

## preview_ostfp_score_subtitle_addition

[EN](../../../../en/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_addition) · [JA](../../../../ja/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_addition) · [ZH](../../../../zh/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_addition)

**Cuándo usarla**　Revisa la adición de un subtítulo a una canción que no lo tiene.

**Qué se obtiene**　Obtén una vista previa que puedes contrastar con la identidad del original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Preview el impacto del paquete de la inserción de un subtitulo de puntuación ausente.

~~~python
preview_ostfp_score_subtitle_addition(source: bytes | bytearray, subtitle: str, limits: OstfpLimits) -> OstfpScoreSubtitlePresenceEditPreview
~~~

**Llamada** `preview_ostfp_score_subtitle_addition(source, subtitle, limits)`

**Devuelve** `OstfpScoreSubtitlePresenceEditPreview`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6521) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_subtitle_edit

[EN](../../../../en/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_edit) · [JA](../../../../ja/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_edit) · [ZH](../../../../zh/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_edit)

**Cuándo usarla**　Revisa la sustitución de un subtítulo existente.

**Qué se obtiene**　Compara el original con la vista previa del nuevo subtítulo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

El inventario digestiona los vínculos afectados por la sustitución de un subtitulo de puntuación existente.

~~~python
preview_ostfp_score_subtitle_edit(source: bytes | bytearray, subtitle: str, limits: OstfpLimits) -> OstfpScoreSubtitleEditPreview
~~~

**Llamada** `preview_ostfp_score_subtitle_edit(source, subtitle, limits)`

**Devuelve** `OstfpScoreSubtitleEditPreview`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6510) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_subtitle_removal

[EN](../../../../en/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_removal) · [JA](../../../../ja/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_removal) · [ZH](../../../../zh/sdk/reference/python/archive.md#preview_ostfp_score_subtitle_removal)

**Cuándo usarla**　Revisa cómo quedaría la partitura al añadir o quitar el subtítulo.

**Qué se obtiene**　Compara el campo antes y después del cambio propuesto.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Preview el impacto del paquete de la eliminación de un subtitulo de puntuación existente.

~~~python
preview_ostfp_score_subtitle_removal(source: bytes | bytearray, limits: OstfpLimits) -> OstfpScoreSubtitlePresenceEditPreview
~~~

**Llamada** `preview_ostfp_score_subtitle_removal(source, limits)`

**Devuelve** `OstfpScoreSubtitlePresenceEditPreview`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6532) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_title_edit

[EN](../../../../en/sdk/reference/python/archive.md#preview_ostfp_score_title_edit) · [JA](../../../../ja/sdk/reference/python/archive.md#preview_ostfp_score_title_edit) · [ZH](../../../../zh/sdk/reference/python/archive.md#preview_ostfp_score_title_edit)

**Cuándo usarla**　Revisa un cambio de título antes de confirmarlo.

**Qué se obtiene**　Compara los identificadores antes y después del cambio. En un paquete, comprueba también el efecto sobre los documentos relacionados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Inventario de los vínculos digestivos nativos verificados afectados por un título de puntuación.

~~~python
preview_ostfp_score_title_edit(source: bytes | bytearray, title: str, limits: OstfpLimits) -> OstfpScoreTitleEditPreview
~~~

**Llamada** `preview_ostfp_score_title_edit(source, title, limits)`

**Devuelve** `OstfpScoreTitleEditPreview`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6499) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1189)

## ProductionWaveEvidenceReview

[EN](../../../../en/sdk/reference/python/archive.md#productionwaveevidencereview) · [JA](../../../../ja/sdk/reference/python/archive.md#productionwaveevidencereview) · [ZH](../../../../zh/sdk/reference/python/archive.md#productionwaveevidencereview)

**Cuándo usarla**　Guardar en el historial el proyecto revisado antes de vincular un WAV.

**Qué se obtiene**　Indicar dónde guardar el historial y los nuevos ID de evidencia y recuperar la evidencia anterior desde el historial.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~python
ProductionWaveEvidenceReview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `history_id: str` | — |
| `history_path: str` | — |
| `new_ids: Mapping[str, str]` | — |
| `max_document_bytes: int` | — |

**Usado por** [bind_ostfp_production_wave](archive.md#bind_ostfp_production_wave) · [clear_ostfp_audio_visit_comp_selection](archive.md#clear_ostfp_audio_visit_comp_selection) · [stage_ostfp_audio_visit_comp_selection](archive.md#stage_ostfp_audio_visit_comp_selection) · [stage_ostfp_native_audio_region_crop](archive.md#stage_ostfp_native_audio_region_crop) · [stage_ostfp_native_audio_region_move](archive.md#stage_ostfp_native_audio_region_move)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L20) · [Contrato de la operación](../../API_REFERENCE.md#bind-the-original-production-wav)

## read_core_source_frame_positions

[EN](../../../../en/sdk/reference/python/archive.md#read_core_source_frame_positions) · [JA](../../../../ja/sdk/reference/python/archive.md#read_core_source_frame_positions) · [ZH](../../../../zh/sdk/reference/python/archive.md#read_core_source_frame_positions)

**Cuándo usarla**　Convertir eventos de la partitura con cambios de tempo en posiciones de audio.

**Qué se obtiene**　Integra los fotogramas a partir de los BPM originales y devuelve fracciones exactas y posiciones redondeadas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Convierte Source Ticks ordenados en fracciones exactas e índices de muestreo, con empates hacia el par.

~~~python
read_core_source_frame_positions(source: bytes | bytearray, source_ticks: Sequence[int], sample_rate_hz: int, max_input_bytes: int, max_checks: int) -> tuple[CoreSourceFramePosition, ...]
~~~

**Llamada** `read_core_source_frame_positions(source, source_ticks, sample_rate_hz, max_input_bytes, max_checks)`

**Devuelve** `tuple[CoreSourceFramePosition, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1841) · [Contrato de la operación](../../API_REFERENCE.md#map-saved-source-ticks-to-sample-frames) · [Ejemplo de uso](../../../../../../examples/sdk/check-addressed-note-mpe-route.py#L40)

## read_core_source_tick_positions

[EN](../../../../en/sdk/reference/python/archive.md#read_core_source_tick_positions) · [JA](../../../../ja/sdk/reference/python/archive.md#read_core_source_tick_positions) · [ZH](../../../../zh/sdk/reference/python/archive.md#read_core_source_tick_positions)

**Cuándo usarla**　Situar las notas WAV en el score desde el origen del audio.

**Qué se obtiene**　Convierte las posiciones de audio en fracciones reducidas de ticks de origen a través de cambios de tempo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Convierte marcos de audio en orden no decreciente a partir de un tick de origen explícito mediante el mapa de tempo escrito.

~~~python
read_core_source_tick_positions(source: bytes | bytearray, audio_frames: Sequence[int], sample_rate_hz: int, origin_source_tick: int, max_input_bytes: int, max_checks: int) -> tuple[CoreSourceTickPosition, ...]
~~~

**Llamada** `read_core_source_tick_positions(source, audio_frames, sample_rate_hz, origin_source_tick, max_input_bytes, max_checks)`

**Devuelve** `tuple[CoreSourceTickPosition, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L1880) · [Contrato de la operación](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map) · [Ejemplo de uso](../../../../../../examples/sdk/audio-analysis/analysis.py#L83)

## read_ostfp_document_bytes

[EN](../../../../en/sdk/reference/python/archive.md#read_ostfp_document_bytes) · [JA](../../../../ja/sdk/reference/python/archive.md#read_ostfp_document_bytes) · [ZH](../../../../zh/sdk/reference/python/archive.md#read_ostfp_document_bytes)

**Cuándo usarla**　Extrae una partitura o documento auxiliar tal como se guardó.

**Qué se obtiene**　Obtén sus bytes tras cotejar la ruta y la huella declaradas.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Lea uno de los resultados o compañeros únicamente declarados por su camino y digestión exactos almacenados.

~~~python
read_ostfp_document_bytes(source: bytes | bytearray, limits: OstfpLimits, path: str) -> OstfpDocumentBytes
~~~

**Llamada** `read_ostfp_document_bytes(source, limits, path)`

**Devuelve** `OstfpDocumentBytes`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5302) · [Contrato de la operación](../../API_REFERENCE.md#read-a-declared-ostfp-document) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L201)

## remove_candidate_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#remove_candidate_production_host_extension) · [JA](../../../../ja/sdk/reference/python/archive.md#remove_candidate_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#remove_candidate_production_host_extension)

**Cuándo usarla**　Elimina del proyecto una extensión concreta del anfitrión.

**Qué se obtiene**　Obtén el paquete sin la extensión identificada de forma inequívoca.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Remover una extensión de host únicamente identificada de la Producción candidato.

~~~python
remove_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str) -> ByteSequence
~~~

**Llamada** `remove_candidate_production_host_extension(source, expected, limits, namespace, version)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7173) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1729)

## remove_ostfp_device_automation_point

[EN](../../../../en/sdk/reference/python/archive.md#remove_ostfp_device_automation_point) · [JA](../../../../ja/sdk/reference/python/archive.md#remove_ostfp_device_automation_point) · [ZH](../../../../zh/sdk/reference/python/archive.md#remove_ostfp_device_automation_point)

**Cuándo usarla**　Elimina un punto de automatización escalonada de un dispositivo.

**Qué se obtiene**　Devuelve un OSTFP tras comprobar el ZIP original y eliminar el punto del Source Tick indicado, conservando los demás puntos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara la eliminación de un punto de un carril de automatización escalonada guardado que contiene al menos dos puntos.

~~~python
remove_ostfp_device_automation_point(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, lane_id: str, at_tick: int) -> ByteSequence
~~~

**Llamada** `remove_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7449) · [Contrato de la operación](../../API_REFERENCE.md#remove-a-saved-device-automation-point) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_points_contract.py#L65)

## remove_ostfp_score_subtitle

[EN](../../../../en/sdk/reference/python/archive.md#remove_ostfp_score_subtitle) · [JA](../../../../ja/sdk/reference/python/archive.md#remove_ostfp_score_subtitle) · [ZH](../../../../zh/sdk/reference/python/archive.md#remove_ostfp_score_subtitle)

**Cuándo usarla**　Elimina un subtítulo guardado.

**Qué se obtiene**　Obtén el resultado sin el campo de subtítulo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Remove un subtitulo de puntuación existente y reúne a compañeros de OSTFP apoyados.

~~~python
remove_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits) -> ByteSequence
~~~

**Llamada** `remove_ostfp_score_subtitle(source, expected, limits)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6623) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_candidate_package_title_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#replace_candidate_package_title_and_reissue_evidence) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_candidate_package_title_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_candidate_package_title_and_reissue_evidence)

**Cuándo usarla**　Mantén las pruebas vinculadas al Manifest actual después de renombrar un proyecto.

**Qué se obtiene**　Obtén el paquete renombrado con los vínculos de las pruebas afectadas actualizados.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Redigir el título del candidato Manifiesto y reescribir explícitamente las pruebas incorporadas.

~~~python
replace_candidate_package_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int)
~~~

**Llamada** `replace_candidate_package_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes)`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3910) · [Contrato de la operación](../../API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_ostfp_tempo_save.py#L23)

## replace_candidate_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#replace_candidate_production_host_extension) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_candidate_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_candidate_production_host_extension)

**Cuándo usarla**　Aplica al proyecto la configuración revisada de una extensión del anfitrión.

**Qué se obtiene**　Obtén un paquete con los datos de la extensión actualizados. El anfitrión los interpreta y determina su compatibilidad.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Reemplazar una carga opaca existente en el candidato OSTFP sin reincorporar el Punto.

~~~python
replace_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, payload: bytes) -> ByteSequence
~~~

**Llamada** `replace_candidate_production_host_extension(source, expected, limits, namespace, version, payload)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7139) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1734)

## replace_candidate_score_title

[EN](../../../../en/sdk/reference/python/archive.md#replace_candidate_score_title) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_candidate_score_title) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_candidate_score_title)

**Cuándo usarla**　Cambia el título de la canción en la partitura.

**Qué se obtiene**　Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Redigir el título de la puntuación en un candidato OSTFP dentro del contrato de reescritura de metadatos descifrados.

~~~python
replace_candidate_score_title(source: bytes | bytearray, limits: OstfpLimits, title: str)
~~~

**Llamada** `replace_candidate_score_title(source, limits, title)`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3981) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/reopen_shared_ostfp.py#L47)

## replace_draft_package_title_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#replace_draft_package_title_and_reissue_evidence) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_draft_package_title_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_draft_package_title_and_reissue_evidence)

**Cuándo usarla**　Mantén las pruebas vinculadas al Manifest actual después de renombrar un proyecto.

**Qué se obtiene**　Obtén el paquete renombrado con los vínculos de las pruebas afectadas actualizados.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Redigir el título del Manifiesto y reescrever explícitamente cada evidencia vinculante incorporada.

~~~python
replace_draft_package_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int) -> dict[str, object]
~~~

**Llamada** `replace_draft_package_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3891) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## replace_draft_score_title_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#replace_draft_score_title_and_reissue_evidence) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_draft_score_title_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_draft_score_title_and_reissue_evidence)

**Cuándo usarla**　Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes.

**Qué se obtiene**　Aplica las ediciones de metadatos compatibles y reemite las pruebas. Las opciones de edición determinan el tratamiento de los renders asociados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Redigir el título de la puntuación, reprimir a los compañeros permitidos y reescribir las pruebas.

~~~python
replace_draft_score_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int, *, reissue_audio_renders: bool=False) -> dict[str, object]
~~~

**Llamada** `replace_draft_score_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes, reissue_audio_renders=reissue_audio_renders)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3920) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## replace_minimal_ostfp_score_title

[EN](../../../../en/sdk/reference/python/archive.md#replace_minimal_ostfp_score_title) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_minimal_ostfp_score_title) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_minimal_ostfp_score_title)

**Cuándo usarla**　Cambia el título de la canción en la partitura.

**Qué se obtiene**　Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Produce un nuevo OSTFP mínimo con un título de puntuación cambiado y que se ajusta a la digestión del Manifiesto.

~~~python
replace_minimal_ostfp_score_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, limits: OstfpLimits) -> ByteSequence
~~~

**Llamada** `replace_minimal_ostfp_score_title(source, expected, title, limits)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6593) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_ostfp_device_automation_point

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_device_automation_point) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_device_automation_point) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_device_automation_point)

**Cuándo usarla**　Edita un punto guardado de la automatización escalonada de un dispositivo.

**Qué se obtiene**　Devuelve un OSTFP tras comprobar el ZIP original y actualizar el valor normalizado del Source Tick indicado y el hash del documento Production.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un cambio de valor normalizado en un Source Tick existente de un carril de automatización escalonada guardado para un dispositivo.

~~~python
replace_ostfp_device_automation_point(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, lane_id: str, at_tick: int, value: float) -> ByteSequence
~~~

**Llamada** `replace_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, value)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7433) · [Contrato de la operación](../../API_REFERENCE.md#replace-a-saved-device-automation-point) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_au_mixer.py#L140)

## replace_ostfp_plugin_state

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_plugin_state) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_plugin_state) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_plugin_state)

**Cuándo usarla**　Guarda el estado editado en una ranura de plug-in existente.

**Qué se obtiene**　Devuelve un OSTFP tras comprobar el ZIP original y la identidad del dispositivo y reemplazar solo el recurso de estado exclusivo de esa ranura.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara el reemplazo de un estado de plug-in nativo vinculado exclusivamente a una ranura en OSTFP 2.0.

~~~python
replace_ostfp_plugin_state(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, channel_id: str, device_id: str, plugin_format: Literal['vst3', 'clap', 'au'], plugin_id: str, state: bytes | bytearray) -> ByteSequence
~~~

**Llamada** `replace_ostfp_plugin_state(source, expected, limits, channel_id, device_id, plugin_format, plugin_id, state)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7180) · [Contrato de la operación](../../API_REFERENCE.md#replace-saved-plug-in-state) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/check_au_parameter_tree.py#L613)

## replace_ostfp_score_subtitle

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_score_subtitle) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_score_subtitle) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_score_subtitle)

**Cuándo usarla**　Corrige el texto de un subtítulo existente.

**Qué se obtiene**　Obtén el resultado con el subtítulo sustituido.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Reemplaza un subtitulo de puntuación existente y reúne a compañeros de OSTFP apoyados.

~~~python
replace_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, limits: OstfpLimits) -> ByteSequence
~~~

**Llamada** `replace_ostfp_score_subtitle(source, expected, subtitle, limits)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6607) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_ostfp_score_title

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_score_title) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_score_title) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_score_title)

**Cuándo usarla**　Cambia el título de la canción en la partitura.

**Qué se obtiene**　Obtén la partitura actualizada en un formato compatible. El paquete OSTFP tiene un título independiente.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Substituir un título de puntuación en OSTFP mientras se mantienen todos los activos y obligaciones locales declarados.

~~~python
replace_ostfp_score_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, limits: OstfpLimits) -> ByteSequence
~~~

**Llamada** `replace_ostfp_score_title(source, expected, title, limits)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6600) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1201)

## replace_ostfp_sidechain_gain

[EN](../../../../en/sdk/reference/python/archive.md#replace_ostfp_sidechain_gain) · [JA](../../../../ja/sdk/reference/python/archive.md#replace_ostfp_sidechain_gain) · [ZH](../../../../zh/sdk/reference/python/archive.md#replace_ostfp_sidechain_gain)

**Cuándo usarla**　Guardar la ganancia estática de la señal que llega al detector de un compresor u otro procesador.

**Qué se obtiene**　Verifique el ZIP de origen, el ID de conexión y el ID del dispositivo de destino para obtener un OSTFP con la ganancia de la conexión y el hash del documento Production actualizados.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un cambio de ganancia estática en una conexión de cadena lateral de Production guardada.

~~~python
replace_ostfp_sidechain_gain(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, connection_id: str, target_device_id: str, gain_db: float) -> ByteSequence
~~~

**Llamada** `replace_ostfp_sidechain_gain(source, expected, limits, connection_id, target_device_id, gain_db)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7383) · [Contrato de la operación](../../API_REFERENCE.md#edit-a-saved-sidechain-connection-gain) · [Ejemplo de uso](../../../../../../examples/sdk/replay-direct-sidechain-auditions.py#L202)

## set_candidate_score_subtitle

[EN](../../../../en/sdk/reference/python/archive.md#set_candidate_score_subtitle) · [JA](../../../../ja/sdk/reference/python/archive.md#set_candidate_score_subtitle) · [ZH](../../../../zh/sdk/reference/python/archive.md#set_candidate_score_subtitle)

**Cuándo usarla**　Establece un subtítulo en una partitura 6.0 suelta o un paquete compatible.

**Qué se obtiene**　Obtén el resultado editado por separado de la entrada original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Configure un subtitulo de la calificación del candidato, o elimine el subtitulo proporcionando None.

~~~python
set_candidate_score_subtitle(source: bytes | bytearray, limits: OstfpLimits, subtitle: str | None)
~~~

**Llamada** `set_candidate_score_subtitle(source, limits, subtitle)`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3987) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## set_draft_score_subtitle_and_reissue_evidence

[EN](../../../../en/sdk/reference/python/archive.md#set_draft_score_subtitle_and_reissue_evidence) · [JA](../../../../ja/sdk/reference/python/archive.md#set_draft_score_subtitle_and_reissue_evidence) · [ZH](../../../../zh/sdk/reference/python/archive.md#set_draft_score_subtitle_and_reissue_evidence)

**Cuándo usarla**　Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes.

**Qué se obtiene**　Aplica las ediciones de metadatos compatibles y reemite las pruebas. Las opciones de edición determinan el tratamiento de los renders asociados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Configure un proyecto de subtitulo Score, o eliminarlo al suministrar No.

~~~python
set_draft_score_subtitle_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, subtitle: str | None, new_ids: Mapping[str, str], max_document_bytes: int, *, reissue_audio_renders: bool=False) -> dict[str, object]
~~~

**Llamada** `set_draft_score_subtitle_and_reissue_evidence(source, limits, subtitle, new_ids, max_document_bytes, reissue_audio_renders=reissue_audio_renders)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3929) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## stage_draft_track_freeze

[EN](../../../../en/sdk/reference/python/archive.md#stage_draft_track_freeze) · [JA](../../../../ja/sdk/reference/python/archive.md#stage_draft_track_freeze) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_draft_track_freeze)

**Cuándo usarla**　Guardar un render verificado como audio de congelación.

**Qué se obtiene**　Conserva los recursos originales y recibe un OSTFP candidato con el audio, las referencias del Manifest y el registro de Production.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un PCM WAVE renderizado externamente como borrador de congelación. El host controla el guardado condicional.

~~~python
stage_draft_track_freeze(source: bytes, limits: OstfpLimits, render: bytes, *, channel_id: str, render_asset_id: str, end_tick: int, input_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackFreezeStaging
~~~

**Llamada** `stage_draft_track_freeze(source, limits, render, channel_id=channel_id, render_asset_id=render_asset_id, end_tick=end_tick, input_project_sha256=input_project_sha256, external_assets=external_assets)`

**Devuelve** `DraftTrackFreezeStaging`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L221) · [Contrato de la operación](../../API_REFERENCE.md#stage-an-externally-rendered-track-freeze) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-map-fallback.py#L74)

## stage_draft_track_rerender

[EN](../../../../en/sdk/reference/python/archive.md#stage_draft_track_rerender) · [JA](../../../../ja/sdk/reference/python/archive.md#stage_draft_track_rerender) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_draft_track_rerender)

**Cuándo usarla**　Cambiar una pista congelada a un render nuevo.

**Qué se obtiene**　Recibe un OSTFP candidato con la congelación reemplazada en la pista seleccionada y conserva el WAV anterior y las demás pistas.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Reemplaza una congelación guardada con un render nuevo del host y conserva el WAVE anterior.

~~~python
stage_draft_track_rerender(source: bytes, limits: OstfpLimits, render: bytes, *, channel_id: str, render_asset_id: str, end_tick: int, input_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackFreezeStaging
~~~

**Llamada** `stage_draft_track_rerender(source, limits, render, channel_id=channel_id, render_asset_id=render_asset_id, end_tick=end_tick, input_project_sha256=input_project_sha256, external_assets=external_assets)`

**Devuelve** `DraftTrackFreezeStaging`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L230) · [Contrato de la operación](../../API_REFERENCE.md#replace-an-existing-freeze-render) · [Ejemplo de uso](../../../../../../examples/sdk/track-freeze/check-host.py#L161)

## stage_draft_track_unfreeze

[EN](../../../../en/sdk/reference/python/archive.md#stage_draft_track_unfreeze) · [JA](../../../../ja/sdk/reference/python/archive.md#stage_draft_track_unfreeze) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_draft_track_unfreeze)

**Cuándo usarla**　Descongelar una pista y conservar los ajustes actuales de mezcla.

**Qué se obtiene**　Recibe un OSTFP candidato con un registro de congelación retirado y conserva los renders y las demás congelaciones.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara la retirada de un registro de congelación y conserva el render y todos los ajustes de mezcla.

~~~python
stage_draft_track_unfreeze(source: bytes, limits: OstfpLimits, *, channel_id: str, expected_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackUnfreezeStaging
~~~

**Llamada** `stage_draft_track_unfreeze(source, limits, channel_id=channel_id, expected_project_sha256=expected_project_sha256, external_assets=external_assets)`

**Devuelve** `DraftTrackUnfreezeStaging`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L326) · [Contrato de la operación](../../API_REFERENCE.md#stage-an-unfreeze-without-deleting-the-render) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-preset-map-fallback.py#L139)

## stage_draft_track_unfreeze_all

[EN](../../../../en/sdk/reference/python/archive.md#stage_draft_track_unfreeze_all) · [JA](../../../../ja/sdk/reference/python/archive.md#stage_draft_track_unfreeze_all) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_draft_track_unfreeze_all)

**Cuándo usarla**　Descongelar todas las pistas del proyecto de una vez.

**Qué se obtiene**　Verifica todas las entradas originales y recibe un candidato de descongelación y una lista de pistas que conserva renders y ajustes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Valida todas las pistas congeladas guardadas y limpia sus registros en un candidato que conserva todos los renders.

~~~python
stage_draft_track_unfreeze_all(source: bytes, limits: OstfpLimits, *, expected_project_sha256: str, external_assets: Mapping[str, bytes | bytearray] | None=None) -> DraftTrackUnfreezeAllStaging
~~~

**Llamada** `stage_draft_track_unfreeze_all(source, limits, expected_project_sha256=expected_project_sha256, external_assets=external_assets)`

**Devuelve** `DraftTrackUnfreezeAllStaging`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L337) · [Contrato de la operación](../../API_REFERENCE.md#unfreeze-all-tracks-in-one-candidate) · [Ejemplo de uso](../../../../../../examples/sdk/check-frozen-mixed-live.py#L28)

## stage_ostfp_audio_visit_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#stage_ostfp_audio_visit_comp_selection) · [JA](../../../../ja/sdk/reference/python/archive.md#stage_ostfp_audio_visit_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_ostfp_audio_visit_comp_selection)

**Cuándo usarla**　Usar otra toma o silencio en una repetición del tramo.

**Qué se obtiene**　Prepara un candidato que guarda el Comp de una Visit y conserva la selección predeterminada y las demás selecciones.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara una selección para una Visit finita en un OSTFP con enrutamiento y documentos adjuntos de Production admitidos.

~~~python
stage_ostfp_audio_visit_comp_selection(source: bytes, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, plan_id: str, visit_id: str, comp_id: str | None, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**Llamada** `stage_ostfp_audio_visit_comp_selection(source, expected, limits, group_id, plan_id, visit_id, comp_id, max_checks, review=review)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L148) · [Contrato de la operación](../../API_REFERENCE.md#stage-or-clear-an-audio-take-group-selection-for-one-visit)

## stage_ostfp_native_audio_region_crop

[EN](../../../../en/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_crop) · [JA](../../../../ja/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_crop) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_crop)

**Cuándo usarla**　Cambia el cuadro inicial y la longitud reproducida de un WAV enlazado.

**Qué se obtiene**　Comprueba el identificador de origen y el rango de cuadros para preparar un candidato OSTFP. El anfitrión controla la confirmación y deshacer.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara el recorte en cuadros de origen de una región de audio nativa enlazada en un OSTFP revisado.

~~~python
stage_ostfp_native_audio_region_crop(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, region_id: str, source_start_frame: int, source_frame_count: int, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**Llamada** `stage_ostfp_native_audio_region_crop(source, expected, limits, region_id, source_start_frame, source_frame_count, max_checks, review=review)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L125) · [Contrato de la operación](../../API_REFERENCE.md#stage-a-native-audio-region-crop)

## stage_ostfp_native_audio_region_move

[EN](../../../../en/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_move) · [JA](../../../../ja/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_move) · [ZH](../../../../zh/sdk/reference/python/archive.md#stage_ostfp_native_audio_region_move)

**Cuándo usarla**　Mueve una región de audio enlazada a otra posición de la canción.

**Qué se obtiene**　Prepara un candidato OSTFP que empieza en el Tick de origen indicado. Se conservan la duración de la región y el recorte WAV.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Prepara un movimiento en la línea temporal de una región de audio nativa enlazada en un OSTFP revisado.

~~~python
stage_ostfp_native_audio_region_move(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, region_id: str, start_tick: int, max_checks: int, *, review: ProductionWaveEvidenceReview | None=None) -> ByteSequence
~~~

**Llamada** `stage_ostfp_native_audio_region_move(source, expected, limits, region_id, start_tick, max_checks, review=review)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_production_audio.py#L138) · [Contrato de la operación](../../API_REFERENCE.md#stage-a-native-audio-region-move)

## transfer_reviewed_production_host_extension

[EN](../../../../en/sdk/reference/python/archive.md#transfer_reviewed_production_host_extension) · [JA](../../../../ja/sdk/reference/python/archive.md#transfer_reviewed_production_host_extension) · [ZH](../../../../zh/sdk/reference/python/archive.md#transfer_reviewed_production_host_extension)

**Cuándo usarla**　Aplica al proyecto la configuración revisada de una extensión del anfitrión.

**Qué se obtiene**　Obtén un paquete con los datos de la extensión actualizados. El anfitrión los interpreta y determina su compatibilidad.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Producción](../../../../../OVERVIEW.es.md#production)

Aplique una carga de pago revisada por el anfitrión desde una fuente de OSTFP 1.4 fija a un candidato.

~~~python
transfer_reviewed_production_host_extension(source: bytes | bytearray, expected_source: ArtifactIdentity, target: bytes | bytearray, expected_target: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, reviewed_payload: bytes) -> ByteSequence
~~~

**Llamada** `transfer_reviewed_production_host_extension(source, expected_source, target, expected_target, limits, namespace, version, reviewed_payload)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L7155) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1708)

## UnboundOstfpResource

[EN](../../../../en/sdk/reference/python/archive.md#unboundostfpresource) · [JA](../../../../ja/sdk/reference/python/archive.md#unboundostfpresource) · [ZH](../../../../zh/sdk/reference/python/archive.md#unboundostfpresource)

**Cuándo usarla**　Localiza el recurso del paquete al que apunta un ID en un documento.

**Qué se obtiene**　Sigue los vínculos por documento, tipo e ID para detectar recursos sin resolver.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
UnboundOstfpResource
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `document_path: str` | — |
| `resource_kind: str` | — |
| `resource_id: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L122)

## validate_candidate_audio_model

[EN](../../../../en/sdk/reference/python/archive.md#validate_candidate_audio_model) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_candidate_audio_model) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_candidate_audio_model)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Reporta los hallazgos del modelo de audio en un paquete OSTFP candidato.

~~~python
validate_candidate_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**Llamada** `validate_candidate_audio_model(source, limits)`

**Devuelve** `DraftAudioModelValidation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3834) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_candidate_audio_take_groups

[EN](../../../../en/sdk/reference/python/archive.md#validate_candidate_audio_take_groups) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_candidate_audio_take_groups) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_candidate_audio_take_groups)

**Cuándo usarla**　Detecta referencias rotas a grupos de tomas o montajes antes de reproducir.

**Qué se obtiene**　Localiza problemas de pertenencia y selección en un documento Production compatible.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

El informe salvó los diagnósticos de selección de Production Audio Take Group para un paquete OSTFP candidato.

~~~python
validate_candidate_audio_take_groups(source: bytes | bytearray, limits: OstfpLimits, max_checks: int=100000) -> OstfpAudioTakeGroupValidation
~~~

**Llamada** `validate_candidate_audio_take_groups(source, limits, max_checks)`

**Devuelve** `OstfpAudioTakeGroupValidation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5383) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1063)

## validate_draft_audio_model

[EN](../../../../en/sdk/reference/python/archive.md#validate_draft_audio_model) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_draft_audio_model) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_draft_audio_model)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Reporta los hallazgos del modelo de audio del lector de paquetes nativos.

~~~python
validate_draft_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**Llamada** `validate_draft_audio_model(source, limits)`

**Devuelve** `DraftAudioModelValidation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3829) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_edition_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#validate_edition_ostfp) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_edition_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_edition_ostfp)

**Cuándo usarla**　Abrir un proyecto 6.0 y localizar problemas en tomas o documentos complementarios.

**Qué se obtiene**　Usar el informe para localizar el miembro del paquete y el JSON Pointer.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Comprueba los miembros vinculados, los grupos de tomas, el contexto de generación y el grafo de reproducibilidad.

~~~python
validate_edition_ostfp(source: bytes | bytearray, limits: OstfpLimits, *, external_assets: Mapping[str, bytes | bytearray] | None=None) -> EditionOstfpValidationReport
~~~

**Llamada** `validate_edition_ostfp(source, limits, external_assets=external_assets)`

**Devuelve** `EditionOstfpValidationReport`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L33) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory) · [Ejemplo de uso](../../../../../../examples/sdk/check-ostfp-handoff.py#L385)

## validate_ostfp

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp)

**Cuándo usarla**　Explica en qué paso falló la apertura de un proyecto.

**Qué se obtiene**　Consulta los diagnósticos para saber hasta dónde llegó la inspección del ZIP, Manifest y referencias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Ejecutar los controles de paquete de base limitados, manteniendo los bytes capturados cuando una etapa fallan.

~~~python
validate_ostfp(source: bytes | bytearray, limits: OstfpLimits) -> OstfpValidationReport
~~~

**Llamada** `validate_ostfp(source, limits)`

**Devuelve** `OstfpValidationReport`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3694) · [Contrato de la operación](../../API_REFERENCE.md#ostfpの段階別validator) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L997)

## validate_ostfp_audio_model

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_audio_model) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_audio_model) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_audio_model)

**Cuándo usarla**　Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.

**Qué se obtiene**　Identifica el alcance comprobado, la ubicación de los problemas y los renders pendientes. La inspección no genera audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

El informe apoyó los hallazgos de Audio Model para OSTFP 5.4.

~~~python
validate_ostfp_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**Llamada** `validate_ostfp_audio_model(source, limits)`

**Devuelve** `DraftAudioModelValidation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3839) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1011)

## validate_ostfp_audio_take_groups

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_audio_take_groups) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_audio_take_groups) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_audio_take_groups)

**Cuándo usarla**　Detecta referencias rotas a grupos de tomas o montajes antes de reproducir.

**Qué se obtiene**　Localiza problemas de pertenencia y selección en un documento Production compatible.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

El informe salvó los diagnósticos de selección de Production Audio Take Group para un paquete OSTFP.

~~~python
validate_ostfp_audio_take_groups(source: bytes | bytearray, limits: OstfpLimits, max_checks: int=100000) -> OstfpAudioTakeGroupValidation
~~~

**Llamada** `validate_ostfp_audio_take_groups(source, limits, max_checks)`

**Devuelve** `OstfpAudioTakeGroupValidation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L5376) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L952)

## validate_ostfp_core_resource_structure

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_core_resource_structure) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_core_resource_structure) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_core_resource_structure)

**Cuándo usarla**　Encuentra declaraciones de recursos inválidas en una partitura incluida.

**Qué se obtiene**　Usa el miembro y la ubicación del diagnóstico para encontrar la declaración que debes corregir.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Reporta los hallazgos de la estructura de los recursos en el verdadero camino de miembro del Manifest Score.

~~~python
validate_ostfp_core_resource_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpCoreResourceStructureInspection
~~~

**Llamada** `validate_ostfp_core_resource_structure(source, limits)`

**Devuelve** `OstfpCoreResourceStructureInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3642) · [Contrato de la operación](../../API_REFERENCE.md#ostfpのscore資源行の構造診断) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L955)

## validate_ostfp_manifest_asset_structure

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_manifest_asset_structure) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_manifest_asset_structure) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_manifest_asset_structure)

**Cuándo usarla**　Detecta errores en listas de recursos y vínculos antes de cargarlos.

**Qué se obtiene**　Localiza errores estructurales en las entradas de recursos y vínculos del Manifest.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Manifiesto de los activos y la estructura vinculante sin resolver las declaraciones.

~~~python
validate_ostfp_manifest_asset_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpManifestAssetStructureInspection
~~~

**Llamada** `validate_ostfp_manifest_asset_structure(source, limits)`

**Devuelve** `OstfpManifestAssetStructureInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3593) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L960)

## validate_ostfp_manifest_structure

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_manifest_structure) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_manifest_structure) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_manifest_structure)

**Cuándo usarla**　Valida el documento Manifest por separado.

**Qué se obtiene**　Localiza problemas estructurales del Manifest por separado de la validación del paquete.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Report limitado Manifest 1.4.0 estructura antes de miembro o resolución de recursos.

~~~python
validate_ostfp_manifest_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpManifestStructureInspection
~~~

**Llamada** `validate_ostfp_manifest_structure(source, limits)`

**Devuelve** `OstfpManifestStructureInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3611) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-manifest-140の構造診断) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L961)

## validate_ostfp_resource_structure

[EN](../../../../en/sdk/reference/python/archive.md#validate_ostfp_resource_structure) · [JA](../../../../ja/sdk/reference/python/archive.md#validate_ostfp_resource_structure) · [ZH](../../../../zh/sdk/reference/python/archive.md#validate_ostfp_resource_structure)

**Cuándo usarla**　Examina las entradas de recursos de partituras y documentos DSP en conjunto.

**Qué se obtiene**　Obtén los problemas estructurales agrupados por documento compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Reporta el puntuación de base y los resultados de la estructura de los recursos de compañeros apoyados.

~~~python
validate_ostfp_resource_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpResourceStructureInspection
~~~

**Llamada** `validate_ostfp_resource_structure(source, limits)`

**Devuelve** `OstfpResourceStructureInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L3660) · [Contrato de la operación](../../API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1231)

## write_candidate_audio_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#write_candidate_audio_comp_selection) · [JA](../../../../ja/sdk/reference/python/archive.md#write_candidate_audio_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_candidate_audio_comp_selection)

**Cuándo usarla**　Cambia el montaje de audio que estará seleccionado al reabrir el proyecto.

**Qué se obtiene**　Obtén el paquete con la selección actualizada. El motor de reproducción se encarga de ensamblar el audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Cambiar la selección salvada entre los Comps de audio existentes en un candidato OSTFP.

~~~python
write_candidate_audio_comp_selection(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, comp_id: str | None, *, retire_render_ids: tuple[str, ...]=(), retirement_history_id: str | None=None) -> ByteSequence
~~~

**Llamada** `write_candidate_audio_comp_selection(source, expected, limits, group_id, comp_id, retire_render_ids=retire_render_ids, retirement_history_id=retirement_history_id)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6931) · [Contrato de la operación](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1103)

## write_ostfp_audio_comp_selection

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_audio_comp_selection) · [JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_audio_comp_selection) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_audio_comp_selection)

**Cuándo usarla**　Cambia el montaje de audio que estará seleccionado al reabrir el proyecto.

**Qué se obtiene**　Obtén el paquete con la selección actualizada. El motor de reproducción se encarga de ensamblar el audio.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production)

Cambiar la selección salvada mientras se mantiene OSTFP 1.4.0 y Core 5.4.0.

~~~python
write_ostfp_audio_comp_selection(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, comp_id: str | None) -> ByteSequence
~~~

**Llamada** `write_ostfp_audio_comp_selection(source, expected, limits, group_id, comp_id)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6940) · [Contrato de la operación](../../API_REFERENCE.md#保存済みaudio-compの選択) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L960)

## write_ostfp_comp_output_velocities

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_comp_output_velocities) · [JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_comp_output_velocities) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_comp_output_velocities)

**Cuándo usarla**　Ajusta las velocidades de las notas de salida de un montaje aceptado.

**Qué se obtiene**　Obtén una partitura o paquete con las velocidades de salida correspondientes actualizadas.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

Prepare un editar de velocidad de OSTFP restringido a las notas de salida del llamado Comp.

~~~python
write_ostfp_comp_output_velocities(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, max_checks: int, group_id: str, comp_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange], *, candidate: bool=False) -> ByteSequence
~~~

**Llamada** `write_ostfp_comp_output_velocities(source, expected, limits, max_checks, group_id, comp_id, selected_note_ids, changes, candidate=candidate)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6680) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L285)

## write_ostfp_note_splits

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_note_splits) · [JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_note_splits) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_note_splits)

**Cuándo usarla**　Guarda divisiones de notas en un proyecto OSTFP que contiene recursos.

**Qué se obtiene**　Comprueba la identidad y la estructura compatible del ZIP y obtén un ZIP con las notas divididas y sus vínculos actualizados.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

![El piano roll divide el sonido de pitch 60 en dos sonidos de la misma altura.](../../../../../images/api/es/note-split.svg)

En este Core independiente, la nota sostenida de los ticks 800 a 1040 se divide en dos de la misma altura, de 800 a 900 y de 920 a 1040. Entre las dos quedan 20 ticks de silencio.

Prepara un reparto de notas en un paquete OSTFP 1.4 con rotación opcional-sólo Producción.

~~~python
write_ostfp_note_splits(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, track_id: str, clip_id: str, selected_ids: Sequence[str], proposal: bytes, new_note_ids: Sequence[str], *, candidate: bool=False) -> ByteSequence
~~~

**Llamada** `write_ostfp_note_splits(source, expected, limits, track_id, clip_id, selected_ids, proposal, new_note_ids, candidate=candidate)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6713) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.py#L151)

## write_ostfp_note_velocities

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_note_velocities) · [JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_note_velocities) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_note_velocities)

**Cuándo usarla**　Guarda cambios de velocidad MIDI en un proyecto OSTFP.

**Qué se obtiene**　Obtén un ZIP con las velocidades elegidas y los vínculos afectados actualizados para una disposición de paquete compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

![Comparar las velocidades de 3 sonidos. Sólo los dos sonidos que elegimos cambian.](../../../../../images/api/es/velocity.svg)

En este Core independiente, la velocidad de la primera nota pasa de 60 a 70. La segunda no tenía velocidad guardada y recibe 50. La nota fuera de la selección conserva 55.

Escribe los cambios de velocidad de nota de puntuación directa con la rotación opcional-sólo Producción.

~~~python
write_ostfp_note_velocities(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, *, track_id: str, clip_id: str, selected_note_ids: list[str], changes: list[DraftVelocityChange], candidate: bool=False, external_assets: Mapping[str, bytes | bytearray] | None=None, reviewed_score: ArtifactIdentity | None=None) -> ByteSequence
~~~

**Llamada** `write_ostfp_note_velocities(source, expected, limits, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, changes=changes, candidate=candidate, external_assets=external_assets, reviewed_score=reviewed_score)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6636) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.py#L138)

## write_ostfp_scale_additions

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_scale_additions) · [JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_scale_additions) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_scale_additions)

**Cuándo usarla**　Guarda la escala acordada para que otra aplicación la lea sin la herramienta.

**Qué se obtiene**　Obtén la partitura o paquete compatible con la escala añadida en el intervalo seleccionado.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

Añadir Escalas a un puntuación OSTFP 1.4 con rotación opcional-sólo Producción.

~~~python
write_ostfp_scale_additions(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, start_tick: int, end_tick: int, proposal: bytes, *, candidate: bool=False) -> ByteSequence
~~~

**Llamada** `write_ostfp_scale_additions(source, expected, limits, start_tick, end_tick, proposal, candidate=candidate)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6698) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/host.py#L126)

## write_ostfp_velocity_batch

[EN](../../../../en/sdk/reference/python/archive.md#write_ostfp_velocity_batch) · [JA](../../../../ja/sdk/reference/python/archive.md#write_ostfp_velocity_batch) · [ZH](../../../../zh/sdk/reference/python/archive.md#write_ostfp_velocity_batch)

**Cuándo usarla**　Aplica cambios de velocidad MIDI en varios clips a la vez.

**Qué se obtiene**　Asocia cada clip y nota con su propietario y reúne los cambios por clip en una sola escritura.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Core](../../../../../OVERVIEW.es.md#core)

Prepara una base o salida de candidato OSTFP para múltiples editoriales directas de clip.

~~~python
write_ostfp_velocity_batch(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, edits: Sequence[DraftClipVelocityEdit], *, candidate: bool=False) -> ByteSequence
~~~

**Llamada** `write_ostfp_velocity_batch(source, expected, limits, edits, candidate=candidate)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_package.py#L6665) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L368)
