<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-023.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-023.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-023.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-023.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[Todos los registros](PROGRESS.md) · 2201–2300

<a id="portable-dspのc音源をチャンネル別バッファに直接レンダーする"></a>
## Renderizar instrumentos C de Portable DSP directamente en búferes por canal

Los instrumentos sinusoidales monofónico y polifónico incorporan API C para búferes separados por canal. El ejemplo externo en C cambia de disposición con dos notas activas y compara ambos canales con la salida entrelazada. También comprueba que el rechazo de búferes solapados o eventos desconocidos conserva el estado de las notas y la salida.

<a id="apple向けc-abiの公開シンボルを公開ヘッダーから生成する"></a>
## Generar las exportaciones de la ABI C de Apple a partir de la cabecera pública

La configuración del enlazador de Portable DSP para Apple usa las declaraciones públicas de `c_api.h`. Una configuración CMake para Darwin en Windows coincidió con las 49 funciones anteriores, leyó una declaración multilínea y detectó declaraciones duplicadas o no reconocidas.

<a id="wavとmcpの音源機能をネイティブ一覧から取得する"></a>
## Descubrir las funciones de los instrumentos WAV y MCP con la biblioteca nativa

Los ejemplos WAV y MCP de voz senoidal, envío a retardo y conjunto de voces consultan los ID de la ABI C para anunciar el corte inmediato y los cambios de ganancia y frecuencia por nota. Las bibliotecas antiguas sin lista usan pruebas de audio aisladas y breves para seleccionar los eventos compatibles.

La lista de símbolos exportados de la biblioteca compartida de Apple incluye la función de capacidades que faltaba en la ejecución anterior de CI en macOS.

<a id="portable-dspの共有ライブラリから処理機能を調べる"></a>
## Descubrir las funciones de procesamiento de la biblioteca compartida de Portable DSP

La ABI de C enumera los ID de capacidades. Una aplicación externa puede mostrar un limitador con anticipación o cambios de tono por nota según la biblioteca cargada. La prueba anterior de pkg-config compiló y ejecutó el ejemplo C en Ubuntu tras mover la instalación a una ruta sin espacios.

<a id="ostf-toolsのアダプター適用範囲を明確にする"></a>
## Aclarar el alcance de los adaptadores de OSTF Tools

El catálogo y el plan excluyen AAX de la especificación, la implementación y las pruebas de adaptadores, y aclaran el identificador existente en Production Session. En Ubuntu falló la comprobación de opciones de pkg-config con espacios. La prueba de reubicación usa ahora una ruta sin espacios, y la guía indica cómo usar CMake si la ruta los contiene.

<a id="pkg-configでインストール済みportable-dspのc-abiを見つける"></a>
## Encontrar la ABI de C instalada de Portable DSP con pkg-config

La ABI de C opcional de Portable DSP instala metadatos pkg-config. Windows verificó una instalación con espacios y rutas personalizadas para bibliotecas y cabeceras, y cotejó la versión con la ABI de la biblioteca en ejecución. La CI de Ubuntu comprueba la detección y compilación después de mover la instalación.

<a id="cmakeでportable-dspの必要なコンポーネントを指定する"></a>
## Seleccionar los componentes instalados de Portable DSP en CMake

El paquete CMake instalado puede exigir la ABI de C opcional durante la configuración. En Windows se instalaron por separado Core y la variante con ABI de C, se compilaron ambos consumidores externos y se verificó el rechazo cuando falta un componente obligatorio.

<a id="試聴で測ったピークをスコア上の位置に対応付ける"></a>
## Relacionar los picos medidos con sus posiciones exactas en la partitura

La escucha de frases informa el Source Tick fraccionario exacto de cada pico medido. Windows cotejó los dos mapas de tempo con cálculos independientes y una prueba con límite fraccionario comprobó que se usa el límite exacto sin redondear.

<a id="フレーズ比較図にスコアのテンポ変更位置を示す"></a>
## Marcar los cambios de tempo en las comparaciones de frases

El SVG de comparación dibuja los marcadores Source Tick de cada partitura en los fotogramas renderizados. Windows comprobó cambios de tempo en posiciones distintas sobre la misma escala de 90 000 fotogramas y el rechazo de marcadores inválidos.

<a id="フレーズ試聴のフレーム位置をスコアのsource-tickに対応付ける"></a>
## Relacionar los fotogramas de una frase con los Source Tick de la partitura

El ejemplo de frases publica los límites de tempo con fotogramas racionales exactos y posiciones redondeadas. En Windows se comprobó un fragmento recortado de 6/8 con cambio de tempo, límites fraccionarios y resúmenes de reloj separados en una comparación MCP.

<a id="フレーズの2つの版でピークとrmsを比較する"></a>
## Comparar los niveles de dos escuchas de frase

La escucha de frases compara la misma selección en dos partituras. En Windows, la comparación de bajo PCM24 coincidió con los WAV guardados por separado y detectó un RMS mayor tras cambiar la velocidad. Se rechazó una segunda partitura con distinta duración.

<a id="フレーズ試聴のピークとrmsを図にする"></a>
## Dibujar picos y RMS de una preescucha de frases

El cliente de frases puede guardar un SVG de las ventanas medidas y mantener el WAV temporal. La prueba PCM24 de Windows cotejó barras y líneas con la medición, incluida la última ventana parcial, y comprobó que se rechaza sobrescribir un SVG existente.

<a id="フレーズ試聴の音量変化を短い区間ごとに測る"></a>
## Medir cómo cambia el nivel durante la escucha de una frase

La escucha de frases ya mide pico, posición del pico y RMS en ventanas consecutivas. En Windows, una escucha de bajo PCM24 de 90000 fotogramas produjo tres ventanas de 24000 y una de 18000 que coincidieron con la inspección del WAV guardado. Se rechazaron las solicitudes con demasiadas ventanas o ancho cero.

