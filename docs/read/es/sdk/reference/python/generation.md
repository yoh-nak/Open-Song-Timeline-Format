<a id="python--track-generation-inputs-candidates-and-adoption"></a>
# Python · Seguir las entradas, propuestas y adopciones de una generación

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/generation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/generation.md) [![Español](../../../../../images/nav/lang-es.svg)](generation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/generation.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/python/generation.md)



Seguir las entradas, propuestas y adopciones de una generación

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [adopt_draft_dsp_fallback_replacement](#adopt_draft_dsp_fallback_replacement) | Adopta un candidato generado que utiliza un render de respaldo de DSP. | Comprueba el recurso de respaldo y su vínculo antes de efectuar la adopción compatible. |
| [adopt_draft_generation_candidate](#adopt_draft_generation_candidate) | Incorpora al proyecto un candidato de generación ya revisado. | Verifica las condiciones de adopción y obtén el estado resultante. Para solo inspeccionar el candidato, usa la validación. |
| [adopt_draft_render_replacement_candidate](#adopt_draft_render_replacement_candidate) | Sustituye un render antiguo por un candidato verificado. | Obtén el estado de adopción del intercambio de render compatible. |
| [AiConnectionManager](#aiconnectionmanager) | Reutilizar una conexión de IA autorizada desde un DAW o plugin y consultar el mismo trabajo después de desconectarse. | Verificar el llamador, el proveedor y el alcance para descartar respuestas tardías y evitar envíos duplicados. |
| [attach_baseline_generation_context](#attach_baseline_generation_context) | Entrega el Context de generación 5.4 junto con el proyecto. | Obtén un paquete con el Context indicado que otra aplicación pueda volver a leer. |
| [author_baseline_generation_context](#author_baseline_generation_context) | Identifica la canción de entrada para un servicio de generación 5.4. | Crea un Context vinculado a la instantánea de canción indicada. |
| [author_draft_generation_candidate](#author_draft_generation_candidate) | Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo. | Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados. |
| [author_draft_generation_outcome](#author_draft_generation_outcome) | Registra qué candidato devolvió una solicitud de generación. | Crea un Outcome o verifícalo con la solicitud y los materiales candidatos aportados. |
| [author_draft_generation_request](#author_draft_generation_request) | Solicita generación para una canción y verifica su origen al recibirla. | Crea una Request o comprueba su correspondencia con el Context y el ZIP aportados. |
| [BaselineActiveGenerationContextDiagnostic](#baselineactivegenerationcontextdiagnostic) | Comprueba que el Context de generación guardado sigue correspondiendo a la canción. | Consulta el resultado de la comprobación del Context activo y la ubicación de los problemas. |
| [BaselineActiveGenerationContextValidation](#baselineactivegenerationcontextvalidation) | Comprueba que el Context de generación guardado sigue correspondiendo a la canción. | Consulta el resultado de la comprobación del Context activo y la ubicación de los problemas. |
| [BaselineGenerationContext](#baselinegenerationcontext) | Identifica la canción de entrada para un servicio de generación 5.4. | Crea un Context vinculado a la instantánea de canción indicada. |
| [BaselineGenerationContextAttachment](#baselinegenerationcontextattachment) | Entrega el Context de generación 5.4 junto con el proyecto. | Obtén un paquete con el Context indicado que otra aplicación pueda volver a leer. |
| [BassCandidate](#basscandidate) | Previsualizar la posición y altura del bajo antes de aplicar el candidato | Consulta el inicio y la duración en ticks del clip y la altura MIDI. |
| [BassCoreOutput](#basscoreoutput) | Inspeccionar el Core con bajo y la entrada original | Obtén el original, el Core actualizado, la inspección y el candidato verificado. |
| [BassGeneratedNote](#bassgeneratednote) | Previsualizar la posición y altura del bajo antes de aplicar el candidato | Consulta el inicio y la duración en ticks del clip y la altura MIDI. |
| [BassGenerationContext](#bassgenerationcontext) | Proporcionar al proveedor externo las alturas de bajo permitidas | Obtén la identidad del Score original, la fundamental y quinta, el compás, la posición del clip y PPQ. |
| [BassGenerationRequest](#bassgenerationrequest) | Especificar la posición y la fundamental del bajo | Indica la pista existente, el clip vacío, el inicio del compás y la fundamental MIDI. |
| [BassProvider](#bassprovider) | Elegir las tres notas de bajo con un generador externo | Identifica el generador y devuelve el índice de fundamental o quinta en cada posición. |
| [BassProviderResult](#bassproviderresult) | Elegir las tres notas de bajo con un generador externo | Identifica el generador y devuelve el índice de fundamental o quinta en cada posición. |
| [CandidateGenerationInput](#candidategenerationinput) | Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación. | Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada. |
| [CandidateRenderDependency](#candidaterenderdependency) | Comprueba de qué recursos y documentos depende un render candidato. | Enumera las dependencias referenciadas para elegir qué aportar a la verificación. |
| [commit_generation_provider_candidate](#commit_generation_provider_candidate) | Registra el candidato en el trabajo antes de devolverlo desde el servicio. | Obtén el resultado confirmado y entrega el candidato vinculado a su solicitud. |
| [commit_generation_provider_job_state](#commit_generation_provider_job_state) | Confirma avances o el estado terminal en un servicio de generación. | Obtén la actualización confirmada para consultas posteriores. |
| [commit_generation_provider_submit](#commit_generation_provider_submit) | Registra una solicitud aceptada por el servicio de generación. | Obtén el resultado de recepción confirmado para consultar después el trabajo. |
| [compare_candidate_frame_duration_limit](#compare_candidate_frame_duration_limit) | Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación. | Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido. |
| [compare_candidate_source_duration_limit](#compare_candidate_source_duration_limit) | Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación. | Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido. |
| [compare_draft_visit_duration_limit](#compare_draft_visit_duration_limit) | Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación. | Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido. |
| [correlate_generation_candidate](#correlate_generation_candidate) | Comprueba que un arreglo candidato procede del trabajo esperado. | Compara la identidad del candidato con la solicitud y el trabajo originales. |
| [correlate_generation_offer](#correlate_generation_offer) | Coteja las condiciones ofrecidas por un servicio con una solicitud. | Usa el resultado de la comparación de capacidades para elegir el destino. |
| [create_generation_exchange_ai_adapter](#create_generation_exchange_ai_adapter) | Enviar una solicitud de Generation Exchange aprobada mediante una conexión de IA compartida. | Crear un adaptador que envíe un Submit fijo y compruebe el estado y la cancelación de la misma solicitud. |
| [DraftAdoptionCheckpoint](#draftadoptioncheckpoint) | Sigue la adopción de un candidato generado desde el estado inicial. | Crea un punto de control de adopción y lee después el estado guardado. |
| [DraftCandidateRenderDependencies](#draftcandidaterenderdependencies) | Comprueba de qué recursos y documentos depende un render candidato. | Enumera las dependencias referenciadas para elegir qué aportar a la verificación. |
| [DraftCandidateRenderReplacementVerification](#draftcandidaterenderreplacementverification) | Revisa el impacto de sustituir un render antes de aceptar la propuesta. | Coteja las dependencias compatibles y las diferencias del paquete, incluido el audio guardado que se inspecciona. |
| [DraftCandidateReportReissueError](#draftcandidatereportreissueerror) | Averigua por qué no se puede reemitir el informe del candidato de sustitución. | Distingue en el cliente los errores que impidieron la reemisión. |
| [DraftGenerationArtifacts](#draftgenerationartifacts) | Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo. | Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados. |
| [DraftGenerationCandidate](#draftgenerationcandidate) | Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo. | Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados. |
| [DraftGenerationOutcomeVerification](#draftgenerationoutcomeverification) | Registra qué candidato devolvió una solicitud de generación. | Crea un Outcome o verifícalo con la solicitud y los materiales candidatos aportados. |
| [DraftGenerationRequestVerification](#draftgenerationrequestverification) | Solicita generación para una canción y verifica su origen al recibirla. | Crea una Request o comprueba su correspondencia con el Context y el ZIP aportados. |
| [generate_bass](#generate_bass) | Proponer un compás de bajo en el clip seleccionado | Recibe una blanca y dos negras a partir de la fundamental indicada y la quinta escrita. |
| [generate_harmony](#generate_harmony) | Proponer una progresión sin conexión para cuatro compases vacíos | Obtén cuatro acordes en una tonalidad mayor explícita. Un proveedor externo usa la misma representación Core. |
| [generate_melody](#generate_melody) | Quiero proponer un compás de melodía en un clip vacío existente | Recibe cuatro negras a partir del acorde y registro elegidos. |
| [generate_phrase](#generate_phrase) | Proponer tres partes juntas en un compás | Recibe candidatos de melodía, bajo y ritmo vinculados al mismo Core original. |
| [generate_rhythm](#generate_rhythm) | Generar un compás de ritmo para el kit seleccionado | Indica las ranuras de bombo, caja y charles y recibe notas candidatas. |
| [GenerationCancellationReply](#generationcancellationreply) | Responde a una consulta de estado o cancelación de un trabajo de generación. | El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación. |
| [GenerationCandidateBinding](#generationcandidatebinding) | Comprueba que un arreglo candidato procede del trabajo esperado. | Compara la identidad del candidato con la solicitud y el trabajo originales. |
| [GenerationCandidateCorrelation](#generationcandidatecorrelation) | Comprueba que un arreglo candidato procede del trabajo esperado. | Compara la identidad del candidato con la solicitud y el trabajo originales. |
| [GenerationCandidateDiagnostic](#generationcandidatediagnostic) | Muestra al usuario un fallo de generación o un problema del candidato. | Lee los diagnósticos de la notificación o del candidato y muéstralos junto al trabajo o candidato correspondiente. |
| [GenerationCapabilities](#generationcapabilities) | Elige un servicio al que enviar la solicitud de generación. | Lee las funciones y condiciones declaradas por el proveedor. |
| [GenerationClientJob](#generationclientjob) | Sigue un trabajo de generación desde un cliente o servicio. | Conserva la asociación entre solicitudes y trabajos al procesar estados y respuestas. |
| [GenerationDiagnosticNotice](#generationdiagnosticnotice) | Muestra al usuario un fallo de generación o un problema del candidato. | Lee los diagnósticos de la notificación o del candidato y muéstralos junto al trabajo o candidato correspondiente. |
| [GenerationJobHistory](#generationjobhistory) | Rastrea los cambios de estado de un trabajo de generación. | Lee las transiciones registradas, las actualizaciones intermedias y el resultado final. |
| [GenerationJobProgress](#generationjobprogress) | Muestra el progreso de un trabajo de generación prolongado. | Lee el estado, el progreso y las novedades del trabajo. |
| [GenerationJobSnapshot](#generationjobsnapshot) | Muestra el progreso de un trabajo de generación prolongado. | Lee el estado, el progreso y las novedades del trabajo. |
| [GenerationJobUpdate](#generationjobupdate) | Muestra el progreso de un trabajo de generación prolongado. | Lee el estado, el progreso y las novedades del trabajo. |
| [GenerationOfferCorrelation](#generationoffercorrelation) | Coteja las condiciones ofrecidas por un servicio con una solicitud. | Usa el resultado de la comparación de capacidades para elegir el destino. |
| [GenerationProjectArtifactInspection](#generationprojectartifactinspection) | Examina los materiales de proyecto referenciados en un intercambio de generación. | Examina los materiales aportados para cotejarlos con las referencias del candidato o la solicitud. |
| [GenerationProviderCandidateResult](#generationprovidercandidateresult) | Registra el candidato en el trabajo antes de devolverlo desde el servicio. | Obtén el resultado confirmado y entrega el candidato vinculado a su solicitud. |
| [GenerationProviderCheckpoint](#generationprovidercheckpoint) | Reanuda un servicio de generación tras una interrupción. | Guarda un punto de control y restaura los registros del servicio al reiniciar. |
| [GenerationProviderJob](#generationproviderjob) | Sigue un trabajo de generación desde un cliente o servicio. | Conserva la asociación entre solicitudes y trabajos al procesar estados y respuestas. |
| [GenerationProviderJobStateResult](#generationproviderjobstateresult) | Confirma avances o el estado terminal en un servicio de generación. | Obtén la actualización confirmada para consultas posteriores. |
| [GenerationProviderSubmitResult](#generationprovidersubmitresult) | Registra una solicitud aceptada por el servicio de generación. | Obtén el resultado de recepción confirmado para consultar después el trabajo. |
| [GenerationStatusReply](#generationstatusreply) | Responde a una consulta de estado o cancelación de un trabajo de generación. | El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación. |
| [GenerationSubmission](#generationsubmission) | Comprueba qué materiales referencia una solicitud de generación enviada. | Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes. |
| [GenerationSubmissionDecision](#generationsubmissiondecision) | Gestiona una solicitud de generación reenviada. | Usa el historial de recepción y la decisión registrada para relacionar el envío con uno anterior. |
| [GenerationSubmissionLedger](#generationsubmissionledger) | Gestiona una solicitud de generación reenviada. | Usa el historial de recepción y la decisión registrada para relacionar el envío con uno anterior. |
| [GenerationSubmitBinding](#generationsubmitbinding) | Comprueba qué materiales referencia una solicitud de generación enviada. | Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes. |
| [HarmonyCandidate](#harmonycandidate) | Revisar los acordes antes de modificar la canción | Obtén los acordes propuestos para el Core original y la petición. |
| [HarmonyCoreOutput](#harmonycoreoutput) | Inspeccionar el Core antes y después de generar | Obtén los bytes originales, el Core resultante, la inspección y el candidato. |
| [HarmonyGeneratedChord](#harmonygeneratedchord) | Mostrar los nombres y posiciones donde se guardarán los acordes | Lee ID, inicio, duración, fundamental e intervalos en formato Core. |
| [HarmonyGenerationContext](#harmonygenerationcontext) | Permite al Provider comprobar la tonalidad, el compás, las posiciones de compás y la cadencia solicitados. | Proporciona la identidad de los bytes originales, la tonalidad, PPQ, el intervalo, el compás fijo, la cadencia y la semilla. Distingue 3/4 de 6/8 cuando sus compases tienen la misma duración. |
| [HarmonyGenerationRequest](#harmonygenerationrequest) | Indicar la tonalidad, el inicio, los rangos protegidos y el final | Pide un candidato de cuatro compases en modo mayor, menor natural o menor armónico. Elige una progresión repetible con una semilla. |
| [HarmonyProvider](#harmonyprovider) | Usar un motor de reglas o un proveedor externo en el mismo flujo | Sustituye la función que devuelve cuatro grados a partir de una entrada común. |
| [HarmonyProviderResult](#harmonyproviderresult) | Identificar el motor y los grados propuestos | Indica ID, versión y cuatro grados en orden de compás. |
| [initialize_draft_adoption](#initialize_draft_adoption) | Sigue la adopción de un candidato generado desde el estado inicial. | Crea un punto de control de adopción y lee después el estado guardado. |
| [inspect_candidate_generation_input](#inspect_candidate_generation_input) | Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación. | Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada. |
| [inspect_draft_candidate_render_dependencies](#inspect_draft_candidate_render_dependencies) | Comprueba de qué recursos y documentos depende un render candidato. | Enumera las dependencias referenciadas para elegir qué aportar a la verificación. |
| [inspect_edition_generation_context](#inspect_edition_generation_context) | Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación. | Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada. |
| [inspect_generation_cancellation_reply](#inspect_generation_cancellation_reply) | Responde a una consulta de estado o cancelación de un trabajo de generación. | El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación. |
| [inspect_generation_candidate_binding](#inspect_generation_candidate_binding) | Comprueba que un arreglo candidato procede del trabajo esperado. | Compara la identidad del candidato con la solicitud y el trabajo originales. |
| [inspect_generation_capabilities](#inspect_generation_capabilities) | Elige un servicio al que enviar la solicitud de generación. | Lee las funciones y condiciones declaradas por el proveedor. |
| [inspect_generation_client_job](#inspect_generation_client_job) | Sigue un trabajo de generación desde un cliente o servicio. | Conserva la asociación entre solicitudes y trabajos al procesar estados y respuestas. |
| [inspect_generation_diagnostic](#inspect_generation_diagnostic) | Muestra al usuario un fallo de generación o un problema del candidato. | Lee los diagnósticos de la notificación o del candidato y muéstralos junto al trabajo o candidato correspondiente. |
| [inspect_generation_job_history](#inspect_generation_job_history) | Rastrea los cambios de estado de un trabajo de generación. | Lee las transiciones registradas, las actualizaciones intermedias y el resultado final. |
| [inspect_generation_job_state](#inspect_generation_job_state) | Muestra el progreso de un trabajo de generación prolongado. | Lee el estado, el progreso y las novedades del trabajo. |
| [inspect_generation_project_artifact](#inspect_generation_project_artifact) | Examina los materiales de proyecto referenciados en un intercambio de generación. | Examina los materiales aportados para cotejarlos con las referencias del candidato o la solicitud. |
| [inspect_generation_status_reply](#inspect_generation_status_reply) | Responde a una consulta de estado o cancelación de un trabajo de generación. | El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación. |
| [inspect_generation_submission](#inspect_generation_submission) | Comprueba qué materiales referencia una solicitud de generación enviada. | Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes. |
| [inspect_generation_submit_binding](#inspect_generation_submit_binding) | Comprueba qué materiales referencia una solicitud de generación enviada. | Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes. |
| [materialize_bass_candidate](#materialize_bass_candidate) | Verificar el candidato de bajo y crear un Core separado | Verifica el Score original y la selección y devuelve un Core con notas añadidas solo en el clip objetivo. |
| [materialize_harmony_candidate](#materialize_harmony_candidate) | Comprobar el candidato frente al Core original y preparar un Core para revisar | Comprueba el alcance, el candidato y los bytes para obtener un Core con solo la lista de acordes ampliada. |
| [materialize_melody_candidate](#materialize_melody_candidate) | Quiero verificar una melodía y preparar un Core para revisión | Verifica la fuente, el ámbito y el candidato, y devuelve un Core con notas añadidas solo al clip seleccionado. |
| [materialize_phrase_candidate](#materialize_phrase_candidate) | Aplicar tres partes revisadas al Score en una sola edición | Verifica las tres partes con los mismos bytes originales y recibe otro Core con notas en los tres clips. |
| [materialize_rhythm_candidate](#materialize_rhythm_candidate) | Verificar el ritmo candidato y aplicarlo al clip seleccionado | Verifica el Core original y recibe otro Core con notas de ranura añadidas solo al clip elegido. |
| [MelodyCandidate](#melodycandidate) | Quiero ver el tiempo y la altura de la melodía antes de aplicarla | Revisa notas propuestas con ticks locales del clip y alturas MIDI. |
| [MelodyCoreOutput](#melodycoreoutput) | Quiero acceder al resultado y al Core original | Recibe entrada, Core actualizado, inspección y candidato verificado. |
| [MelodyGeneratedNote](#melodygeneratednote) | Quiero ver el tiempo y la altura de la melodía antes de aplicarla | Revisa notas propuestas con ticks locales del clip y alturas MIDI. |
| [MelodyGenerationContext](#melodygenerationcontext) | Quiero que el proveedor vea la identidad de origen y las alturas permitidas | Recibe la posición, tres alturas permitidas, PPQ y la identidad del Core. |
| [MelodyGenerationRequest](#melodygenerationrequest) | Quiero indicar el clip, la posición y el registro de la melodía | Pasa pista, clip, compás, fundamental MIDI, velocidad opcional y rangos protegidos. |
| [MelodyProvider](#melodyprovider) | Quiero que un proveedor propio elija cuatro notas del compás | Devuelve cuatro índices de alturas permitidas y la identidad del generador. |
| [MelodyProviderResult](#melodyproviderresult) | Quiero que un proveedor propio elija cuatro notas del compás | Devuelve cuatro índices de alturas permitidas y la identidad del generador. |
| [MusicalSnapshotProjection](#musicalsnapshotprojection) | Envía a una IA el estado musical de la producción actual. | Obtén una instantánea basada en la partitura, la expresión activa y el DSP. Para transferir todo el proyecto, usa el inventario completo. |
| [PhraseCandidate](#phrasecandidate) | Comparar las tres propuestas antes de aplicarlas | Consulta la identidad del Core original y el candidato de cada parte. |
| [PhraseCoreOutput](#phrasecoreoutput) | Inspeccionar el original y el Core con la edición conjunta | Recibe el Core para guardar, el original, la inspección y la frase verificada. |
| [PhraseGenerationRequest](#phrasegenerationrequest) | Elegir los tres destinos de generación en el mismo compás | Combina las solicitudes de melodía, bajo y ritmo en pistas distintas. |
| [PhraseProviders](#phraseproviders) | Cambiar el generador de una sola parte | Proporciona un proveedor para la parte elegida y usa los integrados para las demás. |
| [project_ostfp_musical_snapshot](#project_ostfp_musical_snapshot) | Envía a una IA el estado musical de la producción actual. | Obtén una instantánea basada en la partitura, la expresión activa y el DSP. Para transferir todo el proyecto, usa el inventario completo. |
| [read_draft_adoption](#read_draft_adoption) | Sigue la adopción de un candidato generado desde el estado inicial. | Crea un punto de control de adopción y lee después el estado guardado. |
| [read_generation_provider_submission](#read_generation_provider_submission) | Recuperar la respuesta perdida después de que el proveedor aceptara la solicitud de generación. | Leer el trabajo guardado que coincide con el solicitante autenticado y los bytes exactos de Submit para recuperar la respuesta sin iniciar otro trabajo. |
| [respond_generation_provider_job](#respond_generation_provider_job) | Responde a una consulta de estado o cancelación de un trabajo de generación. | El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación. |
| [restore_generation_provider_checkpoint](#restore_generation_provider_checkpoint) | Reanuda un servicio de generación tras una interrupción. | Guarda un punto de control y restaura los registros del servicio al reiniciar. |
| [RhythmCandidate](#rhythmcandidate) | Previsualizar la posición y las ranuras de batería antes de aplicar | Consulta el inicio, la duración y el Sound Slot ID del candidato. |
| [RhythmCoreOutput](#rhythmcoreoutput) | Inspeccionar la batería antes y después de aplicar el candidato verificado | Obtén el original, el Core actualizado, la inspección y el candidato verificado. |
| [RhythmGeneratedNote](#rhythmgeneratednote) | Previsualizar la posición y las ranuras de batería antes de aplicar | Consulta el inicio, la duración y el Sound Slot ID del candidato. |
| [RhythmGenerationContext](#rhythmgenerationcontext) | Proporcionar a un proveedor externo el alcance y los sonidos | Proporciona la identidad del Score original, la posición, el kit y las ranuras autorizadas. |
| [RhythmGenerationRequest](#rhythmgenerationrequest) | Elegir el clip, compás, kit y ranuras de batería | Indica la pista, el clip, el kit, los tres Sound Slot ID y la posición inicial. |
| [RhythmHit](#rhythmhit) | Elegir los golpes del kit con otro generador | Devuelve la posición de corchea y el índice de ranura de cada golpe. |
| [RhythmProvider](#rhythmprovider) | Elegir los golpes del kit con otro generador | Devuelve la posición de corchea y el índice de ranura de cada golpe. |
| [RhythmProviderResult](#rhythmproviderresult) | Elegir los golpes del kit con otro generador | Devuelve la posición de corchea y el índice de ranura de cada golpe. |
| [save_generation_provider_checkpoint](#save_generation_provider_checkpoint) | Reanuda un servicio de generación tras una interrupción. | Guarda un punto de control y restaura los registros del servicio al reiniciar. |
| [validate_baseline_active_generation_context](#validate_baseline_active_generation_context) | Comprueba que el Context de generación guardado sigue correspondiendo a la canción. | Consulta el resultado de la comprobación del Context activo y la ubicación de los problemas. |
| [validate_generation_candidate](#validate_generation_candidate) | Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo. | Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados. |
| [verify_draft_candidate_render_replacement](#verify_draft_candidate_render_replacement) | Revisa el impacto de sustituir un render antes de aceptar la propuesta. | Coteja las dependencias compatibles y las diferencias del paquete, incluido el audio guardado que se inspecciona. |
| [verify_draft_generation_note_scope](#verify_draft_generation_note_scope) | Comprueba que un arreglo candidato afecte solo al pasaje permitido. | Examina intervalos de notas o diferencias del paquete para decidir si aceptas el candidato. |
| [verify_draft_generation_outcome](#verify_draft_generation_outcome) | Registra qué candidato devolvió una solicitud de generación. | Crea un Outcome o verifícalo con la solicitud y los materiales candidatos aportados. |
| [verify_draft_generation_package_scope](#verify_draft_generation_package_scope) | Comprueba que un arreglo candidato afecte solo al pasaje permitido. | Examina intervalos de notas o diferencias del paquete para decidir si aceptas el candidato. |
| [verify_draft_generation_request](#verify_draft_generation_request) | Solicita generación para una canción y verifica su origen al recibirla. | Crea una Request o comprueba su correspondencia con el Context y el ZIP aportados. |
| [verify_draft_render_replacement_package_scope](#verify_draft_render_replacement_package_scope) | Revisa el impacto de sustituir un render antes de aceptar la propuesta. | Coteja las dependencias compatibles y las diferencias del paquete, incluido el audio guardado que se inspecciona. |
| [verify_generation_request_member](#verify_generation_request_member) | Compara una solicitud recibida por separado con la guardada en el paquete. | Coteja los bytes de Request en la ruta de miembro indicada expresamente. |

## adopt_draft_dsp_fallback_replacement

[EN](../../../../en/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement) · [JA](../../../../ja/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement) · [ZH](../../../../zh/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement)

**Cuándo usarla**　Adopta un candidato generado que utiliza un render de respaldo de DSP.

**Qué se obtiene**　Comprueba el recurso de respaldo y su vínculo antes de efectuar la adopción compatible.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Expresión y DSP](../../../../../OVERVIEW.es.md#sound)

Atomicamente adoptará una sustitución de retroceso de DSP portátil verificada y registrará su recepción.

~~~python
adopt_draft_dsp_fallback_replacement(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str) -> dict[str, object]
~~~

**Llamada** `adopt_draft_dsp_fallback_replacement(storage, namespace, max_bytes, adoption_id, source, expected, candidate, limits, alternative_id)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L101) · [Contrato de la operación](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adopt_draft_generation_candidate

[EN](../../../../en/sdk/reference/python/generation.md#adopt_draft_generation_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#adopt_draft_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#adopt_draft_generation_candidate)

**Cuándo usarla**　Incorpora al proyecto un candidato de generación ya revisado.

**Qué se obtiene**　Verifica las condiciones de adopción y obtén el estado resultante. Para solo inspeccionar el candidato, usa la validación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
adopt_draft_generation_candidate(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**Llamada** `adopt_draft_generation_candidate(storage, namespace, max_bytes, adoption_id, base, output, limits, request, outcome, max_document_bytes)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L66) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft_adoption_replay.py#L25)

## adopt_draft_render_replacement_candidate

[EN](../../../../en/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate)

**Cuándo usarla**　Sustituye un render antiguo por un candidato verificado.

**Qué se obtiene**　Obtén el estado de adopción del intercambio de render compatible.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Adopción explícita para un paquete con una sustitución de un solo Render verificada.

~~~python
adopt_draft_render_replacement_candidate(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int, previous_render_id: str, replacement_render_id: str) -> dict[str, object]
~~~

**Llamada** `adopt_draft_render_replacement_candidate(storage, namespace, max_bytes, adoption_id, base, output, limits, request, outcome, max_document_bytes, previous_render_id, replacement_render_id)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L81) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1390)

## AiConnectionManager

[EN](../../../../en/sdk/reference/python/generation.md#aiconnectionmanager) · [JA](../../../../ja/sdk/reference/python/generation.md#aiconnectionmanager) · [ZH](../../../../zh/sdk/reference/python/generation.md#aiconnectionmanager)

**Cuándo usarla**　Reutilizar una conexión de IA autorizada desde un DAW o plugin y consultar el mismo trabajo después de desconectarse.

**Qué se obtiene**　Verificar el llamador, el proveedor y el alcance para descartar respuestas tardías y evitar envíos duplicados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Extensiones de DAW](../../../../../OVERVIEW.es.md#daw-extensions)

Gestiona conexiones de IA autorizadas en un único bucle de eventos.

~~~python
AiConnectionManager
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self) -> None` | — |
| `connect(self, grant: _Grant, transport: _Transport) -> str` | Registrar el proveedor autorizado y el alcance para obtener un ID de conexión asociado al llamador. Registra un permiso autorizado y un adaptador asociado a su proveedor. |
| `disconnect(self, client_id: str, connection_id: str) -> None` | Revoca la conexión de inmediato. Los trabajos del proveedor pueden continuar. |
| `submit(self, client_id: str, connection_id: str, request: _Request, record_attempt: Callable[[_Attempt], Awaitable[bool]] \| None=None) -> _Job` | Enviar los datos aprobados y comprobar el estado del trabajo devuelto. Envía bytes inmutables cuya divulgación aprobó la aplicación. |
| `resume(self, client_id: str, connection_id: str, request: _Request, retained: _Attempt) -> _Job` | Recupera una solicitud registrada en una conexión recién autorizada sin volver a enviar Submit. |
| `status(self, client_id: str, connection_id: str, request_id: str) -> _Job` | Consultar la misma solicitud y el mismo trabajo del proveedor sin iniciar otra generación. Consulta la solicitud registrada a través de la misma ruta autorizada del proveedor. |
| `cancel(self, client_id: str, connection_id: str, request_id: str) -> _Job` | Pedir al proveedor que cancele y comprobar si confirmó la cancelación. Solicita la cancelación. Solo el estado cancelled del proveedor la confirma. |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_ai_connection.py#L80) · [Contrato de la operación](../../API_REFERENCE.md#manage-a-shared-ai-connection)

## attach_baseline_generation_context

[EN](../../../../en/sdk/reference/python/generation.md#attach_baseline_generation_context) · [JA](../../../../ja/sdk/reference/python/generation.md#attach_baseline_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#attach_baseline_generation_context)

**Cuándo usarla**　Entrega el Context de generación 5.4 junto con el proyecto.

**Qué se obtiene**　Obtén un paquete con el Context indicado que otra aplicación pueda volver a leer.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Conexión de un contexto recientemente autorado y una snapshot independiente ZIP a un padre 5.4.

~~~python
attach_baseline_generation_context(parent_source: bytes | bytearray, parent_limits: OstfpLimits, snapshot_source: bytes | bytearray, snapshot_limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int, document_path: str, snapshot_path: str, asset_id: str) -> BaselineGenerationContextAttachment
~~~

**Llamada** `attach_baseline_generation_context(parent_source, parent_limits, snapshot_source, snapshot_limits, identifier=identifier, context_id=context_id, snapshot_uri=snapshot_uri, max_document_bytes=max_document_bytes, document_path=document_path, snapshot_path=snapshot_path, asset_id=asset_id)`

**Devuelve** `BaselineGenerationContextAttachment`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L428) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_baseline_generation_context

[EN](../../../../en/sdk/reference/python/generation.md#author_baseline_generation_context) · [JA](../../../../ja/sdk/reference/python/generation.md#author_baseline_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_baseline_generation_context)

**Cuándo usarla**　Identifica la canción de entrada para un servicio de generación 5.4.

**Qué se obtiene**　Crea un Context vinculado a la instantánea de canción indicada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Escribe un nuevo contexto de música generativa independiente para una snapshot musical cerrada de 5.4.

~~~python
author_baseline_generation_context(source: bytes | bytearray, limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int) -> BaselineGenerationContext
~~~

**Llamada** `author_baseline_generation_context(source, limits, identifier=identifier, context_id=context_id, snapshot_uri=snapshot_uri, max_document_bytes=max_document_bytes)`

**Devuelve** `BaselineGenerationContext`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L392) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_draft_generation_candidate

[EN](../../../../en/sdk/reference/python/generation.md#author_draft_generation_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#author_draft_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_draft_generation_candidate)

**Cuándo usarla**　Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo.

**Qué se obtiene**　Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Empaquete un resultado propuesto y verifica su alcance de nota antes de devolver al candidato.

~~~python
author_draft_generation_candidate(base: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, proposed_score: bytes | bytearray, *, context_id: str, outcome_id: str, max_document_bytes: int, evidence_ids: dict[str, str] | None=None, archive_expression_reports: tuple[str, ...]=()) -> DraftGenerationCandidate
~~~

**Llamada** `author_draft_generation_candidate(base, limits, request, proposed_score, context_id=context_id, outcome_id=outcome_id, max_document_bytes=max_document_bytes, evidence_ids=evidence_ids, archive_expression_reports=archive_expression_reports)`

**Devuelve** `DraftGenerationCandidate`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L600) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1260)

## author_draft_generation_outcome

[EN](../../../../en/sdk/reference/python/generation.md#author_draft_generation_outcome) · [JA](../../../../ja/sdk/reference/python/generation.md#author_draft_generation_outcome) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_draft_generation_outcome)

**Cuándo usarla**　Registra qué candidato devolvió una solicitud de generación.

**Qué se obtiene**　Crea un Outcome o verifícalo con la solicitud y los materiales candidatos aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Enlazar una solicitud verificada a un proyecto de producción y contexto distinto.

~~~python
author_draft_generation_outcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, max_document_bytes: int, identifier: str) -> dict[str, object]
~~~

**Llamada** `author_draft_generation_outcome(base, output, limits, request, max_document_bytes, identifier)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L132) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1490)

## author_draft_generation_request

[EN](../../../../en/sdk/reference/python/generation.md#author_draft_generation_request) · [JA](../../../../ja/sdk/reference/python/generation.md#author_draft_generation_request) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_draft_generation_request)

**Cuándo usarla**　Solicita generación para una canción y verifica su origen al recibirla.

**Qué se obtiene**　Crea una Request o comprueba su correspondencia con el Context y el ZIP aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Conexión de un solo intervalo de trayectoria y puntuación a los bajos de contexto exactos.

~~~python
author_draft_generation_request(source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, max_document_bytes: int, *, identifier: str, track_id: str, start_tick: int, duration_ticks: int, instruction: str) -> dict[str, object]
~~~

**Llamada** `author_draft_generation_request(source, limits, context, max_document_bytes, identifier=identifier, track_id=track_id, start_tick=start_tick, duration_ticks=duration_ticks, instruction=instruction)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L17) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1312)

## BaselineActiveGenerationContextDiagnostic

[EN](../../../../en/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic) · [JA](../../../../ja/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic)

**Cuándo usarla**　Comprueba que el Context de generación guardado sigue correspondiendo a la canción.

**Qué se obtiene**　Consulta el resultado de la comprobación del Context activo y la ubicación de los problemas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
BaselineActiveGenerationContextDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L476)

## BaselineActiveGenerationContextValidation

[EN](../../../../en/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation) · [JA](../../../../ja/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation)

**Cuándo usarla**　Comprueba que el Context de generación guardado sigue correspondiendo a la canción.

**Qué se obtiene**　Consulta el resultado de la comprobación del Context activo y la ubicación de los problemas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
BaselineActiveGenerationContextValidation
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `status: str` | — |
| `diagnostics: tuple[BaselineActiveGenerationContextDiagnostic, ...]` | — |
| `document_path: str \| None` | — |
| `context_id: str \| None` | — |
| `snapshot_identity: ArtifactIdentity \| None` | — |
| `scope: str` | — |

**Usado por** [inspect_edition_generation_context](generation.md#inspect_edition_generation_context) · [validate_baseline_active_generation_context](generation.md#validate_baseline_active_generation_context)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L484)

## BaselineGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#baselinegenerationcontext) · [JA](../../../../ja/sdk/reference/python/generation.md#baselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselinegenerationcontext)

**Cuándo usarla**　Identifica la canción de entrada para un servicio de generación 5.4.

**Qué se obtiene**　Crea un Context vinculado a la instantánea de canción indicada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
BaselineGenerationContext
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `snapshot: ByteSequence` | — |
| `snapshot_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |

**Usado por** [author_baseline_generation_context](generation.md#author_baseline_generation_context)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L384)

## BaselineGenerationContextAttachment

[EN](../../../../en/sdk/reference/python/generation.md#baselinegenerationcontextattachment) · [JA](../../../../ja/sdk/reference/python/generation.md#baselinegenerationcontextattachment) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselinegenerationcontextattachment)

**Cuándo usarla**　Entrega el Context de generación 5.4 junto con el proyecto.

**Qué se obtiene**　Obtén un paquete con el Context indicado que otra aplicación pueda volver a leer.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
BaselineGenerationContextAttachment
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `snapshot_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**Usado por** [attach_baseline_generation_context](generation.md#attach_baseline_generation_context)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L420)

## BassCandidate

[EN](../../../../en/sdk/reference/python/generation.md#basscandidate) · [JA](../../../../ja/sdk/reference/python/generation.md#basscandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#basscandidate)

**Cuándo usarla**　Previsualizar la posición y altura del bajo antes de aplicar el candidato.

**Qué se obtiene**　Consulta el inicio y la duración en ticks del clip y la altura MIDI.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
BassCandidate
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `request_id: str` | — |
| `context: BassGenerationContext` | — |
| `provider: BassProviderResult` | — |
| `notes: tuple[BassGeneratedNote, ...]` | — |

**Usado por** [generate_bass](generation.md#generate_bass) · [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L56)

## BassCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#basscoreoutput) · [JA](../../../../ja/sdk/reference/python/generation.md#basscoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#basscoreoutput)

**Cuándo usarla**　Inspeccionar el Core con bajo y la entrada original.

**Qué se obtiene**　Obtén el original, el Core actualizado, la inspección y el candidato verificado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
BassCoreOutput
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: BassCandidate` | — |

**Usado por** [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L64)

## BassGeneratedNote

[EN](../../../../en/sdk/reference/python/generation.md#bassgeneratednote) · [JA](../../../../ja/sdk/reference/python/generation.md#bassgeneratednote) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassgeneratednote)

**Cuándo usarla**　Previsualizar la posición y altura del bajo antes de aplicar el candidato.

**Qué se obtiene**　Consulta el inicio y la duración en ticks del clip y la altura MIDI.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Una nota con inicio y duración en ticks relativos al clip.

~~~python
BassGeneratedNote
~~~

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L51)

## BassGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#bassgenerationcontext) · [JA](../../../../ja/sdk/reference/python/generation.md#bassgenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassgenerationcontext)

**Cuándo usarla**　Proporcionar al proveedor externo las alturas de bajo permitidas.

**Qué se obtiene**　Obtén la identidad del Score original, la fundamental y quinta, el compás, la posición del clip y PPQ.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
BassGenerationContext
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `clip_start_tick: int` | — |
| `ppq: int` | — |
| `bass_pitches: tuple[int, int]` | — |
| `beats_per_bar: int \| None` | — |
| `meter: Literal['6/8'] \| None` | — |
| `beat_ticks: int \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L27)

## BassGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#bassgenerationrequest) · [JA](../../../../ja/sdk/reference/python/generation.md#bassgenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassgenerationrequest)

**Cuándo usarla**　Especificar la posición y la fundamental del bajo.

**Qué se obtiene**　Indica la pista existente, el clip vacío, el inicio del compás y la fundamental MIDI.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
BassGenerationRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `root_pitch: int` | — |
| `velocity: int \| None` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |

**Usado por** [generate_bass](generation.md#generate_bass) · [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L16)

## BassProvider

[EN](../../../../en/sdk/reference/python/generation.md#bassprovider) · [JA](../../../../ja/sdk/reference/python/generation.md#bassprovider) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassprovider)

**Cuándo usarla**　Elegir las tres notas de bajo con un generador externo.

**Qué se obtiene**　Identifica el generador y devuelve el índice de fundamental o quinta en cada posición.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
BassProvider = Callable[[BassGenerationContext], BassProviderResult]
~~~

**Usado por** [generate_bass](generation.md#generate_bass)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L47)

## BassProviderResult

[EN](../../../../en/sdk/reference/python/generation.md#bassproviderresult) · [JA](../../../../ja/sdk/reference/python/generation.md#bassproviderresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassproviderresult)

**Cuándo usarla**　Elegir las tres notas de bajo con un generador externo.

**Qué se obtiene**　Identifica el generador y devuelve el índice de fundamental o quinta en cada posición.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
BassProviderResult
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `pitch_indices: tuple[int, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L41)

## CandidateGenerationInput

[EN](../../../../en/sdk/reference/python/generation.md#candidategenerationinput) · [JA](../../../../ja/sdk/reference/python/generation.md#candidategenerationinput) · [ZH](../../../../zh/sdk/reference/python/generation.md#candidategenerationinput)

**Cuándo usarla**　Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación.

**Qué se obtiene**　Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
CandidateGenerationInput
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `project: OstfpInspection` | — |
| `context_id: str` | — |
| `context_path: str` | — |
| `context: ByteSequence` | — |
| `archive_identity: ArtifactIdentity` | — |
| `context_identity: ArtifactIdentity` | — |
| `scope: str` | — |

**Usado por** [inspect_candidate_generation_input](generation.md#inspect_candidate_generation_input)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L32)

## CandidateRenderDependency

[EN](../../../../en/sdk/reference/python/generation.md#candidaterenderdependency) · [JA](../../../../ja/sdk/reference/python/generation.md#candidaterenderdependency) · [ZH](../../../../zh/sdk/reference/python/generation.md#candidaterenderdependency)

**Cuándo usarla**　Comprueba de qué recursos y documentos depende un render candidato.

**Qué se obtiene**　Enumera las dependencias referenciadas para elegir qué aportar a la verificación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~python
CandidateRenderDependency
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `render_id: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `previous_score_sha256: str` | — |
| `candidate_score_sha256: str` | — |
| `output_asset_id: str` | — |
| `output_identity: ArtifactIdentity` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L363)

## commit_generation_provider_candidate

[EN](../../../../en/sdk/reference/python/generation.md#commit_generation_provider_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#commit_generation_provider_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#commit_generation_provider_candidate)

**Cuándo usarla**　Registra el candidato en el trabajo antes de devolverlo desde el servicio.

**Qué se obtiene**　Obtén el resultado confirmado y entrega el candidato vinculado a su solicitud.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compromete a un candidato verificado y su siguiente estado de trabajo en curso como una revisión.

~~~python
commit_generation_provider_candidate(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, job_id: str, publication: bytes | bytearray, result_project: bytes | bytearray, state_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderCandidateResult
~~~

**Llamada** `commit_generation_provider_candidate(storage, storage_key, expected_revision, service_namespace, requester, job_id, publication, result_project, state_message_id, max_bytes, max_message_bytes, limits)`

**Devuelve** `GenerationProviderCandidateResult`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2657) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## commit_generation_provider_job_state

[EN](../../../../en/sdk/reference/python/generation.md#commit_generation_provider_job_state) · [JA](../../../../ja/sdk/reference/python/generation.md#commit_generation_provider_job_state) · [ZH](../../../../zh/sdk/reference/python/generation.md#commit_generation_provider_job_state)

**Cuándo usarla**　Confirma avances o el estado terminal en un servicio de generación.

**Qué se obtiene**　Obtén la actualización confirmada para consultas posteriores.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Comprende una actualización de trabajadores confiables. La publicación y la cancelación utilizan sus operaciones dedicadas.

~~~python
commit_generation_provider_job_state(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, job_id: str, message: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderJobStateResult
~~~

**Llamada** `commit_generation_provider_job_state(storage, storage_key, expected_revision, service_namespace, requester, job_id, message, max_bytes, max_message_bytes, limits)`

**Devuelve** `GenerationProviderJobStateResult`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2813) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L142)

## commit_generation_provider_submit

[EN](../../../../en/sdk/reference/python/generation.md#commit_generation_provider_submit) · [JA](../../../../ja/sdk/reference/python/generation.md#commit_generation_provider_submit) · [ZH](../../../../zh/sdk/reference/python/generation.md#commit_generation_provider_submit)

**Cuándo usarla**　Registra una solicitud aceptada por el servicio de generación.

**Qué se obtiene**　Obtén el resultado de recepción confirmado para consultar después el trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compromete una presentación aprobada antes de exponer su aceptación o respuesta replicada.

~~~python
commit_generation_provider_submit(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None, service_namespace: str, requester: str, submit: GenerationSubmitBinding, request_path: str, proposed_job_id: str, response_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderSubmitResult
~~~

**Llamada** `commit_generation_provider_submit(storage, storage_key, expected_revision, service_namespace, requester, submit, request_path, proposed_job_id, response_message_id, max_bytes, max_message_bytes, limits)`

**Devuelve** `GenerationProviderSubmitResult`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2595) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L58)

## compare_candidate_frame_duration_limit

[EN](../../../../en/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit) · [JA](../../../../ja/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit) · [ZH](../../../../zh/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit)

**Cuándo usarla**　Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.

**Qué se obtiene**　Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compare Frames de fuente de audio PCM vinculado con un límite de oferta decimal literal.

~~~python
compare_candidate_frame_duration_limit(archive: bytes | bytearray, limits: OstfpLimits, offer: bytes | bytearray, max_document_bytes: int, *, asset_id: str, start_frame: int, frame_count: int) -> str
~~~

**Llamada** `compare_candidate_frame_duration_limit(archive, limits, offer, max_document_bytes, asset_id=asset_id, start_frame=start_frame, frame_count=frame_count)`

**Devuelve** `str`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1851) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L461)

## compare_candidate_source_duration_limit

[EN](../../../../en/sdk/reference/python/generation.md#compare_candidate_source_duration_limit) · [JA](../../../../ja/sdk/reference/python/generation.md#compare_candidate_source_duration_limit) · [ZH](../../../../zh/sdk/reference/python/generation.md#compare_candidate_source_duration_limit)

**Cuándo usarla**　Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.

**Qué se obtiene**　Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compare el rango de puntaje de fuente de un candidato con el límite de oferta decimal literal.

~~~python
compare_candidate_source_duration_limit(score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, start_tick: int, duration_ticks: int) -> str
~~~

**Llamada** `compare_candidate_source_duration_limit(score, offer, max_document_bytes, start_tick=start_tick, duration_ticks=duration_ticks)`

**Devuelve** `str`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1831) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L415)

## compare_draft_visit_duration_limit

[EN](../../../../en/sdk/reference/python/generation.md#compare_draft_visit_duration_limit) · [JA](../../../../ja/sdk/reference/python/generation.md#compare_draft_visit_duration_limit) · [ZH](../../../../zh/sdk/reference/python/generation.md#compare_draft_visit_duration_limit)

**Cuándo usarla**　Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.

**Qué se obtiene**　Compara el límite con fotogramas, un intervalo de la partitura o una Visit de ejecución según el reloj admitido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Compare un proyecto de rango de visita final con el límite de duración decimal literal de una oferta.

~~~python
compare_draft_visit_duration_limit(score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, performance_plan_id: str, visit_id: str, start_tick: int, duration_ticks: int) -> str
~~~

**Llamada** `compare_draft_visit_duration_limit(score, offer, max_document_bytes, performance_plan_id=performance_plan_id, visit_id=visit_id, start_tick=start_tick, duration_ticks=duration_ticks)`

**Devuelve** `str`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1869) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L418)

## correlate_generation_candidate

[EN](../../../../en/sdk/reference/python/generation.md#correlate_generation_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#correlate_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#correlate_generation_candidate)

**Cuándo usarla**　Comprueba que un arreglo candidato procede del trabajo esperado.

**Qué se obtiene**　Compara la identidad del candidato con la solicitud y el trabajo originales.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Corroborate entrega contra un trabajo retenido sin inventar un snapshot perdido.

~~~python
correlate_generation_candidate(candidate: GenerationCandidateBinding, job: GenerationJobSnapshot, prior: GenerationCandidateBinding | None=None) -> GenerationCandidateCorrelation
~~~

**Llamada** `correlate_generation_candidate(candidate, job, prior)`

**Devuelve** `GenerationCandidateCorrelation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2298) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_generation_exchange.py#L51)

## correlate_generation_offer

[EN](../../../../en/sdk/reference/python/generation.md#correlate_generation_offer) · [JA](../../../../ja/sdk/reference/python/generation.md#correlate_generation_offer) · [ZH](../../../../zh/sdk/reference/python/generation.md#correlate_generation_offer)

**Cuándo usarla**　Coteja las condiciones ofrecidas por un servicio con una solicitud.

**Qué se obtiene**　Usa el resultado de la comparación de capacidades para elegir el destino.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Corroborate la capacidad exata seleccionada y una oferta contra las pruebas de descubrimiento.

~~~python
correlate_generation_offer(discovery: GenerationCapabilities, submit: GenerationSubmitBinding) -> GenerationOfferCorrelation
~~~

**Llamada** `correlate_generation_offer(discovery, submit)`

**Devuelve** `GenerationOfferCorrelation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1742) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_generation_exchange.py#L42)

## create_generation_exchange_ai_adapter

[EN](../../../../en/sdk/reference/python/generation.md#create_generation_exchange_ai_adapter) · [JA](../../../../ja/sdk/reference/python/generation.md#create_generation_exchange_ai_adapter) · [ZH](../../../../zh/sdk/reference/python/generation.md#create_generation_exchange_ai_adapter)

**Cuándo usarla**　Enviar una solicitud de Generation Exchange aprobada mediante una conexión de IA compartida.

**Qué se obtiene**　Crear un adaptador que envíe un Submit fijo y compruebe el estado y la cancelación de la misma solicitud.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Extensiones de DAW](../../../../../OVERVIEW.es.md#daw-extensions)

Asocia un Submit fijo y autorizado de Generation Exchange 1.1 con un adaptador.

~~~python
create_generation_exchange_ai_adapter(binding: GenerationSubmitBinding, scope_id: str, max_message_bytes: int, exchange: Callable[[ByteSequence], Awaitable[ByteSequence]], next_message_id: Callable[[], str], recover_submission: Callable[[ByteSequence], Awaitable[ByteSequence | None]] | None=None) -> _Transport
~~~

**Llamada** `create_generation_exchange_ai_adapter(binding, scope_id, max_message_bytes, exchange, next_message_id, recover_submission)`

**Devuelve** `_Transport`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_ai_adapter.py#L20) · [Contrato de la operación](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L90)

## DraftAdoptionCheckpoint

[EN](../../../../en/sdk/reference/python/generation.md#draftadoptioncheckpoint) · [JA](../../../../ja/sdk/reference/python/generation.md#draftadoptioncheckpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftadoptioncheckpoint)

**Cuándo usarla**　Sigue la adopción de un candidato generado desde el estado inicial.

**Qué se obtiene**　Crea un punto de control de adopción y lee después el estado guardado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
DraftAdoptionCheckpoint
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `revision: str` | — |
| `project: ByteSequence` | — |
| `receipts: tuple[dict[str, object], ...]` | — |

**Usado por** [read_draft_adoption](generation.md#read_draft_adoption)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L26)

## DraftCandidateRenderDependencies

[EN](../../../../en/sdk/reference/python/generation.md#draftcandidaterenderdependencies) · [JA](../../../../ja/sdk/reference/python/generation.md#draftcandidaterenderdependencies) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftcandidaterenderdependencies)

**Cuándo usarla**　Comprueba de qué recursos y documentos depende un render candidato.

**Qué se obtiene**　Enumera las dependencias referenciadas para elegir qué aportar a la verificación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~python
DraftCandidateRenderDependencies
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `original_score_identity: ArtifactIdentity` | — |
| `candidate_score_identity: ArtifactIdentity` | — |
| `dependencies: tuple[CandidateRenderDependency, ...]` | — |
| `scope: str` | — |

**Usado por** [inspect_draft_candidate_render_dependencies](generation.md#inspect_draft_candidate_render_dependencies)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L374)

## DraftCandidateRenderReplacementVerification

[EN](../../../../en/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification) · [JA](../../../../ja/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification)

**Cuándo usarla**　Revisa el impacto de sustituir un render antes de aceptar la propuesta.

**Qué se obtiene**　Coteja las dependencias compatibles y las diferencias del paquete, incluido el audio guardado que se inspecciona.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

~~~python
DraftCandidateRenderReplacementVerification
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `previous_render_id: str` | — |
| `replacement_render_id: str` | — |
| `document_path: str` | — |
| `score_identity: ArtifactIdentity` | — |
| `previous_asset_id: str` | — |
| `previous_identity: ArtifactIdentity` | — |
| `asset_id: str` | — |
| `output_identity: ArtifactIdentity` | — |
| `source_identity: ArtifactIdentity` | — |
| `candidate_identity: ArtifactIdentity` | — |
| `scope: str` | — |

**Usado por** [verify_draft_candidate_render_replacement](generation.md#verify_draft_candidate_render_replacement)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L417)

## DraftCandidateReportReissueError

[EN](../../../../en/sdk/reference/python/generation.md#draftcandidatereportreissueerror) · [JA](../../../../ja/sdk/reference/python/generation.md#draftcandidatereportreissueerror) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftcandidatereportreissueerror)

**Cuándo usarla**　Averigua por qué no se puede reemitir el informe del candidato de sustitución.

**Qué se obtiene**　Distingue en el cliente los errores que impidieron la reemisión.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
DraftCandidateReportReissueError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, document_path: str, fields: tuple[str, ...]) -> None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L576) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## DraftGenerationArtifacts

[EN](../../../../en/sdk/reference/python/generation.md#draftgenerationartifacts) · [JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationartifacts) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationartifacts)

**Cuándo usarla**　Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo.

**Qué se obtiene**　Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
DraftGenerationArtifacts
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `project: bytes \| bytearray` | — |
| `context: bytes \| bytearray` | — |

**Usado por** [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) · [author_draft_generation_candidate](generation.md#author_draft_generation_candidate) · [author_draft_generation_outcome](generation.md#author_draft_generation_outcome) · [verify_draft_generation_note_scope](generation.md#verify_draft_generation_note_scope)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L127)

## DraftGenerationCandidate

[EN](../../../../en/sdk/reference/python/generation.md#draftgenerationcandidate) · [JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationcandidate)

**Cuándo usarla**　Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo.

**Qué se obtiene**　Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
DraftGenerationCandidate
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `candidate: ByteSequence` | — |
| `context: ByteSequence` | — |
| `outcome: ByteSequence` | — |
| `verification: dict[str, object]` | — |

**Usado por** [author_draft_generation_candidate](generation.md#author_draft_generation_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L355)

## DraftGenerationOutcomeVerification

[EN](../../../../en/sdk/reference/python/generation.md#draftgenerationoutcomeverification) · [JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationoutcomeverification) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationoutcomeverification)

**Cuándo usarla**　Registra qué candidato devolvió una solicitud de generación.

**Qué se obtiene**　Crea un Outcome o verifícalo con la solicitud y los materiales candidatos aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
DraftGenerationOutcomeVerification
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `verified_request: DraftGenerationRequestVerification` | — |
| `output_project: OstfpInspection` | — |

**Usado por** [verify_draft_generation_outcome](generation.md#verify_draft_generation_outcome)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L161)

## DraftGenerationRequestVerification

[EN](../../../../en/sdk/reference/python/generation.md#draftgenerationrequestverification) · [JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationrequestverification) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationrequestverification)

**Cuándo usarla**　Solicita generación para una canción y verifica su origen al recibirla.

**Qué se obtiene**　Crea una Request o comprueba su correspondencia con el Context y el ZIP aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
DraftGenerationRequestVerification
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `project: OstfpInspection` | — |

**Usado por** [verify_draft_generation_request](generation.md#verify_draft_generation_request)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L98)

## generate_bass

[EN](../../../../en/sdk/reference/python/generation.md#generate_bass) · [JA](../../../../ja/sdk/reference/python/generation.md#generate_bass) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_bass)

**Cuándo usarla**　Proponer un compás de bajo en el clip seleccionado.

**Qué se obtiene**　Recibe una blanca y dos negras a partir de la fundamental indicada y la quinta escrita.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Propone un patrón de tónica y quinta para un Bass Clip vacío en compás fijo de 3/4, 4/4 o 6/8.

~~~python
generate_bass(source: bytes, request: BassGenerationRequest, max_byte_length: int, provider: BassProvider | None=None) -> BassCandidate
~~~

**Llamada** `generate_bass(source, request, max_byte_length, provider)`

**Devuelve** `BassCandidate`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L106) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-bass.py#L21)

## generate_harmony

[EN](../../../../en/sdk/reference/python/generation.md#generate_harmony) · [JA](../../../../ja/sdk/reference/python/generation.md#generate_harmony) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_harmony)

**Cuándo usarla**　Proponer una progresión sin conexión para cuatro compases vacíos.

**Qué se obtiene**　Obtén cuatro acordes en una tonalidad mayor explícita. Un proveedor externo usa la misma representación Core.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Propón cuatro acordes con la receta local o el proveedor del llamador.

~~~python
generate_harmony(source: bytes, request: HarmonyGenerationRequest, max_byte_length: int, provider: HarmonyProvider | None=None) -> HarmonyCandidate
~~~

**Llamada** `generate_harmony(source, request, max_byte_length, provider)`

**Devuelve** `HarmonyCandidate`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L238) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.py#L72)

## generate_melody

[EN](../../../../en/sdk/reference/python/generation.md#generate_melody) · [JA](../../../../ja/sdk/reference/python/generation.md#generate_melody) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_melody)

**Cuándo usarla**　Quiero proponer un compás de melodía en un clip vacío existente.

**Qué se obtiene**　Recibe cuatro negras a partir del acorde y registro elegidos.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Propone un Note por pulso en un Clip melódico vacío en compás fijo de 3/4, 4/4 o 6/8.

~~~python
generate_melody(source: bytes, request: MelodyGenerationRequest, max_byte_length: int, provider: MelodyProvider | None=None) -> MelodyCandidate
~~~

**Llamada** `generate_melody(source, request, max_byte_length, provider)`

**Devuelve** `MelodyCandidate`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L267) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-melody.py#L24)

## generate_phrase

[EN](../../../../en/sdk/reference/python/generation.md#generate_phrase) · [JA](../../../../ja/sdk/reference/python/generation.md#generate_phrase) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_phrase)

**Cuándo usarla**　Proponer tres partes juntas en un compás.

**Qué se obtiene**　Recibe candidatos de melodía, bajo y ritmo vinculados al mismo Core original.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Genera candidatos de melodía, bajo y ritmo en el mismo compás escrito.

~~~python
generate_phrase(source: bytes, request: PhraseGenerationRequest, max_byte_length: int, providers: PhraseProviders | None=None) -> PhraseCandidate
~~~

**Llamada** `generate_phrase(source, request, max_byte_length, providers)`

**Devuelve** `PhraseCandidate`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L69) · [Contrato de la operación](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.py#L103)

## generate_rhythm

[EN](../../../../en/sdk/reference/python/generation.md#generate_rhythm) · [JA](../../../../ja/sdk/reference/python/generation.md#generate_rhythm) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_rhythm)

**Cuándo usarla**　Generar un compás de ritmo para el kit seleccionado.

**Qué se obtiene**　Indica las ranuras de bombo, caja y charles y recibe notas candidatas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Propone un compás de ritmo para tres ranuras explícitas del kit.

~~~python
generate_rhythm(source: bytes, request: RhythmGenerationRequest, max_byte_length: int, provider: RhythmProvider | None=None) -> RhythmCandidate
~~~

**Llamada** `generate_rhythm(source, request, max_byte_length, provider)`

**Devuelve** `RhythmCandidate`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L162) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-rhythm.py#L21)

## GenerationCancellationReply

[EN](../../../../en/sdk/reference/python/generation.md#generationcancellationreply) · [JA](../../../../ja/sdk/reference/python/generation.md#generationcancellationreply) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcancellationreply)

**Cuándo usarla**　Responde a una consulta de estado o cancelación de un trabajo de generación.

**Qué se obtiene**　El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationCancellationReply
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original_request: ByteSequence` | — |
| `disposition: str` | — |
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**Usado por** [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2212)

## GenerationCandidateBinding

[EN](../../../../en/sdk/reference/python/generation.md#generationcandidatebinding) · [JA](../../../../ja/sdk/reference/python/generation.md#generationcandidatebinding) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcandidatebinding)

**Cuándo usarla**　Comprueba que un arreglo candidato procede del trabajo esperado.

**Qué se obtiene**　Compara la identidad del candidato con la solicitud y el trabajo originales.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationCandidateBinding
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `artifact: GenerationProjectArtifactInspection` | — |
| `published_at_sequence: int` | — |
| `candidate_id: str` | — |
| `job_id: str` | — |
| `request_id: str` | — |
| `request_sha256: str` | — |
| `base_context_bytes: ByteSequence` | — |
| `output_context_bytes: ByteSequence` | — |
| `base_context: OstfpInspection` | — |
| `output_context: OstfpInspection` | — |
| `active_context_status: str` | — |
| `base_context_status: str` | — |
| `output_selections: tuple[GenerationOutputSelection, ...]` | — |
| `missing_required_output_ids: tuple[object, ...]` | — |
| `resource_bindings: tuple[GenerationResourceBinding, ...]` | — |

**Usado por** [correlate_generation_candidate](generation.md#correlate_generation_candidate) · [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding) · [inspect_generation_client_job](generation.md#inspect_generation_client_job) · [inspect_generation_job_history](generation.md#inspect_generation_job_history) · [validate_generation_candidate](generation.md#validate_generation_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L336)

## GenerationCandidateCorrelation

[EN](../../../../en/sdk/reference/python/generation.md#generationcandidatecorrelation) · [JA](../../../../ja/sdk/reference/python/generation.md#generationcandidatecorrelation) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcandidatecorrelation)

**Cuándo usarla**　Comprueba que un arreglo candidato procede del trabajo esperado.

**Qué se obtiene**　Compara la identidad del candidato con la solicitud y el trabajo originales.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationCandidateCorrelation
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `status: str` | — |
| `candidate: GenerationCandidateBinding` | — |
| `job: GenerationJobSnapshot` | — |

**Usado por** [correlate_generation_candidate](generation.md#correlate_generation_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2292)

## GenerationCandidateDiagnostic

[EN](../../../../en/sdk/reference/python/generation.md#generationcandidatediagnostic) · [JA](../../../../ja/sdk/reference/python/generation.md#generationcandidatediagnostic) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcandidatediagnostic)

**Cuándo usarla**　Muestra al usuario un fallo de generación o un problema del candidato.

**Qué se obtiene**　Lee los diagnósticos de la notificación o del candidato y muéstralos junto al trabajo o candidato correspondiente.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationCandidateDiagnostic
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `code: str` | — |
| `severity: str` | — |
| `status: str` | — |
| `output_id: object` | — |
| `requirement_id: object` | — |
| `pointer: str \| None` | — |
| `evidence_index: int \| None` | — |

**Usado por** [validate_generation_candidate](generation.md#validate_generation_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1394)

## GenerationCapabilities

[EN](../../../../en/sdk/reference/python/generation.md#generationcapabilities) · [JA](../../../../ja/sdk/reference/python/generation.md#generationcapabilities) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcapabilities)

**Cuándo usarla**　Elige un servicio al que enviar la solicitud de generación.

**Qué se obtiene**　Lee las funciones y condiciones declaradas por el proveedor.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationCapabilities
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original_request: ByteSequence` | — |
| `original_reply: ByteSequence` | — |
| `coverage: str` | — |
| `capability_ids: tuple[str, ...]` | — |

**Usado por** [correlate_generation_offer](generation.md#correlate_generation_offer) · [inspect_generation_capabilities](generation.md#inspect_generation_capabilities)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1650)

## GenerationClientJob

[EN](../../../../en/sdk/reference/python/generation.md#generationclientjob) · [JA](../../../../ja/sdk/reference/python/generation.md#generationclientjob) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationclientjob)

**Cuándo usarla**　Sigue un trabajo de generación desde un cliente o servicio.

**Qué se obtiene**　Conserva la asociación entre solicitudes y trabajos al procesar estados y respuestas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationClientJob
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `history: GenerationJobHistory` | — |
| `diagnostics: tuple[GenerationDiagnosticNotice, ...]` | — |

**Usado por** [inspect_generation_client_job](generation.md#inspect_generation_client_job)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2444)

## GenerationDiagnosticNotice

[EN](../../../../en/sdk/reference/python/generation.md#generationdiagnosticnotice) · [JA](../../../../ja/sdk/reference/python/generation.md#generationdiagnosticnotice) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationdiagnosticnotice)

**Cuándo usarla**　Muestra al usuario un fallo de generación o un problema del candidato.

**Qué se obtiene**　Lee los diagnósticos de la notificación o del candidato y muéstralos junto al trabajo o candidato correspondiente.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationDiagnosticNotice
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `job_id: str \| None` | — |
| `request_sha256: str \| None` | — |
| `diagnostics: tuple[GenerationWireDiagnostic, ...]` | — |

**Usado por** [inspect_generation_diagnostic](generation.md#inspect_generation_diagnostic)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2392)

## GenerationJobHistory

[EN](../../../../en/sdk/reference/python/generation.md#generationjobhistory) · [JA](../../../../ja/sdk/reference/python/generation.md#generationjobhistory) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobhistory)

**Cuándo usarla**　Rastrea los cambios de estado de un trabajo de generación.

**Qué se obtiene**　Lee las transiciones registradas, las actualizaciones intermedias y el resultado final.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationJobHistory
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `current: GenerationJobSnapshot` | — |
| `snapshots: tuple[GenerationJobSnapshot, ...]` | — |
| `candidates: tuple[GenerationCandidateCorrelation, ...]` | — |
| `missing_publication_ids: tuple[str, ...]` | — |

**Usado por** [inspect_generation_job_history](generation.md#inspect_generation_job_history)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2325)

## GenerationJobProgress

[EN](../../../../en/sdk/reference/python/generation.md#generationjobprogress) · [JA](../../../../ja/sdk/reference/python/generation.md#generationjobprogress) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobprogress)

**Cuándo usarla**　Muestra el progreso de un trabajo de generación prolongado.

**Qué se obtiene**　Lee el estado, el progreso y las novedades del trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationJobProgress
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `phase_id: str` | — |
| `completed_units: int` | — |
| `total_units: int` | — |
| `unit: str` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1447)

## GenerationJobSnapshot

[EN](../../../../en/sdk/reference/python/generation.md#generationjobsnapshot) · [JA](../../../../ja/sdk/reference/python/generation.md#generationjobsnapshot) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobsnapshot)

**Cuándo usarla**　Muestra el progreso de un trabajo de generación prolongado.

**Qué se obtiene**　Lee el estado, el progreso y las novedades del trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationJobSnapshot
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `job_id: str` | — |
| `request_id: str` | — |
| `request_sha256: str` | — |
| `sequence: int` | — |
| `state: str` | — |
| `cancellation_requested: bool` | — |
| `candidate_ids: tuple[str, ...]` | — |
| `progress: GenerationJobProgress \| None` | — |

**Usado por** [correlate_generation_candidate](generation.md#correlate_generation_candidate) · [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) · [inspect_generation_client_job](generation.md#inspect_generation_client_job) · [inspect_generation_job_history](generation.md#inspect_generation_job_history) · [inspect_generation_job_state](generation.md#inspect_generation_job_state)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1455)

## GenerationJobUpdate

[EN](../../../../en/sdk/reference/python/generation.md#generationjobupdate) · [JA](../../../../ja/sdk/reference/python/generation.md#generationjobupdate) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobupdate)

**Cuándo usarla**　Muestra el progreso de un trabajo de generación prolongado.

**Qué se obtiene**　Lee el estado, el progreso y las novedades del trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationJobUpdate
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**Usado por** [inspect_generation_job_state](generation.md#inspect_generation_job_state)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1475)

## GenerationOfferCorrelation

[EN](../../../../en/sdk/reference/python/generation.md#generationoffercorrelation) · [JA](../../../../ja/sdk/reference/python/generation.md#generationoffercorrelation) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationoffercorrelation)

**Cuándo usarla**　Coteja las condiciones ofrecidas por un servicio con una solicitud.

**Qué se obtiene**　Usa el resultado de la comparación de capacidades para elegir el destino.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationOfferCorrelation
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `capability_id: object` | — |
| `offer_id: object` | — |
| `status: str` | — |
| `findings: tuple[GenerationOfferFinding, ...]` | — |
| `resource_ids: tuple[str, ...]` | — |

**Usado por** [correlate_generation_offer](generation.md#correlate_generation_offer)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1665)

## GenerationProjectArtifactInspection

[EN](../../../../en/sdk/reference/python/generation.md#generationprojectartifactinspection) · [JA](../../../../ja/sdk/reference/python/generation.md#generationprojectartifactinspection) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprojectartifactinspection)

**Cuándo usarla**　Examina los materiales de proyecto referenciados en un intercambio de generación.

**Qué se obtiene**　Examina los materiales aportados para cotejarlos con las referencias del candidato o la solicitud.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationProjectArtifactInspection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `archive_identity: ArtifactIdentity` | — |
| `project: OstfpInspection` | — |

**Usado por** [inspect_generation_project_artifact](generation.md#inspect_generation_project_artifact) · [verify_generation_request_member](generation.md#verify_generation_request_member)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L39)

## GenerationProviderCandidateResult

[EN](../../../../en/sdk/reference/python/generation.md#generationprovidercandidateresult) · [JA](../../../../ja/sdk/reference/python/generation.md#generationprovidercandidateresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprovidercandidateresult)

**Cuándo usarla**　Registra el candidato en el trabajo antes de devolverlo desde el servicio.

**Qué se obtiene**　Obtén el resultado confirmado y entrega el candidato vinculado a su solicitud.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationProviderCandidateResult
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `publication: ByteSequence \| None` | — |
| `job_state: ByteSequence \| None` | — |

**Usado por** [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2649)

## GenerationProviderCheckpoint

[EN](../../../../en/sdk/reference/python/generation.md#generationprovidercheckpoint) · [JA](../../../../ja/sdk/reference/python/generation.md#generationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprovidercheckpoint)

**Cuándo usarla**　Reanuda un servicio de generación tras una interrupción.

**Qué se obtiene**　Guarda un punto de control y restaura los registros del servicio al reiniciar.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationProviderCheckpoint
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `ledger: GenerationSubmissionLedger` | — |
| `jobs: tuple[GenerationProviderJob, ...]` | — |

**Usado por** [restore_generation_provider_checkpoint](generation.md#restore_generation_provider_checkpoint)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2472)

## GenerationProviderJob

[EN](../../../../en/sdk/reference/python/generation.md#generationproviderjob) · [JA](../../../../ja/sdk/reference/python/generation.md#generationproviderjob) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationproviderjob)

**Cuándo usarla**　Sigue un trabajo de generación desde un cliente o servicio.

**Qué se obtiene**　Conserva la asociación entre solicitudes y trabajos al procesar estados y respuestas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationProviderJob
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `requester: str` | — |
| `request_path: str` | — |
| `submit: GenerationSubmitBinding` | — |
| `history: GenerationJobHistory` | — |

**Usado por** [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2464)

## GenerationProviderJobStateResult

[EN](../../../../en/sdk/reference/python/generation.md#generationproviderjobstateresult) · [JA](../../../../ja/sdk/reference/python/generation.md#generationproviderjobstateresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationproviderjobstateresult)

**Cuándo usarla**　Confirma avances o el estado terminal en un servicio de generación.

**Qué se obtiene**　Obtén la actualización confirmada para consultas posteriores.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationProviderJobStateResult
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `job_state: ByteSequence \| None` | — |

**Usado por** [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2806)

## GenerationProviderSubmitResult

[EN](../../../../en/sdk/reference/python/generation.md#generationprovidersubmitresult) · [JA](../../../../ja/sdk/reference/python/generation.md#generationprovidersubmitresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprovidersubmitresult)

**Cuándo usarla**　Registra una solicitud aceptada por el servicio de generación.

**Qué se obtiene**　Obtén el resultado de recepción confirmado para consultar después el trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationProviderSubmitResult
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `response: ByteSequence \| None` | — |

**Usado por** [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) · [respond_generation_provider_job](generation.md#respond_generation_provider_job)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2588)

## GenerationStatusReply

[EN](../../../../en/sdk/reference/python/generation.md#generationstatusreply) · [JA](../../../../ja/sdk/reference/python/generation.md#generationstatusreply) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationstatusreply)

**Cuándo usarla**　Responde a una consulta de estado o cancelación de un trabajo de generación.

**Qué se obtiene**　El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationStatusReply
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original_request: ByteSequence` | — |
| `reply_binding: str` | — |
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**Usado por** [inspect_generation_status_reply](generation.md#inspect_generation_status_reply)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2254)

## GenerationSubmission

[EN](../../../../en/sdk/reference/python/generation.md#generationsubmission) · [JA](../../../../ja/sdk/reference/python/generation.md#generationsubmission) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmission)

**Cuándo usarla**　Comprueba qué materiales referencia una solicitud de generación enviada.

**Qué se obtiene**　Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationSubmission
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `disposition: str` | — |
| `job: GenerationJobSnapshot \| None` | — |

**Usado por** [inspect_generation_submission](generation.md#inspect_generation_submission)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1468)

## GenerationSubmissionDecision

[EN](../../../../en/sdk/reference/python/generation.md#generationsubmissiondecision) · [JA](../../../../ja/sdk/reference/python/generation.md#generationsubmissiondecision) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmissiondecision)

**Cuándo usarla**　Gestiona una solicitud de generación reenviada.

**Qué se obtiene**　Usa el historial de recepción y la decisión registrada para relacionar el envío con uno anterior.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationSubmissionDecision
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `disposition: str` | — |
| `job_id: str \| None` | — |
| `code: str \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1492)

## GenerationSubmissionLedger

[EN](../../../../en/sdk/reference/python/generation.md#generationsubmissionledger) · [JA](../../../../ja/sdk/reference/python/generation.md#generationsubmissionledger) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmissionledger)

**Cuándo usarla**　Gestiona una solicitud de generación reenviada.

**Qué se obtiene**　Usa el historial de recepción y la decisión registrada para relacionar el envío con uno anterior.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Ladrador local para las presentaciones autorizadas aprobadas en un solo espacio de nombre de servicio.

~~~python
GenerationSubmissionLedger
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, service_namespace: str) -> None` | — |
| `service_namespace: str (property)` | — |
| `register(self, requester: str, submit: GenerationSubmitBinding, new_job_id: str) -> GenerationSubmissionDecision` | Registrar las solicitudes de producción de clientes certificados y determinar si recibe repetidamente o un nuevo empleo. Registrar una presentación aprobada para una identidad autenticada por el anfitrión. |
| `expire(self, job_id: str) -> None` | Se trata de un trabajo producido como terminado. |
| `mark_state_lost(self) -> None` | Se registra en el registro de recepción la pérdida del estado de conservación del trabajo. |
| `active_job_ids(self) -> tuple[str, ...]` | En la lista de recibos se incluyen los ID de trabajo actuales. |
| `verify_advances_from(self, previous: 'GenerationSubmissionLedger') -> None` | Verificar si los cambios de la antigua contabilidad a la actual contabilidad se unen con el historial. |
| `verify_retained_job(self, requester: str, submit: GenerationSubmitBinding, job_id: str) -> None` | Asegúrese de que el trabajo guardado se vincula correctamente con el cliente y el contenido presentado. |
| `checkpoint(self, max_bytes: int) -> ByteSequence` | Retire el registro actual como punto de verificación y conservarlo para reapertura. |
| `@classmethod restore(cls, service_namespace: str, source: bytes \| bytearray, max_bytes: int) -> 'GenerationSubmissionLedger'` | Lea los puntos de verificación almacenados en el espacio de nombre especificado y vuelve a rastrear. |

**Usado por** [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1498) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## GenerationSubmitBinding

[EN](../../../../en/sdk/reference/python/generation.md#generationsubmitbinding) · [JA](../../../../ja/sdk/reference/python/generation.md#generationsubmitbinding) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmitbinding)

**Cuándo usarla**　Comprueba qué materiales referencia una solicitud de generación enviada.

**Qué se obtiene**　Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
GenerationSubmitBinding
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `request_bytes: ByteSequence` | — |
| `request_identity: ArtifactIdentity` | — |
| `project: GenerationProjectArtifactInspection` | — |
| `base_context: OstfpInspection` | — |
| `active_context_status: str` | — |
| `scope_anchors: tuple[GenerationScopeAnchor, ...]` | — |
| `resource_bindings: tuple[GenerationResourceBinding, ...]` | — |

**Usado por** [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) · [correlate_generation_offer](generation.md#correlate_generation_offer) · [create_generation_exchange_ai_adapter](generation.md#create_generation_exchange_ai_adapter) · [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) · [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L95)

## HarmonyCandidate

[EN](../../../../en/sdk/reference/python/generation.md#harmonycandidate) · [JA](../../../../ja/sdk/reference/python/generation.md#harmonycandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonycandidate)

**Cuándo usarla**　Revisar los acordes antes de modificar la canción.

**Qué se obtiene**　Obtén los acordes propuestos para el Core original y la petición.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
HarmonyCandidate
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `request_id: str` | — |
| `context: HarmonyGenerationContext` | — |
| `provider: HarmonyProviderResult` | — |
| `chords: tuple[HarmonyGeneratedChord, ...]` | — |

**Usado por** [generate_harmony](generation.md#generate_harmony) · [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) · [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L79)

## HarmonyCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#harmonycoreoutput) · [JA](../../../../ja/sdk/reference/python/generation.md#harmonycoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonycoreoutput)

**Cuándo usarla**　Inspeccionar el Core antes y después de generar.

**Qué se obtiene**　Obtén los bytes originales, el Core resultante, la inspección y el candidato.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
HarmonyCoreOutput
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: HarmonyCandidate` | — |

**Usado por** [materialize_harmony_candidate](generation.md#materialize_harmony_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L87)

## HarmonyGeneratedChord

[EN](../../../../en/sdk/reference/python/generation.md#harmonygeneratedchord) · [JA](../../../../ja/sdk/reference/python/generation.md#harmonygeneratedchord) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonygeneratedchord)

**Cuándo usarla**　Mostrar los nombres y posiciones donde se guardarán los acordes.

**Qué se obtiene**　Lee ID, inicio, duración, fundamental e intervalos en formato Core.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
HarmonyGeneratedChord
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `label: str` | — |
| `root: tuple[str, int]` | — |
| `intervals: tuple[int, ...]` | — |
| `as_dict(self) -> dict[str, object]` | Convertir la información de identificación del empleo en un diccionario fácil de combinar con otros materiales. Devuelve el acorde Core con sus nombres de campo JSON existentes. |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L64)

## HarmonyGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#harmonygenerationcontext) · [JA](../../../../ja/sdk/reference/python/generation.md#harmonygenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonygenerationcontext)

**Cuándo usarla**　Permite al Provider comprobar la tonalidad, el compás, las posiciones de compás y la cadencia solicitados.

**Qué se obtiene**　Proporciona la identidad de los bytes originales, la tonalidad, PPQ, el intervalo, el compás fijo, la cadencia y la semilla. Distingue 3/4 de 6/8 cuando sus compases tienen la misma duración.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
HarmonyGenerationContext
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `key: str` | — |
| `ppq: int` | — |
| `start_tick: int` | — |
| `ticks_per_bar: int` | — |
| `ending: Literal['tonic', 'dominant', 'plagal'] \| None` | — |
| `mode: Literal['major', 'minor', 'harmonic-minor'] \| None` | — |
| `seed: int \| None` | — |
| `meter: Literal['3/4', '4/4', '6/8'] \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L41)

## HarmonyGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#harmonygenerationrequest) · [JA](../../../../ja/sdk/reference/python/generation.md#harmonygenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonygenerationrequest)

**Cuándo usarla**　Indicar la tonalidad, el inicio, los rangos protegidos y el final.

**Qué se obtiene**　Pide un candidato de cuatro compases en modo mayor, menor natural o menor armónico. Elige una progresión repetible con una semilla.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
HarmonyGenerationRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `start_tick: int` | — |
| `key: str` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |
| `ending: Literal['tonic', 'dominant', 'plagal'] \| None` | — |
| `mode: Literal['major', 'minor', 'harmonic-minor'] \| None` | — |
| `seed: int \| None` | — |

**Usado por** [generate_harmony](generation.md#generate_harmony) · [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) · [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L30)

## HarmonyProvider

[EN](../../../../en/sdk/reference/python/generation.md#harmonyprovider) · [JA](../../../../ja/sdk/reference/python/generation.md#harmonyprovider) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonyprovider)

**Cuándo usarla**　Usar un motor de reglas o un proveedor externo en el mismo flujo.

**Qué se obtiene**　Sustituye la función que devuelve cuatro grados a partir de una entrada común.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
HarmonyProvider = Callable[[HarmonyGenerationContext], HarmonyProviderResult]
~~~

**Usado por** [generate_harmony](generation.md#generate_harmony)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L60) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## HarmonyProviderResult

[EN](../../../../en/sdk/reference/python/generation.md#harmonyproviderresult) · [JA](../../../../ja/sdk/reference/python/generation.md#harmonyproviderresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonyproviderresult)

**Cuándo usarla**　Identificar el motor y los grados propuestos.

**Qué se obtiene**　Indica ID, versión y cuatro grados en orden de compás.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
HarmonyProviderResult
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `degrees: tuple[int, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L54)

## initialize_draft_adoption

[EN](../../../../en/sdk/reference/python/generation.md#initialize_draft_adoption) · [JA](../../../../ja/sdk/reference/python/generation.md#initialize_draft_adoption) · [ZH](../../../../zh/sdk/reference/python/generation.md#initialize_draft_adoption)

**Cuándo usarla**　Sigue la adopción de un candidato generado desde el estado inicial.

**Qué se obtiene**　Crea un punto de control de adopción y lee después el estado guardado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
initialize_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, project: bytes | bytearray, limits: OstfpLimits, max_bytes: int)
~~~

**Llamada** `initialize_draft_adoption(storage, namespace, project, limits, max_bytes)`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L59) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1258)

## inspect_candidate_generation_input

[EN](../../../../en/sdk/reference/python/generation.md#inspect_candidate_generation_input) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_candidate_generation_input) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_candidate_generation_input)

**Cuándo usarla**　Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación.

**Qué se obtiene**　Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Inspeccione el contexto de la generación del candidato activo y pin el paquete exacto examinado.

~~~python
inspect_candidate_generation_input(source: bytes | bytearray, limits: OstfpLimits, context_id: str, expected_archive: ArtifactIdentity | None=None) -> CandidateGenerationInput
~~~

**Llamada** `inspect_candidate_generation_input(source, limits, context_id, expected_archive)`

**Devuelve** `CandidateGenerationInput`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L42) · [Contrato de la operación](../../API_REFERENCE.md#inspect-an-active-generation-input)

## inspect_draft_candidate_render_dependencies

[EN](../../../../en/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies)

**Cuándo usarla**　Comprueba de qué recursos y documentos depende un render candidato.

**Qué se obtiene**　Enumera las dependencias referenciadas para elegir qué aportar a la verificación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Inspector salvó dependencias de Render de un resultado propuesto sin empaquetar a un candidato.

~~~python
inspect_draft_candidate_render_dependencies(source: bytes | bytearray, limits: OstfpLimits, proposed_score: bytes | bytearray) -> DraftCandidateRenderDependencies
~~~

**Llamada** `inspect_draft_candidate_render_dependencies(source, limits, proposed_score)`

**Devuelve** `DraftCandidateRenderDependencies`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L397) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## inspect_edition_generation_context

[EN](../../../../en/sdk/reference/python/generation.md#inspect_edition_generation_context) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_edition_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_edition_generation_context)

**Cuándo usarla**　Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación.

**Qué se obtiene**　Examina el Context de la versión indicada o el vínculo de entrada para identificar la canción referenciada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Véase el snapshot musical sin historia exacto declarado por un documento de generación de edición completa.

~~~python
inspect_edition_generation_context(project: OstfpInspection, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation
~~~

**Llamada** `inspect_edition_generation_context(project, snapshot_limits)`

**Devuelve** `BaselineActiveGenerationContextValidation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L506) · [Contrato de la operación](../../API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspect_generation_cancellation_reply

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_cancellation_reply) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_cancellation_reply) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_cancellation_reply)

**Cuándo usarla**　Responde a una consulta de estado o cancelación de un trabajo de generación.

**Qué se obtiene**　El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de un reconocimiento de cancelación sin proyectar un resultado final.

~~~python
inspect_generation_cancellation_reply(cancel_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationCancellationReply
~~~

**Llamada** `inspect_generation_cancellation_reply(cancel_request, reply, max_message_bytes, submit, previous)`

**Devuelve** `GenerationCancellationReply`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2220) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_generation_exchange.py#L129)

## inspect_generation_candidate_binding

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_candidate_binding) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_candidate_binding) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_candidate_binding)

**Cuándo usarla**　Comprueba que un arreglo candidato procede del trabajo esperado.

**Qué se obtiene**　Compara la identidad del candidato con la solicitud y el trabajo originales.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de una notificación de candidato y resolución de sus recursos de contexto almacenados.

~~~python
inspect_generation_candidate_binding(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, expected_job_id: str, project_source: bytes | bytearray, limits: OstfpLimits) -> GenerationCandidateBinding
~~~

**Llamada** `inspect_generation_candidate_binding(message, max_message_bytes, submit, expected_job_id, project_source, limits)`

**Devuelve** `GenerationCandidateBinding`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1338) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_generation_exchange.py#L46)

## inspect_generation_capabilities

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_capabilities) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_capabilities) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_capabilities)

**Cuándo usarla**　Elige un servicio al que enviar la solicitud de generación.

**Qué se obtiene**　Lee las funciones y condiciones declaradas por el proveedor.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Leer un intercambio explícito de descubrimiento y conservar su solicitud y respuesta exacta.

~~~python
inspect_generation_capabilities(request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int) -> GenerationCapabilities
~~~

**Llamada** `inspect_generation_capabilities(request, reply, max_message_bytes)`

**Devuelve** `GenerationCapabilities`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1707) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_generation_exchange.py#L41)

## inspect_generation_client_job

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_client_job) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_client_job) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_client_job)

**Cuándo usarla**　Sigue un trabajo de generación desde un cliente o servicio.

**Qué se obtiene**　Conserva la asociación entre solicitudes y trabajos al procesar estados y respuestas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Reconcilia las pruebas de trabajo suministradas localmente sin utilizar los diagnósticos como transiciones estatales.

~~~python
inspect_generation_client_job(submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...], publications: tuple[GenerationCandidateBinding, ...], diagnostic_messages: tuple[bytes | bytearray, ...], max_diagnostic_bytes: int) -> GenerationClientJob
~~~

**Llamada** `inspect_generation_client_job(submit, snapshots, publications, diagnostic_messages, max_diagnostic_bytes)`

**Devuelve** `GenerationClientJob`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2449) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_generation_exchange.py#L54)

## inspect_generation_diagnostic

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_diagnostic) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_diagnostic) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_diagnostic)

**Cuándo usarla**　Muestra al usuario un fallo de generación o un problema del candidato.

**Qué se obtiene**　Lee los diagnósticos de la notificación o del candidato y muéstralos junto al trabajo o candidato correspondiente.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Lea un diagnóstico de cable y vincula cada identidad que el remitente realmente proporciona.

~~~python
inspect_generation_diagnostic(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, expected_job_id: str | None=None, expected_reply_to: str | None=None) -> GenerationDiagnosticNotice
~~~

**Llamada** `inspect_generation_diagnostic(message, max_message_bytes, submit, expected_job_id, expected_reply_to)`

**Devuelve** `GenerationDiagnosticNotice`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2401) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_generation_job_history

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_job_history) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_job_history) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_job_history)

**Cuándo usarla**　Rastrea los cambios de estado de un trabajo de generación.

**Qué se obtiene**　Lee las transiciones registradas, las actualizaciones intermedias y el resultado final.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Validar la historia disponible sin sintetizar secuencias desaparecidas.

~~~python
inspect_generation_job_history(submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...], publications: tuple[GenerationCandidateBinding, ...]=()) -> GenerationJobHistory
~~~

**Llamada** `inspect_generation_job_history(submit, snapshots, publications)`

**Devuelve** `GenerationJobHistory`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2332) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_generation_exchange.py#L140)

## inspect_generation_job_state

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_job_state) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_job_state) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_job_state)

**Cuándo usarla**　Muestra el progreso de un trabajo de generación prolongado.

**Qué se obtiene**　Lee el estado, el progreso y las novedades del trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Mantenga el estado de trabajo más alto y distingue entre la entrega de acero y la reproducción.

~~~python
inspect_generation_job_state(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationJobUpdate
~~~

**Llamada** `inspect_generation_job_state(message, max_message_bytes, submit, previous)`

**Devuelve** `GenerationJobUpdate`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2161) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_generation_exchange.py#L52)

## inspect_generation_project_artifact

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_project_artifact) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_project_artifact) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_project_artifact)

**Cuándo usarla**　Examina los materiales de proyecto referenciados en un intercambio de generación.

**Qué se obtiene**　Examina los materiales aportados para cotejarlos con las referencias del candidato o la solicitud.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Inspeccione el descriptor de ProjectArtifact desde la presentación o la publicación del candidato.

~~~python
inspect_generation_project_artifact(descriptor: object, source: bytes | bytearray, limits: OstfpLimits) -> GenerationProjectArtifactInspection
~~~

**Llamada** `inspect_generation_project_artifact(descriptor, source, limits)`

**Devuelve** `GenerationProjectArtifactInspection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L44) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_generation_status_reply

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_status_reply) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_status_reply) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_status_reply)

**Cuándo usarla**　Responde a una consulta de estado o cancelación de un trabajo de generación.

**Qué se obtiene**　El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de una respuesta de encuesta a su solicitud real y el rescatado completo.

~~~python
inspect_generation_status_reply(status_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationStatusReply
~~~

**Llamada** `inspect_generation_status_reply(status_request, reply, max_message_bytes, submit, previous)`

**Devuelve** `GenerationStatusReply`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2262) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_generation_exchange.py#L116)

## inspect_generation_submission

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_submission) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_submission) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_submission)

**Cuándo usarla**　Comprueba qué materiales referencia una solicitud de generación enviada.

**Qué se obtiene**　Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Correlación de la presentación aceptada, rejuvenecida o rechazada a la presentación exacta.

~~~python
inspect_generation_submission(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding) -> GenerationSubmission
~~~

**Llamada** `inspect_generation_submission(message, max_message_bytes, submit)`

**Devuelve** `GenerationSubmission`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2128) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_generation_exchange.py#L35)

## inspect_generation_submit_binding

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_submit_binding) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_submit_binding) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_submit_binding)

**Cuándo usarla**　Comprueba qué materiales referencia una solicitud de generación enviada.

**Qué se obtiene**　Rastrea las identidades del envío y de la solicitud para detectar confusiones entre solicitudes.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Véase los bajos de envío congelados y el proyecto de solicitud obtenido independientemente.

~~~python
inspect_generation_submit_binding(message: bytes | bytearray, max_message_bytes: int, max_request_bytes: int, project_source: bytes | bytearray, limits: OstfpLimits, request_path: str) -> GenerationSubmitBinding
~~~

**Llamada** `inspect_generation_submit_binding(message, max_message_bytes, max_request_bytes, project_source, limits, request_path)`

**Devuelve** `GenerationSubmitBinding`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L106) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L37)

## materialize_bass_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_bass_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#materialize_bass_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_bass_candidate)

**Cuándo usarla**　Verificar el candidato de bajo y crear un Core separado.

**Qué se obtiene**　Verifica el Score original y la selección y devuelve un Core con notas añadidas solo en el clip objetivo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Verifica el candidato y devuelve un Core separado con las notas insertadas en el clip seleccionado.

~~~python
materialize_bass_candidate(source: bytes, request: BassGenerationRequest, candidate: BassCandidate, max_byte_length: int) -> BassCoreOutput
~~~

**Llamada** `materialize_bass_candidate(source, request, candidate, max_byte_length)`

**Devuelve** `BassCoreOutput`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L126) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-bass.py#L22)

## materialize_harmony_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_harmony_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#materialize_harmony_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_harmony_candidate)

**Cuándo usarla**　Comprobar el candidato frente al Core original y preparar un Core para revisar.

**Qué se obtiene**　Comprueba el alcance, el candidato y los bytes para obtener un Core con solo la lista de acordes ampliada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Verifica el candidato autorizado y devuelve un Core independiente para revisión.

~~~python
materialize_harmony_candidate(source: bytes, request: HarmonyGenerationRequest, candidate: HarmonyCandidate, max_byte_length: int) -> HarmonyCoreOutput
~~~

**Llamada** `materialize_harmony_candidate(source, request, candidate, max_byte_length)`

**Devuelve** `HarmonyCoreOutput`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L251) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.py#L82)

## materialize_melody_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_melody_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#materialize_melody_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_melody_candidate)

**Cuándo usarla**　Quiero verificar una melodía y preparar un Core para revisión.

**Qué se obtiene**　Verifica la fuente, el ámbito y el candidato, y devuelve un Core con notas añadidas solo al clip seleccionado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Vuelve a comprobar el candidato y devuelve un Core con las notas añadidas en el ámbito seleccionado.

~~~python
materialize_melody_candidate(source: bytes, request: MelodyGenerationRequest, candidate: MelodyCandidate, max_byte_length: int) -> MelodyCoreOutput
~~~

**Llamada** `materialize_melody_candidate(source, request, candidate, max_byte_length)`

**Devuelve** `MelodyCoreOutput`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L291) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-melody.py#L37)

## materialize_phrase_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_phrase_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#materialize_phrase_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_phrase_candidate)

**Cuándo usarla**　Aplicar tres partes revisadas al Score en una sola edición.

**Qué se obtiene**　Verifica las tres partes con los mismos bytes originales y recibe otro Core con notas en los tres clips.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Verifica los tres candidatos contra el Core original y devuelve un Core combinado.

~~~python
materialize_phrase_candidate(source: bytes, request: PhraseGenerationRequest, candidate: PhraseCandidate, max_byte_length: int) -> PhraseCoreOutput
~~~

**Llamada** `materialize_phrase_candidate(source, request, candidate, max_byte_length)`

**Devuelve** `PhraseCoreOutput`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L89) · [Contrato de la operación](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Ejemplo de uso](../../../../../../examples/sdk/compose-offline.py#L111)

## materialize_rhythm_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_rhythm_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#materialize_rhythm_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_rhythm_candidate)

**Cuándo usarla**　Verificar el ritmo candidato y aplicarlo al clip seleccionado.

**Qué se obtiene**　Verifica el Core original y recibe otro Core con notas de ranura añadidas solo al clip elegido.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Verifica el candidato de ritmo y devuelve un Core separado con el clip seleccionado editado.

~~~python
materialize_rhythm_candidate(source: bytes, request: RhythmGenerationRequest, candidate: RhythmCandidate, max_byte_length: int) -> RhythmCoreOutput
~~~

**Llamada** `materialize_rhythm_candidate(source, request, candidate, max_byte_length)`

**Devuelve** `RhythmCoreOutput`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L183) · [Contrato de la operación](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Ejemplo de uso](../../../../../../examples/sdk/offline-rhythm.py#L22)

## MelodyCandidate

[EN](../../../../en/sdk/reference/python/generation.md#melodycandidate) · [JA](../../../../ja/sdk/reference/python/generation.md#melodycandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodycandidate)

**Cuándo usarla**　Quiero ver el tiempo y la altura de la melodía antes de aplicarla.

**Qué se obtiene**　Revisa notas propuestas con ticks locales del clip y alturas MIDI.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
MelodyCandidate
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `request_id: str` | — |
| `context: MelodyGenerationContext` | — |
| `provider: MelodyProviderResult` | — |
| `notes: tuple[MelodyGeneratedNote, ...]` | — |

**Usado por** [generate_melody](generation.md#generate_melody) · [materialize_melody_candidate](generation.md#materialize_melody_candidate) · [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L71)

## MelodyCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#melodycoreoutput) · [JA](../../../../ja/sdk/reference/python/generation.md#melodycoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodycoreoutput)

**Cuándo usarla**　Quiero acceder al resultado y al Core original.

**Qué se obtiene**　Recibe entrada, Core actualizado, inspección y candidato verificado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
MelodyCoreOutput
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: MelodyCandidate` | — |

**Usado por** [materialize_melody_candidate](generation.md#materialize_melody_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L79)

## MelodyGeneratedNote

[EN](../../../../en/sdk/reference/python/generation.md#melodygeneratednote) · [JA](../../../../ja/sdk/reference/python/generation.md#melodygeneratednote) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodygeneratednote)

**Cuándo usarla**　Quiero ver el tiempo y la altura de la melodía antes de aplicarla.

**Qué se obtiene**　Revisa notas propuestas con ticks locales del clip y alturas MIDI.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
MelodyGeneratedNote
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `pitch: int` | — |
| `velocity: int \| None` | — |
| `as_dict(self) -> dict[str, object]` | Convertir la información de identificación del empleo en un diccionario fácil de combinar con otros materiales. |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L56)

## MelodyGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#melodygenerationcontext) · [JA](../../../../ja/sdk/reference/python/generation.md#melodygenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodygenerationcontext)

**Cuándo usarla**　Quiero que el proveedor vea la identidad de origen y las alturas permitidas.

**Qué se obtiene**　Recibe la posición, tres alturas permitidas, PPQ y la identidad del Core.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
MelodyGenerationContext
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `clip_start_tick: int` | — |
| `ppq: int` | — |
| `chord_pitches: tuple[int, ...]` | — |
| `beats_per_bar: int \| None` | — |
| `meter: Literal['6/8'] \| None` | — |
| `beat_ticks: int \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L32)

## MelodyGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#melodygenerationrequest) · [JA](../../../../ja/sdk/reference/python/generation.md#melodygenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodygenerationrequest)

**Cuándo usarla**　Quiero indicar el clip, la posición y el registro de la melodía.

**Qué se obtiene**　Pasa pista, clip, compás, fundamental MIDI, velocidad opcional y rangos protegidos.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
MelodyGenerationRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `root_pitch: int` | — |
| `velocity: int \| None` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |

**Usado por** [generate_melody](generation.md#generate_melody) · [materialize_melody_candidate](generation.md#materialize_melody_candidate) · [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L21)

## MelodyProvider

[EN](../../../../en/sdk/reference/python/generation.md#melodyprovider) · [JA](../../../../ja/sdk/reference/python/generation.md#melodyprovider) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodyprovider)

**Cuándo usarla**　Quiero que un proveedor propio elija cuatro notas del compás.

**Qué se obtiene**　Devuelve cuatro índices de alturas permitidas y la identidad del generador.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
MelodyProvider = Callable[[MelodyGenerationContext], MelodyProviderResult]
~~~

**Usado por** [generate_melody](generation.md#generate_melody)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L52)

## MelodyProviderResult

[EN](../../../../en/sdk/reference/python/generation.md#melodyproviderresult) · [JA](../../../../ja/sdk/reference/python/generation.md#melodyproviderresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodyproviderresult)

**Cuándo usarla**　Quiero que un proveedor propio elija cuatro notas del compás.

**Qué se obtiene**　Devuelve cuatro índices de alturas permitidas y la identidad del generador.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
MelodyProviderResult
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `pitch_indices: tuple[int, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L46)

## MusicalSnapshotProjection

[EN](../../../../en/sdk/reference/python/generation.md#musicalsnapshotprojection) · [JA](../../../../ja/sdk/reference/python/generation.md#musicalsnapshotprojection) · [ZH](../../../../zh/sdk/reference/python/generation.md#musicalsnapshotprojection)

**Cuándo usarla**　Envía a una IA el estado musical de la producción actual.

**Qué se obtiene**　Obtén una instantánea basada en la partitura, la expresión activa y el DSP. Para transferir todo el proyecto, usa el inventario completo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~python
MusicalSnapshotProjection
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `snapshot: OstfpInspection` | — |
| `omitted_member_paths: tuple[str, ...]` | — |

**Usado por** [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L11)

## PhraseCandidate

[EN](../../../../en/sdk/reference/python/generation.md#phrasecandidate) · [JA](../../../../ja/sdk/reference/python/generation.md#phrasecandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#phrasecandidate)

**Cuándo usarla**　Comparar las tres propuestas antes de aplicarlas.

**Qué se obtiene**　Consulta la identidad del Core original y el candidato de cada parte.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
PhraseCandidate
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `request_id: str` | — |
| `base_identity: ArtifactIdentity` | — |
| `melody: MelodyCandidate` | — |
| `bass: BassCandidate` | — |
| `rhythm: RhythmCandidate` | — |

**Usado por** [generate_phrase](generation.md#generate_phrase) · [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) · [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L33)

## PhraseCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#phrasecoreoutput) · [JA](../../../../ja/sdk/reference/python/generation.md#phrasecoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#phrasecoreoutput)

**Cuándo usarla**　Inspeccionar el original y el Core con la edición conjunta.

**Qué se obtiene**　Recibe el Core para guardar, el original, la inspección y la frase verificada.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
PhraseCoreOutput
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: PhraseCandidate` | — |

**Usado por** [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L42)

## PhraseGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#phrasegenerationrequest) · [JA](../../../../ja/sdk/reference/python/generation.md#phrasegenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#phrasegenerationrequest)

**Cuándo usarla**　Elegir los tres destinos de generación en el mismo compás.

**Qué se obtiene**　Combina las solicitudes de melodía, bajo y ritmo en pistas distintas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
PhraseGenerationRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `melody: MelodyGenerationRequest` | — |
| `bass: BassGenerationRequest` | — |
| `rhythm: RhythmGenerationRequest` | — |

**Usado por** [generate_phrase](generation.md#generate_phrase) · [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) · [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L18)

## PhraseProviders

[EN](../../../../en/sdk/reference/python/generation.md#phraseproviders) · [JA](../../../../ja/sdk/reference/python/generation.md#phraseproviders) · [ZH](../../../../zh/sdk/reference/python/generation.md#phraseproviders)

**Cuándo usarla**　Cambiar el generador de una sola parte.

**Qué se obtiene**　Proporciona un proveedor para la parte elegida y usa los integrados para las demás.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
PhraseProviders
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `melody: MelodyProvider \| None` | — |
| `bass: BassProvider \| None` | — |
| `rhythm: RhythmProvider \| None` | — |

**Usado por** [generate_phrase](generation.md#generate_phrase)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L26)

## project_ostfp_musical_snapshot

[EN](../../../../en/sdk/reference/python/generation.md#project_ostfp_musical_snapshot) · [JA](../../../../ja/sdk/reference/python/generation.md#project_ostfp_musical_snapshot) · [ZH](../../../../zh/sdk/reference/python/generation.md#project_ostfp_musical_snapshot)

**Cuándo usarla**　Envía a una IA el estado musical de la producción actual.

**Qué se obtiene**　Obtén una instantánea basada en la partitura, la expresión activa y el DSP. Para transferir todo el proyecto, usa el inventario completo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Mantener el puntuación y apoyar a los propietarios musicales activos, incluidos los activos también utilizados por la historia.

~~~python
project_ostfp_musical_snapshot(source: bytes | bytearray, limits: OstfpLimits) -> MusicalSnapshotProjection
~~~

**Llamada** `project_ostfp_musical_snapshot(source, limits)`

**Devuelve** `MusicalSnapshotProjection`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L30) · [Contrato de la operación](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L4129)

## read_draft_adoption

[EN](../../../../en/sdk/reference/python/generation.md#read_draft_adoption) · [JA](../../../../ja/sdk/reference/python/generation.md#read_draft_adoption) · [ZH](../../../../zh/sdk/reference/python/generation.md#read_draft_adoption)

**Cuándo usarla**　Sigue la adopción de un candidato generado desde el estado inicial.

**Qué se obtiene**　Crea un punto de control de adopción y lee después el estado guardado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

~~~python
read_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int) -> DraftAdoptionCheckpoint | None
~~~

**Llamada** `read_draft_adoption(storage, namespace, max_bytes)`

**Devuelve** `DraftAdoptionCheckpoint | None`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L32) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/draft_adoption_replay.py#L28)

## read_generation_provider_submission

[EN](../../../../en/sdk/reference/python/generation.md#read_generation_provider_submission) · [JA](../../../../ja/sdk/reference/python/generation.md#read_generation_provider_submission) · [ZH](../../../../zh/sdk/reference/python/generation.md#read_generation_provider_submission)

**Cuándo usarla**　Recuperar la respuesta perdida después de que el proveedor aceptara la solicitud de generación.

**Qué se obtiene**　Leer el trabajo guardado que coincide con el solicitante autenticado y los bytes exactos de Submit para recuperar la respuesta sin iniciar otro trabajo.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Recupera el Submission conservado del solicitante autenticado sin crear trabajo.

~~~python
read_generation_provider_submission(storage: EfficientCheckpointStorage, storage_key: str, service_namespace: str, requester: str, original_submit: bytes | bytearray, response_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits, *, authorize: Callable[[], bool] | None=None) -> ByteSequence | None
~~~

**Llamada** `read_generation_provider_submission(storage, storage_key, service_namespace, requester, original_submit, response_message_id, max_bytes, max_message_bytes, limits, authorize=authorize)`

**Devuelve** `ByteSequence | None`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2861) · [Contrato de la operación](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L79)

## respond_generation_provider_job

[EN](../../../../en/sdk/reference/python/generation.md#respond_generation_provider_job) · [JA](../../../../ja/sdk/reference/python/generation.md#respond_generation_provider_job) · [ZH](../../../../zh/sdk/reference/python/generation.md#respond_generation_provider_job)

**Cuándo usarla**　Responde a una consulta de estado o cancelación de un trabajo de generación.

**Qué se obtiene**　El servicio emite una respuesta. El cliente puede consultar el estado comunicado o la decisión sobre la cancelación.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Responde a una solicitud de control de trabajo utilizando el alcance de la solicitud del anfitrión autenticado.

~~~python
respond_generation_provider_job(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, message: bytes | bytearray, response_message_id: str, allow_cancel: bool, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderSubmitResult
~~~

**Llamada** `respond_generation_provider_job(storage, storage_key, expected_revision, service_namespace, requester, message, response_message_id, allow_cancel, max_bytes, max_message_bytes, limits)`

**Devuelve** `GenerationProviderSubmitResult`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2723) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L63)

## restore_generation_provider_checkpoint

[EN](../../../../en/sdk/reference/python/generation.md#restore_generation_provider_checkpoint) · [JA](../../../../ja/sdk/reference/python/generation.md#restore_generation_provider_checkpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#restore_generation_provider_checkpoint)

**Cuándo usarla**　Reanuda un servicio de generación tras una interrupción.

**Qué se obtiene**　Guarda un punto de control y restaura los registros del servicio al reiniciar.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Restablecer y recoger mensajes y archivos originales en un punto de verificación del proveedor conjunto.

~~~python
restore_generation_provider_checkpoint(service_namespace: str, source: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderCheckpoint
~~~

**Llamada** `restore_generation_provider_checkpoint(service_namespace, source, max_bytes, max_message_bytes, limits)`

**Devuelve** `GenerationProviderCheckpoint`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2483) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L150)

## RhythmCandidate

[EN](../../../../en/sdk/reference/python/generation.md#rhythmcandidate) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmcandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmcandidate)

**Cuándo usarla**　Previsualizar la posición y las ranuras de batería antes de aplicar.

**Qué se obtiene**　Consulta el inicio, la duración y el Sound Slot ID del candidato.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
RhythmCandidate
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `request_id: str` | — |
| `context: RhythmGenerationContext` | — |
| `provider: RhythmProviderResult` | — |
| `notes: tuple[RhythmGeneratedNote, ...]` | — |

**Usado por** [generate_rhythm](generation.md#generate_rhythm) · [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L76)

## RhythmCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#rhythmcoreoutput) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmcoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmcoreoutput)

**Cuándo usarla**　Inspeccionar la batería antes y después de aplicar el candidato verificado.

**Qué se obtiene**　Obtén el original, el Core actualizado, la inspección y el candidato verificado.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
RhythmCoreOutput
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: RhythmCandidate` | — |

**Usado por** [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L84)

## RhythmGeneratedNote

[EN](../../../../en/sdk/reference/python/generation.md#rhythmgeneratednote) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmgeneratednote) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmgeneratednote)

**Cuándo usarla**　Previsualizar la posición y las ranuras de batería antes de aplicar.

**Qué se obtiene**　Consulta el inicio, la duración y el Sound Slot ID del candidato.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
RhythmGeneratedNote
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `sound_slot_id: str` | — |
| `velocity: int \| None` | — |
| `as_dict(self) -> dict[str, object]` | Convertir la información de identificación del empleo en un diccionario fácil de combinar con otros materiales. |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L61)

## RhythmGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#rhythmgenerationcontext) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmgenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmgenerationcontext)

**Cuándo usarla**　Proporcionar a un proveedor externo el alcance y los sonidos.

**Qué se obtiene**　Proporciona la identidad del Score original, la posición, el kit y las ranuras autorizadas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
RhythmGenerationContext
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `clip_start_tick: int` | — |
| `ppq: int` | — |
| `kit_id: str` | — |
| `slot_ids: tuple[str, str, str]` | — |
| `beats_per_bar: int \| None` | — |
| `meter: Literal['6/8'] \| None` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L30)

## RhythmGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#rhythmgenerationrequest) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmgenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmgenerationrequest)

**Cuándo usarla**　Elegir el clip, compás, kit y ranuras de batería.

**Qué se obtiene**　Indica la pista, el clip, el kit, los tres Sound Slot ID y la posición inicial.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
RhythmGenerationRequest
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `id: str` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `kit_id: str` | — |
| `kick_slot_id: str` | — |
| `snare_slot_id: str` | — |
| `hat_slot_id: str` | — |
| `velocity: int \| None` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |

**Usado por** [generate_rhythm](generation.md#generate_rhythm) · [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L16)

## RhythmHit

[EN](../../../../en/sdk/reference/python/generation.md#rhythmhit) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmhit) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmhit)

**Cuándo usarla**　Elegir los golpes del kit con otro generador.

**Qué se obtiene**　Devuelve la posición de corchea y el índice de ranura de cada golpe.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

Selecciona una posición de corchea y un índice dentro de las tres funciones asignadas.

~~~python
RhythmHit
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `step: int` | — |
| `slot_index: int` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L44)

## RhythmProvider

[EN](../../../../en/sdk/reference/python/generation.md#rhythmprovider) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmprovider) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmprovider)

**Cuándo usarla**　Elegir los golpes del kit con otro generador.

**Qué se obtiene**　Devuelve la posición de corchea y el índice de ranura de cada golpe.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
RhythmProvider = Callable[[RhythmGenerationContext], RhythmProviderResult]
~~~

**Usado por** [generate_rhythm](generation.md#generate_rhythm)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L57)

## RhythmProviderResult

[EN](../../../../en/sdk/reference/python/generation.md#rhythmproviderresult) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmproviderresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmproviderresult)

**Cuándo usarla**　Elegir los golpes del kit con otro generador.

**Qué se obtiene**　Devuelve la posición de corchea y el índice de ranura de cada golpe.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Core](../../../../../OVERVIEW.es.md#core)

~~~python
RhythmProviderResult
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `hits: tuple[RhythmHit, ...]` | — |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L51)

## save_generation_provider_checkpoint

[EN](../../../../en/sdk/reference/python/generation.md#save_generation_provider_checkpoint) · [JA](../../../../ja/sdk/reference/python/generation.md#save_generation_provider_checkpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#save_generation_provider_checkpoint)

**Cuándo usarla**　Reanuda un servicio de generación tras una interrupción.

**Qué se obtiene**　Guarda un punto de control y restaura los registros del servicio al reiniciar.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Validar y publicar de forma atómica un punto de verificación completo del proveedor.

~~~python
save_generation_provider_checkpoint(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None, ledger: GenerationSubmissionLedger, jobs: tuple[GenerationProviderJob, ...], max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> EfficientCheckpointWrite
~~~

**Llamada** `save_generation_provider_checkpoint(storage, storage_key, expected_revision, ledger, jobs, max_bytes, max_message_bytes, limits)`

**Devuelve** `EfficientCheckpointWrite`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2531) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L154)

## validate_baseline_active_generation_context

[EN](../../../../en/sdk/reference/python/generation.md#validate_baseline_active_generation_context) · [JA](../../../../ja/sdk/reference/python/generation.md#validate_baseline_active_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#validate_baseline_active_generation_context)

**Cuándo usarla**　Comprueba que el Context de generación guardado sigue correspondiendo a la canción.

**Qué se obtiene**　Consulta el resultado de la comprobación del Context activo y la ubicación de los problemas.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Validar el contexto activo seleccionado sin requerir una solicitud de intercambio.

~~~python
validate_baseline_active_generation_context(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation
~~~

**Llamada** `validate_baseline_active_generation_context(source, limits, snapshot_limits)`

**Devuelve** `BaselineActiveGenerationContextValidation`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L493) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L961)

## validate_generation_candidate

[EN](../../../../en/sdk/reference/python/generation.md#validate_generation_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#validate_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#validate_generation_candidate)

**Cuándo usarla**　Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo.

**Qué se obtiene**　Crea o examina el documento candidato y sus materiales asociados. El programa que llama aporta las notas o el audio generados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Reportar los diagnósticos locales mientras se mantiene el candidato y sus pruebas originales.

~~~python
validate_generation_candidate(binding: GenerationCandidateBinding) -> tuple[GenerationCandidateDiagnostic, ...]
~~~

**Llamada** `validate_generation_candidate(binding)`

**Devuelve** `tuple[GenerationCandidateDiagnostic, ...]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1404) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_generation_exchange.py#L50)

## verify_draft_candidate_render_replacement

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement) · [JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement)

**Cuándo usarla**　Revisa el impacto de sustituir un render antes de aceptar la propuesta.

**Qué se obtiene**　Coteja las dependencias compatibles y las diferencias del paquete, incluido el audio guardado que se inspecciona.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Verifique los vínculos de reemplazo suministrados independientemente sin admitir a un candidato nota-solo.

~~~python
verify_draft_candidate_render_replacement(source: bytes | bytearray, source_limits: OstfpLimits, candidate: bytes | bytearray, candidate_limits: OstfpLimits, proposed_score: bytes | bytearray, previous_render_id: str, replacement_render_id: str) -> DraftCandidateRenderReplacementVerification
~~~

**Llamada** `verify_draft_candidate_render_replacement(source, source_limits, candidate, candidate_limits, proposed_score, previous_render_id, replacement_render_id)`

**Devuelve** `DraftCandidateRenderReplacementVerification`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L443) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## verify_draft_generation_note_scope

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_generation_note_scope) · [JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_note_scope) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_note_scope)

**Cuándo usarla**　Comprueba que un arreglo candidato afecte solo al pasaje permitido.

**Qué se obtiene**　Examina intervalos de notas o diferencias del paquete para decidir si aceptas el candidato.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verificar las diferencias de puntuación-sólo nota después de la verificación exacta del resultado.

~~~python
verify_draft_generation_note_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**Llamada** `verify_draft_generation_note_scope(base, output, limits, request, outcome, max_document_bytes)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L209) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_draft_generation_outcome

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_generation_outcome) · [JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_outcome) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_outcome)

**Cuándo usarla**　Registra qué candidato devolvió una solicitud de generación.

**Qué se obtiene**　Crea un Outcome o verifícalo con la solicitud y los materiales candidatos aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verificar el resultado recibido sin solicitar o adoptar al candidato.

~~~python
verify_draft_generation_outcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> DraftGenerationOutcomeVerification
~~~

**Llamada** `verify_draft_generation_outcome(base, output, limits, request, outcome, max_document_bytes)`

**Devuelve** `DraftGenerationOutcomeVerification`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L168) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1522)

## verify_draft_generation_package_scope

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_generation_package_scope) · [JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_package_scope) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_package_scope)

**Cuándo usarla**　Comprueba que un arreglo candidato afecte solo al pasaje permitido.

**Qué se obtiene**　Examina intervalos de notas o diferencias del paquete para decidir si aceptas el candidato.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verifique un paquete del delta limitado, incluyendo las actualizaciones exactas de la digestión dependiente.

~~~python
verify_draft_generation_package_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**Llamada** `verify_draft_generation_package_scope(base, output, limits, request, outcome, max_document_bytes)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L268) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1545)

## verify_draft_generation_request

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_generation_request) · [JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_request) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_request)

**Cuándo usarla**　Solicita generación para una canción y verifica su origen al recibirla.

**Qué se obtiene**　Crea una Request o comprueba su correspondencia con el Context y el ZIP aportados.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Verificar una solicitud de generación externa con el contexto suministrado y ZIP.

~~~python
verify_draft_generation_request(source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, request: bytes | bytearray, max_document_bytes: int) -> DraftGenerationRequestVerification
~~~

**Llamada** `verify_draft_generation_request(source, limits, context, request, max_document_bytes)`

**Devuelve** `DraftGenerationRequestVerification`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L104) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1247)

## verify_draft_render_replacement_package_scope

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope) · [JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope)

**Cuándo usarla**　Revisa el impacto de sustituir un render antes de aceptar la propuesta.

**Qué se obtiene**　Coteja las dependencias compatibles y las diferencias del paquete, incluido el audio guardado que se inspecciona.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation) · [Producción](../../../../../OVERVIEW.es.md#production)

Verifique un único delta del paquete Render de reemplazo y el resultado exacto de la generación vinculada.

~~~python
verify_draft_render_replacement_package_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int, previous_render_id: str, replacement_render_id: str) -> dict[str, object]
~~~

**Llamada** `verify_draft_render_replacement_package_scope(base, output, limits, request, outcome, max_document_bytes, previous_render_id, replacement_render_id)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L481) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## verify_generation_request_member

[EN](../../../../en/sdk/reference/python/generation.md#verify_generation_request_member) · [JA](../../../../ja/sdk/reference/python/generation.md#verify_generation_request_member) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_generation_request_member)

**Cuándo usarla**　Compara una solicitud recibida por separado con la guardada en el paquete.

**Qué se obtiene**　Coteja los bytes de Request en la ruta de miembro indicada expresamente.

**Área de OSTF**　[Generación](../../../../../OVERVIEW.es.md#generation)

Corroborate los bajetas de solicitud exactos en un camino de miembro del paquete seleccionado por el llamador.

~~~python
verify_generation_request_member(artifact: GenerationProjectArtifactInspection, path: str, request_sha256: object, request_byte_length: object) -> ByteSequence
~~~

**Llamada** `verify_generation_request_member(artifact, path, request_sha256, request_byte_length)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L61) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
