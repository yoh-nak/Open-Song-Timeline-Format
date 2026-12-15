<a id="c--preview--open-packages-and-resolve-resources"></a>
# C++ · preliminar · Abrir proyectos y resolver recursos

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/archive.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/archive.md) [![Español](../../../../../images/nav/lang-es.svg)](archive.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/archive.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/cpp/archive.md)



Abrir proyectos y resolver recursos

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [classifyOstfpVersions](#classifyostfpversions) | Elegir un lector para las versiones declaradas de partitura y paquete. | Distingue las combinaciones de versiones conocidas de las incompatibles. |
| [DecodeOstfpManifest](#decodeostfpmanifest) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [decodeOstfpManifestJson](#decodeostfpmanifestjson) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [identifyOstfpDeclaredVersions](#identifyostfpdeclaredversions) | Elige el lector tras consultar la versión declarada. | Lee la versión de la partitura y, en paquetes, la del Manifest. El contenido se comprueba aparte. |
| [identifyOstfScoreVersion](#identifyostfscoreversion) | Elige el lector tras consultar la versión declarada. | Lee la versión de la partitura y, en paquetes, la del Manifest. El contenido se comprueba aparte. |
| [InflateOstfpMember](#inflateostfpmember) | Proporciona un descompresor de recursos o documentos ZIP comprimidos con Deflate. | Pasa al lector una función que descomprima un miembro en un búfer del tamaño requerido. |
| [inflateOstfpWithZlib](#inflateostfpwithzlib) | Proporciona un descompresor de recursos o documentos ZIP comprimidos con Deflate. | Pasa al lector una función que descomprima un miembro en un búfer del tamaño requerido. |
| [inspectCandidatePreparedSessionRoute](#inspectcandidatepreparedsessionroute) | Elige una ruta de ejecución al preparar una sesión. | Consulta las rutas declaradas para decidir la posición inicial y el recorrido. |
| [inspectOstfpPrefix](#inspectostfpprefix) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [inspectOstfpReadOnly](#inspectostfpreadonly) | Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño. | Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos. |
| [inspectOstfpStoredZip](#inspectostfpstoredzip) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspectOstfpZip](#inspectostfpzip) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspectOstfpZip](#inspectostfpzip-1) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspectOstfpZip32](#inspectostfpzip32) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspectOstfScoreOverview](#inspectostfscoreoverview) | Crea una primera vista de línea temporal o de acordes en un anfitrión C++. | Consulta el título, PPQ, pistas, notas, tempos, acordes, escalas y plan de ejecución guardados. |
| [inspectSuppliedCoreResource](#inspectsuppliedcoreresource) | Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core | Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico. |
| [OstfChordVoicing](#ostfchordvoicing) | Muestra en el teclado la disposición de voces escrita para un acorde. | Lee las alturas MIDI y las velocidades por nota cuando se hayan indicado. |
| [OstfClipOverview](#ostfclipoverview) | Coloca un clip en la vista de arreglo y muestra sus notas. | Lee el ID del clip, su inicio, duración y notas. |
| [OstfDirectionOverview](#ostfdirectionoverview) | Muestra las indicaciones de ejecución de una pista a lo largo del tiempo. | Lee la posición, el tipo y los detalles aplicables de cada indicación, como tesitura, fraseo o improvisación. |
| [OstfEffectiveKeyScale](#ostfeffectivekeyscale) | Muestra en el teclado notas guía según la tonalidad vigente en el cursor. | Usa la tónica y los intervalos resueltos. Una tonalidad desconocida o no compatible no devuelve valor. |
| [ostfEffectiveKeyScale](#ostfeffectivekeyscale-1) | Muestra en el teclado notas guía según la tonalidad vigente en el cursor. | Usa la tónica y los intervalos resueltos. Una tonalidad desconocida o no compatible no devuelve valor. |
| [ostfElapsedSampleFrames](#ostfelapsedsampleframes) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [ostfElapsedScoreSeconds](#ostfelapsedscoreseconds) | Mostrar la duración de un pasaje seleccionado. | Devuelve los segundos transcurridos entre dos ticks de la partitura, teniendo en cuenta los cambios de tempo. A 480 PPQ, un pulso a 120 BPM y otro a 60 BPM duran 1,5 segundos. |
| [ostfElapsedSourceSampleFrames](#ostfelapsedsourcesampleframes) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [OstfHarmonySpan](#ostfharmonyspan) | Dibujar un acorde o escala durante su intervalo escrito. | [inspectOstfScoreOverview](#inspectostfscoreoverview) devuelve un resumen de la partitura que incluye `chords` O el `scales` define un tramo. Su posición y longitud en ticks permiten dibujarlo con la etiqueta, las alturas y los destinos guardados. |
| [OstfHarmonyTarget](#ostfharmonytarget) | Averiguar a qué acorde o pista se aplica una escala. | [OstfHarmonySpan](#ostfharmonyspan) y `targets` contiene pares de tipos e identificadores de destino. Si el tipo es chord, vincula la escala al tramo de acorde con el mismo ID. |
| [OstfImprovisationOverview](#ostfimprovisationoverview) | Elegir las alturas que puede usar una frase improvisada. | [inspectOstfScoreOverview](#inspectostfscoreoverview) devuelve instrucciones de interpretación de la pista. Indican de dónde vienen las notas para improvisar y si son obligatorias o recomendadas. El llamador combina los identificadores de escala, o la tónica y los intervalos explícitos, para elegir notas y generar la frase. |
| [OstfKeyChangeOverview](#ostfkeychangeoverview) | Muestra modulaciones de la canción en la línea temporal. | Consulta la posición de cada cambio y la tonalidad que entra en vigor. |
| [OstfKeyOverview](#ostfkeyoverview) | Averigua cómo está definida la tonalidad de una canción. | Distingue los estados declarados y usa la tónica y el modo cuando estén indicados. |
| [OstfMeterOverview](#ostfmeteroverview) | Dibuja guías de pulsos y compases donde cambia el compás. | Lee la posición de aplicación y el numerador y denominador del compás. |
| [OstfNoteOverview](#ostfnoteoverview) | Dibuja notas con altura y golpes de percusión en carriles distintos. | Lee la posición, la duración y el destino de cada nota como altura o ranura de sonido. |
| [OstfpDeclaredVersions](#ostfpdeclaredversions) | Elige el lector tras consultar la versión declarada. | Lee la versión de la partitura y, en paquetes, la del Manifest. El contenido se comprueba aparte. |
| [OstfPerformancePlanOverview](#ostfperformanceplanoverview) | Consulta el orden de los compases en una canción con repeticiones o saltos. | Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado. |
| [OstfpExternalAssetAssessment](#ostfpexternalassetassessment) | Distinguir fallos de recursos obligatorios y ausencias de recursos opcionales | Obtén la identidad del archivo original, los diagnósticos y los ID de recursos opcionales pendientes. |
| [OstfpExternalAssetFinding](#ostfpexternalassetfinding) | Localizar un fallo de verificación de recursos externos | Obtén el código de diagnóstico, el ID de destino, el JSON Pointer y la causa. |
| [OstfPhrasingOverview](#ostfphrasingoverview) | Lee las condiciones de fraseo antes de generar una melodía. | Consulta la longitud, densidad de ataques, contorno y motivos indicados por el autor. |
| [OstfPitchRangeDirectionOverview](#ostfpitchrangedirectionoverview) | Mantén la frase generada dentro de la tesitura indicada para esa parte. | Lee las alturas mínima y máxima declaradas y el tipo de restricción. |
| [OstfpManifestProjection](#ostfpmanifestprojection) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [OstfpMemberDeclaration](#ostfpmemberdeclaration) | Localiza un miembro de un ZIP y consulta su tamaño. | Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración. |
| [OstfpPrefixInspection](#ostfpprefixinspection) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [OstfpPreparedSessionRoute](#ostfppreparedsessionroute) | Elige una ruta de ejecución al preparar una sesión. | Consulta las rutas declaradas para decidir la posición inicial y el recorrido. |
| [OstfpReadOnlyInspection](#ostfpreadonlyinspection) | Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño. | Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos. |
| [OstfpReadOnlyLimits](#ostfpreadonlylimits) | Limita el consumo de memoria al abrir un proyecto grande. | Fija límites adecuados para el tamaño del archivo, número de miembros y volumen descomprimido. |
| [OstfpReadOnlyScore](#ostfpreadonlyscore) | Entrega la partitura interna a un visor de solo lectura. | Coteja el miembro y la cabecera de Score y obtén los bytes originales y su familia de versiones. |
| [OstfpResourceBinding](#ostfpresourcebinding) | Localiza el recurso del paquete al que apunta un ID en un documento. | Sigue los vínculos por documento, tipo e ID para detectar recursos sin resolver. |
| [OstfpStoredMember](#ostfpstoredmember) | Localiza un miembro de un ZIP y consulta su tamaño. | Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración. |
| [OstfpStoredZipInspection](#ostfpstoredzipinspection) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [OstfpSuppliedExternalAsset](#ostfpsuppliedexternalasset) | Entregar recursos externos seleccionados por el host | Vincula un ID de recurso del Manifest con bytes inmutables ya obtenidos. |
| [ostfpUnicode15PathKey](#ostfpunicode15pathkey) | Detecta colisiones entre rutas con grafías Unicode equivalentes. | Comprueba las formas de ruta admitidas y crea una clave de comparación. Usa la ruta original para leer el miembro. |
| [OstfpUnicodePathKey](#ostfpunicodepathkey) | Detecta colisiones entre rutas con grafías Unicode equivalentes. | Comprueba las formas de ruta admitidas y crea una clave de comparación. Usa la ruta original para leer el miembro. |
| [OstfpVersionFamily](#ostfpversionfamily) | Elegir un lector para las versiones declaradas de partitura y paquete. | Distingue las combinaciones de versiones conocidas de las incompatibles. |
| [OstfSampleFrameFraction](#ostfsampleframefraction) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [OstfScoreOverview](#ostfscoreoverview) | Crea una primera vista de línea temporal o de acordes en un anfitrión C++. | Consulta el título, PPQ, pistas, notas, tempos, acordes, escalas y plan de ejecución guardados. |
| [OstfSectionOverview](#ostfsectionoverview) | Muestra secciones como la introducción o el estribillo en la línea temporal. | Usa el ID, el nombre, el inicio y la duración para situar la etiqueta y el intervalo. |
| [OstfSongScaleOverview](#ostfsongscaleoverview) | Consulta la escala indicada para toda la canción. | Lee su ID, tónica, intervalos y nombre visible si está presente. |
| [OstfSpecialTrackOverview](#ostfspecialtrackoverview) | Distingue las pistas de letra o voz de las pistas de notas ordinarias. | Identifica el tipo de pista especializada y el documento, voz o pista a los que apunta. |
| [OstfSpelledPitchClass](#ostfspelledpitchclass) | Distingue grafías enarmónicas en el cifrado de acordes. | Conserva el nombre y la alteración para mostrar C♯ y D♭ con su grafía original. |
| [OstfTempoOverview](#ostftempooverview) | Sitúa los cambios de tempo en la pista de tempo. | Lee el tick de inicio y los BPM vigentes desde ese punto. |
| [OstfTimelineOverview](#ostftimelineoverview) | Construye la línea temporal de la canción para mostrarla. | Sitúa cambios de tempo, compás y tonalidad y las secciones sobre el mismo eje de ticks de Score. |
| [OstfTrackOverview](#ostftrackoverview) | Localiza los clips de una parte desde la lista de pistas. | Consulta juntos el ID, el nombre y los clips de la pista. |
| [OstfVendorDirectionOverview](#ostfvendordirectionoverview) | Entrega una indicación de ejecución personalizada a una extensión compatible. | Identifica la indicación mediante el espacio de nombres, nombre y versión opcional. |
| [OstfVisitOverview](#ostfvisitoverview) | Identifica la pasada actual cuando se toca dos veces el mismo compás. | Usa el ID de Visit para distinguir la aparición en el orden de ejecución. |
| [OstfVisitPartOverview](#ostfvisitpartoverview) | Examina una parte cuyas indicaciones cambian en la segunda pasada. | Consulta la pista, método de ejecución, función declarada e indicaciones sustituidas en esa Visit. |
| [OstfVisitSegmentOverview](#ostfvisitsegmentoverview) | Asocia el cursor de reproducción con la partitura antes y después de un salto. | Convierte las posiciones con el inicio en la partitura, el inicio en ejecución y la longitud del intervalo. |
| [OstfVocalFreedomOverview](#ostfvocalfreedomoverview) | Averigua qué voz permite variar la letra o la melodía. | Lee el ID de voz, las reglas de letra y melodía, los conjuntos de frases candidatas y las demás condiciones guardadas. |
| [preflightOstfpExternalAssets](#preflightostfpexternalassets) | Comprobar recursos externos antes de reproducir el proyecto | Coteja el ID, la longitud y el SHA-256 del recurso entregado por el host con el Manifest. |
| [prepareOstfpReadOnlyScore](#prepareostfpreadonlyscore) | Entrega la partitura interna a un visor de solo lectura. | Coteja el miembro y la cabecera de Score y obtén los bytes originales y su familia de versiones. |
| [readOstfpBoundResource](#readostfpboundresource) | Obtén los bytes de un recurso a partir de su ID local en un documento. | Sigue el vínculo por ruta del documento, tipo e ID. La variante Declared también comprueba la declaración en el documento de origen. |
| [readOstfpDeclaredResource](#readostfpdeclaredresource) | Obtén los bytes de un recurso a partir de su ID local en un documento. | Sigue el vínculo por ruta del documento, tipo e ID. La variante Declared también comprueba la declaración en el documento de origen. |
| [readOstfpEmbeddedAsset](#readostfpembeddedasset) | Extrae un recurso empaquetado mediante el ID del Manifest. | Comprueba la declaración del miembro local y recupera sus bytes. |
| [ReadOstfpRange](#readostfprange) | Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño. | Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos. |
| [readOstfpReadOnly](#readostfpreadonly) | Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño. | Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos. |
| [SuppliedCoreResource](#suppliedcoreresource) | Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core | Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico. |
| [verifyCandidateCompanionScorePins](#verifycandidatecompanionscorepins) | Comprueba si los documentos auxiliares siguen apuntando a una partitura anterior. | Verifica las referencias a la partitura en documentos compatibles de Production, Expression, DSP y Prepared Session. |
| [verifyOstfpManifestMembers](#verifyostfpmanifestmembers) | Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos. | Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente. |

## classifyOstfpVersions

[EN](../../../../en/sdk/reference/cpp/archive.md#classifyostfpversions) · [JA](../../../../ja/sdk/reference/cpp/archive.md#classifyostfpversions) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#classifyostfpversions)

**Cuándo usarla**　Elige un lector según las versiones declaradas de la partitura y el paquete.

**Qué se obtiene**　Distingue las combinaciones de versiones conocidas de las incompatibles.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Comparación de una pareja de versión exacta apoyada por el verificador de miembro SDK.

~~~cpp
OstfpVersionFamily classifyOstfpVersions(std::string_view packageVersion, std::string_view scoreVersion) noexcept
~~~

**Devuelve** `OstfpVersionFamily`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L14) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L299)

## DecodeOstfpManifest

[EN](../../../../en/sdk/reference/cpp/archive.md#decodeostfpmanifest) · [JA](../../../../ja/sdk/reference/cpp/archive.md#decodeostfpmanifest) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#decodeostfpmanifest)

**Cuándo usarla**　Localiza una partitura y sus recursos mediante el Manifest del ZIP.

**Qué se obtiene**　Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Decodificar la imagen de manifiesto suministrada utilizando el estricto parser JSON del anfitrión.

~~~cpp
using DecodeOstfpManifest = std::function<OstfpManifestProjection(const ByteSequence&)>
~~~

**Usado por** [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L48)

## decodeOstfpManifestJson

[EN](../../../../en/sdk/reference/cpp/archive.md#decodeostfpmanifestjson) · [JA](../../../../ja/sdk/reference/cpp/archive.md#decodeostfpmanifestjson) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#decodeostfpmanifestjson)

**Cuándo usarla**　Localiza una partitura y sus recursos mediante el Manifest del ZIP.

**Qué se obtiene**　Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Decodir las declaraciones locales Manifest utilizando el backend de los jsoncons opcionales.

~~~cpp
OstfpManifestProjection decodeOstfpManifestJson(const ByteSequence& manifest)
~~~

**Devuelve** `OstfpManifestProjection`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L286) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L86)

## identifyOstfpDeclaredVersions

[EN](../../../../en/sdk/reference/cpp/archive.md#identifyostfpdeclaredversions) · [JA](../../../../ja/sdk/reference/cpp/archive.md#identifyostfpdeclaredversions) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#identifyostfpdeclaredversions)

**Cuándo usarla**　Elige el lector tras consultar la versión declarada.

**Qué se obtiene**　Lee la versión de la partitura y, en paquetes, la del Manifest. El contenido se comprueba aparte.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Inspecciona las versiones declaradas para la rotación de host. El documento y la validación del miembro es un paso separado.

~~~cpp
OstfpDeclaredVersions identifyOstfpDeclaredVersions(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes)
~~~

**Devuelve** `OstfpDeclaredVersions`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L14) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L242)

## identifyOstfScoreVersion

[EN](../../../../en/sdk/reference/cpp/archive.md#identifyostfscoreversion) · [JA](../../../../ja/sdk/reference/cpp/archive.md#identifyostfscoreversion) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#identifyostfscoreversion)

**Cuándo usarla**　Elige el lector tras consultar la versión declarada.

**Qué se obtiene**　Lee la versión de la partitura y, en paquetes, la del Manifest. El contenido se comprueba aparte.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Lea la versión declarada de los bajos de puntuación independientes o integrados.

~~~cpp
std::string identifyOstfScoreVersion(const ByteSequence& score)
~~~

**Devuelve** `std::string`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L23) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L241)

## InflateOstfpMember

[EN](../../../../en/sdk/reference/cpp/archive.md#inflateostfpmember) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inflateostfpmember) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inflateostfpmember)

**Cuándo usarla**　Proporciona un descompresor de recursos o documentos ZIP comprimidos con Deflate.

**Qué se obtiene**　Pasa al lector una función que descomprima un miembro en un búfer del tamaño requerido.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Inflación de una corriente cruda. Devolver verdad sólo después de consumir todas las entradas y rellenar exactamente los bajos de salida.

~~~cpp
using InflateOstfpMember = std::function<bool(const std::uint8_t* input, std::size_t inputSize, std::uint8_t* output, std::size_t outputSize)>
~~~

**Usado por** [inspectOstfpZip](archive.md#inspectostfpzip) · [inspectOstfpZip](archive.md#inspectostfpzip-1) · [inspectOstfpZip32](archive.md#inspectostfpzip32)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L33)

## inflateOstfpWithZlib

[EN](../../../../en/sdk/reference/cpp/archive.md#inflateostfpwithzlib) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inflateostfpwithzlib) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inflateostfpwithzlib)

**Cuándo usarla**　Proporciona un descompresor de recursos o documentos ZIP comprimidos con Deflate.

**Qué se obtiene**　Pasa al lector una función que descomprima un miembro en un búfer del tamaño requerido.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Opcional Zlib backend para inspectOstfpZip32.

~~~cpp
bool inflateOstfpWithZlib(const std::uint8_t* input, std::size_t inputSize, std::uint8_t* output, std::size_t outputSize)
~~~

**Devuelve** `bool`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_deflate_zlib.hpp#L10) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L234)

## inspectCandidatePreparedSessionRoute

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectcandidatepreparedsessionroute) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectcandidatepreparedsessionroute) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectcandidatepreparedsessionroute)

**Cuándo usarla**　Elige una ruta de ejecución al preparar una sesión.

**Qué se obtiene**　Consulta las rutas declaradas para decidir la posición inicial y el recorrido.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

Verifique las pintas de compañero del candidato y devolva la ruta de sesión seleccionada, si está presente.

~~~cpp
std::optional<OstfpPreparedSessionRoute> inspectCandidatePreparedSessionRoute( const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**Devuelve** `std::optional<OstfpPreparedSessionRoute>`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L274) · [Ejemplo de uso](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L359)

## inspectOstfpPrefix

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpprefix) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpprefix) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpprefix)

**Cuándo usarla**　Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.

**Qué se obtiene**　Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Reconocer los dos principales registros locales sin extraer a ningún miembro.

~~~cpp
inline OstfpPrefixInspection inspectOstfpPrefix(const ByteSequence::Bytes& source, std::uint64_t maxByteLength)
~~~

**Devuelve** `OstfpPrefixInspection`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_prefix.hpp#L17) · [Contrato de la operación](../../API_REFERENCE.md#core-and-ostfp-inspection) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_prefix.cpp#L10)

## inspectOstfpReadOnly

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpreadonly) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpreadonly) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpreadonly)

**Cuándo usarla**　Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño.

**Qué se obtiene**　Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Inspecciona un OSTFP limitado con los adaptadores ZIP, Unicode y JSON integrados. Una revisión vacía delega la pareja de versiones declarada al lector del host.

~~~cpp
OstfpReadOnlyInspection inspectOstfpReadOnly(const ByteSequence::Bytes& bytes, const OstfpReadOnlyLimits& limits)
~~~

**Devuelve** `OstfpReadOnlyInspection`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L23) · [Ejemplo de uso](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L98)

## inspectOstfpStoredZip

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpstoredzip) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpstoredzip) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpstoredzip)

**Cuándo usarla**　Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.

**Qué se obtiene**　Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Validar un archivo ZIP32 almacenado con los caminos de miembro ASCII ordinarios.

~~~cpp
OstfpStoredZipInspection inspectOstfpStoredZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes)
~~~

**Devuelve** `OstfpStoredZipInspection`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L29) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_members_win.cpp#L26)

## inspectOstfpZip

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpzip) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpzip) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpzip)

**Cuándo usarla**　Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.

**Qué se obtiene**　Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Validar el disco único ZIP32 o ZIP64 dentro de los límites de memoria proporcionados.

~~~cpp
OstfpStoredZipInspection inspectOstfpZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate = {})
~~~

**Devuelve** `OstfpStoredZipInspection`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L46) · [Ejemplo de uso](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L30)

## inspectOstfpZip

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpzip-1) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpzip-1) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpzip-1)

**Cuándo usarla**　Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.

**Qué se obtiene**　Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Lea con las claves de validación y colisión de Unicode 15 proveidas por el alojamiento.

~~~cpp
OstfpStoredZipInspection inspectOstfpZip(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate, const OstfpUnicodePathKey& unicodePathKey)
~~~

**Devuelve** `OstfpStoredZipInspection`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L51) · [Ejemplo de uso](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L30)

## inspectOstfpZip32

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfpzip32) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfpzip32) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfpzip32)

**Cuándo usarla**　Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.

**Qué se obtiene**　Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Validar los miembros almacenados o deflatar ZIP32 mientras se mantiene el archivo original exacto.

~~~cpp
OstfpStoredZipInspection inspectOstfpZip32(const ByteSequence::Bytes& source, std::uint64_t maxArchiveBytes, std::uint64_t maxMembers, std::uint64_t maxExpandedBytes, const InflateOstfpMember& inflate)
~~~

**Devuelve** `OstfpStoredZipInspection`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L41) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L84)

## inspectOstfScoreOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectostfscoreoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectostfscoreoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectostfscoreoverview)

**Cuándo usarla**　Crea una primera vista de línea temporal o de acordes en un anfitrión C++.

**Qué se obtiene**　Consulta el título, PPQ, pistas, notas, tempos, acordes, escalas y plan de ejecución guardados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Validar los campos necesarios para una revisión de puntuación sólo leído.

~~~cpp
OstfScoreOverview inspectOstfScoreOverview(const ByteSequence& score)
~~~

**Devuelve** `OstfScoreOverview`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L241) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L90)

## inspectSuppliedCoreResource

[EN](../../../../en/sdk/reference/cpp/archive.md#inspectsuppliedcoreresource) · [JA](../../../../ja/sdk/reference/cpp/archive.md#inspectsuppliedcoreresource) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#inspectsuppliedcoreresource)

**Cuándo usarla**　Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core.

**Qué se obtiene**　Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Comprobar dos WAV de la misma duración](../../../../../images/workshop/es/recording-identity.svg)

Las dos tomas de Daybreak duran 15 segundos. Difieren en el cuarto compás y solo la original coincide con el hash guardado.

Coteja los bytes aportados por el anfitrión con un recurso de Core sin abrir su URI.

~~~cpp
SuppliedCoreResource inspectSuppliedCoreResource(const ByteSequence& score, std::string_view resourceId, const ByteSequence& supplied)
~~~

**Devuelve** `SuppliedCoreResource`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L338) · [Contrato de la operación](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [Ejemplo de uso](../../../../../../examples/sdk/check_recording.cpp#L14)

## OstfChordVoicing

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfchordvoicing) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfchordvoicing) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfchordvoicing)

**Cuándo usarla**　Muestra en el teclado la disposición de voces escrita para un acorde.

**Qué se obtiene**　Lee las alturas MIDI y las velocidades por nota cuando se hayan indicado.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfChordVoicing final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::vector<std::uint8_t> pitches` | — |
| `std::optional<std::vector<std::optional<std::uint8_t>>> velocities` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L175)

## OstfClipOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfclipoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfclipoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfclipoverview)

**Cuándo usarla**　Coloca un clip en la vista de arreglo y muestra sus notas.

**Qué se obtiene**　Lee el ID del clip, su inicio, duración y notas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfClipOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string id` | — |
| `std::optional<std::string> name` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `bool enabled` | — |
| `std::size_t noteCount` | — |
| `std::vector<OstfNoteOverview> notes` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L36)

## OstfDirectionOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfdirectionoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfdirectionoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfdirectionoverview)

**Cuándo usarla**　Muestra las indicaciones de ejecución de una pista a lo largo del tiempo.

**Qué se obtiene**　Lee la posición, el tipo y los detalles aplicables de cada indicación, como tesitura, fraseo o improvisación.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfDirectionOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string id` | — |
| `std::string type` | — |
| `std::uint64_t startTick` | — |
| `std::optional<std::uint64_t> durationTicks` | — |
| `std::optional<std::string> label` | — |
| `std::optional<std::string> playingRole` | — |
| `std::optional<OstfPitchRangeDirectionOverview> pitchRange` | — |
| `std::optional<OstfImprovisationOverview> improvisation` | — |
| `std::optional<OstfPhrasingOverview> phrasing` | — |
| `std::optional<OstfVocalFreedomOverview> vocalFreedom` | — |
| `std::optional<OstfVendorDirectionOverview> vendor` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L91)

## OstfEffectiveKeyScale

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfeffectivekeyscale) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfeffectivekeyscale) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfeffectivekeyscale)

**Cuándo usarla**　Muestra en el teclado notas guía según la tonalidad vigente en el cursor.

**Qué se obtiene**　Usa la tónica y los intervalos resueltos. Una tonalidad desconocida o no compatible no devuelve valor.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfEffectiveKeyScale final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `OstfSpelledPitchClass tonic` | — |
| `std::vector<std::uint8_t> intervals` | — |

**Usado por** [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L243)

## ostfEffectiveKeyScale

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfeffectivekeyscale-1) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfeffectivekeyscale-1) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfeffectivekeyscale-1)

**Cuándo usarla**　Muestra en el teclado notas guía según la tonalidad vigente en el cursor.

**Qué se obtiene**　Usa la tónica y los intervalos resueltos. Una tonalidad desconocida o no compatible no devuelve valor.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Resolve una escala clave eficaz canónica en un puntejo de puntuación. Una clave ambigua, ausente o no soportada regresa nullopt.

~~~cpp
std::optional<OstfEffectiveKeyScale> ostfEffectiveKeyScale(const OstfScoreOverview& score, std::uint64_t tick)
~~~

**Devuelve** `std::optional<OstfEffectiveKeyScale>`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L249) · [Ejemplo de uso](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L112)

## ostfElapsedSampleFrames

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfelapsedsampleframes) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfelapsedsampleframes) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfelapsedsampleframes)

**Cuándo usarla**　Convierte un intervalo de la partitura en duración de búfer de audio.

**Qué se obtiene**　Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Devuelve la fracción exacta de fotogramas para los valores de BPM que el resumen guarda con doble precisión.

~~~cpp
OstfSampleFrameFraction ostfElapsedSampleFrames(const OstfScoreOverview& score, std::uint64_t startTick, std::uint64_t endTick, std::uint32_t sampleRateHz)
~~~

**Devuelve** `OstfSampleFrameFraction`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L261) · [Contrato de la operación](../../API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L22)

## ostfElapsedScoreSeconds

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds)

**Cuándo usarla**　Mostrar la duración de un pasaje seleccionado.

**Qué se obtiene**　Devuelve los segundos transcurridos entre dos ticks de la partitura, teniendo en cuenta los cambios de tempo. A 480 PPQ, un pulso a 120 BPM y otro a 60 BPM duran 1,5 segundos.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Cambiar el tiempo de dos ramas del mismo 480 tick con el número de segundos antes de cambiar.](../../../../../images/api/es/tempo.svg)

Un pulso dura 0,5 segundos a 120 BPM y 1 segundo a 60 BPM. Los dos pulsos de la selección duran 1,5 segundos en total.

Integra los ritmos autorizados a través de un rango de puntuación medio abierto para la pantalla del anfitrión, en segundos. Si no hay ritmo efectivo al inicio o el mapa no puede describir el intervalo.

~~~cpp
double ostfElapsedScoreSeconds(const OstfScoreOverview& score, std::uint64_t startTick, std::uint64_t endTick)
~~~

**Devuelve** `double`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L253) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L154)

## ostfElapsedSourceSampleFrames

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfelapsedsourcesampleframes) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfelapsedsourcesampleframes) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfelapsedsourcesampleframes)

**Cuándo usarla**　Convierte un intervalo de la partitura en duración de búfer de audio.

**Qué se obtiene**　Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![Dos pulsos en tramas a 44,1 kHz](../../../../../images/workflows/es/selection-time.svg)

A 44.100 Hz el primer pulso de este archivo dura 42.336 tramas y el segundo 21.168. Juntos ocupan 63.504 tramas. El primer tick abarca 441/10 tramas (44,1). El anfitrión puede conservar la fracción hasta que necesite un límite entero para la forma de onda o el búfer.

Mide el intervalo de ticks desde el inicio incluido hasta el final excluido usando los tempos decimales originales de Core y la frecuencia de muestreo indicada.

~~~cpp
OstfSampleFrameFraction ostfElapsedSourceSampleFrames(const ByteSequence& score, std::uint64_t startTick, std::uint64_t endTick, std::uint32_t sampleRateHz)
~~~

**Devuelve** `OstfSampleFrameFraction`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L265) · [Contrato de la operación](../../API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [Ejemplo de uso](../../../../../../examples/sdk/selection_frames.cpp#L15)

## OstfHarmonySpan

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfharmonyspan) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfharmonyspan) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfharmonyspan)

**Cuándo usarla**　Dibujar un acorde o escala durante su intervalo escrito.

**Qué se obtiene**　Lee una entrada de `chords` o `scales`. Usa el tick inicial y la duración para situarla y muestra el nombre, los intervalos y los destinos guardados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

![4 bar de progresión de chord en el marcador de la puntuación](../../../../../images/api/es/chord-chart.svg)

Al expandir cuatro compases Lite a Core, Am, F, C y G ocupan un compás de 3840 ticks cada uno. Usa el inicio y la duración para colocar cada nombre sobre la partitura.

~~~cpp
struct OstfHarmonySpan final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string id` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `std::optional<std::string> label` | — |
| `std::vector<OstfHarmonyTarget> targets` | — |
| `std::optional<OstfSpelledPitchClass> tonic` | — |
| `std::optional<OstfSpelledPitchClass> root` | — |
| `std::optional<OstfSpelledPitchClass> bass` | — |
| `std::vector<std::uint8_t> intervals` | — |
| `std::optional<OstfChordVoicing> voicing` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L180)

## OstfHarmonyTarget

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfharmonytarget) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfharmonytarget) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfharmonytarget)

**Cuándo usarla**　Averiguar a qué acorde o pista se aplica una escala.

**Qué se obtiene**　Cada entrada de `targets` da el tipo y el ID del destino. Un destino de tipo acorde se asocia al intervalo de acorde con ese ID.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfHarmonyTarget final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string type` | — |
| `std::string id` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L170)

## OstfImprovisationOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfimprovisationoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfimprovisationoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfimprovisationoverview)

**Cuándo usarla**　Elegir las alturas que puede usar una frase improvisada.

**Qué se obtiene**　Consulta si la indicación es obligatoria u orientativa y de dónde procede. Los ID de escala o la tónica y los intervalos explícitos guían al generador del anfitrión.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfImprovisationOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string adherence` | — |
| `std::string sourceType` | — |
| `std::vector<std::string> scaleIds` | — |
| `std::optional<OstfSpelledPitchClass> explicitTonic` | — |
| `std::vector<std::uint8_t> explicitIntervals` | — |
| `std::optional<std::string> explicitLabel` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L57)

## OstfKeyChangeOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfkeychangeoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfkeychangeoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfkeychangeoverview)

**Cuándo usarla**　Muestra modulaciones de la canción en la línea temporal.

**Qué se obtiene**　Consulta la posición de cada cambio y la tonalidad que entra en vigor.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfKeyChangeOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string id` | — |
| `std::uint64_t atTick` | — |
| `OstfKeyOverview key` | — |
| `std::optional<std::string> label` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L142)

## OstfKeyOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfkeyoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfkeyoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfkeyoverview)

**Cuándo usarla**　Averigua cómo está definida la tonalidad de una canción.

**Qué se obtiene**　Distingue los estados declarados y usa la tónica y el modo cuando estén indicados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfKeyOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string state` | — |
| `std::optional<OstfSpelledPitchClass> tonic` | — |
| `std::optional<std::string> mode` | — |
| `std::optional<std::string> label` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L135)

## OstfMeterOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfmeteroverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfmeteroverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfmeteroverview)

**Cuándo usarla**　Dibuja guías de pulsos y compases donde cambia el compás.

**Qué se obtiene**　Lee la posición de aplicación y el numerador y denominador del compás.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfMeterOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::uint64_t atTick` | — |
| `std::uint8_t numerator` | — |
| `std::uint8_t denominator` | — |
| `std::vector<std::uint8_t> beatGroups` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L118)

## OstfNoteOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfnoteoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfnoteoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfnoteoverview)

**Cuándo usarla**　Dibuja notas con altura y golpes de percusión en carriles distintos.

**Qué se obtiene**　Lee la posición, la duración y el destino de cada nota como altura o ranura de sonido.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfNoteOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string id` | — |
| `std::int64_t relativeStartTick` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `std::optional<std::uint8_t> pitch` | — |
| `std::optional<std::string> soundSlotId` | — |
| `std::optional<std::uint8_t> velocity` | — |
| `bool enabled` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L25)

## OstfpDeclaredVersions

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpdeclaredversions) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpdeclaredversions) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpdeclaredversions)

**Cuándo usarla**　Elige el lector tras consultar la versión declarada.

**Qué se obtiene**　Lee la versión de la partitura y, en paquetes, la del Manifest. El contenido se comprueba aparte.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~cpp
struct OstfpDeclaredVersions final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string packageVersion` | — |
| `std::string scoreVersion` | — |

**Usado por** [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L8)

## OstfPerformancePlanOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfperformanceplanoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfperformanceplanoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfperformanceplanoverview)

**Cuándo usarla**　Consulta el orden de los compases en una canción con repeticiones o saltos.

**Qué se obtiene**　Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfPerformancePlanOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string id` | — |
| `std::string defaultRealization` | — |
| `std::vector<OstfVisitOverview> visits` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L219)

## OstfpExternalAssetAssessment

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpexternalassetassessment) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpexternalassetassessment) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpexternalassetassessment)

**Cuándo usarla**　Distingue fallos de recursos obligatorios y ausencias de recursos opcionales.

**Qué se obtiene**　Obtén la identidad del archivo original, los diagnósticos y los ID de recursos opcionales pendientes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~cpp
struct OstfpExternalAssetAssessment final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `ArtifactIdentity originalIdentity` | — |
| `std::vector<OstfpExternalAssetFinding> findings` | — |
| `std::vector<std::string> unresolvedOptionalAssetIds` | — |

**Usado por** [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L300) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory)

## OstfpExternalAssetFinding

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpexternalassetfinding) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpexternalassetfinding) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpexternalassetfinding)

**Cuándo usarla**　Localiza un fallo de verificación de recursos externos.

**Qué se obtiene**　Obtén el código de diagnóstico, el ID de destino, el JSON Pointer y la causa.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~cpp
struct OstfpExternalAssetFinding final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string code` | — |
| `std::string targetId` | — |
| `std::string pointer` | — |
| `std::string cause` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L293)

## OstfPhrasingOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfphrasingoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfphrasingoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfphrasingoverview)

**Cuándo usarla**　Lee las condiciones de fraseo antes de generar una melodía.

**Qué se obtiene**　Consulta la longitud, densidad de ataques, contorno y motivos indicados por el autor.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfPhrasingOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string adherence` | — |
| `std::optional<std::pair<std::uint64_t, std::uint64_t>> phraseLengthTicks` | — |
| `std::optional<std::pair<double, double>> onsetGroupsPerQuarter` | — |
| `std::optional<std::string> development` | — |
| `std::optional<std::string> contour` | — |
| `std::optional<std::string> energyShape` | — |
| `std::optional<std::string> motifRef` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L66)

## OstfPitchRangeDirectionOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpitchrangedirectionoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpitchrangedirectionoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpitchrangedirectionoverview)

**Cuándo usarla**　Mantén la frase generada dentro de la tesitura indicada para esa parte.

**Qué se obtiene**　Lee las alturas mínima y máxima declaradas y el tipo de restricción.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfPitchRangeDirectionOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::uint8_t lowPitch` | — |
| `std::uint8_t highPitch` | — |
| `std::string constraint` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L46)

## OstfpManifestProjection

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpmanifestprojection) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpmanifestprojection) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpmanifestprojection)

**Cuándo usarla**　Localiza una partitura y sus recursos mediante el Manifest del ZIP.

**Qué se obtiene**　Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~cpp
struct OstfpManifestProjection final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string packageFormat` | — |
| `std::string packageVersion` | — |
| `std::string scoreFormat` | — |
| `std::string scoreVersion` | — |
| `OstfpMemberDeclaration score` | — |
| `std::vector<OstfpMemberDeclaration> documents` | — |
| `std::vector<OstfpMemberDeclaration> assets` | — |
| `std::vector<OstfpMemberDeclaration> history` | — |
| `std::vector<OstfpResourceBinding> bindings` | — |

**Usado por** [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L35)

## OstfpMemberDeclaration

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpmemberdeclaration) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpmemberdeclaration) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpmemberdeclaration)

**Cuándo usarla**　Localiza un miembro de un ZIP y consulta su tamaño.

**Qué se obtiene**　Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~cpp
struct OstfpMemberDeclaration final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string path` | — |
| `std::string sha256` | — |
| `std::optional<std::uint64_t> byteLength` | — |
| `std::string assetId` | — |
| `std::string purpose` | — |
| `std::string mediaType` | — |
| `std::string role` | — |
| `std::string family` | — |
| `std::string version` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L16)

## OstfpPrefixInspection

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpprefixinspection) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpprefixinspection) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpprefixinspection)

**Cuándo usarla**　Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.

**Qué se obtiene**　Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~cpp
struct OstfpPrefixInspection final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `ByteSequence original` | — |
| `static constexpr std::string_view scope = "local-header-prefix"` | — |

**Usado por** [inspectOstfpPrefix](archive.md#inspectostfpprefix)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_prefix.hpp#L11)

## OstfpPreparedSessionRoute

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfppreparedsessionroute) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfppreparedsessionroute) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfppreparedsessionroute)

**Cuándo usarla**　Elige una ruta de ejecución al preparar una sesión.

**Qué se obtiene**　Consulta las rutas declaradas para decidir la posición inicial y el recorrido.

**Área de OSTF**　[Sesión distribuida](../../../../../OVERVIEW.es.md#session)

~~~cpp
struct OstfpPreparedSessionRoute final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `OstfPerformancePlanOverview plan` | — |
| `std::size_t anchorIndex` | — |

**Usado por** [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L268)

## OstfpReadOnlyInspection

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpreadonlyinspection) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpreadonlyinspection) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpreadonlyinspection)

**Cuándo usarla**　Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño.

**Qué se obtiene**　Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~cpp
struct OstfpReadOnlyInspection final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `OstfpDeclaredVersions versions` | — |
| `std::optional<OstfScoreOverview> overview` | — |

**Usado por** [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [readOstfpReadOnly](archive.md#readostfpreadonly)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L16)

## OstfpReadOnlyLimits

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpreadonlylimits) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpreadonlylimits) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpreadonlylimits)

**Cuándo usarla**　Limita el consumo de memoria al abrir un proyecto grande.

**Qué se obtiene**　Fija límites adecuados para el tamaño del archivo, número de miembros y volumen descomprimido.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~cpp
struct OstfpReadOnlyLimits final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::uint64_t archiveBytes` | — |
| `std::uint64_t members` | — |
| `std::uint64_t expandedBytes` | — |
| `std::uint64_t manifestBytes` | — |
| `std::uint64_t memberBytes` | — |

**Usado por** [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) · [readOstfpReadOnly](archive.md#readostfpreadonly)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L8)

## OstfpReadOnlyScore

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpreadonlyscore) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpreadonlyscore) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpreadonlyscore)

**Cuándo usarla**　Entrega la partitura interna a un visor de solo lectura.

**Qué se obtiene**　Coteja el miembro y la cabecera de Score y obtén los bytes originales y su familia de versiones.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

~~~cpp
struct OstfpReadOnlyScore final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `OstfpVersionFamily family` | — |
| `ByteSequence score` | — |

**Usado por** [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L17)

## OstfpResourceBinding

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpresourcebinding) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpresourcebinding) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpresourcebinding)

**Cuándo usarla**　Localiza el recurso del paquete al que apunta un ID en un documento.

**Qué se obtiene**　Sigue los vínculos por documento, tipo e ID para detectar recursos sin resolver.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~cpp
struct OstfpResourceBinding final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string documentPath` | — |
| `std::string resourceKind` | — |
| `std::string resourceId` | — |
| `std::string assetId` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L28)

## OstfpStoredMember

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpstoredmember) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpstoredmember) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpstoredmember)

**Cuándo usarla**　Localiza un miembro de un ZIP y consulta su tamaño.

**Qué se obtiene**　Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~cpp
struct OstfpStoredMember final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string path` | — |
| `std::uint64_t dataOffset` | — |
| `std::uint64_t byteLength` | — |
| `std::optional<ByteSequence> inflated` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L12)

