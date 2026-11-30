<a id="c--preview--retain-bytes-and-inspect-diagnostics"></a>
# C++ · preliminar · Conservar los bytes originales y consultar diagnósticos

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/bytes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/bytes.md) [![Español](../../../../../images/nav/lang-es.svg)](bytes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/bytes.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/cpp/bytes.md)



Conservar los bytes originales y consultar diagnósticos

[Índice del lenguaje](README.md)

## ArtifactIdentity

[EN](../../../../en/sdk/reference/cpp/bytes.md#artifactidentity) · [JA](../../../../ja/sdk/reference/cpp/bytes.md#artifactidentity) · [ZH](../../../../zh/sdk/reference/cpp/bytes.md#artifactidentity)

**Cuándo usarla**　Comprueba que los bytes guardados o transferidos coinciden con el original.

**Qué se obtiene**　Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes.

**Área de OSTF**　[Utilidades del SDK](../../../../../OVERVIEW.es.md#sdk)

~~~cpp
struct ArtifactIdentity final
~~~

**Miembros públicos**

- `std::uint64_t byteLength`
- `std::string sha256`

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

- `explicit ByteError(const char* code)`
- `const char* code() const noexcept` — Obtenga la razón por la que se ha fallado el procesamiento con un código de error que puede ser identificado por la aplicación.

[Declaración](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L13)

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

- `using Bytes = std::vector<std::uint8_t>`
- `static ByteSequence capture(const Bytes& source, std::uint64_t maxByteLength)` — Obtener los ingresos en el límite superior y mantener un original independiente de la edición posterior.
- `std::uint64_t byteLength() const noexcept` — Examinar el número de activos y los bajos originales para determinar el alcance de la lectura.
- `Bytes copyBytes() const` — Consulte los contenidos conservados como líneas de bajos utilizadas para la serie o comparación. La propiedad se cumple con la Declaración.
- `ArtifactIdentity identify() const` — Obtenga la longitud y el hash para que pueda conectarse más adelante con el mismo origen. Computar la identidad completa utilizando la implementación de la plataforma de host conectada.
- `Bytes copyRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` — Se extrae el rango indicado del original y se utiliza para la lectura y transferencia parcial de los activos. Copiar un intervalo medio abierto sin clamping, incluyendo ramas vacías al final.
- `ByteSequence snapshotRange(std::uint64_t offset, std::uint64_t length, std::uint64_t maxResultBytes) const` — Se extrae el rango indicado del original y se utiliza para la lectura y transferencia parcial de los activos.

**Usado por** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) · [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) · [inspectOstfpPrefix](archive.md#inspectostfpprefix) · [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip)

[Declaración](../../../../../../sdk/cpp/include/ostf/byte_sequence.hpp#L25) · [Contrato de la operación](../../API_REFERENCE.md#byte-and-identity-apis)
