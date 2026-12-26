<a id="ostf-sdkの機能別公開api設計"></a>
# Arquitectura funcional de API del SDK de OSTF

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/API_ARCHITECTURE.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/API_ARCHITECTURE.ja.md) [![Español](../../../images/nav/lang-es.svg)](API_ARCHITECTURE.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/API_ARCHITECTURE.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../sdk/API_ARCHITECTURE.ja.md)



Propuesta para el SDK 1.0. El primer paso enlaza cada grupo a declaraciones públicas y ejemplos existentes. La estabilización se aplica a una combinación de lenguaje, operación, edición de entrada y entorno.

La prueba de distribución importa Core, Conversion, Rendering, Audio Analysis, Plugin, Tools, Validation y Generation desde los paquetes npm y wheel instalados. Comprueba que cada símbolo exportado en ejecución coincide con el de la raíz. Audio Processing utiliza las interfaces independientes de Portable DSP en C++ y C ABI y se verifica por separado.

<a id="現在の入口と10の候補"></a>
## Puntos de entrada actuales y candidatos a 1.0

| Grupo | Puntos de entrada y alcance actuales | Plan de estabilidad | Candidatos futuros |
| --- | --- | --- | --- |
| [Core](reference/python/archive.md#open_project) | `openProject` / `open_project`, lectura acotada de notas, eventos MIDI, letras y Visits finitas, y edición acotada | Conservación de bytes, lectura Core, Lite y OSTFP, ID y ticks estables, y edición verificada | Más documentos y operaciones de edición |
| [Conversion](API_REFERENCE.md#core-to-lite-result) | Conversión de Lite, migración de 5.4 a 6.0 e importación limitada del tempo inicial y las repeticiones de MusicXML | Conversión de Lite, migración entre versiones y diagnósticos, tempo inicial e importación de repeticiones en Python | Archivos MIDI bidireccionales, conversión general de MusicXML, exportación SVP y DAWproject |
| [Rendering](reference/python/audio.md#render_portable_dsp_serial) | `renderPortableDspSerial` / `render_portable_dsp_serial` renderiza a PCM los grafos compatibles. Hay ejemplos WAV. | Contratos verificados de grafos, PCM y CLI | Partituras PDF e imágenes, renderizado y exportación de canciones completas |
| [Análisis de audio](../../../../examples/sdk/pcm-depth/compare.py) | Comparación PCM y comprobación de fotogramas e integridad WAV | Métricas y diagnósticos PCM | Estimación de altura, notas, acordes y ritmo, y características de pistas separadas |
| [Procesamiento de audio](portable-dsp/README.md) | Portable DSP independiente en C++ y ABI de C, con ganancia, filtros y dinámica | Buffers, unidades, duración de identificadores y compatibilidad del procesamiento medido | Estiramiento temporal, procesamiento tonal y separación de pistas |
| [Plugin](reference/python/tools.md#parse_draft_tool_parameter_catalog) | `parseDraftToolParameterCatalog` / `parse_draft_tool_parameter_catalog`. Los hosts de referencia comprueban el control de parámetros y el guardado de estado de VST3, CLAP y AUv3. | Conserve las API actuales. Estabilice cada formato con pruebas de hosts independientes. | Carga y restauración de estado unificadas, y compatibilidad con plug-ins externos AUv3. AAX queda fuera del alcance. |
| [Tools](../examples/sdk/tools-editing/README.md) | Negociación, comprobación de destino y revisión, propuesta, aplicación, deshacer, sincronización y mezcla por lotes preliminar | Conserve los contratos de edición. Estabilice cada capacidad de sincronización y operación con pruebas independientes. | Más operaciones y capacidades de host estandarizadas |
| [Validation](reference/python/archive.md#validate_ostfp) | `validateOstfp` / `validate_ostfp`, comprobaciones de referencias y estructura de Core,`describeCapabilities` / `describe_capabilities` | Códigos, ubicaciones y alcance comprobado y pendiente | Más formatos y comprobación semántica de reglas de conversión |
| [Generación](reference/python/generation.md#generate_harmony) | Candidatos locales de armonía, melodía, bajo, ritmo y frase, con contratos de proveedor externo | Límite entre candidato y adopción y contratos de proveedor verificados | Más restricciones, materiales y entradas de análisis |

El SDK 0.13.0 de TypeScript tiene una entrada raíz, subrutas por función y una subruta para SQLite. Python tiene `ostf_sdk.__all__` y módulos por función. Las declaraciones de capacidades indican las operaciones y los límites. Los SDK de formatos de Rust y C++ están en vista previa. Sus funciones públicas y cabeceras ofrecen las operaciones de lectura e inspección admitidas. La ABI C de Portable DSP publica operaciones de DSP y tiene su propia versión. Las versiones del SDK, la especificación OSTF y la ABI se gestionan por separado. [Indicadores de API](PUBLIC_API_INDEX.md) · [Régimen de respuesta](../../../../sdk/SCOPE.json) · [Rust](rust/README.md) · [C++](cpp/README.md) · [ABI de C de Portable DSP](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [SDK 0.13.0](../docs/releases/SDK-0.13.0.md) · [Publicado el registro.](../../../releases/receipts/SDK-0.13.0.json)

La tabla de alcance indica las entradas y las API públicas de las nueve operaciones candidatas por lenguaje. Para un candidato a 1.0 se verifican los paquetes construidos desde su commit para cada operación y entorno de ejecución. [Operaciones candidatas a estabilidad en el SDK 1.0](../docs/SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope) · [SGD alcanza](../../../../sdk/SCOPE.json)

El SDK publicado 0.15.0 superó las pruebas de nueve operaciones candidatas en Windows, Ubuntu y macOS con Node.js 22.0.0 y Python 3.11.0. Portable DSP C ABI 1 expuso 66 funciones y 37 identificadores en cada plataforma. El almacenamiento SQLite opcional requiere Node.js 22.13 o posterior en la rama 22.x con node:sqlite disponible. [Informe de verificación publicado](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.15.0/SDK-0.15.0-verification.json)

Los lectores de C++ y Rust y las integraciones de OSTF Tools y complementos siguen en vista previa. El ABI de C de Portable DSP se comprueba por sistema operativo, compilación de biblioteca y revisión de ABI, de forma independiente del SDK de documentos OSTF.

<a id="sdk-1-0-evidence"></a>

<a id="安定化候補の検証記録"></a>
## Pruebas de los candidatos a estabilización

El commit de publicación del SDK 0.13.0 superó la verificación de distribución en Windows, Ubuntu y macOS, incluida la comprobación de ofertas y capacidades del Implementation Profile. La importación del tempo inicial de MusicXML describe sus entradas y operaciones admitidas en una oferta separada. Los resultados de la tabla sirven de referencia para comparar un candidato 1.0. [Publicado el registro.](../../../releases/receipts/SDK-0.13.0.json)

| Grupo | Alcance comprobado | Comprobaciones pendientes |
| --- | --- | --- |
| Core | Lectura y conservación de los bytes originales de 5.4 y 6.0. Lectura de notas, letras, eventos MIDI y visitas finitas. Ambos SDK instalados también verificaron la conversión de Source Tick a fotogramas. | El SDK 0.13.0 pasó la verificación de distribución en tres entornos desde el mismo commit. Verifique el candidato 1.0 en su propio commit. Pruebe por separado la lectura y el guardado en DAW. |
| Conversion | Se verificaron la conversión de Lite y la migración de 5.4 a 6.0 con recursos multimedia. Los resultados del tempo inicial y las repeticiones de MusicXML coincidieron en los tres entornos de distribución y en las versiones mínimas compatibles en Windows. | Comparar la reproducción y el guardado de tempo y repeticiones MusicXML dentro del alcance de la implementación de referencia. |
| Rendering | Se compararon la salida PCM y los diagnósticos de entrada inválida en grafos DSP en serie compatibles. | Especificar la edición del grafo, el formato PCM y la tolerancia para cada entorno de ejecución. |
| Análisis de audio | Se comprobaron fotogramas y errores en comparaciones PCM16 y PCM24. | Comprobar las entradas PCM compatibles y las condiciones de rechazo en cada entorno. |
| Procesamiento de audio | Un programa consumidor independiente procesó WAV mediante la ABI de C de Portable DSP. Un ejecutable de C comprobó la compatibilidad entre las DLL de SDK 0.12.0 y 0.13.0 en Windows x64. | Cargar la biblioteca instalada en cada sistema objetivo y comprobar la salida PCM y la compatibilidad de ABI. |
| Plugin | Los hosts de referencia comprobaron la persistencia de estado de VST3 y CLAP, y operaciones admitidas de AUv3. | Usar un host independiente para comprobar el descubrimiento de instancias, los cambios de parámetros y la reapertura. |
| Tools | El paquete npm y el wheel publicados permitieron comprobar 11 etapas de Project Sync y siete archivos OSTFP en Windows con el anfitrión de referencia y el módulo de prueba VST3 nativo. | Ejecutar las mismas operaciones en un DAW independiente y comprobar pantalla, guardado, deshacer y notificaciones a otras herramientas. |
| Validation | La CLI instalada comprobó las versiones y las referencias de Core y OSTFP y detectó discrepancias de resumen. | Relacionar los esquemas candidatos con las verificaciones del SDK y comprobar los códigos de rechazo y las ubicaciones de entrada. |
| Generación | La generación local de armonía, frases y otros candidatos se ejecutó en instalaciones aisladas. | Comprobar los compases admitidos, las restricciones y la adopción del candidato. Verificar por separado cada conexión a un proveedor externo. |

Utilice los registros de cada DAW independiente para comprobar guardado, reapertura y deshacer, aunque los paquetes SDK declaren capacidades iguales. [Instrucciones de verificación de distribución](../docs/RELEASE_POLICY.ja.md) · [Instrucciones de verificación en un DAW independiente](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision) · [Título de SDK](../docs/SDK_COVERAGE_PLAN.md)

El SDK 0.13.0 incluye la importación acotada del tempo inicial de MusicXML, la importación de repeticiones en Python y los informes de conversión Lite. Implementation Profile anuncia la importación del tempo inicial de MusicXML. La importación de repeticiones se puede invocar a través de la API pública de Python. La tabla de alcance registra la primera versión y las operaciones MusicXML con identificador de función. [SGD alcanza](../../../../sdk/SCOPE.json)

<a id="released-api-compatibility"></a>

<a id="正式配布の公開名を照合する"></a>
### Comparar los nombres públicos con los paquetes publicados

Verificar el archivo npm y el wheel publicados con las sumas SHA-256 del registro de lanzamiento y compararlos con las instalaciones aisladas del candidato. Para el SDK 0.12.0 se comprueban las entradas raíz y SQLite de npm, los nombres de JavaScript en ejecución, las declaraciones de TypeScript y los nombres públicos de Python. El informe JSON registra las entradas y los nombres añadidos. Las pruebas por operación cubren las firmas, el comportamiento y los entornos compatibles. [Registro de distribución del SDK 0.12.0](../../../releases/receipts/SDK-0.12.0.json)

La comprobación de Python compara el orden posicional, los nombres de los argumentos por palabra clave, los tipos de parámetros y si pueden omitirse. También compara los valores y tipos predeterminados numéricos, de texto, booleanos, de bytes y None, incluidas las tuplas que contienen esos valores. El informe JSON registra los recuentos y los argumentos que requieren otra comprobación. Las pruebas por operación verifican las anotaciones de tipo y el comportamiento.

La comparación de las clases públicas de Python incluye los métodos públicos implementados por el SDK. Se comprueba la distinción entre métodos de instancia, de clase y estáticos, y los argumentos que aporta el consumidor. Las propiedades y los operadores tienen contratos propios.

Para Comp de audio en vivo, se comprueba que ambas versiones usan el marcador de omisión del SDK como valor predeterminado. La prueba de selección ponderada ejecuta tanto la recuperación del Comp guardado al omitir el valor como el rechazo de un None explícito.

Se comprueba el mismo código TypeScript en modo estricto con la entrada raíz de npm de la versión publicada y de la candidata. El código abre un archivo Core independiente y un proyecto OSTFP, y empaqueta el archivo Core como OSTFP. La ejecución verifica que las tres rutas devuelven la misma nota y que el archivo empaquetado conserva los bytes originales.

Además de los nombres públicos y ejemplos de TypeScript, la comprobación compara los archivos de declaraciones del paquete npm con la versión publicada. Normaliza los finales de línea y registra las rutas de los archivos modificados, eliminados y añadidos en el informe. Las diferencias se examinan durante la revisión de compatibilidad.

Para los cambios de TypeScript, consulta el inventario de archivos de declaraciones y los nombres modificados con sus valores SHA-256 anterior y posterior por punto de entrada. Revisa los cambios indirectos de los tipos referenciados mediante las diferencias de archivos y la comprobación de tipos en consumidores.

Para las versiones que incluyen las entradas agrupadas incorporadas en SDK 0.13.0, el mismo consumidor TypeScript importa Core, Conversion, Tools y Validation en ambas instalaciones. Recibe mediante Project Sync un Score con el tempo inicial de MusicXML, lo empaqueta como OSTFP y valida su contenido.

Para un OSTFP con un archivo Core 5.4, se comprueba el alcance de la edición, se cambia la velocidad de una nota y se vuelve a abrir el archivo comprimido. Se verifica que el original se conserve y que solo cambie el valor seleccionado. También se comprueba que se rechacen las solicitudes que usen la identidad original del archivo o esperen la velocidad original.

La prueba de SQLite guarda un OSTFP editado con una versión, cierra la conexión y lo vuelve a abrir con la otra. Verifica los comprobantes de guardado, el rechazo de escrituras con revisiones obsoletas y la restauración exacta de los bytes en ambos sentidos entre la versión publicada y la candidata. Requiere una versión de Node.js con node:sqlite disponible.

La comparación entre la versión publicada y la candidata incluye guardar con npm y leer con el wheel, y también la dirección inversa. Python abre SQLite en un proceso separado, por lo que se verifican los bytes y los comprobantes que quedaron en disco.

Para simular la pérdida de la respuesta, el proceso de escritura termina justo después de que SQLite confirme el guardado. Otro proceso busca el comprobante con el identificador de operación, la revisión y la identidad de los bytes conservados antes del guardado. La repetición devuelve la revisión guardada original.

```text
node tools/check_sdk_release_api.mjs TYPESCRIPT_JS PYTHON RELEASE_RECEIPT ASSETS INSTALLED_NPM_PACKAGE INSTALLED_PYTHON_SITE [RELEASED_INSTALLED_NPM_PACKAGE [CANDIDATE_DISTRIBUTION_DIRECTORY]]
```

Instale el paquete npm del SDK 0.13.0 con sus dependencias e indique la ruta del paquete publicado instalado como último argumento. La comprobación coteja los archivos instalados del SDK con el archivo publicado. Compara los nombres públicos y las firmas de llamada de los módulos de Python del wheel publicado y comprueba las entradas agrupadas de JavaScript y TypeScript.

El trabajo de distribución de Ubuntu coteja el paquete npm y el wheel publicados del SDK 0.15.0 con los hashes registrados antes de compararlos con las instalaciones aisladas del candidato. Conserva el resultado en el archivo de evidencia de distribución `released-api-compatibility.json` .

Los informes con una referencia a partir del SDK 0.13 comprueban los nombres públicos en los ocho puntos de entrada, las firmas de Python por grupo y los recuentos de declaraciones TypeScript y rutas modificadas.

Para cambiar una declaración o forma de llamada candidata, registra el ID de operación, el idioma, el nombre exportado y ambos hashes SHA-256 en `reviewedChanges` . Cada registro incluye la justificación de compatibilidad en `reason` y la referencia de verificación en `evidence` . La comprobación rechaza cambios sin revisar y registros duplicados o que no coincidan. También se comprueban los nombres públicos, la compatibilidad de llamadas en Python y el comportamiento de los consumidores. [SGD alcanza](../../../../sdk/SCOPE.json)

Para evaluar una API de TypeScript ausente en la versión base, añade su nombre para la operación en `introducedTypeScript` La comprobación de distribución verifica la incorporación desde la versión base tanto en la raíz pública como en la entrada funcional. Ambos puntos deben mostrar el mismo SHA-256 de la declaración candidata. [SGD alcanza](../../../../sdk/SCOPE.json)

El informe de compatibilidad TypeScript distingue los cambios en una declaración de los cambios en los tipos distribuidos a los que hace referencia. Restringir el compás de una melodía afecta a la función que usa el tipo directamente y a otras, como la generación de frases, que lo referencian mediante otro tipo de datos musicales.

Por cada operación candidata, el informe registra las huellas de las declaraciones TypeScript públicas y de los nombres, tipos de parámetro y valores predeterminados de Python. Comprueba el mismo contrato en el punto de entrada raíz y funcional e identifica las operaciones y nombres modificados. Los cambios de tipo se evalúan con las diferencias y los ejemplos de uso.

Al indicar el directorio de distribución del candidato, se cotejan los archivos instalados con el paquete npm y el wheel y se registran el commit candidato y ambos hashes SHA-256. La agregación rechaza informes de compatibilidad que no corresponden con la evidencia del candidato.

El lector de TypeScript devuelve `OpenedOstfp` que se puede pasar como `OstfpInspection` . Use el tipo inferido del resultado para inspeccionar fotogramas de audio o cadenas laterales. El constructor de Python conserva los argumentos posicionales existentes.

<a id="installed-functional-api-groups"></a>

<a id="機能別入口の配布検査"></a>
### Comprobar los puntos de entrada instalados

En los paquetes instalados de JavaScript y Python, la prueba comprueba que los nombres públicos de cada grupo apuntan a los mismos objetos que la raíz del paquete. En TypeScript, comprueba que las declaraciones públicas, incluidas las exportaciones de solo tipo, apuntan a las mismas declaraciones que la raíz.

Para cada grupo de API de Python, la prueba lee `__all__` del wheel y del código fuente. Informa de los nombres del código fuente que faltan y de los que solo están en el wheel. La comparación con la versión 0.12.0 de Python abarca la API raíz. Los grupos se incorporaron después.

Para TypeScript, la prueba también coteja los nombres públicos de cada grupo en el código fuente y en el paquete. Informa de las exportaciones de solo tipo que faltan y que no tienen una referencia en tiempo de ejecución.

La prueba de JavaScript importa cada punto de entrada del paquete instalado. Coteja los nombres que el módulo fuente publica en tiempo de ejecución e informa de los que faltan aunque sigan en las declaraciones de tipos.

```text
node tools/check_installed_sdk_api_groups.mjs TYPESCRIPT_BIN_TSC PYTHON NPM_CONSUMER PYTHON_SITE
```

<a id="責務と依存関係"></a>
## Responsabilidades y dependencias

```mermaid
flowchart TD
    Apps["DAW / external apps / AI adapters"] --> Tools
    Apps --> Conversion
    Apps --> Rendering
    Apps --> Analysis["Audio Analysis"]
    Apps --> Generation
    Tools --> Plugin
    Tools --> Validation
    Conversion --> Validation
    Generation --> Validation
    Rendering --> Validation
    Validation --> Core
    Plugin --> Core
    Rendering --> DSP["Audio Processing / Portable DSP"]
    Analysis --> Audio["Shared PCM buffer contract"]
    DSP --> Audio
```

Core define los datos musicales, el tiempo, los ID y la identidad de bytes. Los tipos PCM se comparten en un límite independiente para que las aplicaciones sin documentos OSTF puedan usar Portable DSP. Conversion traduce formatos y Validation comprueba el destino y el alcance. Rendering genera la salida a partir de partituras o grafos validados. Plugin accede a dispositivos mediante el host. Tools comprueba intención, destino, permisos y revisión antes de solicitar un cambio. El host confirma, guarda y deshace.

<a id="共通の呼び出し契約"></a>
## Contratos comunes de llamada

| Objetos | Recomendación |
| --- | --- |
| Nombres | Los nombres identifican operación y destino. Use camelCase en TypeScript y snake_case en Python y Rust. La ABI de C usa prefijos de área y símbolos fijos. Los nombres existentes siguen disponibles. |
| Datos | Separe los bytes OSTF de los datos interpretados e indique reloj y unidad de cada posición. PCM declara frecuencia, canales, fotogramas y disposición. La aplicación gestiona red y archivos. |
| Diagnóstico | Mantenga `SdkError` y sus códigos estables. Los contratos nuevos devuelven gravedad, ID o ruta, ubicación y motivo. La IA utiliza capacidades y códigos para elegir acciones. |
| Ejecución síncrona y asíncrona | Mantenga llamadas síncronas breves en memoria. Introduzca tareas largas de conversión, renderizado o análisis cuando sea necesario. Indique etapa y progreso medible, con un total opcional. |
| Cancelación | Las tareas comprueban la cancelación entre etapas. Si se cancela antes de confirmar, no se guarda. Tras confirmar, devuelva el resultado guardado. Mantenga esperas y notificaciones fuera del procesamiento en tiempo real. |
| compatibilidad | Separe las versiones del SDK, documentos, contratos de adaptador y ABI de C. Exponga los límites y negocie explícitamente las capacidades adicionales. |
| Rust y ABI de C | Mantenga la API de Rust tipada y segura. Incorpore FFI en un límite separado cuando haga falta un envoltorio DSP. Use valores de ancho fijo, buffers con tamaño, identificadores opacos y funciones explícitas de destrucción en la ABI de C. Reserve las estructuras internas a Rust o C++. |

En los nuevos contratos asíncronos, el anfitrión recibe el progreso y controla la cancelación. Las llamadas de progreso se ejecutan fuera del hilo de procesamiento. Las operaciones con resultados parciales indican el intervalo válido de salida. Las API síncronas, las promesas y los códigos de error existentes conservan su forma de uso.

Los trabajos largos futuros indican si fueron aceptados, están en ejecución, terminaron, fallaron o se cancelaron. El progreso indica fase, cantidad o fotogramas procesados y unidad, con total opcional. Comprobar la cancelación solicitada antes de cerrar la salida. La aplicación o persistencia requiere una acción explícita del llamante. Rust devuelve resultados y diagnósticos tipados. Seleccionar cada operación de la ABI C y verificar rangos, propiedad, liberación y requisitos de hilos.

<a id="core-entry-points"></a>

<a id="coreの機能別入口"></a>
### Puntos de entrada de Core

| Lenguaje | Ruta de importación |
| --- | --- |
| Título / JavaScript | `ostf-sdk-development/core` |
| Python | `ostf_sdk.core` |

| Objetivo | Entrada y operación compatibles |
| --- | --- |
| Abrir un Score o proyecto | Lee las ediciones Core y OSTFP 5.4 y 6.0. |
| Empaquetar un Score independiente | Guarda los bytes originales de Core y crea el Manifest correspondiente. |
| Leer los bytes originales de un documento empaquetado | Comprueba la ruta y el SHA-256 declarados en el Manifest. |
| Leer notas, eventos MIDI, letras y fonemas en un intervalo | Use Source Ticks en Core 6.0. El intervalo de notas de una Visit finita usa Performance Ticks. |
| Obtener posiciones de fotogramas de audio | Indique Source Ticks de Core 5.4 o 6.0 y la frecuencia de muestreo. |

Los puntos de entrada llaman a las mismas funciones que la raíz del paquete. Establezca límites separados para leer el paquete y cada intervalo del Score. [Ejemplo de lectura de notas de un proyecto](API_REFERENCE.md#core-group-first-note)

<a id="conversion-entry-points"></a>

<a id="conversionの機能別入口"></a>
### Puntos de entrada de Conversion

La compilación de desarrollo ofrece las conversiones existentes de Lite, Core y OSTFP mediante las rutas de importación siguientes. Las importaciones de raíz y por función apuntan a las mismas declaraciones públicas.

| Lenguaje | Ruta de importación |
| --- | --- |
| Título / JavaScript | `ostf-sdk-development/conversion` |
| Python | `ostf_sdk.conversion` |

| operaciones | Título / JavaScript | Python |
| --- | --- | --- |
| Convertir Lite a Core | `convertLiteToCore` | `convert_lite_to_core` |
| Convertir Core a Lite en modo estricto | `convertCoreToLite` | `convert_core_to_lite` |
| Convertir OSTFP a Lite en modo estricto | `convertOstfpToLite` | `convert_ostfp_to_lite` |
| Convertir Core a Lite y recibir un resultado | `convertCoreToLiteResult` | `convert_core_to_lite_result` |
| Convertir OSTFP a Lite y recibir un resultado | `convertOstfpToLiteResult` | `convert_ostfp_to_lite_result` |
| Extraer el score de OSTFP y revisar los miembros omitidos y los recursos externos sin resolver | `projectOstfpToScore` | `project_ostfp_to_score` |
| Consultar el tempo inicial de MusicXML 4.0 y preparar un candidato para un score Core existente | `previewMusicXmlInitialTempo` / `stageMusicXmlInitialTempo` | `preview_musicxml_initial_tempo` / `stage_musicxml_initial_tempo` |
| Importar a Core independiente una repetición de MusicXML mediante un mapa de compases | — | `preview_musicxml_repeat` / `stage_musicxml_repeat` |
| Importar una repetición de MusicXML en OSTFP | — | `preview_musicxml_ostfp_repeat` / `stage_musicxml_ostfp_repeat` |
| Migrar Core 5.4 independiente a 6.0 y conservar las grabaciones | `migrateCoreWithSuppliedResources` | `migrate_core_with_supplied_resources` |

La extracción devuelve los bytes exactos del score Core e informa por separado del OSTFP original, las rutas de los miembros omitidos y los identificadores de recursos externos sin resolver. Un DAW puede mostrar los recursos incluidos antes de guardar el candidato como score independiente. [El contrato de API](API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Ejemplo en JavaScript](../../../../examples/sdk/inspect_ostfp.mjs) · [Exemplos de Python](../../../../examples/sdk/inspect_ostfp.py)

<a id="conversionresultの実装と拡張案"></a>
### Implementación de ConversionResult y extensiones propuestas

| Implementación de la conversión Lite | Significado |
| --- | --- |
| `status: complete` | Conversión completa. |
| `status: partial` | Conversión con omisiones autorizadas. |
| `status: rejected` | Rechazo estructural. |
| `report` | Identidades de entrada y salida, alcance y ubicaciones de pérdidas o rechazos. |
| `candidate` | Bytes de salida de una conversión completa o parcial. |

Los argumentos o entradas inválidos y los límites superados siguen el contrato de errores del SDK. [Ejemplo de Core](API_REFERENCE.md#core-to-lite-result) · [Ejemplo de OSTFP](API_REFERENCE.md#ostfp-to-lite-result)

Al ampliar el contrato a otros formatos o trabajos, considerar la siguiente estructura. La implementación de Lite lee los campos existentes dentro del informe.

| Objetos | Significado |
| --- | --- |
| `status` | `complete`、`partial`、`rejected`, y para tareas cancelables, `cancelled`。 |
| `source` / `target` | Formato, edición y perfil. Si se reciben bytes de origen, registre tamaño y SHA-256. |
| `candidate` | Candidato para validar. Se omite tras el rechazo o la cancelación. |
| `diagnostics[]` | Código, gravedad, ubicación de origen y destino y motivo. |
| `losses[]` | ID o ruta de origen, unidad y valor de origen y tratamiento, como imposible de representar, cuantificado u omitido por petición. Incluya la ubicación de la alternativa si existe. |
| `validation` | Esquemas y referencias comprobados, cobertura y verificaciones pendientes. |

La conversión estricta es la predeterminada. Si un perfil MIDI no admite la letra fonética, rechace el candidato e indique dónde y por qué. Una política permisiva puede devolver un candidato parcial con las mismas pérdidas. La revisión y la adopción son operaciones separadas.

Las compilaciones de desarrollo de TypeScript, JavaScript y Python importan el tempo inicial de MusicXML en un score Core existente. El campo del tempo impreso es `notation.marks[]` , y el del tempo de reproducción es  `timeline.tempoChanges[]` respectivamente. Python puede importar una repetición a un Core independiente usando un mapa explícito de compases. La vista previa y la preparación comparan el XML, el Core y el mapa por SHA-256. [Ejemplo de referencia de MusicXML](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

<a id="validation-entry-points"></a>

<a id="validationの機能別入口"></a>
## Puntos de entrada de Validation

| Lenguaje | Ruta de importación |
| --- | --- |
| Título / JavaScript | `ostf-sdk-development/validation` |
| Python | `ostf_sdk.validation` |

| Entrada | Comprobación | Título / JavaScript | Python |
| --- | --- | --- | --- |
| Cuerpo 5.4 | Declaraciones de recursos, referencias de Song y selección de tomas | `validateCoreResourceStructure`, `validateCoreSongReferences`, `validateCoreTakeGroups` | `validate_core_resource_structure`, `validate_core_song_references`, `validate_core_take_groups` |
| Core 5.4 / 6.0 | Referencias de letra y voz | `validateCoreVocalReferences` | `validate_core_vocal_references` |
| Core 6.0 | Selección de tomas | `validateCandidateCoreTakeGroups` | `validate_candidate_core_take_groups` |
| OSTFP 5.4 | Comprobaciones por etapas, Manifest, recursos y documentos complementarios | `validateOstfp`, `validateOstfpManifestStructure`, `validateOstfpResourceStructure` | `validate_ostfp`, `validate_ostfp_manifest_structure`, `validate_ostfp_resource_structure` |
| OSTFP 6.0 | Miembros vinculados, selección de tomas y referencias de Generation Context y Reproducibility | `validateEditionOstfp` | `validate_edition_ostfp` |

Los diagnósticos de un Core independiente localizan problemas con JSON Pointer dentro del Score. Los de OSTFP también devuelven la ruta del miembro cuando puede identificarse. Cada operación aplica sus límites y contrato de errores vigentes. [Ejemplo ejecutable de diagnósticos](../examples/sdk/validator-diagnostics.ja.md)

<a id="ostfpの検証とlite変換の対応範囲"></a>
### Alcance de la validación de OSTFP y la conversión a Lite

| Entrada | Validation | Conversión de OSTFP a Lite |
| --- | --- | --- |
| OSTFP 5.4 con solo la partitura, dentro del subconjunto Lite | El validador de 5.4 comprueba los datos del paquete. | Devuelve un candidato Lite cuando coincide el ID explícito del contenedor. |
| OSTFP 6.0 | El validador de 6.0 comprueba los datos del paquete. | El conversor actual rechaza esta edición de entrada con `SDK.UNSUPPORTED_FORMAT` y se rechaza. |
| OSTFP 5.4 con un tempo cuyo decimal original no se puede recuperar en la conversión de ida y vuelta | El paquete guardado puede superar la validación. | Si no puede conservar la precisión numérica, la conversión devuelve `SDK.NUMBER_RANGE` devolverlo . |

Las comprobaciones de distribución verifican que cada validador acepta la edición OSTFP correspondiente y rechaza la otra. Tras superar la validación, el contrato de Conversion determina cómo interpretar el resultado o el código de rechazo.

<a id="rustプレビューのcoreとvalidation"></a>
### Core y Validation en la vista previa de Rust

En Rust, usa `ostf_sdk_development::core` para conservar los bytes originales, leer Core y OSTFP y calcular tiempos. Usa`ostf_sdk_development::validation` verifica las vinculaciones del manifiesto, los miembros ZIP admitidos y el SHA-256 de los recursos facilitados. Ambos módulos exportan las mismas declaraciones que la raíz del crate. La estabilidad de Validation se evalúa por comprobación. [API de Rust y ejemplo](reference/rust/README.md)

<a id="tools-plugin-entry-points"></a>

<a id="toolsとpluginの機能別入口"></a>
## Puntos de entrada de Tools y Plugin

| Grupo | Título / JavaScript | Python | Funciones disponibles |
| --- | --- | --- | --- |
| Tools | `ostf-sdk-development/tools` | `ostf_sdk.tools` | Negociar operaciones entre anfitrión y Tool, preparar escalas o divisiones de notas y previsualizar cambios de parámetros en lote. Project Sync gestiona las vistas autorizadas y las revisiones. |
| Plugin | `ostf-sdk-development/plugin` | `ostf_sdk.plugin` | Leer el catálogo de parámetros facilitado por el anfitrión y comprobar las propuestas según los permisos, valores, revisiones y bloques de automatización vigentes. |

Ambos puntos de entrada usan las mismas funciones que la raíz pública. Un DAW o adaptador compatible se encarga de descubrir y cargar complementos, aplicar y deshacer cambios y transmitir avisos entre anfitriones. [Exemplos de ejecución](API_REFERENCE.md#tools-plugin-group-example)

<a id="rendering-entry-points"></a>

<a id="midi試聴とテイク採用のプレビュー"></a>
### Vista previa de MIDI escucha y toma

Versión de desarrollo Python Entrada independiente [ostf_sdk.midi_session](python/README.md#midi-session-preview) une la selección Core 6.0.0 a una propuesta de revisión de Herramientas 1. Comienzo de consultas, detenga y seleccione la audición de pista por separado. Mantener las tomas existentes y preparar una nueva toma y Comp salida juntos. Revise la fuente y la revisión de nuevo antes de guardar.[Ejemplos y rangos de validación](../examples/sdk/tool-session/README.md#installed-midi-session)

<a id="renderingの機能別入口"></a>
## Puntos de entrada de Rendering

Use `ostf-sdk-development/rendering` para TypeScript/JavaScript y `ostf_sdk.rendering` para Python a fin de llamar al renderizador de grafos en serie. Indique el PCM y el identificador del grafo para obtener el PCM de salida y el número de tramas procesadas. El ejemplo FIR devuelve tres tramas a partir de una de entrada. [Argumentos, grafos compatibles y ejemplos ejecutables](API_REFERENCE.md#render-a-serial-portable-dsp-graph)

<a id="audio-analysis-entry-points"></a>

<a id="audio-analysisの機能別入口"></a>
## Puntos de entrada de Audio Analysis

Use `ostf-sdk-development/audio-analysis` para TypeScript/JavaScript y `ostf_sdk.audio_analysis` para Python a fin de comparar amplitudes PCM y comprobar auditorías. Calcule el error absoluto máximo o el error RMS de WAV PCM16 o PCM24 con la misma frecuencia de muestreo, número de canales y número de tramas comparadas. Una auditoría permite comprobar la identidad de los recursos e informes registrados y sus vinculaciones dentro del OSTFP. [Requisitos de comparación y ejemplos ejecutables](API_REFERENCE.md#compare-bound-pcm-audio)

<a id="generation-entry-points"></a>

<a id="generationの機能別入口"></a>
## Puntos de entrada de Generation

Use `ostf-sdk-development/generation` para TypeScript/JavaScript y `ostf_sdk.generation` para Python a fin de generar armonía, melodía, bajo, ritmo y frases. Si se omite el proveedor, las reglas integradas producen los candidatos. La materialización comprueba el candidato con respecto a la entrada y devuelve un Core nuevo. La armonía, la melodía y las frases también se pueden materializar en paquetes OSTFP compatibles. [Ejemplo ejecutable para generar y aplicar un candidato](API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

<a id="studioで確認できた変換と移行順"></a>
## Conversiones de Studio y secuencia de migración

La copia local de Studio `dfbdc10` , con una revisión de`ScoreImportData.h` para leer MusicXML,`SongMidi.cpp` para exportar SMF,`DawProject.cpp` para exportar DAWproject,`SynthVExport.cpp` para exportar SVP, y`Notation.cpp` para exportar PDF,`AudioExport.cpp` para exportar audio. Estos datos se basan en el código. Cada entrada, salida y nivel de fidelidad requiere su propia prueba. Los ajustes, la selección y la interfaz de Studio quedan fuera del contrato compartido.

`MediaImport.cpp` permite leer SMF, y`DawProject.cpp` permite leer DAWproject.

El flujo de guardado de Studio también exporta MusicXML. Al evaluar su migración al SDK, comprueba por separado qué notas, compases, repeticiones y signos de notación conserva cada dirección.

| Flujos comprobados en Studio | Entrada del SDK y condiciones de migración |
| --- | --- |
| Importación y exportación SMF y DAWproject, y exportación SVP | Conversion. Definir versiones y pérdidas por dirección. Evaluar SMF y MIDI 2.0 por separado. Probar las notas y letras de SVP por separado de la expresión del motor vocal. |
| Importación MusicXML/MXL y exportación MusicXML | Conversion. Partir de la importación del tempo inicial y verificar por separado los demás elementos musicales y los contenedores comprimidos. |
| Exportación de partituras PDF y mezclas de audio | Rendering. Definir las entradas y salidas de maquetación y las condiciones de reproducción de grafos, recursos y estados de plug-ins. Studio gestiona las preferencias visuales y los diálogos de guardado. |
| Estimación de tono, notas y acordes y separación de pistas | La estimación corresponde a Audio Analysis y la devolución de audio separado a Audio Processing. Verificar las entradas y salidas de cada algoritmo por separado de la comparación PCM actual y de Portable DSP independiente. |

1. Añada un punto de entrada funcional a la referencia oficial con declaraciones y ejemplos existentes. Este paso no cambia el runtime ni los paquetes.
2. Pruebe el reporte de pérdidas sobre la conversión Lite existente, cotejando entradas, salidas y diagnósticos en TypeScript y Python. Empiece con una adición que conserve nombres y tipos de retorno.
3. Pruebe el contrato común con una conversión MusicXML acotada que incluya origen, candidato y diagnósticos. Verifique notación, reproducción y pérdidas con ejemplos independientes antes de adoptar cada operación.
4. Añada puntos de entrada por función para operaciones verificadas y compruebe que usan las mismas declaraciones y objetos que la raíz. Empiece por Core, Conversion, Validation, Tools, Plugin y Rendering y ejecute cada nueva importación en instalaciones aisladas.
5. Para cada candidato a SDK 1.0, fije nombres públicos, dependencias, plataformas, ABI y pruebas de host independiente. Evalúe la migración del código de Studio cuando existan requisitos y ejemplos independientes.

El primer paso actualiza documentos y enlaces. El resultado común requiere tipos y pruebas en ambos lenguajes. La conversión general, el renderizado y las conexiones requieren pruebas independientes por formato y pueden avanzar fuera de los requisitos de 1.0.

TypeScript y Python admiten el tempo inicial y la importación de repeticiones en Core independiente. Ambos admiten enrutamiento estático y revisión explícita de ventanas de grabación al importar repeticiones en OSTFP. Las pruebas usan SCOPE.json para cotejar las exportaciones de la raíz y Conversion. [Cobertura del SDK](../../../../sdk/SCOPE.json)

<a id="project-sync-の購読管理"></a>
### Project Sync

Versión Python [ostf_sdk.project_sync](python/README.md#managed-project-sync-preview) recibe el alcance permitido por el host en ProjectView y actualiza cada suscripción cuando cambia ProjectSession.Undo y Redo utilizan los privilegios actuales.[Ejemplos](../examples/sdk/tools-editing/README.md#managed-project-sync) maneja la historia de una etapa en memoria.

<a id="project-sync-の条件付き保存"></a>
### Project Sync

Versión Python [StoredProjectSession](python/README.md#stored-project-sync-preview) gestionar la revisión de la suscripción y la revisión de SQLite.[Ejemplo de recuperación](../examples/sdk/tools-editing/README.md#stored-project-sync) Luego, la operación guardada y el contenido actual de almacenamiento que han perdido la respuesta son estrechamente coincidentes.
