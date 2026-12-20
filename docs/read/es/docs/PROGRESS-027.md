<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-027.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-027.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-027.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-027.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[Todos los registros](PROGRESS.md) · 2601–2700

<a id="coreとtool参照をホスト内で同じ改訂として保存"></a>
## Guardar Core y su referencia en la misma revisión del host

El prototipo guarda juntos los bytes de Core y su JSON complementario en el punto de control SQLite existente. La prueba cubre guardados concurrentes, deshacer desde una revisión obsoleta, reintentar la misma solicitud y recuperar ambos archivos al volver a abrir.

<a id="coreとtool参照の保存が途中で止まった場合を検証"></a>
## Comprobar un guardado interrumpido de Core y su referencia de herramienta

Se comparan los archivos actuales con los pares anterior y previsto. Si solo cambió un archivo y el otro coincide con el par anterior, se informa del reemplazo pendiente. Si algún archivo difiere de ambas versiones, se marca un conflicto. Esta prueba clasifica los candidatos y conserva los archivos de entrada.

<a id="隣接するtool参照と単体coreの結び付けを検証"></a>
## El documento experimental registra el SHA-256 de los bytes de Core independiente. Es válido tras mover o renombrar ambos archivos. Si se sustituye el Core con el mismo nombre, se informa de la discrepancia antes de usar las referencias. El rol oficial del documento de OSTFP y el contrato de actualización al guardar siguen en discusión.

Probar el vínculo entre la referencia de herramienta adyacente y Core independiente

<a id="toolが未導入の状態で別の編集を保存"></a>
## Guardar otra edición del proyecto mientras la herramienta no está disponible

Ambos SDK editaron el título de Core independiente y OSTFP, abrieron el resultado en otro directorio y comprobaron que el JSON adjunto de prueba conservaba exactamente los bytes de la referencia y los ajustes. Cuando la referencia de prueba se incluyó dentro de un OSTFP, ambos SDK pudieron leerla, pero sus rutas de escritura existentes rechazaron el guardado y conservaron el original.

<a id="同じtoolの標準入出力を2つの参考ホストで照合"></a>
## Comparar una herramienta por entrada y salida estándar en dos hosts de referencia

Los hosts de Python y JavaScript se conectan por separado a la herramienta del mismo paquete temporal. La prueba compara en Core independiente y OSTFP la solicitud, la propuesta, la vista previa, el guardado, deshacer, el rechazo y el ID de respuesta incorrecto.

<a id="標準入出力で編集案を受け取りプレビューとundoを確認"></a>
## Recibir una propuesta por entrada y salida estándar y comprobar la vista previa y deshacer

El host recibe una propuesta de velocidad por la conexión inicializada y la aplica mediante el host de referencia existente de Editing Profile. En Core independiente y OSTFP se comprueban la cancelación de vista previa, la aplicación, la reapertura, deshacer, una propuesta declinada y un ID de respuesta incorrecto.

<a id="独立したtoolと標準入出力で初期化"></a>
## Inicializar una herramienta independiente por entrada y salida estándar

El host de referencia coteja el descriptor seleccionado con el ID, la versión, las capacidades en ejecución y los esquemas de ajustes devueltos por la herramienta. Se probaron una respuesta dividida, discrepancias, tramas no válidas y el tiempo límite.

<a id="保存済みtool参照から互換候補を選ぶ"></a>
## Seleccionar un paquete compatible desde una referencia de herramienta guardada

El prototipo filtra los candidatos por ID, versión, esquema de ajustes y operaciones de edición requeridas. Selecciona una versión del directorio de mayor prioridad con un paquete compatible e informa de un conflicto si no se ha verificado la identidad de paquetes con igual precedencia.

<a id="記述子から環境に合う起動候補を確認"></a>
## Encontrar en el descriptor la entrada para un entorno de destino

El prototipo usa el SDK existente para leer las capacidades de Editing Profile y filtra entradas por sistema operativo, CPU y transporte. Comprueba que la entrada apunte a un archivo regular dentro del paquete.

<a id="一時フォルダからostf-toolsの記述子を探索"></a>
## Detectar descriptores de OSTF Tools en directorios temporales

El ejemplo recorre las rutas indicadas en orden de prioridad y comprueba que el descriptor esté en el nivel esperado y que el ID y la versión coincidan con su ubicación. Informa de cada descriptor incorrecto y continúa con los demás candidatos. Los archivos ejecutables quedan sin abrir.

<a id="ostf-toolsの検索先案を3つのosの入力で確認"></a>
## Comprobar las rutas de búsqueda de OSTF Tools con datos de tres sistemas

El ejemplo del borrador ordena las rutas empezando por la del usuario, seguida de las rutas adicionales registradas y las del sistema. La prueba simula las carpetas conocidas de Windows, Application Support de macOS y las rutas XDG de Linux.

<a id="起動後に変わった能力で編集を要求しない場合を検証"></a>
## Comprobar cuándo un cambio de capacidades en ejecución impide solicitar una edición

Los hosts rechazan que una herramienta retire un requisito anunciado del host o añada una revisión no anunciada. Si la herramienta añade un requisito que el host no puede cumplir, se omite la edición. La prueba conserva ambas declaraciones y comprueba el proyecto y el historial de deshacer.

<a id="選択した編集に対応するtoolだけを起動"></a>
## Iniciar solo las herramientas compatibles con la edición seleccionada

