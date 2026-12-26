<a id="c-sdk-development-preview"></a>

# C++ SDK

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/cpp/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/cpp/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/cpp/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/cpp/README.md)



<a id="ostfp-stable-reading"></a>

## Stable OSTFP reading

El contrato de fuente estable abarca la lectura limitada de OSTFP 1.4.0/Core 5.4.0 y OSTFP 2.0.0/Core 6.0.0. Cubre ZIP32 con miembros almacenados o Deflados y caminos ASCII compatibles. Edición de proyectos, reproducción de medios, ZIP64 y las interfaces restantes tienen un alcance separado.

Uso `inspectOstfpReadOnly` para memoria o `readOstfpReadOnly` para una corriente de host. Un paquete compatible devuelve una descripción de la puntuación verificada. Si el par de versión se delega en el host, el resultado lleva versiones declaradas y una visión general vacía. Recompilado contra el SDK elegido para la compatibilidad de fuente C++.

[Alcance de compatibilidad](../../../../../sdk/SCOPE.json) · [SDK 1.1.27](../../../../releases/receipts/SDK-1.1.27.json)

Utilice este SDK C+17 para mostrar el título y las pistas de una canción empaquetada en una aplicación nativa, o para descubrir herramientas VST3 compatibles en un host.

[Elige un SDK para tu aplicación y prueba los ejemplos de C++ y Rust](../../../../OVERVIEW.es.md#choose-sdk)

[Ilustración de referencia API](../reference/cpp/README.md)

`include/ostf/tools_vst3_draft.hpp` declara la interfaz de descubrimiento del proyecto y un lector limitado para un host que ha obtenido un componente VST3. Construye contra los cabezas de SDK Steinberg VST3 del anfitrión. El encabezado utiliza el diseño TUID de SDK y la convención de llamada. El encabezado no carga un VST3 binario.

La fijación independiente utiliza un mock de componentes C++ en el proceso. Ejecutarlo con un compiler C++17 y el que incluye la raíz que contiene `pluginterfaces/`.

```sh
c++ -std=c++17 -I sdk/cpp/include -isystem "$VST3_SDK_ROOT" \
  sdk/cpp/tests/tools_vst3_discovery.cpp -o artifacts/ostf-tools-vst3-discovery
./artifacts/ostf-tools-vst3-discovery
```

El anfitrión valida y negocia el JSON descifrado por separado. La fijación nativa cubre la propiedad de referencia, la copia exitosa, la longitud inconsistente, un tamaño por encima del límite y un componente que falta el IID. También distingue una consulta fallida, el éxito con una interfaz nula, una lectura de tamaño fallido y una copia fallida. Los casos de fracaso conservan la producción del llamador y liberan cualquier referencia adquirida. Ver el [Proyecto de interrupción](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md) para el contrato de cable y los exitosos controles de plug-in reales.

Para un adaptador de plug-in, exponer `IToolDiscovery` El componente de audio `queryInterface` Uso de `discovery_iid` y la Convención de propiedad de referencia del componente. Implementación `getToolDescription` Por el regreso `writeToolDescription(stableJson, buffer, capacity, size)`. Suministrar UTF-8 JSON estable para las operaciones que el plug-in realmente implementa. El ayudante sirve los bajetas y realiza el contrato de buffer. El host negocia las operaciones declaradas por separado.

<a id="match-an-audio-boundary-to-the-tempo-saved-in-the-score"></a>
## Situar un límite de audio con el tempo guardado

Para alinear la onda con la versión guardada, pasa los bytes originales de Core a ostfElapsedSourceSampleFrames. A 480 ticks por negra, 120,1 BPM y 44 100 Hz, el primer tick dura exactamente 55125/1201 fotogramas de audio. En Rust, elapsed_sample_frames da la misma fracción. Si el editor C++ ya cambió el tempo en memoria, usa ostfElapsedSampleFrames con ese resumen para medir el valor editado.

En Core 5.4.0 o 6.0.0, indica startTick (incluido), endTick (excluido) y sampleRateHz (1–768000 Hz). Un intervalo vacío válido da 0/1. La versión preliminar de C++ comprueba todo el mapa de tempo, que comienza en el tick cero. El coeficiente decimal normalizado de cada tempo seleccionado debe caber en 128 bits sin signo y su exponente decimal debe estar entre −38 y 38. El numerador y el denominador reducidos de cada segmento y de la suma deben caber en 64 bits sin signo. Superar esos límites produce SDK.RESOURCE_LIMIT.

<a id="identify-a-recording-chosen-by-the-user"></a>
## Identificar una grabación elegida por el usuario

En un DAW en C++, el músico puede elegir la grabación que desea volver a vincular a la canción. Las dos tomas de Daybreak tienen el mismo tamaño. El SHA-256 guardado identifica la original. El SDK recibe dos instantáneas de bytes con sus límites y el ID del recurso. El DAW decide qué archivo abrir.

![Tomas de Daybreak](../../../../images/workshop/es/recording-identity.svg)

Desde la raíz del repositorio, configura los ejemplos de lectura con CMake como se describe más abajo. Usa el ejecutable generado. La segunda llamada prueba la toma alternativa y termina con SDK.STALE_ARTIFACT. Si la declaración carece de resumen, se muestra la huella medida y «No saved SHA-256».

```sh
cmake --build artifacts/cpp-host --target check_recording
artifacts/cpp-host/check_recording examples/sdk/workshop/daybreak-with-audio.ostf daybreak.preview examples/sdk/workshop/song/base.wav
artifacts/cpp-host/check_recording examples/sdk/workshop/daybreak-with-audio.ostf daybreak.preview examples/sdk/workshop/song/variation.wav
```

[check_recording.cpp](../../../../../examples/sdk/check_recording.cpp)

<a id="original-byte-storage"></a>
## Bajo el almacenamiento original

Qué incluir `ostf/byte_sequence.hpp` para un snapshot de entrada propiedad y copia de rango limitado. `ByteSequence::capture` Se hace una copia privada del vector de entrada. `copyRange` Valida las cuentas, el límite de resultado, luego el intervalo medio abierto. Inspección `ByteError::code()` para el diagnóstico SDK compartido. Utilice estas APIs en un hilo de control. La implementación de Windows `identify()` Retorna la longitud de byte y la caja inferior SHA-256 utilizando [Windows CNG](https://learn.microsoft.com/en-us/windows/seccng/creating-a-hash-with-cng). Enlace `sdk/cpp/src/byte_identity_win.cpp` con `bcrypt`. En los edificios no Windows, el lector de paquetes opcional utiliza la biblioteca del sistema OpenSSL 3 Crypto. Construye el fondo de `sdk/cpp/src/byte_identity_openssl.cpp` Y el enlace `OpenSSL::Crypto` cuando se compilan por separado. El ZIP-solo objetivo permanece independiente de esta dependencia. [OpenSSL EVP digest API](https://docs.openssl.org/3.0/man3/EVP_DigestInit/)

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/src/byte_identity_win.cpp sdk/cpp/tests/byte_identity_win.cpp -lbcrypt -o artifacts/ostf-cpp-byte-identity.exe
& (Resolve-Path artifacts/ostf-cpp-byte-identity.exe)
```

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/tests/byte_sequence.cpp -o artifacts/ostf-cpp-byte-sequence.exe
& (Resolve-Path artifacts/ostf-cpp-byte-sequence.exe)
```

<a id="ostfp-prefix-inspection"></a>
## Inspección de prefixos OSTFP

Qué incluir `ostf/ostfp_prefix.hpp` y llamar `inspectOstfpPrefix(bytes, maxByteLength)` para conservar la entrada y reconocer su principal mimípio y manifiesto de los jefes locales. El resultado tiene alcance `local-header-prefix`. La coherencia de la dirección central, Manifest JSON, CRC, controles de activos y resolución de referencia requieren el lector de paquete completo.

<a id="stored-zip32-member-inventory"></a>
## Inventario de miembros ZIP32

`inspectOstfpStoredZip` verifica los metadatos centrales y locales, los CRCs de miembros y los archivos, el número de miembros y los límites de la expansión. Devolve los bajos de entrada exactos con los caminos de miembro ordenados y las ramas de bajos. El subset es contiguamente almacenado archivos de archivo ZIP32 en orden físico con los caminos ASCII ordinarios. Deflate, ZIP64, campos adicionales, descriptores de datos y directorios requieren un lector más amplio. Manifest JSON, SHA-256 enlaces y referencias musicales están fuera de esta inspección.

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/src/ostfp_stored_zip.cpp sdk/cpp/tests/ostfp_stored_zip.cpp -o artifacts/ostf-cpp-stored-zip.exe
& (Resolve-Path artifacts/ostf-cpp-stored-zip.exe) CANDIDATE.ostfp
```

<a id="reading-and-verifying-a-selected-member"></a>
### Lectura y verificación de un miembro seleccionado

`readMember(path, maxByteLength)` devolver una snapshot propiedad para un camino de miembro exacto. `readVerifiedMember(path, expected, maxByteLength)` También verifica la longitud de byte suministrada y la caja inferior SHA-256 antes de devolver los bytes. Enlace `ostfp_member_identity.cpp` y un fondo de identidad, como `byte_identity_win.cpp` con `bcrypt` en Windows. El anfitrión proporciona la identidad esperada de la declaración manifesta pertinente.

```powershell
clang++ -std=c++17 -I sdk/cpp/include sdk/cpp/src/ostfp_stored_zip.cpp sdk/cpp/src/ostfp_member_identity.cpp sdk/cpp/src/byte_identity_win.cpp sdk/cpp/tests/ostfp_member_identity_win.cpp -lbcrypt -o artifacts/ostf-cpp-member-identity.exe
& (Resolve-Path artifacts/ostf-cpp-member-identity.exe) CANDIDATE.ostfp MEMBER_PATH BYTE_LENGTH SHA256
```

<a id="verifying-decoded-manifest-declarations"></a>
### Verificar declaraciones de manifiesto decodadas

`verifyOstfpManifestMembers` Transmite una snapshot exacta y limitada de Manifest al decodificador JSON. El decoder debe rechazar JSON malformado o ambiguo y proporcionar declaraciones al miembro local. El SDK luego verifica la versión 5.4 o candidata parando, la cubierta exacta del camino, las longitudes y SHA-256 antes de devolver los bytes de puntuación. Enlace `ostfp_manifest_members.cpp` y la identidad en el fondo. La validación completa de JSON / esquema, los medios externos, la semántica de puntuación y las referencias permanecen separados.

Tras elegir archivos locales autorizados, el anfitrión puede pasar sus copias inmutables de bytes a `preflightOstfpExternalAssets` . La vista previa verifica primero los miembros locales y compara luego los bytes suministrados con los valores SHA-256 declarados, dentro del límite total de bytes del anfitrión. El resultado incluye la identidad del archivo original, los ID opcionales sin resolver y los diagnósticos externos con su ID y puntero del manifiesto. El anfitrión elige los archivos y conserva el proyecto original. Los errores de archivo o de argumentos usan `ByteError`.

Build `inspect_ostfp_read_only` con `OSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON` y ejecute el ejemplo de transferencia OSTFP compartido con `--cpp-reader` para comparar el resultado de C++ con Python y JavaScript. Esta vista previa comprueba los recursos externos. La vinculación de recursos, la reproducción y el renderizado requieren sus propias comprobaciones. [Ejemplo compartido de transferencia](../../docs/SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

La biblioteca opcional de paquetes en C expone la misma comprobación previa a los anfitriones nativos con búferes de su propiedad. Compile e instale con `OSTF_CPP_BUILD_PACKAGE_C_ABI=ON`. En un proyecto CMake independiente, solicite el `package_c` como componente de `ostf_cpp` Y el enlace `ostf::package_c` . La ABI del paquete tiene su propia consulta de versión. [Cabecera de C](../../../../../sdk/cpp/include/ostf/package_c.h) · [Ejemplo de cliente en C](../../../../../examples/sdk/check_ostfp_package_c.c)

<a id="optional-manifest-json-decoder"></a>
### Decodificador JSON Opcional

Pasar `ostf::decodeOstfpManifestJson` Como decodificador para `verifyOstfpManifestMembers`. Construye `src/ostfp_manifest_json.cpp` con un jsoncons 1.5.0 incluye la raíz. jsoncons se obtiene por separado bajo la Licencia de Software Boost 1.0. El adaptador rechaza duplicar las claves, los comentarios, los datos de rastreamiento, UTF-8 inadecuado y la inclinación más allá de los niveles 64. Decode las reclamaciones locales de los miembros necesarias para la verificación de byte. El esquema completo y la validación de referencia musical permanecen abiertos.

El ejemplo de la lectura sólo acepta `PROJECT.ostfp DOCUMENT_PATH RESOURCE_KIND RESOURCE_ID`. imprime el SHA-256 de los bytes resueltos por `ostf::readOstfpDeclaredResource`.

Uso `ostf::readOstfpEmbeddedAsset(archive, id, maxManifestBytes, maxMemberBytes)` cuando el llamador ya conoce el ID de activos incorporados. Cuando un parser de documentos proporciona la identidad de los recursos, utiliza `ostf::readOstfpBoundResource(archive, documentPath, resourceKind, resourceId, maxManifestBytes, maxMemberBytes)`. Ambos revisan las reclamaciones de los miembros locales del Manifiesto antes de devolver un snapshot de byte independiente. Los objetivos vinculantes invalidos y las claves vinculantes duplicadas fallan en la decodificación Manifest. Una búsqueda perdida de resultados `SDK.ASSET_NOT_FOUND` después de una verificación exitosa. Uso `ostf::readOstfpDeclaredResource` con los mismos argumentos para también ver la declaración de fuente en Score, Production Session, Portable DSP o Musical Expression. El paquete fijo 5.4 también apoya los registros de música generativa y reproductividad. La búsqueda de reproductividad también verifica el gráfico de recursos del documento para los objetivos desaparecidos, las dependencias duplicadas y los ciclos. La validación semántica completa y la recuperación de activos externos permanecen abiertos. La preparación de los resultados sólo se lee y verifica el miembro de los resultados y su declaración Manifest. llamadas `ostf::verifyCandidateCompanionScorePins` para comprobar expresamente las versiones de perfil de la Sesión de Producción, Expresión Musical y DSP Portable y las pintas de puntuación, incluidos los documentos declarados y los ID de revisión y cualquier dependencia declarada de la Producción SHA-256 También verifica las formas de identidad de snapshot y puntuación 0.1.0 de la sesión preparada distribuida cerrada, el estado de puntuación, la revisión del estado 0, el documento de puntuación y los ID de revisión, SHA-256 y la longitud de byte. La Visita seleccionada debe pertenecer al llamado Plan de Desarrollo Finito en la revisión de los resultados. Si se proporciona un roster, el verificador verifica los IDs y tipos de participantes, la adhesión de autoridad y las pistas de puntuación asignadas. La reposición del evento permanece fuera de este cheque. Uso `ostf::inspectCandidatePreparedSessionRoute` para obtener el plan de final verificado con los segmentos Visit y el índice de anchor basado en cero. Un candidato sin sesión de vuelta un vacío opcional. El ejemplo leído solo acepta `--prepared-session-route` para imprimir el plan seleccionado con sus segmentos de Visit y configuraciones de partes, el ID de Visit de anchura y el índice de anchura basado en cero.

Después de construir el TypeScript SDK, ejecutar `node sdk/cpp/tests/ostfp_score_binding_fixtures.mjs artifacts` de la raíz del repositorio. Prepare la referencia bloqueada 5.4 con el comando de bootstrap en AGENTS.md. Transmite el candidato portátil de DSP OSTFP, el directorio de ficha de prueba generado y el directorio de ejemplos 5.4 preparados como los tres argumentos necesarios al executable construido en `tests/ostfp_manifest_json_win.cpp`. Los archivos generados ejercen los controles de registro de los resultados y son fiestas deliberadamente desactivadas de SDK.

<a id="windows-native-module-smoke-test"></a>
## Windows Modulo Nativo de prueba de humo

Con un compilador LLVM-MinGW C++ y la misma raíz del título, utilice PowerShell. El cargador también soporta los edificios con `NDEBUG`.

Tras compilar los dos archivos siguientes, ejecuta el cargador con `artifacts/curve-editor-fixture.vst3` y `--fixture --parameter-audio`. La sonda lee la clase de ganancia VST3 habitual con `IEditController`, actualiza el controlador y coloca el valor normalizado en la cola en el desplazamiento 0 mediante `IParameterChanges`. Cuatro muestras mono Float32 verifican el 35 %, el 25,5 % y el 35 % restaurado. Una escritura solo en el controlador y una solicitud rechazada con desplazamiento distinto de cero dejan intacta la ganancia del audio. Los hosts de propuestas de JavaScript y Python se prueban por separado.

```powershell
clang++ -std=c++17 -static -shared -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_fixture.cpp -o artifacts/curve-editor-fixture.vst3
clang++ -std=c++17 -static -municode -I sdk/cpp/include -isystem $vstSdk sdk/cpp/tests/tools_vst3_loader_win.cpp -o artifacts/ostf-tools-vst3-loader.exe
& (Resolve-Path artifacts/ostf-tools-vst3-loader.exe) (Resolve-Path artifacts/curve-editor-fixture.vst3) --fixture
```

El cargador abre el módulo de Windows directamente, llama a su fábrica y pide el IID compartido en cada componente de audio. En el modo de fijación, espera una herramienta de velocidad y un componente ordinario. Para probar otro plug-in, pasa el camino al módulo de Windows dentro de su paquete VST3 y omite `--fixture`. El cargador imprime los descriptores y el componente de audio cuenta. Exit 3 significa el descubrimiento completado sin componente elegible. Exit 4 significa que se ha producido un error en el ciclo de vida de un módulo o componente. La sonda cubre el descubrimiento de la fábrica; el escaneo del paquete DAW, la negociación de operaciones y la edición requieren pruebas separadas.

El flujo de distribución para Windows compila el mismo módulo y la misma sonda con Visual Studio. Si `pluginterfaces` está dentro de `$vstSdk`, estos comandos de CMake realizan la misma compilación que los comandos anteriores.

```powershell
cmake -S sdk/cpp -B artifacts/windows-vst3 -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON "-DOSTF_CPP_VST3_SDK_ROOT=$vstSdk"
cmake --build artifacts/windows-vst3 --config Release --target ostf_vst3_fixture_probe ostf_vst3_gain_fixture
```

El generador de Visual Studio deja `ostf_vst3_fixture_probe.exe` y `ostf_vst3_gain_fixture.vst3` en `artifacts/windows-vst3/Release`. Se pueden usar como los dos primeros argumentos binarios de la [reproducción del punto de guardado](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls).

Para pasar el descriptor de la ficha nativa a los SDK de TypeScript y Python instalados, `OSTF_VST3_PROBE` para el cargador ejecutable y `OSTF_VST3_FIXTURE` a la fijación anónima reconstruida, luego ejecutar el control de distribución. Verifica la revisión y el funcionamiento esperados y rechaza la elegibilidad cuando el anfitrión omita `edit-transaction`. [Control de Distribución](../../../../../tools/check_sdk_distribution.mjs)

El modo de fijación del cargador de Windows requiere una propuesta de velocidad con `readVelocityProposal` Después de la descubrimiento. El cheque de distribución valida los cambios devueltos, ahorra un puntuación OSTF y un proyecto OSTFP, y compara los bajos de puntuación exactos después de reabrir. El caso OSTFP también verifica el orden salvado de una utilidad y de un instrumento y los bytes de estado opacos vinculados a la utilidad. Cuando Python es suministrado, cada SDK también reabre la salida del otro. El anfitrión posee la escritura y la transacción.

Con `--class-id HEX --state FILE`, la sonda pasa hasta 65,536 bytes del archivo explicitamente suministrado al componente seleccionado `setState` A través de un solo flujo de lectura después de la iniciación. con `--capture-state FILE`, entonces ahorra hasta 65,536 bytes de `getState` en el camino solicitado. Las fuentes de verificación de distribución restauran bytes del estado explicitamente vinculado del proyecto salvado. La fijación devuelve una propuesta modificada después de la restauración y rechaza el estado incompatible. La restauración del controlador y cualquier contenedor de estado específico del proveedor permanecen responsabilidades de alojamiento.

La sonda imprime cada ID de clase de audio como 32 dígitos hexadecimal en el orden canónico del campo GUID. Pasar un ID salvado con `--class-id HEX` para instantar sólo la clase de audio correspondiente en el módulo suministrado. El caso hexadecimal se ignora. El test de distribución nativo salva los ID reportados como VST3 `pluginId` Valores y los usa después de reabrir para resolver la herramienta y la clase ordinaria. La presente Convención se aplica a la fijación de sondas. Existen los hostes específicos `pluginId` Las líneas permanecen opacas.

Para la compatibilidad con el proyecto de propuesta de escala anterior, exponer `IScaleProposal` con `scale_proposal_iid` y declarar `edit-scale` Para `harmony-range`. El invitado invitó `readScaleProposal` con la armonía del núcleo desvelado como JSON. La sonda de Windows acepta esta solicitud mediante `--scale-context FILE`. El cheque de distribución nativo realiza la propuesta de la ficha a través del SDK host, reabre el OSTFP y verifica que Undo restaura los anteriores bytes.

Para la propuesta de transporte compartida, exponer `IToolProposal` con `tool_proposal_iid`. La sonda Windows independiente toma la solicitud negociada a través de `--proposal-request FILE`. La fijación cubre una propuesta de velocidad y una extensión de prueba sobre el mismo IID. El anfitrión todavía posee la validación de carga, transacción y Undo. [Proyecto de Transporte Compartido](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#共通提案搬送の設計方針)

Para la compatibilidad con el proyecto de propuesta dividida de la nota anterior, exponer `INoteSplitProposal` con `note_split_proposal_iid` y declarar `split-notes` Para `note-selection` con `edit-transaction`. El anfitrión puede utilizar `readNoteSplitProposal` con la selección UTF-8 de la ficha compartida. La sonda de Windows recibe esta solicitud a través de `--note-split-selection FILE`. Validar la respuesta con el parser de la propuesta de nota dividida de SDK antes de hacer una edición de alojamiento. [Contrato dividido](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md#ノート分割提案)

<a id="score-overview-and-vocal-references"></a>
## Resumen de los resultados y referencias vocales

La revisión de los resultados que se lee solo verifica los documentos líricos, las frases, la unidad, la voz y las referencias de alineación. Para un rendimiento vocal, verifica el trayecto y el clip, los identificadores de notas explícitos y la alineación vocal. Las referencias de las notas de Phoneme y los objetivos de las notas de curva utilizan el conjunto explícito o, cuando se omita, las notas alineadas en ese clip. El lector verifica el horario de eventos seleccionados, los valores normalizados y los puntos de pista dentro del intervalo medio abierto de la nota de destino.

Los cheques de vuelta `SDK.UNRESOLVED_RESOURCE` por falta de referencias y `SDK.INVALID_STRUCTURE` de propiedad inadecuada o límites. La API de visión general es una proyección sólo leída. Sus espadas de corda y escala exponen IDs autorizados, ramas de puntuación y etiquetas opcionales en orden de documento. Las franjas de escala también exponen objetivos específicos, tonic y intervalos. Las espanas de corda exponen cualquier raíz autorizada, bas, intervalos y vocing. La voicing conserva plazas repetidas y distingue las velocidades ausentes de las entradas explícitas nulas. Interval y arágenes de destino conservan su orden autorizado. El campo opcional de la canción Scale informa la definición de escala de la canción escrita. Utilice ostfEffectiveKeyScale(score, tick) para derivar los intervalos canónicos de una clave inequívoca eficaz. Devolve un resultado vacío para las claves atónicas, no especificadas, desconocidas o ambiguas. Reconstruir a los consumidores contra la estructura de revisión actualizada. Conformación integral, interpretación de fonemas y síntesis de canciones permanecen fuera de su alcance.

<a id="track-direction-overview"></a>
## Track Direction y la visión general

Inspeccione un OSTFP con el CLI sólo leído para ver las declaraciones de dirección de cada pista. El ejemplo acepta un Tick de puntuación opcional para una búsqueda efectiva de escala clave.

~~~sh
./inspect_ostfp_read_only project.ostfp 960
~~~

En C++, leer `overview.tracks[i].directions`. Cada elemento tiene un ID autorizado, tipo y puntuación. Un vacío `durationTicks` Denota un punto. Una duración denota un rango medio abierto. Los campos de parámetros incluyen `playingRole`, `pitchRange`, `improvisation`, `phrasing` y `vocalFreedom`. La carga de pago del vendedor se puede conservar utilizando los bajos de puntuación originales. La lectura de una dirección deja ejecución, elección de la frase y reproducción al llamador.

<a id="deflate-zip32-members"></a>
## Miembros del ZIP32

Chamando InspectOstfpZip32 con un llamado de Deflate crudo, o compilar src/ostfp_deflate_zlib.cpp y enlazar Zlib para usar ostf::inflateOstfpWithZlib. El test de Windows utilizó Zlib 1.3.2 bajo la licencia Zlib. Los límites de los lectores declararon ampliados tamaños antes de la asignación y comprobaron ampliada identidad CRC y Manifest mientras mantienen los bajetas de archivo originales. Los descriptores de datos ZIP32 firmados y no firmados se aceptan después de las entradas no guiadas y se verifican contra el directorio central. El orden de la dirección central puede diferir del orden de los miembros físicos. Las fiestas de Windows ejercen los descriptores almacenados y un descriptor Deflate con las entradas de directorios centrales reversas. Utilice InspectOstfpZip para un disco único ZIP64 con un registro final de tamaño fijo ZIP64 y campos adicionales de tamaño/offset. Los campos adicionales generales permanecen fuera de este subset. Ofrece un OstfpUnicodePathKey para permitir los caminos de miembro UTF-8. El llamado debe verificar el repertorio de Unicode 15 y NFC y devolver la misma clave de Unicode 15 en caso completo utilizada por el lector de TypeScript. El lector C++ valida la estructura de ruta UTF-8 y relativa y conserva el nombre de búsqueda exacto. La implementación opcional de ostfp::ostfpUnicode15PathKey en src/ostfp_unicode15.cpp proporciona este llamamiento. Sus tablas generadas utilizan el repertorio y las carpetas de Unicode 15.0 compartidas, bajo UNICODE-LICENSE. Regenerarlos de la raíz del repositorio con herramientas/build_cpp_unicode_paths.py y CPython con datos Unicode 15.0 o 15.1. El test de Windows cubre la resolución de miembro ZIP64, la rechazo del locador inadecuado, los descriptores ZIP64 firmados y no firmados y una confusión de tamaño comprimido en los 32 bits superiores.

Ejecutar el test de diferencia Unicode independiente generando casos con python sdk/cpp/tests/ostfp_unicode15_vectors.py artifacts/ostfp-unicode15-vectors.txt. Compilar sdk/cpp/src/ostfp_unicode15.cpp con sdk/cpp/tests/ostfp_unicode15_vectors.cpp y pasar ese archivo generado como el único argumento ejecutable. Python 3.13.9 se utilizó para la carrera registrada.

Para los casos oficiales de adhesión a NFC, pasa el archivo de prueba Unicode 15.0.0 descargado como el segundo argumento de generador. El generador verifica su SHA-256 y utiliza las columnas oficiales de NFC para determinar si cada entrada ya es NFC. Para las entradas aceptadas, la llave esperada utiliza las carpetas pinadas y Python NFC. [Unicode 15.0.0 NormalizaciónTest.txt](https://www.unicode.org/Public/15.0.0/ucd/NormalizationTest.txt)

Para la ruta de alojamiento, identificaOstfpDeclaredVersions lee el paquete Manifest y las versiones de puntuación después de la inspección ZIP. Ejecutar el perfil y la validación de miembro después de elegir el lector.

Después de construir el SDK TypeScript, generar vectores de muestra-frame con `node sdk/cpp/tests/ostf_sample_frame_vectors.mjs artifacts/ostf-sample-frame-vectors.txt`. Pasar el archivo vector como el cuarto argumento opcional al test de Windows Manifest ejecutable. Esto compara las fracciones de C++ con la aritmética BigInt de TypeScript SDK dentro de los límites de C++ probados.

El [Exemplos de host OSTFP](../../../../../examples/sdk/inspect_ostfp_read_only.cpp) llamadas `inspectOstfpReadOnly` Con una explicación `OstfpReadOnlyLimits`. Construya con la opción CMake abajo, luego pasa un nombre de archivo OSTFP. imprime JSON sobre el éxito y un diagnóstico SDK sobre el fracaso. A `requires-host-reader` El resultado lleva versiones declaradas para que el anfitrión evalúe con su propia política de herencia.

<a id="cmake-targets"></a>
## Objetivos CMAC

Añadir `sdk/cpp` con `add_subdirectory` Y el enlace `ostf::zip` para la inspección ZIP y las claves de ruta Unicode. Configuración `OSTF_CPP_BUILD_PACKAGE_READER=ON` para el enlace `ostf::package` para los controles JSON, Deflate y SHA-256 Windows utiliza CNG. Otras plataformas requieren OpenSSL 3 Crypto. Compra Zlib a través de CMake's `FindZLIB` y punto `OSTF_CPP_JSONCONS_INCLUDE_DIR` El directorio que contiene `jsoncons/json.hpp`. Sitio `OSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON` para construir `inspect_ostfp_read_only` también .

```sh
cmake -S sdk/cpp -B artifacts/cpp-host -DOSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON -DOSTF_CPP_JSONCONS_INCLUDE_DIR=PATH_TO_JSONCONS_INCLUDE
cmake --build artifacts/cpp-host --config Release
```

El [Proyecto de fumaje consumidor](../../../../../sdk/cpp/tests/cmake_consumer/CMakeLists.txt) Verifica el límite de enlace externo-host. Configure con `-S sdk/cpp/tests/cmake_consumer` y los mismos caminos de dependencia. correr `ostf_cpp_consumer` con el camino OSTFP, la versión del paquete esperada, la versión del resultado esperada y el título de la canción esperada. Uso `host-reader` en lugar del título cuando un archivo de legado debe ser redirecionado a un lector host.

Con un entorno de Windows MSVC, también se establece `OSTF_CPP_JUCE_SOURCE_DIR` para un árbol de fuente JUCE existente y construir `--target ostfp_juce_stream`. El test acepta el camino OSTFP, la versión esperada de los resultados y el título de la canción esperada. Uso `host-reader` como el título para la ruta de herencia o un código de diagnóstico SDK para comprobar el rechazo con la restauración del cursor. JUCE y el SDK utilizan el mismo objetivo zlib en este edificio.

Para un macOS local con OpenSSL 3 disponible, el punto CMake en el prefixo de OpenSSL instalado y los jsoncons pinados incluyen directorio. Las versiones del paquete y de la puntuación y el resumen de la puntuación se reportan después de comprobar las identidades de los miembros del Manifiesto.

```sh
cmake -S sdk/cpp -B build/ostf-cpp \
  -DOSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON \
  -DOPENSSL_ROOT_DIR="$OPENSSL_ROOT_DIR" \
  -DOSTF_CPP_JSONCONS_INCLUDE_DIR="$JSONCONS_INCLUDE_DIR"
cmake --build build/ostf-cpp
./build/ostf-cpp/inspect_ostfp_read_only PROJECT.ostfp
```

<a id="use-the-installed-c-reader"></a>
### Usar el lector C++ instalado

Instale la compilación de C++ en un prefijo. En un proyecto CMake independiente, indique ese prefijo con CMAKE_PREFIX_PATH y enlace el objetivo importado del lector. El enlace requiere zlib y, fuera de Windows, OpenSSL 3 Crypto. jsoncons se usa para compilar el lector.

```sh
cmake --install artifacts/cpp-host --config Release --prefix artifacts/cpp-install
```

```cmake
find_package(ostf_cpp CONFIG REQUIRED COMPONENTS package)
target_link_libraries(my_app PRIVATE ostf::package)
```

Use el componente zip y ostf::zip para consumir únicamente el lector ZIP sin zlib ni OpenSSL. Para instalar solo el lector ZIP, configure OSTF_CPP_BUILD_PACKAGE_READER y OSTF_CPP_BUILD_READ_ONLY_EXAMPLE en OFF.

Para ejecutar el ejemplo con la biblioteca instalada, configure sdk/cpp/tests/cmake_consumer con OSTF_CPP_CONSUMER_USE_INSTALLED=ON y el mismo prefijo. Pase a ostf_cpp_consumer examples/6.0/a-path-into-the-chorus.ostfp, 2.0.0, 6.0.0 y el título «A path into the chorus».

Pasar `sdk/rust/tests/fixtures/functional-groups.ostf` como quinto argumento opcional del mismo ejecutable. Comprueba que un tick equivale exactamente a 441/10 cuadros de muestreo a 44,1 kHz y que modificar los bytes del recurso hace fallar la comprobación del SHA-256 guardado.

<a id="finite-performance-plans"></a>
### Finalizar los planes de actuación

La revisión de los resultados de la lectura solo expone los planes finitos en orden de documento y sus visitas en orden ordinario. Cada Visit lista los segmentos de fuente en orden de reproducción con los tics de inicio de fuente y rendimiento, y las configuraciones de partes en orden de documento. Las configuraciones de parte contienen el ID de seguimiento, la realización y el papel de juego opcional. Los IDs de reemplazo opcionales conservan su pedido declarado. Una lista explícitamente vacía permanece presente en la revisión C++ y el ejemplo CLI JSON.
