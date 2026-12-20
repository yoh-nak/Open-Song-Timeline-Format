<a id="開発引き継ぎ記録"></a>
# Registro de desarrollo y verificación

[![English](../../../images/nav/lang-en.svg)](../../en/docs/PROGRESS-033.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-033.md) [![Español](../../../images/nav/lang-es.svg)](PROGRESS-033.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-033.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../PROGRESS.md)


[Vista previa de detección de pentagramas 0.1.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[Todos los registros](PROGRESS.md) · 3201–3300

<a id="保存済みゲインの変化点とフィルターディレイの処理順を検証"></a>
## Verificar los cambios de ganancia y el orden del filtro y el retardo

La prueba convierte los pasos de ganancia de Production Session en posiciones de muestra y los procesa con un filtro promediador y un retardo mediante el ABI de C. El PCM a 48 y 96 kHz coincidió en cuatro particiones de bloques, incluido el cambio de tempo y la cola de cuatro fotogramas. Invertir la ganancia y el filtro cambió el fotograma 4 y la prueba rechazó ese orden guardado. [Prueba numérica y procedimiento de repetición](SDK_ADOPTION.md#render-saved-gain-steps-before-a-filter-and-delay)

<a id="代替レンダーのdaw検証を適合試験に追加"></a>
## Añadir la verificación del renderizado en las DAW a la matriz de aceptación

La matriz conserva los resultados de detección, proyectos guardados y mezclas de REAPER y Transit para repetir la prueba sin abrir las DAW. Registra por separado el renderizado numérico y la reapertura en cada DAW. Tras trasladar la evidencia, el comprobador rechazó cambios en el desplazamiento del audio fuente, la ganancia del mezclador y el audio copiado. [Repetir la matriz de aceptación](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="エフェクトが見つからないdawへ代替レンダーを引き継ぐ"></a>
## Transferir el renderizado conservado a una DAW sin el efecto guardado

El ejemplo receptor elige el audio procesado por ganancia, filtro promediador y retardo según el inventario de efectos. REAPER y Transit guardaron y reabrieron el proyecto y comprobaron los 30 000 fotogramas a través de un cambio de tempo. Los ajustes del efecto original se conservaron en OSTFP. [Repetir la verificación del renderizado conservado](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="凍結済みostfpのプリポストフェーダーセンドを引き継ぐ"></a>
## Transferir envíos anteriores y posteriores al fader desde un OSTFP congelado

El plan incluye envíos de pistas de partitura congeladas. El comprobador verificó los puntos de toma guardados en REAPER y Transit y comparó el PCM con la mezcla calculada a partir de la pista nativa y el WAV conservado. Rechazó los proyectos con puntos de toma cambiados incluso al actualizar sus huellas en el informe. [Repetir la comprobación de envíos](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="凍結済みostfpからバスとゲインを引き継ぐ"></a>
## Transferir el bus y la ganancia desde un OSTFP congelado

El plan de recepción incorpora el bus y las ganancias de canal de Production Session. REAPER y Transit guardaron el instrumento CLAP a través del bus y enviaron el WAV conservado directamente al máster. Cada DAW reprodujo su PCM tras reabrir. La prueba rechazó rutas modificadas, revisiones obsoletas y panoramización fuera del alcance, conservando el OSTFP y el ZIP existente. [Repetir la comprobación del bus y la ganancia](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="同じ複数トラックostfpを2つのdawで再現"></a>
## Reproducir el mismo OSTFP multipista en dos DAW

Transit seleccionó el estado del instrumento nativo y el WAV conservado del mismo OSTFP congelado, luego guardó y reabrió el proyecto. Entre REAPER y Transit, los 10 240 fotogramas difirieron como máximo en un paso PCM24. El comprobador rechazó seis cambios en las notas guardadas, la salida, el audio copiado o el renderizado. [Pasos para repetir la prueba en dos DAW](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="公開済みsdk-10と開発版のostfp試験を分ける"></a>
## Pruebas OSTFP separadas para el SDK 1.0 publicado y el de desarrollo

Los SDK publicados de Python y JavaScript 1.0.0 verificaron la migración, la conservación exacta, el audio conservado, el preajuste opcional y el rechazo si falta un preajuste obligatorio. Las pruebas de desarrollo comprueban por separado el diagnóstico previo, la reapertura autorizada y la colocación de audio externo. [Verificación con el SDK publicado](SDK_ADOPTION.md#check-the-published-sdk-10-ostfp-reader)

<a id="複数トラックの引き継ぎを保存済み資料から再検証"></a>
## Repetir la transferencia multipista con las evidencias guardadas

La prueba de conformidad verifica la selección de rutas y los proyectos guardados en la DAW. Comparó ambas capturas PCM sin iniciar la DAW y rechazó seis cambios en el estado o el WAV seleccionado, las rutas de salida o el audio capturado. [Procedimiento para repetir la transferencia](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="複数トラックのネイティブ音源と代替音声を同時に引き継ぐ"></a>
## Transferencia conjunta de pistas nativas y audio conservado

El ejemplo receptor selecciona una ruta para cada pista del OSTFP congelado. En REAPER una pista usó el instrumento nativo y la otra el WAV conservado. El renderizado inicial y el obtenido tras reabrir coincidieron con la suma de las pistas verificadas en los 10 240 fotogramas PCM. Se informó la ubicación del preajuste opcional ausente. El control con el preajuste obligatorio ausente se rechazó y conservó la salida existente. [Procedimiento de recepción multipista](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="保存済みostfpを受信アダプターで直接開く"></a>
## Apertura directa de un OSTFP guardado en el adaptador receptor

El receptor extrae el WAV conservado o el estado del instrumento a partir del OSTFP congelado, el comprobante revisado y el inventario receptor. En REAPER creó una sesión nativa nueva con la posición de nota y el estado del OSTFP. Las rutas alternativa inicial, alternativa tras reabrir y nativa coincidieron en los 10 240 fotogramas. Se conservó el OSTFP original. [Instrucciones de apertura directa](SDK_ADOPTION.md#open-the-frozen-audition-directly-from-ostfp)

<a id="別メーカーのdawでもostfpの代替経路を検証"></a>
## Verificación de la ruta alternativa de OSTFP en una segunda DAW

Un escaneo CLAP aislado en REAPER reprodujo las mismas selecciones que en Transit. Sin el instrumento, el renderizado inicial y el de reapertura en otro proceso coincidieron con los 10 240 fotogramas conservados. Con el instrumento presente se restauró el estado guardado y la salida nativa coincidió exactamente con la audición previa de la misma DAW. [Alcance de la verificación con dos anfitriones](SDK_ADOPTION.md#replay-the-receiver-scan-with-the-adoption-matrix)

<a id="ostfpの代替経路の選択を適合試験で再検証"></a>
## Reproducción de la selección alternativa de OSTFP en la matriz de adopción

La matriz de adopción conservó los inventarios del anfitrión receptor, los proyectos guardados, el estado extraído del instrumento y tres exportaciones de audio. Desde otra ubicación reprodujo la selección alternativa inicial, la selección alternativa tras reabrir y la selección nativa restaurada sin ejecutar la DAW. La consulta marca como verificada la selección por el adaptador receptor y como no verificada la selección nativa de OSTFP en la DAW. [Procedimiento de repetición](SDK_ADOPTION.md#replay-the-receiver-scan-with-the-adoption-matrix)

<a id="受信ホストの検出結果でostfpの代替レンダーを選択"></a>
## Selección de un renderizado alternativo de OSTFP con el escaneo del anfitrión receptor

El adaptador de referencia comparó el escaneo CLAP de la DAW con el formato y el identificador estable verificados en OSTFP. Sin el instrumento, seleccionó el WAV alternativo y obtuvo los mismos 10 240 fotogramas PCM24 antes y después de reabrir en un proceso separado. Con el instrumento, recuperó el estado guardado en una sesión nativa de prueba existente y no creó el WAV alternativo. Rechazó un inventario de otro formato y conservó el OSTFP original y el WAV existente. [Uso de los resultados de detección](SDK_ADOPTION.md#select-the-retained-audition-from-a-receiver-scan)

<a id="収録pcmの差をデバイス位置と同じ時刻軸で照合"></a>
## Localización de una diferencia del PCM capturado en el reloj del dispositivo

El loopback de proceso WASAPI registró los tiempos y fotogramas copiados de cada paquete. En el control de pausa de envío a 48 kHz, la hora QPC estimada de la primera diferencia en PCM cayó dentro de la pausa, entre las posiciones 37 920 y 41 760 del dispositivo. La comparación normal pasó y el control con evidencia de paquetes incompleta fue rechazado. [Instrucciones de comparación de relojes](SDK_ADOPTION.md#observe-hardware-position-and-loopback-pcm-in-one-run)

<a id="デバイス位置とプロセスループバックを同じ実行で測定"></a>
## Medición de la posición del dispositivo y del loopback de proceso en la misma ejecución

El anfitrión de referencia WASAPI midió 250 veces la posición del dispositivo tanto durante la reproducción normal a 48 kHz como durante una pausa deliberada del envío. La captura normal coincidió con los 96 000 fotogramas de la señal de prueba. En el control, la posición avanzó durante la pausa y el PCM capturado difirió a partir del fotograma 33 123 del marcador. Los paquetes no mostraron marcas de discontinuidad ni errores de tiempo. [Procedimiento de medición y verificación](SDK_ADOPTION.md#observe-hardware-position-and-loopback-pcm-in-one-run)

<a id="ホストのマスター出力とプロセス収録の連続性を検証"></a>
## Verificación de la continuidad del máster al loopback de proceso

Se comparó una ventana máster de 144 000 fotogramas con el loopback de proceso WASAPI en once capturas de Windows a 48 kHz. En siete coincidió todo el PCM. En una faltaron los primeros 1280 fotogramas. Tres controles que pausaron la captura a propósito generaron diagnósticos distintos para los fotogramas que faltaban y las diferencias de PCM tras reanudarla. La salida física y los plazos del anfitrión completo siguen pendientes de verificar. [Instrucciones de verificación de continuidad](SDK_ADOPTION.md#check-master-window-continuity)

<a id="サイドチェインの処理時間をホストのコールバック周期と照合"></a>
## Comparación del tiempo de proceso de la cadena lateral con el período del anfitrión

Las capturas de anfitriones a 48 kHz se volvieron a comprobar sumando los tiempos DSP dentro de cada llamada del anfitrión. Cinco llamadas de 480 fotogramas de Transit y dos de 1024 fotogramas de REAPER quedaron dentro del período. Las llamadas parciales se contaron por separado. Un control con tiempo DSP un nanosegundo por encima del período padre falló pese a que coincidía el PCM. Los plazos del anfitrión completo y del dispositivo de audio siguen sin verificar. [Procedimiento de prueba](SDK_ADOPTION.md#compare-actual-processor-spans-during-daw-playback)

<a id="float32の書き出しをpcm24の検査音声と照合"></a>
## Comparación de exportaciones Float32 con audio de prueba PCM24

El verificador común de reapertura comparó los WAV a 44,1 kHz de antes y después de reabrir. Comparó la importación directa de Studio Pro con VST3 y la ruta de Transit con CLAP mediante el puente MIDI. Compara las posiciones de inicio y las muestras cuando los valores Float32 pueden representarse exactamente en PCM24. Tras la conversión coincidieron los 196 000 fotogramas estéreo. La sesión de prueba de Studio Pro solo ofrecía 44,1 kHz. Queda por verificar la comparación de importación directa con VST3 a 48 kHz. [Comando para repetir la prueba](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="2つ目のdawでは最初のvst3発音がフレーム0"></a>
## El primer inicio de VST3 en la segunda DAW cae en el fotograma 0

En Windows x64 asignamos instrumentos VST3 de prueba a las dos pistas importadas en Fender Studio Pro 8.0.0.110141. La primera exportación a 44,1 kHz y la exportación tras reabrir en el mismo proceso coincidieron byte a byte en los 196 000 fotogramas estéreo Float32. Los dos primeros pulsos aparecieron en el fotograma 0 y las 16 notas coincidieron con los inicios calculados a partir del MIDI de notación. Los bytes de los datos de nota se conservaron al asignar los instrumentos. [Instrucciones de medición con VST3](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="vst3の先頭発音差をホスト入力で確認"></a>
## Localizar la diferencia inicial de VST3 en la entrada del anfitrión

Capturamos los eventos que Transit 0.7.6 envió a los instrumentos VST3 de prueba. En ambos canales, el primer Note On llegó con desplazamiento 1 en el bloque del fotograma 0 del proyecto. Las posiciones de las 16 notas recibidas coincidieron con el PCM. El resultado se reprodujo con el primer guardado y al volver a abrir el proyecto. El registro no cambió el PCM. [Registro de entrada VST3](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="vst3検査音源を追加し先頭の1フレーム差を測定"></a>
## Instrumentos VST3 de prueba y una diferencia inicial de un fotograma

Compilamos instrumentos VST3 de prueba separados para izquierda y derecha en Windows x64. El host de referencia verificó los inicios al comienzo y dentro de un bloque a 44,1 y 48 kHz. En Transit 0.7.6, renderizar el mismo proyecto importado directamente con VST3 retrasó solo el primer inicio de cada pista un fotograma respecto a CLAP. Los otros 14 inicios y el PCM a partir del fotograma 2 coincidieron. La diferencia persistió al reabrir el proyecto y se rechazó al comprobar la coincidencia exacta. [Instrumentos de prueba y resultados](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="dawprojectの直接取り込み後に音声を照合"></a>
## Verificar el audio tras importar DAWproject directamente

En Transit 0.7.6 sobre Windows x64 asignamos instrumentos CLAP de prueba a las dos pistas importadas directamente. Las 16 notas y los 213 333 fotogramas de PCM24 estéreo a 48 kHz coincidieron en el guardado nativo inicial y tras reabrir en otro proceso. Todos los inicios coincidieron con el MIDI de la aplicación de notación. El verificador rechazó un WAV retrasado un fotograma. [Alcance de la importación directa y la verificación de audio](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="dawprojectの再読込記録を再照合できるようにした"></a>
## Verificación de observaciones tras reabrir DAWproject

La comparación convirtió exactamente las observaciones de las dos DAW desde 480 y 960 PPQ y las contrastó con la vista previa y el MIDI independiente. Tras mover la matriz de adopción, se verificaron 78 archivos. Un cambio en el fin de la última nota del violonchelo fue rechazado incluso después de actualizar los hashes del inventario. Cada DAW se necesita para una captura nueva. Las observaciones guardadas se pueden verificar sin abrirlas. [Instrucciones de verificación](../examples/sdk/musicxml-playback/README.md#replay-saved-observations)

<a id="同じdawprojectを2つのdawで保存再読込"></a>
## Guardar y volver a abrir el mismo DAWproject en dos DAW

En Windows x64, Fender Studio Pro 8.0.0.110141 abrió directamente los mismos bytes de DAWproject que Transit 0.7.6. Guardó un archivo nativo, lo cerró, lo volvió a abrir en el mismo proceso y guardó una segunda copia. Las dos DAW coincidieron en las alturas, los inicios, los finales y las velocidades de las 16 notas de las dos pistas, así como en 108 BPM y el compás de 1/4, en el guardado inicial y tras volver a abrir. El MIDI de la aplicación de notación coincidió en alturas e inicios. La comparación detectó un cambio en la última nota del violonchelo en una copia de la observación. Los instrumentos estaban sin asignar y no se midió la renderización de audio. [Pasos para transferir a DAWproject](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="反復後の2トラックをdawprojectで引き継ぐ"></a>
## Transferir dos pistas con la repetición expandida mediante DAWproject

El plan finito de visitas se expandió a dos clips MIDI en pulsos dentro de DAWproject. Transit 0.7.6 en Windows x64 importó el archivo y abrió el proyecto guardado desde otro proceso. Coincidieron las 16 alturas, los inicios y finales de las notas, los 108 BPM y el compás de 1/4. La vista previa enumera las omisiones. El exportador rechaza una vista previa modificada o un intento de sobrescribir el destino. [Pasos para transferir a DAWproject](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="441-khzの反復レンダーと2レートの証拠を検証"></a>
## Verificar renders a 44,1 kHz y conservar pruebas de ambas frecuencias

En Windows x64, REAPER 7.86 y Transit 0.7.6 guardaron las mismas 16 notas. En las cuatro capturas a 44,1 kHz, antes y después de reabrir, coincidieron los 196 000 cuadros PCM. El informe de 48 kHz se reprodujo byte por byte y se rechazó una captura de otra frecuencia presentada como de 44,1 kHz. La matriz conserva los proyectos nativos, las notas y los WAV de ambas frecuencias y permite verificarlos sin iniciar los DAW. [Pasos para verificar la captura](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="2つのdawで反復のノートとレンダーを照合"></a>
## Comparar las notas y los renders de la repetición en dos DAW

Transit 0.7.6 en Windows x64 importó 16 notas resueltas del mismo OSTFP y reabrió la sesión guardada en un proceso nuevo. Los 213 333 cuadros PCM coincidieron en los cuatro renders sin conexión a 48 kHz, incluidas las dos capturas de REAPER 7.86. La comparación rechazó el control con las salidas izquierda y derecha mezcladas. El verificador permite comparar las capturas de ambos DAW. [Pasos para verificar la captura](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="複数パートの反復をdawの保存再読込で照合"></a>
## Verificar la repetición de varias partes tras guardar y reabrir en un DAW

REAPER 7.86 en Windows x64 recibió las notas de la repetición resuelta del OSTFP en dos pistas. Al reabrir el proyecto en otro proceso, las alturas y los ticks de inicio y fin de las 16 notas siguieron coincidiendo. El PCM de prueba a 48 kHz coincidió en sus 213 333 cuadros. Cambiar la última nota del violonchelo en el control hizo fallar de forma independiente las comprobaciones de notas y audio. [Pasos para verificar la captura](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="2パートの反復を楽譜アプリのmidiと照合"></a>
## Comparar las repeticiones de dos partes con el MIDI de una aplicación de notación

La exportación de MuseScore Studio 4.7.8 coincidió con los planes de repetición de ambos SDK en los ticks de inicio y las alturas de las 16 notas de piano y violonchelo. Al quitar las marcas del violonchelo o adelantar el inicio de la repetición un compás, ambos SDK señalaron una discrepancia en P2. Los materiales conservan el archivo exportado y los valores medidos. [Materiales de prueba de dos partes](../examples/sdk/musicxml-playback/README.md#notation-multipart-export)

<a id="楽譜アプリが書き出したmusicxmlで変換を検証"></a>
## Verificar la conversión con el MusicXML exportado por una aplicación de notación

En Windows x64, MuseScore Studio 4.7.8 exportó la partitura de prueba. Python y Node.js verificaron el original y confirmaron 108 BPM y ocho visitas a compases. Ambos informan de la posición del metrónomo y el formato de las dos casillas, y solo generan un candidato cuando se aprueban las omisiones. El archivo exportado se incluye intacto entre los datos de prueba. [Exportación original y pasos de reproducción](../examples/sdk/musicxml-playback/README.md#notation-app-export)

<a id="標準のmusicxml宣言付きでテンポと反復を取り込む"></a>
## Importar tempo y repeticiones con la declaración estándar MusicXML

Las versiones en desarrollo para Python y Node.js omiten la declaración estándar de MusicXML 4.0 Partwise al importar el tempo y las repeticiones. Con o sin la declaración se obtienen los mismos datos, y la vista previa identifica por hash el original completo. Se rechaza volver a aplicar la operación tras quitar la declaración, cambiar la DTD externa o definir entidades propias. Queda por comparar con archivos exportados por una aplicación de notación. [Condiciones de entrada y pasos de reproducción](../examples/sdk/musicxml-playback/README.md)

<a id="実装プロファイルの申告と音源の測定結果を照合"></a>
## La consulta devuelve la operación declarada por un Implementation Profile y la observación de la matriz en el mismo JSON. La declaración de ejemplo indica entrega UMP en un DAW independiente, y la captura vinculada sigue mostrando que no hubo entrega. El ejemplo de audio alternativo enlaza una observación verificada. Se impidió el enlace con otra operación del mismo informe y con un hash obsoleto.

Comparación de las declaraciones del Implementation Profile con las observaciones del instrumento

<a id="音源の対応状況を操作別の証跡から照会"></a>
## La consulta distingue la preparación de mensajes MIDI 1.0, la entrega MPE, la reapertura de archivos MIDI 2.0 y su entrega a la llamada de audio, y la salida de audio retenido. Se verificaron 148 archivos tras trasladar la matriz combinada de Windows x64. Se rechazó el cambio del resultado de no entrega de UMP a éxito en el host independiente incluso después de reconstruir el inventario.

Consulta de pruebas de adopción del instrumento por operación

<a id="2つのdawでライブ代替音声の収録を照合"></a>
## Comparación de capturas de audio alternativo en vivo de dos DAW

El módulo CLAP usó el mismo estado y PCM en el motor de audio nulo de Transit 0.7.6. Se registraron 60 llamadas a 48 kHz. Las tres capturas, con restauración, tras reabrir en un proceso nuevo y con la restauración retenida, coincidieron byte por byte con las de REAPER. La matriz de aceptación conserva las seis capturas y el OSTFP verificado, y repite las comprobaciones sin iniciar los DAW.

<a id="独立dawのライブ再生で代替pcmから音源へ復帰"></a>
## REAPER 7.86 en Windows x64 ejecutó con WASAPI el módulo CLAP que precargó el estado y PCM verificados. Se capturaron 214 llamadas con un tamaño de bloque informado de 144 muestras y se dividieron los bloques en dos límites. La salida fue PCM retenido, silencio y después el instrumento restaurado. Las capturas Float32 fueron idénticas al reabrir. El control sin restauración permaneció en silencio en el último ciclo y se rechazó una muestra no nula introducida en el ciclo obsoleto.

Restauración del instrumento nativo desde PCM retenido en la reproducción de un DAW independiente

<a id="同じ代替pcmで参照ホストのコールバック切り替えを検証"></a>
## Comprobación del cambio en la llamada del host de referencia con el mismo PCM retenido

Se cargaron el estado verificado y el PCM desde el OSTFP antes del procesamiento. En Windows x64, el host CLAP de referencia reprodujo el PCM exactamente durante el retraso, emitió silencio con ambos candidatos obsoletos y restauró el instrumento con una diferencia máxima de un paso PCM24. En 185 llamadas con bloques de 257 y 509 muestras no se observaron asignaciones del CRT de depuración compartido ni E/S. El cambio en vivo en un DAW independiente sigue sin verificarse.

<a id="代替音声の引き継ぎを2つのsdkで再検証"></a>
## Nueva verificación de la transferencia de audio retenido con dos SDK

El SDK 1.0 de JavaScript verificó el mapa de presets original y la partitura de audición, y reprodujo byte por byte la congelación OSTFP preparada en Python. El PCM capturado antes y después de reabrir el DAW sin el instrumento coincidió con el recurso vinculado en el OSTFP. La matriz conservó las capturas y verificó 98 archivos después de mover la carpeta. Un cambio de un byte en el PCM de reapertura se rechazó incluso tras reconstruir el inventario.

<a id="音源がないdawに検証済みの代替音声を引き継ぐ"></a>
## La audición verificada en dos hosts se preparó como una congelación OSTFP en borrador vinculada a la Visit y al estado de origen. Se rechazaron el WAV ausente o modificado, el estado alterado y un comprobante sin revisar. Transit 0.7.6 en Windows x64 importó el WAV sin el instrumento y reprodujo las 10240 muestras PCM24 por canal antes y después de guardar y reabrir. Al descongelar se conservaron el estado y el WAV.

La escucha verificada en dos hosts se guardó como una congelación OSTFP en borrador vinculada a la Visit original y al estado del preset. La comprobación rechazó WAV ausentes o modificados, cambios de estado y un registro sin aprobación. Transit 0.7.6 en Windows x64 importó el WAV sin el instrumento disponible. Los 10240 fotogramas de PCM24 coincidieron con el original antes y después de guardar y reabrir. Al descongelar se conservaron el estado original del preset y el WAV.

<a id="2つのdawで同じ音色状態と書き出しを照合"></a>
## Comparación del mismo estado de preset y del audio en dos DAW

Una conversión externa aplicó el mismo estado CLAP en Transit 0.7.6 sobre Windows x64. Los 12 bytes de estado coincidieron al reabrir y al volver a guardar sin el instrumento. Transit renderizó la misma nota de prueba que REAPER 7.86. Los dos DAW reprodujeron su propio PCM exactamente al reabrir. Entre hosts hubo una diferencia máxima de un paso PCM24 y ambas capturas sin instrumento fueron silenciosas. La matriz de aceptación permite volver a comprobar los dos conjuntos.

<a id="dawで音色マップの保存前と再読込後のpcmを照合"></a>
## Comparación del PCM del DAW antes y después de reabrir el preset

REAPER 7.86 en Windows x64 renderizó una nota con el estado de ganancia de 0,5 aplicado mediante conversión externa. El PCM estéreo a 48 kHz coincidió exactamente antes y después de reabrir. El inicio, la liberación y la relación de ganancia coincidieron dentro de un paso PCM24, y el control con instrumento no disponible fue silencioso. La matriz puede conservar y volver a comprobar los cuatro WAV sin cargar el instrumento. La importación automática y la entrega en tiempo real siguen sin verificarse.

<a id="音色マップを独立照合し参照音源で試聴"></a>
## Verificación independiente de mapas de presets y escucha con instrumentos de referencia

La prueba existente MIDI Entry ahora regenera los mapas de presets, los archivos OSTFP, los comprobantes y el SoundFont externo. En Windows x64, los SDK 1.0 de Python y JavaScript verificaron las mismas asignaciones. El host CLAP de referencia restauró una ganancia de 0,5 y FluidSynth 2.6.3 reprodujo el hash del PCM Float32 existente. Se rechazaron el comprobante obsoleto y el recurso ausente antes de cargar el instrumento. Quedan por verificar la aplicación y la entrega en un DAW.

La matriz de aceptación incorpora los resultados de la escucha. La verificación comprobó 83 archivos después de trasladar la carpeta y rechazó un cambio de un byte en el PCM del instrumento externo incluso después de reconstruir el inventario. La comprobación de los registros guardados se ejecuta sin los instrumentos.

Otra prueba trasladó los 12 bytes verificados del estado CLAP a un proyecto de REAPER 7.86 mediante una conversión externa. Al abrirlo de nuevo se confirmó una ganancia de 0,5 y al guardarlo se obtuvieron los mismos bytes de estado. Con una ruta de búsqueda vacía, el instrumento no estaba disponible y el proyecto guardado conservó el estado. Quedan por verificar la importación automática del mapa y la salida de audio del DAW.

<a id="音色の割り当てを共有する草案と事前検査"></a>
## Borrador y comprobación previa de un mapa de presets compartido

El borrador JSON vincula el mismo Program Change con un estado nativo de OSTFP o con un Bank y Program de un banco externo autorizado. El SDK 1.0 en Windows verificó ambas vinculaciones y rechazó partituras y estados obsoletos, recursos ausentes y motores no ofrecidos. La aplicación del estado y la reproducción se comprueban en el motor.

<a id="独立dawのmidi-20保存試験を受入マトリクスに保持"></a>
## Conservar la prueba de guardado MIDI 2.0 del DAW independiente en la matriz

El clip de origen, las exportaciones antes de guardar y tras reabrir, los archivos nativos y el control de presión con otro destino se pueden conservar juntos. La comprobación compara la interpretación antes y después de reabrir y recalcula las diferencias de conversión con el origen. En el control solo puede cambiar la dirección de la nota.

<a id="独立dawの保存再読込とmidi-20変換の損失を照合"></a>
## Comparar la reapertura en un DAW independiente y las pérdidas de la conversión MIDI 2.0

MultitrackStudio Lite 11.4.2 importó el clip corregido a 120 BPM. Un proceso nuevo abrió una copia trasladada del proyecto y el MIDI guardados. Las exportaciones anterior al guardado y posterior a la reapertura conservaron la misma secuencia de voz de canal. Frente al origen cambiaron el grupo, los atributos de afinación de Note On, algunos tiempos de eventos y el final del clip. Se rechazó un control que cambió solo la dirección de presión tras reabrir. La entrega a CLAP sigue siendo una prueba aparte.

<a id="独立dawの読み込みでmidi-20クリップのテンポ誤りを検出"></a>
## La importación en un DAW independiente reveló un error de tempo en el clip MIDI 2.0

MultitrackStudio Lite 11.4.2 importó el clip anterior a 1.200 BPM y conservó ese tempo al exportar. Tras corregir Set Tempo en el generador, JZZ conservó 120 BPM y siete UMP al guardar. Las primeras capturas siguen sirviendo para comprobar la entrega en posiciones de cuadro explícitas. La prueba CLAP del DAW independiente está pendiente por falta de acceso de escritura a la carpeta común de plug-ins.

<a id="保存したプロジェクト内のmidi-20クリップを照合"></a>
## Verificar un clip MIDI 2.0 dentro de un proyecto guardado

El verificador lee los UMP y sus tiempos desde un clip dentro de un proyecto ZIP y los comprueba independientemente de la igualdad de bytes. En Windows, UAPMD 0.7.0 mostró la ayuda y avisó cuando faltaba un proyecto. El ejemplo publicado y el control sin plug-ins agotaron el tiempo de espera antes de registrar el inicio de la carga. Se verificaron los siete UMP almacenados en el ZIP de control. No se observó la entrega desde el host.

<a id="midi-20の配送成功と未配送を保存済みの収録から再判定"></a>
## Verificar la entrega y la ausencia de MIDI 2.0 con capturas guardadas

La misma matriz de aceptación conserva dos capturas del host de referencia y las capturas de un DAW independiente antes de guardar y después de reabrir. Comprueba siete UMP, sus tiempos y el PCM en el caso de referencia, y verifica que el host independiente no anunció MIDI 2.0 ni entregó UMP. También verifica los hashes del proyecto guardado y del PCM. En Windows, UAPMD 0.7.0 agotó el tiempo de espera durante el inicio y el renderizado sin conexión. No se pudo observar la entrega de UMP.

<a id="設定外midiとプレッシャー誤配送の証跡を再検証"></a>
## Reproducir la evidencia del MIDI no asignado y la presión mal dirigida

Un solo conjunto de evidencias permite comprobar las posiciones de las notas guardadas y reabiertas, el inicio y fin de la nota del canal no asignado y la señal MPE configurada. El rechazo cambia solo la dirección de la presión y comparte el PCM original. La matriz recalcula ambos resultados desde los datos conservados.

<a id="設定外のmidiがclapの音声処理を止めないことを確認"></a>
## Verificar que el MIDI fuera de ruta no interrumpe el procesamiento CLAP

Los canales MIDI no asignados dejaron de consumir el límite de procesamiento de notas. En REAPER una nota del canal 9 apareció en las trazas de antes y después de reabrir. Los dos miembros MPE coincidieron sin error con el PCM de referencia. Al intercalar 257 mensajes de canales no asignados durante la reproducción, el host de referencia produjo el mismo PCM. El validador CLAP independiente en Windows registró 33 pruebas aprobadas, cero fallos y 11 omitidas.

<a id="同じclap音源でmidi-20とmpeの経路を照合"></a>
## Verificar las rutas MIDI 2.0 y MPE en el mismo instrumento CLAP

Un instrumento de referencia declara MIDI 2.0 y MIDI sin procesar. REAPER 7.86 entregó siete mensajes por la ruta MPE configurada. Los 8000 fotogramas estéreo coincidieron sin error con la referencia de la ABI de C antes de guardar y tras reabrir en otro proceso. El mismo módulo coincidió con los siete UMP y el PCM de referencia en el host MIDI 2.0. Una llamada con ambas codificaciones fue rechazada y conservó la salida previa.

<a id="独立dawのmidi-20宣言と配送を分けて確認"></a>
## Comprobar por separado la declaración MIDI 2.0 del DAW independiente y la entrega

REAPER 7.86 en Windows x64 cargó el instrumento CLAP exclusivo de MIDI 2.0 y abrió el proyecto en otro proceso. El control con archivo MIDI conservó las dos notas. El host declaró notas CLAP y MIDI 1.0 y no entregó UMP en 426 y 450 llamadas respectivamente. El verificador diagnostica la declaración y la entrega por separado.

<a id="再読込したmidi-20クリップをclap音源に送る"></a>
## Enviar un clip MIDI 2.0 reabierto a un instrumento CLAP

El host de referencia entregó siete UMP de un clip guardado externamente a un puerto de notas CLAP MIDI 2.0. A 48 kHz el bloque único y las particiones de 509 fotogramas produjeron PCM idéntico. El receptor autónomo coincidió byte a byte al aplicar la ganancia. Con CRT de depuración compartida en Windows se calibraron las reservas, liberaciones y lecturas síncronas. Durante 17 llamadas no se observaron operaciones de memoria ni I/O.

<a id="midi-20クリップの外部保存と再読込を照合"></a>
## Verificar el guardado y reapertura de un clip MIDI 2.0 en una implementación externa

Las dos notas se exportaron como archivo Clip MIDI 2.0, otra implementación lo guardó y se volvió a abrir en otro proceso. Coincidieron los siete paquetes y todos los bytes del archivo. El receptor sin conexión produjo PCM idéntico. La biblioteca externa pudo leer un paquete de presión dirigido deliberadamente a la otra nota en curso. El verificador lo rechazó antes de reproducir en el fotograma 3600.

<a id="同じ2音の演奏表現をmidi-20の独立受信機で照合"></a>
## Verificar las mismas dos notas y su expresión con el receptor MIDI 2.0 autónomo

La audición MIDI 2.0 usó el mismo ejemplo Core, la misma línea temporal de 48 kHz y las mismas posiciones de comienzo, presión y final que MPE. El receptor C++ de Windows x64 reprodujo siete paquetes UMP. Los 8000 fotogramas PCM coincidieron con la referencia independiente con un error máximo aproximado de 1,02e-7. Al reabrir el OSTFP coincidieron los bytes de la partitura, de los paquetes y del PCM. Se rechazó la entrada antes de emitir audio si faltaba Per-Note Management. Enviar la presión a la otra nota activa causó una diferencia en el fotograma 3601.

<a id="同音高の2音をmpeで送り保存前後の表現を照合"></a>
## Verificar la expresión de dos notas MPE de la misma altura antes y después de reabrir

Las dos notas usaron canales miembro MPE separados. REAPER entregó siete mensajes en las posiciones previstas, incluida la presión de la primera nota, antes de guardar y después de reabrir en un proceso nuevo. Los 8000 fotogramas PCM estéreo coincidieron con la referencia sin error y entre sí byte a byte. El verificador rechazó una captura con la presión en el segundo canal e incluye el rechazo de CLAP nativo en el mismo informe.

La matriz de adopción puede conservar la captura y recalcular la decisión a partir de los eventos y el PCM originales. La verificación no requiere iniciar el DAW ni el complemento.

<a id="保存ノートclapの宛先再読込後の音声を個別に照合"></a>
## Comprobar por separado las notas guardadas, las direcciones CLAP y el audio tras reabrir

Al solapar dos notas de la misma altura y canal en REAPER, la observación guardada cambió el final de la segunda de 7200 a 4800. El control en dos canales coincidió con las duraciones y el PCM sin expresión. Ambas capturas carecían de ID CLAP distintos y presión direccionada, por lo que se rechazaron en la prueba de expresión. Las observaciones antes y después de reabrir coincidieron.

<a id="2つの独立dawの単体ostfp書き出しを照合"></a>
## Comparar exportaciones OSTFP independientes de dos DAW

REAPER y Transit aplicaron la misma propuesta, guardaron y reabrieron, y verificaron una acción de Deshacer. Los OSTFP exportados coincidieron byte a byte. REAPER registró la parte superior de Deshacer y Rehacer y Transit registró las listas de Deshacer. La matriz reproduce cada captura y compara la edición y la exportación.

<a id="独立dawの保存とostfp書き出しを受入マトリクスで再検証"></a>
## Repetir la verificación del guardado de un DAW independiente y su exportación OSTFP en la matriz de aceptación

La evidencia reúne el guardado, la reapertura y Deshacer en Transit con la exportación independiente de OSTFP. Al mover los archivos se reprodujeron la exportación idéntica y ambos rechazos. Una causa de rechazo alterada siguió fallando aunque se regeneró el inventario de archivos.

<a id="独立dawの保存状態を確認してからostfpを書き出す"></a>
## Comprobar el guardado del DAW independiente antes de exportar el OSTFP

El proyecto editado de Transit se reabrió en otro proceso. Tras cotejar el archivo guardado y las notas, el OSTFP exportado coincidió byte a byte con el candidato. Se rechazaron las notas modificadas por una edición concurrente. Al guardar tras Deshacer, las notas coincidían pero la identidad del archivo nativo cambió y la exportación se rechazó.

<a id="保存したclap収録をプロジェクトの事前検査に接続"></a>
## Usar capturas CLAP conservadas en la comprobación previa del proyecto

La comprobación previa volvió a verificar cuatro capturas para el grafo estéreo fijo con la misma frecuencia. Si falta una prueba obligatoria, el resultado pide una comprobación. Una frecuencia distinta o un resultado alterado producen un diagnóstico. La repetición y la evaluación en tiempo real del host tienen resultados separados.

<a id="実dawの収録を元のバイナリなしで再検証"></a>
## Verificar capturas de DAW sin los binarios originales

Las capturas de posición, salto, bucle y derivación se incorporaron como casos independientes de aceptación del SDK. Las cuatro capturas de Windows reprodujeron su resultado sin iniciar los DAW ni los plug-ins. Cambiar el resultado de derivación y volver a calcular el inventario no superó la validación de la señal.

<a id="実dawのバイパス出力と解除後の履歴を照合"></a>
## Verificar la salida de derivación y el historial recuperado en DAW reales

Un medidor CLAP a ganancia unitaria después de Basic Graph registró el PCM seco durante la derivación y la salida procesada al volver a activarlo. REAPER coincidió con la referencia de reinicio y Transit con la de historial suspendido. Los límites de búsqueda y los fotogramas medidos se registraron por separado.

<a id="ループ折り返しの短いブロックとdsp履歴を実dawで照合"></a>
## Verificar bloques cortos e historial DSP en los límites de bucle de DAW reales

A 48 kHz, REAPER y Transit dividieron los bloques en cada vuelta y conservaron el historial DSP. La señal coincidió con la referencia en tres vueltas. Basic Graph procesa bloques cortos dentro del máximo preparado e indica cuántos quedaron por debajo del mínimo anunciado por el host.

<a id="シーク境界のリセットとdsp履歴を実dawで照合"></a>
## Comparar el reinicio y el historial DSP en DAW reales

El mismo plug-in CLAP se ejecutó en REAPER y Transit en Windows x64 y la reproducción saltó al fotograma 64 800. REAPER reinició en el límite y Transit conservó cuatro fotogramas de historial. Ambos coincidieron exactamente con su referencia. El requisito de reinicio rechazó la traza de Transit e indicó el fotograma del salto.

<a id="portable-dspの出力位置を実dawの再生時刻で照合"></a>
## Verificar la posición de la salida de Portable DSP con el tiempo de reproducción del DAW

REAPER y Transit proporcionaron el tiempo de reproducción mediante CLAP para localizar el fotograma cero del proyecto. El grafo básico coincidió exactamente con los 96 000 fotogramas estéreo de referencia en esa posición. La comprobación de posición rechazó discontinuidades del reloj y capturas que no cubrían todo el archivo de prueba.

El host de referencia de Windows ejecutó con traza 512 llamadas consecutivas de 144 fotogramas a 44,1 y 48 kHz. Las 1038 llamadas, incluidas las de preparación, no mostraron operaciones de heap en el CRT compartido ni incrementos de E/S del proceso.

<a id="portable-dsp基本グラフを独立した2つのdawで検証"></a>
## Verificar el grafo básico de Portable DSP en dos DAW independientes

El mismo módulo CLAP se ejecutó a 48 kHz en REAPER 7.86 y Transit 0.7.6 en Windows x64. La salida de ganancia, filtro y retardo en el punto de inserción coincidió con 96 000 fotogramas estéreo de referencia. Las 1487 llamadas con tres tamaños de bloque terminaron dentro de su periodo. En un host de referencia separado, 14 llamadas a 44,1 y 48 kHz no mostraron asignaciones ni liberaciones en el CRT compartido ni incrementos de E/S. Quedan por verificar las asignaciones y la E/S en los DAW y las pruebas en otros sistemas.

<a id="ostfp受入試験の結果をos間で比較"></a>
## Comparar los resultados de aceptación de OSTFP entre sistemas operativos

Las capturas registran el entorno y la versión de los SDK. La comparación comprueba el contenido del manifiesto y los bytes de los miembros entre sistemas. El control con encabezados ZIP distintos pasó y se rechazó la captura con un OSTFP sustituido. Se verificó en Windows y la configuración de CI incluye también Linux y macOS.

<a id="windows全体試験でtoolsの実行時間を調整"></a>
## Ajustar el tiempo de ejecución de Tools en la prueba de Windows

La nueva prueba de aceptación de OSTFP pasó en la primera ejecución de la matriz de Windows. La prueba existente de Tools superó el límite global y ahora puede ejecutar dos casos aislados a la vez e indicar el progreso. Se mantiene el tiempo límite de cada ejecución del host.

<a id="dawを使わずにostfpの編集と保存を受入試験"></a>
## Probar la edición y el guardado de OSTFP sin un DAW

La nueva prueba genera el OSTFP de entrada y la herramienta de prueba, y comprueba la misma edición en Python y JavaScript. El modo incrustado verifica la reapertura y Deshacer; el modo independiente conserva el origen y cualquier destino existente. La prueba incluye rechazos por un modo, perfil o revisión incompatible.

<a id="ostfpの保存経路をimplementation-profileで照合"></a>
## Comprobar los modos de guardado de OSTFP con Implementation Profile

La edición integrada en el host y la exportación independiente tienen ofertas acotadas distintas. Los SDK de Python y JavaScript devolvieron los mismos diagnósticos. Un modo o límite de bytes incompatible impidió iniciar Tool. Si cambiaba el perfil tras preparar el candidato, se rechazaba la aplicación.

<a id="ostfpのプレビューを適用直前のホスト状態と照合"></a>
## Comprobar una vista previa de OSTFP contra el estado del host al aplicar

La vista previa vincula el ID del proyecto del host, la revisión, las notas seleccionadas y los OSTFP de origen y candidato. Antes de aplicar se vuelven a comprobar las capacidades para el mismo modo de guardado. Se puede rechazar la propuesta obsoleta si cambia la revisión, las notas, el archivo o las capacidades.

<a id="ostfpの保存方法をtool起動前に判定"></a>
## Comprobar el modo de guardado de OSTFP antes de iniciar Tool

El adaptador comprobó por separado las capacidades para deshacer conjuntamente las notas nativas y el OSTFP incrustado y para exportar un OSTFP independiente. Si faltaba una capacidad requerida, se negó a iniciar Tool y mantuvo el modo solicitado. La exportación podía exigir que el modo y la huella del candidato coincidieran con la comprobación previa.

<a id="別のdawでostfpを引き継ぎ追加編集を書き出す"></a>
## Transferir OSTFP a otro DAW y exportar una edición adicional

El adaptador de Transit leyó el OSTFP exportado desde la prueba de REAPER y recuperó la referencia de Tool guardada para obtener una propuesta que bajaba la velocidad de 90 a 80. La prueba comprobó el guardado, la reapertura y Deshacer del proyecto nativo y exportó el OSTFP editado a un archivo nuevo. Transit descartó un campo de proyecto desconocido al guardar, de modo que esta ruta conservó el OSTFP como archivo independiente.

<a id="dawプロジェクトに埋め込んだostfpをノートと一緒にundo"></a>
## Deshacer el OSTFP incrustado junto con las notas en un proyecto de DAW

Un DAW en Windows x64 restauró las notas y el OSTFP incrustado en un solo paso de Deshacer. Procesos separados reabrieron los proyectos editado y restaurado para comprobar las notas y el archivo. Un cambio solo en el OSTFP incrustado provocó el rechazo de la propuesta obsoleta y conservó el archivo más reciente.

<a id="javascriptとpythonで同じostfp編集を照合"></a>
## Comparar la misma edición OSTFP en JavaScript y Python

Ambos SDK procesaron la misma propuesta de velocidad. Coincidieron el contenido del manifiesto y los bytes de la partitura, Production, la referencia de Tool, el WAV y el adjunto. El host de referencia en Python guardó el candidato de JavaScript y lo reabrió en otro proceso. Deshacer restauró el original. Al rechazar un Deshacer obsoleto se conservó la edición más reciente.

<a id="tool参照を保ったostfpを保存再読込undo"></a>
## Guardar, reabrir y deshacer un OSTFP conservando su referencia

Una edición de velocidad preparó un OSTFP nuevo conservando la referencia en borrador y el WAV. El host de referencia guardó el cambio y un proceso nuevo lo reabrió. Deshacer recuperó el archivo original byte por byte. Un guardado posterior se conservó al rechazar la operación de deshacer obsoleta.

<a id="tool参照をostfpで別のdawへ引き継ぐ"></a>
## Transferir una referencia de herramienta a otro DAW mediante OSTFP

Un miembro opcional de metadatos OSTFP transportó una referencia leída de REAPER. El adaptador de Transit comprobó el ID del proyecto y la instancia, descubrió una herramienta compatible y verificó la edición nativa, guardado, reapertura y una operación de deshacer. Sin una versión compatible, rechazó iniciarla y conservó la referencia, el audio y el OSTFP original.

<a id="移動したdawプロジェクトからtool参照を再読込"></a>
## Recargar la referencia de la herramienta desde un proyecto DAW reubicado

Un proyecto de REAPER 7.86 guardó la referencia portable. Otro proceso abrió una copia en otro directorio, descubrió la herramienta en las rutas de destino y verificó la aplicación, reapertura y deshacer. Abrir sin aprobación local preservó la referencia, las notas y el historial y no inició la herramienta.

<a id="発見したostf-toolの提案を独立dawに適用"></a>
## Aplicar la propuesta de una herramienta OSTF instalada en un DAW independiente

Desde una selección nativa en Transit 0.7.6, el adaptador comparó tres descriptores y se conectó por entrada y salida estándar a la herramienta aprobada. La propuesta cambió la velocidad de 100 a 90, persistió al reabrir y se revirtió con una operación de deshacer. Si cambiaban los bytes del paquete, se solicitaba renovar la aprobación antes de iniciarlo, conservando las notas y el historial.

<a id="実vst3から提案を取得してグループ付きクリップを分割"></a>
## Dividir un clip agrupado con una propuesta de un VST3 real

El script de edición de REAPER registró las notas seleccionadas, las referencias de grupo y el contador de cambios y obtuvo la división de Editing Profile de un cargador VST3 en otro proceso. Antes de escribir las notas volvió a comprobar la selección. Guardar y volver a abrir, y una sola operación de deshacer, conservaron las referencias de grupo.

<a id="グループに属するクリップを同じidのまま分割"></a>
## Dividir un clip agrupado conservando su ID

REAPER 7.86 para Windows x64 conservó el audio vinculado, ambos ID y el grupo al dividir notas del clip MIDI. Se verificó el estado al reabrir en otro proceso. Una sola operación de deshacer restauró las notas originales en la sesión de edición. Un cambio solo en el grupo tras la vista previa bloqueó la aplicación aunque las notas coincidieran.

<a id="依存するクリップの置き換えを適用前に拒否"></a>
## Rechazar la sustitución de un clip con dependencias antes de aplicar

Al pegar sobre un clip agrupado en Transit 0.7.6, el nuevo clip quedó fuera del grupo. La comprobación de referencia rechazó tres casos: un grupo conocido, dependencias que no se podían enumerar y un grupo añadido tras la vista previa. Se conservaron los clips y el historial de deshacer existentes justo antes de aplicar.

<a id="2つ目のdawでノート分割を1回のundoで復元"></a>
## Restaurar una división en un segundo DAW con una sola operación de deshacer

Transit 0.7.6 en Windows x64 pegó en una sola acción un clip preparado con la misma propuesta de división OSTF Tools. Las notas divididas se conservaron al reabrir en otro proceso. Deshacer una vez en la sesión de edición restauró el ID y las notas del clip original. Se verificaron la posición y las muestras decodificadas de un WAV separado a 48 kHz.

<a id="実vst3のノート分割提案で音声付きostfpを編集"></a>
## Editar un OSTFP con audio mediante una propuesta de división de un VST3

El cargador de referencia C++ para Windows obtuvo una propuesta de división de un VST3 con Editing Profile. El host de referencia Python confirmó la edición en SQLite, leyó la partitura dividida al reconectar y recuperó el OSTFP original con una sola operación de deshacer. Se conservó el WAV guardado por el proceso competidor. El VST3 y la herramienta de referencia por entrada y salida estándar produjeron la misma división.

<a id="素材を含むostfpでノート分割を検証"></a>
## Verificar la división de notas en un OSTFP con audio

Guardar y reabrir una división OSTFP conservó el WAV, el adjunto y la posición del audio. Deshacer restauró el ZIP original byte por byte. Se rechazó guardar cuando solo cambió el WAV tras la vista previa. La misma propuesta se llevó a REAPER 7.86 en Windows x64. El clip conservó su posición antes y después de aplicar, al reabrir en otro proceso y tras deshacer.

<a id="独立dawでノート分割を保存再読込undo"></a>
## Guardar, reabrir y deshacer una división en un DAW independiente

REAPER 7.86 en Windows x64 guardó dos ataques y un silencio de 480 ticks propuestos por OSTF Tools. Otro proceso reabrió las mismas notas y un Deshacer restauró el original. El rechazo mantuvo la edición competidora. En Transit 0.7.6 los comandos separados dieron el mismo resultado y necesitaron dos pasos de Deshacer. El ejercicio proyecta Core al host nativo.

<a id="ostf-toolsの保存undo発見を受入証拠から再検証"></a>
## Repetir las pruebas de guardado, deshacer y detección de OSTF Tools

La matriz de aceptación verifica de nuevo la edición, la reapertura y Deshacer de dos hosts de referencia, así como conflictos de documentos complementarios y la detección e inicialización de herramientas. Lee las entradas y salidas guardadas y compara el resultado con el resumen registrado. La verificación no inicia ningún host ni herramienta.

<a id="受入証拠からostfp引き継ぎとレンダーを再検証"></a>
## Repetir la transferencia y el render OSTFP con pruebas guardadas

La matriz ahora repite las comprobaciones con el OSTFP, el audio y los presets guardados. Si hay renders retenidos, vuelve a ejecutar el grafo y comprueba la compensación de retardo, los límites de tempo, los desplazamientos y el rechazo de un tick fuera del rango. Se puede indicar un SDK JavaScript instalado. Las matrices anteriores repiten los casos registrados.

<a id="auv3で外部wavとプリセットを照合する試験を追加"></a>
## Añadir la verificación de WAV externo y preset AUv3

El trabajo de macOS usa el rango declarado del WAV externo del OSTFP y vuelve a cargar el preset autorizado en otro proceso. En Windows se verificaron con una sonda simulada los datos válidos, el desfase de un fotograma, un cambio ajeno a la ganancia y la sustitución de audio o sonda. La compilación y medición AUv3 esperan la ejecución en macOS.

<a id="vst3プリセットと外部wavを別のdawで再読込"></a>
## Reabrir el preset VST3 y el WAV externo en un segundo DAW

Transit 0.7.6 para Windows x64 verificó la clase y el estado del preset VST3 y los guardó con el WAV externo. Después de reabrir en otro proceso, ambos valores de ganancia conservaron el estado y las 24500 muestras del canal izquierdo. El derecho quedó en silencio. Se rechazaron diferencias de clase o estado y señal en el canal derecho. El host importó DAWproject y el adaptador suministró el estado del preset al proyecto nativo.

<a id="外部wavとclapプリセットを同じdawプロジェクトで再読込"></a>
## Reabrir el WAV externo y el preset CLAP en el mismo proyecto

REAPER 7.86 para Windows x64 guardó y reabrió la colocación del WAV y los estados de ganancia CLAP 0,5 y 1,0. Coincidieron el estado y el PCM. Omitir el efecto de media ganancia conservó su estado y produjo PCM unitario. Deshacer restauró el PCM original. Se rechazó un preset válido con bytes distintos del estado enlazado. La aplicación recibió un proyecto proyectado.

<a id="照合済み外部wavの配置を独立dawで検証"></a>
## Verificar la colocación del WAV externo autorizado en un DAW independiente

A 48 kHz se colocaron los fotogramas 17 a 12016 del WAV externo en los fotogramas 12000 a 23999 de la canción. Dos renderizados del proyecto guardado en REAPER 7.86 para Windows x64 produjeron el mismo PCM, incluido el silencio anterior y posterior. El control desplazado un fotograma se rechazó en el fotograma 12000. El hash del preset también coincidió. Quedan separados la carga en un complemento y la importación directa de OSTFP.

<a id="ostfpの複数の必須外部素材を一度に照合"></a>
## Verificar varios recursos externos obligatorios de un OSTFP en una operación

El ejemplo acepta juntos un preset y un WAV obligatorios. En Windows x64 se verificaron los archivos correctos, un WAV ausente o reemplazado, un fallo de lectura local, un ID duplicado y una selección obsoleta. Las comprobaciones de Python y JavaScript coincidieron y conservaron el OSTFP y los archivos suministrados. La comparación entre sistemas puede incluir este resultado. Esta captura se ejecutó en Windows.

<a id="実際にロードできる対照dllでabiと能力照会を検証"></a>
## Verificar la ABI y las capacidades con DLL de control cargables

Windows x64 rechazó por separado la ABI 0, la ABI 2, una capacidad sin declarar, una función sin exportar y un ID de capacidad duplicado. La comprobación previa de OSTFP bloqueó únicamente la ruta nativa en tiempo real y conservó los estados de lectura y procesamiento sin conexión y el hash del archivo. Un cliente histórico de ABI 1 produjo la misma salida con las DLL original y actual. Pasaron dos pruebas del ejemplo de C y once de Python. Falta verificar los trabajos de distribución en macOS y Linux.

<a id="auv3のテンポ境界とゲイン変化を照合する収録手順を追加"></a>
## Añadir una captura de ganancia AUv3 en un cambio de tempo

La prueba AUv3 existente guarda el OSTFP y dos capturas de PCM para revisarlas sin cargar el módulo. Los fotogramas 511 y 512 tienen ganancias distintas. Se rechazó el mismo retraso de un fotograma en ambas capturas. Cinco pruebas en Windows con SDK 1.0.0 comprobaron entre otras cosas el aislamiento de las salidas y la reapertura simulada. La nueva captura nativa aún no se ha ejecutado en macOS.

<a id="別の独立dawでvst3のノートid欠落を確認"></a>
## Observar identificadores de nota VST3 ausentes en un segundo DAW independiente

Una misma matriz comprobó por separado los ID nativos de la secuencia fija del adaptador y la ruta por canal y altura. Verificó 81 archivos con ambas entradas. Un control alteró ambas capturas PCM de forma idéntica y fue rechazado al comparar con la forma de onda calculada.

Un adaptador de referencia con el reloj de un DAW independiente entregó dos notas del mismo canal y altura a VST3 con ID 17 y 23. El volumen afectó solo al ID 17 y se liberaron por separado. Un proceso nuevo reabrió el proyecto y reprodujo exactamente los eventos y los 10000 fotogramas de PCM. El resultado corresponde a la secuencia fija del adaptador.

La matriz registra por separado ID nativos, compatibilidad por canal y altura, rechazo de solapamiento y reapertura. La matriz con capturas VST3 reales verificó 74 archivos. Al reproducir las entradas conservadas se rechazó una afirmación alterada aunque se actualizó el inventario de archivos.

El modo opcional identifica eventos sin ID por un canal y una altura únicos. En un DAW independiente, dos notas de la misma altura en canales distintos sonaron y se liberaron de forma independiente, con Poly Pressure solo en la primera. Se rechazó el solapamiento en un canal. Cada captura PCM de 10000 fotogramas coincidió byte a byte al reabrir.

El instrumento VST3 de referencia ofrece un controlador sin parámetros y estado guardado vacío, permitiendo guardar y reabrir en un segundo DAW. Se conservaron las duraciones en canales separados, pero los cinco eventos del límite carecían de ID en ambas ejecuciones. El receptor rechazó la reproducción. Una ventana de traza excluye eventos tras la parada y rechaza discrepancias de reloj dentro del intervalo.

<a id="独立dawの待機インスタンス切り替えを収録から再検証"></a>
## Verificar desde capturas el cambio a una instancia preparada en un DAW independiente

Una etapa MIDI del host precedió al instrumento en un DAW independiente. Al filtrar el Note Off anterior no se recibió ningún evento. El control recibió uno 976 fotogramas después del inicio 8192 del bloque. Ambos canales difirieron desde el fotograma 9168. Cada proyecto se reabrió en un proceso nuevo y reprodujo el Float32 anterior byte a byte.

En la reproducción en directo de un DAW independiente llegó un Note Off de una generación anterior en la conmutación del fotograma 9168. La captura filtrada coincidió con el audio autorizado de OSTFP y el control sin filtro difirió en ambos canales desde el fotograma 9168. Se añadieron el módulo CLAP opcional y las instrucciones de verificación.

El ejemplo de aceptación contrastó tres capturas conservadas de un DAW independiente con audio autorizado de OSTFP, disponibilidad del trabajador y rutas observadas. Coincidieron los tres tramos en los casos de 144 y 1024 fotogramas. Solo el tercero quedó en silencio en el control tardío. Se rechazaron una ruta adelantada, un exceso de plazo registrado y un tramo silencioso incompleto. No se realizaron nuevas capturas.

<a id="再生切り替え後に届いた古いnote-offを除外"></a>
## Rechazar un Note Off demorado tras cambiar la reproducción

En modo de proceso VST3 en tiempo real, el PCM coincidió al pasar a la instancia en espera. El control que dejó pasar el evento anterior alteró la forma de onda. En 131 llamadas en Windows x64 con CRT de depuración no se observaron asignaciones, liberaciones ni incrementos de E/S del proceso. La calibración detectó asignaciones, liberaciones y una lectura síncrona. El host de referencia dirigió las llamadas. Falta comprobar el plazo del dispositivo.

VST3 preparó 4000 fotogramas de estado en una segunda instancia y conmutó la salida en el límite. Al rechazar un Note Off anterior, ambos canales coincidieron con la reproducción continua y se conservaron las liberaciones previstas. Asignarle la generación vigente cambió ambos canales en el primer bloque. La prueba se ejecutó sin conexión en el host de referencia de Windows x64.

VST3 reutilizó la cola común en cuatro saltos. Al filtrar Note Off y expresión obsoletos, el PCM de ambos canales coincidió exactamente con la reproducción continua. Al quitar la generación cambió el primer bloque en cada control. En Windows x64 pasaron las pruebas directa y con el módulo VST3 cargado.

Justo después de activar la instancia CLAP preparada llegó un Note Off anterior para la misma ruta, canal y altura. Al filtrar por generación, el PCM estéreo coincidió exactamente con la reproducción continua y el Note Off vigente liberó la nota según lo previsto. Al quitar la generación cambió la forma de onda en el límite. En Windows x64 pasaron tres pruebas CLAP y la reapertura de OSTFP con el SDK Python 1.0.0 instalado. Falta verificar el callback de un DAW.

<a id="収録準備と再生指示を同期し取得遅延で欠落を再現"></a>
## Sincronizar la captura y reproducir la laguna con un retraso de lectura

Se midieron la disponibilidad y la orden de reproducción con el mismo reloj QPC. Sin retraso inyectado, la captura por sondeo y por eventos coincidió con el máster en los tres ciclos. Un retraso de unos 148 ms por eventos dejó intactos el instrumento y el máster, mientras WASAPI perdió la observación de 5760 fotogramas y difirió en los 64 siguientes. El retraso reprodujo el patrón en la prueba y sigue sin conocerse el desencadenante espontáneo anterior.

<a id="wasapiの取得時刻を記録しイベント通知とポーリングを比較"></a>
## Comparar notificaciones WASAPI y sondeo con marcas de adquisición

Se capturó el mismo bucle a 48 kHz tres veces por modo. No hubo saltos del reloj de paquetes dentro de la ventana de tres ciclos y cada fotograma PCM recibido coincidió con el máster. Una captura por sondeo no observó los primeros 1280 fotogramas. La laguna anterior a mitad del bucle no se repitió, por lo que estas mediciones no establecen la causa. Los registros nuevos conservan la hora de adquisición y los anteriores siguen siendo verificables.