Antes del arranque, los hosts de referencia comprueban la revisión compartida, la operación, el objetivo y las funciones necesarias del host. Con las mismas condiciones verifican las capacidades en ejecución antes de solicitar una edición.

<a id="不正な事前の能力宣言をtool起動前に拒否"></a>
## Rechazar declaraciones de capacidades inválidas antes de iniciar la herramienta

Ambos hosts de referencia rechazan antes del arranque las declaraciones con campos obligatorios ausentes, de más de 64 KiB o con pares de operación y objetivo duplicados. Tanto Core independiente como OSTFP conservan el proyecto y el historial de deshacer.

<a id="apiリファレンスの生成差分を一度に報告"></a>
## Mostrar juntos los cambios en la referencia de la API

Una sola comprobación muestra los archivos generados de la referencia de la API que cambiaron, faltan o quedaron obsoletos. Indica sus nombres y el comando para regenerarlos.

<a id="sdk配布検証の実例リンクとwav引数試験を修正"></a>
## Corregir los enlaces de ejemplos y la prueba de argumentos WAV de la distribución del SDK

Se regeneraron los enlaces de la referencia de la API para que las cuatro ediciones apunten a las mismas llamadas de los hosts de referencia. La prueba de escucha WAV de Portable DSP comprueba que la CLI rechaza una ventana de medición de cero muestras durante la validación de argumentos.

<a id="未宣言の実行時操作が加わった場合は提案を要求しない"></a>
## Detener la solicitud ante una operación no anunciada

Los anfitriones comparan las capacidades previas con las de ejecución. Si la herramienta añade una operación, se omite la solicitud. Un caso de control verifica que una oferta restringida permite aplicar y deshacer el cambio.

<a id="事前の能力宣言を実行時に広げていないか照合する"></a>
## Comprobar que las capacidades en ejecución respeten la oferta previa

La comprobación previa puede evaluar si la descripción en ejecución solo restringe la oferta previa e informar de revisiones añadidas, pares de operación y destino nuevos y requisitos relajados.

<a id="事前に対応していた操作を実行時に拒否するケースを検証する"></a>
## Verificar cuando una herramienta retira una capacidad al conectarse

La prueba parte de una declaración previa compatible y una herramienta en ejecución sin revisión común. Conserva ambas descripciones y comprueba que el anfitrión no envíe ninguna edición y preserve el proyecto.

<a id="toolを起動する前に既存のediting-profile能力を照合する"></a>
## Comprobar las capacidades del perfil de edición antes de iniciar la herramienta

Un ejemplo sin conexión lee el JSON de capacidades del anfitrión y la herramienta para verificar el acuerdo de la operación y el destino en la revisión 1. Una respuesta describe guardada permite comparar el resultado previo.

<a id="toolが実際に返した能力記述子を保存する"></a>
## Conservar los descriptores que devolvieron las herramientas

La verificación por entrada y salida estándar conserva los bytes recibidos por ambos anfitriones. La comprobación sin conexión vuelve a evaluar la revisión, operación, destino y funciones del anfitrión.

<a id="不正なtool記述子は編集を始める前に拒否する"></a>
## Rechazar un descriptor de herramienta no válido antes de editar

Los anfitriones JavaScript y Python verifican el rechazo de un descriptor con un campo de revisiones no válido. Devuelven un diagnóstico sin enviar una solicitud ni cambiar el almacenamiento o Deshacer.

<a id="異なるtoolの編集結果を保存済み記録で比較する"></a>
## Comparar los resultados de edición guardados de herramientas distintas

La comparación valida dos capturas de entrada y salida estándar antes de cotejar solicitudes, propuestas, vistas previas, guardado, reapertura y Deshacer.

<a id="外部toolを同じediting-profileの試験に接続する"></a>
## Conectar una herramienta externa a la misma prueba del perfil de edición

El verificador de entrada y salida estándar acepta un intérprete y un script de herramienta proporcionados por el usuario. Guarda ambos hashes y permite verificar el mismo contrato de edición sin conexión.

<a id="python製の参照toolを2つのホストで動かす"></a>
## Ejecutar la herramienta de Python con ambos anfitriones de referencia

Se añadió una herramienta de referencia en Python por entrada y salida estándar. Los anfitriones JavaScript y Python usan el mismo contrato para editar la velocidad, dividir notas y añadir escalas.

<a id="接続先の対応リビジョンや対象が合わないときに編集を止める"></a>
## Rechazar herramientas sin revisión común o con un destino distinto

La comprobación de entrada y salida estándar incluye herramientas sin revisión común o con un destino distinto. Ambos anfitriones deben conservar el proyecto y Deshacer sin enviar una solicitud de edición.

<a id="標準入出力の証跡にホストの起動スクリプトを結び付ける"></a>
## Vincular la evidencia de entrada y salida estándar al script del anfitrión

El verificador puede registrar el SHA-256 del script que se pasa al ejecutable del anfitrión. La comprobación sin conexión coteja el script proporcionado con ese registro.

<a id="windowsをediting-profileの標準入出力検証に加える"></a>
## Añadir Windows a la verificación del perfil de edición por entrada y salida estándar

Windows se suma a la vista previa, Aplicar, Deshacer y la persistencia SQLite en la distribución. La verificación puede cotejar el commit de Git y los hashes del verificador y la herramienta.

