<a id="ostf-sdk"></a>
# SDK de OSTF

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/README.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/README.md) [![Español](../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../sdk/README.md)



[Keys 0.26.0-rc.1 · Juega un arreglo de teclado de dos partes](../../../../sdk/instrument-dsp/START.en.md)

[Cantando DSP / C+17](singing-dsp/README.md#ja)

[Separar sonidos sostenidos y ataques sin conexión](source-separation/README.md)

[Comparar mediciones y revisar guías de edición](../examples/sdk/audio-analysis/README.md)

Instala la versión estable SDK 1.1.27 desde GitHub Releases. La especificación y el SDK tienen versiones independientes. El alcance de esta rama incluye funciones en desarrollo.

[Leer los mensajes MIDI durante una nota sostenida](../../../guides/es/score.md#midi-messages) · [Leer la consonante que precede a una nota](../../../guides/es/score.md#phoneme-window) · [Leer la letra de un pasaje vocal](../../../guides/es/score.md#lyric-window)

[Rollo de piano y madurez de edición MIDI](../../../../sdk/features/maturity.es.md#area-midi-editing) · [Diseño y ejecución de edición DAW usando sin pantalla](HEADLESS_DAW.ja.md)

[Elige un SDK para tu aplicación y prueba los ejemplos de C++ y Rust](../../../OVERVIEW.es.md#choose-sdk)

[Vista previa de Portable DSP para C++ independiente](portable-dsp/README.md) muestra cómo una aplicación independiente puede aplicar una ganancia fija con la biblioteca instalada. Ejecuta `git archive --format=zip --output=PortableDSP-source.zip HEAD:sdk/portable-dsp` desde la raíz del repositorio para crear un ZIP con el código fuente de este componente.

En el SDK 0.5.0 puedes elegir, para cada Visit de una canción, si una pista reproduce una toma fijada o guarda silencio. [Silenciar el acompañamiento en la segunda pasada](../../../guides/es/score.md#visit-parts)

[Mapa de OSTF y API por área](../../../OVERVIEW.es.md)

Para leer las notas en orden de reproducción, indica un Performance Plan fijo y finito y un intervalo. [Ejemplo del SDK 0.5.0](../../../guides/es/score.md#visit-note-window)

[Referencia ilustrada de las API](../../../../sdk/reference/README.es.md)

[Grupos funcionales de API y migración al SDK 1.0](API_ARCHITECTURE.ja.md)

[Notas de la versión SDK 1.1.27](../docs/releases/SDK-1.1.27.md)

[Notas de la versión SDK 1.1.26](../docs/releases/SDK-1.1.26.md)

<a id="目的別の図解"></a>
## Guías ilustradas por tarea

[Instalar el SDK y comprobar su versión](../../../guides/es/start.md) · [Desarrollar con Codex o Claude Code](../../../guides/es/build.md)

[Partituras y datos de canto](../../../guides/es/score.md) · [Sesiones distribuidas, colaboración e IA](../../../guides/es/sessions.md) · [Operaciones de audio independientes](../../../guides/es/audio.md). Los botones con banderas abren el mismo capítulo en otro idioma.

<a id="利用を始める"></a>
## Primeros pasos

Descargue el archivo npm o el wheel de GitHub Releases para instalarlo localmente. [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [TypeScript / JavaScript](typescript/README.md) · [Python](python/README.md)

Tanto TypeScript como Python permiten leer `.ostf` y `.ostfp`, conservar los bytes originales, comprobar referencias a recursos y editar, guardar o migrar dentro de los límites admitidos. Consulta `describeCapabilities` o `describe_capabilities` para saber qué operaciones y límites ofrece cada implementación. El validador indica qué comprobó, y el conversor qué convirtió o por qué rechazó la entrada. [Referencia de las API](API_REFERENCE.md) · [Guía de desarrollo](DEVELOPER_GUIDE.ja.md) · [Cobertura probada](../../../../sdk/SCOPE.json)

Elige la especificación fijada de 5.4 o de 6.0 y los ejemplos correspondientes a la función que implementas. [Norma 6.0](../spec/6.0/SPECIFICATION.md) · [Ejemplos](../../../../examples/sdk) · [Crear DAW y herramientas con asistentes de programación](../docs/AI_DEVELOPMENT_GUIDE.ja.md)

<a id="対象環境と契約"></a>
## Entornos de ejecución y contratos

TypeScript se dirige a Node.js y Python usa su biblioteca estándar. La [tabla de cobertura por contrato](../docs/SDK_COVERAGE_PLAN.md) detalla entradas, operaciones, diagnósticos y trabajo pendiente para los 17 contratos del SDK. [C++](cpp/README.md) y [Rust](rust/README.md) son versiones preliminares independientes.

<a id="3-ツールチェーンの初期選択"></a>
## La elección inicial de la cadena de herramientas

| Objetivo | La elección inicial | Razón y estado. |
|---|---|---|
| El tiempo de JavaScript | Node.js 22 y más | Usa Web Crypto. En la serie Node.js 22, el punto de entrada de SQLite requiere la versión 22.13 o posterior con node:sqlite habilitado. |
| TypeScript | **5.9.3** Dependencia en el desarrollo. | Seleccione la versión real publicada por Microsoft. No es la versión más reciente. |
| Python | **3.11 más** | Los códigos de ejecución utilizan una biblioteca estándar. La versión fija de la distribución de ICI es 3.13.9. |
| Python Edición de vuelta. | **Temas de configuración 77.0.3** | Se alinea con la declaración y la versión de uso de los metadatos en el edificio de aislamiento. |

El tipo de compilador TypeScript y el hash completo. `typescript/package-lock.json` Se registra en ella. El tiempo y la operación que se utilizan en los ensayos de distribución, cada uno de ellos `verification.json` Puedes comprobarlo.

El console de la biblioteca de TypeScript utiliza Web Crypto y no llama I/O dedicado a los nódulos de archivos y redes. Sin embargo, las declaraciones de distribución para el navegador y el entorno de respuesta necesitan una verificación separada. Si el proveedor de SHA-256 no está disponible, el diagnóstico explicado fallará.

<a id="4-今後の開発で使用するコマンド"></a>
## Comando que se utilizará en el desarrollo futuro.

**El siguiente comando no se ejecuta en el momento de la creación de este conjunto.** En el caso de que no hay instrucciones para la realización de las tareas de desarrollo, `not-run` Mantendremos el registro. Siga las autorizaciones de host y las instrucciones de usuario actuales y no añade confirmaciones de aprobación innecesarias a cada trabajo local habitual.

Desde la ruta de repositorios, la configuración inicial y el edificio de TypeScript son en el siguiente orden.

```sh
npm --prefix sdk/typescript ci
npm --prefix sdk/typescript run typecheck
npm --prefix sdk/typescript run build
```

El test de TypeScript es un test real. `dist/index.js` Lo leeré. No hay alternativa que pueda ser tratada con éxito.

```sh
npm --prefix sdk/typescript test
node examples/sdk/byte_identity.mjs
```

Los pruebas y ejemplos de Python para la fuente local son una configuración que se puede ejecutar sin la instalación del paquete.

```sh
python -m unittest discover -s sdk/python/tests -p "test_*.py"
python examples/sdk/byte_identity.py
```

Cuando instale Python en un entorno de desarrollo, en un entorno virtual para el trabajo. `python -m pip install -e sdk/python` Puedes usarlo. En la página 0.5.0 publicada, se puede utilizar el archivo distribuido anteriormente.

<a id="5-次に実装する順序"></a>
## 5o El siguiente orden de implementación.

1. La versión estándar 5.4 puede leer el original exacto, los esquemas y las declaraciones de capacidad.
2. Implementar las claves de repetición, la precisión de los números completos, la profundidad y la capacidad de JSON, las versiones no compatibles y los modelos que mantienen el original descargado.
3. Lea el mínimo Core 5.4 y mantiene el significado de los identificadores, tiempo y referencia. En el paquete no se dejan datos desconocidos.
4. Mantener la conexión de los activos originales y miembros de OSTFP. No se puede confundir el valor después de la implantación con el hash del ZIP anterior.
5. La edición limitada de la gama se implementa en ambos idiomas de acuerdo con la misma ficción y el significado.
6. Añadir Lite, conversión, intercambio, coordinación de producción, DSP, etc. de acuerdo con la dependencia y los requisitos de uso real.

La introducción de 4.x, 5.x y la transición a 6.0 se asocian con la determinación de la compatibilidad del lado estándar. Basado en lo que ha escrito un bajo nivel de identidad byte, no se declara éxito o sin pérdida de transición.

La previsión de desarrollo de C++ y Rust proporciona un examen de formato común y una lectura limitada. Para el rango de resistencia de cada lenguaje, consulte la tabla de resistencia SDK y el README individual.

<a id="6-小さな範囲での制約"></a>
## Limitaciones en pequeñas dimensiones.

Para mantener una línea de bit completa en la memoria, aún no se ha compatible con el procesamiento de streaming de grandes activos sonoros. Se rechaza la copia que exceda el límite superior de la parte de la llamada, pero no tiene la capacidad de controlar la memoria asegurada antes de la llamada. TypeScript se niega a la tienda de backup compartida, y Python `bytes` / `bytearray` Sólo lo aceptamos. En Python, evite los cambios simultáneos desde el exterior de la capture.

El API de ambos idiomas. [API_REFERENCE.md](API_REFERENCE.md) Por favor vea. El nombre del error interno pertenece al espacio de nombre del SDK para el desarrollo y no se convierte automáticamente en código estándar de Generation Exchange o Efficient Exchange.

<a id="7-参照した一次資料"></a>
## 7o.- Los datos que se han visto

A continuación se muestran los documentos utilizados para la verificación del diseño en 2026-11-26. No es un registro de SDK ejecutado o verificado.

- [Microsoft TypeScript 5.9.3 lanzamiento](https://github.com/microsoft/TypeScript/releases/tag/v5.9.3) — Versión fija del compiler.
- [Node.js Web Crypto](https://nodejs.org/api/webcrypto.html) — `globalThis.crypto.subtle` El SHA-256 digest.
- [NPM paquete.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-json/) — El paquete de datos metálicos `private` El Tratamiento .
- [Python Packaging: escribir pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) — Ediciones de fondo y metadatos del proyecto.
- [Versiones de Python](https://packaging.python.org/en/latest/specifications/version-specifiers/) — Versión de desarrollo. `.devN` La etiqueta.
- [PYTHON HASHLIB](https://docs.python.org/3/library/hashlib.html) — El SHA-256 de la línea de bytes.
- [Clasificación de datos Python](https://docs.python.org/3/library/dataclasses.html) — Lectura de los datos específicos.

El código es MIT. Las licencias de las versiones estándar, los esquemas y otros, mantienen la política de licencia de las versiones estándar y de las rutas.

Antes de realizar el test de retorno de la generación de cambio,`python tools/bootstrap_baseline.py` Con el ZIP estándar. Si el caso no está en marcha, el escenario se mostrará una razón de escape.

<a id="typescriptのソース検証"></a>
### Verificación de la fuente de TypeScript

Utilizando Node.js 24.19.0 para ejecutar los materiales fiables 5.4 en un retrato de repositorios despliegado.

~~~text
node --experimental-transform-types tools/check_typescript_sdk_source.mjs
~~~

Con la conversión de tipo de nodo, leer la fuente SDK y ejecutar ambos archivos de prueba. Los testes formales y de tipo utilizan el comando npm de sdk/typescript por separado.

<a id="efficient-exchange-の受信を再開する"></a>
### Reinicia la recepción de Eficiente Exchange.

En el lado de la aplicación, almacenar en pareja el número original de solicitudes y respuestas examinadas. Al reiniciar, la pareja original se entrega a la API de restauración y se combina con un chancón de escasez recientemente probado. El blob terminado se utiliza después de la combinación de todo el digesto y la longitud. El tiempo de conservación y el tiempo de almacenamiento se mantiene por la aplicación. Se puede ver el ejemplo común en fixtures/efficient-blob-cases.json resume-with-retained-pieces.

<a id="midi-audition-and-take-adoption"></a>
### Audición de MIDI y adopción

El [Python sesión vista previa](python/README.md#midi-session-preview) conecta una herramienta de revisión 1 para albergar callbacks para la selección, audición, adopción atómica y Deshacer. [Consumo instalado](../examples/sdk/tool-session/README.md#installed-midi-session)

<a id="score-edit-cli-preview"></a>
### Edición de puntuación CLI vista

Use el [desarrollo Python CLI](python/README.md#score-workspace--python-cli-preview) para revisar, guardar y deshacer ediciones de velocidad, particiones de notas o adiciones de escala en una copia de trabajo local SQLite. [Ejecutar los seis casos instalados de rueda](../examples/sdk/tools-editing/README.md#compare-score-edits).

<a id="ostfp-validator-cli"></a>
### Validación CLI

Los ostf-validate FILE.ostfp de ambos SDK verifican la OSTFP fija 5.4.0. En el SDK de Python instalado, también se puede ejecutar en Python -m ostf_sdk.validate_cli FILE.ostfp. En Node 24 se utiliza node --experimental-transform-types tools/check_typescript_sdk_source.mjs --validator FILE.ostfp. El límite de entrada es de 16 MiB, 64 MiB y 1000 miembros.

La salida JSON estándar incluye reportVersion, Stage, Diagnostics y Error. El código final es 0 sin ver, 1 con el error de prueba o en el paquete, 2 con el error de argumento o entrada. Los archivos de entrada se tratan exclusivamente para la lectura.

El core 5.4.0 se verifica con ostf-validate --core FILE.ostf. De la fuente, se especifica el comando de ejecución --validator después de --core FILE.ostf. Devolver el error de referencia de la línea de fuentes y el error de referencia Song en reportVersion 1. El memberPath para el diagnóstico de archivos individuales es null. El código final y el límite de entrada son comunes con el modo OSTFP.

En el caso de los controles de PCM. `ostf-validate --pcm-audit [--scope SCOPE] AUDIT.json PROFILE.json CLAIM_ID EVIDENCE_INDEX FILE.ostfp MEMBER [RESOURCE_ID LOCAL_FILE ...]` Utilice el . El índice de evidencia comienza con 0.`MEMBER` El informe de la OSTFP. Los activos externos indican repetidamente el grupo de ID de recursos y pases de archivo. Cada archivo de entrada tiene un máximo de 16 MiB y un total de 64 MiB de los activos comparados. Cuando el éxito `auditVerification` Y el código de fin 0, el error de entrada y uso de 1 se devolve a 2.

En el caso de que no se conservan los límites,`--scope direct` Sólo selecciona los activos.`--scope dependencies,process,environment` Se pueden incluir todos los tres, y sólo se pueden especificar los elementos necesarios. Cuando se pierde, se utiliza el rango de almacenamiento, y si no hay rango de almacenamiento, selecciona directamente el activo. El límite de datos que contradice el límite de datos se convierte en un error.

Los datos diagnósticos comunes del CLI `sdk/fixtures/pcm-audit-cli-cases.json` Y está. Si no existe un archivo de activo externo y si el activo es insuficiente para descuidar la especificación de archivo, el código de final y el paso de prueba de JSON son diferentes.

La distribución que se ha instalado en local. `node tools/check_installed_sdk_clis.mjs INSTALLED_NPM_PACKAGE_DIR [VENV_PYTHON]` Puede ser examinado. Se requiere un documento de referencia fijo 5.4.0. Si el éxito de la auditoría PCM y los 6 casos de diagnóstico comunes en la versión npm son probados, y se ha entregado el paso de ejecución de Python, el mismo caso se ejecuta también en el punto de entrada de la consola de la rueda instalado en ese entorno.

<a id="隔離した配布物の検証"></a>
### Verificación de la distribución aislada.

Despliegue los materiales fiables 5.4.0 en la ruta de repositorios y prepara Node/npm, TypeScript 5.9.3, Python 3.11 o superior, y setuptools 77.0.3 Los primeros son Node 24.19.0 y Python 3.13.9. Prepara la dependencia de npm y prepara la dependencia de Python Building primero y ejecuta con el siguiente comando.

```text
node tools/check_sdk_distribution.mjs TSC_JS PYTHON [PIP_ZIPAPP [SCHEMA_DIRECTORY AJV_2020_MODULE_PATH]]
```

Para verificar solo los grupos de API, indica el directorio del consumidor npm instalado y el directorio de instalación de Python.

```text
node tools/check_installed_sdk_api_groups.mjs TSC PYTHON NPM_CONSUMER PYTHON_SITE
```

El flujo de distribución en Windows ejecuta las mismas instalaciones con Node.js 22.0.0 y Python 3.11.9 y compara, byte por byte, las pruebas de importación de tempo inicial y repeticiones de MusicXML con las del paso de distribución.

`TSC_JS` Es un compilador fijo. `typescript/bin/tsc`、`PYTHON` El archivo de Python está preparado para el entorno. Por lo general, se utilizan las pips en el entorno de Python y están disponibles en un entorno integrado. `pip.pyz` Se puede indicar en el tercer argumento.

El tiempo limitado para cada proceso es de 180 segundos. Para cambiar el entorno de verificación, antes de implementar el cambio medioambiental. `OSTF_DISTRIBUTION_TIMEOUT_MS` Póngase en millisecundos. En PowerShell se utilizan 600 segundos. `$env:OSTF_DISTRIBUTION_TIMEOUT_MS = '600000'` Y es.

En el mismo esquema de verificación, en el mismo esquema de verificación. `node tools/build_native_draft_schemas.mjs NEW_DIRECTORY` Ejecutar y hacer su salida. `SCHEMA_DIRECTORY` que lo entregan. La verificación de distribución se copia en el directorio de la creación de entradas y compara los bandos reproducidos a partir de la fuente actual con todos los nombres de archivo, SHA-256 bits. En caso de diferencias, informar el nombre del archivo y terminar antes de la construcción del paquete.

Cuando se especifica el esquema de proyecto y AJV para pasar el examen de adecuación del SDK distribuido,`verification.json` y `testedDraftWireVersions` Se registra la versión de la bandera de los exámenes. En el análisis de los resultados conservados, se ha fijado su valor con información de identificación. `schema-audit.json` y se unen. El alcance de respuesta de cada operación se refiere a los resultados de la realización del examen correspondiente.

Generar el esquema de candidatos en la misma ejecución local y hacer la transición a la versión de candidatos, la vinculación de activos, las sesiones preparadas y los testes de pruebas incorporadas utilizando el paquete y la rueda npm instalados. El resultado es `installedCandidateSchemaAndSdkChecks` y en el registro. Los archivos reales de la colocación pública coinciden con la estructura que ha cambiado las referencias de la banda de candidatos y se utilizan en el mismo caso de conformidad. La longitud de los archivos de cada banda de candidatos y SHA-256 `candidateSchemaFiles` Recuerda y registra antes del examen y después de la prueba.

El test construye un archivo npm sin una red, y el Python Wheel también. ambos `artifacts/sdk-distribution-*` Instalar en un nuevo directorio dentro para realizar el mismo test CLI y, en caso de éxito, la versión del sistema de procesamiento y el SHA-256 de ambos distribuidores. `verification.json` y enregistrarlo. Los distribuidores y directorios de verificación se encuentran fuera del control de Git. En un entorno donde se puede obtener información,`verification.json` y `sourceCheckout` En el momento de inicio y final de la verificación se registran los heads y el estado del árbol de trabajo. Esta es una observación de dos puntos, y la identidad de los resultados sigue siendo comprobada en el hash.

El test de distribución se ejecuta el mismo test de OSTF Tools en los npm y la rueda instalados. Incluye los casos de rechazo a la redacción en un conflicto de dependencia de extensión del clip posterior, y la posibilidad de que el OSTFP original se vuelva a leer. El resultado es `installedToolsEditingTests` y en el registro. Modulo de examen anónimo existente Scale y el mínimo de host `OSTF_VST3_FIXTURE` y `OSTF_VST3_PROBE` Si se especifica, la propuesta VST3 obtenida de los códigos creados por el anfitrión se confirma también en los anfitriones de referencia OSTFP candidatos de ambos SDK, comparando el bito de puntuación, la negativa competitiva y el original después de Undo.

Al añadir el lugar del esquema de prueba generado y el módulo de AJV 2020 como dos argumentaciones finales, se realizará también un test de prueba con la versión distribuida. Si se utiliza un pip normal, especifique una letra vacía en el argumento 3 . Para instalar, Python se ejecuta en un modo aislado. Este test, además de la reemplazo por retroceso portátil DSP de ambos SDK, reenviado paralelo y la competición de modificación, realiza la extración de documentos de revisión de transición en Converter y la recuperación de ZIP de la generación. El resultado es `installedDraftSchemaAndSdkChecks` y en el registro. El esquema de entrada es el directorio de pruebas. `draft-schemas/` Copia y copia de la copia. `schema-audit.json` Creación de . El test de compatibilidad del SDK distribuido también utiliza la misma copia.`verification.json` y `draftSchemaCatalog` En el catálogo se registran SHA-256 y el jefe de trabajo.

`ostf-validate --auto FILE.ostfp` Identificar la OSTFP 1.4.0 y el candidato 2.0.0 por Manifest. La versión y la referencia del paquete identificados como candidatos no coinciden. `--candidate` Devolver el mismo diagnóstico. El proyecto de Manifest `format-detection` Se informará de fuera de la situación. Por un solo score. `ostf-validate --auto-core FILE.ostf` Utilice el . Se identifican Core 5.4.0 y el candidato 6.0.0 de la declaración de JSON.[Cómo leer y realizar el diagnóstico de Validator](../examples/sdk/validator-diagnostics.ja.md)También se ve.

`node tools/verify_sdk_distribution_artifacts.mjs DISTRIBUTION_DIRECTORY` Puede reincorporar el catálogo de esquemas de npm y ruedas almacenados con el tamaño de los archivos de esquemas registrados en el catálogo y el SHA-256 Es una operación que verifica la identidad de los distribuidores, y el examen de funcionamiento de SDK se lleva a cabo separadamente.

Si se ha pasado el test estructural, se debe examinar hasta la etapa de take-groups para los resultados en un solo Core y OSTFP. La palabra clave de diagnóstico incluye el código de diagnóstico de Take Group y el memberPath contiene un paso de escorregimiento en OSTFP. En un solo core, el memberPath es null.

La lista de los candidatos a la OSTFP. `ostf-validate --candidate-inventory FILE.ostfp` Puedes obtenerlo. Además de las pruebas habituales, sólo cuando el éxito. `inventory` devolución de la lista de documentos y historias.

El examen de audio modelo. `ostf-validate --audio-model --auto FILE.ostfp` Utilice el . Identificar los candidatos fija 5.4 y 6.0, y presentar el diagnóstico en el documento de producción y el render que se mantiene el examen por falta de predición a JSON. En caso de diagnóstico, se devuelve el código final 1. El proyecto de manifiesto, además de la autodeterminación. `format-detection` En la etapa `SDK.UNSUPPORTED_FORMAT` devolverlo .

Preparado para iniciar la sesión distribuida Visit y ver el camino `ostf-validate --prepared-session-route --auto FILE.ostfp` Utilice el . de JSON. `preparedSessionRoute` Regresar el plan, ID de visita, anotación de inicio, todas las zonas y si no hay sesión de destino. `null` devolverlo . Los snapshots ilegales devuelven el diagnóstico con el código final 1.

Si se establece un plan limitado. `ostf-validate --performance-plan PLAN_ID --auto-core FILE.ostf` O el `ostf-validate --performance-plan PLAN_ID --auto FILE.ostfp` Utilice el . El tiempo de éxito `performancePlan` Devolverá la orden de visita, el área de juego y la parte de seguimiento. Planificación no resuelta, desacuerdo de la zona, reemplazo infiable de la parte vuelve el código final 1 y el diagnóstico JSON.

<a id="ostfpのlite変換"></a>
### Conversión de OSTFP

`ostf-convert collapse-package-lite FILE.ostfp OUTPUT` Verificar si la OSTFP 1.4.0 estándar se puede convertir estrictamente en Lite 1.0.0 y devolver los resultados a la salida estándar en JSON. Se mantiene el ID del proyecto. El raper es un ejemplo y el método de ejecución. [Ejemplo para los desarrolladores de Lite](../examples/sdk/lite-expansion.md) Ver el .

<a id="ostfp保持原本の出力"></a>
### OSTFP mantiene la salida original.

ostf-convert extract-original FILE.ostfp SOURCE_ID OUTPUT escribe el original verificado en un nuevo archivo. En caso de éxito, el SHA-256 original y el director de empleo se reportan en JSON. Los límites de entrada y distribución son comunes con Validator. El directorio de la salida de los padres debe apoyar el hardlink. La escritura de la fuente existente es un error. De la fuente, en el comando de verificación de Node 24 se especifica --validator en lugar de --converter extract-original FILE.ostfp SOURCE_ID OUTPUT.

```text
ostf-convert extract-migration-review FILE.ostfp MEMBER_PATH OUTPUT
```

`plan-migration` En el caso de los documentos que se reportan como objeto de la revisión. Los dos CLI escriben el bits original de un documento seleccionado y devolverán el código de diagnóstico y el identificador del documento ZIP original en JSON. Por ejemplo, un documento desconocido. `draft-companion-unsupported`Los documentos no transparentes necesarios. `required-opaque-document` que vuelve. El ZIP se mantiene. Los pases fuera del objeto son erróneos y los archivos de salida existentes no se escriben.


En caso de que se evite la incorporación de su historia,`plan-migration` y `migrate-draft` para ambos. `--archive-optional-supplement MEMBER_PATH` que se designan. El pasaporte está totalmente de acuerdo con el Manifest. El éxito de JSON. `archiveOptionalSupplementPath` Entra el pasaporte de elección. La designación de los documentos obligatorios es un error.

Por ejemplo, un plan de transición. `extras/unknown.json` Si se reportó como cualquier documento complementario no cumplido, se puede evitar explicitamente en la siguiente línea y restaurar el original 5.4 fijo de los candidatos 6.0. Reemplaza el nombre de entrada y el pasaporte de miembro con los valores reales y especifica el punto de salida no utilizado.

```text
ostf-convert plan-migration original.ostfp --archive-optional-supplement extras/unknown.json
ostf-convert migrate-draft original.ostfp draft.ostfp --archive-optional-supplement extras/unknown.json
ostf-convert migrate-candidate draft.ostfp candidate.ostfp
ostf-convert restore-candidate-source candidate.ostfp restored-original.ostfp
```

`candidate.ostfp` Eliminar los documentos adicionales de los miembros activos y mantener el ZIP original, incluyendo los documentos adicionales, en su historial de transición. El último comando se devuelve. `identity` Y el`original.ostfp` SHA-256 y el director de trabajo.

`ostf-convert restore-source DRAFT.ostfp OUTPUT` Se trata de un proyecto de transferencia registrado en el ZIP. Si el candidato se recupera directamente de la OSTFP `ostf-convert restore-candidate-source CANDIDATE.ostfp OUTPUT` Se usa. Los JSON incluyen el historyId y la identidad de ZIP. Utilice la misma potencia de entrada y salida exclusiva que otras operaciones de conversor. De la fuente de TypeScript se especifica --converter restore-source DRAFT.ostfp OUTPUT.

Ostf-convert plan-migration FILE.ostfp devuelve el identificador, la versión del objeto, la probabilidad de transición y el diagnóstico de la migración en JSON. ostf-convert migrate-draft FILE.ostfp OUTPUT escribe ZIP de prueba y añade un identificador de salida sólo si es transferible. A los dos comandos. `--archive-reproducibility PATH` O el `--archive-generation PATH` Cuando se especifica, se mantiene el documento que corresponde a su papel junto con el ZIP anterior en su historial. Por ejemplo, en el caso de los 12 `ostf-convert migrate-draft 12-generation-candidate.ostfp migrated.ostfp --archive-generation generation.json` Se puede mover. La salida. `archiveGenerationPath` Recuerda el pasaporte de elección,`restore-source` Puede restaurar el ZIP. No se escriben las fuentes existentes. El código final del plan es 0 y no 1 y el error en la forma de argumento es 2.

En caso de que los datos o las referencias de Special Tracks no sean compatibles,`blockers` en `special-track-references-unverified`El pasaporte de los escores,`/specialTracks`Se trata de un diagnóstico SDK. El diagnóstico del conflicto de identidad muestra el punto de declaración de la parte opuesta.

Cuando se especifica --reissue-audio-renders en plan-migration y migrate-draft, se reedita el registro de Audio Render bajo las condiciones limitadas del SDK existente. Devolver el valor especificado a reissueAudioRenders de JSON. Utilizar la salida almacenada y no hacer re-rendering.`--archive-reproducibility` Y `--archive-generation` Y se puede combinar, la designación repetida será un error argumento.

5.4 OSTFP con Render de almacenamiento `draft-production-review-required` En caso de salida, se puede extraer el original Production del paseo que aparece en el plan. El siguiente ejemplo es el pasaporte. `production.json` En el caso. Si el plan de transición que se ha designado para la reedición es exitoso, se escribe un proyecto y un candidato a la salida no utilizada. Si, después de la designación, necesitas una revisión con extensiones de Production Host desconocidas, guardarás el pasaporte y el original y guardarás la transición. En estado de reserva. `migrate-draft` Si no se llama, no se crea salida y se hace JSON de salida estándar. `eligible: false` y `blockers` De vuelta y termina con el código final 1.

```text
ostf-convert plan-migration original.ostfp
ostf-convert extract-migration-review original.ostfp production.json production-review.json
ostf-convert plan-migration original.ostfp --reissue-audio-renders
ostf-convert migrate-draft original.ostfp draft.ostfp --reissue-audio-renders
ostf-convert verify-render-migrations draft.ostfp
ostf-convert migrate-candidate draft.ostfp candidate.ostfp --reissue-audio-renders
ostf-convert verify-candidate-render candidate.ostfp HISTORY_ID
```

`HISTORY_ID` Se ha registrado en el Render reeditado en el documento de producción del candidato. `org.ostf.render-candidate-migration` La expansión `data.sourceHistoryId` Se sustituye por ellos. El resultado de la extracción. `sourceIdentity` y `identity` Puedes conectar el ZIP original con los documentos de extracción. La verificación se refiere a la reproducción de la transición utilizando la salida almacenada.

Ostf-convert verify-render-migrations DRAFT.ostfp combina los registros de Render derivados de la transición y devuelve en JSON el ID de Render antiguo y el identificador de ZIP de la historia y los bajos de salida. El estado es verificado, invalido o ausente. El código final es verified cuando 0 y invalid absent cuando 1. No se crean archivos de salida.

Si el examen de paquete de SDK no ha sido realizado después de la lectura de las entradas en verify-render-migrations, el diagnóstico se devolverá en JSON con status invalid. El error de SDK que no puede identificar la ubicación, documentPath y pointer son null.

ostf-convert trace-render DRAFT.ostfp RENDER_ID [--max-hops N] muestra el historial de Render almacenado. Con 16 fases estándar, 64 MiB de ZIP recogido de historia y 256 MiB de distribución, se aplican los límites normales para cada ZIP. Cuando se llega a la versión fija, la base y el código de fin 0, no conectado o el código de fin en el camino se vuelve unlinked o incomplete y el código de fin 1. El error en la forma de argumento es 2.

ostf-convert restore-snapshot DRAFT.ostfp HISTORY_ID OUTPUT extrae un proyecto de historial de la versión de prueba especificada con un bit completo. Cuando logras, devolverás el ID y la identidad en JSON. Para eliminar la transmisión de 5.4.0 fija, use restore-source.
Conversiones de Core para el TypeScript. `migrateDraftCoreToCandidate` o en Python. `migrate_draft_core_to_candidate` Utilice el . La entrada puede ser proyectada en 5.4 y reproducida con un trabajo completo. `6.0.0-draft.1` El core. Ambas operaciones devuelven el original, la salida del candidato y ambos identificadores.
En el examen de CLI. `ostf-validate --candidate FILE.ostfp` Se confirmará que el informe se combina con el identificador del archivo de candidato y se rechaza si se entregó un OSTFP fija 5.4 al modo de candidato.
Para presentar el OSTFP en la versión de la candidatura. `ostf-convert migrate-candidate DRAFT.ostfp OUTPUT` Utilice el . En caso de que se resuelva el Render, al final `--reissue-audio-renders` que se designan. En caso de éxito, el identificador de bit de entrada y salida, y la versión Manifest Score de salida se devuelven en JSON. Si hay una potencia existente. `CLI.OUTPUT_EXISTS` devolverlo .
En el caso de las candidaturas del STF,`ostf-convert set-candidate-core-title CANDIDATE.ostf "New title" OUTPUT.ostf` Puedes cambiar el nombre de la canción. Devolver el SHA-256 byte de entrada y salida de JSON. Se rechaza la copia de los archivos existentes en el código final 1. Se incluye en el OSTFP. `set-candidate-score-title CANDIDATE.ostfp TITLE OUTPUT` Yo lo utilizo.

A continuación, añade y sustituye el subtipo de la OSTFP. `ostf-convert set-candidate-score-subtitle CANDIDATE.ostfp "Subtitle" OUTPUT.ostfp`Para eliminarlo. `ostf-convert remove-candidate-score-subtitle CANDIDATE.ostfp OUTPUT.ostfp` Utilice el . Ambas operaciones devuelven el ID de entrada y salida y el paso del documento re-conectado en JSON, y los archivos existentes no se escriben.

Si se especifica el valor almacenado en el nombre de la canción o subtitulo del candidato OSTFP, la salida almacenará el bit completo del ZIP original. En este momento, el identificador de entrada y salida de JSON se vuelve el mismo.`rebound` Se convierte en una línea de vuelo. Si el candidato no tiene ningún título, se eliminará. `SDK.UNSUPPORTED_FORMAT` devolverlo .

Los candidatos únicos de OSTF pueden usar los siguientes comandos en la versión TypeScript y Python. La respuesta de JSON devolverá el SHA-256 bits de entrada y salida, y la grabación en los archivos existentes se rechaza con el código final 1.

```sh
ostf-convert set-candidate-core-subtitle CANDIDATE.ostf "補足" WITH_SUBTITLE.ostf
ostf-convert remove-candidate-core-subtitle WITH_SUBTITLE.ostf WITHOUT_SUBTITLE.ostf
```

Para cambiar el título de Manifest en el candidato OSTFP, use TypeScript. `replaceCandidatePackageTitleAndReissueEvidence` o en Python. `replace_candidate_package_title_and_reissue_evidence` Utilice el . Introducción ZIP, límite de descarga, nuevo título, el papel de prueba existente, cada nuevo ID y el límite de bits por documento de prueba. El valor de regreso. `output` En el ZIP revisado.`reissued` Se puede obtener la información completa de las pruebas antiguas y la nueva identificación. Score, Prepared Distributed Session y Asset mantienen el bit original. [Tipo de archivo de Python y TypeScript](../examples/sdk/candidate-manifest-evidence.ja.md)

En CLI se almacenan con el siguiente comando. El papel que no tiene evidencia. `-` que lo entregan. Si la salida ya está disponible, se rechaza. Los informes de JSON incluyen funciones re-publicadas y antiguo ID, nuevo ID y información de identificación de nuevos bytes. Las pruebas antiguas permanecen en el archivo de entrada. Si es necesario, utilice el pasaporte de miembro del informe y el archivo de entrada `extract-candidate-evidence` y sacarlo.

```text
ostf-convert reissue-candidate-package-title INPUT.ostfp "New title" generation-v2 claim-v2 OUTPUT.ostfp
```

Para comprobar la transferencia de los candidatos de Render. `ostf-convert verify-candidate-render CANDIDATE.ostfp HISTORY_ID` Utilice el . Si el ZIP se reedita de la historia y todo lo ZIP coincide, el ID de la historia de entrada y la salida del candidato. `status: "verified"` Devuelve con JSON. Si no está de acuerdo. `status: "invalid"`El diagnóstico está estructurado y el código final 1 se devuelve.

Los Render de almacenamiento de 5.4 convertidos en OSTFP candidatos pueden ser verificados especificando el ZIP del candidato original. En el caso de las pruebas incorporadas, se especifica el límite de trabajo de la prueba al mismo tiempo que en el momento de la proyección.

```console
ostf-convert verify-candidate-render-projection BASELINE.ostfp CANDIDATE.ostfp --max-archived-evidence-bytes 65536
```

de JSON. `verified` En la serie se incluye el ID de rendimiento original y después de la conversión, el identificador de ambos ZIP y el pasaporte de documento de producción. Al verificar todas las proyecciones declaradas, el código final 0 se devolverá, si hay diagnóstico o si no hay declaración de proyección, el código final 1. Si se prepara para la sesión. `--prepared-session FILE.json` Puedes usarlo.
El examen de distribución transmite a ambos convertidores la misma entrada, incluida el Render de almacenamiento y las pruebas incorporadas, para confirmar la conversión a la versión candidata, la reproducción ZIP de la historia y el rechazo de los ZIP posteriormente editados. El resultado es `verification.json` y `installedCandidateRenderCliChecks` y en el registro.
Convertir el OSTF en un Core candidato. `ostf-convert migrate-candidate-core DRAFT.ostf OUTPUT` Utilice el . Las entradas correspondientes pueden reproducir los bajos de proyecto originales con proyección y re-migración a 5.4 fija. En el caso de éxito, los identificadores de bit de origen y salida y la versión de puntuación de salida se devuelven en JSON.
Para que el candidato ZIP sea guardado y agregado a su historial,`ostf-convert append-candidate-snapshot CANDIDATE.ostfp HISTORY_ID MEMBER_PATH OUTPUT` Utilice el . Nuevos ID de historial y pasaportes dentro de ZIP (por ejemplo) `history/checkpoint.ostfp`y que se designan. Si hay evidencia de entrada. `ostf-convert append-candidate-snapshot-with-evidence CANDIDATE.ostfp HISTORY_ID MEMBER_PATH GENERATION_ID_OR_DASH REPRODUCIBILITY_ID_OR_DASH OUTPUT` Utilice el . El papel de la prueba existente, el nuevo ID, el papel que no existe. `-` que se designan. El informe incluye el ID de historia, la antigua evidencia y la nueva evidencia, así como la identificación de los bytes re-emitidos. Para obtener el ZIP de la versión del candidato,`ostf-convert restore-candidate-snapshot CANDIDATE.ostfp HISTORY_ID OUTPUT` Utilice el . Examinar la versión candidata y los bites completos del historial y guardar los resultados revisados en el interior de la parte superior de ZIP independiente. Si la fuerza existe, se rechaza.

Para que el estado actual de la OSTFP sea fijado en 5.4 `ostf-convert project-candidate CANDIDATE.ostfp OUTPUT` Utilice el . En el momento de su éxito, los identificadores de bajos y los identificadores de historias perdidos de la versión de salida de Manifest, Score y los identificadores de historias perdidos se devuelven en JSON. En la entrada con la prueba de entrada. `--max-archived-evidence-bytes N` Cuando se especifica, se devuelve el paso, el papel y el identificador de las pruebas perdidas de la salida 5.4. El trabajo completo de la prueba es del candidato original. `ostf-convert extract-candidate-evidence CANDIDATE.ostfp MEMBER_PATH OUTPUT` Puedes sacarlo. Para la respuesta se puede ver el API Reference.
Si la sesión está preparada para proyectar a 0.7 `project-candidate` en `--prepared-session FILE.json` que se designan. En el JSON. `participants` y el número correcto. `maxDocumentBytes` que se designan. El informe de éxito. `preparedSession` Se muestra el identificador de 0.7 snapshots y el original Visit y las coordenadas. `anchor` que se incluye.

`ostf-validate --audio-take-groups --auto FILE.ostfp` Identificar la OSTFP 1.4.0 y el candidato OSTFP 2.0.0, y comprobar la selección de Comp y la designación de Visit en el momento del almacenamiento. El diagnóstico incluye el pasaporte de miembro de Production, JSON Pointer y el ID del objeto. El código final es 0 sin diagnóstico, 1 con error de diagnóstico o de lectura y 2 con error de argumento o de entrada de archivo.

### Managed Project Sync

Python desarrollo de previsualización [ostf_sdk.project_sync](python/README.md#managed-project-sync-preview) expone ProjectSession, ProjectView y Subscription para el refresco de fondo y un nivel de Undo/Redo en memoria. [Instalación de host y JS replay](../examples/sdk/tools-editing/README.md#managed-project-sync). Persistencia e independencia DAWs permanecer separado.

### Stored Project Sync

Python desarrollo de previsualización [StoredProjectSession](python/README.md#stored-project-sync-preview) añade SQLite condicional ahorra y confirma la recarga a ProjectSession. [Dos conexiones y respuestas perdidas](../examples/sdk/tools-editing/README.md#stored-project-sync). Ninguna fusión automática, proceso de recuperación de fallos de ediciones no salvadas o verificación independiente DAW.
