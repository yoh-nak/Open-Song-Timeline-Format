<a id="python--check-capabilities-and-reproducibility"></a>
# Python · Comprobar capacidades y reproducibilidad

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/evidence.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/evidence.md) [![Español](../../../../../images/nav/lang-es.svg)](evidence.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/evidence.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/python/evidence.md)



Comprobar capacidades y reproducibilidad

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [author_draft_evidence](#author_draft_evidence) | Adjunta pruebas al proyecto e identifica el material al que se refieren. | Vincula la evidencia a su fuente e indica su función al añadirla al paquete. |
| [check_implementation_offer](#check_implementation_offer) | Elige una implementación que admita la operación y cumpla las condiciones. | Comprueba los requisitos de una oferta concreta o selecciona la primera que los cumpla todos en el orden declarado. |
| [describe_capabilities](#describe_capabilities) | Descubre las capacidades del SDK al iniciar la aplicación. | Lee en UTF-8 las operaciones y condiciones declaradas por esta implementación. |
| [DraftEvidenceVerification](#draftevidenceverification) | Verifica que las pruebas externas corresponden al material indicado. | Compara las identidades de los materiales para confirmar el destino de las pruebas. |
| [inspect_implementation_profile](#inspect_implementation_profile) | Averigua qué funciones declara admitir otra aplicación. | Examina su perfil y las referencias locales para identificar capacidades candidatas. |
| [inspect_implementation_profile_evidence](#inspect_implementation_profile_evidence) | Comprueba la estructura y las referencias de las pruebas de una capacidad declarada. | La inspección del grafo sigue las relaciones internas. Para comprobar un perfil de implementación, aporta las pruebas externas. |
| [inspect_packaged_observation_availability](#inspect_packaged_observation_availability) | Comprueba que están disponibles los recursos usados en una observación de reproducibilidad. | Relaciona las referencias de la observación con las pruebas y consulta qué recursos contiene el paquete. |
| [PCM_WAVE_S16LE_DECODER](#pcm_wave_s16le_decoder) | Identificar el decodificador usado para una grabación WAVE | Guarda este identificador en decodedAudio.decoderDescription para la profundidad de bits correspondiente. |
| [PCM_WAVE_S24LE_DECODER](#pcm_wave_s24le_decoder) | Identificar el decodificador usado para una grabación WAVE | Guarda este identificador en decodedAudio.decoderDescription para la profundidad de bits correspondiente. |
| [PcmComparisonUnavailableError](#pcmcomparisonunavailableerror) | Explicar por qué no se pueden comparar dos grabaciones | Consulta qué difiere entre la frecuencia de muestreo, el número de canales o la cantidad de cuadros, junto con ambos valores. |
| [recompute_implementation_observation_equality](#recompute_implementation_observation_equality) | Contrasta un informe de reproducibilidad con datos reales. | Evalúa las condiciones de coincidencia con las referencias verificadas. |
| [recompute_implementation_observation_pcm](#recompute_implementation_observation_pcm) | Medir la diferencia entre grabaciones de distinta profundidad de bits | Compara archivos WAVE de 16 y 24 bits en una misma escala de amplitud para calcular el error máximo o RMS. |
| [recompute_packaged_observation](#recompute_packaged_observation) | Reproduce una observación del paquete con las pruebas indicadas. | Obtén el resultado recalculado con las referencias del paquete y las fuentes externas aportadas. |
| [record_packaged_equality_observation](#record_packaged_equality_observation) | Registra si los recursos locales coinciden en la observación actual. | Ejecuta la comparación con las condiciones de la versión fijada y registra el resultado. |
| [select_offer](#select_offer) | Elige una implementación que admita la operación y cumpla las condiciones. | Comprueba los requisitos de una oferta concreta o selecciona la primera que los cumpla todos en el orden declarado. |
| [validate_reproducibility_graph](#validate_reproducibility_graph) | Comprueba la estructura y las referencias de las pruebas de una capacidad declarada. | La inspección del grafo sigue las relaciones internas. Para comprobar un perfil de implementación, aporta las pruebas externas. |
| [verify_draft_evidence](#verify_draft_evidence) | Verifica que las pruebas externas corresponden al material indicado. | Compara las identidades de los materiales para confirmar el destino de las pruebas. |
| [verify_implementation_observation_bindings](#verify_implementation_observation_bindings) | Comprueba que están disponibles los recursos usados en una observación de reproducibilidad. | Relaciona las referencias de la observación con las pruebas y consulta qué recursos contiene el paquete. |
| [verify_packaged_pcm_audit](#verify_packaged_pcm_audit) | Examina la auditoría PCM recibida junto con un proyecto. | Verifica los registros de auditoría y su procedencia con el paquete de destino. |
| [verify_packaged_pcm_audit_origins](#verify_packaged_pcm_audit_origins) | Examina la auditoría PCM recibida junto con un proyecto. | Verifica los registros de auditoría y su procedencia con el paquete de destino. |
| [verify_pcm_audit_record](#verify_pcm_audit_record) | Verifica el destino y las condiciones de una auditoría de comparación de audio. | Coteja un registro o sus intervalos. La edición de muestras requiere una operación de audio independiente. |
| [verify_pcm_audit_scope](#verify_pcm_audit_scope) | Verifica el destino y las condiciones de una auditoría de comparación de audio. | Coteja un registro o sus intervalos. La edición de muestras requiere una operación de audio independiente. |

## author_draft_evidence

[EN](../../../../en/sdk/reference/python/evidence.md#author_draft_evidence) · [JA](../../../../ja/sdk/reference/python/evidence.md#author_draft_evidence) · [ZH](../../../../zh/sdk/reference/python/evidence.md#author_draft_evidence)

**Cuándo usarla**　Adjunta pruebas al proyecto e identifica el material al que se refieren.

**Qué se obtiene**　Vincula la evidencia a su fuente e indica su función al añadirla al paquete.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Escribir un proyecto de arte vinculante a un proyecto exacto sin ejecución ni observación.

~~~python
author_draft_evidence(source: bytes | bytearray, limits: OstfpLimits, *, kind: Literal['generation-context', 'reproducibility-claim'], identifier: str, history_id: str | None=None) -> dict[str, object]
~~~

**Llamada** `author_draft_evidence(source, limits, kind=kind, identifier=identifier, history_id=history_id)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L14) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1646)

## check_implementation_offer

[EN](../../../../en/sdk/reference/python/evidence.md#check_implementation_offer) · [JA](../../../../ja/sdk/reference/python/evidence.md#check_implementation_offer) · [ZH](../../../../zh/sdk/reference/python/evidence.md#check_implementation_offer)

**Cuándo usarla**　Elige una implementación que admita la operación y cumpla las condiciones.

**Qué se obtiene**　Comprueba los requisitos de una oferta concreta o selecciona la primera que los cumpla todos en el orden declarado.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Compare las condiciones declaradas para una oferta explicitamente nombrada.

~~~python
check_implementation_offer(source: bytes | bytearray, max_byte_length: int, offer_id: str, request: dict[str, object]) -> dict[str, object]
~~~

**Llamada** `check_implementation_offer(source, max_byte_length, offer_id, request)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1400) · [Contrato de la operación](../../API_REFERENCE.md#selecting-a-declared-offer) · [Ejemplo de uso](../../../../../../examples/sdk/check-adoption.py#L25)

## describe_capabilities

[EN](../../../../en/sdk/reference/python/evidence.md#describe_capabilities) · [JA](../../../../ja/sdk/reference/python/evidence.md#describe_capabilities) · [ZH](../../../../zh/sdk/reference/python/evidence.md#describe_capabilities)

**Cuándo usarla**　Descubre las capacidades del SDK al iniciar la aplicación.

**Qué se obtiene**　Lee en UTF-8 las operaciones y condiciones declaradas por esta implementación.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Devolver un nuevo resumen de UTF-8 de las ofertas de operación limitadas de este vinculo.

~~~python
describe_capabilities() -> bytes
~~~

**Llamada** `describe_capabilities()`

**Devuelve** `bytes`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L21) · [Contrato de la operación](../../API_REFERENCE.md#describe-this-implementation) · [Ejemplo de uso](../../../../../../examples/sdk/check-adoption.py#L42)

## DraftEvidenceVerification

[EN](../../../../en/sdk/reference/python/evidence.md#draftevidenceverification) · [JA](../../../../ja/sdk/reference/python/evidence.md#draftevidenceverification) · [ZH](../../../../zh/sdk/reference/python/evidence.md#draftevidenceverification)

**Cuándo usarla**　Verifica que las pruebas externas corresponden al material indicado.

**Qué se obtiene**　Compara las identidades de los materiales para confirmar el destino de las pruebas.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

~~~python
DraftEvidenceVerification
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `project: OstfpInspection` | — |

**Usado por** [verify_draft_evidence](evidence.md#verify_draft_evidence)

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L45)

## inspect_implementation_profile

[EN](../../../../en/sdk/reference/python/evidence.md#inspect_implementation_profile) · [JA](../../../../ja/sdk/reference/python/evidence.md#inspect_implementation_profile) · [ZH](../../../../zh/sdk/reference/python/evidence.md#inspect_implementation_profile)

**Cuándo usarla**　Averigua qué funciones declara admitir otra aplicación.

**Qué se obtiene**　Examina su perfil y las referencias locales para identificar capacidades candidatas.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Inspecciona las referencias de declaración local y mantiene bajos exactos sin resolver elementos de evidencia.

~~~python
inspect_implementation_profile(source: bytes | bytearray, max_byte_length: int) -> dict[str, object]
~~~

**Llamada** `inspect_implementation_profile(source, max_byte_length)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L271) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-adoption.py#L450)

## inspect_implementation_profile_evidence

[EN](../../../../en/sdk/reference/python/evidence.md#inspect_implementation_profile_evidence) · [JA](../../../../ja/sdk/reference/python/evidence.md#inspect_implementation_profile_evidence) · [ZH](../../../../zh/sdk/reference/python/evidence.md#inspect_implementation_profile_evidence)

**Cuándo usarla**　Comprueba la estructura y las referencias de las pruebas de una capacidad declarada.

**Qué se obtiene**　La inspección del grafo sigue las relaciones internas. Para comprobar un perfil de implementación, aporta las pruebas externas.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Verifique un artefacto suministrado y resuelve sólo los tipos de registro de informes nativos apoyados.

~~~python
inspect_implementation_profile_evidence(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int) -> dict[str, object]
~~~

**Llamada** `inspect_implementation_profile_evidence(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L359) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../examples/sdk/check-instrument-adoption.py#L478)

## inspect_packaged_observation_availability

[EN](../../../../en/sdk/reference/python/evidence.md#inspect_packaged_observation_availability) · [JA](../../../../ja/sdk/reference/python/evidence.md#inspect_packaged_observation_availability) · [ZH](../../../../zh/sdk/reference/python/evidence.md#inspect_packaged_observation_availability)

**Cuándo usarla**　Comprueba que están disponibles los recursos usados en una observación de reproducibilidad.

**Qué se obtiene**　Relaciona las referencias de la observación con las pruebas y consulta qué recursos contiene el paquete.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Inspeccionar los vínculos de los recursos Manifest de la observación seleccionada.

~~~python
inspect_packaged_observation_availability(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, *, include_dependencies: bool=True, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**Llamada** `inspect_packaged_observation_availability(source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L444) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2273)

## PCM_WAVE_S16LE_DECODER

[EN](../../../../en/sdk/reference/python/evidence.md#pcm_wave_s16le_decoder) · [JA](../../../../ja/sdk/reference/python/evidence.md#pcm_wave_s16le_decoder) · [ZH](../../../../zh/sdk/reference/python/evidence.md#pcm_wave_s16le_decoder)

**Cuándo usarla**　Identificar el decodificador usado para una grabación WAVE.

**Qué se obtiene**　Guarda este identificador en decodedAudio.decoderDescription para la profundidad de bits correspondiente.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

~~~python
PCM_WAVE_S16LE_DECODER = 'ostf-sdk-riff-wave-s16le-v1'
~~~

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1055) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations)

## PCM_WAVE_S24LE_DECODER

[EN](../../../../en/sdk/reference/python/evidence.md#pcm_wave_s24le_decoder) · [JA](../../../../ja/sdk/reference/python/evidence.md#pcm_wave_s24le_decoder) · [ZH](../../../../zh/sdk/reference/python/evidence.md#pcm_wave_s24le_decoder)

**Cuándo usarla**　Identificar el decodificador usado para una grabación WAVE.

**Qué se obtiene**　Guarda este identificador en decodedAudio.decoderDescription para la profundidad de bits correspondiente.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Identifica PCM lineal empaquetado de 24 bits con signo en un flujo RIFF/WAVE compatible.

~~~python
PCM_WAVE_S24LE_DECODER = 'ostf-sdk-riff-wave-s24le-v1'
~~~

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1056) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations)

## PcmComparisonUnavailableError

[EN](../../../../en/sdk/reference/python/evidence.md#pcmcomparisonunavailableerror) · [JA](../../../../ja/sdk/reference/python/evidence.md#pcmcomparisonunavailableerror) · [ZH](../../../../zh/sdk/reference/python/evidence.md#pcmcomparisonunavailableerror)

**Cuándo usarla**　Explicar por qué no se pueden comparar dos grabaciones.

**Qué se obtiene**　Consulta qué difiere entre la frecuencia de muestreo, el número de canales o la cantidad de cuadros, junto con ambos valores.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Un error de comparación después de la evidencia y ambos operadores de PCM fueron verificados.

~~~python
PcmComparisonUnavailableError
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `__init__(self, message, verified_evidence, field, subject, reference)` | — |
| `to_audit_record(self, *, include_package_identity: bool=True) -> dict[str, object]` | Las condiciones que no pudieron efectuar la comparación sonora se dejan en el registro de auditoría. Describe este cheque local sin incorporar informes originales o bytes de recursos. |

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1072) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations)

## recompute_implementation_observation_equality

[EN](../../../../en/sdk/reference/python/evidence.md#recompute_implementation_observation_equality) · [JA](../../../../ja/sdk/reference/python/evidence.md#recompute_implementation_observation_equality) · [ZH](../../../../zh/sdk/reference/python/evidence.md#recompute_implementation_observation_equality)

**Cuándo usarla**　Contrasta un informe de reproducibilidad con datos reales.

**Qué se obtiene**　Evalúa las condiciones de coincidencia con las referencias verificadas.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Recomputar un criterio de igualdad nativa sobre los vínculos de recursos verificados.

~~~python
recompute_implementation_observation_equality(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**Llamada** `recompute_implementation_observation_equality(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L941) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2320)

## recompute_implementation_observation_pcm

[EN](../../../../en/sdk/reference/python/evidence.md#recompute_implementation_observation_pcm) · [JA](../../../../ja/sdk/reference/python/evidence.md#recompute_implementation_observation_pcm) · [ZH](../../../../zh/sdk/reference/python/evidence.md#recompute_implementation_observation_pcm)

**Cuándo usarla**　Medir la diferencia entre grabaciones de distinta profundidad de bits.

**Qué se obtiene**　Compara archivos WAVE de 16 y 24 bits en una misma escala de amplitud para calcular el error máximo o RMS.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

![Muestras del canal derecho en la misma escala de amplitud](../../../../../images/workshop/es/pcm-depth.svg)

En la escala de 24 bits solo cambia la muestra derecha del segundo cuadro, de −256 a −255. La segunda muestra del canal derecho difiere en un paso de 24 bits.

Compara muestras normalizadas de grabaciones WAVE vinculadas de 16 o 24 bits con signo.

~~~python
recompute_implementation_observation_pcm(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, max_compared_frames: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**Llamada** `recompute_implementation_observation_pcm(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, max_compared_frames, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1279) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../examples/sdk/pcm-depth/compare.py#L10)

## recompute_packaged_observation

[EN](../../../../en/sdk/reference/python/evidence.md#recompute_packaged_observation) · [JA](../../../../ja/sdk/reference/python/evidence.md#recompute_packaged_observation) · [ZH](../../../../zh/sdk/reference/python/evidence.md#recompute_packaged_observation)

**Cuándo usarla**　Reproduce una observación del paquete con las pruebas indicadas.

**Qué se obtiene**　Obtén el resultado recalculado con las referencias del paquete y las fuentes externas aportadas.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Recomputar con los enlaces de paquete y las pruebas externas explicitamente suministradas.

~~~python
recompute_packaged_observation(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int, max_compared_frames: int | None=None, *, include_dependencies: bool=True, include_process_resources: bool=False, include_observation_environment_resources: bool=False, external_resources: dict[str, bytes | bytearray] | None=None) -> dict[str, object]
~~~

**Llamada** `recompute_packaged_observation(source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, max_resource_bytes, max_total_resource_bytes, max_compared_frames, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources, external_resources=external_resources)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L470) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../examples/sdk/pcm-depth/compare-project.py#L10)

## record_packaged_equality_observation

[EN](../../../../en/sdk/reference/python/evidence.md#record_packaged_equality_observation) · [JA](../../../../ja/sdk/reference/python/evidence.md#record_packaged_equality_observation) · [ZH](../../../../zh/sdk/reference/python/evidence.md#record_packaged_equality_observation)

**Cuándo usarla**　Registra si los recursos locales coinciden en la observación actual.

**Qué se obtiene**　Ejecuta la comparación con las condiciones de la versión fijada y registra el resultado.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Ejecutar una reivindicación de igualdad de reproductividad sin condiciones fija contra sus vínculos locales Manifest.

~~~python
record_packaged_equality_observation(project: OstfpInspection, claim_id: str, actor: dict, max_total_resource_bytes: int) -> dict
~~~

**Llamada** `record_packaged_equality_observation(project, claim_id, actor, max_total_resource_bytes)`

**Devuelve** `dict`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L982) · [Contrato de la operación](../../API_REFERENCE.md#record-a-packaged-equality-observation) · [Ejemplo de uso](../../../../../../examples/sdk/observe_equality.py#L18)

## select_offer

[EN](../../../../en/sdk/reference/python/evidence.md#select_offer) · [JA](../../../../ja/sdk/reference/python/evidence.md#select_offer) · [ZH](../../../../zh/sdk/reference/python/evidence.md#select_offer)

**Cuándo usarla**　Elige una implementación que admita la operación y cumpla las condiciones.

**Qué se obtiene**　Comprueba los requisitos de una oferta concreta o selecciona la primera que los cumpla todos en el orden declarado.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Seleccione la primera declaración totalmente correspondiente en orden de documento.

~~~python
select_offer(source: bytes | bytearray, max_byte_length: int, request: dict[str, object]) -> dict[str, object]
~~~

**Llamada** `select_offer(source, max_byte_length, request)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1412) · [Contrato de la operación](../../API_REFERENCE.md#selecting-a-declared-offer) · [Ejemplo de uso](../../../../../../examples/sdk/check-adoption.py#L24)

## validate_reproducibility_graph

[EN](../../../../en/sdk/reference/python/evidence.md#validate_reproducibility_graph) · [JA](../../../../ja/sdk/reference/python/evidence.md#validate_reproducibility_graph) · [ZH](../../../../zh/sdk/reference/python/evidence.md#validate_reproducibility_graph)

**Cuándo usarla**　Comprueba la estructura y las referencias de las pruebas de una capacidad declarada.

**Qué se obtiene**　La inspección del grafo sigue las relaciones internas. Para comprobar un perfil de implementación, aporta las pruebas externas.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Validar las declaraciones documentales sin seleccionar o ejecutar una observación.

~~~python
validate_reproducibility_graph(source: bytes | bytearray, max_bytes: int, max_findings: int | None=None) -> dict[str, object]
~~~

**Llamada** `validate_reproducibility_graph(source, max_bytes, max_findings)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L675) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2119)

## verify_draft_evidence

[EN](../../../../en/sdk/reference/python/evidence.md#verify_draft_evidence) · [JA](../../../../ja/sdk/reference/python/evidence.md#verify_draft_evidence) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_draft_evidence)

**Cuándo usarla**　Verifica que las pruebas externas corresponden al material indicado.

**Qué se obtiene**　Compara las identidades de los materiales para confirmar el destino de las pruebas.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Verifique el JSON externo limitado contra el paquete de proyecto exacto que afirma.

~~~python
verify_draft_evidence(source: bytes | bytearray, limits: OstfpLimits, evidence: bytes | bytearray, max_evidence_bytes: int) -> DraftEvidenceVerification
~~~

**Llamada** `verify_draft_evidence(source, limits, evidence, max_evidence_bytes)`

**Devuelve** `DraftEvidenceVerification`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L51) · [Contrato de la operación](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L1427)

## verify_implementation_observation_bindings

[EN](../../../../en/sdk/reference/python/evidence.md#verify_implementation_observation_bindings) · [JA](../../../../ja/sdk/reference/python/evidence.md#verify_implementation_observation_bindings) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_implementation_observation_bindings)

**Cuándo usarla**　Comprueba que están disponibles los recursos usados en una observación de reproducibilidad.

**Qué se obtiene**　Relaciona las referencias de la observación con las pruebas y consulta qué recursos contiene el paquete.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Verificar los vínculos de artefacto de una observación reportada como encuentro o no encuentro.

~~~python
verify_implementation_observation_bindings(source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool=False, include_process_resources: bool=False, include_observation_environment_resources: bool=False) -> dict[str, object]
~~~

**Llamada** `verify_implementation_observation_bindings(source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L407) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2244)

## verify_packaged_pcm_audit

[EN](../../../../en/sdk/reference/python/evidence.md#verify_packaged_pcm_audit) · [JA](../../../../ja/sdk/reference/python/evidence.md#verify_packaged_pcm_audit) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_packaged_pcm_audit)

**Cuándo usarla**　Examina la auditoría PCM recibida junto con un proyecto.

**Qué se obtiene**　Verifica los registros de auditoría y su procedencia con el paquete de destino.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verificar los pinos de archivo, la procedencia y los bytes de evidencia seleccionados sin perturbar la comparación.

~~~python
verify_packaged_pcm_audit(audit: object, source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, project: OstfpInspection, member_path: str, max_report_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int, *, external_resources: dict[str, bytes | bytearray] | None=None, include_dependencies: bool | None=None, include_process_resources: bool | None=None, include_observation_environment_resources: bool | None=None) -> dict[str, object]
~~~

**Llamada** `verify_packaged_pcm_audit(audit, source, max_profile_bytes, claim_id, evidence_index, project, member_path, max_report_bytes, max_resource_bytes, max_total_resource_bytes, external_resources=external_resources, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1208) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2645)

## verify_packaged_pcm_audit_origins

[EN](../../../../en/sdk/reference/python/evidence.md#verify_packaged_pcm_audit_origins) · [JA](../../../../ja/sdk/reference/python/evidence.md#verify_packaged_pcm_audit_origins) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_packaged_pcm_audit_origins)

**Cuándo usarla**　Examina la auditoría PCM recibida junto con un proyecto.

**Qué se obtiene**　Verifica los registros de auditoría y su procedencia con el paquete de destino.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Recuerda el paquete salvado/clasificación externa de los recursos listados.

~~~python
verify_packaged_pcm_audit_origins(audit: object, project: OstfpInspection, member_path: str, max_report_bytes: int) -> dict[str, object]
~~~

**Llamada** `verify_packaged_pcm_audit_origins(audit, project, member_path, max_report_bytes)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1175) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2639)

## verify_pcm_audit_record

[EN](../../../../en/sdk/reference/python/evidence.md#verify_pcm_audit_record) · [JA](../../../../ja/sdk/reference/python/evidence.md#verify_pcm_audit_record) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_pcm_audit_record)

**Cuándo usarla**　Verifica el destino y las condiciones de una auditoría de comparación de audio.

**Qué se obtiene**　Coteja un registro o sus intervalos. La edición de muestras requiere una operación de audio independiente.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Recoge el informe y los recursos explicitamente listados en una versión 1 de la auditoría local.

~~~python
verify_pcm_audit_record(audit: object, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int) -> dict[str, object]
~~~

**Llamada** `verify_pcm_audit_record(audit, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1149) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2565)

## verify_pcm_audit_scope

[EN](../../../../en/sdk/reference/python/evidence.md#verify_pcm_audit_scope) · [JA](../../../../ja/sdk/reference/python/evidence.md#verify_pcm_audit_scope) · [ZH](../../../../zh/sdk/reference/python/evidence.md#verify_pcm_audit_scope)

**Cuándo usarla**　Verifica el destino y las condiciones de una auditoría de comparación de audio.

**Qué se obtiene**　Coteja un registro o sus intervalos. La edición de muestras requiere una operación de audio independiente.

**Área de OSTF**　[Perfiles y evidencias](../../../../../OVERVIEW.es.md#assurance)

Recoge todas las pruebas requeridas por el alcance de observación seleccionado del llamador.

~~~python
verify_pcm_audit_scope(audit: object, source: bytes | bytearray, max_profile_bytes: int, claim_id: str, evidence_index: int, report_source: bytes | bytearray, max_report_bytes: int, supplied_resources: dict[str, bytes | bytearray], max_resource_bytes: int, max_total_resource_bytes: int, *, include_dependencies: bool | None=None, include_process_resources: bool | None=None, include_observation_environment_resources: bool | None=None) -> dict[str, object]
~~~

**Llamada** `verify_pcm_audit_scope(audit, source, max_profile_bytes, claim_id, evidence_index, report_source, max_report_bytes, supplied_resources, max_resource_bytes, max_total_resource_bytes, include_dependencies=include_dependencies, include_process_resources=include_process_resources, include_observation_environment_resources=include_observation_environment_resources)`

**Devuelve** `dict[str, object]`

[Declaración](../../../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1231) · [Contrato de la operación](../../API_REFERENCE.md#implementation-profile-10-declarations) · [Ejemplo de uso](../../../../../../sdk/python/tests/test_bytes.py#L2570)