<a id="試聴wavを書き出さずにエフェクトの測定値を取得する"></a>
## Medir efectos de la audición sin guardar un WAV

El cliente ofrece un modo de solo medición. Los planes de ganancia y de paso bajo devuelven el pico y el RMS por la misma conexión MCP, con ventanas opcionales.

<a id="保存済みゲインレーンの試聴でも入力を照合する"></a>
## Verificar las entradas de la vista previa al aplicar una curva de ganancia guardada

La audición mide pico y RMS por MCP local y comprueba el mismo WAV, plan de ganancia y rango al exportar. El informe de audición incluye las medidas.

<a id="生成フレーズのローパス書き出しに測定結果を引き継ぐ"></a>
## Vincular la exportación de una frase a su vista previa de paso bajo

El cliente mide el efecto por MCP local y comprueba el WAV, el plan de corte y el rango al exportar. El informe añade el pico y el RMS antes y después del filtrado.

<a id="ローパスの測定を配布ジョブで保存再現する"></a>
## Guardar y reproducir las mediciones de paso bajo en la distribución

Los trabajos guardan el WAV de entrada, el plan de corte y el informe en tres plataformas, y los verifican con una compilación independiente de Linux. En Windows otra compilación reprodujo cuatro ventanas y ambos hashes y rechazó un RMS alterado.

<a id="ローパス区間と全体レンダーを独立して照合する"></a>
## Verificar un extracto de paso bajo con una exportación completa separada

Un ejemplo nuevo compara un extracto de paso bajo con el mismo PCM de una exportación completa separada. Recalcula el pico y el RMS a partir de las muestras WAV y devuelve las medidas y los hashes en JSON. En Windows se detectaron PCM y RMS de ventana alterados.

<a id="24ビットwavのローパス測定と書き出しを照合する"></a>
## Comparar las mediciones y exportaciones de paso bajo en WAV de 24 bits

Un mismo plan procesó PCM24 empaquetado y 24 bits válidos en un contenedor WAV de 32 bits. En Windows coincidieron el pico, el RMS y el PCM de salida, y se rechazó el relleno no válido tras el rango medido. La vista previa indica el contenedor de 32 bits.

<a id="ローパスの書き出しをプレビューの入力に結び付ける"></a>
## Vincular la exportación de paso bajo a los datos de la vista previa

La CLI y MCP pueden comprobar el WAV, el plan de corte y el rango de origen de la vista previa al exportar. En Windows las exportaciones coincidieron y no se creó ningún archivo al cambiar el plan, el rango o el WAV antes de publicar el resultado.

<a id="書き出す前にローパスのピークとrmsを測る"></a>
## Medir el pico y el RMS del filtro de paso bajo antes de exportar

La CLI y MCP ofrecen una vista previa de solo lectura del plan de corte. En Windows devolvieron los mismos resultados de pico y RMS para la entrada y la salida PCM16. Se rechazó un cambio no válido después del rango seleccionado.

<a id="カットオフ変更を保ってローパスの区間を書き出す"></a>
## Exportar un extracto de paso bajo con los cambios de corte programados

Los planes de corte del paso bajo aceptan un intervalo de fotogramas de origen. En Windows se comprobó que el extracto conservaba el audio anterior y los cambios de corte y coincidía con el PCM del renderizado completo.

<a id="保存したゲイン抜粋を配布ジョブで再現検証する"></a>
## Verificar los extractos de ganancia en la distribución

Un comando verifica los archivos, compara el PCM del extracto con el renderizado completo y recalcula el pico y RMS por ventana. En Windows pasó la repetición con una biblioteca independiente y se rechazaron un WAV y un RMS alterados con sumas actualizadas. El flujo repite las capturas de las tres plataformas con una compilación Linux independiente.

<a id="ostfpゲイン抜粋の再現用ファイルを配布試験に残す"></a>
## Conservar el extracto de ganancia como evidencia de distribución

Las pruebas de distribución guardan los WAV, el plan, la vista previa, el resultado del renderizado y las identidades verificadas del extracto por MCP externo. El archivo registra el SHA-256 de cada fichero.

<a id="確認済みのゲインプレビューから書き出す"></a>
## Renderizar desde una vista previa de ganancia comprobada

La vista previa puede devolver el SHA-256 del WAV y del plan, junto con el intervalo de fotogramas. El renderizado puede exigir las mismas entradas. En Windows se rechazaron archivos, planes e intervalos distintos y se descartó la salida temporal cuando el WAV cambió justo antes de publicarla.

<a id="保存したostfpのゲイン計画を外部ツールで区間再現する"></a>
## Reproducir un extracto de ganancia OSTFP en una herramienta externa

El plan de ganancia de un OSTFP con cambio de tempo se exportó y se envió a un adaptador MCP independiente junto con audio PCM24. En Windows, el extracto de 12 fotogramas y sus tres ventanas de medición coincidieron con el audio del renderizado completo.

<a id="選択したゲインプレビュー区間をwavに書き出す"></a>
## Guardar como WAV el intervalo seleccionado en la vista previa

La CLI y MCP pueden guardar el mismo intervalo seleccionado en la vista previa. En Windows, un extracto PCM24 iniciado dentro de una rampa coincidió con el recorte del renderizado completo. Se impidió la publicación si el intervalo estaba fuera del archivo o la entrada estaba truncada tras él.

