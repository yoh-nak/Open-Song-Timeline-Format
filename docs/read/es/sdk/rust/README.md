<a id="rust-sdk-development-preview"></a>

# Rust SDK

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/rust/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/rust/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/rust/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/rust/README.md)



<a id="ostfp-stable-reading"></a>

## Stable OSTFP reading

El contrato de fuente estable abarca la lectura limitada de OSTFP 1.4.0/Core 5.4.0 y OSTFP 2.0.0/Core 6.0.0. Cubre ZIP32 con miembros almacenados o Deflados y caminos ASCII compatibles. Edición de proyectos, reproducción de medios, ZIP64 y las interfaces restantes tienen un alcance separado.

Uso `inspect_ostfp_stored_zip` o pasar un host crudo-Deflate inflater para `inspect_ostfp_zip32`. Mantenga viva la inspección del archivo cuando se preste los bytes miembros exactos. Verificar el Puntaje con `verify_ostfp_manifest_members`, `decode_ostfp_manifest_json` y `sha256`, entonces llama `inspect_score_overview` en los bytes verificados.

[Alcance de compatibilidad](../../../../../sdk/SCOPE.json) · [SDK 1.1.27](../../../../releases/receipts/SDK-1.1.27.json)

Lee el título y las pistas de una partitura OSTF para crear un catálogo escrito en Rust.

<a id="package-c-binary-boundary"></a>

<a id="use-a-compatible-package-c-dll-from-a-rust-executable"></a>
## Usar un paquete compatible con DLL de un ejecutable en Rust

El contrato fuente Rust cubre la recompilación de una aplicación Rust. Para aplicaciones Windows x64 que necesitan cambiar un DLL OSTFP compatible mientras mantiene el ejecutable Rust fijo, utilice el paquete C ABI 1. El ejemplo independiente verifica la versión y requiere exportaciones antes de solicitar un informe de apertura revisado. [Consumo de óxido y repetición](../../examples/sdk/package-c-rust/README.md)