## OstfpStoredZipInspection

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpstoredzipinspection) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpstoredzipinspection) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpstoredzipinspection)

**Cuándo usarla**　Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.

**Qué se obtiene**　Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~cpp
struct OstfpStoredZipInspection final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `const ByteSequence original` | — |
| `const std::vector<OstfpStoredMember> members` | — |
| `static constexpr std::string_view scope = "stored-zip32"` | — |
| `ByteSequence readMember(std::string_view path, std::uint64_t maxByteLength) const` | Lea los archivos dentro del paquete en el paso especificado. |
| `ByteSequence readVerifiedMember(std::string_view path, const ArtifactIdentity& expected, std::uint64_t maxByteLength) const` | De acuerdo con las condiciones de prueba, se recogen los datos de los miembros ZIP sujetos. |

**Usado por** [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) · [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) · [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) · [inspectOstfpZip](archive.md#inspectostfpzip) · [inspectOstfpZip](archive.md#inspectostfpzip-1)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L19)

## OstfpSuppliedExternalAsset

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpsuppliedexternalasset) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpsuppliedexternalasset) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpsuppliedexternalasset)

**Cuándo usarla**　Entrega recursos externos seleccionados por el host.

**Qué se obtiene**　Vincula un ID de recurso del Manifest con bytes inmutables ya obtenidos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~cpp
struct OstfpSuppliedExternalAsset final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string id` | — |
| `ByteSequence bytes` | — |

**Usado por** [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L288)

## ostfpUnicode15PathKey

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpunicode15pathkey) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpunicode15pathkey) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpunicode15pathkey)

**Cuándo usarla**　Detecta colisiones entre rutas con grafías Unicode equivalentes.

**Qué se obtiene**　Comprueba las formas de ruta admitidas y crea una clave de comparación. Usa la ruta original para leer el miembro.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Unicode 15 NFC validador y clave de colisión para el lector OSTFP.

~~~cpp
std::string ostfpUnicode15PathKey(std::string_view path)
~~~

**Devuelve** `std::string`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_unicode15.hpp#L10) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L222)

## OstfpUnicodePathKey

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpunicodepathkey) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpunicodepathkey) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpunicodepathkey)

**Cuándo usarla**　Detecta colisiones entre rutas con grafías Unicode equivalentes.

**Qué se obtiene**　Comprueba las formas de ruta admitidas y crea una clave de comparación. Usa la ruta original para leer el miembro.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Validar el repertorio de Unicode 15 y NFC, luego devolver la clave de colisión de Unicode 15. Rejee nombres inactivos con ByteError. Los bajetas UTF-8 originales permanecen el nombre de la búsqueda del miembro.

~~~cpp
using OstfpUnicodePathKey = std::function<std::string(std::string_view)>
~~~

**Usado por** [inspectOstfpZip](archive.md#inspectostfpzip-1)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_stored_zip.hpp#L38)

## OstfpVersionFamily

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfpversionfamily) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfpversionfamily) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfpversionfamily)

**Cuándo usarla**　Elige un lector según las versiones declaradas de la partitura y el paquete.

**Qué se obtiene**　Distingue las combinaciones de versiones conocidas de las incompatibles.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

~~~cpp
enum class OstfpVersionFamily
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `baseline54` | — |
| `candidate60` | — |
| `unsupported` | — |

**Usado por** [classifyOstfpVersions](archive.md#classifyostfpversions)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L11)

## OstfSampleFrameFraction

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfsampleframefraction) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfsampleframefraction) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfsampleframefraction)

**Cuándo usarla**　Convierte un intervalo de la partitura en duración de búfer de audio.

**Qué se obtiene**　Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfSampleFrameFraction final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::uint64_t numerator` | — |
| `std::uint64_t denominator` | — |

