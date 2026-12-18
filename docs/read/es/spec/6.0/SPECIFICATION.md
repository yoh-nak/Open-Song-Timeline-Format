# Open Song Timeline Format 6.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/SPECIFICATION.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/SPECIFICATION.md) [![Español](../../../../images/nav/lang-es.svg)](SPECIFICATION.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/SPECIFICATION.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../spec/6.0/SPECIFICATION.md)


**Especificación publicada · OSTF 6.0.0**

Publicada a partir de `d64393976ac76e5874f2ac4789f5e077de8994b3`. La publicación registra los bytes exactos del catálogo y de las fuentes. [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

Core 6.0.0 · OSTFP Manifest 2.0.0

Esta edición incorpora la especificación escrita OSTF 5.4.0 y los cambios indicados a continuación. Todos los esquemas se pueden resolver localmente. Cada SDK o anfitrión declara las familias, versiones y operaciones concretas que implementa. La versión de la edición identifica el contrato de intercambio y es independiente de la versión del SDK.

<a id="multi-measure-rest"></a>

<a id="長休符の標準表現d6-113developで採用"></a>
## Silencios de varios compases (D6-113, adoptado en develop)

D6-113 añade un código estándar de intervalo para silencios de varios compases a Notation 1.0.0. Es una revisión en desarrollo posterior a la edición publicada 6.0.0. Aplique las restricciones siguientes junto con el esquema de notación. Se conservan las enumeraciones y los identificadores de versión.

[JSON Schema](../../../../../spec/6.0/notation-multi-measure-rest.schema.json) · [OSTF](../../../../../examples/sdk/notation-melody/native-multi-rests.ostf)

~~~text
notation.spans[]    kind = other    code = ostf:multi-measure-rest
start.measureId = first.id     start.offsetQuarter = 0/1
end.measureId = last.id        end.offsetQuarter = last.durationQuarter
eventIds = absent
~~~

El silencio DEBE abarcar al menos dos compases completos consecutivos de una parte en orden escrito. Empieza en cero en el primero y termina en la duración real del último. Resuelva los ID y cuente por orden de compás, nunca a partir del texto del ID, números impresos o visitas de reproducción. Los grupos de una parte no deben solaparse.

Cada compás DEBE conservar un silencio de compás en cada voz, sin notas, adornos, silencios divididos ni grupos irregulares. Excluya anacrusas y compases abreviados. Separe los cambios internos de armadura, compás o clave y los límites de repeticiones o saltos. Muestre los compases individuales si se ocultarían signos necesarios. La agrupación no debe modificar compases, silencios, tiempo, orden ni ataques.

~~~json
{
  "id": "multi-rest:1",
  "kind": "other",
  "code": "ostf:multi-measure-rest",
  "start": {
    "measureId": "bar:1",
    "offsetQuarter": {
      "numerator": 0,
      "denominator": 1
    }
  },
  "end": {
    "measureId": "bar:4",
    "offsetQuarter": {
      "numerator": 4,
      "denominator": 1
    }
  }
}
~~~

La extensión anterior guardaba listas de ID de compás. Conserve los bytes originales y verifique versión, orden, continuidad y silencio antes de sustituir cada grupo por el intervalo estándar equivalente. Las dos codificaciones no deben coexistir. Conserve versiones desconocidas o datos incoherentes y rechace la edición. Los visores sin soporte pueden mostrar silencios individuales. Al desagrupar solo se quita la agrupación.

~~~text
io.github.yoh-nak.ostf.multimeasure-rests 1.0.0
data.groups = [["bar:1", "bar:2", "bar:3", "bar:4"]]
multi-rests.ostf → native-multi-rests.ostf
node examples/sdk/notation-melody/check-multi-rests.mjs AJV_2020_MODULE_PATH
~~~

<a id="lite-filename"></a>

<a id="単体liteの拡張子developで採用した改訂"></a>
## Extensión de los archivos Lite independientes (enmienda en develop)

Una canción nueva de OSTF Lite lleva una sola extensión, por ejemplo `song.ostfl`. Al elegir el nombre para un archivo Lite nuevo, la aplicación debe usar `.ostfl`. El contenido es JSON UTF-8 con `format: "OSTF-Lite"` y `version: "1.0.0"`. Core usa `.ostf` y los proyectos empaquetados usan `.ostfp`.

La edición OSTF 5.4.0 incluye `01-song.ostfl.json`. Los lectores Lite deben aceptar esa nomenclatura anterior. También pueden abrir `song.ostf.json` si su contenido identifica una canción Lite compatible. En los tres casos se comprueban el identificador, la versión y la estructura de la canción.

Para adoptar la nueva extensión basta con renombrar el archivo Lite independiente. Se conservan los bytes, el SHA-256 y las reglas de expansión. Actualiza las referencias a su ruta. Al abrir un archivo existente se conserva su nombre hasta que el usuario pida renombrarlo o guardar una copia.

<a id="適用する規則"></a>
## Reglas aplicables

1. En una partitura suelta, comprueba `format` y `version`. En OSTFP, coteja `packageFormat`, `packageVersion`, la declaración de la partitura en el Manifest y el miembro real. Aplica los vínculos de versiones de 5.4.0, del borrador inicial o de 6.0.0 según la entrada. La [tabla de versiones](CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠) enumera los URI de esquema y versiones de documentos auxiliares adoptados en 6.0.
2. En 5.4.0, los esquemas originales con versión rigen la estructura. El documento `docs/SPECIFICATION.md` del ZIP original y sus textos normativos rigen el significado. Se heredan las cláusulas de 5.3 y anteriores que no se hayan modificado. Aplica los [cambios estructurales y reglas semánticas](NATIVE_MIGRATION_DRAFT.md) de 6.0 solo a los elementos nombrados. Las restricciones exclusivas del primer borrador no se aplican a entradas 6.0.
3. Usa la [tabla de las 19 familias](COMPATIBILITY_AND_MIGRATION.md#54の各系列を60候補と併用する場合) para elegir el propietario, la inclusión, el origen de migración y el destino de proyección. Los esquemas fijados y sus SHA-256 figuran en `families` del [registro de la especificación](../../../../../registry/specification-plan.json). Las rutas a los capítulos normativos están bajo la misma clave de familia en el [inventario de conformidad](../../../../../registry/conformance-inventory.json). Los campos `witnessPaths` y `nextWitness` corresponden a pruebas y tareas de desarrollo.
4. Registra por separado la conservación exacta de bytes, las comprobaciones estructurales y de referencias, la edición, la ejecución o renderizado y la adopción de material generado. Aplaza las ediciones o conversiones afectadas por semántica obligatoria que no se pueda interpretar, indicando destino y motivo. No registres como superadas las comprobaciones omitidas. [Resultados de inspección y conversión](INSPECTION_AND_CONVERSION.md)

<a id="実装時の読み方"></a>
## Guía de lectura para implementar el formato

<a id="継承と適合性の判断"></a>
### Herencia y conformidad

Las siguientes decisiones se adoptan en 6.0. Cada implementación declara las operaciones que efectúa realmente, según los documentos, versiones y límites que admite.

| Decisión | Regla de implementación | Ejemplo |
|---|---|---|
| D6-102 | Identifica las 19 familias 5.4 incluidas por versión, identificador del registro y ruta en el ZIP original. Solo se vuelven a vincular a 6.0 para las funciones y combinaciones adoptadas. | Lite 1.0.0 se expande a Core 5.4.0. Si se necesita 6.0, migra explícitamente tras expandir. |
| D6-103 | Elige exactamente un formato de la tabla de versiones por función activa en Manifest 2.0.0. Resuelve los recursos de generación y reproducibilidad por ruta del documento propietario, tipo e ID de recurso. | Un ZIP puede guardar sesión, instantánea de generación y registro de reproducibilidad. Un recurso compartido puede declararse una vez, pero cada propietario necesita su vínculo. |
| D6-104 | Resuelve referencias según el propietario y dominio declarados. Distingue Source Tick, Performance Tick y Source Frame. Para convertir relojes usa tempo, Visits finitas o recursos vinculados. Al comparar límites en 6.0, calcula con los decimales originales. Los intervalos incluyen el inicio y excluyen el fin. | Los mismos 480 ticks pueden durar tiempos distintos según el recorrido. Mantén las reglas originales al evaluar intercambios 5.4 existentes. |
| D6-105 | El documento propietario define ubicación, espacio de nombres, versión, dependencias y obligatoriedad de la extensión. Conserva los datos opcionales desconocidos. Aplaza operaciones cuyo efecto sobre semántica obligatoria desconocida o un ámbito protegido no pueda determinarse, indicando destino y motivo. | Editar el título puede conservar los bytes de una extensión Core independiente. Aplaza el cambio si una extensión desconocida depende del documento entero. |
| D6-106 | Coteja versión, estructura y semántica en el orden indicado. Aplica únicamente las diferencias expresas de 6.0. Localiza las fuentes en el ZIP incluido y su inventario con versión. | Aunque coincida la declaración, no se puede aceptar una partitura cuyo SHA-256 real sea distinto. |
| D6-107 | Hereda las 17 operaciones del contrato SDK fijado según sus entradas, salidas y fallos observables. Una declaración de compatibilidad identifica versiones, operaciones, dependencias y límites. No exige nombres de función concretos, un anfitrión específico ni implementar las 17 operaciones a la vez. | Un renderizador DSP parcial indica los grafos admitidos y las salidas reales. Confirmar un candidato recibido requiere autoridad del anfitrión y cotejo del estado actual. |
| D6-110 | Asocia a cada resultado el alcance de inspección y de conformidad, los bytes exactos de origen, la identidad resultante y las pérdidas de la conversión. | Al extraer solo la partitura de OSTFP, indica qué documentos auxiliares y recursos se omiten y conserva por separado la identidad del ZIP original. |
| D6-111 | Las rutas de Manifest 2.0.0 usan UTF-8 en NFC y valores escalares asignados en Unicode 15.0.0. Para detectar colisiones elimina el `/` final de directorio y usa `NFC(full-default-case-fold(NFD(path)))`. Los directorios padre implícitos no pueden colisionar con archivos. Las referencias exigen coincidencia exacta del nombre original. | `assets/Straße.wav` y `assets/STRASSE.wav` no pueden coexistir. Si la migración detecta nombres antiguos en conflicto o caracteres no admitidos, indica los afectados y conserva el ZIP original. |

Para comparar una duración 6.0 con un límite en segundos, divide el intervalo en los cambios de tempo y suma `60 × ticks / (PPQ × BPM)` por tramo. Para Performance Tick, sigue el orden de las Visits finitas indicadas. Para Source Frame, usa `frames / sampleRateHz` del recurso vinculado. Si no se resuelve un reloj o referencia necesarios, aplaza la decisión. La igualdad con el límite está dentro del intervalo permitido. [Orden de las Visits finitas](NATIVE_MIGRATION_DRAFT.md#有限visitの順序)

Consulta ejemplos en [Migración con extensiones](NATIVE_MIGRATION_DRAFT.md#独立したcore拡張を保持する限定編集) y [Reglas de lectura de paquetes](PACKAGE_READER_BOUNDARIES.md). Para 5.4 se conservan los esquemas e identificadores originales. Estas decisiones no les añaden campos obligatorios.

<a id="操作別の入口"></a>
### Puntos de entrada por operación

| Operación | Entradas y comprobaciones |
|---|---|
| Abrir una partitura | Conserva los propietarios, ID estables, relojes y unidades originales de notas, partitura, letras, voces, coros, armonía y tomas. Comprueba la versión de cada perfil incluido. |
| Abrir un proyecto | Coteja directorio central, cabeceras locales, rutas y tamaños del ZIP. Verifica los bytes de los miembros con las longitudes y huellas del Manifest. Resuelve los recursos desde el propietario que declara el vínculo. [Reglas de lectura de paquetes](PACKAGE_READER_BOUNDARIES.md) |
| Editar y guardar un proyecto | Coteja el alcance de la edición con la partitura, documentos auxiliares y recursos actuales. Al guardar, actualiza las referencias fijadas y los vínculos a bytes modificados. Identifica por separado el original conservado y la proyección 5.4 del estado musical actual. [Migración y pérdidas](COMPATIBILITY_AND_MIGRATION.md) |
| Trabajar con sonido | Aplica una propuesta de Expression mediante confirmación sobre las notas de destino. Asocia la selección de Production, grafo Portable DSP, plan de edición no destructiva, audio guardado y render real con las identidades correspondientes. |
| Trabajar con generación y sesiones | Conserva solicitudes, candidatos, eventos y observaciones de 5.4 vinculados a sus destinos originales. Identifica expresamente el nuevo estado al crear una sesión preparada o Package Evidence. No declares que toda la semántica de sesiones heredadas en curso o de documentos de generación y reproducibilidad se migró automáticamente a los nuevos documentos de pruebas. |
| Intercambiar con herramientas | Elige versión, operación y límites a partir de las declaraciones de implementación. El anfitrión coteja el proyecto y el ámbito permitido. El [borrador de interoperabilidad de OSTF Tools](OSTF_TOOLS_DRAFT.ja.md) es un contrato opcional en desarrollo. |

Un Manifest 6.0 puede incluir documentos complementarios y metadatos de terceros. Conserva la declaración y los bytes exactos de los documentos no interpretados e informa al consumidor si alguno es obligatorio. La versión 6 del catálogo de distribución incluye la estructura de este descriptor. [Reglas de documentos complementarios](NATIVE_MIGRATION_DRAFT.md#任意補足文書)

<a id="オフライン資料"></a>
## Material de consulta sin conexión

Desde la versión 5 del catálogo, `referenceEntryPoint` apunta a `reference/index.html`. Para cada esquema incluido (18 en la versión 7), busca campos, definiciones y ramas condicionales mediante JSON Pointer y abre sus referencias sin conexión. En `referenceFiles` se registran la longitud en bytes y el SHA-256 de cada página.

En la versión 4 del catálogo de distribución, `specificationEntryPoint` apunta a este texto. El archivo raíz `public-schema-catalog.json` indica rutas, identificadores, longitudes en bytes y SHA-256 de los esquemas. Coteja el material 5.4 fijado con el [ZIP original](../../../../../baseline/OSTF_5.4.0_GitHub_Release.zip) y el [inventario de archivos](../../../../../baseline.lock.json). Abre las rutas siguientes en el ZIP descomprimido.

| Ruta en el ZIP original | Uso |
|---|---|
| `docs/SPECIFICATION.md`, `docs/COMPLETE_MANUAL.md` | Especificación principal y texto normativo integrado, con cláusulas heredadas de versiones anteriores. |
| `docs/PARAMETER_REFERENCE.md`, `docs/COMPLETE_MANUAL.ja.md` | Índice de parámetros 5.4 y guía de implementación en japonés. Para cambios de versión y función en 6.0, usa la tabla anterior. |
| `docs/EXAMPLES_GUIDE.md`, `docs/EXAMPLE_CATALOG.json`, `examples/` | Entradas fijadas, resultados esperados y ejemplos. Al registrar una verificación, indica la entrada y el entorno que se usaron realmente. |
| `docs/SDK_CONTRACT.md`, `docs/IMPLEMENTATION_PROFILES.md` | Significado observable de las 17 operaciones del SDK y formato para declarar su alcance compatible. |
