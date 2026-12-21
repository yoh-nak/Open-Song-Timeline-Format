<a id="ostf-60以降の成果物と公開状態"></a>
# Versiones de OSTF y política de distribución

[![English](../../../images/nav/lang-en.svg)](../../en/docs/RELEASE_POLICY.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/RELEASE_POLICY.ja.md) [![Español](../../../images/nav/lang-es.svg)](RELEASE_POLICY.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/RELEASE_POLICY.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../RELEASE_POLICY.ja.md)



<a id="sdk-1-0-release-qualification"></a>

<a id="sdk-10候補の公開判定"></a>
## Evaluación de la versión candidata del SDK 1.0

La especificación publicada es OSTF 6.0.0 y la referencia de compatibilidad es el SDK 0.15.0. La evidencia de publicación en Windows, Ubuntu y macOS cubre las nueve operaciones candidatas con los entornos mínimos, los paquetes del SDK y la compatibilidad de Portable DSP C ABI. [Registro de publicación del SDK 0.15.0](../../../releases/receipts/SDK-0.15.0.json) · [Operaciones candidatas a estabilidad](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

| Comprobación del candidato 1.0 | Evidencia de verificación |
| --- | --- |
| API públicas y compatibilidad | Compara las instalaciones aisladas del candidato con los paquetes publicados de 0.15.0. Comprueba las declaraciones y formas de llamada de las nueve operaciones y la revisión de cualquier cambio de compatibilidad. |
| Entornos de ejecución | Prueba el paquete npm y la rueda del commit candidato en Windows, Ubuntu y macOS. Registra los resultados de las nueve operaciones en los entornos mínimos y la comparación de ABI de Portable DSP. |
| Correspondencia entre fuentes y paquetes | Verifica el ZIP de fuentes, el paquete npm y la rueda del mismo commit. Comprueba en el ZIP el alcance del SDK, el archivo de bloqueo npm y las versiones de ambos paquetes. Tras publicar, descarga de nuevo los archivos y compara su tamaño y SHA-256 con el registro previo. |

La versión candidata local genera el paquete npm de TypeScript y JavaScript y la rueda de Python con la versión prevista 1.0.0. Los resultados locales figuran en el registro de desarrollo. La validación de los artefactos oficiales utiliza el commit candidato fijado en tres plataformas.

<a id="過去の正式公開"></a>
## Versiones publicadas anteriormente

SDK 0.5.0 es compatible con el programa de juego limitado de Core 6.0.0. Los resultados de la publicación, el comité, el CI y las distribuciones públicas han sido registrados por 5 puntos. [Resultados públicos](../../../releases/receipts/SDK-0.5.0.json) · [La publicación de la nota](releases/SDK-0.5.0.md)

SDK 0.4.0 es una versión única de SDK destinada a los planes de juego limitado existentes de OSTF 6.0.0. Recordó la longitud de los 5 archivos obtenidos de GitHub Releases y los resultados de verificación de SHA-256 y el comité de publicación. [Resultados públicos](../../../releases/receipts/SDK-0.4.0.json) · [La publicación de la nota](releases/SDK-0.4.0.md)

SDK 0.3.0 recopila la búsqueda de áreas coreas y las referencias API para todos los idiomas. El comité de verificación y la información de identificación de los archivos publicados. [Resultados públicos](../../../releases/receipts/SDK-0.3.0.json)

SDK 0.2.0 es una versión única de SDK que añade la búsqueda de área de Lite 1.0.0. Las referencias a los campos están utilizando la versión 6.0.0 ya publicada. El comité que ha pasado el examen de distribución de los 3 ambientes ha emitido npm-wheel, imágenes y muestras de la fuente ZIP. Identificar todos los archivos después de la publicación.[Recuerdo de SDK 0.2.0](../../../releases/receipts/SDK-0.2.0.json)Y está. [La publicación de la nota](releases/SDK-0.2.0.md)

**2026-11-30 horas**

Los estándares, los registros de ejecución de SDK, los registros de ejecución de SDK y el estado integrado de la ejecución independiente se manejan independientemente. Esta política no establece una nueva línea de aprobación de diálogo. Siga las instrucciones del usuario en el momento de la actividad y las autoridades ambientales y las políticas públicas.

[SDK 0.6.0](releases/SDK-0.6.0.md) · [SHA-256](../../../releases/receipts/SDK-0.6.0.json) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46379308278)

<a id="1-現在の状態"></a>

<a id="1-ostf-600初回公開時の状態"></a>
## 1. Estado de la primera publicación de OSTF 6.0.0

Los lanzamientos oficiales de GitHub incluyen OSTF Core 6.0.0, OSTFP Manifest 2.0.0 y TypeScript y Python SDK 0.1.0. El estándar establece la herencia y las diferencias de 19 series, y proporciona 18 esquemas y referencias para todos los campos en la versión 7 del catálogo de distribución. El SDK está sujeto a API de ambos idiomas, Validator, Converter, NPM archivos y ruedas para la implementación local. Las operaciones y limitaciones correspondientes están registradas en la declaración de capacidad y en el tabla de respuesta del SDK publicado.[Cambiar el historial](../CHANGELOG.md)y[Régimen de respuesta](../../../../sdk/SCOPE.json)