<a id="フレーズ試聴を保存せずに長さと音量を測る"></a>
## Medir una escucha de frase sin guardar su WAV

La escucha de frases ya puede medir duración, pico y RMS por canal con el inspector Portable DSP independiente. En Windows, las mediciones temporales PCM16 y PCM24 coincidieron con las de los WAV guardados y se conservaron la partitura y el audio existente.

<a id="フレーズ試聴のwav形式をレンダー前に確認する"></a>
## Consultar la salida WAV antes de renderizar una frase

La escucha de frases puede consultar el formato WAV anunciado por el grupo de voces MCP. En Windows, los datos PCM16 y PCM24 coincidieron con el resultado real y la consulta conservó la partitura y cualquier WAV existente.

<a id="ノートから音を合成する前にwav出力形式を確認する"></a>
## Consultar el formato WAV antes de sintetizar notas

Las tres herramientas WAV de síntesis sinusoidal publican la codificación según la profundidad solicitada y la etiqueta PCM clásica. En Windows, los valores predeterminados de CLI y las solicitudes MCP para PCM24 empaquetado coincidieron con los encabezados WAV generados.

<a id="c-abiを使う音声処理のwav形式を事前に確認する"></a>
## Consultar los formatos WAV de los efectos de la ABI de C

Los efectos WAV de la ABI de C publican los anchos admitidos y la codificación de salida en CLI y MCP. En Windows con Python 3.12, la prueba de filtro pasabanda por MCP procesó los tres anchos extensibles y comparó el formato anunciado con los encabezados WAV escritos.

<a id="wavを組み合わせる前に2つの入力の互換性を確認する"></a>
## Comprobar la compatibilidad de entrada antes de combinar WAV

La herramienta WAV independiente publica los campos que deben coincidir para la unión estéreo y la concatenación. La prueba de MCP en Windows inspeccionó ambos archivos y comprobó que la unión estéreo rechaza cantidades distintas de fotogramas mientras que la concatenación las acepta.

<a id="portable-dspのwav処理を呼ぶ前に出力形式を確認する"></a>
## Consultar la salida WAV de Portable DSP antes de ejecutar una operación

Las operaciones que escriben WAV publican la etiqueta de formato, los canales y el mapa de codificaciones en el CLI, la herramienta JSON local y MCP. Una entrada con 24 bits válidos en 32 produce PCM24 clásico empaquetado. Las pruebas de Windows compararon la información publicada con los encabezados WAV generados.

<a id="portable-dspのwavツールで有効ビット数と格納幅を照会する"></a>
## Consultar los bits válidos de WAV por ancho de contenedor en Portable DSP

El CLI WAV independiente y MCP exponen los bits válidos admitidos por ancho de contenedor para PCM entero extensible. Las combinaciones son 16 en 16, 24 en 24 y 24 en 32. Las pruebas de mono y estéreo usaron los metadatos y confirmaron que una entrada con 32 bits válidos no genera salida.

<a id="portable-dspのwavツールで入力のチャンネルマスクを照会する"></a>
## Consultar las máscaras de canal WAV de entrada de Portable DSP

El CLI WAV independiente y MCP publican las máscaras de entrada WAVE_FORMAT_EXTENSIBLE admitidas. Mono indica 4 y estéreo indica 3. Las operaciones solo estéreo y la unión estéreo con entradas mono anuncian las configuraciones aplicables. Las pruebas de Windows en CLI y MCP confirmaron que una máscara no admitida no crea archivo de salida.

<a id="外部daw向けにmcp再オープンの検証手順を追加"></a>
## Añadir evidencia de reapertura MCP para un DAW externo

Un verificador sin conexión comprueba las respuestas externas MCP y dos OSTFP exportados. Verifica las propuestas válidas antes del bloqueo, la identidad de la sesión nueva, los estados vinculados de ambos dispositivos y los bytes exactos del OSTFP ganador. La referencia de Windows ejecutó ambos modos de diario SQLite. Sigue pendiente una medición en un DAW independiente.

El verificador externo también cubre una sesión MCP cerrada tras fallar la reversión nativa. Comprueba que la conexión anterior no pueda descubrir, leer ni editar y que la nueva conserve el último OSTFP. La referencia de Windows verificó ambos casos con el diario de reversión de SQLite y WAL.

El verificador también cubre una sesión MCP cerrada cuya escritura no llegó a confirmarse. Compara los OSTFP anterior, posterior al cierre y reabierto, y comprueba que el valor reabierto coincida con el original. La referencia de Windows probó el diario de reversión de SQLite y WAL.

La evidencia externa verifica una aplicación nueva y su reversión tras reabrir. Los recibos y catálogos muestran valores y revisiones. El verificador comprueba que solo cambie el estado guardado del dispositivo objetivo y que la reversión restaure exactamente el OSTFP reabierto. La referencia de Windows verificó ambos modos de diario de SQLite.

El verificador externo también compara byte por byte los miembros OSTFP no editados, como el Score y el audio grabado. La referencia de Windows rechazó un OSTFP válido con un Score o un WAV modificado aun después de actualizar los resúmenes.

El verificador MCP externo también compara ajustes ajenos a la edición dentro del manifiesto y de la sesión de producción. Los cambios se limitan al resumen y a la longitud del estado objetivo y al resumen resultante de la sesión de producción. Se aceptó reformatear JSON, pero se rechazó cambiar la ganancia de otro canal o el título del manifiesto.

<a id="応答前に別の保存が入っても二つの成功記録を保つ"></a>
## Conservar ambos recibos si un guardado más reciente precede a la respuesta