<a id="ゲインプレビューでwavの任意区間を測る"></a>
## Medir un intervalo del WAV en la vista previa de ganancia

La vista previa permite seleccionar el fotograma de inicio y la cantidad de fotogramas a medir. Sigue la línea de tiempo original, incluidas las rampas iniciadas antes del intervalo. En Windows se comparó con el WAV renderizado una vista previa PCM24 que empezaba dentro de una rampa y se rechazó un intervalo fuera de la entrada.

<a id="linuxmacoswindowsのサイドチェイン記録を再現する"></a>
## Reproducir capturas de cadena lateral de Linux, macOS y Windows

Las pruebas de distribución de GitHub Actions que exigen sumas de curva pasaron en Linux, macOS y Windows. Una compilación independiente de Windows reprodujo los 87 renderizados de los archivos descargados. Las observaciones por plataforma y las identidades de audio coincidieron con la comparación alojada. [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48075718493/job/147527494471)

<a id="ゲインレンダーでクリッピングを拒否する"></a>
## Rechazar el recorte al renderizar un plan de ganancia

El renderizado puede detenerse antes de publicar la salida cuando una muestra debe limitarse al intervalo PCM. En Windows, las pruebas de PCM16 y PCM24 descartaron el archivo temporal tras un recorte tardío y guardaron las muestras a escala completa que estaban dentro del intervalo.

<a id="ゲインプレビューでクリップしたサンプルを数える"></a>
## Contar muestras recortadas en la vista previa de ganancia

La vista previa indica cuántas muestras PCM por canal excedieron el intervalo, tanto para el archivo entero como para cada ventana. Las pruebas de PCM16 y PCM24 en Windows devolvieron cero para las muestras dentro del intervalo y contaron las limitadas tras amplificar.

<a id="ゲインプランの測定を時間区間ごとに表示する"></a>
## Mostrar las mediciones del plan de ganancia por ventanas

La vista previa añade ventanas de fotogramas de tamaño fijo, además del pico y el RMS de todo el archivo. Las pruebas de PCM16 y PCM24 en Windows compararon también la última ventana, más corta, con mediciones independientes del WAV renderizado. Una respuesta admite hasta 256 ventanas.

<a id="ゲインプランの適用結果を保存前に測る"></a>
## Medir el resultado del plan de ganancia antes de guardar

La CLI y MCP aplican el plan de ganancia y devuelven los valores de pico y RMS por canal antes y después sin escribir un WAV. En Windows ambos coincidieron y los valores se correspondieron con las muestras PCM16 y PCM24 renderizadas, incluido el redondeo y el recorte.

<a id="mcpでゲインプランを事前検査する"></a>
## Comprobar previamente los planes de ganancia en MCP

La CLI y MCP leen el PCM de origen y comprueban el plan. Devuelven las dimensiones del archivo y el límite final del último evento. En Windows coincidieron los resúmenes y se rechazó una rampa más allá del final sin crear una salida.

<a id="フレーム単位のゲインプランをmcpからレンダーする"></a>
## Renderizar planes de ganancia por fotogramas mediante MCP

Los planes de ganancia de Portable DSP se pueden enviar por MCP. En Windows, una rampa de dos fotogramas iniciada en el fotograma 1 produjo el mismo WAV en bloques de uno mediante MCP y de tres mediante CLI. Se rechazaron sin salida una longitud distinta, una rampa fuera del archivo y una posición fraccionaria.

<a id="配布用の再現試験で曲線チェックサムを必須にする"></a>
## Exigir sumas de comprobación de las curvas en las pruebas de distribución

La comparación de cadena lateral puede exigir SHA-256 en todos los informes automatizados. El flujo lo activa en cada plataforma y en la comparación entre plataformas. La comparación predeterminada aún permite verificar las capturas anteriores.

<a id="保存した測定レポートで曲線も照合する"></a>
## Comprobar la curva en el informe de medición guardado

Los informes automatizados ahora guardan el SHA-256 de la curva. Si se modifican solo los eventos guardados, se rechaza el informe antes de repetir el renderizado. Se reprodujeron los 58 registros de Linux y Windows con informes anteriores sin esa suma.

<a id="測定レポートの入力wavをレンダーにも引き継ぐ"></a>
## Pasar al motor las identidades WAV de una medición

El cliente de medición de cadena lateral ahora pasa al motor las sumas de los WAV de programa y detección. Una prueba MCP en Windows sustituyó el detector antes de renderizar. Tanto el modo fijo como el modo con curva rechazaron el cambio sin publicar un WAV.

<a id="固定サイドチェインの入力をレンダー前に検査する"></a>
## Comprobar las entradas de cadena lateral fija antes de renderizar

La CLI y MCP ofrecen una comprobación de solo lectura para la cadena lateral fija. Comprueba el PCM y que coincidan la frecuencia de muestreo y el número de fotogramas, y devuelve las sumas de ambos WAV. En Windows los resultados coincidieron, se rechazó un detector con otra frecuencia y se aceptaron las identidades devueltas al renderizar.

<a id="固定設定のサイドチェインでも入力wavを照合する"></a>
## Comprobar los WAV de entrada en la compresión de cadena lateral fija

