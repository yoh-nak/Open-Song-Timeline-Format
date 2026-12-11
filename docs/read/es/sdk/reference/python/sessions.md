<a id="python--inspect-and-resume-sessions"></a>
# Python · Inspeccionar y reanudar sesiones

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/sessions.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/sessions.md) [![Español](../../../../../images/nav/lang-es.svg)](sessions.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/sessions.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/python/sessions.md)



Inspeccionar y reanudar sesiones

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [attach_draft_session_snapshot](#attach_draft_session_snapshot) | Prepara el mismo material inicial para todos los músicos. | Crea una instantánea de sesión preparada y adjúntala al paquete conservando sus demás miembros. |
| [author_baseline_prepared_session](#author_baseline_prepared_session) | Prepara una partitura común para participantes que usan 5.4. | Crea una instantánea preparada 0.7 que vincula participantes y partitura sin fijar una posición inicial. |
| [author_draft_session_snapshot](#author_draft_session_snapshot) | Prepara el mismo material inicial para todos los músicos. | Crea una instantánea de sesión preparada y adjúntala al paquete conservando sus demás miembros. |
| [BaselinePreparedSession](#baselinepreparedsession) | Prepara una partitura común para participantes que usan 5.4. | Crea una instantánea preparada 0.7 que vincula participantes y partitura sin fijar una posición inicial. |
| [commit_baseline_session_state_event](#commit_baseline_session_state_event) | Registra los cambios de sesión para recuperarlos al reiniciar. | Inicializa un historial, confirma los eventos aceptados y recupera los cambios registrados. |
| [DraftSessionSnapshotVerification](#draftsessionsnapshotverification) | Comprueba que la instantánea de sesión corresponde al proyecto antes de reproducirlo. | Verifica su vínculo con los materiales aportados. |
| [ExternalOstfSession](#externalostfsession) | Compartir una canción entre varias extensiones de un DAW sin integración OSTF. | Usar un gestor para las vistas acotadas, las ediciones con control de revisión, deshacer y guardar con condición. |
| [initialize_baseline_session_history](#initialize_baseline_session_history) | Registra los cambios de sesión para recuperarlos al reiniciar. | Inicializa un historial, confirma los eventos aceptados y recupera los cambios registrados. |
| [inspect_baseline_session_state_event](#inspect_baseline_session_state_event) | Decide si se puede aceptar un cambio de estado de un participante. | Coteja el evento 0.7 con la revisión que conserva el anfitrión. |
| [inspect_score_performance_plan_route](#inspect_score_performance_plan_route) | Consulta el orden de los compases en una canción con repeticiones o saltos. | Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado. |
| [project_draft_session_lifecycle_to_baseline](#project_draft_session_lifecycle_to_baseline) | Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4. | Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado. |
| [read_baseline_session_history](#read_baseline_session_history) | Registra los cambios de sesión para recuperarlos al reiniciar. | Inicializa un historial, confirma los eventos aceptados y recupera los cambios registrados. |
| [verify_baseline_session_state_history](#verify_baseline_session_state_history) | Verifica el estado de una sesión con los registros de inicio y parada. | En 0.7, deriva el estado de una instantánea preparada de confianza y sus eventos. En el borrador, contrástalo con los permisos autenticados por el anfitrión. |
| [verify_draft_session_lifecycle](#verify_draft_session_lifecycle) | Verifica el estado de una sesión con los registros de inicio y parada. | En 0.7, deriva el estado de una instantánea preparada de confianza y sus eventos. En el borrador, contrástalo con los permisos autenticados por el anfitrión. |
| [verify_draft_session_snapshot](#verify_draft_session_snapshot) | Comprueba que la instantánea de sesión corresponde al proyecto antes de reproducirlo. | Verifica su vínculo con los materiales aportados. |

## attach_draft_session_snapshot

[EN](../../../../en/sdk/reference/python/sessions.md#attach_draft_session_snapshot) · [JA](../../../../ja/sdk/reference/python/sessions.md#attach_draft_session_snapshot) · [ZH](../../../../zh/sdk/reference/python/sessions.md#attach_draft_session_snapshot)

**Cuándo usarla**　Prepara el mismo material inicial para todos los músicos.

**Qué se obtiene**　Crea una instantánea de sesión preparada y adjúntala al paquete conservando sus demás miembros.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Añadir un snapshot preparado mientras conservan otros miembros del paquete.

~~~python
attach_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, max_document_bytes: int, identifier: str, path: str) -> ByteSequence
~~~

**Llamada** `attach_draft_session_snapshot(source, limits, snapshot, max_document_bytes, identifier, path)`

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L324) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## author_baseline_prepared_session

[EN](../../../../en/sdk/reference/python/sessions.md#author_baseline_prepared_session) · [JA](../../../../ja/sdk/reference/python/sessions.md#author_baseline_prepared_session) · [ZH](../../../../zh/sdk/reference/python/sessions.md#author_baseline_prepared_session)

**Cuándo usarla**　Prepara una partitura común para participantes que usan 5.4.

**Qué se obtiene**　Crea una instantánea preparada 0.7 que vincula participantes y partitura sin fijar una posición inicial.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Autor de una imagen de 0.7 sin posición preparada encendida a la puntuación proyectada.

~~~python
author_baseline_prepared_session(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, baseline_score: bytes | bytearray, participants: Sequence[dict[str, object]], max_document_bytes: int) -> BaselinePreparedSession
~~~

**Llamada** `author_baseline_prepared_session(source, limits, snapshot, baseline_score, participants, max_document_bytes)`

**Devuelve** `BaselinePreparedSession`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L755) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_draft_session_snapshot

[EN](../../../../en/sdk/reference/python/sessions.md#author_draft_session_snapshot) · [JA](../../../../ja/sdk/reference/python/sessions.md#author_draft_session_snapshot) · [ZH](../../../../zh/sdk/reference/python/sessions.md#author_draft_session_snapshot)

**Cuándo usarla**　Prepara el mismo material inicial para todos los músicos.

**Qué se obtiene**　Crea una instantánea de sesión preparada y adjúntala al paquete conservando sus demás miembros.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~python
author_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, max_document_bytes: int, *, session_id: str, authority_participant_id: str, performance_plan_id: str, visit_id: str, participants: Sequence[dict[str, object]] | None=None) -> dict[str, object]
~~~

**Llamada** `author_draft_session_snapshot(source, limits, max_document_bytes, session_id=session_id, authority_participant_id=authority_participant_id, performance_plan_id=performance_plan_id, visit_id=visit_id, participants=participants)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L27) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2902)

## BaselinePreparedSession

[EN](../../../../en/sdk/reference/python/sessions.md#baselinepreparedsession) · [JA](../../../../ja/sdk/reference/python/sessions.md#baselinepreparedsession) · [ZH](../../../../zh/sdk/reference/python/sessions.md#baselinepreparedsession)

**Cuándo usarla**　Prepara una partitura común para participantes que usan 5.4.

**Qué se obtiene**　Crea una instantánea preparada 0.7 que vincula participantes y partitura sin fijar una posición inicial.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~python
BaselinePreparedSession
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |
| `source_archive_identity: ArtifactIdentity` | — |
| `anchor: dict[str, object]` | — |

**Usado por** [author_baseline_prepared_session](sessions.md#author_baseline_prepared_session)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L442)

## commit_baseline_session_state_event

[EN](../../../../en/sdk/reference/python/sessions.md#commit_baseline_session_state_event) · [JA](../../../../ja/sdk/reference/python/sessions.md#commit_baseline_session_state_event) · [ZH](../../../../zh/sdk/reference/python/sessions.md#commit_baseline_session_state_event)

**Cuándo usarla**　Registra los cambios de sesión para recuperarlos al reiniciar.

**Qué se obtiene**　Inicializa un historial, confirma los eventos aceptados y recupera los cambios registrados.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~python
commit_baseline_session_state_event(storage, namespace, max_bytes, event, limits, max_document_bytes, authenticated_participant_id)
~~~

**Llamada** `commit_baseline_session_state_event(storage, namespace, max_bytes, event, limits, max_document_bytes, authenticated_participant_id)`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L75) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2784)

## DraftSessionSnapshotVerification

[EN](../../../../en/sdk/reference/python/sessions.md#draftsessionsnapshotverification) · [JA](../../../../ja/sdk/reference/python/sessions.md#draftsessionsnapshotverification) · [ZH](../../../../zh/sdk/reference/python/sessions.md#draftsessionsnapshotverification)

**Cuándo usarla**　Comprueba que la instantánea de sesión corresponde al proyecto antes de reproducirlo.

**Qué se obtiene**　Verifica su vínculo con los materiales aportados.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~python
DraftSessionSnapshotVerification
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `anchor: dict[str, object]` | — |
| `visits: tuple[dict[str, object], ...]` | — |
| `visit_segments: tuple[dict[str, object], ...]` | — |

**Usado por** [verify_draft_session_snapshot](sessions.md#verify_draft_session_snapshot)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L251)

## ExternalOstfSession

[EN](../../../../en/sdk/reference/python/sessions.md#externalostfsession) · [JA](../../../../ja/sdk/reference/python/sessions.md#externalostfsession) · [ZH](../../../../zh/sdk/reference/python/sessions.md#externalostfsession)

**Cuándo usarla**　Compartir una canción entre varias extensiones de un DAW sin integración OSTF.

**Qué se obtiene**　Usar un gestor para las vistas acotadas, las ediciones con control de revisión, deshacer y guardar con condición.

**Área de OSTF**　[Extensiones de DAW](../../../../../OVERVIEW.es.md#daw-extensions)

Gestiona un archivo externo abierto. El llamador serializa todas las llamadas.

~~~python
ExternalOstfSession
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, instance_id: str, original: ByteSequence, project: Projector, compare_and_replace: Replace \| None=None) -> None` | — |
| `revision: int (property)` | — |
| `saved_revision: int (property)` | — |
| `join(self, scope: str, edits: Mapping[str, Edit] \| None=None) -> ProjectSyncSnapshot` | Registra únicamente el alcance y los controladores validados que autoriza el gestor. |
| `replace_subscription(self, subscription_id: str, scope: str, edits: Mapping[str, Edit] \| None=None) -> ProjectSyncSnapshot` | Cambia el permiso de lectura y los manejadores de edición en una sola operación y emite una nueva suscripción. |
| `notice(self, subscription_id: str, after_revision: int) -> dict[str, str \| int] \| None` | — |
| `read(self, subscription_id: str, minimum_revision: int) -> ProjectSyncSnapshot` | Leer la vista autorizada para la suscripción en la revisión solicitada o en una posterior. |
| `leave(self, subscription_id: str) -> None` | — |
| `apply(self, subscription_id: str, revision: int, proposal_id: str, operation: str, payload: ByteSequence) -> int` | Aplica una propuesta confirmada mediante su controlador autorizado. |
| `undo(self) -> int` | Se cancelan las ediciones antes de la confirmación y se recuperan después. Deshace la última edición confirmada y crea una nueva revisión. Solo para el gestor. |
| `redo(self) -> int` | Rehace una edición deshecha como nueva revisión. Solo para el gestor. |
| `export_snapshot(self) -> tuple[int, ByteSequence]` | Devuelve la revisión actual completa para una exportación explícita. Solo para el gestor. |
| `save(self) -> int` | Guarda mediante el adaptador enlazado de comparación y reemplazo atómicos. Solo para el gestor. |
| `reload_saved(self, expected_revision: int, artifact: ByteSequence) -> int` | Carga un artefacto guardado y verificado en una sesión limpia con la revisión esperada. Solo el gestor. |
| `discard_and_reload_saved(self, expected_revision: int, artifact: ByteSequence) -> int` | Tras la confirmación explícita, sustituye la revisión comprobada por un artefacto guardado y verificado. Solo para el gestor. |
| `close(self) -> None` | Detener el gestor y revocar todas las suscripciones. |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_external_session.py#L13) · [Contrato de la operación](../../API_REFERENCE.md#share-an-external-ostf-session)

## initialize_baseline_session_history

[EN](../../../../en/sdk/reference/python/sessions.md#initialize_baseline_session_history) · [JA](../../../../ja/sdk/reference/python/sessions.md#initialize_baseline_session_history) · [ZH](../../../../zh/sdk/reference/python/sessions.md#initialize_baseline_session_history)

**Cuándo usarla**　Registra los cambios de sesión para recuperarlos al reiniciar.

**Qué se obtiene**　Inicializa un historial, confirma los eventos aceptados y recupera los cambios registrados.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~python
initialize_baseline_session_history(storage, namespace, max_bytes, score, snapshot, limits, max_document_bytes, authenticated_participant_id)
~~~

**Llamada** `initialize_baseline_session_history(storage, namespace, max_bytes, score, snapshot, limits, max_document_bytes, authenticated_participant_id)`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L54) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2782)

## inspect_baseline_session_state_event

[EN](../../../../en/sdk/reference/python/sessions.md#inspect_baseline_session_state_event) · [JA](../../../../ja/sdk/reference/python/sessions.md#inspect_baseline_session_state_event) · [ZH](../../../../zh/sdk/reference/python/sessions.md#inspect_baseline_session_state_event)

**Cuándo usarla**　Decide si se puede aceptar un cambio de estado de un participante.

**Qué se obtiene**　Coteja el evento 0.7 con la revisión que conserva el anfitrión.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Véase el envase fijo de eventos de estado 0.7 contra la revisión actual del anfitrión.

~~~python
inspect_baseline_session_state_event(baseline_score: bytes | bytearray, snapshot: bytes | bytearray, event: bytes | bytearray, max_score_bytes: int, max_document_bytes: int, authenticated_participant_id: str, current_revision: int, accepted_event: bytes | bytearray | None=None) -> dict[str, object]
~~~

**Llamada** `inspect_baseline_session_state_event(baseline_score, snapshot, event, max_score_bytes, max_document_bytes, authenticated_participant_id, current_revision, accepted_event)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L452) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2982)

## inspect_score_performance_plan_route

[EN](../../../../en/sdk/reference/python/sessions.md#inspect_score_performance_plan_route) · [JA](../../../../ja/sdk/reference/python/sessions.md#inspect_score_performance_plan_route) · [ZH](../../../../zh/sdk/reference/python/sessions.md#inspect_score_performance_plan_route)

**Cuándo usarla**　Consulta el orden de los compases en una canción con repeticiones o saltos.

**Qué se obtiene**　Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Inspeccionar el horario de visita final sin una sesión preparada.

~~~python
inspect_score_performance_plan_route(source: bytes | bytearray, max_bytes: int, plan_id: str) -> dict[str, object]
~~~

**Llamada** `inspect_score_performance_plan_route(source, max_bytes, plan_id)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L123) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## project_draft_session_lifecycle_to_baseline

[EN](../../../../en/sdk/reference/python/sessions.md#project_draft_session_lifecycle_to_baseline) · [JA](../../../../ja/sdk/reference/python/sessions.md#project_draft_session_lifecycle_to_baseline) · [ZH](../../../../zh/sdk/reference/python/sessions.md#project_draft_session_lifecycle_to_baseline)

**Cuándo usarla**　Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4.

**Qué se obtiene**　Reemite el historial de estados en la versión 0.7. Para verificar la proyección, aporta la lista de participantes por separado.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Reescribe un proyecto de ciclo de vida autenticado como una sesión distinta de 0.7.

~~~python
project_draft_session_lifecycle_to_baseline(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], baseline_score: bytes | bytearray, max_document_bytes: int, authenticated_participant_id: str, session_id: str, evidence: Sequence[dict[str, object]]) -> dict[str, object]
~~~

**Llamada** `project_draft_session_lifecycle_to_baseline(source, limits, snapshot, events, baseline_score, max_document_bytes, authenticated_participant_id, session_id, evidence)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L687) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2970)

## read_baseline_session_history

[EN](../../../../en/sdk/reference/python/sessions.md#read_baseline_session_history) · [JA](../../../../ja/sdk/reference/python/sessions.md#read_baseline_session_history) · [ZH](../../../../zh/sdk/reference/python/sessions.md#read_baseline_session_history)

**Cuándo usarla**　Registra los cambios de sesión para recuperarlos al reiniciar.

**Qué se obtiene**　Inicializa un historial, confirma los eventos aceptados y recupera los cambios registrados.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~python
read_baseline_session_history(storage, namespace, max_bytes, limits, max_document_bytes, authenticated_participant_id)
~~~

**Llamada** `read_baseline_session_history(storage, namespace, max_bytes, limits, max_document_bytes, authenticated_participant_id)`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L62) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2792)

## verify_baseline_session_state_history

[EN](../../../../en/sdk/reference/python/sessions.md#verify_baseline_session_state_history) · [JA](../../../../ja/sdk/reference/python/sessions.md#verify_baseline_session_state_history) · [ZH](../../../../zh/sdk/reference/python/sessions.md#verify_baseline_session_state_history)

**Cuándo usarla**　Verifica el estado de una sesión con los registros de inicio y parada.

**Qué se obtiene**　En 0.7, deriva el estado de una instantánea preparada de confianza y sus eventos. En el borrador, contrástalo con los permisos autenticados por el anfitrión.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Estado derivado de una posición sin confianza preparada y los eventos recibidos.

~~~python
verify_baseline_session_state_history(baseline_score: bytes | bytearray, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], limits: OstfpLimits, max_document_bytes: int, authenticated_participant_id: str) -> dict[str, object]
~~~

**Llamada** `verify_baseline_session_state_history(baseline_score, snapshot, events, limits, max_document_bytes, authenticated_participant_id)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L541) · [Contrato de la operación](../../API_REFERENCE.md#draft-ostfp-to-54) · [Ejemplo de uso](../../../../../../examples/sdk/workshop/exchange.py#L17)

## verify_draft_session_lifecycle

[EN](../../../../en/sdk/reference/python/sessions.md#verify_draft_session_lifecycle) · [JA](../../../../ja/sdk/reference/python/sessions.md#verify_draft_session_lifecycle) · [ZH](../../../../zh/sdk/reference/python/sessions.md#verify_draft_session_lifecycle)

**Cuándo usarla**　Verifica el estado de una sesión con los registros de inicio y parada.

**Qué se obtiene**　En 0.7, deriva el estado de una instantánea preparada de confianza y sus eventos. En el borrador, contrástalo con los permisos autenticados por el anfitrión.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Verificar los registros de inicio/stop utilizando la identidad de autoridad autenticada por el llamador.

~~~python
verify_draft_session_lifecycle(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], max_document_bytes: int, authenticated_participant_id: str) -> dict[str, object]
~~~

**Llamada** `verify_draft_session_lifecycle(source, limits, snapshot, events, max_document_bytes, authenticated_participant_id)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L350) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2936)

## verify_draft_session_snapshot

[EN](../../../../en/sdk/reference/python/sessions.md#verify_draft_session_snapshot) · [JA](../../../../ja/sdk/reference/python/sessions.md#verify_draft_session_snapshot) · [ZH](../../../../zh/sdk/reference/python/sessions.md#verify_draft_session_snapshot)

**Cuándo usarla**　Comprueba que la instantánea de sesión corresponde al proyecto antes de reproducirlo.

**Qué se obtiene**　Verifica su vínculo con los materiales aportados.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~python
verify_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, max_document_bytes: int) -> DraftSessionSnapshotVerification
~~~

**Llamada** `verify_draft_session_snapshot(source, limits, snapshot, max_document_bytes)`

**Devuelve** `DraftSessionSnapshotVerification`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L260) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2925)