**Usado por** [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) · [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L255)

## OstfScoreOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfscoreoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfscoreoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfscoreoverview)

**Cuándo usarla**　Crea una primera vista de línea temporal o de acordes en un anfitrión C++.

**Qué se obtiene**　Consulta el título, PPQ, pistas, notas, tempos, acordes, escalas y plan de ejecución guardados.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfScoreOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string version` | — |
| `std::string title` | — |
| `std::uint32_t ppq` | — |
| `std::vector<OstfTrackOverview> tracks` | — |
| `OstfTimelineOverview timeline` | — |
| `std::optional<std::string> primaryMelodyTrackId` | — |
| `std::optional<std::string> primaryLyricDocumentId` | — |
| `std::vector<OstfSpecialTrackOverview> specialTracks` | — |
| `std::vector<OstfHarmonySpan> chords` | — |
| `std::vector<OstfHarmonySpan> scales` | — |
| `std::optional<OstfSongScaleOverview> songScale` | — |
| `std::vector<OstfPerformancePlanOverview> performancePlans` | — |

**Usado por** [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) · [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) · [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) · [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L225)

## OstfSectionOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfsectionoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfsectionoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfsectionoverview)

**Cuándo usarla**　Muestra secciones como la introducción o el estribillo en la línea temporal.

**Qué se obtiene**　Usa el ID, el nombre, el inicio y la duración para situar la etiqueta y el intervalo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfSectionOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::uint64_t startTick` | — |
| `std::uint64_t durationTicks` | — |
| `std::optional<std::string> role` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L125)

## OstfSongScaleOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfsongscaleoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfsongscaleoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfsongscaleoverview)

**Cuándo usarla**　Consulta la escala indicada para toda la canción.

**Qué se obtiene**　Lee su ID, tónica, intervalos y nombre visible si está presente.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfSongScaleOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string id` | — |
| `OstfSpelledPitchClass tonic` | — |
| `std::vector<std::uint8_t> intervals` | — |
| `std::optional<std::string> label` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L193)

## OstfSpecialTrackOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfspecialtrackoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfspecialtrackoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfspecialtrackoverview)

**Cuándo usarla**　Distingue las pistas de letra o voz de las pistas de notas ordinarias.

**Qué se obtiene**　Identifica el tipo de pista especializada y el documento, voz o pista a los que apunta.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfSpecialTrackOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::string kind` | — |
| `std::optional<std::string> documentId` | — |
| `std::optional<std::string> voiceId` | — |
| `std::optional<std::string> trackId` | — |
| `std::vector<std::string> voiceIds` | — |
| `std::vector<std::string> memberTrackIds` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L159)

## OstfSpelledPitchClass

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfspelledpitchclass) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfspelledpitchclass) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfspelledpitchclass)

**Cuándo usarla**　Distingue grafías enarmónicas en el cifrado de acordes.

