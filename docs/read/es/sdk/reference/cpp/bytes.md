<a id="c--preview--retain-bytes-and-inspect-diagnostics"></a>
# C++ · preliminar · Conservar los bytes originales y consultar diagnósticos

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/bytes.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/cpp/bytes.md)



Conservar los bytes originales y consultar diagnósticos

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [ArtifactIdentity](#artifactidentity) | Identificar los bytes exactos recibidos de otra aplicación. | Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes. |
| [ByteError](#byteerror) | Trata los errores de lectura según su causa. | Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar. |
| [ByteSequence](#bytesequence) | Conservar los bytes originales al analizar o editar un documento. | Conserva los bytes dentro del límite indicado y lee intervalos de ellos más adelante. |
| [IProjectSyncSource](#iprojectsyncsource) | Quiero obtener las últimas vistas autorizadas de la herramienta VST3 | Más de una modificación de la lectura. |
| [IProjectSyncTool](#iprojectsynctool) | Quiero conectar la suscripción a la herramienta de VST3 y notificar su modificación. | Se puede conectar o desactivar el lector y notificar la modificación después de la confirmación. |
| [IProjectSyncView](#iprojectsyncview) | Me gustaría compartir una gran imagen en varias ocasiones. | Lea el rango de bytes de la vista fijada en la misma modificación. |
| [project_sync_source_iid](#project_sync_source_iid) | Quiero ver la interfaz de suscripciones. | Obtenga el ID de prueba que se utiliza para obtener un snapshot dedicado a la lectura. |
| [project_sync_tool_iid](#project_sync_tool_iid) | Quiero encontrar la respuesta sincronizada en el instante real de VST3. | Obtenga el ID de prueba que se utiliza para la visualización de la interfaz de sincronización. |
| [project_sync_view_iid](#project_sync_view_iid) | Quiero ver la interfaz de visualización fijada para modificar. | Obtenga el ID de acción de prueba para leer la longitud y el alcance de la vista. |

## ArtifactIdentity

[EN](../../../../en/sdk/reference/cpp/bytes.md#artifactidentity) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#artifactidentity) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#artifactidentity)

**Cuándo usarla**　Comprueba que los bytes guardados o transferidos coinciden con el original.

**Qué se obtiene**　Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

~~~cpp
struct ArtifactIdentity final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::uint64_t byteLength` | — |
| `std::string sha256` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L19) · [Contrato de la operación](../../API_REFERENCE.md#identity-value)

## ByteError

[EN](../../../../en/sdk/reference/cpp/bytes.md#byteerror) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#byteerror) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#byteerror)

**Cuándo usarla**　Trata los errores de lectura según su causa.

**Qué se obtiene**　Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

~~~cpp
class ByteError final : public std::runtime_error
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `explicit ByteError(const char* code)` | — |
| `const char* code() const noexcept` | Obtenga la razón por la que se ha fallado el procesamiento con un código de error que puede ser identificado por la aplicación. |

[Declaración](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L13) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory)

## ByteSequence

[EN](../../../../en/sdk/reference/cpp/bytes.md#bytesequence) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#bytesequence) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#bytesequence)

**Cuándo usarla**　Conserva los bytes originales aunque cambie el búfer de entrada.

**Qué se obtiene**　Conserva los bytes dentro del límite indicado y lee intervalos de ellos más adelante.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

Un snapshot original propiedad para los lectores y editores de control-trade.

~~~cpp
class ByteSequence final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `using Bytes = std::vector<std::uint8_t>` | — |
| `static ByteSequence capture(const Bytes& source, std::uint64_t maxByteLength)` | Obtener los ingresos en el límite superior y mantener un original independiente de la edición posterior. |
| `std::uint64_t byteLength() const noexcept` | Examinar el número de activos y los bajos originales para determinar el alcance de la lectura. |
| `Bytes copyBytes() const` | Consulte los contenidos conservados como líneas de bajos utilizadas para la serie o comparación. La propiedad se cumple con la Declaración. |
| `ArtifactIdentity identify() const` | Obtenga la longitud y el hash para que pueda conectarse más adelante con el mismo origen. Computar la identidad completa utilizando la implementación de la plataforma de host conectada. |
| `Bytes copyRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` | Se extrae el rango indicado del original y se utiliza para la lectura y transferencia parcial de los activos. Copiar un intervalo medio abierto sin clamping, incluyendo ramas vacías al final. |
| `ByteSequence snapshotRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` | Se extrae el rango indicado del original y se utiliza para la lectura y transferencia parcial de los activos. |

**Usado por** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) · [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) · [inspectOstfpPrefix](archive.md#inspectostfpprefix) · [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip)

[Declaración](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L25) · [Contrato de la operación](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## IProjectSyncSource

[EN](../../../../en/sdk/reference/cpp/bytes.md#iprojectsyncsource) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#iprojectsyncsource) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#iprojectsyncsource)

**Cuándo usarla**　Quiero obtener las últimas vistas autorizadas de la herramienta VST3.

**Qué se obtiene**　Más de una modificación de la lectura.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
class IProjectSyncSource : public Steinberg::FUnknown
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API capture( Steinberg::uint64 minimumRevision, IProjectSyncView** view) = 0` | Obtener los ingresos en el límite superior y mantener un original independiente de la edición posterior. El éxito devuelve una referencia de snapshot propiedad. Una fuente revocada rechaza la captura. |

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L24)

## IProjectSyncTool

[EN](../../../../en/sdk/reference/cpp/bytes.md#iprojectsynctool) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#iprojectsynctool) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#iprojectsynctool)

**Cuándo usarla**　Quiero conectar la suscripción a la herramienta de VST3 para notificar su modificación.

**Qué se obtiene**　Se puede conectar o desactivar el lector y notificar la modificación después de la confirmación.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
class IProjectSyncTool : public Steinberg::FUnknown
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API setProjectSyncSource(IProjectSyncSource* source) = 0` | Un apéndice exitoso mantiene la fuente; el nulo se deshace y la libera. |
| `virtual Steinberg::tresult PLUGIN_API projectChanged(Steinberg::uint64 revision) = 0` | Marca una nueva revisión en espera. Lea la vista en el camino de control después de regresar. |

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L31)

## IProjectSyncView

[EN](../../../../en/sdk/reference/cpp/bytes.md#iprojectsyncview) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#iprojectsyncview) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#iprojectsyncview)

**Cuándo usarla**　Me gustaría leer una gran serie de imágenes en varias ocasiones.

**Qué se obtiene**　Lea el rango de bytes de la vista fijada en la misma modificación.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
class IProjectSyncView : public Steinberg::FUnknown
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API describe( Steinberg::uint64* revision, Steinberg::uint64* byteLength) = 0` | La visión autorizada, inmutable y inmutable. El llamador posee el buffer de salida. |
| `virtual Steinberg::tresult PLUGIN_API copy( Steinberg::uint64 offset, char* buffer, Steinberg::uint32 length) = 0` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L15)

## project_sync_source_iid

[EN](../../../../en/sdk/reference/cpp/bytes.md#project_sync_source_iid) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#project_sync_source_iid) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#project_sync_source_iid)

**Cuándo usarla**　Quiero ver la interfaz de suscripciones.

**Qué se obtiene**　Obtenga el ID de prueba que se utiliza para obtener un snapshot dedicado a la lectura.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
inline constexpr Steinberg::TUID project_sync_source_iid = INLINE_UID(0x4989CF30, 0xE7E24DFA, 0xA912795D, 0x70123C11)
~~~

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L10)

## project_sync_tool_iid

[EN](../../../../en/sdk/reference/cpp/bytes.md#project_sync_tool_iid) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#project_sync_tool_iid) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#project_sync_tool_iid)

**Cuándo usarla**　Quiero encontrar la respuesta sincronizada en el instante real de VST3.

**Qué se obtiene**　Obtenga el ID de prueba que se utiliza para la visualización de la interfaz de sincronización.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Revisión Experimental 1 ABI. Confirmar el IID en el componente vivo.

~~~cpp
inline constexpr Steinberg::TUID project_sync_tool_iid = INLINE_UID(0xC1531D84, 0x9FA94391, 0x8EC71719, 0x05C48301)
~~~

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L8)

## project_sync_view_iid

[EN](../../../../en/sdk/reference/cpp/bytes.md#project_sync_view_iid) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#project_sync_view_iid) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#project_sync_view_iid)

**Cuándo usarla**　Quiero ver la interfaz de visualización fijada para modificar.

**Qué se obtiene**　Obtenga el ID de acción de prueba para leer la longitud y el alcance de la vista.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
inline constexpr Steinberg::TUID project_sync_view_iid = INLINE_UID(0x8F6737F4, 0x47A54AF3, 0x91CF36B9, 0xB940AF19)
~~~

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_project_sync_vst3_draft.hpp#L12)
