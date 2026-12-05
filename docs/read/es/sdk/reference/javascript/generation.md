<a id="javascript--track-generation-inputs-candidates-and-adoption"></a>
# JavaScript · Seguir las entradas, propuestas y adopciones de una generación

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/generation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/generation.md) [![Español](../../../../../images/nav/lang-es.svg)](generation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/generation.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/javascript/generation.md)



Seguir las entradas, propuestas y adopciones de una generación

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [adoptDraftDspFallbackReplacement](#adoptdraftdspfallbackreplacement) | Adopta un candidato generado que utiliza un render de respaldo de DSP. | Comprueba el recurso de respaldo y su vínculo antes de efectuar la adopción compatible. |
| [adoptDraftGenerationCandidate](#adoptdraftgenerationcandidate) | Incorpora al proyecto un candidato de generación ya revisado. | Verifica las condiciones de adopción y obtén el estado resultante. Para solo inspeccionar el candidato, usa la validación. |
| [adoptDraftRenderReplacementCandidate](#adoptdraftrenderreplacementcandidate) | Sustituye un render antiguo por un candidato verificado. | Obtén el estado de adopción del intercambio de render compatible. |
| [AiConnectionManager](#aiconnectionmanager) | Reutilizar una conexión de IA autorizada desde un DAW o plugin y consultar el mismo trabajo después de desconectarse. | Verificar el llamador, el proveedor y el alcance para descartar respuestas tardías y evitar envíos duplicados. |
| [attachBaselineGenerationContext](#attachbaselinegenerationcontext) | Entrega el Context de generación 5.4 junto con el proyecto. | Obtén un paquete con el Context indicado que otra aplicación pueda volver a leer. |
| [authorBaselineGenerationContext](#authorbaselinegenerationcontext) | Identifica la canción de entrada para un servicio de generación 5.4. | Crea un Context vinculado a la instantánea de canción indicada. |
| [authorDraftGenerationCandidate](#authordraftgenerationcandidate) | Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo. | Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados. |
| [authorDraftGenerationOutcome](#authordraftgenerationoutcome) | Registra qué candidato devolvió una solicitud de generación. | Crea un Outcome o verifícalo con la solicitud y los materiales candidatos aportados. |
| [authorDraftGenerationRequest](#authordraftgenerationrequest) | Solicita generación para una canción y verifica su origen al recibirla. | Crea una Request o comprueba su correspondencia con el Context y el ZIP aportados. |
| [commitGenerationProviderCandidate](#commitgenerationprovidercandidate) | Registra el candidato en el trabajo antes de devolverlo desde el servicio. | Obtén el resultado confirmado y entrega el candidato vinculado a su solicitud. |
| [commitGenerationProviderJobState](#commitgenerationproviderjobstate) | Confirma avances o el estado terminal en un servicio de generación. | Obtén la actualización confirmada para consultas posteriores. |
| [commitGenerationProviderSubmit](#commitgenerationprovidersubmit) | Registra una solicitud aceptada por el servicio de generación. | Obtén el resultado de recepción confirmado para consultar después el trabajo. |
| [compareCandidateFrameDurationLimit](#comparecandidateframedurationlimit) | Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación. | Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido. |
| [compareCandidateSourceDurationLimit](#comparecandidatesourcedurationlimit) | Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación. | Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido. |
| [compareDraftVisitDurationLimit](#comparedraftvisitdurationlimit) | Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación. | Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido. |
| [correlateGenerationCandidate](#correlategenerationcandidate) | Comprueba que un arreglo candidato procede del trabajo esperado. | Compara la identidad del candidato con la solicitud y el trabajo originales. |
| [correlateGenerationOffer](#correlategenerationoffer) | Coteja las condiciones ofrecidas por un servicio con una solicitud. | Usa el resultado de la comparación de capacidades para elegir el destino. |
| [createGenerationExchangeAiAdapter](#creategenerationexchangeaiadapter) | Enviar una solicitud de Generation Exchange aprobada mediante una conexión de IA compartida. | Crear un adaptador que envíe un Submit fijo y compruebe el estado y la cancelación de la misma solicitud. |
| [DraftCandidateReportReissueError](#draftcandidatereportreissueerror) | Averigua por qué no se puede reemitir el informe del candidato de sustitución. | Distingue en el cliente los errores que impidieron la reemisión. |
| [generateBass](#generatebass) | Proponer un compás de bajo en el clip seleccionado | Recibe una blanca y dos negras a partir de la fundamental indicada y la quinta escrita. |
| [generateHarmony](#generateharmony) | Proponer una progresión sin conexión para cuatro compases vacíos | Obtén cuatro acordes en una tonalidad mayor explícita. Un proveedor externo usa la misma representación Core. |
| [generateMelody](#generatemelody) | Quiero proponer un compás de melodía en un clip vacío existente | Recibe cuatro negras a partir del acorde y registro elegidos. |
| [generatePhrase](#generatephrase) | Proponer tres partes juntas en un compás | Recibe candidatos de melodía, bajo y ritmo vinculados al mismo Core original. |
| [generateRhythm](#generaterhythm) | Generar un compás de ritmo para el kit seleccionado | Indica las ranuras de bombo, caja y charles y recibe notas candidatas. |
| [GenerationSubmissionLedger](#generationsubmissionledger) | Gestiona una solicitud de generación reenviada. | Usa el historial de recepción y la decisión registrada para relacionar el envío con uno anterior. |
| [initializeDraftAdoption](#initializedraftadoption) | Sigue la adopción de un candidato generado desde el estado inicial. | Crea un punto de control de adopción y lee después el estado guardado. |
| [inspectCandidateGenerationInput](#inspectcandidategenerationinput) | Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación. | Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada. |
| [inspectDraftCandidateRenderDependencies](#inspectdraftcandidaterenderdependencies) | Comprueba de qué recursos y documentos depende un render candidato. | Enumera las dependencias referenciadas para elegir qué aportar a la verificación. |
| [inspectEditionGenerationContext](#inspecteditiongenerationcontext) | Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación. | Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada. |
| [inspectGenerationCancellationReply](#inspectgenerationcancellationreply) | Responde a una consulta de estado o cancelación de un trabajo de generación. | El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación. |
| [inspectGenerationCandidateBinding](#inspectgenerationcandidatebinding) | Comprueba que un arreglo candidato procede del trabajo esperado. | Compara la identidad del candidato con la solicitud y el trabajo originales. |
| [inspectGenerationCapabilities](#inspectgenerationcapabilities) | Elige un servicio al que enviar la solicitud de generación. | Lee las funciones y condiciones declaradas por el proveedor. |
| [inspectGenerationClientJob](#inspectgenerationclientjob) | Sigue un trabajo de generación desde un cliente o servicio. | Conserva la asociación entre solicitudes y trabajos al procesar estados y respuestas. |
| [inspectGenerationDiagnostic](#inspectgenerationdiagnostic) | Muestra al usuario un fallo de generación o un problema del candidato. | Lee los diagnósticos de la notificación o del candidato y muéstralos junto al trabajo o candidato correspondiente. |
| [inspectGenerationJobHistory](#inspectgenerationjobhistory) | Rastrea los cambios de estado de un trabajo de generación. | Lee las transiciones registradas, las actualizaciones intermedias y el resultado final. |
| [inspectGenerationJobState](#inspectgenerationjobstate) | Muestra el progreso de un trabajo de generación prolongado. | Lee el estado, el progreso y las novedades del trabajo. |
| [inspectGenerationProjectArtifact](#inspectgenerationprojectartifact) | Examina los materiales de proyecto referenciados en un intercambio de generación. | Examina los materiales aportados para cotejarlos con las referencias del candidato o la solicitud. |
| [inspectGenerationStatusReply](#inspectgenerationstatusreply) | Responde a una consulta de estado o cancelación de un trabajo de generación. | El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación. |
| [inspectGenerationSubmission](#inspectgenerationsubmission) | Comprueba qué materiales referencia una solicitud de generación enviada. | Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes. |
| [inspectGenerationSubmitBinding](#inspectgenerationsubmitbinding) | Comprueba qué materiales referencia una solicitud de generación enviada. | Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes. |
| [materializeBassCandidate](#materializebasscandidate) | Verificar el candidato de bajo y crear un Core separado | Verifica el Score original y la selección y devuelve un Core con notas añadidas solo en el clip objetivo. |
| [materializeHarmonyCandidate](#materializeharmonycandidate) | Comprobar el candidato frente al Core original y preparar un Core para revisar | Comprueba el alcance, el candidato y los bytes para obtener un Core con solo la lista de acordes ampliada. |
| [materializeMelodyCandidate](#materializemelodycandidate) | Quiero verificar una melodía y preparar un Core para revisión | Verifica la fuente, el ámbito y el candidato, y devuelve un Core con notas añadidas solo al clip seleccionado. |
| [materializePhraseCandidate](#materializephrasecandidate) | Aplicar tres partes revisadas al Score en una sola edición | Verifica las tres partes con los mismos bytes originales y recibe otro Core con notas en los tres clips. |
| [materializeRhythmCandidate](#materializerhythmcandidate) | Verificar el ritmo candidato y aplicarlo al clip seleccionado | Verifica el Core original y recibe otro Core con notas de ranura añadidas solo al clip elegido. |
| [projectOstfpMusicalSnapshot](#projectostfpmusicalsnapshot) | Envía a una IA el estado musical de la producción actual. | Obtén una instantánea basada en la partitura, la expresión activa y el DSP. Para transferir todo el proyecto, usa el inventario completo. |
| [readDraftAdoption](#readdraftadoption) | Sigue la adopción de un candidato generado desde el estado inicial. | Crea un punto de control de adopción y lee después el estado guardado. |
| [readGenerationProviderSubmission](#readgenerationprovidersubmission) | Recuperar la respuesta perdida después de que el proveedor aceptara la solicitud de generación. | Leer el trabajo guardado que coincide con el solicitante autenticado y los bytes exactos de Submit para recuperar la respuesta sin iniciar otro trabajo. |
| [respondGenerationProviderJob](#respondgenerationproviderjob) | Responde a una consulta de estado o cancelación de un trabajo de generación. | El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación. |
| [restoreGenerationProviderCheckpoint](#restoregenerationprovidercheckpoint) | Reanuda un servicio de generación tras una interrupción. | Guarda un punto de control y restaura los registros del servicio al reiniciar. |
| [saveGenerationProviderCheckpoint](#savegenerationprovidercheckpoint) | Reanuda un servicio de generación tras una interrupción. | Guarda un punto de control y restaura los registros del servicio al reiniciar. |
| [validateBaselineActiveGenerationContext](#validatebaselineactivegenerationcontext) | Comprueba que el Context de generación guardado sigue correspondiendo a la canción. | Consulta el resultado de la comprobación del Context activo y la ubicación de los problemas. |
| [validateGenerationCandidate](#validategenerationcandidate) | Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo. | Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados. |
| [verifyDraftCandidateRenderReplacement](#verifydraftcandidaterenderreplacement) | Revisa el impacto de sustituir un render antes de aceptar la propuesta. | Coteja las dependencias compatibles y las diferencias del paquete, incluido el audio guardado que se inspecciona. |
| [verifyDraftGenerationNoteScope](#verifydraftgenerationnotescope) | Comprueba que un arreglo candidato afecte solo al pasaje permitido. | Examina intervalos de notas o diferencias del paquete para decidir si aceptas el candidato. |
| [verifyDraftGenerationOutcome](#verifydraftgenerationoutcome) | Registra qué candidato devolvió una solicitud de generación. | Crea un Outcome o verifícalo con la solicitud y los materiales candidatos aportados. |
| [verifyDraftGenerationPackageScope](#verifydraftgenerationpackagescope) | Comprueba que un arreglo candidato afecte solo al pasaje permitido. | Examina intervalos de notas o diferencias del paquete para decidir si aceptas el candidato. |
| [verifyDraftGenerationRequest](#verifydraftgenerationrequest) | Solicita generación para una canción y verifica su origen al recibirla. | Crea una Request o comprueba su correspondencia con el Context y el ZIP aportados. |
| [verifyDraftRenderReplacementPackageScope](#verifydraftrenderreplacementpackagescope) | Revisa el impacto de sustituir un render antes de aceptar la propuesta. | Coteja las dependencias compatibles y las diferencias del paquete, incluido el audio guardado que se inspecciona. |
| [verifyGenerationRequestMember](#verifygenerationrequestmember) | Compara una solicitud recibida por separado con la guardada en el paquete. | Coteja los bytes de Request en la ruta de miembro indicada expresamente. |

## adoptDraftDspFallbackReplacement

[EN](../../../../en/sdk/reference/javascript/generation.md#adoptdraftdspfallbackreplacement) · [JA](../../../../ja/sdk/reference/javascript/generation.md#adoptdraftdspfallbackreplacement) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#adoptdraftdspfallbackreplacement)

**Cuándo usarla**　Adopta un candidato generado que utiliza un render de respaldo de DSP.

**Qué se obtiene**　Comprueba el recurso de respaldo y su vínculo antes de efectuar la adopción compatible.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

Atomicamente adoptará una sustitución de retroceso de DSP portátil verificada y registrará su recepción.

~~~js
await adoptDraftDspFallbackReplacement(storage, namespace, maxBytes, adoptionId, source, expected, candidate, limits, alternativeId)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L91) · [Contrato de la operación](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adoptDraftGenerationCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#adoptdraftgenerationcandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#adoptdraftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#adoptdraftgenerationcandidate)

**Cuándo usarla**　Incorpora al proyecto un candidato de generación ya revisado.

**Qué se obtiene**　Verifica las condiciones de adopción y obtén el estado resultante. Para solo inspeccionar el candidato, usa la validación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~js
await adoptDraftGenerationCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L60) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L52)

## adoptDraftRenderReplacementCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#adoptdraftrenderreplacementcandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#adoptdraftrenderreplacementcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#adoptdraftrenderreplacementcandidate)

**Cuándo usarla**　Sustituye un render antiguo por un candidato verificado.

**Qué se obtiene**　Obtén el estado de adopción del intercambio de render compatible.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Adopción explícita para un paquete con una sustitución de un solo Render verificada.

~~~js
await adoptDraftRenderReplacementCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L75) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L811)

## AiConnectionManager

[EN](../../../../en/sdk/reference/javascript/generation.md#aiconnectionmanager) · [JA](../../../../ja/sdk/reference/javascript/generation.md#aiconnectionmanager) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#aiconnectionmanager)

**Cuándo usarla**　Reutilizar una conexión de IA autorizada desde un DAW o plugin y consultar el mismo trabajo después de desconectarse.

**Qué se obtiene**　Verificar el llamador, el proveedor y el alcance para descartar respuestas tardías y evitar envíos duplicados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Extensiones de DAW](../../../../../OVERVIEW.es.md#daw-extensions)

La aplicación de confianza gestiona el ciclo de conexión de los adaptadores de IA. La red y las credenciales las gestiona la integración.

~~~js
AiConnectionManager
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `instance.connect(grant, transport)` | Registrar el proveedor autorizado y el alcance para obtener un ID de conexión asociado al llamador. Registra un permiso autorizado y negociado junto con un adaptador ya asociado al proveedor. |
| `instance.disconnect(clientId, connectionId)` | Revoca el permiso de inmediato. Los trabajos del proveedor pueden continuar. |
| `instance.submit(clientId, connectionId, request, recordAttempt)` | Enviar los datos aprobados y comprobar el estado del trabajo devuelto. Envía bytes inmutables cuya divulgación ya aprobó la aplicación. |
| `instance.resume(clientId, connectionId, request, retained)` | Recupera una solicitud registrada en una conexión recién autorizada mediante una consulta de solo lectura. |
| `instance.status(clientId, connectionId, requestId)` | Consultar la misma solicitud y el mismo trabajo del proveedor sin iniciar otra generación. Consulta un trabajo existente con autorización vigente para el mismo cliente, ruta y alcance. |
| `instance.cancel(clientId, connectionId, requestId)` | Pedir al proveedor que cancele y comprobar si confirmó la cancelación. Solicita la cancelación. Solo el estado cancelled del proveedor la confirma. |

[Declaración](../../../../../../sdk/typescript/src/ai-connection.ts#L33) · [Contrato de la operación](../../API_REFERENCE.md#manage-a-shared-ai-connection)

## attachBaselineGenerationContext

[EN](../../../../en/sdk/reference/javascript/generation.md#attachbaselinegenerationcontext) · [JA](../../../../ja/sdk/reference/javascript/generation.md#attachbaselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#attachbaselinegenerationcontext)

**Cuándo usarla**　Entrega el Context de generación 5.4 junto con el proyecto.

**Qué se obtiene**　Obtén un paquete con el Context indicado que otra aplicación pueda volver a leer.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Conexión de un contexto recientemente autorado y una snapshot independiente ZIP a un padre 5.4.

~~~js
await attachBaselineGenerationContext(parentSource, parentLimits, snapshotSource, snapshotLimits, input)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OstfpInspection<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L287) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3282)

## authorBaselineGenerationContext

[EN](../../../../en/sdk/reference/javascript/generation.md#authorbaselinegenerationcontext) · [JA](../../../../ja/sdk/reference/javascript/generation.md#authorbaselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#authorbaselinegenerationcontext)

**Cuándo usarla**　Identifica la canción de entrada para un servicio de generación 5.4.

**Qué se obtiene**　Crea un Context vinculado a la instantánea de canción indicada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Escribe un nuevo contexto de música generativa independiente para una snapshot musical cerrada de 5.4.

~~~js
await authorBaselineGenerationContext(source, limits, input)
~~~

**Devuelve** `Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L259) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3262)

## authorDraftGenerationCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#authordraftgenerationcandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#authordraftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#authordraftgenerationcandidate)

**Cuándo usarla**　Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo.

**Qué se obtiene**　Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Empaquete un resultado propuesto y verifica su alcance de nota antes de devolver al candidato.

~~~js
await authorDraftGenerationCandidate(base, limits, request, proposedScore, input)
~~~

**Devuelve** `Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L520) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../examples/sdk/generation_from_history.mjs#L48)

## authorDraftGenerationOutcome

[EN](../../../../en/sdk/reference/javascript/generation.md#authordraftgenerationoutcome) · [JA](../../../../ja/sdk/reference/javascript/generation.md#authordraftgenerationoutcome) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#authordraftgenerationoutcome)

**Cuándo usarla**　Registra qué candidato devolvió una solicitud de generación.

**Qué se obtiene**　Crea un Outcome o verifícalo con la solicitud y los materiales candidatos aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Enlazar una solicitud verificada a un proyecto de producción y contexto distinto.

~~~js
await authorDraftGenerationOutcome(base, output, limits, request, maxDocumentBytes, id)
~~~

**Devuelve** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L114) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L42)

## authorDraftGenerationRequest

[EN](../../../../en/sdk/reference/javascript/generation.md#authordraftgenerationrequest) · [JA](../../../../ja/sdk/reference/javascript/generation.md#authordraftgenerationrequest) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#authordraftgenerationrequest)

**Cuándo usarla**　Solicita generación para una canción y verifica su origen al recibirla.

**Qué se obtiene**　Crea una Request o comprueba su correspondencia con el Context y el ZIP aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Conexión de un solo intervalo de trayectoria y puntuación a los bajos de contexto exactos.

~~~js
await authorDraftGenerationRequest(source, limits, context, maxDocumentBytes, input)
~~~

**Devuelve** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L54) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L40)

## commitGenerationProviderCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#commitgenerationprovidercandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#commitgenerationprovidercandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#commitgenerationprovidercandidate)

**Cuándo usarla**　Registra el candidato en el trabajo antes de devolverlo desde el servicio.

**Qué se obtiene**　Obtén el resultado confirmado y entrega el candidato vinculado a su solicitud.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compromete a un candidato verificado y su siguiente estado de trabajo en curso como una revisión.

~~~js
await commitGenerationProviderCandidate(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, publication, resultProject, stateMessageId, maxBytes, maxMessageBytes, limits)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2249) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L240)

## commitGenerationProviderJobState

[EN](../../../../en/sdk/reference/javascript/generation.md#commitgenerationproviderjobstate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#commitgenerationproviderjobstate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#commitgenerationproviderjobstate)

**Cuándo usarla**　Confirma avances o el estado terminal en un servicio de generación.

**Qué se obtiene**　Obtén la actualización confirmada para consultas posteriores.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Comprende una actualización de trabajadores confiables. Las banderas de publicación y cancelación utilizan sus operaciones dedicadas.

~~~js
await commitGenerationProviderJobState(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, message, maxBytes, maxMessageBytes, limits)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2356) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L266)

## commitGenerationProviderSubmit

[EN](../../../../en/sdk/reference/javascript/generation.md#commitgenerationprovidersubmit) · [JA](../../../../ja/sdk/reference/javascript/generation.md#commitgenerationprovidersubmit) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#commitgenerationprovidersubmit)

**Cuándo usarla**　Registra una solicitud aceptada por el servicio de generación.

**Qué se obtiene**　Obtén el resultado de recepción confirmado para consultar después el trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compromete una presentación aprobada antes de exponer su aceptación o respuesta replicada.

~~~js
await commitGenerationProviderSubmit(storage, storageKey, expectedRevision, serviceNamespace, requester, submit, requestPath, proposedJobId, responseMessageId, maxBytes, maxMessageBytes, limits)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2197) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L132)

## compareCandidateFrameDurationLimit

[EN](../../../../en/sdk/reference/javascript/generation.md#comparecandidateframedurationlimit) · [JA](../../../../ja/sdk/reference/javascript/generation.md#comparecandidateframedurationlimit) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#comparecandidateframedurationlimit)

**Cuándo usarla**　Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.

**Qué se obtiene**　Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compare un rango en el reloj de marco propio de la fuente PCM vinculada con un límite de oferta literal.

~~~js
await compareCandidateFrameDurationLimit(archive, limits, offer, maxDocumentBytes, selection)
~~~

**Devuelve** `Promise<"within-limit" | "incompatible">`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1461) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L99)

## compareCandidateSourceDurationLimit

[EN](../../../../en/sdk/reference/javascript/generation.md#comparecandidatesourcedurationlimit) · [JA](../../../../ja/sdk/reference/javascript/generation.md#comparecandidatesourcedurationlimit) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#comparecandidatesourcedurationlimit)

**Cuándo usarla**　Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.

**Qué se obtiene**　Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compare el rango de puntaje de fuente de un candidato con el límite de oferta decimal literal.

~~~js
compareCandidateSourceDurationLimit(score, offer, maxDocumentBytes, selection)
~~~

**Devuelve** `"within-limit" | "incompatible"`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1436) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L69)

## compareDraftVisitDurationLimit

[EN](../../../../en/sdk/reference/javascript/generation.md#comparedraftvisitdurationlimit) · [JA](../../../../ja/sdk/reference/javascript/generation.md#comparedraftvisitdurationlimit) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#comparedraftvisitdurationlimit)

**Cuándo usarla**　Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.

**Qué se obtiene**　Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compare un proyecto de rango de visita final con el límite de duración decimal literal de una oferta.

~~~js
compareDraftVisitDurationLimit(score, offer, maxDocumentBytes, selection)
~~~

**Devuelve** `"within-limit" | "incompatible"`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1477) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L71)

## correlateGenerationCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#correlategenerationcandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#correlategenerationcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#correlategenerationcandidate)

**Cuándo usarla**　Comprueba que un arreglo candidato procede del trabajo esperado.

**Qué se obtiene**　Compara la identidad del candidato con la solicitud y el trabajo originales.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Corroborate entrega contra un trabajo retenido sin inventar un snapshot perdido.

~~~js
correlateGenerationCandidate(candidate, job, prior)
~~~

**Devuelve** `Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1952) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L42)

## correlateGenerationOffer

[EN](../../../../en/sdk/reference/javascript/generation.md#correlategenerationoffer) · [JA](../../../../ja/sdk/reference/javascript/generation.md#correlategenerationoffer) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#correlategenerationoffer)

**Cuándo usarla**　Coteja las condiciones ofrecidas por un servicio con una solicitud.

**Qué se obtiene**　Usa el resultado de la comparación de capacidades para elegir el destino.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Corroborate la capacidad exata seleccionada y una oferta contra las pruebas de descubrimiento.

~~~js
correlateGenerationOffer(discovery, submit)
~~~

**Devuelve** `Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1333) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L33)

## createGenerationExchangeAiAdapter

[EN](../../../../en/sdk/reference/javascript/generation.md#creategenerationexchangeaiadapter) · [JA](../../../../ja/sdk/reference/javascript/generation.md#creategenerationexchangeaiadapter) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#creategenerationexchangeaiadapter)

**Cuándo usarla**　Enviar una solicitud de Generation Exchange aprobada mediante una conexión de IA compartida.

**Qué se obtiene**　Crear un adaptador que envíe un Submit fijo y compruebe el estado y la cancelación de la misma solicitud.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Extensiones de DAW](../../../../../OVERVIEW.es.md#daw-extensions)

Asocia un Submit fijo y autorizado de Generation Exchange 1.1 con un adaptador de conexión de IA.

~~~js
createGenerationExchangeAiAdapter(binding, scopeId, maxMessageBytes, exchange, nextMessageId, recoverSubmission)
~~~

**Devuelve** `Transport`

[Declaración](../../../../../../sdk/typescript/src/generation-ai-adapter.ts#L16) · [Contrato de la operación](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L142)

## DraftCandidateReportReissueError

[EN](../../../../en/sdk/reference/javascript/generation.md#draftcandidatereportreissueerror) · [JA](../../../../ja/sdk/reference/javascript/generation.md#draftcandidatereportreissueerror) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#draftcandidatereportreissueerror)

**Cuándo usarla**　Averigua por qué no se puede reemitir el informe del candidato de sustitución.

**Qué se obtiene**　Distingue en el cliente los errores que impidieron la reemisión.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~js
DraftCandidateReportReissueError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `instance.documentPath` | — |
| `instance.fields` | — |
| `new DraftCandidateReportReissueError(documentPath, fields)` | — |

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L507) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## generateBass

[EN](../../../../en/sdk/reference/javascript/generation.md#generatebass) · [JA](../../../../ja/sdk/reference/javascript/generation.md#generatebass) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#generatebass)

**Cuándo usarla**　Proponer un compás de bajo en el clip seleccionado.

**Qué se obtiene**　Recibe una blanca y dos negras a partir de la fundamental indicada y la quinta escrita.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Propone una blanca en la fundamental y una negra por cada pulso restante en un clip de bajo vacío.

~~~js
await generateBass(source, request, maxByteLength, provider)
~~~

**Devuelve** `Promise<BassCandidate>`

[Declaración](../../../../../../sdk/typescript/src/bass-generation.ts#L72) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-bass.mjs#L16)

## generateHarmony

[EN](../../../../en/sdk/reference/javascript/generation.md#generateharmony) · [JA](../../../../ja/sdk/reference/javascript/generation.md#generateharmony) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#generateharmony)

**Cuándo usarla**　Proponer una progresión sin conexión para cuatro compases vacíos.

**Qué se obtiene**　Obtén cuatro acordes en una tonalidad mayor explícita. Un proveedor externo usa la misma representación Core.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Propón cuatro acordes desde un Core independiente con la receta local o un proveedor inyectado.

~~~js
await generateHarmony(source, request, maxByteLength, provider)
~~~

**Devuelve** `Promise<HarmonyCandidate>`

[Declaración](../../../../../../sdk/typescript/src/music-generation.ts#L238) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Ejemplo de uso](../../../../../../examples/sdk/local-harmony-provider.mjs#L65)

## generateMelody

[EN](../../../../en/sdk/reference/javascript/generation.md#generatemelody) · [JA](../../../../ja/sdk/reference/javascript/generation.md#generatemelody) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#generatemelody)

**Cuándo usarla**　Quiero proponer un compás de melodía en un clip vacío existente.

**Qué se obtiene**　Recibe cuatro negras a partir del acorde y registro elegidos.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Propone una nota por pulso en un clip melódico vacío existente en 3/4 o 4/4 fijo.

~~~js
await generateMelody(source, request, maxByteLength, provider)
~~~

**Devuelve** `Promise<MelodyCandidate>`

[Declaración](../../../../../../sdk/typescript/src/melody-generation.ts#L237) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-melody.mjs#L17)

## generatePhrase

[EN](../../../../en/sdk/reference/javascript/generation.md#generatephrase) · [JA](../../../../ja/sdk/reference/javascript/generation.md#generatephrase) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#generatephrase)

**Cuándo usarla**　Proponer tres partes juntas en un compás.

**Qué se obtiene**　Recibe candidatos de melodía, bajo y ritmo vinculados al mismo Core original.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Genera candidatos de melodía, bajo y ritmo en el mismo compás escrito.

~~~js
await generatePhrase(source, request, maxByteLength, providers)
~~~

**Devuelve** `Promise<PhraseCandidate>`

[Declaración](../../../../../../sdk/typescript/src/phrase-generation.ts#L62) · [Contrato de la operación](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Ejemplo de uso](../../../../../../examples/sdk/offline-phrase-sequence.mjs#L22)

## generateRhythm

[EN](../../../../en/sdk/reference/javascript/generation.md#generaterhythm) · [JA](../../../../ja/sdk/reference/javascript/generation.md#generaterhythm) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#generaterhythm)

**Cuándo usarla**　Generar un compás de ritmo para el kit seleccionado.

**Qué se obtiene**　Indica las ranuras de bombo, caja y charles y recibe notas candidatas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Propone un compás de ritmo para tres ranuras explícitas del kit.

~~~js
await generateRhythm(source, request, maxByteLength, provider)
~~~

**Devuelve** `Promise<RhythmCandidate>`

[Declaración](../../../../../../sdk/typescript/src/rhythm-generation.ts#L131) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-rhythm.mjs#L18)

## GenerationSubmissionLedger

[EN](../../../../en/sdk/reference/javascript/generation.md#generationsubmissionledger) · [JA](../../../../ja/sdk/reference/javascript/generation.md#generationsubmissionledger) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#generationsubmissionledger)

**Cuándo usarla**　Gestiona una solicitud de generación reenviada.

**Qué se obtiene**　Usa el historial de recepción y la decisión registrada para relacionar el envío con uno anterior.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Ladrador local para las presentaciones autorizadas aprobadas en un solo nombre de servicio duradero.

~~~js
GenerationSubmissionLedger
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `new GenerationSubmissionLedger(serviceNamespace)` | — |
| `instance.register(requester, submit, newJobId)` | Registrar las solicitudes de producción de clientes certificados y determinar si recibe repetidamente o un nuevo empleo. Registrar una presentación aprobada. La identidad del solicitante es suministrada por el anfitrión autenticado. |
| `instance.expire(jobId)` | Se trata de un trabajo producido como terminado. |
| `instance.markStateLost()` | Se registra en el registro de recepción la pérdida del estado de conservación del trabajo. |
| `instance.activeJobIds()` | En la lista de recibos se incluyen los ID de trabajo actuales. |
| `instance.verifyAdvancesFrom(previous)` | Verificar si los cambios de la antigua contabilidad a la actual contabilidad se unen con el historial. |
| `instance.verifyRetainedJob(requester, submit, jobId)` | Asegúrese de que el trabajo guardado se vincula correctamente con el cliente y el contenido presentado. |
| `instance.checkpoint(maxBytes)` | Retire el registro actual como punto de verificación y conservarlo para reapertura. |
| `GenerationSubmissionLedger.restore(serviceNamespace, source, maxBytes)` | Lea los puntos de verificación almacenados en el espacio de nombre especificado y vuelve a rastrear. |

**Usado por** [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) · [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1121) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## initializeDraftAdoption

[EN](../../../../en/sdk/reference/javascript/generation.md#initializedraftadoption) · [JA](../../../../ja/sdk/reference/javascript/generation.md#initializedraftadoption) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#initializedraftadoption)

**Cuándo usarla**　Sigue la adopción de un candidato generado desde el estado inicial.

**Qué se obtiene**　Crea un punto de control de adopción y lee después el estado guardado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~js
await initializeDraftAdoption(storage, namespace, project, limits, maxBytes)
~~~

**Devuelve** `Promise<EfficientCheckpointWrite>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L54) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L50)

## inspectCandidateGenerationInput

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectcandidategenerationinput) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectcandidategenerationinput) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectcandidategenerationinput)

**Cuándo usarla**　Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación.

**Qué se obtiene**　Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Inspeccione el contexto de la generación del candidato activo y pin el paquete exacto examinado.

~~~js
await inspectCandidateGenerationInput(source, limits, contextId, expectedArchive)
~~~

**Devuelve** `Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpInspection<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L27) · [Contrato de la operación](../../API_REFERENCE.md#inspect-an-active-generation-input)

## inspectDraftCandidateRenderDependencies

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectdraftcandidaterenderdependencies) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectdraftcandidaterenderdependencies) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectdraftcandidaterenderdependencies)

**Cuándo usarla**　Comprueba de qué recursos y documentos depende un render candidato.

**Qué se obtiene**　Enumera las dependencias referenciadas para elegir qué aportar a la verificación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Inspector salvó dependencias de Render de un resultado propuesto sin empaquetar a un candidato.

~~~js
await inspectDraftCandidateRenderDependencies(source, limits, proposedScore)
~~~

**Devuelve** `Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L358) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2934)

## inspectEditionGenerationContext

[EN](../../../../en/sdk/reference/javascript/generation.md#inspecteditiongenerationcontext) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspecteditiongenerationcontext) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspecteditiongenerationcontext)

**Cuándo usarla**　Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación.

**Qué se obtiene**　Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Véase el snapshot musical sin historia exacto declarado por un documento de generación de edición completa.

~~~js
await inspectEditionGenerationContext(project, snapshotLimits)
~~~

**Devuelve** `Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L343) · [Contrato de la operación](../../API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspectGenerationCancellationReply

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationcancellationreply) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationcancellationreply) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationcancellationreply)

**Cuándo usarla**　Responde a una consulta de estado o cancelación de un trabajo de generación.

**Qué se obtiene**　El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de un reconocimiento de cancelación sin proyectar un resultado final.

~~~js
inspectGenerationCancellationReply(cancelRequest, reply, maxMessageBytes, submit, previous)
~~~

**Devuelve** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1800) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L106)

## inspectGenerationCandidateBinding

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationcandidatebinding) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationcandidatebinding) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationcandidatebinding)

**Cuándo usarla**　Comprueba que un arreglo candidato procede del trabajo esperado.

**Qué se obtiene**　Compara la identidad del candidato con la solicitud y el trabajo originales.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de una notificación de candidato y resolución de sus recursos de contexto almacenados.

~~~js
await inspectGenerationCandidateBinding(message, maxMessageBytes, submit, expectedJobId, projectSource, limits)
~~~

**Devuelve** `Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1899) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L37)

## inspectGenerationCapabilities

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationcapabilities) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationcapabilities) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationcapabilities)

**Cuándo usarla**　Elige un servicio al que enviar la solicitud de generación.

**Qué se obtiene**　Lee las funciones y condiciones declaradas por el proveedor.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Leer un intercambio explícito de descubrimiento y conservar su solicitud y respuesta exacta.

~~~js
inspectGenerationCapabilities(request, reply, maxMessageBytes)
~~~

**Devuelve** `Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1302) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L32)

## inspectGenerationClientJob

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationclientjob) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationclientjob) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationclientjob)

**Cuándo usarla**　Sigue un trabajo de generación desde un cliente o servicio.

**Qué se obtiene**　Conserva la asociación entre solicitudes y trabajos al procesar estados y respuestas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Reconcilia las pruebas de trabajo suministradas localmente y mantiene las notificaciones de diagnóstico fuera del camino de transición estatal.

~~~js
inspectGenerationClientJob(submit, snapshots, publications, diagnosticMessages, maxDiagnosticBytes)
~~~

**Devuelve** `Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2070) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L45)

## inspectGenerationDiagnostic

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationdiagnostic) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationdiagnostic) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationdiagnostic)

**Cuándo usarla**　Muestra al usuario un fallo de generación o un problema del candidato.

**Qué se obtiene**　Lee los diagnósticos de la notificación o del candidato y muéstralos junto al trabajo o candidato correspondiente.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Lea un diagnóstico de cable, y vincula cada identidad que el remitente realmente proporciona.

~~~js
inspectGenerationDiagnostic(message, maxMessageBytes, submit, expectedJobId, expectedReplyTo)
~~~

**Devuelve** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2034) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationJobHistory

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationjobhistory) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationjobhistory) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationjobhistory)

**Cuándo usarla**　Rastrea los cambios de estado de un trabajo de generación.

**Qué se obtiene**　Lee las transiciones registradas, las actualizaciones intermedias y el resultado final.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Validar la historia disponible sin sintetizar secuencias desaparecidas.

~~~js
inspectGenerationJobHistory(submit, snapshots, publications)
~~~

**Devuelve** `Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1983) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L117)

## inspectGenerationJobState

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationjobstate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationjobstate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationjobstate)

**Cuándo usarla**　Muestra el progreso de un trabajo de generación prolongado.

**Qué se obtiene**　Lee el estado, el progreso y las novedades del trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Mantenga el estado de trabajo más alto y distingue entre la entrega de acero y la reproducción.

~~~js
inspectGenerationJobState(message, maxMessageBytes, submit, previous)
~~~

**Devuelve** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1752) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L43)

## inspectGenerationProjectArtifact

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationprojectartifact) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationprojectartifact) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationprojectartifact)

**Cuándo usarla**　Examina los materiales de proyecto referenciados en un intercambio de generación.

**Qué se obtiene**　Examina los materiales aportados para cotejarlos con las referencias del candidato o la solicitud.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Inspeccione el descriptor de ProjectArtifact desde la presentación o la publicación del candidato.

~~~js
await inspectGenerationProjectArtifact(descriptor, source, limits)
~~~

**Devuelve** `Promise<GenerationProjectArtifactInspection>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L29) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationStatusReply

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationstatusreply) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationstatusreply) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationstatusreply)

**Cuándo usarla**　Responde a una consulta de estado o cancelación de un trabajo de generación.

**Qué se obtiene**　El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de una respuesta de encuesta a su solicitud real y el rescatado completo.

~~~js
inspectGenerationStatusReply(statusRequest, reply, maxMessageBytes, submit, previous)
~~~

**Devuelve** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1832) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L97)

## inspectGenerationSubmission

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationsubmission) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationsubmission) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationsubmission)

**Cuándo usarla**　Comprueba qué materiales referencia una solicitud de generación enviada.

**Qué se obtiene**　Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de la presentación aceptada, rejuvenecida o rechazada a la presentación exacta.

~~~js
inspectGenerationSubmission(message, maxMessageBytes, submit)
~~~

**Devuelve** `Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1718) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L23)

## inspectGenerationSubmitBinding

[EN](../../../../en/sdk/reference/javascript/generation.md#inspectgenerationsubmitbinding) · [JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationsubmitbinding) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationsubmitbinding)

**Cuándo usarla**　Comprueba qué materiales referencia una solicitud de generación enviada.

**Qué se obtiene**　Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Véase los bajos de envío congelados y el proyecto de solicitud obtenido independientemente.

~~~js
await inspectGenerationSubmitBinding(message, maxMessageBytes, maxRequestBytes, projectSource, limits, requestPath)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OstfpInspection<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindin...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L65) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L118)

## materializeBassCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#materializebasscandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#materializebasscandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#materializebasscandidate)

**Cuándo usarla**　Verificar el candidato de bajo y crear un Core separado.

**Qué se obtiene**　Verifica el Score original y la selección y devuelve un Core con notas añadidas solo en el clip objetivo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Verifica el candidato y devuelve un Core separado con las notas insertadas en el clip seleccionado.

~~~js
await materializeBassCandidate(source, request, candidate, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: BassCandidate; }>>`

[Declaración](../../../../../../sdk/typescript/src/bass-generation.ts#L92) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-bass.mjs#L17)

## materializeHarmonyCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#materializeharmonycandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#materializeharmonycandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#materializeharmonycandidate)

**Cuándo usarla**　Comprobar el candidato frente al Core original y preparar un Core para revisar.

**Qué se obtiene**　Comprueba el alcance, el candidato y los bytes para obtener un Core con solo la lista de acordes ampliada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Verifica el candidato contra el Core original autorizado y devuelve un Core para revisión.

~~~js
await materializeHarmonyCandidate(source, request, candidate, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: HarmonyCandidate; }>>`

[Declaración](../../../../../../sdk/typescript/src/music-generation.ts#L251) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Ejemplo de uso](../../../../../../examples/sdk/local-harmony-provider.mjs#L66)

## materializeMelodyCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#materializemelodycandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#materializemelodycandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#materializemelodycandidate)

**Cuándo usarla**　Quiero verificar una melodía y preparar un Core para revisión.

**Qué se obtiene**　Verifica la fuente, el ámbito y el candidato, y devuelve un Core con notas añadidas solo al clip seleccionado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Vuelve a comprobar el candidato y devuelve un Core con las notas añadidas en el ámbito seleccionado.

~~~js
await materializeMelodyCandidate(source, request, candidate, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: MelodyCandidate; }>>`

[Declaración](../../../../../../sdk/typescript/src/melody-generation.ts#L259) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-melody.mjs#L32)

## materializePhraseCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#materializephrasecandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#materializephrasecandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#materializephrasecandidate)

**Cuándo usarla**　Aplicar tres partes revisadas al Score en una sola edición.

**Qué se obtiene**　Verifica las tres partes con los mismos bytes originales y recibe otro Core con notas en los tres clips.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Verifica los tres candidatos contra el Core original y devuelve un Core combinado.

~~~js
await materializePhraseCandidate(source, request, candidate, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/phrase-generation.ts#L79) · [Contrato de la operación](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Ejemplo de uso](../../../../../../examples/sdk/offline-phrase-sequence.mjs#L23)

## materializeRhythmCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#materializerhythmcandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#materializerhythmcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#materializerhythmcandidate)

**Cuándo usarla**　Verificar el ritmo candidato y aplicarlo al clip seleccionado.

**Qué se obtiene**　Verifica el Core original y recibe otro Core con notas de ranura añadidas solo al clip elegido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Verifica el candidato de ritmo y devuelve un Core separado con el clip seleccionado editado.

~~~js
await materializeRhythmCandidate(source, request, candidate, maxByteLength)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: RhythmCandidate; }>>`

[Declaración](../../../../../../sdk/typescript/src/rhythm-generation.ts#L153) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-rhythm.mjs#L19)

## projectOstfpMusicalSnapshot

[EN](../../../../en/sdk/reference/javascript/generation.md#projectostfpmusicalsnapshot) · [JA](../../../../ja/sdk/reference/javascript/generation.md#projectostfpmusicalsnapshot) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#projectostfpmusicalsnapshot)

**Cuándo usarla**　Envía a una IA el estado musical de la producción actual.

**Qué se obtiene**　Obtén una instantánea basada en la partitura, la expresión activa y el DSP. Para transferir todo el proyecto, usa el inventario completo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Proyecto de un 5.4 OSTFP fijo a un puntuación independiente sin historia y sus dependencias musicales.

~~~js
await projectOstfpMusicalSnapshot(source, limits)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; snapshot: OstfpInspection<"5.4.0">; omittedMemberPaths: readonly string[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/musical-snapshot.ts#L28) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../examples/sdk/musical_snapshot.mjs#L6)

## readDraftAdoption

[EN](../../../../en/sdk/reference/javascript/generation.md#readdraftadoption) · [JA](../../../../ja/sdk/reference/javascript/generation.md#readdraftadoption) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#readdraftadoption)

**Cuándo usarla**　Sigue la adopción de un candidato generado desde el estado inicial.

**Qué se obtiene**　Crea un punto de control de adopción y lee después el estado guardado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~js
await readDraftAdoption(storage, namespace, maxBytes)
~~~

**Devuelve** `Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L32) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L59)

## readGenerationProviderSubmission

[EN](../../../../en/sdk/reference/javascript/generation.md#readgenerationprovidersubmission) · [JA](../../../../ja/sdk/reference/javascript/generation.md#readgenerationprovidersubmission) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#readgenerationprovidersubmission)

**Cuándo usarla**　Recuperar la respuesta perdida después de que el proveedor aceptara la solicitud de generación.

**Qué se obtiene**　Leer el trabajo guardado que coincide con el solicitante autenticado y los bytes exactos de Submit para recuperar la respuesta sin iniciar otro trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Recupera un Submission conservado para el solicitante autenticado, sin escribir ni crear un trabajo.

~~~js
await readGenerationProviderSubmission(storage, storageKey, serviceNamespace, requester, originalSubmit, responseMessageId, maxBytes, maxMessageBytes, limits, authorize)
~~~

**Devuelve** `Promise<ByteSequence | undefined>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2393) · [Contrato de la operación](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L66)

## respondGenerationProviderJob

[EN](../../../../en/sdk/reference/javascript/generation.md#respondgenerationproviderjob) · [JA](../../../../ja/sdk/reference/javascript/generation.md#respondgenerationproviderjob) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#respondgenerationproviderjob)

**Cuándo usarla**　Responde a una consulta de estado o cancelación de un trabajo de generación.

**Qué se obtiene**　El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Responde a una solicitud de control de trabajo utilizando el alcance de la solicitud del anfitrión autenticado.

~~~js
await respondGenerationProviderJob(storage, storageKey, expectedRevision, serviceNamespace, requester, message, responseMessageId, allowCancel, maxBytes, maxMessageBytes, limits)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2295) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L75)

## restoreGenerationProviderCheckpoint

[EN](../../../../en/sdk/reference/javascript/generation.md#restoregenerationprovidercheckpoint) · [JA](../../../../ja/sdk/reference/javascript/generation.md#restoregenerationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#restoregenerationprovidercheckpoint)

**Cuándo usarla**　Reanuda un servicio de generación tras una interrupción.

**Qué se obtiene**　Guarda un punto de control y restaura los registros del servicio al reiniciar.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Restaurar y recuperar los mensajes y archivos originales en un punto de verificación del proveedor conjunto.

~~~js
await restoreGenerationProviderCheckpoint(serviceNamespace, source, maxBytes, maxMessageBytes, limits)
~~~

**Devuelve** `Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2104) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai.mjs#L108)

## saveGenerationProviderCheckpoint

[EN](../../../../en/sdk/reference/javascript/generation.md#savegenerationprovidercheckpoint) · [JA](../../../../ja/sdk/reference/javascript/generation.md#savegenerationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#savegenerationprovidercheckpoint)

**Cuándo usarla**　Reanuda un servicio de generación tras una interrupción.

**Qué se obtiene**　Guarda un punto de control y restaura los registros del servicio al reiniciar.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Validar y publicar de forma atómica un punto de verificación completo del proveedor a través del almacenamiento revisado.

~~~js
await saveGenerationProviderCheckpoint(storage, storageKey, expectedRevision, ledger, jobs, maxBytes, maxMessageBytes, limits)
~~~

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2146) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai.mjs#L111)

## validateBaselineActiveGenerationContext

[EN](../../../../en/sdk/reference/javascript/generation.md#validatebaselineactivegenerationcontext) · [JA](../../../../ja/sdk/reference/javascript/generation.md#validatebaselineactivegenerationcontext) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#validatebaselineactivegenerationcontext)

**Cuándo usarla**　Comprueba que el Context de generación guardado sigue correspondiendo a la canción.

**Qué se obtiene**　Consulta el resultado de la comprobación del Context activo y la ubicación de los problemas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Validar el contexto activo seleccionado sin requerir una solicitud de intercambio.

~~~js
await validateBaselineActiveGenerationContext(source, limits, snapshotLimits)
~~~

**Devuelve** `Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L335) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2439)

## validateGenerationCandidate

[EN](../../../../en/sdk/reference/javascript/generation.md#validategenerationcandidate) · [JA](../../../../ja/sdk/reference/javascript/generation.md#validategenerationcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#validategenerationcandidate)

**Cuándo usarla**　Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo.

**Qué se obtiene**　Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Informar los diagnósticos locales de un candidato inspeccionado mientras conserva sus pruebas originales.

~~~js
validateGenerationCandidate(binding)
~~~

**Devuelve** `readonly GenerationCandidateDiagnostic[]`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1859) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L41)

## verifyDraftCandidateRenderReplacement

[EN](../../../../en/sdk/reference/javascript/generation.md#verifydraftcandidaterenderreplacement) · [JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftcandidaterenderreplacement) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftcandidaterenderreplacement)

**Cuándo usarla**　Revisa el impacto de sustituir un render antes de aceptar la propuesta.

**Qué se obtiene**　Coteja las dependencias compatibles y las diferencias del paquete, incluido el audio guardado que se inspecciona.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Verifique los vínculos de Render de reemplazo suministrados independientemente sin admitir a un candidato nota-solo.

~~~js
await verifyDraftCandidateRenderReplacement(source, sourceLimits, candidate, candidateLimits, proposedScore, previousRenderId, replacementRenderId)
~~~

**Devuelve** `Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L386) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2959)

## verifyDraftGenerationNoteScope

[EN](../../../../en/sdk/reference/javascript/generation.md#verifydraftgenerationnotescope) · [JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftgenerationnotescope) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftgenerationnotescope)

**Cuándo usarla**　Comprueba que un arreglo candidato afecte solo al pasaje permitido.

**Qué se obtiene**　Examina intervalos de notas o diferencias del paquete para decidir si aceptas el candidato.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verificar el resultado-sólo notar las diferencias después de vincular el resultado a los artefactos exactos.

~~~js
await verifyDraftGenerationNoteScope(base, output, limits, request, outcome, maxDocumentBytes)
~~~

**Devuelve** `Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L188) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4583)

## verifyDraftGenerationOutcome

[EN](../../../../en/sdk/reference/javascript/generation.md#verifydraftgenerationoutcome) · [JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftgenerationoutcome) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftgenerationoutcome)

**Cuándo usarla**　Registra qué candidato devolvió una solicitud de generación.

**Qué se obtiene**　Crea un Outcome o verifícalo con la solicitud y los materiales candidatos aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verificar el resultado recibido sin solicitar o adoptar al candidato.

~~~js
await verifyDraftGenerationOutcome(base, output, limits, request, outcome, maxDocumentBytes)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L148) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4568)

## verifyDraftGenerationPackageScope

[EN](../../../../en/sdk/reference/javascript/generation.md#verifydraftgenerationpackagescope) · [JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftgenerationpackagescope) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftgenerationpackagescope)

**Cuándo usarla**　Comprueba que un arreglo candidato afecte solo al pasaje permitido.

**Qué se obtiene**　Examina intervalos de notas o diferencias del paquete para decidir si aceptas el candidato.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verifique el delta del paquete limitado, incluyendo las actualizaciones exactas de la digestión dependiente.

~~~js
await verifyDraftGenerationPackageScope(base, output, limits, request, outcome, maxDocumentBytes)
~~~

**Devuelve** `Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L236) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4169)

## verifyDraftGenerationRequest

[EN](../../../../en/sdk/reference/javascript/generation.md#verifydraftgenerationrequest) · [JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftgenerationrequest) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftgenerationrequest)

**Cuándo usarla**　Solicita generación para una canción y verifica su origen al recibirla.

**Qué se obtiene**　Crea una Request o comprueba su correspondencia con el Context y el ZIP aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verificar una solicitud de generación externa con el contexto suministrado y ZIP.

~~~js
await verifyDraftGenerationRequest(source, limits, context, request, maxDocumentBytes)
~~~

**Devuelve** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpInspection<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L90) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/generation_from_history.mjs#L43)

## verifyDraftRenderReplacementPackageScope

[EN](../../../../en/sdk/reference/javascript/generation.md#verifydraftrenderreplacementpackagescope) · [JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftrenderreplacementpackagescope) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftrenderreplacementpackagescope)

**Cuándo usarla**　Revisa el impacto de sustituir un render antes de aceptar la propuesta.

**Qué se obtiene**　Coteja las dependencias compatibles y las diferencias del paquete, incluido el audio guardado que se inspecciona.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Verifique un único delta del paquete Render de reemplazo y el resultado exacto de la generación vinculada.

~~~js
await verifyDraftRenderReplacementPackageScope(base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)
~~~

**Devuelve** `Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L424) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2984)

## verifyGenerationRequestMember

[EN](../../../../en/sdk/reference/javascript/generation.md#verifygenerationrequestmember) · [JA](../../../../ja/sdk/reference/javascript/generation.md#verifygenerationrequestmember) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifygenerationrequestmember)

**Cuándo usarla**　Compara una solicitud recibida por separado con la guardada en el paquete.

**Qué se obtiene**　Coteja los bytes de Request en la ruta de miembro indicada expresamente.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Corroborate los bajetas de solicitud exactos en un camino de miembro del paquete seleccionado por el llamador.

~~~js
await verifyGenerationRequestMember(artifact, path, requestSha256, requestByteLength)
~~~

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L53) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
