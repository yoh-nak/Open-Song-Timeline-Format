<a id="c--preview-api"></a>
# API de C++ (preliminar)

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/cpp/README.md)



[Todos los lenguajes del SDK](../../../../../../sdk/reference/README.es.md)

Publicar las declaraciones y los miembros publicados en la previsión. Se puede ver el alcance de respuesta de cada función en el manual del SDK nativo.

[C++ · manual de previsión](../../cpp/README.md)

[Cantando DSP / C+17](../../singing-dsp/README.md)

[Mapa de OSTF](../../../../../OVERVIEW.es.md) · [Buscar por área](#by-area) · [A–Z](#公開名一覧--az)

<a id="読み取り専用のスナップショットを作る--capture-original-bytes"></a>
## Capturar los bajos originales

~~~cpp
#include <ostf/byte_sequence.hpp>
#include <cassert>

int main() {
    const auto original = ostf::ByteSequence::capture({60, 64, 67}, 3);
    const auto notes = original.copyRange(1, 2, 2);
    assert((notes == ostf::ByteSequence::Bytes{64, 67}));
}
~~~

`sdk/cpp/include` Por favor, añade el paso de entrada. Los header de cada función se pueden ver en el enlace de declaración.[ByteSequence](bytes.md#bytesequence)

<a id="目的から探す--by-task"></a>
## Buscar por tarea

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) | Mostrar la duración de un pasaje seleccionado. | Devuelve los segundos transcurridos entre dos ticks de la partitura, teniendo en cuenta los cambios de tempo. A 480 PPQ, un pulso a 120 BPM y otro a 60 BPM duran 1,5 segundos. |
| [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) | Crea una primera vista de línea temporal o de acordes en un anfitrión C++. | Consulta el título, PPQ, pistas, notas, tempos, acordes, escalas y plan de ejecución guardados. |

<a id="分野別の全項目--all-entries-by-topic"></a>
### Todas las entradas por tema

| Tema | API |
|---|---|
| [Descubrir herramientas y proponer ediciones](tools.md) | 18 |
| [Abrir proyectos y resolver recursos](archive.md) | 75 |
| [Conservar los bytes originales y consultar diagnósticos](bytes.md) | 9 |


<a id="by-area"></a>
## Por área

Se puede encontrar en los documentos y contratos de interconexión tratados por API. Se publican varios temas relacionados con la transformación.

### Core

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#core)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) | Elige el lector tras consultar la versión declarada. | Lee la versión de la partitura y, en paquetes, la del Manifest. El contenido se comprueba aparte. |
| [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) | Crea una primera vista de línea temporal o de acordes en un anfitrión C++. | Consulta el título, PPQ, pistas, notas, tempos, acordes, escalas y plan de ejecución guardados. |
| [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource) | Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core | Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico. |
| [OstfChordVoicing](archive.md#ostfchordvoicing) | Muestra en el teclado la disposición de voces escrita para un acorde. | Lee las alturas MIDI y las velocidades por nota cuando se hayan indicado. |
| [OstfClipOverview](archive.md#ostfclipoverview) | Coloca un clip en la vista de arreglo y muestra sus notas. | Lee el ID del clip, su inicio, duración y notas. |
| [OstfDirectionOverview](archive.md#ostfdirectionoverview) | Muestra las indicaciones de ejecución de una pista a lo largo del tiempo. | Lee la posición, el tipo y los detalles aplicables de cada indicación, como tesitura, fraseo o improvisación. |
| [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale) | Muestra en el teclado notas guía según la tonalidad vigente en el cursor. | Usa la tónica y los intervalos resueltos. Una tonalidad desconocida o no compatible no devuelve valor. |
| [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) | Muestra en el teclado notas guía según la tonalidad vigente en el cursor. | Usa la tónica y los intervalos resueltos. Una tonalidad desconocida o no compatible no devuelve valor. |
| [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) | Mostrar la duración de un pasaje seleccionado. | Devuelve los segundos transcurridos entre dos ticks de la partitura, teniendo en cuenta los cambios de tempo. A 480 PPQ, un pulso a 120 BPM y otro a 60 BPM duran 1,5 segundos. |
| [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [OstfHarmonySpan](archive.md#ostfharmonyspan) | Dibujar un acorde o escala durante su intervalo escrito. | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) devuelve un resumen de la partitura que incluye `chords` O el `scales` define un tramo. Su posición y longitud en ticks permiten dibujarlo con la etiqueta, las alturas y los destinos guardados. |
| [OstfHarmonyTarget](archive.md#ostfharmonytarget) | Averiguar a qué acorde o pista se aplica una escala. | [OstfHarmonySpan](archive.md#ostfharmonyspan) y `targets` contiene pares de tipos e identificadores de destino. Si el tipo es chord, vincula la escala al tramo de acorde con el mismo ID. |
| [OstfImprovisationOverview](archive.md#ostfimprovisationoverview) | Elegir las alturas que puede usar una frase improvisada. | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) devuelve instrucciones de interpretación de la pista. Indican de dónde vienen las notas para improvisar y si son obligatorias o recomendadas. El llamador combina los identificadores de escala, o la tónica y los intervalos explícitos, para elegir notas y generar la frase. |
| [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview) | Muestra modulaciones de la canción en la línea temporal. | Consulta la posición de cada cambio y la tonalidad que entra en vigor. |
| [OstfKeyOverview](archive.md#ostfkeyoverview) | Averigua cómo está definida la tonalidad de una canción. | Distingue los estados declarados y usa la tónica y el modo cuando estén indicados. |
| [OstfMeterOverview](archive.md#ostfmeteroverview) | Dibuja guías de pulsos y compases donde cambia el compás. | Lee la posición de aplicación y el numerador y denominador del compás. |
| [OstfNoteOverview](archive.md#ostfnoteoverview) | Dibuja notas con altura y golpes de percusión en carriles distintos. | Lee la posición, la duración y el destino de cada nota como altura o ranura de sonido. |
| [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview) | Consulta el orden de los compases en una canción con repeticiones o saltos. | Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado. |
| [OstfPhrasingOverview](archive.md#ostfphrasingoverview) | Lee las condiciones de fraseo antes de generar una melodía. | Consulta la longitud, densidad de ataques, contorno y motivos indicados por el autor. |
| [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview) | Mantén la frase generada dentro de la tesitura indicada para esa parte. | Lee las alturas mínima y máxima declaradas y el tipo de restricción. |
| [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) | Entrega la partitura interna a un visor de solo lectura. | Coteja el miembro y la cabecera de Score y obtén los bytes originales y su familia de versiones. |
| [OstfSampleFrameFraction](archive.md#ostfsampleframefraction) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [OstfScoreOverview](archive.md#ostfscoreoverview) | Crea una primera vista de línea temporal o de acordes en un anfitrión C++. | Consulta el título, PPQ, pistas, notas, tempos, acordes, escalas y plan de ejecución guardados. |
| [OstfSectionOverview](archive.md#ostfsectionoverview) | Muestra secciones como la introducción o el estribillo en la línea temporal. | Usa el ID, el nombre, el inicio y la duración para situar la etiqueta y el intervalo. |
| [OstfSongScaleOverview](archive.md#ostfsongscaleoverview) | Consulta la escala indicada para toda la canción. | Lee su ID, tónica, intervalos y nombre visible si está presente. |
| [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview) | Distingue las pistas de letra o voz de las pistas de notas ordinarias. | Identifica el tipo de pista especializada y el documento, voz o pista a los que apunta. |
| [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass) | Distingue grafías enarmónicas en el cifrado de acordes. | Conserva el nombre y la alteración para mostrar C♯ y D♭ con su grafía original. |
| [OstfTempoOverview](archive.md#ostftempooverview) | Sitúa los cambios de tempo en la pista de tempo. | Lee el tick de inicio y los BPM vigentes desde ese punto. |
| [OstfTimelineOverview](archive.md#ostftimelineoverview) | Construye la línea temporal de la canción para mostrarla. | Sitúa cambios de tempo, compás y tonalidad y las secciones sobre el mismo eje de ticks de Score. |
| [OstfTrackOverview](archive.md#ostftrackoverview) | Localiza los clips de una parte desde la lista de pistas. | Consulta juntos el ID, el nombre y los clips de la pista. |
| [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview) | Entrega una indicación de ejecución personalizada a una extensión compatible. | Identifica la indicación mediante el espacio de nombres, nombre y versión opcional. |
| [OstfVisitOverview](archive.md#ostfvisitoverview) | Identifica la pasada actual cuando se toca dos veces el mismo compás. | Usa el ID de Visit para distinguir la aparición en el orden de ejecución. |
| [OstfVisitPartOverview](archive.md#ostfvisitpartoverview) | Examina una parte cuyas indicaciones cambian en la segunda pasada. | Consulta la pista, método de ejecución, función declarada e indicaciones sustituidas en esa Visit. |
| [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview) | Asocia el cursor de reproducción con la partitura antes y después de un salto. | Convierte las posiciones con el inicio en la partitura, el inicio en ejecución y la longitud del intervalo. |
| [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview) | Averigua qué voz permite variar la letra o la melodía. | Lee el ID de voz, las reglas de letra y melodía, los conjuntos de frases candidatas y las demás condiciones guardadas. |
| [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) | Entrega la partitura interna a un visor de solo lectura. | Coteja el miembro y la cabecera de Score y obtén los bytes originales y su familia de versiones. |
| [SuppliedCoreResource](archive.md#suppliedcoreresource) | Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core | Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico. |
| [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) | Comprueba si los documentos auxiliares siguen apuntando a una partitura anterior. | Verifica las referencias a la partitura en documentos compatibles de Production, Expression, DSP y Prepared Session. |

### OSTFP

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#project)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [classifyOstfpVersions](archive.md#classifyostfpversions) | Elegir un lector para las versiones declaradas de partitura y paquete. | Distingue las combinaciones de versiones conocidas de las incompatibles. |
| [DecodeOstfpManifest](archive.md#decodeostfpmanifest) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) | Elige el lector tras consultar la versión declarada. | Lee la versión de la partitura y, en paquetes, la del Manifest. El contenido se comprueba aparte. |
| [InflateOstfpMember](archive.md#inflateostfpmember) | Proporciona un descompresor de recursos o documentos ZIP comprimidos con Deflate. | Pasa al lector una función que descomprima un miembro en un búfer del tamaño requerido. |
| [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib) | Proporciona un descompresor de recursos o documentos ZIP comprimidos con Deflate. | Pasa al lector una función que descomprima un miembro en un búfer del tamaño requerido. |
| [inspectOstfpPrefix](archive.md#inspectostfpprefix) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) | Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño. | Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos. |
| [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspectOstfpZip](archive.md#inspectostfpzip) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspectOstfpZip](archive.md#inspectostfpzip-1) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspectOstfpZip32](archive.md#inspectostfpzip32) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions) | Elige el lector tras consultar la versión declarada. | Lee la versión de la partitura y, en paquetes, la del Manifest. El contenido se comprueba aparte. |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | Distinguir fallos de recursos obligatorios y ausencias de recursos opcionales | Obtén la identidad del archivo original, los diagnósticos y los ID de recursos opcionales pendientes. |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | Localizar un fallo de verificación de recursos externos | Obtén el código de diagnóstico, el ID de destino, el JSON Pointer y la causa. |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | Localiza un miembro de un ZIP y consulta su tamaño. | Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración. |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection) | Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño. | Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos. |
| [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits) | Limita el consumo de memoria al abrir un proyecto grande. | Fija límites adecuados para el tamaño del archivo, número de miembros y volumen descomprimido. |
| [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) | Entrega la partitura interna a un visor de solo lectura. | Coteja el miembro y la cabecera de Score y obtén los bytes originales y su familia de versiones. |
| [OstfpResourceBinding](archive.md#ostfpresourcebinding) | Localiza el recurso del paquete al que apunta un ID en un documento. | Sigue los vínculos por documento, tipo e ID para detectar recursos sin resolver. |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | Localiza un miembro de un ZIP y consulta su tamaño. | Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración. |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [OstfpSuppliedExternalAsset](archive.md#ostfpsuppliedexternalasset) | Entregar recursos externos seleccionados por el host | Vincula un ID de recurso del Manifest con bytes inmutables ya obtenidos. |
| [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey) | Detecta colisiones entre rutas con grafías Unicode equivalentes. | Comprueba las formas de ruta admitidas y crea una clave de comparación. Usa la ruta original para leer el miembro. |
| [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey) | Detecta colisiones entre rutas con grafías Unicode equivalentes. | Comprueba las formas de ruta admitidas y crea una clave de comparación. Usa la ruta original para leer el miembro. |
| [OstfpVersionFamily](archive.md#ostfpversionfamily) | Elegir un lector para las versiones declaradas de partitura y paquete. | Distingue las combinaciones de versiones conocidas de las incompatibles. |
| [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets) | Comprobar recursos externos antes de reproducir el proyecto | Coteja el ID, la longitud y el SHA-256 del recurso entregado por el host con el Manifest. |
| [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) | Entrega la partitura interna a un visor de solo lectura. | Coteja el miembro y la cabecera de Score y obtén los bytes originales y su familia de versiones. |
| [readOstfpBoundResource](archive.md#readostfpboundresource) | Obtén los bytes de un recurso a partir de su ID local en un documento. | Sigue el vínculo por ruta del documento, tipo e ID. La variante Declared también comprueba la declaración en el documento de origen. |
| [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource) | Obtén los bytes de un recurso a partir de su ID local en un documento. | Sigue el vínculo por ruta del documento, tipo e ID. La variante Declared también comprueba la declaración en el documento de origen. |
| [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset) | Extrae un recurso empaquetado mediante el ID del Manifest. | Comprueba la declaración del miembro local y recupera sus bytes. |
| [ReadOstfpRange](archive.md#readostfprange) | Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño. | Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos. |
| [readOstfpReadOnly](archive.md#readostfpreadonly) | Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño. | Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos. |
| [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) | Comprueba si los documentos auxiliares siguen apuntando a una partitura anterior. | Verifica las referencias a la partitura en documentos compatibles de Production, Expression, DSP y Prepared Session. |
| [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers) | Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos. | Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente. |

<a id="distributed-session"></a>
### Sesión distribuida

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#session)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) | Elige una ruta de ejecución al preparar una sesión. | Consulta las rutas declaradas para decidir la posición inicial y el recorrido. |
| [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute) | Elige una ruta de ejecución al preparar una sesión. | Consulta las rutas declaradas para decidir la posición inicial y el recorrido. |

<a id="ostf-tools"></a>
### herramientas OSTF

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#tools)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [discovery_iid](tools.md#discovery_iid) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [DiscoveryStage](tools.md#discoverystage) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [INoteSplitProposal](tools.md#inotesplitproposal) | Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas. | Envía la solicitud de división y recibe en el anfitrión los intervalos propuestos para cada ataque. |
| [IProjectSyncSource](bytes.md#iprojectsyncsource) | Quiero obtener las últimas vistas autorizadas de la herramienta VST3 | Más de una modificación de la lectura. |
| [IProjectSyncTool](bytes.md#iprojectsynctool) | Quiero conectar la suscripción a la herramienta de VST3 y notificar su modificación. | Se puede conectar o desactivar el lector y notificar la modificación después de la confirmación. |
| [IProjectSyncView](bytes.md#iprojectsyncview) | Me gustaría compartir una gran imagen en varias ocasiones. | Lea el rango de bytes de la vista fijada en la misma modificación. |
| [IScaleProposal](tools.md#iscaleproposal) | Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes. | Recibe una propuesta de escala para el intervalo armónico aportado por el anfitrión. |
| [IToolDiscovery](tools.md#itooldiscovery) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [IToolProposal](tools.md#itoolproposal) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [IVelocityProposal](tools.md#ivelocityproposal) | Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas. | Recibe las velocidades propuestas para que el anfitrión las revise antes de guardar. |
| [max_description_bytes](tools.md#max_description_bytes) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [note_split_proposal_iid](tools.md#note_split_proposal_iid) | Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas. | Envía la solicitud de división y recibe en el anfitrión los intervalos propuestos para cada ataque. |
| [project_sync_source_iid](bytes.md#project_sync_source_iid) | Quiero ver la interfaz de suscripciones. | Obtenga el ID de prueba que se utiliza para obtener un snapshot dedicado a la lectura. |
| [project_sync_tool_iid](bytes.md#project_sync_tool_iid) | Quiero encontrar la respuesta sincronizada en el instante real de VST3. | Obtenga el ID de prueba que se utiliza para la visualización de la interfaz de sincronización. |
| [project_sync_view_iid](bytes.md#project_sync_view_iid) | Quiero ver la interfaz de visualización fijada para modificar. | Obtenga el ID de acción de prueba para leer la longitud y el alcance de la vista. |
| [readNoteSplitProposal](tools.md#readnotesplitproposal) | Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas. | Envía la solicitud de división y recibe en el anfitrión los intervalos propuestos para cada ataque. |
| [readScaleProposal](tools.md#readscaleproposal) | Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes. | Recibe una propuesta de escala para el intervalo armónico aportado por el anfitrión. |
| [readToolDescription](tools.md#readtooldescription) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [readToolProposal](tools.md#readtoolproposal) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [readVelocityProposal](tools.md#readvelocityproposal) | Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas. | Recibe las velocidades propuestas para que el anfitrión las revise antes de guardar. |
| [scale_proposal_iid](tools.md#scale_proposal_iid) | Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes. | Recibe una propuesta de escala para el intervalo armónico aportado por el anfitrión. |
| [tool_proposal_iid](tools.md#tool_proposal_iid) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [velocity_proposal_iid](tools.md#velocity_proposal_iid) | Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas. | Recibe las velocidades propuestas para que el anfitrión las revise antes de guardar. |
| [writeToolDescription](tools.md#writetooldescription) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |

<a id="sdk-utilities"></a>
### Utilidades del SDK

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#sdk)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [ArtifactIdentity](bytes.md#artifactidentity) | Identificar los bytes exactos recibidos de otra aplicación. | Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes. |
| [ByteError](bytes.md#byteerror) | Trata los errores de lectura según su causa. | Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar. |
| [ByteSequence](bytes.md#bytesequence) | Conservar los bytes originales al analizar o editar un documento. | Conserva los bytes dentro del límite indicado y lee intervalos de ellos más adelante. |

<a id="公開名一覧--az"></a>
## Nombres públicos de la A a la Z

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [ArtifactIdentity](bytes.md#artifactidentity) | Identificar los bytes exactos recibidos de otra aplicación. | Compara las huellas SHA-256. La identidad del artefacto también incluye su longitud total en bytes. |
| [ByteError](bytes.md#byteerror) | Trata los errores de lectura según su causa. | Los códigos de diagnóstico distinguen los límites superados de las entradas inválidas y ayudan a decidir qué comunicar o reintentar. |
| [ByteSequence](bytes.md#bytesequence) | Conservar los bytes originales al analizar o editar un documento. | Conserva los bytes dentro del límite indicado y lee intervalos de ellos más adelante. |
| [classifyOstfpVersions](archive.md#classifyostfpversions) | Elegir un lector para las versiones declaradas de partitura y paquete. | Distingue las combinaciones de versiones conocidas de las incompatibles. |
| [DecodeOstfpManifest](archive.md#decodeostfpmanifest) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [discovery_iid](tools.md#discovery_iid) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [DiscoveryStage](tools.md#discoverystage) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) | Elige el lector tras consultar la versión declarada. | Lee la versión de la partitura y, en paquetes, la del Manifest. El contenido se comprueba aparte. |
| [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) | Elige el lector tras consultar la versión declarada. | Lee la versión de la partitura y, en paquetes, la del Manifest. El contenido se comprueba aparte. |
| [InflateOstfpMember](archive.md#inflateostfpmember) | Proporciona un descompresor de recursos o documentos ZIP comprimidos con Deflate. | Pasa al lector una función que descomprima un miembro en un búfer del tamaño requerido. |
| [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib) | Proporciona un descompresor de recursos o documentos ZIP comprimidos con Deflate. | Pasa al lector una función que descomprima un miembro en un búfer del tamaño requerido. |
| [INoteSplitProposal](tools.md#inotesplitproposal) | Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas. | Envía la solicitud de división y recibe en el anfitrión los intervalos propuestos para cada ataque. |
| [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) | Elige una ruta de ejecución al preparar una sesión. | Consulta las rutas declaradas para decidir la posición inicial y el recorrido. |
| [inspectOstfpPrefix](archive.md#inspectostfpprefix) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) | Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño. | Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos. |
| [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspectOstfpZip](archive.md#inspectostfpzip) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspectOstfpZip](archive.md#inspectostfpzip-1) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspectOstfpZip32](archive.md#inspectostfpzip32) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) | Crea una primera vista de línea temporal o de acordes en un anfitrión C++. | Consulta el título, PPQ, pistas, notas, tempos, acordes, escalas y plan de ejecución guardados. |
| [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource) | Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core | Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico. |
| [IProjectSyncSource](bytes.md#iprojectsyncsource) | Quiero obtener las últimas vistas autorizadas de la herramienta VST3 | Más de una modificación de la lectura. |
| [IProjectSyncTool](bytes.md#iprojectsynctool) | Quiero conectar la suscripción a la herramienta de VST3 y notificar su modificación. | Se puede conectar o desactivar el lector y notificar la modificación después de la confirmación. |
| [IProjectSyncView](bytes.md#iprojectsyncview) | Me gustaría compartir una gran imagen en varias ocasiones. | Lea el rango de bytes de la vista fijada en la misma modificación. |
| [IScaleProposal](tools.md#iscaleproposal) | Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes. | Recibe una propuesta de escala para el intervalo armónico aportado por el anfitrión. |
| [IToolDiscovery](tools.md#itooldiscovery) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [IToolProposal](tools.md#itoolproposal) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [IVelocityProposal](tools.md#ivelocityproposal) | Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas. | Recibe las velocidades propuestas para que el anfitrión las revise antes de guardar. |
| [max_description_bytes](tools.md#max_description_bytes) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [note_split_proposal_iid](tools.md#note_split_proposal_iid) | Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas. | Envía la solicitud de división y recibe en el anfitrión los intervalos propuestos para cada ataque. |
| [OstfChordVoicing](archive.md#ostfchordvoicing) | Muestra en el teclado la disposición de voces escrita para un acorde. | Lee las alturas MIDI y las velocidades por nota cuando se hayan indicado. |
| [OstfClipOverview](archive.md#ostfclipoverview) | Coloca un clip en la vista de arreglo y muestra sus notas. | Lee el ID del clip, su inicio, duración y notas. |
| [OstfDirectionOverview](archive.md#ostfdirectionoverview) | Muestra las indicaciones de ejecución de una pista a lo largo del tiempo. | Lee la posición, el tipo y los detalles aplicables de cada indicación, como tesitura, fraseo o improvisación. |
| [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale) | Muestra en el teclado notas guía según la tonalidad vigente en el cursor. | Usa la tónica y los intervalos resueltos. Una tonalidad desconocida o no compatible no devuelve valor. |
| [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) | Muestra en el teclado notas guía según la tonalidad vigente en el cursor. | Usa la tónica y los intervalos resueltos. Una tonalidad desconocida o no compatible no devuelve valor. |
| [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) | Mostrar la duración de un pasaje seleccionado. | Devuelve los segundos transcurridos entre dos ticks de la partitura, teniendo en cuenta los cambios de tempo. A 480 PPQ, un pulso a 120 BPM y otro a 60 BPM duran 1,5 segundos. |
| [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [OstfHarmonySpan](archive.md#ostfharmonyspan) | Dibujar un acorde o escala durante su intervalo escrito. | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) devuelve un resumen de la partitura que incluye `chords` O el `scales` define un tramo. Su posición y longitud en ticks permiten dibujarlo con la etiqueta, las alturas y los destinos guardados. |
| [OstfHarmonyTarget](archive.md#ostfharmonytarget) | Averiguar a qué acorde o pista se aplica una escala. | [OstfHarmonySpan](archive.md#ostfharmonyspan) y `targets` contiene pares de tipos e identificadores de destino. Si el tipo es chord, vincula la escala al tramo de acorde con el mismo ID. |
| [OstfImprovisationOverview](archive.md#ostfimprovisationoverview) | Elegir las alturas que puede usar una frase improvisada. | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) devuelve instrucciones de interpretación de la pista. Indican de dónde vienen las notas para improvisar y si son obligatorias o recomendadas. El llamador combina los identificadores de escala, o la tónica y los intervalos explícitos, para elegir notas y generar la frase. |
| [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview) | Muestra modulaciones de la canción en la línea temporal. | Consulta la posición de cada cambio y la tonalidad que entra en vigor. |
| [OstfKeyOverview](archive.md#ostfkeyoverview) | Averigua cómo está definida la tonalidad de una canción. | Distingue los estados declarados y usa la tónica y el modo cuando estén indicados. |
| [OstfMeterOverview](archive.md#ostfmeteroverview) | Dibuja guías de pulsos y compases donde cambia el compás. | Lee la posición de aplicación y el numerador y denominador del compás. |
| [OstfNoteOverview](archive.md#ostfnoteoverview) | Dibuja notas con altura y golpes de percusión en carriles distintos. | Lee la posición, la duración y el destino de cada nota como altura o ranura de sonido. |
| [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions) | Elige el lector tras consultar la versión declarada. | Lee la versión de la partitura y, en paquetes, la del Manifest. El contenido se comprueba aparte. |
| [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview) | Consulta el orden de los compases en una canción con repeticiones o saltos. | Relaciona las posiciones de la partitura con el orden de ejecución mediante las Visits y los intervalos del plan finito guardado. |
| [OstfpExternalAssetAssessment](archive.md#ostfpexternalassetassessment) | Distinguir fallos de recursos obligatorios y ausencias de recursos opcionales | Obtén la identidad del archivo original, los diagnósticos y los ID de recursos opcionales pendientes. |
| [OstfpExternalAssetFinding](archive.md#ostfpexternalassetfinding) | Localizar un fallo de verificación de recursos externos | Obtén el código de diagnóstico, el ID de destino, el JSON Pointer y la causa. |
| [OstfPhrasingOverview](archive.md#ostfphrasingoverview) | Lee las condiciones de fraseo antes de generar una melodía. | Consulta la longitud, densidad de ataques, contorno y motivos indicados por el autor. |
| [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview) | Mantén la frase generada dentro de la tesitura indicada para esa parte. | Lee las alturas mínima y máxima declaradas y el tipo de restricción. |
| [OstfpManifestProjection](archive.md#ostfpmanifestprojection) | Localiza una partitura y sus recursos mediante el Manifest del ZIP. | Usa las declaraciones analizadas estrictamente para cotejar los miembros y los vínculos de recursos. |
| [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) | Localiza un miembro de un ZIP y consulta su tamaño. | Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración. |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo. | Consulta el resultado para mimetype y Manifest. La verificación de todos los miembros se realiza después. |
| [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute) | Elige una ruta de ejecución al preparar una sesión. | Consulta las rutas declaradas para decidir la posición inicial y el recorrido. |
| [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection) | Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño. | Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos. |
| [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits) | Limita el consumo de memoria al abrir un proyecto grande. | Fija límites adecuados para el tamaño del archivo, número de miembros y volumen descomprimido. |
| [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) | Entrega la partitura interna a un visor de solo lectura. | Coteja el miembro y la cabecera de Score y obtén los bytes originales y su familia de versiones. |
| [OstfpResourceBinding](archive.md#ostfpresourcebinding) | Localiza el recurso del paquete al que apunta un ID en un documento. | Sigue los vínculos por documento, tipo e ID para detectar recursos sin resolver. |
| [OstfpStoredMember](archive.md#ostfpstoredmember) | Localiza un miembro de un ZIP y consulta su tamaño. | Identifica el miembro por su ruta para leerlo o cotejarlo con su declaración. |
| [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) | Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras. | Accede a los miembros comprobados con la operación adecuada para ZIP32 sin compresión, ZIP32 con Deflate o el subconjunto ZIP64 compatible. |
| [OstfpSuppliedExternalAsset](archive.md#ostfpsuppliedexternalasset) | Entregar recursos externos seleccionados por el host | Vincula un ID de recurso del Manifest con bytes inmutables ya obtenidos. |
| [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey) | Detecta colisiones entre rutas con grafías Unicode equivalentes. | Comprueba las formas de ruta admitidas y crea una clave de comparación. Usa la ruta original para leer el miembro. |
| [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey) | Detecta colisiones entre rutas con grafías Unicode equivalentes. | Comprueba las formas de ruta admitidas y crea una clave de comparación. Usa la ruta original para leer el miembro. |
| [OstfpVersionFamily](archive.md#ostfpversionfamily) | Elegir un lector para las versiones declaradas de partitura y paquete. | Distingue las combinaciones de versiones conocidas de las incompatibles. |
| [OstfSampleFrameFraction](archive.md#ostfsampleframefraction) | Convertir un intervalo de partitura a la longitud de un búfer. | Obtén los frames transcurridos a la frecuencia indicada como fracción irreducible. El anfitrión decide el redondeo. |
| [OstfScoreOverview](archive.md#ostfscoreoverview) | Crea una primera vista de línea temporal o de acordes en un anfitrión C++. | Consulta el título, PPQ, pistas, notas, tempos, acordes, escalas y plan de ejecución guardados. |
| [OstfSectionOverview](archive.md#ostfsectionoverview) | Muestra secciones como la introducción o el estribillo en la línea temporal. | Usa el ID, el nombre, el inicio y la duración para situar la etiqueta y el intervalo. |
| [OstfSongScaleOverview](archive.md#ostfsongscaleoverview) | Consulta la escala indicada para toda la canción. | Lee su ID, tónica, intervalos y nombre visible si está presente. |
| [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview) | Distingue las pistas de letra o voz de las pistas de notas ordinarias. | Identifica el tipo de pista especializada y el documento, voz o pista a los que apunta. |
| [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass) | Distingue grafías enarmónicas en el cifrado de acordes. | Conserva el nombre y la alteración para mostrar C♯ y D♭ con su grafía original. |
| [OstfTempoOverview](archive.md#ostftempooverview) | Sitúa los cambios de tempo en la pista de tempo. | Lee el tick de inicio y los BPM vigentes desde ese punto. |
| [OstfTimelineOverview](archive.md#ostftimelineoverview) | Construye la línea temporal de la canción para mostrarla. | Sitúa cambios de tempo, compás y tonalidad y las secciones sobre el mismo eje de ticks de Score. |
| [OstfTrackOverview](archive.md#ostftrackoverview) | Localiza los clips de una parte desde la lista de pistas. | Consulta juntos el ID, el nombre y los clips de la pista. |
| [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview) | Entrega una indicación de ejecución personalizada a una extensión compatible. | Identifica la indicación mediante el espacio de nombres, nombre y versión opcional. |
| [OstfVisitOverview](archive.md#ostfvisitoverview) | Identifica la pasada actual cuando se toca dos veces el mismo compás. | Usa el ID de Visit para distinguir la aparición en el orden de ejecución. |
| [OstfVisitPartOverview](archive.md#ostfvisitpartoverview) | Examina una parte cuyas indicaciones cambian en la segunda pasada. | Consulta la pista, método de ejecución, función declarada e indicaciones sustituidas en esa Visit. |
| [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview) | Asocia el cursor de reproducción con la partitura antes y después de un salto. | Convierte las posiciones con el inicio en la partitura, el inicio en ejecución y la longitud del intervalo. |
| [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview) | Averigua qué voz permite variar la letra o la melodía. | Lee el ID de voz, las reglas de letra y melodía, los conjuntos de frases candidatas y las demás condiciones guardadas. |
| [preflightOstfpExternalAssets](archive.md#preflightostfpexternalassets) | Comprobar recursos externos antes de reproducir el proyecto | Coteja el ID, la longitud y el SHA-256 del recurso entregado por el host con el Manifest. |
| [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) | Entrega la partitura interna a un visor de solo lectura. | Coteja el miembro y la cabecera de Score y obtén los bytes originales y su familia de versiones. |
| [project_sync_source_iid](bytes.md#project_sync_source_iid) | Quiero ver la interfaz de suscripciones. | Obtenga el ID de prueba que se utiliza para obtener un snapshot dedicado a la lectura. |
| [project_sync_tool_iid](bytes.md#project_sync_tool_iid) | Quiero encontrar la respuesta sincronizada en el instante real de VST3. | Obtenga el ID de prueba que se utiliza para la visualización de la interfaz de sincronización. |
| [project_sync_view_iid](bytes.md#project_sync_view_iid) | Quiero ver la interfaz de visualización fijada para modificar. | Obtenga el ID de acción de prueba para leer la longitud y el alcance de la vista. |
| [readNoteSplitProposal](tools.md#readnotesplitproposal) | Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas. | Envía la solicitud de división y recibe en el anfitrión los intervalos propuestos para cada ataque. |
| [readOstfpBoundResource](archive.md#readostfpboundresource) | Obtén los bytes de un recurso a partir de su ID local en un documento. | Sigue el vínculo por ruta del documento, tipo e ID. La variante Declared también comprueba la declaración en el documento de origen. |
| [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource) | Obtén los bytes de un recurso a partir de su ID local en un documento. | Sigue el vínculo por ruta del documento, tipo e ID. La variante Declared también comprueba la declaración en el documento de origen. |
| [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset) | Extrae un recurso empaquetado mediante el ID del Manifest. | Comprueba la declaración del miembro local y recupera sus bytes. |
| [ReadOstfpRange](archive.md#readostfprange) | Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño. | Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos. |
| [readOstfpReadOnly](archive.md#readostfpreadonly) | Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño. | Lee una instantánea del intervalo aportado. El flujo del anfitrión puede proporcionar una función de lectura por intervalos. |
| [readScaleProposal](tools.md#readscaleproposal) | Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes. | Recibe una propuesta de escala para el intervalo armónico aportado por el anfitrión. |
| [readToolDescription](tools.md#readtooldescription) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [readToolProposal](tools.md#readtoolproposal) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [readVelocityProposal](tools.md#readvelocityproposal) | Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas. | Recibe las velocidades propuestas para que el anfitrión las revise antes de guardar. |
| [scale_proposal_iid](tools.md#scale_proposal_iid) | Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes. | Recibe una propuesta de escala para el intervalo armónico aportado por el anfitrión. |
| [SuppliedCoreResource](archive.md#suppliedcoreresource) | Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core | Obtén la URI y el hash de los bytes recibidos. Un hash distinto del declarado genera un diagnóstico. |
| [tool_proposal_iid](tools.md#tool_proposal_iid) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [velocity_proposal_iid](tools.md#velocity_proposal_iid) | Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas. | Recibe las velocidades propuestas para que el anfitrión las revise antes de guardar. |
| [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) | Comprueba si los documentos auxiliares siguen apuntando a una partitura anterior. | Verifica las referencias a la partitura en documentos compatibles de Production, Expression, DSP y Prepared Session. |
| [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers) | Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos. | Usa los vínculos comprobados de los miembros para acceder a la partitura o a los recursos vinculados explícitamente. |
| [writeToolDescription](tools.md#writetooldescription) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
