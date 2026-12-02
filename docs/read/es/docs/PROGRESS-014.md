<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-014.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)

[Todos los registros](PROGRESS.md) · 1301–1331

<a id="ostf-toolsの仕組みを5枚の図で解説"></a>
## Explicar OSTF Tools en cinco diagramas

Se ilustraron en cuatro idiomas el descubrimiento y la negociación, la confirmación, la sincronización, el transporte VST3 y el almacenamiento.

[Cómo funciona OSTF Tools](../../../OVERVIEW.es.md#tools)

<a id="ostf-toolsの同期クライアントをsdkに実装"></a>
## Implementar el cliente de sincronización de OSTF Tools en SDK

A la parte de TypeScript y la herramienta de Python se añadió la revisión basada en las últimas modificaciones, la destrucción de las respuestas antiguas y la desactivación de la vista durante el corte. En ambos idiomas se ha realizado la misma edición de harmony con Undo y se ha asegurado de que las respuestas antiguas o otras respuestas de suscripción no entran en la vista de visualización. En realidad, VST3 también confirmó el rechazo de las respuestas antiguas, notificaciones repetidas y la reconectividad que cambió los permisos de lectura. La liberación oficial está reservada.

[Procedimiento de sincronización de la parte Tool.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#using-the-sdk-in-the-tool)

<a id="ostf-toolsの同期ホストをsdkに実装"></a>
## Implementación de hostes de sincronización de OSTF Tools en SDK

Añadió en TypeScript y Python un abono, notificaciones de modificación y snapshots con el alcance de lectura. A pesar de editar la harmonía, la harmonía interna se actualizó mientras mantenió la elección del lado de la nota, y Undo confirmó que llegará como una nueva modificación en ambos idiomas. La liberación oficial está reservada. Abriendo el mismo VST3 en Windows en dos instantes, se confirmó que las vistas se actualizan tanto en Editar como en Undo. Se mantendrá la confirmación en una DAW independiente.

[Proyecto de tiempo simultáneo.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="開いているostf-toolsのプロジェクト同期を策定"></a>
## Sincronización del proyecto de OSTF Tools abierto

Añadió especificaciones para notificar los cambios en el mismo proyecto a todas las herramientas que están abonadas, sin importar la gama de pantalla. Cada herramienta actualiza automáticamente los datos de fondo autorizados y no puede confirmar las sugerencias antiguas. El procesamiento de suscripción de SDK y la conexión con VST3 no se han implementado.

[Proyecto de tiempo simultáneo.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="第三者daw向けの受け入れ手順を公開"></a>
## Publicado el procedimiento de aceptación para la tercera parte DAW

Conectó a los huéspedes externos al examen común de VST3 real, para que pudiera conectar el almacenamiento, la redimensionamiento y la Undo de DAW. Se conectó al anfitrión de referencia a la entrada exterior para comprobar el testador. Los resultados de conformidad de la DAW de terceros se obtendrán realizando el mismo examen en el adaptador de la DAW.

[Procedimiento de prueba de terceros DAW](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

<a id="実vst3の共通提案とsqliteのundoを検証"></a>
## Recomendaciones comunes de VST3 real y verificación de Undo de SQLite

Anónimo Windows VST3 recibió tres propuestas de operaciones en el IID común, comparado con un solo Core y OSTFP. En Python, el anfitrión de referencia reconectó SQLite y confirmó la negativa a la modificación antigua, la consistencia original después de Undo y el mantenimiento de un proyecto distinto. En la DAW de terceros, se mantiene un trabajo para ver la misma entrada de prueba en la edición real y conectarse a Undo.

[Reproducción de los exámenes VST3](../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison)

<a id="共通のostf-toolで2つの参照ホストを照合"></a>
## Con una herramienta de OSTF común, conectar a dos anfitriones de referencia

Se conectó la misma herramienta de prueba a los anfitriones de referencia de JavaScript y Python para comparar el resultado individual con la edición, la re-lead y la Undo en OSTFP. A continuación, se verifica la transferencia de plugins reales de la propuesta común y la conexión de almacenamiento de DAW independiente a Undo.

[2 Procedimiento de restauración del anfitrión.](../examples/sdk/tools-editing/README.md)

<a id="ostf-tools編集プロファイルを策定"></a>
## OSTF Tools para crear perfiles de edición.

Dos DAW definieron un contrato común para la operación de notas de la misma herramienta y para la confirmación, el almacenamiento y la reincorporación de los adicionamientos de audio. A continuación, conectar la ruta común al anfitrión de referencia y comparar los resultados de 2 anfitriones utilizando la misma herramienta y la entrada.

[Editar el perfil](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

<a id="フリーズと解除の保存仕様"></a>
## Conservación de frío y descarga.

Definición del estado de congelación de la Sesión de Producción, referencia a los renderes y cambio para mantener el track original, desactivar y tratar en caso de fracaso. El examen se realiza en piezas de esquema JSON. La implementación de SDK y el examen de movimiento de voz real son los siguientes proyectos.

[Freezer especificaciones](../spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="json構造図を4言語化し形式一覧と照合"></a>
## Localizar los diagramas JSON en cuatro idiomas y revisar la cobertura de formatos

Se generaron diagramas completos en inglés, japonés, español y chino simplificado. El índice abarca 19 familias y siete puntos de entrada JSON fijos. A los 57 esquemas se añadieron 13 borradores de desarrollo y un diagrama de los mensajes de ejecución de OSTF Tools.

Se confirmaron los mismos números de fila y destinos de referencia en los cuatro idiomas. El cambio documental no incluyó pruebas de ejecución del SDK. Las futuras modificaciones de esquemas deben actualizar también las traducciones y los diagramas.

[Abrir los diagramas JSON completos](../../../OVERVIEW.es.md#schema-trees)

<a id="全jsonパラメーターを仕様書の画像として図示"></a>
## Diagramar todos los parámetros JSON en imágenes

Las imágenes estáticas incluyen la jerarquía completa, las explicaciones y las referencias numeradas. El índice enlaza cada formato y el mapa de referencias.

[Diagramas JSON estáticos](../../../images/schema-diagrams/README.md)

<a id="全jsonパラメーターの参照ツリーを生成"></a>
## Generar árboles JSON enlazados desde los esquemas

El generador produce árboles navegables para la edición actual. El paquete opcional agrega todos los esquemas fijados en la base 5.4.

[Árboles de parámetros JSON](../../../OVERVIEW.es.md#schema-trees)

<a id="midi楽譜の変換とプラグイン状態を図解"></a>
## Diagramas de MIDI, notación y plugins

Seis diagramas cubren MIDI 2.0, expresión, DAWproject, MusicXML, signos y estado de plugins. La propuesta conserva los signos y documenta las decisiones de reproducción.

[Diseño de conversión y reproducción](../../../guides/es/score.md#format-exchange)

<a id="歌唱データと歌唱ソフトへの受け渡しを図解"></a>
## Ilustrar datos vocales e intercambio con editores

Tres figuras muestran la línea vocal, los controles y el intercambio con Synthesizer V y VOCALOID. La conversión nativa y la prueba de ida y vuelta quedan por verificar.

[DAW](../../../guides/es/score.md#vocal-arrangement)

<a id="曲とdawの保存項目を図示"></a>
## Mostrar el JSON de la canción y el proyecto

El diagrama usa un ejemplo real para mostrar ticks, notas relativas al clip, frames de audio y vínculos ZIP. También incluye transporte, repeticiones, tomas y automatización.

[DAW](../../../OVERVIEW.es.md#song-storage)

<a id="トラックからミキサーへの接続を図示"></a>
## Seguir los datos hasta el mezclador

El diagrama en cuatro idiomas relaciona pista, MIDI, voz, dispositivos, entrada grabada, controles y buses. El ejemplo incluye una salida directa y un envío del mismo canal.

[DAW](../../../OVERVIEW.es.md#track-connections)

<a id="2つのチャンネルから同じバスへ送る"></a>
## Enviar dos canales al mismo bus

La melodía y la grabación tienen un envío al mismo bus paralelo. Usa un ID único en todo el mezclador, también para envíos desactivados. El informe indica la entrada repetida con duplicate-send-id.

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp)

<a id="歌唱レーンとサーバーでの呼び出しを図示"></a>
## Mostrar carriles vocales y peticiones al servidor nativo

El panorama muestra melodía, coros, letra visible y pronunciación junto a sus campos. C++ abre un paquete OSTFP y Rust abre un archivo Core. Ambos devuelven el título y las pistas al navegador.

[Pistas del DAW](../../../OVERVIEW.es.md#daw-tracks) · [Ruta de la petición](../../../OVERVIEW.es.md#choose-sdk)

<a id="dawのトラックとマスターの保存先"></a>
## Dónde se guardan las pistas del DAW y el máster

La guía ilustrada relaciona cinco carriles del DAW con Lite, Core y Production Session. En el proyecto con producción, la melodía y la grabación van al mismo máster. El paquete con solo Core no lleva documento de producción. En Windows, ambos ejemplos nativos, C++ y Rust, leyeron el mismo título y la misma pista sin interfaz gráfica. La aplicación ofrece la interfaz web.

Los dos diagramas se renderizaron en cuatro idiomas y se comprobó que el texto cabe en sus paneles. La lectura del tempo original de Core superó los cinco trabajos de CI en Windows, Linux y macOS.

[DAW](../../../OVERVIEW.es.md#daw-tracks) · [SDK](../../../OVERVIEW.es.md#choose-sdk) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46472468393)

<a id="スコアに保存したテンポでオーディオの境界を求める"></a>
## Situar un límite de audio con el tempo guardado

En Windows, los ejemplos de C++ y Rust superaron cada uno 65 pruebas, incluida la comparación con fracciones calculadas a partir de los decimales originales y el rechazo de entradas no válidas. El ejemplo C++ de identificación de grabaciones también superó sus 54 pruebas tras compartir el lector de archivos.

`develop` · `e4a6a75c3bdd380332c337fc57b7b6444ac57fe6` · [selection_frames.cpp](../../../../examples/sdk/selection_frames.cpp) · [check_native_sample_frames.py](../../../../tools/check_native_sample_frames.py)

<a id="オーディオの選択境界で端数フレームを保持する"></a>
## Conservar las fracciones de trama al seleccionar audio

Rust leyó los tempos decimales originales y midió 441/10 tramas para un tick y 63504/1 para dos pulsos a 44100 Hz. En Windows pasaron 22 pruebas de biblioteca y se omitieron diez que requieren archivos externos. El ejecutable coincidió con 112 vectores de referencia de C++ y 72 duraciones calculadas independientemente con fracciones.

Los cinco trabajos de CI de la enmienda de extensiones Lite pasaron en Windows, Linux y macOS. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46464967447)

`sdk/rust/src/score_frames.rs` · [selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

El resumen de C++ guarda el tempo como double y calcula la fracción exacta para ese valor. A 480 PPQ y 44100 Hz, un tick a 120.1 BPM da 64651283713228800/1408547695956241 con el resumen de C++ y 55125/1201 al leer los bytes originales en Rust. A 120 BPM ambos dan 735/16.

<a id="liteの曲を-ostfl-で保存する"></a>
## Guardar una canción Lite como .ostfl

En la rama develop de 6.0 las canciones Lite nuevas se guardan con `.ostfl`. Los ejemplos de 5.4 con `.ostfl.json` se siguen abriendo. Solo cambia el nombre del archivo.

Ambos SDK expandieron los cinco ejemplos renombrados y el de 5.4 con el mismo contenido musical. En los seis casos, la CLI de Python conservó ese contenido en la ida y vuelta. Los cinco archivos renombrados conservaron su SHA-256.

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="rustで選択区間の秒数を読む"></a>
## Medir una selección con la versión preliminar de Rust

La versión preliminar de Rust midió 1,44 segundos para dos pulsos a 62,5 y 125 BPM. En Windows pasaron 20 pruebas de biblioteca y se omitieron diez que requieren archivos de prueba externos.

`sdk/rust/examples/selection_time.rs` · `examples/sdk/decimal-clocks.candidate.ostf`

<a id="3拍子の2小節を試す"></a>
## Probar dos compases en 3/4

Ambos SDK instalados expandieron los dos compases ilustrados en 3/4 y recuperaron los mismos datos musicales. El informe de la CLI de Python coincidió con los bytes de entrada y salida. Nueve casos por implementación cubrieron claves duplicadas, redondeo, ID modificados, notas que sobrepasan la sección y las diferencias entre el idioma de la canción y el de la letra.

`develop` · `cd759baa2ef54e38246f9b3a2e241b51262030c1` · [practice.ostfl.json](../../../../examples/sdk/practice.ostfl) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46456710895)

<a id="曲を切り替えても変換元を特定する"></a>
## Conservar el URI de origen al cambiar de canción

Se probaron las cinco conversiones públicas de JavaScript y un rechazo de proyecto. Los URI se leyeron mediante getters heredados. Tras seleccionar otro archivo, cada informe conservó la selección inicial y la ruta del score dentro del proyecto.

`develop` · `a7fa0b1357a765890fa2a7adc82e9144454a4bf3` · [De Core a Lite](../../../guides/es/score.md#lite-projection)

<a id="開いたファイルから書き出し操作を選ぶ"></a>
## Elegir la exportación según el archivo abierto

Los dos SDK declaran ofertas limitadas distintas para un score independiente y para un proyecto que solo contiene el score. Las dos pruebas de declaración y selección pasaron en cada lenguaje. Las pruebas de CLI que habían agotado el tiempo pasaron con los mismos paquetes instalados. Una comprobación de JavaScript mostró que cambiar de archivo durante la exportación podía asociar el URI nuevo con la huella del score anterior. El siguiente cambio conservará los URI del momento de la llamada.

`develop` · `b536d10f874b7bba55a964ae67b3ff1cef4998c7` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46454156801)

<a id="スコアだけのプロジェクトから4つのコードを渡す"></a>
## Exportar cuatro acordes desde un proyecto que solo contiene el score

JavaScript y Python exportaron los cuatro acordes del score en music/rehearsal.ostf y registraron cada omisión autorizada. Las pruebas rechazaron omitir idiomas sin permiso, un ID de proyecto distinto y un documento adicional. Cada implementación calcula la huella sobre sus propios bytes de salida. Los tipos de TypeScript permiten consultar las omisiones del informe en modo estricto.

`develop` · `2729f05d02fe1c08832d94bfa01b1fd300c4d8b7` · [rehearsal.ostfp](../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../../../../examples/sdk/lite-projection/list-omissions.mts)

<a id="liteに書き出せないときに元の曲を残す"></a>
## Conservar la canción original si se rechaza la exportación Lite

Con permiso para omitir solo el subtítulo, ambos SDK anteriores devolvían la ruta de idiomas sin un informe de rechazo. Los SDK en desarrollo conservan en el informe la identidad del original, la política solicitada y el motivo restante. Pasaron tres pruebas específicas en JavaScript y tres en Python. Los cuatro manuales reutilizan la figura de esta progresión. El siguiente paso aplicará la proyección explícita a proyectos que contienen solo el score, conservando la identidad del paquete y la ruta exacta del miembro.

En Windows el paquete npm y el wheel instalados devolvieron el mismo informe de rechazo. El score y el informe de ejemplo pasaron sus respectivos esquemas. En un proyecto con solo el score, ambos lectores estrictos identificaron el archivo y localizaron el subtítulo y los idiomas en el miembro anidado.

`develop` · `50329c68d0b4109ec9e783446480d2a85db77d4f` · [De Core a Lite](../../../guides/es/score.md#lite-projection) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46446500277)

<a id="候補版の回帰試験でインストール先のvalidatorを使う"></a>
## Usar el validador instalado durante toda la verificación

El ejemplo PCM mixto y el intercambio de auditorías pasaron los cinco trabajos en d15fae7c. En 9b6edad0 la nueva prueba aislada intentó ejecutar el validador del árbol fuente, sin compilar en Linux. La prueba corregida usa el validador de la instalación npm para comprobar tanto el grafo como la auditoría.

Con la prueba corregida pasó la verificación local de los paquetes en Windows. El titular ha limitado esta ejecución al desarrollo en develop. La publicación queda aplazada.

Para el siguiente hito de Lite se reprodujo la falta del informe de rechazo: se pidió omitir solo el subtítulo de una canción que también tenía idiomas. Se obtuvo la ruta de idiomas, pero ningún informe identificó la entrada. La siguiente prueba comprobará la identidad de entrada, la política solicitada, la causa del rechazo y la ausencia de salida Lite.

`develop` · `9b6edad0e4ed9ebae31e96e31db6348b0e4b2523` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46442330128) · [SDK 0.11.0](releases/SDK-0.11.0.md)

<a id="rmsで小さな差を保持し候補版の配布範囲を確定"></a>
## Conservar diferencias pequeñas en el RMS y preparar el candidato

En d15fae7c, 33 diferencias máximas seguidas de 34 diferencias de un paso dieron un RMS de 1.4036199695327995. Invertir los pares cambiaba el veredicto con una tolerancia de 1.4036199695328. Tras la corrección, ambos SDK dieron 1.4036199695328022 en los dos órdenes, igual que el cálculo independiente con enteros y Decimal. La prueba completa de observaciones también se ejecuta con los paquetes instalados.

Verifica el candidato SDK 0.11.0 desde el commit limpio. Coteja las identidades, capacidades, ambos ejemplos PCM y la auditoría bidireccional en los tres sistemas de CI. Inspecciona el ZIP fuente y sus sumas. Una vez fijado el candidato, continúa con una operación pendiente del plan.

`develop` · `d15fae7cbd2784ecee85140c40f5e756a5c8617b` · [SDK 0.11.0](releases/SDK-0.11.0.md) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="チャンネル数が違う録音の監査記録をsdk間で交換"></a>
## Intercambiar una auditoría de canales incompatibles

En Windows, cada SDK instalado emitió una auditoría de un proyecto de prueba con una toma estéreo de 24 bits y una referencia mono de 16 bits. Cada validador comprobó el registro del otro SDK, incluidas las identidades del proyecto y de las dos grabaciones, y rechazó seis entradas inválidas. No se calculó un pico ni un RMS. Las guías en cuatro idiomas ilustran por qué el recuento de canales impide comparar los dos cuadros.

La CI de dedc7a76 detectó tres páginas de API generadas que aún enlazaban con la prueba anterior en vez del nuevo ejemplo ejecutable. Se regeneraron las páginas y sus traducciones. Sigue comprobar la distribución desde el código limpio y fijar el candidato con el alcance actual.

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/es/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
