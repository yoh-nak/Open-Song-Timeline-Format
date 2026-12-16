<a id="javascript--read-lite-and-convert-formats"></a>
# JavaScript · Leer Lite y convertir formatos

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/migrate.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/migrate.md) [![Español](../../../../../images/nav/lang-es.svg)](migrate.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/migrate.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/javascript/migrate.md)



Leer Lite y convertir formatos

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [appendCandidateHistorySnapshot](#appendcandidatehistorysnapshot) | Guarda un punto de control para recuperar el proyecto actual. | Guarda el ZIP de entrada como historial con nombre. Las operaciones que reemiten pruebas actualizan también los materiales correspondientes. |
| [authorBaselineProjectionProvenance](#authorbaselineprojectionprovenance) | Muestra a terceros la procedencia de una proyección a 5.4. | Reproduce la proyección y crea un informe externo que la vincule con los bytes originales. |
| [authorMigratedGenerationContext](#authormigratedgenerationcontext) | Usa una canción migrada como entrada de una nueva solicitud de generación. | Crea un nuevo Context cotejado con la instantánea anterior. |
| [authorMigratedGenerationRequest](#authormigratedgenerationrequest) | Emite una solicitud de generación para el Context migrado. | Conserva por separado la nueva Request y su relación con la solicitud anterior. |
| [authorMigratedReproducibilitySubject](#authormigratedreproducibilitysubject) | Conserva el historial de reproducibilidad al cambiar la versión de un archivo. | Conserva la observación previa en el historial y emite para el nuevo destino una declaración pendiente de verificación. |
| [collapseToLite](#collapsetolite) | Comparte una partitura normal como archivo Lite más pequeño. | Obtén Lite cuando la expansión pueda recuperar el contenido lógico original. Elige la entrada para un valor Core o para los bytes del archivo. |
| [convertCoreToLite](#convertcoretolite) | Comparte una partitura normal como archivo Lite más pequeño. | Obtén Lite cuando la expansión pueda recuperar el contenido lógico original. Elige la entrada para un valor Core o para los bytes del archivo. |
| [convertCoreToLiteResult](#convertcoretoliteresult) | Mostrar un resultado de Core a Lite en la aplicación | Distinga conversión completa, parcial con omisiones autorizadas y rechazo. Use el informe existente para localizar pérdidas y rechazos. |
| [convertLiteToCore](#convertlitetocore) | Envía una canción Lite a otro DAW como archivo Core. | Identifica el origen y el resultado y guarda los bytes de Core. |
| [convertOstfpToLite](#convertostfptolite) | Comprueba si una partitura empaquetada se puede intercambiar como Lite. | Prueba la conversión indicando cómo tratar la envoltura y conserva la identidad del proyecto original. |
| [convertOstfpToLiteResult](#convertostfptoliteresult) | Consultar qué elementos de OSTFP no pueden conservarse en Lite | Obtenga el resultado y la identidad del archivo original. En caso de rechazo, distinga los hallazgos del Manifest y del Score. |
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
| [matchesMigrationHistoryMember](#matchesmigrationhistorymember) | Verifica que un archivo del historial sea el original registrado. | Compara la identidad declarada con los bytes reales. |
| [migrateCoreToNativeDraft](#migratecoretonativedraft) | Migra una partitura 5.4 suelta a un formato de borrador 6.0 compatible. | Identifica y conserva tanto el Core migrado como el material 5.4 original. |
| [migrateCoreWithSuppliedResources](#migratecorewithsuppliedresources) | Migrar un archivo antiguo con las grabaciones disponibles | Comprueba cada recurso por ID y recupera el archivo convertido con sus URI relativas y los archivos comprobados. |
| [migrateDraftCoreToCandidate](#migratedraftcoretocandidate) | Migra una partitura o paquete de borrador al formato candidato posterior. | Obtén la salida candidata para el subconjunto compatible. Los miembros del paquete ajenos al cambio conservan sus bytes originales. |
| [migrateDraftOstfpToCandidate](#migratedraftostfptocandidate) | Migra una partitura o paquete de borrador al formato candidato posterior. | Obtén la salida candidata para el subconjunto compatible. Los miembros del paquete ajenos al cambio conservan sus bytes originales. |
| [migrateOstfpToNativeDraft](#migrateostfptonativedraft) | Crea un paquete de borrador a partir de un proyecto 5.4. | Obtén el ZIP migrado para una versión compatible y rastrea su origen. |
| [MusicXmlTempoError](#musicxmltempoerror) | Identificar por qué falló la importación del tempo MusicXML | Usa el código para distinguir entradas no válidas, cambios tras la vista previa y conflictos de tempo. |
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

[EN](../../../../en/sdk/reference/javascript/migrate.md#appendcandidatehistorysnapshot) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#appendcandidatehistorysnapshot) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#appendcandidatehistorysnapshot)

**Cuándo usarla**　Guarda un punto de control para recuperar el proyecto actual.

**Qué se obtiene**　Guarda el ZIP de entrada como historial con nombre. Las operaciones que reemiten pruebas actualizan también los materiales correspondientes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Añadir el candidato de entrada ZIP como un punto de verificación nombrado.

~~~js
await appendCandidateHistorySnapshot(source, limits, historyId, path)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; historyId: string; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L369) · [Contrato de la operación](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## authorBaselineProjectionProvenance

[EN](../../../../en/sdk/reference/javascript/migrate.md#authorbaselineprojectionprovenance) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#authorbaselineprojectionprovenance) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#authorbaselineprojectionprovenance)

**Cuándo usarla**　Muestra a terceros la procedencia de una proyección a 5.4.

**Qué se obtiene**　Reproduce la proyección y crea un informe externo que la vincule con los bytes originales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Escribe un informe de origen exacto de 5.4 bits externo después de reproducir la proyección.

~~~js
await authorBaselineProjectionProvenance(baselineSource, baselineLimits, draftSource, draftLimits, input)
~~~

**Devuelve** `Promise<Readonly<{ report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<...>; scoreIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1191) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4573)

## authorMigratedGenerationContext

[EN](../../../../en/sdk/reference/javascript/migrate.md#authormigratedgenerationcontext) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#authormigratedgenerationcontext) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#authormigratedgenerationcontext)

**Cuándo usarla**　Usa una canción migrada como entrada de una nueva solicitud de generación.

**Qué se obtiene**　Crea un nuevo Context cotejado con la instantánea anterior.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

Migra una snapshot musical histórica verificada y escribe un nuevo proyecto externo Contexto.

~~~js
await authorMigratedGenerationContext(source, limits, snapshotLimits, input)
~~~

**Devuelve** `Promise<Readonly<{ historical: HistoricalGenerationContext; migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { ...; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: ByteSequence;...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L151) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../examples/sdk/generation_from_history.mjs#L26)

## authorMigratedGenerationRequest

[EN](../../../../en/sdk/reference/javascript/migrate.md#authormigratedgenerationrequest) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#authormigratedgenerationrequest) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#authormigratedgenerationrequest)

**Cuándo usarla**　Emite una solicitud de generación para el Context migrado.

**Qué se obtiene**　Conserva por separado la nueva Request y su relación con la solicitud anterior.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

Escribe una nueva solicitud del Contexto migrado verificado y devuelve la línea separadamente.

~~~js
await authorMigratedGenerationRequest(source, limits, draft, draftLimits, context, maxDocumentBytes, selection, input)
~~~

**Devuelve** `Promise<Readonly<{ lineage: Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>; binding: Readonly<...>; request: ByteSequence; requestIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L236) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../examples/sdk/generation_from_history.mjs#L34)

## authorMigratedReproducibilitySubject

[EN](../../../../en/sdk/reference/javascript/migrate.md#authormigratedreproducibilitysubject) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#authormigratedreproducibilitysubject) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#authormigratedreproducibilitysubject)

**Cuándo usarla**　Conserva el historial de reproducibilidad al cambiar la versión de un archivo.

**Qué se obtiene**　Conserva la observación previa en el historial y emite para el nuevo destino una declaración pendiente de verificación.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Conserva las observaciones básicas en la historia y autor una afirmación desconocida para el sujeto migrado.

~~~js
await authorMigratedReproducibilitySubject(source, limits, input)
~~~

**Devuelve** `Promise<Readonly<{ migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: ...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L767) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L919)

## collapseToLite

[EN](../../../../en/sdk/reference/javascript/migrate.md#collapsetolite) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#collapsetolite) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#collapsetolite)

**Cuándo usarla**　Comparte una partitura normal como archivo Lite más pequeño.

**Qué se obtiene**　Obtén Lite cuando la expansión pueda recuperar el contenido lógico original. Elige la entrada para un valor Core o para los bytes del archivo.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Colapsar un valor JSON de base solo si la reexpansión lo reproduce completamente.

~~~js
collapseToLite(value, maxEvents)
~~~

**Devuelve** `Record<string, unknown>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L548) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage)

## convertCoreToLite

[EN](../../../../en/sdk/reference/javascript/migrate.md#convertcoretolite) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#convertcoretolite) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#convertcoretolite)

**Cuándo usarla**　Comparte una partitura normal como archivo Lite más pequeño.

**Qué se obtiene**　Obtén Lite cuando la expansión pueda recuperar el contenido lógico original. Elige la entrada para un valor Core o para los bytes del archivo.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Convertir los bytes de núcleo independientes en Lite sólo después de la validación lógica de la ruta redonda exacta.

~~~js
await convertCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, locations)
~~~

**Devuelve** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L38) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5554)

## convertCoreToLiteResult

[EN](../../../../en/sdk/reference/javascript/migrate.md#convertcoretoliteresult) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#convertcoretoliteresult) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#convertcoretoliteresult)

**Cuándo usarla**　Muestra un resultado de Core a Lite en la aplicación.

**Qué se obtiene**　Distinga conversión completa, parcial con omisiones autorizadas y rechazo. Use el informe existente para localizar pérdidas y rechazos.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Devuelve el candidato Lite o el informe de rechazo estructural de una partitura Core.

~~~js
await convertCoreToLiteResult(source, maxInputBytes, maxOutputBytes, maxEvents, locations, omitSongFields)
~~~

**Devuelve** `Promise<ConversionResult>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L732) · [Contrato de la operación](../../API_REFERENCE.md#handle-a-core-to-lite-result) · [Ejemplo de uso](../../../../../../examples/sdk/lite-projection/result.mjs#L26)

## convertLiteToCore

[EN](../../../../en/sdk/reference/javascript/migrate.md#convertlitetocore) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#convertlitetocore) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#convertlitetocore)

**Cuándo usarla**　Envía una canción Lite a otro DAW como archivo Core.

**Qué se obtiene**　Identifica el origen y el resultado y guarda los bytes de Core.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Serializar una expansión Lite y identificar ambos artefactos exactos.

~~~js
await convertLiteToCore(source, maxInputBytes, maxOutputBytes, maxEvents, locations)
~~~

**Devuelve** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L27) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5520)

## convertOstfpToLite

[EN](../../../../en/sdk/reference/javascript/migrate.md#convertostfptolite) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#convertostfptolite) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#convertostfptolite)

**Cuándo usarla**　Comprueba si una partitura empaquetada se puede intercambiar como Lite.

**Qué se obtiene**　Prueba la conversión indicando cómo tratar la envoltura y conserva la identidad del proyecto original.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Pasar nulo para mantener la identidad del proyecto, o identificar explícitamente un rasgador dispensable.

~~~js
await convertOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, locations)
~~~

**Devuelve** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L125) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5655)

## convertOstfpToLiteResult

[EN](../../../../en/sdk/reference/javascript/migrate.md#convertostfptoliteresult) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#convertostfptoliteresult) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#convertostfptoliteresult)

**Cuándo usarla**　Consulta qué elementos de OSTFP no pueden conservarse en Lite.

**Qué se obtiene**　Obtenga el resultado y la identidad del archivo original. En caso de rechazo, distinga los hallazgos del Manifest y del Score.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Devuelve un candidato Lite o el informe de rechazo estructural del archivo de proyecto.

~~~js
await convertOstfpToLiteResult(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, locations, omitSongFields)
~~~

**Devuelve** `Promise<ConversionResult>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L742) · [Contrato de la operación](../../API_REFERENCE.md#handle-an-ostfp-to-lite-result) · [Ejemplo de uso](../../../../../../examples/sdk/lite-projection/result.mjs#L40)

## expandLite

[EN](../../../../en/sdk/reference/javascript/migrate.md#expandlite) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#expandlite) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#expandlite)

**Cuándo usarla**　Usa como partitura una canción Lite escrita con compases y acordes.

**Qué se obtiene**　Obtén una partitura Core con compases y acordes en intervalos de ticks. La operación sobre bytes conserva el archivo Lite original.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

![4 bar de progresión de chord en el marcador de la puntuación](../../../../../images/api/es/chord-chart.svg)

Al expandir cuatro compases Lite a Core, Am, F, C y G ocupan un compás de 3840 ticks cada uno. Usa el inicio y la duración para colocar cada nombre sobre la partitura.

Expandir un valor lógico JSON a Core 5.4.0 bajo un límite de evento de salida seleccionado por el llamador.

~~~js
expandLite(value, maxEvents)
~~~

**Devuelve** `{ format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { at: number; bpm: number; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources: never[]; }`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L415) · [Contrato de la operación](../../API_REFERENCE.md#sdk-contract-coverage)

## expandLiteBytes

[EN](../../../../en/sdk/reference/javascript/migrate.md#expandlitebytes) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#expandlitebytes) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#expandlitebytes)

**Cuándo usarla**　Usa como partitura una canción Lite escrita con compases y acordes.

**Qué se obtiene**　Obtén una partitura Core con compases y acordes en intervalos de ticks. La operación sobre bytes conserva el archivo Lite original.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Expandir los bajos limitados Lite UTF-8 mientras se mantiene el artefato original exacto.

~~~js
expandLiteBytes(source, maxByteLength, maxEvents)
~~~

**Devuelve** `{ original: ByteSequence; core: { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { ...; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources:...`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L8) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../examples/sdk/first-chart/chart.mjs#L7)

## extractDraftOstfpBaselineBlockedCompanions

[EN](../../../../en/sdk/reference/javascript/migrate.md#extractdraftostfpbaselineblockedcompanions) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#extractdraftostfpbaselineblockedcompanions) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#extractdraftostfpbaselineblockedcompanions)

**Cuándo usarla**　Conserva los documentos auxiliares que no admite la proyección a 5.4.

**Qué se obtiene**　Extrae esos miembros junto con la identidad del ZIP original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Conserva los bytes de compañeros bloqueados junto con su identidad ZIP exacta.

~~~js
await extractDraftOstfpBaselineBlockedCompanions(source, limits, maxExtractedBytes)
~~~

**Devuelve** `Promise<Readonly<{ scope: "draft-ostfp-baseline-blocked-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L820) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4631)

## extractOstfpMigrationEvidence

[EN](../../../../en/sdk/reference/javascript/migrate.md#extractostfpmigrationevidence) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#extractostfpmigrationevidence) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#extractostfpmigrationevidence)

**Cuándo usarla**　Identifica qué pruebas hay que reemitir después de migrar.

**Qué se obtiene**　Coteja los materiales de origen, las referencias y los recursos para extraer las pruebas registradas en 5.4.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Lea los miembros de la base de evidencia exactas que requieren una revisión explícita para el proyecto de migración.

~~~js
await extractOstfpMigrationEvidence(source, limits)
~~~

**Devuelve** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; evidence:...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L47) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L900)

## extractOstfpMigrationReviewCompanions

[EN](../../../../en/sdk/reference/javascript/migrate.md#extractostfpmigrationreviewcompanions) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#extractostfpmigrationreviewcompanions) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#extractostfpmigrationreviewcompanions)

**Cuándo usarla**　Conserva los documentos auxiliares que requieren revisión humana tras la migración.

**Qué se obtiene**　Extrae los bytes originales de los miembros 5.4 correspondientes antes de volver a vincular las referencias.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Extraer los miembros de la línea de base exacta que necesitan revisar antes de diseñar un rebinding.

~~~js
await extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)
~~~

**Devuelve** `Promise<Readonly<{ scope: "ostfp-migration-review-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L833) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2576)

## inspectDraftAudioRenderProvenance

[EN](../../../../en/sdk/reference/javascript/migrate.md#inspectdraftaudiorenderprovenance) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#inspectdraftaudiorenderprovenance) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#inspectdraftaudiorenderprovenance)

**Cuándo usarla**　Rastrea el origen de un render de audio a través de varias migraciones.

**Qué se obtiene**　Sigue la procedencia hasta el límite indicado y consulta las etapas verificadas y sus diagnósticos.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Siga la cadena declarada de uno render bajo los límites de la historia independiente y cumulativa.

~~~js
await inspectDraftAudioRenderProvenance(draft, renderId, limits)
~~~

**Devuelve** `Promise<Readonly<{ status: "baseline" | "unlinked" | "incomplete"; hops: readonly DraftAudioRenderProvenanceHop[]; renderId: string; historyArchiveBytes: number; historyExpandedBytes: number; diagnostic: DraftAudioRenderProvenanceDiagnostic | null; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1473) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4233)

## inspectDraftHistoryProject

[EN](../../../../en/sdk/reference/javascript/migrate.md#inspectdrafthistoryproject) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#inspectdrafthistoryproject) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#inspectdrafthistoryproject)

**Cuándo usarla**　Examina un paquete 5.4 guardado en el historial del proyecto.

**Qué se obtiene**　Lee el ZIP histórico con un límite de tamaño independiente.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Explicitamente se abre un proyecto de base histórico bajo los límites independientes de ZIP.

~~~js
await inspectDraftHistoryProject(draft, historyId, limits)
~~~

**Devuelve** `Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: Readonly<{ original: ByteSequence; archiveIdentity: Readonly<...>; ... 9 more ...; blockers: readonly Readonly<...>[]; }>; evidenceProfiles: readonly Readonly<...>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L316) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3881)

## inspectDraftHistorySnapshot

[EN](../../../../en/sdk/reference/javascript/migrate.md#inspectdrafthistorysnapshot) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#inspectdrafthistorysnapshot) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#inspectdrafthistorysnapshot)

**Cuándo usarla**　Abre desde el historial un proyecto de borrador justo antes de una edición.

**Qué se obtiene**　Selecciona y examina la instantánea deseada.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Explicitamente abrir un proyecto de proyecto registrado pre-edit bajo los límites independientes de ZIP.

~~~js
await inspectDraftHistorySnapshot(draft, historyId, limits)
~~~

**Devuelve** `Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: OstfpWithExternalAssets<"6.0.0-draft.1">; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L353) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4048)

## inspectDraftOstfpBaselineCompanions

[EN](../../../../en/sdk/reference/javascript/migrate.md#inspectdraftostfpbaselinecompanions) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#inspectdraftostfpbaselinecompanions) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#inspectdraftostfpbaselinecompanions)

**Cuándo usarla**　Comprueba qué documentos auxiliares se pueden proyectar a 5.4.

**Qué se obtiene**　Identifica los documentos que impiden la proyección y sus motivos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Inspecciona la compatibilidad del compañero sin construir un paquete de base.

~~~js
await inspectDraftOstfpBaselineCompanions(source, limits)
~~~

**Devuelve** ``Promise<Readonly<{ scope: "draft-ostfp-baseline-companions"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; blockers: readonly Readonly<{ code: "generation-subject-reissue-required" | ... 2 more ... | "unsupported-companion"; ... 4 more ...; pointer: `Documentación /$`; }>[]; }>>``

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L815) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4595)

## inspectMigratedGenerationLineage

[EN](../../../../en/sdk/reference/javascript/migrate.md#inspectmigratedgenerationlineage) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#inspectmigratedgenerationlineage) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#inspectmigratedgenerationlineage)

**Cuándo usarla**　Rastrea la solicitud y el candidato que dieron origen al Context de generación.

**Qué se obtiene**　Relaciona el candidato anterior elegido con las pruebas del nuevo Context.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

Asociar un nuevo proyecto de evidencia de contexto con un candidato histórico explicitamente seleccionado.

~~~js
await inspectMigratedGenerationLineage(source, limits, draft, draftLimits, context, maxContextBytes, selection)
~~~

**Devuelve** `Promise<Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; documentPath: string; ... 4 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L174) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L992)

## LiteCollapseError

[EN](../../../../en/sdk/reference/javascript/migrate.md#litecollapseerror) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#litecollapseerror) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#litecollapseerror)

**Cuándo usarla**　Explica qué partes de una partitura no se pueden enviar como Lite.

**Qué se obtiene**　Consulta los elementos no representables y los motivos para decidir si conviene enviar la partitura Core.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite)

~~~js
LiteCollapseError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `instance.issues` | — |
| `instance.report` | — |
| `new LiteCollapseError(pointer, reason, documentPath, issues, truncated)` | — |

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L522) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion)

## matchesMigrationHistoryMember

[EN](../../../../en/sdk/reference/javascript/migrate.md#matchesmigrationhistorymember) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#matchesmigrationhistorymember) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#matchesmigrationhistorymember)

**Cuándo usarla**　Verifica que un archivo del historial sea el original registrado.

**Qué se obtiene**　Compara la identidad declarada con los bytes reales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Compare a un miembro de la historia ya vinculado con su declaración exacta de identidad.

~~~js
await matchesMigrationHistoryMember(member, expected)
~~~

**Devuelve** `Promise<boolean>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L417) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5189)

## migrateCoreToNativeDraft

[EN](../../../../en/sdk/reference/javascript/migrate.md#migratecoretonativedraft) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#migratecoretonativedraft) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#migratecoretonativedraft)

**Cuándo usarla**　Migra una partitura 5.4 suelta a un formato de borrador 6.0 compatible.

**Qué se obtiene**　Identifica y conserva tanto el Core migrado como el material 5.4 original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Migra un 5.4 Cuerpo y devolver ambos artefactos exactos.

~~~js
await migrateCoreToNativeDraft(source, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L478) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L822)

## migrateCoreWithSuppliedResources

[EN](../../../../en/sdk/reference/javascript/migrate.md#migratecorewithsuppliedresources) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#migratecorewithsuppliedresources) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#migratecorewithsuppliedresources)

**Cuándo usarla**　Migrar un archivo antiguo con las grabaciones disponibles

**Qué se obtiene**　Comprueba cada recurso por ID y recupera el archivo convertido con sus URI relativas y los archivos comprobados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Comprobar dos WAV de la misma duración](../../../../../images/workshop/es/recording-identity.svg)

Las dos tomas de Daybreak duran 15 segundos. Difieren en el cuarto compás y solo la original coincide con el hash guardado.

Migra un archivo Core 5.4 independiente a 6.0 con los bytes elegidos por el anfitrión para cada recurso.

~~~js
await migrateCoreWithSuppliedResources(source, suppliedResources, maxScoreBytes, maxResourceBytes, maxTotalResourceBytes)
~~~

**Devuelve** `Promise<Readonly<{ migration: Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<...>; inspection: CoreInspection<...>; }>; resources: readonly Readonly<...>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L423) · [Contrato de la operación](../../API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/upgrade-with-media.mjs#L7)

## migrateDraftCoreToCandidate

[EN](../../../../en/sdk/reference/javascript/migrate.md#migratedraftcoretocandidate) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#migratedraftcoretocandidate) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#migratedraftcoretocandidate)

**Cuándo usarla**　Migra una partitura o paquete de borrador al formato candidato posterior.

**Qué se obtiene**　Obtén la salida candidata para el subconjunto compatible. Los miembros del paquete ajenos al cambio conservan sus bytes originales.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Convertir un diseño único de Cuerpo en el subset verificado compatible con la base.

~~~js
await migrateDraftCoreToCandidate(source, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L508) · [Contrato de la operación](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L823)

## migrateDraftOstfpToCandidate

[EN](../../../../en/sdk/reference/javascript/migrate.md#migratedraftostfptocandidate) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#migratedraftostfptocandidate) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#migratedraftostfptocandidate)

**Cuándo usarla**　Migra una partitura o paquete de borrador al formato candidato posterior.

**Qué se obtiene**　Obtén la salida candidata para el subconjunto compatible. Los miembros del paquete ajenos al cambio conservan sus bytes originales.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Convertir un proyecto de OSTFP, manteniendo su ZIP original y los bytes de miembro inalterados.

~~~js
await migrateDraftOstfpToCandidate(source, limits, options)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: OstfpWithExternalAssets<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L636) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L18)

## migrateOstfpToNativeDraft

[EN](../../../../en/sdk/reference/javascript/migrate.md#migrateostfptonativedraft) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#migrateostfptonativedraft) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#migrateostfptonativedraft)

**Cuándo usarla**　Crea un paquete de borrador a partir de un proyecto 5.4.

**Qué se obtiene**　Obtén el ZIP migrado para una versión compatible y rastrea su origen.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Escriba y reabre el proyecto de migración 1 de un paquete de base elegible.

~~~js
await migrateOstfpToNativeDraft(source, limits, options)
~~~

**Devuelve** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: B...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L559) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L17)

## MusicXmlTempoError

[EN](../../../../en/sdk/reference/javascript/migrate.md#musicxmltempoerror) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#musicxmltempoerror) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#musicxmltempoerror)

**Cuándo usarla**　Identificar por qué falló la importación del tempo MusicXML.

**Qué se obtiene**　Usa el código para distinguir entradas no válidas, cambios tras la vista previa y conflictos de tempo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Diagnóstico de la operación de tempo inicial de MusicXML.

~~~js
MusicXmlTempoError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `new MusicXmlTempoError(code, message)` | — |

[Declaración](../../../../../../sdk/typescript/src/musicxml-tempo.ts#L13) · [Contrato de la operación](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## planNativeOstfpMigration

[EN](../../../../en/sdk/reference/javascript/migrate.md#plannativeostfpmigration) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#plannativeostfpmigration) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#plannativeostfpmigration)

**Cuándo usarla**　Comprueba si un proyecto 5.4 cumple las condiciones de migración.

**Qué se obtiene**　Evalúa la aptitud y el alcance conservando el ZIP original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Determina la elegibilidad del prototipo de paquete sin escribirlo o reincorporarlo.

~~~js
planNativeOstfpMigration(source, options)
~~~

**Devuelve** `Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L28) · [Contrato de la operación](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L840)

## planOstfpGenerationReissue

[EN](../../../../en/sdk/reference/javascript/migrate.md#planostfpgenerationreissue) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#planostfpgenerationreissue) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#planostfpgenerationreissue)

**Cuándo usarla**　Prepara la revinculación de solicitudes o documentos Context anteriores tras la migración.

**Qué se obtiene**　Consulta el historial de solicitudes y sus materiales para elegir qué reemitir.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project) · [Generación](../../../../../OVERVIEW.es.md#generation)

Inspectar los contextos históricos de la generación antes de que cualquier proyecto de evidencia sea reeditado.

~~~js
await planOstfpGenerationReissue(source, limits, snapshotLimits)
~~~

**Devuelve** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; contexts:...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L86) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../examples/sdk/generation_from_history.mjs#L22)

## previewMusicXmlInitialTempo

[EN](../../../../en/sdk/reference/javascript/migrate.md#previewmusicxmlinitialtempo) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#previewmusicxmlinitialtempo) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#previewmusicxmlinitialtempo)

**Cuándo usarla**　Revisar el tempo inicial de MusicXML antes de importarlo en Core.

**Qué se obtiene**　Revisa el tempo de reproducción e impreso, ambas identidades y las ubicaciones de los elementos omitidos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Previsualiza el tempo inicial de MusicXML 4.0 en OSTF Core 6.0.0.

~~~js
await previewMusicXmlInitialTempo(xml, score, options)
~~~

**Devuelve** `Promise<MusicXmlInitialTempoPreview>`

[Declaración](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L181) · [Contrato de la operación](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs#L83)

## previewMusicXmlOstfpRepeat

[EN](../../../../en/sdk/reference/javascript/migrate.md#previewmusicxmlostfprepeat) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#previewmusicxmlostfprepeat) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#previewmusicxmlostfprepeat)

**Cuándo usarla**　Revisar una repetición de MusicXML antes de importarla en OSTFP.

**Qué se obtiene**　Revisa el mapa de compases, el orden de visitas y los miembros modificados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Previsualiza una repetición finita de MusicXML en OSTFP 2.0 y revisa opcionalmente las ventanas de grabación nativa.

~~~js
await previewMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, reviewRecordings = false })
~~~

**Devuelve** `Promise<MusicXmlOstfpRepeatPreview>`

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L186) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L252)

## previewMusicXmlRepeat

[EN](../../../../en/sdk/reference/javascript/migrate.md#previewmusicxmlrepeat) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#previewmusicxmlrepeat) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#previewmusicxmlrepeat)

**Cuándo usarla**　Revisar una repetición de MusicXML antes de importarla a un Core existente.

**Qué se obtiene**　Consulte el mapa de compases, el orden de los Visit y los SHA-256 de las tres entradas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Previsualiza una repetición finita de MusicXML sobre los compases mapeados de un Score Core 6.0.0.

~~~js
await previewMusicXmlRepeat(xml, score, mapping, { planId })
~~~

**Devuelve** `Promise<MusicXmlRepeatPreview>`

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L161) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L35)

## projectCandidateCoreToBaseline

[EN](../../../../en/sdk/reference/javascript/migrate.md#projectcandidatecoretobaseline) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#projectcandidatecoretobaseline) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#projectcandidatecoretobaseline)

**Cuándo usarla**　Envía una partitura 6.0 compatible a un DAW que lee 5.4.

**Qué se obtiene**　Obtén la proyección a Core 5.4 para los casos que permiten recuperar la partitura original al migrarla de nuevo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Proyecto de un candidato Core a 5.4 cuando la versión-sólo reproducir reproduce los bytes exactos del candidato.

~~~js
await projectCandidateCoreToBaseline(source, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L541) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L821)

## projectCandidateOstfpToBaseline

[EN](../../../../en/sdk/reference/javascript/migrate.md#projectcandidateostfptobaseline) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#projectcandidateostfptobaseline) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#projectcandidateostfptobaseline)

**Cuándo usarla**　Abre un proyecto de producción compatible en una aplicación 5.4.

**Qué se obtiene**　Crea un paquete 5.4 con las referencias activas vinculadas de nuevo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Proyecto de un paquete de candidatos con compañeros activos apoyados en fijo 5.4.

~~~js
await projectCandidateOstfpToBaseline(source, limits, options)
~~~

**Devuelve** `Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L890) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L21)

## projectCoreToLite

[EN](../../../../en/sdk/reference/javascript/migrate.md#projectcoretolite) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#projectcoretolite) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#projectcoretolite)

**Cuándo usarla**　Permite omitir ciertos datos de la canción al intercambiarla en Lite.

**Qué se obtiene**　Proyecta con las omisiones de Song permitidas expresamente. Usa la conversión estricta si el viaje de ida y vuelta debe conservar todo.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core)

Proyecto independiente Core to Lite con omisiones de metadatos de canciones expresamente autorizadas.

~~~js
await projectCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, omitSongFields, locations)
~~~

**Devuelve** `Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L60) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../examples/sdk/lite-projection/inspect.mjs#L6)

## projectDraftCoreToBaseline

[EN](../../../../en/sdk/reference/javascript/migrate.md#projectdraftcoretobaseline) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#projectdraftcoretobaseline) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#projectdraftcoretobaseline)

**Cuándo usarla**　Envía una partitura 6.0 compatible a un DAW que lee 5.4.

**Qué se obtiene**　Obtén la proyección a Core 5.4 para los casos que permiten recuperar la partitura original al migrarla de nuevo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Proyecto de diseño independiente Core cuando la migración de base reproduce la entrada exacta.

~~~js
await projectDraftCoreToBaseline(source, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L522) · [Contrato de la operación](../../API_REFERENCE.md#standalone-draft-core-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L896)

## projectDraftOstfpToBaseline

[EN](../../../../en/sdk/reference/javascript/migrate.md#projectdraftostfptobaseline) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#projectdraftostfptobaseline) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#projectdraftostfptobaseline)

**Cuándo usarla**　Abre un proyecto de producción compatible en una aplicación 5.4.

**Qué se obtiene**　Crea un paquete 5.4 con las referencias activas vinculadas de nuevo.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Proyecto de los miembros del proyecto activos actuales en un paquete de 5.4 con compañeros recién vinculados.

~~~js
await projectDraftOstfpToBaseline(source, limits, options)
~~~

**Devuelve** `Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L884) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1101)

## projectOstfpToLite

[EN](../../../../en/sdk/reference/javascript/migrate.md#projectostfptolite) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#projectostfptolite) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#projectostfptolite)

**Cuándo usarla**　Exportar un proyecto con solo el score a Lite para el grupo.

**Qué se obtiene**　Omite solo el subtítulo, la descripción o la lista de idiomas autorizados y registra su ubicación y proyecto de origen. Los recursos o documentos de producción impiden la conversión.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite) · [Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Exporta a Lite un proyecto que solo envuelve el score e identifica los campos omitidos dentro de su miembro en el archivo.

~~~js
await projectOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, omitSongFields, locations)
~~~

**Devuelve** `Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>`

[Declaración](../../../../../../sdk/typescript/src/lite.ts#L135) · [Contrato de la operación](../../API_REFERENCE.md#lite-expansion) · [Ejemplo de uso](../../../../../../examples/sdk/lite-projection/project.mjs#L6)

## projectOstfpToScore

[EN](../../../../en/sdk/reference/javascript/migrate.md#projectostfptoscore) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#projectostfptoscore) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#projectostfptoscore)

**Cuándo usarla**　Envía a otra aplicación solo la partitura del proyecto.

**Qué se obtiene**　Extrae la partitura actual y conserva por separado el OSTFP original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Explicitamente diseñar un paquete a su Punto existente; mantener el paquete separadamente.

~~~js
projectOstfpToScore(packageView)
~~~

**Devuelve** `Readonly<{ direction: "OSTFP 1.4.0 / Core 5.4.0 -> Core 5.4.0"; originalPackage: ByteSequence; output: ByteSequence; omittedMemberPaths: readonly string[]; unresolvedExternalAssetIds: readonly string[]; }>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1542) · [Contrato de la operación](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo de uso](../../../../../../examples/sdk/inspect_ostfp.mjs#L19)

## readLiteNoteWindow

[EN](../../../../en/sdk/reference/javascript/migrate.md#readlitenotewindow) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#readlitenotewindow) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#readlitenotewindow)

**Cuándo usarla**　Lee solo las notas melódicas que se solapan con los compases visibles de una partitura Lite.

**Qué se obtiene**　Obtén los ticks inicial y final a 960 PPQ, la altura y la velocidad MIDI si se indicó.

**Área de OSTF**　[Lite](../../../../../OVERVIEW.es.md#lite)

![La nota de la melodía y el rango elegido en el score Lite.](../../../../../images/api/es/lite-note-window.svg)

Las barras indican cuándo suena cada nota. La selección cruza una barra de compás. Para cada nota que se solapa puedes leer el inicio y la duración originales.

Leer las puertas de nota completa que intersectan [startTick, endTick) en las coordenadas de la canción 960-PPQ.

~~~js
readLiteNoteWindow(source, startTick, endTick, maxInputBytes, maxEvents)
~~~

**Devuelve** `LiteWindowNote[]`

[Declaración](../../../../../../sdk/typescript/src/lite-note-window.ts#L14) · [Contrato de la operación](../../API_REFERENCE.md#read-a-lite-note-window) · [Ejemplo de uso](../../../../../../examples/sdk/note-window/read.mjs#L4)

## restoreCandidateHistorySnapshot

[EN](../../../../en/sdk/reference/javascript/migrate.md#restorecandidatehistorysnapshot) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#restorecandidatehistorysnapshot) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#restorecandidatehistorysnapshot)

**Cuándo usarla**　Recupera el proyecto en un punto anterior de edición.

**Qué se obtiene**　Lee los bytes originales del ZIP del miembro de historial elegido.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Restablecer los bytes exactos de un miembro de la historia del proyecto seleccionado.

~~~js
await restoreCandidateHistorySnapshot(source, limits, historyId, historyLimits)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L393) · [Contrato de la operación](../../API_REFERENCE.md#candidate-ostfp-history-snapshot) · [Ejemplo de uso](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L15)

## restoreCandidateMigrationSource

[EN](../../../../en/sdk/reference/javascript/migrate.md#restorecandidatemigrationsource) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#restorecandidatemigrationsource) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#restorecandidatemigrationsource)

**Cuándo usarla**　Recupera el proyecto 5.4 original a partir del resultado de la migración.

**Qué se obtiene**　Extrae la fuente conservada durante la migración para restaurar el archivo original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Devolver la fuente de migración básica exacta de un paquete de candidatos.

~~~js
await restoreCandidateMigrationSource(source, limits, historyLimits)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L337) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L22)

## restoreDraftHistorySnapshot

[EN](../../../../en/sdk/reference/javascript/migrate.md#restoredrafthistorysnapshot) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#restoredrafthistorysnapshot) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#restoredrafthistorysnapshot)

**Cuándo usarla**　Recupera el proyecto en un punto anterior de edición.

**Qué se obtiene**　Lee los bytes originales del ZIP del miembro de historial elegido.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Devolver a un miembro de la historia del proyecto seleccionado sin reproducirlo o aplicarlo.

~~~js
await restoreDraftHistorySnapshot(source, limits, historyId, historyLimits)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L359) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## restoreDraftMigrationSource

[EN](../../../../en/sdk/reference/javascript/migrate.md#restoredraftmigrationsource) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#restoredraftmigrationsource) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#restoredraftmigrationsource)

**Cuándo usarla**　Recupera el proyecto 5.4 original a partir del resultado de la migración.

**Qué se obtiene**　Extrae la fuente conservada durante la migración para restaurar el archivo original.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Devolver la fuente de migración básica exacta, independientemente vinculada y reinspeccionada.

~~~js
await restoreDraftMigrationSource(source, limits, historyLimits)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L331) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Ejemplo de uso](../../../../../../examples/sdk/generation_from_history.mjs#L18)

## stageMusicXmlInitialTempo

[EN](../../../../en/sdk/reference/javascript/migrate.md#stagemusicxmlinitialtempo) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#stagemusicxmlinitialtempo) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#stagemusicxmlinitialtempo)

**Cuándo usarla**　Preparar un candidato Core con el tempo inicial del MusicXML revisado.

**Qué se obtiene**　Comprueba las dos entradas y devuelve un candidato y un informe según la política de omisión.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prepara el tempo inicial revisado y rechaza las omisiones por defecto.

~~~js
await stageMusicXmlInitialTempo(xml, score, options)
~~~

**Devuelve** `Promise<MusicXmlTempoResult>`

[Declaración](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L191) · [Contrato de la operación](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs#L86)

## stageMusicXmlOstfpRepeat

[EN](../../../../en/sdk/reference/javascript/migrate.md#stagemusicxmlostfprepeat) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#stagemusicxmlostfprepeat) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#stagemusicxmlostfprepeat)

**Cuándo usarla**　Aplicar a OSTFP una repetición de MusicXML revisada.

**Qué se obtiene**　Registrar los valores SHA-256 de las entradas aprobadas y la salida y devolver un candidato con los recursos intactos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Prepara la repetición OSTFP revisada y vuelve a vincular el Score y el documento adjunto conservando los recursos.

~~~js
await stageMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, accepted, allowOmissions = false, reviewRecordings = false })
~~~

**Devuelve** `Promise<MusicXmlOstfpRepeatResult>`

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L195) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L254)

## stageMusicXmlRepeat

[EN](../../../../en/sdk/reference/javascript/migrate.md#stagemusicxmlrepeat) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#stagemusicxmlrepeat) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#stagemusicxmlrepeat)

**Cuándo usarla**　Aplicar una repetición de MusicXML revisada al orden de reproducción de Core.

**Qué se obtiene**　Comprueba las tres entradas y devuelve un candidato con el nuevo plan de repetición y los datos originales de la partitura.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Prepara el plan aceptado verificando las tres entradas y las posibles omisiones de formato.

~~~js
await stageMusicXmlRepeat(xml, score, mapping, { planId, accepted, allowOmissions = false })
~~~

**Devuelve** `Promise<MusicXmlRepeatResult>`

[Declaración](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L186) · [Contrato de la operación](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [Ejemplo de uso](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L39)

## validateBaselineAudioRenderProjections

[EN](../../../../en/sdk/reference/javascript/migrate.md#validatebaselineaudiorenderprojections) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#validatebaselineaudiorenderprojections) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#validatebaselineaudiorenderprojections)

**Cuándo usarla**　Reproduce y comprueba la proyección de un render a 5.4.

**Qué se obtiene**　Repite la proyección y coteja documentos y referencias de un render o del conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Audit declaró proyecciones de base Render con una reproducción del proyecto suministrado.

~~~js
await validateBaselineAudioRenderProjections(baselineSource, baselineLimits, draftSource, draftLimits, options)
~~~

**Devuelve** `Promise<Readonly<{ scope: "baseline-audio-render-projections"; verified: readonly Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>[]; diagnostics: readonly Readonly<...>[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1110) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3851)

## validateDraftAudioRenderMigrations

[EN](../../../../en/sdk/reference/javascript/migrate.md#validatedraftaudiorendermigrations) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#validatedraftaudiorendermigrations) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#validatedraftaudiorendermigrations)

**Cuándo usarla**　Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos.

**Qué se obtiene**　Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Revisión de todas las declaraciones de rendir las reclamaciones de migración con una única lectura limitada de la historia de la fuente.

~~~js
await validateDraftAudioRenderMigrations(source, limits, historyLimits)
~~~

**Devuelve** `Promise<Readonly<{ scope: "draft-audio-render-migrations"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAud...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1407) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4179)

## validateDraftAudioRenderScoreEdits

[EN](../../../../en/sdk/reference/javascript/migrate.md#validatedraftaudiorenderscoreedits) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#validatedraftaudiorenderscoreedits) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#validatedraftaudiorenderscoreedits)

**Cuándo usarla**　Comprueba los registros de render reemitidos tras editar metadatos de la partitura.

**Qué se obtiene**　Verifica el vínculo con la instantánea anterior a la edición para un destino o para todo el conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Los metadatos de los resultados de la auditoría declarados proporcionan respuestas con una lectura limitada de la historia pre-editada.

~~~js
await validateDraftAudioRenderScoreEdits(source, limits, historyLimits)
~~~

**Devuelve** `Promise<Readonly<{ scope: "draft-audio-render-score-edits"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAu...`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1412) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4164)

## verifyBaselineAudioRenderProjection

[EN](../../../../en/sdk/reference/javascript/migrate.md#verifybaselineaudiorenderprojection) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#verifybaselineaudiorenderprojection) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#verifybaselineaudiorenderprojection)

**Cuándo usarla**　Reproduce y comprueba la proyección de un render a 5.4.

**Qué se obtiene**　Repite la proyección y coteja documentos y referencias de un render o del conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verifique un Render de base seleccionado y todos los miembros reproducidos por la proyección.

~~~js
await verifyBaselineAudioRenderProjection(baselineSource, baselineLimits, renderId, draftSource, draftLimits, options)
~~~

**Devuelve** `Promise<Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1100) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1116)

## verifyBaselinePreparedSessionProjection

[EN](../../../../en/sdk/reference/javascript/migrate.md#verifybaselinepreparedsessionprojection) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#verifybaselinepreparedsessionprojection) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#verifybaselinepreparedsessionprojection)

**Cuándo usarla**　Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4.

**Qué se obtiene**　Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Reproducir una sesión preparada de base utilizando un roster participante suministrado independientemente.

~~~js
await verifyBaselinePreparedSessionProjection(baselineSource, baselineLimits, draftSource, draftLimits, preparedSession, options)
~~~

**Devuelve** `Promise<Readonly<{ baselineIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; sessionIdentity: Readonly<ArtifactIdentity>; sourceSessionIdentity: Readonly<...>; scoreIdentity: Readonly<...>; anchor: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1176) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4140)

## verifyCandidateAudioRenderMigration

[EN](../../../../en/sdk/reference/javascript/migrate.md#verifycandidateaudiorendermigration) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#verifycandidateaudiorendermigration) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#verifycandidateaudiorendermigration)

**Cuándo usarla**　Verifica la procedencia de un render migrado a un formato candidato.

**Qué se obtiene**　Repite la migración desde los materiales históricos del borrador y compara el ZIP de destino byte a byte.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verificar los bajos ZIP exactos del candidato al reproducir un proyecto de archivo seleccionado de la migración de Render.

~~~js
await verifyCandidateAudioRenderMigration(source, limits, historyId, historyLimits)
~~~

**Devuelve** `Promise<Readonly<{ sourceHistoryId: string; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L745) · [Contrato de la operación](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3809)

## verifyDraftAudioRenderMigration

[EN](../../../../en/sdk/reference/javascript/migrate.md#verifydraftaudiorendermigration) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#verifydraftaudiorendermigration) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#verifydraftaudiorendermigration)

**Cuándo usarla**　Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos.

**Qué se obtiene**　Inspecciona el conjunto o coteja un render con el proyecto de origen para localizar discrepancias.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verificar un reissue utilizando los enlaces verificados de ambos archivos y la transformación de migración exacta.

~~~js
await verifyDraftAudioRenderMigration(draft, renderId, historyLimits)
~~~

**Devuelve** `Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1375) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3892)

## verifyDraftAudioRenderScoreEdit

[EN](../../../../en/sdk/reference/javascript/migrate.md#verifydraftaudiorenderscoreedit) · [JA](../../../../ja/sdk/reference/javascript/migrate.md#verifydraftaudiorenderscoreedit) · [ZH](../../../../zh/sdk/reference/javascript/migrate.md#verifydraftaudiorenderscoreedit)

**Cuándo usarla**　Comprueba los registros de render reemitidos tras editar metadatos de la partitura.

**Qué se obtiene**　Verifica el vínculo con la instantánea anterior a la edición para un destino o para todo el conjunto.

**Área de OSTF**　[Producción](../../../../../OVERVIEW.es.md#production) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verifique un metadatos de puntuación que renden respuestas contra su snapshot limitado pre-edit.

~~~js
await verifyDraftAudioRenderScoreEdit(draft, renderId, historyLimits)
~~~

**Devuelve** `Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/conversion.ts#L1380) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4062)