La prueba confirmó una aplicación, otro guardado desde una conexión distinta y luego perdió la primera respuesta. La sesión MCP anterior requirió reapertura al fallar la restauración nativa. La nueva sesión cargó el OSTFP y el valor más recientes. El almacenamiento conservó ambos recibos y la reversión de la aplicación anterior no pudo sobrescribir el OSTFP más reciente. VST3 y CLAP para Windows pasaron con el diario de reversión de SQLite y WAL.

La corrección impide la vista previa en otro plug-in cuando la restauración nativa se completa pero aún es necesario reabrir el proyecto. Todas las instancias devuelven el mismo resultado de reapertura en nuevas vistas previas y aplicaciones, y el último catálogo sigue disponible. VST3 y CLAP en Windows pasaron con el diario de reversión de SQLite y WAL.

<a id="mcpの再接続で失敗した編集の応答記録を照合する"></a>
## Comprobar el recibo de una edición interrumpida tras reconectar MCP

Tras fallar tanto el guardado de la aplicación como la reversión nativa, se cerró el proceso MCP y un nuevo anfitrión abrió el mismo OSTFP. La aplicación fallida no tenía recibo de éxito y se rechazaron las propuestas dirigidas a la sesión anterior. Una nueva propuesta se pudo guardar y su reversión restauró byte por byte el OSTFP anterior. La prueba con VST3 y CLAP en Windows pasó con el diario de reversión de SQLite y WAL.

Cuando fallaron el guardado de la reversión y la restauración nativa, la reconexión MCP conservó la aplicación ya confirmada y su OSTFP. El almacenamiento contenía el recibo de la aplicación y ningún recibo de reversión exitosa. La conexión MCP nueva no heredó las respuestas ni el historial de reversión anteriores. Pasaron el diario de reversión de SQLite y WAL.

<a id="適用undoの保存に失敗し復元できないセッションを閉じる"></a>
## Cerrar la sesión si no se puede revertir una aplicación o reversión fallida

Si fallaba un guardado de aplicación o reversión y el plug-in nativo no podía volver al estado anterior, el anfitrión de referencia lanzaba una excepción y mantenía abiertos el catálogo y Project Sync. Ahora devuelve reopen-required y cierra los clientes y las suscripciones existentes. Pasaron ocho casos nativos de aplicación y reversión en VST3 y CLAP para Windows, con valores recuperados del último OSTFP confirmado.

Ocho casos de aplicación y reversión de VST3 y CLAP en Windows confirmaron la misma respuesta de reapertura y cierre si falla la reversión tras revocar la escritura entre la preparación nativa y el guardado. Las pruebas MCP de reversión correcta también pasaron con el diario de reversión de SQLite y WAL.

<a id="閉じたセッションから外部クライアントが編集できないことを確認"></a>
## Verificar que un cliente externo no pueda editar una sesión cerrada

Un cliente ya conectado por tubería JSON comprobó seis respuestas. Tras el cierre recibió una lista de instancias vacía y un catálogo nulo, y se denegaron la vista previa, la aplicación, la búsqueda de recibos y la reversión. Los cuatro casos de VST3 y CLAP nativos en Windows también coincidieron con el esquema JSON publicado.

<a id="プラグイン状態を復元できないときはセッションを閉じる"></a>
## Cerrar la sesión si falla la reversión del estado del plug-in

La prueba inyectó un fallo de adaptador tras restaurar un valor booleano o una opción, seguido de un fallo de reversión. El anfitrión de referencia cerró el acceso al catálogo, a la edición y a las suscripciones existentes de Project Sync. Una sesión nueva reabrió el OSTFP y recuperó los valores y el audio de ambas instancias. Pasaron cuatro casos de VST3 y CLAP nativos en Windows.

<a id="再同期中に新しい保存があれば最新のostfpを開き直す"></a>
## Reabrir el OSTFP más reciente si otro guardado adelanta a la recarga

Otro anfitrión guardó una revisión más reciente mientras un plug-in nativo cargaba un valor booleano o una opción. El anfitrión restauró el estado nativo y el audio anteriores sin publicar la revisión superada. Una sesión nueva reabrió el OSTFP y verificó que los valores tipados y el audio de ambas instancias coincidían con el último guardado. Pasaron cuatro casos VST3 y CLAP en Windows.

<a id="プラグイン状態の取り込みに失敗しても再試行できる"></a>
## Reintentar una recarga fallida del estado del plug-in

La prueba simuló que un adaptador informa de un fallo tras cargar el estado nativo. El anfitrión recuperó el estado y el audio anteriores. Conservó el OSTFP guardado y la revisión de Project Sync y solo publicó una nueva revisión al completarse el reintento. Pasaron cuatro casos nativos VST3 y CLAP de Booleanos y opciones en Windows.

<a id="保存直前に競合したプラグイン編集を取り消す"></a>
## Revertir una edición de plug-in que pierde al guardar

Un segundo anfitrión guardó una reversión tras la escritura de un valor booleano o de una opción en el plug-in del primero. Se rechazó la primera edición, se restauraron el estado nativo y el audio y se conservó el OSTFP guardado. La edición rechazada no dejó recibo ni reversión activa. La conciliación cargó la reversión del segundo anfitrión. Pasaron cuatro casos nativos VST3 y CLAP en Windows. El conflicto anterior durante la confirmación pasó los dos casos nativos AUv3 en la integración continua de macOS.

<a id="保存の競合後に型付きのプロジェクト状態を再同期"></a>
## Resincronizar el estado tipado del proyecto tras un guardado concurrente

Se conservó el guardado anterior del otro anfitrión. La propuesta en espera se rechazó sin escritura nativa, guardado ni recibo. Se verificaron Project Sync y el audio tras la conciliación en cuatro casos nativos VST3 y CLAP y en AUv3 simulado.