La puntuación estable C ABI v1 cubre el título leídos de las puntuaciones básicas independientes. Un cliente compilado puede cargar un cliente compatible Rust-built biblioteca compartida para la misma OS y arquitectura. La reutilización directa de las bibliotecas nativas de Rust en las versiones de compilador sigue dependiendo del compilador. [Compatibilidad y repetición de partituras C ABI](score-c-abi/README.md) · [Diagnóstico de compilador E0514](https://doc.rust-lang.org/error_codes/E0514.html)

<a id="use-the-crate-from-a-separate-application"></a>
## Usar el crate desde una aplicación independiente

Construya un archivo Cargo local de la raíz del repositorio. El archivo Cargo es para uso local.

```sh
cargo package --offline --locked --manifest-path sdk/rust/Cargo.toml
```

Extraiga el archivo del crate en un directorio de origen. Añada al Cargo.toml de la aplicación una dependencia por ruta a ese directorio. Contiene el código de Rust, la licencia y una partitura pequeña con dos tempos y un recurso identificado por hash para las pruebas sin conexión.

Para repetir las comprobaciones desde tu propio proyecto de Cargo, copia los archivos del paquete `tests/functional_groups.rs` y `tests/fixtures/functional-groups.ostf` en las mismas rutas relativas de ese proyecto. Ejecuta `cargo test --offline --test functional_groups` allí para comprobar las importaciones por grupo funcional, las posiciones exactas en cuadros de muestreo y la validación del recurso.

```toml
[dependencies]
ostf-sdk-development = { path = "../ostf-rust-preview" }
```

Use el [ejemplo del resumen de la canción](../../../../../sdk/rust/examples/song_summary.rs) como punto de entrada. Compile con cargo build --offline y pase un archivo Core para leer el título de la canción y los nombres de las pistas. El proyecto independiente puede leer la partitura sin los SDK de TypeScript o Python.

<a id="place-a-selection-on-the-audio-sample-grid"></a>
## Medir una selección en tramas de audio

A 44.100 Hz el primer pulso de este archivo dura 42.336 tramas y el segundo 21.168. Juntos ocupan 63.504 tramas. El primer tick abarca 441/10 tramas (44,1). El anfitrión puede conservar la fracción hasta que necesite un límite entero para la forma de onda o el búfer.

`elapsed_sample_frames(&song, start_tick, end_tick, sample_rate_hz)`

Pasa los bytes originales de Core, el tick inicial inclusivo, el tick final exclusivo y la frecuencia en Hz (1–768000). La versión preliminar de Rust lee los tempos decimales originales de Core 5.4.0 y 6.0.0. El numerador y el denominador reducidos deben caber en enteros sin signo de 64 bits. Coeficientes decimales, potencias de diez y productos intermedios se limitan a 128 bits sin signo. Se comprueba el reloj de la partitura y se usan posiciones de origen, incluso si el plan de interpretación repite el pasaje.

Una selección vacía válida da 0/1. Un intervalo invertido o una frecuencia inválida da SDK.INVALID_ARGUMENT. Un mapa desordenado o un tempo fuera de (0,1000] da SDK.INVALID_STRUCTURE. Si se superan los límites aritméticos se obtiene SDK.RESOURCE_LIMIT.

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1 44100
```

```text
441/10 frames
```

<a id="show-the-duration-of-a-selection-in-a-rust-editor"></a>
## Mostrar la duración de una selección en un editor Rust

El archivo usa 960 ticks por negra. El primer pulso a 62,5 BPM dura 0,96 segundos y el siguiente a 125 BPM dura 0,48 segundos. Al seleccionar ambos, la vista previa de Rust devuelve 1,44 segundos. El cálculo utiliza posiciones del score de origen. Las repeticiones del plan tienen posiciones de reproducción propias.

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1920
```

```text
1.440000 s
```

`elapsed_score_seconds(&score, start_tick, end_tick)`

Indica un ScoreOverview leído y los ticks de inicio y fin. El cambio de tempo en el inicio se aplica de inmediato y el del final corresponde a la siguiente selección. Un intervalo vacío dura cero. Si el intervalo tiene longitud, debe haber un tempo activo al inicio. Los intervalos invertidos, las tablas inválidas y los resultados no finitos producen un diagnóstico.

![Cada pulso ocupa 960 ticks. El primero a 62,5 BPM dura el doble que el siguiente a 125 BPM.](../../../../images/workflows/es/selection-time.svg)

[selection_time.rs](../../../../../sdk/rust/examples/selection_time.rs) · [Core](../../../../../examples/sdk/decimal-clocks.candidate.ostf)

<a id="identify-a-recording-chosen-by-the-user"></a>
## Identificar una grabación elegida por el usuario

Al volver a vincular una toma en la biblioteca, tanto la original de Daybreak como la alternativa duran 15 segundos. Elige el archivo de la canción, el ID del recurso y una grabación. La vista previa en Rust contrasta sus bytes con el SHA-256 guardado antes de que la aplicación dé la toma por disponible.

![Tomas de Daybreak](../../../../images/workshop/es/recording-identity.svg)

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example check_recording -- examples/sdk/workshop/daybreak-with-audio.ostf daybreak.preview examples/sdk/workshop/song/base.wav
```

Prueba variation.wav como archivo elegido. El ejemplo termina con SDK.STALE_ARTIFACT. Si falta el resumen en la declaración, muestra el valor medido y «No saved SHA-256». El URI se muestra como referencia. Solo se abren las dos rutas de la línea de comandos.

[check_recording.rs](../../../../../sdk/rust/examples/check_recording.rs)

<a id="list-a-song-while-its-recording-is-offline"></a>
## Incluir una canción en el catálogo sin su grabación

La vista previa de Rust lee el título y los nombres de pista del archivo de la canción. Daybreak muestra la misma lista si la grabación está ausente, si hay otra toma del mismo tamaño o si está la toma original. Una biblioteca puede mostrar la lista de inmediato. Para marcar el audio como disponible y verificado, coteja por separado la grabación seleccionada con la declaración del recurso.

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example song_summary -- examples/sdk/workshop/daybreak-with-audio.ostf
```

[Daybreak](../../../../OVERVIEW.es.md#standalone-media) · [Rust](../../../../../sdk/rust/examples/song_summary.rs) · [SHA-256](../../../../../examples/sdk/workshop/check-recording.py)

[Elige un SDK para tu aplicación y prueba los ejemplos de C++ y Rust](../../../../OVERVIEW.es.md#choose-sdk)

[Ilustración de referencia API](../reference/rust/README.md)

Esta cratera libre de dependencia proporciona el almacenamiento de bit original que los lectores y editores necesitan. Se capta una copia privada dentro de un límite de byte suministrado por el llamador y soporta copias limitadas de gama semi-abierta. Las cuentas utilizan el mismo límite y precedencia de error no negativo de integrador seguro como los SDK de TypeScript y Python.

```text
cargo test --manifest-path sdk/rust/Cargo.toml
```

`inspect_ostfp_prefix(&bytes, max_byte_length)` captura los bytes originales y identifica el almacenado `mimetype` Miembro y seguido `manifest.json` El título local. Verifica el tipo de medios de comunicación líder y informa sobre los header malformados o no apoyados.

`inspect_ostfp_stored_zip` También valida el directorio central, los header locales, los CRC y los descriptores de datos firmados o no firmados en disco único, ZIP32 sin compresión con nombres de archivo ASCII ordinarios. Uso `inspect_ostfp_zip32` con una llamada de refuerzo de host para leer los miembros comprimidos. Uso `inspect_ostfp_zip` para el diseño de disco único ZIP64 apoyado, incluidos los descriptores de datos de 64 bits. El callback recibe una capa de salida de tamaño fijo y debe reportar el éxito sólo cuando consume todas las entradas y rellenan esa capa. Estas APIs conservan el archivo y exponen las flechas de miembros limitadas e inmutables.

`verify_ostfp_manifest_members` Recoge un estricto decoder JSON y SHA-256 callback. Pasar por el SDK `decode_ostfp_manifest_json` y `sha256` para las implementaciones combinadas. El decodificador rechaza las claves duplicadas, UTF-8 y los datos de rastreamiento, captura la inclinación a 64, y acepta tokens integrales no negativos plausibles para las longitudes de byte declaradas. El verificador verifica la pareja de versiones de candidatos 5.4 o 6.0, las declaraciones locales, las longitudes y los hashes, y luego devolve los bytes de puntuación exactos. La resolución de referencia musical y la validación de formato completo permanecen abiertos. [FIPS 180-4](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)

Uso `validation::preflight_ostfp_external_assets` cuando el anfitrión haya seleccionado los recursos externos y capturado sus bytes. Pase la inspección ZIP, una vista de los ID y bytes, y los límites del manifiesto, de cada miembro y del total de recursos. El resultado incluye la identidad del archivo original, diagnósticos estructurados e ID opcionales que faltan. El anfitrión comprueba la identidad antes de resolver vínculos u ofrecer reproducción.

El `check_ostfp_external_assets` lee ZIP sin comprimir y puede participar en la prueba de transferencia con `--rust-reader`. Las aplicaciones pueden preparar la inspección de ZIP Deflate con la función de retorno existente del anfitrión. [Ejemplo compartido de transferencia](../../docs/SDK_ADOPTION.md#open-a-project-with-authorized-external-bytes)

Uso `inspect_ostfp_manifest_bindings` para la búsqueda de activos locales verificados por ID o por la trampa exacta del camino de documento, tipo de recurso y ID de recurso. llamadas `declared_resource` También para comprobar la declaración referida dentro de la Sesión de Producción, DSP Portable, Expresión Musical, o los perfiles 5.4 Generación y Reproducibilidad antes de devolver los bajos de activos. El gráfico de dependencia de la reproductividad 5.4 se verifica para los IDs desaparecidos, lados duplicados y ciclos. Esta búsqueda verifica un activo vinculado. Los semánticos de documentos completos permanecen abiertos.

Para el candidato OSTFP 2.0.0, el lector vinculante verifica la unicidad del papel de compañero, las parejas de familia/versión y la propiedad vinculante. llamadas `verify_candidate_companion_score_pins` para comprobar los pinos de puntuación y cualquier pino de Sesión de Producción en la Sesión de Producción, Expresión y DSP Portable candidato. Para estos compañeros, el perfil y la versión del documento deben corresponder al Manifiesto, y el pin de puntuación debe declarar `6.0.0` y coincide con la digestión de los goles. Cualquier digestión de dependencia de la producción se verifica contra los bytes miembros de la producción completos. Para la Sesión Distribuida Preparada, verifica la identidad de los puntuaciones, la orden de visita final y las ramas de fuente, los límites de puntuación cumulativos, y el roster participante opcional y las pistas de los puntuaciones asignadas. Uso `candidate_prepared_route` para obtener las visitas verificadas en orden de rendimiento y el índice de ancho de snapshot. Cada Visit informa la posición de fuente, la posición de rendimiento y la duración en las fichas de puntuación. Chamate candidate_prepared_route_details para la misma ruta más todos los intervalos de fuente por Visit, en orden de reproducción. llamadas `verify_candidate_package_evidence` para comprobar la evidencia del candidato sujeto contra el Manifiesto con los descriptores de la evidencia omitidos. Los valores decimales se comparan sin rotación binaria. Para valores no cero cuyo exponente normalizado supera el alcance de 64 bits firmado, la combinación requiere tokens de número idéntico. llamadas `verify_all_resource_declarations` para comprobar cada Manifiesto explícito vinculante contra su documento de posesión. llamadas `reproducibility_resources` para la raíz y sus transitivas incorporadas 5.4 dependencias en el orden de declaración profunda-primera. Cada ID de la fuente aparece una vez. Los vínculos de dependencia perdidos o equivocados fallan en la búsqueda.

Para realizar las fiestas compartidas, se `OSTF_TEST_STORED_ZIP` al archivo candidato sin compresión que resulta de migrar el archivo 5.4 `04-portable-dsp.ostfp` primero al borrador y después a la versión candidata. Indique `OSTF_TEST_DESCRIPTOR_DIR` El directorio preparado por `sdk/cpp/tests/ostfp_score_binding_fixtures.mjs`, `OSTF_TEST_BASELINE_EXAMPLES` al directorio de ejemplos 5.4 extraído y `OSTF_TEST_SDK_CANDIDATE` al caso de sesión preparada descrito más abajo. La prueba de Deflate usa Node como entorno anfitrión. Ejecute `cargo test --offline --manifest-path sdk/rust/Cargo.toml -- --ignored`. El trabajo de CI native-candidate prepara estas entradas. Para las comprobaciones de Windows se usaron Rust 1.85.1 y el enlazador de MSVC.

Después de construir el TypeScript SDK, ejecutar `node sdk/rust/tests/candidate_interop_fixture.mjs output.ostfp` de la raíz del repositorio. Sitio `OSTF_TEST_SDK_CANDIDATE` En ese camino y corriendo el ignorado `reads_typescript_prepared_session_and_evidence` El test de Rust. Mantenga todos los archivos de prueba de compañeros generados junto al candidato. El snapshot sin un roster debe resolverse en la misma ruta que el snapshot con un roster explícito. El test verifica la integridad de los miembros en cada archivo y verifica que la validación del compañero rechaza una revisión de la expresión de acero, una dependencia de producción incorrecta y una versión de perfil de la DSP portátil de acero.
`inspect_score_overview` Lea el título, la pista de melodía y las referencias de documento lírico primario, PPQ, los eventos de ritmo y medición, las secciones, la duración opcional y el origen de la barra, las pistas, los nombres de clip, el estado y los espanos activados, y notas de previstas con los IDs de slot de sonido o resueltos, la velocidad y el estado activado desde un 5.4 limitado o el resultado del candidato 6.0. Uso `score_overview` En los enlaces de paquete verificados también verifique la versión del Manifest Score.
La revisión verifica los enlaces líricos entre documentos, frases, unidades, alineaciones y voces, incluyendo notas y rastreos de propiedad cuando un alineación llama una voz.
Los controles de rendimiento vocal cubren la propiedad de Voice/Track y listas de notas locales explícitas, incluyendo la cobertura requerida de Notas alineadas local.
La curva vocal y los controles de eventos incluyen los objetivos de nota de voz y la propiedad de documentos de unidad fonémica. La revisión también verifica la orden de fonema de un mismo toque, los límites de eventos, la orden de punto de curva y las puertas de nota de la pista. El rendimiento permanece fuera de este cheque.
La revisión expresa las declaraciones de Special Tracks 1.0, Vocal y Chorus en orden de autor. La adhesión al Coro se resuelve a las declaraciones vocales y conserva el orden de miembro.
También se comparan las ID de tracción especial con declaraciones centrales fuera de la revisión general. Los cheques vocales incluyen interpolación de la curva, unidades y ramas de valor.
La inspección de la clave de puntuación conserva el modo de tonal y el movimiento, y distingue las claves atónicas y no especificadas.

Uso `inspect_score_performance_plan_route` con un puntuación independiente limitado y un ID de plan explícito para inspeccionar su horario final de Visit sin una sesión preparada. El resultado proporciona la realización por defecto, todos los segmentos proyectados y las partes de tracción autorizadas, incluyendo su función de juego opcional y los ID de dirección de reemplazo. El lector verifica la propiedad y la intersección del mismo tracto con los intervalos de fuente de Visit. Para un paquete, llame score_performance_plan_route en OstfpVerifiedBindings para consultar la misma ruta directamente y ver la versión Score contra el Manifiesto. Playback permanece fuera de esta API.
