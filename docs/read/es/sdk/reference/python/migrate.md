<a id="python--read-lite-and-convert-formats"></a>
# Python · Leer Lite y convertir formatos

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/migrate.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/migrate.md) [![Español](../../../../../images/nav/lang-es.svg)](migrate.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/migrate.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/python/migrate.md)



Leer Lite y convertir formatos

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [append_candidate_history_snapshot](#append_candidate_history_snapshot) | Guarda un punto de control para recuperar el proyecto actual. | Guarda el ZIP de entrada como historial con nombre. Las operaciones que reemiten pruebas actualizan también los materiales correspondientes. |
| [author_baseline_projection_provenance](#author_baseline_projection_provenance) | Muestra a terceros la procedencia de una proyección a 5.4. | Reproduce la proyección y crea un informe externo que la vincule con los bytes originales. |
| [author_migrated_generation_context](#author_migrated_generation_context) | Usa una canción migrada como entrada de una nueva solicitud de generación. | Crea un nuevo Context cotejado con la instantánea anterior. |
| [author_migrated_generation_request](#author_migrated_generation_request) | Emite una solicitud de generación para el Context migrado. | Conserva por separado la nueva Request y su relación con la solicitud anterior. |
| [author_migrated_reproducibility_subject](#author_migrated_reproducibility_subject) | Conserva el historial de reproducibilidad al cambiar la versión de un archivo. | Conserva la observación previa en el historial y emite para el nuevo destino una declaración pendiente de verificación. |
| [BaselineAudioRenderProjectionValidation](#baselineaudiorenderprojectionvalidation) | Reproduce y comprueba la proyección de un render a 5.4. | Repite la proyección y coteja documentos y referencias de un render o del conjunto. |
| [BaselineAudioRenderProjectionVerification](#baselineaudiorenderprojectionverification) | Reproduce y comprueba la proyección de un render a 5.4. | Repite la proyección y coteja documentos y referencias de un render o del conjunto. |
| [BaselinePreparedSessionProjection](#baselinepreparedsessionprojection) | Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4. | Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado. |
| [BaselinePreparedSessionProjectionVerification](#baselinepreparedsessionprojectionverification) | Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4. | Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado. |
| [BaselineProjectionProvenance](#baselineprojectionprovenance) | Muestra a terceros la procedencia de una proyección a 5.4. | Reproduce la proyección y crea un informe externo que la vincule con los bytes originales. |
| [CandidateAudioRenderMigrationVerification](#candidateaudiorendermigrationverification) | Verifica la procedencia de un render migrado a un formato candidato. | Repite la migración desde los materiales históricos del borrador y compara el ZIP de destino byte a byte. |
| [CandidateOstfpMigration](#candidateostfpmigration) | Migra una partitura o paquete de borrador al formato candidato posterior. | Obtén la salida candidata para el subconjunto compatible. Los miembros del paquete ajenos al cambio conservan sus bytes originales. |
| [collapse_to_lite](#collapse_to_lite) | Comparte una partitura normal como archivo Lite más pequeño. | Obtén Lite cuando la expansión pueda recuperar el contenido lógico original. Elige la entrada para un valor Core o para los bytes del archivo. |
| [ConversionResult](#conversionresult) | Mostrar un resultado de Core a Lite en la aplicación | Distinga conversión completa, parcial con omisiones autorizadas y rechazo. Use el informe existente para localizar pérdidas y rechazos. |
| [convert_core_to_lite](#convert_core_to_lite) | Comparte una partitura normal como archivo Lite más pequeño. | Obtén Lite cuando la expansión pueda recuperar el contenido lógico original. Elige la entrada para un valor Core o para los bytes del archivo. |
| [convert_core_to_lite_result](#convert_core_to_lite_result) | Mostrar un resultado de Core a Lite en la aplicación | Distinga conversión completa, parcial con omisiones autorizadas y rechazo. Use el informe existente para localizar pérdidas y rechazos. |
| [convert_lite_to_core](#convert_lite_to_core) | Envía una canción Lite a otro DAW como archivo Core. | Identifica el origen y el resultado y guarda los bytes de Core. |
| [convert_ostfp_to_lite](#convert_ostfp_to_lite) | Comprueba si una partitura empaquetada se puede intercambiar como Lite. | Prueba la conversión indicando cómo tratar la envoltura y conserva la identidad del proyecto original. |
| [convert_ostfp_to_lite_result](#convert_ostfp_to_lite_result) | Consultar qué elementos de OSTFP no pueden conservarse en Lite | Obtenga el resultado y la identidad del archivo original. En caso de rechazo, distinga los hallazgos del Manifest y del Score. |
| [DraftAudioRenderMigrationDiagnostic](#draftaudiorendermigrationdiagnostic) | Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos. | Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias. |
| [DraftAudioRenderMigrationValidation](#draftaudiorendermigrationvalidation) | Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos. | Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias. |
| [DraftAudioRenderMigrationVerification](#draftaudiorendermigrationverification) | Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos. | Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias. |
| [DraftAudioRenderProvenanceDiagnostic](#draftaudiorenderprovenancediagnostic) | Rastrea el origen de un render de audio a través de varias migraciones. | Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos. |
| [DraftAudioRenderProvenanceHop](#draftaudiorenderprovenancehop) | Rastrea el origen de un render de audio a través de varias migraciones. | Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos. |
| [DraftAudioRenderProvenanceInspection](#draftaudiorenderprovenanceinspection) | Rastrea el origen de un render de audio a través de varias migraciones. | Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos. |
| [DraftAudioRenderProvenanceLimits](#draftaudiorenderprovenancelimits) | Rastrea el origen de un render de audio a través de varias migraciones. | Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos. |
| [DraftCoreBaselineProjection](#draftcorebaselineprojection) | Envía una partitura 6.0 compatible a un DAW que lee 5.4. | Obtén la proyección a Core 5.4 para los casos que permiten recuperar la partitura original al migrarla de nuevo. |
| [DraftHistoryProjectInspection](#drafthistoryprojectinspection) | Examina un paquete 5.4 guardado en el historial del proyecto. | Lee el ZIP histórico con un límite de tamaño independiente. |
| [DraftHistorySnapshotInspection](#drafthistorysnapshotinspection) | Abre desde el historial un proyecto de borrador justo antes de una edición. | Selecciona y examina la instantánea deseada. |
| [DraftOstfpBaselineCompanionBlocker](#draftostfpbaselinecompanionblocker) | Comprueba qué documentos auxiliares se pueden proyectar a 5.4. | Identifica los documentos que impiden la proyección y sus motivos. |
| [DraftOstfpBaselineCompanionInspection](#draftostfpbaselinecompanioninspection) | Comprueba qué documentos auxiliares se pueden proyectar a 5.4. | Identifica los documentos que impiden la proyección y sus motivos. |
| [DraftOstfpBaselineProjection](#draftostfpbaselineprojection) | Abre un proyecto de producción compatible en una aplicación 5.4. | Crea un paquete 5.4 con las referencias activas vinculadas de nuevo. |
| [DraftOstfpBlockedCompanion](#draftostfpblockedcompanion) | Conserva los documentos auxiliares que no admite la proyección a 5.4. | Extrae esos miembros junto con la identidad del ZIP original. |
| [DraftOstfpBlockedCompanionExtraction](#draftostfpblockedcompanionextraction) | Conserva los documentos auxiliares que no admite la proyección a 5.4. | Extrae esos miembros junto con la identidad del ZIP original. |
| [expand_lite](#expand_lite) | Usar un cifrado de acordes o melodía Lite en una aplicación que lee Core. | Obtén una partitura Core con compases y acordes en intervalos de ticks. La operación sobre bytes conserva el archivo Lite original. |
| [expand_lite_bytes](#expand_lite_bytes) | Usar un cifrado de acordes o melodía Lite en una aplicación que lee Core. | Obtén una partitura Core con compases y acordes en intervalos de ticks. La operación sobre bytes conserva el archivo Lite original. |
| [extract_draft_ostfp_baseline_blocked_companions](#extract_draft_ostfp_baseline_blocked_companions) | Conserva los documentos auxiliares que no admite la proyección a 5.4. | Extrae esos miembros junto con la identidad del ZIP original. |
| [extract_ostfp_migration_evidence](#extract_ostfp_migration_evidence) | Identifica qué pruebas hay que reemitir después de migrar. | Coteja los materiales de origen, las referencias y los recursos para extraer las pruebas registradas en 5.4. |
| [extract_ostfp_migration_review_companions](#extract_ostfp_migration_review_companions) | Conserva los documentos auxiliares que requieren revisión humana tras la migración. | Extrae los bytes originales de los miembros 5.4 correspondientes antes de volver a vincular las referencias. |
| [HistoricalGenerationCandidate](#historicalgenerationcandidate) | Rastrea la solicitud y el candidato que dieron origen al Context de generación. | Relaciona el candidato anterior elegido con las pruebas del nuevo Context. |
| [HistoricalGenerationContext](#historicalgenerationcontext) | Rastrea la solicitud y el candidato que dieron origen al Context de generación. | Relaciona el candidato anterior elegido con las pruebas del nuevo Context. |
| [HistoricalGenerationRequest](#historicalgenerationrequest) | Rastrea la solicitud y el candidato que dieron origen al Context de generación. | Relaciona el candidato anterior elegido con las pruebas del nuevo Context. |
| [inspect_draft_audio_render_provenance](#inspect_draft_audio_render_provenance) | Rastrea el origen de un render de audio a través de varias migraciones. | Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos. |
| [inspect_draft_history_project](#inspect_draft_history_project) | Examina un paquete 5.4 guardado en el historial del proyecto. | Lee el ZIP histórico con un límite de tamaño independiente. |
| [inspect_draft_history_snapshot](#inspect_draft_history_snapshot) | Abre desde el historial un proyecto de borrador justo antes de una edición. | Selecciona y examina la instantánea deseada. |
| [inspect_draft_ostfp_baseline_companions](#inspect_draft_ostfp_baseline_companions) | Comprueba qué documentos auxiliares se pueden proyectar a 5.4. | Identifica los documentos que impiden la proyección y sus motivos. |
| [inspect_migrated_generation_lineage](#inspect_migrated_generation_lineage) | Rastrea la solicitud y el candidato que dieron origen al Context de generación. | Relaciona el candidato anterior elegido con las pruebas del nuevo Context. |
| [LiteCollapseError](#litecollapseerror) | Explica qué partes de una partitura no se pueden enviar como Lite. | Consulta los elementos no representables y los motivos para decidir si conviene enviar la partitura Core. |
| [LiteCollapseIssue](#litecollapseissue) | Explica qué partes de una partitura no se pueden enviar como Lite. | Consulta los elementos no representables y los motivos para decidir si conviene enviar la partitura Core. |
| [LiteCollapseReason](#litecollapsereason) | Explica qué partes de una partitura no se pueden enviar como Lite. | Consulta los elementos no representables y los motivos para decidir si conviene enviar la partitura Core. |
| [LiteConversionLocations](#liteconversionlocations) | Envía una canción Lite a otro DAW como archivo Core. | Identifica el origen y el resultado y guarda los bytes de Core. |
| [LiteCoreConversion](#litecoreconversion) | Envía una canción Lite a otro DAW como archivo Core. | Identifica el origen y el resultado y guarda los bytes de Core. |
| [LiteExpansion](#liteexpansion) | Usar un cifrado de acordes o melodía Lite en una aplicación que lee Core. | Obtén una partitura Core con compases y acordes en intervalos de ticks. La operación sobre bytes conserva el archivo Lite original. |
| [LiteOmittedSongField](#liteomittedsongfield) | Permite omitir ciertos datos de la canción al intercambiarla en Lite. | Proyecta con las omisiones de Song permitidas expresamente. Usa la conversión estricta si el viaje de ida y vuelta debe conservar todo. |
| [LiteWindowNote](#litewindownote) | Mostrar las notas de los compases visibles de una melodía Lite. | Obtén los ticks inicial y final a 960 PPQ, la altura y la velocidad MIDI si se indicó. |
| [matches_migration_history_member](#matches_migration_history_member) | Verifica que un archivo del historial sea el original registrado. | Compara la identidad declarada con los bytes reales. |
| [migrate_core_to_native_draft](#migrate_core_to_native_draft) | Migra una partitura 5.4 suelta a un formato de borrador 6.0 compatible. | Identifica y conserva tanto el Core migrado como el material 5.4 original. |
| [migrate_core_with_supplied_resources](#migrate_core_with_supplied_resources) | Migrar un archivo antiguo con las grabaciones disponibles | Comprueba cada recurso por ID y recupera el archivo convertido con sus URI relativas y los archivos comprobados. |
| [migrate_draft_core_to_candidate](#migrate_draft_core_to_candidate) | Migra una partitura o paquete de borrador al formato candidato posterior. | Obtén la salida candidata para el subconjunto compatible. Los miembros del paquete ajenos al cambio conservan sus bytes originales. |
| [migrate_draft_ostfp_to_candidate](#migrate_draft_ostfp_to_candidate) | Migra una partitura o paquete de borrador al formato candidato posterior. | Obtén la salida candidata para el subconjunto compatible. Los miembros del paquete ajenos al cambio conservan sus bytes originales. |
| [migrate_ostfp_to_native_draft](#migrate_ostfp_to_native_draft) | Crea un paquete de borrador a partir de un proyecto 5.4. | Obtén el ZIP migrado para una versión compatible y rastrea su origen. |
| [MigratedGenerationContext](#migratedgenerationcontext) | Usa una canción migrada como entrada de una nueva solicitud de generación. | Crea un nuevo Context cotejado con la instantánea anterior. |
| [MigratedGenerationRequest](#migratedgenerationrequest) | Emite una solicitud de generación para el Context migrado. | Conserva por separado la nueva Request y su relación con la solicitud anterior. |
| [MigratedReproducibilitySubject](#migratedreproducibilitysubject) | Conserva el historial de reproducibilidad al cambiar la versión de un archivo. | Conserva la observación previa en el historial y emite para el nuevo destino una declaración pendiente de verificación. |
| [MusicXmlInitialTempoPreview](#musicxmlinitialtempopreview) | Revisar el tempo inicial de MusicXML antes de importarlo en Core | Revisa el tempo de reproducción e impreso, ambas identidades y las ubicaciones de los elementos omitidos. |
| [MusicXmlOstfpRepeatPreview](#musicxmlostfprepeatpreview) | Revisar una repetición de MusicXML antes de importarla en OSTFP | Revisar la correspondencia de compases, el orden de las visitas, los miembros afectados y los intervalos de grabación cuando corresponda. |
| [MusicXmlRepeatPreview](#musicxmlrepeatpreview) | Revisar una repetición de MusicXML antes de importarla a un Core existente | Consulte el mapa de compases, el orden de los Visit y los SHA-256 de las tres entradas. |
| [MusicXmlTempoError](#musicxmltempoerror) | Identificar por qué falló la importación del tempo MusicXML | Usa el código para distinguir entradas no válidas, cambios tras la vista previa y conflictos de tempo. |
| [NativeCoreMigration](#nativecoremigration) | Migra una partitura 5.4 suelta a un formato de borrador 6.0 compatible. | Identifica y conserva tanto el Core migrado como el material 5.4 original. |
| [NativeOstfpMigration](#nativeostfpmigration) | Crea un paquete de borrador a partir de un proyecto 5.4. | Obtén el ZIP migrado para una versión compatible y rastrea su origen. |
| [NativeOstfpMigrationPlan](#nativeostfpmigrationplan) | Comprueba si un proyecto 5.4 cumple las condiciones de migración. | Evalúa la aptitud y el alcance conservando el ZIP original. |
| [OstfpGenerationReissuePlan](#ostfpgenerationreissueplan) | Prepara la revinculación de solicitudes o documentos Context anteriores tras la migración. | Consulta el historial de solicitudes y sus materiales para elegir qué reemitir. |
| [OstfpMigrationEvidence](#ostfpmigrationevidence) | Identifica qué pruebas hay que reemitir después de migrar. | Coteja los materiales de origen, las referencias y los recursos para extraer las pruebas registradas en 5.4. |
| [OstfpMigrationEvidenceBinding](#ostfpmigrationevidencebinding) | Identifica qué pruebas hay que reemitir después de migrar. | Coteja los materiales de origen, las referencias y los recursos para extraer las pruebas registradas en 5.4. |
| [OstfpMigrationEvidenceExtraction](#ostfpmigrationevidenceextraction) | Identifica qué pruebas hay que reemitir después de migrar. | Coteja los materiales de origen, las referencias y los recursos para extraer las pruebas registradas en 5.4. |
| [OstfpMigrationEvidenceResource](#ostfpmigrationevidenceresource) | Identifica qué pruebas hay que reemitir después de migrar. | Coteja los materiales de origen, las referencias y los recursos para extraer las pruebas registradas en 5.4. |
| [plan_native_ostfp_migration](#plan_native_ostfp_migration) | Comprueba si un proyecto 5.4 cumple las condiciones de migración. | Evalúa la aptitud y el alcance conservando el ZIP original. |
| [plan_ostfp_generation_reissue](#plan_ostfp_generation_reissue) | Prepara la revinculación de solicitudes o documentos Context anteriores tras la migración. | Consulta el historial de solicitudes y sus materiales para elegir qué reemitir. |
| [preview_musicxml_initial_tempo](#preview_musicxml_initial_tempo) | Revisar el tempo inicial de MusicXML antes de importarlo en Core | Revisa el tempo de reproducción e impreso, ambas identidades y las ubicaciones de los elementos omitidos. |
| [preview_musicxml_ostfp_repeat](#preview_musicxml_ostfp_repeat) | Revisar una repetición de MusicXML antes de importarla en OSTFP | Revisar la correspondencia de compases, el orden de las visitas, los miembros afectados y los intervalos de grabación cuando corresponda. |
| [preview_musicxml_repeat](#preview_musicxml_repeat) | Revisar una repetición de MusicXML antes de importarla a un Core existente | Consulte el mapa de compases, el orden de los Visit y los SHA-256 de las tres entradas. |
| [project_candidate_core_to_baseline](#project_candidate_core_to_baseline) | Envía una partitura 6.0 compatible a un DAW que lee 5.4. | Obtén la proyección a Core 5.4 para los casos que permiten recuperar la partitura original al migrarla de nuevo. |
| [project_candidate_ostfp_to_baseline](#project_candidate_ostfp_to_baseline) | Abre un proyecto de producción compatible en una aplicación 5.4. | Crea un paquete 5.4 con las referencias activas vinculadas de nuevo. |
| [project_core_to_lite](#project_core_to_lite) | Permite omitir ciertos datos de la canción al intercambiarla en Lite. | Proyecta con las omisiones de Song permitidas expresamente. Usa la conversión estricta si el viaje de ida y vuelta debe conservar todo. |
| [project_draft_core_to_baseline](#project_draft_core_to_baseline) | Envía una partitura 6.0 compatible a un DAW que lee 5.4. | Obtén la proyección a Core 5.4 para los casos que permiten recuperar la partitura original al migrarla de nuevo. |
| [project_draft_ostfp_to_baseline](#project_draft_ostfp_to_baseline) | Abre un proyecto de producción compatible en una aplicación 5.4. | Crea un paquete 5.4 con las referencias activas vinculadas de nuevo. |
| [project_ostfp_to_lite](#project_ostfp_to_lite) | Exportar un proyecto con solo el score a Lite para el grupo | Omite solo el subtítulo, la descripción o la lista de idiomas autorizados y registra su ubicación y proyecto de origen. Los recursos o documentos de producción impiden la conversión. |
| [project_ostfp_to_score](#project_ostfp_to_score) | Envía a otra aplicación solo la partitura del proyecto. | Extrae la partitura actual y conserva por separado el OSTFP original. |
| [read_lite_note_window](#read_lite_note_window) | Mostrar las notas de los compases visibles de una melodía Lite. | Obtén los ticks inicial y final a 960 PPQ, la altura y la velocidad MIDI si se indicó. |
| [restore_candidate_history_snapshot](#restore_candidate_history_snapshot) | Recupera el proyecto en un punto anterior de edición. | Lee los bytes originales del ZIP del miembro de historial elegido. |
| [restore_candidate_migration_source](#restore_candidate_migration_source) | Recupera el proyecto 5.4 original a partir del resultado de la migración. | Extrae la fuente conservada durante la migración para restaurar el archivo original. |
| [restore_draft_history_snapshot](#restore_draft_history_snapshot) | Recupera el proyecto en un punto anterior de edición. | Lee los bytes originales del ZIP del miembro de historial elegido. |
| [restore_draft_migration_source](#restore_draft_migration_source) | Recupera el proyecto 5.4 original a partir del resultado de la migración. | Extrae la fuente conservada durante la migración para restaurar el archivo original. |
| [RestoredDraftMigrationSource](#restoreddraftmigrationsource) | Recupera el proyecto 5.4 original a partir del resultado de la migración. | Extrae la fuente conservada durante la migración para restaurar el archivo original. |
| [ScoreProjection](#scoreprojection) | Envía a otra aplicación solo la partitura del proyecto. | Extrae la partitura actual y conserva por separado el OSTFP original. |
| [stage_musicxml_initial_tempo](#stage_musicxml_initial_tempo) | Preparar un candidato Core con el tempo inicial del MusicXML revisado | Comprueba las dos entradas y devuelve un candidato y un informe según la política de omisión. |
| [stage_musicxml_ostfp_repeat](#stage_musicxml_ostfp_repeat) | Aplicar a OSTFP una repetición de MusicXML revisada | Registrar los valores SHA-256 de las entradas aprobadas y la salida y devolver un candidato con los recursos intactos. |
| [stage_musicxml_repeat](#stage_musicxml_repeat) | Aplicar una repetición de MusicXML revisada al orden de reproducción de Core | Comprueba las tres entradas y devuelve un candidato con el nuevo plan de repetición y los datos originales de la partitura. |
| [validate_baseline_audio_render_projections](#validate_baseline_audio_render_projections) | Reproduce y comprueba la proyección de un render a 5.4. | Repite la proyección y coteja documentos y referencias de un render o del conjunto. |
| [validate_draft_audio_render_migrations](#validate_draft_audio_render_migrations) | Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos. | Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias. |
| [validate_draft_audio_render_score_edits](#validate_draft_audio_render_score_edits) | Comprueba los registros de render reemitidos tras editar metadatos de la partitura. | Verifica el vínculo con la instantánea anterior a la edición para un destino o para todo el conjunto. |
| [verify_baseline_audio_render_projection](#verify_baseline_audio_render_projection) | Reproduce y comprueba la proyección de un render a 5.4. | Repite la proyección y coteja documentos y referencias de un render o del conjunto. |
| [verify_baseline_prepared_session_projection](#verify_baseline_prepared_session_projection) | Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4. | Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado. |
| [verify_candidate_audio_render_migration](#verify_candidate_audio_render_migration) | Verifica la procedencia de un render migrado a un formato candidato. | Repite la migración desde los materiales históricos del borrador y compara el ZIP de destino byte a byte. |
| [verify_draft_audio_render_migration](#verify_draft_audio_render_migration) | Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos. | Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias. |
| [verify_draft_audio_render_score_edit](#verify_draft_audio_render_score_edit) | Comprueba los registros de render reemitidos tras editar metadatos de la partitura. | Verifica el vínculo con la instantánea anterior a la edición para un destino o para todo el conjunto. |

## append_candidate_history_snapshot

[EN](../../../../en/sdk/reference/python/migrate.md#append_candidate_history_snapshot) · [JA](../../../../ja/sdk/reference/python/migrate.md#append_candidate_history_snapshot) · [ZH](../../../../zh/sdk/reference/python/migrate.md#append_candidate_history_snapshot)

**Cuándo usarla**　Guarda un punto de control para recuperar el proyecto actual.

**Qué se obtiene**　Guarda el ZIP de entrada como historial con nombre. Las operaciones que reemiten pruebas actualizan también los materiales correspondientes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Añadir el candidato de entrada ZIP como un punto de verificación nombrado.

~~~python
append_candidate_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, path: str) -> RestoredDraftMigrationSource
~~~

**Llamada** `append_candidate_history_snapshot(source, limits, history_id, path)`

**Devuelve** `RestoredDraftMigrationSource`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L484) · [Contrato de la operación](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## author_baseline_projection_provenance

[EN](../../../../en/sdk/reference/python/migrate.md#author_baseline_projection_provenance) · [JA](../../../../ja/sdk/reference/python/migrate.md#author_baseline_projection_provenance) · [ZH](../../../../zh/sdk/reference/python/migrate.md#author_baseline_projection_provenance)

**Cuándo usarla**　Muestra a terceros la procedencia de una proyección a 5.4.

**Qué se obtiene**　Reproduce la proyección y crea un informe externo que la vincule con los bytes originales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Escribe un informe de origen exacto de 5.4 bits externo después de reproducir la proyección.

~~~python
author_baseline_projection_provenance(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, identifier: str, draft_uri: str, baseline_uri: str, max_document_bytes: int, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> BaselineProjectionProvenance
~~~

**Llamada** `author_baseline_projection_provenance(baseline_source, baseline_limits, draft_source, draft_limits, identifier=identifier, draft_uri=draft_uri, baseline_uri=baseline_uri, max_document_bytes=max_document_bytes, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**Devuelve** `BaselineProjectionProvenance`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1764) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_migrated_generation_context

[EN](../../../../en/sdk/reference/python/migrate.md#author_migrated_generation_context) · [JA](../../../../ja/sdk/reference/python/migrate.md#author_migrated_generation_context) · [ZH](../../../../zh/sdk/reference/python/migrate.md#author_migrated_generation_context)

**Cuándo usarla**　Usa una canción migrada como entrada de una nueva solicitud de generación.

**Qué se obtiene**　Crea un nuevo Context cotejado con la instantánea anterior.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

Migra una snapshot musical histórica verificada y escribe un nuevo proyecto externo Contexto.

~~~python
author_migrated_generation_context(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits, *, source_context_id: str, context_id: str, max_document_bytes: int) -> MigratedGenerationContext
~~~

**Llamada** `author_migrated_generation_context(source, limits, snapshot_limits, source_context_id=source_context_id, context_id=context_id, max_document_bytes=max_document_bytes)`

**Devuelve** `MigratedGenerationContext`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L263) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1329)

## author_migrated_generation_request

[EN](../../../../en/sdk/reference/python/migrate.md#author_migrated_generation_request) · [JA](../../../../ja/sdk/reference/python/migrate.md#author_migrated_generation_request) · [ZH](../../../../zh/sdk/reference/python/migrate.md#author_migrated_generation_request)

**Cuándo usarla**　Emite una solicitud de generación para el Context migrado.

**Qué se obtiene**　Conserva por separado la nueva Request y su relación con la solicitud anterior.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

Escribe una nueva solicitud del Contexto migrado verificado y devuelve la línea separadamente.

~~~python
author_migrated_generation_request(source: bytes | bytearray, limits: OstfpLimits, draft: bytes | bytearray, draft_limits: OstfpLimits, context: bytes | bytearray, max_document_bytes: int, *, candidate_id: str, context_role: str, snapshot_limits: OstfpLimits, identifier: str, track_id: str, start_tick: int, duration_ticks: int, instruction: str) -> MigratedGenerationRequest
~~~

**Llamada** `author_migrated_generation_request(source, limits, draft, draft_limits, context, max_document_bytes, candidate_id=candidate_id, context_role=context_role, snapshot_limits=snapshot_limits, identifier=identifier, track_id=track_id, start_tick=start_tick, duration_ticks=duration_ticks, instruction=instruction)`

**Devuelve** `MigratedGenerationRequest`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L352) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1363)

## author_migrated_reproducibility_subject

[EN](../../../../en/sdk/reference/python/migrate.md#author_migrated_reproducibility_subject) · [JA](../../../../ja/sdk/reference/python/migrate.md#author_migrated_reproducibility_subject) · [ZH](../../../../zh/sdk/reference/python/migrate.md#author_migrated_reproducibility_subject)

**Cuándo usarla**　Conserva el historial de reproducibilidad al cambiar la versión de un archivo.

**Qué se obtiene**　Conserva la observación previa en el historial y emite para el nuevo destino una declaración pendiente de verificación.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Conserva las observaciones básicas en la historia y autor una afirmación desconocida para el sujeto migrado.

~~~python
author_migrated_reproducibility_subject(source: bytes | bytearray, limits: OstfpLimits, *, document_path: str, claim_id: str, max_document_bytes: int) -> MigratedReproducibilitySubject
~~~

**Llamada** `author_migrated_reproducibility_subject(source, limits, document_path=document_path, claim_id=claim_id, max_document_bytes=max_document_bytes)`

**Devuelve** `MigratedReproducibilitySubject`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1327) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1215)

## BaselineAudioRenderProjectionValidation

[EN](../../../../en/sdk/reference/python/migrate.md#baselineaudiorenderprojectionvalidation) · [JA](../../../../ja/sdk/reference/python/migrate.md#baselineaudiorenderprojectionvalidation) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselineaudiorenderprojectionvalidation)

**Cuándo usarla**　Reproduce y comprueba la proyección de un render a 5.4.

**Qué se obtiene**　Repite la proyección y coteja documentos y referencias de un render o del conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
BaselineAudioRenderProjectionValidation
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `verified: tuple[BaselineAudioRenderProjectionVerification, ...]` | — |
| `diagnostics: tuple[DraftAudioRenderMigrationDiagnostic, ...]` | — |
| `scope: str` | — |

**Usado por** [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1642)

## BaselineAudioRenderProjectionVerification

[EN](../../../../en/sdk/reference/python/migrate.md#baselineaudiorenderprojectionverification) · [JA](../../../../ja/sdk/reference/python/migrate.md#baselineaudiorenderprojectionverification) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselineaudiorenderprojectionverification)

**Cuándo usarla**　Reproduce y comprueba la proyección de un render a 5.4.

**Qué se obtiene**　Repite la proyección y coteja documentos y referencias de un render o del conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
BaselineAudioRenderProjectionVerification
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `render_id: str` | — |
| `source_render_id: str` | — |
| `draft_identity: ArtifactIdentity` | — |
| `baseline_identity: ArtifactIdentity` | — |
| `production_path: str` | — |

**Usado por** [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1633)

## BaselinePreparedSessionProjection

[EN](../../../../en/sdk/reference/python/migrate.md#baselinepreparedsessionprojection) · [JA](../../../../ja/sdk/reference/python/migrate.md#baselinepreparedsessionprojection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselinepreparedsessionprojection)

**Cuándo usarla**　Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4.

**Qué se obtiene**　Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~python
BaselinePreparedSessionProjection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `participants: Sequence[dict[str, object]]` | — |
| `max_document_bytes: int` | — |

**Usado por** [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance) · [project_candidate_ostfp_to_baseline](migrate.md#project_candidate_ostfp_to_baseline) · [project_draft_ostfp_to_baseline](migrate.md#project_draft_ostfp_to_baseline) · [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections) · [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1492) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## BaselinePreparedSessionProjectionVerification

[EN](../../../../en/sdk/reference/python/migrate.md#baselinepreparedsessionprojectionverification) · [JA](../../../../ja/sdk/reference/python/migrate.md#baselinepreparedsessionprojectionverification) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselinepreparedsessionprojectionverification)

**Cuándo usarla**　Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4.

**Qué se obtiene**　Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~python
BaselinePreparedSessionProjectionVerification
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `baseline_identity: ArtifactIdentity` | — |
| `draft_identity: ArtifactIdentity` | — |
| `session_identity: ArtifactIdentity` | — |
| `source_session_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |
| `anchor: dict[str, object]` | — |

**Usado por** [verify_baseline_prepared_session_projection](migrate.md#verify_baseline_prepared_session_projection)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1731)

## BaselineProjectionProvenance

[EN](../../../../en/sdk/reference/python/migrate.md#baselineprojectionprovenance) · [JA](../../../../ja/sdk/reference/python/migrate.md#baselineprojectionprovenance) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselineprojectionprovenance)

**Cuándo usarla**　Muestra a terceros la procedencia de una proyección a 5.4.

**Qué se obtiene**　Reproduce la proyección y crea un informe externo que la vincule con los bytes originales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

~~~python
BaselineProjectionProvenance
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `report: ByteSequence` | — |
| `report_identity: ArtifactIdentity` | — |
| `draft_identity: ArtifactIdentity` | — |
| `baseline_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |

**Usado por** [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1756)

## CandidateAudioRenderMigrationVerification

[EN](../../../../en/sdk/reference/python/migrate.md#candidateaudiorendermigrationverification) · [JA](../../../../ja/sdk/reference/python/migrate.md#candidateaudiorendermigrationverification) · [ZH](../../../../zh/sdk/reference/python/migrate.md#candidateaudiorendermigrationverification)

**Cuándo usarla**　Verifica la procedencia de un render migrado a un formato candidato.

**Qué se obtiene**　Repite la migración desde los materiales históricos del borrador y compara el ZIP de destino byte a byte.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
CandidateAudioRenderMigrationVerification
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `source_history_id: str` | — |
| `source_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |

**Usado por** [verify_candidate_audio_render_migration](migrate.md#verify_candidate_audio_render_migration)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1294)

## CandidateOstfpMigration

[EN](../../../../en/sdk/reference/python/migrate.md#candidateostfpmigration) · [JA](../../../../ja/sdk/reference/python/migrate.md#candidateostfpmigration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#candidateostfpmigration)

**Cuándo usarla**　Migra una partitura o paquete de borrador al formato candidato posterior.

**Qué se obtiene**　Obtén la salida candidata para el subconjunto compatible. Los miembros del paquete ajenos al cambio conservan sus bytes originales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
CandidateOstfpMigration
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**Usado por** [migrate_draft_ostfp_to_candidate](migrate.md#migrate_draft_ostfp_to_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1172)

## collapse_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#collapse_to_lite) · [JA](../../../../ja/sdk/reference/python/migrate.md#collapse_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#collapse_to_lite)

**Cuándo usarla**　Comparte una partitura normal como archivo Lite más pequeño.

**Qué se obtiene**　Obtén Lite cuando la expansión pueda recuperar el contenido lógico original. Elige la entrada para un valor Core o para los bytes del archivo.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Colapsar un valor JSON de base solo si la reexpansión lo reproduce completamente.

~~~python
collapse_to_lite(value: object, max_events: int) -> dict[str, object]
~~~

**Llamada** `collapse_to_lite(value, max_events)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L493) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion)

## ConversionResult

[EN](../../../../en/sdk/reference/python/migrate.md#conversionresult) · [JA](../../../../ja/sdk/reference/python/migrate.md#conversionresult) · [ZH](../../../../zh/sdk/reference/python/migrate.md#conversionresult)

**Cuándo usarla**　Muestra un resultado de Core a Lite en la aplicación.

**Qué se obtiene**　Distinga conversión completa, parcial con omisiones autorizadas y rechazo. Use el informe existente para localizar pérdidas y rechazos.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Resultado de una conversión acotada y su informe específico.

~~~python
ConversionResult
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `status: Literal['complete', 'partial', 'rejected']` | — |
| `candidate: ByteSequence \| None` | — |
| `report: dict[str, object]` | — |

**Usado por** [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) · [stage_musicxml_initial_tempo](migrate.md#stage_musicxml_initial_tempo) · [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat) · [stage_musicxml_repeat](migrate.md#stage_musicxml_repeat)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L682) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## convert_core_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#convert_core_to_lite) · [JA](../../../../ja/sdk/reference/python/migrate.md#convert_core_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_core_to_lite)

**Cuándo usarla**　Comparte una partitura normal como archivo Lite más pequeño.

**Qué se obtiene**　Obtén Lite cuando la expansión pueda recuperar el contenido lógico original. Elige la entrada para un valor Core o para los bytes del archivo.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Convertir los bajos de núcleo independientes en Lite después de la validación lógica de la ruta redonda exacta.

~~~python
convert_core_to_lite(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**Llamada** `convert_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, locations=locations)`

**Devuelve** `LiteCoreConversion`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L53) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L3956)

## convert_core_to_lite_result

[EN](../../../../en/sdk/reference/python/migrate.md#convert_core_to_lite_result) · [JA](../../../../ja/sdk/reference/python/migrate.md#convert_core_to_lite_result) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_core_to_lite_result)

**Cuándo usarla**　Muestra un resultado de Core a Lite en la aplicación.

**Qué se obtiene**　Distinga conversión completa, parcial con omisiones autorizadas y rechazo. Use el informe existente para localizar pérdidas y rechazos.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Devuelve el candidato Lite o el informe de rechazo estructural de una partitura Core.

~~~python
convert_core_to_lite_result(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, locations: LiteConversionLocations, *, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...] | None=None) -> ConversionResult
~~~

**Llamada** `convert_core_to_lite_result(source, max_input_bytes, max_output_bytes, max_events, locations, omit_song_fields=omit_song_fields)`

**Devuelve** `ConversionResult`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L690) · [Contrato de la operación](../../API_REFERENCE.md#handle-a-core-to-lite-result) · [Ejemplo de uso](../../../../../../examples/sdk/lite-projection/result.py#L25)

## convert_lite_to_core

[EN](../../../../en/sdk/reference/python/migrate.md#convert_lite_to_core) · [JA](../../../../ja/sdk/reference/python/migrate.md#convert_lite_to_core) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_lite_to_core)

**Cuándo usarla**　Envía una canción Lite a otro DAW como archivo Core.

**Qué se obtiene**　Identifica el origen y el resultado y guarda los bytes de Core.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Serializar una expansión Lite y identificar ambos artefactos exactos.

~~~python
convert_lite_to_core(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**Llamada** `convert_lite_to_core(source, max_input_bytes, max_output_bytes, max_events, locations=locations)`

**Devuelve** `LiteCoreConversion`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L42) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/arrange.py#L27)

## convert_ostfp_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#convert_ostfp_to_lite) · [JA](../../../../ja/sdk/reference/python/migrate.md#convert_ostfp_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_ostfp_to_lite)

**Cuándo usarla**　Comprueba si una partitura empaquetada se puede intercambiar como Lite.

**Qué se obtiene**　Prueba la conversión indicando cómo tratar la envoltura y conserva la identidad del proyecto original.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Pasar a nadie para conservar la identidad del proyecto, o identificar explícitamente un rasgador dispensable.

~~~python
convert_ostfp_to_lite(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str | None, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**Llamada** `convert_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events, locations=locations)`

**Devuelve** `LiteCoreConversion`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L123) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L4111)

## convert_ostfp_to_lite_result

[EN](../../../../en/sdk/reference/python/migrate.md#convert_ostfp_to_lite_result) · [JA](../../../../ja/sdk/reference/python/migrate.md#convert_ostfp_to_lite_result) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_ostfp_to_lite_result)

**Cuándo usarla**　Consulta qué elementos de OSTFP no pueden conservarse en Lite.

**Qué se obtiene**　Obtenga el resultado y la identidad del archivo original. En caso de rechazo, distinga los hallazgos del Manifest y del Score.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Devuelve un candidato Lite o el informe de rechazo estructural del archivo de proyecto.

~~~python
convert_ostfp_to_lite_result(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str | None, max_output_bytes: int, max_events: int, locations: LiteConversionLocations, *, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...] | None=None) -> ConversionResult
~~~

**Llamada** `convert_ostfp_to_lite_result(source, limits, wrapper_project_id, max_output_bytes, max_events, locations, omit_song_fields=omit_song_fields)`

**Devuelve** `ConversionResult`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L704) · [Contrato de la operación](../../API_REFERENCE.md#handle-an-ostfp-to-lite-result) · [Ejemplo de uso](../../../../../../examples/sdk/lite-projection/result.py#L39)

## DraftAudioRenderMigrationDiagnostic

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorendermigrationdiagnostic) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorendermigrationdiagnostic) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorendermigrationdiagnostic)

**Cuándo usarla**　Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos.

**Qué se obtiene**　Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftAudioRenderMigrationDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L565)

## DraftAudioRenderMigrationValidation

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorendermigrationvalidation) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorendermigrationvalidation) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorendermigrationvalidation)

**Cuándo usarla**　Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos.

**Qué se obtiene**　Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftAudioRenderMigrationValidation
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `verified: tuple[DraftAudioRenderMigrationVerification, ...]` | — |
| `diagnostics: tuple[DraftAudioRenderMigrationDiagnostic, ...]` | — |
| `scope: str` | — |

**Usado por** [validate_draft_audio_render_migrations](migrate.md#validate_draft_audio_render_migrations) · [validate_draft_audio_render_score_edits](migrate.md#validate_draft_audio_render_score_edits)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L573)

## DraftAudioRenderMigrationVerification

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorendermigrationverification) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorendermigrationverification) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorendermigrationverification)

**Cuándo usarla**　Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos.

**Qué se obtiene**　Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftAudioRenderMigrationVerification
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `render_id: str` | — |
| `original_render_id: str` | — |
| `source_history_id: str` | — |
| `production_path: str` | — |
| `history_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |

**Usado por** [verify_draft_audio_render_migration](migrate.md#verify_draft_audio_render_migration) · [verify_draft_audio_render_score_edit](migrate.md#verify_draft_audio_render_score_edit)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L533)

## DraftAudioRenderProvenanceDiagnostic

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorenderprovenancediagnostic) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorenderprovenancediagnostic) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorenderprovenancediagnostic)

**Cuándo usarla**　Rastrea el origen de un render de audio a través de varias migraciones.

**Qué se obtiene**　Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftAudioRenderProvenanceDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `hop_index: int` | — |
| `render_id: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L813)

## DraftAudioRenderProvenanceHop

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorenderprovenancehop) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorenderprovenancehop) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorenderprovenancehop)

**Cuándo usarla**　Rastrea el origen de un render de audio a través de varias migraciones.

**Qué se obtiene**　Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftAudioRenderProvenanceHop
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `kind: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L808)

## DraftAudioRenderProvenanceInspection

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorenderprovenanceinspection) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorenderprovenanceinspection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorenderprovenanceinspection)

**Cuándo usarla**　Rastrea el origen de un render de audio a través de varias migraciones.

**Qué se obtiene**　Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftAudioRenderProvenanceInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `status: str` | — |
| `hops: tuple[DraftAudioRenderProvenanceHop, ...]` | — |
| `render_id: str` | — |
| `history_archive_bytes: int` | — |
| `history_expanded_bytes: int` | — |
| `diagnostic: DraftAudioRenderProvenanceDiagnostic \| None` | — |

**Usado por** [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L819)

## DraftAudioRenderProvenanceLimits

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorenderprovenancelimits) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorenderprovenancelimits) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorenderprovenancelimits)

**Cuándo usarla**　Rastrea el origen de un render de audio a través de varias migraciones.

**Qué se obtiene**　Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftAudioRenderProvenanceLimits
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `history_limits: OstfpLimits` | — |
| `max_hops: int` | — |
| `max_total_archive_bytes: int` | — |
| `max_total_expanded_bytes: int` | — |

**Usado por** [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L800)

## DraftCoreBaselineProjection

[EN](../../../../en/sdk/reference/python/migrate.md#draftcorebaselineprojection) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftcorebaselineprojection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftcorebaselineprojection)

**Cuándo usarla**　Envía una partitura 6.0 compatible a un DAW que lee 5.4.

**Qué se obtiene**　Obtén la proyección a Core 5.4 para los casos que permiten recuperar la partitura original al migrarla de nuevo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
DraftCoreBaselineProjection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: CoreInspection` | — |

**Usado por** [project_candidate_core_to_baseline](migrate.md#project_candidate_core_to_baseline) · [project_draft_core_to_baseline](migrate.md#project_draft_core_to_baseline)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1006)

## DraftHistoryProjectInspection

[EN](../../../../en/sdk/reference/python/migrate.md#drafthistoryprojectinspection) · [JA](../../../../ja/sdk/reference/python/migrate.md#drafthistoryprojectinspection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#drafthistoryprojectinspection)

**Cuándo usarla**　Examina un paquete 5.4 guardado en el historial del proyecto.

**Qué se obtiene**　Lee el ZIP histórico con un límite de tamaño independiente.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftHistoryProjectInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `entry: NativeHistoryEntry` | — |
| `project: OstfpMigrationSource` | — |
| `evidence_profiles: tuple[MigrationProfileDeclaration, ...]` | — |

**Usado por** [inspect_draft_history_project](migrate.md#inspect_draft_history_project)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L410)

## DraftHistorySnapshotInspection

[EN](../../../../en/sdk/reference/python/migrate.md#drafthistorysnapshotinspection) · [JA](../../../../ja/sdk/reference/python/migrate.md#drafthistorysnapshotinspection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#drafthistorysnapshotinspection)

**Cuándo usarla**　Abre desde el historial un proyecto de borrador justo antes de una edición.

**Qué se obtiene**　Selecciona y examina la instantánea deseada.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftHistorySnapshotInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `entry: NativeHistoryEntry` | — |
| `project: OstfpInspection` | — |

**Usado por** [inspect_draft_history_snapshot](migrate.md#inspect_draft_history_snapshot)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L461)

## DraftOstfpBaselineCompanionBlocker

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpbaselinecompanionblocker) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpbaselinecompanionblocker) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpbaselinecompanionblocker)

**Cuándo usarla**　Comprueba qué documentos auxiliares se pueden proyectar a 5.4.

**Qué se obtiene**　Identifica los documentos que impiden la proyección y sus motivos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftOstfpBaselineCompanionBlocker
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `code: str` | — |
| `path: str` | — |
| `role: str` | — |
| `version: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

**Usado por** [extract_draft_ostfp_baseline_blocked_companions](migrate.md#extract_draft_ostfp_baseline_blocked_companions)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1380)

## DraftOstfpBaselineCompanionInspection

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpbaselinecompanioninspection) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpbaselinecompanioninspection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpbaselinecompanioninspection)

**Cuándo usarla**　Comprueba qué documentos auxiliares se pueden proyectar a 5.4.

**Qué se obtiene**　Identifica los documentos que impiden la proyección y sus motivos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftOstfpBaselineCompanionInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `blockers: tuple[DraftOstfpBaselineCompanionBlocker, ...]` | — |
| `scope: str` | — |

**Usado por** [inspect_draft_ostfp_baseline_companions](migrate.md#inspect_draft_ostfp_baseline_companions)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1390)

## DraftOstfpBaselineProjection

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpbaselineprojection) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpbaselineprojection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpbaselineprojection)

**Cuándo usarla**　Abre un proyecto de producción compatible en una aplicación 5.4.

**Qué se obtiene**　Crea un paquete 5.4 con las referencias activas vinculadas de nuevo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftOstfpBaselineProjection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |
| `omitted_history_ids: tuple[str, ...]` | — |
| `prepared_session: BaselinePreparedSession \| None` | — |
| `archived_evidence: tuple['DraftOstfpBlockedCompanion', ...]` | — |

**Usado por** [project_candidate_ostfp_to_baseline](migrate.md#project_candidate_ostfp_to_baseline) · [project_draft_ostfp_to_baseline](migrate.md#project_draft_ostfp_to_baseline)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1368)

## DraftOstfpBlockedCompanion

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpblockedcompanion) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpblockedcompanion) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpblockedcompanion)

**Cuándo usarla**　Conserva los documentos auxiliares que no admite la proyección a 5.4.

**Qué se obtiene**　Extrae esos miembros junto con la identidad del ZIP original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftOstfpBlockedCompanion
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `blocker: _CompanionBlocker` | — |
| `bytes: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1432)

## DraftOstfpBlockedCompanionExtraction

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpblockedcompanionextraction) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpblockedcompanionextraction) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpblockedcompanionextraction)

**Cuándo usarla**　Conserva los documentos auxiliares que no admite la proyección a 5.4.

**Qué se obtiene**　Extrae esos miembros junto con la identidad del ZIP original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
DraftOstfpBlockedCompanionExtraction
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `entries: tuple[DraftOstfpBlockedCompanion[_CompanionBlocker], ...]` | — |
| `extracted_bytes: int` | — |
| `scope: str` | — |

**Usado por** [extract_draft_ostfp_baseline_blocked_companions](migrate.md#extract_draft_ostfp_baseline_blocked_companions) · [extract_ostfp_migration_review_companions](migrate.md#extract_ostfp_migration_review_companions)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1439)

## expand_lite

[EN](../../../../en/sdk/reference/python/migrate.md#expand_lite) · [JA](../../../../ja/sdk/reference/python/migrate.md#expand_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#expand_lite)

**Cuándo usarla**　Usa como partitura una canción Lite escrita con compases y acordes.

**Qué se obtiene**　Obtén una partitura Core con compases y acordes en intervalos de ticks. La operación sobre bytes conserva el archivo Lite original.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

![4 bar de progresión de chord en el marcador de la puntuación](../../../../../images/api/es/chord-chart.svg)

Al expandir cuatro compases Lite a Core, Am, F, C y G ocupan un compás de 3840 ticks cada uno. Usa el inicio y la duración para colocar cada nombre sobre la partitura.

Expandir un valor lógico JSON bajo un límite de evento de salida seleccionado por el llamador.

~~~python
expand_lite(value: object, max_events: int) -> dict[str, object]
~~~

**Llamada** `expand_lite(value, max_events)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L355) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion)

## expand_lite_bytes

[EN](../../../../en/sdk/reference/python/migrate.md#expand_lite_bytes) · [JA](../../../../ja/sdk/reference/python/migrate.md#expand_lite_bytes) · [ZH](../../../../zh/sdk/reference/python/migrate.md#expand_lite_bytes)

**Cuándo usarla**　Usa como partitura una canción Lite escrita con compases y acordes.

**Qué se obtiene**　Obtén una partitura Core con compases y acordes en intervalos de ticks. La operación sobre bytes conserva el archivo Lite original.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Expandir los bajos limitados Lite UTF-8 mientras se mantiene el artefato original exacto.

~~~python
expand_lite_bytes(source: bytes | bytearray, max_byte_length: int, max_events: int) -> LiteExpansion
~~~

**Llamada** `expand_lite_bytes(source, max_byte_length, max_events)`

**Devuelve** `LiteExpansion`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L21) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../examples/sdk/first-chart/chart.py#L11)

## extract_draft_ostfp_baseline_blocked_companions

[EN](../../../../en/sdk/reference/python/migrate.md#extract_draft_ostfp_baseline_blocked_companions) · [JA](../../../../ja/sdk/reference/python/migrate.md#extract_draft_ostfp_baseline_blocked_companions) · [ZH](../../../../zh/sdk/reference/python/migrate.md#extract_draft_ostfp_baseline_blocked_companions)

**Cuándo usarla**　Conserva los documentos auxiliares que no admite la proyección a 5.4.

**Qué se obtiene**　Extrae esos miembros junto con la identidad del ZIP original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Conserva los bytes de compañeros bloqueados junto con su identidad ZIP exacta.

~~~python
extract_draft_ostfp_baseline_blocked_companions(source: bytes | bytearray, limits: OstfpLimits, max_extracted_bytes: int) -> DraftOstfpBlockedCompanionExtraction[DraftOstfpBaselineCompanionBlocker]
~~~

**Llamada** `extract_draft_ostfp_baseline_blocked_companions(source, limits, max_extracted_bytes)`

**Devuelve** `DraftOstfpBlockedCompanionExtraction[DraftOstfpBaselineCompanionBlocker]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1447) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## extract_ostfp_migration_evidence

[EN](../../../../en/sdk/reference/python/migrate.md#extract_ostfp_migration_evidence) · [JA](../../../../ja/sdk/reference/python/migrate.md#extract_ostfp_migration_evidence) · [ZH](../../../../zh/sdk/reference/python/migrate.md#extract_ostfp_migration_evidence)

**Cuándo usarla**　Identifica qué pruebas hay que reemitir después de migrar.

**Qué se obtiene**　Coteja los materiales de origen, las referencias y los recursos para extraer las pruebas registradas en 5.4.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Lea los miembros de la base de evidencia exactas que requieren una revisión explícita para el proyecto de migración.

~~~python
extract_ostfp_migration_evidence(source: bytes | bytearray, limits: OstfpLimits) -> OstfpMigrationEvidenceExtraction
~~~

**Llamada** `extract_ostfp_migration_evidence(source, limits)`

**Devuelve** `OstfpMigrationEvidenceExtraction`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L107) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1193)

## extract_ostfp_migration_review_companions

[EN](../../../../en/sdk/reference/python/migrate.md#extract_ostfp_migration_review_companions) · [JA](../../../../ja/sdk/reference/python/migrate.md#extract_ostfp_migration_review_companions) · [ZH](../../../../zh/sdk/reference/python/migrate.md#extract_ostfp_migration_review_companions)

**Cuándo usarla**　Conserva los documentos auxiliares que requieren revisión humana tras la migración.

**Qué se obtiene**　Extrae los bytes originales de los miembros 5.4 correspondientes antes de volver a vincular las referencias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Extraer los miembros de la línea de base exacta que necesitan revisar antes de diseñar un rebinding.

~~~python
extract_ostfp_migration_review_companions(source: bytes | bytearray, limits: OstfpLimits, max_extracted_bytes: int) -> DraftOstfpBlockedCompanionExtraction[MigrationBlocker]
~~~

**Llamada** `extract_ostfp_migration_review_companions(source, limits, max_extracted_bytes)`

**Devuelve** `DraftOstfpBlockedCompanionExtraction[MigrationBlocker]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1457) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L3211)

## HistoricalGenerationCandidate

[EN](../../../../en/sdk/reference/python/migrate.md#historicalgenerationcandidate) · [JA](../../../../ja/sdk/reference/python/migrate.md#historicalgenerationcandidate) · [ZH](../../../../zh/sdk/reference/python/migrate.md#historicalgenerationcandidate)

**Cuándo usarla**　Rastrea la solicitud y el candidato que dieron origen al Context de generación.

**Qué se obtiene**　Relaciona el candidato anterior elegido con las pruebas del nuevo Context.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
HistoricalGenerationCandidate
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `document_path: str` | — |
| `candidate_id: str` | — |
| `request_id: str \| None` | — |
| `base: HistoricalGenerationContext \| None` | — |
| `output: HistoricalGenerationContext \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L156)

## HistoricalGenerationContext

[EN](../../../../en/sdk/reference/python/migrate.md#historicalgenerationcontext) · [JA](../../../../ja/sdk/reference/python/migrate.md#historicalgenerationcontext) · [ZH](../../../../zh/sdk/reference/python/migrate.md#historicalgenerationcontext)

**Cuándo usarla**　Rastrea la solicitud y el candidato que dieron origen al Context de generación.

**Qué se obtiene**　Relaciona el candidato anterior elegido con las pruebas del nuevo Context.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
HistoricalGenerationContext
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `document_path: str` | — |
| `context_id: str` | — |
| `was_active: bool` | — |
| `project_resource_id: str` | — |
| `snapshot_identity: ArtifactIdentity \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L138)

## HistoricalGenerationRequest

[EN](../../../../en/sdk/reference/python/migrate.md#historicalgenerationrequest) · [JA](../../../../ja/sdk/reference/python/migrate.md#historicalgenerationrequest) · [ZH](../../../../zh/sdk/reference/python/migrate.md#historicalgenerationrequest)

**Cuándo usarla**　Rastrea la solicitud y el candidato que dieron origen al Context de generación.

**Qué se obtiene**　Relaciona el candidato anterior elegido con las pruebas del nuevo Context.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
HistoricalGenerationRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `document_path: str` | — |
| `request_id: str` | — |
| `base: HistoricalGenerationContext \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L148)

## inspect_draft_audio_render_provenance

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_draft_audio_render_provenance) · [JA](../../../../ja/sdk/reference/python/migrate.md#inspect_draft_audio_render_provenance) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_draft_audio_render_provenance)

**Cuándo usarla**　Rastrea el origen de un render de audio a través de varias migraciones.

**Qué se obtiene**　Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Siga la cadena declarada de uno render bajo los límites de la historia independiente y cumulativa.

~~~python
inspect_draft_audio_render_provenance(draft: OstfpInspection, render_id: str, limits: DraftAudioRenderProvenanceLimits) -> DraftAudioRenderProvenanceInspection
~~~

**Llamada** `inspect_draft_audio_render_provenance(draft, render_id, limits)`

**Devuelve** `DraftAudioRenderProvenanceInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L828) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_history_project

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_draft_history_project) · [JA](../../../../ja/sdk/reference/python/migrate.md#inspect_draft_history_project) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_draft_history_project)

**Cuándo usarla**　Examina un paquete 5.4 guardado en el historial del proyecto.

**Qué se obtiene**　Lee el ZIP histórico con un límite de tamaño independiente.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Explicitamente se abre un proyecto de base histórico bajo los límites independientes de ZIP.

~~~python
inspect_draft_history_project(draft: OstfpInspection, history_id: str, limits: OstfpLimits) -> DraftHistoryProjectInspection
~~~

**Llamada** `inspect_draft_history_project(draft, history_id, limits)`

**Devuelve** `DraftHistoryProjectInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L416) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_history_snapshot

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_draft_history_snapshot) · [JA](../../../../ja/sdk/reference/python/migrate.md#inspect_draft_history_snapshot) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_draft_history_snapshot)

**Cuándo usarla**　Abre desde el historial un proyecto de borrador justo antes de una edición.

**Qué se obtiene**　Selecciona y examina la instantánea deseada.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Explicitamente abrir un proyecto de proyecto registrado pre-edit bajo los límites independientes de ZIP.

~~~python
inspect_draft_history_snapshot(draft: OstfpInspection, history_id: str, limits: OstfpLimits) -> DraftHistorySnapshotInspection
~~~

**Llamada** `inspect_draft_history_snapshot(draft, history_id, limits)`

**Devuelve** `DraftHistorySnapshotInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L466) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_ostfp_baseline_companions

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_draft_ostfp_baseline_companions) · [JA](../../../../ja/sdk/reference/python/migrate.md#inspect_draft_ostfp_baseline_companions) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_draft_ostfp_baseline_companions)

**Cuándo usarla**　Comprueba qué documentos auxiliares se pueden proyectar a 5.4.

**Qué se obtiene**　Identifica los documentos que impiden la proyección y sus motivos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Inspecciona la compatibilidad del compañero sin construir un paquete de base.

~~~python
inspect_draft_ostfp_baseline_companions(source: bytes | bytearray, limits: OstfpLimits) -> DraftOstfpBaselineCompanionInspection
~~~

**Llamada** `inspect_draft_ostfp_baseline_companions(source, limits)`

**Devuelve** `DraftOstfpBaselineCompanionInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1421) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## inspect_migrated_generation_lineage

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_migrated_generation_lineage) · [JA](../../../../ja/sdk/reference/python/migrate.md#inspect_migrated_generation_lineage) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_migrated_generation_lineage)

**Cuándo usarla**　Rastrea la solicitud y el candidato que dieron origen al Context de generación.

**Qué se obtiene**　Relaciona el candidato anterior elegido con las pruebas del nuevo Context.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

Asociar un nuevo proyecto de evidencia de contexto con un candidato histórico explicitamente seleccionado.

~~~python
inspect_migrated_generation_lineage(source: bytes | bytearray, limits: OstfpLimits, draft: bytes | bytearray, draft_limits: OstfpLimits, context: bytes | bytearray, max_context_bytes: int, *, candidate_id: str, context_role: str, snapshot_limits: OstfpLimits) -> dict[str, object]
~~~

**Llamada** `inspect_migrated_generation_lineage(source, limits, draft, draft_limits, context, max_context_bytes, candidate_id=candidate_id, context_role=context_role, snapshot_limits=snapshot_limits)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L289) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1341)

## LiteCollapseError

[EN](../../../../en/sdk/reference/python/migrate.md#litecollapseerror) · [JA](../../../../ja/sdk/reference/python/migrate.md#litecollapseerror) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litecollapseerror)

**Cuándo usarla**　Explica qué partes de una partitura no se pueden enviar como Lite.

**Qué se obtiene**　Consulta los elementos no representables y los motivos para decidir si conviene enviar la partitura Core.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite)

~~~python
LiteCollapseError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, pointer: str, reason: LiteCollapseReason, document_path: str \| None=None, issues: tuple[LiteCollapseIssue, ...] \| None=None, truncated: bool=False) -> None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L472) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion)

## LiteCollapseIssue

[EN](../../../../en/sdk/reference/python/migrate.md#litecollapseissue) · [JA](../../../../ja/sdk/reference/python/migrate.md#litecollapseissue) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litecollapseissue)

**Cuándo usarla**　Explica qué partes de una partitura no se pueden enviar como Lite.

**Qué se obtiene**　Consulta los elementos no representables y los motivos para decidir si conviene enviar la partitura Core.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite)

~~~python
LiteCollapseIssue
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `pointer: str` | — |
| `reason: LiteCollapseReason` | — |
| `document_path: str \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L463)

## LiteCollapseReason

[EN](../../../../en/sdk/reference/python/migrate.md#litecollapsereason) · [JA](../../../../ja/sdk/reference/python/migrate.md#litecollapsereason) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litecollapsereason)

**Cuándo usarla**　Explica qué partes de una partitura no se pueden enviar como Lite.

**Qué se obtiene**　Consulta los elementos no representables y los motivos para decidir si conviene enviar la partitura Core.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite)

~~~python
LiteCollapseReason = Literal['outside-subset', 'source-member', 'missing-member', 'array-length', 'different-value']
~~~

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L459)

## LiteConversionLocations

[EN](../../../../en/sdk/reference/python/migrate.md#liteconversionlocations) · [JA](../../../../ja/sdk/reference/python/migrate.md#liteconversionlocations) · [ZH](../../../../zh/sdk/reference/python/migrate.md#liteconversionlocations)

**Cuándo usarla**　Envía una canción Lite a otro DAW como archivo Core.

**Qué se obtiene**　Identifica el origen y el resultado y guarda los bytes de Core.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
LiteConversionLocations
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `source_uri: str` | — |
| `output_uri: str` | — |

**Usado por** [convert_core_to_lite](migrate.md#convert_core_to_lite) · [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_lite_to_core](migrate.md#convert_lite_to_core) · [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L28) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion)

## LiteCoreConversion

[EN](../../../../en/sdk/reference/python/migrate.md#litecoreconversion) · [JA](../../../../ja/sdk/reference/python/migrate.md#litecoreconversion) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litecoreconversion)

**Cuándo usarla**　Envía una canción Lite a otro DAW como archivo Core.

**Qué se obtiene**　Identifica el origen y el resultado y guarda los bytes de Core.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
LiteCoreConversion
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `source_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |
| `report: dict[str, object] \| None` | — |

**Usado por** [convert_core_to_lite](migrate.md#convert_core_to_lite) · [convert_lite_to_core](migrate.md#convert_lite_to_core) · [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) · [project_core_to_lite](migrate.md#project_core_to_lite) · [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L34)

## LiteExpansion

[EN](../../../../en/sdk/reference/python/migrate.md#liteexpansion) · [JA](../../../../ja/sdk/reference/python/migrate.md#liteexpansion) · [ZH](../../../../zh/sdk/reference/python/migrate.md#liteexpansion)

**Cuándo usarla**　Usa como partitura una canción Lite escrita con compases y acordes.

**Qué se obtiene**　Obtén una partitura Core con compases y acordes en intervalos de ticks. La operación sobre bytes conserva el archivo Lite original.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
LiteExpansion
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `core: dict[str, object]` | — |

**Usado por** [expand_lite_bytes](migrate.md#expand_lite_bytes)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L16)

## LiteOmittedSongField

[EN](../../../../en/sdk/reference/python/migrate.md#liteomittedsongfield) · [JA](../../../../ja/sdk/reference/python/migrate.md#liteomittedsongfield) · [ZH](../../../../zh/sdk/reference/python/migrate.md#liteomittedsongfield)

**Cuándo usarla**　Permite omitir ciertos datos de la canción al intercambiarla en Lite.

**Qué se obtiene**　Proyecta con las omisiones de Song permitidas expresamente. Usa la conversión estricta si el viaje de ida y vuelta debe conservar todo.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
LiteOmittedSongField = Literal['subtitle', 'description', 'languages']
~~~

**Usado por** [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) · [project_core_to_lite](migrate.md#project_core_to_lite) · [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L65)

## LiteWindowNote

[EN](../../../../en/sdk/reference/python/migrate.md#litewindownote) · [JA](../../../../ja/sdk/reference/python/migrate.md#litewindownote) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litewindownote)

**Cuándo usarla**　Lee solo las notas melódicas que se solapan con los compases visibles de una partitura Lite.

**Qué se obtiene**　Obtén los ticks inicial y final a 960 PPQ, la altura y la velocidad MIDI si se indicó.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite)

~~~python
LiteWindowNote
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `pitch: int` | — |
| `velocity: int \| None` | — |

**Usado por** [read_lite_note_window](migrate.md#read_lite_note_window)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite_note_window.py#L8)

## matches_migration_history_member

[EN](../../../../en/sdk/reference/python/migrate.md#matches_migration_history_member) · [JA](../../../../ja/sdk/reference/python/migrate.md#matches_migration_history_member) · [ZH](../../../../zh/sdk/reference/python/migrate.md#matches_migration_history_member)

**Cuándo usarla**　Verifica que un archivo del historial sea el original registrado.

**Qué se obtiene**　Compara la identidad declarada con los bytes reales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Compare a un miembro de la historia ya vinculado con su declaración exacta de identidad.

~~~python
matches_migration_history_member(member: ByteSequence, expected: ArtifactIdentity) -> bool
~~~

**Llamada** `matches_migration_history_member(member, expected)`

**Devuelve** `bool`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L403) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## migrate_core_to_native_draft

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_core_to_native_draft) · [JA](../../../../ja/sdk/reference/python/migrate.md#migrate_core_to_native_draft) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_core_to_native_draft)

**Cuándo usarla**　Migra una partitura 5.4 suelta a un formato de borrador 6.0 compatible.

**Qué se obtiene**　Identifica y conserva tanto el Core migrado como el material 5.4 original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Migra un 5.4 Cuerpo y devolver ambos artefactos exactos.

~~~python
migrate_core_to_native_draft(source: bytes | bytearray, max_byte_length: int) -> NativeCoreMigration
~~~

**Llamada** `migrate_core_to_native_draft(source, max_byte_length)`

**Devuelve** `NativeCoreMigration`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L962) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/arrange.py#L28)

## migrate_core_with_supplied_resources

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_core_with_supplied_resources) · [JA](../../../../ja/sdk/reference/python/migrate.md#migrate_core_with_supplied_resources) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_core_with_supplied_resources)

**Cuándo usarla**　Migrar un archivo antiguo con las grabaciones disponibles

**Qué se obtiene**　Comprueba cada recurso por ID y recupera el archivo convertido con sus URI relativas y los archivos comprobados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Comprobar dos WAV de la misma duración](../../../../../images/workshop/es/recording-identity.svg)

Las dos tomas de Daybreak duran 15 segundos. Difieren en el cuarto compás y solo la original coincide con el hash guardado.

Migra un archivo Core 5.4 independiente a 6.0 con los bytes elegidos por el anfitrión para cada recurso.

~~~python
migrate_core_with_supplied_resources(source: bytes | bytearray, supplied_resources: dict[str, bytes | bytearray], max_score_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int) -> dict[str, object]
~~~

**Llamada** `migrate_core_with_supplied_resources(source, supplied_resources, max_score_bytes, max_resource_bytes, max_total_resource_bytes)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L916) · [Contrato de la operación](../../API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/upgrade-with-media.py#L9)

## migrate_draft_core_to_candidate

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_draft_core_to_candidate) · [JA](../../../../ja/sdk/reference/python/migrate.md#migrate_draft_core_to_candidate) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_draft_core_to_candidate)

**Cuándo usarla**　Migra una partitura o paquete de borrador al formato candidato posterior.

**Qué se obtiene**　Obtén la salida candidata para el subconjunto compatible. Los miembros del paquete ajenos al cambio conservan sus bytes originales.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Convertir un diseño único de Cuerpo en el subset verificado compatible con la base.

~~~python
migrate_draft_core_to_candidate(source: bytes | bytearray, max_byte_length: int) -> NativeCoreMigration
~~~

**Llamada** `migrate_draft_core_to_candidate(source, max_byte_length)`

**Devuelve** `NativeCoreMigration`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L990) · [Contrato de la operación](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/arrange.py#L29)

## migrate_draft_ostfp_to_candidate

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_draft_ostfp_to_candidate) · [JA](../../../../ja/sdk/reference/python/migrate.md#migrate_draft_ostfp_to_candidate) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_draft_ostfp_to_candidate)

**Cuándo usarla**　Migra una partitura o paquete de borrador al formato candidato posterior.

**Qué se obtiene**　Obtén la salida candidata para el subconjunto compatible. Los miembros del paquete ajenos al cambio conservan sus bytes originales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Convertir un proyecto de OSTFP, manteniendo su ZIP original y los bytes de miembro inalterados.

~~~python
migrate_draft_ostfp_to_candidate(source: bytes | bytearray, limits: OstfpLimits, *, reissue_audio_renders: bool=False) -> CandidateOstfpMigration
~~~

**Llamada** `migrate_draft_ostfp_to_candidate(source, limits, reissue_audio_renders=reissue_audio_renders)`

**Devuelve** `CandidateOstfpMigration`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1180) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/compare-high-pass-biquad.py#L74)

## migrate_ostfp_to_native_draft

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_ostfp_to_native_draft) · [JA](../../../../ja/sdk/reference/python/migrate.md#migrate_ostfp_to_native_draft) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_ostfp_to_native_draft)

**Cuándo usarla**　Crea un paquete de borrador a partir de un proyecto 5.4.

**Qué se obtiene**　Obtén el ZIP migrado para una versión compatible y rastrea su origen.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Escriba y reabre el proyecto de migración 1 de un paquete de base elegible.

~~~python
migrate_ostfp_to_native_draft(source: bytes | bytearray, limits: OstfpLimits, *, reissue_audio_renders: bool=False, archive_reproducibility_path: str | None=None, archive_generation_path: str | None=None, archive_optional_supplement_path: str | None=None) -> NativeOstfpMigration
~~~

**Llamada** `migrate_ostfp_to_native_draft(source, limits, reissue_audio_renders=reissue_audio_renders, archive_reproducibility_path=archive_reproducibility_path, archive_generation_path=archive_generation_path, archive_optional_supplement_path=archive_optional_supplement_path)`

**Devuelve** `NativeOstfpMigration`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1088) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/compare-high-pass-biquad.py#L73)

## MigratedGenerationContext

[EN](../../../../en/sdk/reference/python/migrate.md#migratedgenerationcontext) · [JA](../../../../ja/sdk/reference/python/migrate.md#migratedgenerationcontext) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migratedgenerationcontext)

**Cuándo usarla**　Usa una canción migrada como entrada de una nueva solicitud de generación.

**Qué se obtiene**　Crea un nuevo Context cotejado con la instantánea anterior.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
MigratedGenerationContext
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `historical: HistoricalGenerationContext` | — |
| `migration: 'NativeOstfpMigration'` | — |
| `context: ByteSequence` | — |
| `context_identity: ArtifactIdentity` | — |

**Usado por** [author_migrated_generation_context](migrate.md#author_migrated_generation_context)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L256)

## MigratedGenerationRequest

[EN](../../../../en/sdk/reference/python/migrate.md#migratedgenerationrequest) · [JA](../../../../ja/sdk/reference/python/migrate.md#migratedgenerationrequest) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migratedgenerationrequest)

**Cuándo usarla**　Emite una solicitud de generación para el Context migrado.

**Qué se obtiene**　Conserva por separado la nueva Request y su relación con la solicitud anterior.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
MigratedGenerationRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `lineage: dict[str, object]` | — |
| `binding: dict[str, object]` | — |
| `request: ByteSequence` | — |
| `request_identity: ArtifactIdentity` | — |

**Usado por** [author_migrated_generation_request](migrate.md#author_migrated_generation_request)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L345)

## MigratedReproducibilitySubject

[EN](../../../../en/sdk/reference/python/migrate.md#migratedreproducibilitysubject) · [JA](../../../../ja/sdk/reference/python/migrate.md#migratedreproducibilitysubject) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migratedreproducibilitysubject)

**Cuándo usarla**　Conserva el historial de reproducibilidad al cambiar la versión de un archivo.

**Qué se obtiene**　Conserva la observación previa en el historial y emite para el nuevo destino una declaración pendiente de verificación.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

~~~python
MigratedReproducibilitySubject
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `migration: NativeOstfpMigration` | — |
| `evidence: ByteSequence` | — |
| `evidence_identity: ArtifactIdentity` | — |
| `historical_document_identity: ArtifactIdentity` | — |

**Usado por** [author_migrated_reproducibility_subject](migrate.md#author_migrated_reproducibility_subject)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1320)

## MusicXmlInitialTempoPreview

[EN](../../../../en/sdk/reference/python/migrate.md#musicxmlinitialtempopreview) · [JA](../../../../ja/sdk/reference/python/migrate.md#musicxmlinitialtempopreview) · [ZH](../../../../zh/sdk/reference/python/migrate.md#musicxmlinitialtempopreview)

**Cuándo usarla**　Revisar el tempo inicial de MusicXML antes de importarlo en Core.

**Qué se obtiene**　Revisa el tempo de reproducción e impreso, ambas identidades y las ubicaciones de los elementos omitidos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Datos de revisión e identidades de las dos entradas.

~~~python
MusicXmlInitialTempoPreview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `baseSha256: str` | — |
| `sourceSha256: str` | — |
| `source: dict[str, object]` | — |
| `diagnostics: list[dict[str, object]]` | — |
| `playback: dict[str, object]` | — |
| `notation: dict[str, object]` | — |

**Usado por** [preview_musicxml_initial_tempo](migrate.md#preview_musicxml_initial_tempo)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L20)

## MusicXmlOstfpRepeatPreview

[EN](../../../../en/sdk/reference/python/migrate.md#musicxmlostfprepeatpreview) · [JA](../../../../ja/sdk/reference/python/migrate.md#musicxmlostfprepeatpreview) · [ZH](../../../../zh/sdk/reference/python/migrate.md#musicxmlostfprepeatpreview)

**Cuándo usarla**　Revisar una repetición de MusicXML antes de importarla en OSTFP.

**Qué se obtiene**　Revisar la correspondencia de compases, el orden de las visitas, los miembros afectados y los intervalos de grabación cuando corresponda.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Revisar un plan finito, su archivo y las grabaciones que utilizará.

~~~python
MusicXmlOstfpRepeatPreview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `kind: Literal['MusicXMLRepeatPackagePreview']` | — |
| `packageSha256: str` | — |
| `changedMembers: list[str]` | — |
| `recordingReview: NotRequired[dict[str, list[dict[str, object]]]]` | — |

**Usado por** [preview_musicxml_ostfp_repeat](migrate.md#preview_musicxml_ostfp_repeat) · [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L21)

## MusicXmlRepeatPreview

[EN](../../../../en/sdk/reference/python/migrate.md#musicxmlrepeatpreview) · [JA](../../../../ja/sdk/reference/python/migrate.md#musicxmlrepeatpreview) · [ZH](../../../../zh/sdk/reference/python/migrate.md#musicxmlrepeatpreview)

**Cuándo usarla**　Revisar una repetición de MusicXML antes de importarla a un Core existente.

**Qué se obtiene**　Consulte el mapa de compases, el orden de los Visit y los SHA-256 de las tres entradas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Revise el plan finito propuesto y las entradas exactas de XML, Core y mapa de compases.

~~~python
MusicXmlRepeatPreview
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `kind: Literal['MusicXMLRepeatImportPreview']` | — |

**Usado por** [preview_musicxml_repeat](migrate.md#preview_musicxml_repeat) · [stage_musicxml_repeat](migrate.md#stage_musicxml_repeat)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L31) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

## MusicXmlTempoError

[EN](../../../../en/sdk/reference/python/migrate.md#musicxmltempoerror) · [JA](../../../../ja/sdk/reference/python/migrate.md#musicxmltempoerror) · [ZH](../../../../zh/sdk/reference/python/migrate.md#musicxmltempoerror)

**Cuándo usarla**　Identificar por qué falló la importación del tempo MusicXML.

**Qué se obtiene**　Usa el código para distinguir entradas no válidas, cambios tras la vista previa y conflictos de tempo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Diagnóstico de la operación de tempo inicial de MusicXML.

~~~python
MusicXmlTempoError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `code: str` | — |
| `__init__(self, code: str, message: str) -> None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_musicxml.py#L18) · [Contrato de la operación](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## NativeCoreMigration

[EN](../../../../en/sdk/reference/python/migrate.md#nativecoremigration) · [JA](../../../../ja/sdk/reference/python/migrate.md#nativecoremigration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#nativecoremigration)

**Cuándo usarla**　Migra una partitura 5.4 suelta a un formato de borrador 6.0 compatible.

**Qué se obtiene**　Identifica y conserva tanto el Core migrado como el material 5.4 original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~python
NativeCoreMigration
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: CoreInspection` | — |

**Usado por** [migrate_core_to_native_draft](migrate.md#migrate_core_to_native_draft) · [migrate_draft_core_to_candidate](migrate.md#migrate_draft_core_to_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L908)

## NativeOstfpMigration

[EN](../../../../en/sdk/reference/python/migrate.md#nativeostfpmigration) · [JA](../../../../ja/sdk/reference/python/migrate.md#nativeostfpmigration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#nativeostfpmigration)

**Cuándo usarla**　Crea un paquete de borrador a partir de un proyecto 5.4.

**Qué se obtiene**　Obtén el ZIP migrado para una versión compatible y rastrea su origen.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
NativeOstfpMigration
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**Usado por** [migrate_ostfp_to_native_draft](migrate.md#migrate_ostfp_to_native_draft)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1048)

## NativeOstfpMigrationPlan

[EN](../../../../en/sdk/reference/python/migrate.md#nativeostfpmigrationplan) · [JA](../../../../ja/sdk/reference/python/migrate.md#nativeostfpmigrationplan) · [ZH](../../../../zh/sdk/reference/python/migrate.md#nativeostfpmigrationplan)

**Cuándo usarla**　Comprueba si un proyecto 5.4 cumple las condiciones de migración.

**Qué se obtiene**　Evalúa la aptitud y el alcance conservando el ZIP original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
NativeOstfpMigrationPlan
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `history_identity: ArtifactIdentity` | — |
| `eligible: bool` | — |
| `blockers: tuple[MigrationBlocker, ...]` | — |
| `reissue_audio_renders: bool` | — |
| `archive_reproducibility_path: str \| None` | — |
| `archive_generation_path: str \| None` | — |
| `archive_optional_supplement_path: str \| None` | — |
| `target_score_version: str` | — |
| `target_package_version: str` | — |

**Usado por** [plan_native_ostfp_migration](migrate.md#plan_native_ostfp_migration)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L39)

## OstfpGenerationReissuePlan

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpgenerationreissueplan) · [JA](../../../../ja/sdk/reference/python/migrate.md#ostfpgenerationreissueplan) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpgenerationreissueplan)

**Cuándo usarla**　Prepara la revinculación de solicitudes o documentos Context anteriores tras la migración.

**Qué se obtiene**　Consulta el historial de solicitudes y sus materiales para elegir qué reemitir.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
OstfpGenerationReissuePlan
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `contexts: tuple[HistoricalGenerationContext, ...]` | — |
| `requests: tuple[HistoricalGenerationRequest, ...]` | — |
| `candidates: tuple[HistoricalGenerationCandidate, ...]` | — |

**Usado por** [plan_ostfp_generation_reissue](migrate.md#plan_ostfp_generation_reissue)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L166)

## OstfpMigrationEvidence

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpmigrationevidence) · [JA](../../../../ja/sdk/reference/python/migrate.md#ostfpmigrationevidence) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpmigrationevidence)

**Cuándo usarla**　Identifica qué pruebas hay que reemitir después de migrar.

**Qué se obtiene**　Coteja los materiales de origen, las referencias y los recursos para extraer las pruebas registradas en 5.4.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

~~~python
OstfpMigrationEvidence
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `path: str` | — |
| `original: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |
| `resources: tuple[OstfpMigrationEvidenceResource, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L94)

## OstfpMigrationEvidenceBinding

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpmigrationevidencebinding) · [JA](../../../../ja/sdk/reference/python/migrate.md#ostfpmigrationevidencebinding) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpmigrationevidencebinding)

**Cuándo usarla**　Identifica qué pruebas hay que reemitir después de migrar.

**Qué se obtiene**　Coteja los materiales de origen, las referencias y los recursos para extraer las pruebas registradas en 5.4.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

~~~python
OstfpMigrationEvidenceBinding
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `asset_id: str` | — |
| `asset_path: str` | — |
| `original: ByteSequence` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L75)

## OstfpMigrationEvidenceExtraction

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpmigrationevidenceextraction) · [JA](../../../../ja/sdk/reference/python/migrate.md#ostfpmigrationevidenceextraction) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpmigrationevidenceextraction)

**Cuándo usarla**　Identifica qué pruebas hay que reemitir después de migrar.

**Qué se obtiene**　Coteja los materiales de origen, las referencias y los recursos para extraer las pruebas registradas en 5.4.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

~~~python
OstfpMigrationEvidenceExtraction
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `evidence: tuple[OstfpMigrationEvidence, ...]` | — |

**Usado por** [extract_ostfp_migration_evidence](migrate.md#extract_ostfp_migration_evidence)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L102)

## OstfpMigrationEvidenceResource

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpmigrationevidenceresource) · [JA](../../../../ja/sdk/reference/python/migrate.md#ostfpmigrationevidenceresource) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpmigrationevidenceresource)

**Cuándo usarla**　Identifica qué pruebas hay que reemitir después de migrar.

**Qué se obtiene**　Coteja los materiales de origen, las referencias y los recursos para extraer las pruebas registradas en 5.4.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

~~~python
OstfpMigrationEvidenceResource
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `resource_id: str` | — |
| `resource_kind: str` | — |
| `kind: str` | — |
| `uri: str` | — |
| `identity: ArtifactIdentity` | — |
| `media_type: str` | — |
| `dependencies: tuple[str, ...]` | — |
| `binding: OstfpMigrationEvidenceBinding \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L82)

## plan_native_ostfp_migration

[EN](../../../../en/sdk/reference/python/migrate.md#plan_native_ostfp_migration) · [JA](../../../../ja/sdk/reference/python/migrate.md#plan_native_ostfp_migration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#plan_native_ostfp_migration)

**Cuándo usarla**　Comprueba si un proyecto 5.4 cumple las condiciones de migración.

**Qué se obtiene**　Evalúa la aptitud y el alcance conservando el ZIP original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Determina la elegibilidad del prototipo de paquete sin escribirlo o reincorporarlo.

~~~python
plan_native_ostfp_migration(source: OstfpMigrationSource, *, reissue_audio_renders: bool=False, archive_reproducibility_path: str | None=None, archive_generation_path: str | None=None, archive_optional_supplement_path: str | None=None) -> NativeOstfpMigrationPlan
~~~

**Llamada** `plan_native_ostfp_migration(source, reissue_audio_renders=reissue_audio_renders, archive_reproducibility_path=archive_reproducibility_path, archive_generation_path=archive_generation_path, archive_optional_supplement_path=archive_optional_supplement_path)`

**Devuelve** `NativeOstfpMigrationPlan`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L52) · [Contrato de la operación](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L630)

## plan_ostfp_generation_reissue

[EN](../../../../en/sdk/reference/python/migrate.md#plan_ostfp_generation_reissue) · [JA](../../../../ja/sdk/reference/python/migrate.md#plan_ostfp_generation_reissue) · [ZH](../../../../zh/sdk/reference/python/migrate.md#plan_ostfp_generation_reissue)

**Cuándo usarla**　Prepara la revinculación de solicitudes o documentos Context anteriores tras la migración.

**Qué se obtiene**　Consulta el historial de solicitudes y sus materiales para elegir qué reemitir.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

Inspectar los contextos históricos de la generación antes de que cualquier proyecto de evidencia sea reeditado.

~~~python
plan_ostfp_generation_reissue(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits) -> OstfpGenerationReissuePlan
~~~

**Llamada** `plan_ostfp_generation_reissue(source, limits, snapshot_limits)`

**Devuelve** `OstfpGenerationReissuePlan`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L191) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1213)

## preview_musicxml_initial_tempo

[EN](../../../../en/sdk/reference/python/migrate.md#preview_musicxml_initial_tempo) · [JA](../../../../ja/sdk/reference/python/migrate.md#preview_musicxml_initial_tempo) · [ZH](../../../../zh/sdk/reference/python/migrate.md#preview_musicxml_initial_tempo)

**Cuándo usarla**　Revisar el tempo inicial de MusicXML antes de importarlo en Core.

**Qué se obtiene**　Revisa el tempo de reproducción e impreso, ambas identidades y las ubicaciones de los elementos omitidos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Previsualiza el tempo inicial de MusicXML 4.0 en OSTF Core 6.0.0.

~~~python
preview_musicxml_initial_tempo(xml: bytes | bytearray, score: bytes | bytearray, *, measure_id: str | None=None, mark_id: str | None=None) -> MusicXmlInitialTempoPreview
~~~

**Llamada** `preview_musicxml_initial_tempo(xml, score, measure_id=measure_id, mark_id=mark_id)`

**Devuelve** `MusicXmlInitialTempoPreview`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L41) · [Contrato de la operación](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/emit_tempo_conversion_cases.py#L39)

## preview_musicxml_ostfp_repeat

[EN](../../../../en/sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat) · [JA](../../../../ja/sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat) · [ZH](../../../../zh/sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat)

**Cuándo usarla**　Revisar una repetición de MusicXML antes de importarla en OSTFP.

**Qué se obtiene**　Revisar la correspondencia de compases, el orden de las visitas, los miembros afectados y los intervalos de grabación cuando corresponda.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Revisar la repetición y los cambios en los miembros de OSTFP antes de aprobarlos.

~~~python
preview_musicxml_ostfp_repeat(xml: bytes | bytearray, package: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, review_recordings: bool=False) -> MusicXmlOstfpRepeatPreview
~~~

**Llamada** `preview_musicxml_ostfp_repeat(xml, package, mapping, plan_id=plan_id, review_recordings=review_recordings)`

**Devuelve** `MusicXmlOstfpRepeatPreview`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L116) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## preview_musicxml_repeat

[EN](../../../../en/sdk/reference/python/migrate.md#preview_musicxml_repeat) · [JA](../../../../ja/sdk/reference/python/migrate.md#preview_musicxml_repeat) · [ZH](../../../../zh/sdk/reference/python/migrate.md#preview_musicxml_repeat)

**Cuándo usarla**　Revisar una repetición de MusicXML antes de importarla a un Core existente.

**Qué se obtiene**　Consulte el mapa de compases, el orden de los Visit y los SHA-256 de las tres entradas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Revise una repetición finita con los rangos exactos de compases en MusicXML, Notation y Core.

~~~python
preview_musicxml_repeat(xml: bytes | bytearray, score: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str) -> MusicXmlRepeatPreview
~~~

**Llamada** `preview_musicxml_repeat(xml, score, mapping, plan_id=plan_id)`

**Devuelve** `MusicXmlRepeatPreview`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L188) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

## project_candidate_core_to_baseline

[EN](../../../../en/sdk/reference/python/migrate.md#project_candidate_core_to_baseline) · [JA](../../../../ja/sdk/reference/python/migrate.md#project_candidate_core_to_baseline) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_candidate_core_to_baseline)

**Cuándo usarla**　Envía una partitura 6.0 compatible a un DAW que lee 5.4.

**Qué se obtiene**　Obtén la proyección a Core 5.4 para los casos que permiten recuperar la partitura original al migrarla de nuevo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Proyecto de un candidato Core a 5.4 cuando la versión-sólo reproducir reproduce los bytes exactos del candidato.

~~~python
project_candidate_core_to_baseline(source: bytes | bytearray, max_byte_length: int) -> DraftCoreBaselineProjection
~~~

**Llamada** `project_candidate_core_to_baseline(source, max_byte_length)`

**Devuelve** `DraftCoreBaselineProjection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1030) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L610)

## project_candidate_ostfp_to_baseline

[EN](../../../../en/sdk/reference/python/migrate.md#project_candidate_ostfp_to_baseline) · [JA](../../../../ja/sdk/reference/python/migrate.md#project_candidate_ostfp_to_baseline) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_candidate_ostfp_to_baseline)

**Cuándo usarla**　Abre un proyecto de producción compatible en una aplicación 5.4.

**Qué se obtiene**　Crea un paquete 5.4 con las referencias activas vinculadas de nuevo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Proyecto de un paquete de candidatos con compañeros activos apoyados en fijo 5.4.

~~~python
project_candidate_ostfp_to_baseline(source: bytes | bytearray, limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> DraftOstfpBaselineProjection
~~~

**Llamada** `project_candidate_ostfp_to_baseline(source, limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**Devuelve** `DraftOstfpBaselineProjection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1504) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1684)

## project_core_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#project_core_to_lite) · [JA](../../../../ja/sdk/reference/python/migrate.md#project_core_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_core_to_lite)

**Cuándo usarla**　Permite omitir ciertos datos de la canción al intercambiarla en Lite.

**Qué se obtiene**　Proyecta con las omisiones de Song permitidas expresamente. Usa la conversión estricta si el viaje de ida y vuelta debe conservar todo.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Proyecto independiente Core to Lite con omisiones de metadatos de canciones expresamente autorizadas.

~~~python
project_core_to_lite(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...], locations: LiteConversionLocations) -> LiteCoreConversion
~~~

**Llamada** `project_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, omit_song_fields, locations)`

**Devuelve** `LiteCoreConversion`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L68) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../examples/sdk/lite-projection/inspect.py#L9)

## project_draft_core_to_baseline

[EN](../../../../en/sdk/reference/python/migrate.md#project_draft_core_to_baseline) · [JA](../../../../ja/sdk/reference/python/migrate.md#project_draft_core_to_baseline) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_draft_core_to_baseline)

**Cuándo usarla**　Envía una partitura 6.0 compatible a un DAW que lee 5.4.

**Qué se obtiene**　Obtén la proyección a Core 5.4 para los casos que permiten recuperar la partitura original al migrarla de nuevo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Proyecto de diseño independiente Cuerpo cuando la migración de base reproduce la entrada exacta.

~~~python
project_draft_core_to_baseline(source: bytes | bytearray, max_byte_length: int) -> DraftCoreBaselineProjection
~~~

**Llamada** `project_draft_core_to_baseline(source, max_byte_length)`

**Devuelve** `DraftCoreBaselineProjection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1014) · [Contrato de la operación](../../API_REFERENCE.md#standalone-draft-core-to-54) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1188)

## project_draft_ostfp_to_baseline

[EN](../../../../en/sdk/reference/python/migrate.md#project_draft_ostfp_to_baseline) · [JA](../../../../ja/sdk/reference/python/migrate.md#project_draft_ostfp_to_baseline) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_draft_ostfp_to_baseline)

**Cuándo usarla**　Abre un proyecto de producción compatible en una aplicación 5.4.

**Qué se obtiene**　Crea un paquete 5.4 con las referencias activas vinculadas de nuevo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Proyecto miembros activos en un recién vinculado 5.4 OSTFP.

~~~python
project_draft_ostfp_to_baseline(source: bytes | bytearray, limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> DraftOstfpBaselineProjection
~~~

**Llamada** `project_draft_ostfp_to_baseline(source, limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**Devuelve** `DraftOstfpBaselineProjection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1497) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1487)

## project_ostfp_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#project_ostfp_to_lite) · [JA](../../../../ja/sdk/reference/python/migrate.md#project_ostfp_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_ostfp_to_lite)

**Cuándo usarla**　Exportar un proyecto con solo el score a Lite para el grupo.

**Qué se obtiene**　Omite solo el subtítulo, la descripción o la lista de idiomas autorizados y registra su ubicación y proyecto de origen. Los recursos o documentos de producción impiden la conversión.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Exporta a Lite un proyecto que solo envuelve el score e identifica los campos omitidos dentro de su miembro en el archivo.

~~~python
project_ostfp_to_lite(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str, max_output_bytes: int, max_events: int, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...], locations: LiteConversionLocations) -> LiteCoreConversion
~~~

**Llamada** `project_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events, omit_song_fields, locations)`

**Devuelve** `LiteCoreConversion`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L131) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../examples/sdk/lite-projection/project.py#L8)

## project_ostfp_to_score

[EN](../../../../en/sdk/reference/python/migrate.md#project_ostfp_to_score) · [JA](../../../../ja/sdk/reference/python/migrate.md#project_ostfp_to_score) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_ostfp_to_score)

**Cuándo usarla**　Envía a otra aplicación solo la partitura del proyecto.

**Qué se obtiene**　Extrae la partitura actual y conserva por separado el OSTFP original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Diseña el Punto existente y conserve el paquete original por separado.

~~~python
project_ostfp_to_score(package_view: OstfpInspection) -> ScoreProjection
~~~

**Llamada** `project_ostfp_to_score(package_view)`

**Devuelve** `ScoreProjection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1354) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../examples/sdk/inspect_ostfp.py#L26)

## read_lite_note_window

[EN](../../../../en/sdk/reference/python/migrate.md#read_lite_note_window) · [JA](../../../../ja/sdk/reference/python/migrate.md#read_lite_note_window) · [ZH](../../../../zh/sdk/reference/python/migrate.md#read_lite_note_window)

**Cuándo usarla**　Lee solo las notas melódicas que se solapan con los compases visibles de una partitura Lite.

**Qué se obtiene**　Obtén los ticks inicial y final a 960 PPQ, la altura y la velocidad MIDI si se indicó.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite)

![La nota de la melodía y el rango elegido en el score Lite.](../../../../../images/api/es/lite-note-window.svg)

Las barras indican cuándo suena cada nota. La selección cruza una barra de compás. Para cada nota que se solapa puedes leer el inicio y la duración originales.

Leer las puertas de nota completa que intersectan [start_tick, end_tick) en las coordenadas de la canción 960-PPQ.

~~~python
read_lite_note_window(source: bytes | bytearray, start_tick: int, end_tick: int, max_input_bytes: int, max_events: int) -> list[LiteWindowNote]
~~~

**Llamada** `read_lite_note_window(source, start_tick, end_tick, max_input_bytes, max_events)`

**Devuelve** `list[LiteWindowNote]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_lite_note_window.py#L17) · [Contrato de la operación](../../API_REFERENCE.md#read-a-lite-note-window) · [Ejemplo de uso](../../../../../../examples/sdk/note-window/draw.py#L9)

## restore_candidate_history_snapshot

[EN](../../../../en/sdk/reference/python/migrate.md#restore_candidate_history_snapshot) · [JA](../../../../ja/sdk/reference/python/migrate.md#restore_candidate_history_snapshot) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restore_candidate_history_snapshot)

**Cuándo usarla**　Recupera el proyecto en un punto anterior de edición.

**Qué se obtiene**　Lee los bytes originales del ZIP del miembro de historial elegido.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Restablecer los bytes exactos de un miembro de la historia del proyecto seleccionado.

~~~python
restore_candidate_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**Llamada** `restore_candidate_history_snapshot(source, limits, history_id, history_limits)`

**Devuelve** `RestoredDraftMigrationSource`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L507) · [Contrato de la operación](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## restore_candidate_migration_source

[EN](../../../../en/sdk/reference/python/migrate.md#restore_candidate_migration_source) · [JA](../../../../ja/sdk/reference/python/migrate.md#restore_candidate_migration_source) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restore_candidate_migration_source)

**Cuándo usarla**　Recupera el proyecto 5.4 original a partir del resultado de la migración.

**Qué se obtiene**　Extrae la fuente conservada durante la migración para restaurar el archivo original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Devolver la fuente de migración básica exacta de un paquete de candidatos.

~~~python
restore_candidate_migration_source(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**Llamada** `restore_candidate_migration_source(source, limits, history_limits)`

**Devuelve** `RestoredDraftMigrationSource`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L443) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L3240)

## restore_draft_history_snapshot

[EN](../../../../en/sdk/reference/python/migrate.md#restore_draft_history_snapshot) · [JA](../../../../ja/sdk/reference/python/migrate.md#restore_draft_history_snapshot) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restore_draft_history_snapshot)

**Cuándo usarla**　Recupera el proyecto en un punto anterior de edición.

**Qué se obtiene**　Lee los bytes originales del ZIP del miembro de historial elegido.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Devolver a un miembro de la historia del proyecto seleccionado sin reproducirlo o aplicarlo.

~~~python
restore_draft_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**Llamada** `restore_draft_history_snapshot(source, limits, history_id, history_limits)`

**Devuelve** `RestoredDraftMigrationSource`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L474) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## restore_draft_migration_source

[EN](../../../../en/sdk/reference/python/migrate.md#restore_draft_migration_source) · [JA](../../../../ja/sdk/reference/python/migrate.md#restore_draft_migration_source) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restore_draft_migration_source)

**Cuándo usarla**　Recupera el proyecto 5.4 original a partir del resultado de la migración.

**Qué se obtiene**　Extrae la fuente conservada durante la migración para restaurar el archivo original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Devolver la fuente de migración básica exacta, independientemente vinculada y reinspeccionada.

~~~python
restore_draft_migration_source(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**Llamada** `restore_draft_migration_source(source, limits, history_limits)`

**Devuelve** `RestoredDraftMigrationSource`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L436) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1228)

## RestoredDraftMigrationSource

[EN](../../../../en/sdk/reference/python/migrate.md#restoreddraftmigrationsource) · [JA](../../../../ja/sdk/reference/python/migrate.md#restoreddraftmigrationsource) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restoreddraftmigrationsource)

**Cuándo usarla**　Recupera el proyecto 5.4 original a partir del resultado de la migración.

**Qué se obtiene**　Extrae la fuente conservada durante la migración para restaurar el archivo original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
RestoredDraftMigrationSource
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `history_id: str` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |

**Usado por** [append_candidate_history_snapshot](migrate.md#append_candidate_history_snapshot) · [restore_candidate_history_snapshot](migrate.md#restore_candidate_history_snapshot) · [restore_candidate_migration_source](migrate.md#restore_candidate_migration_source) · [restore_draft_history_snapshot](migrate.md#restore_draft_history_snapshot) · [restore_draft_migration_source](migrate.md#restore_draft_migration_source)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L429)

## ScoreProjection

[EN](../../../../en/sdk/reference/python/migrate.md#scoreprojection) · [JA](../../../../ja/sdk/reference/python/migrate.md#scoreprojection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#scoreprojection)

**Cuándo usarla**　Envía a otra aplicación solo la partitura del proyecto.

**Qué se obtiene**　Extrae la partitura actual y conserva por separado el OSTFP original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
ScoreProjection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original_package: ByteSequence` | — |
| `output: ByteSequence` | — |
| `omitted_member_paths: tuple[str, ...]` | — |
| `unresolved_external_asset_ids: tuple[str, ...]` | — |
| `direction: str` | — |

**Usado por** [project_ostfp_to_score](migrate.md#project_ostfp_to_score)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1346)

## stage_musicxml_initial_tempo

[EN](../../../../en/sdk/reference/python/migrate.md#stage_musicxml_initial_tempo) · [JA](../../../../ja/sdk/reference/python/migrate.md#stage_musicxml_initial_tempo) · [ZH](../../../../zh/sdk/reference/python/migrate.md#stage_musicxml_initial_tempo)

**Cuándo usarla**　Preparar un candidato Core con el tempo inicial del MusicXML revisado.

**Qué se obtiene**　Comprueba las dos entradas y devuelve un candidato y un informe según la política de omisión.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prepara el tempo inicial revisado y rechaza las omisiones por defecto.

~~~python
stage_musicxml_initial_tempo(xml: bytes | bytearray, score: bytes | bytearray, *, expected_source_sha256: str, expected_base_sha256: str, measure_id: str | None=None, mark_id: str | None=None, allow_omissions: bool=False) -> ConversionResult
~~~

**Llamada** `stage_musicxml_initial_tempo(xml, score, expected_source_sha256=expected_source_sha256, expected_base_sha256=expected_base_sha256, measure_id=measure_id, mark_id=mark_id, allow_omissions=allow_omissions)`

**Devuelve** `ConversionResult`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L249) · [Contrato de la operación](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/emit_tempo_conversion_cases.py#L40)

## stage_musicxml_ostfp_repeat

[EN](../../../../en/sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat) · [JA](../../../../ja/sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat) · [ZH](../../../../zh/sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat)

**Cuándo usarla**　Aplicar a OSTFP una repetición de MusicXML revisada.

**Qué se obtiene**　Registrar los valores SHA-256 de las entradas aprobadas y la salida y devolver un candidato con los recursos intactos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Preparar una repetición aprobada sin modificar el archivo OSTFP de entrada.

~~~python
stage_musicxml_ostfp_repeat(xml: bytes | bytearray, package: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, accepted: MusicXmlOstfpRepeatPreview, review_recordings: bool=False, allow_omissions: bool=False) -> ConversionResult
~~~

**Llamada** `stage_musicxml_ostfp_repeat(xml, package, mapping, plan_id=plan_id, accepted=accepted, review_recordings=review_recordings, allow_omissions=allow_omissions)`

**Devuelve** `ConversionResult`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L126) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/emit_repeat_conversion_cases.py#L44)

## stage_musicxml_repeat

[EN](../../../../en/sdk/reference/python/migrate.md#stage_musicxml_repeat) · [JA](../../../../ja/sdk/reference/python/migrate.md#stage_musicxml_repeat) · [ZH](../../../../zh/sdk/reference/python/migrate.md#stage_musicxml_repeat)

**Cuándo usarla**　Aplicar una repetición de MusicXML revisada al orden de reproducción de Core.

**Qué se obtiene**　Comprueba las tres entradas y devuelve un candidato con el nuevo plan de repetición y los datos originales de la partitura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prepare el plan de repetición aceptado y obtenga las identidades de las entradas y del candidato.

~~~python
stage_musicxml_repeat(xml: bytes | bytearray, score: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, accepted: MusicXmlRepeatPreview, allow_omissions: bool=False) -> ConversionResult
~~~

**Llamada** `stage_musicxml_repeat(xml, score, mapping, plan_id=plan_id, accepted=accepted, allow_omissions=allow_omissions)`

**Devuelve** `ConversionResult`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L196) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/emit_repeat_conversion_cases.py#L26)

## validate_baseline_audio_render_projections

[EN](../../../../en/sdk/reference/python/migrate.md#validate_baseline_audio_render_projections) · [JA](../../../../ja/sdk/reference/python/migrate.md#validate_baseline_audio_render_projections) · [ZH](../../../../zh/sdk/reference/python/migrate.md#validate_baseline_audio_render_projections)

**Cuándo usarla**　Reproduce y comprueba la proyección de un render a 5.4.

**Qué se obtiene**　Repite la proyección y coteja documentos y referencias de un render o del conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

La auditoría declaró proyecciones de Render con una reproducción del proyecto suministrado.

~~~python
validate_baseline_audio_render_projections(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None, candidate_source: bool=False) -> BaselineAudioRenderProjectionValidation
~~~

**Llamada** `validate_baseline_audio_render_projections(baseline_source, baseline_limits, draft_source, draft_limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes, candidate_source=candidate_source)`

**Devuelve** `BaselineAudioRenderProjectionValidation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1662) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## validate_draft_audio_render_migrations

[EN](../../../../en/sdk/reference/python/migrate.md#validate_draft_audio_render_migrations) · [JA](../../../../ja/sdk/reference/python/migrate.md#validate_draft_audio_render_migrations) · [ZH](../../../../zh/sdk/reference/python/migrate.md#validate_draft_audio_render_migrations)

**Cuándo usarla**　Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos.

**Qué se obtiene**　Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Revisión de todas las declaraciones de rendir las reclamaciones de migración con una lectura limitada de la historia de fuente.

~~~python
validate_draft_audio_render_migrations(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> DraftAudioRenderMigrationValidation
~~~

**Llamada** `validate_draft_audio_render_migrations(source, limits, history_limits)`

**Devuelve** `DraftAudioRenderMigrationValidation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L754) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_draft_audio_render_score_edits

[EN](../../../../en/sdk/reference/python/migrate.md#validate_draft_audio_render_score_edits) · [JA](../../../../ja/sdk/reference/python/migrate.md#validate_draft_audio_render_score_edits) · [ZH](../../../../zh/sdk/reference/python/migrate.md#validate_draft_audio_render_score_edits)

**Cuándo usarla**　Comprueba los registros de render reemitidos tras editar metadatos de la partitura.

**Qué se obtiene**　Verifica el vínculo con la instantánea anterior a la edición para un destino o para todo el conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Los metadatos de los resultados de la auditoría declarados proporcionan respuestas con una lectura limitada de la historia pre-editada.

~~~python
validate_draft_audio_render_score_edits(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> DraftAudioRenderMigrationValidation
~~~

**Llamada** `validate_draft_audio_render_score_edits(source, limits, history_limits)`

**Devuelve** `DraftAudioRenderMigrationValidation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L762) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_baseline_audio_render_projection

[EN](../../../../en/sdk/reference/python/migrate.md#verify_baseline_audio_render_projection) · [JA](../../../../ja/sdk/reference/python/migrate.md#verify_baseline_audio_render_projection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_baseline_audio_render_projection)

**Cuándo usarla**　Reproduce y comprueba la proyección de un render a 5.4.

**Qué se obtiene**　Repite la proyección y coteja documentos y referencias de un render o del conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verifique un Render de base seleccionado y todos los miembros reproducidos por proyección.

~~~python
verify_baseline_audio_render_projection(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, render_id: str, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None, candidate_source: bool=False) -> BaselineAudioRenderProjectionVerification
~~~

**Llamada** `verify_baseline_audio_render_projection(baseline_source, baseline_limits, render_id, draft_source, draft_limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes, candidate_source=candidate_source)`

**Devuelve** `BaselineAudioRenderProjectionVerification`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1648) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1504)

## verify_baseline_prepared_session_projection

[EN](../../../../en/sdk/reference/python/migrate.md#verify_baseline_prepared_session_projection) · [JA](../../../../ja/sdk/reference/python/migrate.md#verify_baseline_prepared_session_projection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_baseline_prepared_session_projection)

**Cuándo usarla**　Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4.

**Qué se obtiene**　Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Reproducir una sesión preparada de base utilizando un roster participante suministrado independientemente.

~~~python
verify_baseline_prepared_session_projection(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, prepared_session: BaselinePreparedSessionProjection, *, max_archived_evidence_bytes: int | None=None) -> BaselinePreparedSessionProjectionVerification
~~~

**Llamada** `verify_baseline_prepared_session_projection(baseline_source, baseline_limits, draft_source, draft_limits, prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**Devuelve** `BaselinePreparedSessionProjectionVerification`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1740) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## verify_candidate_audio_render_migration

[EN](../../../../en/sdk/reference/python/migrate.md#verify_candidate_audio_render_migration) · [JA](../../../../ja/sdk/reference/python/migrate.md#verify_candidate_audio_render_migration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_candidate_audio_render_migration)

**Cuándo usarla**　Verifica la procedencia de un render migrado a un formato candidato.

**Qué se obtiene**　Repite la migración desde los materiales históricos del borrador y compara el ZIP de destino byte a byte.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verificar los bajos ZIP exactos del candidato al reproducir un proyecto de archivo seleccionado de la migración de Render.

~~~python
verify_candidate_audio_render_migration(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> CandidateAudioRenderMigrationVerification
~~~

**Llamada** `verify_candidate_audio_render_migration(source, limits, history_id, history_limits)`

**Devuelve** `CandidateAudioRenderMigrationVerification`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1300) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## verify_draft_audio_render_migration

[EN](../../../../en/sdk/reference/python/migrate.md#verify_draft_audio_render_migration) · [JA](../../../../ja/sdk/reference/python/migrate.md#verify_draft_audio_render_migration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_draft_audio_render_migration)

**Cuándo usarla**　Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos.

**Qué se obtiene**　Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verifique una reentrada contra el proyecto histórico exacto y los vínculos activos verificados.

~~~python
verify_draft_audio_render_migration(draft: OstfpInspection, render_id: str, history_limits: OstfpLimits) -> DraftAudioRenderMigrationVerification
~~~

**Llamada** `verify_draft_audio_render_migration(draft, render_id, history_limits)`

**Devuelve** `DraftAudioRenderMigrationVerification`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L724) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_draft_audio_render_score_edit

[EN](../../../../en/sdk/reference/python/migrate.md#verify_draft_audio_render_score_edit) · [JA](../../../../ja/sdk/reference/python/migrate.md#verify_draft_audio_render_score_edit) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_draft_audio_render_score_edit)

**Cuándo usarla**　Comprueba los registros de render reemitidos tras editar metadatos de la partitura.

**Qué se obtiene**　Verifica el vínculo con la instantánea anterior a la edición para un destino o para todo el conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verifique un metadatos de puntuación que renden respuestas contra su snapshot limitado pre-edit.

~~~python
verify_draft_audio_render_score_edit(draft: OstfpInspection, render_id: str, history_limits: OstfpLimits) -> DraftAudioRenderMigrationVerification
~~~

**Llamada** `verify_draft_audio_render_score_edit(draft, render_id, history_limits)`

**Devuelve** `DraftAudioRenderMigrationVerification`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L732) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