La compresión de cadena lateral fija admite identidades WAV comprobadas a través de CLI y MCP. En Windows coincidieron ambas salidas y se rechazó una solicitud con una identidad de detección distinta. Las repeticiones fija y automatizada conservaron la salida guardada y reprodujeron las 58 capturas de Linux y Windows.

<a id="保存済みの検出wavを再レンダー時にも照合する"></a>
## Volver a comprobar el WAV de detección guardado al repetir el renderizado

Al repetir el renderizado de una curva de cadena lateral, se pasan al motor las sumas de comprobación guardadas de los WAV de entrada. En Windows, sustituir el WAV de detección después de verificarlo impidió repetir el renderizado y conservó la salida guardada. Una biblioteca de Windows compilada por separado reprodujo las 58 salidas de las capturas de Linux y Windows.

<a id="事前検査のチェックサムをレンダー時に照合する"></a>
## Verificar las huellas de la comprobación previa al renderizar

La CLI y MCP pueden aceptar las identidades devueltas por la comprobación previa. En Windows los archivos comprobados se renderizaron correctamente, y cambiar el PCM o la curva se rechazó sin publicar una salida. Modificar el detector durante el renderizado tampoco dejó un WAV publicado.

<a id="事前検査で入力wavと曲線のsha-256を取得する"></a>
## Obtener el SHA-256 de los WAV y la curva en la comprobación previa

La CLI y MCP devuelven nombres, tamaños y SHA-256 de los WAV, más la huella de los eventos originales. En Windows los resultados coincidieron con cálculos independientes. El formato del JSON conserva la huella y los cambios en eventos o WAV modifican la huella correspondiente. Se rechaza un WAV que cambie durante la comprobación.

<a id="レンダー前に統合後のサイドチェイン曲線を取得する"></a>
## Obtener la curva de cadena lateral agrupada antes de renderizar

La comprobación de solo lectura puede devolver los cambios agrupados. Conserva los valores declarados en dB y los controles omitidos, con una entrada por trama modificada. En Windows se verificaron la CLI y MCP, y el plan devuelto por MCP generó el mismo WAV que el original.

<a id="レンダー前にwavとサイドチェイン曲線を検査する"></a>
## Comprobar WAV y curva de cadena lateral antes de renderizar

La CLI y MCP comprueban el PCM, la coincidencia de frecuencia y longitud, y los límites y conflictos de eventos sin crear un WAV. Devuelven el número de eventos de entrada y de tramas con cambios agrupados. En Windows dos eventos de la misma trama contaron como un cambio, y se rechazaron los eventos fuera de rango y las frecuencias distintas.

<a id="同じフレームの分割イベントをそのまま配布試験に残す"></a>
## Conservar los eventos de una misma trama en las pruebas de distribución

La captura conserva los cinco eventos de entrada, incluidas las entradas separadas que comparten trama, junto con el informe y el WAV. La salida coincidió con la curva combinada en Windows y otra compilación la reprodujo con bloques de una y cinco tramas. Los artefactos previos de Linux y Windows con curvas parciales también coincidieron en las 54 renderizaciones.

<a id="同じフレームの異なるサイドチェイン変更をまとめて適用する"></a>
## Aplicar juntos los cambios de cadena lateral de una misma trama

Los cambios de umbral, relación y ganancia del detector se pueden especificar como eventos separados en la misma trama si afectan controles diferentes. En Windows, los eventos de carriles separados produjeron el mismo WAV que un evento combinado. Los cambios repetidos al mismo control en una trama se rechazaron. El informe conserva el número de eventos de entrada.

<a id="省略形式と全項目を明示した曲線のwavを配布試験で照合する"></a>
## Comparar los WAV de curvas parciales y explícitas en la distribución

La captura conserva la curva parcial y su informe junto al ejemplo explícito. Los dos WAV coincidieron en Windows y una biblioteca compilada por separado reprodujo la forma parcial en bloques de una y cinco tramas. Los artefactos previos de curvas de ganancia de Linux y Windows también coincidieron en las 50 renderizaciones.

<a id="サイドチェイン自動化で変更する項目だけを指定する"></a>
## Especificar solo los controles que cambian en la automatización de cadena lateral

La automatización de cadena lateral WAV permite indicar solo el umbral, la relación o la ganancia que cambia. Los valores omitidos conservan su ajuste anterior. En Windows, un ejemplo de cinco tramas con cambios individuales coincidió con la forma explícita con bloques de una, dos y cinco tramas. La CLI, MCP y la repetición desde la medición guardada también coincidieron.

<a id="検出ゲイン曲線の5フレームを配布成果物に残す"></a>
## Conservar la curva de ganancia del detector de cinco tramas

La captura conserva el WAV de cinco tramas, la curva y el informe de los cambios de ganancia, el mantenimiento y el regreso a ganancia unitaria de un detector PCM24 estéreo empaquetado. Una biblioteca independiente de Windows reprodujo la misma salida en bloques de una, dos y cinco tramas. Los artefactos previos de ganancia fija de Linux y Windows también coincidieron en las 44 renderizaciones.

<a id="サイドチェインの検出ゲインをフレーム単位で切り替える"></a>
## Cambiar la ganancia del detector en una trama exacta

