<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-028.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-028.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-028.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-028.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[Todos los registros](PROGRESS.md) · 2701–2800

<a id="clap削除後のostfpをvst3だけで再読込"></a>
## Reabrir el OSTFP solo con VST3 tras retirar CLAP

Un proceso independiente de Windows recibió solo las rutas de prueba de VST3 y abrió el OSTFP después de retirar CLAP. Restauró la ganancia del 50% de VST3 y la salida mono sin avanzar la revisión guardada. El recurso de estado de CLAP conservó sus bytes originales. Undo en la conexión MCP original restauró el OSTFP exacto. Los cambios son locales.

<a id="エフェクト削除とundoを保存前後でキャンセル"></a>
## Cancelar la retirada de un efecto y Undo antes o después de guardar

La prueba MCP de Windows canceló la retirada de CLAP y Undo justo antes y después de guardar. En ambos modos DELETE y WAL de SQLite, cancelar antes de guardar conservó el archivo y la cadena. Tras guardar, fue posible recuperar el resultado original sin repetir la edición. Undo restauró el OSTFP y el estado nativo originales. El siguiente paso es abrir el proyecto guardado en otro host sin el plug-in retirado. Los cambios son locales.

<a id="パイプとmcpから削除undoを再送"></a>
## Reenviar la retirada de un efecto y Undo por el canal y MCP

El host de referencia de Windows probó la retirada y Undo de un CLAP existente por el canal y desde un proceso MCP separado. Reenviar la solicitud devolvió el resultado original. Se rechazó una propuesta distinta con el mismo ID. Otra conexión y una conexión con permisos revocados no pudieron leer el resultado. Undo restauró el OSTFP byte por byte. El siguiente paso es la cancelación de MCP antes y después de guardar. Los cambios son locales.

<a id="承認したエフェクト削除を参考ホストに反映"></a>
## Aplicar una retirada de efecto aprobada en el host de referencia

El host de referencia en Python para Windows retiró el CLAP aprobado de la cadena guardada y del catálogo activo. Revocar el permiso antes de guardar impidió la retirada. Undo desde la conexión original restauró el mismo ID y estado. La retirada y Undo avanzaron Project Sync una revisión cada uno, y Undo restauró el OSTFP exacto. Se verificó la vista previa por el canal y MCP. El siguiente paso es conectar las escrituras y recuperar resultados al reintentar. Los cambios son locales.

<a id="既存エフェクトをostfpから外しundoで復元"></a>
## Retirar un efecto existente de OSTFP y restaurarlo con Undo

El adaptador de guardado de referencia en Windows retiró un CLAP sin dependencias de la ranura y la lista de dispositivos. Conservó los archivos de estado nativo y sus registros en el Manifest. El guardado volvió a comprobar las referencias y conservó la automatización y la cadena lateral de VST3. Las pruebas verificaron una respuesta de guardado perdida, un guardado concurrente y la restauración exacta de OSTFP con Undo. El siguiente paso es conectar la confirmación del host y la gestión de instancias activas. El lanzamiento formal sigue en pausa.

<a id="既存エフェクトの削除前に参照を検査"></a>
## Comprobar las referencias antes de eliminar un efecto existente

El host de referencia de Windows informó que la automatización y una cadena lateral deshabilitada dirigida a VST3 impedían eliminarlo. Presentó el orden restante para un CLAP sin esas referencias. Rechazó una cadena con dispositivos ocultos, un orden obsoleto y una revisión superada por otra conexión. La vista previa conservó el OSTFP y el estado nativo. El siguiente paso es implementar el guardado condicional y Undo para un efecto sin dependencias. El lanzamiento formal sigue en pausa.

<a id="エフェクト挿入の前後とundo後のpcmを比較"></a>
## Comparar PCM durante la inserción de un efecto y Undo

El host de referencia de Windows procesó las mismas cuatro muestras con un VST3 al 50% de ganancia. Tras guardar la inserción de CLAP, duplicó la salida de VST3 a ambas entradas del CLAP al 75% y comprobó que cada muestra de salida era 0.375 veces la entrada. Un host MCP nuevo produjo los mismos valores al reabrir. Undo restauró la salida mono original. El siguiente paso consiste en inspeccionar las dependencias antes de eliminar un efecto existente. El lanzamiento formal sigue en pausa.

<a id="エフェクト挿入とundoを保存前後でキャンセル"></a>
## Cancelar la inserción de un efecto y Undo antes o después de guardar

En Windows, un cliente MCP independiente canceló la inserción de CLAP y Undo justo antes y después de guardar. Si se canceló antes, se conservaron la revisión, la cadena y el OSTFP y no se registró ningún resultado. Si se canceló después, la conexión original recuperó el resultado y el reintento no repitió el cambio. La prueba pasó en los modos DELETE y WAL de SQLite. El siguiente paso es comparar el audio nativo antes de insertar, tras insertar y tras Undo. El lanzamiento formal sigue en pausa.

<a id="保存した挿入エフェクトを新しいmcpホストで復元"></a>
## Restaurar un efecto insertado y guardado en un nuevo host MCP

En Windows, un host MCP en otro proceso restauró el orden y el ID de instancia desde el OSTFP guardado. La ganancia de CLAP pasó del 100 inicial al 75 guardado. El host de referencia compara el formato y el ID del plug-in con las parejas aprobadas localmente. La conexión nueva no pudo usar la propuesta anterior, el resultado ni Undo. El siguiente paso es comprobar la cancelación de MCP antes y después del guardado. El lanzamiento formal sigue en pausa.