| Verificar el objeto | Método de acuerdo |
|---|---|
| La integridad de los estándares | 5.4 fija 89 archivos de ZIP original, 19 series de condiciones de empleo, 18 esquemas de resolución de referencia, cada papel activo y los ejemplos de recepción y rechazo de las proyecciones antiguas. |
| APIs abiertas | El nombre público se vincula con los índices, las referencias de las operaciones específicas, las condiciones de entrada y el alcance de respuesta. El contenido, la redacción, la ejecución y la observación del contexto se exponen por cada operación. |
| Distribución | Crea el tipo de tipografía y npm de la misma comisión de fuentes, Python Wheel y introduce la separación en Windows, Ubuntu y macOS. La versión de SDK, la salida de CLI, los resultados de los ensayos de conformidad y el número de bajistas de los distribuidores SHA-256 se registran. |
| La expansión futura | Cualquier OSTF Tools, otros primitivos DSP adicionales, motores sonoros, extensiones de C++ y Rust, y la interoperabilidad que utiliza el producto real se verifican individualmente para las versiones y operaciones que cada implementación corresponde. |

<a id="発行対象と検証結果"></a>
### Objetivo de entrega y resultados de verificación.

El comité de Git que se emite `d64393976ac76e5874f2ac4789f5e077de8994b3`y En Windows Server 2022, Ubuntu 24.04 y macOS 15, ambos SDK se construyeron y implementaron en un ambiente limpio, y los testes de Validator, Converter, Schema y Interoperability fueron exitosos. Ubuntu y MacOS C++ y Rust se han comprobado como una previsión.[3 Exámenes de distribución del medio ambiente y 2 Exámenes nativos del medio ambiente](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46314573220)

Los siguientes valores se crean en local de este comité y identifican los archivos reincorporados. Los archivos creados en otros ambientes de construcción utilizan registros de verificación de ese entorno.

| El archivo | Director de trabajo | SHA-256 |
|---|---:|---|
| `Open-Song-Timeline-Format-6.0.0-source-d64393976ac7.zip` | 8057969 | `512b7ef0747288b8e985822e00592309fc64fee5df41f1a973747bcf89457a17` |
| `ostf-sdk-development-0.1.0.tgz` | 516508 | `e3498798dc21497c3521103bbb6150e3b2b9fd479519e2d1792fad598c76aeba` |
| `ostf_sdk_development-0.1.0-py3-none-any.whl` | 315747 | `dfcbd90b412527a83bbd754758f977fe16068b50374d7ee9bf2f2594e6207c38` |

El ZIP de fuente incluye los ejemplos de código original estándar, fijo y manual de prueba SDK. Los estándares y las etiquetas de SDK. `ostf-v6.0.0` y `sdk-v0.1.0`y Descargar cinco archivos públicos y todos los bytes de cada archivo coincidieron con SHA-256 . La inscripción en npm y PyPI se trata de un proyecto distinto. [GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0) · [La publicación de la nota](releases/OSTF-6.0.0-SDK-0.1.0.md)

<a id="過去の配布候補と開発時点の記録"></a>
### Recuerdo de los candidatos de distribución pasados y el momento de desarrollo.

TypeScript `0.1.0-rc.1` y Python `0.1.0rc1` Los ensayos de distribución aislada han logrado con éxito en Windows Server 2022, Ubuntu 24.04 y macOS 15. Introducido npm y ruedas en cada entorno, la versión, la declaración de operación, CLI, los candidatos fija 5.4 y 6.0 se han convertido en el viaje y los resultados registrados. La prueba de C++ y Rust ha logrado con éxito en Ubuntu y MacOS.[5 Candidatos a los empleos distribuidos](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46306323780)

Para recoger los datos de los desarrolladores y los estándares, recibe el árbol de la fuente. `python tools/package_source.py --edition` ejecutarlo . En el caso de la recepción, se puede utilizar el ZIP y el ZIP. `source-package-receipt.json` Hay que hay. Desarrollar el ZIP. `python tools/bootstrap_baseline.py` Se puede leer el enlace relativo, incluido el original y todos los ejemplos de 5.4.`FILE_INDEX.md` Descarga el manual SDK, los estándares y los ejemplos. Cada archivo está en ZIP. `SHA256SUMS.txt` Y está.

El informe de auditoría de distribución de la versión 2 de la declaración de ejecución obtenida en contacto con el npm y la rueda instalados aisladamente. `typescript-implementation-profile.json`y`python-implementation-profile.json` para conservarlo.`verification.json` y `implementationProfiles` El nombre de los archivos, el tamaño de los bytes y el SHA-256 se registran. Los resultados que recibió el anfitrión fueron los archivos. `claims` y `offers` Puedes leer los documentos, las limitaciones y las operaciones. La lista de los candidatos está en la misma distribución. `candidate-public-layout/public-schema-catalog.json` y `wireVersions` Y está. Con los instrumentos de `--require-current-report` Se requiere la versión 2 de formato y si se escapa de esta opción, los resultados de la versión 1 de formato anterior también pueden ser ajustados de acuerdo con los registros de ese momento.