**Qué se obtiene**　Conserva el nombre y la alteración para mostrar C♯ y D♭ con su grafía original.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfSpelledPitchClass final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `char step` | — |
| `std::int8_t alter` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L52)

## OstfTempoOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostftempooverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostftempooverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostftempooverview)

**Cuándo usarla**　Sitúa los cambios de tempo en la pista de tempo.

**Qué se obtiene**　Lee el tick de inicio y los BPM vigentes desde ese punto.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfTempoOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::uint64_t atTick` | — |
| `double bpm` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L113)

## OstfTimelineOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostftimelineoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostftimelineoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostftimelineoverview)

**Cuándo usarla**　Construye la línea temporal de la canción para mostrarla.

**Qué se obtiene**　Sitúa cambios de tempo, compás y tonalidad y las secciones sobre el mismo eje de ticks de Score.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfTimelineOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::vector<OstfTempoOverview> tempos` | — |
| `std::vector<OstfMeterOverview> meters` | — |
| `std::optional<std::uint64_t> durationTicks` | — |
| `std::optional<std::uint64_t> barOriginTick` | — |
| `std::vector<OstfSectionOverview> sections` | — |
| `std::optional<OstfKeyOverview> initialKey` | — |
| `std::vector<OstfKeyChangeOverview> keyChanges` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L149)

## OstfTrackOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostftrackoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostftrackoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostftrackoverview)

**Cuándo usarla**　Localiza los clips de una parte desde la lista de pistas.

**Qué se obtiene**　Consulta juntos el ID, el nombre y los clips de la pista.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfTrackOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string id` | — |
| `std::string name` | — |
| `std::size_t clipCount` | — |
| `std::vector<OstfClipOverview> clips` | — |
| `std::vector<OstfDirectionOverview> directions` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L105)

## OstfVendorDirectionOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvendordirectionoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvendordirectionoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvendordirectionoverview)

**Cuándo usarla**　Entrega una indicación de ejecución personalizada a una extensión compatible.

**Qué se obtiene**　Identifica la indicación mediante el espacio de nombres, nombre y versión opcional.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfVendorDirectionOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string namespaceId` | — |
| `std::string name` | — |
| `std::optional<std::string> version` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L85)

## OstfVisitOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvisitoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvisitoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvisitoverview)

**Cuándo usarla**　Identifica la pasada actual cuando se toca dos veces el mismo compás.

**Qué se obtiene**　Usa el ID de Visit para distinguir la aparición en el orden de ejecución.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfVisitOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string id` | — |
| `std::vector<OstfVisitSegmentOverview> segments` | — |
| `std::vector<OstfVisitPartOverview> parts` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L213)

## OstfVisitPartOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvisitpartoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvisitpartoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvisitpartoverview)

**Cuándo usarla**　Examina una parte cuyas indicaciones cambian en la segunda pasada.

**Qué se obtiene**　Consulta la pista, método de ejecución, función declarada e indicaciones sustituidas en esa Visit.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfVisitPartOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string trackId` | — |
| `std::string realization` | — |
| `std::optional<std::string> role` | — |
| `std::optional<std::vector<std::string>> replacesDirectionIds` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L206)

## OstfVisitSegmentOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvisitsegmentoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvisitsegmentoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvisitsegmentoverview)

**Cuándo usarla**　Asocia el cursor de reproducción con la partitura antes y después de un salto.

**Qué se obtiene**　Convierte las posiciones con el inicio en la partitura, el inicio en ejecución y la longitud del intervalo.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfVisitSegmentOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::uint64_t sourceStartTick` | — |
| `std::uint64_t performanceStartTick` | — |
| `std::uint64_t durationTicks` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L200)

## OstfVocalFreedomOverview

[EN](../../../../en/sdk/reference/cpp/archive.md#ostfvocalfreedomoverview) · [JA](../../../../ja/sdk/reference/cpp/archive.md#ostfvocalfreedomoverview) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#ostfvocalfreedomoverview)

**Cuándo usarla**　Averigua qué voz permite variar la letra o la melodía.

**Qué se obtiene**　Lee el ID de voz, las reglas de letra y melodía, los conjuntos de frases candidatas y las demás condiciones guardadas.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

~~~cpp
struct OstfVocalFreedomOverview final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string voiceId` | — |
| `std::string textPolicy` | — |
| `std::string melodyPolicy` | — |
| `std::string adherence` | — |
| `std::optional<std::string> vocalizationKind` | — |
| `std::vector<std::vector<std::string>> candidatePhraseSets` | — |

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L76)

## preflightOstfpExternalAssets