Los eventos de automatización de cadena lateral para WAV en Portable DSP pueden ajustar la ganancia del detector. El valor cambia antes de procesar la trama indicada y, si se omite, mantiene la ganancia anterior. En Windows coincidieron la atenuación, el mantenimiento, la amplificación y el retorno a ganancia unitaria con un detector PCM24 estéreo empaquetado y bloques de una, dos, tres y cinco tramas. Las salidas de CLI y MCP coincidieron.

<a id="検出ゲインの減衰と増幅を配布成果物に残す"></a>
## Conservar la atenuación y amplificación del detector en los artefactos

La prueba de distribución guarda la detección PCM16 atenuada con automatización y la detección PCM24 empaquetada amplificada con el canal derecho a escala completa. En Windows, el mismo fotograma PCM16 del programa produjo muestras izquierdas de 3444 y 5793, respectivamente. Una biblioteca compilada por separado reprodujo ambos WAV con bloques de una y tres tramas.

<a id="wavを保ったままサイドチェイン検出ゲインを指定する"></a>
## Ajustar la ganancia del detector de cadena lateral y conservar los WAV

La CLI y MCP independientes de Portable DSP permiten ajustar la ganancia del detector externo. Reducir la amplitud a la mitad en Windows cambió la muestra de salida de 8192 a 11585 con ajustes fijos y coincidieron los WAV de CLI y MCP. La amplificación del detector PCM24 empaquetado no recortó la señal y la repetición también coincidió en una medición con automatización de umbral y relación. Los dos WAV de entrada se conservaron.

<a id="保存済みサイドチェイン試験を全種類再レンダーする"></a>
## Volver a renderizar todos los casos guardados de cadena lateral

Una biblioteca de Portable DSP compilada por separado vuelve a renderizar el cambio de detector, PCM16 fijo y automatizado, y PCM24 de 8.201 tramas. Las 36 renderizaciones coincidieron con los WAV de Linux y Windows guardados en GitHub. Otras seis coincidieron con una captura anterior de Linux. Cambiar solo la ganancia de compensación del informe se detectó tanto en PCM16 como en PCM24.

<a id="githubのlinuxとwindowsの成果物を別ライブラリで再レンダーする"></a>
## Volver a renderizar los artefactos de GitHub de Linux y Windows con otra biblioteca

Se descargaron los artefactos de Linux y Windows de la ejecución 48052845790 de GitHub Actions y se verificaron el SHA-256 de los ZIP y el commit de origen. Se comprobaron cuatro salidas y cinco registros de repetición guardados por sistema. Una compilación independiente para Windows volvió a renderizar 24 casos y coincidió con los bytes de los WAV guardados en bloques de una, dos y tres tramas. Siguen pendientes macOS y la comparación de las tres plataformas en CI.

<a id="別にビルドしたライブラリで検出チャンネル切り替えを再レンダーする"></a>
## Volver a renderizar el cambio de detector con una compilación independiente

Los cuatro casos guardados se pueden volver a renderizar con una biblioteca de Portable DSP distinta de la que los generó. Una compilación independiente de Windows coincidió en las 12 comparaciones con los WAV guardados, con bloques de una, dos y tres tramas. La repetición rechazó un umbral alterado en el informe aunque el WAV no había cambiado. Queda pendiente la verificación en GitHub de los artefactos de las tres plataformas.

<a id="検出チャンネル切り替えのwavを成果物から照合する"></a>
## Verificar los WAV de cambio de detector en los artefactos de distribución

Las pruebas de distribución conservan los WAV de los detectores estéreo y mono, las salidas y mediciones con ajustes fijos y automatizados, y los registros de reproducción de la biblioteca. En Windows se verificaron cuatro salidas guardadas y cinco registros, y se detectó un cambio en el WAV de salida del detector mono. La prueba de cambio existente también pasó en la CI de Linux. Quedan pendientes la comparación de los nuevos artefactos en tres plataformas y la publicación formal.

<a id="検出チャンネルの切り替えと同じフレームで設定を変える"></a>
## Cambiar los ajustes en la trama en que cambia el canal del detector

Se añadió una prueba WAV que cambia el umbral y la relación en la trama en que el pico del detector pasa de derecha a izquierda. En Windows, los detectores estéreo y mono equivalentes dieron la misma salida. El pico izquierdo bajó de 0,25 a 0,0625 en el evento. Coincidieron los bloques de una, dos y tres tramas. La publicación formal sigue en pausa.

<a id="linuxとwindowsの再レンダー記録6件を照合する"></a>
## Verificar seis registros de repetición de Linux y Windows

Se descargaron de GitHub Actions los artefactos de Linux y Windows y se comprobaron los tres registros de cada uno con los archivos guardados. Ambos usaron el mismo commit y cada biblioteca coincidió con su identidad. Los WAV PCM16 fijos, PCM16 automatizados y PCM24 automatizados fueron idénticos byte por byte. Queda por comprobar macOS. La publicación formal sigue en pausa.

<a id="ステレオ検出信号の左右を切り替えて同じゲインを確認する"></a>
## Verificar el detector estéreo enlazado al cambiar los pulsos de canal

Se añadió una prueba de distribución que mueve un pulso a escala completa del canal derecho al izquierdo de un detector estéreo PCM24 empaquetado. En Windows el WAV completo coincidió con el de un detector mono con los mismos picos y se reprodujo con distintos tamaños de bloque. La publicación formal sigue en pausa.