<a id="真偽値選択肢の編集をostfpに保存して照合"></a>
## Guardar y verificar cambios booleanos y de opciones en OSTFP

Cuatro pruebas nativas de VST3 y CLAP en Windows verificaron la reapertura del OSTFP editado, la conservación de tipos en Project Sync, el estado y audio del otro dispositivo y la restauración exacta del ZIP al deshacer. Ambos casos nativos de AUv3 pasaron las mismas comprobaciones de guardado, reapertura y reversión en CI de macOS.

<a id="auv3の真偽値選択肢の参照試験を追加"></a>
## Añadir la reproducción de referencia AUv3 para booleanos y opciones

El adaptador asigna valores de ganancia existentes a booleanos y opciones. La prueba comprueba la edición y su reversión en el anfitrión común, la restauración en otra instancia y que el PCM del otro dispositivo se mantenga. En Windows pasaron la secuencia AUv3 simulada y las cuatro pruebas nativas de VST3 y CLAP. Ambos casos de AUv3 nativo pasaron en CI de macOS.

<a id="配布ciで検出したapi例の行リンクを再生成"></a>
## Regenerar los enlaces de línea de los ejemplos de API detectados en CI

La comprobación del canal externo desplazó las líneas de los ejemplos en la referencia de API de Python. Se regeneraron los enlaces con Python 3.13.9, la versión de CI, y se actualizaron las cuatro ediciones.

<a id="共通ホストで真偽値と選択肢の編集undoを検証"></a>
## Verificar los cambios booleanos y de opciones y su reversión en el anfitrión común

Se conectaron las ediciones booleanas y de opciones de VST3 y CLAP al anfitrión común del canal JSON. Cuatro pruebas nativas confirmaron la restauración de valores y audio, la ausencia de escrituras duplicadas durante los reintentos y la restauración en otra instancia.

<a id="編集の前にプラグイン一覧とカタログの一致を確認"></a>
## Comprobar el descubrimiento de complementos con su catálogo antes de editar

Los clientes de referencia cotejan el ID de instancia, el formato y el ID de producto, y comparan la revisión del proyecto entre ambos dispositivos. Se rechazaron cinco discrepancias antes de editar. Las pruebas de canal y MCP con VST3 y CLAP en Windows verificaron la edición y su reversión.

<a id="プラグイン一覧の応答スキーマを共通化"></a>
## Compartir el esquema de respuesta de la lista de instancias

Se publicó el formato de la respuesta de lista en el canal JSON y MCP. Pasaron la prueba de canal del anfitrión JavaScript de referencia y la reproducción MCP nativa de VST3 y CLAP en Windows.

<a id="ostf-toolsのプラグイン形式の対象を更新"></a>
## Actualizar los formatos de complementos de OSTF Tools

El desarrollo abarca VST3, CLAP y AU. Se retiró AAX de la propuesta y la hoja de ruta.

<a id="直接組み立てたostf-tools提案の改訂を検証"></a>
## Validar la revisión de una propuesta de OSTF Tools construida directamente

Se corrigió la aceptación de revisiones booleanas en Python. TypeScript y Python coincidieron en siete casos de revisión de propuestas directas y en las comprobaciones existentes.

<a id="overviewに音楽生成とプラグイン設定の図を追加"></a>
## Ilustrar la generación musical y los ajustes de complementos en la vista general

Las cuatro ediciones muestran cómo Music Generation crea y adopta candidatos, y cómo el anfitrión carga VST3, CLAP o AUv3 y permite consultar, aplicar, guardar y deshacer cambios de parámetros.

<a id="sdk-0120の正式公開"></a>
## Publicación del SDK 0.12.0

Las pruebas de distribución pasaron en Windows, Ubuntu y macOS. Se descargaron los cinco archivos de GitHub Releases y se comprobó que sus tamaños y sus hashes SHA-256 coincidían con los verificados antes de la publicación. [Registro de publicación del SDK 0.12.0](../../../releases/receipts/SDK-0.12.0.json)

<a id="sdk-0120の公開準備"></a>
## Preparación de la publicación del SDK 0.12.0

Se actualizaron las cuatro ediciones y la vista general, y se regeneró la referencia de API a partir de las declaraciones públicas. La compilación y la comprobación de tipos de TypeScript, 145 pruebas JavaScript y 116 pruebas Python pasaron en local. El siguiente paso es comprobar la distribución desde el commit de publicación y los archivos de GitHub.

<a id="同じチャンネルのvst3-2台を実際に保存して照合する"></a>
## Verificar dos instancias VST3 guardadas en un canal

La prueba de Windows usó dos instancias de un producto VST3 y verificó ocho OSTFP con ambos dispositivos en el mismo canal, en ejecución y sin anfitrión. Se detectó un informe que intercambiaba los ID de dispositivo de forma consistente. El lanzamiento formal sigue en pausa.

<a id="同一製品のauv3を2台挿した場合の保存状態を検査する"></a>
## Comprobar el estado guardado de dos instancias del mismo producto AUv3

La prueba de macOS con dos instancias de un mismo producto AUv3 solicita ahora ocho exportaciones OSTFP. Una prueba sintética con ambos dispositivos en el mismo canal detectó la asignación errónea de estados al intercambiar sus vinculaciones. El lanzamiento formal sigue en pausa.

<a id="auv3とclapの保存状態をmacosとubuntuで照合する"></a>
## Comprobar el estado guardado de AUv3 y CLAP en macOS y Ubuntu

Se configuró la prueba de referencia AUv3 y CLAP en macOS para exportar ocho OSTFP, incluidos los guardados intermedios, y Ubuntu para volver a verificar el estado por dispositivo. El lanzamiento formal sigue en pausa.