[EN](../../../../en/sdk/reference/cpp/archive.md#preflightostfpexternalassets) · [JA](../../../../ja/sdk/reference/cpp/archive.md#preflightostfpexternalassets) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#preflightostfpexternalassets)

**Cuándo usarla**　Comprueba recursos externos antes de reproducir el proyecto.

**Qué se obtiene**　Coteja el ID, la longitud y el SHA-256 del recurso entregado por el host con el Manifest.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Comprueba los recursos externos contra un Manifest local verificado sin abrir sus URI. El llamador autoriza y entrega bytes inmutables. Los hallazgos bloquean el uso de recursos externos. ByteError informa de fallos de archivo, Manifest o argumentos. Los vínculos de documentos se comprueban por separado.

~~~cpp
OstfpExternalAssetAssessment preflightOstfpExternalAssets(const OstfpStoredZipInspection& archive, const std::vector<OstfpSuppliedExternalAsset>& supplied, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes, std::uint64_t maxSuppliedBytes)
~~~

**Devuelve** `OstfpExternalAssetAssessment`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L309) · [Contrato de la operación](../../API_REFERENCE.md#ostfp-host-inventory) · [Ejemplo de uso](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L39)

## prepareOstfpReadOnlyScore

[EN](../../../../en/sdk/reference/cpp/archive.md#prepareostfpreadonlyscore) · [JA](../../../../ja/sdk/reference/cpp/archive.md#prepareostfpreadonlyscore) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#prepareostfpreadonlyscore)

**Cuándo usarla**　Entrega la partitura interna a un visor de solo lectura.

**Qué se obtiene**　Coteja el miembro y la cabecera de Score y obtén los bytes originales y su familia de versiones.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verifique los miembros del paquete y el título de puntuación antes de entregar los bajetas de puntuación exactos a una vista de host que sólo se lee.

~~~cpp
OstfpReadOnlyScore prepareOstfpReadOnlyScore(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**Devuelve** `OstfpReadOnlyScore`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L282) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L88)

## readOstfpBoundResource

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfpboundresource) · [JA](../../../../ja/sdk/reference/cpp/archive.md#readostfpboundresource) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfpboundresource)

**Cuándo usarla**　Obtén los bytes de un recurso a partir de su ID local en un documento.

**Qué se obtiene**　Sigue el vínculo por ruta del documento, tipo e ID. La variante Declared también comprueba la declaración en el documento de origen.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Resolución de un Manifiesto vinculante explícito. El llamador suministra la identidad de los recursos de su parser de documentos.

~~~cpp
ByteSequence readOstfpBoundResource(const OstfpStoredZipInspection& archive, std::string_view documentPath, std::string_view resourceKind, std::string_view resourceId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L318) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L307)

## readOstfpDeclaredResource

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfpdeclaredresource) · [JA](../../../../ja/sdk/reference/cpp/archive.md#readostfpdeclaredresource) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfpdeclaredresource)

**Cuándo usarla**　Obtén los bytes de un recurso a partir de su ID local en un documento.

**Qué se obtiene**　Sigue el vínculo por ruta del documento, tipo e ID. La variante Declared también comprueba la declaración en el documento de origen.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Verifique la declaración de fuente vinculada en Score, Production Session o Portable DSP.

~~~cpp
ByteSequence readOstfpDeclaredResource(const OstfpStoredZipInspection& archive, std::string_view documentPath, std::string_view resourceKind, std::string_view resourceId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L323) · [Ejemplo de uso](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L345)

## readOstfpEmbeddedAsset

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfpembeddedasset) · [JA](../../../../ja/sdk/reference/cpp/archive.md#readostfpembeddedasset) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfpembeddedasset)

**Cuándo usarla**　Extrae un recurso empaquetado mediante el ID del Manifest.

**Qué se obtiene**　Comprueba la declaración del miembro local y recupera sus bytes.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Lea un activo incorporado por su ID Manifest después de verificar todas las reclamaciones locales de los miembros.

~~~cpp
ByteSequence readOstfpEmbeddedAsset(const OstfpStoredZipInspection& archive, std::string_view assetId, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L314) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L35)

## ReadOstfpRange

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfprange) · [JA](../../../../ja/sdk/reference/cpp/archive.md#readostfprange) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfprange)

**Cuándo usarla**　Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño.

**Qué se obtiene**　Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Copiar un rango de byte exacto en el destino, devolviendo falso en una breve lectura o error I/O.

~~~cpp
using ReadOstfpRange = std::function<bool(std::uint64_t offset, std::uint8_t* destination, std::size_t size)>
~~~

**Usado por** [readOstfpReadOnly](archive.md#readostfpreadonly)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L26)

## readOstfpReadOnly

[EN](../../../../en/sdk/reference/cpp/archive.md#readostfpreadonly) · [JA](../../../../ja/sdk/reference/cpp/archive.md#readostfpreadonly) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#readostfpreadonly)

**Cuándo usarla**　Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño.

**Qué se obtiene**　Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Lea un snapshot limitado de una corriente de host, sin transferir la propiedad de la corriente.

~~~cpp
OstfpReadOnlyInspection readOstfpReadOnly(std::uint64_t byteLength, const ReadOstfpRange& read, const OstfpReadOnlyLimits& limits)
~~~

**Devuelve** `OstfpReadOnlyInspection`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_read_only.hpp#L29) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/cmake_consumer/smoke.cpp#L48)

## SuppliedCoreResource

[EN](../../../../en/sdk/reference/cpp/archive.md#suppliedcoreresource) · [JA](../../../../ja/sdk/reference/cpp/archive.md#suppliedcoreresource) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#suppliedcoreresource)

**Cuándo usarla**　Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core.

**Qué se obtiene**　Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core)

Identidades medidas del archivo de la canción y del archivo seleccionado por el host.

~~~cpp
struct SuppliedCoreResource final
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `std::string resourceId` | — |
| `std::string kind` | — |
| `std::string uri` | — |
| `std::optional<std::string> declaredSha256` | — |
| `ArtifactIdentity scoreIdentity` | — |
| `ArtifactIdentity identity` | — |

**Usado por** [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource)

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L328)

## verifyCandidateCompanionScorePins

[EN](../../../../en/sdk/reference/cpp/archive.md#verifycandidatecompanionscorepins) · [JA](../../../../ja/sdk/reference/cpp/archive.md#verifycandidatecompanionscorepins) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#verifycandidatecompanionscorepins)

**Cuándo usarla**　Comprueba si los documentos auxiliares siguen apuntando a una partitura anterior.

**Qué se obtiene**　Verifica las referencias a la partitura en documentos compatibles de Production, Expression, DSP y Prepared Session.

**Área de OSTF**　[Core](../../../../../OVERVIEW.es.md#core) · [OSTFP](../../../../../OVERVIEW.es.md#project)

Verificar los pinos de producción, expresión, DSP y preparación de la sesión distribuida.

~~~cpp
void verifyCandidateCompanionScorePins(const OstfpStoredZipInspection& archive, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**Devuelve** `void`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_json.hpp#L278) · [Ejemplo de uso](../../../../../../examples/sdk/inspect_ostfp_read_only.cpp#L357)

## verifyOstfpManifestMembers

[EN](../../../../en/sdk/reference/cpp/archive.md#verifyostfpmanifestmembers) · [JA](../../../../ja/sdk/reference/cpp/archive.md#verifyostfpmanifestmembers) · [ZH](../../../../zh/sdk/reference/cpp/archive.md#verifyostfpmanifestmembers)

**Cuándo usarla**　Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos.

**Qué se obtiene**　Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente.

**Área de OSTF**　[OSTFP](../../../../../OVERVIEW.es.md#project)

Verificar la integridad y la identidad byte de las declaraciones locales decodificadas por el anfitrión.

~~~cpp
ByteSequence verifyOstfpManifestMembers(const OstfpStoredZipInspection& archive, const DecodeOstfpManifest& decode, std::uint64_t maxManifestBytes, std::uint64_t maxMemberBytes)
~~~

**Devuelve** `ByteSequence`

[Declaración](../../../../../../sdk/cpp/include/ostf/ostfp_manifest_members.hpp#L51) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/ostfp_manifest_json_win.cpp#L105)