<a id="挿入したエフェクトをostfpに保存しundo"></a>
## Guardar un efecto insertado en OSTFP y deshacerlo

El host de referencia de Windows guardó un CLAP insertado tras un VST3 con su posición en Production Session, su estado nativo y su vinculación en el Manifest. Se conservaron el Score, el WAV, el estado de los dispositivos anteriores y el enrutamiento. Undo restauró el OSTFP original byte por byte. También se probaron una respuesta de guardado perdida y un guardado concurrente. El siguiente paso es abrir el paquete en un nuevo host MCP y restaurar el dispositivo con una factoría autorizada. El lanzamiento formal sigue en pausa. [Pasos para reproducir](../examples/sdk/tools-editing/README.md#save-an-inserted-effect-and-undo-in-ostfp)

<a id="パイプとmcpからエフェクトを挿入しundo"></a>
## Insertar y deshacer efectos mediante el canal y MCP

La aprobación creó una instancia CLAP y Undo la retiró. Reenviar la misma solicitud devolvió su ID y revisión originales sin crearla de nuevo. Las otras conexiones y las que habían perdido el permiso no pudieron consultar el recibo.

<a id="挿入のundoで追加したエフェクトを取り外す"></a>
## Retirar el efecto añadido con Undo de la inserción

El host de referencia liberó solo el CLAP insertado después de comprobar el orden original. Su catálogo desapareció para los clientes conectados y los bytes de estado del VST3 permanecieron intactos. Un fallo de lectura posterior restauró la cadena con el efecto insertado para poder reintentar Undo.

<a id="参考ホストでネイティブclapを挿入"></a>
## Insertar un efecto CLAP nativo en el host de referencia

El host asignó un ID de instancia a la propuesta aprobada y publicó la revisión tras leer la cadena resultante. En Windows insertó CLAP después de VST3. Ante una discrepancia restauró la cadena original y descartó el CLAP preparado.

<a id="挿入候補の取得とエフェクト挿入プレビューを追加"></a>
## Añadir descubrimiento y previsualización de inserción de efectos

El host ofrece efectos por formato e ID de complemento. La previsualización verifica el orden de la cadena y las revisiones de proyecto y catálogo. Se probaron las posiciones inicial y posterior a un efecto existente. Crear una instancia nueva es el próximo paso.

<a id="新しいmcpホストでエフェクト順と状態を再読込"></a>
## Recargar el orden y el estado de los efectos en un host MCP nuevo

El OSTFP guardado restauró el orden de efectos y los estados de VST3 y CLAP. Una conexión nueva pudo cambiar el orden y deshacerlo sin acceso a propuestas ni recibos previos. Si fallaba la restauración de un dispositivo, el host devolvía los dispositivos ya modificados a su estado anterior y cancelaba el inicio.

<a id="エフェクト順の保存前後でmcpキャンセルを検証"></a>
## Verificar la cancelación por MCP antes y después del guardado del orden de efectos

Un cliente MCP externo canceló el cambio de orden y su Undo. Antes de confirmar se conservaron el OSTFP y el orden activo. Tras la confirmación, la conexión original recuperó el recibo. La prueba pasó con SQLite DELETE y WAL.

<a id="エフェクトの並べ替えをostfpへ保存"></a>
## Guardar cambios de orden de efectos en OSTFP

Se guardó el cambio de orden de VST3 y CLAP en Production Session y se verificaron la reapertura y Undo con SQLite DELETE y WAL. Se conservaron el score, el WAV y los estados de complementos. Undo restauró el OSTFP original. Si otra conexión guardaba primero, se conservaba ese OSTFP.

<a id="パイプとmcpから並べ替えundo確定結果を扱う"></a>
## Cambiar el orden, deshacer y consultar recibos mediante el canal y MCP

Con la escritura habilitada, los clientes externos pueden solicitar un cambio de orden o Undo confirmado. Al reenviar la misma solicitud, la conexión original recibe el resultado confirmado sin otra aplicación. Las demás conexiones y las que perdieron acceso no reciben el recibo. La prueba usa una disposición en memoria.

<a id="参考ホストでエフェクトの並べ替えとundoを検証"></a>
## Verificar el orden de efectos y Undo en el host de referencia

Con la aprobación del host, se intercambiaron los efectos existentes en sus ranuras y Undo restauró la cadena original. Una discrepancia en la lectura posterior activó la restauración. Si esta fallaba, se cerraba la conexión. Se probó en el host de referencia en proceso.

<a id="エフェクトの並べ替え案を適用前に検証"></a>
## Validar un cambio de orden antes de aplicarlo

El host comprueba los ID de instancia y el orden anterior contra la cadena completa de la revisión solicitada. Si algún efecto está oculto por los permisos de la conexión, rechaza la propuesta. La previsualización de solo lectura se verificó por el canal y MCP.

<a id="外部接続からエフェクトチェーンを照会"></a>
## Leer la cadena de efectos desde una conexión externa

El canal y MCP devuelven en orden los efectos autorizados para la revisión indicada. Se rechaza una revisión distinta como obsoleta. El host de referencia no ofrece operaciones de edición de la cadena.

<a id="再読込の途中で新しいostfpが保存された場合を検証"></a>
## Verificar un guardado OSTFP más reciente durante la recarga

Durante la restauración de VST3 y CLAP, otra conexión guardó una revisión más reciente. El host de referencia revirtió la restauración de ambos dispositivos, no publicó la revisión intermedia en Project Sync y conservó el OSTFP más reciente.

<a id="再起動したmcpホストで保存済みの一括変更を復元"></a>
## Restaurar cambios por lotes en un host MCP reiniciado

Otro proceso MCP restauró VST3 y CLAP desde OSTFP antes de iniciar nuevas suscripciones de Project Sync. Rechazó la propuesta anterior y no conservó los recibos ni Undo de esa sesión. El nuevo lote y su Undo se reflejaron en el archivo guardado.

<a id="保存前後のmcpキャンセルを一括applyとundoで検証"></a>
## Verificar la cancelación por MCP antes y después de guardar Apply y Undo por lotes

Cancelar antes de confirmar restauró VST3 y CLAP al estado anterior y conservó el OSTFP y su revisión. Tras confirmar, la conexión original pudo consultar el recibo. Los reintentos de Apply y Undo no repitieron la escritura.

<a id="保存済みの次の改訂を両機器へ再読込"></a>
## Recargar ambos dispositivos desde la siguiente revisión guardada

El host de referencia en Windows recargó en VST3 y CLAP el OSTFP guardado por otra conexión. Dos lectores de Project Sync recibieron la misma revisión. Un fallo de restauración revirtió la mezcla activa. Un fallo de publicación pudo reintentarse conservando los estados recargados.

<a id="保存付きのパイプとmcpで一括操作と競合を検証"></a>
## Verificar lotes guardados y conflictos mediante el canal y MCP

Procesos independientes ejecutaron Apply y Undo por lotes y comprobaron el estado guardado de VST3 y CLAP en Windows. Si otra conexión guardaba primero, el lote posterior restauraba los dos dispositivos y conservaba el OSTFP ganador. El próximo paso carga el guardado más reciente en ambos dispositivos.

<a id="global-mixの一括applyとundoをostfp保存に接続"></a>
## Conectar Apply y Undo por lotes de Global Mix con el guardado de OSTFP

El host de referencia guarda el estado de los dos dispositivos antes de publicar la revisión activa. En Windows, una interrupción antes del guardado restauró ambos dispositivos VST3 y CLAP. Si la respuesta se pierde después del guardado, el resultado se recupera mediante SQLite. El host cierra la sesión si no puede verificar el guardado. El próximo paso verifica el host persistente por el canal y MCP.

<a id="global-mixの一括変更を1つのostfp改訂に保存"></a>
## Guardar un lote de Global Mix en una revisión de OSTFP

Los estados de VST3 y CLAP obtenidos con un solo Apply se guardaron juntos y se cargaron en instancias nuevas. Con SQLite en modo DELETE o WAL, Undo desde otro proceso restauró el OSTFP original byte por byte y un reintento no adelantó la revisión. La prueba guarda después de Apply. El próximo paso es conectar el guardado con el Apply por lotes del host.

<a id="パラメーターパイプとmcpでglobal-mixを一括操作"></a>
## Aplicar un lote de Global Mix mediante el canal de parámetros y MCP

En un host de referencia con escritura habilitada, un proceso independiente modificó VST3 y CLAP conjuntamente. Los reintentos y las consultas no causaron escrituras adicionales. Un único Undo restauró los bytes originales de ambos dispositivos. El próximo paso es verificar el guardado y la reapertura de OSTFP. [Prueba reproducible del host de referencia](../examples/sdk/tools-editing/README.md#apply-and-undo-a-global-mix-batch-in-the-reference-host)

<a id="global-mixの一括applyとundoの再送で確定結果を返す"></a>
## Devolver el resultado confirmado al repetir Apply y Deshacer de Global Mix

La misma conexión puede repetir una solicitud idéntica y recuperar el resultado confirmado. Si se usa un ID existente con otro contenido, se informa de un conflicto. Las otras conexiones y las conexiones sin permisos no reciben el resultado.

<a id="参考ホストでglobal-mixの一括applyとundoを検証"></a>
## Verificar Global Mix Apply y Deshacer en el anfitrión de referencia

Tras la confirmación, el anfitrión revalida los permisos y la revisión, y aplica todos los cambios de una vez. Si algo falla, restaura los bytes de estado anteriores y señala los dispositivos que no pudo restaurar. Las pruebas VST3 y CLAP de Windows completaron la aplicación y un único Deshacer.

<a id="typescriptでもglobal-mixの一括編集案をプレビュー"></a>
## Previsualizar lotes de Global Mix en TypeScript

TypeScript y Python usan los mismos casos de prueba para comparar el resultado de cada destino y del lote. Se comprueban destinos, unidades, revisiones y permisos incompatibles.

<a id="global-mixの一括編集案をプレビュー"></a>
## Previsualizar una edición Global Mix por lotes

Una propuesta puede indicar varios destinos y verificar los valores anteriores y posteriores, las unidades, los permisos y las revisiones de cada uno. Las vistas previas por el canal y MCP conservan los valores, la revisión y Deshacer.

<a id="global-mix-controlでパラメーターの対象を絞り込む"></a>
## Filtrar los parámetros de Global Mix Control

TypeScript y Python permiten filtrar por tipo de pista, rol declarado, destino directo, producto, ID semántico y unidad. La selección conserva los ID y las revisiones del proyecto y del catálogo.

<a id="python-sdkでglobal-mix-controlの一覧を検証"></a>
## Validar el inventario de Global Mix Control con el SDK de Python

Python y TypeScript leen los mismos casos y devuelven los mismos punteros JSON para ID, rutas y catálogos incoherentes. Los catálogos incorporados se rigen por el límite de tamaño del inventario completo.

<a id="typescript-sdkでglobal-mix-controlの一覧を検証"></a>
## Validar el inventario de Global Mix Control con el SDK de TypeScript

El cliente verifica los ID duplicados, la vinculación de la revisión con los catálogos y las referencias a pistas y extremos externos en una captura del canal o de MCP.

<a id="global-mix-controlの経路一覧に外部入出力を追加"></a>
## Añadir E/S externa a las rutas de Global Mix Control

Las entradas de micrófono y las salidas de monitor se representan como extremos independientes de las pistas. La ruta es visible cuando se permite ver tanto el extremo como la pista. Los extremos externos distinguen audio y MIDI.

<a id="global-mix-controlにプラグインの製品情報と状態操作の対応状況を追加"></a>
## Añadir datos de producto y capacidades de estado a Global Mix Control

Los datos disponibles de fabricante, producto y versión incluyen su fuente. La captura y la restauración se indican por separado y se omiten los bytes. Las pruebas VST3 y CLAP en Windows capturaron, restauraron y comprobaron el estado.

<a id="global-mix-controlにトラックの役割とポートを追加"></a>
## Añadir roles de pista y puertos a Global Mix Control

El inventario incluye roles declarados y sus fuentes, puertos de entrada y salida y los puertos usados por cada conexión. El anfitrión aporta los roles. Las referencias se comprueban por pista y dirección.

<a id="global-mix-controlの一覧をmcpから読み取る"></a>
## Leer el inventario de Global Mix Control a través de MCP

La herramienta MCP opcional devuelve el mismo esquema y el mismo inventario autorizado que el canal de parámetros. Las pruebas VST3 y CLAP en Windows comprobaron los resultados antes y después de aplicar y deshacer, y excluyeron pistas y rutas sin permiso.

<a id="global-mix-controlの応答スキーマを実機器で検証"></a>
## Verificar el esquema de respuesta de Global Mix Control con dispositivos activos

El esquema de inventario incorpora Parameter Catalog. En Windows se compararon los valores, permisos y revisiones del inventario con los catálogos VST3 y CLAP directos antes y después de aplicar y deshacer. La prueba del anfitrión de referencia aportó la disposición de pistas y las rutas.

<a id="global-mix-controlの一覧を動作中の参考ホストから取得"></a>
## Leer el inventario de Global Mix Control de un anfitrión en ejecución

El anfitrión de referencia ofrece un método de lectura opcional. Un cliente en otro proceso comprobó las revisiones y los valores antes y después de editar un parámetro y de deshacer el cambio. El anfitrión aplica permisos de pistas y plug-ins.

<a id="global-mix-controlのトラック横断一覧を試作"></a>
## Prototipo del inventario de pistas de Global Mix Control

La referencia Python reúne pistas, orden de inserción, conexiones y catálogos en una revisión del proyecto. La prueba cubre varios formatos, retorno, bus y máster, rutas paralelas, un ciclo y la visibilidad por conexión.

<a id="インストーラー終了時にostf-toolの配置ロックを解放"></a>
## Liberar el bloqueo de instalación de una OSTF Tool al salir el instalador

El instalador de referencia usa un bloqueo del sistema operativo. Impide operaciones simultáneas y permite comprobar las copias preparadas e instaladas tras la salida del proceso titular. Un marcador del protocolo anterior sigue bloqueando la operación.

<a id="ostf-toolの配置直前と直後のプロセス終了を検証"></a>
## Verificar la salida del proceso antes y después de instalar una OSTF Tool

El proceso terminó justo antes y justo después del traslado al directorio de versión. En Windows el escaneo encontró la versión anterior en ambos casos y la nueva solo después del traslado. El bloqueo permaneció en los dos casos. La prueba retiró el bloqueo tras la salida del proceso en una raíz aislada y comprobó el contenido del paquete.

<a id="ostf-toolのインストール中断後に配置状態を照合"></a>
## Comprobar la instalación de una OSTF Tool tras una interrupción

El ejemplo compara la identidad con la del paquete revisado y distingue la preparación, la instalación, los conflictos, la ausencia y la presencia de un bloqueo. La comprobación conserva los archivos y los bloqueos existentes. Las nueve pruebas del instalador de referencia pasaron en Windows.

<a id="検出対象から外したostf-toolの版を復元"></a>
## Restaurar una versión de Tool retirada de la búsqueda

Un paquete retenido puede restaurarse en la misma raíz de descubrimiento si coincide con la revisión original. Las referencias exactas de proyecto y las aprobaciones locales vuelven a funcionar. Se rechazan paquetes de otra raíz, cambios en el contenido revisado e intentos de reemplazar una versión instalada.

<a id="確認済みのostf-toolを検出対象から外す参考実装"></a>
## El instalador de referencia retira una herramienta OSTF revisada de la búsqueda

Se comprueba el contenido de la versión seleccionada y se retira de la búsqueda conservando sus archivos. Si un proyecto exige la versión exacta, queda indisponible. Un intervalo puede resolver otra versión compatible. Se conservan las referencias y los ajustes del proyecto.

<a id="project-syncの記録をアダプターとvst3の実ファイルに照合"></a>
## Vincular los registros de Project Sync con el adaptador y los archivos VST3

La prueba de sincronización compara el SHA-256 del ejecutable y el script del adaptador DAW, del cargador VST3 y de la herramienta antes y después de la ejecución. Para verificar el informe y los OSTFP guardados, se pueden proporcionar los mismos archivos y volver a comprobar sus hashes.

<a id="ostf-toolsの起動編集記録をアダプターの実体と照合"></a>
## Vincular las pruebas de inicio y edición de OSTF Tools con los archivos del adaptador

El informe de descubrimiento, conexión, edición y deshacer registra el SHA-256 del ejecutable y del script del adaptador tras comprobar que coinciden antes y después de la ejecución. Al revisar el informe y los archivos guardados, el verificador puede comprobar un adaptador local sin iniciarlo.

<a id="ノッチバンドパスピーキングeqの設定を出力前に照合"></a>
## Comprobar los ajustes del rechazo de banda, pasabanda y ecualizador de campana antes de exportar

La vista previa puede registrar el WAV y los ajustes para compararlos al exportar. Se comprueban la frecuencia central, Q, la ganancia del ecualizador de campana, el intervalo y el SHA-256 del WAV. También se comprueba si el origen cambió antes de publicar la salida.

<a id="ノッチバンドパスピーキングeqで書き出し前に測定"></a>
## Previsualizar el rechazo de banda, pasabanda y ecualizador de campana antes de exportar

Los tres filtros pueden medir el pico y RMS sin crear un WAV. La CLI, Python y MCP local aceptan un intervalo, ventanas de medición y recuentos opcionales de recorte.

<a id="ノッチバンドパスピーキングeqでwavの範囲出力に対応"></a>
## Añadir exportaciones WAV por intervalo al rechazo de banda, pasabanda y ecualizador de campana

Los tres filtros admiten intervalos de salida en la CLI, Python y MCP local. Procesan los fotogramas anteriores para conservar su estado. También pueden informar del recorte o rechazarlo en el intervalo seleccionado.

<a id="フィルターのwav書き出しでクリップ数を報告"></a>
## Informar del recorte en las exportaciones WAV filtradas

Las exportaciones con filtros pasabajos o pasaaltos pueden informar cuántas muestras se limitaron al rango PCM por canal. Con PCM16 y PCM24 solo cuentan las muestras que superan el rango con signo tras el redondeo. Esas mismas muestras provocan el rechazo cuando la opción está activa.

<a id="クリップするwavの書き出しを停止するオプションを追加"></a>
## Añadir una opción para detener exportaciones WAV con recorte

Las exportaciones WAV con filtros pasabajos y pasaaltos pueden detenerse si una muestra del intervalo de salida supera el rango PCM. Por defecto las muestras siguen limitándose a ese rango. La vista previa puede indicar cuántas muestras se recortarían.

<a id="3-osの固定フィルター出力を配布検証で照合"></a>
## Comparar las salidas WAV de filtros fijos en tres sistemas operativos

El flujo de distribución guarda la misma fuente estéreo, las vistas previas de los filtros fijos y los WAV de salida en Linux, Windows y macOS. Una biblioteca Linux compilada por separado vuelve a renderizar cada caso y compara el WAV completo. En el equipo Windows local, las dos bibliotecas instaladas reprodujeron la salida de la otra.

<a id="保存した固定フィルターのプレビューを別プロセスで検証"></a>
## Verificar una vista previa guardada en otro proceso

El JSON guardado y los WAV de entrada y salida permiten recalcular el pico y RMS del intervalo y de cada ventana. Una biblioteca instalada de Portable DSP puede repetir el renderizado con los mismos ajustes y comprobar todos los bytes del WAV de salida.

<a id="固定フィルターのプレビューとwav書き出しを照合"></a>
## Vincular la vista previa de un filtro fijo con la exportación WAV

La vista previa puede devolver el SHA-256 del WAV de entrada, el filtro, la frecuencia de corte y el intervalo para compararlos al exportar. Si el archivo o los ajustes difieren, la salida no se publica y el escritor vuelve a comprobar el origen justo antes de publicarla.

<a id="portable-dspの固定フィルターで処理前後の音量を測定"></a>
## Medir los niveles antes y después de un filtro fijo de Portable DSP

Las vistas previas de los filtros pasabajos y pasaaltos fijos presentan el pico y RMS de la entrada y la salida procesada, además del recuento de recortes, antes de escribir audio. La CLI y MCP local aceptan un intervalo y ventanas de medición, y el filtro también procesa el audio anterior al intervalo seleccionado.

<a id="portable-dspの固定ローパスで範囲出力を追加し2種類のpcm24を照合"></a>
## Añadir la salida por intervalo del filtro pasabajos fijo y comparar las dos codificaciones PCM24

El filtro pasabajos de frecuencia de corte fija ya puede exportar los fotogramas seleccionados mediante Python, la CLI y MCP local. Las pruebas en Windows ejecutaron ambos filtros con PCM24 empaquetado y PCM24 en un contenedor de 32 bits. Las salidas de la CLI y MCP coincidieron con los mismos tres fotogramas de un renderizado completo.

<a id="portable-dspのハイパスでwavの指定範囲を書き出し"></a>
## Exportar un intervalo de WAV con el filtro pasaaltos de Portable DSP

La CLI independiente, Python y MCP local pueden exportar los fotogramas seleccionados de un WAV filtrado. El filtro procesa los fotogramas anteriores para que la salida coincida con el mismo intervalo recortado de un renderizado completo.

<a id="project-syncのostfp出力を上限内で読み取って照合"></a>
## Leer y comparar las exportaciones OSTFP de Project Sync dentro de los límites

El verificador limita cuánto lee de las exportaciones OSTFP de adaptadores externos. El SDK aplica el límite de tamaño expandido antes de comparar los miembros inspeccionados. Las pruebas en Windows confirmaron el rechazo de archivos demasiado grandes, una expansión excesiva y cambios de audio con resúmenes actualizados. La ejecución de referencia VST3 y la repetición sin conexión se completaron correctamente.

<a id="project-syncの保存結果をostfpリーダーでも検証"></a>
## Validar las exportaciones de Project Sync con el lector de OSTFP

El lector de OSTFP del SDK actual también verifica las exportaciones guardadas y reabiertas tras comparar el contenido de sus miembros. Una exportación falla si incumple la disposición del ZIP, aunque el contenido coincida. El host de referencia VST3 de Windows superó las nueve etapas y las dos exportaciones, y las pruebas guardadas se verificaron sin conexión.

<a id="曲名編集の照合対象をtool付随文書だけのostfpに限定"></a>
## Limitar la verificación del título de OSTFP a paquetes con solo un complemento de Tool

Los paquetes con una Production Session u otro documento además del complemento de Tool quedan fuera de la verificación que solo comprueba cambios en el título y el resumen del Score. El ejemplo de producción publicado confirma esta exclusión. Los módulos actuales de TypeScript y Python también rechazan entradas con el documento complementario de Tool propuesto.

<a id="tool参照を保持したostfpの曲名編集を照合"></a>
## Verificar una edición del título de OSTFP que conserva la referencia de Tool

La verificación de solo lectura compara el OSTFP original, el título solicitado y el OSTFP editado. El Score debe coincidir con la edición del título que genera el SDK para un Core independiente, y el manifiesto solo puede cambiar el SHA-256 del Score. También se comprueba que el documento complementario y los demás miembros conserven su contenido.

<a id="ostfpへのtool付随文書の追加を読み取り専用で照合"></a>
## Verificar la adición de un documento complementario de OSTFP sin modificarlo

La nueva comprobación compara el paquete de origen, la propuesta del documento complementario y el paquete compuesto. Verifica que Manifest solo añada la declaración propuesta, que los bytes del documento coincidan con la propuesta y que se conserven los miembros existentes.

<a id="ostfpの草案tool付随文書とmanifest宣言を生成"></a>
## Preparar el documento complementario provisional de Tool y la declaración de Manifest para OSTFP

Un paquete existente y una lista de referencias guardadas permiten generar un documento complementario con el ID de proyecto y una declaración de metadatos opcional. El resumen de la declaración coincide con los bytes UTF-8 del JSON producido, y la vista previa incluye el SHA-256 del paquete de origen.

<a id="ostfpのtool参照を保持した曲名編集の条件を比較"></a>
## Comparar las condiciones para conservar una referencia OSTFP al editar el título

La tabla compara los lectores y editores actuales. Una comprobación de solo lectura evalúa las condiciones del borrador para conservar el documento complementario al editar el título. Los documentos fuera del alcance, las referencias duplicadas, otro ID de proyecto o un resumen no válido impiden que el paquete cumpla las condiciones.

<a id="保存済みtool参照を単体coreとostfpで同じ規則で検査"></a>
## Validar las referencias guardadas de OSTF Tools de la misma forma en Core independiente y OSTFP

La selección y la lectura de documentos complementarios comparten la validación. Core independiente y OSTFP rechazan intervalos de versiones invertidos, operaciones requeridas ausentes y ajustes sin valor por los mismos motivos, y conservan los ajustes desconocidos válidos.

<a id="単体coreとostfpのtool付随文書を同じ草案で比較"></a>
## Comparar los documentos complementarios de Core independiente y OSTFP en un borrador

Dos documentos complementarios de ejemplo coinciden con la demo publicada. Core independiente usa el SHA-256 de la partitura y OSTFP usa los bytes del documento verificados por el Manifest y el ID de proyecto. Las pruebas confirmaron que los vínculos rechazan una partitura o un proyecto distintos.

<a id="保存済みtool参照の草案スキーマと記入例を追加"></a>
## Añadir un esquema provisional y un ejemplo de referencia guardada

La estructura JSON incluye el ID portátil de la herramienta, la restricción de versión, las operaciones, sus destinos y los ajustes. El ejemplo selecciona una versión compatible. Las pruebas de guardado y reapertura para Core independiente y OSTFP conservan los ajustes desconocidos y la referencia si falta la herramienta.

<a id="起動前記述子の草案スキーマと記入例を追加"></a>
## Añadir un esquema provisional y un ejemplo para el descriptor previo al inicio

Un esquema JSON y un descriptor de ejemplo permiten que instaladores y DAW externos creen y comprueben el mismo descriptor. La búsqueda comprueba su estructura, la coincidencia del ID y la versión con el directorio, las operaciones y entradas duplicadas, y la ubicación del ejecutable.

<a id="外部dawアダプター試験で同一コピーと変更コピーを比較"></a>
## Comparar copias idénticas y modificadas en la prueba del adaptador de la DAW

Cuando dos ubicaciones contienen el mismo paquete, la prueba inicia el proceso desde la raíz prioritaria y comprueba la edición, la reapertura y deshacer. Si solo cambia el paquete de menor prioridad, la prueba comprueba que la búsqueda informa de un conflicto y no inicia la herramienta.

<a id="内容が同じtoolの複製を自動選択で一つとして扱う"></a>
## Tratar las copias idénticas de una herramienta como una sola al seleccionar automáticamente

Si varias raíces contienen el mismo ID de herramienta y la misma cadena de versión completa, el selector usa la raíz prioritaria cuando coinciden las huellas de los paquetes. Informa de un conflicto si el contenido difiere, si el inventario supera sus límites o si el descriptor cambió después de la búsqueda.

<a id="第三者daw向けにtool連携の検証手順をまとめる"></a>
## Reunir los pasos de verificación de herramientas para desarrolladores de DAW independientes

Se añadió un diagrama que conecta la búsqueda, la autorización y la edición mediante el perfil de edición. La guía incluye comandos para generar y volver a verificar los informes de referencia y los registros necesarios para comprobar el guardado y la opción de deshacer reales de una DAW independiente.

<a id="選択したtoolが変わったら再許可を求める"></a>
## Si el ejecutable cambia después de una elección explícita, la autorización anterior bloquea el inicio. Tras revisar y autorizar el paquete modificado, el anfitrión reanuda la edición, el guardado, la reapertura y la opción de deshacer con la misma referencia guardada.

Los cambios en una herramienta seleccionada requieren una nueva autorización

<a id="tool候補の競合をホストで明示的に解消"></a>
## Resolver candidatos de herramienta en conflicto con una elección explícita del anfitrión

El anfitrión puede elegir un candidato compatible cuando hay paquetes en conflicto con el mismo ID y versión de herramienta. Se conservan la referencia y la restricción de versión guardadas. Antes de editar, el anfitrión coteja el paquete elegido con la autorización local.

<a id="toolが未導入または候補が競合する場合は起動を見送る"></a>
## Omitir el inicio cuando falta la herramienta o hay candidatos en conflicto

La prueba de búsqueda del adaptador externo cubre una herramienta ausente y compilaciones compatibles de igual prioridad en conflicto. Para Core independiente y OSTFP, distingue los diagnósticos y verifica que se conservan el proyecto y la referencia guardada sin iniciar el proceso ni añadir una entrada de deshacer.

<a id="dawアダプター側でtoolを発見して編集を確定"></a>
## Buscar una herramienta desde el adaptador de la DAW y aplicar una edición

La prueba del adaptador externo ahora proporciona raíces de búsqueda y una referencia guardada para que el adaptador seleccione el candidato. Para Core independiente y OSTFP, se elige una versión compatible en la raíz prioritaria y se comprueban el inicio, la edición, la reapertura y deshacer.

<a id="dawアダプターの検証記録をソースの版に結び付ける"></a>
## Vincular la evidencia del adaptador de la DAW a su revisión de código

El informe del adaptador externo puede registrar el commit y las huellas de los archivos de referencia y del comprobador. La verificación rechaza un commit diferente o cambios en esos archivos. La guía también indica qué pasos debe ejecutar y registrar la DAW.

<a id="再起動後に同じsqliteプロジェクトを開いて編集"></a>
## Tras un conflicto, el adaptador SQLite de referencia reabre la misma base de datos en un proceso nuevo. La prueba comprueba que continúa desde la revisión conservada tras el conflicto, que avanza con una nueva aplicación y su acción de deshacer, y que preserva el otro proyecto.

Reabrir el mismo proyecto de SQLite tras reiniciar el anfitrión

<a id="競合後にホストを再起動し保存済みtool参照で編集を再開"></a>
## Reiniciar el anfitrión y reanudar la edición con la referencia guardada

Una nueva prueba abre en otro proceso anfitrión la revisión más reciente conservada tras un conflicto. Para Core independiente y OSTFP, usa la misma referencia de la herramienta y autorización local para una nueva edición y verifica que deshacer restaura la revisión que sobrevivió al conflicto.

<a id="toolの編集確定とundoが別の保存と競合する場合を照合"></a>
## Comparar guardados concurrentes antes de aplicar la edición y antes de deshacer

La prueba del adaptador externo ahora cubre un guardado antes de aplicar una edición de la herramienta y otro antes de deshacer. Para Core independiente y OSTFP, tanto el anfitrión de archivos como el adaptador SQLite de referencia deben conservar la revisión más reciente.

<a id="sqliteで管理するプロジェクトの保存とundoを照合"></a>
## El adaptador de referencia de Python guarda las ediciones de OSTF Tools en una base de datos SQLite del anfitrión y usa la misma base de datos para reabrir y deshacer. Para Core independiente y OSTFP, la prueba comprueba el proyecto restaurado, la revisión final y otro proyecto de la misma base de datos.

Comprobar el guardado y deshacer de proyectos gestionados en SQLite

<a id="dawアダプター試験を保存済みファイルから再検証"></a>
## Volver a verificar la prueba del adaptador de la DAW con los archivos conservados

Ahora se puede conservar el informe junto con las entradas, las observaciones del anfitrión, las solicitudes y propuestas de edición, y los archivos tras guardar, reabrir y deshacer. La verificación sin conexión contrasta el informe con los archivos y las ediciones esperadas sin iniciar el anfitrión ni la herramienta.

<a id="pythonとjavascriptの参考ホストを外部コマンドで比較"></a>
## Comparar los anfitriones de referencia de Python y JavaScript mediante un comando externo

El anfitrión de referencia de Python usa ahora el contrato de comando del adaptador externo. Las dos implementaciones se compararon en Core independiente y OSTFP, con cinco rechazos de inicio y con vista previa, aplicación, reapertura y deshacer tras un inicio exitoso.

<a id="dawアダプター試験でtool起動からundoまでを照合"></a>
## Comparar desde el inicio de la herramienta hasta deshacer en la prueba del adaptador de la DAW

El nuevo caso inicia una herramienta autorizada y modifica la velocidad de la nota seleccionada con la configuración guardada. En Core independiente y OSTFP comprueba el proyecto original durante la vista previa, la partitura reabierta después de aplicar y los bytes originales tras deshacer. Registra los hashes de las solicitudes, propuestas y archivos del proyecto.

<a id="dawアダプター試験でtool起動時の診断を記録"></a>
## Registrar los diagnósticos de inicio de la herramienta en la prueba del adaptador de la DAW

La nueva prueba compara los diagnósticos y los recuentos de deshacer de un comando anfitrión externo con los del anfitrión de referencia. Ejecuta cinco rechazos de inicio tanto en Core independiente como en OSTFP y comprueba los bytes del archivo de trabajo, el marcador de inicio de la herramienta y la presencia de archivos de salida.

<a id="toolの起動見送り理由を診断コードで返す"></a>
## Indicar con códigos de diagnóstico por qué se bloqueó el inicio de una herramienta

Antes de iniciar una herramienta, los anfitriones de referencia distinguen una versión incompatible, un descriptor modificado, un paquete que necesita nueva autorización y un paquete que no pudo verificarse. La DAW puede usar estos códigos para ofrecer por separado las acciones de volver a buscar y renovar la autorización.

<a id="toolの版条件と配布物を起動直前に再確認"></a>
## Volver a comprobar la versión y el paquete de la herramienta antes de iniciarla

Los anfitriones de referencia de Python y JavaScript comparten un comprobador que verifica la restricción de versión guardada y la autorización local antes de iniciar una herramienta. Las pruebas confirmaron que se deniega el inicio si la versión es incompatible, el descriptor cambió o el ejecutable difiere del autorizado.

<a id="javascript参考ホストがtool起動前に編集機能を照合"></a>
## El anfitrión de referencia de JavaScript comprueba la capacidad de edición antes de iniciar una herramienta

El anfitrión de referencia de JavaScript comprueba su capacidad para confirmar ediciones aunque otro anfitrión haya seleccionado el candidato. Las pruebas en Core independiente y OSTFP confirmaron que, cuando falta esa capacidad, no se inicia ningún proceso, no se emite ninguna solicitud de edición, no se modifica el proyecto y no se añade ninguna entrada al historial de deshacer.

<a id="編集を確定できないホストでtoolの起動候補を返さない"></a>
## Omitir el candidato de ejecución si el anfitrión no puede confirmar ediciones

El anfitrión de referencia detecta el paquete e indica cuándo la única capacidad que falta es la de confirmar ediciones. No devuelve ningún candidato para iniciar ni envía la solicitud de inicialización. Las pruebas confirmaron que la referencia guardada se conserva y que un anfitrión con la capacidad necesaria puede seleccionar el mismo paquete.

<a id="toolを別の検索先へ入れ直して編集を再開"></a>
## Reanudar la edición tras reinstalar la herramienta en otra raíz de búsqueda

Al retirar la instalación original, la referencia guardada quedó sin resolver. Tras reinstalar el mismo paquete en otra raíz, se pudo reanudar la edición con los ajustes guardados y la autorización local original. Ambos anfitriones de referencia compararon la aplicación, la reapertura y la opción de deshacer para Core independiente y OSTFP.

<a id="インストールしたtoolで編集保存undoを照合"></a>
## Comparar edición, guardado y deshacer con una herramienta instalada

La prueba publica un paquete revisado en un directorio temporal y lo selecciona mediante una referencia guardada. Los anfitriones de referencia de Python y JavaScript inician el mismo paquete y comparan la vista previa, la aplicación, la reapertura y la opción de deshacer para Core independiente y OSTFP.

<a id="同じ検索先でtoolの新版を準備して公開"></a>
## Preparar y publicar una nueva versión en la misma raíz de búsqueda

El instalador de referencia valida el paquete en una carpeta temporal de la raíz de búsqueda seleccionada y lo mueve al directorio de versión en un solo paso. Las pruebas confirmaron que la búsqueda omite las versiones en preparación, que la publicación rechaza los paquetes modificados tras la revisión y que una versión existente se conserva.

<a id="toolの起動許可を配布物の内容と照合"></a>
## Comprobar la aprobación de inicio frente al contenido del paquete

El prototipo comprueba la aprobación local mediante el punto de entrada elegido, las rutas relativas y los resúmenes SHA-256 de los archivos regulares. Si cambia el descriptor se vuelve a escanear. Si cambian el ejecutable, una biblioteca incluida o los ajustes predeterminados, se requiere aprobación de nuevo. Ambas pruebas de inicio del host incluyen este control.

<a id="tool参照の文書宣言を60のmanifestスキーマに照合"></a>
## Verificar la declaración de referencias con el esquema Manifest 6.0

El mismo documento de prueba se declaró con metadata y con un rol nuevo. Se comprobaron tanto el esquema candidato como la disposición pública. La comparación recoge las condiciones de validación y conservación de bytes al editar el título mediante metadata opcional.

<a id="ostfpのtool参照を格納する文書種別の互換性を比較"></a>
## Comparar descriptores de documentos OSTFP para referencias de herramientas

Los dos SDK actuales pueden abrir un paquete de prueba con referencias en una familia metadata desconocida. Rechazan un paquete que declara un nuevo rol. El borrador recoge como propuesta compatible un documento metadata opcional con una familia propia.

<a id="ostfpのtool参照をプロジェクトidと文書ハッシュで照合"></a>
## Verificar las referencias de OSTFP mediante el ID de proyecto y el resumen del documento

Los metadatos de prueba de OSTFP guardan el ID de proyecto. El paquete de prueba con un título de Score editado conserva el vínculo si mantiene ese ID. La prueba detectó una referencia copiada a otro proyecto y un resumen de documento incorrecto. El rol específico y el contrato de escritura siguen en borrador.

<a id="新規フォルダへのcoreとtool参照の書き出しを再開"></a>
## Reanudar la exportación de Core y su referencia a un directorio nuevo

Los dos archivos se exportan desde un único punto de control y se marcan como completos cuando ambos coinciden con los bytes previstos. El ejemplo reanuda la publicación si ya se escribió uno y conserva los archivos inesperados al informar de un conflicto.