<a id="編集対象以外のプラグイン状態が変わらないことを照合する"></a>
## Verificar que el estado guardado solo cambia en el dispositivo editado

VST3 y CLAP en Windows exportaron OSTFP antes de la primera aplicación y justo después de la segunda. La ejecución y la verificación sin anfitrión confirmaron que cada edición solo cambia el estado nativo del destino. Las pruebas rechazaron cambios indebidos. El lanzamiento formal sigue en pausa.

<a id="sqliteから書き出したostfpをオフラインで検証する"></a>
## Verificar sin anfitrión las exportaciones OSTFP de SQLite

El anfitrión de referencia VST3 y CLAP de Windows exportó seis OSTFP guardados en SQLite. Las vinculaciones se verificaron en ejecución y sin anfitrión. Se rechazaron una exportación ausente y un OSTFP de otra etapa. El lanzamiento formal sigue en pausa.

<a id="直接保存したostfpからデバイスの紐付けを確認する"></a>
## Verificar las vinculaciones de dispositivos en archivos OSTFP directos

El verificador compara los identificadores que declara el anfitrión externo con Production en el OSTFP guardado directamente. La prueba VST3 y CLAP en Windows confirmó la identidad del producto y el estado nativo vinculado. El lanzamiento formal sigue en pausa.

<a id="外部ホストのカタログ応答を操作前に検証する"></a>
## Validar las respuestas de catálogo del anfitrión externo antes de seguir

El verificador de conformidad del anfitrión externo aplica las mismas reglas a respuestas de catálogo en ejecución y a evidencias grabadas. Los miembros JSON duplicados, los catálogos incompatibles y las respuestas para otra instancia impiden la siguiente solicitud. La prueba de referencia VST3 y CLAP de Windows pasó. El lanzamiento formal sigue en pausa.

<a id="同じostfpを開き直す試験で再試行前にカタログを照合する"></a>
## Validar los catálogos antes del reintento con el mismo OSTFP

La prueba de reapertura del mismo OSTFP verifica ambos catálogos antes de la vista previa y del reintento de una propuesta antigua entre sesiones. Los anfitriones de referencia VST3 y CLAP de Windows superaron la ejecución y la verificación sin anfitrión. El lanzamiento formal sigue en pausa.

<a id="ostf-toolsの再読込後にカタログを照合する"></a>
## Validar los catálogos de OSTF Tools al reabrir

Al reabrir el OSTFP guardado y el checkpoint posterior a deshacer, el verificador comprueba ambos catálogos antes de solicitar un comprobante u otra edición. Los anfitriones de referencia VST3 y CLAP de Windows superaron la prueba. El lanzamiento formal sigue en pausa.

<a id="portable-dspのclapサンプルとゲイン制御を4言語化"></a>
## Revisar en cuatro idiomas los ejemplos CLAP y el control de ganancia de Portable DSP

Se añadió al catálogo en cuatro idiomas el estado CLAP, los búferes planares y el control de ganancia por fotograma. Pasaron once pruebas de anfitrión y validador independiente en los ejemplos CLAP recién compilados en Windows. El lanzamiento formal sigue en pausa.

<a id="portable-dspのwav編集とチャンネル操作を4言語化"></a>
## Revisar en cuatro idiomas la edición WAV y las operaciones de canal de Portable DSP

Se añadieron al catálogo en cuatro idiomas las pruebas de fundidos, recorte, corrección de CC, operaciones de canal, concatenación, inversión temporal, adición de silencio e inversión de polaridad. Pasaron 19 pruebas pertinentes de PCM16 y PCM24 con la CLI WAV actual de Windows. El lanzamiento formal sigue en pausa.

<a id="portable-dspの波形比較切り出し正規化を4言語化"></a>
## Revisar en cuatro idiomas la comparación, extracción y normalización de Portable DSP

Se añadieron al catálogo en cuatro idiomas la extracción en torno a picos, las formas de onda SVG, la comparación antes y después y la extracción y normalización PCM16. El lanzamiento formal sigue en pausa.

<a id="portable-dspの区間別wav測定を4言語化"></a>
## Revisar en cuatro idiomas las mediciones WAV por ventanas de Portable DSP

Se añadió al catálogo en cuatro idiomas la cobertura de Mid/Side, similitud estéreo, desplazamiento de CC, RMS, límites de PCM16, posiciones de pico y extracción. El lanzamiento formal sigue en pausa.

<a id="インストール済みc-abiからwav処理と解析を照合する"></a>
## Verificar el procesamiento y análisis WAV con la ABI de C instalada

Se añadieron entradas en cuatro idiomas sobre ganancia y retardo fijos desde Python y análisis de la salida mediante MCP. Las pruebas con la DLL actual de Windows cotejaron el filtrado PCM24 y el análisis WAV en otro proceso. El lanzamiento formal sigue en pausa.

<a id="portable-dspのc-abiとフィルターの対応範囲を4言語化"></a>
## Revisar en cuatro idiomas la cobertura de la ABI de C y los filtros de Portable DSP

Se añadieron al catálogo en cuatro idiomas la ganancia y el retardo fijos, el filtro pasa bajos de un polo, el bicuadrático, el FIR y el soporte mediante C, Python y MCP. El lanzamiento formal sigue en pausa.

<a id="portable-dspのwav入出力と外部接続を4言語化"></a>
## Revisar en cuatro idiomas el uso de WAV y clientes externos de Portable DSP

Se añadieron al catálogo en cuatro idiomas las pruebas de ganancia WAV independiente, consulta de capacidades de la CLI, clientes Python, JSON local y MCP, y análisis WAV. El lanzamiento formal sigue en pausa.

<a id="トラックフリーズの保存と解除の検証記録を4言語化"></a>
## Revisar en cuatro idiomas las pruebas de guardado y descongelación