| Resultados | El alcance confirmado. | Condiciones hasta la liberación oficial. |
|---|---|---|
| Física OSTF 5.4.0 | El ZIP estándar y el archivo de 89 se combina con la longitud de SHA-256 del registro. | 6.0 para determinar las reglas que heredan y cambian en cada serie. |
| Proyecto OSTF 6.0 | Core `6.0.0-draft.1`Manifiesto `2.0.0-draft.1`Se realizaron seis funciones activas. Se han revisado 18 esquemas y licencias de la banda del proyecto y 65 referencias entre archivos. | Identificar este texto de reglas, un conjunto de versiones oficiales, el identificador de esquemas públicos y preparar materiales y muestras consistentes. |
| TypeScript `0.1.0-dev.0`El Python `0.1.0.dev0` | Local npm y la construcción de ruedas, instalación aislada, CLI, OSTF Tools, diseño y versión candidata se han comprobado. El objeto es la operación realizada en casos fijos y pruebas adicionales. | Identificar el entorno de versión, operación y respuesta que se expresa como SDK oficial y verificar su combinación. |
| Transmisión y proyección. | Se ha comprobado el recorrido de los casos fiables sujetos, la recuperación completa de los bites de la historia y la revisión de la transición de Render de almacenamiento. El Render de almacenamiento confirmó que se había rechazado la extracción y la grabación en el Converter de distribución aislada de Ubuntu y MacOS. | Se registran las combinaciones no respaldadas y las condiciones de pérdida y mantenimiento en el registro y se ajustan a la tabla de respuesta y a la implementación. |
| herramientas OSTF | En SDK y hostes de exámenes independientes han probado la negociación de capacidades y la edición limitada. | Verificar las operaciones que indican la respuesta con una entrada de prueba no dependiente del producto. Los resultados de la interoperabilidad de los productos individuales se rastrean como un registro de integración. |
| GitHub y la distribución de paquetes | La fuente es oficial. `develop` Los materiales que se conservan y controlan se almacenan en local. | La ejecución, etiqueta y configuración pública de la publicación oficial se cumplen con las instrucciones separadas. |