<a id="ライブラリ照合を含む再レンダー結果をci成果物に残す"></a>
## Conservar resultados de repetición con la biblioteca comprobada

Los artefactos de cadena lateral de CI conservan tres resultados de repetición para comprobar después la biblioteca, los bloques y el WAV de salida. Se verificaron tres resultados reales de Windows y se rechazaron registros alterados o ausentes. La publicación formal sigue en pausa.

<a id="再レンダーに使うライブラリを測定時の記録と照合する"></a>
## Cotejar la biblioteca de repetición con su huella registrada

Se añadió una opción para verificar el tamaño y SHA-256 de la biblioteca antes de volver a renderizar un informe guardado. La misma DLL con otro nombre reprodujo tres mediciones en Windows. Se rechazó antes de cargar una DLL del mismo tamaño con un byte modificado. La publicación formal sigue en pausa.

<a id="サイドチェイン検証に使用したコミットとバイナリを記録する"></a>
## Registrar el commit y los binarios usados en la verificación de cadena lateral

Los artefactos de cadena lateral de CI registran el commit de Git, la plataforma, la arquitectura y el SHA-256 de los dos binarios nativos. Los hashes coincidieron con los archivos de Windows y la comparación rechazó otro commit, una plataforma duplicada y una identidad inválida. La publicación formal sigue en pausa.

<a id="長いpcm24サイドチェイン測定も環境間で照合する"></a>
## Comparar mediciones largas de cadena lateral PCM24 entre plataformas

CI conserva los WAV de entrada, detección y salida de la medición PCM24 de 8.201 tramas, la curva de seis eventos y las repeticiones con bloques de 257 y 4.096 tramas para la comparación. Coincidieron dos ejecuciones independientes en Windows. La verificación rechazó un resumen de repetición modificado y una captura ausente. La publicación formal sigue en pausa.

<a id="ブロック長を変えてサイドチェインの再レンダーを照合する"></a>
## Comparar la reproducción de cadena lateral con distintas longitudes de bloque

Se añadió una opción para repetir una medición guardada con distintos tamaños de bloque. En Windows, la salida PCM24 de 8.201 tramas coincidió exactamente con bloques de 257 y 4.096 tramas y cambios en ambos límites y en la última trama. La publicación formal sigue en pausa.

<a id="保存した設定からサイドチェインwavを再生成して照合する"></a>
## Recrear y verificar WAV de cadena lateral con los ajustes guardados

Se añadió una opción para repetir los ajustes y la curva guardados en un directorio temporal y comparar cada byte con la salida guardada. Una ejecución en Windows reconstruyó exactamente cuatro salidas de informes CI de Linux y Windows y rechazó un informe que desplazaba un evento de automatización una trama. La publicación formal sigue en pausa.

<a id="検出用wavと書き出し情報もオフラインで照合する"></a>
## Verificar sin conexión el WAV detector y los metadatos de salida

La comparación de cadena lateral sin conexión verifica la frecuencia de muestreo, el número de tramas y el formato PCM del WAV detector y comprueba los metadatos de salida. Una ejecución en Windows verificó un detector PCM de 24 bits en 32 y rechazó una frecuencia, longitud o relleno incorrectos aun cuando el hash coincidía con el informe. La publicación formal sigue en pausa.

<a id="2種類のpcm24で複数区間の測定を配布試験に加える"></a>
## Probar varias ventanas de medición en los dos formatos PCM24

Se añadió una prueba de distribución que procesa las mismas 8.201 tramas de PCM24 empaquetado y PCM de 24 bits en 32, y verifica sin conexión dos ventanas de 4.100 tramas y la trama final. En Windows coincidieron todos los bytes de los WAV de salida. Se rechazaron el RMS modificado y la ausencia de la última trama. La publicación formal sigue en pausa.

<a id="保存済みレポートのピークとrmsをオフラインで照合する"></a>
## Verificar sin conexión el pico y RMS de un informe guardado

El ejemplo de verificación de cadena lateral ahora recalcula el pico, RMS y diferencias antes y después de cada ventana WAV. Una ejecución nativa en Windows verificó PCM16, PCM24 empaquetado y PCM de 24 bits en 32, y rechazó una diferencia RMS modificada. La publicación formal sigue en pausa.

<a id="linuxとwindowsのサイドチェイン測定結果を照合する"></a>
## Comparar las mediciones de cadena lateral de Linux y Windows

Se descargaron de GitHub Actions los archivos de medición de Linux y Windows y se recalcularon los picos y RMS guardados desde PCM16. Coincidieron todas las muestras y los bytes completos de los WAV de salida del procesamiento fijo y automatizado. Quedan por comprobar los resultados de macOS. La publicación formal sigue en pausa.

<a id="環境別のサイドチェイン測定をpcmから再計算する"></a>
## Recalcular desde PCM las mediciones de cadena lateral de cada plataforma

Se añadió un trabajo de CI que reúne los informes y WAV de Linux, Windows y macOS y recalcula el pico y RMS de cada trama desde PCM16. Dos capturas independientes en Windows coincidieron en cada muestra. La comprobación detectó un RMS modificado y una diferencia de una muestra en la salida. Queda comprobar el resultado en las tres plataformas. La publicación formal sigue en pausa.

<a id="サイドチェイン測定のレポートとwavをciに保存する"></a>
## Guardar en CI los informes de medición y los WAV de cadena lateral