Se añadieron al catálogo en cuatro idiomas las pruebas de rerenderizado, reemplazo y descongelación de todas las pistas. Las referencias Node.js y Python coincidieron en 16 etapas guardadas y tres conflictos de guardado. El lanzamiento formal sigue en pausa.

<a id="sdk対応範囲計画の同時保存とトラックフリーズを4言語化"></a>
## Revisar guardado concurrente y congelación en cuatro idiomas

El catálogo de cuatro idiomas incorpora la comprobación sin conexión de evidencias de Project Sync, conflictos con un mismo ID, el perfil de edición y la verificación de congelación de pistas. La publicación formal sigue en espera.

<a id="編集送信前に2台の開始時カタログを照合する"></a>
## Comprobar ambos catálogos iniciales antes de enviar una edición

El verificador de checkpoints de OSTF Tools comprueba que ambos dispositivos de un nuevo proceso anfitrión correspondan al mismo proyecto y tengan la revisión y las ganancias iniciales esperadas antes de la primera edición. Las referencias VST3 y CLAP de Windows superaron las pruebas de guardado, reapertura, deshacer y verificación de evidencias. El lanzamiento formal sigue en pausa.

<a id="sdk対応範囲計画の音高専用購読とwal保存競合を4言語化"></a>
## Revisar suscripciones de solo altura y conflictos WAL en cuatro idiomas

El catálogo de cuatro idiomas incorpora el cambio a suscripciones de solo altura, el guardado de título y velocidad, los conflictos y reintentos WAL y la comprobación de permisos tras reabrir. La publicación formal sigue en espera.

<a id="sdk対応範囲計画のローカル通信とwalのundoredoを4言語化"></a>
## Revisar transporte local y deshacer y rehacer con WAL en cuatro idiomas

El catálogo de cuatro idiomas incorpora edición por canal local y MCP, restauración del valor inicial AU y pruebas de guardado, deshacer, rehacer y ámbito de avisos en WAL. La publicación formal sigue en espera.

<a id="sdk対応範囲計画の保存引き継ぎとsqlite分離を4言語化"></a>
## Revisar guardado entre procesos y aislamiento SQLite en cuatro idiomas

El catálogo de cuatro idiomas incorpora pruebas de traspaso de ediciones guardadas entre lenguajes, recuperación de recibos, aislamiento de lectura en SQLite y reversión en WAL. La publicación formal sigue en espera.

<a id="sdk対応範囲計画の遅延通知とビュー生成の復旧を4言語化"></a>
## Revisar avisos tardíos y recuperación de vistas en cuatro idiomas

El catálogo de cuatro idiomas incorpora las pruebas de avisos tardíos y rechazo de respuestas obsoletas de Project Sync, reintentos tras fallar la proyección y estado guardado al deshacer o rehacer. La publicación formal sigue en espera.

<a id="sdk対応範囲計画のproject-sync再接続と競合を4言語化"></a>
## Revisar reconexiones y conflictos de Project Sync en cuatro idiomas

El catálogo de cuatro idiomas incorpora las pruebas de recarga y sustitución de suscripciones, avisos y respuestas tardíos, propuestas tras reconectar y conflictos de guardado después de rehacer. La publicación formal sigue en espera.

<a id="sdk対応範囲計画の共有セッションとproject-syncを4言語化"></a>
## Revisar sesiones compartidas y Project Sync en cuatro idiomas

El catálogo en cuatro idiomas incorpora reintento y recuperación de OSTFP con audio, sustitución de permisos de suscripción, actualización de instantáneas Project Sync y recarga que conserva revisiones de almacenamiento. La publicación formal sigue en espera.

<a id="sdk対応範囲計画のclap音源とdaw拡張接続を4言語化"></a>
## Revisar instrumentos CLAP y conexión de extensiones DAW en cuatro idiomas

El catálogo de cuatro idiomas incorpora las pruebas de anfitrión CLAP, la conexión de IA y la recuperación tras cancelar, y la sesión compartida y el guardado SQLite de extensiones DAW. La publicación formal sigue en espera.

<a id="sdk対応範囲計画の独立音源とボイスプールを4言語化"></a>
## Revisar instrumentos independientes y conjuntos de voces en cuatro idiomas

El catálogo de cuatro idiomas incorpora las pruebas de instrumentos senoidales autónomos, conjuntos de voces, enrutamiento con retardo, ABI C, Python y MCP. La publicación formal sigue en espera.

<a id="sdk対応範囲計画のコンプレッサーと先読みリミッターを4言語化"></a>
## Revisar compresión y limitación con anticipación en cuatro idiomas

El catálogo en cuatro idiomas incorpora las pruebas de compresión autónoma, conversión de Source Tick a fotogramas, recorte, anticipación y latencia en WAV, MCP y CLAP. La publicación formal sigue en espera.

<a id="sdk対応範囲計画のフレーズ試聴とostfp保存を4言語化"></a>
## Revisar preescucha de frases y guardado OSTFP en cuatro idiomas

El catálogo de cuatro idiomas incorpora generación de varios compases, selección de tramos, partes y velocidades, preescucha PCM24 y OSTFP, y verificación del guardado que conserva los ajustes de producción. La publicación formal sigue en espera.

<a id="sdk対応範囲計画のオフライン生成とprovider連携を4言語化"></a>
## Revisar generación sin conexión y Providers en cuatro idiomas

El catálogo en cuatro idiomas incorpora armonía menor, melodía, bajo, ritmo y frases por compás, intercambio con Providers locales y preescucha del resultado generado. La publicación formal sigue en espera.

<a id="sdk対応範囲計画のwavフィルターとオフライン生成を4言語化"></a>
## Revisar filtros WAV y generación sin conexión en cuatro idiomas