Los registros y los registros que se utilizan para la verificación de las versiones de desarrollo y los esquemas están locales. `artifacts/sdk-distribution-DeQL93/verification.json` Se registra en ella. NPM y Wheel.`schema-audit.json`El proyecto de bandera de 19 archivos y el candidato de bandera de 16 archivos se reincorporaron. El formato de la edición de los candidatos es un conjunto de pruebas. [La evaluación de los resultados de la producción.](SDK_COVERAGE_PLAN.md#候補scoreproduction編集の検証範囲) En el que se escribe. Los resultados de la verificación de los estándares y SDK. [Situación de desarrollo](../../../../STATUS.json) y [Título de SDK](SDK_COVERAGE_PLAN.md) Ver la referencia.

Los informes anteriores incluidos en los archivos de 5.4 solo describen la versión y el trabajo en ese momento. No se utiliza como resultado de la verificación de 6.0.

La prueba de distribución de la lista de los candidatos es el registro de las pruebas. `candidate-conformance.log` Conservar en su longitud y SHA-256 `verification.json` y en el registro. Este log es un registro de verificación que utiliza el esquema candidato y SDK. La recepción de una implementación independiente se trata como otro registro de ejecución.[Compatibilidad de los candidatos y pruebas de recepción de la OSTFP](../spec/6.0/CONFORMANCE_AND_VERSIONING.md#候補ostfpの適合性と受入証拠) Ver la referencia.

Auditoría de distribución. `installed-cli.log` y `verification.json` Identificar el módulo VST3 y los flujos utilizados en cualquier ensayo nativo con SHA-256 de longitud. El verificador de resultados verifica la integridad del registro y el récord de éxito de los ensayos nativos. Los archivos de entrada nativos no se incorporan a los resultados de la auditoría, y los registros se utilizan para el registro de entrada en el momento de la reexecución.

La prueba aislada de conversión Lite guarda siete casos por lenguaje en `lite-outcomes-javascript.json` y `lite-outcomes-python.json` para conservarlo. `installedLiteOutcomeLogs` registra la longitud y el SHA-256. El verificador de artefactos coteja las entradas, el contenido del candidato, las ubicaciones de diagnóstico y los bytes exactos de salida. `--require-candidate` requiere ambos registros.

Para volver a verificar una versión candidata,`installed-cli.log` debe incluir resultados de npm y wheel. El verificador comprueba la conservación del origen y la extracción exacta de Score, los planes de interpretación finitos, el rechazo de referencias Voice sin destino y las ubicaciones de archivo y JSON Pointer en los diagnósticos de Reproducibility 6.0.

Tras superar los tres controles de distribución, el trabajo agregado vuelve a verificar los artefactos. Compara el commit, la versión del SDK, los runtimes fijados, las capacidades, las identidades de los archivos de esquemas públicos y los nombres y versiones de paquete. Registra el SHA-256 de cada paquete e informe de distribución en `distribution-matrix-report.json` Para repetir la verificación en local, use el commit de la ejecución y conserve los nombres originales de los tres directorios descargados.

```sh
node tools/verify_sdk_distribution_matrix.mjs EVIDENCE_DIRECTORY COMMIT NODE_VERSION PYTHON_VERSION PYTHON REPORT_PATH
```

La conversión del tempo inicial guarda en `musicxml-tempo-conversion-cases.json` los resultados comparados entre las instalaciones aisladas de npm y wheel. La matriz de distribución verifica el tamaño y el SHA-256 del archivo de cada entorno, y comprueba que los resultados coincidan en los tres. Los informes individuales anteriores se pueden volver a verificar.

La CI de distribución ejecuta los paquetes en Windows, Ubuntu y macOS con Node.js 22.0.0 y Python 3.11.0. La agregación verifica los registros de nueve operaciones y los entornos. Los dos resultados de MusicXML deben coincidir con el informe de distribución del mismo sistema.

Para cotejar las nuevas pruebas, añade el registro de la versión de referencia y luego `--runtime-floors FLOOR_EVIDENCE_DIRECTORY` . Para cotejar los resultados históricos de MusicXML en Windows, indica el directorio extraído `ostf-musicxml-windows-runtime-floor` como argumento.

Antes de probar con las versiones mínimas, coteja los nombres y contenidos del paquete npm instalado y de los módulos de Python del wheel con los archivos de distribución. El registro conserva el tamaño y el SHA-256 de ambos archivos. El paso de agregación los coteja con el informe de distribución.

La implementación de referencia usa el wheel de Python para importar la repetición. El SDK de npm vuelve a abrir los candidatos Core y OSTFP. La comprobación registra el orden de notas, la verificación y el rechazo de entradas cambiadas, la conservación del WAV y los hashes actualizados en `musicxml-repeat-conversion-cases.json` .

La evidencia de detección, arranque y edición de OSTF Tools se guarda en `editing-profile-stdio-<runner>` . El trabajo de agregación lee el informe y los archivos conservados de cada ejecutor y comprueba el sistema operativo de captura registrado, el mismo commit de origen, las confirmaciones de cierre, el guardado, la acción de deshacer y el reinicio tras un conflicto. Los anfitriones se ejecutan en los trabajos de captura. [Procedimiento de verificación con confirmación de cierre](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

Las pruebas de lectura nativa de cada sistema operativo generan `ostf-native-reader-evidence-<OS>` . Cada informe registra el número de casos compartidos por C++ y Rust, las pruebas de Rust ordinarias y basadas en casos preparados y los hashes SHA-256 de los ejecutables y registros. La auditoría de npm y wheel y los resultados de integración del DAW independiente se consultan en sus propios artefactos.

Las pruebas de lectura nativa extraídas incluyen los registros y seis ejecutables. El siguiente comando vuelve a contar las pruebas a partir de los registros, comprueba la identidad de cada archivo y verifica el registro de un árbol de trabajo limpio en el commit indicado. La verificación puede ejecutarse sin iniciar los ejecutables incluidos.

```sh
python tools/record_native_reader_evidence.py EVIDENCE_DIRECTORY --verify --source-commit COMMIT
```

<a id="native-reader-matrix"></a>

<a id="crustプレビューの3環境照合"></a>
### Verificar las versiones preliminares de C++ y Rust en tres plataformas

El trabajo de agregación comprueba los registros y los archivos de distribución del mismo commit en las tres plataformas. Verifica las pruebas de lectura de archivos de partitura independientes en C++ y Rust, el número de casos compartidos y los recuentos de las pruebas normales y con datos de prueba en Rust. El SHA-256 de cada informe se registra en `native-reader-matrix-report.json` para su posterior verificación. Conserva los nombres originales de los tres directorios de artefactos extraídos.

```sh
python tools/verify_native_reader_matrix.py EVIDENCE_DIRECTORY COMMIT REPORT_PATH
```

El paquete de evidencias conserva el registro de ejecución y el ejecutable del proyecto externo que enlaza el SDK C++ instalado. Durante la verificación, `--require-installed-consumer` exige ambos registros.

La comprobación de Rust descomprime el archivo Cargo local, ejecuta sus pruebas y lee los nombres de la canción y las pistas desde otro proyecto Cargo. Durante la verificación, `--require-rust-crate` exige el archivo y el registro de ejecución.

La distribución de las sesiones. `installed-session-checkpoint.json` Para transferir puntos de verificación entre los SDK aislados, SQLite recupera de la pérdida de la competencia y respuesta, y conservar el resultado de la reenviada de los acontecimientos en que se ha convertido la orden. El certificador de resultados se alinea con la longitud del registro y el SHA-256 y el informe de auditoría. `installedSessionCheckpointInterop` Asegúrese de que el contenido del log coincide. El test de reentrega simula la orden de entrega y verifica el ancar del reloj y el origen del evento después de su almacenamiento.

La auditoría de distribución actual termina el proceso de escritura después de que confirma la revisión 2 en SQLite y antes de que responda. Reabre el punto de control de npm a wheel y de wheel a npm, comprueba que haya un solo evento guardado y verifica que su reenvío conserva la revisión y los bytes guardados.

Cuando la evaluación de distribución de GitHub Actions sea exitosa, los esquemas de candidatos necesarios para la revisión, los paquetes de prueba de distribución, los logs y las entradas de prueba fija se almacenarán durante 14 días como otros resultados de ejecución en el sistema operativo. Descarga los resultados que se han desarrollado y realiza su comisión de fuentes. `node tools/verify_sdk_distribution_artifacts.mjs DISTRIBUTION_DIRECTORY --source-commit COMMIT` Después de ejecutarlo, se puede revisar la integridad del archivo y los resultados registrados.

El alcance actual de SDK y los resultados de la auditoría se pueden ajustar para ejecutar los siguientes comandos en la ruta del repositorio.

```powershell
node tools/verify_sdk_distribution_artifacts.mjs artifacts/sdk-distribution-DeQL93 --scope sdk/SCOPE.json
```

En este examen se combinan los comités de fuente registrados y el tiempo de lanzamiento, el esquema público del candidato y el log CLI después de la instalación de aislamiento. Si el examen de adecuación del candidato ha sido exitoso en el formulario de informe de la revisión de distribución 1, será obligatorio la lista del esquema del candidato, el log de adecuación, el catálogo de la colocación pública y la reproducción, y el registro del examen de regreso. En el caso de que no se haya realizado el examen de conformidad, la misma fila de pruebas `null` Y lo hará. En caso de que la versión formal no sea compatible, o en caso de que el estado de ejecución del candidato no coincida con la barra de pruebas, se devuelve el error. Los informes existentes sin campos de versión también pueden ser revisados en el ámbito de verificación registrado en ese momento. En la actualidad, el `--require-current-report` Indicar y exigir que el informe generado especifique la versión actual de formato. Cualquier prueba de interoperabilidad que utilice el producto se gestiona por otro registro de distribución correspondiente.

Los informes de distribución actuales se comprueban con las pruebas de importación del tempo inicial y de las repeticiones de MusicXML en instalaciones aisladas del SDK.

<a id="公開予定スキーマをローカルで再検証する"></a>
### Revisa el plan de la localidad.

La CI de distribución usa `--require-candidate` exige que el SDK instalado supere la conformidad de los esquemas candidatos, que se regenere la estructura de los esquemas públicos y que se registre una prueba de ida y vuelta con esos esquemas. La opción también permite volver a verificar informes locales que incluyan la conformidad de los esquemas candidatos.

La CI de distribución compara los nombres y versiones de package.json en npm y de METADATA en la rueda de Python con los valores de installedPackages registrados en verification.json tras la instalación aislada. Comprueba la versión de la distribución de Python y la versión común del SDK en sus campos respectivos. Para repetir la comparación localmente, añada la siguiente opción al final del comando de verificación de artefactos.

```text
--inspect-package-metadata PYTHON
```

La verificación de los artefactos también comprueba que los dos perfiles de implementación registrados coincidan en capacidades, combinaciones de operaciones admitidas y dependencias declaradas.

Los nuevos informes de distribución registran en runtimePlatform el sistema operativo y la arquitectura de CPU donde se ejecutaron Node.js y Python. También registran el ancho de puntero de Python. La CI comprueba que el entorno sea de 64 bits y coincida con el sistema operativo y la arquitectura del ejecutor. Para comprobar desde otro entorno los artefactos conservados de Windows x64, añada la plataforma esperada como se indica a continuación.

```text
--runner-platform Windows/X64
```

La CI de las vistas previas nativas está configurada para ejecutar las pruebas y los ejemplos del lector Rust en Windows, Linux y macOS. La CI del lector de paquetes en C++ se ejecuta en Linux y macOS. Los resultados locales de Windows se guardan en el registro de progreso.

Desde la ruta de repositorios, el directorio de salida no creado y la versión fija de AJV 8.17.1 `dist/2020.js` que se designan.

```text
node tools/build_native_draft_schemas.mjs NEW_DIRECTORY --candidate-public-layout
node tools/check_public_schema_layout.mjs NEW_DIRECTORY AJV_2020_MODULE_PATH
```

URI del nombre del candidato, el origen del esquema heredado de la versión anterior, la conexión de versiones registradas en el catálogo y el hash, verifica las referencias dentro del grupo y compila el esquema sin una red. Generar la configuración dos veces para asegurar que el bit completo del catálogo coincide y que ambas partes pueden ser verificadas en el mismo catálogo. En el momento de la publicación oficial, los registros confirmados se vinculan a la comisión de emisión. Si es necesario reemplazar el esquema de normas publicado, preparar un identificador y registro de cambios de la nueva versión para mantener la adaptación de los catálogos anteriores y identificadores. El examen que coincide con el contenido de los materiales normales con el árbol de trabajo actual y el trabajo se realiza en el proceso de reproducción de la revisión de distribución. Los registros que indican la disponibilidad de los archivos realmente colocados en el pasaporte público y la compatibilidad de todas las operaciones de SDK serán necesarios separadamente.

<a id="候補版の対応表を読むときの基準"></a>
### Criterios para la lectura de la lista de candidaturas.

| El alcance de comprobar | Normas de la escritura. | La evidencia de SDK |
|---|---|---|
| Corea y OSTFP. | [La transferencia del libro](../../../../registry/native-migration-draft-1.json) El lanzamiento de CandidateWireVersions. Combinación de Core 6.0.0 y Manifest 2.0.0. | [SGD alcanza](../../../../sdk/SCOPE.json) El candidato de la División. Verificar el mismo valor de la versión. |
| 5.4 Traslado a la versión candidata | [Compatibilidad y transición.](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) El camino que se puede comprobar ahora. | En casos fiables y pruebas adicionales, se confirmó la recuperación original de la vinculación explícita del activo, los motivos de la reserva y el historial de la incorporación. |
| Proyecto de la versión 5.4 | [Compatibilidad y transición.](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#5-後方書き出しの判断表)。 | Verificar separadamente la proyección de la situación actual y la recuperación original de la historia. Si no se cumplen las condiciones de compatibilidad, se informará de los motivos. |
| Tiempo y distribución. | [Compatibilidad y gestión de la versión.](../spec/6.0/CONFORMANCE_AND_VERSIONING.md)。 | Las auditorias de Windows, Ubuntu y macOS responden a los sistemas de procesamiento experimentados y los compromisos. Los resultados de los VST3 nativos de Windows se registran a diferencia de las auditorias SDK de otros sistemas operativos. [Formato de informe 1 de Ubuntu y MacOS.](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46260206599) |

Después de la adopción de los identificadores oficiales, la operación y el diagnóstico que SDK responde se vinculan con los resultados del examen de distribución y explican las rutas no respondidas en los documentos.

<a id="2-版番号を分ける"></a>
## 2 - Dividir el número de la versión.

| Gestión Objetivo | Unidad para decidir el cambio. |
|---|---|
| Versión de estándares. | Forma de almacenamiento, significado obligatorio, compatibilidad, contrato de tratamiento y intercambio estándar. |
| Versiones de cada perfil | La estructura y el significado de su perfil, la conexión exacta con Core y otros Profiles. |
| Versión de SDK | APIs publicados a los usuarios, el alcance de la implementación, la corrección de defectos y las condiciones de funcionamiento. |
| La versión de la aplicación. | UI, funcionalidad de reproducción y producción, SDK compatible y formato, operaciones para el usuario. |
| Versión de Starter. | Cambios en el sistema de información y desarrollo de los mismos. |

No es necesario actualizar la versión de los estándares OSTF solo para corregir el error en SDK. Por el contrario, aunque el formato está determinado, no es necesario que todos los idiomas y módulos de SDK se completen simultáneamente. Describe las formas y operaciones que se responden individualmente.

No cambiamos de forma destructiva el formato de almacenamiento solo por haber trasladado el entorno de desarrollo a Codex. Los cambios de compatibilidad de 6.0 incluyen razones específicas, métodos de transición y el tratamiento de los datos antiguos.

<a id="3-公開する内容の区分"></a>
## Diferencia entre los contenidos publicados.

<a id="規格資料"></a>
### Documentación estándar

Actualizar este artículo de normas, esquemas, conexiones de versiones, puntos de cambio, reglas de transferencia y pérdida, referencias de todos los artículos, manuales y ejemplos de la misma decisión. Los candidatos de diseño no confirmados se muestran como un draft y no se mezclan con los estándares adoptados.

### SDK

Resumen de fuentes, definiciones de paquetes, API descripciones, casos de uso, alcance de respuesta, condiciones de dependencia, licencias y historias de cambios. Devolver el valor de éxito a las funciones no implementadas y no aumentar el número de cubiertas de API. Definición de tipo, lectura, conservación, edición, renderización, producción, conversión y intercambio.

<a id="実行相互運用の記録"></a>
### Recuerdo de operaciones ejecutivas.

Cuando se ejecuta, se registran las versiones, las entradas, el entorno, las operaciones, los resultados y las limitaciones del código objeto. Las expectativas creadas, las pruebas no realizadas y los planes futuros se dividen por los resultados de la ejecución. Las cosas públicas preparadas con las instrucciones que no se ejecutan explicarán el hecho.

<a id="配布パッケージ"></a>
### El paquete distribuido

Añade un referente, una lista de archivos, las licencias necesarias, la versión y el tamaño, y un sombrero de verificación. No se establece un límite máximo de 100 para el número de archivos que gestionan la fuente. El primer estartista se suma a un tamaño fácil de usar, pero no tiene como objetivo incorporar las funciones de SDK en un archivo.

<a id="4-記述の基準"></a>
## 4.- Los criterios de descripción

| estado en el que se escribe. | Exemplos de expresiones que se pueden utilizar. | Evitar la confusión. |
|---|---|---|
| Planificado | “M1” y “Interface”. | “Se ha resuelto” |
| La fuente está creada, no se realiza. | “La construcción no se ha realizado, la construcción no se ha realizado. | “Testado confirmado” y “Testado confirmado”. |
| Confianza limitada de la realización. | “Confirmar la entrada y el entorno especificados” | “Todo el mundo está totalmente compatible con todas las entradas” |
| Mantener un activo ininterrumpido. | Mantener el estado de audio y plugin original. | Es posible la redigción, la reincorporación y la reproducción. |
| Creación de clientes. | “Cambios de solicitudes y de candidatos” | “Tiene un motor de producción” y “Tiene un motor de producción”. |
| La implementación de una parte de la DSP. | “Satisfacción con las condiciones y condiciones de la prioridad” | Reproducir todos los plugins. |

Si la implementación de los perfiles realmente se genera, se establece en la norma. `basis` y `scope` Yo lo utilizo. No se distribuye la tabla de respuesta de la fase de preparación como una declaración de capacidad nativa.

<a id="5-検証方針と利用者の指示"></a>
## Política de verificación y instrucciones del usuario

No se realizó ninguna verificación en el momento de la preparación inicial. Los resultados de la verificación posteriores se indican en el registro de progreso con la entrada, la operación y el entorno de ejecución durante el trabajo. Verificar la construcción, descarga, almacenamiento y compatibilidad de acuerdo con los cambios objeto y determinar el alcance de acuerdo con las instrucciones del usuario.

Si el usuario ha solicitado un trabajo por falta de verificación, no se detiene la implementación aprobada o la creación de documentos y los resultados de la verificación. `not-run` Como lo recordamos. No se requiere la aprobación de los ensayos separados para el uso de este conjunto preparatorio. El procesamiento automatizado no permite que las verificaciones no se realicen con éxito.

<a id="6-公開操作"></a>
## 6. operaciones públicas

Diferenciar el cambio de código local, la configuración de documentos, la creación de ZIP distribuido y la divulgación a los servicios externos. Conocer los registros de GitHub reales, las marcas, el alcance público y las operaciones que el usuario solicita, luego se publicará de acuerdo con su permiso actual.

Este starter no establece la propiedad de URL remoto, información de autenticación, clave de firma, cuenta de emisión o nombre de paquete. El cambio de etiquetas existentes, la eliminación de publicaciones anteriores o los cambios en otros proyectos no se ejecutan automáticamente como parte de las actualizaciones de la versión habitual.

Si la publicación ya está habida instrucciones o permiso, no se solicita la misma aprobación repetidamente y se continúa la preparación del objeto. Las operaciones rechazadas por el entorno no cambian las configuraciones de autorización o instrucciones para evitar su rechazo.

<a id="7-ライセンスと履歴"></a>
## Licencia y historia

Las versiones estándar conservan la licencia original y el historial. Las nuevas especificaciones, los materiales de esquema y el ámbito de aplicación de los códigos están conformes con la política de licencia de la raíz. El nuevo código SDK es MIT, y los materiales estándar son la configuración que heredará las políticas CC0 existentes. Si se ha introducido una dependencia externa o un activo de terceros, la licencia real será registrada por separado.

El trabajo final, el no realizado y el siguiente. `STATUS.json` y [Catálogo de funciones del SDK](../../../../sdk/features/README.es.md) Dejo lo dejo. El cumplimiento de los documentos de la norma, el cumplimiento de la implementación del SDK, la confirmación de la operación y la publicación externa no se suman en una sola bandera "completada".

<a id="8-2026-11-27の正式版準備の照合"></a>
## La versión oficial de 2026-11-27 está preparada

| Objetivo de atención. | El nivel que se puede comprobar ahora. | El trabajo quedado |
|---|---|---|
| Normas y compatibilidad. | 5.4.0 estándar de prueba 17 derivado, con transición limitada, proyección inversa y condiciones de diferencia. | 6.0 Identificar la compatibilidad y el alcance de transición de los estándares, identificadores oficiales y todos los perfiles. |
| Título SDK | En el nodo 24.19.0, 30 pasan por la fuente. Incluye los casos limitados de referencia, conversión y contratación de pruebas. | Examinar el tipo de compilación fija y la verificación oficial de los edificios. |
| El Python SDK | Existe un caso de verificación de entrada común con la fuente. | Python 3.11 o superior, la construcción de paquetes, la confirmación reciproca con TypeScript. |
| Compatibilidad y funcionamiento real. | Hay una herramienta de verificación de esquemas de prueba para AJV, que ha confirmado la utilización y intercambio local de SQLite en un test de fuente. | La verificación AJV, la implementación y la verificación de todos los módulos, la interacción entre el sonido y la implementación externa. |
| Utilice primero | Se ha escrito sobre el plan de desarrollo. | Verificar la implementación de C++ y Rust y la interacción de los anfitriones independientes en un entorno real. |

Registra los detalles en STATUS.json, SDK_COVERAGE_PLAN.md y el catálogo de funciones del SDK. Sigue las instrucciones de publicación por separado.

Se ha fijado el caso de transferencia de prueba común, reversa y Render alternativo en sdk/fixtures/draft-interop-cases.json. Las entradas individuales tienen un rango de 2.000.000 bytes y 100 miembros, tratando los casos fijos 03 a 05 y los pequeños casos de PCM. 5.4 ZIP de retroproyección se identifica individualmente con el ZIP original conservado. La fuente de Node se ha confirmado, Python se ha llevado a cabo, la construcción oficial de TypeScript, la verificación de todo el esquema de AJV no se ha obtenido.

<a id="2026-11-29の正式版準備の再点検"></a>
## Revisión de la preparación de la versión oficial de 2026-11-29

En Rust SDK, los candidatos de OSTFP revisaron gradualmente las referencias a los documentos vinculados y anexados de los activos y el resumen de referencias de los resultados. Los resultados de los exámenes con el ZIP del candidato creado por TypeScript SDK se encuentran en un récord de progreso. La conformidad de todas las operaciones que confirman la identificación oficial y el texto de los estándares, así como la confirmación de la distribución e instalación por medio del entorno objeto.

<a id="正式発行前に照合する項目"></a>
### Preparación de los artículos antes de la publicación.

En la versión 4 del catálogo. `specificationEntryPoint` En este caso, se establece la norma para los operadores. Revisa este artículo y 19 series de tablas de respuestas originales, incluyendo cualquier contrato de herramientas. La versión anterior de la versión 3 se compone con la recopilación de los documentos de ese momento.

La versión 3 de la tabla de la configuración prevista para el público incluye el registro estándar y el ZIP original 5.4.0 del heredero. Antes de la distribución, sólo se puede introducir una nueva configuración para obtener un esquema de intercambio de versión fija y ejemplos. El archivo, el archivo, el archivo antiguo.[Especificaciones de esquema.](../spec/6.0/DRAFT_SCHEMA_BUNDLE.md)En el que se escribe.

Para las 5 series que toman una versión independiente con 6.0 candidatos, se determinó el campo de identificación de siete tipos de documentos, la versión fija y los puntos de aplicación dentro del esquema. Se realizaron 60 pruebas estructurales en 10 esquemas con un bito completo. La combinación oficial de los documentos de empaquetado activos y la verificación de las operaciones que se muestran en el SDK público se manejarán en la tabla a continuación.[Identificación de la versión fija de la forma de cambio](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md#独立して交換する固定版文書の識別)

| Objetos | La evidencia que se puede ver ahora. | Trabajo que queda. |
|---|---|---|
| Normas y versión. | Combinación de Core Manifest y 6 roles.[La transferencia del libro](../../../../registry/native-migration-draft-1.json)Se ha registrado. | 19 de la serie de normas que distribuyen las diferencias y las condiciones de herencia. |
| Identificadores de esquema y catálogo de distribución. | En D6-101 se utilizaron 10 identificadores de versión y 6 versiones de rol. El esquema heredado y el identificador de ZIP original 5.4 se mantienen. | El registro local de los objetos de la emisión y el almacén distribuido en el momento de la publicación. |
| Converter de Validator y SDK | [SGD alcanza](../../../../sdk/SCOPE.json)El entorno y la operación registradas. Los ejemplos incluyen Core, OSTFP, la vinculación de activos, la proyección inversa y la recuperación original. En el npm y la rueda aislada de Windows, se ha confirmado la ecuación de la ruta de sesión distribuida para la coherencia y la fijación de 0.7 (8981e2c, sdk-distribution-hJZsOw). En el caso de que no se conozca la extensión de producción, la reserva de transición y la prevención de nuevas fuentes de salida permanecen,[Descripción de Ubuntu y MacOS](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46259222972)y se ha confirmado. | La versión oficial de SDK, el alcance público y diagnóstico de cada lenguaje, las operaciones no respaldadas se determinan y se verifica el alcance que se expresa con una distribución limpia. |
| Compatibilidad con los perfiles de música | [Libro de Adaptación](../../../../registry/conformance-inventory.json)y[Compatibilidad y transición.](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) | El seguimiento de las rutas no verificadas y no implementadas. Las pruebas de almacenamiento, verificación y conversión, así como las pruebas de rendimiento y reproducción se confirman en cada contrato correspondiente. |
| Documentación para los lectores. | [Redacción de SDK](../sdk/API_REFERENCE.md)、[Guía de desarrolladores](../sdk/DEVELOPER_GUIDE.ja.md)、[muestra](../../../../examples/sdk) | En el momento en que se establezcan las versiones y las operaciones públicas, se elaboran los procedimientos de descripción y ejecución. |

La preparación se registra en la combinación de operaciones, formas de entrada, sistemas de procesamiento y resultados de verificación. Las publicaciones, las publicaciones y las publicaciones en el lugar de distribución se cumplen con las instrucciones separadas.