El CI de distribución del SDK guarda los informes de medición fija y automatizada, dos WAV de entrada, dos de salida y el plan de cambios. Una ejecución real en Windows produjo los siete archivos y volvió a verificar ambos informes en su destino. Quedan por comprobar los artefactos de GitHub Actions de este cambio. La publicación formal sigue en pausa.

<a id="同じ3フレームでサイドチェイン測定を再現する"></a>
## Reproducir una medición de cadena lateral con las mismas tres tramas

Se añadió un ejemplo que crea un WAV estéreo de tres tramas, un WAV detector mono y un plan JSON que cambia los ajustes en la trama 1. En Windows, conexiones MCP separadas midieron el procesamiento fijo y automatizado. La comprobación sin conexión verificó los tres WAV guardados. Las entradas y el plan regenerados coincidieron byte por byte. La publicación formal sigue en pausa.

<a id="windowsのファイル変更試験を再現可能にする"></a>
## Hacer reproducible la prueba de cambios de WAV en Windows

En el entorno Windows de GitHub Actions, una sobrescritura rápida del mismo tamaño conservó las marcas de tiempo y falló la prueba de detección inmediata. El caso de procesamiento ahora cambia el tamaño. Los casos de medición siguen verificando los cambios del mismo tamaño mediante hash. Los tres casos pasaron diez repeticiones en Windows. [CI en Windows](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48035589095/job/147371405548)

<a id="サイドチェイン測定のwavを保存後に照合する"></a>
## Verificar los WAV de una medición de cadena lateral guardada

Se añadió un ejemplo con la biblioteca estándar de Python para verificar tres WAV contra el JSON de una medición guardada. En Windows aceptó las copias en otro directorio y rechazó una modificación del detector sin cambio de tamaño, una ruta inválida, un nombre de salida distinto y una clave JSON duplicada. Queda comprobar la verificación en el CI de distribución del SDK. La publicación formal sigue en pausa.

<a id="サイドチェイン測定で使ったwavを後から確認する"></a>
## Identificar los WAV de una medición de cadena lateral

El informe registra el SHA-256 y el tamaño en bytes de los WAV de entrada, detección y salida. Una comprobación independiente en Windows confirmó los tres archivos y tres pruebas retuvieron el informe cuando cambió un archivo durante la medición. La prueba local más amplia agotó el tiempo de espera. Queda revisar CI y añadir un ejemplo de verificación sin conexión de un informe guardado. La publicación formal sigue en pausa.

<a id="サイドチェイン処理の前後を別のmcp接続で測る"></a>
## Medir el procesamiento de cadena lateral en una segunda conexión MCP

Procesar con un WAV detector y un plan de curva, y comparar los picos y el RMS en intervalos de fotogramas alineados.

<a id="ローカルmcpでwavのサイドチェインを使う"></a>
## Usar compresión WAV de cadena lateral mediante MCP local

Publicar los ajustes fijos y la automatización con bibliotecas compatibles. Validar los nombres de los WAV de entrada y detección y producir el mismo audio que la CLI.

<a id="サイドチェインの設定変更をwavに適用する"></a>
## Aplicar una curva de cadena lateral a un archivo WAV

El procesamiento aplica cambios en los fotogramas indicados del WAV de entrada y produce el mismo audio con distintos tamaños de bloque. Si un evento queda fuera de la entrada, no publica el destino.

<a id="pythonでサイドチェインの設定を変更する"></a>
## Cambiar la curva de cadena lateral desde Python

Cambiar el umbral y la relación mediante eventos con posición de muestreo. El ejemplo también incluye el procesamiento sin eventos con una DLL anterior.

<a id="c-apiからサイドチェインの設定を変更する"></a>
## Cambiar la curva de cadena lateral desde la API de C

Reservar la memoria de eventos al crear el procesador y cambiar el umbral y la relación en una muestra concreta. Si el procesamiento falla, se conservan los ajustes y la salida anteriores.

<a id="単体cでサイドチェインの設定を変更する"></a>
## Cambiar la curva de cadena lateral en C++ independiente

El nuevo ejemplo cambia el umbral y la relación en la segunda muestra del primer bloque y muestra que el siguiente conserva esos valores.

<a id="macosで他のosのサイドチェインを再生する"></a>
## Reproducir en macOS proyectos de cadena lateral de otros sistemas

Volver a abrir en el anfitrión CLAP de macOS los OSTFP guardados en Linux y Windows. Verificar ambas frecuencias con cada uno de los tres sistemas como destino de reproducción.

Una sola ejecución de GitHub Actions verificó las seis direcciones entre los tres sistemas a 44,1 y 48 kHz. Las 12 reproducciones coincidieron en los ocho cambios guardados y el PCM estéreo. [Resultados de reproducción en los tres sistemas](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48022516862)

<a id="windowsで他のosのサイドチェインを再生する"></a>
## Reproducir en Windows proyectos de cadena lateral de otros sistemas

Volver a abrir en el anfitrión CLAP de Windows los OSTFP guardados en Linux y macOS. Guardar el registro de verificación de ambas frecuencias.

<a id="サイドチェインの再生証跡で変更位置を厳密に確認する"></a>
## Validar las posiciones en la evidencia de cadena lateral

Verificar el tipo, el orden y el rango de los fotogramas y rechazar valores booleanos en campos numéricos.