El catálogo en cuatro idiomas incorpora formatos y mediciones de filtros WAV, la comparación OSTFP del ecualizador de campana y los registros de compás, final y semilla de la generación de armonía y ritmo sin conexión. La publicación formal sigue en espera.

<a id="sdk対応範囲計画のfirと単体フィルター処理を4言語化"></a>
## Revisar FIR y filtros autónomos en cuatro idiomas

El catálogo de cuatro idiomas incorpora recursos FIR y formatos WAV, comparaciones con 5.4, limitación y compresión y pruebas de filtros autónomos. La publicación formal sigue en espera.

<a id="sdk対応範囲計画の保存点同期と演奏順の対応を4言語化"></a>
## Revisar en cuatro idiomas la sincronización de puntos guardados y el orden de reproducción

El catálogo de cuatro idiomas incorpora evidencia de actualización y conflicto de puntos, consultas de reproducción y notas por versión del SDK, identificación de recursos en C++ y Rust y cobertura de Portable DSP. La publicación formal sigue en espera.

<a id="sdk対応範囲計画のオートメーションと保存レーンを4言語化"></a>
## Revisar en cuatro idiomas la automatización y los carriles guardados

El catálogo de cuatro idiomas incorpora pruebas de propuestas por pasos, inserción y eliminación de puntos guardados, sincronización tras conflictos y pruebas nativas de cambios de tempo y desplazamiento de la posición de reproducción. La publicación formal sigue en espera.

<a id="sdk対応範囲計画の初回保存復旧と型付き編集を4言語化"></a>
## Revisar en cuatro idiomas la recuperación del primer guardado y las ediciones tipadas

El catálogo de cuatro idiomas incorpora pruebas de recuperación del primer guardado interrumpido, sincronización tras conflictos, revisión de ediciones guardadas y deshacer, y valores booleanos y opciones en CLAP y VST3. La publicación formal sigue en espera.

<a id="sdk対応範囲計画のmcp保存undoと中断復旧を4言語化"></a>
## Revisar en cuatro idiomas el guardado y deshacer por MCP y la recuperación

El catálogo de cuatro idiomas incorpora las pruebas del guardado denegado al revocar permisos, reintento de deshacer, guardado directo de OSTFP y recuperación tras interrupciones, y revisión de evidencia sin conexión. La publicación formal sigue en espera.

<a id="sdk対応範囲計画の操作権限と混在形式の検証記録を4言語化"></a>
## Revisar permisos y pruebas entre formatos en cuatro idiomas

El catálogo de cuatro idiomas incorpora pruebas de actualización de catálogos, permisos para propuestas y deshacer, reintentos y combinaciones de VST3, CLAP y AUv3. La publicación formal sigue en espera.

<a id="sdk対応範囲計画のportable-dspとカタログ更新を4言語化"></a>
## Revisar Portable DSP y la actualización del catálogo en cuatro idiomas

El catálogo en cuatro idiomas incorpora las pruebas de ABI C y preescucha MCP de Portable DSP, actualización de catálogos VST3 y CLAP, y propuestas y deshacer sujetos a permisos y revisiones. La publicación formal sigue en espera.

<a id="sdk対応範囲計画のmcpとオフライン音声処理を4言語化"></a>
## Revisar MCP y el procesamiento sin conexión en cuatro idiomas

El catálogo de cuatro idiomas incorpora las pruebas de guardado AUv3 por MCP, pasos y rampas temporizados, recuperación de PCM por fragmentos y preescucha con Portable DSP autónomo. La publicación formal sigue en espera.

<a id="sdk対応範囲計画の状態復元とauv3の検証記録を4言語化"></a>
## Revisar en cuatro idiomas el estado restaurado y las pruebas AUv3

El catálogo en cuatro idiomas incorpora las pruebas de guardado y recarga de estados, parámetros tipados, edición inmediata AUv3 y deshacer con SQLite. La publicación formal sigue en espera.

<a id="sdk対応範囲計画のプラグイン編集と保存の検証記録を4言語化"></a>
## Revisar las pruebas de edición y guardado de plug-ins en cuatro idiomas

El catálogo de cuatro idiomas incorpora pruebas de edición de uno o varios plug-ins, suscripciones de Project Sync, guardado y recarga de OSTFP y reversión ante conflictos. La publicación formal sigue en espera.

<a id="独立dawでostf-toolsの保存とundoを照合する手順を追加"></a>
## Documentar la comprobación de guardado y deshacer de Tools en un DAW independiente

Las cuatro guías describen la entrada de referencia y las responsabilidades del adaptador para DAW independientes. Las comprobaciones mixtas de revisión 6 pasaron guardado, reinicio y deshacer en Windows y macOS. Falta verificar un DAW independiente. El lanzamiento formal sigue en pausa.

<a id="ostf-toolsの初回適用前に保存先のデバイスを照合"></a>
## Verificar los vínculos de dispositivo antes del primer Apply de Tools

Las pruebas del primer Apply y del fallo de guardado comprueban el listado y los ID de dispositivo guardados antes de enviar propuestas. VST3 y CLAP en Windows superaron el guardado y la reproducción de la evidencia de revisión 6, que rechazó las trazas con los dos vínculos intercambiados. También se verificó la evidencia de revisión 5. El lanzamiento formal sigue en pausa.

<a id="ostf-toolsの再起動試験で提案前の公開範囲を照合"></a>
## Verificar las instancias visibles antes de proponer tras un reinicio de Tools

Las dos sesiones de la reapertura del mismo punto guardado comprueban el listado antes de enviar propuestas. VST3 y CLAP en Windows superaron el guardado y la reproducción de la evidencia de revisión 5. Ambas sesiones rechazaron una instancia adicional. También se verificó el orden de solicitudes de la revisión 4. El lanzamiento formal sigue en pausa.

