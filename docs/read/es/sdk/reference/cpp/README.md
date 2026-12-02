<a id="c--preview-api"></a>
# API de C++ (preliminar)

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/cpp/README.md)



[Todos los lenguajes del SDK](../../../../../../sdk/reference/README.es.md)

Publicar las declaraciones y los miembros publicados en la previsión. Se puede ver el alcance de respuesta de cada función en el manual del SDK nativo.

[C++ · manual de previsión](../../cpp/README.md)

[Mapa de OSTF](../../../../../OVERVIEW.es.md) · [Buscar por área](#by-area)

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

| Tarea | Primera API que conviene usar |
|---|---|
| Mostrar la duración de un pasaje seleccionado. | [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) |
| Crea una primera vista de línea temporal o de acordes en un anfitrión C++. | [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) |

<a id="分野別の全項目--all-entries-by-topic"></a>
### Todas las entradas por tema

- [Descubrir herramientas y proponer ediciones](tools.md) (18)
- [Abrir proyectos y resolver recursos](archive.md) (71)
- [Conservar los bytes originales y consultar diagnósticos](bytes.md) (9)

<a id="by-area"></a>
## Por área

Se puede encontrar en los documentos y contratos de interconexión tratados por API. Se publican varios temas relacionados con la transformación.

### Core

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#core)

- [identifyOstfScoreVersion](archive.md#identifyostfscoreversion)
- [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview)
- [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource)
- [OstfChordVoicing](archive.md#ostfchordvoicing)
- [OstfClipOverview](archive.md#ostfclipoverview)
- [OstfDirectionOverview](archive.md#ostfdirectionoverview)
- [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale)
- [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1)
- [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes)
- [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds)
- [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes)
- [OstfHarmonySpan](archive.md#ostfharmonyspan)
- [OstfHarmonyTarget](archive.md#ostfharmonytarget)
- [OstfImprovisationOverview](archive.md#ostfimprovisationoverview)
- [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview)
- [OstfKeyOverview](archive.md#ostfkeyoverview)
- [OstfMeterOverview](archive.md#ostfmeteroverview)
- [OstfNoteOverview](archive.md#ostfnoteoverview)
- [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview)
- [OstfPhrasingOverview](archive.md#ostfphrasingoverview)
- [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview)
- [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore)
- [OstfSampleFrameFraction](archive.md#ostfsampleframefraction)
- [OstfScoreOverview](archive.md#ostfscoreoverview)
- [OstfSectionOverview](archive.md#ostfsectionoverview)
- [OstfSongScaleOverview](archive.md#ostfsongscaleoverview)
- [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview)
- [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass)
- [OstfTempoOverview](archive.md#ostftempooverview)
- [OstfTimelineOverview](archive.md#ostftimelineoverview)
- [OstfTrackOverview](archive.md#ostftrackoverview)
- [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview)
- [OstfVisitOverview](archive.md#ostfvisitoverview)
- [OstfVisitPartOverview](archive.md#ostfvisitpartoverview)
- [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview)
- [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview)
- [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore)
- [SuppliedCoreResource](archive.md#suppliedcoreresource)
- [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins)

### OSTFP

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#project)

- [classifyOstfpVersions](archive.md#classifyostfpversions)
- [DecodeOstfpManifest](archive.md#decodeostfpmanifest)
- [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson)
- [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions)
- [InflateOstfpMember](archive.md#inflateostfpmember)
- [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib)
- [inspectOstfpPrefix](archive.md#inspectostfpprefix)
- [inspectOstfpReadOnly](archive.md#inspectostfpreadonly)
- [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip)
- [inspectOstfpZip](archive.md#inspectostfpzip)
- [inspectOstfpZip](archive.md#inspectostfpzip-1)
- [inspectOstfpZip32](archive.md#inspectostfpzip32)
- [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions)
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection)
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration)
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection)
- [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection)
- [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits)
- [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore)
- [OstfpResourceBinding](archive.md#ostfpresourcebinding)
- [OstfpStoredMember](archive.md#ostfpstoredmember)
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection)
- [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey)
- [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey)
- [OstfpVersionFamily](archive.md#ostfpversionfamily)
- [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore)
- [readOstfpBoundResource](archive.md#readostfpboundresource)
- [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource)
- [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset)
- [ReadOstfpRange](archive.md#readostfprange)
- [readOstfpReadOnly](archive.md#readostfpreadonly)
- [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins)
- [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers)

<a id="distributed-session"></a>
### Sesión distribuida

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#session)

- [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute)
- [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute)

<a id="ostf-tools"></a>
### herramientas OSTF

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#tools)

- [discovery_iid](tools.md#discovery_iid)
- [DiscoveryStage](tools.md#discoverystage)
- [INoteSplitProposal](tools.md#inotesplitproposal)
- [IProjectSyncSource](bytes.md#iprojectsyncsource)
- [IProjectSyncTool](bytes.md#iprojectsynctool)
- [IProjectSyncView](bytes.md#iprojectsyncview)
- [IScaleProposal](tools.md#iscaleproposal)
- [IToolDiscovery](tools.md#itooldiscovery)
- [IToolProposal](tools.md#itoolproposal)
- [IVelocityProposal](tools.md#ivelocityproposal)
- [max_description_bytes](tools.md#max_description_bytes)
- [note_split_proposal_iid](tools.md#note_split_proposal_iid)
- [project_sync_source_iid](bytes.md#project_sync_source_iid)
- [project_sync_tool_iid](bytes.md#project_sync_tool_iid)
- [project_sync_view_iid](bytes.md#project_sync_view_iid)
- [readNoteSplitProposal](tools.md#readnotesplitproposal)
- [readScaleProposal](tools.md#readscaleproposal)
- [readToolDescription](tools.md#readtooldescription)
- [readToolProposal](tools.md#readtoolproposal)
- [readVelocityProposal](tools.md#readvelocityproposal)
- [scale_proposal_iid](tools.md#scale_proposal_iid)
- [tool_proposal_iid](tools.md#tool_proposal_iid)
- [velocity_proposal_iid](tools.md#velocity_proposal_iid)
- [writeToolDescription](tools.md#writetooldescription)

<a id="sdk-utilities"></a>
### Utilidades del SDK

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#sdk)

- [ArtifactIdentity](bytes.md#artifactidentity)
- [ByteError](bytes.md#byteerror)
- [ByteSequence](bytes.md#bytesequence)


<a id="公開名一覧--az"></a>
## Nombres públicos de la A a la Z

- [ArtifactIdentity](bytes.md#artifactidentity) — Identificar los bytes exactos recibidos de otra aplicación.
- [ByteError](bytes.md#byteerror) — Trata los errores de lectura según su causa.
- [ByteSequence](bytes.md#bytesequence) — Conservar los bytes originales al analizar o editar un documento.
- [classifyOstfpVersions](archive.md#classifyostfpversions) — Elegir un lector para las versiones declaradas de partitura y paquete.
- [DecodeOstfpManifest](archive.md#decodeostfpmanifest) — Localiza una partitura y sus recursos mediante el Manifest del ZIP.
- [decodeOstfpManifestJson](archive.md#decodeostfpmanifestjson) — Localiza una partitura y sus recursos mediante el Manifest del ZIP.
- [discovery_iid](tools.md#discovery_iid) — Descubre una herramienta OSTF mediante su identificador público de interfaz.
- [DiscoveryStage](tools.md#discoverystage) — Descubre una herramienta OSTF mediante su identificador público de interfaz.
- [identifyOstfpDeclaredVersions](archive.md#identifyostfpdeclaredversions) — Elige el lector tras consultar la versión declarada.
- [identifyOstfScoreVersion](archive.md#identifyostfscoreversion) — Elige el lector tras consultar la versión declarada.
- [InflateOstfpMember](archive.md#inflateostfpmember) — Proporciona un descompresor de recursos o documentos ZIP comprimidos con Deflate.
- [inflateOstfpWithZlib](archive.md#inflateostfpwithzlib) — Proporciona un descompresor de recursos o documentos ZIP comprimidos con Deflate.
- [INoteSplitProposal](tools.md#inotesplitproposal) — Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas.
- [inspectCandidatePreparedSessionRoute](archive.md#inspectcandidatepreparedsessionroute) — Elige una ruta de ejecución al preparar una sesión.
- [inspectOstfpPrefix](archive.md#inspectostfpprefix) — Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.
- [inspectOstfpReadOnly](archive.md#inspectostfpreadonly) — Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño.
- [inspectOstfpStoredZip](archive.md#inspectostfpstoredzip) — Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.
- [inspectOstfpZip](archive.md#inspectostfpzip) — Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.
- [inspectOstfpZip](archive.md#inspectostfpzip-1) — Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.
- [inspectOstfpZip32](archive.md#inspectostfpzip32) — Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.
- [inspectOstfScoreOverview](archive.md#inspectostfscoreoverview) — Crea una primera vista de línea temporal o de acordes en un anfitrión C++.
- [inspectSuppliedCoreResource](archive.md#inspectsuppliedcoreresource) — Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core
- [IProjectSyncSource](bytes.md#iprojectsyncsource) — Quiero obtener las últimas vistas autorizadas de la herramienta VST3
- [IProjectSyncTool](bytes.md#iprojectsynctool) — Quiero conectar la suscripción a la herramienta de VST3 y notificar su modificación.
- [IProjectSyncView](bytes.md#iprojectsyncview) — Me gustaría compartir una gran imagen en varias ocasiones.
- [IScaleProposal](tools.md#iscaleproposal) — Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes.
- [IToolDiscovery](tools.md#itooldiscovery) — Descubre una herramienta OSTF mediante su identificador público de interfaz.
- [IToolProposal](tools.md#itoolproposal) — Solicita propuestas de edición a herramientas distintas con el mismo contrato.
- [IVelocityProposal](tools.md#ivelocityproposal) — Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas.
- [max_description_bytes](tools.md#max_description_bytes) — Descubre una herramienta OSTF mediante su identificador público de interfaz.
- [note_split_proposal_iid](tools.md#note_split_proposal_iid) — Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas.
- [OstfChordVoicing](archive.md#ostfchordvoicing) — Muestra en el teclado la disposición de voces escrita para un acorde.
- [OstfClipOverview](archive.md#ostfclipoverview) — Coloca un clip en la vista de arreglo y muestra sus notas.
- [OstfDirectionOverview](archive.md#ostfdirectionoverview) — Muestra las indicaciones de ejecución de una pista a lo largo del tiempo.
- [OstfEffectiveKeyScale](archive.md#ostfeffectivekeyscale) — Muestra en el teclado notas guía según la tonalidad vigente en el cursor.
- [ostfEffectiveKeyScale](archive.md#ostfeffectivekeyscale-1) — Muestra en el teclado notas guía según la tonalidad vigente en el cursor.
- [ostfElapsedSampleFrames](archive.md#ostfelapsedsampleframes) — Convertir un intervalo de partitura a la longitud de un búfer.
- [ostfElapsedScoreSeconds](archive.md#ostfelapsedscoreseconds) — Mostrar la duración de un pasaje seleccionado.
- [ostfElapsedSourceSampleFrames](archive.md#ostfelapsedsourcesampleframes) — Convertir un intervalo de partitura a la longitud de un búfer.
- [OstfHarmonySpan](archive.md#ostfharmonyspan) — Dibujar un acorde o escala durante su intervalo escrito.
- [OstfHarmonyTarget](archive.md#ostfharmonytarget) — Averiguar a qué acorde o pista se aplica una escala.
- [OstfImprovisationOverview](archive.md#ostfimprovisationoverview) — Elegir las alturas que puede usar una frase improvisada.
- [OstfKeyChangeOverview](archive.md#ostfkeychangeoverview) — Muestra modulaciones de la canción en la línea temporal.
- [OstfKeyOverview](archive.md#ostfkeyoverview) — Averigua cómo está definida la tonalidad de una canción.
- [OstfMeterOverview](archive.md#ostfmeteroverview) — Dibuja guías de pulsos y compases donde cambia el compás.
- [OstfNoteOverview](archive.md#ostfnoteoverview) — Dibuja notas con altura y golpes de percusión en carriles distintos.
- [OstfpDeclaredVersions](archive.md#ostfpdeclaredversions) — Elige el lector tras consultar la versión declarada.
- [OstfPerformancePlanOverview](archive.md#ostfperformanceplanoverview) — Consulta el orden de los compases en una canción con repeticiones o saltos.
- [OstfPhrasingOverview](archive.md#ostfphrasingoverview) — Lee las condiciones de fraseo antes de generar una melodía.
- [OstfPitchRangeDirectionOverview](archive.md#ostfpitchrangedirectionoverview) — Mantén la frase generada dentro de la tesitura indicada para esa parte.
- [OstfpManifestProjection](archive.md#ostfpmanifestprojection) — Localiza una partitura y sus recursos mediante el Manifest del ZIP.
- [OstfpMemberDeclaration](archive.md#ostfpmemberdeclaration) — Localiza un miembro de un ZIP y consulta su tamaño.
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection) — Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.
- [OstfpPreparedSessionRoute](archive.md#ostfppreparedsessionroute) — Elige una ruta de ejecución al preparar una sesión.
- [OstfpReadOnlyInspection](archive.md#ostfpreadonlyinspection) — Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño.
- [OstfpReadOnlyLimits](archive.md#ostfpreadonlylimits) — Limita el consumo de memoria al abrir un proyecto grande.
- [OstfpReadOnlyScore](archive.md#ostfpreadonlyscore) — Entrega la partitura interna a un visor de solo lectura.
- [OstfpResourceBinding](archive.md#ostfpresourcebinding) — Localiza el recurso del paquete al que apunta un ID en un documento.
- [OstfpStoredMember](archive.md#ostfpstoredmember) — Localiza un miembro de un ZIP y consulta su tamaño.
- [OstfpStoredZipInspection](archive.md#ostfpstoredzipinspection) — Lee partituras y recursos de un ZIP y comprueba que los datos coinciden con sus cabeceras.
- [ostfpUnicode15PathKey](archive.md#ostfpunicode15pathkey) — Detecta colisiones entre rutas con grafías Unicode equivalentes.
- [OstfpUnicodePathKey](archive.md#ostfpunicodepathkey) — Detecta colisiones entre rutas con grafías Unicode equivalentes.
- [OstfpVersionFamily](archive.md#ostfpversionfamily) — Elegir un lector para las versiones declaradas de partitura y paquete.
- [OstfSampleFrameFraction](archive.md#ostfsampleframefraction) — Convertir un intervalo de partitura a la longitud de un búfer.
- [OstfScoreOverview](archive.md#ostfscoreoverview) — Crea una primera vista de línea temporal o de acordes en un anfitrión C++.
- [OstfSectionOverview](archive.md#ostfsectionoverview) — Muestra secciones como la introducción o el estribillo en la línea temporal.
- [OstfSongScaleOverview](archive.md#ostfsongscaleoverview) — Consulta la escala indicada para toda la canción.
- [OstfSpecialTrackOverview](archive.md#ostfspecialtrackoverview) — Distingue las pistas de letra o voz de las pistas de notas ordinarias.
- [OstfSpelledPitchClass](archive.md#ostfspelledpitchclass) — Distingue grafías enarmónicas en el cifrado de acordes.
- [OstfTempoOverview](archive.md#ostftempooverview) — Sitúa los cambios de tempo en la pista de tempo.
- [OstfTimelineOverview](archive.md#ostftimelineoverview) — Construye la línea temporal de la canción para mostrarla.
- [OstfTrackOverview](archive.md#ostftrackoverview) — Localiza los clips de una parte desde la lista de pistas.
- [OstfVendorDirectionOverview](archive.md#ostfvendordirectionoverview) — Entrega una indicación de ejecución personalizada a una extensión compatible.
- [OstfVisitOverview](archive.md#ostfvisitoverview) — Identifica la pasada actual cuando se toca dos veces el mismo compás.
- [OstfVisitPartOverview](archive.md#ostfvisitpartoverview) — Examina una parte cuyas indicaciones cambian en la segunda pasada.
- [OstfVisitSegmentOverview](archive.md#ostfvisitsegmentoverview) — Asocia el cursor de reproducción con la partitura antes y después de un salto.
- [OstfVocalFreedomOverview](archive.md#ostfvocalfreedomoverview) — Averigua qué voz permite variar la letra o la melodía.
- [prepareOstfpReadOnlyScore](archive.md#prepareostfpreadonlyscore) — Entrega la partitura interna a un visor de solo lectura.
- [project_sync_source_iid](bytes.md#project_sync_source_iid) — Quiero ver la interfaz de suscripciones.
- [project_sync_tool_iid](bytes.md#project_sync_tool_iid) — Quiero encontrar la respuesta sincronizada en el instante real de VST3.
- [project_sync_view_iid](bytes.md#project_sync_view_iid) — Quiero ver la interfaz de visualización fijada para modificar.
- [readNoteSplitProposal](tools.md#readnotesplitproposal) — Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas.
- [readOstfpBoundResource](archive.md#readostfpboundresource) — Obtén los bytes de un recurso a partir de su ID local en un documento.
- [readOstfpDeclaredResource](archive.md#readostfpdeclaredresource) — Obtén los bytes de un recurso a partir de su ID local en un documento.
- [readOstfpEmbeddedAsset](archive.md#readostfpembeddedasset) — Extrae un recurso empaquetado mediante el ID del Manifest.
- [ReadOstfpRange](archive.md#readostfprange) — Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño.
- [readOstfpReadOnly](archive.md#readostfpreadonly) — Muestra un proyecto desde un archivo o flujo del anfitrión nativo con un límite de tamaño.
- [readScaleProposal](tools.md#readscaleproposal) — Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes.
- [readToolDescription](tools.md#readtooldescription) — Descubre una herramienta OSTF mediante su identificador público de interfaz.
- [readToolProposal](tools.md#readtoolproposal) — Solicita propuestas de edición a herramientas distintas con el mismo contrato.
- [readVelocityProposal](tools.md#readvelocityproposal) — Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas.
- [scale_proposal_iid](tools.md#scale_proposal_iid) — Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes.
- [SuppliedCoreResource](archive.md#suppliedcoreresource) — Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core
- [tool_proposal_iid](tools.md#tool_proposal_iid) — Solicita propuestas de edición a herramientas distintas con el mismo contrato.
- [velocity_proposal_iid](tools.md#velocity_proposal_iid) — Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas.
- [verifyCandidateCompanionScorePins](archive.md#verifycandidatecompanionscorepins) — Comprueba si los documentos auxiliares siguen apuntando a una partitura anterior.
- [verifyOstfpManifestMembers](archive.md#verifyostfpmanifestmembers) — Coteja las declaraciones del Manifest con los archivos antes de extraerlos o reutilizarlos.
- [writeToolDescription](tools.md#writetooldescription) — Descubre una herramienta OSTF mediante su identificador público de interfaz.
