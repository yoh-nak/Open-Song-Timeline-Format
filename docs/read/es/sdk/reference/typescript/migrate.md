<a id="typescript--read-lite-and-convert-formats"></a>
# TypeScript · Leer Lite y convertir formatos

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/migrate.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/migrate.md) [![Español](../../../../../images/nav/lang-es.svg)](migrate.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/migrate.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/typescript/migrate.md)



Leer Lite y convertir formatos

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [appendCandidateHistorySnapshot](#appendcandidatehistorysnapshot) | Guarda un punto de control para recuperar el proyecto actual. | Guarda el ZIP de entrada como historial con nombre. Las operaciones que reemiten pruebas actualizan también los materiales correspondientes. |
| [authorBaselineProjectionProvenance](#authorbaselineprojectionprovenance) | Muestra a terceros la procedencia de una proyección a 5.4. | Reproduce la proyección y crea un informe externo que la vincule con los bytes originales. |
| [authorMigratedGenerationContext](#authormigratedgenerationcontext) | Usa una canción migrada como entrada de una nueva solicitud de generación. | Crea un nuevo Context cotejado con la instantánea anterior. |
| [authorMigratedGenerationRequest](#authormigratedgenerationrequest) | Emite una solicitud de generación para el Context migrado. | Conserva por separado la nueva Request y su relación con la solicitud anterior. |
| [authorMigratedReproducibilitySubject](#authormigratedreproducibilitysubject) | Conserva el historial de reproducibilidad al cambiar la versión de un archivo. | Conserva la observación previa en el historial y emite para el nuevo destino una declaración pendiente de verificación. |
| [BaselineAudioRenderReplayOptions](#baselineaudiorenderreplayoptions) | Reproduce y comprueba la proyección de un render a 5.4. | Repite la proyección y coteja documentos y referencias de un render o del conjunto. |
| [BaselinePreparedSessionProjection](#baselinepreparedsessionprojection) | Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4. | Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado. |
| [collapseToLite](#collapsetolite) | Comparte una partitura normal como archivo Lite más pequeño. | Obtén Lite cuando la expansión pueda recuperar el contenido lógico original. Elige la entrada para un valor Core o para los bytes del archivo. |
| [ConversionResult](#conversionresult) | Mostrar un resultado de Core a Lite en la aplicación | Distinga conversión completa, parcial con omisiones autorizadas y rechazo. Use el informe existente para localizar pérdidas y rechazos. |
| [convertCoreToLite](#convertcoretolite) | Comparte una partitura normal como archivo Lite más pequeño. | Obtén Lite cuando la expansión pueda recuperar el contenido lógico original. Elige la entrada para un valor Core o para los bytes del archivo. |
| [convertCoreToLiteResult](#convertcoretoliteresult) | Mostrar un resultado de Core a Lite en la aplicación | Distinga conversión completa, parcial con omisiones autorizadas y rechazo. Use el informe existente para localizar pérdidas y rechazos. |
| [convertLiteToCore](#convertlitetocore) | Envía una canción Lite a otro DAW como archivo Core. | Identifica el origen y el resultado y guarda los bytes de Core. |
| [convertOstfpToLite](#convertostfptolite) | Comprueba si una partitura empaquetada se puede intercambiar como Lite. | Prueba la conversión indicando cómo tratar la envoltura y conserva la identidad del proyecto original. |
| [convertOstfpToLiteResult](#convertostfptoliteresult) | Consultar qué elementos de OSTFP no pueden conservarse en Lite | Obtenga el resultado y la identidad del archivo original. En caso de rechazo, distinga los hallazgos del Manifest y del Score. |
| [DraftAudioRenderMigrationDiagnostic](#draftaudiorendermigrationdiagnostic) | Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos. | Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias. |
| [DraftAudioRenderProvenanceDiagnostic](#draftaudiorenderprovenancediagnostic) | Rastrea el origen de un render de audio a través de varias migraciones. | Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos. |
| [DraftAudioRenderProvenanceHop](#draftaudiorenderprovenancehop) | Rastrea el origen de un render de audio a través de varias migraciones. | Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos. |
| [DraftAudioRenderProvenanceLimits](#draftaudiorenderprovenancelimits) | Rastrea el origen de un render de audio a través de varias migraciones. | Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos. |
| [DraftOstfpBaselineProjectionOptions](#draftostfpbaselineprojectionoptions) | Abre un proyecto de producción compatible en una aplicación 5.4. | Crea un paquete 5.4 con las referencias activas vinculadas de nuevo. |
| [expandLite](#expandlite) | Usar un cifrado de acordes o melodía Lite en una aplicación que lee Core. | Obtén una partitura Core con compases y acordes en intervalos de ticks. La operación sobre bytes conserva el archivo Lite original. |
| [expandLiteBytes](#expandlitebytes) | Usar un cifrado de acordes o melodía Lite en una aplicación que lee Core. | Obtén una partitura Core con compases y acordes en intervalos de ticks. La operación sobre bytes conserva el archivo Lite original. |
| [extractDraftOstfpBaselineBlockedCompanions](#extractdraftostfpbaselineblockedcompanions) | Conserva los documentos auxiliares que no admite la proyección a 5.4. | Extrae esos miembros junto con la identidad del ZIP original. |
| [extractOstfpMigrationEvidence](#extractostfpmigrationevidence) | Identifica qué pruebas hay que reemitir después de migrar. | Coteja los materiales de origen, las referencias y los recursos para extraer las pruebas registradas en 5.4. |
| [extractOstfpMigrationReviewCompanions](#extractostfpmigrationreviewcompanions) | Conserva los documentos auxiliares que requieren revisión humana tras la migración. | Extrae los bytes originales de los miembros 5.4 correspondientes antes de volver a vincular las referencias. |
| [inspectDraftAudioRenderProvenance](#inspectdraftaudiorenderprovenance) | Rastrea el origen de un render de audio a través de varias migraciones. | Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos. |
| [inspectDraftHistoryProject](#inspectdrafthistoryproject) | Examina un paquete 5.4 guardado en el historial del proyecto. | Lee el ZIP histórico con un límite de tamaño independiente. |
| [inspectDraftHistorySnapshot](#inspectdrafthistorysnapshot) | Abre desde el historial un proyecto de borrador justo antes de una edición. | Selecciona y examina la instantánea deseada. |
| [inspectDraftOstfpBaselineCompanions](#inspectdraftostfpbaselinecompanions) | Comprueba qué documentos auxiliares se pueden proyectar a 5.4. | Identifica los documentos que impiden la proyección y sus motivos. |
| [inspectMigratedGenerationLineage](#inspectmigratedgenerationlineage) | Rastrea la solicitud y el candidato que dieron origen al Context de generación. | Relaciona el candidato anterior elegido con las pruebas del nuevo Context. |
| [LiteCollapseError](#litecollapseerror) | Explica qué partes de una partitura no se pueden enviar como Lite. | Consulta los elementos no representables y los motivos para decidir si conviene enviar la partitura Core. |
| [LiteCollapseIssue](#litecollapseissue) | Explica qué partes de una partitura no se pueden enviar como Lite. | Consulta los elementos no representables y los motivos para decidir si conviene enviar la partitura Core. |
| [LiteCollapseReason](#litecollapsereason) | Explica qué partes de una partitura no se pueden enviar como Lite. | Consulta los elementos no representables y los motivos para decidir si conviene enviar la partitura Core. |
| [LiteConversionLocations](#liteconversionlocations) | Envía una canción Lite a otro DAW como archivo Core. | Identifica el origen y el resultado y guarda los bytes de Core. |
| [LiteOmittedSongField](#liteomittedsongfield) | Permite omitir ciertos datos de la canción al intercambiarla en Lite. | Proyecta con las omisiones de Song permitidas expresamente. Usa la conversión estricta si el viaje de ida y vuelta debe conservar todo. |
| [LiteWindowNote](#litewindownote) | Mostrar las notas de los compases visibles de una melodía Lite. | Obtén los ticks inicial y final a 960 PPQ, la altura y la velocidad MIDI si se indicó. |
| [matchesMigrationHistoryMember](#matchesmigrationhistorymember) | Verifica que un archivo del historial sea el original registrado. | Compara la identidad declarada con los bytes reales. |
| [migrateCoreToNativeDraft](#migratecoretonativedraft) | Migra una partitura 5.4 suelta a un formato de borrador 6.0 compatible. | Identifica y conserva tanto el Core migrado como el material 5.4 original. |
| [migrateCoreWithSuppliedResources](#migratecorewithsuppliedresources) | Migrar un archivo antiguo con las grabaciones disponibles | Comprueba cada recurso por ID y recupera el archivo convertido con sus URI relativas y los archivos comprobados. |
| [MigratedGenerationSelection](#migratedgenerationselection) | Rastrea la solicitud y el candidato que dieron origen al Context de generación. | Relaciona el candidato anterior elegido con las pruebas del nuevo Context. |
| [migrateDraftCoreToCandidate](#migratedraftcoretocandidate) | Migra una partitura o paquete de borrador al formato candidato posterior. | Obtén la salida candidata para el subconjunto compatible. Los miembros del paquete ajenos al cambio conservan sus bytes originales. |
| [migrateDraftOstfpToCandidate](#migratedraftostfptocandidate) | Migra una partitura o paquete de borrador al formato candidato posterior. | Obtén la salida candidata para el subconjunto compatible. Los miembros del paquete ajenos al cambio conservan sus bytes originales. |
| [migrateOstfpToNativeDraft](#migrateostfptonativedraft) | Crea un paquete de borrador a partir de un proyecto 5.4. | Obtén el ZIP migrado para una versión compatible y rastrea su origen. |
| [MusicXmlInitialTempoPreview](#musicxmlinitialtempopreview) | Revisar el tempo inicial de MusicXML antes de importarlo en Core | Revisa el tempo de reproducción e impreso, ambas identidades y las ubicaciones de los elementos omitidos. |
| [MusicXmlOstfpRepeatOptions](#musicxmlostfprepeatoptions) | Solicita una revisión de grabación para la repetición | Elige el Performance Plan de destino y si se deben revisar las grabaciones. |
| [MusicXmlOstfpRepeatPreview](#musicxmlostfprepeatpreview) | Revisar una repetición de MusicXML antes de importarla en OSTFP | Revisa el mapa de compases, el orden de visitas y los miembros modificados. |
| [MusicXmlOstfpRepeatResult](#musicxmlostfprepeatresult) | Revisa el candidato OSTFP y los miembros modificados | Obtén el archivo preparado, los miembros modificados y las identidades de entrada y salida. |
| [MusicXmlOstfpRepeatStageOptions](#musicxmlostfprepeatstageoptions) | Aplica una vista previa de repetición OSTFP aprobada | Indica el plan de destino y la política para las omisiones de formato. |
| [MusicXmlRepeatOptions](#musicxmlrepeatoptions) | Elige el ID del Performance Plan que añadir a Core. | Especifica un ID para el candidato y coteja un plan guardado idéntico. |
| [MusicXmlRepeatPreview](#musicxmlrepeatpreview) | Revisar una repetición de MusicXML antes de importarla a un Core existente | Consulte el mapa de compases, el orden de los Visit y los SHA-256 de las tres entradas. |
| [MusicXmlRepeatResult](#musicxmlrepeatresult) | Consulta el resultado de la repetición y las pérdidas de conversión. | Consulta el resultado completo, parcial o rechazado y las identidades de entrada y salida. |
| [MusicXmlRepeatStageOptions](#musicxmlrepeatstageoptions) | Indica la repetición revisada y las omisiones de formato permitidas. | Verifica el candidato preparado con la vista previa y la política de omisiones. |
| [MusicXmlTempoError](#musicxmltempoerror) | Identificar por qué falló la importación del tempo MusicXML | Usa el código para distinguir entradas no válidas, cambios tras la vista previa y conflictos de tempo. |
| [MusicXmlTempoOptions](#musicxmltempooptions) | Vincular una marca de tempo impresa al compás inicial | Indica el compás inicial vinculado y el ID de una marca de tempo nueva. |
| [MusicXmlTempoResult](#musicxmltemporesult) | Mostrar si la importación del tempo inicial es completa o parcial | Distingue los resultados completos, parciales y rechazados y consulta el candidato y las omisiones. |
| [MusicXmlTempoStageOptions](#musicxmltempostageoptions) | Comprobar si el XML original o el Core cambió tras la revisión | Usa ambos SHA-256 y la política de omisión para comprobar un candidato antes de aplicarlo. |
| [planNativeOstfpMigration](#plannativeostfpmigration) | Comprueba si un proyecto 5.4 cumple las condiciones de migración. | Evalúa la aptitud y el alcance conservando el ZIP original. |
| [planOstfpGenerationReissue](#planostfpgenerationreissue) | Prepara la revinculación de solicitudes o documentos Context anteriores tras la migración. | Consulta el historial de solicitudes y sus materiales para elegir qué reemitir. |
| [previewMusicXmlInitialTempo](#previewmusicxmlinitialtempo) | Revisar el tempo inicial de MusicXML antes de importarlo en Core | Revisa el tempo de reproducción e impreso, ambas identidades y las ubicaciones de los elementos omitidos. |
| [previewMusicXmlOstfpRepeat](#previewmusicxmlostfprepeat) | Revisar una repetición de MusicXML antes de importarla en OSTFP | Revisa el mapa de compases, el orden de visitas y los miembros modificados. |
| [previewMusicXmlRepeat](#previewmusicxmlrepeat) | Revisar una repetición de MusicXML antes de importarla a un Core existente | Consulte el mapa de compases, el orden de los Visit y los SHA-256 de las tres entradas. |
| [projectCandidateCoreToBaseline](#projectcandidatecoretobaseline) | Envía una partitura 6.0 compatible a un DAW que lee 5.4. | Obtén la proyección a Core 5.4 para los casos que permiten recuperar la partitura original al migrarla de nuevo. |
| [projectCandidateOstfpToBaseline](#projectcandidateostfptobaseline) | Abre un proyecto de producción compatible en una aplicación 5.4. | Crea un paquete 5.4 con las referencias activas vinculadas de nuevo. |
| [projectCoreToLite](#projectcoretolite) | Permite omitir ciertos datos de la canción al intercambiarla en Lite. | Proyecta con las omisiones de Song permitidas expresamente. Usa la conversión estricta si el viaje de ida y vuelta debe conservar todo. |
| [projectDraftCoreToBaseline](#projectdraftcoretobaseline) | Envía una partitura 6.0 compatible a un DAW que lee 5.4. | Obtén la proyección a Core 5.4 para los casos que permiten recuperar la partitura original al migrarla de nuevo. |
| [projectDraftOstfpToBaseline](#projectdraftostfptobaseline) | Abre un proyecto de producción compatible en una aplicación 5.4. | Crea un paquete 5.4 con las referencias activas vinculadas de nuevo. |
| [projectOstfpToLite](#projectostfptolite) | Exportar un proyecto con solo el score a Lite para el grupo | Omite solo el subtítulo, la descripción o la lista de idiomas autorizados y registra su ubicación y proyecto de origen. Los recursos o documentos de producción impiden la conversión. |
| [projectOstfpToScore](#projectostfptoscore) | Envía a otra aplicación solo la partitura del proyecto. | Extrae la partitura actual y conserva por separado el OSTFP original. |
| [readLiteNoteWindow](#readlitenotewindow) | Mostrar las notas de los compases visibles de una melodía Lite. | Obtén los ticks inicial y final a 960 PPQ, la altura y la velocidad MIDI si se indicó. |
| [restoreCandidateHistorySnapshot](#restorecandidatehistorysnapshot) | Recupera el proyecto en un punto anterior de edición. | Lee los bytes originales del ZIP del miembro de historial elegido. |
| [restoreCandidateMigrationSource](#restorecandidatemigrationsource) | Recupera el proyecto 5.4 original a partir del resultado de la migración. | Extrae la fuente conservada durante la migración para restaurar el archivo original. |
| [restoreDraftHistorySnapshot](#restoredrafthistorysnapshot) | Recupera el proyecto en un punto anterior de edición. | Lee los bytes originales del ZIP del miembro de historial elegido. |
| [restoreDraftMigrationSource](#restoredraftmigrationsource) | Recupera el proyecto 5.4 original a partir del resultado de la migración. | Extrae la fuente conservada durante la migración para restaurar el archivo original. |
| [stageMusicXmlInitialTempo](#stagemusicxmlinitialtempo) | Preparar un candidato Core con el tempo inicial del MusicXML revisado | Comprueba las dos entradas y devuelve un candidato y un informe según la política de omisión. |
| [stageMusicXmlOstfpRepeat](#stagemusicxmlostfprepeat) | Aplicar a OSTFP una repetición de MusicXML revisada | Registrar los valores SHA-256 de las entradas aprobadas y la salida y devolver un candidato con los recursos intactos. |
| [stageMusicXmlRepeat](#stagemusicxmlrepeat) | Aplicar una repetición de MusicXML revisada al orden de reproducción de Core | Comprueba las tres entradas y devuelve un candidato con el nuevo plan de repetición y los datos originales de la partitura. |
| [validateBaselineAudioRenderProjections](#validatebaselineaudiorenderprojections) | Reproduce y comprueba la proyección de un render a 5.4. | Repite la proyección y coteja documentos y referencias de un render o del conjunto. |
| [validateDraftAudioRenderMigrations](#validatedraftaudiorendermigrations) | Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos. | Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias. |
| [validateDraftAudioRenderScoreEdits](#validatedraftaudiorenderscoreedits) | Comprueba los registros de render reemitidos tras editar metadatos de la partitura. | Verifica el vínculo con la instantánea anterior a la edición para un destino o para todo el conjunto. |
| [verifyBaselineAudioRenderProjection](#verifybaselineaudiorenderprojection) | Reproduce y comprueba la proyección de un render a 5.4. | Repite la proyección y coteja documentos y referencias de un render o del conjunto. |
| [verifyBaselinePreparedSessionProjection](#verifybaselinepreparedsessionprojection) | Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4. | Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado. |
| [verifyCandidateAudioRenderMigration](#verifycandidateaudiorendermigration) | Verifica la procedencia de un render migrado a un formato candidato. | Repite la migración desde los materiales históricos del borrador y compara el ZIP de destino byte a byte. |
| [verifyDraftAudioRenderMigration](#verifydraftaudiorendermigration) | Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos. | Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias. |
| [verifyDraftAudioRenderScoreEdit](#verifydraftaudiorenderscoreedit) | Comprueba los registros de render reemitidos tras editar metadatos de la partitura. | Verifica el vínculo con la instantánea anterior a la edición para un destino o para todo el conjunto. |

## appendCandidateHistorySnapshot

[EN](../../../../en/sdk/reference/typescript/migrate.md#appendcandidatehistorysnapshot) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#appendcandidatehistorysnapshot) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#appendcandidatehistorysnapshot)

**Cuándo usarla**　Guarda un punto de control para recuperar el proyecto actual.

**Qué se obtiene**　Guarda el ZIP de entrada como historial con nombre. Las operaciones que reemiten pruebas actualizan también los materiales correspondientes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Añadir el candidato de entrada ZIP como un punto de verificación nombrado.

~~~typescript
appendCandidateHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, path: string): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; historyId: string; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**Llamada** `await appendCandidateHistorySnapshot(source, limits, historyId, path)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; historyId: string; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L369) · [Contrato de la operación](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## authorBaselineProjectionProvenance

[EN](../../../../en/sdk/reference/typescript/migrate.md#authorbaselineprojectionprovenance) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#authorbaselineprojectionprovenance) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#authorbaselineprojectionprovenance)

**Cuándo usarla**　Muestra a terceros la procedencia de una proyección a 5.4.

**Qué se obtiene**　Reproduce la proyección y crea un informe externo que la vincule con los bytes originales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Escribe un informe de origen exacto de 5.4 bits externo después de reproducir la proyección.

~~~typescript
authorBaselineProjectionProvenance(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, input: { id: string; draftUri: string; baselineUri: string; maxDocumentBytes: number; preparedSession?: BaselinePreparedSessionProjection; maxArchivedEvidenceBytes?: number }): Promise<Readonly<{ report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<...>; scoreIdentity: Readonly<...>; }>>
~~~

**Llamada** `await authorBaselineProjectionProvenance(baselineSource, baselineLimits, draftSource, draftLimits, input)`

**Devuelve** `Promise<Readonly<{ report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<...>; scoreIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1191) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4574)

## authorMigratedGenerationContext

[EN](../../../../en/sdk/reference/typescript/migrate.md#authormigratedgenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#authormigratedgenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#authormigratedgenerationcontext)

**Cuándo usarla**　Usa una canción migrada como entrada de una nueva solicitud de generación.

**Qué se obtiene**　Crea un nuevo Context cotejado con la instantánea anterior.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

Migra una snapshot musical histórica verificada y escribe un nuevo proyecto externo Contexto.

~~~typescript
authorMigratedGenerationContext(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits, input: { sourceContextId: string; contextId: string; maxDocumentBytes: number }): Promise<Readonly<{ historical: HistoricalGenerationContext; migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { ...; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: ByteSequence;...
~~~

**Llamada** `await authorMigratedGenerationContext(source, limits, snapshotLimits, input)`

**Devuelve** `Promise<Readonly<{ historical: HistoricalGenerationContext; migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { ...; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: ByteSequence;...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L151) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../examples/sdk/generation_from_history.mjs#L26)

## authorMigratedGenerationRequest

[EN](../../../../en/sdk/reference/typescript/migrate.md#authormigratedgenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#authormigratedgenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#authormigratedgenerationrequest)

**Cuándo usarla**　Emite una solicitud de generación para el Context migrado.

**Qué se obtiene**　Conserva por separado la nueva Request y su relación con la solicitud anterior.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

Escribe una nueva solicitud del Contexto migrado verificado y devuelve la línea separadamente.

~~~typescript
authorMigratedGenerationRequest(source: Uint8Array, limits: OstfpLimits, draft: Uint8Array, draftLimits: OstfpLimits, context: Uint8Array, maxDocumentBytes: number, selection: MigratedGenerationSelection, input: DraftGenerationInput): Promise<Readonly<{ lineage: Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>; binding: Readonly<...>; request: ByteSequence; requestIdentity: Readonly<...>; }>>
~~~

**Llamada** `await authorMigratedGenerationRequest(source, limits, draft, draftLimits, context, maxDocumentBytes, selection, input)`

**Devuelve** `Promise<Readonly<{ lineage: Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>; binding: Readonly<...>; request: ByteSequence; requestIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L236) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../examples/sdk/generation_from_history.mjs#L34)

## authorMigratedReproducibilitySubject

[EN](../../../../en/sdk/reference/typescript/migrate.md#authormigratedreproducibilitysubject) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#authormigratedreproducibilitysubject) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#authormigratedreproducibilitysubject)

**Cuándo usarla**　Conserva el historial de reproducibilidad al cambiar la versión de un archivo.

**Qué se obtiene**　Conserva la observación previa en el historial y emite para el nuevo destino una declaración pendiente de verificación.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Conserva las observaciones básicas en la historia y autor una afirmación desconocida para el sujeto migrado.

~~~typescript
authorMigratedReproducibilitySubject(source: Uint8Array, limits: OstfpLimits, input: { documentPath: string; claimId: string; maxDocumentBytes: number }): Promise<Readonly<{ migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: ...
~~~

**Llamada** `await authorMigratedReproducibilitySubject(source, limits, input)`

**Devuelve** `Promise<Readonly<{ migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: ...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L767) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L919)

## BaselineAudioRenderReplayOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#baselineaudiorenderreplayoptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#baselineaudiorenderreplayoptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#baselineaudiorenderreplayoptions)

**Cuándo usarla**　Reproduce y comprueba la proyección de un render a 5.4.

**Qué se obtiene**　Repite la proyección y coteja documentos y referencias de un render o del conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
BaselineAudioRenderReplayOptions
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `candidateSource?: boolean` | — |

**Usado por** [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) · [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection)

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1095)

## BaselinePreparedSessionProjection

[EN](../../../../en/sdk/reference/typescript/migrate.md#baselinepreparedsessionprojection) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#baselinepreparedsessionprojection) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#baselinepreparedsessionprojection)

**Cuándo usarla**　Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4.

**Qué se obtiene**　Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~typescript
BaselinePreparedSessionProjection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `participants: readonly BaselineSessionParticipant[]` | — |
| `maxDocumentBytes: number` | — |

**Usado por** [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) · [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection)

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L873) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## collapseToLite

[EN](../../../../en/sdk/reference/typescript/migrate.md#collapsetolite) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#collapsetolite) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#collapsetolite)

**Cuándo usarla**　Comparte una partitura normal como archivo Lite más pequeño.

**Qué se obtiene**　Obtén Lite cuando la expansión pueda recuperar el contenido lógico original. Elige la entrada para un valor Core o para los bytes del archivo.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Colapsar un valor JSON de base solo si la reexpansión lo reproduce completamente.

~~~typescript
collapseToLite(value: unknown, maxEvents: number): Record<string, unknown>
~~~

**Llamada** `collapseToLite(value, maxEvents)`

**Devuelve** `Record<string, unknown>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L548) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage)

## ConversionResult

[EN](../../../../en/sdk/reference/typescript/migrate.md#conversionresult) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#conversionresult) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#conversionresult)

**Cuándo usarla**　Muestra un resultado de Core a Lite en la aplicación.

**Qué se obtiene**　Distinga conversión completa, parcial con omisiones autorizadas y rechazo. Use el informe existente para localizar pérdidas y rechazos.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Resultado de una conversión a Lite y su informe de conversión existente.

~~~typescript
type ConversionResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: ReturnType<typeof completedReport> } | { readonly status: "rejected"; readonly candidate?: never; readonly report: Readonly<Record<string, unknown>> }
~~~

**Usado por** [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) · [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult)

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L726) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## convertCoreToLite

[EN](../../../../en/sdk/reference/typescript/migrate.md#convertcoretolite) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#convertcoretolite) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#convertcoretolite)

**Cuándo usarla**　Comparte una partitura normal como archivo Lite más pequeño.

**Qué se obtiene**　Obtén Lite cuando la expansión pueda recuperar el contenido lógico original. Elige la entrada para un valor Core o para los bytes del archivo.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Convertir los bytes de núcleo independientes en Lite sólo después de la validación lógica de la ruta redonda exacta.

~~~typescript
convertCoreToLite(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>
~~~

**Llamada** `await convertCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, locations)`

**Devuelve** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L38) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5555)

## convertCoreToLiteResult

[EN](../../../../en/sdk/reference/typescript/migrate.md#convertcoretoliteresult) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#convertcoretoliteresult) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#convertcoretoliteresult)

**Cuándo usarla**　Muestra un resultado de Core a Lite en la aplicación.

**Qué se obtiene**　Distinga conversión completa, parcial con omisiones autorizadas y rechazo. Use el informe existente para localizar pérdidas y rechazos.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Devuelve el candidato Lite o el informe de rechazo estructural de una partitura Core.

~~~typescript
convertCoreToLiteResult(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, locations: LiteConversionLocations, omitSongFields?: readonly LiteOmittedSongField[]): Promise<ConversionResult>
~~~

**Llamada** `await convertCoreToLiteResult(source, maxInputBytes, maxOutputBytes, maxEvents, locations, omitSongFields)`

**Devuelve** `Promise<ConversionResult>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L732) · [Contrato de la operación](../../API_REFERENCE.md#handle-a-core-to-lite-result) · [Ejemplo de uso](../../../../../../examples/sdk/lite-projection/result.mjs#L26)

## convertLiteToCore

[EN](../../../../en/sdk/reference/typescript/migrate.md#convertlitetocore) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#convertlitetocore) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#convertlitetocore)

**Cuándo usarla**　Envía una canción Lite a otro DAW como archivo Core.

**Qué se obtiene**　Identifica el origen y el resultado y guarda los bytes de Core.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Serializar una expansión Lite y identificar ambos artefactos exactos.

~~~typescript
convertLiteToCore(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>
~~~

**Llamada** `await convertLiteToCore(source, maxInputBytes, maxOutputBytes, maxEvents, locations)`

**Devuelve** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L27) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5521)

## convertOstfpToLite

[EN](../../../../en/sdk/reference/typescript/migrate.md#convertostfptolite) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#convertostfptolite) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#convertostfptolite)

**Cuándo usarla**　Comprueba si una partitura empaquetada se puede intercambiar como Lite.

**Qué se obtiene**　Prueba la conversión indicando cómo tratar la envoltura y conserva la identidad del proyecto original.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Pasar nulo para mantener la identidad del proyecto, o identificar explícitamente un rasgador dispensable.

~~~typescript
convertOstfpToLite(source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string | null, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>
~~~

**Llamada** `await convertOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, locations)`

**Devuelve** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L125) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5656)

## convertOstfpToLiteResult

[EN](../../../../en/sdk/reference/typescript/migrate.md#convertostfptoliteresult) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#convertostfptoliteresult) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#convertostfptoliteresult)

**Cuándo usarla**　Consulta qué elementos de OSTFP no pueden conservarse en Lite.

**Qué se obtiene**　Obtenga el resultado y la identidad del archivo original. En caso de rechazo, distinga los hallazgos del Manifest y del Score.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Devuelve un candidato Lite o el informe de rechazo estructural del archivo de proyecto.

~~~typescript
convertOstfpToLiteResult(source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string | null, maxOutputBytes: number, maxEvents: number, locations: LiteConversionLocations, omitSongFields?: readonly LiteOmittedSongField[]): Promise<ConversionResult>
~~~

**Llamada** `await convertOstfpToLiteResult(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, locations, omitSongFields)`

**Devuelve** `Promise<ConversionResult>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L742) · [Contrato de la operación](../../API_REFERENCE.md#handle-an-ostfp-to-lite-result) · [Ejemplo de uso](../../../../../../examples/sdk/lite-projection/result.mjs#L40)

## DraftAudioRenderMigrationDiagnostic

[EN](../../../../en/sdk/reference/typescript/migrate.md#draftaudiorendermigrationdiagnostic) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#draftaudiorendermigrationdiagnostic) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#draftaudiorendermigrationdiagnostic)

**Cuándo usarla**　Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos.

**Qué se obtiene**　Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
DraftAudioRenderMigrationDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `documentPath: string` | — |
| `pointer: string` | — |

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1084)

## DraftAudioRenderProvenanceDiagnostic

[EN](../../../../en/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancediagnostic) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancediagnostic) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancediagnostic)

**Cuándo usarla**　Rastrea el origen de un render de audio a través de varias migraciones.

**Qué se obtiene**　Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
DraftAudioRenderProvenanceDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `hopIndex: number` | — |
| `renderId: string` | — |

**Usado por** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1467)

## DraftAudioRenderProvenanceHop

[EN](../../../../en/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancehop) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancehop) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancehop)

**Cuándo usarla**　Rastrea el origen de un render de audio a través de varias migraciones.

**Qué se obtiene**　Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
DraftAudioRenderProvenanceHop
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `kind: "score-edit" \| "migration"` | — |

**Usado por** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1463)

## DraftAudioRenderProvenanceLimits

[EN](../../../../en/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancelimits) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancelimits) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancelimits)

**Cuándo usarla**　Rastrea el origen de un render de audio a través de varias migraciones.

**Qué se obtiene**　Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
DraftAudioRenderProvenanceLimits
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `historyLimits: OstfpLimits` | — |
| `maxHops: number` | — |
| `maxTotalArchiveBytes: number` | — |
| `maxTotalExpandedBytes: number` | — |

**Usado por** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1456)

## DraftOstfpBaselineProjectionOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#draftostfpbaselineprojectionoptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#draftostfpbaselineprojectionoptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#draftostfpbaselineprojectionoptions)

**Cuándo usarla**　Abre un proyecto de producción compatible en una aplicación 5.4.

**Qué se obtiene**　Crea un paquete 5.4 con las referencias activas vinculadas de nuevo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
DraftOstfpBaselineProjectionOptions
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `preparedSession?: BaselinePreparedSessionProjection` | — |
| `maxArchivedEvidenceBytes?: number` | — |

**Usado por** [projectCandidateOstfpToBaseline](migrate.md#projectcandidateostfptobaseline) · [projectDraftOstfpToBaseline](migrate.md#projectdraftostfptobaseline) · [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection)

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L878)

## expandLite

[EN](../../../../en/sdk/reference/typescript/migrate.md#expandlite) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#expandlite) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#expandlite)

**Cuándo usarla**　Usa como partitura una canción Lite escrita con compases y acordes.

**Qué se obtiene**　Obtén una partitura Core con compases y acordes en intervalos de ticks. La operación sobre bytes conserva el archivo Lite original.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

![4 bar de progresión de chord en el marcador de la puntuación](../../../../../images/api/es/chord-chart.svg)

Al expandir cuatro compases Lite a Core, Am, F, C y G ocupan un compás de 3840 ticks cada uno. Usa el inicio y la duración para colocar cada nombre sobre la partitura.

Expandir un valor lógico JSON a Core 5.4.0 bajo un límite de evento de salida seleccionado por el llamador.

~~~typescript
expandLite(value: unknown, maxEvents: number): { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { at: number; bpm: number; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources: never[]; }
~~~

**Llamada** `expandLite(value, maxEvents)`

**Devuelve** `{ format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { at: number; bpm: number; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources: never[]; }`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L415) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage)

## expandLiteBytes

[EN](../../../../en/sdk/reference/typescript/migrate.md#expandlitebytes) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#expandlitebytes) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#expandlitebytes)

**Cuándo usarla**　Usa como partitura una canción Lite escrita con compases y acordes.

**Qué se obtiene**　Obtén una partitura Core con compases y acordes en intervalos de ticks. La operación sobre bytes conserva el archivo Lite original.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Expandir los bajos limitados Lite UTF-8 mientras se mantiene el artefato original exacto.

~~~typescript
expandLiteBytes(source: Uint8Array, maxByteLength: number, maxEvents: number): { original: ByteSequence; core: { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { ...; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources:...
~~~

**Llamada** `expandLiteBytes(source, maxByteLength, maxEvents)`

**Devuelve** `{ original: ByteSequence; core: { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { ...; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources:...`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L8) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../examples/sdk/first-chart/chart.mjs#L7)

## extractDraftOstfpBaselineBlockedCompanions

[EN](../../../../en/sdk/reference/typescript/migrate.md#extractdraftostfpbaselineblockedcompanions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#extractdraftostfpbaselineblockedcompanions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#extractdraftostfpbaselineblockedcompanions)

**Cuándo usarla**　Conserva los documentos auxiliares que no admite la proyección a 5.4.

**Qué se obtiene**　Extrae esos miembros junto con la identidad del ZIP original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Conserva los bytes de compañeros bloqueados junto con su identidad ZIP exacta.

~~~typescript
extractDraftOstfpBaselineBlockedCompanions(source: Uint8Array, limits: OstfpLimits, maxExtractedBytes: number): Promise<Readonly<{ scope: "draft-ostfp-baseline-blocked-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>
~~~

**Llamada** `await extractDraftOstfpBaselineBlockedCompanions(source, limits, maxExtractedBytes)`

**Devuelve** `Promise<Readonly<{ scope: "draft-ostfp-baseline-blocked-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L820) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4632)

## extractOstfpMigrationEvidence

[EN](../../../../en/sdk/reference/typescript/migrate.md#extractostfpmigrationevidence) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#extractostfpmigrationevidence) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#extractostfpmigrationevidence)

**Cuándo usarla**　Identifica qué pruebas hay que reemitir después de migrar.

**Qué se obtiene**　Coteja los materiales de origen, las referencias y los recursos para extraer las pruebas registradas en 5.4.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Lea los miembros de la base de evidencia exactas que requieren una revisión explícita para el proyecto de migración.

~~~typescript
extractOstfpMigrationEvidence(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; evidence:...
~~~

**Llamada** `await extractOstfpMigrationEvidence(source, limits)`

**Devuelve** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; evidence:...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L47) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L900)

## extractOstfpMigrationReviewCompanions

[EN](../../../../en/sdk/reference/typescript/migrate.md#extractostfpmigrationreviewcompanions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#extractostfpmigrationreviewcompanions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#extractostfpmigrationreviewcompanions)

**Cuándo usarla**　Conserva los documentos auxiliares que requieren revisión humana tras la migración.

**Qué se obtiene**　Extrae los bytes originales de los miembros 5.4 correspondientes antes de volver a vincular las referencias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Extraer los miembros de la línea de base exacta que necesitan revisar antes de diseñar un rebinding.

~~~typescript
extractOstfpMigrationReviewCompanions(source: Uint8Array, limits: OstfpLimits, maxExtractedBytes: number): Promise<Readonly<{ scope: "ostfp-migration-review-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>
~~~

**Llamada** `await extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)`

**Devuelve** `Promise<Readonly<{ scope: "ostfp-migration-review-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L833) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2577)

## inspectDraftAudioRenderProvenance

[EN](../../../../en/sdk/reference/typescript/migrate.md#inspectdraftaudiorenderprovenance) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectdraftaudiorenderprovenance) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#inspectdraftaudiorenderprovenance)

**Cuándo usarla**　Rastrea el origen de un render de audio a través de varias migraciones.

**Qué se obtiene**　Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Siga la cadena declarada de uno render bajo los límites de la historia independiente y cumulativa.

~~~typescript
inspectDraftAudioRenderProvenance(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, limits: DraftAudioRenderProvenanceLimits): Promise<Readonly<{ status: "baseline" | "unlinked" | "incomplete"; hops: readonly DraftAudioRenderProvenanceHop[]; renderId: string; historyArchiveBytes: number; historyExpandedBytes: number; diagnostic: DraftAudioRenderProvenanceDiagnostic | null; }>>
~~~

**Llamada** `await inspectDraftAudioRenderProvenance(draft, renderId, limits)`

**Devuelve** `Promise<Readonly<{ status: "baseline" | "unlinked" | "incomplete"; hops: readonly DraftAudioRenderProvenanceHop[]; renderId: string; historyArchiveBytes: number; historyExpandedBytes: number; diagnostic: DraftAudioRenderProvenanceDiagnostic | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1473) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4234)

## inspectDraftHistoryProject

[EN](../../../../en/sdk/reference/typescript/migrate.md#inspectdrafthistoryproject) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectdrafthistoryproject) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#inspectdrafthistoryproject)

**Cuándo usarla**　Examina un paquete 5.4 guardado en el historial del proyecto.

**Qué se obtiene**　Lee el ZIP histórico con un límite de tamaño independiente.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Explicitamente se abre un proyecto de base histórico bajo los límites independientes de ZIP.

~~~typescript
inspectDraftHistoryProject(draft: OstfpInspection<"6.0.0-draft.1">, historyId: string, limits: OstfpLimits): Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: Readonly<{ original: ByteSequence; archiveIdentity: Readonly<...>; ... 9 more ...; blockers: readonly Readonly<...>[]; }>; evidenceProfiles: readonly Readonly<...>[]; }>>
~~~

**Llamada** `await inspectDraftHistoryProject(draft, historyId, limits)`

**Devuelve** `Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: Readonly<{ original: ByteSequence; archiveIdentity: Readonly<...>; ... 9 more ...; blockers: readonly Readonly<...>[]; }>; evidenceProfiles: readonly Readonly<...>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L316) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3882)

## inspectDraftHistorySnapshot

[EN](../../../../en/sdk/reference/typescript/migrate.md#inspectdrafthistorysnapshot) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectdrafthistorysnapshot) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#inspectdrafthistorysnapshot)

**Cuándo usarla**　Abre desde el historial un proyecto de borrador justo antes de una edición.

**Qué se obtiene**　Selecciona y examina la instantánea deseada.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Explicitamente abrir un proyecto de proyecto registrado pre-edit bajo los límites independientes de ZIP.

~~~typescript
inspectDraftHistorySnapshot(draft: OstfpInspection<"6.0.0-draft.1">, historyId: string, limits: OstfpLimits): Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: OstfpWithExternalAssets<"6.0.0-draft.1">; }>>
~~~

**Llamada** `await inspectDraftHistorySnapshot(draft, historyId, limits)`

**Devuelve** `Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: OstfpWithExternalAssets<"6.0.0-draft.1">; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L353) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4049)

## inspectDraftOstfpBaselineCompanions

[EN](../../../../en/sdk/reference/typescript/migrate.md#inspectdraftostfpbaselinecompanions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectdraftostfpbaselinecompanions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#inspectdraftostfpbaselinecompanions)

**Cuándo usarla**　Comprueba qué documentos auxiliares se pueden proyectar a 5.4.

**Qué se obtiene**　Identifica los documentos que impiden la proyección y sus motivos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Inspecciona la compatibilidad del compañero sin construir un paquete de base.

~~~typescript
inspectDraftOstfpBaselineCompanions(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "draft-ostfp-baseline-companions"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; blockers: readonly Readonly<{ code: "generation-subject-reissue-required" | ... 2 more ... | "unsupported-companion"; ... 4 more ...; pointer: `/documents/${number}`; }>[]; }>>
~~~

**Llamada** `await inspectDraftOstfpBaselineCompanions(source, limits)`

**Devuelve** ``Promise<Readonly<{ scope: "draft-ostfp-baseline-companions"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; blockers: readonly Readonly<{ code: "generation-subject-reissue-required" | ... 2 more ... | "unsupported-companion"; ... 4 more ...; pointer: `Documentación /$`; }>[]; }>>``

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L815) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4596)

## inspectMigratedGenerationLineage

[EN](../../../../en/sdk/reference/typescript/migrate.md#inspectmigratedgenerationlineage) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectmigratedgenerationlineage) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#inspectmigratedgenerationlineage)

**Cuándo usarla**　Rastrea la solicitud y el candidato que dieron origen al Context de generación.

**Qué se obtiene**　Relaciona el candidato anterior elegido con las pruebas del nuevo Context.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

Asociar un nuevo proyecto de evidencia de contexto con un candidato histórico explicitamente seleccionado.

~~~typescript
inspectMigratedGenerationLineage(source: Uint8Array, limits: OstfpLimits, draft: Uint8Array, draftLimits: OstfpLimits, context: Uint8Array, maxContextBytes: number, selection: MigratedGenerationSelection): Promise<Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; documentPath: string; ... 4 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>>
~~~

**Llamada** `await inspectMigratedGenerationLineage(source, limits, draft, draftLimits, context, maxContextBytes, selection)`

**Devuelve** `Promise<Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; documentPath: string; ... 4 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L174) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L992)

## LiteCollapseError

[EN](../../../../en/sdk/reference/typescript/migrate.md#litecollapseerror) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#litecollapseerror) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#litecollapseerror)

**Cuándo usarla**　Explica qué partes de una partitura no se pueden enviar como Lite.

**Qué se obtiene**　Consulta los elementos no representables y los motivos para decidir si conviene enviar la partitura Core.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite)

~~~typescript
LiteCollapseError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `issues: readonly LiteCollapseIssue[]` | — |
| `report?: Readonly<Record<string, unknown>>` | — |
| `constructor(readonly pointer: string, readonly reason: LiteCollapseReason, readonly documentPath?: string, issues: readonly LiteCollapseIssue[] = [{ pointer, reason }], readonly truncated = false): LiteCollapseError` | — |

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L522) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion)

## LiteCollapseIssue

[EN](../../../../en/sdk/reference/typescript/migrate.md#litecollapseissue) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#litecollapseissue) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#litecollapseissue)

**Cuándo usarla**　Explica qué partes de una partitura no se pueden enviar como Lite.

**Qué se obtiene**　Consulta los elementos no representables y los motivos para decidir si conviene enviar la partitura Core.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite)

~~~typescript
LiteCollapseIssue
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `pointer: string` | — |
| `reason: LiteCollapseReason` | — |
| `documentPath?: string` | — |

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L514)

## LiteCollapseReason

[EN](../../../../en/sdk/reference/typescript/migrate.md#litecollapsereason) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#litecollapsereason) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#litecollapsereason)

**Cuándo usarla**　Explica qué partes de una partitura no se pueden enviar como Lite.

**Qué se obtiene**　Consulta los elementos no representables y los motivos para decidir si conviene enviar la partitura Core.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite)

~~~typescript
type LiteCollapseReason = "outside-subset" | "source-member" | "missing-member" | "array-length" | "different-value"
~~~

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L512)

## LiteConversionLocations

[EN](../../../../en/sdk/reference/typescript/migrate.md#liteconversionlocations) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#liteconversionlocations) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#liteconversionlocations)

**Cuándo usarla**　Envía una canción Lite a otro DAW como archivo Core.

**Qué se obtiene**　Identifica el origen y el resultado y guarda los bytes de Core.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
LiteConversionLocations
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `sourceUri: string` | — |
| `outputUri: string` | — |

**Usado por** [convertCoreToLite](migrate.md#convertcoretolite) · [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) · [convertLiteToCore](migrate.md#convertlitetocore) · [convertOstfpToLite](migrate.md#convertostfptolite) · [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult)

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L14) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion)

## LiteOmittedSongField

[EN](../../../../en/sdk/reference/typescript/migrate.md#liteomittedsongfield) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#liteomittedsongfield) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#liteomittedsongfield)

**Cuándo usarla**　Permite omitir ciertos datos de la canción al intercambiarla en Lite.

**Qué se obtiene**　Proyecta con las omisiones de Song permitidas expresamente. Usa la conversión estricta si el viaje de ida y vuelta debe conservar todo.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
type LiteOmittedSongField = "subtitle" | "description" | "languages"
~~~

**Usado por** [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) · [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult) · [projectCoreToLite](migrate.md#projectcoretolite) · [projectOstfpToLite](migrate.md#projectostfptolite)

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L49)

## LiteWindowNote

[EN](../../../../en/sdk/reference/typescript/migrate.md#litewindownote) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#litewindownote) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#litewindownote)

**Cuándo usarla**　Lee solo las notas melódicas que se solapan con los compases visibles de una partitura Lite.

**Qué se obtiene**　Obtén los ticks inicial y final a 960 PPQ, la altura y la velocidad MIDI si se indicó.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite)

~~~typescript
LiteWindowNote
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `endTick: number` | — |
| `pitch: number` | — |
| `velocity?: number` | — |

**Usado por** [readLiteNoteWindow](migrate.md#readlitenotewindow)

[Declaración](../../../../../../sdk/typescript/src/lite-note-window.ts#L4)

## matchesMigrationHistoryMember

[EN](../../../../en/sdk/reference/typescript/migrate.md#matchesmigrationhistorymember) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#matchesmigrationhistorymember) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#matchesmigrationhistorymember)

**Cuándo usarla**　Verifica que un archivo del historial sea el original registrado.

**Qué se obtiene**　Compara la identidad declarada con los bytes reales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Compare a un miembro de la historia ya vinculado con su declaración exacta de identidad.

~~~typescript
matchesMigrationHistoryMember(member: ByteSequence, expected: ArtifactIdentity): Promise<boolean>
~~~

**Llamada** `await matchesMigrationHistoryMember(member, expected)`

**Devuelve** `Promise<boolean>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L417) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5190)

## migrateCoreToNativeDraft

[EN](../../../../en/sdk/reference/typescript/migrate.md#migratecoretonativedraft) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#migratecoretonativedraft) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#migratecoretonativedraft)

**Cuándo usarla**　Migra una partitura 5.4 suelta a un formato de borrador 6.0 compatible.

**Qué se obtiene**　Identifica y conserva tanto el Core migrado como el material 5.4 original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Migra un 5.4 Cuerpo y devolver ambos artefactos exactos.

~~~typescript
migrateCoreToNativeDraft(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**Llamada** `await migrateCoreToNativeDraft(source, maxByteLength)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L478) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L822)

## migrateCoreWithSuppliedResources

[EN](../../../../en/sdk/reference/typescript/migrate.md#migratecorewithsuppliedresources) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#migratecorewithsuppliedresources) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#migratecorewithsuppliedresources)

**Cuándo usarla**　Migrar un archivo antiguo con las grabaciones disponibles

**Qué se obtiene**　Comprueba cada recurso por ID y recupera el archivo convertido con sus URI relativas y los archivos comprobados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Comprobar dos WAV de la misma duración](../../../../../images/workshop/es/recording-identity.svg)

Las dos tomas de Daybreak duran 15 segundos. Difieren en el cuarto compás y solo la original coincide con el hash guardado.

Migra un archivo Core 5.4 independiente a 6.0 con los bytes elegidos por el anfitrión para cada recurso.

~~~typescript
migrateCoreWithSuppliedResources(source: Uint8Array, suppliedResources: ReadonlyMap<string, Uint8Array>, maxScoreBytes: number, maxResourceBytes: number, maxTotalResourceBytes: number): Promise<Readonly<{ migration: Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<...>; inspection: CoreInspection<...>; }>; resources: readonly Readonly<...>[]; }>>
~~~

**Llamada** `await migrateCoreWithSuppliedResources(source, suppliedResources, maxScoreBytes, maxResourceBytes, maxTotalResourceBytes)`

**Devuelve** `Promise<Readonly<{ migration: Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<...>; inspection: CoreInspection<...>; }>; resources: readonly Readonly<...>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L423) · [Contrato de la operación](../../API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/upgrade-with-media.mjs#L7)

## MigratedGenerationSelection

[EN](../../../../en/sdk/reference/typescript/migrate.md#migratedgenerationselection) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#migratedgenerationselection) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#migratedgenerationselection)

**Cuándo usarla**　Rastrea la solicitud y el candidato que dieron origen al Context de generación.

**Qué se obtiene**　Relaciona el candidato anterior elegido con las pruebas del nuevo Context.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

~~~typescript
MigratedGenerationSelection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `candidateId: string` | — |
| `contextRole: "base" \| "output"` | — |
| `snapshotLimits: OstfpLimits` | — |

**Usado por** [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) · [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage)

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L182)

## migrateDraftCoreToCandidate

[EN](../../../../en/sdk/reference/typescript/migrate.md#migratedraftcoretocandidate) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#migratedraftcoretocandidate) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#migratedraftcoretocandidate)

**Cuándo usarla**　Migra una partitura o paquete de borrador al formato candidato posterior.

**Qué se obtiene**　Obtén la salida candidata para el subconjunto compatible. Los miembros del paquete ajenos al cambio conservan sus bytes originales.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Convertir un diseño único de Cuerpo en el subset verificado compatible con la base.

~~~typescript
migrateDraftCoreToCandidate(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**Llamada** `await migrateDraftCoreToCandidate(source, maxByteLength)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L508) · [Contrato de la operación](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L823)

## migrateDraftOstfpToCandidate

[EN](../../../../en/sdk/reference/typescript/migrate.md#migratedraftostfptocandidate) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#migratedraftostfptocandidate) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#migratedraftostfptocandidate)

**Cuándo usarla**　Migra una partitura o paquete de borrador al formato candidato posterior.

**Qué se obtiene**　Obtén la salida candidata para el subconjunto compatible. Los miembros del paquete ajenos al cambio conservan sus bytes originales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Convertir un proyecto de OSTFP, manteniendo su ZIP original y los bytes de miembro inalterados.

~~~typescript
migrateDraftOstfpToCandidate(source: Uint8Array, limits: OstfpLimits, options: { readonly reissueAudioRenders?: boolean } = {}): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: OstfpWithExternalAssets<...>; }>>
~~~

**Llamada** `await migrateDraftOstfpToCandidate(source, limits, options)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: OstfpWithExternalAssets<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L636) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L18)

## migrateOstfpToNativeDraft

[EN](../../../../en/sdk/reference/typescript/migrate.md#migrateostfptonativedraft) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#migrateostfptonativedraft) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#migrateostfptonativedraft)

**Cuándo usarla**　Crea un paquete de borrador a partir de un proyecto 5.4.

**Qué se obtiene**　Obtén el ZIP migrado para una versión compatible y rastrea su origen.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Escriba y reabre el proyecto de migración 1 de un paquete de base elegible.

~~~typescript
migrateOstfpToNativeDraft(source: Uint8Array, limits: OstfpLimits, options: OstfpMigrationOptions = {}): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: B...
~~~

**Llamada** `await migrateOstfpToNativeDraft(source, limits, options)`

**Devuelve** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: B...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L559) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L17)

## MusicXmlInitialTempoPreview

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlinitialtempopreview) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlinitialtempopreview) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlinitialtempopreview)

**Cuándo usarla**　Revisar el tempo inicial de MusicXML antes de importarlo en Core.

**Qué se obtiene**　Revisa el tempo de reproducción e impreso, ambas identidades y las ubicaciones de los elementos omitidos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Datos de revisión e identidades de las dos entradas.

~~~typescript
type MusicXmlInitialTempoPreview = ReturnType<typeof preview> & { readonly baseSha256: string; readonly sourceSha256: string; }
~~~

**Usado por** [previewMusicXmlInitialTempo](migrate.md#previewmusicxmlinitialtempo)

[Declaración](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L33)

## MusicXmlOstfpRepeatOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlostfprepeatoptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlostfprepeatoptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlostfprepeatoptions)

**Cuándo usarla**　Solicita una revisión de grabación para la repetición

**Qué se obtiene**　Elige el Performance Plan de destino y si se deben revisar las grabaciones.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Selecciona el plan finito y revisa opcionalmente las tramas de origen de las grabaciones nativas.

~~~typescript
MusicXmlOstfpRepeatOptions
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `reviewRecordings?: boolean` | — |

**Usado por** [previewMusicXmlOstfpRepeat](migrate.md#previewmusicxmlostfprepeat)

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L34)

## MusicXmlOstfpRepeatPreview

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlostfprepeatpreview) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlostfprepeatpreview) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlostfprepeatpreview)

**Cuándo usarla**　Revisar una repetición de MusicXML antes de importarla en OSTFP.

**Qué se obtiene**　Revisa el mapa de compases, el orden de visitas y los miembros modificados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Revisa la repetición finita, la identidad exacta del archivo y los miembros que cambiarían.

~~~typescript
type MusicXmlOstfpRepeatPreview = Omit<MusicXmlRepeatPreview, "kind"> & { readonly kind: "MusicXMLRepeatPackagePreview"; readonly packageSha256: string; readonly changedMembers: readonly string[]; readonly recordingReview?: Awaited<ReturnType<typeof reviewNativeRecordings>>; }
~~~

**Usado por** [previewMusicXmlOstfpRepeat](migrate.md#previewmusicxmlostfprepeat)

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L26)

## MusicXmlOstfpRepeatResult

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlostfprepeatresult) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlostfprepeatresult) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlostfprepeatresult)

**Cuándo usarla**　Revisa el candidato OSTFP y los miembros modificados

**Qué se obtiene**　Obtén el archivo preparado, los miembros modificados y las identidades de entrada y salida.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Candidato de paquete preparado o rechazo estricto con las omisiones propuestas.

~~~typescript
type MusicXmlOstfpRepeatResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: PackageReport & { readonly output: PackageIdentity } } | { readonly status: "rejected"; readonly candidate?: never; readonly report: PackageReport }
~~~

**Usado por** [stageMusicXmlOstfpRepeat](migrate.md#stagemusicxmlostfprepeat)

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L52)

## MusicXmlOstfpRepeatStageOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlostfprepeatstageoptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlostfprepeatstageoptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlostfprepeatstageoptions)

**Cuándo usarla**　Aplica una vista previa de repetición OSTFP aprobada

**Qué se obtiene**　Indica el plan de destino y la política para las omisiones de formato.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Proporciona la vista previa revisada y decide si se omite el formato no admitido.

~~~typescript
MusicXmlOstfpRepeatStageOptions
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `accepted: MusicXmlOstfpRepeatPreview` | — |
| `allowOmissions?: boolean` | — |

**Usado por** [stageMusicXmlOstfpRepeat](migrate.md#stagemusicxmlostfprepeat)

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L39)

## MusicXmlRepeatOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlrepeatoptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlrepeatoptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlrepeatoptions)

**Cuándo usarla**　Elige el ID del Performance Plan que añadir a Core.

**Qué se obtiene**　Especifica un ID para el candidato y coteja un plan guardado idéntico.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Identifica el Performance Plan finito en el Score Core existente.

~~~typescript
MusicXmlRepeatOptions
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `planId: string` | — |

**Usado por** [previewMusicXmlRepeat](migrate.md#previewmusicxmlrepeat)

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L13)

## MusicXmlRepeatPreview

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlrepeatpreview) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlrepeatpreview) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlrepeatpreview)

**Cuándo usarla**　Revisar una repetición de MusicXML antes de importarla a un Core existente.

**Qué se obtiene**　Consulte el mapa de compases, el orden de los Visit y los SHA-256 de las tres entradas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Revisa las visitas finitas y las identidades exactas de XML, Core y mapa de compases.

~~~typescript
type MusicXmlRepeatPreview = ReturnType<typeof planRepeat> & { readonly sourceSha256: string; readonly baseSha256: string; readonly mappingSha256: string; }
~~~

**Usado por** [previewMusicXmlRepeat](migrate.md#previewmusicxmlrepeat)

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L24) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

## MusicXmlRepeatResult

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlrepeatresult) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlrepeatresult) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlrepeatresult)

**Cuándo usarla**　Consulta el resultado de la repetición y las pérdidas de conversión.

**Qué se obtiene**　Consulta el resultado completo, parcial o rechazado y las identidades de entrada y salida.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Candidato preparado o rechazo estricto con las omisiones de formato.

~~~typescript
type MusicXmlRepeatResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: RepeatReport & { readonly output: CoreIdentity } } | { readonly status: "rejected"; readonly candidate?: never; readonly report: RepeatReport }
~~~

**Usado por** [stageMusicXmlRepeat](migrate.md#stagemusicxmlrepeat)

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L40)

## MusicXmlRepeatStageOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlrepeatstageoptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlrepeatstageoptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlrepeatstageoptions)

**Cuándo usarla**　Indica la repetición revisada y las omisiones de formato permitidas.

**Qué se obtiene**　Verifica el candidato preparado con la vista previa y la política de omisiones.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Proporciona la vista previa exacta y decide explícitamente si se omite el formato no admitido.

~~~typescript
MusicXmlRepeatStageOptions
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `accepted: MusicXmlRepeatPreview` | — |
| `allowOmissions?: boolean` | — |

**Usado por** [stageMusicXmlRepeat](migrate.md#stagemusicxmlrepeat)

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L18)

## MusicXmlTempoError

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmltempoerror) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmltempoerror) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmltempoerror)

**Cuándo usarla**　Identificar por qué falló la importación del tempo MusicXML.

**Qué se obtiene**　Usa el código para distinguir entradas no válidas, cambios tras la vista previa y conflictos de tempo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Diagnóstico de la operación de tempo inicial de MusicXML.

~~~typescript
MusicXmlTempoError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `constructor(readonly code: string, message: string): MusicXmlTempoError` | — |

[Declaración](../../../../../../sdk/typescript/src/musicxml-tempo.ts#L13) · [Contrato de la operación](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## MusicXmlTempoOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmltempooptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmltempooptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmltempooptions)

**Cuándo usarla**　Vincular una marca de tempo impresa al compás inicial.

**Qué se obtiene**　Indica el compás inicial vinculado y el ID de una marca de tempo nueva.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

IDs de Notation para vincular o insertar una marca de tempo inicial.

~~~typescript
MusicXmlTempoOptions
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `measureId?: string` | — |
| `markId?: string` | — |

**Usado por** [previewMusicXmlInitialTempo](migrate.md#previewmusicxmlinitialtempo)

[Declaración](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L20)

## MusicXmlTempoResult

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmltemporesult) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmltemporesult) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmltemporesult)

**Cuándo usarla**　Mostrar si la importación del tempo inicial es completa o parcial.

**Qué se obtiene**　Distingue los resultados completos, parciales y rechazados y consulta el candidato y las omisiones.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Candidato de tempo inicial o rechazo estricto con ubicaciones de las omisiones.

~~~typescript
type MusicXmlTempoResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: TempoReport & { readonly output: CoreIdentity } } | { readonly status: "rejected"; readonly candidate?: never; readonly report: TempoReport }
~~~

**Usado por** [stageMusicXmlInitialTempo](migrate.md#stagemusicxmlinitialtempo)

[Declaración](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L48)

## MusicXmlTempoStageOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmltempostageoptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmltempostageoptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmltempostageoptions)

**Cuándo usarla**　Comprobar si el XML original o el Core cambió tras la revisión.

**Qué se obtiene**　Usa ambos SHA-256 y la política de omisión para comprobar un candidato antes de aplicarlo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Identidades del XML y Core revisados y política de omisión del usuario.

~~~typescript
MusicXmlTempoStageOptions
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `expectedSourceSha256: string` | — |
| `expectedBaseSha256: string` | — |
| `allowOmissions?: boolean` | — |

**Usado por** [stageMusicXmlInitialTempo](migrate.md#stagemusicxmlinitialtempo)

[Declaración](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L26)

## planNativeOstfpMigration

[EN](../../../../en/sdk/reference/typescript/migrate.md#plannativeostfpmigration) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#plannativeostfpmigration) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#plannativeostfpmigration)

**Cuándo usarla**　Comprueba si un proyecto 5.4 cumple las condiciones de migración.

**Qué se obtiene**　Evalúa la aptitud y el alcance conservando el ZIP original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Determina la elegibilidad del prototipo de paquete sin escribirlo o reincorporarlo.

~~~typescript
planNativeOstfpMigration(source: Awaited<ReturnType<typeof inspectOstfpMigrationSource>>, options: OstfpMigrationOptions = {}): Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>
~~~

**Llamada** `planNativeOstfpMigration(source, options)`

**Devuelve** `Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L28) · [Contrato de la operación](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L840)

## planOstfpGenerationReissue

[EN](../../../../en/sdk/reference/typescript/migrate.md#planostfpgenerationreissue) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#planostfpgenerationreissue) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#planostfpgenerationreissue)

**Cuándo usarla**　Prepara la revinculación de solicitudes o documentos Context anteriores tras la migración.

**Qué se obtiene**　Consulta el historial de solicitudes y sus materiales para elegir qué reemitir.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

Inspectar los contextos históricos de la generación antes de que cualquier proyecto de evidencia sea reeditado.

~~~typescript
planOstfpGenerationReissue(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; contexts:...
~~~

**Llamada** `await planOstfpGenerationReissue(source, limits, snapshotLimits)`

**Devuelve** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; contexts:...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L86) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../examples/sdk/generation_from_history.mjs#L22)

## previewMusicXmlInitialTempo

[EN](../../../../en/sdk/reference/typescript/migrate.md#previewmusicxmlinitialtempo) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#previewmusicxmlinitialtempo) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#previewmusicxmlinitialtempo)

**Cuándo usarla**　Revisar el tempo inicial de MusicXML antes de importarlo en Core.

**Qué se obtiene**　Revisa el tempo de reproducción e impreso, ambas identidades y las ubicaciones de los elementos omitidos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Previsualiza el tempo inicial de MusicXML 4.0 en OSTF Core 6.0.0.

~~~typescript
previewMusicXmlInitialTempo(xml: Uint8Array, score: Uint8Array, options: MusicXmlTempoOptions = {}): Promise<MusicXmlInitialTempoPreview>
~~~

**Llamada** `await previewMusicXmlInitialTempo(xml, score, options)`

**Devuelve** `Promise<MusicXmlInitialTempoPreview>`

[Declaración](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L181) · [Contrato de la operación](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs#L83)

## previewMusicXmlOstfpRepeat

[EN](../../../../en/sdk/reference/typescript/migrate.md#previewmusicxmlostfprepeat) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#previewmusicxmlostfprepeat) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#previewmusicxmlostfprepeat)

**Cuándo usarla**　Revisar una repetición de MusicXML antes de importarla en OSTFP.

**Qué se obtiene**　Revisa el mapa de compases, el orden de visitas y los miembros modificados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Previsualiza una repetición finita de MusicXML en OSTFP 2.0 y revisa opcionalmente las ventanas de grabación nativa.

~~~typescript
previewMusicXmlOstfpRepeat(xml: Uint8Array, packageBytes: Uint8Array, mapping: Uint8Array, { planId, reviewRecordings = false }: MusicXmlOstfpRepeatOptions): Promise<MusicXmlOstfpRepeatPreview>
~~~

**Llamada** `await previewMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, reviewRecordings = false })`

**Devuelve** `Promise<MusicXmlOstfpRepeatPreview>`

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L186) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L252)

## previewMusicXmlRepeat

[EN](../../../../en/sdk/reference/typescript/migrate.md#previewmusicxmlrepeat) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#previewmusicxmlrepeat) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#previewmusicxmlrepeat)

**Cuándo usarla**　Revisar una repetición de MusicXML antes de importarla a un Core existente.

**Qué se obtiene**　Consulte el mapa de compases, el orden de los Visit y los SHA-256 de las tres entradas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Previsualiza una repetición finita de MusicXML sobre los compases mapeados de un Score Core 6.0.0.

~~~typescript
previewMusicXmlRepeat(xml: Uint8Array, score: Uint8Array, mapping: Uint8Array, { planId }: MusicXmlRepeatOptions): Promise<MusicXmlRepeatPreview>
~~~

**Llamada** `await previewMusicXmlRepeat(xml, score, mapping, { planId })`

**Devuelve** `Promise<MusicXmlRepeatPreview>`

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L161) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L35)

## projectCandidateCoreToBaseline

[EN](../../../../en/sdk/reference/typescript/migrate.md#projectcandidatecoretobaseline) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#projectcandidatecoretobaseline) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#projectcandidatecoretobaseline)

**Cuándo usarla**　Envía una partitura 6.0 compatible a un DAW que lee 5.4.

**Qué se obtiene**　Obtén la proyección a Core 5.4 para los casos que permiten recuperar la partitura original al migrarla de nuevo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Proyecto de un candidato Core a 5.4 cuando la versión-sólo reproducir reproduce los bytes exactos del candidato.

~~~typescript
projectCandidateCoreToBaseline(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**Llamada** `await projectCandidateCoreToBaseline(source, maxByteLength)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L541) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L821)

## projectCandidateOstfpToBaseline

[EN](../../../../en/sdk/reference/typescript/migrate.md#projectcandidateostfptobaseline) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#projectcandidateostfptobaseline) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#projectcandidateostfptobaseline)

**Cuándo usarla**　Abre un proyecto de producción compatible en una aplicación 5.4.

**Qué se obtiene**　Crea un paquete 5.4 con las referencias activas vinculadas de nuevo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Proyecto de un paquete de candidatos con compañeros activos apoyados en fijo 5.4.

~~~typescript
projectCandidateOstfpToBaseline(source: Uint8Array, limits: OstfpLimits, options: DraftOstfpBaselineProjectionOptions = {}): Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...
~~~

**Llamada** `await projectCandidateOstfpToBaseline(source, limits, options)`

**Devuelve** `Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L890) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L21)

## projectCoreToLite

[EN](../../../../en/sdk/reference/typescript/migrate.md#projectcoretolite) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#projectcoretolite) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#projectcoretolite)

**Cuándo usarla**　Permite omitir ciertos datos de la canción al intercambiarla en Lite.

**Qué se obtiene**　Proyecta con las omisiones de Song permitidas expresamente. Usa la conversión estricta si el viaje de ida y vuelta debe conservar todo.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Proyecto independiente Core to Lite con omisiones de metadatos de canciones expresamente autorizadas.

~~~typescript
projectCoreToLite(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, omitSongFields: readonly LiteOmittedSongField[], locations: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>
~~~

**Llamada** `await projectCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, omitSongFields, locations)`

**Devuelve** `Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L60) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../examples/sdk/lite-projection/inspect.mjs#L6)

## projectDraftCoreToBaseline

[EN](../../../../en/sdk/reference/typescript/migrate.md#projectdraftcoretobaseline) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#projectdraftcoretobaseline) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#projectdraftcoretobaseline)

**Cuándo usarla**　Envía una partitura 6.0 compatible a un DAW que lee 5.4.

**Qué se obtiene**　Obtén la proyección a Core 5.4 para los casos que permiten recuperar la partitura original al migrarla de nuevo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Proyecto de diseño independiente Core cuando la migración de base reproduce la entrada exacta.

~~~typescript
projectDraftCoreToBaseline(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**Llamada** `await projectDraftCoreToBaseline(source, maxByteLength)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L522) · [Contrato de la operación](../../API_REFERENCE.md#standalone-draft-core-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L896)

## projectDraftOstfpToBaseline

[EN](../../../../en/sdk/reference/typescript/migrate.md#projectdraftostfptobaseline) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#projectdraftostfptobaseline) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#projectdraftostfptobaseline)

**Cuándo usarla**　Abre un proyecto de producción compatible en una aplicación 5.4.

**Qué se obtiene**　Crea un paquete 5.4 con las referencias activas vinculadas de nuevo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Proyecto de los miembros del proyecto activos actuales en un paquete de 5.4 con compañeros recién vinculados.

~~~typescript
projectDraftOstfpToBaseline(source: Uint8Array, limits: OstfpLimits, options: DraftOstfpBaselineProjectionOptions = {}): Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...
~~~

**Llamada** `await projectDraftOstfpToBaseline(source, limits, options)`

**Devuelve** `Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L884) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1101)

## projectOstfpToLite

[EN](../../../../en/sdk/reference/typescript/migrate.md#projectostfptolite) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#projectostfptolite) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#projectostfptolite)

**Cuándo usarla**　Exportar un proyecto con solo el score a Lite para el grupo.

**Qué se obtiene**　Omite solo el subtítulo, la descripción o la lista de idiomas autorizados y registra su ubicación y proyecto de origen. Los recursos o documentos de producción impiden la conversión.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Exporta a Lite un proyecto que solo envuelve el score e identifica los campos omitidos dentro de su miembro en el archivo.

~~~typescript
projectOstfpToLite(source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string, maxOutputBytes: number, maxEvents: number, omitSongFields: readonly LiteOmittedSongField[], locations: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>
~~~

**Llamada** `await projectOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, omitSongFields, locations)`

**Devuelve** `Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L135) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../examples/sdk/lite-projection/project.mjs#L6)

## projectOstfpToScore

[EN](../../../../en/sdk/reference/typescript/migrate.md#projectostfptoscore) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#projectostfptoscore) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#projectostfptoscore)

**Cuándo usarla**　Envía a otra aplicación solo la partitura del proyecto.

**Qué se obtiene**　Extrae la partitura actual y conserva por separado el OSTFP original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Explicitamente diseñar un paquete a su Punto existente; mantener el paquete separadamente.

~~~typescript
projectOstfpToScore(packageView: OstfpInspection): Readonly<{ direction: "OSTFP 1.4.0 / Core 5.4.0 -> Core 5.4.0"; originalPackage: ByteSequence; output: ByteSequence; omittedMemberPaths: readonly string[]; unresolvedExternalAssetIds: readonly string[]; }>
~~~

**Llamada** `projectOstfpToScore(packageView)`

**Devuelve** `Readonly<{ direction: "OSTFP 1.4.0 / Core 5.4.0 -> Core 5.4.0"; originalPackage: ByteSequence; output: ByteSequence; omittedMemberPaths: readonly string[]; unresolvedExternalAssetIds: readonly string[]; }>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1542) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../examples/sdk/inspect_ostfp.mjs#L19)

## readLiteNoteWindow

[EN](../../../../en/sdk/reference/typescript/migrate.md#readlitenotewindow) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#readlitenotewindow) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#readlitenotewindow)

**Cuándo usarla**　Lee solo las notas melódicas que se solapan con los compases visibles de una partitura Lite.

**Qué se obtiene**　Obtén los ticks inicial y final a 960 PPQ, la altura y la velocidad MIDI si se indicó.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite)

![La nota de la melodía y el rango elegido en el score Lite.](../../../../../images/api/es/lite-note-window.svg)

Las barras indican cuándo suena cada nota. La selección cruza una barra de compás. Para cada nota que se solapa puedes leer el inicio y la duración originales.

Leer las puertas de nota completa que intersectan [startTick, endTick) en las coordenadas de la canción 960-PPQ.

~~~typescript
readLiteNoteWindow(source: Uint8Array, startTick: number, endTick: number, maxInputBytes: number, maxEvents: number): LiteWindowNote[]
~~~

**Llamada** `readLiteNoteWindow(source, startTick, endTick, maxInputBytes, maxEvents)`

**Devuelve** `LiteWindowNote[]`

[Declaración](../../../../../../sdk/typescript/src/lite-note-window.ts#L14) · [Contrato de la operación](../../API_REFERENCE.md#read-a-lite-note-window) · [Ejemplo de uso](../../../../../../examples/sdk/note-window/read.mjs#L4)

## restoreCandidateHistorySnapshot

[EN](../../../../en/sdk/reference/typescript/migrate.md#restorecandidatehistorysnapshot) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#restorecandidatehistorysnapshot) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#restorecandidatehistorysnapshot)

**Cuándo usarla**　Recupera el proyecto en un punto anterior de edición.

**Qué se obtiene**　Lee los bytes originales del ZIP del miembro de historial elegido.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Restablecer los bytes exactos de un miembro de la historia del proyecto seleccionado.

~~~typescript
restoreCandidateHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>
~~~

**Llamada** `await restoreCandidateHistorySnapshot(source, limits, historyId, historyLimits)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L393) · [Contrato de la operación](../../API_REFERENCE.md#candidate-ostfp-history-snapshot) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L15)

## restoreCandidateMigrationSource

[EN](../../../../en/sdk/reference/typescript/migrate.md#restorecandidatemigrationsource) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#restorecandidatemigrationsource) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#restorecandidatemigrationsource)

**Cuándo usarla**　Recupera el proyecto 5.4 original a partir del resultado de la migración.

**Qué se obtiene**　Extrae la fuente conservada durante la migración para restaurar el archivo original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Devolver la fuente de migración básica exacta de un paquete de candidatos.

~~~typescript
restoreCandidateMigrationSource(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**Llamada** `await restoreCandidateMigrationSource(source, limits, historyLimits)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L337) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L22)

## restoreDraftHistorySnapshot

[EN](../../../../en/sdk/reference/typescript/migrate.md#restoredrafthistorysnapshot) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#restoredrafthistorysnapshot) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#restoredrafthistorysnapshot)

**Cuándo usarla**　Recupera el proyecto en un punto anterior de edición.

**Qué se obtiene**　Lee los bytes originales del ZIP del miembro de historial elegido.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Devolver a un miembro de la historia del proyecto seleccionado sin reproducirlo o aplicarlo.

~~~typescript
restoreDraftHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>
~~~

**Llamada** `await restoreDraftHistorySnapshot(source, limits, historyId, historyLimits)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L359) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## restoreDraftMigrationSource

[EN](../../../../en/sdk/reference/typescript/migrate.md#restoredraftmigrationsource) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#restoredraftmigrationsource) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#restoredraftmigrationsource)

**Cuándo usarla**　Recupera el proyecto 5.4 original a partir del resultado de la migración.

**Qué se obtiene**　Extrae la fuente conservada durante la migración para restaurar el archivo original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Devolver la fuente de migración básica exacta, independientemente vinculada y reinspeccionada.

~~~typescript
restoreDraftMigrationSource(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**Llamada** `await restoreDraftMigrationSource(source, limits, historyLimits)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L331) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../examples/sdk/generation_from_history.mjs#L18)

## stageMusicXmlInitialTempo

[EN](../../../../en/sdk/reference/typescript/migrate.md#stagemusicxmlinitialtempo) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#stagemusicxmlinitialtempo) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#stagemusicxmlinitialtempo)

**Cuándo usarla**　Preparar un candidato Core con el tempo inicial del MusicXML revisado.

**Qué se obtiene**　Comprueba las dos entradas y devuelve un candidato y un informe según la política de omisión.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prepara el tempo inicial revisado y rechaza las omisiones por defecto.

~~~typescript
stageMusicXmlInitialTempo(xml: Uint8Array, score: Uint8Array, options: MusicXmlTempoStageOptions): Promise<MusicXmlTempoResult>
~~~

**Llamada** `await stageMusicXmlInitialTempo(xml, score, options)`

**Devuelve** `Promise<MusicXmlTempoResult>`

[Declaración](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L191) · [Contrato de la operación](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs#L86)

## stageMusicXmlOstfpRepeat

[EN](../../../../en/sdk/reference/typescript/migrate.md#stagemusicxmlostfprepeat) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#stagemusicxmlostfprepeat) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#stagemusicxmlostfprepeat)

**Cuándo usarla**　Aplicar a OSTFP una repetición de MusicXML revisada.

**Qué se obtiene**　Registrar los valores SHA-256 de las entradas aprobadas y la salida y devolver un candidato con los recursos intactos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Prepara la repetición OSTFP revisada y vuelve a vincular el Score y el documento adjunto conservando los recursos.

~~~typescript
stageMusicXmlOstfpRepeat(xml: Uint8Array, packageBytes: Uint8Array, mapping: Uint8Array, { planId, accepted, allowOmissions = false, reviewRecordings = false }: MusicXmlOstfpRepeatStageOptions): Promise<MusicXmlOstfpRepeatResult>
~~~

**Llamada** `await stageMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, accepted, allowOmissions = false, reviewRecordings = false })`

**Devuelve** `Promise<MusicXmlOstfpRepeatResult>`

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L195) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L254)

## stageMusicXmlRepeat

[EN](../../../../en/sdk/reference/typescript/migrate.md#stagemusicxmlrepeat) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#stagemusicxmlrepeat) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#stagemusicxmlrepeat)

**Cuándo usarla**　Aplicar una repetición de MusicXML revisada al orden de reproducción de Core.

**Qué se obtiene**　Comprueba las tres entradas y devuelve un candidato con el nuevo plan de repetición y los datos originales de la partitura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prepara el plan aceptado verificando las tres entradas y las posibles omisiones de formato.

~~~typescript
stageMusicXmlRepeat(xml: Uint8Array, score: Uint8Array, mapping: Uint8Array, { planId, accepted, allowOmissions = false }: MusicXmlRepeatStageOptions): Promise<MusicXmlRepeatResult>
~~~

**Llamada** `await stageMusicXmlRepeat(xml, score, mapping, { planId, accepted, allowOmissions = false })`

**Devuelve** `Promise<MusicXmlRepeatResult>`

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L186) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L39)

## validateBaselineAudioRenderProjections

[EN](../../../../en/sdk/reference/typescript/migrate.md#validatebaselineaudiorenderprojections) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#validatebaselineaudiorenderprojections) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#validatebaselineaudiorenderprojections)

**Cuándo usarla**　Reproduce y comprueba la proyección de un render a 5.4.

**Qué se obtiene**　Repite la proyección y coteja documentos y referencias de un render o del conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Audit declaró proyecciones de base Render con una reproducción del proyecto suministrado.

~~~typescript
validateBaselineAudioRenderProjections(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, options: BaselineAudioRenderReplayOptions = {}): Promise<Readonly<{ scope: "baseline-audio-render-projections"; verified: readonly Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>[]; diagnostics: readonly Readonly<...>[]; }>>
~~~

**Llamada** `await validateBaselineAudioRenderProjections(baselineSource, baselineLimits, draftSource, draftLimits, options)`

**Devuelve** `Promise<Readonly<{ scope: "baseline-audio-render-projections"; verified: readonly Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>[]; diagnostics: readonly Readonly<...>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1110) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3852)

## validateDraftAudioRenderMigrations

[EN](../../../../en/sdk/reference/typescript/migrate.md#validatedraftaudiorendermigrations) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#validatedraftaudiorendermigrations) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#validatedraftaudiorendermigrations)

**Cuándo usarla**　Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos.

**Qué se obtiene**　Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Revisión de todas las declaraciones de rendir las reclamaciones de migración con una única lectura limitada de la historia de la fuente.

~~~typescript
validateDraftAudioRenderMigrations(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-render-migrations"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAud...
~~~

**Llamada** `await validateDraftAudioRenderMigrations(source, limits, historyLimits)`

**Devuelve** `Promise<Readonly<{ scope: "draft-audio-render-migrations"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAud...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1407) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4180)

## validateDraftAudioRenderScoreEdits

[EN](../../../../en/sdk/reference/typescript/migrate.md#validatedraftaudiorenderscoreedits) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#validatedraftaudiorenderscoreedits) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#validatedraftaudiorenderscoreedits)

**Cuándo usarla**　Comprueba los registros de render reemitidos tras editar metadatos de la partitura.

**Qué se obtiene**　Verifica el vínculo con la instantánea anterior a la edición para un destino o para todo el conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Los metadatos de los resultados de la auditoría declarados proporcionan respuestas con una lectura limitada de la historia pre-editada.

~~~typescript
validateDraftAudioRenderScoreEdits(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-render-score-edits"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAu...
~~~

**Llamada** `await validateDraftAudioRenderScoreEdits(source, limits, historyLimits)`

**Devuelve** `Promise<Readonly<{ scope: "draft-audio-render-score-edits"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAu...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1412) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4165)

## verifyBaselineAudioRenderProjection

[EN](../../../../en/sdk/reference/typescript/migrate.md#verifybaselineaudiorenderprojection) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#verifybaselineaudiorenderprojection) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#verifybaselineaudiorenderprojection)

**Cuándo usarla**　Reproduce y comprueba la proyección de un render a 5.4.

**Qué se obtiene**　Repite la proyección y coteja documentos y referencias de un render o del conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verifique un Render de base seleccionado y todos los miembros reproducidos por la proyección.

~~~typescript
verifyBaselineAudioRenderProjection(baselineSource: Uint8Array, baselineLimits: OstfpLimits, renderId: string, draftSource: Uint8Array, draftLimits: OstfpLimits, options: BaselineAudioRenderReplayOptions = {}): Promise<Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>>
~~~

**Llamada** `await verifyBaselineAudioRenderProjection(baselineSource, baselineLimits, renderId, draftSource, draftLimits, options)`

**Devuelve** `Promise<Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1100) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1116)

## verifyBaselinePreparedSessionProjection

[EN](../../../../en/sdk/reference/typescript/migrate.md#verifybaselinepreparedsessionprojection) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#verifybaselinepreparedsessionprojection) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#verifybaselinepreparedsessionprojection)

**Cuándo usarla**　Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4.

**Qué se obtiene**　Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Reproducir una sesión preparada de base utilizando un roster participante suministrado independientemente.

~~~typescript
verifyBaselinePreparedSessionProjection(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, preparedSession: BaselinePreparedSessionProjection, options: Pick<DraftOstfpBaselineProjectionOptions, "maxArchivedEvidenceBytes"> = {}): Promise<Readonly<{ baselineIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; sessionIdentity: Readonly<ArtifactIdentity>; sourceSessionIdentity: Readonly<...>; scoreIdentity: Readonly<...>; anchor: Readonly<...>; }>>
~~~

**Llamada** `await verifyBaselinePreparedSessionProjection(baselineSource, baselineLimits, draftSource, draftLimits, preparedSession, options)`

**Devuelve** `Promise<Readonly<{ baselineIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; sessionIdentity: Readonly<ArtifactIdentity>; sourceSessionIdentity: Readonly<...>; scoreIdentity: Readonly<...>; anchor: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1176) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4141)

## verifyCandidateAudioRenderMigration

[EN](../../../../en/sdk/reference/typescript/migrate.md#verifycandidateaudiorendermigration) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#verifycandidateaudiorendermigration) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#verifycandidateaudiorendermigration)

**Cuándo usarla**　Verifica la procedencia de un render migrado a un formato candidato.

**Qué se obtiene**　Repite la migración desde los materiales históricos del borrador y compara el ZIP de destino byte a byte.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verificar los bajos ZIP exactos del candidato al reproducir un proyecto de archivo seleccionado de la migración de Render.

~~~typescript
verifyCandidateAudioRenderMigration(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ sourceHistoryId: string; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**Llamada** `await verifyCandidateAudioRenderMigration(source, limits, historyId, historyLimits)`

**Devuelve** `Promise<Readonly<{ sourceHistoryId: string; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L745) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3810)

## verifyDraftAudioRenderMigration

[EN](../../../../en/sdk/reference/typescript/migrate.md#verifydraftaudiorendermigration) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#verifydraftaudiorendermigration) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#verifydraftaudiorendermigration)

**Cuándo usarla**　Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos.

**Qué se obtiene**　Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verificar un reissue utilizando los enlaces verificados de ambos archivos y la transformación de migración exacta.

~~~typescript
verifyDraftAudioRenderMigration(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, historyLimits: OstfpLimits): Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>
~~~

**Llamada** `await verifyDraftAudioRenderMigration(draft, renderId, historyLimits)`

**Devuelve** `Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1375) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3893)

## verifyDraftAudioRenderScoreEdit

[EN](../../../../en/sdk/reference/typescript/migrate.md#verifydraftaudiorenderscoreedit) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#verifydraftaudiorenderscoreedit) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#verifydraftaudiorenderscoreedit)

**Cuándo usarla**　Comprueba los registros de render reemitidos tras editar metadatos de la partitura.

**Qué se obtiene**　Verifica el vínculo con la instantánea anterior a la edición para un destino o para todo el conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verifique un metadatos de puntuación que renden respuestas contra su snapshot limitado pre-edit.

~~~typescript
verifyDraftAudioRenderScoreEdit(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, historyLimits: OstfpLimits): Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>
~~~

**Llamada** `await verifyDraftAudioRenderScoreEdit(draft, renderId, historyLimits)`

**Devuelve** `Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1380) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4063)
