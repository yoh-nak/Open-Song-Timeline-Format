<a id="typescript--track-generation-inputs-candidates-and-adoption"></a>
# TypeScript · Seguir las entradas, propuestas y adopciones de una generación

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/generation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/generation.md) [![Español](../../../../../images/nav/lang-es.svg)](generation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/generation.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/typescript/generation.md)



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
| [BassCandidate](#basscandidate) | Previsualizar la posición y altura del bajo antes de aplicar el candidato | Consulta el inicio y la duración en ticks del clip y la altura MIDI. |
| [BassGeneratedNote](#bassgeneratednote) | Previsualizar la posición y altura del bajo antes de aplicar el candidato | Consulta el inicio y la duración en ticks del clip y la altura MIDI. |
| [BassGenerationContext](#bassgenerationcontext) | Proporcionar al proveedor externo las alturas de bajo permitidas | Obtén la identidad del Score original, la fundamental y quinta, el compás, la posición del clip y PPQ. |
| [BassGenerationRequest](#bassgenerationrequest) | Especificar la posición y la fundamental del bajo | Indica la pista existente, el clip vacío, el inicio del compás y la fundamental MIDI. |
| [BassProvider](#bassprovider) | Elegir las tres notas de bajo con un generador externo | Identifica el generador y devuelve el índice de fundamental o quinta en cada posición. |
| [BassProviderResult](#bassproviderresult) | Elegir las tres notas de bajo con un generador externo | Identifica el generador y devuelve el índice de fundamental o quinta en cada posición. |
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
| [DraftGenerationArtifacts](#draftgenerationartifacts) | Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo. | Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados. |
| [DraftGenerationInput](#draftgenerationinput) | Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación. | Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada. |
| [generateBass](#generatebass) | Proponer un compás de bajo en el clip seleccionado | Recibe una blanca y dos negras a partir de la fundamental indicada y la quinta escrita. |
| [generateHarmony](#generateharmony) | Proponer una progresión sin conexión para cuatro compases vacíos | Obtén cuatro acordes en una tonalidad mayor explícita. Un proveedor externo usa la misma representación Core. |
| [generateMelody](#generatemelody) | Quiero proponer un compás de melodía en un clip vacío existente | Recibe cuatro negras a partir del acorde y registro elegidos. |
| [generatePhrase](#generatephrase) | Proponer tres partes juntas en un compás | Recibe candidatos de melodía, bajo y ritmo vinculados al mismo Core original. |
| [generateRhythm](#generaterhythm) | Generar un compás de ritmo para el kit seleccionado | Indica las ranuras de bombo, caja y charles y recibe notas candidatas. |
| [GenerationCandidateDiagnostic](#generationcandidatediagnostic) | Muestra al usuario un fallo de generación o un problema del candidato. | Lee los diagnósticos de la notificación o del candidato y muéstralos junto al trabajo o candidato correspondiente. |
| [GenerationProjectArtifactInspection](#generationprojectartifactinspection) | Examina los materiales de proyecto referenciados en un intercambio de generación. | Examina los materiales aportados para cotejarlos con las referencias del candidato o la solicitud. |
| [GenerationProviderJob](#generationproviderjob) | Sigue un trabajo de generación desde un cliente o servicio. | Conserva la asociación entre solicitudes y trabajos al procesar estados y respuestas. |
| [GenerationSubmissionLedger](#generationsubmissionledger) | Gestiona una solicitud de generación reenviada. | Usa el historial de recepción y la decisión registrada para relacionar el envío con uno anterior. |
| [HarmonyCandidate](#harmonycandidate) | Revisar los acordes antes de modificar la canción | Obtén los acordes propuestos para el Core original y la petición. |
| [HarmonyGeneratedChord](#harmonygeneratedchord) | Mostrar los nombres y posiciones donde se guardarán los acordes | Lee ID, inicio, duración, fundamental e intervalos en formato Core. |
| [HarmonyGenerationContext](#harmonygenerationcontext) | Permite al Provider comprobar la tonalidad, el compás, las posiciones de compás y la cadencia solicitados. | Proporciona la identidad de los bytes originales, la tonalidad, PPQ, el intervalo, el compás fijo, la cadencia y la semilla. Distingue 3/4 de 6/8 cuando sus compases tienen la misma duración. |
| [HarmonyGenerationRequest](#harmonygenerationrequest) | Indicar la tonalidad, el inicio, los rangos protegidos y el final | Pide un candidato de cuatro compases en modo mayor, menor natural o menor armónico. Elige una progresión repetible con una semilla. |
| [HarmonyProvider](#harmonyprovider) | Usar un motor de reglas o un proveedor externo en el mismo flujo | Sustituye la función que devuelve cuatro grados a partir de una entrada común. |
| [HarmonyProviderResult](#harmonyproviderresult) | Identificar el motor y los grados propuestos | Indica ID, versión y cuatro grados en orden de compás. |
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
| [MelodyCandidate](#melodycandidate) | Quiero ver el tiempo y la altura de la melodía antes de aplicarla | Revisa notas propuestas con ticks locales del clip y alturas MIDI. |
| [MelodyGeneratedNote](#melodygeneratednote) | Quiero ver el tiempo y la altura de la melodía antes de aplicarla | Revisa notas propuestas con ticks locales del clip y alturas MIDI. |
| [MelodyGenerationContext](#melodygenerationcontext) | Quiero que el proveedor vea la identidad de origen y las alturas permitidas | Recibe la posición, tres alturas permitidas, PPQ y la identidad del Core. |
| [MelodyGenerationRequest](#melodygenerationrequest) | Quiero indicar el clip, la posición y el registro de la melodía | Pasa pista, clip, compás, fundamental MIDI, velocidad opcional y rangos protegidos. |
| [MelodyProvider](#melodyprovider) | Quiero que un proveedor propio elija cuatro notas del compás | Devuelve cuatro índices de alturas permitidas y la identidad del generador. |
| [MelodyProviderResult](#melodyproviderresult) | Quiero que un proveedor propio elija cuatro notas del compás | Devuelve cuatro índices de alturas permitidas y la identidad del generador. |
| [PhraseCandidate](#phrasecandidate) | Comparar las tres propuestas antes de aplicarlas | Consulta la identidad del Core original y el candidato de cada parte. |
| [PhraseGenerationRequest](#phrasegenerationrequest) | Elegir los tres destinos de generación en el mismo compás | Combina las solicitudes de melodía, bajo y ritmo en pistas distintas. |
| [PhraseProviders](#phraseproviders) | Cambiar el generador de una sola parte | Proporciona un proveedor para la parte elegida y usa los integrados para las demás. |
| [projectOstfpMusicalSnapshot](#projectostfpmusicalsnapshot) | Envía a una IA el estado musical de la producción actual. | Obtén una instantánea basada en la partitura, la expresión activa y el DSP. Para transferir todo el proyecto, usa el inventario completo. |
| [readDraftAdoption](#readdraftadoption) | Sigue la adopción de un candidato generado desde el estado inicial. | Crea un punto de control de adopción y lee después el estado guardado. |
| [readGenerationProviderSubmission](#readgenerationprovidersubmission) | Recuperar la respuesta perdida después de que el proveedor aceptara la solicitud de generación. | Leer el trabajo guardado que coincide con el solicitante autenticado y los bytes exactos de Submit para recuperar la respuesta sin iniciar otro trabajo. |
| [respondGenerationProviderJob](#respondgenerationproviderjob) | Responde a una consulta de estado o cancelación de un trabajo de generación. | El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación. |
| [restoreGenerationProviderCheckpoint](#restoregenerationprovidercheckpoint) | Reanuda un servicio de generación tras una interrupción. | Guarda un punto de control y restaura los registros del servicio al reiniciar. |
| [RhythmCandidate](#rhythmcandidate) | Previsualizar la posición y las ranuras de batería antes de aplicar | Consulta el inicio, la duración y el Sound Slot ID del candidato. |
| [RhythmGeneratedNote](#rhythmgeneratednote) | Previsualizar la posición y las ranuras de batería antes de aplicar | Consulta el inicio, la duración y el Sound Slot ID del candidato. |
| [RhythmGenerationContext](#rhythmgenerationcontext) | Proporcionar a un proveedor externo el alcance y los sonidos | Proporciona la identidad del Score original, la posición, el kit y las ranuras autorizadas. |
| [RhythmGenerationRequest](#rhythmgenerationrequest) | Elegir el clip, compás, kit y ranuras de batería | Indica la pista, el clip, el kit, los tres Sound Slot ID y la posición inicial. |
| [RhythmHit](#rhythmhit) | Elegir los golpes del kit con otro generador | Devuelve la posición de corchea y el índice de ranura de cada golpe. |
| [RhythmProvider](#rhythmprovider) | Elegir los golpes del kit con otro generador | Devuelve la posición de corchea y el índice de ranura de cada golpe. |
| [RhythmProviderResult](#rhythmproviderresult) | Elegir los golpes del kit con otro generador | Devuelve la posición de corchea y el índice de ranura de cada golpe. |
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

[EN](../../../../en/sdk/reference/typescript/generation.md#adoptdraftdspfallbackreplacement) · [JA](../../../../ja/sdk/reference/typescript/generation.md#adoptdraftdspfallbackreplacement) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#adoptdraftdspfallbackreplacement)

**Cuándo usarla**　Adopta un candidato generado que utiliza un render de respaldo de DSP.

**Qué se obtiene**　Comprueba el recurso de respaldo y su vínculo antes de efectuar la adopción compatible.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

Atomicamente adoptará una sustitución de retroceso de DSP portátil verificada y registrará su recepción.

~~~typescript
adoptDraftDspFallbackReplacement(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, source: Uint8Array, expected: ArtifactIdentity, candidate: Uint8Array, limits: OstfpLimits, alternativeId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**Llamada** `await adoptDraftDspFallbackReplacement(storage, namespace, maxBytes, adoptionId, source, expected, candidate, limits, alternativeId)`

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L91) · [Contrato de la operación](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adoptDraftGenerationCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#adoptdraftgenerationcandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#adoptdraftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#adoptdraftgenerationcandidate)

**Cuándo usarla**　Incorpora al proyecto un candidato de generación ya revisado.

**Qué se obtiene**　Verifica las condiciones de adopción y obtén el estado resultante. Para solo inspeccionar el candidato, usa la validación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~typescript
adoptDraftGenerationCandidate(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**Llamada** `await adoptDraftGenerationCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes)`

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L60) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L52)

## adoptDraftRenderReplacementCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#adoptdraftrenderreplacementcandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#adoptdraftrenderreplacementcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#adoptdraftrenderreplacementcandidate)

**Cuándo usarla**　Sustituye un render antiguo por un candidato verificado.

**Qué se obtiene**　Obtén el estado de adopción del intercambio de render compatible.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Adopción explícita para un paquete con una sustitución de un solo Render verificada.

~~~typescript
adoptDraftRenderReplacementCandidate(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**Llamada** `await adoptDraftRenderReplacementCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)`

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L75) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1107)

## AiConnectionManager

[EN](../../../../en/sdk/reference/typescript/generation.md#aiconnectionmanager) · [JA](../../../../ja/sdk/reference/typescript/generation.md#aiconnectionmanager) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#aiconnectionmanager)

**Cuándo usarla**　Reutilizar una conexión de IA autorizada desde un DAW o plugin y consultar el mismo trabajo después de desconectarse.

**Qué se obtiene**　Verificar el llamador, el proveedor y el alcance para descartar respuestas tardías y evitar envíos duplicados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Extensiones de DAW](../../../../../OVERVIEW.es.md#daw-extensions)

La aplicación de confianza gestiona el ciclo de conexión de los adaptadores de IA. La red y las credenciales las gestiona la integración.

~~~typescript
AiConnectionManager
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `connect(grant: Grant, transport: Transport): string` | Registrar el proveedor autorizado y el alcance para obtener un ID de conexión asociado al llamador. Registra un permiso autorizado y negociado junto con un adaptador ya asociado al proveedor. |
| `disconnect(clientId: string, connectionId: string): void` | Revoca el permiso de inmediato. Los trabajos del proveedor pueden continuar. |
| `submit(clientId: string, connectionId: string, request: ApprovedRequest, recordAttempt?: (attempt: Attempt) => Promise<boolean>): Promise<Job>` | Enviar los datos aprobados y comprobar el estado del trabajo devuelto. Envía bytes inmutables cuya divulgación ya aprobó la aplicación. |
| `resume(clientId: string, connectionId: string, request: ApprovedRequest, retained: Attempt): Promise<Job>` | Recupera una solicitud registrada en una conexión recién autorizada mediante una consulta de solo lectura. |
| `status(clientId: string, connectionId: string, requestId: string): Promise<Job>` | Consultar la misma solicitud y el mismo trabajo del proveedor sin iniciar otra generación. Consulta un trabajo existente con autorización vigente para el mismo cliente, ruta y alcance. |
| `cancel(clientId: string, connectionId: string, requestId: string): Promise<Job>` | Pedir al proveedor que cancele y comprobar si confirmó la cancelación. Solicita la cancelación. Solo el estado cancelled del proveedor la confirma. |

[Declaración](../../../../../../sdk/typescript/src/ai-connection.ts#L33) · [Contrato de la operación](../../API_REFERENCE.md#manage-a-shared-ai-connection)

## attachBaselineGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#attachbaselinegenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#attachbaselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#attachbaselinegenerationcontext)

**Cuándo usarla**　Entrega el Context de generación 5.4 junto con el proyecto.

**Qué se obtiene**　Obtén un paquete con el Context indicado que otra aplicación pueda volver a leer.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Conexión de un contexto recientemente autorado y una snapshot independiente ZIP a un padre 5.4.

~~~typescript
attachBaselineGenerationContext(parentSource: Uint8Array, parentLimits: OstfpLimits, snapshotSource: Uint8Array, snapshotLimits: OstfpLimits, input: BaselineGenerationContextInput & { readonly documentPath: string; readonly snapshotPath: string; readonly assetId: string }): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OpenedOstfp<...>; }>>
~~~

**Llamada** `await attachBaselineGenerationContext(parentSource, parentLimits, snapshotSource, snapshotLimits, input)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OpenedOstfp<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L287) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3641)

## authorBaselineGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#authorbaselinegenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#authorbaselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#authorbaselinegenerationcontext)

**Cuándo usarla**　Identifica la canción de entrada para un servicio de generación 5.4.

**Qué se obtiene**　Crea un Context vinculado a la instantánea de canción indicada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Escribe un nuevo contexto de música generativa independiente para una snapshot musical cerrada de 5.4.

~~~typescript
authorBaselineGenerationContext(source: Uint8Array, limits: OstfpLimits, input: BaselineGenerationContextInput): Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>
~~~

**Llamada** `await authorBaselineGenerationContext(source, limits, input)`

**Devuelve** `Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L259) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3621)

## authorDraftGenerationCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#authordraftgenerationcandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#authordraftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#authordraftgenerationcandidate)

**Cuándo usarla**　Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo.

**Qué se obtiene**　Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Empaquete un resultado propuesto y verifica su alcance de nota antes de devolver al candidato.

~~~typescript
authorDraftGenerationCandidate(base: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, proposedScore: Uint8Array, input: { contextId: string; outcomeId: string; maxDocumentBytes: number; evidenceIds?: Partial<Record<PackageEvidenceRole, string>>; archiveExpressionReports?: readonly string[] }): Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>
~~~

**Llamada** `await authorDraftGenerationCandidate(base, limits, request, proposedScore, input)`

**Devuelve** `Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L520) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../examples/sdk/generation_from_history.mjs#L48)

## authorDraftGenerationOutcome

[EN](../../../../en/sdk/reference/typescript/generation.md#authordraftgenerationoutcome) · [JA](../../../../ja/sdk/reference/typescript/generation.md#authordraftgenerationoutcome) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#authordraftgenerationoutcome)

**Cuándo usarla**　Registra qué candidato devolvió una solicitud de generación.

**Qué se obtiene**　Crea un Outcome o verifícalo con la solicitud y los materiales candidatos aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Enlazar una solicitud verificada a un proyecto de producción y contexto distinto.

~~~typescript
authorDraftGenerationOutcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, maxDocumentBytes: number, id: string): Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>
~~~

**Llamada** `await authorDraftGenerationOutcome(base, output, limits, request, maxDocumentBytes, id)`

**Devuelve** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L114) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L42)

## authorDraftGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#authordraftgenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/generation.md#authordraftgenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#authordraftgenerationrequest)

**Cuándo usarla**　Solicita generación para una canción y verifica su origen al recibirla.

**Qué se obtiene**　Crea una Request o comprueba su correspondencia con el Context y el ZIP aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Conexión de un solo intervalo de trayectoria y puntuación a los bajos de contexto exactos.

~~~typescript
authorDraftGenerationRequest(source: Uint8Array, limits: OstfpLimits, context: Uint8Array, maxDocumentBytes: number, input: DraftGenerationInput): Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>
~~~

**Llamada** `await authorDraftGenerationRequest(source, limits, context, maxDocumentBytes, input)`

**Devuelve** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L54) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L40)

## BassCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#basscandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#basscandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#basscandidate)

**Cuándo usarla**　Previsualizar la posición y altura del bajo antes de aplicar el candidato.

**Qué se obtiene**　Consulta el inicio y la duración en ticks del clip y la altura MIDI.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
BassCandidate
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `requestId: string` | — |
| `context: BassGenerationContext` | — |
| `provider: BassProviderResult` | — |
| `notes: readonly BassGeneratedNote[]` | — |

**Usado por** [generateBass](generation.md#generatebass) · [materializeBassCandidate](generation.md#materializebasscandidate)

[Declaración](../../../../../../sdk/typescript/src/bass-generation.ts#L35)

## BassGeneratedNote

[EN](../../../../en/sdk/reference/typescript/generation.md#bassgeneratednote) · [JA](../../../../ja/sdk/reference/typescript/generation.md#bassgeneratednote) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassgeneratednote)

**Cuándo usarla**　Previsualizar la posición y altura del bajo antes de aplicar el candidato.

**Qué se obtiene**　Consulta el inicio y la duración en ticks del clip y la altura MIDI.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Una nota con inicio y duración en ticks relativos al clip.

~~~typescript
type BassGeneratedNote = MelodyGeneratedNote
~~~

[Declaración](../../../../../../sdk/typescript/src/bass-generation.ts#L8)

## BassGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#bassgenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#bassgenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassgenerationcontext)

**Cuándo usarla**　Proporcionar al proveedor externo las alturas de bajo permitidas.

**Qué se obtiene**　Obtén la identidad del Score original, la fundamental y quinta, el compás, la posición del clip y PPQ.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
BassGenerationContext
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `bassPitches: readonly [number, number]` | Fundamental y quinta escrita en el registro de la fundamental solicitada. |
| `beatsPerBar?: 2 \| 3` | Dos pulsos de negra con puntillo en 6/8 o tres pulsos de negra en 3/4. Si se omite, se usan cuatro pulsos de negra. |
| `meter?: "6/8"` | — |
| `beatTicks?: number` | En 6/8, duración de una negra con puntillo en Source Ticks. En los demás casos se usa ppq. |

[Declaración](../../../../../../sdk/typescript/src/bass-generation.ts#L10)

## BassGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#bassgenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/generation.md#bassgenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassgenerationrequest)

**Cuándo usarla**　Especificar la posición y la fundamental del bajo.

**Qué se obtiene**　Indica la pista existente, el clip vacío, el inicio del compás y la fundamental MIDI.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
type BassGenerationRequest = MelodyGenerationRequest
~~~

**Usado por** [generateBass](generation.md#generatebass) · [materializeBassCandidate](generation.md#materializebasscandidate)

[Declaración](../../../../../../sdk/typescript/src/bass-generation.ts#L7)

## BassProvider

[EN](../../../../en/sdk/reference/typescript/generation.md#bassprovider) · [JA](../../../../ja/sdk/reference/typescript/generation.md#bassprovider) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassprovider)

**Cuándo usarla**　Elegir las tres notas de bajo con un generador externo.

**Qué se obtiene**　Identifica el generador y devuelve el índice de fundamental o quinta en cada posición.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
type BassProvider = (context: BassGenerationContext) => BassProviderResult | Promise<BassProviderResult>
~~~

**Usado por** [generateBass](generation.md#generatebass)

[Declaración](../../../../../../sdk/typescript/src/bass-generation.ts#L33)

## BassProviderResult

[EN](../../../../en/sdk/reference/typescript/generation.md#bassproviderresult) · [JA](../../../../ja/sdk/reference/typescript/generation.md#bassproviderresult) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassproviderresult)

**Cuándo usarla**　Elegir las tres notas de bajo con un generador externo.

**Qué se obtiene**　Identifica el generador y devuelve el índice de fundamental o quinta en cada posición.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
BassProviderResult
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `pitchIndices: readonly number[]` | Un índice en bassPitches por cada posición de nota. Los compases fijos de 3/4 y 6/8 usan dos posiciones. |

[Declaración](../../../../../../sdk/typescript/src/bass-generation.ts#L26)

## commitGenerationProviderCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#commitgenerationprovidercandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#commitgenerationprovidercandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#commitgenerationprovidercandidate)

**Cuándo usarla**　Registra el candidato en el trabajo antes de devolverlo desde el servicio.

**Qué se obtiene**　Obtén el resultado confirmado y entrega el candidato vinculado a su solicitud.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compromete a un candidato verificado y su siguiente estado de trabajo en curso como una revisión.

~~~typescript
commitGenerationProviderCandidate(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, jobId: string, publication: Uint8Array, resultProject: Uint8Array, stateMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>
~~~

**Llamada** `await commitGenerationProviderCandidate(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, publication, resultProject, stateMessageId, maxBytes, maxMessageBytes, limits)`

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2249) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L240)

## commitGenerationProviderJobState

[EN](../../../../en/sdk/reference/typescript/generation.md#commitgenerationproviderjobstate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#commitgenerationproviderjobstate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#commitgenerationproviderjobstate)

**Cuándo usarla**　Confirma avances o el estado terminal en un servicio de generación.

**Qué se obtiene**　Obtén la actualización confirmada para consultas posteriores.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Comprende una actualización de trabajadores confiables. Las banderas de publicación y cancelación utilizan sus operaciones dedicadas.

~~~typescript
commitGenerationProviderJobState(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, jobId: string, message: Uint8Array, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>
~~~

**Llamada** `await commitGenerationProviderJobState(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, message, maxBytes, maxMessageBytes, limits)`

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2356) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L266)

## commitGenerationProviderSubmit

[EN](../../../../en/sdk/reference/typescript/generation.md#commitgenerationprovidersubmit) · [JA](../../../../ja/sdk/reference/typescript/generation.md#commitgenerationprovidersubmit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#commitgenerationprovidersubmit)

**Cuándo usarla**　Registra una solicitud aceptada por el servicio de generación.

**Qué se obtiene**　Obtén el resultado de recepción confirmado para consultar después el trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compromete una presentación aprobada antes de exponer su aceptación o respuesta replicada.

~~~typescript
commitGenerationProviderSubmit(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string | undefined, serviceNamespace: string, requester: string, submit: InspectedSubmit, requestPath: string, proposedJobId: string, responseMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>
~~~

**Llamada** `await commitGenerationProviderSubmit(storage, storageKey, expectedRevision, serviceNamespace, requester, submit, requestPath, proposedJobId, responseMessageId, maxBytes, maxMessageBytes, limits)`

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2197) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L132)

## compareCandidateFrameDurationLimit

[EN](../../../../en/sdk/reference/typescript/generation.md#comparecandidateframedurationlimit) · [JA](../../../../ja/sdk/reference/typescript/generation.md#comparecandidateframedurationlimit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#comparecandidateframedurationlimit)

**Cuándo usarla**　Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.

**Qué se obtiene**　Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compare un rango en el reloj de marco propio de la fuente PCM vinculada con un límite de oferta literal.

~~~typescript
compareCandidateFrameDurationLimit(archive: Uint8Array, limits: OstfpLimits, offer: Uint8Array, maxDocumentBytes: number, selection: { assetId: string; startFrame: number; frameCount: number }): Promise<"within-limit" | "incompatible">
~~~

**Llamada** `await compareCandidateFrameDurationLimit(archive, limits, offer, maxDocumentBytes, selection)`

**Devuelve** `Promise<"within-limit" | "incompatible">`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1461) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L153)

## compareCandidateSourceDurationLimit

[EN](../../../../en/sdk/reference/typescript/generation.md#comparecandidatesourcedurationlimit) · [JA](../../../../ja/sdk/reference/typescript/generation.md#comparecandidatesourcedurationlimit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#comparecandidatesourcedurationlimit)

**Cuándo usarla**　Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.

**Qué se obtiene**　Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compare el rango de puntaje de fuente de un candidato con el límite de oferta decimal literal.

~~~typescript
compareCandidateSourceDurationLimit(score: Uint8Array, offer: Uint8Array, maxDocumentBytes: number, selection: { startTick: number; durationTicks: number }): "within-limit" | "incompatible"
~~~

**Llamada** `compareCandidateSourceDurationLimit(score, offer, maxDocumentBytes, selection)`

**Devuelve** `"within-limit" | "incompatible"`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1436) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L80)

## compareDraftVisitDurationLimit

[EN](../../../../en/sdk/reference/typescript/generation.md#comparedraftvisitdurationlimit) · [JA](../../../../ja/sdk/reference/typescript/generation.md#comparedraftvisitdurationlimit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#comparedraftvisitdurationlimit)

**Cuándo usarla**　Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.

**Qué se obtiene**　Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compare un proyecto de rango de visita final con el límite de duración decimal literal de una oferta.

~~~typescript
compareDraftVisitDurationLimit(score: Uint8Array, offer: Uint8Array, maxDocumentBytes: number, selection: { performancePlanId: string; visitId: string; startTick: number; durationTicks: number }): "within-limit" | "incompatible"
~~~

**Llamada** `compareDraftVisitDurationLimit(score, offer, maxDocumentBytes, selection)`

**Devuelve** `"within-limit" | "incompatible"`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1477) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L82)

## correlateGenerationCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#correlategenerationcandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#correlategenerationcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#correlategenerationcandidate)

**Cuándo usarla**　Comprueba que un arreglo candidato procede del trabajo esperado.

**Qué se obtiene**　Compara la identidad del candidato con la solicitud y el trabajo originales.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Corroborate entrega contra un trabajo retenido sin inventar un snapshot perdido.

~~~typescript
correlateGenerationCandidate(candidate: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>, job: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>, prior?: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>): Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...
~~~

**Llamada** `correlateGenerationCandidate(candidate, job, prior)`

**Devuelve** `Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1952) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L42)

## correlateGenerationOffer

[EN](../../../../en/sdk/reference/typescript/generation.md#correlategenerationoffer) · [JA](../../../../ja/sdk/reference/typescript/generation.md#correlategenerationoffer) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#correlategenerationoffer)

**Cuándo usarla**　Coteja las condiciones ofrecidas por un servicio con una solicitud.

**Qué se obtiene**　Usa el resultado de la comparación de capacidades para elegir el destino.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Corroborate la capacidad exata seleccionada y una oferta contra las pruebas de descubrimiento.

~~~typescript
correlateGenerationOffer(discovery: ReturnType<typeof inspectGenerationCapabilities>, submit: InspectedSubmit): Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>
~~~

**Llamada** `correlateGenerationOffer(discovery, submit)`

**Devuelve** `Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1333) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L33)

## createGenerationExchangeAiAdapter

[EN](../../../../en/sdk/reference/typescript/generation.md#creategenerationexchangeaiadapter) · [JA](../../../../ja/sdk/reference/typescript/generation.md#creategenerationexchangeaiadapter) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#creategenerationexchangeaiadapter)

**Cuándo usarla**　Enviar una solicitud de Generation Exchange aprobada mediante una conexión de IA compartida.

**Qué se obtiene**　Crear un adaptador que envíe un Submit fijo y compruebe el estado y la cancelación de la misma solicitud.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Extensiones de DAW](../../../../../OVERVIEW.es.md#daw-extensions)

Asocia un Submit fijo y autorizado de Generation Exchange 1.1 con un adaptador de conexión de IA.

~~~typescript
createGenerationExchangeAiAdapter(binding: Binding, scopeId: string, maxMessageBytes: number, exchange: (message: ByteSequence) => Promise<ByteSequence>, nextMessageId: () => string, recoverSubmission?: (original: ByteSequence) => Promise<ByteSequence | undefined>): Transport
~~~

**Llamada** `createGenerationExchangeAiAdapter(binding, scopeId, maxMessageBytes, exchange, nextMessageId, recoverSubmission)`

**Devuelve** `Transport`

[Declaración](../../../../../../sdk/typescript/src/generation-ai-adapter.ts#L16) · [Contrato de la operación](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L142)

## DraftCandidateReportReissueError

[EN](../../../../en/sdk/reference/typescript/generation.md#draftcandidatereportreissueerror) · [JA](../../../../ja/sdk/reference/typescript/generation.md#draftcandidatereportreissueerror) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#draftcandidatereportreissueerror)

**Cuándo usarla**　Averigua por qué no se puede reemitir el informe del candidato de sustitución.

**Qué se obtiene**　Distingue en el cliente los errores que impidieron la reemisión.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~typescript
DraftCandidateReportReissueError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `documentPath: string` | — |
| `fields: readonly string[]` | — |
| `constructor(documentPath: string, fields: readonly string[]): DraftCandidateReportReissueError` | — |

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L507) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## DraftGenerationArtifacts

[EN](../../../../en/sdk/reference/typescript/generation.md#draftgenerationartifacts) · [JA](../../../../ja/sdk/reference/typescript/generation.md#draftgenerationartifacts) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#draftgenerationartifacts)

**Cuándo usarla**　Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo.

**Qué se obtiene**　Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~typescript
DraftGenerationArtifacts
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `project: Uint8Array` | — |
| `context: Uint8Array` | — |

**Usado por** [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) · [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) · [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome) · [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope)

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L109)

## DraftGenerationInput

[EN](../../../../en/sdk/reference/typescript/generation.md#draftgenerationinput) · [JA](../../../../ja/sdk/reference/typescript/generation.md#draftgenerationinput) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#draftgenerationinput)

**Cuándo usarla**　Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación.

**Qué se obtiene**　Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~typescript
DraftGenerationInput
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `trackId: string` | — |
| `startTick: number` | — |
| `durationTicks: number` | — |
| `instruction: string` | — |

**Usado por** [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest) · [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest)

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L11)

## generateBass

[EN](../../../../en/sdk/reference/typescript/generation.md#generatebass) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generatebass) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generatebass)

**Cuándo usarla**　Proponer un compás de bajo en el clip seleccionado.

**Qué se obtiene**　Recibe una blanca y dos negras a partir de la fundamental indicada y la quinta escrita.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Propone un patrón de tónica y quinta para un Bass Clip vacío en compás de 3/4, 4/4 o 6/8.

~~~typescript
generateBass(source: Uint8Array, request: BassGenerationRequest, maxByteLength: number, provider?: BassProvider): Promise<BassCandidate>
~~~

**Llamada** `await generateBass(source, request, maxByteLength, provider)`

**Devuelve** `Promise<BassCandidate>`

[Declaración](../../../../../../sdk/typescript/src/bass-generation.ts#L79) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-bass.mjs#L18)

## generateHarmony

[EN](../../../../en/sdk/reference/typescript/generation.md#generateharmony) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generateharmony) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generateharmony)

**Cuándo usarla**　Proponer una progresión sin conexión para cuatro compases vacíos.

**Qué se obtiene**　Obtén cuatro acordes en una tonalidad mayor explícita. Un proveedor externo usa la misma representación Core.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Propón cuatro acordes desde un Core independiente con la receta local o un proveedor inyectado.

~~~typescript
generateHarmony(source: Uint8Array, request: HarmonyGenerationRequest, maxByteLength: number, provider?: HarmonyProvider): Promise<HarmonyCandidate>
~~~

**Llamada** `await generateHarmony(source, request, maxByteLength, provider)`

**Devuelve** `Promise<HarmonyCandidate>`

[Declaración](../../../../../../sdk/typescript/src/music-generation.ts#L238) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.mjs#L114)

## generateMelody

[EN](../../../../en/sdk/reference/typescript/generation.md#generatemelody) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generatemelody) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generatemelody)

**Cuándo usarla**　Quiero proponer un compás de melodía en un clip vacío existente.

**Qué se obtiene**　Recibe cuatro negras a partir del acorde y registro elegidos.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Propone un Note por pulso en un Clip melódico existente y vacío, en compás de 3/4, 4/4 o 6/8.

~~~typescript
generateMelody(source: Uint8Array, request: MelodyGenerationRequest, maxByteLength: number, provider?: MelodyProvider): Promise<MelodyCandidate>
~~~

**Llamada** `await generateMelody(source, request, maxByteLength, provider)`

**Devuelve** `Promise<MelodyCandidate>`

[Declaración](../../../../../../sdk/typescript/src/melody-generation.ts#L250) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-melody.mjs#L20)

## generatePhrase

[EN](../../../../en/sdk/reference/typescript/generation.md#generatephrase) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generatephrase) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generatephrase)

**Cuándo usarla**　Proponer tres partes juntas en un compás.

**Qué se obtiene**　Recibe candidatos de melodía, bajo y ritmo vinculados al mismo Core original.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Genera candidatos de melodía, bajo y ritmo en el mismo compás escrito.

~~~typescript
generatePhrase(source: Uint8Array, request: PhraseGenerationRequest, maxByteLength: number, providers?: PhraseProviders): Promise<PhraseCandidate>
~~~

**Llamada** `await generatePhrase(source, request, maxByteLength, providers)`

**Devuelve** `Promise<PhraseCandidate>`

[Declaración](../../../../../../sdk/typescript/src/phrase-generation.ts#L62) · [Contrato de la operación](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.mjs#L158)

## generateRhythm

[EN](../../../../en/sdk/reference/typescript/generation.md#generaterhythm) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generaterhythm) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generaterhythm)

**Cuándo usarla**　Generar un compás de ritmo para el kit seleccionado.

**Qué se obtiene**　Indica las ranuras de bombo, caja y charles y recibe notas candidatas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Propone un compás de ritmo para tres ranuras explícitas del kit.

~~~typescript
generateRhythm(source: Uint8Array, request: RhythmGenerationRequest, maxByteLength: number, provider?: RhythmProvider): Promise<RhythmCandidate>
~~~

**Llamada** `await generateRhythm(source, request, maxByteLength, provider)`

**Devuelve** `Promise<RhythmCandidate>`

[Declaración](../../../../../../sdk/typescript/src/rhythm-generation.ts#L134) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-rhythm.mjs#L22)

## GenerationCandidateDiagnostic

[EN](../../../../en/sdk/reference/typescript/generation.md#generationcandidatediagnostic) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generationcandidatediagnostic) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generationcandidatediagnostic)

**Cuándo usarla**　Muestra al usuario un fallo de generación o un problema del candidato.

**Qué se obtiene**　Lee los diagnósticos de la notificación o del candidato y muéstralos junto al trabajo o candidato correspondiente.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~typescript
GenerationCandidateDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `code: "missing-required-output" \| "context-projection" \| "resource-binding" \| "output-selection" \| "output-coverage" \| "audio-dependency" \| "score-dependency"` | — |
| `severity: "error" \| "warning"` | — |
| `status: string` | — |
| `outputId?: unknown` | — |
| `requirementId?: unknown` | — |
| `pointer?: string` | — |
| `evidenceIndex?: number` | — |

**Usado por** [validateGenerationCandidate](generation.md#validategenerationcandidate)

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1097)

## GenerationProjectArtifactInspection

[EN](../../../../en/sdk/reference/typescript/generation.md#generationprojectartifactinspection) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generationprojectartifactinspection) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generationprojectartifactinspection)

**Cuándo usarla**　Examina los materiales de proyecto referenciados en un intercambio de generación.

**Qué se obtiene**　Examina los materiales aportados para cotejarlos con las referencias del candidato o la solicitud.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~typescript
GenerationProjectArtifactInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `archiveIdentity: Readonly<ArtifactIdentity>` | — |
| `project: OstfpInspection` | — |

**Usado por** [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact) · [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) · [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember)

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L23)

## GenerationProviderJob

[EN](../../../../en/sdk/reference/typescript/generation.md#generationproviderjob) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generationproviderjob) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generationproviderjob)

**Cuándo usarla**　Sigue un trabajo de generación desde un cliente o servicio.

**Qué se obtiene**　Conserva la asociación entre solicitudes y trabajos al procesar estados y respuestas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~typescript
GenerationProviderJob
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `requester: string` | — |
| `requestPath: string` | — |
| `submit: InspectedSubmit` | — |
| `history: GenerationHistory` | — |

**Usado por** [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2083)

## GenerationSubmissionLedger

[EN](../../../../en/sdk/reference/typescript/generation.md#generationsubmissionledger) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generationsubmissionledger) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generationsubmissionledger)

**Cuándo usarla**　Gestiona una solicitud de generación reenviada.

**Qué se obtiene**　Usa el historial de recepción y la decisión registrada para relacionar el envío con uno anterior.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Ladrador local para las presentaciones autorizadas aprobadas en un solo nombre de servicio duradero.

~~~typescript
GenerationSubmissionLedger
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `constructor(readonly serviceNamespace: string): GenerationSubmissionLedger` | — |
| `register(requester: string, submit: InspectedSubmit, newJobId: string): Readonly<{ disposition: "rejected"; code: "SERVICE_STATE_LOST"; }> \| Readonly<{ disposition: "rejected"; code: "IDEMPOTENCY_CONFLICT"; }> \| Readonly<{ disposition: "rejected"; code: "REQUEST_ID_CONFLICT"; }> \| Readonly<...> \| Readonly<...> \| Readonly<...>` | Registrar las solicitudes de producción de clientes certificados y determinar si recibe repetidamente o un nuevo empleo. Registrar una presentación aprobada. La identidad del solicitante es suministrada por el anfitrión autenticado. |
| `expire(jobId: string): void` | Se trata de un trabajo producido como terminado. |
| `markStateLost(): void` | Se registra en el registro de recepción la pérdida del estado de conservación del trabajo. |
| `activeJobIds(): readonly string[]` | En la lista de recibos se incluyen los ID de trabajo actuales. |
| `verifyAdvancesFrom(previous: GenerationSubmissionLedger): void` | Verificar si los cambios de la antigua contabilidad a la actual contabilidad se unen con el historial. |
| `verifyRetainedJob(requester: string, submit: InspectedSubmit, jobId: string): void` | Asegúrese de que el trabajo guardado se vincula correctamente con el cliente y el contenido presentado. |
| `checkpoint(maxBytes: number): ByteSequence` | Retire el registro actual como punto de verificación y conservarlo para reapertura. |
| `static restore(serviceNamespace: string, source: Uint8Array, maxBytes: number): GenerationSubmissionLedger` | Lea los puntos de verificación almacenados en el espacio de nombre especificado y vuelve a rastrear. |

**Usado por** [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) · [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1121) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## HarmonyCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonycandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#harmonycandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonycandidate)

**Cuándo usarla**　Revisar los acordes antes de modificar la canción.

**Qué se obtiene**　Obtén los acordes propuestos para el Core original y la petición.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
HarmonyCandidate
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `requestId: string` | — |
| `context: HarmonyGenerationContext` | — |
| `provider: HarmonyProviderResult` | — |
| `chords: readonly HarmonyGeneratedChord[]` | — |

**Usado por** [generateHarmony](generation.md#generateharmony) · [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) · [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate)

[Declaración](../../../../../../sdk/typescript/src/music-generation.ts#L56)

## HarmonyGeneratedChord

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonygeneratedchord) · [JA](../../../../ja/sdk/reference/typescript/generation.md#harmonygeneratedchord) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonygeneratedchord)

**Cuándo usarla**　Mostrar los nombres y posiciones donde se guardarán los acordes.

**Qué se obtiene**　Lee ID, inicio, duración, fundamental e intervalos en formato Core.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
HarmonyGeneratedChord
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `label: string` | — |
| `root: Pitch` | — |
| `intervals: readonly number[]` | — |

[Declaración](../../../../../../sdk/typescript/src/music-generation.ts#L47)

## HarmonyGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonygenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#harmonygenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonygenerationcontext)

**Cuándo usarla**　Permite al Provider comprobar la tonalidad, el compás, las posiciones de compás y la cadencia solicitados.

**Qué se obtiene**　Proporciona la identidad de los bytes originales, la tonalidad, PPQ, el intervalo, el compás fijo, la cadencia y la semilla. Distingue 3/4 de 6/8 cuando sus compases tienen la misma duración.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
HarmonyGenerationContext
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `key: string` | — |
| `ppq: number` | — |
| `startTick: number` | — |
| `ticksPerBar: number` | — |
| `meter?: "3/4" \| "4/4" \| "6/8"` | Compás de los cuatro compases seleccionados. Los candidatos anteriores pueden omitir este campo. |
| `mode?: HarmonyGenerationRequest["mode"]` | — |
| `ending?: HarmonyGenerationRequest["ending"]` | — |
| `seed?: number` | — |

[Declaración](../../../../../../sdk/typescript/src/music-generation.ts#L25)

## HarmonyGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonygenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/generation.md#harmonygenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonygenerationrequest)

**Cuándo usarla**　Indicar la tonalidad, el inicio, los rangos protegidos y el final.

**Qué se obtiene**　Pide un candidato de cuatro compases en modo mayor, menor natural o menor armónico. Elige una progresión repetible con una semilla.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
HarmonyGenerationRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `startTick: number` | — |
| `key: string` | Tónica con grafía explícita, como "C", "F#" o "Db". |
| `mode?: "major" \| "minor" \| "harmonic-minor"` | El valor predeterminado es mayor. Usa "minor" para la escala menor natural y "harmonic-minor" para elevar el séptimo grado. |
| `protectedRanges?: readonly Range[]` | — |
| `ending?: "tonic" \| "dominant" \| "plagal"` | Final opcional. tonic termina en la tónica, dominant en el quinto grado y plagal va de la subdominante a la tónica. |
| `seed?: number` | Semilla opcional de 32 bits sin signo para elegir la receta de forma determinista. |

**Usado por** [generateHarmony](generation.md#generateharmony) · [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) · [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate)

[Declaración](../../../../../../sdk/typescript/src/music-generation.ts#L11)

## HarmonyProvider

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonyprovider) · [JA](../../../../ja/sdk/reference/typescript/generation.md#harmonyprovider) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonyprovider)

**Cuándo usarla**　Usar un motor de reglas o un proveedor externo en el mismo flujo.

**Qué se obtiene**　Sustituye la función que devuelve cuatro grados a partir de una entrada común.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~typescript
type HarmonyProvider = (context: HarmonyGenerationContext) => HarmonyProviderResult | Promise<HarmonyProviderResult>
~~~

**Usado por** [generateHarmony](generation.md#generateharmony)

[Declaración](../../../../../../sdk/typescript/src/music-generation.ts#L45) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## HarmonyProviderResult

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonyproviderresult) · [JA](../../../../ja/sdk/reference/typescript/generation.md#harmonyproviderresult) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonyproviderresult)

**Cuándo usarla**　Identificar el motor y los grados propuestos.

**Qué se obtiene**　Indica ID, versión y cuatro grados en orden de compás.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~typescript
HarmonyProviderResult
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `degrees: readonly number[]` | Cuatro grados de tríadas diatónicas en orden de compás. |

[Declaración](../../../../../../sdk/typescript/src/music-generation.ts#L38)

## initializeDraftAdoption

[EN](../../../../en/sdk/reference/typescript/generation.md#initializedraftadoption) · [JA](../../../../ja/sdk/reference/typescript/generation.md#initializedraftadoption) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#initializedraftadoption)

**Cuándo usarla**　Sigue la adopción de un candidato generado desde el estado inicial.

**Qué se obtiene**　Crea un punto de control de adopción y lee después el estado guardado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~typescript
initializeDraftAdoption(storage: EfficientCheckpointStorage, namespace: string, project: Uint8Array, limits: OstfpLimits, maxBytes: number): Promise<EfficientCheckpointWrite>
~~~

**Llamada** `await initializeDraftAdoption(storage, namespace, project, limits, maxBytes)`

**Devuelve** `Promise<EfficientCheckpointWrite>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L54) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L50)

## inspectCandidateGenerationInput

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectcandidategenerationinput) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectcandidategenerationinput) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectcandidategenerationinput)

**Cuándo usarla**　Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación.

**Qué se obtiene**　Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Inspeccione el contexto de la generación del candidato activo y pin el paquete exacto examinado.

~~~typescript
inspectCandidateGenerationInput(source: Uint8Array, limits: OstfpLimits, contextId: string, expectedArchive?: ArtifactIdentity): Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpWithExternalAssets<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>
~~~

**Llamada** `await inspectCandidateGenerationInput(source, limits, contextId, expectedArchive)`

**Devuelve** `Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpWithExternalAssets<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L27) · [Contrato de la operación](../../API_REFERENCE.md#inspect-an-active-generation-input)

## inspectDraftCandidateRenderDependencies

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectdraftcandidaterenderdependencies) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectdraftcandidaterenderdependencies) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectdraftcandidaterenderdependencies)

**Cuándo usarla**　Comprueba de qué recursos y documentos depende un render candidato.

**Qué se obtiene**　Enumera las dependencias referenciadas para elegir qué aportar a la verificación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Inspector salvó dependencias de Render de un resultado propuesto sin empaquetar a un candidato.

~~~typescript
inspectDraftCandidateRenderDependencies(source: Uint8Array, limits: OstfpLimits, proposedScore: Uint8Array): Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>
~~~

**Llamada** `await inspectDraftCandidateRenderDependencies(source, limits, proposedScore)`

**Devuelve** `Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L358) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3293)

## inspectEditionGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#inspecteditiongenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspecteditiongenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspecteditiongenerationcontext)

**Cuándo usarla**　Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación.

**Qué se obtiene**　Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Véase el snapshot musical sin historia exacto declarado por un documento de generación de edición completa.

~~~typescript
inspectEditionGenerationContext(project: OstfpInspection<"6.0.0">, snapshotLimits: OstfpLimits): Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>
~~~

**Llamada** `await inspectEditionGenerationContext(project, snapshotLimits)`

**Devuelve** `Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L343) · [Contrato de la operación](../../API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspectGenerationCancellationReply

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationcancellationreply) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationcancellationreply) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationcancellationreply)

**Cuándo usarla**　Responde a una consulta de estado o cancelación de un trabajo de generación.

**Qué se obtiene**　El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de un reconocimiento de cancelación sin proyectar un resultado final.

~~~typescript
inspectGenerationCancellationReply(cancelRequest: Uint8Array, reply: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: ReturnType<typeof jobSnapshot>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...
~~~

**Llamada** `inspectGenerationCancellationReply(cancelRequest, reply, maxMessageBytes, submit, previous)`

**Devuelve** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1800) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L106)

## inspectGenerationCandidateBinding

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationcandidatebinding) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationcandidatebinding) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationcandidatebinding)

**Cuándo usarla**　Comprueba que un arreglo candidato procede del trabajo esperado.

**Qué se obtiene**　Compara la identidad del candidato con la solicitud y el trabajo originales.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de una notificación de candidato y resolución de sus recursos de contexto almacenados.

~~~typescript
inspectGenerationCandidateBinding(message: Uint8Array, maxMessageBytes: number, submit: Awaited<ReturnType<typeof inspectGenerationSubmitBinding>>, expectedJobId: string, projectSource: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...
~~~

**Llamada** `await inspectGenerationCandidateBinding(message, maxMessageBytes, submit, expectedJobId, projectSource, limits)`

**Devuelve** `Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1899) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L37)

## inspectGenerationCapabilities

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationcapabilities) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationcapabilities) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationcapabilities)

**Cuándo usarla**　Elige un servicio al que enviar la solicitud de generación.

**Qué se obtiene**　Lee las funciones y condiciones declaradas por el proveedor.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Leer un intercambio explícito de descubrimiento y conservar su solicitud y respuesta exacta.

~~~typescript
inspectGenerationCapabilities(request: Uint8Array, reply: Uint8Array, maxMessageBytes: number): Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>
~~~

**Llamada** `inspectGenerationCapabilities(request, reply, maxMessageBytes)`

**Devuelve** `Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1302) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L32)

## inspectGenerationClientJob

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationclientjob) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationclientjob) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationclientjob)

**Cuándo usarla**　Sigue un trabajo de generación desde un cliente o servicio.

**Qué se obtiene**　Conserva la asociación entre solicitudes y trabajos al procesar estados y respuestas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Reconcilia las pruebas de trabajo suministradas localmente y mantiene las notificaciones de diagnóstico fuera del camino de transición estatal.

~~~typescript
inspectGenerationClientJob(submit: InspectedSubmit, snapshots: readonly ReturnType<typeof jobSnapshot>[], publications: readonly Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>[], diagnosticMessages: readonly Uint8Array[], maxDiagnosticBytes: number): Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...
~~~

**Llamada** `inspectGenerationClientJob(submit, snapshots, publications, diagnosticMessages, maxDiagnosticBytes)`

**Devuelve** `Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2070) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L45)

## inspectGenerationDiagnostic

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationdiagnostic) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationdiagnostic) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationdiagnostic)

**Cuándo usarla**　Muestra al usuario un fallo de generación o un problema del candidato.

**Qué se obtiene**　Lee los diagnósticos de la notificación o del candidato y muéstralos junto al trabajo o candidato correspondiente.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Lea un diagnóstico de cable, y vincula cada identidad que el remitente realmente proporciona.

~~~typescript
inspectGenerationDiagnostic(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, expectedJobId?: string, expectedReplyTo?: string): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...
~~~

**Llamada** `inspectGenerationDiagnostic(message, maxMessageBytes, submit, expectedJobId, expectedReplyTo)`

**Devuelve** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2034) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationJobHistory

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationjobhistory) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationjobhistory) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationjobhistory)

**Cuándo usarla**　Rastrea los cambios de estado de un trabajo de generación.

**Qué se obtiene**　Lee las transiciones registradas, las actualizaciones intermedias y el resultado final.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Validar la historia disponible sin sintetizar secuencias desaparecidas.

~~~typescript
inspectGenerationJobHistory(submit: InspectedSubmit, snapshots: readonly ReturnType<typeof jobSnapshot>[], publications: readonly Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>[] = []): Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......
~~~

**Llamada** `inspectGenerationJobHistory(submit, snapshots, publications)`

**Devuelve** `Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1983) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L117)

## inspectGenerationJobState

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationjobstate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationjobstate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationjobstate)

**Cuándo usarla**　Muestra el progreso de un trabajo de generación prolongado.

**Qué se obtiene**　Lee el estado, el progreso y las novedades del trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Mantenga el estado de trabajo más alto y distingue entre la entrega de acero y la reproducción.

~~~typescript
inspectGenerationJobState(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...
~~~

**Llamada** `inspectGenerationJobState(message, maxMessageBytes, submit, previous)`

**Devuelve** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1752) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L43)

## inspectGenerationProjectArtifact

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationprojectartifact) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationprojectartifact) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationprojectartifact)

**Cuándo usarla**　Examina los materiales de proyecto referenciados en un intercambio de generación.

**Qué se obtiene**　Examina los materiales aportados para cotejarlos con las referencias del candidato o la solicitud.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Inspeccione el descriptor de ProjectArtifact desde la presentación o la publicación del candidato.

~~~typescript
inspectGenerationProjectArtifact(descriptor: unknown, source: Uint8Array, limits: OstfpLimits): Promise<GenerationProjectArtifactInspection>
~~~

**Llamada** `await inspectGenerationProjectArtifact(descriptor, source, limits)`

**Devuelve** `Promise<GenerationProjectArtifactInspection>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L29) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationStatusReply

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationstatusreply) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationstatusreply) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationstatusreply)

**Cuándo usarla**　Responde a una consulta de estado o cancelación de un trabajo de generación.

**Qué se obtiene**　El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de una respuesta de encuesta a su solicitud real y el rescatado completo.

~~~typescript
inspectGenerationStatusReply(statusRequest: Uint8Array, reply: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...
~~~

**Llamada** `inspectGenerationStatusReply(statusRequest, reply, maxMessageBytes, submit, previous)`

**Devuelve** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1832) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L97)

## inspectGenerationSubmission

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationsubmission) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationsubmission) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationsubmission)

**Cuándo usarla**　Comprueba qué materiales referencia una solicitud de generación enviada.

**Qué se obtiene**　Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de la presentación aceptada, rejuvenecida o rechazada a la presentación exacta.

~~~typescript
inspectGenerationSubmission(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit): Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>
~~~

**Llamada** `inspectGenerationSubmission(message, maxMessageBytes, submit)`

**Devuelve** `Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1718) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L23)

## inspectGenerationSubmitBinding

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationsubmitbinding) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationsubmitbinding) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationsubmitbinding)

**Cuándo usarla**　Comprueba qué materiales referencia una solicitud de generación enviada.

**Qué se obtiene**　Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Véase los bajos de envío congelados y el proyecto de solicitud obtenido independientemente.

~~~typescript
inspectGenerationSubmitBinding(message: Uint8Array, maxMessageBytes: number, maxRequestBytes: number, projectSource: Uint8Array, limits: OstfpLimits, requestPath: string): Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OpenedOstfp<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindings: ...
~~~

**Llamada** `await inspectGenerationSubmitBinding(message, maxMessageBytes, maxRequestBytes, projectSource, limits, requestPath)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OpenedOstfp<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindings: ...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L65) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L118)

## materializeBassCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializebasscandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#materializebasscandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializebasscandidate)

**Cuándo usarla**　Verificar el candidato de bajo y crear un Core separado.

**Qué se obtiene**　Verifica el Score original y la selección y devuelve un Core con notas añadidas solo en el clip objetivo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Verifica el candidato y devuelve un Core separado con las notas insertadas en el clip seleccionado.

~~~typescript
materializeBassCandidate(source: Uint8Array, request: BassGenerationRequest, candidate: BassCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: BassCandidate; }>>
~~~

**Llamada** `await materializeBassCandidate(source, request, candidate, maxByteLength)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: BassCandidate; }>>`

[Declaración](../../../../../../sdk/typescript/src/bass-generation.ts#L100) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-bass.mjs#L19)

## materializeHarmonyCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializeharmonycandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#materializeharmonycandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializeharmonycandidate)

**Cuándo usarla**　Comprobar el candidato frente al Core original y preparar un Core para revisar.

**Qué se obtiene**　Comprueba el alcance, el candidato y los bytes para obtener un Core con solo la lista de acordes ampliada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Verifica el candidato contra el Core original autorizado y devuelve un Core para revisión.

~~~typescript
materializeHarmonyCandidate(source: Uint8Array, request: HarmonyGenerationRequest, candidate: HarmonyCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: HarmonyCandidate; }>>
~~~

**Llamada** `await materializeHarmonyCandidate(source, request, candidate, maxByteLength)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: HarmonyCandidate; }>>`

[Declaración](../../../../../../sdk/typescript/src/music-generation.ts#L251) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.mjs#L132)

## materializeMelodyCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializemelodycandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#materializemelodycandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializemelodycandidate)

**Cuándo usarla**　Quiero verificar una melodía y preparar un Core para revisión.

**Qué se obtiene**　Verifica la fuente, el ámbito y el candidato, y devuelve un Core con notas añadidas solo al clip seleccionado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Vuelve a comprobar el candidato y devuelve un Core con las notas añadidas en el ámbito seleccionado.

~~~typescript
materializeMelodyCandidate(source: Uint8Array, request: MelodyGenerationRequest, candidate: MelodyCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: MelodyCandidate; }>>
~~~

**Llamada** `await materializeMelodyCandidate(source, request, candidate, maxByteLength)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: MelodyCandidate; }>>`

[Declaración](../../../../../../sdk/typescript/src/melody-generation.ts#L273) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-melody.mjs#L35)

## materializePhraseCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializephrasecandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#materializephrasecandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializephrasecandidate)

**Cuándo usarla**　Aplicar tres partes revisadas al Score en una sola edición.

**Qué se obtiene**　Verifica las tres partes con los mismos bytes originales y recibe otro Core con notas en los tres clips.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Verifica los tres candidatos contra el Core original y devuelve un Core combinado.

~~~typescript
materializePhraseCandidate(source: Uint8Array, request: PhraseGenerationRequest, candidate: PhraseCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: Readonly<...>; }>>
~~~

**Llamada** `await materializePhraseCandidate(source, request, candidate, maxByteLength)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/phrase-generation.ts#L79) · [Contrato de la operación](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.mjs#L167)

## materializeRhythmCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializerhythmcandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#materializerhythmcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializerhythmcandidate)

**Cuándo usarla**　Verificar el ritmo candidato y aplicarlo al clip seleccionado.

**Qué se obtiene**　Verifica el Core original y recibe otro Core con notas de ranura añadidas solo al clip elegido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Verifica el candidato de ritmo y devuelve un Core separado con el clip seleccionado editado.

~~~typescript
materializeRhythmCandidate(source: Uint8Array, request: RhythmGenerationRequest, candidate: RhythmCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: RhythmCandidate; }>>
~~~

**Llamada** `await materializeRhythmCandidate(source, request, candidate, maxByteLength)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: RhythmCandidate; }>>`

[Declaración](../../../../../../sdk/typescript/src/rhythm-generation.ts#L157) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-rhythm.mjs#L23)

## MelodyCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#melodycandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#melodycandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodycandidate)

**Cuándo usarla**　Quiero ver el tiempo y la altura de la melodía antes de aplicarla.

**Qué se obtiene**　Revisa notas propuestas con ticks locales del clip y alturas MIDI.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
MelodyCandidate
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `requestId: string` | — |
| `context: MelodyGenerationContext` | — |
| `provider: MelodyProviderResult` | — |
| `notes: readonly MelodyGeneratedNote[]` | — |

**Usado por** [generateMelody](generation.md#generatemelody) · [materializeMelodyCandidate](generation.md#materializemelodycandidate) · [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate)

[Declaración](../../../../../../sdk/typescript/src/melody-generation.ts#L56)

## MelodyGeneratedNote

[EN](../../../../en/sdk/reference/typescript/generation.md#melodygeneratednote) · [JA](../../../../ja/sdk/reference/typescript/generation.md#melodygeneratednote) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodygeneratednote)

**Cuándo usarla**　Quiero ver el tiempo y la altura de la melodía antes de aplicarla.

**Qué se obtiene**　Revisa notas propuestas con ticks locales del clip y alturas MIDI.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
MelodyGeneratedNote
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `start: number` | Tick local del clip. |
| `duration: number` | — |
| `pitch: number` | — |
| `velocity?: number` | — |

[Declaración](../../../../../../sdk/typescript/src/melody-generation.ts#L47)

## MelodyGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#melodygenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#melodygenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodygenerationcontext)

**Cuándo usarla**　Quiero que el proveedor vea la identidad de origen y las alturas permitidas.

**Qué se obtiene**　Recibe la posición, tres alturas permitidas, PPQ y la identidad del Core.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
MelodyGenerationContext
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `chordPitches: readonly number[]` | — |
| `beatsPerBar?: 2 \| 3` | Dos pulsos de negra con puntillo en 6/8 o tres pulsos de negra en 3/4. Si se omite, se usan cuatro pulsos de negra. |
| `meter?: "6/8"` | Se incluye cuando el compás compuesto es fijo. |
| `beatTicks?: number` | En 6/8, duración de una negra con puntillo en Source Ticks. En los demás casos se usa ppq. |

[Declaración](../../../../../../sdk/typescript/src/melody-generation.ts#L22)

## MelodyGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#melodygenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/generation.md#melodygenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodygenerationrequest)

**Cuándo usarla**　Quiero indicar el clip, la posición y el registro de la melodía.

**Qué se obtiene**　Pasa pista, clip, compás, fundamental MIDI, velocidad opcional y rangos protegidos.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
MelodyGenerationRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `rootPitch: number` | — |
| `velocity?: number` | — |
| `protectedRanges?: readonly Readonly<{ startTick: number; endTick: number }>[]` | — |

**Usado por** [generateMelody](generation.md#generatemelody) · [materializeMelodyCandidate](generation.md#materializemelodycandidate) · [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate)

[Declaración](../../../../../../sdk/typescript/src/melody-generation.ts#L10)

## MelodyProvider

[EN](../../../../en/sdk/reference/typescript/generation.md#melodyprovider) · [JA](../../../../ja/sdk/reference/typescript/generation.md#melodyprovider) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodyprovider)

**Cuándo usarla**　Quiero que un proveedor propio elija cuatro notas del compás.

**Qué se obtiene**　Devuelve cuatro índices de alturas permitidas y la identidad del generador.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
type MelodyProvider = (context: MelodyGenerationContext) => MelodyProviderResult | Promise<MelodyProviderResult>
~~~

**Usado por** [generateMelody](generation.md#generatemelody)

[Declaración](../../../../../../sdk/typescript/src/melody-generation.ts#L45)

## MelodyProviderResult

[EN](../../../../en/sdk/reference/typescript/generation.md#melodyproviderresult) · [JA](../../../../ja/sdk/reference/typescript/generation.md#melodyproviderresult) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodyproviderresult)

**Cuándo usarla**　Quiero que un proveedor propio elija cuatro notas del compás.

**Qué se obtiene**　Devuelve cuatro índices de alturas permitidas y la identidad del generador.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
MelodyProviderResult
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `pitchIndices: readonly number[]` | Un índice de chordPitches por pulso. |

[Declaración](../../../../../../sdk/typescript/src/melody-generation.ts#L38)

## PhraseCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#phrasecandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#phrasecandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#phrasecandidate)

**Cuándo usarla**　Comparar las tres propuestas antes de aplicarlas.

**Qué se obtiene**　Consulta la identidad del Core original y el candidato de cada parte.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
PhraseCandidate
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `requestId: string` | — |
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `melody: MelodyCandidate` | — |
| `bass: BassCandidate` | — |
| `rhythm: RhythmCandidate` | — |

**Usado por** [generatePhrase](generation.md#generatephrase) · [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) · [materializePhraseCandidate](generation.md#materializephrasecandidate)

[Declaración](../../../../../../sdk/typescript/src/phrase-generation.ts#L23)

## PhraseGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#phrasegenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/generation.md#phrasegenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#phrasegenerationrequest)

**Cuándo usarla**　Elegir los tres destinos de generación en el mismo compás.

**Qué se obtiene**　Combina las solicitudes de melodía, bajo y ritmo en pistas distintas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
PhraseGenerationRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `melody: MelodyGenerationRequest` | — |
| `bass: BassGenerationRequest` | — |
| `rhythm: RhythmGenerationRequest` | — |

**Usado por** [generatePhrase](generation.md#generatephrase) · [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) · [materializePhraseCandidate](generation.md#materializephrasecandidate)

[Declaración](../../../../../../sdk/typescript/src/phrase-generation.ts#L10)

## PhraseProviders

[EN](../../../../en/sdk/reference/typescript/generation.md#phraseproviders) · [JA](../../../../ja/sdk/reference/typescript/generation.md#phraseproviders) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#phraseproviders)

**Cuándo usarla**　Cambiar el generador de una sola parte.

**Qué se obtiene**　Proporciona un proveedor para la parte elegida y usa los integrados para las demás.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
PhraseProviders
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `melody?: MelodyProvider` | — |
| `bass?: BassProvider` | — |
| `rhythm?: RhythmProvider` | — |

**Usado por** [generatePhrase](generation.md#generatephrase)

[Declaración](../../../../../../sdk/typescript/src/phrase-generation.ts#L17)

## projectOstfpMusicalSnapshot

[EN](../../../../en/sdk/reference/typescript/generation.md#projectostfpmusicalsnapshot) · [JA](../../../../ja/sdk/reference/typescript/generation.md#projectostfpmusicalsnapshot) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#projectostfpmusicalsnapshot)

**Cuándo usarla**　Envía a una IA el estado musical de la producción actual.

**Qué se obtiene**　Obtén una instantánea basada en la partitura, la expresión activa y el DSP. Para transferir todo el proyecto, usa el inventario completo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Proyecto de un 5.4 OSTFP fijo a un puntuación independiente sin historia y sus dependencias musicales.

~~~typescript
projectOstfpMusicalSnapshot(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; snapshot: OpenedOstfp<"5.4.0">; omittedMemberPaths: readonly string[]; }>>
~~~

**Llamada** `await projectOstfpMusicalSnapshot(source, limits)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; snapshot: OpenedOstfp<"5.4.0">; omittedMemberPaths: readonly string[]; }>>`

[Declaración](../../../../../../sdk/typescript/src/musical-snapshot.ts#L28) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../examples/sdk/musical_snapshot.mjs#L6)

## readDraftAdoption

[EN](../../../../en/sdk/reference/typescript/generation.md#readdraftadoption) · [JA](../../../../ja/sdk/reference/typescript/generation.md#readdraftadoption) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#readdraftadoption)

**Cuándo usarla**　Sigue la adopción de un candidato generado desde el estado inicial.

**Qué se obtiene**　Crea un punto de control de adopción y lee después el estado guardado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~typescript
readDraftAdoption(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number): Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>
~~~

**Llamada** `await readDraftAdoption(storage, namespace, maxBytes)`

**Devuelve** `Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>`

[Declaración](../../../../../../sdk/typescript/src/native-adoption.ts#L32) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft-adoption.mjs#L59)

## readGenerationProviderSubmission

[EN](../../../../en/sdk/reference/typescript/generation.md#readgenerationprovidersubmission) · [JA](../../../../ja/sdk/reference/typescript/generation.md#readgenerationprovidersubmission) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#readgenerationprovidersubmission)

**Cuándo usarla**　Recuperar la respuesta perdida después de que el proveedor aceptara la solicitud de generación.

**Qué se obtiene**　Leer el trabajo guardado que coincide con el solicitante autenticado y los bytes exactos de Submit para recuperar la respuesta sin iniciar otro trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Recupera un Submission conservado para el solicitante autenticado, sin escribir ni crear un trabajo.

~~~typescript
readGenerationProviderSubmission(storage: EfficientCheckpointStorage, storageKey: string, serviceNamespace: string, requester: string, originalSubmit: Uint8Array, responseMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits, authorize?: () => boolean | Promise<boolean>): Promise<ByteSequence | undefined>
~~~

**Llamada** `await readGenerationProviderSubmission(storage, storageKey, serviceNamespace, requester, originalSubmit, responseMessageId, maxBytes, maxMessageBytes, limits, authorize)`

**Devuelve** `Promise<ByteSequence | undefined>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2393) · [Contrato de la operación](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L66)

## respondGenerationProviderJob

[EN](../../../../en/sdk/reference/typescript/generation.md#respondgenerationproviderjob) · [JA](../../../../ja/sdk/reference/typescript/generation.md#respondgenerationproviderjob) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#respondgenerationproviderjob)

**Cuándo usarla**　Responde a una consulta de estado o cancelación de un trabajo de generación.

**Qué se obtiene**　El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Responde a una solicitud de control de trabajo utilizando el alcance de la solicitud del anfitrión autenticado.

~~~typescript
respondGenerationProviderJob(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, message: Uint8Array, responseMessageId: string, allowCancel: boolean, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>
~~~

**Llamada** `await respondGenerationProviderJob(storage, storageKey, expectedRevision, serviceNamespace, requester, message, responseMessageId, allowCancel, maxBytes, maxMessageBytes, limits)`

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2295) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L75)

## restoreGenerationProviderCheckpoint

[EN](../../../../en/sdk/reference/typescript/generation.md#restoregenerationprovidercheckpoint) · [JA](../../../../ja/sdk/reference/typescript/generation.md#restoregenerationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#restoregenerationprovidercheckpoint)

**Cuándo usarla**　Reanuda un servicio de generación tras una interrupción.

**Qué se obtiene**　Guarda un punto de control y restaura los registros del servicio al reiniciar.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Restaurar y recuperar los mensajes y archivos originales en un punto de verificación del proveedor conjunto.

~~~typescript
restoreGenerationProviderCheckpoint(serviceNamespace: string, source: Uint8Array, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...
~~~

**Llamada** `await restoreGenerationProviderCheckpoint(serviceNamespace, source, maxBytes, maxMessageBytes, limits)`

**Devuelve** `Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2104) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai.mjs#L108)

## RhythmCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmcandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmcandidate)

**Cuándo usarla**　Previsualizar la posición y las ranuras de batería antes de aplicar.

**Qué se obtiene**　Consulta el inicio, la duración y el Sound Slot ID del candidato.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
RhythmCandidate
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `requestId: string` | — |
| `context: RhythmGenerationContext` | — |
| `provider: RhythmProviderResult` | — |
| `notes: readonly RhythmGeneratedNote[]` | — |

**Usado por** [generateRhythm](generation.md#generaterhythm) · [materializeRhythmCandidate](generation.md#materializerhythmcandidate)

[Declaración](../../../../../../sdk/typescript/src/rhythm-generation.ts#L52)

## RhythmGeneratedNote

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmgeneratednote) · [JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmgeneratednote) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmgeneratednote)

**Cuándo usarla**　Previsualizar la posición y las ranuras de batería antes de aplicar.

**Qué se obtiene**　Consulta el inicio, la duración y el Sound Slot ID del candidato.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
RhythmGeneratedNote
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `soundSlotId: string` | — |
| `velocity?: number` | — |

[Declaración](../../../../../../sdk/typescript/src/rhythm-generation.ts#L44)

## RhythmGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmgenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmgenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmgenerationcontext)

**Cuándo usarla**　Proporcionar a un proveedor externo el alcance y los sonidos.

**Qué se obtiene**　Proporciona la identidad del Score original, la posición, el kit y las ranuras autorizadas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
RhythmGenerationContext
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `kitId: string` | — |
| `slotIds: readonly [string, string, string]` | Bombo, caja y charles cerrado, en ese orden. |
| `beatsPerBar?: 3` | Se indica en 3/4. Si se omiten ambos campos de compás, se usa 4/4. |
| `meter?: "6/8"` | Un compás compuesto agrupa las seis corcheas de tres en tres. |

[Declaración](../../../../../../sdk/typescript/src/rhythm-generation.ts#L14)

## RhythmGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmgenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmgenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmgenerationrequest)

**Cuándo usarla**　Elegir el clip, compás, kit y ranuras de batería.

**Qué se obtiene**　Indica la pista, el clip, el kit, los tres Sound Slot ID y la posición inicial.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
RhythmGenerationRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `kitId: string` | — |
| `kickSlotId: string` | — |
| `snareSlotId: string` | — |
| `hatSlotId: string` | — |

**Usado por** [generateRhythm](generation.md#generaterhythm) · [materializeRhythmCandidate](generation.md#materializerhythmcandidate)

[Declaración](../../../../../../sdk/typescript/src/rhythm-generation.ts#L7)

## RhythmHit

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmhit) · [JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmhit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmhit)

**Cuándo usarla**　Elegir los golpes del kit con otro generador.

**Qué se obtiene**　Devuelve la posición de corchea y el índice de ranura de cada golpe.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Selecciona una posición de corchea y un índice dentro de las tres funciones asignadas.

~~~typescript
RhythmHit
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `step: number` | Posición de corchea dentro del compás seleccionado, contada desde cero. |
| `slotIndex: number` | — |

[Declaración](../../../../../../sdk/typescript/src/rhythm-generation.ts#L30)

## RhythmProvider

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmprovider) · [JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmprovider) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmprovider)

**Cuándo usarla**　Elegir los golpes del kit con otro generador.

**Qué se obtiene**　Devuelve la posición de corchea y el índice de ranura de cada golpe.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
type RhythmProvider = (context: RhythmGenerationContext) => RhythmProviderResult | Promise<RhythmProviderResult>
~~~

**Usado por** [generateRhythm](generation.md#generaterhythm)

[Declaración](../../../../../../sdk/typescript/src/rhythm-generation.ts#L42)

## RhythmProviderResult

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmproviderresult) · [JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmproviderresult) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmproviderresult)

**Cuándo usarla**　Elegir los golpes del kit con otro generador.

**Qué se obtiene**　Devuelve la posición de corchea y el índice de ranura de cada golpe.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~typescript
RhythmProviderResult
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `hits: readonly RhythmHit[]` | — |

[Declaración](../../../../../../sdk/typescript/src/rhythm-generation.ts#L36)

## saveGenerationProviderCheckpoint

[EN](../../../../en/sdk/reference/typescript/generation.md#savegenerationprovidercheckpoint) · [JA](../../../../ja/sdk/reference/typescript/generation.md#savegenerationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#savegenerationprovidercheckpoint)

**Cuándo usarla**　Reanuda un servicio de generación tras una interrupción.

**Qué se obtiene**　Guarda un punto de control y restaura los registros del servicio al reiniciar.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Validar y publicar de forma atómica un punto de verificación completo del proveedor a través del almacenamiento revisado.

~~~typescript
saveGenerationProviderCheckpoint(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string | undefined, ledger: GenerationSubmissionLedger, jobs: readonly GenerationProviderJob[], maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>
~~~

**Llamada** `await saveGenerationProviderCheckpoint(storage, storageKey, expectedRevision, ledger, jobs, maxBytes, maxMessageBytes, limits)`

**Devuelve** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L2146) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation-ai.mjs#L111)

## validateBaselineActiveGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#validatebaselineactivegenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#validatebaselineactivegenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#validatebaselineactivegenerationcontext)

**Cuándo usarla**　Comprueba que el Context de generación guardado sigue correspondiendo a la canción.

**Qué se obtiene**　Consulta el resultado de la comprobación del Context activo y la ubicación de los problemas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Validar el contexto activo seleccionado sin requerir una solicitud de intercambio.

~~~typescript
validateBaselineActiveGenerationContext(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits): Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>
~~~

**Llamada** `await validateBaselineActiveGenerationContext(source, limits, snapshotLimits)`

**Devuelve** `Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L335) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2798)

## validateGenerationCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#validategenerationcandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#validategenerationcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#validategenerationcandidate)

**Cuándo usarla**　Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo.

**Qué se obtiene**　Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Informar los diagnósticos locales de un candidato inspeccionado mientras conserva sus pruebas originales.

~~~typescript
validateGenerationCandidate(binding: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>): readonly GenerationCandidateDiagnostic[]
~~~

**Llamada** `validateGenerationCandidate(binding)`

**Devuelve** `readonly GenerationCandidateDiagnostic[]`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L1859) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L41)

## verifyDraftCandidateRenderReplacement

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftcandidaterenderreplacement) · [JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftcandidaterenderreplacement) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftcandidaterenderreplacement)

**Cuándo usarla**　Revisa el impacto de sustituir un render antes de aceptar la propuesta.

**Qué se obtiene**　Coteja las dependencias compatibles y las diferencias del paquete, incluido el audio guardado que se inspecciona.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Verifique los vínculos de Render de reemplazo suministrados independientemente sin admitir a un candidato nota-solo.

~~~typescript
verifyDraftCandidateRenderReplacement(source: Uint8Array, sourceLimits: OstfpLimits, candidate: Uint8Array, candidateLimits: OstfpLimits, proposedScore: Uint8Array, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>
~~~

**Llamada** `await verifyDraftCandidateRenderReplacement(source, sourceLimits, candidate, candidateLimits, proposedScore, previousRenderId, replacementRenderId)`

**Devuelve** `Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L386) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3318)

## verifyDraftGenerationNoteScope

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftgenerationnotescope) · [JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftgenerationnotescope) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftgenerationnotescope)

**Cuándo usarla**　Comprueba que un arreglo candidato afecte solo al pasaje permitido.

**Qué se obtiene**　Examina intervalos de notas o diferencias del paquete para decidir si aceptas el candidato.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verificar el resultado-sólo notar las diferencias después de vincular el resultado a los artefactos exactos.

~~~typescript
verifyDraftGenerationNoteScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>
~~~

**Llamada** `await verifyDraftGenerationNoteScope(base, output, limits, request, outcome, maxDocumentBytes)`

**Devuelve** `Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L188) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4942)

## verifyDraftGenerationOutcome

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftgenerationoutcome) · [JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftgenerationoutcome) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftgenerationoutcome)

**Cuándo usarla**　Registra qué candidato devolvió una solicitud de generación.

**Qué se obtiene**　Crea un Outcome o verifícalo con la solicitud y los materiales candidatos aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verificar el resultado recibido sin solicitar o adoptar al candidato.

~~~typescript
verifyDraftGenerationOutcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...
~~~

**Llamada** `await verifyDraftGenerationOutcome(base, output, limits, request, outcome, maxDocumentBytes)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L148) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4927)

## verifyDraftGenerationPackageScope

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftgenerationpackagescope) · [JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftgenerationpackagescope) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftgenerationpackagescope)

**Cuándo usarla**　Comprueba que un arreglo candidato afecte solo al pasaje permitido.

**Qué se obtiene**　Examina intervalos de notas o diferencias del paquete para decidir si aceptas el candidato.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verifique el delta del paquete limitado, incluyendo las actualizaciones exactas de la digestión dependiente.

~~~typescript
verifyDraftGenerationPackageScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....
~~~

**Llamada** `await verifyDraftGenerationPackageScope(base, output, limits, request, outcome, maxDocumentBytes)`

**Devuelve** `Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L236) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4528)

## verifyDraftGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftgenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftgenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftgenerationrequest)

**Cuándo usarla**　Solicita generación para una canción y verifica su origen al recibirla.

**Qué se obtiene**　Crea una Request o comprueba su correspondencia con el Context y el ZIP aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verificar una solicitud de generación externa con el contexto suministrado y ZIP.

~~~typescript
verifyDraftGenerationRequest(source: Uint8Array, limits: OstfpLimits, context: Uint8Array, request: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpWithExternalAssets<...>; }>>
~~~

**Llamada** `await verifyDraftGenerationRequest(source, limits, context, request, maxDocumentBytes)`

**Devuelve** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpWithExternalAssets<...>; }>>`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L90) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/generation_from_history.mjs#L43)

## verifyDraftRenderReplacementPackageScope

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftrenderreplacementpackagescope) · [JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftrenderreplacementpackagescope) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftrenderreplacementpackagescope)

**Cuándo usarla**　Revisa el impacto de sustituir un render antes de aceptar la propuesta.

**Qué se obtiene**　Coteja las dependencias compatibles y las diferencias del paquete, incluido el audio guardado que se inspecciona.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Verifique un único delta del paquete Render de reemplazo y el resultado exacto de la generación vinculada.

~~~typescript
verifyDraftRenderReplacementPackageScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...
~~~

**Llamada** `await verifyDraftRenderReplacementPackageScope(base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)`

**Devuelve** `Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...`

[Declaración](../../../../../../sdk/typescript/src/native-generation.ts#L424) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3343)

## verifyGenerationRequestMember

[EN](../../../../en/sdk/reference/typescript/generation.md#verifygenerationrequestmember) · [JA](../../../../ja/sdk/reference/typescript/generation.md#verifygenerationrequestmember) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifygenerationrequestmember)

**Cuándo usarla**　Compara una solicitud recibida por separado con la guardada en el paquete.

**Qué se obtiene**　Coteja los bytes de Request en la ruta de miembro indicada expresamente.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Corroborate los bajetas de solicitud exactos en un camino de miembro del paquete seleccionado por el llamador.

~~~typescript
verifyGenerationRequestMember(artifact: GenerationProjectArtifactInspection, path: string, requestSha256: unknown, requestByteLength: unknown): Promise<ByteSequence>
~~~

**Llamada** `await verifyGenerationRequestMember(artifact, path, requestSha256, requestByteLength)`

**Devuelve** `Promise<ByteSequence>`

[Declaración](../../../../../../sdk/typescript/src/generation_exchange.ts#L53) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
