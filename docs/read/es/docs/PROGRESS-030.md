<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-030.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-030.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-030.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-030.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)

[Todos los registros](PROGRESS.md) · 2901–2945

<a id="sdk-0130の正式公開"></a>
## Publicación del SDK 0.13.0

Se compilaron e instalaron de forma aislada el paquete npm y el wheel en Windows, Ubuntu y macOS. Se descargaron los cinco archivos publicados y se verificaron sus tamaños y hashes SHA-256. La edición de la especificación sigue siendo OSTF 6.0.0. [Resultados públicos](../../../releases/receipts/SDK-0.13.0.json) · [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48688019471)

<a id="sdk-0130の正式公開に向けた候補を整理"></a>
## Preparar el alcance del SDK 0.13.0

El SDK 0.13.0 se basa en OSTF 6.0 y cubre las API agrupadas, la conversión parcial de MusicXML, Project Sync y Portable DSP. Se publicará tras verificar la compatibilidad y la distribución del mismo commit. [Notas de la versión SDK 0.13.0](releases/SDK-0.13.0.md)

<a id="musicxmlの下限試験を配布アーカイブと照合"></a>
## Verificar las pruebas de MusicXML en las versiones mínimas con los archivos de distribución

Antes de probar MusicXML, coteja los archivos del SDK instalado con el contenido original del paquete npm y el wheel. La prueba también rechaza un archivo sustituido que no altera el resultado de la conversión. [Verificación de la distribución del SDK](RELEASE_POLICY.ja.md)

<a id="不正な通知を拒否してproject-syncの更新を続ける"></a>
## Rechazar avisos mal formados y continuar la actualización de Project Sync