<a id="ostf-toolsのauv3clap混在試験で公開範囲を検査"></a>
## Verificar las instancias visibles en la prueba mixta de AUv3 y CLAP

La CI anterior de Windows superó las comprobaciones de guardado y evidencias de VST3 y CLAP. La prueba mixta de AUv3 y CLAP incorpora la verificación de instancias visibles, y Linux vuelve a comprobar la evidencia generada en macOS. Los resultados de CI de este cambio están pendientes. El lanzamiento formal sigue en pausa.

<a id="ostf-toolsの保存試験で公開インスタンスを照合"></a>
## Verificación de las instancias visibles en la prueba de guardado de OSTF Tools

El verificador común incorpora una opción para limitar el listado a dos instancias. La prueba de referencia de JavaScript y la revisión de evidencias detectaron instancias adicionales en el descubrimiento inicial y tras reiniciar después de deshacer. Falta verificar un DAW independiente. El lanzamiento formal sigue en pausa.

<a id="sdk対応範囲計画のpcm24処理とclapノート音量を4言語化"></a>
## Revisar PCM24 y volumen por nota CLAP en el plan de cobertura

Se incorporaron al catálogo en cuatro idiomas la inversión de polaridad WAV, corrección DC, contenedores PCM24, extracción, concatenación, factor de cresta y volumen por nota CLAP. La publicación formal seguía en espera.

<a id="sdk対応範囲計画の冒頭の検証記録を4言語化"></a>
## Traducir en cuatro idiomas la evidencia inicial del plan de cobertura

Se incorporaron al catálogo en cuatro idiomas las comprobaciones iniciales de WAV autónomo, respuestas de OSTF Tools y consulta de guardados de Distributed Session. La publicación formal seguía en espera.

<a id="ライセンス方針とサンプル一覧の翻訳を補完"></a>
## Completar las traducciones de licencias y del índice de ejemplos

Las cuatro ediciones incorporan los avisos de licencia de Portable DSP y del ejemplo CLAP, y el acceso a ejemplos de sesiones OSTF externas. La publicación formal seguía en espera.

<a id="ostf-toolsの応答検証と複数形式の試験手順を4言語化"></a>
## Revisión de respuestas y pruebas multiformato de OSTF Tools en cuatro idiomas

Se regeneraron en cuatro idiomas los esquemas de respuesta de Parameter Catalog y las pruebas de referencia con VST3, CLAP y AUv3. La publicación formal seguía en espera.

<a id="進捗アーカイブ021の全100件を4言語の索引に掲載"></a>
## Incluir las 100 entradas del archivo 021 en los cuatro índices

Se tradujeron los registros 2093–2100 sobre reverificación de SDK, comprobación de entrada WAV en Portable DSP y generación de cuatro compases tras una introducción. Las 100 entradas del archivo 021 se incorporaron a los cuatro índices. La publicación formal seguía en espera.

<a id="進捗アーカイブ021の配布sdk54互換出力即時編集を4言語化"></a>
## Revisar distribución, exportación 5.4 y edición inmediata del archivo 021

Los registros 2083–2092 sobre evidencia de distribución y reverificación sin conexión, reproducción FIR compatible con 5.4, descubrimiento de operaciones y perfil de edición inmediata se incorporaron al catálogo en cuatro idiomas. La publicación formal seguía en espera.

<a id="進捗アーカイブ021のマルチフォーマット設計とportable-dsp配布を4言語化"></a>
## Revisar el diseño multiformato y la distribución de Portable DSP del archivo 021

Los registros 2073–2082 sobre diseño multiformato de OSTF Tools, distribución autónoma de Portable DSP y verificación de guardado, reinicio y deshacer en CLAP y VST3 se incorporaron al catálogo en cuatro idiomas. La publicación formal seguía en espera.

<a id="進捗アーカイブ021のtrack-freeze音楽生成musicxmlを4言語化"></a>
## Revisar Track Freeze, generación musical y MusicXML del archivo 021

Los registros 2063–2072 sobre Track Freeze, la API de generación y la verificación de tempo y tiempos de grabación MusicXML se incorporaron al catálogo en cuatro idiomas. La publicación formal seguía en espera.

<a id="進捗アーカイブ021のwalとproject-sync証跡を4言語化"></a>
## Revisar WAL y evidencia Project Sync del archivo 021

Los registros 2053–2062 sobre guardado y sincronización WAL, evidencia VST3, recarga entre procesos y verificación en Linux se incorporaron al catálogo en cuatro idiomas. La publicación formal seguía en espera.

<a id="進捗アーカイブ021の直接保存と中断復旧を4言語化"></a>
## Revisar el guardado directo y la recuperación del archivo 021

Los registros 2043–2052 sobre guardado directo OSTFP, recuperación ante interrupción inicial o de deshacer, reintentos Project Sync y cotejo de recibos se incorporaron al catálogo en cuatro idiomas. La publicación formal seguía en espera.

<a id="進捗アーカイブ021のparameter-catalogとproject-syncを4言語化"></a>
## Revisar el catálogo de parámetros y Project Sync del archivo 021

Los registros 2033–2042 sobre automatización guardada, catálogo, suscripciones y recuperación de Project Sync y contrato multiformato se incorporaron al catálogo en cuatro idiomas. La publicación formal seguía en espera.

<a id="進捗アーカイブ021の承認中の競合と再起動検証を4言語化"></a>
## Revisar conflictos durante la aprobación y reinicios del archivo 021

Los registros 2025–2032 sobre rechazo de propuestas antiguas, conflictos durante la aprobación, reapertura desde la misma versión y renderizado temporizado se incorporaron al catálogo en cuatro idiomas. La publicación formal seguía en espera.