Ambos SDK devuelven el mismo diagnóstico cuando se recibe un aviso mal formado durante una lectura pendiente. La lectura conserva su ID de suscripción y revisión, y una respuesta válida aún puede actualizar la vista. [Ejemplo ejecutable de Project Sync](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="不正な読み取り範囲をostf-toolsの共通診断で拒否"></a>
## Rechazar ámbitos de lectura inválidos con el mismo diagnóstico de OSTF Tools

Python y JavaScript devuelven el mismo diagnóstico cuando una suscripción recibe un objeto o una lista como ámbito de lectura. La prueba usó la suscripción y el permiso de edición existentes para añadir una escala y restaurar el original con Deshacer. [Ejemplo ejecutable de Project Sync](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="ostf-toolsの初期接続を記録して再検証"></a>
## Registrar y reproducir la inicialización de OSTF Tools

Las pruebas de edición de Core independiente y OSTFP guardan la oferta del anfitrión, la identidad de la herramienta, sus operaciones y el esquema de configuración. La reproducción comprueba el resumen criptográfico y el contenido del intercambio. [Verificación de interoperabilidad con DAW](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="javascriptの機能別apiを実行時に照合"></a>
## Comprobar las API agrupadas de JavaScript en tiempo de ejecución

La prueba carga el paquete npm instalado por los mismos puntos de entrada que usa una aplicación y verifica que incluya las API de ejecución que declara el código fuente. Coincidieron los 66 nombres de ocho grupos. Se rechazó una copia en la que se eliminó una exportación de ejecución de Core sin quitar su declaración de tipo. [Comprobación de las API agrupadas tras la instalación](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

<a id="pythonの機能別apiをソースとwheelで照合"></a>
## Cotejar las API agrupadas de Python en el código fuente y el wheel

La prueba coteja todos los nombres públicos de las API agrupadas de Python del wheel con el código fuente. Coincidieron los 138 nombres de ocho grupos. Una copia cuya lista pública de Core omitía `package_score` fue rechazada. [Comprobación de las API agrupadas tras la instalación](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

Se añadió la misma comprobación para TypeScript. Coincidieron las 130 declaraciones del paquete npm intacto. Se rechazó una copia a la que le faltaba una exportación de solo tipo de Rendering.

<a id="機能別apiの型宣言を配布検査で照合"></a>
## Comprobar las declaraciones de tipos de las API agrupadas

La prueba comprueba que los puntos de entrada del paquete npm instalado comparten las declaraciones de la raíz, incluidas las exportaciones de solo tipo. Cotejó 130 declaraciones de ocho grupos en el paquete intacto y rechazó una copia que contenía un tipo de Rendering distinto. [Comprobación de las API agrupadas tras la instalación](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

<a id="portable-dspのc-abiで先読みより短い入力を検証"></a>
## Verificar entradas más cortas que la anticipación con la ABI de C de Portable DSP

Con tres fotogramas de anticipación y uno de entrada, se descartan los tres primeros fotogramas de las salidas de procesamiento y vaciado para obtener un fotograma limitado. La prueba con la biblioteca instalada en Windows alternó búferes planares y entrelazados. [Limitador mediante la ABI de C](../sdk/portable-dsp/README.md)

<a id="reproducibilityの依存先idの診断を統一"></a>
## Unificar los diagnósticos de ID de dependencias de Reproducibility

Para un OSTFP 5.4, la comprobación de recursos indica la ubicación del array si hay ID de dependencia repetidos y la de cada elemento que no es una cadena. JavaScript y Python devuelven los mismos diagnósticos. [Contrato del validador](../sdk/API_REFERENCE.md)

<a id="60-ostfpのスコア検証にメンバーパスを追加"></a>
## Incluir la ruta del miembro al validar la partitura de un OSTFP 6.0

Si una partitura dentro de un OSTFP 6.0 contiene un problema como una referencia a una voz inexistente, la validación devuelve la ruta del miembro según el manifiesto junto con el JSON Pointer. [Contrato del validador](../sdk/API_REFERENCE.md)

<a id="musicxmlの反復記号と括弧の省略を報告"></a>
## Informar de los detalles omitidos de repeticiones y casillas de MusicXML

Cuando se omiten detalles como el adorno de repetición o el texto de las casillas primera y segunda, se informa de la parte, el compás y la posición en la barra de compás. Tanto Core independiente como OSTFP devuelven una conversión parcial con el orden de reproducción solo si se autorizan las omisiones. [Ejemplo de importación de repeticiones](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="musicxmlのテンポ記号で省略される書式を報告"></a>
## Informar del formato omitido en las indicaciones de tempo de MusicXML

La importación del tempo inicial indica la ubicación de origen cuando omite paréntesis, fuentes u otros detalles similares. De forma predeterminada no devuelve un candidato. Con permiso explícito devuelve una conversión parcial con el valor de tempo y la indicación básica. [Ejemplos de importación de MusicXML](../examples/sdk/musicxml-playback/README.md)

<a id="sqliteの確定直後にプロセスが終了した場合を検証"></a>
## Verificar la recuperación tras la salida de un proceso justo después de confirmar una transacción en SQLite

Con los paquetes npm y wheel instalados, el SDK del otro lenguaje pudo volver a abrir el punto de control después de que el proceso de escritura confirmara un evento en SQLite y terminara antes de responder. Reenviar el mismo evento mantuvo intactos la revisión y los bytes guardados. [Procedimiento de auditoría de la distribución](RELEASE_POLICY.ja.md)

<a id="crustプレビューの試験記録を3環境で照合"></a>
## Comparar los registros de pruebas de C++ y Rust en tres plataformas

La agregación de los lectores nativos vuelve a comprobar la plataforma, el commit, los SHA-256 de los registros y binarios y los recuentos de pruebas de Linux, macOS y Windows. [Verificación de los lectores nativos](RELEASE_POLICY.ja.md#native-reader-matrix)

<a id="windowsのmusicxml下限試験を配布報告と照合"></a>
## Cotejar las pruebas de MusicXML en Windows con el informe de distribución

La agregación de CI coteja las versiones de Node.js y Python registradas en las pruebas de versiones mínimas de Windows, los dos resultados de MusicXML y el SHA-256 del informe original de distribución. [Procedimiento de auditoría de la distribución](RELEASE_POLICY.ja.md)

<a id="配布用cとrustで単体スコアの読み取りを検証"></a>
## Verificar la lectura de una partitura independiente con las distribuciones de C++ y Rust

En Windows, proyectos consumidores de C++ y Rust separados del SDK comprobaron posiciones fraccionarias de muestras en un archivo de partitura independiente y el SHA-256 de la grabación. C++ usó un paquete CMake instalado y Rust un crate recién construido. El flujo de distribución incluye las mismas comprobaciones. [Uso de C++](../sdk/cpp/README.md#use-the-installed-c-reader) · [Uso de Rust](../sdk/rust/README.md)

<a id="sdkの対応下限でmusicxmlとsqliteを検証"></a>
## Verificar MusicXML y SQLite en las versiones mínimas de ejecución

Los SDK instalados con Node.js 22.0.0 y Python 3.11.9 generaron resultados de MusicXML idénticos a los de la prueba de distribución. La misma comparación se añadió al flujo de Windows. Los conflictos de guardado y la reapertura con SQLite se verificaron en Node.js 22.13.1. [Procedimiento de verificación de los paquetes distribuidos](../sdk/README.md#隔離した配布物の検証)

<a id="musicxmlの公開範囲と配布apiを照合"></a>
## Comprobar el alcance de MusicXML frente a la API distribuida

El alcance enumera las operaciones de importación de MusicXML por lenguaje. El grupo Conversion instalado expone las funciones requeridas y se volvió a verificar la compatibilidad con los paquetes publicados del SDK 0.12.0. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md)

<a id="保存したclapサイドチェーンを配布sdkで再現"></a>
## Reproducir los ajustes de sidechain CLAP guardados con el SDK distribuido

Las compilaciones Windows de MSVC y LLVM-MinGW reabrieron las curvas de sidechain guardadas por la otra. LLVM-MinGW también verificó ejemplos guardados en Linux y macOS. El renderizado empieza cuando la sonda confirma la restauración del estado nativo. Un estado dañado bloquea el renderizado. [Procedimiento de guardado y reapertura](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

<a id="インストール済みportable-dspでclapを検証"></a>
## Verificar CLAP con Portable DSP instalado

La compilación de LLVM-MinGW en Windows enlazó los módulos CLAP con el paquete Portable DSP instalado. El anfitrión de referencia y el validador independiente se ejecutaron con PATH limitado a los directorios de sistema de Windows. El instrumento CLAP y la ABI de C produjeron la misma salida estéreo en PCM16 y PCM24. [Instrucciones para compilar CLAP](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

<a id="windowsの異なるコンパイラ間でportable-dspのc-abiを照合"></a>
## Verificar la ABI de C de Portable DSP entre compiladores de Windows

Una aplicación C existente enlazada con MSVC y otra enlazada con LLVM-MinGW produjeron la misma salida al sustituir su DLL por la compilada con el otro compilador. La verificación usa el nombre de importación original solo en su directorio de prueba y registra ambos nombres. [Procedimiento de verificación de la ABI de C](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="vst3とclapの状態を配布sdkで照合"></a>
## Verificar el estado de VST3 y CLAP con el SDK distribuido

El wheel distribuido editó por turnos las ganancias VST3 y CLAP y comprobó el PCM después de guardar, reiniciar y deshacer. El paquete npm distribuido abrió ocho archivos OSTFP y verificó que el otro complemento conservaba su estado y que deshacer restauraba el estado anterior. [Procedimiento de verificación de puntos de guardado](../examples/sdk/tools-editing/README.md#verify-vst3-clap-checkpoints)

<a id="配布sdkでvst3の保存と再読込を検証"></a>
## Verificar el guardado y la reapertura de VST3 con el SDK distribuido

La comparación de guardado y reapertura de VST3 usa el mismo SDK instalado en el proceso principal y en los procesos de escritura y reapertura. El host de referencia capturó 11 etapas de Project Sync y siete exportaciones OSTFP, que se verificaron sin conexión. [Procedimiento de verificación de VST3](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

<a id="sdk配布報告でmusicxmlの反復試験を確認"></a>
## Comprobar las pruebas de repetición de MusicXML en los informes de distribución del SDK

Para comprobar un informe de distribución actual se requieren los resultados de las pruebas de importación del tempo inicial y de las repeticiones de MusicXML. La comprobación estándar sigue admitiendo informes históricos con las pruebas registradas en su momento.

<a id="ostfpの反復取り込みをpython-conversion-apiで公開"></a>
## Exponer la importación de repeticiones en OSTFP mediante la API Conversion de Python

Antes de generar el candidato a guardar, se revisan la correspondencia de compases y los miembros afectados. Si el OSTFP tiene grabaciones, cada visita indica su intervalo en el archivo WAVE de origen. [API de importación de repeticiones en OSTFP](../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

<a id="ostfpの反復取り込みをpython-sdkの内部に移設"></a>
## Trasladar la importación de repeticiones OSTFP al SDK de Python

El paquete de Python incluye la validación del archivo, la revisión de los intervalos de grabación y la preparación de candidatos de repetición. Los comandos de referencia de tempo y repetición comparten este código.

<a id="ostfpの反復候補を承認済みの入力から作る"></a>
## Preparar una repetición OSTFP a partir de entradas aprobadas

La implementación de referencia de OSTFP rechaza, antes de abrirlo, un archivo que cambió tras la vista previa y señala los valores que no se pueden representar en JSON. Volver a aplicar un plan existente devuelve los bytes originales del archivo.

<a id="musicxmlの反復をpythonのconversion-apiから取り込む"></a>
## Importación de repeticiones de MusicXML mediante la API Conversion de Python

El wheel incorpora la vista previa y la preparación de un candidato para importar una repetición de MusicXML a un Core independiente existente mediante un mapa explícito. Se conservan las API y los comandos de referencia existentes, y otra aplicación puede usar las funciones de Python. [API de importación de repeticiones](../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

<a id="musicxmlの反復を録音付きostfpでプレビュー"></a>
## Vista previa de una repetición de MusicXML en un OSTFP con grabaciones

Un proyecto con grabaciones PCM WAVE puede previsualizar los fotogramas de origen y el agotamiento de la ventana en cada visita. La preparación del candidato exige la misma vista previa revisada y conserva los bytes del WAV. [Importar repeticiones con grabaciones](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="musicxmlの反復候補をnpmとwheelで照合"></a>
## Verificación de candidatos de repetición de MusicXML con npm y wheel

El SDK de npm abre los candidatos Core y OSTFP producidos con el wheel de Python y comprueba el orden de las notas en ocho visitas y la conservación del WAV. Si cambia el mapa de compases después de la vista previa, Core independiente y OSTFP devuelven el mismo diagnóstico. [Importar una repetición de MusicXML](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="musicxmlの冒頭テンポと同じ位置にある強弱ペダルの省略を報告"></a>
## Aviso de omisión de dinámica y pedal en el tempo inicial de MusicXML

La dinámica de reproducción y las órdenes de pedal del mismo elemento sound que el tempo inicial se registran como omisiones. La conversión estricta no genera un candidato. Si se permiten omisiones, devuelve un candidato de tempo y la ubicación original. [Procedimiento de conversión de MusicXML](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

<a id="rustのcargoアーカイブを外部アプリから利用"></a>
## Uso del archivo Cargo de Rust en una aplicación externa

Las pruebas de grupos de API incluyen una partitura pequeña para poder ejecutarse desde el archivo Cargo local. La verificación de distribución también lee el título y el nombre de la pista desde un proyecto Cargo independiente. [Uso del SDK Rust en otra aplicación](../sdk/rust/README.md#use-the-crate-from-a-separate-application)

<a id="インストールしたc-sdkを外部プロジェクトから利用"></a>
## Uso del SDK C++ instalado desde un proyecto externo

En Windows, un proyecto CMake externo usó el SDK C++ desde otra ubicación para leer archivos OSTFP sin compresión y con Deflate. La configuración que solo incluye el lector ZIP también pasó. La verificación de distribución conserva el registro y el ejecutable del ejemplo externo. [Instalación del SDK C++](../sdk/cpp/README.md#use-the-installed-c-reader)

<a id="ostf-toolsの起動編集記録を配布検証の集約ジョブで照合"></a>
## Verificación de arranque y edición de OSTF Tools en el trabajo de agregación de distribución

Los registros de los tres ejecutores incluyen ahora el sistema operativo de captura. El trabajo de agregación verifica la confirmación de cierre, el guardado, la acción de deshacer y el reinicio tras un conflicto. [Instrucciones de verificación de distribución](RELEASE_POLICY.ja.md)

<a id="外部ホスト検証にostf-toolsの終了応答を追加"></a>
## El cierre de OSTF Tools se añade a la verificación de anfitriones externos

Para Core independiente y OSTFP se verifica la edición y la acción de deshacer tras una confirmación válida, y que el estado se conserva ante un ID incorrecto o un rechazo. La solicitud recibida y la respuesta preparada por la herramienta se conservan para verificarlas de nuevo sin iniciar el anfitrión. [Verificación del arranque y la edición](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="ostf-toolsの接続終了を2つの参考ホストで確認"></a>
## Cierre de OSTF Tools verificado en dos anfitriones de referencia

Cuando la herramienta declara que admite la confirmación de cierre, los anfitriones de referencia de JavaScript y Python esperan su confirmación y salida correcta antes de previsualizar o aplicar la propuesta. Las 14 pruebas de Windows pasaron, incluido el cierre por EOF de las herramientas anteriores. Una confirmación incorrecta o rechazada o un vencimiento del plazo dejaron intactos la partitura, el punto de control SQLite y el estado de deshacer. Queda pendiente la verificación en DAW independientes y otros sistemas operativos. [Comportamiento de los anfitriones de referencia](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="portable-dspのrelease-dllでブロック処理時間を測定"></a>
## Medir el procesamiento de bloques de Portable DSP con la DLL Release

Un programa C independiente en Windows llamó de forma consecutiva a un FIR, un compresor con cadena lateral automatizada y un limitador con anticipación. En tres ejecuciones a 48 kHz con bloques de 256 tramas, la mediana de 20 000 bloques fue de 43,5 a 44,9 µs y el p99 de 138,0 a 148,2 µs. Los recuentos por encima del período de bloque de 5,333 ms fueron 1, 0 y 0. [Medición del montón en la ABI de C](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="portable-dspのdllをまたぐメモリー確保を検証"></a>
## Verificar el uso del montón en la DLL de Portable DSP

Con una compilación Debug de Windows se midieron el retardo, las rampas de ganancia, el FIR, la compresión con cadena lateral y el procesamiento y vaciado del limitador con anticipación mediante la API de C. La prueba observó asignaciones y liberaciones del CRT durante la preparación y destrucción del retardo, y ninguna durante el procesamiento preparado. [Medición del montón en la ABI de C](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="portable-dspのcハンドルを並行処理で検証"></a>
## Verificar manejadores C independientes de Portable DSP en paralelo

Tres hilos procesaron retardos de distinta duración con la ABI de C instalada en Windows. Cada manejador conservó su historial al alternar entre búferes intercalados y planares. Dos programas C anteriores enlazados con la ABI 1 produjeron la misma salida con la DLL de reemplazo. [Usar Portable DSP](../sdk/portable-dsp/README.md)

<a id="musicxml変換結果を配布監査に保存"></a>
## Guardar los resultados de conversión de MusicXML en la auditoría de distribución

La evidencia de distribución conserva los resultados de la conversión del tempo inicial para comprobar que coincidan en Windows, Ubuntu y macOS. Con tres entornos simulados, el verificador detectó resultados ausentes o modificados. [Procedimiento de verificación de la distribución](RELEASE_POLICY.ja.md)

<a id="冒頭テンポ変更後の録音クリップの出力を検証"></a>
## Verificar la reproducción de grabaciones tras cambiar el tempo inicial

Los cinco puntos de guardado OSTFP del host de referencia del SDK aportaron dos WAV cada uno. El motor de otro DAW procesó las diez pistas por separado a 48 kHz y se compararon con las muestras originales. A 100 BPM el inicio de la grabación pasó de la muestra 24 000 a la 28 800, y el de la sobregrabación pasó de la 36 000 a la 43 200. También coincidieron el desplazamiento en la fuente y el silencio final. [Verificación de la reproducción de grabaciones](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="保存済みの再生テンポを使うmusicxml取り込みを検証"></a>
## Verificar la importación de MusicXML con un tempo de reproducción guardado

El caso conserva los 108.125 BPM de un score Core 6.0 válido y añade una marca de negra con puntillo a 90. npm y wheel produjeron bytes idénticos. La entrada y cuatro resultados cumplieron el esquema público de Core. [Verificar el tempo inicial](../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

Un DAW de Windows de otro repositorio abrió archivos Core independientes y OSTFP, cambió la velocidad de seis notas y guardó copias. Al reabrirlas, ambas partituras coincidieron y conservaron la línea de tiempo de reproducción y la indicación de tempo.

En el motor de reproducción sin conexión del mismo DAW se usó un instrumento de prueba que emite un pulso breve por cada Note On. A 48 kHz, una negra a 108.125 BPM situó el pulso en la muestra 26 636. Al conservar la indicación escrita y cambiar el tempo de reproducción a 120 BPM, el pulso pasó a la muestra 24 000. El PCM coincidió antes y después de añadir la indicación y antes y después de guardar en el DAW. Queda por verificar la salida física de audio y la reproducción con instrumentos normales.

<a id="conversionからostfpのスコアを取り出す"></a>
## Extraer el score de OSTFP desde Conversion

Los puntos de entrada de TypeScript y Python exponen la extracción del score. Un proyecto con recursos de audio permitió verificar los bytes del OSTFP original y del score extraído, así como la lista de miembros omitidos. [Arquitectura funcional de API](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)
